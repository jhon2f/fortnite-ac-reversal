# Devirtualized pseudocode — chain driver_1403e7445

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e7445` |
| seed | `0xd037784e5af43c4c` |
| insns_emulated | `3758` |
| expected_insns | `1160` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb49432f69b004d97` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1085 |
| raw mem_writes | 6435 |
| stmts after lifting | 2532 |
| constant-only writes before fold | 1329 |
| constant-only writes after fold  | 1329 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 730 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.96 |

## Final register state (meta.final_regs)

```
   rax = 0xb49432f69b0039c7
   rcx = 0x2
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb49432f69b004d99
```

## CSE common sub-expressions

```
    t1 = (v3886 - v3884)
    t2 = (v3888 - v3877)
    t3 = (v3904 + v3896)
    t4 = zext<?>(v5017)
    t5 = zext<?>(v5026)
    t6 = (v5342 * v5344)
    t7 = (v5352 ^ v5350)
    t8 = (v5356 * v5350)
    t9 = (v5367 >> 0x3c)
   t10 = (v5376 >> 0x20)
   t11 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
   t12 = (v5385 ^ v5363)
   t13 = (v5404 * v5350)
   t14 = (v5415 ^ v5417)
   t15 = (v5419 * v5417)
   t16 = (v5430 >> 0x3c)
   t17 = (v5439 >> 0x20)
   t18 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
   t19 = (v5448 ^ v5426)
   t20 = (v5455 * v5417)
   t21 = (v5462 ^ v5411)
   t22 = (v5473 ^ v5477)
   t23 = (v5479 * v5477)
   t24 = (v5490 >> 0x3c)
   t25 = (v5499 >> 0x20)
   t26 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t27 = (v5515 + v5466)
   t28 = (v5508 ^ v5486)
   t29 = (v5525 * v5477)
   t30 = (v5532 ^ v5411)
   t31 = (v5543 ^ v5556)
   t32 = (v5558 * v5556)
   t33 = (v5569 >> 0x3c)
   t34 = (v5578 >> 0x20)
   t35 = (v5580 >> (zext<64>(extract<7:0>(v5571)) & 0x3f))
   t36 = (v5594 ^ v5536)
   t37 = (v5587 ^ v5565)
   t38 = (v5603 * v5556)
   t39 = (v5610 ^ v5411)
   t40 = (v5621 ^ v5614)
   t41 = (v5623 | v5596)
   t42 = concat(0x0, ((v5642 == 1) ? 0x1 : 0x0))
   t43 = (v5650 ^ v5652)
   t44 = (v5654 * v5652)
   t45 = (v5665 >> 0x3c)
   t46 = (v5674 >> 0x20)
   t47 = (v5676 >> (zext<64>(extract<7:0>(v5667)) & 0x3f))
   t48 = (v5683 ^ v5661)
   t49 = (v5716 * v5652)
   t50 = (v5723 ^ v5411)
   t51 = concat(0x0, ((v5749 == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v5753)
   t53 = (v5754 * v5517)
   t54 = (v5769 ^ v5765)
   t55 = (v5771 * v5765)
   t56 = (v5782 >> 0x3c)
   t57 = (v5791 >> 0x20)
   t58 = (v5793 >> (zext<64>(extract<7:0>(v5784)) & 0x3f))
   t59 = (v5800 ^ v5778)
   t60 = (v5816 ^ v5814)
   t61 = (v5818 * v5814)
   t62 = (v5829 >> 0x3c)
   t63 = (v5838 >> 0x20)
   t64 = (v5840 >> (zext<64>(extract<7:0>(v5831)) & 0x3f))
   t65 = (v5807 * v5765)
   t66 = (v5847 ^ v5825)
   t67 = (v5858 * v5814)
   t68 = (v5854 ^ v5865)
   t69 = (v5878 ^ v5876)
   t70 = (v5880 * v5876)
   t71 = (v5891 >> 0x3c)
   t72 = (v5900 >> 0x20)
   t73 = (v5902 >> (zext<64>(extract<7:0>(v5893)) & 0x3f))
   t74 = (v5916 ^ v5869)
   t75 = (v5909 ^ v5887)
   t76 = (v5925 * v5876)
   t77 = (v5932 ^ v5865)
   t78 = (v5943 ^ v5936)
   t79 = (v5945 | v5918)
   t80 = (v5961 ^ v5959)
   t81 = (v5965 * v5959)
   t82 = (v5976 >> 0x3c)
   t83 = (v5985 >> 0x20)
   t84 = (v5987 >> (zext<64>(extract<7:0>(v5978)) & 0x3f))
   t85 = (v5994 ^ v5972)
   t86 = (v6001 * v5959)
   t87 = (v6008 ^ v5865)
   t88 = (v6019 ^ v6012)
   t89 = (v6052 - v5761)
   t90 = (v6054 + 0x104aff)
   t91 = (v6021 | v5952)
   t92 = concat(0x0, ((v6079 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6085)
   t94 = (v6108 ^ v6106)
   t95 = (v6110 * v6106)
   t96 = (v6121 >> 0x3c)
   t97 = (v6130 >> 0x20)
   t98 = (v6132 >> (zext<64>(extract<7:0>(v6123)) & 0x3f))
   t99 = (v6139 ^ v6117)
  t100 = (v6146 * v6106)
  t101 = (v6153 ^ v5865)
  t102 = (v6164 + v5761)
  t103 = (v5761 + v6070)
  t104 = (v6157 - v6185)
  t105 = (v6201 + v6193)
  t106 = (v6215 ^ v6211)
  t107 = (v6217 * v6211)
  t108 = (v6228 >> 0x3c)
  t109 = (v6237 >> 0x20)
  t110 = (v6239 >> (zext<64>(extract<7:0>(v6230)) & 0x3f))
  t111 = (v5344 ^ v6253)
  t112 = (v6255 * v6253)
  t113 = (v6266 >> 0x3c)
  t114 = (v6275 >> 0x20)
  t115 = (v6277 >> (zext<64>(extract<7:0>(v6268)) & 0x3f))
  t116 = (v6246 ^ v6224)
  t117 = (v6291 * v6211)
  t118 = (v6284 ^ v6262)
  t119 = (v6302 * v6253)
  t120 = (v6309 ^ v6298)
  t121 = (v6320 ^ v6313)
  t122 = (v6331 ^ v6329)
  t123 = (v6333 * v6329)
  t124 = (v6344 >> 0x3c)
  t125 = (v6353 >> 0x20)
  t126 = (v6355 >> (zext<64>(extract<7:0>(v6346)) & 0x3f))
  t127 = (v6362 ^ v6340)
  t128 = (v6369 * v6329)
  t129 = (v6376 ^ v6298)
  t130 = (v6387 ^ v6380)
  t131 = (v6203 * v6093)
  t132 = (v6185 + v6396)
  t133 = (v6430 - v6422)
  t134 = (v6389 | v6322)
  t135 = concat(0x965e73, ((v6462 == 1) ? 0x1 : 0x0))
  t136 = concat(0x965e73, (((v6462 == 1) ? 0x1 : 0x0) & 0x1))
  t137 = (v6475 ^ v6473)
  t138 = (v6477 * v6473)
  t139 = (v6488 >> 0x3c)
  t140 = (v6497 >> 0x20)
  t141 = (v6499 >> (zext<64>(extract<7:0>(v6490)) & 0x3f))
  t142 = (v6506 ^ v6484)
  t143 = (v6513 * v6473)
  t144 = (v6520 ^ v6298)
  t145 = concat(0x0, ((v6539 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6546)
  t147 = zext<?>(v6549)
  t148 = (v6572 ^ v6570)
  t149 = (v6574 * v6570)
  t150 = (v6585 >> 0x3c)
  t151 = (v6594 >> 0x20)
  t152 = (v6596 >> (zext<64>(extract<7:0>(v6587)) & 0x3f))
  t153 = (v6603 ^ v6581)
  t154 = (v6610 * v6570)
  t155 = (v6617 ^ v6298)
  t156 = (v6639 - v6422)
  t157 = (v6641 - v6453)
  t158 = (v6657 + v6649)
  t159 = (v6659 * v6557)
  t160 = (v6709 + v6453)
  t161 = (v6726 - v6422)
  t162 = (v6728 - v6713)
  t163 = (v7081 - v6422)
  t164 = (v7088 - v6453)
  t165 = (v7096 - v6709)
  t166 = (v7120 + v7112)
  t167 = (v6070 + v6166)
  t168 = (v7130 + v6396)
  t169 = (v7138 + v6713)
  t170 = (v7162 + v7154)
  t171 = (v7324 - v7326)
  t172 = (v7362 * v7355)
  t173 = (v7336 - v7364)
  t174 = (v7376 + v7368)
  t175 = (v7388 + v7364)
  t176 = (v7328 - v7392)
  t177 = (v7400 * v7408)
  t178 = (v7410 + v7392)
  t179 = (v7432 - v4140)
  t180 = (v7442 + v7434)
  t181 = zext<?>(v7452)
  t182 = (v7468 * v7466)
  t183 = (v7470 + v2996)
  t184 = (v7424 + v7474)
  t185 = (v7355 * v7444)
  t186 = (v7444 - v7518)
  t187 = (v7518 + v7575)
  t188 = (v7575 - v7453)
  t189 = (v7611 * v7353)
  t190 = (v7605 - v7619)
  t191 = (v7642 + v7634)
  t192 = (v7634 - v7652)
  t193 = (v7675 + v7667)
  t194 = (v7677 * v7408)
  t195 = (v7667 - v7687)
  t196 = (v7710 + v7702)
  t197 = (v7745 + v7737)
  t198 = (v7781 + v2792)
  t199 = (v7783 - v7791)
  t200 = (v7801 + v7793)
  t201 = (v7803 * v7685)
  t202 = (v7811 + v7791)
  t203 = (v7414 + v7791)
  t204 = -(v7414)
  t205 = (v7882 * v7884)
  t206 = (v7890 * v7884)
  t207 = (v7886 + v7492)
  t208 = (v7897 - v7492)
  t209 = (v7474 - v7492)
  t210 = (v7925 * v7927)
  t211 = (v7933 + v7917)
  t212 = (v7935 - v7929)
  t213 = (v7953 + v7951)
  t214 = (v7929 + v7965)
  t215 = (v7901 + v7969)
  t216 = (v7909 - v7969)
  t217 = (v7987 + v7917)
  t218 = (v7989 - v7929)
  t219 = (v7997 - v7965)
  t220 = (v7979 * v7685)
  t221 = (v7971 + v8013)
  t222 = (v8005 - v8013)
  t223 = (v8033 + v8025)
  t224 = (v7500 | v7927)
  t225 = (v8080 | v7685)
  t226 = (v8072 * v8096)
  t227 = (v8103 + v8070)
  t228 = (v8126 - v8128)
  t229 = (v8130 * v8096)
  t230 = (v8138 + v8128)
  t231 = (v8161 - v8163)
  t232 = (v8165 * v8096)
  t233 = (v8173 + v8163)
  t234 = (v8198 - v8200)
  t235 = (v8202 + v8210)
  t236 = (v8220 * v8212)
  t237 = (v8200 + v8222)
  t238 = (v8236 - v8226)
  t239 = (v8238 + v8210)
  t240 = (v8212 - v8254)
  t241 = (v8260 - v8222)
  t242 = (v8268 * v8094)
  t243 = (v8280 - v8226)
  t244 = (v8282 - v8254)
  t245 = (v8290 - v8276)
  t246 = (v8308 + v8306)
  t247 = (v8254 + v8226)
  t248 = (v8318 + v8276)
  t249 = (v8334 + v8326)
  t250 = (v7593 + v7453)
  t251 = -(v8367)
  t252 = (v8385 * v8377)
  t253 = (v8367 + v8387)
  t254 = (v8399 - v8391)
  t255 = (v8387 + v8409)
  t256 = (v8377 - v8413)
  t257 = (v8421 * v8094)
  t258 = (v8433 - v8391)
  t259 = (v8435 - v8429)
  t260 = (v8443 - v8409)
  t261 = (v8461 + v8459)
  t262 = (v8409 + v8391)
  t263 = (v8471 + v8429)
  t264 = (v8510 - v8512)
  t265 = (v8514 * v8096)
  t266 = (v8522 + v8512)
  t267 = (v8234 - v8545)
  t268 = (v8547 * v8096)
  t269 = (v8555 + v8545)
  t270 = (v8578 - v8580)
  t271 = (v8582 * v8096)
  t272 = (v8590 + v8580)
  t273 = (v4494 - v7518)
  t274 = (v8619 - v8615)
  t275 = (v8621 * v8094)
  t276 = (v4182 - v7518)
  t277 = (v8633 - v8615)
  t278 = (v8635 - v8629)
  t279 = (v7577 + v8615)
  t280 = (v8655 + v8629)
  t281 = (v8728 + v6166)
  t282 = (v8755 + v7619)
  t283 = (v8763 + v7652)
  t284 = (v8771 + v7687)
  t285 = (v8803 + v8795)
  t286 = (v8805 + v7176)
  t287 = extract<63:56>(v2048)
  t288 = extract<55:48>(v2048)
  t289 = extract<47:40>(v2048)
  t290 = extract<39:32>(v2048)
  t291 = extract<31:24>(v2048)
  t292 = extract<23:16>(v2048)
  t293 = extract<15:8>(v2048)
  t294 = extract<63:56>(v2050)
  t295 = extract<55:48>(v2050)
  t296 = extract<47:40>(v2050)
  t297 = extract<39:32>(v2050)
  t298 = extract<31:24>(v2050)
  t299 = extract<23:16>(v2050)
  t300 = extract<15:8>(v2050)
  t301 = extract<63:56>(v2054)
  t302 = extract<55:48>(v2054)
  t303 = extract<47:40>(v2054)
  t304 = extract<39:32>(v2054)
  t305 = extract<31:24>(v2054)
  t306 = extract<23:16>(v2054)
  t307 = extract<15:8>(v2054)
  t308 = extract<63:56>(v2058)
  t309 = extract<55:48>(v2058)
  t310 = extract<47:40>(v2058)
  t311 = extract<39:32>(v2058)
  t312 = extract<31:24>(v2058)
  t313 = extract<23:16>(v2058)
  t314 = extract<15:8>(v2058)
  t315 = extract<63:56>(v2056)
  t316 = extract<55:48>(v2056)
  t317 = extract<47:40>(v2056)
  t318 = extract<39:32>(v2056)
  t319 = extract<31:24>(v2056)
  t320 = extract<23:16>(v2056)
  t321 = extract<15:8>(v2056)
  t322 = extract<63:56>(v2051)
  t323 = extract<55:48>(v2051)
  t324 = extract<47:40>(v2051)
  t325 = extract<39:32>(v2051)
  t326 = extract<31:24>(v2051)
  t327 = extract<23:16>(v2051)
  t328 = extract<15:8>(v2051)
  t329 = extract<63:56>(v2053)
  t330 = extract<55:48>(v2053)
  t331 = extract<47:40>(v2053)
  t332 = extract<39:32>(v2053)
  t333 = extract<31:24>(v2053)
  t334 = extract<23:16>(v2053)
  t335 = extract<15:8>(v2053)
  t336 = extract<63:56>(v2055)
  t337 = extract<55:48>(v2055)
  t338 = extract<47:40>(v2055)
  t339 = extract<39:32>(v2055)
  t340 = extract<31:24>(v2055)
  t341 = extract<23:16>(v2055)
  t342 = extract<15:8>(v2055)
  t343 = extract<63:56>(v2057)
  t344 = extract<55:48>(v2057)
  t345 = extract<47:40>(v2057)
  t346 = extract<39:32>(v2057)
  t347 = extract<31:24>(v2057)
  t348 = extract<23:16>(v2057)
  t349 = extract<15:8>(v2057)
  t350 = extract<63:56>(v2403)
  t351 = extract<55:48>(v2403)
  t352 = extract<47:40>(v2403)
  t353 = extract<39:32>(v2403)
  t354 = extract<31:24>(v2403)
  t355 = extract<23:16>(v2403)
  t356 = extract<15:8>(v2403)
  t357 = extract<63:56>(v2059)
  t358 = extract<55:48>(v2059)
  t359 = extract<47:40>(v2059)
  t360 = extract<39:32>(v2059)
  t361 = extract<31:24>(v2059)
  t362 = extract<23:16>(v2059)
  t363 = extract<15:8>(v2059)
  t364 = extract<63:56>(v2049)
  t365 = extract<55:48>(v2049)
  t366 = extract<47:40>(v2049)
  t367 = extract<39:32>(v2049)
  t368 = extract<31:24>(v2049)
  t369 = extract<23:16>(v2049)
  t370 = extract<15:8>(v2049)
  t371 = extract<63:56>(v2805)
  t372 = extract<55:48>(v2805)
  t373 = extract<47:40>(v2805)
  t374 = extract<39:32>(v2805)
  t375 = extract<31:24>(v2805)
  t376 = extract<23:16>(v2805)
  t377 = extract<15:8>(v2805)
  t378 = extract<63:56>(v2818)
  t379 = extract<55:48>(v2818)
  t380 = extract<47:40>(v2818)
  t381 = extract<39:32>(v2818)
  t382 = extract<31:24>(v2818)
  t383 = extract<23:16>(v2818)
  t384 = extract<15:8>(v2818)
  t385 = extract<63:56>(v2970)
  t386 = extract<55:48>(v2970)
  t387 = extract<47:40>(v2970)
  t388 = extract<39:32>(v2970)
  t389 = extract<31:24>(v2970)
  t390 = extract<23:16>(v2970)
  t391 = extract<15:8>(v2970)
  t392 = extract<63:56>(v2983)
  t393 = extract<55:48>(v2983)
  t394 = extract<47:40>(v2983)
  t395 = extract<39:32>(v2983)
  t396 = extract<31:24>(v2983)
  t397 = extract<23:16>(v2983)
  t398 = extract<15:8>(v2983)
  t399 = extract<63:56>(v3009)
  t400 = extract<55:48>(v3009)
  t401 = extract<47:40>(v3009)
  t402 = extract<39:32>(v3009)
  t403 = extract<31:24>(v3009)
  t404 = extract<23:16>(v3009)
  t405 = extract<15:8>(v3009)
  t406 = extract<63:56>(v3035)
  t407 = extract<55:48>(v3035)
  t408 = extract<47:40>(v3035)
  t409 = extract<39:32>(v3035)
  t410 = extract<31:24>(v3035)
  t411 = extract<23:16>(v3035)
  t412 = extract<15:8>(v3035)
  t413 = extract<63:56>(v3048)
  t414 = extract<55:48>(v3048)
  t415 = extract<47:40>(v3048)
  t416 = extract<39:32>(v3048)
  t417 = extract<31:24>(v3048)
  t418 = extract<23:16>(v3048)
  t419 = extract<15:8>(v3048)
  t420 = extract<63:56>(v3061)
  t421 = extract<55:48>(v3061)
  t422 = extract<47:40>(v3061)
  t423 = extract<39:32>(v3061)
  t424 = extract<31:24>(v3061)
  t425 = extract<23:16>(v3061)
  t426 = extract<15:8>(v3061)
  t427 = extract<63:56>(v3074)
  t428 = extract<55:48>(v3074)
  t429 = extract<47:40>(v3074)
  t430 = extract<39:32>(v3074)
  t431 = extract<31:24>(v3074)
  t432 = extract<23:16>(v3074)
  t433 = extract<15:8>(v3074)
  t434 = extract<63:56>(v3087)
  t435 = extract<55:48>(v3087)
  t436 = extract<47:40>(v3087)
  t437 = extract<39:32>(v3087)
  t438 = extract<31:24>(v3087)
  t439 = extract<23:16>(v3087)
  t440 = extract<15:8>(v3087)
  t441 = (extract<31:0>(v5015) - 0x339034cb)
  t442 = (v5017 + 0x56d1c8d)
  t443 = extract<63:56>(v5475)
  t444 = extract<55:48>(v5475)
  t445 = extract<47:40>(v5475)
  t446 = extract<39:32>(v5475)
  t447 = extract<31:24>(v5475)
  t448 = extract<23:16>(v5475)
  t449 = extract<15:8>(v5475)
  t450 = (v5727 - v5734)
  t451 = (extract<31:0>(v5751) & extract<31:0>(v5648))
  t452 = (extract<31:0>(v6083) & 0x1)
  t453 = extract<63:56>(v6086)
  t454 = extract<55:48>(v6086)
  t455 = extract<47:40>(v6086)
  t456 = extract<39:32>(v6086)
  t457 = extract<31:24>(v6085)
  t458 = extract<23:16>(v6085)
  t459 = extract<15:8>(v6085)
  t460 = extract<63:56>(v6166)
  t461 = extract<55:48>(v6166)
  t462 = extract<47:40>(v6166)
  t463 = extract<39:32>(v6166)
  t464 = extract<31:24>(v6166)
  t465 = extract<23:16>(v6166)
  t466 = extract<15:8>(v6166)
  t467 = extract<63:56>(v6396)
  t468 = extract<55:48>(v6396)
  t469 = extract<47:40>(v6396)
  t470 = extract<39:32>(v6396)
  t471 = extract<31:24>(v6396)
  t472 = extract<23:16>(v6396)
  t473 = extract<15:8>(v6396)
  t474 = (v6524 - v6531)
  t475 = (((v6462 == 1) ? 0x1 : 0x0) & 0x1)
  t476 = zext<?>(v6545)
  t477 = (extract<31:0>(v6543) & v6546)
  t478 = extract<63:56>(v6550)
  t479 = extract<55:48>(v6550)
  t480 = extract<47:40>(v6550)
  t481 = extract<39:32>(v6550)
  t482 = extract<31:24>(v6549)
  t483 = extract<23:16>(v6549)
  t484 = extract<15:8>(v6549)
  t485 = extract<63:56>(v6621)
  t486 = extract<55:48>(v6621)
  t487 = extract<47:40>(v6621)
  t488 = extract<39:32>(v6621)
  t489 = extract<31:24>(v6621)
  t490 = extract<23:16>(v6621)
  t491 = extract<15:8>(v6621)
  t492 = extract<63:56>(v6713)
  t493 = extract<55:48>(v6713)
  t494 = extract<47:40>(v6713)
  t495 = extract<39:32>(v6713)
  t496 = extract<31:24>(v6713)
  t497 = extract<23:16>(v6713)
  t498 = extract<15:8>(v6713)
  t499 = extract<63:56>(v7176)
  t500 = extract<55:48>(v7176)
  t501 = extract<47:40>(v7176)
  t502 = extract<39:32>(v7176)
  t503 = extract<31:24>(v7176)
  t504 = extract<23:16>(v7176)
  t505 = extract<15:8>(v7176)
  t506 = extract<31:0>(v5475)
  t507 = extract<63:56>(v7453)
  t508 = extract<55:48>(v7453)
  t509 = extract<47:40>(v7453)
  t510 = extract<39:32>(v7453)
  t511 = extract<63:56>(v7355)
  t512 = extract<55:48>(v7355)
  t513 = extract<47:40>(v7355)
  t514 = extract<39:32>(v7355)
  t515 = extract<63:56>((v4494 - v7518))
  t516 = extract<55:48>((v4494 - v7518))
  t517 = extract<47:40>((v4494 - v7518))
  t518 = extract<39:32>((v4494 - v7518))
  t519 = extract<31:24>((v4494 - v7518))
  t520 = extract<23:16>((v4494 - v7518))
  t521 = extract<15:8>((v4494 - v7518))
  t522 = extract<63:56>(v7539)
  t523 = extract<55:48>(v7539)
  t524 = extract<47:40>(v7539)
  t525 = extract<39:32>(v7539)
  t526 = extract<31:24>(v7539)
  t527 = extract<23:16>(v7539)
  t528 = extract<15:8>(v7539)
  t529 = extract<63:56>((v4182 - v7518))
  t530 = extract<55:48>((v4182 - v7518))
  t531 = extract<47:40>((v4182 - v7518))
  t532 = extract<39:32>((v4182 - v7518))
  t533 = extract<31:24>((v4182 - v7518))
  t534 = extract<23:16>((v4182 - v7518))
  t535 = extract<15:8>((v4182 - v7518))
  t536 = extract<63:56>(v7619)
  t537 = extract<55:48>(v7619)
  t538 = extract<47:40>(v7619)
  t539 = extract<39:32>(v7619)
  t540 = extract<31:24>(v7619)
  t541 = extract<23:16>(v7619)
  t542 = extract<15:8>(v7619)
  t543 = extract<63:56>(v7652)
  t544 = extract<55:48>(v7652)
  t545 = extract<47:40>(v7652)
  t546 = extract<39:32>(v7652)
  t547 = extract<31:24>(v7652)
  t548 = extract<23:16>(v7652)
  t549 = extract<15:8>(v7652)
  t550 = extract<63:56>(v7687)
  t551 = extract<55:48>(v7687)
  t552 = extract<47:40>(v7687)
  t553 = extract<39:32>(v7687)
  t554 = extract<31:24>(v7687)
  t555 = extract<23:16>(v7687)
  t556 = extract<15:8>(v7687)
  t557 = extract<63:56>(v7815)
  t558 = extract<55:48>(v7815)
  t559 = extract<47:40>(v7815)
  t560 = extract<39:32>(v7815)
  t561 = extract<31:24>(v7815)
  t562 = extract<23:16>(v7815)
  t563 = extract<15:8>(v7815)
  t564 = extract<63:56>(v7858)
  t565 = extract<55:48>(v7858)
  t566 = extract<47:40>(v7858)
  t567 = extract<39:32>(v7858)
  t568 = extract<31:24>(v7858)
  t569 = extract<23:16>(v7858)
  t570 = extract<15:8>(v7858)
  t571 = extract<63:56>(v7848)
  t572 = extract<55:48>(v7848)
  t573 = extract<47:40>(v7848)
  t574 = extract<39:32>(v7848)
  t575 = extract<31:24>(v7848)
  t576 = extract<23:16>(v7848)
  t577 = extract<15:8>(v7848)
  t578 = extract<63:56>(v8047)
  t579 = extract<55:48>(v8047)
  t580 = extract<47:40>(v8047)
  t581 = extract<39:32>(v8047)
  t582 = extract<31:24>(v8047)
  t583 = extract<23:16>(v8047)
  t584 = extract<15:8>(v8047)
  t585 = extract<63:56>(v8107)
  t586 = extract<55:48>(v8107)
  t587 = extract<47:40>(v8107)
  t588 = extract<39:32>(v8107)
  t589 = extract<31:24>(v8107)
  t590 = extract<23:16>(v8107)
  t591 = extract<15:8>(v8107)
  t592 = extract<63:56>(v8142)
  t593 = extract<55:48>(v8142)
  t594 = extract<47:40>(v8142)
  t595 = extract<39:32>(v8142)
  t596 = extract<31:24>(v8142)
  t597 = extract<23:16>(v8142)
  t598 = extract<15:8>(v8142)
  t599 = extract<63:56>(v8177)
  t600 = extract<55:48>(v8177)
  t601 = extract<47:40>(v8177)
  t602 = extract<39:32>(v8177)
  t603 = extract<31:24>(v8177)
  t604 = extract<23:16>(v8177)
  t605 = extract<15:8>(v8177)
  t606 = extract<63:56>(v8348)
  t607 = extract<55:48>(v8348)
  t608 = extract<47:40>(v8348)
  t609 = extract<39:32>(v8348)
  t610 = extract<31:24>(v8348)
  t611 = extract<23:16>(v8348)
  t612 = extract<15:8>(v8348)
  t613 = extract<63:56>(v8491)
  t614 = extract<55:48>(v8491)
  t615 = extract<47:40>(v8491)
  t616 = extract<39:32>(v8491)
  t617 = extract<31:24>(v8491)
  t618 = extract<23:16>(v8491)
  t619 = extract<15:8>(v8491)
  t620 = extract<63:56>(v8526)
  t621 = extract<55:48>(v8526)
  t622 = extract<47:40>(v8526)
  t623 = extract<39:32>(v8526)
  t624 = extract<31:24>(v8526)
  t625 = extract<23:16>(v8526)
  t626 = extract<15:8>(v8526)
  t627 = extract<63:56>(v8559)
  t628 = extract<55:48>(v8559)
  t629 = extract<47:40>(v8559)
  t630 = extract<39:32>(v8559)
  t631 = extract<31:24>(v8559)
  t632 = extract<23:16>(v8559)
  t633 = extract<15:8>(v8559)
  t634 = extract<63:56>(v8594)
  t635 = extract<55:48>(v8594)
  t636 = extract<47:40>(v8594)
  t637 = extract<39:32>(v8594)
  t638 = extract<31:24>(v8594)
  t639 = extract<23:16>(v8594)
  t640 = extract<15:8>(v8594)
  t641 = extract<63:56>(v8671)
  t642 = extract<55:48>(v8671)
  t643 = extract<47:40>(v8671)
  t644 = extract<39:32>(v8671)
  t645 = extract<31:24>(v8671)
  t646 = extract<23:16>(v8671)
  t647 = extract<15:8>(v8671)
  t648 = extract<63:56>(v8690)
  t649 = extract<55:48>(v8690)
  t650 = extract<47:40>(v8690)
  t651 = extract<39:32>(v8690)
  t652 = extract<31:24>(v8690)
  t653 = extract<23:16>(v8690)
  t654 = extract<15:8>(v8690)
  t655 = extract<63:56>(v8736)
  t656 = extract<55:48>(v8736)
  t657 = extract<47:40>(v8736)
  t658 = extract<39:32>(v8736)
  t659 = extract<31:24>(v8736)
  t660 = extract<23:16>(v8736)
  t661 = extract<15:8>(v8736)
  t662 = extract<7:0>(v8881)
  t663 = (0x2 * extract<7:0>(v8881))
  t664 = (0x3 * extract<7:0>(v8881))
  t665 = (0x4 * extract<7:0>(v8881))
  t666 = (0x5 * extract<7:0>(v8881))
  t667 = (0x6 * extract<7:0>(v8881))
  t668 = (0x7 * extract<7:0>(v8881))
  t669 = (0x8 * extract<7:0>(v8881))
  t670 = (0x9 * extract<7:0>(v8881))
  t671 = (0xa * extract<7:0>(v8881))
  t672 = (0xb * extract<7:0>(v8881))
  t673 = (0xc * extract<7:0>(v8881))
  t674 = (0xd * extract<7:0>(v8881))
  t675 = (0xe * extract<7:0>(v8881))
  t676 = (0xf * extract<7:0>(v8881))
  t677 = (0x10 * extract<7:0>(v8881))
  t678 = (0x11 * extract<7:0>(v8881))
  t679 = (0x12 * extract<7:0>(v8881))
  t680 = (0x13 * extract<7:0>(v8881))
  t681 = (0x14 * extract<7:0>(v8881))
  t682 = (0x15 * extract<7:0>(v8881))
  t683 = (0x16 * extract<7:0>(v8881))
  t684 = (0x17 * extract<7:0>(v8881))
  t685 = (0x18 * extract<7:0>(v8881))
  t686 = (0x19 * extract<7:0>(v8881))
  t687 = (0x1a * extract<7:0>(v8881))
  t688 = (0x1b * extract<7:0>(v8881))
  t689 = (0x1c * extract<7:0>(v8881))
  t690 = (0x1d * extract<7:0>(v8881))
  t691 = (0x1e * extract<7:0>(v8881))
  t692 = (0x1f * extract<7:0>(v8881))
  t693 = (0x20 * extract<7:0>(v8881))
  t694 = (0x21 * extract<7:0>(v8881))
  t695 = (0x22 * extract<7:0>(v8881))
  t696 = (0x23 * extract<7:0>(v8881))
  t697 = (0x24 * extract<7:0>(v8881))
  t698 = (0x25 * extract<7:0>(v8881))
  t699 = (0x26 * extract<7:0>(v8881))
  t700 = (0x27 * extract<7:0>(v8881))
  t701 = (0x28 * extract<7:0>(v8881))
  t702 = (0x29 * extract<7:0>(v8881))
  t703 = (0x2a * extract<7:0>(v8881))
  t704 = (0x2b * extract<7:0>(v8881))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1412bdee3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422b4168: mov rbp, rsp
    rbp = v2770;

    // 0x1422b4172: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422b417a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1422b4186: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1422b4192: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1422b419a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1422b41db: mov rdx, rcx
    rdx = v2879;

    // 0x1422b41ee: imul rdi, r14
    rdi = v2899;

    // 0x1422b4225: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1422b4231: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1422b4240: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1422b424c: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1422b425b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1422b426a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1422b4276: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1422b4285: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1422b4294: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1422b42a3: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1422b42cd: mov rdi, rcx
    rdi = v2879;

    // 0x1422b42e0: imul r8, r14
    r8 = v3134;

    // 0x1422b42f4: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b430c: mov rdi, rcx
    rdi = v2879;

    // 0x1422b431f: imul r8, r14
    r8 = v3198;

    // 0x1422b4333: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b434b: mov rdi, rcx
    rdi = v2879;

    // 0x1422b435e: imul r8, r14
    r8 = v3262;

    // 0x1422b4372: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b438a: mov rdi, rcx
    rdi = v2879;

    // 0x1422b439d: imul r8, r14
    r8 = v3326;

    // 0x1422b43b1: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b43c9: mov rdi, rcx
    rdi = v2879;

    // 0x1422b43dc: imul r8, r14
    r8 = v3390;

    // 0x1422b43f0: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b4408: mov rdi, rcx
    rdi = v2879;

    // 0x1422b441b: imul r8, r14
    r8 = v3454;

    // 0x1422b442f: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b4454: mov rdi, r11
    rdi = v2996;

    // 0x1422b446d: imul r9, r14
    r9 = v3543;

    // 0x1422b4497: mov r11, rcx
    r11 = v2879;

    // 0x1422b44aa: imul r10, rax
    r10 = v3600;

    // 0x1422b44f0: add r8, rsi
    r8 = v3690;

    // 0x1422b44fd: mov rsi, qword ptr [rsi + r8]
    rsi = v2938;

    // 0x1422b4508: mov r12, r13
    r12 = v2831;

    // 0x1422b4549: mov r11, r14
    r11 = v2875;

    // 0x1422b4550: imul rdi, r14
    rdi = v3756;

    // 0x1422b4554: mov rsi, r12
    rsi = v3729;

    // 0x1422b4570: imul r8, rax
    r8 = v3810;

    // 0x1422b4574: mov r9, rax
    r9 = v3584;

    // 0x1422b4597: mov r14, qword ptr [rbp - 0x60]
    r14 = v2996;

    // 0x1422b459b: mov rax, qword ptr [rbp - 0x30]
    rax = v3035;

    // 0x1422b459f: sub rax, r14
    rax = t1;

    // 0x1422b45a2: sub rax, r8
    rax = t2;

    // 0x1422b45af: add r10, rax
    r10 = t3;

    // 0x1422b45cb: add rdx, r10
    rdx = v3937;

    // 0x1422b460d: imul rdx, r11
    rdx = v3987;

    // 0x1422b4611: mov rsi, r12
    rsi = v3729;

    // 0x1422b4631: mov rax, r9
    rax = v3847;

    // 0x1422b4638: imul rdi, r9
    rdi = v4028;

    // 0x1422b466f: mov r11, r8
    r11 = v4108;

    // 0x1422b46a7: imul r8, rax
    r8 = v4144;

    // 0x1422b46ab: mov rdi, r9
    rdi = v4182;

    // 0x1422b46d4: add r8, rdi
    r8 = v4262;

    // 0x1422b4739: mov r10, qword ptr [rbp - 0x20]
    r10 = v2875;

    // 0x1422b473d: imul rbx, r10
    rbx = v4354;

    // 0x1422b4741: mov rax, r12
    rax = v3729;

    // 0x1422b4761: mov r13, qword ptr [rbp - 0x38]
    r13 = v3847;

    // 0x1422b4765: imul rsi, r13
    rsi = v4397;

    // 0x1422b47a7: imul r11, r13
    r11 = v4494;

    // 0x1422b47ab: mov rax, qword ptr [rbp - 0x30]
    rax = v4182;

    // 0x1422b47b2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3629;

    // 0x1422b47be: add r11, rax
    r11 = v4529;

    // 0x1422b47d7: imul rcx, rax
    rcx = v4551;

    // 0x1422b47f2: add r9, rax
    r9 = v4592;

    // 0x1422b4816: imul rcx, r10
    rcx = v4642;

    // 0x1422b4851: imul rcx, r13
    rcx = v4691;

    // 0x1422b4878: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3022;

    // 0x1422b487f: mov r14, rdi
    r14 = v4770;

    // 0x1422b4885: mov rax, rdi
    rax = v4770;

    // 0x1422b4896: mov r10, rdx
    r10 = v4797;

    // 0x1422b48a4: mov rsi, r9
    rsi = v4810;

    // 0x1422b48b6: add rsi, rcx
    rsi = v4823;

    // 0x1422b48b9: mov r8, rsi
    r8 = v4838;

    // 0x1422b48bc: add rsi, r10
    rsi = v4803;

    // 0x1422b48d9: mov rcx, rsi
    rcx = v4848;

    // 0x1422b48df: mov r13, rsi
    r13 = v4848;

    // 0x1422b48e2: add rsi, r12
    rsi = v4872;

    // 0x1422b48e5: add rcx, rcx
    rcx = v4876;

    // 0x1422b48e8: mov r12, rsi
    r12 = v4885;

    // 0x1422b48eb: sub rsi, rcx
    rsi = v4885;

    // 0x1422b4916: mov rax, qword ptr [rbp - 0x10]
    rax = v3629;

    // 0x1422b491a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4456;

    // 0x1422b4936: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3048;

    // 0x1422b493d: sub r14d, edx
    r14 = t4;

    // 0x1422b4940: add r14d, 0x56d1c8d
    r14 = t5;

    // 0x1422b494b: mov rdx, qword ptr [rbp - 8]
    rdx = v4749;

    // 0x1422b4974: mov r15, r10
    r15 = v4865;

    // 0x1422b49d0: mov rax, qword ptr [rbp - 0x60]
    rax = v2996;

    // 0x1422b49d8: mov rax, r15
    rax = v5241;

    // 0x1422b49fc: mov r15, qword ptr [rbp - 0x38]
    r15 = v3847;

    // 0x1422b4a00: imul rsi, r15
    rsi = v5275;

    // 0x1422b4a2e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3074;

    // 0x1422b4a35: imul rcx, r11
    rcx = t6;

    // 0x1422b4a43: mov rsi, rcx
    rsi = v5346;

    // 0x1422b4a46: mov rdi, rcx
    rdi = v5346;

    // 0x1422b4a49: xor rsi, rdx
    rsi = t7;

    // 0x1422b4a4c: imul rsi, rdx
    rsi = t8;

    // 0x1422b4a50: mov rcx, rsi
    rcx = v5363;

    // 0x1422b4a53: shr rcx, 0x3c
    rcx = t9;

    // 0x1422b4a57: mov r10, rsi
    r10 = v5363;

    // 0x1422b4a5a: shr r10, 0x20
    r10 = t10;

    // 0x1422b4a5e: shr r10, cl
    r10 = t11;

    // 0x1422b4a66: add r8, rax
    r8 = v5334;

    // 0x1422b4a69: xor r10, rsi
    r10 = t12;

    // 0x1422b4a6c: imul r10, rdx
    r10 = t13;

    // 0x1422b4a70: mov rax, rdi
    rax = v5354;

    // 0x1422b4a7d: xor rax, rsi
    rax = t14;

    // 0x1422b4a80: imul rax, rsi
    rax = t15;

    // 0x1422b4a84: mov rcx, rax
    rcx = v5426;

    // 0x1422b4a87: shr rcx, 0x3c
    rcx = t16;

    // 0x1422b4a8b: mov rdx, rax
    rdx = v5426;

    // 0x1422b4a8e: shr rdx, 0x20
    rdx = t17;

    // 0x1422b4a92: shr rdx, cl
    rdx = t18;

    // 0x1422b4a95: xor rdx, rax
    rdx = t19;

    // 0x1422b4a98: imul rdx, rsi
    rdx = t20;

    // 0x1422b4a9c: xor rdx, r10
    rdx = t21;

    // 0x1422b4a9f: mov rsi, rdi
    rsi = v5354;

    // 0x1422b4aa2: mov r9, rdi
    r9 = v5354;

    // 0x1422b4aaf: xor rsi, rdi
    rsi = t22;

    // 0x1422b4ab2: imul rsi, rdi
    rsi = t23;

    // 0x1422b4ab6: mov rcx, rsi
    rcx = v5486;

    // 0x1422b4ab9: shr rcx, 0x3c
    rcx = t24;

    // 0x1422b4abd: mov rax, rsi
    rax = v5486;

    // 0x1422b4ac0: shr rax, 0x20
    rax = t25;

    // 0x1422b4ac4: shr rax, cl
    rax = t26;

    // 0x1422b4ad1: add rbx, rdx
    rbx = t27;

    // 0x1422b4ad4: xor rax, rsi
    rax = t28;

    // 0x1422b4ad7: imul rax, rdi
    rax = t29;

    // 0x1422b4adb: xor rax, r10
    rax = t30;

    // 0x1422b4ade: mov rdx, r9
    rdx = v5475;

    // 0x1422b4aef: xor rdx, rsi
    rdx = t31;

    // 0x1422b4af2: imul rdx, rsi
    rdx = t32;

    // 0x1422b4af6: mov rcx, rdx
    rcx = v5565;

    // 0x1422b4af9: shr rcx, 0x3c
    rcx = t33;

    // 0x1422b4afd: mov rdi, rdx
    rdi = v5565;

    // 0x1422b4b00: shr rdi, 0x20
    rdi = t34;

    // 0x1422b4b04: shr rdi, cl
    rdi = t35;

    // 0x1422b4b11: xor rcx, rax
    rcx = t36;

    // 0x1422b4b14: xor rdi, rdx
    rdi = t37;

    // 0x1422b4b17: imul rdi, rsi
    rdi = t38;

    // 0x1422b4b1b: xor rdi, r10
    rdi = t39;

    // 0x1422b4b28: xor rdx, rdi
    rdx = t40;

    // 0x1422b4b2d: or rdx, rcx
    rdx = t41;

    // 0x1422b4b30: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4997;

    // 0x1422b4b3c: sete al
    rax = t42;

    // 0x1422b4b3f: mov rsi, r9
    rsi = v5475;

    // 0x1422b4b4c: xor rsi, rdi
    rsi = t43;

    // 0x1422b4b4f: imul rsi, rdi
    rsi = t44;

    // 0x1422b4b53: mov rcx, rsi
    rcx = v5661;

    // 0x1422b4b56: shr rcx, 0x3c
    rcx = t45;

    // 0x1422b4b5a: mov r9, rsi
    r9 = v5661;

    // 0x1422b4b5d: shr r9, 0x20
    r9 = t46;

    // 0x1422b4b61: shr r9, cl
    r9 = t47;

    // 0x1422b4b6e: mov r14, qword ptr [rbp - 0x40]
    r14 = v4604;

    // 0x1422b4b76: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4720;

    // 0x1422b4b7d: mov rdx, qword ptr [rbp - 8]
    rdx = v5041;

    // 0x1422b4b85: xor r9, rsi
    r9 = t48;

    // 0x1422b4b88: imul r9, rdi
    r9 = t49;

    // 0x1422b4b8c: xor r9, r10
    r9 = t50;

    // 0x1422b4b9f: sete r12b
    r12 = t51;

    // 0x1422b4ba3: and r12d, eax
    r12 = t52;

    // 0x1422b4ba6: imul r12, rbx
    r12 = t53;

    // 0x1422b4bb4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2983;

    // 0x1422b4bbb: mov rdi, rdx
    rdi = v5767;

    // 0x1422b4bbe: xor rdi, rsi
    rdi = t54;

    // 0x1422b4bc1: imul rdi, rsi
    rdi = t55;

    // 0x1422b4bc5: mov rcx, rdi
    rcx = v5778;

    // 0x1422b4bc8: shr rcx, 0x3c
    rcx = t56;

    // 0x1422b4bcc: mov rax, rdi
    rax = v5778;

    // 0x1422b4bcf: shr rax, 0x20
    rax = t57;

    // 0x1422b4bd3: shr rax, cl
    rax = t58;

    // 0x1422b4bd6: xor rax, rdi
    rax = t59;

    // 0x1422b4be3: mov r9, rdx
    r9 = v5767;

    // 0x1422b4be6: xor r9, r8
    r9 = t60;

    // 0x1422b4be9: imul r9, r8
    r9 = t61;

    // 0x1422b4bed: mov rcx, r9
    rcx = v5825;

    // 0x1422b4bf0: shr rcx, 0x3c
    rcx = t62;

    // 0x1422b4bf4: mov rdi, r9
    rdi = v5825;

    // 0x1422b4bf7: shr rdi, 0x20
    rdi = t63;

    // 0x1422b4bfb: shr rdi, cl
    rdi = t64;

    // 0x1422b4bfe: imul rax, rsi
    rax = t65;

    // 0x1422b4c02: xor rdi, r9
    rdi = t66;

    // 0x1422b4c05: imul rdi, r8
    rdi = t67;

    // 0x1422b4c09: xor rax, rdi
    rax = t68;

    // 0x1422b4c16: mov r8, rdx
    r8 = v5767;

    // 0x1422b4c19: xor r8, rsi
    r8 = t69;

    // 0x1422b4c1c: imul r8, rsi
    r8 = t70;

    // 0x1422b4c20: mov rcx, r8
    rcx = v5887;

    // 0x1422b4c23: shr rcx, 0x3c
    rcx = t71;

    // 0x1422b4c27: mov r9, r8
    r9 = v5887;

    // 0x1422b4c2a: shr r9, 0x20
    r9 = t72;

    // 0x1422b4c2e: shr r9, cl
    r9 = t73;

    // 0x1422b4c3b: xor rcx, rax
    rcx = t74;

    // 0x1422b4c3e: xor r9, r8
    r9 = t75;

    // 0x1422b4c41: imul r9, rsi
    r9 = t76;

    // 0x1422b4c45: xor r9, rdi
    r9 = t77;

    // 0x1422b4c52: xor rsi, r9
    rsi = t78;

    // 0x1422b4c55: or rsi, rcx
    rsi = t79;

    // 0x1422b4c62: mov r8, rdx
    r8 = v5767;

    // 0x1422b4c65: mov r10, rdx
    r10 = v5767;

    // 0x1422b4c68: xor r8, rax
    r8 = t80;

    // 0x1422b4c6b: imul r8, rax
    r8 = t81;

    // 0x1422b4c6f: mov rcx, r8
    rcx = v5972;

    // 0x1422b4c72: shr rcx, 0x3c
    rcx = t82;

    // 0x1422b4c76: mov r9, r8
    r9 = v5972;

    // 0x1422b4c79: shr r9, 0x20
    r9 = t83;

    // 0x1422b4c7d: shr r9, cl
    r9 = t84;

    // 0x1422b4c80: xor r9, r8
    r9 = t85;

    // 0x1422b4c83: imul r9, rax
    r9 = t86;

    // 0x1422b4c87: xor r9, rdi
    r9 = t87;

    // 0x1422b4c94: xor rcx, r9
    rcx = t88;

    // 0x1422b4c97: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x1422b4c9e: mov rax, qword ptr [rbp - 0x20]
    rax = v2875;

    // 0x1422b4cb6: sub rdx, r12
    rdx = t89;

    // 0x1422b4cb9: add rdx, 0x104aff
    rdx = t90;

    // 0x1422b4cc0: imul rdx, r8
    rdx = v6062;

    // 0x1422b4cc4: or rcx, rsi
    rcx = t91;

    // 0x1422b4ccc: sete cl
    rcx = t92;

    // 0x1422b4ccf: and ecx, eax
    rcx = t93;

    // 0x1422b4cd1: mov r9, rcx
    r9 = v6086;

    // 0x1422b4ce2: mov r8, r10
    r8 = v5963;

    // 0x1422b4ce5: xor r8, rsi
    r8 = t94;

    // 0x1422b4ce8: imul r8, rsi
    r8 = t95;

    // 0x1422b4cec: mov rcx, r8
    rcx = v6117;

    // 0x1422b4cef: shr rcx, 0x3c
    rcx = t96;

    // 0x1422b4cf3: mov r10, r8
    r10 = v6117;

    // 0x1422b4cf6: shr r10, 0x20
    r10 = t97;

    // 0x1422b4cfa: shr r10, cl
    r10 = t98;

    // 0x1422b4cfd: xor r10, r8
    r10 = t99;

    // 0x1422b4d00: imul r10, rsi
    r10 = t100;

    // 0x1422b4d04: xor r10, rdi
    r10 = t101;

    // 0x1422b4d07: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x1422b4d0b: add rax, r12
    rax = t102;

    // 0x1422b4d12: add r12, rdx
    r12 = t103;

    // 0x1422b4d15: sub r10, r12
    r10 = t104;

    // 0x1422b4d22: add r14, r10
    r14 = t105;

    // 0x1422b4d2f: mov rax, r11
    rax = v5344;

    // 0x1422b4d32: mov r8, r11
    r8 = v5344;

    // 0x1422b4d35: xor r8, rsi
    r8 = t106;

    // 0x1422b4d38: imul r8, rsi
    r8 = t107;

    // 0x1422b4d3c: mov rcx, r8
    rcx = v6224;

    // 0x1422b4d3f: shr rcx, 0x3c
    rcx = t108;

    // 0x1422b4d43: mov rdi, r8
    rdi = v6224;

    // 0x1422b4d46: shr rdi, 0x20
    rdi = t109;

    // 0x1422b4d4a: shr rdi, cl
    rdi = t110;

    // 0x1422b4d57: xor r11, r10
    r11 = t111;

    // 0x1422b4d5a: imul r11, r10
    r11 = t112;

    // 0x1422b4d5e: mov rcx, r11
    rcx = v6262;

    // 0x1422b4d61: shr rcx, 0x3c
    rcx = t113;

    // 0x1422b4d65: mov rbx, r11
    rbx = v6262;

    // 0x1422b4d68: shr rbx, 0x20
    rbx = t114;

    // 0x1422b4d6c: shr rbx, cl
    rbx = t115;

    // 0x1422b4d6f: xor rdi, r8
    rdi = t116;

    // 0x1422b4d72: imul rdi, rsi
    rdi = t117;

    // 0x1422b4d76: xor rbx, r11
    rbx = t118;

    // 0x1422b4d79: imul rbx, r10
    rbx = t119;

    // 0x1422b4d7d: xor rbx, rdi
    rbx = t120;

    // 0x1422b4d8a: xor rsi, rbx
    rsi = t121;

    // 0x1422b4d97: mov r10, rax
    r10 = v6213;

    // 0x1422b4d9a: xor r10, r8
    r10 = t122;

    // 0x1422b4d9d: imul r10, r8
    r10 = t123;

    // 0x1422b4da1: mov rcx, r10
    rcx = v6340;

    // 0x1422b4da4: shr rcx, 0x3c
    rcx = t124;

    // 0x1422b4da8: mov r11, r10
    r11 = v6340;

    // 0x1422b4dab: shr r11, 0x20
    r11 = t125;

    // 0x1422b4daf: shr r11, cl
    r11 = t126;

    // 0x1422b4db2: xor r11, r10
    r11 = t127;

    // 0x1422b4db5: imul r11, r8
    r11 = t128;

    // 0x1422b4db9: xor r11, rdi
    r11 = t129;

    // 0x1422b4dc6: xor rcx, r11
    rcx = t130;

    // 0x1422b4dc9: imul r14, r9
    r14 = t131;

    // 0x1422b4dd4: mov r9, r15
    r9 = v5300;

    // 0x1422b4dda: add r12, r14
    r12 = t132;

    // 0x1422b4de7: sub r13, r12
    r13 = t133;

    // 0x1422b4df2: imul r13, r8
    r13 = v6432;

    // 0x1422b4df6: or rcx, rsi
    rcx = t134;

    // 0x1422b4df9: sete bl
    rbx = t135;

    // 0x1422b4dfc: and bl, r9b
    rbx = t136;

    // 0x1422b4e09: mov r8, rax
    r8 = v6213;

    // 0x1422b4e0c: xor r8, rsi
    r8 = t137;

    // 0x1422b4e0f: imul r8, rsi
    r8 = t138;

    // 0x1422b4e13: mov rcx, r8
    rcx = v6484;

    // 0x1422b4e16: shr rcx, 0x3c
    rcx = t139;

    // 0x1422b4e1a: mov r10, r8
    r10 = v6484;

    // 0x1422b4e1d: shr r10, 0x20
    r10 = t140;

    // 0x1422b4e21: shr r10, cl
    r10 = t141;

    // 0x1422b4e24: xor r10, r8
    r10 = t142;

    // 0x1422b4e27: imul r10, rsi
    r10 = t143;

    // 0x1422b4e2b: xor r10, rdi
    r10 = t144;

    // 0x1422b4e40: sete sil
    rsi = t145;

    // 0x1422b4e44: movzx ecx, bl
    rcx = t146;

    // 0x1422b4e47: and esi, ecx
    rsi = t147;

    // 0x1422b4e49: mov r10, rsi
    r10 = v6550;

    // 0x1422b4e5d: mov r8, rax
    r8 = v6213;

    // 0x1422b4e60: xor r8, rsi
    r8 = t148;

    // 0x1422b4e63: imul r8, rsi
    r8 = t149;

    // 0x1422b4e67: mov rcx, r8
    rcx = v6581;

    // 0x1422b4e6a: shr rcx, 0x3c
    rcx = t150;

    // 0x1422b4e6e: mov rax, r8
    rax = v6581;

    // 0x1422b4e71: shr rax, 0x20
    rax = t151;

    // 0x1422b4e75: shr rax, cl
    rax = t152;

    // 0x1422b4e78: xor rax, r8
    rax = t153;

    // 0x1422b4e7b: imul rax, rsi
    rax = t154;

    // 0x1422b4e7f: xor rax, rdi
    rax = t155;

    // 0x1422b4e86: mov rcx, rax
    rcx = v6621;

    // 0x1422b4e89: sub rcx, r12
    rcx = t156;

    // 0x1422b4e8c: sub rcx, r13
    rcx = t157;

    // 0x1422b4e99: add r11, rcx
    r11 = t158;

    // 0x1422b4ea6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3712;

    // 0x1422b4ead: mov r14, rdi
    r14 = v6669;

    // 0x1422b4eb7: mov rcx, r14
    rcx = v6680;

    // 0x1422b4ebe: mov rsi, r14
    rsi = v6680;

    // 0x1422b4ec8: imul r11, r10
    r11 = t159;

    // 0x1422b4ecc: lea rax, [r11 + r13]
    rax = t160;

    // 0x1422b4ede: sub r10, r12
    r10 = t161;

    // 0x1422b4ee1: sub r10, rax
    r10 = t162;

    // 0x1422b4ef5: mov r15, rdi
    r15 = v6669;

    // 0x1422b4eff: mov rcx, r15
    rcx = v6766;

    // 0x1422b4f06: mov rbx, r15
    rbx = v6766;

    // 0x1422b4f31: mov rax, rdi
    rax = v6669;

    // 0x1422b4f3b: mov rcx, rax
    rcx = v6833;

    // 0x1422b4f42: mov r15, rax
    r15 = v6833;

    // 0x1422b4f63: mov r9, qword ptr [rbp - 0x28]
    r9 = v2833;

    // 0x1422b4f6a: mov r15, qword ptr [rbp - 0x10]
    r15 = v3629;

    // 0x1422b4f90: mov r14, rdi
    r14 = v6669;

    // 0x1422b4f9a: mov rcx, r14
    rcx = v6946;

    // 0x1422b4fa1: mov r15, r14
    r15 = v6946;

    // 0x1422b4fda: mov rcx, rdi
    rcx = v7021;

    // 0x1422b4fe1: mov r15, rdi
    r15 = v7021;

    // 0x1422b5003: sub r15, r12
    r15 = t163;

    // 0x1422b5006: sub r15, r13
    r15 = t164;

    // 0x1422b5009: sub r15, r11
    r15 = t165;

    // 0x1422b500c: sub r15, r10
    r15 = v7104;

    // 0x1422b5019: add rax, r15
    rax = t166;

    // 0x1422b501c: add rdx, qword ptr [rbp - 0x20]
    rdx = t167;

    // 0x1422b5020: add rdx, qword ptr [rbp - 0x78]
    rdx = t168;

    // 0x1422b5024: add rdx, qword ptr [rbp - 0x70]
    rdx = t169;

    // 0x1422b5028: add rdx, r10
    rdx = v7146;

    // 0x1422b5035: add rcx, rdx
    rcx = t170;

    // 0x1422b503c: add rcx, rax
    rcx = v7164;

    // 0x1422b50c3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x1422b50ca: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3712;

    // 0x1422b50d1: sub rsi, rdi
    rsi = t171;

    // 0x1422b50df: mov rbx, qword ptr [rbp - 8]
    rbx = v6086;

    // 0x1422b50e3: or r8, rbx
    r8 = v7353;

    // 0x1422b50e6: mov rdx, rsi
    rdx = v7328;

    // 0x1422b50e9: imul rdx, r8
    rdx = t172;

    // 0x1422b50ed: sub rcx, rdx
    rcx = t173;

    // 0x1422b50fa: add rdi, rcx
    rdi = t174;

    // 0x1422b50fd: mov r11, qword ptr [rbp - 0x40]
    r11 = v6440;

    // 0x1422b5101: imul rdi, r11
    rdi = v7378;

    // 0x1422b5105: add rdi, rdx
    rdi = t175;

    // 0x1422b5108: sub rsi, rdi
    rsi = t176;

    // 0x1422b510b: mov r9, qword ptr [rbp - 0x118]
    r9 = v6550;

    // 0x1422b5112: imul rsi, r9
    rsi = t177;

    // 0x1422b5116: add rsi, rdi
    rsi = t178;

    // 0x1422b5126: mov rax, qword ptr [rbp - 0xa0]
    rax = v3087;

    // 0x1422b512d: sub rax, qword ptr [rbp - 0x98]
    rax = t179;

    // 0x1422b513e: add r10, rax
    r10 = t180;

    // 0x1422b5141: mov r15d, dword ptr [rbp - 0x18]
    r15 = t181;

    // 0x1422b5156: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2818;

    // 0x1422b515d: imul rdi, rdx
    rdi = t182;

    // 0x1422b5161: add rdi, qword ptr [rbp - 0x60]
    rdi = t183;

    // 0x1422b5165: add rcx, rdi
    rcx = t184;

    // 0x1422b5168: mov r12, qword ptr [rbp - 0x88]
    r12 = v6034;

    // 0x1422b516f: imul rcx, r12
    rcx = v7482;

    // 0x1422b5173: mov r14, r11
    r14 = v7386;

    // 0x1422b5176: mov rax, r11
    rax = v7386;

    // 0x1422b5180: imul r8, r10
    r8 = t185;

    // 0x1422b518b: sub r10, r8
    r10 = t186;

    // 0x1422b5199: mov r11, qword ptr [rbp - 0x50]
    r11 = v4232;

    // 0x1422b519d: add r8, r11
    r8 = t187;

    // 0x1422b51a0: sub r11, r15
    r11 = t188;

    // 0x1422b51a3: imul r11, r12
    r11 = v7585;

    // 0x1422b51b1: imul r13, r12
    r13 = v7597;

    // 0x1422b51bf: imul r12, r15
    r12 = v7603;

    // 0x1422b51d0: imul r15, rbx
    r15 = t189;

    // 0x1422b51d8: sub r12, r15
    r12 = t190;

    // 0x1422b51e5: add rbx, r12
    rbx = t191;

    // 0x1422b51e8: imul rbx, rax
    rbx = v7644;

    // 0x1422b51f0: sub r12, rbx
    r12 = t192;

    // 0x1422b51fd: add rbx, r12
    rbx = t193;

    // 0x1422b5200: mov r15, r9
    r15 = v7408;

    // 0x1422b5203: imul rbx, r9
    rbx = t194;

    // 0x1422b520b: sub r12, rbx
    r12 = t195;

    // 0x1422b5218: add rbx, r12
    rbx = t196;

    // 0x1422b521b: mov r9, qword ptr [rbp - 0x80]
    r9 = v6902;

    // 0x1422b522a: sub r12, rbx
    r12 = v7702;

    // 0x1422b5237: add rbx, r12
    rbx = t197;

    // 0x1422b523a: mov r12, rbx
    r12 = v7747;

    // 0x1422b523d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7052;

    // 0x1422b524f: or rbx, r9
    rbx = v7720;

    // 0x1422b5252: mov r12, qword ptr [rbp - 0x38]
    r12 = v6621;

    // 0x1422b5256: add r12, qword ptr [rbp - 0x58]
    r12 = t198;

    // 0x1422b525a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3712;

    // 0x1422b5261: sub r12, r10
    r12 = t199;

    // 0x1422b526e: add r9, r12
    r9 = t200;

    // 0x1422b5271: imul r9, r15
    r9 = t201;

    // 0x1422b5275: add r9, r10
    r9 = t202;

    // 0x1422b527c: lea r9, [rsi + r10]
    r9 = t203;

    // 0x1422b5280: neg rsi
    rsi = t204;

    // 0x1422b5287: add rsi, r9
    rsi = v7834;

    // 0x1422b528a: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x1422b5291: mov r12, qword ptr [rbp - 0x10]
    r12 = v7176;

    // 0x1422b52a6: mov rax, qword ptr [rbp - 0xe0]
    rax = v2818;

    // 0x1422b52ad: imul r9, rax
    r9 = t205;

    // 0x1422b52b4: imul rdx, rax
    rdx = t206;

    // 0x1422b52b8: add r9, rcx
    r9 = t207;

    // 0x1422b52bb: sub rdx, rcx
    rdx = t208;

    // 0x1422b52be: sub rdi, rcx
    rdi = t209;

    // 0x1422b52c1: mov rcx, rdx
    rcx = v7909;

    // 0x1422b52c4: mov r10, qword ptr [rbp - 8]
    r10 = v6086;

    // 0x1422b52c8: imul rcx, r10
    rcx = t210;

    // 0x1422b52cc: mov rax, qword ptr [rbp - 0x78]
    rax = v7215;

    // 0x1422b52d0: add rax, rdi
    rax = t211;

    // 0x1422b52d3: sub rax, rcx
    rax = t212;

    // 0x1422b52d6: mov rsi, rax
    rsi = v7943;

    // 0x1422b52e3: add rax, rsi
    rax = t213;

    // 0x1422b52e6: mov r12, qword ptr [rbp - 0x40]
    r12 = v6440;

    // 0x1422b52ea: imul rax, r12
    rax = v7955;

    // 0x1422b52ee: lea rsi, [rcx + rax]
    rsi = t214;

    // 0x1422b52f2: add r9, rsi
    r9 = t215;

    // 0x1422b52f5: sub rdx, rsi
    rdx = t216;

    // 0x1422b52f8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7235;

    // 0x1422b52fc: add rsi, rdi
    rsi = t217;

    // 0x1422b52ff: sub rsi, rcx
    rsi = t218;

    // 0x1422b5302: sub rsi, rax
    rsi = t219;

    // 0x1422b5305: imul rdx, r15
    rdx = t220;

    // 0x1422b5309: add r9, rdx
    r9 = t221;

    // 0x1422b530c: sub rsi, rdx
    rsi = t222;

    // 0x1422b5319: add rax, rsi
    rax = t223;

    // 0x1422b5320: add rax, r9
    rax = v8017;

    // 0x1422b5323: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x1422b532e: mov rax, qword ptr [rbp - 0x140]
    rax = v2957;

    // 0x1422b5335: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3420;

    // 0x1422b533f: or r14, r10
    r14 = t224;

    // 0x1422b5342: or r14, r15
    r14 = t225;

    // 0x1422b5345: mov r10, r15
    r10 = v7685;

    // 0x1422b5348: or r14, rbx
    r14 = v8087;

    // 0x1422b534b: imul rax, r14
    rax = t226;

    // 0x1422b534f: add rax, rcx
    rax = t227;

    // 0x1422b5356: mov rax, qword ptr [rbp - 0x148]
    rax = v2970;

    // 0x1422b535d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3484;

    // 0x1422b5364: sub rax, rcx
    rax = t228;

    // 0x1422b5367: imul rax, r14
    rax = t229;

    // 0x1422b536b: add rax, rcx
    rax = t230;

    // 0x1422b5372: mov rax, qword ptr [rbp - 0xc0]
    rax = v2983;

    // 0x1422b5379: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3356;

    // 0x1422b5380: sub rax, rcx
    rax = t231;

    // 0x1422b5383: imul rax, r14
    rax = t232;

    // 0x1422b5387: add rax, rcx
    rax = t233;

    // 0x1422b5391: mov r15, rdi
    r15 = v8055;

    // 0x1422b5394: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3009;

    // 0x1422b539b: mov r9, qword ptr [rbp - 0x108]
    r9 = v7255;

    // 0x1422b53a2: sub rdx, r9
    rdx = t234;

    // 0x1422b53af: add rdx, rsi
    rdx = t235;

    // 0x1422b53b2: mov rax, qword ptr [rbp - 0x18]
    rax = v7355;

    // 0x1422b53b6: imul rax, rdx
    rax = t236;

    // 0x1422b53ba: add r9, rax
    r9 = t237;

    // 0x1422b53bd: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3061;

    // 0x1422b53c4: mov rcx, rdi
    rcx = v8234;

    // 0x1422b53c7: sub rcx, r9
    rcx = t238;

    // 0x1422b53ca: add rcx, rsi
    rcx = t239;

    // 0x1422b53cd: imul rcx, r12
    rcx = v8246;

    // 0x1422b53d1: mov rsi, r12
    rsi = v7963;

    // 0x1422b53d4: sub rdx, rcx
    rdx = t240;

    // 0x1422b53d7: sub rdx, rax
    rdx = t241;

    // 0x1422b53da: imul rdx, r10
    rdx = t242;

    // 0x1422b53de: mov rax, qword ptr [rbp - 0x100]
    rax = v7275;

    // 0x1422b53e5: sub rax, r9
    rax = t243;

    // 0x1422b53e8: sub rax, rcx
    rax = t244;

    // 0x1422b53eb: sub rax, rdx
    rax = t245;

    // 0x1422b53ee: mov r12, rax
    r12 = v8298;

    // 0x1422b53fb: add rax, r12
    rax = t246;

    // 0x1422b53fe: add rcx, r9
    rcx = t247;

    // 0x1422b5401: add rcx, rdx
    rcx = t248;

    // 0x1422b540e: add rdx, rcx
    rdx = t249;

    // 0x1422b5415: add rdx, rax
    rdx = v8336;

    // 0x1422b541f: add r11, qword ptr [rbp - 0x98]
    r11 = t250;

    // 0x1422b5426: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3022;

    // 0x1422b542d: sub rcx, r11
    rcx = t251;

    // 0x1422b5430: mov rax, qword ptr [rbp - 8]
    rax = v6086;

    // 0x1422b5434: imul rax, rcx
    rax = t252;

    // 0x1422b5438: add r11, rax
    r11 = t253;

    // 0x1422b543b: mov r9, qword ptr [rbp - 0x90]
    r9 = v5241;

    // 0x1422b5442: sub r9, r11
    r9 = t254;

    // 0x1422b5445: imul r9, rsi
    r9 = v8401;

    // 0x1422b5449: add rax, r9
    rax = t255;

    // 0x1422b544c: sub rcx, rax
    rcx = t256;

    // 0x1422b544f: imul rcx, r10
    rcx = t257;

    // 0x1422b5453: mov rax, qword ptr [rbp - 0x120]
    rax = v4154;

    // 0x1422b545a: sub rax, r11
    rax = t258;

    // 0x1422b545d: sub rax, rcx
    rax = t259;

    // 0x1422b5460: sub rax, r9
    rax = t260;

    // 0x1422b5463: mov rdx, rax
    rdx = v8451;

    // 0x1422b5470: add rax, rdx
    rax = t261;

    // 0x1422b5473: add r9, r11
    r9 = t262;

    // 0x1422b5476: add r9, rcx
    r9 = t263;

    // 0x1422b547d: add r9, rax
    r9 = v8479;

    // 0x1422b5487: mov rax, qword ptr [rbp - 0xe8]
    rax = v3048;

    // 0x1422b548e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3228;

    // 0x1422b5495: sub rax, rcx
    rax = t264;

    // 0x1422b5498: imul rax, r14
    rax = t265;

    // 0x1422b549c: add rax, rcx
    rax = t266;

    // 0x1422b54a6: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3164;

    // 0x1422b54ad: sub rdi, rcx
    rdi = t267;

    // 0x1422b54b0: imul rdi, r14
    rdi = t268;

    // 0x1422b54b4: add rdi, rcx
    rdi = t269;

    // 0x1422b54be: mov rax, qword ptr [rbp - 0xb8]
    rax = v3074;

    // 0x1422b54c5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3292;

    // 0x1422b54cc: sub rax, rcx
    rax = t270;

    // 0x1422b54cf: imul rax, r14
    rax = t271;

    // 0x1422b54d3: add rax, rcx
    rax = t272;

    // 0x1422b54dd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = t273;

    // 0x1422b54e4: imul rcx, rsi
    rcx = v8613;

    // 0x1422b54e8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7539;

    // 0x1422b54ef: sub rsi, rcx
    rsi = t274;

    // 0x1422b54f2: imul rsi, r10
    rsi = t275;

    // 0x1422b54f6: mov rax, qword ptr [rbp - 0x30]
    rax = t276;

    // 0x1422b54fa: sub rax, rcx
    rax = t277;

    // 0x1422b54fd: sub rax, rsi
    rax = t278;

    // 0x1422b5504: add r8, rcx
    r8 = t279;

    // 0x1422b5507: add r8, rsi
    r8 = t280;

    // 0x1422b550a: add r8, rax
    r8 = v8663;

    // 0x1422b5514: mov rax, qword ptr [rbp - 0x58]
    rax = v7815;

    // 0x1422b5541: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2996;

    // 0x1422b5548: add rax, qword ptr [rbp - 0x20]
    rax = t281;

    // 0x1422b5556: add r13, qword ptr [rbp - 0x28]
    r13 = t282;

    // 0x1422b555a: add r13, qword ptr [rbp - 0x50]
    r13 = t283;

    // 0x1422b555e: add r13, qword ptr [rbp - 0x48]
    r13 = t284;

    // 0x1422b5562: add r13, qword ptr [rbp - 0xa8]
    r13 = v8779;

    // 0x1422b5569: add r13, qword ptr [rbp - 0xa0]
    r13 = v8787;

    // 0x1422b557a: add rax, r13
    rax = t285;

    // 0x1422b557d: add rax, qword ptr [rbp - 0x10]
    rax = t286;

    // 0x1422b5581: mov r12, r15
    r12 = v8196;

    // 0x1422b558b: pop rbp
    rbp = v2057;

    // 0x140401238: mov rsp, r12
    rsp = v8821;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7848;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8047;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8107;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8142;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8177;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8348;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8491;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8526;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8559;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8594;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8671;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140401248: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t287;
    *(uint8_t*)0x7fff001fee4e = t288;
    *(uint8_t*)0x7fff001fee4d = t289;
    *(uint8_t*)0x7fff001fee4c = t290;
    *(uint8_t*)0x7fff001fee4b = t291;
    *(uint8_t*)0x7fff001fee4a = t292;
    *(uint8_t*)0x7fff001fee49 = t293;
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
    *(uint8_t*)0x7fff001fee77 = t294;
    *(uint8_t*)0x7fff001fee76 = t295;
    *(uint8_t*)0x7fff001fee75 = t296;
    *(uint8_t*)0x7fff001fee74 = t297;
    *(uint8_t*)0x7fff001fee73 = t298;
    *(uint8_t*)0x7fff001fee72 = t299;
    *(uint8_t*)0x7fff001fee71 = t300;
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
    *(uint8_t*)0x7fff001fee97 = t301;
    *(uint8_t*)0x7fff001fee96 = t302;
    *(uint8_t*)0x7fff001fee95 = t303;
    *(uint8_t*)0x7fff001fee94 = t304;
    *(uint8_t*)0x7fff001fee93 = t305;
    *(uint8_t*)0x7fff001fee92 = t306;
    *(uint8_t*)0x7fff001fee91 = t307;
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
    *(uint8_t*)0x7fff001feecf = t308;
    *(uint8_t*)0x7fff001feece = t309;
    *(uint8_t*)0x7fff001feecd = t310;
    *(uint8_t*)0x7fff001feecc = t311;
    *(uint8_t*)0x7fff001feecb = t312;
    *(uint8_t*)0x7fff001feeca = t313;
    *(uint8_t*)0x7fff001feec9 = t314;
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
    *(uint8_t*)0x7fff001fee27 = t315;
    *(uint8_t*)0x7fff001fee26 = t316;
    *(uint8_t*)0x7fff001fee25 = t317;
    *(uint8_t*)0x7fff001fee24 = t318;
    *(uint8_t*)0x7fff001fee23 = t319;
    *(uint8_t*)0x7fff001fee22 = t320;
    *(uint8_t*)0x7fff001fee21 = t321;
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
    *(uint8_t*)0x7fff001fef2f = t322;
    *(uint8_t*)0x7fff001fef2e = t323;
    *(uint8_t*)0x7fff001fef2d = t324;
    *(uint8_t*)0x7fff001fef2c = t325;
    *(uint8_t*)0x7fff001fef2b = t326;
    *(uint8_t*)0x7fff001fef2a = t327;
    *(uint8_t*)0x7fff001fef29 = t328;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t329;
    *(uint8_t*)0x7fff001fef3e = t330;
    *(uint8_t*)0x7fff001fef3d = t331;
    *(uint8_t*)0x7fff001fef3c = t332;
    *(uint8_t*)0x7fff001fef3b = t333;
    *(uint8_t*)0x7fff001fef3a = t334;
    *(uint8_t*)0x7fff001fef39 = t335;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t336;
    *(uint8_t*)0x7fff001fef46 = t337;
    *(uint8_t*)0x7fff001fef45 = t338;
    *(uint8_t*)0x7fff001fef44 = t339;
    *(uint8_t*)0x7fff001fef43 = t340;
    *(uint8_t*)0x7fff001fef42 = t341;
    *(uint8_t*)0x7fff001fef41 = t342;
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
    *(uint8_t*)0x7fff001fef67 = t343;
    *(uint8_t*)0x7fff001fef66 = t344;
    *(uint8_t*)0x7fff001fef65 = t345;
    *(uint8_t*)0x7fff001fef64 = t346;
    *(uint8_t*)0x7fff001fef63 = t347;
    *(uint8_t*)0x7fff001fef62 = t348;
    *(uint8_t*)0x7fff001fef61 = t349;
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
    *(uint8_t*)0x7fff001fef97 = t350;
    *(uint8_t*)0x7fff001fef96 = t351;
    *(uint8_t*)0x7fff001fef95 = t352;
    *(uint8_t*)0x7fff001fef94 = t353;
    *(uint8_t*)0x7fff001fef93 = t354;
    *(uint8_t*)0x7fff001fef92 = t355;
    *(uint8_t*)0x7fff001fef91 = t356;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t357;
    *(uint8_t*)0x7fff001fef9e = t358;
    *(uint8_t*)0x7fff001fef9d = t359;
    *(uint8_t*)0x7fff001fef9c = t360;
    *(uint8_t*)0x7fff001fef9b = t361;
    *(uint8_t*)0x7fff001fef9a = t362;
    *(uint8_t*)0x7fff001fef99 = t363;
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
    *(uint8_t*)0x7fff001fefb7 = t364;
    *(uint8_t*)0x7fff001fefb6 = t365;
    *(uint8_t*)0x7fff001fefb5 = t366;
    *(uint8_t*)0x7fff001fefb4 = t367;
    *(uint8_t*)0x7fff001fefb3 = t368;
    *(uint8_t*)0x7fff001fefb2 = t369;
    *(uint8_t*)0x7fff001fefb1 = t370;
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

    // 0x1403e745c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1412bdef4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412bdf05: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422b4167: push rbp
    *(uint8_t*)0x7fff001fee37 = t343;
    *(uint8_t*)0x7fff001fee36 = t344;
    *(uint8_t*)0x7fff001fee35 = t345;
    *(uint8_t*)0x7fff001fee34 = t346;
    *(uint8_t*)0x7fff001fee33 = t347;
    *(uint8_t*)0x7fff001fee32 = t348;
    *(uint8_t*)0x7fff001fee31 = t349;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422b4176: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1422b417f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t371;
    *(uint8_t*)0x7fff001fed8e = t372;
    *(uint8_t*)0x7fff001fed8d = t373;
    *(uint8_t*)0x7fff001fed8c = t374;
    *(uint8_t*)0x7fff001fed8b = t375;
    *(uint8_t*)0x7fff001fed8a = t376;
    *(uint8_t*)0x7fff001fed89 = t377;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1422b418b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t378;
    *(uint8_t*)0x7fff001fed56 = t379;
    *(uint8_t*)0x7fff001fed55 = t380;
    *(uint8_t*)0x7fff001fed54 = t381;
    *(uint8_t*)0x7fff001fed53 = t382;
    *(uint8_t*)0x7fff001fed52 = t383;
    *(uint8_t*)0x7fff001fed51 = t384;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1422b41b9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46e23ca27506a291;

    // 0x1422b41cd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46e23ca27506a292;

    // 0x1422b4212: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1422b421e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v2957;

    // 0x1422b422a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t385;
    *(uint8_t*)0x7fff001fecee = t386;
    *(uint8_t*)0x7fff001feced = t387;
    *(uint8_t*)0x7fff001fecec = t388;
    *(uint8_t*)0x7fff001feceb = t389;
    *(uint8_t*)0x7fff001fecea = t390;
    *(uint8_t*)0x7fff001fece9 = t391;
    *(uint64_t*)0x7fff001fece8 = v2970;

    // 0x1422b4239: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t392;
    *(uint8_t*)0x7fff001fed76 = t393;
    *(uint8_t*)0x7fff001fed75 = t394;
    *(uint8_t*)0x7fff001fed74 = t395;
    *(uint8_t*)0x7fff001fed73 = t396;
    *(uint8_t*)0x7fff001fed72 = t397;
    *(uint8_t*)0x7fff001fed71 = t398;
    *(uint64_t*)0x7fff001fed70 = v2983;

    // 0x1422b4248: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2996;

    // 0x1422b4254: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t399;
    *(uint8_t*)0x7fff001fecde = t400;
    *(uint8_t*)0x7fff001fecdd = t401;
    *(uint8_t*)0x7fff001fecdc = t402;
    *(uint8_t*)0x7fff001fecdb = t403;
    *(uint8_t*)0x7fff001fecda = t404;
    *(uint8_t*)0x7fff001fecd9 = t405;
    *(uint64_t*)0x7fff001fecd8 = v3009;

    // 0x1422b4263: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3022;

    // 0x1422b4272: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t406;
    *(uint8_t*)0x7fff001fee06 = t407;
    *(uint8_t*)0x7fff001fee05 = t408;
    *(uint8_t*)0x7fff001fee04 = t409;
    *(uint8_t*)0x7fff001fee03 = t410;
    *(uint8_t*)0x7fff001fee02 = t411;
    *(uint8_t*)0x7fff001fee01 = t412;
    *(uint64_t*)0x7fff001fee00 = v3035;

    // 0x1422b427e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t413;
    *(uint8_t*)0x7fff001fed4e = t414;
    *(uint8_t*)0x7fff001fed4d = t415;
    *(uint8_t*)0x7fff001fed4c = t416;
    *(uint8_t*)0x7fff001fed4b = t417;
    *(uint8_t*)0x7fff001fed4a = t418;
    *(uint8_t*)0x7fff001fed49 = t419;
    *(uint64_t*)0x7fff001fed48 = v3048;

    // 0x1422b428d: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t420;
    *(uint8_t*)0x7fff001fecd6 = t421;
    *(uint8_t*)0x7fff001fecd5 = t422;
    *(uint8_t*)0x7fff001fecd4 = t423;
    *(uint8_t*)0x7fff001fecd3 = t424;
    *(uint8_t*)0x7fff001fecd2 = t425;
    *(uint8_t*)0x7fff001fecd1 = t426;
    *(uint64_t*)0x7fff001fecd0 = v3061;

    // 0x1422b429c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t427;
    *(uint8_t*)0x7fff001fed7e = t428;
    *(uint8_t*)0x7fff001fed7d = t429;
    *(uint8_t*)0x7fff001fed7c = t430;
    *(uint8_t*)0x7fff001fed7b = t431;
    *(uint8_t*)0x7fff001fed7a = t432;
    *(uint8_t*)0x7fff001fed79 = t433;
    *(uint64_t*)0x7fff001fed78 = v3074;

    // 0x1422b42ab: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t434;
    *(uint8_t*)0x7fff001fed96 = t435;
    *(uint8_t*)0x7fff001fed95 = t436;
    *(uint8_t*)0x7fff001fed94 = t437;
    *(uint8_t*)0x7fff001fed93 = t438;
    *(uint8_t*)0x7fff001fed92 = t439;
    *(uint8_t*)0x7fff001fed91 = t440;
    *(uint64_t*)0x7fff001fed90 = v3087;

    // 0x1422b42bc: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fedcf = 0x9d;
    *(uint8_t*)0x7fff001fedce = 0x4b;
    *(uint8_t*)0x7fff001fedcd = 0xd0;
    *(uint8_t*)0x7fff001fedcc = 0xc4;
    *(uint64_t*)0x7fff001fedc8 = v2938;

    // 0x1422b42f8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x9d;
    *(uint8_t*)0x7fff001fecc6 = 0x4b;
    *(uint8_t*)0x7fff001fecc5 = 0xd0;
    *(uint8_t*)0x7fff001fecc4 = 0xc4;
    *(uint8_t*)0x7fff001fecc3 = 0xdc;
    *(uint8_t*)0x7fff001fecc2 = 0xf8;
    *(uint8_t*)0x7fff001fecc1 = 0x24;
    *(uint64_t*)0x7fff001fecc0 = v3164;

    // 0x1422b4337: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x9d;
    *(uint8_t*)0x7fff001fecce = 0x4b;
    *(uint8_t*)0x7fff001feccd = 0xd0;
    *(uint8_t*)0x7fff001feccc = 0xc4;
    *(uint8_t*)0x7fff001feccb = 0xdc;
    *(uint8_t*)0x7fff001fecca = 0xf8;
    *(uint8_t*)0x7fff001fecc9 = 0x24;
    *(uint64_t*)0x7fff001fecc8 = v3228;

    // 0x1422b4376: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x9d;
    *(uint8_t*)0x7fff001fece6 = 0x4b;
    *(uint8_t*)0x7fff001fece5 = 0xd0;
    *(uint8_t*)0x7fff001fece4 = 0xc4;
    *(uint8_t*)0x7fff001fece3 = 0xdc;
    *(uint8_t*)0x7fff001fece2 = 0xf8;
    *(uint8_t*)0x7fff001fece1 = 0x24;
    *(uint64_t*)0x7fff001fece0 = v3292;

    // 0x1422b43b5: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x9d;
    *(uint8_t*)0x7fff001fecfe = 0x4b;
    *(uint8_t*)0x7fff001fecfd = 0xd0;
    *(uint8_t*)0x7fff001fecfc = 0xc4;
    *(uint8_t*)0x7fff001fecfb = 0xdc;
    *(uint8_t*)0x7fff001fecfa = 0xf8;
    *(uint8_t*)0x7fff001fecf9 = 0x24;
    *(uint64_t*)0x7fff001fecf8 = v3356;

    // 0x1422b43f4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x9d;
    *(uint8_t*)0x7fff001fed06 = 0x4b;
    *(uint8_t*)0x7fff001fed05 = 0xd0;
    *(uint8_t*)0x7fff001fed04 = 0xc4;
    *(uint8_t*)0x7fff001fed03 = 0xdc;
    *(uint8_t*)0x7fff001fed02 = 0xf8;
    *(uint8_t*)0x7fff001fed01 = 0x24;
    *(uint64_t*)0x7fff001fed00 = v3420;

    // 0x1422b4433: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x9d;
    *(uint8_t*)0x7fff001fed0e = 0x4b;
    *(uint8_t*)0x7fff001fed0d = 0xd0;
    *(uint8_t*)0x7fff001fed0c = 0xc4;
    *(uint8_t*)0x7fff001fed0b = 0xdc;
    *(uint8_t*)0x7fff001fed0a = 0xf8;
    *(uint8_t*)0x7fff001fed09 = 0x24;
    *(uint64_t*)0x7fff001fed08 = v3484;

    // 0x1422b447b: cmp r15, r8
    *(bytes<0>*)<sym> = 0x109188bef2dd457f;

    // 0x1422b448d: cmp r15, r8
    *(bytes<0>*)<sym> = 0x109188bef2dd4580;

    // 0x1422b44ba: cmp r15, r11
    *(bytes<0>*)<sym> = 0xa645b11007d5aa04;

    // 0x1422b4501: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x9d;
    *(uint8_t*)0x7fff001fed86 = 0x4b;
    *(uint8_t*)0x7fff001fed85 = 0xd0;
    *(uint8_t*)0x7fff001fed84 = 0xc4;
    *(uint8_t*)0x7fff001fed83 = 0xdc;
    *(uint8_t*)0x7fff001fed82 = 0xf8;
    *(uint8_t*)0x7fff001fed81 = 0x24;
    *(uint64_t*)0x7fff001fed80 = v3712;

    // 0x1422b454c: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1422b45d2: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x1;
    *(uint8_t*)0x7fff001ff033 = 0x40;
    *(uint8_t*)0x7fff001ff032 = 0x33;
    *(uint8_t*)0x7fff001ff031 = 0x1e;
    *(uint64_t*)0x7fff001ff030 = v3945;

    // 0x1422b4634: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3847;

    // 0x1422b468c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xa2;
    *(uint8_t*)0x7fff001fed16 = 0x62;
    *(uint8_t*)0x7fff001fed15 = 0xd2;
    *(uint8_t*)0x7fff001fed14 = 0x8a;
    *(uint8_t*)0x7fff001fed13 = 0x8d;
    *(uint8_t*)0x7fff001fed12 = 0x7b;
    *(uint8_t*)0x7fff001fed11 = 0xaa;
    *(uint64_t*)0x7fff001fed10 = v4154;

    // 0x1422b46a3: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4182;

    // 0x1422b46b1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3629;

    // 0x1422b46c6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4232;

    // 0x1422b46ca: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4140;

    // 0x1422b46db: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x1;
    *(uint8_t*)0x7fff001ff023 = 0x40;
    *(uint8_t*)0x7fff001ff022 = 0x16;
    *(uint8_t*)0x7fff001ff021 = 0x4f;
    *(uint64_t*)0x7fff001ff020 = v4270;

    // 0x1422b477c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4456;

    // 0x1422b47a0: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v4494;

    // 0x1422b47f5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4604;

    // 0x1422b4858: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4720;

    // 0x1422b486f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4749;

    // 0x1422b48b2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4823;

    // 0x1422b4925: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1422b4932: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4997;

    // 0x1422b493d: sub r14d, edx
    *(bytes<0>*)<sym> = t441;

    // 0x1422b4940: add r14d, 0x56d1c8d
    *(bytes<0>*)<sym> = t442;

    // 0x1422b4953: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5041;

    // 0x1422b497d: cmp qword ptr [rbp - 0x18], r8
    *(bytes<0>*)<sym> = v4823;

    // 0x1422b4984: mov qword ptr [rdi + rbx], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4541;

    // 0x1422b4988: cmp r10, r8
    *(bytes<0>*)<sym> = v4865;

    // 0x1422b4997: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422b49b2: cmp r12, r13
    *(bytes<0>*)<sym> = v5074;

    // 0x1422b49c9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x94;
    *(uint8_t*)0x7fff001feda5 = 0x32;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0x9b;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x39;
    *(uint64_t*)0x7fff001feda0 = v5241;

    // 0x1422b4ae1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t443;
    *(uint8_t*)0x7fff001fee1e = t444;
    *(uint8_t*)0x7fff001fee1d = t445;
    *(uint8_t*)0x7fff001fee1c = t446;
    *(uint8_t*)0x7fff001fee1b = t447;
    *(uint8_t*)0x7fff001fee1a = t448;
    *(uint8_t*)0x7fff001fee19 = t449;
    *(uint64_t*)0x7fff001fee18 = v5475;

    // 0x1422b4b72: mov dword ptr [rcx + r14], edx
    *(uint8_t*)0x7fff001fedcb = 0x2e;
    *(uint8_t*)0x7fff001fedca = 0x23;
    *(uint8_t*)0x7fff001fedc9 = 0x18;
    *(uint32_t*)0x7fff001fedc8 = 0x2e23183e;

    // 0x1422b4b81: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0xb4;
    *(uint8_t*)0x7fff001ff00e = 0x94;
    *(uint8_t*)0x7fff001ff00d = 0x32;
    *(uint8_t*)0x7fff001ff00c = 0xf6;
    *(uint8_t*)0x7fff001ff00b = 0x9b;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x39;
    *(uint64_t*)0x7fff001ff008 = v5396;

    // 0x1422b4b9c: cmp r9, rcx
    *(bytes<0>*)<sym> = t450;

    // 0x1422b4ba3: and r12d, eax
    *(bytes<0>*)<sym> = t451;

    // 0x1422b4ca5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6034;

    // 0x1422b4ccf: and ecx, eax
    *(bytes<0>*)<sym> = t452;

    // 0x1422b4cd4: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t453;
    *(uint8_t*)0x7fff001fee2e = t454;
    *(uint8_t*)0x7fff001fee2d = t455;
    *(uint8_t*)0x7fff001fee2c = t456;
    *(uint8_t*)0x7fff001fee2b = t457;
    *(uint8_t*)0x7fff001fee2a = t458;
    *(uint8_t*)0x7fff001fee29 = t459;
    *(uint64_t*)0x7fff001fee28 = v6086;

    // 0x1422b4d0e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t460;
    *(uint8_t*)0x7fff001fee16 = t461;
    *(uint8_t*)0x7fff001fee15 = t462;
    *(uint8_t*)0x7fff001fee14 = t463;
    *(uint8_t*)0x7fff001fee13 = t464;
    *(uint8_t*)0x7fff001fee12 = t465;
    *(uint8_t*)0x7fff001fee11 = t466;
    *(uint64_t*)0x7fff001fee10 = v6166;

    // 0x1422b4dcd: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t467;
    *(uint8_t*)0x7fff001fedbe = t468;
    *(uint8_t*)0x7fff001fedbd = t469;
    *(uint8_t*)0x7fff001fedbc = t470;
    *(uint8_t*)0x7fff001fedbb = t471;
    *(uint8_t*)0x7fff001fedba = t472;
    *(uint8_t*)0x7fff001fedb9 = t473;
    *(uint64_t*)0x7fff001fedb8 = v6396;

    // 0x1422b4dee: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6440;

    // 0x1422b4e38: cmp r10, rcx
    *(bytes<0>*)<sym> = t474;

    // 0x1422b4e44: movzx ecx, bl
    *(bytes<0>*)<sym> = t475;
    *(bytes<0>*)<sym> = t476;

    // 0x1422b4e47: and esi, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x1422b4e4c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t478;
    *(uint8_t*)0x7fff001fed1e = t479;
    *(uint8_t*)0x7fff001fed1d = t480;
    *(uint8_t*)0x7fff001fed1c = t481;
    *(uint8_t*)0x7fff001fed1b = t482;
    *(uint8_t*)0x7fff001fed1a = t483;
    *(uint8_t*)0x7fff001fed19 = t484;
    *(uint64_t*)0x7fff001fed18 = v6550;

    // 0x1422b4e82: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t485;
    *(uint8_t*)0x7fff001fedfe = t486;
    *(uint8_t*)0x7fff001fedfd = t487;
    *(uint8_t*)0x7fff001fedfc = t488;
    *(uint8_t*)0x7fff001fedfb = t489;
    *(uint8_t*)0x7fff001fedfa = t490;
    *(uint8_t*)0x7fff001fedf9 = t491;
    *(uint64_t*)0x7fff001fedf8 = v6621;

    // 0x1422b4ed0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t492;
    *(uint8_t*)0x7fff001fedc6 = t493;
    *(uint8_t*)0x7fff001fedc5 = t494;
    *(uint8_t*)0x7fff001fedc4 = t495;
    *(uint8_t*)0x7fff001fedc3 = t496;
    *(uint8_t*)0x7fff001fedc2 = t497;
    *(uint8_t*)0x7fff001fedc1 = t498;
    *(uint64_t*)0x7fff001fedc0 = v6713;

    // 0x1422b4f74: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6902;

    // 0x1422b4fc2: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1b9b75b3e506b2ec;

    // 0x1422b4ff2: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7052;

    // 0x1422b503f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t499;
    *(uint8_t*)0x7fff001fee26 = t500;
    *(uint8_t*)0x7fff001fee25 = t501;
    *(uint8_t*)0x7fff001fee24 = t502;
    *(uint8_t*)0x7fff001fee23 = t503;
    *(uint8_t*)0x7fff001fee22 = t504;
    *(uint8_t*)0x7fff001fee21 = t505;
    *(uint64_t*)0x7fff001fee20 = v7176;

    // 0x1422b506a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x40;
    *(uint8_t*)0x7fff001fedbe = 0x8a;
    *(uint8_t*)0x7fff001fedbd = 0x6e;
    *(uint8_t*)0x7fff001fedbc = 0x2e;
    *(uint8_t*)0x7fff001fedbb = 0xe0;
    *(uint8_t*)0x7fff001fedba = 0x2a;
    *(uint8_t*)0x7fff001fedb9 = 0x94;
    *(uint64_t*)0x7fff001fedb8 = v7215;

    // 0x1422b507b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x89;
    *(uint8_t*)0x7fff001fedc6 = 0xb3;
    *(uint8_t*)0x7fff001fedc5 = 0xc7;
    *(uint8_t*)0x7fff001fedc4 = 0x3f;
    *(uint8_t*)0x7fff001fedc3 = 0x2d;
    *(uint8_t*)0x7fff001fedc2 = 0x81;
    *(uint8_t*)0x7fff001fedc1 = 0xb;
    *(uint64_t*)0x7fff001fedc0 = v7235;

    // 0x1422b508c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0xf8;
    *(uint8_t*)0x7fff001fed2e = 0x64;
    *(uint8_t*)0x7fff001fed2d = 0x10;
    *(uint8_t*)0x7fff001fed2c = 0xb6;
    *(uint8_t*)0x7fff001fed2b = 0x53;
    *(uint8_t*)0x7fff001fed2a = 0x49;
    *(uint8_t*)0x7fff001fed29 = 0x8b;
    *(uint64_t*)0x7fff001fed28 = v7255;

    // 0x1422b50a0: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xef;
    *(uint8_t*)0x7fff001fed36 = 0xa;
    *(uint8_t*)0x7fff001fed35 = 0x67;
    *(uint8_t*)0x7fff001fed34 = 0xfd;
    *(uint8_t*)0x7fff001fed33 = 0x55;
    *(uint8_t*)0x7fff001fed32 = 0xb0;
    *(uint8_t*)0x7fff001fed31 = 0x8f;
    *(uint64_t*)0x7fff001fed30 = v7275;

    // 0x1422b50b4: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x77;
    *(uint8_t*)0x7fff001fed3e = 0x2c;
    *(uint8_t*)0x7fff001fed3d = 0xec;
    *(uint8_t*)0x7fff001fed3c = 0xcc;
    *(uint8_t*)0x7fff001fed3b = 0x2b;
    *(uint8_t*)0x7fff001fed3a = 0xc;
    *(uint8_t*)0x7fff001fed39 = 0xa;
    *(uint64_t*)0x7fff001fed38 = v7295;

    // 0x1422b5141: mov r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t506;

    // 0x1422b5145: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t507;
    *(uint8_t*)0x7fff001fed9e = t508;
    *(uint8_t*)0x7fff001fed9d = t509;
    *(uint8_t*)0x7fff001fed9c = t510;
    *(uint8_t*)0x7fff001fed9b = t447;
    *(uint8_t*)0x7fff001fed9a = t448;
    *(uint8_t*)0x7fff001fed99 = t449;
    *(uint64_t*)0x7fff001fed98 = v7453;

    // 0x1422b517c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t511;
    *(uint8_t*)0x7fff001fee1e = t512;
    *(uint8_t*)0x7fff001fee1d = t513;
    *(uint8_t*)0x7fff001fee1c = t514;
    *(uint8_t*)0x7fff001fee1b = t457;
    *(uint8_t*)0x7fff001fee1a = t458;
    *(uint8_t*)0x7fff001fee19 = t459;
    *(uint64_t*)0x7fff001fee18 = v7355;

    // 0x1422b5184: sub qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t515;
    *(uint8_t*)0x7fff001fed5e = t516;
    *(uint8_t*)0x7fff001fed5d = t517;
    *(uint8_t*)0x7fff001fed5c = t518;
    *(uint8_t*)0x7fff001fed5b = t519;
    *(uint8_t*)0x7fff001fed5a = t520;
    *(uint8_t*)0x7fff001fed59 = t521;
    *(uint64_t*)0x7fff001fed58 = t273;

    // 0x1422b518e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t522;
    *(uint8_t*)0x7fff001fed46 = t523;
    *(uint8_t*)0x7fff001fed45 = t524;
    *(uint8_t*)0x7fff001fed44 = t525;
    *(uint8_t*)0x7fff001fed43 = t526;
    *(uint8_t*)0x7fff001fed42 = t527;
    *(uint8_t*)0x7fff001fed41 = t528;
    *(uint64_t*)0x7fff001fed40 = v7539;

    // 0x1422b5195: sub qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t529;
    *(uint8_t*)0x7fff001fee06 = t530;
    *(uint8_t*)0x7fff001fee05 = t531;
    *(uint8_t*)0x7fff001fee04 = t532;
    *(uint8_t*)0x7fff001fee03 = t533;
    *(uint8_t*)0x7fff001fee02 = t534;
    *(uint8_t*)0x7fff001fee01 = t535;
    *(uint64_t*)0x7fff001fee00 = t276;

    // 0x1422b51d4: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t536;
    *(uint8_t*)0x7fff001fee0e = t537;
    *(uint8_t*)0x7fff001fee0d = t538;
    *(uint8_t*)0x7fff001fee0c = t539;
    *(uint8_t*)0x7fff001fee0b = t540;
    *(uint8_t*)0x7fff001fee0a = t541;
    *(uint8_t*)0x7fff001fee09 = t542;
    *(uint64_t*)0x7fff001fee08 = v7619;

    // 0x1422b51ec: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t543;
    *(uint8_t*)0x7fff001fede6 = t544;
    *(uint8_t*)0x7fff001fede5 = t545;
    *(uint8_t*)0x7fff001fede4 = t546;
    *(uint8_t*)0x7fff001fede3 = t547;
    *(uint8_t*)0x7fff001fede2 = t548;
    *(uint8_t*)0x7fff001fede1 = t549;
    *(uint64_t*)0x7fff001fede0 = v7652;

    // 0x1422b5207: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t550;
    *(uint8_t*)0x7fff001fedee = t551;
    *(uint8_t*)0x7fff001feded = t552;
    *(uint8_t*)0x7fff001fedec = t553;
    *(uint8_t*)0x7fff001fedeb = t554;
    *(uint8_t*)0x7fff001fedea = t555;
    *(uint8_t*)0x7fff001fede9 = t556;
    *(uint64_t*)0x7fff001fede8 = v7687;

    // 0x1422b5223: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7722;

    // 0x1422b5248: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7759;

    // 0x1422b5278: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t557;
    *(uint8_t*)0x7fff001fedde = t558;
    *(uint8_t*)0x7fff001feddd = t559;
    *(uint8_t*)0x7fff001feddc = t560;
    *(uint8_t*)0x7fff001feddb = t561;
    *(uint8_t*)0x7fff001fedda = t562;
    *(uint8_t*)0x7fff001fedd9 = t563;
    *(uint64_t*)0x7fff001fedd8 = v7815;

    // 0x1422b5295: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t564;
    *(uint8_t*)0x7fff001fee46 = t565;
    *(uint8_t*)0x7fff001fee45 = t566;
    *(uint8_t*)0x7fff001fee44 = t567;
    *(uint8_t*)0x7fff001fee43 = t568;
    *(uint8_t*)0x7fff001fee42 = t569;
    *(uint8_t*)0x7fff001fee41 = t570;
    *(uint64_t*)0x7fff001fee40 = v7858;

    // 0x1422b5298: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t571;
    *(uint8_t*)0x7fff001fee4e = t572;
    *(uint8_t*)0x7fff001fee4d = t573;
    *(uint8_t*)0x7fff001fee4c = t574;
    *(uint8_t*)0x7fff001fee4b = t575;
    *(uint8_t*)0x7fff001fee4a = t576;
    *(uint8_t*)0x7fff001fee49 = t577;
    *(uint64_t*)0x7fff001fee48 = v7848;

    // 0x1422b532a: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t578;
    *(uint8_t*)0x7fff001fee76 = t579;
    *(uint8_t*)0x7fff001fee75 = t580;
    *(uint8_t*)0x7fff001fee74 = t581;
    *(uint8_t*)0x7fff001fee73 = t582;
    *(uint8_t*)0x7fff001fee72 = t583;
    *(uint8_t*)0x7fff001fee71 = t584;
    *(uint64_t*)0x7fff001fee70 = v8047;

    // 0x1422b5352: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t585;
    *(uint8_t*)0x7fff001fee8e = t586;
    *(uint8_t*)0x7fff001fee8d = t587;
    *(uint8_t*)0x7fff001fee8c = t588;
    *(uint8_t*)0x7fff001fee8b = t589;
    *(uint8_t*)0x7fff001fee8a = t590;
    *(uint8_t*)0x7fff001fee89 = t591;
    *(uint64_t*)0x7fff001fee88 = v8107;

    // 0x1422b536e: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t592;
    *(uint8_t*)0x7fff001fee96 = t593;
    *(uint8_t*)0x7fff001fee95 = t594;
    *(uint8_t*)0x7fff001fee94 = t595;
    *(uint8_t*)0x7fff001fee93 = t596;
    *(uint8_t*)0x7fff001fee92 = t597;
    *(uint8_t*)0x7fff001fee91 = t598;
    *(uint64_t*)0x7fff001fee90 = v8142;

    // 0x1422b538a: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t599;
    *(uint8_t*)0x7fff001feece = t600;
    *(uint8_t*)0x7fff001feecd = t601;
    *(uint8_t*)0x7fff001feecc = t602;
    *(uint8_t*)0x7fff001feecb = t603;
    *(uint8_t*)0x7fff001feeca = t604;
    *(uint8_t*)0x7fff001feec9 = t605;
    *(uint64_t*)0x7fff001feec8 = v8177;

    // 0x1422b5418: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t606;
    *(uint8_t*)0x7fff001fef2e = t607;
    *(uint8_t*)0x7fff001fef2d = t608;
    *(uint8_t*)0x7fff001fef2c = t609;
    *(uint8_t*)0x7fff001fef2b = t610;
    *(uint8_t*)0x7fff001fef2a = t611;
    *(uint8_t*)0x7fff001fef29 = t612;
    *(uint64_t*)0x7fff001fef28 = v8348;

    // 0x1422b5480: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t613;
    *(uint8_t*)0x7fff001fef36 = t614;
    *(uint8_t*)0x7fff001fef35 = t615;
    *(uint8_t*)0x7fff001fef34 = t616;
    *(uint8_t*)0x7fff001fef33 = t617;
    *(uint8_t*)0x7fff001fef32 = t618;
    *(uint8_t*)0x7fff001fef31 = t619;
    *(uint64_t*)0x7fff001fef30 = v8491;

    // 0x1422b549f: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t620;
    *(uint8_t*)0x7fff001fef66 = t621;
    *(uint8_t*)0x7fff001fef65 = t622;
    *(uint8_t*)0x7fff001fef64 = t623;
    *(uint8_t*)0x7fff001fef63 = t624;
    *(uint8_t*)0x7fff001fef62 = t625;
    *(uint8_t*)0x7fff001fef61 = t626;
    *(uint64_t*)0x7fff001fef60 = v8526;

    // 0x1422b54b7: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t627;
    *(uint8_t*)0x7fff001fef96 = t628;
    *(uint8_t*)0x7fff001fef95 = t629;
    *(uint8_t*)0x7fff001fef94 = t630;
    *(uint8_t*)0x7fff001fef93 = t631;
    *(uint8_t*)0x7fff001fef92 = t632;
    *(uint8_t*)0x7fff001fef91 = t633;
    *(uint64_t*)0x7fff001fef90 = v8559;

    // 0x1422b54d6: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t634;
    *(uint8_t*)0x7fff001fef9e = t635;
    *(uint8_t*)0x7fff001fef9d = t636;
    *(uint8_t*)0x7fff001fef9c = t637;
    *(uint8_t*)0x7fff001fef9b = t638;
    *(uint8_t*)0x7fff001fef9a = t639;
    *(uint8_t*)0x7fff001fef99 = t640;
    *(uint64_t*)0x7fff001fef98 = v8594;

    // 0x1422b550d: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t641;
    *(uint8_t*)0x7fff001fefb6 = t642;
    *(uint8_t*)0x7fff001fefb5 = t643;
    *(uint8_t*)0x7fff001fefb4 = t644;
    *(uint8_t*)0x7fff001fefb3 = t645;
    *(uint8_t*)0x7fff001fefb2 = t646;
    *(uint8_t*)0x7fff001fefb1 = t647;
    *(uint64_t*)0x7fff001fefb0 = v8671;

    // 0x1422b5518: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t648;
    *(uint8_t*)0x7fff001fefde = t649;
    *(uint8_t*)0x7fff001fefdd = t650;
    *(uint8_t*)0x7fff001fefdc = t651;
    *(uint8_t*)0x7fff001fefdb = t652;
    *(uint8_t*)0x7fff001fefda = t653;
    *(uint8_t*)0x7fff001fefd9 = t654;
    *(uint64_t*)0x7fff001fefd8 = v8690;

    // 0x1422b5530: mov qword ptr [r15 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x8c;
    *(uint8_t*)0x7fff001fefe6 = 0xb1;
    *(uint8_t*)0x7fff001fefe5 = 0xd1;
    *(uint8_t*)0x7fff001fefe4 = 0xc1;
    *(uint8_t*)0x7fff001fefe3 = 0x1c;
    *(uint8_t*)0x7fff001fefe2 = 0x97;
    *(uint8_t*)0x7fff001fefe1 = 0x9d;
    *(uint64_t*)0x7fff001fefe0 = v8705;

    // 0x1422b554c: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t655;
    *(uint8_t*)0x7fff001fefee = t656;
    *(uint8_t*)0x7fff001fefed = t657;
    *(uint8_t*)0x7fff001fefec = t658;
    *(uint8_t*)0x7fff001fefeb = t659;
    *(uint8_t*)0x7fff001fefea = t660;
    *(uint8_t*)0x7fff001fefe9 = t661;
    *(uint64_t*)0x7fff001fefe8 = v8736;

    // 0x14040123b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x140401240;

    // 0x140401248: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x14040124c;

    // 0xb49432f69b0039c7: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t662;
    *(uint8_t*)0xb49432f69b0039c7 = t662;

    // 0xb49432f69b0039c9: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t663;
    *(uint8_t*)0xb49432f69b0039c7 = t663;

    // 0xb49432f69b0039cb: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t664;
    *(uint8_t*)0xb49432f69b0039c7 = t664;

    // 0xb49432f69b0039cd: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t665;
    *(uint8_t*)0xb49432f69b0039c7 = t665;

    // 0xb49432f69b0039cf: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t666;
    *(uint8_t*)0xb49432f69b0039c7 = t666;

    // 0xb49432f69b0039d1: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t667;
    *(uint8_t*)0xb49432f69b0039c7 = t667;

    // 0xb49432f69b0039d3: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t668;
    *(uint8_t*)0xb49432f69b0039c7 = t668;

    // 0xb49432f69b0039d5: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t669;
    *(uint8_t*)0xb49432f69b0039c7 = t669;

    // 0xb49432f69b0039d7: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t670;
    *(uint8_t*)0xb49432f69b0039c7 = t670;

    // 0xb49432f69b0039d9: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t671;
    *(uint8_t*)0xb49432f69b0039c7 = t671;

    // 0xb49432f69b0039db: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t672;
    *(uint8_t*)0xb49432f69b0039c7 = t672;

    // 0xb49432f69b0039dd: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t673;
    *(uint8_t*)0xb49432f69b0039c7 = t673;

    // 0xb49432f69b0039df: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t674;
    *(uint8_t*)0xb49432f69b0039c7 = t674;

    // 0xb49432f69b0039e1: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t675;
    *(uint8_t*)0xb49432f69b0039c7 = t675;

    // 0xb49432f69b0039e3: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t676;
    *(uint8_t*)0xb49432f69b0039c7 = t676;

    // 0xb49432f69b0039e5: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t677;
    *(uint8_t*)0xb49432f69b0039c7 = t677;

    // 0xb49432f69b0039e7: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t678;
    *(uint8_t*)0xb49432f69b0039c7 = t678;

    // 0xb49432f69b0039e9: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t679;
    *(uint8_t*)0xb49432f69b0039c7 = t679;

    // 0xb49432f69b0039eb: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t680;
    *(uint8_t*)0xb49432f69b0039c7 = t680;

    // 0xb49432f69b0039ed: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t681;
    *(uint8_t*)0xb49432f69b0039c7 = t681;

    // 0xb49432f69b0039ef: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t682;
    *(uint8_t*)0xb49432f69b0039c7 = t682;

    // 0xb49432f69b0039f1: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t683;
    *(uint8_t*)0xb49432f69b0039c7 = t683;

    // 0xb49432f69b0039f3: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t684;
    *(uint8_t*)0xb49432f69b0039c7 = t684;

    // 0xb49432f69b0039f5: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t685;
    *(uint8_t*)0xb49432f69b0039c7 = t685;

    // 0xb49432f69b0039f7: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t686;
    *(uint8_t*)0xb49432f69b0039c7 = t686;

    // 0xb49432f69b0039f9: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t687;
    *(uint8_t*)0xb49432f69b0039c7 = t687;

    // 0xb49432f69b0039fb: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t688;
    *(uint8_t*)0xb49432f69b0039c7 = t688;

    // 0xb49432f69b0039fd: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t689;
    *(uint8_t*)0xb49432f69b0039c7 = t689;

    // 0xb49432f69b0039ff: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t690;
    *(uint8_t*)0xb49432f69b0039c7 = t690;

    // 0xb49432f69b003a01: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t691;
    *(uint8_t*)0xb49432f69b0039c7 = t691;

    // 0xb49432f69b003a03: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t692;
    *(uint8_t*)0xb49432f69b0039c7 = t692;

    // 0xb49432f69b003a05: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t693;
    *(uint8_t*)0xb49432f69b0039c7 = t693;

    // 0xb49432f69b003a07: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t694;
    *(uint8_t*)0xb49432f69b0039c7 = t694;

    // 0xb49432f69b003a09: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t695;
    *(uint8_t*)0xb49432f69b0039c7 = t695;

    // 0xb49432f69b003a0b: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t696;
    *(uint8_t*)0xb49432f69b0039c7 = t696;

    // 0xb49432f69b003a0d: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t697;
    *(uint8_t*)0xb49432f69b0039c7 = t697;

    // 0xb49432f69b003a0f: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t698;
    *(uint8_t*)0xb49432f69b0039c7 = t698;

    // 0xb49432f69b003a11: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t699;
    *(uint8_t*)0xb49432f69b0039c7 = t699;

    // 0xb49432f69b003a13: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t700;
    *(uint8_t*)0xb49432f69b0039c7 = t700;

    // 0xb49432f69b003a15: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t701;
    *(uint8_t*)0xb49432f69b0039c7 = t701;

    // 0xb49432f69b003a17: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t702;
    *(uint8_t*)0xb49432f69b0039c7 = t702;

    // 0xb49432f69b003a19: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t703;
    *(uint8_t*)0xb49432f69b0039c7 = t703;

    // 0xb49432f69b003a1b: add byte ptr [rax], al
    *(uint8_t*)0xb49432f69b0039c7 = t704;
    *(uint8_t*)0xb49432f69b0039c7 = t704;
```
