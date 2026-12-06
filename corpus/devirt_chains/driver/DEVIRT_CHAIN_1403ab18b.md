# Devirtualized pseudocode — chain driver_1403ab18b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ab18b` |
| seed | `0x1af2d3ebd23d23f3` |
| insns_emulated | `4000` |
| expected_insns | `1093` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x163a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1030 |
| raw mem_writes | 6973 |
| stmts after lifting | 8003 |
| constant-only writes before fold | 7017 |
| constant-only writes after fold  | 7017 |
| byte-stores coalesced | 130 |
| stmts killed by DCE | 6391 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.21 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x163c
```

## CSE common sub-expressions

```
    t1 = (v3830 - v3810)
    t2 = (v3832 + v3869)
    t3 = (v3913 + v3894)
    t4 = (v3934 + v3725)
    t5 = (v3966 + v3725)
    t6 = (v3987 - v4000)
    t7 = zext<?>(v4471)
    t8 = zext<?>(v4474)
    t9 = (v4583 - v4010)
   t10 = (v4599 + v4591)
   t11 = (v4010 + v4623)
   t12 = (v5322 ^ v5318)
   t13 = (v5324 * v5318)
   t14 = (v5335 >> 0x3c)
   t15 = (v5363 >> 0x20)
   t16 = zext<?>(v5374)
   t17 = (v5367 >> (zext<64>(extract<7:0>(v5337)) & 0x3f))
   t18 = (v5377 ^ v5331)
   t19 = (v5393 ^ v5391)
   t20 = (v5395 * v5391)
   t21 = (v5406 >> 0x3c)
   t22 = (v5415 >> 0x20)
   t23 = zext<?>(v5426)
   t24 = (v5419 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t25 = (v5384 * v5318)
   t26 = (v5429 ^ v5402)
   t27 = (v5440 * v5391)
   t28 = (v5436 ^ v5447)
   t29 = (v5460 ^ v5458)
   t30 = (v5462 * v5458)
   t31 = (v5473 >> 0x3c)
   t32 = (v5482 >> 0x20)
   t33 = zext<?>(v5493)
   t34 = (v5486 >> (zext<64>(extract<7:0>(v5475)) & 0x3f))
   t35 = (v5503 ^ v5451)
   t36 = (v5496 ^ v5469)
   t37 = (v5512 * v5458)
   t38 = (v5519 ^ v5447)
   t39 = (v5530 ^ v5523)
   t40 = (v5532 | v5505)
   t41 = concat(extract<63:8>(v5575), ((v5580 == 1) ? 0x1 : 0x0))
   t42 = (v5586 ^ v5584)
   t43 = (v5588 * v5584)
   t44 = (v5599 >> 0x3c)
   t45 = (v5608 >> 0x20)
   t46 = zext<?>(v5619)
   t47 = (v5612 >> (zext<64>(extract<7:0>(v5601)) & 0x3f))
   t48 = (v5622 ^ v5595)
   t49 = (v5629 * v5584)
   t50 = concat(0x0, (0x1 & ((v5580 == 1) ? 0x1 : 0x0)))
   t51 = (v5636 ^ v5447)
   t52 = concat(0x0, ((v5662 == 1) ? 0x1 : 0x0))
   t53 = zext<?>(v5669)
   t54 = zext<?>(v5672)
   t55 = (v5320 ^ v5693)
   t56 = (v5695 * v5693)
   t57 = (v5706 >> 0x3c)
   t58 = (v5715 >> 0x20)
   t59 = zext<?>(v5726)
   t60 = (v5719 >> (zext<64>(extract<7:0>(v5708)) & 0x3f))
   t61 = (v5729 ^ v5702)
   t62 = (v5736 * v5693)
   t63 = (v5743 ^ v5447)
   t64 = (v5767 - v5573)
   t65 = (v5794 + v5786)
   t66 = (v5796 * v5680)
   t67 = (v5573 + v5804)
   t68 = (v5829 - v5821)
   t69 = (v5843 ^ v5839)
   t70 = (v5845 * v5839)
   t71 = (v5856 >> 0x3c)
   t72 = concat(extract<63:8>(v5680), 0x44)
   t73 = zext<?>(v5869)
   t74 = (v5865 >> 0x4)
   t75 = zext<?>(v5879)
   t76 = (v5872 >> (zext<64>(extract<7:0>(v5858)) & 0x3f))
   t77 = (v5882 ^ v5852)
   t78 = (v5898 ^ v5896)
   t79 = (v5900 * v5896)
   t80 = (v5911 >> 0x3c)
   t81 = zext<?>(v5922)
   t82 = (v5920 >> 0x4)
   t83 = zext<?>(v5932)
   t84 = (v5925 >> (zext<64>(extract<7:0>(v5913)) & 0x3f))
   t85 = (v5889 * v5839)
   t86 = (v5935 ^ v5907)
   t87 = (v5946 * v5896)
   t88 = (v5953 ^ v5942)
   t89 = (v5966 ^ v5964)
   t90 = (v5968 * v5964)
   t91 = (v5979 >> 0x3c)
   t92 = zext<?>(v5990)
   t93 = (v5988 >> 0x4)
   t94 = zext<?>(v6000)
   t95 = (v5993 >> (zext<64>(extract<7:0>(v5981)) & 0x3f))
   t96 = (v6010 ^ v5957)
   t97 = (v6003 ^ v5975)
   t98 = (v6019 * v5964)
   t99 = (v6026 ^ v5942)
  t100 = (v6037 ^ v6030)
  t101 = (v6039 | v6012)
  t102 = concat(extract<63:8>(v5957), ((v6079 == 1) ? 0x1 : 0x0))
  t103 = (v6085 ^ v6083)
  t104 = (v6087 * v6083)
  t105 = (v6098 >> 0x3c)
  t106 = zext<?>(v6109)
  t107 = (v6107 >> 0x4)
  t108 = zext<?>(v6119)
  t109 = (v6112 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
  t110 = (v6122 ^ v6094)
  t111 = (v6129 * v6083)
  t112 = concat(extract<63:8>(v5957), 0x0)
  t113 = (v6136 ^ v5942)
  t114 = concat(0x0, ((v6162 == 1) ? 0x1 : 0x0))
  t115 = (v5841 ^ v6190)
  t116 = (v6192 * v6190)
  t117 = (v6203 >> 0x3c)
  t118 = zext<?>(v6214)
  t119 = (v6212 >> 0x4)
  t120 = zext<?>(v6224)
  t121 = (v6217 >> (zext<64>(extract<7:0>(v6205)) & 0x3f))
  t122 = (v6227 ^ v6199)
  t123 = (v6234 * v6190)
  t124 = (v6241 ^ v5942)
  t125 = (v6265 - v6273)
  t126 = (v6275 - v5804)
  t127 = (v6299 + v6291)
  t128 = zext<?>(v6337)
  t129 = (v6415 - v5804)
  t130 = (v6451 + v6443)
  t131 = (v6461 + v5808)
  t132 = (v6493 + v6485)
  t133 = (v6560 * v6562)
  t134 = (v6568 * v6562)
  t135 = (v6562 - v6574)
  t136 = (v6564 - v6611)
  t137 = (v6630 - v6739)
  t138 = (v6848 - v6829)
  t139 = (v6858 + v6850)
  t140 = (v6755 * v6870)
  t141 = (v6909 | v6889)
  t142 = (v6889 | v6870)
  t143 = (v6868 * v6870)
  t144 = (v7016 * v6971)
  t145 = (v6971 | v6896)
  t146 = (v7048 - v7046)
  t147 = (v7050 * v7039)
  t148 = (v7157 + v3832)
  t149 = (v7175 - v7058)
  t150 = (v7167 - v7058)
  t151 = (v7187 + v7058)
  t152 = (v7241 + v7233)
  t153 = (v6570 - v7289)
  t154 = (v7319 - v7335)
  t155 = (v7327 - v7335)
  t156 = (v7335 + v7353)
  t157 = (v7337 - v7353)
  t158 = (v7345 - v7353)
  t159 = (v7311 + v7355)
  t160 = (v6712 - v7355)
  t161 = (v7481 + v4475)
  t162 = (v7491 * v7493)
  t163 = (v7483 - v7495)
  t164 = (v7493 - v7495)
  t165 = (v7495 + v7547)
  t166 = (v7717 * v3968)
  t167 = (v7724 + v7547)
  t168 = (v7759 + v7757)
  t169 = (v7761 + v7749)
  t170 = (v7771 * v7763)
  t171 = (v7779 - v7773)
  t172 = (v7797 + v7789)
  t173 = (v7807 * v7759)
  t174 = (v7809 + v7787)
  t175 = (v7813 - v7773)
  t176 = (v7833 + v7757)
  t177 = (v7763 - v7773)
  t178 = (v7849 + v7773)
  t179 = (v7909 + v7901)
  t180 = (v7942 - v7944)
  t181 = (v7946 - v7954)
  t182 = (v7966 + v7964)
  t183 = (v7982 - v7954)
  t184 = (v8008 + v8006)
  t185 = (v8018 + v7954)
  t186 = (v8042 + v8034)
  t187 = (v7006 - v8075)
  t188 = (v8085 + v8077)
  t189 = (v8107 + v8099)
  t190 = (v8129 + v8121)
  t191 = (v8161 + v8075)
  t192 = (v8201 + v8193)
  t193 = (v8203 + v6507)
  t194 = extract<63:56>(v2048)
  t195 = extract<55:48>(v2048)
  t196 = extract<47:40>(v2048)
  t197 = extract<39:32>(v2048)
  t198 = extract<31:24>(v2048)
  t199 = extract<23:16>(v2048)
  t200 = extract<15:8>(v2048)
  t201 = extract<63:56>(v2050)
  t202 = extract<55:48>(v2050)
  t203 = extract<47:40>(v2050)
  t204 = extract<39:32>(v2050)
  t205 = extract<31:24>(v2050)
  t206 = extract<23:16>(v2050)
  t207 = extract<15:8>(v2050)
  t208 = extract<63:56>(v2054)
  t209 = extract<55:48>(v2054)
  t210 = extract<47:40>(v2054)
  t211 = extract<39:32>(v2054)
  t212 = extract<31:24>(v2054)
  t213 = extract<23:16>(v2054)
  t214 = extract<15:8>(v2054)
  t215 = extract<63:56>(v2058)
  t216 = extract<55:48>(v2058)
  t217 = extract<47:40>(v2058)
  t218 = extract<39:32>(v2058)
  t219 = extract<31:24>(v2058)
  t220 = extract<23:16>(v2058)
  t221 = extract<15:8>(v2058)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2051)
  t230 = extract<55:48>(v2051)
  t231 = extract<47:40>(v2051)
  t232 = extract<39:32>(v2051)
  t233 = extract<31:24>(v2051)
  t234 = extract<23:16>(v2051)
  t235 = extract<15:8>(v2051)
  t236 = extract<63:56>(v2053)
  t237 = extract<55:48>(v2053)
  t238 = extract<47:40>(v2053)
  t239 = extract<39:32>(v2053)
  t240 = extract<31:24>(v2053)
  t241 = extract<23:16>(v2053)
  t242 = extract<15:8>(v2053)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2057)
  t251 = extract<55:48>(v2057)
  t252 = extract<47:40>(v2057)
  t253 = extract<39:32>(v2057)
  t254 = extract<31:24>(v2057)
  t255 = extract<23:16>(v2057)
  t256 = extract<15:8>(v2057)
  t257 = extract<63:56>(v2403)
  t258 = extract<55:48>(v2403)
  t259 = extract<47:40>(v2403)
  t260 = extract<39:32>(v2403)
  t261 = extract<31:24>(v2403)
  t262 = extract<23:16>(v2403)
  t263 = extract<15:8>(v2403)
  t264 = extract<63:56>(v2059)
  t265 = extract<55:48>(v2059)
  t266 = extract<47:40>(v2059)
  t267 = extract<39:32>(v2059)
  t268 = extract<31:24>(v2059)
  t269 = extract<23:16>(v2059)
  t270 = extract<15:8>(v2059)
  t271 = extract<63:56>(v2049)
  t272 = extract<55:48>(v2049)
  t273 = extract<47:40>(v2049)
  t274 = extract<39:32>(v2049)
  t275 = extract<31:24>(v2049)
  t276 = extract<23:16>(v2049)
  t277 = extract<15:8>(v2049)
  t278 = extract<63:56>(v3832)
  t279 = extract<55:48>(v3832)
  t280 = extract<47:40>(v3832)
  t281 = extract<39:32>(v3832)
  t282 = extract<31:24>(v3832)
  t283 = extract<23:16>(v3832)
  t284 = extract<15:8>(v3832)
  t285 = extract<63:56>(v3915)
  t286 = extract<55:48>(v3915)
  t287 = extract<47:40>(v3915)
  t288 = extract<39:32>(v3915)
  t289 = extract<31:24>(v3915)
  t290 = extract<23:16>(v3915)
  t291 = extract<15:8>(v3915)
  t292 = extract<63:56>(v3947)
  t293 = extract<55:48>(v3947)
  t294 = extract<47:40>(v3947)
  t295 = extract<39:32>(v3947)
  t296 = extract<31:24>(v3947)
  t297 = extract<23:16>(v3947)
  t298 = extract<15:8>(v3947)
  t299 = extract<63:56>(v3968)
  t300 = extract<55:48>(v3968)
  t301 = extract<47:40>(v3968)
  t302 = extract<39:32>(v3968)
  t303 = extract<31:24>(v3968)
  t304 = extract<23:16>(v3968)
  t305 = extract<15:8>(v3968)
  t306 = extract<63:56>(v3987)
  t307 = extract<55:48>(v3987)
  t308 = extract<47:40>(v3987)
  t309 = extract<39:32>(v3987)
  t310 = extract<31:24>(v3987)
  t311 = extract<23:16>(v3987)
  t312 = extract<15:8>(v3987)
  t313 = extract<63:56>(v4432)
  t314 = extract<55:48>(v4432)
  t315 = extract<47:40>(v4432)
  t316 = extract<39:32>(v4432)
  t317 = extract<31:24>(v4432)
  t318 = extract<23:16>(v4432)
  t319 = extract<15:8>(v4432)
  t320 = extract<63:56>(v4445)
  t321 = extract<55:48>(v4445)
  t322 = extract<47:40>(v4445)
  t323 = extract<39:32>(v4445)
  t324 = extract<31:24>(v4445)
  t325 = extract<23:16>(v4445)
  t326 = extract<15:8>(v4445)
  t327 = extract<31:0>(v2053)
  t328 = extract<31:0>(v2057)
  t329 = extract<63:56>(v4475)
  t330 = extract<55:48>(v4475)
  t331 = extract<47:40>(v4475)
  t332 = extract<39:32>(v4475)
  t333 = extract<63:56>(v4488)
  t334 = extract<55:48>(v4488)
  t335 = extract<47:40>(v4488)
  t336 = extract<39:32>(v4488)
  t337 = extract<31:24>(v4488)
  t338 = extract<23:16>(v4488)
  t339 = extract<15:8>(v4488)
  t340 = extract<63:56>(v4501)
  t341 = extract<55:48>(v4501)
  t342 = extract<47:40>(v4501)
  t343 = extract<39:32>(v4501)
  t344 = extract<31:24>(v4501)
  t345 = extract<23:16>(v4501)
  t346 = extract<15:8>(v4501)
  t347 = extract<31:0>(v5337)
  t348 = extract<31:0>(v5408)
  t349 = extract<31:0>(v5475)
  t350 = extract<31:0>(v5601)
  t351 = (v5647 - v5654)
  t352 = (0x1 & ((v5580 == 1) ? 0x1 : 0x0))
  t353 = zext<?>(v5668)
  t354 = (extract<31:0>(v5666) & v5669)
  t355 = extract<63:56>(v5673)
  t356 = extract<55:48>(v5673)
  t357 = extract<47:40>(v5673)
  t358 = extract<39:32>(v5673)
  t359 = extract<31:24>(v5672)
  t360 = extract<23:16>(v5672)
  t361 = extract<15:8>(v5672)
  t362 = extract<31:0>(v5708)
  t363 = extract<63:56>(v5747)
  t364 = extract<55:48>(v5747)
  t365 = extract<47:40>(v5747)
  t366 = extract<39:32>(v5747)
  t367 = extract<31:24>(v5747)
  t368 = extract<23:16>(v5747)
  t369 = extract<15:8>(v5747)
  t370 = extract<63:56>(v5808)
  t371 = extract<55:48>(v5808)
  t372 = extract<47:40>(v5808)
  t373 = extract<39:32>(v5808)
  t374 = extract<31:24>(v5808)
  t375 = extract<23:16>(v5808)
  t376 = extract<15:8>(v5808)
  t377 = extract<31:0>(v5867)
  t378 = extract<31:0>(v5858)
  t379 = extract<31:0>(v5913)
  t380 = extract<31:0>(v5981)
  t381 = extract<31:0>(v6100)
  t382 = (v6147 - v6154)
  t383 = extract<31:0>(v6205)
  t384 = extract<63:56>(v6245)
  t385 = extract<55:48>(v6245)
  t386 = extract<47:40>(v6245)
  t387 = extract<39:32>(v6245)
  t388 = extract<31:24>(v6245)
  t389 = extract<23:16>(v6245)
  t390 = extract<15:8>(v6245)
  t391 = extract<63:56>(v6507)
  t392 = extract<55:48>(v6507)
  t393 = extract<47:40>(v6507)
  t394 = extract<39:32>(v6507)
  t395 = extract<31:24>(v6507)
  t396 = extract<23:16>(v6507)
  t397 = extract<15:8>(v6507)
  t398 = extract<63:56>(v6724)
  t399 = extract<55:48>(v6724)
  t400 = extract<47:40>(v6724)
  t401 = extract<39:32>(v6724)
  t402 = extract<31:24>(v6724)
  t403 = extract<23:16>(v6724)
  t404 = extract<15:8>(v6724)
  t405 = extract<63:56>(v6872)
  t406 = extract<55:48>(v6872)
  t407 = extract<47:40>(v6872)
  t408 = extract<39:32>(v6872)
  t409 = extract<31:24>(v6872)
  t410 = extract<23:16>(v6872)
  t411 = extract<15:8>(v6872)
  t412 = extract<63:56>(v6923)
  t413 = extract<55:48>(v6923)
  t414 = extract<47:40>(v6923)
  t415 = extract<39:32>(v6923)
  t416 = extract<31:24>(v6923)
  t417 = extract<23:16>(v6923)
  t418 = extract<15:8>(v6923)
  t419 = extract<63:56>(v6956)
  t420 = extract<55:48>(v6956)
  t421 = extract<47:40>(v6956)
  t422 = extract<39:32>(v6956)
  t423 = extract<31:24>(v6956)
  t424 = extract<23:16>(v6956)
  t425 = extract<15:8>(v6956)
  t426 = extract<63:56>(v7024)
  t427 = extract<55:48>(v7024)
  t428 = extract<47:40>(v7024)
  t429 = extract<39:32>(v7024)
  t430 = extract<31:24>(v7024)
  t431 = extract<23:16>(v7024)
  t432 = extract<15:8>(v7024)
  t433 = extract<63:56>(v7265)
  t434 = extract<55:48>(v7265)
  t435 = extract<47:40>(v7265)
  t436 = extract<39:32>(v7265)
  t437 = extract<31:24>(v7265)
  t438 = extract<23:16>(v7265)
  t439 = extract<15:8>(v7265)
  t440 = extract<63:56>(v7255)
  t441 = extract<55:48>(v7255)
  t442 = extract<47:40>(v7255)
  t443 = extract<39:32>(v7255)
  t444 = extract<31:24>(v7255)
  t445 = extract<23:16>(v7255)
  t446 = extract<15:8>(v7255)
  t447 = extract<63:56>(v7449)
  t448 = extract<55:48>(v7449)
  t449 = extract<47:40>(v7449)
  t450 = extract<39:32>(v7449)
  t451 = extract<31:24>(v7449)
  t452 = extract<23:16>(v7449)
  t453 = extract<15:8>(v7449)
  t454 = extract<63:56>(v7143)
  t455 = extract<55:48>(v7143)
  t456 = extract<47:40>(v7143)
  t457 = extract<39:32>(v7143)
  t458 = extract<31:24>(v7143)
  t459 = extract<23:16>(v7143)
  t460 = extract<15:8>(v7143)
  t461 = extract<63:56>(v7571)
  t462 = extract<55:48>(v7571)
  t463 = extract<47:40>(v7571)
  t464 = extract<39:32>(v7571)
  t465 = extract<31:24>(v7571)
  t466 = extract<23:16>(v7571)
  t467 = extract<15:8>(v7571)
  t468 = extract<63:56>(v7728)
  t469 = extract<55:48>(v7728)
  t470 = extract<47:40>(v7728)
  t471 = extract<39:32>(v7728)
  t472 = extract<31:24>(v7728)
  t473 = extract<23:16>(v7728)
  t474 = extract<15:8>(v7728)
  t475 = extract<63:56>(v7923)
  t476 = extract<55:48>(v7923)
  t477 = extract<47:40>(v7923)
  t478 = extract<39:32>(v7923)
  t479 = extract<31:24>(v7923)
  t480 = extract<23:16>(v7923)
  t481 = extract<15:8>(v7923)
  t482 = extract<63:56>(v8056)
  t483 = extract<55:48>(v8056)
  t484 = extract<47:40>(v8056)
  t485 = extract<39:32>(v8056)
  t486 = extract<31:24>(v8056)
  t487 = extract<23:16>(v8056)
  t488 = extract<15:8>(v8056)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14221a5ee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1418c9212: mov rbp, rsp
    rbp = v2770;

    // 0x1418c921c: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1418c9224: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1418c9230: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1418c9245: mov r8, rdi
    r8 = v2809;

    // 0x1418c9248: xor r8, rsi
    r8 = v2811;

    // 0x1418c924f: mov rdx, r8
    rdx = v2822;

    // 0x1418c925f: mov rax, r8
    rax = v2822;

    // 0x1418c9279: xor rax, r8
    rax = v2822;

    // 0x1418c928a: mov r8, rdi
    r8 = v2809;

    // 0x1418c928d: xor r8, rsi
    r8 = v2892;

    // 0x1418c9294: mov rdx, r8
    rdx = v2903;

    // 0x1418c929b: mov r9, r8
    r9 = v2903;

    // 0x1418c92b2: mov r14, r9
    r14 = v2943;

    // 0x1418c92cc: mov r8, rdi
    r8 = v2809;

    // 0x1418c92d6: xor r8, rax
    r8 = v2965;

    // 0x1418c92dd: mov rdx, r8
    rdx = v2987;

    // 0x1418c92e4: mov r9, r8
    r9 = v2987;

    // 0x1418c92ec: mov r10, r15
    r10 = v2792;

    // 0x1418c930f: mov r12, rcx
    r12 = v3061;

    // 0x1418c934d: xor rdi, rsi
    rdi = v3139;

    // 0x1418c9354: mov rdx, rdi
    rdx = v3148;

    // 0x1418c935b: mov r10, rdi
    r10 = v3148;

    // 0x1418c93b8: sub r8, rax
    r8 = v3277;

    // 0x1418c93c5: add r11, rax
    r11 = v3293;

    // 0x1418c93c8: imul r8, rdx
    r8 = v3285;

    // 0x1418c93dd: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x1418c93e1: mov r9, rdi
    r9 = v3345;

    // 0x1418c93e4: xor r9, rsi
    r9 = v3343;

    // 0x1418c93eb: mov rdx, r9
    rdx = v3356;

    // 0x1418c93f2: mov r8, r9
    r8 = v3356;

    // 0x1418c940c: mov r11, rdi
    r11 = v3345;

    // 0x1418c940f: xor r11, r10
    r11 = v3396;

    // 0x1418c9416: mov rdx, r11
    rdx = v3407;

    // 0x1418c941d: mov r9, r11
    r9 = v3407;

    // 0x1418c9442: mov r10, rdi
    r10 = v3345;

    // 0x1418c9445: xor r10, rax
    r10 = v3462;

    // 0x1418c944c: mov rdx, r10
    rdx = v3473;

    // 0x1418c9453: mov r11, r10
    r11 = v3473;

    // 0x1418c94ad: mov r10, rdi
    r10 = v3345;

    // 0x1418c94b0: xor r10, r9
    r10 = v3597;

    // 0x1418c94b7: mov rdx, r10
    rdx = v3608;

    // 0x1418c94be: mov r11, r10
    r11 = v3608;

    // 0x1418c94cb: xor r11, r10
    r11 = v3608;

    // 0x1418c94ec: mov r10, rcx
    r10 = v3673;

    // 0x1418c9507: mov rax, qword ptr [rbp - 0xd8]
    rax = v3022;

    // 0x1418c9538: mov r8, qword ptr [rbp - 8]
    r8 = v3061;

    // 0x1418c9543: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3213;

    // 0x1418c954b: sub rax, rcx
    rax = v3756;

    // 0x1418c9551: add r9, rcx
    r9 = v3778;

    // 0x1418c9554: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3254;

    // 0x1418c9558: imul rax, rbx
    rax = v3770;

    // 0x1418c9573: mov r11, qword ptr [rbp - 0x68]
    r11 = v2673;

    // 0x1418c9577: mov rcx, qword ptr [r11 + 8]
    rcx = v2048;

    // 0x1418c957b: sub rcx, rax
    rcx = t1;

    // 0x1418c9585: or rsi, r10
    rsi = v3680;

    // 0x1418c9599: add rcx, rax
    rcx = t2;

    // 0x1418c95a7: sub rax, rcx
    rax = v3869;

    // 0x1418c95b1: mov rcx, qword ptr [r11 + 0x100]
    rcx = v2055;

    // 0x1418c95b8: add rcx, rax
    rcx = t3;

    // 0x1418c95c2: mov rax, qword ptr [r11 + 0xe8]
    rax = v2051;

    // 0x1418c95d0: add rax, rdx
    rax = t4;

    // 0x1418c95da: mov rax, qword ptr [r11 + 0x150]
    rax = v2403;

    // 0x1418c95e1: add rax, rdx
    rax = t5;

    // 0x1418c95eb: mov r10, qword ptr [r11 + 0x88]
    r10 = v2058;

    // 0x1418c9600: sub r10, rax
    r10 = t6;

    // 0x1418c9603: imul r10, rbx
    r10 = v4002;

    // 0x1418c9643: mov rbx, r13
    rbx = v2807;

    // 0x1418c964d: mov rax, r8
    rax = v3752;

    // 0x1418c965d: mov r13, rdi
    r13 = v3345;

    // 0x1418c9660: xor r13, r15
    r13 = v4106;

    // 0x1418c9667: mov rsi, r13
    rsi = v4117;

    // 0x1418c9674: mov r12, r13
    r12 = v4117;

    // 0x1418c969f: mov r13, rdi
    r13 = v3345;

    // 0x1418c96a2: xor r13, rax
    r13 = v4186;

    // 0x1418c96a9: mov rsi, r13
    rsi = v4197;

    // 0x1418c96b0: mov r15, r13
    r15 = v4197;

    // 0x1418c96de: mov rsi, rdi
    rsi = v3345;

    // 0x1418c96e1: xor rsi, r8
    rsi = v4257;

    // 0x1418c96e8: mov rax, rsi
    rax = v4268;

    // 0x1418c96ef: mov r15, rsi
    r15 = v4268;

    // 0x1418c9709: mov r8, r12
    r8 = v4182;

    // 0x1418c971d: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2792;

    // 0x1418c9740: mov r13, rdi
    r13 = v3345;

    // 0x1418c9743: xor r13, rax
    r13 = v4373;

    // 0x1418c974a: mov rax, r13
    rax = v4384;

    // 0x1418c9751: mov rsi, r13
    rsi = v4384;

    // 0x1418c975e: mov rax, qword ptr [rbp - 0x68]
    rax = v2673;

    // 0x1418c9762: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1418c976c: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1418c9777: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1418c977f: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1418c978d: mov ecx, dword ptr [rax + 0xf8]
    rcx = t7;

    // 0x1418c9793: mov r12d, dword ptr [rax + 0x120]
    r12 = t8;

    // 0x1418c97a1: mov rdi, qword ptr [rax + 0x158]
    rdi = v2059;

    // 0x1418c97af: mov r12, qword ptr [rax + 0x170]
    r12 = v2049;

    // 0x1418c97c7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3324;

    // 0x1418c980f: mov rdx, rax
    rdx = v4574;

    // 0x1418c9815: sub r11, r10
    r11 = t9;

    // 0x1418c9822: add rax, r11
    rax = t10;

    // 0x1418c9829: mov r8, rdx
    r8 = v4581;

    // 0x1418c982c: add rax, r14
    rax = v4601;

    // 0x1418c9836: lea rdx, [r10 + r9]
    rdx = t11;

    // 0x1418c983a: mov r14, qword ptr [rbp - 0x40]
    r14 = v4061;

    // 0x1418c9857: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2807;

    // 0x1418c9861: mov rbx, qword ptr [rbp - 8]
    rbx = v3061;

    // 0x1418c9865: mov rdx, rbx
    rdx = v4657;

    // 0x1418c988c: add rdx, rsi
    rdx = v4689;

    // 0x1418c98a1: mov rsi, r10
    rsi = v4648;

    // 0x1418c98a7: mov rcx, rbx
    rcx = v4657;

    // 0x1418c98d2: add rcx, rdx
    rcx = v4761;

    // 0x1418c9904: mov rdx, rbx
    rdx = v4657;

    // 0x1418c9917: mov r10, qword ptr [rbp - 0x18]
    r10 = v3213;

    // 0x1418c992c: mov r15, rsi
    r15 = v4722;

    // 0x1418c992f: lea rdi, [rcx + rax]
    rdi = v4828;

    // 0x1418c9971: add rdi, r9
    rdi = v4931;

    // 0x1418c9974: mov r13, qword ptr [rbp - 0x10]
    r13 = v3254;

    // 0x1418c9978: imul rsi, r13
    rsi = v4884;

    // 0x1418c9989: add rcx, rax
    rcx = v4963;

    // 0x1418c9993: add rcx, rdi
    rcx = v4979;

    // 0x1418c99a0: mov rbx, r15
    rbx = v4870;

    // 0x1418c99a6: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4458;

    // 0x1418c99b0: mov rsi, r11
    rsi = v4633;

    // 0x1418c99d3: imul rdi, r13
    rdi = v5032;

    // 0x1418c99fb: add rdx, rax
    rdx = v5097;

    // 0x1418c9a16: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2809;

    // 0x1418c9a1d: xor rcx, rax
    rcx = v5122;

    // 0x1418c9a24: mov rsi, rcx
    rsi = v5133;

    // 0x1418c9a2b: mov r15, rcx
    r15 = v5133;

    // 0x1418c9a2e: mov rdx, rcx
    rdx = v5133;

    // 0x1418c9a40: xor r15, rdx
    r15 = v5148;

    // 0x1418c9a4d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2794;

    // 0x1418c9a51: xor rdi, rdx
    rdi = v5177;

    // 0x1418c9a58: mov rsi, rdi
    rsi = v5188;

    // 0x1418c9a5f: mov r9, rdi
    r9 = v5188;

    // 0x1418c9a79: xor r9, rdi
    r9 = v5188;

    // 0x1418c9a99: mov rcx, r9
    rcx = v5254;

    // 0x1418c9a9c: sub rcx, rax
    rcx = v5286;

    // 0x1418c9ab1: add r12, rax
    r12 = v5282;

    // 0x1418c9abe: mov r11, qword ptr [rbp - 0x28]
    r11 = v4445;

    // 0x1418c9ac2: mov rdx, r11
    rdx = v5320;

    // 0x1418c9ac5: xor rdx, r9
    rdx = t12;

    // 0x1418c9ac8: imul rdx, r9
    rdx = t13;

    // 0x1418c9acc: mov rsi, rdx
    rsi = v5331;

    // 0x1418c9acf: shr rsi, 0x3c
    rsi = t14;

    // 0x1418c9ad5: mov r15, rbx
    r15 = v5001;

    // 0x1418c9adc: mov r8, rdx
    r8 = v5331;

    // 0x1418c9ae1: shr r8, cl
    r8 = t15;

    // 0x1418c9ae4: mov ecx, esi
    rcx = t16;

    // 0x1418c9ae6: shr r8, cl
    r8 = t17;

    // 0x1418c9ae9: xor r8, rdx
    r8 = t18;

    // 0x1418c9af6: mov r10, r11
    r10 = v5320;

    // 0x1418c9af9: xor r10, rdx
    r10 = t19;

    // 0x1418c9afc: imul r10, rdx
    r10 = t20;

    // 0x1418c9b00: mov rsi, r10
    rsi = v5402;

    // 0x1418c9b03: shr rsi, 0x3c
    rsi = t21;

    // 0x1418c9b07: mov rdi, r10
    rdi = v5402;

    // 0x1418c9b0c: shr rdi, cl
    rdi = t22;

    // 0x1418c9b0f: mov ecx, esi
    rcx = t23;

    // 0x1418c9b11: shr rdi, cl
    rdi = t24;

    // 0x1418c9b14: imul r8, r9
    r8 = t25;

    // 0x1418c9b18: xor rdi, r10
    rdi = t26;

    // 0x1418c9b1b: imul rdi, rdx
    rdi = t27;

    // 0x1418c9b1f: xor r8, rdi
    r8 = t28;

    // 0x1418c9b2c: mov r9, r11
    r9 = v5320;

    // 0x1418c9b2f: xor r9, rdx
    r9 = t29;

    // 0x1418c9b32: imul r9, rdx
    r9 = t30;

    // 0x1418c9b36: mov rsi, r9
    rsi = v5469;

    // 0x1418c9b39: shr rsi, 0x3c
    rsi = t31;

    // 0x1418c9b3d: mov r10, r9
    r10 = v5469;

    // 0x1418c9b42: shr r10, cl
    r10 = t32;

    // 0x1418c9b45: mov ecx, esi
    rcx = t33;

    // 0x1418c9b47: shr r10, cl
    r10 = t34;

    // 0x1418c9b54: xor rcx, r8
    rcx = t35;

    // 0x1418c9b57: xor r10, r9
    r10 = t36;

    // 0x1418c9b5a: imul r10, rdx
    r10 = t37;

    // 0x1418c9b5e: xor r10, rdi
    r10 = t38;

    // 0x1418c9b6b: xor rdx, r10
    rdx = t39;

    // 0x1418c9b85: sub r8, r12
    r8 = v5559;

    // 0x1418c9b88: imul r8, rsi
    r8 = v5561;

    // 0x1418c9b8c: mov rbx, r8
    rbx = v5569;

    // 0x1418c9b8f: or rdx, rcx
    rdx = t40;

    // 0x1418c9b92: sete dl
    rdx = t41;

    // 0x1418c9b9f: mov r10, r11
    r10 = v5320;

    // 0x1418c9ba2: xor r10, r9
    r10 = t42;

    // 0x1418c9ba5: imul r10, r9
    r10 = t43;

    // 0x1418c9ba9: mov rsi, r10
    rsi = v5595;

    // 0x1418c9bac: shr rsi, 0x3c
    rsi = t44;

    // 0x1418c9bb0: mov r14, r10
    r14 = v5595;

    // 0x1418c9bb5: shr r14, cl
    r14 = t45;

    // 0x1418c9bb8: mov ecx, esi
    rcx = t46;

    // 0x1418c9bba: shr r14, cl
    r14 = t47;

    // 0x1418c9bbd: xor r14, r10
    r14 = t48;

    // 0x1418c9bc0: imul r14, r9
    r14 = t49;

    // 0x1418c9bc4: and r13b, dl
    r13 = t50;

    // 0x1418c9bc7: xor r14, rdi
    r14 = t51;

    // 0x1418c9bdc: sete dl
    rdx = t52;

    // 0x1418c9bdf: movzx ecx, r13b
    rcx = t53;

    // 0x1418c9be3: and edx, ecx
    rdx = t54;

    // 0x1418c9be5: mov r8, rdx
    r8 = v5673;

    // 0x1418c9bf9: xor r11, rdx
    r11 = t55;

    // 0x1418c9bfc: imul r11, rdx
    r11 = t56;

    // 0x1418c9c00: mov rsi, r11
    rsi = v5702;

    // 0x1418c9c03: shr rsi, 0x3c
    rsi = t57;

    // 0x1418c9c07: mov r9, r11
    r9 = v5702;

    // 0x1418c9c0c: shr r9, cl
    r9 = t58;

    // 0x1418c9c0f: mov ecx, esi
    rcx = t59;

    // 0x1418c9c11: shr r9, cl
    r9 = t60;

    // 0x1418c9c14: xor r9, r11
    r9 = t61;

    // 0x1418c9c17: imul r9, rdx
    r9 = t62;

    // 0x1418c9c1b: xor r9, rdi
    r9 = t63;

    // 0x1418c9c22: mov rax, r9
    rax = v5747;

    // 0x1418c9c25: sub rax, r12
    rax = v5765;

    // 0x1418c9c2c: sub rax, rbx
    rax = t64;

    // 0x1418c9c39: add r10, rax
    r10 = t65;

    // 0x1418c9c3c: imul r10, r8
    r10 = t66;

    // 0x1418c9c40: lea rax, [rbx + r10]
    rax = t67;

    // 0x1418c9c48: add rax, r12
    rax = v5808;

    // 0x1418c9c55: sub r9, rax
    r9 = t68;

    // 0x1418c9c62: mov r11, qword ptr [rbp - 0x88]
    r11 = v4488;

    // 0x1418c9c69: mov rdx, r11
    rdx = v5841;

    // 0x1418c9c6c: xor rdx, rdi
    rdx = t69;

    // 0x1418c9c6f: imul rdx, rdi
    rdx = t70;

    // 0x1418c9c73: mov rax, rdx
    rax = v5852;

    // 0x1418c9c76: shr rax, 0x3c
    rax = t71;

    // 0x1418c9c7a: mov rsi, rdx
    rsi = v5852;

    // 0x1418c9c7d: mov r8b, byte ptr [rbp - 0x78]
    r8 = t72;

    // 0x1418c9c81: mov ecx, r8d
    rcx = t73;

    // 0x1418c9c84: shr rsi, cl
    rsi = t74;

    // 0x1418c9c87: mov ecx, eax
    rcx = t75;

    // 0x1418c9c89: shr rsi, cl
    rsi = t76;

    // 0x1418c9c8c: xor rsi, rdx
    rsi = t77;

    // 0x1418c9c99: mov r14, r11
    r14 = v5841;

    // 0x1418c9c9c: xor r14, rdx
    r14 = t78;

    // 0x1418c9c9f: imul r14, rdx
    r14 = t79;

    // 0x1418c9ca3: mov rax, r14
    rax = v5907;

    // 0x1418c9ca6: shr rax, 0x3c
    rax = t80;

    // 0x1418c9caa: mov rbx, r14
    rbx = v5907;

    // 0x1418c9cad: mov ecx, r8d
    rcx = t81;

    // 0x1418c9cb0: shr rbx, cl
    rbx = t82;

    // 0x1418c9cb3: mov ecx, eax
    rcx = t83;

    // 0x1418c9cb5: shr rbx, cl
    rbx = t84;

    // 0x1418c9cb8: imul rsi, rdi
    rsi = t85;

    // 0x1418c9cbc: xor rbx, r14
    rbx = t86;

    // 0x1418c9cbf: imul rbx, rdx
    rbx = t87;

    // 0x1418c9cc3: xor rbx, rsi
    rbx = t88;

    // 0x1418c9cd0: mov rdi, r11
    rdi = v5841;

    // 0x1418c9cd3: xor rdi, rdx
    rdi = t89;

    // 0x1418c9cd6: imul rdi, rdx
    rdi = t90;

    // 0x1418c9cda: mov rax, rdi
    rax = v5975;

    // 0x1418c9cdd: shr rax, 0x3c
    rax = t91;

    // 0x1418c9ce1: mov r14, rdi
    r14 = v5975;

    // 0x1418c9ce4: mov ecx, r8d
    rcx = t92;

    // 0x1418c9ce7: shr r14, cl
    r14 = t93;

    // 0x1418c9cea: mov ecx, eax
    rcx = t94;

    // 0x1418c9cec: shr r14, cl
    r14 = t95;

    // 0x1418c9cf9: xor rax, rbx
    rax = t96;

    // 0x1418c9cfc: xor r14, rdi
    r14 = t97;

    // 0x1418c9cff: imul r14, rdx
    r14 = t98;

    // 0x1418c9d03: xor r14, rsi
    r14 = t99;

    // 0x1418c9d10: xor rcx, r14
    rcx = t100;

    // 0x1418c9d16: mov r13, qword ptr [rbp - 0x40]
    r13 = v4061;

    // 0x1418c9d28: or rcx, rax
    rcx = t101;

    // 0x1418c9d2b: sete bl
    rbx = t102;

    // 0x1418c9d38: mov rdi, r11
    rdi = v5841;

    // 0x1418c9d3b: xor rdi, rdx
    rdi = t103;

    // 0x1418c9d3e: imul rdi, rdx
    rdi = t104;

    // 0x1418c9d42: mov rax, rdi
    rax = v6094;

    // 0x1418c9d45: shr rax, 0x3c
    rax = t105;

    // 0x1418c9d49: mov r14, rdi
    r14 = v6094;

    // 0x1418c9d4c: mov ecx, r8d
    rcx = t106;

    // 0x1418c9d4f: shr r14, cl
    r14 = t107;

    // 0x1418c9d52: mov ecx, eax
    rcx = t108;

    // 0x1418c9d54: shr r14, cl
    r14 = t109;

    // 0x1418c9d57: xor r14, rdi
    r14 = t110;

    // 0x1418c9d5a: imul r14, rdx
    r14 = t111;

    // 0x1418c9d5e: and bl, r13b
    rbx = t112;

    // 0x1418c9d61: xor r14, rsi
    r14 = t113;

    // 0x1418c9d76: sete cl
    rcx = t114;

    // 0x1418c9d7e: mov r14, rcx
    r14 = v6170;

    // 0x1418c9d8f: xor r11, rdx
    r11 = t115;

    // 0x1418c9d92: imul r11, rdx
    r11 = t116;

    // 0x1418c9d96: mov rax, r11
    rax = v6199;

    // 0x1418c9d99: shr rax, 0x3c
    rax = t117;

    // 0x1418c9d9d: mov rdi, r11
    rdi = v6199;

    // 0x1418c9da0: mov ecx, r8d
    rcx = t118;

    // 0x1418c9da3: shr rdi, cl
    rdi = t119;

    // 0x1418c9da6: mov ecx, eax
    rcx = t120;

    // 0x1418c9da8: shr rdi, cl
    rdi = t121;

    // 0x1418c9dab: xor rdi, r11
    rdi = t122;

    // 0x1418c9dae: imul rdi, rdx
    rdi = t123;

    // 0x1418c9db2: xor rdi, rsi
    rdi = t124;

    // 0x1418c9dbc: mov rax, rdi
    rax = v6245;

    // 0x1418c9dbf: sub rax, r12
    rax = v6263;

    // 0x1418c9dc2: mov r11, qword ptr [rbp - 0x70]
    r11 = v5573;

    // 0x1418c9dc6: sub rax, r11
    rax = t125;

    // 0x1418c9dc9: sub rax, r10
    rax = t126;

    // 0x1418c9dcc: sub rax, r9
    rax = v6283;

    // 0x1418c9dd9: add rsi, rax
    rsi = t127;

    // 0x1418c9de6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2794;

    // 0x1418c9dea: mov rdi, rbx
    rdi = v6311;

    // 0x1418c9ded: xor rdi, rdx
    rdi = v6309;

    // 0x1418c9df4: mov rax, rdi
    rax = v6322;

    // 0x1418c9dfb: mov r15, rdi
    r15 = v6322;

    // 0x1418c9dfe: mov ecx, r8d
    rcx = t128;

    // 0x1418c9e06: shr r15, cl
    r15 = v6340;

    // 0x1418c9e09: mov r8, qword ptr [rbp - 0x20]
    r8 = v4613;

    // 0x1418c9e23: mov rax, r15
    rax = v6387;

    // 0x1418c9e26: sub rax, r12
    rax = v6405;

    // 0x1418c9e2c: sub rax, r10
    rax = t129;

    // 0x1418c9e33: sub rax, r9
    rax = v6423;

    // 0x1418c9e36: sub rax, rsi
    rax = v6435;

    // 0x1418c9e43: add rcx, rax
    rcx = t130;

    // 0x1418c9e46: add r12, qword ptr [rbp - 0xc8]
    r12 = v4419;

    // 0x1418c9e4d: add r12, qword ptr [rbp - 0x28]
    r12 = t131;

    // 0x1418c9e51: add r12, r9
    r12 = v6469;

    // 0x1418c9e54: add r12, rsi
    r12 = v6477;

    // 0x1418c9e61: add rax, r12
    rax = t132;

    // 0x1418c9e68: add rax, rcx
    rax = v6495;

    // 0x1418c9e6f: mov rax, qword ptr [rbp - 0x38]
    rax = v5254;

    // 0x1418c9e84: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3213;

    // 0x1418c9e88: mov rax, rcx
    rax = v6546;

    // 0x1418c9ea7: mov r9, qword ptr [rbp - 0x98]
    r9 = v4432;

    // 0x1418c9eae: imul r10, r9
    r10 = t133;

    // 0x1418c9ebc: imul r14, r9
    r14 = t134;

    // 0x1418c9ec0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4557;

    // 0x1418c9ec4: sub r9, rdx
    r9 = t135;

    // 0x1418c9eee: add rdx, rcx
    rdx = v6574;

    // 0x1418c9ef5: sub r10, rdx
    r10 = t136;

    // 0x1418c9f06: add r15, rdi
    r15 = v6640;

    // 0x1418c9f09: mov rdx, r15
    rdx = v6644;

    // 0x1418c9f0c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3673;

    // 0x1418c9f22: add rsi, r13
    rsi = v6664;

    // 0x1418c9f38: add rcx, rbx
    rcx = v6689;

    // 0x1418c9f3b: sub r9, rcx
    r9 = v6576;

    // 0x1418c9f3e: mov rcx, r9
    rcx = v6712;

    // 0x1418c9f41: mov r8, qword ptr [rbp - 0x90]
    r8 = v5541;

    // 0x1418c9f48: imul rcx, r8
    rcx = v6720;

    // 0x1418c9f53: add rcx, rbx
    rcx = v6724;

    // 0x1418c9f56: sub r10, rcx
    r10 = t137;

    // 0x1418c9f59: mov r12, r10
    r12 = v6747;

    // 0x1418c9f6a: add r10, qword ptr [rbp - 0x50]
    r10 = v2794;

    // 0x1418c9f6e: add r10, rdx
    r10 = v6656;

    // 0x1418c9f71: sub rdi, rdx
    rdi = v6640;

    // 0x1418c9f80: add rdx, rdi
    rdx = v6798;

    // 0x1418c9f83: sub r15, rdx
    r15 = v6644;

    // 0x1418c9f86: add r11, qword ptr [rbp - 8]
    r11 = v5225;

    // 0x1418c9f8e: mov rax, qword ptr [rbp - 0x30]
    rax = v5747;

    // 0x1418c9f92: sub rax, r11
    rax = t138;

    // 0x1418c9f9f: add rcx, rax
    rcx = t139;

    // 0x1418c9fa2: mov rdi, rcx
    rdi = v6860;

    // 0x1418c9fa5: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5673;

    // 0x1418c9fac: imul r12, rdx
    r12 = t140;

    // 0x1418c9fb7: mov rax, qword ptr [rbp - 0xa0]
    rax = v3851;

    // 0x1418c9fbe: or rax, r8
    rax = v6722;

    // 0x1418c9fc1: mov rcx, r8
    rcx = v6722;

    // 0x1418c9fc4: mov r8, qword ptr [rbp - 0x58]
    r8 = v6057;

    // 0x1418c9fc8: mov r12, qword ptr [rbp - 0x10]
    r12 = v6170;

    // 0x1418c9fcc: or r8, r12
    r8 = v6900;

    // 0x1418c9fcf: or r8, rdx
    r8 = v6870;

    // 0x1418c9fd2: or r8, rax
    r8 = t141;

    // 0x1418c9fd5: or rax, rdx
    rax = t142;

    // 0x1418c9fe4: imul rdi, rdx
    rdi = t143;

    // 0x1418c9fec: mov rax, rdx
    rax = v6870;

    // 0x1418c9fef: sub r13, rsi
    r13 = v6603;

    // 0x1418c9ffc: add rdx, r13
    rdx = v6981;

    // 0x1418c9fff: imul rdx, rcx
    rdx = v6983;

    // 0x1418ca017: imul r15, rax
    r15 = t144;

    // 0x1418ca022: or rax, rcx
    rax = t145;

    // 0x1418ca025: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3810;

    // 0x1418ca02c: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v3915;

    // 0x1418ca033: sub rbx, rcx
    rbx = t146;

    // 0x1418ca036: imul rbx, rax
    rbx = t147;

    // 0x1418ca044: mov rax, qword ptr [rbp - 0xc0]
    rax = v2807;

    // 0x1418ca06a: or rdx, qword ptr [rbp - 0x118]
    rdx = v4031;

    // 0x1418ca071: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2794;

    // 0x1418ca075: mov rax, qword ptr [rbp - 0x120]
    rax = v3987;

    // 0x1418ca07c: sub rax, rsi
    rax = v7113;

    // 0x1418ca07f: mov r15, qword ptr [rbp - 0x20]
    r15 = v6358;

    // 0x1418ca083: or r15, r12
    r15 = v6900;

    // 0x1418ca086: or rdx, r15
    rdx = v7104;

    // 0x1418ca089: imul rdx, rax
    rdx = v7115;

    // 0x1418ca08d: add rdx, rsi
    rdx = v7139;

    // 0x1418ca09e: mov rax, qword ptr [rbp - 0x130]
    rax = v3894;

    // 0x1418ca0a5: add rsi, rax
    rsi = v7157;

    // 0x1418ca0a8: add rax, qword ptr [rbp - 0x140]
    rax = t148;

    // 0x1418ca0b2: mov r12, rcx
    r12 = v7046;

    // 0x1418ca0b5: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3879;

    // 0x1418ca0bc: add rcx, r12
    rcx = v7183;

    // 0x1418ca0bf: sub rsi, rbx
    rsi = t149;

    // 0x1418ca0c2: sub rax, rbx
    rax = t150;

    // 0x1418ca0c5: add rcx, rbx
    rcx = t151;

    // 0x1418ca0c8: mov r12, qword ptr [rbp - 0x58]
    r12 = v6057;

    // 0x1418ca0d0: sub rax, rsi
    rax = v7203;

    // 0x1418ca0d3: add rcx, rsi
    rcx = v7211;

    // 0x1418ca0e0: add rsi, rcx
    rsi = t152;

    // 0x1418ca0e7: add rsi, rax
    rsi = v7243;

    // 0x1418ca0ea: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2673;

    // 0x1418ca0ee: mov rax, qword ptr [rbp - 0x40]
    rax = v6507;

    // 0x1418ca0f9: mov rax, qword ptr [rbp - 0x48]
    rax = v6611;

    // 0x1418ca0fd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v4633;

    // 0x1418ca107: sub r14, rax
    r14 = t153;

    // 0x1418ca10a: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v6689;

    // 0x1418ca111: add rax, rcx
    rax = v7289;

    // 0x1418ca114: sub rsi, rcx
    rsi = v7293;

    // 0x1418ca117: sub r14, rcx
    r14 = v7301;

    // 0x1418ca11a: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v6724;

    // 0x1418ca121: sub rsi, rbx
    rsi = t154;

    // 0x1418ca124: sub r14, rbx
    r14 = t155;

    // 0x1418ca127: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v6872;

    // 0x1418ca12e: add rbx, rcx
    rbx = t156;

    // 0x1418ca131: sub rsi, rcx
    rsi = t157;

    // 0x1418ca134: sub r14, rcx
    r14 = t158;

    // 0x1418ca137: add rax, rbx
    rax = t159;

    // 0x1418ca13a: sub r9, rbx
    r9 = t160;

    // 0x1418ca141: add rax, rsi
    rax = v7379;

    // 0x1418ca144: sub r14, rsi
    r14 = v7371;

    // 0x1418ca147: sub r9, rsi
    r9 = v7387;

    // 0x1418ca14f: add rax, r14
    rax = v7399;

    // 0x1418ca152: sub r9, r14
    r9 = v7415;

    // 0x1418ca155: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6358;

    // 0x1418ca15d: add r9, rax
    r9 = v7427;

    // 0x1418ca160: mov r14, qword ptr [rbp - 0x68]
    r14 = v2673;

    // 0x1418ca16f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3725;

    // 0x1418ca176: add rcx, qword ptr [rbp - 0x108]
    rcx = t161;

    // 0x1418ca17d: mov rax, qword ptr [rbp - 0x18]
    rax = v6923;

    // 0x1418ca181: mov rbx, qword ptr [rbp - 0x150]
    rbx = v3947;

    // 0x1418ca188: imul rax, rbx
    rax = t162;

    // 0x1418ca18c: sub rcx, rax
    rcx = t163;

    // 0x1418ca18f: mov rdx, r12
    rdx = v7219;

    // 0x1418ca196: sub rbx, rax
    rbx = t164;

    // 0x1418ca199: sub rbx, rcx
    rbx = v7513;

    // 0x1418ca19c: mov r9, rcx
    r9 = v7509;

    // 0x1418ca1ad: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2792;

    // 0x1418ca1be: add rax, rcx
    rax = t165;

    // 0x1418ca1c1: add rax, r9
    rax = v7555;

    // 0x1418ca1c4: add rax, rbx
    rax = v7563;

    // 0x1418ca1ce: mov rax, qword ptr [rbp - 0x28]
    rax = v6779;

    // 0x1418ca1d2: add rdi, rax
    rdi = v7590;

    // 0x1418ca1d5: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6941;

    // 0x1418ca1d9: mov r15, qword ptr [rbp - 0x78]
    r15 = v6798;

    // 0x1418ca1e1: add r10, r9
    r10 = v7604;

    // 0x1418ca1e4: sub rax, r9
    rax = v7590;

    // 0x1418ca1e7: sub rdi, r15
    rdi = v7592;

    // 0x1418ca1ea: sub rdi, rbx
    rdi = v7622;

    // 0x1418ca1ed: mov r9, rax
    r9 = v7614;

    // 0x1418ca1f4: mov rbx, rdx
    rbx = v7507;

    // 0x1418ca1f7: add r10, r9
    r10 = v7640;

    // 0x1418ca1fa: sub rdi, r9
    rdi = v7630;

    // 0x1418ca1fd: sub rax, r9
    rax = v7614;

    // 0x1418ca200: mov r15, qword ptr [rbp - 0x10]
    r15 = v6170;

    // 0x1418ca208: add r10, rdi
    r10 = v7672;

    // 0x1418ca20b: sub rax, rdi
    rax = v7662;

    // 0x1418ca20e: mov r9, rsi
    r9 = v7443;

    // 0x1418ca215: add rax, r10
    rax = v7676;

    // 0x1418ca21f: or r8, rsi
    r8 = v6916;

    // 0x1418ca222: imul r8, qword ptr [rbp - 0x158]
    r8 = t166;

    // 0x1418ca22a: add r8, rcx
    r8 = t167;

    // 0x1418ca234: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3022;

    // 0x1418ca248: mov r8, qword ptr [rbp - 0x110]
    r8 = v4501;

    // 0x1418ca24f: lea rcx, [r8 + rax]
    rcx = t168;

    // 0x1418ca253: add rcx, rdx
    rcx = t169;

    // 0x1418ca256: mov r10, qword ptr [rbp - 0x18]
    r10 = v6923;

    // 0x1418ca25a: imul r10, rcx
    r10 = t170;

    // 0x1418ca25e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7075;

    // 0x1418ca268: mov rdi, rdx
    rdi = v7749;

    // 0x1418ca26b: sub rsi, r10
    rsi = t171;

    // 0x1418ca278: add rdx, rsi
    rdx = t172;

    // 0x1418ca285: imul rsi, r8
    rsi = t173;

    // 0x1418ca289: add rsi, rdi
    rsi = t174;

    // 0x1418ca290: sub rsi, r10
    rsi = t175;

    // 0x1418ca293: sub rsi, rdx
    rsi = v7825;

    // 0x1418ca296: add rsi, rax
    rsi = t176;

    // 0x1418ca29c: sub rcx, r10
    rcx = t177;

    // 0x1418ca29f: add r11, r10
    r11 = t178;

    // 0x1418ca2a2: sub rcx, rdx
    rcx = v7857;

    // 0x1418ca2a5: add r11, rdx
    r11 = v7865;

    // 0x1418ca2ac: sub rcx, rsi
    rcx = v7873;

    // 0x1418ca2af: add r11, rsi
    r11 = v7881;

    // 0x1418ca2bc: add rax, r11
    rax = t179;

    // 0x1418ca2c3: add rax, rcx
    rax = v7911;

    // 0x1418ca2cd: mov rax, qword ptr [rbp - 0x88]
    rax = v6245;

    // 0x1418ca2d4: mov rdi, qword ptr [rbp - 8]
    rdi = v6829;

    // 0x1418ca2d8: sub rax, rdi
    rax = t180;

    // 0x1418ca2db: mov r8, qword ptr [rbp - 0x30]
    r8 = v6956;

    // 0x1418ca2df: sub rax, r8
    rax = t181;

    // 0x1418ca2e2: mov rcx, rax
    rcx = v7956;

    // 0x1418ca2ef: add rax, rcx
    rax = t182;

    // 0x1418ca2f6: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6387;

    // 0x1418ca2fd: sub rcx, r8
    rcx = t183;

    // 0x1418ca300: sub rcx, rax
    rcx = v7990;

    // 0x1418ca303: mov rsi, rcx
    rsi = v7998;

    // 0x1418ca310: add rcx, rsi
    rcx = t184;

    // 0x1418ca31a: add rdi, r8
    rdi = t185;

    // 0x1418ca31d: add rdi, rax
    rdi = v8026;

    // 0x1418ca32a: add rax, rdi
    rax = t186;

    // 0x1418ca331: add rax, rcx
    rax = v8044;

    // 0x1418ca33b: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7024;

    // 0x1418ca342: sub r13, rdi
    r13 = t187;

    // 0x1418ca34f: add rax, r13
    rax = t188;

    // 0x1418ca356: sub r13, rax
    r13 = v8077;

    // 0x1418ca363: add rcx, r13
    rcx = t189;

    // 0x1418ca36a: sub r13, rcx
    r13 = v8099;

    // 0x1418ca377: add rdx, r13
    rdx = t190;

    // 0x1418ca37e: mov rsi, qword ptr [rbp - 0x98]
    rsi = v6586;

    // 0x1418ca385: add rsi, qword ptr [rbp - 0xd0]
    rsi = v4458;

    // 0x1418ca38c: add rsi, qword ptr [rbp - 0x38]
    rsi = v8145;

    // 0x1418ca394: add rsi, rdi
    rsi = t191;

    // 0x1418ca397: add rsi, rax
    rsi = v8169;

    // 0x1418ca39a: add rsi, rcx
    rsi = v8177;

    // 0x1418ca39d: add rsi, rdx
    rsi = v8185;

    // 0x1418ca3aa: add rax, rsi
    rax = t192;

    // 0x1418ca3ad: add rax, qword ptr [rbp - 0x40]
    rax = t193;

    // 0x1418ca3b1: mov r12, r14
    r12 = v7457;

    // 0x1418ca3bb: pop rbp
    rbp = v2057;

    // 0x14047fef1: mov rsp, r12
    rsp = v8219;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7255;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7449;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7143;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7571;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7698;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7728;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7923;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047ff01: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t194;
    *(uint8_t*)0x7fff001fee4e = t195;
    *(uint8_t*)0x7fff001fee4d = t196;
    *(uint8_t*)0x7fff001fee4c = t197;
    *(uint8_t*)0x7fff001fee4b = t198;
    *(uint8_t*)0x7fff001fee4a = t199;
    *(uint8_t*)0x7fff001fee49 = t200;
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
    *(uint8_t*)0x7fff001fee77 = t201;
    *(uint8_t*)0x7fff001fee76 = t202;
    *(uint8_t*)0x7fff001fee75 = t203;
    *(uint8_t*)0x7fff001fee74 = t204;
    *(uint8_t*)0x7fff001fee73 = t205;
    *(uint8_t*)0x7fff001fee72 = t206;
    *(uint8_t*)0x7fff001fee71 = t207;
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
    *(uint8_t*)0x7fff001fee97 = t208;
    *(uint8_t*)0x7fff001fee96 = t209;
    *(uint8_t*)0x7fff001fee95 = t210;
    *(uint8_t*)0x7fff001fee94 = t211;
    *(uint8_t*)0x7fff001fee93 = t212;
    *(uint8_t*)0x7fff001fee92 = t213;
    *(uint8_t*)0x7fff001fee91 = t214;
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
    *(uint8_t*)0x7fff001feecf = t215;
    *(uint8_t*)0x7fff001feece = t216;
    *(uint8_t*)0x7fff001feecd = t217;
    *(uint8_t*)0x7fff001feecc = t218;
    *(uint8_t*)0x7fff001feecb = t219;
    *(uint8_t*)0x7fff001feeca = t220;
    *(uint8_t*)0x7fff001feec9 = t221;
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
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001fef2f = t229;
    *(uint8_t*)0x7fff001fef2e = t230;
    *(uint8_t*)0x7fff001fef2d = t231;
    *(uint8_t*)0x7fff001fef2c = t232;
    *(uint8_t*)0x7fff001fef2b = t233;
    *(uint8_t*)0x7fff001fef2a = t234;
    *(uint8_t*)0x7fff001fef29 = t235;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t236;
    *(uint8_t*)0x7fff001fef3e = t237;
    *(uint8_t*)0x7fff001fef3d = t238;
    *(uint8_t*)0x7fff001fef3c = t239;
    *(uint8_t*)0x7fff001fef3b = t240;
    *(uint8_t*)0x7fff001fef3a = t241;
    *(uint8_t*)0x7fff001fef39 = t242;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t243;
    *(uint8_t*)0x7fff001fef46 = t244;
    *(uint8_t*)0x7fff001fef45 = t245;
    *(uint8_t*)0x7fff001fef44 = t246;
    *(uint8_t*)0x7fff001fef43 = t247;
    *(uint8_t*)0x7fff001fef42 = t248;
    *(uint8_t*)0x7fff001fef41 = t249;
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
    *(uint8_t*)0x7fff001fef67 = t250;
    *(uint8_t*)0x7fff001fef66 = t251;
    *(uint8_t*)0x7fff001fef65 = t252;
    *(uint8_t*)0x7fff001fef64 = t253;
    *(uint8_t*)0x7fff001fef63 = t254;
    *(uint8_t*)0x7fff001fef62 = t255;
    *(uint8_t*)0x7fff001fef61 = t256;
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
    *(uint8_t*)0x7fff001fef97 = t257;
    *(uint8_t*)0x7fff001fef96 = t258;
    *(uint8_t*)0x7fff001fef95 = t259;
    *(uint8_t*)0x7fff001fef94 = t260;
    *(uint8_t*)0x7fff001fef93 = t261;
    *(uint8_t*)0x7fff001fef92 = t262;
    *(uint8_t*)0x7fff001fef91 = t263;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t264;
    *(uint8_t*)0x7fff001fef9e = t265;
    *(uint8_t*)0x7fff001fef9d = t266;
    *(uint8_t*)0x7fff001fef9c = t267;
    *(uint8_t*)0x7fff001fef9b = t268;
    *(uint8_t*)0x7fff001fef9a = t269;
    *(uint8_t*)0x7fff001fef99 = t270;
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
    *(uint8_t*)0x7fff001fefb7 = t271;
    *(uint8_t*)0x7fff001fefb6 = t272;
    *(uint8_t*)0x7fff001fefb5 = t273;
    *(uint8_t*)0x7fff001fefb4 = t274;
    *(uint8_t*)0x7fff001fefb3 = t275;
    *(uint8_t*)0x7fff001fefb2 = t276;
    *(uint8_t*)0x7fff001fefb1 = t277;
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

    // 0x1403ab1a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14221a5ff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14221a610: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1418c9211: push rbp
    *(uint8_t*)0x7fff001fee37 = t250;
    *(uint8_t*)0x7fff001fee36 = t251;
    *(uint8_t*)0x7fff001fee35 = t252;
    *(uint8_t*)0x7fff001fee34 = t253;
    *(uint8_t*)0x7fff001fee33 = t254;
    *(uint8_t*)0x7fff001fee32 = t255;
    *(uint8_t*)0x7fff001fee31 = t256;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1418c922c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x1418c92cf: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v2809;

    // 0x1418c92f7: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0x80;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xe0;
    *(uint8_t*)0x7fff001fed59 = 0x10;
    *(uint64_t*)0x7fff001fed58 = v3022;

    // 0x1418c9301: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1418c9312: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3061;

    // 0x1418c931d: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v2954;

    // 0x1418c937c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x38ed0f6f5654b2ed;

    // 0x1418c9389: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3213;

    // 0x1418c93a1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x21c852667a542ea0;

    // 0x1418c93a7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3254;

    // 0x1418c93be: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1418c93cf: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3324;

    // 0x1418c947a: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3440;

    // 0x1418c9498: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0xd920181c;

    // 0x1418c94df: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x50a0ce88c783714f;

    // 0x1418c94ef: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3673;

    // 0x1418c9500: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xa3;
    *(uint8_t*)0x7fff001fecd6 = 0x56;
    *(uint8_t*)0x7fff001fecd5 = 0x97;
    *(uint8_t*)0x7fff001fecd4 = 0x48;
    *(uint8_t*)0x7fff001fecd3 = 0x58;
    *(uint8_t*)0x7fff001fecd2 = 0x27;
    *(uint8_t*)0x7fff001fecd1 = 0x7;
    *(uint64_t*)0x7fff001fecd0 = v3695;

    // 0x1418c956c: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x83;
    *(uint8_t*)0x7fff001fed0e = 0x22;
    *(uint8_t*)0x7fff001fed0d = 0xd5;
    *(uint8_t*)0x7fff001fed0c = 0xc4;
    *(uint8_t*)0x7fff001fed0b = 0x70;
    *(uint8_t*)0x7fff001fed0a = 0xc6;
    *(uint8_t*)0x7fff001fed09 = 0xbf;
    *(uint64_t*)0x7fff001fed08 = v3810;

    // 0x1418c957e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t278;
    *(uint8_t*)0x7fff001fecf6 = t279;
    *(uint8_t*)0x7fff001fecf5 = t280;
    *(uint8_t*)0x7fff001fecf4 = t281;
    *(uint8_t*)0x7fff001fecf3 = t282;
    *(uint8_t*)0x7fff001fecf2 = t283;
    *(uint8_t*)0x7fff001fecf1 = t284;
    *(uint64_t*)0x7fff001fecf0 = v3832;

    // 0x1418c9588: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3851;

    // 0x1418c95a0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3879;

    // 0x1418c95aa: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x3d;
    *(uint8_t*)0x7fff001fed06 = 0x94;
    *(uint8_t*)0x7fff001fed05 = 0x39;
    *(uint8_t*)0x7fff001fed04 = 0x53;
    *(uint8_t*)0x7fff001fed03 = 0x16;
    *(uint8_t*)0x7fff001fed02 = 0xd0;
    *(uint8_t*)0x7fff001fed01 = 0x34;
    *(uint64_t*)0x7fff001fed00 = v3894;

    // 0x1418c95bb: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t285;
    *(uint8_t*)0x7fff001fed8e = t286;
    *(uint8_t*)0x7fff001fed8d = t287;
    *(uint8_t*)0x7fff001fed8c = t288;
    *(uint8_t*)0x7fff001fed8b = t289;
    *(uint8_t*)0x7fff001fed8a = t290;
    *(uint8_t*)0x7fff001fed89 = t291;
    *(uint64_t*)0x7fff001fed88 = v3915;

    // 0x1418c95c9: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x49;
    *(uint8_t*)0x7fff001fecee = 0xc8;
    *(uint8_t*)0x7fff001feced = 0x36;
    *(uint8_t*)0x7fff001fecec = 0x15;
    *(uint8_t*)0x7fff001feceb = 0x9d;
    *(uint8_t*)0x7fff001fecea = 0xe7;
    *(uint8_t*)0x7fff001fece9 = 0x47;
    *(uint64_t*)0x7fff001fece8 = v3725;

    // 0x1418c95d3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t292;
    *(uint8_t*)0x7fff001fece6 = t293;
    *(uint8_t*)0x7fff001fece5 = t294;
    *(uint8_t*)0x7fff001fece4 = t295;
    *(uint8_t*)0x7fff001fece3 = t296;
    *(uint8_t*)0x7fff001fece2 = t297;
    *(uint8_t*)0x7fff001fece1 = t298;
    *(uint64_t*)0x7fff001fece0 = v3947;

    // 0x1418c95e4: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t299;
    *(uint8_t*)0x7fff001fecde = t300;
    *(uint8_t*)0x7fff001fecdd = t301;
    *(uint8_t*)0x7fff001fecdc = t302;
    *(uint8_t*)0x7fff001fecdb = t303;
    *(uint8_t*)0x7fff001fecda = t304;
    *(uint8_t*)0x7fff001fecd9 = t305;
    *(uint64_t*)0x7fff001fecd8 = v3968;

    // 0x1418c95f2: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t306;
    *(uint8_t*)0x7fff001fed16 = t307;
    *(uint8_t*)0x7fff001fed15 = t308;
    *(uint8_t*)0x7fff001fed14 = t309;
    *(uint8_t*)0x7fff001fed13 = t310;
    *(uint8_t*)0x7fff001fed12 = t311;
    *(uint8_t*)0x7fff001fed11 = t312;
    *(uint64_t*)0x7fff001fed10 = v3987;

    // 0x1418c9613: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeeeccbee2da08527;

    // 0x1418c9619: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4031;

    // 0x1418c962c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xeeeccbee2da08528;

    // 0x1418c9632: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4061;

    // 0x1418c9646: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x7e;
    *(uint8_t*)0x7fff001fed76 = 0xb2;
    *(uint8_t*)0x7fff001fed75 = 0x9;
    *(uint8_t*)0x7fff001fed74 = 0xb;
    *(uint8_t*)0x7fff001fed73 = 0x26;
    *(uint8_t*)0x7fff001fed72 = 0xe0;
    *(uint8_t*)0x7fff001fed71 = 0x17;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x1418c970c: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v4182;

    // 0x1418c9765: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xdb;
    *(uint8_t*)0x7fff001fed6e = 0x42;
    *(uint8_t*)0x7fff001fed6d = 0x27;
    *(uint8_t*)0x7fff001fed6c = 0xf8;
    *(uint8_t*)0x7fff001fed6b = 0x9;
    *(uint8_t*)0x7fff001fed6a = 0x70;
    *(uint8_t*)0x7fff001fed69 = 0xca;
    *(uint64_t*)0x7fff001fed68 = v4419;

    // 0x1418c9770: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t313;
    *(uint8_t*)0x7fff001fed9e = t314;
    *(uint8_t*)0x7fff001fed9d = t315;
    *(uint8_t*)0x7fff001fed9c = t316;
    *(uint8_t*)0x7fff001fed9b = t317;
    *(uint8_t*)0x7fff001fed9a = t318;
    *(uint8_t*)0x7fff001fed99 = t319;
    *(uint64_t*)0x7fff001fed98 = v4432;

    // 0x1418c977b: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t320;
    *(uint8_t*)0x7fff001fee0e = t321;
    *(uint8_t*)0x7fff001fee0d = t322;
    *(uint8_t*)0x7fff001fee0c = t323;
    *(uint8_t*)0x7fff001fee0b = t324;
    *(uint8_t*)0x7fff001fee0a = t325;
    *(uint8_t*)0x7fff001fee09 = t326;
    *(uint64_t*)0x7fff001fee08 = v4445;

    // 0x1418c9786: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v4458;

    // 0x1418c978d: mov ecx, dword ptr [rax + 0xf8]
    *(bytes<0>*)<sym> = t327;

    // 0x1418c9793: mov r12d, dword ptr [rax + 0x120]
    *(bytes<0>*)<sym> = t328;

    // 0x1418c979a: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = t329;
    *(uint8_t*)0x7fff001fed2e = t330;
    *(uint8_t*)0x7fff001fed2d = t331;
    *(uint8_t*)0x7fff001fed2c = t332;
    *(uint8_t*)0x7fff001fed2b = t254;
    *(uint8_t*)0x7fff001fed2a = t255;
    *(uint8_t*)0x7fff001fed29 = t256;
    *(uint64_t*)0x7fff001fed28 = v4475;

    // 0x1418c97a8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t333;
    *(uint8_t*)0x7fff001fedae = t334;
    *(uint8_t*)0x7fff001fedad = t335;
    *(uint8_t*)0x7fff001fedac = t336;
    *(uint8_t*)0x7fff001fedab = t337;
    *(uint8_t*)0x7fff001fedaa = t338;
    *(uint8_t*)0x7fff001feda9 = t339;
    *(uint64_t*)0x7fff001feda8 = v4488;

    // 0x1418c97b6: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t340;
    *(uint8_t*)0x7fff001fed26 = t341;
    *(uint8_t*)0x7fff001fed25 = t342;
    *(uint8_t*)0x7fff001fed24 = t343;
    *(uint8_t*)0x7fff001fed23 = t344;
    *(uint8_t*)0x7fff001fed22 = t345;
    *(uint8_t*)0x7fff001fed21 = t346;
    *(uint64_t*)0x7fff001fed20 = v4501;

    // 0x1418c97ce: mov word ptr [rax + rdi], bx
    *(uint16_t*)0x7fff001fed78 = 0x181c;

    // 0x1418c97f0: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x918ddb5cf849345a;

    // 0x1418c9801: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4557;

    // 0x1418c9846: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4633;

    // 0x1418c9893: mov dword ptr [rdx + r9], ecx
    *(uint8_t*)0x7fff001fed7b = t240;
    *(uint8_t*)0x7fff001fed7a = t241;
    *(uint8_t*)0x7fff001fed79 = t242;
    *(uint32_t*)0x7fff001fed78 = v4471;

    // 0x1418c98ce: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4613;

    // 0x1418c98f3: mov qword ptr [rcx + r9], rdx
    *(uint8_t*)0x7fff001fed7f = 0x77;
    *(uint8_t*)0x7fff001fed7e = 0x25;
    *(uint8_t*)0x7fff001fed7d = 0x37;
    *(uint8_t*)0x7fff001fed7c = 0xfd;
    *(uint8_t*)0x7fff001fed7b = 0xbd;
    *(uint8_t*)0x7fff001fed7a = 0x5d;
    *(uint8_t*)0x7fff001fed79 = 0xad;
    *(uint64_t*)0x7fff001fed78 = v4803;

    // 0x1418c9a08: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v5101;

    // 0x1418c9a75: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v5225;

    // 0x1418c9a84: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v5254;

    // 0x1418c9ae4: mov ecx, esi
    *(bytes<0>*)<sym> = t347;

    // 0x1418c9b0f: mov ecx, esi
    *(bytes<0>*)<sym> = t348;

    // 0x1418c9b45: mov ecx, esi
    *(bytes<0>*)<sym> = t349;

    // 0x1418c9b74: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5541;

    // 0x1418c9bb8: mov ecx, esi
    *(bytes<0>*)<sym> = t350;

    // 0x1418c9bd4: cmp r14, rcx
    *(bytes<0>*)<sym> = t351;

    // 0x1418c9bdf: movzx ecx, r13b
    *(bytes<0>*)<sym> = t352;
    *(bytes<0>*)<sym> = t353;

    // 0x1418c9be3: and edx, ecx
    *(bytes<0>*)<sym> = t354;

    // 0x1418c9be8: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t355;
    *(uint8_t*)0x7fff001fed3e = t356;
    *(uint8_t*)0x7fff001fed3d = t357;
    *(uint8_t*)0x7fff001fed3c = t358;
    *(uint8_t*)0x7fff001fed3b = t359;
    *(uint8_t*)0x7fff001fed3a = t360;
    *(uint8_t*)0x7fff001fed39 = t361;
    *(uint64_t*)0x7fff001fed38 = v5673;

    // 0x1418c9c0f: mov ecx, esi
    *(bytes<0>*)<sym> = t362;

    // 0x1418c9c1e: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t363;
    *(uint8_t*)0x7fff001fee06 = t364;
    *(uint8_t*)0x7fff001fee05 = t365;
    *(uint8_t*)0x7fff001fee04 = t366;
    *(uint8_t*)0x7fff001fee03 = t367;
    *(uint8_t*)0x7fff001fee02 = t368;
    *(uint8_t*)0x7fff001fee01 = t369;
    *(uint64_t*)0x7fff001fee00 = v5747;

    // 0x1418c9c28: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v5573;

    // 0x1418c9c44: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t370;
    *(uint8_t*)0x7fff001fee0e = t371;
    *(uint8_t*)0x7fff001fee0d = t372;
    *(uint8_t*)0x7fff001fee0c = t373;
    *(uint8_t*)0x7fff001fee0b = t374;
    *(uint8_t*)0x7fff001fee0a = t375;
    *(uint8_t*)0x7fff001fee09 = t376;
    *(uint64_t*)0x7fff001fee08 = v5808;

    // 0x1418c9c81: mov ecx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x1418c9c87: mov ecx, eax
    *(bytes<0>*)<sym> = t378;

    // 0x1418c9cad: mov ecx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x1418c9cb3: mov ecx, eax
    *(bytes<0>*)<sym> = t379;

    // 0x1418c9ce4: mov ecx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x1418c9cea: mov ecx, eax
    *(bytes<0>*)<sym> = t380;

    // 0x1418c9d20: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6057;

    // 0x1418c9d4c: mov ecx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x1418c9d52: mov ecx, eax
    *(bytes<0>*)<sym> = t381;

    // 0x1418c9d6e: cmp r14, rax
    *(bytes<0>*)<sym> = t382;

    // 0x1418c9d81: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6170;

    // 0x1418c9da0: mov ecx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x1418c9da6: mov ecx, eax
    *(bytes<0>*)<sym> = t383;

    // 0x1418c9db5: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t384;
    *(uint8_t*)0x7fff001fedae = t385;
    *(uint8_t*)0x7fff001fedad = t386;
    *(uint8_t*)0x7fff001fedac = t387;
    *(uint8_t*)0x7fff001fedab = t388;
    *(uint8_t*)0x7fff001fedaa = t389;
    *(uint8_t*)0x7fff001feda9 = t390;
    *(uint64_t*)0x7fff001feda8 = v6245;

    // 0x1418c9dfe: mov ecx, r8d
    *(bytes<0>*)<sym> = t377;

    // 0x1418c9e10: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6358;

    // 0x1418c9e1f: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xd8;
    *(uint8_t*)0x7fff001fedb6 = 0xd3;
    *(uint8_t*)0x7fff001fedb5 = 0x56;
    *(uint8_t*)0x7fff001fedb4 = 0x26;
    *(uint8_t*)0x7fff001fedb3 = 0xe4;
    *(uint8_t*)0x7fff001fedb2 = 0xec;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v6387;

    // 0x1418c9e6b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t391;
    *(uint8_t*)0x7fff001fedf6 = t392;
    *(uint8_t*)0x7fff001fedf5 = t393;
    *(uint8_t*)0x7fff001fedf4 = t394;
    *(uint8_t*)0x7fff001fedf3 = t395;
    *(uint8_t*)0x7fff001fedf2 = t396;
    *(uint8_t*)0x7fff001fedf1 = t397;
    *(uint64_t*)0x7fff001fedf0 = v6507;

    // 0x1418c9ed5: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6586;

    // 0x1418c9ef1: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v6611;

    // 0x1418c9f29: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6674;

    // 0x1418c9f31: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6689;

    // 0x1418c9f4c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t398;
    *(uint8_t*)0x7fff001fed46 = t399;
    *(uint8_t*)0x7fff001fed45 = t400;
    *(uint8_t*)0x7fff001fed44 = t401;
    *(uint8_t*)0x7fff001fed43 = t402;
    *(uint8_t*)0x7fff001fed42 = t403;
    *(uint8_t*)0x7fff001fed41 = t404;
    *(uint64_t*)0x7fff001fed40 = v6724;

    // 0x1418c9f74: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6779;

    // 0x1418c9f7c: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6798;

    // 0x1418c9f8a: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = 0x2a;
    *(uint8_t*)0x7fff001fee2e = 0x38;
    *(uint8_t*)0x7fff001fee2d = 0x4c;
    *(uint8_t*)0x7fff001fee2c = 0x7a;
    *(uint8_t*)0x7fff001fee2b = 0xf9;
    *(uint8_t*)0x7fff001fee2a = 0xd0;
    *(uint8_t*)0x7fff001fee29 = 0x13;
    *(uint64_t*)0x7fff001fee28 = v6829;

    // 0x1418c9fb0: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t405;
    *(uint8_t*)0x7fff001fed56 = t406;
    *(uint8_t*)0x7fff001fed55 = t407;
    *(uint8_t*)0x7fff001fed54 = t408;
    *(uint8_t*)0x7fff001fed53 = t409;
    *(uint8_t*)0x7fff001fed52 = t410;
    *(uint8_t*)0x7fff001fed51 = t411;
    *(uint64_t*)0x7fff001fed50 = v6872;

    // 0x1418c9fd8: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t412;
    *(uint8_t*)0x7fff001fee1e = t413;
    *(uint8_t*)0x7fff001fee1d = t414;
    *(uint8_t*)0x7fff001fee1c = t415;
    *(uint8_t*)0x7fff001fee1b = t416;
    *(uint8_t*)0x7fff001fee1a = t417;
    *(uint8_t*)0x7fff001fee19 = t418;
    *(uint64_t*)0x7fff001fee18 = v6923;

    // 0x1418c9fe0: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6941;

    // 0x1418c9fe8: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t419;
    *(uint8_t*)0x7fff001fee06 = t420;
    *(uint8_t*)0x7fff001fee05 = t421;
    *(uint8_t*)0x7fff001fee04 = t422;
    *(uint8_t*)0x7fff001fee03 = t423;
    *(uint8_t*)0x7fff001fee02 = t424;
    *(uint8_t*)0x7fff001fee01 = t425;
    *(uint64_t*)0x7fff001fee00 = v6956;

    // 0x1418ca003: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xc2;
    *(uint8_t*)0x7fff001fedd6 = 0xb2;
    *(uint8_t*)0x7fff001fedd5 = 0x75;
    *(uint8_t*)0x7fff001fedd4 = 0xdc;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x11;
    *(uint8_t*)0x7fff001fedd1 = 0xbe;
    *(uint64_t*)0x7fff001fedd0 = v6991;

    // 0x1418ca01b: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t426;
    *(uint8_t*)0x7fff001fed96 = t427;
    *(uint8_t*)0x7fff001fed95 = t428;
    *(uint8_t*)0x7fff001fed94 = t429;
    *(uint8_t*)0x7fff001fed93 = t430;
    *(uint8_t*)0x7fff001fed92 = t431;
    *(uint8_t*)0x7fff001fed91 = t432;
    *(uint64_t*)0x7fff001fed90 = v7024;

    // 0x1418ca05b: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xaf;
    *(uint8_t*)0x7fff001fed8e = 0xe7;
    *(uint8_t*)0x7fff001fed8d = 0x55;
    *(uint8_t*)0x7fff001fed8c = 0x74;
    *(uint8_t*)0x7fff001fed8b = 0x97;
    *(uint8_t*)0x7fff001fed8a = 0xad;
    *(uint8_t*)0x7fff001fed89 = 0xda;
    *(uint64_t*)0x7fff001fed88 = v7075;

    // 0x1418ca0f2: mov qword ptr [rcx], rax
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v7265;

    // 0x1418ca0f5: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t440;
    *(uint8_t*)0x7fff001fee4e = t441;
    *(uint8_t*)0x7fff001fee4d = t442;
    *(uint8_t*)0x7fff001fee4c = t443;
    *(uint8_t*)0x7fff001fee4b = t444;
    *(uint8_t*)0x7fff001fee4a = t445;
    *(uint8_t*)0x7fff001fee49 = t446;
    *(uint64_t*)0x7fff001fee48 = v7255;

    // 0x1418ca164: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t447;
    *(uint8_t*)0x7fff001fee76 = t448;
    *(uint8_t*)0x7fff001fee75 = t449;
    *(uint8_t*)0x7fff001fee74 = t450;
    *(uint8_t*)0x7fff001fee73 = t451;
    *(uint8_t*)0x7fff001fee72 = t452;
    *(uint8_t*)0x7fff001fee71 = t453;
    *(uint64_t*)0x7fff001fee70 = v7449;

    // 0x1418ca168: mov qword ptr [r14 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
    *(uint64_t*)0x7fff001feec8 = v7143;

    // 0x1418ca1c7: mov qword ptr [r14 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v7571;

    // 0x1418ca218: mov qword ptr [r14 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7698;

    // 0x1418ca22d: mov qword ptr [r14 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t468;
    *(uint8_t*)0x7fff001fef96 = t469;
    *(uint8_t*)0x7fff001fef95 = t470;
    *(uint8_t*)0x7fff001fef94 = t471;
    *(uint8_t*)0x7fff001fef93 = t472;
    *(uint8_t*)0x7fff001fef92 = t473;
    *(uint8_t*)0x7fff001fef91 = t474;
    *(uint64_t*)0x7fff001fef90 = v7728;

    // 0x1418ca2c6: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t475;
    *(uint8_t*)0x7fff001fefb6 = t476;
    *(uint8_t*)0x7fff001fefb5 = t477;
    *(uint8_t*)0x7fff001fefb4 = t478;
    *(uint8_t*)0x7fff001fefb3 = t479;
    *(uint8_t*)0x7fff001fefb2 = t480;
    *(uint8_t*)0x7fff001fefb1 = t481;
    *(uint64_t*)0x7fff001fefb0 = v7923;

    // 0x1418ca334: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t482;
    *(uint8_t*)0x7fff001fefde = t483;
    *(uint8_t*)0x7fff001fefdd = t484;
    *(uint8_t*)0x7fff001fefdc = t485;
    *(uint8_t*)0x7fff001fefdb = t486;
    *(uint8_t*)0x7fff001fefda = t487;
    *(uint8_t*)0x7fff001fefd9 = t488;
    *(uint64_t*)0x7fff001fefd8 = v8056;

    // 0x14047fef4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xfe;
    *(uint64_t*)0x7fff001fee38 = 0x14047fef9;

    // 0x14047ff01: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xff;
    *(uint64_t*)0x7fff001feff8 = 0x14047ff05;

    // 0x163a: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
