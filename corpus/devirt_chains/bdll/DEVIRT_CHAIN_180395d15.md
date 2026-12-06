# Devirtualized pseudocode — chain bdll_180395d15

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180395d15` |
| seed | `0xed7c97fffb3681fc` |
| insns_emulated | `3141` |
| expected_insns | `3080` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803d72f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2761 |
| raw mem_writes | 3120 |
| stmts after lifting | 5881 |
| constant-only writes before fold | 3387 |
| constant-only writes after fold  | 3387 |
| byte-stores coalesced | 323 |
| stmts killed by DCE | 2368 |
| CSE duplicate RHS avoided | 27 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff1c0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3171 >> 0x27)
    t2 = (0x18 + v2805)
    t3 = (v3180 & v3182)
    t4 = zext<?>(v3199)
    t5 = (v3200 << 0x27)
    t6 = (v3208 | v3184)
    t7 = (v3424 - v3255)
    t8 = (v3580 - v3255)
    t9 = (v3576 + v3255)
   t10 = (v3582 - v3576)
   t11 = (v4937 + v4935)
   t12 = (v4937 >> 0x21)
   t13 = (v4939 & v4832)
   t14 = zext<?>(v4963)
   t15 = (v4964 << 0x21)
   t16 = (v4972 | v4948)
   t17 = (v4986 - v4979)
   t18 = (v4979 - v4907)
   t19 = (v5004 + v4996)
   t20 = zext<?>(v5699)
   t21 = zext<?>(v5702)
   t22 = (v5703 + v5703)
   t23 = (v5697 + v5718)
   t24 = (v5720 - v5710)
   t25 = (v5749 & v4832)
   t26 = (v5722 & v4832)
   t27 = (v5765 >> 0x21)
   t28 = (v5774 >> 0x20)
   t29 = zext<?>(v5785)
   t30 = zext<?>(v5788)
   t31 = zext<?>(v5804)
   t32 = zext<?>(v5807)
   t33 = (v5724 & v4832)
   t34 = zext<?>(v5831)
   t35 = zext<?>(v5840)
   t36 = (v5841 << 0x21)
   t37 = (v5849 | v5816)
   t38 = zext<?>(v5928)
   t39 = zext<?>(v5931)
   t40 = (v5932 + v5932)
   t41 = (v5926 + v5776)
   t42 = (v5947 - v5939)
   t43 = (v5959 >> 0x20)
   t44 = zext<?>(v5968)
   t45 = (v5949 & v5993)
   t46 = (v5926 >> 0x21)
   t47 = zext<?>(v6017)
   t48 = (v5951 & v5993)
   t49 = zext<?>(v6041)
   t50 = (v6042 << 0x21)
   t51 = (v6050 | v6026)
   t52 = concat(extract<63:8>(v7021), 0x0)
   t53 = (v7716 * v7718)
   t54 = (v7736 - v7732)
   t55 = (v7752 + v7762)
   t56 = (v7774 * v7776)
   t57 = (v7964 * v7966)
   t58 = (v7984 - v7980)
   t59 = (v8000 + v8008)
   t60 = (v8223 * v8225)
   t61 = (v8347 - v8335)
   t62 = (v8395 + v8405)
   t63 = (v8564 * v8566)
   t64 = (v8578 * v8576)
   t65 = (v8580 + v8568)
   t66 = (v8592 * v8576)
   t67 = (v8600 * v8566)
   t68 = (v8566 * v8598)
   t69 = (v8602 + v8594)
   t70 = (v8606 + v8594)
   t71 = (v8626 * v8628)
   t72 = (v8634 * v8628)
   t73 = (v8630 + v8618)
   t74 = (v8636 + v8618)
   t75 = (v8640 - v8660)
   t76 = (v8648 - v8660)
   t77 = (v8584 + v8684)
   t78 = (v8610 - v8684)
   t79 = (v8736 + v8720)
   t80 = -(v8767)
   t81 = (v8767 + v8779)
   t82 = (v8783 - v8779)
   t83 = (v8769 - v8811)
   t84 = -(v8839)
   t85 = (v8847 + v8863)
   t86 = (v9011 * v9007)
   t87 = (v9013 - v9025)
   t88 = (v9073 * v9009)
   t89 = (v9079 * v9009)
   t90 = (v9075 + v9057)
   t91 = (v9086 - v9057)
   t92 = (v9126 + v9110)
   t93 = (v10883 ^ v10879)
   t94 = (v10885 * v10879)
   t95 = (v10896 >> 0x3c)
   t96 = (v10905 >> 0x20)
   t97 = (v10907 >> (zext<64>(extract<7:0>(v10898)) & 0x3f))
   t98 = (v10914 ^ v10892)
   t99 = (v10932 ^ v10930)
  t100 = (v10934 * v10930)
  t101 = (v10945 >> 0x3c)
  t102 = (v10954 >> 0x20)
  t103 = (v10956 >> (zext<64>(extract<7:0>(v10947)) & 0x3f))
  t104 = (v10928 * v10879)
  t105 = (v10963 ^ v10941)
  t106 = (v10974 * v10930)
  t107 = (v10987 ^ v10985)
  t108 = (v10989 * v10985)
  t109 = (v11000 >> 0x3c)
  t110 = (v11009 >> 0x20)
  t111 = (v11011 >> (zext<64>(extract<7:0>(v11002)) & 0x3f))
  t112 = (v11018 ^ v10996)
  t113 = (v11025 * v10985)
  t114 = (v11032 ^ v10981)
  t115 = (v11043 ^ v11036)
  t116 = (v11065 ^ v11063)
  t117 = (v11067 * v11063)
  t118 = (v11078 >> 0x3c)
  t119 = (v11087 >> 0x20)
  t120 = (v11089 >> (zext<64>(extract<7:0>(v11080)) & 0x3f))
  t121 = (v11096 ^ v11074)
  t122 = (v11103 * v11063)
  t123 = (v10970 ^ v10981)
  t124 = (v11231 - v11213)
  t125 = (v11110 ^ v10981)
  t126 = (v11283 ^ v11276)
  t127 = concat(0x0, ((v11297 == 1) ? 0x1 : 0x0))
  t128 = (v10881 ^ v11312)
  t129 = (v11314 * v11312)
  t130 = (v11325 >> 0x3c)
  t131 = (v11334 >> 0x20)
  t132 = (v11336 >> (zext<64>(extract<7:0>(v11327)) & 0x3f))
  t133 = (v11343 ^ v11321)
  t134 = (v11350 * v11312)
  t135 = (v11357 ^ v10981)
  t136 = (v11368 ^ v11361)
  t137 = (v11292 | v11045)
  t138 = (v11388 | v11370)
  t139 = concat(0x0, ((v11407 == 0) ? 0x1 : 0x0))
  t140 = (v11409 | v11258)
  t141 = (v11233 * v11598)
  t142 = (v11616 + v11213)
  t143 = (v11786 - v11793)
  t144 = (v11809 + v11801)
  t145 = (v11961 - v11865)
  t146 = (v12264 - v11865)
  t147 = (v12266 - v11988)
  t148 = (v12295 + v12274)
  t149 = (v12309 ^ v12305)
  t150 = (v12311 * v12305)
  t151 = (v12322 >> 0x3c)
  t152 = (v12331 >> 0x20)
  t153 = (v12333 >> (zext<64>(extract<7:0>(v12324)) & 0x3f))
  t154 = (v12340 ^ v12318)
  t155 = (v12356 ^ v12354)
  t156 = (v12358 * v12354)
  t157 = (v12369 >> 0x3c)
  t158 = (v12378 >> 0x20)
  t159 = (v12380 >> (zext<64>(extract<7:0>(v12371)) & 0x3f))
  t160 = (v12347 * v12305)
  t161 = (v12387 ^ v12365)
  t162 = (v12398 * v12354)
  t163 = (v12422 + v11865)
  t164 = (v12438 - v12430)
  t165 = (v12394 ^ v12405)
  t166 = (v12488 ^ v12486)
  t167 = (v12490 * v12486)
  t168 = (v12501 >> 0x3c)
  t169 = (v12510 >> 0x20)
  t170 = (v12512 >> (zext<64>(extract<7:0>(v12503)) & 0x3f))
  t171 = (v12519 ^ v12497)
  t172 = (v12526 * v12486)
  t173 = (v12533 ^ v12405)
  t174 = (v12560 ^ v12558)
  t175 = (v12564 * v12558)
  t176 = (v12575 >> 0x3c)
  t177 = (v12584 >> 0x20)
  t178 = (v12586 >> (zext<64>(extract<7:0>(v12577)) & 0x3f))
  t179 = (v12593 ^ v12571)
  t180 = (v12600 * v12558)
  t181 = (v12607 ^ v12405)
  t182 = concat(extract<63:8>(v12571), ((v12626 == 1) ? 0x1 : 0x0))
  t183 = (v12562 ^ v12665)
  t184 = (v12667 * v12665)
  t185 = (v12678 >> 0x3c)
  t186 = (v12687 >> 0x20)
  t187 = (v12689 >> (zext<64>(extract<7:0>(v12680)) & 0x3f))
  t188 = (v12696 ^ v12674)
  t189 = (v12703 * v12665)
  t190 = (v12710 ^ v12405)
  t191 = (v12721 - v11865)
  t192 = (v12723 - v11988)
  t193 = (v12755 + v12747)
  t194 = (v12430 + v9563)
  t195 = (v12781 + v12773)
  t196 = concat(extract<63:8>(v12747), ((v12552 == 1) ? 0x1 : 0x0))
  t197 = concat(extract<63:8>(v12747), (((v12552 == 1) ? 0x1 : 0x0) & ((v12480 == 1) ? 0x1 : 0x0)))
  t198 = concat(extract<63:8>(v12747), ((((v12552 == 1) ? 0x1 : 0x0) & ((v12480 == 1) ? 0x1 : 0x0)) & ((v12626 == 1) ? 0x1 : 0x0)))
  t199 = zext<?>(v12808)
  t200 = concat(extract<63:8>(v12835), 0x0)
  t201 = zext<?>(v12865)
  t202 = concat(extract<63:8>(v12866), 0x1)
  t203 = concat(extract<63:8>(v12866), 0x0)
  t204 = (v12987 * v9747)
  t205 = (v13018 * v9773)
  t206 = (v13103 * v13105)
  t207 = (v13211 * v9812)
  t208 = concat(extract<63:8>(v13432), ((v12480 == 1) ? 0x1 : 0x0))
  t209 = concat(extract<63:8>(v13432), (((v12480 == 1) ? 0x1 : 0x0) & ((v12626 == 1) ? 0x1 : 0x0)))
  t210 = concat(extract<63:8>(v13432), ((((v12480 == 1) ? 0x1 : 0x0) & ((v12626 == 1) ? 0x1 : 0x0)) & ((v12552 == 1) ? 0x1 : 0x0)))
  t211 = zext<?>(v13520)
  t212 = zext<?>(v13523)
  t213 = concat(extract<63:8>(v13432), 0x1)
  t214 = (v13866 + v13862)
  t215 = (v13904 - v13914)
  t216 = (v13946 + v11213)
  t217 = (v13963 | v11045)
  t218 = concat(0x0, ((v13970 == 1) ? 0x1 : 0x0))
  t219 = zext<?>(v14174)
  t220 = (v14175 * v13948)
  t221 = (v14186 - v14182)
  t222 = (v14196 + v14182)
  t223 = -(v14218)
  t224 = (v14228 - v14230)
  t225 = (v14210 + v14232)
  t226 = (v14220 - v14248)
  t227 = (v14262 + v14254)
  t228 = (v12714 - v14200)
  t229 = (v14276 - v14248)
  t230 = (v14300 + v14292)
  t231 = (v14200 + v14230)
  t232 = (v14310 + v14248)
  t233 = (v14334 + v14326)
  t234 = (v14454 * v14456)
  t235 = (v14462 * v14456)
  t236 = (v14468 + v14464)
  t237 = (v14490 + v14482)
  t238 = (v14482 - v14500)
  t239 = (v14512 + v14504)
  t240 = (v14534 + v14526)
  t241 = (v14458 + v14415)
  t242 = (v14556 + v14500)
  t243 = (v14588 + v14580)
  t244 = (v14590 + v13972)
  t245 = zext<?>(v14644)
  t246 = zext<?>(v15035)
  t247 = zext<?>(v15096)
  t248 = zext<?>(v15157)
  t249 = zext<?>(v15188)
  t250 = zext<?>(v15309)
  t251 = zext<?>(v15400)
  t252 = (v15453 + v15451)
  t253 = (v15474 + v15451)
  t254 = (v15455 + 0x17fffb669)
  t255 = (v15503 + v15495)
  t256 = (v15543 ^ v15541)
  t257 = (v15554 - v15545)
  t258 = (v15583 + v15573)
  t259 = concat(0x0, (((~(v15604) & ~(v15608)) == 1) ? 0x1 : 0x0))
  t260 = zext<?>(v15612)
  t261 = concat(0x0, (((~(v15633) & ~(v15637)) == 1) ? 0x1 : 0x0))
  t262 = concat(0x0, ((v15645 == 1) ? 0x1 : 0x0))
  t263 = concat(0x0, (((v15645 == 1) ? 0x1 : 0x0) | (((~(v15604) & ~(v15608)) == 1) ? 0x1 : 0x0)))
  t264 = zext<?>(v15674)
  t265 = (v15585 * v15675)
  t266 = (v15692 + v15688)
  t267 = concat(0x0, (((~(v16034) & ~(v16038)) == 1) ? 0x1 : 0x0))
  t268 = zext<?>(v16357)
  t269 = zext<?>(v16360)
  t270 = zext<?>(v16700)
  t271 = concat(extract<63:8>(v16701), (extract<7:0>(v16698) & (((~(v15633) & ~(v15637)) == 1) ? 0x1 : 0x0)))
  t272 = (v16732 ^ v16730)
  t273 = (v16736 * v16730)
  t274 = (v16747 >> 0x3c)
  t275 = (v16756 >> 0x20)
  t276 = (v16758 >> (zext<64>(extract<7:0>(v16749)) & 0x3f))
  t277 = (v16765 ^ v16743)
  t278 = (v16790 * v16730)
  t279 = (v16805 ^ v16803)
  t280 = (v16809 * v16803)
  t281 = (v16820 >> 0x3c)
  t282 = (v16829 >> 0x20)
  t283 = (v16831 >> (zext<64>(extract<7:0>(v16822)) & 0x3f))
  t284 = (v16838 ^ v16816)
  t285 = (v16845 * v16803)
  t286 = zext<?>(v16856)
  t287 = concat(extract<63:8>(v16859), ((((~(v15604) & ~(v15608)) == 1) ? 0x1 : 0x0) & extract<7:0>(v16698)))
  t288 = (v16852 ^ v16801)
  t289 = concat(extract<63:8>(v16734), ((v16894 == 1) ? 0x1 : 0x0))
  t290 = (v16904 ^ v16902)
  t291 = (v16917 * v16902)
  t292 = (v16928 >> 0x3c)
  t293 = (v16937 >> 0x20)
  t294 = (v16939 >> (zext<64>(extract<7:0>(v16930)) & 0x3f))
  t295 = (v16946 ^ v16924)
  t296 = (v16953 * v16902)
  t297 = (v16960 ^ v16801)
  t298 = concat(extract<63:8>(v16801), ((v16992 == 1) ? 0x1 : 0x0))
  t299 = (v17002 ^ v17000)
  t300 = (v17004 * v17000)
  t301 = (v17015 >> 0x3c)
  t302 = (v17024 >> 0x20)
  t303 = (v17026 >> (zext<64>(extract<7:0>(v17017)) & 0x3f))
  t304 = (v17033 ^ v17011)
  t305 = (v17040 * v17000)
  t306 = (v17047 ^ v16971)
  t307 = concat(extract<63:8>(v17017), ((v17066 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v17074)
  t309 = concat(extract<63:8>(v17075), (((v16992 == 1) ? 0x1 : 0x0) & ((v16894 == 1) ? 0x1 : 0x0)))
  t310 = concat(extract<63:8>(v17075), ((((v16992 == 1) ? 0x1 : 0x0) & ((v16894 == 1) ? 0x1 : 0x0)) & ((v17066 == 1) ? 0x1 : 0x0)))
  t311 = zext<?>(v17092)
  t312 = zext<?>(v17095)
  t313 = zext<?>(v17115)
  t314 = (v17096 | v17116)
  t315 = zext<?>(v17157)
  t316 = (v17149 | v17158)
  t317 = (v17171 | v17129)
  t318 = (v17199 * v17192)
  t319 = (v17216 + v17201)
  t320 = (v17228 * v17192)
  t321 = (v17234 + v17230)
  t322 = (v17246 ^ v16698)
  t323 = (v17257 - v17248)
  t324 = (v17267 + v17259)
  t325 = (v17269 * v17277)
  t326 = (v17283 + v17279)
  t327 = (v17226 * 0x7fff001ff000)
  t328 = (v17538 * v17277)
  t329 = (v17614 * v17546)
  t330 = (v17656 ^ v17658)
  t331 = (v17255 - v17660)
  t332 = (v17675 + v17667)
  t333 = (v17677 * v17546)
  t334 = (v17691 + v17685)
  t335 = (v17875 * v16361)
  t336 = (v17866 - v17887)
  t337 = (v17903 + v17895)
  t338 = (v17983 - v17917)
  t339 = (v17985 * v17158)
  t340 = (v17976 - v17917)
  t341 = (v17997 - v17993)
  t342 = (v18017 ^ v18013)
  t343 = (v18019 * v18013)
  t344 = (v18030 >> 0x3c)
  t345 = (v18039 >> 0x20)
  t346 = (v18041 >> (zext<64>(extract<7:0>(v18032)) & 0x3f))
  t347 = (v18055 + v18005)
  t348 = (v18048 ^ v18026)
  t349 = (v18065 * v18013)
  t350 = (v18072 ^ v16801)
  t351 = (v18089 + v17917)
  t352 = (v18099 - v17917)
  t353 = (v18101 - v17993)
  t354 = (v18125 - v18091)
  t355 = (v18127 * v17116)
  t356 = (v18117 - v18135)
  t357 = (v18147 + v18139)
  t358 = (v18091 + v17392)
  t359 = (v18157 + v18135)
  t360 = (v18173 + v18165)
  t361 = (v18149 * v17096)
  t362 = (v18175 + v18183)
  t363 = zext<?>(v18223)
  t364 = concat(extract<63:8>(v18224), (extract<7:0>(v17658) ^ 0x1))
  t365 = (v18263 - v18256)
  t366 = zext<?>(v18274)
  t367 = zext<?>(v18279)
  t368 = (v18280 | v15653)
  t369 = (v18296 | v18303)
  t370 = (v18312 * v18305)
  t371 = (v18314 + v18256)
  t372 = (v18015 - v18328)
  t373 = (v18330 * v18305)
  t374 = (v18342 + v18328)
  t375 = (v18328 - v18361)
  t376 = concat(extract<63:8>(v18338), ((v17805 == 1) ? 0x1 : 0x0))
  t377 = concat(extract<63:8>(v18371), (v18273 | ((v17805 == 1) ? 0x1 : 0x0)))
  t378 = concat(0x9f79fffffb7fff, (0x1 | ((v17805 == 1) ? 0x1 : 0x0)))
  t379 = concat(0x9f79fffffb7fff, ((0x1 | ((v17805 == 1) ? 0x1 : 0x0)) & (v18273 | ((v17805 == 1) ? 0x1 : 0x0))))
  t380 = (v18442 | v18303)
  t381 = zext<?>(v18457)
  t382 = (v18449 | v18458)
  t383 = (v18460 * v18363)
  t384 = (v18467 + v18361)
  t385 = (v18490 * v17192)
  t386 = (v18496 + v18492)
  t387 = concat(extract<63:8>(v18547), ((v17066 == 1) ? 0x1 : 0x0))
  t388 = concat(extract<63:8>(v18547), (((v17066 == 1) ? 0x1 : 0x0) & ((v16992 == 1) ? 0x1 : 0x0)))
  t389 = concat(extract<63:8>(v18547), ((((v17066 == 1) ? 0x1 : 0x0) & ((v16992 == 1) ? 0x1 : 0x0)) & ((v16894 == 1) ? 0x1 : 0x0)))
  t390 = zext<?>(v18577)
  t391 = zext<?>(v18580)
  t392 = concat(extract<63:8>(v18275), (v18273 | v15663))
  t393 = concat(extract<63:8>(v18595), (v17114 | (v18273 | v15663)))
  t394 = zext<?>(v18605)
  t395 = zext<?>(v18608)
  t396 = (v18616 | v18581)
  t397 = (v18783 ^ v16698)
  t398 = (v18785 - v18800)
  t399 = (v18816 + v18808)
  t400 = (v18826 + v18800)
  t401 = (v18818 * v18303)
  t402 = (v18828 + v18836)
  t403 = (v18859 + v18076)
  t404 = (v18861 * v17096)
  t405 = (v18875 + v18873)
  t406 = (v18885 + v18877)
  t407 = (v18887 + v18869)
  t408 = (v18939 * v18924)
  t409 = -(v18947)
  t410 = (v18959 + v18951)
  t411 = (v18961 * v18438)
  t412 = (v18951 - v18969)
  t413 = (v18981 + v18973)
  t414 = (v19003 + v18995)
  t415 = (v19005 * v18303)
  t416 = (v19017 + v18947)
  t417 = (v19025 + v18969)
  t418 = (v19041 + v19013)
  t419 = (v19057 + v19049)
  t420 = (v19059 + v18187)
  t421 = extract<63:56>(v2059)
  t422 = extract<55:48>(v2059)
  t423 = extract<47:40>(v2059)
  t424 = extract<39:32>(v2059)
  t425 = extract<31:24>(v2059)
  t426 = extract<23:16>(v2059)
  t427 = extract<15:8>(v2059)
  t428 = extract<63:56>(v2050)
  t429 = extract<55:48>(v2050)
  t430 = extract<47:40>(v2050)
  t431 = extract<39:32>(v2050)
  t432 = extract<31:24>(v2050)
  t433 = extract<23:16>(v2050)
  t434 = extract<15:8>(v2050)
  t435 = extract<63:56>(v2056)
  t436 = extract<55:48>(v2056)
  t437 = extract<47:40>(v2056)
  t438 = extract<39:32>(v2056)
  t439 = extract<31:24>(v2056)
  t440 = extract<23:16>(v2056)
  t441 = extract<15:8>(v2056)
  t442 = extract<63:56>(v2048)
  t443 = extract<55:48>(v2048)
  t444 = extract<47:40>(v2048)
  t445 = extract<39:32>(v2048)
  t446 = extract<31:24>(v2048)
  t447 = extract<23:16>(v2048)
  t448 = extract<15:8>(v2048)
  t449 = extract<63:56>(v2049)
  t450 = extract<55:48>(v2049)
  t451 = extract<47:40>(v2049)
  t452 = extract<39:32>(v2049)
  t453 = extract<31:24>(v2049)
  t454 = extract<23:16>(v2049)
  t455 = extract<15:8>(v2049)
  t456 = extract<63:56>(v2055)
  t457 = extract<55:48>(v2055)
  t458 = extract<47:40>(v2055)
  t459 = extract<39:32>(v2055)
  t460 = extract<31:24>(v2055)
  t461 = extract<23:16>(v2055)
  t462 = extract<15:8>(v2055)
  t463 = extract<63:56>(v2054)
  t464 = extract<55:48>(v2054)
  t465 = extract<47:40>(v2054)
  t466 = extract<39:32>(v2054)
  t467 = extract<31:24>(v2054)
  t468 = extract<23:16>(v2054)
  t469 = extract<15:8>(v2054)
  t470 = extract<63:56>(v2051)
  t471 = extract<55:48>(v2051)
  t472 = extract<47:40>(v2051)
  t473 = extract<39:32>(v2051)
  t474 = extract<31:24>(v2051)
  t475 = extract<23:16>(v2051)
  t476 = extract<15:8>(v2051)
  t477 = extract<63:56>(v2247)
  t478 = extract<55:48>(v2247)
  t479 = extract<47:40>(v2247)
  t480 = extract<39:32>(v2247)
  t481 = extract<31:24>(v2247)
  t482 = extract<23:16>(v2247)
  t483 = extract<15:8>(v2247)
  t484 = extract<63:56>(v2058)
  t485 = extract<55:48>(v2058)
  t486 = extract<47:40>(v2058)
  t487 = extract<39:32>(v2058)
  t488 = extract<31:24>(v2058)
  t489 = extract<23:16>(v2058)
  t490 = extract<15:8>(v2058)
  t491 = extract<63:56>(v2053)
  t492 = extract<55:48>(v2053)
  t493 = extract<47:40>(v2053)
  t494 = extract<39:32>(v2053)
  t495 = extract<31:24>(v2053)
  t496 = extract<23:16>(v2053)
  t497 = extract<15:8>(v2053)
  t498 = extract<63:56>(v2057)
  t499 = extract<55:48>(v2057)
  t500 = extract<47:40>(v2057)
  t501 = extract<39:32>(v2057)
  t502 = extract<31:24>(v2057)
  t503 = extract<23:16>(v2057)
  t504 = extract<15:8>(v2057)
  t505 = extract<63:56>(v2807)
  t506 = extract<55:48>(v2807)
  t507 = extract<47:40>(v2807)
  t508 = extract<39:32>(v2807)
  t509 = extract<31:24>(v2807)
  t510 = extract<23:16>(v2807)
  t511 = extract<15:8>(v2807)
  t512 = extract<63:56>(v2910)
  t513 = extract<55:48>(v2910)
  t514 = extract<47:40>(v2910)
  t515 = extract<39:32>(v2910)
  t516 = extract<31:24>(v2910)
  t517 = extract<23:16>(v2910)
  t518 = extract<15:8>(v2910)
  t519 = extract<63:56>(v2954)
  t520 = extract<55:48>(v2954)
  t521 = extract<47:40>(v2954)
  t522 = extract<39:32>(v2954)
  t523 = extract<31:24>(v2954)
  t524 = extract<23:16>(v2954)
  t525 = extract<15:8>(v2954)
  t526 = extract<63:56>(v2967)
  t527 = extract<55:48>(v2967)
  t528 = extract<47:40>(v2967)
  t529 = extract<39:32>(v2967)
  t530 = extract<31:24>(v2967)
  t531 = extract<23:16>(v2967)
  t532 = extract<15:8>(v2967)
  t533 = extract<63:56>(v2980)
  t534 = extract<55:48>(v2980)
  t535 = extract<47:40>(v2980)
  t536 = extract<39:32>(v2980)
  t537 = extract<31:24>(v2980)
  t538 = extract<23:16>(v2980)
  t539 = extract<15:8>(v2980)
  t540 = extract<63:56>(v2993)
  t541 = extract<55:48>(v2993)
  t542 = extract<47:40>(v2993)
  t543 = extract<39:32>(v2993)
  t544 = extract<31:24>(v2993)
  t545 = extract<23:16>(v2993)
  t546 = extract<15:8>(v2993)
  t547 = extract<63:56>(v3019)
  t548 = extract<55:48>(v3019)
  t549 = extract<47:40>(v3019)
  t550 = extract<39:32>(v3019)
  t551 = extract<31:24>(v3019)
  t552 = extract<23:16>(v3019)
  t553 = extract<15:8>(v3019)
  t554 = extract<63:56>(v3032)
  t555 = extract<55:48>(v3032)
  t556 = extract<47:40>(v3032)
  t557 = extract<39:32>(v3032)
  t558 = extract<31:24>(v3032)
  t559 = extract<23:16>(v3032)
  t560 = extract<15:8>(v3032)
  t561 = extract<63:56>(v3058)
  t562 = extract<55:48>(v3058)
  t563 = extract<47:40>(v3058)
  t564 = extract<39:32>(v3058)
  t565 = extract<31:24>(v3058)
  t566 = extract<23:16>(v3058)
  t567 = extract<15:8>(v3058)
  t568 = extract<63:56>(v2805)
  t569 = extract<55:48>(v2805)
  t570 = extract<47:40>(v2805)
  t571 = extract<39:32>(v2805)
  t572 = extract<31:24>(v2805)
  t573 = extract<23:16>(v2805)
  t574 = extract<15:8>(v2805)
  t575 = (v3184 - 0x18)
  t576 = (extract<31:0>(v3173) + zext<?>(v3193))
  t577 = (v4948 - v4935)
  t578 = (extract<31:0>(v4941) + zext<?>(v4957))
  t579 = extract<31:0>(v5697)
  t580 = (v5699 & 0xb6c4385)
  t581 = extract<31:0>(v5778)
  t582 = (v5785 & 0x5f1a29b)
  t583 = (v5758 - v5718)
  t584 = extract<31:0>(v5767)
  t585 = (v5804 + zext<?>(v5798))
  t586 = (v5758 - v5816)
  t587 = (v5807 - (v5788 + zext<?>(v5825)))
  t588 = (v5831 + 0x2f8d14d)
  t589 = extract<31:0>(v5926)
  t590 = (v5928 & extract<31:0>(v5776))
  t591 = (extract<31:0>(v5961) & extract<31:0>(v5778))
  t592 = (v5995 - v5751)
  t593 = ((extract<31:0>(v6002) + extract<31:0>(v5767)) + zext<?>(v6011))
  t594 = (v5995 - v6026)
  t595 = (v6017 - (v5968 + zext<?>(v6035)))
  t596 = extract<63:56>(v6057)
  t597 = extract<55:48>(v6057)
  t598 = extract<47:40>(v6057)
  t599 = extract<39:32>(v6057)
  t600 = extract<31:24>(v6057)
  t601 = extract<23:16>(v6057)
  t602 = extract<15:8>(v6057)
  t603 = extract<63:56>(v5856)
  t604 = extract<55:48>(v5856)
  t605 = extract<47:40>(v5856)
  t606 = extract<39:32>(v5856)
  t607 = extract<31:24>(v5856)
  t608 = extract<23:16>(v5856)
  t609 = extract<15:8>(v5856)
  t610 = extract<63:56>(v7021)
  t611 = extract<55:48>(v7021)
  t612 = extract<47:40>(v7021)
  t613 = extract<39:32>(v7021)
  t614 = extract<31:24>(v7021)
  t615 = extract<23:16>(v7021)
  t616 = extract<15:8>(v7021)
  t617 = extract<63:56>(v7091)
  t618 = extract<55:48>(v7091)
  t619 = extract<47:40>(v7091)
  t620 = extract<39:32>(v7091)
  t621 = extract<31:24>(v7091)
  t622 = extract<23:16>(v7091)
  t623 = extract<15:8>(v7091)
  t624 = extract<63:56>(v7766)
  t625 = extract<55:48>(v7766)
  t626 = extract<47:40>(v7766)
  t627 = extract<39:32>(v7766)
  t628 = extract<31:24>(v7766)
  t629 = extract<23:16>(v7766)
  t630 = extract<15:8>(v7766)
  t631 = extract<63:56>(v7864)
  t632 = extract<55:48>(v7864)
  t633 = extract<47:40>(v7864)
  t634 = extract<39:32>(v7864)
  t635 = extract<31:24>(v7864)
  t636 = extract<23:16>(v7864)
  t637 = extract<15:8>(v7864)
  t638 = extract<63:56>(v8012)
  t639 = extract<55:48>(v8012)
  t640 = extract<47:40>(v8012)
  t641 = extract<39:32>(v8012)
  t642 = extract<31:24>(v8012)
  t643 = extract<23:16>(v8012)
  t644 = extract<15:8>(v8012)
  t645 = extract<63:56>(v8188)
  t646 = extract<55:48>(v8188)
  t647 = extract<47:40>(v8188)
  t648 = extract<39:32>(v8188)
  t649 = extract<31:24>(v8188)
  t650 = extract<23:16>(v8188)
  t651 = extract<15:8>(v8188)
  t652 = extract<63:56>(v8409)
  t653 = extract<55:48>(v8409)
  t654 = extract<47:40>(v8409)
  t655 = extract<39:32>(v8409)
  t656 = extract<31:24>(v8409)
  t657 = extract<23:16>(v8409)
  t658 = extract<15:8>(v8409)
  t659 = extract<63:56>(v8493)
  t660 = extract<55:48>(v8493)
  t661 = extract<47:40>(v8493)
  t662 = extract<39:32>(v8493)
  t663 = extract<31:24>(v8493)
  t664 = extract<23:16>(v8493)
  t665 = extract<15:8>(v8493)
  t666 = extract<63:56>(v8740)
  t667 = extract<55:48>(v8740)
  t668 = extract<47:40>(v8740)
  t669 = extract<39:32>(v8740)
  t670 = extract<31:24>(v8740)
  t671 = extract<23:16>(v8740)
  t672 = extract<15:8>(v8740)
  t673 = extract<63:56>(v8867)
  t674 = extract<55:48>(v8867)
  t675 = extract<47:40>(v8867)
  t676 = extract<39:32>(v8867)
  t677 = extract<31:24>(v8867)
  t678 = extract<23:16>(v8867)
  t679 = extract<15:8>(v8867)
  t680 = extract<63:56>(v9130)
  t681 = extract<55:48>(v9130)
  t682 = extract<47:40>(v9130)
  t683 = extract<39:32>(v9130)
  t684 = extract<31:24>(v9130)
  t685 = extract<23:16>(v9130)
  t686 = extract<15:8>(v9130)
  t687 = extract<63:56>(v9536)
  t688 = extract<55:48>(v9536)
  t689 = extract<47:40>(v9536)
  t690 = extract<39:32>(v9536)
  t691 = extract<31:24>(v9536)
  t692 = extract<23:16>(v9536)
  t693 = extract<15:8>(v9536)
  t694 = extract<63:56>(v9734)
  t695 = extract<55:48>(v9734)
  t696 = extract<47:40>(v9734)
  t697 = extract<39:32>(v9734)
  t698 = extract<31:24>(v9734)
  t699 = extract<23:16>(v9734)
  t700 = extract<15:8>(v9734)
  t701 = extract<63:56>(v9747)
  t702 = extract<55:48>(v9747)
  t703 = extract<47:40>(v9747)
  t704 = extract<39:32>(v9747)
  t705 = extract<31:24>(v9747)
  t706 = extract<23:16>(v9747)
  t707 = extract<15:8>(v9747)
  t708 = extract<63:56>(v9773)
  t709 = extract<55:48>(v9773)
  t710 = extract<47:40>(v9773)
  t711 = extract<39:32>(v9773)
  t712 = extract<31:24>(v9773)
  t713 = extract<23:16>(v9773)
  t714 = extract<15:8>(v9773)
  t715 = extract<63:56>(v9786)
  t716 = extract<55:48>(v9786)
  t717 = extract<47:40>(v9786)
  t718 = extract<39:32>(v9786)
  t719 = extract<31:24>(v9786)
  t720 = extract<23:16>(v9786)
  t721 = extract<15:8>(v9786)
  t722 = extract<63:56>(v9799)
  t723 = extract<55:48>(v9799)
  t724 = extract<47:40>(v9799)
  t725 = extract<39:32>(v9799)
  t726 = extract<31:24>(v9799)
  t727 = extract<23:16>(v9799)
  t728 = extract<15:8>(v9799)
  t729 = extract<63:56>(v9812)
  t730 = extract<55:48>(v9812)
  t731 = extract<47:40>(v9812)
  t732 = extract<39:32>(v9812)
  t733 = extract<31:24>(v9812)
  t734 = extract<23:16>(v9812)
  t735 = extract<15:8>(v9812)
  t736 = extract<63:56>(v9825)
  t737 = extract<55:48>(v9825)
  t738 = extract<47:40>(v9825)
  t739 = extract<39:32>(v9825)
  t740 = extract<31:24>(v9825)
  t741 = extract<23:16>(v9825)
  t742 = extract<15:8>(v9825)
  t743 = extract<63:56>(v9851)
  t744 = extract<55:48>(v9851)
  t745 = extract<47:40>(v9851)
  t746 = extract<39:32>(v9851)
  t747 = extract<31:24>(v9851)
  t748 = extract<23:16>(v9851)
  t749 = extract<15:8>(v9851)
  t750 = extract<63:56>(v9864)
  t751 = extract<55:48>(v9864)
  t752 = extract<47:40>(v9864)
  t753 = extract<39:32>(v9864)
  t754 = extract<31:24>(v9864)
  t755 = extract<23:16>(v9864)
  t756 = extract<15:8>(v9864)
  t757 = extract<63:56>(v9916)
  t758 = extract<55:48>(v9916)
  t759 = extract<47:40>(v9916)
  t760 = extract<39:32>(v9916)
  t761 = extract<31:24>(v9916)
  t762 = extract<23:16>(v9916)
  t763 = extract<15:8>(v9916)
  t764 = extract<63:56>(v11045)
  t765 = extract<55:48>(v11045)
  t766 = extract<47:40>(v11045)
  t767 = extract<39:32>(v11045)
  t768 = extract<31:24>(v11045)
  t769 = extract<23:16>(v11045)
  t770 = extract<15:8>(v11045)
  t771 = extract<63:56>(v11213)
  t772 = extract<55:48>(v11213)
  t773 = extract<47:40>(v11213)
  t774 = extract<39:32>(v11213)
  t775 = extract<31:24>(v11213)
  t776 = extract<23:16>(v11213)
  t777 = extract<15:8>(v11213)
  t778 = extract<63:56>(v11370)
  t779 = extract<55:48>(v11370)
  t780 = extract<47:40>(v11370)
  t781 = extract<39:32>(v11370)
  t782 = extract<31:24>(v11370)
  t783 = extract<23:16>(v11370)
  t784 = extract<15:8>(v11370)
  t785 = extract<63:56>(v11598)
  t786 = extract<55:48>(v11598)
  t787 = extract<47:40>(v11598)
  t788 = extract<39:32>(v11598)
  t789 = extract<31:24>(v11598)
  t790 = extract<23:16>(v11598)
  t791 = extract<15:8>(v11598)
  t792 = extract<63:56>(v11988)
  t793 = extract<55:48>(v11988)
  t794 = extract<47:40>(v11988)
  t795 = extract<39:32>(v11988)
  t796 = extract<31:24>(v11988)
  t797 = extract<23:16>(v11988)
  t798 = extract<15:8>(v11988)
  t799 = (v12465 - v12472)
  t800 = ((v12480 == 1) ? 0x1 : 0x0)
  t801 = (v12537 - v12544)
  t802 = ((v12552 == 1) ? 0x1 : 0x0)
  t803 = (v12611 - v12618)
  t804 = ((((v12552 == 1) ? 0x1 : 0x0) & ((v12480 == 1) ? 0x1 : 0x0)) & ((v12626 == 1) ? 0x1 : 0x0))
  t805 = zext<?>(v12807)
  t806 = extract<63:56>(v12835)
  t807 = extract<55:48>(v12835)
  t808 = extract<47:40>(v12835)
  t809 = extract<39:32>(v12835)
  t810 = extract<31:24>(v12835)
  t811 = extract<23:16>(v12835)
  t812 = extract<15:8>(v12835)
  t813 = extract<31:0>(v12863)
  t814 = extract<63:56>(v12995)
  t815 = extract<55:48>(v12995)
  t816 = extract<47:40>(v12995)
  t817 = extract<39:32>(v12995)
  t818 = extract<31:24>(v12995)
  t819 = extract<23:16>(v12995)
  t820 = extract<15:8>(v12995)
  t821 = extract<63:56>(v13026)
  t822 = extract<55:48>(v13026)
  t823 = extract<47:40>(v13026)
  t824 = extract<39:32>(v13026)
  t825 = extract<31:24>(v13026)
  t826 = extract<23:16>(v13026)
  t827 = extract<15:8>(v13026)
  t828 = extract<63:56>(v13219)
  t829 = extract<55:48>(v13219)
  t830 = extract<47:40>(v13219)
  t831 = extract<39:32>(v13219)
  t832 = extract<31:24>(v13219)
  t833 = extract<23:16>(v13219)
  t834 = extract<15:8>(v13219)
  t835 = ((((v12480 == 1) ? 0x1 : 0x0) & ((v12626 == 1) ? 0x1 : 0x0)) & ((v12552 == 1) ? 0x1 : 0x0))
  t836 = zext<?>(v13519)
  t837 = (v13520 | 0x3698c60d)
  t838 = extract<63:56>(v13972)
  t839 = extract<55:48>(v13972)
  t840 = extract<47:40>(v13972)
  t841 = extract<39:32>(v13972)
  t842 = extract<31:24>(v13972)
  t843 = extract<23:16>(v13972)
  t844 = extract<15:8>(v13972)
  t845 = extract<63:56>(v13998)
  t846 = extract<55:48>(v13998)
  t847 = extract<47:40>(v13998)
  t848 = extract<39:32>(v13998)
  t849 = extract<31:24>(v13998)
  t850 = extract<23:16>(v13998)
  t851 = extract<15:8>(v13998)
  t852 = extract<63:56>(v14011)
  t853 = extract<55:48>(v14011)
  t854 = extract<47:40>(v14011)
  t855 = extract<39:32>(v14011)
  t856 = extract<31:24>(v14011)
  t857 = extract<23:16>(v14011)
  t858 = extract<15:8>(v14011)
  t859 = extract<63:56>(v13132)
  t860 = extract<55:48>(v13132)
  t861 = extract<47:40>(v13132)
  t862 = extract<39:32>(v13132)
  t863 = extract<31:24>(v13132)
  t864 = extract<23:16>(v13132)
  t865 = extract<15:8>(v13132)
  t866 = extract<63:56>(v14059)
  t867 = extract<55:48>(v14059)
  t868 = extract<47:40>(v14059)
  t869 = extract<39:32>(v14059)
  t870 = extract<31:24>(v14059)
  t871 = extract<23:16>(v14059)
  t872 = extract<15:8>(v14059)
  t873 = (extract<31:0>(v14172) & extract<31:0>(v14170))
  t874 = extract<63:56>(v14350)
  t875 = extract<55:48>(v14350)
  t876 = extract<47:40>(v14350)
  t877 = extract<39:32>(v14350)
  t878 = extract<31:24>(v14350)
  t879 = extract<23:16>(v14350)
  t880 = extract<15:8>(v14350)
  t881 = concat(v14359, v14360, v14361, v14362, v14363, v14364, v14365, v14366, v2663, v2664, v2665, v2666, v2667, v2668, v2669, v2670)
  t882 = concat(v14062, v14063, v14064, v14065, v14066, v14067, v14068, v14069, v14049, v14050, v14051, v14052, v14053, v14054, v14055, v14056)
  t883 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v14025, v14026, v14027, v14028, v14029, v14030, v14031, v14032)
  t884 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v14014, v14015, v14016, v14017, v14018, v14019, v14020, v14021)
  t885 = concat(v8097, v8098, v8099, v8100, v8101, v8102, v8103, v8104, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t886 = concat(v14001, v14002, v14003, v14004, v14005, v14006, v14007, v14008, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t887 = concat(v13988, v13989, v13990, v13991, v13992, v13993, v13994, v13995, v13975, v13976, v13977, v13978, v13979, v13980, v13981, v13982)
  t888 = extract<63:56>(v15455)
  t889 = extract<55:48>(v15455)
  t890 = extract<47:40>(v15455)
  t891 = extract<39:32>(v15455)
  t892 = extract<31:24>(v15455)
  t893 = extract<23:16>(v15455)
  t894 = extract<15:8>(v15455)
  t895 = extract<63:56>(v15476)
  t896 = extract<55:48>(v15476)
  t897 = extract<47:40>(v15476)
  t898 = extract<39:32>(v15476)
  t899 = extract<31:24>(v15476)
  t900 = extract<23:16>(v15476)
  t901 = extract<15:8>(v15476)
  t902 = extract<63:56>(v14614)
  t903 = extract<55:48>(v14614)
  t904 = extract<47:40>(v14614)
  t905 = extract<39:32>(v14614)
  t906 = extract<31:24>(v14614)
  t907 = extract<23:16>(v14614)
  t908 = extract<15:8>(v14614)
  t909 = (v15541 - v15593)
  t910 = extract<31:0>(v15610)
  t911 = (v15541 - v15622)
  t912 = (v15541 - v15641)
  t913 = (((v15645 == 1) ? 0x1 : 0x0) | (((~(v15604) & ~(v15608)) == 1) ? 0x1 : 0x0))
  t914 = zext<?>(v15673)
  t915 = extract<63:56>(v15675)
  t916 = extract<55:48>(v15675)
  t917 = extract<47:40>(v15675)
  t918 = extract<39:32>(v15675)
  t919 = extract<31:24>(v15674)
  t920 = extract<23:16>(v15674)
  t921 = extract<15:8>(v15674)
  t922 = extract<63:56>(v15740)
  t923 = extract<55:48>(v15740)
  t924 = extract<47:40>(v15740)
  t925 = extract<39:32>(v15740)
  t926 = extract<31:24>(v15740)
  t927 = extract<23:16>(v15740)
  t928 = extract<15:8>(v15740)
  t929 = (v15541 - v16023)
  t930 = extract<31:0>(v15541)
  t931 = (v16357 & extract<31:0>(v16040))
  t932 = extract<63:56>(v16361)
  t933 = extract<55:48>(v16361)
  t934 = extract<47:40>(v16361)
  t935 = extract<39:32>(v16361)
  t936 = extract<31:24>(v16360)
  t937 = extract<23:16>(v16360)
  t938 = extract<15:8>(v16360)
  t939 = extract<31:0>(v16698)
  t940 = extract<63:56>(v16698)
  t941 = extract<55:48>(v16698)
  t942 = extract<47:40>(v16698)
  t943 = extract<39:32>(v16698)
  t944 = extract<31:24>(v16698)
  t945 = extract<23:16>(v16698)
  t946 = extract<15:8>(v16698)
  t947 = (v16879 - v16886)
  t948 = ((v16894 == 1) ? 0x1 : 0x0)
  t949 = extract<63:56>(v16807)
  t950 = extract<55:48>(v16807)
  t951 = extract<47:40>(v16807)
  t952 = extract<39:32>(v16807)
  t953 = extract<31:24>(v16807)
  t954 = extract<23:16>(v16807)
  t955 = extract<15:8>(v16807)
  t956 = extract<63:56>(v16801)
  t957 = extract<55:48>(v16801)
  t958 = extract<47:40>(v16801)
  t959 = extract<39:32>(v16801)
  t960 = extract<31:24>(v16801)
  t961 = extract<23:16>(v16801)
  t962 = extract<15:8>(v16801)
  t963 = (v16964 - v16984)
  t964 = ((v16992 == 1) ? 0x1 : 0x0)
  t965 = (v17051 - v17058)
  t966 = ((v17066 == 1) ? 0x1 : 0x0)
  t967 = extract<31:0>(v16994)
  t968 = ((((v16992 == 1) ? 0x1 : 0x0) & ((v16894 == 1) ? 0x1 : 0x0)) & ((v17066 == 1) ? 0x1 : 0x0))
  t969 = zext<?>(v17091)
  t970 = (v17092 & v16856)
  t971 = extract<63:56>(v17096)
  t972 = extract<55:48>(v17096)
  t973 = extract<47:40>(v17096)
  t974 = extract<39:32>(v17096)
  t975 = extract<31:24>(v17095)
  t976 = extract<23:16>(v17095)
  t977 = extract<15:8>(v17095)
  t978 = ((((~(v15604) & ~(v15608)) == 1) ? 0x1 : 0x0) & extract<7:0>(v16698))
  t979 = zext<?>(v17114)
  t980 = extract<63:56>(v17116)
  t981 = extract<55:48>(v17116)
  t982 = extract<47:40>(v17116)
  t983 = extract<39:32>(v17116)
  t984 = extract<31:24>(v17115)
  t985 = extract<23:16>(v17115)
  t986 = extract<15:8>(v17115)
  t987 = extract<63:56>(v17129)
  t988 = extract<55:48>(v17129)
  t989 = extract<47:40>(v17129)
  t990 = extract<39:32>(v17129)
  t991 = extract<31:24>(v17129)
  t992 = extract<23:16>(v17129)
  t993 = extract<15:8>(v17129)
  t994 = (extract<7:0>(v16698) & (((~(v15633) & ~(v15637)) == 1) ? 0x1 : 0x0))
  t995 = zext<?>(v17156)
  t996 = extract<63:56>(v17158)
  t997 = extract<55:48>(v17158)
  t998 = extract<47:40>(v17158)
  t999 = extract<39:32>(v17158)
  t1000 = extract<31:24>(v17157)
  t1001 = extract<23:16>(v17157)
  t1002 = extract<15:8>(v17157)
  t1003 = extract<63:56>(v17192)
  t1004 = extract<55:48>(v17192)
  t1005 = extract<47:40>(v17192)
  t1006 = extract<39:32>(v17192)
  t1007 = extract<31:24>(v17192)
  t1008 = extract<23:16>(v17192)
  t1009 = extract<15:8>(v17192)
  t1010 = extract<63:56>(v17299)
  t1011 = extract<55:48>(v17299)
  t1012 = extract<47:40>(v17299)
  t1013 = extract<39:32>(v17299)
  t1014 = extract<31:24>(v17299)
  t1015 = extract<23:16>(v17299)
  t1016 = extract<15:8>(v17299)
  t1017 = extract<63:56>(v17392)
  t1018 = extract<55:48>(v17392)
  t1019 = extract<47:40>(v17392)
  t1020 = extract<39:32>(v17392)
  t1021 = extract<31:24>(v17392)
  t1022 = extract<23:16>(v17392)
  t1023 = extract<15:8>(v17392)
  t1024 = extract<63:56>(v17418)
  t1025 = extract<55:48>(v17418)
  t1026 = extract<47:40>(v17418)
  t1027 = extract<39:32>(v17418)
  t1028 = extract<31:24>(v17418)
  t1029 = extract<23:16>(v17418)
  t1030 = extract<15:8>(v17418)
  t1031 = extract<63:56>(v17431)
  t1032 = extract<55:48>(v17431)
  t1033 = extract<47:40>(v17431)
  t1034 = extract<39:32>(v17431)
  t1035 = extract<31:24>(v17431)
  t1036 = extract<23:16>(v17431)
  t1037 = extract<15:8>(v17431)
  t1038 = extract<63:56>(v17511)
  t1039 = extract<55:48>(v17511)
  t1040 = extract<47:40>(v17511)
  t1041 = extract<39:32>(v17511)
  t1042 = extract<31:24>(v17511)
  t1043 = extract<23:16>(v17511)
  t1044 = extract<15:8>(v17511)
  t1045 = (v17658 - v17801)
  t1046 = extract<63:56>(v18187)
  t1047 = extract<55:48>(v18187)
  t1048 = extract<47:40>(v18187)
  t1049 = extract<39:32>(v18187)
  t1050 = extract<31:24>(v18187)
  t1051 = extract<23:16>(v18187)
  t1052 = extract<15:8>(v18187)
  t1053 = extract<31:0>(v17658)
  t1054 = (extract<7:0>(v17658) ^ 0x1)
  t1055 = zext<?>(v18273)
  t1056 = (v18274 & 0x1)
  t1057 = extract<63:56>(v18326)
  t1058 = extract<55:48>(v18326)
  t1059 = extract<47:40>(v18326)
  t1060 = extract<39:32>(v18326)
  t1061 = extract<31:24>(v18326)
  t1062 = extract<23:16>(v18326)
  t1063 = extract<15:8>(v18326)
  t1064 = extract<63:56>(v18353)
  t1065 = extract<55:48>(v18353)
  t1066 = extract<47:40>(v18353)
  t1067 = extract<39:32>(v18353)
  t1068 = extract<31:24>(v18353)
  t1069 = extract<23:16>(v18353)
  t1070 = extract<15:8>(v18353)
  t1071 = ((0x1 | ((v17805 == 1) ? 0x1 : 0x0)) & (v18273 | ((v17805 == 1) ? 0x1 : 0x0)))
  t1072 = zext<?>(v18456)
  t1073 = extract<63:56>(v18471)
  t1074 = extract<55:48>(v18471)
  t1075 = extract<47:40>(v18471)
  t1076 = extract<39:32>(v18471)
  t1077 = extract<31:24>(v18471)
  t1078 = extract<23:16>(v18471)
  t1079 = extract<15:8>(v18471)
  t1080 = extract<63:56>(v18547)
  t1081 = extract<55:48>(v18547)
  t1082 = extract<47:40>(v18547)
  t1083 = extract<39:32>(v18547)
  t1084 = extract<31:24>(v18547)
  t1085 = extract<23:16>(v18547)
  t1086 = extract<15:8>(v18547)
  t1087 = ((((v17066 == 1) ? 0x1 : 0x0) & ((v16992 == 1) ? 0x1 : 0x0)) & ((v16894 == 1) ? 0x1 : 0x0))
  t1088 = zext<?>(v18576)
  t1089 = (v18577 & extract<31:0>(v15610))
  t1090 = (v17114 | (v18273 | v15663))
  t1091 = zext<?>(v18604)
  t1092 = (v18605 & 0x1)
  t1093 = extract<63:56>(v18840)
  t1094 = extract<55:48>(v18840)
  t1095 = extract<47:40>(v18840)
  t1096 = extract<39:32>(v18840)
  t1097 = extract<31:24>(v18840)
  t1098 = extract<23:16>(v18840)
  t1099 = extract<15:8>(v18840)
  t1100 = extract<63:56>(v18895)
  t1101 = extract<55:48>(v18895)
  t1102 = extract<47:40>(v18895)
  t1103 = extract<39:32>(v18895)
  t1104 = extract<31:24>(v18895)
  t1105 = extract<23:16>(v18895)
  t1106 = extract<15:8>(v18895)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18003aee5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1809672e1: mov rbp, rsp
    rbp = v2770;

    // 0x1809672eb: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1809672f6: mov r9, qword ptr [r12 + 8]
    r9 = v2059;

    // 0x1809672fb: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180967304: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180967310: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x18096733c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180967348: mov rax, rdx
    rax = v2876;

    // 0x18096734b: mov r10, rdx
    r10 = v2876;

    // 0x180967351: mov rdx, rax
    rdx = v2882;

    // 0x180967364: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x180967370: imul rdi, rsi
    rdi = v2902;

    // 0x18096737e: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x18096738d: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x180967399: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x1809673a8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x1809673c6: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x1809673d5: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x1809673e4: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x1809673f3: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x18096742d: imul rcx, rsi
    rcx = v3094;

    // 0x180967437: mov rax, r10
    rax = v2880;

    // 0x180967441: sub rax, rdx
    rax = v3122;

    // 0x180967444: imul rax, rsi
    rax = v3135;

    // 0x180967454: mov rax, r9
    rax = v2805;

    // 0x180967457: shr rax, 0x27
    rax = t1;

    // 0x18096745b: lea rdx, [r9 + 0x18]
    rdx = t2;

    // 0x180967469: and rdx, r15
    rdx = t3;

    // 0x180967470: adc eax, 0
    rax = t4;

    // 0x180967473: shl rax, 0x27
    rax = t5;

    // 0x180967481: mov r9, r14
    r9 = v3158;

    // 0x180967484: xor r9, r8
    r9 = v3215;

    // 0x18096748b: mov rcx, r9
    rcx = v3226;

    // 0x180967492: mov r10, r9
    r10 = v3226;

    // 0x18096749c: or rax, rdx
    rax = t6;

    // 0x1809674b0: mov r8, r14
    r8 = v3158;

    // 0x1809674b3: xor r8, rdx
    r8 = v3273;

    // 0x1809674ba: mov rcx, r8
    rcx = v3284;

    // 0x1809674c1: mov r9, r8
    r9 = v3284;

    // 0x1809674d5: mov r11, r10
    r11 = v3269;

    // 0x1809674ef: mov r8, r14
    r8 = v3158;

    // 0x1809674f2: xor r8, rdx
    r8 = v3342;

    // 0x1809674f9: mov rcx, r8
    rcx = v3353;

    // 0x180967500: mov r9, r8
    r9 = v3353;

    // 0x180967514: mov r13, r11
    r13 = v3331;

    // 0x18096752f: mov r8, r9
    r8 = v3422;

    // 0x180967532: sub r8, rax
    r8 = t7;

    // 0x180967537: or rcx, r10
    rcx = v3335;

    // 0x18096754e: mov r11, r14
    r11 = v3158;

    // 0x180967551: xor r11, r10
    r11 = v3461;

    // 0x180967558: mov rcx, r11
    rcx = v3472;

    // 0x18096755f: mov rbx, r11
    rbx = v3472;

    // 0x1809675aa: imul r8, rcx
    r8 = v3426;

    // 0x1809675b2: sub rcx, rax
    rcx = t8;

    // 0x1809675b5: lea rdx, [r8 + rax]
    rdx = t9;

    // 0x1809675b9: sub rcx, r8
    rcx = t10;

    // 0x1809675bc: imul rcx, rsi
    rcx = v3592;

    // 0x1809675c0: mov rax, r14
    rax = v3158;

    // 0x1809675d1: lea r8, [r14 + rdi]
    r8 = v3613;

    // 0x1809675eb: mov r8, r9
    r8 = v3422;

    // 0x1809675ee: mov rsi, r9
    rsi = v3422;

    // 0x1809675f4: mov r9, rdi
    r9 = v3651;

    // 0x1809675fb: mov r11, rcx
    r11 = v3642;

    // 0x180967602: mov rdx, rcx
    rdx = v3642;

    // 0x180967608: mov rbx, rcx
    rbx = v3642;

    // 0x180967611: mov rdi, r14
    rdi = v3158;

    // 0x18096761b: sub r14, rcx
    r14 = v3158;

    // 0x18096761e: mov r13, rcx
    r13 = v3642;

    // 0x180967621: mov rcx, r14
    rcx = v3731;

    // 0x180967641: add r14, rbx
    r14 = v3792;

    // 0x180967659: mov rbx, rdi
    rbx = v3718;

    // 0x180967662: sub r13, rdi
    r13 = v3739;

    // 0x18096766c: mov rdi, r13
    rdi = v3858;

    // 0x180967696: or r10, rcx
    r10 = v3743;

    // 0x1809676b8: mov r12, r10
    r12 = v3955;

    // 0x1809676bb: xor r12, r15
    r12 = v3987;

    // 0x1809676c2: mov rcx, r12
    rcx = v4009;

    // 0x1809676c9: mov rdx, r12
    rdx = v4009;

    // 0x1809676d0: shr rdx, cl
    rdx = v4024;

    // 0x1809676e7: mov r12, r10
    r12 = v3955;

    // 0x1809676ea: xor r12, r15
    r12 = v4056;

    // 0x1809676f1: mov rcx, r12
    rcx = v4067;

    // 0x1809676f8: mov r14, r12
    r14 = v4067;

    // 0x180967723: mov r12, r10
    r12 = v3955;

    // 0x180967726: xor r12, rdx
    r12 = v4123;

    // 0x18096772d: mov rcx, r12
    rcx = v4134;

    // 0x180967734: mov r13, r12
    r13 = v4134;

    // 0x18096775f: xor r10, r12
    r10 = v4190;

    // 0x180967766: mov rcx, r10
    rcx = v4199;

    // 0x18096776d: mov r13, r10
    r13 = v4199;

    // 0x1809677aa: or r14, qword ptr [rbp - 0x20]
    r14 = v4294;

    // 0x1809677ae: imul r14, r8
    r14 = v3662;

    // 0x1809677bc: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2833;

    // 0x1809677c3: mov rdx, rsi
    rdx = v3660;

    // 0x1809677ca: mov rax, rdx
    rax = v4331;

    // 0x1809677ee: mov rcx, rdx
    rcx = v4331;

    // 0x180967812: mov r12, rax
    r12 = v4399;

    // 0x180967815: mov r11, rax
    r11 = v4399;

    // 0x180967818: xor r12, rdx
    r12 = v4401;

    // 0x18096781f: mov rcx, r12
    rcx = v4414;

    // 0x180967826: mov rax, r12
    rax = v4414;

    // 0x180967833: mov r8, rax
    r8 = v4443;

    // 0x180967840: mov rax, r11
    rax = v4405;

    // 0x180967843: xor rax, r13
    rax = v4452;

    // 0x18096784a: mov rcx, rax
    rcx = v4463;

    // 0x180967851: mov r12, rax
    r12 = v4463;

    // 0x180967869: mov rax, r8
    rax = v4492;

    // 0x180967876: mov r8, r11
    r8 = v4405;

    // 0x18096787d: mov rdx, r11
    rdx = v4405;

    // 0x180967880: xor rdx, rsi
    rdx = v4516;

    // 0x180967887: mov rcx, rdx
    rcx = v4540;

    // 0x18096788e: mov r13, rdx
    r13 = v4540;

    // 0x1809678af: mov r11, rax
    r11 = v4514;

    // 0x1809678cd: mov r9, qword ptr [rbp - 0x48]
    r9 = v2872;

    // 0x1809678d1: imul rdx, r9
    rdx = v4628;

    // 0x1809678d5: imul rbx, qword ptr [rbp - 0x20]
    rbx = v4362;

    // 0x1809678dd: or rax, rcx
    rax = v4571;

    // 0x1809678ee: mov rax, r8
    rax = v4518;

    // 0x1809678f1: xor rax, rsi
    rax = v4662;

    // 0x1809678f8: mov rcx, rax
    rcx = v4673;

    // 0x1809678ff: mov r13, rax
    r13 = v4673;

    // 0x180967920: mov rax, qword ptr [rbp - 0x18]
    rax = v3651;

    // 0x18096793e: imul rdi, rax
    rdi = v4391;

    // 0x180967942: mov rsi, rax
    rsi = v4751;

    // 0x180967962: mov rdi, r9
    rdi = v4636;

    // 0x180967969: add r10, rax
    r10 = v4806;

    // 0x180967984: mov rax, rdx
    rax = v4830;

    // 0x180967991: mov r8, rdx
    r8 = v4830;

    // 0x180967994: mov r11, rdx
    r11 = v4830;

    // 0x1809679a8: or rdx, rcx
    rdx = v4845;

    // 0x1809679b2: mov rcx, r14
    rcx = v4895;

    // 0x1809679bf: mov r9, rsi
    r9 = v4762;

    // 0x1809679c2: imul rcx, rsi
    rcx = v4899;

    // 0x1809679c9: imul rcx, rdi
    rcx = v4923;

    // 0x1809679d2: mov r10, qword ptr [rbp - 0x50]
    r10 = v2805;

    // 0x1809679d6: lea rsi, [r10 + rdx]
    rsi = t11;

    // 0x1809679da: shr r10, 0x21
    r10 = t12;

    // 0x1809679de: and rsi, r13
    rsi = t13;

    // 0x1809679e4: adc r10d, 0
    r10 = t14;

    // 0x1809679e8: shl r10, 0x21
    r10 = t15;

    // 0x1809679ec: or r10, rsi
    r10 = t16;

    // 0x1809679ef: mov rdx, r14
    rdx = v4895;

    // 0x1809679f2: sub rdx, r10
    rdx = t17;

    // 0x1809679f5: sub r10, rbx
    r10 = t18;

    // 0x1809679f8: imul rdx, r9
    rdx = v4988;

    // 0x180967a00: add rdx, r10
    rdx = t19;

    // 0x180967a06: imul rdx, rdi
    rdx = v5019;

    // 0x180967a22: or rdx, rcx
    rdx = v5039;

    // 0x180967a25: mov rcx, r14
    rcx = v4895;

    // 0x180967a2e: imul rcx, r9
    rcx = v5080;

    // 0x180967a35: mov rdx, rcx
    rdx = v5100;

    // 0x180967a46: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4331;

    // 0x180967a5a: imul rdx, rdi
    rdx = v5108;

    // 0x180967a6c: add rcx, rdi
    rcx = v5145;

    // 0x180967a79: mov rdx, r11
    rdx = v4854;

    // 0x180967ac8: mov rsi, rdi
    rsi = v5143;

    // 0x180967acb: xor rsi, rax
    rsi = v5284;

    // 0x180967ad2: mov rcx, rsi
    rcx = v5295;

    // 0x180967ad9: mov r14, rsi
    r14 = v5295;

    // 0x180967af4: mov r12, rdi
    r12 = v5143;

    // 0x180967af7: xor r12, rax
    r12 = v5335;

    // 0x180967afe: mov rcx, r12
    rcx = v5346;

    // 0x180967b05: mov rsi, r12
    rsi = v5346;

    // 0x180967b30: mov rdx, rdi
    rdx = v5143;

    // 0x180967b33: xor rdx, rax
    rdx = v5402;

    // 0x180967b3a: mov rcx, rdx
    rcx = v5413;

    // 0x180967b41: mov rsi, rdx
    rsi = v5413;

    // 0x180967b6c: xor rdi, rdx
    rdi = v5469;

    // 0x180967b73: mov rcx, rdi
    rcx = v5478;

    // 0x180967b7a: mov rsi, rdi
    rsi = v5478;

    // 0x180967bbf: mov rdx, qword ptr [rbp - 8]
    rdx = v2874;

    // 0x180967bf4: imul r10, rcx
    r10 = v5131;

    // 0x180967bfb: mov r9, rdx
    r9 = v5687;

    // 0x180967bfe: mov r8, qword ptr [rbp - 0x30]
    r8 = v2967;

    // 0x180967c02: mov eax, r8d
    rax = t20;

    // 0x180967c05: and eax, 0xb6c4385
    rax = t21;

    // 0x180967c0a: add rax, rax
    rax = t22;

    // 0x180967c17: lea rdx, [r8 + rsi]
    rdx = t23;

    // 0x180967c1b: mov rdi, rdx
    rdi = v5720;

    // 0x180967c1e: sub rdx, rax
    rdx = t24;

    // 0x180967c21: mov r11, qword ptr [rbp - 0x48]
    r11 = v2872;

    // 0x180967c25: imul r9, r11
    r9 = v5695;

    // 0x180967c2d: mov r15, r8
    r15 = v5697;

    // 0x180967c30: and r15, r13
    r15 = t25;

    // 0x180967c33: and rdi, r13
    rdi = t26;

    // 0x180967c36: mov r10, r8
    r10 = v5697;

    // 0x180967c39: shr r10, 0x21
    r10 = t27;

    // 0x180967c3d: mov r14, r8
    r14 = v5697;

    // 0x180967c40: mov r9, r8
    r9 = v5697;

    // 0x180967c43: shr r14, 0x20
    r14 = t28;

    // 0x180967c47: mov r8d, r14d
    r8 = t29;

    // 0x180967c4a: and r8d, 0x5f1a29b
    r8 = t30;

    // 0x180967c54: mov ebx, r10d
    rbx = t31;

    // 0x180967c57: adc ebx, 0
    rbx = t32;

    // 0x180967c5a: and rdx, r13
    rdx = t33;

    // 0x180967c60: sbb ebx, r8d
    rbx = t34;

    // 0x180967c63: add ebx, 0x2f8d14d
    rbx = t35;

    // 0x180967c69: shl rbx, 0x21
    rbx = t36;

    // 0x180967c6d: or rbx, rdx
    rbx = t37;

    // 0x180967c7a: mov r12, qword ptr [rbp - 0x10]
    r12 = v2833;

    // 0x180967c81: mov r13, qword ptr [rbp - 0x28]
    r13 = v4331;

    // 0x180967c85: mov rsi, r13
    rsi = v5874;

    // 0x180967ca9: imul rdi, rcx
    rdi = v5888;

    // 0x180967cb0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3019;

    // 0x180967cb7: mov edx, r8d
    rdx = t38;

    // 0x180967cba: and edx, r9d
    rdx = t39;

    // 0x180967cbd: add rdx, rdx
    rdx = t40;

    // 0x180967cc0: lea rsi, [r8 + r9]
    rsi = t41;

    // 0x180967cc4: mov rdi, rsi
    rdi = v5947;

    // 0x180967cc7: sub rsi, rdx
    rsi = t42;

    // 0x180967cca: mov rdx, r8
    rdx = v5926;

    // 0x180967ccd: shr rdx, 0x20
    rdx = t43;

    // 0x180967cd1: and edx, r14d
    rdx = t44;

    // 0x180967cd4: imul rax, r11
    rax = v5918;

    // 0x180967cdc: mov r9, r11
    r9 = v5732;

    // 0x180967ce9: and rdi, rax
    rdi = t45;

    // 0x180967cec: shr r8, 0x21
    r8 = t46;

    // 0x180967cf3: adc r8d, r10d
    r8 = t47;

    // 0x180967cf6: and rsi, rax
    rsi = t48;

    // 0x180967cfc: sbb r8d, edx
    r8 = t49;

    // 0x180967cff: shl r8, 0x21
    r8 = t50;

    // 0x180967d03: or r8, rsi
    r8 = t51;

    // 0x180967d17: mov rdx, r13
    rdx = v5874;

    // 0x180967d2a: mov r10, qword ptr [rbp - 8]
    r10 = v5612;

    // 0x180967d3e: imul rsi, rcx
    rsi = v6096;

    // 0x180967d62: imul rsi, rcx
    rsi = v6155;

    // 0x180967d83: mov r12, qword ptr [rbp - 0x88]
    r12 = v4854;

    // 0x180967d8a: mov r8, r12
    r8 = v6195;

    // 0x180967d8d: xor r8, rsi
    r8 = v6193;

    // 0x180967d94: mov rcx, r8
    rcx = v6206;

    // 0x180967d9b: mov rax, r8
    rax = v6206;

    // 0x180967daf: mov r10, r12
    r10 = v6195;

    // 0x180967db2: mov r11, r12
    r11 = v6195;

    // 0x180967db5: xor r10, rdi
    r10 = v6235;

    // 0x180967dbc: mov rcx, r10
    rcx = v6248;

    // 0x180967dc3: mov r12, r10
    r12 = v6248;

    // 0x180967de5: mov rdi, r11
    rdi = v6239;

    // 0x180967de8: xor rdi, rsi
    rdi = v6299;

    // 0x180967def: mov rcx, rdi
    rcx = v6310;

    // 0x180967df6: mov r10, rdi
    r10 = v6310;

    // 0x180967e07: mov r13, r9
    r13 = v5991;

    // 0x180967e0a: imul r14, r9
    r14 = v6128;

    // 0x180967e0e: imul rdx, r9
    rdx = v6185;

    // 0x180967e4f: mov r10, r11
    r10 = v6239;

    // 0x180967e52: xor r10, rdi
    r10 = v6424;

    // 0x180967e59: mov rcx, r10
    rcx = v6435;

    // 0x180967e60: mov r12, r10
    r12 = v6435;

    // 0x180967ea2: mov rdi, r11
    rdi = v6239;

    // 0x180967ea5: xor rdi, rsi
    rdi = v6527;

    // 0x180967eac: mov rcx, rdi
    rcx = v6538;

    // 0x180967eb3: mov r12, rdi
    r12 = v6538;

    // 0x180967ec1: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5734;

    // 0x180967ef7: mov r9, rax
    r9 = v6634;

    // 0x180967f08: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3158;

    // 0x180967f0f: xor rsi, rax
    rsi = v6654;

    // 0x180967f16: mov rcx, rsi
    rcx = v6665;

    // 0x180967f1d: mov rdi, rsi
    rdi = v6665;

    // 0x180967f3a: mov rax, rdi
    rax = v6705;

    // 0x180967f3d: sub rax, r8
    rax = v6727;

    // 0x180967f4d: imul r9, qword ptr [rbp - 0x20]
    r9 = v6739;

    // 0x180967f5c: mov rdi, r11
    rdi = v6239;

    // 0x180967f5f: xor rdi, rsi
    rdi = v6751;

    // 0x180967f66: mov rcx, rdi
    rcx = v6762;

    // 0x180967f6d: mov rax, rdi
    rax = v6762;

    // 0x180967f77: add r9, r8
    r9 = v6747;

    // 0x180967f8b: mov rdi, r11
    rdi = v6239;

    // 0x180967f8e: xor rdi, rsi
    rdi = v6810;

    // 0x180967f95: mov rcx, rdi
    rcx = v6821;

    // 0x180967f9c: mov r10, rdi
    r10 = v6821;

    // 0x180967fc7: mov rsi, r11
    rsi = v6239;

    // 0x180967fca: xor rsi, rax
    rsi = v6877;

    // 0x180967fd1: mov rcx, rsi
    rcx = v6888;

    // 0x180967fd8: mov rdi, rsi
    rdi = v6888;

    // 0x180967ffd: mov rax, qword ptr [rbp - 0x10]
    rax = v2833;

    // 0x180968015: imul rbx, rax
    rbx = v6968;

    // 0x180968038: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6057;

    // 0x18096803c: mov rsi, qword ptr [rbp - 0x58]
    rsi = v5976;

    // 0x180968044: mov rsi, r11
    rsi = v6239;

    // 0x18096804b: mov r14, r15
    r14 = v6567;

    // 0x18096804e: sete dil
    rdi = t52;

    // 0x18096805c: xor r11, r8
    r11 = v7053;

    // 0x180968063: mov rcx, r11
    rcx = v7062;

    // 0x18096806a: mov r15, r11
    r15 = v7062;

    // 0x180968074: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2967;

    // 0x1809680a6: mov r14, rdx
    r14 = v7147;

    // 0x1809680b3: xor rsi, rdx
    rsi = v7156;

    // 0x1809680ba: mov rcx, rsi
    rcx = v7165;

    // 0x1809680c1: mov r8, rsi
    r8 = v7165;

    // 0x1809680c8: shr r8, cl
    r8 = v7180;

    // 0x1809680d9: mov rcx, r8
    rcx = v7205;

    // 0x1809680e2: sub rcx, rax
    rcx = v7233;

    // 0x1809680fc: mov r8, qword ptr [rbp - 0x68]
    r8 = v4405;

    // 0x180968100: xor r8, rdi
    r8 = v7259;

    // 0x180968107: mov rcx, r8
    rcx = v7270;

    // 0x18096810e: mov r11, r8
    r11 = v7270;

    // 0x180968118: mov r10, qword ptr [rbp - 0x18]
    r10 = v4917;

    // 0x18096812e: mov rcx, r11
    rcx = v7319;

    // 0x18096813b: sub rcx, rax
    rcx = v7347;

    // 0x18096813e: sub rcx, rdx
    rcx = v7359;

    // 0x180968155: add r12, rax
    r12 = v7385;

    // 0x180968158: add r12, rdx
    r12 = v7393;

    // 0x18096815b: imul rdi, r10
    rdi = v7377;

    // 0x18096816d: mov rax, rdx
    rax = v7421;

    // 0x180968170: or rax, rcx
    rax = v7423;

    // 0x180968176: add rax, rdx
    rax = v7434;

    // 0x18096817f: add rdx, rcx
    rdx = v7423;

    // 0x1809681a2: or rax, rdi
    rax = v7499;

    // 0x1809681ab: mov rdx, rdi
    rdx = v7522;

    // 0x1809681ae: or rdx, rcx
    rdx = v7423;

    // 0x1809681b1: add rcx, rdi
    rcx = v7423;

    // 0x1809681b7: add rdx, rdi
    rdx = v7541;

    // 0x1809681d9: or rdx, r9
    rdx = v7598;

    // 0x1809681dc: sub rdx, rax
    rdx = v7612;

    // 0x1809681df: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v4294;

    // 0x1809681ea: add rdx, rax
    rdx = v7515;

    // 0x1809681ed: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3558;

    // 0x1809681f1: mov r15, qword ptr [rbp - 0x28]
    r15 = v6948;

    // 0x1809681f5: or rcx, r15
    rcx = v7641;

    // 0x1809681fc: mov r8, r14
    r8 = v7154;

    // 0x1809681ff: mov r13, r14
    r13 = v7154;

    // 0x180968206: or r8, rcx
    r8 = v7645;

    // 0x180968209: mov rcx, r8
    rcx = v7678;

    // 0x180968210: mov r14, qword ptr [rbp - 0x40]
    r14 = v6634;

    // 0x180968214: or rcx, r14
    rcx = v7685;

    // 0x180968217: mov rsi, qword ptr [rbp - 8]
    rsi = v6980;

    // 0x18096821b: or rcx, rsi
    rcx = v7700;

    // 0x180968228: mov rax, qword ptr [rbp - 0x80]
    rax = v2807;

    // 0x18096822c: imul rdi, rax
    rdi = t53;

    // 0x180968230: sub rax, rdx
    rax = v7718;

    // 0x180968233: imul rax, rcx
    rax = v7724;

    // 0x180968237: sub rdi, rdx
    rdi = v7720;

    // 0x18096823a: sub rdi, rax
    rdi = t54;

    // 0x18096823d: add rax, rdx
    rax = v7732;

    // 0x180968240: mov r11, r10
    r11 = v7301;

    // 0x180968243: imul rdi, r10
    rdi = v7744;

    // 0x180968247: add rax, rdi
    rax = t55;

    // 0x180968254: mov r9, qword ptr [rbp - 0x130]
    r9 = v2910;

    // 0x18096825b: imul rdi, r9
    rdi = t56;

    // 0x18096825f: mov r10, qword ptr [rbp - 0x88]
    r10 = v4854;

    // 0x180968266: sub rdi, r10
    rdi = v7778;

    // 0x18096826d: sub r9, r10
    r9 = v7776;

    // 0x180968270: sub r9, rdi
    r9 = v7796;

    // 0x180968273: mov r14, rsi
    r14 = v7707;

    // 0x180968276: or r14, r11
    r14 = v7760;

    // 0x18096827d: mov rsi, r14
    rsi = v7814;

    // 0x180968284: or rsi, r8
    rsi = v7832;

    // 0x180968287: imul rsi, r9
    rsi = v7804;

    // 0x18096828b: add rdi, r10
    rdi = v7782;

    // 0x18096828e: add rsi, rdi
    rsi = v7852;

    // 0x180968291: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3858;

    // 0x1809682ad: mov r10, rdi
    r10 = v7884;

    // 0x1809682b0: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3929;

    // 0x1809682c1: or rdi, r10
    rdi = v7899;

    // 0x1809682c8: add r9, qword ptr [rbp - 0xf8]
    r9 = v3879;

    // 0x1809682d2: imul r9, rbx
    r9 = v7942;

    // 0x1809682d9: mov r10, r9
    r10 = v7954;

    // 0x1809682e6: mov r9, qword ptr [rbp - 0x138]
    r9 = v2954;

    // 0x1809682ed: imul rdi, r9
    rdi = t57;

    // 0x1809682f1: sub r9, r10
    r9 = v7966;

    // 0x1809682f4: imul r9, rcx
    r9 = v7972;

    // 0x1809682f8: sub rdi, r10
    rdi = v7968;

    // 0x1809682fb: sub rdi, r9
    rdi = t58;

    // 0x1809682fe: add r9, r10
    r9 = v7980;

    // 0x180968301: imul rdi, r11
    rdi = v7992;

    // 0x180968305: add r9, rdi
    r9 = t59;

    // 0x180968308: mov r11, qword ptr [rbp - 0x118]
    r11 = v3503;

    // 0x18096830f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2967;

    // 0x180968313: sub rdx, r11
    rdx = v8022;

    // 0x180968316: mov r10, r13
    r10 = v7665;

    // 0x180968319: or r10, r15
    r10 = v7643;

    // 0x18096831e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3536;

    // 0x180968325: or rcx, qword ptr [rbp - 0x128]
    rcx = v3441;

    // 0x180968342: mov rcx, qword ptr [rbp - 0x100]
    rcx = v2673;

    // 0x18096835b: mov r8, rcx
    r8 = v8072;

    // 0x180968362: mov r12, qword ptr [rbp - 0x40]
    r12 = v6634;

    // 0x180968369: or rdi, r10
    rdi = v8034;

    // 0x18096836f: imul rdi, rdx
    rdi = v8024;

    // 0x180968373: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2833;

    // 0x18096837f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4734;

    // 0x180968389: mov rax, qword ptr [rbp - 0x90]
    rax = v3158;

    // 0x180968390: mov r9, rax
    r9 = v8177;

    // 0x180968396: add rdi, r11
    rdi = v8145;

    // 0x1809683a0: mov r14, r8
    r14 = v8118;

    // 0x1809683a3: sub r9, rsi
    r9 = v8181;

    // 0x1809683a6: mov r15, rsi
    r15 = v8170;

    // 0x1809683b7: mov rsi, qword ptr [rbp - 0x140]
    rsi = v2980;

    // 0x1809683be: imul rdx, rsi
    rdx = t60;

    // 0x1809683c6: sub rsi, rbx
    rsi = v8225;

    // 0x1809683db: sub r8, qword ptr [rbp - 0xb0]
    r8 = v8243;

    // 0x1809683e2: mov r11, r12
    r11 = v8122;

    // 0x18096840d: sub rax, rbx
    rax = v8177;

    // 0x180968410: sub rax, r11
    rax = v8288;

    // 0x180968413: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3558;

    // 0x18096841b: sub rsi, r11
    rsi = v8233;

    // 0x18096841e: sub rsi, rax
    rsi = v8310;

    // 0x180968421: mov r13, qword ptr [rbp - 8]
    r13 = v6980;

    // 0x180968425: or r10, r13
    r10 = v8034;

    // 0x180968428: imul rsi, r10
    rsi = v8318;

    // 0x18096842c: sub rdx, rbx
    rdx = v8227;

    // 0x18096842f: sub rdx, r11
    rdx = v8339;

    // 0x180968432: add r11, r15
    r11 = v8217;

    // 0x180968435: add r11, r9
    r11 = v8219;

    // 0x180968438: sub rdx, rsi
    rdx = t61;

    // 0x18096843b: sub rdx, rax
    rdx = v8371;

    // 0x18096843e: add r11, rax
    r11 = v8306;

    // 0x180968441: add r11, rsi
    r11 = v8335;

    // 0x180968444: mov r15, qword ptr [rbp - 0x18]
    r15 = v7760;

    // 0x180968448: imul rdx, r15
    rdx = v8379;

    // 0x18096844c: add r11, rdx
    r11 = t62;

    // 0x18096844f: mov r12, r14
    r12 = v8207;

    // 0x180968459: mov r10, qword ptr [rbp - 0xc0]
    r10 = v6617;

    // 0x180968460: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7645;

    // 0x180968467: mov r9, qword ptr [rbp - 0xc8]
    r9 = v6498;

    // 0x180968471: mov rax, qword ptr [rbp - 0xd0]
    rax = v6411;

    // 0x18096847b: mov r14, qword ptr [rbp - 0x58]
    r14 = v7154;

    // 0x18096847f: or rsi, r14
    rsi = v8452;

    // 0x180968490: imul rdx, rsi
    rdx = v8475;

    // 0x180968494: mov r11, rsi
    r11 = v8468;

    // 0x1809684a4: imul rsi, qword ptr [rbp - 0x148]
    rsi = v2993;

    // 0x1809684be: imul rdx, r11
    rdx = v8508;

    // 0x1809684cf: imul rsi, qword ptr [rbp - 0x150]
    rsi = v3006;

    // 0x1809684df: mov rdx, r9
    rdx = v8441;

    // 0x1809684e5: mov rax, r10
    rax = v8430;

    // 0x1809684eb: or rdx, rax
    rdx = v8541;

    // 0x1809684f8: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3019;

    // 0x1809684ff: imul rsi, r11
    rsi = t63;

    // 0x180968503: imul rdx, r11
    rdx = v8566;

    // 0x180968507: mov rax, rdx
    rax = v8572;

    // 0x180968514: imul rdx, rax
    rdx = t64;

    // 0x180968518: add rdx, rsi
    rdx = t65;

    // 0x180968525: imul rsi, rax
    rsi = t66;

    // 0x180968537: imul r10, r11
    r10 = t67;

    // 0x18096853b: imul r11, r9
    r11 = t68;

    // 0x18096853f: add r10, rsi
    r10 = t69;

    // 0x180968542: add r11, rsi
    r11 = t70;

    // 0x18096854f: mov rax, qword ptr [rbp - 0x50]
    rax = v6057;

    // 0x180968553: imul rsi, rax
    rsi = t71;

    // 0x180968561: imul r9, rax
    r9 = t72;

    // 0x180968565: add rsi, r11
    rsi = t73;

    // 0x180968568: add r9, r11
    r9 = t74;

    // 0x18096856b: mov r11, r10
    r11 = v8610;

    // 0x18096856e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6948;

    // 0x180968572: imul r11, rbx
    r11 = v8656;

    // 0x180968576: sub rsi, r11
    rsi = t75;

    // 0x18096857d: sub r9, r11
    r9 = t76;

    // 0x180968580: add r11, rsi
    r11 = v8660;

    // 0x180968583: sub r9, rsi
    r9 = v8676;

    // 0x180968586: add rdx, r11
    rdx = t77;

    // 0x180968589: sub r10, r11
    r10 = t78;

    // 0x180968590: add rdx, r9
    rdx = v8700;

    // 0x180968593: sub r10, r9
    r10 = v8708;

    // 0x180968596: imul r10, r15
    r10 = v8728;

    // 0x18096859a: add r10, rdx
    r10 = t79;

    // 0x1809685af: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4854;

    // 0x1809685ba: mov r10, qword ptr [rbp - 0x158]
    r10 = v3032;

    // 0x1809685c1: sub rsi, r10
    rsi = t80;

    // 0x1809685c4: mov r9, rsi
    r9 = v8769;

    // 0x1809685c7: imul r9, rbx
    r9 = v8777;

    // 0x1809685cb: sub rdx, r10
    rdx = t80;

    // 0x1809685ce: add r10, r9
    r10 = t81;

    // 0x1809685d1: sub rdx, r9
    rdx = t82;

    // 0x1809685d8: add r9, rdx
    r9 = v8779;

    // 0x1809685db: add rdx, r10
    rdx = v8791;

    // 0x1809685de: sub rsi, r9
    rsi = t83;

    // 0x1809685e5: add r9, rsi
    r9 = v8811;

    // 0x1809685e8: add rdx, rsi
    rdx = v8819;

    // 0x1809685eb: neg r9
    r9 = t84;

    // 0x1809685ee: imul r9, r15
    r9 = v8855;

    // 0x1809685f2: add rdx, r9
    rdx = t85;

    // 0x1809685fd: add r8, qword ptr [rbp - 0xb0]
    r8 = v3073;

    // 0x18096860e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3045;

    // 0x180968619: sub rsi, r8
    rsi = v8896;

    // 0x18096861c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7678;

    // 0x180968620: or rcx, r13
    rcx = v8910;

    // 0x180968627: sub rdx, r8
    rdx = v8898;

    // 0x18096862a: add r8, rcx
    r8 = v8919;

    // 0x18096862d: sub rdx, rcx
    rdx = v8923;

    // 0x180968634: add rdx, r8
    rdx = v8931;

    // 0x18096863f: mov rsi, qword ptr [rbp - 0x110]
    rsi = v5215;

    // 0x18096864a: add rsi, qword ptr [rbp - 0x120]
    rsi = v5187;

    // 0x18096866d: mov r8, rsi
    r8 = v8979;

    // 0x180968688: mov r11, qword ptr [rbp - 0x160]
    r11 = v3058;

    // 0x18096868f: mov r10, r11
    r10 = v9009;

    // 0x180968692: imul r10, r9
    r10 = t86;

    // 0x180968696: add rcx, r10
    rcx = v9013;

    // 0x180968699: imul rcx, rbx
    rcx = v9017;

    // 0x18096869d: sub r10, rcx
    r10 = t87;

    // 0x1809686a0: add rdx, r10
    rdx = v9029;

    // 0x1809686a3: add rsi, r10
    rsi = v9029;

    // 0x1809686aa: add rcx, rdx
    rcx = v9025;

    // 0x1809686ad: sub rsi, rdx
    rsi = v9045;

    // 0x1809686ba: imul rdx, r11
    rdx = t88;

    // 0x1809686c1: imul r9, r11
    r9 = t89;

    // 0x1809686c5: add rdx, rcx
    rdx = t90;

    // 0x1809686c8: sub r9, rcx
    r9 = t91;

    // 0x1809686cf: add rdx, rsi
    rdx = v9090;

    // 0x1809686d2: sub r9, rsi
    r9 = v9098;

    // 0x1809686d5: imul r9, r15
    r9 = v9118;

    // 0x1809686d9: add r9, rdx
    r9 = t92;

    // 0x1809686e4: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6360;

    // 0x1809686eb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v6705;

    // 0x1809686ff: mov r11, qword ptr [rbp - 0x20]
    r11 = v3558;

    // 0x180968703: imul rcx, r11
    rcx = v9163;

    // 0x180968717: imul rdx, rbx
    rdx = v9187;

    // 0x180968730: mov r8, qword ptr [rbp - 0x60]
    r8 = v7205;

    // 0x18096873a: sub r8, r9
    r8 = v9225;

    // 0x18096874a: mov r8, qword ptr [rbp - 0x48]
    r8 = v7319;

    // 0x180968758: sub r8, r9
    r8 = v9261;

    // 0x18096875b: sub r8, r10
    r8 = v9273;

    // 0x180968772: add rsi, r9
    rsi = v9299;

    // 0x180968775: add rsi, r10
    rsi = v9307;

    // 0x180968785: imul rcx, r15
    rcx = v9291;

    // 0x180968794: mov r10, qword ptr [rbp - 0x10]
    r10 = v8263;

    // 0x180968798: add r10, qword ptr [rbp - 0x168]
    r10 = v2820;

    // 0x1809687a9: add rcx, rdi
    rcx = v9366;

    // 0x1809687ac: imul rcx, r11
    rcx = v9368;

    // 0x1809687c0: imul rdx, rbx
    rdx = v9390;

    // 0x1809687d8: sub rdi, rsi
    rdi = v9402;

    // 0x1809687ec: sub rdi, r8
    rdi = v9424;

    // 0x1809687ef: mov r9, r8
    r9 = v9442;

    // 0x1809687ff: imul r8, r15
    r8 = v9458;

    // 0x180968809: add rcx, rsi
    rcx = v9478;

    // 0x18096880c: add rcx, r9
    rcx = v9486;

    // 0x18096882a: pop rbp
    rbp = v2057;

    // 0x181544877: mov rbp, rsp
    rbp = v9541;

    // 0x181544881: mov rax, qword ptr [r12]
    rax = v8059;

    // 0x18154488c: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x181544894: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9337;

    // 0x1815448f1: mov rcx, r13
    rcx = v9652;

    // 0x1815448f7: mov rdi, rcx
    rdi = v9656;

    // 0x181544911: add rsi, r8
    rsi = v9688;

    // 0x181544935: mov rdi, qword ptr [r12 + 8]
    rdi = v2059;

    // 0x181544941: mov rdi, qword ptr [r12 + 0x38]
    rdi = v7766;

    // 0x18154494d: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181544959: mov rdi, qword ptr [r12 + 0x80]
    rdi = v8012;

    // 0x181544965: mov rdi, qword ptr [r12 + 0xa0]
    rdi = v2055;

    // 0x181544974: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v8188;

    // 0x181544980: mov rdi, qword ptr [r12 + 0xc8]
    rdi = v8409;

    // 0x18154498c: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v8493;

    // 0x18154499b: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v8524;

    // 0x1815449aa: mov rdi, qword ptr [r12 + 0x120]
    rdi = v8740;

    // 0x1815449b9: mov rdi, qword ptr [r12 + 0x138]
    rdi = v8867;

    // 0x1815449e3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8951;

    // 0x1815449f2: mov rdi, qword ptr [r12 + 0x178]
    rdi = v9130;

    // 0x181544a1c: mov rdi, rcx
    rdi = v9656;

    // 0x181544a36: add rsi, r8
    rsi = v9975;

    // 0x181544a55: mov rdi, rcx
    rdi = v9656;

    // 0x181544a6f: add rsi, r8
    rsi = v10028;

    // 0x181544a94: mov rdi, rcx
    rdi = v9656;

    // 0x181544aae: add rsi, r8
    rsi = v10092;

    // 0x181544ad3: mov rdi, rcx
    rdi = v9656;

    // 0x181544aed: add rsi, r8
    rsi = v10156;

    // 0x181544b0f: mov rdi, rcx
    rdi = v9656;

    // 0x181544b29: add rsi, r8
    rsi = v10220;

    // 0x181544b62: mov r8, r9
    r8 = v9576;

    // 0x181544b6f: add rsi, rdi
    rsi = v10295;

    // 0x181544b9a: mov r11, rsi
    r11 = v10343;

    // 0x181544bd8: imul rsi, r12
    rsi = v10404;

    // 0x181544bfc: imul rdi, r15
    rdi = v10443;

    // 0x181544c2f: mov rsi, rdx
    rsi = v10485;

    // 0x181544c5f: or rcx, rax
    rcx = v10509;

    // 0x181544c8c: or rcx, rax
    rcx = v10653;

    // 0x181544c93: mov rax, r11
    rax = v10345;

    // 0x181544c96: mov rdi, r15
    rdi = v9625;

    // 0x181544c99: or rax, r15
    rax = v9625;

    // 0x181544c9f: imul r13, rax
    r13 = v10689;

    // 0x181544cc4: imul rsi, r12
    rsi = v10731;

    // 0x181544ce8: imul r15, rdi
    r15 = v10770;

    // 0x181544d20: imul rsi, r12
    rsi = v10820;

    // 0x181544d34: imul r8, rdi
    r8 = v10859;

    // 0x181544d45: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9799;

    // 0x181544d49: mov rsi, rdx
    rsi = v10881;

    // 0x181544d4c: xor rsi, rax
    rsi = t93;

    // 0x181544d4f: imul rsi, rax
    rsi = t94;

    // 0x181544d53: mov rcx, rsi
    rcx = v10892;

    // 0x181544d56: shr rcx, 0x3c
    rcx = t95;

    // 0x181544d5a: mov rdi, rsi
    rdi = v10892;

    // 0x181544d5d: shr rdi, 0x20
    rdi = t96;

    // 0x181544d61: shr rdi, cl
    rdi = t97;

    // 0x181544d64: xor rdi, rsi
    rdi = t98;

    // 0x181544d67: mov r13, rdi
    r13 = v10921;

    // 0x181544d74: mov rdi, rdx
    rdi = v10881;

    // 0x181544d77: xor rdi, rsi
    rdi = t99;

    // 0x181544d7a: imul rdi, rsi
    rdi = t100;

    // 0x181544d7e: mov rcx, rdi
    rcx = v10941;

    // 0x181544d81: shr rcx, 0x3c
    rcx = t101;

    // 0x181544d85: mov r9, rdi
    r9 = v10941;

    // 0x181544d88: shr r9, 0x20
    r9 = t102;

    // 0x181544d8c: shr r9, cl
    r9 = t103;

    // 0x181544d8f: imul r13, rax
    r13 = t104;

    // 0x181544d93: xor r9, rdi
    r9 = t105;

    // 0x181544d96: imul r9, rsi
    r9 = t106;

    // 0x181544da4: mov rsi, rdx
    rsi = v10881;

    // 0x181544da7: xor rsi, rax
    rsi = t107;

    // 0x181544daa: imul rsi, rax
    rsi = t108;

    // 0x181544dae: mov rcx, rsi
    rcx = v10996;

    // 0x181544db1: shr rcx, 0x3c
    rcx = t109;

    // 0x181544db5: mov rdi, rsi
    rdi = v10996;

    // 0x181544db8: shr rdi, 0x20
    rdi = t110;

    // 0x181544dbc: shr rdi, cl
    rdi = t111;

    // 0x181544dbf: xor rdi, rsi
    rdi = t112;

    // 0x181544dc2: imul rdi, rax
    rdi = t113;

    // 0x181544dc6: xor rdi, r9
    rdi = t114;

    // 0x181544dd3: xor r10, rdi
    r10 = t115;

    // 0x181544de7: mov rsi, rdx
    rsi = v10881;

    // 0x181544dea: xor rsi, rax
    rsi = t116;

    // 0x181544ded: imul rsi, rax
    rsi = t117;

    // 0x181544df1: mov rcx, rsi
    rcx = v11074;

    // 0x181544df4: shr rcx, 0x3c
    rcx = t118;

    // 0x181544df8: mov r11, rsi
    r11 = v11074;

    // 0x181544dfb: shr r11, 0x20
    r11 = t119;

    // 0x181544dff: shr r11, cl
    r11 = t120;

    // 0x181544e02: xor r11, rsi
    r11 = t121;

    // 0x181544e05: imul r11, rax
    r11 = t122;

    // 0x181544e45: xor r13, r9
    r13 = t123;

    // 0x181544e59: sub rdi, r13
    rdi = t124;

    // 0x181544e5c: mov r8, rbx
    r8 = v9578;

    // 0x181544e74: xor r11, r9
    r11 = t125;

    // 0x181544e83: xor rax, r11
    rax = t126;

    // 0x181544e86: sete cl
    rcx = t127;

    // 0x181544e9a: xor rdx, rsi
    rdx = t128;

    // 0x181544e9d: imul rdx, rsi
    rdx = t129;

    // 0x181544ea1: mov rcx, rdx
    rcx = v11321;

    // 0x181544ea4: shr rcx, 0x3c
    rcx = t130;

    // 0x181544ea8: mov rbx, rdx
    rbx = v11321;

    // 0x181544eab: shr rbx, 0x20
    rbx = t131;

    // 0x181544eaf: shr rbx, cl
    rbx = t132;

    // 0x181544eb2: xor rbx, rdx
    rbx = t133;

    // 0x181544eb5: imul rbx, rsi
    rbx = t134;

    // 0x181544eb9: xor rbx, r9
    rbx = t135;

    // 0x181544ec6: xor rcx, rbx
    rcx = t136;

    // 0x181544ed0: or rax, r10
    rax = t137;

    // 0x181544ed6: or rax, rcx
    rax = t138;

    // 0x181544ed9: setne r13b
    r13 = t139;

    // 0x181544ee7: mov r15, qword ptr [rbp - 0x80]
    r15 = v10485;

    // 0x181544eeb: mov rax, r15
    rax = v11413;

    // 0x181544eee: xor rax, rsi
    rax = v11411;

    // 0x181544ef5: mov rcx, rax
    rcx = v11424;

    // 0x181544efc: mov r9, rax
    r9 = v11424;

    // 0x181544f13: mov rbx, r15
    rbx = v11413;

    // 0x181544f16: xor rbx, r11
    rbx = v11460;

    // 0x181544f1d: mov rcx, rbx
    rcx = v11471;

    // 0x181544f24: mov rax, rbx
    rax = v11471;

    // 0x181544f46: mov r11, r15
    r11 = v11413;

    // 0x181544f49: xor r11, rsi
    r11 = v11522;

    // 0x181544f50: mov rcx, r11
    rcx = v11533;

    // 0x181544f57: mov rbx, r11
    rbx = v11533;

    // 0x181544f85: or r13, r14
    r13 = t140;

    // 0x181544f8f: imul rdi, r13
    rdi = t141;

    // 0x181544fa3: mov r9, r15
    r9 = v11413;

    // 0x181544fa6: xor r9, rsi
    r9 = v11629;

    // 0x181544fad: mov rcx, r9
    rcx = v11640;

    // 0x181544fb4: mov r11, r9
    r11 = v11640;

    // 0x181544feb: mov r10, r15
    r10 = v11413;

    // 0x181544fee: xor r10, r9
    r10 = v11715;

    // 0x181544ff5: mov rcx, r10
    rcx = v11726;

    // 0x181544ffc: mov r11, r10
    r11 = v11726;

    // 0x181545003: shr r11, cl
    r11 = v11741;

    // 0x181545008: mov rbx, rdx
    rbx = v11755;

    // 0x181545019: add rdi, qword ptr [rbp - 0xe0]
    rdi = t142;

    // 0x181545020: sub r11, rdi
    r11 = t143;

    // 0x18154502d: add r10, r11
    r10 = t144;

    // 0x18154503a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v10174;

    // 0x18154503e: mov r9, rdx
    r9 = v11821;

    // 0x181545041: xor r9, rsi
    r9 = v11819;

    // 0x181545048: mov rcx, r9
    rcx = v11832;

    // 0x18154504f: mov rax, r9
    rax = v11832;

    // 0x181545056: shr rax, cl
    rax = v11847;

    // 0x18154505d: add r10, rdi
    r10 = v11793;

    // 0x181545071: mov r9, rdx
    r9 = v11821;

    // 0x181545074: mov r11, rdx
    r11 = v11821;

    // 0x181545077: xor r9, rsi
    r9 = v11884;

    // 0x18154507e: mov rcx, r9
    rcx = v11897;

    // 0x181545085: mov rdi, r9
    rdi = v11897;

    // 0x181545099: mov r14, r8
    r14 = v11241;

    // 0x1815450a3: mov rdx, qword ptr [rbp - 0x30]
    rdx = v10680;

    // 0x1815450b3: sub rsi, r10
    rsi = t145;

    // 0x1815450bd: imul rsi, rcx
    rsi = v11963;

    // 0x1815450c1: mov r15, rsi
    r15 = v11984;

    // 0x1815450e2: mov rsi, r11
    rsi = v11888;

    // 0x1815450e5: xor r11, rax
    r11 = v12010;

    // 0x1815450ec: mov rcx, r11
    rcx = v12021;

    // 0x1815450f3: mov rbx, r11
    rbx = v12021;

    // 0x181545128: mov r11, rsi
    r11 = v12012;

    // 0x18154512b: xor r11, r9
    r11 = v12090;

    // 0x181545132: mov rcx, r11
    rcx = v12101;

    // 0x181545139: mov rbx, r11
    rbx = v12101;

    // 0x18154516d: mov r8, rcx
    r8 = v12175;

    // 0x181545181: mov rdx, rsi
    rdx = v12012;

    // 0x181545184: xor rdx, rax
    rdx = v12195;

    // 0x18154518b: mov rcx, rdx
    rcx = v12206;

    // 0x181545192: mov rsi, rdx
    rsi = v12206;

    // 0x1815451ad: mov rax, rsi
    rax = v12246;

    // 0x1815451b0: sub rax, r10
    rax = t146;

    // 0x1815451b3: sub rax, r15
    rax = t147;

    // 0x1815451b6: mov rbx, r15
    rbx = v11988;

    // 0x1815451ca: add rsi, rax
    rsi = t148;

    // 0x1815451d7: mov r15, qword ptr [rbp - 0x18]
    r15 = v9799;

    // 0x1815451db: mov rax, r15
    rax = v12307;

    // 0x1815451de: xor rax, rdx
    rax = t149;

    // 0x1815451e1: imul rax, rdx
    rax = t150;

    // 0x1815451e5: mov rcx, rax
    rcx = v12318;

    // 0x1815451e8: shr rcx, 0x3c
    rcx = t151;

    // 0x1815451ec: mov rdi, rax
    rdi = v12318;

    // 0x1815451ef: shr rdi, 0x20
    rdi = t152;

    // 0x1815451f3: shr rdi, cl
    rdi = t153;

    // 0x1815451f6: xor rdi, rax
    rdi = t154;

    // 0x181545203: mov r11, r15
    r11 = v12307;

    // 0x181545206: xor r11, r9
    r11 = t155;

    // 0x181545209: imul r11, r9
    r11 = t156;

    // 0x18154520d: mov rcx, r11
    rcx = v12365;

    // 0x181545210: shr rcx, 0x3c
    rcx = t157;

    // 0x181545214: mov rax, r11
    rax = v12365;

    // 0x181545217: shr rax, 0x20
    rax = t158;

    // 0x18154521b: shr rax, cl
    rax = t159;

    // 0x18154521e: imul rdi, rdx
    rdi = t160;

    // 0x181545222: xor rax, r11
    rax = t161;

    // 0x181545225: imul rax, r9
    rax = t162;

    // 0x181545236: add rbx, rsi
    rbx = v12282;

    // 0x181545239: add rbx, r10
    rbx = t163;

    // 0x181545246: sub rdx, rbx
    rdx = t164;

    // 0x181545257: xor rdi, rax
    rdi = t165;

    // 0x181545275: mov r9, r15
    r9 = v12307;

    // 0x181545278: xor r9, rdi
    r9 = t166;

    // 0x18154527b: imul r9, rdi
    r9 = t167;

    // 0x18154527f: mov rcx, r9
    rcx = v12497;

    // 0x181545282: shr rcx, 0x3c
    rcx = t168;

    // 0x181545286: mov r11, r9
    r11 = v12497;

    // 0x181545289: shr r11, 0x20
    r11 = t169;

    // 0x18154528d: shr r11, cl
    r11 = t170;

    // 0x181545290: xor r11, r9
    r11 = t171;

    // 0x181545293: imul r11, rdi
    r11 = t172;

    // 0x181545297: xor r11, rax
    r11 = t173;

    // 0x1815452b5: mov r9, r15
    r9 = v12307;

    // 0x1815452b8: mov r8, r15
    r8 = v12307;

    // 0x1815452bb: xor r9, rdi
    r9 = t174;

    // 0x1815452be: imul r9, rdi
    r9 = t175;

    // 0x1815452c2: mov rcx, r9
    rcx = v12571;

    // 0x1815452c5: shr rcx, 0x3c
    rcx = t176;

    // 0x1815452c9: mov r11, r9
    r11 = v12571;

    // 0x1815452cc: shr r11, 0x20
    r11 = t177;

    // 0x1815452d0: shr r11, cl
    r11 = t178;

    // 0x1815452d3: xor r11, r9
    r11 = t179;

    // 0x1815452d6: imul r11, rdi
    r11 = t180;

    // 0x1815452da: xor r11, rax
    r11 = t181;

    // 0x1815452ea: mov r12, qword ptr [rbp - 0x118]
    r12 = v8417;

    // 0x1815452f1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10660;

    // 0x1815452f5: mov rdi, qword ptr [rbp - 0x28]
    rdi = v10697;

    // 0x1815452fe: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11116;

    // 0x181545302: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11154;

    // 0x18154530a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v11171;

    // 0x18154530e: mov rdi, qword ptr [rbp - 0x110]
    rdi = v11198;

    // 0x18154531d: sete r9b
    r9 = t182;

    // 0x18154532f: xor r8, rdi
    r8 = t183;

    // 0x181545332: imul r8, rdi
    r8 = t184;

    // 0x181545336: mov rcx, r8
    rcx = v12674;

    // 0x181545339: shr rcx, 0x3c
    rcx = t185;

    // 0x18154533d: mov r15, r8
    r15 = v12674;

    // 0x181545340: shr r15, 0x20
    r15 = t186;

    // 0x181545344: shr r15, cl
    r15 = t187;

    // 0x181545347: xor r15, r8
    r15 = t188;

    // 0x18154534a: imul r15, rdi
    r15 = t189;

    // 0x18154534e: xor r15, rax
    r15 = t190;

    // 0x181545351: mov rax, r15
    rax = v12714;

    // 0x181545354: sub rax, r10
    rax = t191;

    // 0x181545357: sub rax, qword ptr [rbp - 0x108]
    rax = t192;

    // 0x18154535e: sub rax, rsi
    rax = v12731;

    // 0x181545361: sub rax, rdx
    rax = v12739;

    // 0x18154536e: add rcx, rax
    rcx = t193;

    // 0x181545371: add rbx, qword ptr [rbp - 0xe8]
    rbx = t194;

    // 0x181545378: add rbx, rdx
    rbx = v12765;

    // 0x181545385: add rdx, rbx
    rdx = t195;

    // 0x181545388: mov al, byte ptr [rbp - 1]
    rax = t196;

    // 0x18154538b: and al, byte ptr [rbp - 2]
    rax = t197;

    // 0x18154538e: and al, r9b
    rax = t198;

    // 0x181545391: movzx eax, al
    rax = t199;

    // 0x18154539e: mov rsi, rax
    rsi = v12811;

    // 0x1815453a5: add rdx, rcx
    rdx = v12783;

    // 0x1815453b2: mov dl, byte ptr [rbp - 5]
    rdx = t200;

    // 0x1815453b5: mov ecx, edx
    rcx = t201;

    // 0x1815453b7: or cl, byte ptr [rbp - 3]
    rcx = t202;

    // 0x1815453ba: or cl, al
    rcx = t202;

    // 0x1815453bc: mov rax, qword ptr [rbp - 0x90]
    rax = v9734;

    // 0x1815453c3: mov r11, qword ptr [rbp - 0x38]
    r11 = v10174;

    // 0x1815453c7: sub rax, r11
    rax = v12882;

    // 0x1815453ca: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v12448;

    // 0x1815453d1: or rsi, rdi
    rsi = v12894;

    // 0x1815453d4: mov rbx, rsi
    rbx = v12896;

    // 0x1815453e5: and cl, sil
    rcx = t203;

    // 0x1815453ec: mov r8, r10
    r8 = v12934;

    // 0x1815453ef: or r8, rbx
    r8 = v12903;

    // 0x1815453fa: add rax, r11
    rax = v12884;

    // 0x18154541c: add rcx, rax
    rcx = v12985;

    // 0x18154541f: imul rcx, qword ptr [rbp - 0x160]
    rcx = t204;

    // 0x181545443: add rcx, rax
    rcx = v13016;

    // 0x181545446: imul rcx, qword ptr [rbp - 0x60]
    rcx = t205;

    // 0x181545453: or r9, qword ptr [rbp - 0x128]
    r9 = v10343;

    // 0x18154545a: mov rax, qword ptr [rbp - 0x168]
    rax = v9786;

    // 0x181545461: sub rax, r14
    rax = v13055;

    // 0x181545464: mov r11, r9
    r11 = v13048;

    // 0x181545467: or r11, qword ptr [rbp - 0x40]
    r11 = v11971;

    // 0x18154546b: or r11, rbx
    r11 = v13067;

    // 0x18154546e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v12175;

    // 0x181545475: or r11, rdx
    r11 = v13074;

    // 0x181545478: mov rsi, qword ptr [rbp - 0x78]
    rsi = v11755;

    // 0x18154547c: or r11, rsi
    r11 = v13083;

    // 0x18154547f: imul r11, rax
    r11 = v13057;

    // 0x18154548d: mov rax, qword ptr [rbp - 0x18]
    rax = v9799;

    // 0x181545491: imul rbx, rax
    rbx = t206;

    // 0x181545495: sub rax, r14
    rax = v13105;

    // 0x181545498: mov rcx, r10
    rcx = v12934;

    // 0x18154549b: or rcx, rdi
    rcx = v12894;

    // 0x1815454a2: add r11, r14
    r11 = v13099;

    // 0x1815454a5: sub rbx, r14
    rbx = v13107;

    // 0x1815454ac: sub rbx, rcx
    rbx = v13140;

    // 0x1815454af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12811;

    // 0x1815454b7: add rbx, rax
    rbx = v13148;

    // 0x1815454c4: mov rax, qword ptr [rbp - 0x148]
    rax = v9576;

    // 0x1815454d3: add rdi, rax
    rdi = v13174;

    // 0x1815454f2: add rcx, rax
    rcx = v13209;

    // 0x1815454f5: imul rcx, qword ptr [rbp - 0x68]
    rcx = t207;

    // 0x1815454fe: mov rax, qword ptr [rbp - 0x98]
    rax = v9825;

    // 0x181545505: mov rcx, qword ptr [rbp - 0x178]
    rcx = v10046;

    // 0x18154550c: sub rax, rcx
    rax = v13234;

    // 0x181545513: add rax, rcx
    rax = v13236;

    // 0x18154551d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9838;

    // 0x181545524: mov rdi, qword ptr [rbp - 0x28]
    rdi = v12646;

    // 0x181545528: sub rcx, rdi
    rcx = v13269;

    // 0x18154552b: or r9, rsi
    r9 = v13090;

    // 0x18154552e: mov rax, r9
    rax = v13281;

    // 0x181545535: mov rsi, qword ptr [rbp - 0x158]
    rsi = v10313;

    // 0x18154553c: sub rsi, rdi
    rsi = v13294;

    // 0x18154553f: sub rsi, rax
    rsi = v13296;

    // 0x181545542: sub rcx, rax
    rcx = v13273;

    // 0x181545545: add rax, rdi
    rax = v13271;

    // 0x181545548: mov rdi, qword ptr [rbp - 0x40]
    rdi = v11971;

    // 0x18154554c: or rdi, rdx
    rdi = v13328;

    // 0x181545557: add rax, rsi
    rax = v13348;

    // 0x18154555a: sub rcx, rsi
    rcx = v13312;

    // 0x18154555d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12903;

    // 0x181545565: add rcx, rax
    rcx = v13352;

    // 0x18154556f: mov rax, qword ptr [rbp - 0xa8]
    rax = v9851;

    // 0x181545576: mov rcx, qword ptr [rbp - 0x170]
    rcx = v10238;

    // 0x18154557d: sub rax, rcx
    rax = v13393;

    // 0x181545584: add rax, rcx
    rax = v13395;

    // 0x18154558e: mov rax, qword ptr [rbp - 0x70]
    rax = v9864;

    // 0x181545592: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10485;

    // 0x181545596: sub rax, rcx
    rax = v13428;

    // 0x18154559c: or r10, rsi
    r10 = v13368;

    // 0x1815455a8: add r10, rcx
    r10 = v13430;

    // 0x1815455b4: mov rsi, qword ptr [rbp - 0x190]
    rsi = v9890;

    // 0x1815455bb: sub rsi, rdi
    rsi = v13481;

    // 0x1815455c3: mov r14, qword ptr [rbp - 0xb0]
    r14 = v9877;

    // 0x1815455ca: sbb r14, rcx
    r14 = v13493;

    // 0x1815455cd: mov al, byte ptr [rbp - 2]
    rax = t208;

    // 0x1815455d0: and al, byte ptr [rbp - 0x48]
    rax = t209;

    // 0x1815455d3: and al, byte ptr [rbp - 1]
    rax = t210;

    // 0x1815455d6: movzx r8d, al
    r8 = t211;

    // 0x1815455da: or r8d, dword ptr [rbp - 0xd0]
    r8 = t212;

    // 0x1815455e8: mov al, byte ptr [rbp - 3]
    rax = t213;

    // 0x1815455eb: or al, byte ptr [rbp - 4]
    rax = t213;

    // 0x1815455fd: or r10, r8
    r10 = v13531;

    // 0x181545600: mov rax, r14
    rax = v13495;

    // 0x18154560b: add r10, rdi
    r10 = v13479;

    // 0x181545626: mov rsi, qword ptr [rbp - 0x198]
    rsi = v9903;

    // 0x181545631: mov r14, qword ptr [rbp - 0x78]
    r14 = v11755;

    // 0x181545635: or r14, qword ptr [rbp - 0xd8]
    r14 = v11598;

    // 0x18154564a: mov rcx, r14
    rcx = v13635;

    // 0x181545651: add rcx, rdx
    rcx = v13622;

    // 0x181545666: add rdx, r14
    rdx = v13655;

    // 0x181545669: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13330;

    // 0x181545671: add rcx, rdx
    rcx = v13675;

    // 0x181545674: sub r14, rdx
    r14 = v13655;

    // 0x181545689: add rax, r14
    rax = v13687;

    // 0x18154568c: add r8, r14
    r8 = v13687;

    // 0x18154568f: mov r14, qword ptr [rbp - 0xc0]
    r14 = v12448;

    // 0x18154569a: add rcx, rax
    rcx = v13723;

    // 0x18154569d: sub r8, rax
    r8 = v13713;

    // 0x1815456a5: add r8, rcx
    r8 = v13727;

    // 0x1815456bb: mov rcx, qword ptr [rbp - 0x188]
    rcx = v10529;

    // 0x1815456cb: or r13, rcx
    r13 = v13765;

    // 0x1815456d4: mov rax, qword ptr [rbp - 0x180]
    rax = v10606;

    // 0x1815456f3: or r13, rax
    r13 = v13831;

    // 0x181545712: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v9916;

    // 0x181545719: add rdx, rcx
    rdx = t214;

    // 0x18154571c: add rcx, qword ptr [rbp - 0x1a0]
    rcx = v13862;

    // 0x181545727: add rax, r9
    rax = v13856;

    // 0x18154572a: sub rcx, r9
    rcx = v13876;

    // 0x18154572d: sub rdx, r9
    rdx = v13868;

    // 0x181545730: mov r9, rdi
    r9 = v13673;

    // 0x181545733: imul rcx, rdi
    rcx = v13896;

    // 0x18154573a: sub rdx, rcx
    rdx = t215;

    // 0x181545742: add rdx, rax
    rdx = v13918;

    // 0x18154574f: add rax, qword ptr [rbp - 0xe0]
    rax = t216;

    // 0x181545758: mov rsi, qword ptr [rbp - 0x138]
    rsi = v11370;

    // 0x18154575f: or rsi, qword ptr [rbp - 0x140]
    rsi = t217;

    // 0x181545766: mov r13, qword ptr [rbp - 0x50]
    r13 = v12835;

    // 0x18154576e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v12960;

    // 0x18154577a: mov rsi, qword ptr [rbp - 0x38]
    rsi = v12995;

    // 0x181545783: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13026;

    // 0x18154579f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v13184;

    // 0x1815457ab: mov rsi, qword ptr [rbp - 0x68]
    rsi = v13219;

    // 0x1815457b7: mov rsi, qword ptr [rbp - 0x98]
    rsi = v13250;

    // 0x1815457c6: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v13374;

    // 0x1815457d5: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v13409;

    // 0x1815457e4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13460;

    // 0x1815457f0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13597;

    // 0x181545817: sete cl
    rcx = t218;

    // 0x18154581a: mov rdx, qword ptr [rbp - 0x150]
    rdx = v11299;

    // 0x181545821: and edx, ecx
    rdx = t219;

    // 0x181545823: imul rdx, rax
    rdx = t220;

    // 0x181545831: sub rax, rdx
    rax = t221;

    // 0x181545834: imul rax, qword ptr [rbp - 0x130]
    rax = v14188;

    // 0x18154583c: add rax, rdx
    rax = t222;

    // 0x181545849: add rcx, qword ptr [rbp - 0x28]
    rcx = v14208;

    // 0x18154584d: mov rdx, rax
    rdx = v14200;

    // 0x181545850: neg rdx
    rdx = t223;

    // 0x181545853: mov rsi, rdx
    rsi = v14220;

    // 0x181545856: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v9563;

    // 0x18154585d: sub rsi, rdi
    rsi = t224;

    // 0x181545860: add rcx, rsi
    rcx = t225;

    // 0x181545863: imul rcx, r9
    rcx = v14240;

    // 0x181545867: mov r11, r9
    r11 = v13912;

    // 0x18154586a: sub rdx, rcx
    rdx = t226;

    // 0x181545877: add rsi, rdx
    rsi = t227;

    // 0x18154587e: sub r15, rax
    r15 = t228;

    // 0x181545881: sub r15, rcx
    r15 = t229;

    // 0x181545884: sub r15, rsi
    r15 = v14284;

    // 0x181545891: add rdx, r15
    rdx = t230;

    // 0x181545894: add rax, rdi
    rax = t231;

    // 0x181545897: add rax, rcx
    rax = t232;

    // 0x18154589a: add rax, rsi
    rax = v14318;

    // 0x1815458a7: add rcx, rax
    rcx = t233;

    // 0x1815458aa: mov r10, qword ptr [rbp - 0x10]
    r10 = v12811;

    // 0x1815458b2: add rcx, rdx
    rcx = v14336;

    // 0x1815458fc: mov rdx, rdi
    rdx = v14230;

    // 0x1815458ff: mov r9, qword ptr [rbp - 0x1b0]
    r9 = v9760;

    // 0x181545916: add rcx, rax
    rcx = v14427;

    // 0x18154592b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v11598;

    // 0x181545932: imul rax, rcx
    rax = t234;

    // 0x181545940: imul rdx, rcx
    rdx = t235;

    // 0x18154594e: add rcx, rdx
    rcx = t236;

    // 0x181545956: sub rdx, rcx
    rdx = v14464;

    // 0x181545963: add rsi, rdx
    rsi = t237;

    // 0x181545966: imul rsi, r11
    rsi = v14492;

    // 0x18154596a: sub rdx, rsi
    rdx = t238;

    // 0x181545977: add rdi, rdx
    rdi = t239;

    // 0x18154597e: sub rdx, rdi
    rdx = v14504;

    // 0x18154598b: add r8, rdx
    r8 = t240;

    // 0x181545992: add rax, r9
    rax = t241;

    // 0x181545995: add rax, rcx
    rax = v14548;

    // 0x181545998: add rax, rsi
    rax = t242;

    // 0x18154599b: add rax, rdi
    rax = v14564;

    // 0x18154599e: add rax, r8
    rax = v14572;

    // 0x1815459ab: add rcx, rax
    rcx = t243;

    // 0x1815459ae: add rcx, r13
    rcx = t244;

    // 0x1815459b8: pop rbp
    rbp = v9536;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14380;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14435;

    // 0x180390c4e: mov rsp, r12
    rsp = v12628;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t245;
    zmm0 = t246;
    zmm0 = t247;
    zmm0 = t248;
    zmm0 = t249;
    zmm0 = t250;
    zmm0 = t251;

    // 0x180390c85: mov r12, rsp
    r12 = v15423;

    // 0x180ea8c73: mov rax, qword ptr [r12]
    rax = v13972;

    // 0x180ea8c81: add rcx, rax
    rcx = t252;

    // 0x180ea8c92: add rdx, rax
    rdx = t253;

    // 0x180ea8c9d: add rcx, qword ptr [r12 + 0x50]
    rcx = t254;

    // 0x180ea8cac: add rax, rcx
    rax = t255;

    // 0x180e0056f: mov rbp, rsp
    rbp = v15515;

    // 0x180e00586: mov r11, qword ptr [r12 + 0x1a0]
    r11 = v15476;

    // 0x180e00598: xor rdx, r11
    rdx = t256;

    // 0x180e005a2: sub rcx, r8
    rcx = v15552;

    // 0x180e005a9: sub rcx, rdx
    rcx = t257;

    // 0x180e005ac: mov r9, rdx
    r9 = v15545;

    // 0x180e005b9: add rax, rcx
    rax = t258;

    // 0x180e005cb: seta dl
    rdx = t259;

    // 0x180e005ce: mov edi, edx
    rdi = t260;

    // 0x180e005e3: seta r14b
    r14 = t261;

    // 0x180e005f9: setb cl
    rcx = t262;

    // 0x180e00600: or cl, dil
    rcx = t263;

    // 0x180e00603: movzx ecx, cl
    rcx = t264;

    // 0x180e0060d: imul rax, rcx
    rax = t265;

    // 0x180e00611: add r9, r8
    r9 = v15581;

    // 0x180e0061e: mov rsi, r13
    rsi = v15537;

    // 0x180e00621: xor rsi, rdx
    rsi = v15700;

    // 0x180e00628: mov rcx, rsi
    rcx = v15711;

    // 0x180e0062f: mov rdi, rsi
    rdi = v15711;

    // 0x180e00639: add r9, rax
    r9 = t266;

    // 0x180e00651: mov rdx, r13
    rdx = v15537;

    // 0x180e00654: xor rdx, rax
    rdx = v15770;

    // 0x180e0065b: mov rcx, rdx
    rcx = v15781;

    // 0x180e00662: mov rsi, rdx
    rsi = v15781;

    // 0x180e00676: mov r9, rdi
    r9 = v15766;

    // 0x180e00690: mov rsi, r13
    rsi = v15537;

    // 0x180e00693: xor rsi, rax
    rsi = v15839;

    // 0x180e0069a: mov rcx, rsi
    rcx = v15850;

    // 0x180e006a1: mov rdi, rsi
    rdi = v15850;

    // 0x180e006db: mov rsi, r13
    rsi = v15537;

    // 0x180e006de: xor rsi, rdx
    rsi = v15933;

    // 0x180e006e5: mov rcx, rsi
    rcx = v15944;

    // 0x180e006ec: mov rdi, rsi
    rdi = v15944;

    // 0x180e0072a: seta al
    rax = t267;

    // 0x180e00737: mov rdi, r8
    rdi = v15539;

    // 0x180e0073a: xor rdi, rsi
    rdi = v16042;

    // 0x180e00741: mov rcx, rdi
    rcx = v16053;

    // 0x180e00748: mov rdx, rdi
    rdx = v16053;

    // 0x180e0075f: mov r9, r8
    r9 = v15539;

    // 0x180e00762: mov r10, r8
    r10 = v15539;

    // 0x180e00765: xor r9, rdi
    r9 = v16089;

    // 0x180e0076c: mov rcx, r9
    rcx = v16102;

    // 0x180e00773: mov r8, r9
    r8 = v16102;

    // 0x180e00795: mov rdi, r10
    rdi = v16093;

    // 0x180e0079c: xor rdi, rsi
    rdi = v16153;

    // 0x180e007a3: mov rcx, rdi
    rcx = v16175;

    // 0x180e007aa: mov r9, rdi
    r9 = v16175;

    // 0x180e007c1: mov rbx, rcx
    rbx = v16206;

    // 0x180e007d5: mov r15, r8
    r15 = v16142;

    // 0x180e007ec: mov r8, rcx
    r8 = v16259;

    // 0x180e00800: mov rsi, r10
    rsi = v16093;

    // 0x180e00803: xor rsi, rdx
    rsi = v16279;

    // 0x180e0080a: mov rcx, rsi
    rcx = v16290;

    // 0x180e00811: mov rdi, rsi
    rdi = v16290;

    // 0x180e00839: mov ecx, r11d
    rcx = t268;

    // 0x180e0083c: and ecx, eax
    rcx = t269;

    // 0x180e00842: mov rcx, r8
    rcx = v16266;

    // 0x180e00863: mov rdx, r13
    rdx = v15537;

    // 0x180e00866: xor rdx, rax
    rdx = v16417;

    // 0x180e0086d: mov rcx, rdx
    rcx = v16428;

    // 0x180e00874: mov rsi, rdx
    rsi = v16428;

    // 0x180e0087b: shr rsi, cl
    rsi = v16443;

    // 0x180e00888: mov r9, r13
    r9 = v15537;

    // 0x180e0088b: xor r9, rdi
    r9 = v16457;

    // 0x180e00892: mov rcx, r9
    rcx = v16468;

    // 0x180e00899: mov r10, r9
    r10 = v16468;

    // 0x180e008cf: mov rdi, r13
    rdi = v15537;

    // 0x180e008d2: xor rdi, rdx
    rdi = v16535;

    // 0x180e008d9: mov rcx, rdi
    rcx = v16557;

    // 0x180e008e0: mov r9, rdi
    r9 = v16557;

    // 0x180e00912: mov r9, r13
    r9 = v15537;

    // 0x180e00915: xor r9, rdi
    r9 = v16624;

    // 0x180e0091c: mov rcx, r9
    rcx = v16635;

    // 0x180e00923: mov r10, r9
    r10 = v16635;

    // 0x180e00947: mov r13, r11
    r13 = v15541;

    // 0x180e0094a: mov edi, r13d
    rdi = t270;

    // 0x180e0094d: mov r15, r14
    r15 = v15639;

    // 0x180e00950: and dil, r15b
    rdi = t271;

    // 0x180e0095b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v14011;

    // 0x180e0096d: mov r11, rcx
    r11 = v16728;

    // 0x180e00970: mov rdx, rcx
    rdx = v16728;

    // 0x180e00973: xor r11, r10
    r11 = t272;

    // 0x180e00976: imul r11, r10
    r11 = t273;

    // 0x180e0097a: mov rcx, r11
    rcx = v16743;

    // 0x180e0097d: shr rcx, 0x3c
    rcx = t274;

    // 0x180e00981: mov r9, r11
    r9 = v16743;

    // 0x180e00984: shr r9, 0x20
    r9 = t275;

    // 0x180e00988: shr r9, cl
    r9 = t276;

    // 0x180e00995: xor r9, r11
    r9 = t277;

    // 0x180e00998: imul r9, r10
    r9 = t278;

    // 0x180e0099c: mov rbx, r9
    rbx = v16797;

    // 0x180e009a9: mov r10, rdx
    r10 = v16734;

    // 0x180e009ac: mov r9, rdx
    r9 = v16734;

    // 0x180e009af: xor r10, rax
    r10 = t279;

    // 0x180e009b2: imul r10, rax
    r10 = t280;

    // 0x180e009b6: mov rcx, r10
    rcx = v16816;

    // 0x180e009b9: shr rcx, 0x3c
    rcx = t281;

    // 0x180e009bd: mov r11, r10
    r11 = v16816;

    // 0x180e009c0: shr r11, 0x20
    r11 = t282;

    // 0x180e009c4: shr r11, cl
    r11 = t283;

    // 0x180e009c7: xor r11, r10
    r11 = t284;

    // 0x180e009ca: imul r11, rax
    r11 = t285;

    // 0x180e009ce: mov esi, dword ptr [rbp - 8]
    rsi = t286;

    // 0x180e009d1: mov r10d, esi
    r10 = t286;

    // 0x180e009d4: and r10b, r13b
    r10 = t287;

    // 0x180e009db: xor r11, rbx
    r11 = t288;

    // 0x180e009eb: sete dl
    rdx = t289;

    // 0x180e009fb: mov r11, r9
    r11 = v16807;

    // 0x180e00a05: xor r11, rax
    r11 = t290;

    // 0x180e00a08: imul r11, rax
    r11 = t291;

    // 0x180e00a0c: mov rcx, r11
    rcx = v16924;

    // 0x180e00a0f: shr rcx, 0x3c
    rcx = t292;

    // 0x180e00a13: mov r14, r11
    r14 = v16924;

    // 0x180e00a16: shr r14, 0x20
    r14 = t293;

    // 0x180e00a1a: shr r14, cl
    r14 = t294;

    // 0x180e00a1d: xor r14, r11
    r14 = t295;

    // 0x180e00a20: imul r14, rax
    r14 = t296;

    // 0x180e00a24: xor r14, rbx
    r14 = t297;

    // 0x180e00a27: mov r8, rbx
    r8 = v16801;

    // 0x180e00a3e: sete bl
    rbx = t298;

    // 0x180e00a4e: mov r11, r9
    r11 = v16807;

    // 0x180e00a51: xor r11, rax
    r11 = t299;

    // 0x180e00a54: imul r11, rax
    r11 = t300;

    // 0x180e00a58: mov rcx, r11
    rcx = v17011;

    // 0x180e00a5b: shr rcx, 0x3c
    rcx = t301;

    // 0x180e00a5f: mov r14, r11
    r14 = v17011;

    // 0x180e00a62: shr r14, 0x20
    r14 = t302;

    // 0x180e00a66: shr r14, cl
    r14 = t303;

    // 0x180e00a69: xor r14, r11
    r14 = t304;

    // 0x180e00a6c: imul r14, rax
    r14 = t305;

    // 0x180e00a70: xor r14, r8
    r14 = t306;

    // 0x180e00a80: sete cl
    rcx = t307;

    // 0x180e00a86: mov eax, ebx
    rax = t308;

    // 0x180e00a88: and al, dl
    rax = t309;

    // 0x180e00a8a: and al, cl
    rax = t310;

    // 0x180e00a8c: movzx ecx, al
    rcx = t311;

    // 0x180e00a8f: and ecx, esi
    rcx = t312;

    // 0x180e00a95: movzx eax, r10b
    rax = t313;

    // 0x180e00a9d: or rcx, rax
    rcx = t314;

    // 0x180e00aa7: mov rax, qword ptr [rbp - 0x28]
    rax = v16005;

    // 0x180e00aab: or rax, qword ptr [rbp - 0x30]
    rax = v16361;

    // 0x180e00aaf: movzx edx, dil
    rdx = t315;

    // 0x180e00ab7: or rax, rdx
    rax = t316;

    // 0x180e00aba: or rax, rcx
    rax = t317;

    // 0x180e00abd: or r15, qword ptr [rbp - 0x38]
    r15 = v16399;

    // 0x180e00ac1: or r15, rax
    r15 = v17178;

    // 0x180e00ace: imul rax, r15
    rax = t318;

    // 0x180e00ae3: add rcx, rax
    rcx = t319;

    // 0x180e00ae6: mov r8, rcx
    r8 = v17218;

    // 0x180e00af3: imul rax, r15
    rax = t320;

    // 0x180e00b01: add rcx, rax
    rcx = t321;

    // 0x180e00b04: mov rdx, rcx
    rdx = v17236;

    // 0x180e00b11: xor rcx, r13
    rcx = t322;

    // 0x180e00b14: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15554;

    // 0x180e00b18: mov rax, rbx
    rax = v17255;

    // 0x180e00b1b: sub rax, rcx
    rax = t323;

    // 0x180e00b28: add rdi, rax
    rdi = t324;

    // 0x180e00b2b: mov rsi, qword ptr [rbp - 0x108]
    rsi = v15675;

    // 0x180e00b32: imul rdi, rsi
    rdi = t325;

    // 0x180e00b36: add rcx, qword ptr [rbp - 0x20]
    rcx = v17248;

    // 0x180e00b3a: add rcx, rdi
    rcx = t326;

    // 0x180e00b3d: imul r8, qword ptr [r12 + 0xc0]
    r8 = t327;

    // 0x180e00b67: mov r9, qword ptr [rbp - 0x78]
    r9 = v15537;

    // 0x180e00b6b: mov r14, r9
    r14 = v17331;

    // 0x180e00b78: mov r15, r9
    r15 = v17331;

    // 0x180e00b8d: or r10, rax
    r10 = v17344;

    // 0x180e00b90: mov rax, qword ptr [r12]
    rax = v15455;

    // 0x180e00ba4: mov rax, qword ptr [r12 + 0x78]
    rax = v7864;

    // 0x180e00bad: mov rax, qword ptr [r12 + 0xa0]
    rax = v13132;

    // 0x180e00c0c: mov rax, qword ptr [r12 + 0x198]
    rax = v14350;

    // 0x180e00c25: mov rax, qword ptr [rbp - 0x18]
    rax = v15740;

    // 0x180e00c45: mov r13, r8
    r13 = v17534;

    // 0x180e00c4b: mov rdx, rsi
    rdx = v17277;

    // 0x180e00c4e: imul r13, rsi
    r13 = t328;

    // 0x180e00c78: or r14, r10
    r14 = v17575;

    // 0x180e00c7e: imul r8, rdx
    r8 = t329;

    // 0x180e00c96: mov r11, qword ptr [rbp - 0x40]
    r11 = v16698;

    // 0x180e00c9a: xor rcx, r11
    rcx = t330;

    // 0x180e00c9d: sub rbx, rcx
    rbx = t331;

    // 0x180e00caa: add rsi, rbx
    rsi = t332;

    // 0x180e00cad: imul rsi, rdx
    rsi = t333;

    // 0x180e00cb1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v16093;

    // 0x180e00cb5: add rcx, rdx
    rcx = v17660;

    // 0x180e00cb8: add rcx, rsi
    rcx = t334;

    // 0x180e00cc5: mov r8, qword ptr [rbp - 0x70]
    r8 = v17444;

    // 0x180e00ce5: mov rsi, r9
    rsi = v17331;

    // 0x180e00ce8: xor rsi, rax
    rsi = v17729;

    // 0x180e00cef: mov rcx, rsi
    rcx = v17740;

    // 0x180e00cf6: mov r13, rsi
    r13 = v17740;

    // 0x180e00d3b: mov rdi, rdx
    rdi = v17689;

    // 0x180e00d3e: xor rdi, rsi
    rdi = v17815;

    // 0x180e00d45: mov rcx, rdi
    rcx = v17826;

    // 0x180e00d4c: mov r10, rdi
    r10 = v17826;

    // 0x180e00d6e: sub rcx, rax
    rcx = v17873;

    // 0x180e00d71: imul rcx, qword ptr [rbp - 0x30]
    rcx = t335;

    // 0x180e00d76: add rcx, rax
    rcx = v17883;

    // 0x180e00d79: sub r10, rcx
    r10 = t336;

    // 0x180e00d86: add r8, r10
    r8 = t337;

    // 0x180e00d8e: add r8, rcx
    r8 = v17887;

    // 0x180e00d9b: mov rsi, r9
    rsi = v17331;

    // 0x180e00d9e: xor rsi, rax
    rsi = v17925;

    // 0x180e00da5: mov rcx, rsi
    rcx = v17936;

    // 0x180e00dac: mov rdi, rsi
    rdi = v17936;

    // 0x180e00dce: sub rax, r8
    rax = t338;

    // 0x180e00dd1: imul rax, qword ptr [rbp - 0x48]
    rax = t339;

    // 0x180e00dd6: sub rdi, r8
    rdi = t340;

    // 0x180e00dd9: sub rdi, rax
    rdi = t341;

    // 0x180e00de6: mov r14, qword ptr [rbp - 0xa0]
    r14 = v16807;

    // 0x180e00ded: mov r10, r14
    r10 = v18015;

    // 0x180e00df0: xor r10, rsi
    r10 = t342;

    // 0x180e00df3: imul r10, rsi
    r10 = t343;

    // 0x180e00df7: mov rcx, r10
    rcx = v18026;

    // 0x180e00dfa: shr rcx, 0x3c
    rcx = t344;

    // 0x180e00dfe: mov rbx, r10
    rbx = v18026;

    // 0x180e00e01: shr rbx, 0x20
    rbx = t345;

    // 0x180e00e05: shr rbx, cl
    rbx = t346;

    // 0x180e00e12: add rcx, rdi
    rcx = t347;

    // 0x180e00e15: xor rbx, r10
    rbx = t348;

    // 0x180e00e18: imul rbx, rsi
    rbx = t349;

    // 0x180e00e1c: xor rbx, qword ptr [rbp - 0xa8]
    rbx = t350;

    // 0x180e00e23: mov rdi, qword ptr [rbp - 0x90]
    rdi = v16772;

    // 0x180e00e2e: lea rdx, [rax + rcx]
    rdx = v17993;

    // 0x180e00e32: add rdx, r8
    rdx = t351;

    // 0x180e00e35: mov rsi, rbx
    rsi = v18076;

    // 0x180e00e38: sub rsi, r8
    rsi = t352;

    // 0x180e00e3b: sub rsi, rax
    rsi = t353;

    // 0x180e00e3e: sub rsi, rcx
    rsi = v18109;

    // 0x180e00e4b: sub rax, rdx
    rax = t354;

    // 0x180e00e4e: imul rax, qword ptr [rbp - 0x50]
    rax = t355;

    // 0x180e00e53: sub rsi, rax
    rsi = t356;

    // 0x180e00e60: add rcx, rsi
    rcx = t357;

    // 0x180e00e63: add rdx, qword ptr [rbp - 0x58]
    rdx = t358;

    // 0x180e00e67: add rdx, rax
    rdx = t359;

    // 0x180e00e74: add r10, rdx
    r10 = t360;

    // 0x180e00e77: imul rcx, qword ptr [rbp - 0x60]
    rcx = t361;

    // 0x180e00e7c: add r10, rcx
    r10 = t362;

    // 0x180e00e94: mov eax, r11d
    rax = t363;

    // 0x180e00e97: xor al, 1
    rax = t364;

    // 0x180e00ea5: or r15, r9
    r15 = v18216;

    // 0x180e00ea8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v17418;

    // 0x180e00eac: sub rdx, r15
    rdx = t365;

    // 0x180e00eaf: movzx r8d, al
    r8 = t366;

    // 0x180e00eb3: mov ecx, r8d
    rcx = t366;

    // 0x180e00eb6: and ecx, 1
    rcx = t367;

    // 0x180e00eb9: or rcx, qword ptr [rbp - 0x68]
    rcx = t368;

    // 0x180e00ebd: mov r9, rdi
    r9 = v18083;

    // 0x180e00ec0: or rcx, rdi
    rcx = v18287;

    // 0x180e00ec3: mov r11, qword ptr [rbp - 0xc0]
    r11 = v17129;

    // 0x180e00eca: or rcx, r11
    rcx = t369;

    // 0x180e00ecd: mov rax, rdx
    rax = v18265;

    // 0x180e00ed0: imul rax, rcx
    rax = t370;

    // 0x180e00ed4: add rax, r15
    rax = t371;

    // 0x180e00ed7: mov r15, rax
    r15 = v18318;

    // 0x180e00eda: mov rax, qword ptr [rbp - 0x88]
    rax = v17431;

    // 0x180e00ee1: sub r14, rax
    r14 = t372;

    // 0x180e00ee4: imul r14, rcx
    r14 = t373;

    // 0x180e00ee8: mov rsi, r14
    rsi = v18338;

    // 0x180e00eeb: mov rdx, qword ptr [rbp - 0x118]
    rdx = v16339;

    // 0x180e00ef9: add rsi, rax
    rsi = t374;

    // 0x180e00efc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v17511;

    // 0x180e00f03: sub rax, rdi
    rax = t375;

    // 0x180e00f06: mov ecx, r8d
    rcx = t366;

    // 0x180e00f09: mov r14b, byte ptr [rbp - 0x10]
    r14 = t376;

    // 0x180e00f0d: or cl, r14b
    rcx = t377;

    // 0x180e00f2b: or dl, r14b
    rdx = t378;

    // 0x180e00f2e: and dl, cl
    rdx = t379;

    // 0x180e00f30: mov r15, qword ptr [rbp - 0x48]
    r15 = v17158;

    // 0x180e00f34: mov rcx, r15
    rcx = v18438;

    // 0x180e00f37: or rcx, r9
    rcx = v18440;

    // 0x180e00f3a: or rcx, r11
    rcx = t380;

    // 0x180e00f3d: movzx edx, dl
    rdx = t381;

    // 0x180e00f40: or rcx, rdx
    rcx = t382;

    // 0x180e00f43: imul rcx, rax
    rcx = t383;

    // 0x180e00f47: add rcx, rdi
    rcx = t384;

    // 0x180e00f5c: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t385;

    // 0x180e00f6e: add rdx, rcx
    rdx = t386;

    // 0x180e00f88: mov r14, qword ptr [rbp - 0xb0]
    r14 = v17470;

    // 0x180e00f8f: sub r14, rdx
    r14 = v18525;

    // 0x180e00f97: mov rax, qword ptr [rbp - 0xb8]
    rax = v17457;

    // 0x180e00f9e: sbb rax, rsi
    rax = v18537;

    // 0x180e00fa1: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v17299;

    // 0x180e00fb0: mov cl, byte ptr [rbp - 1]
    rcx = t387;

    // 0x180e00fb3: and cl, byte ptr [rbp - 2]
    rcx = t388;

    // 0x180e00fb6: and cl, byte ptr [rbp - 3]
    rcx = t389;

    // 0x180e00fb9: movzx edi, cl
    rdi = t390;

    // 0x180e00fbc: and edi, dword ptr [rbp - 8]
    rdi = t391;

    // 0x180e00fbf: or r8b, byte ptr [rbp - 0x68]
    r8 = t392;

    // 0x180e00fc3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17116;

    // 0x180e00fc7: or cl, r8b
    rcx = t393;

    // 0x180e00fca: movzx ecx, cl
    rcx = t394;

    // 0x180e00fcd: and ecx, 1
    rcx = t395;

    // 0x180e00fd0: or rcx, r9
    rcx = v18609;

    // 0x180e00fd3: or rcx, rdi
    rcx = t396;

    // 0x180e00fda: mov rdi, r14
    rdi = v18527;

    // 0x180e00fe1: add rdi, rdx
    rdi = v18523;

    // 0x180e01001: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v17498;

    // 0x180e01008: sub rdx, rsi
    rdx = v18682;

    // 0x180e01010: mov r10, qword ptr [rbp - 0xe0]
    r10 = v17485;

    // 0x180e01017: sbb r10, rdi
    r10 = v18694;

    // 0x180e0101a: mov rax, qword ptr [rbp - 0xf0]
    rax = v17314;

    // 0x180e01029: mov rax, rcx
    rax = v18623;

    // 0x180e01033: or r10, rdx
    r10 = v18720;

    // 0x180e01036: add rax, rsi
    rax = v18680;

    // 0x180e01063: xor rcx, qword ptr [rbp - 0x40]
    rcx = t397;

    // 0x180e01067: mov rsi, qword ptr [rbp - 0x28]
    rsi = v16005;

    // 0x180e0106f: mov rdi, qword ptr [rbp - 0x58]
    rdi = v17392;

    // 0x180e01073: add rax, rdi
    rax = v18798;

    // 0x180e01076: sub rcx, rax
    rcx = t398;

    // 0x180e01083: add rdx, rcx
    rdx = t399;

    // 0x180e01090: add rcx, rax
    rcx = t400;

    // 0x180e01093: imul rdx, r11
    rdx = t401;

    // 0x180e01097: add rcx, rdx
    rcx = t402;

    // 0x180e010ac: add rax, rbx
    rax = t403;

    // 0x180e010af: imul rax, qword ptr [rbp - 0x60]
    rax = t404;

    // 0x180e010b4: mov r10, qword ptr [rbp - 0xf8]
    r10 = v17405;

    // 0x180e010bb: mov rdx, rdi
    rdx = v18798;

    // 0x180e010be: add rdx, r10
    rdx = t405;

    // 0x180e010cb: add rcx, rdx
    rcx = t406;

    // 0x180e010ce: add rcx, rax
    rcx = t407;

    // 0x180e010e3: mov rcx, rsi
    rcx = v18792;

    // 0x180e010ea: mov rsi, qword ptr [rbp - 0x38]
    rsi = v16399;

    // 0x180e010ee: or rsi, qword ptr [rbp - 0x30]
    rsi = v16361;

    // 0x180e0110a: add rcx, rdx
    rcx = v18937;

    // 0x180e0110d: imul rcx, rsi
    rcx = t408;

    // 0x180e01111: sub rdx, rcx
    rdx = t409;

    // 0x180e0111e: add rsi, rdx
    rsi = t410;

    // 0x180e01121: imul rsi, r15
    rsi = t411;

    // 0x180e01125: sub rdx, rsi
    rdx = t412;

    // 0x180e01132: add rdi, rdx
    rdi = t413;

    // 0x180e01139: sub rdx, rdi
    rdx = v18973;

    // 0x180e01146: add r9, rdx
    r9 = t414;

    // 0x180e01149: imul r9, r11
    r9 = t415;

    // 0x180e0114d: add rax, r10
    rax = v18873;

    // 0x180e01150: add rax, rcx
    rax = t416;

    // 0x180e01153: add rax, rsi
    rax = t417;

    // 0x180e01156: add rax, rdi
    rax = v19033;

    // 0x180e01159: add rax, r9
    rax = t418;

    // 0x180e01166: add rcx, rax
    rcx = t419;

    // 0x180e01169: add rcx, qword ptr [rbp - 0x18]
    rcx = t420;

    // 0x180e01174: pop rbp
    rbp = v14614;

    // 0x1803d72e2: mov rsp, r12
    rsp = v15432;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13998;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18326;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18353;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v18471;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v18506;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14059;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = 0x0;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18704;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803d72f2: ret
    rsp = 0x7fff001ff1c0;

    // 0x180395d1d: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x5d;
    *(uint64_t*)0x7fff001fee38 = 0x180395d22;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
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
    *(uint8_t*)0x7fff001fee7f = t428;
    *(uint8_t*)0x7fff001fee7e = t429;
    *(uint8_t*)0x7fff001fee7d = t430;
    *(uint8_t*)0x7fff001fee7c = t431;
    *(uint8_t*)0x7fff001fee7b = t432;
    *(uint8_t*)0x7fff001fee7a = t433;
    *(uint8_t*)0x7fff001fee79 = t434;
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
    *(uint8_t*)0x7fff001fee27 = t435;
    *(uint8_t*)0x7fff001fee26 = t436;
    *(uint8_t*)0x7fff001fee25 = t437;
    *(uint8_t*)0x7fff001fee24 = t438;
    *(uint8_t*)0x7fff001fee23 = t439;
    *(uint8_t*)0x7fff001fee22 = t440;
    *(uint8_t*)0x7fff001fee21 = t441;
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
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t442;
    *(uint8_t*)0x7fff001feebe = t443;
    *(uint8_t*)0x7fff001feebd = t444;
    *(uint8_t*)0x7fff001feebc = t445;
    *(uint8_t*)0x7fff001feebb = t446;
    *(uint8_t*)0x7fff001feeba = t447;
    *(uint8_t*)0x7fff001feeb9 = t448;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t449;
    *(uint8_t*)0x7fff001feec6 = t450;
    *(uint8_t*)0x7fff001feec5 = t451;
    *(uint8_t*)0x7fff001feec4 = t452;
    *(uint8_t*)0x7fff001feec3 = t453;
    *(uint8_t*)0x7fff001feec2 = t454;
    *(uint8_t*)0x7fff001feec1 = t455;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t456;
    *(uint8_t*)0x7fff001feee6 = t457;
    *(uint8_t*)0x7fff001feee5 = t458;
    *(uint8_t*)0x7fff001feee4 = t459;
    *(uint8_t*)0x7fff001feee3 = t460;
    *(uint8_t*)0x7fff001feee2 = t461;
    *(uint8_t*)0x7fff001feee1 = t462;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t463;
    *(uint8_t*)0x7fff001feefe = t464;
    *(uint8_t*)0x7fff001feefd = t465;
    *(uint8_t*)0x7fff001feefc = t466;
    *(uint8_t*)0x7fff001feefb = t467;
    *(uint8_t*)0x7fff001feefa = t468;
    *(uint8_t*)0x7fff001feef9 = t469;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t470;
    *(uint8_t*)0x7fff001fef0e = t471;
    *(uint8_t*)0x7fff001fef0d = t472;
    *(uint8_t*)0x7fff001fef0c = t473;
    *(uint8_t*)0x7fff001fef0b = t474;
    *(uint8_t*)0x7fff001fef0a = t475;
    *(uint8_t*)0x7fff001fef09 = t476;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t477;
    *(uint8_t*)0x7fff001fef36 = t478;
    *(uint8_t*)0x7fff001fef35 = t479;
    *(uint8_t*)0x7fff001fef34 = t480;
    *(uint8_t*)0x7fff001fef33 = t481;
    *(uint8_t*)0x7fff001fef32 = t482;
    *(uint8_t*)0x7fff001fef31 = t483;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t491;
    *(uint8_t*)0x7fff001fef7e = t492;
    *(uint8_t*)0x7fff001fef7d = t493;
    *(uint8_t*)0x7fff001fef7c = t494;
    *(uint8_t*)0x7fff001fef7b = t495;
    *(uint8_t*)0x7fff001fef7a = t496;
    *(uint8_t*)0x7fff001fef79 = t497;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t498;
    *(uint8_t*)0x7fff001fefbe = t499;
    *(uint8_t*)0x7fff001fefbd = t500;
    *(uint8_t*)0x7fff001fefbc = t501;
    *(uint8_t*)0x7fff001fefbb = t502;
    *(uint8_t*)0x7fff001fefba = t503;
    *(uint8_t*)0x7fff001fefb9 = t504;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180395d2c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18003aef6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18003af07: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1809672e0: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1809672ef: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x180967300: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t505;
    *(uint8_t*)0x7fff001fedb6 = t506;
    *(uint8_t*)0x7fff001fedb5 = t507;
    *(uint8_t*)0x7fff001fedb4 = t508;
    *(uint8_t*)0x7fff001fedb3 = t509;
    *(uint8_t*)0x7fff001fedb2 = t510;
    *(uint8_t*)0x7fff001fedb1 = t511;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x180967309: mov qword ptr [rbp - 0x168], rax
    *(uint64_t*)0x7fff001fecc8 = v2820;

    // 0x180967331: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1f2d4cda0f490e;

    // 0x180967334: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x180967369: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t512;
    *(uint8_t*)0x7fff001fed06 = t513;
    *(uint8_t*)0x7fff001fed05 = t514;
    *(uint8_t*)0x7fff001fed04 = t515;
    *(uint8_t*)0x7fff001fed03 = t516;
    *(uint8_t*)0x7fff001fed02 = t517;
    *(uint8_t*)0x7fff001fed01 = t518;
    *(uint64_t*)0x7fff001fed00 = v2910;

    // 0x180967377: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x180967386: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t519;
    *(uint8_t*)0x7fff001fecfe = t520;
    *(uint8_t*)0x7fff001fecfd = t521;
    *(uint8_t*)0x7fff001fecfc = t522;
    *(uint8_t*)0x7fff001fecfb = t523;
    *(uint8_t*)0x7fff001fecfa = t524;
    *(uint8_t*)0x7fff001fecf9 = t525;
    *(uint64_t*)0x7fff001fecf8 = v2954;

    // 0x180967395: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t526;
    *(uint8_t*)0x7fff001fee06 = t527;
    *(uint8_t*)0x7fff001fee05 = t528;
    *(uint8_t*)0x7fff001fee04 = t529;
    *(uint8_t*)0x7fff001fee03 = t530;
    *(uint8_t*)0x7fff001fee02 = t531;
    *(uint8_t*)0x7fff001fee01 = t532;
    *(uint64_t*)0x7fff001fee00 = v2967;

    // 0x1809673a1: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t533;
    *(uint8_t*)0x7fff001fecf6 = t534;
    *(uint8_t*)0x7fff001fecf5 = t535;
    *(uint8_t*)0x7fff001fecf4 = t536;
    *(uint8_t*)0x7fff001fecf3 = t537;
    *(uint8_t*)0x7fff001fecf2 = t538;
    *(uint8_t*)0x7fff001fecf1 = t539;
    *(uint64_t*)0x7fff001fecf0 = v2980;

    // 0x1809673b0: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t540;
    *(uint8_t*)0x7fff001fecee = t541;
    *(uint8_t*)0x7fff001feced = t542;
    *(uint8_t*)0x7fff001fecec = t543;
    *(uint8_t*)0x7fff001feceb = t544;
    *(uint8_t*)0x7fff001fecea = t545;
    *(uint8_t*)0x7fff001fece9 = t546;
    *(uint64_t*)0x7fff001fece8 = v2993;

    // 0x1809673bf: mov qword ptr [rbp - 0x150], rdx
    *(uint64_t*)0x7fff001fece0 = v3006;

    // 0x1809673ce: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t547;
    *(uint8_t*)0x7fff001fed8e = t548;
    *(uint8_t*)0x7fff001fed8d = t549;
    *(uint8_t*)0x7fff001fed8c = t550;
    *(uint8_t*)0x7fff001fed8b = t551;
    *(uint8_t*)0x7fff001fed8a = t552;
    *(uint8_t*)0x7fff001fed89 = t553;
    *(uint64_t*)0x7fff001fed88 = v3019;

    // 0x1809673dd: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t554;
    *(uint8_t*)0x7fff001fecde = t555;
    *(uint8_t*)0x7fff001fecdd = t556;
    *(uint8_t*)0x7fff001fecdc = t557;
    *(uint8_t*)0x7fff001fecdb = t558;
    *(uint8_t*)0x7fff001fecda = t559;
    *(uint8_t*)0x7fff001fecd9 = t560;
    *(uint64_t*)0x7fff001fecd8 = v3032;

    // 0x1809673ec: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3045;

    // 0x1809673fb: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t561;
    *(uint8_t*)0x7fff001fecd6 = t562;
    *(uint8_t*)0x7fff001fecd5 = t563;
    *(uint8_t*)0x7fff001fecd4 = t564;
    *(uint8_t*)0x7fff001fecd3 = t565;
    *(uint8_t*)0x7fff001fecd2 = t566;
    *(uint8_t*)0x7fff001fecd1 = t567;
    *(uint64_t*)0x7fff001fecd0 = v3058;

    // 0x18096743a: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3073;

    // 0x180967448: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2872;

    // 0x180967450: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t568;
    *(uint8_t*)0x7fff001fede6 = t569;
    *(uint8_t*)0x7fff001fede5 = t570;
    *(uint8_t*)0x7fff001fede4 = t571;
    *(uint8_t*)0x7fff001fede3 = t572;
    *(uint8_t*)0x7fff001fede2 = t573;
    *(uint8_t*)0x7fff001fede1 = t574;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x18096746c: cmp rdx, 0x18
    *(bytes<0>*)<sym> = t575;

    // 0x180967470: adc eax, 0
    *(bytes<0>*)<sym> = t576;

    // 0x180967517: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v3331;

    // 0x18096753a: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3441;

    // 0x180967577: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v3503;

    // 0x180967595: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3536;

    // 0x1809675a6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3558;

    // 0x1809675d8: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1809675f7: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3651;

    // 0x180967614: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v3158;

    // 0x180967627: cmp rcx, rbx
    *(bytes<0>*)<sym> = v3743;

    // 0x180967631: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180967647: cmp r14, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180967665: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3858;

    // 0x180967672: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3879;

    // 0x180967679: cmp rdi, rdx
    *(bytes<0>*)<sym> = v3879;

    // 0x180967680: cmp rbx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18096768b: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v3929;

    // 0x1809676b1: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x1809677a3: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v4294;

    // 0x1809677cd: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4331;

    // 0x180967879: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4405;

    // 0x1809678b2: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4514;

    // 0x18096791d: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18096792c: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4734;

    // 0x18096799b: cmp rcx, rax
    *(bytes<0>*)<sym> = v4845;

    // 0x1809679e1: cmp rsi, rdx
    *(bytes<0>*)<sym> = t577;

    // 0x1809679e4: adc r10d, 0
    *(bytes<0>*)<sym> = t578;

    // 0x1809679fc: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4917;

    // 0x180967a14: cmp rcx, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x180967a72: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffe00000009;

    // 0x180967a7c: mov qword ptr [rbp - 0x88], r11
    *(uint64_t*)0x7fff001feda8 = v4854;

    // 0x180967a8a: mov qword ptr [rbp - 0x120], rcx
    *(uint64_t*)0x7fff001fed10 = v5187;

    // 0x180967a91: cmp rcx, rax
    *(bytes<0>*)<sym> = v5187;

    // 0x180967a9a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5215;

    // 0x180967ab6: cmp rax, 9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180967bca: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5612;

    // 0x180967be1: mov dword ptr [rbp - 0x60], r11d
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x180967c02: mov eax, r8d
    *(bytes<0>*)<sym> = t579;

    // 0x180967c05: and eax, 0xb6c4385
    *(bytes<0>*)<sym> = t580;

    // 0x180967c29: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5734;

    // 0x180967c47: mov r8d, r14d
    *(bytes<0>*)<sym> = t581;

    // 0x180967c4a: and r8d, 0x5f1a29b
    *(bytes<0>*)<sym> = t582;

    // 0x180967c51: cmp rdi, rsi
    *(bytes<0>*)<sym> = t583;

    // 0x180967c54: mov ebx, r10d
    *(bytes<0>*)<sym> = t584;

    // 0x180967c57: adc ebx, 0
    *(bytes<0>*)<sym> = t585;

    // 0x180967c5d: cmp rdi, rdx
    *(bytes<0>*)<sym> = t586;

    // 0x180967c60: sbb ebx, r8d
    *(bytes<0>*)<sym> = t587;

    // 0x180967c63: add ebx, 0x2f8d14d
    *(bytes<0>*)<sym> = t588;

    // 0x180967cb7: mov edx, r8d
    *(bytes<0>*)<sym> = t589;

    // 0x180967cba: and edx, r9d
    *(bytes<0>*)<sym> = t590;

    // 0x180967cd1: and edx, r14d
    *(bytes<0>*)<sym> = t591;

    // 0x180967cd8: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5976;

    // 0x180967cf0: cmp rdi, r15
    *(bytes<0>*)<sym> = t592;

    // 0x180967cf3: adc r8d, r10d
    *(bytes<0>*)<sym> = t593;

    // 0x180967cf9: cmp rdi, rsi
    *(bytes<0>*)<sym> = t594;

    // 0x180967cfc: sbb r8d, edx
    *(bytes<0>*)<sym> = t595;

    // 0x180967d06: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t596;
    *(uint8_t*)0x7fff001fede6 = t597;
    *(uint8_t*)0x7fff001fede5 = t598;
    *(uint8_t*)0x7fff001fede4 = t599;
    *(uint8_t*)0x7fff001fede3 = t600;
    *(uint8_t*)0x7fff001fede2 = t601;
    *(uint8_t*)0x7fff001fede1 = t602;
    *(uint64_t*)0x7fff001fede0 = v6057;

    // 0x180967e15: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v6360;

    // 0x180967e3e: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v6411;

    // 0x180967e87: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v6498;

    // 0x180967ec5: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001fecc7 = t603;
    *(uint8_t*)0x7fff001fecc6 = t604;
    *(uint8_t*)0x7fff001fecc5 = t605;
    *(uint8_t*)0x7fff001fecc4 = t606;
    *(uint8_t*)0x7fff001fecc3 = t607;
    *(uint8_t*)0x7fff001fecc2 = t608;
    *(uint8_t*)0x7fff001fecc1 = t609;
    *(uint64_t*)0x7fff001fecc0 = v5856;

    // 0x180967edf: cmp r12, rax
    *(bytes<0>*)<sym> = 0xcf22c587918892c1;

    // 0x180967ee5: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v6617;

    // 0x180967efa: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6634;

    // 0x180967f32: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6705;

    // 0x180968004: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6948;

    // 0x18096801c: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6980;

    // 0x180968040: mov qword ptr [rsi + r15], rdi
    *(uint8_t*)0x7fff001fecc7 = t610;
    *(uint8_t*)0x7fff001fecc6 = t611;
    *(uint8_t*)0x7fff001fecc5 = t612;
    *(uint8_t*)0x7fff001fecc4 = t613;
    *(uint8_t*)0x7fff001fecc3 = t614;
    *(uint8_t*)0x7fff001fecc2 = t615;
    *(uint8_t*)0x7fff001fecc1 = t616;
    *(uint64_t*)0x7fff001fecc0 = v7021;

    // 0x180968047: mov qword ptr [r14 + r15], r11
    *(uint64_t*)0x7fff001fecc0 = v6239;

    // 0x180968078: mov qword ptr [rdx + r14], rcx
    *(uint8_t*)0x7fff001fecc7 = t617;
    *(uint8_t*)0x7fff001fecc6 = t618;
    *(uint8_t*)0x7fff001fecc5 = t619;
    *(uint8_t*)0x7fff001fecc4 = t620;
    *(uint8_t*)0x7fff001fecc3 = t621;
    *(uint8_t*)0x7fff001fecc2 = t622;
    *(uint8_t*)0x7fff001fecc1 = t623;
    *(uint64_t*)0x7fff001fecc0 = v7091;

    // 0x180968096: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x7e82f366e19fb97b;

    // 0x1809680d5: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v7205;

    // 0x18096812a: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v7319;

    // 0x180968184: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18096818b: cmp rdx, rax
    *(bytes<0>*)<sym> = v7458;

    // 0x1809681c4: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1809681cb: cmp rcx, rdx
    *(bytes<0>*)<sym> = v7533;

    // 0x1809681f8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7645;

    // 0x180968202: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v7154;

    // 0x18096820c: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v7678;

    // 0x180968279: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7760;

    // 0x180968280: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v7814;

    // 0x1809682a9: cmp rdi, 0x27
    *(bytes<0>*)<sym> = 0x0;

    // 0x18096833e: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8059;

    // 0x180968349: mov qword ptr [rcx], r8
    *(uint64_t*)0x7fff001fee40 = v8059;

    // 0x18096834c: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t624;
    *(uint8_t*)0x7fff001fee7e = t625;
    *(uint8_t*)0x7fff001fee7d = t626;
    *(uint8_t*)0x7fff001fee7c = t627;
    *(uint8_t*)0x7fff001fee7b = t628;
    *(uint8_t*)0x7fff001fee7a = t629;
    *(uint8_t*)0x7fff001fee79 = t630;
    *(uint64_t*)0x7fff001fee78 = v7766;

    // 0x180968350: mov qword ptr [rcx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t631;
    *(uint8_t*)0x7fff001feebe = t632;
    *(uint8_t*)0x7fff001feebd = t633;
    *(uint8_t*)0x7fff001feebc = t634;
    *(uint8_t*)0x7fff001feebb = t635;
    *(uint8_t*)0x7fff001feeba = t636;
    *(uint8_t*)0x7fff001feeb9 = t637;
    *(uint64_t*)0x7fff001feeb8 = v7864;

    // 0x180968354: mov qword ptr [rcx + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t638;
    *(uint8_t*)0x7fff001feec6 = t639;
    *(uint8_t*)0x7fff001feec5 = t640;
    *(uint8_t*)0x7fff001feec4 = t641;
    *(uint8_t*)0x7fff001feec3 = t642;
    *(uint8_t*)0x7fff001feec2 = t643;
    *(uint8_t*)0x7fff001feec1 = t644;
    *(uint64_t*)0x7fff001feec0 = v8012;

    // 0x180968399: mov qword ptr [r8 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t645;
    *(uint8_t*)0x7fff001feefe = t646;
    *(uint8_t*)0x7fff001feefd = t647;
    *(uint8_t*)0x7fff001feefc = t648;
    *(uint8_t*)0x7fff001feefb = t649;
    *(uint8_t*)0x7fff001feefa = t650;
    *(uint8_t*)0x7fff001feef9 = t651;
    *(uint64_t*)0x7fff001feef8 = v8188;

    // 0x1809683f7: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8263;

    // 0x180968452: mov qword ptr [r14 + 0xc8], r11
    *(uint8_t*)0x7fff001fef0f = t652;
    *(uint8_t*)0x7fff001fef0e = t653;
    *(uint8_t*)0x7fff001fef0d = t654;
    *(uint8_t*)0x7fff001fef0c = t655;
    *(uint8_t*)0x7fff001fef0b = t656;
    *(uint8_t*)0x7fff001fef0a = t657;
    *(uint8_t*)0x7fff001fef09 = t658;
    *(uint64_t*)0x7fff001fef08 = v8409;

    // 0x1809684ac: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v8493;

    // 0x1809684d7: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v8524;

    // 0x18096859d: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t666;
    *(uint8_t*)0x7fff001fef66 = t667;
    *(uint8_t*)0x7fff001fef65 = t668;
    *(uint8_t*)0x7fff001fef64 = t669;
    *(uint8_t*)0x7fff001fef63 = t670;
    *(uint8_t*)0x7fff001fef62 = t671;
    *(uint8_t*)0x7fff001fef61 = t672;
    *(uint64_t*)0x7fff001fef60 = v8740;

    // 0x1809685f5: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t673;
    *(uint8_t*)0x7fff001fef7e = t674;
    *(uint8_t*)0x7fff001fef7d = t675;
    *(uint8_t*)0x7fff001fef7c = t676;
    *(uint8_t*)0x7fff001fef7b = t677;
    *(uint8_t*)0x7fff001fef7a = t678;
    *(uint8_t*)0x7fff001fef79 = t679;
    *(uint64_t*)0x7fff001fef78 = v8867;

    // 0x180968637: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v8951;

    // 0x1809686dc: mov qword ptr [r12 + 0x178], r9
    *(uint8_t*)0x7fff001fefbf = t680;
    *(uint8_t*)0x7fff001fefbe = t681;
    *(uint8_t*)0x7fff001fefbd = t682;
    *(uint8_t*)0x7fff001fefbc = t683;
    *(uint8_t*)0x7fff001fefbb = t684;
    *(uint8_t*)0x7fff001fefba = t685;
    *(uint8_t*)0x7fff001fefb9 = t686;
    *(uint64_t*)0x7fff001fefb8 = v9130;

    // 0x18096878c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9337;

    // 0x181544876: push rbp
    *(uint8_t*)0x7fff001fee37 = t687;
    *(uint8_t*)0x7fff001fee36 = t688;
    *(uint8_t*)0x7fff001fee35 = t689;
    *(uint8_t*)0x7fff001fee34 = t690;
    *(uint8_t*)0x7fff001fee33 = t691;
    *(uint8_t*)0x7fff001fee32 = t692;
    *(uint8_t*)0x7fff001fee31 = t693;
    *(uint64_t*)0x7fff001fee30 = v9536;

    // 0x181544885: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x17;
    *(uint8_t*)0x7fff001fed4e = 0xb5;
    *(uint8_t*)0x7fff001fed4d = 0xb3;
    *(uint8_t*)0x7fff001fed4c = 0xc8;
    *(uint8_t*)0x7fff001fed4b = 0x5c;
    *(uint8_t*)0x7fff001fed4a = 0x64;
    *(uint8_t*)0x7fff001fed49 = 0x1d;
    *(uint64_t*)0x7fff001fed48 = v9563;

    // 0x1815448b6: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xffbe2b38f17bf42a;

    // 0x1815448ca: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9186f7ccaac8abc;

    // 0x1815448db: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9186f7ccaac8abb;

    // 0x1815448e1: mov byte ptr [rbp - 5], al
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x18154492e: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v8417;

    // 0x18154493a: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t694;
    *(uint8_t*)0x7fff001feda6 = t695;
    *(uint8_t*)0x7fff001feda5 = t696;
    *(uint8_t*)0x7fff001feda4 = t697;
    *(uint8_t*)0x7fff001feda3 = t698;
    *(uint8_t*)0x7fff001feda2 = t699;
    *(uint8_t*)0x7fff001feda1 = t700;
    *(uint64_t*)0x7fff001feda0 = v9734;

    // 0x181544946: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t701;
    *(uint8_t*)0x7fff001fecd6 = t702;
    *(uint8_t*)0x7fff001fecd5 = t703;
    *(uint8_t*)0x7fff001fecd4 = t704;
    *(uint8_t*)0x7fff001fecd3 = t705;
    *(uint8_t*)0x7fff001fecd2 = t706;
    *(uint8_t*)0x7fff001fecd1 = t707;
    *(uint64_t*)0x7fff001fecd0 = v9747;

    // 0x181544952: mov qword ptr [rbp - 0x1b0], rdi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint8_t*)0x7fff001fec83 = 0x7f;
    *(uint8_t*)0x7fff001fec82 = 0xff;
    *(uint8_t*)0x7fff001fec81 = 0xb6;
    *(uint64_t*)0x7fff001fec80 = v9760;

    // 0x181544961: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t708;
    *(uint8_t*)0x7fff001fedd6 = t709;
    *(uint8_t*)0x7fff001fedd5 = t710;
    *(uint8_t*)0x7fff001fedd4 = t711;
    *(uint8_t*)0x7fff001fedd3 = t712;
    *(uint8_t*)0x7fff001fedd2 = t713;
    *(uint8_t*)0x7fff001fedd1 = t714;
    *(uint64_t*)0x7fff001fedd0 = v9773;

    // 0x18154496d: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t715;
    *(uint8_t*)0x7fff001fecce = t716;
    *(uint8_t*)0x7fff001feccd = t717;
    *(uint8_t*)0x7fff001feccc = t718;
    *(uint8_t*)0x7fff001feccb = t719;
    *(uint8_t*)0x7fff001fecca = t720;
    *(uint8_t*)0x7fff001fecc9 = t721;
    *(uint64_t*)0x7fff001fecc8 = v9786;

    // 0x18154497c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t722;
    *(uint8_t*)0x7fff001fee1e = t723;
    *(uint8_t*)0x7fff001fee1d = t724;
    *(uint8_t*)0x7fff001fee1c = t725;
    *(uint8_t*)0x7fff001fee1b = t726;
    *(uint8_t*)0x7fff001fee1a = t727;
    *(uint8_t*)0x7fff001fee19 = t728;
    *(uint64_t*)0x7fff001fee18 = v9799;

    // 0x181544988: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t729;
    *(uint8_t*)0x7fff001fedce = t730;
    *(uint8_t*)0x7fff001fedcd = t731;
    *(uint8_t*)0x7fff001fedcc = t732;
    *(uint8_t*)0x7fff001fedcb = t733;
    *(uint8_t*)0x7fff001fedca = t734;
    *(uint8_t*)0x7fff001fedc9 = t735;
    *(uint64_t*)0x7fff001fedc8 = v9812;

    // 0x181544994: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t736;
    *(uint8_t*)0x7fff001fed9e = t737;
    *(uint8_t*)0x7fff001fed9d = t738;
    *(uint8_t*)0x7fff001fed9c = t739;
    *(uint8_t*)0x7fff001fed9b = t740;
    *(uint8_t*)0x7fff001fed9a = t741;
    *(uint8_t*)0x7fff001fed99 = t742;
    *(uint64_t*)0x7fff001fed98 = v9825;

    // 0x1815449a3: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v9838;

    // 0x1815449b2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t743;
    *(uint8_t*)0x7fff001fed8e = t744;
    *(uint8_t*)0x7fff001fed8d = t745;
    *(uint8_t*)0x7fff001fed8c = t746;
    *(uint8_t*)0x7fff001fed8b = t747;
    *(uint8_t*)0x7fff001fed8a = t748;
    *(uint8_t*)0x7fff001fed89 = t749;
    *(uint64_t*)0x7fff001fed88 = v9851;

    // 0x1815449c1: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t750;
    *(uint8_t*)0x7fff001fedc6 = t751;
    *(uint8_t*)0x7fff001fedc5 = t752;
    *(uint8_t*)0x7fff001fedc4 = t753;
    *(uint8_t*)0x7fff001fedc3 = t754;
    *(uint8_t*)0x7fff001fedc2 = t755;
    *(uint8_t*)0x7fff001fedc1 = t756;
    *(uint64_t*)0x7fff001fedc0 = v9864;

    // 0x1815449cd: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed80 = v9877;

    // 0x1815449dc: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v9890;

    // 0x1815449eb: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v9903;

    // 0x1815449fa: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t757;
    *(uint8_t*)0x7fff001fec8e = t758;
    *(uint8_t*)0x7fff001fec8d = t759;
    *(uint8_t*)0x7fff001fec8c = t760;
    *(uint8_t*)0x7fff001fec8b = t761;
    *(uint8_t*)0x7fff001fec8a = t762;
    *(uint8_t*)0x7fff001fec89 = t763;
    *(uint64_t*)0x7fff001fec88 = v9916;

    // 0x181544a0b: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001ff158 = v9715;

    // 0x181544a80: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v10046;

    // 0x181544abf: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v10110;

    // 0x181544afe: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v10174;

    // 0x181544b3a: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v10238;

    // 0x181544b65: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xf0;
    *(uint64_t*)0x7fff001fece8 = v9576;

    // 0x181544b80: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v10313;

    // 0x181544b93: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x71698a34ab62b011;

    // 0x181544b9d: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v10343;

    // 0x181544bb1: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x71698a34ab62b012;

    // 0x181544c24: mov dword ptr [rbp - 0xb8], esi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x181544c32: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10485;

    // 0x181544c3a: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10529;

    // 0x181544c45: mov dword ptr [rbp - 0xb4], edi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x181544c51: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x2;

    // 0x181544c69: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10606;

    // 0x181544c70: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181544c8f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v10660;

    // 0x181544ca3: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v10697;

    // 0x181544cec: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10680;

    // 0x181544dd6: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t764;
    *(uint8_t*)0x7fff001fecf6 = t765;
    *(uint8_t*)0x7fff001fecf5 = t766;
    *(uint8_t*)0x7fff001fecf4 = t767;
    *(uint8_t*)0x7fff001fecf3 = t768;
    *(uint8_t*)0x7fff001fecf2 = t769;
    *(uint8_t*)0x7fff001fecf1 = t770;
    *(uint64_t*)0x7fff001fecf0 = v11045;

    // 0x181544e13: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11116;

    // 0x181544e1a: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9606;

    // 0x181544e25: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11154;

    // 0x181544e33: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11171;

    // 0x181544e3e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v11198;

    // 0x181544e48: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t771;
    *(uint8_t*)0x7fff001fed56 = t772;
    *(uint8_t*)0x7fff001fed55 = t773;
    *(uint8_t*)0x7fff001fed54 = t774;
    *(uint8_t*)0x7fff001fed53 = t775;
    *(uint8_t*)0x7fff001fed52 = t776;
    *(uint8_t*)0x7fff001fed51 = t777;
    *(uint64_t*)0x7fff001fed50 = v11213;

    // 0x181544e6d: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v11258;

    // 0x181544e89: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v11299;

    // 0x181544ec9: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t778;
    *(uint8_t*)0x7fff001fecfe = t779;
    *(uint8_t*)0x7fff001fecfd = t780;
    *(uint8_t*)0x7fff001fecfc = t781;
    *(uint8_t*)0x7fff001fecfb = t782;
    *(uint8_t*)0x7fff001fecfa = t783;
    *(uint8_t*)0x7fff001fecf9 = t784;
    *(uint64_t*)0x7fff001fecf8 = v11370;

    // 0x181544f88: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t785;
    *(uint8_t*)0x7fff001fed5e = t786;
    *(uint8_t*)0x7fff001fed5d = t787;
    *(uint8_t*)0x7fff001fed5c = t788;
    *(uint8_t*)0x7fff001fed5b = t789;
    *(uint8_t*)0x7fff001fed5a = t790;
    *(uint8_t*)0x7fff001fed59 = t791;
    *(uint64_t*)0x7fff001fed58 = v11598;

    // 0x181544fd7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x117c2917b4e0a64b;

    // 0x18154500b: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11755;

    // 0x18154509c: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xda;
    *(uint8_t*)0x7fff001fed66 = 0xea;
    *(uint8_t*)0x7fff001fed65 = 0x6e;
    *(uint8_t*)0x7fff001fed64 = 0xc2;
    *(uint8_t*)0x7fff001fed63 = 0x36;
    *(uint8_t*)0x7fff001fed62 = 0x98;
    *(uint8_t*)0x7fff001fed61 = 0xc6;
    *(uint64_t*)0x7fff001fed60 = v11241;

    // 0x1815450b9: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11971;

    // 0x1815450d4: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x181545114: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x181545159: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x26da147318d238e;

    // 0x181545170: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v12175;

    // 0x1815451a6: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x83;
    *(uint8_t*)0x7fff001fed16 = 0xf3;
    *(uint8_t*)0x7fff001fed15 = 0x61;
    *(uint8_t*)0x7fff001fed14 = 0xca;
    *(uint8_t*)0x7fff001fed13 = 0xc7;
    *(uint8_t*)0x7fff001fed12 = 0x10;
    *(uint8_t*)0x7fff001fed11 = 0x44;
    *(uint64_t*)0x7fff001fed10 = v12246;

    // 0x1815451b9: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t792;
    *(uint8_t*)0x7fff001fed2e = t793;
    *(uint8_t*)0x7fff001fed2d = t794;
    *(uint8_t*)0x7fff001fed2c = t795;
    *(uint8_t*)0x7fff001fed2b = t796;
    *(uint8_t*)0x7fff001fed2a = t797;
    *(uint8_t*)0x7fff001fed29 = t798;
    *(uint64_t*)0x7fff001fed28 = v11988;

    // 0x18154524c: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12448;

    // 0x181545264: cmp rdi, rcx
    *(bytes<0>*)<sym> = t799;

    // 0x181545267: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t800;
    *(uint8_t*)0x7fff001fee2e = t800;

    // 0x1815452a4: cmp r11, rcx
    *(bytes<0>*)<sym> = t801;

    // 0x1815452a7: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t802;
    *(uint8_t*)0x7fff001fee2f = t802;

    // 0x1815452e7: cmp r11, rcx
    *(bytes<0>*)<sym> = t803;

    // 0x181545319: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12646;

    // 0x181545391: movzx eax, al
    *(bytes<0>*)<sym> = t804;
    *(bytes<0>*)<sym> = t805;

    // 0x1815453a1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12811;

    // 0x1815453a8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t806;
    *(uint8_t*)0x7fff001fede6 = t807;
    *(uint8_t*)0x7fff001fede5 = t808;
    *(uint8_t*)0x7fff001fede4 = t809;
    *(uint8_t*)0x7fff001fede3 = t810;
    *(uint8_t*)0x7fff001fede2 = t811;
    *(uint8_t*)0x7fff001fede1 = t812;
    *(uint64_t*)0x7fff001fede0 = v12835;

    // 0x1815453b5: mov ecx, edx
    *(bytes<0>*)<sym> = t813;

    // 0x1815453e1: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12909;

    // 0x1815453f2: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12903;

    // 0x1815453fd: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v12960;

    // 0x181545427: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t814;
    *(uint8_t*)0x7fff001fedfe = t815;
    *(uint8_t*)0x7fff001fedfd = t816;
    *(uint8_t*)0x7fff001fedfc = t817;
    *(uint8_t*)0x7fff001fedfb = t818;
    *(uint8_t*)0x7fff001fedfa = t819;
    *(uint8_t*)0x7fff001fedf9 = t820;
    *(uint64_t*)0x7fff001fedf8 = v12995;

    // 0x18154544b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t821;
    *(uint8_t*)0x7fff001fedd6 = t822;
    *(uint8_t*)0x7fff001fedd5 = t823;
    *(uint8_t*)0x7fff001fedd4 = t824;
    *(uint8_t*)0x7fff001fedd3 = t825;
    *(uint8_t*)0x7fff001fedd2 = t826;
    *(uint8_t*)0x7fff001fedd1 = t827;
    *(uint64_t*)0x7fff001fedd0 = v13026;

    // 0x1815454d6: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xf0;
    *(uint64_t*)0x7fff001fee18 = v13184;

    // 0x1815454fa: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t828;
    *(uint8_t*)0x7fff001fedce = t829;
    *(uint8_t*)0x7fff001fedcd = t830;
    *(uint8_t*)0x7fff001fedcc = t831;
    *(uint8_t*)0x7fff001fedcb = t832;
    *(uint8_t*)0x7fff001fedca = t833;
    *(uint8_t*)0x7fff001fedc9 = t834;
    *(uint64_t*)0x7fff001fedc8 = v13219;

    // 0x181545516: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v13250;

    // 0x18154554f: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v13330;

    // 0x181545568: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13374;

    // 0x181545587: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v13409;

    // 0x1815455ab: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13460;

    // 0x1815455d6: movzx r8d, al
    *(bytes<0>*)<sym> = t835;
    *(bytes<0>*)<sym> = t836;

    // 0x1815455da: or r8d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t837;

    // 0x181545611: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v13597;

    // 0x1815456b4: cmp r13d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0xee40;

    // 0x1815456ce: cmp eax, dword ptr [rbp - 0xb4]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18154576a: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = t838;
    *(uint8_t*)0x7fff001fee46 = t839;
    *(uint8_t*)0x7fff001fee45 = t840;
    *(uint8_t*)0x7fff001fee44 = t841;
    *(uint8_t*)0x7fff001fee43 = t842;
    *(uint8_t*)0x7fff001fee42 = t843;
    *(uint8_t*)0x7fff001fee41 = t844;
    *(uint64_t*)0x7fff001fee40 = v13972;

    // 0x181545775: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13985;

    // 0x18154577e: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t845;
    *(uint8_t*)0x7fff001fee7e = t846;
    *(uint8_t*)0x7fff001fee7d = t847;
    *(uint8_t*)0x7fff001fee7c = t848;
    *(uint8_t*)0x7fff001fee7b = t849;
    *(uint8_t*)0x7fff001fee7a = t850;
    *(uint8_t*)0x7fff001fee79 = t851;
    *(uint64_t*)0x7fff001fee78 = v13998;

    // 0x181545787: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t852;
    *(uint8_t*)0x7fff001feec6 = t853;
    *(uint8_t*)0x7fff001feec5 = t854;
    *(uint8_t*)0x7fff001feec4 = t855;
    *(uint8_t*)0x7fff001feec3 = t856;
    *(uint8_t*)0x7fff001feec2 = t857;
    *(uint8_t*)0x7fff001feec1 = t858;
    *(uint64_t*)0x7fff001feec0 = v14011;

    // 0x18154578f: mov qword ptr [r12 + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t859;
    *(uint8_t*)0x7fff001feee6 = t860;
    *(uint8_t*)0x7fff001feee5 = t861;
    *(uint8_t*)0x7fff001feee4 = t862;
    *(uint8_t*)0x7fff001feee3 = t863;
    *(uint8_t*)0x7fff001feee2 = t864;
    *(uint8_t*)0x7fff001feee1 = t865;
    *(uint64_t*)0x7fff001feee0 = v13132;

    // 0x181545797: mov qword ptr [r12 + 0xb8], rbx
    *(uint64_t*)0x7fff001feef8 = v13164;

    // 0x1815457a3: mov qword ptr [r12 + 0xc0], rsi
    *(uint64_t*)0x7fff001fef00 = v14046;

    // 0x1815457af: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t866;
    *(uint8_t*)0x7fff001fef0e = t867;
    *(uint8_t*)0x7fff001fef0d = t868;
    *(uint8_t*)0x7fff001fef0c = t869;
    *(uint8_t*)0x7fff001fef0b = t870;
    *(uint8_t*)0x7fff001fef0a = t871;
    *(uint8_t*)0x7fff001fef09 = t872;
    *(uint64_t*)0x7fff001fef08 = v14059;

    // 0x1815457be: mov qword ptr [r12 + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v14072;

    // 0x1815457cd: mov qword ptr [r12 + 0xf8], rsi
    *(uint64_t*)0x7fff001fef38 = v14085;

    // 0x1815457dc: mov qword ptr [r12 + 0x120], rsi
    *(uint64_t*)0x7fff001fef60 = v14098;

    // 0x1815457e8: mov qword ptr [r12 + 0x138], rsi
    *(uint64_t*)0x7fff001fef78 = v14111;

    // 0x1815457f7: mov qword ptr [r12 + 0x158], rsi
    *(uint64_t*)0x7fff001fef98 = v14124;

    // 0x1815457ff: mov qword ptr [r12 + 0x150], r10
    *(uint64_t*)0x7fff001fef90 = v13589;

    // 0x181545807: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v13747;

    // 0x18154580f: mov qword ptr [r12 + 0x178], rdx
    *(uint64_t*)0x7fff001fefb8 = v13938;

    // 0x181545821: and edx, ecx
    *(bytes<0>*)<sym> = t873;

    // 0x1815458b5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t874;
    *(uint8_t*)0x7fff001fefde = t875;
    *(uint8_t*)0x7fff001fefdd = t876;
    *(uint8_t*)0x7fff001fefdc = t877;
    *(uint8_t*)0x7fff001fefdb = t878;
    *(uint8_t*)0x7fff001fefda = t879;
    *(uint8_t*)0x7fff001fefd9 = t880;
    *(uint64_t*)0x7fff001fefd8 = v14350;

    // 0x1815458db: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14380;

    // 0x181545919: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3d;
    *(uint8_t*)0x7fff001fefe9 = 0x57;
    *(uint64_t*)0x7fff001fefe8 = v14435;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v14618;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t881;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff197 = v14359;
    *(uint8_t*)0x7fff001ff196 = v14360;
    *(uint8_t*)0x7fff001ff195 = v14361;
    *(uint8_t*)0x7fff001ff194 = v14362;
    *(uint8_t*)0x7fff001ff193 = v14363;
    *(uint8_t*)0x7fff001ff192 = v14364;
    *(uint8_t*)0x7fff001ff191 = v14365;
    *(uint8_t*)0x7fff001ff18f = v2663;
    *(uint8_t*)0x7fff001ff18e = v2664;
    *(uint8_t*)0x7fff001ff18d = v2665;
    *(uint8_t*)0x7fff001ff18c = v2666;
    *(uint8_t*)0x7fff001ff18b = v2667;
    *(uint8_t*)0x7fff001ff18a = v2668;
    *(uint8_t*)0x7fff001ff189 = v2669;
    *(uint128_t*)0x7fff001ff188 = v14644;
    *(uint128_t*)0x7fff001ff178 = 0x0;
    *(uint8_t*)0x7fff001ff177 = 0x0;
    *(uint8_t*)0x7fff001ff176 = 0x0;
    *(uint8_t*)0x7fff001ff175 = 0x0;
    *(uint8_t*)0x7fff001ff174 = 0x0;
    *(uint8_t*)0x7fff001ff173 = 0x0;
    *(uint8_t*)0x7fff001ff172 = 0x0;
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint128_t*)0x7fff001ff168 = 0x0;
    *(uint8_t*)0x7fff001ff167 = 0x0;
    *(uint8_t*)0x7fff001ff166 = 0x0;
    *(uint8_t*)0x7fff001ff165 = 0x0;
    *(uint8_t*)0x7fff001ff164 = 0x0;
    *(uint8_t*)0x7fff001ff163 = 0x0;
    *(uint8_t*)0x7fff001ff162 = 0x0;
    *(uint8_t*)0x7fff001ff161 = 0x0;
    *(uint8_t*)0x7fff001ff160 = 0x0;
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint128_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint8_t*)0x7fff001ff150 = 0x0;
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint128_t*)0x7fff001ff148 = 0x0;
    *(uint128_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint8_t*)0x7fff001ff130 = 0x0;
    *(uint8_t*)0x7fff001ff12f = 0x0;
    *(uint8_t*)0x7fff001ff12e = 0x0;
    *(uint8_t*)0x7fff001ff12d = 0x0;
    *(uint8_t*)0x7fff001ff12c = 0x0;
    *(uint8_t*)0x7fff001ff12b = 0x0;
    *(uint8_t*)0x7fff001ff12a = 0x0;
    *(uint8_t*)0x7fff001ff129 = 0x0;
    *(uint128_t*)0x7fff001ff128 = 0x0;
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint8_t*)0x7fff001ff120 = 0x0;
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint128_t*)0x7fff001ff118 = 0x0;
    *(uint8_t*)0x7fff001ff117 = 0x0;
    *(uint8_t*)0x7fff001ff116 = 0x0;
    *(uint8_t*)0x7fff001ff115 = 0x0;
    *(uint8_t*)0x7fff001ff114 = 0x0;
    *(uint8_t*)0x7fff001ff113 = 0x0;
    *(uint8_t*)0x7fff001ff112 = 0x0;
    *(uint8_t*)0x7fff001ff111 = 0x0;
    *(uint8_t*)0x7fff001ff110 = 0x0;
    *(uint8_t*)0x7fff001ff10f = 0x0;
    *(uint8_t*)0x7fff001ff10e = 0x0;
    *(uint8_t*)0x7fff001ff10d = 0x0;
    *(uint8_t*)0x7fff001ff10c = 0x0;
    *(uint8_t*)0x7fff001ff10b = 0x0;
    *(uint8_t*)0x7fff001ff10a = 0x0;
    *(uint8_t*)0x7fff001ff109 = 0x0;
    *(uint128_t*)0x7fff001ff108 = 0x0;
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint8_t*)0x7fff001ff100 = 0x0;
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint128_t*)0x7fff001ff0f8 = 0x0;
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint8_t*)0x7fff001ff0f0 = 0x0;
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint128_t*)0x7fff001ff0e8 = 0x0;
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint8_t*)0x7fff001ff0e0 = 0x0;
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint128_t*)0x7fff001ff0d8 = 0x0;
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x0;
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = 0x0;
    *(uint8_t*)0x7fff001ff0cb = 0x0;
    *(uint8_t*)0x7fff001ff0ca = 0x0;
    *(uint8_t*)0x7fff001ff0c9 = 0x0;
    *(uint128_t*)0x7fff001ff0c8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t882;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = v14062;
    *(uint8_t*)0x7fff001ff0c6 = v14063;
    *(uint8_t*)0x7fff001ff0c5 = v14064;
    *(uint8_t*)0x7fff001ff0c4 = v14065;
    *(uint8_t*)0x7fff001ff0c3 = v14066;
    *(uint8_t*)0x7fff001ff0c2 = v14067;
    *(uint8_t*)0x7fff001ff0c1 = v14068;
    *(uint8_t*)0x7fff001ff0c0 = v14069;
    *(uint8_t*)0x7fff001ff0bf = v14049;
    *(uint8_t*)0x7fff001ff0be = v14050;
    *(uint8_t*)0x7fff001ff0bd = v14051;
    *(uint8_t*)0x7fff001ff0bc = v14052;
    *(uint8_t*)0x7fff001ff0bb = v14053;
    *(uint8_t*)0x7fff001ff0ba = v14054;
    *(uint8_t*)0x7fff001ff0b9 = v14055;
    *(uint128_t*)0x7fff001ff0b8 = v15035;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t883;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2365;
    *(uint8_t*)0x7fff001ff0a6 = v2366;
    *(uint8_t*)0x7fff001ff0a5 = v2367;
    *(uint8_t*)0x7fff001ff0a4 = v2368;
    *(uint8_t*)0x7fff001ff0a3 = v2369;
    *(uint8_t*)0x7fff001ff0a2 = v2370;
    *(uint8_t*)0x7fff001ff0a1 = v2371;
    *(uint8_t*)0x7fff001ff0a0 = v2372;
    *(uint8_t*)0x7fff001ff09f = v14025;
    *(uint8_t*)0x7fff001ff09e = v14026;
    *(uint8_t*)0x7fff001ff09d = v14027;
    *(uint8_t*)0x7fff001ff09c = v14028;
    *(uint8_t*)0x7fff001ff09b = v14029;
    *(uint8_t*)0x7fff001ff09a = v14030;
    *(uint8_t*)0x7fff001ff099 = v14031;
    *(uint128_t*)0x7fff001ff098 = v15096;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint8_t*)0x7fff001ff090 = 0x0;
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint128_t*)0x7fff001ff088 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t884;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff087 = v2316;
    *(uint8_t*)0x7fff001ff086 = v2317;
    *(uint8_t*)0x7fff001ff085 = v2318;
    *(uint8_t*)0x7fff001ff084 = v2319;
    *(uint8_t*)0x7fff001ff083 = v2320;
    *(uint8_t*)0x7fff001ff082 = v2321;
    *(uint8_t*)0x7fff001ff081 = v2322;
    *(uint8_t*)0x7fff001ff080 = v2323;
    *(uint8_t*)0x7fff001ff07f = v14014;
    *(uint8_t*)0x7fff001ff07e = v14015;
    *(uint8_t*)0x7fff001ff07d = v14016;
    *(uint8_t*)0x7fff001ff07c = v14017;
    *(uint8_t*)0x7fff001ff07b = v14018;
    *(uint8_t*)0x7fff001ff07a = v14019;
    *(uint8_t*)0x7fff001ff079 = v14020;
    *(uint128_t*)0x7fff001ff078 = v15157;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t885;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff077 = v8097;
    *(uint8_t*)0x7fff001ff076 = v8098;
    *(uint8_t*)0x7fff001ff075 = v8099;
    *(uint8_t*)0x7fff001ff074 = v8100;
    *(uint8_t*)0x7fff001ff073 = v8101;
    *(uint8_t*)0x7fff001ff072 = v8102;
    *(uint8_t*)0x7fff001ff071 = v8103;
    *(uint8_t*)0x7fff001ff06f = v2275;
    *(uint8_t*)0x7fff001ff06e = v2276;
    *(uint8_t*)0x7fff001ff06d = v2277;
    *(uint8_t*)0x7fff001ff06c = v2278;
    *(uint8_t*)0x7fff001ff06b = v2279;
    *(uint8_t*)0x7fff001ff06a = v2280;
    *(uint8_t*)0x7fff001ff069 = v2281;
    *(uint128_t*)0x7fff001ff068 = v15188;
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint8_t*)0x7fff001ff060 = 0x0;
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint128_t*)0x7fff001ff058 = 0x0;
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x0;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x0;
    *(uint8_t*)0x7fff001ff050 = 0x0;
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x1;
    *(uint8_t*)0x7fff001ff04b = 0x7f;
    *(uint8_t*)0x7fff001ff04a = 0xff;
    *(uint8_t*)0x7fff001ff049 = 0xb6;
    *(uint128_t*)0x7fff001ff048 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t886;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v14001;
    *(uint8_t*)0x7fff001ff036 = v14002;
    *(uint8_t*)0x7fff001ff035 = v14003;
    *(uint8_t*)0x7fff001ff034 = v14004;
    *(uint8_t*)0x7fff001ff033 = v14005;
    *(uint8_t*)0x7fff001ff032 = v14006;
    *(uint8_t*)0x7fff001ff031 = v14007;
    *(uint8_t*)0x7fff001ff030 = v14008;
    *(uint8_t*)0x7fff001ff02f = v2146;
    *(uint8_t*)0x7fff001ff02e = v2147;
    *(uint8_t*)0x7fff001ff02d = v2148;
    *(uint8_t*)0x7fff001ff02c = v2149;
    *(uint8_t*)0x7fff001ff02b = v2150;
    *(uint8_t*)0x7fff001ff02a = v2151;
    *(uint8_t*)0x7fff001ff029 = v2152;
    *(uint128_t*)0x7fff001ff028 = v15309;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t887;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v13988;
    *(uint8_t*)0x7fff001ff006 = v13989;
    *(uint8_t*)0x7fff001ff005 = v13990;
    *(uint8_t*)0x7fff001ff004 = v13991;
    *(uint8_t*)0x7fff001ff003 = v13992;
    *(uint8_t*)0x7fff001ff002 = v13993;
    *(uint8_t*)0x7fff001ff001 = v13994;
    *(uint8_t*)0x7fff001ff000 = v13995;
    *(uint8_t*)0x7fff001fefff = v13975;
    *(uint8_t*)0x7fff001feffe = v13976;
    *(uint8_t*)0x7fff001feffd = v13977;
    *(uint8_t*)0x7fff001feffc = v13978;
    *(uint8_t*)0x7fff001feffb = v13979;
    *(uint8_t*)0x7fff001feffa = v13980;
    *(uint8_t*)0x7fff001feff9 = v13981;
    *(uint128_t*)0x7fff001feff8 = v15400;

    // 0x180ea8c84: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fefff = t888;
    *(uint8_t*)0x7fff001feffe = t889;
    *(uint8_t*)0x7fff001feffd = t890;
    *(uint8_t*)0x7fff001feffc = t891;
    *(uint8_t*)0x7fff001feffb = t892;
    *(uint8_t*)0x7fff001feffa = t893;
    *(uint8_t*)0x7fff001feff9 = t894;
    *(uint64_t*)0x7fff001feff8 = v15455;

    // 0x180ea8c95: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff19f = t895;
    *(uint8_t*)0x7fff001ff19e = t896;
    *(uint8_t*)0x7fff001ff19d = t897;
    *(uint8_t*)0x7fff001ff19c = t898;
    *(uint8_t*)0x7fff001ff19b = t899;
    *(uint8_t*)0x7fff001ff19a = t900;
    *(uint8_t*)0x7fff001ff199 = t901;
    *(uint64_t*)0x7fff001ff198 = v15476;

    // 0x180e0056e: push rbp
    *(uint8_t*)0x7fff001fefe7 = t902;
    *(uint8_t*)0x7fff001fefe6 = t903;
    *(uint8_t*)0x7fff001fefe5 = t904;
    *(uint8_t*)0x7fff001fefe4 = t905;
    *(uint8_t*)0x7fff001fefe3 = t906;
    *(uint8_t*)0x7fff001fefe2 = t907;
    *(uint8_t*)0x7fff001fefe1 = t908;
    *(uint64_t*)0x7fff001fefe0 = v14614;

    // 0x180e005a5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xee;
    *(uint64_t*)0x7fff001fefd0 = v15554;

    // 0x180e005c8: cmp r11, rcx
    *(bytes<0>*)<sym> = t909;

    // 0x180e005ce: mov edi, edx
    *(bytes<0>*)<sym> = t910;

    // 0x180e005d0: mov dword ptr [rbp - 8], edx
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint32_t*)0x7fff001fefd8 = t910;

    // 0x180e005e0: cmp r11, rcx
    *(bytes<0>*)<sym> = t911;

    // 0x180e005f1: cmp r11, rcx
    *(bytes<0>*)<sym> = t912;

    // 0x180e005fc: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v15653;

    // 0x180e00603: movzx ecx, cl
    *(bytes<0>*)<sym> = t913;
    *(bytes<0>*)<sym> = t914;

    // 0x180e00606: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001feedf = t915;
    *(uint8_t*)0x7fff001feede = t916;
    *(uint8_t*)0x7fff001feedd = t917;
    *(uint8_t*)0x7fff001feedc = t918;
    *(uint8_t*)0x7fff001feedb = t919;
    *(uint8_t*)0x7fff001feeda = t920;
    *(uint8_t*)0x7fff001feed9 = t921;
    *(uint64_t*)0x7fff001feed8 = v15675;

    // 0x180e0063c: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fefcf = t922;
    *(uint8_t*)0x7fff001fefce = t923;
    *(uint8_t*)0x7fff001fefcd = t924;
    *(uint8_t*)0x7fff001fefcc = t925;
    *(uint8_t*)0x7fff001fefcb = t926;
    *(uint8_t*)0x7fff001fefca = t927;
    *(uint8_t*)0x7fff001fefc9 = t928;
    *(uint64_t*)0x7fff001fefc8 = v15740;

    // 0x180e006b5: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001feed7 = 0x53;
    *(uint8_t*)0x7fff001feed6 = 0x6f;
    *(uint8_t*)0x7fff001feed5 = 0x90;
    *(uint8_t*)0x7fff001feed4 = 0x93;
    *(uint8_t*)0x7fff001feed3 = 0x1e;
    *(uint8_t*)0x7fff001feed2 = 0x26;
    *(uint8_t*)0x7fff001feed1 = 0x17;
    *(uint64_t*)0x7fff001feed0 = v15828;

    // 0x180e0070a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xa7d30d24882337d3;

    // 0x180e00717: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v16005;

    // 0x180e00727: cmp r11, rcx
    *(bytes<0>*)<sym> = t929;

    // 0x180e00798: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v16093;

    // 0x180e007c4: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001feebf = 0x9e;
    *(uint8_t*)0x7fff001feebe = 0x38;
    *(uint8_t*)0x7fff001feebd = 0x9c;
    *(uint8_t*)0x7fff001feebc = 0xbd;
    *(uint8_t*)0x7fff001feebb = 0x1a;
    *(uint8_t*)0x7fff001feeba = 0x74;
    *(uint8_t*)0x7fff001feeb9 = 0x77;
    *(uint64_t*)0x7fff001feeb8 = v16206;

    // 0x180e007d8: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001feee7 = 0xed;
    *(uint8_t*)0x7fff001feee6 = 0x92;
    *(uint8_t*)0x7fff001feee5 = 0x6e;
    *(uint8_t*)0x7fff001feee4 = 0x1d;
    *(uint8_t*)0x7fff001feee3 = 0x54;
    *(uint8_t*)0x7fff001feee2 = 0xc5;
    *(uint8_t*)0x7fff001feee1 = 0x10;
    *(uint64_t*)0x7fff001feee0 = v16142;

    // 0x180e007ef: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001feec7 = 0x8f;
    *(uint8_t*)0x7fff001feec6 = 0x1;
    *(uint8_t*)0x7fff001feec5 = 0xa2;
    *(uint8_t*)0x7fff001feec4 = 0x13;
    *(uint8_t*)0x7fff001feec3 = 0xd0;
    *(uint8_t*)0x7fff001feec2 = 0x35;
    *(uint8_t*)0x7fff001feec1 = 0xb4;
    *(uint64_t*)0x7fff001feec0 = v16259;

    // 0x180e00832: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001feecf = 0x86;
    *(uint8_t*)0x7fff001feece = 0x41;
    *(uint8_t*)0x7fff001feecd = 0x55;
    *(uint8_t*)0x7fff001feecc = 0x54;
    *(uint8_t*)0x7fff001feecb = 0x29;
    *(uint8_t*)0x7fff001feeca = 0x7b;
    *(uint8_t*)0x7fff001feec9 = 0x5f;
    *(uint64_t*)0x7fff001feec8 = v16339;

    // 0x180e00839: mov ecx, r11d
    *(bytes<0>*)<sym> = t930;

    // 0x180e0083c: and ecx, eax
    *(bytes<0>*)<sym> = t931;

    // 0x180e0083e: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fefb7 = t932;
    *(uint8_t*)0x7fff001fefb6 = t933;
    *(uint8_t*)0x7fff001fefb5 = t934;
    *(uint8_t*)0x7fff001fefb4 = t935;
    *(uint8_t*)0x7fff001fefb3 = t936;
    *(uint8_t*)0x7fff001fefb2 = t937;
    *(uint8_t*)0x7fff001fefb1 = t938;
    *(uint64_t*)0x7fff001fefb0 = v16361;

    // 0x180e00855: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v16399;

    // 0x180e008cb: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15537;

    // 0x180e008f4: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fef17 = 0xcf;
    *(uint8_t*)0x7fff001fef16 = 0x68;
    *(uint8_t*)0x7fff001fef15 = 0xa5;
    *(uint8_t*)0x7fff001fef14 = 0x54;
    *(uint8_t*)0x7fff001fef13 = 0x7d;
    *(uint8_t*)0x7fff001fef12 = 0xc1;
    *(uint8_t*)0x7fff001fef11 = 0x43;
    *(uint64_t*)0x7fff001fef10 = v16504;

    // 0x180e0094a: mov edi, r13d
    *(bytes<0>*)<sym> = t939;

    // 0x180e0098e: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v16772;

    // 0x180e009ce: mov esi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t910;

    // 0x180e009d7: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fefa7 = t940;
    *(uint8_t*)0x7fff001fefa6 = t941;
    *(uint8_t*)0x7fff001fefa5 = t942;
    *(uint8_t*)0x7fff001fefa4 = t943;
    *(uint8_t*)0x7fff001fefa3 = t944;
    *(uint8_t*)0x7fff001fefa2 = t945;
    *(uint8_t*)0x7fff001fefa1 = t946;
    *(uint64_t*)0x7fff001fefa0 = v16698;

    // 0x180e009e8: cmp r11, rax
    *(bytes<0>*)<sym> = t947;

    // 0x180e009ee: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fefdd = t948;
    *(uint8_t*)0x7fff001fefdd = t948;

    // 0x180e009fe: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fef47 = t949;
    *(uint8_t*)0x7fff001fef46 = t950;
    *(uint8_t*)0x7fff001fef45 = t951;
    *(uint8_t*)0x7fff001fef44 = t952;
    *(uint8_t*)0x7fff001fef43 = t953;
    *(uint8_t*)0x7fff001fef42 = t954;
    *(uint8_t*)0x7fff001fef41 = t955;
    *(uint64_t*)0x7fff001fef40 = v16807;

    // 0x180e00a2a: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fef3f = t956;
    *(uint8_t*)0x7fff001fef3e = t957;
    *(uint8_t*)0x7fff001fef3d = t958;
    *(uint8_t*)0x7fff001fef3c = t959;
    *(uint8_t*)0x7fff001fef3b = t960;
    *(uint8_t*)0x7fff001fef3a = t961;
    *(uint8_t*)0x7fff001fef39 = t962;
    *(uint64_t*)0x7fff001fef38 = v16801;

    // 0x180e00a3b: cmp r14, rax
    *(bytes<0>*)<sym> = t963;

    // 0x180e00a41: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fefde = t964;
    *(uint8_t*)0x7fff001fefde = t964;

    // 0x180e00a7d: cmp r14, rax
    *(bytes<0>*)<sym> = t965;

    // 0x180e00a83: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fefdf = t966;
    *(uint8_t*)0x7fff001fefdf = t966;

    // 0x180e00a86: mov eax, ebx
    *(bytes<0>*)<sym> = t967;

    // 0x180e00a8c: movzx ecx, al
    *(bytes<0>*)<sym> = t968;
    *(bytes<0>*)<sym> = t969;

    // 0x180e00a8f: and ecx, esi
    *(bytes<0>*)<sym> = t970;

    // 0x180e00a91: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fef87 = t971;
    *(uint8_t*)0x7fff001fef86 = t972;
    *(uint8_t*)0x7fff001fef85 = t973;
    *(uint8_t*)0x7fff001fef84 = t974;
    *(uint8_t*)0x7fff001fef83 = t975;
    *(uint8_t*)0x7fff001fef82 = t976;
    *(uint8_t*)0x7fff001fef81 = t977;
    *(uint64_t*)0x7fff001fef80 = v17096;

    // 0x180e00a95: movzx eax, r10b
    *(bytes<0>*)<sym> = t978;
    *(bytes<0>*)<sym> = t979;

    // 0x180e00a99: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fef97 = t980;
    *(uint8_t*)0x7fff001fef96 = t981;
    *(uint8_t*)0x7fff001fef95 = t982;
    *(uint8_t*)0x7fff001fef94 = t983;
    *(uint8_t*)0x7fff001fef93 = t984;
    *(uint8_t*)0x7fff001fef92 = t985;
    *(uint8_t*)0x7fff001fef91 = t986;
    *(uint64_t*)0x7fff001fef90 = v17116;

    // 0x180e00aa0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fef27 = t987;
    *(uint8_t*)0x7fff001fef26 = t988;
    *(uint8_t*)0x7fff001fef25 = t989;
    *(uint8_t*)0x7fff001fef24 = t990;
    *(uint8_t*)0x7fff001fef23 = t991;
    *(uint8_t*)0x7fff001fef22 = t992;
    *(uint8_t*)0x7fff001fef21 = t993;
    *(uint64_t*)0x7fff001fef20 = v17129;

    // 0x180e00aaf: movzx edx, dil
    *(bytes<0>*)<sym> = t994;
    *(bytes<0>*)<sym> = t995;

    // 0x180e00ab3: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fef9f = t996;
    *(uint8_t*)0x7fff001fef9e = t997;
    *(uint8_t*)0x7fff001fef9d = t998;
    *(uint8_t*)0x7fff001fef9c = t999;
    *(uint8_t*)0x7fff001fef9b = t1000;
    *(uint8_t*)0x7fff001fef9a = t1001;
    *(uint8_t*)0x7fff001fef99 = t1002;
    *(uint64_t*)0x7fff001fef98 = v17158;

    // 0x180e00ad2: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001feeff = t1003;
    *(uint8_t*)0x7fff001feefe = t1004;
    *(uint8_t*)0x7fff001feefd = t1005;
    *(uint8_t*)0x7fff001feefc = t1006;
    *(uint8_t*)0x7fff001feefb = t1007;
    *(uint8_t*)0x7fff001feefa = t1008;
    *(uint8_t*)0x7fff001feef9 = t1009;
    *(uint64_t*)0x7fff001feef8 = v17192;

    // 0x180e00b46: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fef1f = t1010;
    *(uint8_t*)0x7fff001fef1e = t1011;
    *(uint8_t*)0x7fff001fef1d = t1012;
    *(uint8_t*)0x7fff001fef1c = t1013;
    *(uint8_t*)0x7fff001fef1b = t1014;
    *(uint8_t*)0x7fff001fef1a = t1015;
    *(uint8_t*)0x7fff001fef19 = t1016;
    *(uint64_t*)0x7fff001fef18 = v17299;

    // 0x180e00b56: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v17314;

    // 0x180e00b7f: cmp rax, r14
    *(bytes<0>*)<sym> = v17344;

    // 0x180e00b94: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001fef8f = t1017;
    *(uint8_t*)0x7fff001fef8e = t1018;
    *(uint8_t*)0x7fff001fef8d = t1019;
    *(uint8_t*)0x7fff001fef8c = t1020;
    *(uint8_t*)0x7fff001fef8b = t1021;
    *(uint8_t*)0x7fff001fef8a = t1022;
    *(uint8_t*)0x7fff001fef89 = t1023;
    *(uint64_t*)0x7fff001fef88 = v17392;

    // 0x180e00b9d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x7f;
    *(uint8_t*)0x7fff001feeea = 0xff;
    *(uint8_t*)0x7fff001feee9 = 0xb6;
    *(uint64_t*)0x7fff001feee8 = v17405;

    // 0x180e00ba9: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fef67 = t1024;
    *(uint8_t*)0x7fff001fef66 = t1025;
    *(uint8_t*)0x7fff001fef65 = t1026;
    *(uint8_t*)0x7fff001fef64 = t1027;
    *(uint8_t*)0x7fff001fef63 = t1028;
    *(uint8_t*)0x7fff001fef62 = t1029;
    *(uint8_t*)0x7fff001fef61 = t1030;
    *(uint64_t*)0x7fff001fef60 = v17418;

    // 0x180e00bb5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fef5f = t1031;
    *(uint8_t*)0x7fff001fef5e = t1032;
    *(uint8_t*)0x7fff001fef5d = t1033;
    *(uint8_t*)0x7fff001fef5c = t1034;
    *(uint8_t*)0x7fff001fef5b = t1035;
    *(uint8_t*)0x7fff001fef5a = t1036;
    *(uint8_t*)0x7fff001fef59 = t1037;
    *(uint64_t*)0x7fff001fef58 = v17431;

    // 0x180e00bc4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint64_t*)0x7fff001fef70 = v17444;

    // 0x180e00bd0: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v17457;

    // 0x180e00bdf: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v17470;

    // 0x180e00bf6: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint64_t*)0x7fff001fef00 = v17485;

    // 0x180e00c05: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v17498;

    // 0x180e00c14: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fef4f = t1038;
    *(uint8_t*)0x7fff001fef4e = t1039;
    *(uint8_t*)0x7fff001fef4d = t1040;
    *(uint8_t*)0x7fff001fef4c = t1041;
    *(uint8_t*)0x7fff001fef4b = t1042;
    *(uint8_t*)0x7fff001fef4a = t1043;
    *(uint8_t*)0x7fff001fef49 = t1044;
    *(uint64_t*)0x7fff001fef48 = v17511;

    // 0x180e00c6a: cmp r10, r14
    *(bytes<0>*)<sym> = v17575;

    // 0x180e00c82: movdqu xmmword ptr [r8 + r14], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x180e00c88: mov qword ptr [r11 + rcx], rdi
    *(uint64_t*)0x7fff001feea0 = v17483;

    // 0x180e00cc9: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint64_t*)0x7fff001feea0 = v17709;

    // 0x180e00cd7: mov word ptr [rcx + rax], di
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint16_t*)0x7fff001feea0 = 0x0;

    // 0x180e00d2a: cmp r11, rcx
    *(bytes<0>*)<sym> = t1045;

    // 0x180e00e7f: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fefcf = t1046;
    *(uint8_t*)0x7fff001fefce = t1047;
    *(uint8_t*)0x7fff001fefcd = t1048;
    *(uint8_t*)0x7fff001fefcc = t1049;
    *(uint8_t*)0x7fff001fefcb = t1050;
    *(uint8_t*)0x7fff001fefca = t1051;
    *(uint8_t*)0x7fff001fefc9 = t1052;
    *(uint64_t*)0x7fff001fefc8 = v18187;

    // 0x180e00e94: mov eax, r11d
    *(bytes<0>*)<sym> = t1053;

    // 0x180e00e99: cmp r9, 0x60
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e00eaf: movzx r8d, al
    *(bytes<0>*)<sym> = t1054;
    *(bytes<0>*)<sym> = t1055;

    // 0x180e00eb6: and ecx, 1
    *(bytes<0>*)<sym> = t1056;

    // 0x180e00f17: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fefff = t1046;
    *(uint8_t*)0x7fff001feffe = t1047;
    *(uint8_t*)0x7fff001feffd = t1048;
    *(uint8_t*)0x7fff001feffc = t1049;
    *(uint8_t*)0x7fff001feffb = t1050;
    *(uint8_t*)0x7fff001feffa = t1051;
    *(uint8_t*)0x7fff001feff9 = t1052;
    *(uint64_t*)0x7fff001feff8 = v18187;

    // 0x180e00f1b: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001ff077 = t1057;
    *(uint8_t*)0x7fff001ff076 = t1058;
    *(uint8_t*)0x7fff001ff075 = t1059;
    *(uint8_t*)0x7fff001ff074 = t1060;
    *(uint8_t*)0x7fff001ff073 = t1061;
    *(uint8_t*)0x7fff001ff072 = t1062;
    *(uint8_t*)0x7fff001ff071 = t1063;
    *(uint64_t*)0x7fff001ff070 = v18326;

    // 0x180e00f20: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001ff07f = t1064;
    *(uint8_t*)0x7fff001ff07e = t1065;
    *(uint8_t*)0x7fff001ff07d = t1066;
    *(uint8_t*)0x7fff001ff07c = t1067;
    *(uint8_t*)0x7fff001ff07b = t1068;
    *(uint8_t*)0x7fff001ff07a = t1069;
    *(uint8_t*)0x7fff001ff079 = t1070;
    *(uint64_t*)0x7fff001ff078 = v18353;

    // 0x180e00f3d: movzx edx, dl
    *(bytes<0>*)<sym> = t1071;
    *(bytes<0>*)<sym> = t1072;

    // 0x180e00f4a: mov qword ptr [r12 + 0xa0], rcx
    *(uint8_t*)0x7fff001ff09f = t1073;
    *(uint8_t*)0x7fff001ff09e = t1074;
    *(uint8_t*)0x7fff001ff09d = t1075;
    *(uint8_t*)0x7fff001ff09c = t1076;
    *(uint8_t*)0x7fff001ff09b = t1077;
    *(uint8_t*)0x7fff001ff09a = t1078;
    *(uint8_t*)0x7fff001ff099 = t1079;
    *(uint64_t*)0x7fff001ff098 = v18471;

    // 0x180e00f76: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v18506;

    // 0x180e00fa8: mov qword ptr [r12 + 0xc0], rcx
    *(uint8_t*)0x7fff001ff0bf = t1080;
    *(uint8_t*)0x7fff001ff0be = t1081;
    *(uint8_t*)0x7fff001ff0bd = t1082;
    *(uint8_t*)0x7fff001ff0bc = t1083;
    *(uint8_t*)0x7fff001ff0bb = t1084;
    *(uint8_t*)0x7fff001ff0ba = t1085;
    *(uint8_t*)0x7fff001ff0b9 = t1086;
    *(uint64_t*)0x7fff001ff0b8 = v18547;

    // 0x180e00fb9: movzx edi, cl
    *(bytes<0>*)<sym> = t1087;
    *(bytes<0>*)<sym> = t1088;

    // 0x180e00fbc: and edi, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1089;

    // 0x180e00fca: movzx ecx, cl
    *(bytes<0>*)<sym> = t1090;
    *(bytes<0>*)<sym> = t1091;

    // 0x180e00fcd: and ecx, 1
    *(bytes<0>*)<sym> = t1092;

    // 0x180e00fe7: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v18648;

    // 0x180e00fef: mov qword ptr [r12 + 0x140], rdi
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v18640;

    // 0x180e01021: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001ff16f = 0x0;
    *(uint8_t*)0x7fff001ff16e = 0x0;
    *(uint8_t*)0x7fff001ff16d = 0x0;
    *(uint8_t*)0x7fff001ff16c = 0x0;
    *(uint8_t*)0x7fff001ff16b = 0x0;
    *(uint8_t*)0x7fff001ff16a = 0x0;
    *(uint8_t*)0x7fff001ff169 = 0x0;
    *(uint64_t*)0x7fff001ff168 = v18704;

    // 0x180e0103c: mov qword ptr [r12 + 0x188], r10
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v18743;

    // 0x180e01044: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001ff17f = 0x0;
    *(uint8_t*)0x7fff001ff17e = 0x0;
    *(uint8_t*)0x7fff001ff17d = 0x0;
    *(uint8_t*)0x7fff001ff17c = 0x0;
    *(uint8_t*)0x7fff001ff17b = 0x0;
    *(uint8_t*)0x7fff001ff17a = 0x0;
    *(uint8_t*)0x7fff001ff179 = 0x0;
    *(uint64_t*)0x7fff001ff178 = v18735;

    // 0x180e0109a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001ff197 = t1093;
    *(uint8_t*)0x7fff001ff196 = t1094;
    *(uint8_t*)0x7fff001ff195 = t1095;
    *(uint8_t*)0x7fff001ff194 = t1096;
    *(uint8_t*)0x7fff001ff193 = t1097;
    *(uint8_t*)0x7fff001ff192 = t1098;
    *(uint8_t*)0x7fff001ff191 = t1099;
    *(uint64_t*)0x7fff001ff190 = v18840;

    // 0x180e010d1: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001ff19f = t1100;
    *(uint8_t*)0x7fff001ff19e = t1101;
    *(uint8_t*)0x7fff001ff19d = t1102;
    *(uint8_t*)0x7fff001ff19c = t1103;
    *(uint8_t*)0x7fff001ff19b = t1104;
    *(uint8_t*)0x7fff001ff19a = t1105;
    *(uint8_t*)0x7fff001ff199 = t1106;
    *(uint64_t*)0x7fff001ff198 = v18895;

    // 0x1803d72e5: call 0x180390039
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x1;
    *(uint8_t*)0x7fff001feff3 = 0x80;
    *(uint8_t*)0x7fff001feff2 = 0x3d;
    *(uint8_t*)0x7fff001feff1 = 0x72;
    *(uint64_t*)0x7fff001feff0 = 0x1803d72ea;
```
