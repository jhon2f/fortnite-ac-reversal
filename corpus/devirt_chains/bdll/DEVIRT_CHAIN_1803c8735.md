# Devirtualized pseudocode — chain bdll_1803c8735

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803c8735` |
| seed | `0xd6621846aa4c45be` |
| insns_emulated | `4000` |
| expected_insns | `1824` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xa885160234277fff` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1708 |
| raw mem_writes | 6132 |
| stmts after lifting | 3772 |
| constant-only writes before fold | 2115 |
| constant-only writes after fold  | 2115 |
| byte-stores coalesced | 206 |
| stmts killed by DCE | 1463 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.89 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7c7a23010986480e
   rdx = 0x23e0
   r12 = 0x600000000400
   r13 = 0x23e0
   rsp = 0x7fff001feef8
   rip = 0xa885160234278001
```

## CSE common sub-expressions

```
    t1 = (v2882 - v2818)
    t2 = (v2892 - v2873)
    t3 = (v2915 + v2907)
    t4 = (v2873 + v2818)
    t5 = (v2964 + v2956)
    t6 = (v2956 + v2055)
    t7 = (v3121 - v3114)
    t8 = (v3123 + v3144)
    t9 = (v3158 + v2818)
   t10 = (v3160 + v3131)
   t11 = zext<?>(v3191)
   t12 = zext<?>(v3194)
   t13 = zext<?>(v3209)
   t14 = zext<?>(v3212)
   t15 = (v3220 >> 0x1f)
   t16 = zext<?>(v3242)
   t17 = zext<?>(v3256)
   t18 = concat(0x0, ((v3280 == 1) ? 0x1 : 0x0))
   t19 = zext<?>(v3288)
   t20 = (v3291 << 0x1f)
   t21 = (v3213 | v3293)
   t22 = (v3307 >> 0x3e)
   t23 = concat(extract<63:8>(v3289), ((v3332 == 1) ? 0x1 : 0x0))
   t24 = concat(0x0, (((v3280 == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)))
   t25 = concat(0x0, ((((v3280 == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3309)))
   t26 = zext<?>(v3352)
   t27 = (v3353 << 0x3e)
   t28 = (v3300 & v3362)
   t29 = (v3364 - v2880)
   t30 = (v3371 + v3355)
   t31 = (v4376 - v4093)
   t32 = (v4378 - v3114)
   t33 = (v4397 + v4405)
   t34 = (v5097 + v3168)
   t35 = (v5181 - v5172)
   t36 = (v5191 + v5183)
   t37 = (v5172 + v5205)
   t38 = (v5290 - v5283)
   t39 = (v5300 + v5205)
   t40 = (v5302 + v5283)
   t41 = (v5318 - v5283)
   t42 = (v5292 + v5328)
   t43 = (v5320 + v5328)
   t44 = (v6149 + v5310)
   t45 = (v7203 ^ v7199)
   t46 = (v7205 * v7199)
   t47 = (v7216 >> 0x3c)
   t48 = (v7225 >> 0x20)
   t49 = (v7227 >> (zext<64>(extract<7:0>(v7218)) & 0x3f))
   t50 = (v7234 ^ v7212)
   t51 = (v7250 ^ v7248)
   t52 = (v7252 * v7248)
   t53 = (v7263 >> 0x3c)
   t54 = (v7272 >> 0x20)
   t55 = (v7274 >> (zext<64>(extract<7:0>(v7265)) & 0x3f))
   t56 = (v7241 * v7199)
   t57 = (v7281 ^ v7259)
   t58 = (v7292 * v7248)
   t59 = (v7288 ^ v7299)
   t60 = concat(0x0, ((v7362 == 1) ? 0x1 : 0x0))
   t61 = (v7379 ^ v7377)
   t62 = (v7383 * v7377)
   t63 = (v7394 >> 0x3c)
   t64 = (v7403 >> 0x20)
   t65 = (v7405 >> (zext<64>(extract<7:0>(v7396)) & 0x3f))
   t66 = concat(extract<63:8>(v7396), 0x18)
   t67 = (v7412 ^ v7390)
   t68 = (v7446 * v7377)
   t69 = (v7453 ^ v7299)
   t70 = concat(0xf6465295b123b9, ((v7472 == 1) ? 0x1 : 0x0))
   t71 = (v7482 ^ v7480)
   t72 = (v7484 * v7480)
   t73 = (v7495 >> 0x3c)
   t74 = (v7504 >> 0x20)
   t75 = (v7506 >> (zext<64>(extract<7:0>(v7497)) & 0x3f))
   t76 = (v7513 ^ v7491)
   t77 = (v7533 * v7480)
   t78 = zext<?>(v7544)
   t79 = concat(extract<63:8>(v7545), (((v7362 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)))
   t80 = concat(extract<63:8>(v7545), 0x0)
   t81 = (v7540 ^ v7299)
   t82 = concat(0x0, ((v7583 == 1) ? 0x1 : 0x0))
   t83 = (v7589 ^ v7587)
   t84 = (v7591 * v7587)
   t85 = (v7602 >> 0x3c)
   t86 = (v7611 >> 0x20)
   t87 = (v7613 >> (zext<64>(extract<7:0>(v7604)) & 0x3f))
   t88 = (v7620 ^ v7598)
   t89 = (v7627 * v7587)
   t90 = (v7634 ^ v7299)
   t91 = (v7679 + v7671)
   t92 = (v7810 + v7814)
   t93 = zext<?>(v7835)
   t94 = zext<?>(v7840)
   t95 = zext<?>(v7858)
   t96 = (v7859 << 0x1f)
   t97 = (v7841 | v7869)
   t98 = zext<?>(v7883)
   t99 = zext<?>(v7903)
  t100 = concat(extract<63:8>(v7904), (extract<7:0>(v7901) + zext<?>(v7895)))
  t101 = zext<?>(v7915)
  t102 = (v7916 << 0x3e)
  t103 = (v7876 & v7925)
  t104 = (v7927 | v7918)
  t105 = (v7941 - v7943)
  t106 = (v7959 - v7943)
  t107 = (v8039 - v8032)
  t108 = (v8049 + v8041)
  t109 = (v8061 + v8069)
  t110 = (v8081 + v7814)
  t111 = (v7934 - v8221)
  t112 = zext<?>(v8245)
  t113 = zext<?>(v8254)
  t114 = concat(0x0, (((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v8288)
  t116 = zext<?>(v8299)
  t117 = zext<?>(v8308)
  t118 = (v8300 << 0x1f)
  t119 = (v8255 | v8316)
  t120 = concat(0x0, (0x1 + v3324))
  t121 = concat(extract<63:8>(v8073), (((~(v8347) & ~(v8351)) == 1) ? 0x1 : 0x0))
  t122 = concat(extract<63:8>(v8289), ((v8423 == 1) ? 0x1 : 0x0))
  t123 = concat(0x0, ((((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0) & ((v8423 == 1) ? 0x1 : 0x0)))
  t124 = concat(0x0, (((((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0) & ((v8423 == 1) ? 0x1 : 0x0)) | (((~(v8347) & ~(v8351)) == 1) ? 0x1 : 0x0)))
  t125 = concat(0x0, ((((((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0) & ((v8423 == 1) ? 0x1 : 0x0)) | (((~(v8347) & ~(v8351)) == 1) ? 0x1 : 0x0)) + (0x1 + v3324)))
  t126 = (v8323 & v8449)
  t127 = zext<?>(v8459)
  t128 = (v8460 << 0x3e)
  t129 = (v8451 - v8235)
  t130 = (v8469 + v8462)
  t131 = (v8708 & 0xffffffffffffff00)
  t132 = (v8706 - v8717)
  t133 = (v8762 + v8717)
  t134 = concat(0x0, (((v7583 == 1) ? 0x1 : 0x0) & ((v7472 == 1) ? 0x1 : 0x0)))
  t135 = (v10374 ^ v10370)
  t136 = (v10376 * v10370)
  t137 = (v10387 >> 0x3c)
  t138 = (v10396 >> 0x20)
  t139 = (v10398 >> (zext<64>(extract<7:0>(v10389)) & 0x3f))
  t140 = (v10405 ^ v10383)
  t141 = (v10421 ^ v10419)
  t142 = (v10423 * v10419)
  t143 = (v10434 >> 0x3c)
  t144 = (v10443 >> 0x20)
  t145 = (v10445 >> (zext<64>(extract<7:0>(v10436)) & 0x3f))
  t146 = (v10412 * v10370)
  t147 = (v10452 ^ v10430)
  t148 = (v10463 * v10419)
  t149 = (v10459 ^ v10470)
  t150 = (v10483 ^ v10481)
  t151 = (v10485 * v10481)
  t152 = (v10496 >> 0x3c)
  t153 = (v10505 >> 0x20)
  t154 = (v10507 >> (zext<64>(extract<7:0>(v10498)) & 0x3f))
  t155 = (v10521 ^ v10474)
  t156 = (v10514 ^ v10492)
  t157 = (v10530 * v10481)
  t158 = (v10537 ^ v10470)
  t159 = (v10548 ^ v10541)
  t160 = (v10550 | v10523)
  t161 = (v10566 ^ v10564)
  t162 = (v10568 * v10564)
  t163 = (v10579 >> 0x3c)
  t164 = (v10588 >> 0x20)
  t165 = (v10590 >> (zext<64>(extract<7:0>(v10581)) & 0x3f))
  t166 = (v10597 ^ v10575)
  t167 = (v10604 * v10564)
  t168 = (v10611 ^ v10470)
  t169 = (v10622 ^ v10615)
  t170 = (v10624 | v10557)
  t171 = concat(0x0, ((v10689 == 1) ? 0x1 : 0x0))
  t172 = (v10717 ^ v10715)
  t173 = (v10719 * v10715)
  t174 = (v10730 >> 0x3c)
  t175 = (v10739 >> 0x20)
  t176 = (v10741 >> (zext<64>(extract<7:0>(v10732)) & 0x3f))
  t177 = (v10748 ^ v10726)
  t178 = (v10755 * v10715)
  t179 = (v10762 ^ v10470)
  t180 = (v10802 + v10794)
  t181 = (v10898 ^ v10896)
  t182 = (v10900 * v10896)
  t183 = (v10911 >> 0x3c)
  t184 = (v10920 >> 0x20)
  t185 = (v10922 >> (zext<64>(extract<7:0>(v10913)) & 0x3f))
  t186 = (v10938 ^ v10936)
  t187 = (v10940 * v10936)
  t188 = (v10951 >> 0x3c)
  t189 = (v10960 >> 0x20)
  t190 = (v10962 >> (zext<64>(extract<7:0>(v10953)) & 0x3f))
  t191 = (v10929 ^ v10907)
  t192 = (v10976 * v10896)
  t193 = (v10969 ^ v10947)
  t194 = (v10987 * v10936)
  t195 = (v10994 ^ v10983)
  t196 = (v11005 ^ v10998)
  t197 = (v11016 ^ v11014)
  t198 = (v11018 * v11014)
  t199 = (v11029 >> 0x3c)
  t200 = (v11038 >> 0x20)
  t201 = (v11040 >> (zext<64>(extract<7:0>(v11031)) & 0x3f))
  t202 = (v11047 ^ v11025)
  t203 = (v11054 * v11014)
  t204 = (v11061 ^ v10983)
  t205 = (v11072 ^ v11065)
  t206 = (v11074 | v11007)
  t207 = concat(0xcd257496326da9, ((v11103 == 1) ? 0x1 : 0x0))
  t208 = (v11127 ^ v11114)
  t209 = (v11129 * v11114)
  t210 = (v11140 >> 0x3c)
  t211 = (v11149 >> 0x20)
  t212 = (v11151 >> (zext<64>(extract<7:0>(v11142)) & 0x3f))
  t213 = (v11158 ^ v11136)
  t214 = (v11165 * v11114)
  t215 = (v11172 ^ v10983)
  t216 = concat(0x0, ((v11198 == 1) ? 0x1 : 0x0))
  t217 = (v11219 ^ v11217)
  t218 = (v11221 * v11217)
  t219 = (v11232 >> 0x3c)
  t220 = (v11241 >> 0x20)
  t221 = (v11243 >> (zext<64>(extract<7:0>(v11234)) & 0x3f))
  t222 = (v11250 ^ v11228)
  t223 = (v11266 * v11217)
  t224 = (v11273 ^ v10983)
  t225 = (v11321 + v11313)
  t226 = (v11394 & v11404)
  t227 = (v11429 >> 0x29)
  t228 = zext<?>(v11440)
  t229 = zext<?>(v11456)
  t230 = zext<?>(v11480)
  t231 = (v11481 << 0x29)
  t232 = (v11383 - v11496)
  t233 = (v11620 - v11503)
  t234 = (v11682 - v11684)
  t235 = (v11731 - v11503)
  t236 = (v11773 - v11766)
  t237 = (v11783 + v11775)
  t238 = (v11828 - v11826)
  t239 = zext<?>(v11863)
  t240 = (v11866 - v11864)
  t241 = (v11899 - v11861)
  t242 = (v11932 - v11684)
  t243 = zext<?>(v11983)
  t244 = (v12033 - v11981)
  t245 = (v12074 - v12066)
  t246 = (v12084 + v12076)
  t247 = (v12127 + v10766)
  t248 = (v12237 + v11277)
  t249 = concat(extract<63:8>(v12414), 0x1)
  t250 = (v12386 * v12572)
  t251 = (v12578 >> 0x20)
  t252 = (v12587 >> 0x3c)
  t253 = (v12580 >> (zext<64>(extract<7:0>(v12589)) & 0x3f))
  t254 = (v12596 ^ v12574)
  t255 = (v12603 * v12572)
  t256 = (v12610 ^ v12562)
  t257 = (0x23e0 + v12628)
  t258 = (v12651 * v12614)
  t259 = (v12657 ^ v12562)
  t260 = (v12659 ^ v12653)
  t261 = (v12673 * v12614)
  t262 = (v12679 - v12675)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2050)
  t271 = extract<55:48>(v2050)
  t272 = extract<47:40>(v2050)
  t273 = extract<39:32>(v2050)
  t274 = extract<31:24>(v2050)
  t275 = extract<23:16>(v2050)
  t276 = extract<15:8>(v2050)
  t277 = extract<63:56>(v2056)
  t278 = extract<55:48>(v2056)
  t279 = extract<47:40>(v2056)
  t280 = extract<39:32>(v2056)
  t281 = extract<31:24>(v2056)
  t282 = extract<23:16>(v2056)
  t283 = extract<15:8>(v2056)
  t284 = extract<63:56>(v2048)
  t285 = extract<55:48>(v2048)
  t286 = extract<47:40>(v2048)
  t287 = extract<39:32>(v2048)
  t288 = extract<31:24>(v2048)
  t289 = extract<23:16>(v2048)
  t290 = extract<15:8>(v2048)
  t291 = extract<63:56>(v2049)
  t292 = extract<55:48>(v2049)
  t293 = extract<47:40>(v2049)
  t294 = extract<39:32>(v2049)
  t295 = extract<31:24>(v2049)
  t296 = extract<23:16>(v2049)
  t297 = extract<15:8>(v2049)
  t298 = extract<63:56>(v2055)
  t299 = extract<55:48>(v2055)
  t300 = extract<47:40>(v2055)
  t301 = extract<39:32>(v2055)
  t302 = extract<31:24>(v2055)
  t303 = extract<23:16>(v2055)
  t304 = extract<15:8>(v2055)
  t305 = extract<63:56>(v2054)
  t306 = extract<55:48>(v2054)
  t307 = extract<47:40>(v2054)
  t308 = extract<39:32>(v2054)
  t309 = extract<31:24>(v2054)
  t310 = extract<23:16>(v2054)
  t311 = extract<15:8>(v2054)
  t312 = extract<63:56>(v2051)
  t313 = extract<55:48>(v2051)
  t314 = extract<47:40>(v2051)
  t315 = extract<39:32>(v2051)
  t316 = extract<31:24>(v2051)
  t317 = extract<23:16>(v2051)
  t318 = extract<15:8>(v2051)
  t319 = extract<63:56>(v2247)
  t320 = extract<55:48>(v2247)
  t321 = extract<47:40>(v2247)
  t322 = extract<39:32>(v2247)
  t323 = extract<31:24>(v2247)
  t324 = extract<23:16>(v2247)
  t325 = extract<15:8>(v2247)
  t326 = extract<63:56>(v2058)
  t327 = extract<55:48>(v2058)
  t328 = extract<47:40>(v2058)
  t329 = extract<39:32>(v2058)
  t330 = extract<31:24>(v2058)
  t331 = extract<23:16>(v2058)
  t332 = extract<15:8>(v2058)
  t333 = extract<63:56>(v2053)
  t334 = extract<55:48>(v2053)
  t335 = extract<47:40>(v2053)
  t336 = extract<39:32>(v2053)
  t337 = extract<31:24>(v2053)
  t338 = extract<23:16>(v2053)
  t339 = extract<15:8>(v2053)
  t340 = extract<63:56>(v2057)
  t341 = extract<55:48>(v2057)
  t342 = extract<47:40>(v2057)
  t343 = extract<39:32>(v2057)
  t344 = extract<31:24>(v2057)
  t345 = extract<23:16>(v2057)
  t346 = extract<15:8>(v2057)
  t347 = extract<63:56>(v2884)
  t348 = extract<55:48>(v2884)
  t349 = extract<47:40>(v2884)
  t350 = extract<39:32>(v2884)
  t351 = extract<31:24>(v2884)
  t352 = extract<23:16>(v2884)
  t353 = extract<15:8>(v2884)
  t354 = extract<63:56>(v2966)
  t355 = extract<55:48>(v2966)
  t356 = extract<47:40>(v2966)
  t357 = extract<39:32>(v2966)
  t358 = extract<31:24>(v2966)
  t359 = extract<23:16>(v2966)
  t360 = extract<15:8>(v2966)
  t361 = extract<63:56>(v2985)
  t362 = extract<55:48>(v2985)
  t363 = extract<47:40>(v2985)
  t364 = extract<39:32>(v2985)
  t365 = extract<31:24>(v2985)
  t366 = extract<23:16>(v2985)
  t367 = extract<15:8>(v2985)
  t368 = extract<63:56>(v3004)
  t369 = extract<55:48>(v3004)
  t370 = extract<47:40>(v3004)
  t371 = extract<39:32>(v3004)
  t372 = extract<31:24>(v3004)
  t373 = extract<23:16>(v3004)
  t374 = extract<15:8>(v3004)
  t375 = extract<63:56>(v3017)
  t376 = extract<55:48>(v3017)
  t377 = extract<47:40>(v3017)
  t378 = extract<39:32>(v3017)
  t379 = extract<31:24>(v3017)
  t380 = extract<23:16>(v3017)
  t381 = extract<15:8>(v3017)
  t382 = extract<63:56>(v3032)
  t383 = extract<55:48>(v3032)
  t384 = extract<47:40>(v3032)
  t385 = extract<39:32>(v3032)
  t386 = extract<31:24>(v3032)
  t387 = extract<23:16>(v3032)
  t388 = extract<15:8>(v3032)
  t389 = extract<63:56>(v3058)
  t390 = extract<55:48>(v3058)
  t391 = extract<47:40>(v3058)
  t392 = extract<39:32>(v3058)
  t393 = extract<31:24>(v3058)
  t394 = extract<23:16>(v3058)
  t395 = extract<15:8>(v3058)
  t396 = extract<63:56>(v3168)
  t397 = extract<55:48>(v3168)
  t398 = extract<47:40>(v3168)
  t399 = extract<39:32>(v3168)
  t400 = extract<31:24>(v3168)
  t401 = extract<23:16>(v3168)
  t402 = extract<15:8>(v3168)
  t403 = extract<31:0>(v2818)
  t404 = (v3191 & 0x7fffffff)
  t405 = extract<31:24>(v3194)
  t406 = extract<23:16>(v3194)
  t407 = extract<15:8>(v3194)
  t408 = extract<7:0>(v3194)
  t409 = extract<31:0>((0x10 + v2818))
  t410 = (v3209 & 0x7fffffff)
  t411 = extract<63:56>(v2818)
  t412 = extract<55:48>(v2818)
  t413 = extract<47:40>(v2818)
  t414 = extract<39:32>(v2818)
  t415 = extract<31:24>(v2818)
  t416 = extract<23:16>(v2818)
  t417 = extract<15:8>(v2818)
  t418 = extract<31:0>(v3235)
  t419 = extract<63:56>(v3235)
  t420 = extract<55:48>(v3235)
  t421 = extract<47:40>(v3235)
  t422 = extract<39:32>(v3235)
  t423 = extract<31:24>(v3235)
  t424 = extract<23:16>(v3235)
  t425 = extract<15:8>(v3235)
  t426 = (v3242 & 0x7fffffff)
  t427 = extract<31:24>(v3256)
  t428 = extract<23:16>(v3256)
  t429 = extract<15:8>(v3256)
  t430 = (v3212 - 0x10)
  t431 = extract<31:0>((v3286 + v3235))
  t432 = extract<63:56>(v3309)
  t433 = extract<55:48>(v3309)
  t434 = extract<47:40>(v3309)
  t435 = extract<39:32>(v3309)
  t436 = extract<31:24>(v3309)
  t437 = extract<23:16>(v3309)
  t438 = extract<15:8>(v3309)
  t439 = (v3288 & 0x7fffffff)
  t440 = ((((v3280 == 1) ? 0x1 : 0x0) & ((v3332 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3309))
  t441 = zext<?>(v3351)
  t442 = extract<63:56>(v4093)
  t443 = extract<55:48>(v4093)
  t444 = extract<47:40>(v4093)
  t445 = extract<39:32>(v4093)
  t446 = extract<31:24>(v4093)
  t447 = extract<23:16>(v4093)
  t448 = extract<15:8>(v4093)
  t449 = extract<63:56>(v4378)
  t450 = extract<55:48>(v4378)
  t451 = extract<47:40>(v4378)
  t452 = extract<39:32>(v4378)
  t453 = extract<31:24>(v4378)
  t454 = extract<23:16>(v4378)
  t455 = extract<15:8>(v4378)
  t456 = extract<63:56>(v5338)
  t457 = extract<55:48>(v5338)
  t458 = extract<47:40>(v5338)
  t459 = extract<39:32>(v5338)
  t460 = extract<31:24>(v5338)
  t461 = extract<23:16>(v5338)
  t462 = extract<15:8>(v5338)
  t463 = extract<63:56>(v6186)
  t464 = extract<55:48>(v6186)
  t465 = extract<47:40>(v6186)
  t466 = extract<39:32>(v6186)
  t467 = extract<31:24>(v6186)
  t468 = extract<23:16>(v6186)
  t469 = extract<15:8>(v6186)
  t470 = (v7340 - v7347)
  t471 = (v7457 - v7464)
  t472 = ((v7472 == 1) ? 0x1 : 0x0)
  t473 = extract<31:0>(v7364)
  t474 = (v7561 - v7568)
  t475 = extract<63:56>(v7816)
  t476 = extract<55:48>(v7816)
  t477 = extract<47:40>(v7816)
  t478 = extract<39:32>(v7816)
  t479 = extract<31:24>(v7816)
  t480 = extract<23:16>(v7816)
  t481 = extract<15:8>(v7816)
  t482 = extract<31:0>((0x50 + v7381))
  t483 = (v7835 & 0x7fffffff)
  t484 = (v7840 - v3194)
  t485 = (extract<31:0>(v7856) + zext<?>(v7850))
  t486 = (v7858 & 0x7fffffff)
  t487 = (v7883 - v3256)
  t488 = extract<31:0>(v7901)
  t489 = (extract<7:0>(v7901) + zext<?>(v7895))
  t490 = zext<?>(v7914)
  t491 = extract<63:56>(v8011)
  t492 = extract<55:48>(v8011)
  t493 = extract<47:40>(v8011)
  t494 = extract<39:32>(v8011)
  t495 = extract<31:24>(v8011)
  t496 = extract<23:16>(v8011)
  t497 = extract<15:8>(v8011)
  t498 = (extract<31:0>(v8243) + 0xdb7d13f7)
  t499 = (v8245 & 0x7fffffff)
  t500 = (v3194 - v8254)
  t501 = (0x90555d6b + extract<31:0>(v8286))
  t502 = (extract<31:0>(v8297) + v8288)
  t503 = (0x7fffffff & v8299)
  t504 = (v3256 - v8308)
  t505 = extract<63:56>(v8368)
  t506 = extract<55:48>(v8368)
  t507 = extract<47:40>(v8368)
  t508 = extract<39:32>(v8368)
  t509 = extract<31:24>(v8368)
  t510 = extract<23:16>(v8368)
  t511 = extract<15:8>(v8368)
  t512 = extract<63:56>(v8381)
  t513 = extract<55:48>(v8381)
  t514 = extract<47:40>(v8381)
  t515 = extract<39:32>(v8381)
  t516 = extract<31:24>(v8381)
  t517 = extract<23:16>(v8381)
  t518 = extract<15:8>(v8381)
  t519 = extract<63:56>(v8073)
  t520 = extract<55:48>(v8073)
  t521 = extract<47:40>(v8073)
  t522 = extract<39:32>(v8073)
  t523 = extract<31:24>(v8073)
  t524 = extract<23:16>(v8073)
  t525 = extract<15:8>(v8073)
  t526 = extract<63:56>(v8085)
  t527 = extract<55:48>(v8085)
  t528 = extract<47:40>(v8085)
  t529 = extract<39:32>(v8085)
  t530 = extract<31:24>(v8085)
  t531 = extract<23:16>(v8085)
  t532 = extract<15:8>(v8085)
  t533 = (v8288 & 0x7fffffff)
  t534 = ((((((~(v8280) & ~(v8284)) == 1) ? 0x1 : 0x0) & ((v8423 == 1) ? 0x1 : 0x0)) | (((~(v8347) & ~(v8351)) == 1) ? 0x1 : 0x0)) + (0x1 + v3324))
  t535 = zext<?>(v8458)
  t536 = extract<63:56>(v8517)
  t537 = extract<55:48>(v8517)
  t538 = extract<47:40>(v8517)
  t539 = extract<39:32>(v8517)
  t540 = extract<31:24>(v8517)
  t541 = extract<23:16>(v8517)
  t542 = extract<15:8>(v8517)
  t543 = extract<63:56>(v8766)
  t544 = extract<55:48>(v8766)
  t545 = extract<47:40>(v8766)
  t546 = extract<39:32>(v8766)
  t547 = extract<31:24>(v8766)
  t548 = extract<23:16>(v8766)
  t549 = extract<15:8>(v8766)
  t550 = extract<63:56>(v9112)
  t551 = extract<55:48>(v9112)
  t552 = extract<47:40>(v9112)
  t553 = extract<39:32>(v9112)
  t554 = extract<31:24>(v9112)
  t555 = extract<23:16>(v9112)
  t556 = extract<15:8>(v9112)
  t557 = extract<63:56>(v9152)
  t558 = extract<55:48>(v9152)
  t559 = extract<47:40>(v9152)
  t560 = extract<39:32>(v9152)
  t561 = extract<31:24>(v9152)
  t562 = extract<23:16>(v9152)
  t563 = extract<15:8>(v9152)
  t564 = extract<63:56>(v9165)
  t565 = extract<55:48>(v9165)
  t566 = extract<47:40>(v9165)
  t567 = extract<39:32>(v9165)
  t568 = extract<31:24>(v9165)
  t569 = extract<23:16>(v9165)
  t570 = extract<15:8>(v9165)
  t571 = extract<63:56>(v9191)
  t572 = extract<55:48>(v9191)
  t573 = extract<47:40>(v9191)
  t574 = extract<39:32>(v9191)
  t575 = extract<31:24>(v9191)
  t576 = extract<23:16>(v9191)
  t577 = extract<15:8>(v9191)
  t578 = extract<63:56>(v9204)
  t579 = extract<55:48>(v9204)
  t580 = extract<47:40>(v9204)
  t581 = extract<39:32>(v9204)
  t582 = extract<31:24>(v9204)
  t583 = extract<23:16>(v9204)
  t584 = extract<15:8>(v9204)
  t585 = extract<63:56>(v9281)
  t586 = extract<55:48>(v9281)
  t587 = extract<47:40>(v9281)
  t588 = extract<39:32>(v9281)
  t589 = extract<31:24>(v9281)
  t590 = extract<23:16>(v9281)
  t591 = extract<15:8>(v9281)
  t592 = extract<63:56>(v9318)
  t593 = extract<55:48>(v9318)
  t594 = extract<47:40>(v9318)
  t595 = extract<39:32>(v9318)
  t596 = extract<31:24>(v9318)
  t597 = extract<23:16>(v9318)
  t598 = extract<15:8>(v9318)
  t599 = extract<63:56>(v9331)
  t600 = extract<55:48>(v9331)
  t601 = extract<47:40>(v9331)
  t602 = extract<39:32>(v9331)
  t603 = extract<31:24>(v9331)
  t604 = extract<23:16>(v9331)
  t605 = extract<15:8>(v9331)
  t606 = extract<63:56>(v9344)
  t607 = extract<55:48>(v9344)
  t608 = extract<47:40>(v9344)
  t609 = extract<39:32>(v9344)
  t610 = extract<31:24>(v9344)
  t611 = extract<23:16>(v9344)
  t612 = extract<15:8>(v9344)
  t613 = extract<63:56>(v9359)
  t614 = extract<55:48>(v9359)
  t615 = extract<47:40>(v9359)
  t616 = extract<39:32>(v9359)
  t617 = extract<31:24>(v9359)
  t618 = extract<23:16>(v9359)
  t619 = extract<15:8>(v9359)
  t620 = extract<63:56>(v10766)
  t621 = extract<55:48>(v10766)
  t622 = extract<47:40>(v10766)
  t623 = extract<39:32>(v10766)
  t624 = extract<31:24>(v10766)
  t625 = extract<23:16>(v10766)
  t626 = extract<15:8>(v10766)
  t627 = extract<63:56>(v10838)
  t628 = extract<55:48>(v10838)
  t629 = extract<47:40>(v10838)
  t630 = extract<39:32>(v10838)
  t631 = extract<31:24>(v10838)
  t632 = extract<23:16>(v10838)
  t633 = extract<15:8>(v10838)
  t634 = extract<63:56>(v10853)
  t635 = extract<55:48>(v10853)
  t636 = extract<47:40>(v10853)
  t637 = extract<39:32>(v10853)
  t638 = extract<31:24>(v10853)
  t639 = extract<23:16>(v10853)
  t640 = extract<15:8>(v10853)
  t641 = extract<63:56>(v10866)
  t642 = extract<55:48>(v10866)
  t643 = extract<47:40>(v10866)
  t644 = extract<39:32>(v10866)
  t645 = extract<31:24>(v10866)
  t646 = extract<23:16>(v10866)
  t647 = extract<15:8>(v10866)
  t648 = extract<63:56>(v10881)
  t649 = extract<55:48>(v10881)
  t650 = extract<47:40>(v10881)
  t651 = extract<39:32>(v10881)
  t652 = extract<31:24>(v10881)
  t653 = extract<23:16>(v10881)
  t654 = extract<15:8>(v10881)
  t655 = extract<63:56>(v10894)
  t656 = extract<55:48>(v10894)
  t657 = extract<47:40>(v10894)
  t658 = extract<39:32>(v10894)
  t659 = extract<31:24>(v10894)
  t660 = extract<23:16>(v10894)
  t661 = extract<15:8>(v10894)
  t662 = (v11176 - v11183)
  t663 = extract<63:56>(v11202)
  t664 = extract<55:48>(v11202)
  t665 = extract<47:40>(v11202)
  t666 = extract<39:32>(v11202)
  t667 = extract<31:24>(v11202)
  t668 = extract<23:16>(v11202)
  t669 = extract<15:8>(v11202)
  t670 = extract<63:56>(v11277)
  t671 = extract<55:48>(v11277)
  t672 = extract<47:40>(v11277)
  t673 = extract<39:32>(v11277)
  t674 = extract<31:24>(v11277)
  t675 = extract<23:16>(v11277)
  t676 = extract<15:8>(v11277)
  t677 = extract<31:0>(v11431)
  t678 = (extract<31:0>(v11431) + zext<?>(v11450))
  t679 = (v11456 - (v11440 + zext<?>(v11474)))
  t680 = extract<63:56>(v11650)
  t681 = extract<55:48>(v11650)
  t682 = extract<47:40>(v11650)
  t683 = extract<39:32>(v11650)
  t684 = extract<31:24>(v11650)
  t685 = extract<23:16>(v11650)
  t686 = extract<15:8>(v11650)
  t687 = extract<63:56>(v11712)
  t688 = extract<55:48>(v11712)
  t689 = extract<47:40>(v11712)
  t690 = extract<39:32>(v11712)
  t691 = extract<31:24>(v11712)
  t692 = extract<23:16>(v11712)
  t693 = extract<15:8>(v11712)
  t694 = extract<63:56>(v11745)
  t695 = extract<55:48>(v11745)
  t696 = extract<47:40>(v11745)
  t697 = extract<39:32>(v11745)
  t698 = extract<31:24>(v11745)
  t699 = extract<23:16>(v11745)
  t700 = extract<15:8>(v11745)
  t701 = extract<63:56>(v11842)
  t702 = extract<55:48>(v11842)
  t703 = extract<47:40>(v11842)
  t704 = extract<39:32>(v11842)
  t705 = extract<31:24>(v11842)
  t706 = extract<23:16>(v11842)
  t707 = extract<15:8>(v11842)
  t708 = extract<31:0>(v11861)
  t709 = extract<63:56>(v11880)
  t710 = extract<55:48>(v11880)
  t711 = extract<47:40>(v11880)
  t712 = extract<39:32>(v11880)
  t713 = extract<31:24>(v11861)
  t714 = extract<23:16>(v11861)
  t715 = extract<15:8>(v11861)
  t716 = extract<63:56>(v11913)
  t717 = extract<55:48>(v11913)
  t718 = extract<47:40>(v11913)
  t719 = extract<39:32>(v11913)
  t720 = extract<31:24>(v11913)
  t721 = extract<23:16>(v11913)
  t722 = extract<15:8>(v11913)
  t723 = extract<63:56>(v11946)
  t724 = extract<55:48>(v11946)
  t725 = extract<47:40>(v11946)
  t726 = extract<39:32>(v11946)
  t727 = extract<31:24>(v11946)
  t728 = extract<23:16>(v11946)
  t729 = extract<15:8>(v11946)
  t730 = extract<31:0>(v11981)
  t731 = extract<63:56>(v12047)
  t732 = extract<55:48>(v12047)
  t733 = extract<47:40>(v12047)
  t734 = extract<39:32>(v12047)
  t735 = extract<31:24>(v12047)
  t736 = extract<23:16>(v12047)
  t737 = extract<15:8>(v12047)
  t738 = extract<63:56>(v12402)
  t739 = extract<55:48>(v12402)
  t740 = extract<47:40>(v12402)
  t741 = extract<39:32>(v12402)
  t742 = extract<31:24>(v12402)
  t743 = extract<23:16>(v12402)
  t744 = extract<15:8>(v12402)
  t745 = extract<63:56>(v12406)
  t746 = extract<55:48>(v12406)
  t747 = extract<47:40>(v12406)
  t748 = extract<39:32>(v12406)
  t749 = extract<31:24>(v12406)
  t750 = extract<23:16>(v12406)
  t751 = extract<15:8>(v12406)
  t752 = extract<63:56>(v12426)
  t753 = extract<55:48>(v12426)
  t754 = extract<47:40>(v12426)
  t755 = extract<39:32>(v12426)
  t756 = extract<31:24>(v12426)
  t757 = extract<23:16>(v12426)
  t758 = extract<15:8>(v12426)
  t759 = extract<63:56>(v12422)
  t760 = extract<55:48>(v12422)
  t761 = extract<47:40>(v12422)
  t762 = extract<39:32>(v12422)
  t763 = extract<31:24>(v12422)
  t764 = extract<23:16>(v12422)
  t765 = extract<15:8>(v12422)
  t766 = extract<63:56>(v12380)
  t767 = extract<55:48>(v12380)
  t768 = extract<47:40>(v12380)
  t769 = extract<39:32>(v12380)
  t770 = extract<31:24>(v12380)
  t771 = extract<23:16>(v12380)
  t772 = extract<15:8>(v12380)
  t773 = extract<63:56>(v12436)
  t774 = extract<55:48>(v12436)
  t775 = extract<47:40>(v12436)
  t776 = extract<39:32>(v12436)
  t777 = extract<31:24>(v12436)
  t778 = extract<23:16>(v12436)
  t779 = extract<15:8>(v12436)
  t780 = extract<63:56>(v12414)
  t781 = extract<55:48>(v12414)
  t782 = extract<47:40>(v12414)
  t783 = extract<39:32>(v12414)
  t784 = extract<31:24>(v12414)
  t785 = extract<23:16>(v12414)
  t786 = extract<15:8>(v12414)
  t787 = extract<7:0>(v11861)
  t788 = extract<7:0>(v12675)
  t789 = (0x2 * extract<7:0>(v12675))
  t790 = (0x3 * extract<7:0>(v12675))
  t791 = (0x4 * extract<7:0>(v12675))
  t792 = (0x5 * extract<7:0>(v12675))
  t793 = (0x6 * extract<7:0>(v12675))
  t794 = (0x7 * extract<7:0>(v12675))
  t795 = (0x8 * extract<7:0>(v12675))
  t796 = (0x9 * extract<7:0>(v12675))
  t797 = (0xa * extract<7:0>(v12675))
  t798 = (0xb * extract<7:0>(v12675))
  t799 = (0xc * extract<7:0>(v12675))
  t800 = (0xd * extract<7:0>(v12675))
  t801 = (0xe * extract<7:0>(v12675))
  t802 = (0xf * extract<7:0>(v12675))
  t803 = (0x10 * extract<7:0>(v12675))
  t804 = (0x11 * extract<7:0>(v12675))
  t805 = (0x12 * extract<7:0>(v12675))
  t806 = (0x13 * extract<7:0>(v12675))
  t807 = (0x14 * extract<7:0>(v12675))
  t808 = (0x15 * extract<7:0>(v12675))
  t809 = (0x16 * extract<7:0>(v12675))
  t810 = (0x17 * extract<7:0>(v12675))
  t811 = (0x18 * extract<7:0>(v12675))
  t812 = (0x19 * extract<7:0>(v12675))
  t813 = (0x1a * extract<7:0>(v12675))
  t814 = (0x1b * extract<7:0>(v12675))
  t815 = (0x1c * extract<7:0>(v12675))
  t816 = (0x1d * extract<7:0>(v12675))
  t817 = (0x1e * extract<7:0>(v12675))
  t818 = (0x1f * extract<7:0>(v12675))
  t819 = (0x20 * extract<7:0>(v12675))
  t820 = (0x21 * extract<7:0>(v12675))
  t821 = (0x22 * extract<7:0>(v12675))
  t822 = (0x23 * extract<7:0>(v12675))
  t823 = (0x24 * extract<7:0>(v12675))
  t824 = (0x25 * extract<7:0>(v12675))
  t825 = (0x26 * extract<7:0>(v12675))
  t826 = (0x27 * extract<7:0>(v12675))
  t827 = (0x28 * extract<7:0>(v12675))
  t828 = (0x29 * extract<7:0>(v12675))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180022b6a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f37197: mov rbp, rsp
    rbp = v2770;

    // 0x180f371a1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f371ac: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f371b8: mov rdi, qword ptr [r12 + 0xb8]
    rdi = v2054;

    // 0x180f371c0: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x180f37209: mov rdx, r14
    rdx = v2880;

    // 0x180f3720c: sub rdx, rdi
    rdx = t1;

    // 0x180f3720f: mov rcx, rdx
    rcx = v2884;

    // 0x180f37212: mov r8, rdx
    r8 = v2884;

    // 0x180f37219: sub rcx, rax
    rcx = t2;

    // 0x180f37226: add rdx, rcx
    rdx = t3;

    // 0x180f3722d: add rax, rdi
    rax = t4;

    // 0x180f37230: add rax, rdx
    rax = v2929;

    // 0x180f3724d: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2050;

    // 0x180f37252: add rdx, rcx
    rdx = t5;

    // 0x180f3725c: add rcx, qword ptr [r12 + 0xa0]
    rcx = t6;

    // 0x180f3726b: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180f37277: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f37286: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180f3728e: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180f3729d: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f372ac: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180f372fb: mov rcx, r8
    rcx = v2894;

    // 0x180f372fe: sub rcx, rax
    rcx = t7;

    // 0x180f37301: mov rdx, rax
    rdx = v3114;

    // 0x180f37312: add rcx, rax
    rcx = t8;

    // 0x180f37323: add rax, rdi
    rax = t9;

    // 0x180f37326: add rax, rdx
    rax = t10;

    // 0x180f37329: mov r10, rax
    r10 = v3168;

    // 0x180f37336: mov edx, edi
    rdx = t11;

    // 0x180f37338: and edx, r8d
    rdx = t12;

    // 0x180f3733e: lea edx, [rdi + 0x10]
    rdx = t13;

    // 0x180f37341: and edx, r8d
    rdx = t14;

    // 0x180f37344: mov r9, rdi
    r9 = v2818;

    // 0x180f37347: mov rax, rdi
    rax = v2818;

    // 0x180f3734e: shr r9, 0x1f
    r9 = t15;

    // 0x180f37352: mov edi, r9d
    rdi = t16;

    // 0x180f3735c: and edi, r8d
    rdi = t17;

    // 0x180f37367: setb dil
    rdi = t18;

    // 0x180f3736b: lea r8d, [rdi + r9]
    r8 = t19;

    // 0x180f3736f: mov r9, r8
    r9 = v3289;

    // 0x180f37372: shl r9, 0x1f
    r9 = t20;

    // 0x180f37376: or rdx, r9
    rdx = t21;

    // 0x180f37379: mov r9, rax
    r9 = v3222;

    // 0x180f3737c: shr r9, 0x3e
    r9 = t22;

    // 0x180f3738e: sete r8b
    r8 = t23;

    // 0x180f37392: and dil, r8b
    rdi = t24;

    // 0x180f37395: add dil, r9b
    rdi = t25;

    // 0x180f37398: movzx edi, dil
    rdi = t26;

    // 0x180f3739c: shl rdi, 0x3e
    rdi = t27;

    // 0x180f373aa: and rdx, r8
    rdx = t28;

    // 0x180f373ad: sub rdx, r14
    rdx = t29;

    // 0x180f373b0: add rdx, rdi
    rdx = t30;

    // 0x180f373c4: mov r11, r14
    r11 = v2880;

    // 0x180f373de: mov r9, rcx
    r9 = v3404;

    // 0x180f373e1: mov rdi, rcx
    rdi = v3404;

    // 0x180f373e4: xor r9, r8
    r9 = v3417;

    // 0x180f373eb: mov rcx, r9
    rcx = v3430;

    // 0x180f373f2: mov r10, r9
    r10 = v3430;

    // 0x180f37424: mov r8, rdi
    r8 = v3421;

    // 0x180f37427: xor r8, rdx
    r8 = v3499;

    // 0x180f3742e: mov rcx, r8
    rcx = v3510;

    // 0x180f37435: mov r14, r8
    r14 = v3510;

    // 0x180f3744d: mov rcx, r8
    rcx = v3550;

    // 0x180f37453: mov r11, rcx
    r11 = v3554;

    // 0x180f37456: mov rdx, rax
    rdx = v3469;

    // 0x180f37482: mov r14, rdi
    r14 = v3421;

    // 0x180f37485: mov rax, rdi
    rax = v3421;

    // 0x180f3748f: xor r14, r8
    r14 = v3610;

    // 0x180f37496: mov rcx, r14
    rcx = v3634;

    // 0x180f374a4: mov r12, r14
    r12 = v3634;

    // 0x180f374ab: shr r12, cl
    r12 = v3660;

    // 0x180f374ed: xor rax, r9
    rax = v3748;

    // 0x180f374f4: mov rcx, rax
    rcx = v3757;

    // 0x180f374fb: mov r12, rax
    r12 = v3757;

    // 0x180f37534: mov r9, rax
    r9 = v3838;

    // 0x180f3755c: add rdx, r11
    rdx = v3562;

    // 0x180f37588: mov r8, rsi
    r8 = v3914;

    // 0x180f3759c: add rdx, r11
    rdx = v3562;

    // 0x180f3760c: add rdx, r11
    rdx = v3562;

    // 0x180f37613: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2818;

    // 0x180f3761b: mov rsi, rax
    rsi = v3890;

    // 0x180f3763f: add rdx, r11
    rdx = v3562;

    // 0x180f37681: add rdx, r11
    rdx = v3562;

    // 0x180f376bc: add rdx, r11
    rdx = v3562;

    // 0x180f376ec: mov rbx, r10
    rbx = v3912;

    // 0x180f376ef: sub rbx, rdi
    rbx = t31;

    // 0x180f376f6: sub rbx, qword ptr [rbp - 0x18]
    rbx = t32;

    // 0x180f37704: add rbx, rax
    rbx = t33;

    // 0x180f3770b: add rcx, r11
    rcx = v3562;

    // 0x180f37723: mov rax, qword ptr [rbp - 0x90]
    rax = v3099;

    // 0x180f3772d: mov r8, qword ptr [rbp - 0x78]
    r8 = v3387;

    // 0x180f37749: mov r12, rax
    r12 = v4448;

    // 0x180f37750: mov r14, r8
    r14 = v4452;

    // 0x180f3777a: or r11, rdx
    r11 = v4569;

    // 0x180f37780: mov rdx, rax
    rdx = v4448;

    // 0x180f377e2: or r11, rcx
    r11 = v4748;

    // 0x180f377ef: mov rdx, r11
    rdx = v4764;

    // 0x180f377f2: xor rdx, r9
    rdx = v4771;

    // 0x180f377f9: mov rcx, rdx
    rcx = v4782;

    // 0x180f37800: mov rax, rdx
    rax = v4782;

    // 0x180f37814: mov rdi, r11
    rdi = v4764;

    // 0x180f37817: xor rdi, rsi
    rdi = v4811;

    // 0x180f3781e: mov rcx, rdi
    rcx = v4822;

    // 0x180f37825: mov r13, rdi
    r13 = v4822;

    // 0x180f37857: mov rsi, r11
    rsi = v4764;

    // 0x180f3785a: xor rsi, rax
    rsi = v4889;

    // 0x180f37861: mov rcx, rsi
    rcx = v4900;

    // 0x180f37868: mov rdi, rsi
    rdi = v4900;

    // 0x180f3788b: or rcx, rdx
    rcx = v4882;

    // 0x180f3789b: mov rsi, r11
    rsi = v4764;

    // 0x180f3789e: xor rsi, rdx
    rsi = v4972;

    // 0x180f378a5: mov rcx, rsi
    rcx = v4983;

    // 0x180f378ac: mov rdi, rsi
    rdi = v4983;

    // 0x180f378d7: mov rdx, rcx
    rdx = v5044;

    // 0x180f378e8: mov r10, qword ptr [rbp - 0x48]
    r10 = v2820;

    // 0x180f378ef: mov r14, qword ptr [rbp - 0x30]
    r14 = v3930;

    // 0x180f37903: mov rax, rdx
    rax = v5051;

    // 0x180f37906: imul rax, rbx
    rax = v4407;

    // 0x180f3790a: mov r8, qword ptr [rbp - 0x20]
    r8 = v3845;

    // 0x180f37912: add rcx, rbx
    rcx = v4407;

    // 0x180f37918: add rax, qword ptr [rbp - 0x40]
    rax = t34;

    // 0x180f37920: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4205;

    // 0x180f37927: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3099;

    // 0x180f3792e: sub rdx, rsi
    rdx = v5135;

    // 0x180f37935: add rdx, rsi
    rdx = v5137;

    // 0x180f37949: mov r9, qword ptr [rbp - 0x80]
    r9 = v2884;

    // 0x180f3794d: mov rcx, r9
    rcx = v5179;

    // 0x180f37950: sub rcx, rax
    rcx = t35;

    // 0x180f3795d: add rdx, rcx
    rdx = t36;

    // 0x180f37964: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2818;

    // 0x180f37968: add rax, rsi
    rax = t37;

    // 0x180f3796b: add rax, rdx
    rax = v5207;

    // 0x180f379c3: mov rcx, r9
    rcx = v5179;

    // 0x180f379c6: sub rcx, rax
    rcx = t38;

    // 0x180f379d3: add rbx, rsi
    rbx = t39;

    // 0x180f379d6: add rbx, rax
    rbx = t40;

    // 0x180f379d9: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4378;

    // 0x180f379dd: sub rdx, rax
    rdx = t41;

    // 0x180f379ea: add rcx, rax
    rcx = t42;

    // 0x180f379ed: add rdx, rax
    rdx = t43;

    // 0x180f37a04: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3562;

    // 0x180f37a08: add r12, rdx
    r12 = v5378;

    // 0x180f37a29: add r14, rdx
    r14 = v5378;

    // 0x180f37a4a: mov r12, rdi
    r12 = v5225;

    // 0x180f37a4d: mov r15, rdi
    r15 = v5225;

    // 0x180f37a5e: mov r10, rcx
    r10 = v5372;

    // 0x180f37a8c: or rsi, r12
    rsi = v5598;

    // 0x180f37a92: mov r12, r15
    r12 = v5494;

    // 0x180f37aec: or rsi, r9
    rsi = v5755;

    // 0x180f37af9: mov rdx, rsi
    rdx = v5762;

    // 0x180f37afc: xor rdx, rax
    rdx = v5769;

    // 0x180f37b03: mov rcx, rdx
    rcx = v5780;

    // 0x180f37b0a: mov rdi, rdx
    rdi = v5780;

    // 0x180f37b21: mov r9, rsi
    r9 = v5762;

    // 0x180f37b24: xor r9, rdx
    r9 = v5816;

    // 0x180f37b2b: mov rcx, r9
    rcx = v5827;

    // 0x180f37b32: mov r10, r9
    r10 = v5827;

    // 0x180f37b6a: mov r9, rsi
    r9 = v5762;

    // 0x180f37b6d: xor r9, rdx
    r9 = v5907;

    // 0x180f37b74: mov rcx, r9
    rcx = v5918;

    // 0x180f37b7b: mov r10, r9
    r10 = v5918;

    // 0x180f37ba7: or rcx, rax
    rcx = v5887;

    // 0x180f37bb7: mov r9, rsi
    r9 = v5762;

    // 0x180f37bba: xor r9, rax
    r9 = v6010;

    // 0x180f37bc1: mov rcx, r9
    rcx = v6021;

    // 0x180f37bc8: mov r10, r9
    r10 = v6021;

    // 0x180f37c09: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2820;

    // 0x180f37c10: mov r8, qword ptr [rbp - 0x30]
    r8 = v3930;

    // 0x180f37c24: mov rax, r15
    rax = v6107;

    // 0x180f37c27: mov r10, qword ptr [rbp - 0x10]
    r10 = v5338;

    // 0x180f37c2b: imul rax, r10
    rax = v6147;

    // 0x180f37c2f: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3845;

    // 0x180f37c37: add r9, r10
    r9 = v6147;

    // 0x180f37c41: add rax, rbx
    rax = t44;

    // 0x180f37c58: mov r9, rcx
    r9 = v6116;

    // 0x180f37c68: mov r12, rcx
    r12 = v6218;

    // 0x180f37c9d: xor rsi, rax
    rsi = v6270;

    // 0x180f37ca4: mov rcx, rsi
    rcx = v6279;

    // 0x180f37cab: mov r10, rsi
    r10 = v6279;

    // 0x180f37cb5: add r8, qword ptr [rbp - 0x38]
    r8 = v3562;

    // 0x180f37ccd: xor r11, rdx
    r11 = v6334;

    // 0x180f37cd4: mov rcx, r11
    rcx = v6343;

    // 0x180f37cdb: mov rax, r11
    rax = v6343;

    // 0x180f37d00: mov rdx, rax
    rdx = v6383;

    // 0x180f37d03: sub rdx, rcx
    rdx = v6404;

    // 0x180f37d18: add r14, rcx
    r14 = v6400;

    // 0x180f37d25: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5225;

    // 0x180f37d29: mov rsi, rbx
    rsi = v6438;

    // 0x180f37d2c: xor rsi, rdx
    rsi = v6436;

    // 0x180f37d33: mov rcx, rsi
    rcx = v6449;

    // 0x180f37d3a: mov rdi, rsi
    rdi = v6449;

    // 0x180f37d51: mov r11, rbx
    r11 = v6438;

    // 0x180f37d54: xor r11, r9
    r11 = v6485;

    // 0x180f37d5b: mov rcx, r11
    rcx = v6496;

    // 0x180f37d62: mov rsi, r11
    rsi = v6496;

    // 0x180f37d84: mov r9, rbx
    r9 = v6438;

    // 0x180f37d87: xor r9, rdx
    r9 = v6547;

    // 0x180f37d8e: mov rcx, r9
    rcx = v6558;

    // 0x180f37d95: mov r11, r9
    r11 = v6558;

    // 0x180f37dc3: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2869;

    // 0x180f37dc7: mov r9, qword ptr [rbp - 0x10]
    r9 = v6167;

    // 0x180f37dd3: sub r12, rbx
    r12 = v6226;

    // 0x180f37dda: add r12, rbx
    r12 = v6438;

    // 0x180f37de4: mov r9, rbx
    r9 = v6438;

    // 0x180f37df2: mov r8, qword ptr [rbp - 0x48]
    r8 = v2820;

    // 0x180f37e24: mov r11, rbx
    r11 = v6438;

    // 0x180f37e27: xor r11, rsi
    r11 = v6749;

    // 0x180f37e2e: mov rcx, r11
    rcx = v6760;

    // 0x180f37e35: mov rbx, r11
    rbx = v6760;

    // 0x180f37e46: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5388;

    // 0x180f37e6f: mov rbx, rsi
    rbx = v6837;

    // 0x180f37e7c: mov r11, r9
    r11 = v6673;

    // 0x180f37e7f: xor r11, rsi
    r11 = v6841;

    // 0x180f37e86: mov rcx, r11
    rcx = v6852;

    // 0x180f37e8d: mov r9, r11
    r9 = v6852;

    // 0x180f37ea7: mov rsi, r8
    rsi = v6690;

    // 0x180f37ec5: sub rax, r14
    rax = v6936;

    // 0x180f37ecf: sub r9, r14
    r9 = v6910;

    // 0x180f37eef: mov rbx, rcx
    rbx = v6958;

    // 0x180f37ef2: sub rbx, rdi
    rbx = v7028;

    // 0x180f37ef9: add r14, rdi
    r14 = v7006;

    // 0x180f37f06: sub r15, r14
    r15 = v7050;

    // 0x180f37f09: sub r15, rbx
    r15 = v7052;

    // 0x180f37f16: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3421;

    // 0x180f37f1d: xor rdx, rax
    rdx = v7068;

    // 0x180f37f24: mov rcx, rdx
    rcx = v7079;

    // 0x180f37f2b: mov r11, rdx
    r11 = v7079;

    // 0x180f37f45: mov r13, r8
    r13 = v6690;

    // 0x180f37f48: mov r8, qword ptr [rbp - 0x50]
    r8 = v2869;

    // 0x180f37f61: sub r11, r14
    r11 = v7119;

    // 0x180f37f64: sub r11, rbx
    r11 = v7165;

    // 0x180f37f67: sub r11, r15
    r11 = v7173;

    // 0x180f37f81: mov r9, qword ptr [rbp - 0x58]
    r9 = v2818;

    // 0x180f37f85: mov rdx, r9
    rdx = v7201;

    // 0x180f37f88: xor rdx, r11
    rdx = t45;

    // 0x180f37f8b: imul rdx, r11
    rdx = t46;

    // 0x180f37f8f: mov rcx, rdx
    rcx = v7212;

    // 0x180f37f92: shr rcx, 0x3c
    rcx = t47;

    // 0x180f37f96: mov rax, rdx
    rax = v7212;

    // 0x180f37f99: shr rax, 0x20
    rax = t48;

    // 0x180f37f9d: shr rax, cl
    rax = t49;

    // 0x180f37fa0: xor rax, rdx
    rax = t50;

    // 0x180f37fad: mov rdx, r9
    rdx = v7201;

    // 0x180f37fb0: xor rdx, r10
    rdx = t51;

    // 0x180f37fb3: imul rdx, r10
    rdx = t52;

    // 0x180f37fb7: mov rcx, rdx
    rcx = v7259;

    // 0x180f37fba: shr rcx, 0x3c
    rcx = t53;

    // 0x180f37fbe: mov rsi, rdx
    rsi = v7259;

    // 0x180f37fc1: shr rsi, 0x20
    rsi = t54;

    // 0x180f37fc5: shr rsi, cl
    rsi = t55;

    // 0x180f37fc8: imul rax, r11
    rax = t56;

    // 0x180f37fcc: xor rsi, rdx
    rsi = t57;

    // 0x180f37fcf: imul rsi, r10
    rsi = t58;

    // 0x180f37fdf: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3845;

    // 0x180f37fee: xor rax, rsi
    rax = t59;

    // 0x180f38001: sete r11b
    r11 = t60;

    // 0x180f38016: mov rdx, r9
    rdx = v7201;

    // 0x180f38019: mov r10, r9
    r10 = v7201;

    // 0x180f3801c: xor rdx, rax
    rdx = t61;

    // 0x180f3801f: imul rdx, rax
    rdx = t62;

    // 0x180f38023: mov rcx, rdx
    rcx = v7390;

    // 0x180f38026: shr rcx, 0x3c
    rcx = t63;

    // 0x180f3802a: mov r8, rdx
    r8 = v7390;

    // 0x180f3802d: shr r8, 0x20
    r8 = t64;

    // 0x180f38031: shr r8, cl
    r8 = t65;

    // 0x180f38034: mov cl, byte ptr [rbp - 1]
    rcx = t66;

    // 0x180f3803e: mov r9, qword ptr [rbp - 0x70]
    r9 = v5439;

    // 0x180f38046: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6627;

    // 0x180f3804a: mov r9, qword ptr [rbp - 0x138]
    r9 = v6186;

    // 0x180f38051: mov r13, qword ptr [rbp - 0x120]
    r13 = v6654;

    // 0x180f3805c: xor r8, rdx
    r8 = t67;

    // 0x180f3805f: imul r8, rax
    r8 = t68;

    // 0x180f38063: xor r8, rsi
    r8 = t69;

    // 0x180f38073: sete al
    rax = t70;

    // 0x180f38083: mov rdx, r10
    rdx = v7381;

    // 0x180f38086: xor rdx, r9
    rdx = t71;

    // 0x180f38089: imul rdx, r9
    rdx = t72;

    // 0x180f3808d: mov rcx, rdx
    rcx = v7491;

    // 0x180f38090: shr rcx, 0x3c
    rcx = t73;

    // 0x180f38094: mov r8, rdx
    r8 = v7491;

    // 0x180f38097: shr r8, 0x20
    r8 = t74;

    // 0x180f3809b: shr r8, cl
    r8 = t75;

    // 0x180f3809e: mov rcx, qword ptr [rbp - 0x130]
    rcx = v6675;

    // 0x180f380b7: xor r8, rdx
    r8 = t76;

    // 0x180f380ba: imul r8, r9
    r8 = t77;

    // 0x180f380be: mov r9d, r11d
    r9 = t78;

    // 0x180f380c1: and r9b, al
    r9 = t79;

    // 0x180f380c4: and r9b, byte ptr [rbp - 0x50]
    r9 = t80;

    // 0x180f380c8: xor r8, rsi
    r8 = t81;

    // 0x180f380db: sete r11b
    r11 = t82;

    // 0x180f380e9: mov rdx, r10
    rdx = v7381;

    // 0x180f380ec: xor rdx, rax
    rdx = t83;

    // 0x180f380ef: imul rdx, rax
    rdx = t84;

    // 0x180f380f3: mov rcx, rdx
    rcx = v7598;

    // 0x180f380f6: shr rcx, 0x3c
    rcx = t85;

    // 0x180f380fa: mov r8, rdx
    r8 = v7598;

    // 0x180f380fd: shr r8, 0x20
    r8 = t86;

    // 0x180f38101: shr r8, cl
    r8 = t87;

    // 0x180f38104: xor r8, rdx
    r8 = t88;

    // 0x180f38107: imul r8, rax
    r8 = t89;

    // 0x180f3810b: xor r8, rsi
    r8 = t90;

    // 0x180f3810e: sub r8, r14
    r8 = v7638;

    // 0x180f38111: sub r8, rbx
    r8 = v7645;

    // 0x180f38114: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7150;

    // 0x180f3811b: sub r8, rcx
    r8 = v7653;

    // 0x180f3811e: sub r8, r15
    r8 = v7663;

    // 0x180f3812b: add rax, r8
    rax = t91;

    // 0x180f3812e: add rdi, qword ptr [rbp - 0xb0]
    rdi = v2792;

    // 0x180f38135: add rdi, rbx
    rdi = v7689;

    // 0x180f38138: add rdi, rcx
    rdi = v7697;

    // 0x180f3813b: add rdi, r15
    rdi = v7705;

    // 0x180f38156: add rcx, rax
    rcx = v7723;

    // 0x180f3815d: mov rax, qword ptr [rbp - 0xf8]
    rax = v3719;

    // 0x180f3816a: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2839;

    // 0x180f38181: or r9, r14
    r9 = v7788;

    // 0x180f38184: mov rax, qword ptr [rbp - 0xa8]
    rax = v2966;

    // 0x180f3818b: imul rax, r9
    rax = v7808;

    // 0x180f3818f: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4205;

    // 0x180f38196: add rax, r8
    rax = t92;

    // 0x180f381a0: lea edx, [r10 + 0x50]
    rdx = t93;

    // 0x180f381a9: and edx, eax
    rdx = t94;

    // 0x180f381ae: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3235;

    // 0x180f381b5: adc ecx, 0
    rcx = t95;

    // 0x180f381b8: mov esi, ecx
    rsi = t95;

    // 0x180f381ba: shl rcx, 0x1f
    rcx = t96;

    // 0x180f381be: or rdx, rcx
    rdx = t97;

    // 0x180f381c1: and esi, eax
    rsi = t98;

    // 0x180f381cc: mov rax, qword ptr [rbp - 0xe0]
    rax = v3309;

    // 0x180f381d3: mov ecx, eax
    rcx = t99;

    // 0x180f381d5: adc cl, 0
    rcx = t100;

    // 0x180f381d8: movzx ecx, cl
    rcx = t101;

    // 0x180f381db: shl rcx, 0x3e
    rcx = t102;

    // 0x180f381e9: and rdx, rax
    rdx = t103;

    // 0x180f381ec: or rdx, rcx
    rdx = t104;

    // 0x180f381ef: mov rcx, rdx
    rcx = v7934;

    // 0x180f381f2: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3004;

    // 0x180f381f9: sub rcx, rsi
    rcx = t105;

    // 0x180f381fc: mov r13, qword ptr [rbp - 0x128]
    r13 = v7132;

    // 0x180f38207: mov rax, qword ptr [rbp - 0x98]
    rax = v3469;

    // 0x180f3820e: sub rax, rsi
    rax = t106;

    // 0x180f38211: sub rax, rcx
    rax = v7961;

    // 0x180f38214: mov r12, qword ptr [rbp - 0x20]
    r12 = v7318;

    // 0x180f3821c: add rax, rcx
    rax = v7955;

    // 0x180f3821f: add rsi, rax
    rsi = v7943;

    // 0x180f38229: add rax, rsi
    rax = v7991;

    // 0x180f38241: mov rax, qword ptr [rbp - 0x170]
    rax = v3017;

    // 0x180f38248: sub rax, rcx
    rax = t107;

    // 0x180f38255: add rsi, rax
    rsi = t108;

    // 0x180f38265: imul rsi, r9
    rsi = v8051;

    // 0x180f38269: add rdi, rsi
    rdi = t109;

    // 0x180f3826c: imul r9, qword ptr [rbp - 0x178]
    r9 = v2985;

    // 0x180f38274: add r9, r8
    r9 = t110;

    // 0x180f38277: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v3421;

    // 0x180f3827e: mov r8, rbx
    r8 = v8093;

    // 0x180f3828b: xor r8, rax
    r8 = v8097;

    // 0x180f38292: mov rcx, r8
    rcx = v8106;

    // 0x180f38299: mov rsi, r8
    rsi = v8106;

    // 0x180f382b0: xor rbx, r8
    rbx = v8142;

    // 0x180f382b7: mov rcx, rbx
    rcx = v8151;

    // 0x180f382be: mov r15, rbx
    r15 = v8151;

    // 0x180f382f0: mov rax, qword ptr [rbp - 0x190]
    rax = v3032;

    // 0x180f382f7: sub rdx, rax
    rdx = t111;

    // 0x180f382fe: add rax, rdx
    rax = v8221;

    // 0x180f38301: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2818;

    // 0x180f38305: add ecx, r8d
    rcx = t112;

    // 0x180f38308: and ecx, r10d
    rcx = t113;

    // 0x180f3830b: mov rsi, r8
    rsi = v8213;

    // 0x180f38317: seta bl
    rbx = t114;

    // 0x180f3831a: add esi, ebx
    rsi = t115;

    // 0x180f3831c: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3235;

    // 0x180f38323: add r15d, esi
    r15 = t116;

    // 0x180f38326: and r10d, r15d
    r10 = t117;

    // 0x180f38329: shl r15, 0x1f
    r15 = t118;

    // 0x180f3832d: or rcx, r15
    rcx = t119;

    // 0x180f38334: add r8b, byte ptr [rbp - 0xe0]
    r8 = t120;

    // 0x180f3833f: mov r15, qword ptr [rbp - 0x158]
    r15 = v2673;

    // 0x180f38346: mov r10, qword ptr [rbp - 0x10]
    r10 = v7744;

    // 0x180f3834d: mov r10, qword ptr [rbp - 0xa8]
    r10 = v7816;

    // 0x180f38358: mov r10, qword ptr [rbp - 0x98]
    r10 = v8011;

    // 0x180f38371: seta dil
    rdi = t121;

    // 0x180f3837b: sete sil
    rsi = t122;

    // 0x180f3837f: and bl, sil
    rbx = t123;

    // 0x180f38382: or bl, dil
    rbx = t124;

    // 0x180f38385: add bl, r8b
    rbx = t125;

    // 0x180f38392: and rcx, rsi
    rcx = t126;

    // 0x180f38395: movzx esi, bl
    rsi = t127;

    // 0x180f38398: shl rsi, 0x3e
    rsi = t128;

    // 0x180f3839c: sub rcx, rax
    rcx = t129;

    // 0x180f3839f: add rcx, rsi
    rcx = t130;

    // 0x180f383a6: add rax, rcx
    rax = v8235;

    // 0x180f383a9: add rcx, rdx
    rcx = v8231;

    // 0x180f383b3: add rcx, rax
    rcx = v8489;

    // 0x180f383bd: mov rax, qword ptr [rbp - 0x78]
    rax = v5981;

    // 0x180f383c1: or rax, qword ptr [rbp - 0x150]
    rax = v6092;

    // 0x180f383c8: mov rcx, qword ptr [rbp - 0x80]
    rcx = v5894;

    // 0x180f383cc: or rcx, rax
    rcx = v8538;

    // 0x180f383cf: or rcx, qword ptr [rbp - 0x18]
    rcx = v5044;

    // 0x180f383d3: mov rax, qword ptr [rbp - 0x90]
    rax = v3099;

    // 0x180f383da: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5225;

    // 0x180f383de: sub rdx, rax
    rdx = v8563;

    // 0x180f383e5: mov rdx, rcx
    rdx = v8573;

    // 0x180f383e8: mov rdi, qword ptr [rbp - 0x148]
    rdi = v6218;

    // 0x180f383ef: sub rdi, rax
    rdi = v8579;

    // 0x180f383f2: add rcx, rax
    rcx = v8561;

    // 0x180f383f5: sub rdi, rdx
    rdi = v8581;

    // 0x180f383f8: mov r8, qword ptr [rbp - 0x68]
    r8 = v6881;

    // 0x180f383fc: mov rdx, r8
    rdx = v8605;

    // 0x180f383ff: or rdx, r13
    rdx = v7953;

    // 0x180f38402: mov r10, qword ptr [rbp - 0x60]
    r10 = v7010;

    // 0x180f38406: or rdx, r10
    rdx = v8616;

    // 0x180f38409: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3045;

    // 0x180f38410: sub rsi, rcx
    rsi = v8625;

    // 0x180f38417: add rcx, rdx
    rcx = v8635;

    // 0x180f3841a: sub rdi, rdx
    rdi = v8597;

    // 0x180f3841d: sub rsi, rdx
    rsi = v8627;

    // 0x180f38424: add rcx, rdi
    rcx = v8663;

    // 0x180f38427: sub rsi, rdi
    rsi = v8655;

    // 0x180f3842e: add rsi, rcx
    rsi = v8667;

    // 0x180f38438: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v3058;

    // 0x180f3843f: mov rcx, rsi
    rcx = v8706;

    // 0x180f38442: and rcx, 0xffffffffffffff00
    rcx = t131;

    // 0x180f38449: add rcx, qword ptr [rbp - 0xa0]
    rcx = v8710;

    // 0x180f38450: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2839;

    // 0x180f3845f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7788;

    // 0x180f38466: sub rsi, rcx
    rsi = t132;

    // 0x180f3846d: or rax, r14
    rax = v8753;

    // 0x180f38470: imul rax, rsi
    rax = v8745;

    // 0x180f38474: add rax, rcx
    rax = t133;

    // 0x180f3847e: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v3084;

    // 0x180f38496: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v3071;

    // 0x180f384b0: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3597;

    // 0x180f384be: and r11b, byte ptr [rbp - 1]
    r11 = t134;

    // 0x180f384ca: mov rax, qword ptr [rbp - 0x140]
    rax = v7364;

    // 0x180f384d4: or rax, rdx
    rax = v8725;

    // 0x180f384de: or rax, rdi
    rax = v8866;

    // 0x180f384e1: imul rsi, rax
    rsi = v8817;

    // 0x180f384e5: mul rcx
    rax = v8809;

    // 0x180f384e8: add rdx, rsi
    rdx = v8880;

    // 0x180f38519: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6958;

    // 0x180f3851d: sub rcx, rax
    rcx = v8949;

    // 0x180f38524: mov rdx, rcx
    rdx = v8959;

    // 0x180f38527: add rax, qword ptr [rbp - 0xb0]
    rax = v2792;

    // 0x180f3853b: add rcx, rdx
    rcx = v8975;

    // 0x180f38572: add rcx, rdx
    rcx = v9022;

    // 0x180f38579: sub rdx, rcx
    rdx = v9018;

    // 0x180f3857c: mov rsi, rdx
    rsi = v9036;

    // 0x180f38589: add rdx, rsi
    rdx = v9046;

    // 0x180f38590: add rax, qword ptr [rbp - 0x108]
    rax = v2805;

    // 0x180f38597: add rax, rcx
    rax = v9060;

    // 0x180f3859a: add rax, rdx
    rax = v9068;

    // 0x180f385ae: mov r12, r15
    r12 = v8353;

    // 0x180f385b8: pop rbp
    rbp = v2057;

    // 0x1815939e2: mov rbp, rsp
    rbp = v9117;

    // 0x1815939ec: mov rax, qword ptr [r12]
    rax = v8355;

    // 0x1815939f4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x181593a00: mov rax, qword ptr [r12 + 0x38]
    rax = v8368;

    // 0x181593a09: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181593a15: mov rax, qword ptr [r12 + 0x78]
    rax = v8381;

    // 0x181593a21: mov rax, qword ptr [r12 + 0x80]
    rax = v8073;

    // 0x181593a30: mov r11, qword ptr [r12 + 0x198]
    r11 = v8983;

    // 0x181593a57: mov r9, rdx
    r9 = v9245;

    // 0x181593a61: mov rax, rdx
    rax = v9249;

    // 0x181593a64: mov r8, rdx
    r8 = v9249;

    // 0x181593a7a: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x181593a8d: mov r10, r9
    r10 = v9247;

    // 0x181593a93: add rcx, rsi
    rcx = v9300;

    // 0x181593a96: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x181593a9e: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v8517;

    // 0x181593aad: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x181593abc: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x181593acb: mov r14, qword ptr [r12 + 0x170]
    r14 = v8687;

    // 0x181593ad3: mov rsi, qword ptr [r12 + 0x178]
    rsi = v8766;

    // 0x181593b04: mov rsi, r8
    rsi = v9253;

    // 0x181593b0a: mov rcx, rsi
    rcx = v9398;

    // 0x181593b21: mov r15, r10
    r15 = v9298;

    // 0x181593b4a: sub rcx, r9
    rcx = v9471;

    // 0x181593b5d: add rdi, r9
    rdi = v9497;

    // 0x181593b64: add rdi, r10
    rdi = v9505;

    // 0x181593b70: mov r10, rdx
    r10 = v9374;

    // 0x181593b8a: sub rcx, r10
    rcx = v9564;

    // 0x181593b9e: add r9, r10
    r9 = v9544;

    // 0x181593bd3: add rcx, rdi
    rcx = v9645;

    // 0x181593c20: mov rdi, r11
    rdi = v9217;

    // 0x181593cb0: mov rdi, r14
    rdi = v9357;

    // 0x181593cb3: xor rdi, rax
    rdi = v9890;

    // 0x181593cba: mov rcx, rdi
    rcx = v9901;

    // 0x181593cc1: mov r15, rdi
    r15 = v9901;

    // 0x181593cc8: shr r15, cl
    r15 = v9916;

    // 0x181593cdf: mov r13, r15
    r13 = v9947;

    // 0x181593cec: mov rdi, r14
    rdi = v9357;

    // 0x181593cef: xor rdi, r8
    rdi = v9953;

    // 0x181593cf6: mov rcx, rdi
    rcx = v9964;

    // 0x181593cfd: mov rsi, rdi
    rsi = v9964;

    // 0x181593d04: shr rsi, cl
    rsi = v9979;

    // 0x181593d14: mov r15, r14
    r15 = v9357;

    // 0x181593d17: xor r15, rdx
    r15 = v10000;

    // 0x181593d1e: mov rcx, r15
    rcx = v10011;

    // 0x181593d25: mov rdi, r15
    rdi = v10011;

    // 0x181593d47: mov r8, r14
    r8 = v9357;

    // 0x181593d51: xor r14, rdx
    r14 = v10062;

    // 0x181593d58: mov rcx, r14
    rcx = v10084;

    // 0x181593d5f: mov r15, r14
    r15 = v10084;

    // 0x181593d91: mov rax, qword ptr [rbp - 8]
    rax = v9711;

    // 0x181593da5: mov r11, qword ptr [rbp - 0x10]
    r11 = v9789;

    // 0x181593db5: mov r10, qword ptr [rbp - 0x20]
    r10 = v9854;

    // 0x181593dec: mov r15, r8
    r15 = v10064;

    // 0x181593def: xor r15, r14
    r15 = v10278;

    // 0x181593df6: mov rcx, r15
    rcx = v10289;

    // 0x181593dfd: mov r13, r15
    r13 = v10289;

    // 0x181593e28: mov rdx, rcx
    rdx = v10350;

    // 0x181593e39: mov rbx, qword ptr [rbp - 0x50]
    rbx = v9165;

    // 0x181593e3d: mov rsi, rbx
    rsi = v10372;

    // 0x181593e40: xor rsi, r14
    rsi = t135;

    // 0x181593e43: imul rsi, r14
    rsi = t136;

    // 0x181593e47: mov rcx, rsi
    rcx = v10383;

    // 0x181593e4a: shr rcx, 0x3c
    rcx = t137;

    // 0x181593e4e: mov rdi, rsi
    rdi = v10383;

    // 0x181593e51: shr rdi, 0x20
    rdi = t138;

    // 0x181593e55: shr rdi, cl
    rdi = t139;

    // 0x181593e58: xor rdi, rsi
    rdi = t140;

    // 0x181593e65: mov r13, rbx
    r13 = v10372;

    // 0x181593e68: xor r13, r15
    r13 = t141;

    // 0x181593e6b: imul r13, r15
    r13 = t142;

    // 0x181593e6f: mov rcx, r13
    rcx = v10430;

    // 0x181593e72: shr rcx, 0x3c
    rcx = t143;

    // 0x181593e76: mov rsi, r13
    rsi = v10430;

    // 0x181593e79: shr rsi, 0x20
    rsi = t144;

    // 0x181593e7d: shr rsi, cl
    rsi = t145;

    // 0x181593e80: imul rdi, r14
    rdi = t146;

    // 0x181593e84: xor rsi, r13
    rsi = t147;

    // 0x181593e87: imul rsi, r15
    rsi = t148;

    // 0x181593e8b: xor rdi, rsi
    rdi = t149;

    // 0x181593e98: mov r15, rbx
    r15 = v10372;

    // 0x181593e9b: xor r15, r14
    r15 = t150;

    // 0x181593e9e: imul r15, r14
    r15 = t151;

    // 0x181593ea2: mov rcx, r15
    rcx = v10492;

    // 0x181593ea5: shr rcx, 0x3c
    rcx = t152;

    // 0x181593ea9: mov r13, r15
    r13 = v10492;

    // 0x181593eac: shr r13, 0x20
    r13 = t153;

    // 0x181593eb0: shr r13, cl
    r13 = t154;

    // 0x181593ebd: xor rcx, rdi
    rcx = t155;

    // 0x181593ec0: xor r13, r15
    r13 = t156;

    // 0x181593ec3: imul r13, r14
    r13 = t157;

    // 0x181593ec7: xor r13, rsi
    r13 = t158;

    // 0x181593ed4: xor r14, r13
    r14 = t159;

    // 0x181593ed7: or r14, rcx
    r14 = t160;

    // 0x181593ee4: mov r15, rbx
    r15 = v10372;

    // 0x181593ee7: xor r15, rdi
    r15 = t161;

    // 0x181593eea: imul r15, rdi
    r15 = t162;

    // 0x181593eee: mov rcx, r15
    rcx = v10575;

    // 0x181593ef1: shr rcx, 0x3c
    rcx = t163;

    // 0x181593ef5: mov r13, r15
    r13 = v10575;

    // 0x181593ef8: shr r13, 0x20
    r13 = t164;

    // 0x181593efc: shr r13, cl
    r13 = t165;

    // 0x181593eff: xor r13, r15
    r13 = t166;

    // 0x181593f02: imul r13, rdi
    r13 = t167;

    // 0x181593f06: xor r13, rsi
    r13 = t168;

    // 0x181593f13: xor rcx, r13
    rcx = t169;

    // 0x181593f1a: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9217;

    // 0x181593f20: mov rdx, qword ptr [rbp - 0x18]
    rdx = v9298;

    // 0x181593f38: sub r13, rax
    r13 = v10670;

    // 0x181593f3f: or rcx, r14
    rcx = t170;

    // 0x181593f47: sete cl
    rcx = t171;

    // 0x181593f4c: mov rdi, rcx
    rdi = v10695;

    // 0x181593f5d: mov r15, rbx
    r15 = v10372;

    // 0x181593f60: xor r15, rdx
    r15 = t172;

    // 0x181593f63: imul r15, rdx
    r15 = t173;

    // 0x181593f67: mov rcx, r15
    rcx = v10726;

    // 0x181593f6a: shr rcx, 0x3c
    rcx = t174;

    // 0x181593f6e: mov rbx, r15
    rbx = v10726;

    // 0x181593f71: shr rbx, 0x20
    rbx = t175;

    // 0x181593f75: shr rbx, cl
    rbx = t176;

    // 0x181593f78: xor rbx, r15
    rbx = t177;

    // 0x181593f7b: imul rbx, rdx
    rbx = t178;

    // 0x181593f7f: xor rbx, rsi
    rbx = t179;

    // 0x181593f86: add r13, rax
    r13 = v10631;

    // 0x181593f89: mov rax, rbx
    rax = v10766;

    // 0x181593f8c: sub rax, r13
    rax = v10792;

    // 0x181593f99: add rdx, rax
    rdx = t180;

    // 0x181593faa: sub rsi, r13
    rsi = v10816;

    // 0x181593fad: sub rsi, rdx
    rsi = v10818;

    // 0x181593fb7: mov rax, qword ptr [rbp - 8]
    rax = v10162;

    // 0x181593fbb: mov rax, qword ptr [rax + r14]
    rax = v3235;

    // 0x181593fc3: mov rax, qword ptr [rbp - 0x48]
    rax = v10177;

    // 0x181593fc7: mov rax, qword ptr [rax + r14]
    rax = v3235;

    // 0x181593fcf: mov rax, qword ptr [r11 + r14]
    rax = v3235;

    // 0x181593fd7: mov rax, qword ptr [rbp - 0x30]
    rax = v10198;

    // 0x181593fdb: mov rax, qword ptr [rax + r14]
    rax = v3235;

    // 0x181593fe3: mov rdi, qword ptr [r10 + r14]
    rdi = v3235;

    // 0x181593ff1: mov r11, rdi
    r11 = v10894;

    // 0x181593ff4: xor r11, r9
    r11 = t181;

    // 0x181593ff7: imul r11, r9
    r11 = t182;

    // 0x181593ffb: mov rcx, r11
    rcx = v10907;

    // 0x181593ffe: shr rcx, 0x3c
    rcx = t183;

    // 0x181594002: mov rax, r11
    rax = v10907;

    // 0x181594005: shr rax, 0x20
    rax = t184;

    // 0x181594009: shr rax, cl
    rax = t185;

    // 0x181594016: mov rbx, rdi
    rbx = v10894;

    // 0x181594019: xor rbx, r15
    rbx = t186;

    // 0x18159401c: imul rbx, r15
    rbx = t187;

    // 0x181594020: mov rcx, rbx
    rcx = v10947;

    // 0x181594023: shr rcx, 0x3c
    rcx = t188;

    // 0x181594027: mov r10, rbx
    r10 = v10947;

    // 0x18159402a: shr r10, 0x20
    r10 = t189;

    // 0x18159402e: shr r10, cl
    r10 = t190;

    // 0x181594031: xor rax, r11
    rax = t191;

    // 0x181594034: imul rax, r9
    rax = t192;

    // 0x181594038: xor r10, rbx
    r10 = t193;

    // 0x18159403b: imul r10, r15
    r10 = t194;

    // 0x18159403f: xor r10, rax
    r10 = t195;

    // 0x18159404c: xor r9, r10
    r9 = t196;

    // 0x181594059: mov r11, rdi
    r11 = v10894;

    // 0x18159405c: xor r11, r10
    r11 = t197;

    // 0x18159405f: imul r11, r10
    r11 = t198;

    // 0x181594063: mov rcx, r11
    rcx = v11025;

    // 0x181594066: shr rcx, 0x3c
    rcx = t199;

    // 0x18159406a: mov rbx, r11
    rbx = v11025;

    // 0x18159406d: shr rbx, 0x20
    rbx = t200;

    // 0x181594071: shr rbx, cl
    rbx = t201;

    // 0x181594074: xor rbx, r11
    rbx = t202;

    // 0x181594077: imul rbx, r10
    rbx = t203;

    // 0x18159407b: xor rbx, rax
    rbx = t204;

    // 0x181594088: xor rcx, rbx
    rcx = t205;

    // 0x18159408b: mov r8, qword ptr [rbp - 0x38]
    r8 = v9460;

    // 0x18159409d: or rcx, r9
    rcx = t206;

    // 0x1815940a0: sete r15b
    r15 = t207;

    // 0x1815940b5: mov r9, rdi
    r9 = v10894;

    // 0x1815940b8: xor r9, r8
    r9 = t208;

    // 0x1815940bb: imul r9, r8
    r9 = t209;

    // 0x1815940bf: mov rcx, r9
    rcx = v11136;

    // 0x1815940c2: shr rcx, 0x3c
    rcx = t210;

    // 0x1815940c6: mov r10, r9
    r10 = v11136;

    // 0x1815940c9: shr r10, 0x20
    r10 = t211;

    // 0x1815940cd: shr r10, cl
    r10 = t212;

    // 0x1815940d0: xor r10, r9
    r10 = t213;

    // 0x1815940d3: imul r10, r8
    r10 = t214;

    // 0x1815940d7: xor r10, rax
    r10 = t215;

    // 0x1815940ea: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10219;

    // 0x1815940ee: mov rcx, qword ptr [rcx + r14]
    rcx = v3235;

    // 0x1815940f6: sete r12b
    r12 = t216;

    // 0x181594104: mov r10, rdi
    r10 = v10894;

    // 0x181594107: xor r10, r8
    r10 = t217;

    // 0x18159410a: imul r10, r8
    r10 = t218;

    // 0x18159410e: mov rcx, r10
    rcx = v11228;

    // 0x181594111: shr rcx, 0x3c
    rcx = t219;

    // 0x181594115: mov rdi, r10
    rdi = v11228;

    // 0x181594118: shr rdi, 0x20
    rdi = t220;

    // 0x18159411c: shr rdi, cl
    rdi = t221;

    // 0x181594126: xor rdi, r10
    rdi = t222;

    // 0x181594129: imul rdi, r8
    rdi = t223;

    // 0x18159412d: xor rdi, rax
    rdi = t224;

    // 0x181594134: mov rax, rdi
    rax = v11277;

    // 0x181594137: sub rax, r13
    rax = v11295;

    // 0x18159413a: sub rax, rdx
    rax = v11297;

    // 0x18159413d: sub rax, rsi
    rax = v11305;

    // 0x18159414a: add rcx, rax
    rcx = t225;

    // 0x18159414d: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9139;

    // 0x181594151: add r13, rdi
    r13 = v11331;

    // 0x181594154: add r13, rdx
    r13 = v11333;

    // 0x181594157: add r13, rsi
    r13 = v11341;

    // 0x18159416b: add r13, rcx
    r13 = v11363;

    // 0x18159416e: mov r15, qword ptr [rbp - 0x88]
    r15 = v9374;

    // 0x181594175: mov rax, r15
    rax = v11379;

    // 0x181594178: mov r8, qword ptr [rbp - 0x98]
    r8 = v9152;

    // 0x18159417f: or rax, r8
    rax = v11383;

    // 0x181594182: lea rcx, [r15 + r8]
    rcx = v11383;

    // 0x181594186: mov rdx, rcx
    rdx = v11392;

    // 0x181594196: mov rsi, r15
    rsi = v11379;

    // 0x18159419c: and rdx, rax
    rdx = t226;

    // 0x1815941a3: mov r10, r8
    r10 = v11383;

    // 0x1815941a6: shr r10, 0x29
    r10 = t227;

    // 0x1815941ad: or ebx, r10d
    rbx = t228;

    // 0x1815941b3: adc r15d, r10d
    r15 = t229;

    // 0x1815941bc: sbb r15d, ebx
    r15 = t230;

    // 0x1815941bf: shl r15, 0x29
    r15 = t231;

    // 0x1815941c3: or r15, rcx
    r15 = v11489;

    // 0x1815941c6: mov r10, r15
    r10 = v11496;

    // 0x1815941d3: mov rbx, qword ptr [rbp - 0x28]
    rbx = v9217;

    // 0x1815941da: mov rcx, qword ptr [rbp - 0x10]
    rcx = v10234;

    // 0x1815941f5: sub r8, r15
    r8 = t232;

    // 0x1815941f8: mov rcx, qword ptr [rbp - 0x60]
    rcx = v10641;

    // 0x1815941fc: or rcx, qword ptr [rbp - 0x18]
    rcx = v10695;

    // 0x18159420e: mov rax, qword ptr [rbp - 0x20]
    rax = v10350;

    // 0x181594220: add r9, rdi
    r9 = v11584;

    // 0x181594227: or rcx, rax
    rcx = v11578;

    // 0x18159422e: mov r15, r12
    r15 = v11259;

    // 0x181594231: mov rsi, r12
    rsi = v11259;

    // 0x181594234: or rsi, r11
    rsi = v11092;

    // 0x181594237: mov rax, qword ptr [rbp - 0x68]
    rax = v10866;

    // 0x18159423b: sub rax, r10
    rax = t233;

    // 0x18159423e: sub rax, r8
    rax = v11622;

    // 0x181594241: add r8, r10
    r8 = v11503;

    // 0x181594248: add rax, r8
    rax = v11638;

    // 0x18159424b: mov r12, qword ptr [rbp - 0x78]
    r12 = v9102;

    // 0x181594258: mov rax, qword ptr [rbp - 0x50]
    rax = v9165;

    // 0x18159425c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v9344;

    // 0x181594263: sub rax, r8
    rax = t234;

    // 0x181594266: or r11, rcx
    r11 = v11598;

    // 0x181594269: or r11, r15
    r11 = v11609;

    // 0x181594270: add rax, r8
    rax = v11684;

    // 0x181594278: mov rax, qword ptr [rbp - 0xd0]
    rax = v9191;

    // 0x18159427f: sub rax, r10
    rax = t235;

    // 0x181594286: add rax, r10
    rax = v11503;

    // 0x18159429b: mov rax, qword ptr [rbp - 0xd8]
    rax = v9204;

    // 0x1815942a2: sub rax, r10
    rax = t236;

    // 0x1815942af: add rbx, rax
    rbx = t237;

    // 0x1815942c3: add rax, rbx
    rax = v11795;

    // 0x1815942ce: mov rax, qword ptr [rbp - 0xc0]
    rax = v9281;

    // 0x1815942d5: mov r10, qword ptr [rbp - 0x30]
    r10 = v10894;

    // 0x1815942d9: sub r10, rax
    r10 = t238;

    // 0x1815942e0: add r10, rax
    r10 = v11826;

    // 0x1815942eb: mov r10, qword ptr [rbp - 0xb0]
    r10 = v9331;

    // 0x1815942f2: mov eax, r10d
    rax = t239;

    // 0x1815942f5: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9318;

    // 0x1815942fc: sub rbx, rax
    rbx = t240;

    // 0x181594303: add rbx, rax
    rbx = v11864;

    // 0x18159430e: mov rax, qword ptr [rbp - 0x70]
    rax = v10838;

    // 0x181594312: sub rax, r10
    rax = t241;

    // 0x181594319: add rax, r10
    rax = v11861;

    // 0x181594324: mov rax, qword ptr [rbp - 0x48]
    rax = v10881;

    // 0x181594328: sub rax, r8
    rax = t242;

    // 0x18159432f: add rax, r8
    rax = v11684;

    // 0x18159433a: mov r11, qword ptr [rbp - 0x90]
    r11 = v9357;

    // 0x181594341: mov r8, qword ptr [rbp - 0xa0]
    r8 = v9544;

    // 0x181594348: sub r11, r8
    r11 = v11965;

    // 0x18159434f: mov r10, qword ptr [rbp - 0xc8]
    r10 = v9359;

    // 0x181594356: mov eax, r10d
    rax = t243;

    // 0x181594359: sub rax, r8
    rax = v11984;

    // 0x18159435c: sub rax, r11
    rax = v11986;

    // 0x181594363: add rax, r11
    rax = v11977;

    // 0x181594366: add rax, r8
    rax = v11967;

    // 0x181594371: mov rax, qword ptr [rbp - 8]
    rax = v10853;

    // 0x181594375: sub rax, r10
    rax = t244;

    // 0x18159437c: add rax, r10
    rax = v11981;

    // 0x181594387: add rdx, qword ptr [rbp - 0x10]
    rdx = v11518;

    // 0x18159438b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11202;

    // 0x18159438f: sub rcx, rdx
    rcx = t245;

    // 0x18159439c: add rax, rcx
    rax = t246;

    // 0x1815943b0: add rcx, rax
    rcx = v12096;

    // 0x1815943c5: add rax, qword ptr [rbp - 0x80]
    rax = t247;

    // 0x1815943dc: mov r10, qword ptr [rbp - 0x58]
    r10 = v9139;

    // 0x1815943e0: mov r11, qword ptr [rbp - 0xe0]
    r11 = v9178;

    // 0x1815943ed: sub rcx, rax
    rcx = v12162;

    // 0x181594401: add rax, r10
    rax = v12154;

    // 0x181594404: add rax, rdx
    rax = v12192;

    // 0x18159442c: add rax, qword ptr [rbp - 0x38]
    rax = t248;

    // 0x181594437: add r10, rax
    r10 = v12251;

    // 0x18159444e: sub rdi, r9
    rdi = v11580;

    // 0x18159445b: add rax, rdi
    rax = v12298;

    // 0x181594462: add r14, r11
    r14 = v12152;

    // 0x181594465: add r14, r9
    r14 = v12312;

    // 0x181594468: add r14, rax
    r14 = v12320;

    // 0x181594482: pop rbp
    rbp = v9112;

    // 0x1803ea7f8: mov rsp, r12
    rsp = v11658;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11650;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11712;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11745;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11807;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8085;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11842;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11880;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11913;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v11946;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v12014;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v12047;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801ddadf: mov r15, r8
    r15 = v12386;

    // 0x1801ddae2: mov r14, rdx
    r14 = v12396;

    // 0x1801ddae5: mov rax, rcx
    rax = v12394;

    // 0x1801ddae8: mov bl, byte ptr [rsp + 0x128]
    rbx = t249;

    // 0x1801ddaef: mov rsi, qword ptr [rsp + 0x120]
    rsi = v9593;

    // 0x1801ddb01: imul r8, rdx
    r8 = t250;

    // 0x1801ddb05: mov rdi, r8
    rdi = v12574;

    // 0x1801ddb08: shr rdi, 0x20
    rdi = t251;

    // 0x1801ddb0c: mov rcx, r8
    rcx = v12574;

    // 0x1801ddb0f: shr rcx, 0x3c
    rcx = t252;

    // 0x1801ddb13: shr rdi, cl
    rdi = t253;

    // 0x1801ddb16: xor rdi, r8
    rdi = t254;

    // 0x1801ddb19: imul rdi, rdx
    rdi = t255;

    // 0x1801ddb1d: xor rdi, r15
    rdi = t256;

    // 0x1801ddb24: or rsi, rax
    rsi = v12566;

    // 0x1801ddb31: lea r13, [rsi + 0x23e0]
    r13 = t257;

    // 0x1801ddb42: imul rax, rdi
    rax = t258;

    // 0x1801ddb50: xor rcx, r15
    rcx = t259;

    // 0x1801ddb53: xor rcx, rax
    rcx = t260;

    // 0x1801ddb60: imul rax, rdi
    rax = t261;

    // 0x1801ddb6b: sub r8, rax
    r8 = t262;

    // 0x1801ddb6e: mov rdx, r13
    rdx = v12649;

    // 0x1801ddb71: call r8
    rsp = 0x7fff001feef8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t263;
    *(uint8_t*)0x7fff001fee4e = t264;
    *(uint8_t*)0x7fff001fee4d = t265;
    *(uint8_t*)0x7fff001fee4c = t266;
    *(uint8_t*)0x7fff001fee4b = t267;
    *(uint8_t*)0x7fff001fee4a = t268;
    *(uint8_t*)0x7fff001fee49 = t269;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t270;
    *(uint8_t*)0x7fff001fee7e = t271;
    *(uint8_t*)0x7fff001fee7d = t272;
    *(uint8_t*)0x7fff001fee7c = t273;
    *(uint8_t*)0x7fff001fee7b = t274;
    *(uint8_t*)0x7fff001fee7a = t275;
    *(uint8_t*)0x7fff001fee79 = t276;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t277;
    *(uint8_t*)0x7fff001fee26 = t278;
    *(uint8_t*)0x7fff001fee25 = t279;
    *(uint8_t*)0x7fff001fee24 = t280;
    *(uint8_t*)0x7fff001fee23 = t281;
    *(uint8_t*)0x7fff001fee22 = t282;
    *(uint8_t*)0x7fff001fee21 = t283;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t284;
    *(uint8_t*)0x7fff001feebe = t285;
    *(uint8_t*)0x7fff001feebd = t286;
    *(uint8_t*)0x7fff001feebc = t287;
    *(uint8_t*)0x7fff001feebb = t288;
    *(uint8_t*)0x7fff001feeba = t289;
    *(uint8_t*)0x7fff001feeb9 = t290;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t291;
    *(uint8_t*)0x7fff001feec6 = t292;
    *(uint8_t*)0x7fff001feec5 = t293;
    *(uint8_t*)0x7fff001feec4 = t294;
    *(uint8_t*)0x7fff001feec3 = t295;
    *(uint8_t*)0x7fff001feec2 = t296;
    *(uint8_t*)0x7fff001feec1 = t297;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t298;
    *(uint8_t*)0x7fff001feee6 = t299;
    *(uint8_t*)0x7fff001feee5 = t300;
    *(uint8_t*)0x7fff001feee4 = t301;
    *(uint8_t*)0x7fff001feee3 = t302;
    *(uint8_t*)0x7fff001feee2 = t303;
    *(uint8_t*)0x7fff001feee1 = t304;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t305;
    *(uint8_t*)0x7fff001feefe = t306;
    *(uint8_t*)0x7fff001feefd = t307;
    *(uint8_t*)0x7fff001feefc = t308;
    *(uint8_t*)0x7fff001feefb = t309;
    *(uint8_t*)0x7fff001feefa = t310;
    *(uint8_t*)0x7fff001feef9 = t311;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t312;
    *(uint8_t*)0x7fff001fef0e = t313;
    *(uint8_t*)0x7fff001fef0d = t314;
    *(uint8_t*)0x7fff001fef0c = t315;
    *(uint8_t*)0x7fff001fef0b = t316;
    *(uint8_t*)0x7fff001fef0a = t317;
    *(uint8_t*)0x7fff001fef09 = t318;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t319;
    *(uint8_t*)0x7fff001fef36 = t320;
    *(uint8_t*)0x7fff001fef35 = t321;
    *(uint8_t*)0x7fff001fef34 = t322;
    *(uint8_t*)0x7fff001fef33 = t323;
    *(uint8_t*)0x7fff001fef32 = t324;
    *(uint8_t*)0x7fff001fef31 = t325;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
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

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t326;
    *(uint8_t*)0x7fff001fef66 = t327;
    *(uint8_t*)0x7fff001fef65 = t328;
    *(uint8_t*)0x7fff001fef64 = t329;
    *(uint8_t*)0x7fff001fef63 = t330;
    *(uint8_t*)0x7fff001fef62 = t331;
    *(uint8_t*)0x7fff001fef61 = t332;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t333;
    *(uint8_t*)0x7fff001fef7e = t334;
    *(uint8_t*)0x7fff001fef7d = t335;
    *(uint8_t*)0x7fff001fef7c = t336;
    *(uint8_t*)0x7fff001fef7b = t337;
    *(uint8_t*)0x7fff001fef7a = t338;
    *(uint8_t*)0x7fff001fef79 = t339;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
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

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t340;
    *(uint8_t*)0x7fff001fefbe = t341;
    *(uint8_t*)0x7fff001fefbd = t342;
    *(uint8_t*)0x7fff001fefbc = t343;
    *(uint8_t*)0x7fff001fefbb = t344;
    *(uint8_t*)0x7fff001fefba = t345;
    *(uint8_t*)0x7fff001fefb9 = t346;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803c874c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180022b7b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180022b8c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f37196: push rbp
    *(uint8_t*)0x7fff001fee37 = t340;
    *(uint8_t*)0x7fff001fee36 = t341;
    *(uint8_t*)0x7fff001fee35 = t342;
    *(uint8_t*)0x7fff001fee34 = t343;
    *(uint8_t*)0x7fff001fee33 = t344;
    *(uint8_t*)0x7fff001fee32 = t345;
    *(uint8_t*)0x7fff001fee31 = t346;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f371a5: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180f371b1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x7f;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xb6;
    *(uint64_t*)0x7fff001fed28 = v2805;

    // 0x180f371d4: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9a530b884c1fef75;

    // 0x180f371da: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2839;

    // 0x180f371ee: cmp r13, rax
    *(bytes<0>*)<sym> = 0x9a530b884c1fef76;

    // 0x180f37215: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = t347;
    *(uint8_t*)0x7fff001fedb6 = t348;
    *(uint8_t*)0x7fff001fedb5 = t349;
    *(uint8_t*)0x7fff001fedb4 = t350;
    *(uint8_t*)0x7fff001fedb3 = t351;
    *(uint8_t*)0x7fff001fedb2 = t352;
    *(uint8_t*)0x7fff001fedb1 = t353;
    *(uint64_t*)0x7fff001fedb0 = v2884;

    // 0x180f37255: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t354;
    *(uint8_t*)0x7fff001fed8e = t355;
    *(uint8_t*)0x7fff001fed8d = t356;
    *(uint8_t*)0x7fff001fed8c = t357;
    *(uint8_t*)0x7fff001fed8b = t358;
    *(uint8_t*)0x7fff001fed8a = t359;
    *(uint8_t*)0x7fff001fed89 = t360;
    *(uint64_t*)0x7fff001fed88 = v2966;

    // 0x180f37264: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t361;
    *(uint8_t*)0x7fff001fecbe = t362;
    *(uint8_t*)0x7fff001fecbd = t363;
    *(uint8_t*)0x7fff001fecbc = t364;
    *(uint8_t*)0x7fff001fecbb = t365;
    *(uint8_t*)0x7fff001fecba = t366;
    *(uint8_t*)0x7fff001fecb9 = t367;
    *(uint64_t*)0x7fff001fecb8 = v2985;

    // 0x180f37270: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t368;
    *(uint8_t*)0x7fff001fecd6 = t369;
    *(uint8_t*)0x7fff001fecd5 = t370;
    *(uint8_t*)0x7fff001fecd4 = t371;
    *(uint8_t*)0x7fff001fecd3 = t372;
    *(uint8_t*)0x7fff001fecd2 = t373;
    *(uint8_t*)0x7fff001fecd1 = t374;
    *(uint64_t*)0x7fff001fecd0 = v3004;

    // 0x180f3727f: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t375;
    *(uint8_t*)0x7fff001fecc6 = t376;
    *(uint8_t*)0x7fff001fecc5 = t377;
    *(uint8_t*)0x7fff001fecc4 = t378;
    *(uint8_t*)0x7fff001fecc3 = t379;
    *(uint8_t*)0x7fff001fecc2 = t380;
    *(uint8_t*)0x7fff001fecc1 = t381;
    *(uint64_t*)0x7fff001fecc0 = v3017;

    // 0x180f37296: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t382;
    *(uint8_t*)0x7fff001feca6 = t383;
    *(uint8_t*)0x7fff001feca5 = t384;
    *(uint8_t*)0x7fff001feca4 = t385;
    *(uint8_t*)0x7fff001feca3 = t386;
    *(uint8_t*)0x7fff001feca2 = t387;
    *(uint8_t*)0x7fff001feca1 = t388;
    *(uint64_t*)0x7fff001feca0 = v3032;

    // 0x180f372a5: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3045;

    // 0x180f372b4: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t389;
    *(uint8_t*)0x7fff001fec96 = t390;
    *(uint8_t*)0x7fff001fec95 = t391;
    *(uint8_t*)0x7fff001fec94 = t392;
    *(uint8_t*)0x7fff001fec93 = t393;
    *(uint8_t*)0x7fff001fec92 = t394;
    *(uint8_t*)0x7fff001fec91 = t395;
    *(uint64_t*)0x7fff001fec90 = v3058;

    // 0x180f372c3: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3071;

    // 0x180f372d2: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3084;

    // 0x180f372e7: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3099;

    // 0x180f37304: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3114;

    // 0x180f3732c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t396;
    *(uint8_t*)0x7fff001fedf6 = t397;
    *(uint8_t*)0x7fff001fedf5 = t398;
    *(uint8_t*)0x7fff001fedf4 = t399;
    *(uint8_t*)0x7fff001fedf3 = t400;
    *(uint8_t*)0x7fff001fedf2 = t401;
    *(uint8_t*)0x7fff001fedf1 = t402;
    *(uint64_t*)0x7fff001fedf0 = v3168;

    // 0x180f37336: mov edx, edi
    *(bytes<0>*)<sym> = t403;

    // 0x180f37338: and edx, r8d
    *(bytes<0>*)<sym> = t404;

    // 0x180f3733b: mov dword ptr [rbp - 0x24], edx
    *(uint8_t*)0x7fff001fee0f = t405;
    *(uint8_t*)0x7fff001fee0e = t406;
    *(uint8_t*)0x7fff001fee0d = t407;
    *(uint8_t*)0x7fff001fee0c = t408;
    *(uint32_t*)0x7fff001fee0c = v3194;

    // 0x180f3733e: lea edx, [rdi + 0x10]
    *(bytes<0>*)<sym> = t409;

    // 0x180f37341: and edx, r8d
    *(bytes<0>*)<sym> = t410;

    // 0x180f3734a: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t411;
    *(uint8_t*)0x7fff001fedde = t412;
    *(uint8_t*)0x7fff001feddd = t413;
    *(uint8_t*)0x7fff001feddc = t414;
    *(uint8_t*)0x7fff001feddb = t415;
    *(uint8_t*)0x7fff001fedda = t416;
    *(uint8_t*)0x7fff001fedd9 = t417;
    *(uint64_t*)0x7fff001fedd8 = v2818;

    // 0x180f37352: mov edi, r9d
    *(bytes<0>*)<sym> = t418;

    // 0x180f37355: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t419;
    *(uint8_t*)0x7fff001fed4e = t420;
    *(uint8_t*)0x7fff001fed4d = t421;
    *(uint8_t*)0x7fff001fed4c = t422;
    *(uint8_t*)0x7fff001fed4b = t423;
    *(uint8_t*)0x7fff001fed4a = t424;
    *(uint8_t*)0x7fff001fed49 = t425;
    *(uint64_t*)0x7fff001fed48 = v3235;

    // 0x180f3735c: and edi, r8d
    *(bytes<0>*)<sym> = t426;

    // 0x180f3735f: mov dword ptr [rbp - 0x28], edi
    *(uint8_t*)0x7fff001fee0b = t427;
    *(uint8_t*)0x7fff001fee0a = t428;
    *(uint8_t*)0x7fff001fee09 = t429;
    *(uint32_t*)0x7fff001fee08 = v3256;

    // 0x180f37364: cmp edx, 0x10
    *(bytes<0>*)<sym> = t430;

    // 0x180f3736b: lea r8d, [rdi + r9]
    *(bytes<0>*)<sym> = t431;

    // 0x180f37380: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t432;
    *(uint8_t*)0x7fff001fed56 = t433;
    *(uint8_t*)0x7fff001fed55 = t434;
    *(uint8_t*)0x7fff001fed54 = t435;
    *(uint8_t*)0x7fff001fed53 = t436;
    *(uint8_t*)0x7fff001fed52 = t437;
    *(uint8_t*)0x7fff001fed51 = t438;
    *(uint64_t*)0x7fff001fed50 = v3309;

    // 0x180f37387: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = t439;

    // 0x180f37398: movzx edi, dil
    *(bytes<0>*)<sym> = t440;
    *(bytes<0>*)<sym> = t441;

    // 0x180f373b7: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3387;

    // 0x180f3740c: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3469;

    // 0x180f37471: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3597;

    // 0x180f37488: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v3421;

    // 0x180f3749d: mov qword ptr [rbp - 0x158], r12
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v2673;

    // 0x180f374b8: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v3495;

    // 0x180f374d2: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3719;

    // 0x180f3751b: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2a2ad9733261ba70;

    // 0x180f37522: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3821;

    // 0x180f3756a: mov qword ptr [rdx + rax], r8
    *(uint64_t*)0x7fff001fed60 = v3866;

    // 0x180f375b0: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x96;
    *(uint8_t*)0x7fff001fecce = 0xc2;
    *(uint8_t*)0x7fff001feccd = 0xb3;
    *(uint8_t*)0x7fff001feccc = 0x61;
    *(uint8_t*)0x7fff001feccb = 0xc;
    *(uint8_t*)0x7fff001fecca = 0xb7;
    *(uint8_t*)0x7fff001fecc9 = 0xb5;
    *(uint64_t*)0x7fff001fecc8 = v3960;

    // 0x180f375c6: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x8e;
    *(uint8_t*)0x7fff001fecb6 = 0xd4;
    *(uint8_t*)0x7fff001fecb5 = 0xb9;
    *(uint8_t*)0x7fff001fecb4 = 0xcd;
    *(uint8_t*)0x7fff001fecb3 = 0xf9;
    *(uint8_t*)0x7fff001fecb2 = 0xa1;
    *(uint8_t*)0x7fff001fecb1 = 0x13;
    *(uint64_t*)0x7fff001fecb0 = v3987;

    // 0x180f375d1: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4006;

    // 0x180f375e6: movdqu xmmword ptr [rdx + rax], xmm0
    *(uint128_t*)0x7fff001fed60 = 0x8ed4b9cdf9a113d8;

    // 0x180f37617: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7fff001fed67 = t442;
    *(uint8_t*)0x7fff001fed66 = t443;
    *(uint8_t*)0x7fff001fed65 = t444;
    *(uint8_t*)0x7fff001fed64 = t445;
    *(uint8_t*)0x7fff001fed63 = t446;
    *(uint8_t*)0x7fff001fed62 = t447;
    *(uint8_t*)0x7fff001fed61 = t448;
    *(uint64_t*)0x7fff001fed60 = v4093;

    // 0x180f37688: mov qword ptr [rdx + rsi], rax
    *(uint64_t*)0x7fff001fed60 = v4205;

    // 0x180f3768c: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4205;

    // 0x180f376a3: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3930;

    // 0x180f376b8: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3845;

    // 0x180f376bf: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v3562;

    // 0x180f376c7: mov qword ptr [rdx + rsi], rax
    *(uint64_t*)0x7fff001fed60 = v4205;

    // 0x180f376d8: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2820;

    // 0x180f376f2: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = t449;
    *(uint8_t*)0x7fff001fee26 = t450;
    *(uint8_t*)0x7fff001fee25 = t451;
    *(uint8_t*)0x7fff001fee24 = t452;
    *(uint8_t*)0x7fff001fee23 = t453;
    *(uint8_t*)0x7fff001fee22 = t454;
    *(uint8_t*)0x7fff001fee21 = t455;
    *(uint64_t*)0x7fff001fee20 = v4378;

    // 0x180f37759: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37762: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37796: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f377a9: test r12d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f377bc: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f378ca: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f378da: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5044;

    // 0x180f37938: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fec70 = v5151;

    // 0x180f379f0: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t456;
    *(uint8_t*)0x7fff001fee26 = t457;
    *(uint8_t*)0x7fff001fee25 = t458;
    *(uint8_t*)0x7fff001fee24 = t459;
    *(uint8_t*)0x7fff001fee23 = t460;
    *(uint8_t*)0x7fff001fee22 = t461;
    *(uint8_t*)0x7fff001fee21 = t462;
    *(uint64_t*)0x7fff001fee20 = v5338;

    // 0x180f379f4: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2869;

    // 0x180f37a0f: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v5388;

    // 0x180f37a22: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0x1b60eb98;

    // 0x180f37a30: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5439;

    // 0x180f37a50: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5225;

    // 0x180f37a67: cmp eax, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37a70: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37aa2: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37ab9: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37ac3: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37b5c: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v5894;

    // 0x180f37ba1: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5981;

    // 0x180f37beb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f37bf1: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v6092;

    // 0x180f37c3d: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6167;

    // 0x180f37c44: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t463;
    *(uint8_t*)0x7fff001fecfe = t464;
    *(uint8_t*)0x7fff001fecfd = t465;
    *(uint8_t*)0x7fff001fecfc = t466;
    *(uint8_t*)0x7fff001fecfb = t467;
    *(uint8_t*)0x7fff001fecfa = t468;
    *(uint8_t*)0x7fff001fecf9 = t469;
    *(uint64_t*)0x7fff001fecf8 = v6186;

    // 0x180f37c6b: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x7d;
    *(uint8_t*)0x7fff001fecee = 0x2e;
    *(uint8_t*)0x7fff001feced = 0x16;
    *(uint8_t*)0x7fff001fecec = 0xc;
    *(uint8_t*)0x7fff001feceb = 0xda;
    *(uint8_t*)0x7fff001fecea = 0x26;
    *(uint8_t*)0x7fff001fece9 = 0xdb;
    *(uint64_t*)0x7fff001fece8 = v6218;

    // 0x180f37dcf: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v6627;

    // 0x180f37ddd: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6654;

    // 0x180f37deb: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v6675;

    // 0x180f37e05: mov dword ptr [rbp - 0xb4], edx
    *(uint32_t*)0x7fff001fed7c = 0xfb5f0c60;

    // 0x180f37e0b: add qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180f37e68: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x81eb07b5d3656792;

    // 0x180f37e99: mov qword ptr [rbp - 0x68], rbx
    *(uint64_t*)0x7fff001fedc8 = v6881;

    // 0x180f37ecb: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v6958;

    // 0x180f37ed2: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6977;

    // 0x180f37eeb: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v7010;

    // 0x180f37f4f: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7132;

    // 0x180f37f5a: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7150;

    // 0x180f37fe6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7318;

    // 0x180f37ffe: cmp rax, rcx
    *(bytes<0>*)<sym> = t470;

    // 0x180f38005: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7364;

    // 0x180f38058: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7433;

    // 0x180f38070: cmp r8, rax
    *(bytes<0>*)<sym> = t471;

    // 0x180f38076: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = t472;
    *(uint8_t*)0x7fff001fee2f = t472;

    // 0x180f380b3: mov dword ptr [rcx + r12], r13d
    *(uint32_t*)0x7fff001fed60 = 0xfb5f0c60;

    // 0x180f380be: mov r9d, r11d
    *(bytes<0>*)<sym> = t473;

    // 0x180f380d8: cmp r8, rax
    *(bytes<0>*)<sym> = t474;

    // 0x180f38159: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7744;

    // 0x180f3817d: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v7788;

    // 0x180f38199: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t475;
    *(uint8_t*)0x7fff001fed8e = t476;
    *(uint8_t*)0x7fff001fed8d = t477;
    *(uint8_t*)0x7fff001fed8c = t478;
    *(uint8_t*)0x7fff001fed8b = t479;
    *(uint8_t*)0x7fff001fed8a = t480;
    *(uint8_t*)0x7fff001fed89 = t481;
    *(uint64_t*)0x7fff001fed88 = v7816;

    // 0x180f381a0: lea edx, [r10 + 0x50]
    *(bytes<0>*)<sym> = t482;

    // 0x180f381a9: and edx, eax
    *(bytes<0>*)<sym> = t483;

    // 0x180f381ab: cmp edx, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t484;

    // 0x180f381b5: adc ecx, 0
    *(bytes<0>*)<sym> = t485;

    // 0x180f381c1: and esi, eax
    *(bytes<0>*)<sym> = t486;

    // 0x180f381c9: cmp esi, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t487;

    // 0x180f381d3: mov ecx, eax
    *(bytes<0>*)<sym> = t488;

    // 0x180f381d8: movzx ecx, cl
    *(bytes<0>*)<sym> = t489;
    *(bytes<0>*)<sym> = t490;

    // 0x180f3822c: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t491;
    *(uint8_t*)0x7fff001fed9e = t492;
    *(uint8_t*)0x7fff001fed9d = t493;
    *(uint8_t*)0x7fff001fed9c = t494;
    *(uint8_t*)0x7fff001fed9b = t495;
    *(uint8_t*)0x7fff001fed9a = t496;
    *(uint8_t*)0x7fff001fed99 = t497;
    *(uint64_t*)0x7fff001fed98 = v8011;

    // 0x180f38305: add ecx, r8d
    *(bytes<0>*)<sym> = t498;

    // 0x180f38308: and ecx, r10d
    *(bytes<0>*)<sym> = t499;

    // 0x180f38314: cmp dword ptr [rbp - 0x24], ecx
    *(bytes<0>*)<sym> = t500;

    // 0x180f3831a: add esi, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x180f38323: add r15d, esi
    *(bytes<0>*)<sym> = t502;

    // 0x180f38326: and r10d, r15d
    *(bytes<0>*)<sym> = t503;

    // 0x180f3833b: cmp dword ptr [rbp - 0x28], r10d
    *(bytes<0>*)<sym> = t504;

    // 0x180f3834a: mov qword ptr [r15], r10
    *(uint64_t*)0x7fff001fee40 = v8355;

    // 0x180f38354: mov qword ptr [r15 + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t505;
    *(uint8_t*)0x7fff001fee7e = t506;
    *(uint8_t*)0x7fff001fee7d = t507;
    *(uint8_t*)0x7fff001fee7c = t508;
    *(uint8_t*)0x7fff001fee7b = t509;
    *(uint8_t*)0x7fff001fee7a = t510;
    *(uint8_t*)0x7fff001fee79 = t511;
    *(uint64_t*)0x7fff001fee78 = v8368;

    // 0x180f3835f: mov qword ptr [r15 + 0x78], r10
    *(uint8_t*)0x7fff001feebf = t512;
    *(uint8_t*)0x7fff001feebe = t513;
    *(uint8_t*)0x7fff001feebd = t514;
    *(uint8_t*)0x7fff001feebc = t515;
    *(uint8_t*)0x7fff001feebb = t516;
    *(uint8_t*)0x7fff001feeba = t517;
    *(uint8_t*)0x7fff001feeb9 = t518;
    *(uint64_t*)0x7fff001feeb8 = v8381;

    // 0x180f38363: mov qword ptr [r15 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t519;
    *(uint8_t*)0x7fff001feec6 = t520;
    *(uint8_t*)0x7fff001feec5 = t521;
    *(uint8_t*)0x7fff001feec4 = t522;
    *(uint8_t*)0x7fff001feec3 = t523;
    *(uint8_t*)0x7fff001feec2 = t524;
    *(uint8_t*)0x7fff001feec1 = t525;
    *(uint64_t*)0x7fff001feec0 = v8073;

    // 0x180f3836a: mov qword ptr [r15 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = t526;
    *(uint8_t*)0x7fff001feee6 = t527;
    *(uint8_t*)0x7fff001feee5 = t528;
    *(uint8_t*)0x7fff001feee4 = t529;
    *(uint8_t*)0x7fff001feee3 = t530;
    *(uint8_t*)0x7fff001feee2 = t531;
    *(uint8_t*)0x7fff001feee1 = t532;
    *(uint64_t*)0x7fff001feee0 = v8085;

    // 0x180f38375: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = t533;

    // 0x180f38395: movzx esi, bl
    *(bytes<0>*)<sym> = t534;
    *(bytes<0>*)<sym> = t535;

    // 0x180f383b6: mov qword ptr [r15 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t536;
    *(uint8_t*)0x7fff001fef0e = t537;
    *(uint8_t*)0x7fff001fef0d = t538;
    *(uint8_t*)0x7fff001fef0c = t539;
    *(uint8_t*)0x7fff001fef0b = t540;
    *(uint8_t*)0x7fff001fef0a = t541;
    *(uint8_t*)0x7fff001fef09 = t542;
    *(uint64_t*)0x7fff001fef08 = v8517;

    // 0x180f38431: mov qword ptr [r15 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8687;

    // 0x180f38477: mov qword ptr [r15 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t543;
    *(uint8_t*)0x7fff001fefbe = t544;
    *(uint8_t*)0x7fff001fefbd = t545;
    *(uint8_t*)0x7fff001fefbc = t546;
    *(uint8_t*)0x7fff001fefbb = t547;
    *(uint8_t*)0x7fff001fefba = t548;
    *(uint8_t*)0x7fff001fefb9 = t549;
    *(uint64_t*)0x7fff001fefb8 = v8766;

    // 0x180f384f9: mov qword ptr [r15 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v8905;

    // 0x180f38500: mov qword ptr [r15 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v8897;

    // 0x180f3853e: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8983;

    // 0x1815939e1: push rbp
    *(uint8_t*)0x7fff001fee37 = t550;
    *(uint8_t*)0x7fff001fee36 = t551;
    *(uint8_t*)0x7fff001fee35 = t552;
    *(uint8_t*)0x7fff001fee34 = t553;
    *(uint8_t*)0x7fff001fee33 = t554;
    *(uint8_t*)0x7fff001fee32 = t555;
    *(uint8_t*)0x7fff001fee31 = t556;
    *(uint64_t*)0x7fff001fee30 = v9112;

    // 0x1815939f0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x30;
    *(uint8_t*)0x7fff001fedde = 0x6c;
    *(uint8_t*)0x7fff001feddd = 0x11;
    *(uint8_t*)0x7fff001feddc = 0x30;
    *(uint8_t*)0x7fff001feddb = 0xe3;
    *(uint8_t*)0x7fff001fedda = 0x8c;
    *(uint8_t*)0x7fff001fedd9 = 0x2;
    *(uint64_t*)0x7fff001fedd8 = v9139;

    // 0x1815939f9: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t557;
    *(uint8_t*)0x7fff001fed9e = t558;
    *(uint8_t*)0x7fff001fed9d = t559;
    *(uint8_t*)0x7fff001fed9c = t560;
    *(uint8_t*)0x7fff001fed9b = t561;
    *(uint8_t*)0x7fff001fed9a = t562;
    *(uint8_t*)0x7fff001fed99 = t563;
    *(uint64_t*)0x7fff001fed98 = v9152;

    // 0x181593a05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t564;
    *(uint8_t*)0x7fff001fede6 = t565;
    *(uint8_t*)0x7fff001fede5 = t566;
    *(uint8_t*)0x7fff001fede4 = t567;
    *(uint8_t*)0x7fff001fede3 = t568;
    *(uint8_t*)0x7fff001fede2 = t569;
    *(uint8_t*)0x7fff001fede1 = t570;
    *(uint64_t*)0x7fff001fede0 = v9165;

    // 0x181593a0e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v9178;

    // 0x181593a1a: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t571;
    *(uint8_t*)0x7fff001fed66 = t572;
    *(uint8_t*)0x7fff001fed65 = t573;
    *(uint8_t*)0x7fff001fed64 = t574;
    *(uint8_t*)0x7fff001fed63 = t575;
    *(uint8_t*)0x7fff001fed62 = t576;
    *(uint8_t*)0x7fff001fed61 = t577;
    *(uint64_t*)0x7fff001fed60 = v9191;

    // 0x181593a29: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t578;
    *(uint8_t*)0x7fff001fed5e = t579;
    *(uint8_t*)0x7fff001fed5d = t580;
    *(uint8_t*)0x7fff001fed5c = t581;
    *(uint8_t*)0x7fff001fed5b = t582;
    *(uint8_t*)0x7fff001fed5a = t583;
    *(uint8_t*)0x7fff001fed59 = t584;
    *(uint64_t*)0x7fff001fed58 = v9204;

    // 0x181593a51: cmp r11, rax
    *(bytes<0>*)<sym> = 0xd0fbb2c714141c8e;

    // 0x181593a82: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t585;
    *(uint8_t*)0x7fff001fed76 = t586;
    *(uint8_t*)0x7fff001fed75 = t587;
    *(uint8_t*)0x7fff001fed74 = t588;
    *(uint8_t*)0x7fff001fed73 = t589;
    *(uint8_t*)0x7fff001fed72 = t590;
    *(uint8_t*)0x7fff001fed71 = t591;
    *(uint64_t*)0x7fff001fed70 = v9281;

    // 0x181593aa6: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t592;
    *(uint8_t*)0x7fff001fed7e = t593;
    *(uint8_t*)0x7fff001fed7d = t594;
    *(uint8_t*)0x7fff001fed7c = t595;
    *(uint8_t*)0x7fff001fed7b = t596;
    *(uint8_t*)0x7fff001fed7a = t597;
    *(uint8_t*)0x7fff001fed79 = t598;
    *(uint64_t*)0x7fff001fed78 = v9318;

    // 0x181593ab5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t599;
    *(uint8_t*)0x7fff001fed86 = t600;
    *(uint8_t*)0x7fff001fed85 = t601;
    *(uint8_t*)0x7fff001fed84 = t602;
    *(uint8_t*)0x7fff001fed83 = t603;
    *(uint8_t*)0x7fff001fed82 = t604;
    *(uint8_t*)0x7fff001fed81 = t605;
    *(uint64_t*)0x7fff001fed80 = v9331;

    // 0x181593ac4: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t606;
    *(uint8_t*)0x7fff001fed8e = t607;
    *(uint8_t*)0x7fff001fed8d = t608;
    *(uint8_t*)0x7fff001fed8c = t609;
    *(uint8_t*)0x7fff001fed8b = t610;
    *(uint8_t*)0x7fff001fed8a = t611;
    *(uint8_t*)0x7fff001fed89 = t612;
    *(uint64_t*)0x7fff001fed88 = v9344;

    // 0x181593adb: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t613;
    *(uint8_t*)0x7fff001fed6e = t614;
    *(uint8_t*)0x7fff001fed6d = t615;
    *(uint8_t*)0x7fff001fed6c = t616;
    *(uint8_t*)0x7fff001fed6b = t617;
    *(uint8_t*)0x7fff001fed6a = t618;
    *(uint8_t*)0x7fff001fed69 = t619;
    *(uint64_t*)0x7fff001fed68 = v9359;

    // 0x181593af0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9374;

    // 0x181593b24: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v9298;

    // 0x181593b34: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7bc27e5cb80ba282;

    // 0x181593b76: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v9544;

    // 0x181593bab: mov qword ptr [rcx + rdi], r9
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v9593;

    // 0x181593beb: mov byte ptr [rdi + rcx], sil
    *(uint8_t*)0x7fff001ff028 = 0x1;

    // 0x181593c0f: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v9711;

    // 0x181593c23: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x21;
    *(uint8_t*)0x7fff001fee0e = 0xa5;
    *(uint8_t*)0x7fff001fee0d = 0x1;
    *(uint8_t*)0x7fff001fee0c = 0x80;
    *(uint8_t*)0x7fff001fee0b = 0x4;
    *(uint8_t*)0x7fff001fee0a = 0x73;
    *(uint8_t*)0x7fff001fee09 = 0xfc;
    *(uint64_t*)0x7fff001fee08 = v9217;

    // 0x181593c54: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v9789;

    // 0x181593c92: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9854;

    // 0x181593d4a: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v9357;

    // 0x181593d8d: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v9460;

    // 0x181593d99: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v10162;

    // 0x181593da1: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v10177;

    // 0x181593db1: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v10198;

    // 0x181593dc1: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v10219;

    // 0x181593dc8: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v10234;

    // 0x181593e1b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x450f095c3984507;

    // 0x181593e2b: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10350;

    // 0x181593f26: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v10641;

    // 0x181593f2a: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v9102;

    // 0x181593f4f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10695;

    // 0x181593f82: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t620;
    *(uint8_t*)0x7fff001fedb6 = t621;
    *(uint8_t*)0x7fff001fedb5 = t622;
    *(uint8_t*)0x7fff001fedb4 = t623;
    *(uint8_t*)0x7fff001fedb3 = t624;
    *(uint8_t*)0x7fff001fedb2 = t625;
    *(uint8_t*)0x7fff001fedb1 = t626;
    *(uint64_t*)0x7fff001fedb0 = v10766;

    // 0x181593fbf: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t627;
    *(uint8_t*)0x7fff001fedc6 = t628;
    *(uint8_t*)0x7fff001fedc5 = t629;
    *(uint8_t*)0x7fff001fedc4 = t630;
    *(uint8_t*)0x7fff001fedc3 = t631;
    *(uint8_t*)0x7fff001fedc2 = t632;
    *(uint8_t*)0x7fff001fedc1 = t633;
    *(uint64_t*)0x7fff001fedc0 = v10838;

    // 0x181593fcb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t634;
    *(uint8_t*)0x7fff001fee2e = t635;
    *(uint8_t*)0x7fff001fee2d = t636;
    *(uint8_t*)0x7fff001fee2c = t637;
    *(uint8_t*)0x7fff001fee2b = t638;
    *(uint8_t*)0x7fff001fee2a = t639;
    *(uint8_t*)0x7fff001fee29 = t640;
    *(uint64_t*)0x7fff001fee28 = v10853;

    // 0x181593fd3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t641;
    *(uint8_t*)0x7fff001fedce = t642;
    *(uint8_t*)0x7fff001fedcd = t643;
    *(uint8_t*)0x7fff001fedcc = t644;
    *(uint8_t*)0x7fff001fedcb = t645;
    *(uint8_t*)0x7fff001fedca = t646;
    *(uint8_t*)0x7fff001fedc9 = t647;
    *(uint64_t*)0x7fff001fedc8 = v10866;

    // 0x181593fdf: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t648;
    *(uint8_t*)0x7fff001fedee = t649;
    *(uint8_t*)0x7fff001feded = t650;
    *(uint8_t*)0x7fff001fedec = t651;
    *(uint8_t*)0x7fff001fedeb = t652;
    *(uint8_t*)0x7fff001fedea = t653;
    *(uint8_t*)0x7fff001fede9 = t654;
    *(uint64_t*)0x7fff001fede8 = v10881;

    // 0x1815940b1: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t655;
    *(uint8_t*)0x7fff001fee06 = t656;
    *(uint8_t*)0x7fff001fee05 = t657;
    *(uint8_t*)0x7fff001fee04 = t658;
    *(uint8_t*)0x7fff001fee03 = t659;
    *(uint8_t*)0x7fff001fee02 = t660;
    *(uint8_t*)0x7fff001fee01 = t661;
    *(uint64_t*)0x7fff001fee00 = v10894;

    // 0x1815940e7: cmp r10, rcx
    *(bytes<0>*)<sym> = t662;

    // 0x1815940f2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t663;
    *(uint8_t*)0x7fff001fedf6 = t664;
    *(uint8_t*)0x7fff001fedf5 = t665;
    *(uint8_t*)0x7fff001fedf4 = t666;
    *(uint8_t*)0x7fff001fedf3 = t667;
    *(uint8_t*)0x7fff001fedf2 = t668;
    *(uint8_t*)0x7fff001fedf1 = t669;
    *(uint64_t*)0x7fff001fedf0 = v11202;

    // 0x181594130: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t670;
    *(uint8_t*)0x7fff001fedfe = t671;
    *(uint8_t*)0x7fff001fedfd = t672;
    *(uint8_t*)0x7fff001fedfc = t673;
    *(uint8_t*)0x7fff001fedfb = t674;
    *(uint8_t*)0x7fff001fedfa = t675;
    *(uint8_t*)0x7fff001fedf9 = t676;
    *(uint64_t*)0x7fff001fedf8 = v11277;

    // 0x1815941ad: or ebx, r10d
    *(bytes<0>*)<sym> = t677;

    // 0x1815941b0: cmp rdx, rsi
    *(bytes<0>*)<sym> = v11415;

    // 0x1815941b3: adc r15d, r10d
    *(bytes<0>*)<sym> = t678;

    // 0x1815941b9: cmp rdx, rcx
    *(bytes<0>*)<sym> = v11415;

    // 0x1815941bc: sbb r15d, ebx
    *(bytes<0>*)<sym> = t679;

    // 0x1815941e1: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xba;
    *(uint8_t*)0x7fff001fee26 = 0xf;
    *(uint8_t*)0x7fff001fee25 = 0xf8;
    *(uint8_t*)0x7fff001fee24 = 0x3a;
    *(uint8_t*)0x7fff001fee23 = 0x20;
    *(uint8_t*)0x7fff001fee22 = 0x18;
    *(uint8_t*)0x7fff001fee21 = 0xb5;
    *(uint64_t*)0x7fff001fee20 = v11518;

    // 0x18159424f: mov qword ptr [r12], r13
    *(uint8_t*)0x7fff001fee47 = 0x41;
    *(uint8_t*)0x7fff001fee46 = 0xe4;
    *(uint8_t*)0x7fff001fee45 = 0xb3;
    *(uint8_t*)0x7fff001fee44 = 0xb1;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0x8e;
    *(uint8_t*)0x7fff001fee41 = 0x96;
    *(uint64_t*)0x7fff001fee40 = v11371;

    // 0x181594253: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t680;
    *(uint8_t*)0x7fff001fee4e = t681;
    *(uint8_t*)0x7fff001fee4d = t682;
    *(uint8_t*)0x7fff001fee4c = t683;
    *(uint8_t*)0x7fff001fee4b = t684;
    *(uint8_t*)0x7fff001fee4a = t685;
    *(uint8_t*)0x7fff001fee49 = t686;
    *(uint64_t*)0x7fff001fee48 = v11650;

    // 0x181594273: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t687;
    *(uint8_t*)0x7fff001fee7e = t688;
    *(uint8_t*)0x7fff001fee7d = t689;
    *(uint8_t*)0x7fff001fee7c = t690;
    *(uint8_t*)0x7fff001fee7b = t691;
    *(uint8_t*)0x7fff001fee7a = t692;
    *(uint8_t*)0x7fff001fee79 = t693;
    *(uint64_t*)0x7fff001fee78 = v11712;

    // 0x181594289: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t694;
    *(uint8_t*)0x7fff001feebe = t695;
    *(uint8_t*)0x7fff001feebd = t696;
    *(uint8_t*)0x7fff001feebc = t697;
    *(uint8_t*)0x7fff001feebb = t698;
    *(uint8_t*)0x7fff001feeba = t699;
    *(uint8_t*)0x7fff001feeb9 = t700;
    *(uint64_t*)0x7fff001feeb8 = v11745;

    // 0x1815942c6: mov qword ptr [r12 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v11807;

    // 0x1815942e3: mov qword ptr [r12 + 0xb8], r10
    *(uint8_t*)0x7fff001feeff = t701;
    *(uint8_t*)0x7fff001feefe = t702;
    *(uint8_t*)0x7fff001feefd = t703;
    *(uint8_t*)0x7fff001feefc = t704;
    *(uint8_t*)0x7fff001feefb = t705;
    *(uint8_t*)0x7fff001feefa = t706;
    *(uint8_t*)0x7fff001feef9 = t707;
    *(uint64_t*)0x7fff001feef8 = v11842;

    // 0x1815942f2: mov eax, r10d
    *(bytes<0>*)<sym> = t708;

    // 0x181594306: mov qword ptr [r12 + 0xc8], rbx
    *(uint8_t*)0x7fff001fef0f = t709;
    *(uint8_t*)0x7fff001fef0e = t710;
    *(uint8_t*)0x7fff001fef0d = t711;
    *(uint8_t*)0x7fff001fef0c = t712;
    *(uint8_t*)0x7fff001fef0b = t713;
    *(uint8_t*)0x7fff001fef0a = t714;
    *(uint8_t*)0x7fff001fef09 = t715;
    *(uint64_t*)0x7fff001fef08 = v11880;

    // 0x18159431c: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t716;
    *(uint8_t*)0x7fff001fef36 = t717;
    *(uint8_t*)0x7fff001fef35 = t718;
    *(uint8_t*)0x7fff001fef34 = t719;
    *(uint8_t*)0x7fff001fef33 = t720;
    *(uint8_t*)0x7fff001fef32 = t721;
    *(uint8_t*)0x7fff001fef31 = t722;
    *(uint64_t*)0x7fff001fef30 = v11913;

    // 0x181594332: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t723;
    *(uint8_t*)0x7fff001fef66 = t724;
    *(uint8_t*)0x7fff001fef65 = t725;
    *(uint8_t*)0x7fff001fef64 = t726;
    *(uint8_t*)0x7fff001fef63 = t727;
    *(uint8_t*)0x7fff001fef62 = t728;
    *(uint8_t*)0x7fff001fef61 = t729;
    *(uint64_t*)0x7fff001fef60 = v11946;

    // 0x181594356: mov eax, r10d
    *(bytes<0>*)<sym> = t730;

    // 0x181594369: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12014;

    // 0x18159437f: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = t731;
    *(uint8_t*)0x7fff001fefbe = t732;
    *(uint8_t*)0x7fff001fefbd = t733;
    *(uint8_t*)0x7fff001fefbc = t734;
    *(uint8_t*)0x7fff001fefbb = t735;
    *(uint8_t*)0x7fff001fefba = t736;
    *(uint8_t*)0x7fff001fefb9 = t737;
    *(uint64_t*)0x7fff001fefb8 = v12047;

    // 0x1815943b3: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12108;

    // 0x18159441a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12218;

    // 0x18159443a: mov qword ptr [r12 + 0x1a8], r10
    *(uint64_t*)0x7fff001fefe8 = v12259;

    // 0x1803ea7fb: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa8;
    *(uint64_t*)0x7fff001fee38 = 0x1803ea800;

    // 0x1803ea808: call 0x1801ddacc
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1803ea80d;

    // 0x1801ddacc: push r15
    *(uint8_t*)0x7fff001feff7 = t738;
    *(uint8_t*)0x7fff001feff6 = t739;
    *(uint8_t*)0x7fff001feff5 = t740;
    *(uint8_t*)0x7fff001feff4 = t741;
    *(uint8_t*)0x7fff001feff3 = t742;
    *(uint8_t*)0x7fff001feff2 = t743;
    *(uint8_t*)0x7fff001feff1 = t744;
    *(uint64_t*)0x7fff001feff0 = v12402;

    // 0x1801ddace: push r14
    *(uint8_t*)0x7fff001fefef = t745;
    *(uint8_t*)0x7fff001fefee = t746;
    *(uint8_t*)0x7fff001fefed = t747;
    *(uint8_t*)0x7fff001fefec = t748;
    *(uint8_t*)0x7fff001fefeb = t749;
    *(uint8_t*)0x7fff001fefea = t750;
    *(uint8_t*)0x7fff001fefe9 = t751;
    *(uint64_t*)0x7fff001fefe8 = v12406;

    // 0x1801ddad0: push r13
    *(uint8_t*)0x7fff001fefe7 = t752;
    *(uint8_t*)0x7fff001fefe6 = t753;
    *(uint8_t*)0x7fff001fefe5 = t754;
    *(uint8_t*)0x7fff001fefe4 = t755;
    *(uint8_t*)0x7fff001fefe3 = t756;
    *(uint8_t*)0x7fff001fefe2 = t757;
    *(uint8_t*)0x7fff001fefe1 = t758;
    *(uint64_t*)0x7fff001fefe0 = v12426;

    // 0x1801ddad2: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12416;

    // 0x1801ddad4: push rsi
    *(uint8_t*)0x7fff001fefd7 = t759;
    *(uint8_t*)0x7fff001fefd6 = t760;
    *(uint8_t*)0x7fff001fefd5 = t761;
    *(uint8_t*)0x7fff001fefd4 = t762;
    *(uint8_t*)0x7fff001fefd3 = t763;
    *(uint8_t*)0x7fff001fefd2 = t764;
    *(uint8_t*)0x7fff001fefd1 = t765;
    *(uint64_t*)0x7fff001fefd0 = v12422;

    // 0x1801ddad5: push rdi
    *(uint8_t*)0x7fff001fefcf = t766;
    *(uint8_t*)0x7fff001fefce = t767;
    *(uint8_t*)0x7fff001fefcd = t768;
    *(uint8_t*)0x7fff001fefcc = t769;
    *(uint8_t*)0x7fff001fefcb = t770;
    *(uint8_t*)0x7fff001fefca = t771;
    *(uint8_t*)0x7fff001fefc9 = t772;
    *(uint64_t*)0x7fff001fefc8 = v12380;

    // 0x1801ddad6: push rbp
    *(uint8_t*)0x7fff001fefc7 = t773;
    *(uint8_t*)0x7fff001fefc6 = t774;
    *(uint8_t*)0x7fff001fefc5 = t775;
    *(uint8_t*)0x7fff001fefc4 = t776;
    *(uint8_t*)0x7fff001fefc3 = t777;
    *(uint8_t*)0x7fff001fefc2 = t778;
    *(uint8_t*)0x7fff001fefc1 = t779;
    *(uint64_t*)0x7fff001fefc0 = v12436;

    // 0x1801ddad7: push rbx
    *(uint8_t*)0x7fff001fefbf = t780;
    *(uint8_t*)0x7fff001fefbe = t781;
    *(uint8_t*)0x7fff001fefbd = t782;
    *(uint8_t*)0x7fff001fefbc = t783;
    *(uint8_t*)0x7fff001fefbb = t784;
    *(uint8_t*)0x7fff001fefba = t785;
    *(uint8_t*)0x7fff001fefb9 = t786;
    *(uint64_t*)0x7fff001fefb8 = v12414;

    // 0x1801ddb27: mov dword ptr [rsp + 0x40], r9d
    *(uint8_t*)0x7fff001fef43 = t713;
    *(uint8_t*)0x7fff001fef42 = t714;
    *(uint8_t*)0x7fff001fef41 = t715;
    *(uint32_t*)0x7fff001fef40 = v11863;

    // 0x1801ddb2c: mov dword ptr [rsp + 0x7c], r9d
    *(uint8_t*)0x7fff001fef7f = t713;
    *(uint8_t*)0x7fff001fef7e = t714;
    *(uint8_t*)0x7fff001fef7d = t715;
    *(uint8_t*)0x7fff001fef7c = t787;
    *(uint32_t*)0x7fff001fef7c = v11863;

    // 0x1801ddb71: call r8
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x80;
    *(uint8_t*)0x7fff001feefa = 0x1d;
    *(uint8_t*)0x7fff001feef9 = 0xdb;
    *(uint64_t*)0x7fff001feef8 = 0x1801ddb74;

    // 0xa885160234276fcb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t788;
    *(uint8_t*)0x0 = t788;

    // 0xa885160234276fcd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t789;
    *(uint8_t*)0x0 = t789;

    // 0xa885160234276fcf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t790;
    *(uint8_t*)0x0 = t790;

    // 0xa885160234276fd1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t791;
    *(uint8_t*)0x0 = t791;

    // 0xa885160234276fd3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t792;
    *(uint8_t*)0x0 = t792;

    // 0xa885160234276fd5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0xa885160234276fd7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xa885160234276fd9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xa885160234276fdb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xa885160234276fdd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xa885160234276fdf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xa885160234276fe1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xa885160234276fe3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xa885160234276fe5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xa885160234276fe7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xa885160234276fe9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xa885160234276feb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xa885160234276fed: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xa885160234276fef: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xa885160234276ff1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xa885160234276ff3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xa885160234276ff5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xa885160234276ff7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xa885160234276ff9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xa885160234276ffb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xa885160234276ffd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xa885160234276fff: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xa885160234277001: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xa885160234277003: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xa885160234277005: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xa885160234277007: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xa885160234277009: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xa88516023427700b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xa88516023427700d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xa88516023427700f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xa885160234277011: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xa885160234277013: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xa885160234277015: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xa885160234277017: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xa885160234277019: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xa88516023427701b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;
```
