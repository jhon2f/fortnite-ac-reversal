# Devirtualized pseudocode — chain driver_1403dffa0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403dffa0` |
| seed | `0x521d6de012fdea3c` |
| insns_emulated | `4000` |
| expected_insns | `1865` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255fa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1763 |
| raw mem_writes | 5730 |
| stmts after lifting | 3501 |
| constant-only writes before fold | 2140 |
| constant-only writes after fold  | 2140 |
| byte-stores coalesced | 172 |
| stmts killed by DCE | 1545 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255fc
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v5729 - v6170)
    t3 = (v6177 + v6185)
    t4 = (v6170 + v6233)
    t5 = (v6247 - v6237)
    t6 = (v6249 + v6185)
    t7 = (v6187 - v6269)
    t8 = (v6293 - v6237)
    t9 = (v6324 + v6316)
   t10 = (v6378 + v6370)
   t11 = (v6409 - v6402)
   t12 = (v6419 + v6411)
   t13 = (v6445 + v6460)
   t14 = (v6245 - v3867)
   t15 = (v6960 + v3867)
   t16 = (v7033 - v7026)
   t17 = (v7043 + v7035)
   t18 = (v7059 + v7053)
   t19 = (v9015 ^ v9011)
   t20 = (v9017 * v9011)
   t21 = (v9028 >> 0x3c)
   t22 = (v9037 >> 0x20)
   t23 = (v9039 >> (zext<64>(extract<7:0>(v9030)) & 0x3f))
   t24 = (v9046 ^ v9024)
   t25 = (v9063 * v9011)
   t26 = (v9078 ^ v9076)
   t27 = (v9080 * v9076)
   t28 = (v9091 >> 0x3c)
   t29 = (v9100 >> 0x20)
   t30 = (v9102 >> (zext<64>(extract<7:0>(v9093)) & 0x3f))
   t31 = (v9118 ^ v9116)
   t32 = (v9120 * v9116)
   t33 = (v9131 >> 0x3c)
   t34 = (v9140 >> 0x20)
   t35 = (v9142 >> (zext<64>(extract<7:0>(v9133)) & 0x3f))
   t36 = (v9109 ^ v9087)
   t37 = (v9156 * v9076)
   t38 = (v9149 ^ v9127)
   t39 = (v9167 * v9116)
   t40 = (v9174 ^ v9163)
   t41 = (v9185 ^ v9178)
   t42 = (v9196 ^ v9194)
   t43 = (v9198 * v9194)
   t44 = (v9209 >> 0x3c)
   t45 = (v9218 >> 0x20)
   t46 = (v9220 >> (zext<64>(extract<7:0>(v9211)) & 0x3f))
   t47 = (v9227 ^ v9205)
   t48 = (v9234 * v9194)
   t49 = (v9241 ^ v9163)
   t50 = (v9252 ^ v9245)
   t51 = (v9074 ^ v9163)
   t52 = (v9304 + v9286)
   t53 = (v9254 | v9187)
   t54 = concat(0x0, ((v9326 == 1) ? 0x1 : 0x0))
   t55 = (v9013 ^ v9330)
   t56 = (v9332 * v9330)
   t57 = (v9343 >> 0x3c)
   t58 = (v9352 >> 0x20)
   t59 = (v9354 >> (zext<64>(extract<7:0>(v9345)) & 0x3f))
   t60 = (v9361 ^ v9339)
   t61 = (v9368 * v9330)
   t62 = (v9375 ^ v9163)
   t63 = concat(0x0, ((v9401 == 1) ? 0x1 : 0x0))
   t64 = zext<?>(v9453)
   t65 = (v9306 * v9461)
   t66 = (v9560 - v9536)
   t67 = (v9570 + v9536)
   t68 = (v9862 - v9854)
   t69 = (v9872 + v9864)
   t70 = (v9963 - v9926)
   t71 = (v10015 + v9965)
   t72 = (v10235 - v10209)
   t73 = (v10434 - v9926)
   t74 = (v10465 + v10457)
   t75 = zext<?>(v10481)
   t76 = zext<?>(v10511)
   t77 = (v10519 >> 0x1f)
   t78 = concat(0x0, (((~(v10575) & ~(v10579)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v10583)
   t80 = (v10602 << 0x1f)
   t81 = (v10512 | v10612)
   t82 = zext<?>(v10626)
   t83 = (v10479 >> 0x3e)
   t84 = concat(extract<63:8>(v10627), (((~(v10675) & ~(v10679)) == 1) ? 0x1 : 0x0))
   t85 = concat(extract<63:8>(v10584), ((v10688 == 1) ? 0x1 : 0x0))
   t86 = concat(0x0, ((((~(v10575) & ~(v10579)) == 1) ? 0x1 : 0x0) & ((v10688 == 1) ? 0x1 : 0x0)))
   t87 = concat(0x0, (((((~(v10575) & ~(v10579)) == 1) ? 0x1 : 0x0) & ((v10688 == 1) ? 0x1 : 0x0)) | (((~(v10675) & ~(v10679)) == 1) ? 0x1 : 0x0)))
   t88 = concat(extract<63:8>(v10584), 0x0)
   t89 = concat(0x0, ((((((~(v10575) & ~(v10579)) == 1) ? 0x1 : 0x0) & ((v10688 == 1) ? 0x1 : 0x0)) | (((~(v10675) & ~(v10679)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10657)))
   t90 = (v10755 & v10619)
   t91 = zext<?>(v10765)
   t92 = (v10766 << 0x3e)
   t93 = (v10757 | v10768)
   t94 = (v10784 ^ v10782)
   t95 = (v10786 * v10782)
   t96 = (v10797 >> 0x3c)
   t97 = (v10806 >> 0x20)
   t98 = (v10808 >> (zext<64>(extract<7:0>(v10799)) & 0x3f))
   t99 = (v10815 ^ v10793)
  t100 = (v10839 * v10782)
  t101 = (v10852 ^ v10850)
  t102 = (v10854 * v10850)
  t103 = (v10865 >> 0x3c)
  t104 = (v10874 >> 0x20)
  t105 = (v10876 >> (zext<64>(extract<7:0>(v10867)) & 0x3f))
  t106 = (v10883 ^ v10861)
  t107 = (v10890 * v10850)
  t108 = (v10846 ^ v10897)
  t109 = (v10908 ^ v10901)
  t110 = (v10919 ^ v10917)
  t111 = (v10921 * v10917)
  t112 = (v10932 >> 0x3c)
  t113 = (v10941 >> 0x20)
  t114 = (v10943 >> (zext<64>(extract<7:0>(v10934)) & 0x3f))
  t115 = (v10950 ^ v10928)
  t116 = (v10957 * v10917)
  t117 = (v10964 ^ v10897)
  t118 = (v10975 ^ v10968)
  t119 = (v10977 | v10910)
  t120 = concat(0xb25d5329564b13, ((v10989 == 1) ? 0x1 : 0x0))
  t121 = (v11002 ^ v11000)
  t122 = (v11004 * v11000)
  t123 = (v11015 >> 0x3c)
  t124 = (v11024 >> 0x20)
  t125 = (v11026 >> (zext<64>(extract<7:0>(v11017)) & 0x3f))
  t126 = (v11033 ^ v11011)
  t127 = (v11040 * v11000)
  t128 = (v11047 ^ v10897)
  t129 = concat(0x0, ((v11073 == 1) ? 0x1 : 0x0))
  t130 = (v10775 ^ v11086)
  t131 = (v11088 * v11086)
  t132 = (v11099 >> 0x3c)
  t133 = (v11108 >> 0x20)
  t134 = (v11110 >> (zext<64>(extract<7:0>(v11101)) & 0x3f))
  t135 = (v11117 ^ v11095)
  t136 = (v11124 * v11086)
  t137 = (v11131 ^ v10897)
  t138 = (v11142 - v10209)
  t139 = (v11168 + v11160)
  t140 = (v9926 + v7285)
  t141 = (v11222 - v11224)
  t142 = (v11262 * v11226)
  t143 = -(v11224)
  t144 = (v11224 + v11264)
  t145 = (v11268 - v11264)
  t146 = (v11226 - v11264)
  t147 = (v11276 + v11302)
  t148 = (v11300 - v11302)
  t149 = (v11403 - v11405)
  t150 = (0xd79e2 + (v11707 + v11214))
  t151 = (v11907 * v11911)
  t152 = (v11917 - v11913)
  t153 = (v11933 + v11925)
  t154 = (v11913 + v11897)
  t155 = (v11909 - v11913)
  t156 = (v11943 + v11955)
  t157 = (v11967 - v11955)
  t158 = (v12037 - v12035)
  t159 = (v12047 + v12039)
  t160 = (v12071 - v12063)
  t161 = (v12081 + v12073)
  t162 = (v12105 - v12097)
  t163 = (v11135 - v12097)
  t164 = (v12137 + v12129)
  t165 = (v12097 + v7285)
  t166 = (v12163 + v12155)
  t167 = (v12196 * v11911)
  t168 = (v12202 * v11911)
  t169 = (v12208 + v12204)
  t170 = (v12204 - v12218)
  t171 = (v11707 + v12222)
  t172 = (v12250 + v12242)
  t173 = (v12272 + v12264)
  t174 = (v12294 + v12286)
  t175 = (v12316 + v12308)
  t176 = (v12198 + v7401)
  t177 = (v12330 + v12218)
  t178 = (v12386 + v12378)
  t179 = (v12388 + v11709)
  t180 = (v12572 * v12570)
  t181 = (v12578 >> 0x20)
  t182 = (v12587 >> 0x3c)
  t183 = (v12580 >> (zext<64>(extract<7:0>(v12589)) & 0x3f))
  t184 = (v12596 ^ v12574)
  t185 = (v12605 * v12570)
  t186 = (v12612 ^ v12566)
  t187 = (v12568 << 0x30)
  t188 = (v12637 * v12616)
  t189 = -(v12639)
  t190 = (v12655 * v12616)
  t191 = (v12661 ^ v12566)
  t192 = (v12663 ^ v12657)
  t193 = (v12677 * v12616)
  t194 = (v12683 - v12679)
  t195 = extract<63:56>(v2048)
  t196 = extract<55:48>(v2048)
  t197 = extract<47:40>(v2048)
  t198 = extract<39:32>(v2048)
  t199 = extract<31:24>(v2048)
  t200 = extract<23:16>(v2048)
  t201 = extract<15:8>(v2048)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2054)
  t210 = extract<55:48>(v2054)
  t211 = extract<47:40>(v2054)
  t212 = extract<39:32>(v2054)
  t213 = extract<31:24>(v2054)
  t214 = extract<23:16>(v2054)
  t215 = extract<15:8>(v2054)
  t216 = extract<63:56>(v2058)
  t217 = extract<55:48>(v2058)
  t218 = extract<47:40>(v2058)
  t219 = extract<39:32>(v2058)
  t220 = extract<31:24>(v2058)
  t221 = extract<23:16>(v2058)
  t222 = extract<15:8>(v2058)
  t223 = extract<63:56>(v2056)
  t224 = extract<55:48>(v2056)
  t225 = extract<47:40>(v2056)
  t226 = extract<39:32>(v2056)
  t227 = extract<31:24>(v2056)
  t228 = extract<23:16>(v2056)
  t229 = extract<15:8>(v2056)
  t230 = extract<63:56>(v2051)
  t231 = extract<55:48>(v2051)
  t232 = extract<47:40>(v2051)
  t233 = extract<39:32>(v2051)
  t234 = extract<31:24>(v2051)
  t235 = extract<23:16>(v2051)
  t236 = extract<15:8>(v2051)
  t237 = extract<63:56>(v2053)
  t238 = extract<55:48>(v2053)
  t239 = extract<47:40>(v2053)
  t240 = extract<39:32>(v2053)
  t241 = extract<31:24>(v2053)
  t242 = extract<23:16>(v2053)
  t243 = extract<15:8>(v2053)
  t244 = extract<63:56>(v2055)
  t245 = extract<55:48>(v2055)
  t246 = extract<47:40>(v2055)
  t247 = extract<39:32>(v2055)
  t248 = extract<31:24>(v2055)
  t249 = extract<23:16>(v2055)
  t250 = extract<15:8>(v2055)
  t251 = extract<63:56>(v2057)
  t252 = extract<55:48>(v2057)
  t253 = extract<47:40>(v2057)
  t254 = extract<39:32>(v2057)
  t255 = extract<31:24>(v2057)
  t256 = extract<23:16>(v2057)
  t257 = extract<15:8>(v2057)
  t258 = extract<63:56>(v2403)
  t259 = extract<55:48>(v2403)
  t260 = extract<47:40>(v2403)
  t261 = extract<39:32>(v2403)
  t262 = extract<31:24>(v2403)
  t263 = extract<23:16>(v2403)
  t264 = extract<15:8>(v2403)
  t265 = extract<63:56>(v2059)
  t266 = extract<55:48>(v2059)
  t267 = extract<47:40>(v2059)
  t268 = extract<39:32>(v2059)
  t269 = extract<31:24>(v2059)
  t270 = extract<23:16>(v2059)
  t271 = extract<15:8>(v2059)
  t272 = extract<63:56>(v2049)
  t273 = extract<55:48>(v2049)
  t274 = extract<47:40>(v2049)
  t275 = extract<39:32>(v2049)
  t276 = extract<31:24>(v2049)
  t277 = extract<23:16>(v2049)
  t278 = extract<15:8>(v2049)
  t279 = extract<63:56>(v5544)
  t280 = extract<55:48>(v5544)
  t281 = extract<47:40>(v5544)
  t282 = extract<39:32>(v5544)
  t283 = extract<31:24>(v5544)
  t284 = extract<23:16>(v5544)
  t285 = extract<15:8>(v5544)
  t286 = extract<63:56>(v5559)
  t287 = extract<55:48>(v5559)
  t288 = extract<47:40>(v5559)
  t289 = extract<39:32>(v5559)
  t290 = extract<31:24>(v5559)
  t291 = extract<23:16>(v5559)
  t292 = extract<15:8>(v5559)
  t293 = extract<63:56>(v5574)
  t294 = extract<55:48>(v5574)
  t295 = extract<47:40>(v5574)
  t296 = extract<39:32>(v5574)
  t297 = extract<31:24>(v5574)
  t298 = extract<23:16>(v5574)
  t299 = extract<15:8>(v5574)
  t300 = extract<63:56>(v5731)
  t301 = extract<55:48>(v5731)
  t302 = extract<47:40>(v5731)
  t303 = extract<39:32>(v5731)
  t304 = extract<31:24>(v5731)
  t305 = extract<23:16>(v5731)
  t306 = extract<15:8>(v5731)
  t307 = extract<63:56>(v5757)
  t308 = extract<55:48>(v5757)
  t309 = extract<47:40>(v5757)
  t310 = extract<39:32>(v5757)
  t311 = extract<31:24>(v5757)
  t312 = extract<23:16>(v5757)
  t313 = extract<15:8>(v5757)
  t314 = extract<63:56>(v5770)
  t315 = extract<55:48>(v5770)
  t316 = extract<47:40>(v5770)
  t317 = extract<39:32>(v5770)
  t318 = extract<31:24>(v5770)
  t319 = extract<23:16>(v5770)
  t320 = extract<15:8>(v5770)
  t321 = extract<63:56>(v6498)
  t322 = extract<55:48>(v6498)
  t323 = extract<47:40>(v6498)
  t324 = extract<39:32>(v6498)
  t325 = extract<31:24>(v6498)
  t326 = extract<23:16>(v6498)
  t327 = extract<15:8>(v6498)
  t328 = extract<63:56>(v6392)
  t329 = extract<55:48>(v6392)
  t330 = extract<47:40>(v6392)
  t331 = extract<39:32>(v6392)
  t332 = extract<31:24>(v6392)
  t333 = extract<23:16>(v6392)
  t334 = extract<15:8>(v6392)
  t335 = extract<63:56>(v6464)
  t336 = extract<55:48>(v6464)
  t337 = extract<47:40>(v6464)
  t338 = extract<39:32>(v6464)
  t339 = extract<31:24>(v6464)
  t340 = extract<23:16>(v6464)
  t341 = extract<15:8>(v6464)
  t342 = extract<63:56>(v6964)
  t343 = extract<55:48>(v6964)
  t344 = extract<47:40>(v6964)
  t345 = extract<39:32>(v6964)
  t346 = extract<31:24>(v6964)
  t347 = extract<23:16>(v6964)
  t348 = extract<15:8>(v6964)
  t349 = extract<63:56>(v6985)
  t350 = extract<55:48>(v6985)
  t351 = extract<47:40>(v6985)
  t352 = extract<39:32>(v6985)
  t353 = extract<31:24>(v6985)
  t354 = extract<23:16>(v6985)
  t355 = extract<15:8>(v6985)
  t356 = extract<63:56>(v6998)
  t357 = extract<55:48>(v6998)
  t358 = extract<47:40>(v6998)
  t359 = extract<39:32>(v6998)
  t360 = extract<31:24>(v6998)
  t361 = extract<23:16>(v6998)
  t362 = extract<15:8>(v6998)
  t363 = extract<63:56>(v7011)
  t364 = extract<55:48>(v7011)
  t365 = extract<47:40>(v7011)
  t366 = extract<39:32>(v7011)
  t367 = extract<31:24>(v7011)
  t368 = extract<23:16>(v7011)
  t369 = extract<15:8>(v7011)
  t370 = extract<63:56>(v7067)
  t371 = extract<55:48>(v7067)
  t372 = extract<47:40>(v7067)
  t373 = extract<39:32>(v7067)
  t374 = extract<31:24>(v7067)
  t375 = extract<23:16>(v7067)
  t376 = extract<15:8>(v7067)
  t377 = extract<63:56>(v7258)
  t378 = extract<55:48>(v7258)
  t379 = extract<47:40>(v7258)
  t380 = extract<39:32>(v7258)
  t381 = extract<31:24>(v7258)
  t382 = extract<23:16>(v7258)
  t383 = extract<15:8>(v7258)
  t384 = extract<63:56>(v7514)
  t385 = extract<55:48>(v7514)
  t386 = extract<47:40>(v7514)
  t387 = extract<39:32>(v7514)
  t388 = extract<31:24>(v7514)
  t389 = extract<23:16>(v7514)
  t390 = extract<15:8>(v7514)
  t391 = extract<63:56>(v7527)
  t392 = extract<55:48>(v7527)
  t393 = extract<47:40>(v7527)
  t394 = extract<39:32>(v7527)
  t395 = extract<31:24>(v7527)
  t396 = extract<23:16>(v7527)
  t397 = extract<15:8>(v7527)
  t398 = extract<63:56>(v7566)
  t399 = extract<55:48>(v7566)
  t400 = extract<47:40>(v7566)
  t401 = extract<39:32>(v7566)
  t402 = extract<31:24>(v7566)
  t403 = extract<23:16>(v7566)
  t404 = extract<15:8>(v7566)
  t405 = extract<63:56>(v7592)
  t406 = extract<55:48>(v7592)
  t407 = extract<47:40>(v7592)
  t408 = extract<39:32>(v7592)
  t409 = extract<31:24>(v7592)
  t410 = extract<23:16>(v7592)
  t411 = extract<15:8>(v7592)
  t412 = extract<63:56>(v7605)
  t413 = extract<55:48>(v7605)
  t414 = extract<47:40>(v7605)
  t415 = extract<39:32>(v7605)
  t416 = extract<31:24>(v7605)
  t417 = extract<23:16>(v7605)
  t418 = extract<15:8>(v7605)
  t419 = extract<63:56>(v7618)
  t420 = extract<55:48>(v7618)
  t421 = extract<47:40>(v7618)
  t422 = extract<39:32>(v7618)
  t423 = extract<31:24>(v7618)
  t424 = extract<23:16>(v7618)
  t425 = extract<15:8>(v7618)
  t426 = extract<63:56>(v7631)
  t427 = extract<55:48>(v7631)
  t428 = extract<47:40>(v7631)
  t429 = extract<39:32>(v7631)
  t430 = extract<31:24>(v7631)
  t431 = extract<23:16>(v7631)
  t432 = extract<15:8>(v7631)
  t433 = extract<63:56>(v9286)
  t434 = extract<55:48>(v9286)
  t435 = extract<47:40>(v9286)
  t436 = extract<39:32>(v9286)
  t437 = extract<31:24>(v9286)
  t438 = extract<23:16>(v9286)
  t439 = extract<15:8>(v9286)
  t440 = (v9379 - v9386)
  t441 = (extract<31:0>(v9411) & extract<31:0>(v9328))
  t442 = extract<63:56>(v9454)
  t443 = extract<55:48>(v9454)
  t444 = extract<47:40>(v9454)
  t445 = extract<39:32>(v9454)
  t446 = extract<31:24>(v9453)
  t447 = extract<23:16>(v9453)
  t448 = extract<15:8>(v9453)
  t449 = extract<63:56>(v10209)
  t450 = extract<55:48>(v10209)
  t451 = extract<47:40>(v10209)
  t452 = extract<39:32>(v10209)
  t453 = extract<31:24>(v10209)
  t454 = extract<23:16>(v10209)
  t455 = extract<15:8>(v10209)
  t456 = extract<31:0>(v10479)
  t457 = (v10481 & 0x7fffffff)
  t458 = -(v10511)
  t459 = (extract<31:0>(v10521) + extract<31:0>(v10581))
  t460 = (v10583 & 0x7fffffff)
  t461 = -(v10626)
  t462 = ((((((~(v10575) & ~(v10579)) == 1) ? 0x1 : 0x0) & ((v10688 == 1) ? 0x1 : 0x0)) | (((~(v10675) & ~(v10679)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v10657))
  t463 = zext<?>(v10764)
  t464 = (v11051 - v11058)
  t465 = extract<63:56>(v11364)
  t466 = extract<55:48>(v11364)
  t467 = extract<47:40>(v11364)
  t468 = extract<39:32>(v11364)
  t469 = extract<31:24>(v11364)
  t470 = extract<23:16>(v11364)
  t471 = extract<15:8>(v11364)
  t472 = extract<63:56>(v11460)
  t473 = extract<55:48>(v11460)
  t474 = extract<47:40>(v11460)
  t475 = extract<39:32>(v11460)
  t476 = extract<31:24>(v11460)
  t477 = extract<23:16>(v11460)
  t478 = extract<15:8>(v11460)
  t479 = extract<63:56>(v11709)
  t480 = extract<55:48>(v11709)
  t481 = extract<47:40>(v11709)
  t482 = extract<39:32>(v11709)
  t483 = extract<31:24>(v11709)
  t484 = extract<23:16>(v11709)
  t485 = extract<15:8>(v11709)
  t486 = extract<63:56>(v11735)
  t487 = extract<55:48>(v11735)
  t488 = extract<47:40>(v11735)
  t489 = extract<39:32>(v11735)
  t490 = extract<31:24>(v11735)
  t491 = extract<23:16>(v11735)
  t492 = extract<15:8>(v11735)
  t493 = extract<63:56>(v11748)
  t494 = extract<55:48>(v11748)
  t495 = extract<47:40>(v11748)
  t496 = extract<39:32>(v11748)
  t497 = extract<31:24>(v11748)
  t498 = extract<23:16>(v11748)
  t499 = extract<15:8>(v11748)
  t500 = extract<63:56>(v11981)
  t501 = extract<55:48>(v11981)
  t502 = extract<47:40>(v11981)
  t503 = extract<39:32>(v11981)
  t504 = extract<31:24>(v11981)
  t505 = extract<23:16>(v11981)
  t506 = extract<15:8>(v11981)
  t507 = extract<63:56>(v12177)
  t508 = extract<55:48>(v12177)
  t509 = extract<47:40>(v12177)
  t510 = extract<39:32>(v12177)
  t511 = extract<31:24>(v12177)
  t512 = extract<23:16>(v12177)
  t513 = extract<15:8>(v12177)
  t514 = extract<63:56>(v12444)
  t515 = extract<55:48>(v12444)
  t516 = extract<47:40>(v12444)
  t517 = extract<39:32>(v12444)
  t518 = extract<31:24>(v12444)
  t519 = extract<23:16>(v12444)
  t520 = extract<15:8>(v12444)
  t521 = extract<63:56>(v12452)
  t522 = extract<55:48>(v12452)
  t523 = extract<47:40>(v12452)
  t524 = extract<39:32>(v12452)
  t525 = extract<31:24>(v12452)
  t526 = extract<23:16>(v12452)
  t527 = extract<15:8>(v12452)
  t528 = extract<63:56>(v12484)
  t529 = extract<55:48>(v12484)
  t530 = extract<47:40>(v12484)
  t531 = extract<39:32>(v12484)
  t532 = extract<31:24>(v12484)
  t533 = extract<23:16>(v12484)
  t534 = extract<15:8>(v12484)
  t535 = extract<63:56>(v12482)
  t536 = extract<55:48>(v12482)
  t537 = extract<47:40>(v12482)
  t538 = extract<39:32>(v12482)
  t539 = extract<31:24>(v12482)
  t540 = extract<23:16>(v12482)
  t541 = extract<15:8>(v12482)
  t542 = extract<7:0>(v12630)
  t543 = (0x2 * extract<7:0>(v12630))
  t544 = (0x3 * extract<7:0>(v12630))
  t545 = (0x4 * extract<7:0>(v12630))
  t546 = (0x5 * extract<7:0>(v12630))
  t547 = (0x6 * extract<7:0>(v12630))
  t548 = (0x7 * extract<7:0>(v12630))
  t549 = (0x8 * extract<7:0>(v12630))
  t550 = (0x9 * extract<7:0>(v12630))
  t551 = (0xa * extract<7:0>(v12630))
  t552 = (0xb * extract<7:0>(v12630))
  t553 = (0xc * extract<7:0>(v12630))
  t554 = (0xd * extract<7:0>(v12630))
  t555 = (0xe * extract<7:0>(v12630))
  t556 = (0xf * extract<7:0>(v12630))
  t557 = (0x10 * extract<7:0>(v12630))
  t558 = (0x11 * extract<7:0>(v12630))
  t559 = (0x12 * extract<7:0>(v12630))
  t560 = (0x13 * extract<7:0>(v12630))
  t561 = (0x14 * extract<7:0>(v12630))
  t562 = (0x15 * extract<7:0>(v12630))
  t563 = (0x16 * extract<7:0>(v12630))
  t564 = (0x17 * extract<7:0>(v12630))
  t565 = (0x18 * extract<7:0>(v12630))
  t566 = (0x19 * extract<7:0>(v12630))
  t567 = (0x1a * extract<7:0>(v12630))
  t568 = (0x1b * extract<7:0>(v12630))
  t569 = (0x1c * extract<7:0>(v12630))
  t570 = (0x1d * extract<7:0>(v12630))
  t571 = (0x1e * extract<7:0>(v12630))
  t572 = (0x1f * extract<7:0>(v12630))
  t573 = (0x20 * extract<7:0>(v12630))
  t574 = (0x21 * extract<7:0>(v12630))
  t575 = (0x22 * extract<7:0>(v12630))
  t576 = (0x23 * extract<7:0>(v12630))
  t577 = (0x24 * extract<7:0>(v12630))
  t578 = (0x25 * extract<7:0>(v12630))
  t579 = (0x26 * extract<7:0>(v12630))
  t580 = (0x27 * extract<7:0>(v12630))
  t581 = (0x28 * extract<7:0>(v12630))
  t582 = (0x29 * extract<7:0>(v12630))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1417442aa: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140a38a69: mov rbp, rsp
    rbp = v2783;

    // 0x140a38a77: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140a38a7f: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x140a38ac7: seta bl
    rbx = t1;

    // 0x140a38af6: imul rcx, rdx
    rcx = v2860;

    // 0x140a38b06: mov r12, rdi
    r12 = v2816;

    // 0x140a38b09: mov r10, rdi
    r10 = v2816;

    // 0x140a38b16: mov rbx, rdi
    rbx = v2816;

    // 0x140a38b27: mov rcx, r11
    rcx = v2979;

    // 0x140a38b35: mov rax, r9
    rax = v2992;

    // 0x140a38b3c: add rax, r8
    rax = v2959;

    // 0x140a38b3f: mov r14, rax
    r14 = v3005;

    // 0x140a38b42: add rax, rcx
    rax = v2985;

    // 0x140a38b85: mov r10, r12
    r10 = v2948;

    // 0x140a38bad: mov r11, r15
    r11 = v3032;

    // 0x140a38c6e: mov rdx, r12
    rdx = v2948;

    // 0x140a38c71: xor rdx, rax
    rdx = v3504;

    // 0x140a38c78: mov rcx, rdx
    rcx = v3515;

    // 0x140a38c7f: mov rsi, rdx
    rsi = v3515;

    // 0x140a38c8c: mov r8, rsi
    r8 = v3544;

    // 0x140a38c99: mov rsi, r12
    rsi = v2948;

    // 0x140a38c9c: mov r11, r12
    r11 = v2948;

    // 0x140a38c9f: xor rsi, rdx
    rsi = v3553;

    // 0x140a38ca6: mov rcx, rsi
    rcx = v3566;

    // 0x140a38cad: mov rdi, rsi
    rdi = v3566;

    // 0x140a38ced: mov rdx, r12
    rdx = v2948;

    // 0x140a38cf0: xor rdx, rax
    rdx = v3668;

    // 0x140a38cf7: mov rcx, rdx
    rcx = v3679;

    // 0x140a38cfe: mov rsi, rdx
    rsi = v3679;

    // 0x140a38d39: mov rsi, r12
    rsi = v2948;

    // 0x140a38d3c: xor rsi, rdx
    rsi = v3766;

    // 0x140a38d43: mov rcx, rsi
    rcx = v3777;

    // 0x140a38d4a: mov rax, rsi
    rax = v3777;

    // 0x140a38d5b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x140a38d5f: mov rcx, qword ptr [rcx + 0x198]
    rcx = v2729;

    // 0x140a38d70: mov r8, rcx
    r8 = v3819;

    // 0x140a38d73: mov rdi, rcx
    rdi = v3819;

    // 0x140a38d7d: mov rcx, r8
    rcx = v3834;

    // 0x140a38d84: mov rsi, r8
    rsi = v3834;

    // 0x140a38d98: mov r10, rdi
    r10 = v3825;

    // 0x140a38d9b: mov r9, rdi
    r9 = v3825;

    // 0x140a38da5: mov rcx, r10
    rcx = v3876;

    // 0x140a38dac: mov rdi, r10
    rdi = v3876;

    // 0x140a38db3: shr rdi, cl
    rdi = v3891;

    // 0x140a38dce: mov r8, r9
    r8 = v3867;

    // 0x140a38dd1: mov r10, r9
    r10 = v3867;

    // 0x140a38de2: mov rcx, r8
    rcx = v3951;

    // 0x140a38de9: mov rbx, r8
    rbx = v3951;

    // 0x140a38e04: mov rcx, r10
    rcx = v3989;

    // 0x140a38e0b: mov r14, r10
    r14 = v3989;

    // 0x140a38e2d: mov r10, r12
    r10 = v2948;

    // 0x140a38e30: xor r10, r8
    r10 = v4040;

    // 0x140a38e37: mov rcx, r10
    rcx = v4051;

    // 0x140a38e3e: mov rdx, r10
    rdx = v4051;

    // 0x140a38e52: xor r12, r9
    r12 = v4080;

    // 0x140a38e59: mov rcx, r12
    rcx = v4089;

    // 0x140a38e60: mov r13, r12
    r13 = v4089;

    // 0x140a38ec5: mov r15, rsi
    r15 = v4244;

    // 0x140a38f34: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2818;

    // 0x140a38f4b: mov r12, r11
    r12 = v3557;

    // 0x140a38f4e: xor r12, rsi
    r12 = v4379;

    // 0x140a38f55: mov rcx, r12
    rcx = v4390;

    // 0x140a38f5c: mov r10, r12
    r10 = v4390;

    // 0x140a38f7a: mov r12, r11
    r12 = v3557;

    // 0x140a38f7d: xor r12, rsi
    r12 = v4437;

    // 0x140a38f84: mov rcx, r12
    rcx = v4448;

    // 0x140a38f8b: mov r13, r12
    r13 = v4448;

    // 0x140a38ff7: mov rdi, r11
    rdi = v3557;

    // 0x140a38ffa: xor rdi, rdx
    rdi = v4608;

    // 0x140a39001: mov rcx, rdi
    rcx = v4619;

    // 0x140a39008: mov rax, rdi
    rax = v4619;

    // 0x140a3901c: mov r10, r11
    r10 = v3557;

    // 0x140a3901f: mov r13, r11
    r13 = v3557;

    // 0x140a39022: xor r10, rsi
    r10 = v4648;

    // 0x140a39029: mov rcx, r10
    rcx = v4661;

    // 0x140a39030: mov r8, r10
    r8 = v4661;

    // 0x140a3904b: mov r15, r9
    r15 = v4367;

    // 0x140a39079: mov rsi, r11
    rsi = v3557;

    // 0x140a3907c: xor rsi, rax
    rsi = v4765;

    // 0x140a39083: mov rcx, rsi
    rcx = v4776;

    // 0x140a3908a: mov r10, rsi
    r10 = v4776;

    // 0x140a390c2: mov rsi, r11
    rsi = v3557;

    // 0x140a390c5: xor rsi, rdx
    rsi = v4850;

    // 0x140a390cc: mov rcx, rsi
    rcx = v4861;

    // 0x140a390d3: mov r14, rsi
    r14 = v4861;

    // 0x140a39120: mov r14, r13
    r14 = v4652;

    // 0x140a39123: xor r14, r10
    r14 = v4958;

    // 0x140a3912a: mov rcx, r14
    rcx = v4969;

    // 0x140a39131: mov rsi, r14
    rsi = v4969;

    // 0x140a39145: mov rdx, r13
    rdx = v4652;

    // 0x140a39148: xor rdx, r12
    rdx = v4998;

    // 0x140a3914f: mov rcx, rdx
    rcx = v5009;

    // 0x140a39156: mov rax, rdx
    rax = v5009;

    // 0x140a39188: mov r10, r13
    r10 = v4652;

    // 0x140a3918b: xor r10, rax
    r10 = v5076;

    // 0x140a39192: mov rcx, r10
    rcx = v5087;

    // 0x140a39199: mov r14, r10
    r14 = v5087;

    // 0x140a391d3: mov r14, r13
    r14 = v4652;

    // 0x140a391da: xor r14, rdx
    r14 = v5163;

    // 0x140a391e1: mov rcx, r14
    rcx = v5185;

    // 0x140a391e8: mov r12, r14
    r12 = v5185;

    // 0x140a39232: or rdi, rax
    rdi = v4839;

    // 0x140a39238: or rdi, qword ptr [rbp - 0x58]
    rdi = v5304;

    // 0x140a39243: or rdi, rcx
    rdi = v5311;

    // 0x140a39250: imul rax, rdi
    rax = v5336;

    // 0x140a39261: mov r9, rdi
    r9 = v5344;

    // 0x140a39264: mov rax, qword ptr [rbp - 0x70]
    rax = v4345;

    // 0x140a3926c: mov r10, qword ptr [rbp - 0x78]
    r10 = v3753;

    // 0x140a39277: mov rax, rcx
    rax = v5255;

    // 0x140a3927a: or rax, r11
    rax = v4940;

    // 0x140a39281: or r10, rdx
    r10 = v5365;

    // 0x140a39284: or r10, rdi
    r10 = v5394;

    // 0x140a3928b: or r10, rax
    r10 = v5401;

    // 0x140a39296: mov r12, qword ptr [rbp - 0x90]
    r12 = v4590;

    // 0x140a3929d: or rax, r12
    rax = v5439;

    // 0x140a392a0: or rax, r10
    rax = v5419;

    // 0x140a392ad: imul rcx, rax
    rcx = v5455;

    // 0x140a392be: mov r10, rdx
    r10 = v5463;

    // 0x140a392cb: imul rcx, rax
    rcx = v5473;

    // 0x140a392dc: mov rbx, rax
    rbx = v5481;

    // 0x140a392e9: mov rdx, r13
    rdx = v4652;

    // 0x140a392ec: xor rdx, rax
    rdx = v5491;

    // 0x140a392f3: mov rcx, rdx
    rcx = v5502;

    // 0x140a392fa: mov r13, rdx
    r13 = v5502;

    // 0x140a3930b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x140a3930f: imul r9, qword ptr [rdx + 0x100]
    r9 = v2055;

    // 0x140a3931b: imul r10, qword ptr [rdx + 0x120]
    r10 = v2057;

    // 0x140a39327: imul rbx, qword ptr [rdx + 0x150]
    rbx = v2403;

    // 0x140a39346: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3735;

    // 0x140a39354: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4332;

    // 0x140a39387: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3867;

    // 0x140a39395: mov rcx, r10
    rcx = v5685;

    // 0x140a3939c: mov rbx, r10
    rbx = v5685;

    // 0x140a393a6: mov rcx, rdx
    rcx = v5542;

    // 0x140a393a9: mov rax, qword ptr [rdx]
    rax = v2710;

    // 0x140a393b0: mov rax, qword ptr [rdx + 8]
    rax = v2048;

    // 0x140a393b4: mov rdx, qword ptr [rdx + 0x30]
    rdx = v2050;

    // 0x140a393bc: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x140a393c7: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x140a393d2: mov rdx, qword ptr [rcx + 0x170]
    rdx = v2049;

    // 0x140a393ea: mov r14, qword ptr [rbp - 0x40]
    r14 = v3486;

    // 0x140a393ee: mov r15, qword ptr [rbp - 0x30]
    r15 = v2927;

    // 0x140a3940b: sub r10, r11
    r10 = v5818;

    // 0x140a39412: add r10, r11
    r10 = v5644;

    // 0x140a39415: mov rcx, rbx
    rcx = v5811;

    // 0x140a39418: sub rcx, r10
    rcx = v5840;

    // 0x140a39432: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4652;

    // 0x140a39436: mov r15, rdx
    r15 = v5862;

    // 0x140a39439: xor r15, r14
    r15 = v5860;

    // 0x140a39440: mov rcx, r15
    rcx = v5873;

    // 0x140a39447: mov r9, r15
    r9 = v5873;

    // 0x140a39455: add r11, r10
    r11 = v5832;

    // 0x140a3946c: sub r8, r11
    r8 = v5932;

    // 0x140a39474: mov r10, r9
    r10 = v5925;

    // 0x140a39477: sub r10, r11
    r10 = v5946;

    // 0x140a3947a: sub r10, r8
    r10 = v5948;

    // 0x140a39487: mov r12, rdx
    r12 = v5862;

    // 0x140a3948a: xor r12, r15
    r12 = v5964;

    // 0x140a39491: mov rcx, r12
    rcx = v5975;

    // 0x140a39498: mov r14, r12
    r14 = v5975;

    // 0x140a394b9: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4940;

    // 0x140a394c8: add rsi, r11
    rsi = v5906;

    // 0x140a394cb: sub r14, r11
    r14 = v6025;

    // 0x140a394ce: sub r14, r8
    r14 = v6048;

    // 0x140a394d1: sub r14, rcx
    r14 = v6056;

    // 0x140a394de: sub rcx, rsi
    rcx = v6072;

    // 0x140a394e1: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5262;

    // 0x140a394ec: sub r14, rcx
    r14 = v6064;

    // 0x140a394fc: add rsi, qword ptr [rbp - 0x10]
    rsi = v5716;

    // 0x140a39500: add rsi, rcx
    rsi = v6106;

    // 0x140a39510: mov r14, qword ptr [rbp - 0xd0]
    r14 = v5255;

    // 0x140a3951b: add rcx, r8
    rcx = v6124;

    // 0x140a39522: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2818;

    // 0x140a3953c: sub rax, r11
    rax = t2;

    // 0x140a39549: add rax, rsi
    rax = t3;

    // 0x140a39561: or r10, qword ptr [rbp - 0x90]
    r10 = v6219;

    // 0x140a39568: imul r10, rax
    r10 = v6187;

    // 0x140a3956c: add r11, r10
    r11 = t4;

    // 0x140a3956f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5757;

    // 0x140a39573: mov rcx, rdx
    rcx = v6245;

    // 0x140a39576: sub rcx, r11
    rcx = t5;

    // 0x140a39579: add rcx, rsi
    rcx = t6;

    // 0x140a39581: add r10, rcx
    r10 = v6233;

    // 0x140a39584: sub rax, r10
    rax = t7;

    // 0x140a39587: mov rsi, rax
    rsi = v6277;

    // 0x140a3959b: sub r10, r11
    r10 = t8;

    // 0x140a3959e: sub r10, rcx
    r10 = v6300;

    // 0x140a395a1: sub r10, rsi
    r10 = v6308;

    // 0x140a395ae: add r12, r10
    r12 = t9;

    // 0x140a395b1: add rcx, r11
    rcx = v6237;

    // 0x140a395b4: sub rax, rsi
    rax = v6277;

    // 0x140a395b7: add rcx, rsi
    rcx = v6334;

    // 0x140a395be: sub rax, r12
    rax = v6342;

    // 0x140a395c1: add rcx, r12
    rcx = v6350;

    // 0x140a395ce: add rsi, rcx
    rsi = t10;

    // 0x140a395d5: add rsi, rax
    rsi = v6380;

    // 0x140a395e5: mov rdi, qword ptr [rbp - 0x50]
    rdi = v5731;

    // 0x140a395e9: sub rdi, rax
    rdi = t11;

    // 0x140a395f6: add rcx, rdi
    rcx = t12;

    // 0x140a395fd: or r15, qword ptr [rbp - 0xd8]
    r15 = v5284;

    // 0x140a39611: or r15, qword ptr [rbp - 0x38]
    r15 = v6436;

    // 0x140a39615: imul rcx, r15
    rcx = v6421;

    // 0x140a39619: add r10, rcx
    r10 = t13;

    // 0x140a3961c: mov rax, qword ptr [rbp - 0x28]
    rax = v4652;

    // 0x140a39620: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3486;

    // 0x140a39627: imul rax, r15
    rax = v6476;

    // 0x140a3962e: mov rcx, rax
    rcx = v6488;

    // 0x140a39631: sub rdx, qword ptr [rbp - 0xa8]
    rdx = t14;

    // 0x140a3963e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4517;

    // 0x140a3964c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2673;

    // 0x140a39650: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6138;

    // 0x140a39684: mov r8, qword ptr [rbp - 0xf0]
    r8 = v4293;

    // 0x140a3969f: mov rsi, qword ptr [rbp - 0x98]
    rsi = v5626;

    // 0x140a396aa: mov rax, qword ptr [rbp - 0x10]
    rax = v5716;

    // 0x140a396ae: add rax, r10
    rax = v6649;

    // 0x140a396c2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5372;

    // 0x140a396ca: add r10, r14
    r10 = v6682;

    // 0x140a396cd: sub rbx, r10
    rbx = v5811;

    // 0x140a396dd: mov r12, qword ptr [rbp - 0x90]
    r12 = v4590;

    // 0x140a396e8: sub r9, r10
    r9 = v5925;

    // 0x140a396eb: sub r9, rax
    r9 = v6718;

    // 0x140a396ee: mov r11, rax
    r11 = v6714;

    // 0x140a39710: mov rax, qword ptr [rbp - 0x60]
    rax = v5744;

    // 0x140a39714: add r9, rax
    r9 = v6763;

    // 0x140a39717: sub rax, r10
    rax = v6763;

    // 0x140a3971a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4940;

    // 0x140a39729: sub rax, r11
    rax = v6773;

    // 0x140a3972c: sub rax, rdi
    rax = v6798;

    // 0x140a39754: add r11, rbx
    r11 = v6830;

    // 0x140a3975b: sub rbx, r11
    rbx = v6826;

    // 0x140a39768: lea r13, [rbx + r10]
    r13 = v6852;

    // 0x140a39770: sub rbx, r13
    rbx = v6844;

    // 0x140a3977d: add r12, rbx
    r12 = v6868;

    // 0x140a39780: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5426;

    // 0x140a39788: sub rbx, r12
    rbx = v6860;

    // 0x140a3978b: add r10, rbx
    r10 = v6852;

    // 0x140a39792: mov rax, qword ptr [rbp - 0xc0]
    rax = v5262;

    // 0x140a3979d: sub rbx, r10
    rbx = v6884;

    // 0x140a397aa: add rsi, rbx
    rsi = v6918;

    // 0x140a397b1: or rax, rcx
    rax = v6878;

    // 0x140a397b4: or rax, qword ptr [rbp - 0x38]
    rax = v5376;

    // 0x140a397bc: or rax, r8
    rax = v6946;

    // 0x140a397bf: imul rax, qword ptr [rbp - 0x18]
    rax = v6498;

    // 0x140a397c4: add rax, qword ptr [rbp - 0xa8]
    rax = t15;

    // 0x140a397cb: mov r8, qword ptr [rbp - 0x48]
    r8 = v2673;

    // 0x140a397d6: mov rax, qword ptr [rbp - 0x80]
    rax = v5544;

    // 0x140a397e1: mov rax, qword ptr [rbp - 0x78]
    rax = v5559;

    // 0x140a397ec: mov rax, qword ptr [rbp - 0x70]
    rax = v5574;

    // 0x140a39808: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5770;

    // 0x140a3980f: sub rdx, rcx
    rdx = t16;

    // 0x140a3981c: add rax, rdx
    rax = t17;

    // 0x140a3981f: imul rax, r15
    rax = v7045;

    // 0x140a39830: add r15, rax
    r15 = t18;

    // 0x140a3983a: add r14, qword ptr [rbp - 0x40]
    r14 = v6651;

    // 0x140a3983e: add r14, qword ptr [rbp - 0x28]
    r14 = v7086;

    // 0x140a39842: add r14, qword ptr [rbp - 8]
    r14 = v7094;

    // 0x140a39853: add rax, rdi
    rax = v7112;

    // 0x140a39872: sub rbx, rsi
    rbx = v6910;

    // 0x140a3987f: add rax, rbx
    rax = v7168;

    // 0x140a3988a: add r9, r11
    r9 = v6765;

    // 0x140a3988d: add r9, r13
    r9 = v7182;

    // 0x140a39890: add r9, r12
    r9 = v7190;

    // 0x140a39893: add r9, r10
    r9 = v7198;

    // 0x140a39896: add r9, rsi
    r9 = v7206;

    // 0x140a39899: add r9, rax
    r9 = v7214;

    // 0x140a398ad: mov r12, r8
    r12 = v6972;

    // 0x140a398b7: pop rbp
    rbp = v2057;

    // 0x1405f0d8c: mov rbp, rsp
    rbp = v7263;

    // 0x1405f0d96: mov rax, qword ptr [r12]
    rax = v6535;

    // 0x1405f0da1: mov r9, qword ptr [r12 + 0x198]
    r9 = v7120;

    // 0x1405f0de3: mov r10, rsi
    r10 = v7356;

    // 0x1405f0e01: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1405f0e1c: mov r8, rdi
    r8 = v7420;

    // 0x1405f0e2a: mov rax, r11
    rax = v7435;

    // 0x1405f0e44: or r8, r10
    r8 = v7358;

    // 0x1405f0e52: add rcx, rdx
    rcx = v7498;

    // 0x1405f0e55: mov rax, qword ptr [r12 + 8]
    rax = v6392;

    // 0x1405f0e5e: mov rax, qword ptr [r12 + 0x30]
    rax = v6464;

    // 0x1405f0e73: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1405f0e7f: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1405f0e8e: mov rax, qword ptr [r12 + 0xf0]
    rax = v6496;

    // 0x1405f0e9a: mov rax, qword ptr [r12 + 0x100]
    rax = v6985;

    // 0x1405f0ea6: mov rax, qword ptr [r12 + 0x150]
    rax = v7011;

    // 0x1405f0eb5: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x1405f0ec1: mov rax, qword ptr [r12 + 0x170]
    rax = v7067;

    // 0x1405f0f10: mov r14, r9
    r14 = v7687;

    // 0x1405f0f41: mov r12, r10
    r12 = v7646;

    // 0x1405f0f48: mov rcx, rax
    rcx = v7720;

    // 0x1405f0fb1: mov r10, rsi
    r10 = v7931;

    // 0x1405f0fb4: mov rdi, rsi
    rdi = v7931;

    // 0x1405f0fbe: mov rcx, r10
    rcx = v7951;

    // 0x1405f0fc5: mov r13, r10
    r13 = v7951;

    // 0x1405f0fe0: mov rcx, rsi
    rcx = v7989;

    // 0x1405f0fe7: mov r12, rsi
    r12 = v7989;

    // 0x1405f101d: mov rsi, rdi
    rsi = v7942;

    // 0x1405f1027: mov rcx, rsi
    rcx = v8078;

    // 0x1405f102e: mov r10, rsi
    r10 = v8078;

    // 0x1405f1061: mov rsi, rdi
    rsi = v7942;

    // 0x1405f106b: mov rcx, rsi
    rcx = v8161;

    // 0x1405f1072: mov r10, rsi
    r10 = v8161;

    // 0x1405f10a9: mov rsi, rcx
    rsi = v8222;

    // 0x1405f10ac: sub r15, rax
    r15 = v8231;

    // 0x1405f10b4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7401;

    // 0x1405f10bb: add r8, rax
    r8 = v8259;

    // 0x1405f10be: add r8, r15
    r8 = v8267;

    // 0x1405f10cf: mov r8, qword ptr [rbp - 0x38]
    r8 = v7298;

    // 0x1405f1101: add rdi, rcx
    rdi = v8341;

    // 0x1405f110e: mov rdx, r8
    rdx = v8296;

    // 0x1405f1114: mov r14, qword ptr [rbp - 0x28]
    r14 = v7553;

    // 0x1405f1118: mov rcx, r14
    rcx = v8383;

    // 0x1405f1121: mov r8, qword ptr [rbp - 0x10]
    r8 = v7388;

    // 0x1405f1125: imul rdi, r8
    rdi = v8364;

    // 0x1405f112c: mov r10, rdi
    r10 = v8405;

    // 0x1405f117d: add rdx, rcx
    rdx = v8483;

    // 0x1405f1187: imul rdx, r8
    rdx = v8495;

    // 0x1405f11a7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7356;

    // 0x1405f11af: add rdi, rax
    rdi = v8568;

    // 0x1405f11be: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7579;

    // 0x1405f11c2: mov r12, rdx
    r12 = v8603;

    // 0x1405f11c8: mov rax, rdx
    rax = v8603;

    // 0x1405f11cb: mov r14, rdx
    r14 = v8603;

    // 0x1405f11dc: mov rcx, r15
    rcx = v8632;

    // 0x1405f11ea: mov r11, rdi
    r11 = v8645;

    // 0x1405f11f8: add r11, r9
    r11 = v8658;

    // 0x1405f11fb: mov r10, r11
    r10 = v8662;

    // 0x1405f11fe: add r11, rcx
    r11 = v8638;

    // 0x1405f120e: add rdx, rdx
    rdx = v8682;

    // 0x1405f121b: add rcx, r11
    rcx = v8697;

    // 0x1405f121e: mov r8, rcx
    r8 = v8699;

    // 0x1405f1221: sub rcx, rdx
    rcx = v8699;

    // 0x1405f1234: mov rax, r14
    rax = v8616;

    // 0x1405f1267: mov rdx, r11
    rdx = v8672;

    // 0x1405f127a: mov r15, rax
    r15 = v8808;

    // 0x1405f12c9: mov r14, qword ptr [rbp - 0x38]
    r14 = v7298;

    // 0x1405f12e8: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7618;

    // 0x1405f12ec: mov rsi, rbx
    rsi = v9013;

    // 0x1405f12ef: xor rsi, rdx
    rsi = t19;

    // 0x1405f12f2: imul rsi, rdx
    rsi = t20;

    // 0x1405f12f6: mov rcx, rsi
    rcx = v9024;

    // 0x1405f12f9: shr rcx, 0x3c
    rcx = t21;

    // 0x1405f12fd: mov rdi, rsi
    rdi = v9024;

    // 0x1405f1300: shr rdi, 0x20
    rdi = t22;

    // 0x1405f1304: shr rdi, cl
    rdi = t23;

    // 0x1405f1314: xor rdi, rsi
    rdi = t24;

    // 0x1405f1317: imul rdi, rdx
    rdi = t25;

    // 0x1405f131b: mov r10, rdi
    r10 = v9070;

    // 0x1405f1328: mov r8, rbx
    r8 = v9013;

    // 0x1405f132b: xor r8, rax
    r8 = t26;

    // 0x1405f132e: imul r8, rax
    r8 = t27;

    // 0x1405f1332: mov rcx, r8
    rcx = v9087;

    // 0x1405f1335: shr rcx, 0x3c
    rcx = t28;

    // 0x1405f1339: mov rdi, r8
    rdi = v9087;

    // 0x1405f133c: shr rdi, 0x20
    rdi = t29;

    // 0x1405f1340: shr rdi, cl
    rdi = t30;

    // 0x1405f134d: mov rsi, rbx
    rsi = v9013;

    // 0x1405f1350: xor rsi, rdx
    rsi = t31;

    // 0x1405f1353: imul rsi, rdx
    rsi = t32;

    // 0x1405f1357: mov rcx, rsi
    rcx = v9127;

    // 0x1405f135a: shr rcx, 0x3c
    rcx = t33;

    // 0x1405f135e: mov r9, rsi
    r9 = v9127;

    // 0x1405f1361: shr r9, 0x20
    r9 = t34;

    // 0x1405f1365: shr r9, cl
    r9 = t35;

    // 0x1405f1368: xor rdi, r8
    rdi = t36;

    // 0x1405f136b: imul rdi, rax
    rdi = t37;

    // 0x1405f136f: xor r9, rsi
    r9 = t38;

    // 0x1405f1372: imul r9, rdx
    r9 = t39;

    // 0x1405f1376: xor r9, rdi
    r9 = t40;

    // 0x1405f1383: xor rax, r9
    rax = t41;

    // 0x1405f1390: mov rsi, rbx
    rsi = v9013;

    // 0x1405f1393: xor rsi, rdx
    rsi = t42;

    // 0x1405f1396: imul rsi, rdx
    rsi = t43;

    // 0x1405f139a: mov rcx, rsi
    rcx = v9205;

    // 0x1405f139d: shr rcx, 0x3c
    rcx = t44;

    // 0x1405f13a1: mov r8, rsi
    r8 = v9205;

    // 0x1405f13a4: shr r8, 0x20
    r8 = t45;

    // 0x1405f13a8: shr r8, cl
    r8 = t46;

    // 0x1405f13ab: xor r8, rsi
    r8 = t47;

    // 0x1405f13ae: imul r8, rdx
    r8 = t48;

    // 0x1405f13b2: xor r8, rdi
    r8 = t49;

    // 0x1405f13bf: xor rcx, r8
    rcx = t50;

    // 0x1405f13c2: mov r12, qword ptr [rbp - 0x10]
    r12 = v7388;

    // 0x1405f13c6: imul r11, r12
    r11 = v9055;

    // 0x1405f13d4: xor r10, rdi
    r10 = t51;

    // 0x1405f13e5: add r8, r10
    r8 = t52;

    // 0x1405f13eb: or rcx, rax
    rcx = t53;

    // 0x1405f13ee: sete r10b
    r10 = t54;

    // 0x1405f13fc: xor rbx, rax
    rbx = t55;

    // 0x1405f13ff: imul rbx, rax
    rbx = t56;

    // 0x1405f1403: mov rcx, rbx
    rcx = v9339;

    // 0x1405f1406: shr rcx, 0x3c
    rcx = t57;

    // 0x1405f140a: mov rdx, rbx
    rdx = v9339;

    // 0x1405f140d: shr rdx, 0x20
    rdx = t58;

    // 0x1405f1411: shr rdx, cl
    rdx = t59;

    // 0x1405f1414: xor rdx, rbx
    rdx = t60;

    // 0x1405f1417: imul rdx, rax
    rdx = t61;

    // 0x1405f141b: xor rdx, rdi
    rdx = t62;

    // 0x1405f1437: mov rdx, qword ptr [rbp - 8]
    rdx = v8275;

    // 0x1405f143f: sete cl
    rcx = t63;

    // 0x1405f1442: mov rsi, rcx
    rsi = v9409;

    // 0x1405f144f: mov rdx, r15
    rdx = v9407;

    // 0x1405f1452: xor rdx, rax
    rdx = v9413;

    // 0x1405f1459: mov rcx, rdx
    rcx = v9424;

    // 0x1405f1460: mov r11, rdx
    r11 = v9424;

    // 0x1405f146a: and esi, r10d
    rsi = t64;

    // 0x1405f146d: mov rdi, rsi
    rdi = v9454;

    // 0x1405f1485: mov rsi, r15
    rsi = v9407;

    // 0x1405f1488: xor rsi, rax
    rsi = v9485;

    // 0x1405f148f: mov rcx, rsi
    rcx = v9496;

    // 0x1405f1496: mov rdx, rsi
    rdx = v9496;

    // 0x1405f14a7: imul r8, rdi
    r8 = t65;

    // 0x1405f14bf: sub rax, r8
    rax = t66;

    // 0x1405f14c2: imul rax, rcx
    rax = v9562;

    // 0x1405f14e6: mov r9, r15
    r9 = v9407;

    // 0x1405f14e9: xor r9, rsi
    r9 = v9600;

    // 0x1405f14f0: mov rcx, r9
    rcx = v9611;

    // 0x1405f14f7: mov r11, r9
    r11 = v9611;

    // 0x1405f152c: mov r9, r15
    r9 = v9407;

    // 0x1405f152f: xor r9, rsi
    r9 = v9684;

    // 0x1405f1536: mov rcx, r9
    rcx = v9695;

    // 0x1405f153d: mov r11, r9
    r11 = v9695;

    // 0x1405f1569: mov r11, rcx
    r11 = v9756;

    // 0x1405f1576: mov r9, r15
    r9 = v9407;

    // 0x1405f1579: xor r9, rsi
    r9 = v9765;

    // 0x1405f1580: mov rcx, r9
    rcx = v9776;

    // 0x1405f1587: mov r10, r9
    r10 = v9776;

    // 0x1405f1594: mov rbx, r11
    rbx = v9805;

    // 0x1405f15ac: add rax, r8
    rax = t67;

    // 0x1405f15af: mov rcx, r10
    rcx = v9836;

    // 0x1405f15b2: sub rcx, rax
    rcx = t68;

    // 0x1405f15bf: add r11, rcx
    r11 = t69;

    // 0x1405f15cc: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7942;

    // 0x1405f15d7: mov rcx, rdi
    rcx = v9893;

    // 0x1405f15de: mov rsi, rdi
    rsi = v9893;

    // 0x1405f15ec: add r11, rax
    r11 = v9854;

    // 0x1405f1600: mov rax, rsi
    rax = v9945;

    // 0x1405f1603: sub rax, r11
    rax = t70;

    // 0x1405f1610: mov r8, qword ptr [rbp - 0x58]
    r8 = v7579;

    // 0x1405f1614: mov rdi, r8
    rdi = v9975;

    // 0x1405f1617: xor rdi, rsi
    rdi = v9973;

    // 0x1405f161e: mov rcx, rdi
    rcx = v9986;

    // 0x1405f1625: mov rdx, rdi
    rdx = v9986;

    // 0x1405f1639: add rbx, rax
    rbx = t71;

    // 0x1405f163c: mov r10, qword ptr [rbp - 0x40]
    r10 = v8243;

    // 0x1405f1658: mov rdi, r8
    rdi = v9975;

    // 0x1405f165b: xor rdi, rsi
    rdi = v10056;

    // 0x1405f1662: mov rcx, rdi
    rcx = v10067;

    // 0x1405f1669: mov rax, rdi
    rax = v10067;

    // 0x1405f1687: mov rdi, r8
    rdi = v9975;

    // 0x1405f168a: mov r12, r8
    r12 = v9975;

    // 0x1405f168d: xor rdi, rsi
    rdi = v10114;

    // 0x1405f1694: mov rcx, rdi
    rcx = v10127;

    // 0x1405f169b: mov r9, rdi
    r9 = v10127;

    // 0x1405f16c9: mov rsi, rbx
    rsi = v10017;

    // 0x1405f16d3: mov r8, qword ptr [rbp - 0x18]
    r8 = v7356;

    // 0x1405f16da: lea rdi, [r11 + rsi]
    rdi = v9926;

    // 0x1405f16e5: mov r13, rsi
    r13 = v10194;

    // 0x1405f16f9: sub r10, rdi
    r10 = t72;

    // 0x1405f1717: mov rdi, r12
    rdi = v10118;

    // 0x1405f171a: xor rdi, rsi
    rdi = v10271;

    // 0x1405f1721: mov rcx, rdi
    rcx = v10282;

    // 0x1405f1728: mov r9, rdi
    r9 = v10282;

    // 0x1405f174e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8503;

    // 0x1405f1752: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v8784;

    // 0x1405f1761: mov rbx, rsi
    rbx = v10359;

    // 0x1405f176e: mov rdi, r12
    rdi = v10118;

    // 0x1405f1771: xor rdi, rsi
    rdi = v10363;

    // 0x1405f1778: mov rcx, rdi
    rcx = v10374;

    // 0x1405f177f: mov r9, rdi
    r9 = v10374;

    // 0x1405f179c: sub r9, r11
    r9 = t73;

    // 0x1405f179f: sub r9, r13
    r9 = v10441;

    // 0x1405f17a2: sub r9, r10
    r9 = v10449;

    // 0x1405f17af: add r13, r9
    r13 = t74;

    // 0x1405f17b6: mov r8, qword ptr [rbp - 0x80]
    r8 = v7592;

    // 0x1405f17ba: mov esi, r8d
    rsi = t75;

    // 0x1405f17bd: sub esi, r14d
    rsi = t75;

    // 0x1405f17ce: and esi, edi
    rsi = t76;

    // 0x1405f17d0: mov rcx, r8
    rcx = v10479;

    // 0x1405f17d3: shr rcx, 0x1f
    rcx = t77;

    // 0x1405f17d7: mov rbx, r14
    rbx = v10357;

    // 0x1405f17da: mov r12, r14
    r12 = v10357;

    // 0x1405f17f2: seta dl
    rdx = t78;

    // 0x1405f17f5: add ecx, edx
    rcx = t79;

    // 0x1405f17f7: mov r9d, ecx
    r9 = t79;

    // 0x1405f17fa: sub r9d, ebx
    r9 = t79;

    // 0x1405f17fd: sub r9d, eax
    r9 = t79;

    // 0x1405f1800: mov r14d, r9d
    r14 = t79;

    // 0x1405f1803: shl r9, 0x1f
    r9 = t80;

    // 0x1405f1807: or rsi, r9
    rsi = t81;

    // 0x1405f180a: and r14d, edi
    r14 = t82;

    // 0x1405f1813: shr r8, 0x3e
    r8 = t83;

    // 0x1405f1817: mov r9, r12
    r9 = v10530;

    // 0x1405f1821: seta r14b
    r14 = t84;

    // 0x1405f182b: sete cl
    rcx = t85;

    // 0x1405f182e: and dl, cl
    rdx = t86;

    // 0x1405f1830: or dl, r14b
    rdx = t87;

    // 0x1405f1835: setne cl
    rcx = t88;

    // 0x1405f1842: add dl, r8b
    rdx = t89;

    // 0x1405f1845: sub dl, al
    rdx = t89;

    // 0x1405f1851: and rax, rsi
    rax = t90;

    // 0x1405f1854: movzx ecx, dl
    rcx = t91;

    // 0x1405f1857: shl rcx, 0x3e
    rcx = t92;

    // 0x1405f185b: or rax, rcx
    rax = t93;

    // 0x1405f1868: mov rdi, rax
    rdi = v10775;

    // 0x1405f186b: xor rdi, rsi
    rdi = t94;

    // 0x1405f186e: imul rdi, rsi
    rdi = t95;

    // 0x1405f1872: mov rcx, rdi
    rcx = v10793;

    // 0x1405f1875: shr rcx, 0x3c
    rcx = t96;

    // 0x1405f1879: mov rdx, rdi
    rdx = v10793;

    // 0x1405f187c: shr rdx, 0x20
    rdx = t97;

    // 0x1405f1880: shr rdx, cl
    rdx = t98;

    // 0x1405f188d: mov r9, qword ptr [rbp - 0xc0]
    r9 = v8582;

    // 0x1405f1894: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v9267;

    // 0x1405f189f: xor rdx, rdi
    rdx = t99;

    // 0x1405f18a2: imul rdx, rsi
    rdx = t100;

    // 0x1405f18b0: mov rdi, rax
    rdi = v10775;

    // 0x1405f18b3: xor rdi, rsi
    rdi = t101;

    // 0x1405f18b6: imul rdi, rsi
    rdi = t102;

    // 0x1405f18ba: mov rcx, rdi
    rcx = v10861;

    // 0x1405f18bd: shr rcx, 0x3c
    rcx = t103;

    // 0x1405f18c1: mov r14, rdi
    r14 = v10861;

    // 0x1405f18c4: shr r14, 0x20
    r14 = t104;

    // 0x1405f18c8: shr r14, cl
    r14 = t105;

    // 0x1405f18cb: xor r14, rdi
    r14 = t106;

    // 0x1405f18ce: imul r14, rsi
    r14 = t107;

    // 0x1405f18d2: xor rdx, r14
    rdx = t108;

    // 0x1405f18df: xor rsi, rdx
    rsi = t109;

    // 0x1405f18ec: mov rdi, rax
    rdi = v10775;

    // 0x1405f18ef: xor rdi, rdx
    rdi = t110;

    // 0x1405f18f2: imul rdi, rdx
    rdi = t111;

    // 0x1405f18f6: mov rcx, rdi
    rcx = v10928;

    // 0x1405f18f9: shr rcx, 0x3c
    rcx = t112;

    // 0x1405f18fd: mov r9, rdi
    r9 = v10928;

    // 0x1405f1900: shr r9, 0x20
    r9 = t113;

    // 0x1405f1904: shr r9, cl
    r9 = t114;

    // 0x1405f1907: xor r9, rdi
    r9 = t115;

    // 0x1405f190a: imul r9, rdx
    r9 = t116;

    // 0x1405f190e: xor r9, r14
    r9 = t117;

    // 0x1405f191b: xor rcx, r9
    rcx = t118;

    // 0x1405f191e: or rcx, rsi
    rcx = t119;

    // 0x1405f1921: sete dl
    rdx = t120;

    // 0x1405f1931: mov rdi, rax
    rdi = v10775;

    // 0x1405f1934: xor rdi, rsi
    rdi = t121;

    // 0x1405f1937: imul rdi, rsi
    rdi = t122;

    // 0x1405f193b: mov rcx, rdi
    rcx = v11011;

    // 0x1405f193e: shr rcx, 0x3c
    rcx = t123;

    // 0x1405f1942: mov r9, rdi
    r9 = v11011;

    // 0x1405f1945: shr r9, 0x20
    r9 = t124;

    // 0x1405f1949: shr r9, cl
    r9 = t125;

    // 0x1405f194c: xor r9, rdi
    r9 = t126;

    // 0x1405f194f: imul r9, rsi
    r9 = t127;

    // 0x1405f1953: xor r9, r14
    r9 = t128;

    // 0x1405f1966: sete r12b
    r12 = t129;

    // 0x1405f197a: xor rax, rdx
    rax = t130;

    // 0x1405f197d: imul rax, rdx
    rax = t131;

    // 0x1405f1981: mov rcx, rax
    rcx = v11095;

    // 0x1405f1984: shr rcx, 0x3c
    rcx = t132;

    // 0x1405f1988: mov r8, rax
    r8 = v11095;

    // 0x1405f198b: shr r8, 0x20
    r8 = t133;

    // 0x1405f198f: shr r8, cl
    r8 = t134;

    // 0x1405f1992: xor r8, rax
    r8 = t135;

    // 0x1405f1995: imul r8, rdx
    r8 = t136;

    // 0x1405f1999: xor r8, r14
    r8 = t137;

    // 0x1405f199c: mov rax, r8
    rax = v11135;

    // 0x1405f199f: sub rax, qword ptr [rbp - 0x98]
    rax = t138;

    // 0x1405f19a6: sub rax, r10
    rax = v11144;

    // 0x1405f19a9: sub rax, r13
    rax = v11152;

    // 0x1405f19b6: add rcx, rax
    rcx = t139;

    // 0x1405f19b9: add r11, qword ptr [rbp - 0x88]
    r11 = t140;

    // 0x1405f19c0: add r11, qword ptr [rbp - 0x90]
    r11 = v11178;

    // 0x1405f19c7: add r11, r10
    r11 = v11186;

    // 0x1405f19ca: add r11, r13
    r11 = v11194;

    // 0x1405f19d1: add r11, rcx
    r11 = v11202;

    // 0x1405f19d4: mov rsi, qword ptr [rbp - 0x60]
    rsi = v7514;

    // 0x1405f19d8: mov rdx, qword ptr [rbp - 0x80]
    rdx = v7592;

    // 0x1405f19dc: sub rsi, rdx
    rsi = t141;

    // 0x1405f19df: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7298;

    // 0x1405f19eb: mov rax, r15
    rax = v9407;

    // 0x1405f19f1: mov rcx, qword ptr [rbp - 8]
    rcx = v9454;

    // 0x1405f19f5: imul rcx, rsi
    rcx = t142;

    // 0x1405f19f9: sub rax, rdx
    rax = t143;

    // 0x1405f19fc: add rdx, rcx
    rdx = t144;

    // 0x1405f19ff: sub rax, rcx
    rax = t145;

    // 0x1405f1a02: sub rsi, rcx
    rsi = t146;

    // 0x1405f1a05: mov rcx, rsi
    rcx = v11292;

    // 0x1405f1a08: imul rax, qword ptr [rbp - 0x30]
    rax = v11284;

    // 0x1405f1a0d: add rdx, rax
    rdx = t147;

    // 0x1405f1a10: sub rcx, rax
    rcx = t148;

    // 0x1405f1a13: mov rax, r12
    rax = v11079;

    // 0x1405f1a16: or rax, qword ptr [rbp - 0x10]
    rax = v10405;

    // 0x1405f1a1a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v10245;

    // 0x1405f1a1e: mov r9, rbx
    r9 = v11331;

    // 0x1405f1a21: mov r10, qword ptr [rbp - 0x28]
    r10 = v9805;

    // 0x1405f1a25: or r9, r10
    r9 = v11335;

    // 0x1405f1a28: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10027;

    // 0x1405f1a2c: or r9, rsi
    r9 = v11344;

    // 0x1405f1a2f: or r9, rax
    r9 = v11324;

    // 0x1405f1a36: add rcx, rdx
    rcx = v11306;

    // 0x1405f1a47: or rcx, rax
    rcx = v11324;

    // 0x1405f1a4a: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7527;

    // 0x1405f1a4e: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7605;

    // 0x1405f1a55: sub rdx, rdi
    rdx = t149;

    // 0x1405f1a58: mov rax, qword ptr [rbp - 0x70]
    rax = v7420;

    // 0x1405f1a5c: or rax, rbx
    rax = v11331;

    // 0x1405f1a5f: or rax, r10
    rax = v11335;

    // 0x1405f1a62: or rax, rsi
    rax = v11344;

    // 0x1405f1a65: or rax, rcx
    rax = v11396;

    // 0x1405f1a70: add rdx, rdi
    rdx = v11405;

    // 0x1405f1a77: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7326;

    // 0x1405f1a7e: or rdx, rcx
    rdx = v11479;

    // 0x1405f1a8b: imul rax, rdx
    rax = v11488;

    // 0x1405f1a9c: imul rdi, qword ptr [rbp - 0xd8]
    rdi = v7540;

    // 0x1405f1aae: mov r10, r15
    r10 = v9407;

    // 0x1405f1af4: or r15, rcx
    r15 = v11624;

    // 0x1405f1b20: lea rax, [r14 + r11 + 0xd79e2]
    rax = t150;

    // 0x1405f1b2c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v7248;

    // 0x1405f1b36: mov rax, qword ptr [rbp - 0x60]
    rax = v11364;

    // 0x1405f1b3e: mov rax, qword ptr [rbp - 0x68]
    rax = v11460;

    // 0x1405f1b77: or r15, r10
    r15 = v11837;

    // 0x1405f1b7a: mov rax, qword ptr [rbp - 0xf0]
    rax = v7566;

    // 0x1405f1b81: sub rax, r15
    rax = v11851;

    // 0x1405f1b84: mov rbx, qword ptr [rbp - 0x70]
    rbx = v11438;

    // 0x1405f1b8c: add rax, r15
    rax = v11844;

    // 0x1405f1ba4: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7579;

    // 0x1405f1ba8: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v8966;

    // 0x1405f1bb2: mov rcx, rdx
    rcx = v11899;

    // 0x1405f1bb5: mov rsi, rdx
    rsi = v11899;

    // 0x1405f1bb8: mov r10, qword ptr [rbp - 8]
    r10 = v9454;

    // 0x1405f1bbc: imul rcx, r10
    rcx = t151;

    // 0x1405f1bc3: sub rax, rcx
    rax = t152;

    // 0x1405f1bd0: add rdx, rax
    rdx = t153;

    // 0x1405f1bd3: lea rax, [rcx + rdi]
    rax = t154;

    // 0x1405f1bd7: sub rsi, rcx
    rsi = t155;

    // 0x1405f1bda: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9542;

    // 0x1405f1bde: imul rdx, rdi
    rdx = v11935;

    // 0x1405f1be2: add rax, rdx
    rax = t156;

    // 0x1405f1be5: mov rcx, rsi
    rcx = v11945;

    // 0x1405f1be8: sub rcx, rdx
    rcx = t157;

    // 0x1405f1bef: add rcx, rax
    rcx = v11959;

    // 0x1405f1bf9: mov rax, qword ptr [rbp - 0xf8]
    rax = v7631;

    // 0x1405f1c00: mov rcx, qword ptr [rbp - 0x48]
    rcx = v10357;

    // 0x1405f1c04: sub rax, rcx
    rax = v12000;

    // 0x1405f1c0b: add rax, rcx
    rax = v12002;

    // 0x1405f1c15: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9286;

    // 0x1405f1c19: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9836;

    // 0x1405f1c20: sub rdx, rcx
    rdx = t158;

    // 0x1405f1c2d: add rax, rdx
    rax = t159;

    // 0x1405f1c30: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9805;

    // 0x1405f1c38: add rax, rcx
    rax = v12035;

    // 0x1405f1c3b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9945;

    // 0x1405f1c42: sub rdx, rax
    rdx = t160;

    // 0x1405f1c4f: add rcx, rdx
    rcx = t161;

    // 0x1405f1c52: mov rbx, qword ptr [rbp - 0x40]
    rbx = v10027;

    // 0x1405f1c5a: add rcx, rax
    rcx = v12063;

    // 0x1405f1c67: sub rax, rcx
    rax = t162;

    // 0x1405f1c6a: mov r9, qword ptr [rbp - 0x20]
    r9 = v10245;

    // 0x1405f1c72: sub r8, rcx
    r8 = t163;

    // 0x1405f1c75: sub r8, rax
    r8 = v12121;

    // 0x1405f1c82: add rdx, r8
    rdx = t164;

    // 0x1405f1c85: add rcx, qword ptr [rbp - 0x88]
    rcx = t165;

    // 0x1405f1c8c: add rcx, rax
    rcx = v12147;

    // 0x1405f1c99: add rax, rcx
    rax = t166;

    // 0x1405f1ca0: add rax, rdx
    rax = v12165;

    // 0x1405f1cb4: imul rax, r10
    rax = t167;

    // 0x1405f1cc2: imul rdx, r10
    rdx = t168;

    // 0x1405f1cd0: add rcx, rdx
    rcx = t169;

    // 0x1405f1cd3: imul rcx, rdi
    rcx = v12210;

    // 0x1405f1cd7: sub rdx, rcx
    rdx = t170;

    // 0x1405f1cda: add r14, rdx
    r14 = t171;

    // 0x1405f1ce1: sub rdx, r14
    rdx = v12222;

    // 0x1405f1cee: add rsi, rdx
    rsi = t172;

    // 0x1405f1cf5: sub rdx, rsi
    rdx = v12242;

    // 0x1405f1d02: add rdi, rdx
    rdi = t173;

    // 0x1405f1d09: sub rdx, rdi
    rdx = v12264;

    // 0x1405f1d16: add r8, rdx
    r8 = t174;

    // 0x1405f1d1e: sub rdx, r8
    rdx = v12286;

    // 0x1405f1d2b: add r10, rdx
    r10 = t175;

    // 0x1405f1d32: add rax, qword ptr [rbp - 0x78]
    rax = t176;

    // 0x1405f1d36: add rax, rcx
    rax = t177;

    // 0x1405f1d39: add rax, r14
    rax = v12338;

    // 0x1405f1d3c: add rax, rsi
    rax = v12346;

    // 0x1405f1d3f: add rax, rdi
    rax = v12354;

    // 0x1405f1d42: add rax, r8
    rax = v12362;

    // 0x1405f1d45: add rax, r10
    rax = v12370;

    // 0x1405f1d52: add rcx, rax
    rcx = t178;

    // 0x1405f1d55: add rcx, qword ptr [rbp - 0x18]
    rcx = t179;

    // 0x1405f1d59: mov r12, r11
    r12 = v11722;

    // 0x1405f1d63: pop rbp
    rbp = v7258;

    // 0x1403f4ee2: mov rsp, r12
    rsp = v12404;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11735;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11748;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11504;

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
    r9 = v11867;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11981;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6964;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6985;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v6998;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7011;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12016;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12438;

    // 0x14014ff7b: mov rax, rcx
    rax = v12432;

    // 0x14014ff88: mov r10, rsi
    r10 = v12566;

    // 0x14014ff8b: imul r10, r8
    r10 = t180;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12574;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t181;

    // 0x14014ff96: mov rcx, r10
    rcx = v12574;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t182;

    // 0x14014ff9d: shr rbx, cl
    rbx = t183;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12488;

    // 0x14014ffa3: xor rbx, r10
    rbx = t184;

    // 0x14014ffa6: imul rbx, r8
    rbx = t185;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t186;

    // 0x14014ffad: shl rax, 0x30
    rax = t187;

    // 0x14014ffb1: or rax, r9
    rax = v12623;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t188;

    // 0x14014ffc9: neg rcx
    rcx = t189;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t190;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t191;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t192;

    // 0x14014fff8: imul rdx, rbx
    rdx = t193;

    // 0x140150003: sub r9, rdx
    r9 = t194;

    // 0x140150006: mov rdx, rax
    rdx = v12630;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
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
    *(uint8_t*)0x7fff001fee77 = t202;
    *(uint8_t*)0x7fff001fee76 = t203;
    *(uint8_t*)0x7fff001fee75 = t204;
    *(uint8_t*)0x7fff001fee74 = t205;
    *(uint8_t*)0x7fff001fee73 = t206;
    *(uint8_t*)0x7fff001fee72 = t207;
    *(uint8_t*)0x7fff001fee71 = t208;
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
    *(uint8_t*)0x7fff001fee97 = t209;
    *(uint8_t*)0x7fff001fee96 = t210;
    *(uint8_t*)0x7fff001fee95 = t211;
    *(uint8_t*)0x7fff001fee94 = t212;
    *(uint8_t*)0x7fff001fee93 = t213;
    *(uint8_t*)0x7fff001fee92 = t214;
    *(uint8_t*)0x7fff001fee91 = t215;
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
    *(uint8_t*)0x7fff001feecf = t216;
    *(uint8_t*)0x7fff001feece = t217;
    *(uint8_t*)0x7fff001feecd = t218;
    *(uint8_t*)0x7fff001feecc = t219;
    *(uint8_t*)0x7fff001feecb = t220;
    *(uint8_t*)0x7fff001feeca = t221;
    *(uint8_t*)0x7fff001feec9 = t222;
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
    *(uint8_t*)0x7fff001fee27 = t223;
    *(uint8_t*)0x7fff001fee26 = t224;
    *(uint8_t*)0x7fff001fee25 = t225;
    *(uint8_t*)0x7fff001fee24 = t226;
    *(uint8_t*)0x7fff001fee23 = t227;
    *(uint8_t*)0x7fff001fee22 = t228;
    *(uint8_t*)0x7fff001fee21 = t229;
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
    *(uint8_t*)0x7fff001fef2f = t230;
    *(uint8_t*)0x7fff001fef2e = t231;
    *(uint8_t*)0x7fff001fef2d = t232;
    *(uint8_t*)0x7fff001fef2c = t233;
    *(uint8_t*)0x7fff001fef2b = t234;
    *(uint8_t*)0x7fff001fef2a = t235;
    *(uint8_t*)0x7fff001fef29 = t236;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t237;
    *(uint8_t*)0x7fff001fef3e = t238;
    *(uint8_t*)0x7fff001fef3d = t239;
    *(uint8_t*)0x7fff001fef3c = t240;
    *(uint8_t*)0x7fff001fef3b = t241;
    *(uint8_t*)0x7fff001fef3a = t242;
    *(uint8_t*)0x7fff001fef39 = t243;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t244;
    *(uint8_t*)0x7fff001fef46 = t245;
    *(uint8_t*)0x7fff001fef45 = t246;
    *(uint8_t*)0x7fff001fef44 = t247;
    *(uint8_t*)0x7fff001fef43 = t248;
    *(uint8_t*)0x7fff001fef42 = t249;
    *(uint8_t*)0x7fff001fef41 = t250;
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
    *(uint8_t*)0x7fff001fef67 = t251;
    *(uint8_t*)0x7fff001fef66 = t252;
    *(uint8_t*)0x7fff001fef65 = t253;
    *(uint8_t*)0x7fff001fef64 = t254;
    *(uint8_t*)0x7fff001fef63 = t255;
    *(uint8_t*)0x7fff001fef62 = t256;
    *(uint8_t*)0x7fff001fef61 = t257;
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
    *(uint8_t*)0x7fff001fef97 = t258;
    *(uint8_t*)0x7fff001fef96 = t259;
    *(uint8_t*)0x7fff001fef95 = t260;
    *(uint8_t*)0x7fff001fef94 = t261;
    *(uint8_t*)0x7fff001fef93 = t262;
    *(uint8_t*)0x7fff001fef92 = t263;
    *(uint8_t*)0x7fff001fef91 = t264;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t265;
    *(uint8_t*)0x7fff001fef9e = t266;
    *(uint8_t*)0x7fff001fef9d = t267;
    *(uint8_t*)0x7fff001fef9c = t268;
    *(uint8_t*)0x7fff001fef9b = t269;
    *(uint8_t*)0x7fff001fef9a = t270;
    *(uint8_t*)0x7fff001fef99 = t271;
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
    *(uint8_t*)0x7fff001fefb7 = t272;
    *(uint8_t*)0x7fff001fefb6 = t273;
    *(uint8_t*)0x7fff001fefb5 = t274;
    *(uint8_t*)0x7fff001fefb4 = t275;
    *(uint8_t*)0x7fff001fefb3 = t276;
    *(uint8_t*)0x7fff001fefb2 = t277;
    *(uint8_t*)0x7fff001fefb1 = t278;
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

    // 0x1403dffb7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1417442bb: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1417442c9: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1417442de: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140a38a68: push rbp
    *(uint8_t*)0x7fff001fee37 = t251;
    *(uint8_t*)0x7fff001fee36 = t252;
    *(uint8_t*)0x7fff001fee35 = t253;
    *(uint8_t*)0x7fff001fee34 = t254;
    *(uint8_t*)0x7fff001fee33 = t255;
    *(uint8_t*)0x7fff001fee32 = t256;
    *(uint8_t*)0x7fff001fee31 = t257;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140a38a73: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x140a38a87: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2818;

    // 0x140a38ac4: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x890d7793f2b18ee8;

    // 0x140a38ad7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc2ae232d49e0fa8a;

    // 0x140a38ae8: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xc2ae232d49e0fa89;

    // 0x140a38afd: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2927;

    // 0x140a38b7a: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38bb6: cmp r8, r14
    *(bytes<0>*)<sym> = v2959;

    // 0x140a38bbc: cmp r15, r14
    *(bytes<0>*)<sym> = v3032;

    // 0x140a38bd0: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c0a: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c18: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c22: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c2d: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140a38c60: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3486;

    // 0x140a38cc5: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3595;

    // 0x140a38cd8: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3637;

    // 0x140a38cdf: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3655;

    // 0x140a38d21: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3735;

    // 0x140a38d2b: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3753;

    // 0x140a38dd4: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v3867;

    // 0x140a38e7c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3912;

    // 0x140a38e9e: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140a38eb3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x249b58211f7ca32f;

    // 0x140a38eba: mov dword ptr [rbp - 0xb4], r9d
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x140a38ed4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x6badf32e8ee3dc30;

    // 0x140a38edb: mov dword ptr [rbp - 0xac], esi
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x140a38ef1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xeb5c77de1bdeb2f9;

    // 0x140a38ef8: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v4293;

    // 0x140a38f12: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x2eb6c79b958b5b3f;

    // 0x140a38f19: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v4332;

    // 0x140a38f24: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4345;

    // 0x140a38f3b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf6fc672df8e3ca1a;

    // 0x140a38fa2: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4479;

    // 0x140a38fc0: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v4517;

    // 0x140a38fcc: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140a38fe6: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v4590;

    // 0x140a3906b: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4752;

    // 0x140a390f7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x77accbd2e987bf3b;

    // 0x140a3910f: mov qword ptr [rbp - 0xc8], r11
    *(uint64_t*)0x7fff001fed68 = v4940;

    // 0x140a391d6: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v4652;

    // 0x140a39208: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc20edd514431e0b0;

    // 0x140a3921e: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5262;

    // 0x140a3922b: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v5284;

    // 0x140a3923c: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v5255;

    // 0x140a3927d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v5376;

    // 0x140a39287: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5372;

    // 0x140a39292: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5426;

    // 0x140a39317: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t279;
    *(uint8_t*)0x7fff001fedb6 = t280;
    *(uint8_t*)0x7fff001fedb5 = t281;
    *(uint8_t*)0x7fff001fedb4 = t282;
    *(uint8_t*)0x7fff001fedb3 = t283;
    *(uint8_t*)0x7fff001fedb2 = t284;
    *(uint8_t*)0x7fff001fedb1 = t285;
    *(uint64_t*)0x7fff001fedb0 = v5544;

    // 0x140a39323: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t286;
    *(uint8_t*)0x7fff001fedbe = t287;
    *(uint8_t*)0x7fff001fedbd = t288;
    *(uint8_t*)0x7fff001fedbc = t289;
    *(uint8_t*)0x7fff001fedbb = t290;
    *(uint8_t*)0x7fff001fedba = t291;
    *(uint8_t*)0x7fff001fedb9 = t292;
    *(uint64_t*)0x7fff001fedb8 = v5559;

    // 0x140a3932f: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = t293;
    *(uint8_t*)0x7fff001fedc6 = t294;
    *(uint8_t*)0x7fff001fedc5 = t295;
    *(uint8_t*)0x7fff001fedc4 = t296;
    *(uint8_t*)0x7fff001fedc3 = t297;
    *(uint8_t*)0x7fff001fedc2 = t298;
    *(uint8_t*)0x7fff001fedc1 = t299;
    *(uint64_t*)0x7fff001fedc0 = v5574;

    // 0x140a3935d: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v5626;

    // 0x140a39374: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf6fc672df8e3ca19;

    // 0x140a3937a: mov dword ptr [rbp - 8], ecx
    *(uint32_t*)0x7fff001fee28 = 0x1;

    // 0x140a393ac: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5716;

    // 0x140a393b8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t300;
    *(uint8_t*)0x7fff001fede6 = t301;
    *(uint8_t*)0x7fff001fede5 = t302;
    *(uint8_t*)0x7fff001fede4 = t303;
    *(uint8_t*)0x7fff001fede3 = t304;
    *(uint8_t*)0x7fff001fede2 = t305;
    *(uint8_t*)0x7fff001fede1 = t306;
    *(uint64_t*)0x7fff001fede0 = v5731;

    // 0x140a393c3: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v5744;

    // 0x140a393ce: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t307;
    *(uint8_t*)0x7fff001fee1e = t308;
    *(uint8_t*)0x7fff001fee1d = t309;
    *(uint8_t*)0x7fff001fee1c = t310;
    *(uint8_t*)0x7fff001fee1b = t311;
    *(uint8_t*)0x7fff001fee1a = t312;
    *(uint8_t*)0x7fff001fee19 = t313;
    *(uint64_t*)0x7fff001fee18 = v5757;

    // 0x140a393d9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t314;
    *(uint8_t*)0x7fff001fedae = t315;
    *(uint8_t*)0x7fff001fedad = t316;
    *(uint8_t*)0x7fff001fedac = t317;
    *(uint8_t*)0x7fff001fedab = t318;
    *(uint8_t*)0x7fff001fedaa = t319;
    *(uint8_t*)0x7fff001feda9 = t320;
    *(uint64_t*)0x7fff001feda8 = v5770;

    // 0x140a393f2: mov qword ptr [rcx + r15], r14
    *(uint64_t*)0x7fff001fed38 = v5785;

    // 0x140a3951e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6138;

    // 0x140a39559: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v6206;

    // 0x140a39638: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t321;
    *(uint8_t*)0x7fff001fee1e = t322;
    *(uint8_t*)0x7fff001fee1d = t323;
    *(uint8_t*)0x7fff001fee1c = t324;
    *(uint8_t*)0x7fff001fee1b = t325;
    *(uint8_t*)0x7fff001fee1a = t326;
    *(uint8_t*)0x7fff001fee19 = t327;
    *(uint64_t*)0x7fff001fee18 = v6498;

    // 0x140a39654: mov qword ptr [rdx], rdi
    *(uint64_t*)0x7fff001fee40 = v6535;

    // 0x140a39657: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t328;
    *(uint8_t*)0x7fff001fee4e = t329;
    *(uint8_t*)0x7fff001fee4d = t330;
    *(uint8_t*)0x7fff001fee4c = t331;
    *(uint8_t*)0x7fff001fee4b = t332;
    *(uint8_t*)0x7fff001fee4a = t333;
    *(uint8_t*)0x7fff001fee49 = t334;
    *(uint64_t*)0x7fff001fee48 = v6392;

    // 0x140a3965b: mov qword ptr [rdx + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t335;
    *(uint8_t*)0x7fff001fee76 = t336;
    *(uint8_t*)0x7fff001fee75 = t337;
    *(uint8_t*)0x7fff001fee74 = t338;
    *(uint8_t*)0x7fff001fee73 = t339;
    *(uint8_t*)0x7fff001fee72 = t340;
    *(uint8_t*)0x7fff001fee71 = t341;
    *(uint64_t*)0x7fff001fee70 = v6464;

    // 0x140a3965f: mov qword ptr [rdx + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v6496;

    // 0x140a396b1: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6651;

    // 0x140a396f1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6714;

    // 0x140a39725: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v6783;

    // 0x140a397cf: mov qword ptr [r8 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t342;
    *(uint8_t*)0x7fff001fef3e = t343;
    *(uint8_t*)0x7fff001fef3d = t344;
    *(uint8_t*)0x7fff001fef3c = t345;
    *(uint8_t*)0x7fff001fef3b = t346;
    *(uint8_t*)0x7fff001fef3a = t347;
    *(uint8_t*)0x7fff001fef39 = t348;
    *(uint64_t*)0x7fff001fef38 = v6964;

    // 0x140a397da: mov qword ptr [r8 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t349;
    *(uint8_t*)0x7fff001fef46 = t350;
    *(uint8_t*)0x7fff001fef45 = t351;
    *(uint8_t*)0x7fff001fef44 = t352;
    *(uint8_t*)0x7fff001fef43 = t353;
    *(uint8_t*)0x7fff001fef42 = t354;
    *(uint8_t*)0x7fff001fef41 = t355;
    *(uint64_t*)0x7fff001fef40 = v6985;

    // 0x140a397e5: mov qword ptr [r8 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t356;
    *(uint8_t*)0x7fff001fef66 = t357;
    *(uint8_t*)0x7fff001fef65 = t358;
    *(uint8_t*)0x7fff001fef64 = t359;
    *(uint8_t*)0x7fff001fef63 = t360;
    *(uint8_t*)0x7fff001fef62 = t361;
    *(uint8_t*)0x7fff001fef61 = t362;
    *(uint64_t*)0x7fff001fef60 = v6998;

    // 0x140a397f0: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t363;
    *(uint8_t*)0x7fff001fef96 = t364;
    *(uint8_t*)0x7fff001fef95 = t365;
    *(uint8_t*)0x7fff001fef94 = t366;
    *(uint8_t*)0x7fff001fef93 = t367;
    *(uint8_t*)0x7fff001fef92 = t368;
    *(uint8_t*)0x7fff001fef91 = t369;
    *(uint64_t*)0x7fff001fef90 = v7011;

    // 0x140a39833: mov qword ptr [r8 + 0x170], r15
    *(uint8_t*)0x7fff001fefb7 = t370;
    *(uint8_t*)0x7fff001fefb6 = t371;
    *(uint8_t*)0x7fff001fefb5 = t372;
    *(uint8_t*)0x7fff001fefb4 = t373;
    *(uint8_t*)0x7fff001fefb3 = t374;
    *(uint8_t*)0x7fff001fefb2 = t375;
    *(uint8_t*)0x7fff001fefb1 = t376;
    *(uint64_t*)0x7fff001fefb0 = v7067;

    // 0x140a39856: mov qword ptr [r8 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7120;

    // 0x140a3986b: mov qword ptr [r8 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7141;

    // 0x1405f0d8b: push rbp
    *(uint8_t*)0x7fff001fee37 = t377;
    *(uint8_t*)0x7fff001fee36 = t378;
    *(uint8_t*)0x7fff001fee35 = t379;
    *(uint8_t*)0x7fff001fee34 = t380;
    *(uint8_t*)0x7fff001fee33 = t381;
    *(uint8_t*)0x7fff001fee32 = t382;
    *(uint8_t*)0x7fff001fee31 = t383;
    *(uint64_t*)0x7fff001fee30 = v7258;

    // 0x1405f0d9a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x3e;
    *(uint8_t*)0x7fff001fedae = 0x20;
    *(uint8_t*)0x7fff001fedad = 0xb2;
    *(uint8_t*)0x7fff001fedac = 0x6a;
    *(uint8_t*)0x7fff001fedab = 0x1b;
    *(uint8_t*)0x7fff001fedaa = 0x3;
    *(uint8_t*)0x7fff001feda9 = 0xab;
    *(uint64_t*)0x7fff001feda8 = v7285;

    // 0x1405f0dc2: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdd8bab74ce37cd3b;

    // 0x1405f0dc9: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7326;

    // 0x1405f0ddc: cmp r9, rax
    *(bytes<0>*)<sym> = 0xdd8bab74ce37cd3c;

    // 0x1405f0de6: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7356;

    // 0x1405f0df6: cmp r9, rax
    *(bytes<0>*)<sym> = 0x46fc9f0c70744a04;

    // 0x1405f0dfd: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7388;

    // 0x1405f0e15: cmp r9, rax
    *(bytes<0>*)<sym> = 0x46fc9f0c70744a03;

    // 0x1405f0e1f: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v7420;

    // 0x1405f0e30: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7439;

    // 0x1405f0e47: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v7476;

    // 0x1405f0e5a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t384;
    *(uint8_t*)0x7fff001fedd6 = t385;
    *(uint8_t*)0x7fff001fedd5 = t386;
    *(uint8_t*)0x7fff001fedd4 = t387;
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint64_t*)0x7fff001fedd0 = v7514;

    // 0x1405f0e63: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t391;
    *(uint8_t*)0x7fff001fedce = t392;
    *(uint8_t*)0x7fff001fedcd = t393;
    *(uint8_t*)0x7fff001fedcc = t394;
    *(uint8_t*)0x7fff001fedcb = t395;
    *(uint8_t*)0x7fff001fedca = t396;
    *(uint8_t*)0x7fff001fedc9 = t397;
    *(uint64_t*)0x7fff001fedc8 = v7527;

    // 0x1405f0e6c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v7540;

    // 0x1405f0e7b: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v7553;

    // 0x1405f0e87: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t398;
    *(uint8_t*)0x7fff001fed46 = t399;
    *(uint8_t*)0x7fff001fed45 = t400;
    *(uint8_t*)0x7fff001fed44 = t401;
    *(uint8_t*)0x7fff001fed43 = t402;
    *(uint8_t*)0x7fff001fed42 = t403;
    *(uint8_t*)0x7fff001fed41 = t404;
    *(uint64_t*)0x7fff001fed40 = v7566;

    // 0x1405f0e96: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7579;

    // 0x1405f0ea2: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t405;
    *(uint8_t*)0x7fff001fedb6 = t406;
    *(uint8_t*)0x7fff001fedb5 = t407;
    *(uint8_t*)0x7fff001fedb4 = t408;
    *(uint8_t*)0x7fff001fedb3 = t409;
    *(uint8_t*)0x7fff001fedb2 = t410;
    *(uint8_t*)0x7fff001fedb1 = t411;
    *(uint64_t*)0x7fff001fedb0 = v7592;

    // 0x1405f0eae: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t412;
    *(uint8_t*)0x7fff001fed66 = t413;
    *(uint8_t*)0x7fff001fed65 = t414;
    *(uint8_t*)0x7fff001fed64 = t415;
    *(uint8_t*)0x7fff001fed63 = t416;
    *(uint8_t*)0x7fff001fed62 = t417;
    *(uint8_t*)0x7fff001fed61 = t418;
    *(uint64_t*)0x7fff001fed60 = v7605;

    // 0x1405f0ebd: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t419;
    *(uint8_t*)0x7fff001fee06 = t420;
    *(uint8_t*)0x7fff001fee05 = t421;
    *(uint8_t*)0x7fff001fee04 = t422;
    *(uint8_t*)0x7fff001fee03 = t423;
    *(uint8_t*)0x7fff001fee02 = t424;
    *(uint8_t*)0x7fff001fee01 = t425;
    *(uint64_t*)0x7fff001fee00 = v7618;

    // 0x1405f0ec9: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t426;
    *(uint8_t*)0x7fff001fed3e = t427;
    *(uint8_t*)0x7fff001fed3d = t428;
    *(uint8_t*)0x7fff001fed3c = t429;
    *(uint8_t*)0x7fff001fed3b = t430;
    *(uint8_t*)0x7fff001fed3a = t431;
    *(uint8_t*)0x7fff001fed39 = t432;
    *(uint64_t*)0x7fff001fed38 = v7631;

    // 0x1405f0ee8: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0xa7;
    *(uint8_t*)0x7fff001fedfe = 0x3e;
    *(uint8_t*)0x7fff001fedfd = 0x2c;
    *(uint8_t*)0x7fff001fedfc = 0x2;
    *(uint8_t*)0x7fff001fedfb = 0x15;
    *(uint8_t*)0x7fff001fedfa = 0xb0;
    *(uint8_t*)0x7fff001fedf9 = 0x75;
    *(uint64_t*)0x7fff001fedf8 = v7298;

    // 0x1405f0f13: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x40;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x3d;
    *(uint64_t*)0x7fff001fedb8 = v7401;

    // 0x1405f0f3a: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v7248;

    // 0x1405f0f57: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f0f7b: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f0f83: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1019: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7942;

    // 0x1405f1090: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x990c9d7c9c2c7ebd;

    // 0x1405f10c1: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v8275;

    // 0x1405f10f9: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8243;

    // 0x1405f1183: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v8503;

    // 0x1405f11b2: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xd9;
    *(uint8_t*)0x7fff001fed76 = 0x2c;
    *(uint8_t*)0x7fff001fed75 = 0xfd;
    *(uint8_t*)0x7fff001fed74 = 0xc5;
    *(uint8_t*)0x7fff001fed73 = 0x35;
    *(uint8_t*)0x7fff001fed72 = 0x78;
    *(uint8_t*)0x7fff001fed71 = 0x83;
    *(uint64_t*)0x7fff001fed70 = v8582;

    // 0x1405f1250: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8784;

    // 0x1405f1283: cmp r9, r10
    *(bytes<0>*)<sym> = v8658;

    // 0x1405f128a: cmp rax, r10
    *(bytes<0>*)<sym> = v8808;

    // 0x1405f12a2: cmp r8, rdx
    *(bytes<0>*)<sym> = v8826;

    // 0x1405f12ab: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f12d7: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0xb4;
    *(uint8_t*)0x7fff001fed6e = 0x73;
    *(uint8_t*)0x7fff001fed6d = 0xee;
    *(uint8_t*)0x7fff001fed6c = 0x7a;
    *(uint8_t*)0x7fff001fed6b = 0xc7;
    *(uint8_t*)0x7fff001fed6a = 0xc8;
    *(uint8_t*)0x7fff001fed69 = 0xba;
    *(uint64_t*)0x7fff001fed68 = v8966;

    // 0x1405f13cd: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x14;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v9267;

    // 0x1405f13d7: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t433;
    *(uint8_t*)0x7fff001fede6 = t434;
    *(uint8_t*)0x7fff001fede5 = t435;
    *(uint8_t*)0x7fff001fede4 = t436;
    *(uint8_t*)0x7fff001fede3 = t437;
    *(uint8_t*)0x7fff001fede2 = t438;
    *(uint8_t*)0x7fff001fede1 = t439;
    *(uint64_t*)0x7fff001fede0 = v9286;

    // 0x1405f142a: cmp rdx, rax
    *(bytes<0>*)<sym> = t440;

    // 0x1405f146a: and esi, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x1405f1470: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t442;
    *(uint8_t*)0x7fff001fee2e = t443;
    *(uint8_t*)0x7fff001fee2d = t444;
    *(uint8_t*)0x7fff001fee2c = t445;
    *(uint8_t*)0x7fff001fee2b = t446;
    *(uint8_t*)0x7fff001fee2a = t447;
    *(uint8_t*)0x7fff001fee29 = t448;
    *(uint64_t*)0x7fff001fee28 = v9454;

    // 0x1405f14b1: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9542;

    // 0x1405f14d5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8a52e590a76cce37;

    // 0x1405f151b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x702f5ef9fb8845;

    // 0x1405f155b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x52161b1f5b065275;

    // 0x1405f1597: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v9805;

    // 0x1405f15a5: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x1e;
    *(uint8_t*)0x7fff001fed7e = 0xce;
    *(uint8_t*)0x7fff001fed7d = 0xb1;
    *(uint8_t*)0x7fff001fed7c = 0xa0;
    *(uint8_t*)0x7fff001fed7b = 0x6f;
    *(uint8_t*)0x7fff001fed7a = 0x7f;
    *(uint8_t*)0x7fff001fed79 = 0x72;
    *(uint64_t*)0x7fff001fed78 = v9836;

    // 0x1405f15f9: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x4e;
    *(uint8_t*)0x7fff001fed86 = 0xaf;
    *(uint8_t*)0x7fff001fed85 = 0x53;
    *(uint8_t*)0x7fff001fed84 = 0x62;
    *(uint8_t*)0x7fff001fed83 = 0x34;
    *(uint8_t*)0x7fff001fed82 = 0xe6;
    *(uint8_t*)0x7fff001fed81 = 0xd8;
    *(uint64_t*)0x7fff001fed80 = v9945;

    // 0x1405f1643: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10027;

    // 0x1405f16de: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t449;
    *(uint8_t*)0x7fff001fed9e = t450;
    *(uint8_t*)0x7fff001fed9d = t451;
    *(uint8_t*)0x7fff001fed9c = t452;
    *(uint8_t*)0x7fff001fed9b = t453;
    *(uint8_t*)0x7fff001fed9a = t454;
    *(uint8_t*)0x7fff001fed99 = t455;
    *(uint64_t*)0x7fff001fed98 = v10209;

    // 0x1405f16e8: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10194;

    // 0x1405f16ff: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10245;

    // 0x1405f174b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x168a161f03d62b7f;

    // 0x1405f178e: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10405;

    // 0x1405f17ba: mov esi, r8d
    *(bytes<0>*)<sym> = t456;

    // 0x1405f17ce: and esi, edi
    *(bytes<0>*)<sym> = t457;

    // 0x1405f17dd: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10357;

    // 0x1405f17e7: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f17ef: cmp r9d, esi
    *(bytes<0>*)<sym> = t458;

    // 0x1405f17f5: add ecx, edx
    *(bytes<0>*)<sym> = t459;

    // 0x1405f180a: and r14d, edi
    *(bytes<0>*)<sym> = t460;

    // 0x1405f181e: cmp ebx, r14d
    *(bytes<0>*)<sym> = t461;

    // 0x1405f1825: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = t460;

    // 0x1405f1833: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1854: movzx ecx, dl
    *(bytes<0>*)<sym> = t462;
    *(bytes<0>*)<sym> = t463;

    // 0x1405f189b: mov qword ptr [rcx + r9], rbx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10826;

    // 0x1405f1963: cmp r9, rcx
    *(bytes<0>*)<sym> = t464;

    // 0x1405f1a39: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t465;
    *(uint8_t*)0x7fff001fedd6 = t466;
    *(uint8_t*)0x7fff001fedd5 = t467;
    *(uint8_t*)0x7fff001fedd4 = t468;
    *(uint8_t*)0x7fff001fedd3 = t469;
    *(uint8_t*)0x7fff001fedd2 = t470;
    *(uint8_t*)0x7fff001fedd1 = t471;
    *(uint64_t*)0x7fff001fedd0 = v11364;

    // 0x1405f1a68: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11438;

    // 0x1405f1a73: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t472;
    *(uint8_t*)0x7fff001fedce = t473;
    *(uint8_t*)0x7fff001fedcd = t474;
    *(uint8_t*)0x7fff001fedcc = t475;
    *(uint8_t*)0x7fff001fedcb = t476;
    *(uint8_t*)0x7fff001fedca = t477;
    *(uint8_t*)0x7fff001fedc9 = t478;
    *(uint64_t*)0x7fff001fedc8 = v11460;

    // 0x1405f1ac9: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1ad1: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xfc000001;

    // 0x1405f1af9: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1b09: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405f1b14: cmp edx, eax
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x1405f1b28: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t479;
    *(uint8_t*)0x7fff001fee1e = t480;
    *(uint8_t*)0x7fff001fee1d = t481;
    *(uint8_t*)0x7fff001fee1c = t482;
    *(uint8_t*)0x7fff001fee1b = t483;
    *(uint8_t*)0x7fff001fee1a = t484;
    *(uint8_t*)0x7fff001fee19 = t485;
    *(uint64_t*)0x7fff001fee18 = v11709;

    // 0x1405f1b33: mov qword ptr [r11], rax
    *(uint8_t*)0x7fff001fee47 = t479;
    *(uint8_t*)0x7fff001fee46 = t480;
    *(uint8_t*)0x7fff001fee45 = t481;
    *(uint8_t*)0x7fff001fee44 = t482;
    *(uint8_t*)0x7fff001fee43 = t483;
    *(uint8_t*)0x7fff001fee42 = t484;
    *(uint8_t*)0x7fff001fee41 = t485;
    *(uint64_t*)0x7fff001fee40 = v11709;

    // 0x1405f1b3a: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t486;
    *(uint8_t*)0x7fff001fee4e = t487;
    *(uint8_t*)0x7fff001fee4d = t488;
    *(uint8_t*)0x7fff001fee4c = t489;
    *(uint8_t*)0x7fff001fee4b = t490;
    *(uint8_t*)0x7fff001fee4a = t491;
    *(uint8_t*)0x7fff001fee49 = t492;
    *(uint64_t*)0x7fff001fee48 = v11735;

    // 0x1405f1b42: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t493;
    *(uint8_t*)0x7fff001fee76 = t494;
    *(uint8_t*)0x7fff001fee75 = t495;
    *(uint8_t*)0x7fff001fee74 = t496;
    *(uint8_t*)0x7fff001fee73 = t497;
    *(uint8_t*)0x7fff001fee72 = t498;
    *(uint8_t*)0x7fff001fee71 = t499;
    *(uint64_t*)0x7fff001fee70 = v11748;

    // 0x1405f1b46: mov qword ptr [r11 + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v11504;

    // 0x1405f1b55: test r13d, 0x3c00001
    *(bytes<0>*)<sym> = 0x3c00001;

    // 0x1405f1b8f: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v11867;

    // 0x1405f1bf2: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t500;
    *(uint8_t*)0x7fff001fef36 = t501;
    *(uint8_t*)0x7fff001fef35 = t502;
    *(uint8_t*)0x7fff001fef34 = t503;
    *(uint8_t*)0x7fff001fef33 = t504;
    *(uint8_t*)0x7fff001fef32 = t505;
    *(uint8_t*)0x7fff001fef31 = t506;
    *(uint64_t*)0x7fff001fef30 = v11981;

    // 0x1405f1c0e: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12016;

    // 0x1405f1ca3: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t507;
    *(uint8_t*)0x7fff001fefde = t508;
    *(uint8_t*)0x7fff001fefdd = t509;
    *(uint8_t*)0x7fff001fefdc = t510;
    *(uint8_t*)0x7fff001fefdb = t511;
    *(uint8_t*)0x7fff001fefda = t512;
    *(uint8_t*)0x7fff001fefd9 = t513;
    *(uint64_t*)0x7fff001fefd8 = v12177;

    // 0x1403f4ee5: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x4e;
    *(uint64_t*)0x7fff001fee38 = 0x1403f4eea;

    // 0x1403f4ef2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x4e;
    *(uint64_t*)0x7fff001feff8 = 0x1403f4ef6;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t514;
    *(uint8_t*)0x7fff001feff6 = t515;
    *(uint8_t*)0x7fff001feff5 = t516;
    *(uint8_t*)0x7fff001feff4 = t517;
    *(uint8_t*)0x7fff001feff3 = t518;
    *(uint8_t*)0x7fff001feff2 = t519;
    *(uint8_t*)0x7fff001feff1 = t520;
    *(uint64_t*)0x7fff001feff0 = v12444;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t521;
    *(uint8_t*)0x7fff001fefee = t522;
    *(uint8_t*)0x7fff001fefed = t523;
    *(uint8_t*)0x7fff001fefec = t524;
    *(uint8_t*)0x7fff001fefeb = t525;
    *(uint8_t*)0x7fff001fefea = t526;
    *(uint8_t*)0x7fff001fefe9 = t527;
    *(uint64_t*)0x7fff001fefe8 = v12452;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t528;
    *(uint8_t*)0x7fff001fefe6 = t529;
    *(uint8_t*)0x7fff001fefe5 = t530;
    *(uint8_t*)0x7fff001fefe4 = t531;
    *(uint8_t*)0x7fff001fefe3 = t532;
    *(uint8_t*)0x7fff001fefe2 = t533;
    *(uint8_t*)0x7fff001fefe1 = t534;
    *(uint64_t*)0x7fff001fefe0 = v12484;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t535;
    *(uint8_t*)0x7fff001fefde = t536;
    *(uint8_t*)0x7fff001fefdd = t537;
    *(uint8_t*)0x7fff001fefdc = t538;
    *(uint8_t*)0x7fff001fefdb = t539;
    *(uint8_t*)0x7fff001fefda = t540;
    *(uint8_t*)0x7fff001fefd9 = t541;
    *(uint64_t*)0x7fff001fefd8 = v12482;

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
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;
```
