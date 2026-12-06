# Devirtualized pseudocode — chain driver_1403a87f3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a87f3` |
| seed | `0x1e13d099d4da8d0e` |
| insns_emulated | `4000` |
| expected_insns | `2375` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd251fe` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2236 |
| raw mem_writes | 5120 |
| stmts after lifting | 4384 |
| constant-only writes before fold | 2409 |
| constant-only writes after fold  | 2409 |
| byte-stores coalesced | 210 |
| stmts killed by DCE | 1698 |
| CSE duplicate RHS avoided | 74 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.37 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25200
```

## CSE common sub-expressions

```
    t1 = -(v3408)
    t2 = (v3435 + v3454)
    t3 = (v3500 + v2059)
    t4 = (v5076 - v5022)
    t5 = -(v6787)
    t6 = (v6801 + v3631)
    t7 = (v6850 + v6883)
    t8 = (v6874 + v6883)
    t9 = (v6907 * v6787)
   t10 = (v7109 * v7117)
   t11 = zext<?>(v7585)
   t12 = zext<?>(v7593)
   t13 = zext<?>(v7602)
   t14 = (v7631 - v7613)
   t15 = (v7633 + v7641)
   t16 = zext<?>(v7664)
   t17 = zext<?>(v7669)
   t18 = zext<?>(v7677)
   t19 = zext<?>(v7685)
   t20 = (v7706 >> 0x16)
   t21 = zext<?>(v7717)
   t22 = zext<?>(v7720)
   t23 = zext<?>(v7728)
   t24 = zext<?>(v7731)
   t25 = concat(0x0, (((~(v7748) & ~(v7752)) == 1) ? 0x1 : 0x0))
   t26 = concat(0x0, (((~(v7765) & ~(v7769)) == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v7773)
   t28 = zext<?>(v7784)
   t29 = zext<?>(v7792)
   t30 = zext<?>(v7801)
   t31 = zext<?>(v7810)
   t32 = (v7802 << 0x16)
   t33 = (v7686 | v7818)
   t34 = (v7832 >> 0x2c)
   t35 = zext<?>(v7852)
   t36 = concat(0x0, (((~(v7869) & ~(v7873)) == 1) ? 0x1 : 0x0))
   t37 = zext<?>(v7877)
   t38 = concat(0x0, ((v7898 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v7902)
   t40 = zext<?>(v7910)
   t41 = concat(0x0, (((~(v7927) & ~(v7931)) == 1) ? 0x1 : 0x0))
   t42 = zext<?>(v7989)
   t43 = zext<?>(v7998)
   t44 = concat(0x0, ((v8019 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v8023)
   t46 = zext<?>(v8031)
   t47 = zext<?>(v8039)
   t48 = zext<?>(v8048)
   t49 = zext<?>(v8057)
   t50 = zext<?>(v8066)
   t51 = (v7825 & v8075)
   t52 = (v8067 << 0x2c)
   t53 = (v8091 + v7660)
   t54 = (v8112 - v8093)
   t55 = (v8077 + v8114)
   t56 = (v8122 + v8084)
   t57 = (v7643 - v8144)
   t58 = (v8162 | v8164)
   t59 = (v8160 + v8164)
   t60 = (v8173 - v8166)
   t61 = (v8195 & v8193)
   t62 = (v8175 & v8193)
   t63 = (v8164 >> 0x24)
   t64 = zext<?>(v8227)
   t65 = zext<?>(v8243)
   t66 = (v8177 & v8193)
   t67 = zext<?>(v8267)
   t68 = (v8252 + v8114)
   t69 = (v8268 << 0x24)
   t70 = (v8291 + v8299)
   t71 = (v8376 + v8368)
   t72 = (v8517 * v8513)
   t73 = (v8536 * v8530)
   t74 = (v8530 * v8547)
   t75 = (v8549 + v8519)
   t76 = (v8697 * v8534)
   t77 = (v8534 * v8547)
   t78 = (v8699 + v8543)
   t79 = (v8727 + v8703)
   t80 = (v8863 + v8707)
   t81 = (v8895 + v8887)
   t82 = (v8963 - v8961)
   t83 = (v8957 - v8961)
   t84 = (v8995 + v8987)
   t85 = -(v9040)
   t86 = (v9028 + v9054)
   t87 = (v9095 + v5244)
   t88 = (v9117 * v9040)
   t89 = (v11383 ^ v11379)
   t90 = (v11385 * v11379)
   t91 = (v11396 >> 0x3c)
   t92 = (v11405 >> 0x20)
   t93 = (v11407 >> (zext<64>(extract<7:0>(v11398)) & 0x3f))
   t94 = (v11423 ^ v11421)
   t95 = (v11427 * v11421)
   t96 = (v11438 >> 0x3c)
   t97 = (v11447 >> 0x20)
   t98 = (v11449 >> (zext<64>(extract<7:0>(v11440)) & 0x3f))
   t99 = (v11414 ^ v11392)
  t100 = (v11463 * v11379)
  t101 = (v11456 ^ v11434)
  t102 = (v11474 * v11421)
  t103 = (v11481 ^ v11470)
  t104 = (v11492 + v11485)
  t105 = (v11504 ^ v11502)
  t106 = (v11506 * v11502)
  t107 = (v11517 >> 0x3c)
  t108 = (v11526 >> 0x20)
  t109 = (v11528 >> (zext<64>(extract<7:0>(v11519)) & 0x3f))
  t110 = (v11535 ^ v11513)
  t111 = (v11542 * v11502)
  t112 = (v11549 ^ v11470)
  t113 = (v11560 ^ v11553)
  t114 = (v11571 ^ v11569)
  t115 = (v11573 * v11569)
  t116 = (v11584 >> 0x3c)
  t117 = (v11593 >> 0x20)
  t118 = (v11595 >> (zext<64>(extract<7:0>(v11586)) & 0x3f))
  t119 = (v11602 ^ v11580)
  t120 = (v11609 * v11569)
  t121 = (v11616 ^ v11470)
  t122 = (v11627 ^ v11620)
  t123 = (v11629 | v11562)
  t124 = concat(0x0, ((v11648 == 1) ? 0x1 : 0x0))
  t125 = (v11654 ^ v11652)
  t126 = (v11656 * v11652)
  t127 = (v11667 >> 0x3c)
  t128 = (v11676 >> 0x20)
  t129 = (v11678 >> (zext<64>(extract<7:0>(v11669)) & 0x3f))
  t130 = (v11685 ^ v11663)
  t131 = (v11709 * v11652)
  t132 = (v11716 ^ v11470)
  t133 = concat(0x0, ((v11742 == 1) ? 0x1 : 0x0))
  t134 = zext<?>(v11746)
  t135 = (v11747 * v11494)
  t136 = (v11760 ^ v11758)
  t137 = (v11762 * v11758)
  t138 = (v11773 >> 0x3c)
  t139 = (v11782 >> 0x20)
  t140 = (v11784 >> (zext<64>(extract<7:0>(v11775)) & 0x3f))
  t141 = (v11791 ^ v11769)
  t142 = (v11807 ^ v11805)
  t143 = (v11809 * v11805)
  t144 = (v11820 >> 0x3c)
  t145 = (v11829 >> 0x20)
  t146 = (v11831 >> (zext<64>(extract<7:0>(v11822)) & 0x3f))
  t147 = (v11798 * v11758)
  t148 = (v11838 ^ v11816)
  t149 = (v11849 * v11805)
  t150 = (v11856 ^ v11845)
  t151 = (v11869 ^ v11867)
  t152 = (v11871 * v11867)
  t153 = (v11882 >> 0x3c)
  t154 = (v11891 >> 0x20)
  t155 = (v11893 >> (zext<64>(extract<7:0>(v11884)) & 0x3f))
  t156 = (v11907 ^ v11860)
  t157 = (v11900 ^ v11878)
  t158 = (v11916 * v11867)
  t159 = (v11923 ^ v11845)
  t160 = (v11934 ^ v11927)
  t161 = (v11936 | v11909)
  t162 = (v11952 ^ v11950)
  t163 = (v11954 * v11950)
  t164 = (v11965 >> 0x3c)
  t165 = (v11974 >> 0x20)
  t166 = (v11976 >> (zext<64>(extract<7:0>(v11967)) & 0x3f))
  t167 = (v11983 ^ v11961)
  t168 = (v11990 * v11950)
  t169 = (v11997 ^ v11845)
  t170 = (v12008 ^ v12001)
  t171 = (v12041 - v11754)
  t172 = (v12043 + 0x1a852)
  t173 = (v12010 | v11943)
  t174 = concat(0x0, ((v12068 == 1) ? 0x1 : 0x0))
  t175 = (v12096 ^ v12094)
  t176 = (v12098 * v12094)
  t177 = (v12109 >> 0x3c)
  t178 = (v12118 >> 0x20)
  t179 = (v12120 >> (zext<64>(extract<7:0>(v12111)) & 0x3f))
  t180 = (v12127 ^ v12105)
  t181 = (v12134 * v12094)
  t182 = (v12141 ^ v11845)
  t183 = (v12171 - v12163)
  t184 = (v12181 + v12173)
  t185 = (v12193 ^ v12191)
  t186 = (v12195 * v12191)
  t187 = (v12206 >> 0x3c)
  t188 = (v12215 >> 0x20)
  t189 = (v12217 >> (zext<64>(extract<7:0>(v12208)) & 0x3f))
  t190 = (v12224 ^ v12202)
  t191 = (v12243 * v12191)
  t192 = (v12256 ^ v12254)
  t193 = (v12258 * v12254)
  t194 = (v12269 >> 0x3c)
  t195 = (v12278 >> 0x20)
  t196 = (v12280 >> (zext<64>(extract<7:0>(v12271)) & 0x3f))
  t197 = (v12287 ^ v12265)
  t198 = (v12294 * v12254)
  t199 = (v12250 ^ v12301)
  t200 = (v12314 ^ v12312)
  t201 = (v12316 * v12312)
  t202 = (v12327 >> 0x3c)
  t203 = (v12336 >> 0x20)
  t204 = (v12338 >> (zext<64>(extract<7:0>(v12329)) & 0x3f))
  t205 = (v12352 ^ v12305)
  t206 = (v12345 ^ v12323)
  t207 = (v12374 * v12312)
  t208 = (v12381 ^ v12301)
  t209 = (v12394 ^ v12392)
  t210 = (v12396 * v12392)
  t211 = (v12407 >> 0x3c)
  t212 = (v12416 >> 0x20)
  t213 = (v12418 >> (zext<64>(extract<7:0>(v12409)) & 0x3f))
  t214 = (v12432 ^ v12385)
  t215 = (v12425 ^ v12403)
  t216 = (v12452 * v12392)
  t217 = (v12459 ^ v12301)
  t218 = (v12470 ^ v12463)
  t219 = (v12503 - v12235)
  t220 = (v12434 | v12361)
  t221 = (v12530 | v12479)
  t222 = concat(0x0, ((v12542 == 1) ? 0x1 : 0x0))
  t223 = (v12570 ^ v12568)
  t224 = (v12572 * v12568)
  t225 = (v12583 >> 0x3c)
  t226 = (v12592 >> 0x20)
  t227 = (v12594 >> (zext<64>(extract<7:0>(v12585)) & 0x3f))
  t228 = (v12601 ^ v12579)
  t229 = (v12608 * v12568)
  t230 = (v12615 ^ v12301)
  t231 = (v12637 - v12235)
  t232 = (v12655 + v12647)
  t233 = (v12888 - v12880)
  t234 = (v13072 - v12235)
  t235 = (v13111 + v13103)
  t236 = (v12880 + v10677)
  t237 = (v13214 * v13216)
  t238 = (v13408 - v13427)
  t239 = (v13449 * v13451)
  t240 = (v13451 - v13441)
  t241 = (v13453 - v13441)
  t242 = (v13493 - v13441)
  t243 = (v13532 + v13524)
  t244 = zext<?>(v13605)
  t245 = zext<?>(v13613)
  t246 = zext<?>(v13628)
  t247 = zext<?>(v13633)
  t248 = zext<?>(v13641)
  t249 = (v13665 >> 0x15)
  t250 = zext<?>(v13676)
  t251 = zext<?>(v13679)
  t252 = zext<?>(v13687)
  t253 = zext<?>(v13690)
  t254 = concat(0x0, (((~(v13724) & ~(v13728)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v13757)
  t256 = (v13758 << 0x15)
  t257 = zext<?>(v13782)
  t258 = zext<?>(v13790)
  t259 = (v13798 >> 0x2a)
  t260 = zext<?>(v13807)
  t261 = zext<?>(v13810)
  t262 = zext<?>(v13832)
  t263 = zext<?>(v13835)
  t264 = concat(extract<63:8>(v13667), 0x40)
  t265 = concat(0x0, (((~(v13926) & ~(v13930)) == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v13934)
  t267 = zext<?>(v13937)
  t268 = zext<?>(v13946)
  t269 = concat(0x0, ((v13967 == 1) ? 0x1 : 0x0))
  t270 = (v13971 & v13775)
  t271 = zext<?>(v13980)
  t272 = zext<?>(v13983)
  t273 = zext<?>(v13991)
  t274 = zext<?>(v14009)
  t275 = zext<?>(v14025)
  t276 = zext<?>(v14034)
  t277 = (v14026 << 0x2a)
  t278 = (v13973 | v14042)
  t279 = (v14056 >> 0x3f)
  t280 = zext<?>(v14074)
  t281 = concat(extract<63:8>(v14075), extract<7:0>(v14058))
  t282 = concat(extract<63:8>(v14084), (extract<7:0>(v14084) ^ extract<7:0>(v14058)))
  t283 = concat(extract<63:8>(v14075), 0x1)
  t284 = concat(extract<63:8>(v14075), 0x0)
  t285 = concat(extract<63:8>(v14075), (extract<7:0>(v14084) ^ extract<7:0>(v14058)))
  t286 = concat(extract<63:8>(v14084), (((~(v14162) & ~(v14166)) == 1) ? 0x1 : 0x0))
  t287 = concat(0x0, (((v13967 == 1) ? 0x1 : 0x0) & v13736))
  t288 = concat(0x0, ((((~(v13926) & ~(v13930)) == 1) ? 0x1 : 0x0) | (((v13967 == 1) ? 0x1 : 0x0) & v13736)))
  t289 = zext<?>(v14201)
  t290 = zext<?>(v14210)
  t291 = concat(extract<63:8>(v14211), ((v14224 == 1) ? 0x1 : 0x0))
  t292 = concat(extract<63:8>(v14211), (((v14224 == 1) ? 0x1 : 0x0) & ((((~(v13926) & ~(v13930)) == 1) ? 0x1 : 0x0) | (((v13967 == 1) ? 0x1 : 0x0) & v13736))))
  t293 = concat(extract<63:8>(v14211), ((((v14224 == 1) ? 0x1 : 0x0) & ((((~(v13926) & ~(v13930)) == 1) ? 0x1 : 0x0) | (((v13967 == 1) ? 0x1 : 0x0) & v13736))) | (((~(v14162) & ~(v14166)) == 1) ? 0x1 : 0x0)))
  t294 = concat(extract<63:8>(v14211), (((((v14224 == 1) ? 0x1 : 0x0) & ((((~(v13926) & ~(v13930)) == 1) ? 0x1 : 0x0) | (((v13967 == 1) ? 0x1 : 0x0) & v13736))) | (((~(v14162) & ~(v14166)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v14084) ^ extract<7:0>(v14058))))
  t295 = zext<?>(v14250)
  t296 = (v14251 << 0x3f)
  t297 = ((extract<0:0>((v14049 >> 0x3f)) == 0) ? v14049 : (v14049 & (v14049 - 0x8000000000000000)))
  t298 = (v14261 | v14253)
  t299 = (v14312 - v14263)
  t300 = (v14326 | v12354)
  t301 = concat(extract<63:8>(v13836), 0x1)
  t302 = (v14328 | v12434)
  t303 = (0x60fec + (v14377 + v14379))
  t304 = concat(extract<63:8>(v14335), ((v14375 == 0) ? 0x1 : 0x0))
  t305 = concat(extract<63:8>(v14335), (((v14375 == 0) ? 0x1 : 0x0) | 0x1))
  t306 = concat(extract<63:8>(v14335), ((((v14375 == 0) ? 0x1 : 0x0) | 0x1) & 0x45))
  t307 = zext<?>(v14461)
  t308 = (v14471 * v14464)
  t309 = (v14477 + v14473)
  t310 = (v14479 * v9754)
  t311 = (v14502 - v14263)
  t312 = (v14512 + v14504)
  t313 = (v14526 - v14263)
  t314 = (v14697 * v14699)
  t315 = (v14699 - v14705)
  t316 = (v14707 + v14715)
  t317 = (v14701 - v14725)
  t318 = (v14729 - v14705)
  t319 = (v14737 + v14715)
  t320 = (v14717 - v14725)
  t321 = (v14725 + v13408)
  t322 = (v14869 * v14871)
  t323 = (v15016 - v15018)
  t324 = (v15032 - v15018)
  t325 = (v15052 + v15050)
  t326 = (v15018 + v10677)
  t327 = (v15082 + v15074)
  t328 = (v15223 + v14381)
  t329 = (v15407 * v15405)
  t330 = (v15413 >> 0x20)
  t331 = (v15422 >> 0x3c)
  t332 = (v15415 >> (zext<64>(extract<7:0>(v15424)) & 0x3f))
  t333 = (v15431 ^ v15409)
  t334 = (v15440 * v15405)
  t335 = (v15447 ^ v15401)
  t336 = (v15472 * v15451)
  t337 = -(v15474)
  t338 = (v15490 * v15451)
  t339 = (v15496 ^ v15401)
  t340 = (v15498 ^ v15492)
  t341 = (v15512 * v15451)
  t342 = (v15518 - v15514)
  t343 = extract<63:56>(v2048)
  t344 = extract<55:48>(v2048)
  t345 = extract<47:40>(v2048)
  t346 = extract<39:32>(v2048)
  t347 = extract<31:24>(v2048)
  t348 = extract<23:16>(v2048)
  t349 = extract<15:8>(v2048)
  t350 = extract<63:56>(v2050)
  t351 = extract<55:48>(v2050)
  t352 = extract<47:40>(v2050)
  t353 = extract<39:32>(v2050)
  t354 = extract<31:24>(v2050)
  t355 = extract<23:16>(v2050)
  t356 = extract<15:8>(v2050)
  t357 = extract<63:56>(v2054)
  t358 = extract<55:48>(v2054)
  t359 = extract<47:40>(v2054)
  t360 = extract<39:32>(v2054)
  t361 = extract<31:24>(v2054)
  t362 = extract<23:16>(v2054)
  t363 = extract<15:8>(v2054)
  t364 = extract<63:56>(v2058)
  t365 = extract<55:48>(v2058)
  t366 = extract<47:40>(v2058)
  t367 = extract<39:32>(v2058)
  t368 = extract<31:24>(v2058)
  t369 = extract<23:16>(v2058)
  t370 = extract<15:8>(v2058)
  t371 = extract<63:56>(v2056)
  t372 = extract<55:48>(v2056)
  t373 = extract<47:40>(v2056)
  t374 = extract<39:32>(v2056)
  t375 = extract<31:24>(v2056)
  t376 = extract<23:16>(v2056)
  t377 = extract<15:8>(v2056)
  t378 = extract<63:56>(v2051)
  t379 = extract<55:48>(v2051)
  t380 = extract<47:40>(v2051)
  t381 = extract<39:32>(v2051)
  t382 = extract<31:24>(v2051)
  t383 = extract<23:16>(v2051)
  t384 = extract<15:8>(v2051)
  t385 = extract<63:56>(v2053)
  t386 = extract<55:48>(v2053)
  t387 = extract<47:40>(v2053)
  t388 = extract<39:32>(v2053)
  t389 = extract<31:24>(v2053)
  t390 = extract<23:16>(v2053)
  t391 = extract<15:8>(v2053)
  t392 = extract<63:56>(v2055)
  t393 = extract<55:48>(v2055)
  t394 = extract<47:40>(v2055)
  t395 = extract<39:32>(v2055)
  t396 = extract<31:24>(v2055)
  t397 = extract<23:16>(v2055)
  t398 = extract<15:8>(v2055)
  t399 = extract<63:56>(v2057)
  t400 = extract<55:48>(v2057)
  t401 = extract<47:40>(v2057)
  t402 = extract<39:32>(v2057)
  t403 = extract<31:24>(v2057)
  t404 = extract<23:16>(v2057)
  t405 = extract<15:8>(v2057)
  t406 = extract<63:56>(v2403)
  t407 = extract<55:48>(v2403)
  t408 = extract<47:40>(v2403)
  t409 = extract<39:32>(v2403)
  t410 = extract<31:24>(v2403)
  t411 = extract<23:16>(v2403)
  t412 = extract<15:8>(v2403)
  t413 = extract<63:56>(v2059)
  t414 = extract<55:48>(v2059)
  t415 = extract<47:40>(v2059)
  t416 = extract<39:32>(v2059)
  t417 = extract<31:24>(v2059)
  t418 = extract<23:16>(v2059)
  t419 = extract<15:8>(v2059)
  t420 = extract<63:56>(v2049)
  t421 = extract<55:48>(v2049)
  t422 = extract<47:40>(v2049)
  t423 = extract<39:32>(v2049)
  t424 = extract<31:24>(v2049)
  t425 = extract<23:16>(v2049)
  t426 = extract<15:8>(v2049)
  t427 = extract<63:56>(v3408)
  t428 = extract<55:48>(v3408)
  t429 = extract<47:40>(v3408)
  t430 = extract<39:32>(v3408)
  t431 = extract<31:24>(v3408)
  t432 = extract<23:16>(v3408)
  t433 = extract<15:8>(v3408)
  t434 = extract<63:56>(v3508)
  t435 = extract<55:48>(v3508)
  t436 = extract<47:40>(v3508)
  t437 = extract<39:32>(v3508)
  t438 = extract<31:24>(v3508)
  t439 = extract<23:16>(v3508)
  t440 = extract<15:8>(v3508)
  t441 = extract<63:56>(v3540)
  t442 = extract<55:48>(v3540)
  t443 = extract<47:40>(v3540)
  t444 = extract<39:32>(v3540)
  t445 = extract<31:24>(v3540)
  t446 = extract<23:16>(v3540)
  t447 = extract<15:8>(v3540)
  t448 = extract<63:56>(v3553)
  t449 = extract<55:48>(v3553)
  t450 = extract<47:40>(v3553)
  t451 = extract<39:32>(v3553)
  t452 = extract<31:24>(v3553)
  t453 = extract<23:16>(v3553)
  t454 = extract<15:8>(v3553)
  t455 = extract<63:56>(v3566)
  t456 = extract<55:48>(v3566)
  t457 = extract<47:40>(v3566)
  t458 = extract<39:32>(v3566)
  t459 = extract<31:24>(v3566)
  t460 = extract<23:16>(v3566)
  t461 = extract<15:8>(v3566)
  t462 = extract<63:56>(v3592)
  t463 = extract<55:48>(v3592)
  t464 = extract<47:40>(v3592)
  t465 = extract<39:32>(v3592)
  t466 = extract<31:24>(v3592)
  t467 = extract<23:16>(v3592)
  t468 = extract<15:8>(v3592)
  t469 = extract<63:56>(v3605)
  t470 = extract<55:48>(v3605)
  t471 = extract<47:40>(v3605)
  t472 = extract<39:32>(v3605)
  t473 = extract<31:24>(v3605)
  t474 = extract<23:16>(v3605)
  t475 = extract<15:8>(v3605)
  t476 = extract<63:56>(v3618)
  t477 = extract<55:48>(v3618)
  t478 = extract<47:40>(v3618)
  t479 = extract<39:32>(v3618)
  t480 = extract<31:24>(v3618)
  t481 = extract<23:16>(v3618)
  t482 = extract<15:8>(v3618)
  t483 = extract<63:56>(v3631)
  t484 = extract<55:48>(v3631)
  t485 = extract<47:40>(v3631)
  t486 = extract<39:32>(v3631)
  t487 = extract<31:24>(v3631)
  t488 = extract<23:16>(v3631)
  t489 = extract<15:8>(v3631)
  t490 = extract<63:56>(v3644)
  t491 = extract<55:48>(v3644)
  t492 = extract<47:40>(v3644)
  t493 = extract<39:32>(v3644)
  t494 = extract<31:24>(v3644)
  t495 = extract<23:16>(v3644)
  t496 = extract<15:8>(v3644)
  t497 = extract<63:56>(v7090)
  t498 = extract<55:48>(v7090)
  t499 = extract<47:40>(v7090)
  t500 = extract<39:32>(v7090)
  t501 = extract<31:24>(v7090)
  t502 = extract<23:16>(v7090)
  t503 = extract<15:8>(v7090)
  t504 = extract<63:56>(v7267)
  t505 = extract<55:48>(v7267)
  t506 = extract<47:40>(v7267)
  t507 = extract<39:32>(v7267)
  t508 = extract<31:24>(v7267)
  t509 = extract<23:16>(v7267)
  t510 = extract<15:8>(v7267)
  t511 = extract<63:56>(v7382)
  t512 = extract<55:48>(v7382)
  t513 = extract<47:40>(v7382)
  t514 = extract<39:32>(v7382)
  t515 = extract<31:24>(v7382)
  t516 = extract<23:16>(v7382)
  t517 = extract<15:8>(v7382)
  t518 = (0xc10b93aa | extract<31:0>(v7583))
  t519 = extract<31:0>((v7579 + v7583))
  t520 = (v7593 - v7585)
  t521 = extract<31:0>(v7598)
  t522 = (v7664 & 0x3fffff)
  t523 = (v7593 & 0x3fffff)
  t524 = (v7602 & 0x3fffff)
  t525 = extract<31:0>(v7710)
  t526 = (v7717 & 0x3fffff)
  t527 = extract<31:0>((v7699 + v7710))
  t528 = (extract<31:0>(v7710) | 0xa3118f04)
  t529 = (v7669 - v7677)
  t530 = (v7685 - v7677)
  t531 = (v7728 + extract<31:0>(v7754))
  t532 = (v7773 & 0x3fffff)
  t533 = (v7773 - v7731)
  t534 = (v7792 - extract<31:0>(v7771))
  t535 = (0x3fffff & v7801)
  t536 = (0x28a8c | extract<31:0>(v7834))
  t537 = (v7720 - v7784)
  t538 = (0xa3118f04 + extract<31:0>(v7754))
  t539 = (v7877 & 0x3fffff)
  t540 = (extract<31:0>(v7900) & extract<31:0>(v7754))
  t541 = (v7902 | extract<31:0>(v7875))
  t542 = (v7810 - v7784)
  t543 = extract<63:56>(v7948)
  t544 = extract<55:48>(v7948)
  t545 = extract<47:40>(v7948)
  t546 = extract<39:32>(v7948)
  t547 = extract<31:24>(v7948)
  t548 = extract<23:16>(v7948)
  t549 = extract<15:8>(v7948)
  t550 = extract<63:56>(v7961)
  t551 = extract<55:48>(v7961)
  t552 = extract<47:40>(v7961)
  t553 = extract<39:32>(v7961)
  t554 = extract<31:24>(v7961)
  t555 = extract<23:16>(v7961)
  t556 = extract<15:8>(v7961)
  t557 = extract<63:56>(v7974)
  t558 = extract<55:48>(v7974)
  t559 = extract<47:40>(v7974)
  t560 = extract<39:32>(v7974)
  t561 = extract<31:24>(v7974)
  t562 = extract<23:16>(v7974)
  t563 = extract<15:8>(v7974)
  t564 = (v7731 + extract<31:0>(v7771))
  t565 = -(v7989)
  t566 = (v7998 & 0x3fffff)
  t567 = (extract<31:0>(v8021) & extract<31:0>(v7771))
  t568 = (v8023 | extract<31:0>(v7987))
  t569 = (v8031 + v7852)
  t570 = (0x28a8c + extract<31:0>(v7834))
  t571 = (v8048 + v7910)
  t572 = (v8057 - v8039)
  t573 = extract<63:56>(v8093)
  t574 = extract<55:48>(v8093)
  t575 = extract<47:40>(v8093)
  t576 = extract<39:32>(v8093)
  t577 = extract<31:24>(v8093)
  t578 = extract<23:16>(v8093)
  t579 = extract<15:8>(v8093)
  t580 = (0x28a8c46 | extract<31:0>(v8211))
  t581 = (v8204 - v8197)
  t582 = ((0x28a8c46 + extract<31:0>(v8211)) + zext<?>(v8237))
  t583 = (v8204 - v8252)
  t584 = (v8243 - (v8227 + zext<?>(v8261)))
  t585 = extract<63:56>(v8392)
  t586 = extract<55:48>(v8392)
  t587 = extract<47:40>(v8392)
  t588 = extract<39:32>(v8392)
  t589 = extract<31:24>(v8392)
  t590 = extract<23:16>(v8392)
  t591 = extract<15:8>(v8392)
  t592 = extract<63:56>(v8925)
  t593 = extract<55:48>(v8925)
  t594 = extract<47:40>(v8925)
  t595 = extract<39:32>(v8925)
  t596 = extract<31:24>(v8925)
  t597 = extract<23:16>(v8925)
  t598 = extract<15:8>(v8925)
  t599 = extract<63:56>(v9467)
  t600 = extract<55:48>(v9467)
  t601 = extract<47:40>(v9467)
  t602 = extract<39:32>(v9467)
  t603 = extract<31:24>(v9467)
  t604 = extract<23:16>(v9467)
  t605 = extract<15:8>(v9467)
  t606 = extract<63:56>(v9520)
  t607 = extract<55:48>(v9520)
  t608 = extract<47:40>(v9520)
  t609 = extract<39:32>(v9520)
  t610 = extract<31:24>(v9520)
  t611 = extract<23:16>(v9520)
  t612 = extract<15:8>(v9520)
  t613 = extract<63:56>(v9579)
  t614 = extract<55:48>(v9579)
  t615 = extract<47:40>(v9579)
  t616 = extract<39:32>(v9579)
  t617 = extract<31:24>(v9579)
  t618 = extract<23:16>(v9579)
  t619 = extract<15:8>(v9579)
  t620 = extract<63:56>(v9727)
  t621 = extract<55:48>(v9727)
  t622 = extract<47:40>(v9727)
  t623 = extract<39:32>(v9727)
  t624 = extract<31:24>(v9727)
  t625 = extract<23:16>(v9727)
  t626 = extract<15:8>(v9727)
  t627 = extract<63:56>(v10690)
  t628 = extract<55:48>(v10690)
  t629 = extract<47:40>(v10690)
  t630 = extract<39:32>(v10690)
  t631 = extract<31:24>(v10690)
  t632 = extract<23:16>(v10690)
  t633 = extract<15:8>(v10690)
  t634 = extract<63:56>(v10703)
  t635 = extract<55:48>(v10703)
  t636 = extract<47:40>(v10703)
  t637 = extract<39:32>(v10703)
  t638 = extract<31:24>(v10703)
  t639 = extract<23:16>(v10703)
  t640 = extract<15:8>(v10703)
  t641 = extract<63:56>(v10718)
  t642 = extract<55:48>(v10718)
  t643 = extract<47:40>(v10718)
  t644 = extract<39:32>(v10718)
  t645 = extract<31:24>(v10718)
  t646 = extract<23:16>(v10718)
  t647 = extract<15:8>(v10718)
  t648 = extract<63:56>(v10731)
  t649 = extract<55:48>(v10731)
  t650 = extract<47:40>(v10731)
  t651 = extract<39:32>(v10731)
  t652 = extract<31:24>(v10731)
  t653 = extract<23:16>(v10731)
  t654 = extract<15:8>(v10731)
  t655 = extract<63:56>(v10744)
  t656 = extract<55:48>(v10744)
  t657 = extract<47:40>(v10744)
  t658 = extract<39:32>(v10744)
  t659 = extract<31:24>(v10744)
  t660 = extract<23:16>(v10744)
  t661 = extract<15:8>(v10744)
  t662 = extract<63:56>(v10757)
  t663 = extract<55:48>(v10757)
  t664 = extract<47:40>(v10757)
  t665 = extract<39:32>(v10757)
  t666 = extract<31:24>(v10757)
  t667 = extract<23:16>(v10757)
  t668 = extract<15:8>(v10757)
  t669 = extract<63:56>(v10770)
  t670 = extract<55:48>(v10770)
  t671 = extract<47:40>(v10770)
  t672 = extract<39:32>(v10770)
  t673 = extract<31:24>(v10770)
  t674 = extract<23:16>(v10770)
  t675 = extract<15:8>(v10770)
  t676 = extract<63:56>(v10783)
  t677 = extract<55:48>(v10783)
  t678 = extract<47:40>(v10783)
  t679 = extract<39:32>(v10783)
  t680 = extract<31:24>(v10783)
  t681 = extract<23:16>(v10783)
  t682 = extract<15:8>(v10783)
  t683 = extract<63:56>(v10796)
  t684 = extract<55:48>(v10796)
  t685 = extract<47:40>(v10796)
  t686 = extract<39:32>(v10796)
  t687 = extract<31:24>(v10796)
  t688 = extract<23:16>(v10796)
  t689 = extract<15:8>(v10796)
  t690 = extract<63:56>(v11694)
  t691 = extract<55:48>(v11694)
  t692 = extract<47:40>(v11694)
  t693 = extract<39:32>(v11694)
  t694 = extract<31:24>(v11694)
  t695 = extract<23:16>(v11694)
  t696 = extract<15:8>(v11694)
  t697 = (v11720 - v11727)
  t698 = (extract<31:0>(v11744) & extract<31:0>(v11650))
  t699 = extract<63:56>(v12145)
  t700 = extract<55:48>(v12145)
  t701 = extract<47:40>(v12145)
  t702 = extract<39:32>(v12145)
  t703 = extract<31:24>(v12145)
  t704 = extract<23:16>(v12145)
  t705 = extract<15:8>(v12145)
  t706 = extract<63:56>(v12354)
  t707 = extract<55:48>(v12354)
  t708 = extract<47:40>(v12354)
  t709 = extract<39:32>(v12354)
  t710 = extract<31:24>(v12354)
  t711 = extract<23:16>(v12354)
  t712 = extract<15:8>(v12354)
  t713 = extract<63:56>(v12434)
  t714 = extract<55:48>(v12434)
  t715 = extract<47:40>(v12434)
  t716 = extract<39:32>(v12434)
  t717 = extract<31:24>(v12434)
  t718 = extract<23:16>(v12434)
  t719 = extract<15:8>(v12434)
  t720 = extract<63:56>(v12472)
  t721 = extract<55:48>(v12472)
  t722 = extract<47:40>(v12472)
  t723 = extract<39:32>(v12472)
  t724 = extract<31:24>(v12472)
  t725 = extract<23:16>(v12472)
  t726 = extract<15:8>(v12472)
  t727 = extract<63:56>(v12619)
  t728 = extract<55:48>(v12619)
  t729 = extract<47:40>(v12619)
  t730 = extract<39:32>(v12619)
  t731 = extract<31:24>(v12619)
  t732 = extract<23:16>(v12619)
  t733 = extract<15:8>(v12619)
  t734 = extract<63:56>(v13143)
  t735 = extract<55:48>(v13143)
  t736 = extract<47:40>(v13143)
  t737 = extract<39:32>(v13143)
  t738 = extract<31:24>(v13143)
  t739 = extract<23:16>(v13143)
  t740 = extract<15:8>(v13143)
  t741 = extract<63:56>(v13582)
  t742 = extract<55:48>(v13582)
  t743 = extract<47:40>(v13582)
  t744 = extract<39:32>(v13582)
  t745 = extract<31:24>(v13582)
  t746 = extract<23:16>(v13582)
  t747 = extract<15:8>(v13582)
  t748 = extract<31:0>(v13603)
  t749 = (v13628 & 0x1fffff)
  t750 = (v13613 & 0x1fffff)
  t751 = extract<31:0>(v13669)
  t752 = (v13676 & 0x1fffff)
  t753 = -(v13641)
  t754 = extract<31:0>(v13730)
  t755 = -(extract<31:0>(v13730))
  t756 = (v13687 & 0x1fffff)
  t757 = (v13757 & 0x1fffff)
  t758 = extract<31:0>(v13800)
  t759 = (v13807 & 0x1fffff)
  t760 = extract<31:24>(v13810)
  t761 = extract<23:16>(v13810)
  t762 = extract<15:8>(v13810)
  t763 = (v13790 - v13782)
  t764 = (v13690 + v13934)
  t765 = -(v13937)
  t766 = (v13946 & 0x1fffff)
  t767 = extract<31:0>(v13969)
  t768 = (v13980 & v13934)
  t769 = (v13983 | extract<31:0>(v13932))
  t770 = (v13832 & 0x1fffff)
  t771 = -(v13991)
  t772 = (0x1fffff & v14025)
  t773 = extract<31:0>(v14058)
  t774 = (v14034 - v14009)
  t775 = (v13991 + v13835)
  t776 = -(v14201)
  t777 = (v14210 & 0x1fffff)
  t778 = (((((v14224 == 1) ? 0x1 : 0x0) & ((((~(v13926) & ~(v13930)) == 1) ? 0x1 : 0x0) | (((v13967 == 1) ? 0x1 : 0x0) & v13736))) | (((~(v14162) & ~(v14166)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v14084) ^ extract<7:0>(v14058)))
  t779 = zext<?>(v14249)
  t780 = extract<63:56>(v14381)
  t781 = extract<55:48>(v14381)
  t782 = extract<47:40>(v14381)
  t783 = extract<39:32>(v14381)
  t784 = extract<31:24>(v14381)
  t785 = extract<23:16>(v14381)
  t786 = extract<15:8>(v14381)
  t787 = extract<63:56>(v14420)
  t788 = extract<55:48>(v14420)
  t789 = extract<47:40>(v14420)
  t790 = extract<39:32>(v14420)
  t791 = extract<31:24>(v14420)
  t792 = extract<23:16>(v14420)
  t793 = extract<15:8>(v14420)
  t794 = extract<63:56>(v14335)
  t795 = extract<55:48>(v14335)
  t796 = extract<47:40>(v14335)
  t797 = extract<39:32>(v14335)
  t798 = extract<31:24>(v14335)
  t799 = extract<23:16>(v14335)
  t800 = extract<15:8>(v14335)
  t801 = ((((v14375 == 0) ? 0x1 : 0x0) | 0x1) & 0x45)
  t802 = zext<?>(v14460)
  t803 = extract<63:56>(v14487)
  t804 = extract<55:48>(v14487)
  t805 = extract<47:40>(v14487)
  t806 = extract<39:32>(v14487)
  t807 = extract<31:24>(v14487)
  t808 = extract<23:16>(v14487)
  t809 = extract<15:8>(v14487)
  t810 = extract<63:56>(v14556)
  t811 = extract<55:48>(v14556)
  t812 = extract<47:40>(v14556)
  t813 = extract<39:32>(v14556)
  t814 = extract<31:24>(v14556)
  t815 = extract<23:16>(v14556)
  t816 = extract<15:8>(v14556)
  t817 = extract<63:56>(v14795)
  t818 = extract<55:48>(v14795)
  t819 = extract<47:40>(v14795)
  t820 = extract<39:32>(v14795)
  t821 = extract<31:24>(v14795)
  t822 = extract<23:16>(v14795)
  t823 = extract<15:8>(v14795)
  t824 = extract<63:56>(v15092)
  t825 = extract<55:48>(v15092)
  t826 = extract<47:40>(v15092)
  t827 = extract<39:32>(v15092)
  t828 = extract<31:24>(v15092)
  t829 = extract<23:16>(v15092)
  t830 = extract<15:8>(v15092)
  t831 = extract<63:56>(v15279)
  t832 = extract<55:48>(v15279)
  t833 = extract<47:40>(v15279)
  t834 = extract<39:32>(v15279)
  t835 = extract<31:24>(v15279)
  t836 = extract<23:16>(v15279)
  t837 = extract<15:8>(v15279)
  t838 = extract<63:56>(v15287)
  t839 = extract<55:48>(v15287)
  t840 = extract<47:40>(v15287)
  t841 = extract<39:32>(v15287)
  t842 = extract<31:24>(v15287)
  t843 = extract<23:16>(v15287)
  t844 = extract<15:8>(v15287)
  t845 = extract<63:56>(v15319)
  t846 = extract<55:48>(v15319)
  t847 = extract<47:40>(v15319)
  t848 = extract<39:32>(v15319)
  t849 = extract<31:24>(v15319)
  t850 = extract<23:16>(v15319)
  t851 = extract<15:8>(v15319)
  t852 = extract<63:56>(v15317)
  t853 = extract<55:48>(v15317)
  t854 = extract<47:40>(v15317)
  t855 = extract<39:32>(v15317)
  t856 = extract<31:24>(v15317)
  t857 = extract<23:16>(v15317)
  t858 = extract<15:8>(v15317)
  t859 = extract<7:0>(v15465)
  t860 = (0x2 * extract<7:0>(v15465))
  t861 = (0x3 * extract<7:0>(v15465))
  t862 = (0x4 * extract<7:0>(v15465))
  t863 = (0x5 * extract<7:0>(v15465))
  t864 = (0x6 * extract<7:0>(v15465))
  t865 = (0x7 * extract<7:0>(v15465))
  t866 = (0x8 * extract<7:0>(v15465))
  t867 = (0x9 * extract<7:0>(v15465))
  t868 = (0xa * extract<7:0>(v15465))
  t869 = (0xb * extract<7:0>(v15465))
  t870 = (0xc * extract<7:0>(v15465))
  t871 = (0xd * extract<7:0>(v15465))
  t872 = (0xe * extract<7:0>(v15465))
  t873 = (0xf * extract<7:0>(v15465))
  t874 = (0x10 * extract<7:0>(v15465))
  t875 = (0x11 * extract<7:0>(v15465))
  t876 = (0x12 * extract<7:0>(v15465))
  t877 = (0x13 * extract<7:0>(v15465))
  t878 = (0x14 * extract<7:0>(v15465))
  t879 = (0x15 * extract<7:0>(v15465))
  t880 = (0x16 * extract<7:0>(v15465))
  t881 = (0x17 * extract<7:0>(v15465))
  t882 = (0x18 * extract<7:0>(v15465))
  t883 = (0x19 * extract<7:0>(v15465))
  t884 = (0x1a * extract<7:0>(v15465))
  t885 = (0x1b * extract<7:0>(v15465))
  t886 = (0x1c * extract<7:0>(v15465))
  t887 = (0x1d * extract<7:0>(v15465))
  t888 = (0x1e * extract<7:0>(v15465))
  t889 = (0x1f * extract<7:0>(v15465))
  t890 = (0x20 * extract<7:0>(v15465))
  t891 = (0x21 * extract<7:0>(v15465))
  t892 = (0x22 * extract<7:0>(v15465))
  t893 = (0x23 * extract<7:0>(v15465))
  t894 = (0x24 * extract<7:0>(v15465))
  t895 = (0x25 * extract<7:0>(v15465))
  t896 = (0x26 * extract<7:0>(v15465))
  t897 = (0x27 * extract<7:0>(v15465))
  t898 = (0x28 * extract<7:0>(v15465))
  t899 = (0x29 * extract<7:0>(v15465))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410a42b9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c69ba7: mov rbp, rsp
    rbp = v2770;

    // 0x140c69bb1: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140c69bb9: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140c69bc1: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x140c69c4c: imul rsi, rdi
    rsi = v2937;

    // 0x140c69c72: mov rdi, r9
    rdi = v2794;

    // 0x140c69c75: xor rdi, rsi
    rdi = v2984;

    // 0x140c69c7c: mov rcx, rdi
    rcx = v2995;

    // 0x140c69c83: mov r8, rdi
    r8 = v2995;

    // 0x140c69c94: mov rbx, r8
    rbx = v3031;

    // 0x140c69ca1: mov rdi, r9
    rdi = v2794;

    // 0x140c69ca4: xor r9, r8
    r9 = v3037;

    // 0x140c69cab: mov rcx, r9
    rcx = v3048;

    // 0x140c69cb2: mov rsi, r9
    rsi = v3048;

    // 0x140c69cb9: shr rsi, cl
    rsi = v3063;

    // 0x140c69cc6: mov r11, rdi
    r11 = v3039;

    // 0x140c69cc9: mov r15, rdi
    r15 = v3039;

    // 0x140c69ccc: xor r11, r10
    r11 = v3077;

    // 0x140c69cd3: mov rcx, r11
    rcx = v3090;

    // 0x140c69cda: mov rdi, r11
    rdi = v3090;

    // 0x140c69ce1: shr rdi, cl
    rdi = v3105;

    // 0x140c69cfc: mov r9, r15
    r9 = v3081;

    // 0x140c69cff: xor r9, r8
    r9 = v3141;

    // 0x140c69d06: mov rcx, r9
    rcx = v3152;

    // 0x140c69d0d: mov r10, r9
    r10 = v3152;

    // 0x140c69db5: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x140c69dba: mov r8, rcx
    r8 = v3359;

    // 0x140c69dd3: mov rcx, r9
    rcx = v3429;

    // 0x140c69dd6: sub rcx, rdi
    rcx = t1;

    // 0x140c69de5: add rcx, r10
    rcx = t2;

    // 0x140c69df3: sub r9, rcx
    r9 = v3429;

    // 0x140c69dfd: mov rcx, r9
    rcx = v3479;

    // 0x140c69e00: sub rcx, rdi
    rcx = t1;

    // 0x140c69e03: add rcx, qword ptr [r12 + 0x158]
    rcx = t3;

    // 0x140c69e12: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140c69e1d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140c69e29: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140c69e35: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140c69e44: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140c69e53: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140c69e62: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140c69e71: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140c69e80: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140c69e8f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140c69ed2: mov rcx, r13
    rcx = v2792;

    // 0x140c69ef7: mov rax, rsi
    rax = v3659;

    // 0x140c69f04: mov rdi, rax
    rdi = v3745;

    // 0x140c69f07: mov r9, rax
    r9 = v3745;

    // 0x140c69f18: mov rax, rdi
    rax = v3792;

    // 0x140c69f1f: or rax, rsi
    rax = v3757;

    // 0x140c69f22: mov rsi, r9
    rsi = v3766;

    // 0x140c69f4d: lea rsi, [rcx + r11]
    rsi = v3702;

    // 0x140c69f54: add rax, r8
    rax = v3874;

    // 0x140c69f57: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2868;

    // 0x140c69f5f: add rsi, rax
    rsi = v3872;

    // 0x140c69f62: add rax, rcx
    rax = v3741;

    // 0x140c69f72: mov rbx, r15
    rbx = v3081;

    // 0x140c69f75: mov rdi, r15
    rdi = v3081;

    // 0x140c69fb5: mov rcx, r8
    rcx = v3954;

    // 0x140c69fbc: add rcx, rdi
    rcx = v3983;

    // 0x140c69fcd: mov rsi, r15
    rsi = v3081;

    // 0x140c69fd0: xor rsi, rax
    rsi = v4039;

    // 0x140c69fd7: mov rcx, rsi
    rcx = v4050;

    // 0x140c69fde: mov rdx, rsi
    rdx = v4050;

    // 0x140c69ff5: mov rdi, r15
    rdi = v3081;

    // 0x140c69ff8: xor rdi, rsi
    rdi = v4086;

    // 0x140c69fff: mov rcx, rdi
    rcx = v4097;

    // 0x140c6a006: mov r8, rdi
    r8 = v4097;

    // 0x140c6a00d: shr r8, cl
    r8 = v4112;

    // 0x140c6a022: mov rax, r13
    rax = v4141;

    // 0x140c6a025: sub rax, r9
    rax = v4143;

    // 0x140c6a052: mov rdi, r15
    rdi = v3081;

    // 0x140c6a055: xor rdi, rsi
    rdi = v4191;

    // 0x140c6a05c: mov rcx, rdi
    rcx = v4202;

    // 0x140c6a063: mov r8, rdi
    r8 = v4202;

    // 0x140c6a0a8: mov rdi, r15
    rdi = v3081;

    // 0x140c6a0ab: xor rdi, rsi
    rdi = v4303;

    // 0x140c6a0b2: mov rcx, rdi
    rcx = v4314;

    // 0x140c6a0b9: mov r8, rdi
    r8 = v4314;

    // 0x140c6a0f4: imul rax, rdx
    rax = v4145;

    // 0x140c6a0f8: mov r8, rdx
    r8 = v4394;

    // 0x140c6a0ff: mov rcx, rdx
    rcx = v4407;

    // 0x140c6a109: sub rcx, r9
    rcx = v4409;

    // 0x140c6a10f: add rax, r9
    rax = v4401;

    // 0x140c6a112: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2904;

    // 0x140c6a116: imul rcx, rdi
    rcx = v4430;

    // 0x140c6a12c: mov r11, r13
    r11 = v4141;

    // 0x140c6a136: imul r11, r8
    r11 = v4489;

    // 0x140c6a141: mov r9, rdx
    r9 = v4407;

    // 0x140c6a144: mov rsi, rdx
    rsi = v4407;

    // 0x140c6a14d: imul r9, rdi
    r9 = v4524;

    // 0x140c6a162: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3579;

    // 0x140c6a16c: mov rcx, r13
    rcx = v4558;

    // 0x140c6a192: imul rdx, r8
    rdx = v4578;

    // 0x140c6a1aa: mov r12, r13
    r12 = v4558;

    // 0x140c6a1ba: mov rax, rbx
    rax = v3921;

    // 0x140c6a1bd: xor rax, r10
    rax = v4654;

    // 0x140c6a1c4: mov rcx, rax
    rcx = v4665;

    // 0x140c6a1cb: mov rdx, rax
    rdx = v4665;

    // 0x140c6a1f3: mov r10, rbx
    r10 = v3921;

    // 0x140c6a1f6: xor r10, rax
    r10 = v4715;

    // 0x140c6a1fd: mov rcx, r10
    rcx = v4726;

    // 0x140c6a204: mov r12, r10
    r12 = v4726;

    // 0x140c6a222: mov rax, rbx
    rax = v3921;

    // 0x140c6a229: xor rax, r14
    rax = v4773;

    // 0x140c6a230: mov rcx, rax
    rcx = v4795;

    // 0x140c6a237: mov r10, rax
    r10 = v4795;

    // 0x140c6a269: mov r14, qword ptr [rbp - 0x60]
    r14 = v2868;

    // 0x140c6a273: or rdx, rcx
    rdx = v4826;

    // 0x140c6a283: mov r10, rbx
    r10 = v3921;

    // 0x140c6a286: xor r10, rdx
    r10 = v4890;

    // 0x140c6a28d: mov rcx, r10
    rcx = v4901;

    // 0x140c6a294: mov rbx, r10
    rbx = v4901;

    // 0x140c6a2ca: imul r8, rcx
    r8 = v4696;

    // 0x140c6a2ce: mov r11, rcx
    r11 = v4975;

    // 0x140c6a2d7: sub rsi, rdi
    rsi = v4996;

    // 0x140c6a2eb: lea rcx, [rdi + rbx]
    rcx = v5022;

    // 0x140c6a2ef: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2838;

    // 0x140c6a30c: mov r9, qword ptr [rbp - 0x50]
    r9 = v2796;

    // 0x140c6a313: mov rax, r13
    rax = v4558;

    // 0x140c6a326: mov rax, qword ptr [rbp - 0xe8]
    rax = v3618;

    // 0x140c6a32d: sub rax, rbx
    rax = t4;

    // 0x140c6a330: mov r10, qword ptr [rbp - 0x80]
    r10 = v2982;

    // 0x140c6a33b: sub rdx, rax
    rdx = v5092;

    // 0x140c6a34b: mov r8, qword ptr [rbp - 0x88]
    r8 = v4405;

    // 0x140c6a352: imul rsi, r8
    rsi = v5068;

    // 0x140c6a37d: imul rsi, r11
    rsi = v5151;

    // 0x140c6a381: sub rdx, rax
    rdx = v5159;

    // 0x140c6a387: add rax, rbx
    rax = v5022;

    // 0x140c6a38a: mov rbx, r14
    rbx = v4868;

    // 0x140c6a391: add rax, rcx
    rax = v5198;

    // 0x140c6a394: sub rdx, rcx
    rdx = v5190;

    // 0x140c6a3a8: mov r13, rdi
    r13 = v5026;

    // 0x140c6a3c3: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3704;

    // 0x140c6a3e7: mov r15, r9
    r15 = v5047;

    // 0x140c6a3f5: mov rcx, rsi
    rcx = v5299;

    // 0x140c6a3f8: mov r9, rsi
    r9 = v5299;

    // 0x140c6a40b: imul rsi, r8
    rsi = v5321;

    // 0x140c6a416: sub rdx, rax
    rdx = v5337;

    // 0x140c6a44d: add r9, rax
    r9 = v5406;

    // 0x140c6a450: sub rdx, rax
    rdx = v5398;

    // 0x140c6a453: imul rsi, r11
    rsi = v5390;

    // 0x140c6a45e: add r9, rcx
    r9 = v5408;

    // 0x140c6a461: sub rdx, rcx
    rdx = v5428;

    // 0x140c6a48b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3579;

    // 0x140c6a4ac: sub rsi, rdx
    rsi = v5512;

    // 0x140c6a4bc: add rdx, r14
    rdx = v5244;

    // 0x140c6a4c3: add rdi, rdx
    rdi = v5542;

    // 0x140c6a4d0: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3921;

    // 0x140c6a4d4: xor rsi, rdx
    rsi = v5562;

    // 0x140c6a4db: mov rcx, rsi
    rcx = v5573;

    // 0x140c6a4e2: mov r8, rsi
    r8 = v5573;

    // 0x140c6a505: mov r14, qword ptr [rbp - 0x40]
    r14 = v3454;

    // 0x140c6a509: mov rdx, r14
    rdx = v5630;

    // 0x140c6a513: mov rcx, rdx
    rcx = v5641;

    // 0x140c6a51a: mov rsi, rdx
    rsi = v5641;

    // 0x140c6a528: mov r11, r8
    r11 = v5670;

    // 0x140c6a543: mov rdi, r14
    rdi = v5630;

    // 0x140c6a54d: mov rcx, rdi
    rcx = v5712;

    // 0x140c6a554: mov rax, rdi
    rax = v5712;

    // 0x140c6a57f: mov r8, r14
    r8 = v5630;

    // 0x140c6a589: mov rcx, r8
    rcx = v5779;

    // 0x140c6a590: mov rsi, r8
    rsi = v5779;

    // 0x140c6a5ae: mov r8, r14
    r8 = v5630;

    // 0x140c6a5b8: mov rcx, r8
    rcx = v5837;

    // 0x140c6a5bf: mov r9, r8
    r9 = v5837;

    // 0x140c6a5fd: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3359;

    // 0x140c6a61d: sub rsi, rdx
    rsi = v5938;

    // 0x140c6a63a: mov r9, rcx
    r9 = v5967;

    // 0x140c6a64b: mov r8, r14
    r8 = v5630;

    // 0x140c6a655: mov rcx, r8
    rcx = v5998;

    // 0x140c6a658: mov r11, r8
    r11 = v5998;

    // 0x140c6a670: add rsi, rdx
    rsi = v5921;

    // 0x140c6a673: sub r8, rsi
    r8 = v6038;

    // 0x140c6a687: add rdx, rsi
    rdx = v6045;

    // 0x140c6a694: mov r10, qword ptr [rbp - 0xf8]
    r10 = v4958;

    // 0x140c6a69b: mov rdi, r10
    rdi = v6085;

    // 0x140c6a6a5: mov rcx, rdi
    rcx = v6096;

    // 0x140c6a6ac: mov rax, rdi
    rax = v6096;

    // 0x140c6a6c0: mov r9, r10
    r9 = v6085;

    // 0x140c6a6c3: mov r11, r10
    r11 = v6085;

    // 0x140c6a6cd: mov rcx, r9
    rcx = v6138;

    // 0x140c6a6d4: mov r10, r9
    r10 = v6138;

    // 0x140c6a6db: shr r10, cl
    r10 = v6153;

    // 0x140c6a6fc: mov r14, rcx
    r14 = v6198;

    // 0x140c6a710: mov rdi, r11
    rdi = v6129;

    // 0x140c6a713: mov r10, r11
    r10 = v6129;

    // 0x140c6a71d: mov rcx, rdi
    rcx = v6231;

    // 0x140c6a724: mov r9, rdi
    r9 = v6231;

    // 0x140c6a744: sub rdi, rdx
    rdi = v6280;

    // 0x140c6a77b: mov rcx, r10
    rcx = v6348;

    // 0x140c6a782: mov r11, r10
    r11 = v6348;

    // 0x140c6a7b5: mov r8, rbx
    r8 = v5206;

    // 0x140c6a7c9: mov r14, r8
    r14 = v6454;

    // 0x140c6a7da: mov rax, qword ptr [rbp - 0x48]
    rax = v3921;

    // 0x140c6a7de: mov r9, rax
    r9 = v6476;

    // 0x140c6a7e1: xor r9, r8
    r9 = v6474;

    // 0x140c6a7e8: mov rcx, r9
    rcx = v6487;

    // 0x140c6a7ef: mov r10, r9
    r10 = v6487;

    // 0x140c6a7f6: shr r10, cl
    r10 = v6502;

    // 0x140c6a80b: mov rcx, r10
    rcx = v6527;

    // 0x140c6a80e: sub rcx, rdx
    rcx = v6545;

    // 0x140c6a811: sub rcx, rdi
    rcx = v6547;

    // 0x140c6a824: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2838;

    // 0x140c6a82a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4986;

    // 0x140c6a83a: mov r10, rax
    r10 = v6476;

    // 0x140c6a83d: xor r10, r9
    r10 = v6593;

    // 0x140c6a844: mov rcx, r10
    rcx = v6604;

    // 0x140c6a84b: mov r11, r10
    r11 = v6604;

    // 0x140c6a86e: add rcx, rdx
    rcx = v6075;

    // 0x140c6a871: mov r9, r11
    r9 = v6644;

    // 0x140c6a874: sub r9, rdx
    r9 = v6676;

    // 0x140c6a877: sub r9, rdi
    r9 = v6678;

    // 0x140c6a87a: sub r9, r8
    r9 = v6686;

    // 0x140c6a887: sub rdx, rcx
    rdx = v6702;

    // 0x140c6a892: sub r9, rdx
    r9 = v6694;

    // 0x140c6a8a2: add rcx, qword ptr [rbp - 0x118]
    rcx = v3527;

    // 0x140c6a8a9: add rcx, rdx
    rcx = v6736;

    // 0x140c6a8bd: mov rbx, rsi
    rbx = v6586;

    // 0x140c6a8c0: add rdx, rdi
    rdx = v6754;

    // 0x140c6a8c7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3540;

    // 0x140c6a8e0: mov rdi, rdx
    rdi = v6795;

    // 0x140c6a8e3: sub rdi, r11
    rdi = t5;

    // 0x140c6a8e6: add rdi, qword ptr [rbp - 0x110]
    rdi = t6;

    // 0x140c6a8f2: sub rdx, rdi
    rdx = v6795;

    // 0x140c6a8fe: mov r8, qword ptr [rbp - 0xd0]
    r8 = v5032;

    // 0x140c6a905: mov r9, r8
    r9 = v6846;

    // 0x140c6a917: mov rcx, rdx
    rcx = v6821;

    // 0x140c6a91a: sub rcx, r11
    rcx = t5;

    // 0x140c6a91d: add r9, rcx
    r9 = t7;

    // 0x140c6a920: add r8, rcx
    r8 = t8;

    // 0x140c6a931: imul r10, r11
    r10 = t9;

    // 0x140c6a935: add r10, rdx
    r10 = v6913;

    // 0x140c6a938: mov rcx, rdx
    rcx = v6821;

    // 0x140c6a93b: mov r15, qword ptr [rbp - 0x10]
    r15 = v5967;

    // 0x140c6a943: sub r9, rcx
    r9 = v6891;

    // 0x140c6a946: mov r12, qword ptr [rbp - 0x40]
    r12 = v6290;

    // 0x140c6a94e: sub r8, rcx
    r8 = v6899;

    // 0x140c6a951: sub r10, rcx
    r10 = v6917;

    // 0x140c6a954: add rcx, r9
    rcx = v6943;

    // 0x140c6a957: sub r8, r9
    r8 = v6947;

    // 0x140c6a95a: sub r10, r9
    r10 = v6955;

    // 0x140c6a95d: mov r9, r13
    r9 = v6909;

    // 0x140c6a960: add r9, r11
    r9 = v6787;

    // 0x140c6a963: add r9, rdi
    r9 = v6989;

    // 0x140c6a966: sub rdx, rcx
    rdx = v6821;

    // 0x140c6a969: add r9, rcx
    r9 = v6997;

    // 0x140c6a96c: mov rax, qword ptr [rbp - 0x60]
    rax = v6454;

    // 0x140c6a974: sub r8, rdx
    r8 = v6971;

    // 0x140c6a977: sub r10, rdx
    r10 = v6979;

    // 0x140c6a97a: add r9, rdx
    r9 = v7013;

    // 0x140c6a97d: mov rsi, r14
    rsi = v6712;

    // 0x140c6a988: sub r10, r8
    r10 = v7035;

    // 0x140c6a98b: add r9, r8
    r9 = v7043;

    // 0x140c6a98e: mov r13, rbx
    r13 = v6766;

    // 0x140c6a995: add r9, r10
    r9 = v7076;

    // 0x140c6a9a9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3412;

    // 0x140c6a9b1: mov r14, qword ptr [rbp - 0x148]
    r14 = v3408;

    // 0x140c6a9b8: imul rdx, r14
    rdx = t10;

    // 0x140c6a9bc: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3479;

    // 0x140c6a9c3: add rdx, rdi
    rdx = v7119;

    // 0x140c6a9c6: mov rcx, rdi
    rcx = v7123;

    // 0x140c6a9cd: mov r11, qword ptr [rbp - 0x158]
    r11 = v3508;

    // 0x140c6a9d4: sub r11, rdi
    r11 = v7139;

    // 0x140c6a9d7: mov r8, r11
    r8 = v7141;

    // 0x140c6a9e2: sub rcx, r9
    rcx = v7133;

    // 0x140c6a9e9: sub r11, r8
    r11 = v7141;

    // 0x140c6a9ec: sub r11, rcx
    r11 = v7169;

    // 0x140c6a9ef: sub rdx, rdi
    rdx = v7125;

    // 0x140c6a9f2: sub rdx, r8
    rdx = v7185;

    // 0x140c6a9f5: mov rax, rbx
    rax = v7113;

    // 0x140c6a9f8: add rax, r14
    rax = v7117;

    // 0x140c6a9fb: add rax, qword ptr [rbp - 0x160]
    rax = v7203;

    // 0x140c6aa02: add rax, r9
    rax = v7211;

    // 0x140c6aa09: sub rdx, r11
    rdx = v7193;

    // 0x140c6aa0c: sub rdx, rcx
    rdx = v7231;

    // 0x140c6aa0f: add rax, rcx
    rax = v7219;

    // 0x140c6aa12: add rax, r11
    rax = v7247;

    // 0x140c6aa19: add rax, rdx
    rax = v7255;

    // 0x140c6aa20: mov rax, qword ptr [rbp - 0x48]
    rax = v3921;

    // 0x140c6aa24: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3553;

    // 0x140c6aa2b: sub r9, rax
    r9 = v7288;

    // 0x140c6aa45: or rcx, r13
    rcx = v7313;

    // 0x140c6aa4c: imul rcx, r9
    rcx = v7290;

    // 0x140c6aa50: mov rsi, rcx
    rsi = v7338;

    // 0x140c6aa58: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3678;

    // 0x140c6aa5f: mov rdx, r9
    rdx = v7353;

    // 0x140c6aa62: or rdx, rcx
    rdx = v7355;

    // 0x140c6aa65: mov r11, rdx
    r11 = v7357;

    // 0x140c6aa68: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4269;

    // 0x140c6aa6f: or rcx, qword ptr [rbp - 0x140]
    rcx = v4169;

    // 0x140c6aa7d: add rsi, rax
    rsi = v7342;

    // 0x140c6aa8d: or rcx, qword ptr [rbp - 0x130]
    rcx = v4363;

    // 0x140c6aa9b: mov rax, qword ptr [rbp - 0x120]
    rax = v6397;

    // 0x140c6aab6: mov rdx, rax
    rdx = v7455;

    // 0x140c6aaf7: mov rax, qword ptr [rbp - 0x38]
    rax = v2792;

    // 0x140c6ab03: add rdx, rax
    rdx = v7550;

    // 0x140c6ab0d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5032;

    // 0x140c6ab16: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3566;

    // 0x140c6ab1d: or eax, ecx
    rax = t11;

    // 0x140c6ab1f: lea esi, [rdx + rcx]
    rsi = t12;

    // 0x140c6ab22: mov r9, rdx
    r9 = v7579;

    // 0x140c6ab25: mov rdi, rcx
    rdi = v7583;

    // 0x140c6ab28: mov ecx, esi
    rcx = t12;

    // 0x140c6ab2a: sub esi, eax
    rsi = t13;

    // 0x140c6ab3e: mov r13, qword ptr [rbp - 0x170]
    r13 = v3592;

    // 0x140c6ab45: sub r13, rax
    r13 = t14;

    // 0x140c6ab52: add r13, rax
    r13 = t15;

    // 0x140c6ab55: mov r15, qword ptr [rbp - 0x10]
    r15 = v5967;

    // 0x140c6ab59: or r15, r11
    r15 = v7364;

    // 0x140c6ab5c: imul r15, r13
    r15 = v7643;

    // 0x140c6ab60: mov edx, edi
    rdx = t16;

    // 0x140c6ab67: and edx, eax
    rdx = t17;

    // 0x140c6ab69: and ecx, eax
    rcx = t18;

    // 0x140c6ab6b: and esi, eax
    rsi = t19;

    // 0x140c6ab73: mov r8, r9
    r8 = v7596;

    // 0x140c6ab76: mov rax, r9
    rax = v7596;

    // 0x140c6ab7d: mov r12, rdi
    r12 = v7598;

    // 0x140c6ab80: mov r14, rdi
    r14 = v7598;

    // 0x140c6ab83: shr r12, 0x16
    r12 = t20;

    // 0x140c6ab87: mov r9d, r12d
    r9 = t21;

    // 0x140c6ab8a: and r9d, r10d
    r9 = t22;

    // 0x140c6ab8d: lea r11d, [r8 + r12]
    r11 = t23;

    // 0x140c6ab91: or r12d, r8d
    r12 = t24;

    // 0x140c6ab98: seta dil
    rdi = t25;

    // 0x140c6aba0: seta bl
    rbx = t26;

    // 0x140c6aba3: add r11d, edi
    r11 = t27;

    // 0x140c6aba6: mov ecx, r11d
    rcx = t27;

    // 0x140c6aba9: and ecx, r10d
    rcx = t28;

    // 0x140c6abac: sub r11d, r12d
    r11 = t29;

    // 0x140c6abaf: sub r11d, ebx
    r11 = t30;

    // 0x140c6abb2: and r10d, r11d
    r10 = t31;

    // 0x140c6abb5: shl r11, 0x16
    r11 = t32;

    // 0x140c6abb9: or rsi, r11
    rsi = t33;

    // 0x140c6abbc: mov rdx, r14
    rdx = v7708;

    // 0x140c6abbf: shr rdx, 0x2c
    rdx = t34;

    // 0x140c6abc3: mov r11, rax
    r11 = v7697;

    // 0x140c6abcd: or r14d, edx
    r14 = t35;

    // 0x140c6abd5: seta al
    rax = t36;

    // 0x140c6abd8: add r8d, edi
    r8 = t37;

    // 0x140c6abe5: sete r9b
    r9 = t38;

    // 0x140c6abe9: and r9d, edi
    r9 = t39;

    // 0x140c6abec: or r9d, eax
    r9 = t40;

    // 0x140c6abf4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x140c6abf8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v6768;

    // 0x140c6abff: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7090;

    // 0x140c6ac0a: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7267;

    // 0x140c6ac12: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7382;

    // 0x140c6ac1d: seta al
    rax = t41;

    // 0x140c6ac20: add r12d, ebx
    r12 = t42;

    // 0x140c6ac23: neg r12d
    r12 = t43;

    // 0x140c6ac2f: sete cl
    rcx = t44;

    // 0x140c6ac32: and ecx, ebx
    rcx = t45;

    // 0x140c6ac34: or ecx, eax
    rcx = t46;

    // 0x140c6ac36: add ecx, r14d
    rcx = t47;

    // 0x140c6ac39: add r11d, edx
    r11 = t48;

    // 0x140c6ac3c: add r11d, r9d
    r11 = t49;

    // 0x140c6ac3f: sub r11d, ecx
    r11 = t50;

    // 0x140c6ac4c: and rsi, rax
    rsi = t51;

    // 0x140c6ac4f: shl r11, 0x2c
    r11 = t52;

    // 0x140c6ac53: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7613;

    // 0x140c6ac57: add rcx, r15
    rcx = t53;

    // 0x140c6ac68: sub r12, rcx
    r12 = t54;

    // 0x140c6ac6b: add rsi, r12
    rsi = t55;

    // 0x140c6ac6e: add rsi, r11
    rsi = t56;

    // 0x140c6ac71: mov r14, qword ptr [rbp - 0x40]
    r14 = v6290;

    // 0x140c6ac79: add r15, rsi
    r15 = v7660;

    // 0x140c6ac7c: sub r13, r15
    r13 = t57;

    // 0x140c6ac7f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v5032;

    // 0x140c6ac86: mov rcx, r10
    rcx = v8160;

    // 0x140c6ac89: mov r9, qword ptr [rbp - 0x100]
    r9 = v3566;

    // 0x140c6ac90: or rcx, r9
    rcx = t58;

    // 0x140c6ac93: lea rax, [r10 + r9]
    rax = t59;

    // 0x140c6ac97: mov rdx, rax
    rdx = v8173;

    // 0x140c6ac9a: sub rax, rcx
    rax = t60;

    // 0x140c6ac9d: mov r11, qword ptr [rbp - 0x60]
    r11 = v6454;

    // 0x140c6aca1: mov rcx, r11
    rcx = v8185;

    // 0x140c6acb2: mov r8, r9
    r8 = v8164;

    // 0x140c6acb5: and r8, rdi
    r8 = t61;

    // 0x140c6acb8: and rdx, rdi
    rdx = t62;

    // 0x140c6acbb: shr r9, 0x24
    r9 = t63;

    // 0x140c6acc6: or ebx, r9d
    rbx = t64;

    // 0x140c6accc: adc r10d, r9d
    r10 = t65;

    // 0x140c6accf: and rax, rdi
    rax = t66;

    // 0x140c6acd5: sbb r10d, ebx
    r10 = t67;

    // 0x140c6acd8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7560;

    // 0x140c6acdf: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2673;

    // 0x140c6acea: add rax, r12
    rax = t68;

    // 0x140c6aced: shl r10, 0x24
    r10 = t69;

    // 0x140c6acf1: add rax, r10
    rax = t70;

    // 0x140c6acf4: sub rax, rcx
    rax = v8306;

    // 0x140c6acf7: sub rax, rsi
    rax = v8314;

    // 0x140c6acfa: add rsi, qword ptr [rbp - 0x38]
    rsi = v8093;

    // 0x140c6acfe: sub r13, rcx
    r13 = v8152;

    // 0x140c6ad01: add rsi, rcx
    rsi = v8330;

    // 0x140c6ad04: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6712;

    // 0x140c6ad0c: sub r13, rax
    r13 = v8338;

    // 0x140c6ad0f: add rsi, rax
    rsi = v8346;

    // 0x140c6ad1c: add rax, rsi
    rax = t71;

    // 0x140c6ad1f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7084;

    // 0x140c6ad27: add rax, r13
    rax = v8378;

    // 0x140c6ad2a: mov rsi, rdi
    rsi = v8278;

    // 0x140c6ad34: mov rax, qword ptr [rbp - 0x10]
    rax = v5967;

    // 0x140c6ad38: or rax, r14
    rax = v8138;

    // 0x140c6ad3b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v7364;

    // 0x140c6ad42: or r8, rdx
    r8 = v8422;

    // 0x140c6ad45: or r8, rcx
    r8 = v8424;

    // 0x140c6ad48: or r8, rax
    r8 = v8431;

    // 0x140c6ad4b: mov rdi, rax
    rdi = v8415;

    // 0x140c6ad52: or r8, r11
    r8 = v8438;

    // 0x140c6ad55: mov r13, r11
    r13 = v8185;

    // 0x140c6ad58: imul r8, qword ptr [rbp - 0x180]
    r8 = v3954;

    // 0x140c6ad6e: mov r9, qword ptr [rbp - 0x190]
    r9 = v3328;

    // 0x140c6ad75: or r9, qword ptr [rbp - 0x28]
    r9 = v8490;

    // 0x140c6ad80: or r9, qword ptr [rbp - 0x1a0]
    r9 = v8499;

    // 0x140c6ad91: mov rcx, qword ptr [rbp - 0x188]
    rcx = v3605;

    // 0x140c6ad98: mov rax, rcx
    rax = v8515;

    // 0x140c6ad9b: imul rax, rsi
    rax = t72;

    // 0x140c6ad9f: or r9, rdi
    r9 = v8506;

    // 0x140c6ada2: imul r9, rcx
    r9 = v8515;

    // 0x140c6ada6: mov r12, rcx
    r12 = v8515;

    // 0x140c6adac: imul rsi, r9
    rsi = t73;

    // 0x140c6adba: imul r9, rdi
    r9 = t74;

    // 0x140c6adbe: add r9, rax
    r9 = t75;

    // 0x140c6adcb: mov r15, qword ptr [rbp - 0x48]
    r15 = v3921;

    // 0x140c6adcf: mov r8, r15
    r8 = v8563;

    // 0x140c6add2: xor r8, rax
    r8 = v8561;

    // 0x140c6add9: mov rcx, r8
    rcx = v8574;

    // 0x140c6ade0: mov r11, r8
    r11 = v8574;

    // 0x140c6adf4: mov r14, r15
    r14 = v8563;

    // 0x140c6adf7: xor r14, rbx
    r14 = v8603;

    // 0x140c6adfe: mov rcx, r14
    rcx = v8614;

    // 0x140c6ae05: mov r10, r14
    r10 = v8614;

    // 0x140c6ae4c: imul rax, r12
    rax = t76;

    // 0x140c6ae50: imul r12, rdi
    r12 = t77;

    // 0x140c6ae54: add rax, rsi
    rax = t78;

    // 0x140c6ae57: add r11, rax
    r11 = v8707;

    // 0x140c6ae5e: sub rsi, r11
    rsi = v8543;

    // 0x140c6ae61: add rsi, r12
    rsi = t79;

    // 0x140c6ae6e: mov r8, r15
    r8 = v8563;

    // 0x140c6ae71: xor r8, rdi
    r8 = v8743;

    // 0x140c6ae78: mov rcx, r8
    rcx = v8754;

    // 0x140c6ae7f: mov rbx, r8
    rbx = v8754;

    // 0x140c6ae9a: mov r8, r15
    r8 = v8563;

    // 0x140c6ae9d: xor r8, rdi
    r8 = v8794;

    // 0x140c6aea4: mov rcx, r8
    rcx = v8805;

    // 0x140c6aea7: mov r14, r8
    r14 = v8805;

    // 0x140c6aeda: add rcx, rax
    rcx = t80;

    // 0x140c6aee2: sub rcx, rsi
    rcx = v8867;

    // 0x140c6aee5: sub rcx, r11
    rcx = v8879;

    // 0x140c6aef2: add rax, rcx
    rax = t81;

    // 0x140c6aef5: add r11, r9
    r11 = v8553;

    // 0x140c6aef8: add r11, rsi
    r11 = v8905;

    // 0x140c6af00: add r11, rax
    r11 = v8913;

    // 0x140c6af03: mov rax, qword ptr [rbp - 0x70]
    rax = v2673;

    // 0x140c6af29: mov rax, qword ptr [rbp - 0xe8]
    rax = v3618;

    // 0x140c6af30: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4958;

    // 0x140c6af37: sub rdx, rax
    rdx = t82;

    // 0x140c6af3a: mov r8, qword ptr [rbp - 0x40]
    r8 = v6290;

    // 0x140c6af42: sub rcx, rax
    rcx = t83;

    // 0x140c6af45: sub rcx, rdx
    rcx = v8979;

    // 0x140c6af52: add rbx, rcx
    rbx = t84;

    // 0x140c6af59: add rbx, rdx
    rbx = v8975;

    // 0x140c6af77: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3359;

    // 0x140c6af7e: mov r9, rdx
    r9 = v9036;

    // 0x140c6af81: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3644;

    // 0x140c6af9a: mov rax, r11
    rax = v9048;

    // 0x140c6af9d: sub rax, rcx
    rax = t85;

    // 0x140c6afa0: add rsi, rax
    rsi = t86;

    // 0x140c6afac: sub r11, rsi
    r11 = v9048;

    // 0x140c6afaf: mov r14, r11
    r14 = v9085;

    // 0x140c6afb2: sub r14, rcx
    r14 = t85;

    // 0x140c6afb5: add r14, qword ptr [rbp - 0x168]
    r14 = t87;

    // 0x140c6afbc: mov rax, qword ptr [rbp - 0x10]
    rax = v5967;

    // 0x140c6afd2: imul r10, rcx
    r10 = t88;

    // 0x140c6afd6: add r10, r11
    r10 = v9123;

    // 0x140c6afd9: sub r14, rax
    r14 = v9103;

    // 0x140c6afe8: mov rsi, rax
    rsi = v9113;

    // 0x140c6afeb: sub r11, rcx
    r11 = v9085;

    // 0x140c6aff6: sub r14, r8
    r14 = v9135;

    // 0x140c6aff9: sub r14, r11
    r14 = v9185;

    // 0x140c6affc: sub r10, rsi
    r10 = v9127;

    // 0x140c6afff: sub r10, r8
    r10 = v9201;

    // 0x140c6b013: mov rax, rdx
    rax = v9036;

    // 0x140c6b01a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6527;

    // 0x140c6b021: sub rdx, r15
    rdx = v9233;

    // 0x140c6b035: mov rcx, r13
    rcx = v8465;

    // 0x140c6b038: mov rdx, qword ptr [rbp - 0x90]
    rdx = v6644;

    // 0x140c6b03f: sub rdx, r15
    rdx = v9259;

    // 0x140c6b042: sub rdx, r12
    rdx = v9261;

    // 0x140c6b06a: add r11, r13
    r11 = v9293;

    // 0x140c6b072: sub r13, r11
    r13 = v9289;

    // 0x140c6b07f: add r8, r13
    r8 = v9315;

    // 0x140c6b087: sub r13, r8
    r13 = v9307;

    // 0x140c6b094: add rdi, r13
    rdi = v9337;

    // 0x140c6b09b: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6712;

    // 0x140c6b0a3: sub r10, r14
    r10 = v9209;

    // 0x140c6b0a6: sub r10, qword ptr [rbp - 0x10]
    r10 = v9357;

    // 0x140c6b0aa: mov rax, qword ptr [rbp - 0x20]
    rax = v7084;

    // 0x140c6b0ba: sub r13, rdi
    r13 = v9329;

    // 0x140c6b0c7: add rsi, r13
    rsi = v9402;

    // 0x140c6b0ce: sub r13, rsi
    r13 = v9394;

    // 0x140c6b0db: add r13, rdx
    r13 = v9424;

    // 0x140c6b0e2: or rax, rcx
    rax = v9351;

    // 0x140c6b0e5: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3618;

    // 0x140c6b0ec: add rcx, rbx
    rcx = v9445;

    // 0x140c6b0f6: add rbx, rcx
    rbx = v9447;

    // 0x140c6b0f9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2673;

    // 0x140c6b104: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v7455;

    // 0x140c6b10e: or rbx, rax
    rbx = v9490;

    // 0x140c6b111: mov rax, qword ptr [rbp - 0x110]
    rax = v3631;

    // 0x140c6b118: mov rcx, qword ptr [rbp - 0x1a8]
    rcx = v3766;

    // 0x140c6b11f: sub rax, rcx
    rax = v9504;

    // 0x140c6b122: imul rbx, rax
    rbx = v9508;

    // 0x140c6b126: add rbx, rcx
    rbx = v9516;

    // 0x140c6b130: add r9, qword ptr [rbp - 0x108]
    r9 = v3644;

    // 0x140c6b137: add r9, qword ptr [rbp - 0x48]
    r9 = v9539;

    // 0x140c6b13b: add r9, qword ptr [rbp - 0x50]
    r9 = v9547;

    // 0x140c6b13f: add r9, qword ptr [rbp - 0x10]
    r9 = v9555;

    // 0x140c6b143: add r9, r14
    r9 = v9563;

    // 0x140c6b146: add r9, r10
    r9 = v9571;

    // 0x140c6b150: add r15, qword ptr [rbp - 0x118]
    r15 = v3527;

    // 0x140c6b157: add r15, r12
    r15 = v9598;

    // 0x140c6b167: add rax, qword ptr [rbp - 0x28]
    rax = v9616;

    // 0x140c6b172: mov rax, qword ptr [rbp - 0xd8]
    rax = v3359;

    // 0x140c6b187: add rax, qword ptr [rbp - 0xe0]
    rax = v3579;

    // 0x140c6b18e: add rax, r11
    rax = v9651;

    // 0x140c6b191: add rax, r8
    rax = v9659;

    // 0x140c6b194: add rax, rdi
    rax = v9667;

    // 0x140c6b197: add rax, rsi
    rax = v9675;

    // 0x140c6b19a: add rax, r13
    rax = v9683;

    // 0x140c6b1ae: mov r12, rdx
    r12 = v9475;

    // 0x140c6b1b8: pop rbp
    rbp = v2057;

    // 0x14078cbdb: mov rbp, rsp
    rbp = v9732;

    // 0x14078cbe5: mov r9, qword ptr [r12 + 0xa8]
    r9 = v8276;

    // 0x14078cbed: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14078cbfc: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9624;

    // 0x14078cc23: mov r8, rdx
    r8 = v9797;

    // 0x14078cc3f: mov r10, rdx
    r10 = v9829;

    // 0x14078cc49: mov rcx, rax
    rcx = v9833;

    // 0x14078cc4f: mov rdx, rcx
    rdx = v9837;

    // 0x14078cc66: mov r14, r10
    r14 = v9831;

    // 0x14078cc6c: add r11, rsi
    r11 = v9871;

    // 0x14078cc97: add r10, rdx
    r10 = v9929;

    // 0x14078ccaa: mov rcx, rax
    rcx = v9954;

    // 0x14078cce1: mov rcx, r8
    rcx = v9799;

    // 0x14078cce4: or rcx, rsi
    rcx = v10015;

    // 0x14078cce7: mov r8, rsi
    r8 = v10013;

    // 0x14078ccee: imul rdx, rcx
    rdx = v9974;

    // 0x14078cd26: mov rdx, rax
    rdx = v9954;

    // 0x14078cd39: imul rsi, rcx
    rsi = v10116;

    // 0x14078cd54: mov rdx, rax
    rdx = v9954;

    // 0x14078cd67: imul rsi, rcx
    rsi = v10176;

    // 0x14078cdb4: add rsi, rcx
    rsi = v10228;

    // 0x14078cde6: mov rdi, rdx
    rdi = v10345;

    // 0x14078ce01: sub rax, rcx
    rax = v10380;

    // 0x14078ce14: add rsi, rcx
    rsi = v10406;

    // 0x14078ce1b: add rsi, rdx
    rsi = v10414;

    // 0x14078ce25: mov rax, qword ptr [r12 + 0xf0]
    rax = v8471;

    // 0x14078ce2d: mov rcx, rax
    rcx = v10445;

    // 0x14078ce30: mov rdi, rax
    rdi = v10445;

    // 0x14078ce45: mov rax, rcx
    rax = v10462;

    // 0x14078ce4b: mov rsi, rax
    rsi = v10473;

    // 0x14078ce7c: mov rdi, rdx
    rdi = v10514;

    // 0x14078ce7f: add rax, rsi
    rax = v10478;

    // 0x14078ce8d: mov r9, r12
    r9 = v9717;

    // 0x14078ceb9: mov rsi, rax
    rsi = v10520;

    // 0x14078cec6: mov rcx, rax
    rcx = v10520;

    // 0x14078cee5: mov rdx, qword ptr [r9]
    rdx = v7935;

    // 0x14078ceef: mov rdx, qword ptr [r9 + 8]
    rdx = v7948;

    // 0x14078cef7: mov rdx, qword ptr [r9 + 0x30]
    rdx = v7961;

    // 0x14078ceff: mov r12, qword ptr [r9 + 0x50]
    r12 = v7974;

    // 0x14078cf03: mov rdx, qword ptr [r9 + 0x88]
    rdx = v2058;

    // 0x14078cf0e: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v8392;

    // 0x14078cf1c: mov rdx, qword ptr [r9 + 0xf8]
    rdx = v8925;

    // 0x14078cf2a: mov rdx, qword ptr [r9 + 0x100]
    rdx = v9467;

    // 0x14078cf38: mov rdx, qword ptr [r9 + 0x120]
    rdx = v9520;

    // 0x14078cf43: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x14078cf4e: mov rdx, qword ptr [r9 + 0x170]
    rdx = v9579;

    // 0x14078cf93: mov r9, qword ptr [rbp - 0x38]
    r9 = v10076;

    // 0x14078cff8: mov rdi, rcx
    rdi = v11042;

    // 0x14078d002: mov r9, qword ptr [rbp - 0x78]
    r9 = v10445;

    // 0x14078d006: mov rcx, r9
    rcx = v11062;

    // 0x14078d017: mov rax, rcx
    rax = v11066;

    // 0x14078d01d: mov rsi, rax
    rsi = v11077;

    // 0x14078d028: mov r14, qword ptr [rbp - 0x30]
    r14 = v10484;

    // 0x14078d043: mov r13, qword ptr [rbp - 0x48]
    r13 = v9869;

    // 0x14078d055: mov rax, r9
    rax = v11062;

    // 0x14078d058: mov r11, r9
    r11 = v11062;

    // 0x14078d06b: add rax, rsi
    rax = v11082;

    // 0x14078d07a: lea r10, [rax + rsi]
    r10 = v11166;

    // 0x14078d08b: add rsi, rsi
    rsi = v11172;

    // 0x14078d08e: mov r9, r10
    r9 = v11168;

    // 0x14078d091: sub r10, rsi
    r10 = v11168;

    // 0x14078d094: mov rsi, rax
    rsi = v11150;

    // 0x14078d0a0: mov rsi, rax
    rsi = v11150;

    // 0x14078d0d7: sub rcx, rdi
    rcx = v11322;

    // 0x14078d0da: add rdi, r14
    rdi = v11098;

    // 0x14078d0ef: add rax, rcx
    rax = v11348;

    // 0x14078d103: mov r9, qword ptr [rbp - 0x88]
    r9 = v10744;

    // 0x14078d10a: mov rsi, r9
    rsi = v11381;

    // 0x14078d10d: xor rsi, rdx
    rsi = t89;

    // 0x14078d110: imul rsi, rdx
    rsi = t90;

    // 0x14078d114: mov rcx, rsi
    rcx = v11392;

    // 0x14078d117: shr rcx, 0x3c
    rcx = t91;

    // 0x14078d11b: mov rax, rsi
    rax = v11392;

    // 0x14078d11e: shr rax, 0x20
    rax = t92;

    // 0x14078d122: shr rax, cl
    rax = t93;

    // 0x14078d12f: mov r8, r9
    r8 = v11381;

    // 0x14078d132: mov r10, r9
    r10 = v11381;

    // 0x14078d135: xor r8, rdi
    r8 = t94;

    // 0x14078d138: imul r8, rdi
    r8 = t95;

    // 0x14078d13c: mov rcx, r8
    rcx = v11434;

    // 0x14078d13f: shr rcx, 0x3c
    rcx = t96;

    // 0x14078d143: mov r9, r8
    r9 = v11434;

    // 0x14078d146: shr r9, 0x20
    r9 = t97;

    // 0x14078d14a: shr r9, cl
    r9 = t98;

    // 0x14078d14d: xor rax, rsi
    rax = t99;

    // 0x14078d150: imul rax, rdx
    rax = t100;

    // 0x14078d154: xor r9, r8
    r9 = t101;

    // 0x14078d157: imul r9, rdi
    r9 = t102;

    // 0x14078d15b: xor r9, rax
    r9 = t103;

    // 0x14078d168: add rdx, r9
    rdx = t104;

    // 0x14078d175: mov rdi, r10
    rdi = v11425;

    // 0x14078d178: xor rdi, rsi
    rdi = t105;

    // 0x14078d17b: imul rdi, rsi
    rdi = t106;

    // 0x14078d17f: mov rcx, rdi
    rcx = v11513;

    // 0x14078d182: shr rcx, 0x3c
    rcx = t107;

    // 0x14078d186: mov r8, rdi
    r8 = v11513;

    // 0x14078d189: shr r8, 0x20
    r8 = t108;

    // 0x14078d18d: shr r8, cl
    r8 = t109;

    // 0x14078d190: xor r8, rdi
    r8 = t110;

    // 0x14078d193: imul r8, rsi
    r8 = t111;

    // 0x14078d197: xor r8, rax
    r8 = t112;

    // 0x14078d1a4: xor rdi, r8
    rdi = t113;

    // 0x14078d1b1: mov r8, r10
    r8 = v11425;

    // 0x14078d1b4: xor r8, rsi
    r8 = t114;

    // 0x14078d1b7: imul r8, rsi
    r8 = t115;

    // 0x14078d1bb: mov rcx, r8
    rcx = v11580;

    // 0x14078d1be: shr rcx, 0x3c
    rcx = t116;

    // 0x14078d1c2: mov r9, r8
    r9 = v11580;

    // 0x14078d1c5: shr r9, 0x20
    r9 = t117;

    // 0x14078d1c9: shr r9, cl
    r9 = t118;

    // 0x14078d1cc: xor r9, r8
    r9 = t119;

    // 0x14078d1cf: imul r9, rsi
    r9 = t120;

    // 0x14078d1d3: xor r9, rax
    r9 = t121;

    // 0x14078d1e0: xor rcx, r9
    rcx = t122;

    // 0x14078d1e5: or rcx, rdi
    rcx = t123;

    // 0x14078d1e8: sete sil
    rsi = t124;

    // 0x14078d1f6: mov r8, r10
    r8 = v11425;

    // 0x14078d1f9: xor r8, rdi
    r8 = t125;

    // 0x14078d1fc: imul r8, rdi
    r8 = t126;

    // 0x14078d200: mov rcx, r8
    rcx = v11663;

    // 0x14078d203: shr rcx, 0x3c
    rcx = t127;

    // 0x14078d207: mov r9, r8
    r9 = v11663;

    // 0x14078d20a: shr r9, 0x20
    r9 = t128;

    // 0x14078d20e: shr r9, cl
    r9 = t129;

    // 0x14078d21b: mov r10, qword ptr [rbp - 0x90]
    r10 = v10757;

    // 0x14078d222: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10136;

    // 0x14078d22a: xor r9, r8
    r9 = t130;

    // 0x14078d22d: imul r9, rdi
    r9 = t131;

    // 0x14078d231: xor r9, rax
    r9 = t132;

    // 0x14078d243: sete al
    rax = t133;

    // 0x14078d246: and eax, esi
    rax = t134;

    // 0x14078d248: imul rax, rdx
    rax = t135;

    // 0x14078d256: mov rdi, r12
    rdi = v10716;

    // 0x14078d259: xor rdi, rsi
    rdi = t136;

    // 0x14078d25c: imul rdi, rsi
    rdi = t137;

    // 0x14078d260: mov rcx, rdi
    rcx = v11769;

    // 0x14078d263: shr rcx, 0x3c
    rcx = t138;

    // 0x14078d267: mov rdx, rdi
    rdx = v11769;

    // 0x14078d26a: shr rdx, 0x20
    rdx = t139;

    // 0x14078d26e: shr rdx, cl
    rdx = t140;

    // 0x14078d271: xor rdx, rdi
    rdx = t141;

    // 0x14078d27e: mov r9, r12
    r9 = v10716;

    // 0x14078d281: xor r9, r8
    r9 = t142;

    // 0x14078d284: imul r9, r8
    r9 = t143;

    // 0x14078d288: mov rcx, r9
    rcx = v11816;

    // 0x14078d28b: shr rcx, 0x3c
    rcx = t144;

    // 0x14078d28f: mov rdi, r9
    rdi = v11816;

    // 0x14078d292: shr rdi, 0x20
    rdi = t145;

    // 0x14078d296: shr rdi, cl
    rdi = t146;

    // 0x14078d299: imul rdx, rsi
    rdx = t147;

    // 0x14078d29d: xor rdi, r9
    rdi = t148;

    // 0x14078d2a0: imul rdi, r8
    rdi = t149;

    // 0x14078d2a4: xor rdi, rdx
    rdi = t150;

    // 0x14078d2b1: mov r8, r12
    r8 = v10716;

    // 0x14078d2b4: xor r8, rsi
    r8 = t151;

    // 0x14078d2b7: imul r8, rsi
    r8 = t152;

    // 0x14078d2bb: mov rcx, r8
    rcx = v11878;

    // 0x14078d2be: shr rcx, 0x3c
    rcx = t153;

    // 0x14078d2c2: mov r9, r8
    r9 = v11878;

    // 0x14078d2c5: shr r9, 0x20
    r9 = t154;

    // 0x14078d2c9: shr r9, cl
    r9 = t155;

    // 0x14078d2d6: xor rcx, rdi
    rcx = t156;

    // 0x14078d2d9: xor r9, r8
    r9 = t157;

    // 0x14078d2dc: imul r9, rsi
    r9 = t158;

    // 0x14078d2e0: xor r9, rdx
    r9 = t159;

    // 0x14078d2ed: xor rdi, r9
    rdi = t160;

    // 0x14078d2f0: or rdi, rcx
    rdi = t161;

    // 0x14078d2fd: mov r8, r12
    r8 = v10716;

    // 0x14078d300: xor r8, rsi
    r8 = t162;

    // 0x14078d303: imul r8, rsi
    r8 = t163;

    // 0x14078d307: mov rcx, r8
    rcx = v11961;

    // 0x14078d30a: shr rcx, 0x3c
    rcx = t164;

    // 0x14078d30e: mov r9, r8
    r9 = v11961;

    // 0x14078d311: shr r9, 0x20
    r9 = t165;

    // 0x14078d315: shr r9, cl
    r9 = t166;

    // 0x14078d318: xor r9, r8
    r9 = t167;

    // 0x14078d31b: imul r9, rsi
    r9 = t168;

    // 0x14078d31f: xor r9, rdx
    r9 = t169;

    // 0x14078d32c: xor rcx, r9
    rcx = t170;

    // 0x14078d32f: mov r15, qword ptr [rbp - 0x68]
    r15 = v9769;

    // 0x14078d336: mov r8, r13
    r8 = v11124;

    // 0x14078d34a: sub rsi, rax
    rsi = t171;

    // 0x14078d34d: add rsi, 0x1a852
    rsi = t172;

    // 0x14078d358: or rcx, rdi
    rcx = t173;

    // 0x14078d360: sete cl
    rcx = t174;

    // 0x14078d366: mov r10, rcx
    r10 = v12074;

    // 0x14078d377: mov r8, r12
    r8 = v10716;

    // 0x14078d37a: xor r8, rdi
    r8 = t175;

    // 0x14078d37d: imul r8, rdi
    r8 = t176;

    // 0x14078d381: mov rcx, r8
    rcx = v12105;

    // 0x14078d384: shr rcx, 0x3c
    rcx = t177;

    // 0x14078d388: mov r9, r8
    r9 = v12105;

    // 0x14078d38b: shr r9, 0x20
    r9 = t178;

    // 0x14078d38f: shr r9, cl
    r9 = t179;

    // 0x14078d392: xor r9, r8
    r9 = t180;

    // 0x14078d395: imul r9, rdi
    r9 = t181;

    // 0x14078d399: xor r9, rdx
    r9 = t182;

    // 0x14078d3a3: add rsi, rax
    rsi = v11754;

    // 0x14078d3a6: mov rcx, r9
    rcx = v12145;

    // 0x14078d3a9: sub rcx, rsi
    rcx = t183;

    // 0x14078d3b6: add r14, rcx
    r14 = t184;

    // 0x14078d3c3: mov r8, r12
    r8 = v10716;

    // 0x14078d3c6: xor r8, rdx
    r8 = t185;

    // 0x14078d3c9: imul r8, rdx
    r8 = t186;

    // 0x14078d3cd: mov rcx, r8
    rcx = v12202;

    // 0x14078d3d0: shr rcx, 0x3c
    rcx = t187;

    // 0x14078d3d4: mov rdi, r8
    rdi = v12202;

    // 0x14078d3d7: shr rdi, 0x20
    rdi = t188;

    // 0x14078d3db: shr rdi, cl
    rdi = t189;

    // 0x14078d3e2: add r14, rsi
    r14 = v12163;

    // 0x14078d3e5: xor rdi, r8
    rdi = t190;

    // 0x14078d3e8: imul rdi, rdx
    rdi = t191;

    // 0x14078d3f6: mov r8, r12
    r8 = v10716;

    // 0x14078d3f9: xor r8, rsi
    r8 = t192;

    // 0x14078d3fc: imul r8, rsi
    r8 = t193;

    // 0x14078d400: mov rcx, r8
    rcx = v12265;

    // 0x14078d403: shr rcx, 0x3c
    rcx = t194;

    // 0x14078d407: mov rdx, r8
    rdx = v12265;

    // 0x14078d40a: shr rdx, 0x20
    rdx = t195;

    // 0x14078d40e: shr rdx, cl
    rdx = t196;

    // 0x14078d411: xor rdx, r8
    rdx = t197;

    // 0x14078d414: imul rdx, rsi
    rdx = t198;

    // 0x14078d418: xor rdi, rdx
    rdi = t199;

    // 0x14078d425: mov r9, r12
    r9 = v10716;

    // 0x14078d428: xor r9, r8
    r9 = t200;

    // 0x14078d42b: imul r9, r8
    r9 = t201;

    // 0x14078d42f: mov rcx, r9
    rcx = v12323;

    // 0x14078d432: shr rcx, 0x3c
    rcx = t202;

    // 0x14078d436: mov rsi, r9
    rsi = v12323;

    // 0x14078d439: shr rsi, 0x20
    rsi = t203;

    // 0x14078d43d: shr rsi, cl
    rsi = t204;

    // 0x14078d44a: xor rcx, rdi
    rcx = t205;

    // 0x14078d44d: mov r13, rcx
    r13 = v12354;

    // 0x14078d457: xor rsi, r9
    rsi = t206;

    // 0x14078d45a: imul rsi, r8
    rsi = t207;

    // 0x14078d45e: xor rsi, rdx
    rsi = t208;

    // 0x14078d46b: mov r8, r12
    r8 = v10716;

    // 0x14078d46e: xor r8, rdi
    r8 = t209;

    // 0x14078d471: imul r8, rdi
    r8 = t210;

    // 0x14078d475: mov rcx, r8
    rcx = v12403;

    // 0x14078d478: shr rcx, 0x3c
    rcx = t211;

    // 0x14078d47c: mov r9, r8
    r9 = v12403;

    // 0x14078d47f: shr r9, 0x20
    r9 = t212;

    // 0x14078d483: shr r9, cl
    r9 = t213;

    // 0x14078d490: xor r10, rsi
    r10 = t214;

    // 0x14078d49a: xor r9, r8
    r9 = t215;

    // 0x14078d49d: imul r9, rdi
    r9 = t216;

    // 0x14078d4a1: xor r9, rdx
    r9 = t217;

    // 0x14078d4ae: xor rcx, r9
    rcx = t218;

    // 0x14078d4b1: mov rdi, rcx
    rdi = v12472;

    // 0x14078d4bb: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10013;

    // 0x14078d4ce: sub rbx, r14
    rbx = t219;

    // 0x14078d4dc: or r10, r13
    r10 = t220;

    // 0x14078d4df: or r10, rdi
    r10 = t221;

    // 0x14078d4e7: sete cl
    rcx = t222;

    // 0x14078d4ec: mov r13, rcx
    r13 = v12548;

    // 0x14078d4fd: mov rdi, r12
    rdi = v10716;

    // 0x14078d500: xor rdi, rsi
    rdi = t223;

    // 0x14078d503: imul rdi, rsi
    rdi = t224;

    // 0x14078d507: mov rcx, rdi
    rcx = v12579;

    // 0x14078d50a: shr rcx, 0x3c
    rcx = t225;

    // 0x14078d50e: mov r8, rdi
    r8 = v12579;

    // 0x14078d511: shr r8, 0x20
    r8 = t226;

    // 0x14078d515: shr r8, cl
    r8 = t227;

    // 0x14078d518: xor r8, rdi
    r8 = t228;

    // 0x14078d51b: imul r8, rsi
    r8 = t229;

    // 0x14078d51f: xor r8, rdx
    r8 = t230;

    // 0x14078d529: mov rcx, r8
    rcx = v12619;

    // 0x14078d52c: sub rcx, r14
    rcx = t231;

    // 0x14078d52f: sub rcx, rbx
    rcx = v12639;

    // 0x14078d53c: add rax, rcx
    rax = t232;

    // 0x14078d549: mov r8, r11
    r8 = v11134;

    // 0x14078d54c: xor r8, rsi
    r8 = v12665;

    // 0x14078d553: mov rcx, r8
    rcx = v12676;

    // 0x14078d55a: mov rdx, r8
    rdx = v12676;

    // 0x14078d571: mov r10, r11
    r10 = v11134;

    // 0x14078d574: xor r10, r9
    r10 = v12712;

    // 0x14078d57b: mov rcx, r10
    rcx = v12723;

    // 0x14078d582: mov r8, r10
    r8 = v12723;

    // 0x14078d5a4: mov r9, r11
    r9 = v11134;

    // 0x14078d5a7: xor r9, rsi
    r9 = v12774;

    // 0x14078d5ae: mov rcx, r9
    rcx = v12785;

    // 0x14078d5b5: mov r10, r9
    r10 = v12785;

    // 0x14078d5f5: mov r13, qword ptr [rbp - 0x10]
    r13 = v10345;

    // 0x14078d600: add rdi, r14
    rdi = v12235;

    // 0x14078d60d: sub rsi, rdi
    rsi = t233;

    // 0x14078d62d: mov r10, r11
    r10 = v11134;

    // 0x14078d630: mov r15, r11
    r15 = v11134;

    // 0x14078d633: xor r10, r9
    r10 = v12924;

    // 0x14078d63a: mov rcx, r10
    rcx = v12937;

    // 0x14078d641: mov r11, r10
    r11 = v12937;

    // 0x14078d66c: mov r13, r9
    r13 = v13008;

    // 0x14078d679: mov r10, r15
    r10 = v12928;

    // 0x14078d67c: xor r10, r9
    r10 = v13012;

    // 0x14078d683: mov rcx, r10
    rcx = v13023;

    // 0x14078d68a: mov r11, r10
    r11 = v13023;

    // 0x14078d6a5: sub r11, r14
    r11 = t234;

    // 0x14078d6a8: sub r11, rbx
    r11 = v13079;

    // 0x14078d6ab: sub r11, rax
    r11 = v13087;

    // 0x14078d6ae: sub r11, rsi
    r11 = v13095;

    // 0x14078d6bb: add rax, r11
    rax = t235;

    // 0x14078d6be: add rdi, qword ptr [rbp - 0x98]
    rdi = t236;

    // 0x14078d6c5: add rdi, rsi
    rdi = v13121;

    // 0x14078d6cc: mov r10, r13
    r10 = v13054;

    // 0x14078d6cf: add rdi, rax
    rdi = v13129;

    // 0x14078d6d9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v9769;

    // 0x14078d6e5: mov r13, qword ptr [rbp - 0x80]
    r13 = v10811;

    // 0x14078d6e9: mov rax, r13
    rax = v13181;

    // 0x14078d6ef: sub r12, rax
    r12 = v10716;

    // 0x14078d6f2: mov rbx, qword ptr [rbp - 0x38]
    rbx = v12023;

    // 0x14078d6fa: add r12, rax
    r12 = v13185;

    // 0x14078d707: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10690;

    // 0x14078d70b: imul rax, rdx
    rax = t237;

    // 0x14078d70f: sub rdx, r12
    rdx = v13216;

    // 0x14078d712: mov rcx, rdx
    rcx = v13222;

    // 0x14078d715: mov rdi, rdx
    rdi = v13222;

    // 0x14078d718: mov r14, qword ptr [rbp - 0x18]
    r14 = v12074;

    // 0x14078d720: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12548;

    // 0x14078d724: or rdx, qword ptr [rbp - 0x48]
    rdx = v12513;

    // 0x14078d728: sub rax, r12
    rax = v13218;

    // 0x14078d72b: sub rax, rcx
    rax = v13249;

    // 0x14078d732: mov r9, rdx
    r9 = v13242;

    // 0x14078d73c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10770;

    // 0x14078d740: sub rdx, r12
    rdx = v13282;

    // 0x14078d743: sub rdx, rcx
    rdx = v13284;

    // 0x14078d746: add rcx, rax
    rcx = v13265;

    // 0x14078d749: sub rdx, rax
    rdx = v13292;

    // 0x14078d750: sub rdi, rcx
    rdi = v13232;

    // 0x14078d753: mov r8, qword ptr [rbp - 0x30]
    r8 = v12898;

    // 0x14078d75b: add rax, rdx
    rax = v13328;

    // 0x14078d75e: sub rdi, rdx
    rdi = v13318;

    // 0x14078d765: mov r11, r10
    r11 = v13141;

    // 0x14078d76c: add rdi, rax
    rdi = v13332;

    // 0x14078d787: mov rdi, rsi
    rdi = v13162;

    // 0x14078d79b: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10783;

    // 0x14078d79f: sub rax, rcx
    rax = t238;

    // 0x14078d7a6: add rax, rcx
    rax = v13427;

    // 0x14078d7b3: mov r10, qword ptr [rbp - 0x28]
    r10 = v10703;

    // 0x14078d7b7: imul rcx, r10
    rcx = t239;

    // 0x14078d7bb: sub r10, rax
    r10 = t240;

    // 0x14078d7be: mov rdx, r14
    rdx = v13234;

    // 0x14078d7c5: sub rcx, rax
    rcx = t241;

    // 0x14078d7c8: sub rcx, rdx
    rcx = v13471;

    // 0x14078d7dc: sub rsi, rax
    rsi = t242;

    // 0x14078d7df: sub rsi, rdx
    rsi = v13500;

    // 0x14078d7e2: add rdx, rcx
    rdx = v13487;

    // 0x14078d7e5: sub rsi, rcx
    rsi = v13508;

    // 0x14078d7f2: add rcx, rsi
    rcx = t243;

    // 0x14078d7f5: add rax, rdx
    rax = v13441;

    // 0x14078d7f8: sub r10, rdx
    r10 = v13457;

    // 0x14078d7ff: add rax, rcx
    rax = v13542;

    // 0x14078d802: sub r10, rcx
    r10 = v13550;

    // 0x14078d809: add r10, rax
    r10 = v13562;

    // 0x14078d813: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10718;

    // 0x14078d817: or eax, ecx
    rax = t244;

    // 0x14078d819: lea edx, [rcx + r13]
    rdx = t245;

    // 0x14078d81d: mov edi, edx
    rdi = t245;

    // 0x14078d827: mov eax, ecx
    rax = t246;

    // 0x14078d829: mov rsi, rcx
    rsi = v13603;

    // 0x14078d82c: and eax, r11d
    rax = t247;

    // 0x14078d82f: and edi, r11d
    rdi = t248;

    // 0x14078d835: mov rcx, r13
    rcx = v13181;

    // 0x14078d83c: mov r12, rsi
    r12 = v13631;

    // 0x14078d83f: mov r14, rsi
    r14 = v13631;

    // 0x14078d842: shr r12, 0x15
    r12 = t249;

    // 0x14078d846: mov esi, r12d
    rsi = t250;

    // 0x14078d849: and esi, r11d
    rsi = t251;

    // 0x14078d84c: lea r9d, [rcx + r12]
    r9 = t252;

    // 0x14078d850: or r12d, ecx
    r12 = t253;

    // 0x14078d85e: seta al
    rax = t254;

    // 0x14078d864: add r9d, ebx
    r9 = t252;

    // 0x14078d867: mov r8d, r9d
    r8 = t252;

    // 0x14078d86d: sub r9d, eax
    r9 = t255;

    // 0x14078d870: mov r10d, r9d
    r10 = t255;

    // 0x14078d873: shl r9, 0x15
    r9 = t256;

    // 0x14078d877: or rdx, r9
    rdx = v13768;

    // 0x14078d87a: and r8d, r11d
    r8 = t257;

    // 0x14078d87d: and r10d, r11d
    r10 = t258;

    // 0x14078d880: mov r9, r14
    r9 = v13667;

    // 0x14078d883: shr r9, 0x2a
    r9 = t259;

    // 0x14078d887: mov eax, r9d
    rax = t260;

    // 0x14078d88a: and eax, r11d
    rax = t261;

    // 0x14078d894: lea eax, [r9 + r13]
    rax = t262;

    // 0x14078d898: or r9d, r13d
    r9 = t263;

    // 0x14078d8af: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10207;

    // 0x14078d8b6: mov r14b, byte ptr [rbp - 2]
    r14 = t264;

    // 0x14078d8dc: seta r14b
    r14 = t265;

    // 0x14078d8e0: mov ecx, dword ptr [rbp - 0x28]
    rcx = t266;

    // 0x14078d8e3: add r12d, ecx
    r12 = t267;

    // 0x14078d8e6: neg r12d
    r12 = t268;

    // 0x14078d8f2: sete bl
    rbx = t269;

    // 0x14078d8ff: and r12, rdx
    r12 = t270;

    // 0x14078d902: mov edx, ebx
    rdx = t271;

    // 0x14078d904: and edx, ecx
    rdx = t272;

    // 0x14078d906: or edx, r14d
    rdx = t273;

    // 0x14078d909: add eax, esi
    rax = t262;

    // 0x14078d90b: mov r10d, eax
    r10 = t262;

    // 0x14078d90e: and r10d, r11d
    r10 = t274;

    // 0x14078d914: sub eax, edx
    rax = t275;

    // 0x14078d916: and r11d, eax
    r11 = t276;

    // 0x14078d919: shl rax, 0x2a
    rax = t277;

    // 0x14078d91d: or r12, rax
    r12 = t278;

    // 0x14078d920: mov rax, qword ptr [rbp - 0x20]
    rax = v10718;

    // 0x14078d924: shr rax, 0x3f
    rax = t279;

    // 0x14078d928: mov r8, qword ptr [rbp - 0x80]
    r8 = v10811;

    // 0x14078d930: mov ecx, eax
    rcx = t280;

    // 0x14078d932: xor cl, r8b
    rcx = t281;

    // 0x14078d935: or al, r8b
    rax = v14058;

    // 0x14078d938: xor al, cl
    rax = t282;

    // 0x14078d952: sete cl
    rcx = t283;

    // 0x14078d955: and cl, r15b
    rcx = t284;

    // 0x14078d958: or cl, r8b
    rcx = t284;

    // 0x14078d95b: xor cl, al
    rcx = t285;

    // 0x14078d960: seta al
    rax = t286;

    // 0x14078d96d: mov rdi, qword ptr [rbp - 0x110]
    rdi = v10426;

    // 0x14078d974: mov r8, qword ptr [rbp - 0xe0]
    r8 = v11360;

    // 0x14078d97f: and bl, byte ptr [rbp - 0x28]
    rbx = t287;

    // 0x14078d982: or r14b, bl
    r14 = t288;

    // 0x14078d985: add edx, r9d
    rdx = t289;

    // 0x14078d988: neg edx
    rdx = t290;

    // 0x14078d990: sete dl
    rdx = t291;

    // 0x14078d993: and dl, r14b
    rdx = t292;

    // 0x14078d996: or dl, al
    rdx = t293;

    // 0x14078d998: xor dl, cl
    rdx = t294;

    // 0x14078d99a: movzx eax, dl
    rax = t295;

    // 0x14078d99d: shl rax, 0x3f
    rax = t296;

    // 0x14078d9a1: btr r12, 0x3f
    r12 = t297;

    // 0x14078d9a6: or r12, rax
    r12 = t298;

    // 0x14078d9a9: mov r14, qword ptr [rbp - 0x30]
    r14 = v12898;

    // 0x14078d9ad: mov rsi, r14
    rsi = v14270;

    // 0x14078d9b0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12074;

    // 0x14078d9b4: or rsi, rdx
    rsi = v14274;

    // 0x14078d9b7: mov r15, qword ptr [rbp - 0xa8]
    r15 = v13242;

    // 0x14078d9be: or rsi, r15
    rsi = v14283;

    // 0x14078d9c1: mov r8, qword ptr [rbp - 0x10]
    r8 = v13141;

    // 0x14078d9c5: or rsi, r8
    rsi = v14292;

    // 0x14078d9c8: mov rax, rsi
    rax = v14294;

    // 0x14078d9cb: mov r13, qword ptr [rbp - 0x38]
    r13 = v12023;

    // 0x14078d9cf: or rax, r13
    rax = v14303;

    // 0x14078d9d2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10718;

    // 0x14078d9d6: sub rbx, r12
    rbx = t299;

    // 0x14078d9dd: mov rax, qword ptr [rbp - 0xc0]
    rax = v12472;

    // 0x14078d9e4: or rax, qword ptr [rbp - 0xc8]
    rax = t300;

    // 0x14078d9eb: add rbx, r12
    rbx = v14263;

    // 0x14078d9ee: or r8, r14
    r8 = v14270;

    // 0x14078d9fa: mov r9b, byte ptr [rbp - 3]
    r9 = t301;

    // 0x14078da01: or rax, qword ptr [rbp - 0xd0]
    rax = t302;

    // 0x14078da12: mov r10, qword ptr [rbp - 0xb8]
    r10 = v13143;

    // 0x14078da19: lea r11, [rax + r10 + 0x60fec]
    r11 = t303;

    // 0x14078da25: mov r10, qword ptr [rbp - 0x108]
    r10 = v10545;

    // 0x14078da2f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v13365;

    // 0x14078da3a: mov r11, qword ptr [rbp - 0x60]
    r11 = v13582;

    // 0x14078da49: setne bl
    rbx = t304;

    // 0x14078da4c: or bl, r9b
    rbx = t305;

    // 0x14078da4f: and bl, dil
    rbx = t306;

    // 0x14078da52: movzx edi, bl
    rdi = t307;

    // 0x14078da55: or rdi, r8
    rdi = v14462;

    // 0x14078da62: imul r9, rdi
    r9 = t308;

    // 0x14078da70: add rdi, r9
    rdi = t309;

    // 0x14078da73: imul rdi, qword ptr [rbp - 0x128]
    rdi = t310;

    // 0x14078da82: mov r9, qword ptr [rbp - 0x130]
    r9 = v10237;

    // 0x14078da89: sub r9, r12
    r9 = t311;

    // 0x14078da96: add rdi, r9
    rdi = t312;

    // 0x14078da9d: mov r11, qword ptr [rbp - 0x118]
    r11 = v10731;

    // 0x14078daa4: sub r11, r12
    r11 = t313;

    // 0x14078daa7: sub r11, rdi
    r11 = v14528;

    // 0x14078daae: add r11, rdi
    r11 = v14522;

    // 0x14078dab1: add r11, r12
    r11 = v14263;

    // 0x14078dabb: or rcx, qword ptr [rbp - 0x140]
    rcx = v9797;

    // 0x14078dac2: or rcx, rdx
    rcx = v14575;

    // 0x14078dac5: mov rbx, r15
    rbx = v14283;

    // 0x14078dac8: mov rsi, r15
    rsi = v14283;

    // 0x14078dacb: or rsi, rcx
    rsi = v14582;

    // 0x14078dace: mov r9, qword ptr [rbp - 0x78]
    r9 = v10445;

    // 0x14078dad2: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v11042;

    // 0x14078dadc: imul rsi, r9
    rsi = v14604;

    // 0x14078dae0: mov r11, qword ptr [rbp - 0xf0]
    r11 = v11304;

    // 0x14078daf7: mov r15, r14
    r15 = v14270;

    // 0x14078dafa: add rdi, r11
    rdi = v14650;

    // 0x14078dafd: sub r9, r11
    r9 = v14642;

    // 0x14078db00: mov r14, qword ptr [rbp - 0x10]
    r14 = v13141;

    // 0x14078db08: add r9, rdi
    r9 = v14656;

    // 0x14078db1c: mov rdi, qword ptr [rbp - 0x88]
    rdi = v10744;

    // 0x14078db23: imul rsi, rdi
    rsi = t314;

    // 0x14078db27: mov rdx, qword ptr [rbp - 0x50]
    rdx = v13386;

    // 0x14078db2b: sub rdi, rdx
    rdi = t315;

    // 0x14078db38: add rdi, r9
    rdi = t316;

    // 0x14078db3b: imul rcx, rdi
    rcx = v14717;

    // 0x14078db3f: sub rsi, rcx
    rsi = t317;

    // 0x14078db42: sub rsi, rdx
    rsi = t318;

    // 0x14078db45: add rsi, r9
    rsi = t319;

    // 0x14078db4c: mov r12, rbx
    r12 = v14589;

    // 0x14078db4f: sub rdi, rcx
    rdi = t320;

    // 0x14078db52: sub rdi, rsi
    rdi = v14759;

    // 0x14078db59: add rcx, qword ptr [rbp - 0x58]
    rcx = t321;

    // 0x14078db5d: add rcx, rsi
    rcx = v14779;

    // 0x14078db60: add rcx, rdi
    rcx = v14787;

    // 0x14078db78: mov rsi, qword ptr [rbp - 0x120]
    rsi = v10826;

    // 0x14078db7f: sub rdx, rsi
    rdx = v14816;

    // 0x14078db93: add rcx, rsi
    rcx = v14823;

    // 0x14078dba0: mov rbx, r13
    rbx = v14303;

    // 0x14078dbbf: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10796;

    // 0x14078dbc6: imul rsi, rdi
    rsi = t322;

    // 0x14078dbca: sub rdi, rcx
    rdi = v14871;

    // 0x14078dbcd: add rax, rbx
    rax = v14377;

    // 0x14078dbd0: mov r9, qword ptr [rbp - 0x18]
    r9 = v12074;

    // 0x14078dbdc: sub rsi, rcx
    rsi = v14873;

    // 0x14078dbdf: sub rsi, r9
    rsi = v14903;

    // 0x14078dbe6: mov r11, qword ptr [rbp - 0x90]
    r11 = v10757;

    // 0x14078dbed: sub r11, rcx
    r11 = v14923;

    // 0x14078dbf0: sub r11, r9
    r11 = v14925;

    // 0x14078dbf3: add r9, rsi
    r9 = v14919;

    // 0x14078dbf6: sub r11, rsi
    r11 = v14933;

    // 0x14078dbf9: add rcx, r9
    rcx = v14941;

    // 0x14078dbfc: sub rdi, r9
    rdi = v14877;

    // 0x14078dc03: add rcx, r11
    rcx = v14973;

    // 0x14078dc06: sub rdi, r11
    rdi = v14965;

    // 0x14078dc0d: add rdi, rcx
    rdi = v14977;

    // 0x14078dc21: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v12145;

    // 0x14078dc28: sub rcx, rdi
    rcx = t323;

    // 0x14078dc30: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v12619;

    // 0x14078dc37: sub rsi, rdi
    rsi = t324;

    // 0x14078dc3a: sub rsi, rcx
    rsi = v15034;

    // 0x14078dc3d: mov r9, rsi
    r9 = v15042;

    // 0x14078dc4a: add rsi, r9
    rsi = t325;

    // 0x14078dc52: add rdi, qword ptr [rbp - 0x98]
    rdi = t326;

    // 0x14078dc59: add rdi, rcx
    rdi = v15066;

    // 0x14078dc66: add rcx, rdi
    rcx = t327;

    // 0x14078dc69: add rcx, rsi
    rcx = v15084;

    // 0x14078dc73: mov rdi, rbx
    rdi = v14865;

    // 0x14078dc76: sub rdi, rax
    rdi = v15111;

    // 0x14078dc83: add rcx, rdi
    rcx = v15121;

    // 0x14078dc8a: sub rdi, rcx
    rdi = v15113;

    // 0x14078dc97: add rsi, rdi
    rsi = v15143;

    // 0x14078dc9e: sub rdi, rsi
    rdi = v15135;

    // 0x14078dca1: mov r9, rdi
    r9 = v15157;

    // 0x14078dcae: add rdi, r9
    rdi = v15167;

    // 0x14078dcb5: add rdx, qword ptr [rbp - 0xa0]
    rdx = v9756;

    // 0x14078dcbc: add rdx, rax
    rdx = v15181;

    // 0x14078dcbf: add rdx, rcx
    rdx = v15189;

    // 0x14078dcc2: add rdx, rsi
    rdx = v15197;

    // 0x14078dcc5: add rdx, rdi
    rdx = v15205;

    // 0x14078dcd5: add rcx, qword ptr [rbp - 0x20]
    rcx = t328;

    // 0x14078dcd9: mov r12, r10
    r12 = v14394;

    // 0x14078dce3: pop rbp
    rbp = v9727;

    // 0x140407823: mov rsp, r12
    rsp = v15239;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14407;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14420;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7974;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v14335;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14556;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v14678;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v14795;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9467;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9520;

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
    rdx = v14997;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v15273;

    // 0x14014ff7b: mov rax, rcx
    rax = v15267;

    // 0x14014ff88: mov r10, rsi
    r10 = v15401;

    // 0x14014ff8b: imul r10, r8
    r10 = t329;

    // 0x14014ff8f: mov rbx, r10
    rbx = v15409;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t330;

    // 0x14014ff96: mov rcx, r10
    rcx = v15409;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t331;

    // 0x14014ff9d: shr rbx, cl
    rbx = t332;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v15323;

    // 0x14014ffa3: xor rbx, r10
    rbx = t333;

    // 0x14014ffa6: imul rbx, r8
    rbx = t334;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t335;

    // 0x14014ffb1: or rax, r9
    rax = v15297;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t336;

    // 0x14014ffc9: neg rcx
    rcx = t337;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t338;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t339;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t340;

    // 0x14014fff8: imul rdx, rbx
    rdx = t341;

    // 0x140150003: sub r9, rdx
    r9 = t342;

    // 0x140150006: mov rdx, rax
    rdx = v15465;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t343;
    *(uint8_t*)0x7fff001fee4e = t344;
    *(uint8_t*)0x7fff001fee4d = t345;
    *(uint8_t*)0x7fff001fee4c = t346;
    *(uint8_t*)0x7fff001fee4b = t347;
    *(uint8_t*)0x7fff001fee4a = t348;
    *(uint8_t*)0x7fff001fee49 = t349;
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
    *(uint8_t*)0x7fff001fee77 = t350;
    *(uint8_t*)0x7fff001fee76 = t351;
    *(uint8_t*)0x7fff001fee75 = t352;
    *(uint8_t*)0x7fff001fee74 = t353;
    *(uint8_t*)0x7fff001fee73 = t354;
    *(uint8_t*)0x7fff001fee72 = t355;
    *(uint8_t*)0x7fff001fee71 = t356;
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
    *(uint8_t*)0x7fff001fee97 = t357;
    *(uint8_t*)0x7fff001fee96 = t358;
    *(uint8_t*)0x7fff001fee95 = t359;
    *(uint8_t*)0x7fff001fee94 = t360;
    *(uint8_t*)0x7fff001fee93 = t361;
    *(uint8_t*)0x7fff001fee92 = t362;
    *(uint8_t*)0x7fff001fee91 = t363;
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
    *(uint8_t*)0x7fff001feecf = t364;
    *(uint8_t*)0x7fff001feece = t365;
    *(uint8_t*)0x7fff001feecd = t366;
    *(uint8_t*)0x7fff001feecc = t367;
    *(uint8_t*)0x7fff001feecb = t368;
    *(uint8_t*)0x7fff001feeca = t369;
    *(uint8_t*)0x7fff001feec9 = t370;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t371;
    *(uint8_t*)0x7fff001fee26 = t372;
    *(uint8_t*)0x7fff001fee25 = t373;
    *(uint8_t*)0x7fff001fee24 = t374;
    *(uint8_t*)0x7fff001fee23 = t375;
    *(uint8_t*)0x7fff001fee22 = t376;
    *(uint8_t*)0x7fff001fee21 = t377;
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
    *(uint8_t*)0x7fff001fef2f = t378;
    *(uint8_t*)0x7fff001fef2e = t379;
    *(uint8_t*)0x7fff001fef2d = t380;
    *(uint8_t*)0x7fff001fef2c = t381;
    *(uint8_t*)0x7fff001fef2b = t382;
    *(uint8_t*)0x7fff001fef2a = t383;
    *(uint8_t*)0x7fff001fef29 = t384;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t385;
    *(uint8_t*)0x7fff001fef3e = t386;
    *(uint8_t*)0x7fff001fef3d = t387;
    *(uint8_t*)0x7fff001fef3c = t388;
    *(uint8_t*)0x7fff001fef3b = t389;
    *(uint8_t*)0x7fff001fef3a = t390;
    *(uint8_t*)0x7fff001fef39 = t391;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t392;
    *(uint8_t*)0x7fff001fef46 = t393;
    *(uint8_t*)0x7fff001fef45 = t394;
    *(uint8_t*)0x7fff001fef44 = t395;
    *(uint8_t*)0x7fff001fef43 = t396;
    *(uint8_t*)0x7fff001fef42 = t397;
    *(uint8_t*)0x7fff001fef41 = t398;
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
    *(uint8_t*)0x7fff001fef67 = t399;
    *(uint8_t*)0x7fff001fef66 = t400;
    *(uint8_t*)0x7fff001fef65 = t401;
    *(uint8_t*)0x7fff001fef64 = t402;
    *(uint8_t*)0x7fff001fef63 = t403;
    *(uint8_t*)0x7fff001fef62 = t404;
    *(uint8_t*)0x7fff001fef61 = t405;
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
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t413;
    *(uint8_t*)0x7fff001fef9e = t414;
    *(uint8_t*)0x7fff001fef9d = t415;
    *(uint8_t*)0x7fff001fef9c = t416;
    *(uint8_t*)0x7fff001fef9b = t417;
    *(uint8_t*)0x7fff001fef9a = t418;
    *(uint8_t*)0x7fff001fef99 = t419;
    *(uint64_t*)0x7fff001fef98 = v2059;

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
    *(uint8_t*)0x7fff001fefb7 = t420;
    *(uint8_t*)0x7fff001fefb6 = t421;
    *(uint8_t*)0x7fff001fefb5 = t422;
    *(uint8_t*)0x7fff001fefb4 = t423;
    *(uint8_t*)0x7fff001fefb3 = t424;
    *(uint8_t*)0x7fff001fefb2 = t425;
    *(uint8_t*)0x7fff001fefb1 = t426;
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

    // 0x1403a880a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410a42ca: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410a42db: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c69ba6: push rbp
    *(uint8_t*)0x7fff001fee37 = t399;
    *(uint8_t*)0x7fff001fee36 = t400;
    *(uint8_t*)0x7fff001fee35 = t401;
    *(uint8_t*)0x7fff001fee34 = t402;
    *(uint8_t*)0x7fff001fee33 = t403;
    *(uint8_t*)0x7fff001fee32 = t404;
    *(uint8_t*)0x7fff001fee31 = t405;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c69be0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa25afd3b4371de7f;

    // 0x140c69bf6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa25afd3b4371de80;

    // 0x140c69bfd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2838;

    // 0x140c69c0d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2fa54b9bc85d576;

    // 0x140c69c14: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v2868;

    // 0x140c69c22: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd2fa54b9bc85d575;

    // 0x140c69c31: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2904;

    // 0x140c69c62: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdbbe9a6ea30323a8;

    // 0x140c69d1e: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3035;

    // 0x140c69d3a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x64e615da764690b0;

    // 0x140c69d41: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3248;

    // 0x140c69d4e: mov dword ptr [rbp - 0xec], ebx
    *(uint32_t*)0x7fff001fed44 = 0x0;

    // 0x140c69d63: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x90ce6d342aba67ae;

    // 0x140c69d6a: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3296;

    // 0x140c69d80: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xa819391bf64b45f6;

    // 0x140c69d87: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3328;

    // 0x140c69d98: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x140c69da1: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3359;

    // 0x140c69dab: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v2982;

    // 0x140c69db1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3390;

    // 0x140c69dc1: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3412;

    // 0x140c69dd9: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t427;
    *(uint8_t*)0x7fff001fecee = t428;
    *(uint8_t*)0x7fff001feced = t429;
    *(uint8_t*)0x7fff001fecec = t430;
    *(uint8_t*)0x7fff001feceb = t431;
    *(uint8_t*)0x7fff001fecea = t432;
    *(uint8_t*)0x7fff001fece9 = t433;
    *(uint64_t*)0x7fff001fece8 = v3408;

    // 0x140c69dec: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3464;

    // 0x140c69df6: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3479;

    // 0x140c69e0b: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t434;
    *(uint8_t*)0x7fff001fecde = t435;
    *(uint8_t*)0x7fff001fecdd = t436;
    *(uint8_t*)0x7fff001fecdc = t437;
    *(uint8_t*)0x7fff001fecdb = t438;
    *(uint8_t*)0x7fff001fecda = t439;
    *(uint8_t*)0x7fff001fecd9 = t440;
    *(uint64_t*)0x7fff001fecd8 = v3508;

    // 0x140c69e16: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3527;

    // 0x140c69e22: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t441;
    *(uint8_t*)0x7fff001fed96 = t442;
    *(uint8_t*)0x7fff001fed95 = t443;
    *(uint8_t*)0x7fff001fed94 = t444;
    *(uint8_t*)0x7fff001fed93 = t445;
    *(uint8_t*)0x7fff001fed92 = t446;
    *(uint8_t*)0x7fff001fed91 = t447;
    *(uint64_t*)0x7fff001fed90 = v3540;

    // 0x140c69e2e: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t448;
    *(uint8_t*)0x7fff001fed86 = t449;
    *(uint8_t*)0x7fff001fed85 = t450;
    *(uint8_t*)0x7fff001fed84 = t451;
    *(uint8_t*)0x7fff001fed83 = t452;
    *(uint8_t*)0x7fff001fed82 = t453;
    *(uint8_t*)0x7fff001fed81 = t454;
    *(uint64_t*)0x7fff001fed80 = v3553;

    // 0x140c69e3d: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t455;
    *(uint8_t*)0x7fff001fed36 = t456;
    *(uint8_t*)0x7fff001fed35 = t457;
    *(uint8_t*)0x7fff001fed34 = t458;
    *(uint8_t*)0x7fff001fed33 = t459;
    *(uint8_t*)0x7fff001fed32 = t460;
    *(uint8_t*)0x7fff001fed31 = t461;
    *(uint64_t*)0x7fff001fed30 = v3566;

    // 0x140c69e4c: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3579;

    // 0x140c69e5b: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t462;
    *(uint8_t*)0x7fff001fecc6 = t463;
    *(uint8_t*)0x7fff001fecc5 = t464;
    *(uint8_t*)0x7fff001fecc4 = t465;
    *(uint8_t*)0x7fff001fecc3 = t466;
    *(uint8_t*)0x7fff001fecc2 = t467;
    *(uint8_t*)0x7fff001fecc1 = t468;
    *(uint64_t*)0x7fff001fecc0 = v3592;

    // 0x140c69e6a: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t469;
    *(uint8_t*)0x7fff001fecae = t470;
    *(uint8_t*)0x7fff001fecad = t471;
    *(uint8_t*)0x7fff001fecac = t472;
    *(uint8_t*)0x7fff001fecab = t473;
    *(uint8_t*)0x7fff001fecaa = t474;
    *(uint8_t*)0x7fff001feca9 = t475;
    *(uint64_t*)0x7fff001feca8 = v3605;

    // 0x140c69e79: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t476;
    *(uint8_t*)0x7fff001fed4e = t477;
    *(uint8_t*)0x7fff001fed4d = t478;
    *(uint8_t*)0x7fff001fed4c = t479;
    *(uint8_t*)0x7fff001fed4b = t480;
    *(uint8_t*)0x7fff001fed4a = t481;
    *(uint8_t*)0x7fff001fed49 = t482;
    *(uint64_t*)0x7fff001fed48 = v3618;

    // 0x140c69e88: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t483;
    *(uint8_t*)0x7fff001fed26 = t484;
    *(uint8_t*)0x7fff001fed25 = t485;
    *(uint8_t*)0x7fff001fed24 = t486;
    *(uint8_t*)0x7fff001fed23 = t487;
    *(uint8_t*)0x7fff001fed22 = t488;
    *(uint8_t*)0x7fff001fed21 = t489;
    *(uint64_t*)0x7fff001fed20 = v3631;

    // 0x140c69e97: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t490;
    *(uint8_t*)0x7fff001fed2e = t491;
    *(uint8_t*)0x7fff001fed2d = t492;
    *(uint8_t*)0x7fff001fed2c = t493;
    *(uint8_t*)0x7fff001fed2b = t494;
    *(uint8_t*)0x7fff001fed2a = t495;
    *(uint8_t*)0x7fff001fed29 = t496;
    *(uint64_t*)0x7fff001fed28 = v3644;

    // 0x140c69eb8: cmp r14, rax
    *(bytes<0>*)<sym> = 0xdbbe9a6ea30323a7;

    // 0x140c69ebe: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3678;

    // 0x140c69edc: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3704;

    // 0x140c69f10: cmp esi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c69f2c: test edi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c69f78: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x140c69f8f: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = 0xd7;
    *(uint8_t*)0x7fff001fecb6 = 0x57;
    *(uint8_t*)0x7fff001fecb5 = 0x3b;
    *(uint8_t*)0x7fff001fecb4 = 0x9c;
    *(uint8_t*)0x7fff001fecb3 = 0xe4;
    *(uint8_t*)0x7fff001fecb2 = 0xf6;
    *(uint8_t*)0x7fff001fecb1 = 0xb2;
    *(uint64_t*)0x7fff001fecb0 = v3954;

    // 0x140c69fa6: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x28;
    *(uint8_t*)0x7fff001fecbe = 0xa8;
    *(uint8_t*)0x7fff001fecbd = 0xc4;
    *(uint8_t*)0x7fff001fecbc = 0x63;
    *(uint8_t*)0x7fff001fecbb = 0x1b;
    *(uint8_t*)0x7fff001fecba = 0x9;
    *(uint8_t*)0x7fff001fecb9 = 0x4d;
    *(uint64_t*)0x7fff001fecb8 = v3983;

    // 0x140c69fbf: mov qword ptr [rax + rsi], rcx
    *(uint64_t*)0x7fff001fedb8 = v4020;

    // 0x140c6a03a: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v4169;

    // 0x140c6a077: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4126;

    // 0x140c6a08a: mov qword ptr [rbp - 0x138], rsi
    *(uint64_t*)0x7fff001fecf8 = v4269;

    // 0x140c6a097: mov dword ptr [rbp - 0x98], r11d
    *(uint32_t*)0x7fff001fed98 = 0x1;

    // 0x140c6a0da: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v4363;

    // 0x140c6a0e9: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x140c6a102: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3766;

    // 0x140c6a129: mov dword ptr [rcx + rax], esi
    *(uint32_t*)0x7fff001fedb8 = 0xc10b93aa;

    // 0x140c6a12f: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3454;

    // 0x140c6a13a: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v4405;

    // 0x140c6a15e: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x140c6a1a6: mov qword ptr [rbp - 0x70], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x140c6a225: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3921;

    // 0x140c6a2b2: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140c6a2b9: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4958;

    // 0x140c6a2fb: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v5032;

    // 0x140c6a379: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4986;

    // 0x140c6a3af: mov qword ptr [rbp - 0x168], r14
    *(uint8_t*)0x7fff001feccf = 0x28;
    *(uint8_t*)0x7fff001fecce = 0xa8;
    *(uint8_t*)0x7fff001feccd = 0xc4;
    *(uint8_t*)0x7fff001feccc = 0x63;
    *(uint8_t*)0x7fff001feccb = 0xc1;
    *(uint8_t*)0x7fff001fecca = 0xb;
    *(uint8_t*)0x7fff001fecc9 = 0x93;
    *(uint64_t*)0x7fff001fecc8 = v5244;

    // 0x140c6a4f0: mov qword ptr [rax + r9], rdi
    *(uint64_t*)0x7fff001fedb8 = v5554;

    // 0x140c6a52b: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v5670;

    // 0x140c6a63d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5967;

    // 0x140c6a6ff: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v6198;

    // 0x140c6a74a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v6290;

    // 0x140c6a767: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140c6a7a3: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v6397;

    // 0x140c6a7cc: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v6454;

    // 0x140c6a804: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v6527;

    // 0x140c6a85f: mov qword ptr [rbp - 0x90], r11
    *(uint64_t*)0x7fff001feda0 = v6644;

    // 0x140c6a8c3: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v6768;

    // 0x140c6a980: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6712;

    // 0x140c6a998: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t497;
    *(uint8_t*)0x7fff001fed96 = t498;
    *(uint8_t*)0x7fff001fed95 = t499;
    *(uint8_t*)0x7fff001fed94 = t500;
    *(uint8_t*)0x7fff001fed93 = t501;
    *(uint8_t*)0x7fff001fed92 = t502;
    *(uint8_t*)0x7fff001fed91 = t503;
    *(uint64_t*)0x7fff001fed90 = v7090;

    // 0x140c6aa1c: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v7267;

    // 0x140c6aa48: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v7084;

    // 0x140c6aa80: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t511;
    *(uint8_t*)0x7fff001fed7e = t512;
    *(uint8_t*)0x7fff001fed7d = t513;
    *(uint8_t*)0x7fff001fed7c = t514;
    *(uint8_t*)0x7fff001fed7b = t515;
    *(uint8_t*)0x7fff001fed7a = t516;
    *(uint8_t*)0x7fff001fed79 = t517;
    *(uint64_t*)0x7fff001fed78 = v7382;

    // 0x140c6aab9: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v7455;

    // 0x140c6aac3: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v7364;

    // 0x140c6aad1: mov dword ptr [rbp - 0x2c], ecx
    *(uint32_t*)0x7fff001fee04 = 0xf1;

    // 0x140c6ab06: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v7560;

    // 0x140c6ab1d: or eax, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x140c6ab1f: lea esi, [rdx + rcx]
    *(bytes<0>*)<sym> = t519;

    // 0x140c6ab2a: sub esi, eax
    *(bytes<0>*)<sym> = t520;

    // 0x140c6ab3a: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v7613;

    // 0x140c6ab60: mov edx, edi
    *(bytes<0>*)<sym> = t521;

    // 0x140c6ab67: and edx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x140c6ab69: and ecx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x140c6ab6b: and esi, eax
    *(bytes<0>*)<sym> = t524;

    // 0x140c6ab87: mov r9d, r12d
    *(bytes<0>*)<sym> = t525;

    // 0x140c6ab8a: and r9d, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x140c6ab8d: lea r11d, [r8 + r12]
    *(bytes<0>*)<sym> = t527;

    // 0x140c6ab91: or r12d, r8d
    *(bytes<0>*)<sym> = t528;

    // 0x140c6ab96: cmp edx, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x140c6ab9e: cmp esi, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x140c6aba3: add r11d, edi
    *(bytes<0>*)<sym> = t531;

    // 0x140c6aba9: and ecx, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x140c6abac: sub r11d, r12d
    *(bytes<0>*)<sym> = t533;

    // 0x140c6abaf: sub r11d, ebx
    *(bytes<0>*)<sym> = t534;

    // 0x140c6abb2: and r10d, r11d
    *(bytes<0>*)<sym> = t535;

    // 0x140c6abcd: or r14d, edx
    *(bytes<0>*)<sym> = t536;

    // 0x140c6abd2: cmp r9d, ecx
    *(bytes<0>*)<sym> = t537;

    // 0x140c6abd8: add r8d, edi
    *(bytes<0>*)<sym> = t538;

    // 0x140c6abde: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = t539;

    // 0x140c6abe9: and r9d, edi
    *(bytes<0>*)<sym> = t540;

    // 0x140c6abec: or r9d, eax
    *(bytes<0>*)<sym> = t541;

    // 0x140c6abf1: cmp r10d, ecx
    *(bytes<0>*)<sym> = t542;

    // 0x140c6abfc: mov qword ptr [rcx], rdi
    *(uint64_t*)0x7fff001fee40 = v7935;

    // 0x140c6ac06: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t543;
    *(uint8_t*)0x7fff001fee4e = t544;
    *(uint8_t*)0x7fff001fee4d = t545;
    *(uint8_t*)0x7fff001fee4c = t546;
    *(uint8_t*)0x7fff001fee4b = t547;
    *(uint8_t*)0x7fff001fee4a = t548;
    *(uint8_t*)0x7fff001fee49 = t549;
    *(uint64_t*)0x7fff001fee48 = v7948;

    // 0x140c6ac0e: mov qword ptr [rcx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t550;
    *(uint8_t*)0x7fff001fee76 = t551;
    *(uint8_t*)0x7fff001fee75 = t552;
    *(uint8_t*)0x7fff001fee74 = t553;
    *(uint8_t*)0x7fff001fee73 = t554;
    *(uint8_t*)0x7fff001fee72 = t555;
    *(uint8_t*)0x7fff001fee71 = t556;
    *(uint64_t*)0x7fff001fee70 = v7961;

    // 0x140c6ac19: mov qword ptr [rcx + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t557;
    *(uint8_t*)0x7fff001fee96 = t558;
    *(uint8_t*)0x7fff001fee95 = t559;
    *(uint8_t*)0x7fff001fee94 = t560;
    *(uint8_t*)0x7fff001fee93 = t561;
    *(uint8_t*)0x7fff001fee92 = t562;
    *(uint8_t*)0x7fff001fee91 = t563;
    *(uint64_t*)0x7fff001fee90 = v7974;

    // 0x140c6ac20: add r12d, ebx
    *(bytes<0>*)<sym> = t564;

    // 0x140c6ac23: neg r12d
    *(bytes<0>*)<sym> = t565;

    // 0x140c6ac28: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = t566;

    // 0x140c6ac32: and ecx, ebx
    *(bytes<0>*)<sym> = t567;

    // 0x140c6ac34: or ecx, eax
    *(bytes<0>*)<sym> = t568;

    // 0x140c6ac36: add ecx, r14d
    *(bytes<0>*)<sym> = t569;

    // 0x140c6ac39: add r11d, edx
    *(bytes<0>*)<sym> = t570;

    // 0x140c6ac3c: add r11d, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x140c6ac3f: sub r11d, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x140c6ac5a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v8093;

    // 0x140c6acc6: or ebx, r9d
    *(bytes<0>*)<sym> = t580;

    // 0x140c6acc9: cmp rdx, r8
    *(bytes<0>*)<sym> = t581;

    // 0x140c6accc: adc r10d, r9d
    *(bytes<0>*)<sym> = t582;

    // 0x140c6acd2: cmp rdx, rax
    *(bytes<0>*)<sym> = t583;

    // 0x140c6acd5: sbb r10d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x140c6ace3: mov qword ptr [rdi + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v8276;

    // 0x140c6ad2d: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t585;
    *(uint8_t*)0x7fff001fef2e = t586;
    *(uint8_t*)0x7fff001fef2d = t587;
    *(uint8_t*)0x7fff001fef2c = t588;
    *(uint8_t*)0x7fff001fef2b = t589;
    *(uint8_t*)0x7fff001fef2a = t590;
    *(uint8_t*)0x7fff001fef29 = t591;
    *(uint64_t*)0x7fff001fef28 = v8392;

    // 0x140c6ad4e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8415;

    // 0x140c6ad67: mov qword ptr [rsi + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v8471;

    // 0x140c6af07: mov qword ptr [rax + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = t592;
    *(uint8_t*)0x7fff001fef3e = t593;
    *(uint8_t*)0x7fff001fef3d = t594;
    *(uint8_t*)0x7fff001fef3c = t595;
    *(uint8_t*)0x7fff001fef3b = t596;
    *(uint8_t*)0x7fff001fef3a = t597;
    *(uint8_t*)0x7fff001fef39 = t598;
    *(uint64_t*)0x7fff001fef38 = v8925;

    // 0x140c6afa8: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v9070;

    // 0x140c6afe4: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9147;

    // 0x140c6aff2: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v9170;

    // 0x140c6b0b6: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9379;

    // 0x140c6b0fd: mov qword ptr [rdx + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t599;
    *(uint8_t*)0x7fff001fef46 = t600;
    *(uint8_t*)0x7fff001fef45 = t601;
    *(uint8_t*)0x7fff001fef44 = t602;
    *(uint8_t*)0x7fff001fef43 = t603;
    *(uint8_t*)0x7fff001fef42 = t604;
    *(uint8_t*)0x7fff001fef41 = t605;
    *(uint64_t*)0x7fff001fef40 = v9467;

    // 0x140c6b129: mov qword ptr [rdx + 0x120], rbx
    *(uint8_t*)0x7fff001fef67 = t606;
    *(uint8_t*)0x7fff001fef66 = t607;
    *(uint8_t*)0x7fff001fef65 = t608;
    *(uint8_t*)0x7fff001fef64 = t609;
    *(uint8_t*)0x7fff001fef63 = t610;
    *(uint8_t*)0x7fff001fef62 = t611;
    *(uint8_t*)0x7fff001fef61 = t612;
    *(uint64_t*)0x7fff001fef60 = v9520;

    // 0x140c6b149: mov qword ptr [rdx + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
    *(uint64_t*)0x7fff001fefb0 = v9579;

    // 0x140c6b16b: mov qword ptr [rdx + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v9624;

    // 0x14078cbda: push rbp
    *(uint8_t*)0x7fff001fee37 = t620;
    *(uint8_t*)0x7fff001fee36 = t621;
    *(uint8_t*)0x7fff001fee35 = t622;
    *(uint8_t*)0x7fff001fee34 = t623;
    *(uint8_t*)0x7fff001fee33 = t624;
    *(uint8_t*)0x7fff001fee32 = t625;
    *(uint8_t*)0x7fff001fee31 = t626;
    *(uint64_t*)0x7fff001fee30 = v9727;

    // 0x14078cbf5: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v9756;

    // 0x14078cc1d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf94463a484c2976d;

    // 0x14078cc26: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9797;

    // 0x14078cc39: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf94463a484c2976e;

    // 0x14078cc90: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v9869;

    // 0x14078ccc7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcd825ea8448da20b;

    // 0x14078ccca: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x14078ccda: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xcd825ea8448da20c;

    // 0x14078ccea: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v10013;

    // 0x14078cd15: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v10076;

    // 0x14078cd43: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10136;

    // 0x14078cd6e: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xf0;
    *(uint64_t*)0x7fff001fed08 = v9754;

    // 0x14078cd78: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x1d;
    *(uint8_t*)0x7fff001fed36 = 0x82;
    *(uint8_t*)0x7fff001fed35 = 0xa8;
    *(uint8_t*)0x7fff001fed34 = 0x2a;
    *(uint8_t*)0x7fff001fed33 = 0xb;
    *(uint8_t*)0x7fff001fed32 = 0x74;
    *(uint8_t*)0x7fff001fed31 = 0xe7;
    *(uint64_t*)0x7fff001fed30 = v10207;

    // 0x14078cd99: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x95;
    *(uint8_t*)0x7fff001fed06 = 0xbf;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x84;
    *(uint8_t*)0x7fff001fed03 = 0xab;
    *(uint8_t*)0x7fff001fed02 = 0x42;
    *(uint8_t*)0x7fff001fed01 = 0x8c;
    *(uint64_t*)0x7fff001fed00 = v10237;

    // 0x14078cdcd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x40;

    // 0x14078cde0: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9b2aec416fb84c88;

    // 0x14078cde9: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10345;

    // 0x14078cdfa: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x37;
    *(uint8_t*)0x7fff001fedce = 0x1c;
    *(uint8_t*)0x7fff001fedcd = 0x7e;
    *(uint8_t*)0x7fff001fedcc = 0xb3;
    *(uint8_t*)0x7fff001fedcb = 0xac;
    *(uint8_t*)0x7fff001fedca = 0xc2;
    *(uint8_t*)0x7fff001fedc9 = 0xba;
    *(uint64_t*)0x7fff001fedc8 = v9769;

    // 0x14078ce1e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0xaf;
    *(uint8_t*)0x7fff001fed26 = 0xba;
    *(uint8_t*)0x7fff001fed25 = 0x3e;
    *(uint8_t*)0x7fff001fed24 = 0xdb;
    *(uint8_t*)0x7fff001fed23 = 0x47;
    *(uint8_t*)0x7fff001fed22 = 0xc8;
    *(uint8_t*)0x7fff001fed21 = 0x57;
    *(uint64_t*)0x7fff001fed20 = v10426;

    // 0x14078ce33: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v10445;

    // 0x14078ce5e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v10484;

    // 0x14078ced5: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cedb: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x471b131;

    // 0x14078cede: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x1f;
    *(uint8_t*)0x7fff001fed29 = 0xee;
    *(uint64_t*)0x7fff001fed28 = v10545;

    // 0x14078cee8: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xe;
    *(uint8_t*)0x7fff001fed9e = 0xe4;
    *(uint8_t*)0x7fff001fed9d = 0xd8;
    *(uint8_t*)0x7fff001fed9c = 0xf2;
    *(uint8_t*)0x7fff001fed9b = 0x8c;
    *(uint8_t*)0x7fff001fed9a = 0x94;
    *(uint8_t*)0x7fff001fed99 = 0x4f;
    *(uint64_t*)0x7fff001fed98 = v10677;

    // 0x14078cef3: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t627;
    *(uint8_t*)0x7fff001fede6 = t628;
    *(uint8_t*)0x7fff001fede5 = t629;
    *(uint8_t*)0x7fff001fede4 = t630;
    *(uint8_t*)0x7fff001fede3 = t631;
    *(uint8_t*)0x7fff001fede2 = t632;
    *(uint8_t*)0x7fff001fede1 = t633;
    *(uint64_t*)0x7fff001fede0 = v10690;

    // 0x14078cefb: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t634;
    *(uint8_t*)0x7fff001fee0e = t635;
    *(uint8_t*)0x7fff001fee0d = t636;
    *(uint8_t*)0x7fff001fee0c = t637;
    *(uint8_t*)0x7fff001fee0b = t638;
    *(uint8_t*)0x7fff001fee0a = t639;
    *(uint8_t*)0x7fff001fee09 = t640;
    *(uint64_t*)0x7fff001fee08 = v10703;

    // 0x14078cf0a: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t641;
    *(uint8_t*)0x7fff001fee16 = t642;
    *(uint8_t*)0x7fff001fee15 = t643;
    *(uint8_t*)0x7fff001fee14 = t644;
    *(uint8_t*)0x7fff001fee13 = t645;
    *(uint8_t*)0x7fff001fee12 = t646;
    *(uint8_t*)0x7fff001fee11 = t647;
    *(uint64_t*)0x7fff001fee10 = v10718;

    // 0x14078cf15: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t648;
    *(uint8_t*)0x7fff001fed1e = t649;
    *(uint8_t*)0x7fff001fed1d = t650;
    *(uint8_t*)0x7fff001fed1c = t651;
    *(uint8_t*)0x7fff001fed1b = t652;
    *(uint8_t*)0x7fff001fed1a = t653;
    *(uint8_t*)0x7fff001fed19 = t654;
    *(uint64_t*)0x7fff001fed18 = v10731;

    // 0x14078cf23: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t655;
    *(uint8_t*)0x7fff001fedae = t656;
    *(uint8_t*)0x7fff001fedad = t657;
    *(uint8_t*)0x7fff001fedac = t658;
    *(uint8_t*)0x7fff001fedab = t659;
    *(uint8_t*)0x7fff001fedaa = t660;
    *(uint8_t*)0x7fff001feda9 = t661;
    *(uint64_t*)0x7fff001feda8 = v10744;

    // 0x14078cf31: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t662;
    *(uint8_t*)0x7fff001feda6 = t663;
    *(uint8_t*)0x7fff001feda5 = t664;
    *(uint8_t*)0x7fff001feda4 = t665;
    *(uint8_t*)0x7fff001feda3 = t666;
    *(uint8_t*)0x7fff001feda2 = t667;
    *(uint8_t*)0x7fff001feda1 = t668;
    *(uint64_t*)0x7fff001feda0 = v10757;

    // 0x14078cf3f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t669;
    *(uint8_t*)0x7fff001fedde = t670;
    *(uint8_t*)0x7fff001feddd = t671;
    *(uint8_t*)0x7fff001feddc = t672;
    *(uint8_t*)0x7fff001feddb = t673;
    *(uint8_t*)0x7fff001fedda = t674;
    *(uint8_t*)0x7fff001fedd9 = t675;
    *(uint64_t*)0x7fff001fedd8 = v10770;

    // 0x14078cf4a: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t676;
    *(uint8_t*)0x7fff001fedd6 = t677;
    *(uint8_t*)0x7fff001fedd5 = t678;
    *(uint8_t*)0x7fff001fedd4 = t679;
    *(uint8_t*)0x7fff001fedd3 = t680;
    *(uint8_t*)0x7fff001fedd2 = t681;
    *(uint8_t*)0x7fff001fedd1 = t682;
    *(uint64_t*)0x7fff001fedd0 = v10783;

    // 0x14078cf55: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t683;
    *(uint8_t*)0x7fff001fecfe = t684;
    *(uint8_t*)0x7fff001fecfd = t685;
    *(uint8_t*)0x7fff001fecfc = t686;
    *(uint8_t*)0x7fff001fecfb = t687;
    *(uint8_t*)0x7fff001fecfa = t688;
    *(uint8_t*)0x7fff001fecf9 = t689;
    *(uint64_t*)0x7fff001fecf8 = v10796;

    // 0x14078cf6a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10811;

    // 0x14078cf7c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10826;

    // 0x14078cf97: mov qword ptr [rdx + r13], r9
    *(uint64_t*)0x7fff001fece8 = v10849;

    // 0x14078cfbc: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cfc8: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078cfd6: cmp esi, r15d
    *(bytes<0>*)<sym> = 0x3ba0818;

    // 0x14078cffb: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x80;
    *(uint8_t*)0x7fff001fed3e = 0x1d;
    *(uint8_t*)0x7fff001fed3d = 0xd0;
    *(uint8_t*)0x7fff001fed3c = 0x40;
    *(uint8_t*)0x7fff001fed3b = 0xc4;
    *(uint8_t*)0x7fff001fed3a = 0x71;
    *(uint8_t*)0x7fff001fed39 = 0xb1;
    *(uint64_t*)0x7fff001fed38 = v11042;

    // 0x14078d0b2: cmp r9, rsi
    *(bytes<0>*)<sym> = v11229;

    // 0x14078d0bb: cmp r9, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d0cd: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xfa;
    *(uint8_t*)0x7fff001fed46 = 0xa4;
    *(uint8_t*)0x7fff001fed45 = 0x45;
    *(uint8_t*)0x7fff001fed44 = 0x9c;
    *(uint8_t*)0x7fff001fed43 = 0x31;
    *(uint8_t*)0x7fff001fed42 = 0xb2;
    *(uint8_t*)0x7fff001fed41 = 0xe9;
    *(uint64_t*)0x7fff001fed40 = v11304;

    // 0x14078d0f2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x14;
    *(uint8_t*)0x7fff001fed51 = 0xff;
    *(uint64_t*)0x7fff001fed50 = v11360;

    // 0x14078d226: mov qword ptr [rcx + rbx], r10
    *(uint8_t*)0x7fff001fecef = t690;
    *(uint8_t*)0x7fff001fecee = t691;
    *(uint8_t*)0x7fff001feced = t692;
    *(uint8_t*)0x7fff001fecec = t693;
    *(uint8_t*)0x7fff001feceb = t694;
    *(uint8_t*)0x7fff001fecea = t695;
    *(uint8_t*)0x7fff001fece9 = t696;
    *(uint64_t*)0x7fff001fece8 = v11694;

    // 0x14078d240: cmp r9, rcx
    *(bytes<0>*)<sym> = t697;

    // 0x14078d246: and eax, esi
    *(bytes<0>*)<sym> = t698;

    // 0x14078d33c: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v12023;

    // 0x14078d369: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12074;

    // 0x14078d39c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t699;
    *(uint8_t*)0x7fff001fed4e = t700;
    *(uint8_t*)0x7fff001fed4d = t701;
    *(uint8_t*)0x7fff001fed4c = t702;
    *(uint8_t*)0x7fff001fed4b = t703;
    *(uint8_t*)0x7fff001fed4a = t704;
    *(uint8_t*)0x7fff001fed49 = t705;
    *(uint64_t*)0x7fff001fed48 = v12145;

    // 0x14078d450: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t706;
    *(uint8_t*)0x7fff001fed6e = t707;
    *(uint8_t*)0x7fff001fed6d = t708;
    *(uint8_t*)0x7fff001fed6c = t709;
    *(uint8_t*)0x7fff001fed6b = t710;
    *(uint8_t*)0x7fff001fed6a = t711;
    *(uint8_t*)0x7fff001fed69 = t712;
    *(uint64_t*)0x7fff001fed68 = v12354;

    // 0x14078d493: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t713;
    *(uint8_t*)0x7fff001fed66 = t714;
    *(uint8_t*)0x7fff001fed65 = t715;
    *(uint8_t*)0x7fff001fed64 = t716;
    *(uint8_t*)0x7fff001fed63 = t717;
    *(uint8_t*)0x7fff001fed62 = t718;
    *(uint8_t*)0x7fff001fed61 = t719;
    *(uint64_t*)0x7fff001fed60 = v12434;

    // 0x14078d4b4: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t720;
    *(uint8_t*)0x7fff001fed76 = t721;
    *(uint8_t*)0x7fff001fed75 = t722;
    *(uint8_t*)0x7fff001fed74 = t723;
    *(uint8_t*)0x7fff001fed73 = t724;
    *(uint8_t*)0x7fff001fed72 = t725;
    *(uint8_t*)0x7fff001fed71 = t726;
    *(uint64_t*)0x7fff001fed70 = v12472;

    // 0x14078d4d4: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12513;

    // 0x14078d4ef: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12548;

    // 0x14078d522: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t727;
    *(uint8_t*)0x7fff001fed5e = t728;
    *(uint8_t*)0x7fff001fed5d = t729;
    *(uint8_t*)0x7fff001fed5c = t730;
    *(uint8_t*)0x7fff001fed5b = t731;
    *(uint8_t*)0x7fff001fed5a = t732;
    *(uint8_t*)0x7fff001fed59 = t733;
    *(uint64_t*)0x7fff001fed58 = v12619;

    // 0x14078d5ee: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = 0x44;

    // 0x14078d614: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12898;

    // 0x14078d665: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x529a6f0882512b52;

    // 0x14078d6d2: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t734;
    *(uint8_t*)0x7fff001fed7e = t735;
    *(uint8_t*)0x7fff001fed7d = t736;
    *(uint8_t*)0x7fff001fed7c = t737;
    *(uint8_t*)0x7fff001fed7b = t738;
    *(uint8_t*)0x7fff001fed7a = t739;
    *(uint8_t*)0x7fff001fed79 = t740;
    *(uint64_t*)0x7fff001fed78 = v13143;

    // 0x14078d735: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13242;

    // 0x14078d768: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13141;

    // 0x14078d76f: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13365;

    // 0x14078d783: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x8d;
    *(uint8_t*)0x7fff001fede6 = 0x71;
    *(uint8_t*)0x7fff001fede5 = 0x77;
    *(uint8_t*)0x7fff001fede4 = 0x99;
    *(uint8_t*)0x7fff001fede3 = 0x65;
    *(uint8_t*)0x7fff001fede2 = 0x21;
    *(uint8_t*)0x7fff001fede1 = 0xd3;
    *(uint64_t*)0x7fff001fede0 = v13386;

    // 0x14078d797: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa6;
    *(uint8_t*)0x7fff001fedde = 0x5f;
    *(uint8_t*)0x7fff001feddd = 0xf7;
    *(uint8_t*)0x7fff001feddc = 0x60;
    *(uint8_t*)0x7fff001feddb = 0xe4;
    *(uint8_t*)0x7fff001fedda = 0xb4;
    *(uint8_t*)0x7fff001fedd9 = 0xa5;
    *(uint64_t*)0x7fff001fedd8 = v13408;

    // 0x14078d80c: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = t741;
    *(uint8_t*)0x7fff001fedd6 = t742;
    *(uint8_t*)0x7fff001fedd5 = t743;
    *(uint8_t*)0x7fff001fedd4 = t744;
    *(uint8_t*)0x7fff001fedd3 = t745;
    *(uint8_t*)0x7fff001fedd2 = t746;
    *(uint8_t*)0x7fff001fedd1 = t747;
    *(uint64_t*)0x7fff001fedd0 = v13582;

    // 0x14078d817: or eax, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x14078d819: lea edx, [rcx + r13]
    *(bytes<0>*)<sym> = t748;

    // 0x14078d827: mov eax, ecx
    *(bytes<0>*)<sym> = t748;

    // 0x14078d82c: and eax, r11d
    *(bytes<0>*)<sym> = t749;

    // 0x14078d82f: and edi, r11d
    *(bytes<0>*)<sym> = t750;

    // 0x14078d846: mov esi, r12d
    *(bytes<0>*)<sym> = t751;

    // 0x14078d849: and esi, r11d
    *(bytes<0>*)<sym> = t752;

    // 0x14078d84c: lea r9d, [rcx + r12]
    *(bytes<0>*)<sym> = t751;

    // 0x14078d850: or r12d, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x14078d855: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d85c: cmp edx, edi
    *(bytes<0>*)<sym> = t753;

    // 0x14078d861: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t754;

    // 0x14078d86d: sub r9d, eax
    *(bytes<0>*)<sym> = t755;

    // 0x14078d87a: and r8d, r11d
    *(bytes<0>*)<sym> = t756;

    // 0x14078d87d: and r10d, r11d
    *(bytes<0>*)<sym> = t757;

    // 0x14078d887: mov eax, r9d
    *(bytes<0>*)<sym> = t758;

    // 0x14078d88a: and eax, r11d
    *(bytes<0>*)<sym> = t759;

    // 0x14078d88d: mov dword ptr [rbp - 0x70], eax
    *(uint8_t*)0x7fff001fedc3 = t760;
    *(uint8_t*)0x7fff001fedc2 = t761;
    *(uint8_t*)0x7fff001fedc1 = t762;
    *(uint32_t*)0x7fff001fedc0 = v13810;

    // 0x14078d894: lea eax, [r9 + r13]
    *(bytes<0>*)<sym> = t758;

    // 0x14078d898: or r9d, r13d
    *(bytes<0>*)<sym> = t758;

    // 0x14078d89e: cmp esi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d8be: mov dword ptr [rbp - 0x6c], ebx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x14078d8c5: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d8d9: cmp r10d, r8d
    *(bytes<0>*)<sym> = t763;

    // 0x14078d8e0: mov ecx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t754;

    // 0x14078d8e3: add r12d, ecx
    *(bytes<0>*)<sym> = t764;

    // 0x14078d8e6: neg r12d
    *(bytes<0>*)<sym> = t765;

    // 0x14078d8eb: test r12d, 0x1fffff
    *(bytes<0>*)<sym> = t766;

    // 0x14078d902: mov edx, ebx
    *(bytes<0>*)<sym> = t767;

    // 0x14078d904: and edx, ecx
    *(bytes<0>*)<sym> = t768;

    // 0x14078d906: or edx, r14d
    *(bytes<0>*)<sym> = t769;

    // 0x14078d90e: and r10d, r11d
    *(bytes<0>*)<sym> = t770;

    // 0x14078d914: sub eax, edx
    *(bytes<0>*)<sym> = t771;

    // 0x14078d916: and r11d, eax
    *(bytes<0>*)<sym> = t772;

    // 0x14078d930: mov ecx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x14078d93a: cmp dword ptr [rbp - 0x70], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d94c: test esi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14078d95d: cmp r11d, r10d
    *(bytes<0>*)<sym> = t774;

    // 0x14078d97b: mov qword ptr [rsi + rdi], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14174;

    // 0x14078d985: add edx, r9d
    *(bytes<0>*)<sym> = t775;

    // 0x14078d988: neg edx
    *(bytes<0>*)<sym> = t776;

    // 0x14078d98a: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t777;

    // 0x14078d99a: movzx eax, dl
    *(bytes<0>*)<sym> = t778;
    *(bytes<0>*)<sym> = t779;

    // 0x14078da21: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t780;
    *(uint8_t*)0x7fff001fee16 = t781;
    *(uint8_t*)0x7fff001fee15 = t782;
    *(uint8_t*)0x7fff001fee14 = t783;
    *(uint8_t*)0x7fff001fee13 = t784;
    *(uint8_t*)0x7fff001fee12 = t785;
    *(uint8_t*)0x7fff001fee11 = t786;
    *(uint64_t*)0x7fff001fee10 = v14381;

    // 0x14078da2c: mov qword ptr [r10], r11
    *(uint8_t*)0x7fff001fee47 = t780;
    *(uint8_t*)0x7fff001fee46 = t781;
    *(uint8_t*)0x7fff001fee45 = t782;
    *(uint8_t*)0x7fff001fee44 = t783;
    *(uint8_t*)0x7fff001fee43 = t784;
    *(uint8_t*)0x7fff001fee42 = t785;
    *(uint8_t*)0x7fff001fee41 = t786;
    *(uint64_t*)0x7fff001fee40 = v14381;

    // 0x14078da36: mov qword ptr [r10 + 8], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v14407;

    // 0x14078da3e: mov qword ptr [r10 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t787;
    *(uint8_t*)0x7fff001fee76 = t788;
    *(uint8_t*)0x7fff001fee75 = t789;
    *(uint8_t*)0x7fff001fee74 = t790;
    *(uint8_t*)0x7fff001fee73 = t791;
    *(uint8_t*)0x7fff001fee72 = t792;
    *(uint8_t*)0x7fff001fee71 = t793;
    *(uint64_t*)0x7fff001fee70 = v14420;

    // 0x14078da42: mov qword ptr [r10 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t794;
    *(uint8_t*)0x7fff001feece = t795;
    *(uint8_t*)0x7fff001feecd = t796;
    *(uint8_t*)0x7fff001feecc = t797;
    *(uint8_t*)0x7fff001feecb = t798;
    *(uint8_t*)0x7fff001feeca = t799;
    *(uint8_t*)0x7fff001feec9 = t800;
    *(uint64_t*)0x7fff001feec8 = v14335;

    // 0x14078da52: movzx edi, bl
    *(bytes<0>*)<sym> = t801;
    *(bytes<0>*)<sym> = t802;

    // 0x14078da7b: mov qword ptr [r10 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t803;
    *(uint8_t*)0x7fff001feeee = t804;
    *(uint8_t*)0x7fff001feeed = t805;
    *(uint8_t*)0x7fff001feeec = t806;
    *(uint8_t*)0x7fff001feeeb = t807;
    *(uint8_t*)0x7fff001feeea = t808;
    *(uint8_t*)0x7fff001feee9 = t809;
    *(uint64_t*)0x7fff001feee8 = v14487;

    // 0x14078dab4: mov qword ptr [r10 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t810;
    *(uint8_t*)0x7fff001fef2e = t811;
    *(uint8_t*)0x7fff001fef2d = t812;
    *(uint8_t*)0x7fff001fef2c = t813;
    *(uint8_t*)0x7fff001fef2b = t814;
    *(uint8_t*)0x7fff001fef2a = t815;
    *(uint8_t*)0x7fff001fef29 = t816;
    *(uint64_t*)0x7fff001fef28 = v14556;

    // 0x14078db0b: mov qword ptr [r10 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14678;

    // 0x14078db63: mov qword ptr [r10 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t817;
    *(uint8_t*)0x7fff001fef3e = t818;
    *(uint8_t*)0x7fff001fef3d = t819;
    *(uint8_t*)0x7fff001fef3c = t820;
    *(uint8_t*)0x7fff001fef3b = t821;
    *(uint8_t*)0x7fff001fef3a = t822;
    *(uint8_t*)0x7fff001fef39 = t823;
    *(uint64_t*)0x7fff001fef38 = v14795;

    // 0x14078dc10: mov qword ptr [r10 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v14997;

    // 0x14078dc6c: mov qword ptr [r10 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t824;
    *(uint8_t*)0x7fff001fefde = t825;
    *(uint8_t*)0x7fff001fefdd = t826;
    *(uint8_t*)0x7fff001fefdc = t827;
    *(uint8_t*)0x7fff001fefdb = t828;
    *(uint8_t*)0x7fff001fefda = t829;
    *(uint8_t*)0x7fff001fefd9 = t830;
    *(uint64_t*)0x7fff001fefd8 = v15092;

    // 0x140407826: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x78;
    *(uint64_t*)0x7fff001fee38 = 0x14040782b;

    // 0x140407833: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x78;
    *(uint64_t*)0x7fff001feff8 = 0x140407837;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t831;
    *(uint8_t*)0x7fff001feff6 = t832;
    *(uint8_t*)0x7fff001feff5 = t833;
    *(uint8_t*)0x7fff001feff4 = t834;
    *(uint8_t*)0x7fff001feff3 = t835;
    *(uint8_t*)0x7fff001feff2 = t836;
    *(uint8_t*)0x7fff001feff1 = t837;
    *(uint64_t*)0x7fff001feff0 = v15279;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t838;
    *(uint8_t*)0x7fff001fefee = t839;
    *(uint8_t*)0x7fff001fefed = t840;
    *(uint8_t*)0x7fff001fefec = t841;
    *(uint8_t*)0x7fff001fefeb = t842;
    *(uint8_t*)0x7fff001fefea = t843;
    *(uint8_t*)0x7fff001fefe9 = t844;
    *(uint64_t*)0x7fff001fefe8 = v15287;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t845;
    *(uint8_t*)0x7fff001fefe6 = t846;
    *(uint8_t*)0x7fff001fefe5 = t847;
    *(uint8_t*)0x7fff001fefe4 = t848;
    *(uint8_t*)0x7fff001fefe3 = t849;
    *(uint8_t*)0x7fff001fefe2 = t850;
    *(uint8_t*)0x7fff001fefe1 = t851;
    *(uint64_t*)0x7fff001fefe0 = v15319;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t852;
    *(uint8_t*)0x7fff001fefde = t853;
    *(uint8_t*)0x7fff001fefdd = t854;
    *(uint8_t*)0x7fff001fefdc = t855;
    *(uint8_t*)0x7fff001fefdb = t856;
    *(uint8_t*)0x7fff001fefda = t857;
    *(uint8_t*)0x7fff001fefd9 = t858;
    *(uint64_t*)0x7fff001fefd8 = v15317;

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
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;
```
