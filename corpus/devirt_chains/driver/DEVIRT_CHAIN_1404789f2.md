# Devirtualized pseudocode — chain driver_1404789f2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404789f2` |
| seed | `0x4f8a35455b50ae37` |
| insns_emulated | `3986` |
| expected_insns | `1284` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf009480a6084466` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1231 |
| raw mem_writes | 6585 |
| stmts after lifting | 2686 |
| constant-only writes before fold | 1323 |
| constant-only writes after fold  | 1323 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 713 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.40 |

## Final register state (meta.final_regs)

```
   rax = 0xaf009480a6083008
   rcx = 0xd263ee005ac668a
   rdx = 0xbc972cb4ef3f3c31
   r12 = 0xbc972cb4ef3f3c31
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xaf009480a6084468
```

## CSE common sub-expressions

```
    t1 = (v2893 - v2857)
    t2 = (v2895 - v2863)
    t3 = (v2922 + v2914)
    t4 = (v2938 + v2857)
    t5 = (v3672 - v3651)
    t6 = (v3674 - v3668)
    t7 = (v3698 + v3702)
    t8 = -(v3702)
    t9 = concat(v3992, v3993, v3994, v3995, v4225, v4226, v4227, v4228)
   t10 = (v4740 + v4623)
   t11 = (v4748 + v4793)
   t12 = (v4775 - v4793)
   t13 = (v4813 + v4805)
   t14 = (v4825 + v4797)
   t15 = (v5215 ^ v5211)
   t16 = (v5217 * v5211)
   t17 = (v5228 >> 0x3c)
   t18 = (v5237 >> 0x20)
   t19 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t20 = (v5246 ^ v5224)
   t21 = (v5271 * v5211)
   t22 = (v5284 ^ v5282)
   t23 = (v5286 * v5282)
   t24 = (v5297 >> 0x3c)
   t25 = (v5306 >> 0x20)
   t26 = (v5308 >> (zext<64>(extract<7:0>(v5299)) & 0x3f))
   t27 = (v5315 ^ v5293)
   t28 = (v5322 * v5282)
   t29 = (v5329 ^ v5278)
   t30 = (v5342 ^ v5340)
   t31 = (v5344 * v5340)
   t32 = (v5355 >> 0x3c)
   t33 = (v5364 >> 0x20)
   t34 = (v5366 >> (zext<64>(extract<7:0>(v5357)) & 0x3f))
   t35 = (v5380 ^ v5333)
   t36 = (v5373 ^ v5351)
   t37 = (v5389 * v5340)
   t38 = (v5396 ^ v5278)
   t39 = (v5407 ^ v5400)
   t40 = (v5409 | v5382)
   t41 = (v5425 ^ v5423)
   t42 = (v5427 * v5423)
   t43 = (v5438 >> 0x3c)
   t44 = (v5447 >> 0x20)
   t45 = (v5449 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
   t46 = (v5456 ^ v5434)
   t47 = (v5463 * v5423)
   t48 = (v5470 ^ v5278)
   t49 = (v5481 ^ v5474)
   t50 = (v5483 | v5416)
   t51 = concat(0x0, ((v5540 == 1) ? 0x1 : 0x0))
   t52 = (v5548 ^ v5546)
   t53 = (v5550 * v5546)
   t54 = (v5561 >> 0x3c)
   t55 = (v5570 >> 0x20)
   t56 = (v5572 >> (zext<64>(extract<7:0>(v5563)) & 0x3f))
   t57 = zext<?>(v5586)
   t58 = (v5579 ^ v5557)
   t59 = (v5605 * v5546)
   t60 = (v5612 ^ v5278)
   t61 = (v5642 - v5634)
   t62 = (v5652 + v5644)
   t63 = (v5654 * v5587)
   t64 = (v5662 + v5634)
   t65 = (v5874 - v5666)
   t66 = (v6087 - v5666)
   t67 = (v6089 - v5897)
   t68 = (v6109 ^ v6105)
   t69 = (v6111 * v6105)
   t70 = (v6122 >> 0x3c)
   t71 = (v6131 >> 0x20)
   t72 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t73 = (v6147 + v6097)
   t74 = (v6140 ^ v6118)
   t75 = (v6157 * v6105)
   t76 = (v6170 ^ v6168)
   t77 = (v6174 * v6168)
   t78 = (v6185 >> 0x3c)
   t79 = (v6194 >> 0x20)
   t80 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
   t81 = (v6203 ^ v6181)
   t82 = (v6210 * v6168)
   t83 = (v6217 ^ v6164)
   t84 = (v6228 ^ v6221)
   t85 = (v6239 ^ v6237)
   t86 = (v6241 * v6237)
   t87 = (v6252 >> 0x3c)
   t88 = (v6261 >> 0x20)
   t89 = (v6263 >> (zext<64>(extract<7:0>(v6254)) & 0x3f))
   t90 = (v6270 ^ v6248)
   t91 = (v6277 * v6237)
   t92 = (v6284 ^ v6164)
   t93 = (v6295 ^ v6288)
   t94 = (v6319 + v5666)
   t95 = (v6329 - v6321)
   t96 = (v6297 | v6230)
   t97 = concat(0x95d3e2, ((v6361 == 1) ? 0x1 : 0x0))
   t98 = (v6367 ^ v6365)
   t99 = (v6371 * v6365)
  t100 = (v6382 >> 0x3c)
  t101 = (v6391 >> 0x20)
  t102 = (v6393 >> (zext<64>(extract<7:0>(v6384)) & 0x3f))
  t103 = concat(0x95d3e2, (((v6361 == 1) ? 0x1 : 0x0) & 0x1))
  t104 = (v6400 ^ v6378)
  t105 = (v6414 * v6365)
  t106 = (v6421 ^ v6164)
  t107 = concat(0x0, ((v6447 == 1) ? 0x1 : 0x0))
  t108 = (v6453 ^ v6451)
  t109 = (v6455 * v6451)
  t110 = (v6466 >> 0x3c)
  t111 = (v6475 >> 0x20)
  t112 = (v6477 >> (zext<64>(extract<7:0>(v6468)) & 0x3f))
  t113 = zext<?>(v6492)
  t114 = zext<?>(v6497)
  t115 = (v6484 ^ v6462)
  t116 = (v6516 * v6451)
  t117 = (v6523 ^ v6164)
  t118 = (v6527 - v5666)
  t119 = (v6534 - v5897)
  t120 = (v6550 - v6352)
  t121 = (v6566 + v6558)
  t122 = (v6321 + v2792)
  t123 = (v6576 + v6352)
  t124 = (v6592 + v6584)
  t125 = (v6568 * v6498)
  t126 = (v6594 + v6602)
  t127 = (v6625 - v6627)
  t128 = (v6673 - v6665)
  t129 = (v6675 + v6683)
  t130 = (v6629 - v6697)
  t131 = (v6693 + v6665)
  t132 = (v6732 * v5587)
  t133 = (v6713 + v6734)
  t134 = (v6740 - v6747)
  t135 = (v6757 + v6749)
  t136 = (v6734 + v6767)
  t137 = (v6767 + v6747)
  t138 = (v6824 & v6809)
  t139 = (v6833 >> 0x16)
  t140 = (v6837 & v6809)
  t141 = zext<?>(v6961)
  t142 = (v6705 - v6771)
  t143 = zext<?>(v7059)
  t144 = zext<?>(v7062)
  t145 = zext<?>(v7070)
  t146 = zext<?>(v7078)
  t147 = (v7099 >> 0x1c)
  t148 = zext<?>(v7121)
  t149 = (v6835 >> 0x2c)
  t150 = (v7314 >> 0x37)
  t151 = (v7357 >> 0x1b)
  t152 = zext<?>(v7426)
  t153 = zext<?>(v7459)
  t154 = (v7447 << 0x1c)
  t155 = (v6959 >> 0x38)
  t156 = zext<?>(v7496)
  t157 = concat(0x0, (((~(v7506) & ~(v7510)) == 1) ? 0x1 : 0x0))
  t158 = concat(0x0, extract<7:0>(v7474))
  t159 = concat(0x0, (extract<7:0>(v7474) + (((~(v7506) & ~(v7510)) == 1) ? 0x1 : 0x0)))
  t160 = (v7614 + v7467)
  t161 = zext<?>(v7619)
  t162 = (v7620 << 0x38)
  t163 = (v7616 & v7629)
  t164 = (v7631 | v7622)
  t165 = (v7638 >> 0x1a)
  t166 = (v7682 - v6790)
  t167 = (v7692 + v6713)
  t168 = (v7714 - v7732)
  t169 = (v7722 + v7732)
  t170 = (v7736 * v6498)
  t171 = (v7744 + v7752)
  t172 = (v7796 & 0xffffffffffffff00)
  t173 = (v7805 | v7798)
  t174 = (v7833 - v7807)
  t175 = (v7825 ^ v7859)
  t176 = (v7859 - v7851)
  t177 = (v7835 - v7882)
  t178 = (v7898 * v7902)
  t179 = (v7910 - v7851)
  t180 = (v7917 - v7878)
  t181 = (v7925 - v7904)
  t182 = (v7941 + v7933)
  t183 = (v7997 - v7851)
  t184 = (v8010 - v7878)
  t185 = (v8018 - v7904)
  t186 = (v8026 - v7971)
  t187 = (v7971 + v7904)
  t188 = (v7878 + v7851)
  t189 = (v7900 - v8042)
  t190 = (v8050 + v8042)
  t191 = (v8034 + v8074)
  t192 = (v8058 - v8084)
  t193 = (v8066 + v8084)
  t194 = (v8088 * v8104)
  t195 = (v8096 + v8106)
  t196 = zext<?>(v8124)
  t197 = zext<?>(v8132)
  t198 = zext<?>(v8141)
  t199 = zext<?>(v8150)
  t200 = zext<?>(v8153)
  t201 = zext<?>(v8164)
  t202 = zext<?>(v8172)
  t203 = (v8191 - v7861)
  t204 = (v8204 * v8221)
  t205 = (v8239 + v7861)
  t206 = (v8251 | v7876)
  t207 = (v8267 - v8269)
  t208 = (v8260 * v8271)
  t209 = (v8294 - v8290)
  t210 = (v8296 + v8315)
  t211 = (v8290 + v8319)
  t212 = (v8269 + v8323)
  t213 = concat(0x0, (((~(v8348) & ~(v8352)) == 1) ? 0x1 : 0x0))
  t214 = concat(0x0, (((~(v8365) & ~(v8369)) == 1) ? 0x1 : 0x0))
  t215 = zext<?>(v8373)
  t216 = zext<?>(v8376)
  t217 = (v8385 << 0x1c)
  t218 = (v8173 | v8387)
  t219 = zext<?>(v8403)
  t220 = zext<?>(v8470)
  t221 = concat(extract<63:8>(v8377), (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0))
  t222 = zext<?>(v8497)
  t223 = concat(extract<63:8>(v8498), ((v8512 == 1) ? 0x1 : 0x0))
  t224 = concat(0x0, ((((~(v8365) & ~(v8369)) == 1) ? 0x1 : 0x0) & ((v8512 == 1) ? 0x1 : 0x0)))
  t225 = concat(0x0, (((((~(v8365) & ~(v8369)) == 1) ? 0x1 : 0x0) & ((v8512 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)))
  t226 = concat(0x0, ((((((~(v8365) & ~(v8369)) == 1) ? 0x1 : 0x0) & ((v8512 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)) - zext<?>(v8532)))
  t227 = (v8394 & v8596)
  t228 = concat(0x0, -(((((((~(v8365) & ~(v8369)) == 1) ? 0x1 : 0x0) & ((v8512 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)) - zext<?>(v8532))))
  t229 = zext<?>(v8614)
  t230 = (v8615 << 0x38)
  t231 = (v8598 + v8617)
  t232 = (v8624 + v8296)
  t233 = (v8632 - v8319)
  t234 = (v8648 - v8323)
  t235 = (v8331 + v8658)
  t236 = (v8650 - v8658)
  t237 = (v8670 * v8104)
  t238 = (v8678 + v8662)
  t239 = (v8753 - v8721)
  t240 = (v8755 - v8749)
  t241 = (v8785 - v8843)
  t242 = (v8859 * v8861)
  t243 = (v8869 - v8839)
  t244 = (v8879 - v8863)
  t245 = (v8903 | v8861)
  t246 = (v8905 * v8765)
  t247 = (v8763 + v8912)
  t248 = (v8773 - v8912)
  t249 = (v8765 - v8912)
  t250 = (v8916 + v8944)
  t251 = (v8958 - v8956)
  t252 = (v8960 * v8968)
  t253 = (v8970 + v8948)
  t254 = (v8993 - v2957)
  t255 = (v8995 - v7977)
  t256 = (v9013 + v9011)
  t257 = (v9015 * v8221)
  t258 = (v9031 + v9023)
  t259 = (v9060 - v8839)
  t260 = (v9068 - v8863)
  t261 = (v9076 - v8901)
  t262 = (v8901 + v8863)
  t263 = (v9108 - v9092)
  t264 = (v9100 + v9092)
  t265 = (v9110 - v9126)
  t266 = (v9118 + v9126)
  t267 = (v9130 * v8968)
  t268 = (v9138 + v9146)
  t269 = (v9195 * v8861)
  t270 = (v9175 - v9203)
  t271 = (v9217 + v9215)
  t272 = (v9203 + v9185)
  t273 = (v9235 + v9227)
  t274 = (v9272 + v5616)
  t275 = (v9323 * v8861)
  t276 = (v9313 - v9331)
  t277 = (v9335 + v9343)
  t278 = (v9335 - v9347)
  t279 = (v9359 + v9351)
  t280 = (v9381 + v9373)
  t281 = (v9373 - v9391)
  t282 = (v9395 + v9343)
  t283 = (v9403 * v9150)
  t284 = (v9423 + v9331)
  t285 = (v9431 + v9347)
  t286 = (v9447 + v9391)
  t287 = (v9455 + v9411)
  t288 = (v9471 + v9463)
  t289 = (v9473 + v6606)
  t290 = (v9655 * v9653)
  t291 = (v9661 >> 0x20)
  t292 = (v9670 >> 0x3c)
  t293 = (v9663 >> (zext<64>(extract<7:0>(v9672)) & 0x3f))
  t294 = (v9679 ^ v9657)
  t295 = (v9688 * v9653)
  t296 = (v9695 ^ v9571)
  t297 = (v9651 << 0x1a)
  t298 = (v9706 | v9545)
  t299 = (v9733 * v9699)
  t300 = (v9739 ^ v9571)
  t301 = (v9741 ^ v9735)
  t302 = (v9699 * v9686)
  t303 = (v9759 - v9755)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2805)
  t389 = extract<55:48>(v2805)
  t390 = extract<47:40>(v2805)
  t391 = extract<39:32>(v2805)
  t392 = extract<31:24>(v2805)
  t393 = extract<23:16>(v2805)
  t394 = extract<15:8>(v2805)
  t395 = extract<63:56>(v2818)
  t396 = extract<55:48>(v2818)
  t397 = extract<47:40>(v2818)
  t398 = extract<39:32>(v2818)
  t399 = extract<31:24>(v2818)
  t400 = extract<23:16>(v2818)
  t401 = extract<15:8>(v2818)
  t402 = extract<63:56>(v2844)
  t403 = extract<55:48>(v2844)
  t404 = extract<47:40>(v2844)
  t405 = extract<39:32>(v2844)
  t406 = extract<31:24>(v2844)
  t407 = extract<23:16>(v2844)
  t408 = extract<15:8>(v2844)
  t409 = extract<63:56>(v2857)
  t410 = extract<55:48>(v2857)
  t411 = extract<47:40>(v2857)
  t412 = extract<39:32>(v2857)
  t413 = extract<31:24>(v2857)
  t414 = extract<23:16>(v2857)
  t415 = extract<15:8>(v2857)
  t416 = extract<63:56>(v2961)
  t417 = extract<55:48>(v2961)
  t418 = extract<47:40>(v2961)
  t419 = extract<39:32>(v2961)
  t420 = extract<31:24>(v2961)
  t421 = extract<23:16>(v2961)
  t422 = extract<15:8>(v2961)
  t423 = extract<63:56>(v2987)
  t424 = extract<55:48>(v2987)
  t425 = extract<47:40>(v2987)
  t426 = extract<39:32>(v2987)
  t427 = extract<31:24>(v2987)
  t428 = extract<23:16>(v2987)
  t429 = extract<15:8>(v2987)
  t430 = extract<63:56>(v3000)
  t431 = extract<55:48>(v3000)
  t432 = extract<47:40>(v3000)
  t433 = extract<39:32>(v3000)
  t434 = extract<31:24>(v3000)
  t435 = extract<23:16>(v3000)
  t436 = extract<15:8>(v3000)
  t437 = extract<63:56>(v3013)
  t438 = extract<55:48>(v3013)
  t439 = extract<47:40>(v3013)
  t440 = extract<39:32>(v3013)
  t441 = extract<31:24>(v3013)
  t442 = extract<23:16>(v3013)
  t443 = extract<15:8>(v3013)
  t444 = extract<63:56>(v3026)
  t445 = extract<55:48>(v3026)
  t446 = extract<47:40>(v3026)
  t447 = extract<39:32>(v3026)
  t448 = extract<31:24>(v3026)
  t449 = extract<23:16>(v3026)
  t450 = extract<15:8>(v3026)
  t451 = extract<63:56>(v3039)
  t452 = extract<55:48>(v3039)
  t453 = extract<47:40>(v3039)
  t454 = extract<39:32>(v3039)
  t455 = extract<31:24>(v3039)
  t456 = extract<23:16>(v3039)
  t457 = extract<15:8>(v3039)
  t458 = extract<63:56>(v3989)
  t459 = extract<55:48>(v3989)
  t460 = extract<47:40>(v3989)
  t461 = extract<39:32>(v3989)
  t462 = extract<31:24>(v3989)
  t463 = extract<23:16>(v3989)
  t464 = extract<15:8>(v3989)
  t465 = extract<63:56>(v4829)
  t466 = extract<55:48>(v4829)
  t467 = extract<47:40>(v4829)
  t468 = extract<39:32>(v4829)
  t469 = extract<31:24>(v4829)
  t470 = extract<23:16>(v4829)
  t471 = extract<15:8>(v4829)
  t472 = (extract<31:0>(v5544) & 0x1)
  t473 = extract<63:56>(v5587)
  t474 = extract<55:48>(v5587)
  t475 = extract<47:40>(v5587)
  t476 = extract<39:32>(v5587)
  t477 = extract<31:24>(v5586)
  t478 = extract<23:16>(v5586)
  t479 = extract<15:8>(v5586)
  t480 = extract<63:56>(v5616)
  t481 = extract<55:48>(v5616)
  t482 = extract<47:40>(v5616)
  t483 = extract<39:32>(v5616)
  t484 = extract<31:24>(v5616)
  t485 = extract<23:16>(v5616)
  t486 = extract<15:8>(v5616)
  t487 = (v6425 - v6432)
  t488 = (((v6361 == 1) ? 0x1 : 0x0) & 0x1)
  t489 = zext<?>(v6491)
  t490 = (extract<31:0>(v6495) & v6492)
  t491 = extract<63:56>(v6498)
  t492 = extract<55:48>(v6498)
  t493 = extract<47:40>(v6498)
  t494 = extract<39:32>(v6498)
  t495 = extract<31:24>(v6497)
  t496 = extract<23:16>(v6497)
  t497 = extract<15:8>(v6497)
  t498 = extract<63:56>(v6606)
  t499 = extract<55:48>(v6606)
  t500 = extract<47:40>(v6606)
  t501 = extract<39:32>(v6606)
  t502 = extract<31:24>(v6606)
  t503 = extract<23:16>(v6606)
  t504 = extract<15:8>(v6606)
  t505 = extract<63:56>(v6713)
  t506 = extract<55:48>(v6713)
  t507 = extract<47:40>(v6713)
  t508 = extract<39:32>(v6713)
  t509 = extract<31:24>(v6713)
  t510 = extract<23:16>(v6713)
  t511 = extract<15:8>(v6713)
  t512 = extract<63:56>(v6771)
  t513 = extract<55:48>(v6771)
  t514 = extract<47:40>(v6771)
  t515 = extract<39:32>(v6771)
  t516 = extract<31:24>(v6771)
  t517 = extract<23:16>(v6771)
  t518 = extract<15:8>(v6771)
  t519 = extract<63:56>(v6790)
  t520 = extract<55:48>(v6790)
  t521 = extract<47:40>(v6790)
  t522 = extract<39:32>(v6790)
  t523 = extract<31:24>(v6790)
  t524 = extract<23:16>(v6790)
  t525 = extract<15:8>(v6790)
  t526 = extract<31:0>(v6959)
  t527 = extract<63:56>(v6981)
  t528 = extract<55:48>(v6981)
  t529 = extract<47:40>(v6981)
  t530 = extract<39:32>(v6981)
  t531 = extract<31:24>(v6959)
  t532 = extract<23:16>(v6959)
  t533 = extract<15:8>(v6959)
  t534 = extract<63:56>(v7002)
  t535 = extract<55:48>(v7002)
  t536 = extract<47:40>(v7002)
  t537 = extract<39:32>(v7002)
  t538 = extract<31:24>(v7002)
  t539 = extract<23:16>(v7002)
  t540 = extract<15:8>(v7002)
  t541 = (v7059 & 0xfffffff)
  t542 = (v6961 & 0xfffffff)
  t543 = extract<63:56>(v7079)
  t544 = extract<55:48>(v7079)
  t545 = extract<47:40>(v7079)
  t546 = extract<39:32>(v7079)
  t547 = extract<31:24>(v7078)
  t548 = extract<23:16>(v7078)
  t549 = extract<15:8>(v7078)
  t550 = extract<63:56>(v7101)
  t551 = extract<55:48>(v7101)
  t552 = extract<47:40>(v7101)
  t553 = extract<39:32>(v7101)
  t554 = extract<31:24>(v7101)
  t555 = extract<23:16>(v7101)
  t556 = extract<15:8>(v7101)
  t557 = (extract<31:0>(v7101) & 0xfffffff)
  t558 = extract<31:24>(v7121)
  t559 = extract<23:16>(v7121)
  t560 = extract<15:8>(v7121)
  t561 = extract<7:0>(v7121)
  t562 = extract<31:0>(v7424)
  t563 = (v7426 & 0xfffffff)
  t564 = (v7121 - v7496)
  t565 = (extract<7:0>(v7474) + (((~(v7506) & ~(v7510)) == 1) ? 0x1 : 0x0))
  t566 = zext<?>(v7618)
  t567 = extract<63:56>(v7647)
  t568 = extract<55:48>(v7647)
  t569 = extract<47:40>(v7647)
  t570 = extract<39:32>(v7647)
  t571 = extract<31:24>(v7647)
  t572 = extract<23:16>(v7647)
  t573 = extract<15:8>(v7647)
  t574 = extract<63:56>(v7669)
  t575 = extract<55:48>(v7669)
  t576 = extract<47:40>(v7669)
  t577 = extract<39:32>(v7669)
  t578 = extract<31:24>(v7669)
  t579 = extract<23:16>(v7669)
  t580 = extract<15:8>(v7669)
  t581 = extract<63:56>(v7756)
  t582 = extract<55:48>(v7756)
  t583 = extract<47:40>(v7756)
  t584 = extract<39:32>(v7756)
  t585 = extract<31:24>(v7756)
  t586 = extract<23:16>(v7756)
  t587 = extract<15:8>(v7756)
  t588 = (v6961 | 0x3ffffff)
  t589 = (0x3ffffff + v6961)
  t590 = -(v8124)
  t591 = extract<31:0>((v8120 + v8142))
  t592 = (v8150 + 0x3ffffff)
  t593 = (v8132 & 0xfffffff)
  t594 = (v8153 & 0xfffffff)
  t595 = extract<63:56>(v7861)
  t596 = extract<55:48>(v7861)
  t597 = extract<47:40>(v7861)
  t598 = extract<39:32>(v7861)
  t599 = extract<31:24>(v7861)
  t600 = extract<23:16>(v7861)
  t601 = extract<15:8>(v7861)
  t602 = extract<63:56>(v8221)
  t603 = extract<55:48>(v8221)
  t604 = extract<47:40>(v8221)
  t605 = extract<39:32>(v8221)
  t606 = extract<63:56>(v8271)
  t607 = extract<55:48>(v8271)
  t608 = extract<47:40>(v8271)
  t609 = extract<39:32>(v8271)
  t610 = extract<31:24>(v8271)
  t611 = extract<23:16>(v8271)
  t612 = extract<15:8>(v8271)
  t613 = extract<63:56>(v8296)
  t614 = extract<55:48>(v8296)
  t615 = extract<47:40>(v8296)
  t616 = extract<39:32>(v8296)
  t617 = extract<31:24>(v8296)
  t618 = extract<23:16>(v8296)
  t619 = extract<15:8>(v8296)
  t620 = (v7078 - v8164)
  t621 = (v8172 - v8164)
  t622 = extract<31:0>(v8354)
  t623 = (v8373 - extract<31:0>(v8371))
  t624 = (extract<31:0>(v8401) & 0xf)
  t625 = (extract<31:0>(v8354) + v8403)
  t626 = (v8376 - v8470)
  t627 = -(v8403)
  t628 = (v8497 - extract<31:0>(v8371))
  t629 = (v8470 - v8403)
  t630 = extract<63:56>(v8540)
  t631 = extract<55:48>(v8540)
  t632 = extract<47:40>(v8540)
  t633 = extract<39:32>(v8540)
  t634 = extract<31:24>(v8540)
  t635 = extract<23:16>(v8540)
  t636 = extract<15:8>(v8540)
  t637 = extract<63:56>(v8553)
  t638 = extract<55:48>(v8553)
  t639 = extract<47:40>(v8553)
  t640 = extract<39:32>(v8553)
  t641 = extract<31:24>(v8553)
  t642 = extract<23:16>(v8553)
  t643 = extract<15:8>(v8553)
  t644 = extract<63:56>(v8110)
  t645 = extract<55:48>(v8110)
  t646 = extract<47:40>(v8110)
  t647 = extract<39:32>(v8110)
  t648 = extract<31:24>(v8110)
  t649 = extract<23:16>(v8110)
  t650 = extract<15:8>(v8110)
  t651 = extract<63:56>(v8243)
  t652 = extract<55:48>(v8243)
  t653 = extract<47:40>(v8243)
  t654 = extract<39:32>(v8243)
  t655 = extract<31:24>(v8243)
  t656 = extract<23:16>(v8243)
  t657 = extract<15:8>(v8243)
  t658 = -(((((((~(v8365) & ~(v8369)) == 1) ? 0x1 : 0x0) & ((v8512 == 1) ? 0x1 : 0x0)) | (((~(v8481) & ~(v8485)) == 1) ? 0x1 : 0x0)) - zext<?>(v8532)))
  t659 = zext<?>(v8613)
  t660 = extract<63:56>(v8682)
  t661 = extract<55:48>(v8682)
  t662 = extract<47:40>(v8682)
  t663 = extract<39:32>(v8682)
  t664 = extract<31:24>(v8682)
  t665 = extract<23:16>(v8682)
  t666 = extract<15:8>(v8682)
  t667 = extract<63:56>(v8974)
  t668 = extract<55:48>(v8974)
  t669 = extract<47:40>(v8974)
  t670 = extract<39:32>(v8974)
  t671 = extract<31:24>(v8974)
  t672 = extract<23:16>(v8974)
  t673 = extract<15:8>(v8974)
  t674 = extract<63:56>(v9039)
  t675 = extract<55:48>(v9039)
  t676 = extract<47:40>(v9039)
  t677 = extract<39:32>(v9039)
  t678 = extract<31:24>(v9039)
  t679 = extract<23:16>(v9039)
  t680 = extract<15:8>(v9039)
  t681 = extract<63:56>(v9152)
  t682 = extract<55:48>(v9152)
  t683 = extract<47:40>(v9152)
  t684 = extract<39:32>(v9152)
  t685 = extract<31:24>(v9152)
  t686 = extract<23:16>(v9152)
  t687 = extract<15:8>(v9152)
  t688 = extract<63:56>(v9251)
  t689 = extract<55:48>(v9251)
  t690 = extract<47:40>(v9251)
  t691 = extract<39:32>(v9251)
  t692 = extract<31:24>(v9251)
  t693 = extract<23:16>(v9251)
  t694 = extract<15:8>(v9251)
  t695 = extract<63:56>(v9280)
  t696 = extract<55:48>(v9280)
  t697 = extract<47:40>(v9280)
  t698 = extract<39:32>(v9280)
  t699 = extract<31:24>(v9280)
  t700 = extract<23:16>(v9280)
  t701 = extract<15:8>(v9280)
  t702 = extract<63:56>(v9527)
  t703 = extract<55:48>(v9527)
  t704 = extract<47:40>(v9527)
  t705 = extract<39:32>(v9527)
  t706 = extract<31:24>(v9527)
  t707 = extract<23:16>(v9527)
  t708 = extract<15:8>(v9527)
  t709 = extract<63:56>(v9535)
  t710 = extract<55:48>(v9535)
  t711 = extract<47:40>(v9535)
  t712 = extract<39:32>(v9535)
  t713 = extract<31:24>(v9535)
  t714 = extract<23:16>(v9535)
  t715 = extract<15:8>(v9535)
  t716 = extract<63:56>(v9567)
  t717 = extract<55:48>(v9567)
  t718 = extract<47:40>(v9567)
  t719 = extract<39:32>(v9567)
  t720 = extract<31:24>(v9567)
  t721 = extract<23:16>(v9567)
  t722 = extract<15:8>(v9567)
  t723 = extract<63:56>(v9565)
  t724 = extract<55:48>(v9565)
  t725 = extract<47:40>(v9565)
  t726 = extract<39:32>(v9565)
  t727 = extract<31:24>(v9565)
  t728 = extract<23:16>(v9565)
  t729 = extract<15:8>(v9565)
  t730 = extract<63:56>(v9713)
  t731 = extract<55:48>(v9713)
  t732 = extract<47:40>(v9713)
  t733 = extract<39:32>(v9713)
  t734 = extract<31:24>(v9713)
  t735 = extract<23:16>(v9713)
  t736 = extract<15:8>(v9713)
  t737 = extract<7:0>(v9761)
  t738 = (0x2 * extract<7:0>(v9761))
  t739 = (0x3 * extract<7:0>(v9761))
  t740 = (0x4 * extract<7:0>(v9761))
  t741 = (0x5 * extract<7:0>(v9761))
  t742 = (0x6 * extract<7:0>(v9761))
  t743 = (0x7 * extract<7:0>(v9761))
  t744 = (0x8 * extract<7:0>(v9761))
  t745 = (0x9 * extract<7:0>(v9761))
  t746 = (0xa * extract<7:0>(v9761))
  t747 = (0xb * extract<7:0>(v9761))
  t748 = (0xc * extract<7:0>(v9761))
  t749 = (0xd * extract<7:0>(v9761))
  t750 = (0xe * extract<7:0>(v9761))
  t751 = (0xf * extract<7:0>(v9761))
  t752 = (0x10 * extract<7:0>(v9761))
  t753 = (0x11 * extract<7:0>(v9761))
  t754 = (0x12 * extract<7:0>(v9761))
  t755 = (0x13 * extract<7:0>(v9761))
  t756 = (0x14 * extract<7:0>(v9761))
  t757 = (0x15 * extract<7:0>(v9761))
  t758 = (0x16 * extract<7:0>(v9761))
  t759 = (0x17 * extract<7:0>(v9761))
  t760 = (0x18 * extract<7:0>(v9761))
  t761 = (0x19 * extract<7:0>(v9761))
  t762 = (0x1a * extract<7:0>(v9761))
  t763 = (0x1b * extract<7:0>(v9761))
  t764 = (0x1c * extract<7:0>(v9761))
  t765 = (0x1d * extract<7:0>(v9761))
  t766 = (0x1e * extract<7:0>(v9761))
  t767 = (0x1f * extract<7:0>(v9761))
  t768 = (0x20 * extract<7:0>(v9761))
  t769 = (0x21 * extract<7:0>(v9761))
  t770 = (0x22 * extract<7:0>(v9761))
  t771 = (0x23 * extract<7:0>(v9761))
  t772 = (0x24 * extract<7:0>(v9761))
  t773 = (0x25 * extract<7:0>(v9761))
  t774 = (0x26 * extract<7:0>(v9761))
  t775 = (0x27 * extract<7:0>(v9761))
  t776 = (0x28 * extract<7:0>(v9761))
  t777 = (0x29 * extract<7:0>(v9761))
  t778 = (0x2a * extract<7:0>(v9761))
  t779 = (0x2b * extract<7:0>(v9761))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420dc42c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424b242f: mov rbp, rsp
    rbp = v2770;

    // 0x1424b2439: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1424b2444: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1424b244d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1424b2462: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1424b246b: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x1424b2473: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1424b249a: mov r14, rdx
    r14 = v2887;

    // 0x1424b24a4: mov rax, rbx
    rax = v2891;

    // 0x1424b24a7: sub rax, r9
    rax = t1;

    // 0x1424b24b1: sub rax, r8
    rax = t2;

    // 0x1424b24be: add rcx, rax
    rcx = t3;

    // 0x1424b24c1: imul rcx, rdx
    rcx = v2924;

    // 0x1424b24d6: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1424b24de: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1424b24e6: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1424b24f5: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1424b2501: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1424b250d: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x1424b2519: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1424b2528: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x1424b2534: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1424b2543: lea rsi, [r10 + r9]
    rsi = t4;

    // 0x1424b255e: mov r9, rbx
    r9 = v2891;

    // 0x1424b2564: mov rsi, r9
    rsi = v3078;

    // 0x1424b257b: imul r10, r14
    r10 = v3098;

    // 0x1424b25b7: imul r10, r14
    r10 = v3171;

    // 0x1424b25d9: mov r9, r11
    r9 = v2859;

    // 0x1424b25df: mov r11, rbx
    r11 = v2891;

    // 0x1424b25e5: mov r14, r11
    r14 = v3216;

    // 0x1424b261b: mov r15, rax
    r15 = v3275;

    // 0x1424b2650: imul rcx, r14
    rcx = v3236;

    // 0x1424b2682: imul r15, r14
    r15 = v3402;

    // 0x1424b2696: add r13, rdx
    r13 = v3430;

    // 0x1424b26b3: add r15, rdx
    r15 = v3457;

    // 0x1424b26bd: mov r12, r15
    r12 = v3459;

    // 0x1424b26de: mov r9, rdx
    r9 = v3201;

    // 0x1424b26f6: mov r9, r13
    r9 = v3516;

    // 0x1424b272c: mov rdx, rax
    rdx = v3636;

    // 0x1424b2736: mov rax, rbx
    rax = v3643;

    // 0x1424b2739: mov r13, qword ptr [rbp - 0x28]
    r13 = v2889;

    // 0x1424b273d: imul rax, r13
    rax = v3664;

    // 0x1424b2741: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3013;

    // 0x1424b2748: sub rdi, rdx
    rdi = t5;

    // 0x1424b274b: sub rdi, rax
    rdi = t6;

    // 0x1424b2755: mov r12, qword ptr [rbp - 0x18]
    r12 = v3307;

    // 0x1424b2759: imul rdi, r12
    rdi = v3682;

    // 0x1424b275d: add r9, rdi
    r9 = t7;

    // 0x1424b2760: sub rbx, rdi
    rbx = t8;

    // 0x1424b276d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3205;

    // 0x1424b2784: imul r15, r13
    r15 = v3743;

    // 0x1424b27b8: imul rdi, r12
    rdi = v3782;

    // 0x1424b27cc: mov rax, qword ptr [rbp - 0x30]
    rax = v2938;

    // 0x1424b27ee: add rax, rax
    rax = v3868;

    // 0x1424b27fb: lea r15, [rsi + rdi]
    r15 = v3883;

    // 0x1424b27ff: mov r12, r15
    r12 = v3885;

    // 0x1424b2802: sub r15, rax
    r15 = v3885;

    // 0x1424b2805: mov rax, qword ptr [rbp - 0x20]
    rax = v3275;

    // 0x1424b2809: imul rbx, rax
    rbx = v3714;

    // 0x1424b280d: imul rdx, rax
    rdx = v3821;

    // 0x1424b281b: mov rdx, rsi
    rdx = v3150;

    // 0x1424b2844: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2987;

    // 0x1424b2860: mov rax, rdx
    rax = v4019;

    // 0x1424b2890: mov rdx, rsi
    rdx = v4093;

    // 0x1424b28a0: mov r10, rdi
    r10 = v4114;

    // 0x1424b28fc: mov r8, rdi
    r8 = v4246;

    // 0x1424b28ff: mov r10, qword ptr [rbp - 0x58]
    r10 = v2974;

    // 0x1424b2903: mov rcx, r10
    rcx = v4255;

    // 0x1424b2914: mov rax, rcx
    rax = v4259;

    // 0x1424b291a: mov rsi, rax
    rsi = v4270;

    // 0x1424b2939: mov rax, rcx
    rax = v4289;

    // 0x1424b294a: add rax, rsi
    rax = v4275;

    // 0x1424b297d: mov rdx, rax
    rdx = v4317;

    // 0x1424b298a: mov r14, rax
    r14 = v4317;

    // 0x1424b29c0: mov r12, rax
    r12 = v4317;

    // 0x1424b29f4: mov rsi, qword ptr [rbx + r9]
    rsi = t9;

    // 0x1424b2a2c: mov rcx, r8
    rcx = v4253;

    // 0x1424b2a3c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2889;

    // 0x1424b2a40: imul rax, rbx
    rax = v4726;

    // 0x1424b2a54: mov r13, qword ptr [rbp - 0x10]
    r13 = v3205;

    // 0x1424b2a65: add rcx, rsi
    rcx = t10;

    // 0x1424b2a68: mov r14, qword ptr [rbp - 0x18]
    r14 = v3307;

    // 0x1424b2a6c: imul rcx, r14
    rcx = v4783;

    // 0x1424b2a70: add rax, rcx
    rax = t11;

    // 0x1424b2a73: sub rdx, rcx
    rdx = t12;

    // 0x1424b2a80: add rcx, rdx
    rcx = t13;

    // 0x1424b2a83: mov r15, qword ptr [rbp - 0x20]
    r15 = v3275;

    // 0x1424b2a87: imul rcx, r15
    rcx = v4815;

    // 0x1424b2a8b: add rcx, rax
    rcx = t14;

    // 0x1424b2a9f: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3054;

    // 0x1424b2aa6: mov rsi, rdx
    rsi = v4850;

    // 0x1424b2aa9: xor rsi, rax
    rsi = v4848;

    // 0x1424b2ab0: mov rcx, rsi
    rcx = v4861;

    // 0x1424b2ab7: mov r8, rsi
    r8 = v4861;

    // 0x1424b2acb: mov r9, rdx
    r9 = v4850;

    // 0x1424b2ace: mov r10, rdx
    r10 = v4850;

    // 0x1424b2ad1: xor r9, rdi
    r9 = v4890;

    // 0x1424b2ad8: mov rcx, r9
    rcx = v4903;

    // 0x1424b2adf: mov rdx, r9
    rdx = v4903;

    // 0x1424b2b01: mov rdi, r10
    rdi = v4894;

    // 0x1424b2b04: xor rdi, rsi
    rdi = v4954;

    // 0x1424b2b0b: mov rcx, rdi
    rcx = v4965;

    // 0x1424b2b12: mov rax, rdi
    rax = v4965;

    // 0x1424b2b30: mov rdi, r10
    rdi = v4894;

    // 0x1424b2b33: xor rdi, rsi
    rdi = v5012;

    // 0x1424b2b3a: mov rcx, rdi
    rcx = v5023;

    // 0x1424b2b41: mov r9, rdi
    r9 = v5023;

    // 0x1424b2b99: mov r9, r10
    r9 = v4894;

    // 0x1424b2b9c: xor r9, rdi
    r9 = v5132;

    // 0x1424b2ba3: mov rcx, r9
    rcx = v5143;

    // 0x1424b2baa: mov r10, r9
    r10 = v5143;

    // 0x1424b2bd0: mov r8, rdx
    r8 = v5207;

    // 0x1424b2bdd: mov r11, qword ptr [rbp - 0x48]
    r11 = v2844;

    // 0x1424b2be1: mov r9, r11
    r9 = v5213;

    // 0x1424b2be4: xor r9, rdi
    r9 = t15;

    // 0x1424b2be7: imul r9, rdi
    r9 = t16;

    // 0x1424b2beb: mov rcx, r9
    rcx = v5224;

    // 0x1424b2bee: shr rcx, 0x3c
    rcx = t17;

    // 0x1424b2bf2: mov rdx, r9
    rdx = v5224;

    // 0x1424b2bf5: shr rdx, 0x20
    rdx = t18;

    // 0x1424b2bf9: shr rdx, cl
    rdx = t19;

    // 0x1424b2c06: xor rdx, r9
    rdx = t20;

    // 0x1424b2c09: imul rdx, rdi
    rdx = t21;

    // 0x1424b2c17: mov r9, r11
    r9 = v5213;

    // 0x1424b2c1a: xor r9, rdi
    r9 = t22;

    // 0x1424b2c1d: imul r9, rdi
    r9 = t23;

    // 0x1424b2c21: mov rcx, r9
    rcx = v5293;

    // 0x1424b2c24: shr rcx, 0x3c
    rcx = t24;

    // 0x1424b2c28: mov rsi, r9
    rsi = v5293;

    // 0x1424b2c2b: shr rsi, 0x20
    rsi = t25;

    // 0x1424b2c2f: shr rsi, cl
    rsi = t26;

    // 0x1424b2c32: xor rsi, r9
    rsi = t27;

    // 0x1424b2c35: imul rsi, rdi
    rsi = t28;

    // 0x1424b2c39: xor rsi, rdx
    rsi = t29;

    // 0x1424b2c46: mov r9, r11
    r9 = v5213;

    // 0x1424b2c49: xor r9, rdi
    r9 = t30;

    // 0x1424b2c4c: imul r9, rdi
    r9 = t31;

    // 0x1424b2c50: mov rcx, r9
    rcx = v5351;

    // 0x1424b2c53: shr rcx, 0x3c
    rcx = t32;

    // 0x1424b2c57: mov r10, r9
    r10 = v5351;

    // 0x1424b2c5a: shr r10, 0x20
    r10 = t33;

    // 0x1424b2c5e: shr r10, cl
    r10 = t34;

    // 0x1424b2c6b: xor rcx, rsi
    rcx = t35;

    // 0x1424b2c6e: xor r10, r9
    r10 = t36;

    // 0x1424b2c71: imul r10, rdi
    r10 = t37;

    // 0x1424b2c75: xor r10, rdx
    r10 = t38;

    // 0x1424b2c82: xor r9, r10
    r9 = t39;

    // 0x1424b2c85: or r9, rcx
    r9 = t40;

    // 0x1424b2c92: mov rdi, r11
    rdi = v5213;

    // 0x1424b2c95: xor rdi, rsi
    rdi = t41;

    // 0x1424b2c98: imul rdi, rsi
    rdi = t42;

    // 0x1424b2c9c: mov rcx, rdi
    rcx = v5434;

    // 0x1424b2c9f: shr rcx, 0x3c
    rcx = t43;

    // 0x1424b2ca3: mov r10, rdi
    r10 = v5434;

    // 0x1424b2ca6: shr r10, 0x20
    r10 = t44;

    // 0x1424b2caa: shr r10, cl
    r10 = t45;

    // 0x1424b2cad: xor r10, rdi
    r10 = t46;

    // 0x1424b2cb0: imul r10, rsi
    r10 = t47;

    // 0x1424b2cb4: xor r10, rdx
    r10 = t48;

    // 0x1424b2cc1: xor rcx, r10
    rcx = t49;

    // 0x1424b2cdb: sub rsi, rax
    rsi = v5514;

    // 0x1424b2cde: imul rsi, rdi
    rsi = v5516;

    // 0x1424b2ce4: or rcx, r9
    rcx = t50;

    // 0x1424b2ce7: sete dil
    rdi = t51;

    // 0x1424b2ceb: mov r9, rdi
    r9 = v5542;

    // 0x1424b2cf8: mov r10, r11
    r10 = v5213;

    // 0x1424b2cfb: xor r10, rdi
    r10 = t52;

    // 0x1424b2cfe: imul r10, rdi
    r10 = t53;

    // 0x1424b2d02: mov rcx, r10
    rcx = v5557;

    // 0x1424b2d05: shr rcx, 0x3c
    rcx = t54;

    // 0x1424b2d09: mov r8, r10
    r8 = v5557;

    // 0x1424b2d0c: shr r8, 0x20
    r8 = t55;

    // 0x1424b2d10: shr r8, cl
    r8 = t56;

    // 0x1424b2d13: and r9d, ebx
    r9 = t57;

    // 0x1424b2d1a: xor r8, r10
    r8 = t58;

    // 0x1424b2d1d: imul r8, rdi
    r8 = t59;

    // 0x1424b2d21: xor r8, rdx
    r8 = t60;

    // 0x1424b2d2b: add rsi, rax
    rsi = v5524;

    // 0x1424b2d2e: mov rcx, r8
    rcx = v5616;

    // 0x1424b2d31: sub rcx, rsi
    rcx = t61;

    // 0x1424b2d3e: add r12, rcx
    r12 = t62;

    // 0x1424b2d41: imul r12, r9
    r12 = t63;

    // 0x1424b2d45: add r12, rsi
    r12 = t64;

    // 0x1424b2d52: mov rax, qword ptr [rbp - 0x58]
    rax = v2974;

    // 0x1424b2d56: mov rsi, rax
    rsi = v5676;

    // 0x1424b2d59: xor rsi, rdi
    rsi = v5674;

    // 0x1424b2d60: mov rcx, rsi
    rcx = v5687;

    // 0x1424b2d67: mov rdx, rsi
    rdx = v5687;

    // 0x1424b2d7e: mov r9, rax
    r9 = v5676;

    // 0x1424b2d81: mov r10, rax
    r10 = v5676;

    // 0x1424b2d84: xor r9, r8
    r9 = v5723;

    // 0x1424b2d8b: mov rcx, r9
    rcx = v5736;

    // 0x1424b2d92: mov rsi, r9
    rsi = v5736;

    // 0x1424b2db4: mov r8, rax
    r8 = v5676;

    // 0x1424b2db7: xor r8, rdi
    r8 = v5787;

    // 0x1424b2dbe: mov rcx, r8
    rcx = v5798;

    // 0x1424b2dc5: mov r9, r8
    r9 = v5798;

    // 0x1424b2df6: mov rax, r14
    rax = v4791;

    // 0x1424b2e05: sub rdx, r12
    rdx = t65;

    // 0x1424b2e10: imul rdx, r8
    rdx = v5876;

    // 0x1424b2e26: mov r8, r10
    r8 = v5727;

    // 0x1424b2e29: xor r8, rdi
    r8 = v5917;

    // 0x1424b2e30: mov rcx, r8
    rcx = v5928;

    // 0x1424b2e37: mov r9, r8
    r9 = v5928;

    // 0x1424b2e5e: mov r9, rdi
    r9 = v5992;

    // 0x1424b2e6b: mov r8, r10
    r8 = v5727;

    // 0x1424b2e6e: xor r8, rdi
    r8 = v5996;

    // 0x1424b2e75: mov rcx, r8
    rcx = v6007;

    // 0x1424b2e7c: mov r10, r8
    r10 = v6007;

    // 0x1424b2e8c: mov rbx, r9
    rbx = v6038;

    // 0x1424b2ea4: mov r8, r10
    r8 = v6069;

    // 0x1424b2ea7: sub r8, r12
    r8 = t66;

    // 0x1424b2eaa: sub r8, rdx
    r8 = t67;

    // 0x1424b2eb7: mov r11, qword ptr [rbp - 0x90]
    r11 = v2857;

    // 0x1424b2ebe: mov r10, r11
    r10 = v6107;

    // 0x1424b2ec1: xor r10, r9
    r10 = t68;

    // 0x1424b2ec4: imul r10, r9
    r10 = t69;

    // 0x1424b2ec8: mov rcx, r10
    rcx = v6118;

    // 0x1424b2ecb: shr rcx, 0x3c
    rcx = t70;

    // 0x1424b2ecf: mov rdi, r10
    rdi = v6118;

    // 0x1424b2ed2: shr rdi, 0x20
    rdi = t71;

    // 0x1424b2ed6: shr rdi, cl
    rdi = t72;

    // 0x1424b2ee3: add rsi, r8
    rsi = t73;

    // 0x1424b2ee6: xor rdi, r10
    rdi = t74;

    // 0x1424b2ee9: imul rdi, r9
    rdi = t75;

    // 0x1424b2ef7: mov r9, r11
    r9 = v6107;

    // 0x1424b2efa: mov r14, r11
    r14 = v6107;

    // 0x1424b2efd: xor r9, r8
    r9 = t76;

    // 0x1424b2f00: imul r9, r8
    r9 = t77;

    // 0x1424b2f04: mov rcx, r9
    rcx = v6181;

    // 0x1424b2f07: shr rcx, 0x3c
    rcx = t78;

    // 0x1424b2f0b: mov r11, r9
    r11 = v6181;

    // 0x1424b2f0e: shr r11, 0x20
    r11 = t79;

    // 0x1424b2f12: shr r11, cl
    r11 = t80;

    // 0x1424b2f15: xor r11, r9
    r11 = t81;

    // 0x1424b2f18: imul r11, r8
    r11 = t82;

    // 0x1424b2f1c: xor r11, rdi
    r11 = t83;

    // 0x1424b2f29: xor r10, r11
    r10 = t84;

    // 0x1424b2f36: mov r9, r14
    r9 = v6172;

    // 0x1424b2f39: xor r9, r8
    r9 = t85;

    // 0x1424b2f3c: imul r9, r8
    r9 = t86;

    // 0x1424b2f40: mov rcx, r9
    rcx = v6248;

    // 0x1424b2f43: shr rcx, 0x3c
    rcx = t87;

    // 0x1424b2f47: mov r11, r9
    r11 = v6248;

    // 0x1424b2f4a: shr r11, 0x20
    r11 = t88;

    // 0x1424b2f4e: shr r11, cl
    r11 = t89;

    // 0x1424b2f51: xor r11, r9
    r11 = t90;

    // 0x1424b2f54: imul r11, r8
    r11 = t91;

    // 0x1424b2f58: xor r11, rdi
    r11 = t92;

    // 0x1424b2f65: xor rcx, r11
    rcx = t93;

    // 0x1424b2f6f: mov rax, r15
    rax = v4823;

    // 0x1424b2f74: lea r8, [rdx + rsi]
    r8 = v5897;

    // 0x1424b2f78: add r8, r12
    r8 = t94;

    // 0x1424b2f85: sub r9, r8
    r9 = t95;

    // 0x1424b2f90: imul r9, r11
    r9 = v6331;

    // 0x1424b2f94: or rcx, r10
    rcx = t96;

    // 0x1424b2f97: sete bl
    rbx = t97;

    // 0x1424b2fa4: mov r11, r14
    r11 = v6172;

    // 0x1424b2fa7: mov r15, r14
    r15 = v6172;

    // 0x1424b2faa: xor r11, r10
    r11 = t98;

    // 0x1424b2fad: imul r11, r10
    r11 = t99;

    // 0x1424b2fb1: mov rcx, r11
    rcx = v6378;

    // 0x1424b2fb4: shr rcx, 0x3c
    rcx = t100;

    // 0x1424b2fb8: mov r14, r11
    r14 = v6378;

    // 0x1424b2fbb: shr r14, 0x20
    r14 = t101;

    // 0x1424b2fbf: shr r14, cl
    r14 = t102;

    // 0x1424b2fc2: and bl, al
    rbx = t103;

    // 0x1424b2fc4: xor r14, r11
    r14 = t104;

    // 0x1424b2fc7: imul r14, r10
    r14 = t105;

    // 0x1424b2fcb: xor r14, rdi
    r14 = t106;

    // 0x1424b2fdd: sete al
    rax = t107;

    // 0x1424b2fea: mov r11, r15
    r11 = v6369;

    // 0x1424b2fed: xor r11, r10
    r11 = t108;

    // 0x1424b2ff0: imul r11, r10
    r11 = t109;

    // 0x1424b2ff4: mov rcx, r11
    rcx = v6462;

    // 0x1424b2ff7: shr rcx, 0x3c
    rcx = t110;

    // 0x1424b2ffb: mov r14, r11
    r14 = v6462;

    // 0x1424b2ffe: shr r14, 0x20
    r14 = t111;

    // 0x1424b3002: shr r14, cl
    r14 = t112;

    // 0x1424b3005: movzx ecx, bl
    rcx = t113;

    // 0x1424b3008: mov rbx, rax
    rbx = v6449;

    // 0x1424b300b: and ebx, ecx
    rbx = t114;

    // 0x1424b3011: xor r14, r11
    r14 = t115;

    // 0x1424b3014: imul r14, r10
    r14 = t116;

    // 0x1424b3018: xor r14, rdi
    r14 = t117;

    // 0x1424b301b: sub r14, r12
    r14 = t118;

    // 0x1424b301e: sub r14, rdx
    r14 = t119;

    // 0x1424b3021: sub r14, rsi
    r14 = v6542;

    // 0x1424b3024: sub r14, r9
    r14 = t120;

    // 0x1424b3031: add rax, r14
    rax = t121;

    // 0x1424b3034: add r8, qword ptr [rbp - 0xf0]
    r8 = t122;

    // 0x1424b303b: add r8, r9
    r8 = t123;

    // 0x1424b3048: add rcx, r8
    rcx = t124;

    // 0x1424b304b: imul rax, rbx
    rax = t125;

    // 0x1424b304f: add rcx, rax
    rcx = t126;

    // 0x1424b3059: mov r13, qword ptr [rbp - 0x50]
    r13 = v2805;

    // 0x1424b305d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4623;

    // 0x1424b3061: sub r13, rsi
    r13 = t127;

    // 0x1424b3064: mov rax, qword ptr [rbp - 0x88]
    rax = v5253;

    // 0x1424b3079: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3205;

    // 0x1424b3087: add rsi, rax
    rsi = v6627;

    // 0x1424b308a: mov rdi, rdx
    rdi = v6647;

    // 0x1424b308d: sub rdi, rsi
    rdi = t128;

    // 0x1424b309a: add rdi, rdx
    rdi = t129;

    // 0x1424b309d: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6685;

    // 0x1424b30a2: add rax, rdi
    rax = v6693;

    // 0x1424b30a5: sub r13, rax
    r13 = t130;

    // 0x1424b30a8: add rdi, rsi
    rdi = t131;

    // 0x1424b30b2: mov rdx, r13
    rdx = v6705;

    // 0x1424b30b5: imul rdx, qword ptr [rbp - 0x80]
    rdx = t132;

    // 0x1424b30c7: lea rcx, [rdi + rdx]
    rcx = t133;

    // 0x1424b30cb: sub rax, rcx
    rax = t134;

    // 0x1424b30d8: add rsi, rax
    rsi = t135;

    // 0x1424b30db: imul rsi, qword ptr [rbp - 0x48]
    rsi = v6759;

    // 0x1424b30e0: add rdx, rsi
    rdx = t136;

    // 0x1424b30e7: add rsi, rcx
    rsi = t137;

    // 0x1424b30f6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2974;

    // 0x1424b30fa: mov r12, rdi
    r12 = v6811;

    // 0x1424b3100: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3000;

    // 0x1424b3104: mov r15, rdx
    r15 = v6822;

    // 0x1424b3107: and r15, rax
    r15 = t138;

    // 0x1424b310a: mov r10, rdx
    r10 = v6822;

    // 0x1424b310d: mov r14, rdx
    r14 = v6822;

    // 0x1424b3110: shr r10, 0x16
    r10 = t139;

    // 0x1424b3114: and r10, rax
    r10 = t140;

    // 0x1424b311e: mov rax, r15
    rax = v6826;

    // 0x1424b3125: mov rcx, rax
    rcx = v6867;

    // 0x1424b312f: mov rdx, r10
    rdx = v6844;

    // 0x1424b3136: mov rax, rdx
    rax = v6886;

    // 0x1424b313d: mov r8, r15
    r8 = v6826;

    // 0x1424b3144: mov rbx, r8
    rbx = v6901;

    // 0x1424b314b: add rbx, rcx
    rbx = v6871;

    // 0x1424b314e: mov r11, rbx
    r11 = v6914;

    // 0x1424b3151: add rbx, rax
    rbx = v6892;

    // 0x1424b3168: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3013;

    // 0x1424b316f: lea ecx, [rbx + r9]
    rcx = t141;

    // 0x1424b3178: mov rax, rcx
    rax = v6962;

    // 0x1424b317b: sub eax, ebx
    rax = t141;

    // 0x1424b317d: mov rbx, rax
    rbx = v6981;

    // 0x1424b3187: sub r13, qword ptr [rbp - 0x18]
    r13 = t142;

    // 0x1424b319b: mov rax, qword ptr [rbp - 0x10]
    rax = v3205;

    // 0x1424b31ac: mov eax, r9d
    rax = t143;

    // 0x1424b31af: and eax, r13d
    rax = t144;

    // 0x1424b31b2: and ecx, r13d
    rcx = t145;

    // 0x1424b31b5: and ebx, r13d
    rbx = t146;

    // 0x1424b31b8: mov r13, rbx
    r13 = v7079;

    // 0x1424b31c2: mov rbx, r9
    rbx = v6959;

    // 0x1424b31c5: shr rbx, 0x1c
    rbx = t147;

    // 0x1424b31d5: and ebx, esi
    rbx = t148;

    // 0x1424b31fa: shr r14, 0x2c
    r14 = t149;

    // 0x1424b3202: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2974;

    // 0x1424b320e: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6941;

    // 0x1424b3212: mov rax, rsi
    rax = v7211;

    // 0x1424b3243: mov r8, rsi
    r8 = v7211;

    // 0x1424b3248: mov rdi, r9
    rdi = v6959;

    // 0x1424b324b: shr rdi, 0x37
    rdi = t150;

    // 0x1424b3260: mov r14, r9
    r14 = v6959;

    // 0x1424b3263: shr r14, 0x1b
    r14 = t151;

    // 0x1424b3267: mov rax, r8
    rax = v7304;

    // 0x1424b3284: mov r12, qword ptr [rbp - 0xc0]
    r12 = v7151;

    // 0x1424b328b: mov rax, qword ptr [rbp - 0xd0]
    rax = v7101;

    // 0x1424b3292: lea r10d, [r12 + rax]
    r10 = t152;

    // 0x1424b3296: mov edi, r10d
    rdi = t152;

    // 0x1424b3299: sub edi, esi
    rdi = t152;

    // 0x1424b329d: add edi, edx
    rdi = t152;

    // 0x1424b329f: mov r11d, edi
    r11 = t152;

    // 0x1424b32a7: and r11d, eax
    r11 = t153;

    // 0x1424b32aa: shl rdi, 0x1c
    rdi = t154;

    // 0x1424b32ae: shr r9, 0x38
    r9 = t155;

    // 0x1424b32b5: add r10d, edx
    r10 = t152;

    // 0x1424b32b8: and r10d, eax
    r10 = t156;

    // 0x1424b32c2: seta r8b
    r8 = t157;

    // 0x1424b32d7: or al, r8b
    rax = t157;

    // 0x1424b32f6: add cl, r9b
    rcx = t158;

    // 0x1424b32f9: add cl, al
    rcx = t159;

    // 0x1424b32fb: sub cl, r8b
    rcx = t159;

    // 0x1424b32fe: mov rax, qword ptr [rbp - 0xc8]
    rax = v7079;

    // 0x1424b3305: lea rsi, [rax + rdi]
    rsi = t160;

    // 0x1424b3309: movzx eax, cl
    rax = t161;

    // 0x1424b330c: shl rax, 0x38
    rax = t162;

    // 0x1424b331a: and rsi, rcx
    rsi = t163;

    // 0x1424b331d: or rsi, rax
    rsi = t164;

    // 0x1424b3323: shr rsi, cl
    rsi = t165;

    // 0x1424b332a: mov rax, qword ptr [rbp - 0x30]
    rax = v3847;

    // 0x1424b332e: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3903;

    // 0x1424b3335: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4829;

    // 0x1424b3340: mov rax, rsi
    rax = v7647;

    // 0x1424b3343: sub rax, qword ptr [rbp - 0x108]
    rax = t166;

    // 0x1424b334a: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6771;

    // 0x1424b334e: add rdx, qword ptr [rbp - 0x110]
    rdx = t167;

    // 0x1424b3355: mov rsi, qword ptr [rbp - 0x100]
    rsi = v7021;

    // 0x1424b335c: sub rax, rsi
    rax = v7684;

    // 0x1424b335f: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7002;

    // 0x1424b3363: sub rcx, rsi
    rcx = v7712;

    // 0x1424b3366: add rdx, rsi
    rdx = v7694;

    // 0x1424b3369: mov r13, qword ptr [rbp - 0x78]
    r13 = v6339;

    // 0x1424b336d: imul rax, r13
    rax = v7704;

    // 0x1424b3371: sub rcx, rax
    rcx = t168;

    // 0x1424b3374: add rdx, rax
    rdx = t169;

    // 0x1424b3377: imul rcx, qword ptr [rbp - 0x20]
    rcx = t170;

    // 0x1424b337c: add rdx, rcx
    rdx = t171;

    // 0x1424b3383: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3205;

    // 0x1424b338d: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2818;

    // 0x1424b3391: mov rcx, rsi
    rcx = v7794;

    // 0x1424b3394: and rcx, 0xffffffffffffff00
    rcx = t172;

    // 0x1424b339f: or r11, rcx
    r11 = t173;

    // 0x1424b33bc: mov rcx, rsi
    rcx = v7794;

    // 0x1424b33bf: sub rcx, r11
    rcx = t174;

    // 0x1424b33c2: mov r12, qword ptr [rbp - 0x88]
    r12 = v5253;

    // 0x1424b33c9: mov rax, r12
    rax = v7843;

    // 0x1424b33d0: add r11, rax
    r11 = v7807;

    // 0x1424b33d3: mov r10, qword ptr [rbp - 0x70]
    r10 = v3026;

    // 0x1424b33d7: xor r9, r10
    r9 = t175;

    // 0x1424b33da: sub r10, r11
    r10 = t176;

    // 0x1424b33dd: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5496;

    // 0x1424b33e1: imul r10, rbx
    r10 = v7868;

    // 0x1424b33e5: add rax, r10
    rax = v7878;

    // 0x1424b33e8: sub rcx, rax
    rcx = t177;

    // 0x1424b33eb: mov rax, rcx
    rax = v7890;

    // 0x1424b33ee: mov r8, rcx
    r8 = v7890;

    // 0x1424b33f1: mov r15, qword ptr [rbp - 0x80]
    r15 = v5587;

    // 0x1424b33f5: imul rax, r15
    rax = t178;

    // 0x1424b3406: sub rcx, r11
    rcx = t179;

    // 0x1424b3409: sub rcx, r10
    rcx = t180;

    // 0x1424b340c: sub rcx, rax
    rcx = t181;

    // 0x1424b3419: add rsi, rcx
    rsi = t182;

    // 0x1424b341c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6038;

    // 0x1424b3420: or rcx, qword ptr [rbp - 0x48]
    rcx = v5884;

    // 0x1424b3428: imul rsi, rcx
    rsi = v7943;

    // 0x1424b343d: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2957;

    // 0x1424b344c: sub rdi, r11
    rdi = t183;

    // 0x1424b344f: sub rdi, r10
    rdi = t184;

    // 0x1424b3452: sub rdi, rax
    rdi = t185;

    // 0x1424b3455: sub rdi, rsi
    rdi = t186;

    // 0x1424b3458: add rsi, rax
    rsi = t187;

    // 0x1424b345b: add r10, r11
    r10 = t188;

    // 0x1424b345e: sub r8, rsi
    r8 = t189;

    // 0x1424b3461: add r10, rsi
    r10 = t190;

    // 0x1424b346e: add rdi, rax
    rdi = t191;

    // 0x1424b3471: imul rdi, r13
    rdi = v8076;

    // 0x1424b3475: sub r8, rdi
    r8 = t192;

    // 0x1424b3478: add r10, rdi
    r10 = t193;

    // 0x1424b347b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6498;

    // 0x1424b347f: imul r8, rdi
    r8 = t194;

    // 0x1424b3483: add r10, r8
    r10 = t195;

    // 0x1424b348b: mov rsi, qword ptr [rbp - 0x120]
    rsi = v6981;

    // 0x1424b3492: mov ecx, esi
    rcx = t141;

    // 0x1424b3494: or ecx, eax
    rcx = t196;

    // 0x1424b3496: add eax, esi
    rax = t197;

    // 0x1424b3498: neg ecx
    rcx = t198;

    // 0x1424b349a: lea r11d, [rsi + rcx]
    r11 = t199;

    // 0x1424b349e: add r11d, 0x3ffffff
    r11 = t200;

    // 0x1424b34aa: and eax, ecx
    rax = t201;

    // 0x1424b34ac: and r11d, ecx
    r11 = t202;

    // 0x1424b34af: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3205;

    // 0x1424b34b8: mov r13, qword ptr [rbp - 0x178]
    r13 = v2831;

    // 0x1424b34c3: sub r13, r9
    r13 = t203;

    // 0x1424b34cc: or rcx, rdi
    rcx = v8104;

    // 0x1424b34d3: imul r13, rcx
    r13 = t204;

    // 0x1424b34d7: add r13, r9
    r13 = t205;

    // 0x1424b34da: mov rsi, r15
    rsi = v7902;

    // 0x1424b34dd: or rsi, rbx
    rsi = t206;

    // 0x1424b34e0: or rsi, r12
    rsi = v8253;

    // 0x1424b34e3: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2961;

    // 0x1424b34ea: mov r9, qword ptr [rbp - 0x140]
    r9 = v4253;

    // 0x1424b34f1: sub rcx, r9
    rcx = t207;

    // 0x1424b34fb: imul rsi, rcx
    rsi = t208;

    // 0x1424b34ff: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4707;

    // 0x1424b3506: sub rcx, rsi
    rcx = t209;

    // 0x1424b3510: mov r8, qword ptr [rbp - 0x90]
    r8 = v2857;

    // 0x1424b3517: lea rbx, [rcx + r8]
    rbx = t210;

    // 0x1424b351b: imul rbx, qword ptr [rbp - 0x30]
    rbx = v8317;

    // 0x1424b3520: add rsi, rbx
    rsi = t211;

    // 0x1424b3523: add r9, rsi
    r9 = t212;

    // 0x1424b352e: seta cl
    rcx = t213;

    // 0x1424b3537: seta r15b
    r15 = t214;

    // 0x1424b353b: mov eax, ecx
    rax = t215;

    // 0x1424b353d: sub eax, r15d
    rax = t216;

    // 0x1424b3540: mov r8, rax
    r8 = v8377;

    // 0x1424b3543: shl r8, 0x1c
    r8 = t217;

    // 0x1424b3547: or r11, r8
    r11 = t218;

    // 0x1424b354a: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v7101;

    // 0x1424b3551: and edx, 0xf
    rdx = t219;

    // 0x1424b3554: mov r12, qword ptr [rbp - 0x118]
    r12 = v7215;

    // 0x1424b355f: add r12d, edx
    r12 = t219;

    // 0x1424b3562: add r12d, dword ptr [rbp - 0xc0]
    r12 = t219;

    // 0x1424b3571: mov r8d, r12d
    r8 = t219;

    // 0x1424b3574: sub r8d, r14d
    r8 = t219;

    // 0x1424b357d: sub r8d, edx
    r8 = t219;

    // 0x1424b3580: add ecx, r8d
    rcx = t220;

    // 0x1424b3585: seta al
    rax = t221;

    // 0x1424b358b: sub r14d, r12d
    r14 = t222;

    // 0x1424b3591: sete r14b
    r14 = t223;

    // 0x1424b3595: and r15b, r14b
    r15 = t224;

    // 0x1424b3598: or r15b, al
    r15 = t225;

    // 0x1424b359e: mov r12, qword ptr [rbp - 0x170]
    r12 = v2673;

    // 0x1424b35a5: mov rax, qword ptr [rbp - 0xd8]
    rax = v6606;

    // 0x1424b35b0: mov rax, qword ptr [rbp - 0x18]
    rax = v7756;

    // 0x1424b35c3: sbb r15b, 0
    r15 = t226;

    // 0x1424b35d1: and r11, rax
    r11 = t227;

    // 0x1424b35d4: neg r15b
    r15 = t228;

    // 0x1424b35d7: movzx eax, r15b
    rax = t229;

    // 0x1424b35db: shl rax, 0x38
    rax = t230;

    // 0x1424b35df: add r11, rax
    r11 = t231;

    // 0x1424b35e2: add r11, qword ptr [rbp - 0x98]
    r11 = t232;

    // 0x1424b35e9: sub r11, rbx
    r11 = t233;

    // 0x1424b35ec: mov rax, qword ptr [rbp - 0xb0]
    rax = v8271;

    // 0x1424b35f3: sub rax, rsi
    rax = t234;

    // 0x1424b35f6: imul r11, qword ptr [rbp - 0x78]
    r11 = v8640;

    // 0x1424b35fb: add r9, r11
    r9 = t235;

    // 0x1424b35fe: sub rax, r11
    rax = t236;

    // 0x1424b3601: imul rax, rdi
    rax = t237;

    // 0x1424b3605: add rax, r9
    rax = t238;

    // 0x1424b3610: mov r15, qword ptr [rbp - 0x58]
    r15 = v2974;

    // 0x1424b3614: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3636;

    // 0x1424b361e: mov rax, r15
    rax = v8705;

    // 0x1424b3621: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5253;

    // 0x1424b362c: add rcx, rax
    rcx = v8703;

    // 0x1424b362f: sub r15, rax
    r15 = v8705;

    // 0x1424b3632: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4676;

    // 0x1424b363c: mov r9, qword ptr [rbp - 0x38]
    r9 = v5496;

    // 0x1424b3640: imul rsi, r9
    rsi = v8739;

    // 0x1424b3644: mov r10, qword ptr [rbp - 0x60]
    r10 = v7647;

    // 0x1424b3648: sub r10, rcx
    r10 = t239;

    // 0x1424b3652: sub r10, rsi
    r10 = t240;

    // 0x1424b3655: mov rbx, qword ptr [rbp - 0x180]
    rbx = v3039;

    // 0x1424b365c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3054;

    // 0x1424b3663: sub rbx, r11
    rbx = v8781;

    // 0x1424b3670: mov rcx, rdx
    rcx = v8715;

    // 0x1424b3689: add r11, rcx
    r11 = v8807;

    // 0x1424b368c: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6647;

    // 0x1424b3693: sub rdx, r11
    rdx = v8819;

    // 0x1424b36a3: imul rdx, r9
    rdx = v8831;

    // 0x1424b36a7: add rcx, rdx
    rcx = v8839;

    // 0x1424b36aa: sub rbx, rcx
    rbx = t241;

    // 0x1424b36ad: mov rcx, rbx
    rcx = v8851;

    // 0x1424b36b0: mov r9, qword ptr [rbp - 0x80]
    r9 = v5587;

    // 0x1424b36b4: imul rcx, r9
    rcx = t242;

    // 0x1424b36b8: mov r8, qword ptr [rbp - 0x90]
    r8 = v2857;

    // 0x1424b36bf: sub r8, r11
    r8 = v8867;

    // 0x1424b36c2: mov r14, r11
    r14 = v8811;

    // 0x1424b36c5: sub r8, rdx
    r8 = t243;

    // 0x1424b36c8: sub r8, rcx
    r8 = t244;

    // 0x1424b36cb: mov r13, qword ptr [rbp - 0x30]
    r13 = v7953;

    // 0x1424b36cf: imul r8, r13
    r8 = v8887;

    // 0x1424b36d3: mov r11, r8
    r11 = v8897;

    // 0x1424b36d6: mov r8, r13
    r8 = v8895;

    // 0x1424b36d9: or r8, r9
    r8 = t245;

    // 0x1424b36dc: imul r8, r15
    r8 = t246;

    // 0x1424b36e0: add rax, r8
    rax = t247;

    // 0x1424b36e3: sub r10, r8
    r10 = t248;

    // 0x1424b36e6: sub r15, r8
    r15 = t249;

    // 0x1424b36e9: mov r13, qword ptr [rbp - 0x78]
    r13 = v6339;

    // 0x1424b36ed: mov r8, r10
    r8 = v8924;

    // 0x1424b36f0: imul r8, r13
    r8 = v8942;

    // 0x1424b36f4: add rax, r8
    rax = t250;

    // 0x1424b36f7: mov r10, r8
    r10 = v8944;

    // 0x1424b36fa: mov r8, r15
    r8 = v8932;

    // 0x1424b36fd: sub r8, r10
    r8 = t251;

    // 0x1424b3700: mov r10, qword ptr [rbp - 0x20]
    r10 = v6498;

    // 0x1424b3704: imul r8, r10
    r8 = t252;

    // 0x1424b3708: add r8, rax
    r8 = t253;

    // 0x1424b3713: mov rax, qword ptr [rbp - 0xa0]
    rax = v3013;

    // 0x1424b371a: sub rax, qword ptr [rbp - 0xa8]
    rax = t254;

    // 0x1424b3721: sub rax, qword ptr [rbp - 0x70]
    rax = t255;

    // 0x1424b3725: mov r8, rax
    r8 = v9003;

    // 0x1424b3732: add rax, r8
    rax = t256;

    // 0x1424b3735: imul rax, qword ptr [rbp - 0x10]
    rax = t257;

    // 0x1424b373a: mov r8, qword ptr [rbp - 0x50]
    r8 = v7997;

    // 0x1424b374b: add r8, rax
    r8 = t258;

    // 0x1424b3756: mov r8, qword ptr [rbp - 0x68]
    r8 = v7861;

    // 0x1424b375a: sub r8, r14
    r8 = v9058;

    // 0x1424b375d: sub r8, rdx
    r8 = t259;

    // 0x1424b3760: sub r8, rcx
    r8 = t260;

    // 0x1424b3763: sub r8, r11
    r8 = t261;

    // 0x1424b3766: add r11, rcx
    r11 = t262;

    // 0x1424b3769: add rdx, r14
    rdx = v8839;

    // 0x1424b376c: mov rax, rbx
    rax = v8851;

    // 0x1424b376f: sub rax, r11
    rax = t263;

    // 0x1424b3772: add rdx, r11
    rdx = t264;

    // 0x1424b3775: imul r8, r13
    r8 = v9084;

    // 0x1424b3779: sub rax, r8
    rax = t265;

    // 0x1424b377c: add rdx, r8
    rdx = t266;

    // 0x1424b377f: imul rax, r10
    rax = t267;

    // 0x1424b3783: mov rbx, r10
    rbx = v8968;

    // 0x1424b3786: add rdx, rax
    rdx = t268;

    // 0x1424b3791: mov rax, qword ptr [rbp - 0x160]
    rax = v5088;

    // 0x1424b3798: mov rdx, qword ptr [rbp - 0x138]
    rdx = v6069;

    // 0x1424b37a2: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2792;

    // 0x1424b37b9: imul rcx, r9
    rcx = t269;

    // 0x1424b37bd: sub rdx, rcx
    rdx = t270;

    // 0x1424b37c0: mov r10, rdx
    r10 = v9207;

    // 0x1424b37cd: add rdx, r10
    rdx = t271;

    // 0x1424b37d0: add rcx, rax
    rcx = t272;

    // 0x1424b37dd: add rax, rcx
    rax = t273;

    // 0x1424b37e0: mov r10, qword ptr [rbp - 0x28]
    r10 = v6038;

    // 0x1424b37e8: add rax, rdx
    rax = v9237;

    // 0x1424b3800: add rax, qword ptr [rbp - 0x148]
    rax = t274;

    // 0x1424b3819: add rax, rdi
    rax = v9299;

    // 0x1424b381c: imul rax, qword ptr [rbp - 0x38]
    rax = v9301;

    // 0x1424b3831: imul rcx, r9
    rcx = t275;

    // 0x1424b3835: sub rdi, rcx
    rdi = t276;

    // 0x1424b3842: lea rdx, [rdi + r8]
    rdx = t277;

    // 0x1424b3846: imul rdx, qword ptr [rbp - 0x48]
    rdx = v9345;

    // 0x1424b384b: sub rdi, rdx
    rdi = t278;

    // 0x1424b3858: add r9, rdi
    r9 = t279;

    // 0x1424b385f: sub rdi, r9
    rdi = v9351;

    // 0x1424b386c: add r10, rdi
    r10 = t280;

    // 0x1424b386f: imul r10, r13
    r10 = v9383;

    // 0x1424b3873: sub rdi, r10
    rdi = t281;

    // 0x1424b3876: add rdi, r8
    rdi = t282;

    // 0x1424b3879: imul rdi, rbx
    rdi = t283;

    // 0x1424b387d: add rsi, qword ptr [rbp - 0xe8]
    rsi = v2959;

    // 0x1424b3887: add rsi, rcx
    rsi = t284;

    // 0x1424b388a: add rsi, rdx
    rsi = t285;

    // 0x1424b388d: add rsi, r9
    rsi = v9439;

    // 0x1424b3890: add rsi, r10
    rsi = t286;

    // 0x1424b3893: add rsi, rdi
    rsi = t287;

    // 0x1424b38a0: add rax, rsi
    rax = t288;

    // 0x1424b38a3: add rax, qword ptr [rbp - 0xd8]
    rax = t289;

    // 0x1424b38b1: pop rbp
    rbp = v2057;

    // 0x140426046: mov rsp, r12
    rsp = v8538;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8553;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8110;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8243;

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
    r9 = v8682;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8974;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9039;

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
    rdx = v9152;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v9521;

    // 0x14000b5b6: mov rax, rcx
    rax = v9515;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v9571;

    // 0x14000b5c6: imul r10, r8
    r10 = t290;

    // 0x14000b5ca: mov rbx, r10
    rbx = v9657;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t291;

    // 0x14000b5d1: mov rcx, r10
    rcx = v9657;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t292;

    // 0x14000b5d8: shr rbx, cl
    rbx = t293;

    // 0x14000b5e5: xor rbx, r10
    rbx = t294;

    // 0x14000b5e8: imul rbx, r8
    rbx = t295;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t296;

    // 0x14000b5ef: shl rax, 0x1a
    rax = t297;

    // 0x14000b5f3: or rax, r9
    rax = t298;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t299;

    // 0x14000b61a: xor rdi, rdx
    rdi = t300;

    // 0x14000b61d: xor rdi, rax
    rdi = t301;

    // 0x14000b620: imul rbx, rcx
    rbx = t302;

    // 0x14000b62b: sub rax, rbx
    rax = t303;

    // 0x14000b62e: mov rcx, rdi
    rcx = v9748;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x140478a09: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420dc43d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420dc44e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1424b242e: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424b243d: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xa0;
    *(uint8_t*)0x7fff001fed46 = 0xd4;
    *(uint8_t*)0x7fff001fed45 = 0xbd;
    *(uint8_t*)0x7fff001fed44 = 0x7;
    *(uint8_t*)0x7fff001fed43 = 0x95;
    *(uint8_t*)0x7fff001fed42 = 0x78;
    *(uint8_t*)0x7fff001fed41 = 0x85;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1424b2449: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t388;
    *(uint8_t*)0x7fff001fede6 = t389;
    *(uint8_t*)0x7fff001fede5 = t390;
    *(uint8_t*)0x7fff001fede4 = t391;
    *(uint8_t*)0x7fff001fede3 = t392;
    *(uint8_t*)0x7fff001fede2 = t393;
    *(uint8_t*)0x7fff001fede1 = t394;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x1424b2452: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t395;
    *(uint8_t*)0x7fff001fedce = t396;
    *(uint8_t*)0x7fff001fedcd = t397;
    *(uint8_t*)0x7fff001fedcc = t398;
    *(uint8_t*)0x7fff001fedcb = t399;
    *(uint8_t*)0x7fff001fedca = t400;
    *(uint8_t*)0x7fff001fedc9 = t401;
    *(uint64_t*)0x7fff001fedc8 = v2818;

    // 0x1424b245b: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v2831;

    // 0x1424b2467: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t402;
    *(uint8_t*)0x7fff001fedee = t403;
    *(uint8_t*)0x7fff001feded = t404;
    *(uint8_t*)0x7fff001fedec = t405;
    *(uint8_t*)0x7fff001fedeb = t406;
    *(uint8_t*)0x7fff001fedea = t407;
    *(uint8_t*)0x7fff001fede9 = t408;
    *(uint64_t*)0x7fff001fede8 = v2844;

    // 0x1424b2494: cmp r11, rax
    *(bytes<0>*)<sym> = 0x671efd26d4977456;

    // 0x1424b24aa: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t409;
    *(uint8_t*)0x7fff001feda6 = t410;
    *(uint8_t*)0x7fff001feda5 = t411;
    *(uint8_t*)0x7fff001feda4 = t412;
    *(uint8_t*)0x7fff001feda3 = t413;
    *(uint8_t*)0x7fff001feda2 = t414;
    *(uint8_t*)0x7fff001feda1 = t415;
    *(uint64_t*)0x7fff001feda0 = v2857;

    // 0x1424b24d2: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2938;

    // 0x1424b24ee: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t416;
    *(uint8_t*)0x7fff001fed86 = t417;
    *(uint8_t*)0x7fff001fed85 = t418;
    *(uint8_t*)0x7fff001fed84 = t419;
    *(uint8_t*)0x7fff001fed83 = t420;
    *(uint8_t*)0x7fff001fed82 = t421;
    *(uint8_t*)0x7fff001fed81 = t422;
    *(uint64_t*)0x7fff001fed80 = v2961;

    // 0x1424b24fd: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2974;

    // 0x1424b2509: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t423;
    *(uint8_t*)0x7fff001fedfe = t424;
    *(uint8_t*)0x7fff001fedfd = t425;
    *(uint8_t*)0x7fff001fedfc = t426;
    *(uint8_t*)0x7fff001fedfb = t427;
    *(uint8_t*)0x7fff001fedfa = t428;
    *(uint8_t*)0x7fff001fedf9 = t429;
    *(uint64_t*)0x7fff001fedf8 = v2987;

    // 0x1424b2515: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t430;
    *(uint8_t*)0x7fff001fedd6 = t431;
    *(uint8_t*)0x7fff001fedd5 = t432;
    *(uint8_t*)0x7fff001fedd4 = t433;
    *(uint8_t*)0x7fff001fedd3 = t434;
    *(uint8_t*)0x7fff001fedd2 = t435;
    *(uint8_t*)0x7fff001fedd1 = t436;
    *(uint64_t*)0x7fff001fedd0 = v3000;

    // 0x1424b2521: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t437;
    *(uint8_t*)0x7fff001fed96 = t438;
    *(uint8_t*)0x7fff001fed95 = t439;
    *(uint8_t*)0x7fff001fed94 = t440;
    *(uint8_t*)0x7fff001fed93 = t441;
    *(uint8_t*)0x7fff001fed92 = t442;
    *(uint8_t*)0x7fff001fed91 = t443;
    *(uint64_t*)0x7fff001fed90 = v3013;

    // 0x1424b2530: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t444;
    *(uint8_t*)0x7fff001fedc6 = t445;
    *(uint8_t*)0x7fff001fedc5 = t446;
    *(uint8_t*)0x7fff001fedc4 = t447;
    *(uint8_t*)0x7fff001fedc3 = t448;
    *(uint8_t*)0x7fff001fedc2 = t449;
    *(uint8_t*)0x7fff001fedc1 = t450;
    *(uint64_t*)0x7fff001fedc0 = v3026;

    // 0x1424b253c: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t451;
    *(uint8_t*)0x7fff001fecb6 = t452;
    *(uint8_t*)0x7fff001fecb5 = t453;
    *(uint8_t*)0x7fff001fecb4 = t454;
    *(uint8_t*)0x7fff001fecb3 = t455;
    *(uint8_t*)0x7fff001fecb2 = t456;
    *(uint8_t*)0x7fff001fecb1 = t457;
    *(uint64_t*)0x7fff001fecb0 = v3039;

    // 0x1424b254a: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3054;

    // 0x1424b2577: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v2889;

    // 0x1424b2582: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2959;

    // 0x1424b2602: cmp r9, r14
    *(bytes<0>*)<sym> = 0x21b3b2bdb4d6561;

    // 0x1424b2605: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1424b2615: cmp r9, r14
    *(bytes<0>*)<sym> = 0x21b3b2bdb4d6562;

    // 0x1424b261e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3275;

    // 0x1424b262e: cmp r9, r14
    *(bytes<0>*)<sym> = 0x24920c1134528a4e;

    // 0x1424b2634: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3307;

    // 0x1424b2642: cmp r9, r14
    *(bytes<0>*)<sym> = 0x24920c1134528a4d;

    // 0x1424b2657: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2957;

    // 0x1424b266e: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v3205;

    // 0x1424b26b6: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x1424b26f0: cmp r9, r13
    *(bytes<0>*)<sym> = 0xfffffffb91c0a1c8;

    // 0x1424b2710: cmp r12, r13
    *(bytes<0>*)<sym> = 0xa4da99cb8;

    // 0x1424b2718: cmp r12, r15
    *(bytes<0>*)<sym> = 0x98523870;

    // 0x1424b272f: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0xb0;
    *(uint8_t*)0x7fff001fecce = 0x1e;
    *(uint8_t*)0x7fff001feccd = 0xd7;
    *(uint8_t*)0x7fff001feccc = 0x1e;
    *(uint8_t*)0x7fff001feccb = 0x23;
    *(uint8_t*)0x7fff001fecca = 0x96;
    *(uint8_t*)0x7fff001fecc9 = 0xc2;
    *(uint64_t*)0x7fff001fecc8 = v3636;

    // 0x1424b27dd: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3847;

    // 0x1424b2811: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0xf7;
    *(uint8_t*)0x7fff001fece6 = 0x22;
    *(uint8_t*)0x7fff001fece5 = 0xaa;
    *(uint8_t*)0x7fff001fece4 = 0xcd;
    *(uint8_t*)0x7fff001fece3 = 0xc0;
    *(uint8_t*)0x7fff001fece2 = 0x4;
    *(uint8_t*)0x7fff001fece1 = 0x35;
    *(uint64_t*)0x7fff001fece0 = v3903;

    // 0x1424b282c: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b2835: cmp r12, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b2848: mov qword ptr [rax + r10], rsi
    *(uint8_t*)0x7fff001fecaf = t458;
    *(uint8_t*)0x7fff001fecae = t459;
    *(uint8_t*)0x7fff001fecad = t460;
    *(uint8_t*)0x7fff001fecac = t461;
    *(uint8_t*)0x7fff001fecab = t462;
    *(uint8_t*)0x7fff001fecaa = t463;
    *(uint8_t*)0x7fff001feca9 = t464;
    *(uint64_t*)0x7fff001feca8 = v3989;

    // 0x1424b28d0: cmp rax, r10
    *(bytes<0>*)<sym> = 0x462fd150000000;

    // 0x1424b28d9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x1d882980000000;

    // 0x1424b28ef: mov dword ptr [rax + rcx], r11d
    *(uint8_t*)0x7fff001fecab = 0xbf;
    *(uint8_t*)0x7fff001fecaa = 0xfb;
    *(uint8_t*)0x7fff001feca9 = 0x9c;
    *(uint32_t*)0x7fff001feca8 = 0xbffb9c38;

    // 0x1424b299b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b29a1: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x4d8064;

    // 0x1424b29da: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b29f1: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xb324b;

    // 0x1424b29f8: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = v3992;
    *(uint8_t*)0x7fff001fedf6 = v3993;
    *(uint8_t*)0x7fff001fedf5 = v3994;
    *(uint8_t*)0x7fff001fedf4 = v3995;
    *(uint8_t*)0x7fff001fedf3 = v4225;
    *(uint8_t*)0x7fff001fedf2 = v4226;
    *(uint8_t*)0x7fff001fedf1 = v4227;
    *(uint64_t*)0x7fff001fedf0 = v4623;

    // 0x1424b2a1e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x84;
    *(uint8_t*)0x7fff001fecde = 0x3e;
    *(uint8_t*)0x7fff001fecdd = 0x5;
    *(uint8_t*)0x7fff001fecdc = 0x99;
    *(uint8_t*)0x7fff001fecdb = 0x25;
    *(uint8_t*)0x7fff001fecda = 0xcd;
    *(uint8_t*)0x7fff001fecd9 = 0x80;
    *(uint64_t*)0x7fff001fecd8 = v4676;

    // 0x1424b2a25: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0xbd;
    *(uint8_t*)0x7fff001fecf6 = 0x1;
    *(uint8_t*)0x7fff001fecf5 = 0x15;
    *(uint8_t*)0x7fff001fecf4 = 0x8c;
    *(uint8_t*)0x7fff001fecf3 = 0xe3;
    *(uint8_t*)0x7fff001fecf2 = 0xb5;
    *(uint8_t*)0x7fff001fecf1 = 0x8d;
    *(uint64_t*)0x7fff001fecf0 = v4253;

    // 0x1424b2a32: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4707;

    // 0x1424b2a8e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t465;
    *(uint8_t*)0x7fff001fed06 = t466;
    *(uint8_t*)0x7fff001fed05 = t467;
    *(uint8_t*)0x7fff001fed04 = t468;
    *(uint8_t*)0x7fff001fed03 = t469;
    *(uint8_t*)0x7fff001fed02 = t470;
    *(uint8_t*)0x7fff001fed01 = t471;
    *(uint64_t*)0x7fff001fed00 = v4829;

    // 0x1424b2b72: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x71;
    *(uint8_t*)0x7fff001fecd6 = 0x91;
    *(uint8_t*)0x7fff001fecd5 = 0xba;
    *(uint8_t*)0x7fff001fecd4 = 0xee;
    *(uint8_t*)0x7fff001fecd3 = 0x32;
    *(uint8_t*)0x7fff001fecd2 = 0xfe;
    *(uint8_t*)0x7fff001fecd1 = 0x11;
    *(uint64_t*)0x7fff001fecd0 = v5088;

    // 0x1424b2bca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x818242fb6546f534;

    // 0x1424b2bff: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v5253;

    // 0x1424b2ccd: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5496;

    // 0x1424b2d13: and r9d, ebx
    *(bytes<0>*)<sym> = t472;

    // 0x1424b2d16: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t473;
    *(uint8_t*)0x7fff001fedb6 = t474;
    *(uint8_t*)0x7fff001fedb5 = t475;
    *(uint8_t*)0x7fff001fedb4 = t476;
    *(uint8_t*)0x7fff001fedb3 = t477;
    *(uint8_t*)0x7fff001fedb2 = t478;
    *(uint8_t*)0x7fff001fedb1 = t479;
    *(uint64_t*)0x7fff001fedb0 = v5587;

    // 0x1424b2d24: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t480;
    *(uint8_t*)0x7fff001fecee = t481;
    *(uint8_t*)0x7fff001feced = t482;
    *(uint8_t*)0x7fff001fecec = t483;
    *(uint8_t*)0x7fff001feceb = t484;
    *(uint8_t*)0x7fff001fecea = t485;
    *(uint8_t*)0x7fff001fece9 = t486;
    *(uint64_t*)0x7fff001fece8 = v5616;

    // 0x1424b2e0c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5884;

    // 0x1424b2e57: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x159643269fcc0003;

    // 0x1424b2e8f: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6038;

    // 0x1424b2e9d: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0x72;
    *(uint8_t*)0x7fff001fecfe = 0x42;
    *(uint8_t*)0x7fff001fecfd = 0x19;
    *(uint8_t*)0x7fff001fecfc = 0x18;
    *(uint8_t*)0x7fff001fecfb = 0xd5;
    *(uint8_t*)0x7fff001fecfa = 0xfe;
    *(uint8_t*)0x7fff001fecf9 = 0x3c;
    *(uint64_t*)0x7fff001fecf8 = v6069;

    // 0x1424b2f8c: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6339;

    // 0x1424b2fda: cmp r14, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1424b3005: movzx ecx, bl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x1424b300b: and ebx, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x1424b300d: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t491;
    *(uint8_t*)0x7fff001fee16 = t492;
    *(uint8_t*)0x7fff001fee15 = t493;
    *(uint8_t*)0x7fff001fee14 = t494;
    *(uint8_t*)0x7fff001fee13 = t495;
    *(uint8_t*)0x7fff001fee12 = t496;
    *(uint8_t*)0x7fff001fee11 = t497;
    *(uint64_t*)0x7fff001fee10 = v6498;

    // 0x1424b3052: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t498;
    *(uint8_t*)0x7fff001fed5e = t499;
    *(uint8_t*)0x7fff001fed5d = t500;
    *(uint8_t*)0x7fff001fed5c = t501;
    *(uint8_t*)0x7fff001fed5b = t502;
    *(uint8_t*)0x7fff001fed5a = t503;
    *(uint8_t*)0x7fff001fed59 = t504;
    *(uint64_t*)0x7fff001fed58 = v6606;

    // 0x1424b3080: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xea;
    *(uint8_t*)0x7fff001fed0e = 0x79;
    *(uint8_t*)0x7fff001fed0d = 0xa9;
    *(uint8_t*)0x7fff001fed0c = 0x38;
    *(uint8_t*)0x7fff001fed0b = 0x74;
    *(uint8_t*)0x7fff001fed0a = 0x79;
    *(uint8_t*)0x7fff001fed09 = 0xdc;
    *(uint64_t*)0x7fff001fed08 = v6647;

    // 0x1424b30ab: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t505;
    *(uint8_t*)0x7fff001fed26 = t506;
    *(uint8_t*)0x7fff001fed25 = t507;
    *(uint8_t*)0x7fff001fed24 = t508;
    *(uint8_t*)0x7fff001fed23 = t509;
    *(uint8_t*)0x7fff001fed22 = t510;
    *(uint8_t*)0x7fff001fed21 = t511;
    *(uint64_t*)0x7fff001fed20 = v6713;

    // 0x1424b30e3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t512;
    *(uint8_t*)0x7fff001fee1e = t513;
    *(uint8_t*)0x7fff001fee1d = t514;
    *(uint8_t*)0x7fff001fee1c = t515;
    *(uint8_t*)0x7fff001fee1b = t516;
    *(uint8_t*)0x7fff001fee1a = t517;
    *(uint8_t*)0x7fff001fee19 = t518;
    *(uint64_t*)0x7fff001fee18 = v6771;

    // 0x1424b30ea: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t519;
    *(uint8_t*)0x7fff001fed2e = t520;
    *(uint8_t*)0x7fff001fed2d = t521;
    *(uint8_t*)0x7fff001fed2c = t522;
    *(uint8_t*)0x7fff001fed2b = t523;
    *(uint8_t*)0x7fff001fed2a = t524;
    *(uint8_t*)0x7fff001fed29 = t525;
    *(uint64_t*)0x7fff001fed28 = v6790;

    // 0x1424b3128: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6867;

    // 0x1424b3164: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6941;

    // 0x1424b316f: lea ecx, [rbx + r9]
    *(bytes<0>*)<sym> = t526;

    // 0x1424b3180: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t527;
    *(uint8_t*)0x7fff001fed16 = t528;
    *(uint8_t*)0x7fff001fed15 = t529;
    *(uint8_t*)0x7fff001fed14 = t530;
    *(uint8_t*)0x7fff001fed13 = t531;
    *(uint8_t*)0x7fff001fed12 = t532;
    *(uint8_t*)0x7fff001fed11 = t533;
    *(uint64_t*)0x7fff001fed10 = v6981;

    // 0x1424b318b: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t534;
    *(uint8_t*)0x7fff001fede6 = t535;
    *(uint8_t*)0x7fff001fede5 = t536;
    *(uint8_t*)0x7fff001fede4 = t537;
    *(uint8_t*)0x7fff001fede3 = t538;
    *(uint8_t*)0x7fff001fede2 = t539;
    *(uint8_t*)0x7fff001fede1 = t540;
    *(uint64_t*)0x7fff001fede0 = v7002;

    // 0x1424b3194: mov qword ptr [rbp - 0x100], r13
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7021;

    // 0x1424b31a3: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x1a;

    // 0x1424b31ac: mov eax, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x1424b31af: and eax, r13d
    *(bytes<0>*)<sym> = t541;

    // 0x1424b31b2: and ecx, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x1424b31b5: and ebx, r13d
    *(bytes<0>*)<sym> = t542;

    // 0x1424b31bb: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t543;
    *(uint8_t*)0x7fff001fed6e = t544;
    *(uint8_t*)0x7fff001fed6d = t545;
    *(uint8_t*)0x7fff001fed6c = t546;
    *(uint8_t*)0x7fff001fed6b = t547;
    *(uint8_t*)0x7fff001fed6a = t548;
    *(uint8_t*)0x7fff001fed69 = t549;
    *(uint64_t*)0x7fff001fed68 = v7079;

    // 0x1424b31c9: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t550;
    *(uint8_t*)0x7fff001fed66 = t551;
    *(uint8_t*)0x7fff001fed65 = t552;
    *(uint8_t*)0x7fff001fed64 = t553;
    *(uint8_t*)0x7fff001fed63 = t554;
    *(uint8_t*)0x7fff001fed62 = t555;
    *(uint8_t*)0x7fff001fed61 = t556;
    *(uint64_t*)0x7fff001fed60 = v7101;

    // 0x1424b31d5: and ebx, esi
    *(bytes<0>*)<sym> = t557;

    // 0x1424b31d7: mov dword ptr [rbp - 0xb4], ebx
    *(uint8_t*)0x7fff001fed7f = t558;
    *(uint8_t*)0x7fff001fed7e = t559;
    *(uint8_t*)0x7fff001fed7d = t560;
    *(uint8_t*)0x7fff001fed7c = t561;
    *(uint32_t*)0x7fff001fed7c = v7121;

    // 0x1424b31df: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b31e4: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v7151;

    // 0x1424b31ed: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b3219: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7215;

    // 0x1424b322a: cmp qword ptr [rbp - 0xf8], r11
    *(bytes<0>*)<sym> = v6867;

    // 0x1424b3240: cmp rsi, r11
    *(bytes<0>*)<sym> = v7211;

    // 0x1424b326e: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7368;

    // 0x1424b327a: mov dword ptr [rbp - 0xb8], r13d
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint8_t*)0x7fff001fed78 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1424b3292: lea r10d, [r12 + rax]
    *(bytes<0>*)<sym> = t562;

    // 0x1424b32a7: and r11d, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1424b32b8: and r10d, eax
    *(bytes<0>*)<sym> = t563;

    // 0x1424b32bb: cmp dword ptr [rbp - 0xb4], r10d
    *(bytes<0>*)<sym> = t564;

    // 0x1424b32c9: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b32da: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b32e0: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1424b3309: movzx eax, cl
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x1424b3326: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t567;
    *(uint8_t*)0x7fff001fedd6 = t568;
    *(uint8_t*)0x7fff001fedd5 = t569;
    *(uint8_t*)0x7fff001fedd4 = t570;
    *(uint8_t*)0x7fff001fedd3 = t571;
    *(uint8_t*)0x7fff001fedd2 = t572;
    *(uint8_t*)0x7fff001fedd1 = t573;
    *(uint64_t*)0x7fff001fedd0 = v7647;

    // 0x1424b333c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = t574;
    *(uint8_t*)0x7fff001ff00e = t575;
    *(uint8_t*)0x7fff001ff00d = t576;
    *(uint8_t*)0x7fff001ff00c = t577;
    *(uint8_t*)0x7fff001ff00b = t578;
    *(uint8_t*)0x7fff001ff00a = t579;
    *(uint8_t*)0x7fff001ff009 = t580;
    *(uint64_t*)0x7fff001ff008 = v7669;

    // 0x1424b337f: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t581;
    *(uint8_t*)0x7fff001fee1e = t582;
    *(uint8_t*)0x7fff001fee1d = t583;
    *(uint8_t*)0x7fff001fee1c = t584;
    *(uint8_t*)0x7fff001fee1b = t585;
    *(uint8_t*)0x7fff001fee1a = t586;
    *(uint8_t*)0x7fff001fee19 = t587;
    *(uint64_t*)0x7fff001fee18 = v7756;

    // 0x1424b3424: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7953;

    // 0x1424b3439: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x8;
    *(uint8_t*)0x7fff001fedc6 = 0x5a;
    *(uint8_t*)0x7fff001fedc5 = 0x37;
    *(uint8_t*)0x7fff001fedc4 = 0xab;
    *(uint8_t*)0x7fff001fedc3 = 0x1e;
    *(uint8_t*)0x7fff001fedc2 = 0x6c;
    *(uint8_t*)0x7fff001fedc1 = 0x9f;
    *(uint64_t*)0x7fff001fedc0 = v7977;

    // 0x1424b3448: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x8;
    *(uint8_t*)0x7fff001fede6 = 0x5a;
    *(uint8_t*)0x7fff001fede5 = 0xb7;
    *(uint8_t*)0x7fff001fede4 = 0xaa;
    *(uint8_t*)0x7fff001fede3 = 0x1e;
    *(uint8_t*)0x7fff001fede2 = 0x8c;
    *(uint8_t*)0x7fff001fede1 = 0x8f;
    *(uint64_t*)0x7fff001fede0 = v7997;

    // 0x1424b3494: or ecx, eax
    *(bytes<0>*)<sym> = t588;

    // 0x1424b3496: add eax, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1424b3498: neg ecx
    *(bytes<0>*)<sym> = t590;

    // 0x1424b349a: lea r11d, [rsi + rcx]
    *(bytes<0>*)<sym> = t591;

    // 0x1424b349e: add r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t592;

    // 0x1424b34aa: and eax, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x1424b34ac: and r11d, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x1424b34bf: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t595;
    *(uint8_t*)0x7fff001fedce = t596;
    *(uint8_t*)0x7fff001fedcd = t597;
    *(uint8_t*)0x7fff001fedcc = t598;
    *(uint8_t*)0x7fff001fedcb = t599;
    *(uint8_t*)0x7fff001fedca = t600;
    *(uint8_t*)0x7fff001fedc9 = t601;
    *(uint64_t*)0x7fff001fedc8 = v7861;

    // 0x1424b34cf: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t602;
    *(uint8_t*)0x7fff001fee26 = t603;
    *(uint8_t*)0x7fff001fee25 = t604;
    *(uint8_t*)0x7fff001fee24 = t605;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
    *(uint64_t*)0x7fff001fee20 = v8221;

    // 0x1424b34f4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t606;
    *(uint8_t*)0x7fff001fed86 = t607;
    *(uint8_t*)0x7fff001fed85 = t608;
    *(uint8_t*)0x7fff001fed84 = t609;
    *(uint8_t*)0x7fff001fed83 = t610;
    *(uint8_t*)0x7fff001fed82 = t611;
    *(uint8_t*)0x7fff001fed81 = t612;
    *(uint64_t*)0x7fff001fed80 = v8271;

    // 0x1424b3509: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t613;
    *(uint8_t*)0x7fff001fed9e = t614;
    *(uint8_t*)0x7fff001fed9d = t615;
    *(uint8_t*)0x7fff001fed9c = t616;
    *(uint8_t*)0x7fff001fed9b = t617;
    *(uint8_t*)0x7fff001fed9a = t618;
    *(uint8_t*)0x7fff001fed99 = t619;
    *(uint64_t*)0x7fff001fed98 = v8296;

    // 0x1424b3528: cmp dword ptr [rbp - 0xc8], eax
    *(bytes<0>*)<sym> = t620;

    // 0x1424b3534: cmp r11d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x1424b353b: mov eax, ecx
    *(bytes<0>*)<sym> = t622;

    // 0x1424b353d: sub eax, r15d
    *(bytes<0>*)<sym> = t623;

    // 0x1424b3551: and edx, 0xf
    *(bytes<0>*)<sym> = t624;

    // 0x1424b3580: add ecx, r8d
    *(bytes<0>*)<sym> = t625;

    // 0x1424b3583: cmp eax, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x1424b358b: sub r14d, r12d
    *(bytes<0>*)<sym> = t627;

    // 0x1424b358e: cmp r14d, r15d
    *(bytes<0>*)<sym> = t628;

    // 0x1424b359b: cmp ecx, r8d
    *(bytes<0>*)<sym> = t629;

    // 0x1424b35ac: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v8540;

    // 0x1424b35b4: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t637;
    *(uint8_t*)0x7fff001fee4e = t638;
    *(uint8_t*)0x7fff001fee4d = t639;
    *(uint8_t*)0x7fff001fee4c = t640;
    *(uint8_t*)0x7fff001fee4b = t641;
    *(uint8_t*)0x7fff001fee4a = t642;
    *(uint8_t*)0x7fff001fee49 = t643;
    *(uint64_t*)0x7fff001fee48 = v8553;

    // 0x1424b35b9: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t644;
    *(uint8_t*)0x7fff001fee76 = t645;
    *(uint8_t*)0x7fff001fee75 = t646;
    *(uint8_t*)0x7fff001fee74 = t647;
    *(uint8_t*)0x7fff001fee73 = t648;
    *(uint8_t*)0x7fff001fee72 = t649;
    *(uint8_t*)0x7fff001fee71 = t650;
    *(uint64_t*)0x7fff001fee70 = v8110;

    // 0x1424b35be: mov qword ptr [r12 + 0x48], r13
    *(uint8_t*)0x7fff001fee8f = t651;
    *(uint8_t*)0x7fff001fee8e = t652;
    *(uint8_t*)0x7fff001fee8d = t653;
    *(uint8_t*)0x7fff001fee8c = t654;
    *(uint8_t*)0x7fff001fee8b = t655;
    *(uint8_t*)0x7fff001fee8a = t656;
    *(uint8_t*)0x7fff001fee89 = t657;
    *(uint64_t*)0x7fff001fee88 = v8243;

    // 0x1424b35d7: movzx eax, r15b
    *(bytes<0>*)<sym> = t658;
    *(bytes<0>*)<sym> = t659;

    // 0x1424b3608: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t660;
    *(uint8_t*)0x7fff001fef2e = t661;
    *(uint8_t*)0x7fff001fef2d = t662;
    *(uint8_t*)0x7fff001fef2c = t663;
    *(uint8_t*)0x7fff001fef2b = t664;
    *(uint8_t*)0x7fff001fef2a = t665;
    *(uint8_t*)0x7fff001fef29 = t666;
    *(uint64_t*)0x7fff001fef28 = v8682;

    // 0x1424b370b: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t667;
    *(uint8_t*)0x7fff001fef36 = t668;
    *(uint8_t*)0x7fff001fef35 = t669;
    *(uint8_t*)0x7fff001fef34 = t670;
    *(uint8_t*)0x7fff001fef33 = t671;
    *(uint8_t*)0x7fff001fef32 = t672;
    *(uint8_t*)0x7fff001fef31 = t673;
    *(uint64_t*)0x7fff001fef30 = v8974;

    // 0x1424b374e: mov qword ptr [r12 + 0x120], r8
    *(uint8_t*)0x7fff001fef67 = t674;
    *(uint8_t*)0x7fff001fef66 = t675;
    *(uint8_t*)0x7fff001fef65 = t676;
    *(uint8_t*)0x7fff001fef64 = t677;
    *(uint8_t*)0x7fff001fef63 = t678;
    *(uint8_t*)0x7fff001fef62 = t679;
    *(uint8_t*)0x7fff001fef61 = t680;
    *(uint64_t*)0x7fff001fef60 = v9039;

    // 0x1424b3789: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t681;
    *(uint8_t*)0x7fff001fefb6 = t682;
    *(uint8_t*)0x7fff001fefb5 = t683;
    *(uint8_t*)0x7fff001fefb4 = t684;
    *(uint8_t*)0x7fff001fefb3 = t685;
    *(uint8_t*)0x7fff001fefb2 = t686;
    *(uint8_t*)0x7fff001fefb1 = t687;
    *(uint64_t*)0x7fff001fefb0 = v9152;

    // 0x1424b37eb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t688;
    *(uint8_t*)0x7fff001fefde = t689;
    *(uint8_t*)0x7fff001fefdd = t690;
    *(uint8_t*)0x7fff001fefdc = t691;
    *(uint8_t*)0x7fff001fefdb = t692;
    *(uint8_t*)0x7fff001fefda = t693;
    *(uint8_t*)0x7fff001fefd9 = t694;
    *(uint64_t*)0x7fff001fefd8 = v9251;

    // 0x1424b3807: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t695;
    *(uint8_t*)0x7fff001fefe6 = t696;
    *(uint8_t*)0x7fff001fefe5 = t697;
    *(uint8_t*)0x7fff001fefe4 = t698;
    *(uint8_t*)0x7fff001fefe3 = t699;
    *(uint8_t*)0x7fff001fefe2 = t700;
    *(uint8_t*)0x7fff001fefe1 = t701;
    *(uint64_t*)0x7fff001fefe0 = v9280;

    // 0x140426049: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x60;
    *(uint64_t*)0x7fff001fee38 = 0x14042604e;

    // 0x140426056: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x60;
    *(uint64_t*)0x7fff001feff8 = 0x14042605a;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t702;
    *(uint8_t*)0x7fff001feff6 = t703;
    *(uint8_t*)0x7fff001feff5 = t704;
    *(uint8_t*)0x7fff001feff4 = t705;
    *(uint8_t*)0x7fff001feff3 = t706;
    *(uint8_t*)0x7fff001feff2 = t707;
    *(uint8_t*)0x7fff001feff1 = t708;
    *(uint64_t*)0x7fff001feff0 = v9527;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t709;
    *(uint8_t*)0x7fff001fefee = t710;
    *(uint8_t*)0x7fff001fefed = t711;
    *(uint8_t*)0x7fff001fefec = t712;
    *(uint8_t*)0x7fff001fefeb = t713;
    *(uint8_t*)0x7fff001fefea = t714;
    *(uint8_t*)0x7fff001fefe9 = t715;
    *(uint64_t*)0x7fff001fefe8 = v9535;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = t716;
    *(uint8_t*)0x7fff001fefe6 = t717;
    *(uint8_t*)0x7fff001fefe5 = t718;
    *(uint8_t*)0x7fff001fefe4 = t719;
    *(uint8_t*)0x7fff001fefe3 = t720;
    *(uint8_t*)0x7fff001fefe2 = t721;
    *(uint8_t*)0x7fff001fefe1 = t722;
    *(uint64_t*)0x7fff001fefe0 = v9567;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t723;
    *(uint8_t*)0x7fff001fefde = t724;
    *(uint8_t*)0x7fff001fefdd = t725;
    *(uint8_t*)0x7fff001fefdc = t726;
    *(uint8_t*)0x7fff001fefdb = t727;
    *(uint8_t*)0x7fff001fefda = t728;
    *(uint8_t*)0x7fff001fefd9 = t729;
    *(uint64_t*)0x7fff001fefd8 = v9565;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001ff047 = t730;
    *(uint8_t*)0x7fff001ff046 = t731;
    *(uint8_t*)0x7fff001ff045 = t732;
    *(uint8_t*)0x7fff001ff044 = t733;
    *(uint8_t*)0x7fff001ff043 = t734;
    *(uint8_t*)0x7fff001ff042 = t735;
    *(uint8_t*)0x7fff001ff041 = t736;
    *(uint64_t*)0x7fff001ff040 = v9713;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0xaf009480a6083008: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t737;
    *(uint8_t*)0xaf009480a6083008 = t737;

    // 0xaf009480a608300a: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t738;
    *(uint8_t*)0xaf009480a6083008 = t738;

    // 0xaf009480a608300c: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t739;
    *(uint8_t*)0xaf009480a6083008 = t739;

    // 0xaf009480a608300e: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t740;
    *(uint8_t*)0xaf009480a6083008 = t740;

    // 0xaf009480a6083010: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t741;
    *(uint8_t*)0xaf009480a6083008 = t741;

    // 0xaf009480a6083012: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t742;
    *(uint8_t*)0xaf009480a6083008 = t742;

    // 0xaf009480a6083014: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t743;
    *(uint8_t*)0xaf009480a6083008 = t743;

    // 0xaf009480a6083016: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t744;
    *(uint8_t*)0xaf009480a6083008 = t744;

    // 0xaf009480a6083018: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t745;
    *(uint8_t*)0xaf009480a6083008 = t745;

    // 0xaf009480a608301a: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t746;
    *(uint8_t*)0xaf009480a6083008 = t746;

    // 0xaf009480a608301c: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t747;
    *(uint8_t*)0xaf009480a6083008 = t747;

    // 0xaf009480a608301e: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t748;
    *(uint8_t*)0xaf009480a6083008 = t748;

    // 0xaf009480a6083020: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t749;
    *(uint8_t*)0xaf009480a6083008 = t749;

    // 0xaf009480a6083022: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t750;
    *(uint8_t*)0xaf009480a6083008 = t750;

    // 0xaf009480a6083024: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t751;
    *(uint8_t*)0xaf009480a6083008 = t751;

    // 0xaf009480a6083026: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t752;
    *(uint8_t*)0xaf009480a6083008 = t752;

    // 0xaf009480a6083028: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t753;
    *(uint8_t*)0xaf009480a6083008 = t753;

    // 0xaf009480a608302a: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t754;
    *(uint8_t*)0xaf009480a6083008 = t754;

    // 0xaf009480a608302c: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t755;
    *(uint8_t*)0xaf009480a6083008 = t755;

    // 0xaf009480a608302e: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t756;
    *(uint8_t*)0xaf009480a6083008 = t756;

    // 0xaf009480a6083030: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t757;
    *(uint8_t*)0xaf009480a6083008 = t757;

    // 0xaf009480a6083032: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t758;
    *(uint8_t*)0xaf009480a6083008 = t758;

    // 0xaf009480a6083034: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t759;
    *(uint8_t*)0xaf009480a6083008 = t759;

    // 0xaf009480a6083036: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t760;
    *(uint8_t*)0xaf009480a6083008 = t760;

    // 0xaf009480a6083038: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t761;
    *(uint8_t*)0xaf009480a6083008 = t761;

    // 0xaf009480a608303a: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t762;
    *(uint8_t*)0xaf009480a6083008 = t762;

    // 0xaf009480a608303c: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t763;
    *(uint8_t*)0xaf009480a6083008 = t763;

    // 0xaf009480a608303e: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t764;
    *(uint8_t*)0xaf009480a6083008 = t764;

    // 0xaf009480a6083040: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t765;
    *(uint8_t*)0xaf009480a6083008 = t765;

    // 0xaf009480a6083042: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t766;
    *(uint8_t*)0xaf009480a6083008 = t766;

    // 0xaf009480a6083044: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t767;
    *(uint8_t*)0xaf009480a6083008 = t767;

    // 0xaf009480a6083046: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t768;
    *(uint8_t*)0xaf009480a6083008 = t768;

    // 0xaf009480a6083048: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t769;
    *(uint8_t*)0xaf009480a6083008 = t769;

    // 0xaf009480a608304a: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t770;
    *(uint8_t*)0xaf009480a6083008 = t770;

    // 0xaf009480a608304c: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t771;
    *(uint8_t*)0xaf009480a6083008 = t771;

    // 0xaf009480a608304e: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t772;
    *(uint8_t*)0xaf009480a6083008 = t772;

    // 0xaf009480a6083050: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t773;
    *(uint8_t*)0xaf009480a6083008 = t773;

    // 0xaf009480a6083052: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t774;
    *(uint8_t*)0xaf009480a6083008 = t774;

    // 0xaf009480a6083054: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t775;
    *(uint8_t*)0xaf009480a6083008 = t775;

    // 0xaf009480a6083056: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t776;
    *(uint8_t*)0xaf009480a6083008 = t776;

    // 0xaf009480a6083058: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t777;
    *(uint8_t*)0xaf009480a6083008 = t777;

    // 0xaf009480a608305a: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t778;
    *(uint8_t*)0xaf009480a6083008 = t778;

    // 0xaf009480a608305c: add byte ptr [rax], al
    *(uint8_t*)0xaf009480a6083008 = t779;
    *(uint8_t*)0xaf009480a6083008 = t779;
```
