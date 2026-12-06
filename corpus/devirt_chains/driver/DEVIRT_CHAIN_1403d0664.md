# Devirtualized pseudocode — chain driver_1403d0664

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d0664` |
| seed | `0xec823071f04fcc46` |
| insns_emulated | `3864` |
| expected_insns | `1341` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x133a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1250 |
| raw mem_writes | 6339 |
| stmts after lifting | 2751 |
| constant-only writes before fold | 1559 |
| constant-only writes after fold  | 1559 |
| byte-stores coalesced | 148 |
| stmts killed by DCE | 912 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x53525649
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x133c
```

## CSE common sub-expressions

```
    t1 = (v2811 - v2805)
    t2 = (v3170 - v2805)
    t3 = (v3183 - v3118)
    t4 = (v3118 + v2805)
    t5 = (v4101 & v4086)
    t6 = (v4088 >> 0x1e)
    t7 = (v4121 & v4086)
    t8 = (v4278 & v4276)
    t9 = (v4245 & v4276)
   t10 = (v4226 >> 0x24)
   t11 = (v4357 >> 0x3c)
   t12 = (v4492 >> 0x23)
   t13 = zext<?>(v4523)
   t14 = (v4247 & v4555)
   t15 = (v4572 << 0x24)
   t16 = (v4580 | v4557)
   t17 = (v4609 - v4587)
   t18 = (v4624 + v4616)
   t19 = (v4640 - v4587)
   t20 = (v5180 ^ v5176)
   t21 = (v5182 * v5176)
   t22 = (v5193 >> 0x3c)
   t23 = (v5202 >> 0x20)
   t24 = (v5204 >> (zext<64>(extract<7:0>(v5195)) & 0x3f))
   t25 = (v5211 ^ v5189)
   t26 = (v5227 ^ v5225)
   t27 = (v5229 * v5225)
   t28 = (v5240 >> 0x3c)
   t29 = (v5249 >> 0x20)
   t30 = (v5251 >> (zext<64>(extract<7:0>(v5242)) & 0x3f))
   t31 = (v5218 * v5176)
   t32 = (v5258 ^ v5236)
   t33 = (v5269 * v5225)
   t34 = (v5265 ^ v5276)
   t35 = (v5289 ^ v5287)
   t36 = (v5293 * v5287)
   t37 = (v5304 >> 0x3c)
   t38 = (v5313 >> 0x20)
   t39 = (v5315 >> (zext<64>(extract<7:0>(v5306)) & 0x3f))
   t40 = (v5329 ^ v5280)
   t41 = (v5322 ^ v5300)
   t42 = (v5338 * v5287)
   t43 = (v5345 ^ v5276)
   t44 = (v5356 ^ v5349)
   t45 = (v5365 - v5367)
   t46 = (v5358 | v5331)
   t47 = concat(0x0, ((v5527 == 1) ? 0x1 : 0x0))
   t48 = (v5533 ^ v5531)
   t49 = (v5535 * v5531)
   t50 = (v5546 >> 0x3c)
   t51 = (v5555 >> 0x20)
   t52 = (v5557 >> (zext<64>(extract<7:0>(v5548)) & 0x3f))
   t53 = (v5564 ^ v5542)
   t54 = (v5571 * v5531)
   t55 = (v5578 ^ v5276)
   t56 = concat(0x0, ((v5604 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v5684)
   t58 = zext<?>(v5692)
   t59 = (v5507 * v5693)
   t60 = (v5897 - v5882)
   t61 = concat(extract<63:8>(v5693), 0x0)
   t62 = (v5920 + v5882)
   t63 = (v6128 - v6120)
   t64 = (v6138 + v6130)
   t65 = -(v6373)
   t66 = (v6383 - v6152)
   t67 = (v6623 + v6613)
   t68 = (v6659 + v6651)
   t69 = (v6673 ^ v6669)
   t70 = (v6675 * v6669)
   t71 = (v6686 >> 0x3c)
   t72 = (v6695 >> 0x20)
   t73 = (v6697 >> (zext<64>(extract<7:0>(v6688)) & 0x3f))
   t74 = (v6713 ^ v6711)
   t75 = (v6715 * v6711)
   t76 = (v6726 >> 0x3c)
   t77 = (v6735 >> 0x20)
   t78 = (v6737 >> (zext<64>(extract<7:0>(v6728)) & 0x3f))
   t79 = (v6704 ^ v6682)
   t80 = (v6751 * v6669)
   t81 = (v6744 ^ v6722)
   t82 = (v6762 * v6711)
   t83 = (v6758 ^ v6769)
   t84 = (v6780 ^ v6773)
   t85 = (v6791 ^ v6789)
   t86 = (v6793 * v6789)
   t87 = (v6804 >> 0x3c)
   t88 = (v6813 >> 0x20)
   t89 = (v6815 >> (zext<64>(extract<7:0>(v6806)) & 0x3f))
   t90 = (v6822 ^ v6800)
   t91 = (v6829 * v6789)
   t92 = (v6836 ^ v6769)
   t93 = (v6847 ^ v6840)
   t94 = (v6858 ^ v6856)
   t95 = (v6860 * v6856)
   t96 = (v6871 >> 0x3c)
   t97 = (v6880 >> 0x20)
   t98 = (v6882 >> (zext<64>(extract<7:0>(v6873)) & 0x3f))
   t99 = (v6849 | v6782)
  t100 = (v6889 ^ v6867)
  t101 = (v6903 * v6856)
  t102 = (v6910 ^ v6769)
  t103 = (v6921 ^ v6914)
  t104 = (v6923 | v6896)
  t105 = concat(0x0, ((v6965 == 1) ? 0x1 : 0x0))
  t106 = (v6997 ^ v6995)
  t107 = (v6999 * v6995)
  t108 = (v7010 >> 0x3c)
  t109 = (v7019 >> 0x20)
  t110 = (v7021 >> (zext<64>(extract<7:0>(v7012)) & 0x3f))
  t111 = (v7028 ^ v7006)
  t112 = (v7035 * v6995)
  t113 = (v7042 ^ v6769)
  t114 = (v7064 - v6152)
  t115 = (v7098 + v7090)
  t116 = (v6152 + v2792)
  t117 = (v7272 & v7268)
  t118 = (v7281 | v7274)
  t119 = (v7290 * v7283)
  t120 = (v7296 * v7283)
  t121 = (v7302 * v7270)
  t122 = (v7304 + v7298)
  t123 = (v7308 * v7316)
  t124 = (v7292 + v7318)
  t125 = (v7298 - v7318)
  t126 = (v7322 + v7394)
  t127 = (v7417 * v7270)
  t128 = (v7419 + v7330)
  t129 = (v7423 - v7394)
  t130 = (v7330 + v7458)
  t131 = (v7476 - v7394)
  t132 = (v7330 + v7270)
  t133 = (v7486 - v7394)
  t134 = (v7584 * v7586)
  t135 = (v7316 * v7586)
  t136 = (v7598 * v7596)
  t137 = (v7600 + v7588)
  t138 = (v7592 * v7582)
  t139 = (v7616 * v7586)
  t140 = (v7586 * v7596)
  t141 = (v7626 + v7612)
  t142 = (v7640 - v7636)
  t143 = (v7642 + v7622)
  t144 = (v7658 & v7270)
  t145 = (v7660 + v7660)
  t146 = (v7270 + v7675)
  t147 = (v7677 - v7667)
  t148 = (v7604 + v7636)
  t149 = (v7679 & v7711)
  t150 = (v7720 >> 0x27)
  t151 = (v7270 >> 0x26)
  t152 = zext<?>(v7736)
  t153 = zext<?>(v7752)
  t154 = (v7681 & v7711)
  t155 = zext<?>(v7776)
  t156 = zext<?>(v7802)
  t157 = (v7803 << 0x27)
  t158 = (v7811 | v7761)
  t159 = (v7618 + v7818)
  t160 = (v7825 + v7612)
  t161 = (v7833 - v7636)
  t162 = (v7901 - v7903)
  t163 = (v7921 - v7903)
  t164 = (v7944 + v7936)
  t165 = (v7996 - v7994)
  t166 = (v8010 - v7994)
  t167 = (v8077 - v8079)
  t168 = (v8081 + v8089)
  t169 = (0xfffffffffffcdbf4 + (v8117 + v7155))
  t170 = concat(extract<63:8>(v7986), 0x1)
  t171 = concat(extract<63:8>(v7986), 0x0)
  t172 = (v8548 * v8556)
  t173 = -(v8558)
  t174 = (v8572 + v8564)
  t175 = (v8572 * v8542)
  t176 = (v8576 + v8564)
  t177 = (v8558 + v8588)
  t178 = (v8580 - v8588)
  t179 = -(v8592)
  t180 = (v8608 + v7458)
  t181 = (v8772 - v8765)
  t182 = (v8782 + v8774)
  t183 = concat(extract<63:8>(v8774), 0x54)
  t184 = concat(extract<63:8>(v8774), 0x55)
  t185 = (v8823 + v8817)
  t186 = (v8852 - v8850)
  t187 = (v7818 - v8850)
  t188 = (v8937 - v8935)
  t189 = (v8953 - v8935)
  t190 = (v8976 + v8968)
  t191 = (v9039 * v9041)
  t192 = (v9047 * v9041)
  t193 = (v9055 * v9053)
  t194 = (v9057 + v9043)
  t195 = (v9049 * v9037)
  t196 = (v9092 * v9041)
  t197 = (v9094 + v9069)
  t198 = (v9084 + v9098)
  t199 = (v9041 * v9053)
  t200 = (v9069 - v9114)
  t201 = (v9122 + v9118)
  t202 = (v9061 + v9114)
  t203 = (v9098 - v9114)
  t204 = (v9156 * v8556)
  t205 = (v9170 - v9164)
  t206 = (v9180 + v9172)
  t207 = (v9146 + v9190)
  t208 = (v9208 + v9206)
  t209 = (v9190 - v9210)
  t210 = (v9228 + v9226)
  t211 = (v9238 * v9168)
  t212 = (v9244 + v9240)
  t213 = (v9168 * v9258)
  t214 = (v9240 - v9254)
  t215 = (v9258 + v9264)
  t216 = (v9309 + v9301)
  t217 = (v9396 - v9206)
  t218 = (v9416 + v9414)
  t219 = (v9164 + v9426)
  t220 = (v9452 + v9444)
  t221 = (v9578 + v9570)
  t222 = (v9260 + v9531)
  t223 = (v9604 + v9254)
  t224 = (v9652 + v9644)
  t225 = (v9654 + v8119)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2054)
  t241 = extract<55:48>(v2054)
  t242 = extract<47:40>(v2054)
  t243 = extract<39:32>(v2054)
  t244 = extract<31:24>(v2054)
  t245 = extract<23:16>(v2054)
  t246 = extract<15:8>(v2054)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2053)
  t269 = extract<55:48>(v2053)
  t270 = extract<47:40>(v2053)
  t271 = extract<39:32>(v2053)
  t272 = extract<31:24>(v2053)
  t273 = extract<23:16>(v2053)
  t274 = extract<15:8>(v2053)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2403)
  t290 = extract<55:48>(v2403)
  t291 = extract<47:40>(v2403)
  t292 = extract<39:32>(v2403)
  t293 = extract<31:24>(v2403)
  t294 = extract<23:16>(v2403)
  t295 = extract<15:8>(v2403)
  t296 = extract<63:56>(v2059)
  t297 = extract<55:48>(v2059)
  t298 = extract<47:40>(v2059)
  t299 = extract<39:32>(v2059)
  t300 = extract<31:24>(v2059)
  t301 = extract<23:16>(v2059)
  t302 = extract<15:8>(v2059)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v2805)
  t311 = extract<55:48>(v2805)
  t312 = extract<47:40>(v2805)
  t313 = extract<39:32>(v2805)
  t314 = extract<31:24>(v2805)
  t315 = extract<23:16>(v2805)
  t316 = extract<15:8>(v2805)
  t317 = extract<63:56>(v3230)
  t318 = extract<55:48>(v3230)
  t319 = extract<47:40>(v3230)
  t320 = extract<39:32>(v3230)
  t321 = extract<31:24>(v3230)
  t322 = extract<23:16>(v3230)
  t323 = extract<15:8>(v3230)
  t324 = extract<63:56>(v3243)
  t325 = extract<55:48>(v3243)
  t326 = extract<47:40>(v3243)
  t327 = extract<39:32>(v3243)
  t328 = extract<31:24>(v3243)
  t329 = extract<23:16>(v3243)
  t330 = extract<15:8>(v3243)
  t331 = extract<63:56>(v3256)
  t332 = extract<55:48>(v3256)
  t333 = extract<47:40>(v3256)
  t334 = extract<39:32>(v3256)
  t335 = extract<31:24>(v3256)
  t336 = extract<23:16>(v3256)
  t337 = extract<15:8>(v3256)
  t338 = extract<63:56>(v3284)
  t339 = extract<55:48>(v3284)
  t340 = extract<47:40>(v3284)
  t341 = extract<39:32>(v3284)
  t342 = extract<31:24>(v3284)
  t343 = extract<23:16>(v3284)
  t344 = extract<15:8>(v3284)
  t345 = extract<63:56>(v3299)
  t346 = extract<55:48>(v3299)
  t347 = extract<47:40>(v3299)
  t348 = extract<39:32>(v3299)
  t349 = extract<31:24>(v3299)
  t350 = extract<23:16>(v3299)
  t351 = extract<15:8>(v3299)
  t352 = extract<63:56>(v3312)
  t353 = extract<55:48>(v3312)
  t354 = extract<47:40>(v3312)
  t355 = extract<39:32>(v3312)
  t356 = extract<31:24>(v3312)
  t357 = extract<23:16>(v3312)
  t358 = extract<15:8>(v3312)
  t359 = extract<63:56>(v3325)
  t360 = extract<55:48>(v3325)
  t361 = extract<47:40>(v3325)
  t362 = extract<39:32>(v3325)
  t363 = extract<31:24>(v3325)
  t364 = extract<23:16>(v3325)
  t365 = extract<15:8>(v3325)
  t366 = extract<63:56>(v3297)
  t367 = extract<55:48>(v3297)
  t368 = extract<47:40>(v3297)
  t369 = extract<39:32>(v3297)
  t370 = extract<31:24>(v3297)
  t371 = extract<23:16>(v3297)
  t372 = extract<15:8>(v3297)
  t373 = extract<63:56>(v3919)
  t374 = extract<55:48>(v3919)
  t375 = extract<47:40>(v3919)
  t376 = extract<39:32>(v3919)
  t377 = extract<31:24>(v3919)
  t378 = extract<23:16>(v3919)
  t379 = extract<15:8>(v3919)
  t380 = extract<63:56>(v3564)
  t381 = extract<55:48>(v3564)
  t382 = extract<47:40>(v3564)
  t383 = extract<39:32>(v3564)
  t384 = extract<31:24>(v3564)
  t385 = extract<23:16>(v3564)
  t386 = extract<15:8>(v3564)
  t387 = extract<63:56>(v4280)
  t388 = extract<55:48>(v4280)
  t389 = extract<47:40>(v4280)
  t390 = extract<39:32>(v4280)
  t391 = extract<31:24>(v4280)
  t392 = extract<23:16>(v4280)
  t393 = extract<15:8>(v4280)
  t394 = extract<63:56>(v4316)
  t395 = extract<55:48>(v4316)
  t396 = extract<47:40>(v4316)
  t397 = extract<39:32>(v4316)
  t398 = extract<31:24>(v4316)
  t399 = extract<23:16>(v4316)
  t400 = extract<15:8>(v4316)
  t401 = extract<63:56>(v4387)
  t402 = extract<55:48>(v4387)
  t403 = extract<47:40>(v4387)
  t404 = extract<39:32>(v4387)
  t405 = extract<31:24>(v4387)
  t406 = extract<23:16>(v4387)
  t407 = extract<15:8>(v4387)
  t408 = extract<63:56>(v4452)
  t409 = extract<55:48>(v4452)
  t410 = extract<47:40>(v4452)
  t411 = extract<39:32>(v4452)
  t412 = extract<31:24>(v4452)
  t413 = extract<23:16>(v4452)
  t414 = extract<15:8>(v4452)
  t415 = (v4298 - v4280)
  t416 = (extract<31:0>(v4316) + zext<?>(v4517))
  t417 = extract<63:56>(v4587)
  t418 = extract<55:48>(v4587)
  t419 = extract<47:40>(v4587)
  t420 = extract<39:32>(v4587)
  t421 = extract<31:24>(v4587)
  t422 = extract<23:16>(v4587)
  t423 = extract<15:8>(v4587)
  t424 = extract<63:56>(v4672)
  t425 = extract<55:48>(v4672)
  t426 = extract<47:40>(v4672)
  t427 = extract<39:32>(v4672)
  t428 = extract<31:24>(v4672)
  t429 = extract<23:16>(v4672)
  t430 = extract<15:8>(v4672)
  t431 = (v5582 - v5589)
  t432 = (extract<31:0>(v5640) & extract<31:0>(v5529))
  t433 = (v5684 | 0x1)
  t434 = extract<63:56>(v5693)
  t435 = extract<55:48>(v5693)
  t436 = extract<47:40>(v5693)
  t437 = extract<39:32>(v5693)
  t438 = extract<31:24>(v5692)
  t439 = extract<23:16>(v5692)
  t440 = extract<15:8>(v5692)
  t441 = extract<63:56>(v7046)
  t442 = extract<55:48>(v7046)
  t443 = extract<47:40>(v7046)
  t444 = extract<39:32>(v7046)
  t445 = extract<31:24>(v7046)
  t446 = extract<23:16>(v7046)
  t447 = extract<15:8>(v7046)
  t448 = (extract<31:0>(v7729) & 0x152e533)
  t449 = (v7713 - v7675)
  t450 = (extract<31:0>(v7722) + zext<?>(v7746))
  t451 = (v7713 - v7761)
  t452 = (v7752 - (v7736 + zext<?>(v7770)))
  t453 = (v7776 + 0x1a97299)
  t454 = extract<63:56>(v8119)
  t455 = extract<55:48>(v8119)
  t456 = extract<47:40>(v8119)
  t457 = extract<39:32>(v8119)
  t458 = extract<31:24>(v8119)
  t459 = extract<23:16>(v8119)
  t460 = extract<15:8>(v8119)
  t461 = extract<63:56>(v7574)
  t462 = extract<55:48>(v7574)
  t463 = extract<47:40>(v7574)
  t464 = extract<39:32>(v7574)
  t465 = extract<31:24>(v7574)
  t466 = extract<23:16>(v7574)
  t467 = extract<15:8>(v7574)
  t468 = extract<63:56>(v7893)
  t469 = extract<55:48>(v7893)
  t470 = extract<47:40>(v7893)
  t471 = extract<39:32>(v7893)
  t472 = extract<31:24>(v7893)
  t473 = extract<23:16>(v7893)
  t474 = extract<15:8>(v7893)
  t475 = extract<63:56>(v7986)
  t476 = extract<55:48>(v7986)
  t477 = extract<47:40>(v7986)
  t478 = extract<39:32>(v7986)
  t479 = extract<31:24>(v7986)
  t480 = extract<23:16>(v7986)
  t481 = extract<15:8>(v7986)
  t482 = extract<63:56>(v8060)
  t483 = extract<55:48>(v8060)
  t484 = extract<47:40>(v8060)
  t485 = extract<39:32>(v8060)
  t486 = extract<31:24>(v8060)
  t487 = extract<23:16>(v8060)
  t488 = extract<15:8>(v8060)
  t489 = extract<63:56>(v8742)
  t490 = extract<55:48>(v8742)
  t491 = extract<47:40>(v8742)
  t492 = extract<39:32>(v8742)
  t493 = extract<31:24>(v8742)
  t494 = extract<23:16>(v8742)
  t495 = extract<15:8>(v8742)
  t496 = extract<63:56>(v8831)
  t497 = extract<55:48>(v8831)
  t498 = extract<47:40>(v8831)
  t499 = extract<39:32>(v8831)
  t500 = extract<31:24>(v8831)
  t501 = extract<23:16>(v8831)
  t502 = extract<15:8>(v8831)
  t503 = extract<63:56>(v8916)
  t504 = extract<55:48>(v8916)
  t505 = extract<47:40>(v8916)
  t506 = extract<39:32>(v8916)
  t507 = extract<31:24>(v8916)
  t508 = extract<23:16>(v8916)
  t509 = extract<15:8>(v8916)
  t510 = extract<63:56>(v9018)
  t511 = extract<55:48>(v9018)
  t512 = extract<47:40>(v9018)
  t513 = extract<39:32>(v9018)
  t514 = extract<31:24>(v9018)
  t515 = extract<23:16>(v9018)
  t516 = extract<15:8>(v9018)
  t517 = extract<63:56>(v9377)
  t518 = extract<55:48>(v9377)
  t519 = extract<47:40>(v9377)
  t520 = extract<39:32>(v9377)
  t521 = extract<31:24>(v9377)
  t522 = extract<23:16>(v9377)
  t523 = extract<15:8>(v9377)
  t524 = extract<63:56>(v9466)
  t525 = extract<55:48>(v9466)
  t526 = extract<47:40>(v9466)
  t527 = extract<39:32>(v9466)
  t528 = extract<31:24>(v9466)
  t529 = extract<23:16>(v9466)
  t530 = extract<15:8>(v9466)
  t531 = extract<7:0>(v9728)
  t532 = (0x2 * extract<7:0>(v9728))
  t533 = (0x3 * extract<7:0>(v9728))
  t534 = (0x4 * extract<7:0>(v9728))
  t535 = (0x5 * extract<7:0>(v9728))
  t536 = (0x6 * extract<7:0>(v9728))
  t537 = (0x7 * extract<7:0>(v9728))
  t538 = (0x8 * extract<7:0>(v9728))
  t539 = (0x9 * extract<7:0>(v9728))
  t540 = (0xa * extract<7:0>(v9728))
  t541 = (0xb * extract<7:0>(v9728))
  t542 = (0xc * extract<7:0>(v9728))
  t543 = (0xd * extract<7:0>(v9728))
  t544 = (0xe * extract<7:0>(v9728))
  t545 = (0xf * extract<7:0>(v9728))
  t546 = (0x10 * extract<7:0>(v9728))
  t547 = (0x11 * extract<7:0>(v9728))
  t548 = (0x12 * extract<7:0>(v9728))
  t549 = (0x13 * extract<7:0>(v9728))
  t550 = (0x14 * extract<7:0>(v9728))
  t551 = (0x15 * extract<7:0>(v9728))
  t552 = (0x16 * extract<7:0>(v9728))
  t553 = (0x17 * extract<7:0>(v9728))
  t554 = (0x18 * extract<7:0>(v9728))
  t555 = (0x19 * extract<7:0>(v9728))
  t556 = (0x1a * extract<7:0>(v9728))
  t557 = (0x1b * extract<7:0>(v9728))
  t558 = (0x1c * extract<7:0>(v9728))
  t559 = (0x1d * extract<7:0>(v9728))
  t560 = (0x1e * extract<7:0>(v9728))
  t561 = (0x1f * extract<7:0>(v9728))
  t562 = (0x20 * extract<7:0>(v9728))
  t563 = (0x21 * extract<7:0>(v9728))
  t564 = (0x22 * extract<7:0>(v9728))
  t565 = (0x23 * extract<7:0>(v9728))
  t566 = (0x24 * extract<7:0>(v9728))
  t567 = (0x25 * extract<7:0>(v9728))
  t568 = (0x26 * extract<7:0>(v9728))
  t569 = (0x27 * extract<7:0>(v9728))
  t570 = (0x28 * extract<7:0>(v9728))
  t571 = (0x29 * extract<7:0>(v9728))
  t572 = (0x2a * extract<7:0>(v9728))
  t573 = (0x2b * extract<7:0>(v9728))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401813eb: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429252bd: mov rbp, rsp
    rbp = v2770;

    // 0x1429252c7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1429252d2: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x1429252da: mov r10, qword ptr [r12 + 0xf0]
    r10 = v2406;

    // 0x1429252e6: mov rdx, rax
    rdx = v2809;

    // 0x1429252f3: mov rdi, r10
    rdi = v2807;

    // 0x1429252f6: xor rdi, rsi
    rdi = v2813;

    // 0x1429252fd: mov rcx, rdi
    rcx = v2824;

    // 0x142925304: mov r8, rdi
    r8 = v2824;

    // 0x14292530e: sub rdx, r11
    rdx = t1;

    // 0x142925318: mov r9, r8
    r9 = v2868;

    // 0x142925325: mov rdi, r10
    rdi = v2807;

    // 0x142925328: xor rdi, rsi
    rdi = v2874;

    // 0x14292532f: mov rcx, rdi
    rcx = v2885;

    // 0x142925336: mov r8, rdi
    r8 = v2885;

    // 0x14292534a: mov rbx, r9
    rbx = v2872;

    // 0x142925364: mov r8, r10
    r8 = v2807;

    // 0x142925367: xor r8, rsi
    r8 = v2943;

    // 0x14292536e: mov rcx, r8
    rcx = v2954;

    // 0x142925375: mov r9, r8
    r9 = v2954;

    // 0x14292539f: or rcx, rdi
    rcx = v2936;

    // 0x1429253b0: mov r8, r10
    r8 = v2807;

    // 0x1429253b3: xor r8, rdi
    r8 = v3037;

    // 0x1429253ba: mov rcx, r8
    rcx = v3048;

    // 0x1429253c1: mov r9, r8
    r9 = v3048;

    // 0x1429253cb: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1429253f4: imul rdx, rcx
    rdx = v2853;

    // 0x1429253f8: mov r13, rcx
    r13 = v3111;

    // 0x142925427: mov rcx, r15
    rcx = v3168;

    // 0x142925431: sub rcx, r11
    rcx = t2;

    // 0x142925434: sub rcx, rdx
    rcx = t3;

    // 0x142925437: add rdx, r11
    rdx = t4;

    // 0x14292543a: imul rcx, rsi
    rcx = v3191;

    // 0x14292543e: mov r9, rsi
    r9 = v3166;

    // 0x14292544a: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142925456: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142925462: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x14292546b: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142925473: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142925482: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x142925491: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x142925499: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1429254a8: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x1429254b7: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1429254de: mov rcx, r10
    rcx = v2807;

    // 0x1429254f0: or rcx, rdx
    rcx = v3357;

    // 0x1429254f6: imul rax, r13
    rax = v3403;

    // 0x1429254fa: mov rdx, r15
    rdx = v3168;

    // 0x142925506: imul rdx, r9
    rdx = v3433;

    // 0x14292550a: mov r10, r9
    r10 = v3211;

    // 0x14292554e: mov r9, r11
    r9 = v3269;

    // 0x142925555: mov rcx, r11
    rcx = v3269;

    // 0x14292555e: mov rdx, rcx
    rdx = v3521;

    // 0x142925576: mov rbx, rsi
    rbx = v3297;

    // 0x1429255e8: mov rsi, rdx
    rsi = v3537;

    // 0x1429255f8: mov r11, rdx
    r11 = v3683;

    // 0x142925618: mov r9, rdx
    r9 = v3712;

    // 0x14292567f: mov rdx, r9
    rdx = v3720;

    // 0x142925690: imul rcx, r10
    rcx = v3793;

    // 0x1429256bc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2805;

    // 0x1429256c7: mov r8, r15
    r8 = v3168;

    // 0x1429256fb: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3271;

    // 0x142925716: add rcx, rdx
    rcx = v4026;

    // 0x142925720: sub rax, rdx
    rax = v4018;

    // 0x142925739: mov r9, rbx
    r9 = v3564;

    // 0x142925743: mov rdi, rbx
    rdi = v3564;

    // 0x142925746: and rdi, rcx
    rdi = t5;

    // 0x142925749: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x14292574d: mov r11, rdx
    r11 = v4110;

    // 0x142925753: shr r9, 0x1e
    r9 = t6;

    // 0x142925757: and r9, rcx
    r9 = t7;

    // 0x14292575a: mov rax, rdx
    rax = v4110;

    // 0x14292576b: mov r10, rdi
    r10 = v4103;

    // 0x142925776: mov rsi, r11
    rsi = v4168;

    // 0x14292577d: add rsi, rdi
    rsi = v4164;

    // 0x142925784: mov r14, r10
    r14 = v4189;

    // 0x14292578b: add r14, rsi
    r14 = v4181;

    // 0x14292579e: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3256;

    // 0x1429257a2: lea r8, [r14 + rcx]
    r8 = v4226;

    // 0x1429257a9: add r14, r14
    r14 = v4230;

    // 0x1429257ac: mov r15, r8
    r15 = v4228;

    // 0x1429257af: sub r8, r14
    r8 = v4228;

    // 0x1429257b6: mov rax, qword ptr [rbp - 0x10]
    rax = v4067;

    // 0x1429257cd: mov r14, rcx
    r14 = v4226;

    // 0x1429257d0: and r14, rax
    r14 = t8;

    // 0x1429257d7: and r15, rax
    r15 = t9;

    // 0x1429257e1: shr rcx, 0x24
    rcx = t10;

    // 0x1429257ec: mov r14, rbx
    r14 = v4219;

    // 0x1429257fb: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3564;

    // 0x142925802: shr rcx, 0x3c
    rcx = t11;

    // 0x142925812: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3312;

    // 0x142925819: mov r12, qword ptr [rbp - 0xb8]
    r12 = v3816;

    // 0x14292583a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3299;

    // 0x142925845: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3831;

    // 0x14292585b: mov rax, qword ptr [rbp - 0x60]
    rax = v3256;

    // 0x14292585f: shr rax, 0x23
    rax = t12;

    // 0x14292586c: adc r14d, dword ptr [rbp - 0xa8]
    r14 = t13;

    // 0x142925873: mov rax, qword ptr [rbp - 0x78]
    rax = v3744;

    // 0x142925877: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3856;

    // 0x142925882: add r14d, ecx
    r14 = t13;

    // 0x14292588f: and r8, rax
    r8 = t14;

    // 0x142925895: sbb r14d, ebx
    r14 = t13;

    // 0x142925898: shl r14, 0x24
    r14 = t15;

    // 0x14292589c: or r14, r8
    r14 = t16;

    // 0x1429258b0: mov r8, qword ptr [rbp - 0x68]
    r8 = v3077;

    // 0x1429258b7: sub rax, r14
    rax = t17;

    // 0x1429258c4: add rcx, rax
    rcx = t18;

    // 0x1429258c7: mov r10, qword ptr [rbp - 0x48]
    r10 = v3906;

    // 0x1429258cf: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3712;

    // 0x1429258d6: sub rdi, r14
    rdi = t19;

    // 0x1429258d9: sub rdi, rcx
    rdi = v4642;

    // 0x1429258dc: add rcx, r14
    rcx = v4587;

    // 0x1429258df: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3495;

    // 0x1429258e7: add rdi, rcx
    rdi = v4658;

    // 0x1429258ea: mov rax, qword ptr [rbp - 0xd0]
    rax = v4038;

    // 0x1429258f1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4261;

    // 0x142925906: mov rax, rdx
    rax = v4454;

    // 0x142925909: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3269;

    // 0x142925910: mov rcx, rax
    rcx = v4708;

    // 0x14292592c: imul rdx, rcx
    rdx = v4728;

    // 0x142925943: mov rdx, rax
    rdx = v4708;

    // 0x142925956: imul rsi, rcx
    rsi = v4788;

    // 0x14292597d: imul rdx, rcx
    rdx = v4835;

    // 0x142925991: mov rdx, r8
    rdx = v4607;

    // 0x142925997: mov r8, qword ptr [rbp - 0x80]
    r8 = v3679;

    // 0x1429259ab: mov rcx, r10
    rcx = v4634;

    // 0x1429259c3: mov rdi, rdx
    rdi = v4865;

    // 0x1429259c6: mov r10, qword ptr [rbp - 0x28]
    r10 = v3991;

    // 0x1429259cd: sub rax, rsi
    rax = v4924;

    // 0x142925a12: sub rax, r13
    rax = v4997;

    // 0x142925a43: mov rbx, rcx
    rbx = v5057;

    // 0x142925a78: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2807;

    // 0x142925a7c: xor rdx, rax
    rdx = v5105;

    // 0x142925a83: mov rcx, rdx
    rcx = v5116;

    // 0x142925a8a: mov rsi, rdx
    rsi = v5116;

    // 0x142925aa2: mov r11, rsi
    r11 = v5156;

    // 0x142925ab6: mov r10, qword ptr [rbp - 0xe0]
    r10 = v2805;

    // 0x142925abd: mov rax, r10
    rax = v5178;

    // 0x142925ac0: xor rax, rsi
    rax = t20;

    // 0x142925ac3: imul rax, rsi
    rax = t21;

    // 0x142925ac7: mov rcx, rax
    rcx = v5189;

    // 0x142925aca: shr rcx, 0x3c
    rcx = t22;

    // 0x142925ace: mov rdx, rax
    rdx = v5189;

    // 0x142925ad1: shr rdx, 0x20
    rdx = t23;

    // 0x142925ad5: shr rdx, cl
    rdx = t24;

    // 0x142925ad8: xor rdx, rax
    rdx = t25;

    // 0x142925ae5: mov r8, r10
    r8 = v5178;

    // 0x142925ae8: xor r8, rdi
    r8 = t26;

    // 0x142925aeb: imul r8, rdi
    r8 = t27;

    // 0x142925aef: mov rcx, r8
    rcx = v5236;

    // 0x142925af2: shr rcx, 0x3c
    rcx = t28;

    // 0x142925af6: mov rax, r8
    rax = v5236;

    // 0x142925af9: shr rax, 0x20
    rax = t29;

    // 0x142925afd: shr rax, cl
    rax = t30;

    // 0x142925b00: imul rdx, rsi
    rdx = t31;

    // 0x142925b04: xor rax, r8
    rax = t32;

    // 0x142925b07: imul rax, rdi
    rax = t33;

    // 0x142925b0b: xor rdx, rax
    rdx = t34;

    // 0x142925b18: mov rdi, r10
    rdi = v5178;

    // 0x142925b1b: mov r12, r10
    r12 = v5178;

    // 0x142925b1e: xor rdi, rsi
    rdi = t35;

    // 0x142925b21: imul rdi, rsi
    rdi = t36;

    // 0x142925b25: mov rcx, rdi
    rcx = v5300;

    // 0x142925b28: shr rcx, 0x3c
    rcx = t37;

    // 0x142925b2c: mov r8, rdi
    r8 = v5300;

    // 0x142925b2f: shr r8, 0x20
    r8 = t38;

    // 0x142925b33: shr r8, cl
    r8 = t39;

    // 0x142925b40: xor rcx, rdx
    rcx = t40;

    // 0x142925b43: xor r8, rdi
    r8 = t41;

    // 0x142925b46: imul r8, rsi
    r8 = t42;

    // 0x142925b4a: xor r8, rax
    r8 = t43;

    // 0x142925b57: xor r10, r8
    r10 = t44;

    // 0x142925b5a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3325;

    // 0x142925b65: sub rdi, rdx
    rdi = t45;

    // 0x142925b68: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3495;

    // 0x142925b77: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3077;

    // 0x142925b94: mov r8, qword ptr [rbp - 0x18]
    r8 = v4942;

    // 0x142925ba0: add r13, rdx
    r13 = v5367;

    // 0x142925baa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5019;

    // 0x142925bd0: or r10, rcx
    r10 = t46;

    // 0x142925bd3: sete sil
    rsi = t47;

    // 0x142925be1: mov r10, r12
    r10 = v5291;

    // 0x142925be4: xor r10, r8
    r10 = t48;

    // 0x142925be7: imul r10, r8
    r10 = t49;

    // 0x142925beb: mov rcx, r10
    rcx = v5542;

    // 0x142925bee: shr rcx, 0x3c
    rcx = t50;

    // 0x142925bf2: mov r11, r10
    r11 = v5542;

    // 0x142925bf5: shr r11, 0x20
    r11 = t51;

    // 0x142925bf9: shr r11, cl
    r11 = t52;

    // 0x142925bfc: xor r11, r10
    r11 = t53;

    // 0x142925bff: imul r11, r8
    r11 = t54;

    // 0x142925c03: xor r11, rax
    r11 = t55;

    // 0x142925c1f: mov rax, qword ptr [rax + r9]
    rax = v4532;

    // 0x142925c34: mov rax, qword ptr [rax + r14]
    rax = v4532;

    // 0x142925c49: mov r13, qword ptr [rax + r15]
    r13 = v4532;

    // 0x142925c4d: sete bl
    rbx = t56;

    // 0x142925c5a: mov r10, qword ptr [rbp - 0x30]
    r10 = v2807;

    // 0x142925c5e: mov r9, r10
    r9 = v5644;

    // 0x142925c61: xor r9, rax
    r9 = v5642;

    // 0x142925c68: mov rcx, r9
    rcx = v5655;

    // 0x142925c6f: mov r8, r9
    r8 = v5655;

    // 0x142925c79: and ebx, esi
    rbx = t57;

    // 0x142925c7b: or ebx, dword ptr [rbp - 0x58]
    rbx = t58;

    // 0x142925c93: mov r9, r10
    r9 = v5644;

    // 0x142925c96: xor r9, rsi
    r9 = v5722;

    // 0x142925c9d: mov rcx, r9
    rcx = v5733;

    // 0x142925ca4: mov rax, r9
    rax = v5733;

    // 0x142925cc2: mov r9, r10
    r9 = v5644;

    // 0x142925cc5: mov r11, r10
    r11 = v5644;

    // 0x142925cc8: xor r9, rsi
    r9 = v5780;

    // 0x142925ccf: mov rcx, r9
    rcx = v5793;

    // 0x142925cd6: mov r10, r9
    r10 = v5793;

    // 0x142925ced: mov r12, rcx
    r12 = v5824;

    // 0x142925d15: imul rdx, rbx
    rdx = t59;

    // 0x142925d19: mov r14, qword ptr [rbp - 0x90]
    r14 = v3211;

    // 0x142925d30: sub rsi, rdx
    rsi = t60;

    // 0x142925d3a: imul rsi, rcx
    rsi = v5899;

    // 0x142925d3e: mov rcx, r12
    rcx = v5831;

    // 0x142925d44: sete bl
    rbx = t61;

    // 0x142925d51: mov r9, r11
    r9 = v5784;

    // 0x142925d54: xor r9, r8
    r9 = v5935;

    // 0x142925d5b: mov rcx, r9
    rcx = v5946;

    // 0x142925d62: mov r10, r9
    r10 = v5946;

    // 0x142925d6c: and bl, r14b
    rbx = t61;

    // 0x142925d92: mov r10, rcx
    r10 = v6027;

    // 0x142925d9f: mov r9, r11
    r9 = v5784;

    // 0x142925da2: xor r9, r8
    r9 = v6031;

    // 0x142925da9: mov rcx, r9
    rcx = v6042;

    // 0x142925db0: mov r11, r9
    r11 = v6042;

    // 0x142925dd8: add rsi, rdx
    rsi = t62;

    // 0x142925ddb: mov rax, r11
    rax = v6102;

    // 0x142925dde: sub rax, rsi
    rax = t63;

    // 0x142925deb: add r12, rax
    r12 = t64;

    // 0x142925df2: add r12, rsi
    r12 = v6120;

    // 0x142925dff: mov r8, r13
    r8 = v5638;

    // 0x142925e09: mov rcx, r8
    rcx = v6171;

    // 0x142925e10: mov rdx, r8
    rdx = v6171;

    // 0x142925e24: mov r11, r13
    r11 = v5638;

    // 0x142925e2e: mov rcx, r11
    rcx = v6211;

    // 0x142925e35: mov rax, r11
    rax = v6211;

    // 0x142925e67: mov r10, r13
    r10 = v5638;

    // 0x142925e6a: mov rsi, r13
    rsi = v5638;

    // 0x142925e74: mov rcx, rsi
    rcx = v6291;

    // 0x142925e7b: mov r9, rsi
    r9 = v6291;

    // 0x142925ea6: mov r13, rdi
    r13 = v5394;

    // 0x142925ea9: mov r14, qword ptr [rbp - 0x48]
    r14 = v3906;

    // 0x142925eb0: mov rsi, r12
    rsi = v6152;

    // 0x142925eb3: neg rsi
    rsi = t65;

    // 0x142925ec0: sub rdx, r12
    rdx = t66;

    // 0x142925edf: mov r9, r10
    r9 = v6280;

    // 0x142925ef0: mov rcx, r9
    rcx = v6441;

    // 0x142925ef7: mov r11, r9
    r11 = v6441;

    // 0x142925f09: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5379;

    // 0x142925f3d: mov r9, rdi
    r9 = v6522;

    // 0x142925f51: mov r8, r10
    r8 = v6280;

    // 0x142925f5b: mov rcx, r8
    rcx = v6553;

    // 0x142925f62: mov r10, r8
    r10 = v6553;

    // 0x142925f7a: mov rax, rsi
    rax = v6375;

    // 0x142925f7d: sub rax, rdx
    rax = v6611;

    // 0x142925f8d: add rdi, rax
    rdi = t67;

    // 0x142925f94: sub rsi, rdx
    rsi = v6375;

    // 0x142925f97: sub rsi, rdi
    rsi = v6643;

    // 0x142925fa4: add rax, rsi
    rax = t68;

    // 0x142925fb1: mov r15, qword ptr [rbp - 0x100]
    r15 = v3243;

    // 0x142925fb8: mov r11, r15
    r11 = v6671;

    // 0x142925fbb: xor r11, r8
    r11 = t69;

    // 0x142925fbe: imul r11, r8
    r11 = t70;

    // 0x142925fc2: mov rcx, r11
    rcx = v6682;

    // 0x142925fc5: shr rcx, 0x3c
    rcx = t71;

    // 0x142925fc9: mov r9, r11
    r9 = v6682;

    // 0x142925fcc: shr r9, 0x20
    r9 = t72;

    // 0x142925fd0: shr r9, cl
    r9 = t73;

    // 0x142925fdd: mov r14, r15
    r14 = v6671;

    // 0x142925fe0: xor r14, rbx
    r14 = t74;

    // 0x142925fe3: imul r14, rbx
    r14 = t75;

    // 0x142925fe7: mov rcx, r14
    rcx = v6722;

    // 0x142925fea: shr rcx, 0x3c
    rcx = t76;

    // 0x142925fee: mov rsi, r14
    rsi = v6722;

    // 0x142925ff1: shr rsi, 0x20
    rsi = t77;

    // 0x142925ff5: shr rsi, cl
    rsi = t78;

    // 0x142925ff8: xor r9, r11
    r9 = t79;

    // 0x142925ffb: imul r9, r8
    r9 = t80;

    // 0x142925fff: xor rsi, r14
    rsi = t81;

    // 0x142926002: imul rsi, rbx
    rsi = t82;

    // 0x142926006: xor r9, rsi
    r9 = t83;

    // 0x142926013: xor r8, r9
    r8 = t84;

    // 0x142926020: mov r11, r15
    r11 = v6671;

    // 0x142926023: xor r11, r9
    r11 = t85;

    // 0x142926026: imul r11, r9
    r11 = t86;

    // 0x14292602a: mov rcx, r11
    rcx = v6800;

    // 0x14292602d: shr rcx, 0x3c
    rcx = t87;

    // 0x142926031: mov rbx, r11
    rbx = v6800;

    // 0x142926034: shr rbx, 0x20
    rbx = t88;

    // 0x142926038: shr rbx, cl
    rbx = t89;

    // 0x14292603b: xor rbx, r11
    rbx = t90;

    // 0x14292603e: imul rbx, r9
    rbx = t91;

    // 0x142926042: xor rbx, rsi
    rbx = t92;

    // 0x14292604f: xor r9, rbx
    r9 = t93;

    // 0x14292605c: mov rbx, r15
    rbx = v6671;

    // 0x14292605f: xor rbx, r11
    rbx = t94;

    // 0x142926062: imul rbx, r11
    rbx = t95;

    // 0x142926066: mov rcx, rbx
    rcx = v6867;

    // 0x142926069: shr rcx, 0x3c
    rcx = t96;

    // 0x14292606d: mov r14, rbx
    r14 = v6867;

    // 0x142926070: shr r14, 0x20
    r14 = t97;

    // 0x142926074: shr r14, cl
    r14 = t98;

    // 0x142926077: or r9, r8
    r9 = t99;

    // 0x14292607a: xor r14, rbx
    r14 = t100;

    // 0x14292607d: imul r14, r11
    r14 = t101;

    // 0x142926081: xor r14, rsi
    r14 = t102;

    // 0x14292608e: xor rcx, r14
    rcx = t103;

    // 0x142926091: mov r14, r13
    r14 = v6362;

    // 0x142926097: mov r10, qword ptr [rbp - 0x20]
    r10 = v3495;

    // 0x1429260aa: or rcx, r9
    rcx = t104;

    // 0x1429260ad: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5367;

    // 0x1429260b1: mov r8, qword ptr [rbp - 0x18]
    r8 = v5439;

    // 0x1429260c2: sete bl
    rbx = t105;

    // 0x1429260d2: mov r9, r15
    r9 = v6671;

    // 0x1429260d5: xor r9, r8
    r9 = t106;

    // 0x1429260d8: imul r9, r8
    r9 = t107;

    // 0x1429260dc: mov rcx, r9
    rcx = v7006;

    // 0x1429260df: shr rcx, 0x3c
    rcx = t108;

    // 0x1429260e3: mov r10, r9
    r10 = v7006;

    // 0x1429260e6: shr r10, 0x20
    r10 = t109;

    // 0x1429260ea: shr r10, cl
    r10 = t110;

    // 0x1429260ed: xor r10, r9
    r10 = t111;

    // 0x1429260f0: imul r10, r8
    r10 = t112;

    // 0x1429260f4: xor r10, rsi
    r10 = t113;

    // 0x1429260fb: mov rcx, r10
    rcx = v7046;

    // 0x1429260fe: sub rcx, r12
    rcx = t114;

    // 0x142926101: sub rcx, rdx
    rcx = v7066;

    // 0x142926104: sub rcx, rax
    rcx = v7074;

    // 0x142926107: sub rcx, rdi
    rcx = v7082;

    // 0x142926114: add rsi, rcx
    rsi = t115;

    // 0x142926117: add r12, qword ptr [rbp - 0xf8]
    r12 = t116;

    // 0x14292611e: add r12, rdx
    r12 = v7108;

    // 0x142926121: add r12, rdi
    r12 = v7116;

    // 0x142926124: add r12, rax
    r12 = v7124;

    // 0x14292612f: add r12, rsi
    r12 = v7132;

    // 0x142926153: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5454;

    // 0x14292615a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5475;

    // 0x142926172: mov r11, qword ptr [rbp - 0x158]
    r11 = v3230;

    // 0x142926179: mov rcx, r11
    rcx = v7270;

    // 0x14292617c: and rcx, rdx
    rcx = t117;

    // 0x142926182: or rdx, rcx
    rdx = t118;

    // 0x14292618f: imul rax, rdx
    rax = t119;

    // 0x14292619d: imul r10, rdx
    r10 = t120;

    // 0x1429261ab: imul rcx, r11
    rcx = t121;

    // 0x1429261af: add rcx, r10
    rcx = t122;

    // 0x1429261b2: mov r9, qword ptr [rbp - 0x78]
    r9 = v5693;

    // 0x1429261b6: imul rcx, r9
    rcx = t123;

    // 0x1429261ba: add rax, rcx
    rax = t124;

    // 0x1429261bd: sub r10, rcx
    r10 = t125;

    // 0x1429261c0: mov r15, qword ptr [rbp - 0x88]
    r15 = v6073;

    // 0x1429261c7: or r15, qword ptr [rbp - 0x58]
    r15 = v5907;

    // 0x1429261d5: mov rdi, r14
    rdi = v6930;

    // 0x1429261ef: lea rdx, [rsi + r10]
    rdx = v7330;

    // 0x1429261f3: mov r8, rsi
    r8 = v7371;

    // 0x1429261fd: imul rdx, r15
    rdx = v7379;

    // 0x142926208: add rax, rdx
    rax = t126;

    // 0x142926215: imul rsi, r11
    rsi = t127;

    // 0x142926219: add rsi, r10
    rsi = t128;

    // 0x14292621c: sub rsi, rdx
    rsi = t129;

    // 0x142926227: mov rdi, r13
    rdi = v6971;

    // 0x142926234: lea rcx, [r10 + rdi]
    rcx = t130;

    // 0x142926238: sub rcx, rdx
    rcx = t131;

    // 0x14292623b: add r10, r11
    r10 = t132;

    // 0x14292623e: sub r10, rdx
    r10 = t133;

    // 0x142926241: mov r14, qword ptr [rbp - 0x10]
    r14 = v6393;

    // 0x142926245: or r14, qword ptr [rbp - 0x90]
    r14 = v6522;

    // 0x142926254: add rax, rsi
    rax = v7409;

    // 0x142926257: sub rcx, rsi
    rcx = v7478;

    // 0x14292625a: sub r10, rsi
    r10 = v7494;

    // 0x142926262: add rax, rcx
    rax = v7526;

    // 0x142926265: sub r10, rcx
    r10 = v7542;

    // 0x14292626c: add r10, rax
    r10 = v7554;

    // 0x14292627d: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3243;

    // 0x142926284: imul rcx, rsi
    rcx = t134;

    // 0x142926288: imul r9, rsi
    r9 = t135;

    // 0x142926296: mov rdi, r9
    rdi = v7592;

    // 0x142926299: imul rdi, rdx
    rdi = t136;

    // 0x14292629d: add rdi, rcx
    rdi = t137;

    // 0x1429262a0: imul r9, rax
    r9 = t138;

    // 0x1429262a8: imul rax, rsi
    rax = t139;

    // 0x1429262ac: imul rsi, rdx
    rsi = t140;

    // 0x1429262b0: lea rbx, [r8 + rax]
    rbx = v7618;

    // 0x1429262b4: add rbx, r9
    rbx = t141;

    // 0x1429262b7: imul rbx, r15
    rbx = v7628;

    // 0x1429262bb: mov r8, r9
    r8 = v7612;

    // 0x1429262be: sub r8, rbx
    r8 = t142;

    // 0x1429262c1: add r8, rsi
    r8 = t143;

    // 0x1429262ce: and rsi, r11
    rsi = t144;

    // 0x1429262d1: add rsi, rsi
    rsi = t145;

    // 0x1429262de: lea rcx, [r11 + r13]
    rcx = t146;

    // 0x1429262e2: mov rdx, rcx
    rdx = v7677;

    // 0x1429262e5: sub rcx, rsi
    rcx = t147;

    // 0x1429262e8: add rdi, rbx
    rdi = t148;

    // 0x1429262eb: mov rsi, r14
    rsi = v7504;

    // 0x1429262f2: add rdi, rsi
    rdi = v7689;

    // 0x1429262ff: and rdx, r14
    rdx = t149;

    // 0x142926302: mov r15, r11
    r15 = v7270;

    // 0x142926305: shr r15, 0x27
    r15 = t150;

    // 0x142926309: shr r11, 0x26
    r11 = t151;

    // 0x14292630d: and r11d, 0x152e533
    r11 = t152;

    // 0x142926317: adc r15d, 0
    r15 = t153;

    // 0x14292631b: and rcx, r14
    rcx = t154;

    // 0x142926321: sbb r15d, r11d
    r15 = t155;

    // 0x142926324: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v5086;

    // 0x14292632f: mov r14, qword ptr [rbp - 0x148]
    r14 = v5490;

    // 0x14292633a: add r15d, 0x1a97299
    r15 = t156;

    // 0x142926341: shl r15, 0x27
    r15 = t157;

    // 0x142926345: or r15, rcx
    r15 = t158;

    // 0x142926348: add rax, r15
    rax = t159;

    // 0x14292634b: add rax, r9
    rax = t160;

    // 0x14292634e: sub rax, rbx
    rax = t161;

    // 0x142926351: sub rax, rsi
    rax = v7841;

    // 0x142926354: sub r8, rsi
    r8 = v7650;

    // 0x142926357: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6943;

    // 0x14292635f: add rdi, rax
    rdi = v7703;

    // 0x142926362: sub r8, rax
    r8 = v7857;

    // 0x142926365: mov r13, qword ptr [rbp - 0x20]
    r13 = v6988;

    // 0x14292636d: add r8, rdi
    r8 = v7871;

    // 0x142926370: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6971;

    // 0x142926374: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3256;

    // 0x142926378: sub rcx, rsi
    rcx = t162;

    // 0x14292637b: mov r11, qword ptr [rbp - 0x10]
    r11 = v7504;

    // 0x142926391: sub rdx, rsi
    rdx = t163;

    // 0x142926394: sub rdx, rcx
    rdx = v7928;

    // 0x1429263a1: add rax, rdx
    rax = t164;

    // 0x1429263a8: add rax, rcx
    rax = v7915;

    // 0x1429263ab: add rsi, rax
    rsi = v7903;

    // 0x1429263b5: add rax, rsi
    rax = v7966;

    // 0x1429263b8: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v2805;

    // 0x1429263bf: mov rdi, qword ptr [rbp - 0x128]
    rdi = v6280;

    // 0x1429263c6: sub rdi, rcx
    rdi = t165;

    // 0x1429263cd: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3325;

    // 0x1429263d4: sub rsi, rcx
    rsi = t166;

    // 0x1429263d7: sub rsi, rdi
    rsi = v8012;

    // 0x1429263de: add rsi, rdi
    rsi = v8006;

    // 0x1429263e1: add rcx, rsi
    rcx = v7994;

    // 0x1429263eb: add rsi, rcx
    rsi = v8040;

    // 0x1429263ee: mov rdx, qword ptr [rbp - 0x130]
    rdx = v6009;

    // 0x1429263fc: mov r9, qword ptr [rbp - 0x160]
    r9 = v3284;

    // 0x142926403: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7351;

    // 0x14292640a: sub r9, rcx
    r9 = t167;

    // 0x142926417: add r9, rdi
    r9 = t168;

    // 0x142926435: lea rdi, [rdx + r12 - 0x3240c]
    rdi = t169;

    // 0x142926441: mov r12, qword ptr [rbp - 0x150]
    r12 = v2673;

    // 0x142926463: setne al
    rax = t170;

    // 0x142926466: mov r8, qword ptr [rbp - 0x18]
    r8 = v6971;

    // 0x14292646a: mov rdx, r8
    rdx = v8191;

    // 0x14292647e: mov rsi, r8
    rsi = v8191;

    // 0x14292648e: or al, r14b
    rax = t170;

    // 0x142926491: and al, bl
    rax = t171;

    // 0x142926496: or rax, r11
    rax = v7913;

    // 0x14292649d: add rcx, rax
    rcx = v8079;

    // 0x1429264b7: mov r11, qword ptr [rbp - 0x48]
    r11 = v6943;

    // 0x1429264bf: sub r9, rdx
    r9 = v8091;

    // 0x1429264c2: sub r9, rax
    r9 = v8314;

    // 0x1429264c5: add rax, qword ptr [rbp - 0x120]
    rax = v7371;

    // 0x1429264cc: add rax, rdx
    rax = v8310;

    // 0x1429264d3: add rax, r9
    rax = v8346;

    // 0x1429264e0: mov r8, qword ptr [rbp - 0x30]
    r8 = v2807;

    // 0x1429264e4: mov rsi, r8
    rsi = v8360;

    // 0x1429264e7: xor rsi, rdx
    rsi = v8358;

    // 0x1429264ee: mov rcx, rsi
    rcx = v8371;

    // 0x1429264f5: mov rdi, rsi
    rdi = v8371;

    // 0x14292652f: mov rdi, r8
    rdi = v8360;

    // 0x142926551: xor r8, r9
    r8 = v8458;

    // 0x142926558: mov rcx, r8
    rcx = v8467;

    // 0x14292655f: mov rbx, r8
    rbx = v8467;

    // 0x142926582: or rcx, r13
    rcx = v8533;

    // 0x14292658f: imul rcx, rdx
    rcx = v8542;

    // 0x142926593: add rcx, rdi
    rcx = v8544;

    // 0x142926596: mov r13, qword ptr [rbp - 0x78]
    r13 = v5693;

    // 0x14292659a: imul rcx, r13
    rcx = t172;

    // 0x14292659e: mov rsi, rdi
    rsi = v8443;

    // 0x1429265a1: sub rsi, rcx
    rsi = t173;

    // 0x1429265a4: mov r9, qword ptr [rbp - 0xd8]
    r9 = v4587;

    // 0x1429265ab: lea r8, [r9 + rsi]
    r8 = t174;

    // 0x1429265af: imul r9, rdx
    r9 = t175;

    // 0x1429265b3: add r9, rsi
    r9 = t176;

    // 0x1429265b6: imul r8, qword ptr [rbp - 0x58]
    r8 = v8574;

    // 0x1429265bb: add rcx, r8
    rcx = t177;

    // 0x1429265be: sub r9, r8
    r9 = t178;

    // 0x1429265c1: sub rdi, rcx
    rdi = t179;

    // 0x1429265c4: add rdi, qword ptr [rbp - 0xa0]
    rdi = t180;

    // 0x1429265cb: add rax, rcx
    rax = v8592;

    // 0x1429265ce: sub r10, rcx
    r10 = t179;

    // 0x1429265d1: sub r14, rcx
    r14 = t179;

    // 0x1429265d4: mov rbx, qword ptr [rbp - 0x88]
    rbx = v6073;

    // 0x1429265df: add rax, r9
    rax = v8624;

    // 0x1429265e2: sub r10, r9
    r10 = v8632;

    // 0x1429265e5: sub rdi, r9
    rdi = v8616;

    // 0x1429265e8: sub r14, r9
    r14 = v8640;

    // 0x1429265eb: mov r9, qword ptr [rbp - 0x10]
    r9 = v7504;

    // 0x1429265f3: add rax, r10
    rax = v8654;

    // 0x1429265f6: sub rdi, r10
    rdi = v8670;

    // 0x1429265f9: sub r14, r10
    r14 = v8678;

    // 0x142926600: add rax, rdi
    rax = v8692;

    // 0x142926603: sub r14, rdi
    r14 = v8708;

    // 0x142926606: mov r8, qword ptr [rbp - 0x20]
    r8 = v6988;

    // 0x14292660e: add r14, rax
    r14 = v8720;

    // 0x142926623: mov r10, qword ptr [rbp - 0x68]
    r10 = v3077;

    // 0x14292662a: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3564;

    // 0x142926631: sub rdx, rax
    rdx = t181;

    // 0x14292663e: add rcx, rdx
    rcx = t182;

    // 0x142926641: mov dl, byte ptr [rbp - 0x80]
    rdx = t183;

    // 0x142926644: or dl, byte ptr [rbp - 2]
    rdx = t184;

    // 0x14292664d: or rdx, r8
    rdx = v8803;

    // 0x142926650: imul rdx, rcx
    rdx = v8784;

    // 0x142926661: add rcx, rdx
    rcx = t185;

    // 0x14292666c: mov rax, qword ptr [rbp - 0x110]
    rax = v3299;

    // 0x142926673: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5608;

    // 0x14292667a: sub rcx, rax
    rcx = t186;

    // 0x142926681: sub r15, rax
    r15 = t187;

    // 0x142926684: sub r15, rcx
    r15 = v8866;

    // 0x142926687: mov r14, r11
    r14 = v8308;

    // 0x14292668e: add r15, rcx
    r15 = v8862;

    // 0x142926691: add rax, r15
    rax = v8850;

    // 0x14292669b: add r15, rax
    r15 = v8896;

    // 0x1429266a6: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3312;

    // 0x1429266ad: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5623;

    // 0x1429266b4: sub rsi, rdx
    rsi = t188;

    // 0x1429266c8: sub rax, rdx
    rax = t189;

    // 0x1429266cb: sub rax, rsi
    rax = v8960;

    // 0x1429266d8: add rcx, rax
    rcx = t190;

    // 0x1429266df: add rcx, rsi
    rcx = v8947;

    // 0x1429266e2: add rdx, rcx
    rdx = v8935;

    // 0x1429266ec: add rcx, rdx
    rcx = v8998;

    // 0x142926705: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3325;

    // 0x14292670c: imul rsi, r8
    rsi = t191;

    // 0x142926710: mov rax, r13
    rax = v8556;

    // 0x142926713: imul rax, r8
    rax = t192;

    // 0x142926721: mov rdi, rax
    rdi = v9049;

    // 0x142926724: imul rdi, rcx
    rdi = t193;

    // 0x142926728: add rdi, rsi
    rdi = t194;

    // 0x14292672b: imul rax, rdx
    rax = t195;

    // 0x14292674d: imul rdx, r8
    rdx = t196;

    // 0x142926751: add rdx, rax
    rdx = t197;

    // 0x142926754: add rsi, rdx
    rsi = t198;

    // 0x142926757: imul rsi, qword ptr [rbp - 0xc8]
    rsi = v9106;

    // 0x14292675f: imul r8, rcx
    r8 = t199;

    // 0x142926763: sub rax, rsi
    rax = t200;

    // 0x142926766: add rax, r8
    rax = t201;

    // 0x142926769: add rdi, rsi
    rdi = t202;

    // 0x14292676c: sub rdx, rsi
    rdx = t203;

    // 0x142926780: imul rsi, r13
    rsi = t204;

    // 0x142926784: mov r8, r13
    r8 = v8556;

    // 0x142926787: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v6102;

    // 0x14292678e: sub rcx, rsi
    rcx = t205;

    // 0x14292679b: add r9, rcx
    r9 = t206;

    // 0x14292679e: mov r10, qword ptr [rbp - 0x28]
    r10 = v7241;

    // 0x1429267a2: add rdx, r10
    rdx = t207;

    // 0x1429267a9: mov r11, rbx
    r11 = v8648;

    // 0x1429267ac: lea r15, [rsi + r9]
    r15 = v9164;

    // 0x1429267b0: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2792;

    // 0x1429267b7: add rcx, r15
    rcx = t208;

    // 0x1429267ba: sub r10, rcx
    r10 = t209;

    // 0x1429267bd: mov rcx, r10
    rcx = v9218;

    // 0x1429267ca: add r10, rcx
    r10 = t210;

    // 0x1429267d7: imul r13, r8
    r13 = t211;

    // 0x1429267e5: add rbx, r13
    rbx = t212;

    // 0x1429267e8: imul rbx, qword ptr [rbp - 0x58]
    rbx = v9246;

    // 0x1429267f7: imul r8, rcx
    r8 = t213;

    // 0x1429267fb: sub r13, rbx
    r13 = t214;

    // 0x1429267fe: add rcx, r13
    rcx = t215;

    // 0x142926809: mov r11, qword ptr [rbp - 0x10]
    r11 = v7504;

    // 0x142926811: sub r13, rcx
    r13 = v9264;

    // 0x14292681e: add rcx, r13
    rcx = t216;

    // 0x142926829: add rdi, r11
    rdi = v9138;

    // 0x14292682c: sub rdx, r11
    rdx = v9192;

    // 0x14292682f: sub rax, r11
    rax = v9130;

    // 0x142926836: add rdi, rdx
    rdi = v9327;

    // 0x142926839: sub rax, rdx
    rax = v9343;

    // 0x14292683c: mov r11, qword ptr [rbp - 0x20]
    r11 = v6988;

    // 0x142926844: add rax, rdi
    rax = v9355;

    // 0x14292684f: mov rax, qword ptr [rbp - 0x40]
    rax = v7046;

    // 0x142926853: sub rax, r15
    rax = t217;

    // 0x142926856: sub rax, r10
    rax = v9398;

    // 0x142926859: mov rdx, rax
    rdx = v9406;

    // 0x142926866: add rax, rdx
    rax = t218;

    // 0x142926869: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v2792;

    // 0x142926870: add rsi, rdi
    rsi = t219;

    // 0x142926873: add rsi, r9
    rsi = v9428;

    // 0x142926876: add rsi, r10
    rsi = v9436;

    // 0x142926883: add rdx, rsi
    rdx = t220;

    // 0x14292688a: add rdx, rax
    rdx = v9454;

    // 0x1429268ce: mov rsi, rdi
    rsi = v9426;

    // 0x1429268d1: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v3271;

    // 0x1429268e8: add rdx, rax
    rdx = v9543;

    // 0x1429268f3: sub r13, rcx
    r13 = v9301;

    // 0x142926900: add rax, r13
    rax = t221;

    // 0x142926907: sub r13, rax
    r13 = v9570;

    // 0x14292690e: add r8, rdi
    r8 = t222;

    // 0x142926911: add r8, rbx
    r8 = t223;

    // 0x142926914: add r8, qword ptr [rbp - 0x30]
    r8 = v9612;

    // 0x142926918: add r8, rcx
    r8 = v9620;

    // 0x14292691b: add r8, rax
    r8 = v9628;

    // 0x14292691e: add r8, r13
    r8 = v9636;

    // 0x14292692b: add rax, r8
    rax = t224;

    // 0x14292692e: add rax, qword ptr [rbp - 0x60]
    rax = t225;

    // 0x142926939: pop rbp
    rbp = v2057;

    // 0x14046822b: mov rsp, r12
    rsp = v8132;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7574;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7893;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7986;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8060;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8350;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8742;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8831;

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
    rbx = v8916;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9018;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9377;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14046823b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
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
    *(uint8_t*)0x7fff001fee77 = t233;
    *(uint8_t*)0x7fff001fee76 = t234;
    *(uint8_t*)0x7fff001fee75 = t235;
    *(uint8_t*)0x7fff001fee74 = t236;
    *(uint8_t*)0x7fff001fee73 = t237;
    *(uint8_t*)0x7fff001fee72 = t238;
    *(uint8_t*)0x7fff001fee71 = t239;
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
    *(uint8_t*)0x7fff001fee97 = t240;
    *(uint8_t*)0x7fff001fee96 = t241;
    *(uint8_t*)0x7fff001fee95 = t242;
    *(uint8_t*)0x7fff001fee94 = t243;
    *(uint8_t*)0x7fff001fee93 = t244;
    *(uint8_t*)0x7fff001fee92 = t245;
    *(uint8_t*)0x7fff001fee91 = t246;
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
    *(uint8_t*)0x7fff001feecf = t247;
    *(uint8_t*)0x7fff001feece = t248;
    *(uint8_t*)0x7fff001feecd = t249;
    *(uint8_t*)0x7fff001feecc = t250;
    *(uint8_t*)0x7fff001feecb = t251;
    *(uint8_t*)0x7fff001feeca = t252;
    *(uint8_t*)0x7fff001feec9 = t253;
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
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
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
    *(uint8_t*)0x7fff001fef2f = t261;
    *(uint8_t*)0x7fff001fef2e = t262;
    *(uint8_t*)0x7fff001fef2d = t263;
    *(uint8_t*)0x7fff001fef2c = t264;
    *(uint8_t*)0x7fff001fef2b = t265;
    *(uint8_t*)0x7fff001fef2a = t266;
    *(uint8_t*)0x7fff001fef29 = t267;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t268;
    *(uint8_t*)0x7fff001fef3e = t269;
    *(uint8_t*)0x7fff001fef3d = t270;
    *(uint8_t*)0x7fff001fef3c = t271;
    *(uint8_t*)0x7fff001fef3b = t272;
    *(uint8_t*)0x7fff001fef3a = t273;
    *(uint8_t*)0x7fff001fef39 = t274;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef97 = t289;
    *(uint8_t*)0x7fff001fef96 = t290;
    *(uint8_t*)0x7fff001fef95 = t291;
    *(uint8_t*)0x7fff001fef94 = t292;
    *(uint8_t*)0x7fff001fef93 = t293;
    *(uint8_t*)0x7fff001fef92 = t294;
    *(uint8_t*)0x7fff001fef91 = t295;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t296;
    *(uint8_t*)0x7fff001fef9e = t297;
    *(uint8_t*)0x7fff001fef9d = t298;
    *(uint8_t*)0x7fff001fef9c = t299;
    *(uint8_t*)0x7fff001fef9b = t300;
    *(uint8_t*)0x7fff001fef9a = t301;
    *(uint8_t*)0x7fff001fef99 = t302;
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
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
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

    // 0x1403d067b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401813fc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14018140d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429252bc: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429252cb: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0xc9;
    *(uint8_t*)0x7fff001fed3e = 0x2f;
    *(uint8_t*)0x7fff001fed3d = 0x38;
    *(uint8_t*)0x7fff001fed3c = 0x72;
    *(uint8_t*)0x7fff001fed3b = 0xa0;
    *(uint8_t*)0x7fff001fed3a = 0x98;
    *(uint8_t*)0x7fff001fed39 = 0xe8;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x142925389: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v2932;

    // 0x1429253e7: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429253fb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3111;

    // 0x142925409: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x26c415156b0968d;

    // 0x14292540c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14292541c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x26c415156b0968e;

    // 0x14292542a: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = t310;
    *(uint8_t*)0x7fff001fed56 = t311;
    *(uint8_t*)0x7fff001fed55 = t312;
    *(uint8_t*)0x7fff001fed54 = t313;
    *(uint8_t*)0x7fff001fed53 = t314;
    *(uint8_t*)0x7fff001fed52 = t315;
    *(uint8_t*)0x7fff001fed51 = t316;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x14292544f: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t317;
    *(uint8_t*)0x7fff001fecde = t318;
    *(uint8_t*)0x7fff001fecdd = t319;
    *(uint8_t*)0x7fff001fecdc = t320;
    *(uint8_t*)0x7fff001fecdb = t321;
    *(uint8_t*)0x7fff001fecda = t322;
    *(uint8_t*)0x7fff001fecd9 = t323;
    *(uint64_t*)0x7fff001fecd8 = v3230;

    // 0x14292545b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t324;
    *(uint8_t*)0x7fff001fed36 = t325;
    *(uint8_t*)0x7fff001fed35 = t326;
    *(uint8_t*)0x7fff001fed34 = t327;
    *(uint8_t*)0x7fff001fed33 = t328;
    *(uint8_t*)0x7fff001fed32 = t329;
    *(uint8_t*)0x7fff001fed31 = t330;
    *(uint64_t*)0x7fff001fed30 = v3243;

    // 0x142925467: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t331;
    *(uint8_t*)0x7fff001fedd6 = t332;
    *(uint8_t*)0x7fff001fedd5 = t333;
    *(uint8_t*)0x7fff001fedd4 = t334;
    *(uint8_t*)0x7fff001fedd3 = t335;
    *(uint8_t*)0x7fff001fedd2 = t336;
    *(uint8_t*)0x7fff001fedd1 = t337;
    *(uint64_t*)0x7fff001fedd0 = v3256;

    // 0x14292547b: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x3d;
    *(uint64_t*)0x7fff001fed40 = v3271;

    // 0x14292548a: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t338;
    *(uint8_t*)0x7fff001fecd6 = t339;
    *(uint8_t*)0x7fff001fecd5 = t340;
    *(uint8_t*)0x7fff001fecd4 = t341;
    *(uint8_t*)0x7fff001fecd3 = t342;
    *(uint8_t*)0x7fff001fecd2 = t343;
    *(uint8_t*)0x7fff001fecd1 = t344;
    *(uint64_t*)0x7fff001fecd0 = v3284;

    // 0x1429254a1: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t345;
    *(uint8_t*)0x7fff001fed26 = t346;
    *(uint8_t*)0x7fff001fed25 = t347;
    *(uint8_t*)0x7fff001fed24 = t348;
    *(uint8_t*)0x7fff001fed23 = t349;
    *(uint8_t*)0x7fff001fed22 = t350;
    *(uint8_t*)0x7fff001fed21 = t351;
    *(uint64_t*)0x7fff001fed20 = v3299;

    // 0x1429254b0: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t352;
    *(uint8_t*)0x7fff001fed1e = t353;
    *(uint8_t*)0x7fff001fed1d = t354;
    *(uint8_t*)0x7fff001fed1c = t355;
    *(uint8_t*)0x7fff001fed1b = t356;
    *(uint8_t*)0x7fff001fed1a = t357;
    *(uint8_t*)0x7fff001fed19 = t358;
    *(uint64_t*)0x7fff001fed18 = v3312;

    // 0x1429254bf: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t359;
    *(uint8_t*)0x7fff001fed4e = t360;
    *(uint8_t*)0x7fff001fed4d = t361;
    *(uint8_t*)0x7fff001fed4c = t362;
    *(uint8_t*)0x7fff001fed4b = t363;
    *(uint8_t*)0x7fff001fed4a = t364;
    *(uint8_t*)0x7fff001fed49 = t365;
    *(uint64_t*)0x7fff001fed48 = v3325;

    // 0x1429254c9: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x1429254e5: cmp rdx, 0x24
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292550d: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v3211;

    // 0x142925527: cmp r14, rax
    *(bytes<0>*)<sym> = 0x38c57a439ef1a81b;

    // 0x14292552a: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x14292553a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x38c57a439ef1a81c;

    // 0x142925551: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3269;

    // 0x142925572: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001fedc7 = t366;
    *(uint8_t*)0x7fff001fedc6 = t367;
    *(uint8_t*)0x7fff001fedc5 = t368;
    *(uint8_t*)0x7fff001fedc4 = t369;
    *(uint8_t*)0x7fff001fedc3 = t370;
    *(uint8_t*)0x7fff001fedc2 = t371;
    *(uint8_t*)0x7fff001fedc1 = t372;
    *(uint64_t*)0x7fff001fedc0 = v3297;

    // 0x14292559a: mov qword ptr [rcx + r15], r8
    *(uint8_t*)0x7fff001fedc7 = t331;
    *(uint8_t*)0x7fff001fedc6 = t332;
    *(uint8_t*)0x7fff001fedc5 = t333;
    *(uint8_t*)0x7fff001fedc4 = t334;
    *(uint8_t*)0x7fff001fedc3 = t335;
    *(uint8_t*)0x7fff001fedc2 = t336;
    *(uint8_t*)0x7fff001fedc1 = t337;
    *(uint64_t*)0x7fff001fedc0 = v3256;

    // 0x14292561b: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3712;

    // 0x14292563c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3744;

    // 0x14292564d: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x2;
    *(uint64_t*)0x7fff001fedb0 = v3679;

    // 0x142925661: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3495;

    // 0x14292566d: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3816;

    // 0x142925678: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v3831;

    // 0x142925689: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v3856;

    // 0x14292569e: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf0c5e48c96b8132d;

    // 0x1429256b1: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf0c5e48c96b8132e;

    // 0x1429256b8: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3906;

    // 0x1429256c3: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7fff001fedc7 = t373;
    *(uint8_t*)0x7fff001fedc6 = t374;
    *(uint8_t*)0x7fff001fedc5 = t375;
    *(uint8_t*)0x7fff001fedc4 = t376;
    *(uint8_t*)0x7fff001fedc3 = t377;
    *(uint8_t*)0x7fff001fedc2 = t378;
    *(uint8_t*)0x7fff001fedc1 = t379;
    *(uint64_t*)0x7fff001fedc0 = v3919;

    // 0x1429256d7: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x22;
    *(uint8_t*)0x7fff001fedce = 0x5e;
    *(uint8_t*)0x7fff001fedcd = 0xec;
    *(uint8_t*)0x7fff001fedcc = 0x2d;
    *(uint8_t*)0x7fff001fedcb = 0x1f;
    *(uint8_t*)0x7fff001fedca = 0x4a;
    *(uint8_t*)0x7fff001fedc9 = 0xe7;
    *(uint64_t*)0x7fff001fedc8 = v3077;

    // 0x142925705: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v3991;

    // 0x142925719: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4038;

    // 0x142925730: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4067;

    // 0x14292573c: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = t380;
    *(uint8_t*)0x7fff001fed2e = t381;
    *(uint8_t*)0x7fff001fed2d = t382;
    *(uint8_t*)0x7fff001fed2c = t383;
    *(uint8_t*)0x7fff001fed2b = t384;
    *(uint8_t*)0x7fff001fed2a = t385;
    *(uint8_t*)0x7fff001fed29 = t386;
    *(uint64_t*)0x7fff001fed28 = v3564;

    // 0x1429257bf: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4261;

    // 0x1429257d3: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v4280;

    // 0x1429257da: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x1429257e5: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t394;
    *(uint8_t*)0x7fff001fed8e = t395;
    *(uint8_t*)0x7fff001fed8d = t396;
    *(uint8_t*)0x7fff001fed8c = t397;
    *(uint8_t*)0x7fff001fed8b = t398;
    *(uint8_t*)0x7fff001fed8a = t399;
    *(uint8_t*)0x7fff001fed89 = t400;
    *(uint64_t*)0x7fff001fed88 = v4316;

    // 0x14292580c: cmp rdi, rsi
    *(bytes<0>*)<sym> = v4164;

    // 0x142925824: mov qword ptr [r12 + r13], rdi
    *(uint8_t*)0x7fff001fedc7 = t401;
    *(uint8_t*)0x7fff001fedc6 = t402;
    *(uint8_t*)0x7fff001fedc5 = t403;
    *(uint8_t*)0x7fff001fedc4 = t404;
    *(uint8_t*)0x7fff001fedc3 = t405;
    *(uint8_t*)0x7fff001fedc2 = t406;
    *(uint8_t*)0x7fff001fedc1 = t407;
    *(uint64_t*)0x7fff001fedc0 = v4387;

    // 0x142925834: cmp rbx, rsi
    *(bytes<0>*)<sym> = v4219;

    // 0x14292584c: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fedc7 = t408;
    *(uint8_t*)0x7fff001fedc6 = t409;
    *(uint8_t*)0x7fff001fedc5 = t410;
    *(uint8_t*)0x7fff001fedc4 = t411;
    *(uint8_t*)0x7fff001fedc3 = t412;
    *(uint8_t*)0x7fff001fedc2 = t413;
    *(uint8_t*)0x7fff001fedc1 = t414;
    *(uint64_t*)0x7fff001fedc0 = v4452;

    // 0x142925868: cmp r15, qword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t415;

    // 0x14292586c: adc r14d, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t416;

    // 0x14292587e: mov qword ptr [rsi + rdx], rax
    *(uint64_t*)0x7fff001fedc0 = v4532;

    // 0x142925892: cmp r15, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14292589f: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = t417;
    *(uint8_t*)0x7fff001fed5e = t418;
    *(uint8_t*)0x7fff001fed5d = t419;
    *(uint8_t*)0x7fff001fed5c = t420;
    *(uint8_t*)0x7fff001fed5b = t421;
    *(uint8_t*)0x7fff001fed5a = t422;
    *(uint8_t*)0x7fff001fed59 = t423;
    *(uint64_t*)0x7fff001fed58 = v4587;

    // 0x1429258f5: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = t424;
    *(uint8_t*)0x7fff001ff00e = t425;
    *(uint8_t*)0x7fff001ff00d = t426;
    *(uint8_t*)0x7fff001ff00c = t427;
    *(uint8_t*)0x7fff001ff00b = t428;
    *(uint8_t*)0x7fff001ff00a = t429;
    *(uint8_t*)0x7fff001ff009 = t430;
    *(uint64_t*)0x7fff001ff008 = v4672;

    // 0x1429259b2: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v4896;

    // 0x1429259dd: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4942;

    // 0x142925a22: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5019;

    // 0x142925a67: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0xd0;
    *(uint8_t*)0x7fff001fed8e = 0x36;
    *(uint8_t*)0x7fff001fed8d = 0x19;
    *(uint8_t*)0x7fff001fed8c = 0x1c;
    *(uint8_t*)0x7fff001fed8b = 0xe3;
    *(uint8_t*)0x7fff001fed8a = 0xaf;
    *(uint8_t*)0x7fff001fed89 = 0xbb;
    *(uint64_t*)0x7fff001fed88 = v5086;

    // 0x142925aa5: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0x8;
    *(uint8_t*)0x7fff001fed66 = 0x44;
    *(uint8_t*)0x7fff001fed65 = 0x44;
    *(uint8_t*)0x7fff001fed64 = 0x79;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0x4c;
    *(uint8_t*)0x7fff001fed61 = 0x3a;
    *(uint64_t*)0x7fff001fed60 = v5156;

    // 0x142925b70: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5379;

    // 0x142925b8c: mov dword ptr [rbp - 0x50], r8d
    *(uint32_t*)0x7fff001fede0 = 0x1f4aba36;

    // 0x142925b90: add qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5367;

    // 0x142925b9c: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v5439;

    // 0x142925ba3: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5454;

    // 0x142925bb2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5475;

    // 0x142925bba: mov qword ptr [rbp - 0x148], rbx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5490;

    // 0x142925c12: cmp r11, rax
    *(bytes<0>*)<sym> = t431;

    // 0x142925c23: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x4f;
    *(uint8_t*)0x7fff001fed7e = 0x91;
    *(uint8_t*)0x7fff001fed7d = 0x96;
    *(uint8_t*)0x7fff001fed7c = 0xdc;
    *(uint8_t*)0x7fff001fed7b = 0x82;
    *(uint8_t*)0x7fff001fed7a = 0x10;
    *(uint8_t*)0x7fff001fed79 = 0xd4;
    *(uint64_t*)0x7fff001fed78 = v5608;

    // 0x142925c38: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x4f;
    *(uint8_t*)0x7fff001fed76 = 0x91;
    *(uint8_t*)0x7fff001fed75 = 0x96;
    *(uint8_t*)0x7fff001fed74 = 0xdc;
    *(uint8_t*)0x7fff001fed73 = 0x82;
    *(uint8_t*)0x7fff001fed72 = 0x10;
    *(uint8_t*)0x7fff001fed71 = 0xd4;
    *(uint64_t*)0x7fff001fed70 = v5623;

    // 0x142925c79: and ebx, esi
    *(bytes<0>*)<sym> = t432;

    // 0x142925c7b: or ebx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t433;

    // 0x142925c7e: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = t434;
    *(uint8_t*)0x7fff001fedbe = t435;
    *(uint8_t*)0x7fff001fedbd = t436;
    *(uint8_t*)0x7fff001fedbc = t437;
    *(uint8_t*)0x7fff001fedbb = t438;
    *(uint8_t*)0x7fff001fedba = t439;
    *(uint8_t*)0x7fff001fedb9 = t440;
    *(uint64_t*)0x7fff001fedb8 = v5693;

    // 0x142925cf0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x4;
    *(uint8_t*)0x7fff001fecfe = 0x97;
    *(uint8_t*)0x7fff001fecfd = 0x37;
    *(uint8_t*)0x7fff001fecfc = 0x76;
    *(uint8_t*)0x7fff001fecfb = 0x93;
    *(uint8_t*)0x7fff001fecfa = 0x6a;
    *(uint8_t*)0x7fff001fecf9 = 0xbe;
    *(uint64_t*)0x7fff001fecf8 = v5824;

    // 0x142925d0e: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = 0x35;
    *(uint8_t*)0x7fff001fecf6 = 0x67;
    *(uint8_t*)0x7fff001fecf5 = 0xbd;
    *(uint8_t*)0x7fff001fecf4 = 0x66;
    *(uint8_t*)0x7fff001fecf3 = 0xfb;
    *(uint8_t*)0x7fff001fecf2 = 0x7b;
    *(uint8_t*)0x7fff001fecf1 = 0x6f;
    *(uint64_t*)0x7fff001fecf0 = v5864;

    // 0x142925d36: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5907;

    // 0x142925d88: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x3b;
    *(uint8_t*)0x7fff001fed06 = 0xd4;
    *(uint8_t*)0x7fff001fed05 = 0xc2;
    *(uint8_t*)0x7fff001fed04 = 0xaf;
    *(uint8_t*)0x7fff001fed03 = 0x15;
    *(uint8_t*)0x7fff001fed02 = 0xd0;
    *(uint8_t*)0x7fff001fed01 = 0xac;
    *(uint64_t*)0x7fff001fed00 = v6009;

    // 0x142925dc0: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6073;

    // 0x142925dd1: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = 0x57;
    *(uint8_t*)0x7fff001fed86 = 0x85;
    *(uint8_t*)0x7fff001fed85 = 0x9b;
    *(uint8_t*)0x7fff001fed84 = 0xd7;
    *(uint8_t*)0x7fff001fed83 = 0xc0;
    *(uint8_t*)0x7fff001fed82 = 0x8e;
    *(uint8_t*)0x7fff001fed81 = 0x11;
    *(uint64_t*)0x7fff001fed80 = v6102;

    // 0x142925ec7: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6393;

    // 0x142925ee2: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x4f;
    *(uint8_t*)0x7fff001fed0e = 0x91;
    *(uint8_t*)0x7fff001fed0d = 0x96;
    *(uint8_t*)0x7fff001fed0c = 0xdc;
    *(uint8_t*)0x7fff001fed0b = 0x82;
    *(uint8_t*)0x7fff001fed0a = 0x10;
    *(uint8_t*)0x7fff001fed09 = 0xd4;
    *(uint64_t*)0x7fff001fed08 = v6280;

    // 0x142925f10: mov word ptr [rdi + rcx], r15w
    *(uint16_t*)0x7fff001fedc0 = 0xba36;

    // 0x142925f2c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x15c3f390ca74f824;

    // 0x142925f40: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6522;

    // 0x142925f76: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = 0x7e;
    *(uint8_t*)0x7fff001fede6 = 0x68;
    *(uint8_t*)0x7fff001fede5 = 0xe4;
    *(uint8_t*)0x7fff001fede4 = 0xa9;
    *(uint8_t*)0x7fff001fede3 = 0xc6;
    *(uint8_t*)0x7fff001fede2 = 0xfa;
    *(uint8_t*)0x7fff001fede1 = 0xec;
    *(uint64_t*)0x7fff001fede0 = v6593;

    // 0x1429260a2: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6943;

    // 0x1429260b9: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x4f;
    *(uint8_t*)0x7fff001fee1e = 0x91;
    *(uint8_t*)0x7fff001fee1d = 0x96;
    *(uint8_t*)0x7fff001fee1c = 0xdc;
    *(uint8_t*)0x7fff001fee1b = 0x82;
    *(uint8_t*)0x7fff001fee1a = 0x10;
    *(uint8_t*)0x7fff001fee19 = 0xba;
    *(uint64_t*)0x7fff001fee18 = v6971;

    // 0x1429260f7: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t441;
    *(uint8_t*)0x7fff001fedf6 = t442;
    *(uint8_t*)0x7fff001fedf5 = t443;
    *(uint8_t*)0x7fff001fedf4 = t444;
    *(uint8_t*)0x7fff001fedf3 = t445;
    *(uint8_t*)0x7fff001fedf2 = t446;
    *(uint8_t*)0x7fff001fedf1 = t447;
    *(uint64_t*)0x7fff001fedf0 = v7046;

    // 0x14292612b: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6988;

    // 0x142926147: test cl, cl
    *(bytes<0>*)<sym> = 0x1e;

    // 0x14292614f: cmp cl, dl
    *(bytes<0>*)<sym> = 0x1d;

    // 0x142926162: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x4f;
    *(uint8_t*)0x7fff001fee0e = 0x91;
    *(uint8_t*)0x7fff001fee0d = 0x96;
    *(uint8_t*)0x7fff001fee0c = 0xdc;
    *(uint8_t*)0x7fff001fee0b = 0x82;
    *(uint8_t*)0x7fff001fee0a = 0x10;
    *(uint8_t*)0x7fff001fee09 = 0xba;
    *(uint64_t*)0x7fff001fee08 = v7241;

    // 0x1429261db: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xfd;
    *(uint8_t*)0x7fff001fed9e = 0x3d;
    *(uint8_t*)0x7fff001fed9d = 0xcb;
    *(uint8_t*)0x7fff001fed9c = 0x2c;
    *(uint8_t*)0x7fff001fed9b = 0xa0;
    *(uint8_t*)0x7fff001fed9a = 0x5e;
    *(uint8_t*)0x7fff001fed99 = 0x40;
    *(uint64_t*)0x7fff001fed98 = v7351;

    // 0x1429261f6: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7371;

    // 0x142926201: mov qword ptr [rbp - 0xc8], r15
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7340;

    // 0x14292622d: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x13;
    *(uint8_t*)0x7fff001fed91 = 0xe4;
    *(uint64_t*)0x7fff001fed90 = v7458;

    // 0x142926250: mov qword ptr [rbp - 0x10], r14
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7504;

    // 0x14292630d: and r11d, 0x152e533
    *(bytes<0>*)<sym> = t448;

    // 0x142926314: cmp rdx, r13
    *(bytes<0>*)<sym> = t449;

    // 0x142926317: adc r15d, 0
    *(bytes<0>*)<sym> = t450;

    // 0x14292631e: cmp rdx, rcx
    *(bytes<0>*)<sym> = t451;

    // 0x142926321: sbb r15d, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x142926336: mov qword ptr [r14 + r11], rdx
    *(uint8_t*)0x7fff001fedc7 = 0xd0;
    *(uint8_t*)0x7fff001fedc6 = 0x36;
    *(uint8_t*)0x7fff001fedc5 = 0x19;
    *(uint8_t*)0x7fff001fedc4 = 0x1c;
    *(uint8_t*)0x7fff001fedc3 = 0xe3;
    *(uint8_t*)0x7fff001fedc2 = 0xaf;
    *(uint8_t*)0x7fff001fedc1 = 0xbb;
    *(uint64_t*)0x7fff001fedc0 = v7785;

    // 0x14292633a: add r15d, 0x1a97299
    *(bytes<0>*)<sym> = t453;

    // 0x14292643d: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t454;
    *(uint8_t*)0x7fff001fedd6 = t455;
    *(uint8_t*)0x7fff001fedd5 = t456;
    *(uint8_t*)0x7fff001fedd4 = t457;
    *(uint8_t*)0x7fff001fedd3 = t458;
    *(uint8_t*)0x7fff001fedd2 = t459;
    *(uint8_t*)0x7fff001fedd1 = t460;
    *(uint64_t*)0x7fff001fedd0 = v8119;

    // 0x142926448: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t454;
    *(uint8_t*)0x7fff001fee46 = t455;
    *(uint8_t*)0x7fff001fee45 = t456;
    *(uint8_t*)0x7fff001fee44 = t457;
    *(uint8_t*)0x7fff001fee43 = t458;
    *(uint8_t*)0x7fff001fee42 = t459;
    *(uint8_t*)0x7fff001fee41 = t460;
    *(uint64_t*)0x7fff001fee40 = v8119;

    // 0x14292644c: mov qword ptr [r12 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t461;
    *(uint8_t*)0x7fff001fee4e = t462;
    *(uint8_t*)0x7fff001fee4d = t463;
    *(uint8_t*)0x7fff001fee4c = t464;
    *(uint8_t*)0x7fff001fee4b = t465;
    *(uint8_t*)0x7fff001fee4a = t466;
    *(uint8_t*)0x7fff001fee49 = t467;
    *(uint64_t*)0x7fff001fee48 = v7574;

    // 0x142926451: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t468;
    *(uint8_t*)0x7fff001fee76 = t469;
    *(uint8_t*)0x7fff001fee75 = t470;
    *(uint8_t*)0x7fff001fee74 = t471;
    *(uint8_t*)0x7fff001fee73 = t472;
    *(uint8_t*)0x7fff001fee72 = t473;
    *(uint8_t*)0x7fff001fee71 = t474;
    *(uint64_t*)0x7fff001fee70 = v7893;

    // 0x142926456: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t475;
    *(uint8_t*)0x7fff001fee96 = t476;
    *(uint8_t*)0x7fff001fee95 = t477;
    *(uint8_t*)0x7fff001fee94 = t478;
    *(uint8_t*)0x7fff001fee93 = t479;
    *(uint8_t*)0x7fff001fee92 = t480;
    *(uint8_t*)0x7fff001fee91 = t481;
    *(uint64_t*)0x7fff001fee90 = v7986;

    // 0x14292645b: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t482;
    *(uint8_t*)0x7fff001feece = t483;
    *(uint8_t*)0x7fff001feecd = t484;
    *(uint8_t*)0x7fff001feecc = t485;
    *(uint8_t*)0x7fff001feecb = t486;
    *(uint8_t*)0x7fff001feeca = t487;
    *(uint8_t*)0x7fff001feec9 = t488;
    *(uint64_t*)0x7fff001feec8 = v8060;

    // 0x1429264ff: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8350;

    // 0x142926611: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t489;
    *(uint8_t*)0x7fff001fef36 = t490;
    *(uint8_t*)0x7fff001fef35 = t491;
    *(uint8_t*)0x7fff001fef34 = t492;
    *(uint8_t*)0x7fff001fef33 = t493;
    *(uint8_t*)0x7fff001fef32 = t494;
    *(uint8_t*)0x7fff001fef31 = t495;
    *(uint64_t*)0x7fff001fef30 = v8742;

    // 0x142926664: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t496;
    *(uint8_t*)0x7fff001fef46 = t497;
    *(uint8_t*)0x7fff001fef45 = t498;
    *(uint8_t*)0x7fff001fef44 = t499;
    *(uint8_t*)0x7fff001fef43 = t500;
    *(uint8_t*)0x7fff001fef42 = t501;
    *(uint8_t*)0x7fff001fef41 = t502;
    *(uint64_t*)0x7fff001fef40 = v8831;

    // 0x14292669e: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t503;
    *(uint8_t*)0x7fff001fef96 = t504;
    *(uint8_t*)0x7fff001fef95 = t505;
    *(uint8_t*)0x7fff001fef94 = t506;
    *(uint8_t*)0x7fff001fef93 = t507;
    *(uint8_t*)0x7fff001fef92 = t508;
    *(uint8_t*)0x7fff001fef91 = t509;
    *(uint64_t*)0x7fff001fef90 = v8916;

    // 0x1429266ef: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t510;
    *(uint8_t*)0x7fff001fef9e = t511;
    *(uint8_t*)0x7fff001fef9d = t512;
    *(uint8_t*)0x7fff001fef9c = t513;
    *(uint8_t*)0x7fff001fef9b = t514;
    *(uint8_t*)0x7fff001fef9a = t515;
    *(uint8_t*)0x7fff001fef99 = t516;
    *(uint64_t*)0x7fff001fef98 = v9018;

    // 0x142926805: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9280;

    // 0x142926847: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t517;
    *(uint8_t*)0x7fff001fefb6 = t518;
    *(uint8_t*)0x7fff001fefb5 = t519;
    *(uint8_t*)0x7fff001fefb4 = t520;
    *(uint8_t*)0x7fff001fefb3 = t521;
    *(uint8_t*)0x7fff001fefb2 = t522;
    *(uint8_t*)0x7fff001fefb1 = t523;
    *(uint64_t*)0x7fff001fefb0 = v9377;

    // 0x14292688d: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t524;
    *(uint8_t*)0x7fff001fefde = t525;
    *(uint8_t*)0x7fff001fefdd = t526;
    *(uint8_t*)0x7fff001fefdc = t527;
    *(uint8_t*)0x7fff001fefdb = t528;
    *(uint8_t*)0x7fff001fefda = t529;
    *(uint8_t*)0x7fff001fefd9 = t530;
    *(uint64_t*)0x7fff001fefd8 = v9466;

    // 0x1429268b0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x44;
    *(uint8_t*)0x7fff001fefe6 = 0x41;
    *(uint8_t*)0x7fff001fefe5 = 0xd4;
    *(uint8_t*)0x7fff001fefe4 = 0xcf;
    *(uint8_t*)0x7fff001fefe3 = 0x1b;
    *(uint8_t*)0x7fff001fefe2 = 0xd;
    *(uint8_t*)0x7fff001fefe1 = 0xfd;
    *(uint64_t*)0x7fff001fefe0 = v9496;

    // 0x1429268eb: mov qword ptr [r12 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x40;
    *(uint8_t*)0x7fff001fefea = 0x41;
    *(uint8_t*)0x7fff001fefe9 = 0x82;
    *(uint64_t*)0x7fff001fefe8 = v9551;

    // 0x14046822e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x82;
    *(uint64_t*)0x7fff001fee38 = 0x140468233;

    // 0x14046823b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x82;
    *(uint64_t*)0x7fff001feff8 = 0x14046823f;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t541;
    *(uint8_t*)0x0 = t541;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t542;
    *(uint8_t*)0x0 = t542;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t543;
    *(uint8_t*)0x0 = t543;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t544;
    *(uint8_t*)0x0 = t544;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t545;
    *(uint8_t*)0x0 = t545;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t546;
    *(uint8_t*)0x0 = t546;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t547;
    *(uint8_t*)0x0 = t547;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t548;
    *(uint8_t*)0x0 = t548;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t549;
    *(uint8_t*)0x0 = t549;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t550;
    *(uint8_t*)0x0 = t550;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t551;
    *(uint8_t*)0x0 = t551;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t552;
    *(uint8_t*)0x0 = t552;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t553;
    *(uint8_t*)0x0 = t553;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t554;
    *(uint8_t*)0x0 = t554;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t555;
    *(uint8_t*)0x0 = t555;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t556;
    *(uint8_t*)0x0 = t556;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t557;
    *(uint8_t*)0x0 = t557;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t558;
    *(uint8_t*)0x0 = t558;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t559;
    *(uint8_t*)0x0 = t559;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t560;
    *(uint8_t*)0x0 = t560;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t561;
    *(uint8_t*)0x0 = t561;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t562;
    *(uint8_t*)0x0 = t562;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t563;
    *(uint8_t*)0x0 = t563;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t564;
    *(uint8_t*)0x0 = t564;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t565;
    *(uint8_t*)0x0 = t565;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t566;
    *(uint8_t*)0x0 = t566;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t567;
    *(uint8_t*)0x0 = t567;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t568;
    *(uint8_t*)0x0 = t568;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t569;
    *(uint8_t*)0x0 = t569;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t570;
    *(uint8_t*)0x0 = t570;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t571;
    *(uint8_t*)0x0 = t571;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t572;
    *(uint8_t*)0x0 = t572;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;
```
