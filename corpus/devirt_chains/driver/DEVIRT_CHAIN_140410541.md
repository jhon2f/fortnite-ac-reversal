# Devirtualized pseudocode — chain driver_140410541

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140410541` |
| seed | `0xf41cd1dc45f27f71` |
| insns_emulated | `3968` |
| expected_insns | `1255` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x5783b68a52ff226c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1214 |
| raw mem_writes | 6525 |
| stmts after lifting | 2583 |
| constant-only writes before fold | 1412 |
| constant-only writes after fold  | 1412 |
| byte-stores coalesced | 126 |
| stmts killed by DCE | 822 |
| CSE duplicate RHS avoided | 54 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x5783b68a52ff0df4
   rcx = 0x38f1f5e3810ddcd2
   rdx = 0x249249bb50355043
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x5783b68a52ff226e
```

## CSE common sub-expressions

```
    t1 = (v4812 - v4814)
    t2 = (v4828 - v4814)
    t3 = (v4830 - v4824)
    t4 = (v4846 + v4838)
    t5 = (v4824 + v4814)
    t6 = (v5597 ^ v5593)
    t7 = (v5599 * v5593)
    t8 = (v5610 >> 0x3c)
    t9 = (v5619 >> 0x20)
   t10 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
   t11 = (v5628 ^ v5606)
   t12 = (v5644 ^ v5642)
   t13 = (v5646 * v5642)
   t14 = (v5657 >> 0x3c)
   t15 = (v5666 >> 0x20)
   t16 = (v5668 >> (zext<64>(extract<7:0>(v5659)) & 0x3f))
   t17 = (v5635 * v5593)
   t18 = (v5675 ^ v5653)
   t19 = (v5686 * v5642)
   t20 = (v5682 ^ v5693)
   t21 = (v5706 ^ v5704)
   t22 = (v5708 * v5704)
   t23 = (v5719 >> 0x3c)
   t24 = (v5728 >> 0x20)
   t25 = (v5730 >> (zext<64>(extract<7:0>(v5721)) & 0x3f))
   t26 = (v5744 ^ v5697)
   t27 = (v5737 ^ v5715)
   t28 = (v5766 * v5704)
   t29 = (v5773 ^ v5693)
   t30 = (v5784 ^ v5777)
   t31 = (v5808 ^ v5806)
   t32 = (v5810 * v5806)
   t33 = (v5821 >> 0x3c)
   t34 = (v5830 >> 0x20)
   t35 = (v5832 >> (zext<64>(extract<7:0>(v5823)) & 0x3f))
   t36 = (v5839 ^ v5817)
   t37 = (v5846 * v5806)
   t38 = (v5853 ^ v5693)
   t39 = (v5864 ^ v5857)
   t40 = (v5924 | v5753)
   t41 = (v5926 | v5873)
   t42 = concat(0x0, ((v5938 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v5944)
   t44 = (v5954 ^ v5952)
   t45 = (v5956 * v5952)
   t46 = (v5967 >> 0x3c)
   t47 = (v5976 >> 0x20)
   t48 = (v5978 >> (zext<64>(extract<7:0>(v5969)) & 0x3f))
   t49 = (v5985 ^ v5963)
   t50 = (v5992 * v5952)
   t51 = (v5999 ^ v5693)
   t52 = (v6003 - v6010)
   t53 = (v6026 + v6018)
   t54 = (v6028 * v5945)
   t55 = (v6055 ^ v6051)
   t56 = (v6057 * v6051)
   t57 = (v6068 >> 0x3c)
   t58 = (v6077 >> 0x20)
   t59 = (v6079 >> (zext<64>(extract<7:0>(v6070)) & 0x3f))
   t60 = (v6036 + v6010)
   t61 = (v6086 ^ v6064)
   t62 = (v6101 * v6051)
   t63 = (v6114 ^ v6112)
   t64 = (v6118 * v6112)
   t65 = (v6129 >> 0x3c)
   t66 = (v6138 >> 0x20)
   t67 = (v6140 >> (zext<64>(extract<7:0>(v6131)) & 0x3f))
   t68 = (v6147 ^ v6125)
   t69 = (v6154 * v6112)
   t70 = (v6161 ^ v6108)
   t71 = (v6172 ^ v6165)
   t72 = (v6053 ^ v6181)
   t73 = (v6183 * v6181)
   t74 = (v6194 >> 0x3c)
   t75 = (v6203 >> 0x20)
   t76 = (v6205 >> (zext<64>(extract<7:0>(v6196)) & 0x3f))
   t77 = (v6212 ^ v6190)
   t78 = (v6219 * v6181)
   t79 = (v6226 ^ v6108)
   t80 = (v6239 ^ v6237)
   t81 = (v6243 * v6237)
   t82 = (v6254 >> 0x3c)
   t83 = (v6263 >> 0x20)
   t84 = (v6265 >> (zext<64>(extract<7:0>(v6256)) & 0x3f))
   t85 = (v6279 ^ v6230)
   t86 = (v6281 | v6174)
   t87 = (v6272 ^ v6250)
   t88 = (v6295 * v6237)
   t89 = (v6302 ^ v6108)
   t90 = (v6313 ^ v6306)
   t91 = (v6331 - v6093)
   t92 = (v6315 | v6288)
   t93 = concat(0x0, ((v6370 == 1) ? 0x1 : 0x0))
   t94 = (v6378 ^ v6376)
   t95 = (v6380 * v6376)
   t96 = (v6391 >> 0x3c)
   t97 = (v6400 >> 0x20)
   t98 = (v6402 >> (zext<64>(extract<7:0>(v6393)) & 0x3f))
   t99 = (v6409 ^ v6387)
  t100 = (v6436 * v6376)
  t101 = (v6443 ^ v6108)
  t102 = (v6465 - v6093)
  t103 = (v6485 ^ v6483)
  t104 = (v6487 * v6483)
  t105 = (v6498 >> 0x3c)
  t106 = (v6507 >> 0x20)
  t107 = (v6509 >> (zext<64>(extract<7:0>(v6500)) & 0x3f))
  t108 = (v6523 + v6475)
  t109 = (v6516 ^ v6494)
  t110 = (v6533 * v6483)
  t111 = (v6546 ^ v6544)
  t112 = (v6548 * v6544)
  t113 = (v6559 >> 0x3c)
  t114 = (v6568 >> 0x20)
  t115 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
  t116 = (v6577 ^ v6555)
  t117 = (v6584 * v6544)
  t118 = (v6591 ^ v6540)
  t119 = (v6602 ^ v6595)
  t120 = (v6613 ^ v6611)
  t121 = (v6615 * v6611)
  t122 = (v6626 >> 0x3c)
  t123 = (v6635 >> 0x20)
  t124 = (v6637 >> (zext<64>(extract<7:0>(v6628)) & 0x3f))
  t125 = (v6644 ^ v6622)
  t126 = (v6651 * v6611)
  t127 = (v6658 ^ v6540)
  t128 = (v6669 ^ v6662)
  t129 = (v6680 ^ v6678)
  t130 = (v6682 * v6678)
  t131 = (v6693 >> 0x3c)
  t132 = (v6689 >> 0x20)
  t133 = (v6704 >> (zext<64>(extract<7:0>(v6697)) & 0x3f))
  t134 = (v6671 | v6604)
  t135 = (v6711 ^ v6695)
  t136 = (v6725 * v6678)
  t137 = (v6732 ^ v6540)
  t138 = (v6743 ^ v6736)
  t139 = (v6777 - v6769)
  t140 = (v6745 | v6718)
  t141 = concat(0x0, ((v6809 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6815)
  t143 = (v6894 - v6093)
  t144 = (v6933 + v6925)
  t145 = (v6769 + v3018)
  t146 = (v6951 + v6963)
  t147 = (v7090 - v7082)
  t148 = (v7092 + v7111)
  t149 = (v5945 | v5892)
  t150 = (v7518 + v7092)
  t151 = (v7574 * v7598)
  t152 = (v7528 - v7600)
  t153 = (v7582 - v7600)
  t154 = (v7590 + v7600)
  t155 = (v7677 + v7669)
  t156 = (v7712 - v7714)
  t157 = (v7761 - v7714)
  t158 = (v7779 * v7598)
  t159 = (v7716 - v7791)
  t160 = (v7807 - v7771)
  t161 = (v7771 + v7787)
  t162 = (v7809 - v7787)
  t163 = (v7883 | v7885)
  t164 = (v7555 + v7885)
  t165 = (v7894 - v7887)
  t166 = (v7906 & v7908)
  t167 = (v7896 & v7908)
  t168 = (v7885 >> 0x26)
  t169 = zext<?>(v7940)
  t170 = zext<?>(v7956)
  t171 = (v7898 & v7908)
  t172 = zext<?>(v7980)
  t173 = (v7981 << 0x26)
  t174 = (v7965 - v7996)
  t175 = (v7998 + v7989)
  t176 = (v8165 - v7743)
  t177 = (v8167 - v7734)
  t178 = (v8185 + v8183)
  t179 = (v8195 | v5786)
  t180 = (v8197 | v5746)
  t181 = concat(0x7fff001ff0, ((v8224 == 0) ? 0x1 : 0x0))
  t182 = concat(0x7fff001ff0, (((v8224 == 0) ? 0x1 : 0x0) & 0xc0))
  t183 = zext<?>(v8243)
  t184 = (v8246 * v8187)
  t185 = (v8259 - v8253)
  t186 = (v8275 + v8267)
  t187 = (v8253 + v7753)
  t188 = (v8325 - v8307)
  t189 = (v8327 + v8346)
  t190 = zext<?>(v8356)
  t191 = zext<?>(v8361)
  t192 = zext<?>(v8371)
  t193 = zext<?>(v8374)
  t194 = zext<?>(v8382)
  t195 = zext<?>(v8391)
  t196 = zext<?>(v8400)
  t197 = zext<?>(v8408)
  t198 = zext<?>(v8417)
  t199 = zext<?>(v8420)
  t200 = zext<?>(v8429)
  t201 = (v8437 >> 0x1a)
  t202 = zext<?>(v8446)
  t203 = zext<?>(v8449)
  t204 = (v8464 >> 0x19)
  t205 = zext<?>(v8473)
  t206 = concat(0x0, (((~(v8490) & ~(v8494)) == 1) ? 0x1 : 0x0))
  t207 = zext<?>(v8506)
  t208 = zext<?>(v8517)
  t209 = zext<?>(v8526)
  t210 = (v8527 << 0x1a)
  t211 = (v8430 | v8537)
  t212 = zext<?>(v8551)
  t213 = zext<?>(v8559)
  t214 = (v8567 >> 0x34)
  t215 = (v8354 >> 0x33)
  t216 = zext<?>(v8583)
  t217 = concat(0x0, (((~(v8600) & ~(v8604)) == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v8625)
  t219 = zext<?>(v8633)
  t220 = concat(0x0, ((v8654 == 1) ? 0x1 : 0x0))
  t221 = zext<?>(v8658)
  t222 = zext<?>(v8666)
  t223 = zext<?>(v8674)
  t224 = concat(extract<63:16>(v8569), (extract<15:0>(v8569) + zext<?>(v8684)))
  t225 = zext<?>(v8774)
  t226 = (v8544 & v8783)
  t227 = zext<?>(v8792)
  t228 = (v8793 << 0x34)
  t229 = (v8785 + v8801)
  t230 = (v8808 + v8828)
  t231 = (v8836 * v7119)
  t232 = (v8816 + v8327)
  t233 = (v8848 - v8844)
  t234 = (v8868 - v8844)
  t235 = (v8876 + v8844)
  t236 = (v8916 + v8908)
  t237 = (v9017 + v6447)
  t238 = (v9110 * v5945)
  t239 = (v9100 - v9112)
  t240 = (v9124 + v9116)
  t241 = (v9146 + v9138)
  t242 = (v9148 + 0x3033b)
  t243 = (v9168 + v9108)
  t244 = (v9196 + v9112)
  t245 = (v9236 + v9228)
  t246 = (v9238 + v8692)
  t247 = (v9422 * v9420)
  t248 = (v9428 >> 0x20)
  t249 = (v9437 >> 0x3c)
  t250 = (v9430 >> (zext<64>(extract<7:0>(v9439)) & 0x3f))
  t251 = (v9446 ^ v9424)
  t252 = (v9453 * v9420)
  t253 = (v9460 ^ v9336)
  t254 = (v9484 * v9464)
  t255 = (v9490 ^ v9336)
  t256 = (v9492 ^ v9486)
  t257 = (v9464 * v9418)
  t258 = (v9510 - v9506)
  t259 = extract<63:56>(v2048)
  t260 = extract<55:48>(v2048)
  t261 = extract<47:40>(v2048)
  t262 = extract<39:32>(v2048)
  t263 = extract<31:24>(v2048)
  t264 = extract<23:16>(v2048)
  t265 = extract<15:8>(v2048)
  t266 = extract<63:56>(v2050)
  t267 = extract<55:48>(v2050)
  t268 = extract<47:40>(v2050)
  t269 = extract<39:32>(v2050)
  t270 = extract<31:24>(v2050)
  t271 = extract<23:16>(v2050)
  t272 = extract<15:8>(v2050)
  t273 = extract<63:56>(v2054)
  t274 = extract<55:48>(v2054)
  t275 = extract<47:40>(v2054)
  t276 = extract<39:32>(v2054)
  t277 = extract<31:24>(v2054)
  t278 = extract<23:16>(v2054)
  t279 = extract<15:8>(v2054)
  t280 = extract<63:56>(v2058)
  t281 = extract<55:48>(v2058)
  t282 = extract<47:40>(v2058)
  t283 = extract<39:32>(v2058)
  t284 = extract<31:24>(v2058)
  t285 = extract<23:16>(v2058)
  t286 = extract<15:8>(v2058)
  t287 = extract<63:56>(v2056)
  t288 = extract<55:48>(v2056)
  t289 = extract<47:40>(v2056)
  t290 = extract<39:32>(v2056)
  t291 = extract<31:24>(v2056)
  t292 = extract<23:16>(v2056)
  t293 = extract<15:8>(v2056)
  t294 = extract<63:56>(v2051)
  t295 = extract<55:48>(v2051)
  t296 = extract<47:40>(v2051)
  t297 = extract<39:32>(v2051)
  t298 = extract<31:24>(v2051)
  t299 = extract<23:16>(v2051)
  t300 = extract<15:8>(v2051)
  t301 = extract<63:56>(v2053)
  t302 = extract<55:48>(v2053)
  t303 = extract<47:40>(v2053)
  t304 = extract<39:32>(v2053)
  t305 = extract<31:24>(v2053)
  t306 = extract<23:16>(v2053)
  t307 = extract<15:8>(v2053)
  t308 = extract<63:56>(v2055)
  t309 = extract<55:48>(v2055)
  t310 = extract<47:40>(v2055)
  t311 = extract<39:32>(v2055)
  t312 = extract<31:24>(v2055)
  t313 = extract<23:16>(v2055)
  t314 = extract<15:8>(v2055)
  t315 = extract<63:56>(v2057)
  t316 = extract<55:48>(v2057)
  t317 = extract<47:40>(v2057)
  t318 = extract<39:32>(v2057)
  t319 = extract<31:24>(v2057)
  t320 = extract<23:16>(v2057)
  t321 = extract<15:8>(v2057)
  t322 = extract<63:56>(v2403)
  t323 = extract<55:48>(v2403)
  t324 = extract<47:40>(v2403)
  t325 = extract<39:32>(v2403)
  t326 = extract<31:24>(v2403)
  t327 = extract<23:16>(v2403)
  t328 = extract<15:8>(v2403)
  t329 = extract<63:56>(v2059)
  t330 = extract<55:48>(v2059)
  t331 = extract<47:40>(v2059)
  t332 = extract<39:32>(v2059)
  t333 = extract<31:24>(v2059)
  t334 = extract<23:16>(v2059)
  t335 = extract<15:8>(v2059)
  t336 = extract<63:56>(v2049)
  t337 = extract<55:48>(v2049)
  t338 = extract<47:40>(v2049)
  t339 = extract<39:32>(v2049)
  t340 = extract<31:24>(v2049)
  t341 = extract<23:16>(v2049)
  t342 = extract<15:8>(v2049)
  t343 = extract<63:56>(v3031)
  t344 = extract<55:48>(v3031)
  t345 = extract<47:40>(v3031)
  t346 = extract<39:32>(v3031)
  t347 = extract<31:24>(v3031)
  t348 = extract<23:16>(v3031)
  t349 = extract<15:8>(v3031)
  t350 = extract<63:56>(v3044)
  t351 = extract<55:48>(v3044)
  t352 = extract<47:40>(v3044)
  t353 = extract<39:32>(v3044)
  t354 = extract<31:24>(v3044)
  t355 = extract<23:16>(v3044)
  t356 = extract<15:8>(v3044)
  t357 = extract<63:56>(v3070)
  t358 = extract<55:48>(v3070)
  t359 = extract<47:40>(v3070)
  t360 = extract<39:32>(v3070)
  t361 = extract<31:24>(v3070)
  t362 = extract<23:16>(v3070)
  t363 = extract<15:8>(v3070)
  t364 = extract<63:56>(v3083)
  t365 = extract<55:48>(v3083)
  t366 = extract<47:40>(v3083)
  t367 = extract<39:32>(v3083)
  t368 = extract<31:24>(v3083)
  t369 = extract<23:16>(v3083)
  t370 = extract<15:8>(v3083)
  t371 = extract<63:56>(v3109)
  t372 = extract<55:48>(v3109)
  t373 = extract<47:40>(v3109)
  t374 = extract<39:32>(v3109)
  t375 = extract<31:24>(v3109)
  t376 = extract<23:16>(v3109)
  t377 = extract<15:8>(v3109)
  t378 = extract<63:56>(v3122)
  t379 = extract<55:48>(v3122)
  t380 = extract<47:40>(v3122)
  t381 = extract<39:32>(v3122)
  t382 = extract<31:24>(v3122)
  t383 = extract<23:16>(v3122)
  t384 = extract<15:8>(v3122)
  t385 = extract<63:56>(v3135)
  t386 = extract<55:48>(v3135)
  t387 = extract<47:40>(v3135)
  t388 = extract<39:32>(v3135)
  t389 = extract<31:24>(v3135)
  t390 = extract<23:16>(v3135)
  t391 = extract<15:8>(v3135)
  t392 = extract<63:56>(v3148)
  t393 = extract<55:48>(v3148)
  t394 = extract<47:40>(v3148)
  t395 = extract<39:32>(v3148)
  t396 = extract<31:24>(v3148)
  t397 = extract<23:16>(v3148)
  t398 = extract<15:8>(v3148)
  t399 = extract<63:56>(v3161)
  t400 = extract<55:48>(v3161)
  t401 = extract<47:40>(v3161)
  t402 = extract<39:32>(v3161)
  t403 = extract<31:24>(v3161)
  t404 = extract<23:16>(v3161)
  t405 = extract<15:8>(v3161)
  t406 = extract<63:56>(v3174)
  t407 = extract<55:48>(v3174)
  t408 = extract<47:40>(v3174)
  t409 = extract<39:32>(v3174)
  t410 = extract<31:24>(v3174)
  t411 = extract<23:16>(v3174)
  t412 = extract<15:8>(v3174)
  t413 = extract<63:56>(v5746)
  t414 = extract<55:48>(v5746)
  t415 = extract<47:40>(v5746)
  t416 = extract<39:32>(v5746)
  t417 = extract<31:24>(v5746)
  t418 = extract<23:16>(v5746)
  t419 = extract<15:8>(v5746)
  t420 = extract<63:56>(v5786)
  t421 = extract<55:48>(v5786)
  t422 = extract<47:40>(v5786)
  t423 = extract<39:32>(v5786)
  t424 = extract<31:24>(v5786)
  t425 = extract<23:16>(v5786)
  t426 = extract<15:8>(v5786)
  t427 = extract<63:56>(v5866)
  t428 = extract<55:48>(v5866)
  t429 = extract<47:40>(v5866)
  t430 = extract<39:32>(v5866)
  t431 = extract<31:24>(v5866)
  t432 = extract<23:16>(v5866)
  t433 = extract<15:8>(v5866)
  t434 = (extract<31:0>(v5942) & 0x1)
  t435 = extract<63:56>(v5945)
  t436 = extract<55:48>(v5945)
  t437 = extract<47:40>(v5945)
  t438 = extract<39:32>(v5945)
  t439 = extract<31:24>(v5944)
  t440 = extract<23:16>(v5944)
  t441 = extract<15:8>(v5944)
  t442 = extract<63:56>(v6447)
  t443 = extract<55:48>(v6447)
  t444 = extract<47:40>(v6447)
  t445 = extract<39:32>(v6447)
  t446 = extract<31:24>(v6447)
  t447 = extract<23:16>(v6447)
  t448 = extract<15:8>(v6447)
  t449 = (extract<31:0>(v6813) | 0x1)
  t450 = extract<63:56>(v6973)
  t451 = extract<55:48>(v6973)
  t452 = extract<47:40>(v6973)
  t453 = extract<39:32>(v6973)
  t454 = extract<31:24>(v6973)
  t455 = extract<23:16>(v6973)
  t456 = extract<15:8>(v6973)
  t457 = extract<63:56>(v7092)
  t458 = extract<55:48>(v7092)
  t459 = extract<47:40>(v7092)
  t460 = extract<39:32>(v7092)
  t461 = extract<31:24>(v7092)
  t462 = extract<23:16>(v7092)
  t463 = extract<15:8>(v7092)
  t464 = extract<63:56>(v7119)
  t465 = extract<55:48>(v7119)
  t466 = extract<47:40>(v7119)
  t467 = extract<39:32>(v7119)
  t468 = extract<31:24>(v7119)
  t469 = extract<23:16>(v7119)
  t470 = extract<15:8>(v7119)
  t471 = extract<63:56>(v7693)
  t472 = extract<55:48>(v7693)
  t473 = extract<47:40>(v7693)
  t474 = extract<39:32>(v7693)
  t475 = extract<31:24>(v7693)
  t476 = extract<23:16>(v7693)
  t477 = extract<15:8>(v7693)
  t478 = extract<63:56>(v7864)
  t479 = extract<55:48>(v7864)
  t480 = extract<47:40>(v7864)
  t481 = extract<39:32>(v7864)
  t482 = extract<31:24>(v7864)
  t483 = extract<23:16>(v7864)
  t484 = extract<15:8>(v7864)
  t485 = (0x180 | extract<31:0>(v7924))
  t486 = (v7917 - v7910)
  t487 = ((0x180 + extract<31:0>(v7924)) + zext<?>(v7950))
  t488 = (v7917 - v7965)
  t489 = (v7956 - (v7940 + zext<?>(v7974)))
  t490 = (((v8224 == 0) ? 0x1 : 0x0) & 0xc0)
  t491 = zext<?>(v8242)
  t492 = extract<63:56>(v8327)
  t493 = extract<55:48>(v8327)
  t494 = extract<47:40>(v8327)
  t495 = extract<39:32>(v8327)
  t496 = extract<31:24>(v8327)
  t497 = extract<23:16>(v8327)
  t498 = extract<15:8>(v8327)
  t499 = extract<31:0>(v8354)
  t500 = (v8356 & 0x3ffffff)
  t501 = (v8371 & 0x355043)
  t502 = (v8374 + v8374)
  t503 = (0x355043 + extract<31:0>(v8354))
  t504 = (v8391 & 0x3ffffff)
  t505 = -(v8382)
  t506 = extract<31:0>((v8354 + v8409))
  t507 = (v8417 + 0x355043)
  t508 = (v8420 & 0x3ffffff)
  t509 = extract<31:0>(v8439)
  t510 = (v8446 & 0x3ffffff)
  t511 = extract<31:24>(v8449)
  t512 = extract<23:16>(v8449)
  t513 = extract<15:8>(v8449)
  t514 = (extract<31:0>(v8466) & 0x124dda8)
  t515 = (v8429 - v8400)
  t516 = (v8400 - v8361)
  t517 = ((extract<31:0>(v8439) + 0x926ed4) + zext<?>(v8500))
  t518 = (v8506 - v8473)
  t519 = (v8517 - extract<31:0>(v8496))
  t520 = (v8526 & 0x3ffffff)
  t521 = (v8506 & 0x3ffffff)
  t522 = (extract<31:0>(v8576) & 0x492)
  t523 = (v8551 - v8559)
  t524 = (v8473 | extract<31:0>(v8496))
  t525 = -(v8625)
  t526 = (v8633 & 0x3ffffff)
  t527 = (extract<31:0>(v8656) & extract<31:0>(v8496))
  t528 = (v8658 | extract<31:0>(v8606))
  t529 = (v8666 | v8583)
  t530 = (v8559 - v8449)
  t531 = extract<63:56>(v8692)
  t532 = extract<55:48>(v8692)
  t533 = extract<47:40>(v8692)
  t534 = extract<39:32>(v8692)
  t535 = extract<31:24>(v8692)
  t536 = extract<23:16>(v8692)
  t537 = extract<15:8>(v8692)
  t538 = extract<63:56>(v8705)
  t539 = extract<55:48>(v8705)
  t540 = extract<47:40>(v8705)
  t541 = extract<39:32>(v8705)
  t542 = extract<31:24>(v8705)
  t543 = extract<23:16>(v8705)
  t544 = extract<15:8>(v8705)
  t545 = extract<63:56>(v8718)
  t546 = extract<55:48>(v8718)
  t547 = extract<47:40>(v8718)
  t548 = extract<39:32>(v8718)
  t549 = extract<31:24>(v8718)
  t550 = extract<23:16>(v8718)
  t551 = extract<15:8>(v8718)
  t552 = extract<63:56>(v8018)
  t553 = extract<55:48>(v8018)
  t554 = extract<47:40>(v8018)
  t555 = extract<39:32>(v8018)
  t556 = extract<31:24>(v8018)
  t557 = extract<23:16>(v8018)
  t558 = extract<15:8>(v8018)
  t559 = extract<63:56>(v8297)
  t560 = extract<55:48>(v8297)
  t561 = extract<47:40>(v8297)
  t562 = extract<39:32>(v8297)
  t563 = extract<31:24>(v8297)
  t564 = extract<23:16>(v8297)
  t565 = extract<15:8>(v8297)
  t566 = (extract<31:0>(v8766) - v8674)
  t567 = (v8774 + 0x249)
  t568 = extract<63:56>(v8932)
  t569 = extract<55:48>(v8932)
  t570 = extract<47:40>(v8932)
  t571 = extract<39:32>(v8932)
  t572 = extract<31:24>(v8932)
  t573 = extract<23:16>(v8932)
  t574 = extract<15:8>(v8932)
  t575 = extract<63:56>(v9292)
  t576 = extract<55:48>(v9292)
  t577 = extract<47:40>(v9292)
  t578 = extract<39:32>(v9292)
  t579 = extract<31:24>(v9292)
  t580 = extract<23:16>(v9292)
  t581 = extract<15:8>(v9292)
  t582 = extract<63:56>(v9300)
  t583 = extract<55:48>(v9300)
  t584 = extract<47:40>(v9300)
  t585 = extract<39:32>(v9300)
  t586 = extract<31:24>(v9300)
  t587 = extract<23:16>(v9300)
  t588 = extract<15:8>(v9300)
  t589 = extract<63:56>(v9332)
  t590 = extract<55:48>(v9332)
  t591 = extract<47:40>(v9332)
  t592 = extract<39:32>(v9332)
  t593 = extract<31:24>(v9332)
  t594 = extract<23:16>(v9332)
  t595 = extract<15:8>(v9332)
  t596 = extract<63:56>(v9330)
  t597 = extract<55:48>(v9330)
  t598 = extract<47:40>(v9330)
  t599 = extract<39:32>(v9330)
  t600 = extract<31:24>(v9330)
  t601 = extract<23:16>(v9330)
  t602 = extract<15:8>(v9330)
  t603 = extract<63:56>(v9416)
  t604 = extract<55:48>(v9416)
  t605 = extract<47:40>(v9416)
  t606 = extract<39:32>(v9416)
  t607 = extract<31:24>(v9416)
  t608 = extract<23:16>(v9416)
  t609 = extract<15:8>(v9416)
  t610 = extract<7:0>(v9512)
  t611 = (0x2 * extract<7:0>(v9512))
  t612 = (0x3 * extract<7:0>(v9512))
  t613 = (0x4 * extract<7:0>(v9512))
  t614 = (0x5 * extract<7:0>(v9512))
  t615 = (0x6 * extract<7:0>(v9512))
  t616 = (0x7 * extract<7:0>(v9512))
  t617 = (0x8 * extract<7:0>(v9512))
  t618 = (0x9 * extract<7:0>(v9512))
  t619 = (0xa * extract<7:0>(v9512))
  t620 = (0xb * extract<7:0>(v9512))
  t621 = (0xc * extract<7:0>(v9512))
  t622 = (0xd * extract<7:0>(v9512))
  t623 = (0xe * extract<7:0>(v9512))
  t624 = (0xf * extract<7:0>(v9512))
  t625 = (0x10 * extract<7:0>(v9512))
  t626 = (0x11 * extract<7:0>(v9512))
  t627 = (0x12 * extract<7:0>(v9512))
  t628 = (0x13 * extract<7:0>(v9512))
  t629 = (0x14 * extract<7:0>(v9512))
  t630 = (0x15 * extract<7:0>(v9512))
  t631 = (0x16 * extract<7:0>(v9512))
  t632 = (0x17 * extract<7:0>(v9512))
  t633 = (0x18 * extract<7:0>(v9512))
  t634 = (0x19 * extract<7:0>(v9512))
  t635 = (0x1a * extract<7:0>(v9512))
  t636 = (0x1b * extract<7:0>(v9512))
  t637 = (0x1c * extract<7:0>(v9512))
  t638 = (0x1d * extract<7:0>(v9512))
  t639 = (0x1e * extract<7:0>(v9512))
  t640 = (0x1f * extract<7:0>(v9512))
  t641 = (0x20 * extract<7:0>(v9512))
  t642 = (0x21 * extract<7:0>(v9512))
  t643 = (0x22 * extract<7:0>(v9512))
  t644 = (0x23 * extract<7:0>(v9512))
  t645 = (0x24 * extract<7:0>(v9512))
  t646 = (0x25 * extract<7:0>(v9512))
  t647 = (0x26 * extract<7:0>(v9512))
  t648 = (0x27 * extract<7:0>(v9512))
  t649 = (0x28 * extract<7:0>(v9512))
  t650 = (0x29 * extract<7:0>(v9512))
  t651 = (0x2a * extract<7:0>(v9512))
  t652 = (0x2b * extract<7:0>(v9512))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1400ada9b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ad8c26: mov rbp, rsp
    rbp = v2770;

    // 0x141ad8c30: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v2315;

    // 0x141ad8c3c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141ad8c48: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x141ad8c62: mov rdi, rdx
    rdi = v2837;

    // 0x141ad8c77: mov rcx, r11
    rcx = v2843;

    // 0x141ad8c9a: or rcx, rax
    rcx = v2871;

    // 0x141ad8ce1: mov rax, rcx
    rax = v2901;

    // 0x141ad8ceb: mov r13, rdi
    r13 = v2839;

    // 0x141ad8cf2: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141ad8cfd: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x141ad8d06: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141ad8d1b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141ad8d24: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141ad8d33: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141ad8d42: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141ad8d51: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141ad8d60: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x141ad8d6c: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141ad8d7b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141ad8d8a: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x141ad8da8: mov rdx, rcx
    rdx = v3187;

    // 0x141ad8dab: mov r10, rcx
    r10 = v3187;

    // 0x141ad8dae: xor rdx, rax
    rdx = v3189;

    // 0x141ad8db5: mov rcx, rdx
    rcx = v3202;

    // 0x141ad8dbc: mov rsi, rdx
    rsi = v3202;

    // 0x141ad8dd3: mov r8, r10
    r8 = v3193;

    // 0x141ad8dd6: xor r8, rdi
    r8 = v3238;

    // 0x141ad8ddd: mov rcx, r8
    rcx = v3249;

    // 0x141ad8de4: mov rdx, r8
    rdx = v3249;

    // 0x141ad8dfc: mov rbx, rsi
    rbx = v3278;

    // 0x141ad8e09: mov rsi, r10
    rsi = v3193;

    // 0x141ad8e0c: mov rdi, r10
    rdi = v3193;

    // 0x141ad8e0f: xor rdi, rax
    rdi = v3302;

    // 0x141ad8e16: mov rcx, rdi
    rcx = v3315;

    // 0x141ad8e1d: mov r8, rdi
    r8 = v3315;

    // 0x141ad8e59: mov r14, rax
    r14 = v3393;

    // 0x141ad8e62: or rdx, rcx
    rdx = v3346;

    // 0x141ad8e72: mov rdi, r10
    rdi = v3193;

    // 0x141ad8e75: xor rdi, rdx
    rdi = v3430;

    // 0x141ad8e7c: mov rcx, rdi
    rcx = v3441;

    // 0x141ad8e83: mov r8, rdi
    r8 = v3441;

    // 0x141ad8ea9: mov r10, rdx
    r10 = v3505;

    // 0x141ad8eba: mov r8, rsi
    r8 = v3304;

    // 0x141ad8ebd: xor r8, rdi
    r8 = v3509;

    // 0x141ad8ec4: mov rcx, r8
    rcx = v3531;

    // 0x141ad8ecb: mov rdx, r8
    rdx = v3531;

    // 0x141ad8eed: mov rdi, rsi
    rdi = v3304;

    // 0x141ad8ef0: xor rdi, rax
    rdi = v3589;

    // 0x141ad8ef7: mov rcx, rdi
    rcx = v3600;

    // 0x141ad8efe: mov r8, rdi
    r8 = v3600;

    // 0x141ad8f1f: imul r9, r10
    r9 = v2981;

    // 0x141ad8f35: mov r13, r15
    r13 = v3683;

    // 0x141ad8f3c: mov rdx, qword ptr [rbp - 8]
    rdx = v3057;

    // 0x141ad8f40: mov rcx, rdx
    rcx = v3703;

    // 0x141ad8f50: mov rdi, rdx
    rdi = v3703;

    // 0x141ad8f59: mov r8, r11
    r8 = v2843;

    // 0x141ad8f5f: mov r10, rdx
    r10 = v3703;

    // 0x141ad8f62: mov r9, r8
    r9 = v3735;

    // 0x141ad8f78: mov r15, r8
    r15 = v3764;

    // 0x141ad8f85: mov rdx, rax
    rdx = v3707;

    // 0x141ad8f9c: mov r13, r10
    r13 = v3743;

    // 0x141ad8f9f: mov r12, r10
    r12 = v3743;

    // 0x141ad8fa6: sub r13, r11
    r13 = v3823;

    // 0x141ad8faf: mov rax, r13
    rax = v3834;

    // 0x141ad8fb5: mov r10, rdx
    r10 = v3792;

    // 0x141ad8fdb: mov r11, qword ptr [rbp - 0x38]
    r11 = v2851;

    // 0x141ad8fe7: mov rax, r13
    rax = v3902;

    // 0x141ad9019: mov rcx, r11
    rcx = v3925;

    // 0x141ad904d: mov r9, rdx
    r9 = v4119;

    // 0x141ad9057: mov rcx, r9
    rcx = v4153;

    // 0x141ad905e: mov rax, r9
    rax = v4153;

    // 0x141ad9082: mov r9, rdx
    r9 = v4119;

    // 0x141ad908c: mov rcx, r9
    rcx = v4220;

    // 0x141ad9093: mov rdi, r9
    rdi = v4220;

    // 0x141ad90b1: mov r10, rdx
    r10 = v4119;

    // 0x141ad90bb: mov rcx, r10
    rcx = v4278;

    // 0x141ad90c2: mov rsi, r10
    rsi = v4278;

    // 0x141ad90f4: mov rcx, rdx
    rcx = v4343;

    // 0x141ad90fb: mov r9, rdx
    r9 = v4343;

    // 0x141ad9144: mov rdx, rax
    rdx = v4447;

    // 0x141ad914e: mov rax, qword ptr [rbp - 0x78]
    rax = v3683;

    // 0x141ad9161: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3668;

    // 0x141ad9174: mov r15, qword ptr [rbp - 0x60]
    r15 = v2818;

    // 0x141ad917b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2952;

    // 0x141ad918f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3560;

    // 0x141ad9193: imul rax, r12
    rax = v4516;

    // 0x141ad9197: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3393;

    // 0x141ad919e: mov r14, qword ptr [rbp - 0x18]
    r14 = v2839;

    // 0x141ad9201: imul rcx, r12
    rcx = v4658;

    // 0x141ad920c: mov rax, qword ptr [rbp - 8]
    rax = v3057;

    // 0x141ad9221: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3096;

    // 0x141ad9228: mov rdx, r8
    rdx = v4704;

    // 0x141ad9245: imul rcx, r12
    rcx = v4728;

    // 0x141ad9290: mov rsi, r13
    rsi = v4484;

    // 0x141ad9293: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3148;

    // 0x141ad929a: sub rsi, r9
    rsi = t1;

    // 0x141ad929d: imul rsi, rax
    rsi = v4816;

    // 0x141ad92a1: mov rdi, r10
    rdi = v4708;

    // 0x141ad92a4: sub rdi, r9
    rdi = t2;

    // 0x141ad92a7: sub rdi, rsi
    rdi = t3;

    // 0x141ad92aa: imul rdx, r12
    rdx = v4804;

    // 0x141ad92ae: add rdx, rdi
    rdx = t4;

    // 0x141ad92b1: mov rcx, qword ptr [rcx + r13]
    rcx = v4682;

    // 0x141ad92bc: add rsi, r9
    rsi = t5;

    // 0x141ad92c3: mov r11, qword ptr [rdx + rsi]
    r11 = v4682;

    // 0x141ad92e1: mov r10, r15
    r10 = v4495;

    // 0x141ad92f4: imul rcx, rax
    rcx = v4915;

    // 0x141ad9333: mov r9, qword ptr [rbp - 0x28]
    r9 = v2792;

    // 0x141ad933a: mov r15, r13
    r15 = v4484;

    // 0x141ad9354: imul rdi, r12
    rdi = v4965;

    // 0x141ad935e: sub rdx, r15
    rdx = v5037;

    // 0x141ad936a: add rbx, r15
    rbx = v5069;

    // 0x141ad9371: add rbx, rdx
    rbx = v5077;

    // 0x141ad9385: mov r13, r10
    r13 = v4903;

    // 0x141ad9398: mov rcx, r8
    rcx = v4704;

    // 0x141ad93b1: imul rdx, rax
    rdx = v5139;

    // 0x141ad93c9: add r9, r11
    r9 = v4883;

    // 0x141ad93e0: mov rdi, r11
    rdi = v4883;

    // 0x141ad93ea: mov rcx, rdi
    rcx = v5228;

    // 0x141ad93f1: mov r8, rdi
    r8 = v5228;

    // 0x141ad9408: mov r10, r11
    r10 = v4883;

    // 0x141ad9412: mov rcx, r10
    rcx = v5275;

    // 0x141ad9419: mov rdi, r10
    rdi = v5275;

    // 0x141ad943b: mov r10, r11
    r10 = v4883;

    // 0x141ad943e: mov rbx, r11
    rbx = v4883;

    // 0x141ad9448: mov rcx, r10
    rcx = v5339;

    // 0x141ad944f: mov r11, r10
    r11 = v5339;

    // 0x141ad9487: mov r10, rbx
    r10 = v5330;

    // 0x141ad948a: mov r15, rbx
    r15 = v5330;

    // 0x141ad949b: mov rcx, r10
    rcx = v5429;

    // 0x141ad94a2: mov r11, r10
    r11 = v5429;

    // 0x141ad94d5: mov r9, r15
    r9 = v5409;

    // 0x141ad94df: mov rcx, r9
    rcx = v5512;

    // 0x141ad94e6: mov r10, r9
    r10 = v5512;

    // 0x141ad9511: mov rbx, rcx
    rbx = v5573;

    // 0x141ad9522: mov r15, qword ptr [rbp - 0x40]
    r15 = v3070;

    // 0x141ad9526: mov rdi, r15
    rdi = v5595;

    // 0x141ad9529: xor rdi, r9
    rdi = t6;

    // 0x141ad952c: imul rdi, r9
    rdi = t7;

    // 0x141ad9530: mov rcx, rdi
    rcx = v5606;

    // 0x141ad9533: shr rcx, 0x3c
    rcx = t8;

    // 0x141ad9537: mov r8, rdi
    r8 = v5606;

    // 0x141ad953a: shr r8, 0x20
    r8 = t9;

    // 0x141ad953e: shr r8, cl
    r8 = t10;

    // 0x141ad9541: xor r8, rdi
    r8 = t11;

    // 0x141ad954e: mov r11, r15
    r11 = v5595;

    // 0x141ad9551: xor r11, r10
    r11 = t12;

    // 0x141ad9554: imul r11, r10
    r11 = t13;

    // 0x141ad9558: mov rcx, r11
    rcx = v5653;

    // 0x141ad955b: shr rcx, 0x3c
    rcx = t14;

    // 0x141ad955f: mov rdi, r11
    rdi = v5653;

    // 0x141ad9562: shr rdi, 0x20
    rdi = t15;

    // 0x141ad9566: shr rdi, cl
    rdi = t16;

    // 0x141ad9569: imul r8, r9
    r8 = t17;

    // 0x141ad956d: xor rdi, r11
    rdi = t18;

    // 0x141ad9570: imul rdi, r10
    rdi = t19;

    // 0x141ad9574: xor r8, rdi
    r8 = t20;

    // 0x141ad9581: mov r10, r15
    r10 = v5595;

    // 0x141ad9584: xor r10, r9
    r10 = t21;

    // 0x141ad9587: imul r10, r9
    r10 = t22;

    // 0x141ad958b: mov rcx, r10
    rcx = v5715;

    // 0x141ad958e: shr rcx, 0x3c
    rcx = t23;

    // 0x141ad9592: mov r11, r10
    r11 = v5715;

    // 0x141ad9595: shr r11, 0x20
    r11 = t24;

    // 0x141ad9599: shr r11, cl
    r11 = t25;

    // 0x141ad95a6: xor rcx, r8
    rcx = t26;

    // 0x141ad95a9: mov r14, rcx
    r14 = v5746;

    // 0x141ad95b3: xor r11, r10
    r11 = t27;

    // 0x141ad95b6: imul r11, r9
    r11 = t28;

    // 0x141ad95ba: xor r11, rdi
    r11 = t29;

    // 0x141ad95c7: xor rcx, r11
    rcx = t30;

    // 0x141ad95ca: mov r11, rcx
    r11 = v5786;

    // 0x141ad95de: mov r9, r15
    r9 = v5595;

    // 0x141ad95e1: xor r9, r8
    r9 = t31;

    // 0x141ad95e4: imul r9, r8
    r9 = t32;

    // 0x141ad95e8: mov rcx, r9
    rcx = v5817;

    // 0x141ad95eb: shr rcx, 0x3c
    rcx = t33;

    // 0x141ad95ef: mov r10, r9
    r10 = v5817;

    // 0x141ad95f2: shr r10, 0x20
    r10 = t34;

    // 0x141ad95f6: shr r10, cl
    r10 = t35;

    // 0x141ad95f9: xor r10, r9
    r10 = t36;

    // 0x141ad95fc: imul r10, r8
    r10 = t37;

    // 0x141ad9600: xor r10, rdi
    r10 = t38;

    // 0x141ad960d: xor rcx, r10
    rcx = t39;

    // 0x141ad9610: mov r9, rcx
    r9 = v5866;

    // 0x141ad9631: sub r8, rdx
    r8 = v5910;

    // 0x141ad9634: imul r8, rcx
    r8 = v5912;

    // 0x141ad9638: mov rcx, r11
    rcx = v5793;

    // 0x141ad963b: or rcx, r14
    rcx = t40;

    // 0x141ad963e: or rcx, r9
    rcx = t41;

    // 0x141ad9647: sete r12b
    r12 = t42;

    // 0x141ad964b: and r12d, eax
    r12 = t43;

    // 0x141ad9658: mov r9, r15
    r9 = v5595;

    // 0x141ad965b: xor r9, rax
    r9 = t44;

    // 0x141ad965e: imul r9, rax
    r9 = t45;

    // 0x141ad9662: mov rcx, r9
    rcx = v5963;

    // 0x141ad9665: shr rcx, 0x3c
    rcx = t46;

    // 0x141ad9669: mov r10, r9
    r10 = v5963;

    // 0x141ad966c: shr r10, 0x20
    r10 = t47;

    // 0x141ad9670: shr r10, cl
    r10 = t48;

    // 0x141ad9673: xor r10, r9
    r10 = t49;

    // 0x141ad9676: imul r10, rax
    r10 = t50;

    // 0x141ad967a: xor r10, rdi
    r10 = t51;

    // 0x141ad967d: add r8, rdx
    r8 = v5920;

    // 0x141ad9680: sub r10, r8
    r10 = t52;

    // 0x141ad968d: add rax, r10
    rax = t53;

    // 0x141ad9690: imul rax, r12
    rax = t54;

    // 0x141ad96a5: mov r10, qword ptr [rbp - 0x98]
    r10 = v3044;

    // 0x141ad96ac: mov r9, r10
    r9 = v6053;

    // 0x141ad96af: xor r9, rdx
    r9 = t55;

    // 0x141ad96b2: imul r9, rdx
    r9 = t56;

    // 0x141ad96b6: mov rcx, r9
    rcx = v6064;

    // 0x141ad96b9: shr rcx, 0x3c
    rcx = t57;

    // 0x141ad96bd: mov rdi, r9
    rdi = v6064;

    // 0x141ad96c0: shr rdi, 0x20
    rdi = t58;

    // 0x141ad96c4: shr rdi, cl
    rdi = t59;

    // 0x141ad96c7: add rax, r8
    rax = t60;

    // 0x141ad96ca: xor rdi, r9
    rdi = t61;

    // 0x141ad96cd: imul rdi, rdx
    rdi = t62;

    // 0x141ad96db: mov r8, r10
    r8 = v6053;

    // 0x141ad96de: mov r11, r10
    r11 = v6053;

    // 0x141ad96e1: xor r8, rdx
    r8 = t63;

    // 0x141ad96e4: imul r8, rdx
    r8 = t64;

    // 0x141ad96e8: mov rcx, r8
    rcx = v6125;

    // 0x141ad96eb: shr rcx, 0x3c
    rcx = t65;

    // 0x141ad96ef: mov r9, r8
    r9 = v6125;

    // 0x141ad96f2: shr r9, 0x20
    r9 = t66;

    // 0x141ad96f6: shr r9, cl
    r9 = t67;

    // 0x141ad96f9: xor r9, r8
    r9 = t68;

    // 0x141ad96fc: imul r9, rdx
    r9 = t69;

    // 0x141ad9700: xor r9, rdi
    r9 = t70;

    // 0x141ad970d: xor rdx, r9
    rdx = t71;

    // 0x141ad971a: xor r10, r9
    r10 = t72;

    // 0x141ad971d: imul r10, r9
    r10 = t73;

    // 0x141ad9721: mov rcx, r10
    rcx = v6190;

    // 0x141ad9724: shr rcx, 0x3c
    rcx = t74;

    // 0x141ad9728: mov r8, r10
    r8 = v6190;

    // 0x141ad972b: shr r8, 0x20
    r8 = t75;

    // 0x141ad972f: shr r8, cl
    r8 = t76;

    // 0x141ad9732: xor r8, r10
    r8 = t77;

    // 0x141ad9735: imul r8, r9
    r8 = t78;

    // 0x141ad9739: xor r8, rdi
    r8 = t79;

    // 0x141ad9746: mov r10, r11
    r10 = v6116;

    // 0x141ad9749: mov r14, r11
    r14 = v6116;

    // 0x141ad974c: xor r10, r9
    r10 = t80;

    // 0x141ad974f: imul r10, r9
    r10 = t81;

    // 0x141ad9753: mov rcx, r10
    rcx = v6250;

    // 0x141ad9756: shr rcx, 0x3c
    rcx = t82;

    // 0x141ad975a: mov r11, r10
    r11 = v6250;

    // 0x141ad975d: shr r11, 0x20
    r11 = t83;

    // 0x141ad9761: shr r11, cl
    r11 = t84;

    // 0x141ad976e: xor rcx, r8
    rcx = t85;

    // 0x141ad9771: or rcx, rdx
    rcx = t86;

    // 0x141ad9774: xor r11, r10
    r11 = t87;

    // 0x141ad9777: imul r11, r9
    r11 = t88;

    // 0x141ad977b: xor r11, rdi
    r11 = t89;

    // 0x141ad9788: xor r8, r11
    r8 = t90;

    // 0x141ad979a: sub rdx, rax
    rdx = t91;

    // 0x141ad97ac: or r8, rcx
    r8 = t92;

    // 0x141ad97af: sete r9b
    r9 = t93;

    // 0x141ad97b3: mov r10, r9
    r10 = v6372;

    // 0x141ad97c0: mov r9, r14
    r9 = v6241;

    // 0x141ad97c3: xor r9, r8
    r9 = t94;

    // 0x141ad97c6: imul r9, r8
    r9 = t95;

    // 0x141ad97ca: mov rcx, r9
    rcx = v6387;

    // 0x141ad97cd: shr rcx, 0x3c
    rcx = t96;

    // 0x141ad97d1: mov r11, r9
    r11 = v6387;

    // 0x141ad97d4: shr r11, 0x20
    r11 = t97;

    // 0x141ad97d8: shr r11, cl
    r11 = t98;

    // 0x141ad97de: mov r14, r10
    r14 = v6416;

    // 0x141ad97e5: xor r11, r9
    r11 = t99;

    // 0x141ad97e8: imul r11, r8
    r11 = t100;

    // 0x141ad97ec: xor r11, rdi
    r11 = t101;

    // 0x141ad97f6: mov r8, r11
    r8 = v6447;

    // 0x141ad97f9: sub r8, rax
    r8 = t102;

    // 0x141ad97fc: sub r8, rdx
    r8 = v6467;

    // 0x141ad9809: mov r10, r15
    r10 = v5595;

    // 0x141ad980c: xor r10, r9
    r10 = t103;

    // 0x141ad980f: imul r10, r9
    r10 = t104;

    // 0x141ad9813: mov rcx, r10
    rcx = v6494;

    // 0x141ad9816: shr rcx, 0x3c
    rcx = t105;

    // 0x141ad981a: mov rdi, r10
    rdi = v6494;

    // 0x141ad981d: shr rdi, 0x20
    rdi = t106;

    // 0x141ad9821: shr rdi, cl
    rdi = t107;

    // 0x141ad982e: add rsi, r8
    rsi = t108;

    // 0x141ad9831: xor rdi, r10
    rdi = t109;

    // 0x141ad9834: imul rdi, r9
    rdi = t110;

    // 0x141ad9842: mov r9, r15
    r9 = v5595;

    // 0x141ad9845: xor r9, r8
    r9 = t111;

    // 0x141ad9848: imul r9, r8
    r9 = t112;

    // 0x141ad984c: mov rcx, r9
    rcx = v6555;

    // 0x141ad984f: shr rcx, 0x3c
    rcx = t113;

    // 0x141ad9853: mov r10, r9
    r10 = v6555;

    // 0x141ad9856: shr r10, 0x20
    r10 = t114;

    // 0x141ad985a: shr r10, cl
    r10 = t115;

    // 0x141ad985d: xor r10, r9
    r10 = t116;

    // 0x141ad9860: imul r10, r8
    r10 = t117;

    // 0x141ad9864: xor r10, rdi
    r10 = t118;

    // 0x141ad9871: xor r8, r10
    r8 = t119;

    // 0x141ad987e: mov r10, r15
    r10 = v5595;

    // 0x141ad9881: xor r10, r9
    r10 = t120;

    // 0x141ad9884: imul r10, r9
    r10 = t121;

    // 0x141ad9888: mov rcx, r10
    rcx = v6622;

    // 0x141ad988b: shr rcx, 0x3c
    rcx = t122;

    // 0x141ad988f: mov r11, r10
    r11 = v6622;

    // 0x141ad9892: shr r11, 0x20
    r11 = t123;

    // 0x141ad9896: shr r11, cl
    r11 = t124;

    // 0x141ad9899: xor r11, r10
    r11 = t125;

    // 0x141ad989c: imul r11, r9
    r11 = t126;

    // 0x141ad98a0: xor r11, rdi
    r11 = t127;

    // 0x141ad98ad: xor r9, r11
    r9 = t128;

    // 0x141ad98ba: mov r11, r15
    r11 = v5595;

    // 0x141ad98bd: xor r11, r10
    r11 = t129;

    // 0x141ad98c0: imul r11, r10
    r11 = t130;

    // 0x141ad98c4: mov rcx, r11
    rcx = v6689;

    // 0x141ad98c7: mov rbx, r11
    rbx = v6689;

    // 0x141ad98ca: shr rcx, 0x3c
    rcx = t131;

    // 0x141ad98ce: shr r11, 0x20
    r11 = t132;

    // 0x141ad98d2: shr r11, cl
    r11 = t133;

    // 0x141ad98d5: or r9, r8
    r9 = t134;

    // 0x141ad98d8: xor r11, rbx
    r11 = t135;

    // 0x141ad98db: imul r11, r10
    r11 = t136;

    // 0x141ad98df: xor r11, rdi
    r11 = t137;

    // 0x141ad98ec: xor rcx, r11
    rcx = t138;

    // 0x141ad98f3: mov r8, qword ptr [rbp - 0x18]
    r8 = v2839;

    // 0x141ad9901: add r11, rax
    r11 = v6093;

    // 0x141ad990e: sub rdi, r11
    rdi = t139;

    // 0x141ad991d: or rcx, r9
    rcx = t140;

    // 0x141ad9925: sete cl
    rcx = t141;

    // 0x141ad9928: or ecx, dword ptr [rbp - 0x20]
    rcx = t142;

    // 0x141ad992e: mov rbx, rcx
    rbx = v6823;

    // 0x141ad993f: mov r10, qword ptr [rbp - 0x68]
    r10 = v3304;

    // 0x141ad9943: xor r10, r8
    r10 = v6843;

    // 0x141ad994a: mov rcx, r10
    rcx = v6854;

    // 0x141ad9951: mov r9, r10
    r9 = v6854;

    // 0x141ad9966: sub r9, rax
    r9 = t143;

    // 0x141ad9969: sub r9, rdx
    r9 = v6901;

    // 0x141ad996c: sub r9, rsi
    r9 = v6909;

    // 0x141ad996f: sub r9, rdi
    r9 = v6917;

    // 0x141ad997c: add rax, r9
    rax = t144;

    // 0x141ad997f: add r11, qword ptr [rbp - 0xb0]
    r11 = t145;

    // 0x141ad9986: add r11, rdi
    r11 = v6943;

    // 0x141ad9997: add r11, rcx
    r11 = t146;

    // 0x141ad999a: add r11, rax
    r11 = v6965;

    // 0x141ad99a1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x141ad99a5: mov rsi, rdi
    rsi = v6992;

    // 0x141ad99b6: mov rax, rsi
    rax = v6996;

    // 0x141ad99bc: mov rcx, rax
    rcx = v7007;

    // 0x141ad99c7: mov rdx, rdi
    rdx = v6992;

    // 0x141ad99ca: mov rax, rdi
    rax = v6992;

    // 0x141ad99ec: mov r15, rax
    r15 = v7050;

    // 0x141ad9a04: mov rax, qword ptr [rbp - 0x30]
    rax = v3031;

    // 0x141ad9a08: sub rax, r14
    rax = t147;

    // 0x141ad9a19: lea r13, [rax + r11]
    r13 = t148;

    // 0x141ad9a22: or r12, qword ptr [rbp - 0x50]
    r12 = t149;

    // 0x141ad9a2a: add r15, rcx
    r15 = v7012;

    // 0x141ad9a54: mov rbx, r15
    rbx = v7137;

    // 0x141ad9a5b: mov rsi, r15
    rsi = v7137;

    // 0x141ad9a9e: mov rcx, r15
    rcx = v7137;

    // 0x141ad9b11: sub r11, r13
    r11 = v7111;

    // 0x141ad9b14: mov rdx, r11
    rdx = v7518;

    // 0x141ad9b17: add r11, qword ptr [rbp - 0x30]
    r11 = t150;

    // 0x141ad9b1b: mov rbx, qword ptr [rbp - 0x60]
    rbx = v2818;

    // 0x141ad9b27: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4858;

    // 0x141ad9b2e: mov rax, r10
    rax = v7555;

    // 0x141ad9b3d: add r13, r14
    r13 = v7082;

    // 0x141ad9b40: mov r8, qword ptr [rbp - 0x20]
    r8 = v7119;

    // 0x141ad9b44: imul r9, r8
    r9 = t151;

    // 0x141ad9b48: sub r11, r9
    r11 = t152;

    // 0x141ad9b4b: sub rax, r9
    rax = t153;

    // 0x141ad9b4e: add r13, r9
    r13 = t154;

    // 0x141ad9b51: mov rsi, qword ptr [rbp - 8]
    rsi = v6341;

    // 0x141ad9b55: or rsi, qword ptr [rbp - 0x48]
    rsi = v6416;

    // 0x141ad9b5d: mov r12, qword ptr [rbp - 0x40]
    r12 = v6787;

    // 0x141ad9b61: or rsi, r12
    rsi = v7648;

    // 0x141ad9b68: sub rax, r11
    rax = v7612;

    // 0x141ad9b6b: add r13, r11
    r13 = v7620;

    // 0x141ad9b78: add rcx, r13
    rcx = t155;

    // 0x141ad9b7b: mov r15, qword ptr [rbp - 0x18]
    r15 = v6823;

    // 0x141ad9b83: add rcx, rax
    rcx = v7679;

    // 0x141ad9b8a: mov r9, qword ptr [rbp - 0x98]
    r9 = v3044;

    // 0x141ad9b91: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3122;

    // 0x141ad9b98: sub r9, rdi
    r9 = t156;

    // 0x141ad9b9b: mov r14, qword ptr [rbp - 0x10]
    r14 = v5573;

    // 0x141ad9b9f: mov rcx, r14
    rcx = v7724;

    // 0x141ad9bbd: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2792;

    // 0x141ad9bc7: mov rdx, r11
    rdx = v7753;

    // 0x141ad9bca: sub rdx, rdi
    rdx = t157;

    // 0x141ad9bcd: add rdi, rcx
    rdi = v7714;

    // 0x141ad9bd0: sub rdx, rcx
    rdx = v7763;

    // 0x141ad9bd3: imul rdx, r8
    rdx = t158;

    // 0x141ad9bd7: add rcx, rdx
    rcx = v7787;

    // 0x141ad9bda: sub r9, rcx
    r9 = t159;

    // 0x141ad9bdd: mov r8, qword ptr [rbp - 0x80]
    r8 = v3135;

    // 0x141ad9be1: sub r8, rdi
    r8 = t160;

    // 0x141ad9be4: lea rcx, [rdi + rdx]
    rcx = t161;

    // 0x141ad9be8: sub r8, rdx
    r8 = t162;

    // 0x141ad9beb: mov rdx, r9
    rdx = v7799;

    // 0x141ad9bf6: add rcx, rdx
    rcx = v7817;

    // 0x141ad9bf9: sub r8, rdx
    r8 = v7819;

    // 0x141ad9c00: add r8, rcx
    r8 = v7844;

    // 0x141ad9c07: mov rcx, r10
    rcx = v7555;

    // 0x141ad9c0a: mov r8, qword ptr [rbp - 0x118]
    r8 = v3161;

    // 0x141ad9c11: or rcx, r8
    rcx = t163;

    // 0x141ad9c14: lea r13, [r10 + r8]
    r13 = t164;

    // 0x141ad9c18: mov rdx, r13
    rdx = v7894;

    // 0x141ad9c1b: sub r13, rcx
    r13 = t165;

    // 0x141ad9c1e: mov rcx, r8
    rcx = v7885;

    // 0x141ad9c2b: and rcx, r9
    rcx = t166;

    // 0x141ad9c2e: and rdx, r9
    rdx = t167;

    // 0x141ad9c31: shr r8, 0x26
    r8 = t168;

    // 0x141ad9c3c: or edi, r8d
    rdi = t169;

    // 0x141ad9c42: adc r10d, r8d
    r10 = t170;

    // 0x141ad9c45: and r13, r9
    r13 = t171;

    // 0x141ad9c4b: sbb r10d, edi
    r10 = t172;

    // 0x141ad9c4e: shl r10, 0x26
    r10 = t173;

    // 0x141ad9c52: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3109;

    // 0x141ad9c59: sub r13, rcx
    r13 = t174;

    // 0x141ad9c5c: add r13, r10
    r13 = t175;

    // 0x141ad9c63: add r13, rcx
    r13 = v7996;

    // 0x141ad9c82: mov r10, qword ptr [rbp - 0x60]
    r10 = v2818;

    // 0x141ad9c89: mov r8, qword ptr [rbp - 0x108]
    r8 = v3774;

    // 0x141ad9ca0: mov r8, qword ptr [rbp - 0x38]
    r8 = v4093;

    // 0x141ad9cab: mov r8, qword ptr [rbp - 0x100]
    r8 = v4447;

    // 0x141ad9cb6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2805;

    // 0x141ad9cba: sub rcx, rdi
    rcx = v8028;

    // 0x141ad9cc1: sub rdx, rdi
    rdx = v8036;

    // 0x141ad9cc4: add rdi, rcx
    rdi = v8096;

    // 0x141ad9cc7: sub rdx, rcx
    rdx = v8100;

    // 0x141ad9cd7: add rcx, r8
    rcx = v8126;

    // 0x141ad9cde: add rcx, rdi
    rcx = v8108;

    // 0x141ad9ce5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3148;

    // 0x141ad9cec: sub rcx, rbx
    rcx = t176;

    // 0x141ad9cef: sub rcx, rax
    rcx = t177;

    // 0x141ad9cf2: mov rdx, rcx
    rdx = v8175;

    // 0x141ad9cff: add rcx, rdx
    rcx = t178;

    // 0x141ad9d02: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5866;

    // 0x141ad9d09: or r9, qword ptr [rbp - 0xc8]
    r9 = t179;

    // 0x141ad9d10: mov rdi, r10
    rdi = v8034;

    // 0x141ad9d1e: or r9, qword ptr [rbp - 0xd0]
    r9 = t180;

    // 0x141ad9d25: setne bl
    rbx = t181;

    // 0x141ad9d28: or bl, r8b
    rbx = t181;

    // 0x141ad9d2b: and bl, dl
    rbx = t182;

    // 0x141ad9d2d: movzx r9d, bl
    r9 = t183;

    // 0x141ad9d31: or r9, rsi
    r9 = v8244;

    // 0x141ad9d34: imul r9, rcx
    r9 = t184;

    // 0x141ad9d38: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2923;

    // 0x141ad9d42: sub rcx, r9
    rcx = t185;

    // 0x141ad9d4f: add rax, rcx
    rax = t186;

    // 0x141ad9d52: add r9, r11
    r9 = t187;

    // 0x141ad9d59: add r9, rax
    r9 = v8285;

    // 0x141ad9d6d: mov rax, qword ptr [rbp - 0x88]
    rax = v3174;

    // 0x141ad9d74: sub rax, rcx
    rax = t188;

    // 0x141ad9d88: lea r10, [rax + r8]
    r10 = t189;

    // 0x141ad9d90: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3083;

    // 0x141ad9d97: mov eax, edi
    rax = t190;

    // 0x141ad9d9e: and eax, esi
    rax = t191;

    // 0x141ad9da6: mov ecx, edi
    rcx = t192;

    // 0x141ad9da8: and ecx, r14d
    rcx = t193;

    // 0x141ad9dab: add ecx, ecx
    rcx = t194;

    // 0x141ad9dad: add r14d, edi
    r14 = t195;

    // 0x141ad9db0: and r14d, esi
    r14 = t196;

    // 0x141ad9db3: neg ecx
    rcx = t197;

    // 0x141ad9db5: lea edx, [rdi + rcx]
    rdx = t198;

    // 0x141ad9db8: add edx, 0x355043
    rdx = t199;

    // 0x141ad9dbe: and edx, esi
    rdx = t200;

    // 0x141ad9dc0: mov r15, rdi
    r15 = v8354;

    // 0x141ad9dc3: shr r15, 0x1a
    r15 = t201;

    // 0x141ad9dc7: mov ecx, r15d
    rcx = t202;

    // 0x141ad9dca: and ecx, esi
    rcx = t203;

    // 0x141ad9dcf: mov rcx, rdi
    rcx = v8354;

    // 0x141ad9dd2: shr rcx, 0x19
    rcx = t204;

    // 0x141ad9dd6: and ecx, 0x124dda8
    rcx = t205;

    // 0x141ad9de1: seta bl
    rbx = t206;

    // 0x141ad9de7: adc r15d, 0x926ed4
    r15 = t207;

    // 0x141ad9dee: mov eax, r15d
    rax = t207;

    // 0x141ad9df1: sub eax, ecx
    rax = t208;

    // 0x141ad9df3: sub eax, ebx
    rax = t209;

    // 0x141ad9df5: mov r14d, eax
    r14 = t209;

    // 0x141ad9df8: shl rax, 0x1a
    rax = t210;

    // 0x141ad9dfc: or rdx, rax
    rdx = t211;

    // 0x141ad9dff: and r14d, esi
    r14 = t212;

    // 0x141ad9e02: and r15d, esi
    r15 = t213;

    // 0x141ad9e05: mov rax, rdi
    rax = v8354;

    // 0x141ad9e08: shr rax, 0x34
    rax = t214;

    // 0x141ad9e0c: shr rdi, 0x33
    rdi = t215;

    // 0x141ad9e10: and edi, 0x492
    rdi = t216;

    // 0x141ad9e1b: seta sil
    rsi = t217;

    // 0x141ad9e29: mov r12, qword ptr [rbp - 0xf8]
    r12 = v5089;

    // 0x141ad9e30: mov r11, qword ptr [rbp - 0xf0]
    r11 = v5198;

    // 0x141ad9e3b: or ecx, ebx
    rcx = t218;

    // 0x141ad9e3d: neg ecx
    rcx = t219;

    // 0x141ad9e48: sete r14b
    r14 = t220;

    // 0x141ad9e4c: and r14d, ebx
    r14 = t221;

    // 0x141ad9e4f: or r14d, esi
    r14 = t222;

    // 0x141ad9e52: or r14d, edi
    r14 = t223;

    // 0x141ad9e59: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x141ad9e60: mov rbx, qword ptr [rbp - 0x70]
    rbx = v6973;

    // 0x141ad9e68: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7693;

    // 0x141ad9e71: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7864;

    // 0x141ad9e82: mov rcx, qword ptr [rbp - 0x38]
    rcx = v8146;

    // 0x141ad9e96: adc ax, 0
    rax = t224;

    // 0x141ad9e9a: sub eax, r14d
    rax = t225;

    // 0x141ad9ea7: and rdx, rcx
    rdx = t226;

    // 0x141ad9eaa: add eax, 0x249
    rax = t227;

    // 0x141ad9eaf: shl rax, 0x34
    rax = t228;

    // 0x141ad9eb3: add rdx, rax
    rdx = t229;

    // 0x141ad9eb6: sub r8, r10
    r8 = v8346;

    // 0x141ad9eb9: mov rax, r8
    rax = v8816;

    // 0x141ad9ebc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8307;

    // 0x141ad9ec3: add rdx, rax
    rdx = t230;

    // 0x141ad9ec6: imul rdx, qword ptr [rbp - 0x20]
    rdx = t231;

    // 0x141ad9ecb: add r8, qword ptr [rbp - 0x88]
    r8 = t232;

    // 0x141ad9ed2: sub r8, rdx
    r8 = t233;

    // 0x141ad9ee1: add r10, rcx
    r10 = v8826;

    // 0x141ad9ee4: sub rax, rdx
    rax = t234;

    // 0x141ad9ee7: add r10, rdx
    r10 = t235;

    // 0x141ad9eea: sub rax, r8
    rax = v8884;

    // 0x141ad9eed: add r10, r8
    r10 = v8892;

    // 0x141ad9efa: add rcx, r10
    rcx = t236;

    // 0x141ad9efd: mov r14, qword ptr [rbp - 0x18]
    r14 = v6823;

    // 0x141ad9f05: add rcx, rax
    rcx = v8918;

    // 0x141ad9f1e: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3018;

    // 0x141ad9f25: mov rcx, rsi
    rcx = v8960;

    // 0x141ad9f45: mov r11, qword ptr [rbp - 0x40]
    r11 = v6787;

    // 0x141ad9f4d: add rcx, rdx
    rcx = v8984;

    // 0x141ad9f62: add rax, qword ptr [rbp - 0xd8]
    rax = t237;

    // 0x141ad9f6e: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3096;

    // 0x141ad9f75: mov rdx, rsi
    rdx = v8960;

    // 0x141ad9f88: add rcx, rax
    rcx = v9045;

    // 0x141ad9f9d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5573;

    // 0x141ad9fbd: add rdx, rcx
    rdx = v9086;

    // 0x141ad9fc0: imul rdx, qword ptr [rbp - 0x50]
    rdx = v9088;

    // 0x141ad9fd6: imul rdi, qword ptr [rbp - 0xb8]
    rdi = t238;

    // 0x141ad9fde: sub rcx, rdi
    rcx = t239;

    // 0x141ad9feb: add r8, rcx
    r8 = t240;

    // 0x141ad9ff3: sub rcx, r8
    rcx = v9116;

    // 0x141ada000: add r9, rcx
    r9 = t241;

    // 0x141ada003: add r9, 0x3033b
    r9 = t242;

    // 0x141ada00e: sub rcx, r9
    rcx = v9138;

    // 0x141ada011: add rcx, rsi
    rcx = t243;

    // 0x141ada018: add rax, r10
    rax = v9031;

    // 0x141ada01e: add rax, rdi
    rax = t244;

    // 0x141ada021: add rax, r8
    rax = v9204;

    // 0x141ada024: add rax, r9
    rax = v9212;

    // 0x141ada027: add rax, rcx
    rax = v9220;

    // 0x141ada034: add rcx, rax
    rcx = t245;

    // 0x141ada037: add rcx, rbx
    rcx = t246;

    // 0x141ada041: pop rbp
    rbp = v2057;

    // 0x1404298fc: mov rsp, r12
    rsp = v8690;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8705;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8718;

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
    r9 = v8018;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8742;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8297;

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
    rdx = v8932;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14008fa95: mov rsi, r8
    rsi = v9286;

    // 0x14008fa98: mov rax, rcx
    rax = v9280;

    // 0x14008fa9b: movabs r8, 0x34bbb8017659093c
    r8 = 0x34bbb8017659093c;

    // 0x14008faa5: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14008faaf: mov r10, rdx
    r10 = v9336;

    // 0x14008fab2: imul r10, r9
    r10 = t247;

    // 0x14008fab6: mov rbx, r10
    rbx = v9424;

    // 0x14008fab9: shr rbx, 0x20
    rbx = t248;

    // 0x14008fabd: mov rcx, r10
    rcx = v9424;

    // 0x14008fac0: shr rcx, 0x3c
    rcx = t249;

    // 0x14008fac4: shr rbx, cl
    rbx = t250;

    // 0x14008fac7: xor rbx, r10
    rbx = t251;

    // 0x14008faca: imul rbx, r9
    rbx = t252;

    // 0x14008face: xor rbx, rdx
    rbx = t253;

    // 0x14008fad4: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14008fae7: imul rax, rbx
    rax = t254;

    // 0x14008faf5: xor rdi, rdx
    rdi = t255;

    // 0x14008faf8: xor rdi, rax
    rdi = t256;

    // 0x14008fafb: imul rbx, r8
    rbx = t257;

    // 0x14008fb06: sub rax, rbx
    rax = t258;

    // 0x14008fb09: mov rcx, rdi
    rcx = v9499;

    // 0x14008fb0c: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t259;
    *(uint8_t*)0x7fff001fee4e = t260;
    *(uint8_t*)0x7fff001fee4d = t261;
    *(uint8_t*)0x7fff001fee4c = t262;
    *(uint8_t*)0x7fff001fee4b = t263;
    *(uint8_t*)0x7fff001fee4a = t264;
    *(uint8_t*)0x7fff001fee49 = t265;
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
    *(uint8_t*)0x7fff001fee77 = t266;
    *(uint8_t*)0x7fff001fee76 = t267;
    *(uint8_t*)0x7fff001fee75 = t268;
    *(uint8_t*)0x7fff001fee74 = t269;
    *(uint8_t*)0x7fff001fee73 = t270;
    *(uint8_t*)0x7fff001fee72 = t271;
    *(uint8_t*)0x7fff001fee71 = t272;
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
    *(uint8_t*)0x7fff001fee97 = t273;
    *(uint8_t*)0x7fff001fee96 = t274;
    *(uint8_t*)0x7fff001fee95 = t275;
    *(uint8_t*)0x7fff001fee94 = t276;
    *(uint8_t*)0x7fff001fee93 = t277;
    *(uint8_t*)0x7fff001fee92 = t278;
    *(uint8_t*)0x7fff001fee91 = t279;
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
    *(uint8_t*)0x7fff001feecf = t280;
    *(uint8_t*)0x7fff001feece = t281;
    *(uint8_t*)0x7fff001feecd = t282;
    *(uint8_t*)0x7fff001feecc = t283;
    *(uint8_t*)0x7fff001feecb = t284;
    *(uint8_t*)0x7fff001feeca = t285;
    *(uint8_t*)0x7fff001feec9 = t286;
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
    *(uint8_t*)0x7fff001fee27 = t287;
    *(uint8_t*)0x7fff001fee26 = t288;
    *(uint8_t*)0x7fff001fee25 = t289;
    *(uint8_t*)0x7fff001fee24 = t290;
    *(uint8_t*)0x7fff001fee23 = t291;
    *(uint8_t*)0x7fff001fee22 = t292;
    *(uint8_t*)0x7fff001fee21 = t293;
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
    *(uint8_t*)0x7fff001fef2f = t294;
    *(uint8_t*)0x7fff001fef2e = t295;
    *(uint8_t*)0x7fff001fef2d = t296;
    *(uint8_t*)0x7fff001fef2c = t297;
    *(uint8_t*)0x7fff001fef2b = t298;
    *(uint8_t*)0x7fff001fef2a = t299;
    *(uint8_t*)0x7fff001fef29 = t300;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t301;
    *(uint8_t*)0x7fff001fef3e = t302;
    *(uint8_t*)0x7fff001fef3d = t303;
    *(uint8_t*)0x7fff001fef3c = t304;
    *(uint8_t*)0x7fff001fef3b = t305;
    *(uint8_t*)0x7fff001fef3a = t306;
    *(uint8_t*)0x7fff001fef39 = t307;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t308;
    *(uint8_t*)0x7fff001fef46 = t309;
    *(uint8_t*)0x7fff001fef45 = t310;
    *(uint8_t*)0x7fff001fef44 = t311;
    *(uint8_t*)0x7fff001fef43 = t312;
    *(uint8_t*)0x7fff001fef42 = t313;
    *(uint8_t*)0x7fff001fef41 = t314;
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
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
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
    *(uint8_t*)0x7fff001fef97 = t322;
    *(uint8_t*)0x7fff001fef96 = t323;
    *(uint8_t*)0x7fff001fef95 = t324;
    *(uint8_t*)0x7fff001fef94 = t325;
    *(uint8_t*)0x7fff001fef93 = t326;
    *(uint8_t*)0x7fff001fef92 = t327;
    *(uint8_t*)0x7fff001fef91 = t328;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t329;
    *(uint8_t*)0x7fff001fef9e = t330;
    *(uint8_t*)0x7fff001fef9d = t331;
    *(uint8_t*)0x7fff001fef9c = t332;
    *(uint8_t*)0x7fff001fef9b = t333;
    *(uint8_t*)0x7fff001fef9a = t334;
    *(uint8_t*)0x7fff001fef99 = t335;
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
    *(uint8_t*)0x7fff001fefb7 = t336;
    *(uint8_t*)0x7fff001fefb6 = t337;
    *(uint8_t*)0x7fff001fefb5 = t338;
    *(uint8_t*)0x7fff001fefb4 = t339;
    *(uint8_t*)0x7fff001fefb3 = t340;
    *(uint8_t*)0x7fff001fefb2 = t341;
    *(uint8_t*)0x7fff001fefb1 = t342;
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

    // 0x140410558: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1400adaac: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400adabd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ad8c25: push rbp
    *(uint8_t*)0x7fff001fee37 = t315;
    *(uint8_t*)0x7fff001fee36 = t316;
    *(uint8_t*)0x7fff001fee35 = t317;
    *(uint8_t*)0x7fff001fee34 = t318;
    *(uint8_t*)0x7fff001fee33 = t319;
    *(uint8_t*)0x7fff001fee32 = t320;
    *(uint8_t*)0x7fff001fee31 = t321;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ad8c38: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x141ad8c44: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x141ad8c5c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd404d0f2fe5cec12;

    // 0x141ad8c7e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2851;

    // 0x141ad8c8f: cmp rax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad8c9d: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v2901;

    // 0x141ad8cb8: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x73;
    *(uint8_t*)0x7fff001fedd6 = 0xf;
    *(uint8_t*)0x7fff001fedd5 = 0x58;
    *(uint8_t*)0x7fff001fedd4 = 0x2e;
    *(uint8_t*)0x7fff001fedd3 = 0x8e;
    *(uint8_t*)0x7fff001fedd2 = 0x2b;
    *(uint8_t*)0x7fff001fedd1 = 0x69;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x141ad8cbc: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x9f;
    *(uint8_t*)0x7fff001fecfe = 0xf6;
    *(uint8_t*)0x7fff001fecfd = 0x1f;
    *(uint8_t*)0x7fff001fecfc = 0x32;
    *(uint8_t*)0x7fff001fecfb = 0x9f;
    *(uint8_t*)0x7fff001fecfa = 0xea;
    *(uint8_t*)0x7fff001fecf9 = 0x19;
    *(uint64_t*)0x7fff001fecf8 = v2923;

    // 0x141ad8cc6: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2952;

    // 0x141ad8cee: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v2839;

    // 0x141ad8cf6: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xca;
    *(uint8_t*)0x7fff001fed86 = 0x3d;
    *(uint8_t*)0x7fff001fed85 = 0x27;
    *(uint8_t*)0x7fff001fed84 = 0x8;
    *(uint8_t*)0x7fff001fed83 = 0xfd;
    *(uint8_t*)0x7fff001fed82 = 0x61;
    *(uint8_t*)0x7fff001fed81 = 0x53;
    *(uint64_t*)0x7fff001fed80 = v3018;

    // 0x141ad8d02: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t343;
    *(uint8_t*)0x7fff001fee06 = t344;
    *(uint8_t*)0x7fff001fee05 = t345;
    *(uint8_t*)0x7fff001fee04 = t346;
    *(uint8_t*)0x7fff001fee03 = t347;
    *(uint8_t*)0x7fff001fee02 = t348;
    *(uint8_t*)0x7fff001fee01 = t349;
    *(uint64_t*)0x7fff001fee00 = v3031;

    // 0x141ad8d0b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t350;
    *(uint8_t*)0x7fff001fed9e = t351;
    *(uint8_t*)0x7fff001fed9d = t352;
    *(uint8_t*)0x7fff001fed9c = t353;
    *(uint8_t*)0x7fff001fed9b = t354;
    *(uint8_t*)0x7fff001fed9a = t355;
    *(uint8_t*)0x7fff001fed99 = t356;
    *(uint64_t*)0x7fff001fed98 = v3044;

    // 0x141ad8d17: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3057;

    // 0x141ad8d20: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t357;
    *(uint8_t*)0x7fff001fedf6 = t358;
    *(uint8_t*)0x7fff001fedf5 = t359;
    *(uint8_t*)0x7fff001fedf4 = t360;
    *(uint8_t*)0x7fff001fedf3 = t361;
    *(uint8_t*)0x7fff001fedf2 = t362;
    *(uint8_t*)0x7fff001fedf1 = t363;
    *(uint64_t*)0x7fff001fedf0 = v3070;

    // 0x141ad8d2c: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t364;
    *(uint8_t*)0x7fff001fecf6 = t365;
    *(uint8_t*)0x7fff001fecf5 = t366;
    *(uint8_t*)0x7fff001fecf4 = t367;
    *(uint8_t*)0x7fff001fecf3 = t368;
    *(uint8_t*)0x7fff001fecf2 = t369;
    *(uint8_t*)0x7fff001fecf1 = t370;
    *(uint64_t*)0x7fff001fecf0 = v3083;

    // 0x141ad8d3b: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3096;

    // 0x141ad8d4a: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t371;
    *(uint8_t*)0x7fff001fed0e = t372;
    *(uint8_t*)0x7fff001fed0d = t373;
    *(uint8_t*)0x7fff001fed0c = t374;
    *(uint8_t*)0x7fff001fed0b = t375;
    *(uint8_t*)0x7fff001fed0a = t376;
    *(uint8_t*)0x7fff001fed09 = t377;
    *(uint64_t*)0x7fff001fed08 = v3109;

    // 0x141ad8d59: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t378;
    *(uint8_t*)0x7fff001fed26 = t379;
    *(uint8_t*)0x7fff001fed25 = t380;
    *(uint8_t*)0x7fff001fed24 = t381;
    *(uint8_t*)0x7fff001fed23 = t382;
    *(uint8_t*)0x7fff001fed22 = t383;
    *(uint8_t*)0x7fff001fed21 = t384;
    *(uint64_t*)0x7fff001fed20 = v3122;

    // 0x141ad8d68: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t385;
    *(uint8_t*)0x7fff001fedb6 = t386;
    *(uint8_t*)0x7fff001fedb5 = t387;
    *(uint8_t*)0x7fff001fedb4 = t388;
    *(uint8_t*)0x7fff001fedb3 = t389;
    *(uint8_t*)0x7fff001fedb2 = t390;
    *(uint8_t*)0x7fff001fedb1 = t391;
    *(uint64_t*)0x7fff001fedb0 = v3135;

    // 0x141ad8d74: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t392;
    *(uint8_t*)0x7fff001fed96 = t393;
    *(uint8_t*)0x7fff001fed95 = t394;
    *(uint8_t*)0x7fff001fed94 = t395;
    *(uint8_t*)0x7fff001fed93 = t396;
    *(uint8_t*)0x7fff001fed92 = t397;
    *(uint8_t*)0x7fff001fed91 = t398;
    *(uint64_t*)0x7fff001fed90 = v3148;

    // 0x141ad8d83: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t399;
    *(uint8_t*)0x7fff001fed1e = t400;
    *(uint8_t*)0x7fff001fed1d = t401;
    *(uint8_t*)0x7fff001fed1c = t402;
    *(uint8_t*)0x7fff001fed1b = t403;
    *(uint8_t*)0x7fff001fed1a = t404;
    *(uint8_t*)0x7fff001fed19 = t405;
    *(uint64_t*)0x7fff001fed18 = v3161;

    // 0x141ad8d92: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t406;
    *(uint8_t*)0x7fff001fedae = t407;
    *(uint8_t*)0x7fff001fedad = t408;
    *(uint8_t*)0x7fff001fedac = t409;
    *(uint8_t*)0x7fff001fedab = t410;
    *(uint8_t*)0x7fff001fedaa = t411;
    *(uint8_t*)0x7fff001feda9 = t412;
    *(uint64_t*)0x7fff001feda8 = v3174;

    // 0x141ad8e3e: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3300;

    // 0x141ad8e5c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3393;

    // 0x141ad8ea3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad8eb6: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3304;

    // 0x141ad8ed8: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3560;

    // 0x141ad8f2a: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3668;

    // 0x141ad8f38: mov qword ptr [rbp - 0x78], r15
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x8e;
    *(uint8_t*)0x7fff001fedba = 0x2b;
    *(uint8_t*)0x7fff001fedb9 = 0x2b;
    *(uint64_t*)0x7fff001fedb8 = v3683;

    // 0x141ad8f7e: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x3f;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xfc;
    *(uint64_t*)0x7fff001fed28 = v3774;

    // 0x141ad8f95: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141ad8fba: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad8fd7: cmp r11, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x141ad8fed: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xffffffc000000400;

    // 0x141ad8ff3: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x3ffffffffd;

    // 0x141ad9007: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x3fe;

    // 0x141ad9015: cmp rdi, 1
    *(bytes<0>*)<sym> = 0x3ffffffbff;

    // 0x141ad9022: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9028: cmp r15, r9
    *(bytes<0>*)<sym> = 0x2;

    // 0x141ad902d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4093;

    // 0x141ad9147: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4447;

    // 0x141ad91ca: cmp cx, 2
    *(bytes<0>*)<sym> = 0xffc;

    // 0x141ad91df: mov word ptr [rax + r13], cx
    *(uint16_t*)0x7fff001fece8 = 0xfffe;

    // 0x141ad9210: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x60;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x4;
    *(uint64_t*)0x7fff001fece8 = v4682;

    // 0x141ad925a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7719e1e6981a2ad;

    // 0x141ad926d: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x7719e1e6981a2ae;

    // 0x141ad92b5: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x60;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x4;
    *(uint64_t*)0x7fff001fed50 = v4858;

    // 0x141ad9304: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf498e25d4bcc66d4;

    // 0x141ad9374: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0xe;
    *(uint8_t*)0x7fff001fed3e = 0x1;
    *(uint8_t*)0x7fff001fed3d = 0x4a;
    *(uint8_t*)0x7fff001fed3c = 0xf2;
    *(uint8_t*)0x7fff001fed3b = 0x76;
    *(uint8_t*)0x7fff001fed3a = 0xdf;
    *(uint8_t*)0x7fff001fed39 = 0xdc;
    *(uint64_t*)0x7fff001fed38 = v5089;

    // 0x141ad93cf: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x8;
    *(uint8_t*)0x7fff001fed41 = 0xfa;
    *(uint64_t*)0x7fff001fed40 = v5198;

    // 0x141ad948d: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v5330;

    // 0x141ad9504: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xedb38c933d0b2a9a;

    // 0x141ad9514: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5573;

    // 0x141ad95ac: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t413;
    *(uint8_t*)0x7fff001fed66 = t414;
    *(uint8_t*)0x7fff001fed65 = t415;
    *(uint8_t*)0x7fff001fed64 = t416;
    *(uint8_t*)0x7fff001fed63 = t417;
    *(uint8_t*)0x7fff001fed62 = t418;
    *(uint8_t*)0x7fff001fed61 = t419;
    *(uint64_t*)0x7fff001fed60 = v5746;

    // 0x141ad95cd: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t420;
    *(uint8_t*)0x7fff001fed6e = t421;
    *(uint8_t*)0x7fff001fed6d = t422;
    *(uint8_t*)0x7fff001fed6c = t423;
    *(uint8_t*)0x7fff001fed6b = t424;
    *(uint8_t*)0x7fff001fed6a = t425;
    *(uint8_t*)0x7fff001fed69 = t426;
    *(uint64_t*)0x7fff001fed68 = v5786;

    // 0x141ad9613: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t427;
    *(uint8_t*)0x7fff001fed76 = t428;
    *(uint8_t*)0x7fff001fed75 = t429;
    *(uint8_t*)0x7fff001fed74 = t430;
    *(uint8_t*)0x7fff001fed73 = t431;
    *(uint8_t*)0x7fff001fed72 = t432;
    *(uint8_t*)0x7fff001fed71 = t433;
    *(uint64_t*)0x7fff001fed70 = v5866;

    // 0x141ad9623: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5892;

    // 0x141ad964b: and r12d, eax
    *(bytes<0>*)<sym> = t434;

    // 0x141ad9694: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t435;
    *(uint8_t*)0x7fff001fed7e = t436;
    *(uint8_t*)0x7fff001fed7d = t437;
    *(uint8_t*)0x7fff001fed7c = t438;
    *(uint8_t*)0x7fff001fed7b = t439;
    *(uint8_t*)0x7fff001fed7a = t440;
    *(uint8_t*)0x7fff001fed79 = t441;
    *(uint64_t*)0x7fff001fed78 = v5945;

    // 0x141ad97a1: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6341;

    // 0x141ad97e1: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6416;

    // 0x141ad97ef: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t442;
    *(uint8_t*)0x7fff001fed5e = t443;
    *(uint8_t*)0x7fff001fed5d = t444;
    *(uint8_t*)0x7fff001fed5c = t445;
    *(uint8_t*)0x7fff001fed5b = t446;
    *(uint8_t*)0x7fff001fed5a = t447;
    *(uint8_t*)0x7fff001fed59 = t448;
    *(uint64_t*)0x7fff001fed58 = v6447;

    // 0x141ad9915: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6787;

    // 0x141ad9928: or ecx, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t449;

    // 0x141ad9931: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6823;

    // 0x141ad999d: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t450;
    *(uint8_t*)0x7fff001fedc6 = t451;
    *(uint8_t*)0x7fff001fedc5 = t452;
    *(uint8_t*)0x7fff001fedc4 = t453;
    *(uint8_t*)0x7fff001fedc3 = t454;
    *(uint8_t*)0x7fff001fedc2 = t455;
    *(uint8_t*)0x7fff001fedc1 = t456;
    *(uint64_t*)0x7fff001fedc0 = v6973;

    // 0x141ad9a0b: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t457;
    *(uint8_t*)0x7fff001fee06 = t458;
    *(uint8_t*)0x7fff001fee05 = t459;
    *(uint8_t*)0x7fff001fee04 = t460;
    *(uint8_t*)0x7fff001fee03 = t461;
    *(uint8_t*)0x7fff001fee02 = t462;
    *(uint8_t*)0x7fff001fee01 = t463;
    *(uint64_t*)0x7fff001fee00 = v7092;

    // 0x141ad9a26: mov qword ptr [rbp - 0x20], r12
    *(uint8_t*)0x7fff001fee17 = t464;
    *(uint8_t*)0x7fff001fee16 = t465;
    *(uint8_t*)0x7fff001fee15 = t466;
    *(uint8_t*)0x7fff001fee14 = t467;
    *(uint8_t*)0x7fff001fee13 = t468;
    *(uint8_t*)0x7fff001fee12 = t469;
    *(uint8_t*)0x7fff001fee11 = t470;
    *(uint64_t*)0x7fff001fee10 = v7119;

    // 0x141ad9a6b: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9a75: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9abe: test ebx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9ad2: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9adc: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ad9b59: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7630;

    // 0x141ad9b86: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t471;
    *(uint8_t*)0x7fff001fee06 = t472;
    *(uint8_t*)0x7fff001fee05 = t473;
    *(uint8_t*)0x7fff001fee04 = t474;
    *(uint8_t*)0x7fff001fee03 = t475;
    *(uint8_t*)0x7fff001fee02 = t476;
    *(uint8_t*)0x7fff001fee01 = t477;
    *(uint64_t*)0x7fff001fee00 = v7693;

    // 0x141ad9bf2: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7650;

    // 0x141ad9c03: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t478;
    *(uint8_t*)0x7fff001fedb6 = t479;
    *(uint8_t*)0x7fff001fedb5 = t480;
    *(uint8_t*)0x7fff001fedb4 = t481;
    *(uint8_t*)0x7fff001fedb3 = t482;
    *(uint8_t*)0x7fff001fedb2 = t483;
    *(uint8_t*)0x7fff001fedb1 = t484;
    *(uint64_t*)0x7fff001fedb0 = v7864;

    // 0x141ad9c3c: or edi, r8d
    *(bytes<0>*)<sym> = t485;

    // 0x141ad9c3f: cmp rdx, rcx
    *(bytes<0>*)<sym> = t486;

    // 0x141ad9c42: adc r10d, r8d
    *(bytes<0>*)<sym> = t487;

    // 0x141ad9c48: cmp rdx, r13
    *(bytes<0>*)<sym> = t488;

    // 0x141ad9c4b: sbb r10d, edi
    *(bytes<0>*)<sym> = t489;

    // 0x141ad9ce1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8146;

    // 0x141ad9d2d: movzx r9d, bl
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x141ad9d69: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x2e;
    *(uint8_t*)0x7fff001fee0e = 0x97;
    *(uint8_t*)0x7fff001fee0d = 0xa1;
    *(uint8_t*)0x7fff001fee0c = 0x71;
    *(uint8_t*)0x7fff001fee0b = 0xba;
    *(uint8_t*)0x7fff001fee0a = 0x45;
    *(uint8_t*)0x7fff001fee09 = 0xbb;
    *(uint64_t*)0x7fff001fee08 = v8307;

    // 0x141ad9d77: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t492;
    *(uint8_t*)0x7fff001fedae = t493;
    *(uint8_t*)0x7fff001fedad = t494;
    *(uint8_t*)0x7fff001fedac = t495;
    *(uint8_t*)0x7fff001fedab = t496;
    *(uint8_t*)0x7fff001fedaa = t497;
    *(uint8_t*)0x7fff001feda9 = t498;
    *(uint64_t*)0x7fff001feda8 = v8327;

    // 0x141ad9d97: mov eax, edi
    *(bytes<0>*)<sym> = t499;

    // 0x141ad9d9e: and eax, esi
    *(bytes<0>*)<sym> = t500;

    // 0x141ad9da6: mov ecx, edi
    *(bytes<0>*)<sym> = t499;

    // 0x141ad9da8: and ecx, r14d
    *(bytes<0>*)<sym> = t501;

    // 0x141ad9dab: add ecx, ecx
    *(bytes<0>*)<sym> = t502;

    // 0x141ad9dad: add r14d, edi
    *(bytes<0>*)<sym> = t503;

    // 0x141ad9db0: and r14d, esi
    *(bytes<0>*)<sym> = t504;

    // 0x141ad9db3: neg ecx
    *(bytes<0>*)<sym> = t505;

    // 0x141ad9db5: lea edx, [rdi + rcx]
    *(bytes<0>*)<sym> = t506;

    // 0x141ad9db8: add edx, 0x355043
    *(bytes<0>*)<sym> = t507;

    // 0x141ad9dbe: and edx, esi
    *(bytes<0>*)<sym> = t508;

    // 0x141ad9dc7: mov ecx, r15d
    *(bytes<0>*)<sym> = t509;

    // 0x141ad9dca: and ecx, esi
    *(bytes<0>*)<sym> = t510;

    // 0x141ad9dcc: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = t511;
    *(uint8_t*)0x7fff001fedda = t512;
    *(uint8_t*)0x7fff001fedd9 = t513;
    *(uint32_t*)0x7fff001fedd8 = v8449;

    // 0x141ad9dd6: and ecx, 0x124dda8
    *(bytes<0>*)<sym> = t514;

    // 0x141ad9dde: cmp edx, r14d
    *(bytes<0>*)<sym> = t515;

    // 0x141ad9de4: cmp r14d, eax
    *(bytes<0>*)<sym> = t516;

    // 0x141ad9de7: adc r15d, 0x926ed4
    *(bytes<0>*)<sym> = t517;

    // 0x141ad9df1: sub eax, ecx
    *(bytes<0>*)<sym> = t518;

    // 0x141ad9df3: sub eax, ebx
    *(bytes<0>*)<sym> = t519;

    // 0x141ad9dff: and r14d, esi
    *(bytes<0>*)<sym> = t520;

    // 0x141ad9e02: and r15d, esi
    *(bytes<0>*)<sym> = t521;

    // 0x141ad9e10: and edi, 0x492
    *(bytes<0>*)<sym> = t522;

    // 0x141ad9e18: cmp r14d, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x141ad9e37: mov qword ptr [r14 + r12], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x8;
    *(uint8_t*)0x7fff001ff009 = 0xfa;
    *(uint64_t*)0x7fff001ff008 = v8612;

    // 0x141ad9e3b: or ecx, ebx
    *(bytes<0>*)<sym> = t524;

    // 0x141ad9e3d: neg ecx
    *(bytes<0>*)<sym> = t525;

    // 0x141ad9e42: test ecx, 0x3ffffff
    *(bytes<0>*)<sym> = t526;

    // 0x141ad9e4c: and r14d, ebx
    *(bytes<0>*)<sym> = t527;

    // 0x141ad9e4f: or r14d, esi
    *(bytes<0>*)<sym> = t528;

    // 0x141ad9e52: or r14d, edi
    *(bytes<0>*)<sym> = t529;

    // 0x141ad9e55: cmp r15d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t530;

    // 0x141ad9e64: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t531;
    *(uint8_t*)0x7fff001fee46 = t532;
    *(uint8_t*)0x7fff001fee45 = t533;
    *(uint8_t*)0x7fff001fee44 = t534;
    *(uint8_t*)0x7fff001fee43 = t535;
    *(uint8_t*)0x7fff001fee42 = t536;
    *(uint8_t*)0x7fff001fee41 = t537;
    *(uint64_t*)0x7fff001fee40 = v8692;

    // 0x141ad9e6c: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t538;
    *(uint8_t*)0x7fff001fee4e = t539;
    *(uint8_t*)0x7fff001fee4d = t540;
    *(uint8_t*)0x7fff001fee4c = t541;
    *(uint8_t*)0x7fff001fee4b = t542;
    *(uint8_t*)0x7fff001fee4a = t543;
    *(uint8_t*)0x7fff001fee49 = t544;
    *(uint64_t*)0x7fff001fee48 = v8705;

    // 0x141ad9e75: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t545;
    *(uint8_t*)0x7fff001fee76 = t546;
    *(uint8_t*)0x7fff001fee75 = t547;
    *(uint8_t*)0x7fff001fee74 = t548;
    *(uint8_t*)0x7fff001fee73 = t549;
    *(uint8_t*)0x7fff001fee72 = t550;
    *(uint8_t*)0x7fff001fee71 = t551;
    *(uint64_t*)0x7fff001fee70 = v8718;

    // 0x141ad9e7a: mov qword ptr [r12 + 0xe8], r13
    *(uint8_t*)0x7fff001fef2f = t552;
    *(uint8_t*)0x7fff001fef2e = t553;
    *(uint8_t*)0x7fff001fef2d = t554;
    *(uint8_t*)0x7fff001fef2c = t555;
    *(uint8_t*)0x7fff001fef2b = t556;
    *(uint8_t*)0x7fff001fef2a = t557;
    *(uint8_t*)0x7fff001fef29 = t558;
    *(uint64_t*)0x7fff001fef28 = v8018;

    // 0x141ad9e86: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8742;

    // 0x141ad9e8e: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t559;
    *(uint8_t*)0x7fff001fef66 = t560;
    *(uint8_t*)0x7fff001fef65 = t561;
    *(uint8_t*)0x7fff001fef64 = t562;
    *(uint8_t*)0x7fff001fef63 = t563;
    *(uint8_t*)0x7fff001fef62 = t564;
    *(uint8_t*)0x7fff001fef61 = t565;
    *(uint64_t*)0x7fff001fef60 = v8297;

    // 0x141ad9e9a: sub eax, r14d
    *(bytes<0>*)<sym> = t566;

    // 0x141ad9eaa: add eax, 0x249
    *(bytes<0>*)<sym> = t567;

    // 0x141ad9f08: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t568;
    *(uint8_t*)0x7fff001fefb6 = t569;
    *(uint8_t*)0x7fff001fefb5 = t570;
    *(uint8_t*)0x7fff001fefb4 = t571;
    *(uint8_t*)0x7fff001fefb3 = t572;
    *(uint8_t*)0x7fff001fefb2 = t573;
    *(uint8_t*)0x7fff001fefb1 = t574;
    *(uint64_t*)0x7fff001fefb0 = v8932;

    // 0x141ad9f50: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8998;

    // 0x141ad9f8b: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9053;

    // 0x1404298ff: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x99;
    *(uint64_t*)0x7fff001fee38 = 0x140429904;

    // 0x14042990c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x99;
    *(uint64_t*)0x7fff001feff8 = 0x140429910;

    // 0x14008fa8c: push r14
    *(uint8_t*)0x7fff001feff7 = t575;
    *(uint8_t*)0x7fff001feff6 = t576;
    *(uint8_t*)0x7fff001feff5 = t577;
    *(uint8_t*)0x7fff001feff4 = t578;
    *(uint8_t*)0x7fff001feff3 = t579;
    *(uint8_t*)0x7fff001feff2 = t580;
    *(uint8_t*)0x7fff001feff1 = t581;
    *(uint64_t*)0x7fff001feff0 = v9292;

    // 0x14008fa8e: push rsi
    *(uint8_t*)0x7fff001fefef = t582;
    *(uint8_t*)0x7fff001fefee = t583;
    *(uint8_t*)0x7fff001fefed = t584;
    *(uint8_t*)0x7fff001fefec = t585;
    *(uint8_t*)0x7fff001fefeb = t586;
    *(uint8_t*)0x7fff001fefea = t587;
    *(uint8_t*)0x7fff001fefe9 = t588;
    *(uint64_t*)0x7fff001fefe8 = v9300;

    // 0x14008fa8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t589;
    *(uint8_t*)0x7fff001fefe6 = t590;
    *(uint8_t*)0x7fff001fefe5 = t591;
    *(uint8_t*)0x7fff001fefe4 = t592;
    *(uint8_t*)0x7fff001fefe3 = t593;
    *(uint8_t*)0x7fff001fefe2 = t594;
    *(uint8_t*)0x7fff001fefe1 = t595;
    *(uint64_t*)0x7fff001fefe0 = v9332;

    // 0x14008fa90: push rbx
    *(uint8_t*)0x7fff001fefdf = t596;
    *(uint8_t*)0x7fff001fefde = t597;
    *(uint8_t*)0x7fff001fefdd = t598;
    *(uint8_t*)0x7fff001fefdc = t599;
    *(uint8_t*)0x7fff001fefdb = t600;
    *(uint8_t*)0x7fff001fefda = t601;
    *(uint8_t*)0x7fff001fefd9 = t602;
    *(uint64_t*)0x7fff001fefd8 = v9330;

    // 0x14008fad1: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff047 = t603;
    *(uint8_t*)0x7fff001ff046 = t604;
    *(uint8_t*)0x7fff001ff045 = t605;
    *(uint8_t*)0x7fff001ff044 = t606;
    *(uint8_t*)0x7fff001ff043 = t607;
    *(uint8_t*)0x7fff001ff042 = t608;
    *(uint8_t*)0x7fff001ff041 = t609;
    *(uint64_t*)0x7fff001ff040 = v9416;

    // 0x14008fb0c: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x8;
    *(uint8_t*)0x7fff001fefa9 = 0xfb;
    *(uint64_t*)0x7fff001fefa8 = 0x14008fb0e;

    // 0x5783b68a52ff0df4: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t610;
    *(uint8_t*)0x5783b68a52ff0df4 = t610;

    // 0x5783b68a52ff0df6: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t611;
    *(uint8_t*)0x5783b68a52ff0df4 = t611;

    // 0x5783b68a52ff0df8: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t612;
    *(uint8_t*)0x5783b68a52ff0df4 = t612;

    // 0x5783b68a52ff0dfa: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t613;
    *(uint8_t*)0x5783b68a52ff0df4 = t613;

    // 0x5783b68a52ff0dfc: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t614;
    *(uint8_t*)0x5783b68a52ff0df4 = t614;

    // 0x5783b68a52ff0dfe: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t615;
    *(uint8_t*)0x5783b68a52ff0df4 = t615;

    // 0x5783b68a52ff0e00: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t616;
    *(uint8_t*)0x5783b68a52ff0df4 = t616;

    // 0x5783b68a52ff0e02: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t617;
    *(uint8_t*)0x5783b68a52ff0df4 = t617;

    // 0x5783b68a52ff0e04: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t618;
    *(uint8_t*)0x5783b68a52ff0df4 = t618;

    // 0x5783b68a52ff0e06: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t619;
    *(uint8_t*)0x5783b68a52ff0df4 = t619;

    // 0x5783b68a52ff0e08: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t620;
    *(uint8_t*)0x5783b68a52ff0df4 = t620;

    // 0x5783b68a52ff0e0a: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t621;
    *(uint8_t*)0x5783b68a52ff0df4 = t621;

    // 0x5783b68a52ff0e0c: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t622;
    *(uint8_t*)0x5783b68a52ff0df4 = t622;

    // 0x5783b68a52ff0e0e: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t623;
    *(uint8_t*)0x5783b68a52ff0df4 = t623;

    // 0x5783b68a52ff0e10: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t624;
    *(uint8_t*)0x5783b68a52ff0df4 = t624;

    // 0x5783b68a52ff0e12: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t625;
    *(uint8_t*)0x5783b68a52ff0df4 = t625;

    // 0x5783b68a52ff0e14: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t626;
    *(uint8_t*)0x5783b68a52ff0df4 = t626;

    // 0x5783b68a52ff0e16: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t627;
    *(uint8_t*)0x5783b68a52ff0df4 = t627;

    // 0x5783b68a52ff0e18: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t628;
    *(uint8_t*)0x5783b68a52ff0df4 = t628;

    // 0x5783b68a52ff0e1a: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t629;
    *(uint8_t*)0x5783b68a52ff0df4 = t629;

    // 0x5783b68a52ff0e1c: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t630;
    *(uint8_t*)0x5783b68a52ff0df4 = t630;

    // 0x5783b68a52ff0e1e: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t631;
    *(uint8_t*)0x5783b68a52ff0df4 = t631;

    // 0x5783b68a52ff0e20: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t632;
    *(uint8_t*)0x5783b68a52ff0df4 = t632;

    // 0x5783b68a52ff0e22: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t633;
    *(uint8_t*)0x5783b68a52ff0df4 = t633;

    // 0x5783b68a52ff0e24: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t634;
    *(uint8_t*)0x5783b68a52ff0df4 = t634;

    // 0x5783b68a52ff0e26: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t635;
    *(uint8_t*)0x5783b68a52ff0df4 = t635;

    // 0x5783b68a52ff0e28: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t636;
    *(uint8_t*)0x5783b68a52ff0df4 = t636;

    // 0x5783b68a52ff0e2a: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t637;
    *(uint8_t*)0x5783b68a52ff0df4 = t637;

    // 0x5783b68a52ff0e2c: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t638;
    *(uint8_t*)0x5783b68a52ff0df4 = t638;

    // 0x5783b68a52ff0e2e: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t639;
    *(uint8_t*)0x5783b68a52ff0df4 = t639;

    // 0x5783b68a52ff0e30: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t640;
    *(uint8_t*)0x5783b68a52ff0df4 = t640;

    // 0x5783b68a52ff0e32: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t641;
    *(uint8_t*)0x5783b68a52ff0df4 = t641;

    // 0x5783b68a52ff0e34: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t642;
    *(uint8_t*)0x5783b68a52ff0df4 = t642;

    // 0x5783b68a52ff0e36: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t643;
    *(uint8_t*)0x5783b68a52ff0df4 = t643;

    // 0x5783b68a52ff0e38: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t644;
    *(uint8_t*)0x5783b68a52ff0df4 = t644;

    // 0x5783b68a52ff0e3a: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t645;
    *(uint8_t*)0x5783b68a52ff0df4 = t645;

    // 0x5783b68a52ff0e3c: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t646;
    *(uint8_t*)0x5783b68a52ff0df4 = t646;

    // 0x5783b68a52ff0e3e: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t647;
    *(uint8_t*)0x5783b68a52ff0df4 = t647;

    // 0x5783b68a52ff0e40: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t648;
    *(uint8_t*)0x5783b68a52ff0df4 = t648;

    // 0x5783b68a52ff0e42: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t649;
    *(uint8_t*)0x5783b68a52ff0df4 = t649;

    // 0x5783b68a52ff0e44: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t650;
    *(uint8_t*)0x5783b68a52ff0df4 = t650;

    // 0x5783b68a52ff0e46: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t651;
    *(uint8_t*)0x5783b68a52ff0df4 = t651;

    // 0x5783b68a52ff0e48: add byte ptr [rax], al
    *(uint8_t*)0x5783b68a52ff0df4 = t652;
    *(uint8_t*)0x5783b68a52ff0df4 = t652;
```
