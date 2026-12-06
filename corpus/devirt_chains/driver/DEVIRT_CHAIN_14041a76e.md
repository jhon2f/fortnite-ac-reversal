# Devirtualized pseudocode — chain driver_14041a76e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041a76e` |
| seed | `0xb8a643c78a9fbd9b` |
| insns_emulated | `4000` |
| expected_insns | `1331` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a26` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1292 |
| raw mem_writes | 6502 |
| stmts after lifting | 2738 |
| constant-only writes before fold | 1580 |
| constant-only writes after fold  | 1580 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 975 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a28
```

## CSE common sub-expressions

```
    t1 = (v3841 - v3014)
    t2 = (v3997 - v3014)
    t3 = (v3999 + v3990)
    t4 = (v4015 - v3014)
    t5 = (v4025 - v3950)
    t6 = (v4007 - v3950)
    t7 = (v4057 + v4049)
    t8 = (v3950 + v3014)
    t9 = (v3843 + v4145)
   t10 = (v4145 + v4017)
   t11 = (v4136 + v3014)
   t12 = (v4161 - v4177)
   t13 = (v4169 + v4177)
   t14 = zext<?>(v5342)
   t15 = zext<?>(v5345)
   t16 = zext<?>(v5353)
   t17 = zext<?>(v5364)
   t18 = zext<?>(v5369)
   t19 = zext<?>(v5377)
   t20 = zext<?>(v5386)
   t21 = zext<?>(v5389)
   t22 = zext<?>(v5398)
   t23 = (v5406 >> 0x1e)
   t24 = (v5415 >> 0x1d)
   t25 = zext<?>(v5424)
   t26 = concat(0x0, ((v5441 == 1) ? 0x1 : 0x0))
   t27 = concat(0x0, (((~(v5458) & ~(v5462)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5466)
   t29 = zext<?>(v5477)
   t30 = zext<?>(v5488)
   t31 = zext<?>(v5497)
   t32 = (v5498 << 0x1e)
   t33 = (v5399 | v5508)
   t34 = zext<?>(v5522)
   t35 = zext<?>(v5530)
   t36 = (v5538 >> 0x3c)
   t37 = (v5340 >> 0x3b)
   t38 = concat(extract<63:8>(v5547), (extract<7:0>(v5547) & 0x2))
   t39 = concat(extract<63:8>(v5467), ((v5566 == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, (((v5441 == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0)))
   t41 = concat(0x111e52, ((v5581 == 1) ? 0x1 : 0x0))
   t42 = concat(0x111e52, (((v5581 == 1) ? 0x1 : 0x0) | (((v5441 == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0))))
   t43 = concat(0x7fff001ff0, (((~(v5598) & ~(v5602)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v5625)
   t45 = zext<?>(v5634)
   t46 = concat(extract<63:8>(v5635), ((v5648 == 1) ? 0x1 : 0x0))
   t47 = concat(0x0, ((((~(v5458) & ~(v5462)) == 1) ? 0x1 : 0x0) & ((v5648 == 1) ? 0x1 : 0x0)))
   t48 = concat(0x0, (((((~(v5458) & ~(v5462)) == 1) ? 0x1 : 0x0) & ((v5648 == 1) ? 0x1 : 0x0)) | (((~(v5598) & ~(v5602)) == 1) ? 0x1 : 0x0)))
   t49 = concat(0x0, ((((((~(v5458) & ~(v5462)) == 1) ? 0x1 : 0x0) & ((v5648 == 1) ? 0x1 : 0x0)) | (((~(v5598) & ~(v5602)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5547) & 0x2)))
   t50 = concat(0x111e52, ((((v5581 == 1) ? 0x1 : 0x0) | (((v5441 == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5540)))
   t51 = concat(0x111e52, (((((v5581 == 1) ? 0x1 : 0x0) | (((v5441 == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5540)) - ((((((~(v5458) & ~(v5462)) == 1) ? 0x1 : 0x0) & ((v5648 == 1) ? 0x1 : 0x0)) | (((~(v5598) & ~(v5602)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5547) & 0x2))))
   t52 = concat(0x111e52, ((((((v5581 == 1) ? 0x1 : 0x0) | (((v5441 == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5540)) - ((((((~(v5458) & ~(v5462)) == 1) ? 0x1 : 0x0) & ((v5648 == 1) ? 0x1 : 0x0)) | (((~(v5598) & ~(v5602)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5547) & 0x2))) + 0x1))
   t53 = zext<?>(v5697)
   t54 = (v5698 << 0x3c)
   t55 = (v5709 & v5707)
   t56 = (v5711 | v5700)
   t57 = (v6369 ^ v6365)
   t58 = (v6371 * v6365)
   t59 = (v6382 >> 0x3c)
   t60 = (v6391 >> 0x20)
   t61 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
   t62 = (v6400 ^ v6378)
   t63 = (v6427 * v6365)
   t64 = (v6440 ^ v6438)
   t65 = (v6442 * v6438)
   t66 = (v6453 >> 0x3c)
   t67 = (v6462 >> 0x20)
   t68 = (v6464 >> (zext<64>(extract<7:0>(v6455)) & 0x3f))
   t69 = (v6471 ^ v6449)
   t70 = (v6478 * v6438)
   t71 = (v6434 ^ v6485)
   t72 = (v6496 ^ v6489)
   t73 = (v6507 ^ v6505)
   t74 = (v6509 * v6505)
   t75 = (v6520 >> 0x3c)
   t76 = (v6529 >> 0x20)
   t77 = (v6531 >> (zext<64>(extract<7:0>(v6522)) & 0x3f))
   t78 = (v6538 ^ v6516)
   t79 = (v6545 * v6505)
   t80 = (v6552 ^ v6485)
   t81 = (v6565 ^ v6563)
   t82 = (v6567 * v6563)
   t83 = (v6578 >> 0x3c)
   t84 = (v6587 >> 0x20)
   t85 = (v6589 >> (zext<64>(extract<7:0>(v6580)) & 0x3f))
   t86 = (v6603 ^ v6556)
   t87 = (v6605 | v6498)
   t88 = (v6596 ^ v6574)
   t89 = (v6619 * v6563)
   t90 = (v6626 ^ v6485)
   t91 = (v6637 ^ v6630)
   t92 = (v6639 | v6612)
   t93 = concat(0x0, ((v6711 == 1) ? 0x1 : 0x0))
   t94 = (v6717 ^ v6715)
   t95 = (v6719 * v6715)
   t96 = (v6730 >> 0x3c)
   t97 = (v6739 >> 0x20)
   t98 = (v6741 >> (zext<64>(extract<7:0>(v6732)) & 0x3f))
   t99 = (v6748 ^ v6726)
  t100 = (v6777 * v6715)
  t101 = (v6784 ^ v6485)
  t102 = (v6788 - v6795)
  t103 = (v6811 + v6803)
  t104 = (v7262 ^ v7258)
  t105 = (v7264 * v7258)
  t106 = (v7275 >> 0x3c)
  t107 = (v7284 >> 0x20)
  t108 = (v7286 >> (zext<64>(extract<7:0>(v7277)) & 0x3f))
  t109 = (v7293 ^ v7271)
  t110 = (v7310 * v7258)
  t111 = (v7323 ^ v7321)
  t112 = (v7325 * v7321)
  t113 = (v7336 >> 0x3c)
  t114 = (v7345 >> 0x20)
  t115 = (v7347 >> (zext<64>(extract<7:0>(v7338)) & 0x3f))
  t116 = (v7354 ^ v7332)
  t117 = (v7361 * v7321)
  t118 = (v7368 ^ v7317)
  t119 = (v7379 ^ v7372)
  t120 = (v7390 ^ v7388)
  t121 = (v7392 * v7388)
  t122 = (v7403 >> 0x3c)
  t123 = (v7412 >> 0x20)
  t124 = (v7414 >> (zext<64>(extract<7:0>(v7405)) & 0x3f))
  t125 = (v7421 ^ v7399)
  t126 = (v7428 * v7388)
  t127 = (v7435 ^ v7317)
  t128 = (v7448 ^ v7446)
  t129 = (v7450 * v7446)
  t130 = (v7461 >> 0x3c)
  t131 = (v7470 >> 0x20)
  t132 = (v7472 >> (zext<64>(extract<7:0>(v7463)) & 0x3f))
  t133 = (v7486 ^ v7439)
  t134 = (v7488 | v7381)
  t135 = (v7479 ^ v7457)
  t136 = (v7502 * v7446)
  t137 = (v7509 ^ v7317)
  t138 = (v7520 ^ v7513)
  t139 = (v7522 | v7495)
  t140 = concat(0x0, ((v7588 == 1) ? 0x1 : 0x0))
  t141 = (v7605 ^ v7603)
  t142 = (v7607 * v7603)
  t143 = (v7618 >> 0x3c)
  t144 = (v7627 >> 0x20)
  t145 = (v7629 >> (zext<64>(extract<7:0>(v7620)) & 0x3f))
  t146 = (v7636 ^ v7614)
  t147 = (v7643 * v7603)
  t148 = (v7650 ^ v7317)
  t149 = (v7672 - v6825)
  t150 = (v7706 + v7698)
  t151 = -(v7813)
  t152 = (v7825 + v7813)
  t153 = (v7837 - v7829)
  t154 = -(v7889)
  t155 = -(v3068)
  t156 = (v9024 - v9016)
  t157 = (v9004 - v9038)
  t158 = (v9054 - v9016)
  t159 = zext<?>(v9165)
  t160 = (v9168 - v9166)
  t161 = (v9196 + v9166)
  t162 = zext<?>(v9272)
  t163 = (v9275 - v9273)
  t164 = (v9285 + v9273)
  t165 = (v9310 - v9308)
  t166 = (v9320 + v9308)
  t167 = (v9343 + v3068)
  t168 = (v9353 - v9345)
  t169 = -(v9381)
  t170 = (v9515 + v7654)
  t171 = (v9856 << 0x30)
  t172 = extract<63:56>(v2048)
  t173 = extract<55:48>(v2048)
  t174 = extract<47:40>(v2048)
  t175 = extract<39:32>(v2048)
  t176 = extract<31:24>(v2048)
  t177 = extract<23:16>(v2048)
  t178 = extract<15:8>(v2048)
  t179 = extract<63:56>(v2050)
  t180 = extract<55:48>(v2050)
  t181 = extract<47:40>(v2050)
  t182 = extract<39:32>(v2050)
  t183 = extract<31:24>(v2050)
  t184 = extract<23:16>(v2050)
  t185 = extract<15:8>(v2050)
  t186 = extract<63:56>(v2054)
  t187 = extract<55:48>(v2054)
  t188 = extract<47:40>(v2054)
  t189 = extract<39:32>(v2054)
  t190 = extract<31:24>(v2054)
  t191 = extract<23:16>(v2054)
  t192 = extract<15:8>(v2054)
  t193 = extract<63:56>(v2058)
  t194 = extract<55:48>(v2058)
  t195 = extract<47:40>(v2058)
  t196 = extract<39:32>(v2058)
  t197 = extract<31:24>(v2058)
  t198 = extract<23:16>(v2058)
  t199 = extract<15:8>(v2058)
  t200 = extract<63:56>(v2056)
  t201 = extract<55:48>(v2056)
  t202 = extract<47:40>(v2056)
  t203 = extract<39:32>(v2056)
  t204 = extract<31:24>(v2056)
  t205 = extract<23:16>(v2056)
  t206 = extract<15:8>(v2056)
  t207 = extract<63:56>(v2051)
  t208 = extract<55:48>(v2051)
  t209 = extract<47:40>(v2051)
  t210 = extract<39:32>(v2051)
  t211 = extract<31:24>(v2051)
  t212 = extract<23:16>(v2051)
  t213 = extract<15:8>(v2051)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2055)
  t222 = extract<55:48>(v2055)
  t223 = extract<47:40>(v2055)
  t224 = extract<39:32>(v2055)
  t225 = extract<31:24>(v2055)
  t226 = extract<23:16>(v2055)
  t227 = extract<15:8>(v2055)
  t228 = extract<63:56>(v2057)
  t229 = extract<55:48>(v2057)
  t230 = extract<47:40>(v2057)
  t231 = extract<39:32>(v2057)
  t232 = extract<31:24>(v2057)
  t233 = extract<23:16>(v2057)
  t234 = extract<15:8>(v2057)
  t235 = extract<63:56>(v2403)
  t236 = extract<55:48>(v2403)
  t237 = extract<47:40>(v2403)
  t238 = extract<39:32>(v2403)
  t239 = extract<31:24>(v2403)
  t240 = extract<23:16>(v2403)
  t241 = extract<15:8>(v2403)
  t242 = extract<63:56>(v2059)
  t243 = extract<55:48>(v2059)
  t244 = extract<47:40>(v2059)
  t245 = extract<39:32>(v2059)
  t246 = extract<31:24>(v2059)
  t247 = extract<23:16>(v2059)
  t248 = extract<15:8>(v2059)
  t249 = extract<63:56>(v2049)
  t250 = extract<55:48>(v2049)
  t251 = extract<47:40>(v2049)
  t252 = extract<39:32>(v2049)
  t253 = extract<31:24>(v2049)
  t254 = extract<23:16>(v2049)
  t255 = extract<15:8>(v2049)
  t256 = extract<63:56>(v2818)
  t257 = extract<55:48>(v2818)
  t258 = extract<47:40>(v2818)
  t259 = extract<39:32>(v2818)
  t260 = extract<31:24>(v2818)
  t261 = extract<23:16>(v2818)
  t262 = extract<15:8>(v2818)
  t263 = extract<63:56>(v2997)
  t264 = extract<55:48>(v2997)
  t265 = extract<47:40>(v2997)
  t266 = extract<39:32>(v2997)
  t267 = extract<31:24>(v2997)
  t268 = extract<23:16>(v2997)
  t269 = extract<15:8>(v2997)
  t270 = extract<63:56>(v3016)
  t271 = extract<55:48>(v3016)
  t272 = extract<47:40>(v3016)
  t273 = extract<39:32>(v3016)
  t274 = extract<31:24>(v3016)
  t275 = extract<23:16>(v3016)
  t276 = extract<15:8>(v3016)
  t277 = extract<63:56>(v3042)
  t278 = extract<55:48>(v3042)
  t279 = extract<47:40>(v3042)
  t280 = extract<39:32>(v3042)
  t281 = extract<31:24>(v3042)
  t282 = extract<23:16>(v3042)
  t283 = extract<15:8>(v3042)
  t284 = extract<63:56>(v3068)
  t285 = extract<55:48>(v3068)
  t286 = extract<47:40>(v3068)
  t287 = extract<39:32>(v3068)
  t288 = extract<31:24>(v3068)
  t289 = extract<23:16>(v3068)
  t290 = extract<15:8>(v3068)
  t291 = extract<63:56>(v3081)
  t292 = extract<55:48>(v3081)
  t293 = extract<47:40>(v3081)
  t294 = extract<39:32>(v3081)
  t295 = extract<31:24>(v3081)
  t296 = extract<23:16>(v3081)
  t297 = extract<15:8>(v3081)
  t298 = extract<63:56>(v3094)
  t299 = extract<55:48>(v3094)
  t300 = extract<47:40>(v3094)
  t301 = extract<39:32>(v3094)
  t302 = extract<31:24>(v3094)
  t303 = extract<23:16>(v3094)
  t304 = extract<15:8>(v3094)
  t305 = extract<63:56>(v3120)
  t306 = extract<55:48>(v3120)
  t307 = extract<47:40>(v3120)
  t308 = extract<39:32>(v3120)
  t309 = extract<31:24>(v3120)
  t310 = extract<23:16>(v3120)
  t311 = extract<15:8>(v3120)
  t312 = extract<63:56>(v3133)
  t313 = extract<55:48>(v3133)
  t314 = extract<47:40>(v3133)
  t315 = extract<39:32>(v3133)
  t316 = extract<31:24>(v3133)
  t317 = extract<23:16>(v3133)
  t318 = extract<15:8>(v3133)
  t319 = extract<63:56>(v3146)
  t320 = extract<55:48>(v3146)
  t321 = extract<47:40>(v3146)
  t322 = extract<39:32>(v3146)
  t323 = extract<31:24>(v3146)
  t324 = extract<23:16>(v3146)
  t325 = extract<15:8>(v3146)
  t326 = extract<63:56>(v3014)
  t327 = extract<55:48>(v3014)
  t328 = extract<47:40>(v3014)
  t329 = extract<39:32>(v3014)
  t330 = extract<31:24>(v3014)
  t331 = extract<23:16>(v3014)
  t332 = extract<15:8>(v3014)
  t333 = extract<63:56>(v3975)
  t334 = extract<55:48>(v3975)
  t335 = extract<47:40>(v3975)
  t336 = extract<39:32>(v3975)
  t337 = extract<31:24>(v3975)
  t338 = extract<23:16>(v3975)
  t339 = extract<15:8>(v3975)
  t340 = extract<31:0>(v3975)
  t341 = extract<31:24>(v4592)
  t342 = extract<23:16>(v4592)
  t343 = extract<15:8>(v4592)
  t344 = extract<31:0>(v4592)
  t345 = extract<31:24>(v4689)
  t346 = extract<23:16>(v4689)
  t347 = extract<15:8>(v4689)
  t348 = extract<31:0>(v4689)
  t349 = extract<31:0>(v5340)
  t350 = (v5342 & 0x15df2392)
  t351 = (v5345 + v5345)
  t352 = extract<31:0>((v5340 + v5362))
  t353 = (v5364 & 0x3fffffff)
  t354 = -(v5353)
  t355 = extract<31:0>((v5340 + v5378))
  t356 = (v5386 + 0x35df2392)
  t357 = (v5389 & 0x3fffffff)
  t358 = (extract<31:0>(v5417) & 0x223ca413)
  t359 = (v5369 - 0x35df2392)
  t360 = (v5398 - v5369)
  t361 = (extract<31:0>(v5408) + extract<31:0>(v5447))
  t362 = (0x111e5209 + v5466)
  t363 = (v5477 - v5424)
  t364 = (v5488 - extract<31:0>(v5464))
  t365 = (v5477 & 0x3fffffff)
  t366 = (v5497 & 0x3fffffff)
  t367 = (v5466 & 0x3fffffff)
  t368 = (v5522 - 0x111e5209)
  t369 = (v5530 - v5522)
  t370 = (v5424 + extract<31:0>(v5464))
  t371 = -(v5625)
  t372 = (v5634 & 0x3fffffff)
  t373 = ((((((v5581 == 1) ? 0x1 : 0x0) | (((v5441 == 1) ? 0x1 : 0x0) & ((v5566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v5540)) - ((((((~(v5458) & ~(v5462)) == 1) ? 0x1 : 0x0) & ((v5648 == 1) ? 0x1 : 0x0)) | (((~(v5598) & ~(v5602)) == 1) ? 0x1 : 0x0)) | (extract<7:0>(v5547) & 0x2))) + 0x1)
  t374 = zext<?>(v5696)
  t375 = extract<63:56>(v5718)
  t376 = extract<55:48>(v5718)
  t377 = extract<47:40>(v5718)
  t378 = extract<39:32>(v5718)
  t379 = extract<31:24>(v5718)
  t380 = extract<23:16>(v5718)
  t381 = extract<15:8>(v5718)
  t382 = extract<63:56>(v7654)
  t383 = extract<55:48>(v7654)
  t384 = extract<47:40>(v7654)
  t385 = extract<39:32>(v7654)
  t386 = extract<31:24>(v7654)
  t387 = extract<23:16>(v7654)
  t388 = extract<15:8>(v7654)
  t389 = extract<63:56>(v7981)
  t390 = extract<55:48>(v7981)
  t391 = extract<47:40>(v7981)
  t392 = extract<39:32>(v7981)
  t393 = extract<31:24>(v7981)
  t394 = extract<23:16>(v7981)
  t395 = extract<15:8>(v7981)
  t396 = extract<63:56>(v8973)
  t397 = extract<55:48>(v8973)
  t398 = extract<47:40>(v8973)
  t399 = extract<39:32>(v8973)
  t400 = extract<31:24>(v8973)
  t401 = extract<23:16>(v8973)
  t402 = extract<15:8>(v8973)
  t403 = extract<63:56>(v9104)
  t404 = extract<55:48>(v9104)
  t405 = extract<47:40>(v9104)
  t406 = extract<39:32>(v9104)
  t407 = extract<31:24>(v9104)
  t408 = extract<23:16>(v9104)
  t409 = extract<15:8>(v9104)
  t410 = extract<31:0>(v9163)
  t411 = extract<63:56>(v9200)
  t412 = extract<55:48>(v9200)
  t413 = extract<47:40>(v9200)
  t414 = extract<39:32>(v9200)
  t415 = extract<31:24>(v9200)
  t416 = extract<23:16>(v9200)
  t417 = extract<15:8>(v9200)
  t418 = extract<31:0>(v2997)
  t419 = extract<63:56>(v9289)
  t420 = extract<55:48>(v9289)
  t421 = extract<47:40>(v9289)
  t422 = extract<39:32>(v9289)
  t423 = extract<31:24>(v9289)
  t424 = extract<23:16>(v9289)
  t425 = extract<15:8>(v9289)
  t426 = extract<63:56>(v9324)
  t427 = extract<55:48>(v9324)
  t428 = extract<47:40>(v9324)
  t429 = extract<39:32>(v9324)
  t430 = extract<31:24>(v9324)
  t431 = extract<23:16>(v9324)
  t432 = extract<15:8>(v9324)
  t433 = extract<63:56>(v9431)
  t434 = extract<55:48>(v9431)
  t435 = extract<47:40>(v9431)
  t436 = extract<39:32>(v9431)
  t437 = extract<31:24>(v9431)
  t438 = extract<23:16>(v9431)
  t439 = extract<15:8>(v9431)
  t440 = extract<63:56>(v9732)
  t441 = extract<55:48>(v9732)
  t442 = extract<47:40>(v9732)
  t443 = extract<39:32>(v9732)
  t444 = extract<31:24>(v9732)
  t445 = extract<23:16>(v9732)
  t446 = extract<15:8>(v9732)
  t447 = extract<63:56>(v9740)
  t448 = extract<55:48>(v9740)
  t449 = extract<47:40>(v9740)
  t450 = extract<39:32>(v9740)
  t451 = extract<31:24>(v9740)
  t452 = extract<23:16>(v9740)
  t453 = extract<15:8>(v9740)
  t454 = extract<63:56>(v9772)
  t455 = extract<55:48>(v9772)
  t456 = extract<47:40>(v9772)
  t457 = extract<39:32>(v9772)
  t458 = extract<31:24>(v9772)
  t459 = extract<23:16>(v9772)
  t460 = extract<15:8>(v9772)
  t461 = extract<63:56>(v9770)
  t462 = extract<55:48>(v9770)
  t463 = extract<47:40>(v9770)
  t464 = extract<39:32>(v9770)
  t465 = extract<31:24>(v9770)
  t466 = extract<23:16>(v9770)
  t467 = extract<15:8>(v9770)
  t468 = extract<7:0>(v9918)
  t469 = (0x2 * extract<7:0>(v9918))
  t470 = (0x3 * extract<7:0>(v9918))
  t471 = (0x4 * extract<7:0>(v9918))
  t472 = (0x5 * extract<7:0>(v9918))
  t473 = (0x6 * extract<7:0>(v9918))
  t474 = (0x7 * extract<7:0>(v9918))
  t475 = (0x8 * extract<7:0>(v9918))
  t476 = (0x9 * extract<7:0>(v9918))
  t477 = (0xa * extract<7:0>(v9918))
  t478 = (0xb * extract<7:0>(v9918))
  t479 = (0xc * extract<7:0>(v9918))
  t480 = (0xd * extract<7:0>(v9918))
  t481 = (0xe * extract<7:0>(v9918))
  t482 = (0xf * extract<7:0>(v9918))
  t483 = (0x10 * extract<7:0>(v9918))
  t484 = (0x11 * extract<7:0>(v9918))
  t485 = (0x12 * extract<7:0>(v9918))
  t486 = (0x13 * extract<7:0>(v9918))
  t487 = (0x14 * extract<7:0>(v9918))
  t488 = (0x15 * extract<7:0>(v9918))
  t489 = (0x16 * extract<7:0>(v9918))
  t490 = (0x17 * extract<7:0>(v9918))
  t491 = (0x18 * extract<7:0>(v9918))
  t492 = (0x19 * extract<7:0>(v9918))
  t493 = (0x1a * extract<7:0>(v9918))
  t494 = (0x1b * extract<7:0>(v9918))
  t495 = (0x1c * extract<7:0>(v9918))
  t496 = (0x1d * extract<7:0>(v9918))
  t497 = (0x1e * extract<7:0>(v9918))
  t498 = (0x1f * extract<7:0>(v9918))
  t499 = (0x20 * extract<7:0>(v9918))
  t500 = (0x21 * extract<7:0>(v9918))
  t501 = (0x22 * extract<7:0>(v9918))
  t502 = (0x23 * extract<7:0>(v9918))
  t503 = (0x24 * extract<7:0>(v9918))
  t504 = (0x25 * extract<7:0>(v9918))
  t505 = (0x26 * extract<7:0>(v9918))
  t506 = (0x27 * extract<7:0>(v9918))
  t507 = (0x28 * extract<7:0>(v9918))
  t508 = (0x29 * extract<7:0>(v9918))
  t509 = (0x2a * extract<7:0>(v9918))
  t510 = (0x2b * extract<7:0>(v9918))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400123fb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141b3372c: mov rbp, rsp
    rbp = v2783;

    // 0x141b33736: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141b33741: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141b3374a: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141b33771: mov r9, rdx
    r9 = v2859;

    // 0x141b3378e: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x141b337a8: mov rdi, rdx
    rdi = v2923;

    // 0x141b337bc: mov rax, rdx
    rax = v2940;

    // 0x141b337cf: or rdi, r9
    rdi = v2925;

    // 0x141b337d2: imul rcx, rdi
    rcx = v2960;

    // 0x141b337d6: mov rbx, rdi
    rbx = v2968;

    // 0x141b337df: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141b337f9: mov r15, qword ptr [r12 + 0x50]
    r15 = v2054;

    // 0x141b337fe: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x141b3380a: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141b33816: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141b33822: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141b3382e: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x141b3383d: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141b3384c: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x141b3386a: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141b33879: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x141b33888: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141b33897: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x141b338c1: mov rdi, rdx
    rdi = v2940;

    // 0x141b338d4: imul r8, rbx
    r8 = v3206;

    // 0x141b338f9: mov rdi, rdx
    rdi = v2940;

    // 0x141b3390c: imul r8, rbx
    r8 = v3268;

    // 0x141b33931: mov rdi, rdx
    rdi = v2940;

    // 0x141b33944: imul r8, rbx
    r8 = v3330;

    // 0x141b33969: mov rsi, rdx
    rsi = v2940;

    // 0x141b3397c: imul rdi, rbx
    rdi = v3392;

    // 0x141b339a1: mov rsi, rdx
    rsi = v2940;

    // 0x141b339b4: imul rdi, rbx
    rdi = v3454;

    // 0x141b339d9: mov rsi, rdx
    rsi = v2940;

    // 0x141b339f0: imul rdi, rbx
    rdi = v3527;

    // 0x141b33a29: imul rdi, rbx
    rdi = v3598;

    // 0x141b33a37: mov r10, qword ptr [rbp - 0x48]
    r10 = v3055;

    // 0x141b33a3b: mov r9, r10
    r9 = v3612;

    // 0x141b33a3e: xor r9, r8
    r9 = v3610;

    // 0x141b33a45: mov rcx, r9
    rcx = v3623;

    // 0x141b33a4c: mov rax, r9
    rax = v3623;

    // 0x141b33a6d: mov r9, r10
    r9 = v3612;

    // 0x141b33a70: xor r9, r8
    r9 = v3679;

    // 0x141b33a77: mov rcx, r9
    rcx = v3690;

    // 0x141b33a7e: mov rdi, r9
    rdi = v3690;

    // 0x141b33a92: mov rdx, rax
    rdx = v3675;

    // 0x141b33a9f: mov r9, r10
    r9 = v3612;

    // 0x141b33aa2: mov rax, r10
    rax = v3612;

    // 0x141b33aa5: xor r9, r8
    r9 = v3739;

    // 0x141b33aac: mov rcx, r9
    rcx = v3752;

    // 0x141b33ab3: mov r10, r9
    r10 = v3752;

    // 0x141b33af3: mov r12, rbx
    r12 = v3828;

    // 0x141b33af6: sub r12, r15
    r12 = t1;

    // 0x141b33afb: or r8, rcx
    r8 = v3783;

    // 0x141b33b0c: mov r9, rax
    r9 = v3743;

    // 0x141b33b0f: xor r9, r8
    r9 = v3867;

    // 0x141b33b16: mov rcx, r9
    rcx = v3878;

    // 0x141b33b1d: mov r10, r9
    r10 = v3878;

    // 0x141b33b48: mov rcx, rax
    rcx = v3939;

    // 0x141b33b4b: mov rdx, rax
    rdx = v3939;

    // 0x141b33b4e: imul rcx, r12
    rcx = v3843;

    // 0x141b33b6e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3120;

    // 0x141b33b86: mov rdi, r11
    rdi = v2904;

    // 0x141b33b89: sub rdi, r15
    rdi = t2;

    // 0x141b33b8c: add rdi, rsi
    rdi = t3;

    // 0x141b33b96: sub rsi, r15
    rsi = t4;

    // 0x141b33b99: mov r8, rsi
    r8 = v4017;

    // 0x141b33b9c: sub r8, rcx
    r8 = t5;

    // 0x141b33b9f: mov r9, r8
    r9 = v4027;

    // 0x141b33ba6: sub rdi, rcx
    rdi = t6;

    // 0x141b33ba9: sub rdi, r9
    rdi = v4041;

    // 0x141b33bb6: add r10, rdi
    r10 = t7;

    // 0x141b33bb9: add rcx, r15
    rcx = t8;

    // 0x141b33bbc: add rcx, r9
    rcx = v4067;

    // 0x141b33bbf: sub r8, r9
    r8 = v4027;

    // 0x141b33bc7: add rcx, r10
    rcx = v4075;

    // 0x141b33bca: sub r8, r10
    r8 = v4083;

    // 0x141b33bf1: add r12, rdi
    r12 = t9;

    // 0x141b33bf4: add rdi, rsi
    rdi = t10;

    // 0x141b33bf7: add rcx, r15
    rcx = t11;

    // 0x141b33bfa: imul r12, rdx
    r12 = v4153;

    // 0x141b33bfe: sub rdi, r12
    rdi = t12;

    // 0x141b33c01: add rcx, r12
    rcx = t13;

    // 0x141b33c08: add rcx, rdi
    rcx = v4189;

    // 0x141b33c34: mov rcx, rbx
    rcx = v3828;

    // 0x141b33c37: mov r10, r11
    r10 = v2904;

    // 0x141b33c4e: imul r8, rdx
    r8 = v4266;

    // 0x141b33c52: mov r12, rdx
    r12 = v3948;

    // 0x141b33c55: mov r15, qword ptr [rbp - 0x30]
    r15 = v2940;

    // 0x141b33c69: add rsi, rdi
    rsi = v4300;

    // 0x141b33ca7: imul r8, rdx
    r8 = v4365;

    // 0x141b33cbb: add rsi, rdi
    rsi = v4395;

    // 0x141b33cf9: imul r8, rdx
    r8 = v4460;

    // 0x141b33d0d: add rsi, rdi
    rsi = v4490;

    // 0x141b33d3c: imul r8, rdx
    r8 = v4538;

    // 0x141b33d4c: mov rdx, rax
    rdx = v3971;

    // 0x141b33d53: add rsi, rdi
    rsi = v4568;

    // 0x141b33d60: mov rax, qword ptr [rbp - 0x38]
    rax = v3016;

    // 0x141b33d84: imul rcx, r12
    rcx = v4620;

    // 0x141b33d9c: add rsi, rdi
    rsi = v4656;

    // 0x141b33da9: mov rax, qword ptr [rbp - 0x98]
    rax = v3133;

    // 0x141b33db3: mov r9, qword ptr [rbp - 0x80]
    r9 = v3029;

    // 0x141b33db7: mov rsi, r9
    rsi = v4698;

    // 0x141b33dda: imul rdi, r12
    rdi = v4729;

    // 0x141b33de5: mov r13, r11
    r13 = v4741;

    // 0x141b33deb: mov rcx, r13
    rcx = v4745;

    // 0x141b33e44: mov rdx, qword ptr [rbp - 8]
    rdx = v2979;

    // 0x141b33e48: imul rdi, rdx
    rdi = v4807;

    // 0x141b33e6d: mov rax, r11
    rax = v4741;

    // 0x141b33e80: imul r8, rdx
    r8 = v4909;

    // 0x141b33e84: mov r9, rdx
    r9 = v4853;

    // 0x141b33eb5: imul rdx, r12
    rdx = v4963;

    // 0x141b33ebd: mov r11, r13
    r11 = v4745;

    // 0x141b33ec3: mov rcx, r11
    rcx = v4988;

    // 0x141b33ec6: mov r15, qword ptr [rbp - 0x28]
    r15 = v4576;

    // 0x141b33ee1: sub rdi, rcx
    rdi = v5021;

    // 0x141b33ef4: add rdx, rcx
    rdx = v5047;

    // 0x141b33ef7: sub r11, rcx
    r11 = v4988;

    // 0x141b33efa: mov rax, qword ptr [rbp - 0x10]
    rax = v2891;

    // 0x141b33f02: add rdx, r8
    rdx = v5055;

    // 0x141b33f09: sub r11, r8
    r11 = v5063;

    // 0x141b33f1d: mov rdx, r10
    rdx = v4246;

    // 0x141b33f43: imul rcx, r12
    rcx = v5144;

    // 0x141b33f50: mov rcx, r13
    rcx = v5181;

    // 0x141b33f57: sub rdx, rcx
    rdx = v5189;

    // 0x141b33f67: add rbx, rcx
    rbx = v5173;

    // 0x141b33f6a: sub r13, rcx
    r13 = v5181;

    // 0x141b33f71: add rbx, rsi
    rbx = v5221;

    // 0x141b33f78: sub r13, rsi
    r13 = v5229;

    // 0x141b33f88: mov r12, qword ptr [rbp - 0x30]
    r12 = v2940;

    // 0x141b33f8c: mov rcx, r12
    rcx = v5277;

    // 0x141b33f9f: imul rdx, r9
    rdx = v5291;

    // 0x141b33fad: mov rax, qword ptr [rbp - 0x18]
    rax = v2859;

    // 0x141b33fb9: mov r15, qword ptr [rbp - 0x70]
    r15 = v2818;

    // 0x141b33fbd: mov eax, r15d
    rax = t14;

    // 0x141b33fc0: and eax, 0x15df2392
    rax = t15;

    // 0x141b33fc5: add eax, eax
    rax = t16;

    // 0x141b33fcc: lea ebx, [r15 + rcx]
    rbx = t17;

    // 0x141b33fd6: and ebx, r10d
    rbx = t18;

    // 0x141b33fd9: neg eax
    rax = t19;

    // 0x141b33fdb: lea r9d, [r15 + rax]
    r9 = t20;

    // 0x141b33fdf: add r9d, 0x35df2392
    r9 = t21;

    // 0x141b33fe6: and r9d, r10d
    r9 = t22;

    // 0x141b33fe9: mov rdx, r15
    rdx = v5340;

    // 0x141b33fec: shr rdx, 0x1e
    rdx = t23;

    // 0x141b33ff0: mov rsi, r15
    rsi = v5340;

    // 0x141b33ff3: shr rsi, 0x1d
    rsi = t24;

    // 0x141b33ff7: and esi, 0x223ca413
    rsi = t25;

    // 0x141b34001: setb dil
    rdi = t26;

    // 0x141b3400a: seta al
    rax = t27;

    // 0x141b3400d: add edx, edi
    rdx = t28;

    // 0x141b34014: add ecx, edx
    rcx = t29;

    // 0x141b34016: mov ebx, ecx
    rbx = t29;

    // 0x141b34018: sub ecx, esi
    rcx = t30;

    // 0x141b3401a: sub ecx, eax
    rcx = t31;

    // 0x141b3401c: mov r8d, ecx
    r8 = t31;

    // 0x141b3401f: shl rcx, 0x1e
    rcx = t32;

    // 0x141b34023: or r9, rcx
    r9 = t33;

    // 0x141b34026: and ebx, r10d
    rbx = t34;

    // 0x141b34029: and r8d, r10d
    r8 = t35;

    // 0x141b3402c: mov r10, r15
    r10 = v5340;

    // 0x141b3402f: shr r10, 0x3c
    r10 = t36;

    // 0x141b34033: shr r15, 0x3b
    r15 = t37;

    // 0x141b34037: and r15b, 2
    r15 = t38;

    // 0x141b34041: sete dl
    rdx = t39;

    // 0x141b34044: and dil, dl
    rdi = t40;

    // 0x141b3404e: setb dl
    rdx = t41;

    // 0x141b34051: or dl, dil
    rdx = t42;

    // 0x141b34057: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5077;

    // 0x141b34063: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5241;

    // 0x141b3406c: seta dil
    rdi = t43;

    // 0x141b34070: add esi, eax
    rsi = t44;

    // 0x141b34072: neg esi
    rsi = t45;

    // 0x141b3407a: sete sil
    rsi = t46;

    // 0x141b3407e: and al, sil
    rax = t47;

    // 0x141b34081: or al, dil
    rax = t48;

    // 0x141b34084: or al, r15b
    rax = t49;

    // 0x141b34087: add dl, r10b
    rdx = t50;

    // 0x141b3408a: sub dl, al
    rdx = t51;

    // 0x141b3408c: inc dl
    rdx = t52;

    // 0x141b3408e: movzx eax, dl
    rax = t53;

    // 0x141b34091: shl rax, 0x3c
    rax = t54;

    // 0x141b3409f: mov r15, r9
    r15 = v5515;

    // 0x141b340a2: and r15, rcx
    r15 = t55;

    // 0x141b340a5: or r15, rax
    r15 = t56;

    // 0x141b340cc: mov rcx, rax
    rcx = v5755;

    // 0x141b340cf: mov r13, qword ptr [rbp - 0x28]
    r13 = v4576;

    // 0x141b340e7: sub rdx, rcx
    rdx = v5780;

    // 0x141b340fb: sub rax, rcx
    rax = v5755;

    // 0x141b340fe: add rdi, rcx
    rdi = v5806;

    // 0x141b34101: mov r10, qword ptr [rbp - 0x10]
    r10 = v2891;

    // 0x141b34109: sub rax, rsi
    rax = v5814;

    // 0x141b3410c: add rdi, rsi
    rdi = v5822;

    // 0x141b34114: add rdi, rax
    rdi = v5844;

    // 0x141b34145: mov r12, qword ptr [rbp - 0x50]
    r12 = v4272;

    // 0x141b34149: imul rsi, r12
    rsi = v5903;

    // 0x141b3415a: mov rbx, r14
    rbx = v2831;

    // 0x141b34184: mov r9, rcx
    r9 = v5972;

    // 0x141b34191: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3055;

    // 0x141b34195: xor rsi, rax
    rsi = v5982;

    // 0x141b3419c: mov rcx, rsi
    rcx = v5993;

    // 0x141b341a3: mov rdi, rsi
    rdi = v5993;

    // 0x141b341b1: mov r14, r10
    r14 = v5830;

    // 0x141b341b4: add r9, rdx
    r9 = v5980;

    // 0x141b341dd: mov r10, r8
    r10 = v5621;

    // 0x141b341e0: mov rsi, r8
    rsi = v5621;

    // 0x141b341e3: xor rsi, rdi
    rsi = v6075;

    // 0x141b341ea: mov rcx, rsi
    rcx = v6088;

    // 0x141b341f1: mov rdx, rsi
    rdx = v6088;

    // 0x141b34208: mov r9, r10
    r9 = v6077;

    // 0x141b3420b: xor r9, r8
    r9 = v6124;

    // 0x141b34212: mov rcx, r9
    rcx = v6135;

    // 0x141b34219: mov rsi, r9
    rsi = v6135;

    // 0x141b3423b: mov r8, r10
    r8 = v6077;

    // 0x141b34242: xor r8, rdi
    r8 = v6186;

    // 0x141b34249: mov rcx, r8
    rcx = v6208;

    // 0x141b34250: mov r9, r8
    r9 = v6208;

    // 0x141b3428b: mov r8, r10
    r8 = v6077;

    // 0x141b3428e: xor r8, rdi
    r8 = v6280;

    // 0x141b34295: mov rcx, r8
    rcx = v6291;

    // 0x141b3429c: mov r9, r8
    r9 = v6291;

    // 0x141b342c6: mov r8, rsi
    r8 = v6361;

    // 0x141b342d3: mov r11, qword ptr [rbp - 0x38]
    r11 = v3016;

    // 0x141b342d7: mov rsi, r11
    rsi = v6367;

    // 0x141b342da: xor rsi, rdx
    rsi = t57;

    // 0x141b342dd: imul rsi, rdx
    rsi = t58;

    // 0x141b342e1: mov rcx, rsi
    rcx = v6378;

    // 0x141b342e4: shr rcx, 0x3c
    rcx = t59;

    // 0x141b342e8: mov rdi, rsi
    rdi = v6378;

    // 0x141b342eb: shr rdi, 0x20
    rdi = t60;

    // 0x141b342ef: shr rdi, cl
    rdi = t61;

    // 0x141b342f5: mov r12, r8
    r12 = v6407;

    // 0x141b342fc: xor rdi, rsi
    rdi = t62;

    // 0x141b342ff: imul rdi, rdx
    rdi = t63;

    // 0x141b3430d: mov r8, r11
    r8 = v6367;

    // 0x141b34310: xor r8, rdx
    r8 = t64;

    // 0x141b34313: imul r8, rdx
    r8 = t65;

    // 0x141b34317: mov rcx, r8
    rcx = v6449;

    // 0x141b3431a: shr rcx, 0x3c
    rcx = t66;

    // 0x141b3431e: mov rsi, r8
    rsi = v6449;

    // 0x141b34321: shr rsi, 0x20
    rsi = t67;

    // 0x141b34325: shr rsi, cl
    rsi = t68;

    // 0x141b34328: xor rsi, r8
    rsi = t69;

    // 0x141b3432b: imul rsi, rdx
    rsi = t70;

    // 0x141b3432f: xor rdi, rsi
    rdi = t71;

    // 0x141b3433c: xor rdx, rdi
    rdx = t72;

    // 0x141b34349: mov r9, r11
    r9 = v6367;

    // 0x141b3434c: xor r9, r8
    r9 = t73;

    // 0x141b3434f: imul r9, r8
    r9 = t74;

    // 0x141b34353: mov rcx, r9
    rcx = v6516;

    // 0x141b34356: shr rcx, 0x3c
    rcx = t75;

    // 0x141b3435a: mov rdi, r9
    rdi = v6516;

    // 0x141b3435d: shr rdi, 0x20
    rdi = t76;

    // 0x141b34361: shr rdi, cl
    rdi = t77;

    // 0x141b34364: xor rdi, r9
    rdi = t78;

    // 0x141b34367: imul rdi, r8
    rdi = t79;

    // 0x141b3436b: xor rdi, rsi
    rdi = t80;

    // 0x141b34378: mov r9, r11
    r9 = v6367;

    // 0x141b3437b: xor r9, r8
    r9 = t81;

    // 0x141b3437e: imul r9, r8
    r9 = t82;

    // 0x141b34382: mov rcx, r9
    rcx = v6574;

    // 0x141b34385: shr rcx, 0x3c
    rcx = t83;

    // 0x141b34389: mov r10, r9
    r10 = v6574;

    // 0x141b3438c: shr r10, 0x20
    r10 = t84;

    // 0x141b34390: shr r10, cl
    r10 = t85;

    // 0x141b3439d: xor rcx, rdi
    rcx = t86;

    // 0x141b343a0: or rcx, rdx
    rcx = t87;

    // 0x141b343a3: xor r10, r9
    r10 = t88;

    // 0x141b343a6: imul r10, r8
    r10 = t89;

    // 0x141b343aa: xor r10, rsi
    r10 = t90;

    // 0x141b343b7: xor rdx, r10
    rdx = t91;

    // 0x141b343ba: imul rax, r12
    rax = v6067;

    // 0x141b343c0: mov r12, rbx
    r12 = v5926;

    // 0x141b343ca: mov r10, r13
    r10 = v5765;

    // 0x141b343e8: or rdx, rcx
    rdx = t92;

    // 0x141b343eb: sete r13b
    r13 = t93;

    // 0x141b343f9: mov rdi, r11
    rdi = v6367;

    // 0x141b343fc: xor rdi, rdx
    rdi = t94;

    // 0x141b343ff: imul rdi, rdx
    rdi = t95;

    // 0x141b34403: mov rcx, rdi
    rcx = v6726;

    // 0x141b34406: shr rcx, 0x3c
    rcx = t96;

    // 0x141b3440a: mov r9, rdi
    r9 = v6726;

    // 0x141b3440d: shr r9, 0x20
    r9 = t97;

    // 0x141b34411: shr r9, cl
    r9 = t98;

    // 0x141b3441e: mov r11, qword ptr [rbp - 0x58]
    r11 = v5311;

    // 0x141b34429: xor r9, rdi
    r9 = t99;

    // 0x141b3442c: imul r9, rdx
    r9 = t100;

    // 0x141b34430: xor r9, rsi
    r9 = t101;

    // 0x141b34433: add r8, rax
    r8 = v6646;

    // 0x141b34436: sub r9, r8
    r9 = t102;

    // 0x141b34443: add rbx, r9
    rbx = t103;

    // 0x141b3444a: add rbx, r8
    rbx = v6795;

    // 0x141b34457: mov r10, qword ptr [rbp - 8]
    r10 = v5606;

    // 0x141b3445b: mov rax, r10
    rax = v6835;

    // 0x141b3445e: xor rax, rsi
    rax = v6833;

    // 0x141b34465: mov rcx, rax
    rcx = v6846;

    // 0x141b3446c: mov rdx, rax
    rdx = v6846;

    // 0x141b34483: mov r9, r10
    r9 = v6835;

    // 0x141b34486: xor r9, r8
    r9 = v6882;

    // 0x141b3448d: mov rcx, r9
    rcx = v6893;

    // 0x141b34494: mov rax, r9
    rax = v6893;

    // 0x141b344b6: mov r8, r10
    r8 = v6835;

    // 0x141b344b9: xor r8, rsi
    r8 = v6944;

    // 0x141b344c0: mov rcx, r8
    rcx = v6955;

    // 0x141b344c7: mov r9, r8
    r9 = v6955;

    // 0x141b344f5: mov r8, r14
    r8 = v6026;

    // 0x141b3452a: mov r8, r10
    r8 = v6835;

    // 0x141b3452d: xor r8, rsi
    r8 = v7074;

    // 0x141b34534: mov rcx, r8
    rcx = v7085;

    // 0x141b3453b: mov r9, r8
    r9 = v7085;

    // 0x141b3456d: mov r8, r10
    r8 = v6835;

    // 0x141b34570: xor r8, rsi
    r8 = v7151;

    // 0x141b34577: mov rcx, r8
    rcx = v7162;

    // 0x141b3457e: mov r10, r8
    r10 = v7162;

    // 0x141b345a0: mov rax, r10
    rax = v7222;

    // 0x141b345a6: sub rax, r14
    rax = v7242;

    // 0x141b345b3: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3042;

    // 0x141b345b7: mov r9, rdi
    r9 = v7260;

    // 0x141b345ba: xor r9, r8
    r9 = t104;

    // 0x141b345bd: imul r9, r8
    r9 = t105;

    // 0x141b345c1: mov rcx, r9
    rcx = v7271;

    // 0x141b345c4: shr rcx, 0x3c
    rcx = t106;

    // 0x141b345c8: mov rdx, r9
    rdx = v7271;

    // 0x141b345cb: shr rdx, 0x20
    rdx = t107;

    // 0x141b345cf: shr rdx, cl
    rdx = t108;

    // 0x141b345df: xor rdx, r9
    rdx = t109;

    // 0x141b345e2: imul rdx, r8
    rdx = t110;

    // 0x141b345f0: mov r8, rdi
    r8 = v7260;

    // 0x141b345f3: xor r8, rax
    r8 = t111;

    // 0x141b345f6: imul r8, rax
    r8 = t112;

    // 0x141b345fa: mov rcx, r8
    rcx = v7332;

    // 0x141b345fd: shr rcx, 0x3c
    rcx = t113;

    // 0x141b34601: mov r9, r8
    r9 = v7332;

    // 0x141b34604: shr r9, 0x20
    r9 = t114;

    // 0x141b34608: shr r9, cl
    r9 = t115;

    // 0x141b3460b: xor r9, r8
    r9 = t116;

    // 0x141b3460e: imul r9, rax
    r9 = t117;

    // 0x141b34612: xor r9, rdx
    r9 = t118;

    // 0x141b3461f: xor rax, r9
    rax = t119;

    // 0x141b3462c: mov r11, rdi
    r11 = v7260;

    // 0x141b3462f: xor r11, r9
    r11 = t120;

    // 0x141b34632: imul r11, r9
    r11 = t121;

    // 0x141b34636: mov rcx, r11
    rcx = v7399;

    // 0x141b34639: shr rcx, 0x3c
    rcx = t122;

    // 0x141b3463d: mov r8, r11
    r8 = v7399;

    // 0x141b34640: shr r8, 0x20
    r8 = t123;

    // 0x141b34644: shr r8, cl
    r8 = t124;

    // 0x141b34647: xor r8, r11
    r8 = t125;

    // 0x141b3464a: imul r8, r9
    r8 = t126;

    // 0x141b3464e: xor r8, rdx
    r8 = t127;

    // 0x141b3465b: mov r11, rdi
    r11 = v7260;

    // 0x141b3465e: xor r11, r9
    r11 = t128;

    // 0x141b34661: imul r11, r9
    r11 = t129;

    // 0x141b34665: mov rcx, r11
    rcx = v7457;

    // 0x141b34668: shr rcx, 0x3c
    rcx = t130;

    // 0x141b3466c: mov r15, r11
    r15 = v7457;

    // 0x141b3466f: shr r15, 0x20
    r15 = t131;

    // 0x141b34673: shr r15, cl
    r15 = t132;

    // 0x141b34680: xor rcx, r8
    rcx = t133;

    // 0x141b34683: or rcx, rax
    rcx = t134;

    // 0x141b34686: xor r15, r11
    r15 = t135;

    // 0x141b34689: imul r15, r9
    r15 = t136;

    // 0x141b3468d: xor r15, rdx
    r15 = t137;

    // 0x141b3469a: xor r8, r15
    r8 = t138;

    // 0x141b346a1: mov r10, qword ptr [rbp - 0x18]
    r10 = v2859;

    // 0x141b346a8: mov r12, qword ptr [rbp - 0x88]
    r12 = v5926;

    // 0x141b346b6: add rax, rbx
    rax = v6825;

    // 0x141b346d2: or r8, rcx
    r8 = t139;

    // 0x141b346da: sete cl
    rcx = t140;

    // 0x141b346e0: mov r8, rcx
    r8 = v7594;

    // 0x141b346ed: mov r15, rdi
    r15 = v7260;

    // 0x141b346f0: xor r15, r11
    r15 = t141;

    // 0x141b346f3: imul r15, r11
    r15 = t142;

    // 0x141b346f7: mov rcx, r15
    rcx = v7614;

    // 0x141b346fa: shr rcx, 0x3c
    rcx = t143;

    // 0x141b346fe: mov rdi, r15
    rdi = v7614;

    // 0x141b34701: shr rdi, 0x20
    rdi = t144;

    // 0x141b34705: shr rdi, cl
    rdi = t145;

    // 0x141b34708: xor rdi, r15
    rdi = t146;

    // 0x141b3470b: imul rdi, r11
    rdi = t147;

    // 0x141b3470f: xor rdi, rdx
    rdi = t148;

    // 0x141b34716: mov rcx, rdi
    rcx = v7654;

    // 0x141b34719: sub rcx, rbx
    rcx = t149;

    // 0x141b3471c: sub rcx, r14
    rcx = v7674;

    // 0x141b3471f: sub rcx, rsi
    rcx = v7682;

    // 0x141b34722: sub rcx, r9
    rcx = v7690;

    // 0x141b3472f: add rdx, rcx
    rdx = t150;

    // 0x141b34739: add rax, r9
    rax = v7716;

    // 0x141b34754: add rcx, rdx
    rcx = v7734;

    // 0x141b34764: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4775;

    // 0x141b3476b: mov rax, r11
    rax = v7793;

    // 0x141b34771: mov rdi, r13
    rdi = v6770;

    // 0x141b34774: or rdi, qword ptr [rbp - 0x20]
    rdi = v6667;

    // 0x141b34778: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3094;

    // 0x141b3477f: sub rax, rcx
    rax = t151;

    // 0x141b34782: mov r13, qword ptr [rbp - 0x30]
    r13 = v6407;

    // 0x141b34786: imul rax, r13
    rax = v7815;

    // 0x141b3478a: add rax, rcx
    rax = t152;

    // 0x141b3478d: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2818;

    // 0x141b34791: sub rdx, rax
    rdx = t153;

    // 0x141b34794: mov rsi, rdi
    rsi = v7806;

    // 0x141b347a7: mov r10, qword ptr [rbp - 8]
    r10 = v5606;

    // 0x141b347ae: add rax, rsi
    rax = v7829;

    // 0x141b347b1: sub rdx, rsi
    rdx = v7839;

    // 0x141b347b4: sub r10, rax
    r10 = t154;

    // 0x141b347b7: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7041;

    // 0x141b347bf: sub rdx, r10
    rdx = v7897;

    // 0x141b347c2: add r10, rax
    r10 = v7889;

    // 0x141b347c5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7566;

    // 0x141b347c9: or rcx, r8
    rcx = v7601;

    // 0x141b347d0: mov rax, qword ptr [rbp - 0x38]
    rax = v7193;

    // 0x141b347d4: or rax, rcx
    rax = v7937;

    // 0x141b347db: mov r8, rax
    r8 = v7957;

    // 0x141b347e5: add r10, rdx
    r10 = v7927;

    // 0x141b347f1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3055;

    // 0x141b347f5: mov rax, rsi
    rax = v8006;

    // 0x141b347fb: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6077;

    // 0x141b347ff: sub rdx, rax
    rdx = v8017;

    // 0x141b34806: add rdx, rax
    rdx = v8010;

    // 0x141b34809: mov rax, qword ptr [rbp - 0xb0]
    rax = v2997;

    // 0x141b34810: sub rax, rdx
    rax = v8039;

    // 0x141b34813: mov r9, rax
    r9 = v8041;

    // 0x141b3481a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5718;

    // 0x141b34821: sub rcx, rdx
    rcx = v8055;

    // 0x141b34824: sub rcx, r9
    rcx = v8057;

    // 0x141b34827: sub rax, r9
    rax = v8041;

    // 0x141b3482a: add r9, rdx
    r9 = v8031;

    // 0x141b34831: sub rax, rcx
    rax = v8073;

    // 0x141b34834: add r9, rcx
    r9 = v8089;

    // 0x141b3483b: add r9, rax
    r9 = v8109;

    // 0x141b3483e: mov rax, rsi
    rax = v8006;

    // 0x141b34841: mov rdx, rsi
    rdx = v8006;

    // 0x141b34862: or rsi, rdi
    rsi = v8161;

    // 0x141b348c8: or rsi, r14
    rsi = v8336;

    // 0x141b348cb: mov rcx, r11
    rcx = v7793;

    // 0x141b348e5: sub r11, rsi
    r11 = v8401;

    // 0x141b348e8: add r11, rcx
    r11 = v8408;

    // 0x141b348ef: add r11, rsi
    r11 = v8352;

    // 0x141b348f2: mov rax, qword ptr [rbp - 8]
    rax = v5606;

    // 0x141b348f6: mov rdi, rax
    rdi = v8443;

    // 0x141b3491c: or rdx, rcx
    rdx = v8483;

    // 0x141b3491f: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3042;

    // 0x141b34923: sub rsi, r11
    rsi = v8506;

    // 0x141b34926: mov r14, rsi
    r14 = v8508;

    // 0x141b3495d: mov rbx, qword ptr [rbp - 0x68]
    rbx = v5856;

    // 0x141b34961: mov r13, qword ptr [rbp - 0x60]
    r13 = v6028;

    // 0x141b34993: mov r13, qword ptr [rbp - 0xe8]
    r13 = v2673;

    // 0x141b3499a: mov rax, qword ptr [rbp - 0x18]
    rax = v7757;

    // 0x141b349c3: add r11, r14
    r11 = v8518;

    // 0x141b349c6: sub rdx, r11
    rdx = v8709;

    // 0x141b349c9: add rdx, rax
    rdx = v8726;

    // 0x141b349cc: sub rsi, r14
    rsi = v8508;

    // 0x141b349cf: mov r12, qword ptr [rbp - 0x28]
    r12 = v7041;

    // 0x141b349d7: sub rsi, rdx
    rsi = v8757;

    // 0x141b349da: add rdx, r11
    rdx = v8733;

    // 0x141b349dd: mov r15, qword ptr [rbp - 0xc0]
    r15 = v7957;

    // 0x141b349e8: add rdx, rsi
    rdx = v8789;

    // 0x141b349fc: mov r10, qword ptr [rbp - 0x88]
    r10 = v5926;

    // 0x141b34a06: mov r11, qword ptr [rbp - 0x48]
    r11 = v3055;

    // 0x141b34a0a: mov rdx, r11
    rdx = v8823;

    // 0x141b34a1d: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6407;

    // 0x141b34a21: mov rdx, rbx
    rdx = v8845;

    // 0x141b34a24: mov r14, qword ptr [rbp - 0x20]
    r14 = v7806;

    // 0x141b34a28: or rdx, r14
    rdx = v8847;

    // 0x141b34a2b: imul rdx, rax
    rdx = v8837;

    // 0x141b34a2f: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4834;

    // 0x141b34a3c: mov rdi, rsi
    rdi = v8872;

    // 0x141b34a56: sub rax, rsi
    rax = v8892;

    // 0x141b34a59: add rdx, rsi
    rdx = v8900;

    // 0x141b34a6d: add rcx, rax
    rcx = v8938;

    // 0x141b34a77: mov rcx, qword ptr [rbp - 8]
    rcx = v5606;

    // 0x141b34a7b: sub rcx, qword ptr [rbp - 0xa8]
    rcx = t155;

    // 0x141b34a82: mov rax, rbx
    rax = v8845;

    // 0x141b34a85: imul rcx, rbx
    rcx = v8963;

    // 0x141b34a97: imul rcx, rbx
    rcx = v8988;

    // 0x141b34aa5: imul rdx, rbx
    rdx = v8994;

    // 0x141b34aa9: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3081;

    // 0x141b34ab0: mov rdi, r11
    rdi = v8823;

    // 0x141b34ab3: sub rsi, r11
    rsi = v9000;

    // 0x141b34ab6: imul rax, rsi
    rax = v9004;

    // 0x141b34aba: add rdi, rax
    rdi = v9012;

    // 0x141b34abd: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3159;

    // 0x141b34ac4: sub r8, rdi
    r8 = t156;

    // 0x141b34acb: add rax, r8
    rax = v9012;

    // 0x141b34ace: sub rsi, rax
    rsi = t157;

    // 0x141b34ad1: mov rax, qword ptr [rbp - 0x70]
    rax = v2818;

    // 0x141b34ad5: sub rax, rdi
    rax = t158;

    // 0x141b34ad8: sub rax, r8
    rax = v9056;

    // 0x141b34adb: add r8, rdi
    r8 = v9016;

    // 0x141b34ae2: sub rsi, rax
    rsi = v9046;

    // 0x141b34ae5: add r8, rax
    r8 = v9072;

    // 0x141b34aec: add r8, rsi
    r8 = v9092;

    // 0x141b34b00: mov rsi, r10
    rsi = v8814;

    // 0x141b34b1d: or rsi, qword ptr [rbp - 0x110]
    rsi = v2923;

    // 0x141b34b24: mov r10, qword ptr [rbp - 0x100]
    r10 = v3146;

    // 0x141b34b2b: mov r8d, r10d
    r8 = t159;

    // 0x141b34b2e: mov r9, qword ptr [rbp - 0x90]
    r9 = v3094;

    // 0x141b34b35: sub r9, r8
    r9 = t160;

    // 0x141b34b38: mov r11, qword ptr [rbp - 0x10]
    r11 = v7937;

    // 0x141b34b3c: or rsi, r11
    rsi = v9156;

    // 0x141b34b3f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7193;

    // 0x141b34b43: or rsi, rbx
    rsi = v9180;

    // 0x141b34b46: imul r9, rsi
    r9 = v9170;

    // 0x141b34b4a: add r9, r8
    r9 = t161;

    // 0x141b34b54: mov r9, qword ptr [rbp - 0x108]
    r9 = v3107;

    // 0x141b34b78: imul r8, rsi
    r8 = v9231;

    // 0x141b34b86: mov eax, dword ptr [rbp - 0xb0]
    rax = t162;

    // 0x141b34b8c: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3120;

    // 0x141b34b93: sub r8, rax
    r8 = t163;

    // 0x141b34b96: imul r8, rsi
    r8 = v9277;

    // 0x141b34b9a: add r8, rax
    r8 = t164;

    // 0x141b34ba4: mov rax, qword ptr [rbp - 0x78]
    rax = v3042;

    // 0x141b34ba8: mov r8, qword ptr [rbp - 0x98]
    r8 = v3133;

    // 0x141b34baf: sub r8, rax
    r8 = t165;

    // 0x141b34bb2: imul r8, rsi
    r8 = v9312;

    // 0x141b34bb6: add r8, rax
    r8 = t166;

    // 0x141b34bc0: mov r9, qword ptr [rbp - 8]
    r9 = v8973;

    // 0x141b34bc4: add r9, qword ptr [rbp - 0xa8]
    r9 = t167;

    // 0x141b34bcb: mov r8, r10
    r8 = v9163;

    // 0x141b34bce: sub r8, r9
    r8 = t168;

    // 0x141b34be6: add r9, r14
    r9 = v9345;

    // 0x141b34be9: sub r8, r14
    r8 = v9355;

    // 0x141b34bec: mov rax, qword ptr [rbp - 0x40]
    rax = v6077;

    // 0x141b34bf0: sub rax, r9
    rax = t169;

    // 0x141b34bf7: sub r8, rax
    r8 = v9389;

    // 0x141b34bfe: add rax, r9
    rax = v9381;

    // 0x141b34c01: add rax, r8
    rax = v9423;

    // 0x141b34c0b: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2805;

    // 0x141b34c12: mov rax, qword ptr [rbp - 0x58]
    rax = v7222;

    // 0x141b34c1c: mov r9, rax
    r9 = v9454;

    // 0x141b34c3d: add rdi, rax
    rdi = v9484;

    // 0x141b34c51: add rax, qword ptr [rbp - 0x50]
    rax = t170;

    // 0x141b34c5d: mov r9, qword ptr [rbp - 0x80]
    r9 = v3029;

    // 0x141b34c71: add rdi, rax
    rdi = v9541;

    // 0x141b34c7b: sub rdx, rsi
    rdx = v8996;

    // 0x141b34c8f: sub rdx, rax
    rdx = v9568;

    // 0x141b34ca3: sub rdx, rdi
    rdx = v9590;

    // 0x141b34cba: add rcx, rsi
    rcx = v9634;

    // 0x141b34cbd: add rcx, rax
    rcx = v9642;

    // 0x141b34cc0: add rcx, rdi
    rcx = v9650;

    // 0x141b34cc3: add rcx, r8
    rcx = v9658;

    // 0x141b34cd7: mov r12, r13
    r12 = v8662;

    // 0x141b34ce1: pop rbp
    rbp = v2057;

    // 0x140437191: mov rsp, r12
    rsp = v9692;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7981;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8113;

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
    r9 = v8793;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8942;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9104;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9200;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9253;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9289;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9324;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9431;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9726;

    // 0x14014ff7b: mov rax, rcx
    rax = v9720;

    // 0x14014ff88: mov r10, rsi
    r10 = v9854;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x0;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9862;

    // 0x14014ff96: mov rcx, r10
    rcx = v9862;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9776;

    // 0x14014ffa3: xor rbx, r10
    rbx = v9884;

    // 0x14014ffaa: xor rbx, rsi
    rbx = v9900;

    // 0x14014ffad: shl rax, 0x30
    rax = t171;

    // 0x14014ffb1: or rax, r9
    rax = v9911;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffe8: xor rcx, rsi
    rcx = v9949;

    // 0x14014ffeb: xor rcx, rdx
    rcx = v9951;

    // 0x140150003: sub r9, rdx
    r9 = v9971;

    // 0x140150006: mov rdx, rax
    rdx = v9918;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t172;
    *(uint8_t*)0x7fff001fee4e = t173;
    *(uint8_t*)0x7fff001fee4d = t174;
    *(uint8_t*)0x7fff001fee4c = t175;
    *(uint8_t*)0x7fff001fee4b = t176;
    *(uint8_t*)0x7fff001fee4a = t177;
    *(uint8_t*)0x7fff001fee49 = t178;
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
    *(uint8_t*)0x7fff001fee77 = t179;
    *(uint8_t*)0x7fff001fee76 = t180;
    *(uint8_t*)0x7fff001fee75 = t181;
    *(uint8_t*)0x7fff001fee74 = t182;
    *(uint8_t*)0x7fff001fee73 = t183;
    *(uint8_t*)0x7fff001fee72 = t184;
    *(uint8_t*)0x7fff001fee71 = t185;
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
    *(uint8_t*)0x7fff001fee97 = t186;
    *(uint8_t*)0x7fff001fee96 = t187;
    *(uint8_t*)0x7fff001fee95 = t188;
    *(uint8_t*)0x7fff001fee94 = t189;
    *(uint8_t*)0x7fff001fee93 = t190;
    *(uint8_t*)0x7fff001fee92 = t191;
    *(uint8_t*)0x7fff001fee91 = t192;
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
    *(uint8_t*)0x7fff001feecf = t193;
    *(uint8_t*)0x7fff001feece = t194;
    *(uint8_t*)0x7fff001feecd = t195;
    *(uint8_t*)0x7fff001feecc = t196;
    *(uint8_t*)0x7fff001feecb = t197;
    *(uint8_t*)0x7fff001feeca = t198;
    *(uint8_t*)0x7fff001feec9 = t199;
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
    *(uint8_t*)0x7fff001fee27 = t200;
    *(uint8_t*)0x7fff001fee26 = t201;
    *(uint8_t*)0x7fff001fee25 = t202;
    *(uint8_t*)0x7fff001fee24 = t203;
    *(uint8_t*)0x7fff001fee23 = t204;
    *(uint8_t*)0x7fff001fee22 = t205;
    *(uint8_t*)0x7fff001fee21 = t206;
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
    *(uint8_t*)0x7fff001fef2f = t207;
    *(uint8_t*)0x7fff001fef2e = t208;
    *(uint8_t*)0x7fff001fef2d = t209;
    *(uint8_t*)0x7fff001fef2c = t210;
    *(uint8_t*)0x7fff001fef2b = t211;
    *(uint8_t*)0x7fff001fef2a = t212;
    *(uint8_t*)0x7fff001fef29 = t213;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t214;
    *(uint8_t*)0x7fff001fef3e = t215;
    *(uint8_t*)0x7fff001fef3d = t216;
    *(uint8_t*)0x7fff001fef3c = t217;
    *(uint8_t*)0x7fff001fef3b = t218;
    *(uint8_t*)0x7fff001fef3a = t219;
    *(uint8_t*)0x7fff001fef39 = t220;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t221;
    *(uint8_t*)0x7fff001fef46 = t222;
    *(uint8_t*)0x7fff001fef45 = t223;
    *(uint8_t*)0x7fff001fef44 = t224;
    *(uint8_t*)0x7fff001fef43 = t225;
    *(uint8_t*)0x7fff001fef42 = t226;
    *(uint8_t*)0x7fff001fef41 = t227;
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
    *(uint8_t*)0x7fff001fef67 = t228;
    *(uint8_t*)0x7fff001fef66 = t229;
    *(uint8_t*)0x7fff001fef65 = t230;
    *(uint8_t*)0x7fff001fef64 = t231;
    *(uint8_t*)0x7fff001fef63 = t232;
    *(uint8_t*)0x7fff001fef62 = t233;
    *(uint8_t*)0x7fff001fef61 = t234;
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
    *(uint8_t*)0x7fff001fef97 = t235;
    *(uint8_t*)0x7fff001fef96 = t236;
    *(uint8_t*)0x7fff001fef95 = t237;
    *(uint8_t*)0x7fff001fef94 = t238;
    *(uint8_t*)0x7fff001fef93 = t239;
    *(uint8_t*)0x7fff001fef92 = t240;
    *(uint8_t*)0x7fff001fef91 = t241;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t242;
    *(uint8_t*)0x7fff001fef9e = t243;
    *(uint8_t*)0x7fff001fef9d = t244;
    *(uint8_t*)0x7fff001fef9c = t245;
    *(uint8_t*)0x7fff001fef9b = t246;
    *(uint8_t*)0x7fff001fef9a = t247;
    *(uint8_t*)0x7fff001fef99 = t248;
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
    *(uint8_t*)0x7fff001fefb7 = t249;
    *(uint8_t*)0x7fff001fefb6 = t250;
    *(uint8_t*)0x7fff001fefb5 = t251;
    *(uint8_t*)0x7fff001fefb4 = t252;
    *(uint8_t*)0x7fff001fefb3 = t253;
    *(uint8_t*)0x7fff001fefb2 = t254;
    *(uint8_t*)0x7fff001fefb1 = t255;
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

    // 0x14041a785: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14001240c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14001241a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14001242f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141b3372b: push rbp
    *(uint8_t*)0x7fff001fee37 = t228;
    *(uint8_t*)0x7fff001fee36 = t229;
    *(uint8_t*)0x7fff001fee35 = t230;
    *(uint8_t*)0x7fff001fee34 = t231;
    *(uint8_t*)0x7fff001fee33 = t232;
    *(uint8_t*)0x7fff001fee32 = t233;
    *(uint8_t*)0x7fff001fee31 = t234;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141b3373a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xe2;
    *(uint8_t*)0x7fff001fed7e = 0x51;
    *(uint8_t*)0x7fff001fed7d = 0x4d;
    *(uint8_t*)0x7fff001fed7c = 0x86;
    *(uint8_t*)0x7fff001fed7b = 0x89;
    *(uint8_t*)0x7fff001fed7a = 0x7c;
    *(uint8_t*)0x7fff001fed79 = 0x3a;
    *(uint64_t*)0x7fff001fed78 = v2805;

    // 0x141b33746: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t256;
    *(uint8_t*)0x7fff001fedc6 = t257;
    *(uint8_t*)0x7fff001fedc5 = t258;
    *(uint8_t*)0x7fff001fedc4 = t259;
    *(uint8_t*)0x7fff001fedc3 = t260;
    *(uint8_t*)0x7fff001fedc2 = t261;
    *(uint8_t*)0x7fff001fedc1 = t262;
    *(uint64_t*)0x7fff001fedc0 = v2818;

    // 0x141b3376b: cmp r14, rax
    *(bytes<0>*)<sym> = 0x4285ff55b5498bb6;

    // 0x141b33774: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2859;

    // 0x141b33784: cmp r14, rax
    *(bytes<0>*)<sym> = 0x77527fed03eb0276;

    // 0x141b3378a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2891;

    // 0x141b337a2: cmp r14, rax
    *(bytes<0>*)<sym> = 0x77527fed03eb0275;

    // 0x141b337ab: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2923;

    // 0x141b337e4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t263;
    *(uint8_t*)0x7fff001fed86 = t264;
    *(uint8_t*)0x7fff001fed85 = t265;
    *(uint8_t*)0x7fff001fed84 = t266;
    *(uint8_t*)0x7fff001fed83 = t267;
    *(uint8_t*)0x7fff001fed82 = t268;
    *(uint8_t*)0x7fff001fed81 = t269;
    *(uint64_t*)0x7fff001fed80 = v2997;

    // 0x141b33806: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t270;
    *(uint8_t*)0x7fff001fedfe = t271;
    *(uint8_t*)0x7fff001fedfd = t272;
    *(uint8_t*)0x7fff001fedfc = t273;
    *(uint8_t*)0x7fff001fedfb = t274;
    *(uint8_t*)0x7fff001fedfa = t275;
    *(uint8_t*)0x7fff001fedf9 = t276;
    *(uint64_t*)0x7fff001fedf8 = v3016;

    // 0x141b33812: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v3029;

    // 0x141b3381e: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t277;
    *(uint8_t*)0x7fff001fedbe = t278;
    *(uint8_t*)0x7fff001fedbd = t279;
    *(uint8_t*)0x7fff001fedbc = t280;
    *(uint8_t*)0x7fff001fedbb = t281;
    *(uint8_t*)0x7fff001fedba = t282;
    *(uint8_t*)0x7fff001fedb9 = t283;
    *(uint64_t*)0x7fff001fedb8 = v3042;

    // 0x141b3382a: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v3055;

    // 0x141b33836: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t284;
    *(uint8_t*)0x7fff001fed8e = t285;
    *(uint8_t*)0x7fff001fed8d = t286;
    *(uint8_t*)0x7fff001fed8c = t287;
    *(uint8_t*)0x7fff001fed8b = t288;
    *(uint8_t*)0x7fff001fed8a = t289;
    *(uint8_t*)0x7fff001fed89 = t290;
    *(uint64_t*)0x7fff001fed88 = v3068;

    // 0x141b33845: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = t291;
    *(uint8_t*)0x7fff001fed46 = t292;
    *(uint8_t*)0x7fff001fed45 = t293;
    *(uint8_t*)0x7fff001fed44 = t294;
    *(uint8_t*)0x7fff001fed43 = t295;
    *(uint8_t*)0x7fff001fed42 = t296;
    *(uint8_t*)0x7fff001fed41 = t297;
    *(uint64_t*)0x7fff001fed40 = v3081;

    // 0x141b33854: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t298;
    *(uint8_t*)0x7fff001feda6 = t299;
    *(uint8_t*)0x7fff001feda5 = t300;
    *(uint8_t*)0x7fff001feda4 = t301;
    *(uint8_t*)0x7fff001feda3 = t302;
    *(uint8_t*)0x7fff001feda2 = t303;
    *(uint8_t*)0x7fff001feda1 = t304;
    *(uint64_t*)0x7fff001feda0 = v3094;

    // 0x141b33863: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3107;

    // 0x141b33872: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t305;
    *(uint8_t*)0x7fff001fed96 = t306;
    *(uint8_t*)0x7fff001fed95 = t307;
    *(uint8_t*)0x7fff001fed94 = t308;
    *(uint8_t*)0x7fff001fed93 = t309;
    *(uint8_t*)0x7fff001fed92 = t310;
    *(uint8_t*)0x7fff001fed91 = t311;
    *(uint64_t*)0x7fff001fed90 = v3120;

    // 0x141b33881: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t312;
    *(uint8_t*)0x7fff001fed9e = t313;
    *(uint8_t*)0x7fff001fed9d = t314;
    *(uint8_t*)0x7fff001fed9c = t315;
    *(uint8_t*)0x7fff001fed9b = t316;
    *(uint8_t*)0x7fff001fed9a = t317;
    *(uint8_t*)0x7fff001fed99 = t318;
    *(uint64_t*)0x7fff001fed98 = v3133;

    // 0x141b33890: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t319;
    *(uint8_t*)0x7fff001fed36 = t320;
    *(uint8_t*)0x7fff001fed35 = t321;
    *(uint8_t*)0x7fff001fed34 = t322;
    *(uint8_t*)0x7fff001fed33 = t323;
    *(uint8_t*)0x7fff001fed32 = t324;
    *(uint8_t*)0x7fff001fed31 = t325;
    *(uint64_t*)0x7fff001fed30 = v3146;

    // 0x141b3389f: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x6a;
    *(uint8_t*)0x7fff001fed3e = 0x24;
    *(uint8_t*)0x7fff001fed3d = 0x39;
    *(uint8_t*)0x7fff001fed3c = 0xb3;
    *(uint8_t*)0x7fff001fed3b = 0xe0;
    *(uint8_t*)0x7fff001fed3a = 0xab;
    *(uint8_t*)0x7fff001fed39 = 0x8c;
    *(uint64_t*)0x7fff001fed38 = v3159;

    // 0x141b338b0: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fed17 = t291;
    *(uint8_t*)0x7fff001fed16 = t292;
    *(uint8_t*)0x7fff001fed15 = t293;
    *(uint8_t*)0x7fff001fed14 = t294;
    *(uint8_t*)0x7fff001fed13 = t295;
    *(uint8_t*)0x7fff001fed12 = t296;
    *(uint8_t*)0x7fff001fed11 = t297;
    *(uint64_t*)0x7fff001fed10 = v3081;

    // 0x141b338e8: mov qword ptr [rdi + rsi], r15
    *(uint8_t*)0x7fff001fed17 = t326;
    *(uint8_t*)0x7fff001fed16 = t327;
    *(uint8_t*)0x7fff001fed15 = t328;
    *(uint8_t*)0x7fff001fed14 = t329;
    *(uint8_t*)0x7fff001fed13 = t330;
    *(uint8_t*)0x7fff001fed12 = t331;
    *(uint8_t*)0x7fff001fed11 = t332;
    *(uint64_t*)0x7fff001fed10 = v3014;

    // 0x141b33920: mov qword ptr [rdi + rsi], r9
    *(uint8_t*)0x7fff001fed17 = t284;
    *(uint8_t*)0x7fff001fed16 = t285;
    *(uint8_t*)0x7fff001fed15 = t286;
    *(uint8_t*)0x7fff001fed14 = t287;
    *(uint8_t*)0x7fff001fed13 = t288;
    *(uint8_t*)0x7fff001fed12 = t289;
    *(uint8_t*)0x7fff001fed11 = t290;
    *(uint64_t*)0x7fff001fed10 = v3068;

    // 0x141b33958: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001fed10 = v3012;

    // 0x141b33990: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fed17 = t270;
    *(uint8_t*)0x7fff001fed16 = t271;
    *(uint8_t*)0x7fff001fed15 = t272;
    *(uint8_t*)0x7fff001fed14 = t273;
    *(uint8_t*)0x7fff001fed13 = t274;
    *(uint8_t*)0x7fff001fed12 = t275;
    *(uint8_t*)0x7fff001fed11 = t276;
    *(uint64_t*)0x7fff001fed10 = v3016;

    // 0x141b339c8: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001fed17 = t312;
    *(uint8_t*)0x7fff001fed16 = t313;
    *(uint8_t*)0x7fff001fed15 = t314;
    *(uint8_t*)0x7fff001fed14 = t315;
    *(uint8_t*)0x7fff001fed13 = t316;
    *(uint8_t*)0x7fff001fed12 = t317;
    *(uint8_t*)0x7fff001fed11 = t318;
    *(uint64_t*)0x7fff001fed10 = v3133;

    // 0x141b339dc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2940;

    // 0x141b339f4: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v2979;

    // 0x141b33a08: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed17 = t298;
    *(uint8_t*)0x7fff001fed16 = t299;
    *(uint8_t*)0x7fff001fed15 = t300;
    *(uint8_t*)0x7fff001fed14 = t301;
    *(uint8_t*)0x7fff001fed13 = t302;
    *(uint8_t*)0x7fff001fed12 = t303;
    *(uint8_t*)0x7fff001fed11 = t304;
    *(uint64_t*)0x7fff001fed10 = v3094;

    // 0x141b33ad4: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3737;

    // 0x141b33aec: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141b33b3b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b33b5e: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xe7eb86706abf8e34;

    // 0x141b33b75: mov qword ptr [rdi + rsi], r13
    *(uint8_t*)0x7fff001fed17 = t333;
    *(uint8_t*)0x7fff001fed16 = t334;
    *(uint8_t*)0x7fff001fed15 = t335;
    *(uint8_t*)0x7fff001fed14 = t336;
    *(uint8_t*)0x7fff001fed13 = t337;
    *(uint8_t*)0x7fff001fed12 = t338;
    *(uint8_t*)0x7fff001fed11 = t339;
    *(uint64_t*)0x7fff001fed10 = v3975;

    // 0x141b33bd2: movups xmmword ptr [r8 + rcx], xmm0
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint8_t*)0x7fff001fed08 = 0x0;
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint128_t*)0x7fff001fed00 = 0x0;

    // 0x141b33d1a: mov dword ptr [rdi + rsi], r13d
    *(uint8_t*)0x7fff001fed03 = t337;
    *(uint8_t*)0x7fff001fed02 = t338;
    *(uint8_t*)0x7fff001fed01 = t339;
    *(uint32_t*)0x7fff001fed00 = t340;

    // 0x141b33d64: mov dword ptr [rdi + rsi], eax
    *(uint8_t*)0x7fff001fed03 = t341;
    *(uint8_t*)0x7fff001fed02 = t342;
    *(uint8_t*)0x7fff001fed01 = t343;
    *(uint32_t*)0x7fff001fed00 = t344;

    // 0x141b33d98: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4576;

    // 0x141b33db0: mov dword ptr [rcx + rsi], eax
    *(uint8_t*)0x7fff001fed03 = t345;
    *(uint8_t*)0x7fff001fed02 = t346;
    *(uint8_t*)0x7fff001fed01 = t347;
    *(uint32_t*)0x7fff001fed00 = t348;

    // 0x141b33dfc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4775;

    // 0x141b33e3d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x2b;
    *(uint8_t*)0x7fff001fed56 = 0xc3;
    *(uint8_t*)0x7fff001fed55 = 0x10;
    *(uint8_t*)0x7fff001fed54 = 0xad;
    *(uint8_t*)0x7fff001fed53 = 0x1b;
    *(uint8_t*)0x7fff001fed52 = 0xf0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4834;

    // 0x141b33e59: mov qword ptr [rdi + rcx], r8
    *(uint64_t*)0x7fff001fed10 = v4826;

    // 0x141b33e94: mov qword ptr [rdx + r8], rcx
    *(uint64_t*)0x7fff001fed10 = v4861;

    // 0x141b33eb9: mov qword ptr [rbp - 0x50], r12
    *(uint64_t*)0x7fff001fede0 = v4272;

    // 0x141b33f05: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5077;

    // 0x141b33f19: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4246;

    // 0x141b33f74: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v5241;

    // 0x141b33fa9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5311;

    // 0x141b33fbd: mov eax, r15d
    *(bytes<0>*)<sym> = t349;

    // 0x141b33fc0: and eax, 0x15df2392
    *(bytes<0>*)<sym> = t350;

    // 0x141b33fc5: add eax, eax
    *(bytes<0>*)<sym> = t351;

    // 0x141b33fcc: lea ebx, [r15 + rcx]
    *(bytes<0>*)<sym> = t352;

    // 0x141b33fd6: and ebx, r10d
    *(bytes<0>*)<sym> = t353;

    // 0x141b33fd9: neg eax
    *(bytes<0>*)<sym> = t354;

    // 0x141b33fdb: lea r9d, [r15 + rax]
    *(bytes<0>*)<sym> = t355;

    // 0x141b33fdf: add r9d, 0x35df2392
    *(bytes<0>*)<sym> = t356;

    // 0x141b33fe6: and r9d, r10d
    *(bytes<0>*)<sym> = t357;

    // 0x141b33ff7: and esi, 0x223ca413
    *(bytes<0>*)<sym> = t358;

    // 0x141b33fff: cmp ebx, ecx
    *(bytes<0>*)<sym> = t359;

    // 0x141b34007: cmp r9d, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x141b3400d: add edx, edi
    *(bytes<0>*)<sym> = t361;

    // 0x141b34014: add ecx, edx
    *(bytes<0>*)<sym> = t362;

    // 0x141b34018: sub ecx, esi
    *(bytes<0>*)<sym> = t363;

    // 0x141b3401a: sub ecx, eax
    *(bytes<0>*)<sym> = t364;

    // 0x141b34026: and ebx, r10d
    *(bytes<0>*)<sym> = t365;

    // 0x141b34029: and r8d, r10d
    *(bytes<0>*)<sym> = t366;

    // 0x141b3403b: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = t367;

    // 0x141b3404c: cmp ebx, edx
    *(bytes<0>*)<sym> = t368;

    // 0x141b34054: cmp r8d, ebx
    *(bytes<0>*)<sym> = t369;

    // 0x141b3405f: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v5606;

    // 0x141b34070: add esi, eax
    *(bytes<0>*)<sym> = t370;

    // 0x141b34072: neg esi
    *(bytes<0>*)<sym> = t371;

    // 0x141b34074: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t372;

    // 0x141b3408e: movzx eax, dl
    *(bytes<0>*)<sym> = t373;
    *(bytes<0>*)<sym> = t374;

    // 0x141b340a8: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = t375;
    *(uint8_t*)0x7fff001fed6e = t376;
    *(uint8_t*)0x7fff001fed6d = t377;
    *(uint8_t*)0x7fff001fed6c = t378;
    *(uint8_t*)0x7fff001fed6b = t379;
    *(uint8_t*)0x7fff001fed6a = t380;
    *(uint8_t*)0x7fff001fed69 = t381;
    *(uint64_t*)0x7fff001fed68 = v5718;

    // 0x141b34117: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0xf6;
    *(uint8_t*)0x7fff001fedce = 0xae;
    *(uint8_t*)0x7fff001fedcd = 0x85;
    *(uint8_t*)0x7fff001fedcc = 0x22;
    *(uint8_t*)0x7fff001fedcb = 0x74;
    *(uint8_t*)0x7fff001fedca = 0x5a;
    *(uint8_t*)0x7fff001fedc9 = 0xd;
    *(uint64_t*)0x7fff001fedc8 = v5856;

    // 0x141b341b7: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x14;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v6028;

    // 0x141b3423e: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6077;

    // 0x141b342f8: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6407;

    // 0x141b343c3: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = 0x2e;
    *(uint8_t*)0x7fff001fedae = 0x3f;
    *(uint8_t*)0x7fff001fedad = 0xae;
    *(uint8_t*)0x7fff001fedac = 0x1c;
    *(uint8_t*)0x7fff001fedab = 0xe8;
    *(uint8_t*)0x7fff001fedaa = 0x4b;
    *(uint8_t*)0x7fff001feda9 = 0x5b;
    *(uint64_t*)0x7fff001feda8 = v5926;

    // 0x141b343d0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6667;

    // 0x141b34422: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fed17 = t375;
    *(uint8_t*)0x7fff001fed16 = t376;
    *(uint8_t*)0x7fff001fed15 = t377;
    *(uint8_t*)0x7fff001fed14 = t378;
    *(uint8_t*)0x7fff001fed13 = t379;
    *(uint8_t*)0x7fff001fed12 = t380;
    *(uint8_t*)0x7fff001fed11 = t381;
    *(uint64_t*)0x7fff001fed10 = v5718;

    // 0x141b3450f: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7041;

    // 0x141b3455c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd7031356033a621d;

    // 0x141b3458e: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7193;

    // 0x141b3459c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x3c;
    *(uint8_t*)0x7fff001fedde = 0x66;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0xe;
    *(uint8_t*)0x7fff001feddb = 0xe2;
    *(uint8_t*)0x7fff001fedda = 0xb5;
    *(uint8_t*)0x7fff001fedd9 = 0x7b;
    *(uint64_t*)0x7fff001fedd8 = v7222;

    // 0x141b346ca: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7566;

    // 0x141b34712: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t382;
    *(uint8_t*)0x7fff001fede6 = t383;
    *(uint8_t*)0x7fff001fede5 = t384;
    *(uint8_t*)0x7fff001fede4 = t385;
    *(uint8_t*)0x7fff001fede3 = t386;
    *(uint8_t*)0x7fff001fede2 = t387;
    *(uint8_t*)0x7fff001fede1 = t388;
    *(uint64_t*)0x7fff001fede0 = v7654;

    // 0x141b34749: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7601;

    // 0x141b34757: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x39;
    *(uint8_t*)0x7fff001fee1e = 0x98;
    *(uint8_t*)0x7fff001fee1d = 0x4e;
    *(uint8_t*)0x7fff001fee1c = 0xe6;
    *(uint8_t*)0x7fff001fee1b = 0x72;
    *(uint8_t*)0x7fff001fee1a = 0x9e;
    *(uint8_t*)0x7fff001fee19 = 0x82;
    *(uint64_t*)0x7fff001fee18 = v7757;

    // 0x141b34797: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7806;

    // 0x141b347cc: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7937;

    // 0x141b347de: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7957;

    // 0x141b34880: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xff800001;

    // 0x141b34893: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141b3489e: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x141b348ae: cmp eax, edi
    *(bytes<0>*)<sym> = 0x1fffff;

    // 0x141b3494e: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x141b34965: mov qword ptr [rcx + rbx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8581;

    // 0x141b3497c: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141b34988: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0xfffc0001;

    // 0x141b34990: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x3ffff;

    // 0x141b3499e: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x98;
    *(uint8_t*)0x7fff001fee45 = 0x4e;
    *(uint8_t*)0x7fff001fee44 = 0xe6;
    *(uint8_t*)0x7fff001fee43 = 0x72;
    *(uint8_t*)0x7fff001fee42 = 0x9e;
    *(uint8_t*)0x7fff001fee41 = 0x82;
    *(uint64_t*)0x7fff001fee40 = v8664;

    // 0x141b349a2: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t389;
    *(uint8_t*)0x7fff001fee4e = t390;
    *(uint8_t*)0x7fff001fee4d = t391;
    *(uint8_t*)0x7fff001fee4c = t392;
    *(uint8_t*)0x7fff001fee4b = t393;
    *(uint8_t*)0x7fff001fee4a = t394;
    *(uint8_t*)0x7fff001fee49 = t395;
    *(uint64_t*)0x7fff001fee48 = v7981;

    // 0x141b349a9: mov qword ptr [r13 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v8113;

    // 0x141b349eb: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8793;

    // 0x141b34a70: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8942;

    // 0x141b34a89: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t396;
    *(uint8_t*)0x7fff001fee2e = t397;
    *(uint8_t*)0x7fff001fee2d = t398;
    *(uint8_t*)0x7fff001fee2c = t399;
    *(uint8_t*)0x7fff001fee2b = t400;
    *(uint8_t*)0x7fff001fee2a = t401;
    *(uint8_t*)0x7fff001fee29 = t402;
    *(uint64_t*)0x7fff001fee28 = v8973;

    // 0x141b34aef: mov qword ptr [r13 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t403;
    *(uint8_t*)0x7fff001fef46 = t404;
    *(uint8_t*)0x7fff001fef45 = t405;
    *(uint8_t*)0x7fff001fef44 = t406;
    *(uint8_t*)0x7fff001fef43 = t407;
    *(uint8_t*)0x7fff001fef42 = t408;
    *(uint8_t*)0x7fff001fef41 = t409;
    *(uint64_t*)0x7fff001fef40 = v9104;

    // 0x141b34b2b: mov r8d, r10d
    *(bytes<0>*)<sym> = t410;

    // 0x141b34b4d: mov qword ptr [r13 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t411;
    *(uint8_t*)0x7fff001fef66 = t412;
    *(uint8_t*)0x7fff001fef65 = t413;
    *(uint8_t*)0x7fff001fef64 = t414;
    *(uint8_t*)0x7fff001fef63 = t415;
    *(uint8_t*)0x7fff001fef62 = t416;
    *(uint8_t*)0x7fff001fef61 = t417;
    *(uint64_t*)0x7fff001fef60 = v9200;

    // 0x141b34b7f: mov qword ptr [r13 + 0x128], r9
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9253;

    // 0x141b34b86: mov eax, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t418;

    // 0x141b34b9d: mov qword ptr [r13 + 0x150], r8
    *(uint8_t*)0x7fff001fef97 = t419;
    *(uint8_t*)0x7fff001fef96 = t420;
    *(uint8_t*)0x7fff001fef95 = t421;
    *(uint8_t*)0x7fff001fef94 = t422;
    *(uint8_t*)0x7fff001fef93 = t423;
    *(uint8_t*)0x7fff001fef92 = t424;
    *(uint8_t*)0x7fff001fef91 = t425;
    *(uint64_t*)0x7fff001fef90 = v9289;

    // 0x141b34bb9: mov qword ptr [r13 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t426;
    *(uint8_t*)0x7fff001fef9e = t427;
    *(uint8_t*)0x7fff001fef9d = t428;
    *(uint8_t*)0x7fff001fef9c = t429;
    *(uint8_t*)0x7fff001fef9b = t430;
    *(uint8_t*)0x7fff001fef9a = t431;
    *(uint8_t*)0x7fff001fef99 = t432;
    *(uint64_t*)0x7fff001fef98 = v9324;

    // 0x141b34c04: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t433;
    *(uint8_t*)0x7fff001fefb6 = t434;
    *(uint8_t*)0x7fff001fefb5 = t435;
    *(uint8_t*)0x7fff001fefb4 = t436;
    *(uint8_t*)0x7fff001fefb3 = t437;
    *(uint8_t*)0x7fff001fefb2 = t438;
    *(uint8_t*)0x7fff001fefb1 = t439;
    *(uint64_t*)0x7fff001fefb0 = v9431;

    // 0x141b34c40: mov qword ptr [r13 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v9496;

    // 0x141b34c74: mov qword ptr [r13 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v9549;

    // 0x140437194: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x71;
    *(uint64_t*)0x7fff001fee38 = 0x140437199;

    // 0x1404371a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x71;
    *(uint64_t*)0x7fff001feff8 = 0x1404371a5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t440;
    *(uint8_t*)0x7fff001feff6 = t441;
    *(uint8_t*)0x7fff001feff5 = t442;
    *(uint8_t*)0x7fff001feff4 = t443;
    *(uint8_t*)0x7fff001feff3 = t444;
    *(uint8_t*)0x7fff001feff2 = t445;
    *(uint8_t*)0x7fff001feff1 = t446;
    *(uint64_t*)0x7fff001feff0 = v9732;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t447;
    *(uint8_t*)0x7fff001fefee = t448;
    *(uint8_t*)0x7fff001fefed = t449;
    *(uint8_t*)0x7fff001fefec = t450;
    *(uint8_t*)0x7fff001fefeb = t451;
    *(uint8_t*)0x7fff001fefea = t452;
    *(uint8_t*)0x7fff001fefe9 = t453;
    *(uint64_t*)0x7fff001fefe8 = v9740;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t454;
    *(uint8_t*)0x7fff001fefe6 = t455;
    *(uint8_t*)0x7fff001fefe5 = t456;
    *(uint8_t*)0x7fff001fefe4 = t457;
    *(uint8_t*)0x7fff001fefe3 = t458;
    *(uint8_t*)0x7fff001fefe2 = t459;
    *(uint8_t*)0x7fff001fefe1 = t460;
    *(uint64_t*)0x7fff001fefe0 = v9772;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t461;
    *(uint8_t*)0x7fff001fefde = t462;
    *(uint8_t*)0x7fff001fefdd = t463;
    *(uint8_t*)0x7fff001fefdc = t464;
    *(uint8_t*)0x7fff001fefdb = t465;
    *(uint8_t*)0x7fff001fefda = t466;
    *(uint8_t*)0x7fff001fefd9 = t467;
    *(uint64_t*)0x7fff001fefd8 = v9770;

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
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;
```
