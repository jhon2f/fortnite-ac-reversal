# Devirtualized pseudocode — chain driver_1403a8f46

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a8f46` |
| seed | `0x5e59c795e7fd43c0` |
| insns_emulated | `4000` |
| expected_insns | `902` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2509a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2356 |
| raw mem_writes | 5479 |
| stmts after lifting | 5219 |
| constant-only writes before fold | 3193 |
| constant-only writes after fold  | 3193 |
| byte-stores coalesced | 290 |
| stmts killed by DCE | 2458 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.23 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2509c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4105)
    t2 = (v5252 ^ v5248)
    t3 = (v5254 * v5248)
    t4 = (v5265 >> 0x3c)
    t5 = (v5274 >> 0x20)
    t6 = (v5276 >> (zext<64>(extract<7:0>(v5267)) & 0x3f))
    t7 = (v5283 ^ v5261)
    t8 = (v5300 * v5248)
    t9 = (v5313 ^ v5311)
   t10 = (v5315 * v5311)
   t11 = (v5326 >> 0x3c)
   t12 = (v5335 >> 0x20)
   t13 = (v5337 >> (zext<64>(extract<7:0>(v5328)) & 0x3f))
   t14 = (v5344 ^ v5322)
   t15 = (v5351 * v5311)
   t16 = (v5358 ^ v5307)
   t17 = concat(0x0, ((v5388 == 1) ? 0x1 : 0x0))
   t18 = (v5394 ^ v5392)
   t19 = (v5396 * v5392)
   t20 = (v5407 >> 0x3c)
   t21 = (v5416 >> 0x20)
   t22 = (v5418 >> (zext<64>(extract<7:0>(v5409)) & 0x3f))
   t23 = (v5425 ^ v5403)
   t24 = (v5432 * v5392)
   t25 = (v5439 ^ v5307)
   t26 = concat(0x0, ((v5472 == 1) ? 0x1 : 0x0))
   t27 = (v5495 ^ v5493)
   t28 = (v5497 * v5493)
   t29 = (v5508 >> 0x3c)
   t30 = (v5517 >> 0x20)
   t31 = (v5519 >> (zext<64>(extract<7:0>(v5510)) & 0x3f))
   t32 = (v5526 ^ v5504)
   t33 = (v5550 * v5493)
   t34 = (v5557 ^ v5307)
   t35 = concat(0x0, ((v5583 == 1) ? 0x1 : 0x0))
   t36 = (v5250 ^ v5587)
   t37 = (v5589 * v5587)
   t38 = (v5600 >> 0x3c)
   t39 = (v5609 >> 0x20)
   t40 = (v5611 >> (zext<64>(extract<7:0>(v5602)) & 0x3f))
   t41 = zext<?>(v5625)
   t42 = (v5618 ^ v5596)
   t43 = (v5640 * v5587)
   t44 = (v5647 ^ v5307)
   t45 = (v5658 - v4263)
   t46 = (v5702 + v5694)
   t47 = (v5973 - v5975)
   t48 = (v6029 + v5975)
   t49 = (v6080 & v6092)
   t50 = (v6069 >> 0x21)
   t51 = zext<?>(v6124)
   t52 = zext<?>(v6140)
   t53 = zext<?>(v6164)
   t54 = (v6165 << 0x21)
   t55 = (v6187 - v6180)
   t56 = (v6197 + v6180)
   t57 = (v6636 + v5651)
   t58 = zext<?>(v6899)
   t59 = zext<?>(v6902)
   t60 = (v6644 >> 0x20)
   t61 = zext<?>(v6940)
   t62 = concat(extract<63:8>(v7045), 0xb0)
   t63 = concat(extract<63:8>(v7885), 0x1)
   t64 = concat(extract<63:8>(v7885), 0x0)
   t65 = (v9281 ^ v9279)
   t66 = (v9285 * v9279)
   t67 = (v9296 >> 0x3c)
   t68 = (v9305 >> 0x20)
   t69 = (v9307 >> (zext<64>(extract<7:0>(v9298)) & 0x3f))
   t70 = (v9314 ^ v9292)
   t71 = (v9332 ^ v9330)
   t72 = (v9334 * v9330)
   t73 = (v9345 >> 0x3c)
   t74 = (v9354 >> 0x20)
   t75 = (v9356 >> (zext<64>(extract<7:0>(v9347)) & 0x3f))
   t76 = (v9328 * v9279)
   t77 = (v9363 ^ v9341)
   t78 = (v9374 * v9330)
   t79 = (v9381 ^ v9370)
   t80 = (v9394 ^ v9392)
   t81 = (v9407 * v9392)
   t82 = (v9418 >> 0x3c)
   t83 = (v9427 >> 0x20)
   t84 = (v9429 >> (zext<64>(extract<7:0>(v9420)) & 0x3f))
   t85 = (v9443 ^ v9385)
   t86 = (v9436 ^ v9414)
   t87 = (v9452 * v9392)
   t88 = (v9459 ^ v9370)
   t89 = (v9481 ^ v9463)
   t90 = (v9483 | v9445)
   t91 = (v9499 ^ v9497)
   t92 = (v9501 * v9497)
   t93 = (v9512 >> 0x3c)
   t94 = (v9521 >> 0x20)
   t95 = (v9523 >> (zext<64>(extract<7:0>(v9514)) & 0x3f))
   t96 = (v9530 ^ v9508)
   t97 = (v9537 * v9497)
   t98 = (v9544 ^ v9370)
   t99 = (v9555 ^ v9548)
  t100 = (v9557 | v9490)
  t101 = concat(0x0, ((v9591 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v9604)
  t103 = (v9636 | v9623)
  t104 = (v9710 * v9692)
  t105 = (v9716 + v9712)
  t106 = (v9728 * v9692)
  t107 = (v9734 + v9730)
  t108 = (v13036 ^ v13032)
  t109 = (v13038 * v13032)
  t110 = (v13049 >> 0x3c)
  t111 = (v13058 >> 0x20)
  t112 = (v13060 >> (zext<64>(extract<7:0>(v13051)) & 0x3f))
  t113 = (v13067 ^ v13045)
  t114 = (v13081 * v13032)
  t115 = (v13094 ^ v13092)
  t116 = (v13096 * v13092)
  t117 = (v13107 >> 0x3c)
  t118 = (v13116 >> 0x20)
  t119 = (v13118 >> (zext<64>(extract<7:0>(v13109)) & 0x3f))
  t120 = (v13125 ^ v13103)
  t121 = (v13132 * v13092)
  t122 = (v13139 ^ v13088)
  t123 = (v13150 ^ v13143)
  t124 = (v13161 ^ v13159)
  t125 = (v13163 * v13159)
  t126 = (v13174 >> 0x3c)
  t127 = (v13183 >> 0x20)
  t128 = (v13185 >> (zext<64>(extract<7:0>(v13176)) & 0x3f))
  t129 = (v13192 ^ v13170)
  t130 = (v13199 * v13159)
  t131 = (v13206 ^ v13088)
  t132 = (v13219 ^ v13217)
  t133 = (v13221 * v13217)
  t134 = (v13232 >> 0x3c)
  t135 = (v13241 >> 0x20)
  t136 = (v13243 >> (zext<64>(extract<7:0>(v13234)) & 0x3f))
  t137 = (v13257 ^ v13210)
  t138 = (v13259 | v13152)
  t139 = (v13250 ^ v13228)
  t140 = (v13273 * v13217)
  t141 = (v13280 ^ v13088)
  t142 = (v13291 ^ v13284)
  t143 = (v13293 | v13266)
  t144 = concat(0x0, ((v13365 == 1) ? 0x1 : 0x0))
  t145 = (v13371 ^ v13369)
  t146 = (v13373 * v13369)
  t147 = (v13384 >> 0x3c)
  t148 = (v13393 >> 0x20)
  t149 = (v13395 >> (zext<64>(extract<7:0>(v13386)) & 0x3f))
  t150 = (v13402 ^ v13380)
  t151 = (v13409 * v13369)
  t152 = (v13416 ^ v13088)
  t153 = (v13420 - v13427)
  t154 = (v13443 + v13435)
  t155 = zext<?>(v13453)
  t156 = (v13445 * v13454)
  t157 = (v13461 + v13427)
  t158 = (v13588 - v13467)
  t159 = (v13566 - v13467)
  t160 = (v13604 - v13600)
  t161 = (v13622 ^ v13620)
  t162 = (v13624 * v13620)
  t163 = (v13635 >> 0x3c)
  t164 = (v13644 >> 0x20)
  t165 = (v13646 >> (zext<64>(extract<7:0>(v13637)) & 0x3f))
  t166 = (v13660 + v13612)
  t167 = (v13653 ^ v13631)
  t168 = (v13670 * v13620)
  t169 = (v13677 ^ v9370)
  t170 = (v13703 + v13467)
  t171 = (v13681 - v13467)
  t172 = (v13713 - v13600)
  t173 = (v13737 - v13705)
  t174 = (v13705 + v10223)
  t175 = (v13747 + v13757)
  t176 = (v13729 - v13757)
  t177 = (v13777 + v13769)
  t178 = (v13779 * v13787)
  t179 = (v13789 + v13761)
  t180 = (v13973 | v13598)
  t181 = (v13977 * v13984)
  t182 = (v13935 + v13992)
  t183 = (v13945 - v13992)
  t184 = (v13984 - v13992)
  t185 = (v13996 + v14020)
  t186 = (v14113 | v13966)
  t187 = (v14140 | v13893)
  t188 = (v14142 | v14149)
  t189 = (v14169 | v14133)
  t190 = -(v14215)
  t191 = (v14227 * v14046)
  t192 = (v14235 + v14219)
  t193 = (v14258 * v9692)
  t194 = (v14264 + v14260)
  t195 = (v14266 * v10249)
  t196 = (v14347 | v14046)
  t197 = (v14354 | v13966)
  t198 = (v14361 * v14379)
  t199 = (v14401 + v14387)
  t200 = (v14437 | v14428)
  t201 = (v14462 * v14464)
  t202 = (v14464 - v14455)
  t203 = (v14470 + v14502)
  t204 = (v14451 * v14504)
  t205 = zext<?>(v14533)
  t206 = zext<?>(v14541)
  t207 = (v14502 - v14512)
  t208 = (v14584 - v14489)
  t209 = (v14466 + v14586)
  t210 = zext<?>(v14628)
  t211 = (v14643 >> 0x1c)
  t212 = zext<?>(v14670)
  t213 = zext<?>(v14673)
  t214 = concat(0x0, (((~(v14690) & ~(v14694)) == 1) ? 0x1 : 0x0))
  t215 = concat(0x0, (((~(v14707) & ~(v14711)) == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v14732)
  t217 = zext<?>(v14743)
  t218 = zext<?>(v14751)
  t219 = zext<?>(v14760)
  t220 = zext<?>(v14769)
  t221 = (v14761 << 0x1c)
  t222 = (v14791 >> 0x38)
  t223 = concat(0x0, extract<7:0>(v14793))
  t224 = zext<?>(v14872)
  t225 = concat(extract<63:8>(v14873), ((v14886 == 1) ? 0x1 : 0x0))
  t226 = concat(0x0, ((((~(v14690) & ~(v14694)) == 1) ? 0x1 : 0x0) & ((v14886 == 1) ? 0x1 : 0x0)))
  t227 = concat(0x0, (((((~(v14690) & ~(v14694)) == 1) ? 0x1 : 0x0) & ((v14886 == 1) ? 0x1 : 0x0)) | (((~(v14852) & ~(v14856)) == 1) ? 0x1 : 0x0)))
  t228 = concat(extract<63:8>(v14966), (((~(v14906) & ~(v14910)) == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v14981)
  t230 = zext<?>(v14990)
  t231 = concat(extract<63:8>(v14991), ((v15004 == 1) ? 0x1 : 0x0))
  t232 = concat(0x0, ((((~(v14707) & ~(v14711)) == 1) ? 0x1 : 0x0) & ((v15004 == 1) ? 0x1 : 0x0)))
  t233 = concat(0x0, (((((~(v14707) & ~(v14711)) == 1) ? 0x1 : 0x0) & ((v15004 == 1) ? 0x1 : 0x0)) | (((~(v14906) & ~(v14910)) == 1) ? 0x1 : 0x0)))
  t234 = concat(0x0, ((((((~(v14707) & ~(v14711)) == 1) ? 0x1 : 0x0) & ((v15004 == 1) ? 0x1 : 0x0)) | (((~(v14906) & ~(v14910)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14793)))
  t235 = zext<?>(v15030)
  t236 = concat(extract<63:16>(v15031), (zext<16>(((((((~(v14707) & ~(v14711)) == 1) ? 0x1 : 0x0) & ((v15004 == 1) ? 0x1 : 0x0)) | (((~(v14906) & ~(v14910)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14793))) * 0xff))
  t237 = concat(0x0, v14808)
  t238 = concat(0x0, (v14808 + (((((~(v14690) & ~(v14694)) == 1) ? 0x1 : 0x0) & ((v14886 == 1) ? 0x1 : 0x0)) | (((~(v14852) & ~(v14856)) == 1) ? 0x1 : 0x0))))
  t239 = (v15053 & v14784)
  t240 = concat(0x0, ((v14808 + (((((~(v14690) & ~(v14694)) == 1) ? 0x1 : 0x0) & ((v14886 == 1) ? 0x1 : 0x0)) | (((~(v14852) & ~(v14856)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v14707) & ~(v14711)) == 1) ? 0x1 : 0x0) & ((v15004 == 1) ? 0x1 : 0x0)) | (((~(v14906) & ~(v14910)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14793))) * 0xff))))
  t241 = zext<?>(v15071)
  t242 = (v15072 << 0x38)
  t243 = (v15055 + v15074)
  t244 = (v14586 - v15089)
  t245 = (v15091 + v15081)
  t246 = (v14576 + v14470)
  t247 = (v15115 + v14455)
  t248 = (v15107 - v15089)
  t249 = (v15117 + v15089)
  t250 = (v15125 - v15143)
  t251 = (v15133 + v15143)
  t252 = (v15165 + v15163)
  t253 = (v15147 * v15175)
  t254 = (v15167 + v15177)
  t255 = (v15304 * v15306)
  t256 = (v15312 - v15308)
  t257 = (v15328 + v15320)
  t258 = (v15296 - v15308)
  t259 = (v15346 + v15308)
  t260 = (v15354 - v15372)
  t261 = (v15362 + v15372)
  t262 = (v15376 * v15392)
  t263 = (v15384 + v15394)
  t264 = (v15430 * v15438)
  t265 = (v15472 * v15438)
  t266 = (v15520 & v15516)
  t267 = (0xffffffffffffff58 + v15518)
  t268 = (v15529 & v15516)
  t269 = (v15552 * v15542)
  t270 = (v15518 >> 0x28)
  t271 = zext<?>(v15580)
  t272 = (v15581 << 0x28)
  t273 = (v15596 + v15589)
  t274 = (v15604 - v15559)
  t275 = (v15632 - v15563)
  t276 = (v15624 + v15620)
  t277 = (v15634 - v15620)
  t278 = (v15650 * v15392)
  t279 = (v15658 + v15642)
  t280 = (v15758 * v15724)
  t281 = (v15742 - v15760)
  t282 = (v15724 - v15760)
  t283 = (v15772 - v15788)
  t284 = (v15780 + v15788)
  t285 = (v15810 + v15802)
  t286 = (v15794 * v15175)
  t287 = (v15812 + v15820)
  t288 = zext<?>(v15945)
  t289 = zext<?>(v15954)
  t290 = zext<?>(v15975)
  t291 = (v16255 * v13465)
  t292 = (v16245 - v16263)
  t293 = (v16275 + v16267)
  t294 = (v16267 - v16285)
  t295 = (v16297 + v16289)
  t296 = (v16319 + v16311)
  t297 = (v16311 - v16329)
  t298 = (v16341 + v16333)
  t299 = (v16343 * v15175)
  t300 = (v16363 + v16263)
  t301 = (v16371 + v16285)
  t302 = (v16387 + v16329)
  t303 = (v16395 + v16351)
  t304 = (v16403 + v16196)
  t305 = (v16411 + v13793)
  t306 = (v16593 * v16591)
  t307 = (v16599 >> 0x20)
  t308 = (v16608 >> 0x3c)
  t309 = (v16601 >> (zext<64>(extract<7:0>(v16610)) & 0x3f))
  t310 = (v16617 ^ v16595)
  t311 = (v16626 * v16591)
  t312 = (v16633 ^ v16587)
  t313 = (v16589 << 0x30)
  t314 = (v16644 | v16483)
  t315 = (v16658 * v16637)
  t316 = -(v16660)
  t317 = (v16676 * v16637)
  t318 = (v16682 ^ v16587)
  t319 = (v16684 ^ v16678)
  t320 = (v16698 * v16637)
  t321 = (v16704 - v16700)
  t322 = extract<63:56>(v2048)
  t323 = extract<55:48>(v2048)
  t324 = extract<47:40>(v2048)
  t325 = extract<39:32>(v2048)
  t326 = extract<31:24>(v2048)
  t327 = extract<23:16>(v2048)
  t328 = extract<15:8>(v2048)
  t329 = extract<63:56>(v2050)
  t330 = extract<55:48>(v2050)
  t331 = extract<47:40>(v2050)
  t332 = extract<39:32>(v2050)
  t333 = extract<31:24>(v2050)
  t334 = extract<23:16>(v2050)
  t335 = extract<15:8>(v2050)
  t336 = extract<63:56>(v2054)
  t337 = extract<55:48>(v2054)
  t338 = extract<47:40>(v2054)
  t339 = extract<39:32>(v2054)
  t340 = extract<31:24>(v2054)
  t341 = extract<23:16>(v2054)
  t342 = extract<15:8>(v2054)
  t343 = extract<63:56>(v2058)
  t344 = extract<55:48>(v2058)
  t345 = extract<47:40>(v2058)
  t346 = extract<39:32>(v2058)
  t347 = extract<31:24>(v2058)
  t348 = extract<23:16>(v2058)
  t349 = extract<15:8>(v2058)
  t350 = extract<63:56>(v2056)
  t351 = extract<55:48>(v2056)
  t352 = extract<47:40>(v2056)
  t353 = extract<39:32>(v2056)
  t354 = extract<31:24>(v2056)
  t355 = extract<23:16>(v2056)
  t356 = extract<15:8>(v2056)
  t357 = extract<63:56>(v2051)
  t358 = extract<55:48>(v2051)
  t359 = extract<47:40>(v2051)
  t360 = extract<39:32>(v2051)
  t361 = extract<31:24>(v2051)
  t362 = extract<23:16>(v2051)
  t363 = extract<15:8>(v2051)
  t364 = extract<63:56>(v2053)
  t365 = extract<55:48>(v2053)
  t366 = extract<47:40>(v2053)
  t367 = extract<39:32>(v2053)
  t368 = extract<31:24>(v2053)
  t369 = extract<23:16>(v2053)
  t370 = extract<15:8>(v2053)
  t371 = extract<63:56>(v2055)
  t372 = extract<55:48>(v2055)
  t373 = extract<47:40>(v2055)
  t374 = extract<39:32>(v2055)
  t375 = extract<31:24>(v2055)
  t376 = extract<23:16>(v2055)
  t377 = extract<15:8>(v2055)
  t378 = extract<63:56>(v2057)
  t379 = extract<55:48>(v2057)
  t380 = extract<47:40>(v2057)
  t381 = extract<39:32>(v2057)
  t382 = extract<31:24>(v2057)
  t383 = extract<23:16>(v2057)
  t384 = extract<15:8>(v2057)
  t385 = extract<63:56>(v2403)
  t386 = extract<55:48>(v2403)
  t387 = extract<47:40>(v2403)
  t388 = extract<39:32>(v2403)
  t389 = extract<31:24>(v2403)
  t390 = extract<23:16>(v2403)
  t391 = extract<15:8>(v2403)
  t392 = extract<63:56>(v2059)
  t393 = extract<55:48>(v2059)
  t394 = extract<47:40>(v2059)
  t395 = extract<39:32>(v2059)
  t396 = extract<31:24>(v2059)
  t397 = extract<23:16>(v2059)
  t398 = extract<15:8>(v2059)
  t399 = extract<63:56>(v2049)
  t400 = extract<55:48>(v2049)
  t401 = extract<47:40>(v2049)
  t402 = extract<39:32>(v2049)
  t403 = extract<31:24>(v2049)
  t404 = extract<23:16>(v2049)
  t405 = extract<15:8>(v2049)
  t406 = extract<63:56>(v4066)
  t407 = extract<55:48>(v4066)
  t408 = extract<47:40>(v4066)
  t409 = extract<39:32>(v4066)
  t410 = extract<31:24>(v4066)
  t411 = extract<23:16>(v4066)
  t412 = extract<15:8>(v4066)
  t413 = extract<63:56>(v4079)
  t414 = extract<55:48>(v4079)
  t415 = extract<47:40>(v4079)
  t416 = extract<39:32>(v4079)
  t417 = extract<31:24>(v4079)
  t418 = extract<23:16>(v4079)
  t419 = extract<15:8>(v4079)
  t420 = extract<63:56>(v4092)
  t421 = extract<55:48>(v4092)
  t422 = extract<47:40>(v4092)
  t423 = extract<39:32>(v4092)
  t424 = extract<31:24>(v4092)
  t425 = extract<23:16>(v4092)
  t426 = extract<15:8>(v4092)
  t427 = extract<31:0>(v2053)
  t428 = extract<63:56>(v4106)
  t429 = extract<55:48>(v4106)
  t430 = extract<47:40>(v4106)
  t431 = extract<39:32>(v4106)
  t432 = extract<63:56>(v4119)
  t433 = extract<55:48>(v4119)
  t434 = extract<47:40>(v4119)
  t435 = extract<39:32>(v4119)
  t436 = extract<31:24>(v4119)
  t437 = extract<23:16>(v4119)
  t438 = extract<15:8>(v4119)
  t439 = extract<63:56>(v4132)
  t440 = extract<55:48>(v4132)
  t441 = extract<47:40>(v4132)
  t442 = extract<39:32>(v4132)
  t443 = extract<31:24>(v4132)
  t444 = extract<23:16>(v4132)
  t445 = extract<15:8>(v4132)
  t446 = extract<63:56>(v4145)
  t447 = extract<55:48>(v4145)
  t448 = extract<47:40>(v4145)
  t449 = extract<39:32>(v4145)
  t450 = extract<31:24>(v4145)
  t451 = extract<23:16>(v4145)
  t452 = extract<15:8>(v4145)
  t453 = extract<63:56>(v4158)
  t454 = extract<55:48>(v4158)
  t455 = extract<47:40>(v4158)
  t456 = extract<39:32>(v4158)
  t457 = extract<31:24>(v4158)
  t458 = extract<23:16>(v4158)
  t459 = extract<15:8>(v4158)
  t460 = (v5366 - v5373)
  t461 = (v5450 - v5457)
  t462 = (v5561 - v5568)
  t463 = (extract<31:0>(v5585) & extract<31:0>(v5491))
  t464 = extract<63:56>(v6046)
  t465 = extract<55:48>(v6046)
  t466 = extract<47:40>(v6046)
  t467 = extract<39:32>(v6046)
  t468 = extract<31:24>(v6046)
  t469 = extract<23:16>(v6046)
  t470 = extract<15:8>(v6046)
  t471 = extract<31:0>(v6108)
  t472 = (extract<31:0>(v6108) + zext<?>(v6134))
  t473 = (v6140 - (v6124 + zext<?>(v6158)))
  t474 = extract<63:56>(v6201)
  t475 = extract<55:48>(v6201)
  t476 = extract<47:40>(v6201)
  t477 = extract<39:32>(v6201)
  t478 = extract<31:24>(v6201)
  t479 = extract<23:16>(v6201)
  t480 = extract<15:8>(v6201)
  t481 = extract<31:0>(v6644)
  t482 = (v6899 - 0x5af9f93b)
  t483 = (extract<31:0>(v6933) - 0xfa6a3aa9)
  t484 = extract<63:56>(v7045)
  t485 = extract<55:48>(v7045)
  t486 = extract<47:40>(v7045)
  t487 = extract<39:32>(v7045)
  t488 = extract<31:24>(v7045)
  t489 = extract<23:16>(v7045)
  t490 = extract<15:8>(v7045)
  t491 = extract<63:56>(v7346)
  t492 = extract<55:48>(v7346)
  t493 = extract<47:40>(v7346)
  t494 = extract<39:32>(v7346)
  t495 = extract<31:24>(v7346)
  t496 = extract<23:16>(v7346)
  t497 = extract<15:8>(v7346)
  t498 = extract<63:56>(v7354)
  t499 = extract<55:48>(v7354)
  t500 = extract<47:40>(v7354)
  t501 = extract<39:32>(v7354)
  t502 = extract<31:24>(v7354)
  t503 = extract<23:16>(v7354)
  t504 = extract<15:8>(v7354)
  t505 = extract<63:56>(v7386)
  t506 = extract<55:48>(v7386)
  t507 = extract<47:40>(v7386)
  t508 = extract<31:24>(v7386)
  t509 = extract<23:16>(v7386)
  t510 = extract<15:8>(v7386)
  t511 = extract<63:56>(v7384)
  t512 = extract<55:48>(v7384)
  t513 = extract<47:40>(v7384)
  t514 = extract<39:32>(v7384)
  t515 = extract<31:24>(v7384)
  t516 = extract<23:16>(v7384)
  t517 = extract<15:8>(v7384)
  t518 = extract<63:56>(v7537)
  t519 = extract<55:48>(v7537)
  t520 = extract<47:40>(v7537)
  t521 = extract<39:32>(v7537)
  t522 = extract<31:24>(v7537)
  t523 = extract<23:16>(v7537)
  t524 = extract<15:8>(v7537)
  t525 = extract<63:56>(v7534)
  t526 = extract<55:48>(v7534)
  t527 = extract<47:40>(v7534)
  t528 = extract<39:32>(v7534)
  t529 = extract<31:24>(v7534)
  t530 = extract<23:16>(v7534)
  t531 = extract<15:8>(v7534)
  t532 = extract<63:56>(v7528)
  t533 = extract<55:48>(v7528)
  t534 = extract<47:40>(v7528)
  t535 = extract<39:32>(v7528)
  t536 = extract<31:24>(v7528)
  t537 = extract<23:16>(v7528)
  t538 = extract<15:8>(v7528)
  t539 = extract<63:56>(v7364)
  t540 = extract<55:48>(v7364)
  t541 = extract<47:40>(v7364)
  t542 = extract<39:32>(v7364)
  t543 = extract<31:24>(v7364)
  t544 = extract<23:16>(v7364)
  t545 = extract<15:8>(v7364)
  t546 = extract<63:56>(v7368)
  t547 = extract<55:48>(v7368)
  t548 = extract<47:40>(v7368)
  t549 = extract<39:32>(v7368)
  t550 = extract<31:24>(v7368)
  t551 = extract<23:16>(v7368)
  t552 = extract<15:8>(v7368)
  t553 = extract<63:56>(v7370)
  t554 = extract<55:48>(v7370)
  t555 = extract<47:40>(v7370)
  t556 = extract<39:32>(v7370)
  t557 = extract<31:24>(v7370)
  t558 = extract<23:16>(v7370)
  t559 = extract<15:8>(v7370)
  t560 = extract<63:56>(v7376)
  t561 = extract<55:48>(v7376)
  t562 = extract<47:40>(v7376)
  t563 = extract<39:32>(v7376)
  t564 = extract<31:24>(v7376)
  t565 = extract<23:16>(v7376)
  t566 = extract<15:8>(v7376)
  t567 = extract<63:56>(v7885)
  t568 = extract<55:48>(v7885)
  t569 = extract<47:40>(v7885)
  t570 = extract<39:32>(v7885)
  t571 = extract<31:24>(v7885)
  t572 = extract<23:16>(v7885)
  t573 = extract<15:8>(v7885)
  t574 = extract<63:56>(v7531)
  t575 = extract<55:48>(v7531)
  t576 = extract<47:40>(v7531)
  t577 = extract<39:32>(v7531)
  t578 = extract<31:24>(v7531)
  t579 = extract<23:16>(v7531)
  t580 = extract<15:8>(v7531)
  t581 = extract<63:56>(v9283)
  t582 = extract<55:48>(v9283)
  t583 = extract<47:40>(v9283)
  t584 = extract<39:32>(v9283)
  t585 = extract<31:24>(v9283)
  t586 = extract<23:16>(v9283)
  t587 = extract<15:8>(v9283)
  t588 = extract<63:56>(v9370)
  t589 = extract<55:48>(v9370)
  t590 = extract<47:40>(v9370)
  t591 = extract<39:32>(v9370)
  t592 = extract<31:24>(v9370)
  t593 = extract<23:16>(v9370)
  t594 = extract<15:8>(v9370)
  t595 = (extract<31:0>(v9595) & 0x1)
  t596 = extract<63:56>(v9605)
  t597 = extract<55:48>(v9605)
  t598 = extract<47:40>(v9605)
  t599 = extract<39:32>(v9605)
  t600 = extract<31:24>(v9604)
  t601 = extract<23:16>(v9604)
  t602 = extract<15:8>(v9604)
  t603 = extract<63:56>(v9638)
  t604 = extract<55:48>(v9638)
  t605 = extract<47:40>(v9638)
  t606 = extract<39:32>(v9638)
  t607 = extract<31:24>(v9638)
  t608 = extract<23:16>(v9638)
  t609 = extract<15:8>(v9638)
  t610 = extract<63:56>(v9692)
  t611 = extract<55:48>(v9692)
  t612 = extract<47:40>(v9692)
  t613 = extract<39:32>(v9692)
  t614 = extract<31:24>(v9692)
  t615 = extract<23:16>(v9692)
  t616 = extract<15:8>(v9692)
  t617 = extract<63:56>(v10262)
  t618 = extract<55:48>(v10262)
  t619 = extract<47:40>(v10262)
  t620 = extract<39:32>(v10262)
  t621 = extract<31:24>(v10262)
  t622 = extract<23:16>(v10262)
  t623 = extract<15:8>(v10262)
  t624 = extract<63:56>(v10288)
  t625 = extract<55:48>(v10288)
  t626 = extract<47:40>(v10288)
  t627 = extract<39:32>(v10288)
  t628 = extract<31:24>(v10288)
  t629 = extract<23:16>(v10288)
  t630 = extract<15:8>(v10288)
  t631 = extract<63:56>(v10301)
  t632 = extract<55:48>(v10301)
  t633 = extract<47:40>(v10301)
  t634 = extract<39:32>(v10301)
  t635 = extract<31:24>(v10301)
  t636 = extract<23:16>(v10301)
  t637 = extract<15:8>(v10301)
  t638 = extract<63:56>(v10314)
  t639 = extract<55:48>(v10314)
  t640 = extract<47:40>(v10314)
  t641 = extract<39:32>(v10314)
  t642 = extract<31:24>(v10314)
  t643 = extract<23:16>(v10314)
  t644 = extract<15:8>(v10314)
  t645 = extract<63:56>(v10327)
  t646 = extract<55:48>(v10327)
  t647 = extract<47:40>(v10327)
  t648 = extract<39:32>(v10327)
  t649 = extract<31:24>(v10327)
  t650 = extract<23:16>(v10327)
  t651 = extract<15:8>(v10327)
  t652 = extract<63:56>(v10340)
  t653 = extract<55:48>(v10340)
  t654 = extract<47:40>(v10340)
  t655 = extract<39:32>(v10340)
  t656 = extract<31:24>(v10340)
  t657 = extract<23:16>(v10340)
  t658 = extract<15:8>(v10340)
  t659 = extract<63:56>(v10353)
  t660 = extract<55:48>(v10353)
  t661 = extract<47:40>(v10353)
  t662 = extract<39:32>(v10353)
  t663 = extract<31:24>(v10353)
  t664 = extract<23:16>(v10353)
  t665 = extract<15:8>(v10353)
  t666 = extract<63:56>(v11566)
  t667 = extract<55:48>(v11566)
  t668 = extract<47:40>(v11566)
  t669 = extract<39:32>(v11566)
  t670 = extract<31:24>(v11566)
  t671 = extract<23:16>(v11566)
  t672 = extract<15:8>(v11566)
  t673 = extract<63:56>(v11630)
  t674 = extract<55:48>(v11630)
  t675 = extract<47:40>(v11630)
  t676 = extract<39:32>(v11630)
  t677 = extract<31:24>(v11630)
  t678 = extract<23:16>(v11630)
  t679 = extract<15:8>(v11630)
  t680 = extract<63:56>(v11694)
  t681 = extract<55:48>(v11694)
  t682 = extract<47:40>(v11694)
  t683 = extract<39:32>(v11694)
  t684 = extract<31:24>(v11694)
  t685 = extract<23:16>(v11694)
  t686 = extract<15:8>(v11694)
  t687 = extract<63:56>(v11822)
  t688 = extract<55:48>(v11822)
  t689 = extract<47:40>(v11822)
  t690 = extract<39:32>(v11822)
  t691 = extract<31:24>(v11822)
  t692 = extract<23:16>(v11822)
  t693 = extract<15:8>(v11822)
  t694 = extract<63:56>(v11886)
  t695 = extract<55:48>(v11886)
  t696 = extract<47:40>(v11886)
  t697 = extract<39:32>(v11886)
  t698 = extract<31:24>(v11886)
  t699 = extract<23:16>(v11886)
  t700 = extract<15:8>(v11886)
  t701 = extract<63:56>(v11950)
  t702 = extract<55:48>(v11950)
  t703 = extract<47:40>(v11950)
  t704 = extract<39:32>(v11950)
  t705 = extract<31:24>(v11950)
  t706 = extract<23:16>(v11950)
  t707 = extract<15:8>(v11950)
  t708 = extract<63:56>(v12014)
  t709 = extract<55:48>(v12014)
  t710 = extract<47:40>(v12014)
  t711 = extract<39:32>(v12014)
  t712 = extract<31:24>(v12014)
  t713 = extract<23:16>(v12014)
  t714 = extract<15:8>(v12014)
  t715 = (extract<31:0>(v13367) & 0x1)
  t716 = extract<63:56>(v13793)
  t717 = extract<55:48>(v13793)
  t718 = extract<47:40>(v13793)
  t719 = extract<39:32>(v13793)
  t720 = extract<31:24>(v13793)
  t721 = extract<23:16>(v13793)
  t722 = extract<15:8>(v13793)
  t723 = extract<63:56>(v13465)
  t724 = extract<55:48>(v13465)
  t725 = extract<47:40>(v13465)
  t726 = extract<39:32>(v13465)
  t727 = extract<31:24>(v13453)
  t728 = extract<23:16>(v13453)
  t729 = extract<15:8>(v13453)
  t730 = extract<63:56>(v14048)
  t731 = extract<55:48>(v14048)
  t732 = extract<47:40>(v14048)
  t733 = extract<39:32>(v14048)
  t734 = extract<31:24>(v14048)
  t735 = extract<23:16>(v14048)
  t736 = extract<15:8>(v14048)
  t737 = extract<63:56>(v14115)
  t738 = extract<55:48>(v14115)
  t739 = extract<47:40>(v14115)
  t740 = extract<39:32>(v14115)
  t741 = extract<31:24>(v14115)
  t742 = extract<23:16>(v14115)
  t743 = extract<15:8>(v14115)
  t744 = extract<63:56>(v14239)
  t745 = extract<55:48>(v14239)
  t746 = extract<47:40>(v14239)
  t747 = extract<39:32>(v14239)
  t748 = extract<31:24>(v14239)
  t749 = extract<23:16>(v14239)
  t750 = extract<15:8>(v14239)
  t751 = extract<63:56>(v14274)
  t752 = extract<55:48>(v14274)
  t753 = extract<47:40>(v14274)
  t754 = extract<39:32>(v14274)
  t755 = extract<31:24>(v14274)
  t756 = extract<23:16>(v14274)
  t757 = extract<15:8>(v14274)
  t758 = extract<63:56>(v14409)
  t759 = extract<55:48>(v14409)
  t760 = extract<47:40>(v14409)
  t761 = extract<39:32>(v14409)
  t762 = extract<31:24>(v14409)
  t763 = extract<23:16>(v14409)
  t764 = extract<15:8>(v14409)
  t765 = extract<63:56>(v14470)
  t766 = extract<55:48>(v14470)
  t767 = extract<47:40>(v14470)
  t768 = extract<39:32>(v14470)
  t769 = extract<31:24>(v14470)
  t770 = extract<23:16>(v14470)
  t771 = extract<15:8>(v14470)
  t772 = extract<63:56>(v14512)
  t773 = extract<55:48>(v14512)
  t774 = extract<47:40>(v14512)
  t775 = extract<39:32>(v14512)
  t776 = extract<31:24>(v14512)
  t777 = extract<23:16>(v14512)
  t778 = extract<15:8>(v14512)
  t779 = extract<31:0>(v14531)
  t780 = extract<63:56>(v14602)
  t781 = extract<55:48>(v14602)
  t782 = extract<47:40>(v14602)
  t783 = extract<39:32>(v14602)
  t784 = extract<31:24>(v14602)
  t785 = extract<23:16>(v14602)
  t786 = extract<15:8>(v14602)
  t787 = (v14541 & 0xfffffff)
  t788 = extract<31:0>(v14645)
  t789 = -(v14628)
  t790 = (v14670 + extract<31:0>(v14696))
  t791 = (v14732 & 0xfffffff)
  t792 = (v14732 - v14673)
  t793 = (v14751 - extract<31:0>(v14713))
  t794 = (0xfffffff & v14760)
  t795 = extract<63:56>(v14793)
  t796 = extract<55:48>(v14793)
  t797 = extract<47:40>(v14793)
  t798 = extract<39:32>(v14793)
  t799 = extract<31:24>(v14793)
  t800 = extract<23:16>(v14793)
  t801 = extract<15:8>(v14793)
  t802 = -(v14743)
  t803 = (extract<31:0>(v14645) + extract<31:0>(v14696))
  t804 = (v14872 & 0xfffffff)
  t805 = (v14769 - v14743)
  t806 = extract<63:56>(v14914)
  t807 = extract<55:48>(v14914)
  t808 = extract<47:40>(v14914)
  t809 = extract<39:32>(v14914)
  t810 = extract<31:24>(v14914)
  t811 = extract<23:16>(v14914)
  t812 = extract<15:8>(v14914)
  t813 = extract<63:56>(v14927)
  t814 = extract<55:48>(v14927)
  t815 = extract<47:40>(v14927)
  t816 = extract<39:32>(v14927)
  t817 = extract<31:24>(v14927)
  t818 = extract<23:16>(v14927)
  t819 = extract<15:8>(v14927)
  t820 = extract<63:56>(v14940)
  t821 = extract<55:48>(v14940)
  t822 = extract<47:40>(v14940)
  t823 = extract<39:32>(v14940)
  t824 = extract<31:24>(v14940)
  t825 = extract<23:16>(v14940)
  t826 = extract<15:8>(v14940)
  t827 = extract<63:56>(v14953)
  t828 = extract<55:48>(v14953)
  t829 = extract<47:40>(v14953)
  t830 = extract<39:32>(v14953)
  t831 = extract<31:24>(v14953)
  t832 = extract<23:16>(v14953)
  t833 = extract<15:8>(v14953)
  t834 = extract<63:56>(v14966)
  t835 = extract<55:48>(v14966)
  t836 = extract<47:40>(v14966)
  t837 = extract<39:32>(v14966)
  t838 = extract<31:24>(v14966)
  t839 = extract<23:16>(v14966)
  t840 = extract<15:8>(v14966)
  t841 = (v14673 + extract<31:0>(v14713))
  t842 = -(v14981)
  t843 = (v14990 & 0xfffffff)
  t844 = extract<31:0>(v15022)
  t845 = ((v14808 + (((((~(v14690) & ~(v14694)) == 1) ? 0x1 : 0x0) & ((v14886 == 1) ? 0x1 : 0x0)) | (((~(v14852) & ~(v14856)) == 1) ? 0x1 : 0x0))) + extract<7:0>((zext<16>(((((((~(v14707) & ~(v14711)) == 1) ? 0x1 : 0x0) & ((v15004 == 1) ? 0x1 : 0x0)) | (((~(v14906) & ~(v14910)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v14793))) * 0xff)))
  t846 = zext<?>(v15070)
  t847 = extract<63:56>(v15181)
  t848 = extract<55:48>(v15181)
  t849 = extract<47:40>(v15181)
  t850 = extract<39:32>(v15181)
  t851 = extract<31:24>(v15181)
  t852 = extract<23:16>(v15181)
  t853 = extract<15:8>(v15181)
  t854 = extract<63:56>(v15398)
  t855 = extract<55:48>(v15398)
  t856 = extract<47:40>(v15398)
  t857 = extract<39:32>(v15398)
  t858 = extract<31:24>(v15398)
  t859 = extract<23:16>(v15398)
  t860 = extract<15:8>(v15398)
  t861 = extract<63:56>(v15449)
  t862 = extract<55:48>(v15449)
  t863 = extract<47:40>(v15449)
  t864 = extract<39:32>(v15449)
  t865 = extract<31:24>(v15449)
  t866 = extract<23:16>(v15449)
  t867 = extract<15:8>(v15449)
  t868 = extract<63:56>(v15484)
  t869 = extract<55:48>(v15484)
  t870 = extract<47:40>(v15484)
  t871 = extract<39:32>(v15484)
  t872 = extract<31:24>(v15484)
  t873 = extract<23:16>(v15484)
  t874 = extract<15:8>(v15484)
  t875 = (v15531 - v15522)
  t876 = ((extract<31:0>(v15565) + 0xffffffff) + zext<?>(v15574))
  t877 = extract<63:56>(v15662)
  t878 = extract<55:48>(v15662)
  t879 = extract<47:40>(v15662)
  t880 = extract<39:32>(v15662)
  t881 = extract<31:24>(v15662)
  t882 = extract<23:16>(v15662)
  t883 = extract<15:8>(v15662)
  t884 = extract<63:56>(v15824)
  t885 = extract<55:48>(v15824)
  t886 = extract<47:40>(v15824)
  t887 = extract<39:32>(v15824)
  t888 = extract<31:24>(v15824)
  t889 = extract<23:16>(v15824)
  t890 = extract<15:8>(v15824)
  t891 = (extract<31:0>(v15943) - 0xee675427)
  t892 = (v15945 - 0x29cfa97f)
  t893 = (v15954 + 0x1836fda6)
  t894 = extract<31:24>(v15975)
  t895 = extract<23:16>(v15975)
  t896 = extract<15:8>(v15975)
  t897 = extract<63:56>(v16465)
  t898 = extract<55:48>(v16465)
  t899 = extract<47:40>(v16465)
  t900 = extract<39:32>(v16465)
  t901 = extract<31:24>(v16465)
  t902 = extract<23:16>(v16465)
  t903 = extract<15:8>(v16465)
  t904 = extract<63:56>(v16473)
  t905 = extract<55:48>(v16473)
  t906 = extract<47:40>(v16473)
  t907 = extract<39:32>(v16473)
  t908 = extract<31:24>(v16473)
  t909 = extract<23:16>(v16473)
  t910 = extract<15:8>(v16473)
  t911 = extract<63:56>(v16505)
  t912 = extract<55:48>(v16505)
  t913 = extract<47:40>(v16505)
  t914 = extract<31:24>(v16505)
  t915 = extract<23:16>(v16505)
  t916 = extract<15:8>(v16505)
  t917 = extract<63:56>(v16503)
  t918 = extract<55:48>(v16503)
  t919 = extract<47:40>(v16503)
  t920 = extract<39:32>(v16503)
  t921 = extract<31:24>(v16503)
  t922 = extract<23:16>(v16503)
  t923 = extract<15:8>(v16503)
  t924 = extract<7:0>(v16651)
  t925 = (0x2 * extract<7:0>(v16651))
  t926 = (0x3 * extract<7:0>(v16651))
  t927 = (0x4 * extract<7:0>(v16651))
  t928 = (0x5 * extract<7:0>(v16651))
  t929 = (0x6 * extract<7:0>(v16651))
  t930 = (0x7 * extract<7:0>(v16651))
  t931 = (0x8 * extract<7:0>(v16651))
  t932 = (0x9 * extract<7:0>(v16651))
  t933 = (0xa * extract<7:0>(v16651))
  t934 = (0xb * extract<7:0>(v16651))
  t935 = (0xc * extract<7:0>(v16651))
  t936 = (0xd * extract<7:0>(v16651))
  t937 = (0xe * extract<7:0>(v16651))
  t938 = (0xf * extract<7:0>(v16651))
  t939 = (0x10 * extract<7:0>(v16651))
  t940 = (0x11 * extract<7:0>(v16651))
  t941 = (0x12 * extract<7:0>(v16651))
  t942 = (0x13 * extract<7:0>(v16651))
  t943 = (0x14 * extract<7:0>(v16651))
  t944 = (0x15 * extract<7:0>(v16651))
  t945 = (0x16 * extract<7:0>(v16651))
  t946 = (0x17 * extract<7:0>(v16651))
  t947 = (0x18 * extract<7:0>(v16651))
  t948 = (0x19 * extract<7:0>(v16651))
  t949 = (0x1a * extract<7:0>(v16651))
  t950 = (0x1b * extract<7:0>(v16651))
  t951 = (0x1c * extract<7:0>(v16651))
  t952 = (0x1d * extract<7:0>(v16651))
  t953 = (0x1e * extract<7:0>(v16651))
  t954 = (0x1f * extract<7:0>(v16651))
  t955 = (0x20 * extract<7:0>(v16651))
  t956 = (0x21 * extract<7:0>(v16651))
  t957 = (0x22 * extract<7:0>(v16651))
  t958 = (0x23 * extract<7:0>(v16651))
  t959 = (0x24 * extract<7:0>(v16651))
  t960 = (0x25 * extract<7:0>(v16651))
  t961 = (0x26 * extract<7:0>(v16651))
  t962 = (0x27 * extract<7:0>(v16651))
  t963 = (0x28 * extract<7:0>(v16651))
  t964 = (0x29 * extract<7:0>(v16651))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140227649: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14146c8d1: mov rbp, rsp
    rbp = v2770;

    // 0x14146c8db: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14146c8e3: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x14146c8f8: mov rsi, rax
    rsi = v2794;

    // 0x14146c8fb: mov r11, rax
    r11 = v2794;

    // 0x14146c910: mov rax, rsi
    rax = v2820;

    // 0x14146c916: mov rdi, rax
    rdi = v2831;

    // 0x14146c928: mov rax, rcx
    rax = v2798;

    // 0x14146c92e: add rax, rdi
    rax = v2836;

    // 0x14146c93d: mov rsi, rax
    rsi = v2857;

    // 0x14146c955: add rcx, rax
    rcx = v2893;

    // 0x14146c958: add rdi, rdi
    rdi = v2886;

    // 0x14146c95b: mov r8, rcx
    r8 = v2895;

    // 0x14146c961: sub rcx, rdi
    rcx = v2895;

    // 0x14146c967: mov rdi, rax
    rdi = v2857;

    // 0x14146c98b: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14146c9a0: mov r10, rdi
    r10 = v3032;

    // 0x14146c9cf: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2390;

    // 0x14146c9eb: mov rsi, r15
    rsi = v2792;

    // 0x14146c9f5: mov rax, rcx
    rax = v3111;

    // 0x14146ca36: add rdi, r8
    rdi = v3174;

    // 0x14146ca40: mov r15, rdx
    r15 = v3203;

    // 0x14146ca46: mov r11, r14
    r11 = v3083;

    // 0x14146ca49: imul r15, r14
    r15 = v3207;

    // 0x14146ca4d: imul rdi, r14
    rdi = v3195;

    // 0x14146ca65: mov r10, rdx
    r10 = v3203;

    // 0x14146ca6b: mov rbx, r10
    rbx = v3246;

    // 0x14146ca8b: add rax, r14
    rax = v3290;

    // 0x14146ca9b: mov rbx, rcx
    rbx = v3111;

    // 0x14146cad2: add rsi, r14
    rsi = v3366;

    // 0x14146cad5: imul rsi, r11
    rsi = v3378;

    // 0x14146cb01: add rbx, rdi
    rbx = v3435;

    // 0x14146cb49: add rcx, rdi
    rcx = v3523;

    // 0x14146cb4c: imul rcx, r11
    rcx = v3535;

    // 0x14146cb50: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2792;

    // 0x14146cb74: add r10, rsi
    r10 = v3591;

    // 0x14146cbbc: imul rsi, r11
    rsi = v3661;

    // 0x14146cbd1: mov r10, qword ptr [rbp - 0x60]
    r10 = v2794;

    // 0x14146cbd5: mov rdi, r10
    rdi = v3712;

    // 0x14146cbd8: xor rdi, rsi
    rdi = v3710;

    // 0x14146cbdf: mov rcx, rdi
    rcx = v3723;

    // 0x14146cbe6: mov rdx, rdi
    rdx = v3723;

    // 0x14146cbfd: mov rbx, r10
    rbx = v3712;

    // 0x14146cc00: mov r13, r10
    r13 = v3712;

    // 0x14146cc03: xor rbx, r9
    rbx = v3759;

    // 0x14146cc0a: mov rcx, rbx
    rcx = v3772;

    // 0x14146cc11: mov rdi, rbx
    rdi = v3772;

    // 0x14146cc33: mov rbx, r10
    rbx = v3712;

    // 0x14146cc36: xor rbx, rsi
    rbx = v3823;

    // 0x14146cc3d: mov rcx, rbx
    rcx = v3834;

    // 0x14146cc44: mov r14, rbx
    r14 = v3834;

    // 0x14146cc7c: mov rbx, r10
    rbx = v3712;

    // 0x14146cc7f: xor rbx, rsi
    rbx = v3900;

    // 0x14146cc86: mov rcx, rbx
    rcx = v3911;

    // 0x14146cc8d: mov r14, rbx
    r14 = v3911;

    // 0x14146ccc1: mov rbx, r10
    rbx = v3712;

    // 0x14146ccc4: xor rbx, rdi
    rbx = v3983;

    // 0x14146cccb: mov rcx, rbx
    rcx = v3994;

    // 0x14146ccd2: mov r14, rbx
    r14 = v3994;

    // 0x14146ccf3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2673;

    // 0x14146ccf7: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x14146ccfe: mov rcx, qword ptr [rdx + 8]
    rcx = v2048;

    // 0x14146cd09: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x14146cd11: mov rcx, qword ptr [rdx + 0xe8]
    rcx = v2051;

    // 0x14146cd1f: mov ecx, dword ptr [rdx + 0xf8]
    rcx = t1;

    // 0x14146cd2c: mov rcx, qword ptr [rdx + 0x100]
    rcx = v2055;

    // 0x14146cd3a: mov rcx, qword ptr [rdx + 0x150]
    rcx = v2403;

    // 0x14146cd45: mov rcx, qword ptr [rdx + 0x158]
    rcx = v2059;

    // 0x14146cd50: mov rcx, qword ptr [rdx + 0x170]
    rcx = v2049;

    // 0x14146cd5e: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3032;

    // 0x14146cd96: mov r10, qword ptr [rbp - 0x20]
    r10 = v3015;

    // 0x14146cda0: mov rdi, r11
    rdi = v3215;

    // 0x14146cdb1: sub r12, r9
    r12 = v4249;

    // 0x14146cdb4: imul r12, rax
    r12 = v4251;

    // 0x14146cdb8: add r12, r9
    r12 = v4259;

    // 0x14146cdc5: mov rsi, r15
    rsi = v4188;

    // 0x14146cdc8: xor rsi, rdx
    rsi = v4271;

    // 0x14146cdcf: mov rcx, rsi
    rcx = v4282;

    // 0x14146cdd6: mov rax, rsi
    rax = v4282;

    // 0x14146cdea: mov r11, r15
    r11 = v4188;

    // 0x14146cded: xor r11, r9
    r11 = v4311;

    // 0x14146cdf4: mov rcx, r11
    rcx = v4322;

    // 0x14146cdfb: mov rbx, r11
    rbx = v4322;

    // 0x14146ce2d: mov r9, r15
    r9 = v4188;

    // 0x14146ce30: xor r9, rsi
    r9 = v4389;

    // 0x14146ce37: mov rcx, r9
    rcx = v4400;

    // 0x14146ce3e: mov r11, r9
    r11 = v4400;

    // 0x14146ce62: mov r9, r10
    r9 = v4225;

    // 0x14146ce84: mov r11, r10
    r11 = v4494;

    // 0x14146ce97: mov rsi, r15
    rsi = v4188;

    // 0x14146ce9a: xor rsi, rdx
    rsi = v4509;

    // 0x14146cea1: mov rcx, rsi
    rcx = v4520;

    // 0x14146cea8: mov r8, rsi
    r8 = v4520;

    // 0x14146ced1: mov r10, rdx
    r10 = v4591;

    // 0x14146cede: mov r8, r15
    r8 = v4188;

    // 0x14146cee1: xor r8, rsi
    r8 = v4595;

    // 0x14146cee8: mov rcx, r8
    rcx = v4606;

    // 0x14146ceef: mov rdx, r8
    rdx = v4606;

    // 0x14146cf10: mov rdi, r11
    rdi = v4498;

    // 0x14146cf1a: sub rdx, r11
    rdx = v4673;

    // 0x14146cf27: mov r8, r13
    r8 = v3763;

    // 0x14146cf2a: mov rsi, r13
    rsi = v3763;

    // 0x14146cf2d: xor rsi, rax
    rsi = v4702;

    // 0x14146cf34: mov rcx, rsi
    rcx = v4715;

    // 0x14146cf3b: mov r13, rsi
    r13 = v4715;

    // 0x14146cf63: mov rdx, r8
    rdx = v4704;

    // 0x14146cf66: mov r11, r8
    r11 = v4704;

    // 0x14146cf69: xor rdx, rax
    rdx = v4765;

    // 0x14146cf70: mov rcx, rdx
    rcx = v4778;

    // 0x14146cf77: mov rsi, rdx
    rsi = v4778;

    // 0x14146cf90: mov r10, qword ptr [rbp - 0x38]
    r10 = v3242;

    // 0x14146cf9e: add r8, r12
    r8 = v4263;

    // 0x14146cfee: mov rdx, r11
    rdx = v4769;

    // 0x14146cff1: xor rdx, rax
    rdx = v4938;

    // 0x14146cff8: mov rcx, rdx
    rcx = v4949;

    // 0x14146cfff: mov rsi, rdx
    rsi = v4949;

    // 0x14146d03c: mov rsi, r11
    rsi = v4769;

    // 0x14146d03f: mov r9, r11
    r9 = v4769;

    // 0x14146d042: xor rsi, rdx
    rsi = v5033;

    // 0x14146d049: mov rcx, rsi
    rcx = v5046;

    // 0x14146d050: mov r11, rsi
    r11 = v5046;

    // 0x14146d085: mov rbx, rcx
    rbx = v5123;

    // 0x14146d099: mov rdx, r9
    rdx = v5037;

    // 0x14146d09c: xor rdx, rax
    rdx = v5143;

    // 0x14146d0a3: mov rcx, rdx
    rcx = v5154;

    // 0x14146d0aa: mov rsi, rdx
    rsi = v5154;

    // 0x14146d0c5: mov rdx, rsi
    rdx = v5194;

    // 0x14146d0cb: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4498;

    // 0x14146d0d2: sub rdx, rdi
    rdx = v5214;

    // 0x14146d0d5: sub rdx, qword ptr [rbp - 0x18]
    rdx = v5224;

    // 0x14146d0d9: sub rdx, r14
    rdx = v5232;

    // 0x14146d0e6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4106;

    // 0x14146d0ed: mov r11, r9
    r11 = v5250;

    // 0x14146d0f0: xor r11, rsi
    r11 = t2;

    // 0x14146d0f3: imul r11, rsi
    r11 = t3;

    // 0x14146d0f7: mov rcx, r11
    rcx = v5261;

    // 0x14146d0fa: shr rcx, 0x3c
    rcx = t4;

    // 0x14146d0fe: mov rax, r11
    rax = v5261;

    // 0x14146d101: shr rax, 0x20
    rax = t5;

    // 0x14146d105: shr rax, cl
    rax = t6;

    // 0x14146d115: xor rax, r11
    rax = t7;

    // 0x14146d118: imul rax, rsi
    rax = t8;

    // 0x14146d126: mov rsi, r9
    rsi = v5250;

    // 0x14146d129: xor rsi, rdx
    rsi = t9;

    // 0x14146d12c: imul rsi, rdx
    rsi = t10;

    // 0x14146d130: mov rcx, rsi
    rcx = v5322;

    // 0x14146d133: shr rcx, 0x3c
    rcx = t11;

    // 0x14146d137: mov r11, rsi
    r11 = v5322;

    // 0x14146d13a: shr r11, 0x20
    r11 = t12;

    // 0x14146d13e: shr r11, cl
    r11 = t13;

    // 0x14146d141: xor r11, rsi
    r11 = t14;

    // 0x14146d144: imul r11, rdx
    r11 = t15;

    // 0x14146d14c: xor r11, rax
    r11 = t16;

    // 0x14146d15e: sete dl
    rdx = t17;

    // 0x14146d16b: mov r12, r9
    r12 = v5250;

    // 0x14146d16e: xor r12, rsi
    r12 = t18;

    // 0x14146d171: imul r12, rsi
    r12 = t19;

    // 0x14146d175: mov rcx, r12
    rcx = v5403;

    // 0x14146d178: shr rcx, 0x3c
    rcx = t20;

    // 0x14146d17c: mov r11, r12
    r11 = v5403;

    // 0x14146d17f: shr r11, 0x20
    r11 = t21;

    // 0x14146d183: shr r11, cl
    r11 = t22;

    // 0x14146d186: xor r11, r12
    r11 = t23;

    // 0x14146d189: imul r11, rsi
    r11 = t24;

    // 0x14146d190: xor r11, rax
    r11 = t25;

    // 0x14146d1ac: mov r10, qword ptr [rbp - 0x90]
    r10 = v3458;

    // 0x14146d1be: sete sil
    rsi = t26;

    // 0x14146d1cc: mov r10, r9
    r10 = v5250;

    // 0x14146d1cf: xor r10, r11
    r10 = t27;

    // 0x14146d1d2: imul r10, r11
    r10 = t28;

    // 0x14146d1d6: mov rcx, r10
    rcx = v5504;

    // 0x14146d1d9: shr rcx, 0x3c
    rcx = t29;

    // 0x14146d1dd: mov r12, r10
    r12 = v5504;

    // 0x14146d1e0: shr r12, 0x20
    r12 = t30;

    // 0x14146d1e4: shr r12, cl
    r12 = t31;

    // 0x14146d1f1: mov r14, qword ptr [rbp - 0x88]
    r14 = v3603;

    // 0x14146d1f8: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3691;

    // 0x14146d200: xor r12, r10
    r12 = t32;

    // 0x14146d203: imul r12, r11
    r12 = t33;

    // 0x14146d207: xor r12, rax
    r12 = t34;

    // 0x14146d21a: sete r14b
    r14 = t35;

    // 0x14146d228: xor r9, r10
    r9 = t36;

    // 0x14146d22b: imul r9, r10
    r9 = t37;

    // 0x14146d22f: mov rcx, r9
    rcx = v5596;

    // 0x14146d232: shr rcx, 0x3c
    rcx = t38;

    // 0x14146d236: mov r12, r9
    r12 = v5596;

    // 0x14146d239: shr r12, 0x20
    r12 = t39;

    // 0x14146d23d: shr r12, cl
    r12 = t40;

    // 0x14146d240: and r14d, esi
    r14 = t41;

    // 0x14146d246: xor r12, r9
    r12 = t42;

    // 0x14146d249: imul r12, r10
    r12 = t43;

    // 0x14146d24d: xor r12, rax
    r12 = t44;

    // 0x14146d250: mov rax, r12
    rax = v5651;

    // 0x14146d253: sub rax, qword ptr [rbp - 0xd8]
    rax = t45;

    // 0x14146d25a: sub rax, rdi
    rax = v5660;

    // 0x14146d25d: sub rax, qword ptr [rbp - 0x18]
    rax = v5668;

    // 0x14146d261: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v4888;

    // 0x14146d268: sub rax, rdx
    rax = v5676;

    // 0x14146d26b: sub rax, r13
    rax = v5686;

    // 0x14146d278: add rcx, rax
    rcx = t46;

    // 0x14146d27f: add r8, rdx
    r8 = v5712;

    // 0x14146d282: add r8, r13
    r8 = v5720;

    // 0x14146d292: mov r13, r14
    r13 = v5633;

    // 0x14146d29d: add rax, rcx
    rax = v5738;

    // 0x14146d2a0: mov r10, rax
    r10 = v5763;

    // 0x14146d2a7: mov r11, qword ptr [rbp - 0x20]
    r11 = v3015;

    // 0x14146d2b4: mov rax, r15
    rax = v4188;

    // 0x14146d2ba: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4066;

    // 0x14146d2c1: sub rdx, rax
    rdx = v5812;

    // 0x14146d2c4: mov rcx, rdx
    rcx = v5814;

    // 0x14146d2c7: mov r8, rdx
    r8 = v5814;

    // 0x14146d2ca: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4194;

    // 0x14146d2d2: mov rdx, r15
    rdx = v4188;

    // 0x14146d2d5: sub rdx, rax
    rdx = v5832;

    // 0x14146d2d8: add rax, rcx
    rax = v5828;

    // 0x14146d2db: sub rdx, rcx
    rdx = v5834;

    // 0x14146d2de: sub r8, rcx
    r8 = v5824;

    // 0x14146d2e1: mov r9, qword ptr [rbp - 0x50]
    r9 = v4229;

    // 0x14146d2e9: add rax, rdx
    rax = v5868;

    // 0x14146d2ec: sub r8, rdx
    r8 = v5858;

    // 0x14146d2ef: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4875;

    // 0x14146d2f3: mov rcx, rsi
    rcx = v5888;

    // 0x14146d2f6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4481;

    // 0x14146d2fa: or rcx, rbx
    rcx = v5892;

    // 0x14146d2fd: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5123;

    // 0x14146d304: or rcx, rdx
    rcx = v5901;

    // 0x14146d307: or rcx, r14
    rcx = v5633;

    // 0x14146d30a: mov r14, qword ptr [rbp - 0x30]
    r14 = v4637;

    // 0x14146d30e: or rcx, r14
    rcx = v5917;

    // 0x14146d31c: add r8, rax
    r8 = v5872;

    // 0x14146d31f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x14146d32a: mov rax, qword ptr [rbp - 0x70]
    rax = v4079;

    // 0x14146d32e: mov r8, qword ptr [rbp - 0x68]
    r8 = v4132;

    // 0x14146d332: sub rax, r8
    rax = t47;

    // 0x14146d335: mov r10, r9
    r10 = v5866;

    // 0x14146d338: or r10, rbx
    r10 = v5985;

    // 0x14146d33b: or r10, rdi
    r10 = v5987;

    // 0x14146d33e: or rsi, rdx
    rsi = v5901;

    // 0x14146d341: or rsi, r10
    rsi = v5994;

    // 0x14146d344: or rsi, r13
    rsi = v6008;

    // 0x14146d347: or rsi, r14
    rsi = v6015;

    // 0x14146d34a: imul rax, rsi
    rax = v5977;

    // 0x14146d34e: mov rdi, rsi
    rdi = v6022;

    // 0x14146d355: add rax, r8
    rax = t48;

    // 0x14146d35c: mov r8, rcx
    r8 = v5949;

    // 0x14146d35f: mov rax, r15
    rax = v4188;

    // 0x14146d362: mov r13, qword ptr [rbp - 0x80]
    r13 = v4145;

    // 0x14146d366: or rax, r13
    rax = v6069;

    // 0x14146d369: lea rcx, [r15 + r13]
    rcx = v6069;

    // 0x14146d36d: mov rdx, rcx
    rdx = v6078;

    // 0x14146d373: mov rax, r15
    rax = v4188;

    // 0x14146d383: and rdx, r9
    rdx = t49;

    // 0x14146d386: shr r13, 0x21
    r13 = t50;

    // 0x14146d391: or esi, r13d
    rsi = t51;

    // 0x14146d397: adc r15d, r13d
    r15 = t52;

    // 0x14146d3a0: sbb r15d, esi
    r15 = t53;

    // 0x14146d3a3: shl r15, 0x21
    r15 = t54;

    // 0x14146d3a7: or r15, rcx
    r15 = v6173;

    // 0x14146d3aa: mov rax, qword ptr [rbp - 0x98]
    rax = v4092;

    // 0x14146d3b1: sub rax, r15
    rax = t55;

    // 0x14146d3b4: imul rax, rdi
    rax = v6189;

    // 0x14146d3b8: add rax, r15
    rax = t56;

    // 0x14146d3c2: or r10, r14
    r10 = v5994;

    // 0x14146d3c5: mov rax, qword ptr [rbp - 0x60]
    rax = v2794;

    // 0x14146d3c9: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3032;

    // 0x14146d3d7: imul r10, rax
    r10 = v6231;

    // 0x14146d402: mov r10, rcx
    r10 = v6292;

    // 0x14146d408: mov rax, qword ptr [rbp - 0x38]
    rax = v3242;

    // 0x14146d45d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3085;

    // 0x14146d492: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4053;

    // 0x14146d505: mov rdx, rax
    rdx = v6605;

    // 0x14146d519: add r13, r12
    r13 = t57;

    // 0x14146d535: add rax, rdi
    rax = v6658;

    // 0x14146d538: imul rax, qword ptr [rbp - 0x50]
    rax = v6660;

    // 0x14146d55b: sub rdi, rcx
    rdi = v6683;

    // 0x14146d574: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4875;

    // 0x14146d580: sub rdi, rsi
    rdi = v6710;

    // 0x14146d598: sub rdi, rsi
    rdi = v6760;

    // 0x14146d5a8: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5123;

    // 0x14146d5b3: sub rdi, r12
    rdi = v6793;

    // 0x14146d5bf: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5633;

    // 0x14146d5e0: mov rax, rdx
    rax = v6628;

    // 0x14146d5e6: mov edx, r13d
    rdx = t58;

    // 0x14146d5e9: sub edx, r15d
    rdx = t59;

    // 0x14146d5f7: shr r13, 0x20
    r13 = t60;

    // 0x14146d5fb: sub r13d, eax
    r13 = t61;

    // 0x14146d606: or rcx, rsi
    rcx = v6811;

    // 0x14146d609: mov rax, qword ptr [rbp - 0xa0]
    rax = v3032;

    // 0x14146d610: mov r8, qword ptr [rbp - 0x98]
    r8 = v6250;

    // 0x14146d61a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v6231;

    // 0x14146d621: mov r8, qword ptr [rbp - 0x30]
    r8 = v6745;

    // 0x14146d625: add rax, r8
    rax = v6986;

    // 0x14146d628: sub rsi, r8
    rsi = v6978;

    // 0x14146d62f: add rsi, rax
    rsi = v6988;

    // 0x14146d632: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x14146d63d: mov rax, qword ptr [rbp - 0x100]
    rax = v4119;

    // 0x14146d644: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4173;

    // 0x14146d64b: sub rax, rsi
    rax = v7029;

    // 0x14146d64e: imul rax, qword ptr [rbp - 0x70]
    rax = v7033;

    // 0x14146d653: add rax, rsi
    rax = v7041;

    // 0x14146d65d: mov al, byte ptr [rbp - 1]
    rax = t62;

    // 0x14146d660: or al, byte ptr [rbp - 2]
    rax = t62;

    // 0x14146d666: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4194;

    // 0x14146d66c: mov r8, rcx
    r8 = v7075;

    // 0x14146d66f: or rax, qword ptr [rbp - 0x88]
    rax = v5919;

    // 0x14146d676: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4158;

    // 0x14146d67d: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5478;

    // 0x14146d684: sub rcx, rsi
    rcx = v7093;

    // 0x14146d68b: add rax, rsi
    rax = v7095;

    // 0x14146d68e: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2673;

    // 0x14146d699: mov rax, qword ptr [rbp - 0x20]
    rax = v6382;

    // 0x14146d6ab: mov rax, qword ptr [rbp - 0x80]
    rax = v6441;

    // 0x14146d6bc: mov rax, qword ptr [rbp - 0x68]
    rax = v6523;

    // 0x14146d6f1: mov rdx, rcx
    rdx = v7117;

    // 0x14146d702: add rax, qword ptr [rbp - 0xc0]
    rax = v3085;

    // 0x14146d70d: add rax, qword ptr [rbp - 0x48]
    rax = v7240;

    // 0x14146d711: add rax, qword ptr [rbp - 0x40]
    rax = v7248;

    // 0x14146d715: add rax, qword ptr [rbp - 0x38]
    rax = v7256;

    // 0x14146d719: add rax, r12
    rax = v7264;

    // 0x14146d71c: add rax, rdi
    rax = v7272;

    // 0x14146d730: mov r12, rdx
    r12 = v7224;

    // 0x14146d73a: pop rbp
    rbp = v2057;

    // 0x1403cdd32: mov rsp, r12
    rsp = v7306;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5941;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6046;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6201;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7008;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7045;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7109;

    // 0x1400be20e: mov rsi, rcx
    rsi = v7334;

    // 0x1400be21b: mov rbx, rdx
    rbx = v7390;

    // 0x1400be222: mov r8, rbx
    r8 = v7474;

    // 0x1400be229: mov rcx, rbx
    rcx = v7474;

    // 0x1400be2f8: pop rbx
    rbx = v7384;

    // 0x1400be2f9: pop rdi
    rdi = v7386;

    // 0x1400be2fa: pop rsi
    rsi = v7354;

    // 0x1400be2fb: pop r14
    r14 = v7346;

    // 0x14038d0ae: pop rax
    rax = v7518;

    // 0x14038d0c9: pop rax
    rax = v7763;

    // 0x14038d18b: pop rbx
    rbx = v7528;

    // 0x14038d18c: pop rax
    rax = v7810;

    // 0x140247a7e: mov rax, qword ptr [r12]
    rax = v8159;

    // 0x14165fab6: mov rbp, rsp
    rbp = v8252;

    // 0x14165fac0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v7797;

    // 0x14165fac8: mov r8, qword ptr [r12 + 0xf0]
    r8 = v7888;

    // 0x14165fad7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7390;

    // 0x14165fadf: mov r15, qword ptr [r12 + 0x198]
    r15 = v8213;

    // 0x14165fb11: mov r11, rdx
    r11 = v8328;

    // 0x14165fb4a: mov r10, rdx
    r10 = v8403;

    // 0x14165fb73: add rcx, rdx
    rcx = v8426;

    // 0x14165fb86: imul r9, r10
    r9 = v8463;

    // 0x14165fb8a: add r9, r11
    r9 = v8471;

    // 0x14165fba7: mov rdx, rax
    rdx = v8493;

    // 0x14165fbcd: add rax, rcx
    rax = v8550;

    // 0x14165fbd0: mov rsi, rax
    rsi = v8558;

    // 0x14165fbf4: mov r8, rsi
    r8 = v8610;

    // 0x14165fc26: seta bl
    rbx = t63;

    // 0x14165fc68: seta bl
    rbx = t64;

    // 0x14165fc79: or bl, sil
    rbx = t64;

    // 0x14165fc9d: mov r10, r15
    r10 = v8291;

    // 0x14165fcbb: mov rcx, qword ptr [r12 + 8]
    rcx = v7489;

    // 0x14165fcca: mov rsi, rcx
    rsi = v8938;

    // 0x14165fccd: mov rdx, rcx
    rdx = v8938;

    // 0x14165fcd0: xor rsi, rax
    rsi = v8940;

    // 0x14165fcd7: mov rcx, rsi
    rcx = v8953;

    // 0x14165fcde: mov rbx, rsi
    rbx = v8953;

    // 0x14165fcf9: mov rsi, rdx
    rsi = v8944;

    // 0x14165fcfc: xor rsi, rax
    rsi = v8993;

    // 0x14165fd03: mov rcx, rsi
    rcx = v9004;

    // 0x14165fd0a: mov r8, rsi
    r8 = v9004;

    // 0x14165fd21: mov rdi, rdx
    rdi = v8944;

    // 0x14165fd2b: xor rdi, rsi
    rdi = v9040;

    // 0x14165fd32: mov rcx, rdi
    rcx = v9062;

    // 0x14165fd39: mov r14, rdi
    r14 = v9062;

    // 0x14165fd58: mov rsi, rdx
    rsi = v8944;

    // 0x14165fd5b: xor rsi, rax
    rsi = v9106;

    // 0x14165fd62: mov rcx, rsi
    rcx = v9117;

    // 0x14165fd69: mov rdi, rsi
    rdi = v9117;

    // 0x14165fdd5: mov rcx, qword ptr [r12 + 0x88]
    rcx = v7534;

    // 0x14165fde7: mov rdi, rcx
    rdi = v9277;

    // 0x14165fdea: mov r8, rcx
    r8 = v9277;

    // 0x14165fded: xor rdi, rsi
    rdi = t65;

    // 0x14165fdf0: imul rdi, rsi
    rdi = t66;

    // 0x14165fdf4: mov rcx, rdi
    rcx = v9292;

    // 0x14165fdf7: shr rcx, 0x3c
    rcx = t67;

    // 0x14165fdfb: mov rbx, rdi
    rbx = v9292;

    // 0x14165fdfe: shr rbx, 0x20
    rbx = t68;

    // 0x14165fe02: shr rbx, cl
    rbx = t69;

    // 0x14165fe05: xor rbx, rdi
    rbx = t70;

    // 0x14165fe08: mov r13, rbx
    r13 = v9321;

    // 0x14165fe15: mov r15, r8
    r15 = v9283;

    // 0x14165fe18: xor r15, rbx
    r15 = t71;

    // 0x14165fe1b: imul r15, rbx
    r15 = t72;

    // 0x14165fe1f: mov rcx, r15
    rcx = v9341;

    // 0x14165fe22: shr rcx, 0x3c
    rcx = t73;

    // 0x14165fe26: mov rdi, r15
    rdi = v9341;

    // 0x14165fe29: shr rdi, 0x20
    rdi = t74;

    // 0x14165fe2d: shr rdi, cl
    rdi = t75;

    // 0x14165fe30: imul r13, rsi
    r13 = t76;

    // 0x14165fe34: xor rdi, r15
    rdi = t77;

    // 0x14165fe37: imul rdi, rbx
    rdi = t78;

    // 0x14165fe3b: xor rdi, r13
    rdi = t79;

    // 0x14165fe48: mov rbx, r8
    rbx = v9283;

    // 0x14165fe52: xor rbx, rsi
    rbx = t80;

    // 0x14165fe55: imul rbx, rsi
    rbx = t81;

    // 0x14165fe59: mov rcx, rbx
    rcx = v9414;

    // 0x14165fe5c: shr rcx, 0x3c
    rcx = t82;

    // 0x14165fe60: mov r15, rbx
    r15 = v9414;

    // 0x14165fe63: shr r15, 0x20
    r15 = t83;

    // 0x14165fe67: shr r15, cl
    r15 = t84;

    // 0x14165fe74: xor rcx, rdi
    rcx = t85;

    // 0x14165fe77: xor r15, rbx
    r15 = t86;

    // 0x14165fe7a: imul r15, rsi
    r15 = t87;

    // 0x14165fe7e: xor r15, r13
    r15 = t88;

    // 0x14165fe92: xor rsi, r15
    rsi = t89;

    // 0x14165fe95: or rsi, rcx
    rsi = t90;

    // 0x14165fea2: mov rbx, r8
    rbx = v9283;

    // 0x14165fea5: xor rbx, rdi
    rbx = t91;

    // 0x14165fea8: imul rbx, rdi
    rbx = t92;

    // 0x14165feac: mov rcx, rbx
    rcx = v9508;

    // 0x14165feaf: shr rcx, 0x3c
    rcx = t93;

    // 0x14165feb3: mov r15, rbx
    r15 = v9508;

    // 0x14165feb6: shr r15, 0x20
    r15 = t94;

    // 0x14165feba: shr r15, cl
    r15 = t95;

    // 0x14165febd: xor r15, rbx
    r15 = t96;

    // 0x14165fec0: imul r15, rdi
    r15 = t97;

    // 0x14165fec4: xor r15, r13
    r15 = t98;

    // 0x14165fed1: xor rcx, r15
    rcx = t99;

    // 0x14165fedb: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8911;

    // 0x14165fee2: or rcx, rsi
    rcx = t100;

    // 0x14165feea: sete cl
    rcx = t101;

    // 0x14165fef0: and ecx, edi
    rcx = t102;

    // 0x14165ff03: mov rdi, rcx
    rdi = v9605;

    // 0x14165ff06: or rdi, rsi
    rdi = t103;

    // 0x14165ff24: or rdx, rdi
    rdx = v9638;

    // 0x14165ff38: imul rax, rdx
    rax = t104;

    // 0x14165ff46: add rcx, rax
    rcx = t105;

    // 0x14165ff49: mov r11, rcx
    r11 = v9718;

    // 0x14165ff56: imul rax, rdx
    rax = t106;

    // 0x14165ff64: add rcx, rax
    rcx = t107;

    // 0x14165ff67: mov rsi, rcx
    rsi = v9736;

    // 0x14165ff7e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8274;

    // 0x14165ffa3: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8328;

    // 0x14165ffa7: mov rdi, rdx
    rdi = v9798;

    // 0x14165ffaa: xor rdi, rax
    rdi = v9796;

    // 0x14165ffb1: mov rcx, rdi
    rcx = v9809;

    // 0x14165ffb8: mov r8, rdi
    r8 = v9809;

    // 0x14165ffcf: mov rbx, rdx
    rbx = v9798;

    // 0x14165ffd2: xor rbx, rdi
    rbx = v9845;

    // 0x14165ffd9: mov rcx, rbx
    rcx = v9856;

    // 0x14165ffe0: mov r14, rbx
    r14 = v9856;

    // 0x14166003b: mov rsi, rdx
    rsi = v9798;

    // 0x14166003e: mov rbx, rdx
    rbx = v9798;

    // 0x141660041: xor rbx, rdi
    rbx = v9966;

    // 0x141660048: mov rcx, rbx
    rcx = v9979;

    // 0x14166004f: mov r14, rbx
    r14 = v9979;

    // 0x141660095: mov rdi, rsi
    rdi = v9968;

    // 0x141660098: xor rdi, rax
    rdi = v10082;

    // 0x14166009f: mov rcx, rdi
    rcx = v10093;

    // 0x1416600a6: mov r15, rdi
    r15 = v10093;

    // 0x1416600eb: mov r8, rsi
    r8 = v9968;

    // 0x1416600ee: mov rdi, rsi
    rdi = v9968;

    // 0x1416600f1: xor rdi, rax
    rdi = v10181;

    // 0x1416600f8: mov rcx, rdi
    rcx = v10194;

    // 0x1416600ff: mov r15, rdi
    r15 = v10194;

    // 0x141660109: mov rcx, qword ptr [r12]
    rcx = v8192;

    // 0x141660114: mov rcx, qword ptr [r12 + 0x30]
    rcx = v7496;

    // 0x141660120: mov rcx, qword ptr [r12 + 0x48]
    rcx = v7344;

    // 0x141660129: mov rcx, qword ptr [r12 + 0x50]
    rcx = v7537;

    // 0x141660135: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v7872;

    // 0x141660144: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v7364;

    // 0x141660150: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v7368;

    // 0x14166015f: mov rcx, qword ptr [r12 + 0x100]
    rcx = v7370;

    // 0x14166016e: mov rcx, qword ptr [r12 + 0x120]
    rcx = v7376;

    // 0x14166017d: mov rcx, qword ptr [r12 + 0x150]
    rcx = v7885;

    // 0x141660189: mov rcx, qword ptr [r12 + 0x158]
    rcx = v7531;

    // 0x1416601a8: mov rsi, rdx
    rsi = v10374;

    // 0x1416601c3: mov rdx, r8
    rdx = v10183;

    // 0x1416601c6: xor rdx, rax
    rdx = v10405;

    // 0x1416601cd: mov rcx, rdx
    rcx = v10416;

    // 0x1416601d4: mov rdi, rdx
    rdi = v10416;

    // 0x141660208: mov rax, rdx
    rax = v10483;

    // 0x141660218: mov rcx, rdx
    rcx = v10483;

    // 0x14166022e: add rdx, rcx
    rdx = v10524;

    // 0x141660235: add rdx, rax
    rdx = v10502;

    // 0x141660251: sub r9, r13
    r9 = v10563;

    // 0x141660254: add r13, rax
    r13 = v10561;

    // 0x141660257: mov r14, qword ptr [rbp - 0x88]
    r14 = v8403;

    // 0x14166025e: imul r9, r14
    r9 = v10582;

    // 0x14166030d: mov r13, qword ptr [rbp - 0x80]
    r13 = v8901;

    // 0x141660314: mov r12, qword ptr [rbp - 0x10]
    r12 = v9759;

    // 0x141660328: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10374;

    // 0x141660333: mov rdx, qword ptr [rbp - 8]
    rdx = v10563;

    // 0x141660337: sub rdx, rax
    rdx = v10907;

    // 0x141660341: add rax, rcx
    rax = v10917;

    // 0x141660344: imul rdx, r14
    rdx = v10909;

    // 0x141660403: mov r15, qword ptr [rbp - 0x38]
    r15 = v8274;

    // 0x141660407: mov rdx, r15
    rdx = v11237;

    // 0x141660431: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10275;

    // 0x141660438: mov rsi, r8
    rsi = v11278;

    // 0x14166044e: mov r14, qword ptr [rbp - 0x58]
    r14 = v8911;

    // 0x141660452: imul rcx, r14
    rcx = v11261;

    // 0x141660461: imul rax, r14
    rax = v11300;

    // 0x14166048e: mov r12, r11
    r12 = v10901;

    // 0x141660491: mov rax, r8
    rax = v11278;

    // 0x14166049e: add rsi, rcx
    rsi = v11379;

    // 0x1416604a1: mov rdi, qword ptr [rbp - 8]
    rdi = v10563;

    // 0x1416604a5: sub rdi, rcx
    rdi = v11397;

    // 0x1416604b8: sub r8, rcx
    r8 = v11416;

    // 0x1416604bb: mov rbx, qword ptr [rbp - 0x88]
    rbx = v8403;

    // 0x1416604c2: imul rdi, rbx
    rdi = v11399;

    // 0x1416604d9: imul rcx, r14
    rcx = v11456;

    // 0x141660501: mov r8, r13
    r8 = v10872;

    // 0x141660508: mov r11, rdi
    r11 = v11509;

    // 0x14166050b: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8426;

    // 0x141660512: mov rsi, r9
    rsi = v11513;

    // 0x141660525: mov r10, qword ptr [rbp - 0x90]
    r10 = v8373;

    // 0x14166052c: or r10, r11
    r10 = v11511;

    // 0x14166052f: imul rdi, r10
    rdi = v11527;

    // 0x141660543: mov rdi, qword ptr [rbp - 0x130]
    rdi = v10314;

    // 0x14166055b: mov rsi, r9
    rsi = v11513;

    // 0x14166056e: imul rdi, r10
    rdi = v11600;

    // 0x141660582: mov rdi, qword ptr [rbp - 0x148]
    rdi = v10262;

    // 0x14166059a: mov rsi, r9
    rsi = v11513;

    // 0x1416605ad: imul rdi, r10
    rdi = v11664;

    // 0x1416605c1: mov rdi, qword ptr [rbp - 0x128]
    rdi = v10301;

    // 0x1416605d9: mov rsi, r9
    rsi = v11513;

    // 0x1416605ec: imul rdi, r10
    rdi = v11728;

    // 0x141660600: mov rdi, qword ptr [rbp - 0x78]
    rdi = v10249;

    // 0x141660615: mov rsi, r9
    rsi = v11513;

    // 0x141660628: imul rdi, r10
    rdi = v11792;

    // 0x14166063c: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v9283;

    // 0x141660654: mov rsi, r9
    rsi = v11513;

    // 0x141660667: imul rdi, r10
    rdi = v11856;

    // 0x14166067b: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10353;

    // 0x141660690: mov rsi, r9
    rsi = v11513;

    // 0x1416606a3: imul rdi, r10
    rdi = v11920;

    // 0x1416606b7: mov rdi, qword ptr [rbp - 0x138]
    rdi = v10327;

    // 0x1416606cf: mov rsi, r9
    rsi = v11513;

    // 0x1416606e2: imul rdi, r10
    rdi = v11984;

    // 0x1416606f6: mov rdi, qword ptr [rbp - 0x70]
    rdi = v10340;

    // 0x14166072b: imul rsi, rbx
    rsi = v12046;

    // 0x14166073f: mov r13, r11
    r13 = v11511;

    // 0x141660749: imul rdx, r11
    rdx = v12085;

    // 0x14166075e: imul rdx, r14
    rdx = v12128;

    // 0x141660773: mov rcx, r9
    rcx = v11513;

    // 0x141660786: imul rsi, r10
    rsi = v12180;

    // 0x1416607a7: mov r11, r15
    r11 = v11237;

    // 0x1416607c5: mov r15, r8
    r15 = v11507;

    // 0x1416607cb: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9759;

    // 0x1416607f3: sub rsi, rcx
    rsi = v12282;

    // 0x141660813: imul rax, rbx
    rax = v12304;

    // 0x141660817: sub rsi, rcx
    rsi = v12321;

    // 0x14166081a: add rcx, rax
    rcx = v12329;

    // 0x141660820: mov r8, qword ptr [rbp - 8]
    r8 = v10563;

    // 0x141660831: imul r8, r13
    r8 = v12359;

    // 0x14166084c: mov r10, rax
    r10 = v12410;

    // 0x14166085c: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10275;

    // 0x141660876: imul rcx, rbx
    rcx = v12449;

    // 0x1416608ad: imul rsi, r14
    rsi = v12488;

    // 0x1416608c8: mov rcx, r9
    rcx = v11513;

    // 0x1416608db: imul r10, r14
    r10 = v12418;

    // 0x1416608ef: imul rdx, rax
    rdx = v12566;

    // 0x1416608fd: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8328;

    // 0x141660901: xor rdi, rax
    rdi = v12604;

    // 0x141660908: mov rcx, rdi
    rcx = v12615;

    // 0x14166090f: mov rsi, rdi
    rsi = v12615;

    // 0x14166094b: mov r11, qword ptr [rbp - 0x30]
    r11 = v8493;

    // 0x14166094f: mov rdi, r11
    rdi = v12701;

    // 0x141660952: xor rdi, rsi
    rdi = v12699;

    // 0x141660959: mov rcx, rdi
    rcx = v12712;

    // 0x141660960: mov rax, rdi
    rax = v12712;

    // 0x141660977: mov r8, r11
    r8 = v12701;

    // 0x14166097a: xor r8, rdi
    r8 = v12748;

    // 0x141660981: mov rcx, r8
    rcx = v12759;

    // 0x141660988: mov r9, r8
    r9 = v12759;

    // 0x1416609d2: mov r9, r11
    r9 = v12701;

    // 0x1416609d5: xor r9, r8
    r9 = v12860;

    // 0x1416609dc: mov rcx, r9
    rcx = v12871;

    // 0x1416609e3: mov r10, r9
    r10 = v12871;

    // 0x141660a04: mov rdi, rcx
    rdi = v12920;

    // 0x141660a18: mov r10, r11
    r10 = v12701;

    // 0x141660a1b: xor r10, r8
    r10 = v12940;

    // 0x141660a22: mov rcx, r10
    rcx = v12951;

    // 0x141660a25: mov r11, r10
    r11 = v12951;

    // 0x141660a55: mov rdi, rcx
    rdi = v13028;

    // 0x141660a62: mov r13, qword ptr [rbp - 0x60]
    r13 = v10288;

    // 0x141660a66: mov r10, r13
    r10 = v13034;

    // 0x141660a69: xor r10, r8
    r10 = t108;

    // 0x141660a6c: imul r10, r8
    r10 = t109;

    // 0x141660a70: mov rcx, r10
    rcx = v13045;

    // 0x141660a73: shr rcx, 0x3c
    rcx = t110;

    // 0x141660a77: mov rsi, r10
    rsi = v13045;

    // 0x141660a7a: shr rsi, 0x20
    rsi = t111;

    // 0x141660a7e: shr rsi, cl
    rsi = t112;

    // 0x141660a84: xor rsi, r10
    rsi = t113;

    // 0x141660a87: imul rsi, r8
    rsi = t114;

    // 0x141660a95: mov r10, r13
    r10 = v13034;

    // 0x141660a98: xor r10, r8
    r10 = t115;

    // 0x141660a9b: imul r10, r8
    r10 = t116;

    // 0x141660a9f: mov rcx, r10
    rcx = v13103;

    // 0x141660aa2: shr rcx, 0x3c
    rcx = t117;

    // 0x141660aa6: mov r11, r10
    r11 = v13103;

    // 0x141660aa9: shr r11, 0x20
    r11 = t118;

    // 0x141660aad: shr r11, cl
    r11 = t119;

    // 0x141660ab0: xor r11, r10
    r11 = t120;

    // 0x141660ab3: imul r11, r8
    r11 = t121;

    // 0x141660ab7: xor r11, rsi
    r11 = t122;

    // 0x141660ac4: xor r8, r11
    r8 = t123;

    // 0x141660ad1: mov rbx, r13
    rbx = v13034;

    // 0x141660ad4: xor rbx, r11
    rbx = t124;

    // 0x141660ad7: imul rbx, r11
    rbx = t125;

    // 0x141660adb: mov rcx, rbx
    rcx = v13170;

    // 0x141660ade: shr rcx, 0x3c
    rcx = t126;

    // 0x141660ae2: mov r10, rbx
    r10 = v13170;

    // 0x141660ae5: shr r10, 0x20
    r10 = t127;

    // 0x141660ae9: shr r10, cl
    r10 = t128;

    // 0x141660aec: xor r10, rbx
    r10 = t129;

    // 0x141660aef: imul r10, r11
    r10 = t130;

    // 0x141660af3: xor r10, rsi
    r10 = t131;

    // 0x141660b00: mov rbx, r13
    rbx = v13034;

    // 0x141660b03: xor rbx, r11
    rbx = t132;

    // 0x141660b06: imul rbx, r11
    rbx = t133;

    // 0x141660b0a: mov rcx, rbx
    rcx = v13228;

    // 0x141660b0d: shr rcx, 0x3c
    rcx = t134;

    // 0x141660b11: mov r14, rbx
    r14 = v13228;

    // 0x141660b14: shr r14, 0x20
    r14 = t135;

    // 0x141660b18: shr r14, cl
    r14 = t136;

    // 0x141660b25: xor rcx, r10
    rcx = t137;

    // 0x141660b28: or rcx, r8
    rcx = t138;

    // 0x141660b2b: xor r14, rbx
    r14 = t139;

    // 0x141660b2e: imul r14, r11
    r14 = t140;

    // 0x141660b32: xor r14, rsi
    r14 = t141;

    // 0x141660b3f: xor r10, r14
    r10 = t142;

    // 0x141660b46: mov r12, rdi
    r12 = v13074;

    // 0x141660b53: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8403;

    // 0x141660b6b: sub r8, rdx
    r8 = v13339;

    // 0x141660b6e: imul r8, r9
    r8 = v13341;

    // 0x141660b75: or r10, rcx
    r10 = t143;

    // 0x141660b78: sete r14b
    r14 = t144;

    // 0x141660b86: mov r11, r13
    r11 = v13034;

    // 0x141660b89: xor r11, r10
    r11 = t145;

    // 0x141660b8c: imul r11, r10
    r11 = t146;

    // 0x141660b90: mov rcx, r11
    rcx = v13380;

    // 0x141660b93: shr rcx, 0x3c
    rcx = t147;

    // 0x141660b97: mov rbx, r11
    rbx = v13380;

    // 0x141660b9a: shr rbx, 0x20
    rbx = t148;

    // 0x141660b9e: shr rbx, cl
    rbx = t149;

    // 0x141660ba1: xor rbx, r11
    rbx = t150;

    // 0x141660ba4: imul rbx, r10
    rbx = t151;

    // 0x141660ba8: xor rbx, rsi
    rbx = t152;

    // 0x141660bab: add r8, rdx
    r8 = v13349;

    // 0x141660bae: sub rbx, r8
    rbx = t153;

    // 0x141660bbb: add rdx, rbx
    rdx = t154;

    // 0x141660bbe: and r14d, edi
    r14 = t155;

    // 0x141660bc1: imul rdx, r14
    rdx = t156;

    // 0x141660bc5: mov r13, r14
    r13 = v13454;

    // 0x141660bc8: add rdx, r8
    rdx = t157;

    // 0x141660bd6: mov r9, qword ptr [rbp - 0x108]
    r9 = v11511;

    // 0x141660bef: mov r14, qword ptr [rbp - 0x120]
    r14 = v8944;

    // 0x141660bf6: mov r8, r14
    r8 = v13508;

    // 0x141660bf9: xor r8, rsi
    r8 = v13506;

    // 0x141660c00: mov rcx, r8
    rcx = v13519;

    // 0x141660c07: mov r10, r8
    r10 = v13519;

    // 0x141660c0e: shr r10, cl
    r10 = v13534;

    // 0x141660c1f: mov r8, r10
    r8 = v13559;

    // 0x141660c36: sub rsi, rdx
    rsi = t158;

    // 0x141660c3d: imul rsi, r9
    rsi = v13590;

    // 0x141660c41: sub r8, rdx
    r8 = t159;

    // 0x141660c44: sub r8, rsi
    r8 = t160;

    // 0x141660c51: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v9283;

    // 0x141660c58: xor rbx, r11
    rbx = t161;

    // 0x141660c5b: imul rbx, r11
    rbx = t162;

    // 0x141660c5f: mov rcx, rbx
    rcx = v13631;

    // 0x141660c62: shr rcx, 0x3c
    rcx = t163;

    // 0x141660c66: mov r10, rbx
    r10 = v13631;

    // 0x141660c69: shr r10, 0x20
    r10 = t164;

    // 0x141660c6d: shr r10, cl
    r10 = t165;

    // 0x141660c7a: add rcx, r8
    rcx = t166;

    // 0x141660c7d: xor r10, rbx
    r10 = t167;

    // 0x141660c80: imul r10, r11
    r10 = t168;

    // 0x141660c84: xor r10, qword ptr [rbp - 0xb8]
    r10 = t169;

    // 0x141660c93: lea r8, [rsi + rcx]
    r8 = v13600;

    // 0x141660c97: add r8, rdx
    r8 = t170;

    // 0x141660c9a: sub r10, rdx
    r10 = t171;

    // 0x141660c9d: sub r10, rsi
    r10 = t172;

    // 0x141660ca0: sub r10, rcx
    r10 = v13721;

    // 0x141660cad: sub rcx, r8
    rcx = t173;

    // 0x141660cb0: add r8, qword ptr [rbp - 0x140]
    r8 = t174;

    // 0x141660cb7: mov r11, qword ptr [rbp - 0x110]
    r11 = v9623;

    // 0x141660cbe: imul rcx, r11
    rcx = v13739;

    // 0x141660cc2: add r8, rcx
    r8 = t175;

    // 0x141660cc5: sub r10, rcx
    r10 = t176;

    // 0x141660cd2: add rcx, r10
    rcx = t177;

    // 0x141660cd5: mov r10, qword ptr [rbp - 0x118]
    r10 = v9605;

    // 0x141660cdc: imul rcx, r10
    rcx = t178;

    // 0x141660ce0: add rcx, r8
    rcx = t179;

    // 0x141660cf4: mov rsi, r14
    rsi = v13508;

    // 0x141660cf7: sub rcx, r14
    rcx = v13814;

    // 0x141660d2c: sub rdx, rsi
    rdx = v13852;

    // 0x141660d2f: mov r8, rsi
    r8 = v13821;

    // 0x141660d32: sub rdx, r14
    rdx = v13875;

    // 0x141660d35: mov rbx, qword ptr [rbp - 8]
    rbx = v13321;

    // 0x141660d39: imul rdx, rbx
    rdx = v13885;

    // 0x141660d46: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11331;

    // 0x141660d51: sub rsi, rcx
    rsi = v13918;

    // 0x141660d54: lea r8, [rcx + rdx]
    r8 = v13895;

    // 0x141660d58: add r14, rdx
    r14 = v13895;

    // 0x141660d5e: mov r12, r13
    r12 = v13465;

    // 0x141660d65: or rdi, r13
    rdi = v13465;

    // 0x141660d68: mov rdx, rdi
    rdx = v13966;

    // 0x141660d6b: mov r13, r9
    r13 = v13598;

    // 0x141660d6e: or rdx, r9
    rdx = t180;

    // 0x141660d74: imul rdx, r14
    rdx = t181;

    // 0x141660d78: add r8, rdx
    r8 = t182;

    // 0x141660d7b: sub rsi, rdx
    rsi = t183;

    // 0x141660d7e: sub r14, rdx
    r14 = t184;

    // 0x141660d81: imul rsi, r11
    rsi = v14004;

    // 0x141660d85: add r8, rsi
    r8 = t185;

    // 0x141660d88: mov rcx, r14
    rcx = v14012;

    // 0x141660d92: mov r14, r10
    r14 = v13787;

    // 0x141660d95: add rcx, r8
    rcx = v14024;

    // 0x141660d9f: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v10236;

    // 0x141660da6: mov r8, qword ptr [rbp - 0x68]
    r8 = v11468;

    // 0x141660daa: sub rcx, r8
    rcx = v14067;

    // 0x141660dad: mov rsi, rbx
    rsi = v13893;

    // 0x141660dbf: mov r10, qword ptr [rbp - 0x180]
    r10 = v12847;

    // 0x141660dc9: mov rax, rsi
    rax = v14081;

    // 0x141660dcc: or rax, rdi
    rax = t186;

    // 0x141660dd6: or rax, r10
    rax = v14115;

    // 0x141660dd9: mov rdx, r12
    rdx = v13953;

    // 0x141660ddc: or rdx, rbx
    rdx = t187;

    // 0x141660ddf: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v10053;

    // 0x141660de6: or rdx, rsi
    rdx = t188;

    // 0x141660de9: mov r12, qword ptr [rbp - 0xf8]
    r12 = v10166;

    // 0x141660df0: or rsi, r12
    rsi = v14149;

    // 0x141660df3: mov rbx, qword ptr [rbp - 0x1b0]
    rbx = v9953;

    // 0x141660dfd: or rsi, rax
    rsi = t189;

    // 0x141660e04: mov r9, qword ptr [rbp - 0x70]
    r9 = v10340;

    // 0x141660e08: sub r9, r8
    r9 = v14187;

    // 0x141660e0b: sub r9, rsi
    r9 = v14189;

    // 0x141660e0e: sub rcx, rsi
    rcx = v14071;

    // 0x141660e15: imul r9, r11
    r9 = v14197;

    // 0x141660e19: add rax, r9
    rax = v14215;

    // 0x141660e1c: sub rcx, r9
    rcx = t190;

    // 0x141660e1f: imul rcx, r14
    rcx = t191;

    // 0x141660e23: add rcx, rax
    rcx = t192;

    // 0x141660e37: imul rax, qword ptr [rbp - 0xd0]
    rax = t193;

    // 0x141660e49: add rcx, rax
    rcx = t194;

    // 0x141660e4c: imul rcx, qword ptr [rbp - 0x78]
    rcx = t195;

    // 0x141660e66: mov rax, qword ptr [rbp - 0x90]
    rax = v8373;

    // 0x141660e6d: or rax, rcx
    rax = v14291;

    // 0x141660e7e: or rax, r13
    rax = v13975;

    // 0x141660e84: or rax, r14
    rax = t196;

    // 0x141660e87: or rax, rdi
    rax = t197;

    // 0x141660ea4: imul rax, rsi
    rax = t198;

    // 0x141660eb9: add rsi, rax
    rsi = t199;

    // 0x141660ec3: or rdx, r10
    rdx = v14151;

    // 0x141660ec6: mov rax, r12
    rax = v14158;

    // 0x141660ecc: or rax, rdx
    rax = t200;

    // 0x141660ecf: mov rdx, rax
    rdx = v14444;

    // 0x141660ee9: mov rax, qword ptr [rbp - 0x60]
    rax = v10288;

    // 0x141660eed: imul rsi, rax
    rsi = t201;

    // 0x141660ef1: sub rax, rcx
    rax = t202;

    // 0x141660ef8: mov rdi, rcx
    rdi = v14455;

    // 0x141660f0c: add rax, r10
    rax = t203;

    // 0x141660f0f: imul rdx, rax
    rdx = t204;

    // 0x141660f1a: mov r8, qword ptr [rbp - 0x18]
    r8 = v11331;

    // 0x141660f21: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10353;

    // 0x141660f25: or eax, ecx
    rax = t205;

    // 0x141660f27: lea r14d, [r8 + rcx]
    r14 = t206;

    // 0x141660f2b: mov r9, rcx
    r9 = v14531;

    // 0x141660f2e: mov ebx, r14d
    rbx = t206;

    // 0x141660f34: mov rax, qword ptr [rbp - 0x28]
    rax = v13499;

    // 0x141660f38: or rax, r13
    rax = v13975;

    // 0x141660f3f: sub r10, rdx
    r10 = t207;

    // 0x141660f42: mov r13, r10
    r13 = v14576;

    // 0x141660f45: sub r13, rdi
    r13 = t208;

    // 0x141660f48: add rsi, r13
    rsi = t209;

    // 0x141660f4b: imul rsi, rax
    rsi = v14594;

    // 0x141660f5d: and ebx, edi
    rbx = t210;

    // 0x141660f62: mov rdx, r9
    rdx = v14544;

    // 0x141660f65: shr rdx, 0x1c
    rdx = t211;

    // 0x141660f69: mov rax, r8
    rax = v14527;

    // 0x141660f76: lea r11d, [rax + rdx]
    r11 = t212;

    // 0x141660f7a: or eax, edx
    rax = t213;

    // 0x141660f80: seta sil
    rsi = t214;

    // 0x141660f89: seta cl
    rcx = t215;

    // 0x141660f8c: mov r9, qword ptr [rbp - 0x10]
    r9 = v12381;

    // 0x141660f90: mov rbx, qword ptr [rbp - 0x190]
    rbx = v12526;

    // 0x141660f97: mov r15, qword ptr [rbp - 0x188]
    r15 = v12574;

    // 0x141660fa2: add r11d, esi
    r11 = t216;

    // 0x141660fa5: mov r9d, r11d
    r9 = t216;

    // 0x141660fa8: and r9d, edi
    r9 = t217;

    // 0x141660fab: sub r11d, eax
    r11 = t218;

    // 0x141660fae: sub r11d, ecx
    r11 = t219;

    // 0x141660fb1: and edi, r11d
    rdi = t220;

    // 0x141660fb4: shl r11, 0x1c
    r11 = t221;

    // 0x141660fb8: or r14, r11
    r14 = v14777;

    // 0x141660fbb: mov r11, qword ptr [rbp - 0x40]
    r11 = v10353;

    // 0x141660fbf: shr r11, 0x38
    r11 = t222;

    // 0x141660fce: or bl, r11b
    rbx = t223;

    // 0x141660fd4: mov r11, qword ptr [rbp - 0x80]
    r11 = v8901;

    // 0x141660ff2: mov r15, qword ptr [rbp - 0xb0]
    r15 = v12652;

    // 0x141661004: add edx, esi
    rdx = t224;

    // 0x14166100c: sete dl
    rdx = t225;

    // 0x14166100f: and sil, dl
    rsi = t226;

    // 0x141661012: or sil, byte ptr [rbp - 0x10]
    rsi = t227;

    // 0x141661019: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v8155;

    // 0x141661020: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13793;

    // 0x141661028: mov rdx, qword ptr [rbp - 0x168]
    rdx = v14048;

    // 0x141661034: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v14239;

    // 0x141661040: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v14274;

    // 0x14166104c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v14409;

    // 0x14166105b: seta dl
    rdx = t228;

    // 0x14166105e: add eax, ecx
    rax = t229;

    // 0x141661060: neg eax
    rax = t230;

    // 0x141661067: sete al
    rax = t231;

    // 0x14166106a: and cl, al
    rcx = t232;

    // 0x14166106c: or cl, dl
    rcx = t233;

    // 0x14166106e: add cl, byte ptr [rbp - 0x18]
    rcx = t234;

    // 0x141661071: mov eax, ecx
    rax = t235;

    // 0x141661073: mul bl
    rax = t236;

    // 0x141661075: add r8b, byte ptr [rbp - 0x40]
    r8 = t237;

    // 0x141661079: add r8b, sil
    r8 = t238;

    // 0x141661086: and rcx, r14
    rcx = t239;

    // 0x141661089: add r8b, al
    r8 = t240;

    // 0x14166108c: movzx eax, r8b
    rax = t241;

    // 0x141661090: shl rax, 0x38
    rax = t242;

    // 0x141661094: add rcx, rax
    rcx = t243;

    // 0x141661097: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14602;

    // 0x14166109b: sub r13, rdx
    r13 = t244;

    // 0x14166109e: add r13, rcx
    r13 = t245;

    // 0x1416610a1: add r10, qword ptr [rbp - 0x70]
    r10 = t246;

    // 0x1416610a5: mov rax, qword ptr [rbp - 0xf8]
    rax = v14512;

    // 0x1416610ac: add rax, qword ptr [rbp - 0xd8]
    rax = t247;

    // 0x1416610b3: sub r10, rdx
    r10 = t248;

    // 0x1416610b6: add rax, rdx
    rax = t249;

    // 0x1416610b9: mov r14, qword ptr [rbp - 0x110]
    r14 = v9623;

    // 0x1416610c0: imul r13, r14
    r13 = v15099;

    // 0x1416610c4: sub r10, r13
    r10 = t250;

    // 0x1416610c7: add rax, r13
    rax = t251;

    // 0x1416610ca: mov rcx, rax
    rcx = v15155;

    // 0x1416610d7: add rax, rcx
    rax = t252;

    // 0x1416610da: mov r13, qword ptr [rbp - 0x118]
    r13 = v9605;

    // 0x1416610e1: imul r10, r13
    r10 = t253;

    // 0x1416610e5: add rax, r10
    rax = t254;

    // 0x1416610fa: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v8822;

    // 0x141661113: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v10772;

    // 0x141661128: mov rbx, qword ptr [rbp - 0x178]
    rbx = v13074;

    // 0x141661133: sub rcx, r10
    rcx = v15210;

    // 0x141661136: mov r9, qword ptr [rbp - 0xb8]
    r9 = v13852;

    // 0x141661140: imul r9, qword ptr [rbp - 8]
    r9 = v15255;

    // 0x14166114f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8901;

    // 0x141661159: mov r8, qword ptr [rbp - 0x1e0]
    r8 = v8276;

    // 0x141661160: add rcx, r8
    rcx = v15245;

    // 0x141661166: mov rsi, rcx
    rsi = v15296;

    // 0x141661169: mov r15, qword ptr [rbp - 0x20]
    r15 = v13465;

    // 0x14166116d: imul rsi, r15
    rsi = t255;

    // 0x141661174: sub rdx, rsi
    rdx = t256;

    // 0x141661181: add rdi, rdx
    rdi = t257;

    // 0x141661184: add r10, rax
    r10 = v15204;

    // 0x14166118a: sub rcx, rsi
    rcx = t258;

    // 0x14166118d: add r10, rsi
    r10 = t259;

    // 0x141661190: mov r9, qword ptr [rbp - 0x38]
    r9 = v14558;

    // 0x141661194: imul rdi, r9
    rdi = v15330;

    // 0x141661198: sub rcx, rdi
    rcx = t260;

    // 0x14166119b: add r10, rdi
    r10 = t261;

    // 0x14166119e: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v9638;

    // 0x1416611a5: imul rcx, r11
    rcx = t262;

    // 0x1416611a9: add r10, rcx
    r10 = t263;

    // 0x1416611b4: mov rdx, qword ptr [rbp - 0x1a0]
    rdx = v11215;

    // 0x1416611bb: or rdx, qword ptr [rbp - 0x78]
    rdx = v14291;

    // 0x1416611c2: mov rcx, qword ptr [rbp - 0x128]
    rcx = v10301;

    // 0x1416611c9: sub rcx, rax
    rcx = v15428;

    // 0x1416611cc: or rdx, r13
    rdx = v15175;

    // 0x1416611cf: imul rcx, rdx
    rcx = t264;

    // 0x1416611d3: add rcx, rax
    rcx = v15445;

    // 0x1416611de: mov rax, qword ptr [rbp - 0x130]
    rax = v10314;

    // 0x1416611e5: mov rcx, qword ptr [rbp - 0x198]
    rcx = v11314;

    // 0x1416611ec: sub rax, rcx
    rax = v15468;

    // 0x1416611ef: imul rax, rdx
    rax = t265;

    // 0x1416611f3: add rax, rcx
    rax = v15480;

    // 0x1416611fe: mov rax, qword ptr [rbp - 0x1c0]
    rax = v9896;

    // 0x141661217: mov r8, qword ptr [rbp - 0xe0]
    r8 = v9283;

    // 0x14166121e: mov rdx, r8
    rdx = v15518;

    // 0x141661221: and rdx, rcx
    rdx = t266;

    // 0x141661224: lea rax, [r8 - 0xa8]
    rax = t267;

    // 0x14166122b: and rax, rcx
    rax = t268;

    // 0x14166122e: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8944;

    // 0x141661235: mov r10, qword ptr [rbp - 0x138]
    r10 = v10327;

    // 0x14166123c: sub r10, rdi
    r10 = v15540;

    // 0x14166123f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v14311;

    // 0x141661246: or rcx, r15
    rcx = v15306;

    // 0x141661249: imul rcx, r10
    rcx = t269;

    // 0x14166124d: mov rsi, rcx
    rsi = v15559;

    // 0x141661250: shr r8, 0x28
    r8 = t270;

    // 0x141661257: adc r8d, -1
    r8 = t271;

    // 0x14166125b: shl r8, 0x28
    r8 = t272;

    // 0x14166125f: sub rax, rdi
    rax = v15531;

    // 0x141661262: add rax, r8
    rax = t273;

    // 0x141661265: sub rax, rcx
    rax = t274;

    // 0x141661268: imul rax, r9
    rax = v15612;

    // 0x14166126c: add rcx, rdi
    rcx = v15559;

    // 0x14166126f: mov rdx, r10
    rdx = v15542;

    // 0x141661272: sub rdx, rsi
    rdx = t275;

    // 0x141661275: add rcx, rax
    rcx = t276;

    // 0x141661278: sub rdx, rax
    rdx = t277;

    // 0x14166127b: imul rdx, r11
    rdx = t278;

    // 0x14166127f: add rdx, rcx
    rdx = t279;

    // 0x14166128a: mov rax, qword ptr [rbp - 0x1d0]
    rax = v9915;

    // 0x141661299: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v8289;

    // 0x1416612a0: mov rcx, qword ptr [rbp - 0x1e8]
    rcx = v8302;

    // 0x1416612a7: sub rcx, rsi
    rcx = v15696;

    // 0x1416612bb: mov r10, rbx
    r10 = v15239;

    // 0x1416612c8: sub rcx, rax
    rcx = v15722;

    // 0x1416612cb: mov rdx, rcx
    rdx = v15724;

    // 0x1416612ce: sub rdx, rsi
    rdx = v15732;

    // 0x1416612d1: add rdx, qword ptr [rbp - 0x68]
    rdx = v15734;

    // 0x1416612d5: add rax, rsi
    rax = v15694;

    // 0x1416612d8: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v14115;

    // 0x1416612df: imul rsi, rcx
    rsi = t280;

    // 0x1416612e3: sub rdx, rsi
    rdx = t281;

    // 0x1416612e6: sub rcx, rsi
    rcx = t282;

    // 0x1416612e9: add rax, rsi
    rax = v15760;

    // 0x1416612ec: imul rdx, r14
    rdx = v15764;

    // 0x1416612f0: mov r15, r14
    r15 = v15141;

    // 0x1416612f3: sub rcx, rdx
    rcx = t283;

    // 0x1416612f6: add rax, rdx
    rax = t284;

    // 0x141661303: add rdx, rax
    rdx = t285;

    // 0x141661306: imul rcx, r13
    rcx = t286;

    // 0x14166130a: add rdx, rcx
    rdx = t287;

    // 0x14166131e: mov rdx, qword ptr [rbp - 0x80]
    rdx = v8901;

    // 0x141661334: mov r8, qword ptr [rbp - 0x140]
    r8 = v10223;

    // 0x14166133e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8403;

    // 0x141661375: mov r9, qword ptr [rbp - 0x148]
    r9 = v10262;

    // 0x14166137c: sub r9d, eax
    r9 = t288;

    // 0x14166137f: sub r9d, edx
    r9 = t289;

    // 0x141661384: imul r9d, ebx
    r9 = t289;

    // 0x141661388: add r9d, edx
    r9 = t290;

    // 0x14166139d: mov r14, qword ptr [rbp - 0xf0]
    r14 = v10275;

    // 0x1416613f1: mov r9, qword ptr [rbp - 0xa0]
    r9 = v13975;

    // 0x141661417: mov r11, qword ptr [rbp - 0x28]
    r11 = v13499;

    // 0x14166141f: mov rdx, r8
    rdx = v15877;

    // 0x141661428: add rdx, rcx
    rdx = v16180;

    // 0x14166146d: add rdx, rsi
    rdx = v16231;

    // 0x141661470: imul rdx, qword ptr [rbp - 8]
    rdx = v16233;

    // 0x141661485: imul rdi, qword ptr [rbp - 0x20]
    rdi = t291;

    // 0x14166148a: sub rsi, rdi
    rsi = t292;

    // 0x141661497: add r8, rsi
    r8 = t293;

    // 0x14166149a: imul r8, r9
    r8 = v16277;

    // 0x14166149e: sub rsi, r8
    rsi = t294;

    // 0x1416614ab: add r9, rsi
    r9 = t295;

    // 0x1416614b2: sub rsi, r9
    rsi = v16289;

    // 0x1416614bf: add r10, rsi
    r10 = t296;

    // 0x1416614c2: imul r10, r15
    r10 = v16321;

    // 0x1416614c6: sub rsi, r10
    rsi = t297;

    // 0x1416614d3: add r11, rsi
    r11 = t298;

    // 0x1416614d6: imul r11, r13
    r11 = t299;

    // 0x1416614da: add rax, r14
    rax = v15993;

    // 0x1416614e0: add rax, rdi
    rax = t300;

    // 0x1416614e3: add rax, r8
    rax = t301;

    // 0x1416614e6: add rax, r9
    rax = v16379;

    // 0x1416614e9: add rax, r10
    rax = t302;

    // 0x1416614ec: add rax, r11
    rax = t303;

    // 0x1416614ef: add rax, rcx
    rax = t304;

    // 0x1416614f2: add rax, qword ptr [rbp - 0x30]
    rax = t305;

    // 0x1416614fd: pop rbp
    rbp = v7376;

    // 0x1403cb3cf: mov rsp, r12
    rsp = v14912;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14927;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14940;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v14953;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7537;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7534;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15181;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15398;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15449;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15484;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v15503;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15662;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v15681;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7885;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7531;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15824;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16459;

    // 0x14014ff7b: mov rax, rcx
    rax = v16453;

    // 0x14014ff88: mov r10, rsi
    r10 = v16587;

    // 0x14014ff8b: imul r10, r8
    r10 = t306;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16595;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t307;

    // 0x14014ff96: mov rcx, r10
    rcx = v16595;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t308;

    // 0x14014ff9d: shr rbx, cl
    rbx = t309;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16509;

    // 0x14014ffa3: xor rbx, r10
    rbx = t310;

    // 0x14014ffa6: imul rbx, r8
    rbx = t311;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t312;

    // 0x14014ffad: shl rax, 0x30
    rax = t313;

    // 0x14014ffb1: or rax, r9
    rax = t314;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t315;

    // 0x14014ffc9: neg rcx
    rcx = t316;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t317;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t318;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t319;

    // 0x14014fff8: imul rdx, rbx
    rdx = t320;

    // 0x140150003: sub r9, rdx
    r9 = t321;

    // 0x140150006: mov rdx, rax
    rdx = v16651;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t322;
    *(uint8_t*)0x7fff001fee4e = t323;
    *(uint8_t*)0x7fff001fee4d = t324;
    *(uint8_t*)0x7fff001fee4c = t325;
    *(uint8_t*)0x7fff001fee4b = t326;
    *(uint8_t*)0x7fff001fee4a = t327;
    *(uint8_t*)0x7fff001fee49 = t328;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t329;
    *(uint8_t*)0x7fff001fee76 = t330;
    *(uint8_t*)0x7fff001fee75 = t331;
    *(uint8_t*)0x7fff001fee74 = t332;
    *(uint8_t*)0x7fff001fee73 = t333;
    *(uint8_t*)0x7fff001fee72 = t334;
    *(uint8_t*)0x7fff001fee71 = t335;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t336;
    *(uint8_t*)0x7fff001fee96 = t337;
    *(uint8_t*)0x7fff001fee95 = t338;
    *(uint8_t*)0x7fff001fee94 = t339;
    *(uint8_t*)0x7fff001fee93 = t340;
    *(uint8_t*)0x7fff001fee92 = t341;
    *(uint8_t*)0x7fff001fee91 = t342;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t343;
    *(uint8_t*)0x7fff001feece = t344;
    *(uint8_t*)0x7fff001feecd = t345;
    *(uint8_t*)0x7fff001feecc = t346;
    *(uint8_t*)0x7fff001feecb = t347;
    *(uint8_t*)0x7fff001feeca = t348;
    *(uint8_t*)0x7fff001feec9 = t349;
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
    *(uint8_t*)0x7fff001fee27 = t350;
    *(uint8_t*)0x7fff001fee26 = t351;
    *(uint8_t*)0x7fff001fee25 = t352;
    *(uint8_t*)0x7fff001fee24 = t353;
    *(uint8_t*)0x7fff001fee23 = t354;
    *(uint8_t*)0x7fff001fee22 = t355;
    *(uint8_t*)0x7fff001fee21 = t356;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t357;
    *(uint8_t*)0x7fff001fef2e = t358;
    *(uint8_t*)0x7fff001fef2d = t359;
    *(uint8_t*)0x7fff001fef2c = t360;
    *(uint8_t*)0x7fff001fef2b = t361;
    *(uint8_t*)0x7fff001fef2a = t362;
    *(uint8_t*)0x7fff001fef29 = t363;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t364;
    *(uint8_t*)0x7fff001fef3e = t365;
    *(uint8_t*)0x7fff001fef3d = t366;
    *(uint8_t*)0x7fff001fef3c = t367;
    *(uint8_t*)0x7fff001fef3b = t368;
    *(uint8_t*)0x7fff001fef3a = t369;
    *(uint8_t*)0x7fff001fef39 = t370;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t371;
    *(uint8_t*)0x7fff001fef46 = t372;
    *(uint8_t*)0x7fff001fef45 = t373;
    *(uint8_t*)0x7fff001fef44 = t374;
    *(uint8_t*)0x7fff001fef43 = t375;
    *(uint8_t*)0x7fff001fef42 = t376;
    *(uint8_t*)0x7fff001fef41 = t377;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t378;
    *(uint8_t*)0x7fff001fef66 = t379;
    *(uint8_t*)0x7fff001fef65 = t380;
    *(uint8_t*)0x7fff001fef64 = t381;
    *(uint8_t*)0x7fff001fef63 = t382;
    *(uint8_t*)0x7fff001fef62 = t383;
    *(uint8_t*)0x7fff001fef61 = t384;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t385;
    *(uint8_t*)0x7fff001fef96 = t386;
    *(uint8_t*)0x7fff001fef95 = t387;
    *(uint8_t*)0x7fff001fef94 = t388;
    *(uint8_t*)0x7fff001fef93 = t389;
    *(uint8_t*)0x7fff001fef92 = t390;
    *(uint8_t*)0x7fff001fef91 = t391;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t392;
    *(uint8_t*)0x7fff001fef9e = t393;
    *(uint8_t*)0x7fff001fef9d = t394;
    *(uint8_t*)0x7fff001fef9c = t395;
    *(uint8_t*)0x7fff001fef9b = t396;
    *(uint8_t*)0x7fff001fef9a = t397;
    *(uint8_t*)0x7fff001fef99 = t398;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t399;
    *(uint8_t*)0x7fff001fefb6 = t400;
    *(uint8_t*)0x7fff001fefb5 = t401;
    *(uint8_t*)0x7fff001fefb4 = t402;
    *(uint8_t*)0x7fff001fefb3 = t403;
    *(uint8_t*)0x7fff001fefb2 = t404;
    *(uint8_t*)0x7fff001fefb1 = t405;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403a8f5d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14022765a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14022766b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14146c8d0: push rbp
    *(uint8_t*)0x7fff001fee37 = t378;
    *(uint8_t*)0x7fff001fee36 = t379;
    *(uint8_t*)0x7fff001fee35 = t380;
    *(uint8_t*)0x7fff001fee34 = t381;
    *(uint8_t*)0x7fff001fee33 = t382;
    *(uint8_t*)0x7fff001fee32 = t383;
    *(uint8_t*)0x7fff001fee31 = t384;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14146c8fe: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14146c979: cmp r8, rsi
    *(bytes<0>*)<sym> = v2913;

    // 0x14146c982: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14146c987: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x14146c9a3: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3032;

    // 0x14146c9b4: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3e21a9bde2dd8f4f;

    // 0x14146c9c8: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3e21a9bde2dd8f50;

    // 0x14146c9ee: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x14146ca5e: cmp r9, r10
    *(bytes<0>*)<sym> = 0xec5e235fadb3f464;

    // 0x14146caec: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v3085;

    // 0x14146caf9: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3242;

    // 0x14146cb04: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3458;

    // 0x14146cb77: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3603;

    // 0x14146cb88: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3015;

    // 0x14146cbc3: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3691;

    // 0x14146ccf0: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9145781ef4ddca80;

    // 0x14146ccfa: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4053;

    // 0x14146cd02: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t406;
    *(uint8_t*)0x7fff001fed46 = t407;
    *(uint8_t*)0x7fff001fed45 = t408;
    *(uint8_t*)0x7fff001fed44 = t409;
    *(uint8_t*)0x7fff001fed43 = t410;
    *(uint8_t*)0x7fff001fed42 = t411;
    *(uint8_t*)0x7fff001fed41 = t412;
    *(uint64_t*)0x7fff001fed40 = v4066;

    // 0x14146cd0d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t413;
    *(uint8_t*)0x7fff001fedc6 = t414;
    *(uint8_t*)0x7fff001fedc5 = t415;
    *(uint8_t*)0x7fff001fedc4 = t416;
    *(uint8_t*)0x7fff001fedc3 = t417;
    *(uint8_t*)0x7fff001fedc2 = t418;
    *(uint8_t*)0x7fff001fedc1 = t419;
    *(uint64_t*)0x7fff001fedc0 = v4079;

    // 0x14146cd18: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t420;
    *(uint8_t*)0x7fff001fed9e = t421;
    *(uint8_t*)0x7fff001fed9d = t422;
    *(uint8_t*)0x7fff001fed9c = t423;
    *(uint8_t*)0x7fff001fed9b = t424;
    *(uint8_t*)0x7fff001fed9a = t425;
    *(uint8_t*)0x7fff001fed99 = t426;
    *(uint64_t*)0x7fff001fed98 = v4092;

    // 0x14146cd1f: mov ecx, dword ptr [rdx + 0xf8]
    *(bytes<0>*)<sym> = t427;

    // 0x14146cd25: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t428;
    *(uint8_t*)0x7fff001fed56 = t429;
    *(uint8_t*)0x7fff001fed55 = t430;
    *(uint8_t*)0x7fff001fed54 = t431;
    *(uint8_t*)0x7fff001fed53 = t368;
    *(uint8_t*)0x7fff001fed52 = t369;
    *(uint8_t*)0x7fff001fed51 = t370;
    *(uint64_t*)0x7fff001fed50 = v4106;

    // 0x14146cd33: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t432;
    *(uint8_t*)0x7fff001fed36 = t433;
    *(uint8_t*)0x7fff001fed35 = t434;
    *(uint8_t*)0x7fff001fed34 = t435;
    *(uint8_t*)0x7fff001fed33 = t436;
    *(uint8_t*)0x7fff001fed32 = t437;
    *(uint8_t*)0x7fff001fed31 = t438;
    *(uint64_t*)0x7fff001fed30 = v4119;

    // 0x14146cd41: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v4132;

    // 0x14146cd4c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t446;
    *(uint8_t*)0x7fff001fedb6 = t447;
    *(uint8_t*)0x7fff001fedb5 = t448;
    *(uint8_t*)0x7fff001fedb4 = t449;
    *(uint8_t*)0x7fff001fedb3 = t450;
    *(uint8_t*)0x7fff001fedb2 = t451;
    *(uint8_t*)0x7fff001fedb1 = t452;
    *(uint64_t*)0x7fff001fedb0 = v4145;

    // 0x14146cd57: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t453;
    *(uint8_t*)0x7fff001fed2e = t454;
    *(uint8_t*)0x7fff001fed2d = t455;
    *(uint8_t*)0x7fff001fed2c = t456;
    *(uint8_t*)0x7fff001fed2b = t457;
    *(uint8_t*)0x7fff001fed2a = t458;
    *(uint8_t*)0x7fff001fed29 = t459;
    *(uint64_t*)0x7fff001fed28 = v4158;

    // 0x14146cd69: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4173;

    // 0x14146cd88: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4194;

    // 0x14146cda3: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4229;

    // 0x14146ce7c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4481;

    // 0x14146cecb: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x58d4855c9c872614;

    // 0x14146ceff: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v4637;

    // 0x14146cf13: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4498;

    // 0x14146cf8c: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v4818;

    // 0x14146cfa1: mov qword ptr [rbp - 0xd8], r12
    *(uint64_t*)0x7fff001fed58 = v4263;

    // 0x14146cfb8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4875;

    // 0x14146cfc0: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v4888;

    // 0x14146cfd6: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xcf2cceedb8980ff4;

    // 0x14146cfde: mov dword ptr [rbp - 0xac], ecx
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x14146d024: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x454450bede648963;

    // 0x14146d02c: mov dword ptr [rbp - 0xa8], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x14146d06e: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1606a7dd9ac2f439;

    // 0x14146d079: mov dword ptr [rbp - 0xa4], edx
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x14146d088: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5123;

    // 0x14146d0be: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v5194;

    // 0x14146d15b: cmp r11, rcx
    *(bytes<0>*)<sym> = t460;

    // 0x14146d19f: cmp r11, rcx
    *(bytes<0>*)<sym> = t461;

    // 0x14146d1b7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5478;

    // 0x14146d1fc: mov qword ptr [rcx + r14], rbx
    *(uint64_t*)0x7fff001ff008 = v5537;

    // 0x14146d217: cmp r12, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x14146d240: and r14d, esi
    *(bytes<0>*)<sym> = t463;

    // 0x14146d295: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v5633;

    // 0x14146d2a3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5763;

    // 0x14146d311: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5919;

    // 0x14146d323: mov qword ptr [rcx], r10
    *(uint64_t*)0x7fff001fee40 = v5771;

    // 0x14146d326: mov qword ptr [rcx + 8], r8
    *(uint64_t*)0x7fff001fee48 = v5941;

    // 0x14146d351: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v6022;

    // 0x14146d358: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v6046;

    // 0x14146d391: or esi, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x14146d394: cmp rdx, rax
    *(bytes<0>*)<sym> = v6101;

    // 0x14146d397: adc r15d, r13d
    *(bytes<0>*)<sym> = t472;

    // 0x14146d39d: cmp rdx, rcx
    *(bytes<0>*)<sym> = v6101;

    // 0x14146d3a0: sbb r15d, esi
    *(bytes<0>*)<sym> = t473;

    // 0x14146d3bb: mov qword ptr [r8 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t474;
    *(uint8_t*)0x7fff001fef2e = t475;
    *(uint8_t*)0x7fff001fef2d = t476;
    *(uint8_t*)0x7fff001fef2c = t477;
    *(uint8_t*)0x7fff001fef2b = t478;
    *(uint8_t*)0x7fff001fef2a = t479;
    *(uint8_t*)0x7fff001fef29 = t480;
    *(uint64_t*)0x7fff001fef28 = v6201;

    // 0x14146d3d3: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6231;

    // 0x14146d3db: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = 0x1b;
    *(uint8_t*)0x7fff001fed9e = 0x8b;
    *(uint8_t*)0x7fff001fed9d = 0xbb;
    *(uint8_t*)0x7fff001fed9c = 0x88;
    *(uint8_t*)0x7fff001fed9b = 0x4d;
    *(uint8_t*)0x7fff001fed9a = 0xb2;
    *(uint8_t*)0x7fff001fed99 = 0x18;
    *(uint64_t*)0x7fff001fed98 = v6250;

    // 0x14146d44f: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6382;

    // 0x14146d484: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v6441;

    // 0x14146d4bf: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v6523;

    // 0x14146d53d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede3 = 0x3f;
    *(uint8_t*)0x7fff001fede2 = 0x57;
    *(uint8_t*)0x7fff001fede1 = 0x89;
    *(uint64_t*)0x7fff001fede0 = v6668;

    // 0x14146d557: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6695;

    // 0x14146d570: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v6728;

    // 0x14146d57c: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v6745;

    // 0x14146d594: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6778;

    // 0x14146d5e6: mov edx, r13d
    *(bytes<0>*)<sym> = t481;

    // 0x14146d5e9: sub edx, r15d
    *(bytes<0>*)<sym> = t482;

    // 0x14146d5f3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6915;

    // 0x14146d5fb: sub r13d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x14146d636: mov qword ptr [rcx + 0xf0], rsi
    *(uint64_t*)0x7fff001fef30 = v7008;

    // 0x14146d656: mov qword ptr [rcx + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t484;
    *(uint8_t*)0x7fff001fef46 = t485;
    *(uint8_t*)0x7fff001fef45 = t486;
    *(uint8_t*)0x7fff001fef44 = t487;
    *(uint8_t*)0x7fff001fef43 = t488;
    *(uint8_t*)0x7fff001fef42 = t489;
    *(uint8_t*)0x7fff001fef41 = t490;
    *(uint64_t*)0x7fff001fef40 = v7045;

    // 0x14146d692: mov qword ptr [rcx + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v7109;

    // 0x14146d6d7: mov dword ptr [rcx + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0xe0ae9c25;

    // 0x14146d6e0: mov dword ptr [rcx + 0x1a8], edx
    *(uint32_t*)0x7fff001fefe8 = 0x5af9f93b;

    // 0x14146d6ea: mov dword ptr [rcx + 0x1ac], r13d
    *(uint32_t*)0x7fff001fefec = 0xfa6a3aa9;

    // 0x1400be205: push r14
    *(uint8_t*)0x7fff001feff7 = t491;
    *(uint8_t*)0x7fff001feff6 = t492;
    *(uint8_t*)0x7fff001feff5 = t493;
    *(uint8_t*)0x7fff001feff4 = t494;
    *(uint8_t*)0x7fff001feff3 = t495;
    *(uint8_t*)0x7fff001feff2 = t496;
    *(uint8_t*)0x7fff001feff1 = t497;
    *(uint64_t*)0x7fff001feff0 = v7346;

    // 0x1400be207: push rsi
    *(uint8_t*)0x7fff001fefef = t498;
    *(uint8_t*)0x7fff001fefee = t499;
    *(uint8_t*)0x7fff001fefed = t500;
    *(uint8_t*)0x7fff001fefec = t501;
    *(uint8_t*)0x7fff001fefeb = t502;
    *(uint8_t*)0x7fff001fefea = t503;
    *(uint8_t*)0x7fff001fefe9 = t504;
    *(uint64_t*)0x7fff001fefe8 = v7354;

    // 0x1400be208: push rdi
    *(uint8_t*)0x7fff001fefe7 = t505;
    *(uint8_t*)0x7fff001fefe6 = t506;
    *(uint8_t*)0x7fff001fefe5 = t507;
    *(uint8_t*)0x7fff001fefe3 = t508;
    *(uint8_t*)0x7fff001fefe2 = t509;
    *(uint8_t*)0x7fff001fefe1 = t510;
    *(uint64_t*)0x7fff001fefe0 = v7386;

    // 0x1400be209: push rbx
    *(uint8_t*)0x7fff001fefdf = t511;
    *(uint8_t*)0x7fff001fefde = t512;
    *(uint8_t*)0x7fff001fefdd = t513;
    *(uint8_t*)0x7fff001fefdc = t514;
    *(uint8_t*)0x7fff001fefdb = t515;
    *(uint8_t*)0x7fff001fefda = t516;
    *(uint8_t*)0x7fff001fefd9 = t517;
    *(uint64_t*)0x7fff001fefd8 = v7384;

    // 0x1400be235: test rsi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v7489;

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
    *(uint64_t*)0x7fff001fee70 = v7496;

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
    *(uint64_t*)0x7fff001fee88 = v7344;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t518;
    *(uint8_t*)0x7fff001fee96 = t519;
    *(uint8_t*)0x7fff001fee95 = t520;
    *(uint8_t*)0x7fff001fee94 = t521;
    *(uint8_t*)0x7fff001fee93 = t522;
    *(uint8_t*)0x7fff001fee92 = t523;
    *(uint8_t*)0x7fff001fee91 = t524;
    *(uint64_t*)0x7fff001fee90 = v7537;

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
    *(uint8_t*)0x7fff001feecf = t525;
    *(uint8_t*)0x7fff001feece = t526;
    *(uint8_t*)0x7fff001feecd = t527;
    *(uint8_t*)0x7fff001feecc = t528;
    *(uint8_t*)0x7fff001feecb = t529;
    *(uint8_t*)0x7fff001feeca = t530;
    *(uint8_t*)0x7fff001feec9 = t531;
    *(uint64_t*)0x7fff001feec8 = v7534;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v7518;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v7749;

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
    *(uint64_t*)0x7fff001fee30 = v7763;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v7797;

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
    *(uint64_t*)0x7fff001fee28 = v7810;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t532;
    *(uint8_t*)0x7fff001fee26 = t533;
    *(uint8_t*)0x7fff001fee25 = t534;
    *(uint8_t*)0x7fff001fee24 = t535;
    *(uint8_t*)0x7fff001fee23 = t536;
    *(uint8_t*)0x7fff001fee22 = t537;
    *(uint8_t*)0x7fff001fee21 = t538;
    *(uint64_t*)0x7fff001fee20 = v7528;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v7872;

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
    *(uint8_t*)0x7fff001fef2f = t539;
    *(uint8_t*)0x7fff001fef2e = t540;
    *(uint8_t*)0x7fff001fef2d = t541;
    *(uint8_t*)0x7fff001fef2c = t542;
    *(uint8_t*)0x7fff001fef2b = t543;
    *(uint8_t*)0x7fff001fef2a = t544;
    *(uint8_t*)0x7fff001fef29 = t545;
    *(uint64_t*)0x7fff001fef28 = v7364;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v7888;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t546;
    *(uint8_t*)0x7fff001fef3e = t547;
    *(uint8_t*)0x7fff001fef3d = t548;
    *(uint8_t*)0x7fff001fef3c = t549;
    *(uint8_t*)0x7fff001fef3b = t550;
    *(uint8_t*)0x7fff001fef3a = t551;
    *(uint8_t*)0x7fff001fef39 = t552;
    *(uint64_t*)0x7fff001fef38 = v7368;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t553;
    *(uint8_t*)0x7fff001fef46 = t554;
    *(uint8_t*)0x7fff001fef45 = t555;
    *(uint8_t*)0x7fff001fef44 = t556;
    *(uint8_t*)0x7fff001fef43 = t557;
    *(uint8_t*)0x7fff001fef42 = t558;
    *(uint8_t*)0x7fff001fef41 = t559;
    *(uint64_t*)0x7fff001fef40 = v7370;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v7372;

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
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v7376;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v7378;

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
    *(uint8_t*)0x7fff001fef97 = t567;
    *(uint8_t*)0x7fff001fef96 = t568;
    *(uint8_t*)0x7fff001fef95 = t569;
    *(uint8_t*)0x7fff001fef94 = t570;
    *(uint8_t*)0x7fff001fef93 = t571;
    *(uint8_t*)0x7fff001fef92 = t572;
    *(uint8_t*)0x7fff001fef91 = t573;
    *(uint64_t*)0x7fff001fef90 = v7885;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t574;
    *(uint8_t*)0x7fff001fef9e = t575;
    *(uint8_t*)0x7fff001fef9d = t576;
    *(uint8_t*)0x7fff001fef9c = t577;
    *(uint8_t*)0x7fff001fef9b = t578;
    *(uint8_t*)0x7fff001fef9a = t579;
    *(uint8_t*)0x7fff001fef99 = t580;
    *(uint64_t*)0x7fff001fef98 = v7531;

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
    *(uint64_t*)0x7fff001fefb0 = v7390;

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

    // 0x1403cdd5d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8159;

    // 0x140247a8f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8192;

    // 0x140247aa0: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8213;

    // 0x14165fab5: push rbp
    *(uint8_t*)0x7fff001fee37 = t560;
    *(uint8_t*)0x7fff001fee36 = t561;
    *(uint8_t*)0x7fff001fee35 = t562;
    *(uint8_t*)0x7fff001fee34 = t563;
    *(uint8_t*)0x7fff001fee33 = t564;
    *(uint8_t*)0x7fff001fee32 = t565;
    *(uint8_t*)0x7fff001fee31 = t566;
    *(uint64_t*)0x7fff001fee30 = v7376;

    // 0x14165fad0: mov qword ptr [rbp - 0x1e0], r8
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v8276;

    // 0x14165faf8: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v8274;

    // 0x14165fafc: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x80;
    *(uint8_t*)0x7fff001fec4e = 0x73;
    *(uint8_t*)0x7fff001fec4d = 0x92;
    *(uint8_t*)0x7fff001fec4c = 0xe6;
    *(uint8_t*)0x7fff001fec4b = 0x1a;
    *(uint8_t*)0x7fff001fec4a = 0xdf;
    *(uint8_t*)0x7fff001fec49 = 0xe7;
    *(uint64_t*)0x7fff001fec48 = v8302;

    // 0x14165fb14: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8328;

    // 0x14165fb18: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v8289;

    // 0x14165fb2b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa27eecb8ebb75aa1;

    // 0x14165fb31: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v8373;

    // 0x14165fb44: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa27eecb8ebb75aa2;

    // 0x14165fb4d: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v8403;

    // 0x14165fb6c: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v8426;

    // 0x14165fb9e: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8493;

    // 0x14165fbad: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8512;

    // 0x14165fbb4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v8530;

    // 0x14165fbe5: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14165fc11: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x14165fc1c: cmp sil, 5
    *(bytes<0>*)<sym> = 0xfd;

    // 0x14165fc23: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x14165fc46: test r10b, r10b
    *(bytes<0>*)<sym> = 0x3;

    // 0x14165fc50: cmp r11b, 3
    *(bytes<0>*)<sym> = 0x3;

    // 0x14165fc5b: cmp bl, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x14165fc65: cmp r14b, r11b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x14165fc72: mov qword ptr [rbp - 0x1d8], r8
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0xdf;
    *(uint8_t*)0x7fff001fec5a = 0x9e;
    *(uint8_t*)0x7fff001fec59 = 0x13;
    *(uint64_t*)0x7fff001fec58 = v8822;

    // 0x14165fc8e: mov dword ptr [rbp - 0x68], eax
    *(uint32_t*)0x7fff001fedc8 = 0x37e7;

    // 0x14165fca0: cmp r15, rax
    *(bytes<0>*)<sym> = 0x2fff0fda20203004;

    // 0x14165fca6: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8911;

    // 0x14165fcb4: cmp r15, rax
    *(bytes<0>*)<sym> = 0x90c20ea75f813a67;

    // 0x14165fd24: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8944;

    // 0x14165fd86: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v9091;

    // 0x14165fda8: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint32_t*)0x7fff001fede4 = 0x0;

    // 0x14165fdbd: mov dword ptr [rbp - 0x48], ecx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x14165fdd2: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x14165fe4b: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t581;
    *(uint8_t*)0x7fff001fed56 = t582;
    *(uint8_t*)0x7fff001fed55 = t583;
    *(uint8_t*)0x7fff001fed54 = t584;
    *(uint8_t*)0x7fff001fed53 = t585;
    *(uint8_t*)0x7fff001fed52 = t586;
    *(uint8_t*)0x7fff001fed51 = t587;
    *(uint64_t*)0x7fff001fed50 = v9283;

    // 0x14165fe81: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = t588;
    *(uint8_t*)0x7fff001fed7e = t589;
    *(uint8_t*)0x7fff001fed7d = t590;
    *(uint8_t*)0x7fff001fed7c = t591;
    *(uint8_t*)0x7fff001fed7b = t592;
    *(uint8_t*)0x7fff001fed7a = t593;
    *(uint8_t*)0x7fff001fed79 = t594;
    *(uint64_t*)0x7fff001fed78 = v9370;

    // 0x14165fed4: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0xec;
    *(uint8_t*)0x7fff001fedb6 = 0xc1;
    *(uint8_t*)0x7fff001fedb5 = 0xe6;
    *(uint8_t*)0x7fff001fedb4 = 0xea;
    *(uint8_t*)0x7fff001fedb3 = 0xec;
    *(uint8_t*)0x7fff001fedb2 = 0xc0;
    *(uint8_t*)0x7fff001fedb1 = 0xd;
    *(uint64_t*)0x7fff001fedb0 = v8901;

    // 0x14165fef0: and ecx, edi
    *(bytes<0>*)<sym> = t595;

    // 0x14165fef2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t596;
    *(uint8_t*)0x7fff001fed1e = t597;
    *(uint8_t*)0x7fff001fed1d = t598;
    *(uint8_t*)0x7fff001fed1c = t599;
    *(uint8_t*)0x7fff001fed1b = t600;
    *(uint8_t*)0x7fff001fed1a = t601;
    *(uint8_t*)0x7fff001fed19 = t602;
    *(uint64_t*)0x7fff001fed18 = v9605;

    // 0x14165fefc: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v9623;

    // 0x14165ff09: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = t603;
    *(uint8_t*)0x7fff001fec6e = t604;
    *(uint8_t*)0x7fff001fec6d = t605;
    *(uint8_t*)0x7fff001fec6c = t606;
    *(uint8_t*)0x7fff001fec6b = t607;
    *(uint8_t*)0x7fff001fec6a = t608;
    *(uint8_t*)0x7fff001fec69 = t609;
    *(uint64_t*)0x7fff001fec68 = v9638;

    // 0x14165ff27: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t610;
    *(uint8_t*)0x7fff001fed66 = t611;
    *(uint8_t*)0x7fff001fed65 = t612;
    *(uint8_t*)0x7fff001fed64 = t613;
    *(uint8_t*)0x7fff001fed63 = t614;
    *(uint8_t*)0x7fff001fed62 = t615;
    *(uint8_t*)0x7fff001fed61 = t616;
    *(uint64_t*)0x7fff001fed60 = v9692;

    // 0x14165ff85: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9759;

    // 0x14165fffa: mov qword ptr [rbp - 0x1c0], r11
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9896;

    // 0x14166000e: mov qword ptr [rbp - 0x1d0], rsi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v9915;

    // 0x14166002a: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v9953;

    // 0x141660063: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xef;
    *(uint8_t*)0x7fff001fed8e = 0xad;
    *(uint8_t*)0x7fff001fed8d = 0x85;
    *(uint8_t*)0x7fff001fed8c = 0xe1;
    *(uint8_t*)0x7fff001fed8b = 0xef;
    *(uint8_t*)0x7fff001fed8a = 0x82;
    *(uint8_t*)0x7fff001fed89 = 0xa5;
    *(uint64_t*)0x7fff001fed88 = v9885;

    // 0x14166007c: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v10053;

    // 0x1416600c8: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9b19725c71c7bba4;

    // 0x1416600d7: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v10166;

    // 0x14166010d: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x77;
    *(uint8_t*)0x7fff001fecf6 = 0x4a;
    *(uint8_t*)0x7fff001fecf5 = 0x18;
    *(uint8_t*)0x7fff001fecf4 = 0xa3;
    *(uint8_t*)0x7fff001fecf3 = 0x69;
    *(uint8_t*)0x7fff001fecf2 = 0x20;
    *(uint8_t*)0x7fff001fecf1 = 0x5d;
    *(uint64_t*)0x7fff001fecf0 = v10223;

    // 0x141660119: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v10236;

    // 0x141660125: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v10249;

    // 0x14166012e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t617;
    *(uint8_t*)0x7fff001fecee = t618;
    *(uint8_t*)0x7fff001feced = t619;
    *(uint8_t*)0x7fff001fecec = t620;
    *(uint8_t*)0x7fff001feceb = t621;
    *(uint8_t*)0x7fff001fecea = t622;
    *(uint8_t*)0x7fff001fece9 = t623;
    *(uint64_t*)0x7fff001fece8 = v10262;

    // 0x14166013d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v10275;

    // 0x14166014c: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t624;
    *(uint8_t*)0x7fff001fedd6 = t625;
    *(uint8_t*)0x7fff001fedd5 = t626;
    *(uint8_t*)0x7fff001fedd4 = t627;
    *(uint8_t*)0x7fff001fedd3 = t628;
    *(uint8_t*)0x7fff001fedd2 = t629;
    *(uint8_t*)0x7fff001fedd1 = t630;
    *(uint64_t*)0x7fff001fedd0 = v10288;

    // 0x141660158: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t631;
    *(uint8_t*)0x7fff001fed0e = t632;
    *(uint8_t*)0x7fff001fed0d = t633;
    *(uint8_t*)0x7fff001fed0c = t634;
    *(uint8_t*)0x7fff001fed0b = t635;
    *(uint8_t*)0x7fff001fed0a = t636;
    *(uint8_t*)0x7fff001fed09 = t637;
    *(uint64_t*)0x7fff001fed08 = v10301;

    // 0x141660167: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t638;
    *(uint8_t*)0x7fff001fed06 = t639;
    *(uint8_t*)0x7fff001fed05 = t640;
    *(uint8_t*)0x7fff001fed04 = t641;
    *(uint8_t*)0x7fff001fed03 = t642;
    *(uint8_t*)0x7fff001fed02 = t643;
    *(uint8_t*)0x7fff001fed01 = t644;
    *(uint64_t*)0x7fff001fed00 = v10314;

    // 0x141660176: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t645;
    *(uint8_t*)0x7fff001fecfe = t646;
    *(uint8_t*)0x7fff001fecfd = t647;
    *(uint8_t*)0x7fff001fecfc = t648;
    *(uint8_t*)0x7fff001fecfb = t649;
    *(uint8_t*)0x7fff001fecfa = t650;
    *(uint8_t*)0x7fff001fecf9 = t651;
    *(uint64_t*)0x7fff001fecf8 = v10327;

    // 0x141660185: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t652;
    *(uint8_t*)0x7fff001fedc6 = t653;
    *(uint8_t*)0x7fff001fedc5 = t654;
    *(uint8_t*)0x7fff001fedc4 = t655;
    *(uint8_t*)0x7fff001fedc3 = t656;
    *(uint8_t*)0x7fff001fedc2 = t657;
    *(uint8_t*)0x7fff001fedc1 = t658;
    *(uint64_t*)0x7fff001fedc0 = v10340;

    // 0x141660191: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t659;
    *(uint8_t*)0x7fff001fedf6 = t660;
    *(uint8_t*)0x7fff001fedf5 = t661;
    *(uint8_t*)0x7fff001fedf4 = t662;
    *(uint8_t*)0x7fff001fedf3 = t663;
    *(uint8_t*)0x7fff001fedf2 = t664;
    *(uint8_t*)0x7fff001fedf1 = t665;
    *(uint64_t*)0x7fff001fedf0 = v10353;

    // 0x1416601ab: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v10374;

    // 0x14166024d: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v10563;

    // 0x141660281: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v8155;

    // 0x1416602a5: mov dword ptr [rbp - 0xfc], esi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x4;
    *(uint8_t*)0x7fff001fed35 = 0x49;
    *(uint8_t*)0x7fff001fed34 = 0x68;
    *(uint32_t*)0x7fff001fed34 = 0x44968;

    // 0x1416602c4: cmp eax, esi
    *(bytes<0>*)<sym> = 0xfffbb698;

    // 0x1416602d8: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x6;
    *(uint64_t*)0x7fff001fec78 = v10772;

    // 0x1416602e8: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0xc0;

    // 0x1416602ef: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x44968;

    // 0x1416602ff: mov dword ptr [r9 + r13], edx
    *(uint32_t*)0x7fff001fecd0 = 0x3774498f;

    // 0x141660384: cmp r10b, bl
    *(bytes<0>*)<sym> = 0xfe;

    // 0x14166038b: cmp bl, dil
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1416603ac: cmp cl, r8b
    *(bytes<0>*)<sym> = 0x2;

    // 0x1416603b3: cmp dil, cl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1416603bf: test sil, 7
    *(bytes<0>*)<sym> = 0x5;

    // 0x1416603e9: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2fff0fda20203003;

    // 0x1416603ef: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v11215;

    // 0x14166045a: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v11314;

    // 0x141660469: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11331;

    // 0x1416604e1: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11468;

    // 0x1416604fe: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x90c20ea75f813a68;

    // 0x14166054a: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = t666;
    *(uint8_t*)0x7fff001fecd6 = t667;
    *(uint8_t*)0x7fff001fecd5 = t668;
    *(uint8_t*)0x7fff001fecd4 = t669;
    *(uint8_t*)0x7fff001fecd3 = t670;
    *(uint8_t*)0x7fff001fecd2 = t671;
    *(uint8_t*)0x7fff001fecd1 = t672;
    *(uint64_t*)0x7fff001fecd0 = v11566;

    // 0x141660589: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = t673;
    *(uint8_t*)0x7fff001fecd6 = t674;
    *(uint8_t*)0x7fff001fecd5 = t675;
    *(uint8_t*)0x7fff001fecd4 = t676;
    *(uint8_t*)0x7fff001fecd3 = t677;
    *(uint8_t*)0x7fff001fecd2 = t678;
    *(uint8_t*)0x7fff001fecd1 = t679;
    *(uint64_t*)0x7fff001fecd0 = v11630;

    // 0x1416605c8: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = t680;
    *(uint8_t*)0x7fff001fecd6 = t681;
    *(uint8_t*)0x7fff001fecd5 = t682;
    *(uint8_t*)0x7fff001fecd4 = t683;
    *(uint8_t*)0x7fff001fecd3 = t684;
    *(uint8_t*)0x7fff001fecd2 = t685;
    *(uint8_t*)0x7fff001fecd1 = t686;
    *(uint64_t*)0x7fff001fecd0 = v11694;

    // 0x141660604: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001fecd0 = v11758;

    // 0x141660643: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = t687;
    *(uint8_t*)0x7fff001fecd6 = t688;
    *(uint8_t*)0x7fff001fecd5 = t689;
    *(uint8_t*)0x7fff001fecd4 = t690;
    *(uint8_t*)0x7fff001fecd3 = t691;
    *(uint8_t*)0x7fff001fecd2 = t692;
    *(uint8_t*)0x7fff001fecd1 = t693;
    *(uint64_t*)0x7fff001fecd0 = v11822;

    // 0x14166067f: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = t694;
    *(uint8_t*)0x7fff001fecd6 = t695;
    *(uint8_t*)0x7fff001fecd5 = t696;
    *(uint8_t*)0x7fff001fecd4 = t697;
    *(uint8_t*)0x7fff001fecd3 = t698;
    *(uint8_t*)0x7fff001fecd2 = t699;
    *(uint8_t*)0x7fff001fecd1 = t700;
    *(uint64_t*)0x7fff001fecd0 = v11886;

    // 0x1416606be: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = t701;
    *(uint8_t*)0x7fff001fecd6 = t702;
    *(uint8_t*)0x7fff001fecd5 = t703;
    *(uint8_t*)0x7fff001fecd4 = t704;
    *(uint8_t*)0x7fff001fecd3 = t705;
    *(uint8_t*)0x7fff001fecd2 = t706;
    *(uint8_t*)0x7fff001fecd1 = t707;
    *(uint64_t*)0x7fff001fecd0 = v11950;

    // 0x1416606fa: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fecd7 = t708;
    *(uint8_t*)0x7fff001fecd6 = t709;
    *(uint8_t*)0x7fff001fecd5 = t710;
    *(uint8_t*)0x7fff001fecd4 = t711;
    *(uint8_t*)0x7fff001fecd3 = t712;
    *(uint8_t*)0x7fff001fecd2 = t713;
    *(uint8_t*)0x7fff001fecd1 = t714;
    *(uint64_t*)0x7fff001fecd0 = v12014;

    // 0x141660742: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v11511;

    // 0x141660762: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x1416607b7: mov qword ptr [rcx + rsi], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x87;
    *(uint8_t*)0x7fff001fecd6 = 0x39;
    *(uint8_t*)0x7fff001fecd5 = 0xf0;
    *(uint8_t*)0x7fff001fecd4 = 0xc5;
    *(uint8_t*)0x7fff001fecd3 = 0x26;
    *(uint8_t*)0x7fff001fecd2 = 0x75;
    *(uint8_t*)0x7fff001fecd1 = 0xe2;
    *(uint64_t*)0x7fff001fecd0 = v12203;

    // 0x141660838: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x7f;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x1f;
    *(uint8_t*)0x7fff001fee21 = 0xec;
    *(uint64_t*)0x7fff001fee20 = v12381;

    // 0x1416608b4: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x40;
    *(uint8_t*)0x7fff001feca2 = 0x14;
    *(uint8_t*)0x7fff001feca1 = 0xff;
    *(uint64_t*)0x7fff001feca0 = v12526;

    // 0x1416608df: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x3;
    *(uint64_t*)0x7fff001feca8 = v12574;

    // 0x14166091f: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x2c;
    *(uint8_t*)0x7fff001fed86 = 0x78;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0xae;
    *(uint8_t*)0x7fff001fed83 = 0x60;
    *(uint8_t*)0x7fff001fed82 = 0x8a;
    *(uint8_t*)0x7fff001fed81 = 0x98;
    *(uint64_t*)0x7fff001fed80 = v12652;

    // 0x1416609c1: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v12847;

    // 0x141660a07: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x9a;
    *(uint8_t*)0x7fff001fecc6 = 0xd1;
    *(uint8_t*)0x7fff001fecc5 = 0xfe;
    *(uint8_t*)0x7fff001fecc4 = 0xbc;
    *(uint8_t*)0x7fff001fecc3 = 0xff;
    *(uint8_t*)0x7fff001fecc2 = 0x79;
    *(uint8_t*)0x7fff001fecc1 = 0x48;
    *(uint64_t*)0x7fff001fecc0 = v12920;

    // 0x141660b49: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v13074;

    // 0x141660b5d: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v13321;

    // 0x141660bbe: and r14d, edi
    *(bytes<0>*)<sym> = t715;

    // 0x141660c22: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x1a;
    *(uint8_t*)0x7fff001fedde = 0x17;
    *(uint8_t*)0x7fff001feddd = 0x9a;
    *(uint8_t*)0x7fff001feddc = 0x28;
    *(uint8_t*)0x7fff001feddb = 0xcc;
    *(uint8_t*)0x7fff001fedda = 0x10;
    *(uint8_t*)0x7fff001fedd9 = 0x16;
    *(uint64_t*)0x7fff001fedd8 = v13559;

    // 0x141660c8b: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v13499;

    // 0x141660ce3: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t716;
    *(uint8_t*)0x7fff001fee06 = t717;
    *(uint8_t*)0x7fff001fee05 = t718;
    *(uint8_t*)0x7fff001fee04 = t719;
    *(uint8_t*)0x7fff001fee03 = t720;
    *(uint8_t*)0x7fff001fee02 = t721;
    *(uint8_t*)0x7fff001fee01 = t722;
    *(uint64_t*)0x7fff001fee00 = v13793;

    // 0x141660d21: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x98;
    *(uint8_t*)0x7fff001fed7e = 0xdd;
    *(uint8_t*)0x7fff001fed7d = 0xec;
    *(uint8_t*)0x7fff001fed7c = 0xba;
    *(uint8_t*)0x7fff001fed7b = 0xe7;
    *(uint8_t*)0x7fff001fed7a = 0xc8;
    *(uint8_t*)0x7fff001fed79 = 0xfe;
    *(uint64_t*)0x7fff001fed78 = v13852;

    // 0x141660d61: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t723;
    *(uint8_t*)0x7fff001fee16 = t724;
    *(uint8_t*)0x7fff001fee15 = t725;
    *(uint8_t*)0x7fff001fee14 = t726;
    *(uint8_t*)0x7fff001fee13 = t727;
    *(uint8_t*)0x7fff001fee12 = t728;
    *(uint8_t*)0x7fff001fee11 = t729;
    *(uint64_t*)0x7fff001fee10 = v13465;

    // 0x141660d98: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t730;
    *(uint8_t*)0x7fff001fecce = t731;
    *(uint8_t*)0x7fff001feccd = t732;
    *(uint8_t*)0x7fff001feccc = t733;
    *(uint8_t*)0x7fff001feccb = t734;
    *(uint8_t*)0x7fff001fecca = t735;
    *(uint8_t*)0x7fff001fecc9 = t736;
    *(uint64_t*)0x7fff001fecc8 = v14048;

    // 0x141660dcf: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t737;
    *(uint8_t*)0x7fff001fed76 = t738;
    *(uint8_t*)0x7fff001fed75 = t739;
    *(uint8_t*)0x7fff001fed74 = t740;
    *(uint8_t*)0x7fff001fed73 = t741;
    *(uint8_t*)0x7fff001fed72 = t742;
    *(uint8_t*)0x7fff001fed71 = t743;
    *(uint64_t*)0x7fff001fed70 = v14115;

    // 0x141660e26: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t744;
    *(uint8_t*)0x7fff001fed4e = t745;
    *(uint8_t*)0x7fff001fed4d = t746;
    *(uint8_t*)0x7fff001fed4c = t747;
    *(uint8_t*)0x7fff001fed4b = t748;
    *(uint8_t*)0x7fff001fed4a = t749;
    *(uint8_t*)0x7fff001fed49 = t750;
    *(uint64_t*)0x7fff001fed48 = v14239;

    // 0x141660e51: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t751;
    *(uint8_t*)0x7fff001fed66 = t752;
    *(uint8_t*)0x7fff001fed65 = t753;
    *(uint8_t*)0x7fff001fed64 = t754;
    *(uint8_t*)0x7fff001fed63 = t755;
    *(uint8_t*)0x7fff001fed62 = t756;
    *(uint8_t*)0x7fff001fed61 = t757;
    *(uint64_t*)0x7fff001fed60 = v14274;

    // 0x141660e62: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v14291;

    // 0x141660e70: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14311;

    // 0x141660e77: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v13975;

    // 0x141660ebc: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t758;
    *(uint8_t*)0x7fff001fed6e = t759;
    *(uint8_t*)0x7fff001fed6d = t760;
    *(uint8_t*)0x7fff001fed6c = t761;
    *(uint8_t*)0x7fff001fed6b = t762;
    *(uint8_t*)0x7fff001fed6a = t763;
    *(uint8_t*)0x7fff001fed69 = t764;
    *(uint64_t*)0x7fff001fed68 = v14409;

    // 0x141660ef4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t765;
    *(uint8_t*)0x7fff001fedc6 = t766;
    *(uint8_t*)0x7fff001fedc5 = t767;
    *(uint8_t*)0x7fff001fedc4 = t768;
    *(uint8_t*)0x7fff001fedc3 = t769;
    *(uint8_t*)0x7fff001fedc2 = t770;
    *(uint8_t*)0x7fff001fedc1 = t771;
    *(uint64_t*)0x7fff001fedc0 = v14470;

    // 0x141660efb: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xfa;
    *(uint8_t*)0x7fff001fed5e = 0xae;
    *(uint8_t*)0x7fff001fed5d = 0x1a;
    *(uint8_t*)0x7fff001fed5c = 0x3a;
    *(uint8_t*)0x7fff001fed5b = 0x45;
    *(uint8_t*)0x7fff001fed5a = 0x91;
    *(uint8_t*)0x7fff001fed59 = 0xe1;
    *(uint64_t*)0x7fff001fed58 = v14455;

    // 0x141660f13: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t772;
    *(uint8_t*)0x7fff001fed3e = t773;
    *(uint8_t*)0x7fff001fed3d = t774;
    *(uint8_t*)0x7fff001fed3c = t775;
    *(uint8_t*)0x7fff001fed3b = t776;
    *(uint8_t*)0x7fff001fed3a = t777;
    *(uint8_t*)0x7fff001fed39 = t778;
    *(uint64_t*)0x7fff001fed38 = v14512;

    // 0x141660f25: or eax, ecx
    *(bytes<0>*)<sym> = t779;

    // 0x141660f27: lea r14d, [r8 + rcx]
    *(bytes<0>*)<sym> = t779;

    // 0x141660f3b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14558;

    // 0x141660f4f: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t780;
    *(uint8_t*)0x7fff001fedd6 = t781;
    *(uint8_t*)0x7fff001fedd5 = t782;
    *(uint8_t*)0x7fff001fedd4 = t783;
    *(uint8_t*)0x7fff001fedd3 = t784;
    *(uint8_t*)0x7fff001fedd2 = t785;
    *(uint8_t*)0x7fff001fedd1 = t786;
    *(uint64_t*)0x7fff001fedd0 = v14602;

    // 0x141660f5d: and ebx, edi
    *(bytes<0>*)<sym> = t787;

    // 0x141660f76: lea r11d, [rax + rdx]
    *(bytes<0>*)<sym> = t788;

    // 0x141660f7a: or eax, edx
    *(bytes<0>*)<sym> = t788;

    // 0x141660f7e: cmp ecx, ebx
    *(bytes<0>*)<sym> = t789;

    // 0x141660f86: cmp r14d, ebx
    *(bytes<0>*)<sym> = t789;

    // 0x141660f9e: mov qword ptr [r15 + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14717;

    // 0x141660fa2: add r11d, esi
    *(bytes<0>*)<sym> = t790;

    // 0x141660fa8: and r9d, edi
    *(bytes<0>*)<sym> = t791;

    // 0x141660fab: sub r11d, eax
    *(bytes<0>*)<sym> = t792;

    // 0x141660fae: sub r11d, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x141660fb1: and edi, r11d
    *(bytes<0>*)<sym> = t794;

    // 0x141660fc3: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t795;
    *(uint8_t*)0x7fff001fedf6 = t796;
    *(uint8_t*)0x7fff001fedf5 = t797;
    *(uint8_t*)0x7fff001fedf4 = t798;
    *(uint8_t*)0x7fff001fedf3 = t799;
    *(uint8_t*)0x7fff001fedf2 = t800;
    *(uint8_t*)0x7fff001fedf1 = t801;
    *(uint64_t*)0x7fff001fedf0 = v14793;

    // 0x141660fe1: cmp r12d, r9d
    *(bytes<0>*)<sym> = t802;

    // 0x141661004: add edx, esi
    *(bytes<0>*)<sym> = t803;

    // 0x141661006: test edx, 0xfffffff
    *(bytes<0>*)<sym> = t804;

    // 0x141661016: cmp edi, r9d
    *(bytes<0>*)<sym> = t805;

    // 0x141661024: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t806;
    *(uint8_t*)0x7fff001fee46 = t807;
    *(uint8_t*)0x7fff001fee45 = t808;
    *(uint8_t*)0x7fff001fee44 = t809;
    *(uint8_t*)0x7fff001fee43 = t810;
    *(uint8_t*)0x7fff001fee42 = t811;
    *(uint8_t*)0x7fff001fee41 = t812;
    *(uint64_t*)0x7fff001fee40 = v14914;

    // 0x14166102f: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t813;
    *(uint8_t*)0x7fff001fee4e = t814;
    *(uint8_t*)0x7fff001fee4d = t815;
    *(uint8_t*)0x7fff001fee4c = t816;
    *(uint8_t*)0x7fff001fee4b = t817;
    *(uint8_t*)0x7fff001fee4a = t818;
    *(uint8_t*)0x7fff001fee49 = t819;
    *(uint64_t*)0x7fff001fee48 = v14927;

    // 0x14166103b: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t820;
    *(uint8_t*)0x7fff001fee76 = t821;
    *(uint8_t*)0x7fff001fee75 = t822;
    *(uint8_t*)0x7fff001fee74 = t823;
    *(uint8_t*)0x7fff001fee73 = t824;
    *(uint8_t*)0x7fff001fee72 = t825;
    *(uint8_t*)0x7fff001fee71 = t826;
    *(uint64_t*)0x7fff001fee70 = v14940;

    // 0x141661047: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t827;
    *(uint8_t*)0x7fff001fee8e = t828;
    *(uint8_t*)0x7fff001fee8d = t829;
    *(uint8_t*)0x7fff001fee8c = t830;
    *(uint8_t*)0x7fff001fee8b = t831;
    *(uint8_t*)0x7fff001fee8a = t832;
    *(uint8_t*)0x7fff001fee89 = t833;
    *(uint64_t*)0x7fff001fee88 = v14953;

    // 0x141661053: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t834;
    *(uint8_t*)0x7fff001feeee = t835;
    *(uint8_t*)0x7fff001feeed = t836;
    *(uint8_t*)0x7fff001feeec = t837;
    *(uint8_t*)0x7fff001feeeb = t838;
    *(uint8_t*)0x7fff001feeea = t839;
    *(uint8_t*)0x7fff001feee9 = t840;
    *(uint64_t*)0x7fff001feee8 = v14966;

    // 0x14166105e: add eax, ecx
    *(bytes<0>*)<sym> = t841;

    // 0x141661060: neg eax
    *(bytes<0>*)<sym> = t842;

    // 0x141661062: test eax, 0xfffffff
    *(bytes<0>*)<sym> = t843;

    // 0x141661071: mov eax, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x14166108c: movzx eax, r8b
    *(bytes<0>*)<sym> = t845;
    *(bytes<0>*)<sym> = t846;

    // 0x1416610e8: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t847;
    *(uint8_t*)0x7fff001fef2e = t848;
    *(uint8_t*)0x7fff001fef2d = t849;
    *(uint8_t*)0x7fff001fef2c = t850;
    *(uint8_t*)0x7fff001fef2b = t851;
    *(uint8_t*)0x7fff001fef2a = t852;
    *(uint8_t*)0x7fff001fef29 = t853;
    *(uint64_t*)0x7fff001fef28 = v15181;

    // 0x1416611ac: mov qword ptr [r12 + 0xf0], r10
    *(uint8_t*)0x7fff001fef37 = t854;
    *(uint8_t*)0x7fff001fef36 = t855;
    *(uint8_t*)0x7fff001fef35 = t856;
    *(uint8_t*)0x7fff001fef34 = t857;
    *(uint8_t*)0x7fff001fef33 = t858;
    *(uint8_t*)0x7fff001fef32 = t859;
    *(uint8_t*)0x7fff001fef31 = t860;
    *(uint64_t*)0x7fff001fef30 = v15398;

    // 0x1416611d6: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t861;
    *(uint8_t*)0x7fff001fef3e = t862;
    *(uint8_t*)0x7fff001fef3d = t863;
    *(uint8_t*)0x7fff001fef3c = t864;
    *(uint8_t*)0x7fff001fef3b = t865;
    *(uint8_t*)0x7fff001fef3a = t866;
    *(uint8_t*)0x7fff001fef39 = t867;
    *(uint64_t*)0x7fff001fef38 = v15449;

    // 0x1416611f6: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t868;
    *(uint8_t*)0x7fff001fef46 = t869;
    *(uint8_t*)0x7fff001fef45 = t870;
    *(uint8_t*)0x7fff001fef44 = t871;
    *(uint8_t*)0x7fff001fef43 = t872;
    *(uint8_t*)0x7fff001fef42 = t873;
    *(uint8_t*)0x7fff001fef41 = t874;
    *(uint64_t*)0x7fff001fef40 = v15484;

    // 0x141661205: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v15503;

    // 0x141661254: cmp rax, rdx
    *(bytes<0>*)<sym> = t875;

    // 0x141661257: adc r8d, -1
    *(bytes<0>*)<sym> = t876;

    // 0x141661282: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t877;
    *(uint8_t*)0x7fff001fef66 = t878;
    *(uint8_t*)0x7fff001fef65 = t879;
    *(uint8_t*)0x7fff001fef64 = t880;
    *(uint8_t*)0x7fff001fef63 = t881;
    *(uint8_t*)0x7fff001fef62 = t882;
    *(uint8_t*)0x7fff001fef61 = t883;
    *(uint64_t*)0x7fff001fef60 = v15662;

    // 0x141661291: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v15681;

    // 0x14166130d: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t884;
    *(uint8_t*)0x7fff001fefb6 = t885;
    *(uint8_t*)0x7fff001fefb5 = t886;
    *(uint8_t*)0x7fff001fefb4 = t887;
    *(uint8_t*)0x7fff001fefb3 = t888;
    *(uint8_t*)0x7fff001fefb2 = t889;
    *(uint8_t*)0x7fff001fefb1 = t890;
    *(uint64_t*)0x7fff001fefb0 = v15824;

    // 0x14166137c: sub r9d, eax
    *(bytes<0>*)<sym> = t891;

    // 0x14166137f: sub r9d, edx
    *(bytes<0>*)<sym> = t892;

    // 0x141661388: add r9d, edx
    *(bytes<0>*)<sym> = t893;

    // 0x14166138b: mov dword ptr [r12 + 0x198], r9d
    *(uint8_t*)0x7fff001fefdb = t894;
    *(uint8_t*)0x7fff001fefda = t895;
    *(uint8_t*)0x7fff001fefd9 = t896;
    *(uint32_t*)0x7fff001fefd8 = v15975;

    // 0x1416613d2: mov dword ptr [r12 + 0x19c], edi
    *(uint32_t*)0x7fff001fefdc = 0x5c30357c;

    // 0x1416613e9: mov dword ptr [r12 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0xd7c55e7d;

    // 0x14166143f: mov qword ptr [r12 + 0x1a4], rax
    *(uint64_t*)0x7fff001fefe4 = v16200;

    // 0x1403cb3d2: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0xb3;
    *(uint64_t*)0x7fff001fee38 = 0x1403cb3d7;

    // 0x1403cb3df: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0xb3;
    *(uint64_t*)0x7fff001feff8 = 0x1403cb3e3;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t897;
    *(uint8_t*)0x7fff001feff6 = t898;
    *(uint8_t*)0x7fff001feff5 = t899;
    *(uint8_t*)0x7fff001feff4 = t900;
    *(uint8_t*)0x7fff001feff3 = t901;
    *(uint8_t*)0x7fff001feff2 = t902;
    *(uint8_t*)0x7fff001feff1 = t903;
    *(uint64_t*)0x7fff001feff0 = v16465;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t904;
    *(uint8_t*)0x7fff001fefee = t905;
    *(uint8_t*)0x7fff001fefed = t906;
    *(uint8_t*)0x7fff001fefec = t907;
    *(uint8_t*)0x7fff001fefeb = t908;
    *(uint8_t*)0x7fff001fefea = t909;
    *(uint8_t*)0x7fff001fefe9 = t910;
    *(uint64_t*)0x7fff001fefe8 = v16473;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t911;
    *(uint8_t*)0x7fff001fefe6 = t912;
    *(uint8_t*)0x7fff001fefe5 = t913;
    *(uint8_t*)0x7fff001fefe3 = t914;
    *(uint8_t*)0x7fff001fefe2 = t915;
    *(uint8_t*)0x7fff001fefe1 = t916;
    *(uint64_t*)0x7fff001fefe0 = v16505;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t917;
    *(uint8_t*)0x7fff001fefde = t918;
    *(uint8_t*)0x7fff001fefdd = t919;
    *(uint8_t*)0x7fff001fefdc = t920;
    *(uint8_t*)0x7fff001fefdb = t921;
    *(uint8_t*)0x7fff001fefda = t922;
    *(uint8_t*)0x7fff001fefd9 = t923;
    *(uint64_t*)0x7fff001fefd8 = v16503;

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
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t939;
    *(uint8_t*)0x0 = t939;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t940;
    *(uint8_t*)0x0 = t940;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t941;
    *(uint8_t*)0x0 = t941;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t942;
    *(uint8_t*)0x0 = t942;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t943;
    *(uint8_t*)0x0 = t943;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t944;
    *(uint8_t*)0x0 = t944;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t945;
    *(uint8_t*)0x0 = t945;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t946;
    *(uint8_t*)0x0 = t946;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t947;
    *(uint8_t*)0x0 = t947;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t948;
    *(uint8_t*)0x0 = t948;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t949;
    *(uint8_t*)0x0 = t949;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t950;
    *(uint8_t*)0x0 = t950;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t951;
    *(uint8_t*)0x0 = t951;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t952;
    *(uint8_t*)0x0 = t952;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t953;
    *(uint8_t*)0x0 = t953;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t954;
    *(uint8_t*)0x0 = t954;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t955;
    *(uint8_t*)0x0 = t955;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t956;
    *(uint8_t*)0x0 = t956;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t957;
    *(uint8_t*)0x0 = t957;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t958;
    *(uint8_t*)0x0 = t958;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t959;
    *(uint8_t*)0x0 = t959;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;
```
