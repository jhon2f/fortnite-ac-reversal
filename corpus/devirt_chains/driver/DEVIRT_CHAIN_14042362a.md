# Devirtualized pseudocode — chain driver_14042362a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042362a` |
| seed | `0x2433a3fe2be990dd` |
| insns_emulated | `3693` |
| expected_insns | `969` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c85` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 981 |
| raw mem_writes | 6394 |
| stmts after lifting | 2247 |
| constant-only writes before fold | 1267 |
| constant-only writes after fold  | 1267 |
| byte-stores coalesced | 117 |
| stmts killed by DCE | 715 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c87
```

## CSE common sub-expressions

```
    t1 = (v5039 ^ v5037)
    t2 = (v5041 * v5037)
    t3 = (v5052 >> 0x3c)
    t4 = (v5061 >> 0x20)
    t5 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
    t6 = (v5070 ^ v5048)
    t7 = (v5112 * v5037)
    t8 = (v5125 ^ v5123)
    t9 = (v5127 * v5123)
   t10 = (v5138 >> 0x3c)
   t11 = (v5147 >> 0x20)
   t12 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
   t13 = (v5156 ^ v5134)
   t14 = (v5163 * v5123)
   t15 = (v5170 ^ v5119)
   t16 = (v5183 ^ v5181)
   t17 = (v5185 * v5181)
   t18 = (v5196 >> 0x3c)
   t19 = (v5205 >> 0x20)
   t20 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t21 = (v5221 ^ v5174)
   t22 = (v5214 ^ v5192)
   t23 = (v5230 * v5181)
   t24 = (v5237 ^ v5119)
   t25 = (v5248 ^ v5241)
   t26 = (v5250 | v5223)
   t27 = (v5266 ^ v5264)
   t28 = (v5268 * v5264)
   t29 = (v5279 >> 0x3c)
   t30 = (v5288 >> 0x20)
   t31 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
   t32 = (v5297 ^ v5275)
   t33 = (v5304 * v5264)
   t34 = (v5311 ^ v5119)
   t35 = (v5322 ^ v5315)
   t36 = (v5324 | v5257)
   t37 = concat(0x0, ((v5404 == 1) ? 0x1 : 0x0))
   t38 = (v5410 ^ v5408)
   t39 = (v5412 * v5408)
   t40 = (v5423 >> 0x3c)
   t41 = (v5432 >> 0x20)
   t42 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
   t43 = zext<?>(v5465)
   t44 = (v5441 ^ v5419)
   t45 = (v5484 * v5408)
   t46 = (v5491 ^ v5119)
   t47 = (v5495 - v5502)
   t48 = (v5518 + v5510)
   t49 = (v5520 * v5466)
   t50 = (v5528 + v5502)
   t51 = (v5544 ^ v5540)
   t52 = (v5546 * v5540)
   t53 = (v5557 >> 0x3c)
   t54 = (v5566 >> 0x20)
   t55 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
   t56 = (v5575 ^ v5553)
   t57 = (v5591 ^ v5589)
   t58 = (v5593 * v5589)
   t59 = (v5604 >> 0x3c)
   t60 = (v5613 >> 0x20)
   t61 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t62 = (v5582 * v5540)
   t63 = (v5622 ^ v5600)
   t64 = (v5633 * v5589)
   t65 = (v5629 ^ v5640)
   t66 = (v5653 ^ v5651)
   t67 = (v5655 * v5651)
   t68 = (v5666 >> 0x3c)
   t69 = (v5675 >> 0x20)
   t70 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t71 = (v5691 ^ v5644)
   t72 = (v5684 ^ v5662)
   t73 = (v5700 * v5651)
   t74 = (v5707 ^ v5640)
   t75 = (v5718 ^ v5711)
   t76 = (v5720 | v5693)
   t77 = (v5736 ^ v5734)
   t78 = (v5738 * v5734)
   t79 = (v5749 >> 0x3c)
   t80 = (v5758 >> 0x20)
   t81 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
   t82 = (v5767 ^ v5745)
   t83 = (v5774 * v5734)
   t84 = (v5781 ^ v5640)
   t85 = (v5792 ^ v5785)
   t86 = (v5812 - v5532)
   t87 = (v5794 | v5727)
   t88 = concat(0x0, ((v5851 == 1) ? 0x1 : 0x0))
   t89 = (v5865 ^ v5863)
   t90 = (v5867 * v5863)
   t91 = (v5878 >> 0x3c)
   t92 = (v5887 >> 0x20)
   t93 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t94 = zext<?>(v5914)
   t95 = (v5896 ^ v5874)
   t96 = (v5933 * v5863)
   t97 = (v5940 ^ v5640)
   t98 = (v5944 - v5532)
   t99 = (v5951 - v5835)
  t100 = (v6009 + v5959)
  t101 = (v6011 * v5915)
  t102 = (v5835 + v6081)
  t103 = (v6406 + v5532)
  t104 = (v6416 - v5532)
  t105 = (v6418 - v5835)
  t106 = (v6426 - v6081)
  t107 = (v6442 - v6408)
  t108 = (v6464 + v6456)
  t109 = (v6408 + v4254)
  t110 = (v6490 + v6482)
  t111 = (v6523 | v5352)
  t112 = (v6539 & v5542)
  t113 = (v6543 + v6543)
  t114 = (v6558 + v5542)
  t115 = (v6560 - v6550)
  t116 = zext<?>(v6605)
  t117 = zext<?>(v6613)
  t118 = zext<?>(v6623)
  t119 = (v6624 * v6595)
  t120 = (v6637 & v6635)
  t121 = (v6568 & v6635)
  t122 = (v6653 >> 0x24)
  t123 = (v6541 >> 0x23)
  t124 = zext<?>(v6669)
  t125 = zext<?>(v6685)
  t126 = (v6570 & v6635)
  t127 = zext<?>(v6709)
  t128 = zext<?>(v6718)
  t129 = (v6719 << 0x24)
  t130 = (v6734 + v6727)
  t131 = (v6742 - v6631)
  t132 = (v6595 - v6631)
  t133 = (v6837 * v6839)
  t134 = (v6839 - v6847)
  t135 = (v6849 + v6857)
  t136 = (v6867 * v6859)
  t137 = (v6830 + v6869)
  t138 = (v6875 - v6882)
  t139 = (v6898 + v6890)
  t140 = (v6859 - v6910)
  t141 = (v6923 - v6869)
  t142 = (v6931 * v6916)
  t143 = (v6841 - v6847)
  t144 = (v6943 - v6910)
  t145 = (v6951 - v6869)
  t146 = (v6959 - v6939)
  t147 = (v6967 + v6857)
  t148 = (v6869 + v6847)
  t149 = (v6983 + v6910)
  t150 = (v6991 + v6939)
  t151 = (v7007 + v6999)
  t152 = (v7053 - v7046)
  t153 = (v7063 + v7055)
  t154 = (v7073 * v7065)
  t155 = (v7088 - v7075)
  t156 = (v7104 + v7096)
  t157 = (v7065 - v7075)
  t158 = (v7075 + v7046)
  t159 = (v7114 - v7132)
  t160 = (v7122 + v7132)
  t161 = (v7152 + v7144)
  t162 = (v7136 * v7162)
  t163 = (v7154 + v7171)
  t164 = (v7194 * v7196)
  t165 = (v7204 - v7198)
  t166 = (v7196 - v7198)
  t167 = (v7218 - v7214)
  t168 = (v7198 + v7234)
  t169 = (v7236 + v7214)
  t170 = (v7226 * v7162)
  t171 = (v7244 + v7252)
  t172 = (v7284 - v7277)
  t173 = (v7294 + v7286)
  t174 = (v7352 + v7346)
  t175 = (v7381 * v7383)
  t176 = (v7414 - v3336)
  t177 = (v7416 + v7424)
  t178 = (v6532 * v7426)
  t179 = (v7438 - v7434)
  t180 = (v7426 - v7434)
  t181 = (v7452 - v7448)
  t182 = (v7460 * v7162)
  t183 = (v7434 + v7234)
  t184 = (v7472 + v7448)
  t185 = (v7480 + v7468)
  t186 = (v7562 * v5466)
  t187 = (v7556 - v7570)
  t188 = (v7582 + v7574)
  t189 = (v7574 - v7592)
  t190 = (v7604 * v5915)
  t191 = (v7596 - v7606)
  t192 = (v7618 + v7610)
  t193 = (v7638 + v7632)
  t194 = (v7658 + v7570)
  t195 = (v7666 + v7592)
  t196 = (v7674 + v7606)
  t197 = (v7706 + v7698)
  t198 = (v7708 + v6504)
  t199 = (v7959 * v7957)
  t200 = (v7965 >> 0x20)
  t201 = (v7974 >> 0x3c)
  t202 = (v7967 >> (zext<64>(extract<7:0>(v7976)) & 0x3f))
  t203 = (v7983 ^ v7961)
  t204 = (v7990 * v7957)
  t205 = (v7997 ^ v7951)
  t206 = (v8008 * v8001)
  t207 = (v8014 ^ v8010)
  t208 = (v8016 * v7949)
  t209 = (v8027 * v8001)
  t210 = -(v8029)
  t211 = (v8045 * v8001)
  t212 = -(v8047)
  t213 = (v8063 * v8001)
  t214 = (v8069 ^ v7951)
  t215 = (v8071 ^ v8065)
  t216 = (v7953 * v8001)
  t217 = (v8105 - v8101)
  t218 = extract<63:56>(v2048)
  t219 = extract<55:48>(v2048)
  t220 = extract<47:40>(v2048)
  t221 = extract<39:32>(v2048)
  t222 = extract<31:24>(v2048)
  t223 = extract<23:16>(v2048)
  t224 = extract<15:8>(v2048)
  t225 = extract<63:56>(v2050)
  t226 = extract<55:48>(v2050)
  t227 = extract<47:40>(v2050)
  t228 = extract<39:32>(v2050)
  t229 = extract<31:24>(v2050)
  t230 = extract<23:16>(v2050)
  t231 = extract<15:8>(v2050)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2058)
  t240 = extract<55:48>(v2058)
  t241 = extract<47:40>(v2058)
  t242 = extract<39:32>(v2058)
  t243 = extract<31:24>(v2058)
  t244 = extract<23:16>(v2058)
  t245 = extract<15:8>(v2058)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2051)
  t254 = extract<55:48>(v2051)
  t255 = extract<47:40>(v2051)
  t256 = extract<39:32>(v2051)
  t257 = extract<31:24>(v2051)
  t258 = extract<23:16>(v2051)
  t259 = extract<15:8>(v2051)
  t260 = extract<63:56>(v2053)
  t261 = extract<55:48>(v2053)
  t262 = extract<47:40>(v2053)
  t263 = extract<39:32>(v2053)
  t264 = extract<31:24>(v2053)
  t265 = extract<23:16>(v2053)
  t266 = extract<15:8>(v2053)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2057)
  t275 = extract<55:48>(v2057)
  t276 = extract<47:40>(v2057)
  t277 = extract<39:32>(v2057)
  t278 = extract<31:24>(v2057)
  t279 = extract<23:16>(v2057)
  t280 = extract<15:8>(v2057)
  t281 = extract<63:56>(v2403)
  t282 = extract<55:48>(v2403)
  t283 = extract<47:40>(v2403)
  t284 = extract<39:32>(v2403)
  t285 = extract<31:24>(v2403)
  t286 = extract<23:16>(v2403)
  t287 = extract<15:8>(v2403)
  t288 = extract<63:56>(v2059)
  t289 = extract<55:48>(v2059)
  t290 = extract<47:40>(v2059)
  t291 = extract<39:32>(v2059)
  t292 = extract<31:24>(v2059)
  t293 = extract<23:16>(v2059)
  t294 = extract<15:8>(v2059)
  t295 = extract<63:56>(v2049)
  t296 = extract<55:48>(v2049)
  t297 = extract<47:40>(v2049)
  t298 = extract<39:32>(v2049)
  t299 = extract<31:24>(v2049)
  t300 = extract<23:16>(v2049)
  t301 = extract<15:8>(v2049)
  t302 = extract<63:56>(v4267)
  t303 = extract<55:48>(v4267)
  t304 = extract<47:40>(v4267)
  t305 = extract<39:32>(v4267)
  t306 = extract<31:24>(v4267)
  t307 = extract<23:16>(v4267)
  t308 = extract<15:8>(v4267)
  t309 = extract<63:56>(v4280)
  t310 = extract<55:48>(v4280)
  t311 = extract<47:40>(v4280)
  t312 = extract<39:32>(v4280)
  t313 = extract<31:24>(v4280)
  t314 = extract<23:16>(v4280)
  t315 = extract<15:8>(v4280)
  t316 = extract<63:56>(v4295)
  t317 = extract<55:48>(v4295)
  t318 = extract<47:40>(v4295)
  t319 = extract<39:32>(v4295)
  t320 = extract<31:24>(v4295)
  t321 = extract<23:16>(v4295)
  t322 = extract<15:8>(v4295)
  t323 = extract<63:56>(v4308)
  t324 = extract<55:48>(v4308)
  t325 = extract<47:40>(v4308)
  t326 = extract<39:32>(v4308)
  t327 = extract<31:24>(v4308)
  t328 = extract<23:16>(v4308)
  t329 = extract<15:8>(v4308)
  t330 = extract<63:56>(v4321)
  t331 = extract<55:48>(v4321)
  t332 = extract<47:40>(v4321)
  t333 = extract<39:32>(v4321)
  t334 = extract<31:24>(v4321)
  t335 = extract<23:16>(v4321)
  t336 = extract<15:8>(v4321)
  t337 = extract<63:56>(v4334)
  t338 = extract<55:48>(v4334)
  t339 = extract<47:40>(v4334)
  t340 = extract<39:32>(v4334)
  t341 = extract<31:24>(v4334)
  t342 = extract<23:16>(v4334)
  t343 = extract<15:8>(v4334)
  t344 = (extract<31:0>(v5406) & 0x1)
  t345 = extract<63:56>(v5466)
  t346 = extract<55:48>(v5466)
  t347 = extract<47:40>(v5466)
  t348 = extract<39:32>(v5466)
  t349 = extract<31:24>(v5465)
  t350 = extract<23:16>(v5465)
  t351 = extract<15:8>(v5465)
  t352 = (extract<31:0>(v5861) & 0x1)
  t353 = extract<63:56>(v5915)
  t354 = extract<55:48>(v5915)
  t355 = extract<47:40>(v5915)
  t356 = extract<39:32>(v5915)
  t357 = extract<31:24>(v5914)
  t358 = extract<23:16>(v5914)
  t359 = extract<15:8>(v5914)
  t360 = extract<63:56>(v6504)
  t361 = extract<55:48>(v6504)
  t362 = extract<47:40>(v6504)
  t363 = extract<39:32>(v6504)
  t364 = extract<31:24>(v6504)
  t365 = extract<23:16>(v6504)
  t366 = extract<15:8>(v6504)
  t367 = (0x1e & extract<31:0>(v6532))
  t368 = (v6605 & 0x1)
  t369 = (v6613 | v5914)
  t370 = (extract<31:0>(v6662) & 0x7b2d183)
  t371 = (v6646 - v6639)
  t372 = (extract<31:0>(v6655) + zext<?>(v6679))
  t373 = (v6646 - v6694)
  t374 = (v6685 - (v6669 + zext<?>(v6703)))
  t375 = (v6709 + 0x3d968c1)
  t376 = extract<63:56>(v6804)
  t377 = extract<55:48>(v6804)
  t378 = extract<47:40>(v6804)
  t379 = extract<39:32>(v6804)
  t380 = extract<31:24>(v6804)
  t381 = extract<23:16>(v6804)
  t382 = extract<15:8>(v6804)
  t383 = extract<63:56>(v6794)
  t384 = extract<55:48>(v6794)
  t385 = extract<47:40>(v6794)
  t386 = extract<39:32>(v6794)
  t387 = extract<31:24>(v6794)
  t388 = extract<23:16>(v6794)
  t389 = extract<15:8>(v6794)
  t390 = extract<63:56>(v7023)
  t391 = extract<55:48>(v7023)
  t392 = extract<47:40>(v7023)
  t393 = extract<39:32>(v7023)
  t394 = extract<31:24>(v7023)
  t395 = extract<23:16>(v7023)
  t396 = extract<15:8>(v7023)
  t397 = extract<63:56>(v7175)
  t398 = extract<55:48>(v7175)
  t399 = extract<47:40>(v7175)
  t400 = extract<39:32>(v7175)
  t401 = extract<31:24>(v7175)
  t402 = extract<23:16>(v7175)
  t403 = extract<15:8>(v7175)
  t404 = extract<63:56>(v7256)
  t405 = extract<55:48>(v7256)
  t406 = extract<47:40>(v7256)
  t407 = extract<39:32>(v7256)
  t408 = extract<31:24>(v7256)
  t409 = extract<23:16>(v7256)
  t410 = extract<15:8>(v7256)
  t411 = extract<63:56>(v7360)
  t412 = extract<55:48>(v7360)
  t413 = extract<47:40>(v7360)
  t414 = extract<39:32>(v7360)
  t415 = extract<31:24>(v7360)
  t416 = extract<23:16>(v7360)
  t417 = extract<15:8>(v7360)
  t418 = extract<63:56>(v7395)
  t419 = extract<55:48>(v7395)
  t420 = extract<47:40>(v7395)
  t421 = extract<39:32>(v7395)
  t422 = extract<31:24>(v7395)
  t423 = extract<23:16>(v7395)
  t424 = extract<15:8>(v7395)
  t425 = extract<63:56>(v7488)
  t426 = extract<55:48>(v7488)
  t427 = extract<47:40>(v7488)
  t428 = extract<39:32>(v7488)
  t429 = extract<31:24>(v7488)
  t430 = extract<23:16>(v7488)
  t431 = extract<15:8>(v7488)
  t432 = extract<63:56>(v7786)
  t433 = extract<55:48>(v7786)
  t434 = extract<47:40>(v7786)
  t435 = extract<39:32>(v7786)
  t436 = extract<31:24>(v7786)
  t437 = extract<23:16>(v7786)
  t438 = extract<15:8>(v7786)
  t439 = extract<63:56>(v7762)
  t440 = extract<55:48>(v7762)
  t441 = extract<47:40>(v7762)
  t442 = extract<39:32>(v7762)
  t443 = extract<31:24>(v7762)
  t444 = extract<23:16>(v7762)
  t445 = extract<15:8>(v7762)
  t446 = extract<63:56>(v7784)
  t447 = extract<55:48>(v7784)
  t448 = extract<47:40>(v7784)
  t449 = extract<39:32>(v7784)
  t450 = extract<31:24>(v7784)
  t451 = extract<23:16>(v7784)
  t452 = extract<15:8>(v7784)
  t453 = extract<63:56>(v7770)
  t454 = extract<55:48>(v7770)
  t455 = extract<47:40>(v7770)
  t456 = extract<39:32>(v7770)
  t457 = extract<31:24>(v7770)
  t458 = extract<23:16>(v7770)
  t459 = extract<15:8>(v7770)
  t460 = extract<63:56>(v7802)
  t461 = extract<55:48>(v7802)
  t462 = extract<47:40>(v7802)
  t463 = extract<39:32>(v7802)
  t464 = extract<31:24>(v7802)
  t465 = extract<23:16>(v7802)
  t466 = extract<15:8>(v7802)
  t467 = extract<63:56>(v7792)
  t468 = extract<55:48>(v7792)
  t469 = extract<47:40>(v7792)
  t470 = extract<39:32>(v7792)
  t471 = extract<31:24>(v7792)
  t472 = extract<23:16>(v7792)
  t473 = extract<15:8>(v7792)
  t474 = extract<63:56>(v7800)
  t475 = extract<55:48>(v7800)
  t476 = extract<47:40>(v7800)
  t477 = extract<39:32>(v7800)
  t478 = extract<31:24>(v7800)
  t479 = extract<23:16>(v7800)
  t480 = extract<15:8>(v7800)
  t481 = extract<63:56>(v7806)
  t482 = extract<55:48>(v7806)
  t483 = extract<47:40>(v7806)
  t484 = extract<39:32>(v7806)
  t485 = extract<31:24>(v7806)
  t486 = extract<23:16>(v7806)
  t487 = extract<15:8>(v7806)
  t488 = extract<7:0>(v8107)
  t489 = (0x2 * extract<7:0>(v8107))
  t490 = (0x3 * extract<7:0>(v8107))
  t491 = (0x4 * extract<7:0>(v8107))
  t492 = (0x5 * extract<7:0>(v8107))
  t493 = (0x6 * extract<7:0>(v8107))
  t494 = (0x7 * extract<7:0>(v8107))
  t495 = (0x8 * extract<7:0>(v8107))
  t496 = (0x9 * extract<7:0>(v8107))
  t497 = (0xa * extract<7:0>(v8107))
  t498 = (0xb * extract<7:0>(v8107))
  t499 = (0xc * extract<7:0>(v8107))
  t500 = (0xd * extract<7:0>(v8107))
  t501 = (0xe * extract<7:0>(v8107))
  t502 = (0xf * extract<7:0>(v8107))
  t503 = (0x10 * extract<7:0>(v8107))
  t504 = (0x11 * extract<7:0>(v8107))
  t505 = (0x12 * extract<7:0>(v8107))
  t506 = (0x13 * extract<7:0>(v8107))
  t507 = (0x14 * extract<7:0>(v8107))
  t508 = (0x15 * extract<7:0>(v8107))
  t509 = (0x16 * extract<7:0>(v8107))
  t510 = (0x17 * extract<7:0>(v8107))
  t511 = (0x18 * extract<7:0>(v8107))
  t512 = (0x19 * extract<7:0>(v8107))
  t513 = (0x1a * extract<7:0>(v8107))
  t514 = (0x1b * extract<7:0>(v8107))
  t515 = (0x1c * extract<7:0>(v8107))
  t516 = (0x1d * extract<7:0>(v8107))
  t517 = (0x1e * extract<7:0>(v8107))
  t518 = (0x1f * extract<7:0>(v8107))
  t519 = (0x20 * extract<7:0>(v8107))
  t520 = (0x21 * extract<7:0>(v8107))
  t521 = (0x22 * extract<7:0>(v8107))
  t522 = (0x23 * extract<7:0>(v8107))
  t523 = (0x24 * extract<7:0>(v8107))
  t524 = (0x25 * extract<7:0>(v8107))
  t525 = (0x26 * extract<7:0>(v8107))
  t526 = (0x27 * extract<7:0>(v8107))
  t527 = (0x28 * extract<7:0>(v8107))
  t528 = (0x29 * extract<7:0>(v8107))
  t529 = (0x2a * extract<7:0>(v8107))
  t530 = (0x2b * extract<7:0>(v8107))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422798fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425d8a2e: mov rbp, rsp
    rbp = v2770;

    // 0x1425d8a38: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1425d8a40: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1425d8a67: mov rdi, rcx
    rdi = v2822;

    // 0x1425d8a71: mov rdx, rcx
    rdx = v2826;

    // 0x1425d8a87: mov rdx, rax
    rdx = v2848;

    // 0x1425d8a8a: imul rdx, rdi
    rdx = v2856;

    // 0x1425d8a8e: mov r10, rdi
    r10 = v2824;

    // 0x1425d8ad6: imul rsi, r14
    rsi = v2924;

    // 0x1425d8b16: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1425d8b25: mov r13, r9
    r13 = v2983;

    // 0x1425d8b2b: add r15, rax
    r15 = v3036;

    // 0x1425d8b3e: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8b51: mov rdx, rax
    rdx = v3081;

    // 0x1425d8b54: imul rdx, r10
    rdx = v3089;

    // 0x1425d8b81: imul rdi, r14
    rdi = v3122;

    // 0x1425d8b8f: add r9, rax
    r9 = v3166;

    // 0x1425d8ba3: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8bb6: mov rdx, rax
    rdx = v3218;

    // 0x1425d8bb9: imul rdx, r10
    rdx = v3226;

    // 0x1425d8be6: imul rdi, r14
    rdi = v3259;

    // 0x1425d8bf4: add r9, rax
    r9 = v3303;

    // 0x1425d8c40: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8c53: imul rsi, r10
    rsi = v3413;

    // 0x1425d8c6a: mov rdi, rsi
    rdi = v3425;

    // 0x1425d8c87: mov rsi, r8
    rsi = v2792;

    // 0x1425d8c93: imul rdx, r14
    rdx = v3454;

    // 0x1425d8cb5: add rdi, rax
    rdi = v3527;

    // 0x1425d8cc9: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8cdc: mov rdx, rax
    rdx = v3590;

    // 0x1425d8cdf: imul rdx, r10
    rdx = v3598;

    // 0x1425d8d0a: mov rsi, r11
    rsi = v3020;

    // 0x1425d8d17: imul rdi, r14
    rdi = v3642;

    // 0x1425d8d25: add r8, rax
    r8 = v3699;

    // 0x1425d8d49: imul rdx, r10
    rdx = v3749;

    // 0x1425d8d8b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1425d8d9d: mov r9, rdi
    r9 = v3834;

    // 0x1425d8da0: xor r9, r13
    r9 = v3836;

    // 0x1425d8da7: mov rcx, r9
    rcx = v3847;

    // 0x1425d8dae: mov rax, r9
    rax = v3847;

    // 0x1425d8dd6: mov r9, rdi
    r9 = v3834;

    // 0x1425d8dd9: xor r9, rdx
    r9 = v3897;

    // 0x1425d8de0: mov rcx, r9
    rcx = v3908;

    // 0x1425d8de7: mov rsi, r9
    rsi = v3908;

    // 0x1425d8e09: mov r9, rdi
    r9 = v3834;

    // 0x1425d8e0c: xor r9, rdx
    r9 = v3966;

    // 0x1425d8e13: mov rcx, r9
    rcx = v3977;

    // 0x1425d8e1a: mov r13, r9
    r13 = v3977;

    // 0x1425d8e48: mov rax, qword ptr [rbp - 0x98]
    rax = v3373;

    // 0x1425d8e4f: imul rax, r14
    rax = v4042;

    // 0x1425d8e5d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3336;

    // 0x1425d8e6e: mov r9, rdi
    r9 = v3834;

    // 0x1425d8e99: mov r13, qword ptr [rbp - 0x68]
    r13 = v3034;

    // 0x1425d8ea1: add r9, rax
    r9 = v4121;

    // 0x1425d8ece: imul r11, r14
    r11 = v3799;

    // 0x1425d8edb: or rdx, rcx
    rdx = v4008;

    // 0x1425d8ede: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1425d8ee9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425d8ef5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1425d8f01: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1425d8f09: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1425d8f18: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1425d8f27: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1425d8f36: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1425d8f68: mov r12, rdi
    r12 = v3834;

    // 0x1425d8f6b: xor r12, rdx
    r12 = v4364;

    // 0x1425d8f72: mov rcx, r12
    rcx = v4386;

    // 0x1425d8f79: mov r15, r12
    r15 = v4386;

    // 0x1425d8f8d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3178;

    // 0x1425d8fbb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3761;

    // 0x1425d8fd2: imul r10, rcx
    r10 = v3878;

    // 0x1425d8fe4: add rdx, rax
    rdx = v4528;

    // 0x1425d9015: imul rdx, r14
    rdx = v4587;

    // 0x1425d9026: mov r11, rbx
    r11 = v2794;

    // 0x1425d9054: add rcx, rsi
    rcx = v4654;

    // 0x1425d9065: mov r10, qword ptr [rbp - 0x70]
    r10 = v4349;

    // 0x1425d9069: mov rsi, r10
    rsi = v4687;

    // 0x1425d906c: xor rsi, rax
    rsi = v4685;

    // 0x1425d9073: mov rcx, rsi
    rcx = v4698;

    // 0x1425d907a: mov rdx, rsi
    rdx = v4698;

    // 0x1425d908e: mov r8, r10
    r8 = v4687;

    // 0x1425d9091: mov rbx, r10
    rbx = v4687;

    // 0x1425d9094: xor r8, rdi
    r8 = v4727;

    // 0x1425d909b: mov rcx, r8
    rcx = v4740;

    // 0x1425d90a2: mov r10, r8
    r10 = v4740;

    // 0x1425d90d4: mov rdi, rbx
    rdi = v4731;

    // 0x1425d90d7: xor rdi, rsi
    rdi = v4808;

    // 0x1425d90de: mov rcx, rdi
    rcx = v4819;

    // 0x1425d90e5: mov r8, rdi
    r8 = v4819;

    // 0x1425d9110: mov r8, rbx
    r8 = v4731;

    // 0x1425d9113: xor r8, rdi
    r8 = v4875;

    // 0x1425d911a: mov rcx, r8
    rcx = v4886;

    // 0x1425d9121: mov r10, r8
    r10 = v4886;

    // 0x1425d9155: mov r8, rbx
    r8 = v4731;

    // 0x1425d9158: xor r8, rsi
    r8 = v4958;

    // 0x1425d915f: mov rcx, r8
    rcx = v4969;

    // 0x1425d9166: mov r10, r8
    r10 = v4969;

    // 0x1425d918c: mov rbx, rdx
    rbx = v5033;

    // 0x1425d9199: mov r8, r9
    r8 = v4293;

    // 0x1425d919c: xor r8, rdx
    r8 = t1;

    // 0x1425d919f: imul r8, rdx
    r8 = t2;

    // 0x1425d91a3: mov rcx, r8
    rcx = v5048;

    // 0x1425d91a6: shr rcx, 0x3c
    rcx = t3;

    // 0x1425d91aa: mov rsi, r8
    rsi = v5048;

    // 0x1425d91ad: shr rsi, 0x20
    rsi = t4;

    // 0x1425d91b1: shr rsi, cl
    rsi = t5;

    // 0x1425d91be: mov r10, qword ptr [rbp - 0x38]
    r10 = v3315;

    // 0x1425d91c2: mov r14, qword ptr [rbp - 0x48]
    r14 = v4121;

    // 0x1425d91d0: xor rsi, r8
    rsi = t6;

    // 0x1425d91d3: imul rsi, rdx
    rsi = t7;

    // 0x1425d91e1: mov r8, r9
    r8 = v4293;

    // 0x1425d91e4: xor r8, rdi
    r8 = t8;

    // 0x1425d91e7: imul r8, rdi
    r8 = t9;

    // 0x1425d91eb: mov rcx, r8
    rcx = v5134;

    // 0x1425d91ee: shr rcx, 0x3c
    rcx = t10;

    // 0x1425d91f2: mov rdx, r8
    rdx = v5134;

    // 0x1425d91f5: shr rdx, 0x20
    rdx = t11;

    // 0x1425d91f9: shr rdx, cl
    rdx = t12;

    // 0x1425d91fc: xor rdx, r8
    rdx = t13;

    // 0x1425d91ff: imul rdx, rdi
    rdx = t14;

    // 0x1425d9203: xor rdx, rsi
    rdx = t15;

    // 0x1425d9210: mov r8, r9
    r8 = v4293;

    // 0x1425d9213: xor r8, rdi
    r8 = t16;

    // 0x1425d9216: imul r8, rdi
    r8 = t17;

    // 0x1425d921a: mov rcx, r8
    rcx = v5192;

    // 0x1425d921d: shr rcx, 0x3c
    rcx = t18;

    // 0x1425d9221: mov r10, r8
    r10 = v5192;

    // 0x1425d9224: shr r10, 0x20
    r10 = t19;

    // 0x1425d9228: shr r10, cl
    r10 = t20;

    // 0x1425d9235: xor rcx, rdx
    rcx = t21;

    // 0x1425d9238: xor r10, r8
    r10 = t22;

    // 0x1425d923b: imul r10, rdi
    r10 = t23;

    // 0x1425d923f: xor r10, rsi
    r10 = t24;

    // 0x1425d924c: xor r8, r10
    r8 = t25;

    // 0x1425d924f: or r8, rcx
    r8 = t26;

    // 0x1425d925c: mov rdi, r9
    rdi = v4293;

    // 0x1425d925f: xor rdi, rdx
    rdi = t27;

    // 0x1425d9262: imul rdi, rdx
    rdi = t28;

    // 0x1425d9266: mov rcx, rdi
    rcx = v5275;

    // 0x1425d9269: shr rcx, 0x3c
    rcx = t29;

    // 0x1425d926d: mov r10, rdi
    r10 = v5275;

    // 0x1425d9270: shr r10, 0x20
    r10 = t30;

    // 0x1425d9274: shr r10, cl
    r10 = t31;

    // 0x1425d9277: xor r10, rdi
    r10 = t32;

    // 0x1425d927a: imul r10, rdx
    r10 = t33;

    // 0x1425d927e: xor r10, rsi
    r10 = t34;

    // 0x1425d928b: xor rcx, r10
    rcx = t35;

    // 0x1425d9295: mov rbx, r11
    rbx = v4608;

    // 0x1425d929f: mov r11, qword ptr [rbp - 0x50]
    r11 = v2862;

    // 0x1425d92b4: sub rdi, rax
    rdi = v5370;

    // 0x1425d92be: imul rdi, rdx
    rdi = v5380;

    // 0x1425d92c4: or rcx, r8
    rcx = t36;

    // 0x1425d92c7: sete dl
    rdx = t37;

    // 0x1425d92d4: mov r10, r9
    r10 = v4293;

    // 0x1425d92d7: xor r10, r8
    r10 = t38;

    // 0x1425d92da: imul r10, r8
    r10 = t39;

    // 0x1425d92de: mov rcx, r10
    rcx = v5419;

    // 0x1425d92e1: shr rcx, 0x3c
    rcx = t40;

    // 0x1425d92e5: mov r14, r10
    r14 = v5419;

    // 0x1425d92e8: shr r14, 0x20
    r14 = t41;

    // 0x1425d92ec: shr r14, cl
    r14 = t42;

    // 0x1425d92f9: mov r15, qword ptr [rbp - 0x40]
    r15 = v3550;

    // 0x1425d92fd: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4146;

    // 0x1425d9308: and edx, r11d
    rdx = t43;

    // 0x1425d930f: xor r14, r10
    r14 = t44;

    // 0x1425d9312: imul r14, r8
    r14 = t45;

    // 0x1425d9316: xor r14, rsi
    r14 = t46;

    // 0x1425d9319: add rdi, rax
    rdi = v5388;

    // 0x1425d931c: sub r14, rdi
    r14 = t47;

    // 0x1425d9329: add r13, r14
    r13 = t48;

    // 0x1425d932c: imul r13, rdx
    r13 = t49;

    // 0x1425d9330: add r13, rdi
    r13 = t50;

    // 0x1425d933d: mov r15, r9
    r15 = v4293;

    // 0x1425d9340: mov rax, r9
    rax = v4293;

    // 0x1425d9343: xor rax, rdi
    rax = t51;

    // 0x1425d9346: imul rax, rdi
    rax = t52;

    // 0x1425d934a: mov rcx, rax
    rcx = v5553;

    // 0x1425d934d: shr rcx, 0x3c
    rcx = t53;

    // 0x1425d9351: mov rsi, rax
    rsi = v5553;

    // 0x1425d9354: shr rsi, 0x20
    rsi = t54;

    // 0x1425d9358: shr rsi, cl
    rsi = t55;

    // 0x1425d935b: xor rsi, rax
    rsi = t56;

    // 0x1425d9368: mov r10, r9
    r10 = v4293;

    // 0x1425d936b: xor r10, r8
    r10 = t57;

    // 0x1425d936e: imul r10, r8
    r10 = t58;

    // 0x1425d9372: mov rcx, r10
    rcx = v5600;

    // 0x1425d9375: shr rcx, 0x3c
    rcx = t59;

    // 0x1425d9379: mov rax, r10
    rax = v5600;

    // 0x1425d937c: shr rax, 0x20
    rax = t60;

    // 0x1425d9380: shr rax, cl
    rax = t61;

    // 0x1425d9383: imul rsi, rdi
    rsi = t62;

    // 0x1425d9387: xor rax, r10
    rax = t63;

    // 0x1425d938a: imul rax, r8
    rax = t64;

    // 0x1425d938e: xor rsi, rax
    rsi = t65;

    // 0x1425d939b: mov r8, r9
    r8 = v4293;

    // 0x1425d939e: xor r8, rdi
    r8 = t66;

    // 0x1425d93a1: imul r8, rdi
    r8 = t67;

    // 0x1425d93a5: mov rcx, r8
    rcx = v5662;

    // 0x1425d93a8: shr rcx, 0x3c
    rcx = t68;

    // 0x1425d93ac: mov r10, r8
    r10 = v5662;

    // 0x1425d93af: shr r10, 0x20
    r10 = t69;

    // 0x1425d93b3: shr r10, cl
    r10 = t70;

    // 0x1425d93c0: xor rcx, rsi
    rcx = t71;

    // 0x1425d93c3: xor r10, r8
    r10 = t72;

    // 0x1425d93c6: imul r10, rdi
    r10 = t73;

    // 0x1425d93ca: xor r10, rax
    r10 = t74;

    // 0x1425d93d7: xor rsi, r10
    rsi = t75;

    // 0x1425d93da: or rsi, rcx
    rsi = t76;

    // 0x1425d93e7: mov r8, r9
    r8 = v4293;

    // 0x1425d93ea: xor r8, rdi
    r8 = t77;

    // 0x1425d93ed: imul r8, rdi
    r8 = t78;

    // 0x1425d93f1: mov rcx, r8
    rcx = v5745;

    // 0x1425d93f4: shr rcx, 0x3c
    rcx = t79;

    // 0x1425d93f8: mov r10, r8
    r10 = v5745;

    // 0x1425d93fb: shr r10, 0x20
    r10 = t80;

    // 0x1425d93ff: shr r10, cl
    r10 = t81;

    // 0x1425d9402: xor r10, r8
    r10 = t82;

    // 0x1425d9405: imul r10, rdi
    r10 = t83;

    // 0x1425d9409: xor r10, rax
    r10 = t84;

    // 0x1425d9416: xor rcx, r10
    rcx = t85;

    // 0x1425d9419: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2895;

    // 0x1425d9430: sub r10, r13
    r10 = t86;

    // 0x1425d943b: imul r10, rdx
    r10 = v5814;

    // 0x1425d9441: or rcx, rsi
    rcx = t87;

    // 0x1425d9444: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4167;

    // 0x1425d9448: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4210;

    // 0x1425d9453: sete dl
    rdx = t88;

    // 0x1425d9456: mov r9, rdx
    r9 = v5859;

    // 0x1425d9463: mov r11, r15
    r11 = v5542;

    // 0x1425d9466: xor r11, r8
    r11 = t89;

    // 0x1425d9469: imul r11, r8
    r11 = t90;

    // 0x1425d946d: mov rcx, r11
    rcx = v5874;

    // 0x1425d9470: shr rcx, 0x3c
    rcx = t91;

    // 0x1425d9474: mov rsi, r11
    rsi = v5874;

    // 0x1425d9477: shr rsi, 0x20
    rsi = t92;

    // 0x1425d947b: shr rsi, cl
    rsi = t93;

    // 0x1425d9488: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3711;

    // 0x1425d948f: and r9d, r14d
    r9 = t94;

    // 0x1425d9496: xor rsi, r11
    rsi = t95;

    // 0x1425d9499: imul rsi, r8
    rsi = t96;

    // 0x1425d949d: xor rsi, rax
    rsi = t97;

    // 0x1425d94a0: sub rsi, r13
    rsi = t98;

    // 0x1425d94a3: sub rsi, r10
    rsi = t99;

    // 0x1425d94b0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3834;

    // 0x1425d94b7: mov r11, r14
    r11 = v5969;

    // 0x1425d94ba: xor r11, r8
    r11 = v5967;

    // 0x1425d94c1: mov rcx, r11
    rcx = v5980;

    // 0x1425d94c8: mov rdx, r11
    rdx = v5980;

    // 0x1425d94dc: add rdi, rsi
    rdi = t100;

    // 0x1425d94f0: mov r8, r14
    r8 = v5969;

    // 0x1425d94f3: xor r8, rsi
    r8 = v6030;

    // 0x1425d94fa: mov rcx, r8
    rcx = v6041;

    // 0x1425d9501: mov r11, r8
    r11 = v6041;

    // 0x1425d9512: imul rdi, r9
    rdi = t101;

    // 0x1425d9539: mov r12, r14
    r12 = v5969;

    // 0x1425d953c: xor r12, r11
    r12 = v6121;

    // 0x1425d9543: mov rcx, r12
    rcx = v6132;

    // 0x1425d954a: mov rsi, r12
    rsi = v6132;

    // 0x1425d955e: mov rax, qword ptr [rbp - 0x10]
    rax = v4540;

    // 0x1425d9562: mov r9, qword ptr [rbp - 0x20]
    r9 = v4666;

    // 0x1425d957e: mov rax, r14
    rax = v5969;

    // 0x1425d9581: xor rax, r11
    rax = v6196;

    // 0x1425d9588: mov rcx, rax
    rcx = v6207;

    // 0x1425d958f: mov r12, rax
    r12 = v6207;

    // 0x1425d95cc: mov rax, qword ptr [rbp - 0x68]
    rax = v3034;

    // 0x1425d95d2: mov r8, rcx
    r8 = v6308;

    // 0x1425d95d9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4462;

    // 0x1425d95ed: mov rax, r14
    rax = v5969;

    // 0x1425d95f0: xor rax, rdx
    rax = v6348;

    // 0x1425d95f7: mov rcx, rax
    rcx = v6359;

    // 0x1425d95fe: mov rbx, rax
    rbx = v6359;

    // 0x1425d9613: lea rdx, [r10 + rdi]
    rdx = t102;

    // 0x1425d9617: add rdx, r13
    rdx = t103;

    // 0x1425d961a: mov rcx, rbx
    rcx = v6399;

    // 0x1425d961d: sub rcx, r13
    rcx = t104;

    // 0x1425d9620: sub rcx, r10
    rcx = t105;

    // 0x1425d9623: sub rcx, rdi
    rcx = t106;

    // 0x1425d9630: sub rdi, rdx
    rdi = t107;

    // 0x1425d9637: sub rcx, rdi
    rcx = v6434;

    // 0x1425d9644: add r8, rcx
    r8 = t108;

    // 0x1425d9647: add rdx, qword ptr [rbp - 0x90]
    rdx = t109;

    // 0x1425d964e: add rdx, rdi
    rdx = v6474;

    // 0x1425d965b: add rax, rdx
    rax = t110;

    // 0x1425d9662: add rax, r8
    rax = v6492;

    // 0x1425d9669: mov r8, qword ptr [rbp - 0x40]
    r8 = v5466;

    // 0x1425d966d: or r8, qword ptr [rbp - 0x38]
    r8 = t111;

    // 0x1425d9671: or r8, qword ptr [rbp - 0x48]
    r8 = v6525;

    // 0x1425d967f: mov rcx, r15
    rcx = v5542;

    // 0x1425d9682: and rdx, r15
    rdx = t112;

    // 0x1425d9685: add rdx, rdx
    rdx = t113;

    // 0x1425d9692: add rdi, r15
    rdi = t114;

    // 0x1425d9695: mov r12, rdi
    r12 = v6560;

    // 0x1425d9698: sub rdi, rdx
    rdi = t115;

    // 0x1425d969b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4608;

    // 0x1425d96aa: mov rax, qword ptr [rbp - 0xc0]
    rax = v4267;

    // 0x1425d96b1: mov r11, qword ptr [rbp - 0x70]
    r11 = v4349;

    // 0x1425d96b5: sub rax, r11
    rax = v6591;

    // 0x1425d96bc: and r10d, r8d
    r10 = t116;

    // 0x1425d96bf: and r10d, 1
    r10 = t117;

    // 0x1425d96c3: mov r15, qword ptr [rbp - 0x28]
    r15 = v5915;

    // 0x1425d96c7: or r10d, r15d
    r10 = t118;

    // 0x1425d96ca: imul r10, rax
    r10 = t119;

    // 0x1425d96d8: mov r13, rcx
    r13 = v6541;

    // 0x1425d96db: and r13, rdx
    r13 = t120;

    // 0x1425d96de: and r12, rdx
    r12 = t121;

    // 0x1425d96e1: mov r9, rcx
    r9 = v6541;

    // 0x1425d96e4: shr r9, 0x24
    r9 = t122;

    // 0x1425d96e8: shr rcx, 0x23
    rcx = t123;

    // 0x1425d96ec: and ecx, 0x7b2d183
    rcx = t124;

    // 0x1425d96f5: adc r9d, 0
    r9 = t125;

    // 0x1425d96f9: and rdi, rdx
    rdi = t126;

    // 0x1425d96ff: sbb r9d, ecx
    r9 = t127;

    // 0x1425d9702: add r9d, 0x3d968c1
    r9 = t128;

    // 0x1425d9709: shl r9, 0x24
    r9 = t129;

    // 0x1425d970d: sub rdi, r11
    rdi = v6694;

    // 0x1425d9710: add rdi, r9
    rdi = t130;

    // 0x1425d9713: lea rdx, [r10 + r11]
    rdx = v6631;

    // 0x1425d9717: sub rdi, r10
    rdi = t131;

    // 0x1425d971a: sub rax, r10
    rax = t132;

    // 0x1425d971d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6308;

    // 0x1425d9725: add rdx, rdi
    rdx = v6750;

    // 0x1425d9728: sub rax, rdi
    rax = v6760;

    // 0x1425d9730: add rax, rdx
    rax = v6774;

    // 0x1425d9733: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x1425d9737: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6504;

    // 0x1425d9759: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4280;

    // 0x1425d9760: imul r9, r10
    r9 = t133;

    // 0x1425d9764: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x1425d976c: sub r10, r13
    r10 = t134;

    // 0x1425d9779: add r10, rdx
    r10 = t135;

    // 0x1425d977c: mov r12, r8
    r12 = v6532;

    // 0x1425d977f: imul r12, r10
    r12 = t136;

    // 0x1425d9790: add rdi, r12
    rdi = t137;

    // 0x1425d9793: sub rax, rdi
    rax = t138;

    // 0x1425d97a0: add rcx, rax
    rcx = t139;

    // 0x1425d97a3: mov r11, qword ptr [rbp - 0x50]
    r11 = v5822;

    // 0x1425d97a7: imul rcx, r11
    rcx = v6900;

    // 0x1425d97ab: mov rdi, rsi
    rdi = v6768;

    // 0x1425d97ae: or rdi, r15
    rdi = v6621;

    // 0x1425d97b1: sub r10, rcx
    r10 = t140;

    // 0x1425d97b4: sub r10, r12
    r10 = t141;

    // 0x1425d97b7: imul r10, rdi
    r10 = t142;

    // 0x1425d97bb: sub r9, r13
    r9 = t143;

    // 0x1425d97be: sub r9, rcx
    r9 = t144;

    // 0x1425d97c1: sub r9, r12
    r9 = t145;

    // 0x1425d97c4: sub r9, r10
    r9 = t146;

    // 0x1425d97c7: add r9, rdx
    r9 = t147;

    // 0x1425d97ca: add r12, r13
    r12 = t148;

    // 0x1425d97cd: add r12, rcx
    r12 = t149;

    // 0x1425d97d0: add r12, r10
    r12 = t150;

    // 0x1425d97dd: add rax, r12
    rax = t151;

    // 0x1425d97e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6330;

    // 0x1425d97e8: add rax, r9
    rax = v7009;

    // 0x1425d97eb: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1425d9800: mov rax, qword ptr [rbp - 0xd0]
    rax = v4295;

    // 0x1425d9807: sub rax, r10
    rax = t152;

    // 0x1425d9814: add r9, rax
    r9 = t153;

    // 0x1425d9817: mov r12, r8
    r12 = v6532;

    // 0x1425d981a: imul r12, r9
    r12 = t154;

    // 0x1425d982e: sub rax, r12
    rax = t155;

    // 0x1425d983b: add rcx, rax
    rcx = t156;

    // 0x1425d983e: sub r9, r12
    r9 = t157;

    // 0x1425d9841: add r12, r10
    r12 = t158;

    // 0x1425d9844: mov r15, r11
    r15 = v6908;

    // 0x1425d9847: imul rcx, r11
    rcx = v7106;

    // 0x1425d984b: sub r9, rcx
    r9 = t159;

    // 0x1425d984e: add r12, rcx
    r12 = t160;

    // 0x1425d985b: add rax, r12
    rax = t161;

    // 0x1425d985e: or rdi, rdx
    rdi = v6916;

    // 0x1425d9861: mov r12, rdx
    r12 = v7017;

    // 0x1425d9864: imul r9, rdi
    r9 = t162;

    // 0x1425d9868: add rax, r9
    rax = t163;

    // 0x1425d9872: mov rax, r8
    rax = v6532;

    // 0x1425d9875: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4094;

    // 0x1425d987c: imul rax, r9
    rax = t164;

    // 0x1425d9880: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3373;

    // 0x1425d9887: mov rcx, rdx
    rcx = v7202;

    // 0x1425d988a: sub rcx, rax
    rcx = t165;

    // 0x1425d988d: imul rcx, r11
    rcx = v7206;

    // 0x1425d9891: sub r9, rax
    r9 = t166;

    // 0x1425d9894: sub r9, rcx
    r9 = t167;

    // 0x1425d9897: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4052;

    // 0x1425d989e: add rax, r10
    rax = t168;

    // 0x1425d98a1: add rax, rcx
    rax = t169;

    // 0x1425d98a4: imul r9, rdi
    r9 = t170;

    // 0x1425d98a8: add rax, r9
    rax = t171;

    // 0x1425d98bf: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4308;

    // 0x1425d98c6: sub rcx, r9
    rcx = t172;

    // 0x1425d98d3: add rax, rcx
    rax = t173;

    // 0x1425d98e0: mov r11, qword ptr [rbp - 0x58]
    r11 = v6108;

    // 0x1425d98e7: or r11, qword ptr [rbp - 0x100]
    r11 = v2953;

    // 0x1425d98ee: mov rcx, r12
    rcx = v7169;

    // 0x1425d98f1: or r11, r12
    r11 = v7330;

    // 0x1425d98f4: imul r11, rax
    r11 = v7296;

    // 0x1425d9905: add rax, r11
    rax = t174;

    // 0x1425d9908: mov r12, rsi
    r12 = v7031;

    // 0x1425d991c: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4321;

    // 0x1425d9923: imul rax, r14
    rax = t175;

    // 0x1425d992b: mov r9, rcx
    r9 = v7337;

    // 0x1425d992e: add rax, r14
    rax = v7383;

    // 0x1425d9938: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4334;

    // 0x1425d993f: sub rcx, qword ptr [rbp - 0x88]
    rcx = t176;

    // 0x1425d9950: add rcx, rax
    rcx = t177;

    // 0x1425d9953: imul r8, rcx
    r8 = t178;

    // 0x1425d9957: mov rax, rdx
    rax = v7202;

    // 0x1425d995a: sub rax, r8
    rax = t179;

    // 0x1425d995d: imul rax, r15
    rax = v7440;

    // 0x1425d9961: sub rcx, r8
    rcx = t180;

    // 0x1425d9964: sub rcx, rax
    rcx = t181;

    // 0x1425d9967: imul rcx, rdi
    rcx = t182;

    // 0x1425d996b: add r8, r10
    r8 = t183;

    // 0x1425d996e: add r8, rax
    r8 = t184;

    // 0x1425d9971: add r8, rcx
    r8 = t185;

    // 0x1425d999d: add rcx, rax
    rcx = v7519;

    // 0x1425d99a7: mov r10, qword ptr [rbp - 0x38]
    r10 = v5352;

    // 0x1425d99ab: mov rax, r10
    rax = v7550;

    // 0x1425d99b8: imul r10, rcx
    r10 = v7554;

    // 0x1425d99c9: imul rsi, qword ptr [rbp - 0x40]
    rsi = t186;

    // 0x1425d99ce: sub r10, rsi
    r10 = t187;

    // 0x1425d99db: add rdi, r10
    rdi = t188;

    // 0x1425d99de: imul rdi, r15
    rdi = v7584;

    // 0x1425d99e2: sub r10, rdi
    r10 = t189;

    // 0x1425d99e5: mov rcx, r10
    rcx = v7596;

    // 0x1425d99e8: imul rcx, qword ptr [rbp - 0x28]
    rcx = t190;

    // 0x1425d99ed: sub r10, rcx
    r10 = t191;

    // 0x1425d99fa: add rdx, r10
    rdx = t192;

    // 0x1425d9a0c: imul rax, r8
    rax = v7632;

    // 0x1425d9a10: sub r10, rdx
    r10 = v7610;

    // 0x1425d9a13: add r10, r8
    r10 = t193;

    // 0x1425d9a1e: add rax, rsi
    rax = t194;

    // 0x1425d9a21: add rax, rdi
    rax = t195;

    // 0x1425d9a24: add rax, rcx
    rax = t196;

    // 0x1425d9a27: add rax, rdx
    rax = v7682;

    // 0x1425d9a2a: add rax, r10
    rax = v7690;

    // 0x1425d9a37: add rcx, rax
    rcx = t197;

    // 0x1425d9a3a: add rcx, qword ptr [rbp - 0x10]
    rcx = t198;

    // 0x1425d9a45: pop rbp
    rbp = v2057;

    // 0x14039ea96: mov rsp, r12
    rsp = v7368;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6794;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7023;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7175;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7256;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7360;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7395;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7488;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v7780;

    // 0x1401c07ec: mov rsi, r8
    rsi = v7756;

    // 0x1401c07f4: mov r15, rcx
    r15 = v7750;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v4308;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v7951;

    // 0x1401c0827: imul r8, rdx
    r8 = t199;

    // 0x1401c082b: mov r13, r8
    r13 = v7961;

    // 0x1401c082e: shr r13, 0x20
    r13 = t200;

    // 0x1401c0832: mov rcx, r8
    rcx = v7961;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t201;

    // 0x1401c0839: shr r13, cl
    r13 = t202;

    // 0x1401c083c: xor r13, r8
    r13 = t203;

    // 0x1401c083f: imul r13, rdx
    r13 = t204;

    // 0x1401c0843: xor r13, rbx
    r13 = t205;

    // 0x1401c0850: imul rcx, r13
    rcx = t206;

    // 0x1401c085e: xor r14, rcx
    r14 = t207;

    // 0x1401c0861: imul r14, rax
    r14 = t208;

    // 0x1401c086f: imul rax, r13
    rax = t209;

    // 0x1401c087a: neg rax
    rax = t210;

    // 0x1401c088b: imul rax, r13
    rax = t211;

    // 0x1401c0896: neg rax
    rax = t212;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t213;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t214;

    // 0x1401c08b8: xor rbp, rax
    rbp = t215;

    // 0x1401c08bb: mov r9, rcx
    r9 = v8043;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t216;

    // 0x1401c08d0: sub rax, r12
    rax = t217;

    // 0x1401c08d3: mov r8, rbp
    r8 = v8078;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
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
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feecf = t239;
    *(uint8_t*)0x7fff001feece = t240;
    *(uint8_t*)0x7fff001feecd = t241;
    *(uint8_t*)0x7fff001feecc = t242;
    *(uint8_t*)0x7fff001feecb = t243;
    *(uint8_t*)0x7fff001feeca = t244;
    *(uint8_t*)0x7fff001feec9 = t245;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001fef2f = t253;
    *(uint8_t*)0x7fff001fef2e = t254;
    *(uint8_t*)0x7fff001fef2d = t255;
    *(uint8_t*)0x7fff001fef2c = t256;
    *(uint8_t*)0x7fff001fef2b = t257;
    *(uint8_t*)0x7fff001fef2a = t258;
    *(uint8_t*)0x7fff001fef29 = t259;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t260;
    *(uint8_t*)0x7fff001fef3e = t261;
    *(uint8_t*)0x7fff001fef3d = t262;
    *(uint8_t*)0x7fff001fef3c = t263;
    *(uint8_t*)0x7fff001fef3b = t264;
    *(uint8_t*)0x7fff001fef3a = t265;
    *(uint8_t*)0x7fff001fef39 = t266;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t267;
    *(uint8_t*)0x7fff001fef46 = t268;
    *(uint8_t*)0x7fff001fef45 = t269;
    *(uint8_t*)0x7fff001fef44 = t270;
    *(uint8_t*)0x7fff001fef43 = t271;
    *(uint8_t*)0x7fff001fef42 = t272;
    *(uint8_t*)0x7fff001fef41 = t273;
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
    *(uint8_t*)0x7fff001fef67 = t274;
    *(uint8_t*)0x7fff001fef66 = t275;
    *(uint8_t*)0x7fff001fef65 = t276;
    *(uint8_t*)0x7fff001fef64 = t277;
    *(uint8_t*)0x7fff001fef63 = t278;
    *(uint8_t*)0x7fff001fef62 = t279;
    *(uint8_t*)0x7fff001fef61 = t280;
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
    *(uint8_t*)0x7fff001fef97 = t281;
    *(uint8_t*)0x7fff001fef96 = t282;
    *(uint8_t*)0x7fff001fef95 = t283;
    *(uint8_t*)0x7fff001fef94 = t284;
    *(uint8_t*)0x7fff001fef93 = t285;
    *(uint8_t*)0x7fff001fef92 = t286;
    *(uint8_t*)0x7fff001fef91 = t287;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t288;
    *(uint8_t*)0x7fff001fef9e = t289;
    *(uint8_t*)0x7fff001fef9d = t290;
    *(uint8_t*)0x7fff001fef9c = t291;
    *(uint8_t*)0x7fff001fef9b = t292;
    *(uint8_t*)0x7fff001fef9a = t293;
    *(uint8_t*)0x7fff001fef99 = t294;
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
    *(uint8_t*)0x7fff001fefb7 = t295;
    *(uint8_t*)0x7fff001fefb6 = t296;
    *(uint8_t*)0x7fff001fefb5 = t297;
    *(uint8_t*)0x7fff001fefb4 = t298;
    *(uint8_t*)0x7fff001fefb3 = t299;
    *(uint8_t*)0x7fff001fefb2 = t300;
    *(uint8_t*)0x7fff001fefb1 = t301;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140423641: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14227990d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14227991e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425d8a2d: push rbp
    *(uint8_t*)0x7fff001fee37 = t274;
    *(uint8_t*)0x7fff001fee36 = t275;
    *(uint8_t*)0x7fff001fee35 = t276;
    *(uint8_t*)0x7fff001fee34 = t277;
    *(uint8_t*)0x7fff001fee33 = t278;
    *(uint8_t*)0x7fff001fee32 = t279;
    *(uint8_t*)0x7fff001fee31 = t280;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425d8a61: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4b39c0f977450964;

    // 0x1425d8a9b: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x36626aad5c3e607f;

    // 0x1425d8a9e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1425d8aaf: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x36626aad5c3e6080;

    // 0x1425d8ae7: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf10a2af50f809765;

    // 0x1425d8aee: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v2953;

    // 0x1425d8b02: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xf10a2af50f809766;

    // 0x1425d8b0f: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1425d8b92: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3178;

    // 0x1425d8bf7: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3315;

    // 0x1425d8c08: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0xf3;
    *(uint8_t*)0x7fff001fedae = 0x85;
    *(uint8_t*)0x7fff001fedad = 0x60;
    *(uint8_t*)0x7fff001fedac = 0x6f;
    *(uint8_t*)0x7fff001fedab = 0x26;
    *(uint8_t*)0x7fff001fedaa = 0x93;
    *(uint8_t*)0x7fff001feda9 = 0xf5;
    *(uint64_t*)0x7fff001feda8 = v3336;

    // 0x1425d8c2c: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x51;
    *(uint8_t*)0x7fff001fed9e = 0xd6;
    *(uint8_t*)0x7fff001fed9d = 0x96;
    *(uint8_t*)0x7fff001fed9c = 0x1e;
    *(uint8_t*)0x7fff001fed9b = 0xb9;
    *(uint8_t*)0x7fff001fed9a = 0xd7;
    *(uint8_t*)0x7fff001fed99 = 0xd;
    *(uint64_t*)0x7fff001fed98 = v3373;

    // 0x1425d8cad: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3034;

    // 0x1425d8cb8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3550;

    // 0x1425d8ce3: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2862;

    // 0x1425d8d0d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x1425d8d28: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3711;

    // 0x1425d8d50: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3761;

    // 0x1425d8dfb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x2b;
    *(uint8_t*)0x7fff001fedbe = 0x53;
    *(uint8_t*)0x7fff001fedbd = 0x37;
    *(uint8_t*)0x7fff001fedbc = 0xa3;
    *(uint8_t*)0x7fff001fedbb = 0x55;
    *(uint8_t*)0x7fff001fedba = 0x33;
    *(uint8_t*)0x7fff001fedb9 = 0xeb;
    *(uint64_t*)0x7fff001fedb8 = v3944;

    // 0x1425d8e67: mov qword ptr [rbp - 0xe8], r13
    *(uint8_t*)0x7fff001fed4f = 0xae;
    *(uint8_t*)0x7fff001fed4e = 0x29;
    *(uint8_t*)0x7fff001fed4d = 0x69;
    *(uint8_t*)0x7fff001fed4c = 0xe1;
    *(uint8_t*)0x7fff001fed4b = 0x46;
    *(uint8_t*)0x7fff001fed4a = 0x28;
    *(uint8_t*)0x7fff001fed49 = 0xf2;
    *(uint64_t*)0x7fff001fed48 = v4052;

    // 0x1425d8e71: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3834;

    // 0x1425d8e88: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x51;
    *(uint8_t*)0x7fff001fed56 = 0xd6;
    *(uint8_t*)0x7fff001fed55 = 0x96;
    *(uint8_t*)0x7fff001fed54 = 0x1e;
    *(uint8_t*)0x7fff001fed53 = 0xb9;
    *(uint8_t*)0x7fff001fed52 = 0xd7;
    *(uint8_t*)0x7fff001fed51 = 0xd;
    *(uint64_t*)0x7fff001fed50 = v4094;

    // 0x1425d8e95: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4121;

    // 0x1425d8ea4: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4146;

    // 0x1425d8eb2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4167;

    // 0x1425d8eca: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4210;

    // 0x1425d8ed2: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2895;

    // 0x1425d8ee2: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xd2;
    *(uint8_t*)0x7fff001feda6 = 0x46;
    *(uint8_t*)0x7fff001feda5 = 0x40;
    *(uint8_t*)0x7fff001feda4 = 0x54;
    *(uint8_t*)0x7fff001feda3 = 0xa;
    *(uint8_t*)0x7fff001feda2 = 0x35;
    *(uint8_t*)0x7fff001feda1 = 0x4b;
    *(uint64_t*)0x7fff001feda0 = v4254;

    // 0x1425d8eee: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t302;
    *(uint8_t*)0x7fff001fed76 = t303;
    *(uint8_t*)0x7fff001fed75 = t304;
    *(uint8_t*)0x7fff001fed74 = t305;
    *(uint8_t*)0x7fff001fed73 = t306;
    *(uint8_t*)0x7fff001fed72 = t307;
    *(uint8_t*)0x7fff001fed71 = t308;
    *(uint64_t*)0x7fff001fed70 = v4267;

    // 0x1425d8efa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t309;
    *(uint8_t*)0x7fff001fed6e = t310;
    *(uint8_t*)0x7fff001fed6d = t311;
    *(uint8_t*)0x7fff001fed6c = t312;
    *(uint8_t*)0x7fff001fed6b = t313;
    *(uint8_t*)0x7fff001fed6a = t314;
    *(uint8_t*)0x7fff001fed69 = t315;
    *(uint64_t*)0x7fff001fed68 = v4280;

    // 0x1425d8f11: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t316;
    *(uint8_t*)0x7fff001fed66 = t317;
    *(uint8_t*)0x7fff001fed65 = t318;
    *(uint8_t*)0x7fff001fed64 = t319;
    *(uint8_t*)0x7fff001fed63 = t320;
    *(uint8_t*)0x7fff001fed62 = t321;
    *(uint8_t*)0x7fff001fed61 = t322;
    *(uint64_t*)0x7fff001fed60 = v4295;

    // 0x1425d8f20: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t323;
    *(uint8_t*)0x7fff001fed5e = t324;
    *(uint8_t*)0x7fff001fed5d = t325;
    *(uint8_t*)0x7fff001fed5c = t326;
    *(uint8_t*)0x7fff001fed5b = t327;
    *(uint8_t*)0x7fff001fed5a = t328;
    *(uint8_t*)0x7fff001fed59 = t329;
    *(uint64_t*)0x7fff001fed58 = v4308;

    // 0x1425d8f2f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t330;
    *(uint8_t*)0x7fff001fed46 = t331;
    *(uint8_t*)0x7fff001fed45 = t332;
    *(uint8_t*)0x7fff001fed44 = t333;
    *(uint8_t*)0x7fff001fed43 = t334;
    *(uint8_t*)0x7fff001fed42 = t335;
    *(uint8_t*)0x7fff001fed41 = t336;
    *(uint64_t*)0x7fff001fed40 = v4321;

    // 0x1425d8f3e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t337;
    *(uint8_t*)0x7fff001fed3e = t338;
    *(uint8_t*)0x7fff001fed3d = t339;
    *(uint8_t*)0x7fff001fed3c = t340;
    *(uint8_t*)0x7fff001fed3b = t341;
    *(uint8_t*)0x7fff001fed3a = t342;
    *(uint8_t*)0x7fff001fed39 = t343;
    *(uint64_t*)0x7fff001fed38 = v4334;

    // 0x1425d8f53: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4349;

    // 0x1425d8f64: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1425d8f91: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001ff03f = t323;
    *(uint8_t*)0x7fff001ff03e = t324;
    *(uint8_t*)0x7fff001ff03d = t325;
    *(uint8_t*)0x7fff001ff03c = t326;
    *(uint8_t*)0x7fff001ff03b = t327;
    *(uint8_t*)0x7fff001ff03a = t328;
    *(uint8_t*)0x7fff001ff039 = t329;
    *(uint64_t*)0x7fff001ff038 = v4308;

    // 0x1425d8faa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425d8fb7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4462;

    // 0x1425d8fe7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4540;

    // 0x1425d9057: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4666;

    // 0x1425d9186: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde66be1f5fa05e2c;

    // 0x1425d91c6: mov qword ptr [rcx + r10], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v5081;

    // 0x1425d91cc: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5094;

    // 0x1425d9298: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xcd;
    *(uint8_t*)0x7fff001fed96 = 0x69;
    *(uint8_t*)0x7fff001fed95 = 0xe2;
    *(uint8_t*)0x7fff001fed94 = 0xa6;
    *(uint8_t*)0x7fff001fed93 = 0xe4;
    *(uint8_t*)0x7fff001fed92 = 0xa2;
    *(uint8_t*)0x7fff001fed91 = 0x4;
    *(uint64_t*)0x7fff001fed90 = v4608;

    // 0x1425d92a6: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5352;

    // 0x1425d9304: mov qword ptr [rcx + r15], r13
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v5452;

    // 0x1425d9308: and edx, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x1425d930b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t345;
    *(uint8_t*)0x7fff001fedf6 = t346;
    *(uint8_t*)0x7fff001fedf5 = t347;
    *(uint8_t*)0x7fff001fedf4 = t348;
    *(uint8_t*)0x7fff001fedf3 = t349;
    *(uint8_t*)0x7fff001fedf2 = t350;
    *(uint8_t*)0x7fff001fedf1 = t351;
    *(uint64_t*)0x7fff001fedf0 = v5466;

    // 0x1425d9437: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5822;

    // 0x1425d948c: mov dword ptr [rcx + rdx], edi
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x6;
    *(uint8_t*)0x7fff001ff021 = 0x68;
    *(uint8_t*)0x7fff001ff020 = 0xa0;
    *(uint32_t*)0x7fff001ff020 = 0x668a0;

    // 0x1425d948f: and r9d, r14d
    *(bytes<0>*)<sym> = t352;

    // 0x1425d9492: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t353;
    *(uint8_t*)0x7fff001fee0e = t354;
    *(uint8_t*)0x7fff001fee0d = t355;
    *(uint8_t*)0x7fff001fee0c = t356;
    *(uint8_t*)0x7fff001fee0b = t357;
    *(uint8_t*)0x7fff001fee0a = t358;
    *(uint8_t*)0x7fff001fee09 = t359;
    *(uint64_t*)0x7fff001fee08 = v5915;

    // 0x1425d952b: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6108;

    // 0x1425d9566: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v6165;

    // 0x1425d95c0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0xef;
    *(uint8_t*)0x7fff001fee16 = 0xd6;
    *(uint8_t*)0x7fff001fee15 = 0xcb;
    *(uint8_t*)0x7fff001fee14 = 0xfb;
    *(uint8_t*)0x7fff001fee13 = 0xfd;
    *(uint8_t*)0x7fff001fee12 = 0x76;
    *(uint8_t*)0x7fff001fee11 = 0x76;
    *(uint64_t*)0x7fff001fee10 = v6272;

    // 0x1425d95d5: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6308;

    // 0x1425d95df: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6330;

    // 0x1425d9665: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v6504;

    // 0x1425d96bc: and r10d, r8d
    *(bytes<0>*)<sym> = t367;

    // 0x1425d96bf: and r10d, 1
    *(bytes<0>*)<sym> = t368;

    // 0x1425d96c7: or r10d, r15d
    *(bytes<0>*)<sym> = t369;

    // 0x1425d96ec: and ecx, 0x7b2d183
    *(bytes<0>*)<sym> = t370;

    // 0x1425d96f2: cmp r12, r13
    *(bytes<0>*)<sym> = t371;

    // 0x1425d96f5: adc r9d, 0
    *(bytes<0>*)<sym> = t372;

    // 0x1425d96fc: cmp r12, rdi
    *(bytes<0>*)<sym> = t373;

    // 0x1425d96ff: sbb r9d, ecx
    *(bytes<0>*)<sym> = t374;

    // 0x1425d9702: add r9d, 0x3d968c1
    *(bytes<0>*)<sym> = t375;

    // 0x1425d973b: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t376;
    *(uint8_t*)0x7fff001fee46 = t377;
    *(uint8_t*)0x7fff001fee45 = t378;
    *(uint8_t*)0x7fff001fee44 = t379;
    *(uint8_t*)0x7fff001fee43 = t380;
    *(uint8_t*)0x7fff001fee42 = t381;
    *(uint8_t*)0x7fff001fee41 = t382;
    *(uint64_t*)0x7fff001fee40 = v6804;

    // 0x1425d973e: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t383;
    *(uint8_t*)0x7fff001fee4e = t384;
    *(uint8_t*)0x7fff001fee4d = t385;
    *(uint8_t*)0x7fff001fee4c = t386;
    *(uint8_t*)0x7fff001fee4b = t387;
    *(uint8_t*)0x7fff001fee4a = t388;
    *(uint8_t*)0x7fff001fee49 = t389;
    *(uint64_t*)0x7fff001fee48 = v6794;

    // 0x1425d97ef: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t390;
    *(uint8_t*)0x7fff001fee76 = t391;
    *(uint8_t*)0x7fff001fee75 = t392;
    *(uint8_t*)0x7fff001fee74 = t393;
    *(uint8_t*)0x7fff001fee73 = t394;
    *(uint8_t*)0x7fff001fee72 = t395;
    *(uint8_t*)0x7fff001fee71 = t396;
    *(uint64_t*)0x7fff001fee70 = v7023;

    // 0x1425d986b: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t397;
    *(uint8_t*)0x7fff001fef2e = t398;
    *(uint8_t*)0x7fff001fef2d = t399;
    *(uint8_t*)0x7fff001fef2c = t400;
    *(uint8_t*)0x7fff001fef2b = t401;
    *(uint8_t*)0x7fff001fef2a = t402;
    *(uint8_t*)0x7fff001fef29 = t403;
    *(uint64_t*)0x7fff001fef28 = v7175;

    // 0x1425d98ab: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t404;
    *(uint8_t*)0x7fff001fef36 = t405;
    *(uint8_t*)0x7fff001fef35 = t406;
    *(uint8_t*)0x7fff001fef34 = t407;
    *(uint8_t*)0x7fff001fef33 = t408;
    *(uint8_t*)0x7fff001fef32 = t409;
    *(uint8_t*)0x7fff001fef31 = t410;
    *(uint64_t*)0x7fff001fef30 = v7256;

    // 0x1425d98d8: cmp qword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = v6272;

    // 0x1425d990b: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t411;
    *(uint8_t*)0x7fff001fef46 = t412;
    *(uint8_t*)0x7fff001fef45 = t413;
    *(uint8_t*)0x7fff001fef44 = t414;
    *(uint8_t*)0x7fff001fef43 = t415;
    *(uint8_t*)0x7fff001fef42 = t416;
    *(uint8_t*)0x7fff001fef41 = t417;
    *(uint64_t*)0x7fff001fef40 = v7360;

    // 0x1425d9931: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t418;
    *(uint8_t*)0x7fff001fef9e = t419;
    *(uint8_t*)0x7fff001fef9d = t420;
    *(uint8_t*)0x7fff001fef9c = t421;
    *(uint8_t*)0x7fff001fef9b = t422;
    *(uint8_t*)0x7fff001fef9a = t423;
    *(uint8_t*)0x7fff001fef99 = t424;
    *(uint64_t*)0x7fff001fef98 = v7395;

    // 0x1425d9974: mov qword ptr [rsi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v7488;

    // 0x1425d99a0: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7531;

    // 0x14039ea99: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xea;
    *(uint64_t*)0x7fff001fee38 = 0x14039ea9e;

    // 0x14039eaa6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xea;
    *(uint64_t*)0x7fff001feff8 = 0x14039eaaa;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t432;
    *(uint8_t*)0x7fff001feff6 = t433;
    *(uint8_t*)0x7fff001feff5 = t434;
    *(uint8_t*)0x7fff001feff4 = t435;
    *(uint8_t*)0x7fff001feff3 = t436;
    *(uint8_t*)0x7fff001feff2 = t437;
    *(uint8_t*)0x7fff001feff1 = t438;
    *(uint64_t*)0x7fff001feff0 = v7786;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t439;
    *(uint8_t*)0x7fff001fefee = t440;
    *(uint8_t*)0x7fff001fefed = t441;
    *(uint8_t*)0x7fff001fefec = t442;
    *(uint8_t*)0x7fff001fefeb = t443;
    *(uint8_t*)0x7fff001fefea = t444;
    *(uint8_t*)0x7fff001fefe9 = t445;
    *(uint64_t*)0x7fff001fefe8 = v7762;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t446;
    *(uint8_t*)0x7fff001fefe6 = t447;
    *(uint8_t*)0x7fff001fefe5 = t448;
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v7784;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7760;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t453;
    *(uint8_t*)0x7fff001fefd6 = t454;
    *(uint8_t*)0x7fff001fefd5 = t455;
    *(uint8_t*)0x7fff001fefd4 = t456;
    *(uint8_t*)0x7fff001fefd3 = t457;
    *(uint8_t*)0x7fff001fefd2 = t458;
    *(uint8_t*)0x7fff001fefd1 = t459;
    *(uint64_t*)0x7fff001fefd0 = v7770;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t460;
    *(uint8_t*)0x7fff001fefce = t461;
    *(uint8_t*)0x7fff001fefcd = t462;
    *(uint8_t*)0x7fff001fefcc = t463;
    *(uint8_t*)0x7fff001fefcb = t464;
    *(uint8_t*)0x7fff001fefca = t465;
    *(uint8_t*)0x7fff001fefc9 = t466;
    *(uint64_t*)0x7fff001fefc8 = v7802;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t467;
    *(uint8_t*)0x7fff001fefc6 = t468;
    *(uint8_t*)0x7fff001fefc5 = t469;
    *(uint8_t*)0x7fff001fefc4 = t470;
    *(uint8_t*)0x7fff001fefc3 = t471;
    *(uint8_t*)0x7fff001fefc2 = t472;
    *(uint8_t*)0x7fff001fefc1 = t473;
    *(uint64_t*)0x7fff001fefc0 = v7792;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t474;
    *(uint8_t*)0x7fff001fefbe = t475;
    *(uint8_t*)0x7fff001fefbd = t476;
    *(uint8_t*)0x7fff001fefbc = t477;
    *(uint8_t*)0x7fff001fefbb = t478;
    *(uint8_t*)0x7fff001fefba = t479;
    *(uint8_t*)0x7fff001fefb9 = t480;
    *(uint64_t*)0x7fff001fefb8 = v7800;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t481;
    *(uint8_t*)0x7fff001fef16 = t482;
    *(uint8_t*)0x7fff001fef15 = t483;
    *(uint8_t*)0x7fff001fef14 = t484;
    *(uint8_t*)0x7fff001fef13 = t485;
    *(uint8_t*)0x7fff001fef12 = t486;
    *(uint8_t*)0x7fff001fef11 = t487;
    *(uint64_t*)0x7fff001fef10 = v7806;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t488;
    *(uint8_t*)0xc7ac146427047829 = t488;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t489;
    *(uint8_t*)0xc7ac146427047829 = t489;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t490;
    *(uint8_t*)0xc7ac146427047829 = t490;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t491;
    *(uint8_t*)0xc7ac146427047829 = t491;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t492;
    *(uint8_t*)0xc7ac146427047829 = t492;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t493;
    *(uint8_t*)0xc7ac146427047829 = t493;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t494;
    *(uint8_t*)0xc7ac146427047829 = t494;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t495;
    *(uint8_t*)0xc7ac146427047829 = t495;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t496;
    *(uint8_t*)0xc7ac146427047829 = t496;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t497;
    *(uint8_t*)0xc7ac146427047829 = t497;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t498;
    *(uint8_t*)0xc7ac146427047829 = t498;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t499;
    *(uint8_t*)0xc7ac146427047829 = t499;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t500;
    *(uint8_t*)0xc7ac146427047829 = t500;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t501;
    *(uint8_t*)0xc7ac146427047829 = t501;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t502;
    *(uint8_t*)0xc7ac146427047829 = t502;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t503;
    *(uint8_t*)0xc7ac146427047829 = t503;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t504;
    *(uint8_t*)0xc7ac146427047829 = t504;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t505;
    *(uint8_t*)0xc7ac146427047829 = t505;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t506;
    *(uint8_t*)0xc7ac146427047829 = t506;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t507;
    *(uint8_t*)0xc7ac146427047829 = t507;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t508;
    *(uint8_t*)0xc7ac146427047829 = t508;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t509;
    *(uint8_t*)0xc7ac146427047829 = t509;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t510;
    *(uint8_t*)0xc7ac146427047829 = t510;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t511;
    *(uint8_t*)0xc7ac146427047829 = t511;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t512;
    *(uint8_t*)0xc7ac146427047829 = t512;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t513;
    *(uint8_t*)0xc7ac146427047829 = t513;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t514;
    *(uint8_t*)0xc7ac146427047829 = t514;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t515;
    *(uint8_t*)0xc7ac146427047829 = t515;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t516;
    *(uint8_t*)0xc7ac146427047829 = t516;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t517;
    *(uint8_t*)0xc7ac146427047829 = t517;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t518;
    *(uint8_t*)0xc7ac146427047829 = t518;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t519;
    *(uint8_t*)0xc7ac146427047829 = t519;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t520;
    *(uint8_t*)0xc7ac146427047829 = t520;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t521;
    *(uint8_t*)0xc7ac146427047829 = t521;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t522;
    *(uint8_t*)0xc7ac146427047829 = t522;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t523;
    *(uint8_t*)0xc7ac146427047829 = t523;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t524;
    *(uint8_t*)0xc7ac146427047829 = t524;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t525;
    *(uint8_t*)0xc7ac146427047829 = t525;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t526;
    *(uint8_t*)0xc7ac146427047829 = t526;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t527;
    *(uint8_t*)0xc7ac146427047829 = t527;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t528;
    *(uint8_t*)0xc7ac146427047829 = t528;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t529;
    *(uint8_t*)0xc7ac146427047829 = t529;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t530;
    *(uint8_t*)0xc7ac146427047829 = t530;
```
