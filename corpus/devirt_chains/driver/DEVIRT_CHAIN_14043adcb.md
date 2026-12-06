# Devirtualized pseudocode — chain driver_14043adcb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043adcb` |
| seed | `0x8c7e4acd625cb96a` |
| insns_emulated | `4000` |
| expected_insns | `2098` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5afa2cb3c6c3f6e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2159 |
| raw mem_writes | 6039 |
| stmts after lifting | 8198 |
| constant-only writes before fold | 5949 |
| constant-only writes after fold  | 5949 |
| byte-stores coalesced | 328 |
| stmts killed by DCE | 5274 |
| CSE duplicate RHS avoided | 31 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xea1f178791693809
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef38
   rip = 0x5afa2cb3c6c3f6e6
```

## CSE common sub-expressions

```
    t1 = (v2883 - v2879)
    t2 = (v2893 - v2835)
    t3 = (v2903 + v2895)
    t4 = (v2835 + v2879)
    t5 = (v2930 + v2926)
    t6 = (v3254 - v2985)
    t7 = (v3256 + v3247)
    t8 = (v3275 - v3165)
    t9 = (v3283 - v3192)
   t10 = (v3299 + v3291)
   t11 = -(v3309)
   t12 = (v3393 + v3309)
   t13 = (v2885 - v3446)
   t14 = (v3461 + v3453)
   t15 = (v3488 - v3475)
   t16 = (v3504 + v3496)
   t17 = (v3463 - v3475)
   t18 = (v3446 + v2879)
   t19 = (v3522 + v3475)
   t20 = (v3514 - v3549)
   t21 = (v3530 + v3549)
   t22 = (v3607 + v2879)
   t23 = (v3683 + v3598)
   t24 = (v5320 ^ v5316)
   t25 = (v5322 * v5316)
   t26 = (v5333 >> 0x3c)
   t27 = (v5342 >> 0x20)
   t28 = (v5344 >> (zext<64>(extract<7:0>(v5335)) & 0x3f))
   t29 = (v5351 ^ v5329)
   t30 = (v5367 ^ v5365)
   t31 = (v5369 * v5365)
   t32 = (v5380 >> 0x3c)
   t33 = (v5389 >> 0x20)
   t34 = (v5391 >> (zext<64>(extract<7:0>(v5382)) & 0x3f))
   t35 = (v5358 * v5316)
   t36 = (v5398 ^ v5376)
   t37 = (v5409 * v5365)
   t38 = (v5416 ^ v5405)
   t39 = (v5429 ^ v5427)
   t40 = (v5431 * v5427)
   t41 = (v5442 >> 0x3c)
   t42 = (v5451 >> 0x20)
   t43 = (v5453 >> (zext<64>(extract<7:0>(v5444)) & 0x3f))
   t44 = (v5467 ^ v5420)
   t45 = (v5460 ^ v5438)
   t46 = (v5476 * v5427)
   t47 = (v5483 ^ v5405)
   t48 = (v5494 ^ v5487)
   t49 = (v5496 | v5469)
   t50 = (v5512 ^ v5510)
   t51 = (v5516 * v5510)
   t52 = (v5527 >> 0x3c)
   t53 = (v5536 >> 0x20)
   t54 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t55 = (v5545 ^ v5523)
   t56 = (v5552 * v5510)
   t57 = (v5559 ^ v5405)
   t58 = (v5570 ^ v5563)
   t59 = (v5572 | v5503)
   t60 = concat(0x0, ((v5622 == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v5628)
   t62 = (v5651 ^ v5649)
   t63 = (v5653 * v5649)
   t64 = (v5664 >> 0x3c)
   t65 = (v5673 >> 0x20)
   t66 = (v5675 >> (zext<64>(extract<7:0>(v5666)) & 0x3f))
   t67 = (v5682 ^ v5660)
   t68 = (v5689 * v5649)
   t69 = (v5696 ^ v5405)
   t70 = (v5700 - v5308)
   t71 = (v5707 - v5613)
   t72 = (v5727 ^ v5723)
   t73 = (v5729 * v5723)
   t74 = (v5740 >> 0x3c)
   t75 = (v5749 >> 0x20)
   t76 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
   t77 = (v5765 + v5715)
   t78 = (v5758 ^ v5736)
   t79 = (v5775 * v5723)
   t80 = (v5788 ^ v5786)
   t81 = (v5790 * v5786)
   t82 = (v5801 >> 0x3c)
   t83 = (v5810 >> 0x20)
   t84 = (v5812 >> (zext<64>(extract<7:0>(v5803)) & 0x3f))
   t85 = (v5819 ^ v5797)
   t86 = (v5826 * v5786)
   t87 = (v5782 ^ v5833)
   t88 = (v5846 ^ v5844)
   t89 = (v5848 * v5844)
   t90 = (v5859 >> 0x3c)
   t91 = (v5868 >> 0x20)
   t92 = (v5870 >> (zext<64>(extract<7:0>(v5861)) & 0x3f))
   t93 = (v5884 ^ v5837)
   t94 = (v5877 ^ v5855)
   t95 = (v5893 * v5844)
   t96 = (v5900 ^ v5833)
   t97 = (v5911 ^ v5904)
   t98 = (v5913 | v5886)
   t99 = (v5929 ^ v5927)
  t100 = (v5931 * v5927)
  t101 = (v5942 >> 0x3c)
  t102 = (v5951 >> 0x20)
  t103 = (v5953 >> (zext<64>(extract<7:0>(v5944)) & 0x3f))
  t104 = (v5960 ^ v5938)
  t105 = (v5967 * v5927)
  t106 = (v5974 ^ v5833)
  t107 = (v5985 ^ v5978)
  t108 = (v5767 * v5636)
  t109 = (v5613 + v5994)
  t110 = (v6011 + v5308)
  t111 = (v6021 - v6013)
  t112 = (v5987 | v5920)
  t113 = concat(0x0, ((v6060 == 1) ? 0x1 : 0x0))
  t114 = (v5725 ^ v6064)
  t115 = (v6066 * v6064)
  t116 = (v6077 >> 0x3c)
  t117 = (v6086 >> 0x20)
  t118 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
  t119 = (v6095 ^ v6073)
  t120 = (v6109 * v6064)
  t121 = (v6116 ^ v5833)
  t122 = (v6138 - v5308)
  t123 = (v6140 - v5613)
  t124 = (v6148 - v5994)
  t125 = (v6172 + v6164)
  t126 = (v6013 + v2792)
  t127 = (v6198 + v6190)
  t128 = (v6286 - v6278)
  t129 = (v6298 | v6300)
  t130 = (v6344 * v6326)
  t131 = (v6350 - v6278)
  t132 = (v6278 + v6346)
  t133 = (v6352 - v6346)
  t134 = (v6288 - v6346)
  t135 = (v6459 | v6311)
  t136 = (v6479 * v6444)
  t137 = (v6489 - v6481)
  t138 = (v6444 - v6481)
  t139 = (v6564 - v6214)
  t140 = (v6566 + v6574)
  t141 = (v6574 - v6580)
  t142 = (v6584 + v6578)
  t143 = (v6592 - v6214)
  t144 = (v6580 + v6214)
  t145 = (v6636 - v6632)
  t146 = (v6594 - v6632)
  t147 = (v6610 + v6632)
  t148 = (v6644 * v6296)
  t149 = (v6652 - v6668)
  t150 = (v6660 + v6668)
  t151 = (v6688 + v6680)
  t152 = (v6732 - v3633)
  t153 = (v6742 + v6734)
  t154 = (v6779 + v6485)
  t155 = (v6917 * v6472)
  t156 = (v6925 - v6919)
  t157 = (v6909 - v6919)
  t158 = (v7257 | v7116)
  t159 = (v7287 * v7106)
  t160 = (v7317 * v7271)
  t161 = (v7323 + v7319)
  t162 = (v7325 * v7333)
  t163 = (v7116 | v7255)
  t164 = (v7362 | v7369)
  t165 = -(v7378)
  t166 = (v7414 * v6302)
  t167 = (v7354 - v7378)
  t168 = (v7426 + v7422)
  t169 = (v7434 - v7422)
  t170 = (v7497 * v7489)
  t171 = zext<?>(v7527)
  t172 = (v7530 - v7398)
  t173 = (v7540 * v7532)
  t174 = (v7528 - v7398)
  t175 = (v7398 + v7542)
  t176 = (v7546 - v7542)
  t177 = (v7532 - v7542)
  t178 = (v7623 - v7621)
  t179 = (v7625 - v7655)
  t180 = (v7669 + v7667)
  t181 = (v7801 * v7255)
  t182 = (v7791 - v7809)
  t183 = (v7821 + v7813)
  t184 = (v7845 + v7843)
  t185 = (v7875 + v7809)
  t186 = (v7907 + v7899)
  t187 = (v7909 + v6243)
  t188 = (v7975 - v7962)
  t189 = (v7977 - v7968)
  t190 = (v8004 + v7996)
  t191 = (v7968 + v7962)
  t192 = (v8110 + v8106)
  t193 = (v8891 ^ v8889)
  t194 = (v8893 * v8889)
  t195 = (v8904 >> 0x3c)
  t196 = (v8913 >> 0x20)
  t197 = (v8915 >> (zext<64>(extract<7:0>(v8906)) & 0x3f))
  t198 = (v8922 ^ v8900)
  t199 = (v8929 * v8889)
  t200 = (v8942 ^ v8940)
  t201 = (v8944 * v8940)
  t202 = (v8955 >> 0x3c)
  t203 = (v8964 >> 0x20)
  t204 = (v8966 >> (zext<64>(extract<7:0>(v8957)) & 0x3f))
  t205 = (v8973 ^ v8951)
  t206 = (v8980 * v8940)
  t207 = (v8987 ^ v8936)
  t208 = (v8998 ^ v8991)
  t209 = (v9009 ^ v9007)
  t210 = (v9011 * v9007)
  t211 = (v9022 >> 0x3c)
  t212 = (v9031 >> 0x20)
  t213 = (v9033 >> (zext<64>(extract<7:0>(v9024)) & 0x3f))
  t214 = (v9040 ^ v9018)
  t215 = (v9047 * v9007)
  t216 = (v9054 ^ v8936)
  t217 = (v9078 ^ v9076)
  t218 = (v9091 * v9076)
  t219 = (v9102 >> 0x3c)
  t220 = (v9111 >> 0x20)
  t221 = (v9113 >> (zext<64>(extract<7:0>(v9104)) & 0x3f))
  t222 = (v9127 ^ v9058)
  t223 = (v9129 | v9000)
  t224 = (v9120 ^ v9098)
  t225 = (v9143 * v9076)
  t226 = (v9150 ^ v8936)
  t227 = (v9161 ^ v9154)
  t228 = (v9163 | v9136)
  t229 = concat(0x0, ((v9213 == 1) ? 0x1 : 0x0))
  t230 = (v9354 * v7335)
  t231 = (v9476 - v7962)
  t232 = (v9468 + v9478)
  t233 = (v9595 * v8887)
  t234 = (v9614 & v9612)
  t235 = (0x540 + v9597)
  t236 = (v9623 & v9612)
  t237 = (v9597 >> 0x22)
  t238 = zext<?>(v9647)
  t239 = (v9648 << 0x22)
  t240 = (v9656 | v9625)
  t241 = (v9680 - v9663)
  t242 = (v9577 - v9663)
  t243 = (v9925 & v9678)
  t244 = (v10094 + v9440)
  t245 = (v10140 - v10121)
  t246 = (v10150 + v10142)
  t247 = (v10160 + v10142)
  t248 = (v10110 & v10162)
  t249 = (v10181 + v10181)
  t250 = (v10152 - v10188)
  t251 = (v10162 & v9927)
  t252 = (v10196 & v9927)
  t253 = (v10251 & v9927)
  t254 = zext<?>(v10260)
  t255 = zext<?>(v10263)
  t256 = zext<?>(v10271)
  t257 = zext<?>(v10280)
  t258 = (v10288 >> 0x19)
  t259 = (v10308 >> 0x27)
  t260 = zext<?>(v10324)
  t261 = zext<?>(v10438)
  t262 = concat(0x0, (((~(v10476) & ~(v10480)) == 1) ? 0x1 : 0x0))
  t263 = (v10472 >> 0x26)
  t264 = zext<?>(v10525)
  t265 = zext<?>(v10534)
  t266 = zext<?>(v10537)
  t267 = zext<?>(v10546)
  t268 = zext<?>(v10551)
  t269 = zext<?>(v10560)
  t270 = zext<?>(v10580)
  t271 = zext<?>(v10589)
  t272 = zext<?>(v10612)
  t273 = zext<?>(v10615)
  t274 = zext<?>(v10624)
  t275 = (v10625 << 0xe)
  t276 = (v10633 + v10290)
  t277 = (v10640 + v10648)
  t278 = zext<?>(v10658)
  t279 = (v10650 & v10666)
  t280 = zext<?>(v10683)
  t281 = (v10684 << 0x27)
  t282 = (v10692 | v10668)
  t283 = (v10102 + v10788)
  t284 = (v10920 + v10913)
  t285 = (v10928 - v10121)
  t286 = (v10936 + v10944)
  t287 = (v10961 & v10954)
  t288 = (v10963 + v10963)
  t289 = (v10946 - v10978)
  t290 = (v10980 & v10666)
  t291 = zext<?>(v11041)
  t292 = zext<?>(v11051)
  t293 = zext<?>(v11068)
  t294 = zext<?>(v11085)
  t295 = zext<?>(v11102)
  t296 = zext<?>(v11111)
  t297 = (v10982 & v10666)
  t298 = zext<?>(v11135)
  t299 = zext<?>(v11144)
  t300 = (v11145 << 0x27)
  t301 = (v11153 | v11120)
  t302 = (v11169 ^ v11167)
  t303 = (v11171 * v11167)
  t304 = (v11182 >> 0x3c)
  t305 = (v11191 >> 0x20)
  t306 = (v11193 >> (zext<64>(extract<7:0>(v11184)) & 0x3f))
  t307 = (v11200 ^ v11178)
  t308 = (v11207 * v11167)
  t309 = (v11220 ^ v11218)
  t310 = (v11222 * v11218)
  t311 = (v11233 >> 0x3c)
  t312 = (v11242 >> 0x20)
  t313 = (v11244 >> (zext<64>(extract<7:0>(v11235)) & 0x3f))
  t314 = (v11251 ^ v11229)
  t315 = (v11258 * v11218)
  t316 = (v11265 ^ v11214)
  t317 = (v11276 ^ v11269)
  t318 = (v11287 ^ v11285)
  t319 = (v11289 * v11285)
  t320 = (v11300 >> 0x3c)
  t321 = (v11309 >> 0x20)
  t322 = (v11311 >> (zext<64>(extract<7:0>(v11302)) & 0x3f))
  t323 = (v11318 ^ v11296)
  t324 = (v11325 * v11285)
  t325 = (v11332 ^ v11214)
  t326 = (v11343 ^ v11336)
  t327 = (v11345 | v11278)
  t328 = concat(0x0, ((v11364 == 1) ? 0x1 : 0x0))
  t329 = (v11160 ^ v11368)
  t330 = (v11370 * v11368)
  t331 = (v11381 >> 0x3c)
  t332 = (v11390 >> 0x20)
  t333 = (v11392 >> (zext<64>(extract<7:0>(v11383)) & 0x3f))
  t334 = (v11399 ^ v11377)
  t335 = (v11406 * v11368)
  t336 = (v11413 ^ v11214)
  t337 = concat(0x0, ((v11439 == 1) ? 0x1 : 0x0))
  t338 = zext<?>(v11443)
  t339 = (v11453 - v10706)
  t340 = (v11479 + v11471)
  t341 = (v11481 * v11444)
  t342 = (v11506 + v10706)
  t343 = (v11514 + v11489)
  t344 = (v12715 ^ v12713)
  t345 = (v12717 * v12713)
  t346 = (v12728 >> 0x3c)
  t347 = (v12737 >> 0x20)
  t348 = (v12739 >> (zext<64>(extract<7:0>(v12730)) & 0x3f))
  t349 = (v12746 ^ v12724)
  t350 = (v12753 * v12713)
  t351 = (v12760 ^ v8936)
  t352 = (v12833 + v12825)
  t353 = (v12859 + v12851)
  t354 = zext<?>(v12896)
  t355 = zext<?>(v12899)
  t356 = (v12900 + v12900)
  t357 = (v12915 + v12894)
  t358 = (v12917 - v12907)
  t359 = (v12935 & v12937)
  t360 = (v12925 & v12937)
  t361 = (v12953 >> 0x22)
  t362 = (v12962 >> 0x21)
  t363 = zext<?>(v12971)
  t364 = zext<?>(v12987)
  t365 = (v12927 & v12937)
  t366 = zext<?>(v13011)
  t367 = zext<?>(v13020)
  t368 = (v13021 << 0x22)
  t369 = (v13029 | v12996)
  t370 = (v13064 - v13036)
  t371 = (v13100 - v13036)
  t372 = (v13173 - v13166)
  t373 = (v13187 + v12894)
  t374 = (v13189 - v13166)
  t375 = (v13166 + v13213)
  t376 = (v13231 + v13223)
  t377 = (v13264 * v8887)
  t378 = (v13295 + v10706)
  t379 = (v13305 * v13297)
  t380 = (v13307 + v13331)
  t381 = (v13496 - v13498)
  t382 = (v13517 + v13498)
  t383 = (v13540 - v13036)
  t384 = (v13640 - v13633)
  t385 = (v13715 + v9388)
  t386 = (v13854 + v12873)
  t387 = zext<?>(v14676)
  t388 = zext<?>(v14753)
  t389 = zext<?>(v14830)
  t390 = zext<?>(v14983)
  t391 = zext<?>(v15212)
  t392 = zext<?>(v15251)
  t393 = zext<?>(v15328)
  t394 = zext<?>(v15443)
  t395 = zext<?>(v15482)
  t396 = (0x20 + v15689)
  t397 = concat(extract<63:8>(v15721), 0x0)
  t398 = (v15676 ^ v15842)
  t399 = (v16259 * v16257)
  t400 = (v16265 >> 0x20)
  t401 = (v16274 >> 0x3c)
  t402 = (v16267 >> (zext<64>(extract<7:0>(v16276)) & 0x3f))
  t403 = (v16283 ^ v16261)
  t404 = (v16292 * v16257)
  t405 = (v16299 ^ v16253)
  t406 = (v16324 * v16303)
  t407 = -(v16326)
  t408 = (v16342 * v16303)
  t409 = (v16348 ^ v16253)
  t410 = (v16350 ^ v16344)
  t411 = (v16364 * v16303)
  t412 = (v16370 - v16366)
  t413 = extract<63:56>(v2048)
  t414 = extract<55:48>(v2048)
  t415 = extract<47:40>(v2048)
  t416 = extract<39:32>(v2048)
  t417 = extract<31:24>(v2048)
  t418 = extract<23:16>(v2048)
  t419 = extract<15:8>(v2048)
  t420 = extract<63:56>(v2050)
  t421 = extract<55:48>(v2050)
  t422 = extract<47:40>(v2050)
  t423 = extract<39:32>(v2050)
  t424 = extract<31:24>(v2050)
  t425 = extract<23:16>(v2050)
  t426 = extract<15:8>(v2050)
  t427 = extract<63:56>(v2054)
  t428 = extract<55:48>(v2054)
  t429 = extract<47:40>(v2054)
  t430 = extract<39:32>(v2054)
  t431 = extract<31:24>(v2054)
  t432 = extract<23:16>(v2054)
  t433 = extract<15:8>(v2054)
  t434 = extract<63:56>(v2058)
  t435 = extract<55:48>(v2058)
  t436 = extract<47:40>(v2058)
  t437 = extract<39:32>(v2058)
  t438 = extract<31:24>(v2058)
  t439 = extract<23:16>(v2058)
  t440 = extract<15:8>(v2058)
  t441 = extract<63:56>(v2056)
  t442 = extract<55:48>(v2056)
  t443 = extract<47:40>(v2056)
  t444 = extract<39:32>(v2056)
  t445 = extract<31:24>(v2056)
  t446 = extract<23:16>(v2056)
  t447 = extract<15:8>(v2056)
  t448 = extract<63:56>(v2051)
  t449 = extract<55:48>(v2051)
  t450 = extract<47:40>(v2051)
  t451 = extract<39:32>(v2051)
  t452 = extract<31:24>(v2051)
  t453 = extract<23:16>(v2051)
  t454 = extract<15:8>(v2051)
  t455 = extract<63:56>(v2053)
  t456 = extract<55:48>(v2053)
  t457 = extract<47:40>(v2053)
  t458 = extract<39:32>(v2053)
  t459 = extract<31:24>(v2053)
  t460 = extract<23:16>(v2053)
  t461 = extract<15:8>(v2053)
  t462 = extract<63:56>(v2055)
  t463 = extract<55:48>(v2055)
  t464 = extract<47:40>(v2055)
  t465 = extract<39:32>(v2055)
  t466 = extract<31:24>(v2055)
  t467 = extract<23:16>(v2055)
  t468 = extract<15:8>(v2055)
  t469 = extract<63:56>(v2057)
  t470 = extract<55:48>(v2057)
  t471 = extract<47:40>(v2057)
  t472 = extract<39:32>(v2057)
  t473 = extract<31:24>(v2057)
  t474 = extract<23:16>(v2057)
  t475 = extract<15:8>(v2057)
  t476 = extract<63:56>(v2403)
  t477 = extract<55:48>(v2403)
  t478 = extract<47:40>(v2403)
  t479 = extract<39:32>(v2403)
  t480 = extract<31:24>(v2403)
  t481 = extract<23:16>(v2403)
  t482 = extract<15:8>(v2403)
  t483 = extract<63:56>(v2059)
  t484 = extract<55:48>(v2059)
  t485 = extract<47:40>(v2059)
  t486 = extract<39:32>(v2059)
  t487 = extract<31:24>(v2059)
  t488 = extract<23:16>(v2059)
  t489 = extract<15:8>(v2059)
  t490 = extract<63:56>(v2049)
  t491 = extract<55:48>(v2049)
  t492 = extract<47:40>(v2049)
  t493 = extract<39:32>(v2049)
  t494 = extract<31:24>(v2049)
  t495 = extract<23:16>(v2049)
  t496 = extract<15:8>(v2049)
  t497 = extract<63:56>(v2805)
  t498 = extract<55:48>(v2805)
  t499 = extract<47:40>(v2805)
  t500 = extract<39:32>(v2805)
  t501 = extract<31:24>(v2805)
  t502 = extract<23:16>(v2805)
  t503 = extract<15:8>(v2805)
  t504 = extract<63:56>(v2818)
  t505 = extract<55:48>(v2818)
  t506 = extract<47:40>(v2818)
  t507 = extract<39:32>(v2818)
  t508 = extract<31:24>(v2818)
  t509 = extract<23:16>(v2818)
  t510 = extract<15:8>(v2818)
  t511 = extract<63:56>(v2946)
  t512 = extract<55:48>(v2946)
  t513 = extract<47:40>(v2946)
  t514 = extract<39:32>(v2946)
  t515 = extract<31:24>(v2946)
  t516 = extract<23:16>(v2946)
  t517 = extract<15:8>(v2946)
  t518 = extract<63:56>(v2959)
  t519 = extract<55:48>(v2959)
  t520 = extract<47:40>(v2959)
  t521 = extract<39:32>(v2959)
  t522 = extract<31:24>(v2959)
  t523 = extract<23:16>(v2959)
  t524 = extract<15:8>(v2959)
  t525 = extract<63:56>(v2987)
  t526 = extract<55:48>(v2987)
  t527 = extract<47:40>(v2987)
  t528 = extract<39:32>(v2987)
  t529 = extract<31:24>(v2987)
  t530 = extract<23:16>(v2987)
  t531 = extract<15:8>(v2987)
  t532 = extract<63:56>(v3013)
  t533 = extract<55:48>(v3013)
  t534 = extract<47:40>(v3013)
  t535 = extract<39:32>(v3013)
  t536 = extract<31:24>(v3013)
  t537 = extract<23:16>(v3013)
  t538 = extract<15:8>(v3013)
  t539 = extract<63:56>(v3026)
  t540 = extract<55:48>(v3026)
  t541 = extract<47:40>(v3026)
  t542 = extract<39:32>(v3026)
  t543 = extract<31:24>(v3026)
  t544 = extract<23:16>(v3026)
  t545 = extract<15:8>(v3026)
  t546 = extract<63:56>(v3039)
  t547 = extract<55:48>(v3039)
  t548 = extract<47:40>(v3039)
  t549 = extract<39:32>(v3039)
  t550 = extract<31:24>(v3039)
  t551 = extract<23:16>(v3039)
  t552 = extract<15:8>(v3039)
  t553 = extract<63:56>(v3052)
  t554 = extract<55:48>(v3052)
  t555 = extract<47:40>(v3052)
  t556 = extract<39:32>(v3052)
  t557 = extract<31:24>(v3052)
  t558 = extract<23:16>(v3052)
  t559 = extract<15:8>(v3052)
  t560 = extract<63:56>(v3065)
  t561 = extract<55:48>(v3065)
  t562 = extract<47:40>(v3065)
  t563 = extract<39:32>(v3065)
  t564 = extract<31:24>(v3065)
  t565 = extract<23:16>(v3065)
  t566 = extract<15:8>(v3065)
  t567 = extract<63:56>(v3714)
  t568 = extract<55:48>(v3714)
  t569 = extract<47:40>(v3714)
  t570 = extract<39:32>(v3714)
  t571 = extract<31:24>(v3714)
  t572 = extract<23:16>(v3714)
  t573 = extract<15:8>(v3714)
  t574 = (extract<31:0>(v5626) & 0x1)
  t575 = extract<63:56>(v5629)
  t576 = extract<55:48>(v5629)
  t577 = extract<47:40>(v5629)
  t578 = extract<39:32>(v5629)
  t579 = extract<31:24>(v5628)
  t580 = extract<23:16>(v5628)
  t581 = extract<15:8>(v5628)
  t582 = extract<63:56>(v6120)
  t583 = extract<55:48>(v6120)
  t584 = extract<47:40>(v6120)
  t585 = extract<39:32>(v6120)
  t586 = extract<31:24>(v6120)
  t587 = extract<23:16>(v6120)
  t588 = extract<15:8>(v6120)
  t589 = extract<63:56>(v6243)
  t590 = extract<55:48>(v6243)
  t591 = extract<47:40>(v6243)
  t592 = extract<39:32>(v6243)
  t593 = extract<31:24>(v6243)
  t594 = extract<23:16>(v6243)
  t595 = extract<15:8>(v6243)
  t596 = extract<63:56>(v6302)
  t597 = extract<55:48>(v6302)
  t598 = extract<47:40>(v6302)
  t599 = extract<39:32>(v6302)
  t600 = extract<31:24>(v6302)
  t601 = extract<23:16>(v6302)
  t602 = extract<15:8>(v6302)
  t603 = extract<63:56>(v6326)
  t604 = extract<55:48>(v6326)
  t605 = extract<47:40>(v6326)
  t606 = extract<39:32>(v6326)
  t607 = extract<31:24>(v6326)
  t608 = extract<23:16>(v6326)
  t609 = extract<15:8>(v6326)
  t610 = extract<63:56>(v6421)
  t611 = extract<55:48>(v6421)
  t612 = extract<47:40>(v6421)
  t613 = extract<39:32>(v6421)
  t614 = extract<31:24>(v6421)
  t615 = extract<23:16>(v6421)
  t616 = extract<15:8>(v6421)
  t617 = extract<63:56>(v6545)
  t618 = extract<55:48>(v6545)
  t619 = extract<47:40>(v6545)
  t620 = extract<39:32>(v6545)
  t621 = extract<31:24>(v6545)
  t622 = extract<23:16>(v6545)
  t623 = extract<15:8>(v6545)
  t624 = extract<63:56>(v6783)
  t625 = extract<55:48>(v6783)
  t626 = extract<47:40>(v6783)
  t627 = extract<39:32>(v6783)
  t628 = extract<31:24>(v6783)
  t629 = extract<23:16>(v6783)
  t630 = extract<15:8>(v6783)
  t631 = extract<63:56>(v7141)
  t632 = extract<55:48>(v7141)
  t633 = extract<47:40>(v7141)
  t634 = extract<39:32>(v7141)
  t635 = extract<31:24>(v7141)
  t636 = extract<23:16>(v7141)
  t637 = extract<15:8>(v7141)
  t638 = extract<63:56>(v7154)
  t639 = extract<55:48>(v7154)
  t640 = extract<47:40>(v7154)
  t641 = extract<39:32>(v7154)
  t642 = extract<31:24>(v7154)
  t643 = extract<23:16>(v7154)
  t644 = extract<15:8>(v7154)
  t645 = extract<63:56>(v7167)
  t646 = extract<55:48>(v7167)
  t647 = extract<47:40>(v7167)
  t648 = extract<39:32>(v7167)
  t649 = extract<31:24>(v7167)
  t650 = extract<23:16>(v7167)
  t651 = extract<15:8>(v7167)
  t652 = extract<63:56>(v6724)
  t653 = extract<55:48>(v6724)
  t654 = extract<47:40>(v6724)
  t655 = extract<39:32>(v6724)
  t656 = extract<31:24>(v6724)
  t657 = extract<23:16>(v6724)
  t658 = extract<15:8>(v6724)
  t659 = extract<63:56>(v7191)
  t660 = extract<55:48>(v7191)
  t661 = extract<47:40>(v7191)
  t662 = extract<39:32>(v7191)
  t663 = extract<31:24>(v7191)
  t664 = extract<23:16>(v7191)
  t665 = extract<15:8>(v7191)
  t666 = extract<63:56>(v6991)
  t667 = extract<55:48>(v6991)
  t668 = extract<47:40>(v6991)
  t669 = extract<39:32>(v6991)
  t670 = extract<31:24>(v6991)
  t671 = extract<23:16>(v6991)
  t672 = extract<15:8>(v6991)
  t673 = extract<63:56>(v7298)
  t674 = extract<55:48>(v7298)
  t675 = extract<47:40>(v7298)
  t676 = extract<39:32>(v7298)
  t677 = extract<31:24>(v7298)
  t678 = extract<23:16>(v7298)
  t679 = extract<15:8>(v7298)
  t680 = extract<63:56>(v7335)
  t681 = extract<55:48>(v7335)
  t682 = extract<47:40>(v7335)
  t683 = extract<39:32>(v7335)
  t684 = extract<31:24>(v7335)
  t685 = extract<23:16>(v7335)
  t686 = extract<15:8>(v7335)
  t687 = extract<63:56>(v7464)
  t688 = extract<55:48>(v7464)
  t689 = extract<47:40>(v7464)
  t690 = extract<39:32>(v7464)
  t691 = extract<31:24>(v7464)
  t692 = extract<23:16>(v7464)
  t693 = extract<15:8>(v7464)
  t694 = extract<63:56>(v7508)
  t695 = extract<55:48>(v7508)
  t696 = extract<47:40>(v7508)
  t697 = extract<39:32>(v7508)
  t698 = extract<31:24>(v7508)
  t699 = extract<23:16>(v7508)
  t700 = extract<15:8>(v7508)
  t701 = extract<31:0>(v7483)
  t702 = extract<63:56>(v7602)
  t703 = extract<55:48>(v7602)
  t704 = extract<47:40>(v7602)
  t705 = extract<39:32>(v7602)
  t706 = extract<31:24>(v7602)
  t707 = extract<23:16>(v7602)
  t708 = extract<15:8>(v7602)
  t709 = extract<63:56>(v7935)
  t710 = extract<55:48>(v7935)
  t711 = extract<47:40>(v7935)
  t712 = extract<39:32>(v7935)
  t713 = extract<31:24>(v7935)
  t714 = extract<23:16>(v7935)
  t715 = extract<15:8>(v7935)
  t716 = extract<63:56>(v7962)
  t717 = extract<55:48>(v7962)
  t718 = extract<47:40>(v7962)
  t719 = extract<39:32>(v7962)
  t720 = extract<31:24>(v7962)
  t721 = extract<23:16>(v7962)
  t722 = extract<15:8>(v7962)
  t723 = extract<63:56>(v8118)
  t724 = extract<55:48>(v8118)
  t725 = extract<47:40>(v8118)
  t726 = extract<39:32>(v8118)
  t727 = extract<31:24>(v8118)
  t728 = extract<23:16>(v8118)
  t729 = extract<15:8>(v8118)
  t730 = extract<63:56>(v8936)
  t731 = extract<55:48>(v8936)
  t732 = extract<47:40>(v8936)
  t733 = extract<39:32>(v8936)
  t734 = extract<31:24>(v8936)
  t735 = extract<23:16>(v8936)
  t736 = extract<15:8>(v8936)
  t737 = extract<63:56>(v8887)
  t738 = extract<55:48>(v8887)
  t739 = extract<47:40>(v8887)
  t740 = extract<39:32>(v8887)
  t741 = extract<31:24>(v8887)
  t742 = extract<23:16>(v8887)
  t743 = extract<15:8>(v8887)
  t744 = extract<63:56>(v9373)
  t745 = extract<55:48>(v9373)
  t746 = extract<47:40>(v9373)
  t747 = extract<39:32>(v9373)
  t748 = extract<31:24>(v9373)
  t749 = extract<23:16>(v9373)
  t750 = extract<15:8>(v9373)
  t751 = extract<63:56>(v9388)
  t752 = extract<55:48>(v9388)
  t753 = extract<47:40>(v9388)
  t754 = extract<39:32>(v9388)
  t755 = extract<31:24>(v9388)
  t756 = extract<23:16>(v9388)
  t757 = extract<15:8>(v9388)
  t758 = extract<63:56>(v9401)
  t759 = extract<55:48>(v9401)
  t760 = extract<47:40>(v9401)
  t761 = extract<39:32>(v9401)
  t762 = extract<31:24>(v9401)
  t763 = extract<23:16>(v9401)
  t764 = extract<15:8>(v9401)
  t765 = extract<63:56>(v9427)
  t766 = extract<55:48>(v9427)
  t767 = extract<47:40>(v9427)
  t768 = extract<39:32>(v9427)
  t769 = extract<31:24>(v9427)
  t770 = extract<23:16>(v9427)
  t771 = extract<15:8>(v9427)
  t772 = extract<63:56>(v9442)
  t773 = extract<55:48>(v9442)
  t774 = extract<47:40>(v9442)
  t775 = extract<39:32>(v9442)
  t776 = extract<31:24>(v9442)
  t777 = extract<23:16>(v9442)
  t778 = extract<15:8>(v9442)
  t779 = extract<63:56>(v9478)
  t780 = extract<55:48>(v9478)
  t781 = extract<47:40>(v9478)
  t782 = extract<39:32>(v9478)
  t783 = extract<31:24>(v9478)
  t784 = extract<23:16>(v9478)
  t785 = extract<15:8>(v9478)
  t786 = extract<63:56>(v9497)
  t787 = extract<55:48>(v9497)
  t788 = extract<47:40>(v9497)
  t789 = extract<39:32>(v9497)
  t790 = extract<31:24>(v9497)
  t791 = extract<23:16>(v9497)
  t792 = extract<15:8>(v9497)
  t793 = extract<63:56>(v9597)
  t794 = extract<55:48>(v9597)
  t795 = extract<47:40>(v9597)
  t796 = extract<39:32>(v9597)
  t797 = extract<31:24>(v9597)
  t798 = extract<23:16>(v9597)
  t799 = extract<15:8>(v9597)
  t800 = (v9625 - v9616)
  t801 = (extract<31:0>(v9632) + zext<?>(v9641))
  t802 = extract<63:56>(v9929)
  t803 = extract<55:48>(v9929)
  t804 = extract<47:40>(v9929)
  t805 = extract<39:32>(v9929)
  t806 = extract<31:24>(v9929)
  t807 = extract<23:16>(v9929)
  t808 = extract<15:8>(v9929)
  t809 = extract<63:56>(v10162)
  t810 = extract<55:48>(v10162)
  t811 = extract<47:40>(v10162)
  t812 = extract<39:32>(v10162)
  t813 = extract<31:24>(v10162)
  t814 = extract<23:16>(v10162)
  t815 = extract<15:8>(v10162)
  t816 = extract<63:56>(v10215)
  t817 = extract<55:48>(v10215)
  t818 = extract<47:40>(v10215)
  t819 = extract<39:32>(v10215)
  t820 = extract<31:24>(v10215)
  t821 = extract<23:16>(v10215)
  t822 = extract<15:8>(v10215)
  t823 = extract<63:56>(v10233)
  t824 = extract<55:48>(v10233)
  t825 = extract<47:40>(v10233)
  t826 = extract<39:32>(v10233)
  t827 = extract<31:24>(v10233)
  t828 = extract<23:16>(v10233)
  t829 = extract<15:8>(v10233)
  t830 = extract<31:0>(v10198)
  t831 = (v10260 & 0x7ffff)
  t832 = (v10263 + v10263)
  t833 = (extract<31:0>(v10198) & 0xfff80000)
  t834 = extract<63:56>(v10290)
  t835 = extract<55:48>(v10290)
  t836 = extract<47:40>(v10290)
  t837 = extract<39:32>(v10290)
  t838 = extract<31:24>(v10290)
  t839 = extract<23:16>(v10290)
  t840 = extract<15:8>(v10290)
  t841 = (extract<31:0>(v10310) + 0x1f6af4a2)
  t842 = extract<63:56>(v10325)
  t843 = extract<55:48>(v10325)
  t844 = extract<47:40>(v10325)
  t845 = extract<39:32>(v10325)
  t846 = extract<31:24>(v10324)
  t847 = extract<23:16>(v10324)
  t848 = extract<15:8>(v10324)
  t849 = (v10324 + 0x1)
  t850 = (v9929 - v10472)
  t851 = (v10438 - 0x914000)
  t852 = extract<31:0>((v10526 + v10482))
  t853 = (v10534 - 0x1)
  t854 = extract<31:0>((v10518 + (v10538 * 0x2)))
  t855 = (v10546 + 0x1994220)
  t856 = (0x1994221 & v10551)
  t857 = (v10570 - v10568)
  t858 = ((v10525 + extract<31:0>(v10482)) + zext<?>(v10574))
  t859 = (v10580 - 0x1)
  t860 = (v10570 - v10253)
  t861 = extract<31:0>((v10272 + (v10281 * 0x2)))
  t862 = (v10589 - (v10560 + zext<?>(v10600)))
  t863 = (v10615 + 0x1994220)
  t864 = (v10612 >> 0x1)
  t865 = (v10668 - v10648)
  t866 = ((v10658 + 0x1cf13f0) + zext<?>(v10677))
  t867 = (0x5bfba52b & v10551)
  t868 = (v10324 + 0xadfdd295)
  t869 = (v11051 + 0x1)
  t870 = (v11068 - 0x914000)
  t871 = (v10997 - v10215)
  t872 = ((v11085 + extract<31:0>(v10482)) + zext<?>(v11096))
  t873 = (v11102 - 0x1)
  t874 = (v10997 - v11120)
  t875 = (v11111 - (v11041 + zext<?>(v11129)))
  t876 = (v11135 + 0x1cca110)
  t877 = (v11417 - v11424)
  t878 = (extract<31:0>(v11441) & extract<31:0>(v11366))
  t879 = extract<63:56>(v10706)
  t880 = extract<55:48>(v10706)
  t881 = extract<47:40>(v10706)
  t882 = extract<39:32>(v10706)
  t883 = extract<31:24>(v10706)
  t884 = extract<23:16>(v10706)
  t885 = extract<15:8>(v10706)
  t886 = extract<63:56>(v11489)
  t887 = extract<55:48>(v11489)
  t888 = extract<47:40>(v11489)
  t889 = extract<39:32>(v11489)
  t890 = extract<31:24>(v11489)
  t891 = extract<23:16>(v11489)
  t892 = extract<15:8>(v11489)
  t893 = extract<63:56>(v12873)
  t894 = extract<55:48>(v12873)
  t895 = extract<47:40>(v12873)
  t896 = extract<39:32>(v12873)
  t897 = extract<31:24>(v12873)
  t898 = extract<23:16>(v12873)
  t899 = extract<15:8>(v12873)
  t900 = extract<31:0>(v12894)
  t901 = (v12896 & 0xefeaa17c)
  t902 = (extract<31:0>(v12964) & 0x368a8b91)
  t903 = (v12946 - v12939)
  t904 = (extract<31:0>(v12955) + zext<?>(v12981))
  t905 = (v12946 - v12996)
  t906 = (v12987 - (v12971 + zext<?>(v13005)))
  t907 = (v13011 + 0x3b4545c8)
  t908 = extract<63:56>(v12881)
  t909 = extract<55:48>(v12881)
  t910 = extract<47:40>(v12881)
  t911 = extract<39:32>(v12881)
  t912 = extract<31:24>(v12881)
  t913 = extract<23:16>(v12881)
  t914 = extract<15:8>(v12881)
  t915 = extract<63:56>(v13132)
  t916 = extract<55:48>(v13132)
  t917 = extract<47:40>(v13132)
  t918 = extract<39:32>(v13132)
  t919 = extract<31:24>(v13132)
  t920 = extract<23:16>(v13132)
  t921 = extract<15:8>(v13132)
  t922 = extract<63:56>(v13245)
  t923 = extract<55:48>(v13245)
  t924 = extract<47:40>(v13245)
  t925 = extract<39:32>(v13245)
  t926 = extract<31:24>(v13245)
  t927 = extract<23:16>(v13245)
  t928 = extract<15:8>(v13245)
  t929 = extract<63:56>(v13276)
  t930 = extract<55:48>(v13276)
  t931 = extract<47:40>(v13276)
  t932 = extract<39:32>(v13276)
  t933 = extract<31:24>(v13276)
  t934 = extract<23:16>(v13276)
  t935 = extract<15:8>(v13276)
  t936 = extract<63:56>(v13452)
  t937 = extract<55:48>(v13452)
  t938 = extract<47:40>(v13452)
  t939 = extract<39:32>(v13452)
  t940 = extract<31:24>(v13452)
  t941 = extract<23:16>(v13452)
  t942 = extract<15:8>(v13452)
  t943 = extract<63:56>(v13521)
  t944 = extract<55:48>(v13521)
  t945 = extract<47:40>(v13521)
  t946 = extract<39:32>(v13521)
  t947 = extract<31:24>(v13521)
  t948 = extract<23:16>(v13521)
  t949 = extract<15:8>(v13521)
  t950 = extract<63:56>(v13554)
  t951 = extract<55:48>(v13554)
  t952 = extract<47:40>(v13554)
  t953 = extract<39:32>(v13554)
  t954 = extract<31:24>(v13554)
  t955 = extract<23:16>(v13554)
  t956 = extract<15:8>(v13554)
  t957 = extract<63:56>(v13725)
  t958 = extract<55:48>(v13725)
  t959 = extract<47:40>(v13725)
  t960 = extract<39:32>(v13725)
  t961 = extract<31:24>(v13725)
  t962 = extract<23:16>(v13725)
  t963 = extract<15:8>(v13725)
  t964 = extract<63:56>(v13896)
  t965 = extract<55:48>(v13896)
  t966 = extract<47:40>(v13896)
  t967 = extract<39:32>(v13896)
  t968 = extract<31:24>(v13896)
  t969 = extract<23:16>(v13896)
  t970 = extract<15:8>(v13896)
  t971 = extract<63:56>(v13902)
  t972 = extract<55:48>(v13902)
  t973 = extract<47:40>(v13902)
  t974 = extract<39:32>(v13902)
  t975 = extract<31:24>(v13902)
  t976 = extract<23:16>(v13902)
  t977 = extract<15:8>(v13902)
  t978 = extract<63:56>(v13908)
  t979 = extract<55:48>(v13908)
  t980 = extract<47:40>(v13908)
  t981 = extract<39:32>(v13908)
  t982 = extract<31:24>(v13908)
  t983 = extract<23:16>(v13908)
  t984 = extract<15:8>(v13908)
  t985 = extract<63:56>(v13916)
  t986 = extract<55:48>(v13916)
  t987 = extract<47:40>(v13916)
  t988 = extract<39:32>(v13916)
  t989 = extract<31:24>(v13916)
  t990 = extract<23:16>(v13916)
  t991 = extract<15:8>(v13916)
  t992 = extract<63:56>(v13946)
  t993 = extract<55:48>(v13946)
  t994 = extract<47:40>(v13946)
  t995 = extract<39:32>(v13946)
  t996 = extract<31:24>(v13946)
  t997 = extract<23:16>(v13946)
  t998 = extract<15:8>(v13946)
  t999 = extract<63:56>(v13926)
  t1000 = extract<55:48>(v13926)
  t1001 = extract<47:40>(v13926)
  t1002 = extract<39:32>(v13926)
  t1003 = extract<31:24>(v13926)
  t1004 = extract<23:16>(v13926)
  t1005 = extract<15:8>(v13926)
  t1006 = extract<63:56>(v13930)
  t1007 = extract<55:48>(v13930)
  t1008 = extract<47:40>(v13930)
  t1009 = extract<39:32>(v13930)
  t1010 = extract<31:24>(v13930)
  t1011 = extract<23:16>(v13930)
  t1012 = extract<15:8>(v13930)
  t1013 = extract<63:56>(v13932)
  t1014 = extract<55:48>(v13932)
  t1015 = extract<47:40>(v13932)
  t1016 = extract<39:32>(v13932)
  t1017 = extract<31:24>(v13932)
  t1018 = extract<23:16>(v13932)
  t1019 = extract<15:8>(v13932)
  t1020 = extract<63:56>(v13938)
  t1021 = extract<55:48>(v13938)
  t1022 = extract<47:40>(v13938)
  t1023 = extract<39:32>(v13938)
  t1024 = extract<31:24>(v13938)
  t1025 = extract<23:16>(v13938)
  t1026 = extract<15:8>(v13938)
  t1027 = extract<63:56>(v14318)
  t1028 = extract<55:48>(v14318)
  t1029 = extract<47:40>(v14318)
  t1030 = extract<39:32>(v14318)
  t1031 = extract<31:24>(v14318)
  t1032 = extract<23:16>(v14318)
  t1033 = extract<15:8>(v14318)
  t1034 = extract<63:56>(v13948)
  t1035 = extract<55:48>(v13948)
  t1036 = extract<47:40>(v13948)
  t1037 = extract<39:32>(v13948)
  t1038 = extract<31:24>(v13948)
  t1039 = extract<23:16>(v13948)
  t1040 = extract<15:8>(v13948)
  t1041 = concat(v14009, v14010, v14011, v14012, v14013, v14014, v14015, v14016, v13990, v13991, v13992, v13993, v13994, v13995, v13996, v13997)
  t1042 = concat(v14039, v14040, v14041, v14042, v14043, v14044, v14045, v14046, v14020, v14021, v14022, v14023, v14024, v14025, v14026, v14027)
  t1043 = concat(v14080, v14081, v14082, v14083, v14084, v14085, v14086, v14087, v14069, v14070, v14071, v14072, v14073, v14074, v14075, v14076)
  t1044 = concat(v14186, v14187, v14188, v14189, v14190, v14191, v14192, v14193, v14148, v14149, v14150, v14151, v14152, v14153, v14154, v14155)
  t1045 = concat(v14376, v14377, v14378, v14379, v14380, v14381, v14382, v14383, v14365, v14366, v14367, v14368, v14369, v14370, v14371, v14372)
  t1046 = concat(v14398, v14399, v14400, v14401, v14402, v14403, v14404, v14405, v14387, v14388, v14389, v14390, v14391, v14392, v14393, v14394)
  t1047 = concat(v14439, v14440, v14441, v14442, v14443, v14444, v14445, v14446, v14420, v14421, v14422, v14423, v14424, v14425, v14426, v14427)
  t1048 = concat(v14499, v14500, v14501, v14502, v14503, v14504, v14505, v14506, v14480, v14481, v14482, v14483, v14484, v14485, v14486, v14487)
  t1049 = concat(v14529, v14530, v14531, v14532, v14533, v14534, v14535, v14536, v14510, v14511, v14512, v14513, v14514, v14515, v14516, v14517)
  t1050 = extract<63:56>(v15676)
  t1051 = extract<55:48>(v15676)
  t1052 = extract<47:40>(v15676)
  t1053 = extract<39:32>(v15676)
  t1054 = extract<31:24>(v15676)
  t1055 = extract<23:16>(v15676)
  t1056 = extract<15:8>(v15676)
  t1057 = extract<63:56>(v15691)
  t1058 = extract<55:48>(v15691)
  t1059 = extract<47:40>(v15691)
  t1060 = extract<39:32>(v15691)
  t1061 = extract<31:24>(v15691)
  t1062 = extract<23:16>(v15691)
  t1063 = extract<15:8>(v15691)
  t1064 = extract<63:56>(v15704)
  t1065 = extract<55:48>(v15704)
  t1066 = extract<47:40>(v15704)
  t1067 = extract<39:32>(v15704)
  t1068 = extract<31:24>(v15704)
  t1069 = extract<23:16>(v15704)
  t1070 = extract<15:8>(v15704)
  t1071 = extract<63:56>(v15721)
  t1072 = extract<55:48>(v15721)
  t1073 = extract<47:40>(v15721)
  t1074 = extract<39:32>(v15721)
  t1075 = extract<31:24>(v15721)
  t1076 = extract<23:16>(v15721)
  t1077 = extract<15:8>(v15721)
  t1078 = extract<63:56>(v15736)
  t1079 = extract<55:48>(v15736)
  t1080 = extract<47:40>(v15736)
  t1081 = extract<39:32>(v15736)
  t1082 = extract<31:24>(v15736)
  t1083 = extract<23:16>(v15736)
  t1084 = extract<15:8>(v15736)
  t1085 = extract<63:56>(v15734)
  t1086 = extract<55:48>(v15734)
  t1087 = extract<47:40>(v15734)
  t1088 = extract<39:32>(v15734)
  t1089 = extract<31:24>(v15734)
  t1090 = extract<23:16>(v15734)
  t1091 = extract<15:8>(v15734)
  t1092 = extract<63:56>(v15917)
  t1093 = extract<55:48>(v15917)
  t1094 = extract<47:40>(v15917)
  t1095 = extract<39:32>(v15917)
  t1096 = extract<31:24>(v15917)
  t1097 = extract<23:16>(v15917)
  t1098 = extract<15:8>(v15917)
  t1099 = extract<63:56>(v15889)
  t1100 = extract<55:48>(v15889)
  t1101 = extract<47:40>(v15889)
  t1102 = extract<39:32>(v15889)
  t1103 = extract<31:24>(v15889)
  t1104 = extract<23:16>(v15889)
  t1105 = extract<15:8>(v15889)
  t1106 = extract<63:56>(v15893)
  t1107 = extract<55:48>(v15893)
  t1108 = extract<47:40>(v15893)
  t1109 = extract<39:32>(v15893)
  t1110 = extract<31:24>(v15893)
  t1111 = extract<23:16>(v15893)
  t1112 = extract<15:8>(v15893)
  t1113 = extract<63:56>(v16171)
  t1114 = extract<55:48>(v16171)
  t1115 = extract<47:40>(v16171)
  t1116 = extract<39:32>(v16171)
  t1117 = extract<31:24>(v16171)
  t1118 = extract<23:16>(v16171)
  t1119 = extract<15:8>(v16171)
  t1120 = extract<63:56>(v16169)
  t1121 = extract<55:48>(v16169)
  t1122 = extract<47:40>(v16169)
  t1123 = extract<39:32>(v16169)
  t1124 = extract<31:24>(v16169)
  t1125 = extract<23:16>(v16169)
  t1126 = extract<15:8>(v16169)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14182a4d2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141fafc72: mov rbp, rsp
    rbp = v2770;

    // 0x141fafc7c: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141fafc87: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141fafc90: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141fafc99: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x141fafcce: mov rax, rcx
    rax = v2831;

    // 0x141fafcd4: mov rbx, rdx
    rbx = v2875;

    // 0x141fafcd7: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141fafce6: mov rsi, r15
    rsi = v2881;

    // 0x141fafce9: sub rsi, rdx
    rsi = t1;

    // 0x141fafcec: mov rcx, rsi
    rcx = v2885;

    // 0x141fafcef: sub rcx, rdi
    rcx = t2;

    // 0x141fafcfc: add r8, rcx
    r8 = t3;

    // 0x141fafd08: imul r8, rbx
    r8 = v2905;

    // 0x141fafd0c: add rdi, rdx
    rdi = t4;

    // 0x141fafd0f: add rdi, r8
    rdi = t5;

    // 0x141fafd12: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141fafd1b: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141fafd2a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x141fafd36: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x141fafd3e: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141fafd4d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141fafd59: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141fafd65: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141fafd74: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141fafd83: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x141fafd92: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141fafdc3: mov r8, r15
    r8 = v2881;

    // 0x141fafdc9: mov rdi, r8
    rdi = v3104;

    // 0x141fafde0: imul r10, rbx
    r10 = v3124;

    // 0x141fafe07: mov r11, r10
    r11 = v3182;

    // 0x141fafe0a: imul r11, rbx
    r11 = v3190;

    // 0x141fafe46: mov rbx, rdx
    rbx = v2879;

    // 0x141fafe49: sub rbx, r14
    rbx = t6;

    // 0x141fafe53: add rbx, r8
    rbx = t7;

    // 0x141fafe56: sub rbx, rdi
    rbx = t8;

    // 0x141fafe59: sub rbx, r11
    rbx = t9;

    // 0x141fafe66: add r8, rbx
    r8 = t10;

    // 0x141fafe69: imul r8, rcx
    r8 = v3301;

    // 0x141fafeb4: sub r10, r8
    r10 = t11;

    // 0x141fafeb7: add rdi, r8
    rdi = t12;

    // 0x141fafebe: add rdi, r10
    rdi = v3409;

    // 0x141fafee3: sub rsi, rdi
    rsi = t13;

    // 0x141fafef0: add r8, rsi
    r8 = t14;

    // 0x141fafef3: mov rsi, r8
    rsi = v3463;

    // 0x141fafef6: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2877;

    // 0x141fafefa: imul rsi, rbx
    rsi = v3471;

    // 0x141faff0e: sub r9, rsi
    r9 = t15;

    // 0x141faff1b: add r10, r9
    r10 = t16;

    // 0x141faff1e: sub r8, rsi
    r8 = t17;

    // 0x141faff21: add rdi, rdx
    rdi = t18;

    // 0x141faff24: add rdi, rsi
    rdi = t19;

    // 0x141faff2b: imul r10, rcx
    r10 = v3506;

    // 0x141faff2f: sub r8, r10
    r8 = t20;

    // 0x141faff32: add rdi, r10
    rdi = t21;

    // 0x141faff39: add rdi, r8
    rdi = v3561;

    // 0x141faff6b: mov r14, qword ptr [rbp - 0x20]
    r14 = v2972;

    // 0x141faffa6: add rdi, rdx
    rdi = t22;

    // 0x141faffa9: add rdi, rsi
    rdi = t23;

    // 0x141faffb4: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3013;

    // 0x141faffd6: mov rdi, rax
    rdi = v2873;

    // 0x141faffe9: imul r11, rbx
    r11 = v3757;

    // 0x141fb0003: imul rdx, rcx
    rdx = v3795;

    // 0x141fb0031: add r11, rsi
    r11 = v3850;

    // 0x141fb0062: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3000;

    // 0x141fb0066: mov rcx, rdi
    rcx = v3917;

    // 0x141fb0077: mov rax, rcx
    rax = v3921;

    // 0x141fb007d: mov rsi, rax
    rsi = v3932;

    // 0x141fb009f: mov r8, rdx
    r8 = v3963;

    // 0x141fb00a2: imul r13, rbx
    r13 = v3909;

    // 0x141fb00a6: add rax, rsi
    rax = v3937;

    // 0x141fb00d2: mov r15, rax
    r15 = v3973;

    // 0x141fb00d9: mov r9, rax
    r9 = v3973;

    // 0x141fb0120: mov rdx, rax
    rdx = v3973;

    // 0x141fb019b: mov rax, rdi
    rax = v4350;

    // 0x141fb01bb: mov r14, qword ptr [rbp - 0x30]
    r14 = v3360;

    // 0x141fb01c3: add rax, rcx
    rax = v4406;

    // 0x141fb01d0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3364;

    // 0x141fb01d4: mov r8, rdx
    r8 = v4430;

    // 0x141fb01d7: xor r8, rsi
    r8 = v4428;

    // 0x141fb01de: mov rcx, r8
    rcx = v4441;

    // 0x141fb01e5: mov rdi, r8
    rdi = v4441;

    // 0x141fb01f9: mov r10, rdx
    r10 = v4430;

    // 0x141fb01fc: mov rbx, rdx
    rbx = v4430;

    // 0x141fb01ff: xor r10, r9
    r10 = v4470;

    // 0x141fb0206: mov rcx, r10
    rcx = v4483;

    // 0x141fb020d: mov rdx, r10
    rdx = v4483;

    // 0x141fb023f: mov r8, rbx
    r8 = v4474;

    // 0x141fb0242: xor r8, rdi
    r8 = v4551;

    // 0x141fb0249: mov rcx, r8
    rcx = v4562;

    // 0x141fb0250: mov r9, r8
    r9 = v4562;

    // 0x141fb027b: mov r9, rbx
    r9 = v4474;

    // 0x141fb027e: xor r9, rdi
    r9 = v4618;

    // 0x141fb0285: mov rcx, r9
    rcx = v4629;

    // 0x141fb028c: mov r10, r9
    r10 = v4629;

    // 0x141fb02c0: mov r9, rbx
    r9 = v4474;

    // 0x141fb02c3: xor r9, r8
    r9 = v4701;

    // 0x141fb02ca: mov rcx, r9
    rcx = v4712;

    // 0x141fb02d1: mov r10, r9
    r10 = v4712;

    // 0x141fb0315: mov r10, qword ptr [rbp - 0x48]
    r10 = v3000;

    // 0x141fb0319: mov rdi, r10
    rdi = v4804;

    // 0x141fb031c: xor rdi, rsi
    rdi = v4802;

    // 0x141fb0323: mov rcx, rdi
    rcx = v4815;

    // 0x141fb032a: mov rdx, rdi
    rdx = v4815;

    // 0x141fb0341: mov r9, r10
    r9 = v4804;

    // 0x141fb0344: mov r11, r10
    r11 = v4804;

    // 0x141fb0347: xor r9, r8
    r9 = v4851;

    // 0x141fb034e: mov rcx, r9
    rcx = v4864;

    // 0x141fb0355: mov rdi, r9
    rdi = v4864;

    // 0x141fb0377: mov r8, r10
    r8 = v4804;

    // 0x141fb037a: xor r8, rsi
    r8 = v4915;

    // 0x141fb0381: mov rcx, r8
    rcx = v4926;

    // 0x141fb0388: mov r9, r8
    r9 = v4926;

    // 0x141fb039f: mov r10, rcx
    r10 = v4957;

    // 0x141fb03c0: mov r8, rcx
    r8 = v4997;

    // 0x141fb03ca: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3745;

    // 0x141fb03d8: mov r15, rcx
    r15 = v5017;

    // 0x141fb03db: mov r9, qword ptr [rbp - 0x10]
    r9 = v2877;

    // 0x141fb03f0: sub rsi, rax
    rsi = v5056;

    // 0x141fb03fa: imul rsi, rdi
    rsi = v5066;

    // 0x141fb03fe: mov rcx, r10
    rcx = v4964;

    // 0x141fb0411: mov r8, r11
    r8 = v4855;

    // 0x141fb0414: xor r8, rdi
    r8 = v5089;

    // 0x141fb041b: mov rcx, r8
    rcx = v5100;

    // 0x141fb0422: mov r10, r8
    r10 = v5100;

    // 0x141fb0429: shr r10, cl
    r10 = v5115;

    // 0x141fb0433: mov r8, r9
    r8 = v5036;

    // 0x141fb0455: mov rbx, rcx
    rbx = v5183;

    // 0x141fb0466: mov r10, r11
    r10 = v4855;

    // 0x141fb0469: xor r10, r8
    r10 = v5189;

    // 0x141fb0470: mov rcx, r10
    rcx = v5200;

    // 0x141fb0477: mov r9, r10
    r9 = v5200;

    // 0x141fb049b: add rsi, rax
    rsi = v5074;

    // 0x141fb049e: mov rax, r9
    rax = v5258;

    // 0x141fb04b5: add rdx, rsi
    rdx = v5276;

    // 0x141fb04c2: mov r9, qword ptr [rbp - 0x28]
    r9 = v2946;

    // 0x141fb04c6: mov rdi, r9
    rdi = v5318;

    // 0x141fb04c9: xor rdi, rax
    rdi = t24;

    // 0x141fb04cc: imul rdi, rax
    rdi = t25;

    // 0x141fb04d0: mov rcx, rdi
    rcx = v5329;

    // 0x141fb04d3: shr rcx, 0x3c
    rcx = t26;

    // 0x141fb04d7: mov rsi, rdi
    rsi = v5329;

    // 0x141fb04da: shr rsi, 0x20
    rsi = t27;

    // 0x141fb04de: shr rsi, cl
    rsi = t28;

    // 0x141fb04e1: xor rsi, rdi
    rsi = t29;

    // 0x141fb04ee: mov r10, r9
    r10 = v5318;

    // 0x141fb04f1: xor r10, r8
    r10 = t30;

    // 0x141fb04f4: imul r10, r8
    r10 = t31;

    // 0x141fb04f8: mov rcx, r10
    rcx = v5376;

    // 0x141fb04fb: shr rcx, 0x3c
    rcx = t32;

    // 0x141fb04ff: mov rdi, r10
    rdi = v5376;

    // 0x141fb0502: shr rdi, 0x20
    rdi = t33;

    // 0x141fb0506: shr rdi, cl
    rdi = t34;

    // 0x141fb0509: imul rsi, rax
    rsi = t35;

    // 0x141fb050d: xor rdi, r10
    rdi = t36;

    // 0x141fb0510: imul rdi, r8
    rdi = t37;

    // 0x141fb0514: xor rdi, rsi
    rdi = t38;

    // 0x141fb0521: mov r8, r9
    r8 = v5318;

    // 0x141fb0524: xor r8, rax
    r8 = t39;

    // 0x141fb0527: imul r8, rax
    r8 = t40;

    // 0x141fb052b: mov rcx, r8
    rcx = v5438;

    // 0x141fb052e: shr rcx, 0x3c
    rcx = t41;

    // 0x141fb0532: mov r10, r8
    r10 = v5438;

    // 0x141fb0535: shr r10, 0x20
    r10 = t42;

    // 0x141fb0539: shr r10, cl
    r10 = t43;

    // 0x141fb0546: xor rcx, rdi
    rcx = t44;

    // 0x141fb0549: xor r10, r8
    r10 = t45;

    // 0x141fb054c: imul r10, rax
    r10 = t46;

    // 0x141fb0550: xor r10, rsi
    r10 = t47;

    // 0x141fb055d: xor rdi, r10
    rdi = t48;

    // 0x141fb0560: or rdi, rcx
    rdi = t49;

    // 0x141fb056d: mov r8, r9
    r8 = v5318;

    // 0x141fb0570: mov r11, r9
    r11 = v5318;

    // 0x141fb0573: xor r8, rax
    r8 = t50;

    // 0x141fb0576: imul r8, rax
    r8 = t51;

    // 0x141fb057a: mov rcx, r8
    rcx = v5523;

    // 0x141fb057d: shr rcx, 0x3c
    rcx = t52;

    // 0x141fb0581: mov r10, r8
    r10 = v5523;

    // 0x141fb0584: shr r10, 0x20
    r10 = t53;

    // 0x141fb0588: shr r10, cl
    r10 = t54;

    // 0x141fb058b: xor r10, r8
    r10 = t55;

    // 0x141fb058e: imul r10, rax
    r10 = t56;

    // 0x141fb0592: xor r10, rsi
    r10 = t57;

    // 0x141fb059f: xor rcx, r10
    rcx = t58;

    // 0x141fb05a2: mov r8, qword ptr [rbp - 0x18]
    r8 = v3243;

    // 0x141fb05c1: imul rax, r9
    rax = v5592;

    // 0x141fb05c5: or rcx, rdi
    rcx = t59;

    // 0x141fb05cd: sete cl
    rcx = t60;

    // 0x141fb05d0: and ecx, r8d
    rcx = t61;

    // 0x141fb05d3: mov r13, rcx
    r13 = v5629;

    // 0x141fb05e4: mov r10, r11
    r10 = v5514;

    // 0x141fb05e7: xor r10, rdi
    r10 = t62;

    // 0x141fb05ea: imul r10, rdi
    r10 = t63;

    // 0x141fb05ee: mov rcx, r10
    rcx = v5660;

    // 0x141fb05f1: shr rcx, 0x3c
    rcx = t64;

    // 0x141fb05f5: mov r8, r10
    r8 = v5660;

    // 0x141fb05f8: shr r8, 0x20
    r8 = t65;

    // 0x141fb05fc: shr r8, cl
    r8 = t66;

    // 0x141fb05ff: xor r8, r10
    r8 = t67;

    // 0x141fb0602: imul r8, rdi
    r8 = t68;

    // 0x141fb0606: xor r8, rsi
    r8 = t69;

    // 0x141fb0609: sub r8, rdx
    r8 = t70;

    // 0x141fb060c: sub r8, rax
    r8 = t71;

    // 0x141fb0619: mov r12, qword ptr [rbp - 0x90]
    r12 = v2959;

    // 0x141fb0620: mov r11, r12
    r11 = v5725;

    // 0x141fb0623: xor r11, r10
    r11 = t72;

    // 0x141fb0626: imul r11, r10
    r11 = t73;

    // 0x141fb062a: mov rcx, r11
    rcx = v5736;

    // 0x141fb062d: shr rcx, 0x3c
    rcx = t74;

    // 0x141fb0631: mov rsi, r11
    rsi = v5736;

    // 0x141fb0634: shr rsi, 0x20
    rsi = t75;

    // 0x141fb0638: shr rsi, cl
    rsi = t76;

    // 0x141fb0645: add rdi, r8
    rdi = t77;

    // 0x141fb0648: xor rsi, r11
    rsi = t78;

    // 0x141fb064b: imul rsi, r10
    rsi = t79;

    // 0x141fb0659: mov r10, r12
    r10 = v5725;

    // 0x141fb065c: xor r10, r8
    r10 = t80;

    // 0x141fb065f: imul r10, r8
    r10 = t81;

    // 0x141fb0663: mov rcx, r10
    rcx = v5797;

    // 0x141fb0666: shr rcx, 0x3c
    rcx = t82;

    // 0x141fb066a: mov r11, r10
    r11 = v5797;

    // 0x141fb066d: shr r11, 0x20
    r11 = t83;

    // 0x141fb0671: shr r11, cl
    r11 = t84;

    // 0x141fb0674: xor r11, r10
    r11 = t85;

    // 0x141fb0677: imul r11, r8
    r11 = t86;

    // 0x141fb067b: xor rsi, r11
    rsi = t87;

    // 0x141fb0688: mov r10, r12
    r10 = v5725;

    // 0x141fb068b: xor r10, r8
    r10 = t88;

    // 0x141fb068e: imul r10, r8
    r10 = t89;

    // 0x141fb0692: mov rcx, r10
    rcx = v5855;

    // 0x141fb0695: shr rcx, 0x3c
    rcx = t90;

    // 0x141fb0699: mov rbx, r10
    rbx = v5855;

    // 0x141fb069c: shr rbx, 0x20
    rbx = t91;

    // 0x141fb06a0: shr rbx, cl
    rbx = t92;

    // 0x141fb06ad: xor rcx, rsi
    rcx = t93;

    // 0x141fb06b0: xor rbx, r10
    rbx = t94;

    // 0x141fb06b3: imul rbx, r8
    rbx = t95;

    // 0x141fb06b7: xor rbx, r11
    rbx = t96;

    // 0x141fb06c4: xor rsi, rbx
    rsi = t97;

    // 0x141fb06c7: or rsi, rcx
    rsi = t98;

    // 0x141fb06d4: mov r10, r12
    r10 = v5725;

    // 0x141fb06d7: xor r10, r8
    r10 = t99;

    // 0x141fb06da: imul r10, r8
    r10 = t100;

    // 0x141fb06de: mov rcx, r10
    rcx = v5938;

    // 0x141fb06e1: shr rcx, 0x3c
    rcx = t101;

    // 0x141fb06e5: mov rbx, r10
    rbx = v5938;

    // 0x141fb06e8: shr rbx, 0x20
    rbx = t102;

    // 0x141fb06ec: shr rbx, cl
    rbx = t103;

    // 0x141fb06ef: xor rbx, r10
    rbx = t104;

    // 0x141fb06f2: imul rbx, r8
    rbx = t105;

    // 0x141fb06f6: xor rbx, r11
    rbx = t106;

    // 0x141fb0703: xor rcx, rbx
    rcx = t107;

    // 0x141fb0706: imul rdi, r13
    rdi = t108;

    // 0x141fb070a: mov r8, r14
    r8 = v4414;

    // 0x141fb0710: mov r10, r15
    r10 = v5034;

    // 0x141fb0716: lea r13, [rax + rdi]
    r13 = t109;

    // 0x141fb071a: add r13, rdx
    r13 = t110;

    // 0x141fb0727: sub r15, r13
    r15 = t111;

    // 0x141fb0739: or rcx, rsi
    rcx = t112;

    // 0x141fb073c: sete r9b
    r9 = t113;

    // 0x141fb074a: xor r12, rbx
    r12 = t114;

    // 0x141fb074d: imul r12, rbx
    r12 = t115;

    // 0x141fb0751: mov rcx, r12
    rcx = v6073;

    // 0x141fb0754: shr rcx, 0x3c
    rcx = t116;

    // 0x141fb0758: mov rsi, r12
    rsi = v6073;

    // 0x141fb075b: shr rsi, 0x20
    rsi = t117;

    // 0x141fb075f: shr rsi, cl
    rsi = t118;

    // 0x141fb0765: xor rsi, r12
    rsi = t119;

    // 0x141fb0768: imul rsi, rbx
    rsi = t120;

    // 0x141fb076c: xor rsi, r11
    rsi = t121;

    // 0x141fb0776: mov rcx, rsi
    rcx = v6120;

    // 0x141fb0779: sub rcx, rdx
    rcx = t122;

    // 0x141fb077c: sub rcx, rax
    rcx = t123;

    // 0x141fb077f: sub rcx, rdi
    rcx = t124;

    // 0x141fb0782: sub rcx, r15
    rcx = v6156;

    // 0x141fb078f: add rax, rcx
    rax = t125;

    // 0x141fb0792: add r13, qword ptr [rbp - 0xa8]
    r13 = t126;

    // 0x141fb0799: add r13, r15
    r13 = v6182;

    // 0x141fb07a6: add rcx, r13
    rcx = t127;

    // 0x141fb07a9: mov rsi, rcx
    rsi = v6200;

    // 0x141fb07b6: mov rcx, r10
    rcx = v6002;

    // 0x141fb07bf: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3364;

    // 0x141fb07c6: mov rdi, r9
    rdi = v6102;

    // 0x141fb07cd: add rsi, rax
    rsi = v6208;

    // 0x141fb07d4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2913;

    // 0x141fb07d8: sub rsi, rdx
    rsi = v6262;

    // 0x141fb07db: mov r9, qword ptr [rbp - 0x20]
    r9 = v5038;

    // 0x141fb07df: imul rsi, r9
    rsi = v6264;

    // 0x141fb07e3: add rsi, rdx
    rsi = v6274;

    // 0x141fb07e6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v2805;

    // 0x141fb07ea: sub rdx, rsi
    rdx = t128;

    // 0x141fb07ed: mov r12, qword ptr [rbp - 0x80]
    r12 = v5629;

    // 0x141fb07f1: mov rax, r12
    rax = v6296;

    // 0x141fb07f4: mov r14, qword ptr [rbp - 0x10]
    r14 = v5600;

    // 0x141fb07f8: or rax, r14
    rax = t129;

    // 0x141fb07fb: mov rcx, rax
    rcx = v6302;

    // 0x141fb07fe: mov r15, rax
    r15 = v6302;

    // 0x141fb0805: mov r10, qword ptr [rbp - 0x88]
    r10 = v5229;

    // 0x141fb080c: or rcx, r10
    rcx = v6309;

    // 0x141fb0813: mov rax, rdx
    rax = v6288;

    // 0x141fb0816: imul rax, rcx
    rax = t130;

    // 0x141fb081a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3013;

    // 0x141fb081e: sub rcx, rsi
    rcx = t131;

    // 0x141fb0821: add rsi, rax
    rsi = t132;

    // 0x141fb0824: sub rcx, rax
    rcx = t133;

    // 0x141fb0827: sub rdx, rax
    rdx = t134;

    // 0x141fb082a: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6031;

    // 0x141fb0832: add rsi, rcx
    rsi = v6360;

    // 0x141fb0835: sub rdx, rcx
    rdx = v6376;

    // 0x141fb0843: add rdx, rsi
    rdx = v6390;

    // 0x141fb084a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141fb084e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3583;

    // 0x141fb0855: sub rdx, r8
    rdx = v6440;

    // 0x141fb0858: or r10, r9
    r10 = v6272;

    // 0x141fb085b: mov rsi, r10
    rsi = v6452;

    // 0x141fb0862: or rsi, r15
    rsi = t135;

    // 0x141fb0865: mov rax, rsi
    rax = v6472;

    // 0x141fb0868: imul rax, rdx
    rax = t136;

    // 0x141fb086c: mov r13, qword ptr [rbp - 0xe8]
    r13 = v3653;

    // 0x141fb0873: mov rcx, r13
    rcx = v6485;

    // 0x141fb0876: sub rcx, r8
    rcx = v6487;

    // 0x141fb0879: sub rcx, rax
    rcx = t137;

    // 0x141fb087c: sub rdx, rax
    rdx = t138;

    // 0x141fb087f: add rax, r8
    rax = v6481;

    // 0x141fb0886: add rax, rcx
    rax = v6513;

    // 0x141fb0889: sub rdx, rcx
    rdx = v6505;

    // 0x141fb0890: add rdx, rax
    rdx = v6525;

    // 0x141fb0897: mov rax, qword ptr [rbp - 0x28]
    rax = v2946;

    // 0x141fb089b: sub rax, r11
    rax = t139;

    // 0x141fb08a8: lea r15, [rax + rcx]
    r15 = t140;

    // 0x141fb08ac: mov rdx, rax
    rdx = v6566;

    // 0x141fb08af: imul r15, r10
    r15 = v6576;

    // 0x141fb08b3: sub rcx, r15
    rcx = t141;

    // 0x141fb08b6: mov rax, rcx
    rax = v6584;

    // 0x141fb08b9: add rcx, rdx
    rcx = t142;

    // 0x141fb08bc: sub rax, r11
    rax = t143;

    // 0x141fb08bf: add r15, r11
    r15 = t144;

    // 0x141fb08d0: add rdi, rax
    rdi = v6602;

    // 0x141fb08d3: imul rdi, r14
    rdi = v6624;

    // 0x141fb08d7: add rax, r8
    rax = v6602;

    // 0x141fb08da: sub rax, rdi
    rax = t145;

    // 0x141fb08dd: sub rcx, rdi
    rcx = t146;

    // 0x141fb08e0: add r15, rdi
    r15 = t147;

    // 0x141fb08e3: imul rax, r12
    rax = t148;

    // 0x141fb08e7: sub rcx, rax
    rcx = t149;

    // 0x141fb08ea: add r15, rax
    r15 = t150;

    // 0x141fb08f7: add r9, r15
    r9 = t151;

    // 0x141fb08fa: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6237;

    // 0x141fb0901: mov rax, r15
    rax = v6698;

    // 0x141fb0904: or rax, rbx
    rax = v6384;

    // 0x141fb090f: add r9, rcx
    r9 = v6690;

    // 0x141fb0912: mov rax, qword ptr [rbp - 0x90]
    rax = v2959;

    // 0x141fb0919: sub rax, qword ptr [rbp - 0xf0]
    rax = t152;

    // 0x141fb092a: add r14, rax
    r14 = t153;

    // 0x141fb0938: mov rax, qword ptr [rbp - 0x58]
    rax = v3330;

    // 0x141fb093c: or rax, rbx
    rax = v6763;

    // 0x141fb093f: or rax, r15
    rax = v6765;

    // 0x141fb0942: imul rax, r14
    rax = v6744;

    // 0x141fb0946: add rax, r13
    rax = t154;

    // 0x141fb094d: mov r10, r13
    r10 = v6485;

    // 0x141fb0950: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3364;

    // 0x141fb0954: mov r14, rdi
    r14 = v6804;

    // 0x141fb0975: and rcx, r8
    rcx = v6828;

    // 0x141fb0992: or rax, rdi
    rax = v6862;

    // 0x141fb0995: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2987;

    // 0x141fb099c: sub rdx, rax
    rdx = v6907;

    // 0x141fb099f: mov rcx, rdx
    rcx = v6909;

    // 0x141fb09a2: imul rcx, rsi
    rcx = t155;

    // 0x141fb09a6: mov rdi, r10
    rdi = v6802;

    // 0x141fb09a9: sub rdi, rax
    rdi = v6923;

    // 0x141fb09ac: add rax, rcx
    rax = v6919;

    // 0x141fb09af: sub rdi, rcx
    rdi = t156;

    // 0x141fb09b2: sub rdx, rcx
    rdx = t157;

    // 0x141fb09b5: mov r10, qword ptr [rbp - 0x78]
    r10 = v6031;

    // 0x141fb09bd: add rax, rdi
    rax = v6933;

    // 0x141fb09c0: sub rdx, rdi
    rdx = v6949;

    // 0x141fb09c7: add rdx, rax
    rdx = v6963;

    // 0x141fb09ca: mov rdi, rdx
    rdi = v6983;

    // 0x141fb09db: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3000;

    // 0x141fb09f1: mov r14, rsi
    r14 = v7003;

    // 0x141fb09f8: add r14, rcx
    r14 = v6999;

    // 0x141fb0a07: add rax, rsi
    rax = v7023;

    // 0x141fb0a0a: add rax, qword ptr [rbp - 0xe0]
    rax = v4350;

    // 0x141fb0a15: add r13, rsi
    r13 = v7023;

    // 0x141fb0a1c: add r14, rax
    r14 = v7061;

    // 0x141fb0a1f: sub r13, rax
    r13 = v7053;

    // 0x141fb0a26: add r13, r14
    r13 = v7065;

    // 0x141fb0a29: mov rax, qword ptr [rbp - 0xc0]
    rax = v5165;

    // 0x141fb0a3a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3013;

    // 0x141fb0a3e: sub rsi, r14
    rsi = v7104;

    // 0x141fb0a41: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5600;

    // 0x141fb0a45: or rdx, r10
    rdx = v7114;

    // 0x141fb0a55: mov rax, qword ptr [rbp - 0xf8]
    rax = v2673;

    // 0x141fb0a5c: mov r8, qword ptr [rbp - 0x18]
    r8 = v6243;

    // 0x141fb0a63: mov r8, qword ptr [rbp - 0x60]
    r8 = v6421;

    // 0x141fb0a6b: mov r8, qword ptr [rbp - 0x70]
    r8 = v6545;

    // 0x141fb0a77: mov r8, qword ptr [rbp - 0x58]
    r8 = v6783;

    // 0x141fb0a90: mov r13, rax
    r13 = v7139;

    // 0x141fb0a9b: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3213;

    // 0x141fb0aa2: or rdi, rbx
    rdi = v6756;

    // 0x141fb0aa5: mov rcx, r15
    rcx = v6698;

    // 0x141fb0aa8: mov r9, qword ptr [rbp - 0x80]
    r9 = v5629;

    // 0x141fb0aac: or rcx, r9
    rcx = v7255;

    // 0x141fb0aaf: or rdi, r10
    rdi = v6957;

    // 0x141fb0ab2: or rdi, rcx
    rdi = v7257;

    // 0x141fb0ab5: or rcx, rdx
    rcx = t158;

    // 0x141fb0abb: or rcx, rax
    rcx = v7278;

    // 0x141fb0abe: imul rcx, rsi
    rcx = t159;

    // 0x141fb0ac2: add rcx, r14
    rcx = v7294;

    // 0x141fb0ad6: imul rax, rdi
    rax = t160;

    // 0x141fb0ae4: add rcx, rax
    rcx = t161;

    // 0x141fb0ae7: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3026;

    // 0x141fb0aee: imul rcx, rdi
    rcx = t162;

    // 0x141fb0af9: mov r8, qword ptr [rbp - 0x120]
    r8 = v3039;

    // 0x141fb0b00: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3583;

    // 0x141fb0b07: sub r8, rsi
    r8 = v7350;

    // 0x141fb0b0a: or rdx, r9
    rdx = t163;

    // 0x141fb0b0d: mov rax, qword ptr [rbp - 0x30]
    rax = v6452;

    // 0x141fb0b11: or rdx, rax
    rdx = t164;

    // 0x141fb0b14: imul rax, r8
    rax = v7354;

    // 0x141fb0b18: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3431;

    // 0x141fb0b1f: sub rdi, rcx
    rdi = v7333;

    // 0x141fb0b22: mov r11, qword ptr [rbp - 0x20]
    r11 = v5038;

    // 0x141fb0b26: imul rdi, r11
    rdi = v7384;

    // 0x141fb0b2a: add rdi, rcx
    rdi = v7394;

    // 0x141fb0b2d: sub rcx, rsi
    rcx = v7382;

    // 0x141fb0b30: sub rcx, rax
    rcx = t165;

    // 0x141fb0b33: imul rcx, qword ptr [rbp - 0x38]
    rcx = t166;

    // 0x141fb0b38: add rsi, rax
    rsi = v7378;

    // 0x141fb0b3b: sub r8, rax
    r8 = t167;

    // 0x141fb0b3e: add rsi, rcx
    rsi = t168;

    // 0x141fb0b41: sub r8, rcx
    r8 = t169;

    // 0x141fb0b44: mov rax, r8
    rax = v7450;

    // 0x141fb0b4c: add rax, rsi
    rax = v7442;

    // 0x141fb0b56: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3052;

    // 0x141fb0b5d: mov rax, rcx
    rax = v7483;

    // 0x141fb0b60: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3080;

    // 0x141fb0b67: sub rax, rsi
    rax = v7485;

    // 0x141fb0b6a: or rdx, r15
    rdx = v7371;

    // 0x141fb0b6d: imul rdx, rax
    rdx = t170;

    // 0x141fb0b71: add rdx, rsi
    rdx = v7504;

    // 0x141fb0b7b: mov eax, ecx
    rax = t171;

    // 0x141fb0b7d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3065;

    // 0x141fb0b84: sub rcx, rdi
    rcx = t172;

    // 0x141fb0b87: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6326;

    // 0x141fb0b8b: imul rdx, rcx
    rdx = t173;

    // 0x141fb0b8f: sub rax, rdi
    rax = t174;

    // 0x141fb0b92: add rdi, rdx
    rdi = t175;

    // 0x141fb0b95: sub rax, rdx
    rax = t176;

    // 0x141fb0b98: sub rcx, rdx
    rcx = t177;

    // 0x141fb0b9f: add rdi, rax
    rdi = v7554;

    // 0x141fb0ba2: sub rcx, rax
    rcx = v7570;

    // 0x141fb0ba9: add rcx, rdi
    rcx = v7582;

    // 0x141fb0bb3: mov rax, qword ptr [rbp - 0xd8]
    rax = v5258;

    // 0x141fb0bba: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v6120;

    // 0x141fb0bc1: sub rdx, rax
    rdx = t178;

    // 0x141fb0bc4: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2792;

    // 0x141fb0bdb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5600;

    // 0x141fb0bdf: imul rcx, rdi
    rcx = v7645;

    // 0x141fb0be3: sub rdx, rcx
    rdx = t179;

    // 0x141fb0be6: mov r8, rdx
    r8 = v7659;

    // 0x141fb0bf3: add rdx, r8
    rdx = t180;

    // 0x141fb0c0a: add rax, rdx
    rax = v7689;

    // 0x141fb0c32: mov r8, r11
    r8 = v7392;

    // 0x141fb0c35: imul rax, r11
    rax = v7741;

    // 0x141fb0c43: imul r8, rcx
    r8 = v7749;

    // 0x141fb0c5c: sub r8, rcx
    r8 = v7751;

    // 0x141fb0c6c: imul rdx, rdi
    rdx = v7779;

    // 0x141fb0c80: imul rsi, r9
    rsi = t181;

    // 0x141fb0c84: sub r8, rsi
    r8 = t182;

    // 0x141fb0c91: add rdi, r8
    rdi = t183;

    // 0x141fb0c98: sub r8, rdi
    r8 = v7813;

    // 0x141fb0c9b: mov r9, r8
    r9 = v7835;

    // 0x141fb0ca8: add r8, r9
    r8 = t184;

    // 0x141fb0cb6: add rax, rcx
    rax = v7859;

    // 0x141fb0cbc: add rax, rsi
    rax = t185;

    // 0x141fb0cbf: add rax, rdi
    rax = v7883;

    // 0x141fb0cc2: add rax, r8
    rax = v7891;

    // 0x141fb0ccf: add rcx, rax
    rcx = t186;

    // 0x141fb0cd2: add rcx, qword ptr [rbp - 0x18]
    rcx = t187;

    // 0x141fb0cd6: mov r12, r13
    r12 = v7226;

    // 0x141fb0ce0: pop rbp
    rbp = v2057;

    // 0x140594c1f: mov rbp, rsp
    rbp = v7940;

    // 0x140594c29: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x140594c31: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v7722;

    // 0x140594c4d: sub rdx, rsi
    rdx = t188;

    // 0x140594c57: sub rdx, rax
    rdx = t189;

    // 0x140594c64: add rcx, rdx
    rcx = t190;

    // 0x140594c8b: mov r10, rdi
    r10 = v8045;

    // 0x140594ca1: mov r14, rdi
    r14 = v8066;

    // 0x140594ca4: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7085;

    // 0x140594cbf: mov rbx, r10
    rbx = v8047;

    // 0x140594cc9: imul rcx, rdx
    rcx = v8006;

    // 0x140594ccd: add rax, rsi
    rax = t191;

    // 0x140594cd0: add rax, rcx
    rax = t192;

    // 0x140594d06: mov rsi, r8
    rsi = v8070;

    // 0x140594d09: xor rsi, rdx
    rsi = v8176;

    // 0x140594d10: mov rcx, rsi
    rcx = v8187;

    // 0x140594d17: mov rdi, rsi
    rdi = v8187;

    // 0x140594d32: mov rsi, r8
    rsi = v8070;

    // 0x140594d35: xor rsi, rdx
    rsi = v8227;

    // 0x140594d3c: mov rcx, rsi
    rcx = v8238;

    // 0x140594d43: mov r9, rsi
    r9 = v8238;

    // 0x140594d4a: shr r9, cl
    r9 = v8253;

    // 0x140594d6e: mov r9, r8
    r9 = v8070;

    // 0x140594d75: xor r9, rsi
    r9 = v8294;

    // 0x140594d7c: mov rcx, r9
    rcx = v8316;

    // 0x140594d83: mov r10, r9
    r10 = v8316;

    // 0x140594dab: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x140594dbd: mov r9, r11
    r9 = v7964;

    // 0x140594ddb: mov r10, r8
    r10 = v8070;

    // 0x140594dde: xor r10, rsi
    r10 = v8446;

    // 0x140594de5: mov rcx, r10
    rcx = v8457;

    // 0x140594dec: mov r11, r10
    r11 = v8457;

    // 0x140594e32: mov r10, rcx
    r10 = v8547;

    // 0x140594e35: mov rdi, rcx
    rdi = v8547;

    // 0x140594e3f: mov rcx, r10
    rcx = v8562;

    // 0x140594e46: mov rdx, r10
    rdx = v8562;

    // 0x140594e4d: shr rdx, cl
    rdx = v8577;

    // 0x140594e5d: mov r11, rdi
    r11 = v8553;

    // 0x140594e60: mov r8, rdi
    r8 = v8553;

    // 0x140594e6a: mov rcx, r11
    rcx = v8611;

    // 0x140594e71: mov rdi, r11
    rdi = v8611;

    // 0x140594e93: mov r10, r8
    r10 = v8602;

    // 0x140594ea4: mov rcx, r10
    rcx = v8684;

    // 0x140594eab: mov r11, r10
    r11 = v8684;

    // 0x140594eed: mov r10, r8
    r10 = v8602;

    // 0x140594ef7: mov rcx, r10
    rcx = v8778;

    // 0x140594efe: mov r11, r10
    r11 = v8778;

    // 0x140594f26: mov rax, rbx
    rax = v8091;

    // 0x140594f3c: mov r15, qword ptr [r12 + 0x50]
    r15 = v6724;

    // 0x140594f4b: mov r10, r15
    r10 = v8887;

    // 0x140594f4e: xor r10, rsi
    r10 = t193;

    // 0x140594f51: imul r10, rsi
    r10 = t194;

    // 0x140594f55: mov rcx, r10
    rcx = v8900;

    // 0x140594f58: shr rcx, 0x3c
    rcx = t195;

    // 0x140594f5c: mov r8, r10
    r8 = v8900;

    // 0x140594f5f: shr r8, 0x20
    r8 = t196;

    // 0x140594f63: shr r8, cl
    r8 = t197;

    // 0x140594f66: xor r8, r10
    r8 = t198;

    // 0x140594f69: imul r8, rsi
    r8 = t199;

    // 0x140594f77: mov r10, r15
    r10 = v8887;

    // 0x140594f7a: xor r10, rsi
    r10 = t200;

    // 0x140594f7d: imul r10, rsi
    r10 = t201;

    // 0x140594f81: mov rcx, r10
    rcx = v8951;

    // 0x140594f84: shr rcx, 0x3c
    rcx = t202;

    // 0x140594f88: mov r11, r10
    r11 = v8951;

    // 0x140594f8b: shr r11, 0x20
    r11 = t203;

    // 0x140594f8f: shr r11, cl
    r11 = t204;

    // 0x140594f92: xor r11, r10
    r11 = t205;

    // 0x140594f95: imul r11, rsi
    r11 = t206;

    // 0x140594f99: xor r11, r8
    r11 = t207;

    // 0x140594fa6: xor rsi, r11
    rsi = t208;

    // 0x140594fb3: mov rbx, r15
    rbx = v8887;

    // 0x140594fb6: xor rbx, r11
    rbx = t209;

    // 0x140594fb9: imul rbx, r11
    rbx = t210;

    // 0x140594fbd: mov rcx, rbx
    rcx = v9018;

    // 0x140594fc0: shr rcx, 0x3c
    rcx = t211;

    // 0x140594fc4: mov r10, rbx
    r10 = v9018;

    // 0x140594fc7: shr r10, 0x20
    r10 = t212;

    // 0x140594fcb: shr r10, cl
    r10 = t213;

    // 0x140594fce: xor r10, rbx
    r10 = t214;

    // 0x140594fd1: imul r10, r11
    r10 = t215;

    // 0x140594fd5: xor r10, r8
    r10 = t216;

    // 0x140594fe9: mov rbx, r15
    rbx = v8887;

    // 0x140594ff0: xor rbx, r11
    rbx = t217;

    // 0x140594ff3: imul rbx, r11
    rbx = t218;

    // 0x140594ff7: mov rcx, rbx
    rcx = v9098;

    // 0x140594ffa: shr rcx, 0x3c
    rcx = t219;

    // 0x140594ffe: mov r14, rbx
    r14 = v9098;

    // 0x140595001: shr r14, 0x20
    r14 = t220;

    // 0x140595005: shr r14, cl
    r14 = t221;

    // 0x140595012: xor rcx, r10
    rcx = t222;

    // 0x140595015: or rcx, rsi
    rcx = t223;

    // 0x140595018: xor r14, rbx
    r14 = t224;

    // 0x14059501b: imul r14, r11
    r14 = t225;

    // 0x14059501f: xor r14, r8
    r14 = t226;

    // 0x14059502c: xor rsi, r14
    rsi = t227;

    // 0x140595042: or rsi, rcx
    rsi = t228;

    // 0x14059504a: sete cl
    rcx = t229;

    // 0x140595057: mov r9, qword ptr [rbp - 0x68]
    r9 = v8529;

    // 0x14059505b: or r9, qword ptr [rbp - 0x38]
    r9 = v8419;

    // 0x140595070: or r9, rdx
    r9 = v9257;

    // 0x140595081: or rdx, rcx
    rdx = v9219;

    // 0x14059508b: mov rsi, rdx
    rsi = v9301;

    // 0x14059508e: or rsi, rdi
    rsi = v9170;

    // 0x140595091: or rsi, r9
    rsi = v9270;

    // 0x1405950b3: add rdx, rcx
    rdx = v9352;

    // 0x1405950bd: imul rdx, qword ptr [r12 + 0x100]
    rdx = t230;

    // 0x1405950cd: mov rcx, qword ptr [r12]
    rcx = v7141;

    // 0x1405950d8: mov rcx, qword ptr [r12 + 8]
    rcx = v7154;

    // 0x1405950e4: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1405950f3: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7464;

    // 0x140595102: mov rsi, qword ptr [r12 + 0x158]
    rsi = v7508;

    // 0x14059510a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v7602;

    // 0x140595119: mov rcx, qword ptr [r12 + 0x198]
    rcx = v7701;

    // 0x140595128: mov rdx, qword ptr [r12 + 0x30]
    rdx = v7167;

    // 0x140595137: mov rax, qword ptr [rbp - 0x10]
    rax = v8118;

    // 0x140595149: sub rax, qword ptr [rbp - 0xb8]
    rax = t231;

    // 0x140595157: add rdx, rax
    rdx = t232;

    // 0x14059516b: mov rcx, r10
    rcx = v9474;

    // 0x14059517b: mov rax, r10
    rax = v9474;

    // 0x140595190: or r8, rdx
    r8 = v9529;

    // 0x14059519a: mov rdx, r13
    rdx = v9577;

    // 0x1405951a0: mov r9, r8
    r9 = v9570;

    // 0x1405951a3: imul rdx, qword ptr [rbp - 0x30]
    rdx = v9581;

    // 0x1405951b2: imul r12, r15
    r12 = t233;

    // 0x1405951c7: mov r11, r12
    r11 = v9597;

    // 0x1405951ca: and r11, r8
    r11 = t234;

    // 0x1405951cd: lea rbx, [r12 + 0x540]
    rbx = t235;

    // 0x1405951d5: and rbx, r8
    rbx = t236;

    // 0x1405951d8: shr r12, 0x22
    r12 = t237;

    // 0x1405951df: adc r12d, 0
    r12 = t238;

    // 0x1405951e3: shl r12, 0x22
    r12 = t239;

    // 0x1405951e7: or r12, rbx
    r12 = t240;

    // 0x140595208: sub r10, r12
    r10 = t241;

    // 0x14059520b: add r10, rax
    r10 = v9710;

    // 0x140595212: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8068;

    // 0x140595224: mov rbx, qword ptr [rbp - 0x20]
    rbx = v8385;

    // 0x140595231: sub r13, r12
    r13 = t242;

    // 0x140595234: sub r13, r10
    r13 = v9762;

    // 0x140595237: mov rdx, qword ptr [rbp - 0x48]
    rdx = v8091;

    // 0x140595247: sub rax, r9
    rax = v9754;

    // 0x140595258: mov r8, qword ptr [rbp - 0x58]
    r8 = v8406;

    // 0x14059525f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8139;

    // 0x140595263: add rdx, r9
    rdx = v9822;

    // 0x140595269: sub rcx, rax
    rcx = v9832;

    // 0x140595279: add r9, rbx
    r9 = v9736;

    // 0x14059527c: add r9, rax
    r9 = v9858;

    // 0x140595284: add r9, rdx
    r9 = v9866;

    // 0x14059529f: mov rax, rsi
    rax = v9440;

    // 0x1405952a2: mov rbx, r14
    rbx = v9678;

    // 0x1405952a5: and rax, r14
    rax = t243;

    // 0x1405952ac: mov rax, r11
    rax = v9726;

    // 0x1405952bd: add r11, rcx
    r11 = v9956;

    // 0x1405952c0: mov rdx, r11
    rdx = v9958;

    // 0x1405952ce: mov rcx, r11
    rcx = v9958;

    // 0x1405952fa: mov rcx, r15
    rcx = v10048;

    // 0x14059531b: add r11, rsi
    r11 = t244;

    // 0x140595328: mov r8, rdi
    r8 = v10092;

    // 0x140595335: mov rdx, r11
    rdx = v10102;

    // 0x140595338: sub rdx, r8
    rdx = t245;

    // 0x140595345: add r9, rdx
    r9 = t246;

    // 0x140595352: add r8, rdx
    r8 = t247;

    // 0x14059535c: and rcx, r8
    rcx = t248;

    // 0x14059535f: add rcx, rcx
    rcx = t249;

    // 0x140595362: mov r13, r9
    r13 = v10152;

    // 0x140595365: sub r9, rcx
    r9 = t250;

    // 0x140595368: mov rcx, rdi
    rcx = v10092;

    // 0x14059536e: and r8, rbx
    r8 = t251;

    // 0x140595375: and r13, rbx
    r13 = t252;

    // 0x14059537f: mov r13, r9
    r13 = v10198;

    // 0x140595382: and r13, rbx
    r13 = t253;

    // 0x140595385: mov ebx, r9d
    rbx = t254;

    // 0x140595388: and ebx, 0x7ffff
    rbx = t255;

    // 0x14059538e: add ebx, ebx
    rbx = t256;

    // 0x140595390: and r9d, 0xfff80000
    r9 = t257;

    // 0x140595397: mov rdx, r13
    rdx = v10253;

    // 0x14059539a: shr rdx, 0x19
    rdx = t258;

    // 0x1405953a5: mov r8, rsi
    r8 = v9440;

    // 0x1405953a8: shr r8, 0x27
    r8 = t259;

    // 0x1405953af: add r8d, r15d
    r8 = t260;

    // 0x1405953d5: mov rcx, rdi
    rcx = v10374;

    // 0x1405953fd: lea eax, [rdx + r8]
    rax = t260;

    // 0x140595401: add eax, esi
    rax = t261;

    // 0x140595415: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10215;

    // 0x14059541d: seta r15b
    r15 = t262;

    // 0x14059543c: shr rdx, 0x26
    rdx = t263;

    // 0x140595440: sub eax, r8d
    rax = t264;

    // 0x140595443: lea edi, [rax + r15]
    rdi = t265;

    // 0x140595447: sub edi, r14d
    rdi = t266;

    // 0x14059544a: lea edi, [rdx + rdi*2]
    rdi = t267;

    // 0x140595452: add edi, ecx
    rdi = t268;

    // 0x140595454: and esi, edi
    rsi = t269;

    // 0x140595460: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10233;

    // 0x14059546a: adc eax, r15d
    rax = t270;

    // 0x14059546d: sub eax, r14d
    rax = t271;

    // 0x140595473: lea r10, [r10 + r12]
    r10 = v9663;

    // 0x140595477: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9780;

    // 0x14059547f: lea r8d, [rbx + r9*2]
    r8 = t272;

    // 0x140595483: sbb eax, esi
    rax = t273;

    // 0x140595485: add eax, ecx
    rax = t274;

    // 0x140595487: shl rax, 0xe
    rax = t275;

    // 0x14059548b: add rax, qword ptr [rbp - 0xc8]
    rax = t276;

    // 0x14059549c: add rax, rcx
    rax = t277;

    // 0x14059549f: shr r8d, 1
    r8 = t278;

    // 0x1405954ac: and rax, r12
    rax = t279;

    // 0x1405954b2: adc r8d, 0x1cf13f0
    r8 = t280;

    // 0x1405954b9: shl r8, 0x27
    r8 = t281;

    // 0x1405954bd: or r8, rax
    r8 = t282;

    // 0x1405954c0: mov rbx, r8
    rbx = v10699;

    // 0x1405954c7: mov rcx, r10
    rcx = v10610;

    // 0x1405954ce: mov r8, r10
    r8 = v10610;

    // 0x1405954de: add rdx, r10
    rdx = v10737;

    // 0x1405954e1: mov rax, rdx
    rax = v10739;

    // 0x140595506: mov r9, rdx
    r9 = v10739;

    // 0x140595546: mov r8, rax
    r8 = v10896;

    // 0x140595550: add r11, rcx
    r11 = t283;

    // 0x140595553: add r11, r8
    r11 = t284;

    // 0x140595556: sub r11, qword ptr [rbp - 0x10]
    r11 = t285;

    // 0x140595564: add r11, rdx
    r11 = t286;

    // 0x14059556a: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v10162;

    // 0x140595571: and rdx, r8
    rdx = t287;

    // 0x140595574: add rdx, rdx
    rdx = t288;

    // 0x140595577: mov rsi, rdx
    rsi = v10970;

    // 0x14059557a: mov rdx, r11
    rdx = v10946;

    // 0x14059557d: sub r11, rsi
    r11 = t289;

    // 0x140595583: and rdx, r12
    rdx = t290;

    // 0x140595586: mov r9, rax
    r9 = v10896;

    // 0x1405955a0: and eax, edi
    rax = t291;

    // 0x1405955a2: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v10325;

    // 0x1405955a9: add esi, r9d
    rsi = t292;

    // 0x1405955ac: add esi, dword ptr [rbp - 0xd8]
    rsi = t292;

    // 0x1405955b2: add esi, dword ptr [rbp - 0x70]
    rsi = t293;

    // 0x1405955b5: add esi, r10d
    rsi = t293;

    // 0x1405955b8: sub esi, dword ptr [rbp - 0x6c]
    rsi = t294;

    // 0x1405955bf: adc esi, r15d
    rsi = t295;

    // 0x1405955c2: sub esi, r14d
    rsi = t296;

    // 0x1405955c5: and r11, r12
    r11 = t297;

    // 0x1405955cb: sbb esi, eax
    rsi = t298;

    // 0x1405955cd: add esi, 0x1cca110
    rsi = t299;

    // 0x1405955d3: shl rsi, 0x27
    rsi = t300;

    // 0x1405955d7: or rsi, r11
    rsi = t301;

    // 0x1405955e4: mov rdi, rsi
    rdi = v11160;

    // 0x1405955e7: xor rdi, rdx
    rdi = t302;

    // 0x1405955ea: imul rdi, rdx
    rdi = t303;

    // 0x1405955ee: mov rcx, rdi
    rcx = v11178;

    // 0x1405955f1: shr rcx, 0x3c
    rcx = t304;

    // 0x1405955f5: mov rax, rdi
    rax = v11178;

    // 0x1405955f8: shr rax, 0x20
    rax = t305;

    // 0x1405955fc: shr rax, cl
    rax = t306;

    // 0x1405955ff: xor rax, rdi
    rax = t307;

    // 0x140595602: imul rax, rdx
    rax = t308;

    // 0x140595610: mov rdi, rsi
    rdi = v11160;

    // 0x140595613: xor rdi, rdx
    rdi = t309;

    // 0x140595616: imul rdi, rdx
    rdi = t310;

    // 0x14059561a: mov rcx, rdi
    rcx = v11229;

    // 0x14059561d: shr rcx, 0x3c
    rcx = t311;

    // 0x140595621: mov r8, rdi
    r8 = v11229;

    // 0x140595624: shr r8, 0x20
    r8 = t312;

    // 0x140595628: shr r8, cl
    r8 = t313;

    // 0x14059562b: xor r8, rdi
    r8 = t314;

    // 0x14059562e: imul r8, rdx
    r8 = t315;

    // 0x140595632: xor r8, rax
    r8 = t316;

    // 0x14059563f: xor rdi, r8
    rdi = t317;

    // 0x14059564c: mov r8, rsi
    r8 = v11160;

    // 0x14059564f: xor r8, rdx
    r8 = t318;

    // 0x140595652: imul r8, rdx
    r8 = t319;

    // 0x140595656: mov rcx, r8
    rcx = v11296;

    // 0x140595659: shr rcx, 0x3c
    rcx = t320;

    // 0x14059565d: mov r9, r8
    r9 = v11296;

    // 0x140595660: shr r9, 0x20
    r9 = t321;

    // 0x140595664: shr r9, cl
    r9 = t322;

    // 0x140595667: xor r9, r8
    r9 = t323;

    // 0x14059566a: imul r9, rdx
    r9 = t324;

    // 0x14059566e: xor r9, rax
    r9 = t325;

    // 0x14059567b: xor rcx, r9
    rcx = t326;

    // 0x140595680: or rcx, rdi
    rcx = t327;

    // 0x140595683: sete dl
    rdx = t328;

    // 0x140595690: xor rsi, rdi
    rsi = t329;

    // 0x140595693: imul rsi, rdi
    rsi = t330;

    // 0x140595697: mov rcx, rsi
    rcx = v11377;

    // 0x14059569a: shr rcx, 0x3c
    rcx = t331;

    // 0x14059569e: mov r8, rsi
    r8 = v11377;

    // 0x1405956a1: shr r8, 0x20
    r8 = t332;

    // 0x1405956a5: shr r8, cl
    r8 = t333;

    // 0x1405956a8: xor r8, rsi
    r8 = t334;

    // 0x1405956ab: imul r8, rdi
    r8 = t335;

    // 0x1405956af: xor r8, rax
    r8 = t336;

    // 0x1405956c1: sete cl
    rcx = t337;

    // 0x1405956c4: and ecx, edx
    rcx = t338;

    // 0x1405956d8: sub rax, rbx
    rax = t339;

    // 0x1405956e5: add rdx, rax
    rdx = t340;

    // 0x1405956e8: imul rdx, rcx
    rdx = t341;

    // 0x1405956fe: lea rsi, [rcx + rbx]
    rsi = t342;

    // 0x140595702: add rsi, rdx
    rsi = t343;

    // 0x14059570f: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8070;

    // 0x140595713: mov r13, rbx
    r13 = v11530;

    // 0x140595719: mov r9, rbx
    r9 = v11530;

    // 0x14059572a: mov rdi, r14
    rdi = v11557;

    // 0x140595738: mov rax, r8
    rax = v11570;

    // 0x140595746: add rax, r15
    rax = v11583;

    // 0x140595749: mov r12, rax
    r12 = v11587;

    // 0x14059574c: add rax, rdi
    rax = v11563;

    // 0x14059575c: mov r11, rax
    r11 = v11597;

    // 0x1405957c3: mov rax, r11
    rax = v11616;

    // 0x14059587c: sub rcx, rsi
    rcx = v12081;

    // 0x140595884: add rsi, qword ptr [rbp - 0x30]
    rsi = v9906;

    // 0x140595895: add rdx, rcx
    rdx = v12111;

    // 0x1405958a2: mov rax, qword ptr [rbp - 0x48]
    rax = v9878;

    // 0x1405958b4: mov rax, qword ptr [rbp - 0x18]
    rax = v10610;

    // 0x1405958b8: mov r9, rax
    r9 = v12144;

    // 0x1405958bb: xor r9, rdi
    r9 = v12142;

    // 0x1405958c2: mov rcx, r9
    rcx = v12155;

    // 0x1405958c9: mov r8, r9
    r8 = v12155;

    // 0x1405958dd: mov r10, rax
    r10 = v12144;

    // 0x1405958e0: xor r10, rsi
    r10 = v12184;

    // 0x1405958e7: mov rcx, r10
    rcx = v12195;

    // 0x1405958ee: mov rdx, r10
    rdx = v12195;

    // 0x140595920: mov r8, rax
    r8 = v12144;

    // 0x140595923: xor r8, rsi
    r8 = v12263;

    // 0x14059592a: mov rcx, r8
    rcx = v12274;

    // 0x140595931: mov r9, r8
    r9 = v12274;

    // 0x140595938: shr r9, cl
    r9 = v12289;

    // 0x14059595c: mov r9, rax
    r9 = v12144;

    // 0x14059595f: xor r9, r8
    r9 = v12330;

    // 0x140595966: mov rcx, r9
    rcx = v12341;

    // 0x14059596d: mov r10, r9
    r10 = v12341;

    // 0x1405959a0: mov r8, rax
    r8 = v12144;

    // 0x1405959a3: xor r8, rsi
    r8 = v12413;

    // 0x1405959aa: mov rcx, r8
    rcx = v12424;

    // 0x1405959b1: mov r10, r8
    r10 = v12424;

    // 0x1405959ea: mov r8, r13
    r8 = v12501;

    // 0x1405959ed: sub r8, r9
    r8 = v12503;

    // 0x1405959fa: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8070;

    // 0x1405959fe: xor rdi, rsi
    rdi = v12513;

    // 0x140595a05: mov rcx, rdi
    rcx = v12524;

    // 0x140595a0c: mov r15, rdi
    r15 = v12524;

    // 0x140595a29: add r8, r9
    r8 = v12497;

    // 0x140595a2c: mov rcx, r15
    rcx = v12568;

    // 0x140595a2f: sub rcx, r8
    rcx = v12583;

    // 0x140595a49: mov rax, qword ptr [rbp - 0x120]
    rax = v8602;

    // 0x140595a57: mov rcx, rax
    rcx = v12614;

    // 0x140595a5e: mov r10, rax
    r10 = v12614;

    // 0x140595a6d: add rdi, r8
    rdi = v12575;

    // 0x140595a88: sub r8, rdi
    r8 = v12673;

    // 0x140595a93: sub r10, rdi
    r10 = v12666;

    // 0x140595a96: sub r10, r8
    r10 = v12687;

    // 0x140595ab0: mov r10, qword ptr [rbp - 0x80]
    r10 = v8887;

    // 0x140595ab4: xor r10, rsi
    r10 = t344;

    // 0x140595ab7: imul r10, rsi
    r10 = t345;

    // 0x140595abb: mov rcx, r10
    rcx = v12724;

    // 0x140595abe: shr rcx, 0x3c
    rcx = t346;

    // 0x140595ac2: mov r11, r10
    r11 = v12724;

    // 0x140595ac5: shr r11, 0x20
    r11 = t347;

    // 0x140595ac9: shr r11, cl
    r11 = t348;

    // 0x140595acc: xor r11, r10
    r11 = t349;

    // 0x140595acf: imul r11, rsi
    r11 = t350;

    // 0x140595ad3: xor r11, qword ptr [rbp - 0xf8]
    r11 = t351;

    // 0x140595ada: mov r12, qword ptr [rbp - 0xf0]
    r12 = v9170;

    // 0x140595ae9: add rsi, rdi
    rsi = v12647;

    // 0x140595aec: sub r11, rdi
    r11 = v12764;

    // 0x140595aef: sub r11, r8
    r11 = v12787;

    // 0x140595af2: sub r11, r9
    r11 = v12795;

    // 0x140595aff: sub rcx, rsi
    rcx = v12811;

    // 0x140595b0a: sub r11, rcx
    r11 = v12803;

    // 0x140595b17: add rdi, r11
    rdi = t352;

    // 0x140595b1a: add rsi, qword ptr [rbp - 0xa0]
    rsi = v9388;

    // 0x140595b21: add rsi, rcx
    rsi = v12843;

    // 0x140595b2e: add rax, rsi
    rax = t353;

    // 0x140595b39: add rax, rdi
    rax = v12861;

    // 0x140595b3c: mov r11, rax
    r11 = v12873;

    // 0x140595b43: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9427;

    // 0x140595b4a: mov esi, edx
    rsi = t354;

    // 0x140595b4c: and esi, 0xefeaa17c
    rsi = t355;

    // 0x140595b52: add rsi, rsi
    rsi = t356;

    // 0x140595b5f: add rdi, rdx
    rdi = t357;

    // 0x140595b62: mov r9, rdi
    r9 = v12917;

    // 0x140595b65: sub rdi, rsi
    rdi = t358;

    // 0x140595b68: mov rsi, rdx
    rsi = v12894;

    // 0x140595b75: and rsi, rcx
    rsi = t359;

    // 0x140595b78: and r9, rcx
    r9 = t360;

    // 0x140595b7b: mov r8, rdx
    r8 = v12894;

    // 0x140595b7e: shr r8, 0x22
    r8 = t361;

    // 0x140595b82: mov r10, rdx
    r10 = v12894;

    // 0x140595b85: shr r10, 0x21
    r10 = t362;

    // 0x140595b89: and r10d, 0x368a8b91
    r10 = t363;

    // 0x140595b93: adc r8d, 0
    r8 = t364;

    // 0x140595b97: and rdi, rcx
    rdi = t365;

    // 0x140595b9d: sbb r8d, r10d
    r8 = t366;

    // 0x140595ba0: add r8d, 0x3b4545c8
    r8 = t367;

    // 0x140595ba7: shl r8, 0x22
    r8 = t368;

    // 0x140595bab: or r8, rdi
    r8 = t369;

    // 0x140595bb8: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8406;

    // 0x140595bcc: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9401;

    // 0x140595bd3: sub rcx, r8
    rcx = t370;

    // 0x140595bd6: mov rax, qword ptr [rbp - 0x60]
    rax = v9270;

    // 0x140595bda: mov r10, r12
    r10 = v12771;

    // 0x140595bdd: or rax, r12
    rax = v12771;

    // 0x140595be8: mov rsi, rdi
    rsi = v13056;

    // 0x140595beb: sub rsi, r8
    rsi = t371;

    // 0x140595bee: sub rsi, rcx
    rsi = v13102;

    // 0x140595bf1: add rcx, r8
    rcx = v13036;

    // 0x140595bf4: mov r14, qword ptr [rbp - 0x90]
    r14 = v9301;

    // 0x140595bff: add rsi, rcx
    rsi = v13118;

    // 0x140595c02: mov r12, qword ptr [rbp - 0xe8]
    r12 = v7925;

    // 0x140595c1f: mov r9, qword ptr [rbp - 0x110]
    r9 = v9497;

    // 0x140595c26: sub r9, rsi
    r9 = t372;

    // 0x140595c2d: mov rcx, qword ptr [rbp - 0x118]
    rcx = v9478;

    // 0x140595c34: add rcx, rdx
    rcx = t373;

    // 0x140595c37: sub rcx, rsi
    rcx = t374;

    // 0x140595c3a: sub rcx, r9
    rcx = v13197;

    // 0x140595c3d: mov r11, qword ptr [rbp - 0xb8]
    r11 = v7962;

    // 0x140595c44: add rsi, r11
    rsi = t375;

    // 0x140595c47: add rsi, r9
    rsi = v13215;

    // 0x140595c54: add r9, rsi
    r9 = t376;

    // 0x140595c5b: add r9, rcx
    r9 = v13233;

    // 0x140595c6d: imul rsi, qword ptr [rbp - 0x80]
    rsi = t377;

    // 0x140595c72: mov r14, qword ptr [rbp - 0x130]
    r14 = v9328;

    // 0x140595c7d: add rsi, qword ptr [rbp - 0x108]
    rsi = v9597;

    // 0x140595c89: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11489;

    // 0x140595c8d: add rcx, qword ptr [rbp - 0x40]
    rcx = t378;

    // 0x140595c9b: imul r9, rcx
    r9 = t379;

    // 0x140595c9f: mov rcx, r10
    rcx = v13076;

    // 0x140595ca2: or rcx, qword ptr [rbp - 0x98]
    rcx = v9257;

    // 0x140595cc3: add r9, rsi
    r9 = t380;

    // 0x140595cc6: mov rax, qword ptr [rbp - 0x50]
    rax = v8070;

    // 0x140595cca: add rax, rsi
    rax = v13331;

    // 0x140595cd1: mov rdx, qword ptr [rbp - 0x150]
    rdx = v9239;

    // 0x140595cdc: sub rax, r9
    rax = v13349;

    // 0x140595cdf: sub rsi, r9
    rsi = v13357;

    // 0x140595ce2: add r9, r10
    r9 = v13322;

    // 0x140595ce9: mov r10, rcx
    r10 = v13313;

    // 0x140595cec: sub rsi, rax
    rsi = v13379;

    // 0x140595cef: add r9, rax
    r9 = v13387;

    // 0x140595cff: mov r9, qword ptr [rbp - 0x90]
    r9 = v9301;

    // 0x140595d0a: add rax, rsi
    rax = v13419;

    // 0x140595d15: mov rax, qword ptr [rbp - 0x148]
    rax = v9373;

    // 0x140595d39: mov rsi, r11
    rsi = v13213;

    // 0x140595d3c: mov r11, qword ptr [rbp - 0x158]
    r11 = v9455;

    // 0x140595d43: sub rsi, r11
    rsi = t381;

    // 0x140595d49: or rax, r9
    rax = v13508;

    // 0x140595d4c: imul rax, rsi
    rax = v13500;

    // 0x140595d50: add rax, r11
    rax = t382;

    // 0x140595d5b: mov rax, qword ptr [rbp - 0x88]
    rax = v9427;

    // 0x140595d62: sub rax, r8
    rax = t383;

    // 0x140595d69: add rax, r8
    rax = v13036;

    // 0x140595d74: mov rcx, qword ptr [rbp - 0x18]
    rcx = v10610;

    // 0x140595d78: mov rax, rcx
    rax = v13573;

    // 0x140595d92: add rsi, rcx
    rsi = v13586;

    // 0x140595dac: mov rsi, qword ptr [rbp - 0x160]
    rsi = v9442;

    // 0x140595db3: sub rsi, rcx
    rsi = t384;

    // 0x140595dbe: sub rdi, rsi
    rdi = v13654;

    // 0x140595dc5: add rdi, rsi
    rdi = v13650;

    // 0x140595dc8: add rdi, rcx
    rdi = v13633;

    // 0x140595def: add rsi, qword ptr [rbp - 0xa0]
    rsi = t385;

    // 0x140595df6: add rsi, rax
    rsi = v13717;

    // 0x140595e24: add rsi, r13
    rsi = v13762;

    // 0x140595e2b: sub r13, rsi
    r13 = v13758;

    // 0x140595e38: add rdi, r13
    rdi = v13784;

    // 0x140595e43: sub r13, rdi
    r13 = v13776;

    // 0x140595e50: add r8, r13
    r8 = v13806;

    // 0x140595e5b: add rax, qword ptr [rbp - 0x138]
    rax = v9414;

    // 0x140595e62: add rax, rsi
    rax = v13820;

    // 0x140595e65: add rax, rdi
    rax = v13828;

    // 0x140595e68: add rax, r8
    rax = v13836;

    // 0x140595e78: add rdx, qword ptr [rbp - 0x38]
    rdx = t386;

    // 0x140595e83: pop rbp
    rbp = v7935;

    // 0x14045dec8: mov rsp, r12
    rsp = v13140;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13132;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13245;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13276;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7191;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6991;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13433;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7298;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13452;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13521;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13554;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7508;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13682;

    // 0x14038d2f8: pop rax
    rax = v13928;

    // 0x14038d313: pop rax
    rax = v14196;

    // 0x14038d3d5: pop rbx
    rbx = v13946;

    // 0x14038d3d6: pop rax
    rax = v14243;

    // 0x14017b895: mov rax, qword ptr [r12 + 0xb8]
    rax = v14305;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v14621;

    // 0x14038efcd: mov rsp, r12
    rsp = v14588;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t387;
    zmm0 = t388;
    zmm0 = t389;
    zmm0 = t390;
    zmm0 = t391;
    zmm0 = t392;
    zmm0 = t393;
    zmm0 = t394;
    zmm0 = t395;

    // 0x14038f004: mov r12, rsp
    r12 = v14661;

    // 0x141407120: mov rbp, rsp
    rbp = v15654;

    // 0x141407127: mov r8, qword ptr [r12]
    r8 = v13896;

    // 0x14140712f: mov r10, qword ptr [r12 + 0x28]
    r10 = v13902;

    // 0x141407134: mov rcx, qword ptr [r12 + 0x48]
    rcx = v13908;

    // 0x14140713d: mov rax, qword ptr [r12 + 0x80]
    rax = v13916;

    // 0x141407159: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v13926;

    // 0x141407165: mov r14, qword ptr [r12 + 0x148]
    r14 = v14318;

    // 0x14140716d: mov r13, qword ptr [r12 + 0x150]
    r13 = v13948;

    // 0x141407195: lea rax, [r10 + 0x20]
    rax = t396;

    // 0x1414071a0: cmove rax, rcx
    rax = v15795;

    // 0x1414071b2: sete dl
    rdx = t397;

    // 0x1414071c8: xor r8, r15
    r8 = t398;

    // 0x1414071cd: cmovne r15, rcx
    r15 = v15842;

    // 0x1414071df: cmovne rcx, rax
    rcx = v15860;

    // 0x1414071f2: cmovne rax, rdx
    rax = v15877;

    // 0x1414071fd: cmovne rcx, rdx
    rcx = v15883;

    // 0x141407201: mov rdi, r10
    rdi = v15689;

    // 0x141407204: cmove r14, r10
    r14 = v15689;

    // 0x14140720b: cmove r13, r8
    r13 = v15844;

    // 0x141407212: cmovne r10, r11
    r10 = v15895;

    // 0x141407220: mov rcx, rax
    rcx = v15891;

    // 0x141407228: cmovne r8, rdi
    r8 = v15844;

    // 0x14140722c: cmovne rdx, qword ptr [rbp - 0x20]
    rdx = v15899;

    // 0x141407231: cmovne r11, qword ptr [rbp - 0x28]
    r11 = v15738;

    // 0x141407236: cmovne rcx, qword ptr [rbp - 0x30]
    rcx = v15903;

    // 0x141407241: cmovne rax, qword ptr [rbp - 0x18]
    rax = v15925;

    // 0x141407250: cmovne rbx, rdi
    rbx = v15948;

    // 0x1414072a8: mov rax, qword ptr [rbp - 0x10]
    rax = v15864;

    // 0x1414072b0: pop rbp
    rbp = v13938;

    // 0x14040cf83: mov rsp, r12
    rsp = v15635;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v15939;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v15917;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v15919;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v15921;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v15923;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v15858;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v13930;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v13932;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v13938;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v15889;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v15893;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v15897;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16125;

    // 0x14014ff7b: mov rax, rcx
    rax = v16119;

    // 0x14014ff88: mov r10, rsi
    r10 = v16253;

    // 0x14014ff8b: imul r10, r8
    r10 = t399;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16261;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t400;

    // 0x14014ff96: mov rcx, r10
    rcx = v16261;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t401;

    // 0x14014ff9d: shr rbx, cl
    rbx = t402;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16175;

    // 0x14014ffa3: xor rbx, r10
    rbx = t403;

    // 0x14014ffa6: imul rbx, r8
    rbx = t404;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t405;

    // 0x14014ffb1: or rax, r9
    rax = v16149;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t406;

    // 0x14014ffc9: neg rcx
    rcx = t407;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t408;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t409;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t410;

    // 0x14014fff8: imul rdx, rbx
    rdx = t411;

    // 0x140150003: sub r9, rdx
    r9 = t412;

    // 0x140150006: mov rdx, rax
    rdx = v16317;

    // 0x140150009: call r9
    rsp = 0x7fff001fef38;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t413;
    *(uint8_t*)0x7fff001fee4e = t414;
    *(uint8_t*)0x7fff001fee4d = t415;
    *(uint8_t*)0x7fff001fee4c = t416;
    *(uint8_t*)0x7fff001fee4b = t417;
    *(uint8_t*)0x7fff001fee4a = t418;
    *(uint8_t*)0x7fff001fee49 = t419;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t420;
    *(uint8_t*)0x7fff001fee76 = t421;
    *(uint8_t*)0x7fff001fee75 = t422;
    *(uint8_t*)0x7fff001fee74 = t423;
    *(uint8_t*)0x7fff001fee73 = t424;
    *(uint8_t*)0x7fff001fee72 = t425;
    *(uint8_t*)0x7fff001fee71 = t426;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t427;
    *(uint8_t*)0x7fff001fee96 = t428;
    *(uint8_t*)0x7fff001fee95 = t429;
    *(uint8_t*)0x7fff001fee94 = t430;
    *(uint8_t*)0x7fff001fee93 = t431;
    *(uint8_t*)0x7fff001fee92 = t432;
    *(uint8_t*)0x7fff001fee91 = t433;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t434;
    *(uint8_t*)0x7fff001feece = t435;
    *(uint8_t*)0x7fff001feecd = t436;
    *(uint8_t*)0x7fff001feecc = t437;
    *(uint8_t*)0x7fff001feecb = t438;
    *(uint8_t*)0x7fff001feeca = t439;
    *(uint8_t*)0x7fff001feec9 = t440;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t441;
    *(uint8_t*)0x7fff001fee26 = t442;
    *(uint8_t*)0x7fff001fee25 = t443;
    *(uint8_t*)0x7fff001fee24 = t444;
    *(uint8_t*)0x7fff001fee23 = t445;
    *(uint8_t*)0x7fff001fee22 = t446;
    *(uint8_t*)0x7fff001fee21 = t447;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t448;
    *(uint8_t*)0x7fff001fef2e = t449;
    *(uint8_t*)0x7fff001fef2d = t450;
    *(uint8_t*)0x7fff001fef2c = t451;
    *(uint8_t*)0x7fff001fef2b = t452;
    *(uint8_t*)0x7fff001fef2a = t453;
    *(uint8_t*)0x7fff001fef29 = t454;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t455;
    *(uint8_t*)0x7fff001fef3e = t456;
    *(uint8_t*)0x7fff001fef3d = t457;
    *(uint8_t*)0x7fff001fef3c = t458;
    *(uint8_t*)0x7fff001fef3b = t459;
    *(uint8_t*)0x7fff001fef3a = t460;
    *(uint8_t*)0x7fff001fef39 = t461;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t462;
    *(uint8_t*)0x7fff001fef46 = t463;
    *(uint8_t*)0x7fff001fef45 = t464;
    *(uint8_t*)0x7fff001fef44 = t465;
    *(uint8_t*)0x7fff001fef43 = t466;
    *(uint8_t*)0x7fff001fef42 = t467;
    *(uint8_t*)0x7fff001fef41 = t468;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t469;
    *(uint8_t*)0x7fff001fef66 = t470;
    *(uint8_t*)0x7fff001fef65 = t471;
    *(uint8_t*)0x7fff001fef64 = t472;
    *(uint8_t*)0x7fff001fef63 = t473;
    *(uint8_t*)0x7fff001fef62 = t474;
    *(uint8_t*)0x7fff001fef61 = t475;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t476;
    *(uint8_t*)0x7fff001fef96 = t477;
    *(uint8_t*)0x7fff001fef95 = t478;
    *(uint8_t*)0x7fff001fef94 = t479;
    *(uint8_t*)0x7fff001fef93 = t480;
    *(uint8_t*)0x7fff001fef92 = t481;
    *(uint8_t*)0x7fff001fef91 = t482;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t483;
    *(uint8_t*)0x7fff001fef9e = t484;
    *(uint8_t*)0x7fff001fef9d = t485;
    *(uint8_t*)0x7fff001fef9c = t486;
    *(uint8_t*)0x7fff001fef9b = t487;
    *(uint8_t*)0x7fff001fef9a = t488;
    *(uint8_t*)0x7fff001fef99 = t489;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t490;
    *(uint8_t*)0x7fff001fefb6 = t491;
    *(uint8_t*)0x7fff001fefb5 = t492;
    *(uint8_t*)0x7fff001fefb4 = t493;
    *(uint8_t*)0x7fff001fefb3 = t494;
    *(uint8_t*)0x7fff001fefb2 = t495;
    *(uint8_t*)0x7fff001fefb1 = t496;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043ade2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14182a4e3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14182a4f4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141fafc71: push rbp
    *(uint8_t*)0x7fff001fee37 = t469;
    *(uint8_t*)0x7fff001fee36 = t470;
    *(uint8_t*)0x7fff001fee35 = t471;
    *(uint8_t*)0x7fff001fee34 = t472;
    *(uint8_t*)0x7fff001fee33 = t473;
    *(uint8_t*)0x7fff001fee32 = t474;
    *(uint8_t*)0x7fff001fee31 = t475;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141fafc80: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x141fafc8c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t497;
    *(uint8_t*)0x7fff001fedd6 = t498;
    *(uint8_t*)0x7fff001fedd5 = t499;
    *(uint8_t*)0x7fff001fedd4 = t500;
    *(uint8_t*)0x7fff001fedd3 = t501;
    *(uint8_t*)0x7fff001fedd2 = t502;
    *(uint8_t*)0x7fff001fedd1 = t503;
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x141fafc95: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t504;
    *(uint8_t*)0x7fff001fedc6 = t505;
    *(uint8_t*)0x7fff001fedc5 = t506;
    *(uint8_t*)0x7fff001fedc4 = t507;
    *(uint8_t*)0x7fff001fedc3 = t508;
    *(uint8_t*)0x7fff001fedc2 = t509;
    *(uint8_t*)0x7fff001fedc1 = t510;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141fafcb8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x37b4a1e1ad5805bd;

    // 0x141fafccb: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x37b4a1e1ad5805be;

    // 0x141fafd04: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v2913;

    // 0x141fafd17: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t511;
    *(uint8_t*)0x7fff001fee0e = t512;
    *(uint8_t*)0x7fff001fee0d = t513;
    *(uint8_t*)0x7fff001fee0c = t514;
    *(uint8_t*)0x7fff001fee0b = t515;
    *(uint8_t*)0x7fff001fee0a = t516;
    *(uint8_t*)0x7fff001fee09 = t517;
    *(uint64_t*)0x7fff001fee08 = v2946;

    // 0x141fafd23: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t518;
    *(uint8_t*)0x7fff001feda6 = t519;
    *(uint8_t*)0x7fff001feda5 = t520;
    *(uint8_t*)0x7fff001feda4 = t521;
    *(uint8_t*)0x7fff001feda3 = t522;
    *(uint8_t*)0x7fff001feda2 = t523;
    *(uint8_t*)0x7fff001feda1 = t524;
    *(uint64_t*)0x7fff001feda0 = v2959;

    // 0x141fafd32: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2972;

    // 0x141fafd46: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t525;
    *(uint8_t*)0x7fff001fed36 = t526;
    *(uint8_t*)0x7fff001fed35 = t527;
    *(uint8_t*)0x7fff001fed34 = t528;
    *(uint8_t*)0x7fff001fed33 = t529;
    *(uint8_t*)0x7fff001fed32 = t530;
    *(uint8_t*)0x7fff001fed31 = t531;
    *(uint64_t*)0x7fff001fed30 = v2987;

    // 0x141fafd55: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3000;

    // 0x141fafd61: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t532;
    *(uint8_t*)0x7fff001fedce = t533;
    *(uint8_t*)0x7fff001fedcd = t534;
    *(uint8_t*)0x7fff001fedcc = t535;
    *(uint8_t*)0x7fff001fedcb = t536;
    *(uint8_t*)0x7fff001fedca = t537;
    *(uint8_t*)0x7fff001fedc9 = t538;
    *(uint64_t*)0x7fff001fedc8 = v3013;

    // 0x141fafd6d: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t539;
    *(uint8_t*)0x7fff001fed1e = t540;
    *(uint8_t*)0x7fff001fed1d = t541;
    *(uint8_t*)0x7fff001fed1c = t542;
    *(uint8_t*)0x7fff001fed1b = t543;
    *(uint8_t*)0x7fff001fed1a = t544;
    *(uint8_t*)0x7fff001fed19 = t545;
    *(uint64_t*)0x7fff001fed18 = v3026;

    // 0x141fafd7c: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t546;
    *(uint8_t*)0x7fff001fed16 = t547;
    *(uint8_t*)0x7fff001fed15 = t548;
    *(uint8_t*)0x7fff001fed14 = t549;
    *(uint8_t*)0x7fff001fed13 = t550;
    *(uint8_t*)0x7fff001fed12 = t551;
    *(uint8_t*)0x7fff001fed11 = t552;
    *(uint64_t*)0x7fff001fed10 = v3039;

    // 0x141fafd8b: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t553;
    *(uint8_t*)0x7fff001fed06 = t554;
    *(uint8_t*)0x7fff001fed05 = t555;
    *(uint8_t*)0x7fff001fed04 = t556;
    *(uint8_t*)0x7fff001fed03 = t557;
    *(uint8_t*)0x7fff001fed02 = t558;
    *(uint8_t*)0x7fff001fed01 = t559;
    *(uint64_t*)0x7fff001fed00 = v3052;

    // 0x141fafd9a: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t560;
    *(uint8_t*)0x7fff001fecfe = t561;
    *(uint8_t*)0x7fff001fecfd = t562;
    *(uint8_t*)0x7fff001fecfc = t563;
    *(uint8_t*)0x7fff001fecfb = t564;
    *(uint8_t*)0x7fff001fecfa = t565;
    *(uint8_t*)0x7fff001fecf9 = t566;
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x141fafdaf: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v3080;

    // 0x141fafddc: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x141fafe1a: cmp rax, r8
    *(bytes<0>*)<sym> = 0x1fd6d0dc5f9f45f3;

    // 0x141fafe20: mov qword ptr [rbp - 0x108], rbx
    *(uint64_t*)0x7fff001fed28 = v3213;

    // 0x141fafe33: cmp rax, r8
    *(bytes<0>*)<sym> = 0x1fd6d0dc5f9f45f4;

    // 0x141fafe4c: mov qword ptr [rbp - 0xa0], r14
    *(uint64_t*)0x7fff001fed90 = v2985;

    // 0x141fafe7a: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xda4879a5c4845141;

    // 0x141fafe81: mov qword ptr [rbp - 0x58], r13
    *(uint64_t*)0x7fff001fedd8 = v3330;

    // 0x141fafe92: cmp rax, rbx
    *(bytes<0>*)<sym> = 0xda4879a5c4845142;

    // 0x141fafea7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3364;

    // 0x141fafecf: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v3431;

    // 0x141faff27: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3243;

    // 0x141faff4a: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3583;

    // 0x141faff87: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v3633;

    // 0x141faff9b: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v3653;

    // 0x141faffa2: mov qword ptr [r8 + r15], r9
    *(uint64_t*)0x7fff001fecf0 = v3653;

    // 0x141faffb0: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v3360;

    // 0x141faffb8: mov qword ptr [rdi + r15], rdx
    *(uint8_t*)0x7fff001fecf7 = t567;
    *(uint8_t*)0x7fff001fecf6 = t568;
    *(uint8_t*)0x7fff001fecf5 = t569;
    *(uint8_t*)0x7fff001fecf4 = t570;
    *(uint8_t*)0x7fff001fecf3 = t571;
    *(uint8_t*)0x7fff001fecf2 = t572;
    *(uint8_t*)0x7fff001fecf1 = t573;
    *(uint64_t*)0x7fff001fecf0 = v3714;

    // 0x141fb003e: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3745;

    // 0x141fb00e9: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb00ee: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v2673;

    // 0x141fb00f8: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0139: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb013f: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0153: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0160: cmp edi, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb018a: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v4350;

    // 0x141fb02e5: mov qword ptr [rcx + r11], rax
    *(uint64_t*)0x7fff001fecf0 = v4420;

    // 0x141fb02ff: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x923c40634f59fb8e;

    // 0x141fb03a2: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4957;

    // 0x141fb03c3: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4997;

    // 0x141fb03e2: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v5038;

    // 0x141fb044b: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5165;

    // 0x141fb0483: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v5229;

    // 0x141fb0494: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v5258;

    // 0x141fb05bd: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v5600;

    // 0x141fb05d0: and ecx, r8d
    *(bytes<0>*)<sym> = t574;

    // 0x141fb05d6: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t575;
    *(uint8_t*)0x7fff001fedb6 = t576;
    *(uint8_t*)0x7fff001fedb5 = t577;
    *(uint8_t*)0x7fff001fedb4 = t578;
    *(uint8_t*)0x7fff001fedb3 = t579;
    *(uint8_t*)0x7fff001fedb2 = t580;
    *(uint8_t*)0x7fff001fedb1 = t581;
    *(uint64_t*)0x7fff001fedb0 = v5629;

    // 0x141fb072e: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v6031;

    // 0x141fb076f: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t582;
    *(uint8_t*)0x7fff001fed7e = t583;
    *(uint8_t*)0x7fff001fed7d = t584;
    *(uint8_t*)0x7fff001fed7c = t585;
    *(uint8_t*)0x7fff001fed7b = t586;
    *(uint8_t*)0x7fff001fed7a = t587;
    *(uint8_t*)0x7fff001fed79 = t588;
    *(uint64_t*)0x7fff001fed78 = v6120;

    // 0x141fb07d0: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t589;
    *(uint8_t*)0x7fff001fee1e = t590;
    *(uint8_t*)0x7fff001fee1d = t591;
    *(uint8_t*)0x7fff001fee1c = t592;
    *(uint8_t*)0x7fff001fee1b = t593;
    *(uint8_t*)0x7fff001fee1a = t594;
    *(uint8_t*)0x7fff001fee19 = t595;
    *(uint64_t*)0x7fff001fee18 = v6243;

    // 0x141fb0801: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t596;
    *(uint8_t*)0x7fff001fedfe = t597;
    *(uint8_t*)0x7fff001fedfd = t598;
    *(uint8_t*)0x7fff001fedfc = t599;
    *(uint8_t*)0x7fff001fedfb = t600;
    *(uint8_t*)0x7fff001fedfa = t601;
    *(uint8_t*)0x7fff001fedf9 = t602;
    *(uint64_t*)0x7fff001fedf8 = v6302;

    // 0x141fb080f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t603;
    *(uint8_t*)0x7fff001fedf6 = t604;
    *(uint8_t*)0x7fff001fedf5 = t605;
    *(uint8_t*)0x7fff001fedf4 = t606;
    *(uint8_t*)0x7fff001fedf3 = t607;
    *(uint8_t*)0x7fff001fedf2 = t608;
    *(uint8_t*)0x7fff001fedf1 = t609;
    *(uint64_t*)0x7fff001fedf0 = v6326;

    // 0x141fb083c: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v6237;

    // 0x141fb0846: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t610;
    *(uint8_t*)0x7fff001fedd6 = t611;
    *(uint8_t*)0x7fff001fedd5 = t612;
    *(uint8_t*)0x7fff001fedd4 = t613;
    *(uint8_t*)0x7fff001fedd3 = t614;
    *(uint8_t*)0x7fff001fedd2 = t615;
    *(uint8_t*)0x7fff001fedd1 = t616;
    *(uint64_t*)0x7fff001fedd0 = v6421;

    // 0x141fb085e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6452;

    // 0x141fb0893: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t617;
    *(uint8_t*)0x7fff001fedc6 = t618;
    *(uint8_t*)0x7fff001fedc5 = t619;
    *(uint8_t*)0x7fff001fedc4 = t620;
    *(uint8_t*)0x7fff001fedc3 = t621;
    *(uint8_t*)0x7fff001fedc2 = t622;
    *(uint8_t*)0x7fff001fedc1 = t623;
    *(uint64_t*)0x7fff001fedc0 = v6545;

    // 0x141fb0907: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6702;

    // 0x141fb0949: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t624;
    *(uint8_t*)0x7fff001fedde = t625;
    *(uint8_t*)0x7fff001feddd = t626;
    *(uint8_t*)0x7fff001feddc = t627;
    *(uint8_t*)0x7fff001feddb = t628;
    *(uint8_t*)0x7fff001fedda = t629;
    *(uint8_t*)0x7fff001fedd9 = t630;
    *(uint64_t*)0x7fff001fedd8 = v6783;

    // 0x141fb097a: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141fb0986: cmp rcx, rdi
    *(bytes<0>*)<sym> = v6830;

    // 0x141fb0a60: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t631;
    *(uint8_t*)0x7fff001fee46 = t632;
    *(uint8_t*)0x7fff001fee45 = t633;
    *(uint8_t*)0x7fff001fee44 = t634;
    *(uint8_t*)0x7fff001fee43 = t635;
    *(uint8_t*)0x7fff001fee42 = t636;
    *(uint8_t*)0x7fff001fee41 = t637;
    *(uint64_t*)0x7fff001fee40 = v7141;

    // 0x141fb0a67: mov qword ptr [rax + 8], r8
    *(uint8_t*)0x7fff001fee4f = t638;
    *(uint8_t*)0x7fff001fee4e = t639;
    *(uint8_t*)0x7fff001fee4d = t640;
    *(uint8_t*)0x7fff001fee4c = t641;
    *(uint8_t*)0x7fff001fee4b = t642;
    *(uint8_t*)0x7fff001fee4a = t643;
    *(uint8_t*)0x7fff001fee49 = t644;
    *(uint64_t*)0x7fff001fee48 = v7154;

    // 0x141fb0a6f: mov qword ptr [rax + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t645;
    *(uint8_t*)0x7fff001fee76 = t646;
    *(uint8_t*)0x7fff001fee75 = t647;
    *(uint8_t*)0x7fff001fee74 = t648;
    *(uint8_t*)0x7fff001fee73 = t649;
    *(uint8_t*)0x7fff001fee72 = t650;
    *(uint8_t*)0x7fff001fee71 = t651;
    *(uint64_t*)0x7fff001fee70 = v7167;

    // 0x141fb0a73: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t652;
    *(uint8_t*)0x7fff001fee96 = t653;
    *(uint8_t*)0x7fff001fee95 = t654;
    *(uint8_t*)0x7fff001fee94 = t655;
    *(uint8_t*)0x7fff001fee93 = t656;
    *(uint8_t*)0x7fff001fee92 = t657;
    *(uint8_t*)0x7fff001fee91 = t658;
    *(uint64_t*)0x7fff001fee90 = v6724;

    // 0x141fb0a7b: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t659;
    *(uint8_t*)0x7fff001feece = t660;
    *(uint8_t*)0x7fff001feecd = t661;
    *(uint8_t*)0x7fff001feecc = t662;
    *(uint8_t*)0x7fff001feecb = t663;
    *(uint8_t*)0x7fff001feeca = t664;
    *(uint8_t*)0x7fff001feec9 = t665;
    *(uint64_t*)0x7fff001feec8 = v7191;

    // 0x141fb0a82: mov qword ptr [rax + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t666;
    *(uint8_t*)0x7fff001fef2e = t667;
    *(uint8_t*)0x7fff001fef2d = t668;
    *(uint8_t*)0x7fff001fef2c = t669;
    *(uint8_t*)0x7fff001fef2b = t670;
    *(uint8_t*)0x7fff001fef2a = t671;
    *(uint8_t*)0x7fff001fef29 = t672;
    *(uint64_t*)0x7fff001fef28 = v6991;

    // 0x141fb0a89: mov qword ptr [rax + 0xf0], r13
    *(uint64_t*)0x7fff001fef30 = v7085;

    // 0x141fb0ac5: mov qword ptr [r13 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t673;
    *(uint8_t*)0x7fff001fef3e = t674;
    *(uint8_t*)0x7fff001fef3d = t675;
    *(uint8_t*)0x7fff001fef3c = t676;
    *(uint8_t*)0x7fff001fef3b = t677;
    *(uint8_t*)0x7fff001fef3a = t678;
    *(uint8_t*)0x7fff001fef39 = t679;
    *(uint64_t*)0x7fff001fef38 = v7298;

    // 0x141fb0af2: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t680;
    *(uint8_t*)0x7fff001fef46 = t681;
    *(uint8_t*)0x7fff001fef45 = t682;
    *(uint8_t*)0x7fff001fef44 = t683;
    *(uint8_t*)0x7fff001fef43 = t684;
    *(uint8_t*)0x7fff001fef42 = t685;
    *(uint8_t*)0x7fff001fef41 = t686;
    *(uint64_t*)0x7fff001fef40 = v7335;

    // 0x141fb0b4f: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t687;
    *(uint8_t*)0x7fff001fef96 = t688;
    *(uint8_t*)0x7fff001fef95 = t689;
    *(uint8_t*)0x7fff001fef94 = t690;
    *(uint8_t*)0x7fff001fef93 = t691;
    *(uint8_t*)0x7fff001fef92 = t692;
    *(uint8_t*)0x7fff001fef91 = t693;
    *(uint64_t*)0x7fff001fef90 = v7464;

    // 0x141fb0b74: mov qword ptr [r13 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t694;
    *(uint8_t*)0x7fff001fef9e = t695;
    *(uint8_t*)0x7fff001fef9d = t696;
    *(uint8_t*)0x7fff001fef9c = t697;
    *(uint8_t*)0x7fff001fef9b = t698;
    *(uint8_t*)0x7fff001fef9a = t699;
    *(uint8_t*)0x7fff001fef99 = t700;
    *(uint64_t*)0x7fff001fef98 = v7508;

    // 0x141fb0b7b: mov eax, ecx
    *(bytes<0>*)<sym> = t701;

    // 0x141fb0bac: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t702;
    *(uint8_t*)0x7fff001fefb6 = t703;
    *(uint8_t*)0x7fff001fefb5 = t704;
    *(uint8_t*)0x7fff001fefb4 = t705;
    *(uint8_t*)0x7fff001fefb3 = t706;
    *(uint8_t*)0x7fff001fefb2 = t707;
    *(uint8_t*)0x7fff001fefb1 = t708;
    *(uint64_t*)0x7fff001fefb0 = v7602;

    // 0x141fb0c0d: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7701;

    // 0x141fb0c21: mov qword ptr [r13 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7722;

    // 0x140594c1e: push rbp
    *(uint8_t*)0x7fff001fee37 = t709;
    *(uint8_t*)0x7fff001fee36 = t710;
    *(uint8_t*)0x7fff001fee35 = t711;
    *(uint8_t*)0x7fff001fee34 = t712;
    *(uint8_t*)0x7fff001fee33 = t713;
    *(uint8_t*)0x7fff001fee32 = t714;
    *(uint8_t*)0x7fff001fee31 = t715;
    *(uint64_t*)0x7fff001fee30 = v7935;

    // 0x140594c50: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t716;
    *(uint8_t*)0x7fff001fed7e = t717;
    *(uint8_t*)0x7fff001fed7d = t718;
    *(uint8_t*)0x7fff001fed7c = t719;
    *(uint8_t*)0x7fff001fed7b = t720;
    *(uint8_t*)0x7fff001fed7a = t721;
    *(uint8_t*)0x7fff001fed79 = t722;
    *(uint64_t*)0x7fff001fed78 = v7962;

    // 0x140594c71: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x900a2c8b9f2f3b1b;

    // 0x140594c84: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x900a2c8b9f2f3b1c;

    // 0x140594c9a: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xd635116fc541f652;

    // 0x140594cb6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xd635116fc541f651;

    // 0x140594cc5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v8093;

    // 0x140594cd3: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t723;
    *(uint8_t*)0x7fff001fee26 = t724;
    *(uint8_t*)0x7fff001fee25 = t725;
    *(uint8_t*)0x7fff001fee24 = t726;
    *(uint8_t*)0x7fff001fee23 = t727;
    *(uint8_t*)0x7fff001fee22 = t728;
    *(uint8_t*)0x7fff001fee21 = t729;
    *(uint64_t*)0x7fff001fee20 = v8118;

    // 0x140594ce4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8139;

    // 0x140594cf5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x59ab31bf9602ea8a;

    // 0x140594d71: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v8070;

    // 0x140594d94: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x11;
    *(uint8_t*)0x7fff001fecf6 = 0x47;
    *(uint8_t*)0x7fff001fecf5 = 0xf8;
    *(uint8_t*)0x7fff001fecf4 = 0xf;
    *(uint8_t*)0x7fff001fecf3 = 0x3e;
    *(uint8_t*)0x7fff001fecf2 = 0xce;
    *(uint8_t*)0x7fff001fecf1 = 0xd7;
    *(uint64_t*)0x7fff001fecf0 = v8223;

    // 0x140594db6: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8385;

    // 0x140594dc0: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v8068;

    // 0x140594dc7: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v8419;

    // 0x140594e0f: cmp r11, rdx
    *(bytes<0>*)<sym> = 0xeaafed82a9e4799b;

    // 0x140594e1f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v8529;

    // 0x140594e96: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x60;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x4;
    *(uint64_t*)0x7fff001fed10 = v8602;

    // 0x140594ecc: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0xc0;
    *(uint8_t*)0x7fff001fed0e = 0x1f;
    *(uint8_t*)0x7fff001fed0d = 0x77;
    *(uint8_t*)0x7fff001fed0c = 0x88;
    *(uint8_t*)0x7fff001fed0b = 0xa0;
    *(uint8_t*)0x7fff001fed0a = 0x5f;
    *(uint8_t*)0x7fff001fed09 = 0x87;
    *(uint64_t*)0x7fff001fed08 = v8651;

    // 0x140594f22: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v8406;

    // 0x140594f29: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v8091;

    // 0x140594fd8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t730;
    *(uint8_t*)0x7fff001fed3e = t731;
    *(uint8_t*)0x7fff001fed3d = t732;
    *(uint8_t*)0x7fff001fed3c = t733;
    *(uint8_t*)0x7fff001fed3b = t734;
    *(uint8_t*)0x7fff001fed3a = t735;
    *(uint8_t*)0x7fff001fed39 = t736;
    *(uint64_t*)0x7fff001fed38 = v8936;

    // 0x140594fec: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t737;
    *(uint8_t*)0x7fff001fedb6 = t738;
    *(uint8_t*)0x7fff001fedb5 = t739;
    *(uint8_t*)0x7fff001fedb4 = t740;
    *(uint8_t*)0x7fff001fedb3 = t741;
    *(uint8_t*)0x7fff001fedb2 = t742;
    *(uint8_t*)0x7fff001fedb1 = t743;
    *(uint64_t*)0x7fff001fedb0 = v8887;

    // 0x140595031: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9170;

    // 0x140595038: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8174;

    // 0x140595050: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9219;

    // 0x14059505f: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9239;

    // 0x140595069: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v9257;

    // 0x140595073: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v9270;

    // 0x14059507a: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v9288;

    // 0x140595084: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v9301;

    // 0x140595094: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9328;

    // 0x1405950b6: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v7925;

    // 0x1405950c6: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t744;
    *(uint8_t*)0x7fff001fecee = t745;
    *(uint8_t*)0x7fff001feced = t746;
    *(uint8_t*)0x7fff001fecec = t747;
    *(uint8_t*)0x7fff001feceb = t748;
    *(uint8_t*)0x7fff001fecea = t749;
    *(uint8_t*)0x7fff001fece9 = t750;
    *(uint64_t*)0x7fff001fece8 = v9373;

    // 0x1405950d1: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t751;
    *(uint8_t*)0x7fff001fed96 = t752;
    *(uint8_t*)0x7fff001fed95 = t753;
    *(uint8_t*)0x7fff001fed94 = t754;
    *(uint8_t*)0x7fff001fed93 = t755;
    *(uint8_t*)0x7fff001fed92 = t756;
    *(uint8_t*)0x7fff001fed91 = t757;
    *(uint64_t*)0x7fff001fed90 = v9388;

    // 0x1405950dd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t758;
    *(uint8_t*)0x7fff001fed36 = t759;
    *(uint8_t*)0x7fff001fed35 = t760;
    *(uint8_t*)0x7fff001fed34 = t761;
    *(uint8_t*)0x7fff001fed33 = t762;
    *(uint8_t*)0x7fff001fed32 = t763;
    *(uint8_t*)0x7fff001fed31 = t764;
    *(uint64_t*)0x7fff001fed30 = v9401;

    // 0x1405950ec: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x40;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v9414;

    // 0x1405950fb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t765;
    *(uint8_t*)0x7fff001fedae = t766;
    *(uint8_t*)0x7fff001fedad = t767;
    *(uint8_t*)0x7fff001fedac = t768;
    *(uint8_t*)0x7fff001fedab = t769;
    *(uint8_t*)0x7fff001fedaa = t770;
    *(uint8_t*)0x7fff001feda9 = t771;
    *(uint64_t*)0x7fff001feda8 = v9427;

    // 0x140595112: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t772;
    *(uint8_t*)0x7fff001fecd6 = t773;
    *(uint8_t*)0x7fff001fecd5 = t774;
    *(uint8_t*)0x7fff001fecd4 = t775;
    *(uint8_t*)0x7fff001fecd3 = t776;
    *(uint8_t*)0x7fff001fecd2 = t777;
    *(uint8_t*)0x7fff001fecd1 = t778;
    *(uint64_t*)0x7fff001fecd0 = v9442;

    // 0x140595121: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0xec;
    *(uint8_t*)0x7fff001fecde = 0xc7;
    *(uint8_t*)0x7fff001fecdd = 0x42;
    *(uint8_t*)0x7fff001fecdc = 0x4b;
    *(uint8_t*)0x7fff001fecdb = 0xf8;
    *(uint8_t*)0x7fff001fecda = 0xb;
    *(uint8_t*)0x7fff001fecd9 = 0x6e;
    *(uint64_t*)0x7fff001fecd8 = v9455;

    // 0x140595150: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t779;
    *(uint8_t*)0x7fff001fed1e = t780;
    *(uint8_t*)0x7fff001fed1d = t781;
    *(uint8_t*)0x7fff001fed1c = t782;
    *(uint8_t*)0x7fff001fed1b = t783;
    *(uint8_t*)0x7fff001fed1a = t784;
    *(uint8_t*)0x7fff001fed19 = t785;
    *(uint64_t*)0x7fff001fed18 = v9478;

    // 0x14059515a: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t786;
    *(uint8_t*)0x7fff001fed26 = t787;
    *(uint8_t*)0x7fff001fed25 = t788;
    *(uint8_t*)0x7fff001fed24 = t789;
    *(uint8_t*)0x7fff001fed23 = t790;
    *(uint8_t*)0x7fff001fed22 = t791;
    *(uint8_t*)0x7fff001fed21 = t792;
    *(uint64_t*)0x7fff001fed20 = v9497;

    // 0x140595182: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9529;

    // 0x1405951b6: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t793;
    *(uint8_t*)0x7fff001fed2e = t794;
    *(uint8_t*)0x7fff001fed2d = t795;
    *(uint8_t*)0x7fff001fed2c = t796;
    *(uint8_t*)0x7fff001fed2b = t797;
    *(uint8_t*)0x7fff001fed2a = t798;
    *(uint8_t*)0x7fff001fed29 = t799;
    *(uint64_t*)0x7fff001fed28 = v9597;

    // 0x1405951dc: cmp rbx, r11
    *(bytes<0>*)<sym> = t800;

    // 0x1405951df: adc r12d, 0
    *(bytes<0>*)<sym> = t801;

    // 0x1405951fe: cmp r10, rcx
    *(bytes<0>*)<sym> = v9680;

    // 0x14059523f: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v9780;

    // 0x140595287: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v9878;

    // 0x14059529b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9906;

    // 0x1405952a8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t802;
    *(uint8_t*)0x7fff001fee1e = t803;
    *(uint8_t*)0x7fff001fee1d = t804;
    *(uint8_t*)0x7fff001fee1c = t805;
    *(uint8_t*)0x7fff001fee1b = t806;
    *(uint8_t*)0x7fff001fee1a = t807;
    *(uint8_t*)0x7fff001fee19 = t808;
    *(uint64_t*)0x7fff001fee18 = v9929;

    // 0x1405952c6: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595331: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v10121;

    // 0x140595355: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t809;
    *(uint8_t*)0x7fff001fed56 = t810;
    *(uint8_t*)0x7fff001fed55 = t811;
    *(uint8_t*)0x7fff001fed54 = t812;
    *(uint8_t*)0x7fff001fed53 = t813;
    *(uint8_t*)0x7fff001fed52 = t814;
    *(uint8_t*)0x7fff001fed51 = t815;
    *(uint64_t*)0x7fff001fed50 = v10162;

    // 0x140595371: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t816;
    *(uint8_t*)0x7fff001fee16 = t817;
    *(uint8_t*)0x7fff001fee15 = t818;
    *(uint8_t*)0x7fff001fee14 = t819;
    *(uint8_t*)0x7fff001fee13 = t820;
    *(uint8_t*)0x7fff001fee12 = t821;
    *(uint8_t*)0x7fff001fee11 = t822;
    *(uint64_t*)0x7fff001fee10 = v10215;

    // 0x140595378: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = t823;
    *(uint8_t*)0x7fff001fed76 = t824;
    *(uint8_t*)0x7fff001fed75 = t825;
    *(uint8_t*)0x7fff001fed74 = t826;
    *(uint8_t*)0x7fff001fed73 = t827;
    *(uint8_t*)0x7fff001fed72 = t828;
    *(uint8_t*)0x7fff001fed71 = t829;
    *(uint64_t*)0x7fff001fed70 = v10233;

    // 0x140595385: mov ebx, r9d
    *(bytes<0>*)<sym> = t830;

    // 0x140595388: and ebx, 0x7ffff
    *(bytes<0>*)<sym> = t831;

    // 0x14059538e: add ebx, ebx
    *(bytes<0>*)<sym> = t832;

    // 0x140595390: and r9d, 0xfff80000
    *(bytes<0>*)<sym> = t833;

    // 0x14059539e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t834;
    *(uint8_t*)0x7fff001fed6e = t835;
    *(uint8_t*)0x7fff001fed6d = t836;
    *(uint8_t*)0x7fff001fed6c = t837;
    *(uint8_t*)0x7fff001fed6b = t838;
    *(uint8_t*)0x7fff001fed6a = t839;
    *(uint8_t*)0x7fff001fed69 = t840;
    *(uint64_t*)0x7fff001fed68 = v10290;

    // 0x1405953af: add r8d, r15d
    *(bytes<0>*)<sym> = t841;

    // 0x1405953b2: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t842;
    *(uint8_t*)0x7fff001fed66 = t843;
    *(uint8_t*)0x7fff001fed65 = t844;
    *(uint8_t*)0x7fff001fed64 = t845;
    *(uint8_t*)0x7fff001fed63 = t846;
    *(uint8_t*)0x7fff001fed62 = t847;
    *(uint8_t*)0x7fff001fed61 = t848;
    *(uint64_t*)0x7fff001fed60 = v10325;

    // 0x1405953bb: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffca1a000000;

    // 0x1405953c1: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10359;

    // 0x1405953e7: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0xffffffb5e630ec0f;

    // 0x1405953ef: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x140595401: add eax, esi
    *(bytes<0>*)<sym> = t849;

    // 0x14059540e: mov dword ptr [rbp - 0x6c], r14d
    *(uint32_t*)0x7fff001fedc4 = 0x914000;

    // 0x140595419: cmp qword ptr [rbp - 0x18], rdx
    *(bytes<0>*)<sym> = t850;

    // 0x140595435: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x373bff77fe;

    // 0x140595440: sub eax, r8d
    *(bytes<0>*)<sym> = t851;

    // 0x140595443: lea edi, [rax + r15]
    *(bytes<0>*)<sym> = t852;

    // 0x140595447: sub edi, r14d
    *(bytes<0>*)<sym> = t853;

    // 0x14059544a: lea edi, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t854;

    // 0x140595452: add edi, ecx
    *(bytes<0>*)<sym> = t855;

    // 0x140595454: and esi, edi
    *(bytes<0>*)<sym> = t856;

    // 0x140595467: cmp r8, rdx
    *(bytes<0>*)<sym> = t857;

    // 0x14059546a: adc eax, r15d
    *(bytes<0>*)<sym> = t858;

    // 0x14059546d: sub eax, r14d
    *(bytes<0>*)<sym> = t859;

    // 0x140595470: cmp r8, r13
    *(bytes<0>*)<sym> = t860;

    // 0x14059547f: lea r8d, [rbx + r9*2]
    *(bytes<0>*)<sym> = t861;

    // 0x140595483: sbb eax, esi
    *(bytes<0>*)<sym> = t862;

    // 0x140595485: add eax, ecx
    *(bytes<0>*)<sym> = t863;

    // 0x14059549f: shr r8d, 1
    *(bytes<0>*)<sym> = t864;

    // 0x1405954af: cmp rax, rcx
    *(bytes<0>*)<sym> = t865;

    // 0x1405954b2: adc r8d, 0x1cf13f0
    *(bytes<0>*)<sym> = t866;

    // 0x1405954c3: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v10610;

    // 0x1405954e7: cmp rax, r8
    *(bytes<0>*)<sym> = v10749;

    // 0x140595531: cmp r10, r9
    *(bytes<0>*)<sym> = 0x1000000000;

    // 0x14059558f: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffffaa8e560000;

    // 0x1405955a0: and eax, edi
    *(bytes<0>*)<sym> = t867;

    // 0x1405955a9: add esi, r9d
    *(bytes<0>*)<sym> = t868;

    // 0x1405955b2: add esi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t869;

    // 0x1405955b8: sub esi, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t870;

    // 0x1405955bb: cmp rdx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t871;

    // 0x1405955bf: adc esi, r15d
    *(bytes<0>*)<sym> = t872;

    // 0x1405955c2: sub esi, r14d
    *(bytes<0>*)<sym> = t873;

    // 0x1405955c8: cmp rdx, r11
    *(bytes<0>*)<sym> = t874;

    // 0x1405955cb: sbb esi, eax
    *(bytes<0>*)<sym> = t875;

    // 0x1405955cd: add esi, 0x1cca110
    *(bytes<0>*)<sym> = t876;

    // 0x1405956be: cmp r8, rax
    *(bytes<0>*)<sym> = t877;

    // 0x1405956c4: and ecx, edx
    *(bytes<0>*)<sym> = t878;

    // 0x1405956d4: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t879;
    *(uint8_t*)0x7fff001fedf6 = t880;
    *(uint8_t*)0x7fff001fedf5 = t881;
    *(uint8_t*)0x7fff001fedf4 = t882;
    *(uint8_t*)0x7fff001fedf3 = t883;
    *(uint8_t*)0x7fff001fedf2 = t884;
    *(uint8_t*)0x7fff001fedf1 = t885;
    *(uint64_t*)0x7fff001fedf0 = v10706;

    // 0x1405956ec: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t886;
    *(uint8_t*)0x7fff001fee26 = t887;
    *(uint8_t*)0x7fff001fee25 = t888;
    *(uint8_t*)0x7fff001fee24 = t889;
    *(uint8_t*)0x7fff001fee23 = t890;
    *(uint8_t*)0x7fff001fee22 = t891;
    *(uint8_t*)0x7fff001fee21 = t892;
    *(uint64_t*)0x7fff001fee20 = v11489;

    // 0x140595788: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595790: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405957cd: cmp r15, r12
    *(bytes<0>*)<sym> = v11583;

    // 0x1405957d4: cmp r11, r12
    *(bytes<0>*)<sym> = v11616;

    // 0x14059582d: cmp r10d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595833: test r15d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595843: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14059584b: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140595875: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12063;

    // 0x1405958a6: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1b;
    *(uint8_t*)0x7fff001ff009 = 0x8d;
    *(uint64_t*)0x7fff001ff008 = v12119;

    // 0x1405959d2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x268616ef2ff558c4;

    // 0x140595b3f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t893;
    *(uint8_t*)0x7fff001fedfe = t894;
    *(uint8_t*)0x7fff001fedfd = t895;
    *(uint8_t*)0x7fff001fedfc = t896;
    *(uint8_t*)0x7fff001fedfb = t897;
    *(uint8_t*)0x7fff001fedfa = t898;
    *(uint8_t*)0x7fff001fedf9 = t899;
    *(uint64_t*)0x7fff001fedf8 = v12873;

    // 0x140595b4a: mov esi, edx
    *(bytes<0>*)<sym> = t900;

    // 0x140595b4c: and esi, 0xefeaa17c
    *(bytes<0>*)<sym> = t901;

    // 0x140595b89: and r10d, 0x368a8b91
    *(bytes<0>*)<sym> = t902;

    // 0x140595b90: cmp r9, rsi
    *(bytes<0>*)<sym> = t903;

    // 0x140595b93: adc r8d, 0
    *(bytes<0>*)<sym> = t904;

    // 0x140595b9a: cmp r9, rdi
    *(bytes<0>*)<sym> = t905;

    // 0x140595b9d: sbb r8d, r10d
    *(bytes<0>*)<sym> = t906;

    // 0x140595ba0: add r8d, 0x3b4545c8
    *(bytes<0>*)<sym> = t907;

    // 0x140595be4: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v13078;

    // 0x140595c09: mov qword ptr [r12], r11
    *(uint8_t*)0x7fff001fee47 = t908;
    *(uint8_t*)0x7fff001fee46 = t909;
    *(uint8_t*)0x7fff001fee45 = t910;
    *(uint8_t*)0x7fff001fee44 = t911;
    *(uint8_t*)0x7fff001fee43 = t912;
    *(uint8_t*)0x7fff001fee42 = t913;
    *(uint8_t*)0x7fff001fee41 = t914;
    *(uint64_t*)0x7fff001fee40 = v12881;

    // 0x140595c0d: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t915;
    *(uint8_t*)0x7fff001fee4e = t916;
    *(uint8_t*)0x7fff001fee4d = t917;
    *(uint8_t*)0x7fff001fee4c = t918;
    *(uint8_t*)0x7fff001fee4b = t919;
    *(uint8_t*)0x7fff001fee4a = t920;
    *(uint8_t*)0x7fff001fee49 = t921;
    *(uint64_t*)0x7fff001fee48 = v13132;

    // 0x140595c5e: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t922;
    *(uint8_t*)0x7fff001fee76 = t923;
    *(uint8_t*)0x7fff001fee75 = t924;
    *(uint8_t*)0x7fff001fee74 = t925;
    *(uint8_t*)0x7fff001fee73 = t926;
    *(uint8_t*)0x7fff001fee72 = t927;
    *(uint8_t*)0x7fff001fee71 = t928;
    *(uint64_t*)0x7fff001fee70 = v13245;

    // 0x140595c84: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t929;
    *(uint8_t*)0x7fff001fee96 = t930;
    *(uint8_t*)0x7fff001fee95 = t931;
    *(uint8_t*)0x7fff001fee94 = t932;
    *(uint8_t*)0x7fff001fee93 = t933;
    *(uint8_t*)0x7fff001fee92 = t934;
    *(uint8_t*)0x7fff001fee91 = t935;
    *(uint64_t*)0x7fff001fee90 = v13276;

    // 0x140595d0d: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v13433;

    // 0x140595d1c: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t936;
    *(uint8_t*)0x7fff001fef46 = t937;
    *(uint8_t*)0x7fff001fef45 = t938;
    *(uint8_t*)0x7fff001fef44 = t939;
    *(uint8_t*)0x7fff001fef43 = t940;
    *(uint8_t*)0x7fff001fef42 = t941;
    *(uint8_t*)0x7fff001fef41 = t942;
    *(uint64_t*)0x7fff001fef40 = v13452;

    // 0x140595d53: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t943;
    *(uint8_t*)0x7fff001fef66 = t944;
    *(uint8_t*)0x7fff001fef65 = t945;
    *(uint8_t*)0x7fff001fef64 = t946;
    *(uint8_t*)0x7fff001fef63 = t947;
    *(uint8_t*)0x7fff001fef62 = t948;
    *(uint8_t*)0x7fff001fef61 = t949;
    *(uint64_t*)0x7fff001fef60 = v13521;

    // 0x140595d6c: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t950;
    *(uint8_t*)0x7fff001fef96 = t951;
    *(uint8_t*)0x7fff001fef95 = t952;
    *(uint8_t*)0x7fff001fef94 = t953;
    *(uint8_t*)0x7fff001fef93 = t954;
    *(uint8_t*)0x7fff001fef92 = t955;
    *(uint8_t*)0x7fff001fef91 = t956;
    *(uint64_t*)0x7fff001fef90 = v13554;

    // 0x140595d9c: cmp rsi, rax
    *(bytes<0>*)<sym> = v13596;

    // 0x140595dcb: mov qword ptr [r12 + 0x170], rdi
    *(uint64_t*)0x7fff001fefb0 = v13682;

    // 0x140595df9: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t957;
    *(uint8_t*)0x7fff001fefde = t958;
    *(uint8_t*)0x7fff001fefdd = t959;
    *(uint8_t*)0x7fff001fefdc = t960;
    *(uint8_t*)0x7fff001fefdb = t961;
    *(uint8_t*)0x7fff001fefda = t962;
    *(uint8_t*)0x7fff001fefd9 = t963;
    *(uint64_t*)0x7fff001fefd8 = v13725;

    // 0x14045ded8: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x45;
    *(uint8_t*)0x7fff001feff9 = 0xde;
    *(uint64_t*)0x7fff001feff8 = 0x14045dedc;

    // 0x1403cfba7: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x1403cfbac;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t964;
    *(uint8_t*)0x7fff001fee3e = t965;
    *(uint8_t*)0x7fff001fee3d = t966;
    *(uint8_t*)0x7fff001fee3c = t967;
    *(uint8_t*)0x7fff001fee3b = t968;
    *(uint8_t*)0x7fff001fee3a = t969;
    *(uint8_t*)0x7fff001fee39 = t970;
    *(uint64_t*)0x7fff001fee38 = v13896;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t971;
    *(uint8_t*)0x7fff001fee66 = t972;
    *(uint8_t*)0x7fff001fee65 = t973;
    *(uint8_t*)0x7fff001fee64 = t974;
    *(uint8_t*)0x7fff001fee63 = t975;
    *(uint8_t*)0x7fff001fee62 = t976;
    *(uint8_t*)0x7fff001fee61 = t977;
    *(uint64_t*)0x7fff001fee60 = v13902;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v13906;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t978;
    *(uint8_t*)0x7fff001fee86 = t979;
    *(uint8_t*)0x7fff001fee85 = t980;
    *(uint8_t*)0x7fff001fee84 = t981;
    *(uint8_t*)0x7fff001fee83 = t982;
    *(uint8_t*)0x7fff001fee82 = t983;
    *(uint8_t*)0x7fff001fee81 = t984;
    *(uint64_t*)0x7fff001fee80 = v13908;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t985;
    *(uint8_t*)0x7fff001feebe = t986;
    *(uint8_t*)0x7fff001feebd = t987;
    *(uint8_t*)0x7fff001feebc = t988;
    *(uint8_t*)0x7fff001feebb = t989;
    *(uint8_t*)0x7fff001feeba = t990;
    *(uint8_t*)0x7fff001feeb9 = t991;
    *(uint64_t*)0x7fff001feeb8 = v13916;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v13928;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v14182;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v14196;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v14230;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v14243;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t992;
    *(uint8_t*)0x7fff001fee1e = t993;
    *(uint8_t*)0x7fff001fee1d = t994;
    *(uint8_t*)0x7fff001fee1c = t995;
    *(uint8_t*)0x7fff001fee1b = t996;
    *(uint8_t*)0x7fff001fee1a = t997;
    *(uint8_t*)0x7fff001fee19 = t998;
    *(uint64_t*)0x7fff001fee18 = v13946;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v14305;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t999;
    *(uint8_t*)0x7fff001fef1e = t1000;
    *(uint8_t*)0x7fff001fef1d = t1001;
    *(uint8_t*)0x7fff001fef1c = t1002;
    *(uint8_t*)0x7fff001fef1b = t1003;
    *(uint8_t*)0x7fff001fef1a = t1004;
    *(uint8_t*)0x7fff001fef19 = t1005;
    *(uint64_t*)0x7fff001fef18 = v13926;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v14321;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t1006;
    *(uint8_t*)0x7fff001fef2e = t1007;
    *(uint8_t*)0x7fff001fef2d = t1008;
    *(uint8_t*)0x7fff001fef2c = t1009;
    *(uint8_t*)0x7fff001fef2b = t1010;
    *(uint8_t*)0x7fff001fef2a = t1011;
    *(uint8_t*)0x7fff001fef29 = t1012;
    *(uint64_t*)0x7fff001fef28 = v13930;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t1013;
    *(uint8_t*)0x7fff001fef36 = t1014;
    *(uint8_t*)0x7fff001fef35 = t1015;
    *(uint8_t*)0x7fff001fef34 = t1016;
    *(uint8_t*)0x7fff001fef33 = t1017;
    *(uint8_t*)0x7fff001fef32 = t1018;
    *(uint8_t*)0x7fff001fef31 = t1019;
    *(uint64_t*)0x7fff001fef30 = v13932;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v13934;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t1020;
    *(uint8_t*)0x7fff001fef56 = t1021;
    *(uint8_t*)0x7fff001fef55 = t1022;
    *(uint8_t*)0x7fff001fef54 = t1023;
    *(uint8_t*)0x7fff001fef53 = t1024;
    *(uint8_t*)0x7fff001fef52 = t1025;
    *(uint8_t*)0x7fff001fef51 = t1026;
    *(uint64_t*)0x7fff001fef50 = v13938;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v13940;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t1027;
    *(uint8_t*)0x7fff001fef86 = t1028;
    *(uint8_t*)0x7fff001fef85 = t1029;
    *(uint8_t*)0x7fff001fef84 = t1030;
    *(uint8_t*)0x7fff001fef83 = t1031;
    *(uint8_t*)0x7fff001fef82 = t1032;
    *(uint8_t*)0x7fff001fef81 = t1033;
    *(uint64_t*)0x7fff001fef80 = v14318;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t1034;
    *(uint8_t*)0x7fff001fef8e = t1035;
    *(uint8_t*)0x7fff001fef8d = t1036;
    *(uint8_t*)0x7fff001fef8c = t1037;
    *(uint8_t*)0x7fff001fef8b = t1038;
    *(uint8_t*)0x7fff001fef8a = t1039;
    *(uint8_t*)0x7fff001fef89 = t1040;
    *(uint64_t*)0x7fff001fef88 = v13948;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = 0x9b;
    *(uint8_t*)0x7fff001fefa6 = 0xeb;
    *(uint8_t*)0x7fff001fefa5 = 0xd0;
    *(uint8_t*)0x7fff001fefa4 = 0x45;
    *(uint8_t*)0x7fff001fefa3 = 0xfc;
    *(uint8_t*)0x7fff001fefa2 = 0x4b;
    *(uint8_t*)0x7fff001fefa1 = 0xc3;
    *(uint64_t*)0x7fff001fefa0 = v13952;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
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

    // 0x14017b89d: mov qword ptr [r12 + 0x190], 0xffffffffffffff98
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = 0xffffffffffffff98;

    // 0x14017b8b0: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v14621;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v14643;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1041;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v14009;
    *(uint8_t*)0x7fff001fedde = v14010;
    *(uint8_t*)0x7fff001feddd = v14011;
    *(uint8_t*)0x7fff001feddc = v14012;
    *(uint8_t*)0x7fff001feddb = v14013;
    *(uint8_t*)0x7fff001fedda = v14014;
    *(uint8_t*)0x7fff001fedd9 = v14015;
    *(uint8_t*)0x7fff001fedd7 = v13990;
    *(uint8_t*)0x7fff001fedd6 = v13991;
    *(uint8_t*)0x7fff001fedd5 = v13992;
    *(uint8_t*)0x7fff001fedd4 = v13993;
    *(uint8_t*)0x7fff001fedd3 = v13994;
    *(uint8_t*)0x7fff001fedd2 = v13995;
    *(uint8_t*)0x7fff001fedd1 = v13996;
    *(uint128_t*)0x7fff001fedd0 = v14676;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1042;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v14039;
    *(uint8_t*)0x7fff001fedfe = v14040;
    *(uint8_t*)0x7fff001fedfd = v14041;
    *(uint8_t*)0x7fff001fedfc = v14042;
    *(uint8_t*)0x7fff001fedfb = v14043;
    *(uint8_t*)0x7fff001fedfa = v14044;
    *(uint8_t*)0x7fff001fedf9 = v14045;
    *(uint8_t*)0x7fff001fedf7 = v14020;
    *(uint8_t*)0x7fff001fedf6 = v14021;
    *(uint8_t*)0x7fff001fedf5 = v14022;
    *(uint8_t*)0x7fff001fedf4 = v14023;
    *(uint8_t*)0x7fff001fedf3 = v14024;
    *(uint8_t*)0x7fff001fedf2 = v14025;
    *(uint8_t*)0x7fff001fedf1 = v14026;
    *(uint128_t*)0x7fff001fedf0 = v14753;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1043;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v14080;
    *(uint8_t*)0x7fff001fee1e = v14081;
    *(uint8_t*)0x7fff001fee1d = v14082;
    *(uint8_t*)0x7fff001fee1c = v14083;
    *(uint8_t*)0x7fff001fee1b = v14084;
    *(uint8_t*)0x7fff001fee1a = v14085;
    *(uint8_t*)0x7fff001fee19 = v14086;
    *(uint8_t*)0x7fff001fee17 = v14069;
    *(uint8_t*)0x7fff001fee16 = v14070;
    *(uint8_t*)0x7fff001fee15 = v14071;
    *(uint8_t*)0x7fff001fee14 = v14072;
    *(uint8_t*)0x7fff001fee13 = v14073;
    *(uint8_t*)0x7fff001fee12 = v14074;
    *(uint8_t*)0x7fff001fee11 = v14075;
    *(uint128_t*)0x7fff001fee10 = v14830;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1044;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v14186;
    *(uint8_t*)0x7fff001fee5e = v14187;
    *(uint8_t*)0x7fff001fee5d = v14188;
    *(uint8_t*)0x7fff001fee5c = v14189;
    *(uint8_t*)0x7fff001fee5b = v14190;
    *(uint8_t*)0x7fff001fee5a = v14191;
    *(uint8_t*)0x7fff001fee59 = v14192;
    *(uint8_t*)0x7fff001fee58 = v14193;
    *(uint8_t*)0x7fff001fee57 = v14148;
    *(uint8_t*)0x7fff001fee56 = v14149;
    *(uint8_t*)0x7fff001fee55 = v14150;
    *(uint8_t*)0x7fff001fee54 = v14151;
    *(uint8_t*)0x7fff001fee53 = v14152;
    *(uint8_t*)0x7fff001fee52 = v14153;
    *(uint8_t*)0x7fff001fee51 = v14154;
    *(uint128_t*)0x7fff001fee50 = v14983;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x3d;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1045;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v14376;
    *(uint8_t*)0x7fff001feebe = v14377;
    *(uint8_t*)0x7fff001feebd = v14378;
    *(uint8_t*)0x7fff001feebc = v14379;
    *(uint8_t*)0x7fff001feebb = v14380;
    *(uint8_t*)0x7fff001feeba = v14381;
    *(uint8_t*)0x7fff001feeb9 = v14382;
    *(uint8_t*)0x7fff001feeb7 = v14365;
    *(uint8_t*)0x7fff001feeb6 = v14366;
    *(uint8_t*)0x7fff001feeb5 = v14367;
    *(uint8_t*)0x7fff001feeb4 = v14368;
    *(uint8_t*)0x7fff001feeb3 = v14369;
    *(uint8_t*)0x7fff001feeb2 = v14370;
    *(uint8_t*)0x7fff001feeb1 = v14371;
    *(uint128_t*)0x7fff001feeb0 = v15212;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1046;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v14398;
    *(uint8_t*)0x7fff001feece = v14399;
    *(uint8_t*)0x7fff001feecd = v14400;
    *(uint8_t*)0x7fff001feecc = v14401;
    *(uint8_t*)0x7fff001feecb = v14402;
    *(uint8_t*)0x7fff001feeca = v14403;
    *(uint8_t*)0x7fff001feec9 = v14404;
    *(uint8_t*)0x7fff001feec7 = v14387;
    *(uint8_t*)0x7fff001feec6 = v14388;
    *(uint8_t*)0x7fff001feec5 = v14389;
    *(uint8_t*)0x7fff001feec4 = v14390;
    *(uint8_t*)0x7fff001feec3 = v14391;
    *(uint8_t*)0x7fff001feec2 = v14392;
    *(uint8_t*)0x7fff001feec1 = v14393;
    *(uint128_t*)0x7fff001feec0 = v15251;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1047;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v14439;
    *(uint8_t*)0x7fff001feeee = v14440;
    *(uint8_t*)0x7fff001feeed = v14441;
    *(uint8_t*)0x7fff001feeec = v14442;
    *(uint8_t*)0x7fff001feeeb = v14443;
    *(uint8_t*)0x7fff001feeea = v14444;
    *(uint8_t*)0x7fff001feee9 = v14445;
    *(uint8_t*)0x7fff001feee7 = v14420;
    *(uint8_t*)0x7fff001feee6 = v14421;
    *(uint8_t*)0x7fff001feee5 = v14422;
    *(uint8_t*)0x7fff001feee4 = v14423;
    *(uint8_t*)0x7fff001feee3 = v14424;
    *(uint8_t*)0x7fff001feee2 = v14425;
    *(uint8_t*)0x7fff001feee1 = v14426;
    *(uint128_t*)0x7fff001feee0 = v15328;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1048;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = v14499;
    *(uint8_t*)0x7fff001fef1e = v14500;
    *(uint8_t*)0x7fff001fef1d = v14501;
    *(uint8_t*)0x7fff001fef1c = v14502;
    *(uint8_t*)0x7fff001fef1b = v14503;
    *(uint8_t*)0x7fff001fef1a = v14504;
    *(uint8_t*)0x7fff001fef19 = v14505;
    *(uint8_t*)0x7fff001fef17 = v14480;
    *(uint8_t*)0x7fff001fef16 = v14481;
    *(uint8_t*)0x7fff001fef15 = v14482;
    *(uint8_t*)0x7fff001fef14 = v14483;
    *(uint8_t*)0x7fff001fef13 = v14484;
    *(uint8_t*)0x7fff001fef12 = v14485;
    *(uint8_t*)0x7fff001fef11 = v14486;
    *(uint128_t*)0x7fff001fef10 = v15443;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t1049;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = v14529;
    *(uint8_t*)0x7fff001fef2e = v14530;
    *(uint8_t*)0x7fff001fef2d = v14531;
    *(uint8_t*)0x7fff001fef2c = v14532;
    *(uint8_t*)0x7fff001fef2b = v14533;
    *(uint8_t*)0x7fff001fef2a = v14534;
    *(uint8_t*)0x7fff001fef29 = v14535;
    *(uint8_t*)0x7fff001fef27 = v14510;
    *(uint8_t*)0x7fff001fef26 = v14511;
    *(uint8_t*)0x7fff001fef25 = v14512;
    *(uint8_t*)0x7fff001fef24 = v14513;
    *(uint8_t*)0x7fff001fef23 = v14514;
    *(uint8_t*)0x7fff001fef22 = v14515;
    *(uint8_t*)0x7fff001fef21 = v14516;
    *(uint128_t*)0x7fff001fef20 = v15482;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x9bebd045fc4bc3340000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140711f: push rbp
    *(uint8_t*)0x7fff001fedc7 = t1020;
    *(uint8_t*)0x7fff001fedc6 = t1021;
    *(uint8_t*)0x7fff001fedc5 = t1022;
    *(uint8_t*)0x7fff001fedc4 = t1023;
    *(uint8_t*)0x7fff001fedc3 = t1024;
    *(uint8_t*)0x7fff001fedc2 = t1025;
    *(uint8_t*)0x7fff001fedc1 = t1026;
    *(uint64_t*)0x7fff001fedc0 = v13938;

    // 0x14140712b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fedaf = t1050;
    *(uint8_t*)0x7fff001fedae = t1051;
    *(uint8_t*)0x7fff001fedad = t1052;
    *(uint8_t*)0x7fff001fedac = t1053;
    *(uint8_t*)0x7fff001fedab = t1054;
    *(uint8_t*)0x7fff001fedaa = t1055;
    *(uint8_t*)0x7fff001feda9 = t1056;
    *(uint64_t*)0x7fff001feda8 = v15676;

    // 0x141407139: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feda7 = t1057;
    *(uint8_t*)0x7fff001feda6 = t1058;
    *(uint8_t*)0x7fff001feda5 = t1059;
    *(uint8_t*)0x7fff001feda4 = t1060;
    *(uint8_t*)0x7fff001feda3 = t1061;
    *(uint8_t*)0x7fff001feda2 = t1062;
    *(uint8_t*)0x7fff001feda1 = t1063;
    *(uint64_t*)0x7fff001feda0 = v15691;

    // 0x141407145: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fed9f = t1064;
    *(uint8_t*)0x7fff001fed9e = t1065;
    *(uint8_t*)0x7fff001fed9d = t1066;
    *(uint8_t*)0x7fff001fed9c = t1067;
    *(uint8_t*)0x7fff001fed9b = t1068;
    *(uint8_t*)0x7fff001fed9a = t1069;
    *(uint8_t*)0x7fff001fed99 = t1070;
    *(uint64_t*)0x7fff001fed98 = v15704;

    // 0x141407161: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fed97 = t1071;
    *(uint8_t*)0x7fff001fed96 = t1072;
    *(uint8_t*)0x7fff001fed95 = t1073;
    *(uint8_t*)0x7fff001fed94 = t1074;
    *(uint8_t*)0x7fff001fed93 = t1075;
    *(uint8_t*)0x7fff001fed92 = t1076;
    *(uint8_t*)0x7fff001fed91 = t1077;
    *(uint64_t*)0x7fff001fed90 = v15721;

    // 0x14140717d: mov qword ptr [rsi - 8], rcx
    *(uint8_t*)0x7fff001feff7 = t1057;
    *(uint8_t*)0x7fff001feff6 = t1058;
    *(uint8_t*)0x7fff001feff5 = t1059;
    *(uint8_t*)0x7fff001feff4 = t1060;
    *(uint8_t*)0x7fff001feff3 = t1061;
    *(uint8_t*)0x7fff001feff2 = t1062;
    *(uint8_t*)0x7fff001feff1 = t1063;
    *(uint64_t*)0x7fff001feff0 = v15691;

    // 0x141407181: mov qword ptr [rsi - 0x10], rax
    *(uint8_t*)0x7fff001fefef = t1064;
    *(uint8_t*)0x7fff001fefee = t1065;
    *(uint8_t*)0x7fff001fefed = t1066;
    *(uint8_t*)0x7fff001fefec = t1067;
    *(uint8_t*)0x7fff001fefeb = t1068;
    *(uint8_t*)0x7fff001fefea = t1069;
    *(uint8_t*)0x7fff001fefe9 = t1070;
    *(uint64_t*)0x7fff001fefe8 = v15704;

    // 0x141407185: mov qword ptr [rsi - 0x18], r13
    *(uint8_t*)0x7fff001fefe7 = t1078;
    *(uint8_t*)0x7fff001fefe6 = t1079;
    *(uint8_t*)0x7fff001fefe5 = t1080;
    *(uint8_t*)0x7fff001fefe4 = t1081;
    *(uint8_t*)0x7fff001fefe3 = t1082;
    *(uint8_t*)0x7fff001fefe2 = t1083;
    *(uint8_t*)0x7fff001fefe1 = t1084;
    *(uint64_t*)0x7fff001fefe0 = v15736;

    // 0x141407189: mov qword ptr [rsi - 0x20], r14
    *(uint8_t*)0x7fff001fefdf = t1085;
    *(uint8_t*)0x7fff001fefde = t1086;
    *(uint8_t*)0x7fff001fefdd = t1087;
    *(uint8_t*)0x7fff001fefdc = t1088;
    *(uint8_t*)0x7fff001fefdb = t1089;
    *(uint8_t*)0x7fff001fefda = t1090;
    *(uint8_t*)0x7fff001fefd9 = t1091;
    *(uint64_t*)0x7fff001fefd8 = v15734;

    // 0x14140718d: mov qword ptr [rsi - 0x28], 0xeacf907
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0xe;
    *(uint8_t*)0x7fff001fefd2 = 0xac;
    *(uint8_t*)0x7fff001fefd1 = 0xf9;
    *(uint64_t*)0x7fff001fefd0 = 0xeacf907;

    // 0x141407199: test r11, r11
    *(bytes<0>*)<sym> = v15738;

    // 0x1414071a8: mov qword ptr [r9 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v15808;

    // 0x1414071b5: cmp rax, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1414071cb: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414071e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x40;
    *(uint8_t*)0x7fff001fedb1 = 0xcf;
    *(uint64_t*)0x7fff001fedb0 = v15864;

    // 0x141407226: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140723f: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141407246: test bl, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14140725b: mov qword ptr [rbx], r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x14;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v15954;

    // 0x14140725e: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v15939;

    // 0x141407262: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedff = t1092;
    *(uint8_t*)0x7fff001fedfe = t1093;
    *(uint8_t*)0x7fff001fedfd = t1094;
    *(uint8_t*)0x7fff001fedfc = t1095;
    *(uint8_t*)0x7fff001fedfb = t1096;
    *(uint8_t*)0x7fff001fedfa = t1097;
    *(uint8_t*)0x7fff001fedf9 = t1098;
    *(uint64_t*)0x7fff001fedf8 = v15917;

    // 0x141407267: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0xff;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0xff;
    *(uint8_t*)0x7fff001fee1a = 0xff;
    *(uint8_t*)0x7fff001fee19 = 0xff;
    *(uint64_t*)0x7fff001fee18 = v15919;

    // 0x14140726c: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001fee57 = 0x9b;
    *(uint8_t*)0x7fff001fee56 = 0xeb;
    *(uint8_t*)0x7fff001fee55 = 0xd0;
    *(uint8_t*)0x7fff001fee54 = 0x45;
    *(uint8_t*)0x7fff001fee53 = 0xfc;
    *(uint8_t*)0x7fff001fee52 = 0x4b;
    *(uint8_t*)0x7fff001fee51 = 0xc3;
    *(uint64_t*)0x7fff001fee50 = v15921;

    // 0x141407278: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x7f;
    *(uint8_t*)0x7fff001fee74 = 0xff;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x1f;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v16017;

    // 0x141407280: mov qword ptr [r12 + 0xe0], rcx
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v15923;

    // 0x141407288: mov qword ptr [r12 + 0xe8], r15
    *(uint8_t*)0x7fff001feebf = 0x14;
    *(uint8_t*)0x7fff001feebe = 0x5d;
    *(uint8_t*)0x7fff001feebd = 0xd6;
    *(uint8_t*)0x7fff001feebc = 0xea;
    *(uint8_t*)0x7fff001feebb = 0x56;
    *(uint8_t*)0x7fff001feeba = 0x2b;
    *(uint8_t*)0x7fff001feeb9 = 0x51;
    *(uint64_t*)0x7fff001feeb8 = v15858;

    // 0x141407290: mov qword ptr [r12 + 0x148], r14
    *(uint8_t*)0x7fff001fef1f = t1099;
    *(uint8_t*)0x7fff001fef1e = t1100;
    *(uint8_t*)0x7fff001fef1d = t1101;
    *(uint8_t*)0x7fff001fef1c = t1102;
    *(uint8_t*)0x7fff001fef1b = t1103;
    *(uint8_t*)0x7fff001fef1a = t1104;
    *(uint8_t*)0x7fff001fef19 = t1105;
    *(uint64_t*)0x7fff001fef18 = v15889;

    // 0x141407298: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef27 = t1106;
    *(uint8_t*)0x7fff001fef26 = t1107;
    *(uint8_t*)0x7fff001fef25 = t1108;
    *(uint8_t*)0x7fff001fef24 = t1109;
    *(uint8_t*)0x7fff001fef23 = t1110;
    *(uint8_t*)0x7fff001fef22 = t1111;
    *(uint8_t*)0x7fff001fef21 = t1112;
    *(uint64_t*)0x7fff001fef20 = v15893;

    // 0x1414072a0: mov qword ptr [r12 + 0x168], r10
    *(uint64_t*)0x7fff001fef38 = v15897;

    // 0x14040cf86: call 0x14038d3d8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x40;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = 0x14040cf8b;

    // 0x14040cf93: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x40;
    *(uint8_t*)0x7fff001fef89 = 0xcf;
    *(uint64_t*)0x7fff001fef88 = 0x14040cf97;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0xff;
    *(uint8_t*)0x7fff001fef84 = 0xff;
    *(uint8_t*)0x7fff001fef83 = 0xff;
    *(uint8_t*)0x7fff001fef82 = 0xff;
    *(uint8_t*)0x7fff001fef81 = 0xff;
    *(uint64_t*)0x7fff001fef80 = v16131;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef7f = 0x9b;
    *(uint8_t*)0x7fff001fef7e = 0xeb;
    *(uint8_t*)0x7fff001fef7d = 0xd0;
    *(uint8_t*)0x7fff001fef7c = 0x45;
    *(uint8_t*)0x7fff001fef7b = 0xfc;
    *(uint8_t*)0x7fff001fef7a = 0x4b;
    *(uint8_t*)0x7fff001fef79 = 0xc3;
    *(uint64_t*)0x7fff001fef78 = v16139;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef77 = t1113;
    *(uint8_t*)0x7fff001fef76 = t1114;
    *(uint8_t*)0x7fff001fef75 = t1115;
    *(uint8_t*)0x7fff001fef74 = t1116;
    *(uint8_t*)0x7fff001fef73 = t1117;
    *(uint8_t*)0x7fff001fef72 = t1118;
    *(uint8_t*)0x7fff001fef71 = t1119;
    *(uint64_t*)0x7fff001fef70 = v16171;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef6f = t1120;
    *(uint8_t*)0x7fff001fef6e = t1121;
    *(uint8_t*)0x7fff001fef6d = t1122;
    *(uint8_t*)0x7fff001fef6c = t1123;
    *(uint8_t*)0x7fff001fef6b = t1124;
    *(uint8_t*)0x7fff001fef6a = t1125;
    *(uint8_t*)0x7fff001fef69 = t1126;
    *(uint64_t*)0x7fff001fef68 = v16169;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x15;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = 0x14015000c;

    // 0x5afa2cb3c6c3f6e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
