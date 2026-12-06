# Devirtualized pseudocode — chain driver_14043fd06

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043fd06` |
| seed | `0xd749bf5b8d7933b8` |
| insns_emulated | `4000` |
| expected_insns | `4101` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25176` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2066 |
| raw mem_writes | 7301 |
| stmts after lifting | 6531 |
| constant-only writes before fold | 3753 |
| constant-only writes after fold  | 3753 |
| byte-stores coalesced | 489 |
| stmts killed by DCE | 3035 |
| CSE duplicate RHS avoided | 133 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25178
```

## CSE common sub-expressions

```
    t1 = (v4180 - v4182)
    t2 = (v4207 - v2831)
    t3 = (v4721 ^ v3058)
    t4 = (v5399 ^ v5395)
    t5 = (v5401 * v5395)
    t6 = (v5412 >> 0x3c)
    t7 = (v5421 >> 0x20)
    t8 = (v5423 >> (zext<64>(extract<7:0>(v5414)) & 0x3f))
    t9 = (v5439 ^ v5437)
   t10 = (v5441 * v5437)
   t11 = (v5452 >> 0x3c)
   t12 = (v5461 >> 0x20)
   t13 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t14 = (v5430 ^ v5408)
   t15 = (v5477 * v5395)
   t16 = (v5470 ^ v5448)
   t17 = (v5488 * v5437)
   t18 = (v5501 ^ v5499)
   t19 = (v5503 * v5499)
   t20 = (v5514 >> 0x3c)
   t21 = (v5523 >> 0x20)
   t22 = (v5525 >> (zext<64>(extract<7:0>(v5516)) & 0x3f))
   t23 = (v5532 ^ v5510)
   t24 = (v5539 * v5499)
   t25 = (v5546 ^ v5495)
   t26 = (v5559 ^ v5557)
   t27 = (v5561 * v5557)
   t28 = (v5572 >> 0x3c)
   t29 = (v5581 >> 0x20)
   t30 = (v5583 >> (zext<64>(extract<7:0>(v5574)) & 0x3f))
   t31 = (v5597 ^ v5550)
   t32 = (v5590 ^ v5568)
   t33 = (v5606 * v5557)
   t34 = (v5613 ^ v5495)
   t35 = (v5624 ^ v5617)
   t36 = (v5484 ^ v5495)
   t37 = (v5651 + v5633)
   t38 = (v5626 | v5599)
   t39 = concat(0x0, ((v5673 == 1) ? 0x1 : 0x0))
   t40 = (v5679 ^ v5677)
   t41 = (v5681 * v5677)
   t42 = (v5692 >> 0x3c)
   t43 = (v5701 >> 0x20)
   t44 = (v5703 >> (zext<64>(extract<7:0>(v5694)) & 0x3f))
   t45 = (v5710 ^ v5688)
   t46 = (v5717 * v5677)
   t47 = (v5724 ^ v5495)
   t48 = concat(0x0, ((v5743 == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5749)
   t50 = (v5653 * v5757)
   t51 = (v6179 - v6035)
   t52 = (v6189 + v6035)
   t53 = (v6172 - v6193)
   t54 = (v6209 + v6201)
   t55 = (v6227 ^ v6223)
   t56 = (v6229 * v6223)
   t57 = (v6240 >> 0x3c)
   t58 = (v6249 >> 0x20)
   t59 = (v6251 >> (zext<64>(extract<7:0>(v6242)) & 0x3f))
   t60 = (v6219 + v6193)
   t61 = (v6273 ^ v6275)
   t62 = (v6277 * v6275)
   t63 = (v6288 >> 0x3c)
   t64 = (v6297 >> 0x20)
   t65 = (v6299 >> (zext<64>(extract<7:0>(v6290)) & 0x3f))
   t66 = (v6258 ^ v6236)
   t67 = (v6313 * v6223)
   t68 = (v6306 ^ v6284)
   t69 = (v6324 * v6275)
   t70 = (v6320 ^ v6331)
   t71 = (v6342 ^ v6335)
   t72 = (v6353 ^ v6351)
   t73 = (v6355 * v6351)
   t74 = (v6366 >> 0x3c)
   t75 = (v6375 >> 0x20)
   t76 = (v6377 >> (zext<64>(extract<7:0>(v6368)) & 0x3f))
   t77 = (v6384 ^ v6362)
   t78 = (v6391 * v6351)
   t79 = (v6398 ^ v6331)
   t80 = (v6409 ^ v6402)
   t81 = (v6442 - v6265)
   t82 = (v6411 | v6344)
   t83 = concat(0x5fb1ae, ((v6461 == 1) ? 0x1 : 0x0))
   t84 = (v6467 ^ v6465)
   t85 = (v6469 * v6465)
   t86 = (v6480 >> 0x3c)
   t87 = (v6489 >> 0x20)
   t88 = (v6491 >> (zext<64>(extract<7:0>(v6482)) & 0x3f))
   t89 = (v6498 ^ v6476)
   t90 = (v6505 * v6465)
   t91 = (v6512 ^ v6331)
   t92 = concat(0x0, ((v6545 == 1) ? 0x1 : 0x0))
   t93 = (v6553 ^ v6551)
   t94 = (v6555 * v6551)
   t95 = (v6566 >> 0x3c)
   t96 = (v6575 >> 0x20)
   t97 = (v6577 >> (zext<64>(extract<7:0>(v6568)) & 0x3f))
   t98 = (v6584 ^ v6562)
   t99 = (v6609 * v6551)
  t100 = (v6616 ^ v6331)
  t101 = (v6620 - v6265)
  t102 = (v6643 + v6635)
  t103 = (v6937 - v6929)
  t104 = (v7042 - v6265)
  t105 = (v7081 + v7073)
  t106 = (v6929 + v2805)
  t107 = (v7107 + v7099)
  t108 = (v7183 - v7174)
  t109 = (v7193 * v5750)
  t110 = (v7174 + v7195)
  t111 = (v7207 * v7181)
  t112 = (v7209 - v7199)
  t113 = (v7195 + v7221)
  t114 = (v7185 - v7225)
  t115 = (v7250 - v7199)
  t116 = (v7252 + v7243)
  t117 = (v7268 - v7199)
  t118 = (v7199 + v7221)
  t119 = (v7270 - v7221)
  t120 = (v7260 - v7221)
  t121 = (v7278 + v7302)
  t122 = (v7233 - v7302)
  t123 = (v7294 - v7302)
  t124 = (v7372 + v7364)
  t125 = zext<?>(v7427)
  t126 = zext<?>(v7430)
  t127 = zext<?>(v7438)
  t128 = zext<?>(v7441)
  t129 = zext<?>(v7449)
  t130 = zext<?>(v7458)
  t131 = zext<?>(v7461)
  t132 = zext<?>(v7469)
  t133 = zext<?>(v7478)
  t134 = zext<?>(v7481)
  t135 = zext<?>(v7490)
  t136 = (v7498 >> 0x18)
  t137 = zext<?>(v7507)
  t138 = zext<?>(v7510)
  t139 = (v7518 >> 0x17)
  t140 = zext<?>(v7529)
  t141 = concat(0x0, (((~(v7546) & ~(v7550)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7579)
  t143 = zext<?>(v7590)
  t144 = zext<?>(v7599)
  t145 = (v7600 << 0x18)
  t146 = (v7491 | v7610)
  t147 = zext<?>(v7624)
  t148 = (v7634 >> 0x30)
  t149 = (v7632 >> 0x2f)
  t150 = zext<?>(v7650)
  t151 = zext<?>(v7658)
  t152 = concat(0x0, (((~(v7675) & ~(v7679)) == 1) ? 0x1 : 0x0))
  t153 = zext<?>(v7707)
  t154 = concat(0x0, ((v7714 == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v7718)
  t156 = zext<?>(v7726)
  t157 = zext<?>(v7734)
  t158 = concat(extract<63:16>(v7636), (extract<15:0>(v7636) + zext<?>(v7745)))
  t159 = zext<?>(v7759)
  t160 = zext<?>(v7768)
  t161 = (v7769 << 0x30)
  t162 = (v7617 & v7784)
  t163 = (v7786 | v7777)
  t164 = (v7823 - v7800)
  t165 = (v7815 & v7841)
  t166 = (v7843 - v7800)
  t167 = (v7850 - v7837)
  t168 = (v7825 - v7837)
  t169 = (v7837 + v7800)
  t170 = (v7885 + v7895)
  t171 = (v7877 - v7895)
  t172 = (v8047 - v8049)
  t173 = (v8059 + v8049)
  t174 = (v8102 - v8095)
  t175 = (v8112 + v8104)
  t176 = (v8124 + v8132)
  t177 = (v8390 - v8383)
  t178 = (v8417 >> 0x2a)
  t179 = (v8436 - v8383)
  t180 = (v8432 + v8383)
  t181 = (v8438 - v8432)
  t182 = (v8428 - v8432)
  t183 = (v8446 + v8466)
  t184 = (v8478 - v8466)
  t185 = (v8684 - v8677)
  t186 = (v8694 + v8686)
  t187 = (v8706 + v8714)
  t188 = (v8726 - v8728)
  t189 = (v8740 + v8728)
  t190 = (v8746 - v8744)
  t191 = (v8762 - v8744)
  t192 = (v8744 + v8758)
  t193 = (v8764 - v8758)
  t194 = (v8758 + v8740)
  t195 = (v8796 - v8788)
  t196 = (v8858 - v8851)
  t197 = (v8868 + v8860)
  t198 = (v8960 - v8958)
  t199 = (v8419 - v8958)
  t200 = (v8958 + v8974)
  t201 = (v8978 - v8974)
  t202 = (v8962 - v8974)
  t203 = (v8986 + v9010)
  t204 = (v9002 - v9010)
  t205 = (v9044 - v9046)
  t206 = (v9056 + v9046)
  t207 = (v9356 - v9358)
  t208 = (v9358 + v2805)
  t209 = (v9382 + v9380)
  t210 = (v9384 + v9368)
  t211 = (v9411 * v9413)
  t212 = (v9419 * v9413)
  t213 = (v9425 + v9421)
  t214 = (v9421 - v9435)
  t215 = (v9439 + v9447)
  t216 = (v9439 - v9451)
  t217 = (v9463 + v9455)
  t218 = (v9485 + v9477)
  t219 = (v9499 + v9447)
  t220 = (v9415 + v3006)
  t221 = (v9519 + v9435)
  t222 = (v9527 + v9451)
  t223 = (v9567 + v9559)
  t224 = (v9569 + v9094)
  t225 = zext<?>(v10391)
  t226 = zext<?>(v10468)
  t227 = zext<?>(v10545)
  t228 = zext<?>(v10698)
  t229 = zext<?>(v10927)
  t230 = zext<?>(v10966)
  t231 = zext<?>(v11043)
  t232 = zext<?>(v11158)
  t233 = zext<?>(v11197)
  t234 = (v11559 << 0x2a)
  t235 = (v11561 | v11393)
  t236 = zext<?>(v12141)
  t237 = zext<?>(v12262)
  t238 = zext<?>(v12293)
  t239 = zext<?>(v12384)
  t240 = zext<?>(v12445)
  t241 = zext<?>(v12476)
  t242 = zext<?>(v12657)
  t243 = zext<?>(v12778)
  t244 = zext<?>(v12839)
  t245 = zext<?>(v12900)
  t246 = -(v14446)
  t247 = (v14499 + v14480)
  t248 = (v15162 ^ v15160)
  t249 = (v15164 * v15160)
  t250 = (v15175 >> 0x3c)
  t251 = (v15184 >> 0x20)
  t252 = (v15186 >> (zext<64>(extract<7:0>(v15177)) & 0x3f))
  t253 = (v15193 ^ v15171)
  t254 = (v15209 ^ v15207)
  t255 = (v15211 * v15207)
  t256 = (v15222 >> 0x3c)
  t257 = (v15231 >> 0x20)
  t258 = (v15233 >> (zext<64>(extract<7:0>(v15224)) & 0x3f))
  t259 = (v15200 * v15160)
  t260 = (v15240 ^ v15218)
  t261 = (v15251 * v15207)
  t262 = (v15258 ^ v15247)
  t263 = (v15271 ^ v15269)
  t264 = (v15273 * v15269)
  t265 = (v15284 >> 0x3c)
  t266 = (v15293 >> 0x20)
  t267 = (v15295 >> (zext<64>(extract<7:0>(v15286)) & 0x3f))
  t268 = (v15309 ^ v15262)
  t269 = (v15302 ^ v15280)
  t270 = (v15318 * v15269)
  t271 = (v15325 ^ v15247)
  t272 = (v15336 ^ v15329)
  t273 = (v15338 | v15311)
  t274 = (v15354 ^ v15352)
  t275 = (v15356 * v15352)
  t276 = (v15367 >> 0x3c)
  t277 = (v15376 >> 0x20)
  t278 = (v15378 >> (zext<64>(extract<7:0>(v15369)) & 0x3f))
  t279 = (v15385 ^ v15363)
  t280 = (v15392 * v15352)
  t281 = (v15399 ^ v15247)
  t282 = (v15410 ^ v15403)
  t283 = (v15412 | v15345)
  t284 = concat(0x0, ((v15503 == 1) ? 0x1 : 0x0))
  t285 = zext<?>(v15616)
  t286 = (v15158 ^ v15626)
  t287 = (v15628 * v15626)
  t288 = (v15639 >> 0x3c)
  t289 = (v15648 >> 0x20)
  t290 = (v15650 >> (zext<64>(extract<7:0>(v15641)) & 0x3f))
  t291 = (v15657 ^ v15635)
  t292 = (v15664 * v15626)
  t293 = (v15671 ^ v15247)
  t294 = (v15695 - v15481)
  t295 = (v15711 + v15703)
  t296 = (v15713 * v15624)
  t297 = (v15729 + v15737)
  t298 = (v15791 + v15799)
  t299 = (v15811 - v15799)
  t300 = (v15813 * v15624)
  t301 = (v15832 + v15803)
  t302 = (v15520 - v15561)
  t303 = (v15864 * v15881)
  t304 = (v15899 + v15561)
  t305 = zext<?>(v15926)
  t306 = zext<?>(v15934)
  t307 = zext<?>(v15949)
  t308 = zext<?>(v15954)
  t309 = zext<?>(v15962)
  t310 = (v15986 >> 0x1e)
  t311 = zext<?>(v15997)
  t312 = zext<?>(v16000)
  t313 = zext<?>(v16008)
  t314 = zext<?>(v16011)
  t315 = concat(0x0, (((~(v16045) & ~(v16049)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v16063)
  t317 = zext<?>(v16079)
  t318 = zext<?>(v16088)
  t319 = (v16080 << 0x1e)
  t320 = (v16110 >> 0x3c)
  t321 = concat(0x0, extract<7:0>(v16112))
  t322 = (0x16c7c + (v16203 + v15741))
  t323 = concat(extract<63:8>(v16233), (((~(v16197) & ~(v16201)) == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v16248)
  t325 = zext<?>(v16257)
  t326 = concat(extract<63:8>(v16258), ((v16271 == 1) ? 0x1 : 0x0))
  t327 = concat(0x0, ((((~(v16045) & ~(v16049)) == 1) ? 0x1 : 0x0) & ((v16271 == 1) ? 0x1 : 0x0)))
  t328 = concat(0x0, (((((~(v16045) & ~(v16049)) == 1) ? 0x1 : 0x0) & ((v16271 == 1) ? 0x1 : 0x0)) | (((~(v16197) & ~(v16201)) == 1) ? 0x1 : 0x0)))
  t329 = concat(0x0, ((((((~(v16045) & ~(v16049)) == 1) ? 0x1 : 0x0) & ((v16271 == 1) ? 0x1 : 0x0)) | (((~(v16197) & ~(v16201)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v16112)))
  t330 = concat(0x0, (extract<7:0>(v16112) - ((((((~(v16045) & ~(v16049)) == 1) ? 0x1 : 0x0) & ((v16271 == 1) ? 0x1 : 0x0)) | (((~(v16197) & ~(v16201)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v16112))))
  t331 = (v16321 & v16103)
  t332 = zext<?>(v16331)
  t333 = (v16332 << 0x3c)
  t334 = (v16323 | v16334)
  t335 = (v16348 - v16341)
  t336 = (v16350 * v16358)
  t337 = (v16360 + v16341)
  t338 = (v16383 - v16341)
  t339 = (v16385 * v16358)
  t340 = (v16393 + v16341)
  t341 = (v16440 | v16447)
  t342 = (v16462 * v16449)
  t343 = (v16470 + v16460)
  t344 = (v16497 * v16358)
  t345 = (v16532 * v16358)
  t346 = (v16600 - v16598)
  t347 = (v16610 + v16602)
  t348 = (v16612 * v16447)
  t349 = (v16632 + v16640)
  t350 = (v16677 * v16447)
  t351 = (v16697 + v16685)
  t352 = (v16713 + v16705)
  t353 = (v16715 + v16205)
  t354 = (v16897 * v16895)
  t355 = (v16903 >> 0x20)
  t356 = (v16912 >> 0x3c)
  t357 = (v16905 >> (zext<64>(extract<7:0>(v16914)) & 0x3f))
  t358 = (v16921 ^ v16899)
  t359 = (v16930 * v16895)
  t360 = (v16937 ^ v16891)
  t361 = (v16893 << 0x30)
  t362 = (v16948 | v16787)
  t363 = (v16962 * v16941)
  t364 = -(v16964)
  t365 = (v16980 * v16941)
  t366 = (v16986 ^ v16891)
  t367 = (v16988 ^ v16982)
  t368 = (v17002 * v16941)
  t369 = (v17008 - v17004)
  t370 = extract<63:56>(v2048)
  t371 = extract<55:48>(v2048)
  t372 = extract<47:40>(v2048)
  t373 = extract<39:32>(v2048)
  t374 = extract<31:24>(v2048)
  t375 = extract<23:16>(v2048)
  t376 = extract<15:8>(v2048)
  t377 = extract<63:56>(v2050)
  t378 = extract<55:48>(v2050)
  t379 = extract<47:40>(v2050)
  t380 = extract<39:32>(v2050)
  t381 = extract<31:24>(v2050)
  t382 = extract<23:16>(v2050)
  t383 = extract<15:8>(v2050)
  t384 = extract<63:56>(v2054)
  t385 = extract<55:48>(v2054)
  t386 = extract<47:40>(v2054)
  t387 = extract<39:32>(v2054)
  t388 = extract<31:24>(v2054)
  t389 = extract<23:16>(v2054)
  t390 = extract<15:8>(v2054)
  t391 = extract<63:56>(v2058)
  t392 = extract<55:48>(v2058)
  t393 = extract<47:40>(v2058)
  t394 = extract<39:32>(v2058)
  t395 = extract<31:24>(v2058)
  t396 = extract<23:16>(v2058)
  t397 = extract<15:8>(v2058)
  t398 = extract<63:56>(v2056)
  t399 = extract<55:48>(v2056)
  t400 = extract<47:40>(v2056)
  t401 = extract<39:32>(v2056)
  t402 = extract<31:24>(v2056)
  t403 = extract<23:16>(v2056)
  t404 = extract<15:8>(v2056)
  t405 = extract<63:56>(v2051)
  t406 = extract<55:48>(v2051)
  t407 = extract<47:40>(v2051)
  t408 = extract<39:32>(v2051)
  t409 = extract<31:24>(v2051)
  t410 = extract<23:16>(v2051)
  t411 = extract<15:8>(v2051)
  t412 = extract<63:56>(v2053)
  t413 = extract<55:48>(v2053)
  t414 = extract<47:40>(v2053)
  t415 = extract<39:32>(v2053)
  t416 = extract<31:24>(v2053)
  t417 = extract<23:16>(v2053)
  t418 = extract<15:8>(v2053)
  t419 = extract<63:56>(v2055)
  t420 = extract<55:48>(v2055)
  t421 = extract<47:40>(v2055)
  t422 = extract<39:32>(v2055)
  t423 = extract<31:24>(v2055)
  t424 = extract<23:16>(v2055)
  t425 = extract<15:8>(v2055)
  t426 = extract<63:56>(v2057)
  t427 = extract<55:48>(v2057)
  t428 = extract<47:40>(v2057)
  t429 = extract<39:32>(v2057)
  t430 = extract<31:24>(v2057)
  t431 = extract<23:16>(v2057)
  t432 = extract<15:8>(v2057)
  t433 = extract<63:56>(v2403)
  t434 = extract<55:48>(v2403)
  t435 = extract<47:40>(v2403)
  t436 = extract<39:32>(v2403)
  t437 = extract<31:24>(v2403)
  t438 = extract<23:16>(v2403)
  t439 = extract<15:8>(v2403)
  t440 = extract<63:56>(v2059)
  t441 = extract<55:48>(v2059)
  t442 = extract<47:40>(v2059)
  t443 = extract<39:32>(v2059)
  t444 = extract<31:24>(v2059)
  t445 = extract<23:16>(v2059)
  t446 = extract<15:8>(v2059)
  t447 = extract<63:56>(v2049)
  t448 = extract<55:48>(v2049)
  t449 = extract<47:40>(v2049)
  t450 = extract<39:32>(v2049)
  t451 = extract<31:24>(v2049)
  t452 = extract<23:16>(v2049)
  t453 = extract<15:8>(v2049)
  t454 = extract<63:56>(v2818)
  t455 = extract<55:48>(v2818)
  t456 = extract<47:40>(v2818)
  t457 = extract<39:32>(v2818)
  t458 = extract<31:24>(v2818)
  t459 = extract<23:16>(v2818)
  t460 = extract<15:8>(v2818)
  t461 = extract<63:56>(v2831)
  t462 = extract<55:48>(v2831)
  t463 = extract<47:40>(v2831)
  t464 = extract<39:32>(v2831)
  t465 = extract<31:24>(v2831)
  t466 = extract<23:16>(v2831)
  t467 = extract<15:8>(v2831)
  t468 = extract<63:56>(v2980)
  t469 = extract<55:48>(v2980)
  t470 = extract<47:40>(v2980)
  t471 = extract<39:32>(v2980)
  t472 = extract<31:24>(v2980)
  t473 = extract<23:16>(v2980)
  t474 = extract<15:8>(v2980)
  t475 = extract<63:56>(v2993)
  t476 = extract<55:48>(v2993)
  t477 = extract<47:40>(v2993)
  t478 = extract<39:32>(v2993)
  t479 = extract<31:24>(v2993)
  t480 = extract<23:16>(v2993)
  t481 = extract<15:8>(v2993)
  t482 = extract<63:56>(v3019)
  t483 = extract<55:48>(v3019)
  t484 = extract<47:40>(v3019)
  t485 = extract<39:32>(v3019)
  t486 = extract<31:24>(v3019)
  t487 = extract<23:16>(v3019)
  t488 = extract<15:8>(v3019)
  t489 = extract<63:56>(v3045)
  t490 = extract<55:48>(v3045)
  t491 = extract<47:40>(v3045)
  t492 = extract<39:32>(v3045)
  t493 = extract<31:24>(v3045)
  t494 = extract<23:16>(v3045)
  t495 = extract<15:8>(v3045)
  t496 = extract<63:56>(v3058)
  t497 = extract<55:48>(v3058)
  t498 = extract<47:40>(v3058)
  t499 = extract<39:32>(v3058)
  t500 = extract<31:24>(v3058)
  t501 = extract<23:16>(v3058)
  t502 = extract<15:8>(v3058)
  t503 = extract<63:56>(v3071)
  t504 = extract<55:48>(v3071)
  t505 = extract<47:40>(v3071)
  t506 = extract<39:32>(v3071)
  t507 = extract<31:24>(v3071)
  t508 = extract<23:16>(v3071)
  t509 = extract<15:8>(v3071)
  t510 = extract<63:56>(v3084)
  t511 = extract<55:48>(v3084)
  t512 = extract<47:40>(v3084)
  t513 = extract<39:32>(v3084)
  t514 = extract<31:24>(v3084)
  t515 = extract<23:16>(v3084)
  t516 = extract<15:8>(v3084)
  t517 = extract<63:56>(v3097)
  t518 = extract<55:48>(v3097)
  t519 = extract<47:40>(v3097)
  t520 = extract<39:32>(v3097)
  t521 = extract<31:24>(v3097)
  t522 = extract<23:16>(v3097)
  t523 = extract<15:8>(v3097)
  t524 = extract<63:56>(v3110)
  t525 = extract<55:48>(v3110)
  t526 = extract<47:40>(v3110)
  t527 = extract<39:32>(v3110)
  t528 = extract<31:24>(v3110)
  t529 = extract<23:16>(v3110)
  t530 = extract<15:8>(v3110)
  t531 = extract<63:56>(v3583)
  t532 = extract<55:48>(v3583)
  t533 = extract<47:40>(v3583)
  t534 = extract<39:32>(v3583)
  t535 = extract<31:24>(v3583)
  t536 = extract<23:16>(v3583)
  t537 = extract<15:8>(v3583)
  t538 = extract<63:56>(v4217)
  t539 = extract<55:48>(v4217)
  t540 = extract<47:40>(v4217)
  t541 = extract<39:32>(v4217)
  t542 = extract<31:24>(v4217)
  t543 = extract<23:16>(v4217)
  t544 = extract<15:8>(v4217)
  t545 = extract<63:56>(v4729)
  t546 = extract<55:48>(v4729)
  t547 = extract<47:40>(v4729)
  t548 = extract<39:32>(v4729)
  t549 = extract<31:24>(v4729)
  t550 = extract<23:16>(v4729)
  t551 = extract<15:8>(v4729)
  t552 = extract<63:56>(v5633)
  t553 = extract<55:48>(v5633)
  t554 = extract<47:40>(v5633)
  t555 = extract<39:32>(v5633)
  t556 = extract<31:24>(v5633)
  t557 = extract<23:16>(v5633)
  t558 = extract<15:8>(v5633)
  t559 = (v5728 - v5735)
  t560 = (extract<31:0>(v5747) & extract<31:0>(v5675))
  t561 = extract<63:56>(v5750)
  t562 = extract<55:48>(v5750)
  t563 = extract<47:40>(v5750)
  t564 = extract<39:32>(v5750)
  t565 = extract<31:24>(v5749)
  t566 = extract<23:16>(v5749)
  t567 = extract<15:8>(v5749)
  t568 = (v6523 - v6530)
  t569 = extract<63:56>(v7134)
  t570 = extract<55:48>(v7134)
  t571 = extract<47:40>(v7134)
  t572 = extract<39:32>(v7134)
  t573 = extract<31:24>(v7134)
  t574 = extract<23:16>(v7134)
  t575 = extract<15:8>(v7134)
  t576 = extract<63:56>(v7404)
  t577 = extract<55:48>(v7404)
  t578 = extract<47:40>(v7404)
  t579 = extract<39:32>(v7404)
  t580 = extract<31:24>(v7404)
  t581 = extract<23:16>(v7404)
  t582 = extract<15:8>(v7404)
  t583 = extract<31:0>(v7425)
  t584 = (v7427 & 0xffffff)
  t585 = (v7438 & 0x327147)
  t586 = (v7441 + v7441)
  t587 = extract<31:0>((0xffffffffffb27147 + v7425))
  t588 = (v7458 & 0xffffff)
  t589 = -(v7449)
  t590 = extract<31:0>((v7425 + v7470))
  t591 = (v7478 + 0xffb27147)
  t592 = (v7481 & 0xffffff)
  t593 = extract<31:0>(v7500)
  t594 = (v7507 & 0xffffff)
  t595 = (extract<31:0>(v7522) & 0x7c8c3)
  t596 = (v7490 - v7461)
  t597 = (v7461 - v7430)
  t598 = ((extract<31:0>(v7500) + 0xff83e461) + zext<?>(v7556))
  t599 = (v7579 - v7529)
  t600 = (v7590 - extract<31:0>(v7552))
  t601 = (v7599 & 0xffffff)
  t602 = (extract<31:0>(v7643) & 0x79cb)
  t603 = (v7579 & 0xffffff)
  t604 = (v7624 - v7658)
  t605 = extract<63:56>(v7683)
  t606 = extract<55:48>(v7683)
  t607 = extract<47:40>(v7683)
  t608 = extract<39:32>(v7683)
  t609 = extract<31:24>(v7683)
  t610 = extract<23:16>(v7683)
  t611 = extract<15:8>(v7683)
  t612 = (v7529 + extract<31:0>(v7552))
  t613 = (extract<31:0>(v7716) & extract<31:0>(v7552))
  t614 = (v7718 | extract<31:0>(v7681))
  t615 = (v7726 + v7650)
  t616 = (v7658 - v7510)
  t617 = (extract<31:0>(v7751) - v7734)
  t618 = (v7759 + 0x3ce5)
  t619 = extract<63:56>(v7800)
  t620 = extract<55:48>(v7800)
  t621 = extract<47:40>(v7800)
  t622 = extract<39:32>(v7800)
  t623 = extract<31:24>(v7800)
  t624 = extract<23:16>(v7800)
  t625 = extract<15:8>(v7800)
  t626 = extract<63:56>(v8074)
  t627 = extract<55:48>(v8074)
  t628 = extract<47:40>(v8074)
  t629 = extract<39:32>(v8074)
  t630 = extract<31:24>(v8074)
  t631 = extract<23:16>(v8074)
  t632 = extract<15:8>(v8074)
  t633 = extract<63:56>(v8136)
  t634 = extract<55:48>(v8136)
  t635 = extract<47:40>(v8136)
  t636 = extract<39:32>(v8136)
  t637 = extract<31:24>(v8136)
  t638 = extract<23:16>(v8136)
  t639 = extract<15:8>(v8136)
  t640 = extract<63:56>(v8492)
  t641 = extract<55:48>(v8492)
  t642 = extract<47:40>(v8492)
  t643 = extract<39:32>(v8492)
  t644 = extract<31:24>(v8492)
  t645 = extract<23:16>(v8492)
  t646 = extract<15:8>(v8492)
  t647 = extract<63:56>(v8830)
  t648 = extract<55:48>(v8830)
  t649 = extract<47:40>(v8830)
  t650 = extract<39:32>(v8830)
  t651 = extract<31:24>(v8830)
  t652 = extract<23:16>(v8830)
  t653 = extract<15:8>(v8830)
  t654 = extract<63:56>(v9094)
  t655 = extract<55:48>(v9094)
  t656 = extract<47:40>(v9094)
  t657 = extract<39:32>(v9094)
  t658 = extract<31:24>(v9094)
  t659 = extract<23:16>(v9094)
  t660 = extract<15:8>(v9094)
  t661 = extract<63:56>(v9109)
  t662 = extract<55:48>(v9109)
  t663 = extract<47:40>(v9109)
  t664 = extract<39:32>(v9109)
  t665 = extract<31:24>(v9109)
  t666 = extract<23:16>(v9109)
  t667 = extract<15:8>(v9109)
  t668 = extract<63:56>(v7946)
  t669 = extract<55:48>(v7946)
  t670 = extract<47:40>(v7946)
  t671 = extract<39:32>(v7946)
  t672 = extract<31:24>(v7946)
  t673 = extract<23:16>(v7946)
  t674 = extract<15:8>(v7946)
  t675 = extract<63:56>(v9146)
  t676 = extract<55:48>(v9146)
  t677 = extract<47:40>(v9146)
  t678 = extract<39:32>(v9146)
  t679 = extract<31:24>(v9146)
  t680 = extract<23:16>(v9146)
  t681 = extract<15:8>(v9146)
  t682 = extract<63:56>(v9159)
  t683 = extract<55:48>(v9159)
  t684 = extract<47:40>(v9159)
  t685 = extract<39:32>(v9159)
  t686 = extract<31:24>(v9159)
  t687 = extract<23:16>(v9159)
  t688 = extract<15:8>(v9159)
  t689 = extract<63:56>(v9172)
  t690 = extract<55:48>(v9172)
  t691 = extract<47:40>(v9172)
  t692 = extract<39:32>(v9172)
  t693 = extract<31:24>(v9172)
  t694 = extract<23:16>(v9172)
  t695 = extract<15:8>(v9172)
  t696 = extract<63:56>(v8718)
  t697 = extract<55:48>(v8718)
  t698 = extract<47:40>(v8718)
  t699 = extract<39:32>(v8718)
  t700 = extract<31:24>(v8718)
  t701 = extract<23:16>(v8718)
  t702 = extract<15:8>(v8718)
  t703 = extract<63:56>(v9207)
  t704 = extract<55:48>(v9207)
  t705 = extract<47:40>(v9207)
  t706 = extract<39:32>(v9207)
  t707 = extract<31:24>(v9207)
  t708 = extract<23:16>(v9207)
  t709 = extract<15:8>(v9207)
  t710 = extract<63:56>(v8950)
  t711 = extract<55:48>(v8950)
  t712 = extract<47:40>(v8950)
  t713 = extract<39:32>(v8950)
  t714 = extract<31:24>(v8950)
  t715 = extract<23:16>(v8950)
  t716 = extract<15:8>(v8950)
  t717 = extract<63:56>(v9042)
  t718 = extract<55:48>(v9042)
  t719 = extract<47:40>(v9042)
  t720 = extract<39:32>(v9042)
  t721 = extract<31:24>(v9042)
  t722 = extract<23:16>(v9042)
  t723 = extract<15:8>(v9042)
  t724 = extract<63:56>(v9060)
  t725 = extract<55:48>(v9060)
  t726 = extract<47:40>(v9060)
  t727 = extract<39:32>(v9060)
  t728 = extract<31:24>(v9060)
  t729 = extract<23:16>(v9060)
  t730 = extract<15:8>(v9060)
  t731 = extract<63:56>(v9392)
  t732 = extract<55:48>(v9392)
  t733 = extract<47:40>(v9392)
  t734 = extract<39:32>(v9392)
  t735 = extract<31:24>(v9392)
  t736 = extract<23:16>(v9392)
  t737 = extract<15:8>(v9392)
  t738 = extract<63:56>(v9611)
  t739 = extract<55:48>(v9611)
  t740 = extract<47:40>(v9611)
  t741 = extract<39:32>(v9611)
  t742 = extract<31:24>(v9611)
  t743 = extract<23:16>(v9611)
  t744 = extract<15:8>(v9611)
  t745 = extract<63:56>(v9617)
  t746 = extract<55:48>(v9617)
  t747 = extract<47:40>(v9617)
  t748 = extract<39:32>(v9617)
  t749 = extract<31:24>(v9617)
  t750 = extract<23:16>(v9617)
  t751 = extract<15:8>(v9617)
  t752 = extract<63:56>(v9623)
  t753 = extract<55:48>(v9623)
  t754 = extract<47:40>(v9623)
  t755 = extract<39:32>(v9623)
  t756 = extract<31:24>(v9623)
  t757 = extract<23:16>(v9623)
  t758 = extract<15:8>(v9623)
  t759 = extract<63:56>(v9631)
  t760 = extract<55:48>(v9631)
  t761 = extract<47:40>(v9631)
  t762 = extract<39:32>(v9631)
  t763 = extract<31:24>(v9631)
  t764 = extract<23:16>(v9631)
  t765 = extract<15:8>(v9631)
  t766 = extract<63:56>(v9661)
  t767 = extract<55:48>(v9661)
  t768 = extract<47:40>(v9661)
  t769 = extract<39:32>(v9661)
  t770 = extract<31:24>(v9661)
  t771 = extract<23:16>(v9661)
  t772 = extract<15:8>(v9661)
  t773 = extract<63:56>(v9641)
  t774 = extract<55:48>(v9641)
  t775 = extract<47:40>(v9641)
  t776 = extract<39:32>(v9641)
  t777 = extract<31:24>(v9641)
  t778 = extract<23:16>(v9641)
  t779 = extract<15:8>(v9641)
  t780 = extract<63:56>(v9645)
  t781 = extract<55:48>(v9645)
  t782 = extract<47:40>(v9645)
  t783 = extract<39:32>(v9645)
  t784 = extract<31:24>(v9645)
  t785 = extract<23:16>(v9645)
  t786 = extract<15:8>(v9645)
  t787 = extract<63:56>(v9647)
  t788 = extract<55:48>(v9647)
  t789 = extract<47:40>(v9647)
  t790 = extract<39:32>(v9647)
  t791 = extract<31:24>(v9647)
  t792 = extract<23:16>(v9647)
  t793 = extract<15:8>(v9647)
  t794 = extract<63:56>(v9653)
  t795 = extract<55:48>(v9653)
  t796 = extract<47:40>(v9653)
  t797 = extract<39:32>(v9653)
  t798 = extract<31:24>(v9653)
  t799 = extract<23:16>(v9653)
  t800 = extract<15:8>(v9653)
  t801 = extract<63:56>(v10033)
  t802 = extract<55:48>(v10033)
  t803 = extract<47:40>(v10033)
  t804 = extract<39:32>(v10033)
  t805 = extract<31:24>(v10033)
  t806 = extract<23:16>(v10033)
  t807 = extract<15:8>(v10033)
  t808 = extract<63:56>(v9663)
  t809 = extract<55:48>(v9663)
  t810 = extract<47:40>(v9663)
  t811 = extract<39:32>(v9663)
  t812 = extract<31:24>(v9663)
  t813 = extract<23:16>(v9663)
  t814 = extract<15:8>(v9663)
  t815 = concat(v9724, v9725, v9726, v9727, v9728, v9729, v9730, v9731, v9705, v9706, v9707, v9708, v9709, v9710, v9711, v9712)
  t816 = concat(v9754, v9755, v9756, v9757, v9758, v9759, v9760, v9761, v9735, v9736, v9737, v9738, v9739, v9740, v9741, v9742)
  t817 = concat(v9795, v9796, v9797, v9798, v9799, v9800, v9801, v9802, v9784, v9785, v9786, v9787, v9788, v9789, v9790, v9791)
  t818 = concat(v9901, v9902, v9903, v9904, v9905, v9906, v9907, v9908, v9863, v9864, v9865, v9866, v9867, v9868, v9869, v9870)
  t819 = concat(v10091, v10092, v10093, v10094, v10095, v10096, v10097, v10098, v10080, v10081, v10082, v10083, v10084, v10085, v10086, v10087)
  t820 = concat(v10113, v10114, v10115, v10116, v10117, v10118, v10119, v10120, v10102, v10103, v10104, v10105, v10106, v10107, v10108, v10109)
  t821 = concat(v10154, v10155, v10156, v10157, v10158, v10159, v10160, v10161, v10135, v10136, v10137, v10138, v10139, v10140, v10141, v10142)
  t822 = concat(v10214, v10215, v10216, v10217, v10218, v10219, v10220, v10221, v10195, v10196, v10197, v10198, v10199, v10200, v10201, v10202)
  t823 = concat(v10244, v10245, v10246, v10247, v10248, v10249, v10250, v10251, v10225, v10226, v10227, v10228, v10229, v10230, v10231, v10232)
  t824 = extract<63:56>(v11410)
  t825 = extract<55:48>(v11410)
  t826 = extract<47:40>(v11410)
  t827 = extract<39:32>(v11410)
  t828 = extract<31:24>(v11410)
  t829 = extract<23:16>(v11410)
  t830 = extract<15:8>(v11410)
  t831 = extract<63:56>(v11427)
  t832 = extract<55:48>(v11427)
  t833 = extract<47:40>(v11427)
  t834 = extract<39:32>(v11427)
  t835 = extract<31:24>(v11427)
  t836 = extract<23:16>(v11427)
  t837 = extract<15:8>(v11427)
  t838 = extract<63:56>(v11442)
  t839 = extract<55:48>(v11442)
  t840 = extract<47:40>(v11442)
  t841 = extract<39:32>(v11442)
  t842 = extract<31:24>(v11442)
  t843 = extract<23:16>(v11442)
  t844 = extract<15:8>(v11442)
  t845 = extract<63:56>(v11455)
  t846 = extract<55:48>(v11455)
  t847 = extract<47:40>(v11455)
  t848 = extract<39:32>(v11455)
  t849 = extract<31:24>(v11455)
  t850 = extract<23:16>(v11455)
  t851 = extract<15:8>(v11455)
  t852 = extract<63:56>(v11408)
  t853 = extract<55:48>(v11408)
  t854 = extract<47:40>(v11408)
  t855 = extract<39:32>(v11408)
  t856 = extract<31:24>(v11408)
  t857 = extract<23:16>(v11408)
  t858 = extract<15:8>(v11408)
  t859 = extract<63:56>(v11440)
  t860 = extract<55:48>(v11440)
  t861 = extract<47:40>(v11440)
  t862 = extract<39:32>(v11440)
  t863 = extract<31:24>(v11440)
  t864 = extract<23:16>(v11440)
  t865 = extract<15:8>(v11440)
  t866 = extract<63:56>(v11470)
  t867 = extract<55:48>(v11470)
  t868 = extract<47:40>(v11470)
  t869 = extract<39:32>(v11470)
  t870 = extract<31:24>(v11470)
  t871 = extract<23:16>(v11470)
  t872 = extract<15:8>(v11470)
  t873 = extract<63:56>(v11544)
  t874 = extract<55:48>(v11544)
  t875 = extract<47:40>(v11544)
  t876 = extract<39:32>(v11544)
  t877 = extract<31:24>(v11544)
  t878 = extract<23:16>(v11544)
  t879 = extract<15:8>(v11544)
  t880 = extract<63:56>(v11468)
  t881 = extract<55:48>(v11468)
  t882 = extract<47:40>(v11468)
  t883 = extract<39:32>(v11468)
  t884 = extract<31:24>(v11468)
  t885 = extract<23:16>(v11468)
  t886 = extract<15:8>(v11468)
  t887 = extract<63:56>(v11632)
  t888 = extract<55:48>(v11632)
  t889 = extract<47:40>(v11632)
  t890 = extract<39:32>(v11632)
  t891 = extract<31:24>(v11632)
  t892 = extract<23:16>(v11632)
  t893 = extract<15:8>(v11632)
  t894 = extract<63:56>(v11674)
  t895 = extract<55:48>(v11674)
  t896 = extract<47:40>(v11674)
  t897 = extract<39:32>(v11674)
  t898 = extract<31:24>(v11674)
  t899 = extract<23:16>(v11674)
  t900 = extract<15:8>(v11674)
  t901 = extract<63:56>(v11695)
  t902 = extract<55:48>(v11695)
  t903 = extract<47:40>(v11695)
  t904 = extract<39:32>(v11695)
  t905 = extract<31:24>(v11695)
  t906 = extract<23:16>(v11695)
  t907 = extract<15:8>(v11695)
  t908 = extract<63:56>(v11728)
  t909 = extract<55:48>(v11728)
  t910 = extract<47:40>(v11728)
  t911 = extract<39:32>(v11728)
  t912 = extract<31:24>(v11728)
  t913 = extract<23:16>(v11728)
  t914 = extract<15:8>(v11728)
  t915 = extract<63:56>(v11672)
  t916 = extract<55:48>(v11672)
  t917 = extract<47:40>(v11672)
  t918 = extract<39:32>(v11672)
  t919 = extract<31:24>(v11672)
  t920 = extract<23:16>(v11672)
  t921 = extract<15:8>(v11672)
  t922 = extract<63:56>(v11820)
  t923 = extract<55:48>(v11820)
  t924 = extract<47:40>(v11820)
  t925 = extract<39:32>(v11820)
  t926 = extract<31:24>(v11820)
  t927 = extract<23:16>(v11820)
  t928 = extract<15:8>(v11820)
  t929 = extract<63:56>(v11689)
  t930 = extract<55:48>(v11689)
  t931 = extract<47:40>(v11689)
  t932 = extract<39:32>(v11689)
  t933 = extract<31:24>(v11689)
  t934 = extract<23:16>(v11689)
  t935 = extract<15:8>(v11689)
  t936 = extract<63:56>(v11863)
  t937 = extract<55:48>(v11863)
  t938 = extract<47:40>(v11863)
  t939 = extract<39:32>(v11863)
  t940 = extract<31:24>(v11863)
  t941 = extract<23:16>(v11863)
  t942 = extract<15:8>(v11863)
  t943 = extract<63:56>(v11693)
  t944 = extract<55:48>(v11693)
  t945 = extract<47:40>(v11693)
  t946 = extract<39:32>(v11693)
  t947 = extract<31:24>(v11693)
  t948 = extract<23:16>(v11693)
  t949 = extract<15:8>(v11693)
  t950 = extract<63:56>(v11911)
  t951 = extract<55:48>(v11911)
  t952 = extract<47:40>(v11911)
  t953 = extract<39:32>(v11911)
  t954 = extract<31:24>(v11911)
  t955 = extract<23:16>(v11911)
  t956 = extract<15:8>(v11911)
  t957 = extract<63:56>(v11979)
  t958 = extract<55:48>(v11979)
  t959 = extract<47:40>(v11979)
  t960 = extract<39:32>(v11979)
  t961 = extract<31:24>(v11979)
  t962 = extract<23:16>(v11979)
  t963 = extract<15:8>(v11979)
  t964 = extract<63:56>(v11973)
  t965 = extract<55:48>(v11973)
  t966 = extract<47:40>(v11973)
  t967 = extract<39:32>(v11973)
  t968 = extract<31:24>(v11973)
  t969 = extract<23:16>(v11973)
  t970 = extract<15:8>(v11973)
  t971 = extract<63:56>(v11977)
  t972 = extract<55:48>(v11977)
  t973 = extract<47:40>(v11977)
  t974 = extract<39:32>(v11977)
  t975 = extract<31:24>(v11977)
  t976 = extract<23:16>(v11977)
  t977 = extract<15:8>(v11977)
  t978 = extract<63:56>(v11969)
  t979 = extract<55:48>(v11969)
  t980 = extract<47:40>(v11969)
  t981 = extract<39:32>(v11969)
  t982 = extract<31:24>(v11969)
  t983 = extract<23:16>(v11969)
  t984 = extract<15:8>(v11969)
  t985 = extract<63:56>(v11967)
  t986 = extract<55:48>(v11967)
  t987 = extract<47:40>(v11967)
  t988 = extract<39:32>(v11967)
  t989 = extract<31:24>(v11967)
  t990 = extract<23:16>(v11967)
  t991 = extract<15:8>(v11967)
  t992 = extract<63:56>(v11971)
  t993 = extract<55:48>(v11971)
  t994 = extract<47:40>(v11971)
  t995 = extract<39:32>(v11971)
  t996 = extract<31:24>(v11971)
  t997 = extract<23:16>(v11971)
  t998 = extract<15:8>(v11971)
  t999 = extract<63:56>(v11981)
  t1000 = extract<55:48>(v11981)
  t1001 = extract<47:40>(v11981)
  t1002 = extract<39:32>(v11981)
  t1003 = extract<31:24>(v11981)
  t1004 = extract<23:16>(v11981)
  t1005 = extract<15:8>(v11981)
  t1006 = concat(v12083, v12084, v12085, v12086, v12087, v12088, v12089, v12090, v12072, v12073, v12074, v12075, v12076, v12077, v12078, v12079)
  t1007 = concat(v11201, v11202, v11203, v11204, v11205, v11206, v11207, v11208, v12061, v12062, v12063, v12064, v12065, v12066, v12067, v12068)
  t1008 = concat(v12050, v12051, v12052, v12053, v12054, v12055, v12056, v12057, v11170, v11171, v11172, v11173, v11174, v11175, v11176, v11177)
  t1009 = concat(v12039, v12040, v12041, v12042, v12043, v12044, v12045, v12046, v11055, v11056, v11057, v11058, v11059, v11060, v11061, v11062)
  t1010 = concat(v11890, v11891, v11892, v11893, v11894, v11895, v11896, v11897, v12028, v12029, v12030, v12031, v12032, v12033, v12034, v12035)
  t1011 = concat(v12017, v12018, v12019, v12020, v12021, v12022, v12023, v12024, v11866, v11867, v11868, v11869, v11870, v11871, v11872, v11873)
  t1012 = concat(v10702, v10703, v10704, v10705, v10706, v10707, v10708, v10709, v12006, v12007, v12008, v12009, v12010, v12011, v12012, v12013)
  t1013 = concat(v11995, v11996, v11997, v11998, v11999, v12000, v12001, v12002, v11984, v11985, v11986, v11987, v11988, v11989, v11990, v11991)
  t1014 = concat(v11810, v11811, v11812, v11813, v11814, v11815, v11816, v11817, v10480, v10481, v10482, v10483, v10484, v10485, v10486, v10487)
  t1015 = concat(v10395, v10396, v10397, v10398, v10399, v10400, v10401, v10402, v11799, v11800, v11801, v11802, v11803, v11804, v11805, v11806)
  t1016 = extract<63:56>(v12951)
  t1017 = extract<55:48>(v12951)
  t1018 = extract<47:40>(v12951)
  t1019 = extract<39:32>(v12951)
  t1020 = extract<31:24>(v12951)
  t1021 = extract<23:16>(v12951)
  t1022 = extract<15:8>(v12951)
  t1023 = extract<63:56>(v12989)
  t1024 = extract<55:48>(v12989)
  t1025 = extract<47:40>(v12989)
  t1026 = extract<39:32>(v12989)
  t1027 = extract<31:24>(v12989)
  t1028 = extract<23:16>(v12989)
  t1029 = extract<15:8>(v12989)
  t1030 = extract<63:56>(v12995)
  t1031 = extract<55:48>(v12995)
  t1032 = extract<47:40>(v12995)
  t1033 = extract<39:32>(v12995)
  t1034 = extract<31:24>(v12995)
  t1035 = extract<23:16>(v12995)
  t1036 = extract<15:8>(v12995)
  t1037 = extract<63:56>(v13001)
  t1038 = extract<55:48>(v13001)
  t1039 = extract<47:40>(v13001)
  t1040 = extract<39:32>(v13001)
  t1041 = extract<31:24>(v13001)
  t1042 = extract<23:16>(v13001)
  t1043 = extract<15:8>(v13001)
  t1044 = extract<63:56>(v13009)
  t1045 = extract<55:48>(v13009)
  t1046 = extract<47:40>(v13009)
  t1047 = extract<39:32>(v13009)
  t1048 = extract<31:24>(v13009)
  t1049 = extract<23:16>(v13009)
  t1050 = extract<15:8>(v13009)
  t1051 = extract<63:56>(v13039)
  t1052 = extract<55:48>(v13039)
  t1053 = extract<47:40>(v13039)
  t1054 = extract<39:32>(v13039)
  t1055 = extract<31:24>(v13039)
  t1056 = extract<23:16>(v13039)
  t1057 = extract<15:8>(v13039)
  t1058 = extract<63:56>(v13019)
  t1059 = extract<55:48>(v13019)
  t1060 = extract<47:40>(v13019)
  t1061 = extract<39:32>(v13019)
  t1062 = extract<31:24>(v13019)
  t1063 = extract<23:16>(v13019)
  t1064 = extract<15:8>(v13019)
  t1065 = extract<63:56>(v13023)
  t1066 = extract<55:48>(v13023)
  t1067 = extract<47:40>(v13023)
  t1068 = extract<39:32>(v13023)
  t1069 = extract<31:24>(v13023)
  t1070 = extract<23:16>(v13023)
  t1071 = extract<15:8>(v13023)
  t1072 = extract<63:56>(v13025)
  t1073 = extract<55:48>(v13025)
  t1074 = extract<47:40>(v13025)
  t1075 = extract<39:32>(v13025)
  t1076 = extract<31:24>(v13025)
  t1077 = extract<23:16>(v13025)
  t1078 = extract<15:8>(v13025)
  t1079 = extract<63:56>(v13031)
  t1080 = extract<55:48>(v13031)
  t1081 = extract<47:40>(v13031)
  t1082 = extract<39:32>(v13031)
  t1083 = extract<31:24>(v13031)
  t1084 = extract<23:16>(v13031)
  t1085 = extract<15:8>(v13031)
  t1086 = extract<63:56>(v13400)
  t1087 = extract<55:48>(v13400)
  t1088 = extract<47:40>(v13400)
  t1089 = extract<39:32>(v13400)
  t1090 = extract<31:24>(v13400)
  t1091 = extract<23:16>(v13400)
  t1092 = extract<15:8>(v13400)
  t1093 = extract<63:56>(v13041)
  t1094 = extract<55:48>(v13041)
  t1095 = extract<47:40>(v13041)
  t1096 = extract<39:32>(v13041)
  t1097 = extract<31:24>(v13041)
  t1098 = extract<23:16>(v13041)
  t1099 = extract<15:8>(v13041)
  t1100 = extract<63:56>(v14446)
  t1101 = extract<55:48>(v14446)
  t1102 = extract<47:40>(v14446)
  t1103 = extract<39:32>(v14446)
  t1104 = extract<31:24>(v14446)
  t1105 = extract<23:16>(v14446)
  t1106 = extract<15:8>(v14446)
  t1107 = extract<63:56>(v14480)
  t1108 = extract<55:48>(v14480)
  t1109 = extract<47:40>(v14480)
  t1110 = extract<39:32>(v14480)
  t1111 = extract<31:24>(v14480)
  t1112 = extract<23:16>(v14480)
  t1113 = extract<15:8>(v14480)
  t1114 = extract<63:56>(v14501)
  t1115 = extract<55:48>(v14501)
  t1116 = extract<47:40>(v14501)
  t1117 = extract<39:32>(v14501)
  t1118 = extract<31:24>(v14501)
  t1119 = extract<23:16>(v14501)
  t1120 = extract<15:8>(v14501)
  t1121 = extract<63:56>(v15522)
  t1122 = extract<55:48>(v15522)
  t1123 = extract<47:40>(v15522)
  t1124 = extract<39:32>(v15522)
  t1125 = extract<31:24>(v15522)
  t1126 = extract<23:16>(v15522)
  t1127 = extract<15:8>(v15522)
  t1128 = extract<63:56>(v15535)
  t1129 = extract<55:48>(v15535)
  t1130 = extract<47:40>(v15535)
  t1131 = extract<39:32>(v15535)
  t1132 = extract<31:24>(v15535)
  t1133 = extract<23:16>(v15535)
  t1134 = extract<15:8>(v15535)
  t1135 = extract<63:56>(v15548)
  t1136 = extract<55:48>(v15548)
  t1137 = extract<47:40>(v15548)
  t1138 = extract<39:32>(v15548)
  t1139 = extract<31:24>(v15548)
  t1140 = extract<23:16>(v15548)
  t1141 = extract<15:8>(v15548)
  t1142 = (extract<31:0>(v15614) & 0x1)
  t1143 = extract<63:56>(v15675)
  t1144 = extract<55:48>(v15675)
  t1145 = extract<47:40>(v15675)
  t1146 = extract<39:32>(v15675)
  t1147 = extract<31:24>(v15675)
  t1148 = extract<23:16>(v15675)
  t1149 = extract<15:8>(v15675)
  t1150 = extract<63:56>(v15624)
  t1151 = extract<55:48>(v15624)
  t1152 = extract<47:40>(v15624)
  t1153 = extract<39:32>(v15624)
  t1154 = extract<31:24>(v15616)
  t1155 = extract<23:16>(v15616)
  t1156 = extract<15:8>(v15616)
  t1157 = extract<63:56>(v15836)
  t1158 = extract<55:48>(v15836)
  t1159 = extract<47:40>(v15836)
  t1160 = extract<39:32>(v15836)
  t1161 = extract<31:24>(v15836)
  t1162 = extract<23:16>(v15836)
  t1163 = extract<15:8>(v15836)
  t1164 = extract<63:56>(v15881)
  t1165 = extract<55:48>(v15881)
  t1166 = extract<47:40>(v15881)
  t1167 = extract<39:32>(v15881)
  t1168 = extract<63:56>(v15903)
  t1169 = extract<55:48>(v15903)
  t1170 = extract<47:40>(v15903)
  t1171 = extract<39:32>(v15903)
  t1172 = extract<31:24>(v15903)
  t1173 = extract<23:16>(v15903)
  t1174 = extract<15:8>(v15903)
  t1175 = extract<31:0>(v15924)
  t1176 = (v15949 & 0x3fffffff)
  t1177 = (v15934 & 0x3fffffff)
  t1178 = extract<31:0>(v15990)
  t1179 = (v15997 & 0x3fffffff)
  t1180 = -(v15962)
  t1181 = (v16008 & 0x3fffffff)
  t1182 = -(extract<31:0>(v16051))
  t1183 = (0x3fffffff & v16079)
  t1184 = (v16088 - v16063)
  t1185 = extract<63:56>(v16205)
  t1186 = extract<55:48>(v16205)
  t1187 = extract<47:40>(v16205)
  t1188 = extract<39:32>(v16205)
  t1189 = extract<31:24>(v16205)
  t1190 = extract<23:16>(v16205)
  t1191 = extract<15:8>(v16205)
  t1192 = extract<63:56>(v16220)
  t1193 = extract<55:48>(v16220)
  t1194 = extract<47:40>(v16220)
  t1195 = extract<39:32>(v16220)
  t1196 = extract<31:24>(v16220)
  t1197 = extract<23:16>(v16220)
  t1198 = extract<15:8>(v16220)
  t1199 = extract<63:56>(v16233)
  t1200 = extract<55:48>(v16233)
  t1201 = extract<47:40>(v16233)
  t1202 = extract<39:32>(v16233)
  t1203 = extract<31:24>(v16233)
  t1204 = extract<23:16>(v16233)
  t1205 = extract<15:8>(v16233)
  t1206 = (v16011 + extract<31:0>(v16051))
  t1207 = -(v16248)
  t1208 = (v16257 & 0x3fffffff)
  t1209 = (extract<7:0>(v16112) - ((((((~(v16045) & ~(v16049)) == 1) ? 0x1 : 0x0) & ((v16271 == 1) ? 0x1 : 0x0)) | (((~(v16197) & ~(v16201)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v16112)))
  t1210 = zext<?>(v16330)
  t1211 = extract<63:56>(v16364)
  t1212 = extract<55:48>(v16364)
  t1213 = extract<47:40>(v16364)
  t1214 = extract<39:32>(v16364)
  t1215 = extract<31:24>(v16364)
  t1216 = extract<23:16>(v16364)
  t1217 = extract<15:8>(v16364)
  t1218 = extract<63:56>(v16397)
  t1219 = extract<55:48>(v16397)
  t1220 = extract<47:40>(v16397)
  t1221 = extract<39:32>(v16397)
  t1222 = extract<31:24>(v16397)
  t1223 = extract<23:16>(v16397)
  t1224 = extract<15:8>(v16397)
  t1225 = extract<63:56>(v16474)
  t1226 = extract<55:48>(v16474)
  t1227 = extract<47:40>(v16474)
  t1228 = extract<39:32>(v16474)
  t1229 = extract<31:24>(v16474)
  t1230 = extract<23:16>(v16474)
  t1231 = extract<15:8>(v16474)
  t1232 = extract<63:56>(v16509)
  t1233 = extract<55:48>(v16509)
  t1234 = extract<47:40>(v16509)
  t1235 = extract<39:32>(v16509)
  t1236 = extract<31:24>(v16509)
  t1237 = extract<23:16>(v16509)
  t1238 = extract<15:8>(v16509)
  t1239 = extract<63:56>(v16544)
  t1240 = extract<55:48>(v16544)
  t1241 = extract<47:40>(v16544)
  t1242 = extract<39:32>(v16544)
  t1243 = extract<31:24>(v16544)
  t1244 = extract<23:16>(v16544)
  t1245 = extract<15:8>(v16544)
  t1246 = extract<63:56>(v16644)
  t1247 = extract<55:48>(v16644)
  t1248 = extract<47:40>(v16644)
  t1249 = extract<39:32>(v16644)
  t1250 = extract<31:24>(v16644)
  t1251 = extract<23:16>(v16644)
  t1252 = extract<15:8>(v16644)
  t1253 = extract<63:56>(v16769)
  t1254 = extract<55:48>(v16769)
  t1255 = extract<47:40>(v16769)
  t1256 = extract<39:32>(v16769)
  t1257 = extract<31:24>(v16769)
  t1258 = extract<23:16>(v16769)
  t1259 = extract<15:8>(v16769)
  t1260 = extract<63:56>(v16777)
  t1261 = extract<55:48>(v16777)
  t1262 = extract<47:40>(v16777)
  t1263 = extract<39:32>(v16777)
  t1264 = extract<31:24>(v16777)
  t1265 = extract<23:16>(v16777)
  t1266 = extract<15:8>(v16777)
  t1267 = extract<63:56>(v16809)
  t1268 = extract<55:48>(v16809)
  t1269 = extract<47:40>(v16809)
  t1270 = extract<39:32>(v16809)
  t1271 = extract<31:24>(v16809)
  t1272 = extract<23:16>(v16809)
  t1273 = extract<15:8>(v16809)
  t1274 = extract<63:56>(v16807)
  t1275 = extract<55:48>(v16807)
  t1276 = extract<47:40>(v16807)
  t1277 = extract<39:32>(v16807)
  t1278 = extract<31:24>(v16807)
  t1279 = extract<23:16>(v16807)
  t1280 = extract<15:8>(v16807)
  t1281 = extract<7:0>(v16955)
  t1282 = (0x2 * extract<7:0>(v16955))
  t1283 = (0x3 * extract<7:0>(v16955))
  t1284 = (0x4 * extract<7:0>(v16955))
  t1285 = (0x5 * extract<7:0>(v16955))
  t1286 = (0x6 * extract<7:0>(v16955))
  t1287 = (0x7 * extract<7:0>(v16955))
  t1288 = (0x8 * extract<7:0>(v16955))
  t1289 = (0x9 * extract<7:0>(v16955))
  t1290 = (0xa * extract<7:0>(v16955))
  t1291 = (0xb * extract<7:0>(v16955))
  t1292 = (0xc * extract<7:0>(v16955))
  t1293 = (0xd * extract<7:0>(v16955))
  t1294 = (0xe * extract<7:0>(v16955))
  t1295 = (0xf * extract<7:0>(v16955))
  t1296 = (0x10 * extract<7:0>(v16955))
  t1297 = (0x11 * extract<7:0>(v16955))
  t1298 = (0x12 * extract<7:0>(v16955))
  t1299 = (0x13 * extract<7:0>(v16955))
  t1300 = (0x14 * extract<7:0>(v16955))
  t1301 = (0x15 * extract<7:0>(v16955))
  t1302 = (0x16 * extract<7:0>(v16955))
  t1303 = (0x17 * extract<7:0>(v16955))
  t1304 = (0x18 * extract<7:0>(v16955))
  t1305 = (0x19 * extract<7:0>(v16955))
  t1306 = (0x1a * extract<7:0>(v16955))
  t1307 = (0x1b * extract<7:0>(v16955))
  t1308 = (0x1c * extract<7:0>(v16955))
  t1309 = (0x1d * extract<7:0>(v16955))
  t1310 = (0x1e * extract<7:0>(v16955))
  t1311 = (0x1f * extract<7:0>(v16955))
  t1312 = (0x20 * extract<7:0>(v16955))
  t1313 = (0x21 * extract<7:0>(v16955))
  t1314 = (0x22 * extract<7:0>(v16955))
  t1315 = (0x23 * extract<7:0>(v16955))
  t1316 = (0x24 * extract<7:0>(v16955))
  t1317 = (0x25 * extract<7:0>(v16955))
  t1318 = (0x26 * extract<7:0>(v16955))
  t1319 = (0x27 * extract<7:0>(v16955))
  t1320 = (0x28 * extract<7:0>(v16955))
  t1321 = (0x29 * extract<7:0>(v16955))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142365f42: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140808f64: mov rbp, rsp
    rbp = v2783;

    // 0x140808f6e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140808f79: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140808f82: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140808f8b: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v2744;

    // 0x140808fce: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140808fe0: mov rcx, rdi
    rcx = v2908;

    // 0x140808ffc: imul rdx, r10
    rdx = v2928;

    // 0x14080900d: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x140809016: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x140809025: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140809034: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140809043: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14080904f: mov r14, qword ptr [r12 + 0xf8]
    r14 = v2053;

    // 0x14080905e: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14080906a: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x140809079: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x140809088: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x140809097: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1408090a6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1408090d0: mov rcx, rdi
    rcx = v2908;

    // 0x1408090e3: imul rdx, r10
    rdx = v3170;

    // 0x140809108: mov rcx, rdi
    rcx = v2908;

    // 0x14080911b: imul rdx, r10
    rdx = v3232;

    // 0x140809140: mov rcx, rdi
    rcx = v2908;

    // 0x140809153: imul rdx, r10
    rdx = v3294;

    // 0x140809178: mov rcx, rdi
    rcx = v2908;

    // 0x14080918b: imul rdx, r10
    rdx = v3356;

    // 0x1408091b0: mov rcx, rdi
    rcx = v2908;

    // 0x1408091c3: imul rdx, r10
    rdx = v3418;

    // 0x1408091e8: mov rcx, rdi
    rcx = v2908;

    // 0x1408091fb: imul rdx, r10
    rdx = v3480;

    // 0x140809220: mov rcx, rdi
    rcx = v2908;

    // 0x140809237: imul rdx, r10
    rdx = v3553;

    // 0x14080924b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3084;

    // 0x140809283: mov r9, r8
    r9 = v2904;

    // 0x1408092a1: imul rdi, r10
    rdi = v3666;

    // 0x1408092d1: mov rdx, r14
    rdx = v3719;

    // 0x1408092d4: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3006;

    // 0x1408092de: mov rcx, rdx
    rcx = v3725;

    // 0x1408092e1: mov rdi, rdx
    rdi = v3725;

    // 0x1408092f8: imul rdx, r10
    rdx = v3758;

    // 0x14080933b: mov rax, rdi
    rax = v3735;

    // 0x14080934e: imul rcx, r10
    rcx = v3850;

    // 0x14080938a: mov r8, rbx
    r8 = v3927;

    // 0x14080938d: xor r8, rsi
    r8 = v3929;

    // 0x140809394: mov rcx, r8
    rcx = v3940;

    // 0x14080939b: mov rdx, r8
    rdx = v3940;

    // 0x1408093b9: mov r8, rdx
    r8 = v3986;

    // 0x1408093c6: mov rax, rbx
    rax = v3927;

    // 0x1408093c9: xor rax, rdx
    rax = v3992;

    // 0x1408093d0: mov rcx, rax
    rcx = v4003;

    // 0x1408093d7: mov rsi, rax
    rsi = v4003;

    // 0x1408093eb: mov rdx, r8
    rdx = v3990;

    // 0x1408093fb: mov r11, rax
    r11 = v4054;

    // 0x14080940f: mov rsi, rbx
    rsi = v3927;

    // 0x140809416: xor rsi, rax
    rsi = v4074;

    // 0x14080941d: mov rcx, rsi
    rcx = v4096;

    // 0x140809424: mov r8, rsi
    r8 = v4096;

    // 0x140809438: mov r9, rdx
    r9 = v4050;

    // 0x14080944c: mov rcx, rax
    rcx = v4158;

    // 0x140809456: mov rdx, r14
    rdx = v3719;

    // 0x140809459: mov rax, r14
    rax = v3719;

    // 0x14080945c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2818;

    // 0x140809460: sub rax, r14
    rax = t1;

    // 0x140809467: imul rax, r10
    rax = v4184;

    // 0x14080946b: mov rsi, rdx
    rsi = v4178;

    // 0x14080946e: sub rsi, qword ptr [rbp - 0x70]
    rsi = t2;

    // 0x140809472: imul rsi, r10
    rsi = v4209;

    // 0x14080949e: or rcx, r11
    rcx = v4061;

    // 0x1408094af: xor rbx, r8
    rbx = v4281;

    // 0x1408094b6: mov rcx, rbx
    rcx = v4290;

    // 0x1408094bd: mov r11, rbx
    r11 = v4290;

    // 0x1408094ef: imul r15, rcx
    r15 = v3971;

    // 0x1408094f3: mov r11, rcx
    r11 = v4361;

    // 0x14080950d: mov r9, qword ptr [rbp - 0x10]
    r9 = v2902;

    // 0x140809511: imul rsi, r9
    rsi = v4394;

    // 0x140809529: mov r8, qword ptr [rbp - 8]
    r8 = v3810;

    // 0x140809542: add rdx, rcx
    rdx = v4464;

    // 0x140809559: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3891;

    // 0x140809574: imul rcx, r11
    rcx = v4516;

    // 0x140809578: mov rdx, rcx
    rdx = v4535;

    // 0x14080957b: mov rax, qword ptr [rbp - 0xe8]
    rax = v2872;

    // 0x140809582: or rax, r10
    rax = v4425;

    // 0x140809596: mov rsi, rdx
    rsi = v4539;

    // 0x1408095d8: imul rdx, r11
    rdx = v4615;

    // 0x1408095ec: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2904;

    // 0x14080961e: xor rdx, qword ptr [rbp - 0x78]
    rdx = t3;

    // 0x140809626: imul rdi, r9
    rdi = v4683;

    // 0x14080965c: sub rcx, rax
    rcx = v4810;

    // 0x14080966f: add rdi, rax
    rdi = v4836;

    // 0x140809676: add rdi, rdx
    rdi = v4844;

    // 0x1408096b6: mov r15, qword ptr [rbp - 0x60]
    r15 = v3032;

    // 0x1408096ba: mov rdx, r15
    rdx = v4924;

    // 0x1408096c0: mov rax, r15
    rax = v4924;

    // 0x1408096d1: mov rdi, rcx
    rdi = v4951;

    // 0x1408096df: mov r9, rsi
    r9 = v4964;

    // 0x1408096ed: add r9, r13
    r9 = v4977;

    // 0x1408096f0: mov r8, r9
    r8 = v4981;

    // 0x1408096f3: add r9, rdi
    r9 = v4957;

    // 0x140809706: mov r12, qword ptr [rbp - 0x28]
    r12 = v2936;

    // 0x14080970a: lea r14, [r9 + r12]
    r14 = v5015;

    // 0x140809711: add r9, r9
    r9 = v5019;

    // 0x140809714: mov r11, r14
    r11 = v5017;

    // 0x140809717: sub r14, r9
    r14 = v5017;

    // 0x140809743: imul rbx, qword ptr [rbp - 0x10]
    rbx = v4914;

    // 0x140809756: mov rcx, r12
    rcx = v5015;

    // 0x14080975f: mov rdx, r12
    rdx = v5015;

    // 0x140809762: mov r15, r12
    r15 = v5015;

    // 0x140809769: mov rax, rdi
    rax = v5008;

    // 0x140809779: mov r13, qword ptr [rbp - 0x70]
    r13 = v2831;

    // 0x14080977d: mov r12, qword ptr [rbp - 0x50]
    r12 = v4217;

    // 0x14080979d: mov rsi, r15
    rsi = v5144;

    // 0x1408097ff: add rax, rcx
    rax = v5364;

    // 0x140809813: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3110;

    // 0x14080981a: mov rsi, r12
    rsi = v5397;

    // 0x14080981d: xor rsi, rdx
    rsi = t4;

    // 0x140809820: imul rsi, rdx
    rsi = t5;

    // 0x140809824: mov rcx, rsi
    rcx = v5408;

    // 0x140809827: shr rcx, 0x3c
    rcx = t6;

    // 0x14080982b: mov r9, rsi
    r9 = v5408;

    // 0x14080982e: shr r9, 0x20
    r9 = t7;

    // 0x140809832: shr r9, cl
    r9 = t8;

    // 0x14080983f: mov r8, r12
    r8 = v5397;

    // 0x140809842: xor r8, rdi
    r8 = t9;

    // 0x140809845: imul r8, rdi
    r8 = t10;

    // 0x140809849: mov rcx, r8
    rcx = v5448;

    // 0x14080984c: shr rcx, 0x3c
    rcx = t11;

    // 0x140809850: mov rax, r8
    rax = v5448;

    // 0x140809853: shr rax, 0x20
    rax = t12;

    // 0x140809857: shr rax, cl
    rax = t13;

    // 0x14080985a: xor r9, rsi
    r9 = t14;

    // 0x14080985d: imul r9, rdx
    r9 = t15;

    // 0x140809861: xor rax, r8
    rax = t16;

    // 0x140809864: imul rax, rdi
    rax = t17;

    // 0x140809872: mov rdi, r12
    rdi = v5397;

    // 0x140809875: xor rdi, rsi
    rdi = t18;

    // 0x140809878: imul rdi, rsi
    rdi = t19;

    // 0x14080987c: mov rcx, rdi
    rcx = v5510;

    // 0x14080987f: shr rcx, 0x3c
    rcx = t20;

    // 0x140809883: mov rdx, rdi
    rdx = v5510;

    // 0x140809886: shr rdx, 0x20
    rdx = t21;

    // 0x14080988a: shr rdx, cl
    rdx = t22;

    // 0x14080988d: xor rdx, rdi
    rdx = t23;

    // 0x140809890: imul rdx, rsi
    rdx = t24;

    // 0x140809894: xor rdx, rax
    rdx = t25;

    // 0x1408098a1: mov rdi, r12
    rdi = v5397;

    // 0x1408098a4: xor rdi, rsi
    rdi = t26;

    // 0x1408098a7: imul rdi, rsi
    rdi = t27;

    // 0x1408098ab: mov rcx, rdi
    rcx = v5568;

    // 0x1408098ae: shr rcx, 0x3c
    rcx = t28;

    // 0x1408098b2: mov r8, rdi
    r8 = v5568;

    // 0x1408098b5: shr r8, 0x20
    r8 = t29;

    // 0x1408098b9: shr r8, cl
    r8 = t30;

    // 0x1408098c6: xor rcx, rdx
    rcx = t31;

    // 0x1408098c9: xor r8, rdi
    r8 = t32;

    // 0x1408098cc: imul r8, rsi
    r8 = t33;

    // 0x1408098d0: xor r8, rax
    r8 = t34;

    // 0x1408098dd: xor rdi, r8
    rdi = t35;

    // 0x1408098e0: xor r9, rax
    r9 = t36;

    // 0x1408098f4: add rdx, r9
    rdx = t37;

    // 0x1408098f9: or rdi, rcx
    rdi = t38;

    // 0x1408098fc: sete sil
    rsi = t39;

    // 0x14080990a: mov r8, r12
    r8 = v5397;

    // 0x14080990d: xor r8, rdi
    r8 = t40;

    // 0x140809910: imul r8, rdi
    r8 = t41;

    // 0x140809914: mov rcx, r8
    rcx = v5688;

    // 0x140809917: shr rcx, 0x3c
    rcx = t42;

    // 0x14080991b: mov r9, r8
    r9 = v5688;

    // 0x14080991e: shr r9, 0x20
    r9 = t43;

    // 0x140809922: shr r9, cl
    r9 = t44;

    // 0x140809925: xor r9, r8
    r9 = t45;

    // 0x140809928: imul r9, rdi
    r9 = t46;

    // 0x14080992c: xor r9, rax
    r9 = t47;

    // 0x140809941: sete al
    rax = t48;

    // 0x140809944: and eax, esi
    rax = t49;

    // 0x140809946: mov r11, rax
    r11 = v5750;

    // 0x140809957: mov r14, qword ptr [rbp - 0x60]
    r14 = v3032;

    // 0x14080995b: mov r8, r14
    r8 = v5772;

    // 0x14080995e: xor r8, rsi
    r8 = v5770;

    // 0x140809965: mov rcx, r8
    rcx = v5783;

    // 0x14080996c: mov rdi, r8
    rdi = v5783;

    // 0x140809980: mov r10, r14
    r10 = v5772;

    // 0x140809983: xor r10, r9
    r10 = v5812;

    // 0x14080998a: mov rcx, r10
    rcx = v5823;

    // 0x140809991: mov rax, r10
    rax = v5823;

    // 0x1408099c3: mov r8, r14
    r8 = v5772;

    // 0x1408099c6: xor r8, rdi
    r8 = v5890;

    // 0x1408099cd: mov rcx, r8
    rcx = v5901;

    // 0x1408099d4: mov r9, r8
    r9 = v5901;

    // 0x1408099f5: mov r10, rcx
    r10 = v5950;

    // 0x140809a02: mov r8, r14
    r8 = v5772;

    // 0x140809a05: xor r8, rdi
    r8 = v5959;

    // 0x140809a0c: mov rcx, r8
    rcx = v5970;

    // 0x140809a13: mov r9, r8
    r9 = v5970;

    // 0x140809a31: imul rdx, r11
    rdx = t50;

    // 0x140809a59: mov r8, qword ptr [rbp - 0x10]
    r8 = v2902;

    // 0x140809a60: mov r9, rax
    r9 = v6081;

    // 0x140809a71: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3927;

    // 0x140809a75: xor rdi, rax
    rdi = v6101;

    // 0x140809a7c: mov rcx, rdi
    rcx = v6112;

    // 0x140809a83: mov rsi, rdi
    rsi = v6112;

    // 0x140809a8d: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4372;

    // 0x140809aad: sub rax, rdx
    rax = t51;

    // 0x140809ab0: imul rax, r9
    rax = v6181;

    // 0x140809ab4: add rax, rdx
    rax = t52;

    // 0x140809ab7: sub rsi, rax
    rsi = t53;

    // 0x140809ac4: add r15, rsi
    r15 = t54;

    // 0x140809ac7: imul r15, rcx
    r15 = v6211;

    // 0x140809ad5: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3045;

    // 0x140809adc: mov r8, r10
    r8 = v6225;

    // 0x140809adf: xor r8, rdi
    r8 = t55;

    // 0x140809ae2: imul r8, rdi
    r8 = t56;

    // 0x140809ae6: mov rcx, r8
    rcx = v6236;

    // 0x140809ae9: shr rcx, 0x3c
    rcx = t57;

    // 0x140809aed: mov rsi, r8
    rsi = v6236;

    // 0x140809af0: shr rsi, 0x20
    rsi = t58;

    // 0x140809af4: shr rsi, cl
    rsi = t59;

    // 0x140809af7: add r15, rax
    r15 = t60;

    // 0x140809afa: mov r9, r10
    r9 = v6225;

    // 0x140809b07: xor r9, rdx
    r9 = t61;

    // 0x140809b0a: imul r9, rdx
    r9 = t62;

    // 0x140809b0e: mov rcx, r9
    rcx = v6284;

    // 0x140809b11: shr rcx, 0x3c
    rcx = t63;

    // 0x140809b15: mov rax, r9
    rax = v6284;

    // 0x140809b18: shr rax, 0x20
    rax = t64;

    // 0x140809b1c: shr rax, cl
    rax = t65;

    // 0x140809b1f: xor rsi, r8
    rsi = t66;

    // 0x140809b22: imul rsi, rdi
    rsi = t67;

    // 0x140809b26: xor rax, r9
    rax = t68;

    // 0x140809b29: imul rax, rdx
    rax = t69;

    // 0x140809b2d: xor rsi, rax
    rsi = t70;

    // 0x140809b3a: xor rdi, rsi
    rdi = t71;

    // 0x140809b47: mov r8, r10
    r8 = v6225;

    // 0x140809b4a: xor r8, rsi
    r8 = t72;

    // 0x140809b4d: imul r8, rsi
    r8 = t73;

    // 0x140809b51: mov rcx, r8
    rcx = v6362;

    // 0x140809b54: shr rcx, 0x3c
    rcx = t74;

    // 0x140809b58: mov r9, r8
    r9 = v6362;

    // 0x140809b5b: shr r9, 0x20
    r9 = t75;

    // 0x140809b5f: shr r9, cl
    r9 = t76;

    // 0x140809b62: xor r9, r8
    r9 = t77;

    // 0x140809b65: imul r9, rsi
    r9 = t78;

    // 0x140809b69: xor r9, rax
    r9 = t79;

    // 0x140809b76: xor rcx, r9
    rcx = t80;

    // 0x140809b79: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2844;

    // 0x140809b83: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4425;

    // 0x140809b97: sub r12, r15
    r12 = t81;

    // 0x140809b9e: or rcx, rdi
    rcx = t82;

    // 0x140809ba1: sete bl
    rbx = t83;

    // 0x140809bae: mov r8, r10
    r8 = v6225;

    // 0x140809bb1: xor r8, rdi
    r8 = t84;

    // 0x140809bb4: imul r8, rdi
    r8 = t85;

    // 0x140809bb8: mov rcx, r8
    rcx = v6476;

    // 0x140809bbb: shr rcx, 0x3c
    rcx = t86;

    // 0x140809bbf: mov r9, r8
    r9 = v6476;

    // 0x140809bc2: shr r9, 0x20
    r9 = t87;

    // 0x140809bc6: shr r9, cl
    r9 = t88;

    // 0x140809bc9: xor r9, r8
    r9 = t89;

    // 0x140809bcc: imul r9, rdi
    r9 = t90;

    // 0x140809bd3: xor r9, rax
    r9 = t91;

    // 0x140809be5: sete dl
    rdx = t92;

    // 0x140809bf6: mov r9, r10
    r9 = v6225;

    // 0x140809bf9: xor r9, r8
    r9 = t93;

    // 0x140809bfc: imul r9, r8
    r9 = t94;

    // 0x140809c00: mov rcx, r9
    rcx = v6562;

    // 0x140809c03: shr rcx, 0x3c
    rcx = t95;

    // 0x140809c07: mov r10, r9
    r10 = v6562;

    // 0x140809c0a: shr r10, 0x20
    r10 = t96;

    // 0x140809c0e: shr r10, cl
    r10 = t97;

    // 0x140809c17: xor r10, r9
    r10 = t98;

    // 0x140809c1a: imul r10, r8
    r10 = t99;

    // 0x140809c1e: xor r10, rax
    r10 = t100;

    // 0x140809c21: sub r10, r15
    r10 = t101;

    // 0x140809c24: sub r10, r12
    r10 = v6627;

    // 0x140809c31: add rdi, r10
    rdi = t102;

    // 0x140809c3e: mov r8, r14
    r8 = v5772;

    // 0x140809c41: xor r8, rax
    r8 = v6653;

    // 0x140809c48: mov rcx, r8
    rcx = v6664;

    // 0x140809c4f: mov r9, r8
    r9 = v6664;

    // 0x140809c63: mov r11, r14
    r11 = v5772;

    // 0x140809c66: xor r11, r10
    r11 = v6693;

    // 0x140809c6d: mov rcx, r11
    rcx = v6704;

    // 0x140809c74: mov rbx, r11
    rbx = v6704;

    // 0x140809ca6: mov r10, r14
    r10 = v5772;

    // 0x140809ca9: xor r10, r8
    r10 = v6771;

    // 0x140809cb0: mov rcx, r10
    rcx = v6782;

    // 0x140809cb7: mov rbx, r10
    rbx = v6782;

    // 0x140809ce2: mov r10, r14
    r10 = v5772;

    // 0x140809ce5: xor r10, r8
    r10 = v6838;

    // 0x140809cec: mov rcx, r10
    rcx = v6849;

    // 0x140809cf3: mov rbx, r10
    rbx = v6849;

    // 0x140809d1b: mov rdx, qword ptr [rbp - 8]
    rdx = v4780;

    // 0x140809d28: add r10, r15
    r10 = v6265;

    // 0x140809d35: sub r8, r10
    r8 = t103;

    // 0x140809d52: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3870;

    // 0x140809d68: xor r14, rax
    r14 = v6986;

    // 0x140809d6f: mov rcx, r14
    rcx = v6995;

    // 0x140809d76: mov rbx, r14
    rbx = v6995;

    // 0x140809d8c: sub rbx, r15
    rbx = t104;

    // 0x140809d8f: sub rbx, r12
    rbx = v7049;

    // 0x140809d92: sub rbx, rdi
    rbx = v7057;

    // 0x140809d95: sub rbx, r8
    rbx = v7065;

    // 0x140809da2: add rax, rbx
    rax = t105;

    // 0x140809da5: add r10, qword ptr [rbp - 0xf0]
    r10 = t106;

    // 0x140809dac: add r10, r8
    r10 = v7091;

    // 0x140809db9: add rcx, r10
    rcx = t107;

    // 0x140809dc0: mov r8, rsi
    r8 = v7024;

    // 0x140809dc7: add rcx, rax
    rcx = v7109;

    // 0x140809dd1: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2844;

    // 0x140809de1: mov rdx, r13
    rdx = v6982;

    // 0x140809de7: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2818;

    // 0x140809deb: mov rcx, rdi
    rcx = v7181;

    // 0x140809dee: sub rcx, rdx
    rcx = t108;

    // 0x140809df1: mov rax, rcx
    rax = v7185;

    // 0x140809df4: imul rax, qword ptr [rbp - 0x50]
    rax = t109;

    // 0x140809df9: add rdx, rax
    rdx = t110;

    // 0x140809e06: imul rsi, rdi
    rsi = t111;

    // 0x140809e0a: sub rsi, rdx
    rsi = t112;

    // 0x140809e0d: imul rsi, qword ptr [rbp - 0x18]
    rsi = v7213;

    // 0x140809e12: add rax, rsi
    rax = t113;

    // 0x140809e15: sub rcx, rax
    rcx = t114;

    // 0x140809e25: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2904;

    // 0x140809e2c: sub rdi, rdx
    rdi = t115;

    // 0x140809e2f: add rdi, rax
    rdi = t116;

    // 0x140809e32: mov rax, qword ptr [rbp - 0x68]
    rax = v2980;

    // 0x140809e36: sub rax, rdx
    rax = t117;

    // 0x140809e39: add rdx, rsi
    rdx = t118;

    // 0x140809e3c: sub rax, rsi
    rax = t119;

    // 0x140809e3f: sub rdi, rsi
    rdi = t120;

    // 0x140809e42: imul rax, qword ptr [rbp - 0x20]
    rax = v7286;

    // 0x140809e47: add rdx, rax
    rdx = t121;

    // 0x140809e4a: sub rcx, rax
    rcx = t122;

    // 0x140809e4d: sub rdi, rax
    rdi = t123;

    // 0x140809e50: mov r15, qword ptr [rbp - 0x38]
    r15 = v6591;

    // 0x140809e54: mov rax, r15
    rax = v7330;

    // 0x140809e57: or rax, qword ptr [rbp - 0x10]
    rax = v6424;

    // 0x140809e63: add rdx, rcx
    rdx = v7306;

    // 0x140809e66: sub rdi, rcx
    rdi = v7322;

    // 0x140809e73: add rax, rdi
    rax = t124;

    // 0x140809e76: or r8, qword ptr [rbp - 0x48]
    r8 = v6947;

    // 0x140809e82: add rax, rdx
    rax = v7356;

    // 0x140809e92: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3110;

    // 0x140809e99: mov r9d, ecx
    r9 = t125;

    // 0x140809e9c: and r9d, r11d
    r9 = t126;

    // 0x140809e9f: mov eax, ecx
    rax = t127;

    // 0x140809ea1: and eax, 0x327147
    rax = t128;

    // 0x140809ea6: add eax, eax
    rax = t129;

    // 0x140809ea8: lea r10d, [rcx - 0x4d8eb9]
    r10 = t130;

    // 0x140809eaf: and r10d, r11d
    r10 = t131;

    // 0x140809eb2: neg eax
    rax = t132;

    // 0x140809eb4: lea edi, [rcx + rax]
    rdi = t133;

    // 0x140809eb7: add edi, 0xffb27147
    rdi = t134;

    // 0x140809ebd: and edi, r11d
    rdi = t135;

    // 0x140809ec0: mov rdx, rcx
    rdx = v7425;

    // 0x140809ec3: shr rdx, 0x18
    rdx = t136;

    // 0x140809ec7: mov r14d, edx
    r14 = t137;

    // 0x140809eca: and r14d, r11d
    r14 = t138;

    // 0x140809ecd: mov r8, rcx
    r8 = v7425;

    // 0x140809ed0: mov rsi, rcx
    rsi = v7425;

    // 0x140809ed3: shr r8, 0x17
    r8 = t139;

    // 0x140809ed7: and r8d, 0x7c8c3
    r8 = t140;

    // 0x140809ee3: seta bl
    rbx = t141;

    // 0x140809ef3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4476;

    // 0x140809f05: adc edx, 0xff83e461
    rdx = t142;

    // 0x140809f0b: mov eax, edx
    rax = t142;

    // 0x140809f0d: sub eax, r8d
    rax = t143;

    // 0x140809f10: sub eax, ebx
    rax = t144;

    // 0x140809f12: mov r10d, eax
    r10 = t144;

    // 0x140809f15: shl rax, 0x18
    rax = t145;

    // 0x140809f19: or rdi, rax
    rdi = t146;

    // 0x140809f1c: and r10d, r11d
    r10 = t147;

    // 0x140809f1f: mov rax, rsi
    rax = v7520;

    // 0x140809f22: mov r9, rsi
    r9 = v7520;

    // 0x140809f25: shr r9, 0x30
    r9 = t148;

    // 0x140809f29: shr rax, 0x2f
    rax = t149;

    // 0x140809f2d: and eax, 0x79cb
    rax = t150;

    // 0x140809f32: and edx, r11d
    rdx = t151;

    // 0x140809f3b: seta r11b
    r11 = t152;

    // 0x140809f3f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4729;

    // 0x140809f43: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4581;

    // 0x140809f4a: mov r10, qword ptr [rbp - 0x88]
    r10 = v4623;

    // 0x140809f58: add r8d, ebx
    r8 = t153;

    // 0x140809f5b: sete r10b
    r10 = t154;

    // 0x140809f5f: and r10d, ebx
    r10 = t155;

    // 0x140809f62: or r10d, r11d
    r10 = t156;

    // 0x140809f65: add r10d, eax
    r10 = t157;

    // 0x140809f6b: adc r9w, 0
    r9 = t158;

    // 0x140809f70: sub r9d, r10d
    r9 = t159;

    // 0x140809f73: add r9d, 0x3ce5
    r9 = t160;

    // 0x140809f7a: shl r9, 0x30
    r9 = t161;

    // 0x140809f88: and rdi, r14
    rdi = t162;

    // 0x140809f8b: or rdi, r9
    rdi = t163;

    // 0x140809f8e: mov rdx, rdi
    rdx = v7793;

    // 0x140809f9b: mov rcx, r12
    rcx = v7153;

    // 0x140809fae: mov r12, qword ptr [rbp - 0x70]
    r12 = v2831;

    // 0x140809fb2: sub r12, rdx
    r12 = t164;

    // 0x140809fb5: mov rax, r12
    rax = v7825;

    // 0x140809fb8: mov r8, qword ptr [rbp - 0x18]
    r8 = v6081;

    // 0x140809fbc: imul rax, r8
    rax = v7833;

    // 0x140809fc0: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3084;

    // 0x140809fc7: and rdi, rsi
    rdi = t165;

    // 0x140809fca: sub rdi, rdx
    rdi = t166;

    // 0x140809fd4: sub rdi, rax
    rdi = t167;

    // 0x140809fd7: sub r12, rax
    r12 = t168;

    // 0x140809fda: add rax, rdx
    rax = t169;

    // 0x140809fdd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6143;

    // 0x140809fe1: imul rdi, rdx
    rdi = v7869;

    // 0x140809fe5: add rax, rdi
    rax = t170;

    // 0x140809fe8: sub r12, rdi
    r12 = t171;

    // 0x140809feb: mov r9, qword ptr [rbp - 0x10]
    r9 = v6424;

    // 0x140809fef: or r9, qword ptr [rbp - 8]
    r9 = v7382;

    // 0x140809ff7: or r9, r15
    r9 = v7330;

    // 0x140809ffe: add r12, rax
    r12 = v7899;

    // 0x14080a00e: mov rdi, rcx
    rdi = v7804;

    // 0x14080a011: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2936;

    // 0x14080a032: mov rax, rdx
    rax = v7893;

    // 0x14080a038: or rax, r9
    rax = v7997;

    // 0x14080a042: imul r10, rax
    r10 = v7977;

    // 0x14080a046: mov rdx, rax
    rdx = v8004;

    // 0x14080a053: mov rax, qword ptr [rbp - 0x68]
    rax = v2980;

    // 0x14080a057: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2818;

    // 0x14080a05b: sub rax, rcx
    rax = t172;

    // 0x14080a05e: imul rax, rdx
    rax = v8051;

    // 0x14080a066: add rax, rcx
    rax = t173;

    // 0x14080a07a: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2993;

    // 0x14080a081: sub rcx, rax
    rcx = t174;

    // 0x14080a08e: add r11, rcx
    r11 = t175;

    // 0x14080a09e: imul r11, rdx
    r11 = v8114;

    // 0x14080a0a2: add rcx, r11
    rcx = t176;

    // 0x14080a0b3: mov r11, r13
    r11 = v6982;

    // 0x14080a124: mov rdx, qword ptr [rbp - 0x138]
    rdx = v4856;

    // 0x14080a12b: mov r8, qword ptr [rbp - 0x128]
    r8 = v5376;

    // 0x14080a145: or r13, r11
    r13 = v8369;

    // 0x14080a148: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3019;

    // 0x14080a14f: sub rdx, r13
    rdx = t177;

    // 0x14080a15a: mov rbx, rsi
    rbx = v7841;

    // 0x14080a15d: shr rbx, cl
    rbx = t178;

    // 0x14080a160: mov rax, rdx
    rax = v8392;

    // 0x14080a163: mov rsi, rdx
    rsi = v8392;

    // 0x14080a166: mov r10, qword ptr [rbp - 0x18]
    r10 = v6081;

    // 0x14080a16a: imul rax, r10
    rax = v8426;

    // 0x14080a16e: mov rcx, rbx
    rcx = v8419;

    // 0x14080a171: sub rcx, r13
    rcx = t179;

    // 0x14080a174: lea rdx, [rax + r13]
    rdx = t180;

    // 0x14080a178: sub rcx, rax
    rcx = t181;

    // 0x14080a17b: sub rsi, rax
    rsi = t182;

    // 0x14080a17e: mov r14, qword ptr [rbp - 0x20]
    r14 = v6143;

    // 0x14080a182: imul rcx, r14
    rcx = v8448;

    // 0x14080a186: add rdx, rcx
    rdx = t183;

    // 0x14080a189: mov rax, rsi
    rax = v8456;

    // 0x14080a18c: sub rax, rcx
    rax = t184;

    // 0x14080a193: add rax, rdx
    rax = v8470;

    // 0x14080a19d: mov rax, qword ptr [rbp - 0x60]
    rax = v3032;

    // 0x14080a1a1: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3632;

    // 0x14080a1b8: mov rsi, r10
    rsi = v8430;

    // 0x14080a1bb: mov r9, r10
    r9 = v8430;

    // 0x14080a1be: imul rsi, rax
    rsi = v8525;

    // 0x14080a1c5: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4701;

    // 0x14080a1dc: imul rcx, r14
    rcx = v8561;

    // 0x14080a1f3: mov r15, qword ptr [rbp - 0x40]
    r15 = v7334;

    // 0x14080a1fb: sub rdx, rax
    rdx = v8589;

    // 0x14080a208: add rsi, rcx
    rsi = v8569;

    // 0x14080a20b: add rsi, rax
    rsi = v8643;

    // 0x14080a20e: mov rcx, qword ptr [rbp - 8]
    rcx = v7382;

    // 0x14080a216: add rsi, rdx
    rsi = v8651;

    // 0x14080a223: mov r13, rdi
    r13 = v7963;

    // 0x14080a229: mov rax, qword ptr [rbp - 0xe0]
    rax = v3045;

    // 0x14080a230: sub rax, rdx
    rax = t185;

    // 0x14080a23d: add r11, rax
    r11 = t186;

    // 0x14080a24d: imul r11, qword ptr [rbp - 0x28]
    r11 = v8696;

    // 0x14080a252: add rdi, r11
    rdi = t187;

    // 0x14080a255: mov r8, qword ptr [rbp - 0x78]
    r8 = v3058;

    // 0x14080a259: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3110;

    // 0x14080a260: sub r8, r10
    r8 = t188;

    // 0x14080a263: mov rdx, r9
    rdx = v8535;

    // 0x14080a266: imul rdx, r8
    rdx = v8730;

    // 0x14080a26a: lea r11, [rdx + r10]
    r11 = t189;

    // 0x14080a26e: mov r14, qword ptr [rbp - 0x58]
    r14 = v4729;

    // 0x14080a272: sub r14, r11
    r14 = t190;

    // 0x14080a275: mov r9, qword ptr [rbp - 0x20]
    r9 = v6143;

    // 0x14080a279: imul r14, r9
    r14 = v8748;

    // 0x14080a27d: mov rax, qword ptr [rbp - 0x188]
    rax = v3123;

    // 0x14080a284: sub rax, r11
    rax = t191;

    // 0x14080a287: add r11, r14
    r11 = t192;

    // 0x14080a28a: sub rax, r14
    rax = t193;

    // 0x14080a28d: add r14, rdx
    r14 = t194;

    // 0x14080a290: mov rdx, r8
    rdx = v8730;

    // 0x14080a293: sub rdx, r14
    rdx = t195;

    // 0x14080a29a: add r11, rax
    r11 = v8772;

    // 0x14080a29d: sub rdx, rax
    rdx = v8798;

    // 0x14080a2a4: add rdx, r11
    rdx = v8810;

    // 0x14080a2b8: mov rax, qword ptr [rbp - 0x178]
    rax = v3071;

    // 0x14080a2bf: sub rax, r11
    rax = t196;

    // 0x14080a2cc: add rdx, rax
    rdx = t197;

    // 0x14080a2de: mov rax, qword ptr [rbp - 0x120]
    rax = v6055;

    // 0x14080a2e8: mov r14, qword ptr [rbp - 0xe8]
    r14 = v2872;

    // 0x14080a2ef: or rax, r14
    rax = v8904;

    // 0x14080a2f2: or rax, qword ptr [rbp - 0x38]
    rax = v6591;

    // 0x14080a2f6: or rax, qword ptr [rbp - 0x10]
    rax = v7917;

    // 0x14080a2fa: mov r13, r9
    r13 = v8756;

    // 0x14080a2fd: or rax, r9
    rax = v8756;

    // 0x14080a300: imul rax, rdx
    rax = v8870;

    // 0x14080a311: add r15, rax
    r15 = v8936;

    // 0x14080a314: mov r11, qword ptr [rbp - 0x70]
    r11 = v2831;

    // 0x14080a318: mov rax, qword ptr [rbp - 0xc8]
    rax = v3084;

    // 0x14080a31f: sub rax, r11
    rax = t198;

    // 0x14080a322: mov r8, qword ptr [rbp - 0x18]
    r8 = v6081;

    // 0x14080a326: mov rdx, r8
    rdx = v8970;

    // 0x14080a329: imul rdx, rax
    rdx = v8962;

    // 0x14080a32d: sub rbx, r11
    rbx = t199;

    // 0x14080a330: add r11, rdx
    r11 = t200;

    // 0x14080a333: sub rbx, rdx
    rbx = t201;

    // 0x14080a336: sub rax, rdx
    rax = t202;

    // 0x14080a339: imul rbx, r9
    rbx = v8994;

    // 0x14080a33d: add r11, rbx
    r11 = t203;

    // 0x14080a340: sub rax, rbx
    rax = t204;

    // 0x14080a34b: add rax, r11
    rax = v9014;

    // 0x14080a34e: mov rdx, rax
    rdx = v9034;

    // 0x14080a351: mov r9, qword ptr [rbp - 0x180]
    r9 = v3097;

    // 0x14080a358: mov rax, qword ptr [rbp - 0x98]
    rax = v7800;

    // 0x14080a35f: sub r9, rax
    r9 = t205;

    // 0x14080a362: imul r9, qword ptr [rbp - 0x28]
    r9 = v9048;

    // 0x14080a367: add r9, rax
    r9 = t206;

    // 0x14080a36a: mov rax, qword ptr [rbp - 0x150]
    rax = v4339;

    // 0x14080a371: or rax, qword ptr [rbp - 0x160]
    rax = v4054;

    // 0x14080a378: mov rbx, qword ptr [rbp - 0x90]
    rbx = v7566;

    // 0x14080a37f: sub r10, rbx
    r10 = v8728;

    // 0x14080a382: or rax, qword ptr [rbp - 0x168]
    rax = v4158;

    // 0x14080a389: mov r11, qword ptr [rbp - 0x110]
    r11 = v7134;

    // 0x14080a390: mov rax, qword ptr [rbp - 0x140]
    rax = v2673;

    // 0x14080a39a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v7404;

    // 0x14080a3a9: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8028;

    // 0x14080a3b4: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8074;

    // 0x14080a3bc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8136;

    // 0x14080a3c7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8492;

    // 0x14080a3e3: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8830;

    // 0x14080a403: mov r12, rax
    r12 = v9096;

    // 0x14080a409: mov rcx, r14
    rcx = v8904;

    // 0x14080a414: mov r9, qword ptr [rbp - 0x40]
    r9 = v7334;

    // 0x14080a418: or rax, r9
    rax = v9275;

    // 0x14080a437: sub rcx, rbx
    rcx = v9297;

    // 0x14080a43e: sub rcx, rax
    rcx = v9305;

    // 0x14080a453: add rax, rdx
    rax = v9313;

    // 0x14080a468: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5633;

    // 0x14080a46f: sub rax, rcx
    rax = t207;

    // 0x14080a472: imul rax, r8
    rax = v9360;

    // 0x14080a476: add rcx, qword ptr [rbp - 0xf0]
    rcx = t208;

    // 0x14080a47d: mov rdx, rcx
    rdx = v9372;

    // 0x14080a48a: add rcx, rdx
    rcx = t209;

    // 0x14080a48d: add rcx, rax
    rcx = t210;

    // 0x14080a4a2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5750;

    // 0x14080a4a6: imul rax, rdx
    rax = t211;

    // 0x14080a4b4: imul rcx, rdx
    rcx = t212;

    // 0x14080a4c2: add rdx, rcx
    rdx = t213;

    // 0x14080a4c5: imul rdx, r8
    rdx = v9427;

    // 0x14080a4c9: sub rcx, rdx
    rcx = t214;

    // 0x14080a4d6: lea rdi, [rcx + rsi]
    rdi = t215;

    // 0x14080a4da: imul rdi, r13
    rdi = v9449;

    // 0x14080a4de: sub rcx, rdi
    rcx = t216;

    // 0x14080a4eb: add r8, rcx
    r8 = t217;

    // 0x14080a4f2: sub rcx, r8
    rcx = v9455;

    // 0x14080a4ff: add r9, rcx
    r9 = t218;

    // 0x14080a507: sub rcx, r9
    rcx = v9477;

    // 0x14080a50a: add rcx, rsi
    rcx = t219;

    // 0x14080a512: add rax, qword ptr [rbp - 0xc0]
    rax = t220;

    // 0x14080a519: add rax, rdx
    rax = t221;

    // 0x14080a51c: add rax, rdi
    rax = t222;

    // 0x14080a51f: add rax, r8
    rax = v9535;

    // 0x14080a522: add rax, r9
    rax = v9543;

    // 0x14080a525: add rax, rcx
    rax = v9551;

    // 0x14080a532: add rcx, rax
    rcx = t223;

    // 0x14080a535: add rcx, r11
    rcx = t224;

    // 0x14080a53f: pop rbp
    rbp = v2057;

    // 0x14043c33a: mov rsp, r12
    rsp = v9253;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9109;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7946;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v9133;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v9146;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9159;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9172;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8665;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8718;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9207;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8950;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9042;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9060;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9337;

    // 0x14038d2f8: pop rax
    rax = v9643;

    // 0x14038d313: pop rax
    rax = v9911;

    // 0x14038d3d5: pop rbx
    rbx = v9661;

    // 0x14038d3d6: pop rax
    rax = v9958;

    // 0x141d738a3: mov rax, qword ptr [r12 + 0xb8]
    rax = v10020;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v10336;

    // 0x14038efcd: mov rsp, r12
    rsp = v10303;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t225;
    zmm0 = t226;
    zmm0 = t227;
    zmm0 = t228;
    zmm0 = t229;
    zmm0 = t230;
    zmm0 = t231;
    zmm0 = t232;
    zmm0 = t233;

    // 0x14038f004: mov r12, rsp
    r12 = v10376;

    // 0x140165487: mov rbp, rsp
    rbp = v11369;

    // 0x14016548e: mov r13, qword ptr [r12]
    r13 = v9611;

    // 0x140165492: mov r8, qword ptr [r12 + 0x28]
    r8 = v9617;

    // 0x1401654a0: mov rdi, qword ptr [r12 + 0x48]
    rdi = v9623;

    // 0x1401654a5: mov rcx, qword ptr [r12 + 0x80]
    rcx = v9631;

    // 0x1401654c1: mov rdx, qword ptr [r12 + 0xe0]
    rdx = v9641;

    // 0x1401654cd: mov r14, qword ptr [r12 + 0xf0]
    r14 = v9645;

    // 0x1401654d5: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v9647;

    // 0x1401654e1: mov rdx, qword ptr [r12 + 0x118]
    rdx = v9653;

    // 0x1401654ed: mov r9, qword ptr [r12 + 0x148]
    r9 = v10033;

    // 0x1401654f5: mov r10, qword ptr [r12 + 0x150]
    r10 = v9663;

    // 0x140165519: mov rsi, qword ptr [rbp - 0x20]
    rsi = v11395;

    // 0x140165529: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11455;

    // 0x140165531: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11427;

    // 0x140165535: mov r14, rsi
    r14 = v11557;

    // 0x140165538: shl r14, 0x2a
    r14 = t234;

    // 0x14016553c: or r14, r8
    r14 = t235;

    // 0x140165546: cmovne rdx, rcx
    rdx = v11474;

    // 0x140165566: cmove rcx, rsi
    rcx = v11557;

    // 0x14016557c: cmovne rdx, rcx
    rdx = v11647;

    // 0x14016558c: cmove rcx, r11
    rcx = v11664;

    // 0x140165590: mov rsi, qword ptr [rcx]
    rsi = v2872;

    // 0x140165597: cmovne r8, rdx
    r8 = v11393;

    // 0x14016559b: cmovne rdi, r13
    rdi = v11408;

    // 0x1401655a3: mov rdi, qword ptr [rbp - 0x30]
    rdi = v11410;

    // 0x1401655a7: cmovne rdi, rsi
    rdi = v11687;

    // 0x1401655ab: mov r10, qword ptr [rbp - 8]
    r10 = v11442;

    // 0x1401655af: cmovne r10, rbx
    r10 = v11691;

    // 0x1401655b3: cmovne r9, r14
    r9 = v11468;

    // 0x1401655c1: cmove r9, rbx
    r9 = v11472;

    // 0x1401655cf: xor rcx, rsi
    rcx = v11712;

    // 0x1401655d5: cmove rcx, r13
    rcx = v11391;

    // 0x1401655dc: cmove r13, r11
    r13 = v11664;

    // 0x1401655e0: cmove r14, r11
    r14 = v11664;

    // 0x1401655e4: cmove rdx, r11
    rdx = v11664;

    // 0x1401655ef: cmove rsi, r11
    rsi = v11664;

    // 0x140165613: mov rcx, qword ptr [rbp - 0x28]
    rcx = v11674;

    // 0x140165632: mov rax, qword ptr [rbp - 0x18]
    rax = v11632;

    // 0x14016563e: mov rax, qword ptr [rbp - 0x20]
    rax = v11584;

    // 0x14016565a: mov rax, qword ptr [rbp - 8]
    rax = v11695;

    // 0x14016566e: mov rax, qword ptr [rbp - 0x10]
    rax = v11649;

    // 0x140165676: pop rbp
    rbp = v9653;

    // 0x141bc36f8: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v11844;

    // 0x141bc3718: mov rsi, qword ptr [rcx + 0x68]
    rsi = v11468;

    // 0x141bc371c: mov rdi, qword ptr [rcx + 0x70]
    rdi = v11544;

    // 0x141bc3720: mov r8, qword ptr [rcx + 0x78]
    r8 = v11470;

    // 0x141bc3724: mov r9, qword ptr [rcx + 0x80]
    r9 = v11410;

    // 0x141bc372b: mov r10, qword ptr [rcx + 0x88]
    r10 = v11509;

    // 0x141bc3732: mov r11, qword ptr [rcx + 0x90]
    r11 = v11440;

    // 0x141bc3739: mov rbx, qword ptr [rcx + 0x98]
    rbx = v11408;

    // 0x141bc3740: mov rcx, qword ptr [rcx + 0xa0]
    rcx = v11442;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v12093;

    // 0x14038d534: mov rsp, r12
    rsp = v11350;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t236;
    zmm0 = t237;
    zmm0 = t238;
    zmm0 = t239;
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;

    // 0x14038d56b: mov r12, rsp
    r12 = v12923;

    // 0x14238f434: mov rax, qword ptr [r12 + 0x190]
    rax = v11981;

    // 0x140459444: mov rsp, r12
    rsp = v12932;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v11728;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v11672;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v11979;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v11973;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v11863;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v11977;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12951;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v11969;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v11967;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v11971;

    // 0x14038d0ae: pop rax
    rax = v13021;

    // 0x14038d0c9: pop rax
    rax = v13278;

    // 0x14038d18b: pop rbx
    rbx = v13039;

    // 0x14038d18c: pop rax
    rax = v13325;

    // 0x1411530bd: mov rax, qword ptr [r12]
    rax = v13674;

    // 0x140e7fbcf: mov rbp, rsp
    rbp = v13767;

    // 0x140e7fbd9: mov r15, qword ptr [r12 + 0xa8]
    r15 = v13312;

    // 0x140e7fbe1: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v13403;

    // 0x140e7fbe9: mov rdx, qword ptr [r12 + 0x198]
    rdx = v13728;

    // 0x140e7fc2b: mov rcx, r15
    rcx = v13789;

    // 0x140e7fc41: mov rbx, rax
    rbx = v13870;

    // 0x140e7fc4e: mov r8, rdi
    r8 = v13791;

    // 0x140e7fc51: mov r11, rdi
    r11 = v13791;

    // 0x140e7fc54: xor r8, rsi
    r8 = v13880;

    // 0x140e7fc5b: mov rcx, r8
    rcx = v13893;

    // 0x140e7fc62: mov r13, r8
    r13 = v13893;

    // 0x140e7fc79: xor rdi, r9
    rdi = v13929;

    // 0x140e7fc80: mov rcx, rdi
    rcx = v13938;

    // 0x140e7fc87: mov r8, rdi
    r8 = v13938;

    // 0x140e7fc95: mov r10, r11
    r10 = v13884;

    // 0x140e7fcac: xor r10, rsi
    r10 = v13991;

    // 0x140e7fcb3: mov rcx, r10
    rcx = v14000;

    // 0x140e7fcba: mov rdi, r10
    rdi = v14000;

    // 0x140e7fcd4: mov r8, r11
    r8 = v13884;

    // 0x140e7fcd7: imul rbx, r14
    rbx = v13878;

    // 0x140e7fd06: xor r8, rdi
    r8 = v14098;

    // 0x140e7fd0d: mov rcx, r8
    rcx = v14107;

    // 0x140e7fd14: mov r9, r8
    r9 = v14107;

    // 0x140e7fd35: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v13387;

    // 0x140e7fd4b: mov rbx, rcx
    rbx = v14181;

    // 0x140e7fd5f: mov rsi, rdi
    rsi = v14164;

    // 0x140e7fdc7: mov r10, r14
    r10 = v13837;

    // 0x140e7fdca: imul rsi, r14
    rsi = v14306;

    // 0x140e7fdd8: mov r8, r11
    r8 = v13884;

    // 0x140e7fddf: mov r15, r11
    r15 = v13884;

    // 0x140e7fdf8: mov rcx, r9
    rcx = v14385;

    // 0x140e7fe06: mov rsi, r14
    rsi = v14398;

    // 0x140e7fe18: add rsi, rdx
    rsi = v14411;

    // 0x140e7fe1b: mov r11, rsi
    r11 = v14426;

    // 0x140e7fe1e: add rsi, rcx
    rsi = v14391;

    // 0x140e7fe21: mov rdi, qword ptr [rbp - 0x48]
    rdi = v13670;

    // 0x140e7fe25: mov rcx, qword ptr [rdi + 0x150]
    rcx = v13400;

    // 0x140e7fe46: sub rdx, rcx
    rdx = t246;

    // 0x140e7fe4d: mov rcx, qword ptr [rdi + 8]
    rcx = v12989;

    // 0x140e7fe51: add rcx, rdx
    rcx = t247;

    // 0x140e7fe5f: imul r12, r10
    r12 = v14232;

    // 0x140e7fe67: imul rax, r10
    rax = v14259;

    // 0x140e7fe96: mov rax, rdi
    rax = v14444;

    // 0x140e7fec8: mov r15, qword ptr [rbp - 0x50]
    r15 = v13884;

    // 0x140e7fecc: mov r8, r15
    r8 = v14703;

    // 0x140e7fee4: mov r14, rdx
    r14 = v14570;

    // 0x140e7ff96: mov rbx, qword ptr [rbp - 0x80]
    rbx = v13793;

    // 0x140e7ffa4: mov r9, rsi
    r9 = v15028;

    // 0x140e7ffbb: mov rdx, r15
    rdx = v14703;

    // 0x140e7ffc8: xor rdx, rsi
    rdx = v15087;

    // 0x140e7ffcf: mov rcx, rdx
    rcx = v15096;

    // 0x140e7ffd6: mov rdi, rdx
    rdi = v15096;

    // 0x140e7ffea: mov r10, rdi
    r10 = v15136;

    // 0x140e7fff4: mov r15, rax
    r15 = v14628;

    // 0x140e7fff7: mov r11, qword ptr [rax + 0x50]
    r11 = v13001;

    // 0x140e80005: mov rsi, r11
    rsi = v15158;

    // 0x140e80008: xor rsi, rdx
    rsi = t248;

    // 0x140e8000b: imul rsi, rdx
    rsi = t249;

    // 0x140e8000f: mov rcx, rsi
    rcx = v15171;

    // 0x140e80012: shr rcx, 0x3c
    rcx = t250;

    // 0x140e80016: mov rax, rsi
    rax = v15171;

    // 0x140e80019: shr rax, 0x20
    rax = t251;

    // 0x140e8001d: shr rax, cl
    rax = t252;

    // 0x140e80020: xor rax, rsi
    rax = t253;

    // 0x140e8002d: mov r8, r11
    r8 = v15158;

    // 0x140e80030: xor r8, rdi
    r8 = t254;

    // 0x140e80033: imul r8, rdi
    r8 = t255;

    // 0x140e80037: mov rcx, r8
    rcx = v15218;

    // 0x140e8003a: shr rcx, 0x3c
    rcx = t256;

    // 0x140e8003e: mov rsi, r8
    rsi = v15218;

    // 0x140e80041: shr rsi, 0x20
    rsi = t257;

    // 0x140e80045: shr rsi, cl
    rsi = t258;

    // 0x140e80048: imul rax, rdx
    rax = t259;

    // 0x140e8004c: xor rsi, r8
    rsi = t260;

    // 0x140e8004f: imul rsi, rdi
    rsi = t261;

    // 0x140e80053: xor rsi, rax
    rsi = t262;

    // 0x140e80060: mov rdi, r11
    rdi = v15158;

    // 0x140e80063: xor rdi, rdx
    rdi = t263;

    // 0x140e80066: imul rdi, rdx
    rdi = t264;

    // 0x140e8006a: mov rcx, rdi
    rcx = v15280;

    // 0x140e8006d: shr rcx, 0x3c
    rcx = t265;

    // 0x140e80071: mov r8, rdi
    r8 = v15280;

    // 0x140e80074: shr r8, 0x20
    r8 = t266;

    // 0x140e80078: shr r8, cl
    r8 = t267;

    // 0x140e80085: xor rcx, rsi
    rcx = t268;

    // 0x140e80088: xor r8, rdi
    r8 = t269;

    // 0x140e8008b: imul r8, rdx
    r8 = t270;

    // 0x140e8008f: xor r8, rax
    r8 = t271;

    // 0x140e8009c: xor rdx, r8
    rdx = t272;

    // 0x140e8009f: or rdx, rcx
    rdx = t273;

    // 0x140e800ac: mov rdi, r11
    rdi = v15158;

    // 0x140e800af: xor rdi, rsi
    rdi = t274;

    // 0x140e800b2: imul rdi, rsi
    rdi = t275;

    // 0x140e800b6: mov rcx, rdi
    rcx = v15363;

    // 0x140e800b9: shr rcx, 0x3c
    rcx = t276;

    // 0x140e800bd: mov r8, rdi
    r8 = v15363;

    // 0x140e800c0: shr r8, 0x20
    r8 = t277;

    // 0x140e800c4: shr r8, cl
    r8 = t278;

    // 0x140e800c7: xor r8, rdi
    r8 = t279;

    // 0x140e800ca: imul r8, rsi
    r8 = t280;

    // 0x140e800ce: xor r8, rax
    r8 = t281;

    // 0x140e800db: xor rcx, r8
    rcx = t282;

    // 0x140e800de: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v14322;

    // 0x140e800e5: imul r14, rsi
    r14 = v15077;

    // 0x140e80102: mov r9, rbx
    r9 = v15037;

    // 0x140e8010b: mov rbx, rsi
    rbx = v15419;

    // 0x140e80118: sub rdi, r8
    rdi = v15471;

    // 0x140e8011b: imul rdi, r10
    rdi = v15473;

    // 0x140e8011f: mov r14, r10
    r14 = v15462;

    // 0x140e80129: or rcx, rdx
    rcx = t283;

    // 0x140e8012c: mov rcx, r15
    rcx = v15156;

    // 0x140e8012f: mov r10, qword ptr [r15]
    r10 = v13707;

    // 0x140e80139: mov r13, qword ptr [r15 + 0x30]
    r13 = v12995;

    // 0x140e8013d: mov rdx, qword ptr [r15 + 0x88]
    rdx = v13009;

    // 0x140e80148: mov rdx, qword ptr [r15 + 0xe8]
    rdx = v13019;

    // 0x140e80156: mov rdx, qword ptr [r15 + 0x120]
    rdx = v13031;

    // 0x140e80164: mov r15, qword ptr [r15 + 0x158]
    r15 = v13041;

    // 0x140e8016b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v13045;

    // 0x140e8017d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14047;

    // 0x140e8018c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v14531;

    // 0x140e80194: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14546;

    // 0x140e801a5: sete cl
    rcx = t284;

    // 0x140e801a8: and ecx, ebx
    rcx = t285;

    // 0x140e801aa: mov rbx, rcx
    rbx = v15617;

    // 0x140e801b7: xor r11, rdx
    r11 = t286;

    // 0x140e801ba: imul r11, rdx
    r11 = t287;

    // 0x140e801be: mov rcx, r11
    rcx = v15635;

    // 0x140e801c1: shr rcx, 0x3c
    rcx = t288;

    // 0x140e801c5: mov r12, r11
    r12 = v15635;

    // 0x140e801c8: shr r12, 0x20
    r12 = t289;

    // 0x140e801cc: shr r12, cl
    r12 = t290;

    // 0x140e801cf: xor r12, r11
    r12 = t291;

    // 0x140e801d2: imul r12, rdx
    r12 = t292;

    // 0x140e801d6: xor r12, rax
    r12 = t293;

    // 0x140e801dd: mov rax, r12
    rax = v15675;

    // 0x140e801e0: sub rax, r8
    rax = v15693;

    // 0x140e801e3: sub rax, rdi
    rax = t294;

    // 0x140e801f0: add rcx, rax
    rcx = t295;

    // 0x140e801f3: add r8, r10
    r8 = v15507;

    // 0x140e801f9: imul rcx, rbx
    rcx = t296;

    // 0x140e801fd: add r8, rcx
    r8 = t297;

    // 0x140e80200: mov rcx, r9
    rcx = v15458;

    // 0x140e8020b: mov rdx, rsi
    rdx = v15595;

    // 0x140e80220: add rdx, qword ptr [rbp - 0x20]
    rdx = v14480;

    // 0x140e80224: add rcx, qword ptr [rbp - 0x60]
    rcx = v14446;

    // 0x140e80228: imul rdx, r14
    rdx = v15783;

    // 0x140e8022c: add rcx, rdx
    rcx = t298;

    // 0x140e8022f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14501;

    // 0x140e80233: sub rdi, rdx
    rdi = t299;

    // 0x140e8023a: imul rdi, rbx
    rdi = t300;

    // 0x140e8023e: add rdi, rcx
    rdi = t301;

    // 0x140e8024a: sub r13, r15
    r13 = t302;

    // 0x140e80253: or rax, rbx
    rax = v15624;

    // 0x140e8025a: imul r13, rax
    r13 = t303;

    // 0x140e8025e: add r13, r15
    r13 = t304;

    // 0x140e80267: mov rdx, qword ptr [rbp - 8]
    rdx = v15522;

    // 0x140e8026b: or eax, edx
    rax = t305;

    // 0x140e8026d: lea r13d, [rsi + rdx]
    r13 = t306;

    // 0x140e80271: mov ecx, r13d
    rcx = t306;

    // 0x140e8027d: mov eax, edx
    rax = t307;

    // 0x140e8027f: mov r9, rdx
    r9 = v15924;

    // 0x140e80282: and eax, r11d
    rax = t308;

    // 0x140e80285: and ecx, r11d
    rcx = t309;

    // 0x140e8028b: mov rdx, rsi
    rdx = v15595;

    // 0x140e80292: mov rdi, r9
    rdi = v15952;

    // 0x140e80295: mov rbx, r9
    rbx = v15952;

    // 0x140e80298: shr rdi, 0x1e
    rdi = t310;

    // 0x140e8029c: mov r10d, edi
    r10 = t311;

    // 0x140e8029f: and r10d, r11d
    r10 = t312;

    // 0x140e802a2: lea r9d, [rdx + rdi]
    r9 = t313;

    // 0x140e802a6: or edi, edx
    rdi = t314;

    // 0x140e802b6: seta al
    rax = t315;

    // 0x140e802b9: add r9d, r15d
    r9 = t313;

    // 0x140e802bc: mov ecx, r9d
    rcx = t313;

    // 0x140e802bf: and ecx, r11d
    rcx = t316;

    // 0x140e802c5: sub r9d, eax
    r9 = t317;

    // 0x140e802c8: and r11d, r9d
    r11 = t318;

    // 0x140e802cb: shl r9, 0x1e
    r9 = t319;

    // 0x140e802cf: or r13, r9
    r13 = v16096;

    // 0x140e802d2: mov r9, rbx
    r9 = v15988;

    // 0x140e802d5: shr r9, 0x3c
    r9 = t320;

    // 0x140e802df: or bl, r9b
    rbx = t321;

    // 0x140e802f3: mov r14, qword ptr [rbp - 0xd0]
    r14 = v14328;

    // 0x140e802fa: mov r10, qword ptr [rbp - 0x78]
    r10 = v15425;

    // 0x140e80322: lea rdx, [r11 + r8 + 0x16c7c]
    rdx = t322;

    // 0x140e8032a: mov r12, qword ptr [rbp - 0x48]
    r12 = v13670;

    // 0x140e80332: mov rcx, qword ptr [rbp - 0x40]
    rcx = v15836;

    // 0x140e8033b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15903;

    // 0x140e80344: seta cl
    rcx = t323;

    // 0x140e80347: add edi, eax
    rdi = t324;

    // 0x140e80349: neg edi
    rdi = t325;

    // 0x140e80351: sete dil
    rdi = t326;

    // 0x140e80355: add sil, r9b
    rsi = t321;

    // 0x140e80358: add sil, r15b
    rsi = t321;

    // 0x140e8035b: and al, dil
    rax = t327;

    // 0x140e8035e: or al, cl
    rax = t328;

    // 0x140e80360: add al, bl
    rax = t329;

    // 0x140e80362: sub sil, al
    rsi = t330;

    // 0x140e8036f: and rax, r13
    rax = t331;

    // 0x140e80372: movzx ecx, sil
    rcx = t332;

    // 0x140e80376: shl rcx, 0x3c
    rcx = t333;

    // 0x140e8037a: or rax, rcx
    rax = t334;

    // 0x140e8037d: mov rcx, qword ptr [rbp - 8]
    rcx = v15522;

    // 0x140e80381: sub rcx, rax
    rcx = t335;

    // 0x140e80384: mov r14, qword ptr [rbp - 0x38]
    r14 = v15881;

    // 0x140e80388: imul rcx, r14
    rcx = t336;

    // 0x140e8038c: add rcx, rax
    rcx = t337;

    // 0x140e80397: mov rcx, qword ptr [rbp - 0x90]
    rcx = v15535;

    // 0x140e8039e: sub rcx, rax
    rcx = t338;

    // 0x140e803a1: imul rcx, r14
    rcx = t339;

    // 0x140e803a5: add rcx, rax
    rcx = t340;

    // 0x140e803ba: mov r8, qword ptr [rbp - 0x58]
    r8 = v14181;

    // 0x140e803cc: add rsi, rax
    rsi = v16424;

    // 0x140e803cf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v15462;

    // 0x140e803d6: imul rsi, rcx
    rsi = v16426;

    // 0x140e803da: or rcx, r8
    rcx = v16434;

    // 0x140e803dd: mov rbx, qword ptr [rbp - 0x10]
    rbx = v15624;

    // 0x140e803e1: or rcx, rbx
    rcx = t341;

    // 0x140e803e4: mov r9, qword ptr [rbp - 0x50]
    r9 = v13884;

    // 0x140e803e8: mov rdi, r9
    rdi = v16456;

    // 0x140e803eb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v15028;

    // 0x140e803f5: imul rdi, rcx
    rdi = t342;

    // 0x140e803f9: add rdi, r10
    rdi = t343;

    // 0x140e80407: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v15548;

    // 0x140e8040e: sub rdi, rcx
    rdi = v16495;

    // 0x140e80411: imul rdi, r14
    rdi = t344;

    // 0x140e80415: add rdi, rcx
    rdi = v16505;

    // 0x140e80420: mov rcx, qword ptr [rbp - 0x60]
    rcx = v14446;

    // 0x140e80424: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v15580;

    // 0x140e8042b: sub rcx, rdi
    rcx = v16528;

    // 0x140e8042e: imul rcx, r14
    rcx = t345;

    // 0x140e80432: add rcx, rdi
    rcx = v16540;

    // 0x140e8043d: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v15563;

    // 0x140e80444: mov rdi, qword ptr [rbp - 0x30]
    rdi = v15599;

    // 0x140e80448: sub rcx, rdi
    rcx = v16563;

    // 0x140e8044f: add rcx, rdi
    rcx = v16565;

    // 0x140e8045a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v15136;

    // 0x140e80461: mov r9, qword ptr [rbp - 0x18]
    r9 = v15675;

    // 0x140e80465: sub r9, rdi
    r9 = t346;

    // 0x140e80472: add rcx, r9
    rcx = t347;

    // 0x140e8047c: mov r9, rdi
    r9 = v16620;

    // 0x140e8048c: imul rcx, rbx
    rcx = t348;

    // 0x140e80490: add rdi, rcx
    rdi = t349;

    // 0x140e804af: imul rax, rbx
    rax = t350;

    // 0x140e804b3: add rcx, qword ptr [rbp - 0x68]
    rcx = v14164;

    // 0x140e804ba: add rcx, rax
    rcx = t351;

    // 0x140e804c7: add rax, rcx
    rax = t352;

    // 0x140e804ca: add rax, rdx
    rax = t353;

    // 0x140e804d4: pop rbp
    rbp = v13031;

    // 0x140483c53: mov rsp, r12
    rsp = v16207;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16220;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16233;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12999;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13001;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v16364;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v16397;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v16474;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13023;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13025;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13027;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v16509;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13033;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v16544;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13041;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16579;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16763;

    // 0x14014ff7b: mov rax, rcx
    rax = v16757;

    // 0x14014ff88: mov r10, rsi
    r10 = v16891;

    // 0x14014ff8b: imul r10, r8
    r10 = t354;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16899;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t355;

    // 0x14014ff96: mov rcx, r10
    rcx = v16899;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t356;

    // 0x14014ff9d: shr rbx, cl
    rbx = t357;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16813;

    // 0x14014ffa3: xor rbx, r10
    rbx = t358;

    // 0x14014ffa6: imul rbx, r8
    rbx = t359;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t360;

    // 0x14014ffad: shl rax, 0x30
    rax = t361;

    // 0x14014ffb1: or rax, r9
    rax = t362;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t363;

    // 0x14014ffc9: neg rcx
    rcx = t364;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t365;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t366;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t367;

    // 0x14014fff8: imul rdx, rbx
    rdx = t368;

    // 0x140150003: sub r9, rdx
    r9 = t369;

    // 0x140150006: mov rdx, rax
    rdx = v16955;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t370;
    *(uint8_t*)0x7fff001fee4e = t371;
    *(uint8_t*)0x7fff001fee4d = t372;
    *(uint8_t*)0x7fff001fee4c = t373;
    *(uint8_t*)0x7fff001fee4b = t374;
    *(uint8_t*)0x7fff001fee4a = t375;
    *(uint8_t*)0x7fff001fee49 = t376;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t377;
    *(uint8_t*)0x7fff001fee76 = t378;
    *(uint8_t*)0x7fff001fee75 = t379;
    *(uint8_t*)0x7fff001fee74 = t380;
    *(uint8_t*)0x7fff001fee73 = t381;
    *(uint8_t*)0x7fff001fee72 = t382;
    *(uint8_t*)0x7fff001fee71 = t383;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t384;
    *(uint8_t*)0x7fff001fee96 = t385;
    *(uint8_t*)0x7fff001fee95 = t386;
    *(uint8_t*)0x7fff001fee94 = t387;
    *(uint8_t*)0x7fff001fee93 = t388;
    *(uint8_t*)0x7fff001fee92 = t389;
    *(uint8_t*)0x7fff001fee91 = t390;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t391;
    *(uint8_t*)0x7fff001feece = t392;
    *(uint8_t*)0x7fff001feecd = t393;
    *(uint8_t*)0x7fff001feecc = t394;
    *(uint8_t*)0x7fff001feecb = t395;
    *(uint8_t*)0x7fff001feeca = t396;
    *(uint8_t*)0x7fff001feec9 = t397;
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
    *(uint8_t*)0x7fff001fee27 = t398;
    *(uint8_t*)0x7fff001fee26 = t399;
    *(uint8_t*)0x7fff001fee25 = t400;
    *(uint8_t*)0x7fff001fee24 = t401;
    *(uint8_t*)0x7fff001fee23 = t402;
    *(uint8_t*)0x7fff001fee22 = t403;
    *(uint8_t*)0x7fff001fee21 = t404;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t405;
    *(uint8_t*)0x7fff001fef2e = t406;
    *(uint8_t*)0x7fff001fef2d = t407;
    *(uint8_t*)0x7fff001fef2c = t408;
    *(uint8_t*)0x7fff001fef2b = t409;
    *(uint8_t*)0x7fff001fef2a = t410;
    *(uint8_t*)0x7fff001fef29 = t411;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t412;
    *(uint8_t*)0x7fff001fef3e = t413;
    *(uint8_t*)0x7fff001fef3d = t414;
    *(uint8_t*)0x7fff001fef3c = t415;
    *(uint8_t*)0x7fff001fef3b = t416;
    *(uint8_t*)0x7fff001fef3a = t417;
    *(uint8_t*)0x7fff001fef39 = t418;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t419;
    *(uint8_t*)0x7fff001fef46 = t420;
    *(uint8_t*)0x7fff001fef45 = t421;
    *(uint8_t*)0x7fff001fef44 = t422;
    *(uint8_t*)0x7fff001fef43 = t423;
    *(uint8_t*)0x7fff001fef42 = t424;
    *(uint8_t*)0x7fff001fef41 = t425;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t426;
    *(uint8_t*)0x7fff001fef66 = t427;
    *(uint8_t*)0x7fff001fef65 = t428;
    *(uint8_t*)0x7fff001fef64 = t429;
    *(uint8_t*)0x7fff001fef63 = t430;
    *(uint8_t*)0x7fff001fef62 = t431;
    *(uint8_t*)0x7fff001fef61 = t432;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t433;
    *(uint8_t*)0x7fff001fef96 = t434;
    *(uint8_t*)0x7fff001fef95 = t435;
    *(uint8_t*)0x7fff001fef94 = t436;
    *(uint8_t*)0x7fff001fef93 = t437;
    *(uint8_t*)0x7fff001fef92 = t438;
    *(uint8_t*)0x7fff001fef91 = t439;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t440;
    *(uint8_t*)0x7fff001fef9e = t441;
    *(uint8_t*)0x7fff001fef9d = t442;
    *(uint8_t*)0x7fff001fef9c = t443;
    *(uint8_t*)0x7fff001fef9b = t444;
    *(uint8_t*)0x7fff001fef9a = t445;
    *(uint8_t*)0x7fff001fef99 = t446;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t447;
    *(uint8_t*)0x7fff001fefb6 = t448;
    *(uint8_t*)0x7fff001fefb5 = t449;
    *(uint8_t*)0x7fff001fefb4 = t450;
    *(uint8_t*)0x7fff001fefb3 = t451;
    *(uint8_t*)0x7fff001fefb2 = t452;
    *(uint8_t*)0x7fff001fefb1 = t453;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14043fd1d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142365f53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142365f61: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142365f76: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140808f63: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140808f72: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd;
    *(uint8_t*)0x7fff001fed46 = 0x97;
    *(uint8_t*)0x7fff001fed45 = 0x15;
    *(uint8_t*)0x7fff001fed44 = 0xc8;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x19;
    *(uint8_t*)0x7fff001fed41 = 0x85;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140808f7e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t454;
    *(uint8_t*)0x7fff001fee06 = t455;
    *(uint8_t*)0x7fff001fee05 = t456;
    *(uint8_t*)0x7fff001fee04 = t457;
    *(uint8_t*)0x7fff001fee03 = t458;
    *(uint8_t*)0x7fff001fee02 = t459;
    *(uint8_t*)0x7fff001fee01 = t460;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x140808f87: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t461;
    *(uint8_t*)0x7fff001fedc6 = t462;
    *(uint8_t*)0x7fff001fedc5 = t463;
    *(uint8_t*)0x7fff001fedc4 = t464;
    *(uint8_t*)0x7fff001fedc3 = t465;
    *(uint8_t*)0x7fff001fedc2 = t466;
    *(uint8_t*)0x7fff001fedc1 = t467;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x140808fac: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x31e0cf3a82d617;

    // 0x140808fb3: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v2872;

    // 0x140808fc7: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x31e0cf3a82d618;

    // 0x140808ff8: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2936;

    // 0x140809006: mov qword ptr [rbp - 0x140], r12
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2673;

    // 0x140809012: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t468;
    *(uint8_t*)0x7fff001fedce = t469;
    *(uint8_t*)0x7fff001fedcd = t470;
    *(uint8_t*)0x7fff001fedcc = t471;
    *(uint8_t*)0x7fff001fedcb = t472;
    *(uint8_t*)0x7fff001fedca = t473;
    *(uint8_t*)0x7fff001fedc9 = t474;
    *(uint64_t*)0x7fff001fedc8 = v2980;

    // 0x14080901e: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t475;
    *(uint8_t*)0x7fff001fecee = t476;
    *(uint8_t*)0x7fff001feced = t477;
    *(uint8_t*)0x7fff001fecec = t478;
    *(uint8_t*)0x7fff001feceb = t479;
    *(uint8_t*)0x7fff001fecea = t480;
    *(uint8_t*)0x7fff001fece9 = t481;
    *(uint64_t*)0x7fff001fece8 = v2993;

    // 0x14080902d: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3006;

    // 0x14080903c: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t482;
    *(uint8_t*)0x7fff001fed5e = t483;
    *(uint8_t*)0x7fff001fed5d = t484;
    *(uint8_t*)0x7fff001fed5c = t485;
    *(uint8_t*)0x7fff001fed5b = t486;
    *(uint8_t*)0x7fff001fed5a = t487;
    *(uint8_t*)0x7fff001fed59 = t488;
    *(uint64_t*)0x7fff001fed58 = v3019;

    // 0x14080904b: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3032;

    // 0x140809057: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t489;
    *(uint8_t*)0x7fff001fed56 = t490;
    *(uint8_t*)0x7fff001fed55 = t491;
    *(uint8_t*)0x7fff001fed54 = t492;
    *(uint8_t*)0x7fff001fed53 = t493;
    *(uint8_t*)0x7fff001fed52 = t494;
    *(uint8_t*)0x7fff001fed51 = t495;
    *(uint64_t*)0x7fff001fed50 = v3045;

    // 0x140809066: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t496;
    *(uint8_t*)0x7fff001fedbe = t497;
    *(uint8_t*)0x7fff001fedbd = t498;
    *(uint8_t*)0x7fff001fedbc = t499;
    *(uint8_t*)0x7fff001fedbb = t500;
    *(uint8_t*)0x7fff001fedba = t501;
    *(uint8_t*)0x7fff001fedb9 = t502;
    *(uint64_t*)0x7fff001fedb8 = v3058;

    // 0x140809072: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t503;
    *(uint8_t*)0x7fff001fecbe = t504;
    *(uint8_t*)0x7fff001fecbd = t505;
    *(uint8_t*)0x7fff001fecbc = t506;
    *(uint8_t*)0x7fff001fecbb = t507;
    *(uint8_t*)0x7fff001fecba = t508;
    *(uint8_t*)0x7fff001fecb9 = t509;
    *(uint64_t*)0x7fff001fecb8 = v3071;

    // 0x140809081: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t510;
    *(uint8_t*)0x7fff001fed6e = t511;
    *(uint8_t*)0x7fff001fed6d = t512;
    *(uint8_t*)0x7fff001fed6c = t513;
    *(uint8_t*)0x7fff001fed6b = t514;
    *(uint8_t*)0x7fff001fed6a = t515;
    *(uint8_t*)0x7fff001fed69 = t516;
    *(uint64_t*)0x7fff001fed68 = v3084;

    // 0x140809090: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = t517;
    *(uint8_t*)0x7fff001fecb6 = t518;
    *(uint8_t*)0x7fff001fecb5 = t519;
    *(uint8_t*)0x7fff001fecb4 = t520;
    *(uint8_t*)0x7fff001fecb3 = t521;
    *(uint8_t*)0x7fff001fecb2 = t522;
    *(uint8_t*)0x7fff001fecb1 = t523;
    *(uint64_t*)0x7fff001fecb0 = v3097;

    // 0x14080909f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t524;
    *(uint8_t*)0x7fff001fed7e = t525;
    *(uint8_t*)0x7fff001fed7d = t526;
    *(uint8_t*)0x7fff001fed7c = t527;
    *(uint8_t*)0x7fff001fed7b = t528;
    *(uint8_t*)0x7fff001fed7a = t529;
    *(uint8_t*)0x7fff001fed79 = t530;
    *(uint64_t*)0x7fff001fed78 = v3110;

    // 0x1408090ae: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0xe8;
    *(uint8_t*)0x7fff001fecae = 0x3d;
    *(uint8_t*)0x7fff001fecad = 0xdb;
    *(uint8_t*)0x7fff001fecac = 0x3c;
    *(uint8_t*)0x7fff001fecab = 0xdd;
    *(uint8_t*)0x7fff001fecaa = 0xd;
    *(uint8_t*)0x7fff001feca9 = 0x38;
    *(uint64_t*)0x7fff001feca8 = v3123;

    // 0x1408090bf: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed3f = t496;
    *(uint8_t*)0x7fff001fed3e = t497;
    *(uint8_t*)0x7fff001fed3d = t498;
    *(uint8_t*)0x7fff001fed3c = t499;
    *(uint8_t*)0x7fff001fed3b = t500;
    *(uint8_t*)0x7fff001fed3a = t501;
    *(uint8_t*)0x7fff001fed39 = t502;
    *(uint64_t*)0x7fff001fed38 = v3058;

    // 0x1408090f7: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed3f = t468;
    *(uint8_t*)0x7fff001fed3e = t469;
    *(uint8_t*)0x7fff001fed3d = t470;
    *(uint8_t*)0x7fff001fed3c = t471;
    *(uint8_t*)0x7fff001fed3b = t472;
    *(uint8_t*)0x7fff001fed3a = t473;
    *(uint8_t*)0x7fff001fed39 = t474;
    *(uint64_t*)0x7fff001fed38 = v2980;

    // 0x14080912f: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed3f = t489;
    *(uint8_t*)0x7fff001fed3e = t490;
    *(uint8_t*)0x7fff001fed3d = t491;
    *(uint8_t*)0x7fff001fed3c = t492;
    *(uint8_t*)0x7fff001fed3b = t493;
    *(uint8_t*)0x7fff001fed3a = t494;
    *(uint8_t*)0x7fff001fed39 = t495;
    *(uint64_t*)0x7fff001fed38 = v3045;

    // 0x140809167: mov qword ptr [rcx + rax], rbx
    *(uint64_t*)0x7fff001fed38 = v2936;

    // 0x14080919f: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fed3f = t475;
    *(uint8_t*)0x7fff001fed3e = t476;
    *(uint8_t*)0x7fff001fed3d = t477;
    *(uint8_t*)0x7fff001fed3c = t478;
    *(uint8_t*)0x7fff001fed3b = t479;
    *(uint8_t*)0x7fff001fed3a = t480;
    *(uint8_t*)0x7fff001fed39 = t481;
    *(uint64_t*)0x7fff001fed38 = v2993;

    // 0x1408091d7: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fed3f = t517;
    *(uint8_t*)0x7fff001fed3e = t518;
    *(uint8_t*)0x7fff001fed3d = t519;
    *(uint8_t*)0x7fff001fed3c = t520;
    *(uint8_t*)0x7fff001fed3b = t521;
    *(uint8_t*)0x7fff001fed3a = t522;
    *(uint8_t*)0x7fff001fed39 = t523;
    *(uint64_t*)0x7fff001fed38 = v3097;

    // 0x14080920f: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fed3f = t503;
    *(uint8_t*)0x7fff001fed3e = t504;
    *(uint8_t*)0x7fff001fed3d = t505;
    *(uint8_t*)0x7fff001fed3c = t506;
    *(uint8_t*)0x7fff001fed3b = t507;
    *(uint8_t*)0x7fff001fed3a = t508;
    *(uint8_t*)0x7fff001fed39 = t509;
    *(uint64_t*)0x7fff001fed38 = v3071;

    // 0x140809223: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2908;

    // 0x140809252: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed3f = t531;
    *(uint8_t*)0x7fff001fed3e = t532;
    *(uint8_t*)0x7fff001fed3d = t533;
    *(uint8_t*)0x7fff001fed3c = t534;
    *(uint8_t*)0x7fff001fed3b = t535;
    *(uint8_t*)0x7fff001fed3a = t536;
    *(uint8_t*)0x7fff001fed39 = t537;
    *(uint64_t*)0x7fff001fed38 = v3583;

    // 0x140809286: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v2904;

    // 0x14080928d: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x87;
    *(uint8_t*)0x7fff001fecde = 0xe9;
    *(uint8_t*)0x7fff001fecdd = 0x4e;
    *(uint8_t*)0x7fff001fecdc = 0x16;
    *(uint8_t*)0x7fff001fecdb = 0xa9;
    *(uint8_t*)0x7fff001fecda = 0x7f;
    *(uint8_t*)0x7fff001fecd9 = 0x98;
    *(uint64_t*)0x7fff001fecd8 = v3632;

    // 0x1408092b2: mov qword ptr [rdi + r8], rcx
    *(uint64_t*)0x7fff001fed38 = v3607;

    // 0x1408092b6: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = 0x8a;
    *(uint8_t*)0x7fff001fecc6 = 0x85;
    *(uint8_t*)0x7fff001fecc5 = 0xa3;
    *(uint8_t*)0x7fff001fecc4 = 0x3d;
    *(uint8_t*)0x7fff001fecc3 = 0x60;
    *(uint8_t*)0x7fff001fecc2 = 0xed;
    *(uint8_t*)0x7fff001fecc1 = 0x9c;
    *(uint64_t*)0x7fff001fecc0 = v3680;

    // 0x1408092e4: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v3725;

    // 0x14080930c: mov qword ptr [rcx + rax], r8
    *(uint64_t*)0x7fff001fed38 = v3680;

    // 0x14080932a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3810;

    // 0x140809358: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3870;

    // 0x140809366: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3891;

    // 0x1408093fe: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4054;

    // 0x140809412: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3927;

    // 0x14080943b: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4050;

    // 0x14080944f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v4158;

    // 0x140809463: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x140809476: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t538;
    *(uint8_t*)0x7fff001fede6 = t539;
    *(uint8_t*)0x7fff001fede5 = t540;
    *(uint8_t*)0x7fff001fede4 = t541;
    *(uint8_t*)0x7fff001fede3 = t542;
    *(uint8_t*)0x7fff001fede2 = t543;
    *(uint8_t*)0x7fff001fede1 = t544;
    *(uint64_t*)0x7fff001fede0 = v4217;

    // 0x140809489: mov dword ptr [rbp - 0xa0], edx
    *(uint32_t*)0x7fff001fed90 = 0x5fb1aeec;

    // 0x1408094de: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4339;

    // 0x140809522: cmp r13, r8
    *(bytes<0>*)<sym> = 0xc0005881e582fdee;

    // 0x14080952d: mov qword ptr [rax + r14], r8
    *(uint8_t*)0x7fff001fed3f = 0xd5;
    *(uint8_t*)0x7fff001fed3e = 0x77;
    *(uint8_t*)0x7fff001fed3d = 0x23;
    *(uint8_t*)0x7fff001fed3c = 0xc2;
    *(uint64_t*)0x7fff001fed38 = v4427;

    // 0x140809545: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4476;

    // 0x140809570: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v4372;

    // 0x140809585: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v4425;

    // 0x14080959d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4581;

    // 0x1408095c4: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v4623;

    // 0x14080960a: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4701;

    // 0x140809622: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t545;
    *(uint8_t*)0x7fff001fedde = t546;
    *(uint8_t*)0x7fff001feddd = t547;
    *(uint8_t*)0x7fff001feddc = t548;
    *(uint8_t*)0x7fff001feddb = t549;
    *(uint8_t*)0x7fff001fedda = t550;
    *(uint8_t*)0x7fff001fedd9 = t551;
    *(uint64_t*)0x7fff001fedd8 = v4729;

    // 0x14080963e: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x7f0fda296f6d5218;

    // 0x140809645: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4780;

    // 0x140809679: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xd;
    *(uint8_t*)0x7fff001fecfe = 0x81;
    *(uint8_t*)0x7fff001fecfd = 0x99;
    *(uint8_t*)0x7fff001fecfc = 0x8c;
    *(uint8_t*)0x7fff001fecfb = 0x20;
    *(uint8_t*)0x7fff001fecfa = 0x44;
    *(uint8_t*)0x7fff001fecf9 = 0xd3;
    *(uint64_t*)0x7fff001fecf8 = v4856;

    // 0x14080968a: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v2844;

    // 0x140809748: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5109;

    // 0x140809772: cmp r13, r8
    *(bytes<0>*)<sym> = v4977;

    // 0x140809787: mov dword ptr [r12 + r13], ebx
    *(uint8_t*)0x7fff001fed3b = 0x5f;
    *(uint8_t*)0x7fff001fed3a = 0xb1;
    *(uint8_t*)0x7fff001fed39 = 0xae;
    *(uint32_t*)0x7fff001fed38 = 0x5fb1aeec;

    // 0x14080978b: cmp rdi, r8
    *(bytes<0>*)<sym> = v5008;

    // 0x1408097aa: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408097bf: cmp r11, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1408097cb: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v5310;

    // 0x140809802: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x17;
    *(uint8_t*)0x7fff001fed09 = 0xa8;
    *(uint64_t*)0x7fff001fed08 = v5376;

    // 0x1408098e3: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t552;
    *(uint8_t*)0x7fff001fed96 = t553;
    *(uint8_t*)0x7fff001fed95 = t554;
    *(uint8_t*)0x7fff001fed94 = t555;
    *(uint8_t*)0x7fff001fed93 = t556;
    *(uint8_t*)0x7fff001fed92 = t557;
    *(uint8_t*)0x7fff001fed91 = t558;
    *(uint64_t*)0x7fff001fed90 = v5633;

    // 0x140809939: cmp r9, rax
    *(bytes<0>*)<sym> = t559;

    // 0x140809944: and eax, esi
    *(bytes<0>*)<sym> = t560;

    // 0x140809949: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t561;
    *(uint8_t*)0x7fff001fede6 = t562;
    *(uint8_t*)0x7fff001fede5 = t563;
    *(uint8_t*)0x7fff001fede4 = t564;
    *(uint8_t*)0x7fff001fede3 = t565;
    *(uint8_t*)0x7fff001fede2 = t566;
    *(uint8_t*)0x7fff001fede1 = t567;
    *(uint64_t*)0x7fff001fede0 = v5750;

    // 0x140809a20: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x87;
    *(uint8_t*)0x7fff001fed1e = 0x72;
    *(uint8_t*)0x7fff001fed1d = 0xd2;
    *(uint8_t*)0x7fff001fed1c = 0xe7;
    *(uint8_t*)0x7fff001fed1b = 0x9b;
    *(uint8_t*)0x7fff001fed1a = 0xf7;
    *(uint8_t*)0x7fff001fed19 = 0xc7;
    *(uint64_t*)0x7fff001fed18 = v5999;

    // 0x140809a47: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6055;

    // 0x140809a63: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6081;

    // 0x140809a94: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6143;

    // 0x140809b89: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6424;

    // 0x140809be2: cmp r9, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x140809c13: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v6591;

    // 0x140809d3b: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6947;

    // 0x140809dc3: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v7024;

    // 0x140809dca: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t569;
    *(uint8_t*)0x7fff001fed26 = t570;
    *(uint8_t*)0x7fff001fed25 = t571;
    *(uint8_t*)0x7fff001fed24 = t572;
    *(uint8_t*)0x7fff001fed23 = t573;
    *(uint8_t*)0x7fff001fed22 = t574;
    *(uint8_t*)0x7fff001fed21 = t575;
    *(uint64_t*)0x7fff001fed20 = v7134;

    // 0x140809e5b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7334;

    // 0x140809e7a: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v7382;

    // 0x140809e85: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t576;
    *(uint8_t*)0x7fff001fed2e = t577;
    *(uint8_t*)0x7fff001fed2d = t578;
    *(uint8_t*)0x7fff001fed2c = t579;
    *(uint8_t*)0x7fff001fed2b = t580;
    *(uint8_t*)0x7fff001fed2a = t581;
    *(uint8_t*)0x7fff001fed29 = t582;
    *(uint64_t*)0x7fff001fed28 = v7404;

    // 0x140809e99: mov r9d, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x140809e9c: and r9d, r11d
    *(bytes<0>*)<sym> = t584;

    // 0x140809e9f: mov eax, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x140809ea1: and eax, 0x327147
    *(bytes<0>*)<sym> = t585;

    // 0x140809ea6: add eax, eax
    *(bytes<0>*)<sym> = t586;

    // 0x140809ea8: lea r10d, [rcx - 0x4d8eb9]
    *(bytes<0>*)<sym> = t587;

    // 0x140809eaf: and r10d, r11d
    *(bytes<0>*)<sym> = t588;

    // 0x140809eb2: neg eax
    *(bytes<0>*)<sym> = t589;

    // 0x140809eb4: lea edi, [rcx + rax]
    *(bytes<0>*)<sym> = t590;

    // 0x140809eb7: add edi, 0xffb27147
    *(bytes<0>*)<sym> = t591;

    // 0x140809ebd: and edi, r11d
    *(bytes<0>*)<sym> = t592;

    // 0x140809ec7: mov r14d, edx
    *(bytes<0>*)<sym> = t593;

    // 0x140809eca: and r14d, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x140809ed7: and r8d, 0x7c8c3
    *(bytes<0>*)<sym> = t595;

    // 0x140809ee0: cmp edi, r10d
    *(bytes<0>*)<sym> = t596;

    // 0x140809ee6: cmp r10d, r9d
    *(bytes<0>*)<sym> = t597;

    // 0x140809efe: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7566;

    // 0x140809f05: adc edx, 0xff83e461
    *(bytes<0>*)<sym> = t598;

    // 0x140809f0d: sub eax, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140809f10: sub eax, ebx
    *(bytes<0>*)<sym> = t600;

    // 0x140809f1c: and r10d, r11d
    *(bytes<0>*)<sym> = t601;

    // 0x140809f2d: and eax, 0x79cb
    *(bytes<0>*)<sym> = t602;

    // 0x140809f32: and edx, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x140809f38: cmp r10d, edx
    *(bytes<0>*)<sym> = t604;

    // 0x140809f51: mov qword ptr [rsi + r10], rcx
    *(uint8_t*)0x7fff001ff027 = t605;
    *(uint8_t*)0x7fff001ff026 = t606;
    *(uint8_t*)0x7fff001ff025 = t607;
    *(uint8_t*)0x7fff001ff024 = t608;
    *(uint8_t*)0x7fff001ff023 = t609;
    *(uint8_t*)0x7fff001ff022 = t610;
    *(uint8_t*)0x7fff001ff021 = t611;
    *(uint64_t*)0x7fff001ff020 = v7683;

    // 0x140809f58: add r8d, ebx
    *(bytes<0>*)<sym> = t612;

    // 0x140809f5f: and r10d, ebx
    *(bytes<0>*)<sym> = t613;

    // 0x140809f62: or r10d, r11d
    *(bytes<0>*)<sym> = t614;

    // 0x140809f65: add r10d, eax
    *(bytes<0>*)<sym> = t615;

    // 0x140809f68: cmp edx, r14d
    *(bytes<0>*)<sym> = t616;

    // 0x140809f70: sub r9d, r10d
    *(bytes<0>*)<sym> = t617;

    // 0x140809f73: add r9d, 0x3ce5
    *(bytes<0>*)<sym> = t618;

    // 0x140809fcd: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t619;
    *(uint8_t*)0x7fff001fed9e = t620;
    *(uint8_t*)0x7fff001fed9d = t621;
    *(uint8_t*)0x7fff001fed9c = t622;
    *(uint8_t*)0x7fff001fed9b = t623;
    *(uint8_t*)0x7fff001fed9a = t624;
    *(uint8_t*)0x7fff001fed99 = t625;
    *(uint64_t*)0x7fff001fed98 = v7800;

    // 0x140809ff3: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7917;

    // 0x14080a03b: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7935;

    // 0x14080a04c: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v8028;

    // 0x14080a062: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v8026;

    // 0x14080a069: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t626;
    *(uint8_t*)0x7fff001fedce = t627;
    *(uint8_t*)0x7fff001fedcd = t628;
    *(uint8_t*)0x7fff001fedcc = t629;
    *(uint8_t*)0x7fff001fedcb = t630;
    *(uint8_t*)0x7fff001fedca = t631;
    *(uint8_t*)0x7fff001fedc9 = t632;
    *(uint64_t*)0x7fff001fedc8 = v8074;

    // 0x14080a0a5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t633;
    *(uint8_t*)0x7fff001fee06 = t634;
    *(uint8_t*)0x7fff001fee05 = t635;
    *(uint8_t*)0x7fff001fee04 = t636;
    *(uint8_t*)0x7fff001fee03 = t637;
    *(uint8_t*)0x7fff001fee02 = t638;
    *(uint8_t*)0x7fff001fee01 = t639;
    *(uint64_t*)0x7fff001fee00 = v8136;

    // 0x14080a0c3: cmp eax, edx
    *(bytes<0>*)<sym> = 0xffb1aeec;

    // 0x14080a0d1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x14080a0f3: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x23c260;

    // 0x14080a10b: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xff23c260;

    // 0x14080a115: cmp ecx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14080a132: mov qword ptr [rcx + rdx], r8
    *(uint64_t*)0x7fff001ff008 = v8339;

    // 0x14080a196: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t640;
    *(uint8_t*)0x7fff001fed5e = t641;
    *(uint8_t*)0x7fff001fed5d = t642;
    *(uint8_t*)0x7fff001fed5c = t643;
    *(uint8_t*)0x7fff001fed5b = t644;
    *(uint8_t*)0x7fff001fed5a = t645;
    *(uint8_t*)0x7fff001fed59 = t646;
    *(uint64_t*)0x7fff001fed58 = v8492;

    // 0x14080a2a7: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t647;
    *(uint8_t*)0x7fff001fedbe = t648;
    *(uint8_t*)0x7fff001fedbd = t649;
    *(uint8_t*)0x7fff001fedbc = t650;
    *(uint8_t*)0x7fff001fedbb = t651;
    *(uint8_t*)0x7fff001fedba = t652;
    *(uint8_t*)0x7fff001fedb9 = t653;
    *(uint64_t*)0x7fff001fedb8 = v8830;

    // 0x14080a2d2: cmp qword ptr [rbp - 0x118], 0
    *(bytes<0>*)<sym> = v5999;

    // 0x14080a397: mov qword ptr [rax], r11
    *(uint8_t*)0x7fff001fee47 = t654;
    *(uint8_t*)0x7fff001fee46 = t655;
    *(uint8_t*)0x7fff001fee45 = t656;
    *(uint8_t*)0x7fff001fee44 = t657;
    *(uint8_t*)0x7fff001fee43 = t658;
    *(uint8_t*)0x7fff001fee42 = t659;
    *(uint8_t*)0x7fff001fee41 = t660;
    *(uint64_t*)0x7fff001fee40 = v9094;

    // 0x14080a3a1: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v9109;

    // 0x14080a3a5: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t668;
    *(uint8_t*)0x7fff001fee76 = t669;
    *(uint8_t*)0x7fff001fee75 = t670;
    *(uint8_t*)0x7fff001fee74 = t671;
    *(uint8_t*)0x7fff001fee73 = t672;
    *(uint8_t*)0x7fff001fee72 = t673;
    *(uint8_t*)0x7fff001fee71 = t674;
    *(uint64_t*)0x7fff001fee70 = v7946;

    // 0x14080a3b0: mov qword ptr [rax + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v9133;

    // 0x14080a3b8: mov qword ptr [rax + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t675;
    *(uint8_t*)0x7fff001fee96 = t676;
    *(uint8_t*)0x7fff001fee95 = t677;
    *(uint8_t*)0x7fff001fee94 = t678;
    *(uint8_t*)0x7fff001fee93 = t679;
    *(uint8_t*)0x7fff001fee92 = t680;
    *(uint8_t*)0x7fff001fee91 = t681;
    *(uint64_t*)0x7fff001fee90 = v9146;

    // 0x14080a3c0: mov qword ptr [rax + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t682;
    *(uint8_t*)0x7fff001feece = t683;
    *(uint8_t*)0x7fff001feecd = t684;
    *(uint8_t*)0x7fff001feecc = t685;
    *(uint8_t*)0x7fff001feecb = t686;
    *(uint8_t*)0x7fff001feeca = t687;
    *(uint8_t*)0x7fff001feec9 = t688;
    *(uint64_t*)0x7fff001feec8 = v9159;

    // 0x14080a3ce: mov qword ptr [rax + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t689;
    *(uint8_t*)0x7fff001fef2e = t690;
    *(uint8_t*)0x7fff001fef2d = t691;
    *(uint8_t*)0x7fff001fef2c = t692;
    *(uint8_t*)0x7fff001fef2b = t693;
    *(uint8_t*)0x7fff001fef2a = t694;
    *(uint8_t*)0x7fff001fef29 = t695;
    *(uint64_t*)0x7fff001fef28 = v9172;

    // 0x14080a3d5: mov qword ptr [rax + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v8665;

    // 0x14080a3dc: mov qword ptr [rax + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t696;
    *(uint8_t*)0x7fff001fef3e = t697;
    *(uint8_t*)0x7fff001fef3d = t698;
    *(uint8_t*)0x7fff001fef3c = t699;
    *(uint8_t*)0x7fff001fef3b = t700;
    *(uint8_t*)0x7fff001fef3a = t701;
    *(uint8_t*)0x7fff001fef39 = t702;
    *(uint64_t*)0x7fff001fef38 = v8718;

    // 0x14080a3e7: mov qword ptr [rax + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v9207;

    // 0x14080a3ee: mov qword ptr [rax + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v8950;

    // 0x14080a3f5: mov qword ptr [rax + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t717;
    *(uint8_t*)0x7fff001fef96 = t718;
    *(uint8_t*)0x7fff001fef95 = t719;
    *(uint8_t*)0x7fff001fef94 = t720;
    *(uint8_t*)0x7fff001fef93 = t721;
    *(uint8_t*)0x7fff001fef92 = t722;
    *(uint8_t*)0x7fff001fef91 = t723;
    *(uint64_t*)0x7fff001fef90 = v9042;

    // 0x14080a3fc: mov qword ptr [rax + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t724;
    *(uint8_t*)0x7fff001fef9e = t725;
    *(uint8_t*)0x7fff001fef9d = t726;
    *(uint8_t*)0x7fff001fef9c = t727;
    *(uint8_t*)0x7fff001fef9b = t728;
    *(uint8_t*)0x7fff001fef9a = t729;
    *(uint8_t*)0x7fff001fef99 = t730;
    *(uint64_t*)0x7fff001fef98 = v9060;

    // 0x14080a456: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v9337;

    // 0x14080a490: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t731;
    *(uint8_t*)0x7fff001fefde = t732;
    *(uint8_t*)0x7fff001fefdd = t733;
    *(uint8_t*)0x7fff001fefdc = t734;
    *(uint8_t*)0x7fff001fefdb = t735;
    *(uint8_t*)0x7fff001fefda = t736;
    *(uint8_t*)0x7fff001fefd9 = t737;
    *(uint64_t*)0x7fff001fefd8 = v9392;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t738;
    *(uint8_t*)0x7fff001fee3e = t739;
    *(uint8_t*)0x7fff001fee3d = t740;
    *(uint8_t*)0x7fff001fee3c = t741;
    *(uint8_t*)0x7fff001fee3b = t742;
    *(uint8_t*)0x7fff001fee3a = t743;
    *(uint8_t*)0x7fff001fee39 = t744;
    *(uint64_t*)0x7fff001fee38 = v9611;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t745;
    *(uint8_t*)0x7fff001fee66 = t746;
    *(uint8_t*)0x7fff001fee65 = t747;
    *(uint8_t*)0x7fff001fee64 = t748;
    *(uint8_t*)0x7fff001fee63 = t749;
    *(uint8_t*)0x7fff001fee62 = t750;
    *(uint8_t*)0x7fff001fee61 = t751;
    *(uint64_t*)0x7fff001fee60 = v9617;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v9621;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t752;
    *(uint8_t*)0x7fff001fee86 = t753;
    *(uint8_t*)0x7fff001fee85 = t754;
    *(uint8_t*)0x7fff001fee84 = t755;
    *(uint8_t*)0x7fff001fee83 = t756;
    *(uint8_t*)0x7fff001fee82 = t757;
    *(uint8_t*)0x7fff001fee81 = t758;
    *(uint64_t*)0x7fff001fee80 = v9623;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t759;
    *(uint8_t*)0x7fff001feebe = t760;
    *(uint8_t*)0x7fff001feebd = t761;
    *(uint8_t*)0x7fff001feebc = t762;
    *(uint8_t*)0x7fff001feebb = t763;
    *(uint8_t*)0x7fff001feeba = t764;
    *(uint8_t*)0x7fff001feeb9 = t765;
    *(uint64_t*)0x7fff001feeb8 = v9631;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v9643;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9897;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9911;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9945;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9958;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t766;
    *(uint8_t*)0x7fff001fee1e = t767;
    *(uint8_t*)0x7fff001fee1d = t768;
    *(uint8_t*)0x7fff001fee1c = t769;
    *(uint8_t*)0x7fff001fee1b = t770;
    *(uint8_t*)0x7fff001fee1a = t771;
    *(uint8_t*)0x7fff001fee19 = t772;
    *(uint64_t*)0x7fff001fee18 = v9661;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v10020;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t773;
    *(uint8_t*)0x7fff001fef1e = t774;
    *(uint8_t*)0x7fff001fef1d = t775;
    *(uint8_t*)0x7fff001fef1c = t776;
    *(uint8_t*)0x7fff001fef1b = t777;
    *(uint8_t*)0x7fff001fef1a = t778;
    *(uint8_t*)0x7fff001fef19 = t779;
    *(uint64_t*)0x7fff001fef18 = v9641;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v10036;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t780;
    *(uint8_t*)0x7fff001fef2e = t781;
    *(uint8_t*)0x7fff001fef2d = t782;
    *(uint8_t*)0x7fff001fef2c = t783;
    *(uint8_t*)0x7fff001fef2b = t784;
    *(uint8_t*)0x7fff001fef2a = t785;
    *(uint8_t*)0x7fff001fef29 = t786;
    *(uint64_t*)0x7fff001fef28 = v9645;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t787;
    *(uint8_t*)0x7fff001fef36 = t788;
    *(uint8_t*)0x7fff001fef35 = t789;
    *(uint8_t*)0x7fff001fef34 = t790;
    *(uint8_t*)0x7fff001fef33 = t791;
    *(uint8_t*)0x7fff001fef32 = t792;
    *(uint8_t*)0x7fff001fef31 = t793;
    *(uint64_t*)0x7fff001fef30 = v9647;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v9649;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t794;
    *(uint8_t*)0x7fff001fef56 = t795;
    *(uint8_t*)0x7fff001fef55 = t796;
    *(uint8_t*)0x7fff001fef54 = t797;
    *(uint8_t*)0x7fff001fef53 = t798;
    *(uint8_t*)0x7fff001fef52 = t799;
    *(uint8_t*)0x7fff001fef51 = t800;
    *(uint64_t*)0x7fff001fef50 = v9653;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v9655;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t801;
    *(uint8_t*)0x7fff001fef86 = t802;
    *(uint8_t*)0x7fff001fef85 = t803;
    *(uint8_t*)0x7fff001fef84 = t804;
    *(uint8_t*)0x7fff001fef83 = t805;
    *(uint8_t*)0x7fff001fef82 = t806;
    *(uint8_t*)0x7fff001fef81 = t807;
    *(uint64_t*)0x7fff001fef80 = v10033;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t808;
    *(uint8_t*)0x7fff001fef8e = t809;
    *(uint8_t*)0x7fff001fef8d = t810;
    *(uint8_t*)0x7fff001fef8c = t811;
    *(uint8_t*)0x7fff001fef8b = t812;
    *(uint8_t*)0x7fff001fef8a = t813;
    *(uint8_t*)0x7fff001fef89 = t814;
    *(uint64_t*)0x7fff001fef88 = v9663;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint64_t*)0x7fff001fefa0 = v9667;

    // 0x141d738be: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v10336;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v10358;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t815;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v9724;
    *(uint8_t*)0x7fff001fed9e = v9725;
    *(uint8_t*)0x7fff001fed9d = v9726;
    *(uint8_t*)0x7fff001fed9c = v9727;
    *(uint8_t*)0x7fff001fed9b = v9728;
    *(uint8_t*)0x7fff001fed9a = v9729;
    *(uint8_t*)0x7fff001fed99 = v9730;
    *(uint8_t*)0x7fff001fed97 = v9705;
    *(uint8_t*)0x7fff001fed96 = v9706;
    *(uint8_t*)0x7fff001fed95 = v9707;
    *(uint8_t*)0x7fff001fed94 = v9708;
    *(uint8_t*)0x7fff001fed93 = v9709;
    *(uint8_t*)0x7fff001fed92 = v9710;
    *(uint8_t*)0x7fff001fed91 = v9711;
    *(uint128_t*)0x7fff001fed90 = v10391;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t816;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v9754;
    *(uint8_t*)0x7fff001fedbe = v9755;
    *(uint8_t*)0x7fff001fedbd = v9756;
    *(uint8_t*)0x7fff001fedbc = v9757;
    *(uint8_t*)0x7fff001fedbb = v9758;
    *(uint8_t*)0x7fff001fedba = v9759;
    *(uint8_t*)0x7fff001fedb9 = v9760;
    *(uint8_t*)0x7fff001fedb7 = v9735;
    *(uint8_t*)0x7fff001fedb6 = v9736;
    *(uint8_t*)0x7fff001fedb5 = v9737;
    *(uint8_t*)0x7fff001fedb4 = v9738;
    *(uint8_t*)0x7fff001fedb3 = v9739;
    *(uint8_t*)0x7fff001fedb2 = v9740;
    *(uint8_t*)0x7fff001fedb1 = v9741;
    *(uint128_t*)0x7fff001fedb0 = v10468;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t817;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = v9795;
    *(uint8_t*)0x7fff001fedde = v9796;
    *(uint8_t*)0x7fff001feddd = v9797;
    *(uint8_t*)0x7fff001feddc = v9798;
    *(uint8_t*)0x7fff001feddb = v9799;
    *(uint8_t*)0x7fff001fedda = v9800;
    *(uint8_t*)0x7fff001fedd9 = v9801;
    *(uint8_t*)0x7fff001fedd7 = v9784;
    *(uint8_t*)0x7fff001fedd6 = v9785;
    *(uint8_t*)0x7fff001fedd5 = v9786;
    *(uint8_t*)0x7fff001fedd4 = v9787;
    *(uint8_t*)0x7fff001fedd3 = v9788;
    *(uint8_t*)0x7fff001fedd2 = v9789;
    *(uint8_t*)0x7fff001fedd1 = v9790;
    *(uint128_t*)0x7fff001fedd0 = v10545;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t818;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v9901;
    *(uint8_t*)0x7fff001fee1e = v9902;
    *(uint8_t*)0x7fff001fee1d = v9903;
    *(uint8_t*)0x7fff001fee1c = v9904;
    *(uint8_t*)0x7fff001fee1b = v9905;
    *(uint8_t*)0x7fff001fee1a = v9906;
    *(uint8_t*)0x7fff001fee19 = v9907;
    *(uint8_t*)0x7fff001fee17 = v9863;
    *(uint8_t*)0x7fff001fee16 = v9864;
    *(uint8_t*)0x7fff001fee15 = v9865;
    *(uint8_t*)0x7fff001fee14 = v9866;
    *(uint8_t*)0x7fff001fee13 = v9867;
    *(uint8_t*)0x7fff001fee12 = v9868;
    *(uint8_t*)0x7fff001fee11 = v9869;
    *(uint128_t*)0x7fff001fee10 = v10698;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee40 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;
    *(bytes<0>*)<sym> = 0xffffffffffffff40;
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t819;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v10091;
    *(uint8_t*)0x7fff001fee7e = v10092;
    *(uint8_t*)0x7fff001fee7d = v10093;
    *(uint8_t*)0x7fff001fee7c = v10094;
    *(uint8_t*)0x7fff001fee7b = v10095;
    *(uint8_t*)0x7fff001fee7a = v10096;
    *(uint8_t*)0x7fff001fee79 = v10097;
    *(uint8_t*)0x7fff001fee77 = v10080;
    *(uint8_t*)0x7fff001fee76 = v10081;
    *(uint8_t*)0x7fff001fee75 = v10082;
    *(uint8_t*)0x7fff001fee74 = v10083;
    *(uint8_t*)0x7fff001fee73 = v10084;
    *(uint8_t*)0x7fff001fee72 = v10085;
    *(uint8_t*)0x7fff001fee71 = v10086;
    *(uint128_t*)0x7fff001fee70 = v10927;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t820;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v10113;
    *(uint8_t*)0x7fff001fee8e = v10114;
    *(uint8_t*)0x7fff001fee8d = v10115;
    *(uint8_t*)0x7fff001fee8c = v10116;
    *(uint8_t*)0x7fff001fee8b = v10117;
    *(uint8_t*)0x7fff001fee8a = v10118;
    *(uint8_t*)0x7fff001fee89 = v10119;
    *(uint8_t*)0x7fff001fee87 = v10102;
    *(uint8_t*)0x7fff001fee86 = v10103;
    *(uint8_t*)0x7fff001fee85 = v10104;
    *(uint8_t*)0x7fff001fee84 = v10105;
    *(uint8_t*)0x7fff001fee83 = v10106;
    *(uint8_t*)0x7fff001fee82 = v10107;
    *(uint8_t*)0x7fff001fee81 = v10108;
    *(uint128_t*)0x7fff001fee80 = v10966;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t821;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = v10154;
    *(uint8_t*)0x7fff001feeae = v10155;
    *(uint8_t*)0x7fff001feead = v10156;
    *(uint8_t*)0x7fff001feeac = v10157;
    *(uint8_t*)0x7fff001feeab = v10158;
    *(uint8_t*)0x7fff001feeaa = v10159;
    *(uint8_t*)0x7fff001feea9 = v10160;
    *(uint8_t*)0x7fff001feea7 = v10135;
    *(uint8_t*)0x7fff001feea6 = v10136;
    *(uint8_t*)0x7fff001feea5 = v10137;
    *(uint8_t*)0x7fff001feea4 = v10138;
    *(uint8_t*)0x7fff001feea3 = v10139;
    *(uint8_t*)0x7fff001feea2 = v10140;
    *(uint8_t*)0x7fff001feea1 = v10141;
    *(uint128_t*)0x7fff001feea0 = v11043;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t822;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v10214;
    *(uint8_t*)0x7fff001feede = v10215;
    *(uint8_t*)0x7fff001feedd = v10216;
    *(uint8_t*)0x7fff001feedc = v10217;
    *(uint8_t*)0x7fff001feedb = v10218;
    *(uint8_t*)0x7fff001feeda = v10219;
    *(uint8_t*)0x7fff001feed9 = v10220;
    *(uint8_t*)0x7fff001feed7 = v10195;
    *(uint8_t*)0x7fff001feed6 = v10196;
    *(uint8_t*)0x7fff001feed5 = v10197;
    *(uint8_t*)0x7fff001feed4 = v10198;
    *(uint8_t*)0x7fff001feed3 = v10199;
    *(uint8_t*)0x7fff001feed2 = v10200;
    *(uint8_t*)0x7fff001feed1 = v10201;
    *(uint128_t*)0x7fff001feed0 = v11158;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t823;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v10244;
    *(uint8_t*)0x7fff001feeee = v10245;
    *(uint8_t*)0x7fff001feeed = v10246;
    *(uint8_t*)0x7fff001feeec = v10247;
    *(uint8_t*)0x7fff001feeeb = v10248;
    *(uint8_t*)0x7fff001feeea = v10249;
    *(uint8_t*)0x7fff001feee9 = v10250;
    *(uint8_t*)0x7fff001feee7 = v10225;
    *(uint8_t*)0x7fff001feee6 = v10226;
    *(uint8_t*)0x7fff001feee5 = v10227;
    *(uint8_t*)0x7fff001feee4 = v10228;
    *(uint8_t*)0x7fff001feee3 = v10229;
    *(uint8_t*)0x7fff001feee2 = v10230;
    *(uint8_t*)0x7fff001feee1 = v10231;
    *(uint128_t*)0x7fff001feee0 = v11197;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140165486: push rbp
    *(uint8_t*)0x7fff001fed87 = t794;
    *(uint8_t*)0x7fff001fed86 = t795;
    *(uint8_t*)0x7fff001fed85 = t796;
    *(uint8_t*)0x7fff001fed84 = t797;
    *(uint8_t*)0x7fff001fed83 = t798;
    *(uint8_t*)0x7fff001fed82 = t799;
    *(uint8_t*)0x7fff001fed81 = t800;
    *(uint64_t*)0x7fff001fed80 = v9653;

    // 0x14016549c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fed60 = v11395;

    // 0x1401654ad: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fed57 = t824;
    *(uint8_t*)0x7fff001fed56 = t825;
    *(uint8_t*)0x7fff001fed55 = t826;
    *(uint8_t*)0x7fff001fed54 = t827;
    *(uint8_t*)0x7fff001fed53 = t828;
    *(uint8_t*)0x7fff001fed52 = t829;
    *(uint8_t*)0x7fff001fed51 = t830;
    *(uint64_t*)0x7fff001fed50 = v11410;

    // 0x1401654c9: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fed6f = t831;
    *(uint8_t*)0x7fff001fed6e = t832;
    *(uint8_t*)0x7fff001fed6d = t833;
    *(uint8_t*)0x7fff001fed6c = t834;
    *(uint8_t*)0x7fff001fed6b = t835;
    *(uint8_t*)0x7fff001fed6a = t836;
    *(uint8_t*)0x7fff001fed69 = t837;
    *(uint64_t*)0x7fff001fed68 = v11427;

    // 0x1401654dd: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fed7f = t838;
    *(uint8_t*)0x7fff001fed7e = t839;
    *(uint8_t*)0x7fff001fed7d = t840;
    *(uint8_t*)0x7fff001fed7c = t841;
    *(uint8_t*)0x7fff001fed7b = t842;
    *(uint8_t*)0x7fff001fed7a = t843;
    *(uint8_t*)0x7fff001fed79 = t844;
    *(uint64_t*)0x7fff001fed78 = v11442;

    // 0x1401654e9: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fed77 = t845;
    *(uint8_t*)0x7fff001fed76 = t846;
    *(uint8_t*)0x7fff001fed75 = t847;
    *(uint8_t*)0x7fff001fed74 = t848;
    *(uint8_t*)0x7fff001fed73 = t849;
    *(uint8_t*)0x7fff001fed72 = t850;
    *(uint8_t*)0x7fff001fed71 = t851;
    *(uint64_t*)0x7fff001fed70 = v11455;

    // 0x14016550d: mov qword ptr [rax - 8], rsi
    *(uint8_t*)0x7fff001feff7 = t838;
    *(uint8_t*)0x7fff001feff6 = t839;
    *(uint8_t*)0x7fff001feff5 = t840;
    *(uint8_t*)0x7fff001feff4 = t841;
    *(uint8_t*)0x7fff001feff3 = t842;
    *(uint8_t*)0x7fff001feff2 = t843;
    *(uint8_t*)0x7fff001feff1 = t844;
    *(uint64_t*)0x7fff001feff0 = v11442;

    // 0x140165511: mov qword ptr [rax - 0x10], rdi
    *(uint8_t*)0x7fff001fefef = t852;
    *(uint8_t*)0x7fff001fefee = t853;
    *(uint8_t*)0x7fff001fefed = t854;
    *(uint8_t*)0x7fff001fefec = t855;
    *(uint8_t*)0x7fff001fefeb = t856;
    *(uint8_t*)0x7fff001fefea = t857;
    *(uint8_t*)0x7fff001fefe9 = t858;
    *(uint64_t*)0x7fff001fefe8 = v11408;

    // 0x140165515: mov qword ptr [rax - 0x18], r14
    *(uint8_t*)0x7fff001fefe7 = t859;
    *(uint8_t*)0x7fff001fefe6 = t860;
    *(uint8_t*)0x7fff001fefe5 = t861;
    *(uint8_t*)0x7fff001fefe4 = t862;
    *(uint8_t*)0x7fff001fefe3 = t863;
    *(uint8_t*)0x7fff001fefe2 = t864;
    *(uint8_t*)0x7fff001fefe1 = t865;
    *(uint64_t*)0x7fff001fefe0 = v11440;

    // 0x14016551d: mov qword ptr [rax - 0x20], rsi
    *(uint64_t*)0x7fff001fefd8 = v11509;

    // 0x140165521: mov qword ptr [rax - 0x28], rcx
    *(uint8_t*)0x7fff001fefd7 = t824;
    *(uint8_t*)0x7fff001fefd6 = t825;
    *(uint8_t*)0x7fff001fefd5 = t826;
    *(uint8_t*)0x7fff001fefd4 = t827;
    *(uint8_t*)0x7fff001fefd3 = t828;
    *(uint8_t*)0x7fff001fefd2 = t829;
    *(uint8_t*)0x7fff001fefd1 = t830;
    *(uint64_t*)0x7fff001fefd0 = v11410;

    // 0x140165525: mov qword ptr [rax - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t866;
    *(uint8_t*)0x7fff001fefce = t867;
    *(uint8_t*)0x7fff001fefcd = t868;
    *(uint8_t*)0x7fff001fefcc = t869;
    *(uint8_t*)0x7fff001fefcb = t870;
    *(uint8_t*)0x7fff001fefca = t871;
    *(uint8_t*)0x7fff001fefc9 = t872;
    *(uint64_t*)0x7fff001fefc8 = v11470;

    // 0x14016552d: mov qword ptr [rax - 0x38], rcx
    *(uint8_t*)0x7fff001fefc7 = t873;
    *(uint8_t*)0x7fff001fefc6 = t874;
    *(uint8_t*)0x7fff001fefc5 = t875;
    *(uint8_t*)0x7fff001fefc4 = t876;
    *(uint8_t*)0x7fff001fefc3 = t877;
    *(uint8_t*)0x7fff001fefc2 = t878;
    *(uint8_t*)0x7fff001fefc1 = t879;
    *(uint64_t*)0x7fff001fefc0 = v11544;

    // 0x14016553f: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14016554a: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fed60 = v11584;

    // 0x14016554e: mov qword ptr [rax - 0x40], r9
    *(uint8_t*)0x7fff001fefbf = t880;
    *(uint8_t*)0x7fff001fefbe = t881;
    *(uint8_t*)0x7fff001fefbd = t882;
    *(uint8_t*)0x7fff001fefbc = t883;
    *(uint8_t*)0x7fff001fefbb = t884;
    *(uint8_t*)0x7fff001fefba = t885;
    *(uint8_t*)0x7fff001fefb9 = t886;
    *(uint64_t*)0x7fff001fefb8 = v11468;

    // 0x14016555a: mov qword ptr [r15 + 0x373f55], rcx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v11582;

    // 0x14016556a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fed6f = t887;
    *(uint8_t*)0x7fff001fed6e = t888;
    *(uint8_t*)0x7fff001fed6d = t889;
    *(uint8_t*)0x7fff001fed6c = t890;
    *(uint8_t*)0x7fff001fed6b = t891;
    *(uint8_t*)0x7fff001fed6a = t892;
    *(uint8_t*)0x7fff001fed69 = t893;
    *(uint64_t*)0x7fff001fed68 = v11632;

    // 0x140165580: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fed70 = v11649;

    // 0x14016559f: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fed5f = t894;
    *(uint8_t*)0x7fff001fed5e = t895;
    *(uint8_t*)0x7fff001fed5d = t896;
    *(uint8_t*)0x7fff001fed5c = t897;
    *(uint8_t*)0x7fff001fed5b = t898;
    *(uint8_t*)0x7fff001fed5a = t899;
    *(uint8_t*)0x7fff001fed59 = t900;
    *(uint64_t*)0x7fff001fed58 = v11674;

    // 0x1401655b7: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fed7f = t901;
    *(uint8_t*)0x7fff001fed7e = t902;
    *(uint8_t*)0x7fff001fed7d = t903;
    *(uint8_t*)0x7fff001fed7c = t904;
    *(uint8_t*)0x7fff001fed7b = t905;
    *(uint8_t*)0x7fff001fed7a = t906;
    *(uint8_t*)0x7fff001fed79 = t907;
    *(uint64_t*)0x7fff001fed78 = v11695;

    // 0x1401655d2: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401655d9: test rbx, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401655f6: mov qword ptr [r13], r11
    *(uint64_t*)0x7fff001fed48 = v11747;

    // 0x1401655fd: mov dword ptr [rdx], r11d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140165607: mov qword ptr [rsi], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x17;
    *(uint8_t*)0x7fff001fed49 = 0xa4;
    *(uint64_t*)0x7fff001fed48 = v11779;

    // 0x14016560a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fed97 = t908;
    *(uint8_t*)0x7fff001fed96 = t909;
    *(uint8_t*)0x7fff001fed95 = t910;
    *(uint8_t*)0x7fff001fed94 = t911;
    *(uint8_t*)0x7fff001fed93 = t912;
    *(uint8_t*)0x7fff001fed92 = t913;
    *(uint8_t*)0x7fff001fed91 = t914;
    *(uint64_t*)0x7fff001fed90 = v11728;

    // 0x14016560e: mov qword ptr [r12 + 0x28], r8
    *(uint8_t*)0x7fff001fedbf = t915;
    *(uint8_t*)0x7fff001fedbe = t916;
    *(uint8_t*)0x7fff001fedbd = t917;
    *(uint8_t*)0x7fff001fedbc = t918;
    *(uint8_t*)0x7fff001fedbb = t919;
    *(uint8_t*)0x7fff001fedba = t920;
    *(uint8_t*)0x7fff001fedb9 = t921;
    *(uint64_t*)0x7fff001fedb8 = v11672;

    // 0x140165617: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001feddf = t922;
    *(uint8_t*)0x7fff001fedde = t923;
    *(uint8_t*)0x7fff001feddd = t924;
    *(uint8_t*)0x7fff001feddc = t925;
    *(uint8_t*)0x7fff001feddb = t926;
    *(uint8_t*)0x7fff001fedda = t927;
    *(uint8_t*)0x7fff001fedd9 = t928;
    *(uint64_t*)0x7fff001fedd8 = v11820;

    // 0x14016561c: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001fee17 = t929;
    *(uint8_t*)0x7fff001fee16 = t930;
    *(uint8_t*)0x7fff001fee15 = t931;
    *(uint8_t*)0x7fff001fee14 = t932;
    *(uint8_t*)0x7fff001fee13 = t933;
    *(uint8_t*)0x7fff001fee12 = t934;
    *(uint8_t*)0x7fff001fee11 = t935;
    *(uint64_t*)0x7fff001fee10 = v11689;

    // 0x14016562a: mov qword ptr [r12 + 0xa0], rax
    *(uint64_t*)0x7fff001fee30 = v11844;

    // 0x140165636: mov qword ptr [r12 + 0xe0], rax
    *(uint8_t*)0x7fff001fee77 = t936;
    *(uint8_t*)0x7fff001fee76 = t937;
    *(uint8_t*)0x7fff001fee75 = t938;
    *(uint8_t*)0x7fff001fee74 = t939;
    *(uint8_t*)0x7fff001fee73 = t940;
    *(uint8_t*)0x7fff001fee72 = t941;
    *(uint8_t*)0x7fff001fee71 = t942;
    *(uint64_t*)0x7fff001fee70 = v11863;

    // 0x140165642: mov qword ptr [r12 + 0xe8], rax
    *(uint64_t*)0x7fff001fee78 = v11876;

    // 0x14016564a: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fee8f = t943;
    *(uint8_t*)0x7fff001fee8e = t944;
    *(uint8_t*)0x7fff001fee8d = t945;
    *(uint8_t*)0x7fff001fee8c = t946;
    *(uint8_t*)0x7fff001fee8b = t947;
    *(uint8_t*)0x7fff001fee8a = t948;
    *(uint8_t*)0x7fff001fee89 = t949;
    *(uint64_t*)0x7fff001fee88 = v11693;

    // 0x140165652: mov qword ptr [r12 + 0x118], r11
    *(uint64_t*)0x7fff001feea8 = v11747;

    // 0x14016565e: mov qword ptr [r12 + 0x148], rax
    *(uint8_t*)0x7fff001feedf = t950;
    *(uint8_t*)0x7fff001feede = t951;
    *(uint8_t*)0x7fff001feedd = t952;
    *(uint8_t*)0x7fff001feedc = t953;
    *(uint8_t*)0x7fff001feedb = t954;
    *(uint8_t*)0x7fff001feeda = t955;
    *(uint8_t*)0x7fff001feed9 = t956;
    *(uint64_t*)0x7fff001feed8 = v11911;

    // 0x140165666: mov qword ptr [r12 + 0x168], r9
    *(uint64_t*)0x7fff001feef8 = v11710;

    // 0x141bc3747: mov qword ptr [r12 + 0x40], r10
    *(uint64_t*)0x7fff001fedd0 = v11975;

    // 0x141bc374c: mov qword ptr [r12 + 0x48], rbx
    *(uint8_t*)0x7fff001feddf = t957;
    *(uint8_t*)0x7fff001fedde = t958;
    *(uint8_t*)0x7fff001feddd = t959;
    *(uint8_t*)0x7fff001feddc = t960;
    *(uint8_t*)0x7fff001feddb = t961;
    *(uint8_t*)0x7fff001fedda = t962;
    *(uint8_t*)0x7fff001fedd9 = t963;
    *(uint64_t*)0x7fff001fedd8 = v11979;

    // 0x141bc3751: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001fee17 = t964;
    *(uint8_t*)0x7fff001fee16 = t965;
    *(uint8_t*)0x7fff001fee15 = t966;
    *(uint8_t*)0x7fff001fee14 = t967;
    *(uint8_t*)0x7fff001fee13 = t968;
    *(uint8_t*)0x7fff001fee12 = t969;
    *(uint8_t*)0x7fff001fee11 = t970;
    *(uint64_t*)0x7fff001fee10 = v11973;

    // 0x141bc3759: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fee78 = v11954;

    // 0x141bc3761: mov qword ptr [r12 + 0xf0], r11
    *(uint8_t*)0x7fff001fee87 = t971;
    *(uint8_t*)0x7fff001fee86 = t972;
    *(uint8_t*)0x7fff001fee85 = t973;
    *(uint8_t*)0x7fff001fee84 = t974;
    *(uint8_t*)0x7fff001fee83 = t975;
    *(uint8_t*)0x7fff001fee82 = t976;
    *(uint8_t*)0x7fff001fee81 = t977;
    *(uint64_t*)0x7fff001fee80 = v11977;

    // 0x141bc3769: mov qword ptr [r12 + 0x118], rdi
    *(uint8_t*)0x7fff001feeaf = t978;
    *(uint8_t*)0x7fff001feeae = t979;
    *(uint8_t*)0x7fff001feead = t980;
    *(uint8_t*)0x7fff001feeac = t981;
    *(uint8_t*)0x7fff001feeab = t982;
    *(uint8_t*)0x7fff001feeaa = t983;
    *(uint8_t*)0x7fff001feea9 = t984;
    *(uint64_t*)0x7fff001feea8 = v11969;

    // 0x141bc3771: mov qword ptr [r12 + 0x148], rsi
    *(uint8_t*)0x7fff001feedf = t985;
    *(uint8_t*)0x7fff001feede = t986;
    *(uint8_t*)0x7fff001feedd = t987;
    *(uint8_t*)0x7fff001feedc = t988;
    *(uint8_t*)0x7fff001feedb = t989;
    *(uint8_t*)0x7fff001feeda = t990;
    *(uint8_t*)0x7fff001feed9 = t991;
    *(uint64_t*)0x7fff001feed8 = v11967;

    // 0x141bc3779: mov qword ptr [r12 + 0x150], r8
    *(uint8_t*)0x7fff001feee7 = t992;
    *(uint8_t*)0x7fff001feee6 = t993;
    *(uint8_t*)0x7fff001feee5 = t994;
    *(uint8_t*)0x7fff001feee4 = t995;
    *(uint8_t*)0x7fff001feee3 = t996;
    *(uint8_t*)0x7fff001feee2 = t997;
    *(uint8_t*)0x7fff001feee1 = t998;
    *(uint64_t*)0x7fff001feee0 = v11971;

    // 0x141bc3781: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fef27 = t999;
    *(uint8_t*)0x7fff001fef26 = t1000;
    *(uint8_t*)0x7fff001fef25 = t1001;
    *(uint8_t*)0x7fff001fef24 = t1002;
    *(uint8_t*)0x7fff001fef23 = t1003;
    *(uint8_t*)0x7fff001fef22 = t1004;
    *(uint8_t*)0x7fff001fef21 = t1005;
    *(uint64_t*)0x7fff001fef20 = v11981;

    // 0x141bc379c: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fef30 = v12093;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v12115;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1006;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v12083;
    *(uint8_t*)0x7fff001fefd6 = v12084;
    *(uint8_t*)0x7fff001fefd5 = v12085;
    *(uint8_t*)0x7fff001fefd4 = v12086;
    *(uint8_t*)0x7fff001fefd3 = v12087;
    *(uint8_t*)0x7fff001fefd2 = v12088;
    *(uint8_t*)0x7fff001fefd1 = v12089;
    *(uint8_t*)0x7fff001fefcf = v12072;
    *(uint8_t*)0x7fff001fefce = v12073;
    *(uint8_t*)0x7fff001fefcd = v12074;
    *(uint8_t*)0x7fff001fefcc = v12075;
    *(uint8_t*)0x7fff001fefcb = v12076;
    *(uint8_t*)0x7fff001fefca = v12077;
    *(uint8_t*)0x7fff001fefc9 = v12078;
    *(uint128_t*)0x7fff001fefc8 = v12141;
    *(uint128_t*)0x7fff001fefa8 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1007;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v11201;
    *(uint8_t*)0x7fff001fef96 = v11202;
    *(uint8_t*)0x7fff001fef95 = v11203;
    *(uint8_t*)0x7fff001fef94 = v11204;
    *(uint8_t*)0x7fff001fef93 = v11205;
    *(uint8_t*)0x7fff001fef92 = v11206;
    *(uint8_t*)0x7fff001fef91 = v11207;
    *(uint8_t*)0x7fff001fef8f = v12061;
    *(uint8_t*)0x7fff001fef8e = v12062;
    *(uint8_t*)0x7fff001fef8d = v12063;
    *(uint8_t*)0x7fff001fef8c = v12064;
    *(uint8_t*)0x7fff001fef8b = v12065;
    *(uint8_t*)0x7fff001fef8a = v12066;
    *(uint8_t*)0x7fff001fef89 = v12067;
    *(uint128_t*)0x7fff001fef88 = v12262;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1008;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v12050;
    *(uint8_t*)0x7fff001fef86 = v12051;
    *(uint8_t*)0x7fff001fef85 = v12052;
    *(uint8_t*)0x7fff001fef84 = v12053;
    *(uint8_t*)0x7fff001fef83 = v12054;
    *(uint8_t*)0x7fff001fef82 = v12055;
    *(uint8_t*)0x7fff001fef81 = v12056;
    *(uint8_t*)0x7fff001fef7f = v11170;
    *(uint8_t*)0x7fff001fef7e = v11171;
    *(uint8_t*)0x7fff001fef7d = v11172;
    *(uint8_t*)0x7fff001fef7c = v11173;
    *(uint8_t*)0x7fff001fef7b = v11174;
    *(uint8_t*)0x7fff001fef7a = v11175;
    *(uint8_t*)0x7fff001fef79 = v11176;
    *(uint128_t*)0x7fff001fef78 = v12293;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1009;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v12039;
    *(uint8_t*)0x7fff001fef56 = v12040;
    *(uint8_t*)0x7fff001fef55 = v12041;
    *(uint8_t*)0x7fff001fef54 = v12042;
    *(uint8_t*)0x7fff001fef53 = v12043;
    *(uint8_t*)0x7fff001fef52 = v12044;
    *(uint8_t*)0x7fff001fef51 = v12045;
    *(uint8_t*)0x7fff001fef4f = v11055;
    *(uint8_t*)0x7fff001fef4e = v11056;
    *(uint8_t*)0x7fff001fef4d = v11057;
    *(uint8_t*)0x7fff001fef4c = v11058;
    *(uint8_t*)0x7fff001fef4b = v11059;
    *(uint8_t*)0x7fff001fef4a = v11060;
    *(uint8_t*)0x7fff001fef49 = v11061;
    *(uint128_t*)0x7fff001fef48 = v12384;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1010;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v11890;
    *(uint8_t*)0x7fff001fef36 = v11891;
    *(uint8_t*)0x7fff001fef35 = v11892;
    *(uint8_t*)0x7fff001fef34 = v11893;
    *(uint8_t*)0x7fff001fef33 = v11894;
    *(uint8_t*)0x7fff001fef32 = v11895;
    *(uint8_t*)0x7fff001fef31 = v11896;
    *(uint8_t*)0x7fff001fef2f = v12028;
    *(uint8_t*)0x7fff001fef2e = v12029;
    *(uint8_t*)0x7fff001fef2d = v12030;
    *(uint8_t*)0x7fff001fef2c = v12031;
    *(uint8_t*)0x7fff001fef2b = v12032;
    *(uint8_t*)0x7fff001fef2a = v12033;
    *(uint8_t*)0x7fff001fef29 = v12034;
    *(uint128_t*)0x7fff001fef28 = v12445;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1011;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef27 = v12017;
    *(uint8_t*)0x7fff001fef26 = v12018;
    *(uint8_t*)0x7fff001fef25 = v12019;
    *(uint8_t*)0x7fff001fef24 = v12020;
    *(uint8_t*)0x7fff001fef23 = v12021;
    *(uint8_t*)0x7fff001fef22 = v12022;
    *(uint8_t*)0x7fff001fef21 = v12023;
    *(uint8_t*)0x7fff001fef1f = v11866;
    *(uint8_t*)0x7fff001fef1e = v11867;
    *(uint8_t*)0x7fff001fef1d = v11868;
    *(uint8_t*)0x7fff001fef1c = v11869;
    *(uint8_t*)0x7fff001fef1b = v11870;
    *(uint8_t*)0x7fff001fef1a = v11871;
    *(uint8_t*)0x7fff001fef19 = v11872;
    *(uint128_t*)0x7fff001fef18 = v12476;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x140003dc30000000000000000;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1012;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v10702;
    *(uint8_t*)0x7fff001feec6 = v10703;
    *(uint8_t*)0x7fff001feec5 = v10704;
    *(uint8_t*)0x7fff001feec4 = v10705;
    *(uint8_t*)0x7fff001feec3 = v10706;
    *(uint8_t*)0x7fff001feec2 = v10707;
    *(uint8_t*)0x7fff001feec1 = v10708;
    *(uint8_t*)0x7fff001feebf = v12006;
    *(uint8_t*)0x7fff001feebe = v12007;
    *(uint8_t*)0x7fff001feebd = v12008;
    *(uint8_t*)0x7fff001feebc = v12009;
    *(uint8_t*)0x7fff001feebb = v12010;
    *(uint8_t*)0x7fff001feeba = v12011;
    *(uint8_t*)0x7fff001feeb9 = v12012;
    *(uint128_t*)0x7fff001feeb8 = v12657;
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1013;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee87 = v11995;
    *(uint8_t*)0x7fff001fee86 = v11996;
    *(uint8_t*)0x7fff001fee85 = v11997;
    *(uint8_t*)0x7fff001fee84 = v11998;
    *(uint8_t*)0x7fff001fee83 = v11999;
    *(uint8_t*)0x7fff001fee82 = v12000;
    *(uint8_t*)0x7fff001fee81 = v12001;
    *(uint8_t*)0x7fff001fee7f = v11984;
    *(uint8_t*)0x7fff001fee7e = v11985;
    *(uint8_t*)0x7fff001fee7d = v11986;
    *(uint8_t*)0x7fff001fee7c = v11987;
    *(uint8_t*)0x7fff001fee7b = v11988;
    *(uint8_t*)0x7fff001fee7a = v11989;
    *(uint8_t*)0x7fff001fee79 = v11990;
    *(uint128_t*)0x7fff001fee78 = v12778;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1014;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee67 = v11810;
    *(uint8_t*)0x7fff001fee66 = v11811;
    *(uint8_t*)0x7fff001fee65 = v11812;
    *(uint8_t*)0x7fff001fee64 = v11813;
    *(uint8_t*)0x7fff001fee63 = v11814;
    *(uint8_t*)0x7fff001fee62 = v11815;
    *(uint8_t*)0x7fff001fee61 = v11816;
    *(uint8_t*)0x7fff001fee5f = v10480;
    *(uint8_t*)0x7fff001fee5e = v10481;
    *(uint8_t*)0x7fff001fee5d = v10482;
    *(uint8_t*)0x7fff001fee5c = v10483;
    *(uint8_t*)0x7fff001fee5b = v10484;
    *(uint8_t*)0x7fff001fee5a = v10485;
    *(uint8_t*)0x7fff001fee59 = v10486;
    *(uint128_t*)0x7fff001fee58 = v12839;
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t1015;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee47 = v10395;
    *(uint8_t*)0x7fff001fee46 = v10396;
    *(uint8_t*)0x7fff001fee45 = v10397;
    *(uint8_t*)0x7fff001fee44 = v10398;
    *(uint8_t*)0x7fff001fee43 = v10399;
    *(uint8_t*)0x7fff001fee42 = v10400;
    *(uint8_t*)0x7fff001fee41 = v10401;
    *(uint8_t*)0x7fff001fee3f = v11799;
    *(uint8_t*)0x7fff001fee3e = v11800;
    *(uint8_t*)0x7fff001fee3d = v11801;
    *(uint8_t*)0x7fff001fee3c = v11802;
    *(uint8_t*)0x7fff001fee3b = v11803;
    *(uint8_t*)0x7fff001fee3a = v11804;
    *(uint8_t*)0x7fff001fee39 = v11805;
    *(uint128_t*)0x7fff001fee38 = v12900;

    // 0x14238f43c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t1016;
    *(uint8_t*)0x7fff001fef36 = t1017;
    *(uint8_t*)0x7fff001fef35 = t1018;
    *(uint8_t*)0x7fff001fef34 = t1019;
    *(uint8_t*)0x7fff001fef33 = t1020;
    *(uint8_t*)0x7fff001fef32 = t1021;
    *(uint8_t*)0x7fff001fef31 = t1022;
    *(uint64_t*)0x7fff001fef30 = v12951;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t1023;
    *(uint8_t*)0x7fff001fee4e = t1024;
    *(uint8_t*)0x7fff001fee4d = t1025;
    *(uint8_t*)0x7fff001fee4c = t1026;
    *(uint8_t*)0x7fff001fee4b = t1027;
    *(uint8_t*)0x7fff001fee4a = t1028;
    *(uint8_t*)0x7fff001fee49 = t1029;
    *(uint64_t*)0x7fff001fee48 = v12989;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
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
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t1030;
    *(uint8_t*)0x7fff001fee76 = t1031;
    *(uint8_t*)0x7fff001fee75 = t1032;
    *(uint8_t*)0x7fff001fee74 = t1033;
    *(uint8_t*)0x7fff001fee73 = t1034;
    *(uint8_t*)0x7fff001fee72 = t1035;
    *(uint8_t*)0x7fff001fee71 = t1036;
    *(uint64_t*)0x7fff001fee70 = v12995;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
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
    *(uint64_t*)0x7fff001fee88 = v12999;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1037;
    *(uint8_t*)0x7fff001fee96 = t1038;
    *(uint8_t*)0x7fff001fee95 = t1039;
    *(uint8_t*)0x7fff001fee94 = t1040;
    *(uint8_t*)0x7fff001fee93 = t1041;
    *(uint8_t*)0x7fff001fee92 = t1042;
    *(uint8_t*)0x7fff001fee91 = t1043;
    *(uint64_t*)0x7fff001fee90 = v13001;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t1044;
    *(uint8_t*)0x7fff001feece = t1045;
    *(uint8_t*)0x7fff001feecd = t1046;
    *(uint8_t*)0x7fff001feecc = t1047;
    *(uint8_t*)0x7fff001feecb = t1048;
    *(uint8_t*)0x7fff001feeca = t1049;
    *(uint8_t*)0x7fff001feec9 = t1050;
    *(uint64_t*)0x7fff001feec8 = v13009;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v13021;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v13264;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v13278;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v13312;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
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

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v13325;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1051;
    *(uint8_t*)0x7fff001fee26 = t1052;
    *(uint8_t*)0x7fff001fee25 = t1053;
    *(uint8_t*)0x7fff001fee24 = t1054;
    *(uint8_t*)0x7fff001fee23 = t1055;
    *(uint8_t*)0x7fff001fee22 = t1056;
    *(uint8_t*)0x7fff001fee21 = t1057;
    *(uint64_t*)0x7fff001fee20 = v13039;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v13387;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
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
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t1058;
    *(uint8_t*)0x7fff001fef2e = t1059;
    *(uint8_t*)0x7fff001fef2d = t1060;
    *(uint8_t*)0x7fff001fef2c = t1061;
    *(uint8_t*)0x7fff001fef2b = t1062;
    *(uint8_t*)0x7fff001fef2a = t1063;
    *(uint8_t*)0x7fff001fef29 = t1064;
    *(uint64_t*)0x7fff001fef28 = v13019;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v13403;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1065;
    *(uint8_t*)0x7fff001fef3e = t1066;
    *(uint8_t*)0x7fff001fef3d = t1067;
    *(uint8_t*)0x7fff001fef3c = t1068;
    *(uint8_t*)0x7fff001fef3b = t1069;
    *(uint8_t*)0x7fff001fef3a = t1070;
    *(uint8_t*)0x7fff001fef39 = t1071;
    *(uint64_t*)0x7fff001fef38 = v13023;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1072;
    *(uint8_t*)0x7fff001fef46 = t1073;
    *(uint8_t*)0x7fff001fef45 = t1074;
    *(uint8_t*)0x7fff001fef44 = t1075;
    *(uint8_t*)0x7fff001fef43 = t1076;
    *(uint8_t*)0x7fff001fef42 = t1077;
    *(uint8_t*)0x7fff001fef41 = t1078;
    *(uint64_t*)0x7fff001fef40 = v13025;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13027;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t1079;
    *(uint8_t*)0x7fff001fef66 = t1080;
    *(uint8_t*)0x7fff001fef65 = t1081;
    *(uint8_t*)0x7fff001fef64 = t1082;
    *(uint8_t*)0x7fff001fef63 = t1083;
    *(uint8_t*)0x7fff001fef62 = t1084;
    *(uint8_t*)0x7fff001fef61 = t1085;
    *(uint64_t*)0x7fff001fef60 = v13031;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v13033;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1086;
    *(uint8_t*)0x7fff001fef96 = t1087;
    *(uint8_t*)0x7fff001fef95 = t1088;
    *(uint8_t*)0x7fff001fef94 = t1089;
    *(uint8_t*)0x7fff001fef93 = t1090;
    *(uint8_t*)0x7fff001fef92 = t1091;
    *(uint8_t*)0x7fff001fef91 = t1092;
    *(uint64_t*)0x7fff001fef90 = v13400;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1093;
    *(uint8_t*)0x7fff001fef9e = t1094;
    *(uint8_t*)0x7fff001fef9d = t1095;
    *(uint8_t*)0x7fff001fef9c = t1096;
    *(uint8_t*)0x7fff001fef9b = t1097;
    *(uint8_t*)0x7fff001fef9a = t1098;
    *(uint8_t*)0x7fff001fef99 = t1099;
    *(uint64_t*)0x7fff001fef98 = v13041;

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
    *(uint64_t*)0x7fff001fefb0 = v13045;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043c365: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v13674;

    // 0x1411530ce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v13707;

    // 0x1411530df: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v13728;

    // 0x140e7fbce: push rbp
    *(uint8_t*)0x7fff001fee37 = t1079;
    *(uint8_t*)0x7fff001fee36 = t1080;
    *(uint8_t*)0x7fff001fee35 = t1081;
    *(uint8_t*)0x7fff001fee34 = t1082;
    *(uint8_t*)0x7fff001fee33 = t1083;
    *(uint8_t*)0x7fff001fee32 = t1084;
    *(uint8_t*)0x7fff001fee31 = t1085;
    *(uint64_t*)0x7fff001fee30 = v13031;

    // 0x140e7fbf1: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x7f;
    *(uint8_t*)0x7fff001fedec = 0xff;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x1f;
    *(uint8_t*)0x7fff001fede9 = 0xee;
    *(uint64_t*)0x7fff001fede8 = v13670;

    // 0x140e7fbff: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x927eb431096eacad;

    // 0x140e7fc13: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x927eb431096eacae;

    // 0x140e7fcdb: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v14047;

    // 0x140e7fd32: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbaad0a186b0ed352;

    // 0x140e7fd3d: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v14164;

    // 0x140e7fd4e: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14181;

    // 0x140e7fda0: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0xcb;
    *(uint8_t*)0x7fff001fedb6 = 0xa9;
    *(uint8_t*)0x7fff001fedb5 = 0xd2;
    *(uint8_t*)0x7fff001fedb4 = 0x49;
    *(uint8_t*)0x7fff001fedb3 = 0x89;
    *(uint8_t*)0x7fff001fedb2 = 0xd4;
    *(uint8_t*)0x7fff001fedb1 = 0x67;
    *(uint64_t*)0x7fff001fedb0 = v13793;

    // 0x140e7fdd1: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x84;
    *(uint8_t*)0x7fff001fed66 = 0xa3;
    *(uint8_t*)0x7fff001fed65 = 0xef;
    *(uint8_t*)0x7fff001fed64 = 0x8a;
    *(uint8_t*)0x7fff001fed63 = 0x18;
    *(uint8_t*)0x7fff001fed62 = 0x3f;
    *(uint8_t*)0x7fff001fed61 = 0x2a;
    *(uint64_t*)0x7fff001fed60 = v14328;

    // 0x140e7fddb: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13884;

    // 0x140e7fe14: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v14411;

    // 0x140e7fe2c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t1100;
    *(uint8_t*)0x7fff001fedd6 = t1101;
    *(uint8_t*)0x7fff001fedd5 = t1102;
    *(uint8_t*)0x7fff001fedd4 = t1103;
    *(uint8_t*)0x7fff001fedd3 = t1104;
    *(uint8_t*)0x7fff001fedd2 = t1105;
    *(uint8_t*)0x7fff001fedd1 = t1106;
    *(uint64_t*)0x7fff001fedd0 = v14446;

    // 0x140e7fe34: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v14459;

    // 0x140e7fe49: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t1107;
    *(uint8_t*)0x7fff001fee16 = t1108;
    *(uint8_t*)0x7fff001fee15 = t1109;
    *(uint8_t*)0x7fff001fee14 = t1110;
    *(uint8_t*)0x7fff001fee13 = t1111;
    *(uint8_t*)0x7fff001fee12 = t1112;
    *(uint8_t*)0x7fff001fee11 = t1113;
    *(uint64_t*)0x7fff001fee10 = v14480;

    // 0x140e7fe54: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t1114;
    *(uint8_t*)0x7fff001fedf6 = t1115;
    *(uint8_t*)0x7fff001fedf5 = t1116;
    *(uint8_t*)0x7fff001fedf4 = t1117;
    *(uint8_t*)0x7fff001fedf3 = t1118;
    *(uint8_t*)0x7fff001fedf2 = t1119;
    *(uint8_t*)0x7fff001fedf1 = t1120;
    *(uint64_t*)0x7fff001fedf0 = v14501;

    // 0x140e7fe58: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v14322;

    // 0x140e7fe63: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v14531;

    // 0x140e7fe6b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14546;

    // 0x140e7feaa: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7feee: cmp qword ptr [rbp - 8], r11
    *(bytes<0>*)<sym> = v14411;

    // 0x140e7fef6: cmp rdx, r11
    *(bytes<0>*)<sym> = v14570;

    // 0x140e7ff20: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x3e6c66c;

    // 0x140e7ff52: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7ff5e: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e7ff6a: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x364e532;

    // 0x140e7ffa7: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x55;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x4e;
    *(uint8_t*)0x7fff001fed74 = 0x53;
    *(uint8_t*)0x7fff001fed73 = 0x23;
    *(uint8_t*)0x7fff001fed72 = 0xe6;
    *(uint8_t*)0x7fff001fed71 = 0xc6;
    *(uint64_t*)0x7fff001fed70 = v15028;

    // 0x140e7ffed: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x52;
    *(uint8_t*)0x7fff001fed6e = 0xf8;
    *(uint8_t*)0x7fff001fed6d = 0x2f;
    *(uint8_t*)0x7fff001fed6c = 0x46;
    *(uint8_t*)0x7fff001fed6b = 0xc6;
    *(uint8_t*)0x7fff001fed6a = 0x13;
    *(uint8_t*)0x7fff001fed69 = 0xe7;
    *(uint64_t*)0x7fff001fed68 = v15136;

    // 0x140e800ec: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x14;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v15425;

    // 0x140e80122: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v15462;

    // 0x140e80132: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x1;
    *(uint8_t*)0x7fff001fed9e = 0x3e;
    *(uint8_t*)0x7fff001fed9d = 0x49;
    *(uint8_t*)0x7fff001fed9c = 0xf5;
    *(uint8_t*)0x7fff001fed9b = 0xd7;
    *(uint8_t*)0x7fff001fed9a = 0x6;
    *(uint8_t*)0x7fff001fed99 = 0x24;
    *(uint64_t*)0x7fff001fed98 = v15507;

    // 0x140e80144: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t1121;
    *(uint8_t*)0x7fff001fee2e = t1122;
    *(uint8_t*)0x7fff001fee2d = t1123;
    *(uint8_t*)0x7fff001fee2c = t1124;
    *(uint8_t*)0x7fff001fee2b = t1125;
    *(uint8_t*)0x7fff001fee2a = t1126;
    *(uint8_t*)0x7fff001fee29 = t1127;
    *(uint64_t*)0x7fff001fee28 = v15522;

    // 0x140e8014f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t1128;
    *(uint8_t*)0x7fff001feda6 = t1129;
    *(uint8_t*)0x7fff001feda5 = t1130;
    *(uint8_t*)0x7fff001feda4 = t1131;
    *(uint8_t*)0x7fff001feda3 = t1132;
    *(uint8_t*)0x7fff001feda2 = t1133;
    *(uint8_t*)0x7fff001feda1 = t1134;
    *(uint64_t*)0x7fff001feda0 = v15535;

    // 0x140e8015d: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t1135;
    *(uint8_t*)0x7fff001fed86 = t1136;
    *(uint8_t*)0x7fff001fed85 = t1137;
    *(uint8_t*)0x7fff001fed84 = t1138;
    *(uint8_t*)0x7fff001fed83 = t1139;
    *(uint8_t*)0x7fff001fed82 = t1140;
    *(uint8_t*)0x7fff001fed81 = t1141;
    *(uint64_t*)0x7fff001fed80 = v15548;

    // 0x140e80172: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v15563;

    // 0x140e80185: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v15580;

    // 0x140e8019c: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v15599;

    // 0x140e801a8: and ecx, ebx
    *(bytes<0>*)<sym> = t1142;

    // 0x140e801d9: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = t1143;
    *(uint8_t*)0x7fff001fee1e = t1144;
    *(uint8_t*)0x7fff001fee1d = t1145;
    *(uint8_t*)0x7fff001fee1c = t1146;
    *(uint8_t*)0x7fff001fee1b = t1147;
    *(uint8_t*)0x7fff001fee1a = t1148;
    *(uint8_t*)0x7fff001fee19 = t1149;
    *(uint64_t*)0x7fff001fee18 = v15675;

    // 0x140e80236: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t1150;
    *(uint8_t*)0x7fff001fee26 = t1151;
    *(uint8_t*)0x7fff001fee25 = t1152;
    *(uint8_t*)0x7fff001fee24 = t1153;
    *(uint8_t*)0x7fff001fee23 = t1154;
    *(uint8_t*)0x7fff001fee22 = t1155;
    *(uint8_t*)0x7fff001fee21 = t1156;
    *(uint64_t*)0x7fff001fee20 = v15624;

    // 0x140e80241: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = t1157;
    *(uint8_t*)0x7fff001fedf6 = t1158;
    *(uint8_t*)0x7fff001fedf5 = t1159;
    *(uint8_t*)0x7fff001fedf4 = t1160;
    *(uint8_t*)0x7fff001fedf3 = t1161;
    *(uint8_t*)0x7fff001fedf2 = t1162;
    *(uint8_t*)0x7fff001fedf1 = t1163;
    *(uint64_t*)0x7fff001fedf0 = v15836;

    // 0x140e80256: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t1164;
    *(uint8_t*)0x7fff001fedfe = t1165;
    *(uint8_t*)0x7fff001fedfd = t1166;
    *(uint8_t*)0x7fff001fedfc = t1167;
    *(uint8_t*)0x7fff001fedfb = t1154;
    *(uint8_t*)0x7fff001fedfa = t1155;
    *(uint8_t*)0x7fff001fedf9 = t1156;
    *(uint64_t*)0x7fff001fedf8 = v15881;

    // 0x140e80261: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t1168;
    *(uint8_t*)0x7fff001fee0e = t1169;
    *(uint8_t*)0x7fff001fee0d = t1170;
    *(uint8_t*)0x7fff001fee0c = t1171;
    *(uint8_t*)0x7fff001fee0b = t1172;
    *(uint8_t*)0x7fff001fee0a = t1173;
    *(uint8_t*)0x7fff001fee09 = t1174;
    *(uint64_t*)0x7fff001fee08 = v15903;

    // 0x140e8026b: or eax, edx
    *(bytes<0>*)<sym> = t1175;

    // 0x140e8026d: lea r13d, [rsi + rdx]
    *(bytes<0>*)<sym> = t1175;

    // 0x140e8027d: mov eax, edx
    *(bytes<0>*)<sym> = t1175;

    // 0x140e80282: and eax, r11d
    *(bytes<0>*)<sym> = t1176;

    // 0x140e80285: and ecx, r11d
    *(bytes<0>*)<sym> = t1177;

    // 0x140e8029c: mov r10d, edi
    *(bytes<0>*)<sym> = t1178;

    // 0x140e8029f: and r10d, r11d
    *(bytes<0>*)<sym> = t1179;

    // 0x140e802a2: lea r9d, [rdx + rdi]
    *(bytes<0>*)<sym> = t1178;

    // 0x140e802a6: or edi, edx
    *(bytes<0>*)<sym> = t1178;

    // 0x140e802ab: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e802b3: cmp r13d, ecx
    *(bytes<0>*)<sym> = t1180;

    // 0x140e802bf: and ecx, r11d
    *(bytes<0>*)<sym> = t1181;

    // 0x140e802c5: sub r9d, eax
    *(bytes<0>*)<sym> = t1182;

    // 0x140e802c8: and r11d, r9d
    *(bytes<0>*)<sym> = t1183;

    // 0x140e802e2: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e802fe: mov qword ptr [r12 + r14], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v16151;

    // 0x140e80305: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140e80315: cmp r11d, ecx
    *(bytes<0>*)<sym> = t1184;

    // 0x140e8032e: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t1185;
    *(uint8_t*)0x7fff001fee46 = t1186;
    *(uint8_t*)0x7fff001fee45 = t1187;
    *(uint8_t*)0x7fff001fee44 = t1188;
    *(uint8_t*)0x7fff001fee43 = t1189;
    *(uint8_t*)0x7fff001fee42 = t1190;
    *(uint8_t*)0x7fff001fee41 = t1191;
    *(uint64_t*)0x7fff001fee40 = v16205;

    // 0x140e80336: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1192;
    *(uint8_t*)0x7fff001fee4e = t1193;
    *(uint8_t*)0x7fff001fee4d = t1194;
    *(uint8_t*)0x7fff001fee4c = t1195;
    *(uint8_t*)0x7fff001fee4b = t1196;
    *(uint8_t*)0x7fff001fee4a = t1197;
    *(uint8_t*)0x7fff001fee49 = t1198;
    *(uint64_t*)0x7fff001fee48 = v16220;

    // 0x140e8033f: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t1199;
    *(uint8_t*)0x7fff001fee76 = t1200;
    *(uint8_t*)0x7fff001fee75 = t1201;
    *(uint8_t*)0x7fff001fee74 = t1202;
    *(uint8_t*)0x7fff001fee73 = t1203;
    *(uint8_t*)0x7fff001fee72 = t1204;
    *(uint8_t*)0x7fff001fee71 = t1205;
    *(uint64_t*)0x7fff001fee70 = v16233;

    // 0x140e80347: add edi, eax
    *(bytes<0>*)<sym> = t1206;

    // 0x140e80349: neg edi
    *(bytes<0>*)<sym> = t1207;

    // 0x140e8034b: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t1208;

    // 0x140e80372: movzx ecx, sil
    *(bytes<0>*)<sym> = t1209;
    *(bytes<0>*)<sym> = t1210;

    // 0x140e8038f: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t1211;
    *(uint8_t*)0x7fff001feece = t1212;
    *(uint8_t*)0x7fff001feecd = t1213;
    *(uint8_t*)0x7fff001feecc = t1214;
    *(uint8_t*)0x7fff001feecb = t1215;
    *(uint8_t*)0x7fff001feeca = t1216;
    *(uint8_t*)0x7fff001feec9 = t1217;
    *(uint64_t*)0x7fff001feec8 = v16364;

    // 0x140e803a8: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t1218;
    *(uint8_t*)0x7fff001fef2e = t1219;
    *(uint8_t*)0x7fff001fef2d = t1220;
    *(uint8_t*)0x7fff001fef2c = t1221;
    *(uint8_t*)0x7fff001fef2b = t1222;
    *(uint8_t*)0x7fff001fef2a = t1223;
    *(uint8_t*)0x7fff001fef29 = t1224;
    *(uint64_t*)0x7fff001fef28 = v16397;

    // 0x140e803fc: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t1225;
    *(uint8_t*)0x7fff001fef36 = t1226;
    *(uint8_t*)0x7fff001fef35 = t1227;
    *(uint8_t*)0x7fff001fef34 = t1228;
    *(uint8_t*)0x7fff001fef33 = t1229;
    *(uint8_t*)0x7fff001fef32 = t1230;
    *(uint8_t*)0x7fff001fef31 = t1231;
    *(uint64_t*)0x7fff001fef30 = v16474;

    // 0x140e80418: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t1232;
    *(uint8_t*)0x7fff001fef66 = t1233;
    *(uint8_t*)0x7fff001fef65 = t1234;
    *(uint8_t*)0x7fff001fef64 = t1235;
    *(uint8_t*)0x7fff001fef63 = t1236;
    *(uint8_t*)0x7fff001fef62 = t1237;
    *(uint8_t*)0x7fff001fef61 = t1238;
    *(uint64_t*)0x7fff001fef60 = v16509;

    // 0x140e80435: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1239;
    *(uint8_t*)0x7fff001fef96 = t1240;
    *(uint8_t*)0x7fff001fef95 = t1241;
    *(uint8_t*)0x7fff001fef94 = t1242;
    *(uint8_t*)0x7fff001fef93 = t1243;
    *(uint8_t*)0x7fff001fef92 = t1244;
    *(uint8_t*)0x7fff001fef91 = t1245;
    *(uint64_t*)0x7fff001fef90 = v16544;

    // 0x140e80452: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v16579;

    // 0x140e80493: mov qword ptr [r12 + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = t1246;
    *(uint8_t*)0x7fff001fefde = t1247;
    *(uint8_t*)0x7fff001fefdd = t1248;
    *(uint8_t*)0x7fff001fefdc = t1249;
    *(uint8_t*)0x7fff001fefdb = t1250;
    *(uint8_t*)0x7fff001fefda = t1251;
    *(uint8_t*)0x7fff001fefd9 = t1252;
    *(uint64_t*)0x7fff001fefd8 = v16644;

    // 0x140483c56: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x3c;
    *(uint64_t*)0x7fff001fee38 = 0x140483c5b;

    // 0x140483c63: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x3c;
    *(uint64_t*)0x7fff001feff8 = 0x140483c67;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1253;
    *(uint8_t*)0x7fff001feff6 = t1254;
    *(uint8_t*)0x7fff001feff5 = t1255;
    *(uint8_t*)0x7fff001feff4 = t1256;
    *(uint8_t*)0x7fff001feff3 = t1257;
    *(uint8_t*)0x7fff001feff2 = t1258;
    *(uint8_t*)0x7fff001feff1 = t1259;
    *(uint64_t*)0x7fff001feff0 = v16769;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1260;
    *(uint8_t*)0x7fff001fefee = t1261;
    *(uint8_t*)0x7fff001fefed = t1262;
    *(uint8_t*)0x7fff001fefec = t1263;
    *(uint8_t*)0x7fff001fefeb = t1264;
    *(uint8_t*)0x7fff001fefea = t1265;
    *(uint8_t*)0x7fff001fefe9 = t1266;
    *(uint64_t*)0x7fff001fefe8 = v16777;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1267;
    *(uint8_t*)0x7fff001fefe6 = t1268;
    *(uint8_t*)0x7fff001fefe5 = t1269;
    *(uint8_t*)0x7fff001fefe4 = t1270;
    *(uint8_t*)0x7fff001fefe3 = t1271;
    *(uint8_t*)0x7fff001fefe2 = t1272;
    *(uint8_t*)0x7fff001fefe1 = t1273;
    *(uint64_t*)0x7fff001fefe0 = v16809;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1274;
    *(uint8_t*)0x7fff001fefde = t1275;
    *(uint8_t*)0x7fff001fefdd = t1276;
    *(uint8_t*)0x7fff001fefdc = t1277;
    *(uint8_t*)0x7fff001fefdb = t1278;
    *(uint8_t*)0x7fff001fefda = t1279;
    *(uint8_t*)0x7fff001fefd9 = t1280;
    *(uint64_t*)0x7fff001fefd8 = v16807;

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
    *(uint8_t*)0x0 = t1281;
    *(uint8_t*)0x0 = t1281;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1282;
    *(uint8_t*)0x0 = t1282;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1283;
    *(uint8_t*)0x0 = t1283;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1284;
    *(uint8_t*)0x0 = t1284;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1285;
    *(uint8_t*)0x0 = t1285;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1286;
    *(uint8_t*)0x0 = t1286;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1287;
    *(uint8_t*)0x0 = t1287;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1288;
    *(uint8_t*)0x0 = t1288;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1289;
    *(uint8_t*)0x0 = t1289;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1290;
    *(uint8_t*)0x0 = t1290;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1291;
    *(uint8_t*)0x0 = t1291;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1292;
    *(uint8_t*)0x0 = t1292;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1293;
    *(uint8_t*)0x0 = t1293;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1294;
    *(uint8_t*)0x0 = t1294;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1295;
    *(uint8_t*)0x0 = t1295;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1296;
    *(uint8_t*)0x0 = t1296;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1297;
    *(uint8_t*)0x0 = t1297;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1298;
    *(uint8_t*)0x0 = t1298;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1299;
    *(uint8_t*)0x0 = t1299;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1300;
    *(uint8_t*)0x0 = t1300;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1301;
    *(uint8_t*)0x0 = t1301;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1302;
    *(uint8_t*)0x0 = t1302;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1303;
    *(uint8_t*)0x0 = t1303;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1304;
    *(uint8_t*)0x0 = t1304;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1305;
    *(uint8_t*)0x0 = t1305;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1306;
    *(uint8_t*)0x0 = t1306;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1307;
    *(uint8_t*)0x0 = t1307;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1308;
    *(uint8_t*)0x0 = t1308;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1309;
    *(uint8_t*)0x0 = t1309;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1310;
    *(uint8_t*)0x0 = t1310;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1311;
    *(uint8_t*)0x0 = t1311;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1312;
    *(uint8_t*)0x0 = t1312;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1313;
    *(uint8_t*)0x0 = t1313;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1314;
    *(uint8_t*)0x0 = t1314;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1315;
    *(uint8_t*)0x0 = t1315;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1316;
    *(uint8_t*)0x0 = t1316;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1317;
    *(uint8_t*)0x0 = t1317;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1318;
    *(uint8_t*)0x0 = t1318;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1319;
    *(uint8_t*)0x0 = t1319;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1320;
    *(uint8_t*)0x0 = t1320;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1321;
    *(uint8_t*)0x0 = t1321;
```
