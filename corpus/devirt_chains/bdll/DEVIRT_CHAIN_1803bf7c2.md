# Devirtualized pseudocode — chain bdll_1803bf7c2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bf7c2` |
| seed | `0x416201438b777231` |
| insns_emulated | `4000` |
| expected_insns | `2040` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1806f83cd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3539 |
| raw mem_writes | 4185 |
| stmts after lifting | 7724 |
| constant-only writes before fold | 5015 |
| constant-only writes after fold  | 5015 |
| byte-stores coalesced | 413 |
| stmts killed by DCE | 3997 |
| CSE duplicate RHS avoided | 42 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xfd0a124aa84650e0
   rdx = 0x7159afdf8ce3f501
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fed28
   rip = 0x1806f83d7
```

## CSE common sub-expressions

```
    t1 = (v8267 - v8252)
    t2 = (v8279 - v8265)
    t3 = (v9149 ^ v9145)
    t4 = (v9151 * v9145)
    t5 = (v9162 >> 0x3c)
    t6 = (v9171 >> 0x20)
    t7 = (v9173 >> (zext<64>(extract<7:0>(v9164)) & 0x3f))
    t8 = (v9180 ^ v9158)
    t9 = (v9196 ^ v9194)
   t10 = (v9198 * v9194)
   t11 = (v9209 >> 0x3c)
   t12 = (v9218 >> 0x20)
   t13 = (v9220 >> (zext<64>(extract<7:0>(v9211)) & 0x3f))
   t14 = (v9187 * v9145)
   t15 = (v9227 ^ v9205)
   t16 = (v9238 * v9194)
   t17 = (v9234 ^ v9245)
   t18 = (v9258 ^ v9256)
   t19 = (v9260 * v9256)
   t20 = (v9271 >> 0x3c)
   t21 = (v9280 >> 0x20)
   t22 = (v9282 >> (zext<64>(extract<7:0>(v9273)) & 0x3f))
   t23 = (v9296 ^ v9249)
   t24 = (v9289 ^ v9267)
   t25 = (v9305 * v9256)
   t26 = (v9312 ^ v9245)
   t27 = (v9323 ^ v9316)
   t28 = (v9325 | v9298)
   t29 = (v9341 ^ v9339)
   t30 = (v9343 * v9339)
   t31 = (v9354 >> 0x3c)
   t32 = (v9363 >> 0x20)
   t33 = (v9365 >> (zext<64>(extract<7:0>(v9356)) & 0x3f))
   t34 = (v9372 ^ v9350)
   t35 = (v9379 * v9339)
   t36 = (v9386 ^ v9245)
   t37 = (v9397 ^ v9390)
   t38 = (v9399 | v9332)
   t39 = concat(0x0, ((v9464 == 1) ? 0x1 : 0x0))
   t40 = (v9470 ^ v9468)
   t41 = (v9472 * v9468)
   t42 = (v9483 >> 0x3c)
   t43 = (v9492 >> 0x20)
   t44 = (v9494 >> (zext<64>(extract<7:0>(v9485)) & 0x3f))
   t45 = (v9501 ^ v9479)
   t46 = (v9508 * v9468)
   t47 = (v9515 ^ v9245)
   t48 = (v9554 + v9519)
   t49 = (v9556 + v9546)
   t50 = (v10110 - v10101)
   t51 = (v10120 + v10112)
   t52 = (v10132 + v10196)
   t53 = zext<?>(v10473)
   t54 = zext<?>(v10478)
   t55 = zext<?>(v10501)
   t56 = zext<?>(v10509)
   t57 = zext<?>(v10512)
   t58 = zext<?>(v10523)
   t59 = zext<?>(v10536)
   t60 = zext<?>(v10564)
   t61 = zext<?>(v10572)
   t62 = zext<?>(v10582)
   t63 = (v10471 >> 0x1a)
   t64 = zext<?>(v10607)
   t65 = -(v3443)
   t66 = zext<?>(v10762)
   t67 = zext<?>(v10765)
   t68 = zext<?>(v10780)
   t69 = zext<?>(v10788)
   t70 = zext<?>(v10803)
   t71 = zext<?>(v10811)
   t72 = (v10819 >> 0x1a)
   t73 = zext<?>(v10830)
   t74 = zext<?>(v10833)
   t75 = zext<?>(v10850)
   t76 = concat(0x0, (((~(v10867) & ~(v10871)) == 1) ? 0x1 : 0x0))
   t77 = zext<?>(v10886)
   t78 = zext<?>(v10902)
   t79 = zext<?>(v10913)
   t80 = zext<?>(v10921)
   t81 = concat(0x0, (((~(v10971) & ~(v10975)) == 1) ? 0x1 : 0x0))
   t82 = concat(0x0, (((~(v10990) & ~(v10994)) == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v10998)
   t84 = zext<?>(v11009)
   t85 = zext<?>(v11024)
   t86 = zext<?>(v11038)
   t87 = zext<?>(v11049)
   t88 = zext<?>(v11057)
   t89 = concat(0x0, (((~(v11074) & ~(v11078)) == 1) ? 0x1 : 0x0))
   t90 = zext<?>(v11082)
   t91 = zext<?>(v11091)
   t92 = zext<?>(v11100)
   t93 = (v11092 << 0x1a)
   t94 = (v10812 | v11108)
   t95 = (v11131 >> 0x34)
   t96 = zext<?>(v11140)
   t97 = (v11161 >> 0x34)
   t98 = zext<?>(v11183)
   t99 = concat(0x0, (((~(v11202) & ~(v11206)) == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, ((v11222 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v11226)
  t102 = zext<?>(v11234)
  t103 = concat(0x0, ((v11254 == 1) ? 0x1 : 0x0))
  t104 = zext<?>(v11258)
  t105 = concat(0x0, (((~(v11275) & ~(v11279)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v11283)
  t107 = concat(0x0, (((~(v11300) & ~(v11304)) == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v11308)
  t109 = zext<?>(v11317)
  t110 = concat(0x0, ((v11338 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v11342)
  t112 = zext<?>(v11350)
  t113 = concat(0x0, (((~(v11367) & ~(v11371)) == 1) ? 0x1 : 0x0))
  t114 = concat(0x0, ((v11404 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v11408)
  t116 = zext<?>(v11416)
  t117 = zext<?>(v11424)
  t118 = zext<?>(v11433)
  t119 = zext<?>(v11442)
  t120 = zext<?>(v11451)
  t121 = zext<?>(v11460)
  t122 = zext<?>(v11469)
  t123 = (v11478 & v11115)
  t124 = (v11470 << 0x34)
  t125 = (v11480 - v11494)
  t126 = (v11496 - v11504)
  t127 = (v11506 + v11487)
  t128 = (v11494 + v11528)
  t129 = -(v11528)
  t130 = -(v11570)
  t131 = (v11580 + v11570)
  t132 = (v11586 - v11584)
  t133 = (v11570 - v11600)
  t134 = (v11616 - v11584)
  t135 = (v11584 + v11596)
  t136 = (v11626 - v11596)
  t137 = (v11596 + v11580)
  t138 = -(v11670)
  t139 = (v11708 + v11712)
  t140 = (v11722 + v11702)
  t141 = (v11734 - v11736)
  t142 = -(v11736)
  t143 = (v11824 - v11712)
  t144 = (v11855 + v11712)
  t145 = concat(extract<63:8>(v12206), 0x0)
  t146 = concat(extract<63:8>(v11690), 0x1)
  t147 = (v12483 + v3534)
  t148 = (v12495 + v12477)
  t149 = -(v12518)
  t150 = -(v12998)
  t151 = (v13409 + v9519)
  t152 = (v13818 * v13816)
  t153 = (v13824 >> 0x20)
  t154 = (v13833 >> 0x3c)
  t155 = (v13826 >> (zext<64>(extract<7:0>(v13835)) & 0x3f))
  t156 = (v13842 ^ v13820)
  t157 = (v13849 * v13816)
  t158 = (v13856 ^ v13814)
  t159 = (v13869 * v13860)
  t160 = (v13875 ^ v13871)
  t161 = zext<?>(v15633)
  t162 = zext<?>(v15636)
  t163 = zext<?>(v15653)
  t164 = zext<?>(v15656)
  t165 = (v15664 >> 0x15)
  t166 = zext<?>(v15673)
  t167 = zext<?>(v15676)
  t168 = zext<?>(v15701)
  t169 = zext<?>(v15704)
  t170 = (v15705 << 0x15)
  t171 = (v15657 | v15715)
  t172 = zext<?>(v15729)
  t173 = (v15737 >> 0x2a)
  t174 = zext<?>(v15746)
  t175 = zext<?>(v15749)
  t176 = zext<?>(v15765)
  t177 = zext<?>(v15768)
  t178 = (v15769 << 0x2a)
  t179 = (v15722 & v15786)
  t180 = (v15788 | v15779)
  t181 = zext<?>(v15802)
  t182 = (v15810 >> 0x3f)
  t183 = concat(extract<63:8>(v15803), (((~(v15821) & ~(v15825)) == 1) ? 0x1 : 0x0))
  t184 = ((extract<0:0>((v15795 >> 0x3f)) == 0) ? v15795 : (v15795 & (v15795 - 0x8000000000000000)))
  t185 = (v15830 + v15259)
  t186 = concat(extract<63:8>(v15803), ((((~(v15821) & ~(v15825)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v15812)))
  t187 = zext<?>(v15848)
  t188 = (v15849 << 0x3f)
  t189 = (v15832 + v15851)
  t190 = (v15858 - v15564)
  t191 = zext<?>(v15927)
  t192 = zext<?>(v15963)
  t193 = zext<?>(v15979)
  t194 = (v15980 << 0x15)
  t195 = (v15964 | v15990)
  t196 = zext<?>(v16004)
  t197 = zext<?>(v16020)
  t198 = (v16021 << 0x2a)
  t199 = (v15997 & v16038)
  t200 = (v16040 | v16031)
  t201 = zext<?>(v16054)
  t202 = concat(extract<63:8>(v15750), (((~(v16064) & ~(v16068)) == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v15750), ((((~(v16064) & ~(v16068)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v15812)))
  t204 = ((extract<0:0>((v16047 >> 0x3f)) == 0) ? v16047 : (v16047 & (v16047 - 0x8000000000000000)))
  t205 = (v16094 + v16082)
  t206 = zext<?>(v16111)
  t207 = (v16112 << 0x3f)
  t208 = (v16102 + v16114)
  t209 = zext<?>(v16229)
  t210 = zext<?>(v16232)
  t211 = (v16240 >> 0x15)
  t212 = concat(0x0, ((v16258 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v16266)
  t214 = (v16275 << 0x15)
  t215 = (v16233 | v16277)
  t216 = (v16291 >> 0x2a)
  t217 = concat(0x0, ((v16312 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v16316)
  t219 = zext<?>(v16324)
  t220 = zext<?>(v16333)
  t221 = (v16325 << 0x2a)
  t222 = (v16284 & v16038)
  t223 = (v16348 | v16341)
  t224 = (v16227 >> 0x3f)
  t225 = concat(extract<63:8>(v16334), ((v16374 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, (((v16258 == 1) ? 0x1 : 0x0) & ((v16374 == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, ((((v16258 == 1) ? 0x1 : 0x0) & ((v16374 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v16362)))
  t228 = zext<?>(v16393)
  t229 = (v16394 << 0x3f)
  t230 = ((extract<0:0>((v16355 >> 0x3f)) == 0) ? v16355 : (v16355 & (v16355 - 0x8000000000000000)))
  t231 = (v16404 | v16396)
  t232 = (v17273 + v16406)
  t233 = (v15549 - v16406)
  t234 = (v17281 + v17291)
  t235 = (v17748 ^ v17744)
  t236 = (v17750 * v17744)
  t237 = (v17761 >> 0x3c)
  t238 = (v17770 >> 0x20)
  t239 = (v17772 >> (zext<64>(extract<7:0>(v17763)) & 0x3f))
  t240 = (v17779 ^ v17757)
  t241 = (v17795 ^ v17793)
  t242 = (v17797 * v17793)
  t243 = (v17808 >> 0x3c)
  t244 = (v17817 >> 0x20)
  t245 = (v17819 >> (zext<64>(extract<7:0>(v17810)) & 0x3f))
  t246 = (v17786 * v17744)
  t247 = (v17826 ^ v17804)
  t248 = (v17837 * v17793)
  t249 = (v17833 ^ v17844)
  t250 = (v17857 ^ v17855)
  t251 = (v17859 * v17855)
  t252 = (v17870 >> 0x3c)
  t253 = (v17879 >> 0x20)
  t254 = (v17881 >> (zext<64>(extract<7:0>(v17872)) & 0x3f))
  t255 = (v17895 ^ v17848)
  t256 = (v17888 ^ v17866)
  t257 = (v17904 * v17855)
  t258 = (v17911 ^ v17844)
  t259 = (v17922 ^ v17915)
  t260 = (v17924 | v17897)
  t261 = concat(0x0, ((v18012 == 1) ? 0x1 : 0x0))
  t262 = (v18018 ^ v18016)
  t263 = (v18020 * v18016)
  t264 = (v18031 >> 0x3c)
  t265 = (v18040 >> 0x20)
  t266 = (v18042 >> (zext<64>(extract<7:0>(v18033)) & 0x3f))
  t267 = (v18049 ^ v18027)
  t268 = (v18056 * v18016)
  t269 = (v18063 ^ v17844)
  t270 = concat(0x0, ((v18096 == 1) ? 0x1 : 0x0))
  t271 = (v18104 ^ v18102)
  t272 = (v18106 * v18102)
  t273 = (v18117 >> 0x3c)
  t274 = (v18126 >> 0x20)
  t275 = (v18128 >> (zext<64>(extract<7:0>(v18119)) & 0x3f))
  t276 = (v18135 ^ v18113)
  t277 = (v18162 * v18102)
  t278 = (v18169 ^ v17844)
  t279 = (v17985 + v18173)
  t280 = (v18201 + v18193)
  t281 = (v18227 ^ v18223)
  t282 = (v18229 * v18223)
  t283 = (v18240 >> 0x3c)
  t284 = (v18249 >> 0x20)
  t285 = (v18251 >> (zext<64>(extract<7:0>(v18242)) & 0x3f))
  t286 = (v18258 ^ v18236)
  t287 = (v18274 ^ v18272)
  t288 = (v18276 * v18272)
  t289 = (v18287 >> 0x3c)
  t290 = (v18296 >> 0x20)
  t291 = (v18298 >> (zext<64>(extract<7:0>(v18289)) & 0x3f))
  t292 = (v18265 * v18223)
  t293 = (v18305 ^ v18283)
  t294 = (v18316 * v18272)
  t295 = (v18312 ^ v18323)
  t296 = (v18336 ^ v18334)
  t297 = (v18338 * v18334)
  t298 = (v18349 >> 0x3c)
  t299 = (v18358 >> 0x20)
  t300 = (v18360 >> (zext<64>(extract<7:0>(v18351)) & 0x3f))
  t301 = (v18374 ^ v18327)
  t302 = (v18367 ^ v18345)
  t303 = (v18383 * v18334)
  t304 = (v18390 ^ v18323)
  t305 = (v18401 ^ v18394)
  t306 = (v18403 | v18376)
  t307 = concat(extract<63:8>(v18456), ((v18461 == 1) ? 0x1 : 0x0))
  t308 = (v18467 ^ v18465)
  t309 = (v18469 * v18465)
  t310 = (v18480 >> 0x3c)
  t311 = (v18489 >> 0x20)
  t312 = (v18491 >> (zext<64>(extract<7:0>(v18482)) & 0x3f))
  t313 = (v18498 ^ v18476)
  t314 = (v18505 * v18465)
  t315 = concat(extract<63:8>(v18456), 0x0)
  t316 = (v18512 ^ v18323)
  t317 = concat(0x0, ((v18545 == 1) ? 0x1 : 0x0))
  t318 = (v18225 ^ v18555)
  t319 = (v18557 * v18555)
  t320 = (v18568 >> 0x3c)
  t321 = (v18577 >> 0x20)
  t322 = (v18579 >> (zext<64>(extract<7:0>(v18570)) & 0x3f))
  t323 = (v18586 ^ v18564)
  t324 = (v18615 * v18555)
  t325 = (v18622 ^ v18323)
  t326 = (v18626 - v18633)
  t327 = (v18645 - v17955)
  t328 = (v18669 + v18661)
  t329 = (v19206 - v19198)
  t330 = (v19558 * v19538)
  t331 = (v19627 + v19619)
  t332 = (v19768 + v18173)
  t333 = concat(extract<63:8>(v20490), 0x1)
  t334 = (v22289 ^ v22287)
  t335 = (v22291 * v22287)
  t336 = (v22302 >> 0x3c)
  t337 = (v22311 >> 0x20)
  t338 = (v22313 >> (zext<64>(extract<7:0>(v22304)) & 0x3f))
  t339 = (v22320 ^ v22298)
  t340 = (v22336 ^ v22334)
  t341 = (v22338 * v22334)
  t342 = (v22349 >> 0x3c)
  t343 = (v22358 >> 0x20)
  t344 = (v22360 >> (zext<64>(extract<7:0>(v22351)) & 0x3f))
  t345 = (v22327 * v22287)
  t346 = (v22367 ^ v22345)
  t347 = (v22378 * v22334)
  t348 = (v22374 ^ v22385)
  t349 = (v22398 ^ v22396)
  t350 = (v22400 * v22396)
  t351 = (v22411 >> 0x3c)
  t352 = (v22420 >> 0x20)
  t353 = (v22422 >> (zext<64>(extract<7:0>(v22413)) & 0x3f))
  t354 = (v22436 ^ v22389)
  t355 = (v22429 ^ v22407)
  t356 = (v22445 * v22396)
  t357 = (v22452 ^ v22385)
  t358 = (v22463 ^ v22456)
  t359 = (v22465 | v22438)
  t360 = concat(0x0, ((v22519 == 1) ? 0x1 : 0x0))
  t361 = (v22525 ^ v22523)
  t362 = (v22527 * v22523)
  t363 = (v22538 >> 0x3c)
  t364 = (v22547 >> 0x20)
  t365 = (v22549 >> (zext<64>(extract<7:0>(v22540)) & 0x3f))
  t366 = (v22556 ^ v22534)
  t367 = (v22570 * v22523)
  t368 = (v22577 ^ v22385)
  t369 = concat(0x0, ((v22603 == 1) ? 0x1 : 0x0))
  t370 = (v21238 ^ v22607)
  t371 = (v22609 * v22607)
  t372 = (v22620 >> 0x3c)
  t373 = (v22629 >> 0x20)
  t374 = (v22631 >> (zext<64>(extract<7:0>(v22622)) & 0x3f))
  t375 = (v22638 ^ v22616)
  t376 = (v22667 * v22607)
  t377 = (v22674 ^ v22385)
  t378 = (v22701 + v22693)
  t379 = (v23146 ^ v23142)
  t380 = (v23148 * v23142)
  t381 = (v23159 >> 0x3c)
  t382 = (v23168 >> 0x20)
  t383 = (v23170 >> (zext<64>(extract<7:0>(v23161)) & 0x3f))
  t384 = (v23186 ^ v23184)
  t385 = (v23188 * v23184)
  t386 = (v23199 >> 0x3c)
  t387 = (v23208 >> 0x20)
  t388 = (v23210 >> (zext<64>(extract<7:0>(v23201)) & 0x3f))
  t389 = (v23177 ^ v23155)
  t390 = (v23224 * v23142)
  t391 = (v23217 ^ v23195)
  t392 = (v23235 * v23184)
  t393 = (v23231 ^ v23242)
  t394 = (v23253 ^ v23246)
  t395 = (v23264 ^ v23262)
  t396 = (v23266 * v23262)
  t397 = (v23277 >> 0x3c)
  t398 = (v23286 >> 0x20)
  t399 = (v23288 >> (zext<64>(extract<7:0>(v23279)) & 0x3f))
  t400 = (v23295 ^ v23273)
  t401 = (v23302 * v23262)
  t402 = (v23309 ^ v23242)
  t403 = (v23320 ^ v23313)
  t404 = (v23331 ^ v23329)
  t405 = (v23333 * v23329)
  t406 = (v23344 >> 0x3c)
  t407 = (v23353 >> 0x20)
  t408 = (v23355 >> (zext<64>(extract<7:0>(v23346)) & 0x3f))
  t409 = (v23322 | v23255)
  t410 = (v23362 ^ v23340)
  t411 = (v23376 * v23329)
  t412 = (v23383 ^ v23242)
  t413 = (v23394 ^ v23387)
  t414 = (v23396 | v23369)
  t415 = concat(0x0, ((v23478 == 1) ? 0x1 : 0x0))
  t416 = (v23144 ^ v23484)
  t417 = (v23486 * v23484)
  t418 = (v23497 >> 0x3c)
  t419 = (v23506 >> 0x20)
  t420 = (v23508 >> (zext<64>(extract<7:0>(v23499)) & 0x3f))
  t421 = (v23515 ^ v23493)
  t422 = (v23529 * v23484)
  t423 = (v23536 ^ v23242)
  t424 = (v23579 + v23571)
  t425 = zext<?>(v23805)
  t426 = zext<?>(v23810)
  t427 = zext<?>(v23820)
  t428 = zext<?>(v23823)
  t429 = zext<?>(v23831)
  t430 = zext<?>(v23840)
  t431 = zext<?>(v23849)
  t432 = zext<?>(v23857)
  t433 = zext<?>(v23866)
  t434 = zext<?>(v23875)
  t435 = zext<?>(v23884)
  t436 = (v23892 >> 0x18)
  t437 = zext<?>(v23901)
  t438 = zext<?>(v23904)
  t439 = (v23914 >> 0x17)
  t440 = zext<?>(v23923)
  t441 = concat(0x0, (((~(v23940) & ~(v23944)) == 1) ? 0x1 : 0x0))
  t442 = zext<?>(v23956)
  t443 = zext<?>(v23967)
  t444 = zext<?>(v23976)
  t445 = (v23977 << 0x18)
  t446 = (v23885 | v23987)
  t447 = zext<?>(v24001)
  t448 = zext<?>(v24009)
  t449 = (v24017 >> 0x30)
  t450 = (v23803 >> 0x2f)
  t451 = zext<?>(v24033)
  t452 = concat(0x0, (((~(v24050) & ~(v24054)) == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v24075)
  t454 = zext<?>(v24083)
  t455 = concat(0x0, ((v24104 == 1) ? 0x1 : 0x0))
  t456 = zext<?>(v24108)
  t457 = zext<?>(v24116)
  t458 = zext<?>(v24124)
  t459 = concat(extract<63:16>(v24019), (extract<15:0>(v24019) + zext<?>(v24135)))
  t460 = zext<?>(v24177)
  t461 = (v23994 & v24186)
  t462 = zext<?>(v24195)
  t463 = (v24196 << 0x30)
  t464 = (v24213 + v24204)
  t465 = (v24354 * v24356)
  t466 = extract<63:56>(v2059)
  t467 = extract<55:48>(v2059)
  t468 = extract<47:40>(v2059)
  t469 = extract<39:32>(v2059)
  t470 = extract<31:24>(v2059)
  t471 = extract<23:16>(v2059)
  t472 = extract<15:8>(v2059)
  t473 = extract<63:56>(v2050)
  t474 = extract<55:48>(v2050)
  t475 = extract<47:40>(v2050)
  t476 = extract<39:32>(v2050)
  t477 = extract<31:24>(v2050)
  t478 = extract<23:16>(v2050)
  t479 = extract<15:8>(v2050)
  t480 = extract<63:56>(v2056)
  t481 = extract<55:48>(v2056)
  t482 = extract<47:40>(v2056)
  t483 = extract<39:32>(v2056)
  t484 = extract<31:24>(v2056)
  t485 = extract<23:16>(v2056)
  t486 = extract<15:8>(v2056)
  t487 = extract<63:56>(v2048)
  t488 = extract<55:48>(v2048)
  t489 = extract<47:40>(v2048)
  t490 = extract<39:32>(v2048)
  t491 = extract<31:24>(v2048)
  t492 = extract<23:16>(v2048)
  t493 = extract<15:8>(v2048)
  t494 = extract<63:56>(v2049)
  t495 = extract<55:48>(v2049)
  t496 = extract<47:40>(v2049)
  t497 = extract<39:32>(v2049)
  t498 = extract<31:24>(v2049)
  t499 = extract<23:16>(v2049)
  t500 = extract<15:8>(v2049)
  t501 = extract<63:56>(v2055)
  t502 = extract<55:48>(v2055)
  t503 = extract<47:40>(v2055)
  t504 = extract<39:32>(v2055)
  t505 = extract<31:24>(v2055)
  t506 = extract<23:16>(v2055)
  t507 = extract<15:8>(v2055)
  t508 = extract<63:56>(v2054)
  t509 = extract<55:48>(v2054)
  t510 = extract<47:40>(v2054)
  t511 = extract<39:32>(v2054)
  t512 = extract<31:24>(v2054)
  t513 = extract<23:16>(v2054)
  t514 = extract<15:8>(v2054)
  t515 = extract<63:56>(v2051)
  t516 = extract<55:48>(v2051)
  t517 = extract<47:40>(v2051)
  t518 = extract<39:32>(v2051)
  t519 = extract<31:24>(v2051)
  t520 = extract<23:16>(v2051)
  t521 = extract<15:8>(v2051)
  t522 = extract<63:56>(v2247)
  t523 = extract<55:48>(v2247)
  t524 = extract<47:40>(v2247)
  t525 = extract<39:32>(v2247)
  t526 = extract<31:24>(v2247)
  t527 = extract<23:16>(v2247)
  t528 = extract<15:8>(v2247)
  t529 = extract<63:56>(v2058)
  t530 = extract<55:48>(v2058)
  t531 = extract<47:40>(v2058)
  t532 = extract<39:32>(v2058)
  t533 = extract<31:24>(v2058)
  t534 = extract<23:16>(v2058)
  t535 = extract<15:8>(v2058)
  t536 = extract<63:56>(v2053)
  t537 = extract<55:48>(v2053)
  t538 = extract<47:40>(v2053)
  t539 = extract<39:32>(v2053)
  t540 = extract<31:24>(v2053)
  t541 = extract<23:16>(v2053)
  t542 = extract<15:8>(v2053)
  t543 = extract<63:56>(v2057)
  t544 = extract<55:48>(v2057)
  t545 = extract<47:40>(v2057)
  t546 = extract<39:32>(v2057)
  t547 = extract<31:24>(v2057)
  t548 = extract<23:16>(v2057)
  t549 = extract<15:8>(v2057)
  t550 = extract<63:56>(v3378)
  t551 = extract<55:48>(v3378)
  t552 = extract<47:40>(v3378)
  t553 = extract<39:32>(v3378)
  t554 = extract<31:24>(v3378)
  t555 = extract<23:16>(v3378)
  t556 = extract<15:8>(v3378)
  t557 = extract<63:56>(v3417)
  t558 = extract<55:48>(v3417)
  t559 = extract<47:40>(v3417)
  t560 = extract<39:32>(v3417)
  t561 = extract<31:24>(v3417)
  t562 = extract<23:16>(v3417)
  t563 = extract<15:8>(v3417)
  t564 = extract<63:56>(v3443)
  t565 = extract<55:48>(v3443)
  t566 = extract<47:40>(v3443)
  t567 = extract<39:32>(v3443)
  t568 = extract<31:24>(v3443)
  t569 = extract<23:16>(v3443)
  t570 = extract<15:8>(v3443)
  t571 = extract<63:56>(v3456)
  t572 = extract<55:48>(v3456)
  t573 = extract<47:40>(v3456)
  t574 = extract<39:32>(v3456)
  t575 = extract<31:24>(v3456)
  t576 = extract<23:16>(v3456)
  t577 = extract<15:8>(v3456)
  t578 = extract<63:56>(v3469)
  t579 = extract<55:48>(v3469)
  t580 = extract<47:40>(v3469)
  t581 = extract<39:32>(v3469)
  t582 = extract<31:24>(v3469)
  t583 = extract<23:16>(v3469)
  t584 = extract<15:8>(v3469)
  t585 = extract<63:56>(v3482)
  t586 = extract<55:48>(v3482)
  t587 = extract<47:40>(v3482)
  t588 = extract<39:32>(v3482)
  t589 = extract<31:24>(v3482)
  t590 = extract<23:16>(v3482)
  t591 = extract<15:8>(v3482)
  t592 = extract<63:56>(v3495)
  t593 = extract<55:48>(v3495)
  t594 = extract<47:40>(v3495)
  t595 = extract<39:32>(v3495)
  t596 = extract<31:24>(v3495)
  t597 = extract<23:16>(v3495)
  t598 = extract<15:8>(v3495)
  t599 = extract<63:56>(v3508)
  t600 = extract<55:48>(v3508)
  t601 = extract<47:40>(v3508)
  t602 = extract<39:32>(v3508)
  t603 = extract<31:24>(v3508)
  t604 = extract<23:16>(v3508)
  t605 = extract<15:8>(v3508)
  t606 = extract<63:56>(v3534)
  t607 = extract<55:48>(v3534)
  t608 = extract<47:40>(v3534)
  t609 = extract<39:32>(v3534)
  t610 = extract<31:24>(v3534)
  t611 = extract<23:16>(v3534)
  t612 = extract<15:8>(v3534)
  t613 = extract<63:56>(v3547)
  t614 = extract<55:48>(v3547)
  t615 = extract<47:40>(v3547)
  t616 = extract<39:32>(v3547)
  t617 = extract<31:24>(v3547)
  t618 = extract<23:16>(v3547)
  t619 = extract<15:8>(v3547)
  t620 = extract<63:56>(v3612)
  t621 = extract<55:48>(v3612)
  t622 = extract<47:40>(v3612)
  t623 = extract<39:32>(v3612)
  t624 = extract<31:24>(v3612)
  t625 = extract<23:16>(v3612)
  t626 = extract<15:8>(v3612)
  t627 = extract<63:56>(v9519)
  t628 = extract<55:48>(v9519)
  t629 = extract<47:40>(v9519)
  t630 = extract<39:32>(v9519)
  t631 = extract<31:24>(v9519)
  t632 = extract<23:16>(v9519)
  t633 = extract<15:8>(v9519)
  t634 = extract<63:56>(v10200)
  t635 = extract<55:48>(v10200)
  t636 = extract<47:40>(v10200)
  t637 = extract<39:32>(v10200)
  t638 = extract<31:24>(v10200)
  t639 = extract<23:16>(v10200)
  t640 = extract<15:8>(v10200)
  t641 = extract<31:0>(v10471)
  t642 = (v10473 - 0x8d1fa21f)
  t643 = (0x8d1fa21f | extract<31:0>(v10499))
  t644 = extract<31:0>((v10108 + 0x11a3f443e))
  t645 = (v10509 - v10501)
  t646 = (0x8d1fa21f + extract<31:0>(v10499))
  t647 = (v10523 - v10501)
  t648 = (v10536 & 0x8d1fa220)
  t649 = (v10512 + 0x1)
  t650 = (v10572 - v10564)
  t651 = (extract<31:0>(v10600) - 0xed8efb63)
  t652 = extract<63:56>(v10745)
  t653 = extract<55:48>(v10745)
  t654 = extract<47:40>(v10745)
  t655 = extract<39:32>(v10745)
  t656 = extract<31:24>(v10745)
  t657 = extract<23:16>(v10745)
  t658 = extract<15:8>(v10745)
  t659 = extract<31:0>(v10532)
  t660 = (v10762 & 0x3ffffff)
  t661 = (v10523 & 0x3ffffff)
  t662 = (v10536 & 0x3ffffff)
  t663 = (v10572 & 0x3ffffff)
  t664 = (v10582 & 0x3ffffff)
  t665 = extract<31:0>(v10823)
  t666 = (v10830 & 0x3ffffff)
  t667 = extract<31:24>(v10833)
  t668 = extract<23:16>(v10833)
  t669 = extract<15:8>(v10833)
  t670 = (0xed8efb63 | extract<31:0>(v10823))
  t671 = (v10765 - v10780)
  t672 = (extract<31:0>(v10873) + 0xed8efb63)
  t673 = extract<31:24>(v10886)
  t674 = extract<23:16>(v10886)
  t675 = extract<15:8>(v10886)
  t676 = extract<7:0>(v10886)
  t677 = (extract<31:0>(v10823) + v10886)
  t678 = (v10902 & 0x3ffffff)
  t679 = (v10902 - v10850)
  t680 = (0x11fa220 - v10803)
  t681 = (v10788 - v10780)
  t682 = (v10921 - extract<31:0>(v10996))
  t683 = (v10998 & 0x3ffffff)
  t684 = extract<31:24>(v11009)
  t685 = extract<23:16>(v11009)
  t686 = extract<15:8>(v11009)
  t687 = extract<7:0>(v11009)
  t688 = extract<31:0>((v10999 + v10979))
  t689 = extract<63:56>(v11025)
  t690 = extract<55:48>(v11025)
  t691 = extract<47:40>(v11025)
  t692 = extract<39:32>(v11025)
  t693 = extract<31:24>((v10999 + v10979))
  t694 = extract<23:16>((v10999 + v10979))
  t695 = extract<15:8>((v10999 + v10979))
  t696 = (v11024 + 0x23)
  t697 = (v11038 & 0x3ffffff)
  t698 = (v10998 & 0x23)
  t699 = (v10811 - v10803)
  t700 = (v11057 + extract<31:0>(v11080))
  t701 = (v11038 - v11082)
  t702 = (0x3ffffff & v11091)
  t703 = (extract<31:0>(v11133) - 0x7fb)
  t704 = extract<63:56>(v11163)
  t705 = extract<55:48>(v11163)
  t706 = extract<47:40>(v11163)
  t707 = extract<39:32>(v11163)
  t708 = extract<31:24>(v11163)
  t709 = extract<23:16>(v11163)
  t710 = extract<15:8>(v11163)
  t711 = (0x7fb | extract<31:0>(v11163))
  t712 = (v10833 - v10913)
  t713 = (v10886 & 0x3ffffff)
  t714 = (extract<31:0>(v11224) & concat(v10880, v10881, v10882, v10883))
  t715 = (v11226 | extract<31:0>(v11208))
  t716 = (extract<31:0>((v10999 + v10979)) & 0x3ffffff)
  t717 = (extract<31:0>(v11256) & extract<31:0>(v10979))
  t718 = (0x23 - v11049)
  t719 = (extract<31:0>(v11281) | v11258)
  t720 = (v11009 - v10913)
  t721 = (v10850 + extract<31:0>(v10996))
  t722 = -(v11308)
  t723 = (v11317 & 0x3ffffff)
  t724 = (extract<31:0>(v11340) & extract<31:0>(v10996))
  t725 = (v11342 | extract<31:0>(v11306))
  t726 = (v11100 - v11049)
  t727 = (extract<31:0>(v11406) & extract<31:0>(v11080))
  t728 = (v11408 | extract<31:0>(v11373))
  t729 = (v11350 + v11183)
  t730 = (v11424 + v11416)
  t731 = (0x7fb + extract<31:0>(v11163))
  t732 = (v11442 + v11234)
  t733 = (v11451 + v11283)
  t734 = (v11460 - v11433)
  t735 = extract<63:56>(v11766)
  t736 = extract<55:48>(v11766)
  t737 = extract<47:40>(v11766)
  t738 = extract<39:32>(v11766)
  t739 = extract<31:24>(v11766)
  t740 = extract<23:16>(v11766)
  t741 = extract<15:8>(v11766)
  t742 = extract<63:56>(v11785)
  t743 = extract<55:48>(v11785)
  t744 = extract<47:40>(v11785)
  t745 = extract<39:32>(v11785)
  t746 = extract<31:24>(v11785)
  t747 = extract<23:16>(v11785)
  t748 = extract<15:8>(v11785)
  t749 = extract<63:56>(v12108)
  t750 = extract<55:48>(v12108)
  t751 = extract<47:40>(v12108)
  t752 = extract<39:32>(v12108)
  t753 = extract<31:24>(v12108)
  t754 = extract<23:16>(v12108)
  t755 = extract<15:8>(v12108)
  t756 = extract<63:56>(v11558)
  t757 = extract<55:48>(v11558)
  t758 = extract<47:40>(v11558)
  t759 = extract<39:32>(v11558)
  t760 = extract<31:24>(v11558)
  t761 = extract<23:16>(v11558)
  t762 = extract<15:8>(v11558)
  t763 = extract<63:56>(v11690)
  t764 = extract<55:48>(v11690)
  t765 = extract<47:40>(v11690)
  t766 = extract<39:32>(v11690)
  t767 = extract<31:24>(v11690)
  t768 = extract<23:16>(v11690)
  t769 = extract<15:8>(v11690)
  t770 = extract<63:56>(v11726)
  t771 = extract<55:48>(v11726)
  t772 = extract<47:40>(v11726)
  t773 = extract<39:32>(v11726)
  t774 = extract<31:24>(v11726)
  t775 = extract<23:16>(v11726)
  t776 = extract<15:8>(v11726)
  t777 = extract<63:56>(v12193)
  t778 = extract<55:48>(v12193)
  t779 = extract<47:40>(v12193)
  t780 = extract<39:32>(v12193)
  t781 = extract<31:24>(v12193)
  t782 = extract<23:16>(v12193)
  t783 = extract<15:8>(v12193)
  t784 = extract<63:56>(v12206)
  t785 = extract<55:48>(v12206)
  t786 = extract<47:40>(v12206)
  t787 = extract<39:32>(v12206)
  t788 = extract<31:24>(v12206)
  t789 = extract<23:16>(v12206)
  t790 = extract<15:8>(v12206)
  t791 = extract<63:56>(v11859)
  t792 = extract<55:48>(v11859)
  t793 = extract<47:40>(v11859)
  t794 = extract<39:32>(v11859)
  t795 = extract<31:24>(v11859)
  t796 = extract<23:16>(v11859)
  t797 = extract<15:8>(v11859)
  t798 = extract<63:56>(v12499)
  t799 = extract<55:48>(v12499)
  t800 = extract<47:40>(v12499)
  t801 = extract<39:32>(v12499)
  t802 = extract<31:24>(v12499)
  t803 = extract<23:16>(v12499)
  t804 = extract<15:8>(v12499)
  t805 = extract<63:56>(v12536)
  t806 = extract<55:48>(v12536)
  t807 = extract<47:40>(v12536)
  t808 = extract<39:32>(v12536)
  t809 = extract<31:24>(v12536)
  t810 = extract<23:16>(v12536)
  t811 = extract<15:8>(v12536)
  t812 = extract<63:56>(v13022)
  t813 = extract<55:48>(v13022)
  t814 = extract<47:40>(v13022)
  t815 = extract<39:32>(v13022)
  t816 = extract<31:24>(v13022)
  t817 = extract<23:16>(v13022)
  t818 = extract<15:8>(v13022)
  t819 = extract<63:56>(v13417)
  t820 = extract<55:48>(v13417)
  t821 = extract<47:40>(v13417)
  t822 = extract<39:32>(v13417)
  t823 = extract<31:24>(v13417)
  t824 = extract<23:16>(v13417)
  t825 = extract<15:8>(v13417)
  t826 = extract<63:56>(v13652)
  t827 = extract<55:48>(v13652)
  t828 = extract<47:40>(v13652)
  t829 = extract<39:32>(v13652)
  t830 = extract<31:24>(v13652)
  t831 = extract<23:16>(v13652)
  t832 = extract<15:8>(v13652)
  t833 = extract<63:56>(v13656)
  t834 = extract<55:48>(v13656)
  t835 = extract<47:40>(v13656)
  t836 = extract<39:32>(v13656)
  t837 = extract<31:24>(v13656)
  t838 = extract<23:16>(v13656)
  t839 = extract<15:8>(v13656)
  t840 = extract<63:56>(v13676)
  t841 = extract<55:48>(v13676)
  t842 = extract<47:40>(v13676)
  t843 = extract<39:32>(v13676)
  t844 = extract<31:24>(v13676)
  t845 = extract<23:16>(v13676)
  t846 = extract<15:8>(v13676)
  t847 = extract<63:56>(v13672)
  t848 = extract<55:48>(v13672)
  t849 = extract<47:40>(v13672)
  t850 = extract<39:32>(v13672)
  t851 = extract<31:24>(v13672)
  t852 = extract<23:16>(v13672)
  t853 = extract<15:8>(v13672)
  t854 = extract<63:56>(v13630)
  t855 = extract<55:48>(v13630)
  t856 = extract<47:40>(v13630)
  t857 = extract<39:32>(v13630)
  t858 = extract<31:24>(v13630)
  t859 = extract<23:16>(v13630)
  t860 = extract<15:8>(v13630)
  t861 = extract<63:56>(v13686)
  t862 = extract<55:48>(v13686)
  t863 = extract<47:40>(v13686)
  t864 = extract<39:32>(v13686)
  t865 = extract<31:24>(v13686)
  t866 = extract<23:16>(v13686)
  t867 = extract<15:8>(v13686)
  t868 = extract<63:56>(v13664)
  t869 = extract<55:48>(v13664)
  t870 = extract<47:40>(v13664)
  t871 = extract<39:32>(v13664)
  t872 = extract<31:24>(v13664)
  t873 = extract<23:16>(v13664)
  t874 = extract<15:8>(v13664)
  t875 = -(v13877)
  t876 = extract<63:56>(v13976)
  t877 = extract<55:48>(v13976)
  t878 = extract<47:40>(v13976)
  t879 = extract<39:32>(v13976)
  t880 = extract<31:24>(v13976)
  t881 = extract<23:16>(v13976)
  t882 = extract<15:8>(v13976)
  t883 = extract<63:56>(v13931)
  t884 = extract<55:48>(v13931)
  t885 = extract<47:40>(v13931)
  t886 = extract<39:32>(v13931)
  t887 = extract<31:24>(v13931)
  t888 = extract<23:16>(v13931)
  t889 = extract<15:8>(v13931)
  t890 = extract<63:56>(v14059)
  t891 = extract<55:48>(v14059)
  t892 = extract<47:40>(v14059)
  t893 = extract<39:32>(v14059)
  t894 = extract<31:24>(v14059)
  t895 = extract<23:16>(v14059)
  t896 = extract<15:8>(v14059)
  t897 = extract<63:56>(v13970)
  t898 = extract<55:48>(v13970)
  t899 = extract<47:40>(v13970)
  t900 = extract<39:32>(v13970)
  t901 = extract<31:24>(v13970)
  t902 = extract<23:16>(v13970)
  t903 = extract<15:8>(v13970)
  t904 = extract<63:56>(v13915)
  t905 = extract<55:48>(v13915)
  t906 = extract<47:40>(v13915)
  t907 = extract<39:32>(v13915)
  t908 = extract<31:24>(v13915)
  t909 = extract<23:16>(v13915)
  t910 = extract<15:8>(v13915)
  t911 = extract<63:56>(v13646)
  t912 = extract<55:48>(v13646)
  t913 = extract<47:40>(v13646)
  t914 = extract<39:32>(v13646)
  t915 = extract<31:24>(v13646)
  t916 = extract<23:16>(v13646)
  t917 = extract<15:8>(v13646)
  t918 = extract<63:56>(v13991)
  t919 = extract<55:48>(v13991)
  t920 = extract<47:40>(v13991)
  t921 = extract<39:32>(v13991)
  t922 = extract<31:24>(v13991)
  t923 = extract<23:16>(v13991)
  t924 = extract<15:8>(v13991)
  t925 = extract<63:56>(v13988)
  t926 = extract<55:48>(v13988)
  t927 = extract<47:40>(v13988)
  t928 = extract<39:32>(v13988)
  t929 = extract<31:24>(v13988)
  t930 = extract<23:16>(v13988)
  t931 = extract<15:8>(v13988)
  t932 = extract<63:56>(v14186)
  t933 = extract<55:48>(v14186)
  t934 = extract<47:40>(v14186)
  t935 = extract<39:32>(v14186)
  t936 = extract<31:24>(v14186)
  t937 = extract<23:16>(v14186)
  t938 = extract<15:8>(v14186)
  t939 = extract<63:56>(v14183)
  t940 = extract<55:48>(v14183)
  t941 = extract<47:40>(v14183)
  t942 = extract<39:32>(v14183)
  t943 = extract<31:24>(v14183)
  t944 = extract<23:16>(v14183)
  t945 = extract<15:8>(v14183)
  t946 = extract<63:56>(v13979)
  t947 = extract<55:48>(v13979)
  t948 = extract<47:40>(v13979)
  t949 = extract<39:32>(v13979)
  t950 = extract<31:24>(v13979)
  t951 = extract<23:16>(v13979)
  t952 = extract<15:8>(v13979)
  t953 = extract<63:56>(v13985)
  t954 = extract<55:48>(v13985)
  t955 = extract<47:40>(v13985)
  t956 = extract<39:32>(v13985)
  t957 = extract<31:24>(v13985)
  t958 = extract<23:16>(v13985)
  t959 = extract<15:8>(v13985)
  t960 = extract<63:56>(v14347)
  t961 = extract<55:48>(v14347)
  t962 = extract<47:40>(v14347)
  t963 = extract<39:32>(v14347)
  t964 = extract<31:24>(v14347)
  t965 = extract<23:16>(v14347)
  t966 = extract<15:8>(v14347)
  t967 = extract<63:56>(v13973)
  t968 = extract<55:48>(v13973)
  t969 = extract<47:40>(v13973)
  t970 = extract<39:32>(v13973)
  t971 = extract<31:24>(v13973)
  t972 = extract<23:16>(v13973)
  t973 = extract<15:8>(v13973)
  t974 = extract<63:56>(v14767)
  t975 = extract<55:48>(v14767)
  t976 = extract<47:40>(v14767)
  t977 = extract<39:32>(v14767)
  t978 = extract<31:24>(v14767)
  t979 = extract<23:16>(v14767)
  t980 = extract<15:8>(v14767)
  t981 = extract<63:56>(v14780)
  t982 = extract<55:48>(v14780)
  t983 = extract<47:40>(v14780)
  t984 = extract<39:32>(v14780)
  t985 = extract<31:24>(v14780)
  t986 = extract<23:16>(v14780)
  t987 = extract<15:8>(v14780)
  t988 = extract<63:56>(v14866)
  t989 = extract<55:48>(v14866)
  t990 = extract<47:40>(v14866)
  t991 = extract<39:32>(v14866)
  t992 = extract<31:24>(v14866)
  t993 = extract<23:16>(v14866)
  t994 = extract<15:8>(v14866)
  t995 = extract<63:56>(v14923)
  t996 = extract<55:48>(v14923)
  t997 = extract<47:40>(v14923)
  t998 = extract<39:32>(v14923)
  t999 = extract<31:24>(v14923)
  t1000 = extract<23:16>(v14923)
  t1001 = extract<15:8>(v14923)
  t1002 = extract<63:56>(v14936)
  t1003 = extract<55:48>(v14936)
  t1004 = extract<47:40>(v14936)
  t1005 = extract<39:32>(v14936)
  t1006 = extract<31:24>(v14936)
  t1007 = extract<23:16>(v14936)
  t1008 = extract<15:8>(v14936)
  t1009 = extract<63:56>(v14949)
  t1010 = extract<55:48>(v14949)
  t1011 = extract<47:40>(v14949)
  t1012 = extract<39:32>(v14949)
  t1013 = extract<31:24>(v14949)
  t1014 = extract<23:16>(v14949)
  t1015 = extract<15:8>(v14949)
  t1016 = extract<31:0>(v15631)
  t1017 = (v15633 & 0x1fffff)
  t1018 = extract<31:24>(v15636)
  t1019 = extract<23:16>(v15636)
  t1020 = extract<15:8>(v15636)
  t1021 = extract<31:0>((0x30 + v15631))
  t1022 = (v15653 & 0x1fffff)
  t1023 = extract<31:0>(v15666)
  t1024 = (v15673 & 0x1fffff)
  t1025 = extract<31:24>(v15676)
  t1026 = extract<23:16>(v15676)
  t1027 = extract<15:8>(v15676)
  t1028 = (v15656 - v15636)
  t1029 = (v15701 + zext<?>(v15695))
  t1030 = (v15704 & 0x1fffff)
  t1031 = extract<31:0>(v15739)
  t1032 = (v15746 & 0x1fffff)
  t1033 = (v15729 - v15676)
  t1034 = (v15765 + zext<?>(v15759))
  t1035 = (v15768 & 0x1fffff)
  t1036 = (v15749 - v15802)
  t1037 = ((((~(v15821) & ~(v15825)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v15812))
  t1038 = zext<?>(v15847)
  t1039 = extract<31:0>((0x38 + v15631))
  t1040 = (v15927 & 0x1fffff)
  t1041 = (v15963 - v15636)
  t1042 = (extract<31:0>(v15666) + zext<?>(v15973))
  t1043 = (v15979 & 0x1fffff)
  t1044 = (v16004 - v15676)
  t1045 = (extract<31:0>(v15739) + zext<?>(v16014))
  t1046 = (v16020 & 0x1fffff)
  t1047 = (v15749 - v16054)
  t1048 = ((((~(v16064) & ~(v16068)) == 1) ? 0x1 : 0x0) ^ extract<7:0>(v15812))
  t1049 = zext<?>(v16110)
  t1050 = extract<31:0>((0x30 + v16227))
  t1051 = (v16229 & 0x1fffff)
  t1052 = (v16232 - 0x30)
  t1053 = (extract<31:0>(v16242) + extract<31:0>(v16264))
  t1054 = (v16266 & 0x1fffff)
  t1055 = (extract<31:0>(v16314) & extract<31:0>(v16264))
  t1056 = (v16316 + extract<31:0>(v16293))
  t1057 = (v16266 | v16324)
  t1058 = (v16333 & 0x1fffff)
  t1059 = ((((v16258 == 1) ? 0x1 : 0x0) & ((v16374 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v16362))
  t1060 = zext<?>(v16392)
  t1061 = extract<63:56>((v15549 - v16406))
  t1062 = extract<55:48>((v15549 - v16406))
  t1063 = extract<47:40>((v15549 - v16406))
  t1064 = extract<39:32>((v15549 - v16406))
  t1065 = extract<31:24>((v15549 - v16406))
  t1066 = extract<23:16>((v15549 - v16406))
  t1067 = extract<15:8>((v15549 - v16406))
  t1068 = (v18074 - v18081)
  t1069 = extract<63:56>(v18173)
  t1070 = extract<55:48>(v18173)
  t1071 = extract<47:40>(v18173)
  t1072 = extract<39:32>(v18173)
  t1073 = extract<31:24>(v18173)
  t1074 = extract<23:16>(v18173)
  t1075 = extract<15:8>(v18173)
  t1076 = (v18523 - v18530)
  t1077 = extract<63:56>(v19582)
  t1078 = extract<55:48>(v19582)
  t1079 = extract<47:40>(v19582)
  t1080 = extract<39:32>(v19582)
  t1081 = extract<31:24>(v19582)
  t1082 = extract<23:16>(v19582)
  t1083 = extract<15:8>(v19582)
  t1084 = extract<63:56>(v19776)
  t1085 = extract<55:48>(v19776)
  t1086 = extract<47:40>(v19776)
  t1087 = extract<39:32>(v19776)
  t1088 = extract<31:24>(v19776)
  t1089 = extract<23:16>(v19776)
  t1090 = extract<15:8>(v19776)
  t1091 = extract<63:56>(v19959)
  t1092 = extract<55:48>(v19959)
  t1093 = extract<47:40>(v19959)
  t1094 = extract<39:32>(v19959)
  t1095 = extract<31:24>(v19959)
  t1096 = extract<23:16>(v19959)
  t1097 = extract<15:8>(v19959)
  t1098 = extract<63:56>(v19963)
  t1099 = extract<55:48>(v19963)
  t1100 = extract<47:40>(v19963)
  t1101 = extract<39:32>(v19963)
  t1102 = extract<31:24>(v19963)
  t1103 = extract<23:16>(v19963)
  t1104 = extract<15:8>(v19963)
  t1105 = extract<63:56>(v19983)
  t1106 = extract<55:48>(v19983)
  t1107 = extract<47:40>(v19983)
  t1108 = extract<39:32>(v19983)
  t1109 = extract<31:24>(v19983)
  t1110 = extract<23:16>(v19983)
  t1111 = extract<15:8>(v19983)
  t1112 = extract<63:56>(v19979)
  t1113 = extract<55:48>(v19979)
  t1114 = extract<47:40>(v19979)
  t1115 = extract<39:32>(v19979)
  t1116 = extract<31:24>(v19979)
  t1117 = extract<23:16>(v19979)
  t1118 = extract<15:8>(v19979)
  t1119 = extract<63:56>(v19937)
  t1120 = extract<55:48>(v19937)
  t1121 = extract<47:40>(v19937)
  t1122 = extract<39:32>(v19937)
  t1123 = extract<31:24>(v19937)
  t1124 = extract<23:16>(v19937)
  t1125 = extract<15:8>(v19937)
  t1126 = extract<63:56>(v19993)
  t1127 = extract<55:48>(v19993)
  t1128 = extract<47:40>(v19993)
  t1129 = extract<39:32>(v19993)
  t1130 = extract<31:24>(v19993)
  t1131 = extract<23:16>(v19993)
  t1132 = extract<15:8>(v19993)
  t1133 = extract<63:56>(v19971)
  t1134 = extract<55:48>(v19971)
  t1135 = extract<47:40>(v19971)
  t1136 = extract<39:32>(v19971)
  t1137 = extract<31:24>(v19971)
  t1138 = extract<23:16>(v19971)
  t1139 = extract<15:8>(v19971)
  t1140 = extract<63:56>(v20283)
  t1141 = extract<55:48>(v20283)
  t1142 = extract<47:40>(v20283)
  t1143 = extract<39:32>(v20283)
  t1144 = extract<31:24>(v20283)
  t1145 = extract<23:16>(v20283)
  t1146 = extract<15:8>(v20283)
  t1147 = extract<63:56>(v20277)
  t1148 = extract<55:48>(v20277)
  t1149 = extract<47:40>(v20277)
  t1150 = extract<39:32>(v20277)
  t1151 = extract<31:24>(v20277)
  t1152 = extract<23:16>(v20277)
  t1153 = extract<15:8>(v20277)
  t1154 = extract<63:56>(v20298)
  t1155 = extract<55:48>(v20298)
  t1156 = extract<47:40>(v20298)
  t1157 = extract<39:32>(v20298)
  t1158 = extract<31:24>(v20298)
  t1159 = extract<23:16>(v20298)
  t1160 = extract<15:8>(v20298)
  t1161 = extract<63:56>(v20295)
  t1162 = extract<55:48>(v20295)
  t1163 = extract<47:40>(v20295)
  t1164 = extract<39:32>(v20295)
  t1165 = extract<31:24>(v20295)
  t1166 = extract<23:16>(v20295)
  t1167 = extract<15:8>(v20295)
  t1168 = extract<63:56>(v20490)
  t1169 = extract<55:48>(v20490)
  t1170 = extract<47:40>(v20490)
  t1171 = extract<39:32>(v20490)
  t1172 = extract<31:24>(v20490)
  t1173 = extract<23:16>(v20490)
  t1174 = extract<15:8>(v20490)
  t1175 = extract<63:56>(v20286)
  t1176 = extract<55:48>(v20286)
  t1177 = extract<47:40>(v20286)
  t1178 = extract<39:32>(v20286)
  t1179 = extract<31:24>(v20286)
  t1180 = extract<23:16>(v20286)
  t1181 = extract<15:8>(v20286)
  t1182 = extract<63:56>(v20292)
  t1183 = extract<55:48>(v20292)
  t1184 = extract<47:40>(v20292)
  t1185 = extract<39:32>(v20292)
  t1186 = extract<31:24>(v20292)
  t1187 = extract<23:16>(v20292)
  t1188 = extract<15:8>(v20292)
  t1189 = extract<63:56>(v20280)
  t1190 = extract<55:48>(v20280)
  t1191 = extract<47:40>(v20280)
  t1192 = extract<39:32>(v20280)
  t1193 = extract<31:24>(v20280)
  t1194 = extract<23:16>(v20280)
  t1195 = extract<15:8>(v20280)
  t1196 = extract<63:56>(v21048)
  t1197 = extract<55:48>(v21048)
  t1198 = extract<47:40>(v21048)
  t1199 = extract<39:32>(v21048)
  t1200 = extract<31:24>(v21048)
  t1201 = extract<23:16>(v21048)
  t1202 = extract<15:8>(v21048)
  t1203 = extract<63:56>(v21225)
  t1204 = extract<55:48>(v21225)
  t1205 = extract<47:40>(v21225)
  t1206 = extract<39:32>(v21225)
  t1207 = extract<31:24>(v21225)
  t1208 = extract<23:16>(v21225)
  t1209 = extract<15:8>(v21225)
  t1210 = extract<63:56>(v21240)
  t1211 = extract<55:48>(v21240)
  t1212 = extract<47:40>(v21240)
  t1213 = extract<39:32>(v21240)
  t1214 = extract<31:24>(v21240)
  t1215 = extract<23:16>(v21240)
  t1216 = extract<15:8>(v21240)
  t1217 = extract<63:56>(v21253)
  t1218 = extract<55:48>(v21253)
  t1219 = extract<47:40>(v21253)
  t1220 = extract<39:32>(v21253)
  t1221 = extract<31:24>(v21253)
  t1222 = extract<23:16>(v21253)
  t1223 = extract<15:8>(v21253)
  t1224 = (v22581 - v22588)
  t1225 = extract<31:0>(v23803)
  t1226 = (v23805 & 0xffffff)
  t1227 = (v23820 & 0x4ff913)
  t1228 = (v23823 + v23823)
  t1229 = (0x4ff913 + extract<31:0>(v23803))
  t1230 = (v23840 & 0xffffff)
  t1231 = -(v23831)
  t1232 = (v23857 + extract<31:0>(v23803))
  t1233 = (v23866 + 0x4ff913)
  t1234 = (v23875 & 0xffffff)
  t1235 = extract<31:0>(v23894)
  t1236 = (v23901 & 0xffffff)
  t1237 = (extract<31:0>(v23916) & 0xff8d920a)
  t1238 = (v23884 - v23849)
  t1239 = (v23849 - v23810)
  t1240 = ((extract<31:0>(v23894) + 0xffc6c905) + zext<?>(v23950))
  t1241 = (v23956 - v23923)
  t1242 = (v23967 - extract<31:0>(v23946))
  t1243 = (v23976 & 0xffffff)
  t1244 = (v23956 & 0xffffff)
  t1245 = (extract<31:0>(v24026) & 0x446b)
  t1246 = (v24001 - v24009)
  t1247 = (v23923 | extract<31:0>(v23946))
  t1248 = -(v24075)
  t1249 = (v24083 & 0xffffff)
  t1250 = (extract<31:0>(v24106) & extract<31:0>(v23946))
  t1251 = (v24108 | extract<31:0>(v24056))
  t1252 = (v24116 + v24033)
  t1253 = (v24009 - v23904)
  t1254 = (extract<31:0>(v24169) - v24124)
  t1255 = (v24177 + 0x2235)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18003ae45: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18043c7a0: mov rbp, rsp
    rbp = v2809;

    // 0x18043c7aa: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x18043c7b6: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18043c7c2: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x18043c824: mov r10, rdx
    r10 = v2966;

    // 0x18043c85c: mov rdi, rax
    rdi = v3007;

    // 0x18043c85f: mov r11, rax
    r11 = v3007;

    // 0x18043c862: xor rdi, rsi
    rdi = v3009;

    // 0x18043c869: mov rcx, rdi
    rcx = v3022;

    // 0x18043c870: mov rax, rdi
    rax = v3022;

    // 0x18043c884: mov r9, r11
    r9 = v3013;

    // 0x18043c887: xor r9, r8
    r9 = v3051;

    // 0x18043c88e: mov rcx, r9
    rcx = v3062;

    // 0x18043c895: mov rbx, r9
    rbx = v3062;

    // 0x18043c8ce: mov rsi, r11
    rsi = v3013;

    // 0x18043c8d1: xor rsi, rax
    rsi = v3129;

    // 0x18043c8d8: mov rcx, rsi
    rcx = v3151;

    // 0x18043c8df: mov r8, rsi
    r8 = v3151;

    // 0x18043c909: or rax, rdi
    rax = v3122;

    // 0x18043c91a: mov r8, r11
    r8 = v3013;

    // 0x18043c91d: xor r8, rdi
    r8 = v3234;

    // 0x18043c924: mov rcx, r8
    rcx = v3245;

    // 0x18043c92b: mov r9, r8
    r9 = v3245;

    // 0x18043c95a: imul rdx, rcx
    rdx = v2999;

    // 0x18043c95e: mov rdi, rcx
    rdi = v3316;

    // 0x18043c968: mov r11, r14
    r11 = v2970;

    // 0x18043c96e: mov rcx, rsi
    rcx = v3333;

    // 0x18043c971: mov r8, rsi
    r8 = v3333;

    // 0x18043c97e: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x18043c989: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x18043c9ad: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x18043c9b9: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x18043c9c5: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18043c9d1: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x18043c9e0: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x18043c9ef: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18043c9fe: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18043ca0d: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18043ca2b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18043ca3a: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x18043ca85: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x18043cab2: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x18043cac1: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2742;

    // 0x18043cafd: imul rdx, rdi
    rdx = v3707;

    // 0x18043cb01: mov rcx, r8
    rcx = v3343;

    // 0x18043cb30: imul rdx, rdi
    rdx = v3762;

    // 0x18043cb34: mov rcx, r8
    rcx = v3343;

    // 0x18043cb63: imul rdx, rdi
    rdx = v3817;

    // 0x18043cb67: mov rcx, r8
    rcx = v3343;

    // 0x18043cb96: imul rdx, rdi
    rdx = v3889;

    // 0x18043cb9a: mov rcx, r8
    rcx = v3343;

    // 0x18043cbc9: imul rdx, rdi
    rdx = v3961;

    // 0x18043cbd1: mov rcx, r8
    rcx = v3343;

    // 0x18043cc0c: imul rdx, rdi
    rdx = v4077;

    // 0x18043cc10: mov rcx, r8
    rcx = v3343;

    // 0x18043cc30: add rdx, rcx
    rdx = v4124;

    // 0x18043cc33: sub rsi, rcx
    rsi = v4116;

    // 0x18043cc56: mov rsi, r9
    rsi = v4166;

    // 0x18043cc59: xor rsi, rdx
    rsi = v4168;

    // 0x18043cc60: mov rcx, rsi
    rcx = v4179;

    // 0x18043cc67: mov rdi, rsi
    rdi = v4179;

    // 0x18043cc82: mov r8, r9
    r8 = v4166;

    // 0x18043cc85: xor r8, rsi
    r8 = v4219;

    // 0x18043cc8c: mov rcx, r8
    rcx = v4230;

    // 0x18043cc93: mov rdx, r8
    rdx = v4230;

    // 0x18043ccbe: mov r10, r9
    r10 = v4166;

    // 0x18043ccc1: xor r10, r8
    r10 = v4286;

    // 0x18043ccc8: mov rcx, r10
    rcx = v4297;

    // 0x18043cccf: mov rdi, r10
    rdi = v4297;

    // 0x18043cced: mov r10, r9
    r10 = v4166;

    // 0x18043ccf0: xor r10, r8
    r10 = v4344;

    // 0x18043ccf7: mov rcx, r10
    rcx = v4355;

    // 0x18043ccfe: mov rbx, r10
    rbx = v4355;

    // 0x18043cd3c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2831;

    // 0x18043cd56: mov rdi, r9
    rdi = v4166;

    // 0x18043cd5d: mov r10, r9
    r10 = v4166;

    // 0x18043cde1: mov rdi, r9
    rdi = v4166;

    // 0x18043ce1f: mov r14, r11
    r14 = v4438;

    // 0x18043ce2a: imul rax, rcx
    rax = v4812;

    // 0x18043ce3e: add rsi, r9
    rsi = v4818;

    // 0x18043ce4a: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2968;

    // 0x18043ce52: sub rsi, rcx
    rsi = v4852;

    // 0x18043ce55: add rdx, rcx
    rdx = v4868;

    // 0x18043ce58: mov r12, qword ptr [rbp - 0x18]
    r12 = v2936;

    // 0x18043ce60: add rdx, rsi
    rdx = v4890;

    // 0x18043ce7e: mov r11, qword ptr [rbp - 0x30]
    r11 = v2972;

    // 0x18043ce92: mov r9, qword ptr [rbp - 0x58]
    r9 = v3327;

    // 0x18043ce96: imul rcx, r9
    rcx = v4937;

    // 0x18043ce9a: mov r8, qword ptr [rbp - 8]
    r8 = v3343;

    // 0x18043ce9e: mov rax, r8
    rax = v4951;

    // 0x18043cec5: add rcx, rax
    rcx = v4990;

    // 0x18043cecc: sub rdx, rax
    rdx = v4980;

    // 0x18043cf0a: mov rax, r14
    rax = v4799;

    // 0x18043cf21: imul rbx, r9
    rbx = v5069;

    // 0x18043cf25: mov rax, r8
    rax = v4951;

    // 0x18043cf37: add rcx, rax
    rcx = v5139;

    // 0x18043cf4d: mov r10, qword ptr [rbp - 0x100]
    r10 = v4166;

    // 0x18043cf5a: mov rax, rsi
    rax = v4914;

    // 0x18043cf6d: mov rcx, r10
    rcx = v5173;

    // 0x18043cf9e: or r9, rax
    r9 = v5289;

    // 0x18043cff8: or r9, rax
    r9 = v5418;

    // 0x18043d005: mov rsi, r9
    rsi = v5434;

    // 0x18043d008: xor rsi, rdx
    rsi = v5441;

    // 0x18043d00f: mov rcx, rsi
    rcx = v5452;

    // 0x18043d016: mov rax, rsi
    rax = v5452;

    // 0x18043d031: mov rsi, r9
    rsi = v5434;

    // 0x18043d034: xor rsi, rdx
    rsi = v5492;

    // 0x18043d03b: mov rcx, rsi
    rcx = v5503;

    // 0x18043d042: mov rdi, rsi
    rdi = v5503;

    // 0x18043d056: mov r8, rdi
    r8 = v5539;

    // 0x18043d070: mov rsi, r9
    rsi = v5434;

    // 0x18043d07a: xor rsi, rax
    rsi = v5561;

    // 0x18043d081: mov rcx, rsi
    rcx = v5583;

    // 0x18043d088: mov rdi, rsi
    rdi = v5583;

    // 0x18043d0b2: or rax, rdx
    rax = v5554;

    // 0x18043d0ca: mov rdx, r9
    rdx = v5434;

    // 0x18043d0cd: xor rdx, rax
    rdx = v5675;

    // 0x18043d0d4: mov rcx, rdx
    rcx = v5686;

    // 0x18043d0db: mov rsi, rdx
    rsi = v5686;

    // 0x18043d0fe: mov rax, qword ptr [rbp - 0x20]
    rax = v5002;

    // 0x18043d11e: sub r11, qword ptr [rbp - 8]
    r11 = v5782;

    // 0x18043d133: imul r14, rdx
    r14 = v5098;

    // 0x18043d137: mov rdi, rdx
    rdi = v5810;

    // 0x18043d141: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2936;

    // 0x18043d149: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5141;

    // 0x18043d15f: mov rax, qword ptr [rbp - 0x28]
    rax = v4438;

    // 0x18043d173: mov rax, qword ptr [rbp - 0x10]
    rax = v2831;

    // 0x18043d195: imul rdx, rdi
    rdx = v5873;

    // 0x18043d1d3: mov r13, r12
    r13 = v5850;

    // 0x18043d1e2: mov r8, r12
    r8 = v5850;

    // 0x18043d23b: mov r14, r12
    r14 = v5850;

    // 0x18043d242: mov rcx, r14
    rcx = v6168;

    // 0x18043d249: mov r14, r12
    r14 = v5850;

    // 0x18043d2bd: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2857;

    // 0x18043d2c4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4438;

    // 0x18043d2c8: mov r8, rcx
    r8 = v6363;

    // 0x18043d2ec: imul r9, qword ptr [rbp - 8]
    r9 = v6377;

    // 0x18043d32a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6038;

    // 0x18043d377: mov r14, qword ptr [rbp - 0x60]
    r14 = v6190;

    // 0x18043d404: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5885;

    // 0x18043d418: imul rdi, qword ptr [rbp - 8]
    rdi = v6777;

    // 0x18043d420: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2936;

    // 0x18043d42d: mov r8, qword ptr [rbp - 0x20]
    r8 = v5850;

    // 0x18043d451: mov r8, qword ptr [rbp - 0x40]
    r8 = v6038;

    // 0x18043d471: mov r12, qword ptr [rbp - 0xf8]
    r12 = v6013;

    // 0x18043d4a5: mov r14, qword ptr [rbp - 0x60]
    r14 = v6190;

    // 0x18043d50a: mov r13, qword ptr [rbp - 0x70]
    r13 = v2857;

    // 0x18043d511: mov rax, qword ptr [rbp - 0x28]
    rax = v4438;

    // 0x18043d535: imul rdi, qword ptr [rbp - 8]
    rdi = v7154;

    // 0x18043d541: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5850;

    // 0x18043d56d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6038;

    // 0x18043d5c0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6190;

    // 0x18043d63f: mov r12, r13
    r12 = v7133;

    // 0x18043d645: mov r13, qword ptr [rbp - 0x28]
    r13 = v4438;

    // 0x18043d649: mov rax, r13
    rax = v7550;

    // 0x18043d66d: imul rdi, qword ptr [rbp - 8]
    rdi = v7564;

    // 0x18043d675: mov r14, qword ptr [rbp - 0x18]
    r14 = v2936;

    // 0x18043d682: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5850;

    // 0x18043d6a6: mov r11, qword ptr [rbp - 0x40]
    r11 = v6038;

    // 0x18043d6bf: mov r15, qword ptr [rbp - 0xf8]
    r15 = v6013;

    // 0x18043d712: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6168;

    // 0x18043d755: mov r12, qword ptr [rbp - 0x10]
    r12 = v5885;

    // 0x18043d769: mov r13, qword ptr [rbp - 8]
    r13 = v5810;

    // 0x18043d76d: imul r9, r13
    r9 = v7919;

    // 0x18043d778: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5850;

    // 0x18043d814: mov rax, qword ptr [rbp - 0x30]
    rax = v6168;

    // 0x18043d835: mov rdx, rcx
    rdx = v8165;

    // 0x18043d83c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3469;

    // 0x18043d843: mov rax, rcx
    rax = v8265;

    // 0x18043d846: sub rax, rdx
    rax = t1;

    // 0x18043d849: mov r8, rdx
    r8 = v8252;

    // 0x18043d853: sub rdx, rcx
    rdx = t2;

    // 0x18043d864: mov rcx, rdx
    rcx = v8281;

    // 0x18043d86b: mov r10, rsi
    r10 = v8307;

    // 0x18043d872: add rcx, rax
    rcx = v8269;

    // 0x18043d875: mov rdx, rcx
    rdx = v8333;

    // 0x18043d882: mov r15, qword ptr [rbp - 0x70]
    r15 = v2857;

    // 0x18043d889: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4438;

    // 0x18043d8a0: mov r12, qword ptr [rbp - 0x80]
    r12 = v2968;

    // 0x18043d8a8: add r8, rdx
    r8 = v8277;

    // 0x18043d8b2: sub rax, rdx
    rax = v8374;

    // 0x18043d8c2: imul rcx, r13
    rcx = v8366;

    // 0x18043d8c9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2936;

    // 0x18043d8d8: mov rax, qword ptr [rbp - 0x78]
    rax = v2844;

    // 0x18043d8dc: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3651;

    // 0x18043d8ed: mov rcx, r10
    rcx = v8320;

    // 0x18043d8f4: mov r8, rcx
    r8 = v8479;

    // 0x18043d8fe: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5752;

    // 0x18043d915: mov r10, rcx
    r10 = v8496;

    // 0x18043d918: mov r14, rcx
    r14 = v8496;

    // 0x18043d93f: or r11, rax
    r11 = v8511;

    // 0x18043d944: mov rax, r14
    rax = v8520;

    // 0x18043d960: or r11, rax
    r11 = v8637;

    // 0x18043d96a: lea rax, [r8 + rsi]
    rax = v8456;

    // 0x18043d97b: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3013;

    // 0x18043d982: xor rdi, rdx
    rdi = v8672;

    // 0x18043d989: mov rcx, rdi
    rcx = v8683;

    // 0x18043d990: mov rsi, rdi
    rsi = v8683;

    // 0x18043d99e: add r11, rax
    r11 = v8662;

    // 0x18043d9cd: mov r9, qword ptr [rbp - 0x100]
    r9 = v4166;

    // 0x18043d9d4: mov rdi, r9
    rdi = v8765;

    // 0x18043d9d7: xor rdi, rsi
    rdi = v8763;

    // 0x18043d9de: mov rcx, rdi
    rcx = v8776;

    // 0x18043d9e5: mov rdx, rdi
    rdx = v8776;

    // 0x18043d9fc: mov r8, r9
    r8 = v8765;

    // 0x18043d9ff: mov r10, r9
    r10 = v8765;

    // 0x18043da02: xor r8, rdi
    r8 = v8812;

    // 0x18043da09: mov rcx, r8
    rcx = v8825;

    // 0x18043da10: mov r9, r8
    r9 = v8825;

    // 0x18043da46: mov r8, r10
    r8 = v8816;

    // 0x18043da49: xor r8, rsi
    r8 = v8889;

    // 0x18043da50: mov rcx, r8
    rcx = v8900;

    // 0x18043da57: mov r9, r8
    r9 = v8900;

    // 0x18043da8f: mov r8, r10
    r8 = v8816;

    // 0x18043da92: xor r8, rdi
    r8 = v8976;

    // 0x18043da99: mov rcx, r8
    rcx = v8987;

    // 0x18043daa0: mov r9, r8
    r9 = v8987;

    // 0x18043dad6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3327;

    // 0x18043dae9: imul rax, rdx
    rax = v8755;

    // 0x18043db08: add rbx, rax
    rbx = v9099;

    // 0x18043db15: mov r9, qword ptr [rbp - 0x90]
    r9 = v3456;

    // 0x18043db1c: mov rdx, r9
    rdx = v9147;

    // 0x18043db1f: xor rdx, rsi
    rdx = t3;

    // 0x18043db22: imul rdx, rsi
    rdx = t4;

    // 0x18043db26: mov rcx, rdx
    rcx = v9158;

    // 0x18043db29: shr rcx, 0x3c
    rcx = t5;

    // 0x18043db2d: mov rax, rdx
    rax = v9158;

    // 0x18043db30: shr rax, 0x20
    rax = t6;

    // 0x18043db34: shr rax, cl
    rax = t7;

    // 0x18043db37: xor rax, rdx
    rax = t8;

    // 0x18043db44: mov r8, r9
    r8 = v9147;

    // 0x18043db47: xor r8, rdi
    r8 = t9;

    // 0x18043db4a: imul r8, rdi
    r8 = t10;

    // 0x18043db4e: mov rcx, r8
    rcx = v9205;

    // 0x18043db51: shr rcx, 0x3c
    rcx = t11;

    // 0x18043db55: mov rdx, r8
    rdx = v9205;

    // 0x18043db58: shr rdx, 0x20
    rdx = t12;

    // 0x18043db5c: shr rdx, cl
    rdx = t13;

    // 0x18043db5f: imul rax, rsi
    rax = t14;

    // 0x18043db63: xor rdx, r8
    rdx = t15;

    // 0x18043db66: imul rdx, rdi
    rdx = t16;

    // 0x18043db6a: xor rax, rdx
    rax = t17;

    // 0x18043db77: mov rdi, r9
    rdi = v9147;

    // 0x18043db7a: xor rdi, rsi
    rdi = t18;

    // 0x18043db7d: imul rdi, rsi
    rdi = t19;

    // 0x18043db81: mov rcx, rdi
    rcx = v9267;

    // 0x18043db84: shr rcx, 0x3c
    rcx = t20;

    // 0x18043db88: mov r8, rdi
    r8 = v9267;

    // 0x18043db8b: shr r8, 0x20
    r8 = t21;

    // 0x18043db8f: shr r8, cl
    r8 = t22;

    // 0x18043db9c: xor rcx, rax
    rcx = t23;

    // 0x18043db9f: xor r8, rdi
    r8 = t24;

    // 0x18043dba2: imul r8, rsi
    r8 = t25;

    // 0x18043dba6: xor r8, rdx
    r8 = t26;

    // 0x18043dbb3: xor rdi, r8
    rdi = t27;

    // 0x18043dbb6: or rdi, rcx
    rdi = t28;

    // 0x18043dbc3: mov rsi, r9
    rsi = v9147;

    // 0x18043dbc6: xor rsi, rax
    rsi = t29;

    // 0x18043dbc9: imul rsi, rax
    rsi = t30;

    // 0x18043dbcd: mov rcx, rsi
    rcx = v9350;

    // 0x18043dbd0: shr rcx, 0x3c
    rcx = t31;

    // 0x18043dbd4: mov r8, rsi
    r8 = v9350;

    // 0x18043dbd7: shr r8, 0x20
    r8 = t32;

    // 0x18043dbdb: shr r8, cl
    r8 = t33;

    // 0x18043dbde: xor r8, rsi
    r8 = t34;

    // 0x18043dbe1: imul r8, rax
    r8 = t35;

    // 0x18043dbe5: xor r8, rdx
    r8 = t36;

    // 0x18043dbf2: xor rcx, r8
    rcx = t37;

    // 0x18043dbfc: mov rsi, rbx
    rsi = v9137;

    // 0x18043dc1e: or rcx, rdi
    rcx = t38;

    // 0x18043dc21: sete r13b
    r13 = t39;

    // 0x18043dc2f: mov r8, r9
    r8 = v9147;

    // 0x18043dc32: xor r8, rdi
    r8 = t40;

    // 0x18043dc35: imul r8, rdi
    r8 = t41;

    // 0x18043dc39: mov rcx, r8
    rcx = v9479;

    // 0x18043dc3c: shr rcx, 0x3c
    rcx = t42;

    // 0x18043dc40: mov r10, r8
    r10 = v9479;

    // 0x18043dc43: shr r10, 0x20
    r10 = t43;

    // 0x18043dc47: shr r10, cl
    r10 = t44;

    // 0x18043dc4a: xor r10, r8
    r10 = t45;

    // 0x18043dc4d: imul r10, rdi
    r10 = t46;

    // 0x18043dc51: xor r10, rdx
    r10 = t47;

    // 0x18043dc5e: mov rdx, rsi
    rdx = v9417;

    // 0x18043dc61: sub rdx, rax
    rdx = v9544;

    // 0x18043dc6e: add r8, r10
    r8 = t48;

    // 0x18043dc71: add r8, rdx
    r8 = t49;

    // 0x18043dc78: add rax, r8
    rax = v9572;

    // 0x18043dc7b: sub rsi, rax
    rsi = v9417;

    // 0x18043dc95: mov r15, qword ptr [rbp - 0x78]
    r15 = v2844;

    // 0x18043dc99: mov rsi, r15
    rsi = v9604;

    // 0x18043dc9c: xor rsi, rdi
    rsi = v9602;

    // 0x18043dca3: mov rcx, rsi
    rcx = v9615;

    // 0x18043dcaa: mov r9, rsi
    r9 = v9615;

    // 0x18043dcc1: mov r11, r15
    r11 = v9604;

    // 0x18043dcc4: xor r11, r10
    r11 = v9651;

    // 0x18043dccb: mov rcx, r11
    rcx = v9662;

    // 0x18043dcd2: mov rsi, r11
    rsi = v9662;

    // 0x18043dcf4: mov r10, r15
    r10 = v9604;

    // 0x18043dcf7: xor r10, rdi
    r10 = v9713;

    // 0x18043dcfe: mov rcx, r10
    rcx = v9724;

    // 0x18043dd05: mov r11, r10
    r11 = v9724;

    // 0x18043dd40: mov r11, r15
    r11 = v9604;

    // 0x18043dd43: xor r11, r9
    r11 = v9796;

    // 0x18043dd4a: mov rcx, r11
    rcx = v9807;

    // 0x18043dd51: mov r10, r11
    r10 = v9807;

    // 0x18043dd72: mov r12, qword ptr [rbp - 0x70]
    r12 = v2857;

    // 0x18043dd7d: mov r11, qword ptr [rbp - 0x18]
    r11 = v2936;

    // 0x18043dda6: mov r10, qword ptr [rbp - 0xb8]
    r10 = v5434;

    // 0x18043ddad: xor r10, rdi
    r10 = v9918;

    // 0x18043ddb4: mov rcx, r10
    rcx = v9929;

    // 0x18043ddbb: mov r15, r10
    r15 = v9929;

    // 0x18043ddc2: shr r15, cl
    r15 = v9944;

    // 0x18043dddd: sub rdx, r8
    rdx = v9987;

    // 0x18043dde0: sub rdx, r14
    rdx = v9995;

    // 0x18043ddf7: add rbx, rax
    rbx = v10021;

    // 0x18043ddfa: add rbx, r14
    rbx = v10029;

    // 0x18043ddfd: mov rax, qword ptr [rbp - 8]
    rax = v5810;

    // 0x18043de06: mov r14, r11
    r14 = v9874;

    // 0x18043de0d: mov rdi, rax
    rdi = v10054;

    // 0x18043de14: add rbx, rcx
    rbx = v10037;

    // 0x18043de2b: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3378;

    // 0x18043de32: mov rdx, rbx
    rdx = v10108;

    // 0x18043de35: sub rdx, rcx
    rdx = t50;

    // 0x18043de42: add rax, rdx
    rax = t51;

    // 0x18043de67: or rcx, qword ptr [rbp - 0x170]
    rcx = v2906;

    // 0x18043de6e: or rcx, rdi
    rcx = v10171;

    // 0x18043de78: imul rax, rcx
    rax = v10122;

    // 0x18043de7c: add rdx, rax
    rdx = t52;

    // 0x18043de90: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3404;

    // 0x18043de97: sub r10, rcx
    r10 = v10223;

    // 0x18043de9f: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3391;

    // 0x18043dea6: sbb r9, rdi
    r9 = v10235;

    // 0x18043df11: add rdx, r9
    rdx = v10391;

    // 0x18043df14: add rax, rcx
    rax = v10221;

    // 0x18043df38: mov r10, qword ptr [rbp - 0x90]
    r10 = v3456;

    // 0x18043df3f: mov edx, r10d
    rdx = t53;

    // 0x18043df42: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3664;

    // 0x18043df49: sub edx, ecx
    rdx = t54;

    // 0x18043df4b: mov r12, qword ptr [rbp - 0x38]
    r12 = v8307;

    // 0x18043df56: mov r9, rcx
    r9 = v10476;

    // 0x18043df5b: mov rdi, rbx
    rdi = v10108;

    // 0x18043df5e: or esi, edi
    rsi = t55;

    // 0x18043df60: lea r11d, [rbx + rax*2]
    r11 = t56;

    // 0x18043df64: sub r11d, esi
    r11 = t57;

    // 0x18043df69: add eax, edi
    rax = t58;

    // 0x18043df6b: mov r8, rbx
    r8 = v10108;

    // 0x18043df6e: mov ebx, eax
    rbx = t58;

    // 0x18043df70: sub eax, esi
    rax = t59;

    // 0x18043df72: mov rsi, r9
    rsi = v10495;

    // 0x18043df7b: mov r15d, eax
    r15 = t59;

    // 0x18043df7e: and eax, r9d
    rax = t60;

    // 0x18043df81: inc r11d
    r11 = t61;

    // 0x18043df84: mov r14d, r11d
    r14 = t61;

    // 0x18043df87: sub r11d, eax
    r11 = t62;

    // 0x18043df8a: mov rax, rsi
    rax = v10545;

    // 0x18043df91: shr r10, 0x1a
    r10 = t63;

    // 0x18043df95: sub r10d, eax
    r10 = t64;

    // 0x18043df9f: mov rax, qword ptr [rbp - 0x118]
    rax = v3417;

    // 0x18043dfa6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5752;

    // 0x18043dfad: sub rax, rdx
    rax = v10628;

    // 0x18043dfb0: mov rsi, qword ptr [rbp - 8]
    rsi = v10054;

    // 0x18043dfb4: or rsi, qword ptr [rbp - 0x78]
    rsi = v9885;

    // 0x18043dfbc: mov rdi, qword ptr [rbp - 0x28]
    rdi = v9435;

    // 0x18043dfc0: or rdi, qword ptr [rbp - 0x50]
    rdi = v9537;

    // 0x18043dfc4: or rdi, rsi
    rdi = v10642;

    // 0x18043dfce: or r13, qword ptr [rbp - 0x58]
    r13 = v9105;

    // 0x18043dfd2: or r13, rdi
    r13 = v10669;

    // 0x18043dfe0: add rax, rdx
    rax = v10630;

    // 0x18043dfea: mov rax, qword ptr [rbp - 0x20]
    rax = v5850;

    // 0x18043dfee: sub rax, qword ptr [rbp - 0x158]
    rax = t65;

    // 0x18043dff5: imul rax, qword ptr [rbp - 0x10]
    rax = v10737;

    // 0x18043e006: mov esi, r8d
    rsi = t66;

    // 0x18043e009: and esi, edi
    rsi = t67;

    // 0x18043e00d: and ebx, edi
    rbx = t68;

    // 0x18043e00f: and r15d, edi
    r15 = t69;

    // 0x18043e015: and r14d, edi
    r14 = t70;

    // 0x18043e018: and r11d, edi
    r11 = t71;

    // 0x18043e01b: mov rax, r8
    rax = v10532;

    // 0x18043e01e: mov r12, r8
    r12 = v10532;

    // 0x18043e021: shr rax, 0x1a
    rax = t72;

    // 0x18043e025: mov edx, eax
    rdx = t73;

    // 0x18043e027: and edx, edi
    rdx = t74;

    // 0x18043e02f: or r8d, eax
    r8 = t75;

    // 0x18043e036: seta dl
    rdx = t76;

    // 0x18043e040: add edx, r10d
    rdx = t77;

    // 0x18043e046: add eax, edx
    rax = t78;

    // 0x18043e048: mov edx, eax
    rdx = t78;

    // 0x18043e04a: and edx, edi
    rdx = t79;

    // 0x18043e04c: sub eax, r8d
    rax = t80;

    // 0x18043e064: mov r9d, r14d
    r9 = t70;

    // 0x18043e067: seta r10b
    r10 = t81;

    // 0x18043e071: seta r14b
    r14 = t82;

    // 0x18043e075: sub eax, r14d
    rax = t83;

    // 0x18043e078: mov ecx, eax
    rcx = t83;

    // 0x18043e07a: and ecx, edi
    rcx = t84;

    // 0x18043e082: lea ecx, [rax + r10]
    rcx = t85;

    // 0x18043e08d: add ecx, esi
    rcx = t86;

    // 0x18043e08f: mov r15d, ecx
    r15 = t86;

    // 0x18043e092: and r15d, edi
    r15 = t87;

    // 0x18043e095: and eax, esi
    rax = t88;

    // 0x18043e09d: seta r13b
    r13 = t89;

    // 0x18043e0a1: add eax, r13d
    rax = t90;

    // 0x18043e0a4: sub ecx, eax
    rcx = t91;

    // 0x18043e0a6: and edi, ecx
    rdi = t92;

    // 0x18043e0a8: shl rcx, 0x1a
    rcx = t93;

    // 0x18043e0ac: or r11, rcx
    r11 = t94;

    // 0x18043e0af: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3664;

    // 0x18043e0ba: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3456;

    // 0x18043e0c1: shr rbx, 0x34
    rbx = t95;

    // 0x18043e0c5: sub ebx, ecx
    rbx = t96;

    // 0x18043e0cd: mov rcx, r12
    rcx = v10821;

    // 0x18043e0d0: shr rcx, 0x34
    rcx = t97;

    // 0x18043e0de: or r12d, ecx
    r12 = t98;

    // 0x18043e0e3: mov r9d, edx
    r9 = t79;

    // 0x18043e0e9: seta cl
    rcx = t99;

    // 0x18043e0f5: sete dl
    rdx = t100;

    // 0x18043e0f8: and edx, dword ptr [rbp - 0xa0]
    rdx = t101;

    // 0x18043e0fe: or edx, ecx
    rdx = t102;

    // 0x18043e10c: sete cl
    rcx = t103;

    // 0x18043e10f: and ecx, r10d
    rcx = t104;

    // 0x18043e118: seta r10b
    r10 = t105;

    // 0x18043e11c: or r10d, ecx
    r10 = t106;

    // 0x18043e128: seta cl
    rcx = t107;

    // 0x18043e12b: add r8d, r14d
    r8 = t108;

    // 0x18043e12e: neg r8d
    r8 = t109;

    // 0x18043e13a: sete sil
    rsi = t110;

    // 0x18043e13e: and esi, r14d
    rsi = t111;

    // 0x18043e141: or esi, ecx
    rsi = t112;

    // 0x18043e148: seta cl
    rcx = t113;

    // 0x18043e14b: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v8388;

    // 0x18043e152: mov r8, qword ptr [rbp - 0x1a0]
    r8 = v8439;

    // 0x18043e159: mov r9, qword ptr [rbp - 0x198]
    r9 = v8716;

    // 0x18043e168: sete dil
    rdi = t114;

    // 0x18043e16c: and edi, r13d
    rdi = t115;

    // 0x18043e16f: or edi, ecx
    rdi = t116;

    // 0x18043e171: add esi, r12d
    rsi = t117;

    // 0x18043e174: add esi, edi
    rsi = t118;

    // 0x18043e176: add ebx, dword ptr [rbp - 0x110]
    rbx = t119;

    // 0x18043e17c: add ebx, edx
    rbx = t120;

    // 0x18043e17e: add ebx, r10d
    rbx = t121;

    // 0x18043e181: sub ebx, esi
    rbx = t122;

    // 0x18043e18d: and rax, r11
    rax = t123;

    // 0x18043e190: shl rbx, 0x34
    rbx = t124;

    // 0x18043e194: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3443;

    // 0x18043e19b: sub rax, rcx
    rax = t125;

    // 0x18043e19e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v10745;

    // 0x18043e1a5: sub rax, rdx
    rax = t126;

    // 0x18043e1a8: add rax, rbx
    rax = t127;

    // 0x18043e1ab: mov r11, qword ptr [rbp - 0x58]
    r11 = v9105;

    // 0x18043e1b3: add rax, rdx
    rax = v11504;

    // 0x18043e1b6: add rcx, rax
    rcx = t128;

    // 0x18043e1b9: neg rax
    rax = t129;

    // 0x18043e1bc: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v10669;

    // 0x18043e1c7: add rax, rcx
    rax = v11536;

    // 0x18043e1ca: mov r10, qword ptr [rbp - 0x108]
    r10 = v4914;

    // 0x18043e1d1: mov rsi, r10
    rsi = v11566;

    // 0x18043e1d4: mov rdi, qword ptr [rbp - 0x90]
    rdi = v3456;

    // 0x18043e1db: sub rsi, rdi
    rsi = t130;

    // 0x18043e1de: imul rsi, qword ptr [rbp - 0x10]
    rsi = v11572;

    // 0x18043e1e3: lea rdx, [rsi + rdi]
    rdx = t131;

    // 0x18043e1e7: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3521;

    // 0x18043e1ee: sub rcx, rdx
    rcx = t132;

    // 0x18043e1f1: imul rcx, qword ptr [rbp - 0xa8]
    rcx = v11588;

    // 0x18043e1f9: mov r8, qword ptr [rbp - 0x98]
    r8 = v3664;

    // 0x18043e200: sub rdi, r8
    rdi = t133;

    // 0x18043e208: mov r9, rdi
    r9 = v11610;

    // 0x18043e20b: mov rdi, r8
    rdi = v11600;

    // 0x18043e20e: sub rdi, rdx
    rdi = t134;

    // 0x18043e211: add rdi, r9
    rdi = v11618;

    // 0x18043e214: add rdx, rcx
    rdx = t135;

    // 0x18043e217: sub rdi, rcx
    rdi = t136;

    // 0x18043e21a: add rcx, rsi
    rcx = t137;

    // 0x18043e221: add rdx, rdi
    rdx = v11634;

    // 0x18043e224: add rcx, rdi
    rcx = v11650;

    // 0x18043e227: neg rcx
    rcx = t138;

    // 0x18043e22e: add rcx, rdx
    rcx = v11662;

    // 0x18043e23b: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v8644;

    // 0x18043e254: mov r9, qword ptr [rbp - 0x148]
    r9 = v3469;

    // 0x18043e25b: add rdx, r9
    rdx = t139;

    // 0x18043e25e: imul rdx, qword ptr [rbp - 0x88]
    rdx = v11714;

    // 0x18043e266: add rdx, rsi
    rdx = t140;

    // 0x18043e269: mov r8, qword ptr [rbp - 0x120]
    r8 = v3495;

    // 0x18043e270: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v3482;

    // 0x18043e277: sub r8, rsi
    r8 = t141;

    // 0x18043e282: mov rdi, r10
    rdi = v11566;

    // 0x18043e285: sub rdi, rsi
    rdi = t142;

    // 0x18043e288: mov r10, qword ptr [rbp - 0x18]
    r10 = v10642;

    // 0x18043e290: add rdi, rsi
    rdi = v11736;

    // 0x18043e29a: add r8, rsi
    r8 = v11736;

    // 0x18043e2a4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2876;

    // 0x18043e2ab: or rdi, qword ptr [rbp - 0x180]
    rdi = v11804;

    // 0x18043e2b9: mov r8, qword ptr [rbp - 0x1e8]
    r8 = v3508;

    // 0x18043e2c0: sub r8, r9
    r8 = t143;

    // 0x18043e2c3: or rdi, qword ptr [rbp - 0x28]
    rdi = v11806;

    // 0x18043e2c7: or rdi, qword ptr [rbp - 0x50]
    rdi = v11834;

    // 0x18043e2cb: or rdi, r10
    rdi = v11841;

    // 0x18043e2ce: imul rdi, r8
    rdi = v11826;

    // 0x18043e2d2: add rdi, r9
    rdi = t144;

    // 0x18043e2db: mov r8, qword ptr [rbp - 0x20]
    r8 = v5850;

    // 0x18043e300: mov r13, qword ptr [rbp - 0x40]
    r13 = v6038;

    // 0x18043e31d: mov r11, qword ptr [rbp - 0xf8]
    r11 = v6013;

    // 0x18043e331: mov r12, r11
    r12 = v11975;

    // 0x18043e353: mov r15, qword ptr [rbp - 0x60]
    r15 = v6190;

    // 0x18043e380: mov r10, qword ptr [rbp - 0x190]
    r10 = v10080;

    // 0x18043e38f: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v2673;

    // 0x18043e39a: mov r8, qword ptr [rbp - 0x188]
    r8 = v10200;

    // 0x18043e3a6: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10427;

    // 0x18043e3b2: mov r8, qword ptr [rbp - 0xe8]
    r8 = v10408;

    // 0x18043e3be: mov r8, qword ptr [rbp - 0x118]
    r8 = v10716;

    // 0x18043e3df: mov rax, qword ptr [rbp - 0x108]
    rax = v11766;

    // 0x18043e3ee: mov rax, qword ptr [rbp - 0x120]
    rax = v11785;

    // 0x18043e3fd: seta al
    rax = t145;

    // 0x18043e415: sete cl
    rcx = t146;

    // 0x18043e465: mov r9, qword ptr [rbp - 0x88]
    r9 = v10178;

    // 0x18043e46c: imul rcx, r9
    rcx = v12339;

    // 0x18043e47b: mov r8, qword ptr [rbp - 0xf0]
    r8 = v5752;

    // 0x18043e495: mov rsi, qword ptr [rbp - 0x1c0]
    rsi = v8522;

    // 0x18043e49e: mov rdx, rsi
    rdx = v12404;

    // 0x18043e4a5: or rax, rdx
    rax = v12378;

    // 0x18043e4c3: or rax, rcx
    rax = v12452;

    // 0x18043e4e2: add rdx, qword ptr [rbp - 0x1f0]
    rdx = t147;

    // 0x18043e4e9: imul rdx, r9
    rdx = v12487;

    // 0x18043e4ed: add rdx, rcx
    rdx = t148;

    // 0x18043e4f8: mov rax, qword ptr [rbp - 0x1f8]
    rax = v3547;

    // 0x18043e4ff: mov rcx, r8
    rcx = v12372;

    // 0x18043e502: sub rcx, rax
    rcx = t149;

    // 0x18043e505: mov r8, qword ptr [rbp - 0x18]
    r8 = v10642;

    // 0x18043e50d: add rcx, rax
    rcx = v12518;

    // 0x18043e522: mov rdx, qword ptr [rbp - 0x200]
    rdx = v3573;

    // 0x18043e529: sub rdx, rcx
    rdx = v12559;

    // 0x18043e531: mov rax, qword ptr [rbp - 0x208]
    rax = v3560;

    // 0x18043e538: sbb rax, rsi
    rax = v12571;

    // 0x18043e53b: mov r13, qword ptr [rbp - 0x80]
    r13 = v10373;

    // 0x18043e543: mov rdi, rax
    rdi = v12583;

    // 0x18043e546: mov rax, r13
    rax = v12581;

    // 0x18043e54c: add rdx, rdi
    rdx = v12587;

    // 0x18043e54f: add rax, rcx
    rax = v12557;

    // 0x18043e567: mov r10, qword ptr [rbp - 0x70]
    r10 = v2857;

    // 0x18043e56e: mov r9, qword ptr [rbp - 0x210]
    r9 = v3599;

    // 0x18043e582: mov rdi, qword ptr [rbp - 0x218]
    rdi = v3586;

    // 0x18043e59c: mov r9, rdi
    r9 = v12674;

    // 0x18043e59f: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v10140;

    // 0x18043e5b4: or rdi, qword ptr [rbp - 0x68]
    rdi = v12695;

    // 0x18043e5bc: imul rdi, rsi
    rdi = v12666;

    // 0x18043e5c3: adc r9, rdx
    r9 = v12652;

    // 0x18043e5f8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v11806;

    // 0x18043e5ff: or rsi, qword ptr [rbp - 0x38]
    rsi = v12786;

    // 0x18043e60d: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3651;

    // 0x18043e614: mov rax, rdx
    rax = v12797;

    // 0x18043e626: add rcx, rax
    rcx = v12801;

    // 0x18043e629: mov r9, qword ptr [rbp - 0x1d0]
    r9 = v8458;

    // 0x18043e630: mov rax, rsi
    rax = v12788;

    // 0x18043e633: imul rax, r9
    rax = v12824;

    // 0x18043e63a: mov rsi, rax
    rsi = v12828;

    // 0x18043e63d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9435;

    // 0x18043e648: mov rdi, rdx
    rdi = v12797;

    // 0x18043e64b: add rax, rcx
    rax = v12844;

    // 0x18043e64e: add rcx, rsi
    rcx = v12840;

    // 0x18043e664: sub rdx, rcx
    rdx = v12884;

    // 0x18043e667: mov rcx, r9
    rcx = v12874;

    // 0x18043e66a: mov r14, qword ptr [rbp - 0x50]
    r14 = v9537;

    // 0x18043e672: sub rdx, rcx
    rdx = v12899;

    // 0x18043e682: add rax, rcx
    rax = v12911;

    // 0x18043e685: mov rdx, r9
    rdx = v12874;

    // 0x18043e688: sub rdx, rcx
    rdx = v12941;

    // 0x18043e68b: mov r15, qword ptr [rbp - 0x78]
    r15 = v9885;

    // 0x18043e693: add rax, rsi
    rax = v12953;

    // 0x18043e696: sub rdx, rsi
    rdx = v12943;

    // 0x18043e699: mov r11, qword ptr [rbp - 8]
    r11 = v10054;

    // 0x18043e6a1: add rdx, rax
    rdx = v12957;

    // 0x18043e6ac: mov rax, qword ptr [rbp - 0x220]
    rax = v3612;

    // 0x18043e6b3: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4166;

    // 0x18043e6ba: sub rcx, rax
    rcx = t150;

    // 0x18043e6c1: add rcx, rax
    rcx = v12998;

    // 0x18043e6c4: mov rax, rcx
    rax = v13014;

    // 0x18043e6d1: mov rdx, qword ptr [rbp - 0x228]
    rdx = v3638;

    // 0x18043e6d8: sub rdx, rcx
    rdx = v13028;

    // 0x18043e6e0: mov r9, qword ptr [rbp - 0x230]
    r9 = v3625;

    // 0x18043e6e7: sbb r9, rsi
    r9 = v13040;

    // 0x18043e6f2: mov rax, r13
    rax = v12581;

    // 0x18043e6fc: add rdx, r9
    rdx = v13068;

    // 0x18043e6ff: add rax, rcx
    rax = v13026;

    // 0x18043e722: mov r10, qword ptr [rbp - 0x238]
    r10 = v3430;

    // 0x18043e729: mov rcx, r10
    rcx = v13127;

    // 0x18043e72c: mov r9, qword ptr [rbp - 0x168]
    r9 = v3365;

    // 0x18043e746: mov r8, qword ptr [rbp - 0x58]
    r8 = v9105;

    // 0x18043e758: sub rax, rdx
    rax = v13165;

    // 0x18043e75f: add rax, rdx
    rax = v13161;

    // 0x18043e76f: mov rdx, rax
    rdx = v13179;

    // 0x18043e775: mov rsi, rdx
    rsi = v13199;

    // 0x18043e782: sub rdx, rcx
    rdx = v13199;

    // 0x18043e78f: add rsi, rdx
    rsi = v13237;

    // 0x18043e796: sub rdx, rsi
    rdx = v13229;

    // 0x18043e7a3: add rdi, rdx
    rdi = v13259;

    // 0x18043e7ad: add rax, r9
    rax = v13131;

    // 0x18043e7b0: add rax, rcx
    rax = v13277;

    // 0x18043e7b3: add rax, rsi
    rax = v13285;

    // 0x18043e7c7: mov r13, r11
    r13 = v12973;

    // 0x18043e7ca: add rcx, rdi
    rcx = v13303;

    // 0x18043e7df: mov r11, qword ptr [rbp - 0x10]
    r11 = v9063;

    // 0x18043e7e3: imul rax, r11
    rax = v13336;

    // 0x18043e7ee: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3664;

    // 0x18043e816: add rsi, rdx
    rsi = v13376;

    // 0x18043e82e: add rcx, qword ptr [rbp - 0xd0]
    rcx = t151;

    // 0x18043e847: imul rcx, r11
    rcx = v13436;

    // 0x18043e85c: sub rcx, rdx
    rcx = v13438;

    // 0x18043e870: sub rcx, rsi
    rcx = v13456;

    // 0x18043e884: sub rcx, rdi
    rcx = v13478;

    // 0x18043e887: mov r8, rdi
    r8 = v13496;

    // 0x18043e89b: sub rcx, rdi
    rcx = v13500;

    // 0x18043e8af: add rax, rdx
    rax = v13344;

    // 0x18043e8b2: add rax, rsi
    rax = v13546;

    // 0x18043e8b5: add rax, r8
    rax = v13554;

    // 0x18043e8b8: add rax, rdi
    rax = v13562;

    // 0x18043e8bb: add rax, r9
    rax = v13570;

    // 0x18043e8d6: pop rbp
    rbp = v2057;

    // 0x1803e6f0f: mov rsp, r12
    rsp = v12095;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12108;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12147;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11558;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11690;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11726;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v12193;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v12206;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11859;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v12353;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v12499;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v12536;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12979;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13022;

    // 0x180002790: mov rbx, r8
    rbx = v13636;

    // 0x180002793: mov rdi, rcx
    rdi = v13644;

    // 0x1800027a0: mov r8, rcx
    r8 = v13644;

    // 0x1800027a3: imul r8, rax
    r8 = t152;

    // 0x1800027a7: mov r13, r8
    r13 = v13820;

    // 0x1800027aa: shr r13, 0x20
    r13 = t153;

    // 0x1800027ae: mov rcx, r8
    rcx = v13820;

    // 0x1800027b1: shr rcx, 0x3c
    rcx = t154;

    // 0x1800027b5: shr r13, cl
    r13 = t155;

    // 0x1800027b8: xor r13, r8
    r13 = t156;

    // 0x1800027bb: imul r13, rax
    r13 = t157;

    // 0x1800027bf: xor r13, rdi
    r13 = t158;

    // 0x1800027d0: imul rax, r13
    rax = t159;

    // 0x1800027de: xor r15, rax
    r15 = t160;

    // 0x180002965: mov rdi, r9
    rdi = v13658;

    // 0x180002974: mov rcx, rdi
    rcx = v13893;

    // 0x180002977: mov r8, rbx
    r8 = v13812;

    // 0x180291f30: mov rax, rcx
    rax = v13915;

    // 0x180002987: pop rbx
    rbx = v13664;

    // 0x180002988: pop rbp
    rbp = v13686;

    // 0x180002989: pop rdi
    rdi = v13630;

    // 0x18000298a: pop rsi
    rsi = v13672;

    // 0x18000298b: pop r12
    r12 = v13666;

    // 0x18000298d: pop r13
    r13 = v13676;

    // 0x18000298f: pop r14
    r14 = v13656;

    // 0x180002991: pop r15
    r15 = v13652;

    // 0x180390143: pop rax
    rax = v13931;

    // 0x18039025e: pop rbx
    rbx = v13970;

    // 0x18039025f: pop rax
    rax = v14059;

    // 0x1803901b4: pop rax
    rax = v14186;

    // 0x1800c7f45: mov rax, qword ptr [r12]
    rax = v14613;

    // 0x180c6b943: mov rbp, rsp
    rbp = v14706;

    // 0x180c6b94d: mov rax, qword ptr [r12]
    rax = v14646;

    // 0x180c6b955: mov rax, qword ptr [r12 + 0x38]
    rax = v13917;

    // 0x180c6b95e: mov rax, qword ptr [r12 + 0x50]
    rax = v14170;

    // 0x180c6b96a: mov rax, qword ptr [r12 + 0x78]
    rax = v13915;

    // 0x180c6b976: mov rax, qword ptr [r12 + 0x80]
    rax = v13646;

    // 0x180c6b982: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v14334;

    // 0x180c6b98a: mov r10, qword ptr [r12 + 0x198]
    r10 = v14667;

    // 0x180c6b9c0: mov rcx, r13
    rcx = v14838;

    // 0x180c6b9d3: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v13988;

    // 0x180c6b9ea: add rax, rdx
    rax = v14883;

    // 0x180c6b9ed: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v13947;

    // 0x180c6b9fc: mov rcx, qword ptr [r12 + 0x138]
    rcx = v13985;

    // 0x180c6ba08: mov rcx, qword ptr [r12 + 0x170]
    rcx = v14347;

    // 0x180c6ba17: mov rcx, qword ptr [r12 + 0x178]
    rcx = v13973;

    // 0x180c6ba3b: mov rdi, rax
    rdi = v14964;

    // 0x180c6ba3e: xor rdi, rsi
    rdi = v14966;

    // 0x180c6ba45: mov rcx, rdi
    rcx = v14977;

    // 0x180c6ba4c: mov rdx, rdi
    rdx = v14977;

    // 0x180c6ba67: mov r8, rax
    r8 = v14964;

    // 0x180c6ba6a: xor r8, rdi
    r8 = v15017;

    // 0x180c6ba71: mov rcx, r8
    rcx = v15028;

    // 0x180c6ba78: mov rsi, r8
    rsi = v15028;

    // 0x180c6ba96: mov r8, rax
    r8 = v14964;

    // 0x180c6ba99: xor r8, rdi
    r8 = v15075;

    // 0x180c6baa0: mov rcx, r8
    rcx = v15086;

    // 0x180c6baa7: mov r9, r8
    r9 = v15086;

    // 0x180c6bae2: mov r8, rax
    r8 = v14964;

    // 0x180c6bae5: xor r8, rdi
    r8 = v15158;

    // 0x180c6baec: mov rcx, r8
    rcx = v15169;

    // 0x180c6baf3: mov r9, r8
    r9 = v15169;

    // 0x180c6bb21: mov r8, r10
    r8 = v14795;

    // 0x180c6bb35: mov r10, rdi
    r10 = v15249;

    // 0x180c6bb41: mov rdx, rax
    rdx = v14964;

    // 0x180c6bb48: mov r9, rax
    r9 = v14964;

    // 0x180c6bbee: imul r9, rax
    r9 = v15562;

    // 0x180c6bc1c: mov r8, qword ptr [rbp - 0x40]
    r8 = v14923;

    // 0x180c6bc20: mov eax, r8d
    rax = t161;

    // 0x180c6bc23: and eax, ecx
    rax = t162;

    // 0x180c6bc25: mov edx, eax
    rdx = t162;

    // 0x180c6bc2a: lea r14d, [r8 + 0x30]
    r14 = t163;

    // 0x180c6bc2e: and r14d, ecx
    r14 = t164;

    // 0x180c6bc31: mov r15, r8
    r15 = v15631;

    // 0x180c6bc34: shr r15, 0x15
    r15 = t165;

    // 0x180c6bc38: mov eax, r15d
    rax = t166;

    // 0x180c6bc3b: and eax, ecx
    rax = t167;

    // 0x180c6bc3d: mov ebx, eax
    rbx = t167;

    // 0x180c6bc45: mov eax, r15d
    rax = t168;

    // 0x180c6bc48: adc eax, 0
    rax = t169;

    // 0x180c6bc4b: mov esi, eax
    rsi = t169;

    // 0x180c6bc4d: shl rax, 0x15
    rax = t170;

    // 0x180c6bc51: or r14, rax
    r14 = t171;

    // 0x180c6bc54: and esi, ecx
    rsi = t172;

    // 0x180c6bc56: mov rdx, r8
    rdx = v15631;

    // 0x180c6bc59: shr rdx, 0x2a
    rdx = t173;

    // 0x180c6bc5d: mov eax, edx
    rax = t174;

    // 0x180c6bc5f: and eax, ecx
    rax = t175;

    // 0x180c6bc63: mov esi, edx
    rsi = t176;

    // 0x180c6bc65: adc esi, 0
    rsi = t177;

    // 0x180c6bc68: mov ebx, esi
    rbx = t177;

    // 0x180c6bc6a: shl rsi, 0x2a
    rsi = t178;

    // 0x180c6bc78: and r14, r12
    r14 = t179;

    // 0x180c6bc7b: or r14, rsi
    r14 = t180;

    // 0x180c6bc7e: and ebx, ecx
    rbx = t181;

    // 0x180c6bc80: mov r12, r8
    r12 = v15631;

    // 0x180c6bc83: shr r12, 0x3f
    r12 = t182;

    // 0x180c6bc89: seta bl
    rbx = t183;

    // 0x180c6bc8c: btr r14, 0x3f
    r14 = t184;

    // 0x180c6bc91: add r14, r10
    r14 = t185;

    // 0x180c6bc94: xor bl, r12b
    rbx = t186;

    // 0x180c6bc97: movzx r10d, bl
    r10 = t187;

    // 0x180c6bc9b: shl r10, 0x3f
    r10 = t188;

    // 0x180c6bc9f: add r14, r10
    r14 = t189;

    // 0x180c6bcba: sub r14, r9
    r14 = t190;

    // 0x180c6bcbd: sub r14, rdi
    r14 = v15895;

    // 0x180c6bcc3: add r9, rdi
    r9 = v15911;

    // 0x180c6bcc6: lea r11d, [r8 + 0x38]
    r11 = t191;

    // 0x180c6bcca: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15616;

    // 0x180c6bcf1: mov r13, qword ptr [rbp - 0x18]
    r13 = v14823;

    // 0x180c6bcf9: and r11d, ecx
    r11 = t192;

    // 0x180c6bd00: adc r15d, 0
    r15 = t193;

    // 0x180c6bd04: mov ebx, r15d
    rbx = t193;

    // 0x180c6bd07: shl r15, 0x15
    r15 = t194;

    // 0x180c6bd0b: or r11, r15
    r11 = t195;

    // 0x180c6bd0e: and ebx, ecx
    rbx = t196;

    // 0x180c6bd13: adc edx, 0
    rdx = t197;

    // 0x180c6bd16: mov ebx, edx
    rbx = t197;

    // 0x180c6bd18: shl rdx, 0x2a
    rdx = t198;

    // 0x180c6bd26: and r11, r15
    r11 = t199;

    // 0x180c6bd29: or r11, rdx
    r11 = t200;

    // 0x180c6bd2c: and ebx, ecx
    rbx = t201;

    // 0x180c6bd30: mov r9, qword ptr [r14 + r9]
    r9 = v10408;

    // 0x180c6bd34: seta al
    rax = t202;

    // 0x180c6bd37: xor al, r12b
    rax = t203;

    // 0x180c6bd3a: btr r11, 0x3f
    r11 = t204;

    // 0x180c6bd3f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v14793;

    // 0x180c6bd46: sub r8, r10
    r8 = v16086;

    // 0x180c6bd49: add r8, r11
    r8 = t205;

    // 0x180c6bd4c: movzx eax, al
    rax = t206;

    // 0x180c6bd4f: shl rax, 0x3f
    rax = t207;

    // 0x180c6bd53: add r8, rax
    r8 = t208;

    // 0x180c6bd59: add rdi, r10
    rdi = v16129;

    // 0x180c6bd60: add rdi, r8
    rdi = v16137;

    // 0x180c6bd94: mov rax, qword ptr [rbp - 0x10]
    rax = v14838;

    // 0x180c6bda3: mov r10, qword ptr [rbp - 0x30]
    r10 = v14866;

    // 0x180c6bda7: lea ebx, [r10 + 0x30]
    rbx = t209;

    // 0x180c6bdab: and ebx, ecx
    rbx = t210;

    // 0x180c6bdad: mov rdx, r10
    rdx = v16227;

    // 0x180c6bdb0: shr rdx, 0x15
    rdx = t211;

    // 0x180c6bdb9: setb al
    rax = t212;

    // 0x180c6bdbc: add edx, eax
    rdx = t213;

    // 0x180c6bdbe: mov rsi, rdx
    rsi = v16267;

    // 0x180c6bdc1: shl rsi, 0x15
    rsi = t214;

    // 0x180c6bdc5: or rbx, rsi
    rbx = t215;

    // 0x180c6bdc8: mov rsi, r10
    rsi = v16227;

    // 0x180c6bdcb: shr rsi, 0x2a
    rsi = t216;

    // 0x180c6bdd8: sete r8b
    r8 = t217;

    // 0x180c6bddc: and r8d, eax
    r8 = t218;

    // 0x180c6bddf: add r8d, esi
    r8 = t219;

    // 0x180c6bde2: or edx, r8d
    rdx = t220;

    // 0x180c6bde5: shl r8, 0x2a
    r8 = t221;

    // 0x180c6bde9: and rbx, r15
    rbx = t222;

    // 0x180c6bdec: or rbx, r8
    rbx = t223;

    // 0x180c6bdef: shr r10, 0x3f
    r10 = t224;

    // 0x180c6bdf9: sete dl
    rdx = t225;

    // 0x180c6bdfc: and al, dl
    rax = t226;

    // 0x180c6bdfe: xor al, r10b
    rax = t227;

    // 0x180c6be01: movzx eax, al
    rax = t228;

    // 0x180c6be04: shl rax, 0x3f
    rax = t229;

    // 0x180c6be08: btr rbx, 0x3f
    rbx = t230;

    // 0x180c6be0d: or rbx, rax
    rbx = t231;

    // 0x180c6be14: mov r10, r9
    r10 = v16070;

    // 0x180c6be24: mov r8, r9
    r8 = v16070;

    // 0x180c6be2f: mov r12, rdi
    r12 = v16159;

    // 0x180c6be32: mov r9, rdi
    r9 = v16159;

    // 0x180c6be5e: or rsi, rax
    rsi = v16569;

    // 0x180c6bed6: or rsi, r9
    rsi = v16774;

    // 0x180c6bed9: mov rax, qword ptr [rbp - 0x28]
    rax = v16070;

    // 0x180c6bee1: mov r9, qword ptr [rbp - 0x40]
    r9 = v16159;

    // 0x180c6bf2a: btr rsi, 0x3f
    rsi = v16781;

    // 0x180c6bf2f: or rsi, rax
    rsi = v16923;

    // 0x180c6bf3c: mov rdx, rsi
    rdx = v16933;

    // 0x180c6bf3f: mov r8, rsi
    r8 = v16933;

    // 0x180c6bf42: xor rdx, rax
    rdx = v16940;

    // 0x180c6bf49: mov rcx, rdx
    rcx = v16953;

    // 0x180c6bf50: mov rsi, rdx
    rsi = v16953;

    // 0x180c6bf61: mov rdi, rsi
    rdi = v16989;

    // 0x180c6bf6e: mov rdx, r8
    rdx = v16944;

    // 0x180c6bf71: xor rdx, rax
    rdx = v16995;

    // 0x180c6bf78: mov rcx, rdx
    rcx = v17006;

    // 0x180c6bf7f: mov rsi, rdx
    rsi = v17006;

    // 0x180c6bf93: mov r9, rdi
    r9 = v16993;

    // 0x180c6bfad: mov rsi, r8
    rsi = v16944;

    // 0x180c6bfb4: xor rsi, rax
    rsi = v17064;

    // 0x180c6bfbb: mov rcx, rsi
    rcx = v17086;

    // 0x180c6bfc2: mov rdi, rsi
    rdi = v17086;

    // 0x180c6bfec: or rcx, rdx
    rcx = v17057;

    // 0x180c6bffc: mov rsi, r8
    rsi = v16944;

    // 0x180c6bfff: xor rsi, rdx
    rsi = v17169;

    // 0x180c6c006: mov rcx, rsi
    rcx = v17180;

    // 0x180c6c00d: mov rdi, rsi
    rdi = v17180;

    // 0x180c6c03c: mov rax, qword ptr [rbp - 0x58]
    rax = v14793;

    // 0x180c6c040: mov rsi, qword ptr [rbp - 0x68]
    rsi = v16183;

    // 0x180c6c047: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16212;

    // 0x180c6c04b: sub rsi, rdi
    rsi = v17263;

    // 0x180c6c04e: add rsi, rbx
    rsi = t232;

    // 0x180c6c051: mov rdx, qword ptr [rbp - 0x20]
    rdx = t233;

    // 0x180c6c055: imul rdx, rcx
    rdx = v17289;

    // 0x180c6c059: add rsi, rdx
    rsi = t234;

    // 0x180c6c05c: mov r8, rsi
    r8 = v17295;

    // 0x180c6c05f: mov rcx, qword ptr [rbp - 8]
    rcx = v16163;

    // 0x180c6c066: add rcx, rdi
    rcx = v17307;

    // 0x180c6c069: mov r12, rcx
    r12 = v17315;

    // 0x180c6c076: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16070;

    // 0x180c6c07a: mov rdx, rdi
    rdx = v17327;

    // 0x180c6c07d: xor rdx, rax
    rdx = v17325;

    // 0x180c6c084: mov rcx, rdx
    rcx = v17338;

    // 0x180c6c08b: mov rsi, rdx
    rsi = v17338;

    // 0x180c6c09a: add r12, r8
    r12 = v17323;

    // 0x180c6c0a4: mov r11, rsi
    r11 = v17386;

    // 0x180c6c0b1: mov rsi, rdi
    rsi = v17327;

    // 0x180c6c0b4: mov r9, rdi
    r9 = v17327;

    // 0x180c6c0b7: xor rsi, rdx
    rsi = v17392;

    // 0x180c6c0be: mov rcx, rsi
    rcx = v17405;

    // 0x180c6c0c5: mov rax, rsi
    rax = v17405;

    // 0x180c6c0d9: mov r8, r9
    r8 = v17396;

    // 0x180c6c0dc: mov r10, r9
    r10 = v17396;

    // 0x180c6c0df: xor r8, rdi
    r8 = v17434;

    // 0x180c6c0e6: mov rcx, r8
    rcx = v17447;

    // 0x180c6c0ed: mov r9, r8
    r9 = v17447;

    // 0x180c6c11f: mov rdi, r10
    rdi = v17438;

    // 0x180c6c122: xor rdi, rsi
    rdi = v17514;

    // 0x180c6c129: mov rcx, rdi
    rcx = v17525;

    // 0x180c6c130: mov r8, rdi
    r8 = v17525;

    // 0x180c6c148: mov rcx, r11
    rcx = v17565;

    // 0x180c6c185: mov r8, r10
    r8 = v17438;

    // 0x180c6c188: xor r8, rdi
    r8 = v17650;

    // 0x180c6c18f: mov rcx, r8
    rcx = v17661;

    // 0x180c6c196: mov r11, r8
    r11 = v17661;

    // 0x180c6c1d1: mov r13, qword ptr [rbp - 0x48]
    r13 = v14949;

    // 0x180c6c1d5: mov rax, r13
    rax = v17746;

    // 0x180c6c1d8: xor rax, rdi
    rax = t235;

    // 0x180c6c1db: imul rax, rdi
    rax = t236;

    // 0x180c6c1df: mov rcx, rax
    rcx = v17757;

    // 0x180c6c1e2: shr rcx, 0x3c
    rcx = t237;

    // 0x180c6c1e6: mov rsi, rax
    rsi = v17757;

    // 0x180c6c1e9: shr rsi, 0x20
    rsi = t238;

    // 0x180c6c1ed: shr rsi, cl
    rsi = t239;

    // 0x180c6c1f0: xor rsi, rax
    rsi = t240;

    // 0x180c6c1fd: mov r11, r13
    r11 = v17746;

    // 0x180c6c200: xor r11, r8
    r11 = t241;

    // 0x180c6c203: imul r11, r8
    r11 = t242;

    // 0x180c6c207: mov rcx, r11
    rcx = v17804;

    // 0x180c6c20a: shr rcx, 0x3c
    rcx = t243;

    // 0x180c6c20e: mov rax, r11
    rax = v17804;

    // 0x180c6c211: shr rax, 0x20
    rax = t244;

    // 0x180c6c215: shr rax, cl
    rax = t245;

    // 0x180c6c218: imul rsi, rdi
    rsi = t246;

    // 0x180c6c21c: xor rax, r11
    rax = t247;

    // 0x180c6c21f: imul rax, r8
    rax = t248;

    // 0x180c6c223: xor rsi, rax
    rsi = t249;

    // 0x180c6c230: mov r8, r13
    r8 = v17746;

    // 0x180c6c233: xor r8, rdi
    r8 = t250;

    // 0x180c6c236: imul r8, rdi
    r8 = t251;

    // 0x180c6c23a: mov rcx, r8
    rcx = v17866;

    // 0x180c6c23d: shr rcx, 0x3c
    rcx = t252;

    // 0x180c6c241: mov r11, r8
    r11 = v17866;

    // 0x180c6c244: shr r11, 0x20
    r11 = t253;

    // 0x180c6c248: shr r11, cl
    r11 = t254;

    // 0x180c6c255: xor rcx, rsi
    rcx = t255;

    // 0x180c6c258: xor r11, r8
    r11 = t256;

    // 0x180c6c25b: imul r11, rdi
    r11 = t257;

    // 0x180c6c25f: xor r11, rax
    r11 = t258;

    // 0x180c6c26c: xor rsi, r11
    rsi = t259;

    // 0x180c6c26f: mov rdi, qword ptr [rbp - 0x90]
    rdi = v15536;

    // 0x180c6c281: imul r15, rdx
    r15 = v17606;

    // 0x180c6c285: mov r10, qword ptr [rbp - 0x50]
    r10 = v14795;

    // 0x180c6c28c: mov r11, qword ptr [rbp - 0x18]
    r11 = v14823;

    // 0x180c6c29a: mov r14, qword ptr [rbp - 0x20]
    r14 = v17585;

    // 0x180c6c2b2: or rsi, rcx
    rsi = t260;

    // 0x180c6c2b5: sete bl
    rbx = t261;

    // 0x180c6c2c2: mov rdi, r13
    rdi = v17746;

    // 0x180c6c2c5: xor rdi, rsi
    rdi = t262;

    // 0x180c6c2c8: imul rdi, rsi
    rdi = t263;

    // 0x180c6c2cc: mov rcx, rdi
    rcx = v18027;

    // 0x180c6c2cf: shr rcx, 0x3c
    rcx = t264;

    // 0x180c6c2d3: mov r8, rdi
    r8 = v18027;

    // 0x180c6c2d6: shr r8, 0x20
    r8 = t265;

    // 0x180c6c2da: shr r8, cl
    r8 = t266;

    // 0x180c6c2dd: xor r8, rdi
    r8 = t267;

    // 0x180c6c2e0: imul r8, rsi
    r8 = t268;

    // 0x180c6c2e7: xor r8, rax
    r8 = t269;

    // 0x180c6c2f9: sete sil
    rsi = t270;

    // 0x180c6c2fd: mov rbx, rsi
    rbx = v18098;

    // 0x180c6c30a: mov rdi, r13
    rdi = v17746;

    // 0x180c6c30d: xor rdi, rsi
    rdi = t271;

    // 0x180c6c310: imul rdi, rsi
    rdi = t272;

    // 0x180c6c314: mov rcx, rdi
    rcx = v18113;

    // 0x180c6c317: shr rcx, 0x3c
    rcx = t273;

    // 0x180c6c31b: mov r8, rdi
    r8 = v18113;

    // 0x180c6c31e: shr r8, 0x20
    r8 = t274;

    // 0x180c6c322: shr r8, cl
    r8 = t275;

    // 0x180c6c32f: xor r8, rdi
    r8 = t276;

    // 0x180c6c332: imul r8, rsi
    r8 = t277;

    // 0x180c6c336: xor r8, rax
    r8 = t278;

    // 0x180c6c33d: lea rax, [r14 + r8]
    rax = t279;

    // 0x180c6c341: sub rax, rdx
    rax = v18191;

    // 0x180c6c34e: add r9, rax
    r9 = t280;

    // 0x180c6c355: add r9, rdx
    r9 = v18003;

    // 0x180c6c362: mov r13, qword ptr [rbp - 0x80]
    r13 = v14780;

    // 0x180c6c366: mov rdi, r13
    rdi = v18225;

    // 0x180c6c369: xor rdi, rdx
    rdi = t281;

    // 0x180c6c36c: imul rdi, rdx
    rdi = t282;

    // 0x180c6c370: mov rcx, rdi
    rcx = v18236;

    // 0x180c6c373: shr rcx, 0x3c
    rcx = t283;

    // 0x180c6c377: mov rax, rdi
    rax = v18236;

    // 0x180c6c37a: shr rax, 0x20
    rax = t284;

    // 0x180c6c37e: shr rax, cl
    rax = t285;

    // 0x180c6c381: xor rax, rdi
    rax = t286;

    // 0x180c6c38e: mov r11, r13
    r11 = v18225;

    // 0x180c6c391: xor r11, rdi
    r11 = t287;

    // 0x180c6c394: imul r11, rdi
    r11 = t288;

    // 0x180c6c398: mov rcx, r11
    rcx = v18283;

    // 0x180c6c39b: shr rcx, 0x3c
    rcx = t289;

    // 0x180c6c39f: mov r8, r11
    r8 = v18283;

    // 0x180c6c3a2: shr r8, 0x20
    r8 = t290;

    // 0x180c6c3a6: shr r8, cl
    r8 = t291;

    // 0x180c6c3a9: imul rax, rdx
    rax = t292;

    // 0x180c6c3ad: xor r8, r11
    r8 = t293;

    // 0x180c6c3b0: imul r8, rdi
    r8 = t294;

    // 0x180c6c3b4: xor rax, r8
    rax = t295;

    // 0x180c6c3c1: mov rdi, r13
    rdi = v18225;

    // 0x180c6c3c4: xor rdi, rdx
    rdi = t296;

    // 0x180c6c3c7: imul rdi, rdx
    rdi = t297;

    // 0x180c6c3cb: mov rcx, rdi
    rcx = v18345;

    // 0x180c6c3ce: shr rcx, 0x3c
    rcx = t298;

    // 0x180c6c3d2: mov r11, rdi
    r11 = v18345;

    // 0x180c6c3d5: shr r11, 0x20
    r11 = t299;

    // 0x180c6c3d9: shr r11, cl
    r11 = t300;

    // 0x180c6c3e6: xor rcx, rax
    rcx = t301;

    // 0x180c6c3e9: xor r11, rdi
    r11 = t302;

    // 0x180c6c3ec: imul r11, rdx
    r11 = t303;

    // 0x180c6c3f0: xor r11, r8
    r11 = t304;

    // 0x180c6c3fd: xor rdx, r11
    rdx = t305;

    // 0x180c6c403: mov r10, qword ptr [rbp - 0x38]
    r10 = v15616;

    // 0x180c6c40a: sub r14, r9
    r14 = v17985;

    // 0x180c6c428: or rdx, rcx
    rdx = t306;

    // 0x180c6c42b: sete dl
    rdx = t307;

    // 0x180c6c438: mov r11, r13
    r11 = v18225;

    // 0x180c6c43b: xor r11, rdi
    r11 = t308;

    // 0x180c6c43e: imul r11, rdi
    r11 = t309;

    // 0x180c6c442: mov rcx, r11
    rcx = v18476;

    // 0x180c6c445: shr rcx, 0x3c
    rcx = t310;

    // 0x180c6c449: mov rbx, r11
    rbx = v18476;

    // 0x180c6c44c: shr rbx, 0x20
    rbx = t311;

    // 0x180c6c450: shr rbx, cl
    rbx = t312;

    // 0x180c6c453: xor rbx, r11
    rbx = t313;

    // 0x180c6c456: imul rbx, rdi
    rbx = t314;

    // 0x180c6c45a: and dl, r10b
    rdx = t315;

    // 0x180c6c45d: xor rbx, r8
    rbx = t316;

    // 0x180c6c47e: sete r11b
    r11 = t317;

    // 0x180c6c482: mov rax, r11
    rax = v18551;

    // 0x180c6c48f: xor r13, rbx
    r13 = t318;

    // 0x180c6c492: imul r13, rbx
    r13 = t319;

    // 0x180c6c496: mov rcx, r13
    rcx = v18564;

    // 0x180c6c499: shr rcx, 0x3c
    rcx = t320;

    // 0x180c6c49d: mov r11, r13
    r11 = v18564;

    // 0x180c6c4a0: shr r11, 0x20
    r11 = t321;

    // 0x180c6c4a4: shr r11, cl
    r11 = t322;

    // 0x180c6c4ac: mov r12, rax
    r12 = v18595;

    // 0x180c6c4b3: xor r11, r13
    r11 = t323;

    // 0x180c6c4b6: imul r11, rbx
    r11 = t324;

    // 0x180c6c4ba: xor r11, r8
    r11 = t325;

    // 0x180c6c4bd: mov rax, qword ptr [rbp - 8]
    rax = v17565;

    // 0x180c6c4c1: sub r11, rax
    r11 = t326;

    // 0x180c6c4c4: mov rcx, r11
    rcx = v18635;

    // 0x180c6c4c7: sub rcx, r9
    rcx = v18643;

    // 0x180c6c4ca: sub rcx, r15
    rcx = t327;

    // 0x180c6c4cd: sub rcx, rsi
    rcx = v18653;

    // 0x180c6c4da: add rdx, rcx
    rdx = t328;

    // 0x180c6c4dd: mov r13, qword ptr [rbp - 0x30]
    r13 = v17241;

    // 0x180c6c4ee: mov r10, qword ptr [rbp - 0x60]
    r10 = v16944;

    // 0x180c6c4f2: xor r10, rbx
    r10 = v18688;

    // 0x180c6c4f9: mov rcx, r10
    rcx = v18699;

    // 0x180c6c500: mov r8, r10
    r8 = v18699;

    // 0x180c6c51f: sub r14, rsi
    r14 = v18750;

    // 0x180c6c522: sub r14, rdx
    r14 = v18758;

    // 0x180c6c532: mov rcx, qword ptr [rbp - 0x78]
    rcx = v14728;

    // 0x180c6c541: add r15, r9
    r15 = v18799;

    // 0x180c6c544: add r15, rsi
    r15 = v18807;

    // 0x180c6c547: add r15, rdx
    r15 = v18815;

    // 0x180c6c557: mov r14, r13
    r14 = v18681;

    // 0x180c6c55e: add rax, rbx
    rax = v18833;

    // 0x180c6c561: mov rbx, rax
    rbx = v18847;

    // 0x180c6c568: mov r9, qword ptr [rbp - 0x70]
    r9 = v14741;

    // 0x180c6c56c: mov rcx, qword ptr [rbp - 0x40]
    rcx = v16159;

    // 0x180c6c570: sub r9, rcx
    r9 = v18868;

    // 0x180c6c573: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18144;

    // 0x180c6c577: mov r13, qword ptr [rbp - 0xa0]
    r13 = v17965;

    // 0x180c6c57e: or rsi, r13
    rsi = v18882;

    // 0x180c6c581: mov rax, rsi
    rax = v18884;

    // 0x180c6c588: mov rdx, rdi
    rdx = v18549;

    // 0x180c6c58b: sub rdx, rcx
    rdx = v18897;

    // 0x180c6c58e: sub rdx, rax
    rdx = v18899;

    // 0x180c6c591: sub r9, rax
    r9 = v18872;

    // 0x180c6c594: add rax, rcx
    rax = v18870;

    // 0x180c6c597: mov r12, qword ptr [rbp - 0x98]
    r12 = v18439;

    // 0x180c6c5a2: add rax, rdx
    rax = v18933;

    // 0x180c6c5a5: sub r9, rdx
    r9 = v18915;

    // 0x180c6c5a8: mov r10, r14
    r10 = v18841;

    // 0x180c6c5ab: mov r15, qword ptr [rbp - 0x48]
    r15 = v18595;

    // 0x180c6c5af: or r10, r15
    r10 = v18955;

    // 0x180c6c5ba: add r9, rax
    r9 = v18937;

    // 0x180c6c5bd: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14609;

    // 0x180c6c5cb: mov r9, qword ptr [rbp - 0xc8]
    r9 = v14767;

    // 0x180c6c5d2: sub r9, rdi
    r9 = v19011;

    // 0x180c6c5d5: mov rdx, rsi
    rdx = v18884;

    // 0x180c6c5e6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v16070;

    // 0x180c6c5ee: add rdi, rdx
    rdi = v19023;

    // 0x180c6c5f1: sub rax, rdi
    rax = v19031;

    // 0x180c6c5f8: add rdx, rax
    rdx = v19051;

    // 0x180c6c5fb: sub r9, rdx
    r9 = v19013;

    // 0x180c6c5fe: mov rdx, rbx
    rdx = v19029;

    // 0x180c6c601: sub rdx, rdi
    rdx = v19071;

    // 0x180c6c604: sub rdx, rax
    rdx = v19073;

    // 0x180c6c607: add rax, rdi
    rax = v19035;

    // 0x180c6c60e: sub r9, rdx
    r9 = v19063;

    // 0x180c6c611: add rax, rdx
    rax = v19097;

    // 0x180c6c61c: add rax, r9
    rax = v19117;

    // 0x180c6c623: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15876;

    // 0x180c6c62a: sub rdx, rbx
    rdx = v19151;

    // 0x180c6c63a: mov r9, qword ptr [rbp - 0xa8]
    r9 = v17637;

    // 0x180c6c644: or r9, qword ptr [rbp - 0x90]
    r9 = v15536;

    // 0x180c6c64b: imul r9, rdx
    r9 = v19153;

    // 0x180c6c64f: add r9, rbx
    r9 = v19194;

    // 0x180c6c652: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14780;

    // 0x180c6c656: sub rdx, r9
    rdx = t329;

    // 0x180c6c659: mov rax, r12
    rax = v18931;

    // 0x180c6c65c: or rax, r15
    rax = v18955;

    // 0x180c6c65f: or rax, rsi
    rax = v18884;

    // 0x180c6c666: mov rdi, qword ptr [rbp - 0x40]
    rdi = v16159;

    // 0x180c6c66d: sub rdi, rsi
    rdi = v19238;

    // 0x180c6c670: sub rdx, rsi
    rdx = v19208;

    // 0x180c6c673: add rsi, r9
    rsi = v19198;

    // 0x180c6c67a: sub rdx, rdi
    rdx = v19254;

    // 0x180c6c67d: add rsi, rdi
    rsi = v19262;

    // 0x180c6c684: add rsi, rdx
    rsi = v19282;

    // 0x180c6c69c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v14910;

    // 0x180c6c6a3: mov r9, qword ptr [rbp - 0x58]
    r9 = v14793;

    // 0x180c6c6ad: mov rdi, rsi
    rdi = v19334;

    // 0x180c6c6bd: or rax, r14
    rax = v18841;

    // 0x180c6c6d4: add rsi, rax
    rsi = v19375;

    // 0x180c6c6f0: mov r15, qword ptr [rbp - 0x20]
    r15 = v17585;

    // 0x180c6c6f4: sub r15, rdx
    r15 = v19416;

    // 0x180c6c6f7: mov rsi, r15
    rsi = v19418;

    // 0x180c6c715: imul rdi, qword ptr [rbp - 0x10]
    rdi = v19446;

    // 0x180c6c72b: mov rax, qword ptr [rbp - 0x18]
    rax = v18144;

    // 0x180c6c733: sub rdi, rsi
    rdi = v19448;

    // 0x180c6c747: sub r15, rcx
    r15 = v19418;

    // 0x180c6c75b: sub rdi, r10
    rdi = v19472;

    // 0x180c6c76f: mov r14, qword ptr [rbp - 0xd8]
    r14 = v14936;

    // 0x180c6c788: add r13, r14
    r13 = v19538;

    // 0x180c6c795: imul rax, r14
    rax = t330;

    // 0x180c6c7a7: add r14, rax
    r14 = v19560;

    // 0x180c6c7af: add r14, r13
    r14 = v19550;

    // 0x180c6c7b2: mov r12, qword ptr [rbp - 0x88]
    r12 = v14609;

    // 0x180c6c7c1: add rcx, rdx
    rcx = v19412;

    // 0x180c6c7c4: sub r11, rcx
    r11 = v18635;

    // 0x180c6c7c7: sub r11, r9
    r11 = v19611;

    // 0x180c6c7d4: add rax, r11
    rax = t331;

    // 0x180c6c7d7: mov r14, qword ptr [rbp - 0x48]
    r14 = v18595;

    // 0x180c6c7df: mov rdx, r15
    rdx = v19494;

    // 0x180c6c7e2: sub rdx, r9
    rdx = v19643;

    // 0x180c6c7e5: sub rdx, rax
    rdx = v19645;

    // 0x180c6c7e8: mov r11, rdx
    r11 = v19653;

    // 0x180c6c7fb: add rcx, qword ptr [rbp - 0x60]
    rcx = v18786;

    // 0x180c6c7ff: add rcx, r9
    rcx = v19681;

    // 0x180c6c802: add rcx, rax
    rcx = v19689;

    // 0x180c6c812: mov r8, qword ptr [rbp - 0x30]
    r8 = v18841;

    // 0x180c6c81a: add rax, rdx
    rax = v19707;

    // 0x180c6c857: add rax, qword ptr [rbp - 0x68]
    rax = t332;

    // 0x180c6c86d: imul rax, qword ptr [rbp - 0x10]
    rax = v19795;

    // 0x180c6c879: sub rdi, rbx
    rdi = v19516;

    // 0x180c6c88d: sub rdi, rcx
    rdi = v19809;

    // 0x180c6c8a1: add rsi, rax
    rsi = v19801;

    // 0x180c6c8a4: add rsi, r10
    rsi = v19853;

    // 0x180c6c8a7: add rsi, rbx
    rsi = v19861;

    // 0x180c6c8aa: add rsi, rcx
    rsi = v19869;

    // 0x180c6c8ad: add rsi, rdx
    rsi = v19877;

    // 0x180c6c8c8: pop rbp
    rbp = v13973;

    // 0x18039bf06: mov rsp, r12
    rsp = v19590;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v13976;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18979;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19132;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19294;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v13648;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13991;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13988;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19383;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14183;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v13982;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v13979;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v13985;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v19582;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v13973;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v13933;

    // 0x180002790: mov rbx, r8
    rbx = v19943;

    // 0x180002793: mov rdi, rcx
    rdi = v19951;

    // 0x1800027a0: mov r8, rcx
    r8 = v19951;

    // 0x1800027a7: mov r13, r8
    r13 = v20127;

    // 0x1800027ae: mov rcx, r8
    rcx = v20127;

    // 0x1800027b8: xor r13, r8
    r13 = v20149;

    // 0x1800027bf: xor r13, rdi
    r13 = v20163;

    // 0x1800027de: xor r15, rax
    r15 = v20182;

    // 0x180002965: mov rdi, r9
    rdi = v19965;

    // 0x180002974: mov rcx, rdi
    rcx = v20200;

    // 0x180002977: mov r8, rbx
    r8 = v20119;

    // 0x180291f30: mov rax, rcx
    rax = v20222;

    // 0x180002987: pop rbx
    rbx = v19971;

    // 0x180002988: pop rbp
    rbp = v19993;

    // 0x180002989: pop rdi
    rdi = v19937;

    // 0x18000298a: pop rsi
    rsi = v19979;

    // 0x18000298b: pop r12
    r12 = v19973;

    // 0x18000298d: pop r13
    r13 = v19983;

    // 0x18000298f: pop r14
    r14 = v19963;

    // 0x180002991: pop r15
    r15 = v19959;

    // 0x180390143: pop rax
    rax = v20238;

    // 0x18039025e: pop rbx
    rbx = v20277;

    // 0x18039025f: pop rax
    rax = v20366;

    // 0x1803901b4: pop rax
    rax = v20493;

    // 0x1814f913d: mov rax, qword ptr [r12]
    rax = v20920;

    // 0x1806f7936: mov rbp, rsp
    rbp = v21013;

    // 0x1806f7939: sub rsp, 0x108
    rsp = 0x7fff001fed28;

    // 0x1806f7940: mov rax, qword ptr [r12]
    rax = v20953;

    // 0x1806f794b: mov rax, qword ptr [r12 + 8]
    rax = v20283;

    // 0x1806f7954: mov rax, qword ptr [r12 + 0x38]
    rax = v20224;

    // 0x1806f795d: mov rax, qword ptr [r12 + 0x50]
    rax = v20477;

    // 0x1806f7969: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v20641;

    // 0x1806f7971: mov rcx, r12
    rcx = v20916;

    // 0x1806f7974: mov r12, qword ptr [r12 + 0x198]
    r12 = v20974;

    // 0x1806f799c: mov r11, rsi
    r11 = v21119;

    // 0x1806f79a6: mov r9, r10
    r9 = v21123;

    // 0x1806f79ac: mov rsi, r9
    rsi = v21127;

    // 0x1806f79bf: mov rdx, qword ptr [rcx + 0x78]
    rdx = v20222;

    // 0x1806f79cb: mov rsi, r11
    rsi = v21121;

    // 0x1806f79d5: add rax, r8
    rax = v21185;

    // 0x1806f79dc: mov rdx, qword ptr [rcx + 0x80]
    rdx = v19953;

    // 0x1806f79ea: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v20298;

    // 0x1806f79f8: mov r15, qword ptr [rcx + 0xb8]
    r15 = v20295;

    // 0x1806f79ff: mov rdx, qword ptr [rcx + 0x120]
    rdx = v20286;

    // 0x1806f7a0d: mov rdx, qword ptr [rcx + 0x138]
    rdx = v20292;

    // 0x1806f7a1b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v20654;

    // 0x1806f7a26: mov rdx, qword ptr [rcx + 0x190]
    rdx = v20240;

    // 0x1806f7a81: setb bl
    rbx = t333;

    // 0x1806f7a98: mov r14, r9
    r14 = v21127;

    // 0x1806f7a9e: sub r14, r11
    r14 = v21380;

    // 0x1806f7ab1: add rax, r11
    rax = v21406;

    // 0x1806f7ab8: add rax, r13
    rax = v21414;

    // 0x1806f7ae6: mov r11, rcx
    r11 = v21436;

    // 0x1806f7b04: or r13, r11
    r13 = v21460;

    // 0x1806f7b2d: mov r11, rax
    r11 = v21569;

    // 0x1806f7b3d: add r11, rcx
    r11 = v21587;

    // 0x1806f7b43: mov r13, qword ptr [rbp - 0x18]
    r13 = v21121;

    // 0x1806f7b4b: sub rax, r11
    rax = v21612;

    // 0x1806f7b64: mov rsi, rdx
    rsi = v21655;

    // 0x1806f7b67: add r11, r14
    r11 = v21440;

    // 0x1806f7b7a: sub rcx, rax
    rcx = v21676;

    // 0x1806f7b8d: add r11, rax
    r11 = v21702;

    // 0x1806f7b98: add r11, rdx
    r11 = v21710;

    // 0x1806f7bcd: or bl, sil
    rbx = t333;

    // 0x1806f7bd3: imul rdx, rcx
    rdx = v21772;

    // 0x1806f7bf8: mov r9, r11
    r9 = v21743;

    // 0x1806f7bfb: xor r9, rdi
    r9 = v21821;

    // 0x1806f7c02: mov rcx, r9
    rcx = v21832;

    // 0x1806f7c09: mov rdx, r9
    rdx = v21832;

    // 0x1806f7c38: mov r9, r11
    r9 = v21743;

    // 0x1806f7c3b: xor r9, rax
    r9 = v21893;

    // 0x1806f7c42: mov rcx, r9
    rcx = v21904;

    // 0x1806f7c49: mov rbx, r9
    rbx = v21904;

    // 0x1806f7c5d: mov r10, r11
    r10 = v21743;

    // 0x1806f7c60: mov r14, r11
    r14 = v21743;

    // 0x1806f7c63: xor r10, rdi
    r10 = v21933;

    // 0x1806f7c6a: mov rcx, r10
    rcx = v21946;

    // 0x1806f7c71: mov r11, r10
    r11 = v21946;

    // 0x1806f7cc6: mov r10, r14
    r10 = v21937;

    // 0x1806f7ccd: xor r10, rdi
    r10 = v22061;

    // 0x1806f7cd4: mov rcx, r10
    rcx = v22083;

    // 0x1806f7cdb: mov r11, r10
    r11 = v22083;

    // 0x1806f7d1b: mov r9, r14
    r9 = v21937;

    // 0x1806f7d1e: xor r9, rdi
    r9 = v22175;

    // 0x1806f7d25: mov rcx, r9
    rcx = v22186;

    // 0x1806f7d2c: mov r10, r9
    r10 = v22186;

    // 0x1806f7d60: mov rsi, rcx
    rsi = v22267;

    // 0x1806f7d71: mov rdx, r15
    rdx = v21238;

    // 0x1806f7d74: xor rdx, r11
    rdx = t334;

    // 0x1806f7d77: imul rdx, r11
    rdx = t335;

    // 0x1806f7d7b: mov rcx, rdx
    rcx = v22298;

    // 0x1806f7d7e: shr rcx, 0x3c
    rcx = t336;

    // 0x1806f7d82: mov r9, rdx
    r9 = v22298;

    // 0x1806f7d85: shr r9, 0x20
    r9 = t337;

    // 0x1806f7d89: shr r9, cl
    r9 = t338;

    // 0x1806f7d8c: xor r9, rdx
    r9 = t339;

    // 0x1806f7d99: mov r10, r15
    r10 = v21238;

    // 0x1806f7d9c: xor r10, rdi
    r10 = t340;

    // 0x1806f7d9f: imul r10, rdi
    r10 = t341;

    // 0x1806f7da3: mov rcx, r10
    rcx = v22345;

    // 0x1806f7da6: shr rcx, 0x3c
    rcx = t342;

    // 0x1806f7daa: mov rdx, r10
    rdx = v22345;

    // 0x1806f7dad: shr rdx, 0x20
    rdx = t343;

    // 0x1806f7db1: shr rdx, cl
    rdx = t344;

    // 0x1806f7db4: imul r9, r11
    r9 = t345;

    // 0x1806f7db8: xor rdx, r10
    rdx = t346;

    // 0x1806f7dbb: imul rdx, rdi
    rdx = t347;

    // 0x1806f7dbf: xor r9, rdx
    r9 = t348;

    // 0x1806f7dcc: mov r10, r15
    r10 = v21238;

    // 0x1806f7dcf: xor r10, rdi
    r10 = t349;

    // 0x1806f7dd2: imul r10, rdi
    r10 = t350;

    // 0x1806f7dd6: mov rcx, r10
    rcx = v22407;

    // 0x1806f7dd9: shr rcx, 0x3c
    rcx = t351;

    // 0x1806f7ddd: mov r11, r10
    r11 = v22407;

    // 0x1806f7de0: shr r11, 0x20
    r11 = t352;

    // 0x1806f7de4: shr r11, cl
    r11 = t353;

    // 0x1806f7df1: xor rcx, r9
    rcx = t354;

    // 0x1806f7df4: xor r11, r10
    r11 = t355;

    // 0x1806f7df7: imul r11, rdi
    r11 = t356;

    // 0x1806f7dfb: xor r11, rdx
    r11 = t357;

    // 0x1806f7e08: xor rdi, r11
    rdi = t358;

    // 0x1806f7e0f: mov r14, r13
    r14 = v21620;

    // 0x1806f7e22: sub r9, rax
    r9 = v22487;

    // 0x1806f7e30: or rdi, rcx
    rdi = t359;

    // 0x1806f7e33: sete bl
    rbx = t360;

    // 0x1806f7e40: mov r10, r15
    r10 = v21238;

    // 0x1806f7e43: xor r10, rdi
    r10 = t361;

    // 0x1806f7e46: imul r10, rdi
    r10 = t362;

    // 0x1806f7e4a: mov rcx, r10
    rcx = v22534;

    // 0x1806f7e4d: shr rcx, 0x3c
    rcx = t363;

    // 0x1806f7e51: mov r11, r10
    r11 = v22534;

    // 0x1806f7e54: shr r11, 0x20
    r11 = t364;

    // 0x1806f7e58: shr r11, cl
    r11 = t365;

    // 0x1806f7e5e: xor r11, r10
    r11 = t366;

    // 0x1806f7e61: imul r11, rdi
    r11 = t367;

    // 0x1806f7e65: xor r11, rdx
    r11 = t368;

    // 0x1806f7e77: sete sil
    rsi = t369;

    // 0x1806f7e85: xor r15, rdi
    r15 = t370;

    // 0x1806f7e88: imul r15, rdi
    r15 = t371;

    // 0x1806f7e8c: mov rcx, r15
    rcx = v22616;

    // 0x1806f7e8f: shr rcx, 0x3c
    rcx = t372;

    // 0x1806f7e93: mov r10, r15
    r10 = v22616;

    // 0x1806f7e96: shr r10, 0x20
    r10 = t373;

    // 0x1806f7e9a: shr r10, cl
    r10 = t374;

    // 0x1806f7ea2: mov r11, rsi
    r11 = v22647;

    // 0x1806f7ea9: xor r10, r15
    r10 = t375;

    // 0x1806f7eac: imul r10, rdi
    r10 = t376;

    // 0x1806f7eb0: xor r10, rdx
    r10 = t377;

    // 0x1806f7eb3: add r9, rax
    r9 = v22472;

    // 0x1806f7eb6: sub r10, r9
    r10 = v22678;

    // 0x1806f7ec3: add rsi, r10
    rsi = t378;

    // 0x1806f7ed0: mov r10, qword ptr [rbp - 0x68]
    r10 = v21266;

    // 0x1806f7ed4: mov rdi, r10
    rdi = v22713;

    // 0x1806f7ede: mov rcx, rdi
    rcx = v22724;

    // 0x1806f7ee5: mov rax, rdi
    rax = v22724;

    // 0x1806f7eec: shr rax, cl
    rax = v22739;

    // 0x1806f7ef3: add rsi, r9
    rsi = v22685;

    // 0x1806f7f07: mov r9, r10
    r9 = v22713;

    // 0x1806f7f0a: mov r11, r10
    r11 = v22713;

    // 0x1806f7f14: mov rcx, r9
    rcx = v22789;

    // 0x1806f7f1b: mov rdx, r9
    rdx = v22789;

    // 0x1806f7f39: mov r9, r10
    r9 = v22713;

    // 0x1806f7f43: mov rcx, r9
    rcx = v22847;

    // 0x1806f7f4a: mov r10, r9
    r10 = v22847;

    // 0x1806f7f88: sub r10, rsi
    r10 = v22921;

    // 0x1806f7fa9: mov r8, r11
    r8 = v22780;

    // 0x1806f7fb3: mov rcx, r8
    rcx = v22975;

    // 0x1806f7fba: mov r9, r8
    r9 = v22975;

    // 0x1806f7ff5: mov rdi, r11
    rdi = v22780;

    // 0x1806f7fff: mov rcx, rdi
    rcx = v23056;

    // 0x1806f8006: mov r8, rdi
    r8 = v23056;

    // 0x1806f8021: mov rax, r8
    rax = v23096;

    // 0x1806f8024: sub rax, rsi
    rax = v23114;

    // 0x1806f8027: sub rax, r10
    rax = v23116;

    // 0x1806f8041: mov r11, qword ptr [rbp - 8]
    r11 = v21048;

    // 0x1806f8045: mov rbx, r11
    rbx = v23144;

    // 0x1806f8048: xor rbx, r8
    rbx = t379;

    // 0x1806f804b: imul rbx, r8
    rbx = t380;

    // 0x1806f804f: mov rcx, rbx
    rcx = v23155;

    // 0x1806f8052: shr rcx, 0x3c
    rcx = t381;

    // 0x1806f8056: mov r9, rbx
    r9 = v23155;

    // 0x1806f8059: shr r9, 0x20
    r9 = t382;

    // 0x1806f805d: shr r9, cl
    r9 = t383;

    // 0x1806f806a: mov r14, r11
    r14 = v23144;

    // 0x1806f806d: xor r14, rdi
    r14 = t384;

    // 0x1806f8070: imul r14, rdi
    r14 = t385;

    // 0x1806f8074: mov rcx, r14
    rcx = v23195;

    // 0x1806f8077: shr rcx, 0x3c
    rcx = t386;

    // 0x1806f807b: mov rax, r14
    rax = v23195;

    // 0x1806f807e: shr rax, 0x20
    rax = t387;

    // 0x1806f8082: shr rax, cl
    rax = t388;

    // 0x1806f8085: xor r9, rbx
    r9 = t389;

    // 0x1806f8088: imul r9, r8
    r9 = t390;

    // 0x1806f808c: xor rax, r14
    rax = t391;

    // 0x1806f808f: imul rax, rdi
    rax = t392;

    // 0x1806f8093: xor r9, rax
    r9 = t393;

    // 0x1806f80a0: xor r8, r9
    r8 = t394;

    // 0x1806f80ad: mov r9, r11
    r9 = v23144;

    // 0x1806f80b0: xor r9, rdi
    r9 = t395;

    // 0x1806f80b3: imul r9, rdi
    r9 = t396;

    // 0x1806f80b7: mov rcx, r9
    rcx = v23273;

    // 0x1806f80ba: shr rcx, 0x3c
    rcx = t397;

    // 0x1806f80be: mov r14, r9
    r14 = v23273;

    // 0x1806f80c1: shr r14, 0x20
    r14 = t398;

    // 0x1806f80c5: shr r14, cl
    r14 = t399;

    // 0x1806f80c8: xor r14, r9
    r14 = t400;

    // 0x1806f80cb: imul r14, rdi
    r14 = t401;

    // 0x1806f80cf: xor r14, rax
    r14 = t402;

    // 0x1806f80dc: xor rbx, r14
    rbx = t403;

    // 0x1806f80e9: mov r9, r11
    r9 = v23144;

    // 0x1806f80ec: xor r9, rdi
    r9 = t404;

    // 0x1806f80ef: imul r9, rdi
    r9 = t405;

    // 0x1806f80f3: mov rcx, r9
    rcx = v23340;

    // 0x1806f80f6: shr rcx, 0x3c
    rcx = t406;

    // 0x1806f80fa: mov r14, r9
    r14 = v23340;

    // 0x1806f80fd: shr r14, 0x20
    r14 = t407;

    // 0x1806f8101: shr r14, cl
    r14 = t408;

    // 0x1806f8104: or rbx, r8
    rbx = t409;

    // 0x1806f8107: xor r14, r9
    r14 = t410;

    // 0x1806f810a: imul r14, rdi
    r14 = t411;

    // 0x1806f810e: xor r14, rax
    r14 = t412;

    // 0x1806f811b: xor rcx, r14
    rcx = t413;

    // 0x1806f8129: mov r14, qword ptr [rbp - 0x10]
    r14 = v21657;

    // 0x1806f8138: add r8, rsi
    r8 = v22757;

    // 0x1806f8145: sub r9, r8
    r9 = v23439;

    // 0x1806f814c: mov r12, rdi
    r12 = v23427;

    // 0x1806f8155: or rcx, rbx
    rcx = t414;

    // 0x1806f8158: sete dil
    rdi = t415;

    // 0x1806f815c: mov r15, rdi
    r15 = v23480;

    // 0x1806f8169: xor r11, rdi
    r11 = t416;

    // 0x1806f816c: imul r11, rdi
    r11 = t417;

    // 0x1806f8170: mov rcx, r11
    rcx = v23493;

    // 0x1806f8173: shr rcx, 0x3c
    rcx = t418;

    // 0x1806f8177: mov rbx, r11
    rbx = v23493;

    // 0x1806f817a: shr rbx, 0x20
    rbx = t419;

    // 0x1806f817e: shr rbx, cl
    rbx = t420;

    // 0x1806f8184: xor rbx, r11
    rbx = t421;

    // 0x1806f8187: imul rbx, rdi
    rbx = t422;

    // 0x1806f818b: xor rbx, rax
    rbx = t423;

    // 0x1806f818e: sub rbx, rsi
    rbx = v23540;

    // 0x1806f8191: sub rbx, r10
    rbx = v23547;

    // 0x1806f8194: sub rbx, rdx
    rbx = v23555;

    // 0x1806f8197: sub rbx, r9
    rbx = v23563;

    // 0x1806f81a4: add rax, rbx
    rax = t424;

    // 0x1806f81a7: add r8, qword ptr [rbp - 0x98]
    r8 = v21035;

    // 0x1806f81ae: add r8, r9
    r8 = v23589;

    // 0x1806f81c6: add rcx, rax
    rcx = v23607;

    // 0x1806f81cd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v21294;

    // 0x1806f81d1: mov rax, qword ptr [rbp - 0x40]
    rax = v21061;

    // 0x1806f81d5: sub rax, rdi
    rax = v23651;

    // 0x1806f81d8: mov r11, qword ptr [rbp - 0x18]
    r11 = v22931;

    // 0x1806f81dc: or r11, r12
    r11 = v23453;

    // 0x1806f81df: mov r12, r11
    r12 = v23663;

    // 0x1806f81e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v22497;

    // 0x1806f81e6: or r12, rcx
    r12 = v23672;

    // 0x1806f81e9: or r13, r15
    r13 = v23522;

    // 0x1806f81f0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v22647;

    // 0x1806f81f4: or r12, rdx
    r12 = v23699;

    // 0x1806f81f7: or r12, r13
    r12 = v23681;

    // 0x1806f81fa: mov rsi, r12
    rsi = v23708;

    // 0x1806f81fd: mov r10, qword ptr [rbp - 0x20]
    r10 = v22267;

    // 0x1806f8201: or rsi, r10
    rsi = v23717;

    // 0x1806f820f: add rax, rdi
    rax = v23649;

    // 0x1806f8216: mov rax, qword ptr [rbp - 0x38]
    rax = v21155;

    // 0x1806f821a: sub rax, qword ptr [rbp - 0x78]
    rax = v23760;

    // 0x1806f8226: or rdx, rcx
    rdx = v23672;

    // 0x1806f8230: mov r9, qword ptr [rbp - 0xd8]
    r9 = v21253;

    // 0x1806f8237: mov r13d, r9d
    r13 = t425;

    // 0x1806f823f: and r13d, edx
    r13 = t426;

    // 0x1806f8247: mov ecx, r9d
    rcx = t427;

    // 0x1806f824a: and ecx, eax
    rcx = t428;

    // 0x1806f824c: add ecx, ecx
    rcx = t429;

    // 0x1806f824e: add eax, r9d
    rax = t430;

    // 0x1806f8251: and eax, edx
    rax = t431;

    // 0x1806f8253: neg ecx
    rcx = t432;

    // 0x1806f8255: add ecx, r9d
    rcx = t433;

    // 0x1806f8258: add ecx, 0x4ff913
    rcx = t434;

    // 0x1806f825e: and ecx, edx
    rcx = t435;

    // 0x1806f8260: mov rsi, r9
    rsi = v23803;

    // 0x1806f8263: shr rsi, 0x18
    rsi = t436;

    // 0x1806f8267: mov r8d, esi
    r8 = t437;

    // 0x1806f826a: and r8d, edx
    r8 = t438;

    // 0x1806f8273: mov rbx, r9
    rbx = v23803;

    // 0x1806f8276: shr rbx, 0x17
    rbx = t439;

    // 0x1806f827a: and ebx, 0xff8d920a
    rbx = t440;

    // 0x1806f8284: seta dil
    rdi = t441;

    // 0x1806f828b: adc esi, 0xffc6c905
    rsi = t442;

    // 0x1806f8291: mov eax, esi
    rax = t442;

    // 0x1806f8293: sub eax, ebx
    rax = t443;

    // 0x1806f8295: sub eax, edi
    rax = t444;

    // 0x1806f8297: mov edx, eax
    rdx = t444;

    // 0x1806f8299: shl rax, 0x18
    rax = t445;

    // 0x1806f829d: or rcx, rax
    rcx = t446;

    // 0x1806f82a0: and edx, r15d
    rdx = t447;

    // 0x1806f82a3: and esi, r15d
    rsi = t448;

    // 0x1806f82a6: mov r13, r9
    r13 = v23803;

    // 0x1806f82a9: shr r13, 0x30
    r13 = t449;

    // 0x1806f82ad: shr r9, 0x2f
    r9 = t450;

    // 0x1806f82b1: and r9d, 0x446b
    r9 = t451;

    // 0x1806f82bc: seta al
    rax = t452;

    // 0x1806f82c9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v21793;

    // 0x1806f82d0: mov r14, qword ptr [rbp - 0xc8]
    r14 = v21863;

    // 0x1806f82db: or ebx, edi
    rbx = t453;

    // 0x1806f82dd: neg ebx
    rbx = t454;

    // 0x1806f82e7: sete dl
    rdx = t455;

    // 0x1806f82ea: and edx, edi
    rdx = t456;

    // 0x1806f82ec: or edx, eax
    rdx = t457;

    // 0x1806f82ee: add edx, r9d
    rdx = t458;

    // 0x1806f82f4: mov r8, qword ptr [rbp - 0x80]
    r8 = v21089;

    // 0x1806f82f8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v23630;

    // 0x1806f82ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v23741;

    // 0x1806f8307: adc r13w, 0
    r13 = t459;

    // 0x1806f830c: sub r13d, edx
    r13 = t460;

    // 0x1806f8319: and rcx, rax
    rcx = t461;

    // 0x1806f831c: add r13d, 0x2235
    r13 = t462;

    // 0x1806f8323: shl r13, 0x30
    r13 = t463;

    // 0x1806f8327: mov rdx, qword ptr [rbp - 0x78]
    rdx = v21436;

    // 0x1806f832b: sub rcx, rdx
    rcx = v24188;

    // 0x1806f832e: add rcx, r13
    rcx = t464;

    // 0x1806f8331: mov rdi, qword ptr [rbp - 8]
    rdi = v23681;

    // 0x1806f8335: or rdi, r11
    rdi = v23663;

    // 0x1806f833c: sub rcx, r10
    rcx = v24221;

    // 0x1806f833f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v23762;

    // 0x1806f8343: sub rsi, r10
    rsi = v24257;

    // 0x1806f834a: mov r10, rdx
    r10 = v24211;

    // 0x1806f834d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v23785;

    // 0x1806f8358: add rax, rcx
    rax = v24273;

    // 0x1806f835b: sub rsi, rcx
    rsi = v24259;

    // 0x1806f8362: add rsi, rax
    rsi = v24277;

    // 0x1806f8369: mov r11, qword ptr [rbp - 0x28]
    r11 = v22250;

    // 0x1806f836d: or r11, qword ptr [rbp - 0xc0]
    r11 = 0x1;

    // 0x1806f8378: movabs rdx, 0x7159afdf8ce3f501
    rdx = 0x7159afdf8ce3f501;

    // 0x1806f8382: mov r9, qword ptr [rbp - 0xe8]
    r9 = v21212;

    // 0x1806f8389: mov rcx, r9
    rcx = v24338;

    // 0x1806f8390: add rcx, qword ptr [rbp - 0x70]
    rcx = v24342;

    // 0x1806f839e: mov rax, qword ptr [rbp - 0xf0]
    rax = v21240;

    // 0x1806f83a5: imul r13, rax
    r13 = t465;

    // 0x1806f83a9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v21294;

    // 0x1806f83ad: sub rax, rsi
    rax = v24356;

    // 0x1806f83b0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v22267;

    // 0x1806f83b4: mov r8, rdi
    r8 = v24372;

    // 0x1806f83b7: imul r8, rax
    r8 = 0x0;

    // 0x1806f83bb: sub r13, rsi
    r13 = v24358;

    // 0x1806f83be: sub r13, r8
    r13 = v24380;

    // 0x1806f83c1: imul r13, r14
    r13 = 0x0;

    // 0x1806f83c5: mov r15, qword ptr [rbp - 0x68]
    r15 = v21266;

    // 0x1806f83c9: imul rdi, r15
    rdi = 0x0;

    // 0x1806f83cd: movabs rbx, 0x217da6c2ee8fa3c0
    rbx = 0x217da6c2ee8fa3c0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t466;
    *(uint8_t*)0x7fff001fee4e = t467;
    *(uint8_t*)0x7fff001fee4d = t468;
    *(uint8_t*)0x7fff001fee4c = t469;
    *(uint8_t*)0x7fff001fee4b = t470;
    *(uint8_t*)0x7fff001fee4a = t471;
    *(uint8_t*)0x7fff001fee49 = t472;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t473;
    *(uint8_t*)0x7fff001fee7e = t474;
    *(uint8_t*)0x7fff001fee7d = t475;
    *(uint8_t*)0x7fff001fee7c = t476;
    *(uint8_t*)0x7fff001fee7b = t477;
    *(uint8_t*)0x7fff001fee7a = t478;
    *(uint8_t*)0x7fff001fee79 = t479;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t480;
    *(uint8_t*)0x7fff001fee26 = t481;
    *(uint8_t*)0x7fff001fee25 = t482;
    *(uint8_t*)0x7fff001fee24 = t483;
    *(uint8_t*)0x7fff001fee23 = t484;
    *(uint8_t*)0x7fff001fee22 = t485;
    *(uint8_t*)0x7fff001fee21 = t486;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t487;
    *(uint8_t*)0x7fff001feebe = t488;
    *(uint8_t*)0x7fff001feebd = t489;
    *(uint8_t*)0x7fff001feebc = t490;
    *(uint8_t*)0x7fff001feebb = t491;
    *(uint8_t*)0x7fff001feeba = t492;
    *(uint8_t*)0x7fff001feeb9 = t493;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t494;
    *(uint8_t*)0x7fff001feec6 = t495;
    *(uint8_t*)0x7fff001feec5 = t496;
    *(uint8_t*)0x7fff001feec4 = t497;
    *(uint8_t*)0x7fff001feec3 = t498;
    *(uint8_t*)0x7fff001feec2 = t499;
    *(uint8_t*)0x7fff001feec1 = t500;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t501;
    *(uint8_t*)0x7fff001feee6 = t502;
    *(uint8_t*)0x7fff001feee5 = t503;
    *(uint8_t*)0x7fff001feee4 = t504;
    *(uint8_t*)0x7fff001feee3 = t505;
    *(uint8_t*)0x7fff001feee2 = t506;
    *(uint8_t*)0x7fff001feee1 = t507;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t508;
    *(uint8_t*)0x7fff001feefe = t509;
    *(uint8_t*)0x7fff001feefd = t510;
    *(uint8_t*)0x7fff001feefc = t511;
    *(uint8_t*)0x7fff001feefb = t512;
    *(uint8_t*)0x7fff001feefa = t513;
    *(uint8_t*)0x7fff001feef9 = t514;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t515;
    *(uint8_t*)0x7fff001fef0e = t516;
    *(uint8_t*)0x7fff001fef0d = t517;
    *(uint8_t*)0x7fff001fef0c = t518;
    *(uint8_t*)0x7fff001fef0b = t519;
    *(uint8_t*)0x7fff001fef0a = t520;
    *(uint8_t*)0x7fff001fef09 = t521;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t522;
    *(uint8_t*)0x7fff001fef36 = t523;
    *(uint8_t*)0x7fff001fef35 = t524;
    *(uint8_t*)0x7fff001fef34 = t525;
    *(uint8_t*)0x7fff001fef33 = t526;
    *(uint8_t*)0x7fff001fef32 = t527;
    *(uint8_t*)0x7fff001fef31 = t528;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t536;
    *(uint8_t*)0x7fff001fef7e = t537;
    *(uint8_t*)0x7fff001fef7d = t538;
    *(uint8_t*)0x7fff001fef7c = t539;
    *(uint8_t*)0x7fff001fef7b = t540;
    *(uint8_t*)0x7fff001fef7a = t541;
    *(uint8_t*)0x7fff001fef79 = t542;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t543;
    *(uint8_t*)0x7fff001fefbe = t544;
    *(uint8_t*)0x7fff001fefbd = t545;
    *(uint8_t*)0x7fff001fefbc = t546;
    *(uint8_t*)0x7fff001fefbb = t547;
    *(uint8_t*)0x7fff001fefba = t548;
    *(uint8_t*)0x7fff001fefb9 = t549;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803bf7d9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18003ae56: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18003ae64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18003ae76: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x18003ae88: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x18003ae9d: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18043c79f: push rbp
    *(uint8_t*)0x7fff001fee37 = t543;
    *(uint8_t*)0x7fff001fee36 = t544;
    *(uint8_t*)0x7fff001fee35 = t545;
    *(uint8_t*)0x7fff001fee34 = t546;
    *(uint8_t*)0x7fff001fee33 = t547;
    *(uint8_t*)0x7fff001fee32 = t548;
    *(uint8_t*)0x7fff001fee31 = t549;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18043c7b2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2831;

    // 0x18043c7be: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x18043c7d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe972434088660a9f;

    // 0x18043c7dc: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v2876;

    // 0x18043c7ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd4135fee2e1e356f;

    // 0x18043c7f5: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v2906;

    // 0x18043c808: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd4135fee2e1e3570;

    // 0x18043c80e: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2936;

    // 0x18043c81e: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe972434088660aa0;

    // 0x18043c8c7: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v3013;

    // 0x18043c8f3: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v3109;

    // 0x18043c94c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3294;

    // 0x18043c982: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xd;
    *(uint8_t*)0x7fff001fecce = 0x22;
    *(uint8_t*)0x7fff001feccd = 0xc;
    *(uint8_t*)0x7fff001feccc = 0x86;
    *(uint8_t*)0x7fff001feccb = 0x25;
    *(uint8_t*)0x7fff001fecca = 0xc9;
    *(uint8_t*)0x7fff001fecc9 = 0xaf;
    *(uint64_t*)0x7fff001fecc8 = v3365;

    // 0x18043c98e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t550;
    *(uint8_t*)0x7fff001fed26 = t551;
    *(uint8_t*)0x7fff001fed25 = t552;
    *(uint8_t*)0x7fff001fed24 = t553;
    *(uint8_t*)0x7fff001fed23 = t554;
    *(uint8_t*)0x7fff001fed22 = t555;
    *(uint8_t*)0x7fff001fed21 = t556;
    *(uint64_t*)0x7fff001fed20 = v3378;

    // 0x18043c99a: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v3391;

    // 0x18043c9a6: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v3404;

    // 0x18043c9b2: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t557;
    *(uint8_t*)0x7fff001fed1e = t558;
    *(uint8_t*)0x7fff001fed1d = t559;
    *(uint8_t*)0x7fff001fed1c = t560;
    *(uint8_t*)0x7fff001fed1b = t561;
    *(uint8_t*)0x7fff001fed1a = t562;
    *(uint8_t*)0x7fff001fed19 = t563;
    *(uint64_t*)0x7fff001fed18 = v3417;

    // 0x18043c9be: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x1;
    *(uint8_t*)0x7fff001febfb = 0x7f;
    *(uint8_t*)0x7fff001febfa = 0xff;
    *(uint8_t*)0x7fff001febf9 = 0xb6;
    *(uint64_t*)0x7fff001febf8 = v3430;

    // 0x18043c9ca: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t564;
    *(uint8_t*)0x7fff001fecde = t565;
    *(uint8_t*)0x7fff001fecdd = t566;
    *(uint8_t*)0x7fff001fecdc = t567;
    *(uint8_t*)0x7fff001fecdb = t568;
    *(uint8_t*)0x7fff001fecda = t569;
    *(uint8_t*)0x7fff001fecd9 = t570;
    *(uint64_t*)0x7fff001fecd8 = v3443;

    // 0x18043c9d9: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t571;
    *(uint8_t*)0x7fff001feda6 = t572;
    *(uint8_t*)0x7fff001feda5 = t573;
    *(uint8_t*)0x7fff001feda4 = t574;
    *(uint8_t*)0x7fff001feda3 = t575;
    *(uint8_t*)0x7fff001feda2 = t576;
    *(uint8_t*)0x7fff001feda1 = t577;
    *(uint64_t*)0x7fff001feda0 = v3456;

    // 0x18043c9e8: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t578;
    *(uint8_t*)0x7fff001fecee = t579;
    *(uint8_t*)0x7fff001feced = t580;
    *(uint8_t*)0x7fff001fecec = t581;
    *(uint8_t*)0x7fff001feceb = t582;
    *(uint8_t*)0x7fff001fecea = t583;
    *(uint8_t*)0x7fff001fece9 = t584;
    *(uint64_t*)0x7fff001fece8 = v3469;

    // 0x18043c9f7: mov qword ptr [rbp - 0x1e0], rsi
    *(uint8_t*)0x7fff001fec57 = t585;
    *(uint8_t*)0x7fff001fec56 = t586;
    *(uint8_t*)0x7fff001fec55 = t587;
    *(uint8_t*)0x7fff001fec54 = t588;
    *(uint8_t*)0x7fff001fec53 = t589;
    *(uint8_t*)0x7fff001fec52 = t590;
    *(uint8_t*)0x7fff001fec51 = t591;
    *(uint64_t*)0x7fff001fec50 = v3482;

    // 0x18043ca06: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t592;
    *(uint8_t*)0x7fff001fed16 = t593;
    *(uint8_t*)0x7fff001fed15 = t594;
    *(uint8_t*)0x7fff001fed14 = t595;
    *(uint8_t*)0x7fff001fed13 = t596;
    *(uint8_t*)0x7fff001fed12 = t597;
    *(uint8_t*)0x7fff001fed11 = t598;
    *(uint64_t*)0x7fff001fed10 = v3495;

    // 0x18043ca15: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = t599;
    *(uint8_t*)0x7fff001fec4e = t600;
    *(uint8_t*)0x7fff001fec4d = t601;
    *(uint8_t*)0x7fff001fec4c = t602;
    *(uint8_t*)0x7fff001fec4b = t603;
    *(uint8_t*)0x7fff001fec4a = t604;
    *(uint8_t*)0x7fff001fec49 = t605;
    *(uint64_t*)0x7fff001fec48 = v3508;

    // 0x18043ca24: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x60;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x4;
    *(uint64_t*)0x7fff001fecd0 = v3521;

    // 0x18043ca33: mov qword ptr [rbp - 0x1f0], rsi
    *(uint8_t*)0x7fff001fec47 = t606;
    *(uint8_t*)0x7fff001fec46 = t607;
    *(uint8_t*)0x7fff001fec45 = t608;
    *(uint8_t*)0x7fff001fec44 = t609;
    *(uint8_t*)0x7fff001fec43 = t610;
    *(uint8_t*)0x7fff001fec42 = t611;
    *(uint8_t*)0x7fff001fec41 = t612;
    *(uint64_t*)0x7fff001fec40 = v3534;

    // 0x18043ca42: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = t613;
    *(uint8_t*)0x7fff001fec3e = t614;
    *(uint8_t*)0x7fff001fec3d = t615;
    *(uint8_t*)0x7fff001fec3c = t616;
    *(uint8_t*)0x7fff001fec3b = t617;
    *(uint8_t*)0x7fff001fec3a = t618;
    *(uint8_t*)0x7fff001fec39 = t619;
    *(uint64_t*)0x7fff001fec38 = v3547;

    // 0x18043ca51: mov qword ptr [rbp - 0x208], rsi
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v3560;

    // 0x18043ca60: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v3573;

    // 0x18043ca6f: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3586;

    // 0x18043ca7e: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3599;

    // 0x18043ca8d: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = t620;
    *(uint8_t*)0x7fff001fec16 = t621;
    *(uint8_t*)0x7fff001fec15 = t622;
    *(uint8_t*)0x7fff001fec14 = t623;
    *(uint8_t*)0x7fff001fec13 = t624;
    *(uint8_t*)0x7fff001fec12 = t625;
    *(uint8_t*)0x7fff001fec11 = t626;
    *(uint64_t*)0x7fff001fec10 = v3612;

    // 0x18043ca9c: mov qword ptr [rbp - 0x230], rsi
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3625;

    // 0x18043caab: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3638;

    // 0x18043caba: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x81;
    *(uint8_t*)0x7fff001fece6 = 0x6a;
    *(uint8_t*)0x7fff001fece5 = 0xdc;
    *(uint8_t*)0x7fff001fece4 = 0xca;
    *(uint8_t*)0x7fff001fece3 = 0xc7;
    *(uint8_t*)0x7fff001fece2 = 0xd4;
    *(uint8_t*)0x7fff001fece1 = 0x66;
    *(uint64_t*)0x7fff001fece0 = v3651;

    // 0x18043cac9: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v3664;

    // 0x18043cb74: movdqu xmmword ptr [rcx + rdx], xmm2
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint8_t*)0x7fff001ff158 = 0x0;
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint128_t*)0x7fff001ff150 = 0x0;

    // 0x18043cba7: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint8_t*)0x7fff001ff148 = 0x0;
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint128_t*)0x7fff001ff140 = 0x0;

    // 0x18043cbcd: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v3327;

    // 0x18043cbd4: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v3343;

    // 0x18043cbe2: mov qword ptr [rbp - 0x80], r10
    *(uint64_t*)0x7fff001fedb0 = v2968;

    // 0x18043cbe6: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint8_t*)0x7fff001ff138 = 0x0;
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint128_t*)0x7fff001ff130 = 0x0;

    // 0x18043cbf8: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x18043cd69: mov dword ptr [rbp - 0x60], ecx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18043cd6f: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cd7c: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x18043cd8e: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cdb5: cmp r14d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cdc6: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cde4: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v4166;

    // 0x18043ce02: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4738;

    // 0x18043ce0b: or qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3225;

    // 0x18043ce12: mov dword ptr [rbp - 0xd8], ecx
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x18043ce22: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v4438;

    // 0x18043cec8: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5002;

    // 0x18043cee6: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v2857;

    // 0x18043cf2f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5124;

    // 0x18043cf3a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5141;

    // 0x18043cf5d: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v4914;

    // 0x18043cf77: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cf81: test dword ptr [rbp - 0x60], 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cfb2: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cfb7: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043cfc8: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d073: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5434;

    // 0x18043d099: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v5550;

    // 0x18043d0ba: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x18043d0fb: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d107: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v5752;

    // 0x18043d111: mov dword ptr [rbp - 0xc0], ecx
    *(uint32_t*)0x7fff001fed70 = 0x1;

    // 0x18043d13a: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5810;

    // 0x18043d181: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5885;

    // 0x18043d1aa: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x18043d1df: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x18043d1e9: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6038;

    // 0x18043d1fa: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d203: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d20d: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v6013;

    // 0x18043d245: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v6168;

    // 0x18043d250: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v6190;

    // 0x18043d258: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d25f: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d270: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d27d: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d2f9: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v5850;

    // 0x18043d33b: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d344: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d37f: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d386: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d396: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d3a4: mov qword ptr [rax + r10], rsi
    *(uint64_t*)0x7fff001fecf0 = v6345;

    // 0x18043d3ae: test r15d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d3e3: mov qword ptr [r8 + r10], r9
    *(uint64_t*)0x7fff001fecf0 = v6740;

    // 0x18043d462: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d46b: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d4ad: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d4b4: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d4cf: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d4fc: mov qword ptr [rax + rdi], rsi
    *(uint64_t*)0x7fff001fecf0 = v7111;

    // 0x18043d57d: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d586: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d5cb: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d5d9: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d5e3: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d5f0: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d631: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fecf0 = v7519;

    // 0x18043d6b6: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d6bc: cmp ebx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x29cbec5;

    // 0x18043d6ee: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d6fb: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d70f: cmp ebx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0x41b96d9;

    // 0x18043d7b6: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d7bd: cmp r10d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x9502c79;

    // 0x18043d7ee: test ebx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d7fa: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d807: mov qword ptr [rax + rcx], rsi
    *(uint64_t*)0x7fff001fecf0 = v7893;

    // 0x18043d811: cmp edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = 0xa88fbe9;

    // 0x18043d838: mov qword ptr [r8 + rcx], r9
    *(uint64_t*)0x7fff001fecf0 = v8245;

    // 0x18043d85c: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = 0x3202314;

    // 0x18043d86e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v8307;

    // 0x18043d8ab: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xec;
    *(uint64_t*)0x7fff001fec88 = v8388;

    // 0x18043d8d1: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8439;

    // 0x18043d8e6: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x7e;
    *(uint8_t*)0x7fff001fec66 = 0x95;
    *(uint8_t*)0x7fff001fec65 = 0x23;
    *(uint8_t*)0x7fff001fec64 = 0x35;
    *(uint8_t*)0x7fff001fec63 = 0x38;
    *(uint8_t*)0x7fff001fec62 = 0x2b;
    *(uint8_t*)0x7fff001fec61 = 0x99;
    *(uint64_t*)0x7fff001fec60 = v8458;

    // 0x18043d8f7: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v8479;

    // 0x18043d91f: mov qword ptr [rbp - 0x1c0], r10
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v8522;

    // 0x18043d930: cmp r11d, eax
    *(bytes<0>*)<sym> = 0x30;

    // 0x18043d94b: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8594;

    // 0x18043d952: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043d963: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8644;

    // 0x18043d9a1: mov qword ptr [rbp - 0x198], r11
    *(uint8_t*)0x7fff001fec9f = 0x81;
    *(uint8_t*)0x7fff001fec9e = 0x6a;
    *(uint8_t*)0x7fff001fec9d = 0xdc;
    *(uint8_t*)0x7fff001fec9c = 0xca;
    *(uint8_t*)0x7fff001fec9b = 0xc7;
    *(uint8_t*)0x7fff001fec9a = 0xd4;
    *(uint8_t*)0x7fff001fec99 = 0x66;
    *(uint64_t*)0x7fff001fec98 = v8716;

    // 0x18043dabe: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x98d816e70f152d78;

    // 0x18043dadc: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9063;

    // 0x18043dae2: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v9081;

    // 0x18043daf3: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v9105;

    // 0x18043dc13: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v9435;

    // 0x18043dc54: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t627;
    *(uint8_t*)0x7fff001fed66 = t628;
    *(uint8_t*)0x7fff001fed65 = t629;
    *(uint8_t*)0x7fff001fed64 = t630;
    *(uint8_t*)0x7fff001fed63 = t631;
    *(uint8_t*)0x7fff001fed62 = t632;
    *(uint8_t*)0x7fff001fed61 = t633;
    *(uint64_t*)0x7fff001fed60 = v9519;

    // 0x18043dd8b: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v9885;

    // 0x18043ddd3: mov qword ptr [rbp - 0xb8], r15
    *(uint64_t*)0x7fff001fed78 = v9969;

    // 0x18043de10: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10054;

    // 0x18043de17: mov qword ptr [rbp - 0x190], rbx
    *(uint8_t*)0x7fff001feca7 = 0x3;
    *(uint8_t*)0x7fff001feca6 = 0xbe;
    *(uint8_t*)0x7fff001feca5 = 0xda;
    *(uint8_t*)0x7fff001feca4 = 0x52;
    *(uint8_t*)0x7fff001feca3 = 0x31;
    *(uint8_t*)0x7fff001feca2 = 0x85;
    *(uint8_t*)0x7fff001feca1 = 0x9f;
    *(uint64_t*)0x7fff001feca0 = v10080;

    // 0x18043de56: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v10140;

    // 0x18043de60: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v10153;

    // 0x18043de71: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10178;

    // 0x18043de7f: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t634;
    *(uint8_t*)0x7fff001fecae = t635;
    *(uint8_t*)0x7fff001fecad = t636;
    *(uint8_t*)0x7fff001fecac = t637;
    *(uint8_t*)0x7fff001fecab = t638;
    *(uint8_t*)0x7fff001fecaa = t639;
    *(uint8_t*)0x7fff001feca9 = t640;
    *(uint64_t*)0x7fff001feca8 = v10200;

    // 0x18043debc: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v9537;

    // 0x18043df00: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v10355;

    // 0x18043df06: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v10373;

    // 0x18043df17: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v10408;

    // 0x18043df21: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v10427;

    // 0x18043df3f: mov edx, r10d
    *(bytes<0>*)<sym> = t641;

    // 0x18043df49: sub edx, ecx
    *(bytes<0>*)<sym> = t642;

    // 0x18043df5e: or esi, edi
    *(bytes<0>*)<sym> = t643;

    // 0x18043df60: lea r11d, [rbx + rax*2]
    *(bytes<0>*)<sym> = t644;

    // 0x18043df64: sub r11d, esi
    *(bytes<0>*)<sym> = t645;

    // 0x18043df69: add eax, edi
    *(bytes<0>*)<sym> = t646;

    // 0x18043df70: sub eax, esi
    *(bytes<0>*)<sym> = t647;

    // 0x18043df7e: and eax, r9d
    *(bytes<0>*)<sym> = t648;

    // 0x18043df81: inc r11d
    *(bytes<0>*)<sym> = t649;

    // 0x18043df87: sub r11d, eax
    *(bytes<0>*)<sym> = t650;

    // 0x18043df95: sub r10d, eax
    *(bytes<0>*)<sym> = t651;

    // 0x18043dfb8: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10642;

    // 0x18043dfc7: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v10669;

    // 0x18043dfd5: mov qword ptr [rbp - 0xd8], r13
    *(uint64_t*)0x7fff001fed58 = v10694;

    // 0x18043dfe3: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v10716;

    // 0x18043dffa: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t652;
    *(uint8_t*)0x7fff001fed76 = t653;
    *(uint8_t*)0x7fff001fed75 = t654;
    *(uint8_t*)0x7fff001fed74 = t655;
    *(uint8_t*)0x7fff001fed73 = t656;
    *(uint8_t*)0x7fff001fed72 = t657;
    *(uint8_t*)0x7fff001fed71 = t658;
    *(uint64_t*)0x7fff001fed70 = v10745;

    // 0x18043e006: mov esi, r8d
    *(bytes<0>*)<sym> = t659;

    // 0x18043e009: and esi, edi
    *(bytes<0>*)<sym> = t660;

    // 0x18043e00d: and ebx, edi
    *(bytes<0>*)<sym> = t661;

    // 0x18043e00f: and r15d, edi
    *(bytes<0>*)<sym> = t662;

    // 0x18043e015: and r14d, edi
    *(bytes<0>*)<sym> = t663;

    // 0x18043e018: and r11d, edi
    *(bytes<0>*)<sym> = t664;

    // 0x18043e025: mov edx, eax
    *(bytes<0>*)<sym> = t665;

    // 0x18043e027: and edx, edi
    *(bytes<0>*)<sym> = t666;

    // 0x18043e029: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = t667;
    *(uint8_t*)0x7fff001fedea = t668;
    *(uint8_t*)0x7fff001fede9 = t669;
    *(uint32_t*)0x7fff001fede8 = v10833;

    // 0x18043e02f: or r8d, eax
    *(bytes<0>*)<sym> = t670;

    // 0x18043e034: cmp esi, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x18043e039: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v10873;

    // 0x18043e040: add edx, r10d
    *(bytes<0>*)<sym> = t672;

    // 0x18043e043: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = t673;
    *(uint8_t*)0x7fff001fedee = t674;
    *(uint8_t*)0x7fff001feded = t675;
    *(uint8_t*)0x7fff001fedec = t676;
    *(uint32_t*)0x7fff001fedec = v10886;

    // 0x18043e046: add eax, edx
    *(bytes<0>*)<sym> = t677;

    // 0x18043e04a: and edx, edi
    *(bytes<0>*)<sym> = t678;

    // 0x18043e04c: sub eax, r8d
    *(bytes<0>*)<sym> = t679;

    // 0x18043e051: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x18043e061: cmp r9d, r14d
    *(bytes<0>*)<sym> = t680;

    // 0x18043e06e: cmp r15d, ebx
    *(bytes<0>*)<sym> = t681;

    // 0x18043e075: sub eax, r14d
    *(bytes<0>*)<sym> = t682;

    // 0x18043e07a: and ecx, edi
    *(bytes<0>*)<sym> = t683;

    // 0x18043e07c: mov dword ptr [rbp - 0x12c], ecx
    *(uint8_t*)0x7fff001fed07 = t684;
    *(uint8_t*)0x7fff001fed06 = t685;
    *(uint8_t*)0x7fff001fed05 = t686;
    *(uint8_t*)0x7fff001fed04 = t687;
    *(uint32_t*)0x7fff001fed04 = v11009;

    // 0x18043e082: lea ecx, [rax + r10]
    *(bytes<0>*)<sym> = t688;

    // 0x18043e086: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t689;
    *(uint8_t*)0x7fff001fecbe = t690;
    *(uint8_t*)0x7fff001fecbd = t691;
    *(uint8_t*)0x7fff001fecbc = t692;
    *(uint8_t*)0x7fff001fecbb = t693;
    *(uint8_t*)0x7fff001fecba = t694;
    *(uint8_t*)0x7fff001fecb9 = t695;
    *(uint64_t*)0x7fff001fecb8 = v11025;

    // 0x18043e08d: add ecx, esi
    *(bytes<0>*)<sym> = t696;

    // 0x18043e092: and r15d, edi
    *(bytes<0>*)<sym> = t697;

    // 0x18043e095: and eax, esi
    *(bytes<0>*)<sym> = t698;

    // 0x18043e09a: cmp r11d, r9d
    *(bytes<0>*)<sym> = t699;

    // 0x18043e0a1: add eax, r13d
    *(bytes<0>*)<sym> = t700;

    // 0x18043e0a4: sub ecx, eax
    *(bytes<0>*)<sym> = t701;

    // 0x18043e0a6: and edi, ecx
    *(bytes<0>*)<sym> = t702;

    // 0x18043e0c5: sub ebx, ecx
    *(bytes<0>*)<sym> = t703;

    // 0x18043e0d4: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t704;
    *(uint8_t*)0x7fff001fed26 = t705;
    *(uint8_t*)0x7fff001fed25 = t706;
    *(uint8_t*)0x7fff001fed24 = t707;
    *(uint8_t*)0x7fff001fed23 = t708;
    *(uint8_t*)0x7fff001fed22 = t709;
    *(uint8_t*)0x7fff001fed21 = t710;
    *(uint64_t*)0x7fff001fed20 = v11163;

    // 0x18043e0de: or r12d, ecx
    *(bytes<0>*)<sym> = t711;

    // 0x18043e0e6: cmp dword ptr [rbp - 0x48], edx
    *(bytes<0>*)<sym> = t712;

    // 0x18043e0ee: test dword ptr [rbp - 0x44], 0x3ffffff
    *(bytes<0>*)<sym> = t713;

    // 0x18043e0f8: and edx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t714;

    // 0x18043e0fe: or edx, ecx
    *(bytes<0>*)<sym> = t715;

    // 0x18043e102: test dword ptr [rbp - 0x178], 0x3ffffff
    *(bytes<0>*)<sym> = t716;

    // 0x18043e10f: and ecx, r10d
    *(bytes<0>*)<sym> = t717;

    // 0x18043e115: cmp esi, r15d
    *(bytes<0>*)<sym> = t718;

    // 0x18043e11c: or r10d, ecx
    *(bytes<0>*)<sym> = t719;

    // 0x18043e121: cmp dword ptr [rbp - 0x12c], r9d
    *(bytes<0>*)<sym> = t720;

    // 0x18043e12b: add r8d, r14d
    *(bytes<0>*)<sym> = t721;

    // 0x18043e12e: neg r8d
    *(bytes<0>*)<sym> = t722;

    // 0x18043e133: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t723;

    // 0x18043e13e: and esi, r14d
    *(bytes<0>*)<sym> = t724;

    // 0x18043e141: or esi, ecx
    *(bytes<0>*)<sym> = t725;

    // 0x18043e145: cmp edi, r15d
    *(bytes<0>*)<sym> = t726;

    // 0x18043e160: mov qword ptr [r8 + rdi], r9
    *(uint8_t*)0x7fff001fecf7 = 0x81;
    *(uint8_t*)0x7fff001fecf6 = 0x6a;
    *(uint8_t*)0x7fff001fecf5 = 0xdc;
    *(uint8_t*)0x7fff001fecf4 = 0xca;
    *(uint8_t*)0x7fff001fecf3 = 0xc7;
    *(uint8_t*)0x7fff001fecf2 = 0xd4;
    *(uint8_t*)0x7fff001fecf1 = 0x66;
    *(uint64_t*)0x7fff001fecf0 = v11379;

    // 0x18043e166: test eax, eax
    *(bytes<0>*)<sym> = v11082;

    // 0x18043e16c: and edi, r13d
    *(bytes<0>*)<sym> = t727;

    // 0x18043e16f: or edi, ecx
    *(bytes<0>*)<sym> = t728;

    // 0x18043e171: add esi, r12d
    *(bytes<0>*)<sym> = t729;

    // 0x18043e174: add esi, edi
    *(bytes<0>*)<sym> = t730;

    // 0x18043e176: add ebx, dword ptr [rbp - 0x110]
    *(bytes<0>*)<sym> = t731;

    // 0x18043e17c: add ebx, edx
    *(bytes<0>*)<sym> = t732;

    // 0x18043e17e: add ebx, r10d
    *(bytes<0>*)<sym> = t733;

    // 0x18043e181: sub ebx, esi
    *(bytes<0>*)<sym> = t734;

    // 0x18043e293: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t735;
    *(uint8_t*)0x7fff001fed2e = t736;
    *(uint8_t*)0x7fff001fed2d = t737;
    *(uint8_t*)0x7fff001fed2c = t738;
    *(uint8_t*)0x7fff001fed2b = t739;
    *(uint8_t*)0x7fff001fed2a = t740;
    *(uint8_t*)0x7fff001fed29 = t741;
    *(uint64_t*)0x7fff001fed28 = v11766;

    // 0x18043e29d: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t742;
    *(uint8_t*)0x7fff001fed16 = t743;
    *(uint8_t*)0x7fff001fed15 = t744;
    *(uint8_t*)0x7fff001fed14 = t745;
    *(uint8_t*)0x7fff001fed13 = t746;
    *(uint8_t*)0x7fff001fed12 = t747;
    *(uint8_t*)0x7fff001fed11 = t748;
    *(uint64_t*)0x7fff001fed10 = v11785;

    // 0x18043e2b2: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11806;

    // 0x18043e30e: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e317: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e35b: test r12d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e369: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e373: cmp r14d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e396: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v12093;

    // 0x18043e3a1: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t749;
    *(uint8_t*)0x7fff001fee4e = t750;
    *(uint8_t*)0x7fff001fee4d = t751;
    *(uint8_t*)0x7fff001fee4c = t752;
    *(uint8_t*)0x7fff001fee4b = t753;
    *(uint8_t*)0x7fff001fee4a = t754;
    *(uint8_t*)0x7fff001fee49 = t755;
    *(uint64_t*)0x7fff001fee48 = v12108;

    // 0x18043e3ad: mov qword ptr [r12 + 0x20], r8
    *(uint64_t*)0x7fff001fee60 = v12121;

    // 0x18043e3b9: mov qword ptr [r12 + 0x18], r8
    *(uint64_t*)0x7fff001fee58 = v12134;

    // 0x18043e3c5: mov qword ptr [r12 + 0x38], r8
    *(uint64_t*)0x7fff001fee78 = v12147;

    // 0x18043e3ca: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t756;
    *(uint8_t*)0x7fff001feebe = t757;
    *(uint8_t*)0x7fff001feebd = t758;
    *(uint8_t*)0x7fff001feebc = t759;
    *(uint8_t*)0x7fff001feebb = t760;
    *(uint8_t*)0x7fff001feeba = t761;
    *(uint8_t*)0x7fff001feeb9 = t762;
    *(uint64_t*)0x7fff001feeb8 = v11558;

    // 0x18043e3cf: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t763;
    *(uint8_t*)0x7fff001feec6 = t764;
    *(uint8_t*)0x7fff001feec5 = t765;
    *(uint8_t*)0x7fff001feec4 = t766;
    *(uint8_t*)0x7fff001feec3 = t767;
    *(uint8_t*)0x7fff001feec2 = t768;
    *(uint8_t*)0x7fff001feec1 = t769;
    *(uint64_t*)0x7fff001feec0 = v11690;

    // 0x18043e3d7: mov qword ptr [r12 + 0xa0], rdx
    *(uint8_t*)0x7fff001feee7 = t770;
    *(uint8_t*)0x7fff001feee6 = t771;
    *(uint8_t*)0x7fff001feee5 = t772;
    *(uint8_t*)0x7fff001feee4 = t773;
    *(uint8_t*)0x7fff001feee3 = t774;
    *(uint8_t*)0x7fff001feee2 = t775;
    *(uint8_t*)0x7fff001feee1 = t776;
    *(uint64_t*)0x7fff001feee0 = v11726;

    // 0x18043e3e6: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t777;
    *(uint8_t*)0x7fff001feefe = t778;
    *(uint8_t*)0x7fff001feefd = t779;
    *(uint8_t*)0x7fff001feefc = t780;
    *(uint8_t*)0x7fff001feefb = t781;
    *(uint8_t*)0x7fff001feefa = t782;
    *(uint8_t*)0x7fff001feef9 = t783;
    *(uint64_t*)0x7fff001feef8 = v12193;

    // 0x18043e3f5: mov qword ptr [r12 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t784;
    *(uint8_t*)0x7fff001fef0e = t785;
    *(uint8_t*)0x7fff001fef0d = t786;
    *(uint8_t*)0x7fff001fef0c = t787;
    *(uint8_t*)0x7fff001fef0b = t788;
    *(uint8_t*)0x7fff001fef0a = t789;
    *(uint8_t*)0x7fff001fef09 = t790;
    *(uint64_t*)0x7fff001fef08 = v12206;

    // 0x18043e400: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t791;
    *(uint8_t*)0x7fff001fef36 = t792;
    *(uint8_t*)0x7fff001fef35 = t793;
    *(uint8_t*)0x7fff001fef34 = t794;
    *(uint8_t*)0x7fff001fef33 = t795;
    *(uint8_t*)0x7fff001fef32 = t796;
    *(uint8_t*)0x7fff001fef31 = t797;
    *(uint64_t*)0x7fff001fef30 = v11859;

    // 0x18043e40e: test r13d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e473: mov qword ptr [r12 + 0xf8], rcx
    *(uint64_t*)0x7fff001fef38 = v12353;

    // 0x18043e48f: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e4a8: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18043e4f0: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t798;
    *(uint8_t*)0x7fff001fef66 = t799;
    *(uint8_t*)0x7fff001fef65 = t800;
    *(uint8_t*)0x7fff001fef64 = t801;
    *(uint8_t*)0x7fff001fef63 = t802;
    *(uint8_t*)0x7fff001fef62 = t803;
    *(uint8_t*)0x7fff001fef61 = t804;
    *(uint64_t*)0x7fff001fef60 = v12499;

    // 0x18043e510: mov qword ptr [r12 + 0x138], rcx
    *(uint8_t*)0x7fff001fef7f = t805;
    *(uint8_t*)0x7fff001fef7e = t806;
    *(uint8_t*)0x7fff001fef7d = t807;
    *(uint8_t*)0x7fff001fef7c = t808;
    *(uint8_t*)0x7fff001fef7b = t809;
    *(uint8_t*)0x7fff001fef7a = t810;
    *(uint8_t*)0x7fff001fef79 = t811;
    *(uint64_t*)0x7fff001fef78 = v12536;

    // 0x18043e555: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v12612;

    // 0x18043e5c6: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v12604;

    // 0x18043e5e8: mov qword ptr [r12 + 0x158], rcx
    *(uint64_t*)0x7fff001fef98 = v12756;

    // 0x18043e5f0: mov qword ptr [r12 + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v12746;

    // 0x18043e6a4: mov qword ptr [r12 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v12979;

    // 0x18043e6ea: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t812;
    *(uint8_t*)0x7fff001fefbe = t813;
    *(uint8_t*)0x7fff001fefbd = t814;
    *(uint8_t*)0x7fff001fefbc = t815;
    *(uint8_t*)0x7fff001fefbb = t816;
    *(uint8_t*)0x7fff001fefba = t817;
    *(uint8_t*)0x7fff001fefb9 = t818;
    *(uint64_t*)0x7fff001fefb8 = v13022;

    // 0x18043e705: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v13088;

    // 0x18043e70d: mov qword ptr [r12 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v13080;

    // 0x18043e7cd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v13317;

    // 0x18043e819: mov qword ptr [r12 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v13388;

    // 0x18043e835: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t819;
    *(uint8_t*)0x7fff001feff6 = t820;
    *(uint8_t*)0x7fff001feff5 = t821;
    *(uint8_t*)0x7fff001feff4 = t822;
    *(uint8_t*)0x7fff001feff3 = t823;
    *(uint8_t*)0x7fff001feff2 = t824;
    *(uint8_t*)0x7fff001feff1 = t825;
    *(uint64_t*)0x7fff001feff0 = v13417;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t826;
    *(uint8_t*)0x7fff001feff6 = t827;
    *(uint8_t*)0x7fff001feff5 = t828;
    *(uint8_t*)0x7fff001feff4 = t829;
    *(uint8_t*)0x7fff001feff3 = t830;
    *(uint8_t*)0x7fff001feff2 = t831;
    *(uint8_t*)0x7fff001feff1 = t832;
    *(uint64_t*)0x7fff001feff0 = v13652;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t833;
    *(uint8_t*)0x7fff001fefee = t834;
    *(uint8_t*)0x7fff001fefed = t835;
    *(uint8_t*)0x7fff001fefec = t836;
    *(uint8_t*)0x7fff001fefeb = t837;
    *(uint8_t*)0x7fff001fefea = t838;
    *(uint8_t*)0x7fff001fefe9 = t839;
    *(uint64_t*)0x7fff001fefe8 = v13656;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t840;
    *(uint8_t*)0x7fff001fefe6 = t841;
    *(uint8_t*)0x7fff001fefe5 = t842;
    *(uint8_t*)0x7fff001fefe4 = t843;
    *(uint8_t*)0x7fff001fefe3 = t844;
    *(uint8_t*)0x7fff001fefe2 = t845;
    *(uint8_t*)0x7fff001fefe1 = t846;
    *(uint64_t*)0x7fff001fefe0 = v13676;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v13666;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t847;
    *(uint8_t*)0x7fff001fefd6 = t848;
    *(uint8_t*)0x7fff001fefd5 = t849;
    *(uint8_t*)0x7fff001fefd4 = t850;
    *(uint8_t*)0x7fff001fefd3 = t851;
    *(uint8_t*)0x7fff001fefd2 = t852;
    *(uint8_t*)0x7fff001fefd1 = t853;
    *(uint64_t*)0x7fff001fefd0 = v13672;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t854;
    *(uint8_t*)0x7fff001fefce = t855;
    *(uint8_t*)0x7fff001fefcd = t856;
    *(uint8_t*)0x7fff001fefcc = t857;
    *(uint8_t*)0x7fff001fefcb = t858;
    *(uint8_t*)0x7fff001fefca = t859;
    *(uint8_t*)0x7fff001fefc9 = t860;
    *(uint64_t*)0x7fff001fefc8 = v13630;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t861;
    *(uint8_t*)0x7fff001fefc6 = t862;
    *(uint8_t*)0x7fff001fefc5 = t863;
    *(uint8_t*)0x7fff001fefc4 = t864;
    *(uint8_t*)0x7fff001fefc3 = t865;
    *(uint8_t*)0x7fff001fefc2 = t866;
    *(uint8_t*)0x7fff001fefc1 = t867;
    *(uint64_t*)0x7fff001fefc0 = v13686;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t868;
    *(uint8_t*)0x7fff001fefbe = t869;
    *(uint8_t*)0x7fff001fefbd = t870;
    *(uint8_t*)0x7fff001fefbc = t871;
    *(uint8_t*)0x7fff001fefbb = t872;
    *(uint8_t*)0x7fff001fefba = t873;
    *(uint8_t*)0x7fff001fefb9 = t874;
    *(uint64_t*)0x7fff001fefb8 = v13664;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v13812;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = t875;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x17 = 0x0;
    *(uint8_t*)0x16 = 0x0;
    *(uint8_t*)0x15 = 0x0;
    *(uint8_t*)0x14 = 0x0;
    *(uint8_t*)0x13 = 0x0;
    *(uint8_t*)0x12 = 0x0;
    *(uint8_t*)0x11 = 0x0;
    *(uint64_t*)0x10 = v13812;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x0 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t876;
    *(uint8_t*)0x7fff001fee4e = t877;
    *(uint8_t*)0x7fff001fee4d = t878;
    *(uint8_t*)0x7fff001fee4c = t879;
    *(uint8_t*)0x7fff001fee4b = t880;
    *(uint8_t*)0x7fff001fee4a = t881;
    *(uint8_t*)0x7fff001fee49 = t882;
    *(uint64_t*)0x7fff001fee48 = v13976;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t883;
    *(uint8_t*)0x7fff001fee36 = t884;
    *(uint8_t*)0x7fff001fee35 = t885;
    *(uint8_t*)0x7fff001fee34 = t886;
    *(uint8_t*)0x7fff001fee33 = t887;
    *(uint8_t*)0x7fff001fee32 = t888;
    *(uint8_t*)0x7fff001fee31 = t889;
    *(uint64_t*)0x7fff001fee30 = v13931;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v14045;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint64_t*)0x7fff001fee78 = v13917;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2f = t890;
    *(uint8_t*)0x7fff001fee2e = t891;
    *(uint8_t*)0x7fff001fee2d = t892;
    *(uint8_t*)0x7fff001fee2c = t893;
    *(uint8_t*)0x7fff001fee2b = t894;
    *(uint8_t*)0x7fff001fee2a = t895;
    *(uint8_t*)0x7fff001fee29 = t896;
    *(uint64_t*)0x7fff001fee28 = v14059;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t897;
    *(uint8_t*)0x7fff001fee26 = t898;
    *(uint8_t*)0x7fff001fee25 = t899;
    *(uint8_t*)0x7fff001fee24 = t900;
    *(uint8_t*)0x7fff001fee23 = t901;
    *(uint8_t*)0x7fff001fee22 = t902;
    *(uint8_t*)0x7fff001fee21 = t903;
    *(uint64_t*)0x7fff001fee20 = v13970;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v14170;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t904;
    *(uint8_t*)0x7fff001feebe = t905;
    *(uint8_t*)0x7fff001feebd = t906;
    *(uint8_t*)0x7fff001feebc = t907;
    *(uint8_t*)0x7fff001feebb = t908;
    *(uint8_t*)0x7fff001feeba = t909;
    *(uint8_t*)0x7fff001feeb9 = t910;
    *(uint64_t*)0x7fff001feeb8 = v13915;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t911;
    *(uint8_t*)0x7fff001feec6 = t912;
    *(uint8_t*)0x7fff001feec5 = t913;
    *(uint8_t*)0x7fff001feec4 = t914;
    *(uint8_t*)0x7fff001feec3 = t915;
    *(uint8_t*)0x7fff001feec2 = t916;
    *(uint8_t*)0x7fff001feec1 = t917;
    *(uint64_t*)0x7fff001feec0 = v13646;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v13648;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t918;
    *(uint8_t*)0x7fff001feee6 = t919;
    *(uint8_t*)0x7fff001feee5 = t920;
    *(uint8_t*)0x7fff001feee4 = t921;
    *(uint8_t*)0x7fff001feee3 = t922;
    *(uint8_t*)0x7fff001feee2 = t923;
    *(uint8_t*)0x7fff001feee1 = t924;
    *(uint64_t*)0x7fff001feee0 = v13991;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t925;
    *(uint8_t*)0x7fff001feefe = t926;
    *(uint8_t*)0x7fff001feefd = t927;
    *(uint8_t*)0x7fff001feefc = t928;
    *(uint8_t*)0x7fff001feefb = t929;
    *(uint8_t*)0x7fff001feefa = t930;
    *(uint8_t*)0x7fff001feef9 = t931;
    *(uint64_t*)0x7fff001feef8 = v13988;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t932;
    *(uint8_t*)0x7fff001fee36 = t933;
    *(uint8_t*)0x7fff001fee35 = t934;
    *(uint8_t*)0x7fff001fee34 = t935;
    *(uint8_t*)0x7fff001fee33 = t936;
    *(uint8_t*)0x7fff001fee32 = t937;
    *(uint8_t*)0x7fff001fee31 = t938;
    *(uint64_t*)0x7fff001fee30 = v14186;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v14334;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v13947;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t939;
    *(uint8_t*)0x7fff001fef36 = t940;
    *(uint8_t*)0x7fff001fef35 = t941;
    *(uint8_t*)0x7fff001fef34 = t942;
    *(uint8_t*)0x7fff001fef33 = t943;
    *(uint8_t*)0x7fff001fef32 = t944;
    *(uint8_t*)0x7fff001fef31 = t945;
    *(uint64_t*)0x7fff001fef30 = v14183;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v13982;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t946;
    *(uint8_t*)0x7fff001fef66 = t947;
    *(uint8_t*)0x7fff001fef65 = t948;
    *(uint8_t*)0x7fff001fef64 = t949;
    *(uint8_t*)0x7fff001fef63 = t950;
    *(uint8_t*)0x7fff001fef62 = t951;
    *(uint8_t*)0x7fff001fef61 = t952;
    *(uint64_t*)0x7fff001fef60 = v13979;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t953;
    *(uint8_t*)0x7fff001fef7e = t954;
    *(uint8_t*)0x7fff001fef7d = t955;
    *(uint8_t*)0x7fff001fef7c = t956;
    *(uint8_t*)0x7fff001fef7b = t957;
    *(uint8_t*)0x7fff001fef7a = t958;
    *(uint8_t*)0x7fff001fef79 = t959;
    *(uint64_t*)0x7fff001fef78 = v13985;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint8_t*)0x7fff001fefb7 = t960;
    *(uint8_t*)0x7fff001fefb6 = t961;
    *(uint8_t*)0x7fff001fefb5 = t962;
    *(uint8_t*)0x7fff001fefb4 = t963;
    *(uint8_t*)0x7fff001fefb3 = t964;
    *(uint8_t*)0x7fff001fefb2 = t965;
    *(uint8_t*)0x7fff001fefb1 = t966;
    *(uint64_t*)0x7fff001fefb0 = v14347;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t967;
    *(uint8_t*)0x7fff001fefbe = t968;
    *(uint8_t*)0x7fff001fefbd = t969;
    *(uint8_t*)0x7fff001fefbc = t970;
    *(uint8_t*)0x7fff001fefbb = t971;
    *(uint8_t*)0x7fff001fefba = t972;
    *(uint8_t*)0x7fff001fefb9 = t973;
    *(uint64_t*)0x7fff001fefb8 = v13973;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v13933;

    // 0x1803e6f3b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v14613;

    // 0x1800c7f56: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14646;

    // 0x1800c7f67: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14667;

    // 0x180c6b942: push rbp
    *(uint8_t*)0x7fff001fee37 = t967;
    *(uint8_t*)0x7fff001fee36 = t968;
    *(uint8_t*)0x7fff001fee35 = t969;
    *(uint8_t*)0x7fff001fee34 = t970;
    *(uint8_t*)0x7fff001fee33 = t971;
    *(uint8_t*)0x7fff001fee32 = t972;
    *(uint8_t*)0x7fff001fee31 = t973;
    *(uint64_t*)0x7fff001fee30 = v13973;

    // 0x180c6b951: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14728;

    // 0x180c6b95a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14741;

    // 0x180c6b963: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v14754;

    // 0x180c6b96f: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t974;
    *(uint8_t*)0x7fff001fed6e = t975;
    *(uint8_t*)0x7fff001fed6d = t976;
    *(uint8_t*)0x7fff001fed6c = t977;
    *(uint8_t*)0x7fff001fed6b = t978;
    *(uint8_t*)0x7fff001fed6a = t979;
    *(uint8_t*)0x7fff001fed69 = t980;
    *(uint64_t*)0x7fff001fed68 = v14767;

    // 0x180c6b97e: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t981;
    *(uint8_t*)0x7fff001fedb6 = t982;
    *(uint8_t*)0x7fff001fedb5 = t983;
    *(uint8_t*)0x7fff001fedb4 = t984;
    *(uint8_t*)0x7fff001fedb3 = t985;
    *(uint8_t*)0x7fff001fedb2 = t986;
    *(uint8_t*)0x7fff001fedb1 = t987;
    *(uint64_t*)0x7fff001fedb0 = v14780;

    // 0x180c6b9ab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x70bd6f14347c63d8;

    // 0x180c6b9b2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v14823;

    // 0x180c6b9db: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t988;
    *(uint8_t*)0x7fff001fee06 = t989;
    *(uint8_t*)0x7fff001fee05 = t990;
    *(uint8_t*)0x7fff001fee04 = t991;
    *(uint8_t*)0x7fff001fee03 = t992;
    *(uint8_t*)0x7fff001fee02 = t993;
    *(uint8_t*)0x7fff001fee01 = t994;
    *(uint64_t*)0x7fff001fee00 = v14866;

    // 0x180c6b9e6: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v14793;

    // 0x180c6b9f5: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v14910;

    // 0x180c6ba04: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t995;
    *(uint8_t*)0x7fff001fedf6 = t996;
    *(uint8_t*)0x7fff001fedf5 = t997;
    *(uint8_t*)0x7fff001fedf4 = t998;
    *(uint8_t*)0x7fff001fedf3 = t999;
    *(uint8_t*)0x7fff001fedf2 = t1000;
    *(uint8_t*)0x7fff001fedf1 = t1001;
    *(uint64_t*)0x7fff001fedf0 = v14923;

    // 0x180c6ba10: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t1002;
    *(uint8_t*)0x7fff001fed5e = t1003;
    *(uint8_t*)0x7fff001fed5d = t1004;
    *(uint8_t*)0x7fff001fed5c = t1005;
    *(uint8_t*)0x7fff001fed5b = t1006;
    *(uint8_t*)0x7fff001fed5a = t1007;
    *(uint8_t*)0x7fff001fed59 = t1008;
    *(uint64_t*)0x7fff001fed58 = v14936;

    // 0x180c6ba1f: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t1009;
    *(uint8_t*)0x7fff001fedee = t1010;
    *(uint8_t*)0x7fff001feded = t1011;
    *(uint8_t*)0x7fff001fedec = t1012;
    *(uint8_t*)0x7fff001fedeb = t1013;
    *(uint8_t*)0x7fff001fedea = t1014;
    *(uint8_t*)0x7fff001fede9 = t1015;
    *(uint64_t*)0x7fff001fede8 = v14949;

    // 0x180c6bb24: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v14795;

    // 0x180c6bb55: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bb78: cmp ebx, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bb7f: mov qword ptr [rbp - 0x88], r12
    *(uint64_t*)0x7fff001feda8 = v14609;

    // 0x180c6bb8e: test r12d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bba1: test r14d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bbd8: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v15536;

    // 0x180c6bbe6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15549;

    // 0x180c6bbf2: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v14838;

    // 0x180c6bc0d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x4b8eb6af6028a736;

    // 0x180c6bc13: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v15616;

    // 0x180c6bc20: mov eax, r8d
    *(bytes<0>*)<sym> = t1016;

    // 0x180c6bc23: and eax, ecx
    *(bytes<0>*)<sym> = t1017;

    // 0x180c6bc27: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = t1018;
    *(uint8_t*)0x7fff001fee0a = t1019;
    *(uint8_t*)0x7fff001fee09 = t1020;
    *(uint32_t*)0x7fff001fee08 = v15636;

    // 0x180c6bc2a: lea r14d, [r8 + 0x30]
    *(bytes<0>*)<sym> = t1021;

    // 0x180c6bc2e: and r14d, ecx
    *(bytes<0>*)<sym> = t1022;

    // 0x180c6bc38: mov eax, r15d
    *(bytes<0>*)<sym> = t1023;

    // 0x180c6bc3b: and eax, ecx
    *(bytes<0>*)<sym> = t1024;

    // 0x180c6bc3f: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t1025;
    *(uint8_t*)0x7fff001fee2a = t1026;
    *(uint8_t*)0x7fff001fee29 = t1027;
    *(uint32_t*)0x7fff001fee28 = v15676;

    // 0x180c6bc42: cmp r14d, edx
    *(bytes<0>*)<sym> = t1028;

    // 0x180c6bc45: mov eax, r15d
    *(bytes<0>*)<sym> = t1023;

    // 0x180c6bc48: adc eax, 0
    *(bytes<0>*)<sym> = t1029;

    // 0x180c6bc54: and esi, ecx
    *(bytes<0>*)<sym> = t1030;

    // 0x180c6bc5d: mov eax, edx
    *(bytes<0>*)<sym> = t1031;

    // 0x180c6bc5f: and eax, ecx
    *(bytes<0>*)<sym> = t1032;

    // 0x180c6bc61: cmp esi, ebx
    *(bytes<0>*)<sym> = t1033;

    // 0x180c6bc63: mov esi, edx
    *(bytes<0>*)<sym> = t1031;

    // 0x180c6bc65: adc esi, 0
    *(bytes<0>*)<sym> = t1034;

    // 0x180c6bc7e: and ebx, ecx
    *(bytes<0>*)<sym> = t1035;

    // 0x180c6bc87: cmp eax, ebx
    *(bytes<0>*)<sym> = t1036;

    // 0x180c6bc97: movzx r10d, bl
    *(bytes<0>*)<sym> = t1037;
    *(bytes<0>*)<sym> = t1038;

    // 0x180c6bcb3: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v15876;

    // 0x180c6bcc6: lea r11d, [r8 + 0x38]
    *(bytes<0>*)<sym> = t1039;

    // 0x180c6bcf9: and r11d, ecx
    *(bytes<0>*)<sym> = t1040;

    // 0x180c6bcfc: cmp r11d, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t1041;

    // 0x180c6bd00: adc r15d, 0
    *(bytes<0>*)<sym> = t1042;

    // 0x180c6bd0e: and ebx, ecx
    *(bytes<0>*)<sym> = t1043;

    // 0x180c6bd10: cmp ebx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t1044;

    // 0x180c6bd13: adc edx, 0
    *(bytes<0>*)<sym> = t1045;

    // 0x180c6bd2c: and ebx, ecx
    *(bytes<0>*)<sym> = t1046;

    // 0x180c6bd2e: cmp eax, ebx
    *(bytes<0>*)<sym> = t1047;

    // 0x180c6bd4c: movzx eax, al
    *(bytes<0>*)<sym> = t1048;
    *(bytes<0>*)<sym> = t1049;

    // 0x180c6bd7f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v16163;

    // 0x180c6bd90: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v16183;

    // 0x180c6bd9f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v16212;

    // 0x180c6bda7: lea ebx, [r10 + 0x30]
    *(bytes<0>*)<sym> = t1050;

    // 0x180c6bdab: and ebx, ecx
    *(bytes<0>*)<sym> = t1051;

    // 0x180c6bdb6: cmp ebx, 0x30
    *(bytes<0>*)<sym> = t1052;

    // 0x180c6bdbc: add edx, eax
    *(bytes<0>*)<sym> = t1053;

    // 0x180c6bdd2: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t1054;

    // 0x180c6bddc: and r8d, eax
    *(bytes<0>*)<sym> = t1055;

    // 0x180c6bddf: add r8d, esi
    *(bytes<0>*)<sym> = t1056;

    // 0x180c6bde2: or edx, r8d
    *(bytes<0>*)<sym> = t1057;

    // 0x180c6bdf3: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t1058;

    // 0x180c6be01: movzx eax, al
    *(bytes<0>*)<sym> = t1059;
    *(bytes<0>*)<sym> = t1060;

    // 0x180c6be10: sub qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t1061;
    *(uint8_t*)0x7fff001fee16 = t1062;
    *(uint8_t*)0x7fff001fee15 = t1063;
    *(uint8_t*)0x7fff001fee14 = t1064;
    *(uint8_t*)0x7fff001fee13 = t1065;
    *(uint8_t*)0x7fff001fee12 = t1066;
    *(uint8_t*)0x7fff001fee11 = t1067;
    *(uint64_t*)0x7fff001fee10 = t233;

    // 0x180c6be27: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v16070;

    // 0x180c6be35: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v16159;

    // 0x180c6be3f: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be47: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be78: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be82: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6be9c: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6beec: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6befb: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bf10: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6bfb0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v16944;

    // 0x180c6bfd3: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v17053;

    // 0x180c6c02b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180c6c038: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v17241;

    // 0x180c6c144: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v17565;

    // 0x180c6c14e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v17585;

    // 0x180c6c174: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v17637;

    // 0x180c6c1ba: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v17717;

    // 0x180c6c27d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v17942;

    // 0x180c6c293: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v17965;

    // 0x180c6c2f6: cmp r8, rcx
    *(bytes<0>*)<sym> = t1068;

    // 0x180c6c32b: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v18144;

    // 0x180c6c339: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t1069;
    *(uint8_t*)0x7fff001fedce = t1070;
    *(uint8_t*)0x7fff001fedcd = t1071;
    *(uint8_t*)0x7fff001fedcc = t1072;
    *(uint8_t*)0x7fff001fedcb = t1073;
    *(uint8_t*)0x7fff001fedca = t1074;
    *(uint8_t*)0x7fff001fedc9 = t1075;
    *(uint64_t*)0x7fff001fedc8 = v18173;

    // 0x180c6c41d: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v18439;

    // 0x180c6c46d: cmp rbx, rcx
    *(bytes<0>*)<sym> = t1076;

    // 0x180c6c4af: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v18595;

    // 0x180c6c53a: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v18786;

    // 0x180c6c564: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v18847;

    // 0x180c6c5b6: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v18957;

    // 0x180c6c5c4: mov qword ptr [rcx], rbx
    *(uint64_t*)0x7fff001fee40 = v18855;

    // 0x180c6c5c7: mov qword ptr [rcx + 0x38], r9
    *(uint64_t*)0x7fff001fee78 = v18979;

    // 0x180c6c618: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v18841;

    // 0x180c6c61f: mov qword ptr [rcx + 0x78], rax
    *(uint64_t*)0x7fff001feeb8 = v19132;

    // 0x180c6c62f: cmp qword ptr [rbp - 0xb0], 0
    *(bytes<0>*)<sym> = v17717;

    // 0x180c6c687: mov qword ptr [rcx + 0x80], rsi
    *(uint64_t*)0x7fff001feec0 = v19294;

    // 0x180c6c6d7: mov qword ptr [rcx + 0xc8], rsi
    *(uint64_t*)0x7fff001fef08 = v19383;

    // 0x180c6c7b9: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t1077;
    *(uint8_t*)0x7fff001fefb6 = t1078;
    *(uint8_t*)0x7fff001fefb5 = t1079;
    *(uint8_t*)0x7fff001fefb4 = t1080;
    *(uint8_t*)0x7fff001fefb3 = t1081;
    *(uint8_t*)0x7fff001fefb2 = t1082;
    *(uint8_t*)0x7fff001fefb1 = t1083;
    *(uint64_t*)0x7fff001fefb0 = v19582;

    // 0x180c6c81d: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v19721;

    // 0x180c6c82f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v19740;

    // 0x180c6c841: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v19753;

    // 0x180c6c85b: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t1084;
    *(uint8_t*)0x7fff001feff6 = t1085;
    *(uint8_t*)0x7fff001feff5 = t1086;
    *(uint8_t*)0x7fff001feff4 = t1087;
    *(uint8_t*)0x7fff001feff3 = t1088;
    *(uint8_t*)0x7fff001feff2 = t1089;
    *(uint8_t*)0x7fff001feff1 = t1090;
    *(uint64_t*)0x7fff001feff0 = v19776;

    // 0x18039bf16: call 0x180002780
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xbf;
    *(uint64_t*)0x7fff001feff8 = 0x18039bf1b;

    // 0x180002780: push r15
    *(uint8_t*)0x7fff001feff7 = t1091;
    *(uint8_t*)0x7fff001feff6 = t1092;
    *(uint8_t*)0x7fff001feff5 = t1093;
    *(uint8_t*)0x7fff001feff4 = t1094;
    *(uint8_t*)0x7fff001feff3 = t1095;
    *(uint8_t*)0x7fff001feff2 = t1096;
    *(uint8_t*)0x7fff001feff1 = t1097;
    *(uint64_t*)0x7fff001feff0 = v19959;

    // 0x180002782: push r14
    *(uint8_t*)0x7fff001fefef = t1098;
    *(uint8_t*)0x7fff001fefee = t1099;
    *(uint8_t*)0x7fff001fefed = t1100;
    *(uint8_t*)0x7fff001fefec = t1101;
    *(uint8_t*)0x7fff001fefeb = t1102;
    *(uint8_t*)0x7fff001fefea = t1103;
    *(uint8_t*)0x7fff001fefe9 = t1104;
    *(uint64_t*)0x7fff001fefe8 = v19963;

    // 0x180002784: push r13
    *(uint8_t*)0x7fff001fefe7 = t1105;
    *(uint8_t*)0x7fff001fefe6 = t1106;
    *(uint8_t*)0x7fff001fefe5 = t1107;
    *(uint8_t*)0x7fff001fefe4 = t1108;
    *(uint8_t*)0x7fff001fefe3 = t1109;
    *(uint8_t*)0x7fff001fefe2 = t1110;
    *(uint8_t*)0x7fff001fefe1 = t1111;
    *(uint64_t*)0x7fff001fefe0 = v19983;

    // 0x180002786: push r12
    *(uint64_t*)0x7fff001fefd8 = v19973;

    // 0x180002788: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1112;
    *(uint8_t*)0x7fff001fefd6 = t1113;
    *(uint8_t*)0x7fff001fefd5 = t1114;
    *(uint8_t*)0x7fff001fefd4 = t1115;
    *(uint8_t*)0x7fff001fefd3 = t1116;
    *(uint8_t*)0x7fff001fefd2 = t1117;
    *(uint8_t*)0x7fff001fefd1 = t1118;
    *(uint64_t*)0x7fff001fefd0 = v19979;

    // 0x180002789: push rdi
    *(uint8_t*)0x7fff001fefcf = t1119;
    *(uint8_t*)0x7fff001fefce = t1120;
    *(uint8_t*)0x7fff001fefcd = t1121;
    *(uint8_t*)0x7fff001fefcc = t1122;
    *(uint8_t*)0x7fff001fefcb = t1123;
    *(uint8_t*)0x7fff001fefca = t1124;
    *(uint8_t*)0x7fff001fefc9 = t1125;
    *(uint64_t*)0x7fff001fefc8 = v19937;

    // 0x18000278a: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1126;
    *(uint8_t*)0x7fff001fefc6 = t1127;
    *(uint8_t*)0x7fff001fefc5 = t1128;
    *(uint8_t*)0x7fff001fefc4 = t1129;
    *(uint8_t*)0x7fff001fefc3 = t1130;
    *(uint8_t*)0x7fff001fefc2 = t1131;
    *(uint8_t*)0x7fff001fefc1 = t1132;
    *(uint64_t*)0x7fff001fefc0 = v19993;

    // 0x18000278b: push rbx
    *(uint8_t*)0x7fff001fefbf = t1133;
    *(uint8_t*)0x7fff001fefbe = t1134;
    *(uint8_t*)0x7fff001fefbd = t1135;
    *(uint8_t*)0x7fff001fefbc = t1136;
    *(uint8_t*)0x7fff001fefbb = t1137;
    *(uint8_t*)0x7fff001fefba = t1138;
    *(uint8_t*)0x7fff001fefb9 = t1139;
    *(uint64_t*)0x7fff001fefb8 = v19971;

    // 0x1800027e1: cmp rbx, rbp
    *(bytes<0>*)<sym> = v20119;

    // 0x180002968: cmp rbp, r15
    *(bytes<0>*)<sym> = 0xb8316039a473545;

    // 0x180002970: mov qword ptr [r9 + 0x10], rbx
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint64_t*)0x7fff001ff190 = v20119;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x18000297f: mov byte ptr [rdi + rbx], 0
    *(uint8_t*)0x7fff001ff180 = 0x0;

    // 0x18039bf23: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xbf;
    *(uint64_t*)0x7fff001fee38 = 0x18039bf28;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t1140;
    *(uint8_t*)0x7fff001fee4e = t1141;
    *(uint8_t*)0x7fff001fee4d = t1142;
    *(uint8_t*)0x7fff001fee4c = t1143;
    *(uint8_t*)0x7fff001fee4b = t1144;
    *(uint8_t*)0x7fff001fee4a = t1145;
    *(uint8_t*)0x7fff001fee49 = t1146;
    *(uint64_t*)0x7fff001fee48 = v20283;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v20238;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v20352;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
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
    *(uint64_t*)0x7fff001fee78 = v20224;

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
    *(uint64_t*)0x7fff001fee28 = v20366;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t1147;
    *(uint8_t*)0x7fff001fee26 = t1148;
    *(uint8_t*)0x7fff001fee25 = t1149;
    *(uint8_t*)0x7fff001fee24 = t1150;
    *(uint8_t*)0x7fff001fee23 = t1151;
    *(uint8_t*)0x7fff001fee22 = t1152;
    *(uint8_t*)0x7fff001fee21 = t1153;
    *(uint64_t*)0x7fff001fee20 = v20277;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v20477;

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
    *(uint64_t*)0x7fff001feeb8 = v20222;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xf0;
    *(uint64_t*)0x7fff001feec0 = v19953;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v19955;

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
    *(uint8_t*)0x7fff001feee7 = t1154;
    *(uint8_t*)0x7fff001feee6 = t1155;
    *(uint8_t*)0x7fff001feee5 = t1156;
    *(uint8_t*)0x7fff001feee4 = t1157;
    *(uint8_t*)0x7fff001feee3 = t1158;
    *(uint8_t*)0x7fff001feee2 = t1159;
    *(uint8_t*)0x7fff001feee1 = t1160;
    *(uint64_t*)0x7fff001feee0 = v20298;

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
    *(uint8_t*)0x7fff001feeff = t1161;
    *(uint8_t*)0x7fff001feefe = t1162;
    *(uint8_t*)0x7fff001feefd = t1163;
    *(uint8_t*)0x7fff001feefc = t1164;
    *(uint8_t*)0x7fff001feefb = t1165;
    *(uint8_t*)0x7fff001feefa = t1166;
    *(uint8_t*)0x7fff001feef9 = t1167;
    *(uint64_t*)0x7fff001feef8 = v20295;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v20493;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v20641;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x80;
    *(uint8_t*)0x7fff001fef0a = 0x29;
    *(uint8_t*)0x7fff001fef09 = 0x1f;
    *(uint64_t*)0x7fff001fef08 = v20254;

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
    *(uint8_t*)0x7fff001fef37 = t1168;
    *(uint8_t*)0x7fff001fef36 = t1169;
    *(uint8_t*)0x7fff001fef35 = t1170;
    *(uint8_t*)0x7fff001fef34 = t1171;
    *(uint8_t*)0x7fff001fef33 = t1172;
    *(uint8_t*)0x7fff001fef32 = t1173;
    *(uint8_t*)0x7fff001fef31 = t1174;
    *(uint64_t*)0x7fff001fef30 = v20490;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v20289;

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
    *(uint8_t*)0x7fff001fef67 = t1175;
    *(uint8_t*)0x7fff001fef66 = t1176;
    *(uint8_t*)0x7fff001fef65 = t1177;
    *(uint8_t*)0x7fff001fef64 = t1178;
    *(uint8_t*)0x7fff001fef63 = t1179;
    *(uint8_t*)0x7fff001fef62 = t1180;
    *(uint8_t*)0x7fff001fef61 = t1181;
    *(uint64_t*)0x7fff001fef60 = v20286;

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
    *(uint8_t*)0x7fff001fef7f = t1182;
    *(uint8_t*)0x7fff001fef7e = t1183;
    *(uint8_t*)0x7fff001fef7d = t1184;
    *(uint8_t*)0x7fff001fef7c = t1185;
    *(uint8_t*)0x7fff001fef7b = t1186;
    *(uint8_t*)0x7fff001fef7a = t1187;
    *(uint8_t*)0x7fff001fef79 = t1188;
    *(uint64_t*)0x7fff001fef78 = v20292;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf1;
    *(uint64_t*)0x7fff001fefb0 = v20654;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t1189;
    *(uint8_t*)0x7fff001fefbe = t1190;
    *(uint8_t*)0x7fff001fefbd = t1191;
    *(uint8_t*)0x7fff001fefbc = t1192;
    *(uint8_t*)0x7fff001fefbb = t1193;
    *(uint8_t*)0x7fff001fefba = t1194;
    *(uint8_t*)0x7fff001fefb9 = t1195;
    *(uint64_t*)0x7fff001fefb8 = v20280;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v20240;

    // 0x18039bf32: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v20920;

    // 0x1814f914e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v20953;

    // 0x1814f915f: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x20;
    *(uint8_t*)0x7fff001fefde = 0xf2;
    *(uint8_t*)0x7fff001fefdd = 0xb5;
    *(uint8_t*)0x7fff001fefdc = 0x19;
    *(uint8_t*)0x7fff001fefdb = 0xc7;
    *(uint8_t*)0x7fff001fefda = 0x23;
    *(uint8_t*)0x7fff001fefd9 = 0x98;
    *(uint64_t*)0x7fff001fefd8 = v20974;

    // 0x1806f7935: push rbp
    *(uint8_t*)0x7fff001fee37 = t1189;
    *(uint8_t*)0x7fff001fee36 = t1190;
    *(uint8_t*)0x7fff001fee35 = t1191;
    *(uint8_t*)0x7fff001fee34 = t1192;
    *(uint8_t*)0x7fff001fee33 = t1193;
    *(uint8_t*)0x7fff001fee32 = t1194;
    *(uint8_t*)0x7fff001fee31 = t1195;
    *(uint64_t*)0x7fff001fee30 = v20280;

    // 0x1806f7944: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe0;
    *(uint8_t*)0x7fff001fed9e = 0xc8;
    *(uint8_t*)0x7fff001fed9d = 0xb6;
    *(uint8_t*)0x7fff001fed9c = 0x6c;
    *(uint8_t*)0x7fff001fed9b = 0x78;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0xde;
    *(uint64_t*)0x7fff001fed98 = v21035;

    // 0x1806f7950: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t1196;
    *(uint8_t*)0x7fff001fee2e = t1197;
    *(uint8_t*)0x7fff001fee2d = t1198;
    *(uint8_t*)0x7fff001fee2c = t1199;
    *(uint8_t*)0x7fff001fee2b = t1200;
    *(uint8_t*)0x7fff001fee2a = t1201;
    *(uint8_t*)0x7fff001fee29 = t1202;
    *(uint64_t*)0x7fff001fee28 = v21048;

    // 0x1806f7959: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v21061;

    // 0x1806f7962: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v21074;

    // 0x1806f7995: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xbe349c3e3249dede;

    // 0x1806f79c3: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v21155;

    // 0x1806f79ce: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v21121;

    // 0x1806f79d8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v21089;

    // 0x1806f79e3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v21212;

    // 0x1806f79f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t1203;
    *(uint8_t*)0x7fff001fed3e = t1204;
    *(uint8_t*)0x7fff001fed3d = t1205;
    *(uint8_t*)0x7fff001fed3c = t1206;
    *(uint8_t*)0x7fff001fed3b = t1207;
    *(uint8_t*)0x7fff001fed3a = t1208;
    *(uint8_t*)0x7fff001fed39 = t1209;
    *(uint64_t*)0x7fff001fed38 = v21225;

    // 0x1806f7a06: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t1210;
    *(uint8_t*)0x7fff001fed46 = t1211;
    *(uint8_t*)0x7fff001fed45 = t1212;
    *(uint8_t*)0x7fff001fed44 = t1213;
    *(uint8_t*)0x7fff001fed43 = t1214;
    *(uint8_t*)0x7fff001fed42 = t1215;
    *(uint8_t*)0x7fff001fed41 = t1216;
    *(uint64_t*)0x7fff001fed40 = v21240;

    // 0x1806f7a14: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t1217;
    *(uint8_t*)0x7fff001fed5e = t1218;
    *(uint8_t*)0x7fff001fed5d = t1219;
    *(uint8_t*)0x7fff001fed5c = t1220;
    *(uint8_t*)0x7fff001fed5b = t1221;
    *(uint8_t*)0x7fff001fed5a = t1222;
    *(uint8_t*)0x7fff001fed59 = t1223;
    *(uint64_t*)0x7fff001fed58 = v21253;

    // 0x1806f7a22: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xf1;
    *(uint64_t*)0x7fff001fedc8 = v21266;

    // 0x1806f7a2d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x80;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v21279;

    // 0x1806f7a42: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21294;

    // 0x1806f7a7e: cmp r12, r8
    *(bytes<0>*)<sym> = 0x7195ae1cd6f0c331;

    // 0x1806f7a91: cmp r12, r14
    *(bytes<0>*)<sym> = 0x7195ae1cd6f0c332;

    // 0x1806f7ae9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21436;

    // 0x1806f7af6: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1806f7b0d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f7b5e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x3f71178765b6f046;

    // 0x1806f7b90: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v21657;

    // 0x1806f7bda: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0x2c;
    *(uint8_t*)0x7fff001fed63 = 0xe0;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v21793;

    // 0x1806f7c20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x4a;
    *(uint8_t*)0x7fff001fed6e = 0xa9;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0x5a;
    *(uint8_t*)0x7fff001fed6b = 0xd5;
    *(uint8_t*)0x7fff001fed6a = 0x19;
    *(uint8_t*)0x7fff001fed69 = 0x6f;
    *(uint64_t*)0x7fff001fed68 = v21863;

    // 0x1806f7c8c: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x98;
    *(uint8_t*)0x7fff001fed56 = 0x12;
    *(uint8_t*)0x7fff001fed55 = 0xb6;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v21997;

    // 0x1806f7cb5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v22048;

    // 0x1806f7cc9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v21937;

    // 0x1806f7d02: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22146;

    // 0x1806f7d4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x33bf2094106a0b58;

    // 0x1806f7d52: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v22250;

    // 0x1806f7d63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22267;

    // 0x1806f7e28: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22497;

    // 0x1806f7e74: cmp r11, rcx
    *(bytes<0>*)<sym> = t1224;

    // 0x1806f7ea5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22647;

    // 0x1806f7f8e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22931;

    // 0x1806f7fd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2a3c54b1462f97f8;

    // 0x1806f801a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0xb5;
    *(uint8_t*)0x7fff001fed7e = 0xc4;
    *(uint8_t*)0x7fff001fed7d = 0xf6;
    *(uint8_t*)0x7fff001fed7c = 0x48;
    *(uint8_t*)0x7fff001fed7b = 0x4a;
    *(uint8_t*)0x7fff001fed7a = 0xcc;
    *(uint8_t*)0x7fff001fed79 = 0x7b;
    *(uint64_t*)0x7fff001fed78 = v23096;

    // 0x1806f8122: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v23038;

    // 0x1806f814f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v23427;

    // 0x1806f81be: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23522;

    // 0x1806f81c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xcc;
    *(uint8_t*)0x7fff001fee26 = 0xf1;
    *(uint8_t*)0x7fff001fee25 = 0xda;
    *(uint8_t*)0x7fff001fee24 = 0xdd;
    *(uint8_t*)0x7fff001fee23 = 0xe6;
    *(uint8_t*)0x7fff001fee22 = 0xd3;
    *(uint8_t*)0x7fff001fee21 = 0xde;
    *(uint64_t*)0x7fff001fee20 = v23630;

    // 0x1806f81ec: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v23681;

    // 0x1806f8204: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v23719;

    // 0x1806f8212: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v23741;

    // 0x1806f821e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf1;
    *(uint64_t*)0x7fff001fedf8 = v23762;

    // 0x1806f8229: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v23785;

    // 0x1806f8237: mov r13d, r9d
    *(bytes<0>*)<sym> = t1225;

    // 0x1806f823f: and r13d, edx
    *(bytes<0>*)<sym> = t1226;

    // 0x1806f8247: mov ecx, r9d
    *(bytes<0>*)<sym> = t1225;

    // 0x1806f824a: and ecx, eax
    *(bytes<0>*)<sym> = t1227;

    // 0x1806f824c: add ecx, ecx
    *(bytes<0>*)<sym> = t1228;

    // 0x1806f824e: add eax, r9d
    *(bytes<0>*)<sym> = t1229;

    // 0x1806f8251: and eax, edx
    *(bytes<0>*)<sym> = t1230;

    // 0x1806f8253: neg ecx
    *(bytes<0>*)<sym> = t1231;

    // 0x1806f8255: add ecx, r9d
    *(bytes<0>*)<sym> = t1232;

    // 0x1806f8258: add ecx, 0x4ff913
    *(bytes<0>*)<sym> = t1233;

    // 0x1806f825e: and ecx, edx
    *(bytes<0>*)<sym> = t1234;

    // 0x1806f8267: mov r8d, esi
    *(bytes<0>*)<sym> = t1235;

    // 0x1806f826a: and r8d, edx
    *(bytes<0>*)<sym> = t1236;

    // 0x1806f827a: and ebx, 0xff8d920a
    *(bytes<0>*)<sym> = t1237;

    // 0x1806f8282: cmp ecx, eax
    *(bytes<0>*)<sym> = t1238;

    // 0x1806f8288: cmp eax, r13d
    *(bytes<0>*)<sym> = t1239;

    // 0x1806f828b: adc esi, 0xffc6c905
    *(bytes<0>*)<sym> = t1240;

    // 0x1806f8293: sub eax, ebx
    *(bytes<0>*)<sym> = t1241;

    // 0x1806f8295: sub eax, edi
    *(bytes<0>*)<sym> = t1242;

    // 0x1806f82a0: and edx, r15d
    *(bytes<0>*)<sym> = t1243;

    // 0x1806f82a3: and esi, r15d
    *(bytes<0>*)<sym> = t1244;

    // 0x1806f82b1: and r9d, 0x446b
    *(bytes<0>*)<sym> = t1245;

    // 0x1806f82ba: cmp edx, esi
    *(bytes<0>*)<sym> = t1246;

    // 0x1806f82d7: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fed2f = 0x4a;
    *(uint8_t*)0x7fff001fed2e = 0xa9;
    *(uint8_t*)0x7fff001fed2d = 0x7f;
    *(uint8_t*)0x7fff001fed2c = 0x5a;
    *(uint8_t*)0x7fff001fed2b = 0xd5;
    *(uint8_t*)0x7fff001fed2a = 0x19;
    *(uint8_t*)0x7fff001fed29 = 0x6f;
    *(uint64_t*)0x7fff001fed28 = v24062;

    // 0x1806f82db: or ebx, edi
    *(bytes<0>*)<sym> = t1247;

    // 0x1806f82dd: neg ebx
    *(bytes<0>*)<sym> = t1248;

    // 0x1806f82e1: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t1249;

    // 0x1806f82ea: and edx, edi
    *(bytes<0>*)<sym> = t1250;

    // 0x1806f82ec: or edx, eax
    *(bytes<0>*)<sym> = t1251;

    // 0x1806f82ee: add edx, r9d
    *(bytes<0>*)<sym> = t1252;

    // 0x1806f82f1: cmp esi, r8d
    *(bytes<0>*)<sym> = t1253;

    // 0x1806f82fc: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = 0xcc;
    *(uint8_t*)0x7fff001fee46 = 0xf1;
    *(uint8_t*)0x7fff001fee45 = 0xda;
    *(uint8_t*)0x7fff001fee44 = 0xdd;
    *(uint8_t*)0x7fff001fee43 = 0xe6;
    *(uint8_t*)0x7fff001fee42 = 0xd3;
    *(uint8_t*)0x7fff001fee41 = 0xde;
    *(uint64_t*)0x7fff001fee40 = v24143;

    // 0x1806f8303: mov qword ptr [r8 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v24156;

    // 0x1806f830c: sub r13d, edx
    *(bytes<0>*)<sym> = t1254;

    // 0x1806f831c: add r13d, 0x2235
    *(bytes<0>*)<sym> = t1255;

    // 0x1806f8338: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v24231;

    // 0x1806f8365: mov qword ptr [r8 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint64_t*)0x7fff001feeb8 = v24297;

    // 0x1806f8374: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v24318;
```
