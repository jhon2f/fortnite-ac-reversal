# Devirtualized pseudocode — chain driver_1403ce403

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce403` |
| seed | `0xb04b87c06445da30` |
| insns_emulated | `3887` |
| expected_insns | `1359` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x248e85227ebf8bf0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1282 |
| raw mem_writes | 6475 |
| stmts after lifting | 2965 |
| constant-only writes before fold | 1399 |
| constant-only writes after fold  | 1399 |
| byte-stores coalesced | 153 |
| stmts killed by DCE | 858 |
| CSE duplicate RHS avoided | 104 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.67 |

## Final register state (meta.final_regs)

```
   rax = 0x248e85227ebf78e8
   rcx = 0x19356b034dc52e1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x7fff001ff028
   rsp = 0x7fff001fefa8
   rip = 0x248e85227ebf8bf2
```

## CSE common sub-expressions

```
    t1 = (v5609 ^ v5605)
    t2 = (v5611 * v5605)
    t3 = (v5622 >> 0x3c)
    t4 = (v5631 >> 0x20)
    t5 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
    t6 = (v5640 ^ v5618)
    t7 = (v5656 ^ v5654)
    t8 = (v5660 * v5654)
    t9 = (v5671 >> 0x3c)
   t10 = (v5680 >> 0x20)
   t11 = (v5682 >> (zext<64>(extract<7:0>(v5673)) & 0x3f))
   t12 = (v5647 * v5605)
   t13 = (v5689 ^ v5667)
   t14 = (v5700 * v5654)
   t15 = (v5707 ^ v5696)
   t16 = (v5720 ^ v5718)
   t17 = (v5722 * v5718)
   t18 = (v5733 >> 0x3c)
   t19 = (v5742 >> 0x20)
   t20 = (v5744 >> (zext<64>(extract<7:0>(v5735)) & 0x3f))
   t21 = (v5758 ^ v5711)
   t22 = (v5751 ^ v5729)
   t23 = (v5767 * v5718)
   t24 = (v5774 ^ v5696)
   t25 = (v5785 ^ v5778)
   t26 = (v5787 | v5760)
   t27 = (v5803 ^ v5801)
   t28 = (v5805 * v5801)
   t29 = (v5816 >> 0x3c)
   t30 = (v5825 >> 0x20)
   t31 = (v5827 >> (zext<64>(extract<7:0>(v5818)) & 0x3f))
   t32 = (v5834 ^ v5812)
   t33 = (v5841 * v5801)
   t34 = (v5848 ^ v5696)
   t35 = (v5859 ^ v5852)
   t36 = (v5861 | v5794)
   t37 = concat(0x0, ((v5941 == 1) ? 0x1 : 0x0))
   t38 = (v5947 ^ v5945)
   t39 = (v5949 * v5945)
   t40 = (v5960 >> 0x3c)
   t41 = (v5969 >> 0x20)
   t42 = (v5971 >> (zext<64>(extract<7:0>(v5962)) & 0x3f))
   t43 = zext<?>(v5985)
   t44 = (v5978 ^ v5956)
   t45 = (v6004 * v5945)
   t46 = (v6011 ^ v5696)
   t47 = (v6033 - v5894)
   t48 = (v6035 - v5925)
   t49 = (v6051 + v6043)
   t50 = (v6053 * v5986)
   t51 = (v5925 + v6061)
   t52 = (v6069 - v6065)
   t53 = (v6089 ^ v6085)
   t54 = (v6091 * v6085)
   t55 = (v6102 >> 0x3c)
   t56 = (v6111 >> 0x20)
   t57 = (v6113 >> (zext<64>(extract<7:0>(v6104)) & 0x3f))
   t58 = (v6120 ^ v6098)
   t59 = (v6136 ^ v6134)
   t60 = (v6138 * v6134)
   t61 = (v6149 >> 0x3c)
   t62 = (v6158 >> 0x20)
   t63 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
   t64 = (v6127 * v6085)
   t65 = (v6167 ^ v6145)
   t66 = (v6178 * v6134)
   t67 = (v6174 ^ v6185)
   t68 = (v6198 ^ v6196)
   t69 = (v6200 * v6196)
   t70 = (v6211 >> 0x3c)
   t71 = (v6220 >> 0x20)
   t72 = (v6222 >> (zext<64>(extract<7:0>(v6213)) & 0x3f))
   t73 = (v6236 ^ v6189)
   t74 = (v6229 ^ v6207)
   t75 = (v6245 * v6196)
   t76 = (v6252 ^ v6185)
   t77 = (v6263 ^ v6256)
   t78 = (v6265 | v6238)
   t79 = (v6281 ^ v6279)
   t80 = (v6283 * v6279)
   t81 = (v6294 >> 0x3c)
   t82 = (v6303 >> 0x20)
   t83 = (v6305 >> (zext<64>(extract<7:0>(v6296)) & 0x3f))
   t84 = (v6312 ^ v6290)
   t85 = (v6319 * v6279)
   t86 = (v6326 ^ v6185)
   t87 = (v6337 ^ v6330)
   t88 = (v6339 | v6272)
   t89 = concat(0x0, ((v6379 == 1) ? 0x1 : 0x0))
   t90 = (v6087 ^ v6385)
   t91 = (v6387 * v6385)
   t92 = (v6398 >> 0x3c)
   t93 = (v6407 >> 0x20)
   t94 = (v6409 >> (zext<64>(extract<7:0>(v6400)) & 0x3f))
   t95 = zext<?>(v6423)
   t96 = (v6416 ^ v6394)
   t97 = (v6431 * v6385)
   t98 = (v6438 ^ v6185)
   t99 = (v6442 - v5894)
  t100 = (v6460 - v5925)
  t101 = (v6468 - v6061)
  t102 = (v6476 - v6361)
  t103 = (v6492 + v6484)
  t104 = (v6512 + v6065)
  t105 = (v6520 + v6361)
  t106 = (v6494 * v6424)
  t107 = (v6528 + v6540)
  t108 = (v6542 + v6536)
  t109 = (v6615 * v6611)
  t110 = (v6642 + v6617)
  t111 = (v6661 * v6613)
  t112 = (v6663 - v6657)
  t113 = (v6675 | v5912)
  t114 = (v6667 * v6697)
  t115 = (v6617 + v6598)
  t116 = (v6719 - v6657)
  t117 = (v6657 + v6715)
  t118 = (v6727 - v6715)
  t119 = (v6751 * v6613)
  t120 = (v6753 + v6735)
  t121 = (v6765 * v6613)
  t122 = (v6772 - v6735)
  t123 = (v6757 + v6795)
  t124 = (v6776 - v6795)
  t125 = (v6807 * v6424)
  t126 = (v6815 + v6799)
  t127 = zext<?>(v6853)
  t128 = zext<?>(v6856)
  t129 = zext<?>(v6864)
  t130 = zext<?>(v6867)
  t131 = zext<?>(v6875)
  t132 = zext<?>(v6884)
  t133 = zext<?>(v6887)
  t134 = zext<?>(v6895)
  t135 = zext<?>(v6904)
  t136 = zext<?>(v6913)
  t137 = zext<?>(v6922)
  t138 = (v6930 >> 0x1f)
  t139 = zext<?>(v6939)
  t140 = zext<?>(v6942)
  t141 = (v6950 >> 0x1e)
  t142 = zext<?>(v6959)
  t143 = concat(0x0, (((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6992)
  t145 = zext<?>(v7003)
  t146 = zext<?>(v7012)
  t147 = (v7013 << 0x1f)
  t148 = (v6923 | v7023)
  t149 = zext<?>(v7037)
  t150 = (v7045 >> 0x3e)
  t151 = zext<?>(v7054)
  t152 = zext<?>(v7062)
  t153 = zext<?>(v7071)
  t154 = concat(extract<63:8>(v7072), ((v7085 == 1) ? 0x1 : 0x0))
  t155 = concat(0x0, ((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7085 == 1) ? 0x1 : 0x0)))
  t156 = concat(extract<63:8>(v7072), (((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0))
  t157 = concat(extract<63:8>(v7072), ((((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0) | ((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7085 == 1) ? 0x1 : 0x0))))
  t158 = concat(extract<63:8>(v7047), (extract<7:0>(v7047) + zext<?>(v7115)))
  t159 = concat(extract<63:8>(v7047), ((extract<7:0>(v7047) + zext<?>(v7115)) - (((((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0) | ((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7085 == 1) ? 0x1 : 0x0))) + zext<?>(v7129))))
  t160 = concat(extract<63:8>(v7047), (((extract<7:0>(v7047) + zext<?>(v7115)) - (((((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0) | ((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7085 == 1) ? 0x1 : 0x0))) + zext<?>(v7129))) + 0x2))
  t161 = zext<?>(v7148)
  t162 = (v7149 << 0x3e)
  t163 = (v7030 & v7158)
  t164 = (v7160 | v7151)
  t165 = (v7230 - v7167)
  t166 = (v7232 * v7212)
  t167 = (v7244 | v6365)
  t168 = zext<?>(v7257)
  t169 = zext<?>(v7260)
  t170 = zext<?>(v7268)
  t171 = zext<?>(v7271)
  t172 = zext<?>(v7279)
  t173 = zext<?>(v7288)
  t174 = zext<?>(v7291)
  t175 = zext<?>(v7299)
  t176 = zext<?>(v7308)
  t177 = zext<?>(v7311)
  t178 = zext<?>(v7320)
  t179 = (v7328 >> 0x19)
  t180 = zext<?>(v7337)
  t181 = zext<?>(v7340)
  t182 = (v7348 >> 0x18)
  t183 = zext<?>(v7357)
  t184 = concat(0x0, (((~(v7374) & ~(v7378)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7407)
  t186 = zext<?>(v7418)
  t187 = zext<?>(v7427)
  t188 = (v7428 << 0x19)
  t189 = (v7321 | v7438)
  t190 = zext<?>(v7452)
  t191 = (v7460 >> 0x32)
  t192 = (v7469 >> 0x31)
  t193 = zext<?>(v7478)
  t194 = zext<?>(v7486)
  t195 = zext<?>(v7494)
  t196 = zext<?>(v7503)
  t197 = concat(0x0, ((v7524 == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v7528)
  t199 = concat(0x0, (((~(v7545) & ~(v7549)) == 1) ? 0x1 : 0x0))
  t200 = zext<?>(v7570)
  t201 = zext<?>(v7578)
  t202 = concat(extract<63:16>(v7462), (extract<15:0>(v7462) + zext<?>(v7589)))
  t203 = zext<?>(v7603)
  t204 = zext<?>(v7612)
  t205 = (v7613 << 0x32)
  t206 = (v7445 & v7628)
  t207 = (v7630 | v7621)
  t208 = (v7637 - v7167)
  t209 = (v7655 - v7240)
  t210 = (v7663 * v7246)
  t211 = (v7671 + v7240)
  t212 = (v7675 + v7167)
  t213 = (v7714 | v7246)
  t214 = (v7743 | v7758)
  t215 = (v7706 * v7760)
  t216 = (v7778 + v7704)
  t217 = (v7167 - v7801)
  t218 = (v7817 - v7801)
  t219 = (v7819 - v7811)
  t220 = (v7811 + v7801)
  t221 = (v7827 * v7745)
  t222 = (v7843 + v7835)
  t223 = (v7866 - v7868)
  t224 = (v7884 - v7868)
  t225 = (v7868 + v7878)
  t226 = (v7886 - v7878)
  t227 = (v7902 * v7745)
  t228 = (v7910 + v7894)
  t229 = (v8187 - v8180)
  t230 = (v8197 | v7246)
  t231 = (v8206 * v8189)
  t232 = (v8213 + v8180)
  t233 = zext<?>(v8238)
  t234 = (v8243 - v8239)
  t235 = (v8253 + v8239)
  t236 = (v8291 & v8278)
  t237 = (v8236 >> 0x1a)
  t238 = (v8311 & v8278)
  t239 = zext<?>(v8448)
  t240 = (v8476 >> 0x18)
  t241 = -(v8265)
  t242 = (v8503 * v6697)
  t243 = zext<?>(v8535)
  t244 = zext<?>(v8543)
  t245 = (v8551 >> 0x19)
  t246 = zext<?>(v8578)
  t247 = concat(0x0, (((~(v8596) & ~(v8600)) == 1) ? 0x1 : 0x0))
  t248 = zext<?>(v8628)
  t249 = zext<?>(v8639)
  t250 = zext<?>(v8663)
  t251 = (v8655 << 0x19)
  t252 = (v8544 | v8678)
  t253 = (v8692 >> 0x32)
  t254 = concat(0x0, (((~(v8721) & ~(v8725)) == 1) ? 0x1 : 0x0))
  t255 = zext<?>(v8729)
  t256 = concat(0x0, ((v8750 == 1) ? 0x1 : 0x0))
  t257 = zext<?>(v8754)
  t258 = zext<?>(v8762)
  t259 = (v8776 >> 0x34)
  t260 = (v8894 >> 0x31)
  t261 = zext<?>(v9085)
  t262 = zext<?>(v9096)
  t263 = (v8685 & v9113)
  t264 = (v9105 << 0x32)
  t265 = (v9115 | v9122)
  t266 = (v9136 - v9138)
  t267 = (v9138 + v9148)
  t268 = (v9140 - v9148)
  t269 = (v9158 * v9166)
  t270 = (v9168 + v9150)
  t271 = (v9191 - v9193)
  t272 = (v9205 | v9207)
  t273 = (v9209 * v9195)
  t274 = (v9222 - v9216)
  t275 = (v9230 * v9166)
  t276 = (v9238 + v9216)
  t277 = (v9242 + v9193)
  t278 = (v9290 + v9282)
  t279 = (v9282 + v7637)
  t280 = (v9292 * v9308)
  t281 = (v9300 - v9310)
  t282 = (v9310 + v9273)
  t283 = (v9330 + v9322)
  t284 = (v9314 * v9166)
  t285 = (v9332 + v9340)
  t286 = (v9363 - v9365)
  t287 = (v9367 * v7760)
  t288 = (v9375 + v9365)
  t289 = (v9431 - v9407)
  t290 = (v9433 - v9427)
  t291 = (v9441 * v7736)
  t292 = (v9449 + v9427)
  t293 = (v9453 + v9407)
  t294 = (v9521 * v9523)
  t295 = (v9525 - v9513)
  t296 = (v9529 * v9203)
  t297 = (v9523 - v9513)
  t298 = (v9513 + v9537)
  t299 = (v9541 - v9537)
  t300 = (v9557 * v9166)
  t301 = (v9565 + v9549)
  t302 = (v9588 - v9590)
  t303 = (v9600 * v9592)
  t304 = (v9129 - v9590)
  t305 = (v9606 - v9602)
  t306 = (v9592 - v9602)
  t307 = (v9602 + v9590)
  t308 = (v9630 + v9640)
  t309 = (v9622 - v9640)
  t310 = (v9652 * v9660)
  t311 = (v9662 + v9644)
  t312 = (v9747 + v9725)
  t313 = (v9749 - v9743)
  t314 = (v9767 + v9765)
  t315 = (v9769 * v5986)
  t316 = (v9725 + v6442)
  t317 = (v9781 - v9743)
  t318 = (v9789 + v9777)
  t319 = (v9797 - v9777)
  t320 = (v9821 + v9813)
  t321 = (v9823 * v9660)
  t322 = (v9831 + v9805)
  t323 = (v9939 * v9203)
  t324 = (v9925 - v9947)
  t325 = (v9959 + v9951)
  t326 = (v9951 - v9969)
  t327 = (v9983 + v9981)
  t328 = (v9985 * v9660)
  t329 = (v9997 + v9947)
  t330 = (v10005 + v9969)
  t331 = (v10013 + v9993)
  t332 = (v10029 + v10021)
  t333 = (v10031 + v6550)
  t334 = (v10213 * v10211)
  t335 = (v10219 >> 0x20)
  t336 = (v10228 >> 0x3c)
  t337 = (v10221 >> (zext<64>(extract<7:0>(v10230)) & 0x3f))
  t338 = (v10237 ^ v10215)
  t339 = (v10244 * v10211)
  t340 = (v10251 ^ v10079)
  t341 = (v10275 * v10255)
  t342 = (v10281 ^ v10079)
  t343 = (v10283 ^ v10277)
  t344 = (v10255 * v10209)
  t345 = (v10301 - v10297)
  t346 = extract<63:56>(v2048)
  t347 = extract<55:48>(v2048)
  t348 = extract<47:40>(v2048)
  t349 = extract<39:32>(v2048)
  t350 = extract<31:24>(v2048)
  t351 = extract<23:16>(v2048)
  t352 = extract<15:8>(v2048)
  t353 = extract<63:56>(v2050)
  t354 = extract<55:48>(v2050)
  t355 = extract<47:40>(v2050)
  t356 = extract<39:32>(v2050)
  t357 = extract<31:24>(v2050)
  t358 = extract<23:16>(v2050)
  t359 = extract<15:8>(v2050)
  t360 = extract<63:56>(v2054)
  t361 = extract<55:48>(v2054)
  t362 = extract<47:40>(v2054)
  t363 = extract<39:32>(v2054)
  t364 = extract<31:24>(v2054)
  t365 = extract<23:16>(v2054)
  t366 = extract<15:8>(v2054)
  t367 = extract<63:56>(v2058)
  t368 = extract<55:48>(v2058)
  t369 = extract<47:40>(v2058)
  t370 = extract<39:32>(v2058)
  t371 = extract<31:24>(v2058)
  t372 = extract<23:16>(v2058)
  t373 = extract<15:8>(v2058)
  t374 = extract<63:56>(v2056)
  t375 = extract<55:48>(v2056)
  t376 = extract<47:40>(v2056)
  t377 = extract<39:32>(v2056)
  t378 = extract<31:24>(v2056)
  t379 = extract<23:16>(v2056)
  t380 = extract<15:8>(v2056)
  t381 = extract<63:56>(v2051)
  t382 = extract<55:48>(v2051)
  t383 = extract<47:40>(v2051)
  t384 = extract<39:32>(v2051)
  t385 = extract<31:24>(v2051)
  t386 = extract<23:16>(v2051)
  t387 = extract<15:8>(v2051)
  t388 = extract<63:56>(v2053)
  t389 = extract<55:48>(v2053)
  t390 = extract<47:40>(v2053)
  t391 = extract<39:32>(v2053)
  t392 = extract<31:24>(v2053)
  t393 = extract<23:16>(v2053)
  t394 = extract<15:8>(v2053)
  t395 = extract<63:56>(v2055)
  t396 = extract<55:48>(v2055)
  t397 = extract<47:40>(v2055)
  t398 = extract<39:32>(v2055)
  t399 = extract<31:24>(v2055)
  t400 = extract<23:16>(v2055)
  t401 = extract<15:8>(v2055)
  t402 = extract<63:56>(v2057)
  t403 = extract<55:48>(v2057)
  t404 = extract<47:40>(v2057)
  t405 = extract<39:32>(v2057)
  t406 = extract<31:24>(v2057)
  t407 = extract<23:16>(v2057)
  t408 = extract<15:8>(v2057)
  t409 = extract<63:56>(v2403)
  t410 = extract<55:48>(v2403)
  t411 = extract<47:40>(v2403)
  t412 = extract<39:32>(v2403)
  t413 = extract<31:24>(v2403)
  t414 = extract<23:16>(v2403)
  t415 = extract<15:8>(v2403)
  t416 = extract<63:56>(v2059)
  t417 = extract<55:48>(v2059)
  t418 = extract<47:40>(v2059)
  t419 = extract<39:32>(v2059)
  t420 = extract<31:24>(v2059)
  t421 = extract<23:16>(v2059)
  t422 = extract<15:8>(v2059)
  t423 = extract<63:56>(v2049)
  t424 = extract<55:48>(v2049)
  t425 = extract<47:40>(v2049)
  t426 = extract<39:32>(v2049)
  t427 = extract<31:24>(v2049)
  t428 = extract<23:16>(v2049)
  t429 = extract<15:8>(v2049)
  t430 = extract<63:56>(v2805)
  t431 = extract<55:48>(v2805)
  t432 = extract<47:40>(v2805)
  t433 = extract<39:32>(v2805)
  t434 = extract<31:24>(v2805)
  t435 = extract<23:16>(v2805)
  t436 = extract<15:8>(v2805)
  t437 = extract<63:56>(v2921)
  t438 = extract<55:48>(v2921)
  t439 = extract<47:40>(v2921)
  t440 = extract<39:32>(v2921)
  t441 = extract<31:24>(v2921)
  t442 = extract<23:16>(v2921)
  t443 = extract<15:8>(v2921)
  t444 = extract<63:56>(v3004)
  t445 = extract<55:48>(v3004)
  t446 = extract<47:40>(v3004)
  t447 = extract<39:32>(v3004)
  t448 = extract<31:24>(v3004)
  t449 = extract<23:16>(v3004)
  t450 = extract<15:8>(v3004)
  t451 = extract<63:56>(v3017)
  t452 = extract<55:48>(v3017)
  t453 = extract<47:40>(v3017)
  t454 = extract<39:32>(v3017)
  t455 = extract<31:24>(v3017)
  t456 = extract<23:16>(v3017)
  t457 = extract<15:8>(v3017)
  t458 = extract<63:56>(v3043)
  t459 = extract<55:48>(v3043)
  t460 = extract<47:40>(v3043)
  t461 = extract<39:32>(v3043)
  t462 = extract<31:24>(v3043)
  t463 = extract<23:16>(v3043)
  t464 = extract<15:8>(v3043)
  t465 = extract<63:56>(v3069)
  t466 = extract<55:48>(v3069)
  t467 = extract<47:40>(v3069)
  t468 = extract<39:32>(v3069)
  t469 = extract<31:24>(v3069)
  t470 = extract<23:16>(v3069)
  t471 = extract<15:8>(v3069)
  t472 = extract<63:56>(v3082)
  t473 = extract<55:48>(v3082)
  t474 = extract<47:40>(v3082)
  t475 = extract<39:32>(v3082)
  t476 = extract<31:24>(v3082)
  t477 = extract<23:16>(v3082)
  t478 = extract<15:8>(v3082)
  t479 = extract<63:56>(v3095)
  t480 = extract<55:48>(v3095)
  t481 = extract<47:40>(v3095)
  t482 = extract<39:32>(v3095)
  t483 = extract<31:24>(v3095)
  t484 = extract<23:16>(v3095)
  t485 = extract<15:8>(v3095)
  t486 = extract<63:56>(v3108)
  t487 = extract<55:48>(v3108)
  t488 = extract<47:40>(v3108)
  t489 = extract<39:32>(v3108)
  t490 = extract<31:24>(v3108)
  t491 = extract<23:16>(v3108)
  t492 = extract<15:8>(v3108)
  t493 = extract<63:56>(v3121)
  t494 = extract<55:48>(v3121)
  t495 = extract<47:40>(v3121)
  t496 = extract<39:32>(v3121)
  t497 = extract<31:24>(v3121)
  t498 = extract<23:16>(v3121)
  t499 = extract<15:8>(v3121)
  t500 = extract<63:56>(v3134)
  t501 = extract<55:48>(v3134)
  t502 = extract<47:40>(v3134)
  t503 = extract<39:32>(v3134)
  t504 = extract<31:24>(v3134)
  t505 = extract<23:16>(v3134)
  t506 = extract<15:8>(v3134)
  t507 = extract<63:56>(v3583)
  t508 = extract<55:48>(v3583)
  t509 = extract<47:40>(v3583)
  t510 = extract<39:32>(v3583)
  t511 = extract<31:24>(v3583)
  t512 = extract<23:16>(v3583)
  t513 = extract<15:8>(v3583)
  t514 = (extract<31:0>(v5943) & 0x1)
  t515 = extract<63:56>(v5986)
  t516 = extract<55:48>(v5986)
  t517 = extract<47:40>(v5986)
  t518 = extract<39:32>(v5986)
  t519 = extract<31:24>(v5985)
  t520 = extract<23:16>(v5985)
  t521 = extract<15:8>(v5985)
  t522 = extract<63:56>(v6015)
  t523 = extract<55:48>(v6015)
  t524 = extract<47:40>(v6015)
  t525 = extract<39:32>(v6015)
  t526 = extract<31:24>(v6015)
  t527 = extract<23:16>(v6015)
  t528 = extract<15:8>(v6015)
  t529 = (extract<31:0>(v6383) & 0x1)
  t530 = extract<63:56>(v6442)
  t531 = extract<55:48>(v6442)
  t532 = extract<47:40>(v6442)
  t533 = extract<39:32>(v6442)
  t534 = extract<31:24>(v6442)
  t535 = extract<23:16>(v6442)
  t536 = extract<15:8>(v6442)
  t537 = extract<63:56>(v6550)
  t538 = extract<55:48>(v6550)
  t539 = extract<47:40>(v6550)
  t540 = extract<39:32>(v6550)
  t541 = extract<31:24>(v6550)
  t542 = extract<23:16>(v6550)
  t543 = extract<15:8>(v6550)
  t544 = extract<63:56>(v6677)
  t545 = extract<55:48>(v6677)
  t546 = extract<47:40>(v6677)
  t547 = extract<39:32>(v6677)
  t548 = extract<31:24>(v6677)
  t549 = extract<23:16>(v6677)
  t550 = extract<15:8>(v6677)
  t551 = extract<63:56>(v6697)
  t552 = extract<55:48>(v6697)
  t553 = extract<47:40>(v6697)
  t554 = extract<39:32>(v6697)
  t555 = extract<31:24>(v6697)
  t556 = extract<23:16>(v6697)
  t557 = extract<15:8>(v6697)
  t558 = extract<63:56>(v6424)
  t559 = extract<55:48>(v6424)
  t560 = extract<47:40>(v6424)
  t561 = extract<39:32>(v6424)
  t562 = extract<31:24>(v6423)
  t563 = extract<23:16>(v6423)
  t564 = extract<15:8>(v6423)
  t565 = extract<63:56>(v6832)
  t566 = extract<55:48>(v6832)
  t567 = extract<47:40>(v6832)
  t568 = extract<39:32>(v6832)
  t569 = extract<31:24>(v6832)
  t570 = extract<23:16>(v6832)
  t571 = extract<15:8>(v6832)
  t572 = extract<31:0>(v6613)
  t573 = (v6853 & 0x7fffffff)
  t574 = (v6864 & 0x392f80e0)
  t575 = (v6867 + v6867)
  t576 = extract<31:0>((0x792f80e0 + v6613))
  t577 = (v6884 & 0x7fffffff)
  t578 = -(v6875)
  t579 = (v6895 + extract<31:0>(v6613))
  t580 = (v6904 + 0x792f80e0)
  t581 = (v6913 & 0x7fffffff)
  t582 = extract<31:0>(v6932)
  t583 = (v6939 & 0x7fffffff)
  t584 = (extract<31:0>(v6952) & 0x224abdc7)
  t585 = (v6922 - v6887)
  t586 = (v6887 - v6856)
  t587 = ((extract<31:0>(v6932) + 0x51255ee3) + zext<?>(v6986))
  t588 = (v6992 - v6959)
  t589 = (v7003 - extract<31:0>(v6982))
  t590 = (v7012 & 0x7fffffff)
  t591 = (v6992 & 0x7fffffff)
  t592 = (v6959 + extract<31:0>(v6982))
  t593 = -(v7062)
  t594 = (v7071 & 0x7fffffff)
  t595 = (v7037 - v7054)
  t596 = (v7054 - v6942)
  t597 = (((extract<7:0>(v7047) + zext<?>(v7115)) - (((((~(v7098) & ~(v7102)) == 1) ? 0x1 : 0x0) | ((((~(v6976) & ~(v6980)) == 1) ? 0x1 : 0x0) & ((v7085 == 1) ? 0x1 : 0x0))) + zext<?>(v7129))) + 0x2)
  t598 = zext<?>(v7147)
  t599 = extract<63:56>(v7194)
  t600 = extract<55:48>(v7194)
  t601 = extract<47:40>(v7194)
  t602 = extract<39:32>(v7194)
  t603 = extract<31:24>(v7194)
  t604 = extract<23:16>(v7194)
  t605 = extract<15:8>(v7194)
  t606 = extract<63:56>(v7212)
  t607 = extract<55:48>(v7212)
  t608 = extract<47:40>(v7212)
  t609 = extract<39:32>(v7212)
  t610 = extract<31:24>(v7212)
  t611 = extract<23:16>(v7212)
  t612 = extract<15:8>(v7212)
  t613 = extract<31:0>(v7255)
  t614 = (v7257 & 0x1ffffff)
  t615 = (v7268 & 0x6dff38)
  t616 = (v7271 + v7271)
  t617 = extract<31:0>((0x16dff38 + v7255))
  t618 = (v7288 & 0x1ffffff)
  t619 = -(v7279)
  t620 = extract<31:0>((v7255 + v7300))
  t621 = (v7308 + 0x16dff38)
  t622 = (v7311 & 0x1ffffff)
  t623 = extract<31:0>(v7330)
  t624 = (v7337 & 0x1ffffff)
  t625 = (extract<31:0>(v7350) & 0x152db77)
  t626 = (v7320 - v7291)
  t627 = (v7291 - v7260)
  t628 = ((extract<31:0>(v7330) + 0x1a96dbb) + zext<?>(v7384))
  t629 = (v7407 - v7357)
  t630 = (v7418 - extract<31:0>(v7380))
  t631 = (v7427 & 0x1ffffff)
  t632 = (extract<31:0>(v7471) & 0x3101)
  t633 = (v7407 & 0x1ffffff)
  t634 = (v7357 + extract<31:0>(v7380))
  t635 = -(v7494)
  t636 = (v7503 & 0x1ffffff)
  t637 = (extract<31:0>(v7526) & extract<31:0>(v7380))
  t638 = (v7452 - v7486)
  t639 = (extract<31:0>(v7551) | v7528)
  t640 = (v7570 + v7478)
  t641 = (v7486 - v7340)
  t642 = (extract<31:0>(v7595) - v7578)
  t643 = (v7603 + 0x3880)
  t644 = extract<63:56>(v7637)
  t645 = extract<55:48>(v7637)
  t646 = extract<47:40>(v7637)
  t647 = extract<39:32>(v7637)
  t648 = extract<31:24>(v7637)
  t649 = extract<23:16>(v7637)
  t650 = extract<15:8>(v7637)
  t651 = extract<63:56>(v7683)
  t652 = extract<55:48>(v7683)
  t653 = extract<47:40>(v7683)
  t654 = extract<39:32>(v7683)
  t655 = extract<31:24>(v7683)
  t656 = extract<23:16>(v7683)
  t657 = extract<15:8>(v7683)
  t658 = extract<63:56>(v7246)
  t659 = extract<55:48>(v7246)
  t660 = extract<47:40>(v7246)
  t661 = extract<39:32>(v7246)
  t662 = extract<31:24>(v7246)
  t663 = extract<23:16>(v7246)
  t664 = extract<15:8>(v7246)
  t665 = extract<63:56>(v7736)
  t666 = extract<55:48>(v7736)
  t667 = extract<47:40>(v7736)
  t668 = extract<39:32>(v7736)
  t669 = extract<31:24>(v7736)
  t670 = extract<23:16>(v7736)
  t671 = extract<15:8>(v7736)
  t672 = extract<63:56>(v7760)
  t673 = extract<55:48>(v7760)
  t674 = extract<47:40>(v7760)
  t675 = extract<39:32>(v7760)
  t676 = extract<31:24>(v7760)
  t677 = extract<23:16>(v7760)
  t678 = extract<15:8>(v7760)
  t679 = extract<63:56>(v7782)
  t680 = extract<55:48>(v7782)
  t681 = extract<47:40>(v7782)
  t682 = extract<39:32>(v7782)
  t683 = extract<31:24>(v7782)
  t684 = extract<23:16>(v7782)
  t685 = extract<15:8>(v7782)
  t686 = extract<63:56>(v7847)
  t687 = extract<55:48>(v7847)
  t688 = extract<47:40>(v7847)
  t689 = extract<39:32>(v7847)
  t690 = extract<31:24>(v7847)
  t691 = extract<23:16>(v7847)
  t692 = extract<15:8>(v7847)
  t693 = extract<63:56>(v7914)
  t694 = extract<55:48>(v7914)
  t695 = extract<47:40>(v7914)
  t696 = extract<39:32>(v7914)
  t697 = extract<31:24>(v7914)
  t698 = extract<23:16>(v7914)
  t699 = extract<15:8>(v7914)
  t700 = extract<63:56>(v8217)
  t701 = extract<55:48>(v8217)
  t702 = extract<47:40>(v8217)
  t703 = extract<39:32>(v8217)
  t704 = extract<31:24>(v8217)
  t705 = extract<23:16>(v8217)
  t706 = extract<15:8>(v8217)
  t707 = (extract<31:0>(v8236) * 0x9aeca6ab)
  t708 = extract<63:56>(v8257)
  t709 = extract<55:48>(v8257)
  t710 = extract<47:40>(v8257)
  t711 = extract<39:32>(v8257)
  t712 = extract<31:24>(v8257)
  t713 = extract<23:16>(v8257)
  t714 = extract<15:8>(v8257)
  t715 = extract<63:56>(v8293)
  t716 = extract<55:48>(v8293)
  t717 = extract<47:40>(v8293)
  t718 = extract<39:32>(v8293)
  t719 = extract<31:24>(v8293)
  t720 = extract<23:16>(v8293)
  t721 = extract<15:8>(v8293)
  t722 = extract<63:56>(v8318)
  t723 = extract<55:48>(v8318)
  t724 = extract<47:40>(v8318)
  t725 = extract<39:32>(v8318)
  t726 = extract<31:24>(v8318)
  t727 = extract<23:16>(v8318)
  t728 = extract<15:8>(v8318)
  t729 = extract<31:0>(v8446)
  t730 = extract<63:56>(v8511)
  t731 = extract<55:48>(v8511)
  t732 = extract<47:40>(v8511)
  t733 = extract<39:32>(v8511)
  t734 = extract<31:24>(v8511)
  t735 = extract<23:16>(v8511)
  t736 = extract<15:8>(v8511)
  t737 = (v8448 & 0x1ffffff)
  t738 = extract<31:0>(v8553)
  t739 = -(v8535)
  t740 = (v8578 + extract<31:0>(v8602))
  t741 = (v8628 & 0x1ffffff)
  t742 = (0x1ffffff & v8628)
  t743 = extract<31:24>(v8663)
  t744 = extract<23:16>(v8663)
  t745 = extract<15:8>(v8663)
  t746 = extract<7:0>(v8663)
  t747 = extract<63:56>(v8694)
  t748 = extract<55:48>(v8694)
  t749 = extract<47:40>(v8694)
  t750 = extract<39:32>(v8694)
  t751 = extract<31:24>(v8694)
  t752 = extract<23:16>(v8694)
  t753 = extract<15:8>(v8694)
  t754 = -(v8639)
  t755 = (extract<31:0>(v8553) + extract<31:0>(v8602))
  t756 = (v8729 & 0x1ffffff)
  t757 = (extract<31:0>(v8752) & extract<31:0>(v8602))
  t758 = (v8754 | extract<31:0>(v8727))
  t759 = extract<63:56>(v8936)
  t760 = extract<55:48>(v8936)
  t761 = extract<47:40>(v8936)
  t762 = extract<39:32>(v8936)
  t763 = extract<31:24>(v8936)
  t764 = extract<23:16>(v8936)
  t765 = extract<15:8>(v8936)
  t766 = extract<63:56>(v8949)
  t767 = extract<55:48>(v8949)
  t768 = extract<47:40>(v8949)
  t769 = extract<39:32>(v8949)
  t770 = extract<31:24>(v8949)
  t771 = extract<23:16>(v8949)
  t772 = extract<15:8>(v8949)
  t773 = extract<63:56>(v8962)
  t774 = extract<55:48>(v8962)
  t775 = extract<47:40>(v8962)
  t776 = extract<39:32>(v8962)
  t777 = extract<31:24>(v8962)
  t778 = extract<23:16>(v8962)
  t779 = extract<15:8>(v8962)
  t780 = extract<63:56>(v8975)
  t781 = extract<55:48>(v8975)
  t782 = extract<47:40>(v8975)
  t783 = extract<39:32>(v8975)
  t784 = extract<31:24>(v8975)
  t785 = extract<23:16>(v8975)
  t786 = extract<15:8>(v8975)
  t787 = extract<63:56>(v8988)
  t788 = extract<55:48>(v8988)
  t789 = extract<47:40>(v8988)
  t790 = extract<39:32>(v8988)
  t791 = extract<31:24>(v8988)
  t792 = extract<23:16>(v8988)
  t793 = extract<15:8>(v8988)
  t794 = extract<63:56>(v9001)
  t795 = extract<55:48>(v9001)
  t796 = extract<47:40>(v9001)
  t797 = extract<39:32>(v9001)
  t798 = extract<31:24>(v9001)
  t799 = extract<23:16>(v9001)
  t800 = extract<15:8>(v9001)
  t801 = extract<63:56>(v9014)
  t802 = extract<55:48>(v9014)
  t803 = extract<47:40>(v9014)
  t804 = extract<39:32>(v9014)
  t805 = extract<31:24>(v9014)
  t806 = extract<23:16>(v9014)
  t807 = extract<15:8>(v9014)
  t808 = extract<31:0>(v8694)
  t809 = (v9085 + v8762)
  t810 = extract<63:56>(v9172)
  t811 = extract<55:48>(v9172)
  t812 = extract<47:40>(v9172)
  t813 = extract<39:32>(v9172)
  t814 = extract<31:24>(v9172)
  t815 = extract<23:16>(v9172)
  t816 = extract<15:8>(v9172)
  t817 = extract<63:56>(v9250)
  t818 = extract<55:48>(v9250)
  t819 = extract<47:40>(v9250)
  t820 = extract<39:32>(v9250)
  t821 = extract<31:24>(v9250)
  t822 = extract<23:16>(v9250)
  t823 = extract<15:8>(v9250)
  t824 = extract<63:56>(v9344)
  t825 = extract<55:48>(v9344)
  t826 = extract<47:40>(v9344)
  t827 = extract<39:32>(v9344)
  t828 = extract<31:24>(v9344)
  t829 = extract<23:16>(v9344)
  t830 = extract<15:8>(v9344)
  t831 = extract<63:56>(v9379)
  t832 = extract<55:48>(v9379)
  t833 = extract<47:40>(v9379)
  t834 = extract<39:32>(v9379)
  t835 = extract<31:24>(v9379)
  t836 = extract<23:16>(v9379)
  t837 = extract<15:8>(v9379)
  t838 = extract<63:56>(v9461)
  t839 = extract<55:48>(v9461)
  t840 = extract<47:40>(v9461)
  t841 = extract<39:32>(v9461)
  t842 = extract<31:24>(v9461)
  t843 = extract<23:16>(v9461)
  t844 = extract<15:8>(v9461)
  t845 = extract<63:56>(v9569)
  t846 = extract<55:48>(v9569)
  t847 = extract<47:40>(v9569)
  t848 = extract<39:32>(v9569)
  t849 = extract<31:24>(v9569)
  t850 = extract<23:16>(v9569)
  t851 = extract<15:8>(v9569)
  t852 = extract<63:56>(v9666)
  t853 = extract<55:48>(v9666)
  t854 = extract<47:40>(v9666)
  t855 = extract<39:32>(v9666)
  t856 = extract<31:24>(v9666)
  t857 = extract<23:16>(v9666)
  t858 = extract<15:8>(v9666)
  t859 = extract<63:56>(v9835)
  t860 = extract<55:48>(v9835)
  t861 = extract<47:40>(v9835)
  t862 = extract<39:32>(v9835)
  t863 = extract<31:24>(v9835)
  t864 = extract<23:16>(v9835)
  t865 = extract<15:8>(v9835)
  t866 = extract<63:56>(v10085)
  t867 = extract<55:48>(v10085)
  t868 = extract<47:40>(v10085)
  t869 = extract<39:32>(v10085)
  t870 = extract<31:24>(v10085)
  t871 = extract<23:16>(v10085)
  t872 = extract<15:8>(v10085)
  t873 = extract<63:56>(v10093)
  t874 = extract<55:48>(v10093)
  t875 = extract<47:40>(v10093)
  t876 = extract<39:32>(v10093)
  t877 = extract<31:24>(v10093)
  t878 = extract<23:16>(v10093)
  t879 = extract<15:8>(v10093)
  t880 = extract<63:56>(v10125)
  t881 = extract<55:48>(v10125)
  t882 = extract<47:40>(v10125)
  t883 = extract<39:32>(v10125)
  t884 = extract<31:24>(v10125)
  t885 = extract<23:16>(v10125)
  t886 = extract<15:8>(v10125)
  t887 = extract<63:56>(v10123)
  t888 = extract<55:48>(v10123)
  t889 = extract<47:40>(v10123)
  t890 = extract<39:32>(v10123)
  t891 = extract<31:24>(v10123)
  t892 = extract<23:16>(v10123)
  t893 = extract<15:8>(v10123)
  t894 = extract<63:56>(v10129)
  t895 = extract<55:48>(v10129)
  t896 = extract<47:40>(v10129)
  t897 = extract<39:32>(v10129)
  t898 = extract<31:24>(v10129)
  t899 = extract<23:16>(v10129)
  t900 = extract<15:8>(v10129)
  t901 = extract<7:0>(v10303)
  t902 = (0x2 * extract<7:0>(v10303))
  t903 = (0x3 * extract<7:0>(v10303))
  t904 = (0x4 * extract<7:0>(v10303))
  t905 = (0x5 * extract<7:0>(v10303))
  t906 = (0x6 * extract<7:0>(v10303))
  t907 = (0x7 * extract<7:0>(v10303))
  t908 = (0x8 * extract<7:0>(v10303))
  t909 = (0x9 * extract<7:0>(v10303))
  t910 = (0xa * extract<7:0>(v10303))
  t911 = (0xb * extract<7:0>(v10303))
  t912 = (0xc * extract<7:0>(v10303))
  t913 = (0xd * extract<7:0>(v10303))
  t914 = (0xe * extract<7:0>(v10303))
  t915 = (0xf * extract<7:0>(v10303))
  t916 = (0x10 * extract<7:0>(v10303))
  t917 = (0x11 * extract<7:0>(v10303))
  t918 = (0x12 * extract<7:0>(v10303))
  t919 = (0x13 * extract<7:0>(v10303))
  t920 = (0x14 * extract<7:0>(v10303))
  t921 = (0x15 * extract<7:0>(v10303))
  t922 = (0x16 * extract<7:0>(v10303))
  t923 = (0x17 * extract<7:0>(v10303))
  t924 = (0x18 * extract<7:0>(v10303))
  t925 = (0x19 * extract<7:0>(v10303))
  t926 = (0x1a * extract<7:0>(v10303))
  t927 = (0x1b * extract<7:0>(v10303))
  t928 = (0x1c * extract<7:0>(v10303))
  t929 = (0x1d * extract<7:0>(v10303))
  t930 = (0x1e * extract<7:0>(v10303))
  t931 = (0x1f * extract<7:0>(v10303))
  t932 = (0x20 * extract<7:0>(v10303))
  t933 = (0x21 * extract<7:0>(v10303))
  t934 = (0x22 * extract<7:0>(v10303))
  t935 = (0x23 * extract<7:0>(v10303))
  t936 = (0x24 * extract<7:0>(v10303))
  t937 = (0x25 * extract<7:0>(v10303))
  t938 = (0x26 * extract<7:0>(v10303))
  t939 = (0x27 * extract<7:0>(v10303))
  t940 = (0x28 * extract<7:0>(v10303))
  t941 = (0x29 * extract<7:0>(v10303))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141263a6d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405313be: mov rbp, rsp
    rbp = v2770;

    // 0x1405313c8: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1405313d3: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1405313dc: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1405313e4: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x140531403: mov rdx, rcx
    rdx = v2833;

    // 0x140531444: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x140531468: or r15, rsi
    r15 = v2878;

    // 0x14053146b: imul r8, r15
    r8 = v2853;

    // 0x140531481: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x14053148d: mov r10, qword ptr [r12 + 0x88]
    r10 = v2058;

    // 0x140531499: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1405314a8: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x1405314b7: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1405314c6: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1405314d5: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x1405314e4: mov rbx, qword ptr [r12 + 0x120]
    rbx = v2057;

    // 0x1405314f3: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x140531502: mov r11, qword ptr [r12 + 0x158]
    r11 = v2059;

    // 0x140531511: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x14053153b: mov r8, rcx
    r8 = v2833;

    // 0x14053154e: imul r9, r15
    r9 = v3181;

    // 0x140531573: mov r8, rcx
    r8 = v2833;

    // 0x140531586: imul r9, r15
    r9 = v3243;

    // 0x1405315ab: mov r8, rcx
    r8 = v2833;

    // 0x1405315be: imul r9, r15
    r9 = v3305;

    // 0x1405315e3: mov r8, rcx
    r8 = v2833;

    // 0x1405315f6: imul r9, r15
    r9 = v3367;

    // 0x14053161b: mov r8, rcx
    r8 = v2833;

    // 0x14053162e: imul r9, r15
    r9 = v3429;

    // 0x140531653: mov r8, rcx
    r8 = v2833;

    // 0x140531666: imul r9, r15
    r9 = v3491;

    // 0x14053168b: mov r8, rcx
    r8 = v2833;

    // 0x14053169e: imul r9, r15
    r9 = v3553;

    // 0x1405316b2: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3108;

    // 0x1405316ca: mov r8, rcx
    r8 = v2833;

    // 0x1405316fa: imul r9, r15
    r9 = v3617;

    // 0x140531730: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3030;

    // 0x14053174d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2908;

    // 0x140531751: imul r11, rdx
    r11 = v3734;

    // 0x140531755: mov r10, rcx
    r10 = v2833;

    // 0x140531771: mov rsi, qword ptr [rbp - 8]
    rsi = v2878;

    // 0x140531775: imul rbx, rsi
    rbx = v3768;

    // 0x1405317a6: imul r11, rdx
    r11 = v3825;

    // 0x1405317c8: mov r9, rcx
    r9 = v2833;

    // 0x1405317db: imul r10, rdx
    r10 = v3889;

    // 0x1405317ef: mov rax, qword ptr [r9 + rax]
    rax = v3847;

    // 0x140531807: mov r9, rcx
    r9 = v2833;

    // 0x14053181a: imul r10, rdx
    r10 = v3953;

    // 0x14053182e: mov rax, qword ptr [r9 + rax]
    rax = v3847;

    // 0x140531846: mov r9, rcx
    r9 = v2833;

    // 0x140531859: imul r10, rdx
    r10 = v4017;

    // 0x14053186d: mov rax, qword ptr [r9 + rax]
    rax = v3847;

    // 0x140531885: mov rax, rcx
    rax = v2833;

    // 0x140531898: imul r9, rdx
    r9 = v4081;

    // 0x1405318b3: mov rax, rcx
    rax = v2833;

    // 0x1405318c6: imul r9, rdx
    r9 = v4141;

    // 0x1405318e1: mov rax, rcx
    rax = v2833;

    // 0x1405318f4: imul r9, rdx
    r9 = v4201;

    // 0x1405318f8: mov rax, rdx
    rax = v3742;

    // 0x1405318fe: mov rdi, r14
    rdi = v2818;

    // 0x140531931: imul rbx, rdx
    rbx = v4269;

    // 0x140531935: mov r9, rcx
    r9 = v2833;

    // 0x140531951: imul r14, rsi
    r14 = v4301;

    // 0x140531985: imul r8, rax
    r8 = v4373;

    // 0x140531989: mov r9, rcx
    r9 = v2833;

    // 0x1405319a9: imul rbx, rsi
    rbx = v4405;

    // 0x1405319d1: imul r9, r15
    r9 = v4482;

    // 0x1405319e7: mov r8, rdx
    r8 = v4511;

    // 0x140531a10: mov rdi, r8
    rdi = v4513;

    // 0x140531a17: imul rdx, r8
    rdx = v4542;

    // 0x140531a3c: mov r8, r13
    r8 = v2820;

    // 0x140531a63: imul r9, rdi
    r9 = v4632;

    // 0x140531a78: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4047;

    // 0x140531a7f: mov r14, rsi
    r14 = v4683;

    // 0x140531a89: mov rcx, r14
    rcx = v4694;

    // 0x140531a90: mov rbx, r14
    rbx = v4694;

    // 0x140531aab: mov r13, rsi
    r13 = v4683;

    // 0x140531ab5: mov rcx, r13
    rcx = v4745;

    // 0x140531abc: mov rdx, r13
    rdx = v4745;

    // 0x140531aee: mov r14, rsi
    r14 = v4683;

    // 0x140531af8: mov rcx, r14
    rcx = v4824;

    // 0x140531aff: mov r12, r14
    r12 = v4824;

    // 0x140531b2a: mov r12, rsi
    r12 = v4683;

    // 0x140531b34: mov rcx, r12
    rcx = v4891;

    // 0x140531b3b: mov r13, r12
    r13 = v4891;

    // 0x140531b77: mov rcx, rsi
    rcx = v4972;

    // 0x140531b7e: mov r13, rsi
    r13 = v4972;

    // 0x140531bab: mov rax, qword ptr [rbp - 0x18]
    rax = v4101;

    // 0x140531baf: mov rcx, qword ptr [rcx + rax]
    rcx = v3847;

    // 0x140531bc1: mov rax, qword ptr [rbp - 0x28]
    rax = v4161;

    // 0x140531bc5: mov rcx, qword ptr [rcx + rax]
    rcx = v3847;

    // 0x140531bd7: mov rcx, qword ptr [rcx + r11]
    rcx = v3847;

    // 0x140531bec: mov rdi, qword ptr [rcx + r10]
    rdi = v3847;

    // 0x140531bfd: mov r11, rdi
    r11 = v5087;

    // 0x140531c07: mov rcx, r11
    rcx = v5102;

    // 0x140531c0e: mov rax, r11
    rax = v5102;

    // 0x140531c30: mov r11, rdi
    r11 = v5087;

    // 0x140531c3a: mov rcx, r11
    rcx = v5164;

    // 0x140531c41: mov r9, r11
    r9 = v5164;

    // 0x140531c5f: mov r11, rdi
    r11 = v5087;

    // 0x140531c69: mov rcx, r11
    rcx = v5222;

    // 0x140531c70: mov r14, r11
    r14 = v5222;

    // 0x140531c9e: mov r12, qword ptr [rbp - 0x10]
    r12 = v2908;

    // 0x140531ca5: mov r15, r8
    r15 = v4620;

    // 0x140531cbc: sub rsi, rbx
    rsi = v5311;

    // 0x140531cce: imul rsi, rdx
    rsi = v5321;

    // 0x140531cd2: mov r8, rsi
    r8 = v5342;

    // 0x140531cea: mov rsi, rdi
    rsi = v5087;

    // 0x140531cf1: mov r11, rdi
    r11 = v5087;

    // 0x140531cfb: mov rcx, r11
    rcx = v5392;

    // 0x140531d02: mov r14, r11
    r14 = v5392;

    // 0x140531d35: mov r10, rsi
    r10 = v5370;

    // 0x140531d3f: mov rcx, r10
    rcx = v5476;

    // 0x140531d46: mov r11, r10
    r11 = v5476;

    // 0x140531d56: mov r12, rdx
    r12 = v5507;

    // 0x140531d6e: mov rax, qword ptr [rbp - 0x100]
    rax = v2792;

    // 0x140531d75: add rax, rbx
    rax = v5556;

    // 0x140531d7f: add rbx, r8
    rbx = v5346;

    // 0x140531d82: mov rax, r11
    rax = v5538;

    // 0x140531d9f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3017;

    // 0x140531da3: mov r10, rdx
    r10 = v5607;

    // 0x140531da6: xor r10, rax
    r10 = t1;

    // 0x140531da9: imul r10, rax
    r10 = t2;

    // 0x140531dad: mov rcx, r10
    rcx = v5618;

    // 0x140531db0: shr rcx, 0x3c
    rcx = t3;

    // 0x140531db4: mov r9, r10
    r9 = v5618;

    // 0x140531db7: shr r9, 0x20
    r9 = t4;

    // 0x140531dbb: shr r9, cl
    r9 = t5;

    // 0x140531dbe: xor r9, r10
    r9 = t6;

    // 0x140531dcb: mov r14, rdx
    r14 = v5607;

    // 0x140531dce: mov rsi, rdx
    rsi = v5607;

    // 0x140531dd1: xor r14, r11
    r14 = t7;

    // 0x140531dd4: imul r14, r11
    r14 = t8;

    // 0x140531dd8: mov rcx, r14
    rcx = v5667;

    // 0x140531ddb: shr rcx, 0x3c
    rcx = t9;

    // 0x140531ddf: mov r10, r14
    r10 = v5667;

    // 0x140531de2: shr r10, 0x20
    r10 = t10;

    // 0x140531de6: shr r10, cl
    r10 = t11;

    // 0x140531de9: imul r9, rax
    r9 = t12;

    // 0x140531ded: xor r10, r14
    r10 = t13;

    // 0x140531df0: imul r10, r11
    r10 = t14;

    // 0x140531df4: xor r10, r9
    r10 = t15;

    // 0x140531e01: mov r11, rdx
    r11 = v5607;

    // 0x140531e04: xor r11, rax
    r11 = t16;

    // 0x140531e07: imul r11, rax
    r11 = t17;

    // 0x140531e0b: mov rcx, r11
    rcx = v5729;

    // 0x140531e0e: shr rcx, 0x3c
    rcx = t18;

    // 0x140531e12: mov r14, r11
    r14 = v5729;

    // 0x140531e15: shr r14, 0x20
    r14 = t19;

    // 0x140531e19: shr r14, cl
    r14 = t20;

    // 0x140531e26: xor rcx, r10
    rcx = t21;

    // 0x140531e29: xor r14, r11
    r14 = t22;

    // 0x140531e2c: imul r14, rax
    r14 = t23;

    // 0x140531e30: xor r14, r9
    r14 = t24;

    // 0x140531e3d: xor r10, r14
    r10 = t25;

    // 0x140531e40: or r10, rcx
    r10 = t26;

    // 0x140531e4d: mov r11, rdx
    r11 = v5607;

    // 0x140531e50: xor r11, rax
    r11 = t27;

    // 0x140531e53: imul r11, rax
    r11 = t28;

    // 0x140531e57: mov rcx, r11
    rcx = v5812;

    // 0x140531e5a: shr rcx, 0x3c
    rcx = t29;

    // 0x140531e5e: mov r14, r11
    r14 = v5812;

    // 0x140531e61: shr r14, 0x20
    r14 = t30;

    // 0x140531e65: shr r14, cl
    r14 = t31;

    // 0x140531e68: xor r14, r11
    r14 = t32;

    // 0x140531e6b: imul r14, rax
    r14 = t33;

    // 0x140531e6f: xor r14, r9
    r14 = t34;

    // 0x140531e7c: xor rcx, r14
    rcx = t35;

    // 0x140531e87: mov rdx, qword ptr [rbp - 8]
    rdx = v2878;

    // 0x140531e91: add rbx, rdi
    rbx = v5577;

    // 0x140531eac: imul r8, rax
    r8 = v5904;

    // 0x140531eb2: or rcx, r10
    rcx = t36;

    // 0x140531eb5: sete al
    rax = t37;

    // 0x140531ec2: mov r11, rsi
    r11 = v5658;

    // 0x140531ec5: xor r11, r10
    r11 = t38;

    // 0x140531ec8: imul r11, r10
    r11 = t39;

    // 0x140531ecc: mov rcx, r11
    rcx = v5956;

    // 0x140531ecf: shr rcx, 0x3c
    rcx = t40;

    // 0x140531ed3: mov r14, r11
    r14 = v5956;

    // 0x140531ed6: shr r14, 0x20
    r14 = t41;

    // 0x140531eda: shr r14, cl
    r14 = t42;

    // 0x140531edd: and eax, edx
    rax = t43;

    // 0x140531ee6: xor r14, r11
    r14 = t44;

    // 0x140531ee9: imul r14, r10
    r14 = t45;

    // 0x140531eed: xor r14, r9
    r14 = t46;

    // 0x140531ef7: mov rcx, r14
    rcx = v6015;

    // 0x140531efa: sub rcx, rbx
    rcx = t47;

    // 0x140531efd: sub rcx, r8
    rcx = t48;

    // 0x140531f0a: add r11, rcx
    r11 = t49;

    // 0x140531f0d: imul r11, rax
    r11 = t50;

    // 0x140531f11: lea r9, [r8 + r11]
    r9 = t51;

    // 0x140531f22: sub r10, r9
    r10 = t52;

    // 0x140531f2f: mov rax, rsi
    rax = v5658;

    // 0x140531f32: mov r14, rsi
    r14 = v5658;

    // 0x140531f35: xor r14, r12
    r14 = t53;

    // 0x140531f38: imul r14, r12
    r14 = t54;

    // 0x140531f3c: mov rcx, r14
    rcx = v6098;

    // 0x140531f3f: shr rcx, 0x3c
    rcx = t55;

    // 0x140531f43: mov r15, r14
    r15 = v6098;

    // 0x140531f46: shr r15, 0x20
    r15 = t56;

    // 0x140531f4a: shr r15, cl
    r15 = t57;

    // 0x140531f4d: xor r15, r14
    r15 = t58;

    // 0x140531f5a: mov r14, rsi
    r14 = v5658;

    // 0x140531f5d: xor r14, r13
    r14 = t59;

    // 0x140531f60: imul r14, r13
    r14 = t60;

    // 0x140531f64: mov rcx, r14
    rcx = v6145;

    // 0x140531f67: shr rcx, 0x3c
    rcx = t61;

    // 0x140531f6b: mov rdx, r14
    rdx = v6145;

    // 0x140531f6e: shr rdx, 0x20
    rdx = t62;

    // 0x140531f72: shr rdx, cl
    rdx = t63;

    // 0x140531f75: imul r15, r12
    r15 = t64;

    // 0x140531f79: xor rdx, r14
    rdx = t65;

    // 0x140531f7c: imul rdx, r13
    rdx = t66;

    // 0x140531f80: xor r15, rdx
    r15 = t67;

    // 0x140531f8d: mov r12, rsi
    r12 = v5658;

    // 0x140531f90: xor r12, r14
    r12 = t68;

    // 0x140531f93: imul r12, r14
    r12 = t69;

    // 0x140531f97: mov rcx, r12
    rcx = v6207;

    // 0x140531f9a: shr rcx, 0x3c
    rcx = t70;

    // 0x140531f9e: mov r13, r12
    r13 = v6207;

    // 0x140531fa1: shr r13, 0x20
    r13 = t71;

    // 0x140531fa5: shr r13, cl
    r13 = t72;

    // 0x140531fb2: xor rcx, r15
    rcx = t73;

    // 0x140531fb5: xor r13, r12
    r13 = t74;

    // 0x140531fb8: imul r13, r14
    r13 = t75;

    // 0x140531fbc: xor r13, rdx
    r13 = t76;

    // 0x140531fc9: xor r15, r13
    r15 = t77;

    // 0x140531fcc: or r15, rcx
    r15 = t78;

    // 0x140531fd9: mov r12, rsi
    r12 = v5658;

    // 0x140531fdc: xor r12, r14
    r12 = t79;

    // 0x140531fdf: imul r12, r14
    r12 = t80;

    // 0x140531fe3: mov rcx, r12
    rcx = v6290;

    // 0x140531fe6: shr rcx, 0x3c
    rcx = t81;

    // 0x140531fea: mov r13, r12
    r13 = v6290;

    // 0x140531fed: shr r13, 0x20
    r13 = t82;

    // 0x140531ff1: shr r13, cl
    r13 = t83;

    // 0x140531ff4: xor r13, r12
    r13 = t84;

    // 0x140531ff7: imul r13, r14
    r13 = t85;

    // 0x140531ffb: xor r13, rdx
    r13 = t86;

    // 0x140532008: xor rcx, r13
    rcx = t87;

    // 0x14053200b: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4513;

    // 0x140532012: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v4620;

    // 0x140532020: imul r10, r14
    r10 = v6077;

    // 0x140532024: mov r13, r14
    r13 = v6359;

    // 0x14053202a: or rcx, r15
    rcx = t88;

    // 0x14053202d: sete r14b
    r14 = t89;

    // 0x140532031: mov r12, r14
    r12 = v6381;

    // 0x14053203e: xor rax, r14
    rax = t90;

    // 0x140532041: imul rax, r14
    rax = t91;

    // 0x140532045: mov rcx, rax
    rcx = v6394;

    // 0x140532048: shr rcx, 0x3c
    rcx = t92;

    // 0x14053204c: mov r15, rax
    r15 = v6394;

    // 0x14053204f: shr r15, 0x20
    r15 = t93;

    // 0x140532053: shr r15, cl
    r15 = t94;

    // 0x140532056: and r12d, esi
    r12 = t95;

    // 0x140532059: xor r15, rax
    r15 = t96;

    // 0x14053205c: imul r15, r14
    r15 = t97;

    // 0x140532060: xor r15, rdx
    r15 = t98;

    // 0x140532067: sub r15, rbx
    r15 = t99;

    // 0x14053206a: sub r15, r8
    r15 = t100;

    // 0x14053206d: sub r15, r11
    r15 = t101;

    // 0x140532070: sub r15, r10
    r15 = t102;

    // 0x14053207d: add rcx, r15
    rcx = t103;

    // 0x140532080: mov r8, qword ptr [rbp - 0x18]
    r8 = v5342;

    // 0x14053208b: add r8, qword ptr [rbp - 0x50]
    r8 = v6504;

    // 0x14053208f: add r8, r9
    r8 = t104;

    // 0x140532092: add r8, r10
    r8 = t105;

    // 0x140532095: imul rcx, r12
    rcx = t106;

    // 0x1405320a3: add r8, rax
    r8 = t107;

    // 0x1405320a6: add r8, rcx
    r8 = t108;

    // 0x1405320c5: mov rdx, rdi
    rdx = v6350;

    // 0x1405320ce: mov rdi, rcx
    rdi = v6590;

    // 0x1405320df: mov r14, qword ptr [rbp - 0x40]
    r14 = v2805;

    // 0x1405320e3: mov rax, r14
    rax = v6613;

    // 0x1405320e6: imul rax, r8
    rax = t109;

    // 0x1405320ec: mov r11, rdx
    r11 = v6581;

    // 0x1405320f5: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5087;

    // 0x1405320f9: shr rdx, cl
    rdx = v6640;

    // 0x1405320fc: add rdx, rax
    rdx = t110;

    // 0x1405320ff: imul rdx, qword ptr [rbp - 0x28]
    rdx = v6649;

    // 0x14053210e: imul rcx, r14
    rcx = t111;

    // 0x140532112: sub rcx, rdx
    rcx = t112;

    // 0x140532115: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5986;

    // 0x14053211c: or rsi, qword ptr [rbp - 0xd8]
    rsi = t113;

    // 0x140532127: mov r15, qword ptr [rbp - 0x10]
    r15 = v5507;

    // 0x14053212b: or rsi, r15
    rsi = v6677;

    // 0x140532132: imul rcx, rsi
    rcx = t114;

    // 0x140532136: add rax, rdi
    rax = t115;

    // 0x140532139: sub rax, rdx
    rax = t116;

    // 0x14053213c: add rdx, rcx
    rdx = t117;

    // 0x14053213f: sub rax, rcx
    rax = t118;

    // 0x14053214c: imul rcx, r14
    rcx = t119;

    // 0x140532150: add rcx, rdx
    rcx = t120;

    // 0x140532156: imul r8, r14
    r8 = t121;

    // 0x14053215a: sub r8, rdx
    r8 = t122;

    // 0x140532164: imul rax, r13
    rax = v6743;

    // 0x140532168: add rcx, rax
    rcx = t123;

    // 0x14053216b: sub r8, rax
    r8 = t124;

    // 0x14053216e: imul r8, r12
    r8 = t125;

    // 0x140532172: mov r10, r12
    r10 = v6424;

    // 0x14053217c: add r8, rcx
    r8 = t126;

    // 0x14053218b: mov r9d, r14d
    r9 = t127;

    // 0x14053218e: and r9d, ecx
    r9 = t128;

    // 0x140532191: mov eax, r14d
    rax = t129;

    // 0x140532194: and eax, 0x392f80e0
    rax = t130;

    // 0x140532199: add eax, eax
    rax = t131;

    // 0x14053219b: lea edx, [r14 + 0x792f80e0]
    rdx = t132;

    // 0x1405321a2: and edx, ecx
    rdx = t133;

    // 0x1405321a4: neg eax
    rax = t134;

    // 0x1405321a6: add eax, r14d
    rax = t135;

    // 0x1405321a9: add eax, 0x792f80e0
    rax = t136;

    // 0x1405321ae: and eax, ecx
    rax = t137;

    // 0x1405321b0: mov rsi, r14
    rsi = v6613;

    // 0x1405321b3: shr rsi, 0x1f
    rsi = t138;

    // 0x1405321b7: mov edi, esi
    rdi = t139;

    // 0x1405321b9: and edi, ecx
    rdi = t140;

    // 0x1405321bb: mov r8, r14
    r8 = v6613;

    // 0x1405321be: shr r8, 0x1e
    r8 = t141;

    // 0x1405321c2: and r8d, 0x224abdc7
    r8 = t142;

    // 0x1405321cd: seta bl
    rbx = t143;

    // 0x1405321d3: adc esi, 0x51255ee3
    rsi = t144;

    // 0x1405321d9: mov edx, esi
    rdx = t144;

    // 0x1405321db: sub edx, r8d
    rdx = t145;

    // 0x1405321de: sub edx, ebx
    rdx = t146;

    // 0x1405321e0: mov r9d, edx
    r9 = t146;

    // 0x1405321e3: shl rdx, 0x1f
    rdx = t147;

    // 0x1405321e7: or rax, rdx
    rax = t148;

    // 0x1405321ea: and r9d, ecx
    r9 = t149;

    // 0x1405321ed: mov rdx, r14
    rdx = v6613;

    // 0x1405321f0: shr rdx, 0x3e
    rdx = t150;

    // 0x1405321f4: and esi, ecx
    rsi = t151;

    // 0x1405321f6: add r8d, ebx
    r8 = t152;

    // 0x1405321f9: neg r8d
    r8 = t153;

    // 0x140532203: sete r8b
    r8 = t154;

    // 0x140532207: and bl, r8b
    rbx = t155;

    // 0x14053220d: seta r8b
    r8 = t156;

    // 0x140532211: or r8b, bl
    r8 = t157;

    // 0x140532216: adc dl, 0
    rdx = t158;

    // 0x14053221e: sbb dl, r8b
    rdx = t159;

    // 0x140532221: add dl, 2
    rdx = t160;

    // 0x140532224: movzx edx, dl
    rdx = t161;

    // 0x140532227: shl rdx, 0x3e
    rdx = t162;

    // 0x140532235: and rax, rcx
    rax = t163;

    // 0x140532238: or rax, rdx
    rax = t164;

    // 0x140532246: or rdx, qword ptr [rbp - 0x20]
    rdx = v2951;

    // 0x14053224a: or rdx, qword ptr [rbp - 8]
    rdx = v6677;

    // 0x140532252: or rdx, r15
    rdx = v7194;

    // 0x14053225c: mov r12, qword ptr [rbp - 0x88]
    r12 = v2921;

    // 0x140532263: sub r12, rax
    r12 = t165;

    // 0x140532266: imul r12, rdx
    r12 = t166;

    // 0x14053226a: mov r14, r10
    r14 = v6819;

    // 0x14053226d: or r14, r13
    r14 = t167;

    // 0x140532276: mov r15, qword ptr [rbp - 0x48]
    r15 = v3017;

    // 0x14053227a: mov r8d, r15d
    r8 = t168;

    // 0x14053227d: and r8d, r11d
    r8 = t169;

    // 0x140532280: mov edx, r15d
    rdx = t170;

    // 0x140532283: and edx, 0x6dff38
    rdx = t171;

    // 0x140532289: add edx, edx
    rdx = t172;

    // 0x14053228b: lea r10d, [r15 + 0x16dff38]
    r10 = t173;

    // 0x140532292: and r10d, r11d
    r10 = t174;

    // 0x140532295: neg edx
    rdx = t175;

    // 0x140532297: lea ecx, [r15 + rdx]
    rcx = t176;

    // 0x14053229b: add ecx, 0x16dff38
    rcx = t177;

    // 0x1405322a1: and ecx, r11d
    rcx = t178;

    // 0x1405322a4: mov rsi, r15
    rsi = v7255;

    // 0x1405322a7: shr rsi, 0x19
    rsi = t179;

    // 0x1405322ab: mov edi, esi
    rdi = t180;

    // 0x1405322ad: and edi, r11d
    rdi = t181;

    // 0x1405322b0: mov r9, r15
    r9 = v7255;

    // 0x1405322b3: shr r9, 0x18
    r9 = t182;

    // 0x1405322b7: and r9d, 0x152db77
    r9 = t183;

    // 0x1405322c3: seta bl
    rbx = t184;

    // 0x1405322d3: mov r8, qword ptr [rbp - 0x78]
    r8 = v4444;

    // 0x1405322d7: mov rdx, qword ptr [rdx + r8]
    rdx = v3847;

    // 0x1405322e2: adc esi, 0x1a96dbb
    rsi = t185;

    // 0x1405322e8: mov edx, esi
    rdx = t185;

    // 0x1405322ea: sub edx, r9d
    rdx = t186;

    // 0x1405322ed: sub edx, ebx
    rdx = t187;

    // 0x1405322ef: mov r10d, edx
    r10 = t187;

    // 0x1405322f2: shl rdx, 0x19
    rdx = t188;

    // 0x1405322f6: or rcx, rdx
    rcx = t189;

    // 0x1405322f9: and r10d, r11d
    r10 = t190;

    // 0x1405322fc: mov r8, r15
    r8 = v7255;

    // 0x1405322ff: shr r8, 0x32
    r8 = t191;

    // 0x140532303: mov rdx, r15
    rdx = v7255;

    // 0x140532306: shr rdx, 0x31
    rdx = t192;

    // 0x14053230a: and edx, 0x3101
    rdx = t193;

    // 0x140532310: and esi, r11d
    rsi = t194;

    // 0x140532313: add r9d, ebx
    r9 = t195;

    // 0x140532316: neg r9d
    r9 = t196;

    // 0x140532323: sete r11b
    r11 = t197;

    // 0x140532327: and r11d, ebx
    r11 = t198;

    // 0x14053232f: seta bl
    rbx = t199;

    // 0x14053233c: mov r10, qword ptr [rbp - 0x80]
    r10 = v4583;

    // 0x140532340: mov r13, qword ptr [rbp - 0x68]
    r13 = v4662;

    // 0x140532348: or ebx, r11d
    rbx = t200;

    // 0x14053234b: add ebx, edx
    rbx = t201;

    // 0x14053234f: adc r8w, 0
    r8 = t202;

    // 0x140532354: sub r8d, ebx
    r8 = t203;

    // 0x140532357: add r8d, 0x3880
    r8 = t204;

    // 0x14053235e: shl r8, 0x32
    r8 = t205;

    // 0x14053236c: and rcx, rdx
    rcx = t206;

    // 0x14053236f: or rcx, r8
    rcx = t207;

    // 0x140532376: sub rcx, rax
    rcx = t208;

    // 0x140532379: sub rcx, r12
    rcx = t209;

    // 0x14053237c: imul rcx, r14
    rcx = t210;

    // 0x140532380: add rcx, r12
    rcx = t211;

    // 0x140532383: add rcx, rax
    rcx = t212;

    // 0x14053238a: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2991;

    // 0x140532391: mov rdi, qword ptr [rbp - 0x58]
    rdi = v5057;

    // 0x140532398: mov rsi, qword ptr [rbp - 8]
    rsi = v6677;

    // 0x14053239c: or rsi, r14
    rsi = t213;

    // 0x1405323a6: mov r10, qword ptr [rbp - 0x10]
    r10 = v5507;

    // 0x1405323aa: or rsi, r10
    rsi = v7716;

    // 0x1405323ad: mov r8, rsi
    r8 = v7736;

    // 0x1405323b0: mov rcx, rsi
    rcx = v7736;

    // 0x1405323b7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5329;

    // 0x1405323bb: or r8, rsi
    r8 = t214;

    // 0x1405323c2: imul rdx, r8
    rdx = t215;

    // 0x1405323c6: add rdx, rdi
    rdx = t216;

    // 0x1405323d0: mov r11, qword ptr [rbp - 0x38]
    r11 = v5087;

    // 0x1405323d4: sub rax, r11
    rax = t217;

    // 0x1405323d7: imul rax, rsi
    rax = v7803;

    // 0x1405323db: mov rdi, rsi
    rdi = v7758;

    // 0x1405323de: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3004;

    // 0x1405323e5: sub rdx, r11
    rdx = t218;

    // 0x1405323e8: sub rdx, rax
    rdx = t219;

    // 0x1405323eb: add rax, r11
    rax = t220;

    // 0x1405323ee: imul rdx, rcx
    rdx = t221;

    // 0x1405323f2: add rdx, rax
    rdx = t222;

    // 0x1405323fc: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2805;

    // 0x140532400: mov rax, qword ptr [rbp - 0x60]
    rax = v5040;

    // 0x140532404: sub rsi, rax
    rsi = t223;

    // 0x140532407: imul rsi, rdi
    rsi = v7870;

    // 0x14053240b: mov r12, rdi
    r12 = v7815;

    // 0x14053240e: mov rdx, r15
    rdx = v7255;

    // 0x140532411: sub rdx, rax
    rdx = t224;

    // 0x140532414: add rax, rsi
    rax = t225;

    // 0x140532417: sub rdx, rsi
    rdx = t226;

    // 0x14053241a: imul rdx, rcx
    rdx = t227;

    // 0x14053241e: add rdx, rax
    rdx = t228;

    // 0x14053242f: mov r8, r11
    r8 = v7801;

    // 0x1405324a7: mov rcx, r11
    rcx = v8063;

    // 0x1405324be: or rcx, rax
    rcx = v8164;

    // 0x1405324c1: mov rax, qword ptr [rbp - 0x90]
    rax = v3043;

    // 0x1405324c8: sub rax, rcx
    rax = t229;

    // 0x1405324cb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7194;

    // 0x1405324cf: or rdx, r14
    rdx = t230;

    // 0x1405324d2: or rdx, r10
    rdx = v8199;

    // 0x1405324d5: imul rdx, rax
    rdx = t231;

    // 0x1405324d9: add rdx, rcx
    rdx = t232;

    // 0x1405324e0: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3121;

    // 0x1405324e7: imul eax, ecx, 0x9aeca6ab
    rax = t233;

    // 0x1405324ed: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3658;

    // 0x1405324f4: sub rdx, rax
    rdx = t234;

    // 0x1405324f7: imul rdx, r12
    rdx = v8245;

    // 0x1405324fb: add rdx, rax
    rdx = t235;

    // 0x1405324fe: mov rdi, rdx
    rdi = v8257;

    // 0x14053250d: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3056;

    // 0x140532514: mov r14, rdx
    r14 = v8280;

    // 0x14053251a: mov r12, rcx
    r12 = v8236;

    // 0x14053251d: and r12, rax
    r12 = t236;

    // 0x140532524: shr rcx, 0x1a
    rcx = t237;

    // 0x140532528: and rcx, rax
    rcx = t238;

    // 0x14053252f: mov r15, rdx
    r15 = v8280;

    // 0x140532532: mov rsi, rdx
    rsi = v8280;

    // 0x14053253c: mov rax, r12
    rax = v8293;

    // 0x140532543: mov rdx, rax
    rdx = v8356;

    // 0x14053254e: mov rax, r14
    rax = v8373;

    // 0x140532559: mov rcx, r12
    rcx = v8386;

    // 0x140532560: add rcx, rdx
    rcx = v8360;

    // 0x140532563: mov rdx, rcx
    rdx = v8399;

    // 0x140532566: add rcx, rax
    rcx = v8379;

    // 0x140532583: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3082;

    // 0x14053258a: lea r10d, [rcx + rdx]
    r10 = t239;

    // 0x140532592: mov ebx, r10d
    rbx = t239;

    // 0x140532595: sub r10d, ecx
    r10 = t239;

    // 0x140532598: mov rax, rdx
    rax = v8446;

    // 0x14053259b: shr rax, 0x18
    rax = t240;

    // 0x14053259f: mov r13, r11
    r13 = v8437;

    // 0x1405325a9: mov rax, rsi
    rax = v8338;

    // 0x1405325ac: sub rax, rdi
    rax = t241;

    // 0x1405325af: imul rax, qword ptr [rbp - 0x30]
    rax = t242;

    // 0x1405325c0: and ebx, eax
    rbx = t243;

    // 0x1405325c2: and r10d, eax
    r10 = t244;

    // 0x1405325c5: mov rcx, rdx
    rcx = v8446;

    // 0x1405325c8: shr rcx, 0x19
    rcx = t245;

    // 0x1405325cc: mov r8, r11
    r8 = v8437;

    // 0x1405325d8: add r8d, ecx
    r8 = t246;

    // 0x1405325e0: seta sil
    rsi = t247;

    // 0x1405325f5: add r8d, esi
    r8 = t248;

    // 0x1405325f8: mov ebx, r8d
    rbx = t248;

    // 0x1405325fb: and ebx, eax
    rbx = t249;

    // 0x1405325fd: sub r8d, r13d
    r8 = t248;

    // 0x140532600: sub r8d, r9d
    r8 = t248;

    // 0x140532603: and eax, r8d
    rax = t250;

    // 0x14053260c: shl r8, 0x19
    r8 = t251;

    // 0x140532610: or r10, r8
    r10 = t252;

    // 0x140532613: mov rax, rdx
    rax = v8446;

    // 0x140532616: shr rax, 0x32
    rax = t253;

    // 0x140532626: seta r8b
    r8 = t254;

    // 0x14053262a: add ecx, esi
    rcx = t255;

    // 0x140532634: sete dil
    rdi = t256;

    // 0x140532638: and edi, esi
    rdi = t257;

    // 0x14053263a: or edi, r8d
    rdi = t258;

    // 0x14053263d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8318;

    // 0x140532645: mov rax, qword ptr [rbp - 0xb0]
    rax = v3121;

    // 0x14053264c: shr rax, 0x34
    rax = t259;

    // 0x140532650: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3056;

    // 0x140532662: mov r9, r11
    r9 = v8437;

    // 0x140532674: mov r8, qword ptr [rbp - 0x90]
    r8 = v8419;

    // 0x140532694: mov r14, rdx
    r14 = v8446;

    // 0x140532697: mov rcx, rdx
    rcx = v8446;

    // 0x14053269a: shr rcx, 0x31
    rcx = t260;

    // 0x1405326b0: mov r12, qword ptr [rbp - 0x150]
    r12 = v2673;

    // 0x1405326b7: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6550;

    // 0x1405326bf: mov r8, qword ptr [rbp - 0x120]
    r8 = v6832;

    // 0x1405326cb: mov r8, qword ptr [rbp - 0x68]
    r8 = v7683;

    // 0x1405326d4: mov r8, qword ptr [rbp - 0x98]
    r8 = v7782;

    // 0x1405326e0: mov r8, qword ptr [rbp - 0xa8]
    r8 = v7847;

    // 0x1405326ec: mov r8, qword ptr [rbp - 0x48]
    r8 = v7914;

    // 0x1405326f8: mov r8, qword ptr [rbp - 0x20]
    r8 = v8217;

    // 0x140532725: add r9d, dword ptr [rbp - 0x108]
    r9 = t261;

    // 0x14053272c: lea eax, [r9 + r15*4]
    rax = t261;

    // 0x140532730: add eax, edi
    rax = t262;

    // 0x140532732: sub eax, ebx
    rax = t262;

    // 0x14053273e: and r10, rcx
    r10 = t263;

    // 0x140532741: shl rax, 0x32
    rax = t264;

    // 0x140532745: or r10, rax
    r10 = t265;

    // 0x140532748: mov rax, r10
    rax = v9129;

    // 0x14053274b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8257;

    // 0x140532752: sub rax, rcx
    rax = t266;

    // 0x140532755: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8511;

    // 0x140532759: add rcx, rsi
    rcx = t267;

    // 0x14053275c: sub rax, rsi
    rax = t268;

    // 0x14053275f: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7246;

    // 0x140532766: imul rax, rbx
    rax = t269;

    // 0x14053276a: add rax, rcx
    rax = t270;

    // 0x140532775: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3069;

    // 0x14053277c: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5072;

    // 0x140532783: sub rcx, rsi
    rcx = t271;

    // 0x140532786: mov r8, qword ptr [rbp - 0x30]
    r8 = v6697;

    // 0x14053278a: mov rax, r8
    rax = v9203;

    // 0x14053278d: mov r15, qword ptr [rbp - 0x28]
    r15 = v5329;

    // 0x140532791: or rax, r15
    rax = t272;

    // 0x140532794: imul rax, rcx
    rax = t273;

    // 0x140532798: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6590;

    // 0x14053279f: sub rdi, rax
    rdi = t274;

    // 0x1405327a2: imul rdi, rbx
    rdi = t275;

    // 0x1405327a6: add rdi, rax
    rdi = t276;

    // 0x1405327a9: add rdi, rsi
    rdi = t277;

    // 0x1405327be: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4620;

    // 0x1405327d5: mov rsi, r14
    rsi = v8892;

    // 0x1405327d8: add rsi, rcx
    rsi = t278;

    // 0x1405327db: add rcx, qword ptr [rbp - 0x80]
    rcx = t279;

    // 0x1405327df: mov r9, qword ptr [rbp - 0x118]
    r9 = v7212;

    // 0x1405327e6: imul rsi, r9
    rsi = t280;

    // 0x1405327ea: sub rcx, rsi
    rcx = t281;

    // 0x1405327ed: add rsi, rax
    rsi = t282;

    // 0x1405327fa: add rax, rsi
    rax = t283;

    // 0x1405327fd: imul rcx, rbx
    rcx = t284;

    // 0x140532801: add rax, rcx
    rax = t285;

    // 0x14053280c: mov rax, qword ptr [rbp - 0x170]
    rax = v3095;

    // 0x140532813: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3983;

    // 0x14053281a: sub rax, rcx
    rax = t286;

    // 0x14053281d: imul rax, qword ptr [rbp - 0x78]
    rax = t287;

    // 0x140532822: add rax, rcx
    rax = t288;

    // 0x14053283a: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3919;

    // 0x140532851: imul rcx, r15
    rcx = v9419;

    // 0x140532855: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3108;

    // 0x14053285c: sub rsi, rdi
    rsi = t289;

    // 0x14053285f: sub rsi, rcx
    rsi = t290;

    // 0x140532862: imul rsi, qword ptr [rbp - 8]
    rsi = t291;

    // 0x140532867: add rsi, rcx
    rsi = t292;

    // 0x14053286a: add rsi, rdi
    rsi = t293;

    // 0x140532882: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v4047;

    // 0x140532899: imul rcx, r15
    rcx = v9501;

    // 0x1405328aa: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3121;

    // 0x1405328b1: imul rax, rsi
    rax = t294;

    // 0x1405328b5: sub rax, rcx
    rax = t295;

    // 0x1405328b8: imul rax, r8
    rax = t296;

    // 0x1405328bc: sub rsi, rcx
    rsi = t297;

    // 0x1405328bf: add rcx, rax
    rcx = t298;

    // 0x1405328c2: sub rsi, rax
    rsi = t299;

    // 0x1405328c5: imul rsi, rbx
    rsi = t300;

    // 0x1405328c9: add rsi, rcx
    rsi = t301;

    // 0x1405328d4: mov rcx, qword ptr [rbp - 0x180]
    rcx = v3134;

    // 0x1405328db: mov r14, qword ptr [rbp - 0x88]
    r14 = v7394;

    // 0x1405328e2: sub rcx, r14
    rcx = t302;

    // 0x1405328e5: mov rax, r9
    rax = v9308;

    // 0x1405328e8: imul rax, rcx
    rax = t303;

    // 0x1405328ec: sub r10, r14
    r10 = t304;

    // 0x1405328ef: sub r10, rax
    r10 = t305;

    // 0x1405328f2: sub rcx, rax
    rcx = t306;

    // 0x1405328f5: add rax, r14
    rax = t307;

    // 0x1405328f8: mov rbx, qword ptr [rbp - 0x128]
    rbx = v6365;

    // 0x1405328ff: imul r10, rbx
    r10 = v9614;

    // 0x140532903: add rax, r10
    rax = t308;

    // 0x140532906: sub rcx, r10
    rcx = t309;

    // 0x140532909: mov r9, qword ptr [rbp - 0x130]
    r9 = v6424;

    // 0x140532910: imul rcx, r9
    rcx = t310;

    // 0x140532914: add rcx, rax
    rcx = t311;

    // 0x14053291f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2792;

    // 0x140532942: add r14, rax
    r14 = v9590;

    // 0x140532945: sub rdx, rax
    rdx = v9687;

    // 0x140532955: imul rax, qword ptr [rbp - 0xd8]
    rax = v9735;

    // 0x14053295d: mov rcx, qword ptr [rbp - 0x138]
    rcx = v6015;

    // 0x140532964: add rcx, rdx
    rcx = t312;

    // 0x140532967: sub rcx, rax
    rcx = t313;

    // 0x14053296a: mov rsi, rcx
    rsi = v9757;

    // 0x140532977: add rcx, rsi
    rcx = t314;

    // 0x14053297a: imul rcx, qword ptr [rbp - 0xd0]
    rcx = t315;

    // 0x140532982: add rdx, qword ptr [rbp - 0x70]
    rdx = t316;

    // 0x140532989: sub rdx, rax
    rdx = t317;

    // 0x14053298c: add r14, rcx
    r14 = t318;

    // 0x14053298f: sub rdx, rcx
    rdx = t319;

    // 0x14053299c: add rax, rdx
    rax = t320;

    // 0x14053299f: imul rax, r9
    rax = t321;

    // 0x1405329a3: add rax, r14
    rax = t322;

    // 0x1405329da: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3030;

    // 0x1405329fd: mov rsi, r15
    rsi = v9207;

    // 0x140532a00: imul rax, r15
    rax = v9915;

    // 0x140532a0e: imul rsi, rcx
    rsi = v9923;

    // 0x140532a26: imul rcx, r8
    rcx = t323;

    // 0x140532a2a: sub rsi, rcx
    rsi = t324;

    // 0x140532a37: add rdx, rsi
    rdx = t325;

    // 0x140532a3a: imul rdx, rbx
    rdx = v9961;

    // 0x140532a3e: sub rsi, rdx
    rsi = t326;

    // 0x140532a41: mov r8, rsi
    r8 = v9973;

    // 0x140532a4e: add rsi, r8
    rsi = t327;

    // 0x140532a51: imul rsi, r9
    rsi = t328;

    // 0x140532a58: add rax, rcx
    rax = t329;

    // 0x140532a5b: add rax, rdx
    rax = t330;

    // 0x140532a5e: add rax, rsi
    rax = t331;

    // 0x140532a6b: add rcx, rax
    rcx = t332;

    // 0x140532a6e: add rcx, qword ptr [rbp - 0x18]
    rcx = t333;

    // 0x140532a79: pop rbp
    rbp = v2057;

    // 0x140429c29: mov rsp, r12
    rsp = v8934;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8949;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8962;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8975;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8988;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v9001;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9014;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9172;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9250;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9344;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v9379;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9461;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9569;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9666;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000f5d9: mov rsi, rcx
    rsi = v10073;

    // 0x14000f5e6: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x14000f5f0: mov r10, r8
    r10 = v10079;

    // 0x14000f5f3: imul r10, r9
    r10 = t334;

    // 0x14000f5f7: mov rbx, r10
    rbx = v10215;

    // 0x14000f5fa: shr rbx, 0x20
    rbx = t335;

    // 0x14000f5fe: mov rcx, r10
    rcx = v10215;

    // 0x14000f601: shr rcx, 0x3c
    rcx = t336;

    // 0x14000f605: shr rbx, cl
    rbx = t337;

    // 0x14000f608: xor rbx, r10
    rbx = t338;

    // 0x14000f60b: imul rbx, r9
    rbx = t339;

    // 0x14000f60f: xor rbx, r8
    rbx = t340;

    // 0x14000f615: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000f628: imul rcx, rbx
    rcx = t341;

    // 0x14000f636: xor rdi, r8
    rdi = t342;

    // 0x14000f639: xor rdi, rcx
    rdi = t343;

    // 0x14000f63c: imul rbx, rax
    rbx = t344;

    // 0x14000f647: sub rax, rbx
    rax = t345;

    // 0x14000f64a: mov rcx, rdi
    rcx = v10290;

    // 0x14000f64d: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t346;
    *(uint8_t*)0x7fff001fee4e = t347;
    *(uint8_t*)0x7fff001fee4d = t348;
    *(uint8_t*)0x7fff001fee4c = t349;
    *(uint8_t*)0x7fff001fee4b = t350;
    *(uint8_t*)0x7fff001fee4a = t351;
    *(uint8_t*)0x7fff001fee49 = t352;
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
    *(uint8_t*)0x7fff001fee77 = t353;
    *(uint8_t*)0x7fff001fee76 = t354;
    *(uint8_t*)0x7fff001fee75 = t355;
    *(uint8_t*)0x7fff001fee74 = t356;
    *(uint8_t*)0x7fff001fee73 = t357;
    *(uint8_t*)0x7fff001fee72 = t358;
    *(uint8_t*)0x7fff001fee71 = t359;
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
    *(uint8_t*)0x7fff001fee97 = t360;
    *(uint8_t*)0x7fff001fee96 = t361;
    *(uint8_t*)0x7fff001fee95 = t362;
    *(uint8_t*)0x7fff001fee94 = t363;
    *(uint8_t*)0x7fff001fee93 = t364;
    *(uint8_t*)0x7fff001fee92 = t365;
    *(uint8_t*)0x7fff001fee91 = t366;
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
    *(uint8_t*)0x7fff001feecf = t367;
    *(uint8_t*)0x7fff001feece = t368;
    *(uint8_t*)0x7fff001feecd = t369;
    *(uint8_t*)0x7fff001feecc = t370;
    *(uint8_t*)0x7fff001feecb = t371;
    *(uint8_t*)0x7fff001feeca = t372;
    *(uint8_t*)0x7fff001feec9 = t373;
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
    *(uint8_t*)0x7fff001fee27 = t374;
    *(uint8_t*)0x7fff001fee26 = t375;
    *(uint8_t*)0x7fff001fee25 = t376;
    *(uint8_t*)0x7fff001fee24 = t377;
    *(uint8_t*)0x7fff001fee23 = t378;
    *(uint8_t*)0x7fff001fee22 = t379;
    *(uint8_t*)0x7fff001fee21 = t380;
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
    *(uint8_t*)0x7fff001fef2f = t381;
    *(uint8_t*)0x7fff001fef2e = t382;
    *(uint8_t*)0x7fff001fef2d = t383;
    *(uint8_t*)0x7fff001fef2c = t384;
    *(uint8_t*)0x7fff001fef2b = t385;
    *(uint8_t*)0x7fff001fef2a = t386;
    *(uint8_t*)0x7fff001fef29 = t387;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t388;
    *(uint8_t*)0x7fff001fef3e = t389;
    *(uint8_t*)0x7fff001fef3d = t390;
    *(uint8_t*)0x7fff001fef3c = t391;
    *(uint8_t*)0x7fff001fef3b = t392;
    *(uint8_t*)0x7fff001fef3a = t393;
    *(uint8_t*)0x7fff001fef39 = t394;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t395;
    *(uint8_t*)0x7fff001fef46 = t396;
    *(uint8_t*)0x7fff001fef45 = t397;
    *(uint8_t*)0x7fff001fef44 = t398;
    *(uint8_t*)0x7fff001fef43 = t399;
    *(uint8_t*)0x7fff001fef42 = t400;
    *(uint8_t*)0x7fff001fef41 = t401;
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
    *(uint8_t*)0x7fff001fef67 = t402;
    *(uint8_t*)0x7fff001fef66 = t403;
    *(uint8_t*)0x7fff001fef65 = t404;
    *(uint8_t*)0x7fff001fef64 = t405;
    *(uint8_t*)0x7fff001fef63 = t406;
    *(uint8_t*)0x7fff001fef62 = t407;
    *(uint8_t*)0x7fff001fef61 = t408;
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
    *(uint8_t*)0x7fff001fef97 = t409;
    *(uint8_t*)0x7fff001fef96 = t410;
    *(uint8_t*)0x7fff001fef95 = t411;
    *(uint8_t*)0x7fff001fef94 = t412;
    *(uint8_t*)0x7fff001fef93 = t413;
    *(uint8_t*)0x7fff001fef92 = t414;
    *(uint8_t*)0x7fff001fef91 = t415;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t416;
    *(uint8_t*)0x7fff001fef9e = t417;
    *(uint8_t*)0x7fff001fef9d = t418;
    *(uint8_t*)0x7fff001fef9c = t419;
    *(uint8_t*)0x7fff001fef9b = t420;
    *(uint8_t*)0x7fff001fef9a = t421;
    *(uint8_t*)0x7fff001fef99 = t422;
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
    *(uint8_t*)0x7fff001fefb7 = t423;
    *(uint8_t*)0x7fff001fefb6 = t424;
    *(uint8_t*)0x7fff001fefb5 = t425;
    *(uint8_t*)0x7fff001fefb4 = t426;
    *(uint8_t*)0x7fff001fefb3 = t427;
    *(uint8_t*)0x7fff001fefb2 = t428;
    *(uint8_t*)0x7fff001fefb1 = t429;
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

    // 0x1403ce41a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141263a7e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141263a8f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405313bd: push rbp
    *(uint8_t*)0x7fff001fee37 = t402;
    *(uint8_t*)0x7fff001fee36 = t403;
    *(uint8_t*)0x7fff001fee35 = t404;
    *(uint8_t*)0x7fff001fee34 = t405;
    *(uint8_t*)0x7fff001fee33 = t406;
    *(uint8_t*)0x7fff001fee32 = t407;
    *(uint8_t*)0x7fff001fee31 = t408;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1405313cc: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x58;
    *(uint8_t*)0x7fff001fed36 = 0xcc;
    *(uint8_t*)0x7fff001fed35 = 0xdd;
    *(uint8_t*)0x7fff001fed34 = 0x1a;
    *(uint8_t*)0x7fff001fed33 = 0x5e;
    *(uint8_t*)0x7fff001fed32 = 0xb2;
    *(uint8_t*)0x7fff001fed31 = 0x65;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1405313d8: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t430;
    *(uint8_t*)0x7fff001fedf6 = t431;
    *(uint8_t*)0x7fff001fedf5 = t432;
    *(uint8_t*)0x7fff001fedf4 = t433;
    *(uint8_t*)0x7fff001fedf3 = t434;
    *(uint8_t*)0x7fff001fedf2 = t435;
    *(uint8_t*)0x7fff001fedf1 = t436;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x140531422: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x23cc60a6068b0854;

    // 0x140531429: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2878;

    // 0x140531439: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3314b8b3364f2e14;

    // 0x140531440: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2908;

    // 0x140531449: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t437;
    *(uint8_t*)0x7fff001fedae = t438;
    *(uint8_t*)0x7fff001fedad = t439;
    *(uint8_t*)0x7fff001fedac = t440;
    *(uint8_t*)0x7fff001fedab = t441;
    *(uint8_t*)0x7fff001fedaa = t442;
    *(uint8_t*)0x7fff001feda9 = t443;
    *(uint64_t*)0x7fff001feda8 = v2921;

    // 0x14053145d: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x3314b8b3364f2e13;

    // 0x140531464: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v2951;

    // 0x14053147a: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v2991;

    // 0x140531486: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t444;
    *(uint8_t*)0x7fff001fed8e = t445;
    *(uint8_t*)0x7fff001fed8d = t446;
    *(uint8_t*)0x7fff001fed8c = t447;
    *(uint8_t*)0x7fff001fed8b = t448;
    *(uint8_t*)0x7fff001fed8a = t449;
    *(uint8_t*)0x7fff001fed89 = t450;
    *(uint64_t*)0x7fff001fed88 = v3004;

    // 0x140531495: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t451;
    *(uint8_t*)0x7fff001fedee = t452;
    *(uint8_t*)0x7fff001feded = t453;
    *(uint8_t*)0x7fff001fedec = t454;
    *(uint8_t*)0x7fff001fedeb = t455;
    *(uint8_t*)0x7fff001fedea = t456;
    *(uint8_t*)0x7fff001fede9 = t457;
    *(uint64_t*)0x7fff001fede8 = v3017;

    // 0x1405314a1: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x40;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x3d;
    *(uint64_t*)0x7fff001fed78 = v3030;

    // 0x1405314b0: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t458;
    *(uint8_t*)0x7fff001feda6 = t459;
    *(uint8_t*)0x7fff001feda5 = t460;
    *(uint8_t*)0x7fff001feda4 = t461;
    *(uint8_t*)0x7fff001feda3 = t462;
    *(uint8_t*)0x7fff001feda2 = t463;
    *(uint8_t*)0x7fff001feda1 = t464;
    *(uint64_t*)0x7fff001feda0 = v3043;

    // 0x1405314bf: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3056;

    // 0x1405314ce: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t465;
    *(uint8_t*)0x7fff001fecbe = t466;
    *(uint8_t*)0x7fff001fecbd = t467;
    *(uint8_t*)0x7fff001fecbc = t468;
    *(uint8_t*)0x7fff001fecbb = t469;
    *(uint8_t*)0x7fff001fecba = t470;
    *(uint8_t*)0x7fff001fecb9 = t471;
    *(uint64_t*)0x7fff001fecb8 = v3069;

    // 0x1405314dd: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t472;
    *(uint8_t*)0x7fff001fecde = t473;
    *(uint8_t*)0x7fff001fecdd = t474;
    *(uint8_t*)0x7fff001fecdc = t475;
    *(uint8_t*)0x7fff001fecdb = t476;
    *(uint8_t*)0x7fff001fecda = t477;
    *(uint8_t*)0x7fff001fecd9 = t478;
    *(uint64_t*)0x7fff001fecd8 = v3082;

    // 0x1405314ec: mov qword ptr [rbp - 0x170], rbx
    *(uint8_t*)0x7fff001fecc7 = t479;
    *(uint8_t*)0x7fff001fecc6 = t480;
    *(uint8_t*)0x7fff001fecc5 = t481;
    *(uint8_t*)0x7fff001fecc4 = t482;
    *(uint8_t*)0x7fff001fecc3 = t483;
    *(uint8_t*)0x7fff001fecc2 = t484;
    *(uint8_t*)0x7fff001fecc1 = t485;
    *(uint64_t*)0x7fff001fecc0 = v3095;

    // 0x1405314fb: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t486;
    *(uint8_t*)0x7fff001fed3e = t487;
    *(uint8_t*)0x7fff001fed3d = t488;
    *(uint8_t*)0x7fff001fed3c = t489;
    *(uint8_t*)0x7fff001fed3b = t490;
    *(uint8_t*)0x7fff001fed3a = t491;
    *(uint8_t*)0x7fff001fed39 = t492;
    *(uint64_t*)0x7fff001fed38 = v3108;

    // 0x14053150a: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t493;
    *(uint8_t*)0x7fff001fed86 = t494;
    *(uint8_t*)0x7fff001fed85 = t495;
    *(uint8_t*)0x7fff001fed84 = t496;
    *(uint8_t*)0x7fff001fed83 = t497;
    *(uint8_t*)0x7fff001fed82 = t498;
    *(uint8_t*)0x7fff001fed81 = t499;
    *(uint64_t*)0x7fff001fed80 = v3121;

    // 0x140531519: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t500;
    *(uint8_t*)0x7fff001fecb6 = t501;
    *(uint8_t*)0x7fff001fecb5 = t502;
    *(uint8_t*)0x7fff001fecb4 = t503;
    *(uint8_t*)0x7fff001fecb3 = t504;
    *(uint8_t*)0x7fff001fecb2 = t505;
    *(uint8_t*)0x7fff001fecb1 = t506;
    *(uint64_t*)0x7fff001fecb0 = v3134;

    // 0x14053152a: mov qword ptr [r8 + rax], r9
    *(uint8_t*)0x7fff001fecaf = t472;
    *(uint8_t*)0x7fff001fecae = t473;
    *(uint8_t*)0x7fff001fecad = t474;
    *(uint8_t*)0x7fff001fecac = t475;
    *(uint8_t*)0x7fff001fecab = t476;
    *(uint8_t*)0x7fff001fecaa = t477;
    *(uint8_t*)0x7fff001feca9 = t478;
    *(uint64_t*)0x7fff001feca8 = v3082;

    // 0x140531562: mov qword ptr [r8 + rax], rsi
    *(uint8_t*)0x7fff001fecaf = t444;
    *(uint8_t*)0x7fff001fecae = t445;
    *(uint8_t*)0x7fff001fecad = t446;
    *(uint8_t*)0x7fff001fecac = t447;
    *(uint8_t*)0x7fff001fecab = t448;
    *(uint8_t*)0x7fff001fecaa = t449;
    *(uint8_t*)0x7fff001feca9 = t450;
    *(uint64_t*)0x7fff001feca8 = v3004;

    // 0x14053159a: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001fecaf = t465;
    *(uint8_t*)0x7fff001fecae = t466;
    *(uint8_t*)0x7fff001fecad = t467;
    *(uint8_t*)0x7fff001fecac = t468;
    *(uint8_t*)0x7fff001fecab = t469;
    *(uint8_t*)0x7fff001fecaa = t470;
    *(uint8_t*)0x7fff001feca9 = t471;
    *(uint64_t*)0x7fff001feca8 = v3069;

    // 0x1405315d2: mov qword ptr [r8 + rax], rdi
    *(uint64_t*)0x7fff001feca8 = v2991;

    // 0x14053160a: mov qword ptr [r8 + rax], r10
    *(uint8_t*)0x7fff001fecaf = t451;
    *(uint8_t*)0x7fff001fecae = t452;
    *(uint8_t*)0x7fff001fecad = t453;
    *(uint8_t*)0x7fff001fecac = t454;
    *(uint8_t*)0x7fff001fecab = t455;
    *(uint8_t*)0x7fff001fecaa = t456;
    *(uint8_t*)0x7fff001feca9 = t457;
    *(uint64_t*)0x7fff001feca8 = v3017;

    // 0x140531642: mov qword ptr [r8 + rax], r11
    *(uint8_t*)0x7fff001fecaf = t493;
    *(uint8_t*)0x7fff001fecae = t494;
    *(uint8_t*)0x7fff001fecad = t495;
    *(uint8_t*)0x7fff001fecac = t496;
    *(uint8_t*)0x7fff001fecab = t497;
    *(uint8_t*)0x7fff001fecaa = t498;
    *(uint8_t*)0x7fff001feca9 = t499;
    *(uint64_t*)0x7fff001feca8 = v3121;

    // 0x14053167a: mov qword ptr [r8 + rax], rbx
    *(uint8_t*)0x7fff001fecaf = t479;
    *(uint8_t*)0x7fff001fecae = t480;
    *(uint8_t*)0x7fff001fecad = t481;
    *(uint8_t*)0x7fff001fecac = t482;
    *(uint8_t*)0x7fff001fecab = t483;
    *(uint8_t*)0x7fff001fecaa = t484;
    *(uint8_t*)0x7fff001feca9 = t485;
    *(uint64_t*)0x7fff001feca8 = v3095;

    // 0x1405316b9: mov qword ptr [r8 + rax], rdx
    *(uint8_t*)0x7fff001fecaf = t507;
    *(uint8_t*)0x7fff001fecae = t508;
    *(uint8_t*)0x7fff001fecad = t509;
    *(uint8_t*)0x7fff001fecac = t510;
    *(uint8_t*)0x7fff001fecab = t511;
    *(uint8_t*)0x7fff001fecaa = t512;
    *(uint8_t*)0x7fff001feca9 = t513;
    *(uint64_t*)0x7fff001feca8 = v3583;

    // 0x14053170b: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v3658;

    // 0x140531712: mov qword ptr [r9 + rdx], r10
    *(uint64_t*)0x7fff001feca8 = v3636;

    // 0x1405317b7: mov qword ptr [r10 + r9], rax
    *(uint8_t*)0x7fff001fecaf = 0x27;
    *(uint8_t*)0x7fff001fecae = 0xaf;
    *(uint8_t*)0x7fff001fecad = 0xf0;
    *(uint8_t*)0x7fff001fecac = 0x57;
    *(uint8_t*)0x7fff001fecab = 0x8;
    *(uint8_t*)0x7fff001fecaa = 0x71;
    *(uint8_t*)0x7fff001feca9 = 0x7;
    *(uint64_t*)0x7fff001feca8 = v3847;

    // 0x1405317f3: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x27;
    *(uint8_t*)0x7fff001fecce = 0xaf;
    *(uint8_t*)0x7fff001feccd = 0xf0;
    *(uint8_t*)0x7fff001feccc = 0x57;
    *(uint8_t*)0x7fff001feccb = 0x8;
    *(uint8_t*)0x7fff001fecca = 0x71;
    *(uint8_t*)0x7fff001fecc9 = 0x7;
    *(uint64_t*)0x7fff001fecc8 = v3919;

    // 0x140531832: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x27;
    *(uint8_t*)0x7fff001fecd6 = 0xaf;
    *(uint8_t*)0x7fff001fecd5 = 0xf0;
    *(uint8_t*)0x7fff001fecd4 = 0x57;
    *(uint8_t*)0x7fff001fecd3 = 0x8;
    *(uint8_t*)0x7fff001fecd2 = 0x71;
    *(uint8_t*)0x7fff001fecd1 = 0x7;
    *(uint64_t*)0x7fff001fecd0 = v3983;

    // 0x140531871: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x27;
    *(uint8_t*)0x7fff001fed4e = 0xaf;
    *(uint8_t*)0x7fff001fed4d = 0xf0;
    *(uint8_t*)0x7fff001fed4c = 0x57;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x71;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v4047;

    // 0x1405318a2: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4101;

    // 0x1405318d0: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4161;

    // 0x14053199f: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v4223;

    // 0x1405319b0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4444;

    // 0x1405319e1: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x146a326727adbd26;

    // 0x140531a13: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4513;

    // 0x140531a1e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v4583;

    // 0x140531a6a: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4662;

    // 0x140531a9a: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xff;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0xee;
    *(uint64_t*)0x7fff001fece0 = v2673;

    // 0x140531b9e: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x7915a3abb5a2abf0;

    // 0x140531bb3: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5040;

    // 0x140531bc9: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v5057;

    // 0x140531bdb: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x27;
    *(uint8_t*)0x7fff001fecee = 0xaf;
    *(uint8_t*)0x7fff001feced = 0xf0;
    *(uint8_t*)0x7fff001fecec = 0x57;
    *(uint8_t*)0x7fff001feceb = 0x8;
    *(uint8_t*)0x7fff001fecea = 0x71;
    *(uint8_t*)0x7fff001fece9 = 0x7;
    *(uint64_t*)0x7fff001fece8 = v5072;

    // 0x140531ca8: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0xaf;
    *(uint8_t*)0x7fff001fed6e = 0xef;
    *(uint8_t*)0x7fff001fed6d = 0xfe;
    *(uint8_t*)0x7fff001fed6c = 0xbd;
    *(uint8_t*)0x7fff001fed6b = 0xb3;
    *(uint8_t*)0x7fff001fed6a = 0xfc;
    *(uint8_t*)0x7fff001fed69 = 0xf7;
    *(uint64_t*)0x7fff001fed68 = v4620;

    // 0x140531cca: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5329;

    // 0x140531cd5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5342;

    // 0x140531ced: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5087;

    // 0x140531d25: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x489c609fbb09d930;

    // 0x140531d59: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5507;

    // 0x140531d67: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xf4;
    *(uint8_t*)0x7fff001fecf6 = 0x54;
    *(uint8_t*)0x7fff001fecf5 = 0x9f;
    *(uint8_t*)0x7fff001fecf4 = 0xd6;
    *(uint8_t*)0x7fff001fecf3 = 0x17;
    *(uint8_t*)0x7fff001fecf2 = 0x6b;
    *(uint8_t*)0x7fff001fecf1 = 0x8d;
    *(uint64_t*)0x7fff001fecf0 = v5538;

    // 0x140531d78: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x58;
    *(uint8_t*)0x7fff001fed56 = 0xcc;
    *(uint8_t*)0x7fff001fed55 = 0xdd;
    *(uint8_t*)0x7fff001fed54 = 0x1a;
    *(uint8_t*)0x7fff001fed53 = 0x5e;
    *(uint8_t*)0x7fff001fed52 = 0xb2;
    *(uint8_t*)0x7fff001fed51 = 0x65;
    *(uint64_t*)0x7fff001fed50 = v5558;

    // 0x140531e83: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v5868;

    // 0x140531ea5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5912;

    // 0x140531edd: and eax, edx
    *(bytes<0>*)<sym> = t514;

    // 0x140531edf: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t515;
    *(uint8_t*)0x7fff001fed66 = t516;
    *(uint8_t*)0x7fff001fed65 = t517;
    *(uint8_t*)0x7fff001fed64 = t518;
    *(uint8_t*)0x7fff001fed63 = t519;
    *(uint8_t*)0x7fff001fed62 = t520;
    *(uint8_t*)0x7fff001fed61 = t521;
    *(uint64_t*)0x7fff001fed60 = v5986;

    // 0x140531ef0: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t522;
    *(uint8_t*)0x7fff001fecfe = t523;
    *(uint8_t*)0x7fff001fecfd = t524;
    *(uint8_t*)0x7fff001fecfc = t525;
    *(uint8_t*)0x7fff001fecfb = t526;
    *(uint8_t*)0x7fff001fecfa = t527;
    *(uint8_t*)0x7fff001fecf9 = t528;
    *(uint64_t*)0x7fff001fecf8 = v6015;

    // 0x140532056: and r12d, esi
    *(bytes<0>*)<sym> = t529;

    // 0x140532063: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t530;
    *(uint8_t*)0x7fff001fedc6 = t531;
    *(uint8_t*)0x7fff001fedc5 = t532;
    *(uint8_t*)0x7fff001fedc4 = t533;
    *(uint8_t*)0x7fff001fedc3 = t534;
    *(uint8_t*)0x7fff001fedc2 = t535;
    *(uint8_t*)0x7fff001fedc1 = t536;
    *(uint64_t*)0x7fff001fedc0 = v6442;

    // 0x1405320a9: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t537;
    *(uint8_t*)0x7fff001fee1e = t538;
    *(uint8_t*)0x7fff001fee1d = t539;
    *(uint8_t*)0x7fff001fee1c = t540;
    *(uint8_t*)0x7fff001fee1b = t541;
    *(uint8_t*)0x7fff001fee1a = t542;
    *(uint8_t*)0x7fff001fee19 = t543;
    *(uint64_t*)0x7fff001fee18 = v6550;

    // 0x1405320d1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xf0;
    *(uint64_t*)0x7fff001fede0 = v6590;

    // 0x140532123: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t544;
    *(uint8_t*)0x7fff001fee2e = t545;
    *(uint8_t*)0x7fff001fee2d = t546;
    *(uint8_t*)0x7fff001fee2c = t547;
    *(uint8_t*)0x7fff001fee2b = t548;
    *(uint8_t*)0x7fff001fee2a = t549;
    *(uint8_t*)0x7fff001fee29 = t550;
    *(uint64_t*)0x7fff001fee28 = v6677;

    // 0x14053212e: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t551;
    *(uint8_t*)0x7fff001fee06 = t552;
    *(uint8_t*)0x7fff001fee05 = t553;
    *(uint8_t*)0x7fff001fee04 = t554;
    *(uint8_t*)0x7fff001fee03 = t555;
    *(uint8_t*)0x7fff001fee02 = t556;
    *(uint8_t*)0x7fff001fee01 = t557;
    *(uint64_t*)0x7fff001fee00 = v6697;

    // 0x14053215d: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6365;

    // 0x140532175: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t558;
    *(uint8_t*)0x7fff001fed06 = t559;
    *(uint8_t*)0x7fff001fed05 = t560;
    *(uint8_t*)0x7fff001fed04 = t561;
    *(uint8_t*)0x7fff001fed03 = t562;
    *(uint8_t*)0x7fff001fed02 = t563;
    *(uint8_t*)0x7fff001fed01 = t564;
    *(uint64_t*)0x7fff001fed00 = v6424;

    // 0x14053217f: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t565;
    *(uint8_t*)0x7fff001fed16 = t566;
    *(uint8_t*)0x7fff001fed15 = t567;
    *(uint8_t*)0x7fff001fed14 = t568;
    *(uint8_t*)0x7fff001fed13 = t569;
    *(uint8_t*)0x7fff001fed12 = t570;
    *(uint8_t*)0x7fff001fed11 = t571;
    *(uint64_t*)0x7fff001fed10 = v6832;

    // 0x14053218b: mov r9d, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x14053218e: and r9d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x140532191: mov eax, r14d
    *(bytes<0>*)<sym> = t572;

    // 0x140532194: and eax, 0x392f80e0
    *(bytes<0>*)<sym> = t574;

    // 0x140532199: add eax, eax
    *(bytes<0>*)<sym> = t575;

    // 0x14053219b: lea edx, [r14 + 0x792f80e0]
    *(bytes<0>*)<sym> = t576;

    // 0x1405321a2: and edx, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1405321a4: neg eax
    *(bytes<0>*)<sym> = t578;

    // 0x1405321a6: add eax, r14d
    *(bytes<0>*)<sym> = t579;

    // 0x1405321a9: add eax, 0x792f80e0
    *(bytes<0>*)<sym> = t580;

    // 0x1405321ae: and eax, ecx
    *(bytes<0>*)<sym> = t581;

    // 0x1405321b7: mov edi, esi
    *(bytes<0>*)<sym> = t582;

    // 0x1405321b9: and edi, ecx
    *(bytes<0>*)<sym> = t583;

    // 0x1405321c2: and r8d, 0x224abdc7
    *(bytes<0>*)<sym> = t584;

    // 0x1405321cb: cmp eax, edx
    *(bytes<0>*)<sym> = t585;

    // 0x1405321d0: cmp edx, r9d
    *(bytes<0>*)<sym> = t586;

    // 0x1405321d3: adc esi, 0x51255ee3
    *(bytes<0>*)<sym> = t587;

    // 0x1405321db: sub edx, r8d
    *(bytes<0>*)<sym> = t588;

    // 0x1405321de: sub edx, ebx
    *(bytes<0>*)<sym> = t589;

    // 0x1405321ea: and r9d, ecx
    *(bytes<0>*)<sym> = t590;

    // 0x1405321f4: and esi, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1405321f6: add r8d, ebx
    *(bytes<0>*)<sym> = t592;

    // 0x1405321f9: neg r8d
    *(bytes<0>*)<sym> = t593;

    // 0x1405321fc: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t594;

    // 0x14053220a: cmp r9d, esi
    *(bytes<0>*)<sym> = t595;

    // 0x140532214: cmp esi, edi
    *(bytes<0>*)<sym> = t596;

    // 0x140532224: movzx edx, dl
    *(bytes<0>*)<sym> = t597;
    *(bytes<0>*)<sym> = t598;

    // 0x14053224e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t599;
    *(uint8_t*)0x7fff001fee16 = t600;
    *(uint8_t*)0x7fff001fee15 = t601;
    *(uint8_t*)0x7fff001fee14 = t602;
    *(uint8_t*)0x7fff001fee13 = t603;
    *(uint8_t*)0x7fff001fee12 = t604;
    *(uint8_t*)0x7fff001fee11 = t605;
    *(uint64_t*)0x7fff001fee10 = v7194;

    // 0x140532255: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = t606;
    *(uint8_t*)0x7fff001fed1e = t607;
    *(uint8_t*)0x7fff001fed1d = t608;
    *(uint8_t*)0x7fff001fed1c = t609;
    *(uint8_t*)0x7fff001fed1b = t610;
    *(uint8_t*)0x7fff001fed1a = t611;
    *(uint8_t*)0x7fff001fed19 = t612;
    *(uint64_t*)0x7fff001fed18 = v7212;

    // 0x14053227a: mov r8d, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x14053227d: and r8d, r11d
    *(bytes<0>*)<sym> = t614;

    // 0x140532280: mov edx, r15d
    *(bytes<0>*)<sym> = t613;

    // 0x140532283: and edx, 0x6dff38
    *(bytes<0>*)<sym> = t615;

    // 0x140532289: add edx, edx
    *(bytes<0>*)<sym> = t616;

    // 0x14053228b: lea r10d, [r15 + 0x16dff38]
    *(bytes<0>*)<sym> = t617;

    // 0x140532292: and r10d, r11d
    *(bytes<0>*)<sym> = t618;

    // 0x140532295: neg edx
    *(bytes<0>*)<sym> = t619;

    // 0x140532297: lea ecx, [r15 + rdx]
    *(bytes<0>*)<sym> = t620;

    // 0x14053229b: add ecx, 0x16dff38
    *(bytes<0>*)<sym> = t621;

    // 0x1405322a1: and ecx, r11d
    *(bytes<0>*)<sym> = t622;

    // 0x1405322ab: mov edi, esi
    *(bytes<0>*)<sym> = t623;

    // 0x1405322ad: and edi, r11d
    *(bytes<0>*)<sym> = t624;

    // 0x1405322b7: and r9d, 0x152db77
    *(bytes<0>*)<sym> = t625;

    // 0x1405322c0: cmp ecx, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x1405322c6: cmp r10d, r8d
    *(bytes<0>*)<sym> = t627;

    // 0x1405322db: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x27;
    *(uint8_t*)0x7fff001fedae = 0xaf;
    *(uint8_t*)0x7fff001fedad = 0xf0;
    *(uint8_t*)0x7fff001fedac = 0x57;
    *(uint8_t*)0x7fff001fedab = 0x8;
    *(uint8_t*)0x7fff001fedaa = 0x71;
    *(uint8_t*)0x7fff001feda9 = 0x7;
    *(uint64_t*)0x7fff001feda8 = v7394;

    // 0x1405322e2: adc esi, 0x1a96dbb
    *(bytes<0>*)<sym> = t628;

    // 0x1405322ea: sub edx, r9d
    *(bytes<0>*)<sym> = t629;

    // 0x1405322ed: sub edx, ebx
    *(bytes<0>*)<sym> = t630;

    // 0x1405322f9: and r10d, r11d
    *(bytes<0>*)<sym> = t631;

    // 0x14053230a: and edx, 0x3101
    *(bytes<0>*)<sym> = t632;

    // 0x140532310: and esi, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x140532313: add r9d, ebx
    *(bytes<0>*)<sym> = t634;

    // 0x140532316: neg r9d
    *(bytes<0>*)<sym> = t635;

    // 0x14053231c: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t636;

    // 0x140532327: and r11d, ebx
    *(bytes<0>*)<sym> = t637;

    // 0x14053232c: cmp r10d, esi
    *(bytes<0>*)<sym> = t638;

    // 0x140532344: mov qword ptr [r9 + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xf5;
    *(uint64_t*)0x7fff001ff008 = v7557;

    // 0x140532348: or ebx, r11d
    *(bytes<0>*)<sym> = t639;

    // 0x14053234b: add ebx, edx
    *(bytes<0>*)<sym> = t640;

    // 0x14053234d: cmp esi, edi
    *(bytes<0>*)<sym> = t641;

    // 0x140532354: sub r8d, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x140532357: add r8d, 0x3880
    *(bytes<0>*)<sym> = t643;

    // 0x140532372: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t644;
    *(uint8_t*)0x7fff001fedb6 = t645;
    *(uint8_t*)0x7fff001fedb5 = t646;
    *(uint8_t*)0x7fff001fedb4 = t647;
    *(uint8_t*)0x7fff001fedb3 = t648;
    *(uint8_t*)0x7fff001fedb2 = t649;
    *(uint8_t*)0x7fff001fedb1 = t650;
    *(uint64_t*)0x7fff001fedb0 = v7637;

    // 0x140532386: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t651;
    *(uint8_t*)0x7fff001fedce = t652;
    *(uint8_t*)0x7fff001fedcd = t653;
    *(uint8_t*)0x7fff001fedcc = t654;
    *(uint8_t*)0x7fff001fedcb = t655;
    *(uint8_t*)0x7fff001fedca = t656;
    *(uint8_t*)0x7fff001fedc9 = t657;
    *(uint64_t*)0x7fff001fedc8 = v7683;

    // 0x14053239f: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t658;
    *(uint8_t*)0x7fff001fed26 = t659;
    *(uint8_t*)0x7fff001fed25 = t660;
    *(uint8_t*)0x7fff001fed24 = t661;
    *(uint8_t*)0x7fff001fed23 = t662;
    *(uint8_t*)0x7fff001fed22 = t663;
    *(uint8_t*)0x7fff001fed21 = t664;
    *(uint64_t*)0x7fff001fed20 = v7246;

    // 0x1405323b3: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t665;
    *(uint8_t*)0x7fff001fee2e = t666;
    *(uint8_t*)0x7fff001fee2d = t667;
    *(uint8_t*)0x7fff001fee2c = t668;
    *(uint8_t*)0x7fff001fee2b = t669;
    *(uint8_t*)0x7fff001fee2a = t670;
    *(uint8_t*)0x7fff001fee29 = t671;
    *(uint64_t*)0x7fff001fee28 = v7736;

    // 0x1405323be: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t672;
    *(uint8_t*)0x7fff001fedbe = t673;
    *(uint8_t*)0x7fff001fedbd = t674;
    *(uint8_t*)0x7fff001fedbc = t675;
    *(uint8_t*)0x7fff001fedbb = t676;
    *(uint8_t*)0x7fff001fedba = t677;
    *(uint8_t*)0x7fff001fedb9 = t678;
    *(uint64_t*)0x7fff001fedb8 = v7760;

    // 0x1405323c9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t679;
    *(uint8_t*)0x7fff001fed9e = t680;
    *(uint8_t*)0x7fff001fed9d = t681;
    *(uint8_t*)0x7fff001fed9c = t682;
    *(uint8_t*)0x7fff001fed9b = t683;
    *(uint8_t*)0x7fff001fed9a = t684;
    *(uint8_t*)0x7fff001fed99 = t685;
    *(uint64_t*)0x7fff001fed98 = v7782;

    // 0x1405323f5: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t686;
    *(uint8_t*)0x7fff001fed8e = t687;
    *(uint8_t*)0x7fff001fed8d = t688;
    *(uint8_t*)0x7fff001fed8c = t689;
    *(uint8_t*)0x7fff001fed8b = t690;
    *(uint8_t*)0x7fff001fed8a = t691;
    *(uint8_t*)0x7fff001fed89 = t692;
    *(uint64_t*)0x7fff001fed88 = v7847;

    // 0x140532421: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t693;
    *(uint8_t*)0x7fff001fedee = t694;
    *(uint8_t*)0x7fff001feded = t695;
    *(uint8_t*)0x7fff001fedec = t696;
    *(uint8_t*)0x7fff001fedeb = t697;
    *(uint8_t*)0x7fff001fedea = t698;
    *(uint8_t*)0x7fff001fede9 = t699;
    *(uint64_t*)0x7fff001fede8 = v7914;

    // 0x14053244a: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x88710710;

    // 0x140532451: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140532476: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x4f5fe0af;

    // 0x14053247c: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x4f5fe0af;

    // 0x14053248c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xb0a00000;

    // 0x140532495: test esi, 0x7ffe0001
    *(bytes<0>*)<sym> = 0x30a00000;

    // 0x1405324dc: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t700;
    *(uint8_t*)0x7fff001fee16 = t701;
    *(uint8_t*)0x7fff001fee15 = t702;
    *(uint8_t*)0x7fff001fee14 = t703;
    *(uint8_t*)0x7fff001fee13 = t704;
    *(uint8_t*)0x7fff001fee12 = t705;
    *(uint8_t*)0x7fff001fee11 = t706;
    *(uint64_t*)0x7fff001fee10 = v8217;

    // 0x1405324e7: imul eax, ecx, 0x9aeca6ab
    *(bytes<0>*)<sym> = t707;

    // 0x140532501: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t708;
    *(uint8_t*)0x7fff001fed96 = t709;
    *(uint8_t*)0x7fff001fed95 = t710;
    *(uint8_t*)0x7fff001fed94 = t711;
    *(uint8_t*)0x7fff001fed93 = t712;
    *(uint8_t*)0x7fff001fed92 = t713;
    *(uint8_t*)0x7fff001fed91 = t714;
    *(uint64_t*)0x7fff001fed90 = v8257;

    // 0x140532520: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t715;
    *(uint8_t*)0x7fff001fedd6 = t716;
    *(uint8_t*)0x7fff001fedd5 = t717;
    *(uint8_t*)0x7fff001fedd4 = t718;
    *(uint8_t*)0x7fff001fedd3 = t719;
    *(uint8_t*)0x7fff001fedd2 = t720;
    *(uint8_t*)0x7fff001fedd1 = t721;
    *(uint64_t*)0x7fff001fedd0 = v8293;

    // 0x14053252b: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t722;
    *(uint8_t*)0x7fff001fedde = t723;
    *(uint8_t*)0x7fff001feddd = t724;
    *(uint8_t*)0x7fff001feddc = t725;
    *(uint8_t*)0x7fff001feddb = t726;
    *(uint8_t*)0x7fff001fedda = t727;
    *(uint8_t*)0x7fff001fedd9 = t728;
    *(uint64_t*)0x7fff001fedd8 = v8318;

    // 0x140532546: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8356;

    // 0x140532576: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8419;

    // 0x14053258a: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t729;

    // 0x1405325b4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t730;
    *(uint8_t*)0x7fff001fedf6 = t731;
    *(uint8_t*)0x7fff001fedf5 = t732;
    *(uint8_t*)0x7fff001fedf4 = t733;
    *(uint8_t*)0x7fff001fedf3 = t734;
    *(uint8_t*)0x7fff001fedf2 = t735;
    *(uint8_t*)0x7fff001fedf1 = t736;
    *(uint64_t*)0x7fff001fedf0 = v8511;

    // 0x1405325c0: and ebx, eax
    *(bytes<0>*)<sym> = t737;

    // 0x1405325c2: and r10d, eax
    *(bytes<0>*)<sym> = t737;

    // 0x1405325d8: add r8d, ecx
    *(bytes<0>*)<sym> = t738;

    // 0x1405325dd: cmp r9d, ebx
    *(bytes<0>*)<sym> = t739;

    // 0x1405325e7: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405325ee: mov dword ptr [rbp - 0xc0], r9d
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint8_t*)0x7fff001fed70 = 0x0;
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1405325f5: add r8d, esi
    *(bytes<0>*)<sym> = t740;

    // 0x1405325fb: and ebx, eax
    *(bytes<0>*)<sym> = t741;

    // 0x140532603: and eax, r8d
    *(bytes<0>*)<sym> = t742;

    // 0x140532606: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = t743;
    *(uint8_t*)0x7fff001fed76 = t744;
    *(uint8_t*)0x7fff001fed75 = t745;
    *(uint8_t*)0x7fff001fed74 = t746;
    *(uint32_t*)0x7fff001fed74 = v8663;

    // 0x14053261a: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t747;
    *(uint8_t*)0x7fff001fed2e = t748;
    *(uint8_t*)0x7fff001fed2d = t749;
    *(uint8_t*)0x7fff001fed2c = t750;
    *(uint8_t*)0x7fff001fed2b = t751;
    *(uint8_t*)0x7fff001fed2a = t752;
    *(uint8_t*)0x7fff001fed29 = t753;
    *(uint64_t*)0x7fff001fed28 = v8694;

    // 0x140532624: cmp edi, ebx
    *(bytes<0>*)<sym> = t754;

    // 0x14053262a: add ecx, esi
    *(bytes<0>*)<sym> = t755;

    // 0x14053262e: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = t756;

    // 0x140532638: and edi, esi
    *(bytes<0>*)<sym> = t757;

    // 0x14053263a: or edi, r8d
    *(bytes<0>*)<sym> = t758;

    // 0x14053267b: cmp qword ptr [rbp - 0x38], r8
    *(bytes<0>*)<sym> = v8356;

    // 0x14053268e: cmp r11, r8
    *(bytes<0>*)<sym> = v8437;

    // 0x1405326aa: cmp dword ptr [rbp - 0xbc], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405326bb: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t759;
    *(uint8_t*)0x7fff001fee46 = t760;
    *(uint8_t*)0x7fff001fee45 = t761;
    *(uint8_t*)0x7fff001fee44 = t762;
    *(uint8_t*)0x7fff001fee43 = t763;
    *(uint8_t*)0x7fff001fee42 = t764;
    *(uint8_t*)0x7fff001fee41 = t765;
    *(uint64_t*)0x7fff001fee40 = v8936;

    // 0x1405326c6: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t766;
    *(uint8_t*)0x7fff001fee4e = t767;
    *(uint8_t*)0x7fff001fee4d = t768;
    *(uint8_t*)0x7fff001fee4c = t769;
    *(uint8_t*)0x7fff001fee4b = t770;
    *(uint8_t*)0x7fff001fee4a = t771;
    *(uint8_t*)0x7fff001fee49 = t772;
    *(uint64_t*)0x7fff001fee48 = v8949;

    // 0x1405326cf: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t773;
    *(uint8_t*)0x7fff001fee76 = t774;
    *(uint8_t*)0x7fff001fee75 = t775;
    *(uint8_t*)0x7fff001fee74 = t776;
    *(uint8_t*)0x7fff001fee73 = t777;
    *(uint8_t*)0x7fff001fee72 = t778;
    *(uint8_t*)0x7fff001fee71 = t779;
    *(uint64_t*)0x7fff001fee70 = v8962;

    // 0x1405326db: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t780;
    *(uint8_t*)0x7fff001fee8e = t781;
    *(uint8_t*)0x7fff001fee8d = t782;
    *(uint8_t*)0x7fff001fee8c = t783;
    *(uint8_t*)0x7fff001fee8b = t784;
    *(uint8_t*)0x7fff001fee8a = t785;
    *(uint8_t*)0x7fff001fee89 = t786;
    *(uint64_t*)0x7fff001fee88 = v8975;

    // 0x1405326e7: mov qword ptr [r12 + 0x50], r8
    *(uint8_t*)0x7fff001fee97 = t787;
    *(uint8_t*)0x7fff001fee96 = t788;
    *(uint8_t*)0x7fff001fee95 = t789;
    *(uint8_t*)0x7fff001fee94 = t790;
    *(uint8_t*)0x7fff001fee93 = t791;
    *(uint8_t*)0x7fff001fee92 = t792;
    *(uint8_t*)0x7fff001fee91 = t793;
    *(uint64_t*)0x7fff001fee90 = v8988;

    // 0x1405326f0: mov qword ptr [r12 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t794;
    *(uint8_t*)0x7fff001feece = t795;
    *(uint8_t*)0x7fff001feecd = t796;
    *(uint8_t*)0x7fff001feecc = t797;
    *(uint8_t*)0x7fff001feecb = t798;
    *(uint8_t*)0x7fff001feeca = t799;
    *(uint8_t*)0x7fff001feec9 = t800;
    *(uint64_t*)0x7fff001feec8 = v9001;

    // 0x1405326fc: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t801;
    *(uint8_t*)0x7fff001fef2e = t802;
    *(uint8_t*)0x7fff001fef2d = t803;
    *(uint8_t*)0x7fff001fef2c = t804;
    *(uint8_t*)0x7fff001fef2b = t805;
    *(uint8_t*)0x7fff001fef2a = t806;
    *(uint8_t*)0x7fff001fef29 = t807;
    *(uint64_t*)0x7fff001fef28 = v9014;

    // 0x140532715: test r13d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140532725: add r9d, dword ptr [rbp - 0x108]
    *(bytes<0>*)<sym> = t808;

    // 0x140532730: add eax, edi
    *(bytes<0>*)<sym> = t809;

    // 0x14053276d: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t810;
    *(uint8_t*)0x7fff001fef36 = t811;
    *(uint8_t*)0x7fff001fef35 = t812;
    *(uint8_t*)0x7fff001fef34 = t813;
    *(uint8_t*)0x7fff001fef33 = t814;
    *(uint8_t*)0x7fff001fef32 = t815;
    *(uint8_t*)0x7fff001fef31 = t816;
    *(uint64_t*)0x7fff001fef30 = v9172;

    // 0x1405327ac: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t817;
    *(uint8_t*)0x7fff001fef3e = t818;
    *(uint8_t*)0x7fff001fef3d = t819;
    *(uint8_t*)0x7fff001fef3c = t820;
    *(uint8_t*)0x7fff001fef3b = t821;
    *(uint8_t*)0x7fff001fef3a = t822;
    *(uint8_t*)0x7fff001fef39 = t823;
    *(uint64_t*)0x7fff001fef38 = v9250;

    // 0x140532804: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t824;
    *(uint8_t*)0x7fff001fef46 = t825;
    *(uint8_t*)0x7fff001fef45 = t826;
    *(uint8_t*)0x7fff001fef44 = t827;
    *(uint8_t*)0x7fff001fef43 = t828;
    *(uint8_t*)0x7fff001fef42 = t829;
    *(uint8_t*)0x7fff001fef41 = t830;
    *(uint64_t*)0x7fff001fef40 = v9344;

    // 0x140532825: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t831;
    *(uint8_t*)0x7fff001fef66 = t832;
    *(uint8_t*)0x7fff001fef65 = t833;
    *(uint8_t*)0x7fff001fef64 = t834;
    *(uint8_t*)0x7fff001fef63 = t835;
    *(uint8_t*)0x7fff001fef62 = t836;
    *(uint8_t*)0x7fff001fef61 = t837;
    *(uint64_t*)0x7fff001fef60 = v9379;

    // 0x14053286d: mov qword ptr [r12 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t838;
    *(uint8_t*)0x7fff001fef96 = t839;
    *(uint8_t*)0x7fff001fef95 = t840;
    *(uint8_t*)0x7fff001fef94 = t841;
    *(uint8_t*)0x7fff001fef93 = t842;
    *(uint8_t*)0x7fff001fef92 = t843;
    *(uint8_t*)0x7fff001fef91 = t844;
    *(uint64_t*)0x7fff001fef90 = v9461;

    // 0x1405328cc: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t845;
    *(uint8_t*)0x7fff001fef9e = t846;
    *(uint8_t*)0x7fff001fef9d = t847;
    *(uint8_t*)0x7fff001fef9c = t848;
    *(uint8_t*)0x7fff001fef9b = t849;
    *(uint8_t*)0x7fff001fef9a = t850;
    *(uint8_t*)0x7fff001fef99 = t851;
    *(uint64_t*)0x7fff001fef98 = v9569;

    // 0x140532917: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t852;
    *(uint8_t*)0x7fff001fefb6 = t853;
    *(uint8_t*)0x7fff001fefb5 = t854;
    *(uint8_t*)0x7fff001fefb4 = t855;
    *(uint8_t*)0x7fff001fefb3 = t856;
    *(uint8_t*)0x7fff001fefb2 = t857;
    *(uint8_t*)0x7fff001fefb1 = t858;
    *(uint64_t*)0x7fff001fefb0 = v9666;

    // 0x1405329a6: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t859;
    *(uint8_t*)0x7fff001fefde = t860;
    *(uint8_t*)0x7fff001fefdd = t861;
    *(uint8_t*)0x7fff001fefdc = t862;
    *(uint8_t*)0x7fff001fefdb = t863;
    *(uint8_t*)0x7fff001fefda = t864;
    *(uint8_t*)0x7fff001fefd9 = t865;
    *(uint64_t*)0x7fff001fefd8 = v9835;

    // 0x1405329c8: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v9865;

    // 0x1405329eb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9896;

    // 0x140429c2c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x9c;
    *(uint64_t*)0x7fff001fee38 = 0x140429c31;

    // 0x140429c39: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x9c;
    *(uint64_t*)0x7fff001feff8 = 0x140429c3d;

    // 0x14000f5d0: push r14
    *(uint8_t*)0x7fff001feff7 = t866;
    *(uint8_t*)0x7fff001feff6 = t867;
    *(uint8_t*)0x7fff001feff5 = t868;
    *(uint8_t*)0x7fff001feff4 = t869;
    *(uint8_t*)0x7fff001feff3 = t870;
    *(uint8_t*)0x7fff001feff2 = t871;
    *(uint8_t*)0x7fff001feff1 = t872;
    *(uint64_t*)0x7fff001feff0 = v10085;

    // 0x14000f5d2: push rsi
    *(uint8_t*)0x7fff001fefef = t873;
    *(uint8_t*)0x7fff001fefee = t874;
    *(uint8_t*)0x7fff001fefed = t875;
    *(uint8_t*)0x7fff001fefec = t876;
    *(uint8_t*)0x7fff001fefeb = t877;
    *(uint8_t*)0x7fff001fefea = t878;
    *(uint8_t*)0x7fff001fefe9 = t879;
    *(uint64_t*)0x7fff001fefe8 = v10093;

    // 0x14000f5d3: push rdi
    *(uint8_t*)0x7fff001fefe7 = t880;
    *(uint8_t*)0x7fff001fefe6 = t881;
    *(uint8_t*)0x7fff001fefe5 = t882;
    *(uint8_t*)0x7fff001fefe4 = t883;
    *(uint8_t*)0x7fff001fefe3 = t884;
    *(uint8_t*)0x7fff001fefe2 = t885;
    *(uint8_t*)0x7fff001fefe1 = t886;
    *(uint64_t*)0x7fff001fefe0 = v10125;

    // 0x14000f5d4: push rbx
    *(uint8_t*)0x7fff001fefdf = t887;
    *(uint8_t*)0x7fff001fefde = t888;
    *(uint8_t*)0x7fff001fefdd = t889;
    *(uint8_t*)0x7fff001fefdc = t890;
    *(uint8_t*)0x7fff001fefdb = t891;
    *(uint8_t*)0x7fff001fefda = t892;
    *(uint8_t*)0x7fff001fefd9 = t893;
    *(uint64_t*)0x7fff001fefd8 = v10123;

    // 0x14000f612: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001ff02f = t894;
    *(uint8_t*)0x7fff001ff02e = t895;
    *(uint8_t*)0x7fff001ff02d = t896;
    *(uint8_t*)0x7fff001ff02c = t897;
    *(uint8_t*)0x7fff001ff02b = t898;
    *(uint8_t*)0x7fff001ff02a = t899;
    *(uint8_t*)0x7fff001ff029 = t900;
    *(uint64_t*)0x7fff001ff028 = v10129;

    // 0x14000f64d: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xf6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000f64f;

    // 0x248e85227ebf78e8: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t901;
    *(uint8_t*)0x248e85227ebf78e8 = t901;

    // 0x248e85227ebf78ea: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t902;
    *(uint8_t*)0x248e85227ebf78e8 = t902;

    // 0x248e85227ebf78ec: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t903;
    *(uint8_t*)0x248e85227ebf78e8 = t903;

    // 0x248e85227ebf78ee: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t904;
    *(uint8_t*)0x248e85227ebf78e8 = t904;

    // 0x248e85227ebf78f0: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t905;
    *(uint8_t*)0x248e85227ebf78e8 = t905;

    // 0x248e85227ebf78f2: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t906;
    *(uint8_t*)0x248e85227ebf78e8 = t906;

    // 0x248e85227ebf78f4: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t907;
    *(uint8_t*)0x248e85227ebf78e8 = t907;

    // 0x248e85227ebf78f6: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t908;
    *(uint8_t*)0x248e85227ebf78e8 = t908;

    // 0x248e85227ebf78f8: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t909;
    *(uint8_t*)0x248e85227ebf78e8 = t909;

    // 0x248e85227ebf78fa: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t910;
    *(uint8_t*)0x248e85227ebf78e8 = t910;

    // 0x248e85227ebf78fc: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t911;
    *(uint8_t*)0x248e85227ebf78e8 = t911;

    // 0x248e85227ebf78fe: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t912;
    *(uint8_t*)0x248e85227ebf78e8 = t912;

    // 0x248e85227ebf7900: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t913;
    *(uint8_t*)0x248e85227ebf78e8 = t913;

    // 0x248e85227ebf7902: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t914;
    *(uint8_t*)0x248e85227ebf78e8 = t914;

    // 0x248e85227ebf7904: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t915;
    *(uint8_t*)0x248e85227ebf78e8 = t915;

    // 0x248e85227ebf7906: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t916;
    *(uint8_t*)0x248e85227ebf78e8 = t916;

    // 0x248e85227ebf7908: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t917;
    *(uint8_t*)0x248e85227ebf78e8 = t917;

    // 0x248e85227ebf790a: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t918;
    *(uint8_t*)0x248e85227ebf78e8 = t918;

    // 0x248e85227ebf790c: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t919;
    *(uint8_t*)0x248e85227ebf78e8 = t919;

    // 0x248e85227ebf790e: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t920;
    *(uint8_t*)0x248e85227ebf78e8 = t920;

    // 0x248e85227ebf7910: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t921;
    *(uint8_t*)0x248e85227ebf78e8 = t921;

    // 0x248e85227ebf7912: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t922;
    *(uint8_t*)0x248e85227ebf78e8 = t922;

    // 0x248e85227ebf7914: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t923;
    *(uint8_t*)0x248e85227ebf78e8 = t923;

    // 0x248e85227ebf7916: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t924;
    *(uint8_t*)0x248e85227ebf78e8 = t924;

    // 0x248e85227ebf7918: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t925;
    *(uint8_t*)0x248e85227ebf78e8 = t925;

    // 0x248e85227ebf791a: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t926;
    *(uint8_t*)0x248e85227ebf78e8 = t926;

    // 0x248e85227ebf791c: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t927;
    *(uint8_t*)0x248e85227ebf78e8 = t927;

    // 0x248e85227ebf791e: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t928;
    *(uint8_t*)0x248e85227ebf78e8 = t928;

    // 0x248e85227ebf7920: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t929;
    *(uint8_t*)0x248e85227ebf78e8 = t929;

    // 0x248e85227ebf7922: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t930;
    *(uint8_t*)0x248e85227ebf78e8 = t930;

    // 0x248e85227ebf7924: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t931;
    *(uint8_t*)0x248e85227ebf78e8 = t931;

    // 0x248e85227ebf7926: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t932;
    *(uint8_t*)0x248e85227ebf78e8 = t932;

    // 0x248e85227ebf7928: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t933;
    *(uint8_t*)0x248e85227ebf78e8 = t933;

    // 0x248e85227ebf792a: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t934;
    *(uint8_t*)0x248e85227ebf78e8 = t934;

    // 0x248e85227ebf792c: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t935;
    *(uint8_t*)0x248e85227ebf78e8 = t935;

    // 0x248e85227ebf792e: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t936;
    *(uint8_t*)0x248e85227ebf78e8 = t936;

    // 0x248e85227ebf7930: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t937;
    *(uint8_t*)0x248e85227ebf78e8 = t937;

    // 0x248e85227ebf7932: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t938;
    *(uint8_t*)0x248e85227ebf78e8 = t938;

    // 0x248e85227ebf7934: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t939;
    *(uint8_t*)0x248e85227ebf78e8 = t939;

    // 0x248e85227ebf7936: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t940;
    *(uint8_t*)0x248e85227ebf78e8 = t940;

    // 0x248e85227ebf7938: add byte ptr [rax], al
    *(uint8_t*)0x248e85227ebf78e8 = t941;
    *(uint8_t*)0x248e85227ebf78e8 = t941;
```
