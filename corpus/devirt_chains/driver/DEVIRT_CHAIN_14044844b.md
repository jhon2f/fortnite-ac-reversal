# Devirtualized pseudocode — chain driver_14044844b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14044844b` |
| seed | `0x8a57788080fe9c50` |
| insns_emulated | `3689` |
| expected_insns | `1030` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9c0d63e7a4b85b9b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 943 |
| raw mem_writes | 6564 |
| stmts after lifting | 2397 |
| constant-only writes before fold | 1377 |
| constant-only writes after fold  | 1377 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 713 |
| CSE duplicate RHS avoided | 68 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x9c0d63e7a4b84751
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9c0d63e7a4b85b9d
```

## CSE common sub-expressions

```
    t1 = (v2855 + v2838)
    t2 = (v2958 - v2950)
    t3 = (v2968 + v2960)
    t4 = (v3034 - v2950)
    t5 = (v3036 + v3016)
    t6 = (v3044 - v2978)
    t7 = (v3060 + v3052)
    t8 = (v2978 + v2950)
    t9 = (v3070 + v3091)
   t10 = (v5254 ^ v5250)
   t11 = (v5256 * v5250)
   t12 = (v5267 >> 0x3c)
   t13 = (v5276 >> 0x20)
   t14 = (v5278 >> (zext<64>(extract<7:0>(v5269)) & 0x3f))
   t15 = (v5285 ^ v5263)
   t16 = (v5300 * v5250)
   t17 = (v5313 ^ v5311)
   t18 = (v5317 * v5311)
   t19 = (v5328 >> 0x3c)
   t20 = (v5337 >> 0x20)
   t21 = (v5339 >> (zext<64>(extract<7:0>(v5330)) & 0x3f))
   t22 = (v5346 ^ v5324)
   t23 = (v5353 * v5311)
   t24 = (v5360 ^ v5307)
   t25 = concat(0x0, ((v5424 == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v5428)
   t27 = (v5440 ^ v5438)
   t28 = (v5444 * v5438)
   t29 = (v5455 >> 0x3c)
   t30 = (v5464 >> 0x20)
   t31 = (v5466 >> (zext<64>(extract<7:0>(v5457)) & 0x3f))
   t32 = (v5473 ^ v5451)
   t33 = (v5480 * v5438)
   t34 = (v5487 ^ v5307)
   t35 = concat(0x0, ((v5513 == 1) ? 0x1 : 0x0))
   t36 = zext<?>(v5517)
   t37 = (v5529 ^ v5527)
   t38 = (v5531 * v5527)
   t39 = (v5542 >> 0x3c)
   t40 = (v5551 >> 0x20)
   t41 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
   t42 = (v5560 ^ v5538)
   t43 = (v5567 * v5527)
   t44 = (v5574 ^ v5307)
   t45 = concat(0x0, ((v5593 == 1) ? 0x1 : 0x0))
   t46 = concat(extract<63:8>(v5606), (((v5513 == 1) ? 0x1 : 0x0) & ((v5424 == 1) ? 0x1 : 0x0)))
   t47 = zext<?>(v5615)
   t48 = zext<?>(v5624)
   t49 = zext<?>(v5627)
   t50 = (v5650 ^ v5648)
   t51 = (v5652 * v5648)
   t52 = (v5663 >> 0x3c)
   t53 = (v5672 >> 0x20)
   t54 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t55 = (v5681 ^ v5659)
   t56 = (v5688 * v5648)
   t57 = (v5695 ^ v5307)
   t58 = (v5717 - v5292)
   t59 = (v5719 - v5398)
   t60 = (v5735 + v5727)
   t61 = (v5749 ^ v5745)
   t62 = (v5751 * v5745)
   t63 = (v5762 >> 0x3c)
   t64 = (v5771 >> 0x20)
   t65 = (v5773 >> (zext<64>(extract<7:0>(v5764)) & 0x3f))
   t66 = (v5780 ^ v5758)
   t67 = (v5796 ^ v5794)
   t68 = (v5798 * v5794)
   t69 = (v5809 >> 0x3c)
   t70 = (v5818 >> 0x20)
   t71 = (v5820 >> (zext<64>(extract<7:0>(v5811)) & 0x3f))
   t72 = (v5787 * v5745)
   t73 = (v5827 ^ v5805)
   t74 = (v5838 * v5794)
   t75 = (v5737 * v5635)
   t76 = (v5398 + v5849)
   t77 = (v5864 + v5292)
   t78 = (v5874 - v5866)
   t79 = (v5834 ^ v5845)
   t80 = (v5924 ^ v5922)
   t81 = (v5926 * v5922)
   t82 = (v5937 >> 0x3c)
   t83 = (v5946 >> 0x20)
   t84 = (v5948 >> (zext<64>(extract<7:0>(v5939)) & 0x3f))
   t85 = (v5955 ^ v5933)
   t86 = (v5962 * v5922)
   t87 = (v5969 ^ v5845)
   t88 = concat(extract<63:8>(v5635), ((v5988 == 1) ? 0x1 : 0x0))
   t89 = (v5998 ^ v5996)
   t90 = (v6000 * v5996)
   t91 = (v6011 >> 0x3c)
   t92 = (v6020 >> 0x20)
   t93 = (v6022 >> (zext<64>(extract<7:0>(v6013)) & 0x3f))
   t94 = (v6029 ^ v6007)
   t95 = (v6036 * v5996)
   t96 = (v6043 ^ v5845)
   t97 = concat(extract<63:8>(v6007), ((v6062 == 1) ? 0x1 : 0x0))
   t98 = (v5747 ^ v6085)
   t99 = (v6087 * v6085)
  t100 = (v6098 >> 0x3c)
  t101 = (v6107 >> 0x20)
  t102 = (v6109 >> (zext<64>(extract<7:0>(v6100)) & 0x3f))
  t103 = (v6116 ^ v6094)
  t104 = (v6123 * v6085)
  t105 = (v6130 ^ v5845)
  t106 = (v6152 - v5292)
  t107 = (v6154 - v5398)
  t108 = (v6162 - v5849)
  t109 = (v6170 - v5897)
  t110 = (v6186 + v6178)
  t111 = (v5866 + v3792)
  t112 = (v6196 + v5897)
  t113 = concat(extract<63:8>(v5635), (((v5988 == 1) ? 0x1 : 0x0) & ((v5916 == 1) ? 0x1 : 0x0)))
  t114 = concat(extract<63:8>(v5635), ((((v5988 == 1) ? 0x1 : 0x0) & ((v5916 == 1) ? 0x1 : 0x0)) & ((v6062 == 1) ? 0x1 : 0x0)))
  t115 = zext<?>(v6227)
  t116 = zext<?>(v6230)
  t117 = (v6188 * v6231)
  t118 = (v6204 + v6255)
  t119 = (v6257 + v6238)
  t120 = -(v6295)
  t121 = (v6242 | v6313)
  t122 = (v6305 * v6315)
  t123 = (v6333 + v6295)
  t124 = concat(extract<63:8>(v6094), 0x0)
  t125 = concat(extract<63:8>(v6265), 0x1)
  t126 = (v6465 | v5385)
  t127 = concat(extract<63:8>(v6265), 0x0)
  t128 = (v6615 * v6467)
  t129 = (v6467 | v6313)
  t130 = (v6638 | v6231)
  t131 = (v6661 * v6654)
  t132 = (v6692 * v6654)
  t133 = (v6727 * v6654)
  t134 = (v6786 * v6315)
  t135 = (v6821 * v6654)
  t136 = (v6856 * v6654)
  t137 = (v6891 * v6654)
  t138 = (v6922 + v2838)
  t139 = (v6924 + v6936)
  t140 = zext<?>(v7194)
  t141 = zext<?>(v7197)
  t142 = zext<?>(v7214)
  t143 = zext<?>(v7217)
  t144 = zext<?>(v7225)
  t145 = (v7245 + v5699)
  t146 = zext<?>(v7386)
  t147 = zext<?>(v7389)
  t148 = zext<?>(v7398)
  t149 = zext<?>(v7407)
  t150 = zext<?>(v7416)
  t151 = (v7253 >> 0x20)
  t152 = zext<?>(v7483)
  t153 = zext<?>(v7492)
  t154 = zext<?>(v7501)
  t155 = zext<?>(v7510)
  t156 = zext<?>(v7515)
  t157 = concat(0xd7f10a18f11d66, ((v6062 == 1) ? 0x1 : 0x0))
  t158 = concat(0xd7f10a18f11d66, (((v6062 == 1) ? 0x1 : 0x0) & ((v5988 == 1) ? 0x1 : 0x0)))
  t159 = concat(0xd7f10a18f11d66, ((((v6062 == 1) ? 0x1 : 0x0) & ((v5988 == 1) ? 0x1 : 0x0)) & ((v5916 == 1) ? 0x1 : 0x0)))
  t160 = zext<?>(v7557)
  t161 = zext<?>(v7560)
  t162 = (v7577 + v6134)
  t163 = zext<?>(v7597)
  t164 = zext<?>(v7610)
  t165 = zext<?>(v7621)
  t166 = zext<?>(v7636)
  t167 = zext<?>(v7645)
  t168 = zext<?>(v7648)
  t169 = zext<?>(v7657)
  t170 = zext<?>(v7666)
  t171 = zext<?>(v7675)
  t172 = zext<?>(v7686)
  t173 = zext<?>(v7691)
  t174 = zext<?>(v7700)
  t175 = zext<?>(v7709)
  t176 = zext<?>(v7714)
  t177 = (v7732 >> 0x20)
  t178 = zext<?>(v7743)
  t179 = zext<?>(v7756)
  t180 = zext<?>(v7774)
  t181 = zext<?>(v7794)
  t182 = zext<?>(v7803)
  t183 = zext<?>(v7812)
  t184 = (v7585 >> 0x20)
  t185 = zext<?>(v7824)
  t186 = zext<?>(v7833)
  t187 = zext<?>(v7842)
  t188 = zext<?>(v7851)
  t189 = zext<?>(v7860)
  t190 = zext<?>(v7869)
  t191 = zext<?>(v7874)
  t192 = zext<?>(v7910)
  t193 = zext<?>(v7936)
  t194 = (v8026 - v8028)
  t195 = (v8038 + v8030)
  t196 = (v8030 - v8048)
  t197 = (v8062 + v8060)
  t198 = (v8064 * v6231)
  t199 = (v8084 + v8028)
  t200 = (v8092 + v8048)
  t201 = (v8100 + v8072)
  t202 = (v8116 + v8108)
  t203 = (v8118 + v6265)
  t204 = extract<63:56>(v2048)
  t205 = extract<55:48>(v2048)
  t206 = extract<47:40>(v2048)
  t207 = extract<39:32>(v2048)
  t208 = extract<31:24>(v2048)
  t209 = extract<23:16>(v2048)
  t210 = extract<15:8>(v2048)
  t211 = extract<63:56>(v2050)
  t212 = extract<55:48>(v2050)
  t213 = extract<47:40>(v2050)
  t214 = extract<39:32>(v2050)
  t215 = extract<31:24>(v2050)
  t216 = extract<23:16>(v2050)
  t217 = extract<15:8>(v2050)
  t218 = extract<63:56>(v2054)
  t219 = extract<55:48>(v2054)
  t220 = extract<47:40>(v2054)
  t221 = extract<39:32>(v2054)
  t222 = extract<31:24>(v2054)
  t223 = extract<23:16>(v2054)
  t224 = extract<15:8>(v2054)
  t225 = extract<63:56>(v2058)
  t226 = extract<55:48>(v2058)
  t227 = extract<47:40>(v2058)
  t228 = extract<39:32>(v2058)
  t229 = extract<31:24>(v2058)
  t230 = extract<23:16>(v2058)
  t231 = extract<15:8>(v2058)
  t232 = extract<63:56>(v2056)
  t233 = extract<55:48>(v2056)
  t234 = extract<47:40>(v2056)
  t235 = extract<39:32>(v2056)
  t236 = extract<31:24>(v2056)
  t237 = extract<23:16>(v2056)
  t238 = extract<15:8>(v2056)
  t239 = extract<63:56>(v2051)
  t240 = extract<55:48>(v2051)
  t241 = extract<47:40>(v2051)
  t242 = extract<39:32>(v2051)
  t243 = extract<31:24>(v2051)
  t244 = extract<23:16>(v2051)
  t245 = extract<15:8>(v2051)
  t246 = extract<63:56>(v2053)
  t247 = extract<55:48>(v2053)
  t248 = extract<47:40>(v2053)
  t249 = extract<39:32>(v2053)
  t250 = extract<31:24>(v2053)
  t251 = extract<23:16>(v2053)
  t252 = extract<15:8>(v2053)
  t253 = extract<63:56>(v2055)
  t254 = extract<55:48>(v2055)
  t255 = extract<47:40>(v2055)
  t256 = extract<39:32>(v2055)
  t257 = extract<31:24>(v2055)
  t258 = extract<23:16>(v2055)
  t259 = extract<15:8>(v2055)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2403)
  t268 = extract<55:48>(v2403)
  t269 = extract<47:40>(v2403)
  t270 = extract<39:32>(v2403)
  t271 = extract<31:24>(v2403)
  t272 = extract<23:16>(v2403)
  t273 = extract<15:8>(v2403)
  t274 = extract<63:56>(v2059)
  t275 = extract<55:48>(v2059)
  t276 = extract<47:40>(v2059)
  t277 = extract<39:32>(v2059)
  t278 = extract<31:24>(v2059)
  t279 = extract<23:16>(v2059)
  t280 = extract<15:8>(v2059)
  t281 = extract<63:56>(v2049)
  t282 = extract<55:48>(v2049)
  t283 = extract<47:40>(v2049)
  t284 = extract<39:32>(v2049)
  t285 = extract<31:24>(v2049)
  t286 = extract<23:16>(v2049)
  t287 = extract<15:8>(v2049)
  t288 = extract<63:56>(v2838)
  t289 = extract<55:48>(v2838)
  t290 = extract<47:40>(v2838)
  t291 = extract<39:32>(v2838)
  t292 = extract<31:24>(v2838)
  t293 = extract<23:16>(v2838)
  t294 = extract<15:8>(v2838)
  t295 = extract<63:56>(v3805)
  t296 = extract<55:48>(v3805)
  t297 = extract<47:40>(v3805)
  t298 = extract<39:32>(v3805)
  t299 = extract<31:24>(v3805)
  t300 = extract<23:16>(v3805)
  t301 = extract<15:8>(v3805)
  t302 = extract<63:56>(v3831)
  t303 = extract<55:48>(v3831)
  t304 = extract<47:40>(v3831)
  t305 = extract<39:32>(v3831)
  t306 = extract<31:24>(v3831)
  t307 = extract<23:16>(v3831)
  t308 = extract<15:8>(v3831)
  t309 = extract<63:56>(v3844)
  t310 = extract<55:48>(v3844)
  t311 = extract<47:40>(v3844)
  t312 = extract<39:32>(v3844)
  t313 = extract<31:24>(v3844)
  t314 = extract<23:16>(v3844)
  t315 = extract<15:8>(v3844)
  t316 = extract<63:56>(v3870)
  t317 = extract<55:48>(v3870)
  t318 = extract<47:40>(v3870)
  t319 = extract<39:32>(v3870)
  t320 = extract<31:24>(v3870)
  t321 = extract<23:16>(v3870)
  t322 = extract<15:8>(v3870)
  t323 = extract<63:56>(v3883)
  t324 = extract<55:48>(v3883)
  t325 = extract<47:40>(v3883)
  t326 = extract<39:32>(v3883)
  t327 = extract<31:24>(v3883)
  t328 = extract<23:16>(v3883)
  t329 = extract<15:8>(v3883)
  t330 = extract<63:56>(v3896)
  t331 = extract<55:48>(v3896)
  t332 = extract<47:40>(v3896)
  t333 = extract<39:32>(v3896)
  t334 = extract<31:24>(v3896)
  t335 = extract<23:16>(v3896)
  t336 = extract<15:8>(v3896)
  t337 = (v5402 - v5409)
  t338 = extract<31:0>(v5426)
  t339 = ((v5424 == 1) ? 0x1 : 0x0)
  t340 = (v5491 - v5498)
  t341 = extract<31:0>(v5515)
  t342 = ((v5513 == 1) ? 0x1 : 0x0)
  t343 = (v5578 - v5585)
  t344 = ((v5593 == 1) ? 0x1 : 0x0)
  t345 = extract<31:0>(v5597)
  t346 = (extract<31:0>(v5597) & 0x1)
  t347 = (((v5513 == 1) ? 0x1 : 0x0) & ((v5424 == 1) ? 0x1 : 0x0))
  t348 = zext<?>(v5623)
  t349 = (v5615 & v5624)
  t350 = extract<63:56>(v5628)
  t351 = extract<55:48>(v5628)
  t352 = extract<47:40>(v5628)
  t353 = extract<39:32>(v5628)
  t354 = extract<31:24>(v5627)
  t355 = extract<23:16>(v5627)
  t356 = extract<15:8>(v5627)
  t357 = extract<63:56>(v5699)
  t358 = extract<55:48>(v5699)
  t359 = extract<47:40>(v5699)
  t360 = extract<39:32>(v5699)
  t361 = extract<31:24>(v5699)
  t362 = extract<23:16>(v5699)
  t363 = extract<15:8>(v5699)
  t364 = (v5901 - v5908)
  t365 = (v5973 - v5980)
  t366 = ((v5988 == 1) ? 0x1 : 0x0)
  t367 = (v6047 - v6054)
  t368 = ((v6062 == 1) ? 0x1 : 0x0)
  t369 = extract<63:56>(v6134)
  t370 = extract<55:48>(v6134)
  t371 = extract<47:40>(v6134)
  t372 = extract<39:32>(v6134)
  t373 = extract<31:24>(v6134)
  t374 = extract<23:16>(v6134)
  t375 = extract<15:8>(v6134)
  t376 = ((((v5988 == 1) ? 0x1 : 0x0) & ((v5916 == 1) ? 0x1 : 0x0)) & ((v6062 == 1) ? 0x1 : 0x0))
  t377 = zext<?>(v6226)
  t378 = (v6227 & 0x1)
  t379 = extract<63:56>(v6231)
  t380 = extract<55:48>(v6231)
  t381 = extract<47:40>(v6231)
  t382 = extract<39:32>(v6231)
  t383 = extract<31:24>(v6230)
  t384 = extract<23:16>(v6230)
  t385 = extract<15:8>(v6230)
  t386 = extract<63:56>(v6265)
  t387 = extract<55:48>(v6265)
  t388 = extract<47:40>(v6265)
  t389 = extract<39:32>(v6265)
  t390 = extract<31:24>(v6265)
  t391 = extract<23:16>(v6265)
  t392 = extract<15:8>(v6265)
  t393 = extract<63:56>(v6315)
  t394 = extract<55:48>(v6315)
  t395 = extract<47:40>(v6315)
  t396 = extract<39:32>(v6315)
  t397 = extract<31:24>(v6315)
  t398 = extract<23:16>(v6315)
  t399 = extract<15:8>(v6315)
  t400 = extract<63:56>(v6345)
  t401 = extract<55:48>(v6345)
  t402 = extract<47:40>(v6345)
  t403 = extract<39:32>(v6345)
  t404 = extract<31:24>(v6345)
  t405 = extract<23:16>(v6345)
  t406 = extract<15:8>(v6345)
  t407 = extract<63:56>(v6623)
  t408 = extract<55:48>(v6623)
  t409 = extract<47:40>(v6623)
  t410 = extract<39:32>(v6623)
  t411 = extract<31:24>(v6623)
  t412 = extract<23:16>(v6623)
  t413 = extract<15:8>(v6623)
  t414 = extract<63:56>(v6667)
  t415 = extract<55:48>(v6667)
  t416 = extract<47:40>(v6667)
  t417 = extract<39:32>(v6667)
  t418 = extract<31:24>(v6667)
  t419 = extract<23:16>(v6667)
  t420 = extract<15:8>(v6667)
  t421 = extract<63:56>(v6704)
  t422 = extract<55:48>(v6704)
  t423 = extract<47:40>(v6704)
  t424 = extract<39:32>(v6704)
  t425 = extract<31:24>(v6704)
  t426 = extract<23:16>(v6704)
  t427 = extract<15:8>(v6704)
  t428 = extract<63:56>(v6739)
  t429 = extract<55:48>(v6739)
  t430 = extract<47:40>(v6739)
  t431 = extract<39:32>(v6739)
  t432 = extract<31:24>(v6739)
  t433 = extract<23:16>(v6739)
  t434 = extract<15:8>(v6739)
  t435 = extract<63:56>(v6798)
  t436 = extract<55:48>(v6798)
  t437 = extract<47:40>(v6798)
  t438 = extract<39:32>(v6798)
  t439 = extract<31:24>(v6798)
  t440 = extract<23:16>(v6798)
  t441 = extract<15:8>(v6798)
  t442 = extract<63:56>(v6833)
  t443 = extract<55:48>(v6833)
  t444 = extract<47:40>(v6833)
  t445 = extract<39:32>(v6833)
  t446 = extract<31:24>(v6833)
  t447 = extract<23:16>(v6833)
  t448 = extract<15:8>(v6833)
  t449 = extract<63:56>(v6868)
  t450 = extract<55:48>(v6868)
  t451 = extract<47:40>(v6868)
  t452 = extract<39:32>(v6868)
  t453 = extract<31:24>(v6868)
  t454 = extract<23:16>(v6868)
  t455 = extract<15:8>(v6868)
  t456 = extract<63:56>(v6903)
  t457 = extract<55:48>(v6903)
  t458 = extract<47:40>(v6903)
  t459 = extract<39:32>(v6903)
  t460 = extract<31:24>(v6903)
  t461 = extract<23:16>(v6903)
  t462 = extract<15:8>(v6903)
  t463 = extract<63:56>(v6943)
  t464 = extract<55:48>(v6943)
  t465 = extract<47:40>(v6943)
  t466 = extract<39:32>(v6943)
  t467 = extract<31:24>(v6943)
  t468 = extract<23:16>(v6943)
  t469 = extract<15:8>(v6943)
  t470 = (v7194 & extract<31:0>(v5597))
  t471 = (v7214 & 0x1)
  t472 = (v7217 & v7197)
  t473 = extract<31:0>(v7253)
  t474 = (v7386 - 0x4049cc01)
  t475 = (v7389 - 0xabcc2b1f)
  t476 = (v7398 - 0x54295551)
  t477 = (v7407 * v7225)
  t478 = (extract<31:0>(v7476) - 0x1)
  t479 = (v7483 - 0x5a5e7a61)
  t480 = (v7492 - 0xa5a1859f)
  t481 = (v7501 * v7225)
  t482 = (v7225 | 0x1)
  t483 = extract<31:24>(v7515)
  t484 = extract<23:16>(v7515)
  t485 = extract<15:8>(v7515)
  t486 = ((((v6062 == 1) ? 0x1 : 0x0) & ((v5988 == 1) ? 0x1 : 0x0)) & ((v5916 == 1) ? 0x1 : 0x0))
  t487 = zext<?>(v7556)
  t488 = (v7557 & 0x1)
  t489 = extract<31:24>(v7560)
  t490 = extract<23:16>(v7560)
  t491 = extract<15:8>(v7560)
  t492 = (0x1c5beb8a - extract<31:0>(v7595))
  t493 = extract<31:0>(v7595)
  t494 = -(v7610)
  t495 = (0x2aafa2f6 - v7610)
  t496 = extract<31:0>(v7585)
  t497 = (v7645 - v7610)
  t498 = (v7610 + v7621)
  t499 = (v7636 - v7621)
  t500 = (v7648 - v7621)
  t501 = (v7666 * v7515)
  t502 = (v7657 + v7686)
  t503 = (v7675 - v7686)
  t504 = (v7700 * v7560)
  t505 = (v7709 + v7691)
  t506 = extract<31:24>(v7714)
  t507 = extract<23:16>(v7714)
  t508 = extract<15:8>(v7714)
  t509 = extract<7:0>(v7714)
  t510 = (0x7976b9d7 - extract<31:0>(v7734))
  t511 = extract<31:0>(v7734)
  t512 = -(v7756)
  t513 = (0x18c4e274 - v7756)
  t514 = (v7794 - v7774)
  t515 = (v7803 * v7515)
  t516 = (extract<31:0>(v7817) - v7756)
  t517 = (v7756 + v7774)
  t518 = (v7824 - v7774)
  t519 = (v7833 + v7812)
  t520 = (v7842 - v7812)
  t521 = (v7860 * v7560)
  t522 = (v7869 + v7851)
  t523 = extract<31:24>(v7874)
  t524 = extract<23:16>(v7874)
  t525 = extract<15:8>(v7874)
  t526 = (v7416 + 0x403f4c71)
  t527 = extract<31:24>(v7910)
  t528 = extract<23:16>(v7910)
  t529 = extract<15:8>(v7910)
  t530 = extract<7:0>(v7910)
  t531 = (v7510 + 0x1)
  t532 = extract<31:24>(v7936)
  t533 = extract<23:16>(v7936)
  t534 = extract<15:8>(v7936)
  t535 = extract<7:0>(v8192)
  t536 = (0x2 * extract<7:0>(v8192))
  t537 = (0x3 * extract<7:0>(v8192))
  t538 = (0x4 * extract<7:0>(v8192))
  t539 = (0x5 * extract<7:0>(v8192))
  t540 = (0x6 * extract<7:0>(v8192))
  t541 = (0x7 * extract<7:0>(v8192))
  t542 = (0x8 * extract<7:0>(v8192))
  t543 = (0x9 * extract<7:0>(v8192))
  t544 = (0xa * extract<7:0>(v8192))
  t545 = (0xb * extract<7:0>(v8192))
  t546 = (0xc * extract<7:0>(v8192))
  t547 = (0xd * extract<7:0>(v8192))
  t548 = (0xe * extract<7:0>(v8192))
  t549 = (0xf * extract<7:0>(v8192))
  t550 = (0x10 * extract<7:0>(v8192))
  t551 = (0x11 * extract<7:0>(v8192))
  t552 = (0x12 * extract<7:0>(v8192))
  t553 = (0x13 * extract<7:0>(v8192))
  t554 = (0x14 * extract<7:0>(v8192))
  t555 = (0x15 * extract<7:0>(v8192))
  t556 = (0x16 * extract<7:0>(v8192))
  t557 = (0x17 * extract<7:0>(v8192))
  t558 = (0x18 * extract<7:0>(v8192))
  t559 = (0x19 * extract<7:0>(v8192))
  t560 = (0x1a * extract<7:0>(v8192))
  t561 = (0x1b * extract<7:0>(v8192))
  t562 = (0x1c * extract<7:0>(v8192))
  t563 = (0x1d * extract<7:0>(v8192))
  t564 = (0x1e * extract<7:0>(v8192))
  t565 = (0x1f * extract<7:0>(v8192))
  t566 = (0x20 * extract<7:0>(v8192))
  t567 = (0x21 * extract<7:0>(v8192))
  t568 = (0x22 * extract<7:0>(v8192))
  t569 = (0x23 * extract<7:0>(v8192))
  t570 = (0x24 * extract<7:0>(v8192))
  t571 = (0x25 * extract<7:0>(v8192))
  t572 = (0x26 * extract<7:0>(v8192))
  t573 = (0x27 * extract<7:0>(v8192))
  t574 = (0x28 * extract<7:0>(v8192))
  t575 = (0x29 * extract<7:0>(v8192))
  t576 = (0x2a * extract<7:0>(v8192))
  t577 = (0x2b * extract<7:0>(v8192))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401d43ce: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1426ba52a: mov rbp, rsp
    rbp = v2803;

    // 0x1426ba534: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1426ba540: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x1426ba54f: mov r10, qword ptr [r12 + 0x1ac]
    r10 = v2764;

    // 0x1426ba5ad: add rax, rdi
    rax = t1;

    // 0x1426ba5b7: sub rcx, rax
    rcx = t2;

    // 0x1426ba5c4: add r13, rcx
    r13 = t3;

    // 0x1426ba5c7: imul r13, rdx
    r13 = v2970;

    // 0x1426ba5dd: mov rsi, rdx
    rsi = v2999;

    // 0x1426ba5f8: mov rdx, r9
    rdx = v2825;

    // 0x1426ba5fb: sub rdx, rax
    rdx = t4;

    // 0x1426ba5fe: add rdx, rcx
    rdx = t5;

    // 0x1426ba601: sub rdx, r13
    rdx = t6;

    // 0x1426ba60e: add rcx, rdx
    rcx = t7;

    // 0x1426ba611: add r13, rax
    r13 = t8;

    // 0x1426ba614: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1426ba620: imul rcx, rsi
    rcx = v3062;

    // 0x1426ba624: add r13, rcx
    r13 = t9;

    // 0x1426ba62c: mov r15, rdx
    r15 = v3078;

    // 0x1426ba655: mov r12, r8
    r12 = v3148;

    // 0x1426ba667: add r12, rax
    r12 = v3172;

    // 0x1426ba671: mov r10, r14
    r10 = v3195;

    // 0x1426ba678: add r10, r12
    r10 = v3187;

    // 0x1426ba6b9: mov r11, rsi
    r11 = v3225;

    // 0x1426ba708: add rdx, rax
    rdx = v3414;

    // 0x1426ba70f: mov rax, qword ptr [rbp - 0x38]
    rax = v3078;

    // 0x1426ba71e: add rax, r8
    rax = v3430;

    // 0x1426ba721: add rax, rdx
    rax = v3422;

    // 0x1426ba728: add r14, rax
    r14 = v3458;

    // 0x1426ba732: mov rax, rsi
    rax = v3225;

    // 0x1426ba74c: mov rdx, rsi
    rdx = v3225;

    // 0x1426ba7b0: mov rax, rcx
    rax = v3711;

    // 0x1426ba7b3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3130;

    // 0x1426ba7d4: imul rcx, qword ptr [rbp - 0xc0]
    rcx = v3743;

    // 0x1426ba7e9: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1426ba7fc: mov rdx, qword ptr [rcx]
    rdx = v2710;

    // 0x1426ba803: mov rdx, qword ptr [rcx + 8]
    rdx = v2048;

    // 0x1426ba813: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x1426ba81b: mov rdx, qword ptr [rcx + 0x88]
    rdx = v2058;

    // 0x1426ba829: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x1426ba834: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x1426ba842: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1426ba850: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1426ba86b: mov r9, qword ptr [rcx + 0x1a4]
    r9 = v2749;

    // 0x1426ba88a: mov r12, qword ptr [rbp - 0x10]
    r12 = v2851;

    // 0x1426ba891: mov r15, qword ptr [rbp - 0x50]
    r15 = v2825;

    // 0x1426ba89f: mov rax, r13
    rax = v3952;

    // 0x1426ba8b2: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2937;

    // 0x1426ba8b6: imul rcx, rbx
    rcx = v3972;

    // 0x1426ba8cd: mov rcx, r13
    rcx = v3952;

    // 0x1426ba8e0: imul rdx, rbx
    rdx = v4023;

    // 0x1426ba8f7: mov rcx, r13
    rcx = v3952;

    // 0x1426ba90a: imul rdx, rbx
    rdx = v4072;

    // 0x1426ba921: mov rcx, r13
    rcx = v3952;

    // 0x1426ba934: imul rdx, rbx
    rdx = v4121;

    // 0x1426ba94b: mov rcx, r13
    rcx = v3952;

    // 0x1426ba95e: imul rdx, rbx
    rdx = v4170;

    // 0x1426ba97c: mov rcx, r13
    rcx = v3952;

    // 0x1426ba98f: imul rdx, rbx
    rdx = v4230;

    // 0x1426ba9bd: imul rdx, rbx
    rdx = v4288;

    // 0x1426ba9cb: mov r8, r9
    r8 = v3922;

    // 0x1426ba9d5: mov rcx, r8
    rcx = v4311;

    // 0x1426ba9dc: mov rbx, r8
    rbx = v4311;

    // 0x1426ba9fa: mov r13, rbx
    r13 = v4374;

    // 0x1426baa07: mov r8, r9
    r8 = v3922;

    // 0x1426baa11: mov rcx, r8
    rcx = v4391;

    // 0x1426baa18: mov rsi, r8
    rsi = v4391;

    // 0x1426baa2c: mov r14, r9
    r14 = v3922;

    // 0x1426baa36: mov rcx, r14
    rcx = v4431;

    // 0x1426baa3d: mov r15, r14
    r15 = v4431;

    // 0x1426baa8b: mov r14, r9
    r14 = v3922;

    // 0x1426baa95: mov rcx, r14
    rcx = v4547;

    // 0x1426baa9c: mov r15, r14
    r15 = v4547;

    // 0x1426baad8: mov rcx, r9
    rcx = v4629;

    // 0x1426baadf: mov r14, r9
    r14 = v4629;

    // 0x1426bab3e: mov r8, rsi
    r8 = v4727;

    // 0x1426bab4b: mov rdi, rcx
    rdi = v4725;

    // 0x1426bab4e: mov r11, rcx
    r11 = v4725;

    // 0x1426bab51: xor rdi, rax
    rdi = v4731;

    // 0x1426bab58: mov rcx, rdi
    rcx = v4744;

    // 0x1426bab5f: mov rsi, rdi
    rsi = v4744;

    // 0x1426bab6c: mov r9, r8
    r9 = v4773;

    // 0x1426bab84: mov rdi, r11
    rdi = v4735;

    // 0x1426bab87: mov r14, r11
    r14 = v4735;

    // 0x1426bab8a: xor rdi, rax
    rdi = v4804;

    // 0x1426bab91: mov rcx, rdi
    rcx = v4817;

    // 0x1426bab98: mov r8, rdi
    r8 = v4817;

    // 0x1426babc6: sub rax, rdx
    rax = v4883;

    // 0x1426babc9: imul rax, rcx
    rax = v4885;

    // 0x1426babf4: mov r9, r11
    r9 = v4735;

    // 0x1426babf7: xor r9, r8
    r9 = v4933;

    // 0x1426babfe: mov rcx, r9
    rcx = v4944;

    // 0x1426bac05: mov r11, r9
    r11 = v4944;

    // 0x1426bac3e: mov r15, r14
    r15 = v4808;

    // 0x1426bac48: mov r11, r14
    r11 = v4808;

    // 0x1426bac4b: xor r11, r8
    r11 = v5027;

    // 0x1426bac52: mov rcx, r11
    rcx = v5051;

    // 0x1426bac59: mov r14, r11
    r14 = v5051;

    // 0x1426bac8d: mov r11, rcx
    r11 = v5129;

    // 0x1426bac9e: mov r8, r15
    r8 = v5029;

    // 0x1426baca1: xor r8, rdi
    r8 = v5149;

    // 0x1426baca8: mov rcx, r8
    rcx = v5160;

    // 0x1426bacaf: mov r9, r8
    r9 = v5160;

    // 0x1426bacca: add rax, rdx
    rax = v4893;

    // 0x1426baccd: mov rcx, r9
    rcx = v5200;

    // 0x1426bacee: mov r8, qword ptr [rbp - 0x30]
    r8 = v3805;

    // 0x1426bacf2: mov rdi, r8
    rdi = v5252;

    // 0x1426bacf5: xor rdi, rsi
    rdi = t10;

    // 0x1426bacf8: imul rdi, rsi
    rdi = t11;

    // 0x1426bacfc: mov rcx, rdi
    rcx = v5263;

    // 0x1426bacff: shr rcx, 0x3c
    rcx = t12;

    // 0x1426bad03: mov rdx, rdi
    rdx = v5263;

    // 0x1426bad06: shr rdx, 0x20
    rdx = t13;

    // 0x1426bad0a: shr rdx, cl
    rdx = t14;

    // 0x1426bad0d: add rbx, rax
    rbx = v5218;

    // 0x1426bad10: xor rdx, rdi
    rdx = t15;

    // 0x1426bad13: imul rdx, rsi
    rdx = t16;

    // 0x1426bad21: mov rsi, r8
    rsi = v5252;

    // 0x1426bad24: mov r11, r8
    r11 = v5252;

    // 0x1426bad27: xor rsi, rax
    rsi = t17;

    // 0x1426bad2a: imul rsi, rax
    rsi = t18;

    // 0x1426bad2e: mov rcx, rsi
    rcx = v5324;

    // 0x1426bad31: shr rcx, 0x3c
    rcx = t19;

    // 0x1426bad35: mov r8, rsi
    r8 = v5324;

    // 0x1426bad38: shr r8, 0x20
    r8 = t20;

    // 0x1426bad3c: shr r8, cl
    r8 = t21;

    // 0x1426bad3f: xor r8, rsi
    r8 = t22;

    // 0x1426bad42: imul r8, rax
    r8 = t23;

    // 0x1426bad67: imul r9, rax
    r9 = v5377;

    // 0x1426bad6b: xor r8, rdx
    r8 = t24;

    // 0x1426bad7d: sete cl
    rcx = t25;

    // 0x1426bad80: mov edi, ecx
    rdi = t26;

    // 0x1426bad92: mov rsi, r11
    rsi = v5315;

    // 0x1426bad95: mov r15, r11
    r15 = v5315;

    // 0x1426bad98: xor rsi, rax
    rsi = t27;

    // 0x1426bad9b: imul rsi, rax
    rsi = t28;

    // 0x1426bad9f: mov rcx, rsi
    rcx = v5451;

    // 0x1426bada2: shr rcx, 0x3c
    rcx = t29;

    // 0x1426bada6: mov r8, rsi
    r8 = v5451;

    // 0x1426bada9: shr r8, 0x20
    r8 = t30;

    // 0x1426badad: shr r8, cl
    r8 = t31;

    // 0x1426badb0: xor r8, rsi
    r8 = t32;

    // 0x1426badb3: imul r8, rax
    r8 = t33;

    // 0x1426badb7: xor r8, rdx
    r8 = t34;

    // 0x1426badc9: sete cl
    rcx = t35;

    // 0x1426badcc: mov r11d, ecx
    r11 = t36;

    // 0x1426baddf: mov rsi, r15
    rsi = v5442;

    // 0x1426bade2: xor rsi, rax
    rsi = t37;

    // 0x1426bade5: imul rsi, rax
    rsi = t38;

    // 0x1426bade9: mov rcx, rsi
    rcx = v5538;

    // 0x1426badec: shr rcx, 0x3c
    rcx = t39;

    // 0x1426badf0: mov r8, rsi
    r8 = v5538;

    // 0x1426badf3: shr r8, 0x20
    r8 = t40;

    // 0x1426badf7: shr r8, cl
    r8 = t41;

    // 0x1426badfa: xor r8, rsi
    r8 = t42;

    // 0x1426badfd: imul r8, rax
    r8 = t43;

    // 0x1426bae01: xor r8, rdx
    r8 = t44;

    // 0x1426bae16: sete cl
    rcx = t45;

    // 0x1426bae1f: mov eax, r11d
    rax = t36;

    // 0x1426bae22: and al, dil
    rax = t46;

    // 0x1426bae25: and ecx, r14d
    rcx = t47;

    // 0x1426bae28: movzx eax, al
    rax = t48;

    // 0x1426bae2b: and ecx, eax
    rcx = t49;

    // 0x1426bae2d: mov r8, rcx
    r8 = v5628;

    // 0x1426bae41: mov rsi, r15
    rsi = v5442;

    // 0x1426bae44: xor rsi, rax
    rsi = t50;

    // 0x1426bae47: imul rsi, rax
    rsi = t51;

    // 0x1426bae4b: mov rcx, rsi
    rcx = v5659;

    // 0x1426bae4e: shr rcx, 0x3c
    rcx = t52;

    // 0x1426bae52: mov rdi, rsi
    rdi = v5659;

    // 0x1426bae55: shr rdi, 0x20
    rdi = t53;

    // 0x1426bae59: shr rdi, cl
    rdi = t54;

    // 0x1426bae5c: xor rdi, rsi
    rdi = t55;

    // 0x1426bae5f: imul rdi, rax
    rdi = t56;

    // 0x1426bae63: xor rdi, rdx
    rdi = t57;

    // 0x1426bae6d: mov rax, rdi
    rax = v5699;

    // 0x1426bae70: sub rax, rbx
    rax = t58;

    // 0x1426bae73: sub rax, r9
    rax = t59;

    // 0x1426bae80: add rdx, rax
    rdx = t60;

    // 0x1426bae8d: mov r13, qword ptr [rbp - 0x18]
    r13 = v3831;

    // 0x1426bae91: mov rax, r13
    rax = v5747;

    // 0x1426bae94: xor rax, rsi
    rax = t61;

    // 0x1426bae97: imul rax, rsi
    rax = t62;

    // 0x1426bae9b: mov rcx, rax
    rcx = v5758;

    // 0x1426bae9e: shr rcx, 0x3c
    rcx = t63;

    // 0x1426baea2: mov r14, rax
    r14 = v5758;

    // 0x1426baea5: shr r14, 0x20
    r14 = t64;

    // 0x1426baea9: shr r14, cl
    r14 = t65;

    // 0x1426baeac: xor r14, rax
    r14 = t66;

    // 0x1426baeb9: mov r12, r13
    r12 = v5747;

    // 0x1426baebc: xor r12, r15
    r12 = t67;

    // 0x1426baebf: imul r12, r15
    r12 = t68;

    // 0x1426baec3: mov rcx, r12
    rcx = v5805;

    // 0x1426baec6: shr rcx, 0x3c
    rcx = t69;

    // 0x1426baeca: mov rax, r12
    rax = v5805;

    // 0x1426baecd: shr rax, 0x20
    rax = t70;

    // 0x1426baed1: shr rax, cl
    rax = t71;

    // 0x1426baed4: imul r14, rsi
    r14 = t72;

    // 0x1426baed8: xor rax, r12
    rax = t73;

    // 0x1426baedb: imul rax, r15
    rax = t74;

    // 0x1426baedf: imul rdx, r8
    rdx = t75;

    // 0x1426baee3: mov r11, qword ptr [rbp - 0xc0]
    r11 = v2999;

    // 0x1426baef0: lea rdi, [r9 + rdx]
    rdi = t76;

    // 0x1426baef4: add rdi, rbx
    rdi = t77;

    // 0x1426baf01: sub rsi, rdi
    rsi = t78;

    // 0x1426baf0e: imul rsi, rcx
    rsi = v5876;

    // 0x1426baf12: xor r14, rax
    r14 = t79;

    // 0x1426baf30: mov r15, r13
    r15 = v5747;

    // 0x1426baf33: xor r15, r14
    r15 = t80;

    // 0x1426baf36: imul r15, r14
    r15 = t81;

    // 0x1426baf3a: mov rcx, r15
    rcx = v5933;

    // 0x1426baf3d: shr rcx, 0x3c
    rcx = t82;

    // 0x1426baf41: mov r12, r15
    r12 = v5933;

    // 0x1426baf44: shr r12, 0x20
    r12 = t83;

    // 0x1426baf48: shr r12, cl
    r12 = t84;

    // 0x1426baf4b: xor r12, r15
    r12 = t85;

    // 0x1426baf4e: imul r12, r14
    r12 = t86;

    // 0x1426baf52: xor r12, rax
    r12 = t87;

    // 0x1426baf62: sete r8b
    r8 = t88;

    // 0x1426baf74: mov r15, r13
    r15 = v5747;

    // 0x1426baf77: xor r15, r14
    r15 = t89;

    // 0x1426baf7a: imul r15, r14
    r15 = t90;

    // 0x1426baf7e: mov rcx, r15
    rcx = v6007;

    // 0x1426baf81: shr rcx, 0x3c
    rcx = t91;

    // 0x1426baf85: mov r12, r15
    r12 = v6007;

    // 0x1426baf88: shr r12, 0x20
    r12 = t92;

    // 0x1426baf8c: shr r12, cl
    r12 = t93;

    // 0x1426baf8f: xor r12, r15
    r12 = t94;

    // 0x1426baf92: imul r12, r14
    r12 = t95;

    // 0x1426baf96: xor r12, rax
    r12 = t96;

    // 0x1426bafb8: sete r15b
    r15 = t97;

    // 0x1426bafca: xor r13, r10
    r13 = t98;

    // 0x1426bafcd: imul r13, r10
    r13 = t99;

    // 0x1426bafd1: mov rcx, r13
    rcx = v6094;

    // 0x1426bafd4: shr rcx, 0x3c
    rcx = t100;

    // 0x1426bafd8: mov r12, r13
    r12 = v6094;

    // 0x1426bafdb: shr r12, 0x20
    r12 = t101;

    // 0x1426bafdf: shr r12, cl
    r12 = t102;

    // 0x1426bafe2: xor r12, r13
    r12 = t103;

    // 0x1426bafe5: imul r12, r10
    r12 = t104;

    // 0x1426bafe9: xor r12, rax
    r12 = t105;

    // 0x1426baff3: mov rax, r12
    rax = v6134;

    // 0x1426baff6: sub rax, rbx
    rax = t106;

    // 0x1426baff9: sub rax, r9
    rax = t107;

    // 0x1426baffc: sub rax, rdx
    rax = t108;

    // 0x1426bafff: sub rax, rsi
    rax = t109;

    // 0x1426bb00c: add rcx, rax
    rcx = t110;

    // 0x1426bb00f: add rdi, qword ptr [rbp - 0x20]
    rdi = t111;

    // 0x1426bb013: add rdi, rsi
    rdi = t112;

    // 0x1426bb016: and r8b, byte ptr [rbp - 0x50]
    r8 = t113;

    // 0x1426bb01a: and r8b, r15b
    r8 = t114;

    // 0x1426bb01d: movzx eax, r8b
    rax = t115;

    // 0x1426bb021: and eax, r11d
    rax = t116;

    // 0x1426bb024: imul rcx, rax
    rcx = t117;

    // 0x1426bb028: mov rsi, rax
    rsi = v6231;

    // 0x1426bb03c: add rdi, rax
    rdi = t118;

    // 0x1426bb03f: add rdi, rcx
    rdi = t119;

    // 0x1426bb049: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3526;

    // 0x1426bb051: mov rax, qword ptr [rbp - 0x90]
    rax = v3225;

    // 0x1426bb058: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3805;

    // 0x1426bb05c: sub rax, rdx
    rax = t120;

    // 0x1426bb05f: add rax, rcx
    rax = v6297;

    // 0x1426bb062: mov r11, qword ptr [rbp - 0xd8]
    r11 = v5884;

    // 0x1426bb069: or rsi, r11
    rsi = t121;

    // 0x1426bb073: imul rax, rsi
    rax = t122;

    // 0x1426bb077: add rax, rdx
    rax = t123;

    // 0x1426bb07a: mov rcx, rax
    rcx = v6337;

    // 0x1426bb07d: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5007;

    // 0x1426bb08b: mov r15, qword ptr [rbp - 0x78]
    r15 = v3818;

    // 0x1426bb08f: sub r15, qword ptr [rbp - 0x48]
    r15 = v6356;

    // 0x1426bb093: mov rax, qword ptr [rbp - 0x10]
    rax = v2851;

    // 0x1426bb09b: mov r13b, byte ptr [rbp - 0xa0]
    r13 = t124;

    // 0x1426bb0b6: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4190;

    // 0x1426bb0cf: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4250;

    // 0x1426bb0e8: mov rsi, qword ptr [rbp - 0x128]
    rsi = v4348;

    // 0x1426bb0f7: mov r9, qword ptr [rbp - 0x70]
    r9 = v2673;

    // 0x1426bb102: setne dil
    rdi = t125;

    // 0x1426bb106: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5628;

    // 0x1426bb10d: or r8, qword ptr [rbp - 0xf0]
    r8 = t126;

    // 0x1426bb114: mov r14, qword ptr [rbp - 0x98]
    r14 = v3777;

    // 0x1426bb11b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3909;

    // 0x1426bb125: mov r10, qword ptr [rbp - 0x28]
    r10 = v4773;

    // 0x1426bb12d: add r14, rcx
    r14 = v6476;

    // 0x1426bb130: mov r12, qword ptr [rbp - 0x110]
    r12 = v4865;

    // 0x1426bb137: or r12, qword ptr [rbp - 0x40]
    r12 = v6500;

    // 0x1426bb145: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3078;

    // 0x1426bb150: imul rsi, r12
    rsi = v6517;

    // 0x1426bb16c: add rax, rcx
    rax = v6535;

    // 0x1426bb16f: imul rax, r12
    rax = v6537;

    // 0x1426bb17a: or dil, r13b
    rdi = t125;

    // 0x1426bb17d: and dil, bl
    rdi = t127;

    // 0x1426bb1a1: imul rax, r8
    rax = t128;

    // 0x1426bb1ac: or r8, r11
    r8 = t129;

    // 0x1426bb1af: or r8, qword ptr [rbp - 0xe0]
    r8 = t130;

    // 0x1426bb1ba: or r8, rax
    r8 = v6645;

    // 0x1426bb1bd: mov rax, r15
    rax = v6358;

    // 0x1426bb1c0: imul rax, r8
    rax = t131;

    // 0x1426bb1c4: add rax, qword ptr [rbp - 0x48]
    rax = v6663;

    // 0x1426bb1c8: mov rdi, r9
    rdi = v6439;

    // 0x1426bb1cf: mov rax, qword ptr [rbp - 0x18]
    rax = v3831;

    // 0x1426bb1d3: mov r13, qword ptr [rbp - 0x78]
    r13 = v6392;

    // 0x1426bb1d7: sub rax, r13
    rax = v6688;

    // 0x1426bb1da: imul rax, r8
    rax = t132;

    // 0x1426bb1de: add rax, r13
    rax = v6700;

    // 0x1426bb1e5: mov rax, qword ptr [rbp - 0x170]
    rax = v3844;

    // 0x1426bb1ec: mov r9, qword ptr [rbp - 0x150]
    r9 = v4808;

    // 0x1426bb1f3: sub rax, r9
    rax = v6723;

    // 0x1426bb1f6: imul rax, r8
    rax = t133;

    // 0x1426bb1fa: add rax, r9
    rax = v6735;

    // 0x1426bb204: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3711;

    // 0x1426bb215: add rax, rdx
    rax = v6590;

    // 0x1426bb218: sub r9, rdx
    r9 = v6770;

    // 0x1426bb21b: imul r9, qword ptr [rbp - 0x90]
    r9 = t134;

    // 0x1426bb223: add r9, rax
    r9 = v6794;

    // 0x1426bb22d: mov rax, qword ptr [rbp - 0x178]
    rax = v3870;

    // 0x1426bb234: mov r13, qword ptr [rbp - 0x80]
    r13 = v6409;

    // 0x1426bb238: sub rax, r13
    rax = v6817;

    // 0x1426bb23b: imul rax, r8
    rax = t135;

    // 0x1426bb23f: add rax, r13
    rax = v6829;

    // 0x1426bb249: mov rax, qword ptr [rbp - 0x180]
    rax = v3883;

    // 0x1426bb250: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4695;

    // 0x1426bb257: sub rax, rcx
    rax = v6852;

    // 0x1426bb25a: imul rax, r8
    rax = t136;

    // 0x1426bb25e: add rax, rcx
    rax = v6864;

    // 0x1426bb268: mov rax, qword ptr [rbp - 0xa8]
    rax = v3896;

    // 0x1426bb26f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4710;

    // 0x1426bb276: sub rax, rcx
    rax = v6887;

    // 0x1426bb279: imul rax, r8
    rax = t137;

    // 0x1426bb27d: add rax, rcx
    rax = v6899;

    // 0x1426bb291: add rcx, qword ptr [rbp - 0xb8]
    rcx = t138;

    // 0x1426bb2a2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2851;

    // 0x1426bb2a9: add rcx, rax
    rcx = t139;

    // 0x1426bb2b0: mov rax, qword ptr [rbp - 0x68]
    rax = v3857;

    // 0x1426bb2b4: mov r8, qword ptr [rbp - 0x20]
    r8 = v3792;

    // 0x1426bb342: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5129;

    // 0x1426bb36f: mov r8d, dword ptr [rbp - 0xc8]
    r8 = t140;

    // 0x1426bb376: and r8d, dword ptr [rbp - 0xc4]
    r8 = t141;

    // 0x1426bb382: mov edi, dword ptr [rbp - 0xcc]
    rdi = t142;

    // 0x1426bb388: and edi, edx
    rdi = t143;

    // 0x1426bb38a: and edi, r8d
    rdi = t144;

    // 0x1426bb3a7: add r8, qword ptr [rbp - 0x140]
    r8 = t145;

    // 0x1426bb3b9: mov rsi, r14
    rsi = v6966;

    // 0x1426bb409: mov r9d, r8d
    r9 = t146;

    // 0x1426bb40c: sub r9d, r14d
    r9 = t147;

    // 0x1426bb40f: sub r9d, edx
    r9 = t148;

    // 0x1426bb412: sub r9d, r15d
    r9 = t149;

    // 0x1426bb415: imul r9d, edi
    r9 = t150;

    // 0x1426bb43a: shr r8, 0x20
    r8 = t151;

    // 0x1426bb43e: sub r8d, r11d
    r8 = t152;

    // 0x1426bb441: sub r8d, r12d
    r8 = t153;

    // 0x1426bb444: sub r8d, r10d
    r8 = t154;

    // 0x1426bb447: imul r8d, edi
    r8 = t155;

    // 0x1426bb44b: or edi, ebx
    rdi = t156;

    // 0x1426bb461: mov al, byte ptr [rbp - 1]
    rax = t157;

    // 0x1426bb464: and al, byte ptr [rbp - 2]
    rax = t158;

    // 0x1426bb467: and al, byte ptr [rbp - 0x50]
    rax = t159;

    // 0x1426bb46a: movzx eax, al
    rax = t160;

    // 0x1426bb46d: and eax, dword ptr [rbp - 0xc0]
    rax = t161;

    // 0x1426bb487: add rdx, qword ptr [rbp - 0x118]
    rdx = t162;

    // 0x1426bb493: mov rax, qword ptr [rbp - 0x38]
    rax = v6943;

    // 0x1426bb497: sub ecx, eax
    rcx = t163;

    // 0x1426bb49d: add ecx, eax
    rcx = t164;

    // 0x1426bb49f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6426;

    // 0x1426bb4a3: sub edi, ecx
    rdi = t165;

    // 0x1426bb4a5: imul edi, esi
    rdi = t165;

    // 0x1426bb4aa: sub esi, ecx
    rsi = t166;

    // 0x1426bb4ac: mov eax, edx
    rax = t167;

    // 0x1426bb4ae: sub eax, ecx
    rax = t168;

    // 0x1426bb4b0: add ecx, edi
    rcx = t169;

    // 0x1426bb4b2: sub esi, edi
    rsi = t170;

    // 0x1426bb4b4: sub eax, edi
    rax = t171;

    // 0x1426bb4b6: mov edi, dword ptr [rbp - 0x40]
    rdi = t156;

    // 0x1426bb4b9: imul esi, edi
    rsi = t172;

    // 0x1426bb4bc: add ecx, esi
    rcx = t173;

    // 0x1426bb4be: sub eax, esi
    rax = t174;

    // 0x1426bb4c0: imul eax, dword ptr [rbp - 0x10]
    rax = t175;

    // 0x1426bb4c4: add eax, ecx
    rax = t176;

    // 0x1426bb4c6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1426bb4d0: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6943;

    // 0x1426bb4d4: shr rsi, 0x20
    rsi = t177;

    // 0x1426bb4dd: sub eax, esi
    rax = t178;

    // 0x1426bb4e3: add eax, esi
    rax = t179;

    // 0x1426bb4e5: mov rcx, qword ptr [rbp - 0x30]
    rcx = v6426;

    // 0x1426bb4ed: sub ecx, eax
    rcx = t180;

    // 0x1426bb4ef: imul ecx, dword ptr [rbp - 0xa8]
    rcx = t180;

    // 0x1426bb4fa: sub ebx, eax
    rbx = t181;

    // 0x1426bb4fc: sub ebx, ecx
    rbx = t182;

    // 0x1426bb4fe: imul ebx, edi
    rbx = t183;

    // 0x1426bb501: shr rdx, 0x20
    rdx = t184;

    // 0x1426bb505: sub edx, eax
    rdx = t185;

    // 0x1426bb507: add eax, ecx
    rax = t186;

    // 0x1426bb509: sub edx, ecx
    rdx = t187;

    // 0x1426bb50b: add eax, ebx
    rax = t188;

    // 0x1426bb50d: sub edx, ebx
    rdx = t189;

    // 0x1426bb50f: imul edx, dword ptr [rbp - 0x10]
    rdx = t190;

    // 0x1426bb513: add edx, eax
    rdx = t191;

    // 0x1426bb515: mov rcx, qword ptr [rbp - 0x70]
    rcx = v2673;

    // 0x1426bb51f: mov rax, qword ptr [rbp - 0x58]
    rax = v7347;

    // 0x1426bb529: add r9d, eax
    r9 = t192;

    // 0x1426bb53a: add r8d, eax
    r8 = t193;

    // 0x1426bb544: mov rax, qword ptr [rbp - 0x60]
    rax = v7049;

    // 0x1426bb548: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7113;

    // 0x1426bb564: mov rax, qword ptr [rbp - 0x18]
    rax = v7092;

    // 0x1426bb572: mov r12, rcx
    r12 = v7883;

    // 0x1426bb58b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6594;

    // 0x1426bb592: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6623;

    // 0x1426bb599: sub rcx, rdi
    rcx = t194;

    // 0x1426bb5a6: add rax, rcx
    rax = t195;

    // 0x1426bb5a9: imul rax, qword ptr [rbp - 0xd8]
    rax = v8040;

    // 0x1426bb5b1: sub rcx, rax
    rcx = t196;

    // 0x1426bb5b4: mov rsi, rcx
    rsi = v8052;

    // 0x1426bb5c1: add rcx, rsi
    rcx = t197;

    // 0x1426bb5c4: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t198;

    // 0x1426bb5cc: add rdx, qword ptr [rbp - 0x68]
    rdx = v3857;

    // 0x1426bb5d7: add rdx, rdi
    rdx = t199;

    // 0x1426bb5da: add rdx, rax
    rdx = t200;

    // 0x1426bb5dd: add rdx, rcx
    rdx = t201;

    // 0x1426bb5ea: add rax, rdx
    rax = t202;

    // 0x1426bb5ed: add rax, qword ptr [rbp - 0x120]
    rax = t203;

    // 0x1426bb5fb: pop rbp
    rbp = v2057;

    // 0x1403e3b72: mov rsp, r12
    rsp = v8010;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6345;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6667;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6704;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6739;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6798;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v6833;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6868;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6903;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e3b82: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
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
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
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
    *(uint8_t*)0x7fff001fee97 = t218;
    *(uint8_t*)0x7fff001fee96 = t219;
    *(uint8_t*)0x7fff001fee95 = t220;
    *(uint8_t*)0x7fff001fee94 = t221;
    *(uint8_t*)0x7fff001fee93 = t222;
    *(uint8_t*)0x7fff001fee92 = t223;
    *(uint8_t*)0x7fff001fee91 = t224;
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
    *(uint8_t*)0x7fff001feecf = t225;
    *(uint8_t*)0x7fff001feece = t226;
    *(uint8_t*)0x7fff001feecd = t227;
    *(uint8_t*)0x7fff001feecc = t228;
    *(uint8_t*)0x7fff001feecb = t229;
    *(uint8_t*)0x7fff001feeca = t230;
    *(uint8_t*)0x7fff001feec9 = t231;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t232;
    *(uint8_t*)0x7fff001fee26 = t233;
    *(uint8_t*)0x7fff001fee25 = t234;
    *(uint8_t*)0x7fff001fee24 = t235;
    *(uint8_t*)0x7fff001fee23 = t236;
    *(uint8_t*)0x7fff001fee22 = t237;
    *(uint8_t*)0x7fff001fee21 = t238;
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
    *(uint8_t*)0x7fff001fef2f = t239;
    *(uint8_t*)0x7fff001fef2e = t240;
    *(uint8_t*)0x7fff001fef2d = t241;
    *(uint8_t*)0x7fff001fef2c = t242;
    *(uint8_t*)0x7fff001fef2b = t243;
    *(uint8_t*)0x7fff001fef2a = t244;
    *(uint8_t*)0x7fff001fef29 = t245;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t246;
    *(uint8_t*)0x7fff001fef3e = t247;
    *(uint8_t*)0x7fff001fef3d = t248;
    *(uint8_t*)0x7fff001fef3c = t249;
    *(uint8_t*)0x7fff001fef3b = t250;
    *(uint8_t*)0x7fff001fef3a = t251;
    *(uint8_t*)0x7fff001fef39 = t252;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t253;
    *(uint8_t*)0x7fff001fef46 = t254;
    *(uint8_t*)0x7fff001fef45 = t255;
    *(uint8_t*)0x7fff001fef44 = t256;
    *(uint8_t*)0x7fff001fef43 = t257;
    *(uint8_t*)0x7fff001fef42 = t258;
    *(uint8_t*)0x7fff001fef41 = t259;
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
    *(uint8_t*)0x7fff001fef67 = t260;
    *(uint8_t*)0x7fff001fef66 = t261;
    *(uint8_t*)0x7fff001fef65 = t262;
    *(uint8_t*)0x7fff001fef64 = t263;
    *(uint8_t*)0x7fff001fef63 = t264;
    *(uint8_t*)0x7fff001fef62 = t265;
    *(uint8_t*)0x7fff001fef61 = t266;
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
    *(uint8_t*)0x7fff001fef97 = t267;
    *(uint8_t*)0x7fff001fef96 = t268;
    *(uint8_t*)0x7fff001fef95 = t269;
    *(uint8_t*)0x7fff001fef94 = t270;
    *(uint8_t*)0x7fff001fef93 = t271;
    *(uint8_t*)0x7fff001fef92 = t272;
    *(uint8_t*)0x7fff001fef91 = t273;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t274;
    *(uint8_t*)0x7fff001fef9e = t275;
    *(uint8_t*)0x7fff001fef9d = t276;
    *(uint8_t*)0x7fff001fef9c = t277;
    *(uint8_t*)0x7fff001fef9b = t278;
    *(uint8_t*)0x7fff001fef9a = t279;
    *(uint8_t*)0x7fff001fef99 = t280;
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
    *(uint8_t*)0x7fff001fefb7 = t281;
    *(uint8_t*)0x7fff001fefb6 = t282;
    *(uint8_t*)0x7fff001fefb5 = t283;
    *(uint8_t*)0x7fff001fefb4 = t284;
    *(uint8_t*)0x7fff001fefb3 = t285;
    *(uint8_t*)0x7fff001fefb2 = t286;
    *(uint8_t*)0x7fff001fefb1 = t287;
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

    // 0x140448462: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401d43df: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401d43f9: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x1401d440b: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x1401d4420: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x1426ba529: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1426ba53c: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v2825;

    // 0x1426ba548: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t288;
    *(uint8_t*)0x7fff001fed7e = t289;
    *(uint8_t*)0x7fff001fed7d = t290;
    *(uint8_t*)0x7fff001fed7c = t291;
    *(uint8_t*)0x7fff001fed7b = t292;
    *(uint8_t*)0x7fff001fed7a = t293;
    *(uint8_t*)0x7fff001fed79 = t294;
    *(uint64_t*)0x7fff001fed78 = v2838;

    // 0x1426ba570: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x335dfec9500a0672;

    // 0x1426ba576: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x1;

    // 0x1426ba585: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x438334e9e816b744;

    // 0x1426ba58b: mov dword ptr [rbp - 0x60], ebx
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x1426ba598: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x438334e9e816b743;

    // 0x1426ba5a9: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2937;

    // 0x1426ba5d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xbf126742abbd89c;

    // 0x1426ba5e0: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2999;

    // 0x1426ba5f4: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x6c;
    *(uint8_t*)0x7fff001fee26 = 0xf6;
    *(uint8_t*)0x7fff001fee25 = 0x1e;
    *(uint8_t*)0x7fff001fee24 = 0xd3;
    *(uint64_t*)0x7fff001fee20 = v2851;

    // 0x1426ba61c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3078;

    // 0x1426ba646: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3130;

    // 0x1426ba651: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x1426ba663: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3172;

    // 0x1426ba6c5: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1426ba6d5: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba6db: cmp eax, edi
    *(bytes<0>*)<sym> = 0x384751;

    // 0x1426ba72b: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3225;

    // 0x1426ba73b: cmp qword ptr [rbp - 0x18], r12
    *(bytes<0>*)<sym> = v3172;

    // 0x1426ba742: cmp rsi, r12
    *(bytes<0>*)<sym> = v3225;

    // 0x1426ba748: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3526;

    // 0x1426ba76d: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba77b: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1426ba787: cmp r11d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = 0xf9e92;

    // 0x1426ba7a9: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3711;

    // 0x1426ba7f5: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3777;

    // 0x1426ba7ff: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3792;

    // 0x1426ba807: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t295;
    *(uint8_t*)0x7fff001fee06 = t296;
    *(uint8_t*)0x7fff001fee05 = t297;
    *(uint8_t*)0x7fff001fee04 = t298;
    *(uint8_t*)0x7fff001fee03 = t299;
    *(uint8_t*)0x7fff001fee02 = t300;
    *(uint8_t*)0x7fff001fee01 = t301;
    *(uint64_t*)0x7fff001fee00 = v3805;

    // 0x1426ba80f: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3818;

    // 0x1426ba817: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t302;
    *(uint8_t*)0x7fff001fee1e = t303;
    *(uint8_t*)0x7fff001fee1d = t304;
    *(uint8_t*)0x7fff001fee1c = t305;
    *(uint8_t*)0x7fff001fee1b = t306;
    *(uint8_t*)0x7fff001fee1a = t307;
    *(uint8_t*)0x7fff001fee19 = t308;
    *(uint64_t*)0x7fff001fee18 = v3831;

    // 0x1426ba822: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t309;
    *(uint8_t*)0x7fff001fecc6 = t310;
    *(uint8_t*)0x7fff001fecc5 = t311;
    *(uint8_t*)0x7fff001fecc4 = t312;
    *(uint8_t*)0x7fff001fecc3 = t313;
    *(uint8_t*)0x7fff001fecc2 = t314;
    *(uint8_t*)0x7fff001fecc1 = t315;
    *(uint64_t*)0x7fff001fecc0 = v3844;

    // 0x1426ba830: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v3857;

    // 0x1426ba83b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t316;
    *(uint8_t*)0x7fff001fecbe = t317;
    *(uint8_t*)0x7fff001fecbd = t318;
    *(uint8_t*)0x7fff001fecbc = t319;
    *(uint8_t*)0x7fff001fecbb = t320;
    *(uint8_t*)0x7fff001fecba = t321;
    *(uint8_t*)0x7fff001fecb9 = t322;
    *(uint64_t*)0x7fff001fecb8 = v3870;

    // 0x1426ba849: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t323;
    *(uint8_t*)0x7fff001fecb6 = t324;
    *(uint8_t*)0x7fff001fecb5 = t325;
    *(uint8_t*)0x7fff001fecb4 = t326;
    *(uint8_t*)0x7fff001fecb3 = t327;
    *(uint8_t*)0x7fff001fecb2 = t328;
    *(uint8_t*)0x7fff001fecb1 = t329;
    *(uint64_t*)0x7fff001fecb0 = v3883;

    // 0x1426ba857: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t330;
    *(uint8_t*)0x7fff001fed8e = t331;
    *(uint8_t*)0x7fff001fed8d = t332;
    *(uint8_t*)0x7fff001fed8c = t333;
    *(uint8_t*)0x7fff001fed8b = t334;
    *(uint8_t*)0x7fff001fed8a = t335;
    *(uint8_t*)0x7fff001fed89 = t336;
    *(uint64_t*)0x7fff001fed88 = v3896;

    // 0x1426ba864: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3909;

    // 0x1426ba87c: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0x9c;
    *(uint8_t*)0x7fff001ff00e = 0xd;
    *(uint8_t*)0x7fff001ff00d = 0x63;
    *(uint8_t*)0x7fff001ff00c = 0xe7;
    *(uint8_t*)0x7fff001ff00b = 0xa4;
    *(uint8_t*)0x7fff001ff00a = 0xb8;
    *(uint8_t*)0x7fff001ff009 = 0x47;
    *(uint64_t*)0x7fff001ff008 = v3765;

    // 0x1426ba968: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0x7b;
    *(uint8_t*)0x7fff001fecfd = 0x2b;
    *(uint8_t*)0x7fff001fecfc = 0x5b;
    *(uint8_t*)0x7fff001fecfb = 0x4b;
    *(uint8_t*)0x7fff001fecfa = 0x5b;
    *(uint8_t*)0x7fff001fecf9 = 0x6;
    *(uint64_t*)0x7fff001fecf8 = v4190;

    // 0x1426ba999: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x28;
    *(uint8_t*)0x7fff001fed06 = 0xb3;
    *(uint8_t*)0x7fff001fed05 = 0xad;
    *(uint8_t*)0x7fff001fed04 = 0x47;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x15;
    *(uint8_t*)0x7fff001fed01 = 0xa1;
    *(uint64_t*)0x7fff001fed00 = v4250;

    // 0x1426ba9ec: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x6b;
    *(uint8_t*)0x7fff001fed0e = 0xe0;
    *(uint8_t*)0x7fff001fed0d = 0x13;
    *(uint8_t*)0x7fff001fed0c = 0x14;
    *(uint8_t*)0x7fff001fed0b = 0x3b;
    *(uint8_t*)0x7fff001fed0a = 0x35;
    *(uint8_t*)0x7fff001fed09 = 0x88;
    *(uint64_t*)0x7fff001fed08 = v4348;

    // 0x1426baa58: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x1;
    *(uint8_t*)0x7fff001fecce = 0xc6;
    *(uint8_t*)0x7fff001feccd = 0x5e;
    *(uint8_t*)0x7fff001feccc = 0x3a;
    *(uint8_t*)0x7fff001feccb = 0x12;
    *(uint8_t*)0x7fff001fecca = 0x1c;
    *(uint8_t*)0x7fff001fecc9 = 0xc;
    *(uint64_t*)0x7fff001fecc8 = v4482;

    // 0x1426baa7b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc9cb7be8d0278dea;

    // 0x1426baabd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x46118ddddb38fb36;

    // 0x1426baaff: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6a80818af94d5300;

    // 0x1426bab10: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4695;

    // 0x1426bab25: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4710;

    // 0x1426bab6f: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4773;

    // 0x1426babb5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4865;

    // 0x1426babdf: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0x9f;
    *(uint8_t*)0x7fff001fed2d = 0x1e;
    *(uint8_t*)0x7fff001fed2c = 0x95;
    *(uint8_t*)0x7fff001fed2b = 0xab;
    *(uint8_t*)0x7fff001fed2a = 0x4a;
    *(uint8_t*)0x7fff001fed29 = 0x58;
    *(uint64_t*)0x7fff001fed28 = v4913;

    // 0x1426bac2a: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xbb;
    *(uint8_t*)0x7fff001fed36 = 0xac;
    *(uint8_t*)0x7fff001fed35 = 0x49;
    *(uint8_t*)0x7fff001fed34 = 0x44;
    *(uint8_t*)0x7fff001fed33 = 0xba;
    *(uint8_t*)0x7fff001fed32 = 0x1a;
    *(uint8_t*)0x7fff001fed31 = 0x29;
    *(uint64_t*)0x7fff001fed30 = v5007;

    // 0x1426bac41: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4808;

    // 0x1426bac7a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0xc0;
    *(uint8_t*)0x7fff001fed3e = 0x82;
    *(uint8_t*)0x7fff001fed3d = 0xbd;
    *(uint8_t*)0x7fff001fed3c = 0xcb;
    *(uint8_t*)0x7fff001fed3b = 0x7;
    *(uint8_t*)0x7fff001fed3a = 0x8c;
    *(uint8_t*)0x7fff001fed39 = 0x76;
    *(uint64_t*)0x7fff001fed38 = v5100;

    // 0x1426bac90: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5129;

    // 0x1426bacc3: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x8e;
    *(uint8_t*)0x7fff001fecee = 0xf9;
    *(uint8_t*)0x7fff001feced = 0xee;
    *(uint8_t*)0x7fff001fecec = 0xf6;
    *(uint8_t*)0x7fff001feceb = 0x90;
    *(uint8_t*)0x7fff001fecea = 0x60;
    *(uint8_t*)0x7fff001fece9 = 0x1a;
    *(uint64_t*)0x7fff001fece8 = v5200;

    // 0x1426bad60: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5385;

    // 0x1426bad7a: cmp r8, rax
    *(bytes<0>*)<sym> = t337;

    // 0x1426bad80: mov edi, ecx
    *(bytes<0>*)<sym> = t338;

    // 0x1426bad82: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = t339;
    *(uint32_t*)0x7fff001fed68 = t338;

    // 0x1426badc6: cmp r8, rax
    *(bytes<0>*)<sym> = t340;

    // 0x1426badcc: mov r11d, ecx
    *(bytes<0>*)<sym> = t341;

    // 0x1426badcf: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = t342;
    *(uint32_t*)0x7fff001fed64 = t341;

    // 0x1426bae0e: cmp r8, rax
    *(bytes<0>*)<sym> = t343;

    // 0x1426bae19: mov dword ptr [rbp - 0xc4], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = t344;
    *(uint32_t*)0x7fff001fed6c = t345;

    // 0x1426bae25: and ecx, r14d
    *(bytes<0>*)<sym> = t346;

    // 0x1426bae28: movzx eax, al
    *(bytes<0>*)<sym> = t347;
    *(bytes<0>*)<sym> = t348;

    // 0x1426bae2b: and ecx, eax
    *(bytes<0>*)<sym> = t349;

    // 0x1426bae30: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t350;
    *(uint8_t*)0x7fff001fed4e = t351;
    *(uint8_t*)0x7fff001fed4d = t352;
    *(uint8_t*)0x7fff001fed4c = t353;
    *(uint8_t*)0x7fff001fed4b = t354;
    *(uint8_t*)0x7fff001fed4a = t355;
    *(uint8_t*)0x7fff001fed49 = t356;
    *(uint64_t*)0x7fff001fed48 = v5628;

    // 0x1426bae66: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t357;
    *(uint8_t*)0x7fff001fecf6 = t358;
    *(uint8_t*)0x7fff001fecf5 = t359;
    *(uint8_t*)0x7fff001fecf4 = t360;
    *(uint8_t*)0x7fff001fecf3 = t361;
    *(uint8_t*)0x7fff001fecf2 = t362;
    *(uint8_t*)0x7fff001fecf1 = t363;
    *(uint64_t*)0x7fff001fecf0 = v5699;

    // 0x1426baf07: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5884;

    // 0x1426baf1f: cmp r14, rcx
    *(bytes<0>*)<sym> = t364;

    // 0x1426baf5f: cmp r12, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x1426baf66: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fee2e = t366;
    *(uint8_t*)0x7fff001fee2e = t366;

    // 0x1426bafa3: cmp r12, rcx
    *(bytes<0>*)<sym> = t367;

    // 0x1426bafb4: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v6066;

    // 0x1426bafbc: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = t368;
    *(uint8_t*)0x7fff001fee2f = t368;

    // 0x1426bafec: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = t369;
    *(uint8_t*)0x7fff001fed1e = t370;
    *(uint8_t*)0x7fff001fed1d = t371;
    *(uint8_t*)0x7fff001fed1c = t372;
    *(uint8_t*)0x7fff001fed1b = t373;
    *(uint8_t*)0x7fff001fed1a = t374;
    *(uint8_t*)0x7fff001fed19 = t375;
    *(uint64_t*)0x7fff001fed18 = v6134;

    // 0x1426bb01d: movzx eax, r8b
    *(bytes<0>*)<sym> = t376;
    *(bytes<0>*)<sym> = t377;

    // 0x1426bb021: and eax, r11d
    *(bytes<0>*)<sym> = t378;

    // 0x1426bb02b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t379;
    *(uint8_t*)0x7fff001fed56 = t380;
    *(uint8_t*)0x7fff001fed55 = t381;
    *(uint8_t*)0x7fff001fed54 = t382;
    *(uint8_t*)0x7fff001fed53 = t383;
    *(uint8_t*)0x7fff001fed52 = t384;
    *(uint8_t*)0x7fff001fed51 = t385;
    *(uint64_t*)0x7fff001fed50 = v6231;

    // 0x1426bb042: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t386;
    *(uint8_t*)0x7fff001fed16 = t387;
    *(uint8_t*)0x7fff001fed15 = t388;
    *(uint8_t*)0x7fff001fed14 = t389;
    *(uint8_t*)0x7fff001fed13 = t390;
    *(uint8_t*)0x7fff001fed12 = t391;
    *(uint8_t*)0x7fff001fed11 = t392;
    *(uint64_t*)0x7fff001fed10 = v6265;

    // 0x1426bb06c: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t393;
    *(uint8_t*)0x7fff001feda6 = t394;
    *(uint8_t*)0x7fff001feda5 = t395;
    *(uint8_t*)0x7fff001feda4 = t396;
    *(uint8_t*)0x7fff001feda3 = t397;
    *(uint8_t*)0x7fff001feda2 = t398;
    *(uint8_t*)0x7fff001feda1 = t399;
    *(uint64_t*)0x7fff001feda0 = v6315;

    // 0x1426bb0c1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6392;

    // 0x1426bb0da: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6409;

    // 0x1426bb0f3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6426;

    // 0x1426bb0fb: mov qword ptr [r9], rdi
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v6265;

    // 0x1426bb0fe: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t400;
    *(uint8_t*)0x7fff001fee4e = t401;
    *(uint8_t*)0x7fff001fee4d = t402;
    *(uint8_t*)0x7fff001fee4c = t403;
    *(uint8_t*)0x7fff001fee4b = t404;
    *(uint8_t*)0x7fff001fee4a = t405;
    *(uint8_t*)0x7fff001fee49 = t406;
    *(uint64_t*)0x7fff001fee48 = v6345;

    // 0x1426bb173: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x61;
    *(uint8_t*)0x7fff001fed9e = 0xa3;
    *(uint8_t*)0x7fff001fed9d = 0x29;
    *(uint8_t*)0x7fff001fed9c = 0x51;
    *(uint8_t*)0x7fff001fed9b = 0x63;
    *(uint8_t*)0x7fff001fed9a = 0x4f;
    *(uint8_t*)0x7fff001fed99 = 0x83;
    *(uint64_t*)0x7fff001fed98 = v6545;

    // 0x1426bb18d: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x9e;
    *(uint8_t*)0x7fff001fed96 = 0x5c;
    *(uint8_t*)0x7fff001fed95 = 0xd6;
    *(uint8_t*)0x7fff001fed94 = 0xae;
    *(uint8_t*)0x7fff001fed93 = 0x9c;
    *(uint8_t*)0x7fff001fed92 = 0xb0;
    *(uint8_t*)0x7fff001fed91 = 0x7c;
    *(uint64_t*)0x7fff001fed90 = v6594;

    // 0x1426bb1a5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t407;
    *(uint8_t*)0x7fff001fedae = t408;
    *(uint8_t*)0x7fff001fedad = t409;
    *(uint8_t*)0x7fff001fedac = t410;
    *(uint8_t*)0x7fff001fedab = t411;
    *(uint8_t*)0x7fff001fedaa = t412;
    *(uint8_t*)0x7fff001feda9 = t413;
    *(uint64_t*)0x7fff001feda8 = v6623;

    // 0x1426bb1cb: mov qword ptr [r9 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t414;
    *(uint8_t*)0x7fff001fee8e = t415;
    *(uint8_t*)0x7fff001fee8d = t416;
    *(uint8_t*)0x7fff001fee8c = t417;
    *(uint8_t*)0x7fff001fee8b = t418;
    *(uint8_t*)0x7fff001fee8a = t419;
    *(uint8_t*)0x7fff001fee89 = t420;
    *(uint64_t*)0x7fff001fee88 = v6667;

    // 0x1426bb1e1: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t421;
    *(uint8_t*)0x7fff001fee96 = t422;
    *(uint8_t*)0x7fff001fee95 = t423;
    *(uint8_t*)0x7fff001fee94 = t424;
    *(uint8_t*)0x7fff001fee93 = t425;
    *(uint8_t*)0x7fff001fee92 = t426;
    *(uint8_t*)0x7fff001fee91 = t427;
    *(uint64_t*)0x7fff001fee90 = v6704;

    // 0x1426bb1fd: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t428;
    *(uint8_t*)0x7fff001feece = t429;
    *(uint8_t*)0x7fff001feecd = t430;
    *(uint8_t*)0x7fff001feecc = t431;
    *(uint8_t*)0x7fff001feecb = t432;
    *(uint8_t*)0x7fff001feeca = t433;
    *(uint8_t*)0x7fff001feec9 = t434;
    *(uint64_t*)0x7fff001feec8 = v6739;

    // 0x1426bb226: mov qword ptr [rdi + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t435;
    *(uint8_t*)0x7fff001fef36 = t436;
    *(uint8_t*)0x7fff001fef35 = t437;
    *(uint8_t*)0x7fff001fef34 = t438;
    *(uint8_t*)0x7fff001fef33 = t439;
    *(uint8_t*)0x7fff001fef32 = t440;
    *(uint8_t*)0x7fff001fef31 = t441;
    *(uint64_t*)0x7fff001fef30 = v6798;

    // 0x1426bb242: mov qword ptr [rdi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t442;
    *(uint8_t*)0x7fff001fef46 = t443;
    *(uint8_t*)0x7fff001fef45 = t444;
    *(uint8_t*)0x7fff001fef44 = t445;
    *(uint8_t*)0x7fff001fef43 = t446;
    *(uint8_t*)0x7fff001fef42 = t447;
    *(uint8_t*)0x7fff001fef41 = t448;
    *(uint64_t*)0x7fff001fef40 = v6833;

    // 0x1426bb261: mov qword ptr [rdi + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t449;
    *(uint8_t*)0x7fff001fef96 = t450;
    *(uint8_t*)0x7fff001fef95 = t451;
    *(uint8_t*)0x7fff001fef94 = t452;
    *(uint8_t*)0x7fff001fef93 = t453;
    *(uint8_t*)0x7fff001fef92 = t454;
    *(uint8_t*)0x7fff001fef91 = t455;
    *(uint64_t*)0x7fff001fef90 = v6868;

    // 0x1426bb280: mov qword ptr [rdi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t456;
    *(uint8_t*)0x7fff001fef9e = t457;
    *(uint8_t*)0x7fff001fef9d = t458;
    *(uint8_t*)0x7fff001fef9c = t459;
    *(uint8_t*)0x7fff001fef9b = t460;
    *(uint8_t*)0x7fff001fef9a = t461;
    *(uint8_t*)0x7fff001fef99 = t462;
    *(uint64_t*)0x7fff001fef98 = v6903;

    // 0x1426bb2ac: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t463;
    *(uint8_t*)0x7fff001fedfe = t464;
    *(uint8_t*)0x7fff001fedfd = t465;
    *(uint8_t*)0x7fff001fedfc = t466;
    *(uint8_t*)0x7fff001fedfb = t467;
    *(uint8_t*)0x7fff001fedfa = t468;
    *(uint8_t*)0x7fff001fedf9 = t469;
    *(uint64_t*)0x7fff001fedf8 = v6943;

    // 0x1426bb2dd: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xf0;
    *(uint8_t*)0x7fff001fed7e = 0xbe;
    *(uint8_t*)0x7fff001fed7d = 0xde;
    *(uint8_t*)0x7fff001fed7c = 0x48;
    *(uint8_t*)0x7fff001fed7b = 0x37;
    *(uint8_t*)0x7fff001fed7a = 0xc3;
    *(uint8_t*)0x7fff001fed79 = 0x74;
    *(uint64_t*)0x7fff001fed78 = v6988;

    // 0x1426bb31d: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xf5;
    *(uint8_t*)0x7fff001fedd2 = 0xe3;
    *(uint8_t*)0x7fff001fedd1 = 0xd0;
    *(uint64_t*)0x7fff001fedd0 = v7049;

    // 0x1426bb33e: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = 0x86;
    *(uint8_t*)0x7fff001fee1e = 0x81;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0xa5;
    *(uint8_t*)0x7fff001fee1b = 0x33;
    *(uint8_t*)0x7fff001fee1a = 0x3a;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7092;

    // 0x1426bb34a: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7113;

    // 0x1426bb35b: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7147;

    // 0x1426bb36f: mov r8d, dword ptr [rbp - 0xc8]
    *(bytes<0>*)<sym> = t338;

    // 0x1426bb376: and r8d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t470;

    // 0x1426bb382: mov edi, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = t341;

    // 0x1426bb388: and edi, edx
    *(bytes<0>*)<sym> = t471;

    // 0x1426bb38a: and edi, r8d
    *(bytes<0>*)<sym> = t472;

    // 0x1426bb3bc: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x28;
    *(uint8_t*)0x7fff001fed86 = 0xe;
    *(uint8_t*)0x7fff001fed85 = 0xf5;
    *(uint8_t*)0x7fff001fed84 = 0xe8;
    *(uint8_t*)0x7fff001fed83 = 0x4f;
    *(uint8_t*)0x7fff001fed82 = 0x21;
    *(uint8_t*)0x7fff001fed81 = 0xe5;
    *(uint64_t*)0x7fff001fed80 = v6966;

    // 0x1426bb3f4: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0xab;
    *(uint8_t*)0x7fff001fedda = 0xcc;
    *(uint8_t*)0x7fff001fedd9 = 0x2b;
    *(uint64_t*)0x7fff001fedd8 = v7347;

    // 0x1426bb409: mov r9d, r8d
    *(bytes<0>*)<sym> = t473;

    // 0x1426bb40c: sub r9d, r14d
    *(bytes<0>*)<sym> = t474;

    // 0x1426bb40f: sub r9d, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1426bb412: sub r9d, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x1426bb415: imul r9d, edi
    *(bytes<0>*)<sym> = t477;

    // 0x1426bb426: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1426bb43e: sub r8d, r11d
    *(bytes<0>*)<sym> = t478;

    // 0x1426bb441: sub r8d, r12d
    *(bytes<0>*)<sym> = t479;

    // 0x1426bb444: sub r8d, r10d
    *(bytes<0>*)<sym> = t480;

    // 0x1426bb447: imul r8d, edi
    *(bytes<0>*)<sym> = t481;

    // 0x1426bb44b: or edi, ebx
    *(bytes<0>*)<sym> = t482;

    // 0x1426bb44d: mov dword ptr [rbp - 0x40], edi
    *(uint8_t*)0x7fff001fedf3 = t483;
    *(uint8_t*)0x7fff001fedf2 = t484;
    *(uint8_t*)0x7fff001fedf1 = t485;
    *(uint32_t*)0x7fff001fedf0 = v7515;

    // 0x1426bb46a: movzx eax, al
    *(bytes<0>*)<sym> = t486;
    *(bytes<0>*)<sym> = t487;

    // 0x1426bb46d: and eax, dword ptr [rbp - 0xc0]
    *(bytes<0>*)<sym> = t488;

    // 0x1426bb473: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
    *(uint32_t*)0x7fff001fee20 = v7560;

    // 0x1426bb497: sub ecx, eax
    *(bytes<0>*)<sym> = t492;

    // 0x1426bb49d: add ecx, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1426bb4a3: sub edi, ecx
    *(bytes<0>*)<sym> = t494;

    // 0x1426bb4aa: sub esi, ecx
    *(bytes<0>*)<sym> = t495;

    // 0x1426bb4ac: mov eax, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1426bb4ae: sub eax, ecx
    *(bytes<0>*)<sym> = t497;

    // 0x1426bb4b0: add ecx, edi
    *(bytes<0>*)<sym> = t498;

    // 0x1426bb4b2: sub esi, edi
    *(bytes<0>*)<sym> = t499;

    // 0x1426bb4b4: sub eax, edi
    *(bytes<0>*)<sym> = t500;

    // 0x1426bb4b9: imul esi, edi
    *(bytes<0>*)<sym> = t501;

    // 0x1426bb4bc: add ecx, esi
    *(bytes<0>*)<sym> = t502;

    // 0x1426bb4be: sub eax, esi
    *(bytes<0>*)<sym> = t503;

    // 0x1426bb4c0: imul eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t504;

    // 0x1426bb4c4: add eax, ecx
    *(bytes<0>*)<sym> = t505;

    // 0x1426bb4ca: mov dword ptr [rcx + 0x198], eax
    *(uint8_t*)0x7fff001fefdb = t506;
    *(uint8_t*)0x7fff001fefda = t507;
    *(uint8_t*)0x7fff001fefd9 = t508;
    *(uint8_t*)0x7fff001fefd8 = t509;
    *(uint32_t*)0x7fff001fefd8 = v7714;

    // 0x1426bb4dd: sub eax, esi
    *(bytes<0>*)<sym> = t510;

    // 0x1426bb4e3: add eax, esi
    *(bytes<0>*)<sym> = t511;

    // 0x1426bb4ed: sub ecx, eax
    *(bytes<0>*)<sym> = t512;

    // 0x1426bb4fa: sub ebx, eax
    *(bytes<0>*)<sym> = t513;

    // 0x1426bb4fc: sub ebx, ecx
    *(bytes<0>*)<sym> = t514;

    // 0x1426bb4fe: imul ebx, edi
    *(bytes<0>*)<sym> = t515;

    // 0x1426bb505: sub edx, eax
    *(bytes<0>*)<sym> = t516;

    // 0x1426bb507: add eax, ecx
    *(bytes<0>*)<sym> = t517;

    // 0x1426bb509: sub edx, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x1426bb50b: add eax, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x1426bb50d: sub edx, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x1426bb50f: imul edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t521;

    // 0x1426bb513: add edx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1426bb519: mov dword ptr [rcx + 0x19c], edx
    *(uint8_t*)0x7fff001fefdf = t523;
    *(uint8_t*)0x7fff001fefde = t524;
    *(uint8_t*)0x7fff001fefdd = t525;
    *(uint32_t*)0x7fff001fefdc = v7874;

    // 0x1426bb529: add r9d, eax
    *(bytes<0>*)<sym> = t526;

    // 0x1426bb52c: mov dword ptr [rcx + 0x1a0], r9d
    *(uint8_t*)0x7fff001fefe3 = t527;
    *(uint8_t*)0x7fff001fefe2 = t528;
    *(uint8_t*)0x7fff001fefe1 = t529;
    *(uint8_t*)0x7fff001fefe0 = t530;
    *(uint32_t*)0x7fff001fefe0 = v7910;

    // 0x1426bb53a: add r8d, eax
    *(bytes<0>*)<sym> = t531;

    // 0x1426bb53d: mov dword ptr [rcx + 0x1a4], r8d
    *(uint8_t*)0x7fff001fefe7 = t532;
    *(uint8_t*)0x7fff001fefe6 = t533;
    *(uint8_t*)0x7fff001fefe5 = t534;
    *(uint32_t*)0x7fff001fefe4 = v7936;

    // 0x1426bb553: mov dword ptr [rcx + 0x1a8], eax
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x45;
    *(uint8_t*)0x7fff001fefe9 = 0xd4;
    *(uint8_t*)0x7fff001fefe8 = 0xeb;
    *(uint32_t*)0x7fff001fefe8 = 0x4045d4eb;

    // 0x1426bb55d: mov dword ptr [rcx + 0x1ac], r13d
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint32_t*)0x7fff001fefec = 0x1;

    // 0x1426bb56c: mov dword ptr [rcx + 0x1b0], eax
    *(uint8_t*)0x7fff001feff3 = 0x86;
    *(uint8_t*)0x7fff001feff2 = 0x81;
    *(uint8_t*)0x7fff001feff1 = 0x60;
    *(uint8_t*)0x7fff001feff0 = 0xa5;
    *(uint32_t*)0x7fff001feff0 = 0x868160a5;

    // 0x1403e3b75: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x3b;
    *(uint64_t*)0x7fff001fee38 = 0x1403e3b7a;

    // 0x1403e3b82: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x3b;
    *(uint64_t*)0x7fff001feff8 = 0x1403e3b86;

    // 0x9c0d63e7a4b84751: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t535;
    *(uint8_t*)0x9c0d63e7a4b84751 = t535;

    // 0x9c0d63e7a4b84753: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t536;
    *(uint8_t*)0x9c0d63e7a4b84751 = t536;

    // 0x9c0d63e7a4b84755: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t537;
    *(uint8_t*)0x9c0d63e7a4b84751 = t537;

    // 0x9c0d63e7a4b84757: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t538;
    *(uint8_t*)0x9c0d63e7a4b84751 = t538;

    // 0x9c0d63e7a4b84759: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t539;
    *(uint8_t*)0x9c0d63e7a4b84751 = t539;

    // 0x9c0d63e7a4b8475b: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t540;
    *(uint8_t*)0x9c0d63e7a4b84751 = t540;

    // 0x9c0d63e7a4b8475d: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t541;
    *(uint8_t*)0x9c0d63e7a4b84751 = t541;

    // 0x9c0d63e7a4b8475f: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t542;
    *(uint8_t*)0x9c0d63e7a4b84751 = t542;

    // 0x9c0d63e7a4b84761: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t543;
    *(uint8_t*)0x9c0d63e7a4b84751 = t543;

    // 0x9c0d63e7a4b84763: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t544;
    *(uint8_t*)0x9c0d63e7a4b84751 = t544;

    // 0x9c0d63e7a4b84765: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t545;
    *(uint8_t*)0x9c0d63e7a4b84751 = t545;

    // 0x9c0d63e7a4b84767: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t546;
    *(uint8_t*)0x9c0d63e7a4b84751 = t546;

    // 0x9c0d63e7a4b84769: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t547;
    *(uint8_t*)0x9c0d63e7a4b84751 = t547;

    // 0x9c0d63e7a4b8476b: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t548;
    *(uint8_t*)0x9c0d63e7a4b84751 = t548;

    // 0x9c0d63e7a4b8476d: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t549;
    *(uint8_t*)0x9c0d63e7a4b84751 = t549;

    // 0x9c0d63e7a4b8476f: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t550;
    *(uint8_t*)0x9c0d63e7a4b84751 = t550;

    // 0x9c0d63e7a4b84771: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t551;
    *(uint8_t*)0x9c0d63e7a4b84751 = t551;

    // 0x9c0d63e7a4b84773: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t552;
    *(uint8_t*)0x9c0d63e7a4b84751 = t552;

    // 0x9c0d63e7a4b84775: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t553;
    *(uint8_t*)0x9c0d63e7a4b84751 = t553;

    // 0x9c0d63e7a4b84777: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t554;
    *(uint8_t*)0x9c0d63e7a4b84751 = t554;

    // 0x9c0d63e7a4b84779: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t555;
    *(uint8_t*)0x9c0d63e7a4b84751 = t555;

    // 0x9c0d63e7a4b8477b: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t556;
    *(uint8_t*)0x9c0d63e7a4b84751 = t556;

    // 0x9c0d63e7a4b8477d: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t557;
    *(uint8_t*)0x9c0d63e7a4b84751 = t557;

    // 0x9c0d63e7a4b8477f: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t558;
    *(uint8_t*)0x9c0d63e7a4b84751 = t558;

    // 0x9c0d63e7a4b84781: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t559;
    *(uint8_t*)0x9c0d63e7a4b84751 = t559;

    // 0x9c0d63e7a4b84783: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t560;
    *(uint8_t*)0x9c0d63e7a4b84751 = t560;

    // 0x9c0d63e7a4b84785: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t561;
    *(uint8_t*)0x9c0d63e7a4b84751 = t561;

    // 0x9c0d63e7a4b84787: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t562;
    *(uint8_t*)0x9c0d63e7a4b84751 = t562;

    // 0x9c0d63e7a4b84789: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t563;
    *(uint8_t*)0x9c0d63e7a4b84751 = t563;

    // 0x9c0d63e7a4b8478b: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t564;
    *(uint8_t*)0x9c0d63e7a4b84751 = t564;

    // 0x9c0d63e7a4b8478d: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t565;
    *(uint8_t*)0x9c0d63e7a4b84751 = t565;

    // 0x9c0d63e7a4b8478f: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t566;
    *(uint8_t*)0x9c0d63e7a4b84751 = t566;

    // 0x9c0d63e7a4b84791: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t567;
    *(uint8_t*)0x9c0d63e7a4b84751 = t567;

    // 0x9c0d63e7a4b84793: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t568;
    *(uint8_t*)0x9c0d63e7a4b84751 = t568;

    // 0x9c0d63e7a4b84795: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t569;
    *(uint8_t*)0x9c0d63e7a4b84751 = t569;

    // 0x9c0d63e7a4b84797: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t570;
    *(uint8_t*)0x9c0d63e7a4b84751 = t570;

    // 0x9c0d63e7a4b84799: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t571;
    *(uint8_t*)0x9c0d63e7a4b84751 = t571;

    // 0x9c0d63e7a4b8479b: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t572;
    *(uint8_t*)0x9c0d63e7a4b84751 = t572;

    // 0x9c0d63e7a4b8479d: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t573;
    *(uint8_t*)0x9c0d63e7a4b84751 = t573;

    // 0x9c0d63e7a4b8479f: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t574;
    *(uint8_t*)0x9c0d63e7a4b84751 = t574;

    // 0x9c0d63e7a4b847a1: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t575;
    *(uint8_t*)0x9c0d63e7a4b84751 = t575;

    // 0x9c0d63e7a4b847a3: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t576;
    *(uint8_t*)0x9c0d63e7a4b84751 = t576;

    // 0x9c0d63e7a4b847a5: add byte ptr [rax], al
    *(uint8_t*)0x9c0d63e7a4b84751 = t577;
    *(uint8_t*)0x9c0d63e7a4b84751 = t577;
```
