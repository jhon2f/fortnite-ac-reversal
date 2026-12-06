# Devirtualized pseudocode — chain driver_14049c8c9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049c8c9` |
| seed | `0x599427792dadbb0c` |
| insns_emulated | `4000` |
| expected_insns | `7958` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140bf80e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3719 |
| raw mem_writes | 2012 |
| stmts after lifting | 5731 |
| constant-only writes before fold | 4149 |
| constant-only writes after fold  | 4149 |
| byte-stores coalesced | 202 |
| stmts killed by DCE | 2914 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x6e0e0af627857049
   r12 = 0x6e0e0af627857049
   r13 = 0x0
   rsp = 0x7fff001feab0
   rip = 0x140bf80e9
```

## CSE common sub-expressions

```
    t1 = (v3446 * v3431)
    t2 = (v3423 + v3453)
    t3 = (v3402 + v3457)
    t4 = (v3523 - v3525)
    t5 = (v3535 + v3527)
    t6 = (v3955 + v3543)
    t7 = (v9444 - v9446)
    t8 = (v9488 + v9498)
    t9 = (v9496 + v9498)
   t10 = (v10043 ^ v10039)
   t11 = (v10045 * v10039)
   t12 = (v10056 >> 0x3c)
   t13 = (v10065 >> 0x20)
   t14 = (v10067 >> (zext<64>(extract<7:0>(v10058)) & 0x3f))
   t15 = (v10083 ^ v10081)
   t16 = (v10087 * v10081)
   t17 = (v10098 >> 0x3c)
   t18 = (v10107 >> 0x20)
   t19 = (v10109 >> (zext<64>(extract<7:0>(v10100)) & 0x3f))
   t20 = (v10074 ^ v10052)
   t21 = (v10123 * v10039)
   t22 = (v10116 ^ v10094)
   t23 = (v10134 * v10081)
   t24 = (v10141 ^ v10130)
   t25 = (v10215 ^ v10211)
   t26 = (v10217 * v10211)
   t27 = (v10228 >> 0x3c)
   t28 = (v10237 >> 0x20)
   t29 = (v10239 >> (zext<64>(extract<7:0>(v10230)) & 0x3f))
   t30 = (v10246 ^ v10224)
   t31 = (v10253 * v10211)
   t32 = (v10260 ^ v10130)
   t33 = (v10283 ^ v10281)
   t34 = (v10289 * v10281)
   t35 = (v10300 >> 0x3c)
   t36 = (v10309 >> 0x20)
   t37 = (v10311 >> (zext<64>(extract<7:0>(v10302)) & 0x3f))
   t38 = (v10318 ^ v10296)
   t39 = (v10325 * v10281)
   t40 = (v10332 ^ v10130)
   t41 = concat(0x0, ((v10351 == 1) ? 0x1 : 0x0))
   t42 = (v10213 ^ v10353)
   t43 = (v10361 * v10353)
   t44 = (v10372 >> 0x3c)
   t45 = (v10381 >> 0x20)
   t46 = (v10383 >> (zext<64>(extract<7:0>(v10374)) & 0x3f))
   t47 = (v10401 ^ v10397)
   t48 = (v10403 * v10397)
   t49 = (v10414 >> 0x3c)
   t50 = (v10423 >> 0x20)
   t51 = (v10425 >> (zext<64>(extract<7:0>(v10416)) & 0x3f))
   t52 = (v10441 ^ v10439)
   t53 = (v10443 * v10439)
   t54 = (v10454 >> 0x3c)
   t55 = (v10463 >> 0x20)
   t56 = (v10465 >> (zext<64>(extract<7:0>(v10456)) & 0x3f))
   t57 = (v10481 ^ v10479)
   t58 = (v10483 * v10479)
   t59 = (v10494 >> 0x3c)
   t60 = (v10503 >> 0x20)
   t61 = (v10505 >> (zext<64>(extract<7:0>(v10496)) & 0x3f))
   t62 = (v10399 ^ v10519)
   t63 = (v10521 * v10519)
   t64 = (v10532 >> 0x3c)
   t65 = (v10541 >> 0x20)
   t66 = (v10543 >> (zext<64>(extract<7:0>(v10534)) & 0x3f))
   t67 = concat(extract<63:8>(v10534), ((v10279 == 1) ? 0x1 : 0x0))
   t68 = concat(extract<63:8>(v10534), (((v10279 == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)))
   t69 = concat(extract<63:8>(v10534), ((((v10279 == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)) & ((v10351 == 1) ? 0x1 : 0x0)))
   t70 = zext<?>(v10574)
   t71 = (v10390 ^ v10368)
   t72 = (v10588 * v10595)
   t73 = (v10597 ^ v10130)
   t74 = (v10601 - v10621)
   t75 = (v10648 + v10640)
   t76 = (v10432 ^ v10410)
   t77 = (v10658 * v10665)
   t78 = (v10472 ^ v10450)
   t79 = (v10671 * v10678)
   t80 = (v10680 ^ v10667)
   t81 = (v10691 ^ v10684)
   t82 = (v10512 ^ v10490)
   t83 = (v10711 * v10718)
   t84 = (v10720 ^ v10667)
   t85 = (v10731 ^ v10724)
   t86 = (v10550 ^ v10528)
   t87 = (v10751 * v10758)
   t88 = (v10760 ^ v10667)
   t89 = (v10771 ^ v10764)
   t90 = (v10815 | v10693)
   t91 = (v10817 | v10773)
   t92 = concat(0x0, ((v10836 == 1) ? 0x1 : 0x0))
   t93 = (v10853 ^ v10851)
   t94 = (v10855 * v10851)
   t95 = (v10866 >> 0x3c)
   t96 = (v10875 >> 0x20)
   t97 = (v10879 >> (zext<64>(extract<7:0>(v10868)) & 0x3f))
   t98 = (v10886 ^ v10877)
   t99 = (v11060 * v11067)
  t100 = (v11069 ^ v10667)
  t101 = (v11099 - v11091)
  t102 = (v11109 + v11101)
  t103 = zext<?>(v11371)
  t104 = zext<?>(v11374)
  t105 = zext<?>(v11382)
  t106 = zext<?>(v11393)
  t107 = zext<?>(v11398)
  t108 = zext<?>(v11406)
  t109 = zext<?>(v11415)
  t110 = zext<?>(v11424)
  t111 = zext<?>(v11433)
  t112 = (v11443 >> 0x1d)
  t113 = (v11452 >> 0x1c)
  t114 = zext<?>(v11461)
  t115 = concat(0x0, ((v11478 == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, (((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v11503)
  t118 = zext<?>(v11514)
  t119 = zext<?>(v11519)
  t120 = zext<?>(v11527)
  t121 = zext<?>(v11536)
  t122 = zext<?>(v11545)
  t123 = (v11537 << 0x1d)
  t124 = (v11434 | v11553)
  t125 = (v11567 >> 0x3a)
  t126 = (v11369 >> 0x39)
  t127 = concat(extract<63:8>(v11576), (extract<7:0>(v11576) & 0x1d))
  t128 = concat(extract<63:8>(v11504), ((v11595 == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (((v11478 == 1) ? 0x1 : 0x0) & ((v11595 == 1) ? 0x1 : 0x0)))
  t130 = concat(extract<63:8>(v11504), ((v11608 == 1) ? 0x1 : 0x0))
  t131 = concat(extract<63:8>(v11504), (((v11608 == 1) ? 0x1 : 0x0) | (((v11478 == 1) ? 0x1 : 0x0) & ((v11595 == 1) ? 0x1 : 0x0))))
  t132 = zext<?>(v11623)
  t133 = zext<?>(v11632)
  t134 = concat(extract<63:8>(v11633), ((v11646 == 1) ? 0x1 : 0x0))
  t135 = concat(0x0, ((((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0) & ((v11646 == 1) ? 0x1 : 0x0)))
  t136 = concat(extract<63:8>(v11633), (((~(v11659) & ~(v11663)) == 1) ? 0x1 : 0x0))
  t137 = concat(extract<63:8>(v11633), ((((~(v11659) & ~(v11663)) == 1) ? 0x1 : 0x0) | ((((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0) & ((v11646 == 1) ? 0x1 : 0x0))))
  t138 = concat(extract<63:8>(v11633), (((((~(v11659) & ~(v11663)) == 1) ? 0x1 : 0x0) | ((((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0) & ((v11646 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v11576) & 0x1d)))
  t139 = concat(extract<63:8>(v11504), ((((v11608 == 1) ? 0x1 : 0x0) | (((v11478 == 1) ? 0x1 : 0x0) & ((v11595 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11569)))
  t140 = concat(extract<63:8>(v11504), (((((v11608 == 1) ? 0x1 : 0x0) | (((v11478 == 1) ? 0x1 : 0x0) & ((v11595 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11569)) - (((((~(v11659) & ~(v11663)) == 1) ? 0x1 : 0x0) | ((((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0) & ((v11646 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v11576) & 0x1d))))
  t141 = concat(extract<63:8>(v11504), ((((((v11608 == 1) ? 0x1 : 0x0) | (((v11478 == 1) ? 0x1 : 0x0) & ((v11595 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11569)) - (((((~(v11659) & ~(v11663)) == 1) ? 0x1 : 0x0) | ((((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0) & ((v11646 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v11576) & 0x1d))) + 0xe))
  t142 = zext<?>(v11945)
  t143 = (v11948 & v11560)
  t144 = (v11946 << 0x3a)
  t145 = (v11950 | v11957)
  t146 = (v11975 * v11971)
  t147 = (v11977 - v11964)
  t148 = (v11989 + v11964)
  t149 = (v12126 - v11993)
  t150 = (v17358 - v17372)
  t151 = concat(0xeac66976e8ad2e, ((v10351 == 1) ? 0x1 : 0x0))
  t152 = concat(0xeac66976e8ad2e, (((v10351 == 1) ? 0x1 : 0x0) & ((v10279 == 1) ? 0x1 : 0x0)))
  t153 = concat(0xeac66976e8ad2e, ((((v10351 == 1) ? 0x1 : 0x0) & ((v10279 == 1) ? 0x1 : 0x0)) & ((v10205 == 1) ? 0x1 : 0x0)))
  t154 = zext<?>(v17817)
  t155 = extract<63:56>(v2048)
  t156 = extract<55:48>(v2048)
  t157 = extract<47:40>(v2048)
  t158 = extract<39:32>(v2048)
  t159 = extract<31:24>(v2048)
  t160 = extract<23:16>(v2048)
  t161 = extract<15:8>(v2048)
  t162 = extract<63:56>(v2050)
  t163 = extract<55:48>(v2050)
  t164 = extract<47:40>(v2050)
  t165 = extract<39:32>(v2050)
  t166 = extract<31:24>(v2050)
  t167 = extract<23:16>(v2050)
  t168 = extract<15:8>(v2050)
  t169 = extract<63:56>(v2054)
  t170 = extract<55:48>(v2054)
  t171 = extract<47:40>(v2054)
  t172 = extract<39:32>(v2054)
  t173 = extract<31:24>(v2054)
  t174 = extract<23:16>(v2054)
  t175 = extract<15:8>(v2054)
  t176 = extract<63:56>(v2058)
  t177 = extract<55:48>(v2058)
  t178 = extract<47:40>(v2058)
  t179 = extract<39:32>(v2058)
  t180 = extract<31:24>(v2058)
  t181 = extract<23:16>(v2058)
  t182 = extract<15:8>(v2058)
  t183 = extract<63:56>(v2056)
  t184 = extract<55:48>(v2056)
  t185 = extract<47:40>(v2056)
  t186 = extract<39:32>(v2056)
  t187 = extract<31:24>(v2056)
  t188 = extract<23:16>(v2056)
  t189 = extract<15:8>(v2056)
  t190 = extract<63:56>(v2051)
  t191 = extract<55:48>(v2051)
  t192 = extract<47:40>(v2051)
  t193 = extract<39:32>(v2051)
  t194 = extract<31:24>(v2051)
  t195 = extract<23:16>(v2051)
  t196 = extract<15:8>(v2051)
  t197 = extract<63:56>(v2053)
  t198 = extract<55:48>(v2053)
  t199 = extract<47:40>(v2053)
  t200 = extract<39:32>(v2053)
  t201 = extract<31:24>(v2053)
  t202 = extract<23:16>(v2053)
  t203 = extract<15:8>(v2053)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2057)
  t212 = extract<55:48>(v2057)
  t213 = extract<47:40>(v2057)
  t214 = extract<39:32>(v2057)
  t215 = extract<31:24>(v2057)
  t216 = extract<23:16>(v2057)
  t217 = extract<15:8>(v2057)
  t218 = extract<63:56>(v2403)
  t219 = extract<55:48>(v2403)
  t220 = extract<47:40>(v2403)
  t221 = extract<39:32>(v2403)
  t222 = extract<31:24>(v2403)
  t223 = extract<23:16>(v2403)
  t224 = extract<15:8>(v2403)
  t225 = extract<63:56>(v2059)
  t226 = extract<55:48>(v2059)
  t227 = extract<47:40>(v2059)
  t228 = extract<39:32>(v2059)
  t229 = extract<31:24>(v2059)
  t230 = extract<23:16>(v2059)
  t231 = extract<15:8>(v2059)
  t232 = extract<63:56>(v2049)
  t233 = extract<55:48>(v2049)
  t234 = extract<47:40>(v2049)
  t235 = extract<39:32>(v2049)
  t236 = extract<31:24>(v2049)
  t237 = extract<23:16>(v2049)
  t238 = extract<15:8>(v2049)
  t239 = extract<63:56>(v3431)
  t240 = extract<55:48>(v3431)
  t241 = extract<47:40>(v3431)
  t242 = extract<39:32>(v3431)
  t243 = extract<31:24>(v3431)
  t244 = extract<23:16>(v3431)
  t245 = extract<15:8>(v3431)
  t246 = extract<63:56>(v3453)
  t247 = extract<55:48>(v3453)
  t248 = extract<47:40>(v3453)
  t249 = extract<39:32>(v3453)
  t250 = extract<31:24>(v3453)
  t251 = extract<23:16>(v3453)
  t252 = extract<15:8>(v3453)
  t253 = extract<63:56>(v3957)
  t254 = extract<55:48>(v3957)
  t255 = extract<47:40>(v3957)
  t256 = extract<39:32>(v3957)
  t257 = extract<31:24>(v3957)
  t258 = extract<23:16>(v3957)
  t259 = extract<15:8>(v3957)
  t260 = extract<63:56>(v4254)
  t261 = extract<55:48>(v4254)
  t262 = extract<47:40>(v4254)
  t263 = extract<39:32>(v4254)
  t264 = extract<31:24>(v4254)
  t265 = extract<23:16>(v4254)
  t266 = extract<15:8>(v4254)
  t267 = extract<63:56>(v4319)
  t268 = extract<55:48>(v4319)
  t269 = extract<47:40>(v4319)
  t270 = extract<39:32>(v4319)
  t271 = extract<31:24>(v4319)
  t272 = extract<23:16>(v4319)
  t273 = extract<15:8>(v4319)
  t274 = extract<63:56>(v4332)
  t275 = extract<55:48>(v4332)
  t276 = extract<47:40>(v4332)
  t277 = extract<39:32>(v4332)
  t278 = extract<31:24>(v4332)
  t279 = extract<23:16>(v4332)
  t280 = extract<15:8>(v4332)
  t281 = extract<63:56>(v4358)
  t282 = extract<55:48>(v4358)
  t283 = extract<47:40>(v4358)
  t284 = extract<39:32>(v4358)
  t285 = extract<31:24>(v4358)
  t286 = extract<23:16>(v4358)
  t287 = extract<15:8>(v4358)
  t288 = (v10190 - v10197)
  t289 = (v10264 - v10271)
  t290 = (v10336 - v10343)
  t291 = ((v10351 == 1) ? 0x1 : 0x0)
  t292 = ((((v10279 == 1) ? 0x1 : 0x0) & ((v10205 == 1) ? 0x1 : 0x0)) & ((v10351 == 1) ? 0x1 : 0x0))
  t293 = zext<?>(v10573)
  t294 = extract<63:56>(v10575)
  t295 = extract<55:48>(v10575)
  t296 = extract<47:40>(v10575)
  t297 = extract<39:32>(v10575)
  t298 = extract<31:24>(v10574)
  t299 = extract<23:16>(v10574)
  t300 = extract<15:8>(v10574)
  t301 = extract<63:56>(v10601)
  t302 = extract<55:48>(v10601)
  t303 = extract<47:40>(v10601)
  t304 = extract<39:32>(v10601)
  t305 = extract<31:24>(v10601)
  t306 = extract<23:16>(v10601)
  t307 = extract<15:8>(v10601)
  t308 = extract<63:56>(v10693)
  t309 = extract<55:48>(v10693)
  t310 = extract<47:40>(v10693)
  t311 = extract<39:32>(v10693)
  t312 = extract<31:24>(v10693)
  t313 = extract<23:16>(v10693)
  t314 = extract<15:8>(v10693)
  t315 = extract<63:56>(v10733)
  t316 = extract<55:48>(v10733)
  t317 = extract<47:40>(v10733)
  t318 = extract<39:32>(v10733)
  t319 = extract<31:24>(v10733)
  t320 = extract<23:16>(v10733)
  t321 = extract<15:8>(v10733)
  t322 = extract<63:56>(v10773)
  t323 = extract<55:48>(v10773)
  t324 = extract<47:40>(v10773)
  t325 = extract<39:32>(v10773)
  t326 = extract<31:24>(v10773)
  t327 = extract<23:16>(v10773)
  t328 = extract<15:8>(v10773)
  t329 = extract<63:56>(v11073)
  t330 = extract<55:48>(v11073)
  t331 = extract<47:40>(v11073)
  t332 = extract<39:32>(v11073)
  t333 = extract<31:24>(v11073)
  t334 = extract<23:16>(v11073)
  t335 = extract<15:8>(v11073)
  t336 = extract<31:0>(v11369)
  t337 = (v11371 & 0x6bd332d)
  t338 = (v11374 + v11374)
  t339 = extract<31:0>((v11369 + v11391))
  t340 = (v11393 & 0x1fffffff)
  t341 = -(v11382)
  t342 = (v11406 + extract<31:0>(v11369))
  t343 = (v11415 + 0x16bd332d)
  t344 = (v11424 & 0x1fffffff)
  t345 = (extract<31:0>(v11454) & 0x1ab3efe7)
  t346 = (v11398 - 0x16bd332d)
  t347 = (v11433 - v11398)
  t348 = (extract<31:0>(v11445) + extract<31:0>(v11484))
  t349 = extract<31:0>((v11504 + v11512))
  t350 = (v11514 & 0x1fffffff)
  t351 = (v11514 - v11461)
  t352 = (v11527 - extract<31:0>(v11501))
  t353 = (0x1fffffff & v11536)
  t354 = (v11503 & 0x1fffffff)
  t355 = (v11519 - 0x1d59f7f3)
  t356 = (v11461 + extract<31:0>(v11501))
  t357 = -(v11623)
  t358 = (v11632 & 0x1fffffff)
  t359 = (v11545 - v11519)
  t360 = ((((((v11608 == 1) ? 0x1 : 0x0) | (((v11478 == 1) ? 0x1 : 0x0) & ((v11595 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11569)) - (((((~(v11659) & ~(v11663)) == 1) ? 0x1 : 0x0) | ((((~(v11495) & ~(v11499)) == 1) ? 0x1 : 0x0) & ((v11646 == 1) ? 0x1 : 0x0))) + (extract<7:0>(v11576) & 0x1d))) + 0xe)
  t361 = zext<?>(v11944)
  t362 = extract<63:56>(v12128)
  t363 = extract<55:48>(v12128)
  t364 = extract<47:40>(v12128)
  t365 = extract<39:32>(v12128)
  t366 = extract<31:24>(v12128)
  t367 = extract<23:16>(v12128)
  t368 = extract<15:8>(v12128)
  t369 = extract<63:56>(v12162)
  t370 = extract<55:48>(v12162)
  t371 = extract<47:40>(v12162)
  t372 = extract<39:32>(v12162)
  t373 = extract<31:24>(v12162)
  t374 = extract<23:16>(v12162)
  t375 = extract<15:8>(v12162)
  t376 = extract<63:56>(v17436)
  t377 = extract<55:48>(v17436)
  t378 = extract<47:40>(v17436)
  t379 = extract<39:32>(v17436)
  t380 = extract<31:24>(v17436)
  t381 = extract<23:16>(v17436)
  t382 = extract<15:8>(v17436)
  t383 = ((((v10351 == 1) ? 0x1 : 0x0) & ((v10279 == 1) ? 0x1 : 0x0)) & ((v10205 == 1) ? 0x1 : 0x0))
  t384 = zext<?>(v17816)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ff1ca3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140bf4180: mov rbp, rsp
    rbp = v2770;

    // 0x140bf4183: sub rsp, 0x380
    rsp = 0x7fff001feab0;

    // 0x140bf418a: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140bf4192: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140bf41a1: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x140bf41d5: mov r9, rcx
    r9 = v2830;

    // 0x140bf41d8: mov r10, rcx
    r10 = v2830;

    // 0x140bf41db: xor r9, rdi
    r9 = v2837;

    // 0x140bf41e2: mov rcx, r9
    rcx = v2850;

    // 0x140bf41e9: mov r8, r9
    r8 = v2850;

    // 0x140bf4204: mov rdi, r10
    rdi = v2841;

    // 0x140bf4207: mov r11, r10
    r11 = v2841;

    // 0x140bf420a: xor rdi, r9
    rdi = v2890;

    // 0x140bf4211: mov rcx, rdi
    rcx = v2903;

    // 0x140bf4218: mov rsi, rdi
    rsi = v2903;

    // 0x140bf425d: mov r10, r11
    r10 = v2894;

    // 0x140bf4260: mov r14, r11
    r14 = v2894;

    // 0x140bf426a: xor r10, r8
    r10 = v2991;

    // 0x140bf4271: mov rcx, r10
    rcx = v3015;

    // 0x140bf4278: mov r11, r10
    r11 = v3015;

    // 0x140bf42ad: or rcx, r9
    rcx = v2971;

    // 0x140bf42bd: mov r9, r14
    r9 = v2995;

    // 0x140bf42c0: xor r9, r8
    r9 = v3118;

    // 0x140bf42c7: mov rcx, r9
    rcx = v3129;

    // 0x140bf42ce: mov r10, r9
    r10 = v3129;

    // 0x140bf430e: imul rdi, rcx
    rdi = v2943;

    // 0x140bf4351: add r13, rdx
    r13 = v3299;

    // 0x140bf4361: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140bf4391: mov rsi, r15
    rsi = v2807;

    // 0x140bf43a8: mov r10, rcx
    r10 = v3394;

    // 0x140bf43bd: mov rax, rcx
    rax = v3406;

    // 0x140bf43ca: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x140bf43e3: imul rdx, rdi
    rdx = t1;

    // 0x140bf43e7: add rax, rdx
    rax = t2;

    // 0x140bf43f1: mov rdi, r11
    rdi = v3263;

    // 0x140bf4400: add r10, rax
    r10 = t3;

    // 0x140bf4403: mov r15, r10
    r15 = v3504;

    // 0x140bf4413: mov rax, rdx
    rax = v3453;

    // 0x140bf441d: sub rax, rdx
    rax = t4;

    // 0x140bf4420: add r9, rcx
    r9 = v3516;

    // 0x140bf4423: add r9, rax
    r9 = t5;

    // 0x140bf443f: mov rax, rcx
    rax = v3551;

    // 0x140bf4445: mov rdi, rax
    rdi = v3568;

    // 0x140bf4456: add rdx, rcx
    rdx = v3577;

    // 0x140bf446c: add rbx, rdx
    rbx = v3581;

    // 0x140bf446f: mov rdx, rax
    rdx = v3568;

    // 0x140bf447d: mov rax, rbx
    rax = v3606;

    // 0x140bf449d: mov rcx, rbx
    rcx = v3606;

    // 0x140bf44b7: mov rcx, rbx
    rcx = v3606;

    // 0x140bf44d1: mov rcx, rbx
    rcx = v3606;

    // 0x140bf44e3: or rax, rcx
    rax = v3790;

    // 0x140bf44e6: mov rcx, rbx
    rcx = v3606;

    // 0x140bf4505: or rax, rcx
    rax = v3824;

    // 0x140bf4508: mov rcx, rdi
    rcx = v3573;

    // 0x140bf4527: mov r10, rbx
    r10 = v3606;

    // 0x140bf452f: or rax, rcx
    rax = v3867;

    // 0x140bf4532: mov r14, r10
    r14 = v3885;

    // 0x140bf4539: or r10, rax
    r10 = v3892;

    // 0x140bf4546: mov rax, r10
    rax = v3908;

    // 0x140bf4549: xor rax, rsi
    rax = v3915;

    // 0x140bf4550: mov rcx, rax
    rcx = v3926;

    // 0x140bf4557: mov rdx, rax
    rdx = v3926;

    // 0x140bf456b: add rcx, r9
    rcx = t6;

    // 0x140bf4586: mov r9, r10
    r9 = v3908;

    // 0x140bf4589: mov rsi, r10
    rsi = v3908;

    // 0x140bf458c: xor r9, rax
    r9 = v3987;

    // 0x140bf4593: mov rcx, r9
    rcx = v4000;

    // 0x140bf459a: mov r10, r9
    r10 = v4000;

    // 0x140bf45ab: mov rax, r10
    rax = v4036;

    // 0x140bf45bd: mov r15, r8
    r15 = v3265;

    // 0x140bf45ca: mov rcx, rbx
    rcx = v3606;

    // 0x140bf45d1: mov r10, rcx
    r10 = v4082;

    // 0x140bf45db: mov rcx, rdi
    rcx = v3573;

    // 0x140bf45de: mov r8, rdi
    r8 = v3573;

    // 0x140bf4602: mov rdi, rax
    rdi = v4040;

    // 0x140bf462e: mov rdx, rsi
    rdx = v3991;

    // 0x140bf4631: xor rdx, rax
    rdx = v4190;

    // 0x140bf4638: mov rcx, rdx
    rcx = v4212;

    // 0x140bf463f: mov r9, rdx
    r9 = v4212;

    // 0x140bf4649: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140bf4654: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140bf468d: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x140bf4699: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140bf46b7: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140bf46ee: mov r12, qword ptr [rbp - 0x28]
    r12 = v3351;

    // 0x140bf4726: mov rdx, rsi
    rdx = v3991;

    // 0x140bf4729: xor rdx, rax
    rdx = v4457;

    // 0x140bf4730: mov rcx, rdx
    rcx = v4468;

    // 0x140bf4737: mov rsi, rdx
    rsi = v4468;

    // 0x140bf475a: mov rax, qword ptr [rbp - 0x40]
    rax = v3489;

    // 0x140bf4781: mov rax, rbx
    rax = v3606;

    // 0x140bf47c3: mov r13, rdx
    r13 = v4673;

    // 0x140bf47c6: mov rax, r11
    rax = v4395;

    // 0x140bf47d2: mov rcx, r12
    rcx = v4691;

    // 0x140bf47e0: mov rax, rdi
    rax = v4712;

    // 0x140bf47e3: mov r10, rdi
    r10 = v4712;

    // 0x140bf47f1: or r13, rax
    r13 = v4729;

    // 0x140bf47f4: pshufd xmm0, xmm0, 0xee
    zmm0 = 0x0;

    // 0x140bf480a: mov rax, r15
    rax = v4768;

    // 0x140bf481a: mov rdi, r11
    rdi = v4395;

    // 0x140bf4821: mov rax, r15
    rax = v4768;

    // 0x140bf482c: mov r9, r12
    r9 = v4691;

    // 0x140bf4867: or r13, rcx
    r13 = v4909;

    // 0x140bf486e: mov rdx, r11
    rdx = v4395;

    // 0x140bf4875: mov rcx, r12
    rcx = v4691;

    // 0x140bf4881: mov rdx, rax
    rdx = v4969;

    // 0x140bf489c: or r13, rdx
    r13 = v4984;

    // 0x140bf489f: mov r8, r15
    r8 = v4768;

    // 0x140bf48a8: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v4382;

    // 0x140bf48af: mov rdi, rsi
    rdi = v5024;

    // 0x140bf48ba: mov r10, r12
    r10 = v4691;

    // 0x140bf48c1: mov r9, r15
    r9 = v4768;

    // 0x140bf48fd: or r13, rcx
    r13 = v5126;

    // 0x140bf4907: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4042;

    // 0x140bf490e: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3573;

    // 0x140bf4931: mov r10, rax
    r10 = v5194;

    // 0x140bf4945: or r13, r10
    r13 = v5198;

    // 0x140bf4958: mov r14, rdx
    r14 = v5155;

    // 0x140bf4995: or r13, rcx
    r13 = v5332;

    // 0x140bf4998: mov r10, r15
    r10 = v4768;

    // 0x140bf499f: mov rcx, rsi
    rcx = v5024;

    // 0x140bf49ad: mov r10, rax
    r10 = v5381;

    // 0x140bf49b0: mov r14, rax
    r14 = v5381;

    // 0x140bf49cb: or r13, r10
    r13 = v5398;

    // 0x140bf49d3: mov r10, r15
    r10 = v4768;

    // 0x140bf49da: mov r11, rsi
    r11 = v5024;

    // 0x140bf4a0f: mov rdx, r13
    rdx = v5414;

    // 0x140bf4a15: or rdx, rcx
    rdx = v5520;

    // 0x140bf4a22: mov r11, rdx
    r11 = v5538;

    // 0x140bf4a25: xor r11, r10
    r11 = v5545;

    // 0x140bf4a2c: mov rcx, r11
    rcx = v5556;

    // 0x140bf4a33: mov rax, r11
    rax = v5556;

    // 0x140bf4a40: mov r13, rax
    r13 = v5585;

    // 0x140bf4a4d: mov rax, rdx
    rax = v5538;

    // 0x140bf4a50: xor rax, r11
    rax = v5594;

    // 0x140bf4a57: mov rcx, rax
    rcx = v5605;

    // 0x140bf4a5e: mov r14, rax
    r14 = v5605;

    // 0x140bf4a9b: mov r10, rdx
    r10 = v5538;

    // 0x140bf4aa5: xor r10, rax
    r10 = v5684;

    // 0x140bf4aac: mov rcx, r10
    rcx = v5706;

    // 0x140bf4ab3: mov r11, r10
    r11 = v5706;

    // 0x140bf4af6: xor rdx, rax
    rdx = v5799;

    // 0x140bf4afd: mov rcx, rdx
    rcx = v5808;

    // 0x140bf4b04: mov r11, rdx
    r11 = v5808;

    // 0x140bf4b3d: mov rcx, rsi
    rcx = v5024;

    // 0x140bf4b44: mov rax, r15
    rax = v4768;

    // 0x140bf4b4d: mov r11, rcx
    r11 = v5914;

    // 0x140bf4b5b: mov r10, rsi
    r10 = v5024;

    // 0x140bf4b5e: mov r14, rsi
    r14 = v5024;

    // 0x140bf4b65: mov rcx, r15
    rcx = v4768;

    // 0x140bf4b90: mov rax, rsi
    rax = v5024;

    // 0x140bf4bb0: mov r11, rax
    r11 = v6091;

    // 0x140bf4bba: mov rax, rsi
    rax = v5024;

    // 0x140bf4c06: mov r8, qword ptr [rbp - 0x38]
    r8 = v4395;

    // 0x140bf4ced: mov rax, rsi
    rax = v5024;

    // 0x140bf4cf6: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4772;

    // 0x140bf4d00: mov rax, rdx
    rax = v6649;

    // 0x140bf4d0e: or r11, rax
    r11 = v6664;

    // 0x140bf4d14: mov rax, rsi
    rax = v6639;

    // 0x140bf4d1b: mov rsi, rax
    rsi = v6695;

    // 0x140bf4d1e: mov rax, r14
    rax = v5952;

    // 0x140bf4d53: or r11, rax
    r11 = v6777;

    // 0x140bf4d5f: mov rax, rcx
    rax = v6810;

    // 0x140bf4d62: mov r9, rcx
    r9 = v6810;

    // 0x140bf4d76: or r11, rax
    r11 = v6816;

    // 0x140bf4dc7: or r11, rax
    r11 = v6954;

    // 0x140bf4dca: mov rax, r12
    rax = v4691;

    // 0x140bf4dd1: mov rcx, r8
    rcx = v6236;

    // 0x140bf4ddd: mov rax, rdx
    rax = v7003;

    // 0x140bf4de0: mov rsi, rdx
    rsi = v7003;

    // 0x140bf4dfb: or r11, rax
    r11 = v7020;

    // 0x140bf4e03: mov rax, r12
    rax = v4691;

    // 0x140bf4e0a: mov rdx, r8
    rdx = v6236;

    // 0x140bf4e3f: or r11, rax
    r11 = v7142;

    // 0x140bf4e55: mov rax, rsi
    rax = v7193;

    // 0x140bf4e58: mov r9, rsi
    r9 = v7193;

    // 0x140bf4e73: or r11, rax
    r11 = v7210;

    // 0x140bf4ead: mov rdx, r11
    rdx = v7226;

    // 0x140bf4ebd: or rdx, rax
    rdx = v7339;

    // 0x140bf4eca: mov rax, rdx
    rax = v7357;

    // 0x140bf4ecd: mov r8, rdx
    r8 = v7357;

    // 0x140bf4ed0: xor rax, rdi
    rax = v7364;

    // 0x140bf4ed7: mov rcx, rax
    rcx = v7377;

    // 0x140bf4ede: mov rdx, rax
    rdx = v7377;

    // 0x140bf4ef5: mov rsi, r8
    rsi = v7368;

    // 0x140bf4ef8: mov r9, r8
    r9 = v7368;

    // 0x140bf4efb: xor rsi, rax
    rsi = v7413;

    // 0x140bf4f02: mov rcx, rsi
    rcx = v7426;

    // 0x140bf4f09: mov r8, rsi
    r8 = v7426;

    // 0x140bf4f43: mov rdx, r9
    rdx = v7417;

    // 0x140bf4f4d: xor rdx, rax
    rdx = v7503;

    // 0x140bf4f54: mov rcx, rdx
    rcx = v7525;

    // 0x140bf4f5b: mov rsi, rdx
    rsi = v7525;

    // 0x140bf4f96: mov rdx, r9
    rdx = v7417;

    // 0x140bf4f99: xor rdx, rax
    rdx = v7613;

    // 0x140bf4fa0: mov rcx, rdx
    rcx = v7624;

    // 0x140bf4fa7: mov rsi, rdx
    rsi = v7624;

    // 0x140bf4fdd: mov r10, qword ptr [rbp - 0x30]
    r10 = v3573;

    // 0x140bf501a: mov r8, qword ptr [rbp - 0x38]
    r8 = v4395;

    // 0x140bf5041: mov rax, r12
    rax = v4691;

    // 0x140bf5048: mov r9, r8
    r9 = v7839;

    // 0x140bf511d: mov rdi, r10
    rdi = v7708;

    // 0x140bf5176: mov rax, rcx
    rax = v8417;

    // 0x140bf5184: or r11, rax
    r11 = v8432;

    // 0x140bf51cb: or r11, rax
    r11 = v8557;

    // 0x140bf51dc: mov rax, rcx
    rax = v8590;

    // 0x140bf51f7: or r11, rax
    r11 = v8605;

    // 0x140bf5232: or r11, rax
    r11 = v8729;

    // 0x140bf5242: mov rcx, rsi
    rcx = v8762;

    // 0x140bf525d: or r11, rcx
    r11 = v8777;

    // 0x140bf529a: or r11, rax
    r11 = v8904;

    // 0x140bf529d: mov rcx, r12
    rcx = v4691;

    // 0x140bf52a4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4395;

    // 0x140bf52a8: mov rax, rdi
    rax = v8927;

    // 0x140bf52b4: mov rcx, rdx
    rcx = v8946;

    // 0x140bf52b7: mov rsi, rdx
    rsi = v8946;

    // 0x140bf52d2: or r11, rcx
    r11 = v8963;

    // 0x140bf52dd: mov rcx, rdi
    rcx = v8927;

    // 0x140bf5317: or r11, rax
    r11 = v9092;

    // 0x140bf5324: mov rdx, r11
    rdx = v9099;

    // 0x140bf5327: xor rdx, rax
    rdx = v9106;

    // 0x140bf532e: mov rcx, rdx
    rcx = v9117;

    // 0x140bf5335: mov r9, rdx
    r9 = v9117;

    // 0x140bf5349: mov rdi, r11
    rdi = v9099;

    // 0x140bf534c: xor rdi, rsi
    rdi = v9146;

    // 0x140bf5353: mov rcx, rdi
    rcx = v9157;

    // 0x140bf535a: mov r8, rdi
    r8 = v9157;

    // 0x140bf5399: mov rdx, r11
    rdx = v9099;

    // 0x140bf539c: xor rdx, rax
    rdx = v9243;

    // 0x140bf53a3: mov rcx, rdx
    rcx = v9254;

    // 0x140bf53aa: mov rsi, rdx
    rsi = v9254;

    // 0x140bf53e9: mov rdx, r11
    rdx = v9099;

    // 0x140bf53ec: xor rdx, rax
    rdx = v9340;

    // 0x140bf53f3: mov rcx, rdx
    rcx = v9351;

    // 0x140bf53fa: mov rsi, rdx
    rsi = v9351;

    // 0x140bf5435: mov rdx, qword ptr [rbp - 8]
    rdx = v4319;

    // 0x140bf5440: sub rdx, rcx
    rdx = t7;

    // 0x140bf5458: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3957;

    // 0x140bf545f: imul rcx, rax
    rcx = v9486;

    // 0x140bf5463: imul rdx, rax
    rdx = v9448;

    // 0x140bf5467: mov rdi, rdx
    rdi = v9492;

    // 0x140bf546a: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4061;

    // 0x140bf5471: add rcx, r8
    rcx = t8;

    // 0x140bf5474: mov r14, rcx
    r14 = v9500;

    // 0x140bf5481: mov rdx, qword ptr [rbp - 0x108]
    rdx = v2894;

    // 0x140bf5488: xor rdx, rax
    rdx = v9510;

    // 0x140bf548f: mov rcx, rdx
    rcx = v9521;

    // 0x140bf5496: mov rsi, rdx
    rsi = v9521;

    // 0x140bf54a0: add rdi, r8
    rdi = t9;

    // 0x140bf54a3: mov r15, rdi
    r15 = v9550;

    // 0x140bf54b1: mov r10, rsi
    r10 = v9571;

    // 0x140bf54c5: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2794;

    // 0x140bf54cc: mov rdx, r9
    rdx = v9593;

    // 0x140bf54cf: xor rdx, rax
    rdx = v9591;

    // 0x140bf54d6: mov rcx, rdx
    rcx = v9604;

    // 0x140bf54dd: mov r8, rdx
    r8 = v9604;

    // 0x140bf54f1: mov rdi, r9
    rdi = v9593;

    // 0x140bf54f4: mov rbx, r9
    rbx = v9593;

    // 0x140bf54f7: xor rdi, rsi
    rdi = v9633;

    // 0x140bf54fe: mov rcx, rdi
    rcx = v9646;

    // 0x140bf5505: mov r9, rdi
    r9 = v9646;

    // 0x140bf5537: mov r9, rbx
    r9 = v9637;

    // 0x140bf553a: mov rsi, rbx
    rsi = v9637;

    // 0x140bf553d: xor rsi, rax
    rsi = v9713;

    // 0x140bf5544: mov rcx, rsi
    rcx = v9726;

    // 0x140bf554b: mov rdi, rsi
    rdi = v9726;

    // 0x140bf556c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3263;

    // 0x140bf5593: imul rax, qword ptr [rbp - 0x180]
    rax = v9816;

    // 0x140bf55ae: mov rdi, r9
    rdi = v9715;

    // 0x140bf55b1: mov r10, r9
    r10 = v9715;

    // 0x140bf55b4: xor rdi, rdx
    rdi = v9844;

    // 0x140bf55bb: mov rcx, rdi
    rcx = v9857;

    // 0x140bf55c2: mov r9, rdi
    r9 = v9857;

    // 0x140bf55ed: mov r9, rcx
    r9 = v9918;

    // 0x140bf5601: mov rsi, r10
    rsi = v9848;

    // 0x140bf5604: xor rsi, rdx
    rsi = v9938;

    // 0x140bf560b: mov rcx, rsi
    rcx = v9949;

    // 0x140bf5612: mov rdi, rsi
    rdi = v9949;

    // 0x140bf563a: add rcx, rax
    rcx = v9824;

    // 0x140bf563d: mov r10, rcx
    r10 = v10018;

    // 0x140bf564e: mov r8, qword ptr [rbp - 0x208]
    r8 = v3453;

    // 0x140bf5655: mov rdx, r8
    rdx = v10041;

    // 0x140bf5658: xor rdx, rax
    rdx = t10;

    // 0x140bf565b: imul rdx, rax
    rdx = t11;

    // 0x140bf565f: mov rcx, rdx
    rcx = v10052;

    // 0x140bf5662: shr rcx, 0x3c
    rcx = t12;

    // 0x140bf5666: mov r13, rdx
    r13 = v10052;

    // 0x140bf5669: shr r13, 0x20
    r13 = t13;

    // 0x140bf566d: shr r13, cl
    r13 = t14;

    // 0x140bf567a: mov rdi, r8
    rdi = v10041;

    // 0x140bf567d: mov r9, r8
    r9 = v10041;

    // 0x140bf5680: xor rdi, rsi
    rdi = t15;

    // 0x140bf5683: imul rdi, rsi
    rdi = t16;

    // 0x140bf5687: mov rcx, rdi
    rcx = v10094;

    // 0x140bf568a: shr rcx, 0x3c
    rcx = t17;

    // 0x140bf568e: mov r8, rdi
    r8 = v10094;

    // 0x140bf5691: shr r8, 0x20
    r8 = t18;

    // 0x140bf5695: shr r8, cl
    r8 = t19;

    // 0x140bf5698: xor r13, rdx
    r13 = t20;

    // 0x140bf569b: imul r13, rax
    r13 = t21;

    // 0x140bf569f: xor r8, rdi
    r8 = t22;

    // 0x140bf56a2: imul r8, rsi
    r8 = t23;

    // 0x140bf56a6: mov rax, qword ptr [rbp - 0xa8]
    rax = v2807;

    // 0x140bf56cb: xor r8, r13
    r8 = t24;

    // 0x140bf56e9: mov r10, r9
    r10 = v10085;

    // 0x140bf56ec: mov rdx, r9
    rdx = v10085;

    // 0x140bf56ef: xor rdx, rax
    rdx = t25;

    // 0x140bf56f2: imul rdx, rax
    rdx = t26;

    // 0x140bf56f6: mov rcx, rdx
    rcx = v10224;

    // 0x140bf56f9: shr rcx, 0x3c
    rcx = t27;

    // 0x140bf56fd: mov rsi, rdx
    rsi = v10224;

    // 0x140bf5700: shr rsi, 0x20
    rsi = t28;

    // 0x140bf5704: shr rsi, cl
    rsi = t29;

    // 0x140bf5707: xor rsi, rdx
    rsi = t30;

    // 0x140bf570a: imul rsi, rax
    rsi = t31;

    // 0x140bf570e: xor rsi, r13
    rsi = t32;

    // 0x140bf5728: mov rdx, r9
    rdx = v10085;

    // 0x140bf5732: xor rdx, rax
    rdx = t33;

    // 0x140bf5735: imul rdx, rax
    rdx = t34;

    // 0x140bf5739: mov rcx, rdx
    rcx = v10296;

    // 0x140bf573c: shr rcx, 0x3c
    rcx = t35;

    // 0x140bf5740: mov rsi, rdx
    rsi = v10296;

    // 0x140bf5743: shr rsi, 0x20
    rsi = t36;

    // 0x140bf5747: shr rsi, cl
    rsi = t37;

    // 0x140bf574a: xor rsi, rdx
    rsi = t38;

    // 0x140bf574d: imul rsi, rax
    rsi = t39;

    // 0x140bf5751: xor rsi, r13
    rsi = t40;

    // 0x140bf576b: sete r12b
    r12 = t41;

    // 0x140bf5773: xor r10, rax
    r10 = t42;

    // 0x140bf5776: imul r10, rax
    r10 = t43;

    // 0x140bf577a: mov rcx, r10
    rcx = v10368;

    // 0x140bf577d: shr rcx, 0x3c
    rcx = t44;

    // 0x140bf5781: mov r14, r10
    r14 = v10368;

    // 0x140bf5784: shr r14, 0x20
    r14 = t45;

    // 0x140bf5788: shr r14, cl
    r14 = t46;

    // 0x140bf5795: mov rsi, qword ptr [rbp - 8]
    rsi = v4319;

    // 0x140bf5799: mov r15, rsi
    r15 = v10399;

    // 0x140bf579c: xor r15, rcx
    r15 = t47;

    // 0x140bf579f: imul r15, rcx
    r15 = t48;

    // 0x140bf57a3: mov rcx, r15
    rcx = v10410;

    // 0x140bf57a6: shr rcx, 0x3c
    rcx = t49;

    // 0x140bf57aa: mov rbx, r15
    rbx = v10410;

    // 0x140bf57ad: shr rbx, 0x20
    rbx = t50;

    // 0x140bf57b1: shr rbx, cl
    rbx = t51;

    // 0x140bf57be: mov r9, rsi
    r9 = v10399;

    // 0x140bf57c1: xor r9, rcx
    r9 = t52;

    // 0x140bf57c4: imul r9, rcx
    r9 = t53;

    // 0x140bf57c8: mov rcx, r9
    rcx = v10450;

    // 0x140bf57cb: shr rcx, 0x3c
    rcx = t54;

    // 0x140bf57cf: mov rdi, r9
    rdi = v10450;

    // 0x140bf57d2: shr rdi, 0x20
    rdi = t55;

    // 0x140bf57d6: shr rdi, cl
    rdi = t56;

    // 0x140bf57e3: mov r8, rsi
    r8 = v10399;

    // 0x140bf57e6: xor r8, rcx
    r8 = t57;

    // 0x140bf57e9: imul r8, rcx
    r8 = t58;

    // 0x140bf57ed: mov rcx, r8
    rcx = v10490;

    // 0x140bf57f0: shr rcx, 0x3c
    rcx = t59;

    // 0x140bf57f4: mov rdx, r8
    rdx = v10490;

    // 0x140bf57f7: shr rdx, 0x20
    rdx = t60;

    // 0x140bf57fb: shr rdx, cl
    rdx = t61;

    // 0x140bf5808: xor rsi, rax
    rsi = t62;

    // 0x140bf580b: imul rsi, rax
    rsi = t63;

    // 0x140bf580f: mov rcx, rsi
    rcx = v10528;

    // 0x140bf5812: shr rcx, 0x3c
    rcx = t64;

    // 0x140bf5816: mov rax, rsi
    rax = v10528;

    // 0x140bf5819: shr rax, 0x20
    rax = t65;

    // 0x140bf581d: shr rax, cl
    rax = t66;

    // 0x140bf5820: mov cl, byte ptr [rbp - 0xb8]
    rcx = t67;

    // 0x140bf5826: and cl, byte ptr [rbp - 0x68]
    rcx = t68;

    // 0x140bf5829: and cl, r12b
    rcx = t69;

    // 0x140bf582c: movzx ecx, cl
    rcx = t70;

    // 0x140bf5833: xor r14, r10
    r14 = t71;

    // 0x140bf5840: imul r14, rcx
    r14 = t72;

    // 0x140bf5844: xor r14, r13
    r14 = t73;

    // 0x140bf584e: mov r10, qword ptr [rbp - 0x20]
    r10 = v10175;

    // 0x140bf5852: add r10, qword ptr [rbp - 0x30]
    r10 = v10018;

    // 0x140bf585a: sub r14, r10
    r14 = t74;

    // 0x140bf5867: add r12, r14
    r12 = t75;

    // 0x140bf586a: xor rbx, r15
    rbx = t76;

    // 0x140bf5877: imul rbx, rcx
    rbx = t77;

    // 0x140bf587b: xor rdi, r9
    rdi = t78;

    // 0x140bf5888: imul rdi, rcx
    rdi = t79;

    // 0x140bf588c: xor rdi, rbx
    rdi = t80;

    // 0x140bf5899: xor rcx, rdi
    rcx = t81;

    // 0x140bf58a3: xor rdx, r8
    rdx = t82;

    // 0x140bf58b0: imul rdx, rdi
    rdx = t83;

    // 0x140bf58b4: xor rdx, rbx
    rdx = t84;

    // 0x140bf58c1: xor rdi, rdx
    rdi = t85;

    // 0x140bf58cb: xor rax, rsi
    rax = t86;

    // 0x140bf58d8: imul rax, rdx
    rax = t87;

    // 0x140bf58dc: xor rax, rbx
    rax = t88;

    // 0x140bf58e9: xor rdx, rax
    rdx = t89;

    // 0x140bf58f3: mov rax, qword ptr [rbp - 0x38]
    rax = v10575;

    // 0x140bf5902: mov rax, rdi
    rax = v10733;

    // 0x140bf5905: or rax, rcx
    rax = t90;

    // 0x140bf590a: or rax, rdx
    rax = t91;

    // 0x140bf590d: sete cl
    rcx = t92;

    // 0x140bf591e: mov rdx, qword ptr [rbp - 8]
    rdx = v4319;

    // 0x140bf5922: xor rdx, rax
    rdx = t93;

    // 0x140bf5925: imul rdx, rax
    rdx = t94;

    // 0x140bf5929: mov rcx, rdx
    rcx = v10862;

    // 0x140bf592c: shr rcx, 0x3c
    rcx = t95;

    // 0x140bf5930: mov r13, rdx
    r13 = v10862;

    // 0x140bf5933: mov rax, rdx
    rax = v10862;

    // 0x140bf5936: shr r13, 0x20
    r13 = t96;

    // 0x140bf593a: shr r13, cl
    r13 = t97;

    // 0x140bf5947: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3991;

    // 0x140bf594b: xor rdx, rcx
    rdx = v10893;

    // 0x140bf5956: mov rcx, rdx
    rcx = v10904;

    // 0x140bf5961: shr rdx, cl
    rdx = v10928;

    // 0x140bf596e: mov r14, qword ptr [rbp - 0x170]
    r14 = v5538;

    // 0x140bf5975: xor r14, rcx
    r14 = v10942;

    // 0x140bf597c: mov rcx, r14
    rcx = v10953;

    // 0x140bf5983: mov r15, r14
    r15 = v10953;

    // 0x140bf5997: mov rsi, qword ptr [rbp - 0x278]
    rsi = v7417;

    // 0x140bf599e: xor rsi, r8
    rsi = v10982;

    // 0x140bf59a5: mov rcx, rsi
    rcx = v10993;

    // 0x140bf59ac: mov rdi, rsi
    rdi = v10993;

    // 0x140bf59c0: xor r11, r9
    r11 = v11022;

    // 0x140bf59c7: mov rcx, r11
    rcx = v11031;

    // 0x140bf59ce: mov r10, r11
    r10 = v11031;

    // 0x140bf59d8: xor r13, rax
    r13 = t98;

    // 0x140bf59e5: imul r13, rax
    r13 = t99;

    // 0x140bf59e9: xor r13, rbx
    r13 = t100;

    // 0x140bf59f3: add r12, qword ptr [rbp - 0x20]
    r12 = v10621;

    // 0x140bf59f7: mov rax, r13
    rax = v11073;

    // 0x140bf59fa: sub rax, r12
    rax = t101;

    // 0x140bf5a07: add rcx, rax
    rcx = t102;

    // 0x140bf5a23: mov rax, rdx
    rax = v11132;

    // 0x140bf5a6d: mov r14, qword ptr [rbp - 0x30]
    r14 = v10838;

    // 0x140bf5a71: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3263;

    // 0x140bf5a80: add rcx, r12
    rcx = v11091;

    // 0x140bf5a86: mov rdx, rcx
    rdx = v11258;

    // 0x140bf5ac1: add rdx, rcx
    rdx = v11342;

    // 0x140bf5acb: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4358;

    // 0x140bf5ad2: mov eax, r10d
    rax = t103;

    // 0x140bf5ad5: and eax, 0x6bd332d
    rax = t104;

    // 0x140bf5ada: add eax, eax
    rax = t105;

    // 0x140bf5ae1: lea ebx, [r10 + rsi]
    rbx = t106;

    // 0x140bf5aea: and ebx, ecx
    rbx = t107;

    // 0x140bf5aec: neg eax
    rax = t108;

    // 0x140bf5aee: add eax, r10d
    rax = t109;

    // 0x140bf5af1: add eax, 0x16bd332d
    rax = t110;

    // 0x140bf5af6: and eax, ecx
    rax = t111;

    // 0x140bf5afe: mov rdx, r10
    rdx = v11369;

    // 0x140bf5b01: shr rdx, 0x1d
    rdx = t112;

    // 0x140bf5b05: mov rcx, r10
    rcx = v11369;

    // 0x140bf5b08: shr rcx, 0x1c
    rcx = t113;

    // 0x140bf5b0c: and ecx, 0x1ab3efe7
    rcx = t114;

    // 0x140bf5b16: setb dil
    rdi = t115;

    // 0x140bf5b1e: seta sil
    rsi = t116;

    // 0x140bf5b22: add edx, edi
    rdx = t117;

    // 0x140bf5b2a: lea r8d, [rdx + r9]
    r8 = t118;

    // 0x140bf5b2e: mov ebx, r8d
    rbx = t118;

    // 0x140bf5b31: and ebx, r11d
    rbx = t119;

    // 0x140bf5b34: sub r8d, ecx
    r8 = t120;

    // 0x140bf5b37: sub r8d, esi
    r8 = t121;

    // 0x140bf5b3a: and r11d, r8d
    r11 = t122;

    // 0x140bf5b3d: shl r8, 0x1d
    r8 = t123;

    // 0x140bf5b41: or rax, r8
    rax = t124;

    // 0x140bf5b44: mov r8, r10
    r8 = v11369;

    // 0x140bf5b47: shr r8, 0x3a
    r8 = t125;

    // 0x140bf5b4b: shr r10, 0x39
    r10 = t126;

    // 0x140bf5b4f: and r10b, 0x1d
    r10 = t127;

    // 0x140bf5b59: sete dl
    rdx = t128;

    // 0x140bf5b5c: and dil, dl
    rdi = t129;

    // 0x140bf5b62: setb dl
    rdx = t130;

    // 0x140bf5b65: or dl, dil
    rdx = t131;

    // 0x140bf5b68: add ecx, esi
    rcx = t132;

    // 0x140bf5b6a: neg ecx
    rcx = t133;

    // 0x140bf5b72: sete cl
    rcx = t134;

    // 0x140bf5b75: and sil, cl
    rsi = t135;

    // 0x140bf5b7b: seta cl
    rcx = t136;

    // 0x140bf5b7e: or cl, sil
    rcx = t137;

    // 0x140bf5b81: add cl, r10b
    rcx = t138;

    // 0x140bf5b84: add dl, r8b
    rdx = t139;

    // 0x140bf5b87: sub dl, cl
    rdx = t140;

    // 0x140bf5b89: mov rcx, qword ptr [rbp - 0x110]
    rcx = v6941;

    // 0x140bf5b99: mov rdi, qword ptr [rbp - 0x280]
    rdi = v8220;

    // 0x140bf5bcf: mov r8, rdi
    r8 = v11771;

    // 0x140bf5bd2: xor r8, rcx
    r8 = v11778;

    // 0x140bf5bd9: mov rcx, r8
    rcx = v11789;

    // 0x140bf5be0: mov rsi, r8
    rsi = v11789;

    // 0x140bf5bf4: mov r10, rdi
    r10 = v11771;

    // 0x140bf5bf7: xor r10, rcx
    r10 = v11818;

    // 0x140bf5bfe: mov rcx, r10
    rcx = v11829;

    // 0x140bf5c05: mov r11, r10
    r11 = v11829;

    // 0x140bf5c19: mov r14, rdi
    r14 = v11771;

    // 0x140bf5c1c: xor r14, rcx
    r14 = v11858;

    // 0x140bf5c23: mov rcx, r14
    rcx = v11869;

    // 0x140bf5c2a: mov r15, r14
    r15 = v11869;

    // 0x140bf5c3e: xor rdi, r12
    rdi = v11898;

    // 0x140bf5c45: mov rcx, rdi
    rcx = v11907;

    // 0x140bf5c4c: mov r13, rdi
    r13 = v11907;

    // 0x140bf5c56: add dl, 0xe
    rdx = t141;

    // 0x140bf5c59: movzx ecx, dl
    rcx = t142;

    // 0x140bf5c66: and rdx, rax
    rdx = t143;

    // 0x140bf5c69: shl rcx, 0x3a
    rcx = t144;

    // 0x140bf5c6d: or rdx, rcx
    rdx = t145;

    // 0x140bf5c7a: mov r9, qword ptr [rbp - 0x58]
    r9 = v4254;

    // 0x140bf5c7e: mov rbx, r9
    rbx = v11973;

    // 0x140bf5c81: imul rbx, rcx
    rbx = t146;

    // 0x140bf5c85: sub rbx, rdx
    rbx = t147;

    // 0x140bf5c88: imul rbx, qword ptr [rbp - 0x180]
    rbx = v11981;

    // 0x140bf5c90: add rbx, rdx
    rbx = t148;

    // 0x140bf5ce6: or rcx, rax
    rcx = v12036;

    // 0x140bf5d00: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v9918;

    // 0x140bf5d07: or rdx, qword ptr [rbp - 0xa8]
    rdx = v10147;

    // 0x140bf5d15: mov rsi, r9
    rsi = v11973;

    // 0x140bf5d18: sub rsi, rbx
    rsi = t149;

    // 0x140bf5d2a: add rbx, rsi
    rbx = v11993;

    // 0x140bf5d34: or rax, rcx
    rax = v12072;

    // 0x140bf5d3b: mov rdx, qword ptr [rbp - 0x288]
    rdx = v8056;

    // 0x140bf5d70: mov rdi, rdx
    rdi = v12236;

    // 0x140bf5d73: xor rdi, r12
    rdi = v12243;

    // 0x140bf5d7a: mov rcx, rdi
    rcx = v12254;

    // 0x140bf5d81: mov r8, rdi
    r8 = v12254;

    // 0x140bf5d95: mov r11, rdx
    r11 = v12236;

    // 0x140bf5d98: xor r11, r10
    r11 = v12283;

    // 0x140bf5d9f: mov rcx, r11
    rcx = v12294;

    // 0x140bf5da6: mov r9, r11
    r9 = v12294;

    // 0x140bf5db0: mov rax, rdx
    rax = v12236;

    // 0x140bf5dbd: xor rax, rsi
    rax = v12325;

    // 0x140bf5dc4: mov rcx, rax
    rcx = v12334;

    // 0x140bf5dcb: mov rbx, rax
    rbx = v12334;

    // 0x140bf5ddf: xor rdx, r14
    rdx = v12363;

    // 0x140bf5de6: mov rcx, rdx
    rcx = v12372;

    // 0x140bf5ded: mov r15, rdx
    r15 = v12372;

    // 0x140bf5e2c: or rax, rcx
    rax = v12432;

    // 0x140bf5e46: or rcx, rax
    rcx = v12466;

    // 0x140bf5e5b: mov rcx, qword ptr [rbp - 0x290]
    rcx = v8417;

    // 0x140bf5e71: mov rax, qword ptr [rbp - 0xe8]
    rax = v8544;

    // 0x140bf5e91: mov r8, rcx
    r8 = v12580;

    // 0x140bf5e94: mov r13, rcx
    r13 = v12580;

    // 0x140bf5e97: xor r8, rdi
    r8 = v12587;

    // 0x140bf5e9e: mov rcx, r8
    rcx = v12600;

    // 0x140bf5ea5: mov r9, r8
    r9 = v12600;

    // 0x140bf5eb9: mov rbx, r13
    rbx = v12591;

    // 0x140bf5ebc: xor rbx, r11
    rbx = v12629;

    // 0x140bf5ec3: mov rcx, rbx
    rcx = v12640;

    // 0x140bf5eca: mov r10, rbx
    r10 = v12640;

    // 0x140bf5ede: mov r15, r13
    r15 = v12591;

    // 0x140bf5ee1: xor r15, r14
    r15 = v12669;

    // 0x140bf5ee8: mov rcx, r15
    rcx = v12680;

    // 0x140bf5eef: mov rax, r15
    rax = v12680;

    // 0x140bf5f08: xor r13, rsi
    r13 = v12725;

    // 0x140bf5f0f: mov rcx, r13
    rcx = v12734;

    // 0x140bf5f16: mov r12, r13
    r12 = v12734;

    // 0x140bf5f55: or rdi, rcx
    rdi = v12794;

    // 0x140bf5f6f: or rax, rdi
    rax = v12828;

    // 0x140bf5f76: mov rax, qword ptr [rbp - 0x2b8]
    rax = v5319;

    // 0x140bf5f90: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v7877;

    // 0x140bf5fb7: mov r8, rsi
    r8 = v12929;

    // 0x140bf5fba: xor r8, rdi
    r8 = v12936;

    // 0x140bf5fc1: mov rcx, r8
    rcx = v12947;

    // 0x140bf5fc8: mov r9, r8
    r9 = v12947;

    // 0x140bf5fdc: mov rbx, rsi
    rbx = v12929;

    // 0x140bf5fdf: xor rbx, r11
    rbx = v12976;

    // 0x140bf5fe6: mov rcx, rbx
    rcx = v12987;

    // 0x140bf5fed: mov r10, rbx
    r10 = v12987;

    // 0x140bf6001: mov r15, rsi
    r15 = v12929;

    // 0x140bf6004: xor r15, r14
    r15 = v13016;

    // 0x140bf600b: mov rcx, r15
    rcx = v13027;

    // 0x140bf6012: mov rax, r15
    rax = v13027;

    // 0x140bf602d: xor rsi, r13
    rsi = v13070;

    // 0x140bf6034: mov rcx, rsi
    rcx = v13079;

    // 0x140bf603b: mov rdx, rsi
    rdx = v13079;

    // 0x140bf607a: or rdi, rcx
    rdi = v13139;

    // 0x140bf6094: or rax, rdi
    rax = v13173;

    // 0x140bf609b: mov rdx, qword ptr [rbp - 0x298]
    rdx = v8946;

    // 0x140bf60ab: mov rax, qword ptr [rbp - 0xc0]
    rax = v9079;

    // 0x140bf60cf: mov r8, rdx
    r8 = v13260;

    // 0x140bf60d2: xor r8, r13
    r8 = v13267;

    // 0x140bf60d9: mov rcx, r8
    rcx = v13278;

    // 0x140bf60e0: mov r9, r8
    r9 = v13278;

    // 0x140bf60f4: mov rbx, rdx
    rbx = v13260;

    // 0x140bf60f7: xor rbx, rdi
    rbx = v13307;

    // 0x140bf60fe: mov rcx, rbx
    rcx = v13318;

    // 0x140bf6105: mov r10, rbx
    r10 = v13318;

    // 0x140bf610c: shr r10, cl
    r10 = v13333;

    // 0x140bf6119: mov r15, rdx
    r15 = v13260;

    // 0x140bf611c: xor r15, r14
    r15 = v13347;

    // 0x140bf6123: mov rcx, r15
    rcx = v13358;

    // 0x140bf612a: mov rax, r15
    rax = v13358;

    // 0x140bf6145: xor rdx, rsi
    rdx = v13401;

    // 0x140bf614c: mov rcx, rdx
    rcx = v13410;

    // 0x140bf6153: mov r12, rdx
    r12 = v13410;

    // 0x140bf6192: or rdi, rcx
    rdi = v13470;

    // 0x140bf61ac: or rax, rdi
    rax = v13504;

    // 0x140bf61b3: mov rdx, qword ptr [rbp - 0x2d0]
    rdx = v4712;

    // 0x140bf61c3: mov rax, qword ptr [rbp - 0x88]
    rax = v4896;

    // 0x140bf61e7: mov r8, rdx
    r8 = v13591;

    // 0x140bf61ea: xor r8, r13
    r8 = v13598;

    // 0x140bf61f1: mov rcx, r8
    rcx = v13609;

    // 0x140bf61f8: mov r9, r8
    r9 = v13609;

    // 0x140bf620c: mov rbx, rdx
    rbx = v13591;

    // 0x140bf620f: xor rbx, rdi
    rbx = v13638;

    // 0x140bf6216: mov rcx, rbx
    rcx = v13649;

    // 0x140bf621d: mov r10, rbx
    r10 = v13649;

    // 0x140bf6231: mov r15, rdx
    r15 = v13591;

    // 0x140bf6234: xor r15, r14
    r15 = v13678;

    // 0x140bf623b: mov rcx, r15
    rcx = v13689;

    // 0x140bf6242: mov rax, r15
    rax = v13689;

    // 0x140bf6249: shr rax, cl
    rax = v13704;

    // 0x140bf625d: xor rdx, r11
    rdx = v13732;

    // 0x140bf6264: mov rcx, rdx
    rcx = v13741;

    // 0x140bf626b: mov r12, rdx
    r12 = v13741;

    // 0x140bf62aa: or rdi, rcx
    rdi = v13801;

    // 0x140bf62c4: or rax, rdi
    rax = v13835;

    // 0x140bf62cb: mov rcx, qword ptr [rbp - 0x2a8]
    rcx = v7003;

    // 0x140bf62d5: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4117;

    // 0x140bf62e5: mov rax, qword ptr [rbp - 0x1e8]
    rax = v7129;

    // 0x140bf6309: mov r8, rdi
    r8 = v13934;

    // 0x140bf630c: xor r8, r13
    r8 = v13941;

    // 0x140bf6313: mov rcx, r8
    rcx = v13952;

    // 0x140bf631a: mov r9, r8
    r9 = v13952;

    // 0x140bf632e: mov rbx, rdi
    rbx = v13934;

    // 0x140bf6331: xor rbx, r11
    rbx = v13981;

    // 0x140bf6338: mov rcx, rbx
    rcx = v13992;

    // 0x140bf633f: mov r10, rbx
    r10 = v13992;

    // 0x140bf6353: mov r15, rdi
    r15 = v13934;

    // 0x140bf6356: xor r15, r14
    r15 = v14021;

    // 0x140bf635d: mov rcx, r15
    rcx = v14032;

    // 0x140bf6364: mov rax, r15
    rax = v14032;

    // 0x140bf6378: xor rdi, r12
    rdi = v14061;

    // 0x140bf637f: mov rcx, rdi
    rcx = v14070;

    // 0x140bf6386: mov rdx, rdi
    rdx = v14070;

    // 0x140bf63d1: or rsi, rcx
    rsi = v14150;

    // 0x140bf63eb: or rax, rsi
    rax = v14184;

    // 0x140bf63f2: mov rcx, qword ptr [rbp - 0x2d8]
    rcx = v4969;

    // 0x140bf63fc: mov rax, qword ptr [rbp - 0x218]
    rax = v3849;

    // 0x140bf6407: mov rax, qword ptr [rbp - 0x90]
    rax = v5113;

    // 0x140bf642e: mov r10, r8
    r10 = v14267;

    // 0x140bf6431: xor r10, r9
    r10 = v14274;

    // 0x140bf6438: mov rcx, r10
    rcx = v14285;

    // 0x140bf643f: mov rdi, r10
    rdi = v14285;

    // 0x140bf6453: mov rbx, r8
    rbx = v14267;

    // 0x140bf6456: xor rbx, r11
    rbx = v14314;

    // 0x140bf645d: mov rcx, rbx
    rcx = v14325;

    // 0x140bf6464: mov r14, rbx
    r14 = v14325;

    // 0x140bf6478: mov rax, r8
    rax = v14267;

    // 0x140bf647b: xor rax, r15
    rax = v14354;

    // 0x140bf6482: mov rcx, rax
    rcx = v14365;

    // 0x140bf6489: mov r12, rax
    r12 = v14365;

    // 0x140bf649d: xor r8, rdx
    r8 = v14394;

    // 0x140bf64a4: mov rcx, r8
    rcx = v14403;

    // 0x140bf64ab: mov r13, r8
    r13 = v14403;

    // 0x140bf64ea: or rax, rcx
    rax = v14463;

    // 0x140bf650f: or rcx, rax
    rcx = v14497;

    // 0x140bf651f: mov r10, qword ptr [rbp - 0x210]
    r10 = v3606;

    // 0x140bf6554: mov rdx, r10
    rdx = v14605;

    // 0x140bf6557: xor rdx, rdi
    rdx = v14612;

    // 0x140bf655e: mov rcx, rdx
    rcx = v14623;

    // 0x140bf6565: mov r11, rdx
    r11 = v14623;

    // 0x140bf6579: mov r15, r10
    r15 = v14605;

    // 0x140bf657c: xor r15, r14
    r15 = v14652;

    // 0x140bf6583: mov rcx, r15
    rcx = v14663;

    // 0x140bf658a: mov rbx, r15
    rbx = v14663;

    // 0x140bf659e: mov rax, r10
    rax = v14605;

    // 0x140bf65a1: xor rax, r12
    rax = v14692;

    // 0x140bf65a8: mov rcx, rax
    rcx = v14703;

    // 0x140bf65af: mov r13, rax
    r13 = v14703;

    // 0x140bf65c3: xor r10, rsi
    r10 = v14732;

    // 0x140bf65ca: mov rcx, r10
    rcx = v14741;

    // 0x140bf65d1: mov r9, r10
    r9 = v14741;

    // 0x140bf661f: or rax, rcx
    rax = v14822;

    // 0x140bf663c: or rcx, rax
    rcx = v14856;

    // 0x140bf6643: mov rax, qword ptr [rbp - 0x2c8]
    rax = v7193;

    // 0x140bf664d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3806;

    // 0x140bf665d: mov rax, qword ptr [rbp - 0xc8]
    rax = v7326;

    // 0x140bf6681: mov r11, rsi
    r11 = v14960;

    // 0x140bf6684: xor r11, rax
    r11 = v14967;

    // 0x140bf668b: mov rcx, r11
    rcx = v14978;

    // 0x140bf6692: mov r10, r11
    r10 = v14978;

    // 0x140bf66a6: mov r14, rsi
    r14 = v14960;

    // 0x140bf66a9: xor r14, rbx
    r14 = v15007;

    // 0x140bf66b0: mov rcx, r14
    rcx = v15018;

    // 0x140bf66b7: mov r15, r14
    r15 = v15018;

    // 0x140bf66cb: mov r13, rsi
    r13 = v14960;

    // 0x140bf66ce: xor r13, r12
    r13 = v15047;

    // 0x140bf66d5: mov rcx, r13
    rcx = v15058;

    // 0x140bf66dc: mov rax, r13
    rax = v15058;

    // 0x140bf66f4: xor rsi, r8
    rsi = v15089;

    // 0x140bf66fb: mov rcx, rsi
    rcx = v15098;

    // 0x140bf6702: mov rdx, rsi
    rdx = v15098;

    // 0x140bf6755: or rdi, rcx
    rdi = v15181;

    // 0x140bf6772: or rax, rdi
    rax = v15215;

    // 0x140bf6779: mov rax, qword ptr [rbp - 0x2b0]
    rax = v8590;

    // 0x140bf6783: mov rsi, qword ptr [rbp - 0x220]
    rsi = v4578;

    // 0x140bf6793: mov rax, qword ptr [rbp - 0x70]
    rax = v8716;

    // 0x140bf67b4: mov r10, rsi
    r10 = v15319;

    // 0x140bf67b7: xor r10, r9
    r10 = v15326;

    // 0x140bf67be: mov rcx, r10
    rcx = v15337;

    // 0x140bf67c5: mov rdi, r10
    rdi = v15337;

    // 0x140bf67d9: mov rbx, rsi
    rbx = v15319;

    // 0x140bf67dc: xor rbx, r11
    rbx = v15366;

    // 0x140bf67e3: mov rcx, rbx
    rcx = v15377;

    // 0x140bf67ea: mov r14, rbx
    r14 = v15377;

    // 0x140bf67f1: shr r14, cl
    r14 = v15392;

    // 0x140bf67fe: mov rax, rsi
    rax = v15319;

    // 0x140bf6801: xor rax, r15
    rax = v15406;

    // 0x140bf6808: mov rcx, rax
    rcx = v15417;

    // 0x140bf680f: mov r12, rax
    r12 = v15417;

    // 0x140bf6823: xor rsi, rdx
    rsi = v15446;

    // 0x140bf682a: mov rcx, rsi
    rcx = v15455;

    // 0x140bf6831: mov r13, rsi
    r13 = v15455;

    // 0x140bf6870: or rax, rcx
    rax = v15515;

    // 0x140bf6890: or rcx, rax
    rcx = v15549;

    // 0x140bf6897: mov rax, qword ptr [rbp - 0x2c0]
    rax = v8762;

    // 0x140bf68a1: mov r10, qword ptr [rbp - 0x228]
    r10 = v3772;

    // 0x140bf68b3: mov rax, qword ptr [rbp - 0x78]
    rax = v8891;

    // 0x140bf68d7: mov rdx, r10
    rdx = v15660;

    // 0x140bf68da: xor rdx, rax
    rdx = v15667;

    // 0x140bf68e1: mov rcx, rdx
    rcx = v15678;

    // 0x140bf68e8: mov r11, rdx
    r11 = v15678;

    // 0x140bf68fc: mov r15, r10
    r15 = v15660;

    // 0x140bf68ff: xor r15, r14
    r15 = v15707;

    // 0x140bf6906: mov rcx, r15
    rcx = v15718;

    // 0x140bf690d: mov rbx, r15
    rbx = v15718;

    // 0x140bf6921: mov r13, r10
    r13 = v15660;

    // 0x140bf6924: xor r13, r12
    r13 = v15747;

    // 0x140bf692b: mov rcx, r13
    rcx = v15758;

    // 0x140bf6932: mov rax, r13
    rax = v15758;

    // 0x140bf6946: xor r10, rsi
    r10 = v15787;

    // 0x140bf694d: mov rcx, r10
    rcx = v15796;

    // 0x140bf6954: mov r9, r10
    r9 = v15796;

    // 0x140bf69a3: or rdx, rcx
    rdx = v15872;

    // 0x140bf69c0: or rax, rdx
    rax = v15906;

    // 0x140bf69d1: mov r10, qword ptr [rbp - 0x230]
    r10 = v3729;

    // 0x140bf6a0a: mov rdx, r10
    rdx = v16010;

    // 0x140bf6a0d: xor rdx, rax
    rdx = v16017;

    // 0x140bf6a14: mov rcx, rdx
    rcx = v16028;

    // 0x140bf6a1b: mov r11, rdx
    r11 = v16028;

    // 0x140bf6a2f: mov r15, r10
    r15 = v16010;

    // 0x140bf6a32: xor r15, r14
    r15 = v16057;

    // 0x140bf6a39: mov rcx, r15
    rcx = v16068;

    // 0x140bf6a40: mov rbx, r15
    rbx = v16068;

    // 0x140bf6a54: mov r13, r10
    r13 = v16010;

    // 0x140bf6a57: xor r13, r12
    r13 = v16097;

    // 0x140bf6a5e: mov rcx, r13
    rcx = v16108;

    // 0x140bf6a65: mov rax, r13
    rax = v16108;

    // 0x140bf6a79: xor r10, rsi
    r10 = v16137;

    // 0x140bf6a80: mov rcx, r10
    rcx = v16146;

    // 0x140bf6a87: mov r9, r10
    r9 = v16146;

    // 0x140bf6ad7: or rdx, rcx
    rdx = v16222;

    // 0x140bf6af4: or rax, rdx
    rax = v16256;

    // 0x140bf6afb: mov rax, qword ptr [rbp - 0x2e0]
    rax = v6649;

    // 0x140bf6b05: mov r11, qword ptr [rbp - 0x238]
    r11 = v3686;

    // 0x140bf6b17: mov rax, qword ptr [rbp - 0xd0]
    rax = v6764;

    // 0x140bf6b3e: mov rdx, r11
    rdx = v16360;

    // 0x140bf6b41: xor rdx, rax
    rdx = v16367;

    // 0x140bf6b48: mov rcx, rdx
    rcx = v16378;

    // 0x140bf6b4f: mov r10, rdx
    r10 = v16378;

    // 0x140bf6b63: mov r14, r11
    r14 = v16360;

    // 0x140bf6b66: xor r14, rbx
    r14 = v16407;

    // 0x140bf6b6d: mov rcx, r14
    rcx = v16418;

    // 0x140bf6b74: mov r15, r14
    r15 = v16418;

    // 0x140bf6b88: mov r13, r11
    r13 = v16360;

    // 0x140bf6b8b: xor r13, rdi
    r13 = v16447;

    // 0x140bf6b92: mov rcx, r13
    rcx = v16458;

    // 0x140bf6b99: mov rax, r13
    rax = v16458;

    // 0x140bf6bad: xor r11, rsi
    r11 = v16487;

    // 0x140bf6bb4: mov rcx, r11
    rcx = v16496;

    // 0x140bf6bbb: mov r9, r11
    r9 = v16496;

    // 0x140bf6c0b: or rdx, rcx
    rdx = v16572;

    // 0x140bf6c27: or rax, rdx
    rax = v16606;

    // 0x140bf6c2e: mov rax, qword ptr [rbp - 0x150]
    rax = v5381;

    // 0x140bf6c38: mov r10, qword ptr [rbp - 0x248]
    r10 = v3636;

    // 0x140bf6c4a: mov rax, qword ptr [rbp - 0x80]
    rax = v5507;

    // 0x140bf6c6e: mov rdx, r10
    rdx = v16710;

    // 0x140bf6c71: xor rdx, rax
    rdx = v16717;

    // 0x140bf6c78: mov rcx, rdx
    rcx = v16728;

    // 0x140bf6c7f: mov r11, rdx
    r11 = v16728;

    // 0x140bf6c93: mov r15, r10
    r15 = v16710;

    // 0x140bf6c96: xor r15, r14
    r15 = v16757;

    // 0x140bf6c9d: mov rcx, r15
    rcx = v16768;

    // 0x140bf6ca4: mov rbx, r15
    rbx = v16768;

    // 0x140bf6cb8: mov r13, r10
    r13 = v16710;

    // 0x140bf6cbb: xor r13, r8
    r13 = v16797;

    // 0x140bf6cc2: mov rcx, r13
    rcx = v16808;

    // 0x140bf6cc9: mov rax, r13
    rax = v16808;

    // 0x140bf6cdd: xor r10, rsi
    r10 = v16837;

    // 0x140bf6ce4: mov rcx, r10
    rcx = v16846;

    // 0x140bf6ceb: mov r9, r10
    r9 = v16846;

    // 0x140bf6cf2: shr r9, cl
    r9 = v16861;

    // 0x140bf6d3a: or rdx, rcx
    rdx = v16922;

    // 0x140bf6d56: or rax, rdx
    rax = v16956;

    // 0x140bf6d5d: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6091;

    // 0x140bf6d88: mov r10, rdx
    r10 = v17035;

    // 0x140bf6d8b: xor r10, rax
    r10 = v17042;

    // 0x140bf6d92: mov rcx, r10
    rcx = v17053;

    // 0x140bf6d99: mov r9, r10
    r9 = v17053;

    // 0x140bf6dad: mov rbx, rdx
    rbx = v17035;

    // 0x140bf6db0: xor rbx, r11
    rbx = v17082;

    // 0x140bf6db7: mov rcx, rbx
    rcx = v17093;

    // 0x140bf6dbe: mov r14, rbx
    r14 = v17093;

    // 0x140bf6dd2: mov r12, rdx
    r12 = v17035;

    // 0x140bf6dd5: xor r12, r15
    r12 = v17122;

    // 0x140bf6ddc: mov rcx, r12
    rcx = v17133;

    // 0x140bf6de3: mov rax, r12
    rax = v17133;

    // 0x140bf6df7: xor rdx, r8
    rdx = v17162;

    // 0x140bf6dfe: mov rcx, rdx
    rcx = v17171;

    // 0x140bf6e05: mov r13, rdx
    r13 = v17171;

    // 0x140bf6e53: or rdi, rcx
    rdi = v17247;

    // 0x140bf6e6d: or rax, rdi
    rax = v17281;

    // 0x140bf6e95: mov rdx, qword ptr [rbp - 0x58]
    rdx = v12128;

    // 0x140bf6e99: sub rdx, qword ptr [rbp - 0x110]
    rdx = v17362;

    // 0x140bf6ea0: mov rsi, qword ptr [rbp - 0x118]
    rsi = v12162;

    // 0x140bf6ea7: sub rcx, rsi
    rcx = t150;

    // 0x140bf6eaa: mov rax, rcx
    rax = v17374;

    // 0x140bf6eb2: add rsi, rax
    rsi = v17372;

    // 0x140bf6eb5: sub rdx, rax
    rdx = v17364;

    // 0x140bf6eb8: sub rcx, rax
    rcx = v17374;

    // 0x140bf6ec0: add rsi, rdx
    rsi = v17388;

    // 0x140bf6ec3: sub rcx, rdx
    rcx = v17404;

    // 0x140bf6ecb: add rcx, rsi
    rcx = v17416;

    // 0x140bf6edf: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4280;

    // 0x140bf6ee6: mov r8, rax
    r8 = v17457;

    // 0x140bf6ef7: mov rsi, rax
    rsi = v17457;

    // 0x140bf6efd: mov rcx, rax
    rcx = v17469;

    // 0x140bf6f00: add rdx, r8
    rdx = v17461;

    // 0x140bf6f03: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v4267;

    // 0x140bf6f0e: add rdi, rdx
    rdi = v17476;

    // 0x140bf6f11: mov rdx, qword ptr [rbp - 0x268]
    rdx = v2978;

    // 0x140bf6f18: or rdx, qword ptr [rbp - 0x250]
    rdx = v3193;

    // 0x140bf6f1f: mov rax, qword ptr [rbp - 0x258]
    rax = v3089;

    // 0x140bf6f26: or rax, rdx
    rax = v17500;

    // 0x140bf6f29: or rax, qword ptr [rbp - 0xf0]
    rax = v12108;

    // 0x140bf6f37: mov r8, rax
    r8 = v17516;

    // 0x140bf6f3d: mov r13, rax
    r13 = v17536;

    // 0x140bf6f40: mov r9, rdx
    r9 = v17537;

    // 0x140bf6f47: add r9, r8
    r9 = v17545;

    // 0x140bf6f54: mov r8, r13
    r8 = v17541;

    // 0x140bf6f65: mov rax, r13
    rax = v17541;

    // 0x140bf6f6b: add rdx, r8
    rdx = v17561;

    // 0x140bf6f6e: mov rsi, r9
    rsi = v17549;

    // 0x140bf6f75: add rdx, rsi
    rdx = v17584;

    // 0x140bf6f78: add rax, rcx
    rax = v17474;

    // 0x140bf6f96: mov r8, qword ptr [rbp - 0x20]
    r8 = v11724;

    // 0x140bf6f9a: mov rdi, r8
    rdi = v17636;

    // 0x140bf6f9d: xor rdi, rax
    rdi = v17634;

    // 0x140bf6fa4: mov rcx, rdi
    rcx = v17647;

    // 0x140bf6fab: mov r15, rdi
    r15 = v17647;

    // 0x140bf6fbf: mov r11, r8
    r11 = v17636;

    // 0x140bf6fc2: xor r11, rax
    r11 = v17676;

    // 0x140bf6fc9: mov rcx, r11
    rcx = v17687;

    // 0x140bf6fd0: mov r10, r11
    r10 = v17687;

    // 0x140bf6fe4: mov r12, r8
    r12 = v17636;

    // 0x140bf6fe7: xor r12, rax
    r12 = v17716;

    // 0x140bf6fee: mov rcx, r12
    rcx = v17727;

    // 0x140bf6ff5: mov r14, r12
    r14 = v17727;

    // 0x140bf7009: xor r8, rax
    r8 = v17756;

    // 0x140bf7010: mov rcx, r8
    rcx = v17765;

    // 0x140bf7017: mov rbx, r8
    rbx = v17765;

    // 0x140bf7021: mov al, byte ptr [rbp - 9]
    rax = t151;

    // 0x140bf7024: and al, byte ptr [rbp - 0xb8]
    rax = t152;

    // 0x140bf702a: and al, byte ptr [rbp - 0x68]
    rax = t153;

    // 0x140bf703b: movzx esi, al
    rsi = t154;

    // 0x140bf703e: mov rax, r13
    rax = v17541;

    // 0x140bf7056: add rdx, rax
    rdx = v17840;

    // 0x140bf7059: add rdx, r9
    rdx = v17812;

    // 0x140bf70b6: or rcx, rax
    rcx = v17906;

    // 0x140bf70e1: or rax, rcx
    rax = v17942;

    // 0x140bf7101: mov rdi, rdx
    rdi = v18022;

    // 0x140bf7104: xor rdi, rsi
    rdi = v18024;

    // 0x140bf710b: mov rcx, rdi
    rcx = v18035;

    // 0x140bf7112: mov r8, rdi
    r8 = v18035;

    // 0x140bf7126: mov r11, rdx
    r11 = v18022;

    // 0x140bf7129: xor r11, r10
    r11 = v18064;

    // 0x140bf7130: mov rcx, r11
    rcx = v18075;

    // 0x140bf7137: mov r9, r11
    r9 = v18075;

    // 0x140bf714b: mov r14, rdx
    r14 = v18022;

    // 0x140bf714e: xor r14, rbx
    r14 = v18104;

    // 0x140bf7155: mov rcx, r14
    rcx = v18115;

    // 0x140bf715c: mov r15, r14
    r15 = v18115;

    // 0x140bf7170: xor rdx, rax
    rdx = v18144;

    // 0x140bf7177: mov rcx, rdx
    rcx = v18153;

    // 0x140bf717e: mov r12, rdx
    r12 = v18153;

    // 0x140bf71bd: or rsi, rcx
    rsi = v18213;

    // 0x140bf71df: or rax, rsi
    rax = v18247;

    // 0x140bf71ef: mov rsi, qword ptr [rbp - 0x120]
    rsi = v12535;

    // 0x140bf71f6: mov r8, rsi
    r8 = v18309;

    // 0x140bf71f9: xor r8, rax
    r8 = v18307;

    // 0x140bf7200: mov rcx, r8
    rcx = v18320;

    // 0x140bf7207: mov r9, r8
    r9 = v18320;

    // 0x140bf721b: mov rbx, rsi
    rbx = v18309;

    // 0x140bf721e: xor rbx, r11
    rbx = v18349;

    // 0x140bf7225: mov rcx, rbx
    rcx = v18360;

    // 0x140bf722c: mov r10, rbx
    r10 = v18360;

    // 0x140bf7240: mov r15, rsi
    r15 = v18309;

    // 0x140bf7243: xor r15, rdi
    r15 = v18389;

    // 0x140bf724a: mov rcx, r15
    rcx = v18400;

    // 0x140bf7251: mov r12, r15
    r12 = v18400;

    // 0x140bf7265: xor rsi, r13
    rsi = v18429;

    // 0x140bf726c: mov rcx, rsi
    rcx = v18438;

    // 0x140bf7273: mov rax, rsi
    rax = v18438;

    // 0x140bf72c6: or rdx, rcx
    rdx = v18517;

    // 0x140bf72e2: or rcx, rdx
    rcx = v18551;

    // 0x140bf7306: mov rax, r9
    rax = v18618;

    // 0x140bf7309: xor rax, rcx
    rax = v18620;

    // 0x140bf7310: mov rcx, rax
    rcx = v18631;

    // 0x140bf7317: mov rdi, rax
    rdi = v18631;

    // 0x140bf732b: mov r11, r9
    r11 = v18618;

    // 0x140bf732e: xor r11, r10
    r11 = v18660;

    // 0x140bf7335: mov rcx, r11
    rcx = v18671;

    // 0x140bf733c: mov rbx, r11
    rbx = v18671;

    // 0x140bf7350: mov r15, r9
    r15 = v18618;

    // 0x140bf7353: xor r15, r8
    r15 = v18700;

    // 0x140bf735a: mov rcx, r15
    rcx = v18711;

    // 0x140bf7361: mov r12, r15
    r12 = v18711;

    // 0x140bf7375: xor r9, r13
    r9 = v18740;

    // 0x140bf737c: mov rcx, r9
    rcx = v18749;

    // 0x140bf7383: mov rdx, r9
    rdx = v18749;

    // 0x140bf73da: or rcx, rax
    rcx = v18835;

    // 0x140bf73f6: or rax, rcx
    rax = v18869;

    // 0x140bf73fc: mov rax, qword ptr [rbp - 0xc0]
    rax = v9079;

    // 0x140bf7409: mov rcx, rax
    rcx = v18928;

    // 0x140bf7421: mov r8, rax
    r8 = v18947;

    // 0x140bf7424: xor r8, rsi
    r8 = v18949;

    // 0x140bf742b: mov rcx, r8
    rcx = v18960;

    // 0x140bf7432: mov rdi, r8
    rdi = v18960;

    // 0x140bf7453: mov r8, rax
    r8 = v18947;

    // 0x140bf7456: xor r8, rsi
    r8 = v19015;

    // 0x140bf745d: mov rcx, r8
    rcx = v19026;

    // 0x140bf7464: mov rdx, r8
    rdx = v19026;

    // 0x140bf7482: mov r9, rax
    r9 = v18947;

    // 0x140bf7485: xor r9, r8
    r9 = v19073;

    // 0x140bf748c: mov rcx, r9
    rcx = v19084;

    // 0x140bf7493: mov r10, r9
    r10 = v19084;

    // 0x140bf74b4: xor rax, rsi
    rax = v19122;

    // 0x140bf74bb: mov rcx, rax
    rcx = v19131;

    // 0x140bf74c2: mov rdi, rax
    rdi = v19131;

    // 0x140bf74e3: or rcx, r11
    rcx = v19115;

    // 0x140bf74ff: or rax, rcx
    rax = v19187;

    // 0x140bf750e: mov rax, qword ptr [rbp - 0x88]
    rax = v4896;

    // 0x140bf7528: mov rsi, rax
    rsi = v19276;

    // 0x140bf752b: xor rsi, rdi
    rsi = v19278;

    // 0x140bf7532: mov rcx, rsi
    rcx = v19289;

    // 0x140bf7539: mov rdx, rsi
    rdx = v19289;

    // 0x140bf7540: shr rdx, cl
    rdx = v19304;

    // 0x140bf754d: mov r9, rax
    r9 = v19276;

    // 0x140bf7550: xor r9, r8
    r9 = v19318;

    // 0x140bf7557: mov rcx, r9
    rcx = v19329;

    // 0x140bf755e: mov r10, r9
    r10 = v19329;

    // 0x140bf7590: mov r8, rax
    r8 = v19276;

    // 0x140bf7593: xor r8, rsi
    r8 = v19396;

    // 0x140bf759a: mov rcx, r8
    rcx = v19407;

    // 0x140bf75a1: mov r9, r8
    r9 = v19407;

    // 0x140bf75c2: or rsi, rdi
    rsi = v19389;

    // 0x140bf75cf: xor rax, rdi
    rax = v19470;

    // 0x140bf75d6: mov rcx, rax
    rcx = v19479;

    // 0x140bf75dd: mov r8, rax
    r8 = v19479;

    // 0x140bf7600: or rax, rsi
    rax = v19463;

    // 0x140bf7616: and r14, r15
    r14 = v19566;

    // 0x140bf761c: mov rax, qword ptr [rbp - 0x1e8]
    rax = v7129;

    // 0x140bf7636: mov rdi, rax
    rdi = v19599;

    // 0x140bf7639: xor rdi, rsi
    rdi = v19601;

    // 0x140bf7640: mov rcx, rdi
    rcx = v19612;

    // 0x140bf7647: mov rdx, rdi
    rdx = v19612;

    // 0x140bf765e: mov r9, rax
    r9 = v19599;

    // 0x140bf7661: xor r9, r8
    r9 = v19648;

    // 0x140bf7668: mov rcx, r9
    rcx = v19659;

    // 0x140bf766f: mov rdi, r9
    rdi = v19659;

    // 0x140bf7691: mov r8, rax
    r8 = v19599;

    // 0x140bf7694: xor r8, rsi
    r8 = v19710;

    // 0x140bf769b: mov rcx, r8
    rcx = v19721;

    // 0x140bf76a2: mov r9, r8
    r9 = v19721;

    // 0x140bf76d0: or rsi, rcx
    rsi = v19752;

    // 0x140bf76dd: xor rax, rdi
    rax = v19793;

    // 0x140bf76e4: mov rcx, rax
    rcx = v19802;

    // 0x140bf76eb: mov r8, rax
    r8 = v19802;

    // 0x140bf770e: or rax, rsi
    rax = v19786;

    // 0x140bf7714: mov rax, qword ptr [rbp - 0x90]
    rax = v5113;

    // 0x140bf7734: mov r8, rax
    r8 = v19906;

    // 0x140bf7737: xor r8, rsi
    r8 = v19908;

    // 0x140bf773e: mov rcx, r8
    rcx = v19919;

    // 0x140bf7745: mov rdi, r8
    rdi = v19919;

    // 0x140bf7759: and r14, r15
    r14 = v19948;

    // 0x140bf7770: mov r8, rax
    r8 = v19906;

    // 0x140bf7773: xor r8, rsi
    r8 = v19975;

    // 0x140bf777a: mov rcx, r8
    rcx = v19986;

    // 0x140bf7781: mov rdx, r8
    rdx = v19986;

    // 0x140bf779f: mov r9, rax
    r9 = v19906;

    // 0x140bf77a2: xor r9, r8
    r9 = v20033;

    // 0x140bf77a9: mov rcx, r9
    rcx = v20044;

    // 0x140bf77b0: mov r10, r9
    r10 = v20044;

    // 0x140bf77d1: xor rax, rsi
    rax = v20082;

    // 0x140bf77d8: mov rcx, rax
    rcx = v20091;

    // 0x140bf77df: mov rdi, rax
    rdi = v20091;

    // 0x140bf7800: or rcx, r11
    rcx = v20075;

    // 0x140bf781c: or rax, rcx
    rax = v20147;

    // 0x140bf783c: and r14, r12
    r14 = v20229;

    // 0x140bf784c: mov rsi, rax
    rsi = v20238;

    // 0x140bf784f: xor rsi, r11
    rsi = v20240;

    // 0x140bf7856: mov rcx, rsi
    rcx = v20251;

    // 0x140bf785d: mov r8, rsi
    r8 = v20251;

    // 0x140bf7871: mov r10, rax
    r10 = v20238;

    // 0x140bf7874: xor r10, r9
    r10 = v20280;

    // 0x140bf787b: mov rcx, r10
    rcx = v20291;

    // 0x140bf7882: mov rdx, r10
    rdx = v20291;

    // 0x140bf788c: or r14, rdi
    r14 = 0xffffffffffffffff;

    // 0x140bf78be: mov r8, rax
    r8 = v20238;

    // 0x140bf78c1: xor r8, rsi
    r8 = v20376;

    // 0x140bf78c8: mov rcx, r8
    rcx = v20387;

    // 0x140bf78cf: mov r9, r8
    r9 = v20387;

    // 0x140bf78fa: xor rax, r9
    rax = v20443;

    // 0x140bf7901: mov rcx, rax
    rcx = v20452;

    // 0x140bf7908: mov r8, rax
    r8 = v20452;

    // 0x140bf7912: or rsi, rdi
    rsi = v20369;

    // 0x140bf792f: or rax, rsi
    rax = v20481;

    // 0x140bf7936: mov rax, qword ptr [rbp - 0xc8]
    rax = v7326;

    // 0x140bf7950: mov rdi, rax
    rdi = v20548;

    // 0x140bf7953: xor rdi, rsi
    rdi = v20550;

    // 0x140bf795a: mov rcx, rdi
    rcx = v20561;

    // 0x140bf7961: mov rdx, rdi
    rdx = v20561;

    // 0x140bf797c: mov r8, rax
    r8 = v20548;

    // 0x140bf797f: xor r8, rdi
    r8 = v20601;

    // 0x140bf7986: mov rcx, r8
    rcx = v20612;

    // 0x140bf798d: mov rsi, r8
    rsi = v20612;

    // 0x140bf79ab: mov r8, rax
    r8 = v20548;

    // 0x140bf79ae: xor r8, rdi
    r8 = v20659;

    // 0x140bf79b5: mov rcx, r8
    rcx = v20670;

    // 0x140bf79bc: mov r10, r8
    r10 = v20670;

    // 0x140bf79dd: xor rax, rsi
    rax = v20708;

    // 0x140bf79e4: mov rcx, rax
    rcx = v20717;

    // 0x140bf79eb: mov rbx, rax
    rbx = v20717;

    // 0x140bf7a0c: or rcx, r11
    rcx = v20701;

    // 0x140bf7a2b: or rax, rcx
    rax = v20773;

    // 0x140bf7a32: mov rax, qword ptr [rbp - 0x70]
    rax = v8716;

    // 0x140bf7a4e: mov r8, rax
    r8 = v20863;

    // 0x140bf7a51: xor r8, rsi
    r8 = v20865;

    // 0x140bf7a58: mov rcx, r8
    rcx = v20876;

    // 0x140bf7a5f: mov rdx, r8
    rdx = v20876;

    // 0x140bf7a7b: mov rsi, rax
    rsi = v20863;

    // 0x140bf7a88: xor rsi, rdi
    rsi = v20934;

    // 0x140bf7a8f: mov rcx, rsi
    rcx = v20943;

    // 0x140bf7a96: mov r8, rsi
    r8 = v20943;

    // 0x140bf7ac1: mov r8, rax
    r8 = v20863;

    // 0x140bf7ac4: xor r8, rsi
    r8 = v20999;

    // 0x140bf7acb: mov rcx, r8
    rcx = v21010;

    // 0x140bf7ad2: mov r10, r8
    r10 = v21010;

    // 0x140bf7afd: xor rax, r8
    rax = v21066;

    // 0x140bf7b04: mov rcx, rax
    rcx = v21075;

    // 0x140bf7b0b: mov r10, rax
    r10 = v21075;

    // 0x140bf7b15: or rsi, rdi
    rsi = v20992;

    // 0x140bf7b31: or rax, rsi
    rax = v21104;

    // 0x140bf7b3c: mov rax, qword ptr [rbp - 0x78]
    rax = v8891;

    // 0x140bf7b53: mov rdi, rax
    rdi = v21180;

    // 0x140bf7b56: xor rdi, rsi
    rdi = v21182;

    // 0x140bf7b5d: mov rcx, rdi
    rcx = v21193;

    // 0x140bf7b64: mov rdx, rdi
    rdx = v21193;

    // 0x140bf7b7f: mov rdi, rax
    rdi = v21180;

    // 0x140bf7b82: xor rdi, rsi
    rdi = v21233;

    // 0x140bf7b89: mov rcx, rdi
    rcx = v21244;

    // 0x140bf7b90: mov r8, rdi
    r8 = v21244;

    // 0x140bf7bbb: mov r8, rax
    r8 = v21180;

    // 0x140bf7bbe: xor r8, rsi
    r8 = v21300;

    // 0x140bf7bc5: mov rcx, r8
    rcx = v21311;

    // 0x140bf7bcc: mov r10, r8
    r10 = v21311;

    // 0x140bf7bf7: xor rax, r8
    rax = v21367;

    // 0x140bf7bfe: mov rcx, rax
    rcx = v21376;

    // 0x140bf7c05: mov r10, rax
    r10 = v21376;

    // 0x140bf7c0f: or rsi, rdi
    rsi = v21293;

    // 0x140bf7c2b: or rax, rsi
    rax = v21405;

    // 0x140bf7c39: mov rdx, r9
    rdx = v20914;

    // 0x140bf7c67: mov r11, qword ptr [rbp - 0x2f0]
    r11 = v6199;

    // 0x140bf7c6e: mov rdi, r11
    rdi = v21536;

    // 0x140bf7c71: xor rdi, rsi
    rdi = v21534;

    // 0x140bf7c78: mov rcx, rdi
    rcx = v21547;

    // 0x140bf7c7f: mov rax, rdi
    rax = v21547;

    // 0x140bf7c96: mov r10, r11
    r10 = v21536;

    // 0x140bf7c99: xor r10, r8
    r10 = v21583;

    // 0x140bf7ca0: mov rcx, r10
    rcx = v21594;

    // 0x140bf7ca7: mov rdi, r10
    rdi = v21594;

    // 0x140bf7cc9: mov r8, r11
    r8 = v21536;

    // 0x140bf7ccc: xor r8, rsi
    r8 = v21645;

    // 0x140bf7cd3: mov rcx, r8
    rcx = v21656;

    // 0x140bf7cda: mov r10, r8
    r10 = v21656;

    // 0x140bf7d08: or rsi, rcx
    rsi = v21687;

    // 0x140bf7d15: mov r10, r11
    r10 = v21536;

    // 0x140bf7d18: xor r10, rdi
    r10 = v21728;

    // 0x140bf7d1f: mov rcx, r10
    rcx = v21739;

    // 0x140bf7d26: mov r8, r10
    r8 = v21739;

    // 0x140bf7d49: or rax, rsi
    rax = v21721;

    // 0x140bf7d55: mov rax, qword ptr [rbp - 0xd0]
    rax = v6764;

    // 0x140bf7d73: mov r10, rax
    r10 = v21845;

    // 0x140bf7d76: xor r10, rdi
    r10 = v21847;

    // 0x140bf7d7d: mov rcx, r10
    rcx = v21858;

    // 0x140bf7d84: mov r8, r10
    r8 = v21858;

    // 0x140bf7da6: mov r10, rax
    r10 = v21845;

    // 0x140bf7da9: xor r10, rsi
    r10 = v21912;

    // 0x140bf7db0: mov rcx, r10
    rcx = v21923;

    // 0x140bf7db7: mov rdi, r10
    rdi = v21923;

    // 0x140bf7dd5: mov r11, rax
    r11 = v21845;

    // 0x140bf7dd8: xor r11, rsi
    r11 = v21970;

    // 0x140bf7ddf: mov rcx, r11
    rcx = v21981;

    // 0x140bf7de6: mov r10, r11
    r10 = v21981;

    // 0x140bf7e11: xor rax, rsi
    rax = v22037;

    // 0x140bf7e18: mov rcx, rax
    rcx = v22046;

    // 0x140bf7e1f: mov r8, rax
    r8 = v22046;

    // 0x140bf7e36: or rcx, rbx
    rcx = v22012;

    // 0x140bf7e52: or rax, rcx
    rax = v22084;

    // 0x140bf7e5f: mov rax, qword ptr [rbp - 0x80]
    rax = v5507;

    // 0x140bf7e7c: mov r10, rax
    r10 = v22173;

    // 0x140bf7e7f: xor r10, rdi
    r10 = v22175;

    // 0x140bf7e86: mov rcx, r10
    rcx = v22186;

    // 0x140bf7e8d: mov r8, r10
    r8 = v22186;

    // 0x140bf7ea1: and rdx, rcx
    rdx = v22215;

    // 0x140bf7eb8: mov r10, rax
    r10 = v22173;

    // 0x140bf7ebb: xor r10, rsi
    r10 = v22242;

    // 0x140bf7ec2: mov rcx, r10
    rcx = v22253;

    // 0x140bf7ec9: mov rdi, r10
    rdi = v22253;

    // 0x140bf7ee7: mov r11, rax
    r11 = v22173;

    // 0x140bf7eea: xor r11, rsi
    r11 = v22300;

    // 0x140bf7ef1: mov rcx, r11
    rcx = v22311;

    // 0x140bf7ef8: mov r10, r11
    r10 = v22311;

    // 0x140bf7f23: xor rax, rsi
    rax = v22367;

    // 0x140bf7f2a: mov rcx, rax
    rcx = v22376;

    // 0x140bf7f31: mov r8, rax
    r8 = v22376;

    // 0x140bf7f48: or rcx, rbx
    rcx = v22342;

    // 0x140bf7f64: or rax, rcx
    rax = v22414;

    // 0x140bf7f7a: and rdx, r15
    rdx = v19948;

    // 0x140bf7f91: mov r10, rax
    r10 = v22497;

    // 0x140bf7f94: xor r10, rsi
    r10 = v22499;

    // 0x140bf7f9b: mov rcx, r10
    rcx = v22510;

    // 0x140bf7fa2: mov r8, r10
    r8 = v22510;

    // 0x140bf7fb2: imul r8, rsi
    r8 = 0xe9edece1e60fbe8b;

    // 0x140bf7fb6: movabs rdi, 0x3b8a6a295cd24a39
    rdi = 0x3b8a6a295cd24a39;

    // 0x140bf7fc0: mov rsi, rax
    rsi = v22497;

    // 0x140bf7fc3: xor rsi, rdi
    rsi = v22558;

    // 0x140bf7fca: mov rcx, rsi
    rcx = v22569;

    // 0x140bf7fd1: mov r11, rsi
    r11 = v22569;

    // 0x140bf7ffc: mov r11, rax
    r11 = v22497;

    // 0x140bf7fff: xor r11, rsi
    r11 = v22625;

    // 0x140bf8006: mov rcx, r11
    rcx = v22636;

    // 0x140bf800d: mov rbx, r11
    rbx = v22636;

    // 0x140bf8038: xor rax, rsi
    rax = v22692;

    // 0x140bf803f: mov rcx, rax
    rcx = v22701;

    // 0x140bf8046: mov rbx, rax
    rbx = v22701;

    // 0x140bf8050: or r11, r10
    r11 = v22618;

    // 0x140bf806a: neg r9d
    r9 = 0xffffffff;

    // 0x140bf8073: or rax, r11
    rax = v22730;

    // 0x140bf8079: and rdx, r12
    rdx = v20229;

    // 0x140bf808b: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v4280;

    // 0x140bf8092: mov rax, r13
    rax = v22842;

    // 0x140bf8098: mov rbx, qword ptr [rbp - 0x1e0]
    rbx = v4267;

    // 0x140bf809f: mov r15, rbx
    r15 = v22854;

    // 0x140bf80a2: sbb r15, rdx
    r15 = v22856;

    // 0x140bf80a5: mov rcx, rax
    rcx = v22846;

    // 0x140bf80a8: movabs r12, 0x6e0e0af627857049
    r12 = 0x6e0e0af627857049;

    // 0x140bf80b2: imul rcx, r12
    rcx = v22868;

    // 0x140bf80b6: movabs rsi, 0x7be1fc1e8eb19837
    rsi = 0x7be1fc1e8eb19837;

    // 0x140bf80c0: mul rsi
    rax = v22874;

    // 0x140bf80c3: mov r11, rax
    r11 = v22876;

    // 0x140bf80c6: add rdx, rcx
    rdx = v22870;

    // 0x140bf80cd: add r15, rdx
    r15 = v22883;

    // 0x140bf80d0: mov rcx, qword ptr [rbp - 0x68]
    rcx = v17822;

    // 0x140bf80d4: add r11, rcx
    r11 = v22881;

    // 0x140bf80d7: mov r10, qword ptr [rbp - 0xb8]
    r10 = v17852;

    // 0x140bf80de: adc r15, r10
    r15 = v22895;

    // 0x140bf80e5: mov rax, qword ptr [rbp - 8]
    rax = v17978;

    // 0x14049c8d1: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x14049c8d6;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t155;
    *(uint8_t*)0x7fff001fee4e = t156;
    *(uint8_t*)0x7fff001fee4d = t157;
    *(uint8_t*)0x7fff001fee4c = t158;
    *(uint8_t*)0x7fff001fee4b = t159;
    *(uint8_t*)0x7fff001fee4a = t160;
    *(uint8_t*)0x7fff001fee49 = t161;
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
    *(uint8_t*)0x7fff001fee77 = t162;
    *(uint8_t*)0x7fff001fee76 = t163;
    *(uint8_t*)0x7fff001fee75 = t164;
    *(uint8_t*)0x7fff001fee74 = t165;
    *(uint8_t*)0x7fff001fee73 = t166;
    *(uint8_t*)0x7fff001fee72 = t167;
    *(uint8_t*)0x7fff001fee71 = t168;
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
    *(uint8_t*)0x7fff001fee97 = t169;
    *(uint8_t*)0x7fff001fee96 = t170;
    *(uint8_t*)0x7fff001fee95 = t171;
    *(uint8_t*)0x7fff001fee94 = t172;
    *(uint8_t*)0x7fff001fee93 = t173;
    *(uint8_t*)0x7fff001fee92 = t174;
    *(uint8_t*)0x7fff001fee91 = t175;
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
    *(uint8_t*)0x7fff001feecf = t176;
    *(uint8_t*)0x7fff001feece = t177;
    *(uint8_t*)0x7fff001feecd = t178;
    *(uint8_t*)0x7fff001feecc = t179;
    *(uint8_t*)0x7fff001feecb = t180;
    *(uint8_t*)0x7fff001feeca = t181;
    *(uint8_t*)0x7fff001feec9 = t182;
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
    *(uint8_t*)0x7fff001fee27 = t183;
    *(uint8_t*)0x7fff001fee26 = t184;
    *(uint8_t*)0x7fff001fee25 = t185;
    *(uint8_t*)0x7fff001fee24 = t186;
    *(uint8_t*)0x7fff001fee23 = t187;
    *(uint8_t*)0x7fff001fee22 = t188;
    *(uint8_t*)0x7fff001fee21 = t189;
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
    *(uint8_t*)0x7fff001fef2f = t190;
    *(uint8_t*)0x7fff001fef2e = t191;
    *(uint8_t*)0x7fff001fef2d = t192;
    *(uint8_t*)0x7fff001fef2c = t193;
    *(uint8_t*)0x7fff001fef2b = t194;
    *(uint8_t*)0x7fff001fef2a = t195;
    *(uint8_t*)0x7fff001fef29 = t196;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t197;
    *(uint8_t*)0x7fff001fef3e = t198;
    *(uint8_t*)0x7fff001fef3d = t199;
    *(uint8_t*)0x7fff001fef3c = t200;
    *(uint8_t*)0x7fff001fef3b = t201;
    *(uint8_t*)0x7fff001fef3a = t202;
    *(uint8_t*)0x7fff001fef39 = t203;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t204;
    *(uint8_t*)0x7fff001fef46 = t205;
    *(uint8_t*)0x7fff001fef45 = t206;
    *(uint8_t*)0x7fff001fef44 = t207;
    *(uint8_t*)0x7fff001fef43 = t208;
    *(uint8_t*)0x7fff001fef42 = t209;
    *(uint8_t*)0x7fff001fef41 = t210;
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
    *(uint8_t*)0x7fff001fef67 = t211;
    *(uint8_t*)0x7fff001fef66 = t212;
    *(uint8_t*)0x7fff001fef65 = t213;
    *(uint8_t*)0x7fff001fef64 = t214;
    *(uint8_t*)0x7fff001fef63 = t215;
    *(uint8_t*)0x7fff001fef62 = t216;
    *(uint8_t*)0x7fff001fef61 = t217;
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
    *(uint8_t*)0x7fff001fef97 = t218;
    *(uint8_t*)0x7fff001fef96 = t219;
    *(uint8_t*)0x7fff001fef95 = t220;
    *(uint8_t*)0x7fff001fef94 = t221;
    *(uint8_t*)0x7fff001fef93 = t222;
    *(uint8_t*)0x7fff001fef92 = t223;
    *(uint8_t*)0x7fff001fef91 = t224;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t225;
    *(uint8_t*)0x7fff001fef9e = t226;
    *(uint8_t*)0x7fff001fef9d = t227;
    *(uint8_t*)0x7fff001fef9c = t228;
    *(uint8_t*)0x7fff001fef9b = t229;
    *(uint8_t*)0x7fff001fef9a = t230;
    *(uint8_t*)0x7fff001fef99 = t231;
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
    *(uint8_t*)0x7fff001fefb7 = t232;
    *(uint8_t*)0x7fff001fefb6 = t233;
    *(uint8_t*)0x7fff001fefb5 = t234;
    *(uint8_t*)0x7fff001fefb4 = t235;
    *(uint8_t*)0x7fff001fefb3 = t236;
    *(uint8_t*)0x7fff001fefb2 = t237;
    *(uint8_t*)0x7fff001fefb1 = t238;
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

    // 0x14049c8e0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ff1cb4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x1;
    *(uint8_t*)0x7fff001fee46 = 0x34;
    *(uint8_t*)0x7fff001fee45 = 0x4a;
    *(uint8_t*)0x7fff001fee44 = 0x70;
    *(uint8_t*)0x7fff001fee43 = 0x9f;
    *(uint8_t*)0x7fff001fee42 = 0x8e;
    *(uint8_t*)0x7fff001fee41 = 0x20;
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ff1cc5: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x55;
    *(uint8_t*)0x7fff001fefde = 0xe;
    *(uint8_t*)0x7fff001fefdd = 0xd3;
    *(uint8_t*)0x7fff001fefdc = 0xc5;
    *(uint8_t*)0x7fff001fefdb = 0xa9;
    *(uint8_t*)0x7fff001fefda = 0x2e;
    *(uint8_t*)0x7fff001fefd9 = 0x6c;
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140bf417f: push rbp
    *(uint8_t*)0x7fff001fee37 = t211;
    *(uint8_t*)0x7fff001fee36 = t212;
    *(uint8_t*)0x7fff001fee35 = t213;
    *(uint8_t*)0x7fff001fee34 = t214;
    *(uint8_t*)0x7fff001fee33 = t215;
    *(uint8_t*)0x7fff001fee32 = t216;
    *(uint8_t*)0x7fff001fee31 = t217;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140bf419a: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x140bf424c: mov qword ptr [rbp - 0x268], rcx
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint64_t*)0x7fff001febc8 = v2978;

    // 0x140bf4263: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v2894;

    // 0x140bf428c: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x140bf42a4: mov qword ptr [rbp - 0x258], r8
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v3089;

    // 0x140bf42ef: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf42f6: mov qword ptr [rbp - 0x250], r8
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3193;

    // 0x140bf4307: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3210;

    // 0x140bf431c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1c3f0ff0274c5cb;

    // 0x140bf431f: setb byte ptr [rbp - 0x18]
    *(uint8_t*)0x7fff001fee18 = 0x1;

    // 0x140bf4330: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1c3f0ff0274c5cc;

    // 0x140bf4369: mov qword ptr [rbp - 0x370], rcx
    *(uint8_t*)0x7fff001feac7 = 0x0;
    *(uint8_t*)0x7fff001feac6 = 0x0;
    *(uint8_t*)0x7fff001feac5 = 0x0;
    *(uint8_t*)0x7fff001feac4 = 0x1;
    *(uint8_t*)0x7fff001feac3 = 0x40;
    *(uint8_t*)0x7fff001feac2 = 0x0;
    *(uint8_t*)0x7fff001feac1 = 0x3d;
    *(uint64_t*)0x7fff001feac0 = v3328;

    // 0x140bf4380: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3351;

    // 0x140bf4394: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x140bf43c0: mov qword ptr [rbp - 0x358], rcx
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x0;
    *(uint8_t*)0x7fff001feadc = 0x0;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x0;
    *(uint8_t*)0x7fff001fead9 = 0x0;
    *(uint64_t*)0x7fff001fead8 = v3406;

    // 0x140bf43cf: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t239;
    *(uint8_t*)0x7fff001fecbe = t240;
    *(uint8_t*)0x7fff001fecbd = t241;
    *(uint8_t*)0x7fff001fecbc = t242;
    *(uint8_t*)0x7fff001fecbb = t243;
    *(uint8_t*)0x7fff001fecba = t244;
    *(uint8_t*)0x7fff001fecb9 = t245;
    *(uint64_t*)0x7fff001fecb8 = v3431;

    // 0x140bf43ea: mov qword ptr [rbp - 0x208], rdx
    *(uint8_t*)0x7fff001fec2f = t246;
    *(uint8_t*)0x7fff001fec2e = t247;
    *(uint8_t*)0x7fff001fec2d = t248;
    *(uint8_t*)0x7fff001fec2c = t249;
    *(uint8_t*)0x7fff001fec2b = t250;
    *(uint8_t*)0x7fff001fec2a = t251;
    *(uint8_t*)0x7fff001fec29 = t252;
    *(uint64_t*)0x7fff001fec28 = v3453;

    // 0x140bf43f4: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3263;

    // 0x140bf43fc: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3489;

    // 0x140bf442e: mov qword ptr [rbp - 0x368], rcx
    *(uint8_t*)0x7fff001feacf = 0x0;
    *(uint8_t*)0x7fff001feace = 0x0;
    *(uint8_t*)0x7fff001feacd = 0x0;
    *(uint8_t*)0x7fff001feacc = 0x0;
    *(uint8_t*)0x7fff001feacb = 0x0;
    *(uint8_t*)0x7fff001feaca = 0x0;
    *(uint8_t*)0x7fff001feac9 = 0x0;
    *(uint64_t*)0x7fff001feac8 = v3551;

    // 0x140bf4461: mov qword ptr [rbp - 0x360], rsi
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x0;
    *(uint8_t*)0x7fff001fead3 = 0x0;
    *(uint8_t*)0x7fff001fead2 = 0x0;
    *(uint8_t*)0x7fff001fead1 = 0x0;
    *(uint64_t*)0x7fff001fead0 = v3589;

    // 0x140bf4476: mov qword ptr [rbp - 0x328], rdx
    *(uint8_t*)0x7fff001feb0f = 0x0;
    *(uint8_t*)0x7fff001feb0e = 0x0;
    *(uint8_t*)0x7fff001feb0d = 0x0;
    *(uint8_t*)0x7fff001feb0c = 0x0;
    *(uint8_t*)0x7fff001feb0b = 0x0;
    *(uint8_t*)0x7fff001feb0a = 0x0;
    *(uint8_t*)0x7fff001feb09 = 0x0;
    *(uint64_t*)0x7fff001feb08 = v3616;

    // 0x140bf4484: mov qword ptr [rbp - 0x248], rax
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v3636;

    // 0x140bf4495: mov dword ptr [rbp - 0x1a0], edx
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = 0x0;
    *(uint32_t*)0x7fff001fec90 = 0x0;

    // 0x140bf44a4: mov qword ptr [rbp - 0x238], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v3686;

    // 0x140bf44be: mov qword ptr [rbp - 0x230], rcx
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v3729;

    // 0x140bf44d8: mov qword ptr [rbp - 0x228], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v3772;

    // 0x140bf44ed: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3806;

    // 0x140bf450f: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v3849;

    // 0x140bf456e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t253;
    *(uint8_t*)0x7fff001fed9e = t254;
    *(uint8_t*)0x7fff001fed9d = t255;
    *(uint8_t*)0x7fff001fed9c = t256;
    *(uint8_t*)0x7fff001fed9b = t257;
    *(uint8_t*)0x7fff001fed9a = t258;
    *(uint8_t*)0x7fff001fed99 = t259;
    *(uint64_t*)0x7fff001fed98 = v3957;

    // 0x140bf45b2: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v4042;

    // 0x140bf45c3: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v4061;

    // 0x140bf45d4: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v4082;

    // 0x140bf45e1: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3573;

    // 0x140bf45e9: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4117;

    // 0x140bf45f8: mov qword ptr [rbp - 0x330], r14
    *(uint8_t*)0x7fff001feb07 = 0x0;
    *(uint8_t*)0x7fff001feb06 = 0x0;
    *(uint8_t*)0x7fff001feb05 = 0x0;
    *(uint8_t*)0x7fff001feb04 = 0x0;
    *(uint8_t*)0x7fff001feb03 = 0x0;
    *(uint8_t*)0x7fff001feb02 = 0x0;
    *(uint8_t*)0x7fff001feb01 = 0x0;
    *(uint64_t*)0x7fff001feb00 = v4137;

    // 0x140bf4612: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4619: mov dword ptr [rbp - 0x1d0], r14d
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint8_t*)0x7fff001fec60 = 0x1;
    *(uint32_t*)0x7fff001fec60 = 0x1;

    // 0x140bf462a: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3991;

    // 0x140bf464d: mov qword ptr [rbp - 0x260], rcx
    *(uint8_t*)0x7fff001febd7 = 0x1;
    *(uint8_t*)0x7fff001febd6 = 0x34;
    *(uint8_t*)0x7fff001febd5 = 0x4a;
    *(uint8_t*)0x7fff001febd4 = 0x70;
    *(uint8_t*)0x7fff001febd3 = 0x9f;
    *(uint8_t*)0x7fff001febd2 = 0x8e;
    *(uint8_t*)0x7fff001febd1 = 0x20;
    *(uint64_t*)0x7fff001febd0 = v4241;

    // 0x140bf4659: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t260;
    *(uint8_t*)0x7fff001fedde = t261;
    *(uint8_t*)0x7fff001feddd = t262;
    *(uint8_t*)0x7fff001feddc = t263;
    *(uint8_t*)0x7fff001feddb = t264;
    *(uint8_t*)0x7fff001fedda = t265;
    *(uint8_t*)0x7fff001fedd9 = t266;
    *(uint64_t*)0x7fff001fedd8 = v4254;

    // 0x140bf4662: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4267;

    // 0x140bf466e: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v4280;

    // 0x140bf467a: mov qword ptr [rbp - 0x200], rcx
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v4293;

    // 0x140bf4686: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v4306;

    // 0x140bf4695: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t267;
    *(uint8_t*)0x7fff001fee2e = t268;
    *(uint8_t*)0x7fff001fee2d = t269;
    *(uint8_t*)0x7fff001fee2c = t270;
    *(uint8_t*)0x7fff001fee2b = t271;
    *(uint8_t*)0x7fff001fee2a = t272;
    *(uint8_t*)0x7fff001fee29 = t273;
    *(uint64_t*)0x7fff001fee28 = v4319;

    // 0x140bf46a1: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = t274;
    *(uint8_t*)0x7fff001feaf6 = t275;
    *(uint8_t*)0x7fff001feaf5 = t276;
    *(uint8_t*)0x7fff001feaf4 = t277;
    *(uint8_t*)0x7fff001feaf3 = t278;
    *(uint8_t*)0x7fff001feaf2 = t279;
    *(uint8_t*)0x7fff001feaf1 = t280;
    *(uint64_t*)0x7fff001feaf0 = v4332;

    // 0x140bf46b0: mov qword ptr [rbp - 0x350], rcx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v4345;

    // 0x140bf46bf: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t281;
    *(uint8_t*)0x7fff001fed46 = t282;
    *(uint8_t*)0x7fff001fed45 = t283;
    *(uint8_t*)0x7fff001fed44 = t284;
    *(uint8_t*)0x7fff001fed43 = t285;
    *(uint8_t*)0x7fff001fed42 = t286;
    *(uint8_t*)0x7fff001fed41 = t287;
    *(uint64_t*)0x7fff001fed40 = v4358;

    // 0x140bf46c6: mov qword ptr [rbp - 0x348], r12
    *(uint8_t*)0x7fff001feaef = 0x0;
    *(uint8_t*)0x7fff001feaee = 0x0;
    *(uint8_t*)0x7fff001feaed = 0x7f;
    *(uint8_t*)0x7fff001feaec = 0xff;
    *(uint8_t*)0x7fff001feaeb = 0x0;
    *(uint8_t*)0x7fff001feaea = 0x1f;
    *(uint8_t*)0x7fff001feae9 = 0xee;
    *(uint64_t*)0x7fff001feae8 = v2673;

    // 0x140bf46d5: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v4382;

    // 0x140bf46f2: mov qword ptr [rcx + r13], r12
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x1;
    *(uint8_t*)0x7fff001fecab = 0x40;
    *(uint8_t*)0x7fff001fecaa = 0x18;
    *(uint8_t*)0x7fff001feca9 = 0x3a;
    *(uint64_t*)0x7fff001feca8 = v4399;

    // 0x140bf4700: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v4162;

    // 0x140bf4711: cmp r9, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4718: mov byte ptr [rbp - 0x17], r9b
    *(uint8_t*)0x7fff001fee19 = 0x1;

    // 0x140bf4757: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4769: mov dword ptr [rbp - 0x1cc], ecx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x1;
    *(uint32_t*)0x7fff001fec64 = 0x1;

    // 0x140bf4773: mov qword ptr [rbp - 0x320], r8
    *(uint8_t*)0x7fff001feb17 = 0x0;
    *(uint8_t*)0x7fff001feb16 = 0x0;
    *(uint8_t*)0x7fff001feb15 = 0x0;
    *(uint8_t*)0x7fff001feb14 = 0x0;
    *(uint8_t*)0x7fff001feb13 = 0x0;
    *(uint8_t*)0x7fff001feb12 = 0x0;
    *(uint8_t*)0x7fff001feb11 = 0x0;
    *(uint64_t*)0x7fff001feb10 = v4547;

    // 0x140bf477a: mov qword ptr [rbp - 0x210], rbx
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v3606;

    // 0x140bf4788: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4578;

    // 0x140bf479e: mov dword ptr [rbp - 0x19c], eax
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x140bf47e6: mov qword ptr [rbp - 0x2d0], rdi
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v4712;

    // 0x140bf4811: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4772;

    // 0x140bf4828: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4816;

    // 0x140bf4838: mov byte ptr [rbp - 0x11], al
    *(uint8_t*)0x7fff001fee1f = 0x0;

    // 0x140bf483b: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4841: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf484f: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4896;

    // 0x140bf486a: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v4395;

    // 0x140bf4884: mov qword ptr [rbp - 0x2d8], rax
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v4969;

    // 0x140bf48ca: mov byte ptr [rbp - 0x12], al
    *(uint8_t*)0x7fff001fee1e = 0x0;

    // 0x140bf48cd: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf48d3: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf48e5: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v5113;

    // 0x140bf491e: mov dword ptr [rbp - 0xe8], eax
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140bf4961: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v5261;

    // 0x140bf4968: cmp al, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf496f: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf497d: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v5319;

    // 0x140bf49b3: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v5381;

    // 0x140bf49e1: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf49f0: mov byte ptr [rbp - 0x16], al
    *(uint8_t*)0x7fff001fee1a = 0x0;

    // 0x140bf49f3: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf49fd: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5507;

    // 0x140bf4a82: cmp r14, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4a8b: mov dword ptr [rbp - 0x1c8], ecx
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x1;
    *(uint32_t*)0x7fff001fec68 = 0x1;

    // 0x140bf4a9e: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v5538;

    // 0x140bf4aca: mov qword ptr [rbp - 0x160], r13
    *(uint64_t*)0x7fff001fecd0 = v5634;

    // 0x140bf4add: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4ae6: mov dword ptr [rbp - 0x1c4], ecx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x1;
    *(uint32_t*)0x7fff001fec6c = 0x1;

    // 0x140bf4b22: cmp r11, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4b2d: mov dword ptr [rbp - 0x1c0], eax
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint8_t*)0x7fff001fec70 = 0x1;
    *(uint32_t*)0x7fff001fec70 = 0x1;

    // 0x140bf4b50: mov qword ptr [rbp - 0x130], rcx
    *(uint64_t*)0x7fff001fed00 = v5914;

    // 0x140bf4b72: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4b78: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4b81: mov qword ptr [rbp - 0x2e8], r10
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v6011;

    // 0x140bf4bb3: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v6091;

    // 0x140bf4bc5: mov dword ptr [rbp - 0x1bc], r10d
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint32_t*)0x7fff001fec74 = 0x0;

    // 0x140bf4bcc: cmp r10b, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4bd1: cmp r8b, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4bdd: mov dword ptr [rbp - 0x1b8], eax
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint8_t*)0x7fff001fec78 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x140bf4be8: mov dword ptr [rbp - 0x138], edx
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x140bf4bf1: mov qword ptr [rbp - 0x2f0], rax
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v6199;

    // 0x140bf4c39: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x140bf4c4d: mov dword ptr [rbp - 0x78], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x140bf4c5b: mov dword ptr [rbp - 0x120], r10d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x140bf4c62: cmp r10b, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4c67: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4c72: mov dword ptr [rbp - 0x194], eax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x140bf4c94: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x140bf4cc2: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4cd4: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4d03: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v6649;

    // 0x140bf4d28: mov byte ptr [rbp - 0x13], dl
    *(uint8_t*)0x7fff001fee1d = 0x0;

    // 0x140bf4d2b: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4d2f: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4d3b: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6764;

    // 0x140bf4d96: mov qword ptr [rbp - 0x118], r9
    *(uint64_t*)0x7fff001fed18 = v6883;

    // 0x140bf4d9d: cmp r9b, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4da3: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4daf: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v6941;

    // 0x140bf4de3: mov qword ptr [rbp - 0x2a8], rdx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v7003;

    // 0x140bf4e11: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4e1d: mov byte ptr [rbp - 0xc], dl
    *(uint8_t*)0x7fff001fee24 = 0x0;

    // 0x140bf4e20: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4e27: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v7129;

    // 0x140bf4e5b: mov qword ptr [rbp - 0x2c8], rsi
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v7193;

    // 0x140bf4e8a: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf4e98: mov byte ptr [rbp - 0xf], dl
    *(uint8_t*)0x7fff001fee21 = 0x0;

    // 0x140bf4e9b: cmp dl, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4ea2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7326;

    // 0x140bf4f2d: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4f33: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint8_t*)0x7fff001fed50 = 0x1;
    *(uint32_t*)0x7fff001fed50 = 0x1;

    // 0x140bf4f46: mov qword ptr [rbp - 0x278], r9
    *(uint8_t*)0x7fff001febbf = 0x0;
    *(uint8_t*)0x7fff001febbe = 0x0;
    *(uint8_t*)0x7fff001febbd = 0x0;
    *(uint8_t*)0x7fff001febbc = 0x0;
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint64_t*)0x7fff001febb8 = v7417;

    // 0x140bf4f6f: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v7462;

    // 0x140bf4f82: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4f88: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7600;

    // 0x140bf4fc7: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf4fcd: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x1;

    // 0x140bf4ffc: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf5001: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf5036: mov qword ptr [rbp - 0x2a0], rdi
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v7877;

    // 0x140bf504f: cmp sil, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf505b: mov dword ptr [rbp - 0x1a8], ecx
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = 0x0;
    *(uint32_t*)0x7fff001fec88 = 0x0;

    // 0x140bf5061: cmp cl, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf5069: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v7974;

    // 0x140bf5073: mov dword ptr [rbp - 0x1a4], eax
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint32_t*)0x7fff001fec8c = 0x0;

    // 0x140bf507e: mov dword ptr [rbp - 0x190], ecx
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x140bf50a6: mov qword ptr [rbp - 0x288], rcx
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint64_t*)0x7fff001feba8 = v8056;

    // 0x140bf50cc: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf50d7: mov byte ptr [rbp - 0xa], cl
    *(uint8_t*)0x7fff001fee26 = 0x0;

    // 0x140bf50da: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf50e9: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140bf5102: mov qword ptr [rbp - 0x280], r8
    *(uint8_t*)0x7fff001febb7 = 0x0;
    *(uint8_t*)0x7fff001febb6 = 0x0;
    *(uint8_t*)0x7fff001febb5 = 0x0;
    *(uint8_t*)0x7fff001febb4 = 0x0;
    *(uint8_t*)0x7fff001febb3 = 0x0;
    *(uint8_t*)0x7fff001febb2 = 0x0;
    *(uint8_t*)0x7fff001febb1 = 0x0;
    *(uint64_t*)0x7fff001febb0 = v8220;

    // 0x140bf5139: mov byte ptr [rbp - 0x14], al
    *(uint8_t*)0x7fff001fee1c = 0x0;

    // 0x140bf513c: cmp al, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf5142: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf5150: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x140bf5179: mov qword ptr [rbp - 0x290], rcx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v8417;

    // 0x140bf519b: mov byte ptr [rbp - 0x15], al
    *(uint8_t*)0x7fff001fee1b = 0x0;

    // 0x140bf519e: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf51a5: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf51c0: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8544;

    // 0x140bf51df: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = 0x0;
    *(uint8_t*)0x7fff001feb86 = 0x0;
    *(uint8_t*)0x7fff001feb85 = 0x0;
    *(uint8_t*)0x7fff001feb84 = 0x0;
    *(uint8_t*)0x7fff001feb83 = 0x0;
    *(uint8_t*)0x7fff001feb82 = 0x0;
    *(uint8_t*)0x7fff001feb81 = 0x0;
    *(uint64_t*)0x7fff001feb80 = v8590;

    // 0x140bf520b: mov byte ptr [rbp - 0xd], cl
    *(uint8_t*)0x7fff001fee23 = 0x0;

    // 0x140bf520e: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf5212: cmp dl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf522a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8716;

    // 0x140bf5245: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = 0x0;
    *(uint8_t*)0x7fff001feb76 = 0x0;
    *(uint8_t*)0x7fff001feb75 = 0x0;
    *(uint8_t*)0x7fff001feb74 = 0x0;
    *(uint8_t*)0x7fff001feb73 = 0x0;
    *(uint8_t*)0x7fff001feb72 = 0x0;
    *(uint8_t*)0x7fff001feb71 = 0x0;
    *(uint64_t*)0x7fff001feb70 = v8762;

    // 0x140bf526b: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf5278: mov byte ptr [rbp - 0xe], al
    *(uint8_t*)0x7fff001fee22 = 0x0;

    // 0x140bf527b: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf5292: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8891;

    // 0x140bf52ba: mov qword ptr [rbp - 0x298], rdx
    *(uint8_t*)0x7fff001feb9f = 0x0;
    *(uint8_t*)0x7fff001feb9e = 0x0;
    *(uint8_t*)0x7fff001feb9d = 0x0;
    *(uint8_t*)0x7fff001feb9c = 0x0;
    *(uint8_t*)0x7fff001feb9b = 0x0;
    *(uint8_t*)0x7fff001feb9a = 0x0;
    *(uint8_t*)0x7fff001feb99 = 0x0;
    *(uint64_t*)0x7fff001feb98 = v8946;

    // 0x140bf52e4: cmp al, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x140bf52f2: mov byte ptr [rbp - 0xb], cl
    *(uint8_t*)0x7fff001fee25 = 0x0;

    // 0x140bf52f5: cmp cl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf530c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9079;

    // 0x140bf5381: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf5389: mov dword ptr [rbp - 0x1b4], ecx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint32_t*)0x7fff001fec7c = 0x1;

    // 0x140bf53bb: mov qword ptr [rbp - 0x270], r9
    *(uint8_t*)0x7fff001febc7 = 0xe4;
    *(uint8_t*)0x7fff001febc6 = 0x1;
    *(uint8_t*)0x7fff001febc5 = 0x87;
    *(uint8_t*)0x7fff001febc4 = 0xc;
    *(uint8_t*)0x7fff001febc3 = 0x5e;
    *(uint8_t*)0x7fff001febc2 = 0xce;
    *(uint8_t*)0x7fff001febc1 = 0x30;
    *(uint64_t*)0x7fff001febc0 = v9193;

    // 0x140bf53d1: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf53d9: mov dword ptr [rbp - 0x1b0], ecx
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint8_t*)0x7fff001fec80 = 0x1;
    *(uint32_t*)0x7fff001fec80 = 0x1;

    // 0x140bf5418: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bf5423: mov dword ptr [rbp - 0x1ac], ecx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x1;
    *(uint32_t*)0x7fff001fec84 = 0x1;

    // 0x140bf544f: mov dword ptr [rbp - 0x18c], eax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint32_t*)0x7fff001feca4 = 0x1;

    // 0x140bf54b4: mov qword ptr [rbp - 0x338], rsi
    *(uint8_t*)0x7fff001feaff = 0xb8;
    *(uint8_t*)0x7fff001feafe = 0xb2;
    *(uint8_t*)0x7fff001feafd = 0x26;
    *(uint8_t*)0x7fff001feafc = 0xe9;
    *(uint8_t*)0x7fff001feafb = 0x1c;
    *(uint8_t*)0x7fff001feafa = 0x55;
    *(uint8_t*)0x7fff001feaf9 = 0x88;
    *(uint64_t*)0x7fff001feaf8 = v9571;

    // 0x140bf5574: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9784;

    // 0x140bf557f: mov qword ptr [rbp - 0x310], r15
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v9799;

    // 0x140bf55e0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x18496221a20e4408;

    // 0x140bf55f0: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v9918;

    // 0x140bf5640: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10018;

    // 0x140bf56af: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10147;

    // 0x140bf56c7: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10175;

    // 0x140bf56d8: cmp r8, rax
    *(bytes<0>*)<sym> = t288;

    // 0x140bf571b: cmp rsi, rax
    *(bytes<0>*)<sym> = t289;

    // 0x140bf575e: cmp rsi, rax
    *(bytes<0>*)<sym> = t290;

    // 0x140bf576f: mov byte ptr [rbp - 9], r12b
    *(uint8_t*)0x7fff001fee27 = t291;
    *(uint8_t*)0x7fff001fee27 = t291;

    // 0x140bf582c: movzx ecx, cl
    *(bytes<0>*)<sym> = t292;
    *(bytes<0>*)<sym> = t293;

    // 0x140bf582f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t294;
    *(uint8_t*)0x7fff001fedfe = t295;
    *(uint8_t*)0x7fff001fedfd = t296;
    *(uint8_t*)0x7fff001fedfc = t297;
    *(uint8_t*)0x7fff001fedfb = t298;
    *(uint8_t*)0x7fff001fedfa = t299;
    *(uint8_t*)0x7fff001fedf9 = t300;
    *(uint64_t*)0x7fff001fedf8 = v10575;

    // 0x140bf5847: mov qword ptr [rbp - 0x318], r14
    *(uint8_t*)0x7fff001feb1f = t301;
    *(uint8_t*)0x7fff001feb1e = t302;
    *(uint8_t*)0x7fff001feb1d = t303;
    *(uint8_t*)0x7fff001feb1c = t304;
    *(uint8_t*)0x7fff001feb1b = t305;
    *(uint8_t*)0x7fff001feb1a = t306;
    *(uint8_t*)0x7fff001feb19 = t307;
    *(uint64_t*)0x7fff001feb18 = v10601;

    // 0x140bf5856: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v10621;

    // 0x140bf589c: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = t308;
    *(uint8_t*)0x7fff001feb36 = t309;
    *(uint8_t*)0x7fff001feb35 = t310;
    *(uint8_t*)0x7fff001feb34 = t311;
    *(uint8_t*)0x7fff001feb33 = t312;
    *(uint8_t*)0x7fff001feb32 = t313;
    *(uint8_t*)0x7fff001feb31 = t314;
    *(uint64_t*)0x7fff001feb30 = v10693;

    // 0x140bf58c4: mov qword ptr [rbp - 0x308], rdi
    *(uint8_t*)0x7fff001feb2f = t315;
    *(uint8_t*)0x7fff001feb2e = t316;
    *(uint8_t*)0x7fff001feb2d = t317;
    *(uint8_t*)0x7fff001feb2c = t318;
    *(uint8_t*)0x7fff001feb2b = t319;
    *(uint8_t*)0x7fff001feb2a = t320;
    *(uint8_t*)0x7fff001feb29 = t321;
    *(uint64_t*)0x7fff001feb28 = v10733;

    // 0x140bf58ec: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = t322;
    *(uint8_t*)0x7fff001feb3e = t323;
    *(uint8_t*)0x7fff001feb3d = t324;
    *(uint8_t*)0x7fff001feb3c = t325;
    *(uint8_t*)0x7fff001feb3b = t326;
    *(uint8_t*)0x7fff001feb3a = t327;
    *(uint8_t*)0x7fff001feb39 = t328;
    *(uint64_t*)0x7fff001feb38 = v10773;

    // 0x140bf58fa: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10793;

    // 0x140bf5910: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10838;

    // 0x140bf5952: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v10904;

    // 0x140bf59ec: mov qword ptr [rbp - 0x170], r13
    *(uint8_t*)0x7fff001fecc7 = t329;
    *(uint8_t*)0x7fff001fecc6 = t330;
    *(uint8_t*)0x7fff001fecc5 = t331;
    *(uint8_t*)0x7fff001fecc4 = t332;
    *(uint8_t*)0x7fff001fecc3 = t333;
    *(uint8_t*)0x7fff001fecc2 = t334;
    *(uint8_t*)0x7fff001fecc1 = t335;
    *(uint64_t*)0x7fff001fecc0 = v11073;

    // 0x140bf5a26: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x67;
    *(uint8_t*)0x7fff001fecce = 0xc8;
    *(uint8_t*)0x7fff001feccd = 0xba;
    *(uint8_t*)0x7fff001feccc = 0x9b;
    *(uint8_t*)0x7fff001feccb = 0x35;
    *(uint8_t*)0x7fff001fecca = 0x68;
    *(uint8_t*)0x7fff001fecc9 = 0x25;
    *(uint64_t*)0x7fff001fecc8 = v11132;

    // 0x140bf5a78: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11236;

    // 0x140bf5a99: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x85;
    *(uint8_t*)0x7fff001fecd6 = 0x79;
    *(uint8_t*)0x7fff001fecd5 = 0x9b;
    *(uint8_t*)0x7fff001fecd4 = 0xc;
    *(uint8_t*)0x7fff001fecd3 = 0x48;
    *(uint8_t*)0x7fff001fecd2 = 0xac;
    *(uint8_t*)0x7fff001fecd1 = 0xd4;
    *(uint64_t*)0x7fff001fecd0 = v11286;

    // 0x140bf5ab2: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v11320;

    // 0x140bf5ac4: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xad;
    *(uint8_t*)0x7fff001fecde = 0x1e;
    *(uint8_t*)0x7fff001fecdd = 0x19;
    *(uint8_t*)0x7fff001fecdc = 0x8a;
    *(uint8_t*)0x7fff001fecdb = 0xef;
    *(uint8_t*)0x7fff001fecda = 0x2;
    *(uint8_t*)0x7fff001fecd9 = 0xd3;
    *(uint64_t*)0x7fff001fecd8 = v11350;

    // 0x140bf5ad2: mov eax, r10d
    *(bytes<0>*)<sym> = t336;

    // 0x140bf5ad5: and eax, 0x6bd332d
    *(bytes<0>*)<sym> = t337;

    // 0x140bf5ada: add eax, eax
    *(bytes<0>*)<sym> = t338;

    // 0x140bf5ae1: lea ebx, [r10 + rsi]
    *(bytes<0>*)<sym> = t339;

    // 0x140bf5aea: and ebx, ecx
    *(bytes<0>*)<sym> = t340;

    // 0x140bf5aec: neg eax
    *(bytes<0>*)<sym> = t341;

    // 0x140bf5aee: add eax, r10d
    *(bytes<0>*)<sym> = t342;

    // 0x140bf5af1: add eax, 0x16bd332d
    *(bytes<0>*)<sym> = t343;

    // 0x140bf5af6: and eax, ecx
    *(bytes<0>*)<sym> = t344;

    // 0x140bf5b0c: and ecx, 0x1ab3efe7
    *(bytes<0>*)<sym> = t345;

    // 0x140bf5b14: cmp ebx, esi
    *(bytes<0>*)<sym> = t346;

    // 0x140bf5b1c: cmp eax, ebx
    *(bytes<0>*)<sym> = t347;

    // 0x140bf5b22: add edx, edi
    *(bytes<0>*)<sym> = t348;

    // 0x140bf5b2a: lea r8d, [rdx + r9]
    *(bytes<0>*)<sym> = t349;

    // 0x140bf5b31: and ebx, r11d
    *(bytes<0>*)<sym> = t350;

    // 0x140bf5b34: sub r8d, ecx
    *(bytes<0>*)<sym> = t351;

    // 0x140bf5b37: sub r8d, esi
    *(bytes<0>*)<sym> = t352;

    // 0x140bf5b3a: and r11d, r8d
    *(bytes<0>*)<sym> = t353;

    // 0x140bf5b53: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = t354;

    // 0x140bf5b5f: cmp ebx, r9d
    *(bytes<0>*)<sym> = t355;

    // 0x140bf5b68: add ecx, esi
    *(bytes<0>*)<sym> = t356;

    // 0x140bf5b6a: neg ecx
    *(bytes<0>*)<sym> = t357;

    // 0x140bf5b6c: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t358;

    // 0x140bf5b78: cmp r11d, ebx
    *(bytes<0>*)<sym> = t359;

    // 0x140bf5ba6: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11724;

    // 0x140bf5c59: movzx ecx, dl
    *(bytes<0>*)<sym> = t360;
    *(bytes<0>*)<sym> = t361;

    // 0x140bf5d0e: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12108;

    // 0x140bf5d1b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t362;
    *(uint8_t*)0x7fff001fedde = t363;
    *(uint8_t*)0x7fff001feddd = t364;
    *(uint8_t*)0x7fff001feddc = t365;
    *(uint8_t*)0x7fff001feddb = t366;
    *(uint8_t*)0x7fff001fedda = t367;
    *(uint8_t*)0x7fff001fedd9 = t368;
    *(uint64_t*)0x7fff001fedd8 = v12128;

    // 0x140bf5d23: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12147;

    // 0x140bf5d2d: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t369;
    *(uint8_t*)0x7fff001fed1e = t370;
    *(uint8_t*)0x7fff001fed1d = t371;
    *(uint8_t*)0x7fff001fed1c = t372;
    *(uint8_t*)0x7fff001fed1b = t373;
    *(uint8_t*)0x7fff001fed1a = t374;
    *(uint8_t*)0x7fff001fed19 = t375;
    *(uint64_t*)0x7fff001fed18 = v12162;

    // 0x140bf5e68: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v12535;

    // 0x140bf5f89: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12888;

    // 0x140bf6713: mov dword ptr [rbp - 8], edi
    *(uint32_t*)0x7fff001fee28 = 0x1ff;

    // 0x140bf6ece: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t376;
    *(uint8_t*)0x7fff001fece6 = t377;
    *(uint8_t*)0x7fff001fece5 = t378;
    *(uint8_t*)0x7fff001fece4 = t379;
    *(uint8_t*)0x7fff001fece3 = t380;
    *(uint8_t*)0x7fff001fece2 = t381;
    *(uint8_t*)0x7fff001fece1 = t382;
    *(uint64_t*)0x7fff001fece0 = v17436;

    // 0x140bf6f30: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v17516;

    // 0x140bf6f7b: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v17596;

    // 0x140bf6f85: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v17615;

    // 0x140bf703b: movzx esi, al
    *(bytes<0>*)<sym> = t383;
    *(bytes<0>*)<sym> = t384;

    // 0x140bf7044: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17822;

    // 0x140bf705c: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v17852;

    // 0x140bf70dd: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v17978;

    // 0x140bf788f: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0xff;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xff;
    *(uint64_t*)0x7fff001feda8 = v20320;

    // 0x140bf7b39: mov dword ptr [rbp - 0x20], ecx
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140bf7c31: mov dword ptr [rbp - 0x44], ecx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x140bf7c46: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0xff;
    *(uint8_t*)0x7fff001feda6 = 0xff;
    *(uint8_t*)0x7fff001feda5 = 0xff;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0xff;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xff;
    *(uint64_t*)0x7fff001feda0 = v21482;

    // 0x140bf7d4f: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x1;

    // 0x140bf7e59: mov dword ptr [rbp - 0xd0], esi
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x140bf806d: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0xff;
    *(uint8_t*)0x7fff001fedb2 = 0xff;
    *(uint8_t*)0x7fff001fedb1 = 0xff;
    *(uint64_t*)0x7fff001fedb0 = v22764;

    // 0x140bf8087: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0xff;
    *(uint8_t*)0x7fff001fedba = 0xff;
    *(uint8_t*)0x7fff001fedb9 = 0xff;
    *(uint64_t*)0x7fff001fedb8 = v22823;

    // 0x140bf80e1: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = 0x6e;
    *(uint8_t*)0x7fff001fedde = 0xe;
    *(uint8_t*)0x7fff001feddd = 0xa;
    *(uint8_t*)0x7fff001feddc = 0xf6;
    *(uint8_t*)0x7fff001feddb = 0x27;
    *(uint8_t*)0x7fff001fedda = 0x85;
    *(uint8_t*)0x7fff001fedd9 = 0x70;
    *(uint64_t*)0x7fff001fedd8 = v22915;
```
