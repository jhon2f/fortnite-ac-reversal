# Devirtualized pseudocode — chain driver_1404561cd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404561cd` |
| seed | `0x7efc18004101c832` |
| insns_emulated | `1718` |
| expected_insns | `968` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1470 |
| raw mem_writes | 2759 |
| stmts after lifting | 4229 |
| constant-only writes before fold | 2319 |
| constant-only writes after fold  | 2319 |
| byte-stores coalesced | 298 |
| stmts killed by DCE | 1704 |
| CSE duplicate RHS avoided | 43 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x7fff001fef74
   r13 = 0x2000000
   rsp = 0x7fff001fee20
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2792 ^ v2990)
    t2 = (v2994 * v2990)
    t3 = (v3005 >> 0x3c)
    t4 = (v3014 >> 0x20)
    t5 = (v3016 >> (zext<64>(extract<7:0>(v3007)) & 0x3f))
    t6 = (v3023 ^ v3001)
    t7 = (v3041 ^ v3039)
    t8 = (v3043 * v3039)
    t9 = (v3054 >> 0x3c)
   t10 = (v3063 >> 0x20)
   t11 = (v3065 >> (zext<64>(extract<7:0>(v3056)) & 0x3f))
   t12 = (v3037 * v2990)
   t13 = (v3072 ^ v3050)
   t14 = (v3083 * v3039)
   t15 = (v3090 ^ v3079)
   t16 = (v3103 ^ v3101)
   t17 = (v3105 * v3101)
   t18 = (v3116 >> 0x3c)
   t19 = (v3125 >> 0x20)
   t20 = (v3127 >> (zext<64>(extract<7:0>(v3118)) & 0x3f))
   t21 = (v3141 ^ v3094)
   t22 = (v3134 ^ v3112)
   t23 = (v3150 * v3101)
   t24 = (v3157 ^ v3079)
   t25 = (v3179 ^ v3161)
   t26 = (v3181 | v3143)
   t27 = (v3197 ^ v3195)
   t28 = (v3199 * v3195)
   t29 = (v3210 >> 0x3c)
   t30 = (v3219 >> 0x20)
   t31 = (v3221 >> (zext<64>(extract<7:0>(v3212)) & 0x3f))
   t32 = (v3228 ^ v3206)
   t33 = (v3235 * v3195)
   t34 = (v3242 ^ v3079)
   t35 = (v3253 ^ v3246)
   t36 = (v3255 | v3188)
   t37 = concat(0x0, ((v3274 == 1) ? 0x1 : 0x0))
   t38 = (v3280 ^ v3278)
   t39 = (v3282 * v3278)
   t40 = (v3293 >> 0x3c)
   t41 = (v3302 >> 0x20)
   t42 = (v3304 >> (zext<64>(extract<7:0>(v3295)) & 0x3f))
   t43 = (v3311 ^ v3289)
   t44 = (v3318 * v3278)
   t45 = (v3331 ^ v3329)
   t46 = (v3333 * v3329)
   t47 = (v3344 >> 0x3c)
   t48 = (v3353 >> 0x20)
   t49 = (v3355 >> (zext<64>(extract<7:0>(v3346)) & 0x3f))
   t50 = (v3362 ^ v3340)
   t51 = (v3369 * v3329)
   t52 = zext<?>(v3380)
   t53 = (v3376 ^ v3325)
   t54 = concat(extract<63:8>(v2050), ((v3436 == 1) ? 0x1 : 0x0))
   t55 = (v3446 ^ v3444)
   t56 = (v3459 * v3444)
   t57 = (v3470 >> 0x3c)
   t58 = (v3481 >> 0x20)
   t59 = (v3483 >> (zext<64>(extract<7:0>(v3472)) & 0x3f))
   t60 = (v3490 ^ v3466)
   t61 = (v3497 * v3444)
   t62 = (v3504 ^ v3426)
   t63 = concat(0xacb5554ec8e3b5, ((v3536 == 1) ? 0x1 : 0x0))
   t64 = (v2992 ^ v3544)
   t65 = (v3546 * v3544)
   t66 = (v3557 >> 0x3c)
   t67 = (v3566 >> 0x20)
   t68 = (v3568 >> (zext<64>(extract<7:0>(v3559)) & 0x3f))
   t69 = (v3575 ^ v3553)
   t70 = (v3582 * v3544)
   t71 = (v3589 ^ v3515)
   t72 = concat(extract<63:8>(v3466), ((v3608 == 1) ? 0x1 : 0x0))
   t73 = concat(0xacb5554ec8e3b5, (((v3536 == 1) ? 0x1 : 0x0) & ((v3436 == 1) ? 0x1 : 0x0)))
   t74 = concat(0xacb5554ec8e3b5, ((((v3536 == 1) ? 0x1 : 0x0) & ((v3436 == 1) ? 0x1 : 0x0)) & ((v3608 == 1) ? 0x1 : 0x0)))
   t75 = zext<?>(v3635)
   t76 = zext<?>(v3638)
   t77 = (v3670 | v3657)
   t78 = (v3706 | v3672)
   t79 = (v3720 * v3713)
   t80 = (v3726 + v3722)
   t81 = (v3728 * v2053)
   t82 = (v4555 * v3775)
   t83 = (v5163 ^ v5159)
   t84 = (v5165 * v5159)
   t85 = (v5176 >> 0x3c)
   t86 = (v5185 >> 0x20)
   t87 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t88 = (v5194 ^ v5172)
   t89 = (v5201 * v5159)
   t90 = (v5208 ^ v3079)
   t91 = (v5257 - v5151)
   t92 = (v5275 + v5267)
   t93 = (v5287 ^ v5285)
   t94 = (v5289 * v5285)
   t95 = (v5300 >> 0x3c)
   t96 = (v5309 >> 0x20)
   t97 = (v5311 >> (zext<64>(extract<7:0>(v5302)) & 0x3f))
   t98 = (v5318 ^ v5296)
   t99 = (v5325 * v5285)
  t100 = (v5332 ^ v3426)
  t101 = (v5277 * v5354)
  t102 = (v5360 + v5151)
  t103 = (v5370 - v5151)
  t104 = (v5380 - v5356)
  t105 = (v5396 - v5362)
  t106 = (v5388 - v5408)
  t107 = (v5420 + v5412)
  t108 = (v5362 + v3762)
  t109 = (v5430 + v5408)
  t110 = (v5446 + v5438)
  t111 = (v5422 * v5484)
  t112 = (v5456 + v5486)
  t113 = (v5542 | v5255)
  t114 = (v4557 - v5534)
  t115 = (v5564 * v5544)
  t116 = (v5578 - v5534)
  t117 = (v5585 - v5572)
  t118 = (v5601 + v5593)
  t119 = (v5534 + v5572)
  t120 = (v5572 + v5530)
  t121 = (v5627 - v5619)
  t122 = (v5611 + v5637)
  t123 = (v5629 - v5637)
  t124 = (v5649 * v5484)
  t125 = (v5657 + v5641)
  t126 = concat(0x0, ((v3536 == 1) ? 0x1 : 0x0))
  t127 = concat(0x0, (((v3536 == 1) ? 0x1 : 0x0) & ((v3608 == 1) ? 0x1 : 0x0)))
  t128 = concat(0x0, ((((v3536 == 1) ? 0x1 : 0x0) & ((v3608 == 1) ? 0x1 : 0x0)) & ((v3436 == 1) ? 0x1 : 0x0)))
  t129 = zext<?>(v5906)
  t130 = zext<?>(v5909)
  t131 = zext<?>(v5917)
  t132 = (v5976 - v5978)
  t133 = (v5988 | v5863)
  t134 = (v5995 | v3672)
  t135 = (v5980 * v6009)
  t136 = (v6027 + v5978)
  t137 = zext<?>(v6056)
  t138 = zext<?>(v6064)
  t139 = zext<?>(v6079)
  t140 = zext<?>(v6082)
  t141 = zext<?>(v6090)
  t142 = (v6054 >> 0x1b)
  t143 = zext<?>(v6112)
  t144 = zext<?>(v6115)
  t145 = zext<?>(v6132)
  t146 = zext<?>(v6135)
  t147 = concat(0x0, (((~(v6169) & ~(v6173)) == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6187)
  t149 = zext<?>(v6203)
  t150 = zext<?>(v6212)
  t151 = (v6204 << 0x1b)
  t152 = (v6234 >> 0x36)
  t153 = zext<?>(v6252)
  t154 = concat(0x0, (((~(v6324) & ~(v6328)) == 1) ? 0x1 : 0x0))
  t155 = zext<?>(v6395)
  t156 = zext<?>(v6404)
  t157 = concat(0x0, ((v6425 == 1) ? 0x1 : 0x0))
  t158 = zext<?>(v6429)
  t159 = zext<?>(v6437)
  t160 = zext<?>(v6445)
  t161 = zext<?>(v6454)
  t162 = zext<?>(v6471)
  t163 = (v6480 & v6227)
  t164 = (v6472 << 0x36)
  t165 = (v6482 | v6489)
  t166 = (v6503 - v6496)
  t167 = (v6505 * v6513)
  t168 = (v6515 + v6496)
  t169 = (v6638 - v6496)
  t170 = (v6640 * v6513)
  t171 = (v6648 + v6496)
  t172 = (v6924 * v6009)
  t173 = (v7254 - v7230)
  t174 = (v7256 - v7250)
  t175 = (v7274 + v7272)
  t176 = (v7284 - v7230)
  t177 = (v7276 * v6580)
  t178 = (v7286 - v7250)
  t179 = (v7298 - v7294)
  t180 = (v7314 + v7306)
  t181 = (v7324 + v7294)
  t182 = (v7340 + v7332)
  t183 = (v7316 * v7350)
  t184 = (v7342 + v7352)
  t185 = (v7480 * v6580)
  t186 = (v7470 - v7488)
  t187 = (v7500 + v7492)
  t188 = (v7492 - v7510)
  t189 = (v7520 + v7514)
  t190 = (v7528 * v7350)
  t191 = (v7564 + v7488)
  t192 = (v7572 + v7510)
  t193 = (v7580 + v7536)
  t194 = (v7596 + v7588)
  t195 = (v7598 + v5490)
  t196 = (v7768 * v7766)
  t197 = (v7774 >> 0x20)
  t198 = (v7783 >> 0x3c)
  t199 = (v7776 >> (zext<64>(extract<7:0>(v7785)) & 0x3f))
  t200 = (v7792 ^ v7770)
  t201 = (v7799 * v7766)
  t202 = (v7806 ^ v7762)
  t203 = (v7764 * v7810)
  t204 = -(v7817)
  t205 = (v7842 * v7810)
  t206 = (v7848 ^ v7844)
  t207 = (v7865 * v7810)
  t208 = (v7871 ^ v7762)
  t209 = (v7873 ^ v7867)
  t210 = zext<?>(v7887)
  t211 = zext<?>(v7892)
  t212 = (v7900 * v7810)
  t213 = (v7906 - v7902)
  t214 = zext<?>(v8132)
  t215 = zext<?>(v8714)
  t216 = zext<?>(v8791)
  t217 = zext<?>(v8944)
  t218 = zext<?>(v9173)
  t219 = zext<?>(v9212)
  t220 = zext<?>(v9289)
  t221 = zext<?>(v9404)
  t222 = zext<?>(v9443)
  t223 = zext<?>(v9482)
  t224 = (v9792 ^ v9640)
  t225 = (v9858 ^ v9640)
  t226 = (v9897 ^ v9640)
  t227 = concat(v8718, v8719, v8720, v8721, v8722, v8723, v8724, v8725)
  t228 = (v10121 * v10119)
  t229 = (v10127 >> 0x20)
  t230 = (v10136 >> 0x3c)
  t231 = (v10129 >> (zext<64>(extract<7:0>(v10138)) & 0x3f))
  t232 = (v10145 ^ v10123)
  t233 = (v10152 * v10119)
  t234 = (v10159 ^ v10117)
  t235 = (v10170 * v10163)
  t236 = (v10176 ^ v10117)
  t237 = (v10178 ^ v10172)
  t238 = (v10192 * v10163)
  t239 = (v10198 ^ v10194)
  t240 = (v10207 * v10163)
  t241 = (v10213 - v10209)
  t242 = (v10318 * v10316)
  t243 = (v10324 >> 0x20)
  t244 = (v10333 >> 0x3c)
  t245 = (v10342 >> (zext<64>(extract<7:0>(v10335)) & 0x3f))
  t246 = (v10344 ^ v10320)
  t247 = (v10360 * v10316)
  t248 = (v10367 ^ v10314)
  t249 = (v10326 >> (zext<64>(extract<7:0>(v10335)) & 0x3f))
  t250 = (v10385 * v10371)
  t251 = (v10378 ^ v10320)
  t252 = (v10391 * v10316)
  t253 = (v10398 ^ v10314)
  t254 = (v10409 * v10402)
  t255 = (v10415 ^ v10314)
  t256 = (v10417 ^ v10411)
  t257 = (v10431 - v10387)
  t258 = (v10557 * v10555)
  t259 = (v10563 >> 0x20)
  t260 = (v10572 >> 0x3c)
  t261 = (v10565 >> (zext<64>(extract<7:0>(v10574)) & 0x3f))
  t262 = (v10581 ^ v10559)
  t263 = (v10588 * v10555)
  t264 = (v10595 ^ v10539)
  t265 = (v10545 * v10599)
  t266 = -(v10606)
  t267 = (v10547 * v10599)
  t268 = (v10671 ^ v10543)
  t269 = (v10541 * v10599)
  t270 = (v10688 ^ v10553)
  t271 = zext<?>(v10701)
  t272 = (v10549 * v10599)
  t273 = (v10711 ^ v10551)
  t274 = zext<?>(v10724)
  t275 = (v10768 * v10675)
  t276 = zext<?>(v10776)
  t277 = (v10774 >> (zext<64>(extract<7:0>(v10692)) & 0x3f))
  t278 = zext<?>(v10788)
  t279 = (v10786 >> (zext<64>(extract<7:0>(v10715)) & 0x3f))
  t280 = zext<?>(v10798)
  t281 = (v10779 >> (zext<64>(extract<7:0>(v10791)) & 0x3f))
  t282 = (v10801 ^ v10770)
  t283 = (v10808 * v10675)
  t284 = (v10815 ^ v10761)
  t285 = (v10599 * v10869)
  t286 = (v10875 ^ v10871)
  t287 = (v10888 + v10877)
  t288 = (v10914 ^ v10906)
  t289 = (v10923 * v10675)
  t290 = zext<?>(v10931)
  t291 = (v10929 >> (zext<64>(extract<7:0>(v10692)) & 0x3f))
  t292 = zext<?>(v10943)
  t293 = (v10941 >> (zext<64>(extract<7:0>(v10715)) & 0x3f))
  t294 = zext<?>(v10953)
  t295 = (v10934 >> (zext<64>(extract<7:0>(v10946)) & 0x3f))
  t296 = (v10956 ^ v10925)
  t297 = (v10963 * v10675)
  t298 = (v10970 ^ v10916)
  t299 = (v11011 * v10992)
  t300 = (v11026 * v10992)
  t301 = extract<127:64>((zext<?>(v11026) * zext<?>(v10992)))
  t302 = zext<?>(v11068)
  t303 = (v11071 * v11051)
  t304 = (v11077 - v11073)
  t305 = (v11089 * v11051)
  t306 = (v11095 ^ v11054)
  t307 = (v11097 ^ v11091)
  t308 = zext<?>(v11111)
  t309 = zext<?>(v11116)
  t310 = (v11124 * v11051)
  t311 = (v11130 - v11126)
  t312 = (v11246 * v11244)
  t313 = (v11252 >> 0x20)
  t314 = (v11261 >> 0x3c)
  t315 = (v11254 >> (zext<64>(extract<7:0>(v11263)) & 0x3f))
  t316 = (v11248 ^ v11270)
  t317 = (v11285 * v11244)
  t318 = (v11292 ^ v11104)
  t319 = (v11303 * v11296)
  t320 = (v11309 ^ v11305)
  t321 = concat(extract<63:8>(v11305), ((v11320 == 0) ? 0x1 : 0x0))
  t322 = concat(extract<63:8>(v11311), 0x0)
  t323 = concat(extract<63:8>(v11311), ((v11320 == 0) ? 0x1 : 0x0))
  t324 = (v11347 * v11296)
  t325 = (v11353 ^ v11349)
  t326 = (v11240 + v11355)
  t327 = (v11364 * v11296)
  t328 = -(v11366)
  t329 = (v11382 * v11296)
  t330 = -(v11384)
  t331 = (v11400 * v11296)
  t332 = (v11104 ^ v11406)
  t333 = (v11408 ^ v11402)
  t334 = (v11438 * v11296)
  t335 = (v11444 - v11440)
  t336 = (v11532 * v11530)
  t337 = (v11538 >> 0x20)
  t338 = (v11547 >> 0x3c)
  t339 = (v11540 >> (zext<64>(extract<7:0>(v11549)) & 0x3f))
  t340 = (v11556 ^ v11534)
  t341 = (v11565 * v11530)
  t342 = (v11572 ^ v11526)
  t343 = (v11597 * v11576)
  t344 = -(v11599)
  t345 = (v11615 * v11576)
  t346 = (v11621 ^ v11526)
  t347 = (v11623 ^ v11617)
  t348 = (v11637 * v11576)
  t349 = (v11643 - v11639)
  t350 = (v11709 * v11707)
  t351 = (v11715 >> 0x20)
  t352 = (v11724 >> 0x3c)
  t353 = (v11717 >> (zext<64>(extract<7:0>(v11726)) & 0x3f))
  t354 = (v11733 ^ v11711)
  t355 = (v11740 * v11707)
  t356 = (v11747 ^ v11705)
  t357 = (v11758 * v11751)
  t358 = (v11764 ^ v11760)
  t359 = (v11773 * v11751)
  t360 = (v11779 ^ v11775)
  t361 = (v11788 * v11751)
  t362 = (v11794 ^ v11790)
  t363 = extract<63:56>(v2048)
  t364 = extract<55:48>(v2048)
  t365 = extract<47:40>(v2048)
  t366 = extract<39:32>(v2048)
  t367 = extract<31:24>(v2048)
  t368 = extract<23:16>(v2048)
  t369 = extract<15:8>(v2048)
  t370 = extract<63:56>(v2050)
  t371 = extract<55:48>(v2050)
  t372 = extract<47:40>(v2050)
  t373 = extract<39:32>(v2050)
  t374 = extract<31:24>(v2050)
  t375 = extract<23:16>(v2050)
  t376 = extract<15:8>(v2050)
  t377 = extract<63:56>(v2054)
  t378 = extract<55:48>(v2054)
  t379 = extract<47:40>(v2054)
  t380 = extract<39:32>(v2054)
  t381 = extract<31:24>(v2054)
  t382 = extract<23:16>(v2054)
  t383 = extract<15:8>(v2054)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2056)
  t392 = extract<55:48>(v2056)
  t393 = extract<47:40>(v2056)
  t394 = extract<39:32>(v2056)
  t395 = extract<31:24>(v2056)
  t396 = extract<23:16>(v2056)
  t397 = extract<15:8>(v2056)
  t398 = extract<63:56>(v2051)
  t399 = extract<55:48>(v2051)
  t400 = extract<47:40>(v2051)
  t401 = extract<39:32>(v2051)
  t402 = extract<31:24>(v2051)
  t403 = extract<23:16>(v2051)
  t404 = extract<15:8>(v2051)
  t405 = extract<63:56>(v2053)
  t406 = extract<55:48>(v2053)
  t407 = extract<47:40>(v2053)
  t408 = extract<39:32>(v2053)
  t409 = extract<31:24>(v2053)
  t410 = extract<23:16>(v2053)
  t411 = extract<15:8>(v2053)
  t412 = extract<63:56>(v2055)
  t413 = extract<55:48>(v2055)
  t414 = extract<47:40>(v2055)
  t415 = extract<39:32>(v2055)
  t416 = extract<31:24>(v2055)
  t417 = extract<23:16>(v2055)
  t418 = extract<15:8>(v2055)
  t419 = extract<63:56>(v2057)
  t420 = extract<55:48>(v2057)
  t421 = extract<47:40>(v2057)
  t422 = extract<39:32>(v2057)
  t423 = extract<31:24>(v2057)
  t424 = extract<23:16>(v2057)
  t425 = extract<15:8>(v2057)
  t426 = extract<63:56>(v2403)
  t427 = extract<55:48>(v2403)
  t428 = extract<47:40>(v2403)
  t429 = extract<39:32>(v2403)
  t430 = extract<31:24>(v2403)
  t431 = extract<23:16>(v2403)
  t432 = extract<15:8>(v2403)
  t433 = extract<63:56>(v2059)
  t434 = extract<55:48>(v2059)
  t435 = extract<47:40>(v2059)
  t436 = extract<39:32>(v2059)
  t437 = extract<31:24>(v2059)
  t438 = extract<23:16>(v2059)
  t439 = extract<15:8>(v2059)
  t440 = extract<63:56>(v2049)
  t441 = extract<55:48>(v2049)
  t442 = extract<47:40>(v2049)
  t443 = extract<39:32>(v2049)
  t444 = extract<31:24>(v2049)
  t445 = extract<23:16>(v2049)
  t446 = extract<15:8>(v2049)
  t447 = extract<63:56>(v3079)
  t448 = extract<55:48>(v3079)
  t449 = extract<47:40>(v3079)
  t450 = extract<39:32>(v3079)
  t451 = extract<31:24>(v3079)
  t452 = extract<23:16>(v3079)
  t453 = extract<15:8>(v3079)
  t454 = (extract<31:0>(v3276) & 0x1)
  t455 = extract<63:56>(v3381)
  t456 = extract<55:48>(v3381)
  t457 = extract<47:40>(v3381)
  t458 = extract<39:32>(v3381)
  t459 = extract<31:24>(v3380)
  t460 = extract<23:16>(v3380)
  t461 = extract<15:8>(v3380)
  t462 = (v3419 - v3428)
  t463 = extract<63:56>(v2992)
  t464 = extract<55:48>(v2992)
  t465 = extract<47:40>(v2992)
  t466 = extract<39:32>(v2992)
  t467 = extract<31:24>(v2992)
  t468 = extract<23:16>(v2992)
  t469 = extract<15:8>(v2992)
  t470 = extract<63:56>(v3426)
  t471 = extract<55:48>(v3426)
  t472 = extract<47:40>(v3426)
  t473 = extract<39:32>(v3426)
  t474 = extract<31:24>(v3426)
  t475 = extract<23:16>(v3426)
  t476 = extract<15:8>(v3426)
  t477 = (v3508 - v3528)
  t478 = ((v3536 == 1) ? 0x1 : 0x0)
  t479 = (v3593 - v3600)
  t480 = ((v3608 == 1) ? 0x1 : 0x0)
  t481 = ((((v3536 == 1) ? 0x1 : 0x0) & ((v3436 == 1) ? 0x1 : 0x0)) & ((v3608 == 1) ? 0x1 : 0x0))
  t482 = zext<?>(v3634)
  t483 = (v3635 & 0x1)
  t484 = extract<63:56>(v3639)
  t485 = extract<55:48>(v3639)
  t486 = extract<47:40>(v3639)
  t487 = extract<39:32>(v3639)
  t488 = extract<31:24>(v3638)
  t489 = extract<23:16>(v3638)
  t490 = extract<15:8>(v3638)
  t491 = extract<63:56>(v3672)
  t492 = extract<55:48>(v3672)
  t493 = extract<47:40>(v3672)
  t494 = extract<39:32>(v3672)
  t495 = extract<31:24>(v3672)
  t496 = extract<23:16>(v3672)
  t497 = extract<15:8>(v3672)
  t498 = extract<63:56>(v3747)
  t499 = extract<55:48>(v3747)
  t500 = extract<47:40>(v3747)
  t501 = extract<39:32>(v3747)
  t502 = extract<31:24>(v3747)
  t503 = extract<23:16>(v3747)
  t504 = extract<15:8>(v3747)
  t505 = extract<63:56>(v3775)
  t506 = extract<55:48>(v3775)
  t507 = extract<47:40>(v3775)
  t508 = extract<39:32>(v3775)
  t509 = extract<31:24>(v3775)
  t510 = extract<23:16>(v3775)
  t511 = extract<15:8>(v3775)
  t512 = extract<63:56>(v3814)
  t513 = extract<55:48>(v3814)
  t514 = extract<47:40>(v3814)
  t515 = extract<39:32>(v3814)
  t516 = extract<31:24>(v3814)
  t517 = extract<23:16>(v3814)
  t518 = extract<15:8>(v3814)
  t519 = extract<63:56>(v3827)
  t520 = extract<55:48>(v3827)
  t521 = extract<47:40>(v3827)
  t522 = extract<39:32>(v3827)
  t523 = extract<31:24>(v3827)
  t524 = extract<23:16>(v3827)
  t525 = extract<15:8>(v3827)
  t526 = extract<63:56>(v3842)
  t527 = extract<55:48>(v3842)
  t528 = extract<47:40>(v3842)
  t529 = extract<39:32>(v3842)
  t530 = extract<31:24>(v3842)
  t531 = extract<23:16>(v3842)
  t532 = extract<15:8>(v3842)
  t533 = extract<63:56>(v3868)
  t534 = extract<55:48>(v3868)
  t535 = extract<47:40>(v3868)
  t536 = extract<39:32>(v3868)
  t537 = extract<31:24>(v3868)
  t538 = extract<23:16>(v3868)
  t539 = extract<15:8>(v3868)
  t540 = extract<63:56>(v3907)
  t541 = extract<55:48>(v3907)
  t542 = extract<47:40>(v3907)
  t543 = extract<39:32>(v3907)
  t544 = extract<31:24>(v3907)
  t545 = extract<23:16>(v3907)
  t546 = extract<15:8>(v3907)
  t547 = extract<31:24>(v4557)
  t548 = extract<23:16>(v4557)
  t549 = extract<15:8>(v4557)
  t550 = extract<7:0>(v4557)
  t551 = extract<31:0>(v4557)
  t552 = extract<63:56>(v5212)
  t553 = extract<55:48>(v5212)
  t554 = extract<47:40>(v5212)
  t555 = extract<39:32>(v5212)
  t556 = extract<31:24>(v5212)
  t557 = extract<23:16>(v5212)
  t558 = extract<15:8>(v5212)
  t559 = extract<63:56>(v5336)
  t560 = extract<55:48>(v5336)
  t561 = extract<47:40>(v5336)
  t562 = extract<39:32>(v5336)
  t563 = extract<31:24>(v5336)
  t564 = extract<23:16>(v5336)
  t565 = extract<15:8>(v5336)
  t566 = extract<63:56>(v5490)
  t567 = extract<55:48>(v5490)
  t568 = extract<47:40>(v5490)
  t569 = extract<39:32>(v5490)
  t570 = extract<31:24>(v5490)
  t571 = extract<23:16>(v5490)
  t572 = extract<15:8>(v5490)
  t573 = extract<63:56>(v5661)
  t574 = extract<55:48>(v5661)
  t575 = extract<47:40>(v5661)
  t576 = extract<39:32>(v5661)
  t577 = extract<31:24>(v5661)
  t578 = extract<23:16>(v5661)
  t579 = extract<15:8>(v5661)
  t580 = ((((v3536 == 1) ? 0x1 : 0x0) & ((v3608 == 1) ? 0x1 : 0x0)) & ((v3436 == 1) ? 0x1 : 0x0))
  t581 = zext<?>(v5905)
  t582 = (v5906 | 0xd5e329cf)
  t583 = (v5909 & 0x1)
  t584 = extract<63:56>(v5918)
  t585 = extract<55:48>(v5918)
  t586 = extract<47:40>(v5918)
  t587 = extract<39:32>(v5918)
  t588 = extract<31:24>(v5917)
  t589 = extract<23:16>(v5917)
  t590 = extract<15:8>(v5917)
  t591 = extract<63:56>(v6009)
  t592 = extract<55:48>(v6009)
  t593 = extract<47:40>(v6009)
  t594 = extract<39:32>(v6009)
  t595 = extract<31:24>(v6009)
  t596 = extract<23:16>(v6009)
  t597 = extract<15:8>(v6009)
  t598 = extract<63:56>(v6031)
  t599 = extract<55:48>(v6031)
  t600 = extract<47:40>(v6031)
  t601 = extract<39:32>(v6031)
  t602 = extract<31:24>(v6031)
  t603 = extract<23:16>(v6031)
  t604 = extract<15:8>(v6031)
  t605 = extract<31:0>(v6054)
  t606 = (v6079 & 0x7ffffff)
  t607 = (v6064 & 0x7ffffff)
  t608 = extract<31:0>(v6105)
  t609 = (v6112 & 0x7ffffff)
  t610 = -(v6090)
  t611 = (v6132 & 0x7ffffff)
  t612 = -(extract<31:0>(v6175))
  t613 = (0x7ffffff & v6203)
  t614 = extract<31:0>(v6236)
  t615 = (v6212 - v6187)
  t616 = extract<63:56>(v6332)
  t617 = extract<55:48>(v6332)
  t618 = extract<47:40>(v6332)
  t619 = extract<39:32>(v6332)
  t620 = extract<31:24>(v6332)
  t621 = extract<23:16>(v6332)
  t622 = extract<15:8>(v6332)
  t623 = extract<63:56>(v6345)
  t624 = extract<55:48>(v6345)
  t625 = extract<47:40>(v6345)
  t626 = extract<39:32>(v6345)
  t627 = extract<31:24>(v6345)
  t628 = extract<23:16>(v6345)
  t629 = extract<15:8>(v6345)
  t630 = extract<63:56>(v6380)
  t631 = extract<55:48>(v6380)
  t632 = extract<47:40>(v6380)
  t633 = extract<39:32>(v6380)
  t634 = extract<31:24>(v6380)
  t635 = extract<23:16>(v6380)
  t636 = extract<15:8>(v6380)
  t637 = (v6135 + extract<31:0>(v6175))
  t638 = -(v6395)
  t639 = (v6404 & 0x7ffffff)
  t640 = (extract<31:0>(v6427) & extract<31:0>(v6175))
  t641 = (v6429 | extract<31:0>(v6393))
  t642 = (v6437 + v6252)
  t643 = (v6454 - v6445)
  t644 = extract<63:56>(v6519)
  t645 = extract<55:48>(v6519)
  t646 = extract<47:40>(v6519)
  t647 = extract<39:32>(v6519)
  t648 = extract<31:24>(v6519)
  t649 = extract<23:16>(v6519)
  t650 = extract<15:8>(v6519)
  t651 = extract<63:56>(v6625)
  t652 = extract<55:48>(v6625)
  t653 = extract<47:40>(v6625)
  t654 = extract<39:32>(v6625)
  t655 = extract<31:24>(v6625)
  t656 = extract<23:16>(v6625)
  t657 = extract<15:8>(v6625)
  t658 = extract<63:56>(v6652)
  t659 = extract<55:48>(v6652)
  t660 = extract<47:40>(v6652)
  t661 = extract<39:32>(v6652)
  t662 = extract<31:24>(v6652)
  t663 = extract<23:16>(v6652)
  t664 = extract<15:8>(v6652)
  t665 = extract<63:56>(v6936)
  t666 = extract<55:48>(v6936)
  t667 = extract<47:40>(v6936)
  t668 = extract<39:32>(v6936)
  t669 = extract<31:24>(v6936)
  t670 = extract<23:16>(v6936)
  t671 = extract<15:8>(v6936)
  t672 = extract<63:56>(v7356)
  t673 = extract<55:48>(v7356)
  t674 = extract<47:40>(v7356)
  t675 = extract<39:32>(v7356)
  t676 = extract<31:24>(v7356)
  t677 = extract<23:16>(v7356)
  t678 = extract<15:8>(v7356)
  t679 = extract<63:56>(v7660)
  t680 = extract<55:48>(v7660)
  t681 = extract<47:40>(v7660)
  t682 = extract<39:32>(v7660)
  t683 = extract<31:24>(v7660)
  t684 = extract<23:16>(v7660)
  t685 = extract<15:8>(v7660)
  t686 = extract<63:56>(v7692)
  t687 = extract<55:48>(v7692)
  t688 = extract<47:40>(v7692)
  t689 = extract<39:32>(v7692)
  t690 = extract<31:24>(v7692)
  t691 = extract<23:16>(v7692)
  t692 = extract<15:8>(v7692)
  t693 = extract<63:56>(v7690)
  t694 = extract<55:48>(v7690)
  t695 = extract<47:40>(v7690)
  t696 = extract<39:32>(v7690)
  t697 = extract<31:24>(v7690)
  t698 = extract<23:16>(v7690)
  t699 = extract<15:8>(v7690)
  t700 = (extract<31:0>(v7810) * 0x56306e04)
  t701 = (v7887 ^ 0x6df3b34b)
  t702 = extract<63:56>(v7893)
  t703 = extract<55:48>(v7893)
  t704 = extract<47:40>(v7893)
  t705 = extract<39:32>(v7893)
  t706 = extract<31:24>(v7892)
  t707 = extract<23:16>(v7892)
  t708 = extract<15:8>(v7892)
  t709 = extract<63:56>(v7652)
  t710 = extract<55:48>(v7652)
  t711 = extract<47:40>(v7652)
  t712 = extract<39:32>(v7652)
  t713 = extract<31:24>(v7652)
  t714 = extract<23:16>(v7652)
  t715 = extract<15:8>(v7652)
  t716 = extract<63:56>(v7762)
  t717 = extract<55:48>(v7762)
  t718 = extract<47:40>(v7762)
  t719 = extract<39:32>(v7762)
  t720 = extract<31:24>(v7762)
  t721 = extract<23:16>(v7762)
  t722 = extract<15:8>(v7762)
  t723 = extract<63:56>(v7902)
  t724 = extract<55:48>(v7902)
  t725 = extract<47:40>(v7902)
  t726 = extract<39:32>(v7902)
  t727 = extract<31:24>(v7902)
  t728 = extract<23:16>(v7902)
  t729 = extract<15:8>(v7902)
  t730 = extract<63:56>(zext<?>(v8132))
  t731 = extract<55:48>(zext<?>(v8132))
  t732 = extract<47:40>(zext<?>(v8132))
  t733 = extract<39:32>(zext<?>(v8132))
  t734 = extract<31:24>(zext<?>(v8132))
  t735 = extract<23:16>(zext<?>(v8132))
  t736 = extract<15:8>(v8132)
  t737 = extract<63:56>(v8144)
  t738 = extract<55:48>(v8144)
  t739 = extract<47:40>(v8144)
  t740 = extract<39:32>(v8144)
  t741 = extract<31:24>(v8144)
  t742 = extract<23:16>(v8144)
  t743 = extract<63:56>(v8158)
  t744 = extract<55:48>(v8158)
  t745 = extract<47:40>(v8158)
  t746 = extract<39:32>(v8158)
  t747 = extract<31:24>(v8158)
  t748 = extract<23:16>(v8158)
  t749 = extract<15:8>(v8158)
  t750 = extract<63:56>(v8205)
  t751 = extract<55:48>(v8205)
  t752 = extract<47:40>(v8205)
  t753 = extract<39:32>(v8205)
  t754 = extract<31:24>(v8205)
  t755 = extract<23:16>(v8205)
  t756 = extract<15:8>(v8205)
  t757 = extract<63:56>(v7810)
  t758 = extract<55:48>(v7810)
  t759 = extract<47:40>(v7810)
  t760 = extract<39:32>(v7810)
  t761 = extract<31:24>(v7810)
  t762 = extract<23:16>(v7810)
  t763 = extract<15:8>(v7810)
  t764 = extract<63:56>(v7908)
  t765 = extract<55:48>(v7908)
  t766 = extract<47:40>(v7908)
  t767 = extract<39:32>(v7908)
  t768 = extract<31:24>(v7908)
  t769 = extract<23:16>(v7908)
  t770 = extract<15:8>(v7908)
  t771 = extract<63:56>(v8283)
  t772 = extract<55:48>(v8283)
  t773 = extract<47:40>(v8283)
  t774 = extract<39:32>(v8283)
  t775 = extract<31:24>(v8283)
  t776 = extract<23:16>(v8283)
  t777 = extract<15:8>(v8283)
  t778 = extract<63:56>(v7674)
  t779 = extract<55:48>(v7674)
  t780 = extract<47:40>(v7674)
  t781 = extract<39:32>(v7674)
  t782 = extract<31:24>(v7674)
  t783 = extract<23:16>(v7674)
  t784 = extract<15:8>(v7674)
  t785 = extract<63:56>(v7676)
  t786 = extract<55:48>(v7676)
  t787 = extract<47:40>(v7676)
  t788 = extract<39:32>(v7676)
  t789 = extract<31:24>(v7676)
  t790 = extract<23:16>(v7676)
  t791 = extract<15:8>(v7676)
  t792 = extract<63:56>(v7682)
  t793 = extract<55:48>(v7682)
  t794 = extract<47:40>(v7682)
  t795 = extract<39:32>(v7682)
  t796 = extract<31:24>(v7682)
  t797 = extract<23:16>(v7682)
  t798 = extract<15:8>(v7682)
  t799 = extract<63:56>(v8280)
  t800 = extract<55:48>(v8280)
  t801 = extract<47:40>(v8280)
  t802 = extract<39:32>(v8280)
  t803 = extract<31:24>(v8280)
  t804 = extract<23:16>(v8280)
  t805 = extract<15:8>(v8280)
  t806 = extract<63:56>(v7823)
  t807 = extract<55:48>(v7823)
  t808 = extract<47:40>(v7823)
  t809 = extract<39:32>(v7823)
  t810 = extract<31:24>(v7823)
  t811 = extract<23:16>(v7823)
  t812 = extract<15:8>(v7823)
  t813 = extract<63:56>(v7880)
  t814 = extract<55:48>(v7880)
  t815 = extract<47:40>(v7880)
  t816 = extract<39:32>(v7880)
  t817 = extract<31:24>(v7880)
  t818 = extract<23:16>(v7880)
  t819 = extract<15:8>(v7880)
  t820 = concat(v8000, v8001, v8002, v8003, v8004, v8005, v8006, v8007, v7981, v7982, v7983, v7984, v7985, v7986, v7987, v7988)
  t821 = concat(v8041, v8042, v8043, v8044, v8045, v8046, v8047, v8048, v8030, v8031, v8032, v8033, v8034, v8035, v8036, v8037)
  t822 = concat(v8148, v8149, v8150, v8151, v8152, v8153, v8154, v8155, v8109, v8110, v8111, v8112, v8113, v8114, v8115, v8116)
  t823 = concat(v8338, v8339, v8340, v8341, v8342, v8343, v8344, v8345, v8327, v8328, v8329, v8330, v8331, v8332, v8333, v8334)
  t824 = concat(v8360, v8361, v8362, v8363, v8364, v8365, v8366, v8367, v8349, v8350, v8351, v8352, v8353, v8354, v8355, v8356)
  t825 = concat(v8401, v8402, v8403, v8404, v8405, v8406, v8407, v8408, v8382, v8383, v8384, v8385, v8386, v8387, v8388, v8389)
  t826 = concat(v8461, v8462, v8463, v8464, v8465, v8466, v8467, v8468, v8442, v8443, v8444, v8445, v8446, v8447, v8448, v8449)
  t827 = concat(v8491, v8492, v8493, v8494, v8495, v8496, v8497, v8498, v8472, v8473, v8474, v8475, v8476, v8477, v8478, v8479)
  t828 = concat(v8502, v8503, v8504, v8505, v8506, v8507, v8508, v8509, v8483, v8484, v8485, v8486, v8487, v8488, v8489, v8490)
  t829 = extract<63:56>(v9634)
  t830 = extract<55:48>(v9634)
  t831 = extract<47:40>(v9634)
  t832 = extract<39:32>(v9634)
  t833 = extract<31:24>(v9634)
  t834 = extract<23:16>(v9634)
  t835 = extract<15:8>(v9634)
  t836 = extract<63:56>(v9632)
  t837 = extract<55:48>(v9632)
  t838 = extract<47:40>(v9632)
  t839 = extract<39:32>(v9632)
  t840 = extract<31:24>(v9632)
  t841 = extract<23:16>(v9632)
  t842 = extract<15:8>(v9632)
  t843 = extract<63:56>(v9622)
  t844 = extract<55:48>(v9622)
  t845 = extract<47:40>(v9622)
  t846 = extract<39:32>(v9622)
  t847 = extract<31:24>(v9622)
  t848 = extract<23:16>(v9622)
  t849 = extract<15:8>(v9622)
  t850 = extract<63:56>(v9630)
  t851 = extract<55:48>(v9630)
  t852 = extract<47:40>(v9630)
  t853 = extract<39:32>(v9630)
  t854 = extract<31:24>(v9630)
  t855 = extract<23:16>(v9630)
  t856 = extract<15:8>(v9630)
  t857 = extract<63:56>(v9624)
  t858 = extract<55:48>(v9624)
  t859 = extract<47:40>(v9624)
  t860 = extract<39:32>(v9624)
  t861 = extract<31:24>(v9624)
  t862 = extract<23:16>(v9624)
  t863 = extract<15:8>(v9624)
  t864 = extract<63:56>(v9638)
  t865 = extract<55:48>(v9638)
  t866 = extract<47:40>(v9638)
  t867 = extract<39:32>(v9638)
  t868 = extract<31:24>(v9638)
  t869 = extract<23:16>(v9638)
  t870 = extract<15:8>(v9638)
  t871 = extract<63:56>(v9636)
  t872 = extract<55:48>(v9636)
  t873 = extract<47:40>(v9636)
  t874 = extract<39:32>(v9636)
  t875 = extract<31:24>(v9636)
  t876 = extract<23:16>(v9636)
  t877 = extract<15:8>(v9636)
  t878 = extract<7:0>(v7892)
  t879 = extract<63:56>(v9794)
  t880 = extract<55:48>(v9794)
  t881 = extract<47:40>(v9794)
  t882 = extract<39:32>(v9794)
  t883 = extract<31:24>(v9794)
  t884 = extract<23:16>(v9794)
  t885 = extract<15:8>(v9794)
  t886 = extract<63:56>(v9860)
  t887 = extract<55:48>(v9860)
  t888 = extract<47:40>(v9860)
  t889 = extract<39:32>(v9860)
  t890 = extract<31:24>(v9860)
  t891 = extract<23:16>(v9860)
  t892 = extract<15:8>(v9860)
  t893 = extract<63:56>(v9899)
  t894 = extract<55:48>(v9899)
  t895 = extract<47:40>(v9899)
  t896 = extract<39:32>(v9899)
  t897 = extract<31:24>(v9899)
  t898 = extract<23:16>(v9899)
  t899 = extract<15:8>(v9899)
  t900 = extract<63:56>(v9933)
  t901 = extract<55:48>(v9933)
  t902 = extract<47:40>(v9933)
  t903 = extract<39:32>(v9933)
  t904 = extract<31:24>(v9933)
  t905 = extract<23:16>(v9933)
  t906 = extract<15:8>(v9933)
  t907 = extract<63:56>(v10045)
  t908 = extract<55:48>(v10045)
  t909 = extract<47:40>(v10045)
  t910 = extract<39:32>(v10045)
  t911 = extract<31:24>(v10045)
  t912 = extract<23:16>(v10045)
  t913 = extract<15:8>(v10045)
  t914 = extract<63:56>(v10043)
  t915 = extract<55:48>(v10043)
  t916 = extract<47:40>(v10043)
  t917 = extract<39:32>(v10043)
  t918 = extract<31:24>(v10043)
  t919 = extract<23:16>(v10043)
  t920 = extract<15:8>(v10043)
  t921 = extract<63:56>(v10029)
  t922 = extract<55:48>(v10029)
  t923 = extract<47:40>(v10029)
  t924 = extract<39:32>(v10029)
  t925 = extract<31:24>(v10029)
  t926 = extract<23:16>(v10029)
  t927 = extract<15:8>(v10029)
  t928 = extract<63:56>(v10005)
  t929 = extract<55:48>(v10005)
  t930 = extract<47:40>(v10005)
  t931 = extract<39:32>(v10005)
  t932 = extract<31:24>(v10005)
  t933 = extract<23:16>(v10005)
  t934 = extract<15:8>(v10005)
  t935 = extract<63:56>(v10117)
  t936 = extract<55:48>(v10117)
  t937 = extract<47:40>(v10117)
  t938 = extract<39:32>(v10117)
  t939 = extract<31:24>(v10117)
  t940 = extract<23:16>(v10117)
  t941 = extract<15:8>(v10117)
  t942 = extract<63:56>(v10163)
  t943 = extract<55:48>(v10163)
  t944 = extract<47:40>(v10163)
  t945 = extract<39:32>(v10163)
  t946 = extract<31:24>(v10163)
  t947 = extract<23:16>(v10163)
  t948 = extract<15:8>(v10163)
  t949 = extract<63:56>(v10387)
  t950 = extract<55:48>(v10387)
  t951 = extract<47:40>(v10387)
  t952 = extract<39:32>(v10387)
  t953 = extract<31:24>(v10387)
  t954 = extract<23:16>(v10387)
  t955 = extract<15:8>(v10387)
  t956 = extract<63:56>(v10351)
  t957 = extract<55:48>(v10351)
  t958 = extract<47:40>(v10351)
  t959 = extract<39:32>(v10351)
  t960 = extract<31:24>(v10351)
  t961 = extract<23:16>(v10351)
  t962 = extract<15:8>(v10351)
  t963 = extract<63:56>(v10424)
  t964 = extract<55:48>(v10424)
  t965 = extract<47:40>(v10424)
  t966 = extract<39:32>(v10424)
  t967 = extract<31:24>(v10424)
  t968 = extract<23:16>(v10424)
  t969 = extract<15:8>(v10424)
  t970 = extract<63:56>(v10433)
  t971 = extract<55:48>(v10433)
  t972 = extract<47:40>(v10433)
  t973 = extract<39:32>(v10433)
  t974 = extract<31:24>(v10433)
  t975 = extract<23:16>(v10433)
  t976 = extract<15:8>(v10433)
  t977 = extract<31:0>(v10692)
  t978 = extract<31:0>(v10715)
  t979 = extract<31:0>(v10791)
  t980 = extract<63:56>(v10819)
  t981 = extract<55:48>(v10819)
  t982 = extract<47:40>(v10819)
  t983 = extract<39:32>(v10819)
  t984 = extract<31:24>(v10819)
  t985 = extract<23:16>(v10819)
  t986 = extract<15:8>(v10819)
  t987 = extract<63:56>((v10819 + v10886))
  t988 = extract<55:48>((v10819 + v10886))
  t989 = extract<47:40>((v10819 + v10886))
  t990 = extract<39:32>((v10819 + v10886))
  t991 = extract<31:24>((v10819 + v10886))
  t992 = extract<23:16>((v10819 + v10886))
  t993 = extract<15:8>((v10819 + v10886))
  t994 = (v10819 + v10886)
  t995 = extract<31:0>(v10946)
  t996 = (v11013 - v10992)
  t997 = extract<95:64>((zext<?>(v11026) * zext<?>(v10992)))
  t998 = (extract<31:0>(v11051) * 0xfed9bbf4)
  t999 = (v11111 ^ 0x15c88100)
  t1000 = extract<63:56>(v11063)
  t1001 = extract<55:48>(v11063)
  t1002 = extract<47:40>(v11063)
  t1003 = extract<39:32>(v11063)
  t1004 = extract<31:24>(v11063)
  t1005 = extract<23:16>(v11063)
  t1006 = extract<15:8>(v11063)
  t1007 = extract<63:56>(v11060)
  t1008 = extract<55:48>(v11060)
  t1009 = extract<47:40>(v11060)
  t1010 = extract<39:32>(v11060)
  t1011 = extract<31:24>(v11060)
  t1012 = extract<23:16>(v11060)
  t1013 = extract<15:8>(v11060)
  t1014 = extract<63:56>(v11153)
  t1015 = extract<55:48>(v11153)
  t1016 = extract<47:40>(v11153)
  t1017 = extract<39:32>(v11153)
  t1018 = extract<31:24>(v11153)
  t1019 = extract<23:16>(v11153)
  t1020 = extract<15:8>(v11153)
  t1021 = extract<63:56>(v11150)
  t1022 = extract<55:48>(v11150)
  t1023 = extract<47:40>(v11150)
  t1024 = extract<39:32>(v11150)
  t1025 = extract<31:24>(v11150)
  t1026 = extract<23:16>(v11150)
  t1027 = extract<15:8>(v11150)
  t1028 = (v11240 - v11311)
  t1029 = extract<63:56>(v11362)
  t1030 = extract<55:48>(v11362)
  t1031 = extract<47:40>(v11362)
  t1032 = extract<39:32>(v11362)
  t1033 = extract<31:24>(v11362)
  t1034 = extract<23:16>(v11362)
  t1035 = extract<15:8>(v11362)
  t1036 = extract<63:56>(v11355)
  t1037 = extract<55:48>(v11355)
  t1038 = extract<47:40>(v11355)
  t1039 = extract<39:32>(v11355)
  t1040 = extract<31:24>(v11355)
  t1041 = extract<23:16>(v11355)
  t1042 = extract<15:8>(v11355)
  t1043 = extract<63:56>(v11526)
  t1044 = extract<55:48>(v11526)
  t1045 = extract<47:40>(v11526)
  t1046 = extract<39:32>(v11526)
  t1047 = extract<31:24>(v11526)
  t1048 = extract<23:16>(v11526)
  t1049 = extract<15:8>(v11526)
  t1050 = extract<63:56>(v11576)
  t1051 = extract<55:48>(v11576)
  t1052 = extract<47:40>(v11576)
  t1053 = extract<39:32>(v11576)
  t1054 = extract<31:24>(v11576)
  t1055 = extract<23:16>(v11576)
  t1056 = extract<15:8>(v11576)
  t1057 = (v11781 & v11766)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1410a5fc5: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429089ea: mov rbp, rsp
    rbp = v2770;

    // 0x1429089f4: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1429089f9: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142908a08: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142908a2f: mov rax, rcx
    rax = v2835;

    // 0x142908a54: imul rdx, rax
    rdx = v2881;

    // 0x142908a82: mov rsi, rdx
    rsi = v2945;

    // 0x142908aa9: mov rax, rdi
    rax = v2792;

    // 0x142908aac: xor rdi, rdx
    rdi = t1;

    // 0x142908aaf: imul rdi, rdx
    rdi = t2;

    // 0x142908ab3: mov rcx, rdi
    rcx = v3001;

    // 0x142908ab6: shr rcx, 0x3c
    rcx = t3;

    // 0x142908aba: mov r10, rdi
    r10 = v3001;

    // 0x142908abd: shr r10, 0x20
    r10 = t4;

    // 0x142908ac1: shr r10, cl
    r10 = t5;

    // 0x142908ac4: xor r10, rdi
    r10 = t6;

    // 0x142908ac7: mov r13, r10
    r13 = v3030;

    // 0x142908ad4: mov r14, rax
    r14 = v2992;

    // 0x142908ad7: xor r14, r10
    r14 = t7;

    // 0x142908ada: imul r14, r10
    r14 = t8;

    // 0x142908ade: mov rcx, r14
    rcx = v3050;

    // 0x142908ae1: shr rcx, 0x3c
    rcx = t9;

    // 0x142908ae5: mov rdi, r14
    rdi = v3050;

    // 0x142908ae8: shr rdi, 0x20
    rdi = t10;

    // 0x142908aec: shr rdi, cl
    rdi = t11;

    // 0x142908aef: imul r13, rdx
    r13 = t12;

    // 0x142908af3: xor rdi, r14
    rdi = t13;

    // 0x142908af6: imul rdi, r10
    rdi = t14;

    // 0x142908afa: xor rdi, r13
    rdi = t15;

    // 0x142908b07: mov r10, rax
    r10 = v2992;

    // 0x142908b0a: xor r10, rdx
    r10 = t16;

    // 0x142908b0d: imul r10, rdx
    r10 = t17;

    // 0x142908b11: mov rcx, r10
    rcx = v3112;

    // 0x142908b14: shr rcx, 0x3c
    rcx = t18;

    // 0x142908b18: mov r14, r10
    r14 = v3112;

    // 0x142908b1b: shr r14, 0x20
    r14 = t19;

    // 0x142908b1f: shr r14, cl
    r14 = t20;

    // 0x142908b2c: xor rcx, rdi
    rcx = t21;

    // 0x142908b2f: xor r14, r10
    r14 = t22;

    // 0x142908b32: imul r14, rdx
    r14 = t23;

    // 0x142908b36: xor r14, r13
    r14 = t24;

    // 0x142908b47: xor rdx, r14
    rdx = t25;

    // 0x142908b4a: or rdx, rcx
    rdx = t26;

    // 0x142908b57: mov r10, rax
    r10 = v2992;

    // 0x142908b5a: xor r10, rdi
    r10 = t27;

    // 0x142908b5d: imul r10, rdi
    r10 = t28;

    // 0x142908b61: mov rcx, r10
    rcx = v3206;

    // 0x142908b64: shr rcx, 0x3c
    rcx = t29;

    // 0x142908b68: mov r14, r10
    r14 = v3206;

    // 0x142908b6b: shr r14, 0x20
    r14 = t30;

    // 0x142908b6f: shr r14, cl
    r14 = t31;

    // 0x142908b72: xor r14, r10
    r14 = t32;

    // 0x142908b75: imul r14, rdi
    r14 = t33;

    // 0x142908b79: xor r14, r13
    r14 = t34;

    // 0x142908b86: xor rcx, r14
    rcx = t35;

    // 0x142908b8c: or rcx, rdx
    rcx = t36;

    // 0x142908b8f: sete r13b
    r13 = t37;

    // 0x142908b9d: mov rdi, rax
    rdi = v2992;

    // 0x142908ba0: xor rdi, rdx
    rdi = t38;

    // 0x142908ba3: imul rdi, rdx
    rdi = t39;

    // 0x142908ba7: mov rcx, rdi
    rcx = v3289;

    // 0x142908baa: shr rcx, 0x3c
    rcx = t40;

    // 0x142908bae: mov r9, rdi
    r9 = v3289;

    // 0x142908bb1: shr r9, 0x20
    r9 = t41;

    // 0x142908bb5: shr r9, cl
    r9 = t42;

    // 0x142908bb8: xor r9, rdi
    r9 = t43;

    // 0x142908bbb: imul r9, rdx
    r9 = t44;

    // 0x142908bc9: mov rdi, rax
    rdi = v2992;

    // 0x142908bcc: xor rdi, rdx
    rdi = t45;

    // 0x142908bcf: imul rdi, rdx
    rdi = t46;

    // 0x142908bd3: mov rcx, rdi
    rcx = v3340;

    // 0x142908bd6: shr rcx, 0x3c
    rcx = t47;

    // 0x142908bda: mov r14, rdi
    r14 = v3340;

    // 0x142908bdd: shr r14, 0x20
    r14 = t48;

    // 0x142908be1: shr r14, cl
    r14 = t49;

    // 0x142908be4: xor r14, rdi
    r14 = t50;

    // 0x142908be7: imul r14, rdx
    r14 = t51;

    // 0x142908beb: and r13d, esi
    r13 = t52;

    // 0x142908bfb: xor r14, r9
    r14 = t53;

    // 0x142908bfe: mov rdx, r9
    rdx = v3325;

    // 0x142908c0e: sete r8b
    r8 = t54;

    // 0x142908c20: mov r14, rax
    r14 = v2992;

    // 0x142908c2a: xor r14, rdi
    r14 = t55;

    // 0x142908c2d: imul r14, rdi
    r14 = t56;

    // 0x142908c31: mov rcx, r14
    rcx = v3466;

    // 0x142908c34: shr rcx, 0x3c
    rcx = t57;

    // 0x142908c38: mov r9, r12
    r9 = v2673;

    // 0x142908c3b: mov r12, r14
    r12 = v3466;

    // 0x142908c3e: shr r12, 0x20
    r12 = t58;

    // 0x142908c42: shr r12, cl
    r12 = t59;

    // 0x142908c45: xor r12, r14
    r12 = t60;

    // 0x142908c48: imul r12, rdi
    r12 = t61;

    // 0x142908c4c: xor r12, rdx
    r12 = t62;

    // 0x142908c4f: mov r10, rdx
    r10 = v3426;

    // 0x142908c63: sete dil
    rdi = t63;

    // 0x142908c75: xor rax, rdx
    rax = t64;

    // 0x142908c78: imul rax, rdx
    rax = t65;

    // 0x142908c7c: mov rcx, rax
    rcx = v3553;

    // 0x142908c7f: shr rcx, 0x3c
    rcx = t66;

    // 0x142908c83: mov r12, rax
    r12 = v3553;

    // 0x142908c86: shr r12, 0x20
    r12 = t67;

    // 0x142908c8a: shr r12, cl
    r12 = t68;

    // 0x142908c8d: xor r12, rax
    r12 = t69;

    // 0x142908c90: imul r12, rdx
    r12 = t70;

    // 0x142908c94: xor r12, r10
    r12 = t71;

    // 0x142908ca9: sete r14b
    r14 = t72;

    // 0x142908cb1: and dil, r8b
    rdi = t73;

    // 0x142908cb4: and dil, r14b
    rdi = t74;

    // 0x142908cb7: movzx eax, dil
    rax = t75;

    // 0x142908cbb: and eax, ebx
    rax = t76;

    // 0x142908cc9: mov r14, rax
    r14 = v3639;

    // 0x142908ccc: or r14, rdx
    r14 = t77;

    // 0x142908cdc: or rcx, qword ptr [rbp - 0x18]
    rcx = v2977;

    // 0x142908ce0: or rcx, r13
    rcx = v3381;

    // 0x142908ce3: or rcx, r14
    rcx = t78;

    // 0x142908cf0: imul rdx, rcx
    rdx = t79;

    // 0x142908cfe: add rcx, rdx
    rcx = t80;

    // 0x142908d08: imul rcx, qword ptr [r9 + 0xf8]
    rcx = t81;

    // 0x142908d17: mov rcx, qword ptr [r9]
    rcx = v2710;

    // 0x142908d21: mov rax, qword ptr [r9 + 8]
    rax = v2048;

    // 0x142908d3f: mov rax, qword ptr [r9 + 0x30]
    rax = v2050;

    // 0x142908d47: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x142908d55: mov rsi, qword ptr [r9 + 0xa8]
    rsi = v2315;

    // 0x142908d5c: mov rdx, qword ptr [r9 + 0xe8]
    rdx = v2051;

    // 0x142908d6a: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v2406;

    // 0x142908d75: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x142908d9c: mov rdx, qword ptr [r9 + 0x170]
    rdx = v2049;

    // 0x142908de8: mov r10, qword ptr [rbp - 0x28]
    r10 = v2852;

    // 0x142908dec: mov rdi, r10
    rdi = v3970;

    // 0x142908dff: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2835;

    // 0x142908e03: imul r8, rbx
    r8 = v3984;

    // 0x142908e07: mov r9, qword ptr [rbp - 0x98]
    r9 = v2794;

    // 0x142908e2f: mov rdi, r9
    rdi = v3998;

    // 0x142908e32: mov r14, r9
    r14 = v3998;

    // 0x142908e4f: mov r11, qword ptr [rbp - 0x10]
    r11 = v2926;

    // 0x142908e53: imul rdx, r11
    rdx = v4053;

    // 0x142908e7b: imul rdi, rbx
    rdi = v4105;

    // 0x142908ea5: imul r8, r11
    r8 = v4144;

    // 0x142908ed6: mov rdx, r14
    rdx = v4031;

    // 0x142908ee9: imul r8, r11
    r8 = v4208;

    // 0x142908f0d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2977;

    // 0x142908f11: or rsi, r11
    rsi = v4061;

    // 0x142908f14: imul rax, rsi
    rax = v4267;

    // 0x142908f22: mov r8, r12
    r8 = v4018;

    // 0x142908f25: xor r8, rsi
    r8 = v4288;

    // 0x142908f2c: mov rcx, r8
    rcx = v4299;

    // 0x142908f33: mov r11, r8
    r11 = v4299;

    // 0x142908f4a: mov r10, r11
    r10 = v4351;

    // 0x142908f57: mov rax, r12
    rax = v4018;

    // 0x142908f5a: mov r8, r12
    r8 = v4018;

    // 0x142908f5d: xor r8, rsi
    r8 = v4357;

    // 0x142908f64: mov rcx, r8
    rcx = v4370;

    // 0x142908f6b: mov rdx, r8
    rdx = v4370;

    // 0x142908f7f: xor r12, r11
    r12 = v4399;

    // 0x142908f86: mov rcx, r12
    rcx = v4408;

    // 0x142908f8d: mov r13, r12
    r13 = v4408;

    // 0x142908fbf: mov r13, rax
    r13 = v4359;

    // 0x142908fc9: mov r8, rax
    r8 = v4359;

    // 0x142908fcc: xor r8, rsi
    r8 = v4475;

    // 0x142908fd3: mov rcx, r8
    rcx = v4499;

    // 0x142908fda: mov r11, r8
    r11 = v4499;

    // 0x142909005: imul r11, qword ptr [rbp - 0x38]
    r11 = t82;

    // 0x14290900a: mov rax, r10
    rax = v4355;

    // 0x142909037: mov rax, r13
    rax = v4477;

    // 0x14290903a: xor rax, r12
    rax = v4607;

    // 0x142909041: mov rcx, rax
    rcx = v4618;

    // 0x142909048: mov r13, rax
    r13 = v4618;

    // 0x14290906e: mov r13, rcx
    r13 = v4682;

    // 0x14290907b: mov r8, qword ptr [rbp - 0x70]
    r8 = v3855;

    // 0x14290907f: mov r12, r8
    r12 = v4688;

    // 0x142909082: xor r12, rdx
    r12 = v4686;

    // 0x142909089: mov rcx, r12
    rcx = v4699;

    // 0x142909090: mov rax, r12
    rax = v4699;

    // 0x1429090c3: mov rsi, r8
    rsi = v4688;

    // 0x1429090c6: xor rsi, rdx
    rsi = v4770;

    // 0x1429090cd: mov rcx, rsi
    rcx = v4781;

    // 0x1429090d4: mov rdi, rsi
    rdi = v4781;

    // 0x1429090f2: mov rsi, r8
    rsi = v4688;

    // 0x1429090f5: xor rsi, rdx
    rsi = v4828;

    // 0x1429090fc: mov rcx, rsi
    rcx = v4839;

    // 0x142909103: mov r9, rsi
    r9 = v4839;

    // 0x142909149: mov rax, rsi
    rax = v4928;

    // 0x14290914c: sub rax, r10
    rax = v4930;

    // 0x14290914f: imul rax, r9
    rax = v4932;

    // 0x142909163: mov r12, r8
    r12 = v4688;

    // 0x142909166: xor r12, r9
    r12 = v4953;

    // 0x14290916d: mov rcx, r12
    rcx = v4964;

    // 0x142909174: mov r13, r12
    r13 = v4964;

    // 0x142909193: mov r9, rbx
    r9 = v3992;

    // 0x1429091b7: mov r12, rdx
    r12 = v5045;

    // 0x1429091c4: xor r8, rdx
    r8 = v5054;

    // 0x1429091cb: mov rcx, r8
    rcx = v5063;

    // 0x1429091d2: mov r14, r8
    r14 = v5063;

    // 0x1429091e6: add rax, r10
    rax = v4940;

    // 0x142909201: add rdx, rax
    rdx = v5110;

    // 0x14290920e: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2992;

    // 0x142909215: mov rdi, r14
    rdi = v5161;

    // 0x142909218: xor rdi, rax
    rdi = t83;

    // 0x14290921b: imul rdi, rax
    rdi = t84;

    // 0x14290921f: mov rcx, rdi
    rcx = v5172;

    // 0x142909222: shr rcx, 0x3c
    rcx = t85;

    // 0x142909226: mov r9, rdi
    r9 = v5172;

    // 0x142909229: shr r9, 0x20
    r9 = t86;

    // 0x14290922d: shr r9, cl
    r9 = t87;

    // 0x142909230: xor r9, rdi
    r9 = t88;

    // 0x142909233: imul r9, rax
    r9 = t89;

    // 0x142909237: xor r9, qword ptr [rbp - 0x20]
    r9 = t90;

    // 0x142909242: mov r8, qword ptr [rbp - 0x58]
    r8 = v2945;

    // 0x142909256: mov rbx, rax
    rbx = v5249;

    // 0x142909259: mov rcx, r9
    rcx = v5212;

    // 0x14290925c: sub rcx, rdx
    rcx = t91;

    // 0x14290925f: sub rcx, rsi
    rcx = v5259;

    // 0x14290926c: add rax, rcx
    rax = t92;

    // 0x142909279: mov r9, r14
    r9 = v5161;

    // 0x14290927c: xor r9, rdi
    r9 = t93;

    // 0x14290927f: imul r9, rdi
    r9 = t94;

    // 0x142909283: mov rcx, r9
    rcx = v5296;

    // 0x142909286: shr rcx, 0x3c
    rcx = t95;

    // 0x14290928a: mov r13, r9
    r13 = v5296;

    // 0x14290928d: shr r13, 0x20
    r13 = t96;

    // 0x142909291: shr r13, cl
    r13 = t97;

    // 0x142909294: xor r13, r9
    r13 = t98;

    // 0x142909297: imul r13, rdi
    r13 = t99;

    // 0x14290929b: xor r13, qword ptr [rbp - 0x40]
    r13 = t100;

    // 0x1429092a3: mov r14, qword ptr [rbp - 0x50]
    r14 = v3381;

    // 0x1429092a7: imul rax, r14
    rax = t101;

    // 0x1429092ab: lea rcx, [rsi + rax]
    rcx = v5356;

    // 0x1429092af: add rcx, rdx
    rcx = t102;

    // 0x1429092b2: mov rdi, r13
    rdi = v5336;

    // 0x1429092b5: sub rdi, rdx
    rdi = t103;

    // 0x1429092b8: sub rdi, rsi
    rdi = v5372;

    // 0x1429092bb: sub rdi, rax
    rdi = t104;

    // 0x1429092c8: sub rax, rcx
    rax = t105;

    // 0x1429092cb: mov r9, qword ptr [rbp - 0x80]
    r9 = v3657;

    // 0x1429092cf: imul rax, r9
    rax = v5398;

    // 0x1429092d3: sub rdi, rax
    rdi = t106;

    // 0x1429092e0: add rdx, rdi
    rdx = t107;

    // 0x1429092e3: add rcx, qword ptr [rbp - 0xa0]
    rcx = t108;

    // 0x1429092ea: add rcx, rax
    rcx = t109;

    // 0x1429092f7: add rax, rcx
    rax = t110;

    // 0x1429092fa: mov rsi, rax
    rsi = v5448;

    // 0x142909306: mov rax, qword ptr [rbp - 0x88]
    rax = v3948;

    // 0x142909310: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3639;

    // 0x142909314: imul rdx, rdi
    rdx = t111;

    // 0x142909318: add rsi, rdx
    rsi = t112;

    // 0x14290931f: mov r10, qword ptr [rbp - 0x38]
    r10 = v3775;

    // 0x142909323: sub r10, rax
    r10 = v5509;

    // 0x142909326: mov rcx, r12
    rcx = v5052;

    // 0x142909329: mov r12, qword ptr [rbp - 0x28]
    r12 = v4910;

    // 0x14290932d: or rcx, r12
    rcx = v5521;

    // 0x142909330: imul rcx, r10
    rcx = v5511;

    // 0x142909334: add rax, rcx
    rax = v5530;

    // 0x142909337: mov rdx, r14
    rdx = v5354;

    // 0x14290933a: or rdx, rbx
    rdx = t113;

    // 0x14290933d: mov r13, rbx
    r13 = v5255;

    // 0x142909344: sub r11, rax
    r11 = t114;

    // 0x142909347: imul r11, rdx
    r11 = t115;

    // 0x142909358: sub rdx, rax
    rdx = t116;

    // 0x14290935b: sub rdx, r11
    rdx = t117;

    // 0x142909368: add rsi, rdx
    rsi = t118;

    // 0x14290936b: add rax, r11
    rax = t119;

    // 0x14290936e: add r11, rcx
    r11 = t120;

    // 0x142909371: mov rcx, r10
    rcx = v5511;

    // 0x142909374: sub rcx, r11
    rcx = t121;

    // 0x142909377: imul rsi, r9
    rsi = v5603;

    // 0x14290937b: add rax, rsi
    rax = t122;

    // 0x14290937e: sub rcx, rsi
    rcx = t123;

    // 0x142909381: imul rcx, rdi
    rcx = t124;

    // 0x142909385: add rcx, rax
    rcx = t125;

    // 0x14290938c: mov rax, r8
    rax = v5230;

    // 0x142909392: mov r10, rax
    r10 = v5682;

    // 0x142909395: mov rbx, rax
    rbx = v5682;

    // 0x14290939c: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3788;

    // 0x1429093bf: mov rax, r10
    rax = v5706;

    // 0x1429093c5: mov rcx, rax
    rcx = v5720;

    // 0x1429093c8: add rdx, rdi
    rdx = v5712;

    // 0x1429093cb: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3801;

    // 0x1429093da: add rsi, rdx
    rsi = v5727;

    // 0x1429093dd: mov rax, r8
    rax = v5704;

    // 0x1429093e0: add rcx, r8
    rcx = v5704;

    // 0x142909401: mov r9, rax
    r9 = v5779;

    // 0x142909404: add rdx, rdi
    rdx = v5773;

    // 0x142909407: mov rax, r11
    rax = v5735;

    // 0x14290940e: add rax, rdx
    rax = v5786;

    // 0x142909411: mov r8, rax
    r8 = v5800;

    // 0x14290942c: mov rax, r10
    rax = v5706;

    // 0x142909432: mov r11, rax
    r11 = v5820;

    // 0x142909435: add rdx, rdi
    rdx = v5812;

    // 0x14290943c: add rbx, rdx
    rbx = v5827;

    // 0x14290943f: add r9, rax
    r9 = v5820;

    // 0x142909445: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3381;

    // 0x142909451: add rcx, r9
    rcx = v5869;

    // 0x142909457: mov al, byte ptr [rbp - 2]
    rax = t126;

    // 0x14290945a: and al, byte ptr [rbp - 1]
    rax = t127;

    // 0x14290945d: and al, byte ptr [rbp - 0x48]
    rax = t128;

    // 0x142909460: movzx eax, al
    rax = t129;

    // 0x142909463: or eax, r15d
    rax = t130;

    // 0x142909466: and eax, dword ptr [rbp - 0x10]
    rax = t131;

    // 0x14290946d: sub r11, r9
    r11 = v5825;

    // 0x142909470: sbb rbx, r8
    rbx = v5839;

    // 0x14290947b: add r11, rcx
    r11 = v5873;

    // 0x142909481: mov rax, qword ptr [rbp - 0x60]
    rax = v3814;

    // 0x142909485: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3827;

    // 0x14290948c: sub rax, rcx
    rax = t132;

    // 0x142909492: or r12, rdi
    r12 = t133;

    // 0x142909495: or r12, qword ptr [rbp - 0x90]
    r12 = t134;

    // 0x14290949c: or r12, qword ptr [rbp - 0x30]
    r12 = v6002;

    // 0x1429094a4: imul rax, r12
    rax = t135;

    // 0x1429094a8: add rax, rcx
    rax = t136;

    // 0x1429094af: mov r14, qword ptr [rbp - 0x88]
    r14 = v3948;

    // 0x1429094b9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3868;

    // 0x1429094bd: or eax, edx
    rax = t137;

    // 0x1429094bf: lea r8d, [r14 + rdx]
    r8 = t138;

    // 0x1429094c3: mov edi, r8d
    rdi = t138;

    // 0x1429094ce: mov eax, edx
    rax = t139;

    // 0x1429094d0: and eax, esi
    rax = t140;

    // 0x1429094d2: and edi, esi
    rdi = t141;

    // 0x1429094d7: shr rdx, 0x1b
    rdx = t142;

    // 0x1429094db: mov r13d, edx
    r13 = t143;

    // 0x1429094de: and r13d, esi
    r13 = t144;

    // 0x1429094e1: mov r15, r14
    r15 = v6050;

    // 0x1429094e8: lea r9d, [r15 + rdx]
    r9 = t145;

    // 0x1429094ec: or edx, r15d
    rdx = t146;

    // 0x1429094fe: seta r10b
    r10 = t147;

    // 0x142909502: add r9d, r12d
    r9 = t145;

    // 0x142909505: mov ecx, r9d
    rcx = t145;

    // 0x142909508: and ecx, esi
    rcx = t148;

    // 0x14290950d: sub r9d, r10d
    r9 = t149;

    // 0x142909510: and esi, r9d
    rsi = t150;

    // 0x142909513: shl r9, 0x1b
    r9 = t151;

    // 0x142909517: or r8, r9
    r8 = v6220;

    // 0x14290951a: mov r9, qword ptr [rbp - 0x68]
    r9 = v3868;

    // 0x14290951e: shr r9, 0x36
    r9 = t152;

    // 0x142909529: or edi, r9d
    rdi = t153;

    // 0x14290954f: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3479;

    // 0x142909556: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5490;

    // 0x14290955e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5661;

    // 0x142909571: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6031;

    // 0x14290957a: seta al
    rax = t154;

    // 0x14290957d: add edx, r10d
    rdx = t155;

    // 0x142909580: neg edx
    rdx = t156;

    // 0x14290958a: sete cl
    rcx = t157;

    // 0x14290958d: and ecx, r10d
    rcx = t158;

    // 0x142909590: or ecx, eax
    rcx = t159;

    // 0x142909592: add ecx, edi
    rcx = t160;

    // 0x142909594: add r14d, r9d
    r14 = t161;

    // 0x142909597: add r14d, r13d
    r14 = t161;

    // 0x14290959a: sub r14d, ecx
    r14 = t162;

    // 0x1429095a7: and rax, r8
    rax = t163;

    // 0x1429095aa: shl r14, 0x36
    r14 = t164;

    // 0x1429095ae: or rax, r14
    rax = t165;

    // 0x1429095b1: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3842;

    // 0x1429095b8: sub rcx, rax
    rcx = t166;

    // 0x1429095bb: mov r8, qword ptr [rbp - 0x10]
    r8 = v6009;

    // 0x1429095bf: imul rcx, r8
    rcx = t167;

    // 0x1429095c3: add rcx, rax
    rcx = t168;

    // 0x1429095ce: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5255;

    // 0x1429095d2: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3855;

    // 0x1429095e8: add rdx, rdi
    rdx = v6540;

    // 0x142909607: add rsi, rdi
    rsi = v6568;

    // 0x14290960a: mov r13, qword ptr [rbp - 0x50]
    r13 = v3381;

    // 0x142909612: add rdx, rsi
    rdx = v6582;

    // 0x142909615: sub rdi, rsi
    rdi = v6568;

    // 0x142909620: add rdi, rdx
    rdi = v6586;

    // 0x14290962b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v3747;

    // 0x14290963a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3868;

    // 0x14290963e: sub rcx, rax
    rcx = t169;

    // 0x142909641: imul rcx, r8
    rcx = t170;

    // 0x142909645: add rcx, rax
    rcx = t171;

    // 0x142909650: mov r14, qword ptr [rbp - 0x58]
    r14 = v5682;

    // 0x142909654: mov r9, r14
    r9 = v6671;

    // 0x142909657: mov r8, qword ptr [rbp - 0x100]
    r8 = v3881;

    // 0x14290967a: mov rax, r9
    rax = v6677;

    // 0x142909680: mov rcx, rax
    rcx = v6691;

    // 0x142909683: add rdx, rdi
    rdx = v6683;

    // 0x142909686: mov rbx, r14
    rbx = v6671;

    // 0x142909689: mov r11, qword ptr [rbp - 0x108]
    r11 = v3894;

    // 0x142909698: add rsi, rdx
    rsi = v6698;

    // 0x14290969b: mov rax, r8
    rax = v6675;

    // 0x14290969e: add rcx, r8
    rcx = v6675;

    // 0x1429096bf: mov r8, rax
    r8 = v6752;

    // 0x1429096c2: add rdx, rdi
    rdx = v6746;

    // 0x1429096c9: add r11, rdx
    r11 = v6759;

    // 0x1429096e4: mov rax, r9
    rax = v6677;

    // 0x1429096ea: add rdx, rdi
    rdx = v6781;

    // 0x1429096f1: add rbx, rdx
    rbx = v6794;

    // 0x1429096f4: add r8, rax
    r8 = v6789;

    // 0x1429096f7: mov rdx, r11
    rdx = v6771;

    // 0x142909705: add rcx, r8
    rcx = v6836;

    // 0x14290970b: sub rax, r8
    rax = v6789;

    // 0x14290970e: sbb rbx, rdx
    rbx = v6806;

    // 0x142909711: mov r15, qword ptr [rbp - 0x48]
    r15 = v5918;

    // 0x14290971d: add rax, rcx
    rax = v6840;

    // 0x142909733: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3907;

    // 0x14290973a: mov rax, qword ptr [rbp - 0xd0]
    rax = v4359;

    // 0x142909741: sub rbx, rax
    rbx = v6920;

    // 0x142909744: imul rbx, qword ptr [rbp - 0x10]
    rbx = t172;

    // 0x142909749: add rbx, rax
    rbx = v6932;

    // 0x14290974c: mov r11, r14
    r11 = v6671;

    // 0x14290974f: mov rsi, r14
    rsi = v6671;

    // 0x142909752: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3920;

    // 0x142909767: mov rax, r11
    rax = v6950;

    // 0x14290976d: mov rcx, rax
    rcx = v6958;

    // 0x14290977e: add rdx, rax
    rdx = v6967;

    // 0x142909781: mov r14, qword ptr [rbp - 0x120]
    r14 = v3933;

    // 0x142909790: add r8, rdx
    r8 = v6971;

    // 0x142909793: mov rax, rdi
    rax = v6948;

    // 0x142909796: add rcx, rdi
    rcx = v6948;

    // 0x1429097b7: mov rdi, rax
    rdi = v7023;

    // 0x1429097ba: add rdx, r9
    rdx = v7017;

    // 0x1429097c1: add r14, rdx
    r14 = v7030;

    // 0x1429097dc: mov rax, r11
    rax = v6950;

    // 0x1429097e2: add rdx, r9
    rdx = v7052;

    // 0x1429097e9: add rsi, rdx
    rsi = v7065;

    // 0x1429097ec: add rdi, rax
    rdi = v7060;

    // 0x1429097ef: mov rdx, r14
    rdx = v7042;

    // 0x1429097fd: add rcx, rdi
    rcx = v7107;

    // 0x142909803: sub rax, rdi
    rax = v7060;

    // 0x142909806: sbb rsi, rdx
    rsi = v7077;

    // 0x142909811: add rax, rcx
    rax = v7111;

    // 0x14290982f: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v3762;

    // 0x142909836: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4563;

    // 0x14290984e: mov r8, qword ptr [rbp - 0x28]
    r8 = v4910;

    // 0x142909852: imul rdx, r8
    rdx = v7208;

    // 0x142909869: mov r10, qword ptr [rbp - 0x20]
    r10 = v5255;

    // 0x14290986d: imul rcx, r10
    rcx = v7240;

    // 0x142909871: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v5212;

    // 0x142909878: sub rsi, rdx
    rsi = t173;

    // 0x14290987b: sub rsi, rcx
    rsi = t174;

    // 0x14290987e: mov r11, rsi
    r11 = v7264;

    // 0x14290988b: add rsi, r11
    rsi = t175;

    // 0x14290988e: mov r11, qword ptr [rbp - 0x40]
    r11 = v5336;

    // 0x142909892: sub r11, rdx
    r11 = t176;

    // 0x142909895: imul rsi, r13
    rsi = t177;

    // 0x142909899: sub r11, rcx
    r11 = t178;

    // 0x14290989c: sub r11, rsi
    r11 = t179;

    // 0x1429098a9: add rdx, r11
    rdx = t180;

    // 0x1429098af: add rcx, rsi
    rcx = t181;

    // 0x1429098bc: add rax, rcx
    rax = t182;

    // 0x1429098bf: mov rbx, qword ptr [rbp - 0x78]
    rbx = v3639;

    // 0x1429098c3: imul rdx, rbx
    rdx = t183;

    // 0x1429098c7: add rax, rdx
    rax = t184;

    // 0x1429098dc: imul rax, r10
    rax = v7375;

    // 0x1429098e0: mov r11, r10
    r11 = v7248;

    // 0x142909905: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4741;

    // 0x14290991a: lea rdx, [rax + rcx]
    rdx = v7420;

    // 0x14290991e: imul rdx, r8
    rdx = v7422;

    // 0x142909937: sub rax, rsi
    rax = v7428;

    // 0x142909941: sub rax, rcx
    rax = v7450;

    // 0x142909951: imul rdi, r13
    rdi = t185;

    // 0x142909955: sub rax, rdi
    rax = t186;

    // 0x142909962: add r8, rax
    r8 = t187;

    // 0x142909965: imul r8, qword ptr [rbp - 0x80]
    r8 = v7502;

    // 0x142909978: sub rax, r8
    rax = t188;

    // 0x14290997b: add rax, r9
    rax = t189;

    // 0x14290997e: imul rax, rbx
    rax = t190;

    // 0x142909982: add r10, qword ptr [rbp - 0x98]
    r10 = v2794;

    // 0x14290998c: add r10, rsi
    r10 = v7548;

    // 0x14290998f: add r10, rcx
    r10 = v7556;

    // 0x142909992: add r10, rdi
    r10 = t191;

    // 0x142909995: add r10, r8
    r10 = t192;

    // 0x142909998: add r10, rax
    r10 = t193;

    // 0x1429099a5: add rax, r10
    rax = t194;

    // 0x1429099a8: add rax, qword ptr [rbp - 0x18]
    rax = t195;

    // 0x1429099b3: pop rbp
    rbp = v2057;

    // 0x14048a4b9: mov rsp, r12
    rsp = v6330;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6345;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6380;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6519;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6606;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6625;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6652;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6936;

    // 0x1400cb87f: mov rsi, rcx
    rsi = v7640;

    // 0x1400cb896: mov rdx, rcx
    rdx = v7640;

    // 0x1400cb899: imul rdx, rax
    rdx = t196;

    // 0x1400cb89d: mov rbx, rdx
    rbx = v7770;

    // 0x1400cb8a0: shr rbx, 0x20
    rbx = t197;

    // 0x1400cb8a4: mov rcx, rdx
    rcx = v7770;

    // 0x1400cb8a7: shr rcx, 0x3c
    rcx = t198;

    // 0x1400cb8ab: shr rbx, cl
    rbx = t199;

    // 0x1400cb8ae: xor rbx, rdx
    rbx = t200;

    // 0x1400cb8b1: imul rbx, rax
    rbx = t201;

    // 0x1400cb8b5: xor rbx, rsi
    rbx = t202;

    // 0x1400cb8b8: imul rdi, rbx
    rdi = t203;

    // 0x1400cb8c3: neg rdi
    rdi = t204;

    // 0x1400cb8de: imul rcx, rbx
    rcx = t205;

    // 0x1400cb8ec: xor rdx, rcx
    rdx = t206;

    // 0x1400cb902: imul rax, rbx
    rax = t207;

    // 0x1400cb910: xor rdx, rsi
    rdx = t208;

    // 0x1400cb913: xor rdx, rax
    rdx = t209;

    // 0x1400cb916: imul r8d, ebx, 0x56306e04
    r8 = t210;

    // 0x1400cb91d: xor r8d, 0x6df3b34b
    r8 = t211;

    // 0x1400cb92e: imul rax, rbx
    rax = t212;

    // 0x1400cb939: sub r9, rax
    r9 = t213;

    // 0x14038d2ef: pop rax
    rax = t214;

    // 0x14038d2f8: pop rax
    rax = v7902;

    // 0x14038d313: pop rax
    rax = v8158;

    // 0x14038d3d5: pop rbx
    rbx = v7810;

    // 0x14038d3d6: pop rax
    rax = v8205;

    // 0x14189ddb2: mov rax, qword ptr [r12 + 0xb8]
    rax = v8267;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v8583;

    // 0x14038efcd: mov rsp, r12
    rsp = v8550;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t215;
    zmm0 = t216;
    zmm0 = t217;
    zmm0 = t218;
    zmm0 = t219;
    zmm0 = t220;
    zmm0 = t221;
    zmm0 = t222;
    zmm0 = t223;

    // 0x14038f004: mov r12, rsp
    r12 = v8623;

    // 0x141d0f853: mov edi, dword ptr [r12 + 0x28]
    rdi = t211;

    // 0x141d0f85d: mov r9, qword ptr [r12 + 0x48]
    r9 = v7652;

    // 0x141d0f862: mov r10, qword ptr [r12 + 0x80]
    r10 = v7762;

    // 0x141d0f87a: mov r11, qword ptr [r12 + 0xf0]
    r11 = v7674;

    // 0x141d0f882: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v7676;

    // 0x141d0f88a: mov r14, qword ptr [r12 + 0x118]
    r14 = v7682;

    // 0x141d0f892: mov r15, qword ptr [r12 + 0x148]
    r15 = v8280;

    // 0x141d0f89a: mov r13, qword ptr [r12 + 0x150]
    r13 = v7823;

    // 0x141d0f8a2: mov rdx, qword ptr [r12 + 0x168]
    rdx = v7880;

    // 0x141d0f8fe: xor rsi, rdx
    rsi = t224;

    // 0x141d0f943: xor rsi, rdx
    rsi = t225;

    // 0x141d0f964: xor rcx, rdx
    rcx = t226;

    // 0x14130e962: mov rax, qword ptr [r12 + 0xa0]
    rax = v9823;

    // 0x14130e97a: mov rsi, qword ptr [r12 + 0x148]
    rsi = v9899;

    // 0x14045d391: mov rsp, r12
    rsp = v9597;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v9933;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = t227;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = v9779;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v9794;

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
    r9 = v7908;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = 0x2000000;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v9860;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v9878;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v9899;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v7823;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v9931;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x1401b0885: mov rsi, rdx
    rsi = v10049;

    // 0x1401b0888: mov rdi, rcx
    rdi = v9993;

    // 0x1401b0895: mov rdx, rcx
    rdx = v9993;

    // 0x1401b0898: imul rdx, rax
    rdx = t228;

    // 0x1401b089c: mov rbx, rdx
    rbx = v10123;

    // 0x1401b089f: shr rbx, 0x20
    rbx = t229;

    // 0x1401b08a3: mov rcx, rdx
    rcx = v10123;

    // 0x1401b08a6: shr rcx, 0x3c
    rcx = t230;

    // 0x1401b08aa: shr rbx, cl
    rbx = t231;

    // 0x1401b08ad: xor rbx, rdx
    rbx = t232;

    // 0x1401b08b0: imul rbx, rax
    rbx = t233;

    // 0x1401b08b4: xor rbx, rdi
    rbx = t234;

    // 0x1401b08c1: imul rax, rbx
    rax = t235;

    // 0x1401b08cf: xor rcx, rdi
    rcx = t236;

    // 0x1401b08d2: xor rcx, rax
    rcx = t237;

    // 0x1401b08df: imul rax, rbx
    rax = t238;

    // 0x1401b08ed: xor r8, rax
    r8 = t239;

    // 0x1401b08fa: imul rax, rbx
    rax = t240;

    // 0x1401b0905: sub r9, rax
    r9 = t241;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v10200;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v10223;

    // 0x1400ccdc3: mov rax, rcx
    rax = v10185;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v10185;

    // 0x1400ccdd3: imul r9, r8
    r9 = t242;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v10320;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t243;

    // 0x1400ccdde: mov rcx, r9
    rcx = v10320;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t244;

    // 0x1400ccde5: mov r10, rdx
    r10 = v10326;

    // 0x1400ccde8: shr r10, cl
    r10 = t245;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = v10310;

    // 0x1400ccdf4: xor r10, r9
    r10 = t246;

    // 0x1400ccdf7: imul r10, r8
    r10 = t247;

    // 0x1400ccdfb: xor r10, rax
    r10 = t248;

    // 0x1400ccdfe: shr rdx, cl
    rdx = t249;

    // 0x1400cce0b: imul r15, r10
    r15 = t250;

    // 0x1400cce0f: xor rdx, r9
    rdx = t251;

    // 0x1400cce12: imul rdx, r8
    rdx = t252;

    // 0x1400cce16: xor rdx, rax
    rdx = t253;

    // 0x1400cce23: imul rcx, rdx
    rcx = t254;

    // 0x1400cce31: xor rbx, rax
    rbx = t255;

    // 0x1400cce34: xor rbx, rcx
    rbx = t256;

    // 0x1400cce3e: sub rax, r15
    rax = t257;

    // 0x1400cce41: mov rcx, rbx
    rcx = v10424;

    // 0x1400ccc09: mov rax, rcx
    rax = v10441;

    // 0x1400ccc5c: mov rbx, rcx
    rbx = v10441;

    // 0x1400ccc5f: imul rbx, rdx
    rbx = t258;

    // 0x1400ccc63: mov rsi, rbx
    rsi = v10559;

    // 0x1400ccc66: shr rsi, 0x20
    rsi = t259;

    // 0x1400ccc6a: mov rcx, rbx
    rcx = v10559;

    // 0x1400ccc6d: shr rcx, 0x3c
    rcx = t260;

    // 0x1400ccc71: shr rsi, cl
    rsi = t261;

    // 0x1400ccc74: xor rsi, rbx
    rsi = t262;

    // 0x1400ccc77: imul rsi, rdx
    rsi = t263;

    // 0x1400ccc7b: xor rsi, rax
    rsi = t264;

    // 0x1400ccc7e: imul r11, rsi
    r11 = t265;

    // 0x1400ccc89: neg r11
    r11 = t266;

    // 0x1400cccb5: or rdx, rax
    rdx = v10631;

    // 0x1400cccb8: mov rbx, rsp
    rbx = v10527;

    // 0x1400ccccb: xor r15, rdx
    r15 = v10662;

    // 0x1400cccce: imul r10, rsi
    r10 = t267;

    // 0x1400cccd2: xor r10, r12
    r10 = t268;

    // 0x1400cccd5: mov rdx, r15
    rdx = v10664;

    // 0x1400cccdc: imul r9, rsi
    r9 = t269;

    // 0x1400ccce0: xor r9, r14
    r9 = t270;

    // 0x1400ccce3: mov r14, rdx
    r14 = v10684;

    // 0x1400ccce6: mov ecx, r9d
    rcx = t271;

    // 0x1400cccec: imul r8, rsi
    r8 = t272;

    // 0x1400cccf0: xor r8, rdi
    r8 = t273;

    // 0x1400cccf3: mov rax, rdx
    rax = v10684;

    // 0x1400cccf6: mov ecx, r8d
    rcx = t274;

    // 0x1400ccd01: xor r14, rdx
    r14 = v10736;

    // 0x1400ccd08: xor r15, rbx
    r15 = v10647;

    // 0x1400ccd0b: xor r15, r14
    r15 = v10754;

    // 0x1400ccd0e: mov rdx, r15
    rdx = v10761;

    // 0x1400ccd11: imul rdx, r10
    rdx = t275;

    // 0x1400ccd15: mov rdi, rdx
    rdi = v10770;

    // 0x1400ccd18: mov ecx, r9d
    rcx = t276;

    // 0x1400ccd1b: shr rdi, cl
    rdi = t277;

    // 0x1400ccd1e: mov rax, rdx
    rax = v10770;

    // 0x1400ccd21: mov ecx, r8d
    rcx = t278;

    // 0x1400ccd24: shr rax, cl
    rax = t279;

    // 0x1400ccd27: mov ecx, eax
    rcx = t280;

    // 0x1400ccd29: shr rdi, cl
    rdi = t281;

    // 0x1400ccd2c: xor rdi, rdx
    rdi = t282;

    // 0x1400ccd2f: imul rdi, r10
    rdi = t283;

    // 0x1400ccd33: xor rdi, r15
    rdi = t284;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    rax = v10839;

    // 0x1400ccd52: imul rsi, rax
    rsi = t285;

    // 0x1400ccd60: xor rax, rsi
    rax = t286;

    // 0x1400ccd6a: mov rdx, rax
    rdx = v10877;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    rdx = v10819;

    // 0x1400ccd73: add rdx, rax
    rdx = t287;

    // 0x1400ccd76: mov r11, rsp
    r11 = v10527;

    // 0x1400ccd79: xor r11, rdx
    r11 = t288;

    // 0x1400ccd7c: mov rsi, r11
    rsi = v10916;

    // 0x1400ccd7f: imul rsi, r10
    rsi = t289;

    // 0x1400ccd83: mov rax, rsi
    rax = v10925;

    // 0x1400ccd86: mov ecx, r9d
    rcx = t290;

    // 0x1400ccd89: shr rax, cl
    rax = t291;

    // 0x1400ccd8c: mov rdx, rsi
    rdx = v10925;

    // 0x1400ccd8f: mov ecx, r8d
    rcx = t292;

    // 0x1400ccd92: shr rdx, cl
    rdx = t293;

    // 0x1400ccd95: mov ecx, edx
    rcx = t294;

    // 0x1400ccd97: shr rax, cl
    rax = t295;

    // 0x1400ccd9a: xor rax, rsi
    rax = t296;

    // 0x1400ccd9d: imul rax, r10
    rax = t297;

    // 0x1400ccda1: xor rax, r11
    rax = t298;

    // 0x1400ccda8: pop rbx
    rbx = v10424;

    // 0x1400ccda9: pop rdi
    rdi = v10351;

    // 0x1400ccdaa: pop rsi
    rsi = v10312;

    // 0x1400ccdab: pop r12
    r12 = v10003;

    // 0x1400ccdad: pop r14
    r14 = v10005;

    // 0x1400ccdaf: pop r15
    r15 = v10387;

    // 0x1400cce46: mov rcx, rax
    rcx = v10974;

    // 0x1400cce49: mov r8, rax
    r8 = v10974;

    // 0x1400cce4c: imul r8, rdi
    r8 = t299;

    // 0x1400cce83: mov rax, rcx
    rax = v11009;

    // 0x1400cce86: mul rdi
    rax = t300;
    rdx = t301;

    // 0x1400cce89: add rsi, rdx
    rsi = v11029;

    // 0x1400cce8c: mov rax, rsi
    rax = v11033;

    // 0x1400cce93: pop rbx
    rbx = v10163;

    // 0x1400cce94: pop rdi
    rdi = v10117;

    // 0x1400cce95: pop rsi
    rsi = v10115;

    // 0x1400cce96: pop r14
    r14 = v10005;

    // 0x1400cce98: pop r15
    r15 = v10029;

    // 0x1401b090d: mov eax, eax
    rax = t302;

    // 0x1401b0919: imul rcx, rbx
    rcx = t303;

    // 0x1401b0924: sub rdx, rcx
    rdx = t304;

    // 0x1401b0934: imul rax, rbx
    rax = t305;

    // 0x1401b0942: xor r9, rdi
    r9 = t306;

    // 0x1401b0945: xor r9, rax
    r9 = t307;

    // 0x1401b0948: imul r8d, ebx, 0xfed9bbf4
    r8 = t308;

    // 0x1401b094f: xor r8d, 0x15c88100
    r8 = t309;

    // 0x1401b0960: imul rax, rbx
    rax = t310;

    // 0x1401b096b: sub r10, rax
    r10 = t311;

    // 0x1401b096e: mov rdx, rsi
    rdx = v11057;

    // 0x1401b0975: pop rbx
    rbx = v10043;

    // 0x1401b0976: pop rdi
    rdi = v10045;

    // 0x1401b0977: pop rsi
    rsi = v10013;

    // 0x1401b0987: mov rsi, rdx
    rsi = v11140;

    // 0x1401b0996: mov r15, r9
    r15 = v11104;

    // 0x1401b0999: imul r15, rax
    r15 = t312;

    // 0x1401b099d: mov rdx, r15
    rdx = v11248;

    // 0x1401b09a0: shr rdx, 0x20
    rdx = t313;

    // 0x1401b09a4: mov rcx, r15
    rcx = v11248;

    // 0x1401b09a7: shr rcx, 0x3c
    rcx = t314;

    // 0x1401b09ab: shr rdx, cl
    rdx = t315;

    // 0x1401b09b7: xor r15, rdx
    r15 = t316;

    // 0x1401b09ba: imul r15, rax
    r15 = t317;

    // 0x1401b09be: xor r15, r9
    r15 = t318;

    // 0x1401b09cb: imul rax, r15
    rax = t319;

    // 0x1401b09d9: xor rcx, rax
    rcx = t320;

    // 0x1401b09df: setae al
    rax = t321;

    // 0x1401b09e4: sete cl
    rcx = t322;

    // 0x1401b09e7: or cl, al
    rcx = t323;

    // 0x1401b09ef: mov ebp, r8d
    rbp = t309;

    // 0x1401b09fc: imul rax, r15
    rax = t324;

    // 0x1401b0a0a: xor rdi, rax
    rdi = t325;

    // 0x1401b0a0d: lea r14, [rsi + rdi]
    r14 = t326;

    // 0x1401b0a1b: imul rax, r15
    rax = t327;

    // 0x1401b0a26: neg rax
    rax = t328;

    // 0x1401b0a37: imul rax, r15
    rax = t329;

    // 0x1401b0a42: neg rax
    rax = t330;

    // 0x1401b0a53: imul rax, r15
    rax = t331;

    // 0x1401b0a61: xor r9, r8
    r9 = t332;

    // 0x1401b0a64: xor r9, rax
    r9 = t333;

    // 0x1401b0a82: imul r8, r15
    r8 = t334;

    // 0x1401b0a8d: sub r10, r8
    r10 = t335;

    // 0x1401b0a90: mov r8, r9
    r8 = v11415;

    // 0x1401b0a93: mov r9, rax
    r9 = v11424;

    // 0x14014ff78: mov rsi, r8
    rsi = v11454;

    // 0x14014ff7b: mov rax, rcx
    rax = v11431;

    // 0x14014ff88: mov r10, rsi
    r10 = v11526;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11534;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v11534;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11398;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffb1: or rax, r9
    rax = v11456;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t343;

    // 0x14014ffc9: neg rcx
    rcx = t344;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t345;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t346;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t347;

    // 0x14014fff8: imul rdx, rbx
    rdx = t348;

    // 0x140150003: sub r9, rdx
    r9 = t349;

    // 0x140150006: mov rdx, rax
    rdx = v11590;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fee20;

    // 0x140097d91: mov r9, rdx
    r9 = v11653;

    // 0x140097d94: mov rax, rcx
    rax = v11630;

    // 0x140097da1: mov r10, rcx
    r10 = v11630;

    // 0x140097da4: imul r10, rdx
    r10 = t350;

    // 0x140097da8: mov rsi, r10
    rsi = v11711;

    // 0x140097dab: shr rsi, 0x20
    rsi = t351;

    // 0x140097daf: mov rcx, r10
    rcx = v11711;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t352;

    // 0x140097db6: shr rsi, cl
    rsi = t353;

    // 0x140097db9: xor rsi, r10
    rsi = t354;

    // 0x140097dbc: imul rsi, rdx
    rsi = t355;

    // 0x140097dc0: xor rsi, rax
    rsi = t356;

    // 0x140097dcd: imul rax, rsi
    rax = t357;

    // 0x140097ddb: xor rcx, rax
    rcx = t358;

    // 0x140097de8: imul rax, rsi
    rax = t359;

    // 0x140097df6: xor r11, rax
    r11 = t360;

    // 0x140097e03: imul rax, rsi
    rax = t361;

    // 0x140097e11: xor rsi, rax
    rsi = t362;

    // 0x140097e14: mov r10, rcx
    r10 = v11766;

    // 0x140097e1c: mov rax, r10
    rax = v11803;

    // 0x140097e22: div r8
    rax = 0xffffffffffffffff;
    rdx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t363;
    *(uint8_t*)0x7fff001fee4e = t364;
    *(uint8_t*)0x7fff001fee4d = t365;
    *(uint8_t*)0x7fff001fee4c = t366;
    *(uint8_t*)0x7fff001fee4b = t367;
    *(uint8_t*)0x7fff001fee4a = t368;
    *(uint8_t*)0x7fff001fee49 = t369;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t370;
    *(uint8_t*)0x7fff001fee76 = t371;
    *(uint8_t*)0x7fff001fee75 = t372;
    *(uint8_t*)0x7fff001fee74 = t373;
    *(uint8_t*)0x7fff001fee73 = t374;
    *(uint8_t*)0x7fff001fee72 = t375;
    *(uint8_t*)0x7fff001fee71 = t376;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t377;
    *(uint8_t*)0x7fff001fee96 = t378;
    *(uint8_t*)0x7fff001fee95 = t379;
    *(uint8_t*)0x7fff001fee94 = t380;
    *(uint8_t*)0x7fff001fee93 = t381;
    *(uint8_t*)0x7fff001fee92 = t382;
    *(uint8_t*)0x7fff001fee91 = t383;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t384;
    *(uint8_t*)0x7fff001feece = t385;
    *(uint8_t*)0x7fff001feecd = t386;
    *(uint8_t*)0x7fff001feecc = t387;
    *(uint8_t*)0x7fff001feecb = t388;
    *(uint8_t*)0x7fff001feeca = t389;
    *(uint8_t*)0x7fff001feec9 = t390;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t391;
    *(uint8_t*)0x7fff001fee26 = t392;
    *(uint8_t*)0x7fff001fee25 = t393;
    *(uint8_t*)0x7fff001fee24 = t394;
    *(uint8_t*)0x7fff001fee23 = t395;
    *(uint8_t*)0x7fff001fee22 = t396;
    *(uint8_t*)0x7fff001fee21 = t397;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t398;
    *(uint8_t*)0x7fff001fef2e = t399;
    *(uint8_t*)0x7fff001fef2d = t400;
    *(uint8_t*)0x7fff001fef2c = t401;
    *(uint8_t*)0x7fff001fef2b = t402;
    *(uint8_t*)0x7fff001fef2a = t403;
    *(uint8_t*)0x7fff001fef29 = t404;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t405;
    *(uint8_t*)0x7fff001fef3e = t406;
    *(uint8_t*)0x7fff001fef3d = t407;
    *(uint8_t*)0x7fff001fef3c = t408;
    *(uint8_t*)0x7fff001fef3b = t409;
    *(uint8_t*)0x7fff001fef3a = t410;
    *(uint8_t*)0x7fff001fef39 = t411;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t412;
    *(uint8_t*)0x7fff001fef46 = t413;
    *(uint8_t*)0x7fff001fef45 = t414;
    *(uint8_t*)0x7fff001fef44 = t415;
    *(uint8_t*)0x7fff001fef43 = t416;
    *(uint8_t*)0x7fff001fef42 = t417;
    *(uint8_t*)0x7fff001fef41 = t418;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t419;
    *(uint8_t*)0x7fff001fef66 = t420;
    *(uint8_t*)0x7fff001fef65 = t421;
    *(uint8_t*)0x7fff001fef64 = t422;
    *(uint8_t*)0x7fff001fef63 = t423;
    *(uint8_t*)0x7fff001fef62 = t424;
    *(uint8_t*)0x7fff001fef61 = t425;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t426;
    *(uint8_t*)0x7fff001fef96 = t427;
    *(uint8_t*)0x7fff001fef95 = t428;
    *(uint8_t*)0x7fff001fef94 = t429;
    *(uint8_t*)0x7fff001fef93 = t430;
    *(uint8_t*)0x7fff001fef92 = t431;
    *(uint8_t*)0x7fff001fef91 = t432;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t433;
    *(uint8_t*)0x7fff001fef9e = t434;
    *(uint8_t*)0x7fff001fef9d = t435;
    *(uint8_t*)0x7fff001fef9c = t436;
    *(uint8_t*)0x7fff001fef9b = t437;
    *(uint8_t*)0x7fff001fef9a = t438;
    *(uint8_t*)0x7fff001fef99 = t439;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t440;
    *(uint8_t*)0x7fff001fefb6 = t441;
    *(uint8_t*)0x7fff001fefb5 = t442;
    *(uint8_t*)0x7fff001fefb4 = t443;
    *(uint8_t*)0x7fff001fefb3 = t444;
    *(uint8_t*)0x7fff001fefb2 = t445;
    *(uint8_t*)0x7fff001fefb1 = t446;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1404561e4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1410a5fd6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1410a5fe7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429089e9: push rbp
    *(uint8_t*)0x7fff001fee37 = t419;
    *(uint8_t*)0x7fff001fee36 = t420;
    *(uint8_t*)0x7fff001fee35 = t421;
    *(uint8_t*)0x7fff001fee34 = t422;
    *(uint8_t*)0x7fff001fee33 = t423;
    *(uint8_t*)0x7fff001fee32 = t424;
    *(uint8_t*)0x7fff001fee31 = t425;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142908a01: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v2794;

    // 0x142908a29: cmp r15, rax
    *(bytes<0>*)<sym> = 0xddab997db156d006;

    // 0x142908a32: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2835;

    // 0x142908a40: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2852;

    // 0x142908a6a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x67fde3b0004aeeee;

    // 0x142908a7c: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7f5492ba723277be;

    // 0x142908a85: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v2945;

    // 0x142908a95: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7f5492ba723277bd;

    // 0x142908a9b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x142908b39: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t447;
    *(uint8_t*)0x7fff001fee16 = t448;
    *(uint8_t*)0x7fff001fee15 = t449;
    *(uint8_t*)0x7fff001fee14 = t450;
    *(uint8_t*)0x7fff001fee13 = t451;
    *(uint8_t*)0x7fff001fee12 = t452;
    *(uint8_t*)0x7fff001fee11 = t453;
    *(uint64_t*)0x7fff001fee10 = v3079;

    // 0x142908beb: and r13d, esi
    *(bytes<0>*)<sym> = t454;

    // 0x142908bee: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = t455;
    *(uint8_t*)0x7fff001fede6 = t456;
    *(uint8_t*)0x7fff001fede5 = t457;
    *(uint8_t*)0x7fff001fede4 = t458;
    *(uint8_t*)0x7fff001fede3 = t459;
    *(uint8_t*)0x7fff001fede2 = t460;
    *(uint8_t*)0x7fff001fede1 = t461;
    *(uint64_t*)0x7fff001fede0 = v3381;

    // 0x142908bf2: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2926;

    // 0x142908c0b: cmp r14, rcx
    *(bytes<0>*)<sym> = t462;

    // 0x142908c23: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t463;
    *(uint8_t*)0x7fff001fed8e = t464;
    *(uint8_t*)0x7fff001fed8d = t465;
    *(uint8_t*)0x7fff001fed8c = t466;
    *(uint8_t*)0x7fff001fed8b = t467;
    *(uint8_t*)0x7fff001fed8a = t468;
    *(uint8_t*)0x7fff001fed89 = t469;
    *(uint64_t*)0x7fff001fed88 = v2992;

    // 0x142908c52: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t470;
    *(uint8_t*)0x7fff001fedf6 = t471;
    *(uint8_t*)0x7fff001fedf5 = t472;
    *(uint8_t*)0x7fff001fedf4 = t473;
    *(uint8_t*)0x7fff001fedf3 = t474;
    *(uint8_t*)0x7fff001fedf2 = t475;
    *(uint8_t*)0x7fff001fedf1 = t476;
    *(uint64_t*)0x7fff001fedf0 = v3426;

    // 0x142908c60: cmp r12, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x142908c67: mov byte ptr [rbp - 2], dil
    *(uint8_t*)0x7fff001fee2e = t478;
    *(uint8_t*)0x7fff001fee2e = t478;

    // 0x142908ca1: cmp r12, rcx
    *(bytes<0>*)<sym> = t479;

    // 0x142908cad: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee2f = t480;
    *(uint8_t*)0x7fff001fee2f = t480;

    // 0x142908cb7: movzx eax, dil
    *(bytes<0>*)<sym> = t481;
    *(bytes<0>*)<sym> = t482;

    // 0x142908cbb: and eax, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x142908cbd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t484;
    *(uint8_t*)0x7fff001fedbe = t485;
    *(uint8_t*)0x7fff001fedbd = t486;
    *(uint8_t*)0x7fff001fedbc = t487;
    *(uint8_t*)0x7fff001fedbb = t488;
    *(uint8_t*)0x7fff001fedba = t489;
    *(uint8_t*)0x7fff001fedb9 = t490;
    *(uint64_t*)0x7fff001fedb8 = v3639;

    // 0x142908cc5: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3657;

    // 0x142908ccf: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t491;
    *(uint8_t*)0x7fff001feda6 = t492;
    *(uint8_t*)0x7fff001feda5 = t493;
    *(uint8_t*)0x7fff001feda4 = t494;
    *(uint8_t*)0x7fff001feda3 = t495;
    *(uint8_t*)0x7fff001feda2 = t496;
    *(uint8_t*)0x7fff001feda1 = t497;
    *(uint64_t*)0x7fff001feda0 = v3672;

    // 0x142908d01: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3479;

    // 0x142908d10: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t498;
    *(uint8_t*)0x7fff001fed3e = t499;
    *(uint8_t*)0x7fff001fed3d = t500;
    *(uint8_t*)0x7fff001fed3c = t501;
    *(uint8_t*)0x7fff001fed3b = t502;
    *(uint8_t*)0x7fff001fed3a = t503;
    *(uint8_t*)0x7fff001fed39 = t504;
    *(uint64_t*)0x7fff001fed38 = v3747;

    // 0x142908d1a: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3762;

    // 0x142908d25: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v3775;

    // 0x142908d2d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3788;

    // 0x142908d38: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3801;

    // 0x142908d43: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t512;
    *(uint8_t*)0x7fff001fedd6 = t513;
    *(uint8_t*)0x7fff001fedd5 = t514;
    *(uint8_t*)0x7fff001fedd4 = t515;
    *(uint8_t*)0x7fff001fedd3 = t516;
    *(uint8_t*)0x7fff001fedd2 = t517;
    *(uint8_t*)0x7fff001fedd1 = t518;
    *(uint64_t*)0x7fff001fedd0 = v3814;

    // 0x142908d4e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t519;
    *(uint8_t*)0x7fff001fed6e = t520;
    *(uint8_t*)0x7fff001fed6d = t521;
    *(uint8_t*)0x7fff001fed6c = t522;
    *(uint8_t*)0x7fff001fed6b = t523;
    *(uint8_t*)0x7fff001fed6a = t524;
    *(uint8_t*)0x7fff001fed69 = t525;
    *(uint64_t*)0x7fff001fed68 = v3827;

    // 0x142908d63: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t526;
    *(uint8_t*)0x7fff001fed4e = t527;
    *(uint8_t*)0x7fff001fed4d = t528;
    *(uint8_t*)0x7fff001fed4c = t529;
    *(uint8_t*)0x7fff001fed4b = t530;
    *(uint8_t*)0x7fff001fed4a = t531;
    *(uint8_t*)0x7fff001fed49 = t532;
    *(uint64_t*)0x7fff001fed48 = v3842;

    // 0x142908d71: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v3855;

    // 0x142908d7c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t533;
    *(uint8_t*)0x7fff001fedce = t534;
    *(uint8_t*)0x7fff001fedcd = t535;
    *(uint8_t*)0x7fff001fedcc = t536;
    *(uint8_t*)0x7fff001fedcb = t537;
    *(uint8_t*)0x7fff001fedca = t538;
    *(uint8_t*)0x7fff001fedc9 = t539;
    *(uint64_t*)0x7fff001fedc8 = v3868;

    // 0x142908d87: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3881;

    // 0x142908d95: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v3894;

    // 0x142908da3: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t540;
    *(uint8_t*)0x7fff001fed26 = t541;
    *(uint8_t*)0x7fff001fed25 = t542;
    *(uint8_t*)0x7fff001fed24 = t543;
    *(uint8_t*)0x7fff001fed23 = t544;
    *(uint8_t*)0x7fff001fed22 = t545;
    *(uint8_t*)0x7fff001fed21 = t546;
    *(uint64_t*)0x7fff001fed20 = v3907;

    // 0x142908db1: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3920;

    // 0x142908dbf: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3933;

    // 0x142908dd4: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3948;

    // 0x142908e57: mov qword ptr [rdx + rax], rcx
    *(uint8_t*)0x14032bf8f = 0x0;
    *(uint8_t*)0x14032bf8e = 0x0;
    *(uint8_t*)0x14032bf8d = 0x0;
    *(uint8_t*)0x14032bf8c = 0x0;
    *(uint8_t*)0x14032bf8b = 0x0;
    *(uint8_t*)0x14032bf8a = 0x0;
    *(uint8_t*)0x14032bf89 = 0x0;
    *(uint64_t*)0x14032bf88 = v3855;

    // 0x142908fc2: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v4359;

    // 0x142909010: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4563;

    // 0x142909068: cmp r13, rax
    *(bytes<0>*)<sym> = 0x98a5448792cc492e;

    // 0x1429090a4: mov qword ptr [rcx + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xc;
    *(uint8_t*)0x7fff001ff009 = 0xb8;
    *(uint64_t*)0x7fff001ff008 = v4240;

    // 0x1429090ab: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v4741;

    // 0x14290913b: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4910;

    // 0x142909188: mov dword ptr [rcx + r14], r11d
    *(uint8_t*)0x7fff001fed0b = t547;
    *(uint8_t*)0x7fff001fed0a = t548;
    *(uint8_t*)0x7fff001fed09 = t549;
    *(uint8_t*)0x7fff001fed08 = t550;
    *(uint32_t*)0x7fff001fed08 = t551;

    // 0x1429091a6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8b31cfdc486abfc3;

    // 0x1429091fd: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5052;

    // 0x14290923b: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t552;
    *(uint8_t*)0x7fff001fed76 = t553;
    *(uint8_t*)0x7fff001fed75 = t554;
    *(uint8_t*)0x7fff001fed74 = t555;
    *(uint8_t*)0x7fff001fed73 = t556;
    *(uint8_t*)0x7fff001fed72 = t557;
    *(uint8_t*)0x7fff001fed71 = t558;
    *(uint64_t*)0x7fff001fed70 = v5212;

    // 0x14290929f: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t559;
    *(uint8_t*)0x7fff001fedf6 = t560;
    *(uint8_t*)0x7fff001fedf5 = t561;
    *(uint8_t*)0x7fff001fedf4 = t562;
    *(uint8_t*)0x7fff001fedf3 = t563;
    *(uint8_t*)0x7fff001fedf2 = t564;
    *(uint8_t*)0x7fff001fedf1 = t565;
    *(uint64_t*)0x7fff001fedf0 = v5336;

    // 0x14290931b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t566;
    *(uint8_t*)0x7fff001fee1e = t567;
    *(uint8_t*)0x7fff001fee1d = t568;
    *(uint8_t*)0x7fff001fee1c = t569;
    *(uint8_t*)0x7fff001fee1b = t570;
    *(uint8_t*)0x7fff001fee1a = t571;
    *(uint8_t*)0x7fff001fee19 = t572;
    *(uint64_t*)0x7fff001fee18 = v5490;

    // 0x142909340: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v5255;

    // 0x142909388: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t573;
    *(uint8_t*)0x7fff001fedfe = t574;
    *(uint8_t*)0x7fff001fedfd = t575;
    *(uint8_t*)0x7fff001fedfc = t576;
    *(uint8_t*)0x7fff001fedfb = t577;
    *(uint8_t*)0x7fff001fedfa = t578;
    *(uint8_t*)0x7fff001fedf9 = t579;
    *(uint64_t*)0x7fff001fedf8 = v5661;

    // 0x142909398: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5682;

    // 0x142909460: movzx eax, al
    *(bytes<0>*)<sym> = t580;
    *(bytes<0>*)<sym> = t581;

    // 0x142909463: or eax, r15d
    *(bytes<0>*)<sym> = t582;

    // 0x142909466: and eax, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t583;

    // 0x142909469: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t584;
    *(uint8_t*)0x7fff001fedee = t585;
    *(uint8_t*)0x7fff001feded = t586;
    *(uint8_t*)0x7fff001fedec = t587;
    *(uint8_t*)0x7fff001fedeb = t588;
    *(uint8_t*)0x7fff001fedea = t589;
    *(uint8_t*)0x7fff001fede9 = t590;
    *(uint64_t*)0x7fff001fede8 = v5918;

    // 0x1429094a0: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t591;
    *(uint8_t*)0x7fff001fee26 = t592;
    *(uint8_t*)0x7fff001fee25 = t593;
    *(uint8_t*)0x7fff001fee24 = t594;
    *(uint8_t*)0x7fff001fee23 = t595;
    *(uint8_t*)0x7fff001fee22 = t596;
    *(uint8_t*)0x7fff001fee21 = t597;
    *(uint64_t*)0x7fff001fee20 = v6009;

    // 0x1429094ab: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t598;
    *(uint8_t*)0x7fff001fedd6 = t599;
    *(uint8_t*)0x7fff001fedd5 = t600;
    *(uint8_t*)0x7fff001fedd4 = t601;
    *(uint8_t*)0x7fff001fedd3 = t602;
    *(uint8_t*)0x7fff001fedd2 = t603;
    *(uint8_t*)0x7fff001fedd1 = t604;
    *(uint64_t*)0x7fff001fedd0 = v6031;

    // 0x1429094bd: or eax, edx
    *(bytes<0>*)<sym> = t605;

    // 0x1429094bf: lea r8d, [r14 + rdx]
    *(bytes<0>*)<sym> = t605;

    // 0x1429094ce: mov eax, edx
    *(bytes<0>*)<sym> = t605;

    // 0x1429094d0: and eax, esi
    *(bytes<0>*)<sym> = t606;

    // 0x1429094d2: and edi, esi
    *(bytes<0>*)<sym> = t607;

    // 0x1429094db: mov r13d, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1429094de: and r13d, esi
    *(bytes<0>*)<sym> = t609;

    // 0x1429094e8: lea r9d, [r15 + rdx]
    *(bytes<0>*)<sym> = t608;

    // 0x1429094ec: or edx, r15d
    *(bytes<0>*)<sym> = t608;

    // 0x1429094f2: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429094fb: cmp r8d, edi
    *(bytes<0>*)<sym> = t610;

    // 0x142909508: and ecx, esi
    *(bytes<0>*)<sym> = t611;

    // 0x14290950d: sub r9d, r10d
    *(bytes<0>*)<sym> = t612;

    // 0x142909510: and esi, r9d
    *(bytes<0>*)<sym> = t613;

    // 0x142909529: or edi, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x14290952e: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290953a: test r15d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14290954d: cmp esi, ecx
    *(bytes<0>*)<sym> = t615;

    // 0x14290955a: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t616;
    *(uint8_t*)0x7fff001fee46 = t617;
    *(uint8_t*)0x7fff001fee45 = t618;
    *(uint8_t*)0x7fff001fee44 = t619;
    *(uint8_t*)0x7fff001fee43 = t620;
    *(uint8_t*)0x7fff001fee42 = t621;
    *(uint8_t*)0x7fff001fee41 = t622;
    *(uint64_t*)0x7fff001fee40 = v6332;

    // 0x142909562: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t623;
    *(uint8_t*)0x7fff001fee4e = t624;
    *(uint8_t*)0x7fff001fee4d = t625;
    *(uint8_t*)0x7fff001fee4c = t626;
    *(uint8_t*)0x7fff001fee4b = t627;
    *(uint8_t*)0x7fff001fee4a = t628;
    *(uint8_t*)0x7fff001fee49 = t629;
    *(uint64_t*)0x7fff001fee48 = v6345;

    // 0x142909567: mov qword ptr [r12 + 0x18], rbx
    *(uint64_t*)0x7fff001fee58 = v5968;

    // 0x14290956c: mov qword ptr [r12 + 0x10], r11
    *(uint64_t*)0x7fff001fee50 = v5960;

    // 0x142909575: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t630;
    *(uint8_t*)0x7fff001fee76 = t631;
    *(uint8_t*)0x7fff001fee75 = t632;
    *(uint8_t*)0x7fff001fee74 = t633;
    *(uint8_t*)0x7fff001fee73 = t634;
    *(uint8_t*)0x7fff001fee72 = t635;
    *(uint8_t*)0x7fff001fee71 = t636;
    *(uint64_t*)0x7fff001fee70 = v6380;

    // 0x14290957d: add edx, r10d
    *(bytes<0>*)<sym> = t637;

    // 0x142909580: neg edx
    *(bytes<0>*)<sym> = t638;

    // 0x142909584: test edx, 0x7ffffff
    *(bytes<0>*)<sym> = t639;

    // 0x14290958d: and ecx, r10d
    *(bytes<0>*)<sym> = t640;

    // 0x142909590: or ecx, eax
    *(bytes<0>*)<sym> = t641;

    // 0x142909592: add ecx, edi
    *(bytes<0>*)<sym> = t642;

    // 0x142909594: add r14d, r9d
    *(bytes<0>*)<sym> = t614;

    // 0x14290959a: sub r14d, ecx
    *(bytes<0>*)<sym> = t643;

    // 0x1429095c6: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t644;
    *(uint8_t*)0x7fff001fef2e = t645;
    *(uint8_t*)0x7fff001fef2d = t646;
    *(uint8_t*)0x7fff001fef2c = t647;
    *(uint8_t*)0x7fff001fef2b = t648;
    *(uint8_t*)0x7fff001fef2a = t649;
    *(uint8_t*)0x7fff001fef29 = t650;
    *(uint64_t*)0x7fff001fef28 = v6519;

    // 0x142909623: mov qword ptr [r12 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v6606;

    // 0x142909632: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t651;
    *(uint8_t*)0x7fff001fef3e = t652;
    *(uint8_t*)0x7fff001fef3d = t653;
    *(uint8_t*)0x7fff001fef3c = t654;
    *(uint8_t*)0x7fff001fef3b = t655;
    *(uint8_t*)0x7fff001fef3a = t656;
    *(uint8_t*)0x7fff001fef39 = t657;
    *(uint64_t*)0x7fff001fef38 = v6625;

    // 0x142909648: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t658;
    *(uint8_t*)0x7fff001fef9e = t659;
    *(uint8_t*)0x7fff001fef9d = t660;
    *(uint8_t*)0x7fff001fef9c = t661;
    *(uint8_t*)0x7fff001fef9b = t662;
    *(uint8_t*)0x7fff001fef9a = t663;
    *(uint8_t*)0x7fff001fef99 = t664;
    *(uint64_t*)0x7fff001fef98 = v6652;

    // 0x142909723: mov qword ptr [r12 + 0x168], rbx
    *(uint64_t*)0x7fff001fefa8 = v6890;

    // 0x14290972b: mov qword ptr [r12 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v6882;

    // 0x142909817: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v6936;

    // 0x14290981f: mov qword ptr [r12 + 0x180], rsi
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v7159;

    // 0x142909827: mov qword ptr [r12 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v7151;

    // 0x1429098ca: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t672;
    *(uint8_t*)0x7fff001fefde = t673;
    *(uint8_t*)0x7fff001fefdd = t674;
    *(uint8_t*)0x7fff001fefdc = t675;
    *(uint8_t*)0x7fff001fefdb = t676;
    *(uint8_t*)0x7fff001fefda = t677;
    *(uint8_t*)0x7fff001fefd9 = t678;
    *(uint64_t*)0x7fff001fefd8 = v7356;

    // 0x1429098f3: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7393;

    // 0x14048a4c9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0xa4;
    *(uint64_t*)0x7fff001feff8 = 0x14048a4cd;

    // 0x1400cb878: push rsi
    *(uint8_t*)0x7fff001feff7 = t679;
    *(uint8_t*)0x7fff001feff6 = t680;
    *(uint8_t*)0x7fff001feff5 = t681;
    *(uint8_t*)0x7fff001feff4 = t682;
    *(uint8_t*)0x7fff001feff3 = t683;
    *(uint8_t*)0x7fff001feff2 = t684;
    *(uint8_t*)0x7fff001feff1 = t685;
    *(uint64_t*)0x7fff001feff0 = v7660;

    // 0x1400cb879: push rdi
    *(uint8_t*)0x7fff001fefef = t686;
    *(uint8_t*)0x7fff001fefee = t687;
    *(uint8_t*)0x7fff001fefed = t688;
    *(uint8_t*)0x7fff001fefec = t689;
    *(uint8_t*)0x7fff001fefeb = t690;
    *(uint8_t*)0x7fff001fefea = t691;
    *(uint8_t*)0x7fff001fefe9 = t692;
    *(uint64_t*)0x7fff001fefe8 = v7692;

    // 0x1400cb87a: push rbx
    *(uint8_t*)0x7fff001fefe7 = t693;
    *(uint8_t*)0x7fff001fefe6 = t694;
    *(uint8_t*)0x7fff001fefe5 = t695;
    *(uint8_t*)0x7fff001fefe4 = t696;
    *(uint8_t*)0x7fff001fefe3 = t697;
    *(uint8_t*)0x7fff001fefe2 = t698;
    *(uint8_t*)0x7fff001fefe1 = t699;
    *(uint64_t*)0x7fff001fefe0 = v7690;

    // 0x1400cb8c6: cmp dword ptr [rax + rdi], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cb8ef: test rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cb916: imul r8d, ebx, 0x56306e04
    *(bytes<0>*)<sym> = t700;

    // 0x1400cb91d: xor r8d, 0x6df3b34b
    *(bytes<0>*)<sym> = t701;

    // 0x1400cb93e: call r9
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0xc;
    *(uint8_t*)0x7fff001fefb9 = 0xb9;
    *(uint64_t*)0x7fff001fefb8 = 0x1400cb941;

    // 0x14042044d: call 0x14038d2b0
    *(uint64_t*)0x7fff001fedf0 = 0x140420452;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fedf8 = v7916;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee27 = t702;
    *(uint8_t*)0x7fff001fee26 = t703;
    *(uint8_t*)0x7fff001fee25 = t704;
    *(uint8_t*)0x7fff001fee24 = t705;
    *(uint8_t*)0x7fff001fee23 = t706;
    *(uint8_t*)0x7fff001fee22 = t707;
    *(uint8_t*)0x7fff001fee21 = t708;
    *(uint64_t*)0x7fff001fee20 = v7893;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee28 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee38 = v7650;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee47 = t709;
    *(uint8_t*)0x7fff001fee46 = t710;
    *(uint8_t*)0x7fff001fee45 = t711;
    *(uint8_t*)0x7fff001fee44 = t712;
    *(uint8_t*)0x7fff001fee43 = t713;
    *(uint8_t*)0x7fff001fee42 = t714;
    *(uint8_t*)0x7fff001fee41 = t715;
    *(uint64_t*)0x7fff001fee40 = v7652;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001fee7f = t716;
    *(uint8_t*)0x7fff001fee7e = t717;
    *(uint8_t*)0x7fff001fee7d = t718;
    *(uint8_t*)0x7fff001fee7c = t719;
    *(uint8_t*)0x7fff001fee7b = t720;
    *(uint8_t*)0x7fff001fee7a = t721;
    *(uint8_t*)0x7fff001fee79 = t722;
    *(uint64_t*)0x7fff001fee78 = v7762;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fedef = t723;
    *(uint8_t*)0x7fff001fedee = t724;
    *(uint8_t*)0x7fff001feded = t725;
    *(uint8_t*)0x7fff001fedec = t726;
    *(uint8_t*)0x7fff001fedeb = t727;
    *(uint8_t*)0x7fff001fedea = t728;
    *(uint8_t*)0x7fff001fede9 = t729;
    *(uint64_t*)0x7fff001fede8 = v7902;

    // 0x14038d2ee: pushfq
    *(uint8_t*)0x7fff001fede7 = t730;
    *(uint8_t*)0x7fff001fede6 = t731;
    *(uint8_t*)0x7fff001fede5 = t732;
    *(uint8_t*)0x7fff001fede4 = t733;
    *(uint8_t*)0x7fff001fede3 = t734;
    *(uint8_t*)0x7fff001fede2 = t735;
    *(uint8_t*)0x7fff001fede1 = t736;
    *(uint64_t*)0x7fff001fede0 = t214;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint8_t*)0x7fff001fee87 = t737;
    *(uint8_t*)0x7fff001fee86 = t738;
    *(uint8_t*)0x7fff001fee85 = t739;
    *(uint8_t*)0x7fff001fee84 = t740;
    *(uint8_t*)0x7fff001fee83 = t741;
    *(uint8_t*)0x7fff001fee82 = t742;
    *(uint8_t*)0x7fff001fee81 = t736;
    *(uint64_t*)0x7fff001fee80 = v8144;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fedef = t743;
    *(uint8_t*)0x7fff001fedee = t744;
    *(uint8_t*)0x7fff001feded = t745;
    *(uint8_t*)0x7fff001fedec = t746;
    *(uint8_t*)0x7fff001fedeb = t747;
    *(uint8_t*)0x7fff001fedea = t748;
    *(uint8_t*)0x7fff001fede9 = t749;
    *(uint64_t*)0x7fff001fede8 = v8158;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001fee98 = v8192;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fede8 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fede7 = t750;
    *(uint8_t*)0x7fff001fede6 = t751;
    *(uint8_t*)0x7fff001fede5 = t752;
    *(uint8_t*)0x7fff001fede4 = t753;
    *(uint8_t*)0x7fff001fede3 = t754;
    *(uint8_t*)0x7fff001fede2 = t755;
    *(uint8_t*)0x7fff001fede1 = t756;
    *(uint64_t*)0x7fff001fede0 = v8205;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001feddf = t757;
    *(uint8_t*)0x7fff001fedde = t758;
    *(uint8_t*)0x7fff001feddd = t759;
    *(uint8_t*)0x7fff001feddc = t760;
    *(uint8_t*)0x7fff001feddb = t761;
    *(uint8_t*)0x7fff001fedda = t762;
    *(uint8_t*)0x7fff001fedd9 = t763;
    *(uint64_t*)0x7fff001fedd8 = v7810;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feeb0 = v8267;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001feedf = t764;
    *(uint8_t*)0x7fff001feede = t765;
    *(uint8_t*)0x7fff001feedd = t766;
    *(uint8_t*)0x7fff001feedc = t767;
    *(uint8_t*)0x7fff001feedb = t768;
    *(uint8_t*)0x7fff001feeda = t769;
    *(uint8_t*)0x7fff001feed9 = t770;
    *(uint64_t*)0x7fff001feed8 = v7908;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001feee7 = t771;
    *(uint8_t*)0x7fff001feee6 = t772;
    *(uint8_t*)0x7fff001feee5 = t773;
    *(uint8_t*)0x7fff001feee4 = t774;
    *(uint8_t*)0x7fff001feee3 = t775;
    *(uint8_t*)0x7fff001feee2 = t776;
    *(uint8_t*)0x7fff001feee1 = t777;
    *(uint64_t*)0x7fff001feee0 = v8283;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001feeef = t778;
    *(uint8_t*)0x7fff001feeee = t779;
    *(uint8_t*)0x7fff001feeed = t780;
    *(uint8_t*)0x7fff001feeec = t781;
    *(uint8_t*)0x7fff001feeeb = t782;
    *(uint8_t*)0x7fff001feeea = t783;
    *(uint8_t*)0x7fff001feee9 = t784;
    *(uint64_t*)0x7fff001feee8 = v7674;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001feef7 = t785;
    *(uint8_t*)0x7fff001feef6 = t786;
    *(uint8_t*)0x7fff001feef5 = t787;
    *(uint8_t*)0x7fff001feef4 = t788;
    *(uint8_t*)0x7fff001feef3 = t789;
    *(uint8_t*)0x7fff001feef2 = t790;
    *(uint8_t*)0x7fff001feef1 = t791;
    *(uint64_t*)0x7fff001feef0 = v7676;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001feef8 = v7678;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001fef00 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef17 = t792;
    *(uint8_t*)0x7fff001fef16 = t793;
    *(uint8_t*)0x7fff001fef15 = t794;
    *(uint8_t*)0x7fff001fef14 = t795;
    *(uint8_t*)0x7fff001fef13 = t796;
    *(uint8_t*)0x7fff001fef12 = t797;
    *(uint8_t*)0x7fff001fef11 = t798;
    *(uint64_t*)0x7fff001fef10 = v7682;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7684;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef47 = t799;
    *(uint8_t*)0x7fff001fef46 = t800;
    *(uint8_t*)0x7fff001fef45 = t801;
    *(uint8_t*)0x7fff001fef44 = t802;
    *(uint8_t*)0x7fff001fef43 = t803;
    *(uint8_t*)0x7fff001fef42 = t804;
    *(uint8_t*)0x7fff001fef41 = t805;
    *(uint64_t*)0x7fff001fef40 = v8280;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef4f = t806;
    *(uint8_t*)0x7fff001fef4e = t807;
    *(uint8_t*)0x7fff001fef4d = t808;
    *(uint8_t*)0x7fff001fef4c = t809;
    *(uint8_t*)0x7fff001fef4b = t810;
    *(uint8_t*)0x7fff001fef4a = t811;
    *(uint8_t*)0x7fff001fef49 = t812;
    *(uint64_t*)0x7fff001fef48 = v7823;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fef67 = t813;
    *(uint8_t*)0x7fff001fef66 = t814;
    *(uint8_t*)0x7fff001fef65 = t815;
    *(uint8_t*)0x7fff001fef64 = t816;
    *(uint8_t*)0x7fff001fef63 = t817;
    *(uint8_t*)0x7fff001fef62 = t818;
    *(uint8_t*)0x7fff001fef61 = t819;
    *(uint64_t*)0x7fff001fef60 = v7880;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14189ddcd: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fef90 = v8583;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v8605;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint128_t*)0x7fff001fed30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint128_t*)0x7fff001fed40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t820;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed5f = v8000;
    *(uint8_t*)0x7fff001fed5e = v8001;
    *(uint8_t*)0x7fff001fed5d = v8002;
    *(uint8_t*)0x7fff001fed5c = v8003;
    *(uint8_t*)0x7fff001fed5b = v8004;
    *(uint8_t*)0x7fff001fed5a = v8005;
    *(uint8_t*)0x7fff001fed59 = v8006;
    *(uint8_t*)0x7fff001fed57 = v7981;
    *(uint8_t*)0x7fff001fed56 = v7982;
    *(uint8_t*)0x7fff001fed55 = v7983;
    *(uint8_t*)0x7fff001fed54 = v7984;
    *(uint8_t*)0x7fff001fed53 = v7985;
    *(uint8_t*)0x7fff001fed52 = v7986;
    *(uint8_t*)0x7fff001fed51 = v7987;
    *(uint128_t*)0x7fff001fed50 = v8714;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint128_t*)0x7fff001fed60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t821;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v8041;
    *(uint8_t*)0x7fff001fed7e = v8042;
    *(uint8_t*)0x7fff001fed7d = v8043;
    *(uint8_t*)0x7fff001fed7c = v8044;
    *(uint8_t*)0x7fff001fed7b = v8045;
    *(uint8_t*)0x7fff001fed7a = v8046;
    *(uint8_t*)0x7fff001fed79 = v8047;
    *(uint8_t*)0x7fff001fed77 = v8030;
    *(uint8_t*)0x7fff001fed76 = v8031;
    *(uint8_t*)0x7fff001fed75 = v8032;
    *(uint8_t*)0x7fff001fed74 = v8033;
    *(uint8_t*)0x7fff001fed73 = v8034;
    *(uint8_t*)0x7fff001fed72 = v8035;
    *(uint8_t*)0x7fff001fed71 = v8036;
    *(uint128_t*)0x7fff001fed70 = v8791;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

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
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint128_t*)0x7fff001fed90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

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
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t822;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v8148;
    *(uint8_t*)0x7fff001fedbe = v8149;
    *(uint8_t*)0x7fff001fedbd = v8150;
    *(uint8_t*)0x7fff001fedbc = v8151;
    *(uint8_t*)0x7fff001fedbb = v8152;
    *(uint8_t*)0x7fff001fedba = v8153;
    *(uint8_t*)0x7fff001fedb9 = v8154;
    *(uint8_t*)0x7fff001fedb7 = v8109;
    *(uint8_t*)0x7fff001fedb6 = v8110;
    *(uint8_t*)0x7fff001fedb5 = v8111;
    *(uint8_t*)0x7fff001fedb4 = v8112;
    *(uint8_t*)0x7fff001fedb3 = v8113;
    *(uint8_t*)0x7fff001fedb2 = v8114;
    *(uint8_t*)0x7fff001fedb1 = v8115;
    *(uint128_t*)0x7fff001fedb0 = v8944;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x7fff001fefb8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint128_t*)0x7fff001fedf0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t823;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v8338;
    *(uint8_t*)0x7fff001fee1e = v8339;
    *(uint8_t*)0x7fff001fee1d = v8340;
    *(uint8_t*)0x7fff001fee1c = v8341;
    *(uint8_t*)0x7fff001fee1b = v8342;
    *(uint8_t*)0x7fff001fee1a = v8343;
    *(uint8_t*)0x7fff001fee19 = v8344;
    *(uint8_t*)0x7fff001fee17 = v8327;
    *(uint8_t*)0x7fff001fee16 = v8328;
    *(uint8_t*)0x7fff001fee15 = v8329;
    *(uint8_t*)0x7fff001fee14 = v8330;
    *(uint8_t*)0x7fff001fee13 = v8331;
    *(uint8_t*)0x7fff001fee12 = v8332;
    *(uint8_t*)0x7fff001fee11 = v8333;
    *(uint128_t*)0x7fff001fee10 = v9173;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t824;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v8360;
    *(uint8_t*)0x7fff001fee2e = v8361;
    *(uint8_t*)0x7fff001fee2d = v8362;
    *(uint8_t*)0x7fff001fee2c = v8363;
    *(uint8_t*)0x7fff001fee2b = v8364;
    *(uint8_t*)0x7fff001fee2a = v8365;
    *(uint8_t*)0x7fff001fee29 = v8366;
    *(uint8_t*)0x7fff001fee27 = v8349;
    *(uint8_t*)0x7fff001fee26 = v8350;
    *(uint8_t*)0x7fff001fee25 = v8351;
    *(uint8_t*)0x7fff001fee24 = v8352;
    *(uint8_t*)0x7fff001fee23 = v8353;
    *(uint8_t*)0x7fff001fee22 = v8354;
    *(uint8_t*)0x7fff001fee21 = v8355;
    *(uint128_t*)0x7fff001fee20 = v9212;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t825;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v8401;
    *(uint8_t*)0x7fff001fee4e = v8402;
    *(uint8_t*)0x7fff001fee4d = v8403;
    *(uint8_t*)0x7fff001fee4c = v8404;
    *(uint8_t*)0x7fff001fee4b = v8405;
    *(uint8_t*)0x7fff001fee4a = v8406;
    *(uint8_t*)0x7fff001fee49 = v8407;
    *(uint8_t*)0x7fff001fee47 = v8382;
    *(uint8_t*)0x7fff001fee46 = v8383;
    *(uint8_t*)0x7fff001fee45 = v8384;
    *(uint8_t*)0x7fff001fee44 = v8385;
    *(uint8_t*)0x7fff001fee43 = v8386;
    *(uint8_t*)0x7fff001fee42 = v8387;
    *(uint8_t*)0x7fff001fee41 = v8388;
    *(uint128_t*)0x7fff001fee40 = v9289;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t826;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = v8461;
    *(uint8_t*)0x7fff001fee7e = v8462;
    *(uint8_t*)0x7fff001fee7d = v8463;
    *(uint8_t*)0x7fff001fee7c = v8464;
    *(uint8_t*)0x7fff001fee7b = v8465;
    *(uint8_t*)0x7fff001fee7a = v8466;
    *(uint8_t*)0x7fff001fee79 = v8467;
    *(uint8_t*)0x7fff001fee77 = v8442;
    *(uint8_t*)0x7fff001fee76 = v8443;
    *(uint8_t*)0x7fff001fee75 = v8444;
    *(uint8_t*)0x7fff001fee74 = v8445;
    *(uint8_t*)0x7fff001fee73 = v8446;
    *(uint8_t*)0x7fff001fee72 = v8447;
    *(uint8_t*)0x7fff001fee71 = v8448;
    *(uint128_t*)0x7fff001fee70 = v9404;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t827;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v8491;
    *(uint8_t*)0x7fff001fee8e = v8492;
    *(uint8_t*)0x7fff001fee8d = v8493;
    *(uint8_t*)0x7fff001fee8c = v8494;
    *(uint8_t*)0x7fff001fee8b = v8495;
    *(uint8_t*)0x7fff001fee8a = v8496;
    *(uint8_t*)0x7fff001fee89 = v8497;
    *(uint8_t*)0x7fff001fee87 = v8472;
    *(uint8_t*)0x7fff001fee86 = v8473;
    *(uint8_t*)0x7fff001fee85 = v8474;
    *(uint8_t*)0x7fff001fee84 = v8475;
    *(uint8_t*)0x7fff001fee83 = v8476;
    *(uint8_t*)0x7fff001fee82 = v8477;
    *(uint8_t*)0x7fff001fee81 = v8478;
    *(uint128_t*)0x7fff001fee80 = v9443;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t828;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v8502;
    *(uint8_t*)0x7fff001fee9e = v8503;
    *(uint8_t*)0x7fff001fee9d = v8504;
    *(uint8_t*)0x7fff001fee9c = v8505;
    *(uint8_t*)0x7fff001fee9b = v8506;
    *(uint8_t*)0x7fff001fee9a = v8507;
    *(uint8_t*)0x7fff001fee99 = v8508;
    *(uint8_t*)0x7fff001fee97 = v8483;
    *(uint8_t*)0x7fff001fee96 = v8484;
    *(uint8_t*)0x7fff001fee95 = v8485;
    *(uint8_t*)0x7fff001fee94 = v8486;
    *(uint8_t*)0x7fff001fee93 = v8487;
    *(uint8_t*)0x7fff001fee92 = v8488;
    *(uint8_t*)0x7fff001fee91 = v8489;
    *(uint128_t*)0x7fff001fee90 = v9482;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d0f8aa: mov qword ptr [rcx - 8], r14
    *(uint8_t*)0x7fff001fefb7 = t829;
    *(uint8_t*)0x7fff001fefb6 = t830;
    *(uint8_t*)0x7fff001fefb5 = t831;
    *(uint8_t*)0x7fff001fefb4 = t832;
    *(uint8_t*)0x7fff001fefb3 = t833;
    *(uint8_t*)0x7fff001fefb2 = t834;
    *(uint8_t*)0x7fff001fefb1 = t835;
    *(uint64_t*)0x7fff001fefb0 = v9634;

    // 0x141d0f8ae: mov qword ptr [rcx - 0x10], rbx
    *(uint8_t*)0x7fff001fefaf = t836;
    *(uint8_t*)0x7fff001fefae = t837;
    *(uint8_t*)0x7fff001fefad = t838;
    *(uint8_t*)0x7fff001fefac = t839;
    *(uint8_t*)0x7fff001fefab = t840;
    *(uint8_t*)0x7fff001fefaa = t841;
    *(uint8_t*)0x7fff001fefa9 = t842;
    *(uint64_t*)0x7fff001fefa8 = v9632;

    // 0x141d0f8b2: mov qword ptr [rcx - 0x18], r9
    *(uint8_t*)0x7fff001fefa7 = t843;
    *(uint8_t*)0x7fff001fefa6 = t844;
    *(uint8_t*)0x7fff001fefa5 = t845;
    *(uint8_t*)0x7fff001fefa4 = t846;
    *(uint8_t*)0x7fff001fefa3 = t847;
    *(uint8_t*)0x7fff001fefa2 = t848;
    *(uint8_t*)0x7fff001fefa1 = t849;
    *(uint64_t*)0x7fff001fefa0 = v9622;

    // 0x141d0f8b6: mov qword ptr [rcx - 0x20], r11
    *(uint8_t*)0x7fff001fef9f = t850;
    *(uint8_t*)0x7fff001fef9e = t851;
    *(uint8_t*)0x7fff001fef9d = t852;
    *(uint8_t*)0x7fff001fef9c = t853;
    *(uint8_t*)0x7fff001fef9b = t854;
    *(uint8_t*)0x7fff001fef9a = t855;
    *(uint8_t*)0x7fff001fef99 = t856;
    *(uint64_t*)0x7fff001fef98 = v9630;

    // 0x141d0f8ba: mov qword ptr [rcx - 0x28], r8
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x60;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x4;
    *(uint64_t*)0x7fff001fef90 = v9620;

    // 0x141d0f8be: mov qword ptr [rcx - 0x30], r10
    *(uint8_t*)0x7fff001fef8f = t857;
    *(uint8_t*)0x7fff001fef8e = t858;
    *(uint8_t*)0x7fff001fef8d = t859;
    *(uint8_t*)0x7fff001fef8c = t860;
    *(uint8_t*)0x7fff001fef8b = t861;
    *(uint8_t*)0x7fff001fef8a = t862;
    *(uint8_t*)0x7fff001fef89 = t863;
    *(uint64_t*)0x7fff001fef88 = v9624;

    // 0x141d0f8c2: mov qword ptr [rcx - 0x38], r13
    *(uint8_t*)0x7fff001fef87 = t864;
    *(uint8_t*)0x7fff001fef86 = t865;
    *(uint8_t*)0x7fff001fef85 = t866;
    *(uint8_t*)0x7fff001fef84 = t867;
    *(uint8_t*)0x7fff001fef83 = t868;
    *(uint8_t*)0x7fff001fef82 = t869;
    *(uint8_t*)0x7fff001fef81 = t870;
    *(uint64_t*)0x7fff001fef80 = v9638;

    // 0x141d0f8c6: mov qword ptr [rcx - 0x40], r15
    *(uint8_t*)0x7fff001fef7f = t871;
    *(uint8_t*)0x7fff001fef7e = t872;
    *(uint8_t*)0x7fff001fef7d = t873;
    *(uint8_t*)0x7fff001fef7c = t874;
    *(uint8_t*)0x7fff001fef7b = t875;
    *(uint8_t*)0x7fff001fef7a = t876;
    *(uint8_t*)0x7fff001fef79 = t877;
    *(uint64_t*)0x7fff001fef78 = v9636;

    // 0x141d0f8ca: mov qword ptr [rcx - 0x68], rsi
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = v9616;

    // 0x141d0f8ce: mov dword ptr [rcx - 0x60], edi
    *(uint8_t*)0x7fff001fef5b = t706;
    *(uint8_t*)0x7fff001fef5a = t707;
    *(uint8_t*)0x7fff001fef59 = t708;
    *(uint8_t*)0x7fff001fef58 = t878;
    *(uint32_t*)0x7fff001fef58 = v7892;

    // 0x141d0f8d5: mov qword ptr [rcx - 0x70], 0xeacde35
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0xe;
    *(uint8_t*)0x7fff001fef4a = 0xac;
    *(uint8_t*)0x7fff001fef49 = 0xde;
    *(uint64_t*)0x7fff001fef48 = 0xeacde35;

    // 0x141d0f8dd: mov qword ptr [rax + 0x373f55], rsi
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v9748;

    // 0x141d0f8e4: mov dword ptr [rcx - 0x4c], 0x1000
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x10;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint32_t*)0x7fff001fef6c = 0x1000;

    // 0x141d0f8ef: mov qword ptr [r12 + 0x40], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xef;
    *(uint64_t*)0x7fff001fed70 = v9779;

    // 0x141d0f901: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fed7f = t879;
    *(uint8_t*)0x7fff001fed7e = t880;
    *(uint8_t*)0x7fff001fed7d = t881;
    *(uint8_t*)0x7fff001fed7c = t882;
    *(uint8_t*)0x7fff001fed7b = t883;
    *(uint8_t*)0x7fff001fed7a = t884;
    *(uint8_t*)0x7fff001fed79 = t885;
    *(uint64_t*)0x7fff001fed78 = v9794;

    // 0x141d0f906: mov qword ptr [r12 + 0x80], 0
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = 0x0;

    // 0x141d0f919: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v9823;

    // 0x141d0f921: mov qword ptr [r12 + 0xe8], 0x1000
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x10;
    *(uint64_t*)0x7fff001fee18 = 0x1000;

    // 0x141d0f946: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fee2f = t886;
    *(uint8_t*)0x7fff001fee2e = t887;
    *(uint8_t*)0x7fff001fee2d = t888;
    *(uint8_t*)0x7fff001fee2c = t889;
    *(uint8_t*)0x7fff001fee2b = t890;
    *(uint8_t*)0x7fff001fee2a = t891;
    *(uint8_t*)0x7fff001fee29 = t892;
    *(uint64_t*)0x7fff001fee28 = v9860;

    // 0x141d0f952: mov qword ptr [r12 + 0x118], rcx
    *(uint64_t*)0x7fff001fee48 = v9878;

    // 0x141d0f967: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001fee7f = t893;
    *(uint8_t*)0x7fff001fee7e = t894;
    *(uint8_t*)0x7fff001fee7d = t895;
    *(uint8_t*)0x7fff001fee7c = t896;
    *(uint8_t*)0x7fff001fee7b = t897;
    *(uint8_t*)0x7fff001fee7a = t898;
    *(uint8_t*)0x7fff001fee79 = t899;
    *(uint64_t*)0x7fff001fee78 = v9899;

    // 0x14130e989: mov qword ptr [rax + 8], rdi
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x1b;
    *(uint8_t*)0x7fff001feef9 = 0x8;
    *(uint64_t*)0x7fff001feef8 = v9935;

    // 0x14130e98d: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fed37 = t900;
    *(uint8_t*)0x7fff001fed36 = t901;
    *(uint8_t*)0x7fff001fed35 = t902;
    *(uint8_t*)0x7fff001fed34 = t903;
    *(uint8_t*)0x7fff001fed33 = t904;
    *(uint8_t*)0x7fff001fed32 = t905;
    *(uint8_t*)0x7fff001fed31 = t906;
    *(uint64_t*)0x7fff001fed30 = v9933;

    // 0x14130e991: mov qword ptr [r12 + 0x168], rdx
    *(uint64_t*)0x7fff001fee98 = v9931;

    // 0x14045d394: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x45;
    *(uint8_t*)0x7fff001fed29 = 0xd3;
    *(uint64_t*)0x7fff001fed28 = 0x14045d399;

    // 0x14045d3a1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x1;
    *(uint8_t*)0x7fff001feeeb = 0x40;
    *(uint8_t*)0x7fff001feeea = 0x45;
    *(uint8_t*)0x7fff001feee9 = 0xd3;
    *(uint64_t*)0x7fff001feee8 = 0x14045d3a5;

    // 0x1401b087e: push rsi
    *(uint64_t*)0x7fff001feee0 = v10013;

    // 0x1401b087f: push rdi
    *(uint8_t*)0x7fff001feedf = t907;
    *(uint8_t*)0x7fff001feede = t908;
    *(uint8_t*)0x7fff001feedd = t909;
    *(uint8_t*)0x7fff001feedc = t910;
    *(uint8_t*)0x7fff001feedb = t911;
    *(uint8_t*)0x7fff001feeda = t912;
    *(uint8_t*)0x7fff001feed9 = t913;
    *(uint64_t*)0x7fff001feed8 = v10045;

    // 0x1401b0880: push rbx
    *(uint8_t*)0x7fff001feed7 = t914;
    *(uint8_t*)0x7fff001feed6 = t915;
    *(uint8_t*)0x7fff001feed5 = t916;
    *(uint8_t*)0x7fff001feed4 = t917;
    *(uint8_t*)0x7fff001feed3 = t918;
    *(uint8_t*)0x7fff001feed2 = t919;
    *(uint8_t*)0x7fff001feed1 = t920;
    *(uint64_t*)0x7fff001feed0 = v10043;

    // 0x1401b090a: call r9
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x1;
    *(uint8_t*)0x7fff001feeab = 0x40;
    *(uint8_t*)0x7fff001feeaa = 0x1b;
    *(uint8_t*)0x7fff001feea9 = 0x9;
    *(uint64_t*)0x7fff001feea8 = 0x1401b090d;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001feea7 = t921;
    *(uint8_t*)0x7fff001feea6 = t922;
    *(uint8_t*)0x7fff001feea5 = t923;
    *(uint8_t*)0x7fff001feea4 = t924;
    *(uint8_t*)0x7fff001feea3 = t925;
    *(uint8_t*)0x7fff001feea2 = t926;
    *(uint8_t*)0x7fff001feea1 = t927;
    *(uint64_t*)0x7fff001feea0 = v10029;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fee9f = t928;
    *(uint8_t*)0x7fff001fee9e = t929;
    *(uint8_t*)0x7fff001fee9d = t930;
    *(uint8_t*)0x7fff001fee9c = t931;
    *(uint8_t*)0x7fff001fee9b = t932;
    *(uint8_t*)0x7fff001fee9a = t933;
    *(uint8_t*)0x7fff001fee99 = t934;
    *(uint64_t*)0x7fff001fee98 = v10005;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x10;
    *(uint64_t*)0x7fff001fee90 = v10115;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fee8f = t935;
    *(uint8_t*)0x7fff001fee8e = t936;
    *(uint8_t*)0x7fff001fee8d = t937;
    *(uint8_t*)0x7fff001fee8c = t938;
    *(uint8_t*)0x7fff001fee8b = t939;
    *(uint8_t*)0x7fff001fee8a = t940;
    *(uint8_t*)0x7fff001fee89 = t941;
    *(uint64_t*)0x7fff001fee88 = v10117;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fee87 = t942;
    *(uint8_t*)0x7fff001fee86 = t943;
    *(uint8_t*)0x7fff001fee85 = t944;
    *(uint8_t*)0x7fff001fee84 = t945;
    *(uint8_t*)0x7fff001fee83 = t946;
    *(uint8_t*)0x7fff001fee82 = t947;
    *(uint8_t*)0x7fff001fee81 = t948;
    *(uint64_t*)0x7fff001fee80 = v10163;

    // 0x1400cce44: call rax
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0xc;
    *(uint8_t*)0x7fff001fee59 = 0xce;
    *(uint64_t*)0x7fff001fee58 = 0x1400cce46;

    // 0x1400ccbff: push r15
    *(uint8_t*)0x7fff001fee57 = t949;
    *(uint8_t*)0x7fff001fee56 = t950;
    *(uint8_t*)0x7fff001fee55 = t951;
    *(uint8_t*)0x7fff001fee54 = t952;
    *(uint8_t*)0x7fff001fee53 = t953;
    *(uint8_t*)0x7fff001fee52 = t954;
    *(uint8_t*)0x7fff001fee51 = t955;
    *(uint64_t*)0x7fff001fee50 = v10387;

    // 0x1400ccc01: push r14
    *(uint8_t*)0x7fff001fee4f = t928;
    *(uint8_t*)0x7fff001fee4e = t929;
    *(uint8_t*)0x7fff001fee4d = t930;
    *(uint8_t*)0x7fff001fee4c = t931;
    *(uint8_t*)0x7fff001fee4b = t932;
    *(uint8_t*)0x7fff001fee4a = t933;
    *(uint8_t*)0x7fff001fee49 = t934;
    *(uint64_t*)0x7fff001fee48 = v10005;

    // 0x1400ccc03: push r12
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint64_t*)0x7fff001fee40 = v10003;

    // 0x1400ccc05: push rsi
    *(uint64_t*)0x7fff001fee38 = v10312;

    // 0x1400ccc06: push rdi
    *(uint8_t*)0x7fff001fee37 = t956;
    *(uint8_t*)0x7fff001fee36 = t957;
    *(uint8_t*)0x7fff001fee35 = t958;
    *(uint8_t*)0x7fff001fee34 = t959;
    *(uint8_t*)0x7fff001fee33 = t960;
    *(uint8_t*)0x7fff001fee32 = t961;
    *(uint8_t*)0x7fff001fee31 = t962;
    *(uint64_t*)0x7fff001fee30 = v10351;

    // 0x1400ccc07: push rbx
    *(uint8_t*)0x7fff001fee2f = t963;
    *(uint8_t*)0x7fff001fee2e = t964;
    *(uint8_t*)0x7fff001fee2d = t965;
    *(uint8_t*)0x7fff001fee2c = t966;
    *(uint8_t*)0x7fff001fee2b = t967;
    *(uint8_t*)0x7fff001fee2a = t968;
    *(uint8_t*)0x7fff001fee29 = t969;
    *(uint64_t*)0x7fff001fee28 = v10424;

    // 0x1400ccc08: push rax
    *(uint8_t*)0x7fff001fee27 = t970;
    *(uint8_t*)0x7fff001fee26 = t971;
    *(uint8_t*)0x7fff001fee25 = t972;
    *(uint8_t*)0x7fff001fee24 = t973;
    *(uint8_t*)0x7fff001fee23 = t974;
    *(uint8_t*)0x7fff001fee22 = t975;
    *(uint8_t*)0x7fff001fee21 = t976;
    *(uint64_t*)0x7fff001fee20 = v10433;

    // 0x1400ccc90: test rax, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1400cccbb: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fee20 = v10640;

    // 0x1400ccce6: mov ecx, r9d
    *(bytes<0>*)<sym> = t977;

    // 0x1400cccf6: mov ecx, r8d
    *(bytes<0>*)<sym> = t978;

    // 0x1400ccd18: mov ecx, r9d
    *(bytes<0>*)<sym> = t977;

    // 0x1400ccd21: mov ecx, r8d
    *(bytes<0>*)<sym> = t978;

    // 0x1400ccd27: mov ecx, eax
    *(bytes<0>*)<sym> = t979;

    // 0x1400ccd36: mov qword ptr [rbx], rdi
    *(uint8_t*)0x7fff001fee27 = t980;
    *(uint8_t*)0x7fff001fee26 = t981;
    *(uint8_t*)0x7fff001fee25 = t982;
    *(uint8_t*)0x7fff001fee24 = t983;
    *(uint8_t*)0x7fff001fee23 = t984;
    *(uint8_t*)0x7fff001fee22 = t985;
    *(uint8_t*)0x7fff001fee21 = t986;
    *(uint64_t*)0x7fff001fee20 = v10819;

    // 0x1400ccd42: lock cmpxchg qword ptr [rcx + r11], rdi
    *(bytes<0>*)<sym> = v10839;
    *(bytes<0>*)<sym> = v10819;
    *(bytes<0>*)<sym> = v10839;
    *(bytes<0>*)<sym> = v10839;
    *(bytes<0>*)<sym> = v10839;
    *(uint8_t*)0x14032bd9f = t980;
    *(uint8_t*)0x14032bd9e = t981;
    *(uint8_t*)0x14032bd9d = t982;
    *(uint8_t*)0x14032bd9c = t983;
    *(uint8_t*)0x14032bd9b = t984;
    *(uint8_t*)0x14032bd9a = t985;
    *(uint8_t*)0x14032bd99 = t986;
    *(uint64_t*)0x14032bd98 = v10819;

    // 0x1400ccd6d: lock xadd qword ptr [rcx + r11], rdx
    *(uint8_t*)0x14032bd9f = t987;
    *(uint8_t*)0x14032bd9e = t988;
    *(uint8_t*)0x14032bd9d = t989;
    *(uint8_t*)0x14032bd9c = t990;
    *(uint8_t*)0x14032bd9b = t991;
    *(uint8_t*)0x14032bd9a = t992;
    *(uint8_t*)0x14032bd99 = t993;
    *(uint64_t*)0x14032bd98 = t994;

    // 0x1400ccd86: mov ecx, r9d
    *(bytes<0>*)<sym> = t977;

    // 0x1400ccd8f: mov ecx, r8d
    *(bytes<0>*)<sym> = t978;

    // 0x1400ccd95: mov ecx, edx
    *(bytes<0>*)<sym> = t995;

    // 0x1400cce50: cmp r8, rdi
    *(bytes<0>*)<sym> = t996;

    // 0x1401b090d: mov eax, eax
    *(bytes<0>*)<sym> = t997;

    // 0x1401b0948: imul r8d, ebx, 0xfed9bbf4
    *(bytes<0>*)<sym> = t998;

    // 0x1401b094f: xor r8d, 0x15c88100
    *(bytes<0>*)<sym> = t999;

    // 0x1401b097b: push r15
    *(uint8_t*)0x7fff001feee7 = t1000;
    *(uint8_t*)0x7fff001feee6 = t1001;
    *(uint8_t*)0x7fff001feee5 = t1002;
    *(uint8_t*)0x7fff001feee4 = t1003;
    *(uint8_t*)0x7fff001feee3 = t1004;
    *(uint8_t*)0x7fff001feee2 = t1005;
    *(uint8_t*)0x7fff001feee1 = t1006;
    *(uint64_t*)0x7fff001feee0 = v11063;

    // 0x1401b097d: push r14
    *(uint8_t*)0x7fff001feedf = t1007;
    *(uint8_t*)0x7fff001feede = t1008;
    *(uint8_t*)0x7fff001feedd = t1009;
    *(uint8_t*)0x7fff001feedc = t1010;
    *(uint8_t*)0x7fff001feedb = t1011;
    *(uint8_t*)0x7fff001feeda = t1012;
    *(uint8_t*)0x7fff001feed9 = t1013;
    *(uint64_t*)0x7fff001feed8 = v11060;

    // 0x1401b097f: push rsi
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v11156;

    // 0x1401b0980: push rdi
    *(uint8_t*)0x7fff001feecf = t1014;
    *(uint8_t*)0x7fff001feece = t1015;
    *(uint8_t*)0x7fff001feecd = t1016;
    *(uint8_t*)0x7fff001feecc = t1017;
    *(uint8_t*)0x7fff001feecb = t1018;
    *(uint8_t*)0x7fff001feeca = t1019;
    *(uint8_t*)0x7fff001feec9 = t1020;
    *(uint64_t*)0x7fff001feec8 = v11153;

    // 0x1401b0981: push rbp
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x7f;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x1f;
    *(uint8_t*)0x7fff001feec1 = 0xef;
    *(uint64_t*)0x7fff001feec0 = v10035;

    // 0x1401b0982: push rbx
    *(uint8_t*)0x7fff001feebf = t1021;
    *(uint8_t*)0x7fff001feebe = t1022;
    *(uint8_t*)0x7fff001feebd = t1023;
    *(uint8_t*)0x7fff001feebc = t1024;
    *(uint8_t*)0x7fff001feebb = t1025;
    *(uint8_t*)0x7fff001feeba = t1026;
    *(uint8_t*)0x7fff001feeb9 = t1027;
    *(uint64_t*)0x7fff001feeb8 = v11150;

    // 0x1401b09ae: test rsi, rsi
    *(bytes<0>*)<sym> = v11240;

    // 0x1401b09dc: cmp rsi, rcx
    *(bytes<0>*)<sym> = t1028;

    // 0x1401b09e2: test ebx, ebx
    *(bytes<0>*)<sym> = 0x53706657;

    // 0x1401b0a96: call r10
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x1b;
    *(uint8_t*)0x7fff001fee89 = 0xa;
    *(uint64_t*)0x7fff001fee88 = 0x1401b0a99;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fee87 = t1029;
    *(uint8_t*)0x7fff001fee86 = t1030;
    *(uint8_t*)0x7fff001fee85 = t1031;
    *(uint8_t*)0x7fff001fee84 = t1032;
    *(uint8_t*)0x7fff001fee83 = t1033;
    *(uint8_t*)0x7fff001fee82 = t1034;
    *(uint8_t*)0x7fff001fee81 = t1035;
    *(uint64_t*)0x7fff001fee80 = v11362;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x10;
    *(uint64_t*)0x7fff001fee78 = v11240;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fee77 = t1036;
    *(uint8_t*)0x7fff001fee76 = t1037;
    *(uint8_t*)0x7fff001fee75 = t1038;
    *(uint8_t*)0x7fff001fee74 = t1039;
    *(uint8_t*)0x7fff001fee73 = t1040;
    *(uint8_t*)0x7fff001fee72 = t1041;
    *(uint8_t*)0x7fff001fee71 = t1042;
    *(uint64_t*)0x7fff001fee70 = v11355;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x53;
    *(uint8_t*)0x7fff001fee6a = 0x70;
    *(uint8_t*)0x7fff001fee69 = 0x66;
    *(uint64_t*)0x7fff001fee68 = v11242;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x15;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint64_t*)0x7fff001fee38 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fee37 = t1043;
    *(uint8_t*)0x7fff001fee36 = t1044;
    *(uint8_t*)0x7fff001fee35 = t1045;
    *(uint8_t*)0x7fff001fee34 = t1046;
    *(uint8_t*)0x7fff001fee33 = t1047;
    *(uint8_t*)0x7fff001fee32 = t1048;
    *(uint8_t*)0x7fff001fee31 = t1049;
    *(uint64_t*)0x7fff001fee30 = v11526;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v11563;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fee27 = t1050;
    *(uint8_t*)0x7fff001fee26 = t1051;
    *(uint8_t*)0x7fff001fee25 = t1052;
    *(uint8_t*)0x7fff001fee24 = t1053;
    *(uint8_t*)0x7fff001fee23 = t1054;
    *(uint8_t*)0x7fff001fee22 = t1055;
    *(uint8_t*)0x7fff001fee21 = t1056;
    *(uint64_t*)0x7fff001fee20 = v11576;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1057;
```
