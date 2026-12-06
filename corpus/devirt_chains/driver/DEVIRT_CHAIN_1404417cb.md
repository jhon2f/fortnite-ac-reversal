# Devirtualized pseudocode — chain driver_1404417cb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404417cb` |
| seed | `0x29c5660058c883c1` |
| insns_emulated | `4000` |
| expected_insns | `1988` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25504` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1895 |
| raw mem_writes | 5605 |
| stmts after lifting | 3754 |
| constant-only writes before fold | 2181 |
| constant-only writes after fold  | 2181 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1579 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.67 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25506
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v3323 ^ v2403)
    t3 = (v3718 + v2055)
    t4 = (v3501 * v2057)
    t5 = (v6491 - v6483)
    t6 = (v6493 + v6425)
    t7 = (v6509 - v6483)
    t8 = (v6501 - v6523)
    t9 = (v6535 + v6527)
   t10 = (v6483 + v6523)
   t11 = (v6511 - v6523)
   t12 = (v6545 + v6563)
   t13 = (v6553 - v6563)
   t14 = (v6599 + v6567)
   t15 = (v6622 - v6624)
   t16 = (v6686 + v6624)
   t17 = zext<?>(v6713)
   t18 = zext<?>(v6721)
   t19 = zext<?>(v6736)
   t20 = zext<?>(v6739)
   t21 = zext<?>(v6747)
   t22 = (v6762 >> 0x1b)
   t23 = zext<?>(v6771)
   t24 = zext<?>(v6774)
   t25 = zext<?>(v6791)
   t26 = zext<?>(v6794)
   t27 = concat(0x0, (((~(v6828) & ~(v6832)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v6846)
   t29 = zext<?>(v6862)
   t30 = zext<?>(v6871)
   t31 = (v6863 << 0x1b)
   t32 = (v6711 >> 0x36)
   t33 = zext<?>(v6909)
   t34 = concat(0x0, (((~(v6991) & ~(v6995)) == 1) ? 0x1 : 0x0))
   t35 = zext<?>(v7040)
   t36 = zext<?>(v7049)
   t37 = concat(0x0, ((v7070 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v7074)
   t39 = zext<?>(v7082)
   t40 = zext<?>(v7090)
   t41 = zext<?>(v7099)
   t42 = zext<?>(v7116)
   t43 = (v7125 & v6886)
   t44 = (v7117 << 0x36)
   t45 = (v7127 | v7134)
   t46 = (v7148 - v7141)
   t47 = (v7158 + v7141)
   t48 = (v7438 + v3722)
   t49 = (v9095 * v9082)
   t50 = (v9103 ^ v9101)
   t51 = (v9105 * v9101)
   t52 = (v9116 >> 0x3c)
   t53 = (v9125 >> 0x20)
   t54 = (v9127 >> (zext<64>(extract<7:0>(v9118)) & 0x3f))
   t55 = (v9143 ^ v9141)
   t56 = (v9145 * v9141)
   t57 = (v9156 >> 0x3c)
   t58 = (v9165 >> 0x20)
   t59 = (v9167 >> (zext<64>(extract<7:0>(v9158)) & 0x3f))
   t60 = (v9134 ^ v9112)
   t61 = (v9181 * v9101)
   t62 = (v9174 ^ v9152)
   t63 = (v9192 * v9141)
   t64 = (v9199 ^ v9188)
   t65 = (v9210 + v9203)
   t66 = (v9222 ^ v9220)
   t67 = (v9224 * v9220)
   t68 = (v9235 >> 0x3c)
   t69 = (v9244 >> 0x20)
   t70 = (v9246 >> (zext<64>(extract<7:0>(v9237)) & 0x3f))
   t71 = (v9253 ^ v9231)
   t72 = (v9260 * v9220)
   t73 = (v9267 ^ v9188)
   t74 = (v9278 ^ v9271)
   t75 = (v9289 ^ v9287)
   t76 = (v9302 * v9287)
   t77 = (v9313 >> 0x3c)
   t78 = (v9322 >> 0x20)
   t79 = (v9324 >> (zext<64>(extract<7:0>(v9315)) & 0x3f))
   t80 = (v9331 ^ v9309)
   t81 = (v9338 * v9287)
   t82 = (v9345 ^ v9188)
   t83 = (v9356 ^ v9349)
   t84 = (v9358 | v9280)
   t85 = concat(0x0, ((v9377 == 1) ? 0x1 : 0x0))
   t86 = (v9383 ^ v9381)
   t87 = (v9385 * v9381)
   t88 = (v9396 >> 0x3c)
   t89 = (v9405 >> 0x20)
   t90 = (v9407 >> (zext<64>(extract<7:0>(v9398)) & 0x3f))
   t91 = (v9414 ^ v9392)
   t92 = (v9421 * v9381)
   t93 = (v9428 ^ v9188)
   t94 = concat(0x0, ((v9454 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v9502)
   t96 = (v9212 * v9503)
   t97 = (v9587 - v9552)
   t98 = (v9539 - v9601)
   t99 = (v9617 + v9609)
  t100 = (v10027 - v10019)
  t101 = (v10048 + v10029)
  t102 = (v10271 - v10269)
  t103 = (v10612 - v10619)
  t104 = (v10647 + v10639)
  t105 = (v10735 - v10619)
  t106 = (v10784 + v10776)
  t107 = (v10269 + v10307)
  t108 = (v10818 + v10810)
  t109 = (v10923 * v10913)
  t110 = (v10875 ^ v10387)
  t111 = (v10954 >> 0x3b)
  t112 = (v10961 - v10929)
  t113 = (v10913 - v10982)
  t114 = (v10346 - v10929)
  t115 = (v11122 - v11124)
  t116 = (v11143 * v11126)
  t117 = (v11158 - v11124)
  t118 = (v11165 - v11150)
  t119 = (v11181 + v11173)
  t120 = (v11150 + v11124)
  t121 = (v11154 - v11150)
  t122 = zext<?>(v11250)
  t123 = zext<?>(v11258)
  t124 = zext<?>(v11282)
  t125 = (v11317 >> 0x1f)
  t126 = zext<?>(v11326)
  t127 = zext<?>(v11329)
  t128 = concat(0x0, (((~(v11346) & ~(v11350)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (((~(v11363) & ~(v11367)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v11371)
  t131 = zext<?>(v11382)
  t132 = zext<?>(v11390)
  t133 = zext<?>(v11399)
  t134 = zext<?>(v11408)
  t135 = (v11400 << 0x1f)
  t136 = (v11248 >> 0x3e)
  t137 = concat(0x0, extract<7:0>(v11430))
  t138 = concat(extract<63:8>(v11283), (((~(v11455) & ~(v11459)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v11463)
  t140 = concat(extract<63:8>(v11416), ((v11477 == 1) ? 0x1 : 0x0))
  t141 = concat(0x0, ((((~(v11346) & ~(v11350)) == 1) ? 0x1 : 0x0) & ((v11477 == 1) ? 0x1 : 0x0)))
  t142 = concat(0x0, (((((~(v11346) & ~(v11350)) == 1) ? 0x1 : 0x0) & ((v11477 == 1) ? 0x1 : 0x0)) | (((~(v11455) & ~(v11459)) == 1) ? 0x1 : 0x0)))
  t143 = concat(0x0, (((~(v11497) & ~(v11501)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v11544)
  t145 = zext<?>(v11553)
  t146 = concat(extract<63:8>(v11554), ((v11567 == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, (extract<7:0>(v11430) + (((((~(v11346) & ~(v11350)) == 1) ? 0x1 : 0x0) & ((v11477 == 1) ? 0x1 : 0x0)) | (((~(v11455) & ~(v11459)) == 1) ? 0x1 : 0x0))))
  t148 = concat(0x0, ((((~(v11363) & ~(v11367)) == 1) ? 0x1 : 0x0) & ((v11567 == 1) ? 0x1 : 0x0)))
  t149 = concat(0x0, (((((~(v11363) & ~(v11367)) == 1) ? 0x1 : 0x0) & ((v11567 == 1) ? 0x1 : 0x0)) | (((~(v11497) & ~(v11501)) == 1) ? 0x1 : 0x0)))
  t150 = concat(0x0, ((((((~(v11363) & ~(v11367)) == 1) ? 0x1 : 0x0) & ((v11567 == 1) ? 0x1 : 0x0)) | (((~(v11497) & ~(v11501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11430)))
  t151 = concat(0x0, ((extract<7:0>(v11430) + (((((~(v11346) & ~(v11350)) == 1) ? 0x1 : 0x0) & ((v11477 == 1) ? 0x1 : 0x0)) | (((~(v11455) & ~(v11459)) == 1) ? 0x1 : 0x0))) - ((((((~(v11363) & ~(v11367)) == 1) ? 0x1 : 0x0) & ((v11567 == 1) ? 0x1 : 0x0)) | (((~(v11497) & ~(v11501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11430))))
  t152 = (v11617 & v11423)
  t153 = zext<?>(v11627)
  t154 = (v11628 << 0x3e)
  t155 = (v11619 | v11630)
  t156 = (v11644 * v9082)
  t157 = (v11650 - v11637)
  t158 = (v11711 * v11652)
  t159 = (v11718 + v11637)
  t160 = zext<?>(v11781)
  t161 = (v11782 ^ v11773)
  t162 = (v11784 & v11754)
  t163 = (v11821 * v11802)
  t164 = (v11791 - v11838)
  t165 = (v11878 * v11709)
  t166 = (v11901 + v11886)
  t167 = (v12117 - v12121)
  t168 = (v12131 + v12123)
  t169 = (v12106 - v12147)
  t170 = (v12163 + v12155)
  t171 = (v12306 - v12147)
  t172 = (v12316 + v12324)
  t173 = (v12338 - v12147)
  t174 = (v12364 + v12356)
  t175 = (v12384 + v12376)
  t176 = (v12417 * v12419)
  t177 = (v12433 + v12425)
  t178 = (v12466 + v12458)
  t179 = (v12501 + v12493)
  t180 = (v12617 - v12147)
  t181 = (v12671 + v12663)
  t182 = (v12731 - v12727)
  t183 = (v12757 - v12727)
  t184 = (v12779 + v12787)
  t185 = (v12973 + v12981)
  t186 = (v12421 + v7927)
  t187 = (v13051 + v13043)
  t188 = (v13053 + v10843)
  t189 = (v13237 * v13235)
  t190 = (v13243 >> 0x20)
  t191 = (v13252 >> 0x3c)
  t192 = (v13245 >> (zext<64>(extract<7:0>(v13254)) & 0x3f))
  t193 = (v13261 ^ v13239)
  t194 = (v13270 * v13235)
  t195 = (v13277 ^ v13231)
  t196 = (v13233 << 0x30)
  t197 = (v13288 | v13127)
  t198 = (v13302 * v13281)
  t199 = -(v13304)
  t200 = (v13320 * v13281)
  t201 = (v13326 ^ v13231)
  t202 = (v13328 ^ v13322)
  t203 = (v13342 * v13281)
  t204 = (v13348 - v13344)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2050)
  t213 = extract<55:48>(v2050)
  t214 = extract<47:40>(v2050)
  t215 = extract<39:32>(v2050)
  t216 = extract<31:24>(v2050)
  t217 = extract<23:16>(v2050)
  t218 = extract<15:8>(v2050)
  t219 = extract<63:56>(v2054)
  t220 = extract<55:48>(v2054)
  t221 = extract<47:40>(v2054)
  t222 = extract<39:32>(v2054)
  t223 = extract<31:24>(v2054)
  t224 = extract<23:16>(v2054)
  t225 = extract<15:8>(v2054)
  t226 = extract<63:56>(v2058)
  t227 = extract<55:48>(v2058)
  t228 = extract<47:40>(v2058)
  t229 = extract<39:32>(v2058)
  t230 = extract<31:24>(v2058)
  t231 = extract<23:16>(v2058)
  t232 = extract<15:8>(v2058)
  t233 = extract<63:56>(v2056)
  t234 = extract<55:48>(v2056)
  t235 = extract<47:40>(v2056)
  t236 = extract<39:32>(v2056)
  t237 = extract<31:24>(v2056)
  t238 = extract<23:16>(v2056)
  t239 = extract<15:8>(v2056)
  t240 = extract<63:56>(v2051)
  t241 = extract<55:48>(v2051)
  t242 = extract<47:40>(v2051)
  t243 = extract<39:32>(v2051)
  t244 = extract<31:24>(v2051)
  t245 = extract<23:16>(v2051)
  t246 = extract<15:8>(v2051)
  t247 = extract<63:56>(v2053)
  t248 = extract<55:48>(v2053)
  t249 = extract<47:40>(v2053)
  t250 = extract<39:32>(v2053)
  t251 = extract<31:24>(v2053)
  t252 = extract<23:16>(v2053)
  t253 = extract<15:8>(v2053)
  t254 = extract<63:56>(v2055)
  t255 = extract<55:48>(v2055)
  t256 = extract<47:40>(v2055)
  t257 = extract<39:32>(v2055)
  t258 = extract<31:24>(v2055)
  t259 = extract<23:16>(v2055)
  t260 = extract<15:8>(v2055)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2403)
  t269 = extract<55:48>(v2403)
  t270 = extract<47:40>(v2403)
  t271 = extract<39:32>(v2403)
  t272 = extract<31:24>(v2403)
  t273 = extract<23:16>(v2403)
  t274 = extract<15:8>(v2403)
  t275 = extract<63:56>(v2059)
  t276 = extract<55:48>(v2059)
  t277 = extract<47:40>(v2059)
  t278 = extract<39:32>(v2059)
  t279 = extract<31:24>(v2059)
  t280 = extract<23:16>(v2059)
  t281 = extract<15:8>(v2059)
  t282 = extract<63:56>(v2049)
  t283 = extract<55:48>(v2049)
  t284 = extract<47:40>(v2049)
  t285 = extract<39:32>(v2049)
  t286 = extract<31:24>(v2049)
  t287 = extract<23:16>(v2049)
  t288 = extract<15:8>(v2049)
  t289 = extract<63:56>(v3698)
  t290 = extract<55:48>(v3698)
  t291 = extract<47:40>(v3698)
  t292 = extract<39:32>(v3698)
  t293 = extract<31:24>(v3698)
  t294 = extract<23:16>(v3698)
  t295 = extract<15:8>(v3698)
  t296 = extract<63:56>(v3722)
  t297 = extract<55:48>(v3722)
  t298 = extract<47:40>(v3722)
  t299 = extract<39:32>(v3722)
  t300 = extract<31:24>(v3722)
  t301 = extract<23:16>(v3722)
  t302 = extract<15:8>(v3722)
  t303 = extract<63:56>(v3741)
  t304 = extract<55:48>(v3741)
  t305 = extract<47:40>(v3741)
  t306 = extract<39:32>(v3741)
  t307 = extract<31:24>(v3741)
  t308 = extract<23:16>(v3741)
  t309 = extract<15:8>(v3741)
  t310 = extract<63:56>(v4671)
  t311 = extract<55:48>(v4671)
  t312 = extract<47:40>(v4671)
  t313 = extract<39:32>(v4671)
  t314 = extract<31:24>(v4671)
  t315 = extract<23:16>(v4671)
  t316 = extract<15:8>(v4671)
  t317 = extract<63:56>(v4684)
  t318 = extract<55:48>(v4684)
  t319 = extract<47:40>(v4684)
  t320 = extract<39:32>(v4684)
  t321 = extract<31:24>(v4684)
  t322 = extract<23:16>(v4684)
  t323 = extract<15:8>(v4684)
  t324 = extract<63:56>(v4697)
  t325 = extract<55:48>(v4697)
  t326 = extract<47:40>(v4697)
  t327 = extract<39:32>(v4697)
  t328 = extract<31:24>(v4697)
  t329 = extract<23:16>(v4697)
  t330 = extract<15:8>(v4697)
  t331 = extract<63:56>(v4710)
  t332 = extract<55:48>(v4710)
  t333 = extract<47:40>(v4710)
  t334 = extract<39:32>(v4710)
  t335 = extract<31:24>(v4710)
  t336 = extract<23:16>(v4710)
  t337 = extract<15:8>(v4710)
  t338 = extract<63:56>(v4723)
  t339 = extract<55:48>(v4723)
  t340 = extract<47:40>(v4723)
  t341 = extract<39:32>(v4723)
  t342 = extract<31:24>(v4723)
  t343 = extract<23:16>(v4723)
  t344 = extract<15:8>(v4723)
  t345 = extract<63:56>(v4736)
  t346 = extract<55:48>(v4736)
  t347 = extract<47:40>(v4736)
  t348 = extract<39:32>(v4736)
  t349 = extract<31:24>(v4736)
  t350 = extract<23:16>(v4736)
  t351 = extract<15:8>(v4736)
  t352 = extract<63:56>(v6603)
  t353 = extract<55:48>(v6603)
  t354 = extract<47:40>(v6603)
  t355 = extract<39:32>(v6603)
  t356 = extract<31:24>(v6603)
  t357 = extract<23:16>(v6603)
  t358 = extract<15:8>(v6603)
  t359 = extract<63:56>(v6690)
  t360 = extract<55:48>(v6690)
  t361 = extract<47:40>(v6690)
  t362 = extract<39:32>(v6690)
  t363 = extract<31:24>(v6690)
  t364 = extract<23:16>(v6690)
  t365 = extract<15:8>(v6690)
  t366 = extract<31:0>(v6711)
  t367 = (v6736 & 0x7ffffff)
  t368 = (v6721 & 0x7ffffff)
  t369 = extract<31:0>(v6764)
  t370 = (v6771 & 0x7ffffff)
  t371 = -(v6747)
  t372 = (v6791 & 0x7ffffff)
  t373 = -(extract<31:0>(v6834))
  t374 = (0x7ffffff & v6862)
  t375 = extract<31:0>(v6900)
  t376 = (v6871 - v6846)
  t377 = extract<63:56>(v7012)
  t378 = extract<55:48>(v7012)
  t379 = extract<47:40>(v7012)
  t380 = extract<39:32>(v7012)
  t381 = extract<31:24>(v7012)
  t382 = extract<23:16>(v7012)
  t383 = extract<15:8>(v7012)
  t384 = extract<63:56>(v7025)
  t385 = extract<55:48>(v7025)
  t386 = extract<47:40>(v7025)
  t387 = extract<39:32>(v7025)
  t388 = extract<31:24>(v7025)
  t389 = extract<23:16>(v7025)
  t390 = extract<15:8>(v7025)
  t391 = (v6794 + extract<31:0>(v6834))
  t392 = -(v7040)
  t393 = (v7049 & 0x7ffffff)
  t394 = (extract<31:0>(v7072) & extract<31:0>(v6834))
  t395 = (v7074 | extract<31:0>(v7038))
  t396 = (v7082 + v6909)
  t397 = (v7099 - v7090)
  t398 = extract<63:56>(v7162)
  t399 = extract<55:48>(v7162)
  t400 = extract<47:40>(v7162)
  t401 = extract<39:32>(v7162)
  t402 = extract<31:24>(v7162)
  t403 = extract<23:16>(v7162)
  t404 = extract<15:8>(v7162)
  t405 = extract<63:56>(v7503)
  t406 = extract<55:48>(v7503)
  t407 = extract<47:40>(v7503)
  t408 = extract<39:32>(v7503)
  t409 = extract<31:24>(v7503)
  t410 = extract<23:16>(v7503)
  t411 = extract<15:8>(v7503)
  t412 = extract<63:56>(v7522)
  t413 = extract<55:48>(v7522)
  t414 = extract<47:40>(v7522)
  t415 = extract<39:32>(v7522)
  t416 = extract<31:24>(v7522)
  t417 = extract<23:16>(v7522)
  t418 = extract<15:8>(v7522)
  t419 = extract<63:56>(v7551)
  t420 = extract<55:48>(v7551)
  t421 = extract<47:40>(v7551)
  t422 = extract<39:32>(v7551)
  t423 = extract<31:24>(v7551)
  t424 = extract<23:16>(v7551)
  t425 = extract<15:8>(v7551)
  t426 = extract<63:56>(v7887)
  t427 = extract<55:48>(v7887)
  t428 = extract<47:40>(v7887)
  t429 = extract<39:32>(v7887)
  t430 = extract<31:24>(v7887)
  t431 = extract<23:16>(v7887)
  t432 = extract<15:8>(v7887)
  t433 = extract<63:56>(v9082)
  t434 = extract<55:48>(v9082)
  t435 = extract<47:40>(v9082)
  t436 = extract<39:32>(v9082)
  t437 = extract<31:24>(v9082)
  t438 = extract<23:16>(v9082)
  t439 = extract<15:8>(v9082)
  t440 = extract<63:56>(v9097)
  t441 = extract<55:48>(v9097)
  t442 = extract<47:40>(v9097)
  t443 = extract<39:32>(v9097)
  t444 = extract<31:24>(v9097)
  t445 = extract<23:16>(v9097)
  t446 = extract<15:8>(v9097)
  t447 = (v9432 - v9439)
  t448 = (extract<31:0>(v9458) & extract<31:0>(v9379))
  t449 = extract<63:56>(v9503)
  t450 = extract<55:48>(v9503)
  t451 = extract<47:40>(v9503)
  t452 = extract<39:32>(v9503)
  t453 = extract<31:24>(v9502)
  t454 = extract<23:16>(v9502)
  t455 = extract<15:8>(v9502)
  t456 = extract<63:56>(v10019)
  t457 = extract<55:48>(v10019)
  t458 = extract<47:40>(v10019)
  t459 = extract<39:32>(v10019)
  t460 = extract<31:24>(v10019)
  t461 = extract<23:16>(v10019)
  t462 = extract<15:8>(v10019)
  t463 = extract<63:56>(v10320)
  t464 = extract<55:48>(v10320)
  t465 = extract<47:40>(v10320)
  t466 = extract<39:32>(v10320)
  t467 = extract<31:24>(v10320)
  t468 = extract<23:16>(v10320)
  t469 = extract<15:8>(v10320)
  t470 = extract<63:56>(v10333)
  t471 = extract<55:48>(v10333)
  t472 = extract<47:40>(v10333)
  t473 = extract<39:32>(v10333)
  t474 = extract<31:24>(v10333)
  t475 = extract<23:16>(v10333)
  t476 = extract<15:8>(v10333)
  t477 = extract<63:56>(v10348)
  t478 = extract<55:48>(v10348)
  t479 = extract<47:40>(v10348)
  t480 = extract<39:32>(v10348)
  t481 = extract<31:24>(v10348)
  t482 = extract<23:16>(v10348)
  t483 = extract<15:8>(v10348)
  t484 = extract<63:56>(v10361)
  t485 = extract<55:48>(v10361)
  t486 = extract<47:40>(v10361)
  t487 = extract<39:32>(v10361)
  t488 = extract<31:24>(v10361)
  t489 = extract<23:16>(v10361)
  t490 = extract<15:8>(v10361)
  t491 = extract<63:56>(v10374)
  t492 = extract<55:48>(v10374)
  t493 = extract<47:40>(v10374)
  t494 = extract<39:32>(v10374)
  t495 = extract<31:24>(v10374)
  t496 = extract<23:16>(v10374)
  t497 = extract<15:8>(v10374)
  t498 = extract<63:56>(v10387)
  t499 = extract<55:48>(v10387)
  t500 = extract<47:40>(v10387)
  t501 = extract<39:32>(v10387)
  t502 = extract<31:24>(v10387)
  t503 = extract<23:16>(v10387)
  t504 = extract<15:8>(v10387)
  t505 = extract<63:56>(v10400)
  t506 = extract<55:48>(v10400)
  t507 = extract<47:40>(v10400)
  t508 = extract<39:32>(v10400)
  t509 = extract<31:24>(v10400)
  t510 = extract<23:16>(v10400)
  t511 = extract<15:8>(v10400)
  t512 = extract<63:56>(v10413)
  t513 = extract<55:48>(v10413)
  t514 = extract<47:40>(v10413)
  t515 = extract<39:32>(v10413)
  t516 = extract<31:24>(v10413)
  t517 = extract<23:16>(v10413)
  t518 = extract<15:8>(v10413)
  t519 = extract<63:56>(v10843)
  t520 = extract<55:48>(v10843)
  t521 = extract<47:40>(v10843)
  t522 = extract<39:32>(v10843)
  t523 = extract<31:24>(v10843)
  t524 = extract<23:16>(v10843)
  t525 = extract<15:8>(v10843)
  t526 = extract<63:56>(v11227)
  t527 = extract<55:48>(v11227)
  t528 = extract<47:40>(v11227)
  t529 = extract<39:32>(v11227)
  t530 = extract<31:24>(v11227)
  t531 = extract<23:16>(v11227)
  t532 = extract<15:8>(v11227)
  t533 = extract<31:0>(v11248)
  t534 = (v11258 & 0x7fffffff)
  t535 = extract<31:0>(v11319)
  t536 = -(v11282)
  t537 = (v11326 + extract<31:0>(v11352))
  t538 = (v11371 & 0x7fffffff)
  t539 = (v11371 - v11329)
  t540 = (v11390 - extract<31:0>(v11369))
  t541 = (0x7fffffff & v11399)
  t542 = -(v11382)
  t543 = (extract<31:0>(v11319) + extract<31:0>(v11352))
  t544 = (v11463 & 0x7fffffff)
  t545 = (v11408 - v11382)
  t546 = extract<63:56>(v11505)
  t547 = extract<55:48>(v11505)
  t548 = extract<47:40>(v11505)
  t549 = extract<39:32>(v11505)
  t550 = extract<31:24>(v11505)
  t551 = extract<23:16>(v11505)
  t552 = extract<15:8>(v11505)
  t553 = extract<63:56>(v11114)
  t554 = extract<55:48>(v11114)
  t555 = extract<47:40>(v11114)
  t556 = extract<39:32>(v11114)
  t557 = extract<31:24>(v11114)
  t558 = extract<23:16>(v11114)
  t559 = extract<15:8>(v11114)
  t560 = extract<63:56>(v11529)
  t561 = extract<55:48>(v11529)
  t562 = extract<47:40>(v11529)
  t563 = extract<39:32>(v11529)
  t564 = extract<31:24>(v11529)
  t565 = extract<23:16>(v11529)
  t566 = extract<15:8>(v11529)
  t567 = (v11329 + extract<31:0>(v11369))
  t568 = -(v11544)
  t569 = (v11553 & 0x7fffffff)
  t570 = ((extract<7:0>(v11430) + (((((~(v11346) & ~(v11350)) == 1) ? 0x1 : 0x0) & ((v11477 == 1) ? 0x1 : 0x0)) | (((~(v11455) & ~(v11459)) == 1) ? 0x1 : 0x0))) - ((((((~(v11363) & ~(v11367)) == 1) ? 0x1 : 0x0) & ((v11567 == 1) ? 0x1 : 0x0)) | (((~(v11497) & ~(v11501)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v11430)))
  t571 = zext<?>(v11626)
  t572 = extract<63:56>(v11722)
  t573 = extract<55:48>(v11722)
  t574 = extract<47:40>(v11722)
  t575 = extract<39:32>(v11722)
  t576 = extract<31:24>(v11722)
  t577 = extract<23:16>(v11722)
  t578 = extract<15:8>(v11722)
  t579 = extract<31:0>(v10387)
  t580 = extract<63:56>(v11802)
  t581 = extract<55:48>(v11802)
  t582 = extract<47:40>(v11802)
  t583 = extract<39:32>(v11802)
  t584 = extract<31:24>(v11802)
  t585 = extract<23:16>(v11802)
  t586 = extract<15:8>(v11802)
  t587 = extract<63:56>(v11823)
  t588 = extract<55:48>(v11823)
  t589 = extract<47:40>(v11823)
  t590 = extract<39:32>(v11823)
  t591 = extract<31:24>(v11823)
  t592 = extract<23:16>(v11823)
  t593 = extract<15:8>(v11823)
  t594 = extract<63:56>(v11838)
  t595 = extract<55:48>(v11838)
  t596 = extract<47:40>(v11838)
  t597 = extract<39:32>(v11838)
  t598 = extract<31:24>(v11838)
  t599 = extract<23:16>(v11838)
  t600 = extract<15:8>(v11838)
  t601 = extract<63:56>(v11886)
  t602 = extract<55:48>(v11886)
  t603 = extract<47:40>(v11886)
  t604 = extract<39:32>(v11886)
  t605 = extract<31:24>(v11886)
  t606 = extract<23:16>(v11886)
  t607 = extract<15:8>(v11886)
  t608 = extract<63:56>(v12685)
  t609 = extract<55:48>(v12685)
  t610 = extract<47:40>(v12685)
  t611 = extract<39:32>(v12685)
  t612 = extract<31:24>(v12685)
  t613 = extract<23:16>(v12685)
  t614 = extract<15:8>(v12685)
  t615 = extract<63:56>(v12706)
  t616 = extract<55:48>(v12706)
  t617 = extract<47:40>(v12706)
  t618 = extract<39:32>(v12706)
  t619 = extract<31:24>(v12706)
  t620 = extract<23:16>(v12706)
  t621 = extract<15:8>(v12706)
  t622 = extract<63:56>(v12847)
  t623 = extract<55:48>(v12847)
  t624 = extract<47:40>(v12847)
  t625 = extract<39:32>(v12847)
  t626 = extract<31:24>(v12847)
  t627 = extract<23:16>(v12847)
  t628 = extract<15:8>(v12847)
  t629 = extract<63:56>(v13109)
  t630 = extract<55:48>(v13109)
  t631 = extract<47:40>(v13109)
  t632 = extract<39:32>(v13109)
  t633 = extract<31:24>(v13109)
  t634 = extract<23:16>(v13109)
  t635 = extract<15:8>(v13109)
  t636 = extract<63:56>(v13117)
  t637 = extract<55:48>(v13117)
  t638 = extract<47:40>(v13117)
  t639 = extract<39:32>(v13117)
  t640 = extract<31:24>(v13117)
  t641 = extract<23:16>(v13117)
  t642 = extract<15:8>(v13117)
  t643 = extract<63:56>(v13149)
  t644 = extract<55:48>(v13149)
  t645 = extract<47:40>(v13149)
  t646 = extract<39:32>(v13149)
  t647 = extract<31:24>(v13149)
  t648 = extract<23:16>(v13149)
  t649 = extract<15:8>(v13149)
  t650 = extract<63:56>(v13147)
  t651 = extract<55:48>(v13147)
  t652 = extract<47:40>(v13147)
  t653 = extract<39:32>(v13147)
  t654 = extract<31:24>(v13147)
  t655 = extract<23:16>(v13147)
  t656 = extract<15:8>(v13147)
  t657 = extract<7:0>(v13295)
  t658 = (0x2 * extract<7:0>(v13295))
  t659 = (0x3 * extract<7:0>(v13295))
  t660 = (0x4 * extract<7:0>(v13295))
  t661 = (0x5 * extract<7:0>(v13295))
  t662 = (0x6 * extract<7:0>(v13295))
  t663 = (0x7 * extract<7:0>(v13295))
  t664 = (0x8 * extract<7:0>(v13295))
  t665 = (0x9 * extract<7:0>(v13295))
  t666 = (0xa * extract<7:0>(v13295))
  t667 = (0xb * extract<7:0>(v13295))
  t668 = (0xc * extract<7:0>(v13295))
  t669 = (0xd * extract<7:0>(v13295))
  t670 = (0xe * extract<7:0>(v13295))
  t671 = (0xf * extract<7:0>(v13295))
  t672 = (0x10 * extract<7:0>(v13295))
  t673 = (0x11 * extract<7:0>(v13295))
  t674 = (0x12 * extract<7:0>(v13295))
  t675 = (0x13 * extract<7:0>(v13295))
  t676 = (0x14 * extract<7:0>(v13295))
  t677 = (0x15 * extract<7:0>(v13295))
  t678 = (0x16 * extract<7:0>(v13295))
  t679 = (0x17 * extract<7:0>(v13295))
  t680 = (0x18 * extract<7:0>(v13295))
  t681 = (0x19 * extract<7:0>(v13295))
  t682 = (0x1a * extract<7:0>(v13295))
  t683 = (0x1b * extract<7:0>(v13295))
  t684 = (0x1c * extract<7:0>(v13295))
  t685 = (0x1d * extract<7:0>(v13295))
  t686 = (0x1e * extract<7:0>(v13295))
  t687 = (0x1f * extract<7:0>(v13295))
  t688 = (0x20 * extract<7:0>(v13295))
  t689 = (0x21 * extract<7:0>(v13295))
  t690 = (0x22 * extract<7:0>(v13295))
  t691 = (0x23 * extract<7:0>(v13295))
  t692 = (0x24 * extract<7:0>(v13295))
  t693 = (0x25 * extract<7:0>(v13295))
  t694 = (0x26 * extract<7:0>(v13295))
  t695 = (0x27 * extract<7:0>(v13295))
  t696 = (0x28 * extract<7:0>(v13295))
  t697 = (0x29 * extract<7:0>(v13295))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140181104: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142744531: mov rbp, rsp
    rbp = v2770;

    // 0x14274453b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142744547: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x14274454f: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x14274458f: mov rax, rcx
    rax = v2865;

    // 0x1427445a0: mov rcx, r14
    rcx = v2882;

    // 0x1427445b3: imul rdx, rax
    rdx = v2902;

    // 0x1427445e4: mov rax, rsi
    rax = v2970;

    // 0x1427445f5: mov rdi, r10
    rdi = v2805;

    // 0x1427445f8: xor rdi, rsi
    rdi = v2985;

    // 0x1427445ff: mov rcx, rdi
    rcx = v2996;

    // 0x142744606: mov r8, rdi
    r8 = v2996;

    // 0x142744617: mov r9, r8
    r9 = v3032;

    // 0x142744624: mov r8, r10
    r8 = v2805;

    // 0x142744627: xor r8, rdi
    r8 = v3038;

    // 0x14274462e: mov rcx, r8
    rcx = v3049;

    // 0x142744635: mov rsi, r8
    rsi = v3049;

    // 0x142744649: mov r11, r9
    r11 = v3036;

    // 0x142744656: mov r8, r10
    r8 = v2805;

    // 0x142744659: xor r8, rdi
    r8 = v3098;

    // 0x142744660: mov rcx, r8
    rcx = v3109;

    // 0x142744667: mov r9, r8
    r9 = v3109;

    // 0x14274469c: sete bl
    rbx = t1;

    // 0x1427446ad: mov rdi, r10
    rdi = v2805;

    // 0x1427446b0: xor rdi, rsi
    rdi = v3194;

    // 0x1427446b7: mov rcx, rdi
    rcx = v3216;

    // 0x1427446be: mov r8, rdi
    r8 = v3216;

    // 0x1427446cf: and bl, al
    rbx = t1;

    // 0x14274470f: mov rbx, rsi
    rbx = v3315;

    // 0x142744720: mov r8, r13
    r8 = v3325;

    // 0x142744723: xor r8, rsi
    r8 = v3327;

    // 0x14274472a: mov rcx, r8
    rcx = v3338;

    // 0x142744731: mov rdi, r8
    rdi = v3338;

    // 0x142744745: mov r10, r13
    r10 = v3325;

    // 0x142744748: xor r10, r9
    r10 = v3367;

    // 0x14274474f: mov rcx, r10
    rcx = v3378;

    // 0x142744756: mov r11, r10
    r11 = v3378;

    // 0x14274477e: mov r10, rcx
    r10 = v3438;

    // 0x142744795: or rcx, rax
    rcx = v3286;

    // 0x1427447b0: add rcx, rdx
    rcx = v3491;

    // 0x1427447b3: mov r11, rcx
    r11 = v3493;

    // 0x1427447d3: imul rcx, qword ptr [rbp - 0x10]
    rcx = v3522;

    // 0x1427447f0: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x14274480f: mov r9, r13
    r9 = v3325;

    // 0x142744812: xor r9, r8
    r9 = v3590;

    // 0x142744819: mov rcx, r9
    rcx = v3601;

    // 0x142744820: mov r14, r9
    r14 = v3601;

    // 0x142744848: mov r8, r13
    r8 = v3325;

    // 0x14274484b: xor r8, rdi
    r8 = v3651;

    // 0x142744852: mov rcx, r8
    rcx = v3662;

    // 0x142744859: mov r9, r8
    r9 = v3662;

    // 0x142744866: xor rbx, qword ptr [r12 + 0x150]
    rbx = t2;

    // 0x142744880: add rcx, qword ptr [r12 + 0x100]
    rcx = t3;

    // 0x14274488f: imul r11, qword ptr [r12 + 0x120]
    r11 = t4;

    // 0x1427448d6: mov r9, r13
    r9 = v3325;

    // 0x1427448dd: xor r9, rdi
    r9 = v3805;

    // 0x1427448e4: mov rcx, r9
    rcx = v3827;

    // 0x1427448eb: mov r10, r9
    r10 = v3827;

    // 0x14274491f: or rcx, r8
    rcx = v3785;

    // 0x142744930: xor r13, r8
    r13 = v3930;

    // 0x142744937: mov rcx, r13
    rcx = v3939;

    // 0x14274493e: mov r10, r13
    r10 = v3939;

    // 0x142744977: mov rdi, rcx
    rdi = v4020;

    // 0x14274498e: imul rsi, rdi
    rsi = v3632;

    // 0x142744995: mov r8, qword ptr [rbp - 0x10]
    r8 = v2865;

    // 0x142744999: imul rcx, r8
    rcx = v4062;

    // 0x1427449dc: imul rdi, r13
    rdi = v4116;

    // 0x142744a00: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4167;

    // 0x142744a44: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2805;

    // 0x142744a48: mov rcx, rdi
    rcx = v4280;

    // 0x142744a59: mov rax, rcx
    rax = v4284;

    // 0x142744a5f: mov rbx, rax
    rbx = v4295;

    // 0x142744a67: imul r12, r8
    r12 = v4272;

    // 0x142744a85: mov r11, rdx
    r11 = v4330;

    // 0x142744a88: mov rcx, rax
    rcx = v4329;

    // 0x142744a8b: add rcx, rbx
    rcx = v4300;

    // 0x142744abc: mov rsi, rcx
    rsi = v4338;

    // 0x142744ac9: mov rdi, rcx
    rdi = v4338;

    // 0x142744afc: mov rax, rcx
    rax = v4338;

    // 0x142744b39: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x142744b40: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x142744b4a: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x142744b52: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x142744b5a: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142744b68: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x142744b76: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x142744b84: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x142744b9c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2922;

    // 0x142744bca: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2792;

    // 0x142744bf1: imul rcx, r13
    rcx = v4841;

    // 0x142744c02: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2807;

    // 0x142744c23: mov rdi, r14
    rdi = v4753;

    // 0x142744c26: xor rdi, rsi
    rdi = v4900;

    // 0x142744c2d: mov rcx, rdi
    rcx = v4911;

    // 0x142744c34: mov r13, rdi
    r13 = v4911;

    // 0x142744c4b: mov r10, rcx
    r10 = v4942;

    // 0x142744c5f: mov rsi, r14
    rsi = v4753;

    // 0x142744c62: xor rsi, rdx
    rsi = v4963;

    // 0x142744c69: mov rcx, rsi
    rcx = v4974;

    // 0x142744c70: mov rdi, rsi
    rdi = v4974;

    // 0x142744c7d: mov r9, rdi
    r9 = v5003;

    // 0x142744c8a: mov r8, r14
    r8 = v4753;

    // 0x142744c8d: xor r8, rdi
    r8 = v5012;

    // 0x142744c94: mov rcx, r8
    rcx = v5023;

    // 0x142744c9b: mov rsi, r8
    rsi = v5023;

    // 0x142744cbd: mov rdi, r14
    rdi = v4753;

    // 0x142744cc0: xor rdi, rdx
    rdi = v5074;

    // 0x142744cc7: mov rcx, rdi
    rcx = v5085;

    // 0x142744cce: mov r8, rdi
    r8 = v5085;

    // 0x142744cfc: imul r10, qword ptr [rbp - 0x18]
    r10 = v4950;

    // 0x142744d3a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3542;

    // 0x142744d53: mov rdi, r14
    rdi = v4753;

    // 0x142744d56: xor rdi, rsi
    rdi = v5247;

    // 0x142744d5d: mov rcx, rdi
    rcx = v5258;

    // 0x142744d64: mov r8, rdi
    r8 = v5258;

    // 0x142744d78: mov r9, qword ptr [rbp - 0x48]
    r9 = v4203;

    // 0x142744d9c: mov r8, rcx
    r8 = v5337;

    // 0x142744da9: mov r9, qword ptr [rbp - 0x70]
    r9 = v2805;

    // 0x142744dad: mov rdi, r9
    rdi = v5343;

    // 0x142744db0: xor rdi, rax
    rdi = v5341;

    // 0x142744db7: mov rcx, rdi
    rcx = v5354;

    // 0x142744dbe: mov rsi, rdi
    rsi = v5354;

    // 0x142744dc5: shr rsi, cl
    rsi = v5369;

    // 0x142744dcb: mov r11, r8
    r11 = v5383;

    // 0x142744de3: mov r8, r9
    r8 = v5343;

    // 0x142744de6: mov rbx, r9
    rbx = v5343;

    // 0x142744de9: xor r8, rdi
    r8 = v5414;

    // 0x142744df0: mov rcx, r8
    rcx = v5427;

    // 0x142744df7: mov rax, r8
    rax = v5427;

    // 0x142744e22: xor r9, r8
    r9 = v5483;

    // 0x142744e29: mov rcx, r9
    rcx = v5492;

    // 0x142744e30: mov rsi, r9
    rsi = v5492;

    // 0x142744e4e: mov r9, rbx
    r9 = v5418;

    // 0x142744e51: xor r9, r8
    r9 = v5539;

    // 0x142744e58: mov rcx, r9
    rcx = v5550;

    // 0x142744e5f: mov r10, r9
    r10 = v5550;

    // 0x142744ea1: mov rax, qword ptr [rbp - 0x10]
    rax = v2865;

    // 0x142744ea8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4020;

    // 0x142744ebc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3325;

    // 0x142744ec0: xor rdi, rax
    rdi = v5666;

    // 0x142744ec7: mov rcx, rdi
    rcx = v5677;

    // 0x142744ece: mov r8, rdi
    r8 = v5677;

    // 0x142744ef1: sub rax, rdx
    rax = v5735;

    // 0x142744ef4: imul rax, r13
    rax = v5737;

    // 0x142744ef8: add rax, rdx
    rax = v5745;

    // 0x142744efb: mov rcx, r8
    rcx = v5717;

    // 0x142744f0e: imul r9, rsi
    r9 = v5769;

    // 0x142744f1c: mov rsi, rbx
    rsi = v5418;

    // 0x142744f1f: xor rsi, rdx
    rsi = v5781;

    // 0x142744f26: mov rcx, rsi
    rcx = v5792;

    // 0x142744f2d: mov r10, rsi
    r10 = v5792;

    // 0x142744f4b: mov rdx, rbx
    rdx = v5418;

    // 0x142744f4e: xor rdx, rax
    rdx = v5840;

    // 0x142744f55: mov rcx, rdx
    rcx = v5851;

    // 0x142744f5c: mov rsi, rdx
    rsi = v5851;

    // 0x142744f87: mov rsi, rbx
    rsi = v5418;

    // 0x142744f8a: xor rsi, rax
    rsi = v5907;

    // 0x142744f91: mov rcx, rsi
    rcx = v5918;

    // 0x142744f98: mov rdi, rsi
    rdi = v5918;

    // 0x142744fbc: mov r11, qword ptr [rbp - 0x38]
    r11 = v4093;

    // 0x142744fd4: imul rax, rsi
    rax = v5998;

    // 0x142744fe8: mov rdi, rbx
    rdi = v5418;

    // 0x142744feb: xor rdi, rsi
    rdi = v6019;

    // 0x142744ff2: mov rcx, rdi
    rcx = v6030;

    // 0x142744ff9: mov r8, rdi
    r8 = v6030;

    // 0x14274500d: mov rdi, r11
    rdi = v6070;

    // 0x142745031: mov rsi, rbx
    rsi = v5418;

    // 0x142745034: xor rsi, rdx
    rsi = v6105;

    // 0x14274503b: mov rcx, rsi
    rcx = v6116;

    // 0x142745042: mov r11, rsi
    r11 = v6116;

    // 0x142745061: mov rdx, r11
    rdx = v6165;

    // 0x142745074: xor rbx, rdi
    rbx = v6201;

    // 0x14274507b: mov rcx, rbx
    rcx = v6210;

    // 0x142745082: mov rsi, rbx
    rsi = v6210;

    // 0x1427450ac: lea rdx, [rax + rcx]
    rdx = v6006;

    // 0x1427450b9: sub rsi, rcx
    rsi = v6300;

    // 0x1427450bc: mov rax, qword ptr [rbp - 0x18]
    rax = v2970;

    // 0x1427450d3: imul rax, rcx
    rax = v6329;

    // 0x1427450d7: mov r9, rcx
    r9 = v6325;

    // 0x142745105: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3286;

    // 0x142745110: add rax, rcx
    rax = v6390;

    // 0x14274512d: mov rdx, r14
    rdx = v4753;

    // 0x142745133: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3698;

    // 0x142745137: sub rsi, rdx
    rsi = v6458;

    // 0x142745141: imul rsi, r13
    rsi = v6460;

    // 0x142745145: add rsi, rdx
    rsi = v6479;

    // 0x142745148: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2792;

    // 0x14274514c: sub rcx, rsi
    rcx = t5;

    // 0x14274514f: add rcx, rax
    rcx = t6;

    // 0x142745152: mov r8, qword ptr [rbp - 0x78]
    r8 = v4671;

    // 0x142745156: sub r8, rsi
    r8 = t7;

    // 0x142745159: mov rax, r8
    rax = v6511;

    // 0x14274515c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5648;

    // 0x142745160: imul rax, rbx
    rax = v6519;

    // 0x142745164: sub rcx, rax
    rcx = t8;

    // 0x142745171: add rdx, rcx
    rdx = t9;

    // 0x142745174: add rsi, rax
    rsi = t10;

    // 0x142745177: sub r8, rax
    r8 = t11;

    // 0x14274517a: mov r11, qword ptr [rbp - 0x20]
    r11 = v5978;

    // 0x14274517e: imul rdx, r11
    rdx = v6537;

    // 0x142745182: add rsi, rdx
    rsi = t12;

    // 0x142745185: sub r8, rdx
    r8 = t13;

    // 0x142745188: or r15, r9
    r15 = v6341;

    // 0x14274518b: mov rax, r15
    rax = v6583;

    // 0x14274518e: or rax, rdi
    rax = v6590;

    // 0x142745191: imul r8, rax
    r8 = v6575;

    // 0x142745195: add r8, rsi
    r8 = t14;

    // 0x14274519c: mov rax, qword ptr [rbp - 0x80]
    rax = v4684;

    // 0x1427451a0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4723;

    // 0x1427451a7: sub rax, rdx
    rax = t15;

    // 0x1427451b1: mov rsi, rdi
    rsi = v6398;

    // 0x1427451b4: or rsi, r13
    rsi = v5639;

    // 0x1427451b7: or rsi, rbx
    rsi = v6654;

    // 0x1427451c1: imul rax, rsi
    rax = v6626;

    // 0x1427451c5: add rax, rdx
    rax = t16;

    // 0x1427451cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4697;

    // 0x1427451d6: or eax, r10d
    rax = t17;

    // 0x1427451d9: lea r9d, [r14 + r10]
    r9 = t18;

    // 0x1427451dd: mov ecx, r9d
    rcx = t18;

    // 0x1427451e9: mov esi, r10d
    rsi = t19;

    // 0x1427451ec: and esi, r15d
    rsi = t20;

    // 0x1427451ef: and ecx, r15d
    rcx = t21;

    // 0x1427451f5: mov rbx, r10
    rbx = v6711;

    // 0x1427451f8: shr rbx, 0x1b
    rbx = t22;

    // 0x1427451fc: mov r8d, ebx
    r8 = t23;

    // 0x1427451ff: and r8d, r15d
    r8 = t24;

    // 0x142745202: mov rdi, r14
    rdi = v4753;

    // 0x142745209: lea eax, [rdi + rbx]
    rax = t25;

    // 0x14274520c: or ebx, edi
    rbx = t26;

    // 0x14274521b: seta r12b
    r12 = t27;

    // 0x14274521f: add eax, edx
    rax = t25;

    // 0x142745221: mov ecx, eax
    rcx = t25;

    // 0x142745223: and ecx, r15d
    rcx = t28;

    // 0x142745228: sub eax, r12d
    rax = t29;

    // 0x14274522b: and r15d, eax
    r15 = t30;

    // 0x14274522e: shl rax, 0x1b
    rax = t31;

    // 0x142745232: or r9, rax
    r9 = v6879;

    // 0x142745239: shr r10, 0x36
    r10 = t32;

    // 0x142745240: or esi, r10d
    rsi = t33;

    // 0x142745252: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5150;

    // 0x14274527c: mov r13, qword ptr [rbp - 0x90]
    r13 = v2673;

    // 0x142745283: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6404;

    // 0x14274528b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6603;

    // 0x142745293: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6690;

    // 0x14274529b: seta al
    rax = t34;

    // 0x14274529e: add ebx, r12d
    rbx = t35;

    // 0x1427452a1: neg ebx
    rbx = t36;

    // 0x1427452ab: sete cl
    rcx = t37;

    // 0x1427452ae: and ecx, r12d
    rcx = t38;

    // 0x1427452b1: or ecx, eax
    rcx = t39;

    // 0x1427452b3: add ecx, esi
    rcx = t40;

    // 0x1427452b5: add r14d, r10d
    r14 = t41;

    // 0x1427452b8: add r14d, r8d
    r14 = t41;

    // 0x1427452bb: sub r14d, ecx
    r14 = t42;

    // 0x1427452c8: and rax, r9
    rax = t43;

    // 0x1427452cb: shl r14, 0x36
    r14 = t44;

    // 0x1427452cf: or rax, r14
    rax = t45;

    // 0x1427452d2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4710;

    // 0x1427452d9: sub rcx, rax
    rcx = t46;

    // 0x1427452dc: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7150;

    // 0x1427452e1: add rcx, rax
    rcx = t47;

    // 0x1427452f9: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x14274530b: mov r11, qword ptr [rbp - 0x48]
    r11 = v5383;

    // 0x14274531d: add rbx, r15
    rbx = v7199;

    // 0x142745320: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5639;

    // 0x142745327: imul rbx, rsi
    rbx = v7201;

    // 0x142745339: mov rdx, rsi
    rdx = v7215;

    // 0x142745340: add rdx, rdi
    rdx = v7187;

    // 0x142745355: add rax, rsi
    rax = v7235;

    // 0x142745358: mov r10, qword ptr [rbp - 0x28]
    r10 = v5648;

    // 0x142745360: add rdx, rax
    rdx = v7255;

    // 0x142745363: sub rsi, rax
    rsi = v7235;

    // 0x14274536e: add rax, qword ptr [rbp - 0xe0]
    rax = v4795;

    // 0x142745387: add rax, rsi
    rax = v7281;

    // 0x14274538a: add rcx, rsi
    rcx = v7267;

    // 0x14274538d: add rdi, rsi
    rdi = v7267;

    // 0x142745390: mov r12, qword ptr [rbp - 0x20]
    r12 = v5978;

    // 0x142745394: imul rax, r12
    rax = v7299;

    // 0x142745398: add rdx, rax
    rdx = v7325;

    // 0x1427453a1: mov rax, rcx
    rax = v7337;

    // 0x1427453a4: mov r8, qword ptr [rbp - 0x38]
    r8 = v6147;

    // 0x1427453ac: add rdx, rax
    rdx = v7329;

    // 0x1427453af: sub rdi, rax
    rdi = v7345;

    // 0x1427453b2: sub rcx, rax
    rcx = v7337;

    // 0x1427453b5: mov r14, qword ptr [rbp - 0x68]
    r14 = v6325;

    // 0x1427453b9: imul rdi, r14
    rdi = v7369;

    // 0x1427453c3: mov r9, qword ptr [rbp - 0x98]
    r9 = v3286;

    // 0x1427453ce: add rcx, rdx
    rcx = v7391;

    // 0x1427453f4: add rcx, qword ptr [rbp - 0x110]
    rcx = t48;

    // 0x1427453fb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v3792;

    // 0x142745402: or rdx, qword ptr [rbp - 0x120]
    rdx = v2835;

    // 0x142745409: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3901;

    // 0x142745410: or rsi, rdx
    rsi = v7450;

    // 0x142745413: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4003;

    // 0x14274541a: or rdx, rsi
    rdx = v7459;

    // 0x14274541d: or rdx, r9
    rdx = v7407;

    // 0x142745420: or rdx, qword ptr [rbp - 0x60]
    rdx = v6634;

    // 0x142745424: imul rdx, rcx
    rdx = v7440;

    // 0x142745435: add rcx, rdx
    rcx = v7489;

    // 0x14274543f: mov rax, qword ptr [rbp - 0x118]
    rax = v3741;

    // 0x14274544d: mov rax, qword ptr [rbp - 0xe8]
    rax = v4736;

    // 0x142745454: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5232;

    // 0x142745458: sub rax, rcx
    rax = v7535;

    // 0x14274545b: imul rax, qword ptr [rbp - 0x10]
    rax = v7539;

    // 0x142745460: add rax, rcx
    rax = v7547;

    // 0x14274546a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5186;

    // 0x142745471: mov rdx, qword ptr [rbp - 0x50]
    rdx = v5717;

    // 0x142745485: imul rax, r10
    rax = v7584;

    // 0x14274548c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6165;

    // 0x1427454a4: add rcx, rax
    rcx = v7596;

    // 0x1427454c8: imul rax, r14
    rax = v7638;

    // 0x1427454f4: imul rcx, r10
    rcx = v7703;

    // 0x142745508: imul rdx, r12
    rdx = v7725;

    // 0x142745520: sub r15, rsi
    r15 = v7737;

    // 0x142745530: imul rdi, r14
    rdi = v7769;

    // 0x142745548: add rax, qword ptr [rbp - 0x30]
    rax = v2792;

    // 0x142745555: add rax, rsi
    rax = v7827;

    // 0x14274555b: add rax, r8
    rax = v7843;

    // 0x14274556f: mov r12, r13
    r12 = v6997;

    // 0x142745579: pop rbp
    rbp = v2057;

    // 0x14221c046: mov rbp, rsp
    rbp = v7892;

    // 0x14221c050: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14221c05c: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14221c064: mov r14, qword ptr [r12 + 0x198]
    r14 = v7668;

    // 0x14221c08b: mov r10, qword ptr [r12 + 0xf0]
    r10 = v7413;

    // 0x14221c09d: mov rsi, rcx
    rsi = v7963;

    // 0x14221c0be: add rax, rdi
    rax = v7995;

    // 0x14221c0ed: add rax, rsi
    rax = v8075;

    // 0x14221c10b: mov r8, rdi
    r8 = v8113;

    // 0x14221c11b: mov rax, r10
    rax = v7959;

    // 0x14221c11e: mov rbx, r10
    rbx = v7959;

    // 0x14221c121: xor rbx, r11
    rbx = v8131;

    // 0x14221c128: mov rcx, rbx
    rcx = v8144;

    // 0x14221c12f: mov rsi, rbx
    rsi = v8144;

    // 0x14221c157: mov rbx, rax
    rbx = v8133;

    // 0x14221c15a: xor rbx, r11
    rbx = v8194;

    // 0x14221c161: mov rcx, rbx
    rcx = v8205;

    // 0x14221c168: mov r8, rbx
    r8 = v8205;

    // 0x14221c186: mov rbx, rax
    rbx = v8133;

    // 0x14221c189: xor rbx, r11
    rbx = v8252;

    // 0x14221c190: mov rcx, rbx
    rcx = v8263;

    // 0x14221c197: mov r15, rbx
    r15 = v8263;

    // 0x14221c1d4: or rbx, rcx
    rbx = v8294;

    // 0x14221c1e5: mov r15, rax
    r15 = v8133;

    // 0x14221c1e8: mov r13, rax
    r13 = v8133;

    // 0x14221c1ef: xor r15, rbx
    r15 = v8353;

    // 0x14221c1f6: mov rcx, r15
    rcx = v8377;

    // 0x14221c201: mov r12, r15
    r12 = v8377;

    // 0x14221c240: imul r10, rax
    r10 = v8175;

    // 0x14221c28f: mov r15, rdx
    r15 = v8558;

    // 0x14221c292: xor r15, rbx
    r15 = v8560;

    // 0x14221c299: mov rcx, r15
    rcx = v8571;

    // 0x14221c2a0: mov rdi, r15
    rdi = v8571;

    // 0x14221c2b4: mov r13, rdx
    r13 = v8558;

    // 0x14221c2b7: xor r13, r12
    r13 = v8600;

    // 0x14221c2be: mov rcx, r13
    rcx = v8611;

    // 0x14221c2c5: mov rax, r13
    rax = v8611;

    // 0x14221c2fb: mov r15, rdx
    r15 = v8558;

    // 0x14221c2fe: xor r15, rdi
    r15 = v8678;

    // 0x14221c305: mov rcx, r15
    rcx = v8700;

    // 0x14221c30c: mov r12, r15
    r12 = v8700;

    // 0x14221c333: or rcx, rbx
    rcx = v8671;

    // 0x14221c344: xor rdx, rbx
    rdx = v8783;

    // 0x14221c34b: mov rcx, rdx
    rcx = v8792;

    // 0x14221c352: mov r12, rdx
    r12 = v8792;

    // 0x14221c381: imul r10, rax
    r10 = v8550;

    // 0x14221c385: mov rax, r11
    rax = v8330;

    // 0x14221c38e: sub r9, rsi
    r9 = v8885;

    // 0x14221c3a2: add rax, rsi
    rax = v8911;

    // 0x14221c3a5: mov r13, qword ptr [rbp - 0xe0]
    r13 = v8518;

    // 0x14221c3b0: add rax, rcx
    rax = v8919;

    // 0x14221c3c4: mov r12, r14
    r12 = v7929;

    // 0x14221c3e7: mov r11, qword ptr [rbp - 0x10]
    r11 = v7957;

    // 0x14221c3ff: sub rdx, rsi
    rdx = v9005;

    // 0x14221c416: add rcx, rsi
    rcx = v9031;

    // 0x14221c42a: add rax, rdi
    rax = v9049;

    // 0x14221c434: mov rax, qword ptr [rbp - 0x68]
    rax = v7877;

    // 0x14221c438: mov rcx, qword ptr [rax + 0x120]
    rcx = v7522;

    // 0x14221c450: imul rax, rcx
    rax = t49;

    // 0x14221c45e: mov rdi, rax
    rdi = v9097;

    // 0x14221c461: xor rdi, rsi
    rdi = t50;

    // 0x14221c464: imul rdi, rsi
    rdi = t51;

    // 0x14221c468: mov rcx, rdi
    rcx = v9112;

    // 0x14221c46b: shr rcx, 0x3c
    rcx = t52;

    // 0x14221c46f: mov rdx, rdi
    rdx = v9112;

    // 0x14221c472: shr rdx, 0x20
    rdx = t53;

    // 0x14221c476: shr rdx, cl
    rdx = t54;

    // 0x14221c483: mov r10, rax
    r10 = v9097;

    // 0x14221c486: xor r10, r9
    r10 = t55;

    // 0x14221c489: imul r10, r9
    r10 = t56;

    // 0x14221c48d: mov rcx, r10
    rcx = v9152;

    // 0x14221c490: shr rcx, 0x3c
    rcx = t57;

    // 0x14221c494: mov rbx, r10
    rbx = v9152;

    // 0x14221c497: shr rbx, 0x20
    rbx = t58;

    // 0x14221c49b: shr rbx, cl
    rbx = t59;

    // 0x14221c49e: xor rdx, rdi
    rdx = t60;

    // 0x14221c4a1: imul rdx, rsi
    rdx = t61;

    // 0x14221c4a5: xor rbx, r10
    rbx = t62;

    // 0x14221c4a8: imul rbx, r9
    rbx = t63;

    // 0x14221c4ac: xor rbx, rdx
    rbx = t64;

    // 0x14221c4b9: add rsi, rbx
    rsi = t65;

    // 0x14221c4c6: mov r9, rax
    r9 = v9097;

    // 0x14221c4c9: xor r9, rdi
    r9 = t66;

    // 0x14221c4cc: imul r9, rdi
    r9 = t67;

    // 0x14221c4d0: mov rcx, r9
    rcx = v9231;

    // 0x14221c4d3: shr rcx, 0x3c
    rcx = t68;

    // 0x14221c4d7: mov r10, r9
    r10 = v9231;

    // 0x14221c4da: shr r10, 0x20
    r10 = t69;

    // 0x14221c4de: shr r10, cl
    r10 = t70;

    // 0x14221c4e1: xor r10, r9
    r10 = t71;

    // 0x14221c4e4: imul r10, rdi
    r10 = t72;

    // 0x14221c4e8: xor r10, rdx
    r10 = t73;

    // 0x14221c4f5: xor r9, r10
    r9 = t74;

    // 0x14221c502: mov r10, rax
    r10 = v9097;

    // 0x14221c50c: xor r10, rdi
    r10 = t75;

    // 0x14221c50f: imul r10, rdi
    r10 = t76;

    // 0x14221c513: mov rcx, r10
    rcx = v9309;

    // 0x14221c516: shr rcx, 0x3c
    rcx = t77;

    // 0x14221c51a: mov rbx, r10
    rbx = v9309;

    // 0x14221c51d: shr rbx, 0x20
    rbx = t78;

    // 0x14221c521: shr rbx, cl
    rbx = t79;

    // 0x14221c524: xor rbx, r10
    rbx = t80;

    // 0x14221c527: imul rbx, rdi
    rbx = t81;

    // 0x14221c52b: xor rbx, rdx
    rbx = t82;

    // 0x14221c538: xor rcx, rbx
    rcx = t83;

    // 0x14221c53d: or rcx, r9
    rcx = t84;

    // 0x14221c540: sete dil
    rdi = t85;

    // 0x14221c54e: mov r10, rax
    r10 = v9097;

    // 0x14221c551: xor r10, r9
    r10 = t86;

    // 0x14221c554: imul r10, r9
    r10 = t87;

    // 0x14221c558: mov rcx, r10
    rcx = v9392;

    // 0x14221c55b: shr rcx, 0x3c
    rcx = t88;

    // 0x14221c55f: mov rbx, r10
    rbx = v9392;

    // 0x14221c562: shr rbx, 0x20
    rbx = t89;

    // 0x14221c566: shr rbx, cl
    rbx = t90;

    // 0x14221c569: xor rbx, r10
    rbx = t91;

    // 0x14221c56c: imul rbx, r9
    rbx = t92;

    // 0x14221c570: xor rbx, rdx
    rbx = t93;

    // 0x14221c582: sete al
    rax = t94;

    // 0x14221c585: mov r10, rax
    r10 = v9456;

    // 0x14221c592: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8133;

    // 0x14221c596: mov r9, rbx
    r9 = v9462;

    // 0x14221c599: xor r9, rdx
    r9 = v9460;

    // 0x14221c5a0: mov rcx, r9
    rcx = v9473;

    // 0x14221c5a7: mov rax, r9
    rax = v9473;

    // 0x14221c5b1: and r10d, edi
    r10 = t95;

    // 0x14221c5c2: mov rcx, rax
    rcx = v9532;

    // 0x14221c5cc: imul rsi, r10
    rsi = t96;

    // 0x14221c5eb: sub rdx, rsi
    rdx = t97;

    // 0x14221c5f2: add rdx, rsi
    rdx = v9552;

    // 0x14221c5f5: sub rcx, rdx
    rcx = t98;

    // 0x14221c602: add r15, rcx
    r15 = t99;

    // 0x14221c60f: mov r14, rbx
    r14 = v9462;

    // 0x14221c612: mov r9, rbx
    r9 = v9462;

    // 0x14221c615: xor r9, r8
    r9 = v9627;

    // 0x14221c61c: mov rcx, r9
    rcx = v9640;

    // 0x14221c623: mov rdi, r9
    rdi = v9640;

    // 0x14221c637: xor rbx, r10
    rbx = v9669;

    // 0x14221c63e: mov rcx, rbx
    rcx = v9678;

    // 0x14221c645: mov rsi, rbx
    rsi = v9678;

    // 0x14221c677: mov r9, r14
    r9 = v9629;

    // 0x14221c67a: xor r9, rdi
    r9 = v9745;

    // 0x14221c681: mov rcx, r9
    rcx = v9756;

    // 0x14221c688: mov r10, r9
    r10 = v9756;

    // 0x14221c6a9: mov rax, qword ptr [rbp - 0x20]
    rax = v8449;

    // 0x14221c6ad: mov r10, r11
    r10 = v8990;

    // 0x14221c6cb: mov r8, r14
    r8 = v9629;

    // 0x14221c6ce: xor r8, rdi
    r8 = v9847;

    // 0x14221c6d5: mov rcx, r8
    rcx = v9858;

    // 0x14221c6dc: mov r9, r8
    r9 = v9858;

    // 0x14221c6ed: mov rax, r11
    rax = v8990;

    // 0x14221c70f: mov rbx, rcx
    rbx = v9930;

    // 0x14221c720: mov rdi, r14
    rdi = v9629;

    // 0x14221c723: xor rdi, rax
    rdi = v9950;

    // 0x14221c72a: mov rcx, rdi
    rcx = v9961;

    // 0x14221c731: mov r8, rdi
    r8 = v9961;

    // 0x14221c74c: add r15, rdx
    r15 = v9601;

    // 0x14221c74f: mov rax, r8
    rax = v10001;

    // 0x14221c752: sub rax, r15
    rax = t100;

    // 0x14221c766: add r10, rax
    r10 = t101;

    // 0x14221c773: mov rax, r14
    rax = v9629;

    // 0x14221c776: xor rax, rsi
    rax = v10058;

    // 0x14221c77d: mov rcx, rax
    rcx = v10069;

    // 0x14221c784: mov rdx, rax
    rdx = v10069;

    // 0x14221c79b: mov r11, r14
    r11 = v9629;

    // 0x14221c79e: mov r8, r14
    r8 = v9629;

    // 0x14221c7a1: xor r8, rdi
    r8 = v10105;

    // 0x14221c7a8: mov rcx, r8
    rcx = v10118;

    // 0x14221c7af: mov r9, r8
    r9 = v10118;

    // 0x14221c7d1: mov rdi, r14
    rdi = v9629;

    // 0x14221c7d4: xor rdi, rsi
    rdi = v10169;

    // 0x14221c7db: mov rcx, rdi
    rcx = v10180;

    // 0x14221c7e2: mov r8, rdi
    r8 = v10180;

    // 0x14221c821: lea rdi, [r15 + r10]
    rdi = v10019;

    // 0x14221c82f: sub r8, rdi
    r8 = t102;

    // 0x14221c840: mov rax, qword ptr [rbp - 0x68]
    rax = v7877;

    // 0x14221c844: mov rcx, qword ptr [rax]
    rcx = v6999;

    // 0x14221c84e: mov rcx, qword ptr [rax + 8]
    rcx = v7012;

    // 0x14221c859: mov rcx, qword ptr [rax + 0x30]
    rcx = v7025;

    // 0x14221c861: mov rsi, qword ptr [rax + 0x50]
    rsi = v2054;

    // 0x14221c865: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x14221c870: mov rcx, qword ptr [rax + 0xe8]
    rcx = v7162;

    // 0x14221c87e: mov rcx, qword ptr [rax + 0x100]
    rcx = v7503;

    // 0x14221c88c: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x14221c897: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x14221c8a2: mov rcx, qword ptr [rax + 0x170]
    rcx = v7551;

    // 0x14221c8ba: mov rax, qword ptr [rbp - 0x30]
    rax = v8014;

    // 0x14221c8cc: mov rax, qword ptr [rbp - 0x58]
    rax = v8083;

    // 0x14221c8e9: mov rdx, r14
    rdx = v9629;

    // 0x14221c8ec: xor rdx, r10
    rdx = v10451;

    // 0x14221c8f3: mov rcx, rdx
    rcx = v10462;

    // 0x14221c8fa: mov rax, rdx
    rax = v10462;

    // 0x14221c90e: mov r15, qword ptr [rbp - 0x98]
    r15 = v8933;

    // 0x14221c915: mov r14, qword ptr [rbp - 0x90]
    r14 = v9061;

    // 0x14221c92a: mov r14, r13
    r14 = v8927;

    // 0x14221c955: xor r11, rax
    r11 = v10563;

    // 0x14221c95c: mov rcx, r11
    rcx = v10572;

    // 0x14221c963: mov r12, r11
    r12 = v10572;

    // 0x14221c977: mov r10, qword ptr [rbp - 0xd0]
    r10 = v10019;

    // 0x14221c97e: sub r12, r10
    r12 = t103;

    // 0x14221c981: mov r11, qword ptr [rbp - 0xd8]
    r11 = v10245;

    // 0x14221c988: sub r12, r11
    r12 = v10621;

    // 0x14221c98b: sub r12, r8
    r12 = v10631;

    // 0x14221c998: add rax, r12
    rax = t104;

    // 0x14221c9a5: mov r9, qword ptr [rbp - 0x60]
    r9 = v8558;

    // 0x14221c9a9: xor r9, rdx
    r9 = v10657;

    // 0x14221c9b0: mov rcx, r9
    rcx = v10668;

    // 0x14221c9b7: mov r13, r9
    r13 = v10668;

    // 0x14221c9c1: mov r12, qword ptr [rbp - 0x70]
    r12 = v8853;

    // 0x14221c9da: mov rcx, r13
    rcx = v10717;

    // 0x14221c9dd: sub rcx, r10
    rcx = t105;

    // 0x14221c9e0: sub rcx, r11
    rcx = v10737;

    // 0x14221c9eb: sub rcx, r8
    rcx = v10745;

    // 0x14221c9ee: sub rcx, rax
    rcx = v10768;

    // 0x14221c9fb: add rdx, rcx
    rdx = t106;

    // 0x14221c9fe: add rdi, qword ptr [rbp - 0xc0]
    rdi = t107;

    // 0x14221ca05: add rdi, r8
    rdi = v10794;

    // 0x14221ca08: add rdi, rax
    rdi = v10802;

    // 0x14221ca15: add rax, rdi
    rax = t108;

    // 0x14221ca20: add rax, rdx
    rax = v10820;

    // 0x14221ca31: mov r13, qword ptr [rbp - 0xb0]
    r13 = v7929;

    // 0x14221ca4b: mov r8, r13
    r8 = v10864;

    // 0x14221ca54: mov rdx, rbx
    rdx = v10430;

    // 0x14221ca5a: mov r14, qword ptr [rbp - 0xe8]
    r14 = v10320;

    // 0x14221ca61: sub r14, rdx
    r14 = v10911;

    // 0x14221ca64: mov r11, qword ptr [rbp - 0x28]
    r11 = v9503;

    // 0x14221ca68: mov rdi, r11
    rdi = v10921;

    // 0x14221ca6b: imul rdi, r14
    rdi = t109;

    // 0x14221ca6f: add rdx, rdi
    rdx = v10925;

    // 0x14221ca7b: xor rax, qword ptr [rbp - 0x40]
    rax = t110;

    // 0x14221ca7f: shr rax, cl
    rax = t111;

    // 0x14221ca82: sub rax, rdx
    rax = t112;

    // 0x14221ca85: mov r8, qword ptr [rbp - 0x38]
    r8 = v9569;

    // 0x14221ca8d: add rdi, rax
    rdi = v10925;

    // 0x14221ca90: sub r14, rdi
    r14 = t113;

    // 0x14221ca93: sub rsi, rdx
    rsi = t114;

    // 0x14221ca96: lea rcx, [rdx + rax]
    rcx = v10929;

    // 0x14221ca9a: sub rsi, rax
    rsi = v10998;

    // 0x14221ca9d: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9816;

    // 0x14221caa1: or rdx, qword ptr [rbp - 0x18]
    rdx = v9930;

    // 0x14221caa5: mov rax, r14
    rax = v10990;

    // 0x14221cab0: add rcx, rax
    rcx = v11006;

    // 0x14221cab3: sub rsi, rax
    rsi = v11008;

    // 0x14221cab6: sub r14, rax
    r14 = v10990;

    // 0x14221cab9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10281;

    // 0x14221cac1: add rcx, rsi
    rcx = v11042;

    // 0x14221cac4: sub r14, rsi
    r14 = v11058;

    // 0x14221cac7: mov rax, r12
    rax = v10699;

    // 0x14221caca: or rax, r15
    rax = v10556;

    // 0x14221cad1: mov rsi, rax
    rsi = v11090;

    // 0x14221cadb: add r14, rcx
    r14 = v11072;

    // 0x14221cade: mov rcx, qword ptr [rbp - 8]
    rcx = v10333;

    // 0x14221cae2: mov r9, qword ptr [rbp - 0x78]
    r9 = v10400;

    // 0x14221cae6: sub rcx, r9
    rcx = t115;

    // 0x14221cae9: mov rax, rdx
    rax = v11018;

    // 0x14221caec: or rax, r8
    rax = v10976;

    // 0x14221caef: or rax, r11
    rax = v10921;

    // 0x14221caf2: imul rax, rcx
    rax = t116;

    // 0x14221caf6: mov r8, rcx
    r8 = v11126;

    // 0x14221cb06: sub rcx, r9
    rcx = t117;

    // 0x14221cb09: sub rcx, rax
    rcx = t118;

    // 0x14221cb16: add rdx, rcx
    rdx = t119;

    // 0x14221cb19: lea rcx, [rax + r9]
    rcx = t120;

    // 0x14221cb1d: sub r8, rax
    r8 = t121;

    // 0x14221cb24: add rcx, rdx
    rcx = v11191;

    // 0x14221cb27: mov rax, r8
    rax = v11193;

    // 0x14221cb2a: sub rax, rdx
    rax = v11213;

    // 0x14221cb31: add rax, rcx
    rax = v11205;

    // 0x14221cb3a: mov r13, qword ptr [rbp - 0x80]
    r13 = v10348;

    // 0x14221cb3e: or ecx, r13d
    rcx = t122;

    // 0x14221cb41: lea r11d, [rbx + r13]
    r11 = t123;

    // 0x14221cb45: mov edi, r11d
    rdi = t123;

    // 0x14221cb56: and edi, r9d
    rdi = t124;

    // 0x14221cb5c: mov rcx, rbx
    rcx = v10430;

    // 0x14221cb5f: mov rax, rbx
    rax = v10430;

    // 0x14221cb6b: mov r10, r13
    r10 = v11248;

    // 0x14221cb6e: shr r10, 0x1f
    r10 = t125;

    // 0x14221cb72: lea r8d, [rcx + r10]
    r8 = t126;

    // 0x14221cb76: or ecx, r10d
    rcx = t127;

    // 0x14221cb7d: seta dl
    rdx = t128;

    // 0x14221cb85: seta sil
    rsi = t129;

    // 0x14221cb89: add r8d, edx
    r8 = t130;

    // 0x14221cb8c: mov r12d, r8d
    r12 = t130;

    // 0x14221cb8f: and r12d, r9d
    r12 = t131;

    // 0x14221cb92: sub r8d, ecx
    r8 = t132;

    // 0x14221cb95: sub r8d, esi
    r8 = t133;

    // 0x14221cb98: and r9d, r8d
    r9 = t134;

    // 0x14221cb9b: shl r8, 0x1f
    r8 = t135;

    // 0x14221cb9f: or r11, r8
    r11 = v11416;

    // 0x14221cba2: shr r13, 0x3e
    r13 = t136;

    // 0x14221cbad: or r15b, r13b
    r15 = t137;

    // 0x14221cbb3: seta dil
    rdi = t138;

    // 0x14221cbb7: add r10d, edx
    r10 = t139;

    // 0x14221cbc1: sete r8b
    r8 = t140;

    // 0x14221cbc5: and dl, r8b
    rdx = t141;

    // 0x14221cbc8: or dl, dil
    rdx = t142;

    // 0x14221cbce: mov rdi, qword ptr [rbp - 0x68]
    rdi = v7877;

    // 0x14221cbd2: mov r8, qword ptr [rbp - 0x58]
    r8 = v10843;

    // 0x14221cbdd: mov r8, qword ptr [rbp - 8]
    r8 = v11227;

    // 0x14221cbe5: seta bl
    rbx = t143;

    // 0x14221cbe8: add ecx, esi
    rcx = t144;

    // 0x14221cbea: neg ecx
    rcx = t145;

    // 0x14221cbf2: sete cl
    rcx = t146;

    // 0x14221cbf5: add al, r13b
    rax = t137;

    // 0x14221cbf8: add al, dl
    rax = t147;

    // 0x14221cbfa: and sil, cl
    rsi = t148;

    // 0x14221cbfd: or sil, bl
    rsi = t149;

    // 0x14221cc00: add sil, r15b
    rsi = t150;

    // 0x14221cc03: sub al, sil
    rax = t151;

    // 0x14221cc10: and rcx, r11
    rcx = t152;

    // 0x14221cc13: movzx eax, al
    rax = t153;

    // 0x14221cc16: shl rax, 0x3e
    rax = t154;

    // 0x14221cc1a: or rcx, rax
    rcx = t155;

    // 0x14221cc27: imul r8, qword ptr [rbp - 0xa0]
    r8 = t156;

    // 0x14221cc2f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10361;

    // 0x14221cc36: sub rdx, rcx
    rdx = t157;

    // 0x14221cc39: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9569;

    // 0x14221cc3d: mov rax, rsi
    rax = v11660;

    // 0x14221cc40: mov r11, qword ptr [rbp - 0x10]
    r11 = v10281;

    // 0x14221cc44: or rax, r11
    rax = v11664;

    // 0x14221cc47: or rax, qword ptr [rbp - 0x30]
    rax = v10556;

    // 0x14221cc4b: or rax, qword ptr [rbp - 0x48]
    rax = v11018;

    // 0x14221cc4f: or rax, qword ptr [rbp - 0x70]
    rax = v10699;

    // 0x14221cc5e: mov r12, qword ptr [rbp - 0x28]
    r12 = v9503;

    // 0x14221cc62: or rax, r12
    rax = v11709;

    // 0x14221cc65: imul rax, rdx
    rax = t158;

    // 0x14221cc69: add rax, rcx
    rax = t159;

    // 0x14221cc7d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7929;

    // 0x14221ccae: mov r8d, dword ptr [rbp - 0x40]
    r8 = t160;

    // 0x14221ccb2: xor r8, rdx
    r8 = t161;

    // 0x14221ccb5: and r8, rcx
    r8 = t162;

    // 0x14221ccb8: mov rax, qword ptr [rbp - 0xa8]
    rax = v10413;

    // 0x14221ccbf: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v10436;

    // 0x14221ccc6: sub rax, rcx
    rax = v11798;

    // 0x14221ccd0: mov rdx, r12
    rdx = v11709;

    // 0x14221ccd3: imul rdx, rax
    rdx = t163;

    // 0x14221ccde: lea rax, [rcx + rdx]
    rax = v11823;

    // 0x14221cce6: sub r8, rax
    r8 = t164;

    // 0x14221ccf1: mov rax, rsi
    rax = v11660;

    // 0x14221cd05: imul rdx, r12
    rdx = t165;

    // 0x14221cd17: add rcx, rdx
    rcx = t166;

    // 0x14221cd30: mov r8, qword ptr [rbp - 0x50]
    r8 = v8133;

    // 0x14221cd46: mov rsi, rax
    rsi = v11936;

    // 0x14221cd4d: add rsi, rdx
    rsi = v11932;

    // 0x14221cd66: add r15, rax
    r15 = v11967;

    // 0x14221cd6d: add rbx, rax
    rbx = v11967;

    // 0x14221cd7a: mov rdx, r8
    rdx = v11930;

    // 0x14221cd7d: xor rdx, rax
    rdx = v11997;

    // 0x14221cd84: mov rcx, rdx
    rcx = v12008;

    // 0x14221cd8b: mov rsi, rdx
    rsi = v12008;

    // 0x14221cda2: xor r8, rdx
    r8 = v12044;

    // 0x14221cda9: mov rcx, r8
    rcx = v12053;

    // 0x14221cdb0: mov rdi, r8
    rdi = v12053;

    // 0x14221cddf: mov rcx, rax
    rcx = v12106;

    // 0x14221cde6: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v10374;

    // 0x14221cded: sub rcx, rdx
    rcx = t167;

    // 0x14221cdfa: add r14, rcx
    r14 = t168;

    // 0x14221cdfd: mov r10, qword ptr [rbp - 0x20]
    r10 = v9816;

    // 0x14221ce05: add r14, rdx
    r14 = v12121;

    // 0x14221ce08: sub rax, r14
    rax = t169;

    // 0x14221ce15: add r13, rax
    r13 = t170;

    // 0x14221ce2f: mov rdx, qword ptr [rbp - 0x60]
    rdx = v8558;

    // 0x14221ce33: mov rsi, rdx
    rsi = v12184;

    // 0x14221ce36: xor rsi, rax
    rsi = v12182;

    // 0x14221ce3d: mov rcx, rsi
    rcx = v12195;

    // 0x14221ce44: mov r8, rsi
    r8 = v12195;

    // 0x14221ce5f: xor rdx, rax
    rdx = v12235;

    // 0x14221ce66: mov rcx, rdx
    rcx = v12244;

    // 0x14221ce6d: mov rsi, rdx
    rsi = v12244;

    // 0x14221ce8e: mov r8, qword ptr [rbp - 0x18]
    r8 = v9930;

    // 0x14221ce96: mov r9, rdi
    r9 = v12175;

    // 0x14221ce99: sub r9, r14
    r9 = t171;

    // 0x14221ce9c: sub r9, r13
    r9 = v12308;

    // 0x14221cea9: add r9, rax
    r9 = t172;

    // 0x14221ceb0: mov rcx, rdx
    rcx = v12293;

    // 0x14221ceb3: sub rcx, r14
    rcx = t173;

    // 0x14221ceb6: sub rcx, r13
    rcx = v12340;

    // 0x14221ceb9: sub rcx, r9
    rcx = v12348;

    // 0x14221cec6: add r12, rcx
    r12 = t174;

    // 0x14221cec9: mov r11, qword ptr [rbp - 0x80]
    r11 = v11886;

    // 0x14221cecd: sub r11, qword ptr [rbp - 8]
    r11 = v12374;

    // 0x14221cedb: add rax, r11
    rax = t175;

    // 0x14221ceef: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9503;

    // 0x14221cefd: imul rcx, rsi
    rcx = t176;

    // 0x14221cf01: sub r11, rax
    r11 = v12376;

    // 0x14221cf0e: add rax, r11
    rax = t177;

    // 0x14221cf19: sub r11, rax
    r11 = v12425;

    // 0x14221cf1c: mov rax, rsi
    rax = v12419;

    // 0x14221cf1f: add rax, r11
    rax = t178;

    // 0x14221cf22: mov r8, qword ptr [rbp - 0x10]
    r8 = v10281;

    // 0x14221cf2e: sub r11, rax
    r11 = v12458;

    // 0x14221cf3b: add rax, r11
    rax = t179;

    // 0x14221cf3e: mov rsi, qword ptr [rbp - 0x30]
    rsi = v10556;

    // 0x14221cf4a: or rsi, qword ptr [rbp - 0x18]
    rsi = v9930;

    // 0x14221cf4e: or rsi, r8
    rsi = v12476;

    // 0x14221cf51: sub rbx, r10
    rbx = v11989;

    // 0x14221cf58: mov rax, qword ptr [rbp - 0x38]
    rax = v11948;

    // 0x14221cf5c: add rax, r10
    rax = v12409;

    // 0x14221cf5f: sub r15, r10
    r15 = v11977;

    // 0x14221cf62: add rax, rbx
    rax = v12550;

    // 0x14221cf65: sub r15, rbx
    r15 = v12564;

    // 0x14221cf68: mov rbx, qword ptr [rbp - 0x70]
    rbx = v10699;

    // 0x14221cf70: add r15, rax
    r15 = v12572;

    // 0x14221cf73: mov r8, qword ptr [rbp - 0x68]
    r8 = v7877;

    // 0x14221cf8c: sub rdx, r14
    rdx = t180;

    // 0x14221cf8f: lea rax, [r14 + r13]
    rax = v12147;

    // 0x14221cf93: sub rdx, r13
    rdx = v12621;

    // 0x14221cf96: add rax, r9
    rax = v12629;

    // 0x14221cf99: sub rdx, r9
    rdx = v12631;

    // 0x14221cf9c: add rax, r12
    rax = v12639;

    // 0x14221cf9f: sub rdx, r12
    rdx = v12647;

    // 0x14221cfac: add rsi, rdx
    rsi = t181;

    // 0x14221cfb3: add rsi, rax
    rsi = v12655;

    // 0x14221cfbd: mov rax, qword ptr [rbp - 0xa0]
    rax = v11694;

    // 0x14221cfc4: add rax, qword ptr [rbp - 0x108]
    rax = v9097;

    // 0x14221cfd2: mov r9, r8
    r9 = v12602;

    // 0x14221cfd5: mov rsi, qword ptr [rbp - 0x88]
    rsi = v11823;

    // 0x14221cfdc: mov r8, qword ptr [rbp - 0x78]
    r8 = v11859;

    // 0x14221cfe0: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v11802;

    // 0x14221cfe7: sub rdx, rsi
    rdx = t182;

    // 0x14221cfea: sub rdx, r8
    rdx = v12733;

    // 0x14221cfed: sub rdi, qword ptr [rbp - 0xb8]
    rdi = v12175;

    // 0x14221cff4: sub rdi, r8
    rdi = v12749;

    // 0x14221cff7: sub rdi, rsi
    rdi = t183;

    // 0x14221cffa: mov rax, qword ptr [rbp - 0x48]
    rax = v11018;

    // 0x14221d002: sub rdi, rax
    rdi = v12765;

    // 0x14221d00f: add rdi, rsi
    rdi = t184;

    // 0x14221d017: sub rdx, rax
    rdx = v12741;

    // 0x14221d01a: sub rdx, rdi
    rdx = v12801;

    // 0x14221d025: mov rsi, r8
    rsi = v12729;

    // 0x14221d028: add rsi, qword ptr [rbp - 0x40]
    rsi = v11838;

    // 0x14221d02c: add rsi, rax
    rsi = v12823;

    // 0x14221d02f: add rsi, rdi
    rsi = v12831;

    // 0x14221d032: add rsi, rdx
    rsi = v12839;

    // 0x14221d03c: mov rsi, qword ptr [rbp - 0x100]
    rsi = v9532;

    // 0x14221d043: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10001;

    // 0x14221d05f: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10717;

    // 0x14221d069: sub rdx, rax
    rdx = v12894;

    // 0x14221d06c: mov rdi, rdx
    rdi = v12902;

    // 0x14221d083: add rsi, rax
    rsi = v12922;

    // 0x14221d097: add rax, rdx
    rax = v12940;

    // 0x14221d0a1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12513;

    // 0x14221d0a5: sub r11, rsi
    r11 = v12493;

    // 0x14221d0b2: add r11, rdx
    r11 = t185;

    // 0x14221d0b9: add rcx, qword ptr [rbp - 0xc8]
    rcx = t186;

    // 0x14221d0c0: add rcx, qword ptr [rbp - 8]
    rcx = v12995;

    // 0x14221d0c4: add rcx, qword ptr [rbp - 0x60]
    rcx = v13003;

    // 0x14221d0c8: add rcx, qword ptr [rbp - 0x20]
    rcx = v13011;

    // 0x14221d0cc: add rcx, qword ptr [rbp - 0x28]
    rcx = v13019;

    // 0x14221d0d0: add rcx, rsi
    rcx = v13027;

    // 0x14221d0d3: add rcx, r11
    rcx = v13035;

    // 0x14221d0e0: add rax, rcx
    rax = t187;

    // 0x14221d0e3: add rax, qword ptr [rbp - 0x58]
    rax = t188;

    // 0x14221d0e7: mov r12, r9
    r12 = v12725;

    // 0x14221d0f1: pop rbp
    rbp = v7887;

    // 0x14041140e: mov rsp, r12
    rsp = v13069;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11114;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11529;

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
    r9 = v11722;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12594;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12685;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12706;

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
    rdx = v12847;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13103;

    // 0x14014ff7b: mov rax, rcx
    rax = v13097;

    // 0x14014ff88: mov r10, rsi
    r10 = v13231;

    // 0x14014ff8b: imul r10, r8
    r10 = t189;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13239;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t190;

    // 0x14014ff96: mov rcx, r10
    rcx = v13239;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t191;

    // 0x14014ff9d: shr rbx, cl
    rbx = t192;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13153;

    // 0x14014ffa3: xor rbx, r10
    rbx = t193;

    // 0x14014ffa6: imul rbx, r8
    rbx = t194;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t195;

    // 0x14014ffad: shl rax, 0x30
    rax = t196;

    // 0x14014ffb1: or rax, r9
    rax = t197;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t198;

    // 0x14014ffc9: neg rcx
    rcx = t199;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t200;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t201;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t202;

    // 0x14014fff8: imul rdx, rbx
    rdx = t203;

    // 0x140150003: sub r9, rdx
    r9 = t204;

    // 0x140150006: mov rdx, rax
    rdx = v13295;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t205;
    *(uint8_t*)0x7fff001fee4e = t206;
    *(uint8_t*)0x7fff001fee4d = t207;
    *(uint8_t*)0x7fff001fee4c = t208;
    *(uint8_t*)0x7fff001fee4b = t209;
    *(uint8_t*)0x7fff001fee4a = t210;
    *(uint8_t*)0x7fff001fee49 = t211;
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
    *(uint8_t*)0x7fff001fee77 = t212;
    *(uint8_t*)0x7fff001fee76 = t213;
    *(uint8_t*)0x7fff001fee75 = t214;
    *(uint8_t*)0x7fff001fee74 = t215;
    *(uint8_t*)0x7fff001fee73 = t216;
    *(uint8_t*)0x7fff001fee72 = t217;
    *(uint8_t*)0x7fff001fee71 = t218;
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
    *(uint8_t*)0x7fff001fee97 = t219;
    *(uint8_t*)0x7fff001fee96 = t220;
    *(uint8_t*)0x7fff001fee95 = t221;
    *(uint8_t*)0x7fff001fee94 = t222;
    *(uint8_t*)0x7fff001fee93 = t223;
    *(uint8_t*)0x7fff001fee92 = t224;
    *(uint8_t*)0x7fff001fee91 = t225;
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
    *(uint8_t*)0x7fff001feecf = t226;
    *(uint8_t*)0x7fff001feece = t227;
    *(uint8_t*)0x7fff001feecd = t228;
    *(uint8_t*)0x7fff001feecc = t229;
    *(uint8_t*)0x7fff001feecb = t230;
    *(uint8_t*)0x7fff001feeca = t231;
    *(uint8_t*)0x7fff001feec9 = t232;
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
    *(uint8_t*)0x7fff001fee27 = t233;
    *(uint8_t*)0x7fff001fee26 = t234;
    *(uint8_t*)0x7fff001fee25 = t235;
    *(uint8_t*)0x7fff001fee24 = t236;
    *(uint8_t*)0x7fff001fee23 = t237;
    *(uint8_t*)0x7fff001fee22 = t238;
    *(uint8_t*)0x7fff001fee21 = t239;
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
    *(uint8_t*)0x7fff001fef2f = t240;
    *(uint8_t*)0x7fff001fef2e = t241;
    *(uint8_t*)0x7fff001fef2d = t242;
    *(uint8_t*)0x7fff001fef2c = t243;
    *(uint8_t*)0x7fff001fef2b = t244;
    *(uint8_t*)0x7fff001fef2a = t245;
    *(uint8_t*)0x7fff001fef29 = t246;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t247;
    *(uint8_t*)0x7fff001fef3e = t248;
    *(uint8_t*)0x7fff001fef3d = t249;
    *(uint8_t*)0x7fff001fef3c = t250;
    *(uint8_t*)0x7fff001fef3b = t251;
    *(uint8_t*)0x7fff001fef3a = t252;
    *(uint8_t*)0x7fff001fef39 = t253;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t254;
    *(uint8_t*)0x7fff001fef46 = t255;
    *(uint8_t*)0x7fff001fef45 = t256;
    *(uint8_t*)0x7fff001fef44 = t257;
    *(uint8_t*)0x7fff001fef43 = t258;
    *(uint8_t*)0x7fff001fef42 = t259;
    *(uint8_t*)0x7fff001fef41 = t260;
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
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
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
    *(uint8_t*)0x7fff001fef97 = t268;
    *(uint8_t*)0x7fff001fef96 = t269;
    *(uint8_t*)0x7fff001fef95 = t270;
    *(uint8_t*)0x7fff001fef94 = t271;
    *(uint8_t*)0x7fff001fef93 = t272;
    *(uint8_t*)0x7fff001fef92 = t273;
    *(uint8_t*)0x7fff001fef91 = t274;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t275;
    *(uint8_t*)0x7fff001fef9e = t276;
    *(uint8_t*)0x7fff001fef9d = t277;
    *(uint8_t*)0x7fff001fef9c = t278;
    *(uint8_t*)0x7fff001fef9b = t279;
    *(uint8_t*)0x7fff001fef9a = t280;
    *(uint8_t*)0x7fff001fef99 = t281;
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
    *(uint8_t*)0x7fff001fefb7 = t282;
    *(uint8_t*)0x7fff001fefb6 = t283;
    *(uint8_t*)0x7fff001fefb5 = t284;
    *(uint8_t*)0x7fff001fefb4 = t285;
    *(uint8_t*)0x7fff001fefb3 = t286;
    *(uint8_t*)0x7fff001fefb2 = t287;
    *(uint8_t*)0x7fff001fefb1 = t288;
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

    // 0x1404417e2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140181115: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140181126: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142744530: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142744543: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2792;

    // 0x142744570: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb7928a7b40b61551;

    // 0x142744576: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2835;

    // 0x142744589: cmp r15, rax
    *(bytes<0>*)<sym> = 0xb7928a7b40b61552;

    // 0x142744592: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2865;

    // 0x1427445bd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2922;

    // 0x1427445cb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xec4d708f458e347;

    // 0x1427445dd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xec4d708f458e348;

    // 0x1427445e7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2970;

    // 0x142744688: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v3096;

    // 0x1427446a9: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x1427446de: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x971b8532ebf635ac;

    // 0x1427446ee: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3286;

    // 0x142744781: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v3438;

    // 0x1427447df: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3542;

    // 0x14274486e: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t289;
    *(uint8_t*)0x7fff001fedd6 = t290;
    *(uint8_t*)0x7fff001fedd5 = t291;
    *(uint8_t*)0x7fff001fedd4 = t292;
    *(uint8_t*)0x7fff001fedd3 = t293;
    *(uint8_t*)0x7fff001fedd2 = t294;
    *(uint8_t*)0x7fff001fedd1 = t295;
    *(uint64_t*)0x7fff001fedd0 = v3698;

    // 0x142744888: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t296;
    *(uint8_t*)0x7fff001fed26 = t297;
    *(uint8_t*)0x7fff001fed25 = t298;
    *(uint8_t*)0x7fff001fed24 = t299;
    *(uint8_t*)0x7fff001fed23 = t300;
    *(uint8_t*)0x7fff001fed22 = t301;
    *(uint8_t*)0x7fff001fed21 = t302;
    *(uint64_t*)0x7fff001fed20 = v3722;

    // 0x142744898: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t303;
    *(uint8_t*)0x7fff001fed1e = t304;
    *(uint8_t*)0x7fff001fed1d = t305;
    *(uint8_t*)0x7fff001fed1c = t306;
    *(uint8_t*)0x7fff001fed1b = t307;
    *(uint8_t*)0x7fff001fed1a = t308;
    *(uint8_t*)0x7fff001fed19 = t309;
    *(uint64_t*)0x7fff001fed18 = v3741;

    // 0x1427448c5: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v3792;

    // 0x1427448d9: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v3325;

    // 0x1427448ff: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v3647;

    // 0x142744916: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v3901;

    // 0x14274495f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744966: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v4003;

    // 0x14274497a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4020;

    // 0x1427449aa: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x961ef75ee193466e;

    // 0x1427449e0: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x142744a08: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v4203;

    // 0x142744a16: mov qword ptr [rbp - 0xa8], r15
    *(uint64_t*)0x7fff001fed88 = v2807;

    // 0x142744a30: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x142744ad9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744ae0: cmp eax, edx
    *(bytes<0>*)<sym> = 0x155308;

    // 0x142744b1a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744b26: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142744b36: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x68c944;

    // 0x142744b43: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4658;

    // 0x142744b4e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t310;
    *(uint8_t*)0x7fff001fedbe = t311;
    *(uint8_t*)0x7fff001fedbd = t312;
    *(uint8_t*)0x7fff001fedbc = t313;
    *(uint8_t*)0x7fff001fedbb = t314;
    *(uint8_t*)0x7fff001fedba = t315;
    *(uint8_t*)0x7fff001fedb9 = t316;
    *(uint64_t*)0x7fff001fedb8 = v4671;

    // 0x142744b56: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t317;
    *(uint8_t*)0x7fff001fedb6 = t318;
    *(uint8_t*)0x7fff001fedb5 = t319;
    *(uint8_t*)0x7fff001fedb4 = t320;
    *(uint8_t*)0x7fff001fedb3 = t321;
    *(uint8_t*)0x7fff001fedb2 = t322;
    *(uint8_t*)0x7fff001fedb1 = t323;
    *(uint64_t*)0x7fff001fedb0 = v4684;

    // 0x142744b61: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t324;
    *(uint8_t*)0x7fff001fed6e = t325;
    *(uint8_t*)0x7fff001fed6d = t326;
    *(uint8_t*)0x7fff001fed6c = t327;
    *(uint8_t*)0x7fff001fed6b = t328;
    *(uint8_t*)0x7fff001fed6a = t329;
    *(uint8_t*)0x7fff001fed69 = t330;
    *(uint64_t*)0x7fff001fed68 = v4697;

    // 0x142744b6f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t331;
    *(uint8_t*)0x7fff001fed66 = t332;
    *(uint8_t*)0x7fff001fed65 = t333;
    *(uint8_t*)0x7fff001fed64 = t334;
    *(uint8_t*)0x7fff001fed63 = t335;
    *(uint8_t*)0x7fff001fed62 = t336;
    *(uint8_t*)0x7fff001fed61 = t337;
    *(uint64_t*)0x7fff001fed60 = v4710;

    // 0x142744b7d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t338;
    *(uint8_t*)0x7fff001fed76 = t339;
    *(uint8_t*)0x7fff001fed75 = t340;
    *(uint8_t*)0x7fff001fed74 = t341;
    *(uint8_t*)0x7fff001fed73 = t342;
    *(uint8_t*)0x7fff001fed72 = t343;
    *(uint8_t*)0x7fff001fed71 = t344;
    *(uint64_t*)0x7fff001fed70 = v4723;

    // 0x142744b8b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t345;
    *(uint8_t*)0x7fff001fed4e = t346;
    *(uint8_t*)0x7fff001fed4d = t347;
    *(uint8_t*)0x7fff001fed4c = t348;
    *(uint8_t*)0x7fff001fed4b = t349;
    *(uint8_t*)0x7fff001fed4a = t350;
    *(uint8_t*)0x7fff001fed49 = t351;
    *(uint64_t*)0x7fff001fed48 = v4736;

    // 0x142744bc3: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4795;

    // 0x142744d01: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v5150;

    // 0x142744d17: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v5186;

    // 0x142744d42: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5232;

    // 0x142744d7c: mov qword ptr [rcx + r9], rax
    *(uint64_t*)0x7fff001feda8 = v4863;

    // 0x142744d96: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb142148e4f47d59c;

    // 0x142744dce: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v5383;

    // 0x142744eae: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5648;

    // 0x142744ee3: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v5717;

    // 0x142744fc3: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v5978;

    // 0x142745020: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xefd0e53250cce2e0;

    // 0x14274505d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v6165;

    // 0x1427450a4: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v6147;

    // 0x1427450da: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6325;

    // 0x142745113: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6404;

    // 0x14274513a: mov qword ptr [rbp - 0xb0], r13
    *(uint64_t*)0x7fff001fed80 = v5639;

    // 0x142745198: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t352;
    *(uint8_t*)0x7fff001fedbe = t353;
    *(uint8_t*)0x7fff001fedbd = t354;
    *(uint8_t*)0x7fff001fedbc = t355;
    *(uint8_t*)0x7fff001fedbb = t356;
    *(uint8_t*)0x7fff001fedba = t357;
    *(uint8_t*)0x7fff001fedb9 = t358;
    *(uint64_t*)0x7fff001fedb8 = v6603;

    // 0x1427451ad: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v6634;

    // 0x1427451bd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6668;

    // 0x1427451c8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t359;
    *(uint8_t*)0x7fff001fedb6 = t360;
    *(uint8_t*)0x7fff001fedb5 = t361;
    *(uint8_t*)0x7fff001fedb4 = t362;
    *(uint8_t*)0x7fff001fedb3 = t363;
    *(uint8_t*)0x7fff001fedb2 = t364;
    *(uint8_t*)0x7fff001fedb1 = t365;
    *(uint64_t*)0x7fff001fedb0 = v6690;

    // 0x1427451d6: or eax, r10d
    *(bytes<0>*)<sym> = t366;

    // 0x1427451d9: lea r9d, [r14 + r10]
    *(bytes<0>*)<sym> = t366;

    // 0x1427451e9: mov esi, r10d
    *(bytes<0>*)<sym> = t366;

    // 0x1427451ec: and esi, r15d
    *(bytes<0>*)<sym> = t367;

    // 0x1427451ef: and ecx, r15d
    *(bytes<0>*)<sym> = t368;

    // 0x1427451fc: mov r8d, ebx
    *(bytes<0>*)<sym> = t369;

    // 0x1427451ff: and r8d, r15d
    *(bytes<0>*)<sym> = t370;

    // 0x142745209: lea eax, [rdi + rbx]
    *(bytes<0>*)<sym> = t369;

    // 0x14274520c: or ebx, edi
    *(bytes<0>*)<sym> = t369;

    // 0x142745210: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745218: cmp r9d, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x142745223: and ecx, r15d
    *(bytes<0>*)<sym> = t372;

    // 0x142745228: sub eax, r12d
    *(bytes<0>*)<sym> = t373;

    // 0x14274522b: and r15d, eax
    *(bytes<0>*)<sym> = t374;

    // 0x142745240: or esi, r10d
    *(bytes<0>*)<sym> = t375;

    // 0x142745245: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274525d: mov byte ptr [r13 + r8], r11b
    *(uint8_t*)0x14032df20 = 0x1;

    // 0x142745267: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745279: cmp r15d, ecx
    *(bytes<0>*)<sym> = t376;

    // 0x142745287: mov qword ptr [r13], rcx
    *(uint64_t*)0x7fff001fee40 = v6999;

    // 0x14274528f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t377;
    *(uint8_t*)0x7fff001fee4e = t378;
    *(uint8_t*)0x7fff001fee4d = t379;
    *(uint8_t*)0x7fff001fee4c = t380;
    *(uint8_t*)0x7fff001fee4b = t381;
    *(uint8_t*)0x7fff001fee4a = t382;
    *(uint8_t*)0x7fff001fee49 = t383;
    *(uint64_t*)0x7fff001fee48 = v7012;

    // 0x142745297: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t384;
    *(uint8_t*)0x7fff001fee76 = t385;
    *(uint8_t*)0x7fff001fee75 = t386;
    *(uint8_t*)0x7fff001fee74 = t387;
    *(uint8_t*)0x7fff001fee73 = t388;
    *(uint8_t*)0x7fff001fee72 = t389;
    *(uint8_t*)0x7fff001fee71 = t390;
    *(uint64_t*)0x7fff001fee70 = v7025;

    // 0x14274529e: add ebx, r12d
    *(bytes<0>*)<sym> = t391;

    // 0x1427452a1: neg ebx
    *(bytes<0>*)<sym> = t392;

    // 0x1427452a5: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t393;

    // 0x1427452ae: and ecx, r12d
    *(bytes<0>*)<sym> = t394;

    // 0x1427452b1: or ecx, eax
    *(bytes<0>*)<sym> = t395;

    // 0x1427452b3: add ecx, esi
    *(bytes<0>*)<sym> = t396;

    // 0x1427452b5: add r14d, r10d
    *(bytes<0>*)<sym> = t375;

    // 0x1427452bb: sub r14d, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x1427452e4: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t398;
    *(uint8_t*)0x7fff001fef2e = t399;
    *(uint8_t*)0x7fff001fef2d = t400;
    *(uint8_t*)0x7fff001fef2c = t401;
    *(uint8_t*)0x7fff001fef2b = t402;
    *(uint8_t*)0x7fff001fef2a = t403;
    *(uint8_t*)0x7fff001fef29 = t404;
    *(uint64_t*)0x7fff001fef28 = v7162;

    // 0x1427453d1: mov qword ptr [r13 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7413;

    // 0x142745438: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t405;
    *(uint8_t*)0x7fff001fef46 = t406;
    *(uint8_t*)0x7fff001fef45 = t407;
    *(uint8_t*)0x7fff001fef44 = t408;
    *(uint8_t*)0x7fff001fef43 = t409;
    *(uint8_t*)0x7fff001fef42 = t410;
    *(uint8_t*)0x7fff001fef41 = t411;
    *(uint64_t*)0x7fff001fef40 = v7503;

    // 0x142745446: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t412;
    *(uint8_t*)0x7fff001fef66 = t413;
    *(uint8_t*)0x7fff001fef65 = t414;
    *(uint8_t*)0x7fff001fef64 = t415;
    *(uint8_t*)0x7fff001fef63 = t416;
    *(uint8_t*)0x7fff001fef62 = t417;
    *(uint8_t*)0x7fff001fef61 = t418;
    *(uint64_t*)0x7fff001fef60 = v7522;

    // 0x142745463: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t419;
    *(uint8_t*)0x7fff001fefb6 = t420;
    *(uint8_t*)0x7fff001fefb5 = t421;
    *(uint8_t*)0x7fff001fefb4 = t422;
    *(uint8_t*)0x7fff001fefb3 = t423;
    *(uint8_t*)0x7fff001fefb2 = t424;
    *(uint8_t*)0x7fff001fefb1 = t425;
    *(uint64_t*)0x7fff001fefb0 = v7551;

    // 0x1427454cf: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7668;

    // 0x14221c045: push rbp
    *(uint8_t*)0x7fff001fee37 = t426;
    *(uint8_t*)0x7fff001fee36 = t427;
    *(uint8_t*)0x7fff001fee35 = t428;
    *(uint8_t*)0x7fff001fee34 = t429;
    *(uint8_t*)0x7fff001fee33 = t430;
    *(uint8_t*)0x7fff001fee32 = t431;
    *(uint8_t*)0x7fff001fee31 = t432;
    *(uint64_t*)0x7fff001fee30 = v7887;

    // 0x14221c058: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v7914;

    // 0x14221c085: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf77bdd9a62fd73c8;

    // 0x14221c0b7: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v7927;

    // 0x14221c0c1: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8014;

    // 0x14221c0e6: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7957;

    // 0x14221c0f0: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8083;

    // 0x14221c1eb: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8133;

    // 0x14221c1fd: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v7877;

    // 0x14221c21f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221c22c: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8449;

    // 0x14221c257: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8a522faae3515cf4;

    // 0x14221c25d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8518;

    // 0x14221c2f7: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v8558;

    // 0x14221c320: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8658;

    // 0x14221c370: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14221c37d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8853;

    // 0x14221c3b3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v8933;

    // 0x14221c42d: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9061;

    // 0x14221c43f: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t433;
    *(uint8_t*)0x7fff001fed96 = t434;
    *(uint8_t*)0x7fff001fed95 = t435;
    *(uint8_t*)0x7fff001fed94 = t436;
    *(uint8_t*)0x7fff001fed93 = t437;
    *(uint8_t*)0x7fff001fed92 = t438;
    *(uint8_t*)0x7fff001fed91 = t439;
    *(uint64_t*)0x7fff001fed90 = v9082;

    // 0x14221c505: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t440;
    *(uint8_t*)0x7fff001fed2e = t441;
    *(uint8_t*)0x7fff001fed2d = t442;
    *(uint8_t*)0x7fff001fed2c = t443;
    *(uint8_t*)0x7fff001fed2b = t444;
    *(uint8_t*)0x7fff001fed2a = t445;
    *(uint8_t*)0x7fff001fed29 = t446;
    *(uint64_t*)0x7fff001fed28 = v9097;

    // 0x14221c57f: cmp rbx, rcx
    *(bytes<0>*)<sym> = t447;

    // 0x14221c5b1: and r10d, edi
    *(bytes<0>*)<sym> = t448;

    // 0x14221c5b4: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = t449;
    *(uint8_t*)0x7fff001fee0e = t450;
    *(uint8_t*)0x7fff001fee0d = t451;
    *(uint8_t*)0x7fff001fee0c = t452;
    *(uint8_t*)0x7fff001fee0b = t453;
    *(uint8_t*)0x7fff001fee0a = t454;
    *(uint8_t*)0x7fff001fee09 = t455;
    *(uint64_t*)0x7fff001fee08 = v9503;

    // 0x14221c5c5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xfa;
    *(uint8_t*)0x7fff001fed36 = 0x27;
    *(uint8_t*)0x7fff001fed35 = 0xdb;
    *(uint8_t*)0x7fff001fed34 = 0x69;
    *(uint8_t*)0x7fff001fed33 = 0xab;
    *(uint8_t*)0x7fff001fed32 = 0x5;
    *(uint8_t*)0x7fff001fed31 = 0xa8;
    *(uint64_t*)0x7fff001fed30 = v9532;

    // 0x14221c5d3: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x60;
    *(uint8_t*)0x7fff001fed86 = 0x24;
    *(uint8_t*)0x7fff001fed85 = 0xbf;
    *(uint8_t*)0x7fff001fed84 = 0xa3;
    *(uint8_t*)0x7fff001fed83 = 0xfe;
    *(uint8_t*)0x7fff001fed82 = 0xf4;
    *(uint8_t*)0x7fff001fed81 = 0xc4;
    *(uint64_t*)0x7fff001fed80 = v7929;

    // 0x14221c5dd: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v9569;

    // 0x14221c6b3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9816;

    // 0x14221c6ff: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd4b5f701a66bd77;

    // 0x14221c712: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9930;

    // 0x14221c745: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x8;
    *(uint8_t*)0x7fff001fed3e = 0x63;
    *(uint8_t*)0x7fff001fed3d = 0x93;
    *(uint8_t*)0x7fff001fed3c = 0xb8;
    *(uint8_t*)0x7fff001fed3b = 0x3d;
    *(uint8_t*)0x7fff001fed3a = 0x7b;
    *(uint8_t*)0x7fff001fed39 = 0xa3;
    *(uint64_t*)0x7fff001fed38 = v10001;

    // 0x14221c755: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t456;
    *(uint8_t*)0x7fff001fed66 = t457;
    *(uint8_t*)0x7fff001fed65 = t458;
    *(uint8_t*)0x7fff001fed64 = t459;
    *(uint8_t*)0x7fff001fed63 = t460;
    *(uint8_t*)0x7fff001fed62 = t461;
    *(uint8_t*)0x7fff001fed61 = t462;
    *(uint64_t*)0x7fff001fed60 = v10019;

    // 0x14221c814: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v10245;

    // 0x14221c835: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10281;

    // 0x14221c847: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x5a;
    *(uint8_t*)0x7fff001fed76 = 0x5c;
    *(uint8_t*)0x7fff001fed75 = 0x4b;
    *(uint8_t*)0x7fff001fed74 = 0xb8;
    *(uint8_t*)0x7fff001fed73 = 0x3f;
    *(uint8_t*)0x7fff001fed72 = 0x92;
    *(uint8_t*)0x7fff001fed71 = 0xa;
    *(uint64_t*)0x7fff001fed70 = v10307;

    // 0x14221c852: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t463;
    *(uint8_t*)0x7fff001fed4e = t464;
    *(uint8_t*)0x7fff001fed4d = t465;
    *(uint8_t*)0x7fff001fed4c = t466;
    *(uint8_t*)0x7fff001fed4b = t467;
    *(uint8_t*)0x7fff001fed4a = t468;
    *(uint8_t*)0x7fff001fed49 = t469;
    *(uint64_t*)0x7fff001fed48 = v10320;

    // 0x14221c85d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t470;
    *(uint8_t*)0x7fff001fee2e = t471;
    *(uint8_t*)0x7fff001fee2d = t472;
    *(uint8_t*)0x7fff001fee2c = t473;
    *(uint8_t*)0x7fff001fee2b = t474;
    *(uint8_t*)0x7fff001fee2a = t475;
    *(uint8_t*)0x7fff001fee29 = t476;
    *(uint64_t*)0x7fff001fee28 = v10333;

    // 0x14221c86c: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t477;
    *(uint8_t*)0x7fff001fedb6 = t478;
    *(uint8_t*)0x7fff001fedb5 = t479;
    *(uint8_t*)0x7fff001fedb4 = t480;
    *(uint8_t*)0x7fff001fedb3 = t481;
    *(uint8_t*)0x7fff001fedb2 = t482;
    *(uint8_t*)0x7fff001fedb1 = t483;
    *(uint64_t*)0x7fff001fedb0 = v10348;

    // 0x14221c877: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t484;
    *(uint8_t*)0x7fff001fedae = t485;
    *(uint8_t*)0x7fff001fedad = t486;
    *(uint8_t*)0x7fff001fedac = t487;
    *(uint8_t*)0x7fff001fedab = t488;
    *(uint8_t*)0x7fff001fedaa = t489;
    *(uint8_t*)0x7fff001feda9 = t490;
    *(uint64_t*)0x7fff001feda8 = v10361;

    // 0x14221c885: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t491;
    *(uint8_t*)0x7fff001fed46 = t492;
    *(uint8_t*)0x7fff001fed45 = t493;
    *(uint8_t*)0x7fff001fed44 = t494;
    *(uint8_t*)0x7fff001fed43 = t495;
    *(uint8_t*)0x7fff001fed42 = t496;
    *(uint8_t*)0x7fff001fed41 = t497;
    *(uint64_t*)0x7fff001fed40 = v10374;

    // 0x14221c893: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t498;
    *(uint8_t*)0x7fff001fedf6 = t499;
    *(uint8_t*)0x7fff001fedf5 = t500;
    *(uint8_t*)0x7fff001fedf4 = t501;
    *(uint8_t*)0x7fff001fedf3 = t502;
    *(uint8_t*)0x7fff001fedf2 = t503;
    *(uint8_t*)0x7fff001fedf1 = t504;
    *(uint64_t*)0x7fff001fedf0 = v10387;

    // 0x14221c89e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t505;
    *(uint8_t*)0x7fff001fedbe = t506;
    *(uint8_t*)0x7fff001fedbd = t507;
    *(uint8_t*)0x7fff001fedbc = t508;
    *(uint8_t*)0x7fff001fedbb = t509;
    *(uint8_t*)0x7fff001fedba = t510;
    *(uint8_t*)0x7fff001fedb9 = t511;
    *(uint64_t*)0x7fff001fedb8 = v10400;

    // 0x14221c8a9: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t512;
    *(uint8_t*)0x7fff001fed8e = t513;
    *(uint8_t*)0x7fff001fed8d = t514;
    *(uint8_t*)0x7fff001fed8c = t515;
    *(uint8_t*)0x7fff001fed8b = t516;
    *(uint8_t*)0x7fff001fed8a = t517;
    *(uint8_t*)0x7fff001fed89 = t518;
    *(uint64_t*)0x7fff001fed88 = v10413;

    // 0x14221c8d4: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10436;

    // 0x14221c91c: mov qword ptr [rcx + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10495;

    // 0x14221c93d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xfae407d5124d98f2;

    // 0x14221c9d3: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0xb9;
    *(uint8_t*)0x7fff001fed9e = 0x7b;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0xbf;
    *(uint8_t*)0x7fff001fed9b = 0x48;
    *(uint8_t*)0x7fff001fed9a = 0xcf;
    *(uint8_t*)0x7fff001fed99 = 0xdf;
    *(uint64_t*)0x7fff001fed98 = v10717;

    // 0x14221c9e3: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10556;

    // 0x14221ca1c: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10699;

    // 0x14221ca23: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t519;
    *(uint8_t*)0x7fff001fedde = t520;
    *(uint8_t*)0x7fff001feddd = t521;
    *(uint8_t*)0x7fff001feddc = t522;
    *(uint8_t*)0x7fff001feddb = t523;
    *(uint8_t*)0x7fff001fedda = t524;
    *(uint8_t*)0x7fff001fedd9 = t525;
    *(uint64_t*)0x7fff001fedd8 = v10843;

    // 0x14221caac: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11018;

    // 0x14221cad4: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11090;

    // 0x14221cb34: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t526;
    *(uint8_t*)0x7fff001fee2e = t527;
    *(uint8_t*)0x7fff001fee2d = t528;
    *(uint8_t*)0x7fff001fee2c = t529;
    *(uint8_t*)0x7fff001fee2b = t530;
    *(uint8_t*)0x7fff001fee2a = t531;
    *(uint8_t*)0x7fff001fee29 = t532;
    *(uint64_t*)0x7fff001fee28 = v11227;

    // 0x14221cb3e: or ecx, r13d
    *(bytes<0>*)<sym> = t533;

    // 0x14221cb41: lea r11d, [rbx + r13]
    *(bytes<0>*)<sym> = t533;

    // 0x14221cb56: and edi, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x14221cb72: lea r8d, [rcx + r10]
    *(bytes<0>*)<sym> = t535;

    // 0x14221cb76: or ecx, r10d
    *(bytes<0>*)<sym> = t535;

    // 0x14221cb7b: cmp esi, edi
    *(bytes<0>*)<sym> = t536;

    // 0x14221cb82: cmp r11d, edi
    *(bytes<0>*)<sym> = t536;

    // 0x14221cb89: add r8d, edx
    *(bytes<0>*)<sym> = t537;

    // 0x14221cb8f: and r12d, r9d
    *(bytes<0>*)<sym> = t538;

    // 0x14221cb92: sub r8d, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x14221cb95: sub r8d, esi
    *(bytes<0>*)<sym> = t540;

    // 0x14221cb98: and r9d, r8d
    *(bytes<0>*)<sym> = t541;

    // 0x14221cbb0: cmp ebx, r12d
    *(bytes<0>*)<sym> = t542;

    // 0x14221cbb7: add r10d, edx
    *(bytes<0>*)<sym> = t543;

    // 0x14221cbba: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t544;

    // 0x14221cbcb: cmp r9d, r12d
    *(bytes<0>*)<sym> = t545;

    // 0x14221cbd6: mov qword ptr [rdi], r8
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v11505;

    // 0x14221cbd9: mov qword ptr [rdi + 8], r14
    *(uint8_t*)0x7fff001fee4f = t553;
    *(uint8_t*)0x7fff001fee4e = t554;
    *(uint8_t*)0x7fff001fee4d = t555;
    *(uint8_t*)0x7fff001fee4c = t556;
    *(uint8_t*)0x7fff001fee4b = t557;
    *(uint8_t*)0x7fff001fee4a = t558;
    *(uint8_t*)0x7fff001fee49 = t559;
    *(uint64_t*)0x7fff001fee48 = v11114;

    // 0x14221cbe1: mov qword ptr [rdi + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t560;
    *(uint8_t*)0x7fff001fee76 = t561;
    *(uint8_t*)0x7fff001fee75 = t562;
    *(uint8_t*)0x7fff001fee74 = t563;
    *(uint8_t*)0x7fff001fee73 = t564;
    *(uint8_t*)0x7fff001fee72 = t565;
    *(uint8_t*)0x7fff001fee71 = t566;
    *(uint64_t*)0x7fff001fee70 = v11529;

    // 0x14221cbe8: add ecx, esi
    *(bytes<0>*)<sym> = t567;

    // 0x14221cbea: neg ecx
    *(bytes<0>*)<sym> = t568;

    // 0x14221cbec: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t569;

    // 0x14221cc13: movzx eax, al
    *(bytes<0>*)<sym> = t570;
    *(bytes<0>*)<sym> = t571;

    // 0x14221cc57: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v11694;

    // 0x14221cc6c: mov qword ptr [rdi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t572;
    *(uint8_t*)0x7fff001fef2e = t573;
    *(uint8_t*)0x7fff001fef2d = t574;
    *(uint8_t*)0x7fff001fef2c = t575;
    *(uint8_t*)0x7fff001fef2b = t576;
    *(uint8_t*)0x7fff001fef2a = t577;
    *(uint8_t*)0x7fff001fef29 = t578;
    *(uint64_t*)0x7fff001fef28 = v11722;

    // 0x14221ccae: mov r8d, dword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = t579;

    // 0x14221ccc9: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t580;
    *(uint8_t*)0x7fff001fed8e = t581;
    *(uint8_t*)0x7fff001fed8d = t582;
    *(uint8_t*)0x7fff001fed8c = t583;
    *(uint8_t*)0x7fff001fed8b = t584;
    *(uint8_t*)0x7fff001fed8a = t585;
    *(uint8_t*)0x7fff001fed89 = t586;
    *(uint64_t*)0x7fff001fed88 = v11802;

    // 0x14221ccd7: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t587;
    *(uint8_t*)0x7fff001fedae = t588;
    *(uint8_t*)0x7fff001fedad = t589;
    *(uint8_t*)0x7fff001fedac = t590;
    *(uint8_t*)0x7fff001fedab = t591;
    *(uint8_t*)0x7fff001fedaa = t592;
    *(uint8_t*)0x7fff001feda9 = t593;
    *(uint64_t*)0x7fff001feda8 = v11823;

    // 0x14221cce2: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t594;
    *(uint8_t*)0x7fff001fedf6 = t595;
    *(uint8_t*)0x7fff001fedf5 = t596;
    *(uint8_t*)0x7fff001fedf4 = t597;
    *(uint8_t*)0x7fff001fedf3 = t598;
    *(uint8_t*)0x7fff001fedf2 = t599;
    *(uint8_t*)0x7fff001fedf1 = t600;
    *(uint64_t*)0x7fff001fedf0 = v11838;

    // 0x14221cced: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v11859;

    // 0x14221cd09: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t601;
    *(uint8_t*)0x7fff001fedb6 = t602;
    *(uint8_t*)0x7fff001fedb5 = t603;
    *(uint8_t*)0x7fff001fedb4 = t604;
    *(uint8_t*)0x7fff001fedb3 = t605;
    *(uint8_t*)0x7fff001fedb2 = t606;
    *(uint8_t*)0x7fff001fedb1 = t607;
    *(uint64_t*)0x7fff001fedb0 = v11886;

    // 0x14221cd1e: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11911;

    // 0x14221cd50: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11948;

    // 0x14221cee2: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v12394;

    // 0x14221cf15: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12443;

    // 0x14221cf2a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12478;

    // 0x14221cf46: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12513;

    // 0x14221cf77: mov qword ptr [r8 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12594;

    // 0x14221cfb6: mov qword ptr [r8 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t608;
    *(uint8_t*)0x7fff001fef46 = t609;
    *(uint8_t*)0x7fff001fef45 = t610;
    *(uint8_t*)0x7fff001fef44 = t611;
    *(uint8_t*)0x7fff001fef43 = t612;
    *(uint8_t*)0x7fff001fef42 = t613;
    *(uint8_t*)0x7fff001fef41 = t614;
    *(uint64_t*)0x7fff001fef40 = v12685;

    // 0x14221cfcb: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t615;
    *(uint8_t*)0x7fff001fef66 = t616;
    *(uint8_t*)0x7fff001fef65 = t617;
    *(uint8_t*)0x7fff001fef64 = t618;
    *(uint8_t*)0x7fff001fef63 = t619;
    *(uint8_t*)0x7fff001fef62 = t620;
    *(uint8_t*)0x7fff001fef61 = t621;
    *(uint64_t*)0x7fff001fef60 = v12706;

    // 0x14221d035: mov qword ptr [r9 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t622;
    *(uint8_t*)0x7fff001fefb6 = t623;
    *(uint8_t*)0x7fff001fefb5 = t624;
    *(uint8_t*)0x7fff001fefb4 = t625;
    *(uint8_t*)0x7fff001fefb3 = t626;
    *(uint8_t*)0x7fff001fefb2 = t627;
    *(uint8_t*)0x7fff001fefb1 = t628;
    *(uint64_t*)0x7fff001fefb0 = v12847;

    // 0x14221d09a: mov qword ptr [r9 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12952;

    // 0x140411411: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x14;
    *(uint64_t*)0x7fff001fee38 = 0x140411416;

    // 0x14041141e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x14;
    *(uint64_t*)0x7fff001feff8 = 0x140411422;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t629;
    *(uint8_t*)0x7fff001feff6 = t630;
    *(uint8_t*)0x7fff001feff5 = t631;
    *(uint8_t*)0x7fff001feff4 = t632;
    *(uint8_t*)0x7fff001feff3 = t633;
    *(uint8_t*)0x7fff001feff2 = t634;
    *(uint8_t*)0x7fff001feff1 = t635;
    *(uint64_t*)0x7fff001feff0 = v13109;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t636;
    *(uint8_t*)0x7fff001fefee = t637;
    *(uint8_t*)0x7fff001fefed = t638;
    *(uint8_t*)0x7fff001fefec = t639;
    *(uint8_t*)0x7fff001fefeb = t640;
    *(uint8_t*)0x7fff001fefea = t641;
    *(uint8_t*)0x7fff001fefe9 = t642;
    *(uint64_t*)0x7fff001fefe8 = v13117;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t643;
    *(uint8_t*)0x7fff001fefe6 = t644;
    *(uint8_t*)0x7fff001fefe5 = t645;
    *(uint8_t*)0x7fff001fefe4 = t646;
    *(uint8_t*)0x7fff001fefe3 = t647;
    *(uint8_t*)0x7fff001fefe2 = t648;
    *(uint8_t*)0x7fff001fefe1 = t649;
    *(uint64_t*)0x7fff001fefe0 = v13149;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t650;
    *(uint8_t*)0x7fff001fefde = t651;
    *(uint8_t*)0x7fff001fefdd = t652;
    *(uint8_t*)0x7fff001fefdc = t653;
    *(uint8_t*)0x7fff001fefdb = t654;
    *(uint8_t*)0x7fff001fefda = t655;
    *(uint8_t*)0x7fff001fefd9 = t656;
    *(uint64_t*)0x7fff001fefd8 = v13147;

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
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t658;
    *(uint8_t*)0x0 = t658;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t659;
    *(uint8_t*)0x0 = t659;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t660;
    *(uint8_t*)0x0 = t660;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t661;
    *(uint8_t*)0x0 = t661;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t662;
    *(uint8_t*)0x0 = t662;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t663;
    *(uint8_t*)0x0 = t663;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t664;
    *(uint8_t*)0x0 = t664;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t665;
    *(uint8_t*)0x0 = t665;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t666;
    *(uint8_t*)0x0 = t666;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t667;
    *(uint8_t*)0x0 = t667;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t668;
    *(uint8_t*)0x0 = t668;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t669;
    *(uint8_t*)0x0 = t669;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t670;
    *(uint8_t*)0x0 = t670;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t671;
    *(uint8_t*)0x0 = t671;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t672;
    *(uint8_t*)0x0 = t672;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t673;
    *(uint8_t*)0x0 = t673;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;
```
