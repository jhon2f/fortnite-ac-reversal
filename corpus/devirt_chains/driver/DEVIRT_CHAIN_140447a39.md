# Devirtualized pseudocode — chain driver_140447a39

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140447a39` |
| seed | `0x1c653423288bb198` |
| insns_emulated | `3712` |
| expected_insns | `1060` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc1d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1044 |
| raw mem_writes | 6243 |
| stmts after lifting | 2265 |
| constant-only writes before fold | 1283 |
| constant-only writes after fold  | 1283 |
| byte-stores coalesced | 111 |
| stmts killed by DCE | 716 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc1d4
```

## CSE common sub-expressions

```
    t1 = (v5061 ^ v5057)
    t2 = (v5063 * v5057)
    t3 = (v5074 >> 0x3c)
    t4 = (v5083 >> 0x20)
    t5 = (v5085 >> (zext<64>(extract<7:0>(v5076)) & 0x3f))
    t6 = (v5101 ^ v5099)
    t7 = (v5103 * v5099)
    t8 = (v5114 >> 0x3c)
    t9 = (v5123 >> 0x20)
   t10 = (v5125 >> (zext<64>(extract<7:0>(v5116)) & 0x3f))
   t11 = (v5092 ^ v5070)
   t12 = (v5139 * v5057)
   t13 = (v5132 ^ v5110)
   t14 = (v5150 * v5099)
   t15 = (v5157 ^ v5146)
   t16 = (v5210 ^ v5203)
   t17 = concat(0x0, ((v5224 == 0) ? 0x1 : 0x0))
   t18 = (v5241 ^ v5239)
   t19 = (v5243 * v5239)
   t20 = (v5254 >> 0x3c)
   t21 = (v5263 >> 0x20)
   t22 = (v5265 >> (zext<64>(extract<7:0>(v5256)) & 0x3f))
   t23 = (v5272 ^ v5250)
   t24 = (v5279 * v5239)
   t25 = (v5286 ^ v5146)
   t26 = (v5297 ^ v5290)
   t27 = concat(0x0, ((v5311 == 0) ? 0x1 : 0x0))
   t28 = (v5306 | v5219)
   t29 = concat(0x0, ((v5331 == 1) ? 0x1 : 0x0))
   t30 = (v5337 ^ v5335)
   t31 = (v5339 * v5335)
   t32 = (v5350 >> 0x3c)
   t33 = (v5359 >> 0x20)
   t34 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t35 = (v5368 ^ v5346)
   t36 = (v5390 * v5335)
   t37 = concat(0x0, (0x1 & ((v5331 == 1) ? 0x1 : 0x0)))
   t38 = (v5397 ^ v5146)
   t39 = concat(0x0, ((v5437 == 0) ? 0x1 : 0x0))
   t40 = concat(0x0, ((v5437 == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v5457)
   t42 = (v5462 ^ v5460)
   t43 = (v5464 * v5460)
   t44 = (v5475 >> 0x3c)
   t45 = (v5484 >> 0x20)
   t46 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t47 = zext<?>(v5500)
   t48 = (v5493 ^ v5471)
   t49 = (v5519 * v5460)
   t50 = (v5526 ^ v5146)
   t51 = (v5556 - v5548)
   t52 = (v5566 + v5558)
   t53 = (v5568 * v5501)
   t54 = (v5576 + v5548)
   t55 = (v5613 ^ v5609)
   t56 = (v5615 * v5609)
   t57 = (v5626 >> 0x3c)
   t58 = (v5635 >> 0x20)
   t59 = (v5637 >> (zext<64>(extract<7:0>(v5628)) & 0x3f))
   t60 = (v5653 ^ v5651)
   t61 = (v5655 * v5651)
   t62 = (v5666 >> 0x3c)
   t63 = (v5675 >> 0x20)
   t64 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t65 = (v5644 ^ v5622)
   t66 = (v5691 * v5609)
   t67 = (v5684 ^ v5662)
   t68 = (v5702 * v5651)
   t69 = (v5709 ^ v5698)
   t70 = (v5720 ^ v5713)
   t71 = (v5731 ^ v5729)
   t72 = (v5733 * v5729)
   t73 = (v5744 >> 0x3c)
   t74 = (v5753 >> 0x20)
   t75 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
   t76 = (v5762 ^ v5740)
   t77 = (v5769 * v5729)
   t78 = (v5776 ^ v5698)
   t79 = (v5787 ^ v5780)
   t80 = (v5818 - v5601)
   t81 = (v5789 | v5722)
   t82 = concat(0x0, ((v5837 == 1) ? 0x1 : 0x0))
   t83 = (v5843 ^ v5841)
   t84 = (v5845 * v5841)
   t85 = (v5856 >> 0x3c)
   t86 = (v5865 >> 0x20)
   t87 = (v5867 >> (zext<64>(extract<7:0>(v5858)) & 0x3f))
   t88 = concat(extract<63:8>(v5780), 0x52)
   t89 = (v5874 ^ v5852)
   t90 = (v5891 * v5841)
   t91 = concat(0x0, (0x1 & ((v5837 == 1) ? 0x1 : 0x0)))
   t92 = (v5898 ^ v5698)
   t93 = concat(0x0, ((v5931 == 1) ? 0x1 : 0x0))
   t94 = (v5937 ^ v5935)
   t95 = (v5939 * v5935)
   t96 = (v5950 >> 0x3c)
   t97 = (v5959 >> 0x20)
   t98 = (v5961 >> (zext<64>(extract<7:0>(v5952)) & 0x3f))
   t99 = zext<?>(v5976)
  t100 = zext<?>(v5979)
  t101 = (v5968 ^ v5946)
  t102 = (v6000 * v5935)
  t103 = (v6007 ^ v5698)
  t104 = (v6011 - v5601)
  t105 = (v6018 - v5828)
  t106 = (v6076 + v6026)
  t107 = (v6078 * v5987)
  t108 = (v5828 + v6231)
  t109 = (v6246 + v5601)
  t110 = (v6256 - v6248)
  t111 = (v6438 - v5601)
  t112 = (v6445 - v5828)
  t113 = (v6453 - v6231)
  t114 = (v6461 - v6279)
  t115 = (v6477 + v6469)
  t116 = (v6248 + v3410)
  t117 = (v6487 + v6279)
  t118 = (v6503 + v6495)
  t119 = (v6538 * v6540)
  t120 = (v6540 - v6546)
  t121 = (v6546 + v6580)
  t122 = (v6542 - v6584)
  t123 = (v6592 * v6600)
  t124 = (v6580 + v6602)
  t125 = (v6548 - v6606)
  t126 = -(v6584)
  t127 = (v6650 - v6602)
  t128 = (v6602 + v6584)
  t129 = (v6674 | v6676)
  t130 = (v6685 * v6678)
  t131 = (v6658 - v6687)
  t132 = (v6642 - v6687)
  t133 = (v6666 + v6687)
  t134 = (v6699 - v6717)
  t135 = (v6707 + v6717)
  t136 = (v6771 - v6751)
  t137 = (v6773 + v6781)
  t138 = (v6791 | v6600)
  t139 = (v6793 | v6678)
  t140 = (v6818 * v6783)
  t141 = (v6840 - v6836)
  t142 = (v6842 - v6751)
  t143 = (v6850 + v6781)
  t144 = (v6783 - v6866)
  t145 = (v6870 - v6836)
  t146 = (v6836 + v6751)
  t147 = (v6886 + v6866)
  t148 = (v6902 + v6894)
  t149 = (v6948 | v5313)
  t150 = (v6955 | v5226)
  t151 = (v6962 | v5439)
  t152 = (v6969 | v6678)
  t153 = (v6992 * v6990)
  t154 = (v6998 + v6994)
  t155 = (v7000 * v3162)
  t156 = (v7053 * v7055)
  t157 = (v7034 + v7055)
  t158 = (v7063 | v6600)
  t159 = (v7065 * v7061)
  t160 = (v7057 + v7034)
  t161 = (v7076 - v7072)
  t162 = (v7092 + v7072)
  t163 = (v7061 - v7096)
  t164 = (v7117 * v5980)
  t165 = (v7496 - v7072)
  t166 = (v7504 - v7092)
  t167 = (v7025 + v7096)
  t168 = (v7512 - v7528)
  t169 = (v7109 - v7528)
  t170 = (v7520 + v7528)
  t171 = (v7538 - v7556)
  t172 = (v7546 + v7556)
  t173 = (v7576 + v7568)
  t174 = (v7802 - v7795)
  t175 = (v7804 + v7812)
  t176 = (v7822 * v7814)
  t177 = (v7795 + v7824)
  t178 = -(v7828)
  t179 = (v7840 + v7812)
  t180 = (v7814 - v7856)
  t181 = (v7860 - v7836)
  t182 = (v7856 + v7828)
  t183 = (v7884 + v7876)
  t184 = (v7921 + v5530)
  t185 = (v7929 * v7653)
  t186 = (v7943 - v7937)
  t187 = (v7953 + v7937)
  t188 = (v7955 + v7965)
  t189 = (v8049 * v7941)
  t190 = (v8039 - v8057)
  t191 = (v8031 + v8061)
  t192 = (v8061 - v8077)
  t193 = (v8081 + v8087)
  t194 = (v8095 * v5980)
  t195 = (v8087 - v8103)
  t196 = (v8115 + v8107)
  t197 = (v8107 - v8125)
  t198 = (v8137 + v8129)
  t199 = (v8159 + v8057)
  t200 = (v8167 + v8077)
  t201 = (v8175 + v8103)
  t202 = (v8183 + v8125)
  t203 = (v8207 + v8199)
  t204 = (v8209 + v6519)
  t205 = (v8393 * v8391)
  t206 = (v8399 >> 0x20)
  t207 = (v8408 >> 0x3c)
  t208 = (v8401 >> (zext<64>(extract<7:0>(v8410)) & 0x3f))
  t209 = (v8417 ^ v8395)
  t210 = (v8426 * v8391)
  t211 = (v8433 ^ v8387)
  t212 = (v8389 << 0x30)
  t213 = (v8444 | v8283)
  t214 = (v8458 * v8437)
  t215 = -(v8460)
  t216 = (v8476 * v8437)
  t217 = (v8482 ^ v8387)
  t218 = (v8484 ^ v8478)
  t219 = (v8498 * v8437)
  t220 = (v8504 - v8500)
  t221 = extract<63:56>(v2048)
  t222 = extract<55:48>(v2048)
  t223 = extract<47:40>(v2048)
  t224 = extract<39:32>(v2048)
  t225 = extract<31:24>(v2048)
  t226 = extract<23:16>(v2048)
  t227 = extract<15:8>(v2048)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2054)
  t236 = extract<55:48>(v2054)
  t237 = extract<47:40>(v2054)
  t238 = extract<39:32>(v2054)
  t239 = extract<31:24>(v2054)
  t240 = extract<23:16>(v2054)
  t241 = extract<15:8>(v2054)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2056)
  t250 = extract<55:48>(v2056)
  t251 = extract<47:40>(v2056)
  t252 = extract<39:32>(v2056)
  t253 = extract<31:24>(v2056)
  t254 = extract<23:16>(v2056)
  t255 = extract<15:8>(v2056)
  t256 = extract<63:56>(v2051)
  t257 = extract<55:48>(v2051)
  t258 = extract<47:40>(v2051)
  t259 = extract<39:32>(v2051)
  t260 = extract<31:24>(v2051)
  t261 = extract<23:16>(v2051)
  t262 = extract<15:8>(v2051)
  t263 = extract<63:56>(v2053)
  t264 = extract<55:48>(v2053)
  t265 = extract<47:40>(v2053)
  t266 = extract<39:32>(v2053)
  t267 = extract<31:24>(v2053)
  t268 = extract<23:16>(v2053)
  t269 = extract<15:8>(v2053)
  t270 = extract<63:56>(v2055)
  t271 = extract<55:48>(v2055)
  t272 = extract<47:40>(v2055)
  t273 = extract<39:32>(v2055)
  t274 = extract<31:24>(v2055)
  t275 = extract<23:16>(v2055)
  t276 = extract<15:8>(v2055)
  t277 = extract<63:56>(v2057)
  t278 = extract<55:48>(v2057)
  t279 = extract<47:40>(v2057)
  t280 = extract<39:32>(v2057)
  t281 = extract<31:24>(v2057)
  t282 = extract<23:16>(v2057)
  t283 = extract<15:8>(v2057)
  t284 = extract<63:56>(v2403)
  t285 = extract<55:48>(v2403)
  t286 = extract<47:40>(v2403)
  t287 = extract<39:32>(v2403)
  t288 = extract<31:24>(v2403)
  t289 = extract<23:16>(v2403)
  t290 = extract<15:8>(v2403)
  t291 = extract<63:56>(v2059)
  t292 = extract<55:48>(v2059)
  t293 = extract<47:40>(v2059)
  t294 = extract<39:32>(v2059)
  t295 = extract<31:24>(v2059)
  t296 = extract<23:16>(v2059)
  t297 = extract<15:8>(v2059)
  t298 = extract<63:56>(v2049)
  t299 = extract<55:48>(v2049)
  t300 = extract<47:40>(v2049)
  t301 = extract<39:32>(v2049)
  t302 = extract<31:24>(v2049)
  t303 = extract<23:16>(v2049)
  t304 = extract<15:8>(v2049)
  t305 = extract<63:56>(v3423)
  t306 = extract<55:48>(v3423)
  t307 = extract<47:40>(v3423)
  t308 = extract<39:32>(v3423)
  t309 = extract<31:24>(v3423)
  t310 = extract<23:16>(v3423)
  t311 = extract<15:8>(v3423)
  t312 = extract<63:56>(v3436)
  t313 = extract<55:48>(v3436)
  t314 = extract<47:40>(v3436)
  t315 = extract<39:32>(v3436)
  t316 = extract<31:24>(v3436)
  t317 = extract<23:16>(v3436)
  t318 = extract<15:8>(v3436)
  t319 = extract<63:56>(v3462)
  t320 = extract<55:48>(v3462)
  t321 = extract<47:40>(v3462)
  t322 = extract<39:32>(v3462)
  t323 = extract<31:24>(v3462)
  t324 = extract<23:16>(v3462)
  t325 = extract<15:8>(v3462)
  t326 = extract<63:56>(v3475)
  t327 = extract<55:48>(v3475)
  t328 = extract<47:40>(v3475)
  t329 = extract<39:32>(v3475)
  t330 = extract<31:24>(v3475)
  t331 = extract<23:16>(v3475)
  t332 = extract<15:8>(v3475)
  t333 = extract<63:56>(v3490)
  t334 = extract<55:48>(v3490)
  t335 = extract<47:40>(v3490)
  t336 = extract<39:32>(v3490)
  t337 = extract<31:24>(v3490)
  t338 = extract<23:16>(v3490)
  t339 = extract<15:8>(v3490)
  t340 = extract<63:56>(v3503)
  t341 = extract<55:48>(v3503)
  t342 = extract<47:40>(v3503)
  t343 = extract<39:32>(v3503)
  t344 = extract<31:24>(v3503)
  t345 = extract<23:16>(v3503)
  t346 = extract<15:8>(v3503)
  t347 = (v5408 - v5415)
  t348 = (0x1 & ((v5331 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v5456)
  t350 = (extract<31:0>(v5454) & v5457)
  t351 = extract<63:56>(v5501)
  t352 = extract<55:48>(v5501)
  t353 = extract<47:40>(v5501)
  t354 = extract<39:32>(v5501)
  t355 = extract<31:24>(v5500)
  t356 = extract<23:16>(v5500)
  t357 = extract<15:8>(v5500)
  t358 = extract<63:56>(v5530)
  t359 = extract<55:48>(v5530)
  t360 = extract<47:40>(v5530)
  t361 = extract<39:32>(v5530)
  t362 = extract<31:24>(v5530)
  t363 = extract<23:16>(v5530)
  t364 = extract<15:8>(v5530)
  t365 = (v5909 - v5916)
  t366 = (0x1 & ((v5837 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v5975)
  t368 = (extract<31:0>(v5933) & v5976)
  t369 = extract<63:56>(v5980)
  t370 = extract<55:48>(v5980)
  t371 = extract<47:40>(v5980)
  t372 = extract<39:32>(v5980)
  t373 = extract<31:24>(v5979)
  t374 = extract<23:16>(v5979)
  t375 = extract<15:8>(v5979)
  t376 = extract<63:56>(v6519)
  t377 = extract<55:48>(v6519)
  t378 = extract<47:40>(v6519)
  t379 = extract<39:32>(v6519)
  t380 = extract<31:24>(v6519)
  t381 = extract<23:16>(v6519)
  t382 = extract<15:8>(v6519)
  t383 = extract<63:56>(v6678)
  t384 = extract<55:48>(v6678)
  t385 = extract<47:40>(v6678)
  t386 = extract<39:32>(v6678)
  t387 = extract<31:24>(v6678)
  t388 = extract<23:16>(v6678)
  t389 = extract<15:8>(v6678)
  t390 = extract<63:56>(v6818)
  t391 = extract<55:48>(v6818)
  t392 = extract<47:40>(v6818)
  t393 = extract<39:32>(v6818)
  t394 = extract<31:24>(v6818)
  t395 = extract<23:16>(v6818)
  t396 = extract<15:8>(v6818)
  t397 = extract<63:56>(v6927)
  t398 = extract<55:48>(v6927)
  t399 = extract<47:40>(v6927)
  t400 = extract<39:32>(v6927)
  t401 = extract<31:24>(v6927)
  t402 = extract<23:16>(v6927)
  t403 = extract<15:8>(v6927)
  t404 = extract<63:56>(v7008)
  t405 = extract<55:48>(v7008)
  t406 = extract<47:40>(v7008)
  t407 = extract<39:32>(v7008)
  t408 = extract<31:24>(v7008)
  t409 = extract<23:16>(v7008)
  t410 = extract<15:8>(v7008)
  t411 = extract<63:56>(v7096)
  t412 = extract<55:48>(v7096)
  t413 = extract<47:40>(v7096)
  t414 = extract<39:32>(v7096)
  t415 = extract<31:24>(v7096)
  t416 = extract<23:16>(v7096)
  t417 = extract<15:8>(v7096)
  t418 = extract<63:56>(v7119)
  t419 = extract<55:48>(v7119)
  t420 = extract<47:40>(v7119)
  t421 = extract<39:32>(v7119)
  t422 = extract<31:24>(v7119)
  t423 = extract<23:16>(v7119)
  t424 = extract<15:8>(v7119)
  t425 = extract<63:56>(v7366)
  t426 = extract<55:48>(v7366)
  t427 = extract<47:40>(v7366)
  t428 = extract<39:32>(v7366)
  t429 = extract<31:24>(v7366)
  t430 = extract<23:16>(v7366)
  t431 = extract<15:8>(v7366)
  t432 = extract<63:56>(v6741)
  t433 = extract<55:48>(v6741)
  t434 = extract<47:40>(v6741)
  t435 = extract<39:32>(v6741)
  t436 = extract<31:24>(v6741)
  t437 = extract<23:16>(v6741)
  t438 = extract<15:8>(v6741)
  t439 = extract<63:56>(v7390)
  t440 = extract<55:48>(v7390)
  t441 = extract<47:40>(v7390)
  t442 = extract<39:32>(v7390)
  t443 = extract<31:24>(v7390)
  t444 = extract<23:16>(v7390)
  t445 = extract<15:8>(v7390)
  t446 = extract<63:56>(v7403)
  t447 = extract<55:48>(v7403)
  t448 = extract<47:40>(v7403)
  t449 = extract<39:32>(v7403)
  t450 = extract<31:24>(v7403)
  t451 = extract<23:16>(v7403)
  t452 = extract<15:8>(v7403)
  t453 = extract<63:56>(v7592)
  t454 = extract<55:48>(v7592)
  t455 = extract<47:40>(v7592)
  t456 = extract<39:32>(v7592)
  t457 = extract<31:24>(v7592)
  t458 = extract<23:16>(v7592)
  t459 = extract<15:8>(v7592)
  t460 = extract<63:56>(v7898)
  t461 = extract<55:48>(v7898)
  t462 = extract<47:40>(v7898)
  t463 = extract<39:32>(v7898)
  t464 = extract<31:24>(v7898)
  t465 = extract<23:16>(v7898)
  t466 = extract<15:8>(v7898)
  t467 = extract<63:56>(v7969)
  t468 = extract<55:48>(v7969)
  t469 = extract<47:40>(v7969)
  t470 = extract<39:32>(v7969)
  t471 = extract<31:24>(v7969)
  t472 = extract<23:16>(v7969)
  t473 = extract<15:8>(v7969)
  t474 = extract<63:56>(v8265)
  t475 = extract<55:48>(v8265)
  t476 = extract<47:40>(v8265)
  t477 = extract<39:32>(v8265)
  t478 = extract<31:24>(v8265)
  t479 = extract<23:16>(v8265)
  t480 = extract<15:8>(v8265)
  t481 = extract<63:56>(v8273)
  t482 = extract<55:48>(v8273)
  t483 = extract<47:40>(v8273)
  t484 = extract<39:32>(v8273)
  t485 = extract<31:24>(v8273)
  t486 = extract<23:16>(v8273)
  t487 = extract<15:8>(v8273)
  t488 = extract<63:56>(v8305)
  t489 = extract<55:48>(v8305)
  t490 = extract<47:40>(v8305)
  t491 = extract<39:32>(v8305)
  t492 = extract<31:24>(v8305)
  t493 = extract<23:16>(v8305)
  t494 = extract<15:8>(v8305)
  t495 = extract<63:56>(v8303)
  t496 = extract<55:48>(v8303)
  t497 = extract<47:40>(v8303)
  t498 = extract<39:32>(v8303)
  t499 = extract<31:24>(v8303)
  t500 = extract<23:16>(v8303)
  t501 = extract<15:8>(v8303)
  t502 = extract<7:0>(v8451)
  t503 = (0x2 * extract<7:0>(v8451))
  t504 = (0x3 * extract<7:0>(v8451))
  t505 = (0x4 * extract<7:0>(v8451))
  t506 = (0x5 * extract<7:0>(v8451))
  t507 = (0x6 * extract<7:0>(v8451))
  t508 = (0x7 * extract<7:0>(v8451))
  t509 = (0x8 * extract<7:0>(v8451))
  t510 = (0x9 * extract<7:0>(v8451))
  t511 = (0xa * extract<7:0>(v8451))
  t512 = (0xb * extract<7:0>(v8451))
  t513 = (0xc * extract<7:0>(v8451))
  t514 = (0xd * extract<7:0>(v8451))
  t515 = (0xe * extract<7:0>(v8451))
  t516 = (0xf * extract<7:0>(v8451))
  t517 = (0x10 * extract<7:0>(v8451))
  t518 = (0x11 * extract<7:0>(v8451))
  t519 = (0x12 * extract<7:0>(v8451))
  t520 = (0x13 * extract<7:0>(v8451))
  t521 = (0x14 * extract<7:0>(v8451))
  t522 = (0x15 * extract<7:0>(v8451))
  t523 = (0x16 * extract<7:0>(v8451))
  t524 = (0x17 * extract<7:0>(v8451))
  t525 = (0x18 * extract<7:0>(v8451))
  t526 = (0x19 * extract<7:0>(v8451))
  t527 = (0x1a * extract<7:0>(v8451))
  t528 = (0x1b * extract<7:0>(v8451))
  t529 = (0x1c * extract<7:0>(v8451))
  t530 = (0x1d * extract<7:0>(v8451))
  t531 = (0x1e * extract<7:0>(v8451))
  t532 = (0x1f * extract<7:0>(v8451))
  t533 = (0x20 * extract<7:0>(v8451))
  t534 = (0x21 * extract<7:0>(v8451))
  t535 = (0x22 * extract<7:0>(v8451))
  t536 = (0x23 * extract<7:0>(v8451))
  t537 = (0x24 * extract<7:0>(v8451))
  t538 = (0x25 * extract<7:0>(v8451))
  t539 = (0x26 * extract<7:0>(v8451))
  t540 = (0x27 * extract<7:0>(v8451))
  t541 = (0x28 * extract<7:0>(v8451))
  t542 = (0x29 * extract<7:0>(v8451))
  t543 = (0x2a * extract<7:0>(v8451))
  t544 = (0x2b * extract<7:0>(v8451))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14169e4bf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c3b982: mov rbp, rsp
    rbp = v2770;

    // 0x141c3b98c: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141c3b994: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141c3b9ae: mov r13, rcx
    r13 = v2813;

    // 0x141c3b9be: mov rsi, rdx
    rsi = v2792;

    // 0x141c3b9c1: mov r14, rdx
    r14 = v2792;

    // 0x141c3b9d2: mov rax, rsi
    rax = v2830;

    // 0x141c3b9d8: mov rdi, rax
    rdi = v2841;

    // 0x141c3b9ed: mov rax, rcx
    rax = v2819;

    // 0x141c3b9f3: add rax, rdi
    rax = v2846;

    // 0x141c3ba26: mov rsi, rax
    rsi = v2869;

    // 0x141c3ba32: mov r8, rax
    r8 = v2869;

    // 0x141c3ba62: mov r10, rax
    r10 = v2869;

    // 0x141c3ba9d: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141c3bad6: imul rcx, r13
    rcx = v3237;

    // 0x141c3bb0d: mov r10, r11
    r10 = v2794;

    // 0x141c3bb14: mov r9, rdi
    r9 = v3307;

    // 0x141c3bb17: mov rax, rsi
    rax = v3227;

    // 0x141c3bb1d: mov rdi, rax
    rdi = v3313;

    // 0x141c3bb30: imul r8, r9
    r8 = v3333;

    // 0x141c3bb34: mov r11, r9
    r11 = v3309;

    // 0x141c3bb5d: imul r9, r13
    r9 = v3374;

    // 0x141c3bb64: mov rdi, qword ptr [r12]
    rdi = v2710;

    // 0x141c3bb6f: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141c3bb78: mov rdi, qword ptr [r12 + 0x30]
    rdi = v2050;

    // 0x141c3bb8a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x141c3bb93: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x141c3bb9f: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x141c3bba7: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x141c3bbb3: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141c3bbfa: imul r8, r13
    r8 = v3556;

    // 0x141c3bc1c: mov rdi, r9
    rdi = v3488;

    // 0x141c3bc26: mov rdx, r9
    rdx = v3488;

    // 0x141c3bc3c: imul rcx, r13
    rcx = v3649;

    // 0x141c3bc58: mov rdx, rax
    rdx = v3313;

    // 0x141c3bc7e: mov r8, r11
    r8 = v3345;

    // 0x141c3bc81: imul rsi, r11
    rsi = v3695;

    // 0x141c3bc9e: imul rdx, r13
    rdx = v3752;

    // 0x141c3bcc0: mov rcx, rax
    rcx = v3313;

    // 0x141c3bcd3: imul rdx, r8
    rdx = v3813;

    // 0x141c3bd01: imul rsi, r13
    rsi = v3863;

    // 0x141c3bd15: mov rcx, rax
    rcx = v3313;

    // 0x141c3bd28: imul rdx, r8
    rdx = v3920;

    // 0x141c3bd57: imul rcx, r8
    rcx = v3989;

    // 0x141c3bd85: imul rdx, r13
    rdx = v4028;

    // 0x141c3bd9a: mov rcx, r14
    rcx = v2828;

    // 0x141c3bdab: mov rax, rcx
    rax = v4099;

    // 0x141c3bdb1: mov rsi, rax
    rsi = v4110;

    // 0x141c3bdca: sub rbx, rdi
    rbx = v3449;

    // 0x141c3bdcd: imul rbx, r13
    rbx = v4151;

    // 0x141c3bdd1: add rbx, rdi
    rbx = v4159;

    // 0x141c3bddb: mov r12, r10
    r12 = v3305;

    // 0x141c3bdff: mov r8, rdx
    r8 = v4217;

    // 0x141c3be02: add rax, rsi
    rax = v4115;

    // 0x141c3be2c: mov r14, rax
    r14 = v4223;

    // 0x141c3be33: mov rsi, rax
    rsi = v4223;

    // 0x141c3be75: mov rdx, rax
    rdx = v4223;

    // 0x141c3bef3: mov r15, r12
    r15 = v4184;

    // 0x141c3bf00: mov rbx, rdx
    rbx = v4612;

    // 0x141c3bf14: mov r8, qword ptr [rbp - 0x88]
    r8 = v3790;

    // 0x141c3bf1b: mov rdi, r8
    rdi = v4661;

    // 0x141c3bf1e: xor rdi, rdx
    rdi = v4659;

    // 0x141c3bf25: mov rcx, rdi
    rcx = v4672;

    // 0x141c3bf2c: mov rsi, rdi
    rsi = v4672;

    // 0x141c3bf54: mov rdi, r8
    rdi = v4661;

    // 0x141c3bf57: mov r10, r8
    r10 = v4661;

    // 0x141c3bf5a: xor rdi, rax
    rdi = v4722;

    // 0x141c3bf61: mov rcx, rdi
    rcx = v4735;

    // 0x141c3bf68: mov rdx, rdi
    rdx = v4735;

    // 0x141c3bf86: mov r9, r10
    r9 = v4726;

    // 0x141c3bf89: xor r9, r8
    r9 = v4782;

    // 0x141c3bf90: mov rcx, r9
    rcx = v4793;

    // 0x141c3bf97: mov rdi, r9
    rdi = v4793;

    // 0x141c3bfc2: mov r8, r10
    r8 = v4726;

    // 0x141c3bfc5: xor r8, rsi
    r8 = v4850;

    // 0x141c3bfcc: mov rcx, r8
    rcx = v4861;

    // 0x141c3bfd3: mov r9, r8
    r9 = v4861;

    // 0x141c3c001: imul r14, qword ptr [rbp - 8]
    r14 = v4703;

    // 0x141c3c023: mov r8, r10
    r8 = v4726;

    // 0x141c3c026: xor r8, rdi
    r8 = v4965;

    // 0x141c3c02d: mov rcx, r8
    rcx = v4976;

    // 0x141c3c034: mov r9, r8
    r9 = v4976;

    // 0x141c3c05f: mov rbx, rcx
    rbx = v5037;

    // 0x141c3c070: mov r13, qword ptr [rbp - 0x38]
    r13 = v3475;

    // 0x141c3c074: mov rdi, r13
    rdi = v5059;

    // 0x141c3c077: xor rdi, rsi
    rdi = t1;

    // 0x141c3c07a: imul rdi, rsi
    rdi = t2;

    // 0x141c3c07e: mov rcx, rdi
    rcx = v5070;

    // 0x141c3c081: shr rcx, 0x3c
    rcx = t3;

    // 0x141c3c085: mov rdx, rdi
    rdx = v5070;

    // 0x141c3c088: shr rdx, 0x20
    rdx = t4;

    // 0x141c3c08c: shr rdx, cl
    rdx = t5;

    // 0x141c3c099: mov r9, r13
    r9 = v5059;

    // 0x141c3c09c: xor r9, r8
    r9 = t6;

    // 0x141c3c09f: imul r9, r8
    r9 = t7;

    // 0x141c3c0a3: mov rcx, r9
    rcx = v5110;

    // 0x141c3c0a6: shr rcx, 0x3c
    rcx = t8;

    // 0x141c3c0aa: mov r10, r9
    r10 = v5110;

    // 0x141c3c0ad: shr r10, 0x20
    r10 = t9;

    // 0x141c3c0b1: shr r10, cl
    r10 = t10;

    // 0x141c3c0b4: xor rdx, rdi
    rdx = t11;

    // 0x141c3c0b7: imul rdx, rsi
    rdx = t12;

    // 0x141c3c0bb: xor r10, r9
    r10 = t13;

    // 0x141c3c0be: imul r10, r8
    r10 = t14;

    // 0x141c3c0c6: mov r14, r15
    r14 = v4628;

    // 0x141c3c0cc: mov rax, qword ptr [rbp - 0x20]
    rax = v3728;

    // 0x141c3c0e0: sub r15, r12
    r15 = v5189;

    // 0x141c3c0e3: imul r15, rcx
    r15 = v5191;

    // 0x141c3c0e7: xor r10, rdx
    r10 = t15;

    // 0x141c3c0f6: xor rdi, r10
    rdi = t16;

    // 0x141c3c0f9: setne cl
    rcx = t17;

    // 0x141c3c10d: mov r9, r13
    r9 = v5059;

    // 0x141c3c110: xor r9, r8
    r9 = t18;

    // 0x141c3c113: imul r9, r8
    r9 = t19;

    // 0x141c3c117: mov rcx, r9
    rcx = v5250;

    // 0x141c3c11a: shr rcx, 0x3c
    rcx = t20;

    // 0x141c3c11e: mov r10, r9
    r10 = v5250;

    // 0x141c3c121: shr r10, 0x20
    r10 = t21;

    // 0x141c3c125: shr r10, cl
    r10 = t22;

    // 0x141c3c128: xor r10, r9
    r10 = t23;

    // 0x141c3c12b: imul r10, r8
    r10 = t24;

    // 0x141c3c12f: xor r10, rdx
    r10 = t25;

    // 0x141c3c13e: xor rcx, r10
    rcx = t26;

    // 0x141c3c141: setne sil
    rsi = t27;

    // 0x141c3c14c: or rcx, rdi
    rcx = t28;

    // 0x141c3c14f: sete bl
    rbx = t29;

    // 0x141c3c15c: mov r8, r13
    r8 = v5059;

    // 0x141c3c15f: xor r8, rdi
    r8 = t30;

    // 0x141c3c162: imul r8, rdi
    r8 = t31;

    // 0x141c3c166: mov rcx, r8
    rcx = v5346;

    // 0x141c3c169: shr rcx, 0x3c
    rcx = t32;

    // 0x141c3c16d: mov r9, r8
    r9 = v5346;

    // 0x141c3c170: shr r9, 0x20
    r9 = t33;

    // 0x141c3c174: shr r9, cl
    r9 = t34;

    // 0x141c3c181: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4163;

    // 0x141c3c189: xor r9, r8
    r9 = t35;

    // 0x141c3c18c: imul r9, rdi
    r9 = t36;

    // 0x141c3c190: and al, bl
    rax = t37;

    // 0x141c3c192: xor r9, rdx
    r9 = t38;

    // 0x141c3c1a7: setne r8b
    r8 = t39;

    // 0x141c3c1b2: sete dil
    rdi = t40;

    // 0x141c3c1b6: mov r10, rdi
    r10 = v5452;

    // 0x141c3c1b9: movzx edi, al
    rdi = t41;

    // 0x141c3c1c6: mov r9, r13
    r9 = v5059;

    // 0x141c3c1c9: xor r9, r8
    r9 = t42;

    // 0x141c3c1cc: imul r9, r8
    r9 = t43;

    // 0x141c3c1d0: mov rcx, r9
    rcx = v5471;

    // 0x141c3c1d3: shr rcx, 0x3c
    rcx = t44;

    // 0x141c3c1d7: mov r11, r9
    r11 = v5471;

    // 0x141c3c1da: shr r11, 0x20
    r11 = t45;

    // 0x141c3c1de: shr r11, cl
    r11 = t46;

    // 0x141c3c1e1: and r10d, edi
    r10 = t47;

    // 0x141c3c1e8: xor r11, r9
    r11 = t48;

    // 0x141c3c1eb: imul r11, r8
    r11 = t49;

    // 0x141c3c1ef: xor r11, rdx
    r11 = t50;

    // 0x141c3c1f9: add r15, r12
    r15 = v5199;

    // 0x141c3c1fc: mov rax, r11
    rax = v5530;

    // 0x141c3c1ff: sub rax, r15
    rax = t51;

    // 0x141c3c20c: add r8, rax
    r8 = t52;

    // 0x141c3c20f: imul r8, r10
    r8 = t53;

    // 0x141c3c222: mov r13, r14
    r13 = v5165;

    // 0x141c3c228: add r8, r15
    r8 = t54;

    // 0x141c3c235: mov r14, qword ptr [rbp - 0x10]
    r14 = v3462;

    // 0x141c3c239: mov r9, r14
    r9 = v5611;

    // 0x141c3c23c: xor r9, rdi
    r9 = t55;

    // 0x141c3c23f: imul r9, rdi
    r9 = t56;

    // 0x141c3c243: mov rcx, r9
    rcx = v5622;

    // 0x141c3c246: shr rcx, 0x3c
    rcx = t57;

    // 0x141c3c24a: mov rdx, r9
    rdx = v5622;

    // 0x141c3c24d: shr rdx, 0x20
    rdx = t58;

    // 0x141c3c251: shr rdx, cl
    rdx = t59;

    // 0x141c3c25e: mov r11, r14
    r11 = v5611;

    // 0x141c3c261: xor r11, r10
    r11 = t60;

    // 0x141c3c264: imul r11, r10
    r11 = t61;

    // 0x141c3c268: mov rcx, r11
    rcx = v5662;

    // 0x141c3c26b: shr rcx, 0x3c
    rcx = t62;

    // 0x141c3c26f: mov rbx, r11
    rbx = v5662;

    // 0x141c3c272: shr rbx, 0x20
    rbx = t63;

    // 0x141c3c276: shr rbx, cl
    rbx = t64;

    // 0x141c3c279: xor rdx, r9
    rdx = t65;

    // 0x141c3c27c: imul rdx, rdi
    rdx = t66;

    // 0x141c3c280: xor rbx, r11
    rbx = t67;

    // 0x141c3c283: imul rbx, r10
    rbx = t68;

    // 0x141c3c287: xor rbx, rdx
    rbx = t69;

    // 0x141c3c294: xor rdi, rbx
    rdi = t70;

    // 0x141c3c2a1: mov r10, r14
    r10 = v5611;

    // 0x141c3c2a4: xor r10, r9
    r10 = t71;

    // 0x141c3c2a7: imul r10, r9
    r10 = t72;

    // 0x141c3c2ab: mov rcx, r10
    rcx = v5740;

    // 0x141c3c2ae: shr rcx, 0x3c
    rcx = t73;

    // 0x141c3c2b2: mov r11, r10
    r11 = v5740;

    // 0x141c3c2b5: shr r11, 0x20
    r11 = t74;

    // 0x141c3c2b9: shr r11, cl
    r11 = t75;

    // 0x141c3c2bc: xor r11, r10
    r11 = t76;

    // 0x141c3c2bf: imul r11, r9
    r11 = t77;

    // 0x141c3c2c3: xor r11, rdx
    r11 = t78;

    // 0x141c3c2d0: xor rcx, r11
    rcx = t79;

    // 0x141c3c2e9: sub r12, r8
    r12 = t80;

    // 0x141c3c2ec: imul r12, rsi
    r12 = v5820;

    // 0x141c3c2f0: or rcx, rdi
    rcx = t81;

    // 0x141c3c2f3: sete bl
    rbx = t82;

    // 0x141c3c300: mov r9, r14
    r9 = v5611;

    // 0x141c3c303: xor r9, rdi
    r9 = t83;

    // 0x141c3c306: imul r9, rdi
    r9 = t84;

    // 0x141c3c30a: mov rcx, r9
    rcx = v5852;

    // 0x141c3c30d: shr rcx, 0x3c
    rcx = t85;

    // 0x141c3c311: mov r10, r9
    r10 = v5852;

    // 0x141c3c314: shr r10, 0x20
    r10 = t86;

    // 0x141c3c318: shr r10, cl
    r10 = t87;

    // 0x141c3c325: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3951;

    // 0x141c3c329: mov r11b, byte ptr [rbp - 0x40]
    r11 = t88;

    // 0x141c3c331: xor r10, r9
    r10 = t89;

    // 0x141c3c334: imul r10, rdi
    r10 = t90;

    // 0x141c3c338: and al, bl
    rax = t91;

    // 0x141c3c33a: xor r10, rdx
    r10 = t92;

    // 0x141c3c34c: sete sil
    rsi = t93;

    // 0x141c3c35a: mov r10, r14
    r10 = v5611;

    // 0x141c3c35d: xor r10, r9
    r10 = t94;

    // 0x141c3c360: imul r10, r9
    r10 = t95;

    // 0x141c3c364: mov rcx, r10
    rcx = v5946;

    // 0x141c3c367: shr rcx, 0x3c
    rcx = t96;

    // 0x141c3c36b: mov rdi, r10
    rdi = v5946;

    // 0x141c3c36e: shr rdi, 0x20
    rdi = t97;

    // 0x141c3c372: shr rdi, cl
    rdi = t98;

    // 0x141c3c375: movzx eax, al
    rax = t99;

    // 0x141c3c378: and esi, eax
    rsi = t100;

    // 0x141c3c37a: mov rax, rsi
    rax = v5980;

    // 0x141c3c381: xor rdi, r10
    rdi = t101;

    // 0x141c3c384: imul rdi, r9
    rdi = t102;

    // 0x141c3c388: xor rdi, rdx
    rdi = t103;

    // 0x141c3c38b: sub rdi, r8
    rdi = t104;

    // 0x141c3c38e: sub rdi, r12
    rdi = t105;

    // 0x141c3c39b: mov r15, qword ptr [rbp - 0x48]
    r15 = v3516;

    // 0x141c3c39f: mov r10, r15
    r10 = v6036;

    // 0x141c3c3a2: xor r10, rdx
    r10 = v6034;

    // 0x141c3c3a9: mov rcx, r10
    rcx = v6047;

    // 0x141c3c3b0: mov r9, r10
    r9 = v6047;

    // 0x141c3c3c4: add rsi, rdi
    rsi = t106;

    // 0x141c3c3d8: mov r10, r15
    r10 = v6036;

    // 0x141c3c3db: xor r10, rdi
    r10 = v6097;

    // 0x141c3c3e2: mov rcx, r10
    rcx = v6108;

    // 0x141c3c3e9: mov rdx, r10
    rdx = v6108;

    // 0x141c3c414: mov r9, r15
    r9 = v6036;

    // 0x141c3c417: xor r9, rdi
    r9 = v6164;

    // 0x141c3c41e: mov rcx, r9
    rcx = v6175;

    // 0x141c3c425: mov r11, r9
    r11 = v6175;

    // 0x141c3c446: imul rsi, rax
    rsi = t107;

    // 0x141c3c44d: mov rax, qword ptr [rbp - 8]
    rax = v2815;

    // 0x141c3c453: lea rdi, [r12 + rsi]
    rdi = t108;

    // 0x141c3c457: add rdi, r8
    rdi = t109;

    // 0x141c3c464: sub r9, rdi
    r9 = t110;

    // 0x141c3c46f: imul r9, r11
    r9 = v6258;

    // 0x141c3c483: mov r11, r15
    r11 = v6036;

    // 0x141c3c486: xor r11, r10
    r11 = v6292;

    // 0x141c3c48d: mov rcx, r11
    rcx = v6303;

    // 0x141c3c494: mov r14, r11
    r14 = v6303;

    // 0x141c3c4c6: mov r14, r15
    r14 = v6036;

    // 0x141c3c4c9: xor r14, r10
    r14 = v6376;

    // 0x141c3c4d0: mov rcx, r14
    rcx = v6387;

    // 0x141c3c4d7: mov r11, r14
    r11 = v6387;

    // 0x141c3c4e4: mov rbx, rax
    rbx = v6374;

    // 0x141c3c4f3: sub r11, r8
    r11 = t111;

    // 0x141c3c4f6: sub r11, r12
    r11 = t112;

    // 0x141c3c4f9: sub r11, rsi
    r11 = t113;

    // 0x141c3c4fc: sub r11, r9
    r11 = t114;

    // 0x141c3c509: add rax, r11
    rax = t115;

    // 0x141c3c50c: add rdi, qword ptr [rbp - 0x98]
    rdi = t116;

    // 0x141c3c513: add rdi, r9
    rdi = t117;

    // 0x141c3c520: add rcx, rdi
    rcx = t118;

    // 0x141c3c527: mov r15, rbx
    r15 = v6420;

    // 0x141c3c52a: add rcx, rax
    rcx = v6505;

    // 0x141c3c53b: mov rax, qword ptr [rbp - 0x28]
    rax = v3423;

    // 0x141c3c53f: imul r9, rax
    r9 = t119;

    // 0x141c3c543: mov r8, qword ptr [rbp - 0x38]
    r8 = v3475;

    // 0x141c3c547: sub rax, r8
    rax = t120;

    // 0x141c3c54a: mov r10, qword ptr [rbp - 0x80]
    r10 = v5037;

    // 0x141c3c54e: mov rsi, r10
    rsi = v6556;

    // 0x141c3c551: mov r11, qword ptr [rbp - 0x78]
    r11 = v5171;

    // 0x141c3c555: or rsi, r11
    rsi = v6560;

    // 0x141c3c55c: imul rsi, rax
    rsi = v6548;

    // 0x141c3c560: add r8, rsi
    r8 = t121;

    // 0x141c3c563: sub r9, r8
    r9 = t122;

    // 0x141c3c566: mov rbx, qword ptr [rbp - 0x30]
    rbx = v5501;

    // 0x141c3c56a: imul r9, rbx
    r9 = t123;

    // 0x141c3c56e: add rsi, r9
    rsi = t124;

    // 0x141c3c571: mov rdi, r13
    rdi = v5597;

    // 0x141c3c57c: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3661;

    // 0x141c3c586: sub rax, rsi
    rax = t125;

    // 0x141c3c589: sub rdx, r8
    rdx = t126;

    // 0x141c3c58c: sub rdx, r9
    rdx = t127;

    // 0x141c3c58f: add r9, r8
    r9 = t128;

    // 0x141c3c592: mov r13, qword ptr [rbp - 0x10]
    r13 = v5980;

    // 0x141c3c596: mov r14, qword ptr [rbp - 0x20]
    r14 = v5805;

    // 0x141c3c59a: or r13, r14
    r13 = t129;

    // 0x141c3c59d: mov rcx, rax
    rcx = v6642;

    // 0x141c3c5a0: imul rcx, r13
    rcx = t130;

    // 0x141c3c5a4: sub rdx, rcx
    rdx = t131;

    // 0x141c3c5a7: sub rax, rcx
    rax = t132;

    // 0x141c3c5aa: add r9, rcx
    r9 = t133;

    // 0x141c3c5ad: mov r12, qword ptr [rbp - 0x18]
    r12 = v6266;

    // 0x141c3c5b1: imul rdx, r12
    rdx = v6691;

    // 0x141c3c5b5: sub rax, rdx
    rax = t134;

    // 0x141c3c5b8: add r9, rdx
    r9 = t135;

    // 0x141c3c5bf: add r9, rax
    r9 = v6729;

    // 0x141c3c5cf: mov r8, rdi
    r8 = v6614;

    // 0x141c3c5d9: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3436;

    // 0x141c3c5dd: sub rsi, rax
    rsi = t136;

    // 0x141c3c5ea: add rsi, rcx
    rsi = t137;

    // 0x141c3c5ed: mov rdx, r11
    rdx = v6560;

    // 0x141c3c5f0: or rdx, rbx
    rdx = t138;

    // 0x141c3c5f3: or rdx, r13
    rdx = t139;

    // 0x141c3c5fa: or rdx, r10
    rdx = v6800;

    // 0x141c3c601: imul rdx, rsi
    rdx = t140;

    // 0x141c3c605: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3449;

    // 0x141c3c609: sub rdi, rdx
    rdi = t141;

    // 0x141c3c60c: sub rdi, rax
    rdi = t142;

    // 0x141c3c60f: add rdi, rcx
    rdi = t143;

    // 0x141c3c612: imul rdi, r12
    rdi = v6858;

    // 0x141c3c616: sub rsi, rdi
    rsi = t144;

    // 0x141c3c619: sub rsi, rdx
    rsi = t145;

    // 0x141c3c61c: add rdx, rax
    rdx = t146;

    // 0x141c3c61f: add rdx, rdi
    rdx = t147;

    // 0x141c3c62c: add rax, rdx
    rax = t148;

    // 0x141c3c637: add rax, rsi
    rax = v6904;

    // 0x141c3c63e: mov rax, qword ptr [rbp - 0x70]
    rax = v3275;

    // 0x141c3c642: or rax, r12
    rax = v6715;

    // 0x141c3c645: or rax, qword ptr [rbp - 0xb8]
    rax = t149;

    // 0x141c3c64c: or rax, qword ptr [rbp - 0xc0]
    rax = t150;

    // 0x141c3c653: or rax, qword ptr [rbp - 0xb0]
    rax = t151;

    // 0x141c3c65a: or rax, r13
    rax = t152;

    // 0x141c3c65d: or rax, r15
    rax = v6976;

    // 0x141c3c660: mov rcx, rax
    rcx = v6983;

    // 0x141c3c66d: imul rax, rcx
    rax = t153;

    // 0x141c3c67b: add rcx, rax
    rcx = t154;

    // 0x141c3c67e: imul rcx, qword ptr [rbp - 0x58]
    rcx = t155;

    // 0x141c3c6af: mov rax, qword ptr [rbp - 0x68]
    rax = v3490;

    // 0x141c3c6b3: imul r8, rax
    r8 = t156;

    // 0x141c3c6b7: lea r12, [rcx + rax]
    r12 = t157;

    // 0x141c3c6bb: mov r13, qword ptr [rbp - 0x28]
    r13 = v6562;

    // 0x141c3c6bf: or r13, rbx
    r13 = t158;

    // 0x141c3c6c2: imul r13, r12
    r13 = t159;

    // 0x141c3c6c6: add r8, rcx
    r8 = t160;

    // 0x141c3c6c9: sub r8, r13
    r8 = t161;

    // 0x141c3c6cc: imul r8, r14
    r8 = v7084;

    // 0x141c3c6d0: lea rax, [r8 + r13]
    rax = t162;

    // 0x141c3c6d8: sub r12, rax
    r12 = t163;

    // 0x141c3c6db: mov rax, r12
    rax = v7109;

    // 0x141c3c6de: imul rax, qword ptr [rbp - 0x10]
    rax = t164;

    // 0x141c3c6e7: mov r14, qword ptr [rbp - 0x90]
    r14 = v3661;

    // 0x141c3c6f8: mov rcx, r14
    rcx = v7134;

    // 0x141c3c72e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v4067;

    // 0x141c3c735: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4930;

    // 0x141c3c761: or r14, rax
    r14 = v7279;

    // 0x141c3c784: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v2673;

    // 0x141c3c78b: mov rdx, qword ptr [rbp - 8]
    rdx = v6519;

    // 0x141c3c796: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6927;

    // 0x141c3c79e: mov rdx, qword ptr [rbp - 0x50]
    rdx = v7008;

    // 0x141c3c7d0: add r14, qword ptr [rbp - 0x58]
    r14 = v7034;

    // 0x141c3c7d8: add r14, rax
    r14 = v7481;

    // 0x141c3c7db: sub r14, r13
    r14 = t165;

    // 0x141c3c7de: sub r14, r8
    r14 = t166;

    // 0x141c3c7e1: add r15, qword ptr [rbp - 0x70]
    r15 = t167;

    // 0x141c3c7e5: mov rax, qword ptr [rbp - 0x68]
    rax = v7119;

    // 0x141c3c7e9: sub r14, rax
    r14 = t168;

    // 0x141c3c7ec: sub r12, rax
    r12 = t169;

    // 0x141c3c7ef: add r15, rax
    r15 = t170;

    // 0x141c3c7f2: mov r10, qword ptr [rbp - 0x18]
    r10 = v6266;

    // 0x141c3c7f6: imul r14, r10
    r14 = v7530;

    // 0x141c3c7fa: sub r12, r14
    r12 = t171;

    // 0x141c3c7fd: add r15, r14
    r15 = t172;

    // 0x141c3c80a: add rax, r15
    rax = t173;

    // 0x141c3c80d: mov r11, qword ptr [rbp - 0x40]
    r11 = v6517;

    // 0x141c3c815: add rax, r12
    rax = v7578;

    // 0x141c3c829: mov rax, qword ptr [rbp - 0xf0]
    rax = v2828;

    // 0x141c3c834: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4612;

    // 0x141c3c83e: mov r8, qword ptr [rbp - 0x28]
    r8 = v6562;

    // 0x141c3c842: imul r8, rax
    r8 = v7621;

    // 0x141c3c849: sub rcx, rdx
    rcx = v7615;

    // 0x141c3c84c: mov rsi, rdx
    rsi = v7635;

    // 0x141c3c84f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5501;

    // 0x141c3c857: add r8, rcx
    r8 = v7631;

    // 0x141c3c867: mov r9, qword ptr [rbp - 0xa8]
    r9 = v6614;

    // 0x141c3c871: sub rdx, rsi
    rdx = v7679;

    // 0x141c3c874: add rsi, rcx
    rsi = v7655;

    // 0x141c3c877: sub rdx, rcx
    rdx = v7686;

    // 0x141c3c87a: mov r8, qword ptr [rbp - 0x48]
    r8 = v6678;

    // 0x141c3c882: sub rdx, r8
    rdx = v7702;

    // 0x141c3c892: add rsi, r8
    rsi = v7712;

    // 0x141c3c895: sub rax, r8
    rax = v7667;

    // 0x141c3c898: imul rcx, r10
    rcx = v7726;

    // 0x141c3c89c: add rsi, rcx
    rsi = v7750;

    // 0x141c3c8a6: add rax, rsi
    rax = v7754;

    // 0x141c3c8bd: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3503;

    // 0x141c3c8c4: sub rdx, rax
    rdx = t174;

    // 0x141c3c8d1: add rdx, rcx
    rdx = t175;

    // 0x141c3c8d4: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6818;

    // 0x141c3c8d8: imul rsi, rdx
    rsi = t176;

    // 0x141c3c8dc: add rax, rsi
    rax = t177;

    // 0x141c3c8df: mov r8, rsi
    r8 = v7824;

    // 0x141c3c8e2: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3790;

    // 0x141c3c8e9: sub rsi, rax
    rsi = t178;

    // 0x141c3c8ec: add rsi, rcx
    rsi = t179;

    // 0x141c3c8ef: imul rsi, r10
    rsi = v7848;

    // 0x141c3c8f3: sub rdx, rsi
    rdx = t180;

    // 0x141c3c8f6: sub rdx, r8
    rdx = t181;

    // 0x141c3c8f9: add rsi, rax
    rsi = t182;

    // 0x141c3c906: add rax, rsi
    rax = t183;

    // 0x141c3c90d: add rax, rdx
    rax = v7886;

    // 0x141c3c921: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3410;

    // 0x141c3c92b: add rax, qword ptr [rbp - 0xd0]
    rax = t184;

    // 0x141c3c932: imul rax, rdi
    rax = t185;

    // 0x141c3c936: mov r9, rdi
    r9 = v7653;

    // 0x141c3c943: sub rcx, rax
    rcx = t186;

    // 0x141c3c950: add rdx, rax
    rdx = t187;

    // 0x141c3c953: mov r8, qword ptr [rbp - 0x20]
    r8 = v5805;

    // 0x141c3c957: imul rcx, r8
    rcx = v7945;

    // 0x141c3c95b: add rdx, rcx
    rdx = t188;

    // 0x141c3c96f: imul rax, r8
    rax = v7988;

    // 0x141c3c994: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5037;

    // 0x141c3c9a6: lea rcx, [rdx + rax]
    rcx = v8031;

    // 0x141c3c9aa: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8033;

    // 0x141c3c9bf: imul rsi, r9
    rsi = t189;

    // 0x141c3c9c3: sub rdx, rsi
    rdx = t190;

    // 0x141c3c9c6: add rax, rdx
    rax = t191;

    // 0x141c3c9c9: imul rax, r8
    rax = v8069;

    // 0x141c3c9db: sub rdx, rax
    rdx = t192;

    // 0x141c3c9de: add r8, rdx
    r8 = t193;

    // 0x141c3c9e1: imul r8, qword ptr [rbp - 0x10]
    r8 = t194;

    // 0x141c3c9e6: sub rdx, r8
    rdx = t195;

    // 0x141c3c9f3: add r9, rdx
    r9 = t196;

    // 0x141c3c9f6: imul r9, r10
    r9 = v8117;

    // 0x141c3c9fa: sub rdx, r9
    rdx = t197;

    // 0x141c3ca07: add r10, rdx
    r10 = t198;

    // 0x141c3ca0e: add rdi, qword ptr [rbp - 0xa0]
    rdi = v3488;

    // 0x141c3ca18: add rdi, rsi
    rdi = t199;

    // 0x141c3ca1b: add rdi, rax
    rdi = t200;

    // 0x141c3ca1e: add rdi, r8
    rdi = t201;

    // 0x141c3ca21: add rdi, r9
    rdi = t202;

    // 0x141c3ca24: add rdi, r10
    rdi = v8191;

    // 0x141c3ca31: add rax, rdi
    rax = t203;

    // 0x141c3ca34: add rax, qword ptr [rbp - 8]
    rax = t204;

    // 0x141c3ca38: mov r12, rbx
    r12 = v7364;

    // 0x141c3ca42: pop rbp
    rbp = v2057;

    // 0x140390b23: mov rsp, r12
    rsp = v8225;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6741;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7390;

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
    r9 = v7592;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7774;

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
    rdx = v7898;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8259;

    // 0x14014ff7b: mov rax, rcx
    rax = v8253;

    // 0x14014ff88: mov r10, rsi
    r10 = v8387;

    // 0x14014ff8b: imul r10, r8
    r10 = t205;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8395;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t206;

    // 0x14014ff96: mov rcx, r10
    rcx = v8395;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t207;

    // 0x14014ff9d: shr rbx, cl
    rbx = t208;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8309;

    // 0x14014ffa3: xor rbx, r10
    rbx = t209;

    // 0x14014ffa6: imul rbx, r8
    rbx = t210;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t211;

    // 0x14014ffad: shl rax, 0x30
    rax = t212;

    // 0x14014ffb1: or rax, r9
    rax = t213;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t214;

    // 0x14014ffc9: neg rcx
    rcx = t215;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t216;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t217;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t218;

    // 0x14014fff8: imul rdx, rbx
    rdx = t219;

    // 0x140150003: sub r9, rdx
    r9 = t220;

    // 0x140150006: mov rdx, rax
    rdx = v8451;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t221;
    *(uint8_t*)0x7fff001fee4e = t222;
    *(uint8_t*)0x7fff001fee4d = t223;
    *(uint8_t*)0x7fff001fee4c = t224;
    *(uint8_t*)0x7fff001fee4b = t225;
    *(uint8_t*)0x7fff001fee4a = t226;
    *(uint8_t*)0x7fff001fee49 = t227;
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
    *(uint8_t*)0x7fff001fee77 = t228;
    *(uint8_t*)0x7fff001fee76 = t229;
    *(uint8_t*)0x7fff001fee75 = t230;
    *(uint8_t*)0x7fff001fee74 = t231;
    *(uint8_t*)0x7fff001fee73 = t232;
    *(uint8_t*)0x7fff001fee72 = t233;
    *(uint8_t*)0x7fff001fee71 = t234;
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
    *(uint8_t*)0x7fff001fee97 = t235;
    *(uint8_t*)0x7fff001fee96 = t236;
    *(uint8_t*)0x7fff001fee95 = t237;
    *(uint8_t*)0x7fff001fee94 = t238;
    *(uint8_t*)0x7fff001fee93 = t239;
    *(uint8_t*)0x7fff001fee92 = t240;
    *(uint8_t*)0x7fff001fee91 = t241;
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
    *(uint8_t*)0x7fff001feecf = t242;
    *(uint8_t*)0x7fff001feece = t243;
    *(uint8_t*)0x7fff001feecd = t244;
    *(uint8_t*)0x7fff001feecc = t245;
    *(uint8_t*)0x7fff001feecb = t246;
    *(uint8_t*)0x7fff001feeca = t247;
    *(uint8_t*)0x7fff001feec9 = t248;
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
    *(uint8_t*)0x7fff001fee27 = t249;
    *(uint8_t*)0x7fff001fee26 = t250;
    *(uint8_t*)0x7fff001fee25 = t251;
    *(uint8_t*)0x7fff001fee24 = t252;
    *(uint8_t*)0x7fff001fee23 = t253;
    *(uint8_t*)0x7fff001fee22 = t254;
    *(uint8_t*)0x7fff001fee21 = t255;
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
    *(uint8_t*)0x7fff001fef2f = t256;
    *(uint8_t*)0x7fff001fef2e = t257;
    *(uint8_t*)0x7fff001fef2d = t258;
    *(uint8_t*)0x7fff001fef2c = t259;
    *(uint8_t*)0x7fff001fef2b = t260;
    *(uint8_t*)0x7fff001fef2a = t261;
    *(uint8_t*)0x7fff001fef29 = t262;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t263;
    *(uint8_t*)0x7fff001fef3e = t264;
    *(uint8_t*)0x7fff001fef3d = t265;
    *(uint8_t*)0x7fff001fef3c = t266;
    *(uint8_t*)0x7fff001fef3b = t267;
    *(uint8_t*)0x7fff001fef3a = t268;
    *(uint8_t*)0x7fff001fef39 = t269;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t270;
    *(uint8_t*)0x7fff001fef46 = t271;
    *(uint8_t*)0x7fff001fef45 = t272;
    *(uint8_t*)0x7fff001fef44 = t273;
    *(uint8_t*)0x7fff001fef43 = t274;
    *(uint8_t*)0x7fff001fef42 = t275;
    *(uint8_t*)0x7fff001fef41 = t276;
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
    *(uint8_t*)0x7fff001fef67 = t277;
    *(uint8_t*)0x7fff001fef66 = t278;
    *(uint8_t*)0x7fff001fef65 = t279;
    *(uint8_t*)0x7fff001fef64 = t280;
    *(uint8_t*)0x7fff001fef63 = t281;
    *(uint8_t*)0x7fff001fef62 = t282;
    *(uint8_t*)0x7fff001fef61 = t283;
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
    *(uint8_t*)0x7fff001fef97 = t284;
    *(uint8_t*)0x7fff001fef96 = t285;
    *(uint8_t*)0x7fff001fef95 = t286;
    *(uint8_t*)0x7fff001fef94 = t287;
    *(uint8_t*)0x7fff001fef93 = t288;
    *(uint8_t*)0x7fff001fef92 = t289;
    *(uint8_t*)0x7fff001fef91 = t290;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t291;
    *(uint8_t*)0x7fff001fef9e = t292;
    *(uint8_t*)0x7fff001fef9d = t293;
    *(uint8_t*)0x7fff001fef9c = t294;
    *(uint8_t*)0x7fff001fef9b = t295;
    *(uint8_t*)0x7fff001fef9a = t296;
    *(uint8_t*)0x7fff001fef99 = t297;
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
    *(uint8_t*)0x7fff001fefb7 = t298;
    *(uint8_t*)0x7fff001fefb6 = t299;
    *(uint8_t*)0x7fff001fefb5 = t300;
    *(uint8_t*)0x7fff001fefb4 = t301;
    *(uint8_t*)0x7fff001fefb3 = t302;
    *(uint8_t*)0x7fff001fefb2 = t303;
    *(uint8_t*)0x7fff001fefb1 = t304;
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

    // 0x140447a50: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14169e4d0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14169e4e1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c3b981: push rbp
    *(uint8_t*)0x7fff001fee37 = t277;
    *(uint8_t*)0x7fff001fee36 = t278;
    *(uint8_t*)0x7fff001fee35 = t279;
    *(uint8_t*)0x7fff001fee34 = t280;
    *(uint8_t*)0x7fff001fee33 = t281;
    *(uint8_t*)0x7fff001fee32 = t282;
    *(uint8_t*)0x7fff001fee31 = t283;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c3b9a8: cmp r11, rax
    *(bytes<0>*)<sym> = 0x10ff10e094833e1a;

    // 0x141c3ba42: cmp r10d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ba48: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x2765797;

    // 0x141c3ba87: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3ba97: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3baaa: cmp esi, edi
    *(bytes<0>*)<sym> = 0x646bda3;

    // 0x141c3baf3: cmp r11, rax
    *(bytes<0>*)<sym> = 0x55d4d2c352351313;

    // 0x141c3bafa: mov qword ptr [rbp - 0x70], rdi
    *(uint64_t*)0x7fff001fedc0 = v3275;

    // 0x141c3bb0a: cmp r11, rax
    *(bytes<0>*)<sym> = 0x55d4d2c352351314;

    // 0x141c3bb68: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x4d;
    *(uint8_t*)0x7fff001fed9e = 0x2e;
    *(uint8_t*)0x7fff001fed9d = 0xe6;
    *(uint8_t*)0x7fff001fed9c = 0x58;
    *(uint8_t*)0x7fff001fed9b = 0xe9;
    *(uint8_t*)0x7fff001fed9a = 0x95;
    *(uint8_t*)0x7fff001fed99 = 0x27;
    *(uint64_t*)0x7fff001fed98 = v3410;

    // 0x141c3bb74: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t305;
    *(uint8_t*)0x7fff001fee0e = t306;
    *(uint8_t*)0x7fff001fee0d = t307;
    *(uint8_t*)0x7fff001fee0c = t308;
    *(uint8_t*)0x7fff001fee0b = t309;
    *(uint8_t*)0x7fff001fee0a = t310;
    *(uint8_t*)0x7fff001fee09 = t311;
    *(uint64_t*)0x7fff001fee08 = v3423;

    // 0x141c3bb7d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t312;
    *(uint8_t*)0x7fff001fedd6 = t313;
    *(uint8_t*)0x7fff001fedd5 = t314;
    *(uint8_t*)0x7fff001fedd4 = t315;
    *(uint8_t*)0x7fff001fedd3 = t316;
    *(uint8_t*)0x7fff001fedd2 = t317;
    *(uint8_t*)0x7fff001fedd1 = t318;
    *(uint64_t*)0x7fff001fedd0 = v3436;

    // 0x141c3bb86: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3449;

    // 0x141c3bb8f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t319;
    *(uint8_t*)0x7fff001fee26 = t320;
    *(uint8_t*)0x7fff001fee25 = t321;
    *(uint8_t*)0x7fff001fee24 = t322;
    *(uint8_t*)0x7fff001fee23 = t323;
    *(uint8_t*)0x7fff001fee22 = t324;
    *(uint8_t*)0x7fff001fee21 = t325;
    *(uint64_t*)0x7fff001fee20 = v3462;

    // 0x141c3bb9b: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t326;
    *(uint8_t*)0x7fff001fedfe = t327;
    *(uint8_t*)0x7fff001fedfd = t328;
    *(uint8_t*)0x7fff001fedfc = t329;
    *(uint8_t*)0x7fff001fedfb = t330;
    *(uint8_t*)0x7fff001fedfa = t331;
    *(uint8_t*)0x7fff001fedf9 = t332;
    *(uint64_t*)0x7fff001fedf8 = v3475;

    // 0x141c3bbaf: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t333;
    *(uint8_t*)0x7fff001fedce = t334;
    *(uint8_t*)0x7fff001fedcd = t335;
    *(uint8_t*)0x7fff001fedcc = t336;
    *(uint8_t*)0x7fff001fedcb = t337;
    *(uint8_t*)0x7fff001fedca = t338;
    *(uint8_t*)0x7fff001fedc9 = t339;
    *(uint64_t*)0x7fff001fedc8 = v3490;

    // 0x141c3bbbb: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t340;
    *(uint8_t*)0x7fff001fed3e = t341;
    *(uint8_t*)0x7fff001fed3d = t342;
    *(uint8_t*)0x7fff001fed3c = t343;
    *(uint8_t*)0x7fff001fed3b = t344;
    *(uint8_t*)0x7fff001fed3a = t345;
    *(uint8_t*)0x7fff001fed39 = t346;
    *(uint64_t*)0x7fff001fed38 = v3503;

    // 0x141c3bbc6: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3516;

    // 0x141c3bc0b: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff05f = 0x0;
    *(uint8_t*)0x7fff001ff05e = 0x0;
    *(uint8_t*)0x7fff001ff05d = 0x0;
    *(uint8_t*)0x7fff001ff05c = 0x0;
    *(uint8_t*)0x7fff001ff05b = 0x0;
    *(uint8_t*)0x7fff001ff05a = 0x0;
    *(uint8_t*)0x7fff001ff059 = 0x0;
    *(uint64_t*)0x7fff001ff058 = v3586;

    // 0x141c3bc1f: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x1;
    *(uint8_t*)0x7fff001fed93 = 0x40;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x3d;
    *(uint64_t*)0x7fff001fed90 = v3488;

    // 0x141c3bc44: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3661;

    // 0x141c3bcd7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3728;

    // 0x141c3bd2c: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3162;

    // 0x141c3bd36: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3951;

    // 0x141c3bd81: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v2815;

    // 0x141c3bd8c: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x65;
    *(uint8_t*)0x7fff001fed56 = 0x90;
    *(uint8_t*)0x7fff001fed55 = 0x78;
    *(uint8_t*)0x7fff001fed54 = 0x2;
    *(uint8_t*)0x7fff001fed53 = 0x4d;
    *(uint8_t*)0x7fff001fed52 = 0x31;
    *(uint8_t*)0x7fff001fed51 = 0x69;
    *(uint64_t*)0x7fff001fed50 = v4067;

    // 0x141c3bd93: mov qword ptr [rbp - 0xf0], r14
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2828;

    // 0x141c3bdbc: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x141c3bdc3: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3790;

    // 0x141c3bdd4: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v4163;

    // 0x141c3be43: cmp edi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be4c: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be8c: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3be9c: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3bea8: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3beb4: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3bf03: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x80;
    *(uint8_t*)0x7fff001fed5e = 0x1d;
    *(uint8_t*)0x7fff001fed5d = 0xd0;
    *(uint8_t*)0x7fff001fed5c = 0x40;
    *(uint8_t*)0x7fff001fed5b = 0xc4;
    *(uint8_t*)0x7fff001fed5a = 0x71;
    *(uint8_t*)0x7fff001fed59 = 0xb1;
    *(uint64_t*)0x7fff001fed58 = v4612;

    // 0x141c3c009: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4930;

    // 0x141c3c052: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf201c3b4e945cc46;

    // 0x141c3c062: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5037;

    // 0x141c3c0d2: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5171;

    // 0x141c3c0fc: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5226;

    // 0x141c3c145: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5313;

    // 0x141c3c185: mov qword ptr [rcx + r11], rsi
    *(uint8_t*)0x7fff001ff057 = 0x0;
    *(uint8_t*)0x7fff001ff056 = 0x0;
    *(uint8_t*)0x7fff001ff055 = 0x60;
    *(uint8_t*)0x7fff001ff054 = 0x0;
    *(uint8_t*)0x7fff001ff053 = 0x0;
    *(uint8_t*)0x7fff001ff052 = 0x0;
    *(uint8_t*)0x7fff001ff051 = 0x4;
    *(uint64_t*)0x7fff001ff050 = v5377;

    // 0x141c3c1a4: cmp r9, rcx
    *(bytes<0>*)<sym> = t347;

    // 0x141c3c1ab: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5439;

    // 0x141c3c1b9: movzx edi, al
    *(bytes<0>*)<sym> = t348;
    *(bytes<0>*)<sym> = t349;

    // 0x141c3c1e1: and r10d, edi
    *(bytes<0>*)<sym> = t350;

    // 0x141c3c1e4: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t351;
    *(uint8_t*)0x7fff001fee06 = t352;
    *(uint8_t*)0x7fff001fee05 = t353;
    *(uint8_t*)0x7fff001fee04 = t354;
    *(uint8_t*)0x7fff001fee03 = t355;
    *(uint8_t*)0x7fff001fee02 = t356;
    *(uint8_t*)0x7fff001fee01 = t357;
    *(uint64_t*)0x7fff001fee00 = v5501;

    // 0x141c3c1f2: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t358;
    *(uint8_t*)0x7fff001fed66 = t359;
    *(uint8_t*)0x7fff001fed65 = t360;
    *(uint8_t*)0x7fff001fed64 = t361;
    *(uint8_t*)0x7fff001fed63 = t362;
    *(uint8_t*)0x7fff001fed62 = t363;
    *(uint8_t*)0x7fff001fed61 = t364;
    *(uint64_t*)0x7fff001fed60 = v5530;

    // 0x141c3c21f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x20161a002785a162;

    // 0x141c3c2db: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5805;

    // 0x141c3c32d: mov byte ptr [rcx + rsi], r11b
    *(uint8_t*)0x7fff001fed30 = 0x52;

    // 0x141c3c349: cmp r10, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x141c3c375: movzx eax, al
    *(bytes<0>*)<sym> = t366;
    *(bytes<0>*)<sym> = t367;

    // 0x141c3c378: and esi, eax
    *(bytes<0>*)<sym> = t368;

    // 0x141c3c37d: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t369;
    *(uint8_t*)0x7fff001fee26 = t370;
    *(uint8_t*)0x7fff001fee25 = t371;
    *(uint8_t*)0x7fff001fee24 = t372;
    *(uint8_t*)0x7fff001fee23 = t373;
    *(uint8_t*)0x7fff001fee22 = t374;
    *(uint8_t*)0x7fff001fee21 = t375;
    *(uint64_t*)0x7fff001fee20 = v5980;

    // 0x141c3c46b: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6266;

    // 0x141c3c4b6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x3641d462852cabde;

    // 0x141c3c52d: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t376;
    *(uint8_t*)0x7fff001fee2e = t377;
    *(uint8_t*)0x7fff001fee2d = t378;
    *(uint8_t*)0x7fff001fee2c = t379;
    *(uint8_t*)0x7fff001fee2b = t380;
    *(uint8_t*)0x7fff001fee2a = t381;
    *(uint8_t*)0x7fff001fee29 = t382;
    *(uint64_t*)0x7fff001fee28 = v6519;

    // 0x141c3c558: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6562;

    // 0x141c3c5d2: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0xac;
    *(uint8_t*)0x7fff001fed8e = 0xd8;
    *(uint8_t*)0x7fff001fed8d = 0x76;
    *(uint8_t*)0x7fff001fed8c = 0x45;
    *(uint8_t*)0x7fff001fed8b = 0xd6;
    *(uint8_t*)0x7fff001fed8a = 0x7e;
    *(uint8_t*)0x7fff001fed89 = 0x67;
    *(uint64_t*)0x7fff001fed88 = v6614;

    // 0x141c3c5f6: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t383;
    *(uint8_t*)0x7fff001fedee = t384;
    *(uint8_t*)0x7fff001feded = t385;
    *(uint8_t*)0x7fff001fedec = t386;
    *(uint8_t*)0x7fff001fedeb = t387;
    *(uint8_t*)0x7fff001fedea = t388;
    *(uint8_t*)0x7fff001fede9 = t389;
    *(uint64_t*)0x7fff001fede8 = v6678;

    // 0x141c3c5fd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t390;
    *(uint8_t*)0x7fff001fedfe = t391;
    *(uint8_t*)0x7fff001fedfd = t392;
    *(uint8_t*)0x7fff001fedfc = t393;
    *(uint8_t*)0x7fff001fedfb = t394;
    *(uint8_t*)0x7fff001fedfa = t395;
    *(uint8_t*)0x7fff001fedf9 = t396;
    *(uint64_t*)0x7fff001fedf8 = v6818;

    // 0x141c3c62f: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6517;

    // 0x141c3c63a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t397;
    *(uint8_t*)0x7fff001fedd6 = t398;
    *(uint8_t*)0x7fff001fedd5 = t399;
    *(uint8_t*)0x7fff001fedd4 = t400;
    *(uint8_t*)0x7fff001fedd3 = t401;
    *(uint8_t*)0x7fff001fedd2 = t402;
    *(uint8_t*)0x7fff001fedd1 = t403;
    *(uint64_t*)0x7fff001fedd0 = v6927;

    // 0x141c3c683: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t404;
    *(uint8_t*)0x7fff001fede6 = t405;
    *(uint8_t*)0x7fff001fede5 = t406;
    *(uint8_t*)0x7fff001fede4 = t407;
    *(uint8_t*)0x7fff001fede3 = t408;
    *(uint8_t*)0x7fff001fede2 = t409;
    *(uint8_t*)0x7fff001fede1 = t410;
    *(uint64_t*)0x7fff001fede0 = v7008;

    // 0x141c3c6a1: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x7b;
    *(uint8_t*)0x7fff001fedde = 0x9a;
    *(uint8_t*)0x7fff001feddd = 0x7b;
    *(uint8_t*)0x7fff001feddc = 0x9a;
    *(uint8_t*)0x7fff001feddb = 0x96;
    *(uint8_t*)0x7fff001fedda = 0xc;
    *(uint8_t*)0x7fff001fedd9 = 0x2d;
    *(uint64_t*)0x7fff001fedd8 = v7034;

    // 0x141c3c6d4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t411;
    *(uint8_t*)0x7fff001fedc6 = t412;
    *(uint8_t*)0x7fff001fedc5 = t413;
    *(uint8_t*)0x7fff001fedc4 = t414;
    *(uint8_t*)0x7fff001fedc3 = t415;
    *(uint8_t*)0x7fff001fedc2 = t416;
    *(uint8_t*)0x7fff001fedc1 = t417;
    *(uint64_t*)0x7fff001fedc0 = v7096;

    // 0x141c3c6e3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t418;
    *(uint8_t*)0x7fff001fedce = t419;
    *(uint8_t*)0x7fff001fedcd = t420;
    *(uint8_t*)0x7fff001fedcc = t421;
    *(uint8_t*)0x7fff001fedcb = t422;
    *(uint8_t*)0x7fff001fedca = t423;
    *(uint8_t*)0x7fff001fedc9 = t424;
    *(uint64_t*)0x7fff001fedc8 = v7119;

    // 0x141c3c710: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3c71e: cmp edx, eax
    *(bytes<0>*)<sym> = 0xf8000001;

    // 0x141c3c73c: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7216;

    // 0x141c3c76b: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3c772: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c3c781: cmp r10d, edi
    *(bytes<0>*)<sym> = 0xffe00001;

    // 0x141c3c78f: mov qword ptr [rbx], rdx
    *(uint8_t*)0x7fff001fee47 = t425;
    *(uint8_t*)0x7fff001fee46 = t426;
    *(uint8_t*)0x7fff001fee45 = t427;
    *(uint8_t*)0x7fff001fee44 = t428;
    *(uint8_t*)0x7fff001fee43 = t429;
    *(uint8_t*)0x7fff001fee42 = t430;
    *(uint8_t*)0x7fff001fee41 = t431;
    *(uint64_t*)0x7fff001fee40 = v7366;

    // 0x141c3c792: mov qword ptr [rbx + 8], r9
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
    *(uint64_t*)0x7fff001fee48 = v6741;

    // 0x141c3c79a: mov qword ptr [rbx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t439;
    *(uint8_t*)0x7fff001fee76 = t440;
    *(uint8_t*)0x7fff001fee75 = t441;
    *(uint8_t*)0x7fff001fee74 = t442;
    *(uint8_t*)0x7fff001fee73 = t443;
    *(uint8_t*)0x7fff001fee72 = t444;
    *(uint8_t*)0x7fff001fee71 = t445;
    *(uint64_t*)0x7fff001fee70 = v7390;

    // 0x141c3c7a2: mov qword ptr [rbx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t446;
    *(uint8_t*)0x7fff001feeee = t447;
    *(uint8_t*)0x7fff001feeed = t448;
    *(uint8_t*)0x7fff001feeec = t449;
    *(uint8_t*)0x7fff001feeeb = t450;
    *(uint8_t*)0x7fff001feeea = t451;
    *(uint8_t*)0x7fff001feee9 = t452;
    *(uint64_t*)0x7fff001feee8 = v7403;

    // 0x141c3c7b3: test esi, 0x7e00001
    *(bytes<0>*)<sym> = 0x7e00001;

    // 0x141c3c818: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t453;
    *(uint8_t*)0x7fff001fef2e = t454;
    *(uint8_t*)0x7fff001fef2d = t455;
    *(uint8_t*)0x7fff001fef2c = t456;
    *(uint8_t*)0x7fff001fef2b = t457;
    *(uint8_t*)0x7fff001fef2a = t458;
    *(uint8_t*)0x7fff001fef29 = t459;
    *(uint64_t*)0x7fff001fef28 = v7592;

    // 0x141c3c8a9: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7774;

    // 0x141c3c910: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t460;
    *(uint8_t*)0x7fff001fefb6 = t461;
    *(uint8_t*)0x7fff001fefb5 = t462;
    *(uint8_t*)0x7fff001fefb4 = t463;
    *(uint8_t*)0x7fff001fefb3 = t464;
    *(uint8_t*)0x7fff001fefb2 = t465;
    *(uint8_t*)0x7fff001fefb1 = t466;
    *(uint64_t*)0x7fff001fefb0 = v7898;

    // 0x141c3c95e: mov qword ptr [rbx + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t467;
    *(uint8_t*)0x7fff001fefde = t468;
    *(uint8_t*)0x7fff001fefdd = t469;
    *(uint8_t*)0x7fff001fefdc = t470;
    *(uint8_t*)0x7fff001fefdb = t471;
    *(uint8_t*)0x7fff001fefda = t472;
    *(uint8_t*)0x7fff001fefd9 = t473;
    *(uint64_t*)0x7fff001fefd8 = v7969;

    // 0x141c3c983: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8004;

    // 0x140390b26: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xb;
    *(uint64_t*)0x7fff001fee38 = 0x140390b2b;

    // 0x140390b33: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xb;
    *(uint64_t*)0x7fff001feff8 = 0x140390b37;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t474;
    *(uint8_t*)0x7fff001feff6 = t475;
    *(uint8_t*)0x7fff001feff5 = t476;
    *(uint8_t*)0x7fff001feff4 = t477;
    *(uint8_t*)0x7fff001feff3 = t478;
    *(uint8_t*)0x7fff001feff2 = t479;
    *(uint8_t*)0x7fff001feff1 = t480;
    *(uint64_t*)0x7fff001feff0 = v8265;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t481;
    *(uint8_t*)0x7fff001fefee = t482;
    *(uint8_t*)0x7fff001fefed = t483;
    *(uint8_t*)0x7fff001fefec = t484;
    *(uint8_t*)0x7fff001fefeb = t485;
    *(uint8_t*)0x7fff001fefea = t486;
    *(uint8_t*)0x7fff001fefe9 = t487;
    *(uint64_t*)0x7fff001fefe8 = v8273;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t488;
    *(uint8_t*)0x7fff001fefe6 = t489;
    *(uint8_t*)0x7fff001fefe5 = t490;
    *(uint8_t*)0x7fff001fefe4 = t491;
    *(uint8_t*)0x7fff001fefe3 = t492;
    *(uint8_t*)0x7fff001fefe2 = t493;
    *(uint8_t*)0x7fff001fefe1 = t494;
    *(uint64_t*)0x7fff001fefe0 = v8305;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t495;
    *(uint8_t*)0x7fff001fefde = t496;
    *(uint8_t*)0x7fff001fefdd = t497;
    *(uint8_t*)0x7fff001fefdc = t498;
    *(uint8_t*)0x7fff001fefdb = t499;
    *(uint8_t*)0x7fff001fefda = t500;
    *(uint8_t*)0x7fff001fefd9 = t501;
    *(uint64_t*)0x7fff001fefd8 = v8303;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bade0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x108bda169a4bade2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x108bda169a4bade4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x108bda169a4bade6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x108bda169a4bade8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x108bda169a4badea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x108bda169a4badec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x108bda169a4badee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x108bda169a4badf0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x108bda169a4badf2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x108bda169a4badf4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x108bda169a4badf6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x108bda169a4badf8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x108bda169a4badfa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x108bda169a4badfc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x108bda169a4badfe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x108bda169a4bae00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x108bda169a4bae02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x108bda169a4bae04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x108bda169a4bae06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x108bda169a4bae08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x108bda169a4bae0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x108bda169a4bae0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x108bda169a4bae0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x108bda169a4bae10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x108bda169a4bae12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x108bda169a4bae14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x108bda169a4bae16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x108bda169a4bae18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x108bda169a4bae1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x108bda169a4bae1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x108bda169a4bae1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x108bda169a4bae20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x108bda169a4bae22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x108bda169a4bae24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x108bda169a4bae26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x108bda169a4bae28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x108bda169a4bae2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x108bda169a4bae2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x108bda169a4bae2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x108bda169a4bae30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x108bda169a4bae32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x108bda169a4bae34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;
```
