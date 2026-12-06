# Devirtualized pseudocode — chain driver_1403b64fe

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b64fe` |
| seed | `0x39877972022f6b5e` |
| insns_emulated | `3997` |
| expected_insns | `1173` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x541f907fa148c62c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1285 |
| raw mem_writes | 7484 |
| stmts after lifting | 3983 |
| constant-only writes before fold | 2402 |
| constant-only writes after fold  | 2402 |
| byte-stores coalesced | 289 |
| stmts killed by DCE | 1801 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.84 |

## Final register state (meta.final_regs)

```
   rax = 0x3b50b3d904c42808
   rcx = 0x505ce451f0f2e734
   rdx = 0x0
   r12 = 0x7fff001fefb4
   r13 = 0x2000000
   rsp = 0x7fff001feee8
   rip = 0x541f907fa148c62e
```

## CSE common sub-expressions

```
    t1 = (v5334 ^ v5330)
    t2 = (v5336 * v5330)
    t3 = (v5347 >> 0x3c)
    t4 = (v5356 >> 0x20)
    t5 = (v5358 >> (zext<64>(extract<7:0>(v5349)) & 0x3f))
    t6 = (v5365 ^ v5343)
    t7 = (v5381 ^ v5379)
    t8 = (v5383 * v5379)
    t9 = (v5394 >> 0x3c)
   t10 = (v5403 >> 0x20)
   t11 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t12 = (v5372 * v5330)
   t13 = (v5412 ^ v5390)
   t14 = (v5423 * v5379)
   t15 = (v5419 ^ v5430)
   t16 = (v5443 ^ v5441)
   t17 = (v5445 * v5441)
   t18 = (v5456 >> 0x3c)
   t19 = (v5465 >> 0x20)
   t20 = (v5467 >> (zext<64>(extract<7:0>(v5458)) & 0x3f))
   t21 = (v5481 ^ v5434)
   t22 = (v5474 ^ v5452)
   t23 = (v5490 * v5441)
   t24 = (v5497 ^ v5430)
   t25 = (v5508 ^ v5501)
   t26 = (v5510 | v5483)
   t27 = (v5526 ^ v5524)
   t28 = (v5528 * v5524)
   t29 = (v5539 >> 0x3c)
   t30 = (v5548 >> 0x20)
   t31 = (v5550 >> (zext<64>(extract<7:0>(v5541)) & 0x3f))
   t32 = (v5557 ^ v5535)
   t33 = (v5564 * v5524)
   t34 = (v5571 ^ v5430)
   t35 = (v5582 ^ v5575)
   t36 = (v5584 | v5517)
   t37 = concat(0x0, ((v5638 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5648)
   t39 = (v5671 ^ v5669)
   t40 = (v5673 * v5669)
   t41 = (v5684 >> 0x3c)
   t42 = (v5693 >> 0x20)
   t43 = (v5695 >> (zext<64>(extract<7:0>(v5686)) & 0x3f))
   t44 = (v5702 ^ v5680)
   t45 = (v5709 * v5669)
   t46 = (v5716 ^ v5430)
   t47 = (v5746 - v5738)
   t48 = (v5756 + v5748)
   t49 = (v5770 ^ v5766)
   t50 = (v5772 * v5766)
   t51 = (v5783 >> 0x3c)
   t52 = (v5792 >> 0x20)
   t53 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
   t54 = (v5758 * v5656)
   t55 = (v5808 + v5738)
   t56 = (v5801 ^ v5779)
   t57 = (v5820 * v5766)
   t58 = (v5833 ^ v5831)
   t59 = (v5837 * v5831)
   t60 = (v5848 >> 0x3c)
   t61 = (v5857 >> 0x20)
   t62 = (v5859 >> (zext<64>(extract<7:0>(v5850)) & 0x3f))
   t63 = (v5866 ^ v5844)
   t64 = (v5873 * v5831)
   t65 = (v5827 ^ v5880)
   t66 = (v5893 ^ v5891)
   t67 = (v5895 * v5891)
   t68 = (v5906 >> 0x3c)
   t69 = (v5915 >> 0x20)
   t70 = (v5917 >> (zext<64>(extract<7:0>(v5908)) & 0x3f))
   t71 = (v5931 ^ v5884)
   t72 = (v5924 ^ v5902)
   t73 = (v5940 * v5891)
   t74 = (v5947 ^ v5880)
   t75 = (v5958 ^ v5951)
   t76 = (v6004 - v5812)
   t77 = (v5960 | v5933)
   t78 = concat(0x87cf71, ((v6036 == 1) ? 0x1 : 0x0))
   t79 = (v6042 ^ v6040)
   t80 = (v6044 * v6040)
   t81 = (v6055 >> 0x3c)
   t82 = (v6064 >> 0x20)
   t83 = (v6066 >> (zext<64>(extract<7:0>(v6057)) & 0x3f))
   t84 = (v6073 ^ v6051)
   t85 = (v6087 * v6040)
   t86 = (v6094 ^ v5880)
   t87 = concat(0x0, ((v6120 == 1) ? 0x1 : 0x0))
   t88 = (v6128 ^ v6126)
   t89 = (v6130 * v6126)
   t90 = (v6141 >> 0x3c)
   t91 = (v6150 >> 0x20)
   t92 = (v6152 >> (zext<64>(extract<7:0>(v6143)) & 0x3f))
   t93 = (v6159 ^ v6137)
   t94 = (v6188 * v6126)
   t95 = (v6195 ^ v5880)
   t96 = (v6199 - v5812)
   t97 = (v6262 + v6214)
   t98 = (v6444 - v6436)
   t99 = (v6647 - v5812)
  t100 = (v6681 + v6673)
  t101 = (v6436 + v2792)
  t102 = (v6707 + v6699)
  t103 = (v6771 - v6778)
  t104 = (v6788 + v6780)
  t105 = (v6763 + v6800)
  t106 = (v6753 - v6804)
  t107 = (v6820 - v6778)
  t108 = (v6822 - v6800)
  t109 = (v6800 + v6778)
  t110 = (v6846 * v6848)
  t111 = (v6830 - v6850)
  t112 = (v6812 - v6850)
  t113 = (v6838 + v6850)
  t114 = (v6952 - v6959)
  t115 = (v6969 + v6961)
  t116 = (v6979 | v6798)
  t117 = (v6981 * v6971)
  t118 = (v6988 + v6959)
  t119 = (v7459 - v7457)
  t120 = -(v7481)
  t121 = (v7522 - v7520)
  t122 = concat(extract<63:8>(v7473), 0x1)
  t123 = concat(extract<63:8>(v7473), 0x51)
  t124 = (v7561 + v7520)
  t125 = (v7586 - v7584)
  t126 = (v7596 + v7584)
  t127 = concat(0xbbbff7e558f333, ((v5638 == 0) ? 0x1 : 0x0))
  t128 = concat(0xbbbff7e558f333, (((v5638 == 0) ? 0x1 : 0x0) & 0x50))
  t129 = zext<?>(v7738)
  t130 = (v7795 * v7803)
  t131 = (v7785 - v7805)
  t132 = (v7828 + v7820)
  t133 = (v7702 ^ v7884)
  t134 = (v7886 - v7893)
  t135 = (v7880 + v7909)
  t136 = (v7864 - v7913)
  t137 = (v7909 + v7893)
  t138 = (v7853 | v7803)
  t139 = (v7968 + v7960)
  t140 = (v8001 + v7993)
  t141 = (v8031 * v7803)
  t142 = -(v7929)
  t143 = (v8043 - v8033)
  t144 = (v7921 - v8033)
  t145 = (v8129 * v8122)
  t146 = (v8135 + v8131)
  t147 = (v8137 * v3096)
  t148 = (v8257 - v8255)
  t149 = (v8267 + v8255)
  t150 = (v8292 * v7884)
  t151 = (v7946 * v7884)
  t152 = (v8304 * v8302)
  t153 = (v8306 + v8294)
  t154 = (v8298 * v8290)
  t155 = (v8357 & v8359)
  t156 = (v8359 >> 0x25)
  t157 = zext<?>(v8382)
  t158 = (v8392 << 0x25)
  t159 = (v8361 | v8400)
  t160 = (v8414 * v8407)
  t161 = (v8420 * v7884)
  t162 = (v8422 + v8318)
  t163 = (v8416 + v8426)
  t164 = (v8302 * v7884)
  t165 = (v8442 + v8318)
  t166 = (v8513 * v8505)
  t167 = (v7929 + v8033)
  t168 = (v8575 - v8573)
  t169 = (v8585 + v8577)
  t170 = (v8587 * v5649)
  t171 = (v8595 + v8573)
  t172 = (v8607 - v8599)
  t173 = (v8629 - v8621)
  t174 = (v8639 + v8631)
  t175 = (v8621 + v2792)
  t176 = (v8661 + v8653)
  t177 = (v8698 + v7805)
  t178 = (v8738 + v8730)
  t179 = (v8740 + v6732)
  t180 = zext<?>(v9564)
  t181 = zext<?>(v9641)
  t182 = zext<?>(v9718)
  t183 = zext<?>(v9871)
  t184 = zext<?>(v10100)
  t185 = zext<?>(v10139)
  t186 = zext<?>(v10216)
  t187 = zext<?>(v10331)
  t188 = zext<?>(v10370)
  t189 = zext<?>(v10409)
  t190 = zext<?>(v10545)
  t191 = (v10720 ^ v10568)
  t192 = (v10786 ^ v10568)
  t193 = (v10825 ^ v10568)
  t194 = (v11049 * v11047)
  t195 = (v11055 >> 0x20)
  t196 = (v11064 >> 0x3c)
  t197 = (v11057 >> (zext<64>(extract<7:0>(v11066)) & 0x3f))
  t198 = (v11073 ^ v11051)
  t199 = (v11080 * v11047)
  t200 = (v11087 ^ v11045)
  t201 = (v11098 * v11091)
  t202 = (v11104 ^ v11045)
  t203 = (v11106 ^ v11100)
  t204 = (v11120 * v11091)
  t205 = (v11126 ^ v11122)
  t206 = (v11135 * v11091)
  t207 = (v11141 - v11137)
  t208 = extract<63:56>(v2048)
  t209 = extract<55:48>(v2048)
  t210 = extract<47:40>(v2048)
  t211 = extract<39:32>(v2048)
  t212 = extract<31:24>(v2048)
  t213 = extract<23:16>(v2048)
  t214 = extract<15:8>(v2048)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2054)
  t223 = extract<55:48>(v2054)
  t224 = extract<47:40>(v2054)
  t225 = extract<39:32>(v2054)
  t226 = extract<31:24>(v2054)
  t227 = extract<23:16>(v2054)
  t228 = extract<15:8>(v2054)
  t229 = extract<63:56>(v2058)
  t230 = extract<55:48>(v2058)
  t231 = extract<47:40>(v2058)
  t232 = extract<39:32>(v2058)
  t233 = extract<31:24>(v2058)
  t234 = extract<23:16>(v2058)
  t235 = extract<15:8>(v2058)
  t236 = extract<63:56>(v2056)
  t237 = extract<55:48>(v2056)
  t238 = extract<47:40>(v2056)
  t239 = extract<39:32>(v2056)
  t240 = extract<31:24>(v2056)
  t241 = extract<23:16>(v2056)
  t242 = extract<15:8>(v2056)
  t243 = extract<63:56>(v2051)
  t244 = extract<55:48>(v2051)
  t245 = extract<47:40>(v2051)
  t246 = extract<39:32>(v2051)
  t247 = extract<31:24>(v2051)
  t248 = extract<23:16>(v2051)
  t249 = extract<15:8>(v2051)
  t250 = extract<63:56>(v2053)
  t251 = extract<55:48>(v2053)
  t252 = extract<47:40>(v2053)
  t253 = extract<39:32>(v2053)
  t254 = extract<31:24>(v2053)
  t255 = extract<23:16>(v2053)
  t256 = extract<15:8>(v2053)
  t257 = extract<63:56>(v2055)
  t258 = extract<55:48>(v2055)
  t259 = extract<47:40>(v2055)
  t260 = extract<39:32>(v2055)
  t261 = extract<31:24>(v2055)
  t262 = extract<23:16>(v2055)
  t263 = extract<15:8>(v2055)
  t264 = extract<63:56>(v2057)
  t265 = extract<55:48>(v2057)
  t266 = extract<47:40>(v2057)
  t267 = extract<39:32>(v2057)
  t268 = extract<31:24>(v2057)
  t269 = extract<23:16>(v2057)
  t270 = extract<15:8>(v2057)
  t271 = extract<63:56>(v2403)
  t272 = extract<55:48>(v2403)
  t273 = extract<47:40>(v2403)
  t274 = extract<39:32>(v2403)
  t275 = extract<31:24>(v2403)
  t276 = extract<23:16>(v2403)
  t277 = extract<15:8>(v2403)
  t278 = extract<63:56>(v2059)
  t279 = extract<55:48>(v2059)
  t280 = extract<47:40>(v2059)
  t281 = extract<39:32>(v2059)
  t282 = extract<31:24>(v2059)
  t283 = extract<23:16>(v2059)
  t284 = extract<15:8>(v2059)
  t285 = extract<63:56>(v2049)
  t286 = extract<55:48>(v2049)
  t287 = extract<47:40>(v2049)
  t288 = extract<39:32>(v2049)
  t289 = extract<31:24>(v2049)
  t290 = extract<23:16>(v2049)
  t291 = extract<15:8>(v2049)
  t292 = extract<63:56>(v2983)
  t293 = extract<55:48>(v2983)
  t294 = extract<47:40>(v2983)
  t295 = extract<39:32>(v2983)
  t296 = extract<31:24>(v2983)
  t297 = extract<23:16>(v2983)
  t298 = extract<15:8>(v2983)
  t299 = extract<63:56>(v3029)
  t300 = extract<55:48>(v3029)
  t301 = extract<47:40>(v3029)
  t302 = extract<39:32>(v3029)
  t303 = extract<31:24>(v3029)
  t304 = extract<23:16>(v3029)
  t305 = extract<15:8>(v3029)
  t306 = extract<63:56>(v3057)
  t307 = extract<55:48>(v3057)
  t308 = extract<47:40>(v3057)
  t309 = extract<39:32>(v3057)
  t310 = extract<31:24>(v3057)
  t311 = extract<23:16>(v3057)
  t312 = extract<15:8>(v3057)
  t313 = extract<63:56>(v3070)
  t314 = extract<55:48>(v3070)
  t315 = extract<47:40>(v3070)
  t316 = extract<39:32>(v3070)
  t317 = extract<31:24>(v3070)
  t318 = extract<23:16>(v3070)
  t319 = extract<15:8>(v3070)
  t320 = extract<63:56>(v3096)
  t321 = extract<55:48>(v3096)
  t322 = extract<47:40>(v3096)
  t323 = extract<39:32>(v3096)
  t324 = extract<31:24>(v3096)
  t325 = extract<23:16>(v3096)
  t326 = extract<15:8>(v3096)
  t327 = extract<63:56>(v3122)
  t328 = extract<55:48>(v3122)
  t329 = extract<47:40>(v3122)
  t330 = extract<39:32>(v3122)
  t331 = extract<31:24>(v3122)
  t332 = extract<23:16>(v3122)
  t333 = extract<15:8>(v3122)
  t334 = extract<63:56>(v3135)
  t335 = extract<55:48>(v3135)
  t336 = extract<47:40>(v3135)
  t337 = extract<39:32>(v3135)
  t338 = extract<31:24>(v3135)
  t339 = extract<23:16>(v3135)
  t340 = extract<15:8>(v3135)
  t341 = extract<63:56>(v3148)
  t342 = extract<55:48>(v3148)
  t343 = extract<47:40>(v3148)
  t344 = extract<39:32>(v3148)
  t345 = extract<31:24>(v3148)
  t346 = extract<23:16>(v3148)
  t347 = extract<15:8>(v3148)
  t348 = extract<63:56>(v3161)
  t349 = extract<55:48>(v3161)
  t350 = extract<47:40>(v3161)
  t351 = extract<39:32>(v3161)
  t352 = extract<31:24>(v3161)
  t353 = extract<23:16>(v3161)
  t354 = extract<15:8>(v3161)
  t355 = extract<63:56>(v3174)
  t356 = extract<55:48>(v3174)
  t357 = extract<47:40>(v3174)
  t358 = extract<39:32>(v3174)
  t359 = extract<31:24>(v3174)
  t360 = extract<23:16>(v3174)
  t361 = extract<15:8>(v3174)
  t362 = extract<63:56>(v3187)
  t363 = extract<55:48>(v3187)
  t364 = extract<47:40>(v3187)
  t365 = extract<39:32>(v3187)
  t366 = extract<31:24>(v3187)
  t367 = extract<23:16>(v3187)
  t368 = extract<15:8>(v3187)
  t369 = extract<63:56>(v3842)
  t370 = extract<55:48>(v3842)
  t371 = extract<47:40>(v3842)
  t372 = extract<39:32>(v3842)
  t373 = extract<31:24>(v3842)
  t374 = extract<23:16>(v3842)
  t375 = extract<15:8>(v3842)
  t376 = extract<63:56>(v3857)
  t377 = extract<55:48>(v3857)
  t378 = extract<47:40>(v3857)
  t379 = extract<39:32>(v3857)
  t380 = extract<31:24>(v3857)
  t381 = extract<23:16>(v3857)
  t382 = extract<15:8>(v3857)
  t383 = extract<63:56>(v3870)
  t384 = extract<55:48>(v3870)
  t385 = extract<47:40>(v3870)
  t386 = extract<39:32>(v3870)
  t387 = extract<31:24>(v3870)
  t388 = extract<23:16>(v3870)
  t389 = extract<15:8>(v3870)
  t390 = extract<63:56>(v3896)
  t391 = extract<55:48>(v3896)
  t392 = extract<47:40>(v3896)
  t393 = extract<39:32>(v3896)
  t394 = extract<31:24>(v3896)
  t395 = extract<23:16>(v3896)
  t396 = extract<15:8>(v3896)
  t397 = extract<63:56>(v3909)
  t398 = extract<55:48>(v3909)
  t399 = extract<47:40>(v3909)
  t400 = extract<39:32>(v3909)
  t401 = extract<31:24>(v3909)
  t402 = extract<23:16>(v3909)
  t403 = extract<15:8>(v3909)
  t404 = extract<63:56>(v3966)
  t405 = extract<55:48>(v3966)
  t406 = extract<47:40>(v3966)
  t407 = extract<39:32>(v3966)
  t408 = extract<31:24>(v3966)
  t409 = extract<23:16>(v3966)
  t410 = extract<15:8>(v3966)
  t411 = extract<63:56>(v3981)
  t412 = extract<55:48>(v3981)
  t413 = extract<47:40>(v3981)
  t414 = extract<39:32>(v3981)
  t415 = extract<31:24>(v3981)
  t416 = extract<23:16>(v3981)
  t417 = extract<15:8>(v3981)
  t418 = ((v5638 == 0) ? 0x1 : 0x0)
  t419 = (extract<31:0>(v5642) & 0x1)
  t420 = extract<63:56>(v5649)
  t421 = extract<55:48>(v5649)
  t422 = extract<47:40>(v5649)
  t423 = extract<39:32>(v5649)
  t424 = extract<31:24>(v5648)
  t425 = extract<23:16>(v5648)
  t426 = extract<15:8>(v5648)
  t427 = extract<63:56>(v5720)
  t428 = extract<55:48>(v5720)
  t429 = extract<47:40>(v5720)
  t430 = extract<39:32>(v5720)
  t431 = extract<31:24>(v5720)
  t432 = extract<23:16>(v5720)
  t433 = extract<15:8>(v5720)
  t434 = (v6098 - v6105)
  t435 = extract<63:56>(v6732)
  t436 = extract<55:48>(v6732)
  t437 = extract<47:40>(v6732)
  t438 = extract<39:32>(v6732)
  t439 = extract<31:24>(v6732)
  t440 = extract<23:16>(v6732)
  t441 = extract<15:8>(v6732)
  t442 = extract<63:56>(v7386)
  t443 = extract<55:48>(v7386)
  t444 = extract<47:40>(v7386)
  t445 = extract<39:32>(v7386)
  t446 = extract<31:24>(v7386)
  t447 = extract<23:16>(v7386)
  t448 = extract<15:8>(v7386)
  t449 = extract<63:56>(v6942)
  t450 = extract<55:48>(v6942)
  t451 = extract<47:40>(v6942)
  t452 = extract<39:32>(v6942)
  t453 = extract<31:24>(v6942)
  t454 = extract<23:16>(v6942)
  t455 = extract<15:8>(v6942)
  t456 = extract<63:56>(v7501)
  t457 = extract<55:48>(v7501)
  t458 = extract<47:40>(v7501)
  t459 = extract<39:32>(v7501)
  t460 = extract<31:24>(v7501)
  t461 = extract<23:16>(v7501)
  t462 = extract<15:8>(v7501)
  t463 = extract<63:56>(v7565)
  t464 = extract<55:48>(v7565)
  t465 = extract<47:40>(v7565)
  t466 = extract<39:32>(v7565)
  t467 = extract<31:24>(v7565)
  t468 = extract<23:16>(v7565)
  t469 = extract<15:8>(v7565)
  t470 = extract<63:56>(v7613)
  t471 = extract<55:48>(v7613)
  t472 = extract<47:40>(v7613)
  t473 = extract<39:32>(v7613)
  t474 = extract<31:24>(v7613)
  t475 = extract<23:16>(v7613)
  t476 = extract<15:8>(v7613)
  t477 = (((v5638 == 0) ? 0x1 : 0x0) & 0x50)
  t478 = zext<?>(v7737)
  t479 = extract<63:56>(v7805)
  t480 = extract<55:48>(v7805)
  t481 = extract<47:40>(v7805)
  t482 = extract<39:32>(v7805)
  t483 = extract<31:24>(v7805)
  t484 = extract<23:16>(v7805)
  t485 = extract<15:8>(v7805)
  t486 = extract<63:56>(v8013)
  t487 = extract<55:48>(v8013)
  t488 = extract<47:40>(v8013)
  t489 = extract<39:32>(v8013)
  t490 = extract<31:24>(v7738)
  t491 = extract<23:16>(v7738)
  t492 = extract<15:8>(v7738)
  t493 = extract<63:56>(v8145)
  t494 = extract<55:48>(v8145)
  t495 = extract<47:40>(v8145)
  t496 = extract<39:32>(v8145)
  t497 = extract<31:24>(v8145)
  t498 = extract<23:16>(v8145)
  t499 = extract<15:8>(v8145)
  t500 = extract<63:56>(v8271)
  t501 = extract<55:48>(v8271)
  t502 = extract<47:40>(v8271)
  t503 = extract<39:32>(v8271)
  t504 = extract<31:24>(v8271)
  t505 = extract<23:16>(v8271)
  t506 = extract<15:8>(v8271)
  t507 = extract<31:0>(v8368)
  t508 = extract<63:56>(v8482)
  t509 = extract<55:48>(v8482)
  t510 = extract<47:40>(v8482)
  t511 = extract<39:32>(v8482)
  t512 = extract<31:24>(v8482)
  t513 = extract<23:16>(v8482)
  t514 = extract<15:8>(v8482)
  t515 = extract<63:56>(v8519)
  t516 = extract<55:48>(v8519)
  t517 = extract<47:40>(v8519)
  t518 = extract<39:32>(v8519)
  t519 = extract<31:24>(v8519)
  t520 = extract<23:16>(v8519)
  t521 = extract<15:8>(v8519)
  t522 = extract<63:56>(v8554)
  t523 = extract<55:48>(v8554)
  t524 = extract<47:40>(v8554)
  t525 = extract<39:32>(v8554)
  t526 = extract<31:24>(v8554)
  t527 = extract<23:16>(v8554)
  t528 = extract<15:8>(v8554)
  t529 = extract<63:56>(v8671)
  t530 = extract<55:48>(v8671)
  t531 = extract<47:40>(v8671)
  t532 = extract<39:32>(v8671)
  t533 = extract<31:24>(v8671)
  t534 = extract<23:16>(v8671)
  t535 = extract<15:8>(v8671)
  t536 = extract<63:56>(v8784)
  t537 = extract<55:48>(v8784)
  t538 = extract<47:40>(v8784)
  t539 = extract<39:32>(v8784)
  t540 = extract<31:24>(v8784)
  t541 = extract<23:16>(v8784)
  t542 = extract<15:8>(v8784)
  t543 = extract<63:56>(v8790)
  t544 = extract<55:48>(v8790)
  t545 = extract<47:40>(v8790)
  t546 = extract<39:32>(v8790)
  t547 = extract<31:24>(v8790)
  t548 = extract<23:16>(v8790)
  t549 = extract<15:8>(v8790)
  t550 = extract<63:56>(v8794)
  t551 = extract<55:48>(v8794)
  t552 = extract<47:40>(v8794)
  t553 = extract<39:32>(v8794)
  t554 = extract<31:24>(v8794)
  t555 = extract<23:16>(v8794)
  t556 = extract<15:8>(v8794)
  t557 = extract<63:56>(v8796)
  t558 = extract<55:48>(v8796)
  t559 = extract<47:40>(v8796)
  t560 = extract<39:32>(v8796)
  t561 = extract<31:24>(v8796)
  t562 = extract<23:16>(v8796)
  t563 = extract<15:8>(v8796)
  t564 = extract<63:56>(v8804)
  t565 = extract<55:48>(v8804)
  t566 = extract<47:40>(v8804)
  t567 = extract<39:32>(v8804)
  t568 = extract<31:24>(v8804)
  t569 = extract<23:16>(v8804)
  t570 = extract<15:8>(v8804)
  t571 = extract<63:56>(v8834)
  t572 = extract<55:48>(v8834)
  t573 = extract<47:40>(v8834)
  t574 = extract<39:32>(v8834)
  t575 = extract<31:24>(v8834)
  t576 = extract<23:16>(v8834)
  t577 = extract<15:8>(v8834)
  t578 = extract<63:56>(v8814)
  t579 = extract<55:48>(v8814)
  t580 = extract<47:40>(v8814)
  t581 = extract<39:32>(v8814)
  t582 = extract<31:24>(v8814)
  t583 = extract<23:16>(v8814)
  t584 = extract<15:8>(v8814)
  t585 = extract<63:56>(v8818)
  t586 = extract<55:48>(v8818)
  t587 = extract<47:40>(v8818)
  t588 = extract<39:32>(v8818)
  t589 = extract<31:24>(v8818)
  t590 = extract<23:16>(v8818)
  t591 = extract<15:8>(v8818)
  t592 = extract<63:56>(v8820)
  t593 = extract<55:48>(v8820)
  t594 = extract<47:40>(v8820)
  t595 = extract<39:32>(v8820)
  t596 = extract<31:24>(v8820)
  t597 = extract<23:16>(v8820)
  t598 = extract<15:8>(v8820)
  t599 = extract<63:56>(v8826)
  t600 = extract<55:48>(v8826)
  t601 = extract<47:40>(v8826)
  t602 = extract<39:32>(v8826)
  t603 = extract<31:24>(v8826)
  t604 = extract<23:16>(v8826)
  t605 = extract<15:8>(v8826)
  t606 = extract<63:56>(v9206)
  t607 = extract<55:48>(v9206)
  t608 = extract<47:40>(v9206)
  t609 = extract<39:32>(v9206)
  t610 = extract<31:24>(v9206)
  t611 = extract<23:16>(v9206)
  t612 = extract<15:8>(v9206)
  t613 = extract<63:56>(v8836)
  t614 = extract<55:48>(v8836)
  t615 = extract<47:40>(v8836)
  t616 = extract<39:32>(v8836)
  t617 = extract<31:24>(v8836)
  t618 = extract<23:16>(v8836)
  t619 = extract<15:8>(v8836)
  t620 = extract<63:56>(v8840)
  t621 = extract<55:48>(v8840)
  t622 = extract<47:40>(v8840)
  t623 = extract<39:32>(v8840)
  t624 = extract<31:24>(v8840)
  t625 = extract<23:16>(v8840)
  t626 = extract<15:8>(v8840)
  t627 = concat(v8897, v8898, v8899, v8900, v8901, v8902, v8903, v8904, v8878, v8879, v8880, v8881, v8882, v8883, v8884, v8885)
  t628 = concat(v8927, v8928, v8929, v8930, v8931, v8932, v8933, v8934, v8908, v8909, v8910, v8911, v8912, v8913, v8914, v8915)
  t629 = concat(v8968, v8969, v8970, v8971, v8972, v8973, v8974, v8975, v8957, v8958, v8959, v8960, v8961, v8962, v8963, v8964)
  t630 = concat(v9074, v9075, v9076, v9077, v9078, v9079, v9080, v9081, v9036, v9037, v9038, v9039, v9040, v9041, v9042, v9043)
  t631 = concat(v9264, v9265, v9266, v9267, v9268, v9269, v9270, v9271, v9253, v9254, v9255, v9256, v9257, v9258, v9259, v9260)
  t632 = concat(v9286, v9287, v9288, v9289, v9290, v9291, v9292, v9293, v9275, v9276, v9277, v9278, v9279, v9280, v9281, v9282)
  t633 = concat(v9327, v9328, v9329, v9330, v9331, v9332, v9333, v9334, v9308, v9309, v9310, v9311, v9312, v9313, v9314, v9315)
  t634 = concat(v9387, v9388, v9389, v9390, v9391, v9392, v9393, v9394, v9368, v9369, v9370, v9371, v9372, v9373, v9374, v9375)
  t635 = concat(v9417, v9418, v9419, v9420, v9421, v9422, v9423, v9424, v9398, v9399, v9400, v9401, v9402, v9403, v9404, v9405)
  t636 = concat(v9428, v9429, v9430, v9431, v9432, v9433, v9434, v9435, v9409, v9410, v9411, v9412, v9413, v9414, v9415, v9416)
  t637 = extract<31:0>(v8790)
  t638 = extract<63:56>(v10562)
  t639 = extract<55:48>(v10562)
  t640 = extract<47:40>(v10562)
  t641 = extract<39:32>(v10562)
  t642 = extract<31:24>(v10562)
  t643 = extract<23:16>(v10562)
  t644 = extract<15:8>(v10562)
  t645 = extract<63:56>(v10560)
  t646 = extract<55:48>(v10560)
  t647 = extract<47:40>(v10560)
  t648 = extract<39:32>(v10560)
  t649 = extract<31:24>(v10560)
  t650 = extract<23:16>(v10560)
  t651 = extract<15:8>(v10560)
  t652 = extract<63:56>(v10550)
  t653 = extract<55:48>(v10550)
  t654 = extract<47:40>(v10550)
  t655 = extract<39:32>(v10550)
  t656 = extract<31:24>(v10550)
  t657 = extract<23:16>(v10550)
  t658 = extract<15:8>(v10550)
  t659 = extract<63:56>(v10558)
  t660 = extract<55:48>(v10558)
  t661 = extract<47:40>(v10558)
  t662 = extract<39:32>(v10558)
  t663 = extract<31:24>(v10558)
  t664 = extract<23:16>(v10558)
  t665 = extract<15:8>(v10558)
  t666 = extract<63:56>(v10548)
  t667 = extract<55:48>(v10548)
  t668 = extract<47:40>(v10548)
  t669 = extract<39:32>(v10548)
  t670 = extract<31:24>(v10548)
  t671 = extract<23:16>(v10548)
  t672 = extract<15:8>(v10548)
  t673 = extract<63:56>(v10552)
  t674 = extract<55:48>(v10552)
  t675 = extract<47:40>(v10552)
  t676 = extract<39:32>(v10552)
  t677 = extract<31:24>(v10552)
  t678 = extract<23:16>(v10552)
  t679 = extract<15:8>(v10552)
  t680 = extract<63:56>(v10566)
  t681 = extract<55:48>(v10566)
  t682 = extract<47:40>(v10566)
  t683 = extract<39:32>(v10566)
  t684 = extract<31:24>(v10566)
  t685 = extract<23:16>(v10566)
  t686 = extract<15:8>(v10566)
  t687 = extract<63:56>(v10564)
  t688 = extract<55:48>(v10564)
  t689 = extract<47:40>(v10564)
  t690 = extract<39:32>(v10564)
  t691 = extract<31:24>(v10564)
  t692 = extract<23:16>(v10564)
  t693 = extract<15:8>(v10564)
  t694 = extract<63:56>(v10543)
  t695 = extract<55:48>(v10543)
  t696 = extract<47:40>(v10543)
  t697 = extract<39:32>(v10543)
  t698 = extract<31:24>(v10543)
  t699 = extract<23:16>(v10543)
  t700 = extract<15:8>(v10543)
  t701 = extract<63:56>(v10722)
  t702 = extract<55:48>(v10722)
  t703 = extract<47:40>(v10722)
  t704 = extract<39:32>(v10722)
  t705 = extract<31:24>(v10722)
  t706 = extract<23:16>(v10722)
  t707 = extract<15:8>(v10722)
  t708 = extract<63:56>(v10788)
  t709 = extract<55:48>(v10788)
  t710 = extract<47:40>(v10788)
  t711 = extract<39:32>(v10788)
  t712 = extract<31:24>(v10788)
  t713 = extract<23:16>(v10788)
  t714 = extract<15:8>(v10788)
  t715 = extract<63:56>(v10827)
  t716 = extract<55:48>(v10827)
  t717 = extract<47:40>(v10827)
  t718 = extract<39:32>(v10827)
  t719 = extract<31:24>(v10827)
  t720 = extract<23:16>(v10827)
  t721 = extract<15:8>(v10827)
  t722 = extract<63:56>(v10861)
  t723 = extract<55:48>(v10861)
  t724 = extract<47:40>(v10861)
  t725 = extract<39:32>(v10861)
  t726 = extract<31:24>(v10861)
  t727 = extract<23:16>(v10861)
  t728 = extract<15:8>(v10861)
  t729 = extract<63:56>(v10973)
  t730 = extract<55:48>(v10973)
  t731 = extract<47:40>(v10973)
  t732 = extract<39:32>(v10973)
  t733 = extract<31:24>(v10973)
  t734 = extract<23:16>(v10973)
  t735 = extract<15:8>(v10973)
  t736 = extract<63:56>(v10971)
  t737 = extract<55:48>(v10971)
  t738 = extract<47:40>(v10971)
  t739 = extract<39:32>(v10971)
  t740 = extract<31:24>(v10971)
  t741 = extract<23:16>(v10971)
  t742 = extract<15:8>(v10971)
  t743 = extract<7:0>(v11137)
  t744 = (0x2 * extract<7:0>(v11137))
  t745 = (0x3 * extract<7:0>(v11137))
  t746 = (0x4 * extract<7:0>(v11137))
  t747 = (0x5 * extract<7:0>(v11137))
  t748 = (0x6 * extract<7:0>(v11137))
  t749 = (0x7 * extract<7:0>(v11137))
  t750 = (0x8 * extract<7:0>(v11137))
  t751 = (0x9 * extract<7:0>(v11137))
  t752 = (0xa * extract<7:0>(v11137))
  t753 = (0xb * extract<7:0>(v11137))
  t754 = (0xc * extract<7:0>(v11137))
  t755 = (0xd * extract<7:0>(v11137))
  t756 = (0xe * extract<7:0>(v11137))
  t757 = (0xf * extract<7:0>(v11137))
  t758 = (0x10 * extract<7:0>(v11137))
  t759 = (0x11 * extract<7:0>(v11137))
  t760 = (0x12 * extract<7:0>(v11137))
  t761 = (0x13 * extract<7:0>(v11137))
  t762 = (0x14 * extract<7:0>(v11137))
  t763 = (0x15 * extract<7:0>(v11137))
  t764 = (0x16 * extract<7:0>(v11137))
  t765 = (0x17 * extract<7:0>(v11137))
  t766 = (0x18 * extract<7:0>(v11137))
  t767 = (0x19 * extract<7:0>(v11137))
  t768 = (0x1a * extract<7:0>(v11137))
  t769 = (0x1b * extract<7:0>(v11137))
  t770 = (0x1c * extract<7:0>(v11137))
  t771 = (0x1d * extract<7:0>(v11137))
  t772 = (0x1e * extract<7:0>(v11137))
  t773 = (0x1f * extract<7:0>(v11137))
  t774 = (0x20 * extract<7:0>(v11137))
  t775 = (0x21 * extract<7:0>(v11137))
  t776 = (0x22 * extract<7:0>(v11137))
  t777 = (0x23 * extract<7:0>(v11137))
  t778 = (0x24 * extract<7:0>(v11137))
  t779 = (0x25 * extract<7:0>(v11137))
  t780 = (0x26 * extract<7:0>(v11137))
  t781 = (0x27 * extract<7:0>(v11137))
  t782 = (0x28 * extract<7:0>(v11137))
  t783 = (0x29 * extract<7:0>(v11137))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140231cf8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14050d0c8: mov rbp, rsp
    rbp = v2770;

    // 0x14050d0d2: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14050d0dd: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14050d136: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x14050d150: mov rdi, rdx
    rdi = v2914;

    // 0x14050d16b: mov rdx, rcx
    rdx = v2938;

    // 0x14050d16e: mov r8, rcx
    r8 = v2938;

    // 0x14050d178: mov rcx, rdx
    rcx = v2944;

    // 0x14050d18b: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x14050d197: imul rdx, rdi
    rdx = v2975;

    // 0x14050d19e: mov rdi, rsi
    rdi = v2895;

    // 0x14050d1ab: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x14050d1c9: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x14050d1d2: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x14050d1de: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14050d1ed: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x14050d1fc: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x14050d20b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x14050d21a: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x14050d229: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x14050d235: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x14050d241: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x14050d250: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x14050d27a: mov rcx, rdi
    rcx = v3008;

    // 0x14050d375: mov r11, rdx
    r11 = v3477;

    // 0x14050d392: mov r10, rsi
    r10 = v3202;

    // 0x14050d395: xor r10, rdi
    r10 = v3504;

    // 0x14050d39c: mov rcx, r10
    rcx = v3515;

    // 0x14050d3a3: mov rax, r10
    rax = v3515;

    // 0x14050d3cb: mov r10, rsi
    r10 = v3202;

    // 0x14050d3d2: mov rdi, rsi
    rdi = v3202;

    // 0x14050d3d5: xor rdi, rdx
    rdi = v3565;

    // 0x14050d3dc: mov rcx, rdi
    rcx = v3589;

    // 0x14050d3e3: mov rsi, rdi
    rsi = v3589;

    // 0x14050d405: mov rdi, r10
    rdi = v3567;

    // 0x14050d408: xor rdi, r8
    rdi = v3647;

    // 0x14050d40f: mov rcx, rdi
    rcx = v3658;

    // 0x14050d416: mov r10, rdi
    r10 = v3658;

    // 0x14050d444: mov rax, qword ptr [rbp - 0x28]
    rax = v2882;

    // 0x14050d448: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3233;

    // 0x14050d453: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3271;

    // 0x14050d45b: mov r8, qword ptr [rbp - 0x60]
    r8 = v3309;

    // 0x14050d477: mov r9, r11
    r9 = v3485;

    // 0x14050d4b4: or rcx, rdx
    rcx = v3689;

    // 0x14050d4b7: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3135;

    // 0x14050d4c9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3057;

    // 0x14050d4d1: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3122;

    // 0x14050d4dc: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3044;

    // 0x14050d4e4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3070;

    // 0x14050d4ec: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3174;

    // 0x14050d4f7: mov r12, rdx
    r12 = v3844;

    // 0x14050d508: mov rbx, qword ptr [rbp - 0x68]
    rbx = v3202;

    // 0x14050d50c: xor rbx, rdx
    rbx = v3926;

    // 0x14050d513: mov rcx, rbx
    rcx = v3937;

    // 0x14050d51a: mov r15, rbx
    r15 = v3937;

    // 0x14050d524: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3148;

    // 0x14050d528: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3755;

    // 0x14050d530: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3161;

    // 0x14050d560: imul r10, rcx
    r10 = v3820;

    // 0x14050d564: mov r9, rcx
    r9 = v4045;

    // 0x14050d56f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2944;

    // 0x14050d583: mov r14, qword ptr [rbp - 0x48]
    r14 = v2914;

    // 0x14050d587: imul rdi, r14
    rdi = v4083;

    // 0x14050d5bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2852;

    // 0x14050d5c6: sub rdx, rsi
    rdx = v4155;

    // 0x14050d5d6: mov r11, qword ptr [rbp - 0x90]
    r11 = v2895;

    // 0x14050d5e6: add rax, rsi
    rax = v4199;

    // 0x14050d5e9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2882;

    // 0x14050d5f1: add rax, rcx
    rax = v4207;

    // 0x14050d63a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3215;

    // 0x14050d657: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3083;

    // 0x14050d68c: mov r12, rdi
    r12 = v4282;

    // 0x14050d6d5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3791;

    // 0x14050d6e9: imul rcx, r9
    rcx = v4471;

    // 0x14050d70e: imul rdx, r14
    rdx = v4504;

    // 0x14050d749: sub rdi, r10
    rdi = v4572;

    // 0x14050d762: add rax, r10
    rax = v4614;

    // 0x14050d769: add rax, r9
    rax = v4622;

    // 0x14050d796: imul rcx, r14
    rcx = v4670;

    // 0x14050d7ce: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3083;

    // 0x14050d7d5: sub rdx, rdi
    rdx = v4730;

    // 0x14050d7eb: add rcx, rdi
    rcx = v4766;

    // 0x14050d7ff: add r14, r9
    r14 = v4784;

    // 0x14050d83c: mov r15, rdi
    r15 = v4850;

    // 0x14050d849: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3202;

    // 0x14050d84d: xor rdi, r10
    rdi = v4860;

    // 0x14050d854: mov rcx, rdi
    rcx = v4871;

    // 0x14050d85b: mov rdx, rdi
    rdx = v4871;

    // 0x14050d872: mov r12, qword ptr [rbp - 0x58]
    r12 = v4231;

    // 0x14050d876: mov r11, r12
    r11 = v4909;

    // 0x14050d879: xor r11, r9
    r11 = v4907;

    // 0x14050d880: mov rcx, r11
    rcx = v4920;

    // 0x14050d887: mov rdi, r11
    rdi = v4920;

    // 0x14050d8ae: mov r11, r12
    r11 = v4909;

    // 0x14050d8b1: xor r11, r9
    r11 = v4982;

    // 0x14050d8b8: mov rcx, r11
    rcx = v4993;

    // 0x14050d8bf: mov r10, r11
    r10 = v4993;

    // 0x14050d8dd: mov r11, r12
    r11 = v4909;

    // 0x14050d8e0: xor r11, r9
    r11 = v5040;

    // 0x14050d8e7: mov rcx, r11
    rcx = v5051;

    // 0x14050d8ee: mov rbx, r11
    rbx = v5051;

    // 0x14050d91c: mov r10, qword ptr [rbp - 0x28]
    r10 = v2882;

    // 0x14050d976: mov r8, r12
    r8 = v4909;

    // 0x14050d979: xor r8, rsi
    r8 = v5218;

    // 0x14050d980: mov rcx, r8
    rcx = v5229;

    // 0x14050d987: mov r9, r8
    r9 = v5229;

    // 0x14050d9c3: mov r9, rax
    r9 = v5310;

    // 0x14050d9d4: mov r10, qword ptr [rbp - 0x50]
    r10 = v3057;

    // 0x14050d9d8: mov rax, r10
    rax = v5332;

    // 0x14050d9db: xor rax, rsi
    rax = t1;

    // 0x14050d9de: imul rax, rsi
    rax = t2;

    // 0x14050d9e2: mov rcx, rax
    rcx = v5343;

    // 0x14050d9e5: shr rcx, 0x3c
    rcx = t3;

    // 0x14050d9e9: mov rdx, rax
    rdx = v5343;

    // 0x14050d9ec: shr rdx, 0x20
    rdx = t4;

    // 0x14050d9f0: shr rdx, cl
    rdx = t5;

    // 0x14050d9f3: xor rdx, rax
    rdx = t6;

    // 0x14050da00: mov r8, r10
    r8 = v5332;

    // 0x14050da03: xor r8, rdi
    r8 = t7;

    // 0x14050da06: imul r8, rdi
    r8 = t8;

    // 0x14050da0a: mov rcx, r8
    rcx = v5390;

    // 0x14050da0d: shr rcx, 0x3c
    rcx = t9;

    // 0x14050da11: mov rax, r8
    rax = v5390;

    // 0x14050da14: shr rax, 0x20
    rax = t10;

    // 0x14050da18: shr rax, cl
    rax = t11;

    // 0x14050da1b: imul rdx, rsi
    rdx = t12;

    // 0x14050da1f: xor rax, r8
    rax = t13;

    // 0x14050da22: imul rax, rdi
    rax = t14;

    // 0x14050da26: xor rdx, rax
    rdx = t15;

    // 0x14050da33: mov rdi, r10
    rdi = v5332;

    // 0x14050da36: xor rdi, rsi
    rdi = t16;

    // 0x14050da39: imul rdi, rsi
    rdi = t17;

    // 0x14050da3d: mov rcx, rdi
    rcx = v5452;

    // 0x14050da40: shr rcx, 0x3c
    rcx = t18;

    // 0x14050da44: mov r8, rdi
    r8 = v5452;

    // 0x14050da47: shr r8, 0x20
    r8 = t19;

    // 0x14050da4b: shr r8, cl
    r8 = t20;

    // 0x14050da58: xor rcx, rdx
    rcx = t21;

    // 0x14050da5b: xor r8, rdi
    r8 = t22;

    // 0x14050da5e: imul r8, rsi
    r8 = t23;

    // 0x14050da62: xor r8, rax
    r8 = t24;

    // 0x14050da6f: xor rsi, r8
    rsi = t25;

    // 0x14050da72: or rsi, rcx
    rsi = t26;

    // 0x14050da7f: mov rdi, r10
    rdi = v5332;

    // 0x14050da82: xor rdi, rdx
    rdi = t27;

    // 0x14050da85: imul rdi, rdx
    rdi = t28;

    // 0x14050da89: mov rcx, rdi
    rcx = v5535;

    // 0x14050da8c: shr rcx, 0x3c
    rcx = t29;

    // 0x14050da90: mov r8, rdi
    r8 = v5535;

    // 0x14050da93: shr r8, 0x20
    r8 = t30;

    // 0x14050da97: shr r8, cl
    r8 = t31;

    // 0x14050da9a: xor r8, rdi
    r8 = t32;

    // 0x14050da9d: imul r8, rdx
    r8 = t33;

    // 0x14050daa1: xor r8, rax
    r8 = t34;

    // 0x14050daae: xor rcx, r8
    rcx = t35;

    // 0x14050dab1: imul r15, r9
    r15 = v5167;

    // 0x14050dab5: mov r8, qword ptr [rbp - 0x48]
    r8 = v2914;

    // 0x14050dad3: imul rdx, rdi
    rdx = v5608;

    // 0x14050dad7: or rcx, rsi
    rcx = t36;

    // 0x14050dadf: sete cl
    rcx = t37;

    // 0x14050dae6: and ecx, r8d
    rcx = t38;

    // 0x14050dae9: mov rbx, rcx
    rbx = v5649;

    // 0x14050dafa: mov r8, r10
    r8 = v5332;

    // 0x14050dafd: xor r8, rsi
    r8 = t39;

    // 0x14050db00: imul r8, rsi
    r8 = t40;

    // 0x14050db04: mov rcx, r8
    rcx = v5680;

    // 0x14050db07: shr rcx, 0x3c
    rcx = t41;

    // 0x14050db0b: mov rdi, r8
    rdi = v5680;

    // 0x14050db0e: shr rdi, 0x20
    rdi = t42;

    // 0x14050db12: shr rdi, cl
    rdi = t43;

    // 0x14050db15: xor rdi, r8
    rdi = t44;

    // 0x14050db18: imul rdi, rsi
    rdi = t45;

    // 0x14050db1c: xor rdi, rax
    rdi = t46;

    // 0x14050db29: mov rax, rdi
    rax = v5720;

    // 0x14050db2c: sub rax, rdx
    rax = t47;

    // 0x14050db39: add rsi, rax
    rsi = t48;

    // 0x14050db46: mov r9, qword ptr [rbp - 0x88]
    r9 = v3174;

    // 0x14050db4d: mov r8, r9
    r8 = v5768;

    // 0x14050db50: xor r8, rdi
    r8 = t49;

    // 0x14050db53: imul r8, rdi
    r8 = t50;

    // 0x14050db57: mov rcx, r8
    rcx = v5779;

    // 0x14050db5a: shr rcx, 0x3c
    rcx = t51;

    // 0x14050db5e: mov rax, r8
    rax = v5779;

    // 0x14050db61: shr rax, 0x20
    rax = t52;

    // 0x14050db65: shr rax, cl
    rax = t53;

    // 0x14050db68: imul rsi, rbx
    rsi = t54;

    // 0x14050db6c: add rsi, rdx
    rsi = t55;

    // 0x14050db6f: xor rax, r8
    rax = t56;

    // 0x14050db72: imul rax, rdi
    rax = t57;

    // 0x14050db80: mov r8, r9
    r8 = v5768;

    // 0x14050db83: mov r14, r9
    r14 = v5768;

    // 0x14050db86: xor r8, rdi
    r8 = t58;

    // 0x14050db89: imul r8, rdi
    r8 = t59;

    // 0x14050db8d: mov rcx, r8
    rcx = v5844;

    // 0x14050db90: shr rcx, 0x3c
    rcx = t60;

    // 0x14050db94: mov rdx, r8
    rdx = v5844;

    // 0x14050db97: shr rdx, 0x20
    rdx = t61;

    // 0x14050db9b: shr rdx, cl
    rdx = t62;

    // 0x14050db9e: xor rdx, r8
    rdx = t63;

    // 0x14050dba1: imul rdx, rdi
    rdx = t64;

    // 0x14050dba5: xor rax, rdx
    rax = t65;

    // 0x14050dbb2: mov r8, r9
    r8 = v5768;

    // 0x14050dbb5: xor r8, rdi
    r8 = t66;

    // 0x14050dbb8: imul r8, rdi
    r8 = t67;

    // 0x14050dbbc: mov rcx, r8
    rcx = v5902;

    // 0x14050dbbf: shr rcx, 0x3c
    rcx = t68;

    // 0x14050dbc3: mov r9, r8
    r9 = v5902;

    // 0x14050dbc6: shr r9, 0x20
    r9 = t69;

    // 0x14050dbca: shr r9, cl
    r9 = t70;

    // 0x14050dbd7: xor rcx, rax
    rcx = t71;

    // 0x14050dbda: xor r9, r8
    r9 = t72;

    // 0x14050dbdd: imul r9, rdi
    r9 = t73;

    // 0x14050dbe1: xor r9, rdx
    r9 = t74;

    // 0x14050dbee: xor rdi, r9
    rdi = t75;

    // 0x14050dbfc: mov rax, r13
    rax = v2805;

    // 0x14050dc03: mov r10, qword ptr [rbp - 0x18]
    r10 = v2852;

    // 0x14050dc14: sub r13, rsi
    r13 = t76;

    // 0x14050dc23: or rdi, rcx
    rdi = t77;

    // 0x14050dc26: sete bl
    rbx = t78;

    // 0x14050dc33: mov r8, r14
    r8 = v5835;

    // 0x14050dc36: xor r8, rdi
    r8 = t79;

    // 0x14050dc39: imul r8, rdi
    r8 = t80;

    // 0x14050dc3d: mov rcx, r8
    rcx = v6051;

    // 0x14050dc40: shr rcx, 0x3c
    rcx = t81;

    // 0x14050dc44: mov r9, r8
    r9 = v6051;

    // 0x14050dc47: shr r9, 0x20
    r9 = t82;

    // 0x14050dc4b: shr r9, cl
    r9 = t83;

    // 0x14050dc51: xor r9, r8
    r9 = t84;

    // 0x14050dc54: imul r9, rdi
    r9 = t85;

    // 0x14050dc58: xor r9, rdx
    r9 = t86;

    // 0x14050dc6a: sete dil
    rdi = t87;

    // 0x14050dc6e: mov r10, rdi
    r10 = v6122;

    // 0x14050dc7b: mov r9, r14
    r9 = v5835;

    // 0x14050dc7e: xor r9, r8
    r9 = t88;

    // 0x14050dc81: imul r9, r8
    r9 = t89;

    // 0x14050dc85: mov rcx, r9
    rcx = v6137;

    // 0x14050dc88: shr rcx, 0x3c
    rcx = t90;

    // 0x14050dc8c: mov rdi, r9
    rdi = v6137;

    // 0x14050dc8f: shr rdi, 0x20
    rdi = t91;

    // 0x14050dc93: shr rdi, cl
    rdi = t92;

    // 0x14050dc9c: mov r14, r10
    r14 = v6168;

    // 0x14050dca3: xor rdi, r9
    rdi = t93;

    // 0x14050dca6: imul rdi, r8
    rdi = t94;

    // 0x14050dcaa: xor rdi, rdx
    rdi = t95;

    // 0x14050dcad: sub rdi, rsi
    rdi = t96;

    // 0x14050dcb0: sub rdi, r13
    rdi = v6206;

    // 0x14050dcbd: mov r10, r12
    r10 = v4909;

    // 0x14050dcc0: xor r10, r9
    r10 = v6222;

    // 0x14050dcc7: mov rcx, r10
    rcx = v6233;

    // 0x14050dcce: mov r8, r10
    r8 = v6233;

    // 0x14050dce2: add rdx, rdi
    rdx = t97;

    // 0x14050dcf6: mov r10, r12
    r10 = v4909;

    // 0x14050dcf9: mov r15, r12
    r15 = v4909;

    // 0x14050dcfc: xor r10, r9
    r10 = v6283;

    // 0x14050dd03: mov rcx, r10
    rcx = v6296;

    // 0x14050dd0a: mov rdi, r10
    rdi = v6296;

    // 0x14050dd35: mov r9, r12
    r9 = v4909;

    // 0x14050dd38: xor r9, r8
    r9 = v6352;

    // 0x14050dd3f: mov rcx, r9
    rcx = v6363;

    // 0x14050dd46: mov rbx, r9
    rbx = v6363;

    // 0x14050dd6d: mov rax, qword ptr [rbp - 0x28]
    rax = v2882;

    // 0x14050dd77: add r8, rsi
    r8 = v5812;

    // 0x14050dd84: sub r9, r8
    r9 = t98;

    // 0x14050dda2: mov r14, r12
    r14 = v4909;

    // 0x14050dda5: xor r14, r10
    r14 = v6480;

    // 0x14050ddac: mov rcx, r14
    rcx = v6491;

    // 0x14050ddb3: mov r12, r14
    r12 = v6491;

    // 0x14050dddd: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5118;

    // 0x14050ddf5: mov r12, r10
    r12 = v6569;

    // 0x14050de02: mov r11, r15
    r11 = v6287;

    // 0x14050de05: xor r11, r10
    r11 = v6578;

    // 0x14050de0c: mov rcx, r11
    rcx = v6589;

    // 0x14050de13: mov rbx, r11
    rbx = v6589;

    // 0x14050de2e: mov rcx, rbx
    rcx = v6629;

    // 0x14050de31: sub rcx, rsi
    rcx = t99;

    // 0x14050de34: sub rcx, r13
    rcx = v6649;

    // 0x14050de37: sub rcx, rdx
    rcx = v6657;

    // 0x14050de3a: sub rcx, r9
    rcx = v6665;

    // 0x14050de47: add rax, rcx
    rax = t100;

    // 0x14050de4a: add r8, qword ptr [rbp - 0xf0]
    r8 = t101;

    // 0x14050de51: add r8, r9
    r8 = v6691;

    // 0x14050de5e: add rcx, r8
    rcx = t102;

    // 0x14050de69: add rcx, rax
    rcx = v6709;

    // 0x14050de70: mov rax, qword ptr [rbp - 0xe8]
    rax = v2983;

    // 0x14050de77: sub rax, r15
    rax = v6751;

    // 0x14050de7a: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5310;

    // 0x14050de7e: imul rdx, rax
    rdx = v6753;

    // 0x14050de8c: mov r8, qword ptr [rbp - 0x70]
    r8 = v2805;

    // 0x14050de93: lea rcx, [r15 + rdx]
    rcx = v6763;

    // 0x14050de97: sub rdi, rcx
    rdi = t103;

    // 0x14050dea4: add rsi, rdi
    rsi = t104;

    // 0x14050dea7: mov r9, qword ptr [rbp - 0x30]
    r9 = v5616;

    // 0x14050deab: imul rsi, r9
    rsi = v6790;

    // 0x14050deaf: add rdx, rsi
    rdx = t105;

    // 0x14050deb2: sub rax, rdx
    rax = t106;

    // 0x14050deb5: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3174;

    // 0x14050debc: sub rdx, rcx
    rdx = t107;

    // 0x14050debf: sub rdx, rsi
    rdx = t108;

    // 0x14050dec2: add rsi, rcx
    rsi = t109;

    // 0x14050dec5: mov rcx, rax
    rcx = v6812;

    // 0x14050dec8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5649;

    // 0x14050decc: imul rcx, rdi
    rcx = t110;

    // 0x14050ded0: sub rdx, rcx
    rdx = t111;

    // 0x14050ded3: sub rax, rcx
    rax = t112;

    // 0x14050ded6: add rsi, rcx
    rsi = t113;

    // 0x14050ded9: mov r15, qword ptr [rbp - 0x18]
    r15 = v6168;

    // 0x14050dedd: or r15, qword ptr [rbp - 0x40]
    r15 = v6014;

    // 0x14050deec: sub rax, rdx
    rax = v6862;

    // 0x14050deef: add rsi, rdx
    rsi = v6870;

    // 0x14050def2: mov rcx, r12
    rcx = v6576;

    // 0x14050def5: or rcx, qword ptr [rbp - 0x50]
    rcx = v6454;

    // 0x14050df01: add rsi, rax
    rsi = v6910;

    // 0x14050df11: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3029;

    // 0x14050df18: sub rax, r13
    rax = t114;

    // 0x14050df25: add rcx, rax
    rcx = t115;

    // 0x14050df28: mov r8, rdi
    r8 = v6848;

    // 0x14050df2b: or r8, r9
    r8 = t116;

    // 0x14050df2e: imul r8, rcx
    r8 = t117;

    // 0x14050df32: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3109;

    // 0x14050df39: mov rcx, r9
    rcx = v6992;

    // 0x14050df4a: mov rax, rcx
    rax = v6996;

    // 0x14050df50: mov rdi, rax
    rdi = v7007;

    // 0x14050df76: add rax, rdi
    rax = v7012;

    // 0x14050df7b: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5150;

    // 0x14050dfb4: mov rcx, rax
    rcx = v7048;

    // 0x14050dfc0: mov r11, rax
    r11 = v7048;

    // 0x14050dff7: mov rbx, rax
    rbx = v7048;

    // 0x14050e036: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x14050e03d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6732;

    // 0x14050e069: lea rax, [r8 + r13]
    rax = t118;

    // 0x14050e06d: mov rcx, r14
    rcx = v7450;

    // 0x14050e070: sub rcx, rax
    rcx = t119;

    // 0x14050e077: add rax, rcx
    rax = v7457;

    // 0x14050e07a: add rcx, r8
    rcx = v6988;

    // 0x14050e07d: neg rcx
    rcx = t120;

    // 0x14050e085: add rcx, rax
    rcx = v7473;

    // 0x14050e08c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3187;

    // 0x14050e093: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3044;

    // 0x14050e097: sub rcx, rsi
    rcx = t121;

    // 0x14050e09a: mov al, byte ptr [rbp - 0xa0]
    rax = t122;

    // 0x14050e0a4: or al, dil
    rax = t123;

    // 0x14050e0af: or r8, qword ptr [rbp - 0x10]
    r8 = v7545;

    // 0x14050e0b3: mov rax, rcx
    rax = v7524;

    // 0x14050e0b6: imul rax, r8
    rax = v7559;

    // 0x14050e0ba: add rax, rsi
    rax = t124;

    // 0x14050e0c1: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3096;

    // 0x14050e0c8: mov rax, qword ptr [rbp - 0x80]
    rax = v3070;

    // 0x14050e0cc: sub rax, rcx
    rax = t125;

    // 0x14050e0cf: imul rax, r8
    rax = v7588;

    // 0x14050e0d3: mov r9, r8
    r9 = v7552;

    // 0x14050e0dd: add rax, rcx
    rax = t126;

    // 0x14050e0e7: mov r8, rdx
    r8 = v7384;

    // 0x14050e0f4: mov rdx, qword ptr [rbp - 0x90]
    rdx = v2895;

    // 0x14050e127: imul rcx, r9
    rcx = v7644;

    // 0x14050e157: mov cl, byte ptr [rbp - 2]
    rcx = t127;

    // 0x14050e15a: or cl, al
    rcx = t127;

    // 0x14050e15c: and cl, dl
    rcx = t128;

    // 0x14050e15e: movzx ebx, cl
    rbx = t129;

    // 0x14050e161: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6014;

    // 0x14050e165: or rbx, rdi
    rbx = v7739;

    // 0x14050e172: mov r9, qword ptr [rbp - 0x20]
    r9 = v5310;

    // 0x14050e176: imul rax, r9
    rax = v7750;

    // 0x14050e187: mov r13, qword ptr [rbp - 0x30]
    r13 = v5616;

    // 0x14050e18b: imul rdx, r13
    rdx = v7760;

    // 0x14050e1a3: mov r11, qword ptr [rbp - 0x48]
    r11 = v5649;

    // 0x14050e1a7: imul rdx, r11
    rdx = t130;

    // 0x14050e1af: sub rax, rdx
    rax = t131;

    // 0x14050e1bc: add r8, rax
    r8 = t132;

    // 0x14050e1c7: or rdi, r13
    rdi = v7768;

    // 0x14050e1ca: mov rcx, rsi
    rcx = v7520;

    // 0x14050e1cd: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3202;

    // 0x14050e1d1: sub rcx, rdx
    rcx = v7860;

    // 0x14050e1de: imul r12, r9
    r12 = v7872;

    // 0x14050e1e2: mov rsi, r9
    rsi = v7752;

    // 0x14050e1e5: imul rsi, rcx
    rsi = v7864;

    // 0x14050e1e9: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3135;

    // 0x14050e1f0: xor r10, r15
    r10 = t133;

    // 0x14050e1f3: add rdx, rsi
    rdx = v7880;

    // 0x14050e1f6: sub r10, rdx
    r10 = t134;

    // 0x14050e1f9: imul r10, r13
    r10 = v7901;

    // 0x14050e1fd: add rsi, r10
    rsi = t135;

    // 0x14050e200: sub rcx, rsi
    rcx = t136;

    // 0x14050e203: add r10, rdx
    r10 = t137;

    // 0x14050e206: or rdi, r11
    rdi = t138;

    // 0x14050e209: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6168;

    // 0x14050e20d: or rdi, rsi
    rdi = v7937;

    // 0x14050e210: or rbx, rsi
    rbx = v7743;

    // 0x14050e213: sub rax, r8
    rax = v7820;

    // 0x14050e220: add r9, rax
    r9 = t139;

    // 0x14050e22b: sub rax, r9
    rax = v7960;

    // 0x14050e238: add rsi, rax
    rsi = t140;

    // 0x14050e23b: mov r8, qword ptr [rbp - 0x38]
    r8 = v6920;

    // 0x14050e23f: or rbx, r8
    rbx = v7953;

    // 0x14050e246: mov r13, rcx
    r13 = v7921;

    // 0x14050e249: imul r13, r11
    r13 = t141;

    // 0x14050e24d: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4231;

    // 0x14050e256: sub rdx, r10
    rdx = t142;

    // 0x14050e259: sub rdx, r13
    rdx = t143;

    // 0x14050e25c: mov rbx, qword ptr [rbp - 0x108]
    rbx = v6880;

    // 0x14050e26b: sub rcx, r13
    rcx = t144;

    // 0x14050e26e: sub rcx, rdx
    rcx = v8076;

    // 0x14050e284: or r8, rdi
    r8 = v7946;

    // 0x14050e291: imul rdx, r8
    rdx = t145;

    // 0x14050e29f: add rcx, rdx
    rcx = t146;

    // 0x14050e2a2: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t147;

    // 0x14050e2aa: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2673;

    // 0x14050e2b8: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3109;

    // 0x14050e2bf: sub r14, r11
    r14 = v7450;

    // 0x14050e2d8: sub rcx, r11
    rcx = v8178;

    // 0x14050e2db: sub rcx, r14
    rcx = v8182;

    // 0x14050e2f0: add rdx, r14
    rdx = v8172;

    // 0x14050e2fa: mov r8, qword ptr [rbp - 0x10]
    r8 = v6576;

    // 0x14050e302: add rdx, rcx
    rdx = v8220;

    // 0x14050e30c: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v2983;

    // 0x14050e313: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3122;

    // 0x14050e31a: sub rdx, rcx
    rdx = t148;

    // 0x14050e31d: imul rdx, qword ptr [rbp - 0xa0]
    rdx = v8259;

    // 0x14050e325: add rdx, rcx
    rdx = t149;

    // 0x14050e33d: imul rdx, r15
    rdx = t150;

    // 0x14050e341: imul rdi, r15
    rdi = t151;

    // 0x14050e34f: mov r14, rdi
    r14 = v8298;

    // 0x14050e352: imul r14, rbx
    r14 = t152;

    // 0x14050e356: add r14, rdx
    r14 = t153;

    // 0x14050e359: imul rdi, rcx
    rdi = t154;

    // 0x14050e371: or rax, r9
    rax = v8329;

    // 0x14050e37e: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3029;

    // 0x14050e385: and rcx, rdx
    rcx = t155;

    // 0x14050e388: shr rdx, 0x25
    rdx = t156;

    // 0x14050e38f: lea esi, [rax + rdx]
    rsi = t157;

    // 0x14050e394: sub esi, eax
    rsi = t157;

    // 0x14050e396: shl rsi, 0x25
    rsi = t158;

    // 0x14050e39a: or rcx, rsi
    rcx = t159;

    // 0x14050e3a7: imul rax, rcx
    rax = t160;

    // 0x14050e3af: imul rcx, r15
    rcx = t161;

    // 0x14050e3b3: add rcx, rdi
    rcx = t162;

    // 0x14050e3b6: add rax, rcx
    rax = t163;

    // 0x14050e3b9: imul rbx, r15
    rbx = t164;

    // 0x14050e3bd: add rbx, rdi
    rbx = t165;

    // 0x14050e3c0: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6454;

    // 0x14050e3c8: add r14, rax
    r14 = v8310;

    // 0x14050e3cb: sub rbx, rax
    rbx = v8446;

    // 0x14050e3ce: mov rdi, r8
    rdi = v8230;

    // 0x14050e3d5: add rbx, r14
    rbx = v8460;

    // 0x14050e3d8: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2673;

    // 0x14050e3e6: mov rax, qword ptr [rbp - 0x88]
    rax = v3174;

    // 0x14050e3ed: sub rax, r11
    rax = v8503;

    // 0x14050e3f0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8013;

    // 0x14050e3f4: imul rdx, rax
    rdx = t166;

    // 0x14050e3f8: add rdx, r11
    rdx = v8515;

    // 0x14050e402: add r10, r13
    r10 = t167;

    // 0x14050e405: add r10, qword ptr [rbp - 0x58]
    r10 = v8538;

    // 0x14050e409: add r10, qword ptr [rbp - 0xb8]
    r10 = v8546;

    // 0x14050e417: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4953;

    // 0x14050e41b: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5720;

    // 0x14050e422: sub rdx, rcx
    rdx = t168;

    // 0x14050e42f: add rax, rdx
    rax = t169;

    // 0x14050e432: imul rax, qword ptr [rbp - 0x48]
    rax = t170;

    // 0x14050e437: add rax, rcx
    rax = t171;

    // 0x14050e444: sub rcx, rax
    rcx = t172;

    // 0x14050e44b: add rcx, rax
    rcx = v8599;

    // 0x14050e44e: mov rdx, qword ptr [rbp - 0x118]
    rdx = v6629;

    // 0x14050e455: sub rdx, rcx
    rdx = t173;

    // 0x14050e462: add rax, rdx
    rax = t174;

    // 0x14050e469: add rcx, qword ptr [rbp - 0xf0]
    rcx = t175;

    // 0x14050e47a: add rdx, rcx
    rdx = t176;

    // 0x14050e47d: add rdx, rax
    rdx = v8663;

    // 0x14050e492: add r12, qword ptr [rbp - 0x78]
    r12 = t177;

    // 0x14050e496: add r12, qword ptr [rbp - 0x70]
    r12 = v8706;

    // 0x14050e49a: add r12, qword ptr [rbp - 0x68]
    r12 = v8714;

    // 0x14050e49e: add r12, qword ptr [rbp - 0x20]
    r12 = v8722;

    // 0x14050e4ac: add rax, r12
    rax = t178;

    // 0x14050e4af: add rax, qword ptr [rbp - 0x28]
    rax = t179;

    // 0x14050e4b3: mov r12, r8
    r12 = v8490;

    // 0x14050e4bd: pop rbp
    rbp = v2057;

    // 0x14040c590: mov rsp, r12
    rsp = v8756;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6942;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7501;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7565;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7613;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8145;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8236;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8271;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8482;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8519;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8554;

    // 0x14038d2f8: pop rax
    rax = v8816;

    // 0x14038d313: pop rax
    rax = v9084;

    // 0x14038d3d5: pop rbx
    rbx = v8834;

    // 0x14038d3d6: pop rax
    rax = v9131;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v9193;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9509;

    // 0x14038efcd: mov rsp, r12
    rsp = v9476;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t180;
    zmm0 = t181;
    zmm0 = t182;
    zmm0 = t183;
    zmm0 = t184;
    zmm0 = t185;
    zmm0 = t186;
    zmm0 = t187;
    zmm0 = t188;
    zmm0 = t189;

    // 0x14038f004: mov r12, rsp
    r12 = v9549;

    // 0x141d0f84f: mov rsi, qword ptr [r12]
    rsi = v8784;

    // 0x141d0f853: mov edi, dword ptr [r12 + 0x28]
    rdi = t190;

    // 0x141d0f858: mov r8, qword ptr [r12 + 0x40]
    r8 = v8794;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v8796;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v8804;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v8818;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v8820;

    // 0x141d0f88a: mov r14, qword ptr [r12 + 0x118]
    r14 = v8826;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v9206;

    // 0x141d0f89a: mov r13, qword ptr [r12 + 0x150]
    r13 = v8836;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v8840;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t191;

    // 0x141d0f943: xor rsi, rdx
    rsi = t192;

    // 0x141d0f964: xor rcx, rdx
    rcx = t193;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v10751;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v10827;

    // 0x14045d391: mov rsp, r12
    rsp = v10524;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10861;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v8790;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v10707;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v10722;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v8814;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v10788;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10806;

    // 0x14038d470: mov r10, qword ptr [rsp + 0x128]
    r10 = 0x0;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10827;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v8836;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10859;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10977;

    // 0x1401b0888: mov rdi, rcx
    rdi = v10921;

    // 0x1401b0895: mov rdx, rcx
    rdx = v10921;

    // 0x1401b0898: imul rdx, rax
    rdx = t194;

    // 0x1401b089c: mov rbx, rdx
    rbx = v11051;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t195;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v11051;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t196;

    // 0x1401b08aa: shr rbx, cl
    rbx = t197;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t198;

    // 0x1401b08b0: imul rbx, rax
    rbx = t199;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t200;

    // 0x1401b08c1: imul rax, rbx
    rax = t201;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t202;

    // 0x1401b08d2: xor rcx, rax
    rcx = t203;

    // 0x1401b08df: imul rax, rbx
    rax = t204;

    // 0x1401b08ed: xor r8, rax
    r8 = t205;

    // 0x1401b08fa: imul rax, rbx
    rax = t206;

    // 0x1401b0905: sub r9, rax
    r9 = t207;

    // 0x1401b0908: xor edx, edx
    rdx = 0x0;

    // 0x1401b090a: call r9
    rsp = 0x7fff001feee8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t215;
    *(uint8_t*)0x7fff001fee76 = t216;
    *(uint8_t*)0x7fff001fee75 = t217;
    *(uint8_t*)0x7fff001fee74 = t218;
    *(uint8_t*)0x7fff001fee73 = t219;
    *(uint8_t*)0x7fff001fee72 = t220;
    *(uint8_t*)0x7fff001fee71 = t221;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t222;
    *(uint8_t*)0x7fff001fee96 = t223;
    *(uint8_t*)0x7fff001fee95 = t224;
    *(uint8_t*)0x7fff001fee94 = t225;
    *(uint8_t*)0x7fff001fee93 = t226;
    *(uint8_t*)0x7fff001fee92 = t227;
    *(uint8_t*)0x7fff001fee91 = t228;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t229;
    *(uint8_t*)0x7fff001feece = t230;
    *(uint8_t*)0x7fff001feecd = t231;
    *(uint8_t*)0x7fff001feecc = t232;
    *(uint8_t*)0x7fff001feecb = t233;
    *(uint8_t*)0x7fff001feeca = t234;
    *(uint8_t*)0x7fff001feec9 = t235;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t236;
    *(uint8_t*)0x7fff001fee26 = t237;
    *(uint8_t*)0x7fff001fee25 = t238;
    *(uint8_t*)0x7fff001fee24 = t239;
    *(uint8_t*)0x7fff001fee23 = t240;
    *(uint8_t*)0x7fff001fee22 = t241;
    *(uint8_t*)0x7fff001fee21 = t242;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t243;
    *(uint8_t*)0x7fff001fef2e = t244;
    *(uint8_t*)0x7fff001fef2d = t245;
    *(uint8_t*)0x7fff001fef2c = t246;
    *(uint8_t*)0x7fff001fef2b = t247;
    *(uint8_t*)0x7fff001fef2a = t248;
    *(uint8_t*)0x7fff001fef29 = t249;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t250;
    *(uint8_t*)0x7fff001fef3e = t251;
    *(uint8_t*)0x7fff001fef3d = t252;
    *(uint8_t*)0x7fff001fef3c = t253;
    *(uint8_t*)0x7fff001fef3b = t254;
    *(uint8_t*)0x7fff001fef3a = t255;
    *(uint8_t*)0x7fff001fef39 = t256;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t257;
    *(uint8_t*)0x7fff001fef46 = t258;
    *(uint8_t*)0x7fff001fef45 = t259;
    *(uint8_t*)0x7fff001fef44 = t260;
    *(uint8_t*)0x7fff001fef43 = t261;
    *(uint8_t*)0x7fff001fef42 = t262;
    *(uint8_t*)0x7fff001fef41 = t263;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t264;
    *(uint8_t*)0x7fff001fef66 = t265;
    *(uint8_t*)0x7fff001fef65 = t266;
    *(uint8_t*)0x7fff001fef64 = t267;
    *(uint8_t*)0x7fff001fef63 = t268;
    *(uint8_t*)0x7fff001fef62 = t269;
    *(uint8_t*)0x7fff001fef61 = t270;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t271;
    *(uint8_t*)0x7fff001fef96 = t272;
    *(uint8_t*)0x7fff001fef95 = t273;
    *(uint8_t*)0x7fff001fef94 = t274;
    *(uint8_t*)0x7fff001fef93 = t275;
    *(uint8_t*)0x7fff001fef92 = t276;
    *(uint8_t*)0x7fff001fef91 = t277;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t278;
    *(uint8_t*)0x7fff001fef9e = t279;
    *(uint8_t*)0x7fff001fef9d = t280;
    *(uint8_t*)0x7fff001fef9c = t281;
    *(uint8_t*)0x7fff001fef9b = t282;
    *(uint8_t*)0x7fff001fef9a = t283;
    *(uint8_t*)0x7fff001fef99 = t284;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t285;
    *(uint8_t*)0x7fff001fefb6 = t286;
    *(uint8_t*)0x7fff001fefb5 = t287;
    *(uint8_t*)0x7fff001fefb4 = t288;
    *(uint8_t*)0x7fff001fefb3 = t289;
    *(uint8_t*)0x7fff001fefb2 = t290;
    *(uint8_t*)0x7fff001fefb1 = t291;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403b6515: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140231d09: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140231d1a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14050d0c7: push rbp
    *(uint8_t*)0x7fff001fee37 = t264;
    *(uint8_t*)0x7fff001fee36 = t265;
    *(uint8_t*)0x7fff001fee35 = t266;
    *(uint8_t*)0x7fff001fee34 = t267;
    *(uint8_t*)0x7fff001fee33 = t268;
    *(uint8_t*)0x7fff001fee32 = t269;
    *(uint8_t*)0x7fff001fee31 = t270;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14050d0d6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd;
    *(uint8_t*)0x7fff001fed46 = 0x15;
    *(uint8_t*)0x7fff001fed45 = 0x69;
    *(uint8_t*)0x7fff001fed44 = 0xea;
    *(uint8_t*)0x7fff001fed43 = 0xe2;
    *(uint8_t*)0x7fff001fed42 = 0x47;
    *(uint8_t*)0x7fff001fed41 = 0xa4;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x14050d0ef: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2699f2414f42e1fd;

    // 0x14050d100: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe1b3b9ecc86357d7;

    // 0x14050d116: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf03d4d621e8d3c5a;

    // 0x14050d11c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2852;

    // 0x14050d12c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xe1b3b9ecc86357d8;

    // 0x14050d132: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2882;

    // 0x14050d14a: cmp r13, rax
    *(bytes<0>*)<sym> = 0x2699f2414f42e1fe;

    // 0x14050d153: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2914;

    // 0x14050d174: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2944;

    // 0x14050d190: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t292;
    *(uint8_t*)0x7fff001fed4e = t293;
    *(uint8_t*)0x7fff001fed4d = t294;
    *(uint8_t*)0x7fff001fed4c = t295;
    *(uint8_t*)0x7fff001fed4b = t296;
    *(uint8_t*)0x7fff001fed4a = t297;
    *(uint8_t*)0x7fff001fed49 = t298;
    *(uint64_t*)0x7fff001fed48 = v2983;

    // 0x14050d1a1: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v2895;

    // 0x14050d1b0: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t299;
    *(uint8_t*)0x7fff001fed76 = t300;
    *(uint8_t*)0x7fff001fed75 = t301;
    *(uint8_t*)0x7fff001fed74 = t302;
    *(uint8_t*)0x7fff001fed73 = t303;
    *(uint8_t*)0x7fff001fed72 = t304;
    *(uint8_t*)0x7fff001fed71 = t305;
    *(uint64_t*)0x7fff001fed70 = v3029;

    // 0x14050d1c5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3044;

    // 0x14050d1ce: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t306;
    *(uint8_t*)0x7fff001fede6 = t307;
    *(uint8_t*)0x7fff001fede5 = t308;
    *(uint8_t*)0x7fff001fede4 = t309;
    *(uint8_t*)0x7fff001fede3 = t310;
    *(uint8_t*)0x7fff001fede2 = t311;
    *(uint8_t*)0x7fff001fede1 = t312;
    *(uint64_t*)0x7fff001fede0 = v3057;

    // 0x14050d1da: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t313;
    *(uint8_t*)0x7fff001fedb6 = t314;
    *(uint8_t*)0x7fff001fedb5 = t315;
    *(uint8_t*)0x7fff001fedb4 = t316;
    *(uint8_t*)0x7fff001fedb3 = t317;
    *(uint8_t*)0x7fff001fedb2 = t318;
    *(uint8_t*)0x7fff001fedb1 = t319;
    *(uint64_t*)0x7fff001fedb0 = v3070;

    // 0x14050d1e6: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3083;

    // 0x14050d1f5: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t320;
    *(uint8_t*)0x7fff001fed66 = t321;
    *(uint8_t*)0x7fff001fed65 = t322;
    *(uint8_t*)0x7fff001fed64 = t323;
    *(uint8_t*)0x7fff001fed63 = t324;
    *(uint8_t*)0x7fff001fed62 = t325;
    *(uint8_t*)0x7fff001fed61 = t326;
    *(uint64_t*)0x7fff001fed60 = v3096;

    // 0x14050d204: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3109;

    // 0x14050d213: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t327;
    *(uint8_t*)0x7fff001fed56 = t328;
    *(uint8_t*)0x7fff001fed55 = t329;
    *(uint8_t*)0x7fff001fed54 = t330;
    *(uint8_t*)0x7fff001fed53 = t331;
    *(uint8_t*)0x7fff001fed52 = t332;
    *(uint8_t*)0x7fff001fed51 = t333;
    *(uint64_t*)0x7fff001fed50 = v3122;

    // 0x14050d222: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t334;
    *(uint8_t*)0x7fff001fed5e = t335;
    *(uint8_t*)0x7fff001fed5d = t336;
    *(uint8_t*)0x7fff001fed5c = t337;
    *(uint8_t*)0x7fff001fed5b = t338;
    *(uint8_t*)0x7fff001fed5a = t339;
    *(uint8_t*)0x7fff001fed59 = t340;
    *(uint64_t*)0x7fff001fed58 = v3135;

    // 0x14050d231: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t341;
    *(uint8_t*)0x7fff001fedde = t342;
    *(uint8_t*)0x7fff001feddd = t343;
    *(uint8_t*)0x7fff001feddc = t344;
    *(uint8_t*)0x7fff001feddb = t345;
    *(uint8_t*)0x7fff001fedda = t346;
    *(uint8_t*)0x7fff001fedd9 = t347;
    *(uint64_t*)0x7fff001fedd8 = v3148;

    // 0x14050d23d: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t348;
    *(uint8_t*)0x7fff001fedf6 = t349;
    *(uint8_t*)0x7fff001fedf5 = t350;
    *(uint8_t*)0x7fff001fedf4 = t351;
    *(uint8_t*)0x7fff001fedf3 = t352;
    *(uint8_t*)0x7fff001fedf2 = t353;
    *(uint8_t*)0x7fff001fedf1 = t354;
    *(uint64_t*)0x7fff001fedf0 = v3161;

    // 0x14050d249: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t355;
    *(uint8_t*)0x7fff001fedae = t356;
    *(uint8_t*)0x7fff001fedad = t357;
    *(uint8_t*)0x7fff001fedac = t358;
    *(uint8_t*)0x7fff001fedab = t359;
    *(uint8_t*)0x7fff001fedaa = t360;
    *(uint8_t*)0x7fff001feda9 = t361;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x14050d258: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t362;
    *(uint8_t*)0x7fff001fed7e = t363;
    *(uint8_t*)0x7fff001fed7d = t364;
    *(uint8_t*)0x7fff001fed7c = t365;
    *(uint8_t*)0x7fff001fed7b = t366;
    *(uint8_t*)0x7fff001fed7a = t367;
    *(uint8_t*)0x7fff001fed79 = t368;
    *(uint64_t*)0x7fff001fed78 = v3187;

    // 0x14050d290: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3233;

    // 0x14050d2b4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3271;

    // 0x14050d2d5: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3309;

    // 0x14050d2e9: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14050d347: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3215;

    // 0x14050d3ce: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3202;

    // 0x14050d3f7: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3625;

    // 0x14050d473: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3755;

    // 0x14050d49d: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v3791;

    // 0x14050d4c5: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t369;
    *(uint8_t*)0x7fff001fed36 = t370;
    *(uint8_t*)0x7fff001fed35 = t371;
    *(uint8_t*)0x7fff001fed34 = t372;
    *(uint8_t*)0x7fff001fed33 = t373;
    *(uint8_t*)0x7fff001fed32 = t374;
    *(uint8_t*)0x7fff001fed31 = t375;
    *(uint64_t*)0x7fff001fed30 = v3842;

    // 0x14050d4cd: mov qword ptr [rdi + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t376;
    *(uint8_t*)0x7fff001fed36 = t377;
    *(uint8_t*)0x7fff001fed35 = t378;
    *(uint8_t*)0x7fff001fed34 = t379;
    *(uint8_t*)0x7fff001fed33 = t380;
    *(uint8_t*)0x7fff001fed32 = t381;
    *(uint8_t*)0x7fff001fed31 = t382;
    *(uint64_t*)0x7fff001fed30 = v3857;

    // 0x14050d4d8: mov qword ptr [r8 + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t383;
    *(uint8_t*)0x7fff001fed36 = t384;
    *(uint8_t*)0x7fff001fed35 = t385;
    *(uint8_t*)0x7fff001fed34 = t386;
    *(uint8_t*)0x7fff001fed33 = t387;
    *(uint8_t*)0x7fff001fed32 = t388;
    *(uint8_t*)0x7fff001fed31 = t389;
    *(uint64_t*)0x7fff001fed30 = v3870;

    // 0x14050d4e0: mov qword ptr [r12 + rdx], rcx
    *(uint64_t*)0x7fff001fed30 = v3883;

    // 0x14050d4e8: mov qword ptr [r15 + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t390;
    *(uint8_t*)0x7fff001fed36 = t391;
    *(uint8_t*)0x7fff001fed35 = t392;
    *(uint8_t*)0x7fff001fed34 = t393;
    *(uint8_t*)0x7fff001fed33 = t394;
    *(uint8_t*)0x7fff001fed32 = t395;
    *(uint8_t*)0x7fff001fed31 = t396;
    *(uint64_t*)0x7fff001fed30 = v3896;

    // 0x14050d4f3: mov qword ptr [rbx + rdx], rcx
    *(uint8_t*)0x7fff001fed37 = t397;
    *(uint8_t*)0x7fff001fed36 = t398;
    *(uint8_t*)0x7fff001fed35 = t399;
    *(uint8_t*)0x7fff001fed34 = t400;
    *(uint8_t*)0x7fff001fed33 = t401;
    *(uint8_t*)0x7fff001fed32 = t402;
    *(uint8_t*)0x7fff001fed31 = t403;
    *(uint64_t*)0x7fff001fed30 = v3909;

    // 0x14050d52c: mov qword ptr [rsi + r12], rcx
    *(uint8_t*)0x7fff001fed37 = t404;
    *(uint8_t*)0x7fff001fed36 = t405;
    *(uint8_t*)0x7fff001fed35 = t406;
    *(uint8_t*)0x7fff001fed34 = t407;
    *(uint8_t*)0x7fff001fed33 = t408;
    *(uint8_t*)0x7fff001fed32 = t409;
    *(uint8_t*)0x7fff001fed31 = t410;
    *(uint64_t*)0x7fff001fed30 = v3966;

    // 0x14050d534: mov qword ptr [r9 + r12], rcx
    *(uint8_t*)0x7fff001fed37 = t411;
    *(uint8_t*)0x7fff001fed36 = t412;
    *(uint8_t*)0x7fff001fed35 = t413;
    *(uint8_t*)0x7fff001fed34 = t414;
    *(uint8_t*)0x7fff001fed33 = t415;
    *(uint8_t*)0x7fff001fed32 = t416;
    *(uint8_t*)0x7fff001fed31 = t417;
    *(uint64_t*)0x7fff001fed30 = v3981;

    // 0x14050d54d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050d567: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4045;

    // 0x14050d602: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4231;

    // 0x14050d646: mov qword ptr [rcx + r12], rdx
    *(uint64_t*)0x7fff001fed30 = v4274;

    // 0x14050d678: mov qword ptr [rcx + r12], rax
    *(uint64_t*)0x7fff001fed30 = v4342;

    // 0x14050d6bc: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4412;

    // 0x14050d6c4: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4431;

    // 0x14050d899: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v4953;

    // 0x14050d924: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5118;

    // 0x14050d937: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5150;

    // 0x14050d99b: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf7;
    *(uint64_t*)0x7fff001ff008 = v4796;

    // 0x14050d9b3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2b32e42f103a79dc;

    // 0x14050d9c6: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5310;

    // 0x14050dacf: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5616;

    // 0x14050dae2: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t418;
    *(uint8_t*)0x7fff001fee2e = t418;

    // 0x14050dae6: and ecx, r8d
    *(bytes<0>*)<sym> = t419;

    // 0x14050daec: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t420;
    *(uint8_t*)0x7fff001fedee = t421;
    *(uint8_t*)0x7fff001feded = t422;
    *(uint8_t*)0x7fff001fedec = t423;
    *(uint8_t*)0x7fff001fedeb = t424;
    *(uint8_t*)0x7fff001fedea = t425;
    *(uint8_t*)0x7fff001fede9 = t426;
    *(uint64_t*)0x7fff001fede8 = v5649;

    // 0x14050db1f: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t427;
    *(uint8_t*)0x7fff001fed9e = t428;
    *(uint8_t*)0x7fff001fed9d = t429;
    *(uint8_t*)0x7fff001fed9c = t430;
    *(uint8_t*)0x7fff001fed9b = t431;
    *(uint8_t*)0x7fff001fed9a = t432;
    *(uint8_t*)0x7fff001fed99 = t433;
    *(uint64_t*)0x7fff001fed98 = v5720;

    // 0x14050dbff: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v2805;

    // 0x14050dc1b: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v6014;

    // 0x14050dc67: cmp r9, rcx
    *(bytes<0>*)<sym> = t434;

    // 0x14050dc9f: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6168;

    // 0x14050dd8a: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v6454;

    // 0x14050ddd3: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xcef52ba0f1844b07;

    // 0x14050de27: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = 0x27;
    *(uint8_t*)0x7fff001fed1e = 0xb5;
    *(uint8_t*)0x7fff001fed1d = 0xeb;
    *(uint8_t*)0x7fff001fed1c = 0xb4;
    *(uint8_t*)0x7fff001fed1b = 0x17;
    *(uint8_t*)0x7fff001fed1a = 0x13;
    *(uint8_t*)0x7fff001fed19 = 0x13;
    *(uint64_t*)0x7fff001fed18 = v6629;

    // 0x14050de61: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v6576;

    // 0x14050de6c: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t435;
    *(uint8_t*)0x7fff001fee0e = t436;
    *(uint8_t*)0x7fff001fee0d = t437;
    *(uint8_t*)0x7fff001fee0c = t438;
    *(uint8_t*)0x7fff001fee0b = t439;
    *(uint8_t*)0x7fff001fee0a = t440;
    *(uint8_t*)0x7fff001fee09 = t441;
    *(uint64_t*)0x7fff001fee08 = v6732;

    // 0x14050dee5: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6880;

    // 0x14050def9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6920;

    // 0x14050df82: movups xmmword ptr [rcx + r14], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x67;
    *(uint8_t*)0x7fff001fed36 = 0xd9;
    *(uint8_t*)0x7fff001fed35 = 0x38;
    *(uint8_t*)0x7fff001fed34 = 0xac;
    *(uint8_t*)0x7fff001fed33 = 0x33;
    *(uint8_t*)0x7fff001fed32 = 0x9e;
    *(uint8_t*)0x7fff001fed31 = 0xe0;
    *(uint128_t*)0x7fff001fed30 = 0x67d938ac339ee0e6;

    // 0x14050dfd1: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050dfd8: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x3e5a3a;

    // 0x14050e017: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050e027: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14050e034: cmp ecx, edi
    *(bytes<0>*)<sym> = 0xdaac5f;

    // 0x14050e041: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t442;
    *(uint8_t*)0x7fff001fee46 = t443;
    *(uint8_t*)0x7fff001fee45 = t444;
    *(uint8_t*)0x7fff001fee44 = t445;
    *(uint8_t*)0x7fff001fee43 = t446;
    *(uint8_t*)0x7fff001fee42 = t447;
    *(uint8_t*)0x7fff001fee41 = t448;
    *(uint64_t*)0x7fff001fee40 = v7386;

    // 0x14050e044: mov qword ptr [rdx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t449;
    *(uint8_t*)0x7fff001fee4e = t450;
    *(uint8_t*)0x7fff001fee4d = t451;
    *(uint8_t*)0x7fff001fee4c = t452;
    *(uint8_t*)0x7fff001fee4b = t453;
    *(uint8_t*)0x7fff001fee4a = t454;
    *(uint8_t*)0x7fff001fee49 = t455;
    *(uint64_t*)0x7fff001fee48 = v6942;

    // 0x14050e088: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t456;
    *(uint8_t*)0x7fff001fee76 = t457;
    *(uint8_t*)0x7fff001fee75 = t458;
    *(uint8_t*)0x7fff001fee74 = t459;
    *(uint8_t*)0x7fff001fee73 = t460;
    *(uint8_t*)0x7fff001fee72 = t461;
    *(uint8_t*)0x7fff001fee71 = t462;
    *(uint64_t*)0x7fff001fee70 = v7501;

    // 0x14050e0bd: mov qword ptr [rdx + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t463;
    *(uint8_t*)0x7fff001fee8e = t464;
    *(uint8_t*)0x7fff001fee8d = t465;
    *(uint8_t*)0x7fff001fee8c = t466;
    *(uint8_t*)0x7fff001fee8b = t467;
    *(uint8_t*)0x7fff001fee8a = t468;
    *(uint8_t*)0x7fff001fee89 = t469;
    *(uint64_t*)0x7fff001fee88 = v7565;

    // 0x14050e0d6: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v7552;

    // 0x14050e0e0: mov qword ptr [rdx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t470;
    *(uint8_t*)0x7fff001feece = t471;
    *(uint8_t*)0x7fff001feecd = t472;
    *(uint8_t*)0x7fff001feecc = t473;
    *(uint8_t*)0x7fff001feecb = t474;
    *(uint8_t*)0x7fff001feeca = t475;
    *(uint8_t*)0x7fff001feec9 = t476;
    *(uint64_t*)0x7fff001feec8 = v7613;

    // 0x14050e12e: mov qword ptr [r8 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v7672;

    // 0x14050e15e: movzx ebx, cl
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x14050e18f: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v7770;

    // 0x14050e1ab: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t479;
    *(uint8_t*)0x7fff001fedbe = t480;
    *(uint8_t*)0x7fff001fedbd = t481;
    *(uint8_t*)0x7fff001fedbc = t482;
    *(uint8_t*)0x7fff001fedbb = t483;
    *(uint8_t*)0x7fff001fedba = t484;
    *(uint8_t*)0x7fff001fedb9 = t485;
    *(uint64_t*)0x7fff001fedb8 = v7805;

    // 0x14050e1c3: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v7838;

    // 0x14050e227: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v7978;

    // 0x14050e242: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t486;
    *(uint8_t*)0x7fff001fee1e = t487;
    *(uint8_t*)0x7fff001fee1d = t488;
    *(uint8_t*)0x7fff001fee1c = t489;
    *(uint8_t*)0x7fff001fee1b = t490;
    *(uint8_t*)0x7fff001fee1a = t491;
    *(uint8_t*)0x7fff001fee19 = t492;
    *(uint64_t*)0x7fff001fee18 = v8013;

    // 0x14050e267: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v8061;

    // 0x14050e275: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v8092;

    // 0x14050e280: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8107;

    // 0x14050e2b1: mov qword ptr [rsi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v8145;

    // 0x14050e305: mov qword ptr [rsi + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v8236;

    // 0x14050e328: mov qword ptr [rsi + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t500;
    *(uint8_t*)0x7fff001fef3e = t501;
    *(uint8_t*)0x7fff001fef3d = t502;
    *(uint8_t*)0x7fff001fef3c = t503;
    *(uint8_t*)0x7fff001fef3b = t504;
    *(uint8_t*)0x7fff001fef3a = t505;
    *(uint8_t*)0x7fff001fef39 = t506;
    *(uint64_t*)0x7fff001fef38 = v8271;

    // 0x14050e38f: lea esi, [rax + rdx]
    *(bytes<0>*)<sym> = t507;

    // 0x14050e3df: mov qword ptr [r8 + 0x100], rbx
    *(uint8_t*)0x7fff001fef47 = t508;
    *(uint8_t*)0x7fff001fef46 = t509;
    *(uint8_t*)0x7fff001fef45 = t510;
    *(uint8_t*)0x7fff001fef44 = t511;
    *(uint8_t*)0x7fff001fef43 = t512;
    *(uint8_t*)0x7fff001fef42 = t513;
    *(uint8_t*)0x7fff001fef41 = t514;
    *(uint64_t*)0x7fff001fef40 = v8482;

    // 0x14050e3fb: mov qword ptr [r8 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t515;
    *(uint8_t*)0x7fff001fef9e = t516;
    *(uint8_t*)0x7fff001fef9d = t517;
    *(uint8_t*)0x7fff001fef9c = t518;
    *(uint8_t*)0x7fff001fef9b = t519;
    *(uint8_t*)0x7fff001fef9a = t520;
    *(uint8_t*)0x7fff001fef99 = t521;
    *(uint64_t*)0x7fff001fef98 = v8519;

    // 0x14050e410: mov qword ptr [r8 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t522;
    *(uint8_t*)0x7fff001fefb6 = t523;
    *(uint8_t*)0x7fff001fefb5 = t524;
    *(uint8_t*)0x7fff001fefb4 = t525;
    *(uint8_t*)0x7fff001fefb3 = t526;
    *(uint8_t*)0x7fff001fefb2 = t527;
    *(uint8_t*)0x7fff001fefb1 = t528;
    *(uint64_t*)0x7fff001fefb0 = v8554;

    // 0x14050e480: mov qword ptr [r8 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t529;
    *(uint8_t*)0x7fff001fefde = t530;
    *(uint8_t*)0x7fff001fefdd = t531;
    *(uint8_t*)0x7fff001fefdc = t532;
    *(uint8_t*)0x7fff001fefdb = t533;
    *(uint8_t*)0x7fff001fefda = t534;
    *(uint8_t*)0x7fff001fefd9 = t535;
    *(uint64_t*)0x7fff001fefd8 = v8671;

    // 0x14040c5a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0xc5;
    *(uint64_t*)0x7fff001feff8 = 0x14040c5a4;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t536;
    *(uint8_t*)0x7fff001fee3e = t537;
    *(uint8_t*)0x7fff001fee3d = t538;
    *(uint8_t*)0x7fff001fee3c = t539;
    *(uint8_t*)0x7fff001fee3b = t540;
    *(uint8_t*)0x7fff001fee3a = t541;
    *(uint8_t*)0x7fff001fee39 = t542;
    *(uint64_t*)0x7fff001fee38 = v8784;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t543;
    *(uint8_t*)0x7fff001fee66 = t544;
    *(uint8_t*)0x7fff001fee65 = t545;
    *(uint8_t*)0x7fff001fee64 = t546;
    *(uint8_t*)0x7fff001fee63 = t547;
    *(uint8_t*)0x7fff001fee62 = t548;
    *(uint8_t*)0x7fff001fee61 = t549;
    *(uint64_t*)0x7fff001fee60 = v8790;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint8_t*)0x7fff001fee7f = t550;
    *(uint8_t*)0x7fff001fee7e = t551;
    *(uint8_t*)0x7fff001fee7d = t552;
    *(uint8_t*)0x7fff001fee7c = t553;
    *(uint8_t*)0x7fff001fee7b = t554;
    *(uint8_t*)0x7fff001fee7a = t555;
    *(uint8_t*)0x7fff001fee79 = t556;
    *(uint64_t*)0x7fff001fee78 = v8794;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t557;
    *(uint8_t*)0x7fff001fee86 = t558;
    *(uint8_t*)0x7fff001fee85 = t559;
    *(uint8_t*)0x7fff001fee84 = t560;
    *(uint8_t*)0x7fff001fee83 = t561;
    *(uint8_t*)0x7fff001fee82 = t562;
    *(uint8_t*)0x7fff001fee81 = t563;
    *(uint64_t*)0x7fff001fee80 = v8796;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t564;
    *(uint8_t*)0x7fff001feebe = t565;
    *(uint8_t*)0x7fff001feebd = t566;
    *(uint8_t*)0x7fff001feebc = t567;
    *(uint8_t*)0x7fff001feebb = t568;
    *(uint8_t*)0x7fff001feeba = t569;
    *(uint8_t*)0x7fff001feeb9 = t570;
    *(uint64_t*)0x7fff001feeb8 = v8804;

    // 0x14038d2ed: push rax
    *(uint64_t*)0x7fff001fee28 = v8816;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v9070;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint64_t*)0x7fff001fee28 = v9084;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v9118;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint64_t*)0x7fff001fee20 = v9131;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t571;
    *(uint8_t*)0x7fff001fee1e = t572;
    *(uint8_t*)0x7fff001fee1d = t573;
    *(uint8_t*)0x7fff001fee1c = t574;
    *(uint8_t*)0x7fff001fee1b = t575;
    *(uint8_t*)0x7fff001fee1a = t576;
    *(uint8_t*)0x7fff001fee19 = t577;
    *(uint64_t*)0x7fff001fee18 = v8834;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9193;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t578;
    *(uint8_t*)0x7fff001fef1e = t579;
    *(uint8_t*)0x7fff001fef1d = t580;
    *(uint8_t*)0x7fff001fef1c = t581;
    *(uint8_t*)0x7fff001fef1b = t582;
    *(uint8_t*)0x7fff001fef1a = t583;
    *(uint8_t*)0x7fff001fef19 = t584;
    *(uint64_t*)0x7fff001fef18 = v8814;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint64_t*)0x7fff001fef20 = v9209;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t585;
    *(uint8_t*)0x7fff001fef2e = t586;
    *(uint8_t*)0x7fff001fef2d = t587;
    *(uint8_t*)0x7fff001fef2c = t588;
    *(uint8_t*)0x7fff001fef2b = t589;
    *(uint8_t*)0x7fff001fef2a = t590;
    *(uint8_t*)0x7fff001fef29 = t591;
    *(uint64_t*)0x7fff001fef28 = v8818;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t592;
    *(uint8_t*)0x7fff001fef36 = t593;
    *(uint8_t*)0x7fff001fef35 = t594;
    *(uint8_t*)0x7fff001fef34 = t595;
    *(uint8_t*)0x7fff001fef33 = t596;
    *(uint8_t*)0x7fff001fef32 = t597;
    *(uint8_t*)0x7fff001fef31 = t598;
    *(uint64_t*)0x7fff001fef30 = v8820;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8822;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t599;
    *(uint8_t*)0x7fff001fef56 = t600;
    *(uint8_t*)0x7fff001fef55 = t601;
    *(uint8_t*)0x7fff001fef54 = t602;
    *(uint8_t*)0x7fff001fef53 = t603;
    *(uint8_t*)0x7fff001fef52 = t604;
    *(uint8_t*)0x7fff001fef51 = t605;
    *(uint64_t*)0x7fff001fef50 = v8826;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v8828;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t606;
    *(uint8_t*)0x7fff001fef86 = t607;
    *(uint8_t*)0x7fff001fef85 = t608;
    *(uint8_t*)0x7fff001fef84 = t609;
    *(uint8_t*)0x7fff001fef83 = t610;
    *(uint8_t*)0x7fff001fef82 = t611;
    *(uint8_t*)0x7fff001fef81 = t612;
    *(uint64_t*)0x7fff001fef80 = v9206;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t613;
    *(uint8_t*)0x7fff001fef8e = t614;
    *(uint8_t*)0x7fff001fef8d = t615;
    *(uint8_t*)0x7fff001fef8c = t616;
    *(uint8_t*)0x7fff001fef8b = t617;
    *(uint8_t*)0x7fff001fef8a = t618;
    *(uint8_t*)0x7fff001fef89 = t619;
    *(uint64_t*)0x7fff001fef88 = v8836;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t620;
    *(uint8_t*)0x7fff001fefa6 = t621;
    *(uint8_t*)0x7fff001fefa5 = t622;
    *(uint8_t*)0x7fff001fefa4 = t623;
    *(uint8_t*)0x7fff001fefa3 = t624;
    *(uint8_t*)0x7fff001fefa2 = t625;
    *(uint8_t*)0x7fff001fefa1 = t626;
    *(uint64_t*)0x7fff001fefa0 = v8840;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9509;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9531;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t627;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v8897;
    *(uint8_t*)0x7fff001fed7e = v8898;
    *(uint8_t*)0x7fff001fed7d = v8899;
    *(uint8_t*)0x7fff001fed7c = v8900;
    *(uint8_t*)0x7fff001fed7b = v8901;
    *(uint8_t*)0x7fff001fed7a = v8902;
    *(uint8_t*)0x7fff001fed79 = v8903;
    *(uint8_t*)0x7fff001fed77 = v8878;
    *(uint8_t*)0x7fff001fed76 = v8879;
    *(uint8_t*)0x7fff001fed75 = v8880;
    *(uint8_t*)0x7fff001fed74 = v8881;
    *(uint8_t*)0x7fff001fed73 = v8882;
    *(uint8_t*)0x7fff001fed72 = v8883;
    *(uint8_t*)0x7fff001fed71 = v8884;
    *(uint128_t*)0x7fff001fed70 = v9564;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t628;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v8927;
    *(uint8_t*)0x7fff001fed9e = v8928;
    *(uint8_t*)0x7fff001fed9d = v8929;
    *(uint8_t*)0x7fff001fed9c = v8930;
    *(uint8_t*)0x7fff001fed9b = v8931;
    *(uint8_t*)0x7fff001fed9a = v8932;
    *(uint8_t*)0x7fff001fed99 = v8933;
    *(uint8_t*)0x7fff001fed97 = v8908;
    *(uint8_t*)0x7fff001fed96 = v8909;
    *(uint8_t*)0x7fff001fed95 = v8910;
    *(uint8_t*)0x7fff001fed94 = v8911;
    *(uint8_t*)0x7fff001fed93 = v8912;
    *(uint8_t*)0x7fff001fed92 = v8913;
    *(uint8_t*)0x7fff001fed91 = v8914;
    *(uint128_t*)0x7fff001fed90 = v9641;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t629;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v8968;
    *(uint8_t*)0x7fff001fedbe = v8969;
    *(uint8_t*)0x7fff001fedbd = v8970;
    *(uint8_t*)0x7fff001fedbc = v8971;
    *(uint8_t*)0x7fff001fedbb = v8972;
    *(uint8_t*)0x7fff001fedba = v8973;
    *(uint8_t*)0x7fff001fedb9 = v8974;
    *(uint8_t*)0x7fff001fedb7 = v8957;
    *(uint8_t*)0x7fff001fedb6 = v8958;
    *(uint8_t*)0x7fff001fedb5 = v8959;
    *(uint8_t*)0x7fff001fedb4 = v8960;
    *(uint8_t*)0x7fff001fedb3 = v8961;
    *(uint8_t*)0x7fff001fedb2 = v8962;
    *(uint8_t*)0x7fff001fedb1 = v8963;
    *(uint128_t*)0x7fff001fedb0 = v9718;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t630;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v9074;
    *(uint8_t*)0x7fff001fedfe = v9075;
    *(uint8_t*)0x7fff001fedfd = v9076;
    *(uint8_t*)0x7fff001fedfc = v9077;
    *(uint8_t*)0x7fff001fedfb = v9078;
    *(uint8_t*)0x7fff001fedfa = v9079;
    *(uint8_t*)0x7fff001fedf9 = v9080;
    *(uint8_t*)0x7fff001fedf7 = v9036;
    *(uint8_t*)0x7fff001fedf6 = v9037;
    *(uint8_t*)0x7fff001fedf5 = v9038;
    *(uint8_t*)0x7fff001fedf4 = v9039;
    *(uint8_t*)0x7fff001fedf3 = v9040;
    *(uint8_t*)0x7fff001fedf2 = v9041;
    *(uint8_t*)0x7fff001fedf1 = v9042;
    *(uint128_t*)0x7fff001fedf0 = v9871;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t631;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v9264;
    *(uint8_t*)0x7fff001fee5e = v9265;
    *(uint8_t*)0x7fff001fee5d = v9266;
    *(uint8_t*)0x7fff001fee5c = v9267;
    *(uint8_t*)0x7fff001fee5b = v9268;
    *(uint8_t*)0x7fff001fee5a = v9269;
    *(uint8_t*)0x7fff001fee59 = v9270;
    *(uint8_t*)0x7fff001fee57 = v9253;
    *(uint8_t*)0x7fff001fee56 = v9254;
    *(uint8_t*)0x7fff001fee55 = v9255;
    *(uint8_t*)0x7fff001fee54 = v9256;
    *(uint8_t*)0x7fff001fee53 = v9257;
    *(uint8_t*)0x7fff001fee52 = v9258;
    *(uint8_t*)0x7fff001fee51 = v9259;
    *(uint128_t*)0x7fff001fee50 = v10100;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t632;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v9286;
    *(uint8_t*)0x7fff001fee6e = v9287;
    *(uint8_t*)0x7fff001fee6d = v9288;
    *(uint8_t*)0x7fff001fee6c = v9289;
    *(uint8_t*)0x7fff001fee6b = v9290;
    *(uint8_t*)0x7fff001fee6a = v9291;
    *(uint8_t*)0x7fff001fee69 = v9292;
    *(uint8_t*)0x7fff001fee67 = v9275;
    *(uint8_t*)0x7fff001fee66 = v9276;
    *(uint8_t*)0x7fff001fee65 = v9277;
    *(uint8_t*)0x7fff001fee64 = v9278;
    *(uint8_t*)0x7fff001fee63 = v9279;
    *(uint8_t*)0x7fff001fee62 = v9280;
    *(uint8_t*)0x7fff001fee61 = v9281;
    *(uint128_t*)0x7fff001fee60 = v10139;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t633;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9327;
    *(uint8_t*)0x7fff001fee8e = v9328;
    *(uint8_t*)0x7fff001fee8d = v9329;
    *(uint8_t*)0x7fff001fee8c = v9330;
    *(uint8_t*)0x7fff001fee8b = v9331;
    *(uint8_t*)0x7fff001fee8a = v9332;
    *(uint8_t*)0x7fff001fee89 = v9333;
    *(uint8_t*)0x7fff001fee87 = v9308;
    *(uint8_t*)0x7fff001fee86 = v9309;
    *(uint8_t*)0x7fff001fee85 = v9310;
    *(uint8_t*)0x7fff001fee84 = v9311;
    *(uint8_t*)0x7fff001fee83 = v9312;
    *(uint8_t*)0x7fff001fee82 = v9313;
    *(uint8_t*)0x7fff001fee81 = v9314;
    *(uint128_t*)0x7fff001fee80 = v10216;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t634;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9387;
    *(uint8_t*)0x7fff001feebe = v9388;
    *(uint8_t*)0x7fff001feebd = v9389;
    *(uint8_t*)0x7fff001feebc = v9390;
    *(uint8_t*)0x7fff001feebb = v9391;
    *(uint8_t*)0x7fff001feeba = v9392;
    *(uint8_t*)0x7fff001feeb9 = v9393;
    *(uint8_t*)0x7fff001feeb7 = v9368;
    *(uint8_t*)0x7fff001feeb6 = v9369;
    *(uint8_t*)0x7fff001feeb5 = v9370;
    *(uint8_t*)0x7fff001feeb4 = v9371;
    *(uint8_t*)0x7fff001feeb3 = v9372;
    *(uint8_t*)0x7fff001feeb2 = v9373;
    *(uint8_t*)0x7fff001feeb1 = v9374;
    *(uint128_t*)0x7fff001feeb0 = v10331;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t635;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v9417;
    *(uint8_t*)0x7fff001feece = v9418;
    *(uint8_t*)0x7fff001feecd = v9419;
    *(uint8_t*)0x7fff001feecc = v9420;
    *(uint8_t*)0x7fff001feecb = v9421;
    *(uint8_t*)0x7fff001feeca = v9422;
    *(uint8_t*)0x7fff001feec9 = v9423;
    *(uint8_t*)0x7fff001feec7 = v9398;
    *(uint8_t*)0x7fff001feec6 = v9399;
    *(uint8_t*)0x7fff001feec5 = v9400;
    *(uint8_t*)0x7fff001feec4 = v9401;
    *(uint8_t*)0x7fff001feec3 = v9402;
    *(uint8_t*)0x7fff001feec2 = v9403;
    *(uint8_t*)0x7fff001feec1 = v9404;
    *(uint128_t*)0x7fff001feec0 = v10370;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t636;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v9428;
    *(uint8_t*)0x7fff001feede = v9429;
    *(uint8_t*)0x7fff001feedd = v9430;
    *(uint8_t*)0x7fff001feedc = v9431;
    *(uint8_t*)0x7fff001feedb = v9432;
    *(uint8_t*)0x7fff001feeda = v9433;
    *(uint8_t*)0x7fff001feed9 = v9434;
    *(uint8_t*)0x7fff001feed7 = v9409;
    *(uint8_t*)0x7fff001feed6 = v9410;
    *(uint8_t*)0x7fff001feed5 = v9411;
    *(uint8_t*)0x7fff001feed4 = v9412;
    *(uint8_t*)0x7fff001feed3 = v9413;
    *(uint8_t*)0x7fff001feed2 = v9414;
    *(uint8_t*)0x7fff001feed1 = v9415;
    *(uint128_t*)0x7fff001feed0 = v10409;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f853: mov edi, dword ptr [r12 + 0x28]
    *(bytes<0>*)<sym> = t637;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001feff7 = t638;
    *(uint8_t*)0x7fff001feff6 = t639;
    *(uint8_t*)0x7fff001feff5 = t640;
    *(uint8_t*)0x7fff001feff4 = t641;
    *(uint8_t*)0x7fff001feff3 = t642;
    *(uint8_t*)0x7fff001feff2 = t643;
    *(uint8_t*)0x7fff001feff1 = t644;
    *(uint64_t*)0x7fff001feff0 = v10562;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001fefef = t645;
    *(uint8_t*)0x7fff001fefee = t646;
    *(uint8_t*)0x7fff001fefed = t647;
    *(uint8_t*)0x7fff001fefec = t648;
    *(uint8_t*)0x7fff001fefeb = t649;
    *(uint8_t*)0x7fff001fefea = t650;
    *(uint8_t*)0x7fff001fefe9 = t651;
    *(uint64_t*)0x7fff001fefe8 = v10560;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t652;
    *(uint8_t*)0x7fff001fefe6 = t653;
    *(uint8_t*)0x7fff001fefe5 = t654;
    *(uint8_t*)0x7fff001fefe4 = t655;
    *(uint8_t*)0x7fff001fefe3 = t656;
    *(uint8_t*)0x7fff001fefe2 = t657;
    *(uint8_t*)0x7fff001fefe1 = t658;
    *(uint64_t*)0x7fff001fefe0 = v10550;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001fefdf = t659;
    *(uint8_t*)0x7fff001fefde = t660;
    *(uint8_t*)0x7fff001fefdd = t661;
    *(uint8_t*)0x7fff001fefdc = t662;
    *(uint8_t*)0x7fff001fefdb = t663;
    *(uint8_t*)0x7fff001fefda = t664;
    *(uint8_t*)0x7fff001fefd9 = t665;
    *(uint64_t*)0x7fff001fefd8 = v10558;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001fefd7 = t666;
    *(uint8_t*)0x7fff001fefd6 = t667;
    *(uint8_t*)0x7fff001fefd5 = t668;
    *(uint8_t*)0x7fff001fefd4 = t669;
    *(uint8_t*)0x7fff001fefd3 = t670;
    *(uint8_t*)0x7fff001fefd2 = t671;
    *(uint8_t*)0x7fff001fefd1 = t672;
    *(uint64_t*)0x7fff001fefd0 = v10548;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001fefcf = t673;
    *(uint8_t*)0x7fff001fefce = t674;
    *(uint8_t*)0x7fff001fefcd = t675;
    *(uint8_t*)0x7fff001fefcc = t676;
    *(uint8_t*)0x7fff001fefcb = t677;
    *(uint8_t*)0x7fff001fefca = t678;
    *(uint8_t*)0x7fff001fefc9 = t679;
    *(uint64_t*)0x7fff001fefc8 = v10552;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001fefc7 = t680;
    *(uint8_t*)0x7fff001fefc6 = t681;
    *(uint8_t*)0x7fff001fefc5 = t682;
    *(uint8_t*)0x7fff001fefc4 = t683;
    *(uint8_t*)0x7fff001fefc3 = t684;
    *(uint8_t*)0x7fff001fefc2 = t685;
    *(uint8_t*)0x7fff001fefc1 = t686;
    *(uint64_t*)0x7fff001fefc0 = v10566;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001fefbf = t687;
    *(uint8_t*)0x7fff001fefbe = t688;
    *(uint8_t*)0x7fff001fefbd = t689;
    *(uint8_t*)0x7fff001fefbc = t690;
    *(uint8_t*)0x7fff001fefbb = t691;
    *(uint8_t*)0x7fff001fefba = t692;
    *(uint8_t*)0x7fff001fefb9 = t693;
    *(uint64_t*)0x7fff001fefb8 = v10564;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001fef97 = t694;
    *(uint8_t*)0x7fff001fef96 = t695;
    *(uint8_t*)0x7fff001fef95 = t696;
    *(uint8_t*)0x7fff001fef94 = t697;
    *(uint8_t*)0x7fff001fef93 = t698;
    *(uint8_t*)0x7fff001fef92 = t699;
    *(uint8_t*)0x7fff001fef91 = t700;
    *(uint64_t*)0x7fff001fef90 = v10543;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
    *(uint32_t*)0x7fff001fef98 = v10545;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0xde;
    *(uint64_t*)0x7fff001fef88 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10676;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x10;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint32_t*)0x7fff001fefac = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xef;
    *(uint64_t*)0x7fff001fedb0 = v10707;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fedbf = t701;
    *(uint8_t*)0x7fff001fedbe = t702;
    *(uint8_t*)0x7fff001fedbd = t703;
    *(uint8_t*)0x7fff001fedbc = t704;
    *(uint8_t*)0x7fff001fedbb = t705;
    *(uint8_t*)0x7fff001fedba = t706;
    *(uint8_t*)0x7fff001fedb9 = t707;
    *(uint64_t*)0x7fff001fedb8 = v10722;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xef;
    *(uint64_t*)0x7fff001fee10 = v10751;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x10;
    *(uint64_t*)0x7fff001fee58 = 0x1000;

    // 0x141d0f92d: mov qword ptr [r12 + 0xf0], 0x2000000
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x2;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint64_t*)0x7fff001fee60 = 0x2000000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fee6f = t708;
    *(uint8_t*)0x7fff001fee6e = t709;
    *(uint8_t*)0x7fff001fee6d = t710;
    *(uint8_t*)0x7fff001fee6c = t711;
    *(uint8_t*)0x7fff001fee6b = t712;
    *(uint8_t*)0x7fff001fee6a = t713;
    *(uint8_t*)0x7fff001fee69 = t714;
    *(uint64_t*)0x7fff001fee68 = v10788;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x7f;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x1f;
    *(uint8_t*)0x7fff001fee89 = 0xef;
    *(uint64_t*)0x7fff001fee88 = v10806;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001feebf = t715;
    *(uint8_t*)0x7fff001feebe = t716;
    *(uint8_t*)0x7fff001feebd = t717;
    *(uint8_t*)0x7fff001feebc = t718;
    *(uint8_t*)0x7fff001feebb = t719;
    *(uint8_t*)0x7fff001feeba = t720;
    *(uint8_t*)0x7fff001feeb9 = t721;
    *(uint64_t*)0x7fff001feeb8 = v10827;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x1b;
    *(uint8_t*)0x7fff001fef39 = 0x8;
    *(uint64_t*)0x7fff001fef38 = v10863;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fed77 = t722;
    *(uint8_t*)0x7fff001fed76 = t723;
    *(uint8_t*)0x7fff001fed75 = t724;
    *(uint8_t*)0x7fff001fed74 = t725;
    *(uint8_t*)0x7fff001fed73 = t726;
    *(uint8_t*)0x7fff001fed72 = t727;
    *(uint8_t*)0x7fff001fed71 = t728;
    *(uint64_t*)0x7fff001fed70 = v10861;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x10;
    *(uint64_t*)0x7fff001feed8 = v10859;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x45;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint64_t*)0x7fff001fed68 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x45;
    *(uint8_t*)0x7fff001fef29 = 0xd3;
    *(uint64_t*)0x7fff001fef28 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v10941;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001fef1f = t729;
    *(uint8_t*)0x7fff001fef1e = t730;
    *(uint8_t*)0x7fff001fef1d = t731;
    *(uint8_t*)0x7fff001fef1c = t732;
    *(uint8_t*)0x7fff001fef1b = t733;
    *(uint8_t*)0x7fff001fef1a = t734;
    *(uint8_t*)0x7fff001fef19 = t735;
    *(uint64_t*)0x7fff001fef18 = v10973;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001fef17 = t736;
    *(uint8_t*)0x7fff001fef16 = t737;
    *(uint8_t*)0x7fff001fef15 = t738;
    *(uint8_t*)0x7fff001fef14 = t739;
    *(uint8_t*)0x7fff001fef13 = t740;
    *(uint8_t*)0x7fff001fef12 = t741;
    *(uint8_t*)0x7fff001fef11 = t742;
    *(uint64_t*)0x7fff001fef10 = v10971;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0x1b;
    *(uint8_t*)0x7fff001feee9 = 0x9;
    *(uint64_t*)0x7fff001feee8 = 0x1401b090d;

    // 0x541f907fa148b32a: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t743;
    *(uint8_t*)0x3b50b3d904c42808 = t743;

    // 0x541f907fa148b32c: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t744;
    *(uint8_t*)0x3b50b3d904c42808 = t744;

    // 0x541f907fa148b32e: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t745;
    *(uint8_t*)0x3b50b3d904c42808 = t745;

    // 0x541f907fa148b330: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t746;
    *(uint8_t*)0x3b50b3d904c42808 = t746;

    // 0x541f907fa148b332: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t747;
    *(uint8_t*)0x3b50b3d904c42808 = t747;

    // 0x541f907fa148b334: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t748;
    *(uint8_t*)0x3b50b3d904c42808 = t748;

    // 0x541f907fa148b336: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t749;
    *(uint8_t*)0x3b50b3d904c42808 = t749;

    // 0x541f907fa148b338: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t750;
    *(uint8_t*)0x3b50b3d904c42808 = t750;

    // 0x541f907fa148b33a: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t751;
    *(uint8_t*)0x3b50b3d904c42808 = t751;

    // 0x541f907fa148b33c: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t752;
    *(uint8_t*)0x3b50b3d904c42808 = t752;

    // 0x541f907fa148b33e: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t753;
    *(uint8_t*)0x3b50b3d904c42808 = t753;

    // 0x541f907fa148b340: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t754;
    *(uint8_t*)0x3b50b3d904c42808 = t754;

    // 0x541f907fa148b342: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t755;
    *(uint8_t*)0x3b50b3d904c42808 = t755;

    // 0x541f907fa148b344: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t756;
    *(uint8_t*)0x3b50b3d904c42808 = t756;

    // 0x541f907fa148b346: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t757;
    *(uint8_t*)0x3b50b3d904c42808 = t757;

    // 0x541f907fa148b348: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t758;
    *(uint8_t*)0x3b50b3d904c42808 = t758;

    // 0x541f907fa148b34a: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t759;
    *(uint8_t*)0x3b50b3d904c42808 = t759;

    // 0x541f907fa148b34c: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t760;
    *(uint8_t*)0x3b50b3d904c42808 = t760;

    // 0x541f907fa148b34e: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t761;
    *(uint8_t*)0x3b50b3d904c42808 = t761;

    // 0x541f907fa148b350: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t762;
    *(uint8_t*)0x3b50b3d904c42808 = t762;

    // 0x541f907fa148b352: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t763;
    *(uint8_t*)0x3b50b3d904c42808 = t763;

    // 0x541f907fa148b354: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t764;
    *(uint8_t*)0x3b50b3d904c42808 = t764;

    // 0x541f907fa148b356: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t765;
    *(uint8_t*)0x3b50b3d904c42808 = t765;

    // 0x541f907fa148b358: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t766;
    *(uint8_t*)0x3b50b3d904c42808 = t766;

    // 0x541f907fa148b35a: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t767;
    *(uint8_t*)0x3b50b3d904c42808 = t767;

    // 0x541f907fa148b35c: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t768;
    *(uint8_t*)0x3b50b3d904c42808 = t768;

    // 0x541f907fa148b35e: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t769;
    *(uint8_t*)0x3b50b3d904c42808 = t769;

    // 0x541f907fa148b360: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t770;
    *(uint8_t*)0x3b50b3d904c42808 = t770;

    // 0x541f907fa148b362: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t771;
    *(uint8_t*)0x3b50b3d904c42808 = t771;

    // 0x541f907fa148b364: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t772;
    *(uint8_t*)0x3b50b3d904c42808 = t772;

    // 0x541f907fa148b366: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t773;
    *(uint8_t*)0x3b50b3d904c42808 = t773;

    // 0x541f907fa148b368: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t774;
    *(uint8_t*)0x3b50b3d904c42808 = t774;

    // 0x541f907fa148b36a: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t775;
    *(uint8_t*)0x3b50b3d904c42808 = t775;

    // 0x541f907fa148b36c: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t776;
    *(uint8_t*)0x3b50b3d904c42808 = t776;

    // 0x541f907fa148b36e: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t777;
    *(uint8_t*)0x3b50b3d904c42808 = t777;

    // 0x541f907fa148b370: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t778;
    *(uint8_t*)0x3b50b3d904c42808 = t778;

    // 0x541f907fa148b372: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t779;
    *(uint8_t*)0x3b50b3d904c42808 = t779;

    // 0x541f907fa148b374: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t780;
    *(uint8_t*)0x3b50b3d904c42808 = t780;

    // 0x541f907fa148b376: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t781;
    *(uint8_t*)0x3b50b3d904c42808 = t781;

    // 0x541f907fa148b378: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t782;
    *(uint8_t*)0x3b50b3d904c42808 = t782;

    // 0x541f907fa148b37a: add byte ptr [rax], al
    *(uint8_t*)0x3b50b3d904c42808 = t783;
    *(uint8_t*)0x3b50b3d904c42808 = t783;
```
