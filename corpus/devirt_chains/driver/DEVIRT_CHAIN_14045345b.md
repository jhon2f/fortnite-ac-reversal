# Devirtualized pseudocode — chain driver_14045345b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045345b` |
| seed | `0x6db86fe62a0d9c69` |
| insns_emulated | `4000` |
| expected_insns | `1894` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255c0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1792 |
| raw mem_writes | 5760 |
| stmts after lifting | 3618 |
| constant-only writes before fold | 2270 |
| constant-only writes after fold  | 2270 |
| byte-stores coalesced | 179 |
| stmts killed by DCE | 1518 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255c2
```

## CSE common sub-expressions

```
    t1 = (v5346 - v5305)
    t2 = (v5596 * v5305)
    t3 = -(v5305)
    t4 = -(v5735)
    t5 = (v5910 & v5906)
    t6 = (v5912 + v5912)
    t7 = (v5908 + v5906)
    t8 = (v5927 - v5919)
    t9 = (v5929 & v5939)
   t10 = (v5931 & v5939)
   t11 = (v5975 >> 0x28)
   t12 = (v5908 >> 0x27)
   t13 = zext<?>(v5991)
   t14 = concat(0x0, (((~(v6008) & ~(v6012)) == 1) ? 0x1 : 0x0))
   t15 = zext<?>(v6016)
   t16 = zext<?>(v6093)
   t17 = zext<?>(v6102)
   t18 = (v5948 - v5955)
   t19 = zext<?>(v6125)
   t20 = (v6126 << 0x28)
   t21 = (v6117 + v6134)
   t22 = (v6810 >> 0x23)
   t23 = (v6842 & v6793)
   t24 = (v6851 & v6727)
   t25 = (v6967 >> 0x23)
   t26 = (v6934 & v6793)
   t27 = (v6997 >> 0x24)
   t28 = zext<?>(v7014)
   t29 = (v6936 & v6793)
   t30 = (v7038 << 0x24)
   t31 = (v7046 | v7023)
   t32 = (v7071 - v7053)
   t33 = (v9070 - v9072)
   t34 = (v10510 & v10512)
   t35 = (v10514 + v10514)
   t36 = (v10508 + v10512)
   t37 = (v10529 - v10521)
   t38 = (v10508 >> 0x28)
   t39 = zext<?>(v10561)
   t40 = (v10569 * v10571)
   t41 = (v10589 * v10571)
   t42 = (v10541 & v10627)
   t43 = (v10531 & v10627)
   t44 = (v10543 >> 0x29)
   t45 = zext<?>(v10667)
   t46 = (v10533 & v10627)
   t47 = zext<?>(v10691)
   t48 = (v10692 << 0x29)
   t49 = (v10707 + v10700)
   t50 = (v10870 - v10872)
   t51 = zext<?>(v11094)
   t52 = zext<?>(v11102)
   t53 = zext<?>(v11117)
   t54 = zext<?>(v11120)
   t55 = zext<?>(v11128)
   t56 = (v11154 >> 0x1e)
   t57 = zext<?>(v11163)
   t58 = zext<?>(v11166)
   t59 = zext<?>(v11174)
   t60 = zext<?>(v11177)
   t61 = concat(0x0, (((~(v11211) & ~(v11215)) == 1) ? 0x1 : 0x0))
   t62 = zext<?>(v11229)
   t63 = zext<?>(v11245)
   t64 = zext<?>(v11254)
   t65 = (v11246 << 0x1e)
   t66 = (v11092 >> 0x3c)
   t67 = concat(0x0, extract<7:0>(v11285))
   t68 = concat(extract<63:8>(v11167), 0x0)
   t69 = concat(extract<63:8>(v11395), (((~(v11361) & ~(v11365)) == 1) ? 0x1 : 0x0))
   t70 = zext<?>(v11423)
   t71 = zext<?>(v11432)
   t72 = concat(0x0, ((v11446 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, ((((~(v11211) & ~(v11215)) == 1) ? 0x1 : 0x0) & ((v11446 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, (((((~(v11211) & ~(v11215)) == 1) ? 0x1 : 0x0) & ((v11446 == 1) ? 0x1 : 0x0)) | (((~(v11361) & ~(v11365)) == 1) ? 0x1 : 0x0)))
   t75 = concat(0x0, ((((((~(v11211) & ~(v11215)) == 1) ? 0x1 : 0x0) & ((v11446 == 1) ? 0x1 : 0x0)) | (((~(v11361) & ~(v11365)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11285)))
   t76 = concat(0x0, (extract<7:0>(v11285) - ((((((~(v11211) & ~(v11215)) == 1) ? 0x1 : 0x0) & ((v11446 == 1) ? 0x1 : 0x0)) | (((~(v11361) & ~(v11365)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11285))))
   t77 = (v11496 & v11269)
   t78 = zext<?>(v11506)
   t79 = (v11507 << 0x3c)
   t80 = (v11498 | v11509)
   t81 = (v11548 & v11550)
   t82 = (v11538 & v11550)
   t83 = (v11573 >> 0x24)
   t84 = zext<?>(v11584)
   t85 = zext<?>(v11600)
   t86 = zext<?>(v11624)
   t87 = (v11625 << 0x24)
   t88 = (v11653 - v11516)
   t89 = (v11701 - v11674)
   t90 = (v11684 - v11674)
   t91 = (v11731 + v11723)
   t92 = (v11975 - v11527)
   t93 = (v11985 + v11527)
   t94 = (v12166 * v12168)
   t95 = (v12808 * v12806)
   t96 = (v12814 >> 0x20)
   t97 = (v12823 >> 0x3c)
   t98 = (v12816 >> (zext<64>(extract<7:0>(v12825)) & 0x3f))
   t99 = (v12832 ^ v12810)
  t100 = (v12841 * v12806)
  t101 = (v12848 ^ v12802)
  t102 = (v12873 * v12852)
  t103 = -(v12875)
  t104 = (v12891 * v12852)
  t105 = (v12897 ^ v12802)
  t106 = (v12899 ^ v12893)
  t107 = (v12913 * v12852)
  t108 = (v12919 - v12915)
  t109 = extract<63:56>(v2048)
  t110 = extract<55:48>(v2048)
  t111 = extract<47:40>(v2048)
  t112 = extract<39:32>(v2048)
  t113 = extract<31:24>(v2048)
  t114 = extract<23:16>(v2048)
  t115 = extract<15:8>(v2048)
  t116 = extract<63:56>(v2050)
  t117 = extract<55:48>(v2050)
  t118 = extract<47:40>(v2050)
  t119 = extract<39:32>(v2050)
  t120 = extract<31:24>(v2050)
  t121 = extract<23:16>(v2050)
  t122 = extract<15:8>(v2050)
  t123 = extract<63:56>(v2054)
  t124 = extract<55:48>(v2054)
  t125 = extract<47:40>(v2054)
  t126 = extract<39:32>(v2054)
  t127 = extract<31:24>(v2054)
  t128 = extract<23:16>(v2054)
  t129 = extract<15:8>(v2054)
  t130 = extract<63:56>(v2058)
  t131 = extract<55:48>(v2058)
  t132 = extract<47:40>(v2058)
  t133 = extract<39:32>(v2058)
  t134 = extract<31:24>(v2058)
  t135 = extract<23:16>(v2058)
  t136 = extract<15:8>(v2058)
  t137 = extract<63:56>(v2056)
  t138 = extract<55:48>(v2056)
  t139 = extract<47:40>(v2056)
  t140 = extract<39:32>(v2056)
  t141 = extract<31:24>(v2056)
  t142 = extract<23:16>(v2056)
  t143 = extract<15:8>(v2056)
  t144 = extract<63:56>(v2051)
  t145 = extract<55:48>(v2051)
  t146 = extract<47:40>(v2051)
  t147 = extract<39:32>(v2051)
  t148 = extract<31:24>(v2051)
  t149 = extract<23:16>(v2051)
  t150 = extract<15:8>(v2051)
  t151 = extract<63:56>(v2053)
  t152 = extract<55:48>(v2053)
  t153 = extract<47:40>(v2053)
  t154 = extract<39:32>(v2053)
  t155 = extract<31:24>(v2053)
  t156 = extract<23:16>(v2053)
  t157 = extract<15:8>(v2053)
  t158 = extract<63:56>(v2055)
  t159 = extract<55:48>(v2055)
  t160 = extract<47:40>(v2055)
  t161 = extract<39:32>(v2055)
  t162 = extract<31:24>(v2055)
  t163 = extract<23:16>(v2055)
  t164 = extract<15:8>(v2055)
  t165 = extract<63:56>(v2057)
  t166 = extract<55:48>(v2057)
  t167 = extract<47:40>(v2057)
  t168 = extract<39:32>(v2057)
  t169 = extract<31:24>(v2057)
  t170 = extract<23:16>(v2057)
  t171 = extract<15:8>(v2057)
  t172 = extract<63:56>(v2403)
  t173 = extract<55:48>(v2403)
  t174 = extract<47:40>(v2403)
  t175 = extract<39:32>(v2403)
  t176 = extract<31:24>(v2403)
  t177 = extract<23:16>(v2403)
  t178 = extract<15:8>(v2403)
  t179 = extract<63:56>(v2059)
  t180 = extract<55:48>(v2059)
  t181 = extract<47:40>(v2059)
  t182 = extract<39:32>(v2059)
  t183 = extract<31:24>(v2059)
  t184 = extract<23:16>(v2059)
  t185 = extract<15:8>(v2059)
  t186 = extract<63:56>(v2049)
  t187 = extract<55:48>(v2049)
  t188 = extract<47:40>(v2049)
  t189 = extract<39:32>(v2049)
  t190 = extract<31:24>(v2049)
  t191 = extract<23:16>(v2049)
  t192 = extract<15:8>(v2049)
  t193 = extract<63:56>(v5307)
  t194 = extract<55:48>(v5307)
  t195 = extract<47:40>(v5307)
  t196 = extract<39:32>(v5307)
  t197 = extract<31:24>(v5307)
  t198 = extract<23:16>(v5307)
  t199 = extract<15:8>(v5307)
  t200 = extract<63:56>(v5333)
  t201 = extract<55:48>(v5333)
  t202 = extract<47:40>(v5333)
  t203 = extract<39:32>(v5333)
  t204 = extract<31:24>(v5333)
  t205 = extract<23:16>(v5333)
  t206 = extract<15:8>(v5333)
  t207 = extract<63:56>(v5348)
  t208 = extract<55:48>(v5348)
  t209 = extract<47:40>(v5348)
  t210 = extract<39:32>(v5348)
  t211 = extract<31:24>(v5348)
  t212 = extract<23:16>(v5348)
  t213 = extract<15:8>(v5348)
  t214 = (extract<31:0>(v5984) & 0x6bd3bc)
  t215 = (v5948 - v5941)
  t216 = (extract<31:0>(v6014) | v5991)
  t217 = (v5941 - v5906)
  t218 = extract<63:56>(v5725)
  t219 = extract<55:48>(v5725)
  t220 = extract<47:40>(v5725)
  t221 = extract<39:32>(v5725)
  t222 = extract<31:24>(v5725)
  t223 = extract<23:16>(v5725)
  t224 = extract<15:8>(v5725)
  t225 = extract<63:56>(v5820)
  t226 = extract<55:48>(v5820)
  t227 = extract<47:40>(v5820)
  t228 = extract<39:32>(v5820)
  t229 = extract<31:24>(v5820)
  t230 = extract<23:16>(v5820)
  t231 = extract<15:8>(v5820)
  t232 = (extract<31:0>(v5977) + zext<?>(v6026))
  t233 = (v6093 - v6016)
  t234 = (v6102 + 0x35e9de)
  t235 = extract<63:56>(v6185)
  t236 = extract<55:48>(v6185)
  t237 = extract<47:40>(v6185)
  t238 = extract<39:32>(v6185)
  t239 = extract<31:24>(v6185)
  t240 = extract<23:16>(v6185)
  t241 = extract<15:8>(v6185)
  t242 = extract<63:56>(v6615)
  t243 = extract<55:48>(v6615)
  t244 = extract<47:40>(v6615)
  t245 = extract<39:32>(v6615)
  t246 = extract<31:24>(v6615)
  t247 = extract<23:16>(v6615)
  t248 = extract<15:8>(v6615)
  t249 = extract<63:56>(v6727)
  t250 = extract<55:48>(v6727)
  t251 = extract<47:40>(v6727)
  t252 = extract<39:32>(v6727)
  t253 = extract<31:24>(v6727)
  t254 = extract<23:16>(v6727)
  t255 = extract<15:8>(v6727)
  t256 = extract<63:56>(v6644)
  t257 = extract<55:48>(v6644)
  t258 = extract<47:40>(v6644)
  t259 = extract<39:32>(v6644)
  t260 = extract<31:24>(v6644)
  t261 = extract<23:16>(v6644)
  t262 = extract<15:8>(v6644)
  t263 = (v6990 - v6844)
  t264 = (extract<31:0>(v6999) + zext<?>(v7008))
  t265 = extract<63:56>(v7053)
  t266 = extract<55:48>(v7053)
  t267 = extract<47:40>(v7053)
  t268 = extract<39:32>(v7053)
  t269 = extract<31:24>(v7053)
  t270 = extract<23:16>(v7053)
  t271 = extract<15:8>(v7053)
  t272 = extract<63:56>(v7243)
  t273 = extract<55:48>(v7243)
  t274 = extract<47:40>(v7243)
  t275 = extract<39:32>(v7243)
  t276 = extract<31:24>(v7243)
  t277 = extract<23:16>(v7243)
  t278 = extract<15:8>(v7243)
  t279 = extract<63:56>(v7256)
  t280 = extract<55:48>(v7256)
  t281 = extract<47:40>(v7256)
  t282 = extract<39:32>(v7256)
  t283 = extract<31:24>(v7256)
  t284 = extract<23:16>(v7256)
  t285 = extract<15:8>(v7256)
  t286 = extract<63:56>(v7282)
  t287 = extract<55:48>(v7282)
  t288 = extract<47:40>(v7282)
  t289 = extract<39:32>(v7282)
  t290 = extract<31:24>(v7282)
  t291 = extract<23:16>(v7282)
  t292 = extract<15:8>(v7282)
  t293 = extract<63:56>(v7295)
  t294 = extract<55:48>(v7295)
  t295 = extract<47:40>(v7295)
  t296 = extract<39:32>(v7295)
  t297 = extract<31:24>(v7295)
  t298 = extract<23:16>(v7295)
  t299 = extract<15:8>(v7295)
  t300 = extract<63:56>(v7310)
  t301 = extract<55:48>(v7310)
  t302 = extract<47:40>(v7310)
  t303 = extract<39:32>(v7310)
  t304 = extract<31:24>(v7310)
  t305 = extract<23:16>(v7310)
  t306 = extract<15:8>(v7310)
  t307 = extract<63:56>(v7323)
  t308 = extract<55:48>(v7323)
  t309 = extract<47:40>(v7323)
  t310 = extract<39:32>(v7323)
  t311 = extract<31:24>(v7323)
  t312 = extract<23:16>(v7323)
  t313 = extract<15:8>(v7323)
  t314 = extract<63:56>(v7336)
  t315 = extract<55:48>(v7336)
  t316 = extract<47:40>(v7336)
  t317 = extract<39:32>(v7336)
  t318 = extract<31:24>(v7336)
  t319 = extract<23:16>(v7336)
  t320 = extract<15:8>(v7336)
  t321 = extract<63:56>(v7349)
  t322 = extract<55:48>(v7349)
  t323 = extract<47:40>(v7349)
  t324 = extract<39:32>(v7349)
  t325 = extract<31:24>(v7349)
  t326 = extract<23:16>(v7349)
  t327 = extract<15:8>(v7349)
  t328 = extract<63:56>(v7388)
  t329 = extract<55:48>(v7388)
  t330 = extract<47:40>(v7388)
  t331 = extract<39:32>(v7388)
  t332 = extract<31:24>(v7388)
  t333 = extract<23:16>(v7388)
  t334 = extract<15:8>(v7388)
  t335 = (extract<31:0>(v10545) & 0x60)
  t336 = (v10636 - v10629)
  t337 = ((extract<31:0>(v10652) + 0x30) + zext<?>(v10661))
  t338 = (v10636 - v10676)
  t339 = (v10667 - (v10561 + zext<?>(v10685)))
  t340 = extract<63:56>(v10931)
  t341 = extract<55:48>(v10931)
  t342 = extract<47:40>(v10931)
  t343 = extract<39:32>(v10931)
  t344 = extract<31:24>(v10931)
  t345 = extract<23:16>(v10931)
  t346 = extract<15:8>(v10931)
  t347 = extract<63:56>(v11069)
  t348 = extract<55:48>(v11069)
  t349 = extract<47:40>(v11069)
  t350 = extract<39:32>(v11069)
  t351 = extract<31:24>(v11069)
  t352 = extract<23:16>(v11069)
  t353 = extract<15:8>(v11069)
  t354 = extract<31:0>(v11092)
  t355 = (v11117 & 0x3fffffff)
  t356 = (v11102 & 0x3fffffff)
  t357 = extract<31:0>(v11156)
  t358 = (v11163 & 0x3fffffff)
  t359 = -(v11128)
  t360 = (v11174 & 0x3fffffff)
  t361 = -(extract<31:0>(v11217))
  t362 = (0x3fffffff & v11245)
  t363 = (v11254 - v11229)
  t364 = extract<63:56>(v11395)
  t365 = extract<55:48>(v11395)
  t366 = extract<47:40>(v11395)
  t367 = extract<39:32>(v11395)
  t368 = extract<31:24>(v11395)
  t369 = extract<23:16>(v11395)
  t370 = extract<15:8>(v11395)
  t371 = (v11177 + extract<31:0>(v11217))
  t372 = -(v11423)
  t373 = (v11432 & 0x3fffffff)
  t374 = (extract<7:0>(v11285) - ((((((~(v11211) & ~(v11215)) == 1) ? 0x1 : 0x0) & ((v11446 == 1) ? 0x1 : 0x0)) | (((~(v11361) & ~(v11365)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11285)))
  t375 = zext<?>(v11505)
  t376 = extract<31:0>(v11575)
  t377 = (v11559 - v11552)
  t378 = (extract<31:0>(v11575) + zext<?>(v11594))
  t379 = (v11600 - (v11584 + zext<?>(v11618)))
  t380 = extract<63:56>(v11633)
  t381 = extract<55:48>(v11633)
  t382 = extract<47:40>(v11633)
  t383 = extract<39:32>(v11633)
  t384 = extract<31:24>(v11633)
  t385 = extract<23:16>(v11633)
  t386 = extract<15:8>(v11633)
  t387 = extract<63:56>(v11787)
  t388 = extract<55:48>(v11787)
  t389 = extract<47:40>(v11787)
  t390 = extract<39:32>(v11787)
  t391 = extract<31:24>(v11787)
  t392 = extract<23:16>(v11787)
  t393 = extract<15:8>(v11787)
  t394 = extract<63:56>(v11989)
  t395 = extract<55:48>(v11989)
  t396 = extract<47:40>(v11989)
  t397 = extract<39:32>(v11989)
  t398 = extract<31:24>(v11989)
  t399 = extract<23:16>(v11989)
  t400 = extract<15:8>(v11989)
  t401 = extract<63:56>(v12680)
  t402 = extract<55:48>(v12680)
  t403 = extract<47:40>(v12680)
  t404 = extract<39:32>(v12680)
  t405 = extract<31:24>(v12680)
  t406 = extract<23:16>(v12680)
  t407 = extract<15:8>(v12680)
  t408 = extract<63:56>(v12688)
  t409 = extract<55:48>(v12688)
  t410 = extract<47:40>(v12688)
  t411 = extract<39:32>(v12688)
  t412 = extract<31:24>(v12688)
  t413 = extract<23:16>(v12688)
  t414 = extract<15:8>(v12688)
  t415 = extract<63:56>(v12720)
  t416 = extract<55:48>(v12720)
  t417 = extract<47:40>(v12720)
  t418 = extract<39:32>(v12720)
  t419 = extract<31:24>(v12720)
  t420 = extract<23:16>(v12720)
  t421 = extract<15:8>(v12720)
  t422 = extract<63:56>(v12718)
  t423 = extract<55:48>(v12718)
  t424 = extract<47:40>(v12718)
  t425 = extract<39:32>(v12718)
  t426 = extract<31:24>(v12718)
  t427 = extract<23:16>(v12718)
  t428 = extract<15:8>(v12718)
  t429 = extract<7:0>(v12866)
  t430 = (0x2 * extract<7:0>(v12866))
  t431 = (0x3 * extract<7:0>(v12866))
  t432 = (0x4 * extract<7:0>(v12866))
  t433 = (0x5 * extract<7:0>(v12866))
  t434 = (0x6 * extract<7:0>(v12866))
  t435 = (0x7 * extract<7:0>(v12866))
  t436 = (0x8 * extract<7:0>(v12866))
  t437 = (0x9 * extract<7:0>(v12866))
  t438 = (0xa * extract<7:0>(v12866))
  t439 = (0xb * extract<7:0>(v12866))
  t440 = (0xc * extract<7:0>(v12866))
  t441 = (0xd * extract<7:0>(v12866))
  t442 = (0xe * extract<7:0>(v12866))
  t443 = (0xf * extract<7:0>(v12866))
  t444 = (0x10 * extract<7:0>(v12866))
  t445 = (0x11 * extract<7:0>(v12866))
  t446 = (0x12 * extract<7:0>(v12866))
  t447 = (0x13 * extract<7:0>(v12866))
  t448 = (0x14 * extract<7:0>(v12866))
  t449 = (0x15 * extract<7:0>(v12866))
  t450 = (0x16 * extract<7:0>(v12866))
  t451 = (0x17 * extract<7:0>(v12866))
  t452 = (0x18 * extract<7:0>(v12866))
  t453 = (0x19 * extract<7:0>(v12866))
  t454 = (0x1a * extract<7:0>(v12866))
  t455 = (0x1b * extract<7:0>(v12866))
  t456 = (0x1c * extract<7:0>(v12866))
  t457 = (0x1d * extract<7:0>(v12866))
  t458 = (0x1e * extract<7:0>(v12866))
  t459 = (0x1f * extract<7:0>(v12866))
  t460 = (0x20 * extract<7:0>(v12866))
  t461 = (0x21 * extract<7:0>(v12866))
  t462 = (0x22 * extract<7:0>(v12866))
  t463 = (0x23 * extract<7:0>(v12866))
  t464 = (0x24 * extract<7:0>(v12866))
  t465 = (0x25 * extract<7:0>(v12866))
  t466 = (0x26 * extract<7:0>(v12866))
  t467 = (0x27 * extract<7:0>(v12866))
  t468 = (0x28 * extract<7:0>(v12866))
  t469 = (0x29 * extract<7:0>(v12866))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420b25f6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142594e96: mov rbp, rsp
    rbp = v2770;

    // 0x142594ea0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x142594ea8: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x142594edf: mov r8, rdx
    r8 = v2854;

    // 0x142594f11: add rsi, rdx
    rsi = v2869;

    // 0x142594f2b: mov r8, rsi
    r8 = v2946;

    // 0x142594f32: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142594f4a: sub rcx, rdx
    rcx = v2972;

    // 0x142594f6b: mov r11, rsi
    r11 = v2961;

    // 0x142594f87: mov r12, rsi
    r12 = v2961;

    // 0x142594f91: mov r10, r9
    r10 = v3050;

    // 0x142594f98: add r10, rdx
    r10 = v3035;

    // 0x142594fa2: mov rdx, r14
    rdx = v3098;

    // 0x142594fa9: add rdx, r10
    rdx = v3090;

    // 0x142594fb9: mov rsi, rdx
    rsi = v3111;

    // 0x142594fe7: mov rdi, rsi
    rdi = v3130;

    // 0x142595046: mov r12, qword ptr [rbp - 0x48]
    r12 = v2961;

    // 0x14259504a: mov rax, r12
    rax = v3341;

    // 0x14259508c: mov r11, qword ptr [rbp - 0x40]
    r11 = v2794;

    // 0x1425950d8: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x1425950dc: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x142595113: mov r14, r11
    r14 = v3454;

    // 0x14259512d: mov r13, r12
    r13 = v3341;

    // 0x142595130: mov rsi, r12
    rsi = v3341;

    // 0x142595133: xor rsi, rdx
    rsi = v3664;

    // 0x14259513a: mov rcx, rsi
    rcx = v3677;

    // 0x142595141: mov rdi, rsi
    rdi = v3677;

    // 0x14259515f: mov r10, rdi
    r10 = v3723;

    // 0x14259516c: mov rdx, r12
    rdx = v3341;

    // 0x14259516f: xor rdx, rax
    rdx = v3729;

    // 0x142595176: mov rcx, rdx
    rcx = v3740;

    // 0x14259517d: mov rsi, rdx
    rsi = v3740;

    // 0x142595191: mov r8, r12
    r8 = v3341;

    // 0x142595194: xor r8, rdi
    r8 = v3769;

    // 0x14259519b: mov rcx, r8
    rcx = v3780;

    // 0x1425951a2: mov r9, r8
    r9 = v3780;

    // 0x1425951d4: mov rdi, r12
    rdi = v3341;

    // 0x1425951d7: xor rdi, rdx
    rdi = v3847;

    // 0x1425951de: mov rcx, rdi
    rcx = v3858;

    // 0x1425951e5: mov r8, rdi
    r8 = v3858;

    // 0x142595206: mov r12, qword ptr [rbp - 0x80]
    r12 = v2946;

    // 0x14259520e: add rbx, r15
    rbx = v3619;

    // 0x142595242: mov r8, r13
    r8 = v3666;

    // 0x142595245: xor r8, rax
    r8 = v3983;

    // 0x14259524c: mov rcx, r8
    rcx = v3994;

    // 0x142595253: mov r9, r8
    r9 = v3994;

    // 0x1425952a5: mov rdi, r13
    rdi = v3666;

    // 0x1425952a8: xor rdi, rax
    rdi = v4096;

    // 0x1425952af: mov rcx, rdi
    rcx = v4107;

    // 0x1425952b6: mov rsi, rdi
    rsi = v4107;

    // 0x1425952ca: mov r9, r13
    r9 = v3666;

    // 0x1425952cd: xor r9, r8
    r9 = v4136;

    // 0x1425952d4: mov rcx, r9
    rcx = v4147;

    // 0x1425952db: mov r10, r9
    r10 = v4147;

    // 0x14259530d: mov r8, r13
    r8 = v3666;

    // 0x142595310: xor r8, rdi
    r8 = v4214;

    // 0x142595317: mov rcx, r8
    rcx = v4225;

    // 0x14259531e: mov r9, r8
    r9 = v4225;

    // 0x142595356: sub rdi, rdx
    rdi = v4301;

    // 0x14259536d: mov r9, r13
    r9 = v3666;

    // 0x142595370: xor r9, r8
    r9 = v4324;

    // 0x142595377: mov rcx, r9
    rcx = v4335;

    // 0x14259537e: mov r10, r9
    r10 = v4335;

    // 0x1425953a6: mov r10, rcx
    r10 = v4406;

    // 0x1425953b6: mov r9, r13
    r9 = v3666;

    // 0x1425953b9: xor r9, r8
    r9 = v4412;

    // 0x1425953c0: mov rcx, r9
    rcx = v4423;

    // 0x1425953c7: mov rbx, r9
    rbx = v4423;

    // 0x1425953ec: add rdi, rdx
    rdi = v4073;

    // 0x1425953ef: mov rax, rbx
    rax = v4481;

    // 0x1425953f2: sub rax, rdi
    rax = v4507;

    // 0x142595406: add rcx, rdi
    rcx = v4499;

    // 0x142595409: mov r9, rcx
    r9 = v4531;

    // 0x142595416: mov r15, r13
    r15 = v3666;

    // 0x142595419: mov rsi, r13
    rsi = v3666;

    // 0x14259541c: xor rsi, rax
    rsi = v4541;

    // 0x142595423: mov rcx, rsi
    rcx = v4554;

    // 0x14259542a: mov rdx, rsi
    rdx = v4554;

    // 0x142595441: mov r8, r13
    r8 = v3666;

    // 0x142595444: xor r8, rdi
    r8 = v4590;

    // 0x14259544b: mov rcx, r8
    rcx = v4601;

    // 0x142595452: mov rsi, r8
    rsi = v4601;

    // 0x142595474: mov rdi, r13
    rdi = v3666;

    // 0x142595477: xor rdi, rax
    rdi = v4652;

    // 0x14259547e: mov rcx, rdi
    rcx = v4663;

    // 0x142595485: mov r8, rdi
    r8 = v4663;

    // 0x1425954b6: mov rdi, qword ptr [rbp - 8]
    rdi = v2854;

    // 0x1425954c7: mov r10, r9
    r10 = v4539;

    // 0x1425954ca: sub r8, r9
    r8 = v4739;

    // 0x1425954d9: mov rbx, r8
    rbx = v4764;

    // 0x1425954ef: mov rdi, r13
    rdi = v3666;

    // 0x1425954f2: xor rdi, rsi
    rdi = v4786;

    // 0x1425954f9: mov rcx, rdi
    rcx = v4797;

    // 0x142595500: mov r8, rdi
    r8 = v4797;

    // 0x142595532: mov rdi, r13
    rdi = v3666;

    // 0x142595535: xor rdi, rsi
    rdi = v4863;

    // 0x14259553c: mov rcx, rdi
    rcx = v4874;

    // 0x142595543: mov r9, rdi
    r9 = v4874;

    // 0x142595568: mov rax, r9
    rax = v4934;

    // 0x14259556b: sub rax, r10
    rax = v4952;

    // 0x142595572: sub rax, rbx
    rax = v4954;

    // 0x142595583: mov rdi, r13
    rdi = v3666;

    // 0x142595586: xor rdi, rdx
    rdi = v4992;

    // 0x14259558d: mov rcx, rdi
    rcx = v5003;

    // 0x142595594: mov rsi, rdi
    rsi = v5003;

    // 0x1425955bc: mov rdi, r15
    rdi = v4543;

    // 0x1425955bf: xor rdi, rax
    rdi = v5053;

    // 0x1425955c6: mov rcx, rdi
    rcx = v5064;

    // 0x1425955cd: mov r9, rdi
    r9 = v5064;

    // 0x1425955f8: mov rdi, r15
    rdi = v4543;

    // 0x1425955fb: xor rdi, rsi
    rdi = v5120;

    // 0x142595602: mov rcx, rdi
    rcx = v5131;

    // 0x142595609: mov r8, rdi
    r8 = v5131;

    // 0x142595631: mov r11, r12
    r11 = v3914;

    // 0x14259563b: add rdi, r10
    rdi = v4741;

    // 0x142595648: sub r10, rdi
    r10 = v5212;

    // 0x142595668: mov rdx, r15
    rdx = v4543;

    // 0x14259566b: mov r8, r15
    r8 = v4543;

    // 0x14259566e: xor rdx, rax
    rdx = v5248;

    // 0x142595675: mov rcx, rdx
    rcx = v5261;

    // 0x14259567c: mov rax, rdx
    rax = v5261;

    // 0x142595686: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x14259568a: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x142595691: mov rbx, qword ptr [rcx + 8]
    rbx = v2048;

    // 0x142595695: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x1425956a5: mov rsi, qword ptr [rcx + 0x88]
    rsi = v2058;

    // 0x1425956b0: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x1425956b7: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x1425956c2: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2910;

    // 0x1425956c6: mov r12, qword ptr [rbp - 0x18]
    r12 = v2998;

    // 0x1425956ca: mov r15, qword ptr [rbp - 0x90]
    r15 = v3920;

    // 0x14259570e: xor r8, rax
    r8 = v5433;

    // 0x142595715: mov rcx, r8
    rcx = v5442;

    // 0x14259571c: mov r14, r8
    r14 = v5442;

    // 0x142595730: mov rax, r14
    rax = v5482;

    // 0x142595733: sub rax, qword ptr [rbp - 0x50]
    rax = v5489;

    // 0x142595737: sub rax, qword ptr [rbp - 0x58]
    rax = v5491;

    // 0x14259573b: sub rax, r13
    rax = v5499;

    // 0x14259573e: sub rax, r10
    rax = v5507;

    // 0x14259574e: add rdi, qword ptr [rbp - 8]
    rdi = v5292;

    // 0x142595752: add rdi, r10
    rdi = v5533;

    // 0x142595762: mov r9, rdx
    r9 = v5426;

    // 0x142595769: add rax, rcx
    rax = v5551;

    // 0x142595770: sub rsi, rbx
    rsi = t1;

    // 0x142595782: imul r12, rbx
    r12 = t2;

    // 0x142595786: sub r12, rsi
    r12 = v5598;

    // 0x142595789: mov r11, qword ptr [rbp - 0x30]
    r11 = v4905;

    // 0x142595791: lea rax, [rsi + rbx]
    rax = v5305;

    // 0x142595795: add rsi, r12
    rsi = v5612;

    // 0x14259579b: mov rcx, rsi
    rcx = v5626;

    // 0x14259579e: sub rcx, rbx
    rcx = t3;

    // 0x1425957a1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2794;

    // 0x1425957b3: mov r8, qword ptr [rbp - 0x60]
    r8 = v5320;

    // 0x1425957ba: add rcx, rdx
    rcx = v5636;

    // 0x1425957bd: add r12, rax
    r12 = v5616;

    // 0x1425957c0: mov r10, qword ptr [rbp - 0x38]
    r10 = v5222;

    // 0x1425957c8: sub rsi, rcx
    rsi = v5626;

    // 0x1425957cb: add r12, rcx
    r12 = v5680;

    // 0x1425957d6: add r12, rsi
    r12 = v5702;

    // 0x1425957d9: mov rsi, r11
    rsi = v5610;

    // 0x1425957dc: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5307;

    // 0x1425957e4: mov rcx, rdi
    rcx = v5644;

    // 0x1425957ef: mov rax, r8
    rax = v5663;

    // 0x142595803: add rdi, rdx
    rdi = v5735;

    // 0x142595806: mov rcx, rax
    rcx = v5762;

    // 0x142595809: sub rcx, rdx
    rcx = t4;

    // 0x14259581a: add rdx, rcx
    rdx = v5785;

    // 0x14259581d: mov rcx, r9
    rcx = v5559;

    // 0x142595820: or rcx, r10
    rcx = v5688;

    // 0x142595827: add rdx, rdi
    rdx = v5775;

    // 0x142595831: add rax, r8
    rax = v5663;

    // 0x14259583c: or rsi, qword ptr [rbp - 0xd0]
    rsi = v2813;

    // 0x142595843: mov r13, r11
    r13 = v5610;

    // 0x142595846: or rsi, r11
    rsi = v5859;

    // 0x142595849: or rsi, rcx
    rsi = v5868;

    // 0x14259584c: mov r11, qword ptr [rbp - 0x48]
    r11 = v2961;

    // 0x142595850: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3619;

    // 0x14259585a: imul r11, rsi
    r11 = v5886;

    // 0x14259586b: mov r9, qword ptr [rbp - 0x70]
    r9 = v5333;

    // 0x14259586f: mov rsi, r9
    rsi = v5908;

    // 0x142595872: and rsi, r15
    rsi = t5;

    // 0x142595875: add rsi, rsi
    rsi = t6;

    // 0x142595878: lea rdi, [r9 + r15]
    rdi = t7;

    // 0x14259587c: mov rcx, rdi
    rcx = v5927;

    // 0x14259587f: sub rdi, rsi
    rdi = t8;

    // 0x14259588c: and rcx, rsi
    rcx = t9;

    // 0x14259588f: and rdi, rsi
    rdi = t10;

    // 0x142595892: mov r10, qword ptr [rbp - 0x78]
    r10 = v5348;

    // 0x1425958a8: add r8, r10
    r8 = v5955;

    // 0x1425958ab: mov rbx, r9
    rbx = v5908;

    // 0x1425958ae: shr rbx, 0x28
    rbx = t11;

    // 0x1425958b2: shr r9, 0x27
    r9 = t12;

    // 0x1425958b6: and r9d, 0x6bd3bc
    r9 = t13;

    // 0x1425958c2: seta sil
    rsi = t14;

    // 0x1425958c6: or esi, r9d
    rsi = t15;

    // 0x1425958cc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2673;

    // 0x1425958d0: mov r15, qword ptr [rbp - 0x20]
    r15 = v5565;

    // 0x1425958ea: mov r12, rcx
    r12 = v6032;

    // 0x1425958ed: adc ebx, 0
    rbx = t16;

    // 0x1425958f0: sub ebx, esi
    rbx = t17;

    // 0x142595900: sub rdi, r10
    rdi = t18;

    // 0x142595903: add ebx, 0x35e9de
    rbx = t19;

    // 0x142595909: shl rbx, 0x28
    rbx = t20;

    // 0x14259590d: add rdi, rbx
    rdi = t21;

    // 0x142595910: add rdi, rax
    rdi = v6141;

    // 0x142595913: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5222;

    // 0x14259591b: add r8, rdi
    r8 = v5967;

    // 0x14259591e: sub rax, rdi
    rax = v6113;

    // 0x142595921: mov r11, qword ptr [rbp - 0x18]
    r11 = v5559;

    // 0x142595929: add rax, r8
    rax = v6163;

    // 0x142595944: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4055;

    // 0x142595959: sub rax, rcx
    rax = v6220;

    // 0x14259595c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4283;

    // 0x142595967: add rax, rcx
    rax = v6216;

    // 0x14259596a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4481;

    // 0x142595971: sub rdx, rax
    rdx = v6244;

    // 0x142595981: mov r9, qword ptr [rbp - 0x98]
    r9 = v4452;

    // 0x14259598c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4934;

    // 0x142595993: sub rdx, rax
    rdx = v6270;

    // 0x142595996: sub rdx, rcx
    rdx = v6272;

    // 0x142595999: mov rsi, rdx
    rsi = v6280;

    // 0x1425959a9: mov r13, qword ptr [rbp - 0x30]
    r13 = v4905;

    // 0x1425959b1: sub r14, rax
    r14 = v5482;

    // 0x1425959b4: sub r14, rcx
    r14 = v6306;

    // 0x1425959b7: sub r14, rdx
    r14 = v6314;

    // 0x1425959c7: add rax, qword ptr [rbp - 8]
    rax = v5292;

    // 0x1425959cb: add rax, rcx
    rax = v6340;

    // 0x1425959ce: add rax, rdx
    rax = v6348;

    // 0x1425959e2: add rcx, rsi
    rcx = v6366;

    // 0x142595a13: add rcx, rsi
    rcx = v6409;

    // 0x142595a1a: sub rsi, rcx
    rsi = v6405;

    // 0x142595a27: add rdi, rsi
    rdi = v6431;

    // 0x142595a2e: sub rsi, rdi
    rsi = v6423;

    // 0x142595a3b: add r8, rsi
    r8 = v6453;

    // 0x142595a43: sub rsi, r8
    rsi = v6445;

    // 0x142595a50: add rdx, rsi
    rdx = v6475;

    // 0x142595a57: sub rsi, rdx
    rsi = v6467;

    // 0x142595a64: add r9, rsi
    r9 = v6497;

    // 0x142595a6b: sub rsi, r9
    rsi = v6489;

    // 0x142595a78: add r10, rsi
    r10 = v6519;

    // 0x142595a7f: add rax, qword ptr [rbp - 0xc8]
    rax = v3574;

    // 0x142595a86: add rax, rcx
    rax = v6533;

    // 0x142595a89: add rax, rdi
    rax = v6541;

    // 0x142595a8c: add rax, r8
    rax = v6549;

    // 0x142595a8f: add rax, rdx
    rax = v6557;

    // 0x142595a92: add rax, r9
    rax = v6565;

    // 0x142595a95: add rax, r10
    rax = v6573;

    // 0x142595aaf: pop rbp
    rbp = v2057;

    // 0x1417e96d8: mov rbp, rsp
    rbp = v6620;

    // 0x1417e96e2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v5898;

    // 0x1417e96ea: mov r13, qword ptr [r12 + 0x100]
    r13 = v2055;

    // 0x1417e96f2: mov r11, qword ptr [r12 + 0x198]
    r11 = v6378;

    // 0x1417e9744: mov r15, rdx
    r15 = v6723;

    // 0x1417e9747: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1417e9768: mov rbx, rdx
    rbx = v6757;

    // 0x1417e9784: mov r14, rdx
    r14 = v6789;

    // 0x1417e9791: mov rdx, rsi
    rdx = v6642;

    // 0x1417e9794: mov rax, rsi
    rax = v6642;

    // 0x1417e979f: mov rsi, r8
    rsi = v6727;

    // 0x1417e97a2: shr rsi, 0x23
    rsi = t22;

    // 0x1417e97b1: add rsi, rax
    rsi = v6806;

    // 0x1417e97b4: mov rdi, r13
    rdi = v6644;

    // 0x1417e97b7: and rdi, r10
    rdi = t23;

    // 0x1417e97c7: and rax, r8
    rax = t24;

    // 0x1417e97cd: mov r8, rsi
    r8 = v6834;

    // 0x1417e97d8: add rsi, rax
    rsi = v6867;

    // 0x1417e97de: mov r9, rsi
    r9 = v6888;

    // 0x1417e97e4: add r9, r9
    r9 = v6906;

    // 0x1417e97e7: lea rax, [rsi + r13]
    rax = v6644;

    // 0x1417e97ef: mov rdx, rax
    rdx = v6921;

    // 0x1417e97f2: sub rax, r9
    rax = v6921;

    // 0x1417e97f9: mov r9, rsi
    r9 = v6888;

    // 0x1417e9803: mov r8, r13
    r8 = v6644;

    // 0x1417e9806: shr r8, 0x23
    r8 = t25;

    // 0x1417e9811: and rdx, r10
    rdx = t26;

    // 0x1417e9814: mov r8, r13
    r8 = v6644;

    // 0x1417e9817: shr r8, 0x24
    r8 = t27;

    // 0x1417e981e: adc r9d, r8d
    r9 = t28;

    // 0x1417e9821: and rax, r10
    rax = t29;

    // 0x1417e9827: sbb r9d, esi
    r9 = t28;

    // 0x1417e982a: shl r9, 0x24
    r9 = t30;

    // 0x1417e982e: or r9, rax
    r9 = t31;

    // 0x1417e9831: mov rax, rbx
    rax = v6759;

    // 0x1417e9834: or rax, r14
    rax = v7060;

    // 0x1417e983e: mov rdx, rsi
    rdx = v7069;

    // 0x1417e9841: mov rbx, rsi
    rbx = v7069;

    // 0x1417e9844: sub rdx, r9
    rdx = t32;

    // 0x1417e9847: mov r10, r9
    r10 = v7053;

    // 0x1417e9851: imul rdx, rax
    rdx = v7075;

    // 0x1417e9887: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1417e988f: mov rax, rbx
    rax = v7073;

    // 0x1417e9895: mov r8, rax
    r8 = v7155;

    // 0x1417e989b: sub r8, rdi
    r8 = v7165;

    // 0x1417e98ae: add rsi, rdi
    rsi = v7191;

    // 0x1417e98b9: add rsi, r9
    rsi = v7199;

    // 0x1417e98bc: mov rdi, qword ptr [r12]
    rdi = v6034;

    // 0x1417e98c7: mov rdi, qword ptr [r12 + 8]
    rdi = v5725;

    // 0x1417e98d3: mov rdi, qword ptr [r12 + 0x30]
    rdi = v5820;

    // 0x1417e98df: mov rdi, qword ptr [r12 + 0x48]
    rdi = v5840;

    // 0x1417e98eb: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1417e98f7: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1417e9903: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1417e990b: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1417e991a: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x1417e9929: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1417e9938: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1417e9965: mov rdi, qword ptr [r12 + 0x170]
    rdi = v6185;

    // 0x1417e99bf: mov r13, rbx
    r13 = v7073;

    // 0x1417e99c2: mov rdx, r8
    rdx = v7308;

    // 0x1417e99cf: mov r8, r13
    r8 = v7484;

    // 0x1417e99d5: sub r8, rdi
    r8 = v7494;

    // 0x1417e99e8: add rsi, rdi
    rsi = v7520;

    // 0x1417e99ef: add rsi, r9
    rsi = v7528;

    // 0x1417e9a34: imul rax, rdi
    rax = v7593;

    // 0x1417e9a38: mov rdx, rcx
    rdx = v7151;

    // 0x1417e9a95: mov rax, rdx
    rax = v7616;

    // 0x1417e9ab9: mov rsi, r14
    rsi = v7647;

    // 0x1417e9abc: xor rsi, r15
    rsi = v7735;

    // 0x1417e9ac3: mov rcx, rsi
    rcx = v7746;

    // 0x1417e9aca: mov r8, rsi
    r8 = v7746;

    // 0x1417e9ade: mov rax, r14
    rax = v7647;

    // 0x1417e9ae1: xor rax, rdx
    rax = v7775;

    // 0x1417e9ae8: mov rcx, rax
    rcx = v7786;

    // 0x1417e9aef: mov rdi, rax
    rdi = v7786;

    // 0x1417e9b0a: mov rdx, rdi
    rdx = v7833;

    // 0x1417e9b24: mov rdi, r14
    rdi = v7647;

    // 0x1417e9b2b: xor rdi, rsi
    rdi = v7855;

    // 0x1417e9b32: mov rcx, rdi
    rcx = v7877;

    // 0x1417e9b39: mov r8, rdi
    r8 = v7877;

    // 0x1417e9b77: xor r14, rax
    r14 = v7964;

    // 0x1417e9b7e: mov rcx, r14
    rcx = v7973;

    // 0x1417e9b85: mov rdi, r14
    rdi = v7973;

    // 0x1417e9bca: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v7308;

    // 0x1417e9bd4: sub rax, r9
    rax = v8070;

    // 0x1417e9bd7: add rax, r10
    rax = v8078;

    // 0x1417e9bdd: sub rcx, r9
    rcx = v8094;

    // 0x1417e9be3: add r12, r9
    r12 = v8110;

    // 0x1417e9be6: mov r15, qword ptr [rbp - 0x20]
    r15 = v6791;

    // 0x1417e9bee: sub rcx, rax
    rcx = v8102;

    // 0x1417e9bf1: add r12, rax
    r12 = v8118;

    // 0x1417e9bf4: mov r14, qword ptr [rbp - 0x30]
    r14 = v6693;

    // 0x1417e9bfc: add r12, rcx
    r12 = v8140;

    // 0x1417e9c10: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7151;

    // 0x1417e9c17: mov rdx, rdi
    rdx = v8182;

    // 0x1417e9c34: mov r10, rcx
    r10 = v8206;

    // 0x1417e9c47: mov r9, rdi
    r9 = v8182;

    // 0x1417e9c4a: mov rax, rcx
    rax = v8225;

    // 0x1417e9c5d: mov r12, r14
    r12 = v8148;

    // 0x1417e9cf7: mov rdi, rsi
    rdi = v8068;

    // 0x1417e9d4c: mov r13, qword ptr [rbp - 0x28]
    r13 = v6725;

    // 0x1417e9d54: add r8, rax
    r8 = v8453;

    // 0x1417e9d6f: add rax, rsi
    rax = v8546;

    // 0x1417e9d86: sub rdx, rax
    rdx = v8579;

    // 0x1417e9d99: add r8, rax
    r8 = v8605;

    // 0x1417e9da0: add r8, rsi
    r8 = v8613;

    // 0x1417e9dd8: add rax, rdx
    rax = v8646;

    // 0x1417e9e02: sub rcx, rsi
    rcx = v8731;

    // 0x1417e9e12: add rax, rsi
    rax = v8723;

    // 0x1417e9e22: mov r8, rcx
    r8 = v8767;

    // 0x1417e9e33: mov r15, qword ptr [rbp - 0xb0]
    r15 = v6795;

    // 0x1417e9e3a: mov rsi, r15
    rsi = v8783;

    // 0x1417e9e3d: xor rsi, rax
    rsi = v8781;

    // 0x1417e9e44: mov rcx, rsi
    rcx = v8794;

    // 0x1417e9e4b: mov rdx, rsi
    rdx = v8794;

    // 0x1417e9e55: add r8, rdi
    r8 = v8775;

    // 0x1417e9e70: mov rsi, r15
    rsi = v8783;

    // 0x1417e9e73: xor rsi, rax
    rsi = v8853;

    // 0x1417e9e7a: mov rcx, rsi
    rcx = v8864;

    // 0x1417e9e81: mov rdi, rsi
    rdi = v8864;

    // 0x1417e9eac: mov r8, r15
    r8 = v8783;

    // 0x1417e9eaf: xor r8, rdi
    r8 = v8921;

    // 0x1417e9eb6: mov rcx, r8
    rcx = v8932;

    // 0x1417e9ebd: mov rsi, r8
    rsi = v8932;

    // 0x1417e9edb: mov r8, r15
    r8 = v8783;

    // 0x1417e9ede: xor r8, rdi
    r8 = v8979;

    // 0x1417e9ee5: mov rcx, r8
    rcx = v8990;

    // 0x1417e9eec: mov r9, r8
    r9 = v8990;

    // 0x1417e9f25: mov r9, qword ptr [rbp - 0x10]
    r9 = v6644;

    // 0x1417e9f30: sub r9, r8
    r9 = t33;

    // 0x1417e9f4d: mov rdi, r15
    rdi = v8783;

    // 0x1417e9f50: xor rdi, rsi
    rdi = v9113;

    // 0x1417e9f57: mov rcx, rdi
    rcx = v9124;

    // 0x1417e9f5e: mov r8, rdi
    r8 = v9124;

    // 0x1417e9f84: mov r8, rdx
    r8 = v9188;

    // 0x1417e9f91: mov r9, qword ptr [rbp - 0x50]
    r9 = v7416;

    // 0x1417e9f95: mov rdi, r9
    rdi = v9194;

    // 0x1417e9f98: xor rdi, rsi
    rdi = v9192;

    // 0x1417e9f9f: mov rcx, rdi
    rcx = v9205;

    // 0x1417e9fa6: mov rdx, rdi
    rdx = v9205;

    // 0x1417e9fb3: mov r10, r8
    r10 = v9234;

    // 0x1417e9fce: mov r8, r9
    r8 = v9194;

    // 0x1417e9fd1: xor r8, rdi
    r8 = v9265;

    // 0x1417e9fd8: mov rcx, r8
    rcx = v9276;

    // 0x1417e9fdf: mov rsi, r8
    rsi = v9276;

    // 0x1417e9ffd: mov r8, r9
    r8 = v9194;

    // 0x1417ea000: mov r14, r9
    r14 = v9194;

    // 0x1417ea003: xor r8, rdi
    r8 = v9323;

    // 0x1417ea00a: mov rcx, r8
    rcx = v9336;

    // 0x1417ea011: mov r9, r8
    r9 = v9336;

    // 0x1417ea04f: mov r10, r13
    r10 = v8514;

    // 0x1417ea063: sub r8, rax
    r8 = v9440;

    // 0x1417ea07a: mov rdi, r14
    rdi = v9327;

    // 0x1417ea07d: xor rdi, rsi
    rdi = v9463;

    // 0x1417ea084: mov rcx, rdi
    rcx = v9474;

    // 0x1417ea08b: mov r9, rdi
    r9 = v9474;

    // 0x1417ea09c: mov rdi, r13
    rdi = v8514;

    // 0x1417ea0c1: mov r10, rsi
    r10 = v9546;

    // 0x1417ea0d2: mov rdi, r14
    rdi = v9327;

    // 0x1417ea0d5: xor rdi, rsi
    rdi = v9566;

    // 0x1417ea0dc: mov rcx, rdi
    rcx = v9577;

    // 0x1417ea0e3: mov r9, rdi
    r9 = v9577;

    // 0x1417ea0fe: add r8, rax
    r8 = v9401;

    // 0x1417ea101: mov rax, r9
    rax = v9617;

    // 0x1417ea104: sub rax, r8
    rax = v9643;

    // 0x1417ea122: mov rsi, qword ptr [rbp - 0x38]
    rsi = v7647;

    // 0x1417ea126: xor rsi, rax
    rsi = v9667;

    // 0x1417ea12d: mov rcx, rsi
    rcx = v9678;

    // 0x1417ea134: mov rdx, rsi
    rdx = v9678;

    // 0x1417ea13e: add r13, r8
    r13 = v9635;

    // 0x1417ea14c: mov rax, qword ptr [rbp - 0x20]
    rax = v6791;

    // 0x1417ea150: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8034;

    // 0x1417ea15a: mov r14, r11
    r14 = v6646;

    // 0x1417ea171: sub r8, r13
    r8 = v9775;

    // 0x1417ea17f: sub rdx, r13
    rdx = v9726;

    // 0x1417ea182: sub rdx, r8
    rdx = v9802;

    // 0x1417ea19c: mov rsi, r15
    rsi = v8783;

    // 0x1417ea19f: xor rsi, rdx
    rsi = v9828;

    // 0x1417ea1a6: mov rcx, rsi
    rcx = v9839;

    // 0x1417ea1ad: mov rax, rsi
    rax = v9839;

    // 0x1417ea1c4: mov r9, r15
    r9 = v8783;

    // 0x1417ea1c7: xor r9, rsi
    r9 = v9875;

    // 0x1417ea1ce: mov rcx, r9
    rcx = v9886;

    // 0x1417ea1d5: mov rbx, r9
    rbx = v9886;

    // 0x1417ea1f8: add rdx, r13
    rdx = v9707;

    // 0x1417ea205: sub rdi, rdx
    rdi = v9953;

    // 0x1417ea231: mov rbx, r15
    rbx = v8783;

    // 0x1417ea234: xor rbx, r9
    rbx = v10001;

    // 0x1417ea23b: mov rcx, rbx
    rcx = v10012;

    // 0x1417ea242: mov r14, rbx
    r14 = v10012;

    // 0x1417ea26d: mov r9, qword ptr [rbp - 0x48]
    r9 = v8154;

    // 0x1417ea27c: mov rcx, r15
    rcx = v8783;

    // 0x1417ea286: mov r10, qword ptr [rbp - 0x70]
    r10 = v8257;

    // 0x1417ea2a1: mov r10, qword ptr [rbp - 0x78]
    r10 = v8272;

    // 0x1417ea2aa: mov r10, qword ptr [rbp - 0x60]
    r10 = v8392;

    // 0x1417ea2ae: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9055;

    // 0x1417ea2cb: mov rbx, rcx
    rbx = v10086;

    // 0x1417ea2ce: mov rsi, rcx
    rsi = v10086;

    // 0x1417ea2d1: xor rbx, r9
    rbx = v10147;

    // 0x1417ea2d8: mov rcx, rbx
    rcx = v10160;

    // 0x1417ea2df: mov r14, rbx
    r14 = v10160;

    // 0x1417ea2e9: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8432;

    // 0x1417ea2ed: mov r10, qword ptr [rbp - 0x10]
    r10 = v9082;

    // 0x1417ea325: xor rsi, r9
    rsi = v10240;

    // 0x1417ea32c: mov rcx, rsi
    rcx = v10249;

    // 0x1417ea333: mov r10, rsi
    r10 = v10249;

    // 0x1417ea34b: mov rax, r10
    rax = v10289;

    // 0x1417ea34e: sub rax, r13
    rax = v10307;

    // 0x1417ea351: sub rax, r8
    rax = v10309;

    // 0x1417ea354: sub rax, r11
    rax = v10317;

    // 0x1417ea357: sub rax, rdi
    rax = v10325;

    // 0x1417ea367: add rdx, qword ptr [rbp - 0xd8]
    rdx = v7230;

    // 0x1417ea36e: add rdx, rdi
    rdx = v10351;

    // 0x1417ea394: add rsi, rcx
    rsi = v10369;

    // 0x1417ea39b: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v6646;

    // 0x1417ea3aa: mov rax, qword ptr [rbp - 0x88]
    rax = v7561;

    // 0x1417ea3b1: mov rdx, rax
    rdx = v10453;

    // 0x1417ea3b7: mov rcx, rsi
    rcx = v10434;

    // 0x1417ea3c3: sub rax, rdx
    rax = v10481;

    // 0x1417ea3cb: add rax, rdx
    rax = v10457;

    // 0x1417ea3ce: mov r15, qword ptr [rbp - 0x80]
    r15 = v7295;

    // 0x1417ea3d2: mov rdx, r15
    rdx = v10508;

    // 0x1417ea3d5: mov r13, qword ptr [rbp - 0x90]
    r13 = v7269;

    // 0x1417ea3dc: and rdx, r13
    rdx = t34;

    // 0x1417ea3df: add rdx, rdx
    rdx = t35;

    // 0x1417ea3e2: lea rcx, [r15 + r13]
    rcx = t36;

    // 0x1417ea3e6: mov r11, rcx
    r11 = v10529;

    // 0x1417ea3e9: sub rcx, rdx
    rcx = t37;

    // 0x1417ea3ec: mov r9, r15
    r9 = v10508;

    // 0x1417ea3ef: mov r8, r15
    r8 = v10508;

    // 0x1417ea3f2: shr r15, 0x28
    r15 = t38;

    // 0x1417ea3f6: mov rdx, r13
    rdx = v10512;

    // 0x1417ea3fd: and r15d, edx
    r15 = t39;

    // 0x1417ea40a: mov r12, qword ptr [rbp - 0x98]
    r12 = v7243;

    // 0x1417ea411: imul rsi, r12
    rsi = t40;

    // 0x1417ea415: sub rsi, rax
    rsi = v10573;

    // 0x1417ea427: imul rdi, r12
    rdi = t41;

    // 0x1417ea42b: sub rdi, rax
    rdi = v10591;

    // 0x1417ea42e: sub rdi, rsi
    rdi = v10595;

    // 0x1417ea431: mov r10, qword ptr [rbp - 0x38]
    r10 = v9785;

    // 0x1417ea43d: add rdx, rdi
    rdx = v10613;

    // 0x1417ea44a: and r9, rbx
    r9 = t42;

    // 0x1417ea44d: and r11, rbx
    r11 = t43;

    // 0x1417ea450: mov r14, r13
    r14 = v10512;

    // 0x1417ea457: shr r8, 0x29
    r8 = t44;

    // 0x1417ea45e: adc r8d, r14d
    r8 = t45;

    // 0x1417ea461: and rcx, rbx
    rcx = t46;

    // 0x1417ea467: sbb r8d, r15d
    r8 = t47;

    // 0x1417ea46a: shl r8, 0x29
    r8 = t48;

    // 0x1417ea46e: sub rcx, rax
    rcx = v10676;

    // 0x1417ea471: add rcx, r8
    rcx = t49;

    // 0x1417ea474: mov r9, qword ptr [rbp - 0x60]
    r9 = v8392;

    // 0x1417ea478: sub r9, rax
    r9 = v10723;

    // 0x1417ea47b: mov r8, r12
    r8 = v10571;

    // 0x1417ea47e: sub r8, rax
    r8 = v10733;

    // 0x1417ea481: sub rcx, rsi
    rcx = v10715;

    // 0x1417ea484: mov rax, r9
    rax = v10725;

    // 0x1417ea487: sub rax, rsi
    rax = v10751;

    // 0x1417ea48a: sub r8, rsi
    r8 = v10735;

    // 0x1417ea48d: sub rcx, rdi
    rcx = v10743;

    // 0x1417ea490: sub rax, rdi
    rax = v10753;

    // 0x1417ea493: sub r8, rdi
    r8 = v10761;

    // 0x1417ea496: mov r9, qword ptr [rbp - 0x18]
    r9 = v9737;

    // 0x1417ea49e: add rdx, rcx
    rdx = v10795;

    // 0x1417ea4a1: sub rax, rcx
    rax = v10777;

    // 0x1417ea4a4: sub r8, rcx
    r8 = v10785;

    // 0x1417ea4a7: mov rsi, qword ptr [rbp - 0x20]
    rsi = v9963;

    // 0x1417ea4af: add rdx, rax
    rdx = v10825;

    // 0x1417ea4b2: sub r8, rax
    r8 = v10815;

    // 0x1417ea4b5: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10393;

    // 0x1417ea4bd: add r8, rdx
    r8 = v10829;

    // 0x1417ea4c7: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7256;

    // 0x1417ea4ce: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7323;

    // 0x1417ea4d5: sub rcx, rdx
    rcx = t50;

    // 0x1417ea4d8: or r9, r10
    r9 = v10611;

    // 0x1417ea4db: mov rax, rsi
    rax = v10823;

    // 0x1417ea4de: mov r8, rsi
    r8 = v10823;

    // 0x1417ea4e1: or rax, rdi
    rax = v10845;

    // 0x1417ea4e4: or rax, r9
    rax = v10882;

    // 0x1417ea4eb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9546;

    // 0x1417ea4ef: or rax, rsi
    rax = v10918;

    // 0x1417ea4f6: add rcx, rdx
    rcx = v10872;

    // 0x1417ea500: mov rcx, r13
    rcx = v10512;

    // 0x1417ea503: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7416;

    // 0x1417ea507: sub rcx, rdx
    rcx = v10950;

    // 0x1417ea50e: add rcx, rdx
    rcx = v10952;

    // 0x1417ea525: or rdx, qword ptr [rbp - 0x150]
    rdx = v6757;

    // 0x1417ea52c: mov rax, qword ptr [rbp - 0xa8]
    rax = v7282;

    // 0x1417ea533: mov rcx, qword ptr [rbp - 0x138]
    rcx = v7401;

    // 0x1417ea53a: sub rax, rcx
    rax = v11014;

    // 0x1417ea53d: or rdx, r8
    rdx = v11007;

    // 0x1417ea540: or rdx, rdi
    rdx = v11026;

    // 0x1417ea543: or rdx, r9
    rdx = v11033;

    // 0x1417ea546: or rdx, rsi
    rdx = v11040;

    // 0x1417ea54d: imul rax, rdx
    rax = v11018;

    // 0x1417ea551: add rax, rcx
    rax = v11065;

    // 0x1417ea55b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v7561;

    // 0x1417ea564: mov rdi, qword ptr [rbp - 0x148]
    rdi = v7349;

    // 0x1417ea56b: or eax, edi
    rax = t51;

    // 0x1417ea56d: lea ecx, [rdx + rdi]
    rcx = t52;

    // 0x1417ea570: mov ebx, ecx
    rbx = t52;

    // 0x1417ea57a: mov eax, edi
    rax = t53;

    // 0x1417ea57c: and eax, r11d
    rax = t54;

    // 0x1417ea57f: and ebx, r11d
    rbx = t55;

    // 0x1417ea585: mov r15, rdx
    r15 = v11088;

    // 0x1417ea588: mov r9, rdx
    r9 = v11088;

    // 0x1417ea58f: mov r10, rdi
    r10 = v11092;

    // 0x1417ea592: shr r10, 0x1e
    r10 = t56;

    // 0x1417ea596: mov esi, r10d
    rsi = t57;

    // 0x1417ea599: and esi, r11d
    rsi = t58;

    // 0x1417ea59c: lea r14d, [r15 + r10]
    r14 = t59;

    // 0x1417ea5a0: or r10d, r15d
    r10 = t60;

    // 0x1417ea5af: seta r8b
    r8 = t61;

    // 0x1417ea5b3: add r14d, edx
    r14 = t59;

    // 0x1417ea5b6: mov eax, r14d
    rax = t59;

    // 0x1417ea5b9: and eax, r11d
    rax = t62;

    // 0x1417ea5bf: sub r14d, r8d
    r14 = t63;

    // 0x1417ea5c2: and r11d, r14d
    r11 = t64;

    // 0x1417ea5c5: shl r14, 0x1e
    r14 = t65;

    // 0x1417ea5c9: or rcx, r14
    rcx = v11262;

    // 0x1417ea5cc: mov r14, r9
    r14 = v11145;

    // 0x1417ea5d3: shr rdi, 0x3c
    rdi = t66;

    // 0x1417ea5da: or bl, dil
    rbx = t67;

    // 0x1417ea5df: seta sil
    rsi = t68;

    // 0x1417ea5ed: mov r12, qword ptr [rbp - 0x118]
    r12 = v8625;

    // 0x1417ea5f4: mov r9, qword ptr [rbp - 0x110]
    r9 = v8823;

    // 0x1417ea617: mov r15, qword ptr [rbp - 0x158]
    r15 = v6091;

    // 0x1417ea61e: mov rax, qword ptr [rbp - 0x48]
    rax = v10415;

    // 0x1417ea625: mov rax, qword ptr [rbp - 0x98]
    rax = v10851;

    // 0x1417ea630: mov rax, qword ptr [rbp - 0xa0]
    rax = v10931;

    // 0x1417ea63b: seta al
    rax = t69;

    // 0x1417ea63e: mov rsi, qword ptr [rbp - 0x90]
    rsi = v10966;

    // 0x1417ea649: add r10d, r8d
    r10 = t70;

    // 0x1417ea64c: neg r10d
    r10 = t71;

    // 0x1417ea656: sete sil
    rsi = t72;

    // 0x1417ea65a: add r14b, dil
    r14 = t67;

    // 0x1417ea65d: add r14b, dl
    r14 = t67;

    // 0x1417ea660: and r8b, sil
    r8 = t73;

    // 0x1417ea663: or r8b, al
    r8 = t74;

    // 0x1417ea666: add r8b, bl
    r8 = t75;

    // 0x1417ea669: sub r14b, r8b
    r14 = t76;

    // 0x1417ea676: and rdx, rcx
    rdx = t77;

    // 0x1417ea679: movzx eax, r14b
    rax = t78;

    // 0x1417ea67d: shl rax, 0x3c
    rax = t79;

    // 0x1417ea681: or rdx, rax
    rdx = t80;

    // 0x1417ea684: mov rdi, qword ptr [rbp - 0x88]
    rdi = v7561;

    // 0x1417ea68b: mov rax, rdi
    rax = v11523;

    // 0x1417ea68e: mov r11, qword ptr [rbp - 0x160]
    r11 = v7336;

    // 0x1417ea695: or rax, r11
    rax = v11527;

    // 0x1417ea698: lea rcx, [rdi + r11]
    rcx = v11527;

    // 0x1417ea69c: mov rsi, rcx
    rsi = v11536;

    // 0x1417ea6a2: mov rax, r11
    rax = v11527;

    // 0x1417ea6af: and rax, r10
    rax = t81;

    // 0x1417ea6b2: and rsi, r10
    rsi = t82;

    // 0x1417ea6b9: mov r8, r11
    r8 = v11527;

    // 0x1417ea6bc: shr r8, 0x24
    r8 = t83;

    // 0x1417ea6c2: or ebx, r8d
    rbx = t84;

    // 0x1417ea6c8: adc edi, r8d
    rdi = t85;

    // 0x1417ea6d1: sbb edi, ebx
    rdi = t86;

    // 0x1417ea6d3: mov rax, qword ptr [rbp - 0xa8]
    rax = v11069;

    // 0x1417ea6de: shl rdi, 0x24
    rdi = t87;

    // 0x1417ea6e2: or rdi, rcx
    rdi = v11646;

    // 0x1417ea6e5: sub rdi, rdx
    rdi = t88;

    // 0x1417ea6e8: mov r8, qword ptr [rbp - 0x58]
    r8 = v9422;

    // 0x1417ea6f0: add rdi, rdx
    rdi = v11516;

    // 0x1417ea705: mov r14, qword ptr [rbp - 0x80]
    r14 = v10882;

    // 0x1417ea709: mov rcx, r14
    rcx = v11688;

    // 0x1417ea70c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9546;

    // 0x1417ea710: or rcx, rbx
    rcx = v11692;

    // 0x1417ea713: mov rsi, qword ptr [rbp - 0x168]
    rsi = v7310;

    // 0x1417ea71a: sub rsi, rdi
    rsi = t89;

    // 0x1417ea721: sub rax, rdi
    rax = t90;

    // 0x1417ea724: sub rax, rcx
    rax = v11715;

    // 0x1417ea731: add rdx, rax
    rdx = t91;

    // 0x1417ea734: add rdi, rcx
    rdi = v11674;

    // 0x1417ea737: mov rax, rsi
    rax = v11703;

    // 0x1417ea73a: sub rax, rcx
    rax = v11749;

    // 0x1417ea73d: mov r10, qword ptr [rbp - 0x20]
    r10 = v9963;

    // 0x1417ea745: add rdi, rdx
    rdi = v11741;

    // 0x1417ea748: sub rax, rdx
    rax = v11751;

    // 0x1417ea74b: mov r9, qword ptr [rbp - 0x10]
    r9 = v10393;

    // 0x1417ea753: add rax, rdi
    rax = v11765;

    // 0x1417ea75d: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6795;

    // 0x1417ea764: mov rsi, qword ptr [rbp - 0x170]
    rsi = v7053;

    // 0x1417ea76b: sub rsi, rdx
    rsi = v11808;

    // 0x1417ea772: mov rdi, r8
    rdi = v11668;

    // 0x1417ea783: sub rax, rsi
    rax = v11826;

    // 0x1417ea78a: mov r8, rbx
    r8 = v11692;

    // 0x1417ea78d: add rax, rsi
    rax = v11818;

    // 0x1417ea79a: mov r13, qword ptr [rbp - 0xc0]
    r13 = v7308;

    // 0x1417ea7a5: sub rcx, rax
    rcx = v11856;

    // 0x1417ea7a8: sub rcx, rdx
    rcx = v11860;

    // 0x1417ea7ab: add rdx, rax
    rdx = v11844;

    // 0x1417ea7b1: mov rbx, r14
    rbx = v11688;

    // 0x1417ea7b8: sub rcx, rbx
    rcx = v11868;

    // 0x1417ea7c8: add rdx, rbx
    rdx = v11894;

    // 0x1417ea7cb: sub rax, rbx
    rax = v11884;

    // 0x1417ea7d2: add rdx, rsi
    rdx = v11932;

    // 0x1417ea7d5: sub rax, rsi
    rax = v11924;

    // 0x1417ea7dc: add rax, rdx
    rax = v11936;

    // 0x1417ea7e6: mov rax, qword ptr [rbp - 0x188]
    rax = v6727;

    // 0x1417ea7ed: sub rax, r11
    rax = t92;

    // 0x1417ea7f0: imul rax, qword ptr [rbp - 0x50]
    rax = v11977;

    // 0x1417ea7f5: add rax, r11
    rax = t93;

    // 0x1417ea7ff: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7375;

    // 0x1417ea817: mov rsi, qword ptr [rbp - 0x180]
    rsi = v7362;

    // 0x1417ea840: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10985;

    // 0x1417ea84d: or rcx, rdx
    rcx = v12084;

    // 0x1417ea850: imul rsi, rcx
    rsi = v12040;

    // 0x1417ea854: imul rcx, rax
    rcx = v12032;

    // 0x1417ea87e: mov r14, qword ptr [rbp - 0x128]
    r14 = v9234;

    // 0x1417ea893: add rax, rcx
    rax = v12152;

    // 0x1417ea8a4: mov rdi, qword ptr [rbp - 0x190]
    rdi = v7388;

    // 0x1417ea8ab: imul rsi, rdi
    rsi = t94;

    // 0x1417ea8af: mov r11, qword ptr [rbp - 0x108]
    r11 = v10073;

    // 0x1417ea8b6: sub rdi, r11
    rdi = v12168;

    // 0x1417ea8b9: sub rcx, rax
    rcx = v12148;

    // 0x1417ea8c6: add rdx, rcx
    rdx = v12192;

    // 0x1417ea8d5: sub rsi, r9
    rsi = v12170;

    // 0x1417ea8d8: mov r12, qword ptr [rbp - 0x38]
    r12 = v9785;

    // 0x1417ea8e0: add r8, rsi
    r8 = v12222;

    // 0x1417ea8e3: sub rdi, r8
    rdi = v12176;

    // 0x1417ea8e9: mov r10, r8
    r10 = v12242;

    // 0x1417ea8ec: sub r8, r11
    r8 = v12242;

    // 0x1417ea8ef: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9737;

    // 0x1417ea8f7: sub r8, r10
    r8 = v12252;

    // 0x1417ea904: add r11, r8
    r11 = v12274;

    // 0x1417ea907: add rsi, r9
    rsi = v12210;

    // 0x1417ea90a: sub rdi, r10
    rdi = v12234;

    // 0x1417ea90d: add rsi, r10
    rsi = v12262;

    // 0x1417ea910: mov r10, qword ptr [rbp - 0x20]
    r10 = v9963;

    // 0x1417ea918: sub rdi, r11
    rdi = v12292;

    // 0x1417ea91b: add rsi, r11
    rsi = v12310;

    // 0x1417ea91e: mov r11, qword ptr [rbp - 0x10]
    r11 = v10393;

    // 0x1417ea926: add rsi, rdi
    rsi = v12332;

    // 0x1417ea93a: mov rdi, qword ptr [rbp - 0x120]
    rdi = v9617;

    // 0x1417ea948: add rsi, rdi
    rsi = v12357;

    // 0x1417ea95c: mov r8, qword ptr [rbp - 0x78]
    r8 = v10289;

    // 0x1417ea963: sub r8, rdi
    r8 = v12395;

    // 0x1417ea966: mov r9, r8
    r9 = v12403;

    // 0x1417ea97d: add rsi, rdi
    rsi = v12423;

    // 0x1417ea991: add rdi, r8
    rdi = v12441;

    // 0x1417ea9a9: sub rcx, rdx
    rcx = v12184;

    // 0x1417ea9b6: add rdi, rcx
    rdi = v12486;

    // 0x1417ea9bd: sub rcx, rdi
    rcx = v12478;

    // 0x1417ea9ca: add r8, rcx
    r8 = v12508;

    // 0x1417ea9d1: sub rcx, r8
    rcx = v12500;

    // 0x1417ea9de: add r9, rcx
    r9 = v12530;

    // 0x1417ea9e5: sub rcx, r9
    rcx = v12522;

    // 0x1417ea9f2: add r10, rcx
    r10 = v12552;

    // 0x1417ea9f9: add rsi, r13
    rsi = v11854;

    // 0x1417ea9fc: add rsi, rax
    rsi = v12566;

    // 0x1417ea9ff: add rsi, rdx
    rsi = v12574;

    // 0x1417eaa02: add rsi, rdi
    rsi = v12582;

    // 0x1417eaa05: add rsi, r8
    rsi = v12590;

    // 0x1417eaa08: add rsi, r9
    rsi = v12598;

    // 0x1417eaa0b: add rsi, r10
    rsi = v12606;

    // 0x1417eaa1f: mov r12, r15
    r12 = v11367;

    // 0x1417eaa29: pop rbp
    rbp = v6615;

    // 0x14040daf3: mov rsp, r12
    rsp = v12640;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11382;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11395;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11410;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11633;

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
    r9 = v11787;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11956;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11989;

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
    rdx = v12336;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12674;

    // 0x14014ff7b: mov rax, rcx
    rax = v12668;

    // 0x14014ff88: mov r10, rsi
    r10 = v12802;

    // 0x14014ff8b: imul r10, r8
    r10 = t95;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12810;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t96;

    // 0x14014ff96: mov rcx, r10
    rcx = v12810;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t97;

    // 0x14014ff9d: shr rbx, cl
    rbx = t98;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12724;

    // 0x14014ffa3: xor rbx, r10
    rbx = t99;

    // 0x14014ffa6: imul rbx, r8
    rbx = t100;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t101;

    // 0x14014ffb1: or rax, r9
    rax = v12698;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t102;

    // 0x14014ffc9: neg rcx
    rcx = t103;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t104;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t105;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t106;

    // 0x14014fff8: imul rdx, rbx
    rdx = t107;

    // 0x140150003: sub r9, rdx
    r9 = t108;

    // 0x140150006: mov rdx, rax
    rdx = v12866;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t109;
    *(uint8_t*)0x7fff001fee4e = t110;
    *(uint8_t*)0x7fff001fee4d = t111;
    *(uint8_t*)0x7fff001fee4c = t112;
    *(uint8_t*)0x7fff001fee4b = t113;
    *(uint8_t*)0x7fff001fee4a = t114;
    *(uint8_t*)0x7fff001fee49 = t115;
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
    *(uint8_t*)0x7fff001fee77 = t116;
    *(uint8_t*)0x7fff001fee76 = t117;
    *(uint8_t*)0x7fff001fee75 = t118;
    *(uint8_t*)0x7fff001fee74 = t119;
    *(uint8_t*)0x7fff001fee73 = t120;
    *(uint8_t*)0x7fff001fee72 = t121;
    *(uint8_t*)0x7fff001fee71 = t122;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t123;
    *(uint8_t*)0x7fff001fee96 = t124;
    *(uint8_t*)0x7fff001fee95 = t125;
    *(uint8_t*)0x7fff001fee94 = t126;
    *(uint8_t*)0x7fff001fee93 = t127;
    *(uint8_t*)0x7fff001fee92 = t128;
    *(uint8_t*)0x7fff001fee91 = t129;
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
    *(uint8_t*)0x7fff001feecf = t130;
    *(uint8_t*)0x7fff001feece = t131;
    *(uint8_t*)0x7fff001feecd = t132;
    *(uint8_t*)0x7fff001feecc = t133;
    *(uint8_t*)0x7fff001feecb = t134;
    *(uint8_t*)0x7fff001feeca = t135;
    *(uint8_t*)0x7fff001feec9 = t136;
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
    *(uint8_t*)0x7fff001fee27 = t137;
    *(uint8_t*)0x7fff001fee26 = t138;
    *(uint8_t*)0x7fff001fee25 = t139;
    *(uint8_t*)0x7fff001fee24 = t140;
    *(uint8_t*)0x7fff001fee23 = t141;
    *(uint8_t*)0x7fff001fee22 = t142;
    *(uint8_t*)0x7fff001fee21 = t143;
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
    *(uint8_t*)0x7fff001fef2f = t144;
    *(uint8_t*)0x7fff001fef2e = t145;
    *(uint8_t*)0x7fff001fef2d = t146;
    *(uint8_t*)0x7fff001fef2c = t147;
    *(uint8_t*)0x7fff001fef2b = t148;
    *(uint8_t*)0x7fff001fef2a = t149;
    *(uint8_t*)0x7fff001fef29 = t150;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t151;
    *(uint8_t*)0x7fff001fef3e = t152;
    *(uint8_t*)0x7fff001fef3d = t153;
    *(uint8_t*)0x7fff001fef3c = t154;
    *(uint8_t*)0x7fff001fef3b = t155;
    *(uint8_t*)0x7fff001fef3a = t156;
    *(uint8_t*)0x7fff001fef39 = t157;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t158;
    *(uint8_t*)0x7fff001fef46 = t159;
    *(uint8_t*)0x7fff001fef45 = t160;
    *(uint8_t*)0x7fff001fef44 = t161;
    *(uint8_t*)0x7fff001fef43 = t162;
    *(uint8_t*)0x7fff001fef42 = t163;
    *(uint8_t*)0x7fff001fef41 = t164;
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
    *(uint8_t*)0x7fff001fef67 = t165;
    *(uint8_t*)0x7fff001fef66 = t166;
    *(uint8_t*)0x7fff001fef65 = t167;
    *(uint8_t*)0x7fff001fef64 = t168;
    *(uint8_t*)0x7fff001fef63 = t169;
    *(uint8_t*)0x7fff001fef62 = t170;
    *(uint8_t*)0x7fff001fef61 = t171;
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
    *(uint8_t*)0x7fff001fef97 = t172;
    *(uint8_t*)0x7fff001fef96 = t173;
    *(uint8_t*)0x7fff001fef95 = t174;
    *(uint8_t*)0x7fff001fef94 = t175;
    *(uint8_t*)0x7fff001fef93 = t176;
    *(uint8_t*)0x7fff001fef92 = t177;
    *(uint8_t*)0x7fff001fef91 = t178;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t179;
    *(uint8_t*)0x7fff001fef9e = t180;
    *(uint8_t*)0x7fff001fef9d = t181;
    *(uint8_t*)0x7fff001fef9c = t182;
    *(uint8_t*)0x7fff001fef9b = t183;
    *(uint8_t*)0x7fff001fef9a = t184;
    *(uint8_t*)0x7fff001fef99 = t185;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t186;
    *(uint8_t*)0x7fff001fefb6 = t187;
    *(uint8_t*)0x7fff001fefb5 = t188;
    *(uint8_t*)0x7fff001fefb4 = t189;
    *(uint8_t*)0x7fff001fefb3 = t190;
    *(uint8_t*)0x7fff001fefb2 = t191;
    *(uint8_t*)0x7fff001fefb1 = t192;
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

    // 0x140453472: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420b2607: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420b2618: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142594e95: push rbp
    *(uint8_t*)0x7fff001fee37 = t165;
    *(uint8_t*)0x7fff001fee36 = t166;
    *(uint8_t*)0x7fff001fee35 = t167;
    *(uint8_t*)0x7fff001fee34 = t168;
    *(uint8_t*)0x7fff001fee33 = t169;
    *(uint8_t*)0x7fff001fee32 = t170;
    *(uint8_t*)0x7fff001fee31 = t171;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142594ebc: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x804bdac11a500fdd;

    // 0x142594ec2: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v2813;

    // 0x142594ed5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x804bdac11a500fde;

    // 0x142594ed8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x142594ee2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2854;

    // 0x142594f14: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2910;

    // 0x142594f24: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5469ad03a1e266ae;

    // 0x142594f2e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2946;

    // 0x142594f5e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2998;

    // 0x142594f67: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2961;

    // 0x142594f78: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3035;

    // 0x142594f83: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v2673;

    // 0x142594ffa: cmp r13d, 0xb8e8ba
    *(bytes<0>*)<sym> = 0x0;

    // 0x142595007: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142595060: cmp qword ptr [rbp - 0x10], r10
    *(bytes<0>*)<sym> = v3035;

    // 0x142595068: cmp rsi, r10
    *(bytes<0>*)<sym> = v3130;

    // 0x142595073: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142595080: cmp r13d, 0xabe79d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425950af: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425950be: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425950e3: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3574;

    // 0x14259511c: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v3619;

    // 0x142595211: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3920;

    // 0x14259521b: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v3939;

    // 0x142595271: cmp r9, rax
    *(bytes<0>*)<sym> = 0x3aab352aea658012;

    // 0x14259527e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4055;

    // 0x142595295: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd7dc6a1217db935c;

    // 0x142595345: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4283;

    // 0x1425953a0: cmp r10, rax
    *(bytes<0>*)<sym> = 0x90b537df5c0ed7dc;

    // 0x1425953d4: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v4452;

    // 0x1425953e5: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v4481;

    // 0x1425954d1: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4751;

    // 0x142595521: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x664dca657bb7b4d3;

    // 0x142595553: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v4905;

    // 0x142595561: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v4934;

    // 0x14259556e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v4741;

    // 0x142595575: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v4768;

    // 0x14259564f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5222;

    // 0x14259568d: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2d = 0x2c;
    *(uint8_t*)0x7fff001fee2c = 0xed;
    *(uint8_t*)0x7fff001fee2b = 0xd6;
    *(uint8_t*)0x7fff001fee2a = 0xcf;
    *(uint8_t*)0x7fff001fee29 = 0x59;
    *(uint64_t*)0x7fff001fee28 = v5292;

    // 0x142595699: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t193;
    *(uint8_t*)0x7fff001fedce = t194;
    *(uint8_t*)0x7fff001fedcd = t195;
    *(uint8_t*)0x7fff001fedcc = t196;
    *(uint8_t*)0x7fff001fedcb = t197;
    *(uint8_t*)0x7fff001fedca = t198;
    *(uint8_t*)0x7fff001fedc9 = t199;
    *(uint64_t*)0x7fff001fedc8 = v5307;

    // 0x1425956a1: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v5320;

    // 0x1425956ac: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t200;
    *(uint8_t*)0x7fff001fedc6 = t201;
    *(uint8_t*)0x7fff001fedc5 = t202;
    *(uint8_t*)0x7fff001fedc4 = t203;
    *(uint8_t*)0x7fff001fedc3 = t204;
    *(uint8_t*)0x7fff001fedc2 = t205;
    *(uint8_t*)0x7fff001fedc1 = t206;
    *(uint64_t*)0x7fff001fedc0 = v5333;

    // 0x1425956be: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t207;
    *(uint8_t*)0x7fff001fedbe = t208;
    *(uint8_t*)0x7fff001fedbd = t209;
    *(uint8_t*)0x7fff001fedbc = t210;
    *(uint8_t*)0x7fff001fedbb = t211;
    *(uint8_t*)0x7fff001fedba = t212;
    *(uint8_t*)0x7fff001fedb9 = t213;
    *(uint64_t*)0x7fff001fedb8 = v5348;

    // 0x1425956d1: mov qword ptr [r12 + rcx], r15
    *(uint64_t*)0x7fff001fed58 = v5365;

    // 0x1425956f8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x8a0ca52e91c77a0b;

    // 0x14259576c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5565;

    // 0x1425957d2: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5559;

    // 0x1425958b6: and r9d, 0x6bd3bc
    *(bytes<0>*)<sym> = t214;

    // 0x1425958bf: cmp rdi, rcx
    *(bytes<0>*)<sym> = t215;

    // 0x1425958c6: or esi, r9d
    *(bytes<0>*)<sym> = t216;

    // 0x1425958c9: cmp rcx, r15
    *(bytes<0>*)<sym> = t217;

    // 0x1425958d4: mov qword ptr [rcx], r15
    *(uint64_t*)0x7fff001fee40 = v6034;

    // 0x1425958d7: mov qword ptr [rcx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t218;
    *(uint8_t*)0x7fff001fee4e = t219;
    *(uint8_t*)0x7fff001fee4d = t220;
    *(uint8_t*)0x7fff001fee4c = t221;
    *(uint8_t*)0x7fff001fee4b = t222;
    *(uint8_t*)0x7fff001fee4a = t223;
    *(uint8_t*)0x7fff001fee49 = t224;
    *(uint64_t*)0x7fff001fee48 = v5725;

    // 0x1425958db: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t225;
    *(uint8_t*)0x7fff001fee76 = t226;
    *(uint8_t*)0x7fff001fee75 = t227;
    *(uint8_t*)0x7fff001fee74 = t228;
    *(uint8_t*)0x7fff001fee73 = t229;
    *(uint8_t*)0x7fff001fee72 = t230;
    *(uint8_t*)0x7fff001fee71 = t231;
    *(uint64_t*)0x7fff001fee70 = v5820;

    // 0x1425958df: mov qword ptr [rcx + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v5840;

    // 0x1425958e3: mov qword ptr [rcx + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v5898;

    // 0x1425958ed: adc ebx, 0
    *(bytes<0>*)<sym> = t232;

    // 0x1425958f0: sub ebx, esi
    *(bytes<0>*)<sym> = t233;

    // 0x142595903: add ebx, 0x35e9de
    *(bytes<0>*)<sym> = t234;

    // 0x14259592c: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t235;
    *(uint8_t*)0x7fff001fefb6 = t236;
    *(uint8_t*)0x7fff001fefb5 = t237;
    *(uint8_t*)0x7fff001fefb4 = t238;
    *(uint8_t*)0x7fff001fefb3 = t239;
    *(uint8_t*)0x7fff001fefb2 = t240;
    *(uint8_t*)0x7fff001fefb1 = t241;
    *(uint64_t*)0x7fff001fefb0 = v6185;

    // 0x1425959e5: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6378;

    // 0x1417e96d7: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v6615;

    // 0x1417e9704: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa7b0ad2a1fc142af;

    // 0x1417e9707: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1417e9715: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc112e5e0e179e369;

    // 0x1417e9728: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa7b0ad2a1fc142b0;

    // 0x1417e972e: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6693;

    // 0x1417e973e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf37deb2afa31079a;

    // 0x1417e974f: mov qword ptr [rbp - 0x188], r8
    *(uint8_t*)0x7fff001fecaf = t249;
    *(uint8_t*)0x7fff001fecae = t250;
    *(uint8_t*)0x7fff001fecad = t251;
    *(uint8_t*)0x7fff001fecac = t252;
    *(uint8_t*)0x7fff001fecab = t253;
    *(uint8_t*)0x7fff001fecaa = t254;
    *(uint8_t*)0x7fff001feca9 = t255;
    *(uint64_t*)0x7fff001feca8 = v6727;

    // 0x1417e9762: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf37deb2afa310799;

    // 0x1417e976b: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6757;

    // 0x1417e977e: cmp r11, rax
    *(bytes<0>*)<sym> = 0xc112e5e0e179e36a;

    // 0x1417e97aa: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6795;

    // 0x1417e97eb: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
    *(uint64_t*)0x7fff001fee20 = v6644;

    // 0x1417e981b: cmp rdx, rdi
    *(bytes<0>*)<sym> = t263;

    // 0x1417e981e: adc r9d, r8d
    *(bytes<0>*)<sym> = t264;

    // 0x1417e9824: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417e984a: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t265;
    *(uint8_t*)0x7fff001fecc6 = t266;
    *(uint8_t*)0x7fff001fecc5 = t267;
    *(uint8_t*)0x7fff001fecc4 = t268;
    *(uint8_t*)0x7fff001fecc3 = t269;
    *(uint8_t*)0x7fff001fecc2 = t270;
    *(uint8_t*)0x7fff001fecc1 = t271;
    *(uint64_t*)0x7fff001fecc0 = v7053;

    // 0x1417e987f: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6725;

    // 0x1417e98b5: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v6791;

    // 0x1417e98c0: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x3f;
    *(uint8_t*)0x7fff001fed5e = 0x53;
    *(uint8_t*)0x7fff001fed5d = 0xa4;
    *(uint8_t*)0x7fff001fed5c = 0x8b;
    *(uint8_t*)0x7fff001fed5b = 0x19;
    *(uint8_t*)0x7fff001fed5a = 0x7c;
    *(uint8_t*)0x7fff001fed59 = 0xa3;
    *(uint64_t*)0x7fff001fed58 = v7230;

    // 0x1417e98cc: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t272;
    *(uint8_t*)0x7fff001fed9e = t273;
    *(uint8_t*)0x7fff001fed9d = t274;
    *(uint8_t*)0x7fff001fed9c = t275;
    *(uint8_t*)0x7fff001fed9b = t276;
    *(uint8_t*)0x7fff001fed9a = t277;
    *(uint8_t*)0x7fff001fed99 = t278;
    *(uint64_t*)0x7fff001fed98 = v7243;

    // 0x1417e98d8: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t279;
    *(uint8_t*)0x7fff001fed96 = t280;
    *(uint8_t*)0x7fff001fed95 = t281;
    *(uint8_t*)0x7fff001fed94 = t282;
    *(uint8_t*)0x7fff001fed93 = t283;
    *(uint8_t*)0x7fff001fed92 = t284;
    *(uint8_t*)0x7fff001fed91 = t285;
    *(uint64_t*)0x7fff001fed90 = v7256;

    // 0x1417e98e4: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v7269;

    // 0x1417e98f0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t286;
    *(uint8_t*)0x7fff001fed8e = t287;
    *(uint8_t*)0x7fff001fed8d = t288;
    *(uint8_t*)0x7fff001fed8c = t289;
    *(uint8_t*)0x7fff001fed8b = t290;
    *(uint8_t*)0x7fff001fed8a = t291;
    *(uint8_t*)0x7fff001fed89 = t292;
    *(uint64_t*)0x7fff001fed88 = v7282;

    // 0x1417e98ff: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t293;
    *(uint8_t*)0x7fff001fedb6 = t294;
    *(uint8_t*)0x7fff001fedb5 = t295;
    *(uint8_t*)0x7fff001fedb4 = t296;
    *(uint8_t*)0x7fff001fedb3 = t297;
    *(uint8_t*)0x7fff001fedb2 = t298;
    *(uint8_t*)0x7fff001fedb1 = t299;
    *(uint64_t*)0x7fff001fedb0 = v7295;

    // 0x1417e9913: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t300;
    *(uint8_t*)0x7fff001fecce = t301;
    *(uint8_t*)0x7fff001feccd = t302;
    *(uint8_t*)0x7fff001feccc = t303;
    *(uint8_t*)0x7fff001feccb = t304;
    *(uint8_t*)0x7fff001fecca = t305;
    *(uint8_t*)0x7fff001fecc9 = t306;
    *(uint64_t*)0x7fff001fecc8 = v7310;

    // 0x1417e9922: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t307;
    *(uint8_t*)0x7fff001fed06 = t308;
    *(uint8_t*)0x7fff001fed05 = t309;
    *(uint8_t*)0x7fff001fed04 = t310;
    *(uint8_t*)0x7fff001fed03 = t311;
    *(uint8_t*)0x7fff001fed02 = t312;
    *(uint8_t*)0x7fff001fed01 = t313;
    *(uint64_t*)0x7fff001fed00 = v7323;

    // 0x1417e9931: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t314;
    *(uint8_t*)0x7fff001fecd6 = t315;
    *(uint8_t*)0x7fff001fecd5 = t316;
    *(uint8_t*)0x7fff001fecd4 = t317;
    *(uint8_t*)0x7fff001fecd3 = t318;
    *(uint8_t*)0x7fff001fecd2 = t319;
    *(uint8_t*)0x7fff001fecd1 = t320;
    *(uint64_t*)0x7fff001fecd0 = v7336;

    // 0x1417e9940: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t321;
    *(uint8_t*)0x7fff001fecee = t322;
    *(uint8_t*)0x7fff001feced = t323;
    *(uint8_t*)0x7fff001fecec = t324;
    *(uint8_t*)0x7fff001feceb = t325;
    *(uint8_t*)0x7fff001fecea = t326;
    *(uint8_t*)0x7fff001fece9 = t327;
    *(uint64_t*)0x7fff001fece8 = v7349;

    // 0x1417e994f: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v7362;

    // 0x1417e995e: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v7375;

    // 0x1417e996d: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = t328;
    *(uint8_t*)0x7fff001feca6 = t329;
    *(uint8_t*)0x7fff001feca5 = t330;
    *(uint8_t*)0x7fff001feca4 = t331;
    *(uint8_t*)0x7fff001feca3 = t332;
    *(uint8_t*)0x7fff001feca2 = t333;
    *(uint8_t*)0x7fff001feca1 = t334;
    *(uint64_t*)0x7fff001feca0 = v7388;

    // 0x1417e9978: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v7401;

    // 0x1417e998d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v7416;

    // 0x1417e99c5: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v7308;

    // 0x1417e99fc: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v6091;

    // 0x1417e9a07: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7561;

    // 0x1417e9a3b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v7151;

    // 0x1417e9a9b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v7698;

    // 0x1417e9b27: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v7647;

    // 0x1417e9b4a: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0xbe;
    *(uint8_t*)0x7fff001fedf6 = 0xde;
    *(uint8_t*)0x7fff001fedf5 = 0x28;
    *(uint8_t*)0x7fff001fedf4 = 0xd0;
    *(uint8_t*)0x7fff001fedf3 = 0xed;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0xd4;
    *(uint64_t*)0x7fff001fedf0 = v7844;

    // 0x1417e9ba3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x98a70480ac11e90b;

    // 0x1417e9bb1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8034;

    // 0x1417e9bff: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v8154;

    // 0x1417e9c64: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8257;

    // 0x1417e9c6c: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8272;

    // 0x1417e9c7d: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xc8;
    *(uint8_t*)0x7fff001fecf6 = 0xbe;
    *(uint8_t*)0x7fff001fecf5 = 0xc7;
    *(uint8_t*)0x7fff001fecf4 = 0xd3;
    *(uint8_t*)0x7fff001fecf3 = 0x5f;
    *(uint8_t*)0x7fff001fecf2 = 0x31;
    *(uint8_t*)0x7fff001fecf1 = 0x5c;
    *(uint64_t*)0x7fff001fecf0 = v8289;

    // 0x1417e9c93: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x49;
    *(uint8_t*)0x7fff001fed6e = 0xb0;
    *(uint8_t*)0x7fff001fed6d = 0x5b;
    *(uint8_t*)0x7fff001fed6c = 0x8d;
    *(uint8_t*)0x7fff001fed6b = 0xe2;
    *(uint8_t*)0x7fff001fed6a = 0xd4;
    *(uint8_t*)0x7fff001fed69 = 0x84;
    *(uint64_t*)0x7fff001fed68 = v8316;

    // 0x1417e9c9e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8335;

    // 0x1417e9cdc: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8392;

    // 0x1417e9d00: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xaa;
    *(uint8_t*)0x7fff001fedce = 0x4f;
    *(uint8_t*)0x7fff001fedcd = 0x55;
    *(uint8_t*)0x7fff001fedcc = 0x97;
    *(uint8_t*)0x7fff001fedcb = 0x5c;
    *(uint8_t*)0x7fff001fedca = 0xdb;
    *(uint8_t*)0x7fff001fedc9 = 0x81;
    *(uint64_t*)0x7fff001fedc8 = v8432;

    // 0x1417e9da3: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x36;
    *(uint8_t*)0x7fff001fed1e = 0xbd;
    *(uint8_t*)0x7fff001fed1d = 0xfc;
    *(uint8_t*)0x7fff001fed1c = 0xd;
    *(uint8_t*)0x7fff001fed1b = 0xcb;
    *(uint8_t*)0x7fff001fed1a = 0xdd;
    *(uint8_t*)0x7fff001fed19 = 0x1e;
    *(uint64_t*)0x7fff001fed18 = v8625;

    // 0x1417e9e58: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x1;
    *(uint8_t*)0x7fff001fed23 = 0x40;
    *(uint8_t*)0x7fff001fed22 = 0x14;
    *(uint8_t*)0x7fff001fed21 = 0xff;
    *(uint64_t*)0x7fff001fed20 = v8823;

    // 0x1417e9f1e: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9055;

    // 0x1417e9f37: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v9082;

    // 0x1417e9f7e: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb62057fb17292acd;

    // 0x1417e9fb6: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v9234;

    // 0x1417ea049: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xa8;

    // 0x1417ea055: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9422;

    // 0x1417ea0af: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2cc6527cb151c1a1;

    // 0x1417ea0c4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9546;

    // 0x1417ea0f7: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x5a;
    *(uint8_t*)0x7fff001fed16 = 0x54;
    *(uint8_t*)0x7fff001fed15 = 0x6d;
    *(uint8_t*)0x7fff001fed14 = 0x89;
    *(uint8_t*)0x7fff001fed13 = 0xb9;
    *(uint8_t*)0x7fff001fed12 = 0x96;
    *(uint8_t*)0x7fff001fed11 = 0xa1;
    *(uint64_t*)0x7fff001fed10 = v9617;

    // 0x1417ea156: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9737;

    // 0x1417ea15d: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x46;
    *(uint8_t*)0x7fff001fed3e = 0x9b;
    *(uint8_t*)0x7fff001fed3d = 0x12;
    *(uint8_t*)0x7fff001fed3c = 0x95;
    *(uint8_t*)0x7fff001fed3b = 0x9a;
    *(uint8_t*)0x7fff001fed3a = 0x34;
    *(uint8_t*)0x7fff001fed39 = 0xc;
    *(uint64_t*)0x7fff001fed38 = v6646;

    // 0x1417ea177: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9785;

    // 0x1417ea20b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9963;

    // 0x1417ea220: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x32ae40316e1d549c;

    // 0x1417ea260: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe833521aff301769;

    // 0x1417ea275: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10073;

    // 0x1417ea28a: mov dword ptr [r10 + r9], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1417ea2a5: movups xmmword ptr [r10 + r9], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed48 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x49b05b8de2d484fc;

    // 0x1417ea2b5: mov qword ptr [rsi + r9], r10
    *(uint64_t*)0x7fff001fed40 = v10126;

    // 0x1417ea2f8: mov qword ptr [r10 + r12], rcx
    *(uint8_t*)0x7fff001fed47 = 0xaa;
    *(uint8_t*)0x7fff001fed46 = 0x4f;
    *(uint8_t*)0x7fff001fed45 = 0x55;
    *(uint8_t*)0x7fff001fed44 = 0x97;
    *(uint8_t*)0x7fff001fed43 = 0x5c;
    *(uint8_t*)0x7fff001fed42 = 0xdb;
    *(uint8_t*)0x7fff001fed41 = 0x81;
    *(uint64_t*)0x7fff001fed40 = v10189;

    // 0x1417ea310: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x68bf4ea6f1d4137b;

    // 0x1417ea347: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x79;
    *(uint8_t*)0x7fff001fedbe = 0xb8;
    *(uint8_t*)0x7fff001fedbd = 0x8d;
    *(uint8_t*)0x7fff001fedbc = 0x22;
    *(uint8_t*)0x7fff001fedbb = 0xce;
    *(uint8_t*)0x7fff001fedba = 0x4d;
    *(uint8_t*)0x7fff001fedb9 = 0xba;
    *(uint64_t*)0x7fff001fedb8 = v10289;

    // 0x1417ea38c: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10393;

    // 0x1417ea397: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x61;
    *(uint8_t*)0x7fff001fedee = 0x36;
    *(uint8_t*)0x7fff001feded = 0x5;
    *(uint8_t*)0x7fff001fedec = 0xe5;
    *(uint8_t*)0x7fff001fedeb = 0x32;
    *(uint8_t*)0x7fff001fedea = 0x32;
    *(uint8_t*)0x7fff001fede9 = 0x53;
    *(uint64_t*)0x7fff001fede8 = v10415;

    // 0x1417ea3fd: and r15d, edx
    *(bytes<0>*)<sym> = t335;

    // 0x1417ea45b: cmp r11, r9
    *(bytes<0>*)<sym> = t336;

    // 0x1417ea45e: adc r8d, r14d
    *(bytes<0>*)<sym> = t337;

    // 0x1417ea464: cmp r11, rcx
    *(bytes<0>*)<sym> = t338;

    // 0x1417ea467: sbb r8d, r15d
    *(bytes<0>*)<sym> = t339;

    // 0x1417ea4c0: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10851;

    // 0x1417ea4e7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v10882;

    // 0x1417ea4f9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t340;
    *(uint8_t*)0x7fff001fed96 = t341;
    *(uint8_t*)0x7fff001fed95 = t342;
    *(uint8_t*)0x7fff001fed94 = t343;
    *(uint8_t*)0x7fff001fed93 = t344;
    *(uint8_t*)0x7fff001fed92 = t345;
    *(uint8_t*)0x7fff001fed91 = t346;
    *(uint64_t*)0x7fff001fed90 = v10931;

    // 0x1417ea511: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10966;

    // 0x1417ea51c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10985;

    // 0x1417ea549: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11047;

    // 0x1417ea554: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t347;
    *(uint8_t*)0x7fff001fed8e = t348;
    *(uint8_t*)0x7fff001fed8d = t349;
    *(uint8_t*)0x7fff001fed8c = t350;
    *(uint8_t*)0x7fff001fed8b = t351;
    *(uint8_t*)0x7fff001fed8a = t352;
    *(uint8_t*)0x7fff001fed89 = t353;
    *(uint64_t*)0x7fff001fed88 = v11069;

    // 0x1417ea56b: or eax, edi
    *(bytes<0>*)<sym> = t354;

    // 0x1417ea56d: lea ecx, [rdx + rdi]
    *(bytes<0>*)<sym> = t354;

    // 0x1417ea57a: mov eax, edi
    *(bytes<0>*)<sym> = t354;

    // 0x1417ea57c: and eax, r11d
    *(bytes<0>*)<sym> = t355;

    // 0x1417ea57f: and ebx, r11d
    *(bytes<0>*)<sym> = t356;

    // 0x1417ea596: mov esi, r10d
    *(bytes<0>*)<sym> = t357;

    // 0x1417ea599: and esi, r11d
    *(bytes<0>*)<sym> = t358;

    // 0x1417ea59c: lea r14d, [r15 + r10]
    *(bytes<0>*)<sym> = t357;

    // 0x1417ea5a0: or r10d, r15d
    *(bytes<0>*)<sym> = t357;

    // 0x1417ea5a5: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ea5ad: cmp ecx, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x1417ea5b9: and eax, r11d
    *(bytes<0>*)<sym> = t360;

    // 0x1417ea5bf: sub r14d, r8d
    *(bytes<0>*)<sym> = t361;

    // 0x1417ea5c2: and r11d, r14d
    *(bytes<0>*)<sym> = t362;

    // 0x1417ea5dd: cmp esi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ea5fb: mov qword ptr [r13 + r12], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11315;

    // 0x1417ea603: test r15d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417ea614: cmp r11d, eax
    *(bytes<0>*)<sym> = t363;

    // 0x1417ea622: mov qword ptr [r15], rax
    *(uint8_t*)0x7fff001fee47 = 0x61;
    *(uint8_t*)0x7fff001fee46 = 0x36;
    *(uint8_t*)0x7fff001fee45 = 0x5;
    *(uint8_t*)0x7fff001fee44 = 0xe5;
    *(uint8_t*)0x7fff001fee43 = 0x32;
    *(uint8_t*)0x7fff001fee42 = 0x32;
    *(uint8_t*)0x7fff001fee41 = 0x53;
    *(uint64_t*)0x7fff001fee40 = v11369;

    // 0x1417ea62c: mov qword ptr [r15 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11382;

    // 0x1417ea637: mov qword ptr [r15 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t364;
    *(uint8_t*)0x7fff001fee76 = t365;
    *(uint8_t*)0x7fff001fee75 = t366;
    *(uint8_t*)0x7fff001fee74 = t367;
    *(uint8_t*)0x7fff001fee73 = t368;
    *(uint8_t*)0x7fff001fee72 = t369;
    *(uint8_t*)0x7fff001fee71 = t370;
    *(uint64_t*)0x7fff001fee70 = v11395;

    // 0x1417ea645: mov qword ptr [r15 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v11410;

    // 0x1417ea649: add r10d, r8d
    *(bytes<0>*)<sym> = t371;

    // 0x1417ea64c: neg r10d
    *(bytes<0>*)<sym> = t372;

    // 0x1417ea64f: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t373;

    // 0x1417ea679: movzx eax, r14b
    *(bytes<0>*)<sym> = t374;
    *(bytes<0>*)<sym> = t375;

    // 0x1417ea6c2: or ebx, r8d
    *(bytes<0>*)<sym> = t376;

    // 0x1417ea6c5: cmp rsi, rax
    *(bytes<0>*)<sym> = t377;

    // 0x1417ea6c8: adc edi, r8d
    *(bytes<0>*)<sym> = t378;

    // 0x1417ea6ce: cmp rsi, rcx
    *(bytes<0>*)<sym> = v11559;

    // 0x1417ea6d1: sbb edi, ebx
    *(bytes<0>*)<sym> = t379;

    // 0x1417ea6da: mov qword ptr [r15 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t380;
    *(uint8_t*)0x7fff001fee96 = t381;
    *(uint8_t*)0x7fff001fee95 = t382;
    *(uint8_t*)0x7fff001fee94 = t383;
    *(uint8_t*)0x7fff001fee93 = t384;
    *(uint8_t*)0x7fff001fee92 = t385;
    *(uint8_t*)0x7fff001fee91 = t386;
    *(uint64_t*)0x7fff001fee90 = v11633;

    // 0x1417ea756: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t387;
    *(uint8_t*)0x7fff001fef2e = t388;
    *(uint8_t*)0x7fff001fef2d = t389;
    *(uint8_t*)0x7fff001fef2c = t390;
    *(uint8_t*)0x7fff001fef2b = t391;
    *(uint8_t*)0x7fff001fef2a = t392;
    *(uint8_t*)0x7fff001fef29 = t393;
    *(uint64_t*)0x7fff001fef28 = v11787;

    // 0x1417ea7df: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11956;

    // 0x1417ea7f8: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t394;
    *(uint8_t*)0x7fff001fef66 = t395;
    *(uint8_t*)0x7fff001fef65 = t396;
    *(uint8_t*)0x7fff001fef64 = t397;
    *(uint8_t*)0x7fff001fef63 = t398;
    *(uint8_t*)0x7fff001fef62 = t399;
    *(uint8_t*)0x7fff001fef61 = t400;
    *(uint64_t*)0x7fff001fef60 = v11989;

    // 0x1417ea866: mov qword ptr [r15 + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v12114;

    // 0x1417ea86d: mov qword ptr [r15 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v12106;

    // 0x1417ea929: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12336;

    // 0x1417ea994: mov qword ptr [r15 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v12453;

    // 0x14040daf6: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x14040dafb;

    // 0x14040db03: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x14040db07;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t401;
    *(uint8_t*)0x7fff001feff6 = t402;
    *(uint8_t*)0x7fff001feff5 = t403;
    *(uint8_t*)0x7fff001feff4 = t404;
    *(uint8_t*)0x7fff001feff3 = t405;
    *(uint8_t*)0x7fff001feff2 = t406;
    *(uint8_t*)0x7fff001feff1 = t407;
    *(uint64_t*)0x7fff001feff0 = v12680;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t408;
    *(uint8_t*)0x7fff001fefee = t409;
    *(uint8_t*)0x7fff001fefed = t410;
    *(uint8_t*)0x7fff001fefec = t411;
    *(uint8_t*)0x7fff001fefeb = t412;
    *(uint8_t*)0x7fff001fefea = t413;
    *(uint8_t*)0x7fff001fefe9 = t414;
    *(uint64_t*)0x7fff001fefe8 = v12688;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t415;
    *(uint8_t*)0x7fff001fefe6 = t416;
    *(uint8_t*)0x7fff001fefe5 = t417;
    *(uint8_t*)0x7fff001fefe4 = t418;
    *(uint8_t*)0x7fff001fefe3 = t419;
    *(uint8_t*)0x7fff001fefe2 = t420;
    *(uint8_t*)0x7fff001fefe1 = t421;
    *(uint64_t*)0x7fff001fefe0 = v12720;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t422;
    *(uint8_t*)0x7fff001fefde = t423;
    *(uint8_t*)0x7fff001fefdd = t424;
    *(uint8_t*)0x7fff001fefdc = t425;
    *(uint8_t*)0x7fff001fefdb = t426;
    *(uint8_t*)0x7fff001fefda = t427;
    *(uint8_t*)0x7fff001fefd9 = t428;
    *(uint64_t*)0x7fff001fefd8 = v12718;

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
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;
```
