# Devirtualized pseudocode — chain driver_1403cd94b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cd94b` |
| seed | `0x8322469f33f4f28d` |
| insns_emulated | `3694` |
| expected_insns | `1206` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x923ace792ecdcaeb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1125 |
| raw mem_writes | 6165 |
| stmts after lifting | 2522 |
| constant-only writes before fold | 1420 |
| constant-only writes after fold  | 1420 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 759 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.76 |

## Final register state (meta.final_regs)

```
   rax = 0x923ace792ecdb7f7
   rcx = 0x600000000400
   rdx = 0x80000000
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x923ace792ecdcaed
```

## CSE common sub-expressions

```
    t1 = (v3111 + v3177)
    t2 = (v5535 ^ v5531)
    t3 = (v5537 * v5531)
    t4 = (v5548 >> 0x3c)
    t5 = (v5557 >> 0x20)
    t6 = (v5559 >> (zext<64>(extract<7:0>(v5550)) & 0x3f))
    t7 = (v5575 ^ v5573)
    t8 = (v5579 * v5573)
    t9 = (v5590 >> 0x3c)
   t10 = (v5599 >> 0x20)
   t11 = (v5601 >> (zext<64>(extract<7:0>(v5592)) & 0x3f))
   t12 = (v5566 ^ v5544)
   t13 = (v5615 * v5531)
   t14 = (v5608 ^ v5586)
   t15 = (v5626 * v5573)
   t16 = (v5633 ^ v5622)
   t17 = (v5644 + v5637)
   t18 = (v5656 ^ v5654)
   t19 = (v5658 * v5654)
   t20 = (v5669 >> 0x3c)
   t21 = (v5678 >> 0x20)
   t22 = (v5680 >> (zext<64>(extract<7:0>(v5671)) & 0x3f))
   t23 = (v5687 ^ v5665)
   t24 = (v5694 * v5654)
   t25 = (v5701 ^ v5622)
   t26 = (v5712 ^ v5705)
   t27 = (v5723 ^ v5721)
   t28 = (v5725 * v5721)
   t29 = (v5736 >> 0x3c)
   t30 = (v5745 >> 0x20)
   t31 = (v5747 >> (zext<64>(extract<7:0>(v5738)) & 0x3f))
   t32 = (v5754 ^ v5732)
   t33 = (v5761 * v5721)
   t34 = (v5768 ^ v5622)
   t35 = (v5779 ^ v5772)
   t36 = (v5781 | v5714)
   t37 = concat(0x0, ((v5800 == 1) ? 0x1 : 0x0))
   t38 = (v5806 ^ v5804)
   t39 = (v5808 * v5804)
   t40 = (v5819 >> 0x3c)
   t41 = (v5828 >> 0x20)
   t42 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
   t43 = (v5837 ^ v5815)
   t44 = (v5844 * v5804)
   t45 = (v5851 ^ v5622)
   t46 = concat(0x0, ((v5870 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5876)
   t48 = (v5646 * v5884)
   t49 = (v6110 - v6082)
   t50 = (v6287 - v6294)
   t51 = (v6314 ^ v6310)
   t52 = (v6316 * v6310)
   t53 = (v6327 >> 0x3c)
   t54 = (v6336 >> 0x20)
   t55 = (v6338 >> (zext<64>(extract<7:0>(v6329)) & 0x3f))
   t56 = (v6352 + v6302)
   t57 = (v6345 ^ v6323)
   t58 = (v6362 * v6310)
   t59 = (v6375 ^ v6373)
   t60 = (v6377 * v6373)
   t61 = (v6388 >> 0x3c)
   t62 = (v6397 >> 0x20)
   t63 = (v6399 >> (zext<64>(extract<7:0>(v6390)) & 0x3f))
   t64 = (v6406 ^ v6384)
   t65 = (v6413 * v6373)
   t66 = (v6369 ^ v6420)
   t67 = (v6435 ^ v6428)
   t68 = concat(0x0, ((v6449 == 1) ? 0x1 : 0x0))
   t69 = (v6466 ^ v6464)
   t70 = (v6470 * v6464)
   t71 = (v6481 >> 0x3c)
   t72 = (v6490 >> 0x20)
   t73 = (v6492 >> (zext<64>(extract<7:0>(v6483)) & 0x3f))
   t74 = (v6499 ^ v6477)
   t75 = (v6506 * v6464)
   t76 = (v6513 ^ v6420)
   t77 = (v6524 ^ v6517)
   t78 = (v6526 | v6444)
   t79 = (v6546 ^ v6544)
   t80 = (v6548 * v6544)
   t81 = (v6559 >> 0x3c)
   t82 = (v6568 >> 0x20)
   t83 = (v6570 >> (zext<64>(extract<7:0>(v6561)) & 0x3f))
   t84 = (v6577 ^ v6555)
   t85 = (v6584 * v6544)
   t86 = (v6591 ^ v6420)
   t87 = (v6602 ^ v6595)
   t88 = concat(0x0, ((v6616 == 1) ? 0x1 : 0x0))
   t89 = (v6611 | v6537)
   t90 = concat(0x0, ((v6632 == 0) ? 0x1 : 0x0))
   t91 = (v6746 - v6638)
   t92 = (v6739 - v6638)
   t93 = (v6778 ^ v6776)
   t94 = (v6780 * v6776)
   t95 = (v6791 >> 0x3c)
   t96 = (v6800 >> 0x20)
   t97 = (v6802 >> (zext<64>(extract<7:0>(v6793)) & 0x3f))
   t98 = (v6816 + v6768)
   t99 = (v6809 ^ v6787)
  t100 = (v6826 * v6776)
  t101 = (v6839 ^ v6837)
  t102 = (v6841 * v6837)
  t103 = (v6852 >> 0x3c)
  t104 = (v6861 >> 0x20)
  t105 = (v6863 >> (zext<64>(extract<7:0>(v6854)) & 0x3f))
  t106 = (v6870 ^ v6848)
  t107 = (v6877 * v6837)
  t108 = (v6913 - v6905)
  t109 = (v6884 ^ v6833)
  t110 = concat(0x0, ((v6962 == 1) ? 0x1 : 0x0))
  t111 = (v6975 ^ v6973)
  t112 = (v6977 * v6973)
  t113 = (v6988 >> 0x3c)
  t114 = (v6997 >> 0x20)
  t115 = (v6999 >> (zext<64>(extract<7:0>(v6990)) & 0x3f))
  t116 = (v7006 ^ v6984)
  t117 = (v7013 * v6973)
  t118 = (v7020 ^ v6833)
  t119 = concat(0xbb991c6d93a8bb, ((v7039 == 1) ? 0x1 : 0x0))
  t120 = (v7049 ^ v7047)
  t121 = (v7051 * v7047)
  t122 = (v7062 >> 0x3c)
  t123 = (v7071 >> 0x20)
  t124 = (v7073 >> (zext<64>(extract<7:0>(v7064)) & 0x3f))
  t125 = (v7080 ^ v7058)
  t126 = (v7087 * v7047)
  t127 = zext<?>(v7098)
  t128 = concat(extract<63:8>(v7099), (((v6962 == 1) ? 0x1 : 0x0) & ((v7039 == 1) ? 0x1 : 0x0)))
  t129 = concat(extract<63:8>(v7099), 0x0)
  t130 = (v7094 ^ v6833)
  t131 = concat(0x0, ((v7137 == 1) ? 0x1 : 0x0))
  t132 = (v7150 ^ v7148)
  t133 = (v7152 * v7148)
  t134 = (v7163 >> 0x3c)
  t135 = (v7172 >> 0x20)
  t136 = (v7174 >> (zext<64>(extract<7:0>(v7165)) & 0x3f))
  t137 = (v7181 ^ v7159)
  t138 = (v7205 * v7148)
  t139 = (v7212 ^ v6833)
  t140 = (v7234 - v6638)
  t141 = (v7268 + v7260)
  t142 = (v6905 + v2792)
  t143 = (v7294 + v7286)
  t144 = (v7347 * v7349)
  t145 = (v7349 - v7355)
  t146 = (v7365 * v7357)
  t147 = (v7355 + v7367)
  t148 = (v7351 - v7371)
  t149 = (v7357 - v7396)
  t150 = zext<?>(v7414)
  t151 = zext<?>(v7417)
  t152 = zext<?>(v7425)
  t153 = zext<?>(v7434)
  t154 = zext<?>(v7439)
  t155 = (v7448 >> 0x1d)
  t156 = zext<?>(v7466)
  t157 = zext<?>(v7509)
  t158 = zext<?>(v7517)
  t159 = (v7525 >> 0x1e)
  t160 = zext<?>(v7543)
  t161 = concat(0x0, (((~(v7562) & ~(v7566)) == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v7587)
  t164 = zext<?>(v7598)
  t165 = zext<?>(v7606)
  t166 = zext<?>(v7615)
  t167 = zext<?>(v7626)
  t168 = (v7616 << 0x1e)
  t169 = (v7634 | v7518)
  t170 = (v7412 >> 0x3b)
  t171 = (v7657 >> 0x3c)
  t172 = concat(0x180, (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v7697)
  t174 = concat(extract<63:8>(v7698), ((v7711 == 1) ? 0x1 : 0x0))
  t175 = concat(0x0, ((((~(v7562) & ~(v7566)) == 1) ? 0x1 : 0x0) & ((v7711 == 1) ? 0x1 : 0x0)))
  t176 = concat(0x0, (((((~(v7562) & ~(v7566)) == 1) ? 0x1 : 0x0) & ((v7711 == 1) ? 0x1 : 0x0)) | (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0)))
  t177 = concat(0x180, (((~(v7731) & ~(v7735)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v7739)
  t179 = zext<?>(v7748)
  t180 = concat(extract<63:8>(v7599), ((v7762 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, ((((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0) & ((v7762 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, (((((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0) & ((v7762 == 1) ? 0x1 : 0x0)) | (((~(v7731) & ~(v7735)) == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, extract<7:0>(v7673))
  t184 = concat(0x0, (extract<7:0>(v7673) + (((((~(v7562) & ~(v7566)) == 1) ? 0x1 : 0x0) & ((v7711 == 1) ? 0x1 : 0x0)) | (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))))
  t185 = concat(0x0, ((extract<7:0>(v7673) + (((((~(v7562) & ~(v7566)) == 1) ? 0x1 : 0x0) & ((v7711 == 1) ? 0x1 : 0x0)) | (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))) - (((((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0) & ((v7762 == 1) ? 0x1 : 0x0)) | (((~(v7731) & ~(v7735)) == 1) ? 0x1 : 0x0))))
  t186 = (v7812 & v7641)
  t187 = zext<?>(v7822)
  t188 = (v7823 << 0x3c)
  t189 = (v7814 - v7832)
  t190 = (v7842 + v7825)
  t191 = (v7860 - v7832)
  t192 = (v7989 - v7858)
  t193 = (v7999 - v7858)
  t194 = (v7991 * v8037)
  t195 = (v8009 + v8044)
  t196 = (v8001 - v8044)
  t197 = (v8087 * v8089)
  t198 = (v8089 - v8095)
  t199 = (v8097 + v8105)
  t200 = (v8115 * v8107)
  t201 = (v8091 - v8117)
  t202 = (v8121 - v8095)
  t203 = (v8129 + v8105)
  t204 = (v8158 - v8117)
  t205 = (v8180 - v8117)
  t206 = (v8255 * v8037)
  t207 = (v8253 + v8263)
  t208 = (v8275 - v8263)
  t209 = (v8319 - v8312)
  t210 = (v8329 + v8321)
  t211 = zext<?>(v8371)
  t212 = concat(0xeee45adb198a06, ((v6531 == 1) ? 0x1 : 0x0))
  t213 = concat(extract<63:8>(v8372), (((v6449 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0)))
  t214 = zext<?>(v8384)
  t215 = zext<?>(v8387)
  t216 = zext<?>(v8390)
  t217 = zext<?>(v8398)
  t218 = zext<?>(v8408)
  t219 = (v8331 * v8416)
  t220 = (v8341 + v8423)
  t221 = (v8446 - v8448)
  t222 = (v8450 * v8416)
  t223 = (v8458 + v8448)
  t224 = (v7981 - v8481)
  t225 = zext<?>(v8554)
  t226 = concat(extract<63:8>(v8555), (((v7137 == 1) ? 0x1 : 0x0) & ((v7039 == 1) ? 0x1 : 0x0)))
  t227 = concat(extract<63:8>(v8555), 0x0)
  t228 = zext<?>(v8575)
  t229 = concat(extract<63:8>(v8388), (((v6616 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0)))
  t230 = zext<?>(v8611)
  t231 = zext<?>(v8614)
  t232 = zext<?>(v8622)
  t233 = zext<?>(v8630)
  t234 = (v8645 * v8538)
  t235 = extract<127:64>((zext<?>(v8645) * 0x9a0a79b79a75d666))
  t236 = (v8647 + v3561)
  t237 = ((v8656 + v3580) + zext<?>(v8665))
  t238 = (v8026 * v3196)
  t239 = (v8714 - v8701)
  t240 = (v8701 + v3157)
  t241 = (v8707 - v8724)
  t242 = (v8756 + v8746)
  t243 = (v8778 + v8770)
  t244 = (v8807 + v7216)
  t245 = (v8882 * v8884)
  t246 = (v8890 * v8884)
  t247 = (v8896 + v8892)
  t248 = (v8918 + v8910)
  t249 = (v8940 + v8932)
  t250 = (v8962 + v8954)
  t251 = (v8984 + v8976)
  t252 = (v9006 + v8998)
  t253 = (v8886 + v2994)
  t254 = (v9076 + v9068)
  t255 = (v9078 + v7328)
  t256 = zext<?>(v9176)
  t257 = extract<63:56>(v2048)
  t258 = extract<55:48>(v2048)
  t259 = extract<47:40>(v2048)
  t260 = extract<39:32>(v2048)
  t261 = extract<31:24>(v2048)
  t262 = extract<23:16>(v2048)
  t263 = extract<15:8>(v2048)
  t264 = extract<63:56>(v2050)
  t265 = extract<55:48>(v2050)
  t266 = extract<47:40>(v2050)
  t267 = extract<39:32>(v2050)
  t268 = extract<31:24>(v2050)
  t269 = extract<23:16>(v2050)
  t270 = extract<15:8>(v2050)
  t271 = extract<63:56>(v2054)
  t272 = extract<55:48>(v2054)
  t273 = extract<47:40>(v2054)
  t274 = extract<39:32>(v2054)
  t275 = extract<31:24>(v2054)
  t276 = extract<23:16>(v2054)
  t277 = extract<15:8>(v2054)
  t278 = extract<63:56>(v2058)
  t279 = extract<55:48>(v2058)
  t280 = extract<47:40>(v2058)
  t281 = extract<39:32>(v2058)
  t282 = extract<31:24>(v2058)
  t283 = extract<23:16>(v2058)
  t284 = extract<15:8>(v2058)
  t285 = extract<63:56>(v2056)
  t286 = extract<55:48>(v2056)
  t287 = extract<47:40>(v2056)
  t288 = extract<39:32>(v2056)
  t289 = extract<31:24>(v2056)
  t290 = extract<23:16>(v2056)
  t291 = extract<15:8>(v2056)
  t292 = extract<63:56>(v2051)
  t293 = extract<55:48>(v2051)
  t294 = extract<47:40>(v2051)
  t295 = extract<39:32>(v2051)
  t296 = extract<31:24>(v2051)
  t297 = extract<23:16>(v2051)
  t298 = extract<15:8>(v2051)
  t299 = extract<63:56>(v2053)
  t300 = extract<55:48>(v2053)
  t301 = extract<47:40>(v2053)
  t302 = extract<39:32>(v2053)
  t303 = extract<31:24>(v2053)
  t304 = extract<23:16>(v2053)
  t305 = extract<15:8>(v2053)
  t306 = extract<63:56>(v2055)
  t307 = extract<55:48>(v2055)
  t308 = extract<47:40>(v2055)
  t309 = extract<39:32>(v2055)
  t310 = extract<31:24>(v2055)
  t311 = extract<23:16>(v2055)
  t312 = extract<15:8>(v2055)
  t313 = extract<63:56>(v2057)
  t314 = extract<55:48>(v2057)
  t315 = extract<47:40>(v2057)
  t316 = extract<39:32>(v2057)
  t317 = extract<31:24>(v2057)
  t318 = extract<23:16>(v2057)
  t319 = extract<15:8>(v2057)
  t320 = extract<63:56>(v2403)
  t321 = extract<55:48>(v2403)
  t322 = extract<47:40>(v2403)
  t323 = extract<39:32>(v2403)
  t324 = extract<31:24>(v2403)
  t325 = extract<23:16>(v2403)
  t326 = extract<15:8>(v2403)
  t327 = extract<63:56>(v2059)
  t328 = extract<55:48>(v2059)
  t329 = extract<47:40>(v2059)
  t330 = extract<39:32>(v2059)
  t331 = extract<31:24>(v2059)
  t332 = extract<23:16>(v2059)
  t333 = extract<15:8>(v2059)
  t334 = extract<63:56>(v2049)
  t335 = extract<55:48>(v2049)
  t336 = extract<47:40>(v2049)
  t337 = extract<39:32>(v2049)
  t338 = extract<31:24>(v2049)
  t339 = extract<23:16>(v2049)
  t340 = extract<15:8>(v2049)
  t341 = extract<63:56>(v2805)
  t342 = extract<55:48>(v2805)
  t343 = extract<47:40>(v2805)
  t344 = extract<39:32>(v2805)
  t345 = extract<31:24>(v2805)
  t346 = extract<23:16>(v2805)
  t347 = extract<15:8>(v2805)
  t348 = extract<63:56>(v2818)
  t349 = extract<55:48>(v2818)
  t350 = extract<47:40>(v2818)
  t351 = extract<39:32>(v2818)
  t352 = extract<31:24>(v2818)
  t353 = extract<23:16>(v2818)
  t354 = extract<15:8>(v2818)
  t355 = extract<63:56>(v2968)
  t356 = extract<55:48>(v2968)
  t357 = extract<47:40>(v2968)
  t358 = extract<39:32>(v2968)
  t359 = extract<31:24>(v2968)
  t360 = extract<23:16>(v2968)
  t361 = extract<15:8>(v2968)
  t362 = extract<63:56>(v2981)
  t363 = extract<55:48>(v2981)
  t364 = extract<47:40>(v2981)
  t365 = extract<39:32>(v2981)
  t366 = extract<31:24>(v2981)
  t367 = extract<23:16>(v2981)
  t368 = extract<15:8>(v2981)
  t369 = extract<63:56>(v3007)
  t370 = extract<55:48>(v3007)
  t371 = extract<47:40>(v3007)
  t372 = extract<39:32>(v3007)
  t373 = extract<31:24>(v3007)
  t374 = extract<23:16>(v3007)
  t375 = extract<15:8>(v3007)
  t376 = extract<63:56>(v3033)
  t377 = extract<55:48>(v3033)
  t378 = extract<47:40>(v3033)
  t379 = extract<39:32>(v3033)
  t380 = extract<31:24>(v3033)
  t381 = extract<23:16>(v3033)
  t382 = extract<15:8>(v3033)
  t383 = extract<63:56>(v3046)
  t384 = extract<55:48>(v3046)
  t385 = extract<47:40>(v3046)
  t386 = extract<39:32>(v3046)
  t387 = extract<31:24>(v3046)
  t388 = extract<23:16>(v3046)
  t389 = extract<15:8>(v3046)
  t390 = extract<63:56>(v3059)
  t391 = extract<55:48>(v3059)
  t392 = extract<47:40>(v3059)
  t393 = extract<39:32>(v3059)
  t394 = extract<31:24>(v3059)
  t395 = extract<23:16>(v3059)
  t396 = extract<15:8>(v3059)
  t397 = extract<63:56>(v3072)
  t398 = extract<55:48>(v3072)
  t399 = extract<47:40>(v3072)
  t400 = extract<39:32>(v3072)
  t401 = extract<31:24>(v3072)
  t402 = extract<23:16>(v3072)
  t403 = extract<15:8>(v3072)
  t404 = extract<63:56>(v3196)
  t405 = extract<55:48>(v3196)
  t406 = extract<47:40>(v3196)
  t407 = extract<39:32>(v3196)
  t408 = extract<31:24>(v3196)
  t409 = extract<23:16>(v3196)
  t410 = extract<15:8>(v3196)
  t411 = (v5855 - v5862)
  t412 = (extract<31:0>(v5874) & extract<31:0>(v5802))
  t413 = extract<63:56>(v5877)
  t414 = extract<55:48>(v5877)
  t415 = extract<47:40>(v5877)
  t416 = extract<39:32>(v5877)
  t417 = extract<31:24>(v5876)
  t418 = extract<23:16>(v5876)
  t419 = extract<15:8>(v5876)
  t420 = ((v6531 == 1) ? 0x1 : 0x0)
  t421 = ((v6616 == 1) ? 0x1 : 0x0)
  t422 = extract<31:0>(v6618)
  t423 = (v6940 - v6947)
  t424 = extract<31:0>(v6964)
  t425 = (v7024 - v7031)
  t426 = ((v7039 == 1) ? 0x1 : 0x0)
  t427 = (v7115 - v7122)
  t428 = ((v7137 == 1) ? 0x1 : 0x0)
  t429 = extract<31:0>(v7139)
  t430 = extract<63:56>(v7216)
  t431 = extract<55:48>(v7216)
  t432 = extract<47:40>(v7216)
  t433 = extract<39:32>(v7216)
  t434 = extract<31:24>(v7216)
  t435 = extract<23:16>(v7216)
  t436 = extract<15:8>(v7216)
  t437 = extract<63:56>(v7328)
  t438 = extract<55:48>(v7328)
  t439 = extract<47:40>(v7328)
  t440 = extract<39:32>(v7328)
  t441 = extract<31:24>(v7328)
  t442 = extract<23:16>(v7328)
  t443 = extract<15:8>(v7328)
  t444 = extract<63:56>(v7371)
  t445 = extract<55:48>(v7371)
  t446 = extract<47:40>(v7371)
  t447 = extract<39:32>(v7371)
  t448 = extract<31:24>(v7371)
  t449 = extract<23:16>(v7371)
  t450 = extract<15:8>(v7371)
  t451 = extract<31:0>(v7412)
  t452 = (v7414 & 0x400)
  t453 = (v7417 + v7417)
  t454 = extract<31:0>((v7412 + v7355))
  t455 = (v7434 - v7425)
  t456 = (0x30000 & extract<31:0>(v7450))
  t457 = (v7434 & 0x3fffffff)
  t458 = (v7439 & 0x3fffffff)
  t459 = extract<31:0>((v7527 + v7536))
  t460 = (0x400 - v7509)
  t461 = (v7517 - v7509)
  t462 = (v7543 + extract<31:0>(v7568))
  t463 = (v7587 & 0x3fffffff)
  t464 = (v7587 - v7466)
  t465 = (v7606 - extract<31:0>(v7585))
  t466 = (v7615 & 0x3fffffff)
  t467 = (0x18000 - v7598)
  t468 = (extract<31:0>(v7527) + extract<31:0>(v7568))
  t469 = (v7697 & 0x3fffffff)
  t470 = (v7626 - v7598)
  t471 = (v7466 + extract<31:0>(v7585))
  t472 = -(v7739)
  t473 = (v7748 & 0x3fffffff)
  t474 = ((extract<7:0>(v7673) + (((((~(v7562) & ~(v7566)) == 1) ? 0x1 : 0x0) & ((v7711 == 1) ? 0x1 : 0x0)) | (((~(v7689) & ~(v7693)) == 1) ? 0x1 : 0x0))) - (((((~(v7579) & ~(v7583)) == 1) ? 0x1 : 0x0) & ((v7762 == 1) ? 0x1 : 0x0)) | (((~(v7731) & ~(v7735)) == 1) ? 0x1 : 0x0)))
  t475 = zext<?>(v7821)
  t476 = extract<63:56>(v7955)
  t477 = extract<55:48>(v7955)
  t478 = extract<47:40>(v7955)
  t479 = extract<39:32>(v7955)
  t480 = extract<31:24>(v7955)
  t481 = extract<23:16>(v7955)
  t482 = extract<15:8>(v7955)
  t483 = extract<63:56>(v7945)
  t484 = extract<55:48>(v7945)
  t485 = extract<47:40>(v7945)
  t486 = extract<39:32>(v7945)
  t487 = extract<31:24>(v7945)
  t488 = extract<23:16>(v7945)
  t489 = extract<15:8>(v7945)
  t490 = extract<63:56>(v8068)
  t491 = extract<55:48>(v8068)
  t492 = extract<47:40>(v8068)
  t493 = extract<39:32>(v8068)
  t494 = extract<31:24>(v8068)
  t495 = extract<23:16>(v8068)
  t496 = extract<15:8>(v8068)
  t497 = extract<63:56>(v8232)
  t498 = extract<55:48>(v8232)
  t499 = extract<47:40>(v8232)
  t500 = extract<39:32>(v8232)
  t501 = extract<31:24>(v8232)
  t502 = extract<23:16>(v8232)
  t503 = extract<15:8>(v8232)
  t504 = extract<63:56>(v8289)
  t505 = extract<55:48>(v8289)
  t506 = extract<47:40>(v8289)
  t507 = extract<39:32>(v8289)
  t508 = extract<31:24>(v8289)
  t509 = extract<23:16>(v8289)
  t510 = extract<15:8>(v8289)
  t511 = extract<31:0>(v8369)
  t512 = (((v6449 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0))
  t513 = zext<?>(v8383)
  t514 = (v8384 & v8387)
  t515 = (v8390 | 0x1)
  t516 = (v8398 & 0x1)
  t517 = extract<63:56>(v8427)
  t518 = extract<55:48>(v8427)
  t519 = extract<47:40>(v8427)
  t520 = extract<39:32>(v8427)
  t521 = extract<31:24>(v8427)
  t522 = extract<23:16>(v8427)
  t523 = extract<15:8>(v8427)
  t524 = extract<63:56>(v8462)
  t525 = extract<55:48>(v8462)
  t526 = extract<47:40>(v8462)
  t527 = extract<39:32>(v8462)
  t528 = extract<31:24>(v8462)
  t529 = extract<23:16>(v8462)
  t530 = extract<15:8>(v8462)
  t531 = extract<63:56>(v8495)
  t532 = extract<55:48>(v8495)
  t533 = extract<47:40>(v8495)
  t534 = extract<39:32>(v8495)
  t535 = extract<31:24>(v8495)
  t536 = extract<23:16>(v8495)
  t537 = extract<15:8>(v8495)
  t538 = (((v6616 == 1) ? 0x1 : 0x0) & ((v6531 == 1) ? 0x1 : 0x0))
  t539 = zext<?>(v8610)
  t540 = (extract<31:0>(v8369) & v8611)
  t541 = (v8614 | 0x1)
  t542 = (v8622 & 0x1)
  t543 = extract<63:56>(v8671)
  t544 = extract<55:48>(v8671)
  t545 = extract<47:40>(v8671)
  t546 = extract<39:32>(v8671)
  t547 = extract<31:24>(v8671)
  t548 = extract<23:16>(v8671)
  t549 = extract<15:8>(v8671)
  t550 = extract<63:56>(v8663)
  t551 = extract<55:48>(v8663)
  t552 = extract<47:40>(v8663)
  t553 = extract<39:32>(v8663)
  t554 = extract<31:24>(v8663)
  t555 = extract<23:16>(v8663)
  t556 = extract<15:8>(v8663)
  t557 = extract<63:56>(v8788)
  t558 = extract<55:48>(v8788)
  t559 = extract<47:40>(v8788)
  t560 = extract<39:32>(v8788)
  t561 = extract<31:24>(v8788)
  t562 = extract<23:16>(v8788)
  t563 = extract<15:8>(v8788)
  t564 = concat(v8680, v8681, v8682, v8683, v8684, v8685, v8686, v8687, v8691, v8692, v8693, v8694, v8695, v8696, v8697, v8698)
  t565 = extract<7:0>(v9154)
  t566 = (0x2 * extract<7:0>(v9154))
  t567 = (0x3 * extract<7:0>(v9154))
  t568 = (0x4 * extract<7:0>(v9154))
  t569 = (0x5 * extract<7:0>(v9154))
  t570 = (0x6 * extract<7:0>(v9154))
  t571 = (0x7 * extract<7:0>(v9154))
  t572 = (0x8 * extract<7:0>(v9154))
  t573 = (0x9 * extract<7:0>(v9154))
  t574 = (0xa * extract<7:0>(v9154))
  t575 = (0xb * extract<7:0>(v9154))
  t576 = (0xc * extract<7:0>(v9154))
  t577 = (0xd * extract<7:0>(v9154))
  t578 = (0xe * extract<7:0>(v9154))
  t579 = (0xf * extract<7:0>(v9154))
  t580 = (0x10 * extract<7:0>(v9154))
  t581 = (0x11 * extract<7:0>(v9154))
  t582 = (0x12 * extract<7:0>(v9154))
  t583 = (0x13 * extract<7:0>(v9154))
  t584 = (0x14 * extract<7:0>(v9154))
  t585 = (0x15 * extract<7:0>(v9154))
  t586 = (0x16 * extract<7:0>(v9154))
  t587 = (0x17 * extract<7:0>(v9154))
  t588 = (0x18 * extract<7:0>(v9154))
  t589 = (0x19 * extract<7:0>(v9154))
  t590 = (0x1a * extract<7:0>(v9154))
  t591 = (0x1b * extract<7:0>(v9154))
  t592 = (0x1c * extract<7:0>(v9154))
  t593 = (0x1d * extract<7:0>(v9154))
  t594 = (0x1e * extract<7:0>(v9154))
  t595 = (0x1f * extract<7:0>(v9154))
  t596 = (0x20 * extract<7:0>(v9154))
  t597 = (0x21 * extract<7:0>(v9154))
  t598 = (0x22 * extract<7:0>(v9154))
  t599 = (0x23 * extract<7:0>(v9154))
  t600 = (0x24 * extract<7:0>(v9154))
  t601 = (0x25 * extract<7:0>(v9154))
  t602 = (0x26 * extract<7:0>(v9154))
  t603 = (0x27 * extract<7:0>(v9154))
  t604 = (0x28 * extract<7:0>(v9154))
  t605 = (0x29 * extract<7:0>(v9154))
  t606 = (0x2a * extract<7:0>(v9154))
  t607 = (0x2b * extract<7:0>(v9154))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1422231fc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141626d5f: mov rbp, rsp
    rbp = v2770;

    // 0x141626d69: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141626d74: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141626d7d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141626d95: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x141626d9d: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x141626dc5: mov rdi, rsi
    rdi = v2874;

    // 0x141626dd2: mov rcx, r15
    rcx = v2880;

    // 0x141626de9: mov rdx, rdi
    rdx = v2876;

    // 0x141626df3: add rax, rsi
    rax = v2925;

    // 0x141626e13: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x141626e1f: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x141626e2e: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141626e3d: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141626e4c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141626e5b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x141626e6a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x141626e79: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x141626e88: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x141626eb2: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141626ed5: mov rsi, r15
    rsi = v2880;

    // 0x141626f10: add rdi, r9
    rdi = t1;

    // 0x141626f31: mov r9, rdi
    r9 = v3236;

    // 0x141626f44: sub rsi, rcx
    rsi = v3249;

    // 0x141626f57: add rax, rcx
    rax = v3275;

    // 0x141626f5e: add rax, rdi
    rax = v3283;

    // 0x141626fa0: mov rcx, rsi
    rcx = v3353;

    // 0x141626fbf: add rcx, rsi
    rcx = v3391;

    // 0x141626fff: mov rdi, r15
    rdi = v2880;

    // 0x141627018: imul r8, rdx
    r8 = v3495;

    // 0x141627090: mov rcx, r15
    rcx = v2880;

    // 0x1416270a3: mov r8, rdx
    r8 = v3510;

    // 0x1416270a6: imul rsi, rdx
    rsi = v3660;

    // 0x1416270cc: mov rcx, r15
    rcx = v2880;

    // 0x1416270df: imul rsi, rdx
    rsi = v3732;

    // 0x141627104: mov rax, r15
    rax = v2880;

    // 0x141627117: imul rcx, r8
    rcx = v3785;

    // 0x141627139: mov r11, r13
    r11 = v2844;

    // 0x14162714c: mov r10, rbx
    r10 = v3762;

    // 0x141627156: mov rcx, r10
    rcx = v3864;

    // 0x14162715d: mov rdi, r10
    rdi = v3864;

    // 0x141627185: mov r9, rbx
    r9 = v3762;

    // 0x14162718f: mov rcx, r9
    rcx = v3925;

    // 0x141627196: mov rax, r9
    rax = v3925;

    // 0x1416271c1: mov r10, rbx
    r10 = v3762;

    // 0x1416271cf: mov rcx, r10
    rcx = v4003;

    // 0x1416271d6: mov rdi, r10
    rdi = v4003;

    // 0x1416271f8: mov r10, rbx
    r10 = v3762;

    // 0x141627202: mov rcx, r10
    rcx = v4072;

    // 0x141627209: mov rbx, r10
    rbx = v4072;

    // 0x14162726b: sub rax, rdx
    rax = v4197;

    // 0x14162726e: imul rax, r8
    rax = v4205;

    // 0x141627293: add rdx, rdi
    rdx = v4195;

    // 0x1416272cd: sub rax, r15
    rax = v4328;

    // 0x1416272d0: add rax, rsi
    rax = v4336;

    // 0x1416272d3: add r15, rcx
    r15 = v4276;

    // 0x1416272eb: sub rcx, rax
    rcx = v4373;

    // 0x1416272fe: add r15, rax
    r15 = v4399;

    // 0x141627306: add r15, rsi
    r15 = v4407;

    // 0x141627312: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3020;

    // 0x141627319: mov r9, rsi
    r9 = v4440;

    // 0x141627334: mov r13, r12
    r13 = v4476;

    // 0x141627346: add r13, rax
    r13 = v4489;

    // 0x141627350: mov rax, r14
    rax = v4512;

    // 0x141627357: add rax, r13
    rax = v4504;

    // 0x141627398: mov rdi, rax
    rdi = v4525;

    // 0x1416273a7: mov rcx, rax
    rcx = v4525;

    // 0x1416273fa: mov r11, qword ptr [rbp - 0x90]
    r11 = v3020;

    // 0x141627401: mov rdx, r11
    rdx = v4784;

    // 0x141627414: mov rdx, r15
    rdx = v4542;

    // 0x1416274b8: mov rdx, r11
    rdx = v4784;

    // 0x1416274be: mov r12, r11
    r12 = v4784;

    // 0x1416274d6: mov rdi, r9
    rdi = v5094;

    // 0x1416274dd: add rdi, rsi
    rdi = v5090;

    // 0x1416274e7: mov r8, r10
    r8 = v5115;

    // 0x1416274ee: add r8, rdi
    r8 = v5107;

    // 0x1416274fe: add rbx, rbx
    rbx = v5138;

    // 0x14162750b: add rcx, r8
    rcx = v5153;

    // 0x14162750e: mov rdx, rcx
    rdx = v5155;

    // 0x141627511: sub rcx, rbx
    rcx = v5155;

    // 0x141627530: mov r11, r12
    r11 = v5074;

    // 0x141627549: mov r9, rdi
    r9 = v5107;

    // 0x14162756c: mov r15, r10
    r15 = v5255;

    // 0x1416275af: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3805;

    // 0x1416275bb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3177;

    // 0x1416275c2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4213;

    // 0x1416275c6: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4255;

    // 0x1416275f1: sub r15, rax
    r15 = v5471;

    // 0x1416275f4: add rax, r14
    rax = v5021;

    // 0x1416275f7: mov r14, qword ptr [rbp - 0x80]
    r14 = v3238;

    // 0x1416275ff: add r15, rax
    r15 = v5498;

    // 0x141627610: mov r13, qword ptr [rbp - 0x18]
    r13 = v3072;

    // 0x141627614: mov rsi, r13
    rsi = v5533;

    // 0x141627617: xor rsi, rax
    rsi = t2;

    // 0x14162761a: imul rsi, rax
    rsi = t3;

    // 0x14162761e: mov rcx, rsi
    rcx = v5544;

    // 0x141627621: shr rcx, 0x3c
    rcx = t4;

    // 0x141627625: mov rdx, rsi
    rdx = v5544;

    // 0x141627628: shr rdx, 0x20
    rdx = t5;

    // 0x14162762c: shr rdx, cl
    rdx = t6;

    // 0x141627639: mov r8, r13
    r8 = v5533;

    // 0x14162763c: mov r15, r13
    r15 = v5533;

    // 0x14162763f: xor r8, rdi
    r8 = t7;

    // 0x141627642: imul r8, rdi
    r8 = t8;

    // 0x141627646: mov rcx, r8
    rcx = v5586;

    // 0x141627649: shr rcx, 0x3c
    rcx = t9;

    // 0x14162764d: mov r9, r8
    r9 = v5586;

    // 0x141627650: shr r9, 0x20
    r9 = t10;

    // 0x141627654: shr r9, cl
    r9 = t11;

    // 0x141627657: xor rdx, rsi
    rdx = t12;

    // 0x14162765a: imul rdx, rax
    rdx = t13;

    // 0x14162765e: xor r9, r8
    r9 = t14;

    // 0x141627661: imul r9, rdi
    r9 = t15;

    // 0x141627665: xor r9, rdx
    r9 = t16;

    // 0x141627672: add rax, r9
    rax = t17;

    // 0x14162767f: mov rdi, r13
    rdi = v5533;

    // 0x141627682: xor rdi, rsi
    rdi = t18;

    // 0x141627685: imul rdi, rsi
    rdi = t19;

    // 0x141627689: mov rcx, rdi
    rcx = v5665;

    // 0x14162768c: shr rcx, 0x3c
    rcx = t20;

    // 0x141627690: mov r8, rdi
    r8 = v5665;

    // 0x141627693: shr r8, 0x20
    r8 = t21;

    // 0x141627697: shr r8, cl
    r8 = t22;

    // 0x14162769a: xor r8, rdi
    r8 = t23;

    // 0x14162769d: imul r8, rsi
    r8 = t24;

    // 0x1416276a1: xor r8, rdx
    r8 = t25;

    // 0x1416276ae: xor rdi, r8
    rdi = t26;

    // 0x1416276bb: mov r8, r13
    r8 = v5533;

    // 0x1416276be: xor r8, rsi
    r8 = t27;

    // 0x1416276c1: imul r8, rsi
    r8 = t28;

    // 0x1416276c5: mov rcx, r8
    rcx = v5732;

    // 0x1416276c8: shr rcx, 0x3c
    rcx = t29;

    // 0x1416276cc: mov r9, r8
    r9 = v5732;

    // 0x1416276cf: shr r9, 0x20
    r9 = t30;

    // 0x1416276d3: shr r9, cl
    r9 = t31;

    // 0x1416276d6: xor r9, r8
    r9 = t32;

    // 0x1416276d9: imul r9, rsi
    r9 = t33;

    // 0x1416276dd: xor r9, rdx
    r9 = t34;

    // 0x1416276ea: xor rcx, r9
    rcx = t35;

    // 0x1416276ef: or rcx, rdi
    rcx = t36;

    // 0x1416276f2: sete sil
    rsi = t37;

    // 0x141627700: mov r8, r13
    r8 = v5533;

    // 0x141627703: xor r8, rdi
    r8 = t38;

    // 0x141627706: imul r8, rdi
    r8 = t39;

    // 0x14162770a: mov rcx, r8
    rcx = v5815;

    // 0x14162770d: shr rcx, 0x3c
    rcx = t40;

    // 0x141627711: mov r9, r8
    r9 = v5815;

    // 0x141627714: shr r9, 0x20
    r9 = t41;

    // 0x141627718: shr r9, cl
    r9 = t42;

    // 0x14162771b: xor r9, r8
    r9 = t43;

    // 0x14162771e: imul r9, rdi
    r9 = t44;

    // 0x141627722: xor r9, rdx
    r9 = t45;

    // 0x141627737: sete cl
    rcx = t46;

    // 0x14162773a: and ecx, esi
    rcx = t47;

    // 0x14162773c: mov r11, rcx
    r11 = v5877;

    // 0x14162774d: mov rdi, r12
    rdi = v5074;

    // 0x141627750: xor rdi, rdx
    rdi = v5897;

    // 0x141627757: mov rcx, rdi
    rcx = v5908;

    // 0x14162775e: mov rsi, rdi
    rsi = v5908;

    // 0x141627772: mov r9, r12
    r9 = v5074;

    // 0x141627775: xor r9, r8
    r9 = v5937;

    // 0x14162777c: mov rcx, r9
    rcx = v5948;

    // 0x141627783: mov r10, r9
    r10 = v5948;

    // 0x1416277b5: mov r8, r12
    r8 = v5074;

    // 0x1416277b8: xor r8, rdx
    r8 = v6015;

    // 0x1416277bf: mov rcx, r8
    rcx = v6026;

    // 0x1416277c6: mov r9, r8
    r9 = v6026;

    // 0x1416277e7: imul rax, r11
    rax = t48;

    // 0x1416277eb: mov r11, qword ptr [rbp - 0x88]
    r11 = v2846;

    // 0x1416277f5: mov r10, qword ptr [rbp - 0x20]
    r10 = v2876;

    // 0x14162780a: sub rdx, rax
    rdx = t49;

    // 0x141627821: mov r8, r12
    r8 = v5074;

    // 0x141627824: xor r8, rdi
    r8 = v6133;

    // 0x14162782b: mov rcx, r8
    rcx = v6144;

    // 0x141627832: mov r9, r8
    r9 = v6144;

    // 0x141627843: mov rdi, r10
    rdi = v6090;

    // 0x14162786a: mov rbx, r8
    rbx = v6216;

    // 0x14162787b: mov r9, r12
    r9 = v5074;

    // 0x14162787e: xor r9, r8
    r9 = v6236;

    // 0x141627885: mov rcx, r9
    rcx = v6247;

    // 0x14162788c: mov rdi, r9
    rdi = v6247;

    // 0x141627893: shr rdi, cl
    rdi = v6262;

    // 0x1416278a0: add rdx, rax
    rdx = v6082;

    // 0x1416278a3: sub rdi, rdx
    rdi = t50;

    // 0x1416278b0: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3059;

    // 0x1416278b7: mov r8, r10
    r8 = v6312;

    // 0x1416278ba: xor r8, rax
    r8 = t51;

    // 0x1416278bd: imul r8, rax
    r8 = t52;

    // 0x1416278c1: mov rcx, r8
    rcx = v6323;

    // 0x1416278c4: shr rcx, 0x3c
    rcx = t53;

    // 0x1416278c8: mov rsi, r8
    rsi = v6323;

    // 0x1416278cb: shr rsi, 0x20
    rsi = t54;

    // 0x1416278cf: shr rsi, cl
    rsi = t55;

    // 0x1416278dc: add r13, rdi
    r13 = t56;

    // 0x1416278df: xor rsi, r8
    rsi = t57;

    // 0x1416278e2: imul rsi, rax
    rsi = t58;

    // 0x1416278f0: mov r8, r10
    r8 = v6312;

    // 0x1416278f3: xor r8, rdi
    r8 = t59;

    // 0x1416278f6: imul r8, rdi
    r8 = t60;

    // 0x1416278fa: mov rcx, r8
    rcx = v6384;

    // 0x1416278fd: shr rcx, 0x3c
    rcx = t61;

    // 0x141627901: mov rax, r8
    rax = v6384;

    // 0x141627904: shr rax, 0x20
    rax = t62;

    // 0x141627908: shr rax, cl
    rax = t63;

    // 0x14162790b: xor rax, r8
    rax = t64;

    // 0x14162790e: imul rax, rdi
    rax = t65;

    // 0x141627916: xor rsi, rax
    rsi = t66;

    // 0x141627925: xor rdi, rsi
    rdi = t67;

    // 0x141627928: sete cl
    rcx = t68;

    // 0x14162793c: mov r8, r10
    r8 = v6312;

    // 0x14162793f: mov rbx, r10
    rbx = v6312;

    // 0x141627942: xor r8, rsi
    r8 = t69;

    // 0x141627945: imul r8, rsi
    r8 = t70;

    // 0x141627949: mov rcx, r8
    rcx = v6477;

    // 0x14162794c: shr rcx, 0x3c
    rcx = t71;

    // 0x141627950: mov r10, r8
    r10 = v6477;

    // 0x141627953: shr r10, 0x20
    r10 = t72;

    // 0x141627957: shr r10, cl
    r10 = t73;

    // 0x14162795a: xor r10, r8
    r10 = t74;

    // 0x14162795d: imul r10, rsi
    r10 = t75;

    // 0x141627961: xor r10, rax
    r10 = t76;

    // 0x14162796e: xor rsi, r10
    rsi = t77;

    // 0x141627975: or rsi, rdi
    rsi = t78;

    // 0x141627982: mov r8, rbx
    r8 = v6468;

    // 0x141627985: xor r8, rdi
    r8 = t79;

    // 0x141627988: imul r8, rdi
    r8 = t80;

    // 0x14162798c: mov rcx, r8
    rcx = v6555;

    // 0x14162798f: shr rcx, 0x3c
    rcx = t81;

    // 0x141627993: mov r10, r8
    r10 = v6555;

    // 0x141627996: shr r10, 0x20
    r10 = t82;

    // 0x14162799a: shr r10, cl
    r10 = t83;

    // 0x14162799d: xor r10, r8
    r10 = t84;

    // 0x1416279a0: imul r10, rdi
    r10 = t85;

    // 0x1416279a4: xor r10, rax
    r10 = t86;

    // 0x1416279b3: xor rax, r10
    rax = t87;

    // 0x1416279b6: sete cl
    rcx = t88;

    // 0x1416279bf: or rax, rsi
    rax = t89;

    // 0x1416279c7: setne cl
    rcx = t90;

    // 0x1416279ca: add r13, rdx
    r13 = v6294;

    // 0x1416279cd: mov rax, qword ptr [rbp - 0x10]
    rax = v3444;

    // 0x1416279d3: mov rdi, rcx
    rdi = v6648;

    // 0x1416279da: mov r9, qword ptr [rbp - 0x48]
    r9 = v4171;

    // 0x1416279ef: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3762;

    // 0x1416279fa: mov rcx, rsi
    rcx = v6699;

    // 0x141627a01: mov rdx, rsi
    rdx = v6699;

    // 0x141627a20: sub r8, r13
    r8 = t91;

    // 0x141627a27: sub rdx, r13
    rdx = t92;

    // 0x141627a2a: sub rdx, r8
    rdx = v6760;

    // 0x141627a37: mov r10, r15
    r10 = v5577;

    // 0x141627a3a: xor r10, rsi
    r10 = t93;

    // 0x141627a3d: imul r10, rsi
    r10 = t94;

    // 0x141627a41: mov rcx, r10
    rcx = v6787;

    // 0x141627a44: shr rcx, 0x3c
    rcx = t95;

    // 0x141627a48: mov rax, r10
    rax = v6787;

    // 0x141627a4b: shr rax, 0x20
    rax = t96;

    // 0x141627a4f: shr rax, cl
    rax = t97;

    // 0x141627a5c: add rdi, rdx
    rdi = t98;

    // 0x141627a5f: xor rax, r10
    rax = t99;

    // 0x141627a62: imul rax, rsi
    rax = t100;

    // 0x141627a70: mov rsi, r15
    rsi = v5577;

    // 0x141627a73: xor rsi, rdx
    rsi = t101;

    // 0x141627a76: imul rsi, rdx
    rsi = t102;

    // 0x141627a7a: mov rcx, rsi
    rcx = v6848;

    // 0x141627a7d: shr rcx, 0x3c
    rcx = t103;

    // 0x141627a81: mov r10, rsi
    r10 = v6848;

    // 0x141627a84: shr r10, 0x20
    r10 = t104;

    // 0x141627a88: shr r10, cl
    r10 = t105;

    // 0x141627a8b: xor r10, rsi
    r10 = t106;

    // 0x141627a8e: imul r10, rdx
    r10 = t107;

    // 0x141627a99: mov r12, r14
    r12 = v5506;

    // 0x141627aa3: add rdx, r13
    rdx = v6638;

    // 0x141627ab0: sub rsi, rdx
    rsi = t108;

    // 0x141627abe: xor r10, rax
    r10 = t109;

    // 0x141627ad1: sete r9b
    r9 = t110;

    // 0x141627ae3: mov r11, r15
    r11 = v5577;

    // 0x141627ae6: xor r11, r10
    r11 = t111;

    // 0x141627ae9: imul r11, r10
    r11 = t112;

    // 0x141627aed: mov rcx, r11
    rcx = v6984;

    // 0x141627af0: shr rcx, 0x3c
    rcx = t113;

    // 0x141627af4: mov rbx, r11
    rbx = v6984;

    // 0x141627af7: shr rbx, 0x20
    rbx = t114;

    // 0x141627afb: shr rbx, cl
    rbx = t115;

    // 0x141627afe: xor rbx, r11
    rbx = t116;

    // 0x141627b01: imul rbx, r10
    rbx = t117;

    // 0x141627b05: xor rbx, rax
    rbx = t118;

    // 0x141627b15: sete r10b
    r10 = t119;

    // 0x141627b27: mov r11, r15
    r11 = v5577;

    // 0x141627b2a: xor r11, r14
    r11 = t120;

    // 0x141627b2d: imul r11, r14
    r11 = t121;

    // 0x141627b31: mov rcx, r11
    rcx = v7058;

    // 0x141627b34: shr rcx, 0x3c
    rcx = t122;

    // 0x141627b38: mov rbx, r11
    rbx = v7058;

    // 0x141627b3b: shr rbx, 0x20
    rbx = t123;

    // 0x141627b3f: shr rbx, cl
    rbx = t124;

    // 0x141627b42: xor rbx, r11
    rbx = t125;

    // 0x141627b45: imul rbx, r14
    rbx = t126;

    // 0x141627b49: mov r14d, r9d
    r14 = t127;

    // 0x141627b4c: and r14b, r10b
    r14 = t128;

    // 0x141627b4f: and r14b, r12b
    r14 = t129;

    // 0x141627b52: xor rbx, rax
    rbx = t130;

    // 0x141627b65: sete r15b
    r15 = t131;

    // 0x141627b7a: mov r11, qword ptr [rbp - 0x18]
    r11 = v3072;

    // 0x141627b7e: xor r11, r10
    r11 = t132;

    // 0x141627b81: imul r11, r10
    r11 = t133;

    // 0x141627b85: mov rcx, r11
    rcx = v7159;

    // 0x141627b88: shr rcx, 0x3c
    rcx = t134;

    // 0x141627b8c: mov r12, r11
    r12 = v7159;

    // 0x141627b8f: shr r12, 0x20
    r12 = t135;

    // 0x141627b93: shr r12, cl
    r12 = t136;

    // 0x141627ba0: mov rbx, qword ptr [rbp - 0x38]
    rbx = v4419;

    // 0x141627ba4: mov r9, qword ptr [rbp - 0x50]
    r9 = v5512;

    // 0x141627bac: xor r12, r11
    r12 = t137;

    // 0x141627baf: imul r12, r10
    r12 = t138;

    // 0x141627bb3: xor r12, rax
    r12 = t139;

    // 0x141627bba: mov rax, r12
    rax = v7216;

    // 0x141627bbd: sub rax, r13
    rax = t140;

    // 0x141627bc0: sub rax, r8
    rax = v7236;

    // 0x141627bc3: sub rax, rdi
    rax = v7244;

    // 0x141627bc6: sub rax, rsi
    rax = v7252;

    // 0x141627bd3: add rcx, rax
    rcx = t141;

    // 0x141627bd6: add rdx, qword ptr [rbp - 0xb8]
    rdx = t142;

    // 0x141627bdd: add rdx, rsi
    rdx = v7278;

    // 0x141627bea: add rax, rdx
    rax = t143;

    // 0x141627bfc: add rax, rcx
    rax = v7296;

    // 0x141627c0d: mov r12, qword ptr [rbp - 0x78]
    r12 = v2805;

    // 0x141627c11: imul r15, r12
    r15 = t144;

    // 0x141627c15: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2831;

    // 0x141627c1c: sub r12, rdi
    r12 = t145;

    // 0x141627c1f: mov rax, qword ptr [rbp - 0x30]
    rax = v5877;

    // 0x141627c23: imul rax, r12
    rax = t146;

    // 0x141627c27: lea rcx, [rdi + rax]
    rcx = t147;

    // 0x141627c2f: sub r15, rcx
    r15 = t148;

    // 0x141627c37: add rax, r15
    rax = v7367;

    // 0x141627c3a: sub r12, rax
    r12 = t149;

    // 0x141627c3d: mov r11, qword ptr [rbp - 0xe0]
    r11 = v2981;

    // 0x141627c44: mov ecx, r11d
    rcx = t150;

    // 0x141627c47: and ecx, edi
    rcx = t151;

    // 0x141627c49: add ecx, ecx
    rcx = t152;

    // 0x141627c4b: lea eax, [r11 + rdi]
    rax = t153;

    // 0x141627c4f: mov r10d, eax
    r10 = t153;

    // 0x141627c52: sub eax, ecx
    rax = t154;

    // 0x141627c54: mov rcx, r11
    rcx = v7412;

    // 0x141627c57: shr rcx, 0x1d
    rcx = t155;

    // 0x141627c5b: mov r8, rdi
    r8 = v7355;

    // 0x141627c62: and r8d, ecx
    r8 = t156;

    // 0x141627c65: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6648;

    // 0x141627c69: or rcx, qword ptr [rbp - 0x20]
    rcx = v6216;

    // 0x141627c80: and r10d, r14d
    r10 = t157;

    // 0x141627c83: and eax, r14d
    rax = t158;

    // 0x141627c86: mov rsi, r11
    rsi = v7412;

    // 0x141627c89: shr rsi, 0x1e
    rsi = t159;

    // 0x141627c8d: mov rcx, rdi
    rcx = v7355;

    // 0x141627c94: lea edx, [rsi + rcx]
    rdx = t160;

    // 0x141627ca0: seta r9b
    r9 = t161;

    // 0x141627caa: seta r13b
    r13 = t162;

    // 0x141627cae: add edx, r9d
    rdx = t163;

    // 0x141627cb1: mov ebx, edx
    rbx = t163;

    // 0x141627cb3: and ebx, r14d
    rbx = t164;

    // 0x141627cb6: sub edx, r8d
    rdx = t165;

    // 0x141627cb9: sub edx, r13d
    rdx = t166;

    // 0x141627cbc: mov r10d, edx
    r10 = t166;

    // 0x141627cbf: and r10d, r14d
    r10 = t167;

    // 0x141627cc2: shl rdx, 0x1e
    rdx = t168;

    // 0x141627cc6: or rdx, rax
    rdx = t169;

    // 0x141627cc9: mov rax, rdi
    rax = v7355;

    // 0x141627cd0: mov r14, r11
    r14 = v7412;

    // 0x141627cd3: shr r11, 0x3b
    r11 = t170;

    // 0x141627cda: shr r14, 0x3c
    r14 = t171;

    // 0x141627ce4: seta cl
    rcx = t172;

    // 0x141627ce7: add esi, r9d
    rsi = t173;

    // 0x141627cf0: sete sil
    rsi = t174;

    // 0x141627cf4: and r9b, sil
    r9 = t175;

    // 0x141627cf7: or r9b, cl
    r9 = t176;

    // 0x141627cfd: seta cl
    rcx = t177;

    // 0x141627d00: add r8d, r13d
    r8 = t178;

    // 0x141627d03: neg r8d
    r8 = t179;

    // 0x141627d0d: sete bl
    rbx = t180;

    // 0x141627d10: and r13b, bl
    r13 = t181;

    // 0x141627d13: or r13b, cl
    r13 = t182;

    // 0x141627d16: add r13b, r11b
    r13 = t182;

    // 0x141627d19: add al, r14b
    rax = t183;

    // 0x141627d1c: add al, r9b
    rax = t184;

    // 0x141627d1f: sub al, r13b
    rax = t185;

    // 0x141627d2c: and rcx, rdx
    rcx = t186;

    // 0x141627d2f: movzx eax, al
    rax = t187;

    // 0x141627d32: shl rax, 0x3c
    rax = t188;

    // 0x141627d36: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7371;

    // 0x141627d3a: sub rcx, rsi
    rcx = t189;

    // 0x141627d3d: sub rcx, r15
    rcx = v7834;

    // 0x141627d40: add rcx, rax
    rcx = t190;

    // 0x141627d43: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2968;

    // 0x141627d4a: mov rax, rdx
    rax = v7858;

    // 0x141627d4d: sub rax, rsi
    rax = t191;

    // 0x141627d50: sub rax, r15
    rax = v7862;

    // 0x141627d53: add r15, rsi
    r15 = v7832;

    // 0x141627d56: sub rcx, r12
    rcx = v7850;

    // 0x141627d59: sub rax, r12
    rax = v7870;

    // 0x141627d5c: add r15, r12
    r15 = v7878;

    // 0x141627d5f: mov r8, qword ptr [rbp - 0x48]
    r8 = v6670;

    // 0x141627d67: sub rax, rcx
    rax = v7894;

    // 0x141627d6a: add r15, rcx
    r15 = v7902;

    // 0x141627d6d: mov r14, qword ptr [rbp - 0x38]
    r14 = v7306;

    // 0x141627d71: or r14, qword ptr [rbp - 0x10]
    r14 = v6923;

    // 0x141627d79: add r15, rax
    r15 = v7924;

    // 0x141627d7c: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2673;

    // 0x141627d83: mov rax, qword ptr [rbp - 0x18]
    rax = v7328;

    // 0x141627da0: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2818;

    // 0x141627da7: sub rdi, rdx
    rdi = t192;

    // 0x141627daa: mov rax, rcx
    rax = v7981;

    // 0x141627dad: sub rax, rdx
    rax = t193;

    // 0x141627db0: mov rsi, rdx
    rsi = v7858;

    // 0x141627db3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6092;

    // 0x141627db7: mov r15, rbx
    r15 = v8011;

    // 0x141627dba: mov r11, qword ptr [rbp - 0x30]
    r11 = v5877;

    // 0x141627dbe: or r15, r11
    r15 = v8015;

    // 0x141627dc1: mov r12, qword ptr [rbp - 0x78]
    r12 = v7476;

    // 0x141627dc5: or r15, r12
    r15 = v8017;

    // 0x141627dc8: mov rdx, r8
    rdx = v7910;

    // 0x141627dcb: mov r9, r8
    r9 = v7910;

    // 0x141627dce: or rdx, r15
    rdx = v8026;

    // 0x141627dd1: imul rdi, rdx
    rdi = t194;

    // 0x141627dd5: add rsi, rdi
    rsi = t195;

    // 0x141627dd8: sub rax, rdi
    rax = t196;

    // 0x141627ddf: add rax, rsi
    rax = v8048;

    // 0x141627df0: mov rax, qword ptr [rbp - 0x118]
    rax = v3007;

    // 0x141627df7: imul rsi, rax
    rsi = t197;

    // 0x141627dfb: mov r10, qword ptr [rbp - 0xf8]
    r10 = v3305;

    // 0x141627e02: sub rax, r10
    rax = t198;

    // 0x141627e0f: add rax, r8
    rax = t199;

    // 0x141627e12: mov rdi, r11
    rdi = v8015;

    // 0x141627e15: imul rdi, rax
    rdi = t200;

    // 0x141627e19: sub rsi, rdi
    rsi = t201;

    // 0x141627e1c: sub rsi, r10
    rsi = t202;

    // 0x141627e1f: add rsi, r8
    rsi = t203;

    // 0x141627e26: mov r8, r12
    r8 = v8024;

    // 0x141627e29: or r8, r9
    r8 = v8035;

    // 0x141627e2c: sub rax, rsi
    rax = v8107;

    // 0x141627e2f: sub rax, rdi
    rax = t204;

    // 0x141627e36: mov r8, qword ptr [rbp - 0x108]
    r8 = v3353;

    // 0x141627e3d: sub r8, rsi
    r8 = v8178;

    // 0x141627e40: sub r8, rdi
    r8 = t205;

    // 0x141627e43: add rdi, qword ptr [rbp - 0x110]
    rdi = v8117;

    // 0x141627e4a: add rdi, rsi
    rdi = v8196;

    // 0x141627e4d: sub r8, rax
    r8 = v8188;

    // 0x141627e50: add rdi, rax
    rdi = v8204;

    // 0x141627e57: add rdi, r8
    rdi = v8220;

    // 0x141627e61: mov rax, qword ptr [rbp - 0x90]
    rax = v3020;

    // 0x141627e68: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v5021;

    // 0x141627e72: imul rax, rdx
    rax = t206;

    // 0x141627e76: add rsi, rax
    rsi = t207;

    // 0x141627e79: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5471;

    // 0x141627e7d: sub rdx, rax
    rdx = t208;

    // 0x141627e84: add rdx, rsi
    rdx = v8267;

    // 0x141627e98: mov r12, qword ptr [rbp - 0x88]
    r12 = v2846;

    // 0x141627ea2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3033;

    // 0x141627ea9: sub rsi, rax
    rsi = t209;

    // 0x141627eb6: add rdx, rsi
    rdx = t210;

    // 0x141627ed7: mov r11, qword ptr [rbp - 0xc8]
    r11 = v6451;

    // 0x141627ede: mov eax, r11d
    rax = t211;

    // 0x141627ee1: mov r10b, byte ptr [rbp - 2]
    r10 = t212;

    // 0x141627ee5: and al, r10b
    rax = t213;

    // 0x141627ee8: movzx edi, al
    rdi = t214;

    // 0x141627eeb: mov r9d, dword ptr [rbp - 0xa0]
    r9 = t215;

    // 0x141627ef2: and edi, r9d
    rdi = t216;

    // 0x141627ef5: or edi, ebx
    rdi = t217;

    // 0x141627efb: and edi, r8d
    rdi = t218;

    // 0x141627efe: or rdi, r14
    rdi = v8409;

    // 0x141627f01: imul rdx, rdi
    rdx = t219;

    // 0x141627f05: add rsi, rdx
    rsi = t220;

    // 0x141627f0f: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3046;

    // 0x141627f16: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5400;

    // 0x141627f1a: sub rdx, rsi
    rdx = t221;

    // 0x141627f1d: imul rdx, rdi
    rdx = t222;

    // 0x141627f21: add rdx, rsi
    rdx = t223;

    // 0x141627f2b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3059;

    // 0x141627f32: sub rcx, rdx
    rcx = t224;

    // 0x141627f39: add rcx, rdx
    rcx = v8481;

    // 0x141627f43: mov rdi, qword ptr [rbp - 0x150]
    rdi = v3098;

    // 0x141627f5b: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3085;

    // 0x141627f75: mov eax, dword ptr [rbp - 0x9c]
    rax = t225;

    // 0x141627f7b: and al, byte ptr [rbp - 1]
    rax = t226;

    // 0x141627f7e: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3238;

    // 0x141627f82: and al, dil
    rax = t227;

    // 0x141627f88: mov eax, dword ptr [rbp - 0x58]
    rax = t228;

    // 0x141627f8f: mov rdi, r12
    rdi = v8310;

    // 0x141627f96: and r9b, r10b
    r9 = t229;

    // 0x141627f99: movzx edx, r9b
    rdx = t230;

    // 0x141627f9d: and r11d, edx
    r11 = t231;

    // 0x141627fa0: or r11d, ebx
    r11 = t232;

    // 0x141627fa3: and r11d, r8d
    r11 = t233;

    // 0x141627fa6: or r11d, eax
    r11 = t233;

    // 0x141627fa9: mov rax, r11
    rax = v8638;

    // 0x141627fac: mul rcx
    rax = t234;
    rdx = t235;

    // 0x141627fb3: or rdx, rsi
    rdx = v8648;

    // 0x141627fb6: add rax, qword ptr [rbp - 0x130]
    rax = t236;

    // 0x141627fbd: adc rdx, qword ptr [rbp - 0x138]
    rdx = t237;

    // 0x141627fd2: imul r15, qword ptr [rbp - 0x160]
    r15 = t238;

    // 0x141627fe7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5419;

    // 0x141627fee: sub rcx, r15
    rcx = t239;

    // 0x141627ff1: add r15, qword ptr [rbp - 0x168]
    r15 = t240;

    // 0x141627ff8: mov r9, qword ptr [rbp - 0x48]
    r9 = v6670;

    // 0x141628000: sub rax, r15
    rax = t241;

    // 0x141628003: sub rax, rcx
    rax = v8738;

    // 0x141628006: mov rdx, rcx
    rdx = v8734;

    // 0x141628013: add rcx, rax
    rcx = t242;

    // 0x14162801a: add r15, rdx
    r15 = v8724;

    // 0x141628027: add rax, r15
    rax = t243;

    // 0x14162802a: add rax, rcx
    rax = v8780;

    // 0x14162803e: add rax, qword ptr [rbp - 0x60]
    rax = t244;

    // 0x14162804c: mov r8, qword ptr [rbp - 0x40]
    r8 = v6648;

    // 0x141628054: add rax, rcx
    rax = v8809;

    // 0x141628065: add rcx, qword ptr [rbp - 0xb8]
    rcx = v2792;

    // 0x141628079: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7306;

    // 0x141628081: add rdx, rax
    rdx = v8849;

    // 0x141628095: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5877;

    // 0x141628099: imul rax, rcx
    rax = t245;

    // 0x1416280a7: imul rdx, rcx
    rdx = t246;

    // 0x1416280b5: add rcx, rdx
    rcx = t247;

    // 0x1416280bd: sub rdx, rcx
    rdx = v8892;

    // 0x1416280ca: add rsi, rdx
    rsi = t248;

    // 0x1416280d2: sub rdx, rsi
    rdx = v8910;

    // 0x1416280df: add rdi, rdx
    rdi = t249;

    // 0x1416280e6: sub rdx, rdi
    rdx = v8932;

    // 0x1416280f3: add r8, rdx
    r8 = t250;

    // 0x1416280fa: sub rdx, r8
    rdx = v8954;

    // 0x141628107: add r9, rdx
    r9 = t251;

    // 0x14162810f: sub rdx, r9
    rdx = v8976;

    // 0x14162811c: add r10, rdx
    r10 = t252;

    // 0x141628123: add rax, qword ptr [rbp - 0xc0]
    rax = t253;

    // 0x14162812a: add rax, rcx
    rax = v9020;

    // 0x14162812d: add rax, rsi
    rax = v9028;

    // 0x141628130: add rax, rdi
    rax = v9036;

    // 0x141628133: add rax, r8
    rax = v9044;

    // 0x141628136: add rax, r9
    rax = v9052;

    // 0x141628139: add rax, r10
    rax = v9060;

    // 0x141628146: add rcx, rax
    rcx = t254;

    // 0x141628149: add rcx, qword ptr [rbp - 0x18]
    rcx = t255;

    // 0x14162814d: mov r12, r13
    r12 = v7953;

    // 0x141628157: pop rbp
    rbp = v2057;

    // 0x14041b5a4: mov rsp, r12
    rsp = v9094;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7945;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8068;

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
    r9 = v8232;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8289;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8427;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8462;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8495;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t256;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8788;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041b5b4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t257;
    *(uint8_t*)0x7fff001fee4e = t258;
    *(uint8_t*)0x7fff001fee4d = t259;
    *(uint8_t*)0x7fff001fee4c = t260;
    *(uint8_t*)0x7fff001fee4b = t261;
    *(uint8_t*)0x7fff001fee4a = t262;
    *(uint8_t*)0x7fff001fee49 = t263;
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
    *(uint8_t*)0x7fff001fee77 = t264;
    *(uint8_t*)0x7fff001fee76 = t265;
    *(uint8_t*)0x7fff001fee75 = t266;
    *(uint8_t*)0x7fff001fee74 = t267;
    *(uint8_t*)0x7fff001fee73 = t268;
    *(uint8_t*)0x7fff001fee72 = t269;
    *(uint8_t*)0x7fff001fee71 = t270;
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
    *(uint8_t*)0x7fff001fee97 = t271;
    *(uint8_t*)0x7fff001fee96 = t272;
    *(uint8_t*)0x7fff001fee95 = t273;
    *(uint8_t*)0x7fff001fee94 = t274;
    *(uint8_t*)0x7fff001fee93 = t275;
    *(uint8_t*)0x7fff001fee92 = t276;
    *(uint8_t*)0x7fff001fee91 = t277;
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
    *(uint8_t*)0x7fff001feecf = t278;
    *(uint8_t*)0x7fff001feece = t279;
    *(uint8_t*)0x7fff001feecd = t280;
    *(uint8_t*)0x7fff001feecc = t281;
    *(uint8_t*)0x7fff001feecb = t282;
    *(uint8_t*)0x7fff001feeca = t283;
    *(uint8_t*)0x7fff001feec9 = t284;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t285;
    *(uint8_t*)0x7fff001fee26 = t286;
    *(uint8_t*)0x7fff001fee25 = t287;
    *(uint8_t*)0x7fff001fee24 = t288;
    *(uint8_t*)0x7fff001fee23 = t289;
    *(uint8_t*)0x7fff001fee22 = t290;
    *(uint8_t*)0x7fff001fee21 = t291;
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
    *(uint8_t*)0x7fff001fef2f = t292;
    *(uint8_t*)0x7fff001fef2e = t293;
    *(uint8_t*)0x7fff001fef2d = t294;
    *(uint8_t*)0x7fff001fef2c = t295;
    *(uint8_t*)0x7fff001fef2b = t296;
    *(uint8_t*)0x7fff001fef2a = t297;
    *(uint8_t*)0x7fff001fef29 = t298;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t299;
    *(uint8_t*)0x7fff001fef3e = t300;
    *(uint8_t*)0x7fff001fef3d = t301;
    *(uint8_t*)0x7fff001fef3c = t302;
    *(uint8_t*)0x7fff001fef3b = t303;
    *(uint8_t*)0x7fff001fef3a = t304;
    *(uint8_t*)0x7fff001fef39 = t305;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t306;
    *(uint8_t*)0x7fff001fef46 = t307;
    *(uint8_t*)0x7fff001fef45 = t308;
    *(uint8_t*)0x7fff001fef44 = t309;
    *(uint8_t*)0x7fff001fef43 = t310;
    *(uint8_t*)0x7fff001fef42 = t311;
    *(uint8_t*)0x7fff001fef41 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef97 = t320;
    *(uint8_t*)0x7fff001fef96 = t321;
    *(uint8_t*)0x7fff001fef95 = t322;
    *(uint8_t*)0x7fff001fef94 = t323;
    *(uint8_t*)0x7fff001fef93 = t324;
    *(uint8_t*)0x7fff001fef92 = t325;
    *(uint8_t*)0x7fff001fef91 = t326;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t327;
    *(uint8_t*)0x7fff001fef9e = t328;
    *(uint8_t*)0x7fff001fef9d = t329;
    *(uint8_t*)0x7fff001fef9c = t330;
    *(uint8_t*)0x7fff001fef9b = t331;
    *(uint8_t*)0x7fff001fef9a = t332;
    *(uint8_t*)0x7fff001fef99 = t333;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t334;
    *(uint8_t*)0x7fff001fefb6 = t335;
    *(uint8_t*)0x7fff001fefb5 = t336;
    *(uint8_t*)0x7fff001fefb4 = t337;
    *(uint8_t*)0x7fff001fefb3 = t338;
    *(uint8_t*)0x7fff001fefb2 = t339;
    *(uint8_t*)0x7fff001fefb1 = t340;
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

    // 0x1403cd962: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14222320d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14222321e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141626d5e: push rbp
    *(uint8_t*)0x7fff001fee37 = t313;
    *(uint8_t*)0x7fff001fee36 = t314;
    *(uint8_t*)0x7fff001fee35 = t315;
    *(uint8_t*)0x7fff001fee34 = t316;
    *(uint8_t*)0x7fff001fee33 = t317;
    *(uint8_t*)0x7fff001fee32 = t318;
    *(uint8_t*)0x7fff001fee31 = t319;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141626d6d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x73;
    *(uint8_t*)0x7fff001fed7e = 0xd;
    *(uint8_t*)0x7fff001fed7d = 0x91;
    *(uint8_t*)0x7fff001fed7c = 0x7;
    *(uint8_t*)0x7fff001fed7b = 0x68;
    *(uint8_t*)0x7fff001fed7a = 0x6a;
    *(uint8_t*)0x7fff001fed79 = 0x6f;
    *(uint64_t*)0x7fff001fed78 = v2792;

    // 0x141626d79: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t341;
    *(uint8_t*)0x7fff001fedbe = t342;
    *(uint8_t*)0x7fff001fedbd = t343;
    *(uint8_t*)0x7fff001fedbc = t344;
    *(uint8_t*)0x7fff001fedbb = t345;
    *(uint8_t*)0x7fff001fedba = t346;
    *(uint8_t*)0x7fff001fedb9 = t347;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x141626d82: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t348;
    *(uint8_t*)0x7fff001fed0e = t349;
    *(uint8_t*)0x7fff001fed0d = t350;
    *(uint8_t*)0x7fff001fed0c = t351;
    *(uint8_t*)0x7fff001fed0b = t352;
    *(uint8_t*)0x7fff001fed0a = t353;
    *(uint8_t*)0x7fff001fed09 = t354;
    *(uint64_t*)0x7fff001fed08 = v2818;

    // 0x141626d8e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x60;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x4;
    *(uint64_t*)0x7fff001fed48 = v2831;

    // 0x141626dbe: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xdf53840a1a7ca462;

    // 0x141626dec: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v2876;

    // 0x141626e18: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t355;
    *(uint8_t*)0x7fff001fed36 = t356;
    *(uint8_t*)0x7fff001fed35 = t357;
    *(uint8_t*)0x7fff001fed34 = t358;
    *(uint8_t*)0x7fff001fed33 = t359;
    *(uint8_t*)0x7fff001fed32 = t360;
    *(uint8_t*)0x7fff001fed31 = t361;
    *(uint64_t*)0x7fff001fed30 = v2968;

    // 0x141626e27: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t362;
    *(uint8_t*)0x7fff001fed56 = t363;
    *(uint8_t*)0x7fff001fed55 = t364;
    *(uint8_t*)0x7fff001fed54 = t365;
    *(uint8_t*)0x7fff001fed53 = t366;
    *(uint8_t*)0x7fff001fed52 = t367;
    *(uint8_t*)0x7fff001fed51 = t368;
    *(uint64_t*)0x7fff001fed50 = v2981;

    // 0x141626e36: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x3d;
    *(uint64_t*)0x7fff001fed70 = v2994;

    // 0x141626e45: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t369;
    *(uint8_t*)0x7fff001fed1e = t370;
    *(uint8_t*)0x7fff001fed1d = t371;
    *(uint8_t*)0x7fff001fed1c = t372;
    *(uint8_t*)0x7fff001fed1b = t373;
    *(uint8_t*)0x7fff001fed1a = t374;
    *(uint8_t*)0x7fff001fed19 = t375;
    *(uint64_t*)0x7fff001fed18 = v3007;

    // 0x141626e54: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3020;

    // 0x141626e63: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t376;
    *(uint8_t*)0x7fff001fecf6 = t377;
    *(uint8_t*)0x7fff001fecf5 = t378;
    *(uint8_t*)0x7fff001fecf4 = t379;
    *(uint8_t*)0x7fff001fecf3 = t380;
    *(uint8_t*)0x7fff001fecf2 = t381;
    *(uint8_t*)0x7fff001fecf1 = t382;
    *(uint64_t*)0x7fff001fecf0 = v3033;

    // 0x141626e72: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t383;
    *(uint8_t*)0x7fff001fecee = t384;
    *(uint8_t*)0x7fff001feced = t385;
    *(uint8_t*)0x7fff001fecec = t386;
    *(uint8_t*)0x7fff001feceb = t387;
    *(uint8_t*)0x7fff001fecea = t388;
    *(uint8_t*)0x7fff001fece9 = t389;
    *(uint64_t*)0x7fff001fece8 = v3046;

    // 0x141626e81: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t390;
    *(uint8_t*)0x7fff001fed86 = t391;
    *(uint8_t*)0x7fff001fed85 = t392;
    *(uint8_t*)0x7fff001fed84 = t393;
    *(uint8_t*)0x7fff001fed83 = t394;
    *(uint8_t*)0x7fff001fed82 = t395;
    *(uint8_t*)0x7fff001fed81 = t396;
    *(uint64_t*)0x7fff001fed80 = v3059;

    // 0x141626e90: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t397;
    *(uint8_t*)0x7fff001fee1e = t398;
    *(uint8_t*)0x7fff001fee1d = t399;
    *(uint8_t*)0x7fff001fee1c = t400;
    *(uint8_t*)0x7fff001fee1b = t401;
    *(uint8_t*)0x7fff001fee1a = t402;
    *(uint8_t*)0x7fff001fee19 = t403;
    *(uint64_t*)0x7fff001fee18 = v3072;

    // 0x141626e9c: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3085;

    // 0x141626eab: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3098;

    // 0x141626ec4: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf3;
    *(uint64_t*)0x7fff001ff020 = v2960;

    // 0x141626ef5: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x1e;
    *(uint8_t*)0x7fff001fecce = 0x53;
    *(uint8_t*)0x7fff001feccd = 0x4a;
    *(uint8_t*)0x7fff001feccc = 0x26;
    *(uint8_t*)0x7fff001feccb = 0xa2;
    *(uint8_t*)0x7fff001fecca = 0x74;
    *(uint8_t*)0x7fff001fecc9 = 0x69;
    *(uint64_t*)0x7fff001fecc8 = v3157;

    // 0x141626f09: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3177;

    // 0x141626f13: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t404;
    *(uint8_t*)0x7fff001fecd6 = t405;
    *(uint8_t*)0x7fff001fecd5 = t406;
    *(uint8_t*)0x7fff001fecd4 = t407;
    *(uint8_t*)0x7fff001fecd3 = t408;
    *(uint8_t*)0x7fff001fecd2 = t409;
    *(uint8_t*)0x7fff001fecd1 = t410;
    *(uint64_t*)0x7fff001fecd0 = v3196;

    // 0x141626f2a: cmp r14, rsi
    *(bytes<0>*)<sym> = 0x7225ef51125c35c0;

    // 0x141626f6e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0xee;
    *(uint8_t*)0x7fff001fed3e = 0xe4;
    *(uint8_t*)0x7fff001fed3d = 0x5a;
    *(uint8_t*)0x7fff001fed3c = 0xdb;
    *(uint8_t*)0x7fff001fed3b = 0x19;
    *(uint8_t*)0x7fff001fed3a = 0x8a;
    *(uint8_t*)0x7fff001fed39 = 0x6;
    *(uint64_t*)0x7fff001fed38 = v3305;

    // 0x141626f82: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5c;
    *(uint8_t*)0x7fff001fed46 = 0xa4;
    *(uint8_t*)0x7fff001fed45 = 0x35;
    *(uint8_t*)0x7fff001fed44 = 0x27;
    *(uint8_t*)0x7fff001fed43 = 0xb2;
    *(uint8_t*)0x7fff001fed42 = 0x33;
    *(uint8_t*)0x7fff001fed41 = 0x41;
    *(uint64_t*)0x7fff001fed40 = v3325;

    // 0x141626f99: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x9c;
    *(uint8_t*)0x7fff001fed2e = 0xc0;
    *(uint8_t*)0x7fff001fed2d = 0x46;
    *(uint8_t*)0x7fff001fed2c = 0x87;
    *(uint8_t*)0x7fff001fed2b = 0xce;
    *(uint8_t*)0x7fff001fed2a = 0x4b;
    *(uint8_t*)0x7fff001fed29 = 0x24;
    *(uint64_t*)0x7fff001fed28 = v3353;

    // 0x141626fa7: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3238;

    // 0x141626fb8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3391;

    // 0x141626fdc: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xaa8ef7b980d63250;

    // 0x141626fe3: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3444;

    // 0x141626ff3: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xaa8ef7b980d6324f;

    // 0x141626ff9: mov dword ptr [rbp - 0xa4], ebx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x14162702f: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xd;
    *(uint8_t*)0x7fff001fed16 = 0xb7;
    *(uint8_t*)0x7fff001fed15 = 0x5e;
    *(uint8_t*)0x7fff001fed14 = 0xac;
    *(uint8_t*)0x7fff001fed13 = 0x4e;
    *(uint8_t*)0x7fff001fed12 = 0x46;
    *(uint8_t*)0x7fff001fed11 = 0xce;
    *(uint64_t*)0x7fff001fed10 = v3534;

    // 0x141627046: mov qword ptr [rbp - 0x130], r9
    *(uint8_t*)0x7fff001fed07 = 0x65;
    *(uint8_t*)0x7fff001fed06 = 0xf5;
    *(uint8_t*)0x7fff001fed05 = 0x86;
    *(uint8_t*)0x7fff001fed04 = 0x48;
    *(uint8_t*)0x7fff001fed03 = 0x65;
    *(uint8_t*)0x7fff001fed02 = 0x8a;
    *(uint8_t*)0x7fff001fed01 = 0x29;
    *(uint64_t*)0x7fff001fed00 = v3561;

    // 0x141627051: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0xff;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xff;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = v3580;

    // 0x141627062: mov qword ptr [rdi + rax], rcx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v3410;

    // 0x1416270ba: movdqu xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001fecbf = 0xff;
    *(uint8_t*)0x7fff001fecbe = 0xff;
    *(uint8_t*)0x7fff001fecbd = 0xff;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0xff;
    *(uint8_t*)0x7fff001fecba = 0xff;
    *(uint8_t*)0x7fff001fecb9 = 0xff;
    *(uint8_t*)0x7fff001fecb8 = 0xff;
    *(uint8_t*)0x7fff001fecb7 = 0x65;
    *(uint8_t*)0x7fff001fecb6 = 0xf5;
    *(uint8_t*)0x7fff001fecb5 = 0x86;
    *(uint8_t*)0x7fff001fecb4 = 0x48;
    *(uint8_t*)0x7fff001fecb3 = 0x65;
    *(uint8_t*)0x7fff001fecb2 = 0x8a;
    *(uint8_t*)0x7fff001fecb1 = 0x29;
    *(uint128_t*)0x7fff001fecb0 = 0xffffffffffffffff65f58648658a299a;

    // 0x141627121: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3805;

    // 0x1416271c4: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v3762;

    // 0x1416271ea: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xa8;
    *(uint8_t*)0x7fff001fedde = 0x8b;
    *(uint8_t*)0x7fff001feddd = 0x94;
    *(uint8_t*)0x7fff001feddc = 0xbd;
    *(uint64_t*)0x7fff001fedd8 = v3961;

    // 0x141627237: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x587ff7c3aa23daad;

    // 0x14162723e: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14162724b: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x141627256: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v4171;

    // 0x141627272: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4213;

    // 0x141627296: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4255;

    // 0x1416272a7: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0x38;
    *(uint8_t*)0x7fff001fedae = 0x39;
    *(uint8_t*)0x7fff001fedad = 0xa6;
    *(uint8_t*)0x7fff001fedac = 0xbf;
    *(uint8_t*)0x7fff001fedab = 0x96;
    *(uint8_t*)0x7fff001fedaa = 0x16;
    *(uint8_t*)0x7fff001feda9 = 0x7d;
    *(uint64_t*)0x7fff001feda8 = v2846;

    // 0x141627309: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4419;

    // 0x141627326: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x141627342: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v4489;

    // 0x1416273a4: mov dword ptr [rbp - 0x70], ecx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1416273b6: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416273bc: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x6cdb7f7;

    // 0x14162741e: cmp qword ptr [rbp - 0x68], r13
    *(bytes<0>*)<sym> = v4489;

    // 0x14162742b: cmp r13, r15
    *(bytes<0>*)<sym> = v4535;

    // 0x141627444: cmp r10d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141627452: test ecx, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141627467: cmp edi, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = 0x759cf25;

    // 0x141627575: cmp rsi, r9
    *(bytes<0>*)<sym> = v5090;

    // 0x14162757b: cmp r10, r9
    *(bytes<0>*)<sym> = v5255;

    // 0x141627596: cmp rdx, r8
    *(bytes<0>*)<sym> = v5271;

    // 0x14162759f: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1416275b7: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x65;
    *(uint8_t*)0x7fff001fedc6 = 0xf5;
    *(uint8_t*)0x7fff001fedc5 = 0x86;
    *(uint8_t*)0x7fff001fedc4 = 0x48;
    *(uint8_t*)0x7fff001fedc3 = 0x65;
    *(uint8_t*)0x7fff001fedc2 = 0x8a;
    *(uint8_t*)0x7fff001fedc1 = 0x29;
    *(uint64_t*)0x7fff001fedc0 = v5400;

    // 0x1416275ce: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x65;
    *(uint8_t*)0x7fff001fed9e = 0xf5;
    *(uint8_t*)0x7fff001fed9d = 0x86;
    *(uint8_t*)0x7fff001fed9c = 0x47;
    *(uint8_t*)0x7fff001fed9b = 0xe5;
    *(uint8_t*)0x7fff001fed9a = 0x8a;
    *(uint8_t*)0x7fff001fed99 = 0x29;
    *(uint64_t*)0x7fff001fed98 = v5419;

    // 0x1416275e3: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0x3a;
    *(uint8_t*)0x7fff001fed65 = 0xce;
    *(uint8_t*)0x7fff001fed64 = 0x79;
    *(uint8_t*)0x7fff001fed63 = 0x2e;
    *(uint8_t*)0x7fff001fed62 = 0xcd;
    *(uint8_t*)0x7fff001fed61 = 0xb7;
    *(uint64_t*)0x7fff001fed60 = v5021;

    // 0x1416275ed: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x35;
    *(uint8_t*)0x7fff001fedce = 0x3c;
    *(uint8_t*)0x7fff001fedcd = 0x1c;
    *(uint8_t*)0x7fff001fedcc = 0x1c;
    *(uint8_t*)0x7fff001fedcb = 0x4;
    *(uint8_t*)0x7fff001fedca = 0xf8;
    *(uint8_t*)0x7fff001fedc9 = 0xb;
    *(uint64_t*)0x7fff001fedc8 = v5471;

    // 0x141627602: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v5512;

    // 0x14162772f: cmp r9, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x14162773a: and ecx, esi
    *(bytes<0>*)<sym> = t412;

    // 0x14162773f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t413;
    *(uint8_t*)0x7fff001fee06 = t414;
    *(uint8_t*)0x7fff001fee05 = t415;
    *(uint8_t*)0x7fff001fee04 = t416;
    *(uint8_t*)0x7fff001fee03 = t417;
    *(uint8_t*)0x7fff001fee02 = t418;
    *(uint8_t*)0x7fff001fee01 = t419;
    *(uint64_t*)0x7fff001fee00 = v5877;

    // 0x1416277fc: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6092;

    // 0x141627856: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2f2312666ee945ef;

    // 0x14162786d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6216;

    // 0x14162792b: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6451;

    // 0x141627971: sete byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t420;
    *(uint8_t*)0x7fff001fee2e = t420;

    // 0x1416279b9: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = t421;
    *(uint32_t*)0x7fff001fed90 = t422;

    // 0x1416279d6: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6648;

    // 0x1416279e1: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6670;

    // 0x141627ab6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6923;

    // 0x141627ace: cmp r10, rcx
    *(bytes<0>*)<sym> = t423;

    // 0x141627ad5: mov dword ptr [rbp - 0x58], r9d
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint32_t*)0x7fff001fedd8 = t424;

    // 0x141627b12: cmp rbx, rcx
    *(bytes<0>*)<sym> = t425;

    // 0x141627b19: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t426;
    *(uint8_t*)0x7fff001fee2f = t426;

    // 0x141627b49: mov r14d, r9d
    *(bytes<0>*)<sym> = t424;

    // 0x141627b62: cmp rbx, rcx
    *(bytes<0>*)<sym> = t427;

    // 0x141627b69: mov dword ptr [rbp - 0x9c], r15d
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = t428;
    *(uint32_t*)0x7fff001fed94 = t429;

    // 0x141627ba8: mov qword ptr [rcx + rbx], r9
    *(uint8_t*)0x7fff001ff00f = 0x92;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xce;
    *(uint8_t*)0x7fff001ff00c = 0x79;
    *(uint8_t*)0x7fff001ff00b = 0x2e;
    *(uint8_t*)0x7fff001ff00a = 0xcd;
    *(uint8_t*)0x7fff001ff009 = 0xb7;
    *(uint64_t*)0x7fff001ff008 = v7192;

    // 0x141627bb6: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = t430;
    *(uint8_t*)0x7fff001fedd6 = t431;
    *(uint8_t*)0x7fff001fedd5 = t432;
    *(uint8_t*)0x7fff001fedd4 = t433;
    *(uint8_t*)0x7fff001fedd3 = t434;
    *(uint8_t*)0x7fff001fedd2 = t435;
    *(uint8_t*)0x7fff001fedd1 = t436;
    *(uint64_t*)0x7fff001fedd0 = v7216;

    // 0x141627bf4: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7306;

    // 0x141627bff: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t437;
    *(uint8_t*)0x7fff001fee1e = t438;
    *(uint8_t*)0x7fff001fee1d = t439;
    *(uint8_t*)0x7fff001fee1c = t440;
    *(uint8_t*)0x7fff001fee1b = t441;
    *(uint8_t*)0x7fff001fee1a = t442;
    *(uint8_t*)0x7fff001fee19 = t443;
    *(uint64_t*)0x7fff001fee18 = v7328;

    // 0x141627c2b: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t444;
    *(uint8_t*)0x7fff001fede6 = t445;
    *(uint8_t*)0x7fff001fede5 = t446;
    *(uint8_t*)0x7fff001fede4 = t447;
    *(uint8_t*)0x7fff001fede3 = t448;
    *(uint8_t*)0x7fff001fede2 = t449;
    *(uint8_t*)0x7fff001fede1 = t450;
    *(uint64_t*)0x7fff001fede0 = v7371;

    // 0x141627c44: mov ecx, r11d
    *(bytes<0>*)<sym> = t451;

    // 0x141627c47: and ecx, edi
    *(bytes<0>*)<sym> = t452;

    // 0x141627c49: add ecx, ecx
    *(bytes<0>*)<sym> = t453;

    // 0x141627c4b: lea eax, [r11 + rdi]
    *(bytes<0>*)<sym> = t454;

    // 0x141627c52: sub eax, ecx
    *(bytes<0>*)<sym> = t455;

    // 0x141627c62: and r8d, ecx
    *(bytes<0>*)<sym> = t456;

    // 0x141627c6d: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7476;

    // 0x141627c80: and r10d, r14d
    *(bytes<0>*)<sym> = t457;

    // 0x141627c83: and eax, r14d
    *(bytes<0>*)<sym> = t458;

    // 0x141627c94: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t459;

    // 0x141627c9d: cmp ebx, r10d
    *(bytes<0>*)<sym> = t460;

    // 0x141627ca7: cmp eax, r10d
    *(bytes<0>*)<sym> = t461;

    // 0x141627cae: add edx, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x141627cb3: and ebx, r14d
    *(bytes<0>*)<sym> = t463;

    // 0x141627cb6: sub edx, r8d
    *(bytes<0>*)<sym> = t464;

    // 0x141627cb9: sub edx, r13d
    *(bytes<0>*)<sym> = t465;

    // 0x141627cbf: and r10d, r14d
    *(bytes<0>*)<sym> = t466;

    // 0x141627ce2: cmp ecx, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x141627ce7: add esi, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x141627cea: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t469;

    // 0x141627cfa: cmp r10d, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x141627d00: add r8d, r13d
    *(bytes<0>*)<sym> = t471;

    // 0x141627d03: neg r8d
    *(bytes<0>*)<sym> = t472;

    // 0x141627d06: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t473;

    // 0x141627d2f: movzx eax, al
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x141627d87: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t476;
    *(uint8_t*)0x7fff001fee46 = t477;
    *(uint8_t*)0x7fff001fee45 = t478;
    *(uint8_t*)0x7fff001fee44 = t479;
    *(uint8_t*)0x7fff001fee43 = t480;
    *(uint8_t*)0x7fff001fee42 = t481;
    *(uint8_t*)0x7fff001fee41 = t482;
    *(uint64_t*)0x7fff001fee40 = v7955;

    // 0x141627d8b: mov qword ptr [r13 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
    *(uint64_t*)0x7fff001fee48 = v7945;

    // 0x141627de2: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
    *(uint64_t*)0x7fff001fee70 = v8068;

    // 0x141627e5a: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t497;
    *(uint8_t*)0x7fff001fef2e = t498;
    *(uint8_t*)0x7fff001fef2d = t499;
    *(uint8_t*)0x7fff001fef2c = t500;
    *(uint8_t*)0x7fff001fef2b = t501;
    *(uint8_t*)0x7fff001fef2a = t502;
    *(uint8_t*)0x7fff001fef29 = t503;
    *(uint64_t*)0x7fff001fef28 = v8232;

    // 0x141627e87: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t504;
    *(uint8_t*)0x7fff001fef36 = t505;
    *(uint8_t*)0x7fff001fef35 = t506;
    *(uint8_t*)0x7fff001fef34 = t507;
    *(uint8_t*)0x7fff001fef33 = t508;
    *(uint8_t*)0x7fff001fef32 = t509;
    *(uint8_t*)0x7fff001fef31 = t510;
    *(uint64_t*)0x7fff001fef30 = v8289;

    // 0x141627ede: mov eax, r11d
    *(bytes<0>*)<sym> = t511;

    // 0x141627ee8: movzx edi, al
    *(bytes<0>*)<sym> = t512;
    *(bytes<0>*)<sym> = t513;

    // 0x141627eeb: mov r9d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t422;

    // 0x141627ef2: and edi, r9d
    *(bytes<0>*)<sym> = t514;

    // 0x141627ef5: or edi, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x141627efb: and edi, r8d
    *(bytes<0>*)<sym> = t516;

    // 0x141627f08: mov qword ptr [r13 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t517;
    *(uint8_t*)0x7fff001fef3e = t518;
    *(uint8_t*)0x7fff001fef3d = t519;
    *(uint8_t*)0x7fff001fef3c = t520;
    *(uint8_t*)0x7fff001fef3b = t521;
    *(uint8_t*)0x7fff001fef3a = t522;
    *(uint8_t*)0x7fff001fef39 = t523;
    *(uint64_t*)0x7fff001fef38 = v8427;

    // 0x141627f24: mov qword ptr [r13 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v8462;

    // 0x141627f3c: mov qword ptr [r13 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t531;
    *(uint8_t*)0x7fff001fef96 = t532;
    *(uint8_t*)0x7fff001fef95 = t533;
    *(uint8_t*)0x7fff001fef94 = t534;
    *(uint8_t*)0x7fff001fef93 = t535;
    *(uint8_t*)0x7fff001fef92 = t536;
    *(uint8_t*)0x7fff001fef91 = t537;
    *(uint64_t*)0x7fff001fef90 = v8495;

    // 0x141627f75: mov eax, dword ptr [rbp - 0x9c]
    *(bytes<0>*)<sym> = t429;

    // 0x141627f88: mov eax, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t424;

    // 0x141627f99: movzx edx, r9b
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x141627f9d: and r11d, edx
    *(bytes<0>*)<sym> = t540;

    // 0x141627fa0: or r11d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x141627fa3: and r11d, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x141627fc4: mov qword ptr [r13 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t543;
    *(uint8_t*)0x7fff001fefae = t544;
    *(uint8_t*)0x7fff001fefad = t545;
    *(uint8_t*)0x7fff001fefac = t546;
    *(uint8_t*)0x7fff001fefab = t547;
    *(uint8_t*)0x7fff001fefaa = t548;
    *(uint8_t*)0x7fff001fefa9 = t549;
    *(uint64_t*)0x7fff001fefa8 = v8671;

    // 0x141627fcb: mov qword ptr [r13 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t550;
    *(uint8_t*)0x7fff001fefa6 = t551;
    *(uint8_t*)0x7fff001fefa5 = t552;
    *(uint8_t*)0x7fff001fefa4 = t553;
    *(uint8_t*)0x7fff001fefa3 = t554;
    *(uint8_t*)0x7fff001fefa2 = t555;
    *(uint8_t*)0x7fff001fefa1 = t556;
    *(uint64_t*)0x7fff001fefa0 = v8663;

    // 0x14162802d: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t557;
    *(uint8_t*)0x7fff001fefb6 = t558;
    *(uint8_t*)0x7fff001fefb5 = t559;
    *(uint8_t*)0x7fff001fefb4 = t560;
    *(uint8_t*)0x7fff001fefb3 = t561;
    *(uint8_t*)0x7fff001fefb2 = t562;
    *(uint8_t*)0x7fff001fefb1 = t563;
    *(uint64_t*)0x7fff001fefb0 = v8788;

    // 0x141628084: mov qword ptr [r13 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xdc;
    *(uint8_t*)0x7fff001fefde = 0x56;
    *(uint8_t*)0x7fff001fefdd = 0xb4;
    *(uint8_t*)0x7fff001fefdc = 0x4c;
    *(uint8_t*)0x7fff001fefdb = 0x89;
    *(uint8_t*)0x7fff001fefda = 0x86;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint64_t*)0x7fff001fefd8 = v8863;

    // 0x14041b5a7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xb5;
    *(uint64_t*)0x7fff001fee38 = 0x14041b5ac;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t564;

    // 0x14041b5b4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xb5;
    *(uint64_t*)0x7fff001feff8 = 0x14041b5b8;

    // 0x923ace792ecdb7f7: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t565;
    *(uint8_t*)0x923ace792ecdb7f7 = t565;

    // 0x923ace792ecdb7f9: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t566;
    *(uint8_t*)0x923ace792ecdb7f7 = t566;

    // 0x923ace792ecdb7fb: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t567;
    *(uint8_t*)0x923ace792ecdb7f7 = t567;

    // 0x923ace792ecdb7fd: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t568;
    *(uint8_t*)0x923ace792ecdb7f7 = t568;

    // 0x923ace792ecdb7ff: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t569;
    *(uint8_t*)0x923ace792ecdb7f7 = t569;

    // 0x923ace792ecdb801: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t570;
    *(uint8_t*)0x923ace792ecdb7f7 = t570;

    // 0x923ace792ecdb803: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t571;
    *(uint8_t*)0x923ace792ecdb7f7 = t571;

    // 0x923ace792ecdb805: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t572;
    *(uint8_t*)0x923ace792ecdb7f7 = t572;

    // 0x923ace792ecdb807: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t573;
    *(uint8_t*)0x923ace792ecdb7f7 = t573;

    // 0x923ace792ecdb809: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t574;
    *(uint8_t*)0x923ace792ecdb7f7 = t574;

    // 0x923ace792ecdb80b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t575;
    *(uint8_t*)0x923ace792ecdb7f7 = t575;

    // 0x923ace792ecdb80d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t576;
    *(uint8_t*)0x923ace792ecdb7f7 = t576;

    // 0x923ace792ecdb80f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t577;
    *(uint8_t*)0x923ace792ecdb7f7 = t577;

    // 0x923ace792ecdb811: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t578;
    *(uint8_t*)0x923ace792ecdb7f7 = t578;

    // 0x923ace792ecdb813: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t579;
    *(uint8_t*)0x923ace792ecdb7f7 = t579;

    // 0x923ace792ecdb815: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t580;
    *(uint8_t*)0x923ace792ecdb7f7 = t580;

    // 0x923ace792ecdb817: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t581;
    *(uint8_t*)0x923ace792ecdb7f7 = t581;

    // 0x923ace792ecdb819: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t582;
    *(uint8_t*)0x923ace792ecdb7f7 = t582;

    // 0x923ace792ecdb81b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t583;
    *(uint8_t*)0x923ace792ecdb7f7 = t583;

    // 0x923ace792ecdb81d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t584;
    *(uint8_t*)0x923ace792ecdb7f7 = t584;

    // 0x923ace792ecdb81f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t585;
    *(uint8_t*)0x923ace792ecdb7f7 = t585;

    // 0x923ace792ecdb821: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t586;
    *(uint8_t*)0x923ace792ecdb7f7 = t586;

    // 0x923ace792ecdb823: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t587;
    *(uint8_t*)0x923ace792ecdb7f7 = t587;

    // 0x923ace792ecdb825: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t588;
    *(uint8_t*)0x923ace792ecdb7f7 = t588;

    // 0x923ace792ecdb827: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t589;
    *(uint8_t*)0x923ace792ecdb7f7 = t589;

    // 0x923ace792ecdb829: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t590;
    *(uint8_t*)0x923ace792ecdb7f7 = t590;

    // 0x923ace792ecdb82b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t591;
    *(uint8_t*)0x923ace792ecdb7f7 = t591;

    // 0x923ace792ecdb82d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t592;
    *(uint8_t*)0x923ace792ecdb7f7 = t592;

    // 0x923ace792ecdb82f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t593;
    *(uint8_t*)0x923ace792ecdb7f7 = t593;

    // 0x923ace792ecdb831: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t594;
    *(uint8_t*)0x923ace792ecdb7f7 = t594;

    // 0x923ace792ecdb833: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t595;
    *(uint8_t*)0x923ace792ecdb7f7 = t595;

    // 0x923ace792ecdb835: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t596;
    *(uint8_t*)0x923ace792ecdb7f7 = t596;

    // 0x923ace792ecdb837: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t597;
    *(uint8_t*)0x923ace792ecdb7f7 = t597;

    // 0x923ace792ecdb839: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t598;
    *(uint8_t*)0x923ace792ecdb7f7 = t598;

    // 0x923ace792ecdb83b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t599;
    *(uint8_t*)0x923ace792ecdb7f7 = t599;

    // 0x923ace792ecdb83d: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t600;
    *(uint8_t*)0x923ace792ecdb7f7 = t600;

    // 0x923ace792ecdb83f: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t601;
    *(uint8_t*)0x923ace792ecdb7f7 = t601;

    // 0x923ace792ecdb841: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t602;
    *(uint8_t*)0x923ace792ecdb7f7 = t602;

    // 0x923ace792ecdb843: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t603;
    *(uint8_t*)0x923ace792ecdb7f7 = t603;

    // 0x923ace792ecdb845: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t604;
    *(uint8_t*)0x923ace792ecdb7f7 = t604;

    // 0x923ace792ecdb847: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t605;
    *(uint8_t*)0x923ace792ecdb7f7 = t605;

    // 0x923ace792ecdb849: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t606;
    *(uint8_t*)0x923ace792ecdb7f7 = t606;

    // 0x923ace792ecdb84b: add byte ptr [rax], al
    *(uint8_t*)0x923ace792ecdb7f7 = t607;
    *(uint8_t*)0x923ace792ecdb7f7 = t607;
```
