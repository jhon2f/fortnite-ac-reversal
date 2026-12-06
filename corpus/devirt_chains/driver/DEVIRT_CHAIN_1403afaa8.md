# Devirtualized pseudocode — chain driver_1403afaa8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403afaa8` |
| seed | `0xed77502d58cb8605` |
| insns_emulated | `3378` |
| expected_insns | `963` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2582a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 944 |
| raw mem_writes | 5775 |
| stmts after lifting | 2171 |
| constant-only writes before fold | 1225 |
| constant-only writes after fold  | 1225 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 657 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.60 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2582c
```

## CSE common sub-expressions

```
    t1 = (v3267 * v3265)
    t2 = (v3269 + v2403)
    t3 = (v5290 ^ v5286)
    t4 = (v5292 * v5286)
    t5 = (v5303 >> 0x3c)
    t6 = (v5312 >> 0x20)
    t7 = (v5314 >> (zext<64>(extract<7:0>(v5305)) & 0x3f))
    t8 = (v5321 ^ v5299)
    t9 = (v5346 * v5286)
   t10 = (v5359 ^ v5357)
   t11 = (v5361 * v5357)
   t12 = (v5372 >> 0x3c)
   t13 = (v5381 >> 0x20)
   t14 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t15 = (v5390 ^ v5368)
   t16 = (v5397 * v5357)
   t17 = (v5353 ^ v5404)
   t18 = (v5417 ^ v5415)
   t19 = (v5419 * v5415)
   t20 = (v5430 >> 0x3c)
   t21 = (v5439 >> 0x20)
   t22 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
   t23 = (v5455 ^ v5408)
   t24 = (v5448 ^ v5426)
   t25 = (v5464 * v5415)
   t26 = (v5471 ^ v5404)
   t27 = (v5482 ^ v5475)
   t28 = (v5484 | v5457)
   t29 = (v5500 ^ v5498)
   t30 = (v5502 * v5498)
   t31 = (v5513 >> 0x3c)
   t32 = (v5522 >> 0x20)
   t33 = (v5524 >> (zext<64>(extract<7:0>(v5515)) & 0x3f))
   t34 = (v5531 ^ v5509)
   t35 = (v5538 * v5498)
   t36 = (v5545 ^ v5404)
   t37 = (v5556 ^ v5549)
   t38 = (v5558 | v5491)
   t39 = concat(0x0, ((v5609 == 1) ? 0x1 : 0x0))
   t40 = (v5288 ^ v5615)
   t41 = (v5617 * v5615)
   t42 = (v5628 >> 0x3c)
   t43 = (v5637 >> 0x20)
   t44 = (v5639 >> (zext<64>(extract<7:0>(v5630)) & 0x3f))
   t45 = (v5646 ^ v5624)
   t46 = (v5653 * v5615)
   t47 = (v5660 ^ v5404)
   t48 = (v5682 - v5254)
   t49 = (v5692 - v5593)
   t50 = (v5708 + v5700)
   t51 = zext<?>(v5720)
   t52 = (v5710 * v5728)
   t53 = (v5817 - v5797)
   t54 = (v5833 + v5825)
   t55 = (v5859 + v5797)
   t56 = (v5875 + v5867)
   t57 = (v5877 + v5885)
   t58 = (v5910 * v5912)
   t59 = (v5912 - v5918)
   t60 = (v5914 - v5934)
   t61 = (v5920 - v5950)
   t62 = -(v5950)
   t63 = (v5966 - v5918)
   t64 = (v6040 - v6036)
   t65 = (v5946 + v5934)
   t66 = (v5958 - v6048)
   t67 = (v6064 + v6048)
   t68 = (v6072 * v5728)
   t69 = (v6056 - v6088)
   t70 = (v6080 + v6088)
   t71 = (v6100 + v6110)
   t72 = (v6185 * v6187)
   t73 = (v6176 | v5728)
   t74 = (v6206 * v6187)
   t75 = (v6219 * v6213)
   t76 = (v6226 + v6189)
   t77 = (v6213 * v6183)
   t78 = (v6238 + v3273)
   t79 = (v6250 + v6230)
   t80 = (v6279 * v6281)
   t81 = (v6323 | v6193)
   t82 = (v6330 * v6281)
   t83 = (v6343 * v6337)
   t84 = (v6345 + v6283)
   t85 = (v6281 * v6341)
   t86 = (v6376 & v6386)
   t87 = (v6365 >> 0x22)
   t88 = zext<?>(v6418)
   t89 = zext<?>(v6434)
   t90 = zext<?>(v6458)
   t91 = (v6337 * v6467)
   t92 = (v6469 + v6357)
   t93 = (v6459 << 0x22)
   t94 = (v6481 + v6489)
   t95 = (v6504 + v6349)
   t96 = (v6694 | v6698)
   t97 = (v6686 * v6700)
   t98 = (v6718 + v6678)
   t99 = (v6828 * v6698)
  t100 = (v6818 - v6838)
  t101 = (v6850 + v6842)
  t102 = (v6578 ^ v6885)
  t103 = (v6894 - v6887)
  t104 = (v6896 * v6878)
  t105 = -(v6887)
  t106 = (v6910 - v6904)
  t107 = (v6945 | v6878)
  t108 = (v6947 * v6958)
  t109 = (v6904 + v6887)
  t110 = (v7037 - v7025)
  t111 = (v7053 * v6700)
  t112 = (v7061 + v7045)
  t113 = (v6926 + v7007)
  t114 = zext<?>(v7217)
  t115 = zext<?>(v7222)
  t116 = zext<?>(v7314)
  t117 = zext<?>(v7319)
  t118 = zext<?>(v7383)
  t119 = zext<?>(v7388)
  t120 = zext<?>(v7456)
  t121 = zext<?>(v7461)
  t122 = zext<?>(v7534)
  t123 = zext<?>(v7539)
  t124 = zext<?>(v7572)
  t125 = zext<?>(v7577)
  t126 = (v7595 + v5664)
  t127 = (v7652 + v6838)
  t128 = (v7660 + v6930)
  t129 = (v7676 + v7668)
  t130 = (v7678 + v5889)
  t131 = (v7860 * v7858)
  t132 = (v7866 >> 0x20)
  t133 = (v7875 >> 0x3c)
  t134 = (v7868 >> (zext<64>(extract<7:0>(v7877)) & 0x3f))
  t135 = (v7884 ^ v7862)
  t136 = (v7893 * v7858)
  t137 = (v7900 ^ v7854)
  t138 = (v7856 << 0x30)
  t139 = (v7911 | v7750)
  t140 = (v7925 * v7904)
  t141 = -(v7927)
  t142 = (v7943 * v7904)
  t143 = (v7949 ^ v7854)
  t144 = (v7951 ^ v7945)
  t145 = (v7965 * v7904)
  t146 = (v7971 - v7967)
  t147 = extract<63:56>(v2048)
  t148 = extract<55:48>(v2048)
  t149 = extract<47:40>(v2048)
  t150 = extract<39:32>(v2048)
  t151 = extract<31:24>(v2048)
  t152 = extract<23:16>(v2048)
  t153 = extract<15:8>(v2048)
  t154 = extract<63:56>(v2050)
  t155 = extract<55:48>(v2050)
  t156 = extract<47:40>(v2050)
  t157 = extract<39:32>(v2050)
  t158 = extract<31:24>(v2050)
  t159 = extract<23:16>(v2050)
  t160 = extract<15:8>(v2050)
  t161 = extract<63:56>(v2054)
  t162 = extract<55:48>(v2054)
  t163 = extract<47:40>(v2054)
  t164 = extract<39:32>(v2054)
  t165 = extract<31:24>(v2054)
  t166 = extract<23:16>(v2054)
  t167 = extract<15:8>(v2054)
  t168 = extract<63:56>(v2058)
  t169 = extract<55:48>(v2058)
  t170 = extract<47:40>(v2058)
  t171 = extract<39:32>(v2058)
  t172 = extract<31:24>(v2058)
  t173 = extract<23:16>(v2058)
  t174 = extract<15:8>(v2058)
  t175 = extract<63:56>(v2056)
  t176 = extract<55:48>(v2056)
  t177 = extract<47:40>(v2056)
  t178 = extract<39:32>(v2056)
  t179 = extract<31:24>(v2056)
  t180 = extract<23:16>(v2056)
  t181 = extract<15:8>(v2056)
  t182 = extract<63:56>(v2051)
  t183 = extract<55:48>(v2051)
  t184 = extract<47:40>(v2051)
  t185 = extract<39:32>(v2051)
  t186 = extract<31:24>(v2051)
  t187 = extract<23:16>(v2051)
  t188 = extract<15:8>(v2051)
  t189 = extract<63:56>(v2053)
  t190 = extract<55:48>(v2053)
  t191 = extract<47:40>(v2053)
  t192 = extract<39:32>(v2053)
  t193 = extract<31:24>(v2053)
  t194 = extract<23:16>(v2053)
  t195 = extract<15:8>(v2053)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2057)
  t204 = extract<55:48>(v2057)
  t205 = extract<47:40>(v2057)
  t206 = extract<39:32>(v2057)
  t207 = extract<31:24>(v2057)
  t208 = extract<23:16>(v2057)
  t209 = extract<15:8>(v2057)
  t210 = extract<63:56>(v2403)
  t211 = extract<55:48>(v2403)
  t212 = extract<47:40>(v2403)
  t213 = extract<39:32>(v2403)
  t214 = extract<31:24>(v2403)
  t215 = extract<23:16>(v2403)
  t216 = extract<15:8>(v2403)
  t217 = extract<63:56>(v2059)
  t218 = extract<55:48>(v2059)
  t219 = extract<47:40>(v2059)
  t220 = extract<39:32>(v2059)
  t221 = extract<31:24>(v2059)
  t222 = extract<23:16>(v2059)
  t223 = extract<15:8>(v2059)
  t224 = extract<63:56>(v2049)
  t225 = extract<55:48>(v2049)
  t226 = extract<47:40>(v2049)
  t227 = extract<39:32>(v2049)
  t228 = extract<31:24>(v2049)
  t229 = extract<23:16>(v2049)
  t230 = extract<15:8>(v2049)
  t231 = extract<63:56>(v3213)
  t232 = extract<55:48>(v3213)
  t233 = extract<47:40>(v3213)
  t234 = extract<39:32>(v3213)
  t235 = extract<31:24>(v3213)
  t236 = extract<23:16>(v3213)
  t237 = extract<15:8>(v3213)
  t238 = extract<63:56>(v3273)
  t239 = extract<55:48>(v3273)
  t240 = extract<47:40>(v3273)
  t241 = extract<39:32>(v3273)
  t242 = extract<31:24>(v3273)
  t243 = extract<23:16>(v3273)
  t244 = extract<15:8>(v3273)
  t245 = extract<63:56>(v3364)
  t246 = extract<55:48>(v3364)
  t247 = extract<47:40>(v3364)
  t248 = extract<39:32>(v3364)
  t249 = extract<31:24>(v3364)
  t250 = extract<23:16>(v3364)
  t251 = extract<15:8>(v3364)
  t252 = extract<63:56>(v3390)
  t253 = extract<55:48>(v3390)
  t254 = extract<47:40>(v3390)
  t255 = extract<39:32>(v3390)
  t256 = extract<31:24>(v3390)
  t257 = extract<23:16>(v3390)
  t258 = extract<15:8>(v3390)
  t259 = extract<63:56>(v3403)
  t260 = extract<55:48>(v3403)
  t261 = extract<47:40>(v3403)
  t262 = extract<39:32>(v3403)
  t263 = extract<31:24>(v3403)
  t264 = extract<23:16>(v3403)
  t265 = extract<15:8>(v3403)
  t266 = extract<63:56>(v3418)
  t267 = extract<55:48>(v3418)
  t268 = extract<47:40>(v3418)
  t269 = extract<39:32>(v3418)
  t270 = extract<31:24>(v3418)
  t271 = extract<23:16>(v3418)
  t272 = extract<15:8>(v3418)
  t273 = extract<63:56>(v3431)
  t274 = extract<55:48>(v3431)
  t275 = extract<47:40>(v3431)
  t276 = extract<39:32>(v3431)
  t277 = extract<31:24>(v3431)
  t278 = extract<23:16>(v3431)
  t279 = extract<15:8>(v3431)
  t280 = extract<63:56>(v3444)
  t281 = extract<55:48>(v3444)
  t282 = extract<47:40>(v3444)
  t283 = extract<39:32>(v3444)
  t284 = extract<31:24>(v3444)
  t285 = extract<23:16>(v3444)
  t286 = extract<15:8>(v3444)
  t287 = extract<63:56>(v3457)
  t288 = extract<55:48>(v3457)
  t289 = extract<47:40>(v3457)
  t290 = extract<39:32>(v3457)
  t291 = extract<31:24>(v3457)
  t292 = extract<23:16>(v3457)
  t293 = extract<15:8>(v3457)
  t294 = extract<63:56>(v3470)
  t295 = extract<55:48>(v3470)
  t296 = extract<47:40>(v3470)
  t297 = extract<39:32>(v3470)
  t298 = extract<31:24>(v3470)
  t299 = extract<23:16>(v3470)
  t300 = extract<15:8>(v3470)
  t301 = extract<63:56>(v5664)
  t302 = extract<55:48>(v5664)
  t303 = extract<47:40>(v5664)
  t304 = extract<39:32>(v5664)
  t305 = extract<31:24>(v5664)
  t306 = extract<23:16>(v5664)
  t307 = extract<15:8>(v5664)
  t308 = (extract<31:0>(v5613) & 0x1)
  t309 = extract<63:56>(v5889)
  t310 = extract<55:48>(v5889)
  t311 = extract<47:40>(v5889)
  t312 = extract<39:32>(v5889)
  t313 = extract<31:24>(v5889)
  t314 = extract<23:16>(v5889)
  t315 = extract<15:8>(v5889)
  t316 = extract<63:56>(v5897)
  t317 = extract<55:48>(v5897)
  t318 = extract<47:40>(v5897)
  t319 = extract<39:32>(v5897)
  t320 = extract<31:24>(v5897)
  t321 = extract<23:16>(v5897)
  t322 = extract<15:8>(v5897)
  t323 = extract<63:56>(v6114)
  t324 = extract<55:48>(v6114)
  t325 = extract<47:40>(v6114)
  t326 = extract<39:32>(v6114)
  t327 = extract<31:24>(v6114)
  t328 = extract<23:16>(v6114)
  t329 = extract<15:8>(v6114)
  t330 = extract<63:56>(v5728)
  t331 = extract<55:48>(v5728)
  t332 = extract<47:40>(v5728)
  t333 = extract<39:32>(v5728)
  t334 = extract<31:24>(v5720)
  t335 = extract<23:16>(v5720)
  t336 = extract<15:8>(v5720)
  t337 = extract<63:56>(v6256)
  t338 = extract<55:48>(v6256)
  t339 = extract<47:40>(v6256)
  t340 = extract<39:32>(v6256)
  t341 = extract<31:24>(v6256)
  t342 = extract<23:16>(v6256)
  t343 = extract<15:8>(v6256)
  t344 = extract<31:0>(v6409)
  t345 = (extract<31:0>(v6409) + zext<?>(v6428))
  t346 = (v6434 - (v6418 + zext<?>(v6452)))
  t347 = extract<63:56>(v6508)
  t348 = extract<55:48>(v6508)
  t349 = extract<47:40>(v6508)
  t350 = extract<39:32>(v6508)
  t351 = extract<31:24>(v6508)
  t352 = extract<23:16>(v6508)
  t353 = extract<15:8>(v6508)
  t354 = extract<63:56>(v6700)
  t355 = extract<55:48>(v6700)
  t356 = extract<47:40>(v6700)
  t357 = extract<39:32>(v6700)
  t358 = extract<31:24>(v6700)
  t359 = extract<23:16>(v6700)
  t360 = extract<15:8>(v6700)
  t361 = extract<63:56>(v6722)
  t362 = extract<55:48>(v6722)
  t363 = extract<47:40>(v6722)
  t364 = extract<39:32>(v6722)
  t365 = extract<31:24>(v6722)
  t366 = extract<23:16>(v6722)
  t367 = extract<15:8>(v6722)
  t368 = extract<63:56>(v6930)
  t369 = extract<55:48>(v6930)
  t370 = extract<47:40>(v6930)
  t371 = extract<39:32>(v6930)
  t372 = extract<31:24>(v6930)
  t373 = extract<23:16>(v6930)
  t374 = extract<15:8>(v6930)
  t375 = extract<63:56>(v6970)
  t376 = extract<55:48>(v6970)
  t377 = extract<47:40>(v6970)
  t378 = extract<39:32>(v6970)
  t379 = extract<31:24>(v6970)
  t380 = extract<23:16>(v6970)
  t381 = extract<15:8>(v6970)
  t382 = extract<63:56>(v7065)
  t383 = extract<55:48>(v7065)
  t384 = extract<47:40>(v7065)
  t385 = extract<39:32>(v7065)
  t386 = extract<31:24>(v7065)
  t387 = extract<23:16>(v7065)
  t388 = extract<15:8>(v7065)
  t389 = extract<63:56>(v7086)
  t390 = extract<55:48>(v7086)
  t391 = extract<47:40>(v7086)
  t392 = extract<39:32>(v7086)
  t393 = extract<31:24>(v7086)
  t394 = extract<23:16>(v7086)
  t395 = extract<15:8>(v7086)
  t396 = (0xc7260630 * v5720)
  t397 = (v7217 + 0x88b57f6c)
  t398 = extract<31:24>(v7222)
  t399 = extract<23:16>(v7222)
  t400 = extract<15:8>(v7222)
  t401 = (0x8ee5cfba * v5720)
  t402 = (v7314 + 0x36ab828c)
  t403 = extract<31:24>(v7319)
  t404 = extract<23:16>(v7319)
  t405 = extract<15:8>(v7319)
  t406 = extract<7:0>(v7319)
  t407 = (0x3c15ec69 * v5720)
  t408 = (0x88b57f6c + v7383)
  t409 = extract<31:24>(v7388)
  t410 = extract<23:16>(v7388)
  t411 = extract<15:8>(v7388)
  t412 = (0x658aceae * v5720)
  t413 = (v7456 + 0x403cde86)
  t414 = extract<31:24>(v7461)
  t415 = extract<23:16>(v7461)
  t416 = extract<15:8>(v7461)
  t417 = extract<7:0>(v7461)
  t418 = (0x56ef4ee0 * v5720)
  t419 = (v7534 + 0x1)
  t420 = extract<31:24>(v7539)
  t421 = extract<23:16>(v7539)
  t422 = extract<15:8>(v7539)
  t423 = (0x1bfe288a * v5720)
  t424 = (v7572 + 0x3f4bbfd4)
  t425 = extract<31:24>(v7577)
  t426 = extract<23:16>(v7577)
  t427 = extract<15:8>(v7577)
  t428 = extract<7:0>(v7577)
  t429 = extract<63:56>(v7603)
  t430 = extract<55:48>(v7603)
  t431 = extract<47:40>(v7603)
  t432 = extract<39:32>(v7603)
  t433 = extract<31:24>(v7603)
  t434 = extract<23:16>(v7603)
  t435 = extract<15:8>(v7603)
  t436 = extract<63:56>(v7732)
  t437 = extract<55:48>(v7732)
  t438 = extract<47:40>(v7732)
  t439 = extract<39:32>(v7732)
  t440 = extract<31:24>(v7732)
  t441 = extract<23:16>(v7732)
  t442 = extract<15:8>(v7732)
  t443 = extract<63:56>(v7740)
  t444 = extract<55:48>(v7740)
  t445 = extract<47:40>(v7740)
  t446 = extract<39:32>(v7740)
  t447 = extract<31:24>(v7740)
  t448 = extract<23:16>(v7740)
  t449 = extract<15:8>(v7740)
  t450 = extract<63:56>(v7772)
  t451 = extract<55:48>(v7772)
  t452 = extract<47:40>(v7772)
  t453 = extract<39:32>(v7772)
  t454 = extract<31:24>(v7772)
  t455 = extract<23:16>(v7772)
  t456 = extract<15:8>(v7772)
  t457 = extract<63:56>(v7770)
  t458 = extract<55:48>(v7770)
  t459 = extract<47:40>(v7770)
  t460 = extract<39:32>(v7770)
  t461 = extract<31:24>(v7770)
  t462 = extract<23:16>(v7770)
  t463 = extract<15:8>(v7770)
  t464 = extract<7:0>(v7918)
  t465 = (0x2 * extract<7:0>(v7918))
  t466 = (0x3 * extract<7:0>(v7918))
  t467 = (0x4 * extract<7:0>(v7918))
  t468 = (0x5 * extract<7:0>(v7918))
  t469 = (0x6 * extract<7:0>(v7918))
  t470 = (0x7 * extract<7:0>(v7918))
  t471 = (0x8 * extract<7:0>(v7918))
  t472 = (0x9 * extract<7:0>(v7918))
  t473 = (0xa * extract<7:0>(v7918))
  t474 = (0xb * extract<7:0>(v7918))
  t475 = (0xc * extract<7:0>(v7918))
  t476 = (0xd * extract<7:0>(v7918))
  t477 = (0xe * extract<7:0>(v7918))
  t478 = (0xf * extract<7:0>(v7918))
  t479 = (0x10 * extract<7:0>(v7918))
  t480 = (0x11 * extract<7:0>(v7918))
  t481 = (0x12 * extract<7:0>(v7918))
  t482 = (0x13 * extract<7:0>(v7918))
  t483 = (0x14 * extract<7:0>(v7918))
  t484 = (0x15 * extract<7:0>(v7918))
  t485 = (0x16 * extract<7:0>(v7918))
  t486 = (0x17 * extract<7:0>(v7918))
  t487 = (0x18 * extract<7:0>(v7918))
  t488 = (0x19 * extract<7:0>(v7918))
  t489 = (0x1a * extract<7:0>(v7918))
  t490 = (0x1b * extract<7:0>(v7918))
  t491 = (0x1c * extract<7:0>(v7918))
  t492 = (0x1d * extract<7:0>(v7918))
  t493 = (0x1e * extract<7:0>(v7918))
  t494 = (0x1f * extract<7:0>(v7918))
  t495 = (0x20 * extract<7:0>(v7918))
  t496 = (0x21 * extract<7:0>(v7918))
  t497 = (0x22 * extract<7:0>(v7918))
  t498 = (0x23 * extract<7:0>(v7918))
  t499 = (0x24 * extract<7:0>(v7918))
  t500 = (0x25 * extract<7:0>(v7918))
  t501 = (0x26 * extract<7:0>(v7918))
  t502 = (0x27 * extract<7:0>(v7918))
  t503 = (0x28 * extract<7:0>(v7918))
  t504 = (0x29 * extract<7:0>(v7918))
  t505 = (0x2a * extract<7:0>(v7918))
  t506 = (0x2b * extract<7:0>(v7918))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a24fac: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b93a05: mov rbp, rsp
    rbp = v2770;

    // 0x140b93a0f: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x140b93a1e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x140b93a26: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140b93a51: mov r15, rcx
    r15 = v2840;

    // 0x140b93a85: mov r9, r14
    r9 = v2805;

    // 0x140b93a88: xor r9, r8
    r9 = v2881;

    // 0x140b93a8f: mov rcx, r9
    rcx = v2892;

    // 0x140b93a96: mov rdi, r9
    rdi = v2892;

    // 0x140b93aad: mov r10, r14
    r10 = v2805;

    // 0x140b93ab0: xor r10, r9
    r10 = v2928;

    // 0x140b93ab7: mov rcx, r10
    rcx = v2939;

    // 0x140b93abe: mov rbx, r10
    rbx = v2939;

    // 0x140b93ac5: shr rbx, cl
    rbx = v2954;

    // 0x140b93ae0: mov r9, r14
    r9 = v2805;

    // 0x140b93ae3: xor r9, r8
    r9 = v2990;

    // 0x140b93aea: mov rcx, r9
    rcx = v3001;

    // 0x140b93af1: mov r10, r9
    r10 = v3001;

    // 0x140b93af8: shr r10, cl
    r10 = v3016;

    // 0x140b93b12: mov r13, rbx
    r13 = v2979;

    // 0x140b93b35: or r8, rcx
    r8 = v3032;

    // 0x140b93b45: mov r9, r14
    r9 = v2805;

    // 0x140b93b48: xor r9, r8
    r9 = v3105;

    // 0x140b93b4f: mov rcx, r9
    rcx = v3116;

    // 0x140b93b56: mov r10, r9
    r10 = v3116;

    // 0x140b93b81: mov r9, rcx
    r9 = v3177;

    // 0x140b93ba1: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x140b93bb1: imul rax, r9
    rax = v2873;

    // 0x140b93bb8: imul rax, r15
    rax = v3241;

    // 0x140b93bbc: imul rcx, r9
    rcx = v3205;

    // 0x140b93bcd: mov rdx, rsi
    rdx = v3213;

    // 0x140b93bd0: imul rdx, r8
    rdx = t1;

    // 0x140b93bd4: add rdx, qword ptr [r12 + 0x150]
    rdx = t2;

    // 0x140b93be3: imul rcx, r15
    rcx = v3257;

    // 0x140b93c1a: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x140b93c25: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140b93c3a: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x140b93c43: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x140b93c4f: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x140b93c57: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x140b93c66: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x140b93c75: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x140b93c84: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x140b93c93: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140b93cd7: imul rax, rcx
    rax = v3542;

    // 0x140b93d01: imul rsi, r15
    rsi = v3581;

    // 0x140b93d11: mov r9, r14
    r9 = v2805;

    // 0x140b93d29: mov rax, r11
    rax = v3664;

    // 0x140b93d37: mov rcx, r10
    rcx = v3677;

    // 0x140b93d49: add rcx, rdx
    rcx = v3690;

    // 0x140b93d4c: mov rdx, rcx
    rdx = v3705;

    // 0x140b93d4f: add rcx, rax
    rcx = v3670;

    // 0x140b93d92: mov rdx, r8
    rdx = v3743;

    // 0x140b93e04: mov r9, qword ptr [rbp - 0x40]
    r9 = v2805;

    // 0x140b93e08: mov rax, r9
    rax = v4007;

    // 0x140b93e1f: mov rsi, r8
    rsi = v3743;

    // 0x140b93e28: mov rax, qword ptr [rbp - 0x28]
    rax = v3725;

    // 0x140b93e8d: mov rsi, rax
    rsi = v4243;

    // 0x140b93e9a: mov r15, qword ptr [rbp - 0x60]
    r15 = v2807;

    // 0x140b93ebe: imul rdx, qword ptr [rbp - 0x38]
    rdx = v4282;

    // 0x140b93ed0: mov r10, rsi
    r10 = v4250;

    // 0x140b93ef1: mov r13, r9
    r13 = v4007;

    // 0x140b93ef4: mov rsi, r9
    rsi = v4007;

    // 0x140b93ef7: xor rsi, rdx
    rsi = v4341;

    // 0x140b93efe: mov rcx, rsi
    rcx = v4354;

    // 0x140b93f05: mov rax, rsi
    rax = v4354;

    // 0x140b93f19: mov r8, r9
    r8 = v4007;

    // 0x140b93f1c: xor r8, rdi
    r8 = v4383;

    // 0x140b93f23: mov rcx, r8
    rcx = v4394;

    // 0x140b93f2a: mov r9, r8
    r9 = v4394;

    // 0x140b93f4c: mov rsi, r13
    rsi = v4343;

    // 0x140b93f4f: xor rsi, rdx
    rsi = v4445;

    // 0x140b93f56: mov rcx, rsi
    rcx = v4456;

    // 0x140b93f5d: mov r8, rsi
    r8 = v4456;

    // 0x140b93f6e: imul r11, qword ptr [rbp - 0x30]
    r11 = v4333;

    // 0x140b93fb3: mov r8, r13
    r8 = v4343;

    // 0x140b93fb6: xor r8, rsi
    r8 = v4572;

    // 0x140b93fbd: mov rcx, r8
    rcx = v4583;

    // 0x140b93fc4: mov r9, r8
    r9 = v4583;

    // 0x140b94004: mov r8, r13
    r8 = v4343;

    // 0x140b94007: xor r8, rdi
    r8 = v4675;

    // 0x140b9400e: mov rcx, r8
    rcx = v4686;

    // 0x140b94015: mov r9, r8
    r9 = v4686;

    // 0x140b94047: mov r9, rcx
    r9 = v4770;

    // 0x140b94054: mov r13, qword ptr [rbp - 0x20]
    r13 = v3377;

    // 0x140b94058: mov r8, r13
    r8 = v4776;

    // 0x140b94062: mov rcx, r8
    rcx = v4787;

    // 0x140b94069: mov rdi, r8
    rdi = v4787;

    // 0x140b9408b: mov r8, r13
    r8 = v4776;

    // 0x140b94095: mov rcx, r8
    rcx = v4856;

    // 0x140b9409c: mov rsi, r8
    rsi = v4856;

    // 0x140b940b4: mov r10, qword ptr [rbp - 0x80]
    r10 = v3511;

    // 0x140b940c9: sub rax, r14
    rax = v4922;

    // 0x140b940cc: imul rax, rcx
    rax = v4924;

    // 0x140b940f2: mov r8, r13
    r8 = v4776;

    // 0x140b940fc: mov rcx, r8
    rcx = v4980;

    // 0x140b94103: mov r9, r8
    r9 = v4980;

    // 0x140b9410a: shr r9, cl
    r9 = v4995;

    // 0x140b94137: mov r8, r13
    r8 = v4776;

    // 0x140b94141: mov rcx, r8
    rcx = v5064;

    // 0x140b94148: mov r9, r8
    r9 = v5064;

    // 0x140b9415c: mov r12, qword ptr [rbp - 0x10]
    r12 = v3609;

    // 0x140b9418d: mov r8, rcx
    r8 = v5156;

    // 0x140b9419a: mov r9, r13
    r9 = v4776;

    // 0x140b941a4: mov rcx, r9
    rcx = v5176;

    // 0x140b941ab: mov rdx, r9
    rdx = v5176;

    // 0x140b941d0: add rax, r14
    rax = v4932;

    // 0x140b941d3: mov rcx, rdx
    rcx = v5236;

    // 0x140b941f4: mov r11, qword ptr [rbp - 0x48]
    r11 = v3403;

    // 0x140b941f8: mov r9, r11
    r9 = v5288;

    // 0x140b941fb: xor r9, r8
    r9 = t3;

    // 0x140b941fe: imul r9, r8
    r9 = t4;

    // 0x140b94202: mov rcx, r9
    rcx = v5299;

    // 0x140b94205: shr rcx, 0x3c
    rcx = t5;

    // 0x140b94209: mov rsi, r9
    rsi = v5299;

    // 0x140b9420c: shr rsi, 0x20
    rsi = t6;

    // 0x140b94210: shr rsi, cl
    rsi = t7;

    // 0x140b94220: sub rdx, rdi
    rdx = v5330;

    // 0x140b94223: xor rsi, r9
    rsi = t8;

    // 0x140b94226: imul rsi, r8
    rsi = t9;

    // 0x140b94234: mov r10, r11
    r10 = v5288;

    // 0x140b94237: xor r10, r9
    r10 = t10;

    // 0x140b9423a: imul r10, r9
    r10 = t11;

    // 0x140b9423e: mov rcx, r10
    rcx = v5368;

    // 0x140b94241: shr rcx, 0x3c
    rcx = t12;

    // 0x140b94245: mov r8, r10
    r8 = v5368;

    // 0x140b94248: shr r8, 0x20
    r8 = t13;

    // 0x140b9424c: shr r8, cl
    r8 = t14;

    // 0x140b9424f: xor r8, r10
    r8 = t15;

    // 0x140b94252: imul r8, r9
    r8 = t16;

    // 0x140b94256: xor rsi, r8
    rsi = t17;

    // 0x140b94263: mov r10, r11
    r10 = v5288;

    // 0x140b94266: xor r10, r9
    r10 = t18;

    // 0x140b94269: imul r10, r9
    r10 = t19;

    // 0x140b9426d: mov rcx, r10
    rcx = v5426;

    // 0x140b94270: shr rcx, 0x3c
    rcx = t20;

    // 0x140b94274: mov rbx, r10
    rbx = v5426;

    // 0x140b94277: shr rbx, 0x20
    rbx = t21;

    // 0x140b9427b: shr rbx, cl
    rbx = t22;

    // 0x140b94288: xor rcx, rsi
    rcx = t23;

    // 0x140b9428b: xor rbx, r10
    rbx = t24;

    // 0x140b9428e: imul rbx, r9
    rbx = t25;

    // 0x140b94292: xor rbx, r8
    rbx = t26;

    // 0x140b9429f: xor r9, rbx
    r9 = t27;

    // 0x140b942a2: or r9, rcx
    r9 = t28;

    // 0x140b942af: mov r10, r11
    r10 = v5288;

    // 0x140b942b2: xor r10, rsi
    r10 = t29;

    // 0x140b942b5: imul r10, rsi
    r10 = t30;

    // 0x140b942b9: mov rcx, r10
    rcx = v5509;

    // 0x140b942bc: shr rcx, 0x3c
    rcx = t31;

    // 0x140b942c0: mov rbx, r10
    rbx = v5509;

    // 0x140b942c3: shr rbx, 0x20
    rbx = t32;

    // 0x140b942c7: shr rbx, cl
    rbx = t33;

    // 0x140b942ca: xor rbx, r10
    rbx = t34;

    // 0x140b942cd: imul rbx, rsi
    rbx = t35;

    // 0x140b942d1: xor rbx, r8
    rbx = t36;

    // 0x140b942de: xor rcx, rbx
    rcx = t37;

    // 0x140b942ea: mov r10, qword ptr [rbp - 0x30]
    r10 = v2842;

    // 0x140b942f4: mov r12, r15
    r12 = v4254;

    // 0x140b942fb: imul rdx, r13
    rdx = v5338;

    // 0x140b94301: or rcx, r9
    rcx = t38;

    // 0x140b94304: sete sil
    rsi = t39;

    // 0x140b94308: mov r14, rsi
    r14 = v5611;

    // 0x140b94315: xor r11, r9
    r11 = t40;

    // 0x140b94318: imul r11, r9
    r11 = t41;

    // 0x140b9431c: mov rcx, r11
    rcx = v5624;

    // 0x140b9431f: shr rcx, 0x3c
    rcx = t42;

    // 0x140b94323: mov rsi, r11
    rsi = v5624;

    // 0x140b94326: shr rsi, 0x20
    rsi = t43;

    // 0x140b9432a: shr rsi, cl
    rsi = t44;

    // 0x140b9432d: xor rsi, r11
    rsi = t45;

    // 0x140b94330: imul rsi, r9
    rsi = t46;

    // 0x140b94334: xor rsi, r8
    rsi = t47;

    // 0x140b9433b: mov rcx, rsi
    rcx = v5664;

    // 0x140b9433e: sub rcx, rax
    rcx = t48;

    // 0x140b94341: sub rcx, rdi
    rcx = v5684;

    // 0x140b94344: sub rcx, rdx
    rcx = t49;

    // 0x140b94351: add r8, rcx
    r8 = t50;

    // 0x140b94354: mov rcx, r10
    rcx = v5578;

    // 0x140b94357: and r14d, ecx
    r14 = t51;

    // 0x140b9435a: mov r10, r14
    r10 = v5721;

    // 0x140b9435d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v3184;

    // 0x140b9436d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2805;

    // 0x140b94371: xor rbx, r9
    rbx = v5739;

    // 0x140b94378: mov rcx, rbx
    rcx = v5750;

    // 0x140b9437f: mov r14, rbx
    r14 = v5750;

    // 0x140b94397: imul r8, r10
    r8 = t52;

    // 0x140b9439e: sub r14, rdi
    r14 = v5801;

    // 0x140b943a4: sub r14, r8
    r14 = t53;

    // 0x140b943b1: add rcx, r14
    rcx = t54;

    // 0x140b943bb: add rax, rdi
    rax = v5843;

    // 0x140b943c1: add rax, r8
    rax = t55;

    // 0x140b943ce: add rdx, rax
    rdx = t56;

    // 0x140b943d1: imul rcx, rsi
    rcx = v5835;

    // 0x140b943d5: add rdx, rcx
    rdx = t57;

    // 0x140b943d8: mov r11, rdx
    r11 = v5889;

    // 0x140b943e9: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3364;

    // 0x140b943f0: imul rax, rdi
    rax = t58;

    // 0x140b943f4: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3431;

    // 0x140b943fb: sub rdi, rcx
    rdi = t59;

    // 0x140b943fe: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4816;

    // 0x140b94406: lea r8, [rcx + rdx]
    r8 = v5918;

    // 0x140b9440a: sub rax, r8
    rax = t60;

    // 0x140b9440d: mov r15, qword ptr [rbp - 0x28]
    r15 = v4904;

    // 0x140b94411: imul rax, r15
    rax = v5936;

    // 0x140b94415: add rdx, rax
    rdx = v5946;

    // 0x140b94418: sub rdi, rdx
    rdi = t61;

    // 0x140b9441b: neg rdx
    rdx = t62;

    // 0x140b9441e: mov r9, rdx
    r9 = v5966;

    // 0x140b94421: sub rdx, rcx
    rdx = t63;

    // 0x140b9442d: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3483;

    // 0x140b94434: mov rbx, r14
    rbx = v6001;

    // 0x140b9443a: add rdx, rbx
    rdx = v5976;

    // 0x140b9443d: mov rcx, rdi
    rcx = v5958;

    // 0x140b94440: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5207;

    // 0x140b94448: sub r9, rcx
    r9 = v5974;

    // 0x140b9444b: imul r9, r13
    r9 = v6028;

    // 0x140b9444f: sub rdx, rcx
    rdx = v6012;

    // 0x140b94452: add rcx, r9
    rcx = v6036;

    // 0x140b94455: sub rdx, r9
    rdx = t64;

    // 0x140b94458: add rax, r8
    rax = t65;

    // 0x140b9445b: sub rdi, rcx
    rdi = t66;

    // 0x140b9445e: add rax, rcx
    rax = t67;

    // 0x140b94461: imul rdi, r10
    rdi = t68;

    // 0x140b94465: sub rdx, rdi
    rdx = t69;

    // 0x140b94468: add rax, rdi
    rax = t70;

    // 0x140b9446b: mov rdi, rsi
    rdi = v5732;

    // 0x140b9446e: imul rdx, rsi
    rdx = v6092;

    // 0x140b94472: add rax, rdx
    rax = t71;

    // 0x140b94475: mov r8, qword ptr [rbp - 0x78]
    r8 = v2673;

    // 0x140b94480: mov rax, r13
    rax = v5591;

    // 0x140b94483: or rax, r15
    rax = v6146;

    // 0x140b9448d: or rax, qword ptr [rbp - 0xb0]
    rax = v6155;

    // 0x140b94494: or rax, rbx
    rax = v6162;

    // 0x140b944ac: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3213;

    // 0x140b944b3: imul rdx, rsi
    rdx = t72;

    // 0x140b944b7: mov r9, r10
    r9 = v5728;

    // 0x140b944c1: or rax, r10
    rax = t73;

    // 0x140b944c4: imul rax, rsi
    rax = t74;

    // 0x140b944d5: imul rsi, rax
    rsi = t75;

    // 0x140b944d9: add rsi, rdx
    rsi = t76;

    // 0x140b944dc: imul rax, rcx
    rax = t77;

    // 0x140b944e0: add rax, qword ptr [rbp - 0xf8]
    rax = t78;

    // 0x140b944e7: imul rax, rdi
    rax = v6242;

    // 0x140b944eb: mov r11, rdi
    r11 = v6108;

    // 0x140b944ee: add rax, rsi
    rax = t79;

    // 0x140b944f5: mov r10, r8
    r10 = v6122;

    // 0x140b94506: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3418;

    // 0x140b9450d: imul r8, rcx
    r8 = t80;

    // 0x140b9451d: or rdx, rbx
    rdx = v6022;

    // 0x140b94524: or rdx, r13
    rdx = v5591;

    // 0x140b94527: or rdx, r9
    rdx = t81;

    // 0x140b9452a: imul rdx, rcx
    rdx = t82;

    // 0x140b9453c: imul rdi, rdx
    rdi = t83;

    // 0x140b94540: add rdi, r8
    rdi = t84;

    // 0x140b94543: imul rcx, r9
    rcx = t85;

    // 0x140b94547: mov rsi, r14
    rsi = v6001;

    // 0x140b9454a: mov r9, r14
    r9 = v6001;

    // 0x140b9454d: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3390;

    // 0x140b94551: or r9, rbx
    r9 = v6365;

    // 0x140b94554: lea r8, [r14 + rbx]
    r8 = v6365;

    // 0x140b94558: mov rax, r8
    rax = v6374;

    // 0x140b9456b: and rax, r9
    rax = t86;

    // 0x140b94572: shr rbx, 0x22
    rbx = t87;

    // 0x140b94579: or r12d, ebx
    r12 = t88;

    // 0x140b9457f: adc esi, ebx
    rsi = t89;

    // 0x140b94587: sbb esi, r12d
    rsi = t90;

    // 0x140b94594: imul rdx, rax
    rdx = t91;

    // 0x140b94598: add rdx, rcx
    rdx = t92;

    // 0x140b9459b: add rdx, r8
    rdx = v6473;

    // 0x140b9459e: shl rsi, 0x22
    rsi = t93;

    // 0x140b945a2: add rdx, rsi
    rdx = t94;

    // 0x140b945a5: imul rdx, r11
    rdx = v6496;

    // 0x140b945a9: add rdx, rdi
    rdx = t95;

    // 0x140b945ac: mov rsi, r10
    rsi = v6275;

    // 0x140b945b6: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4250;

    // 0x140b945bd: mov rdi, rcx
    rdi = v6529;

    // 0x140b945c0: mov r10, qword ptr [rbp - 0x18]
    r10 = v4816;

    // 0x140b945e4: add rax, rcx
    rax = v6529;

    // 0x140b9460f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x140b94617: add rdi, rdx
    rdi = v6559;

    // 0x140b9461a: imul rdi, r15
    rdi = v6594;

    // 0x140b94621: lea r9, [rdx + rcx]
    r9 = v6559;

    // 0x140b9462e: mov rdi, r9
    rdi = v6616;

    // 0x140b94631: mov r14, qword ptr [rbp - 0x20]
    r14 = v5207;

    // 0x140b94639: add rax, rdi
    rax = v6644;

    // 0x140b9463c: sub rdx, rdi
    rdx = v6632;

    // 0x140b9463f: sub r9, rdi
    r9 = v6616;

    // 0x140b94642: mov rdi, r13
    rdi = v5591;

    // 0x140b94645: imul rdx, r13
    rdx = v6656;

    // 0x140b94649: add rax, rdx
    rax = v6674;

    // 0x140b9464f: mov rdx, r11
    rdx = v6254;

    // 0x140b94652: mov r13, r11
    r13 = v6254;

    // 0x140b94655: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5728;

    // 0x140b9465c: or rdx, rcx
    rdx = t96;

    // 0x140b94663: imul r9, rdx
    r9 = t97;

    // 0x140b94667: add r9, rax
    r9 = t98;

    // 0x140b94689: add rax, r9
    rax = v6747;

    // 0x140b9468c: imul rax, r15
    rax = v6749;

    // 0x140b946a8: sub r9, rbx
    r9 = v6772;

    // 0x140b946b8: mov r11, rdi
    r11 = v6672;

    // 0x140b946bb: imul r14, rdi
    r14 = v6804;

    // 0x140b946cf: mov r10, rcx
    r10 = v6698;

    // 0x140b946d2: imul r15, rcx
    r15 = t99;

    // 0x140b946d6: sub r9, r15
    r9 = t100;

    // 0x140b946e3: add rdx, r9
    rdx = t101;

    // 0x140b946f4: or r9, rcx
    r9 = v6698;

    // 0x140b946f7: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3457;

    // 0x140b946fe: xor r8, rcx
    r8 = t102;

    // 0x140b94701: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3470;

    // 0x140b94708: sub rdi, r8
    rdi = t103;

    // 0x140b9470b: imul rdi, r9
    rdi = t104;

    // 0x140b9470f: mov rax, qword ptr [rbp - 0x110]
    rax = v3496;

    // 0x140b94716: sub rax, r8
    rax = t105;

    // 0x140b94719: sub rax, rdi
    rax = t106;

    // 0x140b9471c: imul rax, r13
    rax = v6918;

    // 0x140b94720: imul rdx, r13
    rdx = v6852;

    // 0x140b94728: mov r12, r13
    r12 = v6696;

    // 0x140b9472b: or r12, r9
    r12 = t107;

    // 0x140b9472e: mov r9, qword ptr [rbp - 0x40]
    r9 = v2805;

    // 0x140b94732: mov r13, qword ptr [rbp - 0x120]
    r13 = v3444;

    // 0x140b94739: sub r13, r9
    r13 = v6956;

    // 0x140b9473c: imul r12, r13
    r12 = t108;

    // 0x140b94740: add r12, r9
    r12 = v6966;

    // 0x140b94743: mov rsi, qword ptr [rbp - 0x78]
    rsi = v2673;

    // 0x140b9474e: sub rcx, r9
    rcx = v6885;

    // 0x140b94751: mov r12, r9
    r12 = v6954;

    // 0x140b94754: mov r13, qword ptr [rbp - 0x30]
    r13 = v6305;

    // 0x140b9475c: lea r9, [rdi + r8]
    r9 = t109;

    // 0x140b94760: sub r8, r12
    r8 = v6887;

    // 0x140b94763: sub r8, r13
    r8 = v7009;

    // 0x140b94766: imul r8, r11
    r8 = v7017;

    // 0x140b9476a: add r12, r13
    r12 = v7003;

    // 0x140b9476d: sub rcx, r13
    rcx = v6991;

    // 0x140b94770: add r12, r8
    r12 = v7025;

    // 0x140b94773: sub rcx, r8
    rcx = t110;

    // 0x140b94776: imul rcx, qword ptr [rbp - 0x58]
    rcx = t111;

    // 0x140b9477b: add rcx, r12
    rcx = t112;

    // 0x140b9477e: mov r12, rsi
    r12 = v6978;

    // 0x140b94788: add rax, r9
    rax = t113;

    // 0x140b9479c: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3351;

    // 0x140b947bb: mov r13, qword ptr [rbp - 0x60]
    r13 = v2807;

    // 0x140b947d2: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4904;

    // 0x140b947f6: imul r8d, r10d
    r8 = t114;

    // 0x140b947fa: add r8d, r9d
    r8 = t115;

    // 0x140b94809: mov r8, r13
    r8 = v7150;

    // 0x140b9483b: imul r8d, r10d
    r8 = t116;

    // 0x140b9483f: add r8d, edi
    r8 = t117;

    // 0x140b94868: imul r9d, r10d
    r9 = t118;

    // 0x140b9486c: add ecx, r9d
    rcx = t119;

    // 0x140b94877: mov r9, qword ptr [rbp - 0x90]
    r9 = v2792;

    // 0x140b948a3: imul r8d, r10d
    r8 = t120;

    // 0x140b948a7: add r8d, ecx
    r8 = t121;

    // 0x140b948df: imul edi, r10d
    rdi = t122;

    // 0x140b948e3: add edi, r8d
    rdi = t123;

    // 0x140b948f9: imul edi, r10d
    rdi = t124;

    // 0x140b948fd: add edi, ecx
    rdi = t125;

    // 0x140b94914: add rcx, qword ptr [rbp - 0x48]
    rcx = t126;

    // 0x140b9492f: add rcx, r9
    rcx = v7404;

    // 0x140b94936: add rcx, rbx
    rcx = v7636;

    // 0x140b9493c: add rcx, r15
    rcx = t127;

    // 0x140b9493f: add rcx, qword ptr [rbp - 0x10]
    rcx = t128;

    // 0x140b9494d: add rax, rcx
    rax = t129;

    // 0x140b94950: add rax, qword ptr [rbp - 0x38]
    rax = t130;

    // 0x140b9495b: pop rbp
    rbp = v2057;

    // 0x1403a4b5b: mov rsp, r12
    rsp = v7073;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6114;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6256;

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
    r9 = v6508;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6722;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6970;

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
    rdi = v7065;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7086;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7726;

    // 0x14014ff7b: mov rax, rcx
    rax = v7720;

    // 0x14014ff88: mov r10, rsi
    r10 = v7854;

    // 0x14014ff8b: imul r10, r8
    r10 = t131;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7862;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t132;

    // 0x14014ff96: mov rcx, r10
    rcx = v7862;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t133;

    // 0x14014ff9d: shr rbx, cl
    rbx = t134;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7776;

    // 0x14014ffa3: xor rbx, r10
    rbx = t135;

    // 0x14014ffa6: imul rbx, r8
    rbx = t136;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t137;

    // 0x14014ffad: shl rax, 0x30
    rax = t138;

    // 0x14014ffb1: or rax, r9
    rax = t139;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t140;

    // 0x14014ffc9: neg rcx
    rcx = t141;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t142;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t143;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t144;

    // 0x14014fff8: imul rdx, rbx
    rdx = t145;

    // 0x140150003: sub r9, rdx
    r9 = t146;

    // 0x140150006: mov rdx, rax
    rdx = v7918;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t147;
    *(uint8_t*)0x7fff001fee4e = t148;
    *(uint8_t*)0x7fff001fee4d = t149;
    *(uint8_t*)0x7fff001fee4c = t150;
    *(uint8_t*)0x7fff001fee4b = t151;
    *(uint8_t*)0x7fff001fee4a = t152;
    *(uint8_t*)0x7fff001fee49 = t153;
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
    *(uint8_t*)0x7fff001fee77 = t154;
    *(uint8_t*)0x7fff001fee76 = t155;
    *(uint8_t*)0x7fff001fee75 = t156;
    *(uint8_t*)0x7fff001fee74 = t157;
    *(uint8_t*)0x7fff001fee73 = t158;
    *(uint8_t*)0x7fff001fee72 = t159;
    *(uint8_t*)0x7fff001fee71 = t160;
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
    *(uint8_t*)0x7fff001fee97 = t161;
    *(uint8_t*)0x7fff001fee96 = t162;
    *(uint8_t*)0x7fff001fee95 = t163;
    *(uint8_t*)0x7fff001fee94 = t164;
    *(uint8_t*)0x7fff001fee93 = t165;
    *(uint8_t*)0x7fff001fee92 = t166;
    *(uint8_t*)0x7fff001fee91 = t167;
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
    *(uint8_t*)0x7fff001feecf = t168;
    *(uint8_t*)0x7fff001feece = t169;
    *(uint8_t*)0x7fff001feecd = t170;
    *(uint8_t*)0x7fff001feecc = t171;
    *(uint8_t*)0x7fff001feecb = t172;
    *(uint8_t*)0x7fff001feeca = t173;
    *(uint8_t*)0x7fff001feec9 = t174;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t175;
    *(uint8_t*)0x7fff001fee26 = t176;
    *(uint8_t*)0x7fff001fee25 = t177;
    *(uint8_t*)0x7fff001fee24 = t178;
    *(uint8_t*)0x7fff001fee23 = t179;
    *(uint8_t*)0x7fff001fee22 = t180;
    *(uint8_t*)0x7fff001fee21 = t181;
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
    *(uint8_t*)0x7fff001fef2f = t182;
    *(uint8_t*)0x7fff001fef2e = t183;
    *(uint8_t*)0x7fff001fef2d = t184;
    *(uint8_t*)0x7fff001fef2c = t185;
    *(uint8_t*)0x7fff001fef2b = t186;
    *(uint8_t*)0x7fff001fef2a = t187;
    *(uint8_t*)0x7fff001fef29 = t188;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t189;
    *(uint8_t*)0x7fff001fef3e = t190;
    *(uint8_t*)0x7fff001fef3d = t191;
    *(uint8_t*)0x7fff001fef3c = t192;
    *(uint8_t*)0x7fff001fef3b = t193;
    *(uint8_t*)0x7fff001fef3a = t194;
    *(uint8_t*)0x7fff001fef39 = t195;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t196;
    *(uint8_t*)0x7fff001fef46 = t197;
    *(uint8_t*)0x7fff001fef45 = t198;
    *(uint8_t*)0x7fff001fef44 = t199;
    *(uint8_t*)0x7fff001fef43 = t200;
    *(uint8_t*)0x7fff001fef42 = t201;
    *(uint8_t*)0x7fff001fef41 = t202;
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
    *(uint8_t*)0x7fff001fef67 = t203;
    *(uint8_t*)0x7fff001fef66 = t204;
    *(uint8_t*)0x7fff001fef65 = t205;
    *(uint8_t*)0x7fff001fef64 = t206;
    *(uint8_t*)0x7fff001fef63 = t207;
    *(uint8_t*)0x7fff001fef62 = t208;
    *(uint8_t*)0x7fff001fef61 = t209;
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
    *(uint8_t*)0x7fff001fef97 = t210;
    *(uint8_t*)0x7fff001fef96 = t211;
    *(uint8_t*)0x7fff001fef95 = t212;
    *(uint8_t*)0x7fff001fef94 = t213;
    *(uint8_t*)0x7fff001fef93 = t214;
    *(uint8_t*)0x7fff001fef92 = t215;
    *(uint8_t*)0x7fff001fef91 = t216;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t217;
    *(uint8_t*)0x7fff001fef9e = t218;
    *(uint8_t*)0x7fff001fef9d = t219;
    *(uint8_t*)0x7fff001fef9c = t220;
    *(uint8_t*)0x7fff001fef9b = t221;
    *(uint8_t*)0x7fff001fef9a = t222;
    *(uint8_t*)0x7fff001fef99 = t223;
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
    *(uint8_t*)0x7fff001fefb7 = t224;
    *(uint8_t*)0x7fff001fefb6 = t225;
    *(uint8_t*)0x7fff001fefb5 = t226;
    *(uint8_t*)0x7fff001fefb4 = t227;
    *(uint8_t*)0x7fff001fefb3 = t228;
    *(uint8_t*)0x7fff001fefb2 = t229;
    *(uint8_t*)0x7fff001fefb1 = t230;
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

    // 0x1403afabf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a24fbd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a24fce: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140b93a04: push rbp
    *(uint8_t*)0x7fff001fee37 = t203;
    *(uint8_t*)0x7fff001fee36 = t204;
    *(uint8_t*)0x7fff001fee35 = t205;
    *(uint8_t*)0x7fff001fee34 = t206;
    *(uint8_t*)0x7fff001fee33 = t207;
    *(uint8_t*)0x7fff001fee32 = t208;
    *(uint8_t*)0x7fff001fee31 = t209;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b93a17: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x140b93a38: cmp r11, rax
    *(bytes<0>*)<sym> = 0x685b00898ca6e3f;

    // 0x140b93a3b: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140b93a4b: cmp r11, rax
    *(bytes<0>*)<sym> = 0x685b00898ca6e40;

    // 0x140b93b15: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0xd7;
    *(uint8_t*)0x7fff001fed66 = 0xae;
    *(uint8_t*)0x7fff001fed65 = 0x19;
    *(uint8_t*)0x7fff001fed64 = 0x37;
    *(uint8_t*)0x7fff001fed63 = 0x49;
    *(uint8_t*)0x7fff001fed62 = 0x9c;
    *(uint8_t*)0x7fff001fed61 = 0x38;
    *(uint64_t*)0x7fff001fed60 = v2979;

    // 0x140b93b74: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93ba6: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t231;
    *(uint8_t*)0x7fff001fed4e = t232;
    *(uint8_t*)0x7fff001fed4d = t233;
    *(uint8_t*)0x7fff001fed4c = t234;
    *(uint8_t*)0x7fff001fed4b = t235;
    *(uint8_t*)0x7fff001fed4a = t236;
    *(uint8_t*)0x7fff001fed49 = t237;
    *(uint64_t*)0x7fff001fed48 = v3213;

    // 0x140b93bad: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3184;

    // 0x140b93bdc: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t238;
    *(uint8_t*)0x7fff001fed3e = t239;
    *(uint8_t*)0x7fff001fed3d = t240;
    *(uint8_t*)0x7fff001fed3c = t241;
    *(uint8_t*)0x7fff001fed3b = t242;
    *(uint8_t*)0x7fff001fed3a = t243;
    *(uint8_t*)0x7fff001fed39 = t244;
    *(uint64_t*)0x7fff001fed38 = v3273;

    // 0x140b93be7: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2842;

    // 0x140b93c02: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x41e389f037ca48db;

    // 0x140b93c13: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x41e389f037ca48dc;

    // 0x140b93c16: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x96;
    *(uint8_t*)0x7fff001fedd6 = 0xb4;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0x1e;
    *(uint8_t*)0x7fff001fedd3 = 0x64;
    *(uint8_t*)0x7fff001fedd2 = 0xb9;
    *(uint8_t*)0x7fff001fedd1 = 0x51;
    *(uint64_t*)0x7fff001fedd0 = v2807;

    // 0x140b93c1e: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x4;
    *(uint8_t*)0x7fff001fedae = 0xde;
    *(uint8_t*)0x7fff001fedad = 0xc5;
    *(uint8_t*)0x7fff001fedac = 0xb6;
    *(uint8_t*)0x7fff001fedab = 0x4c;
    *(uint8_t*)0x7fff001fedaa = 0x94;
    *(uint8_t*)0x7fff001feda9 = 0x4b;
    *(uint64_t*)0x7fff001feda8 = v3351;

    // 0x140b93c2a: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t245;
    *(uint8_t*)0x7fff001fed6e = t246;
    *(uint8_t*)0x7fff001fed6d = t247;
    *(uint8_t*)0x7fff001fed6c = t248;
    *(uint8_t*)0x7fff001fed6b = t249;
    *(uint8_t*)0x7fff001fed6a = t250;
    *(uint8_t*)0x7fff001fed69 = t251;
    *(uint64_t*)0x7fff001fed68 = v3364;

    // 0x140b93c36: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3377;

    // 0x140b93c3f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t252;
    *(uint8_t*)0x7fff001fedde = t253;
    *(uint8_t*)0x7fff001feddd = t254;
    *(uint8_t*)0x7fff001feddc = t255;
    *(uint8_t*)0x7fff001feddb = t256;
    *(uint8_t*)0x7fff001fedda = t257;
    *(uint8_t*)0x7fff001fedd9 = t258;
    *(uint64_t*)0x7fff001fedd8 = v3390;

    // 0x140b93c4b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t259;
    *(uint8_t*)0x7fff001fedee = t260;
    *(uint8_t*)0x7fff001feded = t261;
    *(uint8_t*)0x7fff001fedec = t262;
    *(uint8_t*)0x7fff001fedeb = t263;
    *(uint8_t*)0x7fff001fedea = t264;
    *(uint8_t*)0x7fff001fede9 = t265;
    *(uint64_t*)0x7fff001fede8 = v3403;

    // 0x140b93c5f: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t266;
    *(uint8_t*)0x7fff001fed46 = t267;
    *(uint8_t*)0x7fff001fed45 = t268;
    *(uint8_t*)0x7fff001fed44 = t269;
    *(uint8_t*)0x7fff001fed43 = t270;
    *(uint8_t*)0x7fff001fed42 = t271;
    *(uint8_t*)0x7fff001fed41 = t272;
    *(uint64_t*)0x7fff001fed40 = v3418;

    // 0x140b93c6e: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t273;
    *(uint8_t*)0x7fff001fed76 = t274;
    *(uint8_t*)0x7fff001fed75 = t275;
    *(uint8_t*)0x7fff001fed74 = t276;
    *(uint8_t*)0x7fff001fed73 = t277;
    *(uint8_t*)0x7fff001fed72 = t278;
    *(uint8_t*)0x7fff001fed71 = t279;
    *(uint64_t*)0x7fff001fed70 = v3431;

    // 0x140b93c7d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t280;
    *(uint8_t*)0x7fff001fed16 = t281;
    *(uint8_t*)0x7fff001fed15 = t282;
    *(uint8_t*)0x7fff001fed14 = t283;
    *(uint8_t*)0x7fff001fed13 = t284;
    *(uint8_t*)0x7fff001fed12 = t285;
    *(uint8_t*)0x7fff001fed11 = t286;
    *(uint64_t*)0x7fff001fed10 = v3444;

    // 0x140b93c8c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t287;
    *(uint8_t*)0x7fff001fed1e = t288;
    *(uint8_t*)0x7fff001fed1d = t289;
    *(uint8_t*)0x7fff001fed1c = t290;
    *(uint8_t*)0x7fff001fed1b = t291;
    *(uint8_t*)0x7fff001fed1a = t292;
    *(uint8_t*)0x7fff001fed19 = t293;
    *(uint64_t*)0x7fff001fed18 = v3457;

    // 0x140b93c9b: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t294;
    *(uint8_t*)0x7fff001fed2e = t295;
    *(uint8_t*)0x7fff001fed2d = t296;
    *(uint8_t*)0x7fff001fed2c = t297;
    *(uint8_t*)0x7fff001fed2b = t298;
    *(uint8_t*)0x7fff001fed2a = t299;
    *(uint8_t*)0x7fff001fed29 = t300;
    *(uint64_t*)0x7fff001fed28 = v3470;

    // 0x140b93ca6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3483;

    // 0x140b93cb1: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3496;

    // 0x140b93cc0: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3511;

    // 0x140b93d08: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3609;

    // 0x140b93d14: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140b93d45: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3690;

    // 0x140b93d5f: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3725;

    // 0x140b93d80: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x140b93da5: cmp edi, 0xec4445
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93db1: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93dd7: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93ddf: test edx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93e2c: cmp qword ptr [rbp - 0x18], rax
    *(bytes<0>*)<sym> = v3690;

    // 0x140b93e33: cmp r8, rax
    *(bytes<0>*)<sym> = v3743;

    // 0x140b93e55: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93e62: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b93ed3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x3f;
    *(uint8_t*)0x7fff001fed7e = 0x2f;
    *(uint8_t*)0x7fff001fed7d = 0x58;
    *(uint8_t*)0x7fff001fed7c = 0x63;
    *(uint8_t*)0x7fff001fed7b = 0x3f;
    *(uint8_t*)0x7fff001fed7a = 0xec;
    *(uint8_t*)0x7fff001fed79 = 0x44;
    *(uint64_t*)0x7fff001fed78 = v4250;

    // 0x140b93f79: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x68;
    *(uint8_t*)0x7fff001fed36 = 0xfa;
    *(uint8_t*)0x7fff001fed35 = 0x63;
    *(uint8_t*)0x7fff001fed34 = 0x52;
    *(uint8_t*)0x7fff001fed33 = 0x85;
    *(uint8_t*)0x7fff001fed32 = 0x2a;
    *(uint8_t*)0x7fff001fed31 = 0x12;
    *(uint64_t*)0x7fff001fed30 = v4508;

    // 0x140b93fa2: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4559;

    // 0x140b93fea: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4646;

    // 0x140b94037: cmp r9, rax
    *(bytes<0>*)<sym> = 0x1625484eaf6e8515;

    // 0x140b9403d: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4757;

    // 0x140b94076: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v4816;

    // 0x140b940bb: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4904;

    // 0x140b940df: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xd5cf7c2abd59ad69;

    // 0x140b940e5: mov dword ptr [rbp - 0x68], edx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc8 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x140b94123: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xed2fdd7a2a5c93dc;

    // 0x140b9412a: mov dword ptr [rbp - 0x6c], edi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint32_t*)0x7fff001fedc4 = 0x0;

    // 0x140b94160: mov qword ptr [rcx + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4500;

    // 0x140b94178: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x4476359c6169776c;

    // 0x140b94183: mov dword ptr [rbp - 0x64], ecx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140b941bb: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5207;

    // 0x140b941c9: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x23;
    *(uint8_t*)0x7fff001fed56 = 0x40;
    *(uint8_t*)0x7fff001fed55 = 0xef;
    *(uint8_t*)0x7fff001fed54 = 0xa7;
    *(uint8_t*)0x7fff001fed53 = 0x59;
    *(uint8_t*)0x7fff001fed52 = 0x1b;
    *(uint8_t*)0x7fff001fed51 = 0x22;
    *(uint64_t*)0x7fff001fed50 = v5236;

    // 0x140b94337: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v5664;

    // 0x140b94357: and r14d, ecx
    *(bytes<0>*)<sym> = t308;

    // 0x140b943db: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t309;
    *(uint8_t*)0x7fff001fedfe = t310;
    *(uint8_t*)0x7fff001fedfd = t311;
    *(uint8_t*)0x7fff001fedfc = t312;
    *(uint8_t*)0x7fff001fedfb = t313;
    *(uint8_t*)0x7fff001fedfa = t314;
    *(uint8_t*)0x7fff001fedf9 = t315;
    *(uint64_t*)0x7fff001fedf8 = v5889;

    // 0x140b94479: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t316;
    *(uint8_t*)0x7fff001fee46 = t317;
    *(uint8_t*)0x7fff001fee45 = t318;
    *(uint8_t*)0x7fff001fee44 = t319;
    *(uint8_t*)0x7fff001fee43 = t320;
    *(uint8_t*)0x7fff001fee42 = t321;
    *(uint8_t*)0x7fff001fee41 = t322;
    *(uint64_t*)0x7fff001fee40 = v5897;

    // 0x140b9447c: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t323;
    *(uint8_t*)0x7fff001fee4e = t324;
    *(uint8_t*)0x7fff001fee4d = t325;
    *(uint8_t*)0x7fff001fee4c = t326;
    *(uint8_t*)0x7fff001fee4b = t327;
    *(uint8_t*)0x7fff001fee4a = t328;
    *(uint8_t*)0x7fff001fee49 = t329;
    *(uint64_t*)0x7fff001fee48 = v6114;

    // 0x140b944ba: mov qword ptr [rbp - 0x98], r10
    *(uint8_t*)0x7fff001fed9f = t330;
    *(uint8_t*)0x7fff001fed9e = t331;
    *(uint8_t*)0x7fff001fed9d = t332;
    *(uint8_t*)0x7fff001fed9c = t333;
    *(uint8_t*)0x7fff001fed9b = t334;
    *(uint8_t*)0x7fff001fed9a = t335;
    *(uint8_t*)0x7fff001fed99 = t336;
    *(uint64_t*)0x7fff001fed98 = v5728;

    // 0x140b944f1: mov qword ptr [r8 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
    *(uint64_t*)0x7fff001fee70 = v6256;

    // 0x140b94520: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6305;

    // 0x140b94579: or r12d, ebx
    *(bytes<0>*)<sym> = t344;

    // 0x140b9457c: cmp rax, r14
    *(bytes<0>*)<sym> = v6395;

    // 0x140b9457f: adc esi, ebx
    *(bytes<0>*)<sym> = t345;

    // 0x140b94584: cmp rax, r8
    *(bytes<0>*)<sym> = v6395;

    // 0x140b94587: sbb esi, r12d
    *(bytes<0>*)<sym> = t346;

    // 0x140b945af: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t347;
    *(uint8_t*)0x7fff001fef2e = t348;
    *(uint8_t*)0x7fff001fef2d = t349;
    *(uint8_t*)0x7fff001fef2c = t350;
    *(uint8_t*)0x7fff001fef2b = t351;
    *(uint8_t*)0x7fff001fef2a = t352;
    *(uint8_t*)0x7fff001fef29 = t353;
    *(uint64_t*)0x7fff001fef28 = v6508;

    // 0x140b9465f: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t354;
    *(uint8_t*)0x7fff001fedde = t355;
    *(uint8_t*)0x7fff001feddd = t356;
    *(uint8_t*)0x7fff001feddc = t357;
    *(uint8_t*)0x7fff001feddb = t358;
    *(uint8_t*)0x7fff001fedda = t359;
    *(uint8_t*)0x7fff001fedd9 = t360;
    *(uint64_t*)0x7fff001fedd8 = v6700;

    // 0x140b9466a: mov qword ptr [rsi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t361;
    *(uint8_t*)0x7fff001fef36 = t362;
    *(uint8_t*)0x7fff001fef35 = t363;
    *(uint8_t*)0x7fff001fef34 = t364;
    *(uint8_t*)0x7fff001fef33 = t365;
    *(uint8_t*)0x7fff001fef32 = t366;
    *(uint8_t*)0x7fff001fef31 = t367;
    *(uint64_t*)0x7fff001fef30 = v6722;

    // 0x140b94690: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x22;
    *(uint8_t*)0x7fff001fede6 = 0xe7;
    *(uint8_t*)0x7fff001fede5 = 0xfd;
    *(uint8_t*)0x7fff001fede4 = 0x62;
    *(uint8_t*)0x7fff001fede3 = 0x2c;
    *(uint8_t*)0x7fff001fede2 = 0xf5;
    *(uint8_t*)0x7fff001fede1 = 0x6a;
    *(uint64_t*)0x7fff001fede0 = v6757;

    // 0x140b94724: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t368;
    *(uint8_t*)0x7fff001fee26 = t369;
    *(uint8_t*)0x7fff001fee25 = t370;
    *(uint8_t*)0x7fff001fee24 = t371;
    *(uint8_t*)0x7fff001fee23 = t372;
    *(uint8_t*)0x7fff001fee22 = t373;
    *(uint8_t*)0x7fff001fee21 = t374;
    *(uint64_t*)0x7fff001fee20 = v6930;

    // 0x140b94747: mov qword ptr [rsi + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
    *(uint64_t*)0x7fff001fef40 = v6970;

    // 0x140b94781: mov qword ptr [rsi + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t382;
    *(uint8_t*)0x7fff001fef9e = t383;
    *(uint8_t*)0x7fff001fef9d = t384;
    *(uint8_t*)0x7fff001fef9c = t385;
    *(uint8_t*)0x7fff001fef9b = t386;
    *(uint8_t*)0x7fff001fef9a = t387;
    *(uint8_t*)0x7fff001fef99 = t388;
    *(uint64_t*)0x7fff001fef98 = v7065;

    // 0x140b9478b: mov qword ptr [rsi + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t389;
    *(uint8_t*)0x7fff001fefb6 = t390;
    *(uint8_t*)0x7fff001fefb5 = t391;
    *(uint8_t*)0x7fff001fefb4 = t392;
    *(uint8_t*)0x7fff001fefb3 = t393;
    *(uint8_t*)0x7fff001fefb2 = t394;
    *(uint8_t*)0x7fff001fefb1 = t395;
    *(uint64_t*)0x7fff001fefb0 = v7086;

    // 0x140b947f6: imul r8d, r10d
    *(bytes<0>*)<sym> = t396;

    // 0x140b947fa: add r8d, r9d
    *(bytes<0>*)<sym> = t397;

    // 0x140b947fd: mov dword ptr [r12 + 0x198], r8d
    *(uint8_t*)0x7fff001fefdb = t398;
    *(uint8_t*)0x7fff001fefda = t399;
    *(uint8_t*)0x7fff001fefd9 = t400;
    *(uint32_t*)0x7fff001fefd8 = v7222;

    // 0x140b9483b: imul r8d, r10d
    *(bytes<0>*)<sym> = t401;

    // 0x140b9483f: add r8d, edi
    *(bytes<0>*)<sym> = t402;

    // 0x140b94842: mov dword ptr [r12 + 0x19c], r8d
    *(uint8_t*)0x7fff001fefdf = t403;
    *(uint8_t*)0x7fff001fefde = t404;
    *(uint8_t*)0x7fff001fefdd = t405;
    *(uint8_t*)0x7fff001fefdc = t406;
    *(uint32_t*)0x7fff001fefdc = v7319;

    // 0x140b94868: imul r9d, r10d
    *(bytes<0>*)<sym> = t407;

    // 0x140b9486c: add ecx, r9d
    *(bytes<0>*)<sym> = t408;

    // 0x140b9486f: mov dword ptr [r12 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = t409;
    *(uint8_t*)0x7fff001fefe2 = t410;
    *(uint8_t*)0x7fff001fefe1 = t411;
    *(uint32_t*)0x7fff001fefe0 = v7388;

    // 0x140b948a3: imul r8d, r10d
    *(bytes<0>*)<sym> = t412;

    // 0x140b948a7: add r8d, ecx
    *(bytes<0>*)<sym> = t413;

    // 0x140b948aa: mov dword ptr [r12 + 0x1a4], r8d
    *(uint8_t*)0x7fff001fefe7 = t414;
    *(uint8_t*)0x7fff001fefe6 = t415;
    *(uint8_t*)0x7fff001fefe5 = t416;
    *(uint8_t*)0x7fff001fefe4 = t417;
    *(uint32_t*)0x7fff001fefe4 = v7461;

    // 0x140b948df: imul edi, r10d
    *(bytes<0>*)<sym> = t418;

    // 0x140b948e3: add edi, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x140b948e6: mov dword ptr [r12 + 0x1a8], edi
    *(uint8_t*)0x7fff001fefeb = t420;
    *(uint8_t*)0x7fff001fefea = t421;
    *(uint8_t*)0x7fff001fefe9 = t422;
    *(uint32_t*)0x7fff001fefe8 = v7539;

    // 0x140b948f9: imul edi, r10d
    *(bytes<0>*)<sym> = t423;

    // 0x140b948fd: add edi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x140b948ff: mov dword ptr [r12 + 0x1ac], edi
    *(uint8_t*)0x7fff001fefef = t425;
    *(uint8_t*)0x7fff001fefee = t426;
    *(uint8_t*)0x7fff001fefed = t427;
    *(uint8_t*)0x7fff001fefec = t428;
    *(uint32_t*)0x7fff001fefec = v7577;

    // 0x140b94918: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t429;
    *(uint8_t*)0x7fff001feff6 = t430;
    *(uint8_t*)0x7fff001feff5 = t431;
    *(uint8_t*)0x7fff001feff4 = t432;
    *(uint8_t*)0x7fff001feff3 = t433;
    *(uint8_t*)0x7fff001feff2 = t434;
    *(uint8_t*)0x7fff001feff1 = t435;
    *(uint64_t*)0x7fff001feff0 = v7603;

    // 0x1403a4b5e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x4b;
    *(uint64_t*)0x7fff001fee38 = 0x1403a4b63;

    // 0x1403a4b6b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x4b;
    *(uint64_t*)0x7fff001feff8 = 0x1403a4b6f;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t436;
    *(uint8_t*)0x7fff001feff6 = t437;
    *(uint8_t*)0x7fff001feff5 = t438;
    *(uint8_t*)0x7fff001feff4 = t439;
    *(uint8_t*)0x7fff001feff3 = t440;
    *(uint8_t*)0x7fff001feff2 = t441;
    *(uint8_t*)0x7fff001feff1 = t442;
    *(uint64_t*)0x7fff001feff0 = v7732;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t443;
    *(uint8_t*)0x7fff001fefee = t444;
    *(uint8_t*)0x7fff001fefed = t445;
    *(uint8_t*)0x7fff001fefec = t446;
    *(uint8_t*)0x7fff001fefeb = t447;
    *(uint8_t*)0x7fff001fefea = t448;
    *(uint8_t*)0x7fff001fefe9 = t449;
    *(uint64_t*)0x7fff001fefe8 = v7740;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t450;
    *(uint8_t*)0x7fff001fefe6 = t451;
    *(uint8_t*)0x7fff001fefe5 = t452;
    *(uint8_t*)0x7fff001fefe4 = t453;
    *(uint8_t*)0x7fff001fefe3 = t454;
    *(uint8_t*)0x7fff001fefe2 = t455;
    *(uint8_t*)0x7fff001fefe1 = t456;
    *(uint64_t*)0x7fff001fefe0 = v7772;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t457;
    *(uint8_t*)0x7fff001fefde = t458;
    *(uint8_t*)0x7fff001fefdd = t459;
    *(uint8_t*)0x7fff001fefdc = t460;
    *(uint8_t*)0x7fff001fefdb = t461;
    *(uint8_t*)0x7fff001fefda = t462;
    *(uint8_t*)0x7fff001fefd9 = t463;
    *(uint64_t*)0x7fff001fefd8 = v7770;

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
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;
```
