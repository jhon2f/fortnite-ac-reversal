# Devirtualized pseudocode — chain driver_1403fb02e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403fb02e` |
| seed | `0x17f39d84e486f734` |
| insns_emulated | `3269` |
| expected_insns | `758` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404450c5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2871 |
| raw mem_writes | 3087 |
| stmts after lifting | 5958 |
| constant-only writes before fold | 3762 |
| constant-only writes after fold  | 3762 |
| byte-stores coalesced | 322 |
| stmts killed by DCE | 2853 |
| CSE duplicate RHS avoided | 21 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff0f0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v5508 * v5510)
    t2 = (v5512 - v5486)
    t3 = (v5510 - v5486)
    t4 = (v5530 - v5526)
    t5 = (v5550 + v5486)
    t6 = (v5570 & v5566)
    t7 = (v5572 + v5572)
    t8 = (v5566 + v5568)
    t9 = (v5587 - v5579)
   t10 = (v5605 & v5607)
   t11 = (v5595 & v5607)
   t12 = (v5623 >> 0x23)
   t13 = (v5568 >> 0x22)
   t14 = zext<?>(v5639)
   t15 = (v5597 & v5607)
   t16 = concat(0x0, (((~(v5665) & ~(v5669)) == 1) ? 0x1 : 0x0))
   t17 = zext<?>(v5673)
   t18 = zext<?>(v5689)
   t19 = zext<?>(v5698)
   t20 = zext<?>(v5707)
   t21 = (v5708 << 0x23)
   t22 = (v5756 | v5649)
   t23 = (v5918 - v5763)
   t24 = (v5937 + v5763)
   t25 = (v6192 * v6194)
   t26 = (v6196 - v6185)
   t27 = (v6194 - v6185)
   t28 = (v6185 + v6208)
   t29 = (v6212 - v6208)
   t30 = (v6353 - v6346)
   t31 = (v6363 + v6346)
   t32 = (v6386 - v5763)
   t33 = (v6396 + v5763)
   t34 = (v6428 - v6421)
   t35 = (v6438 + v6430)
   t36 = (v6450 + v6458)
   t37 = (v6481 - v6483)
   t38 = (v6493 + v6483)
   t39 = (v11061 ^ v11057)
   t40 = (v11063 * v11057)
   t41 = (v11074 >> 0x3c)
   t42 = (v11083 >> 0x20)
   t43 = (v11085 >> (zext<64>(extract<7:0>(v11076)) & 0x3f))
   t44 = (v11092 ^ v11070)
   t45 = (v11110 * v11057)
   t46 = (v11123 ^ v11121)
   t47 = (v11125 * v11121)
   t48 = (v11136 >> 0x3c)
   t49 = (v11145 >> 0x20)
   t50 = (v11147 >> (zext<64>(extract<7:0>(v11138)) & 0x3f))
   t51 = (v11154 ^ v11132)
   t52 = (v11161 * v11121)
   t53 = (v11168 ^ v11117)
   t54 = (v11181 ^ v11179)
   t55 = (v11185 * v11179)
   t56 = (v11196 >> 0x3c)
   t57 = (v11205 >> 0x20)
   t58 = (v11207 >> (zext<64>(extract<7:0>(v11198)) & 0x3f))
   t59 = (v11221 ^ v11172)
   t60 = (v11214 ^ v11192)
   t61 = (v11230 * v11179)
   t62 = (v11237 ^ v11117)
   t63 = (v11248 ^ v11241)
   t64 = (v11250 | v11223)
   t65 = (v11266 ^ v11264)
   t66 = (v11268 * v11264)
   t67 = (v11279 >> 0x3c)
   t68 = (v11288 >> 0x20)
   t69 = (v11290 >> (zext<64>(extract<7:0>(v11281)) & 0x3f))
   t70 = (v11297 ^ v11275)
   t71 = (v11304 * v11264)
   t72 = (v11311 ^ v11117)
   t73 = (v11322 ^ v11315)
   t74 = (v11324 | v11257)
   t75 = concat(0x0, ((v11393 == 1) ? 0x1 : 0x0))
   t76 = (v11421 ^ v11419)
   t77 = (v11423 * v11419)
   t78 = (v11434 >> 0x3c)
   t79 = (v11443 >> 0x20)
   t80 = (v11445 >> (zext<64>(extract<7:0>(v11436)) & 0x3f))
   t81 = (v11452 ^ v11430)
   t82 = (v11459 * v11419)
   t83 = (v11466 ^ v11117)
   t84 = (v11514 + v11506)
   t85 = (v11528 ^ v11524)
   t86 = (v11530 * v11524)
   t87 = (v11541 >> 0x3c)
   t88 = (v11550 >> 0x20)
   t89 = (v11552 >> (zext<64>(extract<7:0>(v11543)) & 0x3f))
   t90 = (v11559 ^ v11537)
   t91 = (v11575 ^ v11573)
   t92 = (v11579 * v11573)
   t93 = (v11590 >> 0x3c)
   t94 = (v11599 >> 0x20)
   t95 = (v11601 >> (zext<64>(extract<7:0>(v11592)) & 0x3f))
   t96 = (v11566 * v11524)
   t97 = (v11608 ^ v11586)
   t98 = (v11619 * v11573)
   t99 = (v11626 ^ v11615)
  t100 = (v11639 ^ v11637)
  t101 = (v11641 * v11637)
  t102 = (v11652 >> 0x3c)
  t103 = (v11661 >> 0x20)
  t104 = (v11663 >> (zext<64>(extract<7:0>(v11654)) & 0x3f))
  t105 = (v11677 ^ v11630)
  t106 = (v11670 ^ v11648)
  t107 = (v11699 * v11637)
  t108 = (v11706 ^ v11615)
  t109 = (v11717 ^ v11710)
  t110 = (v11798 | v11719)
  t111 = concat(0x70488c43bc7e6, ((v11805 == 1) ? 0x1 : 0x0))
  t112 = (v11818 ^ v11816)
  t113 = (v11820 * v11816)
  t114 = (v11831 >> 0x3c)
  t115 = (v11840 >> 0x20)
  t116 = (v11842 >> (zext<64>(extract<7:0>(v11833)) & 0x3f))
  t117 = (v11849 ^ v11827)
  t118 = (v11856 * v11816)
  t119 = (v11863 ^ v11615)
  t120 = (v11874 ^ v11867)
  t121 = concat(0x0, ((v11881 == 1) ? 0x1 : 0x0))
  t122 = (v11922 ^ v11920)
  t123 = (v11924 * v11920)
  t124 = (v11935 >> 0x3c)
  t125 = (v11944 >> 0x20)
  t126 = (v11946 >> (zext<64>(extract<7:0>(v11937)) & 0x3f))
  t127 = (v11953 ^ v11931)
  t128 = (v11960 * v11920)
  t129 = (v11967 ^ v11615)
  t130 = (v12007 + v11999)
  t131 = (v12021 ^ v12017)
  t132 = (v12023 * v12017)
  t133 = (v12034 >> 0x3c)
  t134 = (v12043 >> 0x20)
  t135 = (v12045 >> (zext<64>(extract<7:0>(v12036)) & 0x3f))
  t136 = (v12052 ^ v12030)
  t137 = (v12083 * v12017)
  t138 = (v12096 ^ v12094)
  t139 = (v12098 * v12094)
  t140 = (v12109 >> 0x3c)
  t141 = (v12118 >> 0x20)
  t142 = (v12120 >> (zext<64>(extract<7:0>(v12111)) & 0x3f))
  t143 = (v12127 ^ v12105)
  t144 = (v12134 * v12094)
  t145 = (v12090 ^ v12141)
  t146 = (v12152 ^ v12145)
  t147 = (v11183 ^ v12161)
  t148 = (v12163 * v12161)
  t149 = (v12174 >> 0x3c)
  t150 = (v12183 >> 0x20)
  t151 = (v12185 >> (zext<64>(extract<7:0>(v12176)) & 0x3f))
  t152 = (v12192 ^ v12170)
  t153 = (v12199 * v12161)
  t154 = (v12206 ^ v12141)
  t155 = (v12219 ^ v12217)
  t156 = (v12221 * v12217)
  t157 = (v12232 >> 0x3c)
  t158 = (v12241 >> 0x20)
  t159 = (v12243 >> (zext<64>(extract<7:0>(v12234)) & 0x3f))
  t160 = (v12257 ^ v12210)
  t161 = (v12259 | v12154)
  t162 = (v12250 ^ v12228)
  t163 = (v12273 * v12217)
  t164 = (v12280 ^ v12141)
  t165 = (v12291 ^ v12284)
  t166 = (v12293 | v12266)
  t167 = concat(0x0, ((v12324 == 1) ? 0x1 : 0x0))
  t168 = (v12019 ^ v12339)
  t169 = (v12341 * v12339)
  t170 = (v12352 >> 0x3c)
  t171 = (v12361 >> 0x20)
  t172 = (v12363 >> (zext<64>(extract<7:0>(v12354)) & 0x3f))
  t173 = (v12370 ^ v12348)
  t174 = (v12377 * v12339)
  t175 = (v12384 ^ v12141)
  t176 = (v12438 + v12430)
  t177 = (v12578 * v12574)
  t178 = (v12566 + v12611)
  t179 = (v12654 + v12646)
  t180 = (v12670 * v12576)
  t181 = (v12703 + v12695)
  t182 = (v12713 * v12576)
  t183 = (v12721 * v12719)
  t184 = (v12810 - v12812)
  t185 = (v12861 - v12812)
  t186 = zext<?>(v13177)
  t187 = zext<?>(v13185)
  t188 = (v13233 * v13235)
  t189 = (v13235 * v13252)
  t190 = zext<?>(v13269)
  t191 = (v13306 >> 0x1f)
  t192 = zext<?>(v13317)
  t193 = zext<?>(v13320)
  t194 = concat(0x0, (((~(v13337) & ~(v13341)) == 1) ? 0x1 : 0x0))
  t195 = concat(0x0, (((~(v13354) & ~(v13358)) == 1) ? 0x1 : 0x0))
  t196 = zext<?>(v13362)
  t197 = zext<?>(v13373)
  t198 = zext<?>(v13381)
  t199 = zext<?>(v13390)
  t200 = zext<?>(v13399)
  t201 = (v13391 << 0x1f)
  t202 = (v13428 >> 0x3e)
  t203 = concat(0x0, extract<7:0>(v13430))
  t204 = concat(0x0, (((~(v13448) & ~(v13452)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v13456)
  t206 = concat(extract<63:8>(v13457), ((v13470 == 1) ? 0x1 : 0x0))
  t207 = concat(0x0, ((((~(v13337) & ~(v13341)) == 1) ? 0x1 : 0x0) & ((v13470 == 1) ? 0x1 : 0x0)))
  t208 = concat(0x0, (((((~(v13337) & ~(v13341)) == 1) ? 0x1 : 0x0) & ((v13470 == 1) ? 0x1 : 0x0)) | (((~(v13448) & ~(v13452)) == 1) ? 0x1 : 0x0)))
  t209 = concat(extract<63:8>(v13457), (((~(v13490) & ~(v13494)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v13498)
  t211 = zext<?>(v13507)
  t212 = concat(extract<63:8>(v13374), ((v13521 == 1) ? 0x1 : 0x0))
  t213 = concat(0x0, (extract<7:0>(v13430) + (((((~(v13337) & ~(v13341)) == 1) ? 0x1 : 0x0) & ((v13470 == 1) ? 0x1 : 0x0)) | (((~(v13448) & ~(v13452)) == 1) ? 0x1 : 0x0))))
  t214 = concat(0x0, ((((~(v13354) & ~(v13358)) == 1) ? 0x1 : 0x0) & ((v13521 == 1) ? 0x1 : 0x0)))
  t215 = concat(0x0, (((((~(v13354) & ~(v13358)) == 1) ? 0x1 : 0x0) & ((v13521 == 1) ? 0x1 : 0x0)) | (((~(v13490) & ~(v13494)) == 1) ? 0x1 : 0x0)))
  t216 = concat(0x0, ((((((~(v13354) & ~(v13358)) == 1) ? 0x1 : 0x0) & ((v13521 == 1) ? 0x1 : 0x0)) | (((~(v13490) & ~(v13494)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13430)))
  t217 = concat(0x0, ((extract<7:0>(v13430) + (((((~(v13337) & ~(v13341)) == 1) ? 0x1 : 0x0) & ((v13470 == 1) ? 0x1 : 0x0)) | (((~(v13448) & ~(v13452)) == 1) ? 0x1 : 0x0))) - ((((((~(v13354) & ~(v13358)) == 1) ? 0x1 : 0x0) & ((v13521 == 1) ? 0x1 : 0x0)) | (((~(v13490) & ~(v13494)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13430))))
  t218 = zext<?>(v13572)
  t219 = (v13573 << 0x3e)
  t220 = (v13414 & v13582)
  t221 = (v13584 + v13254)
  t222 = (v13591 + v13575)
  t223 = (v13254 + v13613)
  t224 = (v13645 * v13652)
  t225 = (v13658 * v13652)
  t226 = (v13972 | v11719)
  t227 = (v13974 | v11679)
  t228 = concat(extract<63:8>(v13718), ((v14001 == 0) ? 0x1 : 0x0))
  t229 = concat(extract<63:8>(v13718), (((v14001 == 0) ? 0x1 : 0x0) | 0x1))
  t230 = concat(extract<63:8>(v13718), ((((v14001 == 0) ? 0x1 : 0x0) | 0x1) & 0x1))
  t231 = zext<?>(v14167)
  t232 = (v14144 * v14172)
  t233 = (v14197 + v14179)
  t234 = -(v14298)
  t235 = (v14314 - v14298)
  t236 = (v14337 + v14329)
  t237 = (v14398 + v11971)
  t238 = (v14400 + v14412)
  t239 = (v14412 + v12388)
  t240 = (v14458 + v14450)
  t241 = zext<?>(v14834)
  t242 = zext<?>(v14985)
  t243 = zext<?>(v15046)
  t244 = zext<?>(v15107)
  t245 = zext<?>(v15438)
  t246 = zext<?>(v15529)
  t247 = (v16260 ^ v16258)
  t248 = (v16262 * v16258)
  t249 = (v16273 >> 0x3c)
  t250 = (v16282 >> 0x20)
  t251 = (v16284 >> (zext<64>(extract<7:0>(v16275)) & 0x3f))
  t252 = (v16300 ^ v16298)
  t253 = (v16302 * v16298)
  t254 = (v16313 >> 0x3c)
  t255 = (v16333 >> 0x20)
  t256 = (v16335 >> (zext<64>(extract<7:0>(v16315)) & 0x3f))
  t257 = (v16291 ^ v16269)
  t258 = (v16349 * v16258)
  t259 = (v16342 ^ v16309)
  t260 = (v16360 * v16298)
  t261 = (v16367 ^ v16356)
  t262 = (v16378 ^ v16371)
  t263 = (v16402 ^ v16400)
  t264 = (v16404 * v16400)
  t265 = (v16415 >> 0x3c)
  t266 = (v16424 >> 0x20)
  t267 = (v16426 >> (zext<64>(extract<7:0>(v16417)) & 0x3f))
  t268 = (v16433 ^ v16411)
  t269 = (v16440 * v16400)
  t270 = (v16447 ^ v16356)
  t271 = (v16458 ^ v16451)
  t272 = (v16482 ^ v16480)
  t273 = (v16495 * v16480)
  t274 = (v16506 >> 0x3c)
  t275 = (v16515 >> 0x20)
  t276 = (v16517 >> (zext<64>(extract<7:0>(v16508)) & 0x3f))
  t277 = (v16524 ^ v16502)
  t278 = (v16531 * v16480)
  t279 = (v16538 ^ v16356)
  t280 = (v16549 ^ v16542)
  t281 = (v16607 | v16387)
  t282 = (v16609 | v16551)
  t283 = concat(0x0, ((v16628 == 1) ? 0x1 : 0x0))
  t284 = (v16256 ^ v16632)
  t285 = (v16634 * v16632)
  t286 = (v16645 >> 0x3c)
  t287 = (v16654 >> 0x20)
  t288 = (v16656 >> (zext<64>(extract<7:0>(v16647)) & 0x3f))
  t289 = (v16663 ^ v16641)
  t290 = (v16670 * v16632)
  t291 = (v16677 ^ v16356)
  t292 = (v16681 - v16688)
  t293 = (v16704 + v16696)
  t294 = zext<?>(v16714)
  t295 = (v16706 * v16715)
  t296 = (v16735 + v16688)
  t297 = (v16821 + v16747)
  t298 = (v16872 + v16864)
  t299 = (v16893 + v16864)
  t300 = (v17790 - v17792)
  t301 = (v17821 - v17819)
  t302 = (v18230 - v16739)
  t303 = (v18261 + v18253)
  t304 = (v18287 + v18279)
  t305 = (v18320 | v16575)
  t306 = (v18344 * v18352)
  t307 = (v18403 - v18363)
  t308 = (v18758 - v18825)
  t309 = (v18904 * v18906)
  t310 = (v18916 - v18908)
  t311 = (v18924 + v18932)
  t312 = (v18906 - v18908)
  t313 = (v18908 + v18976)
  t314 = -(v19394)
  t315 = (v19538 | v16460)
  t316 = (v19540 | v16380)
  t317 = concat(0x0, ((v19586 == 0) ? 0x1 : 0x0))
  t318 = concat(0x0, (((v19586 == 0) ? 0x1 : 0x0) & 0x8a))
  t319 = zext<?>(v19679)
  t320 = (v19689 * v19555)
  t321 = (v18352 * v16895)
  t322 = (v19725 + v19721)
  t323 = (v19735 - v19727)
  t324 = (v19737 + v19745)
  t325 = (v19755 - v19721)
  t326 = (v19721 + v18976)
  t327 = (v19864 * v18322)
  t328 = -(v19872)
  t329 = (v19884 + v19876)
  t330 = (v19906 + v19898)
  t331 = (v19928 + v19920)
  t332 = (v19942 + v19872)
  t333 = (v19982 + v19974)
  t334 = (v19984 + v18301)
  t335 = extract<63:56>(v2048)
  t336 = extract<55:48>(v2048)
  t337 = extract<47:40>(v2048)
  t338 = extract<39:32>(v2048)
  t339 = extract<31:24>(v2048)
  t340 = extract<23:16>(v2048)
  t341 = extract<15:8>(v2048)
  t342 = extract<63:56>(v2050)
  t343 = extract<55:48>(v2050)
  t344 = extract<47:40>(v2050)
  t345 = extract<39:32>(v2050)
  t346 = extract<31:24>(v2050)
  t347 = extract<23:16>(v2050)
  t348 = extract<15:8>(v2050)
  t349 = extract<63:56>(v2054)
  t350 = extract<55:48>(v2054)
  t351 = extract<47:40>(v2054)
  t352 = extract<39:32>(v2054)
  t353 = extract<31:24>(v2054)
  t354 = extract<23:16>(v2054)
  t355 = extract<15:8>(v2054)
  t356 = extract<63:56>(v2058)
  t357 = extract<55:48>(v2058)
  t358 = extract<47:40>(v2058)
  t359 = extract<39:32>(v2058)
  t360 = extract<31:24>(v2058)
  t361 = extract<23:16>(v2058)
  t362 = extract<15:8>(v2058)
  t363 = extract<63:56>(v2056)
  t364 = extract<55:48>(v2056)
  t365 = extract<47:40>(v2056)
  t366 = extract<39:32>(v2056)
  t367 = extract<31:24>(v2056)
  t368 = extract<23:16>(v2056)
  t369 = extract<15:8>(v2056)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2053)
  t378 = extract<55:48>(v2053)
  t379 = extract<47:40>(v2053)
  t380 = extract<39:32>(v2053)
  t381 = extract<31:24>(v2053)
  t382 = extract<23:16>(v2053)
  t383 = extract<15:8>(v2053)
  t384 = extract<63:56>(v2055)
  t385 = extract<55:48>(v2055)
  t386 = extract<47:40>(v2055)
  t387 = extract<39:32>(v2055)
  t388 = extract<31:24>(v2055)
  t389 = extract<23:16>(v2055)
  t390 = extract<15:8>(v2055)
  t391 = extract<63:56>(v2057)
  t392 = extract<55:48>(v2057)
  t393 = extract<47:40>(v2057)
  t394 = extract<39:32>(v2057)
  t395 = extract<31:24>(v2057)
  t396 = extract<23:16>(v2057)
  t397 = extract<15:8>(v2057)
  t398 = extract<63:56>(v2403)
  t399 = extract<55:48>(v2403)
  t400 = extract<47:40>(v2403)
  t401 = extract<39:32>(v2403)
  t402 = extract<31:24>(v2403)
  t403 = extract<23:16>(v2403)
  t404 = extract<15:8>(v2403)
  t405 = extract<63:56>(v2059)
  t406 = extract<55:48>(v2059)
  t407 = extract<47:40>(v2059)
  t408 = extract<39:32>(v2059)
  t409 = extract<31:24>(v2059)
  t410 = extract<23:16>(v2059)
  t411 = extract<15:8>(v2059)
  t412 = extract<63:56>(v2049)
  t413 = extract<55:48>(v2049)
  t414 = extract<47:40>(v2049)
  t415 = extract<39:32>(v2049)
  t416 = extract<31:24>(v2049)
  t417 = extract<23:16>(v2049)
  t418 = extract<15:8>(v2049)
  t419 = extract<63:56>(v3316)
  t420 = extract<55:48>(v3316)
  t421 = extract<47:40>(v3316)
  t422 = extract<39:32>(v3316)
  t423 = extract<31:24>(v3316)
  t424 = extract<23:16>(v3316)
  t425 = extract<15:8>(v3316)
  t426 = extract<63:56>(v3329)
  t427 = extract<55:48>(v3329)
  t428 = extract<47:40>(v3329)
  t429 = extract<39:32>(v3329)
  t430 = extract<31:24>(v3329)
  t431 = extract<23:16>(v3329)
  t432 = extract<15:8>(v3329)
  t433 = extract<63:56>(v3344)
  t434 = extract<55:48>(v3344)
  t435 = extract<47:40>(v3344)
  t436 = extract<39:32>(v3344)
  t437 = extract<31:24>(v3344)
  t438 = extract<23:16>(v3344)
  t439 = extract<15:8>(v3344)
  t440 = extract<63:56>(v3357)
  t441 = extract<55:48>(v3357)
  t442 = extract<47:40>(v3357)
  t443 = extract<39:32>(v3357)
  t444 = extract<31:24>(v3357)
  t445 = extract<23:16>(v3357)
  t446 = extract<15:8>(v3357)
  t447 = extract<63:56>(v3396)
  t448 = extract<55:48>(v3396)
  t449 = extract<47:40>(v3396)
  t450 = extract<39:32>(v3396)
  t451 = extract<31:24>(v3396)
  t452 = extract<23:16>(v3396)
  t453 = extract<15:8>(v3396)
  t454 = extract<63:56>(v3409)
  t455 = extract<55:48>(v3409)
  t456 = extract<47:40>(v3409)
  t457 = extract<39:32>(v3409)
  t458 = extract<31:24>(v3409)
  t459 = extract<23:16>(v3409)
  t460 = extract<15:8>(v3409)
  t461 = extract<63:56>(v3422)
  t462 = extract<55:48>(v3422)
  t463 = extract<47:40>(v3422)
  t464 = extract<39:32>(v3422)
  t465 = extract<31:24>(v3422)
  t466 = extract<23:16>(v3422)
  t467 = extract<15:8>(v3422)
  t468 = extract<63:56>(v3435)
  t469 = extract<55:48>(v3435)
  t470 = extract<47:40>(v3435)
  t471 = extract<39:32>(v3435)
  t472 = extract<31:24>(v3435)
  t473 = extract<23:16>(v3435)
  t474 = extract<15:8>(v3435)
  t475 = extract<63:56>(v3448)
  t476 = extract<55:48>(v3448)
  t477 = extract<47:40>(v3448)
  t478 = extract<39:32>(v3448)
  t479 = extract<31:24>(v3448)
  t480 = extract<23:16>(v3448)
  t481 = extract<15:8>(v3448)
  t482 = (extract<31:0>(v5632) & 0x1a9ca5ee)
  t483 = (v5649 - v5616)
  t484 = (extract<31:0>(v5671) | v5639)
  t485 = (v5616 - v5609)
  t486 = (extract<31:0>(v5625) + zext<?>(v5683))
  t487 = (v5689 - v5673)
  t488 = (v5698 + 0xd4e52f7)
  t489 = extract<63:56>(v5558)
  t490 = extract<55:48>(v5558)
  t491 = extract<47:40>(v5558)
  t492 = extract<39:32>(v5558)
  t493 = extract<31:24>(v5558)
  t494 = extract<23:16>(v5558)
  t495 = extract<15:8>(v5558)
  t496 = extract<63:56>(v5949)
  t497 = extract<55:48>(v5949)
  t498 = extract<47:40>(v5949)
  t499 = extract<39:32>(v5949)
  t500 = extract<31:24>(v5949)
  t501 = extract<23:16>(v5949)
  t502 = extract<15:8>(v5949)
  t503 = extract<63:56>(v6240)
  t504 = extract<55:48>(v6240)
  t505 = extract<47:40>(v6240)
  t506 = extract<39:32>(v6240)
  t507 = extract<31:24>(v6240)
  t508 = extract<23:16>(v6240)
  t509 = extract<15:8>(v6240)
  t510 = extract<63:56>(v6367)
  t511 = extract<55:48>(v6367)
  t512 = extract<47:40>(v6367)
  t513 = extract<39:32>(v6367)
  t514 = extract<31:24>(v6367)
  t515 = extract<23:16>(v6367)
  t516 = extract<15:8>(v6367)
  t517 = extract<63:56>(v6400)
  t518 = extract<55:48>(v6400)
  t519 = extract<47:40>(v6400)
  t520 = extract<39:32>(v6400)
  t521 = extract<31:24>(v6400)
  t522 = extract<23:16>(v6400)
  t523 = extract<15:8>(v6400)
  t524 = extract<63:56>(v6462)
  t525 = extract<55:48>(v6462)
  t526 = extract<47:40>(v6462)
  t527 = extract<39:32>(v6462)
  t528 = extract<31:24>(v6462)
  t529 = extract<23:16>(v6462)
  t530 = extract<15:8>(v6462)
  t531 = extract<63:56>(v6497)
  t532 = extract<55:48>(v6497)
  t533 = extract<47:40>(v6497)
  t534 = extract<39:32>(v6497)
  t535 = extract<31:24>(v6497)
  t536 = extract<23:16>(v6497)
  t537 = extract<15:8>(v6497)
  t538 = extract<63:56>(v6615)
  t539 = extract<55:48>(v6615)
  t540 = extract<47:40>(v6615)
  t541 = extract<39:32>(v6615)
  t542 = extract<31:24>(v6615)
  t543 = extract<23:16>(v6615)
  t544 = extract<15:8>(v6615)
  t545 = extract<63:56>(v7339)
  t546 = extract<55:48>(v7339)
  t547 = extract<47:40>(v7339)
  t548 = extract<39:32>(v7339)
  t549 = extract<31:24>(v7339)
  t550 = extract<23:16>(v7339)
  t551 = extract<15:8>(v7339)
  t552 = extract<63:56>(v7352)
  t553 = extract<55:48>(v7352)
  t554 = extract<47:40>(v7352)
  t555 = extract<39:32>(v7352)
  t556 = extract<31:24>(v7352)
  t557 = extract<23:16>(v7352)
  t558 = extract<15:8>(v7352)
  t559 = extract<63:56>(v7378)
  t560 = extract<55:48>(v7378)
  t561 = extract<47:40>(v7378)
  t562 = extract<39:32>(v7378)
  t563 = extract<31:24>(v7378)
  t564 = extract<23:16>(v7378)
  t565 = extract<15:8>(v7378)
  t566 = extract<63:56>(v7404)
  t567 = extract<55:48>(v7404)
  t568 = extract<47:40>(v7404)
  t569 = extract<39:32>(v7404)
  t570 = extract<31:24>(v7404)
  t571 = extract<23:16>(v7404)
  t572 = extract<15:8>(v7404)
  t573 = extract<63:56>(v7417)
  t574 = extract<55:48>(v7417)
  t575 = extract<47:40>(v7417)
  t576 = extract<39:32>(v7417)
  t577 = extract<31:24>(v7417)
  t578 = extract<23:16>(v7417)
  t579 = extract<15:8>(v7417)
  t580 = extract<63:56>(v7430)
  t581 = extract<55:48>(v7430)
  t582 = extract<47:40>(v7430)
  t583 = extract<39:32>(v7430)
  t584 = extract<31:24>(v7430)
  t585 = extract<23:16>(v7430)
  t586 = extract<15:8>(v7430)
  t587 = extract<63:56>(v7443)
  t588 = extract<55:48>(v7443)
  t589 = extract<47:40>(v7443)
  t590 = extract<39:32>(v7443)
  t591 = extract<31:24>(v7443)
  t592 = extract<23:16>(v7443)
  t593 = extract<15:8>(v7443)
  t594 = extract<63:56>(v7456)
  t595 = extract<55:48>(v7456)
  t596 = extract<47:40>(v7456)
  t597 = extract<39:32>(v7456)
  t598 = extract<31:24>(v7456)
  t599 = extract<23:16>(v7456)
  t600 = extract<15:8>(v7456)
  t601 = extract<63:56>(v7469)
  t602 = extract<55:48>(v7469)
  t603 = extract<47:40>(v7469)
  t604 = extract<39:32>(v7469)
  t605 = extract<31:24>(v7469)
  t606 = extract<23:16>(v7469)
  t607 = extract<15:8>(v7469)
  t608 = extract<63:56>(v11679)
  t609 = extract<55:48>(v11679)
  t610 = extract<47:40>(v11679)
  t611 = extract<39:32>(v11679)
  t612 = extract<31:24>(v11679)
  t613 = extract<23:16>(v11679)
  t614 = extract<15:8>(v11679)
  t615 = extract<63:56>(v11719)
  t616 = extract<55:48>(v11719)
  t617 = extract<47:40>(v11719)
  t618 = extract<39:32>(v11719)
  t619 = extract<31:24>(v11719)
  t620 = extract<23:16>(v11719)
  t621 = extract<15:8>(v11719)
  t622 = extract<63:56>(v11876)
  t623 = extract<55:48>(v11876)
  t624 = extract<47:40>(v11876)
  t625 = extract<39:32>(v11876)
  t626 = extract<31:24>(v11876)
  t627 = extract<23:16>(v11876)
  t628 = extract<15:8>(v11876)
  t629 = extract<63:56>(v11971)
  t630 = extract<55:48>(v11971)
  t631 = extract<47:40>(v11971)
  t632 = extract<39:32>(v11971)
  t633 = extract<31:24>(v11971)
  t634 = extract<23:16>(v11971)
  t635 = extract<15:8>(v11971)
  t636 = extract<63:56>(v12388)
  t637 = extract<55:48>(v12388)
  t638 = extract<47:40>(v12388)
  t639 = extract<39:32>(v12388)
  t640 = extract<31:24>(v12388)
  t641 = extract<23:16>(v12388)
  t642 = extract<15:8>(v12388)
  t643 = extract<63:56>(v12791)
  t644 = extract<55:48>(v12791)
  t645 = extract<47:40>(v12791)
  t646 = extract<39:32>(v12791)
  t647 = extract<31:24>(v12791)
  t648 = extract<23:16>(v12791)
  t649 = extract<15:8>(v12791)
  t650 = extract<63:56>(v12942)
  t651 = extract<55:48>(v12942)
  t652 = extract<47:40>(v12942)
  t653 = extract<39:32>(v12942)
  t654 = extract<31:24>(v12942)
  t655 = extract<23:16>(v12942)
  t656 = extract<15:8>(v12942)
  t657 = extract<31:0>(v13175)
  t658 = extract<63:56>(v13237)
  t659 = extract<55:48>(v13237)
  t660 = extract<47:40>(v13237)
  t661 = extract<39:32>(v13237)
  t662 = extract<31:24>(v13237)
  t663 = extract<23:16>(v13237)
  t664 = extract<15:8>(v13237)
  t665 = (v13185 & 0x7fffffff)
  t666 = extract<31:0>(v13310)
  t667 = -(v13269)
  t668 = (v13317 + extract<31:0>(v13343))
  t669 = (v13362 & 0x7fffffff)
  t670 = (v13362 - v13320)
  t671 = (v13381 - extract<31:0>(v13360))
  t672 = (0x7fffffff & v13390)
  t673 = -(v13373)
  t674 = (extract<31:0>(v13310) + extract<31:0>(v13343))
  t675 = (v13456 & 0x7fffffff)
  t676 = (v13399 - v13373)
  t677 = (v13320 + extract<31:0>(v13360))
  t678 = -(v13498)
  t679 = (v13507 & 0x7fffffff)
  t680 = ((extract<7:0>(v13430) + (((((~(v13337) & ~(v13341)) == 1) ? 0x1 : 0x0) & ((v13470 == 1) ? 0x1 : 0x0)) | (((~(v13448) & ~(v13452)) == 1) ? 0x1 : 0x0))) - ((((((~(v13354) & ~(v13358)) == 1) ? 0x1 : 0x0) & ((v13521 == 1) ? 0x1 : 0x0)) | (((~(v13490) & ~(v13494)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v13430)))
  t681 = zext<?>(v13571)
  t682 = extract<63:56>(v14018)
  t683 = extract<55:48>(v14018)
  t684 = extract<47:40>(v14018)
  t685 = extract<39:32>(v14018)
  t686 = extract<31:24>(v14018)
  t687 = extract<23:16>(v14018)
  t688 = extract<15:8>(v14018)
  t689 = extract<63:56>(v14031)
  t690 = extract<55:48>(v14031)
  t691 = extract<47:40>(v14031)
  t692 = extract<39:32>(v14031)
  t693 = extract<31:24>(v14031)
  t694 = extract<23:16>(v14031)
  t695 = extract<15:8>(v14031)
  t696 = extract<63:56>(v13718)
  t697 = extract<55:48>(v13718)
  t698 = extract<47:40>(v13718)
  t699 = extract<39:32>(v13718)
  t700 = extract<31:24>(v13718)
  t701 = extract<23:16>(v13718)
  t702 = extract<15:8>(v13718)
  t703 = ((((v14001 == 0) ? 0x1 : 0x0) | 0x1) & 0x1)
  t704 = zext<?>(v14166)
  t705 = extract<63:56>(v14205)
  t706 = extract<55:48>(v14205)
  t707 = extract<47:40>(v14205)
  t708 = extract<39:32>(v14205)
  t709 = extract<31:24>(v14205)
  t710 = extract<23:16>(v14205)
  t711 = extract<15:8>(v14205)
  t712 = extract<63:56>(v14379)
  t713 = extract<55:48>(v14379)
  t714 = extract<47:40>(v14379)
  t715 = extract<39:32>(v14379)
  t716 = extract<31:24>(v14379)
  t717 = extract<23:16>(v14379)
  t718 = extract<15:8>(v14379)
  t719 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v14388, v14389, v14390, v14391, v14392, v14393, v14394, v14395)
  t720 = concat(v14214, v14215, v14216, v14217, v14218, v14219, v14220, v14221, v14128, v14129, v14130, v14131, v14132, v14133, v14134, v14135)
  t721 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v6376, v6377, v6378, v6379, v6380, v6381, v6382, v6383)
  t722 = concat(v14095, v14096, v14097, v14098, v14099, v14100, v14101, v14102, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t723 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v14034, v14035, v14036, v14037, v14038, v14039, v14040, v14041)
  t724 = concat(v14021, v14022, v14023, v14024, v14025, v14026, v14027, v14028, v14008, v14009, v14010, v14011, v14012, v14013, v14014, v14015)
  t725 = extract<63:56>(v14744)
  t726 = extract<55:48>(v14744)
  t727 = extract<47:40>(v14744)
  t728 = extract<39:32>(v14744)
  t729 = extract<31:24>(v14744)
  t730 = extract<23:16>(v14744)
  t731 = extract<15:8>(v14744)
  t732 = extract<63:56>(v16380)
  t733 = extract<55:48>(v16380)
  t734 = extract<47:40>(v16380)
  t735 = extract<39:32>(v16380)
  t736 = extract<31:24>(v16380)
  t737 = extract<23:16>(v16380)
  t738 = extract<15:8>(v16380)
  t739 = extract<63:56>(v16460)
  t740 = extract<55:48>(v16460)
  t741 = extract<47:40>(v16460)
  t742 = extract<39:32>(v16460)
  t743 = extract<31:24>(v16460)
  t744 = extract<23:16>(v16460)
  t745 = extract<15:8>(v16460)
  t746 = extract<63:56>(v16256)
  t747 = extract<55:48>(v16256)
  t748 = extract<47:40>(v16256)
  t749 = extract<39:32>(v16256)
  t750 = extract<31:24>(v16256)
  t751 = extract<23:16>(v16256)
  t752 = extract<15:8>(v16256)
  t753 = extract<63:56>(v16551)
  t754 = extract<55:48>(v16551)
  t755 = extract<47:40>(v16551)
  t756 = extract<39:32>(v16551)
  t757 = extract<31:24>(v16551)
  t758 = extract<23:16>(v16551)
  t759 = extract<15:8>(v16551)
  t760 = (extract<31:0>(v16630) & 0x1)
  t761 = extract<63:56>(v16715)
  t762 = extract<55:48>(v16715)
  t763 = extract<47:40>(v16715)
  t764 = extract<39:32>(v16715)
  t765 = extract<31:24>(v16714)
  t766 = extract<23:16>(v16714)
  t767 = extract<15:8>(v16714)
  t768 = extract<63:56>(v16739)
  t769 = extract<55:48>(v16739)
  t770 = extract<47:40>(v16739)
  t771 = extract<39:32>(v16739)
  t772 = extract<31:24>(v16739)
  t773 = extract<23:16>(v16739)
  t774 = extract<15:8>(v16739)
  t775 = extract<63:56>(v16823)
  t776 = extract<55:48>(v16823)
  t777 = extract<47:40>(v16823)
  t778 = extract<39:32>(v16823)
  t779 = extract<31:24>(v16823)
  t780 = extract<23:16>(v16823)
  t781 = extract<15:8>(v16823)
  t782 = extract<63:56>(v16874)
  t783 = extract<55:48>(v16874)
  t784 = extract<47:40>(v16874)
  t785 = extract<39:32>(v16874)
  t786 = extract<31:24>(v16874)
  t787 = extract<23:16>(v16874)
  t788 = extract<15:8>(v16874)
  t789 = extract<63:56>(v16895)
  t790 = extract<55:48>(v16895)
  t791 = extract<47:40>(v16895)
  t792 = extract<39:32>(v16895)
  t793 = extract<31:24>(v16895)
  t794 = extract<23:16>(v16895)
  t795 = extract<15:8>(v16895)
  t796 = extract<63:56>(v16969)
  t797 = extract<55:48>(v16969)
  t798 = extract<47:40>(v16969)
  t799 = extract<39:32>(v16969)
  t800 = extract<31:24>(v16969)
  t801 = extract<23:16>(v16969)
  t802 = extract<15:8>(v16969)
  t803 = extract<63:56>(v16999)
  t804 = extract<55:48>(v16999)
  t805 = extract<47:40>(v16999)
  t806 = extract<39:32>(v16999)
  t807 = extract<31:24>(v16999)
  t808 = extract<23:16>(v16999)
  t809 = extract<15:8>(v16999)
  t810 = extract<63:56>(v18301)
  t811 = extract<55:48>(v18301)
  t812 = extract<47:40>(v18301)
  t813 = extract<39:32>(v18301)
  t814 = extract<31:24>(v18301)
  t815 = extract<23:16>(v18301)
  t816 = extract<15:8>(v18301)
  t817 = extract<63:56>(v18322)
  t818 = extract<55:48>(v18322)
  t819 = extract<47:40>(v18322)
  t820 = extract<39:32>(v18322)
  t821 = extract<31:24>(v18322)
  t822 = extract<23:16>(v18322)
  t823 = extract<15:8>(v18322)
  t824 = extract<63:56>(v18363)
  t825 = extract<55:48>(v18363)
  t826 = extract<47:40>(v18363)
  t827 = extract<39:32>(v18363)
  t828 = extract<31:24>(v18363)
  t829 = extract<23:16>(v18363)
  t830 = extract<15:8>(v18363)
  t831 = extract<63:56>(v18885)
  t832 = extract<55:48>(v18885)
  t833 = extract<47:40>(v18885)
  t834 = extract<39:32>(v18885)
  t835 = extract<31:24>(v18885)
  t836 = extract<23:16>(v18885)
  t837 = extract<15:8>(v18885)
  t838 = extract<63:56>(v19590)
  t839 = extract<55:48>(v19590)
  t840 = extract<47:40>(v19590)
  t841 = extract<39:32>(v19590)
  t842 = extract<31:24>(v19590)
  t843 = extract<23:16>(v19590)
  t844 = extract<15:8>(v19590)
  t845 = extract<63:56>(v19603)
  t846 = extract<55:48>(v19603)
  t847 = extract<47:40>(v19603)
  t848 = extract<39:32>(v19603)
  t849 = extract<31:24>(v19603)
  t850 = extract<23:16>(v19603)
  t851 = extract<15:8>(v19603)
  t852 = extract<63:56>(v19037)
  t853 = extract<55:48>(v19037)
  t854 = extract<47:40>(v19037)
  t855 = extract<39:32>(v19037)
  t856 = extract<31:24>(v19037)
  t857 = extract<23:16>(v19037)
  t858 = extract<15:8>(v19037)
  t859 = extract<63:56>(v19416)
  t860 = extract<55:48>(v19416)
  t861 = extract<47:40>(v19416)
  t862 = extract<39:32>(v19416)
  t863 = extract<31:24>(v19416)
  t864 = extract<23:16>(v19416)
  t865 = extract<15:8>(v19416)
  t866 = (((v19586 == 0) ? 0x1 : 0x0) & 0x8a)
  t867 = zext<?>(v19678)
  t868 = extract<63:56>(v19702)
  t869 = extract<55:48>(v19702)
  t870 = extract<47:40>(v19702)
  t871 = extract<39:32>(v19702)
  t872 = extract<31:24>(v19702)
  t873 = extract<23:16>(v19702)
  t874 = extract<15:8>(v19702)
  t875 = extract<63:56>(v19829)
  t876 = extract<55:48>(v19829)
  t877 = extract<47:40>(v19829)
  t878 = extract<39:32>(v19829)
  t879 = extract<31:24>(v19829)
  t880 = extract<23:16>(v19829)
  t881 = extract<15:8>(v19829)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1415ba076: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14206fc3b: mov rbp, rsp
    rbp = v2770;

    // 0x14206fc45: mov r9, r12
    r9 = v2673;

    // 0x14206fc48: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14206fc5a: mov rax, rsi
    rax = v2794;

    // 0x14206fc68: mov rcx, rsi
    rcx = v2794;

    // 0x14206fc6b: mov r12, rsi
    r12 = v2794;

    // 0x14206fc7b: mov rbx, rcx
    rbx = v2824;

    // 0x14206fc85: or rdx, rax
    rdx = v2831;

    // 0x14206fc8f: mov rsi, r14
    rsi = v2872;

    // 0x14206fc9f: mov r8, r12
    r8 = v2822;

    // 0x14206fca2: xor r8, rdi
    r8 = v2884;

    // 0x14206fca9: mov rcx, r8
    rcx = v2895;

    // 0x14206fcb0: mov rax, r8
    rax = v2895;

    // 0x14206fcc7: mov r10, r12
    r10 = v2822;

    // 0x14206fcca: xor r10, r8
    r10 = v2931;

    // 0x14206fcd1: mov rcx, r10
    rcx = v2942;

    // 0x14206fcd8: mov r15, r10
    r15 = v2942;

    // 0x14206fd13: mov r8, r12
    r8 = v2822;

    // 0x14206fd16: xor r8, rax
    r8 = v3022;

    // 0x14206fd1d: mov rcx, r8
    rcx = v3033;

    // 0x14206fd24: mov r10, r8
    r10 = v3033;

    // 0x14206fd57: or rcx, rdi
    rcx = v3002;

    // 0x14206fd67: mov r8, r12
    r8 = v2822;

    // 0x14206fd6a: xor r8, rdi
    r8 = v3136;

    // 0x14206fd71: mov rcx, r8
    rcx = v3147;

    // 0x14206fd78: mov r10, r8
    r10 = v3147;

    // 0x14206fdb3: imul rsi, r15
    rsi = v2876;

    // 0x14206fdbe: mov r13, qword ptr [r9 + 0x198]
    r13 = v2731;

    // 0x14206fde0: mov rcx, rdi
    rcx = v3271;

    // 0x14206fdf0: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x14206fdf7: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x14206fe02: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x14206fe11: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x14206fe1c: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x14206fe2a: mov rax, qword ptr [r9 + 0xa8]
    rax = v2315;

    // 0x14206fe35: mov rax, qword ptr [r9 + 0xc0]
    rax = v2390;

    // 0x14206fe40: mov rax, qword ptr [r9 + 0xe8]
    rax = v2051;

    // 0x14206fe4e: mov rax, qword ptr [r9 + 0x100]
    rax = v2055;

    // 0x14206fe5c: mov r10, qword ptr [r9 + 0x150]
    r10 = v2403;

    // 0x14206fe6a: mov r8, qword ptr [r9 + 0x158]
    r8 = v2059;

    // 0x14206fe78: mov r8, qword ptr [r9 + 0x170]
    r8 = v2049;

    // 0x14206fea9: or rdx, rcx
    rdx = v3476;

    // 0x14206feac: mov rcx, r14
    rcx = v2872;

    // 0x14206feb2: imul rcx, r15
    rcx = v3517;

    // 0x14206feb6: mov rsi, rdi
    rsi = v3271;

    // 0x14206fece: mov r9, qword ptr [rbp - 0x40]
    r9 = v2800;

    // 0x14206fee4: or r8, rcx
    r8 = v3561;

    // 0x14206fee7: mov rcx, r14
    rcx = v2872;

    // 0x14206feed: imul rcx, r15
    rcx = v3615;

    // 0x14206fef1: mov rdx, rdi
    rdx = v3271;

    // 0x14206ff25: or rdx, rcx
    rdx = v3659;

    // 0x14206ff28: mov rcx, r14
    rcx = v2872;

    // 0x14206ff2e: imul rcx, r15
    rcx = v3700;

    // 0x14206ff32: mov rsi, rdi
    rsi = v3271;

    // 0x14206ff5c: mov r10, r11
    r10 = v3269;

    // 0x14206ff77: or rdx, rcx
    rdx = v3776;

    // 0x14206ff7a: mov rcx, r14
    rcx = v2872;

    // 0x14206ff80: imul rcx, r15
    rcx = v3817;

    // 0x14206ff84: mov rsi, rdi
    rsi = v3271;

    // 0x14206ffbf: or rdx, rcx
    rdx = v3893;

    // 0x14206ffc2: mov rcx, r14
    rcx = v2872;

    // 0x14206ffc8: imul rcx, r15
    rcx = v3945;

    // 0x14206ffcc: mov rsi, rdi
    rsi = v3271;

    // 0x142070010: or r12, rcx
    r12 = v4019;

    // 0x142070020: mov rcx, r14
    rcx = v2872;

    // 0x142070023: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3383;

    // 0x14207003b: mov rbx, r15
    rbx = v3228;

    // 0x14207003e: imul r8, r15
    r8 = v4089;

    // 0x142070055: mov r11, r10
    r11 = v3761;

    // 0x14207005c: add rax, rsi
    rax = v4140;

    // 0x142070083: imul rcx, r15
    rcx = v4192;

    // 0x14207008d: mov rdi, rdx
    rdi = v4069;

    // 0x142070097: add rax, rsi
    rax = v4230;

    // 0x1420700ab: mov r10, r14
    r10 = v2872;

    // 0x1420700ae: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3370;

    // 0x1420700c5: imul rax, r15
    rax = v4292;

    // 0x1420700f7: add r8, r14
    r8 = v4358;

    // 0x142070140: add rcx, r13
    rcx = v4435;

    // 0x142070151: mov r14, qword ptr [rbp - 0x60]
    r14 = v2822;

    // 0x142070155: mov r13, r14
    r13 = v4479;

    // 0x142070158: xor r13, rax
    r13 = v4477;

    // 0x14207015f: mov rcx, r13
    rcx = v4490;

    // 0x142070166: mov rdx, r13
    rdx = v4490;

    // 0x14207017b: mov rdi, rdx
    rdi = v4530;

    // 0x14207018c: mov r13, r14
    r13 = v4479;

    // 0x14207018f: xor r13, r15
    r13 = v4550;

    // 0x142070196: mov rcx, r13
    rcx = v4561;

    // 0x14207019d: mov rax, r13
    rax = v4561;

    // 0x1420701b4: mov r9, r14
    r9 = v4479;

    // 0x1420701b7: xor r9, rdx
    r9 = v4597;

    // 0x1420701be: mov rcx, r9
    rcx = v4608;

    // 0x1420701c5: mov r13, r9
    r13 = v4608;

    // 0x1420701cc: shr r13, cl
    r13 = v4623;

    // 0x1420701e7: mov r15, r14
    r15 = v4479;

    // 0x1420701ea: xor r15, rdx
    r15 = v4659;

    // 0x1420701f1: mov rcx, r15
    rcx = v4670;

    // 0x1420701f8: mov r9, r15
    r9 = v4670;

    // 0x14207021d: imul r10, rbx
    r10 = v4730;

    // 0x142070221: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3271;

    // 0x14207024e: mov rdx, rcx
    rdx = v4786;

    // 0x14207028b: mov r11, r14
    r11 = v4479;

    // 0x14207028e: xor r11, rdi
    r11 = v4853;

    // 0x142070295: mov rcx, r11
    rcx = v4864;

    // 0x14207029c: mov r9, r11
    r9 = v4864;

    // 0x1420702da: mov r10, rax
    r10 = v4962;

    // 0x1420702eb: mov rdi, r14
    rdi = v4479;

    // 0x1420702ee: xor rdi, rsi
    rdi = v4982;

    // 0x1420702f5: mov rcx, rdi
    rcx = v4993;

    // 0x1420702fc: mov rax, rdi
    rax = v4993;

    // 0x142070310: mov r11, r14
    r11 = v4479;

    // 0x142070313: mov r12, r14
    r12 = v4479;

    // 0x142070316: xor r11, r9
    r11 = v5022;

    // 0x14207031d: mov rcx, r11
    rcx = v5035;

    // 0x142070324: mov rdx, r11
    rdx = v5035;

    // 0x142070356: mov rdi, r14
    rdi = v4479;

    // 0x142070359: xor rdi, rax
    rdi = v5102;

    // 0x142070360: mov rcx, rdi
    rcx = v5113;

    // 0x142070367: mov r9, rdi
    r9 = v5113;

    // 0x142070388: imul r15, r10
    r15 = v4809;

    // 0x14207038c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3250;

    // 0x142070393: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4148;

    // 0x1420703b8: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4154;

    // 0x1420703bc: mov rax, qword ptr [rax + rcx]
    rax = v4794;

    // 0x1420703ce: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4242;

    // 0x1420703d2: mov rax, qword ptr [rax + rcx]
    rax = v4794;

    // 0x1420703e7: mov r10, r14
    r10 = v4479;

    // 0x1420703ea: xor r10, rsi
    r10 = v5243;

    // 0x1420703f1: mov rcx, r10
    rcx = v5254;

    // 0x1420703f8: mov r11, r10
    r11 = v5254;

    // 0x14207040c: mov r14, qword ptr [rbp - 0x68]
    r14 = v4458;

    // 0x142070443: mov r8, r12
    r8 = v5026;

    // 0x142070446: xor r8, rsi
    r8 = v5351;

    // 0x14207044d: mov rcx, r8
    rcx = v5362;

    // 0x142070454: mov r10, r8
    r10 = v5362;

    // 0x14207046b: sub r10, r13
    r10 = v5409;

    // 0x14207047f: add r15, r13
    r15 = v5435;

    // 0x14207049b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5211;

    // 0x14207049f: mov r8, rbx
    r8 = v5482;

    // 0x1420704a5: add rsi, rdx
    rsi = v5453;

    // 0x1420704a8: or rax, r9
    rax = v5179;

    // 0x1420704b5: mov r14, qword ptr [rbp - 0x98]
    r14 = v3316;

    // 0x1420704bc: imul rcx, r14
    rcx = t1;

    // 0x1420704c0: sub rcx, r8
    rcx = t2;

    // 0x1420704c3: mov r9, qword ptr [rbp - 8]
    r9 = v4962;

    // 0x1420704c7: imul rcx, r9
    rcx = v5516;

    // 0x1420704cb: sub r14, r8
    r14 = t3;

    // 0x1420704ce: sub r14, rcx
    r14 = t4;

    // 0x1420704d5: add r14, rcx
    r14 = v5526;

    // 0x1420704d8: add r14, r8
    r14 = t5;

    // 0x1420704e5: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3344;

    // 0x1420704ec: mov rcx, r10
    rcx = v5568;

    // 0x1420704ef: and rcx, rdi
    rcx = t6;

    // 0x1420704f2: add rcx, rcx
    rcx = t7;

    // 0x1420704f5: add rdi, r10
    rdi = t8;

    // 0x1420704f8: mov r8, rdi
    r8 = v5587;

    // 0x1420704fb: sub rdi, rcx
    rdi = t9;

    // 0x1420704fe: mov rcx, r10
    rcx = v5568;

    // 0x14207050b: and rcx, r15
    rcx = t10;

    // 0x14207050e: and r8, r15
    r8 = t11;

    // 0x142070511: mov rdx, r10
    rdx = v5568;

    // 0x142070514: shr rdx, 0x23
    rdx = t12;

    // 0x142070518: shr r10, 0x22
    r10 = t13;

    // 0x14207051c: and r10d, 0x1a9ca5ee
    r10 = t14;

    // 0x142070523: mov r11, r10
    r11 = v5640;

    // 0x142070526: and rdi, r15
    rdi = t15;

    // 0x14207052f: seta r10b
    r10 = t16;

    // 0x142070533: or r10d, r11d
    r10 = t17;

    // 0x142070539: adc edx, 0
    rdx = t18;

    // 0x14207053c: sub edx, r10d
    rdx = t19;

    // 0x14207053f: add edx, 0xd4e52f7
    rdx = t20;

    // 0x14207054f: mov r11, r12
    r11 = v5026;

    // 0x142070552: xor r11, r10
    r11 = v5716;

    // 0x142070559: mov rcx, r11
    rcx = v5727;

    // 0x142070560: mov r8, r11
    r8 = v5727;

    // 0x14207056a: shl rdx, 0x23
    rdx = t21;

    // 0x14207056e: or rdx, rdi
    rdx = t22;

    // 0x142070582: mov r10, r12
    r10 = v5026;

    // 0x142070585: xor r10, rdi
    r10 = v5781;

    // 0x14207058c: mov rcx, r10
    rcx = v5792;

    // 0x142070593: mov r11, r10
    r11 = v5792;

    // 0x1420705c2: sub rdi, r12
    rdi = v5850;

    // 0x1420705d2: mov r15, r9
    r15 = v5524;

    // 0x1420705d9: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3357;

    // 0x1420705e0: sub rdi, r12
    rdi = v5878;

    // 0x1420705e3: sub rdi, rcx
    rdi = v5880;

    // 0x1420705e6: add rcx, r12
    rcx = v5026;

    // 0x1420705ed: add rdi, rcx
    rdi = v5896;

    // 0x1420705f0: mov r10, rdi
    r10 = v5908;

    // 0x1420705f3: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3329;

    // 0x1420705fa: sub rdi, rdx
    rdi = t23;

    // 0x1420705fd: mov rcx, rax
    rcx = v5501;

    // 0x142070600: or rcx, r9
    rcx = v5524;

    // 0x142070603: imul rdi, rcx
    rdi = v5920;

    // 0x142070607: add rdi, rdx
    rdi = t24;

    // 0x14207060a: mov r8, rdi
    r8 = v5941;

    // 0x14207060f: mov r9, qword ptr [rbp - 0x78]
    r9 = v4926;

    // 0x142070617: mov r13, qword ptr [rbp - 0xc0]
    r13 = v2792;

    // 0x142070635: mov r8, qword ptr [rbp - 0x88]
    r8 = v4840;

    // 0x14207063f: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3009;

    // 0x142070646: or rdi, qword ptr [rbp - 0xe8]
    rdi = v3107;

    // 0x14207064d: or rdi, qword ptr [rbp - 0xd0]
    rdi = v3211;

    // 0x142070654: or rdi, r8
    rdi = v6017;

    // 0x142070657: or rdi, rax
    rdi = v5501;

    // 0x14207065a: mov r8, rdi
    r8 = v6047;

    // 0x142070675: add r8, rdi
    r8 = v6062;

    // 0x142070684: mov r8, rbx
    r8 = v5482;

    // 0x14207069b: mov r9, rbx
    r9 = v5482;

    // 0x1420706b7: mov r8, r9
    r8 = v6109;

    // 0x1420706d7: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3396;

    // 0x1420706de: imul r8, r9
    r8 = t25;

    // 0x1420706e2: sub r8, rdi
    r8 = t26;

    // 0x1420706e5: imul r8, r15
    r8 = v6200;

    // 0x1420706e9: sub r9, rdi
    r9 = t27;

    // 0x1420706ec: add rdi, r8
    rdi = t28;

    // 0x1420706ef: sub r9, r8
    r9 = t29;

    // 0x1420706f6: add r9, rdi
    r9 = v6220;

    // 0x142070700: mov rdi, r12
    rdi = v5026;

    // 0x142070714: imul r8, rcx
    r8 = v6271;

    // 0x142070726: mov rdi, r12
    rdi = v5026;

    // 0x142070734: mov r8, rdi
    r8 = v6312;

    // 0x142070737: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2848;

    // 0x142070745: or rdi, r8
    rdi = v6327;

    // 0x142070748: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3409;

    // 0x14207074f: sub r8, rdi
    r8 = t30;

    // 0x142070752: imul r8, rcx
    r8 = v6355;

    // 0x142070756: add r8, rdi
    r8 = t31;

    // 0x142070760: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3422;

    // 0x142070767: sub rdi, rdx
    rdi = t32;

    // 0x14207076a: imul rdi, rcx
    rdi = v6388;

    // 0x14207076e: add rdi, rdx
    rdi = t33;

    // 0x142070786: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3435;

    // 0x14207078d: sub r8, rdx
    r8 = t34;

    // 0x14207079a: add rdi, r8
    rdi = t35;

    // 0x1420707aa: imul rdi, rcx
    rdi = v6440;

    // 0x1420707ae: add r8, rdi
    r8 = t36;

    // 0x1420707b8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3448;

    // 0x1420707bf: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5228;

    // 0x1420707c3: sub rdx, rdi
    rdx = t37;

    // 0x1420707c6: imul rdx, rcx
    rdx = v6485;

    // 0x1420707ca: add rdx, rdi
    rdx = t38;

    // 0x1420707f7: imul rcx, r15
    rcx = v6545;

    // 0x142070805: imul rdx, r15
    rdx = v6551;

    // 0x14207081e: add rcx, rdi
    rcx = v6571;

    // 0x142070831: mov r12, r13
    r12 = v5967;

    // 0x14207083b: pop rbp
    rbp = v2057;

    // 0x140f42be1: mov rbp, rsp
    rbp = v6620;

    // 0x140f42beb: mov r9, qword ptr [r12 + 0xa8]
    r9 = v6072;

    // 0x140f42bf3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140f42bfb: mov r11, qword ptr [r12 + 0x198]
    r11 = v6526;

    // 0x140f42c61: mov rdx, rcx
    rdx = v6753;

    // 0x140f42c64: mov rdi, rsi
    rdi = v6644;

    // 0x140f42c7a: imul rsi, r8
    rsi = v6777;

    // 0x140f42c7e: mov rbx, r8
    rbx = v6751;

    // 0x140f42c88: mov r10, rdi
    r10 = v6757;

    // 0x140f42c9f: mov rdx, rcx
    rdx = v6753;

    // 0x140f42ca9: mov rdi, rdx
    rdi = v6853;

    // 0x140f42cbc: imul r8, rbx
    r8 = v6873;

    // 0x140f42cc6: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6283;

    // 0x140f42cd5: mov rdi, rcx
    rdi = v6901;

    // 0x140f42d05: add rdi, r8
    rdi = v6925;

    // 0x140f42d08: mov rcx, r10
    rcx = v6810;

    // 0x140f42d42: mov r14, rdi
    r14 = v6944;

    // 0x140f42d49: mov r10, rdi
    r10 = v6944;

    // 0x140f42d72: mov rcx, r12
    rcx = v6605;

    // 0x140f42d8f: mov r12, rdi
    r12 = v6944;

    // 0x140f42dfb: mov rdi, qword ptr [rcx]
    rdi = v5493;

    // 0x140f42e05: mov rdi, qword ptr [rcx + 8]
    rdi = v5558;

    // 0x140f42e10: mov rdi, qword ptr [rcx + 0x30]
    rdi = v5949;

    // 0x140f42e26: mov rdi, qword ptr [rcx + 0x50]
    rdi = v2054;

    // 0x140f42e2e: mov rdi, qword ptr [rcx + 0x88]
    rdi = v5916;

    // 0x140f42e3c: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v6240;

    // 0x140f42e4a: mov rdi, qword ptr [rcx + 0xf8]
    rdi = v2053;

    // 0x140f42e58: mov rdi, qword ptr [rcx + 0x120]
    rdi = v2057;

    // 0x140f42e66: mov rdi, qword ptr [rcx + 0x150]
    rdi = v6400;

    // 0x140f42e74: mov rdi, qword ptr [rcx + 0x158]
    rdi = v6462;

    // 0x140f42e82: mov rdi, qword ptr [rcx + 0x170]
    rdi = v6497;

    // 0x140f42ec8: mov r13, qword ptr [rbp - 0x30]
    r13 = v6646;

    // 0x140f42ed6: mov rax, qword ptr [rbp - 0x68]
    rax = v6954;

    // 0x140f42eea: mov rdi, rsi
    rdi = v7557;

    // 0x140f42f0e: imul rsi, qword ptr [rbp - 0x70]
    rsi = v7597;

    // 0x140f42f13: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6642;

    // 0x140f42f1d: add rcx, rdi
    rcx = v7565;

    // 0x140f42f38: mov rsi, rdx
    rsi = v7609;

    // 0x140f42f45: mov rdx, rcx
    rdx = v7655;

    // 0x140f42f4b: mov r12, rdx
    r12 = v7665;

    // 0x140f42f4e: mov rdi, rcx
    rdi = v7655;

    // 0x140f42f59: mov rbx, rcx
    rbx = v7655;

    // 0x140f42f65: mov r14, rdi
    r14 = v7676;

    // 0x140f42f9d: mov r8, r10
    r8 = v7772;

    // 0x140f42fa3: mov rdx, r11
    rdx = v7745;

    // 0x140f42faa: sub rsi, rdx
    rsi = v7764;

    // 0x140f42fba: add rcx, rdx
    rcx = v7721;

    // 0x140f42fbd: sub r8, rdx
    r8 = v7776;

    // 0x140f42fc0: mov r9, qword ptr [rbp - 0x18]
    r9 = v6704;

    // 0x140f42fc8: add rcx, rdi
    rcx = v7808;

    // 0x140f42fd2: sub r8, rdi
    r8 = v7816;

    // 0x140f43014: add r13, rsi
    r13 = v7911;

    // 0x140f4302b: mov rsi, r14
    rsi = v7704;

    // 0x140f43040: mov r9, r10
    r9 = v7772;

    // 0x140f43043: mov rcx, r10
    rcx = v7772;

    // 0x140f43066: mov rdi, rsi
    rdi = v7946;

    // 0x140f4308c: mov rsi, r12
    rsi = v7672;

    // 0x140f430a7: mov r10, qword ptr [rbp - 0x88]
    r10 = v7391;

    // 0x140f430bd: mov rax, rcx
    rax = v8145;

    // 0x140f430c3: mov r10, r11
    r10 = v7745;

    // 0x140f430de: mov rsi, rdi
    rsi = v8029;

    // 0x140f430ef: mov rax, rcx
    rax = v8145;

    // 0x140f43109: mov rdx, rbx
    rdx = v7685;

    // 0x140f43147: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7830;

    // 0x140f43174: mov rax, qword ptr [rbp - 0x60]
    rax = v6642;

    // 0x140f43189: sub r13, r11
    r13 = v8431;

    // 0x140f43197: mov rax, qword ptr [rbp - 0x88]
    rax = v7391;

    // 0x140f431aa: mov r10, rax
    r10 = v8453;

    // 0x140f431c8: or r8, rax
    r8 = v8466;

    // 0x140f431d4: mov rdx, qword ptr [rbp - 0x118]
    rdx = v7993;

    // 0x140f431db: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7963;

    // 0x140f431ed: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8061;

    // 0x140f431ff: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v8159;

    // 0x140f43211: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v8227;

    // 0x140f4322e: lea rcx, [r11 + rcx]
    rcx = v8381;

    // 0x140f43257: add r8, rax
    r8 = v8654;

    // 0x140f4325f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6642;

    // 0x140f4327e: sub rax, r8
    rax = v8704;

    // 0x140f43293: add rcx, r8
    rcx = v8670;

    // 0x140f43296: lea rax, [rcx + rbp]
    rax = v6632;

    // 0x140f432c5: mov r8, rdx
    r8 = v8794;

    // 0x140f432f5: mov r9, rsi
    r9 = v8624;

    // 0x140f432f8: mov rbx, rsi
    rbx = v8624;

    // 0x140f4338f: mov rbx, r9
    rbx = v9086;

    // 0x140f433f2: or rdi, rax
    rdi = v9231;

    // 0x140f433ff: mov r11, qword ptr [rbp - 0x30]
    r11 = v6646;

    // 0x140f4341d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6704;

    // 0x140f43425: add rcx, rdi
    rcx = v9238;

    // 0x140f4342f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7685;

    // 0x140f4344b: mov r13, qword ptr [rbp - 0x28]
    r13 = v8029;

    // 0x140f43476: mov rdx, qword ptr [rbp - 0x78]
    rdx = v6757;

    // 0x140f4347a: mov rax, rdx
    rax = v9376;

    // 0x140f43480: mov r9, rcx
    r9 = v9350;

    // 0x140f43499: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7745;

    // 0x140f434ac: mov r10, rbx
    r10 = v9437;

    // 0x140f434b2: sub r10, r8
    r10 = v9441;

    // 0x140f434e8: mov rax, rdx
    rax = v9376;

    // 0x140f43502: mov r8, qword ptr [rbp - 0xd0]
    r8 = v8676;

    // 0x140f4351d: mov r10, rdi
    r10 = v9420;

    // 0x140f43520: mov rax, rbx
    rax = v9437;

    // 0x140f43527: add rax, rcx
    rax = v9585;

    // 0x140f4352a: mov rdi, rax
    rdi = v9598;

    // 0x140f4352d: sub r8, rcx
    r8 = v9559;

    // 0x140f4355a: mov r15, r11
    r15 = v9247;

    // 0x140f43560: mov r9, rsi
    r9 = v9285;

    // 0x140f43567: add rdi, rcx
    rdi = v9606;

    // 0x140f43571: sub rax, rcx
    rax = v9654;

    // 0x140f43581: mov r14, rcx
    r14 = v9697;

    // 0x140f43584: mov r11, qword ptr [rbp - 0x40]
    r11 = v7557;

    // 0x140f4358c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7497;

    // 0x140f435b1: mov rdx, rbx
    rdx = v9756;

    // 0x140f435bb: mov rcx, rdx
    rcx = v9769;

    // 0x140f435c2: mov rax, rdx
    rax = v9769;

    // 0x140f435d9: mov r8, rbx
    r8 = v9756;

    // 0x140f435e3: mov rcx, r8
    rcx = v9816;

    // 0x140f435ea: mov rdx, r8
    rdx = v9816;

    // 0x140f4360c: mov rdi, rbx
    rdi = v9756;

    // 0x140f43616: mov rcx, rdi
    rcx = v9878;

    // 0x140f4361d: mov r8, rdi
    r8 = v9878;

    // 0x140f43653: mov rax, qword ptr [rbp - 0x10]
    rax = v9437;

    // 0x140f4365a: sub rax, r12
    rax = v9960;

    // 0x140f43665: mov r13, r9
    r13 = v9662;

    // 0x140f43697: mov rcx, rbx
    rcx = v10042;

    // 0x140f4369e: mov rdi, rbx
    rdi = v10042;

    // 0x140f436d4: mov rax, qword ptr [rbp - 0x128]
    rax = v7527;

    // 0x140f436db: add rax, rcx
    rax = v10125;

    // 0x140f436fa: mov r14, qword ptr [rbp - 0x138]
    r14 = v6901;

    // 0x140f43701: mov rdx, r14
    rdx = v10166;

    // 0x140f43707: mov rax, r14
    rax = v10166;

    // 0x140f43718: mov rdi, rsi
    rdi = v10193;

    // 0x140f4372a: add rdi, rcx
    rdi = v10206;

    // 0x140f43734: mov rbx, rcx
    rbx = v10229;

    // 0x140f4373b: add rbx, rdi
    rbx = v10221;

    // 0x140f43758: mov r9, rbx
    r9 = v10242;

    // 0x140f4375e: mov r12, rbx
    r12 = v10242;

    // 0x140f43761: add rbx, r8
    rbx = v10266;

    // 0x140f43764: add r9, r9
    r9 = v10270;

    // 0x140f43767: mov r8, rbx
    r8 = v10279;

    // 0x140f4376a: sub rbx, r9
    rbx = v10279;

    // 0x140f437b8: mov rdx, r15
    rdx = v10259;

    // 0x140f437eb: mov rax, qword ptr [rbp - 0xc8]
    rax = v8744;

    // 0x140f437f2: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8771;

    // 0x140f437f9: mov rsi, qword ptr [rbp - 0x98]
    rsi = v9291;

    // 0x140f4381b: mov rax, qword ptr [rbp - 0x68]
    rax = v6954;

    // 0x140f43822: sub rax, r11
    rax = v10576;

    // 0x140f43825: mov rcx, rax
    rcx = v10584;

    // 0x140f4383c: add r10, r11
    r10 = v10612;

    // 0x140f43851: add rbx, rax
    rbx = v10630;

    // 0x140f4385e: mov r8, qword ptr [rbp - 0x70]
    r8 = v7685;

    // 0x140f43862: mov rdx, r8
    rdx = v10652;

    // 0x140f4386c: mov rcx, rdx
    rcx = v10663;

    // 0x140f43873: mov r9, rdx
    r9 = v10663;

    // 0x140f43887: mov rdi, r8
    rdi = v10652;

    // 0x140f4388a: mov r10, r8
    r10 = v10652;

    // 0x140f43894: mov rcx, rdi
    rcx = v10705;

    // 0x140f4389b: mov r8, rdi
    r8 = v10705;

    // 0x140f438cd: mov rsi, r10
    rsi = v10696;

    // 0x140f438d7: mov rcx, rsi
    rcx = v10784;

    // 0x140f438de: mov rdi, rsi
    rdi = v10784;

    // 0x140f43909: mov rdi, r10
    rdi = v10696;

    // 0x140f43913: mov rcx, rdi
    rcx = v10851;

    // 0x140f4391a: mov r8, rdi
    r8 = v10851;

    // 0x140f43941: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v9350;

    // 0x140f43948: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9422;

    // 0x140f4394f: lea rcx, [rdx + rcx]
    rcx = v10921;

    // 0x140f43953: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9457;

    // 0x140f43962: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9495;

    // 0x140f43966: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9943;

    // 0x140f4396a: lea rcx, [rdx + rcx]
    rcx = v10942;

    // 0x140f4396e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9976;

    // 0x140f4398b: mov rsi, r10
    rsi = v10696;

    // 0x140f43995: mov rcx, rsi
    rcx = v10976;

    // 0x140f4399c: mov rdi, rsi
    rdi = v10976;

    // 0x140f439a6: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9668;

    // 0x140f439ad: mov r8, qword ptr [rbp - 0x48]
    r8 = v9993;

    // 0x140f439dd: mov r13, qword ptr [rbp - 0x80]
    r13 = v7378;

    // 0x140f439e1: mov rdi, r13
    rdi = v11059;

    // 0x140f439e4: xor rdi, rsi
    rdi = t39;

    // 0x140f439e7: imul rdi, rsi
    rdi = t40;

    // 0x140f439eb: mov rcx, rdi
    rcx = v11070;

    // 0x140f439ee: shr rcx, 0x3c
    rcx = t41;

    // 0x140f439f2: mov rdx, rdi
    rdx = v11070;

    // 0x140f439f5: shr rdx, 0x20
    rdx = t42;

    // 0x140f439f9: shr rdx, cl
    rdx = t43;

    // 0x140f43a03: xor rdx, rdi
    rdx = t44;

    // 0x140f43a06: imul rdx, rsi
    rdx = t45;

    // 0x140f43a14: mov rdi, r13
    rdi = v11059;

    // 0x140f43a17: xor rdi, rsi
    rdi = t46;

    // 0x140f43a1a: imul rdi, rsi
    rdi = t47;

    // 0x140f43a1e: mov rcx, rdi
    rcx = v11132;

    // 0x140f43a21: shr rcx, 0x3c
    rcx = t48;

    // 0x140f43a25: mov rax, rdi
    rax = v11132;

    // 0x140f43a28: shr rax, 0x20
    rax = t49;

    // 0x140f43a2c: shr rax, cl
    rax = t50;

    // 0x140f43a2f: xor rax, rdi
    rax = t51;

    // 0x140f43a32: imul rax, rsi
    rax = t52;

    // 0x140f43a36: xor rax, rdx
    rax = t53;

    // 0x140f43a43: mov rdi, r13
    rdi = v11059;

    // 0x140f43a46: mov r15, r13
    r15 = v11059;

    // 0x140f43a49: xor rdi, rsi
    rdi = t54;

    // 0x140f43a4c: imul rdi, rsi
    rdi = t55;

    // 0x140f43a50: mov rcx, rdi
    rcx = v11192;

    // 0x140f43a53: shr rcx, 0x3c
    rcx = t56;

    // 0x140f43a57: mov r8, rdi
    r8 = v11192;

    // 0x140f43a5a: shr r8, 0x20
    r8 = t57;

    // 0x140f43a5e: shr r8, cl
    r8 = t58;

    // 0x140f43a6b: xor rcx, rax
    rcx = t59;

    // 0x140f43a6e: xor r8, rdi
    r8 = t60;

    // 0x140f43a71: imul r8, rsi
    r8 = t61;

    // 0x140f43a75: xor r8, rdx
    r8 = t62;

    // 0x140f43a82: xor rax, r8
    rax = t63;

    // 0x140f43a85: or rax, rcx
    rax = t64;

    // 0x140f43a92: mov rdi, r13
    rdi = v11059;

    // 0x140f43a95: xor rdi, rsi
    rdi = t65;

    // 0x140f43a98: imul rdi, rsi
    rdi = t66;

    // 0x140f43a9c: mov rcx, rdi
    rcx = v11275;

    // 0x140f43a9f: shr rcx, 0x3c
    rcx = t67;

    // 0x140f43aa3: mov r8, rdi
    r8 = v11275;

    // 0x140f43aa6: shr r8, 0x20
    r8 = t68;

    // 0x140f43aaa: shr r8, cl
    r8 = t69;

    // 0x140f43aad: xor r8, rdi
    r8 = t70;

    // 0x140f43ab0: imul r8, rsi
    r8 = t71;

    // 0x140f43ab4: xor r8, rdx
    r8 = t72;

    // 0x140f43ac1: xor rcx, r8
    rcx = t73;

    // 0x140f43ac4: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6646;

    // 0x140f43aca: mov r8, qword ptr [rbp - 0x58]
    r8 = v7745;

    // 0x140f43adf: sub r13, r14
    r13 = v11355;

    // 0x140f43af1: or rcx, rax
    rcx = t74;

    // 0x140f43af9: sete al
    rax = t75;

    // 0x140f43aff: mov r11, rax
    r11 = v11399;

    // 0x140f43b10: mov rsi, r15
    rsi = v11183;

    // 0x140f43b13: xor rsi, rax
    rsi = t76;

    // 0x140f43b16: imul rsi, rax
    rsi = t77;

    // 0x140f43b1a: mov rcx, rsi
    rcx = v11430;

    // 0x140f43b1d: shr rcx, 0x3c
    rcx = t78;

    // 0x140f43b21: mov rdi, rsi
    rdi = v11430;

    // 0x140f43b24: shr rdi, 0x20
    rdi = t79;

    // 0x140f43b28: shr rdi, cl
    rdi = t80;

    // 0x140f43b2b: xor rdi, rsi
    rdi = t81;

    // 0x140f43b2e: imul rdi, rax
    rdi = t82;

    // 0x140f43b32: xor rdi, rdx
    rdi = t83;

    // 0x140f43b35: mov rax, qword ptr [rbp - 0x150]
    rax = v7326;

    // 0x140f43b3c: add rax, r14
    rax = v11477;

    // 0x140f43b43: add r14, r13
    r14 = v11373;

    // 0x140f43b46: sub rdi, r14
    rdi = v11470;

    // 0x140f43b53: add r12, rdi
    r12 = t84;

    // 0x140f43b60: mov r10, qword ptr [rbp - 0x120]
    r10 = v7456;

    // 0x140f43b67: mov rdi, r10
    rdi = v11526;

    // 0x140f43b6a: xor rdi, rdx
    rdi = t85;

    // 0x140f43b6d: imul rdi, rdx
    rdi = t86;

    // 0x140f43b71: mov rcx, rdi
    rcx = v11537;

    // 0x140f43b74: shr rcx, 0x3c
    rcx = t87;

    // 0x140f43b78: mov rsi, rdi
    rsi = v11537;

    // 0x140f43b7b: shr rsi, 0x20
    rsi = t88;

    // 0x140f43b7f: shr rsi, cl
    rsi = t89;

    // 0x140f43b82: xor rsi, rdi
    rsi = t90;

    // 0x140f43b8f: mov r9, r10
    r9 = v11526;

    // 0x140f43b92: mov rax, r10
    rax = v11526;

    // 0x140f43b95: xor r9, r8
    r9 = t91;

    // 0x140f43b98: imul r9, r8
    r9 = t92;

    // 0x140f43b9c: mov rcx, r9
    rcx = v11586;

    // 0x140f43b9f: shr rcx, 0x3c
    rcx = t93;

    // 0x140f43ba3: mov rdi, r9
    rdi = v11586;

    // 0x140f43ba6: shr rdi, 0x20
    rdi = t94;

    // 0x140f43baa: shr rdi, cl
    rdi = t95;

    // 0x140f43bad: imul rsi, rdx
    rsi = t96;

    // 0x140f43bb1: xor rdi, r9
    rdi = t97;

    // 0x140f43bb4: imul rdi, r8
    rdi = t98;

    // 0x140f43bb8: xor rdi, rsi
    rdi = t99;

    // 0x140f43bc5: mov r8, r10
    r8 = v11526;

    // 0x140f43bc8: xor r8, rdx
    r8 = t100;

    // 0x140f43bcb: imul r8, rdx
    r8 = t101;

    // 0x140f43bcf: mov rcx, r8
    rcx = v11648;

    // 0x140f43bd2: shr rcx, 0x3c
    rcx = t102;

    // 0x140f43bd6: mov r9, r8
    r9 = v11648;

    // 0x140f43bd9: shr r9, 0x20
    r9 = t103;

    // 0x140f43bdd: shr r9, cl
    r9 = t104;

    // 0x140f43bea: xor rcx, rdi
    rcx = t105;

    // 0x140f43bed: mov r10, rcx
    r10 = v11679;

    // 0x140f43bf7: xor r9, r8
    r9 = t106;

    // 0x140f43bfa: imul r9, rdx
    r9 = t107;

    // 0x140f43bfe: xor r9, rsi
    r9 = t108;

    // 0x140f43c0b: xor r8, r9
    r8 = t109;

    // 0x140f43c20: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6704;

    // 0x140f43c28: add r14, r12
    r14 = v11737;

    // 0x140f43c35: sub r13, r14
    r13 = v11771;

    // 0x140f43c43: mov rcx, r10
    rcx = v11686;

    // 0x140f43c46: or rcx, r8
    rcx = t110;

    // 0x140f43c49: sete bl
    rbx = t111;

    // 0x140f43c59: mov r8, rax
    r8 = v11577;

    // 0x140f43c5c: xor r8, rdi
    r8 = t112;

    // 0x140f43c5f: imul r8, rdi
    r8 = t113;

    // 0x140f43c63: mov rcx, r8
    rcx = v11827;

    // 0x140f43c66: shr rcx, 0x3c
    rcx = t114;

    // 0x140f43c6a: mov r9, r8
    r9 = v11827;

    // 0x140f43c6d: shr r9, 0x20
    r9 = t115;

    // 0x140f43c71: shr r9, cl
    r9 = t116;

    // 0x140f43c74: xor r9, r8
    r9 = t117;

    // 0x140f43c77: imul r9, rdi
    r9 = t118;

    // 0x140f43c7b: xor r9, rsi
    r9 = t119;

    // 0x140f43c88: xor rcx, r9
    rcx = t120;

    // 0x140f43c97: sete dil
    rdi = t121;

    // 0x140f43ca0: mov rdx, rdi
    rdx = v11900;

    // 0x140f43cb1: mov r8, rax
    r8 = v11577;

    // 0x140f43cb4: xor r8, rdi
    r8 = t122;

    // 0x140f43cb7: imul r8, rdi
    r8 = t123;

    // 0x140f43cbb: mov rcx, r8
    rcx = v11931;

    // 0x140f43cbe: shr rcx, 0x3c
    rcx = t124;

    // 0x140f43cc2: mov r9, r8
    r9 = v11931;

    // 0x140f43cc5: shr r9, 0x20
    r9 = t125;

    // 0x140f43cc9: shr r9, cl
    r9 = t126;

    // 0x140f43ccc: xor r9, r8
    r9 = t127;

    // 0x140f43ccf: imul r9, rdi
    r9 = t128;

    // 0x140f43cd3: xor r9, rsi
    r9 = t129;

    // 0x140f43cdd: mov rcx, r9
    rcx = v11971;

    // 0x140f43ce0: sub rcx, r14
    rcx = v11989;

    // 0x140f43ce3: sub rcx, r13
    rcx = v11991;

    // 0x140f43cf0: add rsi, rcx
    rsi = t130;

    // 0x140f43cfd: mov rax, r15
    rax = v11183;

    // 0x140f43d00: mov r10, r15
    r10 = v11183;

    // 0x140f43d03: xor r10, r9
    r10 = t131;

    // 0x140f43d06: imul r10, r9
    r10 = t132;

    // 0x140f43d0a: mov rcx, r10
    rcx = v12030;

    // 0x140f43d0d: shr rcx, 0x3c
    rcx = t133;

    // 0x140f43d11: mov r11, r10
    r11 = v12030;

    // 0x140f43d14: shr r11, 0x20
    r11 = t134;

    // 0x140f43d18: shr r11, cl
    r11 = t135;

    // 0x140f43d2d: sub r8, r14
    r8 = v12065;

    // 0x140f43d30: sub r8, rdi
    r8 = v12067;

    // 0x140f43d33: xor r11, r10
    r11 = t136;

    // 0x140f43d36: imul r11, r9
    r11 = t137;

    // 0x140f43d44: mov rbx, r15
    rbx = v11183;

    // 0x140f43d47: xor rbx, r10
    rbx = t138;

    // 0x140f43d4a: imul rbx, r10
    rbx = t139;

    // 0x140f43d4e: mov rcx, rbx
    rcx = v12105;

    // 0x140f43d51: shr rcx, 0x3c
    rcx = t140;

    // 0x140f43d55: mov r9, rbx
    r9 = v12105;

    // 0x140f43d58: shr r9, 0x20
    r9 = t141;

    // 0x140f43d5c: shr r9, cl
    r9 = t142;

    // 0x140f43d5f: xor r9, rbx
    r9 = t143;

    // 0x140f43d62: imul r9, r10
    r9 = t144;

    // 0x140f43d66: xor r11, r9
    r11 = t145;

    // 0x140f43d73: xor r10, r11
    r10 = t146;

    // 0x140f43d80: xor r15, rbx
    r15 = t147;

    // 0x140f43d83: imul r15, rbx
    r15 = t148;

    // 0x140f43d87: mov rcx, r15
    rcx = v12170;

    // 0x140f43d8a: shr rcx, 0x3c
    rcx = t149;

    // 0x140f43d8e: mov r11, r15
    r11 = v12170;

    // 0x140f43d91: shr r11, 0x20
    r11 = t150;

    // 0x140f43d95: shr r11, cl
    r11 = t151;

    // 0x140f43d98: xor r11, r15
    r11 = t152;

    // 0x140f43d9b: imul r11, rbx
    r11 = t153;

    // 0x140f43d9f: xor r11, r9
    r11 = t154;

    // 0x140f43dac: mov r15, rax
    r15 = v12019;

    // 0x140f43daf: xor r15, rbx
    r15 = t155;

    // 0x140f43db2: imul r15, rbx
    r15 = t156;

    // 0x140f43db6: mov rcx, r15
    rcx = v12228;

    // 0x140f43db9: shr rcx, 0x3c
    rcx = t157;

    // 0x140f43dbd: mov r12, r15
    r12 = v12228;

    // 0x140f43dc0: shr r12, 0x20
    r12 = t158;

    // 0x140f43dc4: shr r12, cl
    r12 = t159;

    // 0x140f43dd1: xor rcx, r11
    rcx = t160;

    // 0x140f43dd4: or rcx, r10
    rcx = t161;

    // 0x140f43dd7: xor r12, r15
    r12 = t162;

    // 0x140f43dda: imul r12, rbx
    r12 = t163;

    // 0x140f43dde: xor r12, r9
    r12 = t164;

    // 0x140f43deb: xor r10, r12
    r10 = t165;

    // 0x140f43dee: mov r15, qword ptr [rbp - 0x30]
    r15 = v6646;

    // 0x140f43df5: mov r11, qword ptr [rbp - 0x20]
    r11 = v6674;

    // 0x140f43e03: or r10, rcx
    r10 = t166;

    // 0x140f43e0b: sete cl
    rcx = t167;

    // 0x140f43e11: mov r12, rcx
    r12 = v12330;

    // 0x140f43e1e: xor rax, r10
    rax = t168;

    // 0x140f43e21: imul rax, r10
    rax = t169;

    // 0x140f43e25: mov rcx, rax
    rcx = v12348;

    // 0x140f43e28: shr rcx, 0x3c
    rcx = t170;

    // 0x140f43e2c: mov r11, rax
    r11 = v12348;

    // 0x140f43e2f: shr r11, 0x20
    r11 = t171;

    // 0x140f43e33: shr r11, cl
    r11 = t172;

    // 0x140f43e36: xor r11, rax
    r11 = t173;

    // 0x140f43e39: imul r11, r10
    r11 = t174;

    // 0x140f43e3d: xor r11, r9
    r11 = t175;

    // 0x140f43e47: sub r11, r14
    r11 = v12388;

    // 0x140f43e4a: sub r11, r13
    r11 = v12406;

    // 0x140f43e4d: sub r11, rsi
    r11 = v12414;

    // 0x140f43e50: sub r11, r8
    r11 = v12422;

    // 0x140f43e5d: add rdx, r11
    rdx = t176;

    // 0x140f43e60: mov r13, qword ptr [rbp - 0x28]
    r13 = v11373;

    // 0x140f43e64: add r13, qword ptr [rbp - 0x58]
    r13 = v11479;

    // 0x140f43e68: add r13, qword ptr [rbp - 0x90]
    r13 = v12450;

    // 0x140f43e6f: add r13, rdi
    r13 = v12458;

    // 0x140f43e72: add r13, r8
    r13 = v12466;

    // 0x140f43e86: mov rax, r15
    rax = v12300;

    // 0x140f43e91: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10929;

    // 0x140f43e98: add r13, rdx
    r13 = v12488;

    // 0x140f43eac: mov rdi, r15
    rdi = v12300;

    // 0x140f43eaf: mov r11, qword ptr [rbp - 0x60]
    r11 = v6642;

    // 0x140f43ecd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v7339;

    // 0x140f43ed4: mov rdx, r8
    rdx = v12576;

    // 0x140f43ed7: imul rdx, rcx
    rdx = t177;

    // 0x140f43edb: mov r9, rsi
    r9 = v12517;

    // 0x140f43ede: add r9, rdx
    r9 = v12580;

    // 0x140f43ee1: mov rsi, qword ptr [rbp - 0x68]
    rsi = v11399;

    // 0x140f43ee5: or rsi, qword ptr [rbp - 0x10]
    rsi = v11337;

    // 0x140f43eed: mov r14, rsi
    r14 = v12596;

    // 0x140f43ef0: mov rsi, rdx
    rsi = v12580;

    // 0x140f43ef3: sub rsi, r9
    rsi = v12609;

    // 0x140f43ef6: mov r15, r9
    r15 = v12603;

    // 0x140f43ef9: add rax, rsi
    rax = t178;

    // 0x140f43efc: mov r13, qword ptr [rbp - 0x48]
    r13 = v11781;

    // 0x140f43f15: sub rdx, rdi
    rdx = v12580;

    // 0x140f43f1c: add rsi, rdx
    rsi = t179;

    // 0x140f43f22: imul rcx, r8
    rcx = t180;

    // 0x140f43f26: sub rcx, rdi
    rcx = v12677;

    // 0x140f43f29: mov r10, qword ptr [rbp - 0x18]
    r10 = v11900;

    // 0x140f43f31: sub rsi, rcx
    rsi = v12662;

    // 0x140f43f3e: add rdx, rsi
    rdx = t181;

    // 0x140f43f4b: imul rsi, r8
    rsi = t182;

    // 0x140f43f4f: mov r9, r8
    r9 = v12576;

    // 0x140f43f5c: imul r8, r9
    r8 = t183;

    // 0x140f43f60: sub r8, rdi
    r8 = v12723;

    // 0x140f43f63: add r15, rsi
    r15 = v12715;

    // 0x140f43f66: add r15, rax
    r15 = v12735;

    // 0x140f43f69: sub r8, rcx
    r8 = v12727;

    // 0x140f43f6c: add r15, rcx
    r15 = v12743;

    // 0x140f43f73: sub r8, rdx
    r8 = v12751;

    // 0x140f43f76: add r15, rdx
    r15 = v12759;

    // 0x140f43f7d: add r15, r8
    r15 = v12779;

    // 0x140f43f87: mov rax, qword ptr [rbp - 0x148]
    rax = v7443;

    // 0x140f43f8e: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7352;

    // 0x140f43f95: sub rax, rdx
    rax = t184;

    // 0x140f43fa0: mov rsi, r10
    rsi = v12689;

    // 0x140f43fa3: mov r15, r13
    r15 = v12629;

    // 0x140f43fa6: or rsi, r13
    rsi = v12629;

    // 0x140f43fb0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v7365;

    // 0x140f43fb7: mov r8, rcx
    r8 = v12859;

    // 0x140f43fba: sub r8, rdx
    r8 = t185;

    // 0x140f43fbd: sub r8, rax
    r8 = v12863;

    // 0x140f43fc4: add r8, rax
    r8 = v12833;

    // 0x140f43fc7: add rdx, r8
    rdx = v12812;

    // 0x140f43fca: mov rax, r12
    rax = v12337;

    // 0x140f43fd1: or rax, rbx
    rax = v12313;

    // 0x140f43fe2: add r8, rdx
    r8 = v12891;

    // 0x140f43fec: mov rax, rcx
    rax = v12859;

    // 0x140f43fef: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8609;

    // 0x140f43ff6: sub rax, rcx
    rax = v12961;

    // 0x140f43ff9: or r15, rbx
    r15 = v12313;

    // 0x140f43ffc: or r15, r10
    r15 = v12689;

    // 0x140f43fff: or r15, r14
    r15 = v12607;

    // 0x140f44002: mov rdx, r15
    rdx = v12987;

    // 0x140f44005: or rdx, r12
    rdx = v12337;

    // 0x140f4400c: mov rdi, rdx
    rdi = v12996;

    // 0x140f44016: add rax, rcx
    rax = v12963;

    // 0x140f44020: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7391;

    // 0x140f44027: mov rax, rcx
    rax = v13039;

    // 0x140f4402a: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8596;

    // 0x140f44031: sub rax, rdx
    rax = v13041;

    // 0x140f44046: sub rsi, rdx
    rsi = v13059;

    // 0x140f44049: sub rsi, rax
    rsi = v13063;

    // 0x140f44057: add rsi, rax
    rsi = v13053;

    // 0x140f4405a: add rsi, rdx
    rsi = v13043;

    // 0x140f44076: add rax, qword ptr [rbp - 0x70]
    rax = v7685;

    // 0x140f44096: add r15, rcx
    r15 = v13141;

    // 0x140f4409d: add r15, rax
    r15 = v13131;

    // 0x140f440a0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v10929;

    // 0x140f440a6: mov rdx, qword ptr [rbp - 0x120]
    rdx = v7456;

    // 0x140f440ad: or eax, edx
    rax = t186;

    // 0x140f440af: lea ecx, [rsi + rdx]
    rcx = t187;

    // 0x140f440b2: mov r8, rdx
    r8 = v13175;

    // 0x140f440b5: mov ebx, ecx
    rbx = t187;

    // 0x140f440b9: mov rax, qword ptr [rbp - 0x80]
    rax = v7378;

    // 0x140f440bd: sub rax, rsi
    rax = v13200;

    // 0x140f440c4: add rax, rsi
    rax = v13171;

    // 0x140f440d5: mov r9, qword ptr [rbp - 0x140]
    r9 = v7404;

    // 0x140f440dc: imul rdx, r9
    rdx = t188;

    // 0x140f440ee: imul r9, r10
    r9 = t189;

    // 0x140f440fb: and ebx, edx
    rbx = t190;

    // 0x140f440ff: mov r13, rsi
    r13 = v13171;

    // 0x140f44102: mov rdi, rsi
    rdi = v13171;

    // 0x140f44115: mov rdx, r8
    rdx = v13188;

    // 0x140f44118: mov r11, r8
    r11 = v13188;

    // 0x140f4411b: shr rdx, 0x1f
    rdx = t191;

    // 0x140f4411f: lea r8d, [rdx + r13]
    r8 = t192;

    // 0x140f44123: or r13d, edx
    r13 = t193;

    // 0x140f4412a: seta sil
    rsi = t194;

    // 0x140f44132: seta al
    rax = t195;

    // 0x140f44135: add r8d, esi
    r8 = t196;

    // 0x140f44138: mov ebx, r8d
    rbx = t196;

    // 0x140f4413b: and ebx, r14d
    rbx = t197;

    // 0x140f4413e: sub r8d, r13d
    r8 = t198;

    // 0x140f44141: sub r8d, eax
    r8 = t199;

    // 0x140f44144: and r14d, r8d
    r14 = t200;

    // 0x140f44147: shl r8, 0x1f
    r8 = t201;

    // 0x140f4414b: or rcx, r8
    rcx = v13407;

    // 0x140f44152: mov r8, r11
    r8 = v13308;

    // 0x140f44155: shr r8, 0x3e
    r8 = t202;

    // 0x140f4415c: or r11b, r8b
    r11 = t203;

    // 0x140f44162: seta r12b
    r12 = t204;

    // 0x140f44166: add edx, esi
    rdx = t205;

    // 0x140f4416e: sete dl
    rdx = t206;

    // 0x140f44171: and sil, dl
    rsi = t207;

    // 0x140f44174: or sil, r12b
    rsi = t208;

    // 0x140f4417a: seta dl
    rdx = t209;

    // 0x140f4417d: add r13d, eax
    r13 = t210;

    // 0x140f44180: neg r13d
    r13 = t211;

    // 0x140f4418a: sete bl
    rbx = t212;

    // 0x140f4418d: add dil, r8b
    rdi = t203;

    // 0x140f44190: add dil, sil
    rdi = t213;

    // 0x140f44193: and al, bl
    rax = t214;

    // 0x140f44195: or al, dl
    rax = t215;

    // 0x140f44197: add al, r11b
    rax = t216;

    // 0x140f4419a: sub dil, al
    rdi = t217;

    // 0x140f4419d: movzx eax, dil
    rax = t218;

    // 0x140f441a1: shl rax, 0x3e
    rax = t219;

    // 0x140f441af: and rcx, rsi
    rcx = t220;

    // 0x140f441b2: add rcx, r9
    rcx = t221;

    // 0x140f441b5: add rcx, rax
    rcx = t222;

    // 0x140f441b8: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12607;

    // 0x140f441c0: mov r11, qword ptr [rbp - 0x178]
    r11 = v9258;

    // 0x140f441c7: add r9, r11
    r9 = t223;

    // 0x140f441ca: sub r9, rcx
    r9 = v13615;

    // 0x140f441cd: mov r13, qword ptr [rbp - 0x160]
    r13 = v12841;

    // 0x140f441d8: add r9, rcx
    r9 = v13609;

    // 0x140f441de: mov rcx, qword ptr [rbp - 0x140]
    rcx = v7404;

    // 0x140f441e5: imul r10, rcx
    r10 = t224;

    // 0x140f441f3: imul rax, rcx
    rax = t225;

    // 0x140f441f7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v13237;

    // 0x140f441fb: add rcx, r9
    rcx = v13664;

    // 0x140f441fe: sub r10, r9
    r10 = v13654;

    // 0x140f44201: sub rax, r9
    rax = v13660;

    // 0x140f44204: mov r9, qword ptr [rbp - 0x40]
    r9 = v12313;

    // 0x140f4420c: add rcx, r10
    rcx = v13666;

    // 0x140f4420f: sub rax, r10
    rax = v13682;

    // 0x140f44212: mov r14, qword ptr [rbp - 0x158]
    r14 = v12337;

    // 0x140f4421d: add rax, rcx
    rax = v13696;

    // 0x140f4422a: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7391;

    // 0x140f44243: mov r8, qword ptr [rbp - 0xe0]
    r8 = v8942;

    // 0x140f4424e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8794;

    // 0x140f4425b: mov rsi, qword ptr [rbp - 0x180]
    rsi = v9086;

    // 0x140f4426d: add rdi, rcx
    rdi = v13758;

    // 0x140f44277: add rdx, rdi
    rdx = v13800;

    // 0x140f4427a: mov rsi, r11
    rsi = v13613;

    // 0x140f4427d: add rsi, rcx
    rsi = v13812;

    // 0x140f44280: sub rsi, rdi
    rsi = v13814;

    // 0x140f44283: sub rcx, rdi
    rcx = v13736;

    // 0x140f44286: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v10556;

    // 0x140f4428d: add rdi, rcx
    rdi = v13838;

    // 0x140f44290: add rcx, qword ptr [rbp - 0x138]
    rcx = v6901;

    // 0x140f4429b: add rdx, rsi
    rdx = v13856;

    // 0x140f4429e: sub rdi, rsi
    rdi = v13840;

    // 0x140f442a1: sub rcx, rsi
    rcx = v13848;

    // 0x140f442a8: add rdx, rdi
    rdx = v13884;

    // 0x140f442ab: sub rcx, rdi
    rcx = v13876;

    // 0x140f442b2: mov r11, r14
    r11 = v13712;

    // 0x140f442b5: add rcx, rdx
    rcx = v13888;

    // 0x140f442b8: mov rdx, qword ptr [rbp - 0x188]
    rdx = v7417;

    // 0x140f442bf: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v8624;

    // 0x140f442c6: sub rdx, rsi
    rdx = v13918;

    // 0x140f442c9: mov r10, qword ptr [rbp - 0x168]
    r10 = v12996;

    // 0x140f442d4: add rdx, rsi
    rdx = v13920;

    // 0x140f442d7: mov rdi, rdx
    rdi = v13936;

    // 0x140f442da: mov rdx, qword ptr [rbp - 0x198]
    rdx = v7430;

    // 0x140f442e1: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8566;

    // 0x140f442e8: sub rdx, rsi
    rdx = v13946;

    // 0x140f442ef: add rdx, rsi
    rdx = v13948;

    // 0x140f442f2: mov r8, rdx
    r8 = v13962;

    // 0x140f442f5: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v11876;

    // 0x140f442fc: or rsi, qword ptr [rbp - 0xa8]
    rsi = t226;

    // 0x140f44303: mov r9, qword ptr [rbp - 0x30]
    r9 = v6646;

    // 0x140f44311: or rsi, qword ptr [rbp - 0xb0]
    rsi = t227;

    // 0x140f44318: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v7103;

    // 0x140f4431f: mov r14, qword ptr [rbp - 0x28]
    r14 = v12524;

    // 0x140f44326: mov r12, qword ptr [rbp - 0xf8]
    r12 = v12791;

    // 0x140f44331: mov r12, qword ptr [rbp - 0x90]
    r12 = v12942;

    // 0x140f4433c: mov r12, qword ptr [rbp - 0x130]
    r12 = v13020;

    // 0x140f44347: mov r12, qword ptr [rbp - 0x80]
    r12 = v13214;

    // 0x140f4434f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v13102;

    // 0x140f44380: mov r12, rsi
    r12 = v14003;

    // 0x140f44383: setne al
    rax = t228;

    // 0x140f44386: mov rcx, qword ptr [rbp - 0x190]
    rcx = v7627;

    // 0x140f4438d: sub rcx, qword ptr [rbp - 0xd0]
    rcx = v14142;

    // 0x140f44394: or al, bl
    rax = t229;

    // 0x140f44396: and al, dl
    rax = t230;

    // 0x140f44398: movzx eax, al
    rax = t231;

    // 0x140f4439b: mov rbx, qword ptr [rbp - 0x100]
    rbx = v12912;

    // 0x140f443a2: or rax, rbx
    rax = v14168;

    // 0x140f443a5: imul rcx, rax
    rcx = t232;

    // 0x140f443a9: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6757;

    // 0x140f443ad: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10127;

    // 0x140f443c4: add rax, rcx
    rax = t233;

    // 0x140f443ce: mov rax, qword ptr [rbp - 0x148]
    rax = v7443;

    // 0x140f443d5: mov rcx, qword ptr [rbp - 0x110]
    rcx = v8551;

    // 0x140f443dc: sub rax, rcx
    rax = v14224;

    // 0x140f443e3: add rax, rcx
    rax = v14226;

    // 0x140f443ed: mov rax, qword ptr [rbp - 0x120]
    rax = v7456;

    // 0x140f443f4: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8581;

    // 0x140f443fb: sub rax, rcx
    rax = v14259;

    // 0x140f44402: add rax, rcx
    rax = v14261;

    // 0x140f4440c: mov r8, qword ptr [rbp - 0xc0]
    r8 = v10950;

    // 0x140f44413: mov rax, r8
    rax = v14294;

    // 0x140f44416: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v7469;

    // 0x140f4441d: sub rax, rsi
    rax = t234;

    // 0x140f44432: sub rcx, rsi
    rcx = t235;

    // 0x140f44435: sub rcx, rax
    rcx = v14321;

    // 0x140f44442: add rdx, rcx
    rdx = t236;

    // 0x140f44449: add rdx, rax
    rdx = v14308;

    // 0x140f4444c: add rsi, rdx
    rsi = v14298;

    // 0x140f44456: add rdx, rsi
    rdx = v14359;

    // 0x140f4446b: add rax, qword ptr [rbp - 0xb8]
    rax = t237;

    // 0x140f44472: mov rcx, qword ptr [rbp - 0x150]
    rcx = v7326;

    // 0x140f44479: mov rdx, r8
    rdx = v14294;

    // 0x140f4447c: sub rcx, r8
    rcx = v14408;

    // 0x140f4447f: add rax, rcx
    rax = t238;

    // 0x140f44482: add rcx, qword ptr [rbp - 0x98]
    rcx = t239;

    // 0x140f44489: mov rbx, qword ptr [rbp - 0x18]
    rbx = v11900;

    // 0x140f44491: add rdx, rax
    rdx = v14438;

    // 0x140f44494: sub rcx, rax
    rcx = v14428;

    // 0x140f444a1: add rax, rcx
    rax = t240;

    // 0x140f444a4: mov r10, r11
    r10 = v13908;

    // 0x140f444ab: add rax, rdx
    rax = v14442;

    // 0x140f444e5: mov r9, rdi
    r9 = v14183;

    // 0x140f444fe: mov r8, qword ptr [rbp - 0x10]
    r8 = v11337;

    // 0x140f4451e: lea rdx, [r8 + rcx]
    rdx = v14568;

    // 0x140f44527: sub r8, rdx
    r8 = v14564;

    // 0x140f44534: add rsi, r8
    rsi = v14584;

    // 0x140f4453c: sub r8, rsi
    r8 = v14576;

    // 0x140f44549: add rdi, r8
    rdi = v14606;

    // 0x140f44550: sub r8, rdi
    r8 = v14598;

    // 0x140f44553: add rcx, r8
    rcx = v14568;

    // 0x140f4455b: sub r8, rcx
    r8 = v14620;

    // 0x140f44568: add r8, r11
    r8 = v14648;

    // 0x140f44576: add rax, r9
    rax = v14533;

    // 0x140f44579: add rax, rdx
    rax = v14670;

    // 0x140f4457c: add rax, rsi
    rax = v14678;

    // 0x140f4457f: add rax, rdi
    rax = v14686;

    // 0x140f44582: add rax, rcx
    rax = v14694;

    // 0x140f44585: add rax, r8
    rax = v14702;

    // 0x140f4459f: pop rbp
    rbp = v6615;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v14504;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v14535;

    // 0x14038d65a: mov rsp, r12
    rsp = v14138;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;
    zmm0 = t246;

    // 0x14038d691: mov r12, rsp
    r12 = v15552;

    // 0x14189347f: mov rbp, rsp
    rbp = v15644;

    // 0x1418934a4: mov r13, qword ptr [r12 + 0x1a0]
    r13 = v15605;

    // 0x1418934cf: mov rdi, rcx
    rdi = v15725;

    // 0x1418934e8: mov rsi, rax
    rsi = v15751;

    // 0x14189352f: add r9, rdx
    r9 = v15845;

    // 0x141893557: mov r11, rax
    r11 = v15882;

    // 0x14189355a: xor r11, r8
    r11 = v15886;

    // 0x141893561: mov rcx, r11
    rcx = v15897;

    // 0x141893568: mov r10, r11
    r10 = v15897;

    // 0x14189357f: mov r14, rax
    r14 = v15882;

    // 0x141893582: xor r14, rbx
    r14 = v15933;

    // 0x141893589: mov rcx, r14
    rcx = v15944;

    // 0x141893590: mov r11, r14
    r11 = v15944;

    // 0x1418935b2: mov r14, rax
    r14 = v15882;

    // 0x1418935b5: xor r14, rbx
    r14 = v15995;

    // 0x1418935bc: mov rcx, r14
    rcx = v16006;

    // 0x1418935c3: mov r15, r14
    r15 = v16006;

    // 0x1418935fb: mov r14, rax
    r14 = v15882;

    // 0x141893602: xor r14, rbx
    r14 = v16072;

    // 0x141893609: mov rcx, r14
    rcx = v16094;

    // 0x141893610: mov r15, r14
    r15 = v16094;

    // 0x141893643: mov r14, rax
    r14 = v15882;

    // 0x141893646: xor r14, r11
    r14 = v16166;

    // 0x14189364d: mov rcx, r14
    rcx = v16177;

    // 0x141893654: mov r15, r14
    r15 = v16177;

    // 0x141893687: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v13718;

    // 0x141893699: mov rbx, rdi
    rbx = v16256;

    // 0x14189369c: xor rbx, r11
    rbx = t247;

    // 0x14189369f: imul rbx, r11
    rbx = t248;

    // 0x1418936a3: mov rcx, rbx
    rcx = v16269;

    // 0x1418936a6: shr rcx, 0x3c
    rcx = t249;

    // 0x1418936aa: mov r10, rbx
    r10 = v16269;

    // 0x1418936ad: shr r10, 0x20
    r10 = t250;

    // 0x1418936b1: shr r10, cl
    r10 = t251;

    // 0x1418936be: mov r15, rdi
    r15 = v16256;

    // 0x1418936c1: xor r15, r14
    r15 = t252;

    // 0x1418936c4: imul r15, r14
    r15 = t253;

    // 0x1418936c8: mov rcx, r15
    rcx = v16309;

    // 0x1418936cb: shr rcx, 0x3c
    rcx = t254;

    // 0x1418936d3: mov r12, r15
    r12 = v16309;

    // 0x1418936d6: shr r12, 0x20
    r12 = t255;

    // 0x1418936da: shr r12, cl
    r12 = t256;

    // 0x1418936dd: xor r10, rbx
    r10 = t257;

    // 0x1418936e0: imul r10, r11
    r10 = t258;

    // 0x1418936e4: xor r12, r15
    r12 = t259;

    // 0x1418936e7: imul r12, r14
    r12 = t260;

    // 0x1418936eb: xor r12, r10
    r12 = t261;

    // 0x1418936f8: xor rcx, r12
    rcx = t262;

    // 0x1418936fb: mov r15, rcx
    r15 = v16380;

    // 0x14189370f: mov rbx, rdi
    rbx = v16256;

    // 0x141893712: xor rbx, r11
    rbx = t263;

    // 0x141893715: imul rbx, r11
    rbx = t264;

    // 0x141893719: mov rcx, rbx
    rcx = v16411;

    // 0x14189371c: shr rcx, 0x3c
    rcx = t265;

    // 0x141893720: mov r14, rbx
    r14 = v16411;

    // 0x141893723: shr r14, 0x20
    r14 = t266;

    // 0x141893727: shr r14, cl
    r14 = t267;

    // 0x14189372a: xor r14, rbx
    r14 = t268;

    // 0x14189372d: imul r14, r11
    r14 = t269;

    // 0x141893731: xor r14, r10
    r14 = t270;

    // 0x14189373e: xor rcx, r14
    rcx = t271;

    // 0x141893741: mov r12, rcx
    r12 = v16460;

    // 0x141893755: mov rbx, rdi
    rbx = v16256;

    // 0x14189375f: xor rbx, r11
    rbx = t272;

    // 0x141893762: imul rbx, r11
    rbx = t273;

    // 0x141893766: mov rcx, rbx
    rcx = v16502;

    // 0x141893769: shr rcx, 0x3c
    rcx = t274;

    // 0x14189376d: mov r14, rbx
    r14 = v16502;

    // 0x141893770: shr r14, 0x20
    r14 = t275;

    // 0x141893774: shr r14, cl
    r14 = t276;

    // 0x141893777: xor r14, rbx
    r14 = t277;

    // 0x14189377a: imul r14, r11
    r14 = t278;

    // 0x14189377e: xor r14, r10
    r14 = t279;

    // 0x14189378b: xor rax, r14
    rax = t280;

    // 0x1418937af: sub r11, r8
    r11 = v16593;

    // 0x1418937b2: imul r11, rcx
    r11 = v16595;

    // 0x1418937b6: mov rcx, r12
    rcx = v16467;

    // 0x1418937b9: or rcx, r15
    rcx = t281;

    // 0x1418937be: or rcx, rax
    rcx = t282;

    // 0x1418937c1: sete sil
    rsi = t283;

    // 0x1418937cf: xor rdi, rbx
    rdi = t284;

    // 0x1418937d2: imul rdi, rbx
    rdi = t285;

    // 0x1418937d6: mov rcx, rdi
    rcx = v16641;

    // 0x1418937d9: shr rcx, 0x3c
    rcx = t286;

    // 0x1418937dd: mov r15, rdi
    r15 = v16641;

    // 0x1418937e0: shr r15, 0x20
    r15 = t287;

    // 0x1418937e4: shr r15, cl
    r15 = t288;

    // 0x1418937e7: xor r15, rdi
    r15 = t289;

    // 0x1418937ea: imul r15, rbx
    r15 = t290;

    // 0x1418937ee: xor r15, r10
    r15 = t291;

    // 0x1418937f1: add r11, r8
    r11 = v16603;

    // 0x1418937f4: sub r15, r11
    r15 = t292;

    // 0x141893801: add rax, r15
    rax = t293;

    // 0x141893804: and esi, edx
    rsi = t294;

    // 0x141893806: mov r14, rdx
    r14 = v15884;

    // 0x14189380d: imul rax, rsi
    rax = t295;

    // 0x141893811: add rax, r11
    rax = t296;

    // 0x141893814: mov rdx, rax
    rdx = v16739;

    // 0x141893828: mov rax, qword ptr [rbp - 0x10]
    rax = v15773;

    // 0x141893852: add rcx, r10
    rcx = v16799;

    // 0x141893855: mov r10, qword ptr [rbp - 0x80]
    r10 = v15561;

    // 0x141893859: mov rax, qword ptr [r10]
    rax = v15584;

    // 0x14189385c: add rax, rdx
    rax = t297;

    // 0x141893884: mov rdx, qword ptr [r10 + 0x30]
    rdx = v14031;

    // 0x141893888: add rdx, rax
    rdx = t298;

    // 0x141893892: mov rdx, qword ptr [r10 + 0x170]
    rdx = v14379;

    // 0x141893899: add rdx, rax
    rdx = t299;

    // 0x1418938a3: add rax, qword ptr [r10 + 0x88]
    rax = v16864;

    // 0x1418938b1: mov rdi, qword ptr [rbp - 0x18]
    rdi = v15725;

    // 0x1418938d7: mov rax, qword ptr [r10 + 8]
    rax = v14018;

    // 0x1418938f8: mov rax, qword ptr [r10 + 0x100]
    rax = v6367;

    // 0x14189393e: mov rax, qword ptr [r9 + rdx]
    rax = v6646;

    // 0x141893946: mov rax, qword ptr [rcx + rdx]
    rax = v6646;

    // 0x141893968: imul rcx, r14
    rcx = v17103;

    // 0x141893996: add r12, rdx
    r12 = v17158;

    // 0x1418939a3: mov rsi, qword ptr [rbp - 0x78]
    rsi = v15679;

    // 0x1418939a7: mov rcx, rsi
    rcx = v17180;

    // 0x1418939b0: mov rdx, rsi
    rdx = v17180;

    // 0x1418939c3: add rbx, rdx
    rbx = v17207;

    // 0x1418939c9: mov r9, rbx
    r9 = v17222;

    // 0x1418939d4: add rbx, rax
    rbx = v17230;

    // 0x1418939ea: mov rax, r8
    rax = v16997;

    // 0x1418939f1: mov rdx, rbx
    rdx = v17251;

    // 0x141893a0c: mov rsi, r8
    rsi = v16997;

    // 0x141893a13: mov rax, rbx
    rax = v17251;

    // 0x141893a4c: or rax, rcx
    rax = v17339;

    // 0x141893a53: mov rcx, rbx
    rcx = v17251;

    // 0x141893ac2: or rcx, r8
    rcx = v17674;

    // 0x141893ac5: mov rdi, rcx
    rdi = v17681;

    // 0x141893ad6: mov rsi, qword ptr [rbp - 0x30]
    rsi = v15692;

    // 0x141893afa: mov r15, qword ptr [rbp - 0x28]
    r15 = v15751;

    // 0x141893b09: add rax, rdx
    rax = v17745;

    // 0x141893b0c: sub rax, rdi
    rax = v17753;

    // 0x141893b1e: mov r13, qword ptr [rbp - 0x18]
    r13 = v15725;

    // 0x141893b2f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v16739;

    // 0x141893b33: sub rax, rdx
    rax = t300;

    // 0x141893b41: lea rcx, [rdx + rax]
    rcx = v17792;

    // 0x141893b4f: sub rdx, rcx
    rdx = t301;

    // 0x141893b5c: mov r14, qword ptr [rbp - 0x50]
    r14 = v17055;

    // 0x141893b60: mov rsi, r14
    rsi = v17833;

    // 0x141893b6a: mov rcx, rsi
    rcx = v17844;

    // 0x141893b71: mov r8, rsi
    r8 = v17844;

    // 0x141893b88: mov r11, r14
    r11 = v17833;

    // 0x141893b92: mov rcx, r11
    rcx = v17891;

    // 0x141893b99: mov rsi, r11
    rsi = v17891;

    // 0x141893bbb: mov r10, r14
    r10 = v17833;

    // 0x141893bc5: mov rcx, r10
    rcx = v17953;

    // 0x141893bcc: mov r11, r10
    r11 = v17953;

    // 0x141893bfe: add rdi, qword ptr [rbp - 0x68]
    rdi = v17681;

    // 0x141893c24: mov r9, r14
    r9 = v17833;

    // 0x141893c2e: mov rcx, r9
    rcx = v18076;

    // 0x141893c35: mov r10, r9
    r10 = v18076;

    // 0x141893c75: mov r10, rdi
    r10 = v18159;

    // 0x141893c86: mov r8, r14
    r8 = v17833;

    // 0x141893c90: mov rcx, r8
    rcx = v18190;

    // 0x141893c97: mov r9, r8
    r9 = v18190;

    // 0x141893c9e: shr r9, cl
    r9 = v18205;

    // 0x141893cab: sub r9, qword ptr [rbp - 0x58]
    r9 = t302;

    // 0x141893caf: sub r9, rax
    r9 = v18237;

    // 0x141893cb2: sub r9, rdx
    r9 = v18245;

    // 0x141893cbf: add rcx, r9
    rcx = t303;

    // 0x141893cc2: add rax, qword ptr [rbp - 0xa0]
    rax = v16823;

    // 0x141893cc9: add rax, rdx
    rax = v18271;

    // 0x141893cd6: add rdx, rax
    rdx = t304;

    // 0x141893cdd: add rdx, rcx
    rdx = v18289;

    // 0x141893ce4: mov r11, qword ptr [rbp - 0x38]
    r11 = v16715;

    // 0x141893ce8: or r11, qword ptr [rbp - 0xa8]
    r11 = t305;

    // 0x141893cf3: mov rdx, qword ptr [rbp - 0x10]
    rdx = v16969;

    // 0x141893cf7: mov rax, qword ptr [rbp - 0x98]
    rax = v16982;

    // 0x141893cfe: sub rdx, rax
    rdx = v18340;

    // 0x141893d01: or r11, qword ptr [rbp - 0x88]
    r11 = v18322;

    // 0x141893d08: imul rdx, r11
    rdx = t306;

    // 0x141893d0c: add rdx, rax
    rdx = v18359;

    // 0x141893d13: mov rax, qword ptr [rbp - 0x30]
    rax = v15692;

    // 0x141893d1f: mov r8, r14
    r8 = v17833;

    // 0x141893d25: sub r8, rdx
    r8 = t307;

    // 0x141893d28: mov r15, r8
    r15 = v18410;

    // 0x141893d35: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15882;

    // 0x141893d56: mov r9, rsi
    r9 = v18426;

    // 0x141893d5d: mov r10, rsi
    r10 = v18426;

    // 0x141893d60: mov r13, rsi
    r13 = v18426;

    // 0x141893da3: mov r14, r13
    r14 = v18498;

    // 0x141893da6: mov rdx, r13
    rdx = v18498;

    // 0x141893e0f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15751;

    // 0x141893e1c: mov rcx, rbx
    rcx = v18781;

    // 0x141893e1f: mov r10, qword ptr [rbp - 0x48]
    r10 = v18159;

    // 0x141893e23: or rcx, r10
    rcx = v18783;

    // 0x141893e29: imul r14, rcx
    r14 = v18794;

    // 0x141893e34: mov rcx, qword ptr [rbp - 0x10]
    rcx = v18363;

    // 0x141893e38: sub rax, rcx
    rax = t308;

    // 0x141893e3b: add rcx, r15
    rcx = v18825;

    // 0x141893e3e: sub rax, r15
    rax = v18827;

    // 0x141893e41: sub r8, r15
    r8 = v18410;

    // 0x141893e44: mov r9, qword ptr [rbp - 0x60]
    r9 = v18039;

    // 0x141893e4c: add rcx, rax
    rcx = v18835;

    // 0x141893e4f: sub r8, rax
    r8 = v18851;

    // 0x141893e56: add r8, rcx
    r8 = v18865;

    // 0x141893e5d: mov r8, r11
    r8 = v18352;

    // 0x141893e60: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v16874;

    // 0x141893e67: imul r8, rdx
    r8 = t309;

    // 0x141893e6b: mov rcx, qword ptr [rbp - 0x70]
    rcx = v16844;

    // 0x141893e6f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v17014;

    // 0x141893e79: sub rsi, r8
    rsi = t310;

    // 0x141893e86: add rsi, rax
    rsi = t311;

    // 0x141893e89: mov rax, rsi
    rax = v18934;

    // 0x141893e8c: mov r14, qword ptr [rbp - 0x20]
    r14 = v17802;

    // 0x141893e94: sub rdx, r8
    rdx = t312;

    // 0x141893e97: sub rdx, rax
    rdx = v18950;

    // 0x141893e9a: sub rsi, rax
    rsi = v18934;

    // 0x141893eae: add r8, r15
    r8 = t313;

    // 0x141893eb1: add r8, rax
    r8 = v18995;

    // 0x141893eb8: sub rsi, rdx
    rsi = v18966;

    // 0x141893ebb: add r8, rdx
    r8 = v19003;

    // 0x141893ec2: mov r15, r10
    r15 = v18785;

    // 0x141893ec5: add r8, rsi
    r8 = v19023;

    // 0x141893ec8: mov rdx, qword ptr [rbp - 0x50]
    rdx = v17055;

    // 0x141893ece: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v17027;

    // 0x141893ef2: mov r12, rsi
    r12 = v19049;

    // 0x141893ef9: mov r10, rdx
    r10 = v19045;

    // 0x141893f34: or r9, r13
    r9 = v19217;

    // 0x141893f9b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v16256;

    // 0x141893fa2: sub r9, rcx
    r9 = t314;

    // 0x141893fa5: add r9, rax
    r9 = v19396;

    // 0x141893fac: add r9, rcx
    r9 = v19394;

    // 0x141893faf: mov rax, r11
    rax = v18352;

    // 0x141893fb2: mov rbx, qword ptr [rbp - 0x20]
    rbx = v17802;

    // 0x141893fb6: or rax, rbx
    rax = v19424;

    // 0x141893fb9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v15679;

    // 0x141893fbd: mov rdi, qword ptr [rbp - 0x68]
    rdi = v17681;

    // 0x141893fc1: sub rsi, rdi
    rsi = v19435;

    // 0x141893fd2: mov r10, qword ptr [rbp - 0x30]
    r10 = v15692;

    // 0x141893fd9: sub rcx, rdi
    rcx = v19455;

    // 0x141893fdc: sub rcx, rax
    rcx = v19462;

    // 0x141893ff0: sub rsi, rax
    rsi = v19439;

    // 0x141893ff3: mov r13, qword ptr [rbp - 0x60]
    r13 = v18039;

    // 0x141893ffb: add rcx, rdx
    rcx = v19500;

    // 0x141893ffe: mov rax, rsi
    rax = v19490;

    // 0x141894001: sub rax, rdx
    rax = v19512;

    // 0x141894004: mov rdi, qword ptr [rbp - 0x48]
    rdi = v18159;

    // 0x14189400c: add rax, rcx
    rax = v19504;

    // 0x14189400f: mov rdx, rax
    rdx = v19528;

    // 0x141894012: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v16551;

    // 0x141894019: or rsi, qword ptr [rbp - 0x100]
    rsi = t315;

    // 0x141894025: mov r10, qword ptr [rbp - 0xd0]
    r10 = v16999;

    // 0x14189402c: mov r14, qword ptr [rbp - 0xc8]
    r14 = v17040;

    // 0x141894033: sub r10, r14
    r10 = v19551;

    // 0x141894036: mov rcx, rbx
    rcx = v19426;

    // 0x141894039: or rcx, r13
    rcx = v19498;

    // 0x141894043: or rsi, qword ptr [rbp - 0x108]
    rsi = t316;

    // 0x14189404a: mov r12, qword ptr [rbp - 0x80]
    r12 = v15561;

    // 0x14189404e: mov rsi, qword ptr [rbp - 0x18]
    rsi = v18301;

    // 0x141894056: mov rsi, qword ptr [rbp - 0x10]
    rsi = v18885;

    // 0x141894064: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18806;

    // 0x14189407d: setne dl
    rdx = t317;

    // 0x141894080: or dl, r15b
    rdx = t317;

    // 0x141894083: and dl, al
    rdx = t318;

    // 0x141894085: movzx eax, dl
    rax = t319;

    // 0x141894088: or rax, rcx
    rax = v19680;

    // 0x14189408b: or rax, rdi
    rax = v19682;

    // 0x14189408e: mov r9, rdi
    r9 = v19522;

    // 0x141894091: imul rax, r10
    rax = t320;

    // 0x141894095: add rax, r14
    rax = v19698;

    // 0x1418940a0: imul r11, qword ptr [rbp - 0xe8]
    r11 = t321;

    // 0x1418940a8: mov rax, qword ptr [rbp - 0x70]
    rax = v16844;

    // 0x1418940ac: add rax, r11
    rax = t322;

    // 0x1418940af: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v17068;

    // 0x1418940b6: sub rdx, rax
    rdx = t323;

    // 0x1418940c3: add rdx, rax
    rdx = t324;

    // 0x1418940c6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v16914;

    // 0x1418940cd: sub rcx, r11
    rcx = t325;

    // 0x1418940d0: add r11, qword ptr [rbp - 0x28]
    r11 = t326;

    // 0x1418940d4: mov rax, rdx
    rax = v19747;

    // 0x1418940db: sub rcx, rax
    rcx = v19757;

    // 0x1418940de: sub rdx, rax
    rdx = v19747;

    // 0x1418940e1: add r11, rax
    r11 = v19765;

    // 0x1418940e4: mov rax, rcx
    rax = v19779;

    // 0x1418940eb: sub rdx, rax
    rdx = v19787;

    // 0x1418940ee: add r11, rax
    r11 = v19795;

    // 0x1418940f5: add r11, rdx
    r11 = v19817;

    // 0x14189410a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v16238;

    // 0x14189412d: add rcx, rdx
    rcx = v19862;

    // 0x141894130: imul rcx, qword ptr [rbp - 0x38]
    rcx = t327;

    // 0x141894135: sub rdx, rcx
    rdx = t328;

    // 0x141894142: add rsi, rdx
    rsi = t329;

    // 0x141894149: sub rdx, rsi
    rdx = v19876;

    // 0x141894156: add rdi, rdx
    rdi = t330;

    // 0x14189415d: sub rdx, rdi
    rdx = v19898;

    // 0x14189416a: add r8, rdx
    r8 = t331;

    // 0x141894171: add rax, qword ptr [rbp - 0x90]
    rax = v15666;

    // 0x141894178: add rax, rcx
    rax = t332;

    // 0x14189417b: add rax, rsi
    rax = v19950;

    // 0x14189417e: add rax, rdi
    rax = v19958;

    // 0x141894181: add rax, r8
    rax = v19966;

    // 0x14189418e: add rcx, rax
    rcx = t333;

    // 0x141894191: add rcx, qword ptr [rbp - 0x18]
    rcx = t334;

    // 0x14189419c: pop rbp
    rbp = v14744;

    // 0x1404450b5: mov rsp, r12
    rsp = v19588;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v19603;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v19037;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v19627;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = 0x0;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v19416;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v19536;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = 0x0;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v19702;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = 0x0;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14205;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = 0x0;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = 0x0;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v19829;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404450c5: ret
    rsp = 0x7fff001ff0f0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t335;
    *(uint8_t*)0x7fff001fee4e = t336;
    *(uint8_t*)0x7fff001fee4d = t337;
    *(uint8_t*)0x7fff001fee4c = t338;
    *(uint8_t*)0x7fff001fee4b = t339;
    *(uint8_t*)0x7fff001fee4a = t340;
    *(uint8_t*)0x7fff001fee49 = t341;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t342;
    *(uint8_t*)0x7fff001fee76 = t343;
    *(uint8_t*)0x7fff001fee75 = t344;
    *(uint8_t*)0x7fff001fee74 = t345;
    *(uint8_t*)0x7fff001fee73 = t346;
    *(uint8_t*)0x7fff001fee72 = t347;
    *(uint8_t*)0x7fff001fee71 = t348;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t349;
    *(uint8_t*)0x7fff001fee96 = t350;
    *(uint8_t*)0x7fff001fee95 = t351;
    *(uint8_t*)0x7fff001fee94 = t352;
    *(uint8_t*)0x7fff001fee93 = t353;
    *(uint8_t*)0x7fff001fee92 = t354;
    *(uint8_t*)0x7fff001fee91 = t355;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t356;
    *(uint8_t*)0x7fff001feece = t357;
    *(uint8_t*)0x7fff001feecd = t358;
    *(uint8_t*)0x7fff001feecc = t359;
    *(uint8_t*)0x7fff001feecb = t360;
    *(uint8_t*)0x7fff001feeca = t361;
    *(uint8_t*)0x7fff001feec9 = t362;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t363;
    *(uint8_t*)0x7fff001fee26 = t364;
    *(uint8_t*)0x7fff001fee25 = t365;
    *(uint8_t*)0x7fff001fee24 = t366;
    *(uint8_t*)0x7fff001fee23 = t367;
    *(uint8_t*)0x7fff001fee22 = t368;
    *(uint8_t*)0x7fff001fee21 = t369;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t370;
    *(uint8_t*)0x7fff001fef2e = t371;
    *(uint8_t*)0x7fff001fef2d = t372;
    *(uint8_t*)0x7fff001fef2c = t373;
    *(uint8_t*)0x7fff001fef2b = t374;
    *(uint8_t*)0x7fff001fef2a = t375;
    *(uint8_t*)0x7fff001fef29 = t376;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t377;
    *(uint8_t*)0x7fff001fef3e = t378;
    *(uint8_t*)0x7fff001fef3d = t379;
    *(uint8_t*)0x7fff001fef3c = t380;
    *(uint8_t*)0x7fff001fef3b = t381;
    *(uint8_t*)0x7fff001fef3a = t382;
    *(uint8_t*)0x7fff001fef39 = t383;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t384;
    *(uint8_t*)0x7fff001fef46 = t385;
    *(uint8_t*)0x7fff001fef45 = t386;
    *(uint8_t*)0x7fff001fef44 = t387;
    *(uint8_t*)0x7fff001fef43 = t388;
    *(uint8_t*)0x7fff001fef42 = t389;
    *(uint8_t*)0x7fff001fef41 = t390;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t391;
    *(uint8_t*)0x7fff001fef66 = t392;
    *(uint8_t*)0x7fff001fef65 = t393;
    *(uint8_t*)0x7fff001fef64 = t394;
    *(uint8_t*)0x7fff001fef63 = t395;
    *(uint8_t*)0x7fff001fef62 = t396;
    *(uint8_t*)0x7fff001fef61 = t397;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t398;
    *(uint8_t*)0x7fff001fef96 = t399;
    *(uint8_t*)0x7fff001fef95 = t400;
    *(uint8_t*)0x7fff001fef94 = t401;
    *(uint8_t*)0x7fff001fef93 = t402;
    *(uint8_t*)0x7fff001fef92 = t403;
    *(uint8_t*)0x7fff001fef91 = t404;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t405;
    *(uint8_t*)0x7fff001fef9e = t406;
    *(uint8_t*)0x7fff001fef9d = t407;
    *(uint8_t*)0x7fff001fef9c = t408;
    *(uint8_t*)0x7fff001fef9b = t409;
    *(uint8_t*)0x7fff001fef9a = t410;
    *(uint8_t*)0x7fff001fef99 = t411;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403fb045: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1415ba087: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1415ba098: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14206fc3a: push rbp
    *(uint8_t*)0x7fff001fee37 = t391;
    *(uint8_t*)0x7fff001fee36 = t392;
    *(uint8_t*)0x7fff001fee35 = t393;
    *(uint8_t*)0x7fff001fee34 = t394;
    *(uint8_t*)0x7fff001fee33 = t395;
    *(uint8_t*)0x7fff001fee32 = t396;
    *(uint8_t*)0x7fff001fee31 = t397;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14206fc60: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2800;

    // 0x14206fc75: cmp rax, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206fd02: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3009;

    // 0x14206fd38: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2982;

    // 0x14206fd4e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3107;

    // 0x14206fd98: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206fd9f: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v3211;

    // 0x14206fdb7: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x14206fdd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0xdd98d642a315a518;

    // 0x14206fdf3: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3303;

    // 0x14206fdfb: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t419;
    *(uint8_t*)0x7fff001fed9e = t420;
    *(uint8_t*)0x7fff001fed9d = t421;
    *(uint8_t*)0x7fff001fed9c = t422;
    *(uint8_t*)0x7fff001fed9b = t423;
    *(uint8_t*)0x7fff001fed9a = t424;
    *(uint8_t*)0x7fff001fed99 = t425;
    *(uint64_t*)0x7fff001fed98 = v3316;

    // 0x14206fe06: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t426;
    *(uint8_t*)0x7fff001fed7e = t427;
    *(uint8_t*)0x7fff001fed7d = t428;
    *(uint8_t*)0x7fff001fed7c = t429;
    *(uint8_t*)0x7fff001fed7b = t430;
    *(uint8_t*)0x7fff001fed7a = t431;
    *(uint8_t*)0x7fff001fed79 = t432;
    *(uint64_t*)0x7fff001fed78 = v3329;

    // 0x14206fe15: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t433;
    *(uint8_t*)0x7fff001fed96 = t434;
    *(uint8_t*)0x7fff001fed95 = t435;
    *(uint8_t*)0x7fff001fed94 = t436;
    *(uint8_t*)0x7fff001fed93 = t437;
    *(uint8_t*)0x7fff001fed92 = t438;
    *(uint8_t*)0x7fff001fed91 = t439;
    *(uint64_t*)0x7fff001fed90 = v3344;

    // 0x14206fe23: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t440;
    *(uint8_t*)0x7fff001fed86 = t441;
    *(uint8_t*)0x7fff001fed85 = t442;
    *(uint8_t*)0x7fff001fed84 = t443;
    *(uint8_t*)0x7fff001fed83 = t444;
    *(uint8_t*)0x7fff001fed82 = t445;
    *(uint8_t*)0x7fff001fed81 = t446;
    *(uint64_t*)0x7fff001fed80 = v3357;

    // 0x14206fe31: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3370;

    // 0x14206fe3c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3383;

    // 0x14206fe47: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t447;
    *(uint8_t*)0x7fff001fed5e = t448;
    *(uint8_t*)0x7fff001fed5d = t449;
    *(uint8_t*)0x7fff001fed5c = t450;
    *(uint8_t*)0x7fff001fed5b = t451;
    *(uint8_t*)0x7fff001fed5a = t452;
    *(uint8_t*)0x7fff001fed59 = t453;
    *(uint64_t*)0x7fff001fed58 = v3396;

    // 0x14206fe55: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t454;
    *(uint8_t*)0x7fff001fed56 = t455;
    *(uint8_t*)0x7fff001fed55 = t456;
    *(uint8_t*)0x7fff001fed54 = t457;
    *(uint8_t*)0x7fff001fed53 = t458;
    *(uint8_t*)0x7fff001fed52 = t459;
    *(uint8_t*)0x7fff001fed51 = t460;
    *(uint64_t*)0x7fff001fed50 = v3409;

    // 0x14206fe63: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = t461;
    *(uint8_t*)0x7fff001fed6e = t462;
    *(uint8_t*)0x7fff001fed6d = t463;
    *(uint8_t*)0x7fff001fed6c = t464;
    *(uint8_t*)0x7fff001fed6b = t465;
    *(uint8_t*)0x7fff001fed6a = t466;
    *(uint8_t*)0x7fff001fed69 = t467;
    *(uint64_t*)0x7fff001fed68 = v3422;

    // 0x14206fe71: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t468;
    *(uint8_t*)0x7fff001fed3e = t469;
    *(uint8_t*)0x7fff001fed3d = t470;
    *(uint8_t*)0x7fff001fed3c = t471;
    *(uint8_t*)0x7fff001fed3b = t472;
    *(uint8_t*)0x7fff001fed3a = t473;
    *(uint8_t*)0x7fff001fed39 = t474;
    *(uint64_t*)0x7fff001fed38 = v3435;

    // 0x14206fe7f: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t475;
    *(uint8_t*)0x7fff001fed36 = t476;
    *(uint8_t*)0x7fff001fed35 = t477;
    *(uint8_t*)0x7fff001fed34 = t478;
    *(uint8_t*)0x7fff001fed33 = t479;
    *(uint8_t*)0x7fff001fed32 = t480;
    *(uint8_t*)0x7fff001fed31 = t481;
    *(uint64_t*)0x7fff001fed30 = v3448;

    // 0x14206fe86: mov qword ptr [rcx + rdx], rsi
    *(uint64_t*)0x7fff001fed28 = v3342;

    // 0x14206fe9c: cmp rcx, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206fed2: cmp rcx, r9
    *(bytes<0>*)<sym> = v3561;

    // 0x14206fedc: mov qword ptr [rsi + rdx], rax
    *(uint8_t*)0x7fff001fed2f = t454;
    *(uint8_t*)0x7fff001fed2e = t455;
    *(uint8_t*)0x7fff001fed2d = t456;
    *(uint8_t*)0x7fff001fed2c = t457;
    *(uint8_t*)0x7fff001fed2b = t458;
    *(uint8_t*)0x7fff001fed2a = t459;
    *(uint8_t*)0x7fff001fed29 = t460;
    *(uint64_t*)0x7fff001fed28 = v3409;

    // 0x14206ff18: cmp rcx, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x14206ff5f: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed28 = v3749;

    // 0x14206ff6b: cmp rcx, r9
    *(bytes<0>*)<sym> = v3776;

    // 0x14206ffa5: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v2822;

    // 0x14206ffac: cmp rcx, r9
    *(bytes<0>*)<sym> = v3893;

    // 0x14206ffb1: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v2848;

    // 0x14206fff6: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fed28 = v3994;

    // 0x142070002: cmp rcx, r9
    *(bytes<0>*)<sym> = v4019;

    // 0x142070042: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v3271;

    // 0x14207005f: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4154;

    // 0x14207009a: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4242;

    // 0x1420700c9: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v3228;

    // 0x142070104: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v3250;

    // 0x14207013c: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4148;

    // 0x142070143: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4458;

    // 0x14207017e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4530;

    // 0x14207020f: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4701;

    // 0x14207023d: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4766;

    // 0x142070251: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4786;

    // 0x14207027a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4840;

    // 0x1420702aa: mov qword ptr [rbx + rcx], rdx
    *(uint64_t*)0x7fff001fed28 = v4794;

    // 0x1420702c5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4926;

    // 0x1420702dd: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4962;

    // 0x1420703c0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5211;

    // 0x1420703d6: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5228;

    // 0x142070410: mov qword ptr [rcx + r8], r14
    *(uint64_t*)0x7fff001fed28 = v5285;

    // 0x14207042d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7c1d9defd616e549;

    // 0x14207051c: and r10d, 0x1a9ca5ee
    *(bytes<0>*)<sym> = t482;

    // 0x14207052c: cmp rdi, r8
    *(bytes<0>*)<sym> = t483;

    // 0x142070533: or r10d, r11d
    *(bytes<0>*)<sym> = t484;

    // 0x142070536: cmp r8, rcx
    *(bytes<0>*)<sym> = t485;

    // 0x142070539: adc edx, 0
    *(bytes<0>*)<sym> = t486;

    // 0x14207053c: sub edx, r10d
    *(bytes<0>*)<sym> = t487;

    // 0x14207053f: add edx, 0xd4e52f7
    *(bytes<0>*)<sym> = t488;

    // 0x14207061e: mov qword ptr [r13], rsi
    *(uint64_t*)0x7fff001fee40 = v5493;

    // 0x142070622: mov qword ptr [r13 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
    *(uint64_t*)0x7fff001fee48 = v5558;

    // 0x142070626: mov qword ptr [r13 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t496;
    *(uint8_t*)0x7fff001fee76 = t497;
    *(uint8_t*)0x7fff001fee75 = t498;
    *(uint8_t*)0x7fff001fee74 = t499;
    *(uint8_t*)0x7fff001fee73 = t500;
    *(uint8_t*)0x7fff001fee72 = t501;
    *(uint8_t*)0x7fff001fee71 = t502;
    *(uint64_t*)0x7fff001fee70 = v5949;

    // 0x14207062a: mov qword ptr [r13 + 0x88], r10
    *(uint64_t*)0x7fff001feec8 = v5916;

    // 0x14207067d: mov qword ptr [r13 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v6072;

    // 0x1420706ad: cmp r14, rbx
    *(bytes<0>*)<sym> = 0xfffffff89e5c7720;

    // 0x1420706bd: cmp r14, r8
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1420706f9: mov qword ptr [r13 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t503;
    *(uint8_t*)0x7fff001fef2e = t504;
    *(uint8_t*)0x7fff001fef2d = t505;
    *(uint8_t*)0x7fff001fef2c = t506;
    *(uint8_t*)0x7fff001fef2b = t507;
    *(uint8_t*)0x7fff001fef2a = t508;
    *(uint8_t*)0x7fff001fef29 = t509;
    *(uint64_t*)0x7fff001fef28 = v6240;

    // 0x14207071f: mov qword ptr [r13 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6283;

    // 0x142070730: cmp rdi, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v6312;

    // 0x142070759: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t510;
    *(uint8_t*)0x7fff001fef46 = t511;
    *(uint8_t*)0x7fff001fef45 = t512;
    *(uint8_t*)0x7fff001fef44 = t513;
    *(uint8_t*)0x7fff001fef43 = t514;
    *(uint8_t*)0x7fff001fef42 = t515;
    *(uint8_t*)0x7fff001fef41 = t516;
    *(uint64_t*)0x7fff001fef40 = v6367;

    // 0x142070771: mov qword ptr [r13 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t517;
    *(uint8_t*)0x7fff001fef96 = t518;
    *(uint8_t*)0x7fff001fef95 = t519;
    *(uint8_t*)0x7fff001fef94 = t520;
    *(uint8_t*)0x7fff001fef93 = t521;
    *(uint8_t*)0x7fff001fef92 = t522;
    *(uint8_t*)0x7fff001fef91 = t523;
    *(uint64_t*)0x7fff001fef90 = v6400;

    // 0x1420707b1: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t524;
    *(uint8_t*)0x7fff001fef9e = t525;
    *(uint8_t*)0x7fff001fef9d = t526;
    *(uint8_t*)0x7fff001fef9c = t527;
    *(uint8_t*)0x7fff001fef9b = t528;
    *(uint8_t*)0x7fff001fef9a = t529;
    *(uint8_t*)0x7fff001fef99 = t530;
    *(uint64_t*)0x7fff001fef98 = v6462;

    // 0x1420707cd: mov qword ptr [r13 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t531;
    *(uint8_t*)0x7fff001fefb6 = t532;
    *(uint8_t*)0x7fff001fefb5 = t533;
    *(uint8_t*)0x7fff001fefb4 = t534;
    *(uint8_t*)0x7fff001fefb3 = t535;
    *(uint8_t*)0x7fff001fefb2 = t536;
    *(uint8_t*)0x7fff001fefb1 = t537;
    *(uint64_t*)0x7fff001fefb0 = v6497;

    // 0x1420707e6: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6526;

    // 0x140f42be0: push rbp
    *(uint8_t*)0x7fff001fee37 = t538;
    *(uint8_t*)0x7fff001fee36 = t539;
    *(uint8_t*)0x7fff001fee35 = t540;
    *(uint8_t*)0x7fff001fee34 = t541;
    *(uint8_t*)0x7fff001fee33 = t542;
    *(uint8_t*)0x7fff001fee32 = t543;
    *(uint8_t*)0x7fff001fee31 = t544;
    *(uint64_t*)0x7fff001fee30 = v6615;

    // 0x140f42c1c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4b8eef5ca3abb3a0;

    // 0x140f42c23: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6674;

    // 0x140f42c34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9260a8fa0d19e83c;

    // 0x140f42c3b: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6704;

    // 0x140f42c49: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9260a8fa0d19e83b;

    // 0x140f42c4c: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6646;

    // 0x140f42c81: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v6751;

    // 0x140f42c8b: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v6757;

    // 0x140f42ca2: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6642;

    // 0x140f42cce: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6901;

    // 0x140f42d0e: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6954;

    // 0x140f42d59: cmp r15d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42d62: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42d9e: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42da5: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42dbc: test r10d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42dca: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f42df7: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v7308;

    // 0x140f42dfe: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0x8b;
    *(uint8_t*)0x7fff001fece6 = 0xd4;
    *(uint8_t*)0x7fff001fece5 = 0xaf;
    *(uint8_t*)0x7fff001fece4 = 0xf8;
    *(uint8_t*)0x7fff001fece3 = 0x8;
    *(uint8_t*)0x7fff001fece2 = 0x95;
    *(uint8_t*)0x7fff001fece1 = 0x9d;
    *(uint64_t*)0x7fff001fece0 = v7326;

    // 0x140f42e09: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t545;
    *(uint8_t*)0x7fff001fed3e = t546;
    *(uint8_t*)0x7fff001fed3d = t547;
    *(uint8_t*)0x7fff001fed3c = t548;
    *(uint8_t*)0x7fff001fed3b = t549;
    *(uint8_t*)0x7fff001fed3a = t550;
    *(uint8_t*)0x7fff001fed39 = t551;
    *(uint64_t*)0x7fff001fed38 = v7339;

    // 0x140f42e14: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t552;
    *(uint8_t*)0x7fff001fed36 = t553;
    *(uint8_t*)0x7fff001fed35 = t554;
    *(uint8_t*)0x7fff001fed34 = t555;
    *(uint8_t*)0x7fff001fed33 = t556;
    *(uint8_t*)0x7fff001fed32 = t557;
    *(uint8_t*)0x7fff001fed31 = t558;
    *(uint64_t*)0x7fff001fed30 = v7352;

    // 0x140f42e1f: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v7365;

    // 0x140f42e2a: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t559;
    *(uint8_t*)0x7fff001fedb6 = t560;
    *(uint8_t*)0x7fff001fedb5 = t561;
    *(uint8_t*)0x7fff001fedb4 = t562;
    *(uint8_t*)0x7fff001fedb3 = t563;
    *(uint8_t*)0x7fff001fedb2 = t564;
    *(uint8_t*)0x7fff001fedb1 = t565;
    *(uint64_t*)0x7fff001fedb0 = v7378;

    // 0x140f42e35: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7391;

    // 0x140f42e43: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t566;
    *(uint8_t*)0x7fff001fecf6 = t567;
    *(uint8_t*)0x7fff001fecf5 = t568;
    *(uint8_t*)0x7fff001fecf4 = t569;
    *(uint8_t*)0x7fff001fecf3 = t570;
    *(uint8_t*)0x7fff001fecf2 = t571;
    *(uint8_t*)0x7fff001fecf1 = t572;
    *(uint64_t*)0x7fff001fecf0 = v7404;

    // 0x140f42e51: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t573;
    *(uint8_t*)0x7fff001fecae = t574;
    *(uint8_t*)0x7fff001fecad = t575;
    *(uint8_t*)0x7fff001fecac = t576;
    *(uint8_t*)0x7fff001fecab = t577;
    *(uint8_t*)0x7fff001fecaa = t578;
    *(uint8_t*)0x7fff001feca9 = t579;
    *(uint64_t*)0x7fff001feca8 = v7417;

    // 0x140f42e5f: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t580;
    *(uint8_t*)0x7fff001fec9e = t581;
    *(uint8_t*)0x7fff001fec9d = t582;
    *(uint8_t*)0x7fff001fec9c = t583;
    *(uint8_t*)0x7fff001fec9b = t584;
    *(uint8_t*)0x7fff001fec9a = t585;
    *(uint8_t*)0x7fff001fec99 = t586;
    *(uint64_t*)0x7fff001fec98 = v7430;

    // 0x140f42e6d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t587;
    *(uint8_t*)0x7fff001fecee = t588;
    *(uint8_t*)0x7fff001feced = t589;
    *(uint8_t*)0x7fff001fecec = t590;
    *(uint8_t*)0x7fff001feceb = t591;
    *(uint8_t*)0x7fff001fecea = t592;
    *(uint8_t*)0x7fff001fece9 = t593;
    *(uint64_t*)0x7fff001fece8 = v7443;

    // 0x140f42e7b: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t594;
    *(uint8_t*)0x7fff001fed16 = t595;
    *(uint8_t*)0x7fff001fed15 = t596;
    *(uint8_t*)0x7fff001fed14 = t597;
    *(uint8_t*)0x7fff001fed13 = t598;
    *(uint8_t*)0x7fff001fed12 = t599;
    *(uint8_t*)0x7fff001fed11 = t600;
    *(uint64_t*)0x7fff001fed10 = v7456;

    // 0x140f42e89: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = t601;
    *(uint8_t*)0x7fff001fec8e = t602;
    *(uint8_t*)0x7fff001fec8d = t603;
    *(uint8_t*)0x7fff001fec8c = t604;
    *(uint8_t*)0x7fff001fec8b = t605;
    *(uint8_t*)0x7fff001fec8a = t606;
    *(uint8_t*)0x7fff001fec89 = t607;
    *(uint64_t*)0x7fff001fec88 = v7469;

    // 0x140f42e90: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v7103;

    // 0x140f42eac: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7497;

    // 0x140f42eba: mov qword ptr [rax + rsi], r10
    *(uint64_t*)0x7fff001fedf8 = v7308;

    // 0x140f42ecf: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v7527;

    // 0x140f42eed: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7557;

    // 0x140f42f20: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x8f;
    *(uint8_t*)0x7fff001feca6 = 0xdf;
    *(uint8_t*)0x7fff001feca5 = 0xd8;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0xd2;
    *(uint8_t*)0x7fff001feca2 = 0x39;
    *(uint8_t*)0x7fff001feca1 = 0x37;
    *(uint64_t*)0x7fff001feca0 = v7627;

    // 0x140f42f5f: cmp rdx, 0x70
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x140f42f7f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xc070cb01bcf092fc;

    // 0x140f42fcb: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v7830;

    // 0x140f43028: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x140f43039: mov qword ptr [rbp - 0xe0], r14
    *(uint64_t*)0x7fff001fed50 = v7963;

    // 0x140f4304d: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v7993;

    // 0x140f43060: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x140f4307b: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v8061;

    // 0x140f4308f: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v7672;

    // 0x140f43093: cmp rcx, r12
    *(bytes<0>*)<sym> = 0xb8;

    // 0x140f430ae: mov qword ptr [rdx + rax], r10
    *(uint64_t*)0x7fff001fedf8 = v8118;

    // 0x140f430ca: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v8159;

    // 0x140f430db: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xc0;

    // 0x140f430f9: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8227;

    // 0x140f4310c: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v7685;

    // 0x140f43113: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x140f43116: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v8029;

    // 0x140f4312f: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v7745;

    // 0x140f4313f: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x140f4314e: mov qword ptr [r8 + rdx], r13
    *(uint64_t*)0x7fff001ff070 = v7915;

    // 0x140f431bc: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x68;

    // 0x140f431d2: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f431e6: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v8551;

    // 0x140f431f8: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8566;

    // 0x140f4320a: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v8581;

    // 0x140f4321c: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v8596;

    // 0x140f43227: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8609;

    // 0x140f43266: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v8676;

    // 0x140f4329e: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v8744;

    // 0x140f432ad: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8771;

    // 0x140f432c8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x44;
    *(uint8_t*)0x7fff001fed4a = 0x59;
    *(uint8_t*)0x7fff001fed49 = 0x74;
    *(uint64_t*)0x7fff001fed48 = v8794;

    // 0x140f432fb: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8624;

    // 0x140f43308: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f43314: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x4459741e;

    // 0x140f4332b: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xe;
    *(uint8_t*)0x7fff001fed52 = 0x89;
    *(uint8_t*)0x7fff001fed51 = 0xa;
    *(uint64_t*)0x7fff001fed50 = v8942;

    // 0x140f43346: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xf75f7ffc;

    // 0x140f43374: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f43382: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f43392: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9086;

    // 0x140f43399: cmp r10d, 0x772e2870
    *(bytes<0>*)<sym> = 0x8e890a2a;

    // 0x140f433a4: cmp r11d, 0x7176f5d6
    *(bytes<0>*)<sym> = 0x8e890a2a;

    // 0x140f433be: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x73efefc0;

    // 0x140f433cc: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x73efefc0;

    // 0x140f43413: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0x30;
    *(uint8_t*)0x7fff001fecbe = 0x60;
    *(uint8_t*)0x7fff001fecbd = 0x77;
    *(uint8_t*)0x7fff001fecbc = 0xda;
    *(uint8_t*)0x7fff001fecbb = 0xd6;
    *(uint8_t*)0x7fff001fecba = 0x48;
    *(uint8_t*)0x7fff001fecb9 = 0xdc;
    *(uint64_t*)0x7fff001fecb8 = v9258;

    // 0x140f43428: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9291;

    // 0x140f43447: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xd8;

    // 0x140f43483: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v9350;

    // 0x140f434a1: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v9422;

    // 0x140f434b9: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v9457;

    // 0x140f434c0: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xf001ff000;

    // 0x140f434ee: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v9495;

    // 0x140f43523: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v9437;

    // 0x140f4356a: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v9668;

    // 0x140f4364f: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v9943;

    // 0x140f43661: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9976;

    // 0x140f4366d: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v9993;

    // 0x140f436bc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xba113ed8c75566ed;

    // 0x140f436cd: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10110;

    // 0x140f436de: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0xf5;
    *(uint8_t*)0x7fff001fed0e = 0x4c;
    *(uint8_t*)0x7fff001fed0d = 0x93;
    *(uint8_t*)0x7fff001fed0c = 0x5d;
    *(uint8_t*)0x7fff001fed0b = 0x73;
    *(uint8_t*)0x7fff001fed0a = 0x61;
    *(uint8_t*)0x7fff001fed09 = 0x8b;
    *(uint64_t*)0x7fff001fed08 = v10127;

    // 0x140f43726: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10206;

    // 0x140f43787: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f437c1: cmp qword ptr [rbp - 0x50], rdi
    *(bytes<0>*)<sym> = v10206;

    // 0x140f437c8: cmp r15, rdi
    *(bytes<0>*)<sym> = v10259;

    // 0x140f437e6: cmp r8, r12
    *(bytes<0>*)<sym> = v10314;

    // 0x140f43800: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fedf8 = v10520;

    // 0x140f43814: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x51;
    *(uint8_t*)0x7fff001fed6e = 0x5a;
    *(uint8_t*)0x7fff001fed6d = 0x8;
    *(uint8_t*)0x7fff001fed6c = 0xd0;
    *(uint8_t*)0x7fff001fed6b = 0x96;
    *(uint8_t*)0x7fff001fed6a = 0x27;
    *(uint8_t*)0x7fff001fed69 = 0xa3;
    *(uint64_t*)0x7fff001fed68 = v10556;

    // 0x140f4395e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10929;

    // 0x140f43976: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10950;

    // 0x140f439b1: mov qword ptr [r8 + rcx], rbx
    *(uint8_t*)0x7fff001fedff = 0x44;
    *(uint8_t*)0x7fff001fedfe = 0x18;
    *(uint8_t*)0x7fff001fedfd = 0xa6;
    *(uint8_t*)0x7fff001fedfc = 0x3a;
    *(uint8_t*)0x7fff001fedfb = 0xf5;
    *(uint8_t*)0x7fff001fedfa = 0x16;
    *(uint8_t*)0x7fff001fedf9 = 0x9c;
    *(uint64_t*)0x7fff001fedf8 = v10642;

    // 0x140f439cc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x941114d81b748ea3;

    // 0x140f43ad1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v11337;

    // 0x140f43aed: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v11373;

    // 0x140f43b02: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11399;

    // 0x140f43b3f: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x8b;
    *(uint8_t*)0x7fff001fedde = 0xd4;
    *(uint8_t*)0x7fff001feddd = 0xaf;
    *(uint8_t*)0x7fff001feddc = 0xf8;
    *(uint8_t*)0x7fff001feddb = 0x8;
    *(uint8_t*)0x7fff001fedda = 0x95;
    *(uint8_t*)0x7fff001fedd9 = 0x9d;
    *(uint64_t*)0x7fff001fedd8 = v11479;

    // 0x140f43bf0: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t608;
    *(uint8_t*)0x7fff001fed86 = t609;
    *(uint8_t*)0x7fff001fed85 = t610;
    *(uint8_t*)0x7fff001fed84 = t611;
    *(uint8_t*)0x7fff001fed83 = t612;
    *(uint8_t*)0x7fff001fed82 = t613;
    *(uint8_t*)0x7fff001fed81 = t614;
    *(uint64_t*)0x7fff001fed80 = v11679;

    // 0x140f43c0e: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t615;
    *(uint8_t*)0x7fff001fed8e = t616;
    *(uint8_t*)0x7fff001fed8d = t617;
    *(uint8_t*)0x7fff001fed8c = t618;
    *(uint8_t*)0x7fff001fed8b = t619;
    *(uint8_t*)0x7fff001fed8a = t620;
    *(uint8_t*)0x7fff001fed89 = t621;
    *(uint64_t*)0x7fff001fed88 = v11719;

    // 0x140f43c19: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v11737;

    // 0x140f43c3b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11781;

    // 0x140f43c8b: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t622;
    *(uint8_t*)0x7fff001fed96 = t623;
    *(uint8_t*)0x7fff001fed95 = t624;
    *(uint8_t*)0x7fff001fed94 = t625;
    *(uint8_t*)0x7fff001fed93 = t626;
    *(uint8_t*)0x7fff001fed92 = t627;
    *(uint8_t*)0x7fff001fed91 = t628;
    *(uint64_t*)0x7fff001fed90 = v11876;

    // 0x140f43ca3: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v11900;

    // 0x140f43cd6: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t629;
    *(uint8_t*)0x7fff001fed7e = t630;
    *(uint8_t*)0x7fff001fed7d = t631;
    *(uint8_t*)0x7fff001fed7c = t632;
    *(uint8_t*)0x7fff001fed7b = t633;
    *(uint8_t*)0x7fff001fed7a = t634;
    *(uint8_t*)0x7fff001fed79 = t635;
    *(uint64_t*)0x7fff001fed78 = v11971;

    // 0x140f43e40: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t636;
    *(uint8_t*)0x7fff001fed9e = t637;
    *(uint8_t*)0x7fff001fed9d = t638;
    *(uint8_t*)0x7fff001fed9c = t639;
    *(uint8_t*)0x7fff001fed9b = t640;
    *(uint8_t*)0x7fff001fed9a = t641;
    *(uint8_t*)0x7fff001fed99 = t642;
    *(uint64_t*)0x7fff001fed98 = v12388;

    // 0x140f43e9b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v12524;

    // 0x140f43f80: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t643;
    *(uint8_t*)0x7fff001fed3e = t644;
    *(uint8_t*)0x7fff001fed3d = t645;
    *(uint8_t*)0x7fff001fed3c = t646;
    *(uint8_t*)0x7fff001fed3b = t647;
    *(uint8_t*)0x7fff001fed3a = t648;
    *(uint8_t*)0x7fff001fed39 = t649;
    *(uint64_t*)0x7fff001fed38 = v12791;

    // 0x140f43f98: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v12607;

    // 0x140f43fa9: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v12841;

    // 0x140f43fcd: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12313;

    // 0x140f43fd4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12912;

    // 0x140f43fe5: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t650;
    *(uint8_t*)0x7fff001feda6 = t651;
    *(uint8_t*)0x7fff001feda5 = t652;
    *(uint8_t*)0x7fff001feda4 = t653;
    *(uint8_t*)0x7fff001feda3 = t654;
    *(uint8_t*)0x7fff001feda2 = t655;
    *(uint8_t*)0x7fff001feda1 = t656;
    *(uint64_t*)0x7fff001feda0 = v12942;

    // 0x140f4400f: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12996;

    // 0x140f44019: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13020;

    // 0x140f44050: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v12337;

    // 0x140f4405d: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v13102;

    // 0x140f440ad: or eax, edx
    *(bytes<0>*)<sym> = t657;

    // 0x140f440af: lea ecx, [rsi + rdx]
    *(bytes<0>*)<sym> = t657;

    // 0x140f440c7: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13214;

    // 0x140f440e0: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t658;
    *(uint8_t*)0x7fff001fedd6 = t659;
    *(uint8_t*)0x7fff001fedd5 = t660;
    *(uint8_t*)0x7fff001fedd4 = t661;
    *(uint8_t*)0x7fff001fedd3 = t662;
    *(uint8_t*)0x7fff001fedd2 = t663;
    *(uint8_t*)0x7fff001fedd1 = t664;
    *(uint64_t*)0x7fff001fedd0 = v13237;

    // 0x140f440fb: and ebx, edx
    *(bytes<0>*)<sym> = t665;

    // 0x140f4411f: lea r8d, [rdx + r13]
    *(bytes<0>*)<sym> = t666;

    // 0x140f44123: or r13d, edx
    *(bytes<0>*)<sym> = t666;

    // 0x140f44128: cmp eax, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x140f44130: cmp ecx, ebx
    *(bytes<0>*)<sym> = t667;

    // 0x140f44135: add r8d, esi
    *(bytes<0>*)<sym> = t668;

    // 0x140f4413b: and ebx, r14d
    *(bytes<0>*)<sym> = t669;

    // 0x140f4413e: sub r8d, r13d
    *(bytes<0>*)<sym> = t670;

    // 0x140f44141: sub r8d, eax
    *(bytes<0>*)<sym> = t671;

    // 0x140f44144: and r14d, r8d
    *(bytes<0>*)<sym> = t672;

    // 0x140f4415f: cmp r12d, ebx
    *(bytes<0>*)<sym> = t673;

    // 0x140f44166: add edx, esi
    *(bytes<0>*)<sym> = t674;

    // 0x140f44168: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t675;

    // 0x140f44177: cmp r14d, ebx
    *(bytes<0>*)<sym> = t676;

    // 0x140f4417d: add r13d, eax
    *(bytes<0>*)<sym> = t677;

    // 0x140f44180: neg r13d
    *(bytes<0>*)<sym> = t678;

    // 0x140f44183: test r13d, 0x7fffffff
    *(bytes<0>*)<sym> = t679;

    // 0x140f4419d: movzx eax, dil
    *(bytes<0>*)<sym> = t680;
    *(bytes<0>*)<sym> = t681;

    // 0x140f44323: mov qword ptr [rsi], r14
    *(uint64_t*)0x7fff001fee40 = v14005;

    // 0x140f4432d: mov qword ptr [rsi + 8], r12
    *(uint8_t*)0x7fff001fee4f = t682;
    *(uint8_t*)0x7fff001fee4e = t683;
    *(uint8_t*)0x7fff001fee4d = t684;
    *(uint8_t*)0x7fff001fee4c = t685;
    *(uint8_t*)0x7fff001fee4b = t686;
    *(uint8_t*)0x7fff001fee4a = t687;
    *(uint8_t*)0x7fff001fee49 = t688;
    *(uint64_t*)0x7fff001fee48 = v14018;

    // 0x140f44338: mov qword ptr [rsi + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t689;
    *(uint8_t*)0x7fff001fee76 = t690;
    *(uint8_t*)0x7fff001fee75 = t691;
    *(uint8_t*)0x7fff001fee74 = t692;
    *(uint8_t*)0x7fff001fee73 = t693;
    *(uint8_t*)0x7fff001fee72 = t694;
    *(uint8_t*)0x7fff001fee71 = t695;
    *(uint64_t*)0x7fff001fee70 = v14031;

    // 0x140f44343: mov qword ptr [rsi + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v14044;

    // 0x140f4434b: mov qword ptr [rsi + 0x50], r12
    *(uint64_t*)0x7fff001fee90 = v14057;

    // 0x140f44356: mov qword ptr [rsi + 0x88], r12
    *(uint64_t*)0x7fff001feec8 = v14070;

    // 0x140f4435d: mov qword ptr [rsi + 0xa8], r15
    *(uint64_t*)0x7fff001feee8 = v13163;

    // 0x140f44364: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v13718;

    // 0x140f4436b: mov qword ptr [rsi + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v13910;

    // 0x140f44372: mov qword ptr [rsi + 0xf8], rdi
    *(uint64_t*)0x7fff001fef38 = v13944;

    // 0x140f44379: mov qword ptr [rsi + 0x120], r8
    *(uint64_t*)0x7fff001fef60 = v13970;

    // 0x140f44398: movzx eax, al
    *(bytes<0>*)<sym> = t703;
    *(bytes<0>*)<sym> = t704;

    // 0x140f443c7: mov qword ptr [rsi + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t705;
    *(uint8_t*)0x7fff001fef6e = t706;
    *(uint8_t*)0x7fff001fef6d = t707;
    *(uint8_t*)0x7fff001fef6c = t708;
    *(uint8_t*)0x7fff001fef6b = t709;
    *(uint8_t*)0x7fff001fef6a = t710;
    *(uint8_t*)0x7fff001fef69 = t711;
    *(uint64_t*)0x7fff001fef68 = v14205;

    // 0x140f443e6: mov qword ptr [rsi + 0x150], rax
    *(uint64_t*)0x7fff001fef90 = v14240;

    // 0x140f44405: mov qword ptr [rsi + 0x158], rax
    *(uint64_t*)0x7fff001fef98 = v14275;

    // 0x140f44459: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t712;
    *(uint8_t*)0x7fff001fefb6 = t713;
    *(uint8_t*)0x7fff001fefb5 = t714;
    *(uint8_t*)0x7fff001fefb4 = t715;
    *(uint8_t*)0x7fff001fefb3 = t716;
    *(uint8_t*)0x7fff001fefb2 = t717;
    *(uint8_t*)0x7fff001fefb1 = t718;
    *(uint64_t*)0x7fff001fefb0 = v14379;

    // 0x140f444ae: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14474;

    // 0x140f444d0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14504;

    // 0x140f444ec: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v14535;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v14748;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint8_t*)0x7fff001ff0c0 = 0x0;
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint128_t*)0x7fff001ff0b8 = 0x0;
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t719;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff0a7 = v2644;
    *(uint8_t*)0x7fff001ff0a6 = v2645;
    *(uint8_t*)0x7fff001ff0a5 = v2646;
    *(uint8_t*)0x7fff001ff0a4 = v2647;
    *(uint8_t*)0x7fff001ff0a3 = v2648;
    *(uint8_t*)0x7fff001ff0a2 = v2649;
    *(uint8_t*)0x7fff001ff0a1 = v2650;
    *(uint8_t*)0x7fff001ff0a0 = v2651;
    *(uint8_t*)0x7fff001ff09f = v14388;
    *(uint8_t*)0x7fff001ff09e = v14389;
    *(uint8_t*)0x7fff001ff09d = v14390;
    *(uint8_t*)0x7fff001ff09c = v14391;
    *(uint8_t*)0x7fff001ff09b = v14392;
    *(uint8_t*)0x7fff001ff09a = v14393;
    *(uint8_t*)0x7fff001ff099 = v14394;
    *(uint128_t*)0x7fff001ff098 = v14834;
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
    *(uint8_t*)0x7fff001ff087 = 0x0;
    *(uint8_t*)0x7fff001ff086 = 0x0;
    *(uint8_t*)0x7fff001ff085 = 0x0;
    *(uint8_t*)0x7fff001ff084 = 0x0;
    *(uint8_t*)0x7fff001ff083 = 0x0;
    *(uint8_t*)0x7fff001ff082 = 0x0;
    *(uint8_t*)0x7fff001ff081 = 0x0;
    *(uint8_t*)0x7fff001ff080 = 0x0;
    *(uint8_t*)0x7fff001ff07f = 0x0;
    *(uint8_t*)0x7fff001ff07e = 0x0;
    *(uint8_t*)0x7fff001ff07d = 0x0;
    *(uint8_t*)0x7fff001ff07c = 0x0;
    *(uint8_t*)0x7fff001ff07b = 0x0;
    *(uint8_t*)0x7fff001ff07a = 0x0;
    *(uint8_t*)0x7fff001ff079 = 0x0;
    *(uint128_t*)0x7fff001ff078 = 0x0;
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint128_t*)0x7fff001ff068 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t720;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v14214;
    *(uint8_t*)0x7fff001ff056 = v14215;
    *(uint8_t*)0x7fff001ff055 = v14216;
    *(uint8_t*)0x7fff001ff054 = v14217;
    *(uint8_t*)0x7fff001ff053 = v14218;
    *(uint8_t*)0x7fff001ff052 = v14219;
    *(uint8_t*)0x7fff001ff051 = v14220;
    *(uint8_t*)0x7fff001ff050 = v14221;
    *(uint8_t*)0x7fff001ff04f = v14128;
    *(uint8_t*)0x7fff001ff04e = v14129;
    *(uint8_t*)0x7fff001ff04d = v14130;
    *(uint8_t*)0x7fff001ff04c = v14131;
    *(uint8_t*)0x7fff001ff04b = v14132;
    *(uint8_t*)0x7fff001ff04a = v14133;
    *(uint8_t*)0x7fff001ff049 = v14134;
    *(uint128_t*)0x7fff001ff048 = v14985;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t721;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2494;
    *(uint8_t*)0x7fff001ff036 = v2495;
    *(uint8_t*)0x7fff001ff035 = v2496;
    *(uint8_t*)0x7fff001ff034 = v2497;
    *(uint8_t*)0x7fff001ff033 = v2498;
    *(uint8_t*)0x7fff001ff032 = v2499;
    *(uint8_t*)0x7fff001ff031 = v2500;
    *(uint8_t*)0x7fff001ff030 = v2501;
    *(uint8_t*)0x7fff001ff02f = v6376;
    *(uint8_t*)0x7fff001ff02e = v6377;
    *(uint8_t*)0x7fff001ff02d = v6378;
    *(uint8_t*)0x7fff001ff02c = v6379;
    *(uint8_t*)0x7fff001ff02b = v6380;
    *(uint8_t*)0x7fff001ff02a = v6381;
    *(uint8_t*)0x7fff001ff029 = v6382;
    *(uint128_t*)0x7fff001ff028 = v15046;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t722;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v14095;
    *(uint8_t*)0x7fff001ff016 = v14096;
    *(uint8_t*)0x7fff001ff015 = v14097;
    *(uint8_t*)0x7fff001ff014 = v14098;
    *(uint8_t*)0x7fff001ff013 = v14099;
    *(uint8_t*)0x7fff001ff012 = v14100;
    *(uint8_t*)0x7fff001ff011 = v14101;
    *(uint8_t*)0x7fff001ff00f = v2431;
    *(uint8_t*)0x7fff001ff00e = v2432;
    *(uint8_t*)0x7fff001ff00d = v2433;
    *(uint8_t*)0x7fff001ff00c = v2434;
    *(uint8_t*)0x7fff001ff00b = v2435;
    *(uint8_t*)0x7fff001ff00a = v2436;
    *(uint8_t*)0x7fff001ff009 = v2437;
    *(uint128_t*)0x7fff001ff008 = v15107;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint128_t*)0x7fff001fefe8 = 0x140003dc3;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x7f;
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x1f;
    *(uint8_t*)0x7fff001fefd1 = 0xf0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x7fff001ff0000000000000000000;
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
    *(uint128_t*)0x7fff001fefb8 = 0x2;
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
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t723;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef67 = v2143;
    *(uint8_t*)0x7fff001fef66 = v2144;
    *(uint8_t*)0x7fff001fef65 = v2145;
    *(uint8_t*)0x7fff001fef64 = v2146;
    *(uint8_t*)0x7fff001fef63 = v2147;
    *(uint8_t*)0x7fff001fef62 = v2148;
    *(uint8_t*)0x7fff001fef61 = v2149;
    *(uint8_t*)0x7fff001fef5f = v14034;
    *(uint8_t*)0x7fff001fef5e = v14035;
    *(uint8_t*)0x7fff001fef5d = v14036;
    *(uint8_t*)0x7fff001fef5c = v14037;
    *(uint8_t*)0x7fff001fef5b = v14038;
    *(uint8_t*)0x7fff001fef5a = v14039;
    *(uint8_t*)0x7fff001fef59 = v14040;
    *(uint128_t*)0x7fff001fef58 = v15438;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t724;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v14021;
    *(uint8_t*)0x7fff001fef36 = v14022;
    *(uint8_t*)0x7fff001fef35 = v14023;
    *(uint8_t*)0x7fff001fef34 = v14024;
    *(uint8_t*)0x7fff001fef33 = v14025;
    *(uint8_t*)0x7fff001fef32 = v14026;
    *(uint8_t*)0x7fff001fef31 = v14027;
    *(uint8_t*)0x7fff001fef2f = v14008;
    *(uint8_t*)0x7fff001fef2e = v14009;
    *(uint8_t*)0x7fff001fef2d = v14010;
    *(uint8_t*)0x7fff001fef2c = v14011;
    *(uint8_t*)0x7fff001fef2b = v14012;
    *(uint8_t*)0x7fff001fef2a = v14013;
    *(uint8_t*)0x7fff001fef29 = v14014;
    *(uint128_t*)0x7fff001fef28 = v15529;

    // 0x1401dd3f4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fef28 = v15584;

    // 0x1401dd405: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff0cf = 0xcb;
    *(uint8_t*)0x7fff001ff0ce = 0x88;
    *(uint8_t*)0x7fff001ff0cd = 0xc5;
    *(uint8_t*)0x7fff001ff0cc = 0xcc;
    *(uint8_t*)0x7fff001ff0cb = 0x7b;
    *(uint8_t*)0x7fff001ff0ca = 0x40;
    *(uint8_t*)0x7fff001ff0c9 = 0x25;
    *(uint64_t*)0x7fff001ff0c8 = v15605;

    // 0x14189347e: push rbp
    *(uint8_t*)0x7fff001fef17 = t725;
    *(uint8_t*)0x7fff001fef16 = t726;
    *(uint8_t*)0x7fff001fef15 = t727;
    *(uint8_t*)0x7fff001fef14 = t728;
    *(uint8_t*)0x7fff001fef13 = t729;
    *(uint8_t*)0x7fff001fef12 = t730;
    *(uint8_t*)0x7fff001fef11 = t731;
    *(uint64_t*)0x7fff001fef10 = v14744;

    // 0x141893491: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x3d;
    *(uint64_t*)0x7fff001fee80 = v15666;

    // 0x1418934a0: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint64_t*)0x7fff001fee98 = v15679;

    // 0x1418934b6: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd99a12b351380b6f;

    // 0x1418934b9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fef0e = 0x1;

    // 0x1418934c9: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd99a12b351380b70;

    // 0x1418934d2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001feef8 = v15725;

    // 0x1418934eb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001feee8 = v15751;

    // 0x1418934f9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fef00 = v15773;

    // 0x14189351b: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001feef0 = v15816;

    // 0x141893542: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x12bca07c4f970f2c;

    // 0x1418935fe: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001feed0 = v15882;

    // 0x141893672: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc8e9d4fa5bebecbb;

    // 0x141893680: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v16238;

    // 0x1418936cf: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x7f;
    *(uint8_t*)0x7fff001fee94 = 0xff;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x1f;
    *(uint8_t*)0x7fff001fee91 = 0xef;
    *(uint64_t*)0x7fff001fee90 = v15561;

    // 0x1418936fe: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fee0f = t732;
    *(uint8_t*)0x7fff001fee0e = t733;
    *(uint8_t*)0x7fff001fee0d = t734;
    *(uint8_t*)0x7fff001fee0c = t735;
    *(uint8_t*)0x7fff001fee0b = t736;
    *(uint8_t*)0x7fff001fee0a = t737;
    *(uint8_t*)0x7fff001fee09 = t738;
    *(uint64_t*)0x7fff001fee08 = v16380;

    // 0x141893744: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fee17 = t739;
    *(uint8_t*)0x7fff001fee16 = t740;
    *(uint8_t*)0x7fff001fee15 = t741;
    *(uint8_t*)0x7fff001fee14 = t742;
    *(uint8_t*)0x7fff001fee13 = t743;
    *(uint8_t*)0x7fff001fee12 = t744;
    *(uint8_t*)0x7fff001fee11 = t745;
    *(uint64_t*)0x7fff001fee10 = v16460;

    // 0x141893758: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fee37 = t746;
    *(uint8_t*)0x7fff001fee36 = t747;
    *(uint8_t*)0x7fff001fee35 = t748;
    *(uint8_t*)0x7fff001fee34 = t749;
    *(uint8_t*)0x7fff001fee33 = t750;
    *(uint8_t*)0x7fff001fee32 = t751;
    *(uint8_t*)0x7fff001fee31 = t752;
    *(uint64_t*)0x7fff001fee30 = v16256;

    // 0x14189378e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fee1f = t753;
    *(uint8_t*)0x7fff001fee1e = t754;
    *(uint8_t*)0x7fff001fee1d = t755;
    *(uint8_t*)0x7fff001fee1c = t756;
    *(uint8_t*)0x7fff001fee1b = t757;
    *(uint8_t*)0x7fff001fee1a = t758;
    *(uint8_t*)0x7fff001fee19 = t759;
    *(uint64_t*)0x7fff001fee18 = v16551;

    // 0x14189379e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint64_t*)0x7fff001fee68 = v16575;

    // 0x141893804: and esi, edx
    *(bytes<0>*)<sym> = t760;

    // 0x141893809: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001feedf = t761;
    *(uint8_t*)0x7fff001feede = t762;
    *(uint8_t*)0x7fff001feedd = t763;
    *(uint8_t*)0x7fff001feedc = t764;
    *(uint8_t*)0x7fff001feedb = t765;
    *(uint8_t*)0x7fff001feeda = t766;
    *(uint8_t*)0x7fff001feed9 = t767;
    *(uint64_t*)0x7fff001feed8 = v16715;

    // 0x141893817: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feebf = t768;
    *(uint8_t*)0x7fff001feebe = t769;
    *(uint8_t*)0x7fff001feebd = t770;
    *(uint8_t*)0x7fff001feebc = t771;
    *(uint8_t*)0x7fff001feebb = t772;
    *(uint8_t*)0x7fff001feeba = t773;
    *(uint8_t*)0x7fff001feeb9 = t774;
    *(uint64_t*)0x7fff001feeb8 = v16739;

    // 0x14189385f: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fee77 = t775;
    *(uint8_t*)0x7fff001fee76 = t776;
    *(uint8_t*)0x7fff001fee75 = t777;
    *(uint8_t*)0x7fff001fee74 = t778;
    *(uint8_t*)0x7fff001fee73 = t779;
    *(uint8_t*)0x7fff001fee72 = t780;
    *(uint8_t*)0x7fff001fee71 = t781;
    *(uint64_t*)0x7fff001fee70 = v16823;

    // 0x141893873: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001feea7 = 0xae;
    *(uint8_t*)0x7fff001feea6 = 0x76;
    *(uint8_t*)0x7fff001feea5 = 0x7;
    *(uint8_t*)0x7fff001feea4 = 0xbe;
    *(uint8_t*)0x7fff001feea3 = 0xe9;
    *(uint8_t*)0x7fff001feea2 = 0x3d;
    *(uint8_t*)0x7fff001feea1 = 0xac;
    *(uint64_t*)0x7fff001feea0 = v16844;

    // 0x14189388b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fee5f = t782;
    *(uint8_t*)0x7fff001fee5e = t783;
    *(uint8_t*)0x7fff001fee5d = t784;
    *(uint8_t*)0x7fff001fee5c = t785;
    *(uint8_t*)0x7fff001fee5b = t786;
    *(uint8_t*)0x7fff001fee5a = t787;
    *(uint8_t*)0x7fff001fee59 = t788;
    *(uint64_t*)0x7fff001fee58 = v16874;

    // 0x14189389c: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fee2f = t789;
    *(uint8_t*)0x7fff001fee2e = t790;
    *(uint8_t*)0x7fff001fee2d = t791;
    *(uint8_t*)0x7fff001fee2c = t792;
    *(uint8_t*)0x7fff001fee2b = t793;
    *(uint8_t*)0x7fff001fee2a = t794;
    *(uint8_t*)0x7fff001fee29 = t795;
    *(uint64_t*)0x7fff001fee28 = v16895;

    // 0x1418938aa: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fee27 = 0x93;
    *(uint8_t*)0x7fff001fee26 = 0x4b;
    *(uint8_t*)0x7fff001fee25 = 0x9d;
    *(uint8_t*)0x7fff001fee24 = 0xa0;
    *(uint8_t*)0x7fff001fee23 = 0xd1;
    *(uint8_t*)0x7fff001fee22 = 0xd8;
    *(uint8_t*)0x7fff001fee21 = 0xe0;
    *(uint64_t*)0x7fff001fee20 = v16914;

    // 0x1418938d0: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x12bca07c4f970f2b;

    // 0x1418938d3: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001feee7 = 0xcb;
    *(uint8_t*)0x7fff001feee6 = 0x88;
    *(uint8_t*)0x7fff001feee5 = 0xc5;
    *(uint8_t*)0x7fff001feee4 = 0xcc;
    *(uint8_t*)0x7fff001feee3 = 0x7b;
    *(uint8_t*)0x7fff001feee2 = 0x40;
    *(uint8_t*)0x7fff001feee1 = 0x25;
    *(uint64_t*)0x7fff001feee0 = v15692;

    // 0x1418938db: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fef07 = t796;
    *(uint8_t*)0x7fff001fef06 = t797;
    *(uint8_t*)0x7fff001fef05 = t798;
    *(uint8_t*)0x7fff001fef04 = t799;
    *(uint8_t*)0x7fff001fef03 = t800;
    *(uint8_t*)0x7fff001fef02 = t801;
    *(uint8_t*)0x7fff001fef01 = t802;
    *(uint64_t*)0x7fff001fef00 = v16969;

    // 0x1418938e3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v16982;

    // 0x1418938ff: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fee47 = t803;
    *(uint8_t*)0x7fff001fee46 = t804;
    *(uint8_t*)0x7fff001fee45 = t805;
    *(uint8_t*)0x7fff001fee44 = t806;
    *(uint8_t*)0x7fff001fee43 = t807;
    *(uint8_t*)0x7fff001fee42 = t808;
    *(uint8_t*)0x7fff001fee41 = t809;
    *(uint64_t*)0x7fff001fee40 = v16999;

    // 0x141893914: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = v17014;

    // 0x141893922: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v17027;

    // 0x141893930: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v17040;

    // 0x141893942: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001feec7 = 0x7;
    *(uint8_t*)0x7fff001feec6 = 0x4;
    *(uint8_t*)0x7fff001feec5 = 0x88;
    *(uint8_t*)0x7fff001feec4 = 0xc4;
    *(uint8_t*)0x7fff001feec3 = 0x3b;
    *(uint8_t*)0x7fff001feec2 = 0xc7;
    *(uint8_t*)0x7fff001feec1 = 0xe6;
    *(uint64_t*)0x7fff001feec0 = v17055;

    // 0x14189394a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fee3f = 0x7;
    *(uint8_t*)0x7fff001fee3e = 0x4;
    *(uint8_t*)0x7fff001fee3d = 0x88;
    *(uint8_t*)0x7fff001fee3c = 0xc4;
    *(uint8_t*)0x7fff001fee3b = 0x3b;
    *(uint8_t*)0x7fff001fee3a = 0xc7;
    *(uint8_t*)0x7fff001fee39 = 0xe6;
    *(uint64_t*)0x7fff001fee38 = v17068;

    // 0x141893951: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fef0f = 0x0;

    // 0x141893a24: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a2e: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a6b: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a77: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a89: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893a97: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893ac8: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint64_t*)0x7fff001feea8 = v17681;

    // 0x141893b39: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint64_t*)0x7fff001feef0 = v17802;

    // 0x141893c0c: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint64_t*)0x7fff001feeb0 = v18039;

    // 0x141893c49: mov qword ptr [rcx + r12], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18022;

    // 0x141893c64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa4e6b72f00ebd93b;

    // 0x141893c78: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v18159;

    // 0x141893ce0: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001feeff = t810;
    *(uint8_t*)0x7fff001feefe = t811;
    *(uint8_t*)0x7fff001feefd = t812;
    *(uint8_t*)0x7fff001feefc = t813;
    *(uint8_t*)0x7fff001feefb = t814;
    *(uint8_t*)0x7fff001feefa = t815;
    *(uint8_t*)0x7fff001feef9 = t816;
    *(uint64_t*)0x7fff001feef8 = v18301;

    // 0x141893cef: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001feedf = t817;
    *(uint8_t*)0x7fff001feede = t818;
    *(uint8_t*)0x7fff001feedd = t819;
    *(uint8_t*)0x7fff001feedc = t820;
    *(uint8_t*)0x7fff001feedb = t821;
    *(uint8_t*)0x7fff001feeda = t822;
    *(uint8_t*)0x7fff001feed9 = t823;
    *(uint64_t*)0x7fff001feed8 = v18322;

    // 0x141893d0f: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fef07 = t824;
    *(uint8_t*)0x7fff001fef06 = t825;
    *(uint8_t*)0x7fff001fef05 = t826;
    *(uint8_t*)0x7fff001fef04 = t827;
    *(uint8_t*)0x7fff001fef03 = t828;
    *(uint8_t*)0x7fff001fef02 = t829;
    *(uint8_t*)0x7fff001fef01 = t830;
    *(uint64_t*)0x7fff001fef00 = v18363;

    // 0x141893d70: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893d78: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893db1: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893dc5: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893dcf: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893ddb: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893e30: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v18806;

    // 0x141893e59: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fef07 = t831;
    *(uint8_t*)0x7fff001fef06 = t832;
    *(uint8_t*)0x7fff001fef05 = t833;
    *(uint8_t*)0x7fff001fef04 = t834;
    *(uint8_t*)0x7fff001fef03 = t835;
    *(uint8_t*)0x7fff001fef02 = t836;
    *(uint8_t*)0x7fff001fef01 = t837;
    *(uint64_t*)0x7fff001fef00 = v18885;

    // 0x141893eaa: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001feeef = 0x6c;
    *(uint8_t*)0x7fff001feeee = 0xb4;
    *(uint8_t*)0x7fff001feeed = 0x62;
    *(uint8_t*)0x7fff001feeec = 0x5f;
    *(uint8_t*)0x7fff001feeeb = 0x2e;
    *(uint8_t*)0x7fff001feeea = 0x27;
    *(uint8_t*)0x7fff001feee9 = 0x1f;
    *(uint64_t*)0x7fff001feee8 = v18976;

    // 0x141893f0f: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893f18: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0xc4381901;

    // 0x141893f45: cmp r14d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893f4f: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141893f60: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xf1f6ee78;

    // 0x141893f6b: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x71f6ee78;

    // 0x141894052: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fef2f = t838;
    *(uint8_t*)0x7fff001fef2e = t839;
    *(uint8_t*)0x7fff001fef2d = t840;
    *(uint8_t*)0x7fff001fef2c = t841;
    *(uint8_t*)0x7fff001fef2b = t842;
    *(uint8_t*)0x7fff001fef2a = t843;
    *(uint8_t*)0x7fff001fef29 = t844;
    *(uint64_t*)0x7fff001fef28 = v19590;

    // 0x14189405a: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fef37 = t845;
    *(uint8_t*)0x7fff001fef36 = t846;
    *(uint8_t*)0x7fff001fef35 = t847;
    *(uint8_t*)0x7fff001fef34 = t848;
    *(uint8_t*)0x7fff001fef33 = t849;
    *(uint8_t*)0x7fff001fef32 = t850;
    *(uint8_t*)0x7fff001fef31 = t851;
    *(uint64_t*)0x7fff001fef30 = v19603;

    // 0x14189405f: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fef5f = t852;
    *(uint8_t*)0x7fff001fef5e = t853;
    *(uint8_t*)0x7fff001fef5d = t854;
    *(uint8_t*)0x7fff001fef5c = t855;
    *(uint8_t*)0x7fff001fef5b = t856;
    *(uint8_t*)0x7fff001fef5a = t857;
    *(uint8_t*)0x7fff001fef59 = t858;
    *(uint64_t*)0x7fff001fef58 = v19037;

    // 0x141894068: mov qword ptr [r12 + 0x50], rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v19627;

    // 0x14189406d: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001ff017 = t859;
    *(uint8_t*)0x7fff001ff016 = t860;
    *(uint8_t*)0x7fff001ff015 = t861;
    *(uint8_t*)0x7fff001ff014 = t862;
    *(uint8_t*)0x7fff001ff013 = t863;
    *(uint8_t*)0x7fff001ff012 = t864;
    *(uint8_t*)0x7fff001ff011 = t865;
    *(uint64_t*)0x7fff001ff010 = v19416;

    // 0x141894075: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint64_t*)0x7fff001ff018 = v19536;

    // 0x141894085: movzx eax, dl
    *(bytes<0>*)<sym> = t866;
    *(bytes<0>*)<sym> = t867;

    // 0x141894098: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001ff02f = t868;
    *(uint8_t*)0x7fff001ff02e = t869;
    *(uint8_t*)0x7fff001ff02d = t870;
    *(uint8_t*)0x7fff001ff02c = t871;
    *(uint8_t*)0x7fff001ff02b = t872;
    *(uint8_t*)0x7fff001ff02a = t873;
    *(uint8_t*)0x7fff001ff029 = t874;
    *(uint64_t*)0x7fff001ff028 = v19702;

    // 0x1418940f8: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001ff09f = t875;
    *(uint8_t*)0x7fff001ff09e = t876;
    *(uint8_t*)0x7fff001ff09d = t877;
    *(uint8_t*)0x7fff001ff09c = t878;
    *(uint8_t*)0x7fff001ff09b = t879;
    *(uint8_t*)0x7fff001ff09a = t880;
    *(uint8_t*)0x7fff001ff099 = t881;
    *(uint64_t*)0x7fff001ff098 = v19829;

    // 0x1404450b8: call 0x14038d18e
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x1;
    *(uint8_t*)0x7fff001fef23 = 0x40;
    *(uint8_t*)0x7fff001fef22 = 0x44;
    *(uint8_t*)0x7fff001fef21 = 0x50;
    *(uint64_t*)0x7fff001fef20 = 0x1404450bd;
```
