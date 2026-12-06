# Devirtualized pseudocode — chain bdll_1803db423

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803db423` |
| seed | `0xbb5508040ec60eb9` |
| insns_emulated | `4000` |
| expected_insns | `1105` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18054ebea` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3483 |
| raw mem_writes | 4514 |
| stmts after lifting | 7997 |
| constant-only writes before fold | 4477 |
| constant-only writes after fold  | 4477 |
| byte-stores coalesced | 431 |
| stmts killed by DCE | 3645 |
| CSE duplicate RHS avoided | 872 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x10080
   rcx = 0xdb28a
   rdx = 0xc0
   r12 = 0x5
   r13 = 0x1b6
   rsp = 0x7fff001feb60
   rip = 0x18054ebee
```

## CSE common sub-expressions

```
    t1 = (v2921 - v2864)
    t2 = (v2923 - v2870)
    t3 = (v2950 + v2942)
    t4 = (v2870 + v2864)
    t5 = (v3382 - v2864)
    t6 = (v3429 + v3403)
    t7 = (v3429 + v2923)
    t8 = (v3652 - v3648)
    t9 = (v3375 + v2864)
   t10 = (v3668 + v3648)
   t11 = (v4696 - v4689)
   t12 = (v4698 + v4706)
   t13 = (v4722 - v4718)
   t14 = (v4724 - v4689)
   t15 = (v4732 + v4706)
   t16 = (v4817 - v4819)
   t17 = (v4864 - v4718)
   t18 = (v4689 + v2864)
   t19 = (v4880 + v4718)
   t20 = (v6794 * v6796)
   t21 = (v6816 - v6812)
   t22 = (v7061 - v7054)
   t23 = (v7086 - v7054)
   t24 = (v7054 + v7082)
   t25 = (v7088 - v7082)
   t26 = (v7272 * v7274)
   t27 = (v7276 + v7282)
   t28 = (v7274 + v7282)
   t29 = (v7304 - v7298)
   t30 = (v7335 - v7298)
   t31 = (v7359 + v7351)
   t32 = (v7369 + v7298)
   t33 = (v7531 * v7533)
   t34 = (v7533 - v7539)
   t35 = (v7535 - v7539)
   t36 = (v7539 + v7567)
   t37 = (v7571 - v7567)
   t38 = (v7541 - v7567)
   t39 = (v7638 - v7636)
   t40 = (v7640 + v7420)
   t41 = (v7656 + v7648)
   t42 = (v8691 - v8625)
   t43 = (v8701 - v8631)
   t44 = (v8711 + v8703)
   t45 = (v8631 + v8625)
   t46 = (v8862 - v8855)
   t47 = (v8872 + v8864)
   t48 = (v8855 + v8625)
   t49 = (v8913 + v8909)
   t50 = (v8693 - v9159)
   t51 = (v9174 + v9166)
   t52 = (v9159 + v8625)
   t53 = (v9188 + v9184)
   t54 = (v10504 ^ v10500)
   t55 = (v10506 * v10500)
   t56 = (v10517 >> 0x3c)
   t57 = (v10526 >> 0x20)
   t58 = (v10528 >> (zext<64>(extract<7:0>(v10519)) & 0x3f))
   t59 = (v10535 ^ v10513)
   t60 = (v10551 ^ v10549)
   t61 = (v10553 * v10549)
   t62 = (v10564 >> 0x3c)
   t63 = (v10573 >> 0x20)
   t64 = (v10575 >> (zext<64>(extract<7:0>(v10566)) & 0x3f))
   t65 = (v10542 * v10500)
   t66 = (v10582 ^ v10560)
   t67 = (v10593 * v10549)
   t68 = (v10589 ^ v10600)
   t69 = (v10613 ^ v10611)
   t70 = (v10615 * v10611)
   t71 = (v10626 >> 0x3c)
   t72 = (v10635 >> 0x20)
   t73 = (v10637 >> (zext<64>(extract<7:0>(v10628)) & 0x3f))
   t74 = (v10651 ^ v10604)
   t75 = (v10644 ^ v10622)
   t76 = (v10660 * v10611)
   t77 = (v10667 ^ v10600)
   t78 = (v10678 ^ v10671)
   t79 = (v10680 | v10653)
   t80 = (v10696 ^ v10694)
   t81 = (v10698 * v10694)
   t82 = (v10709 >> 0x3c)
   t83 = (v10718 >> 0x20)
   t84 = (v10720 >> (zext<64>(extract<7:0>(v10711)) & 0x3f))
   t85 = (v10727 ^ v10705)
   t86 = (v10734 * v10694)
   t87 = (v10741 ^ v10600)
   t88 = (v10752 ^ v10745)
   t89 = (v10754 | v10687)
   t90 = concat(0x0, ((v10819 == 1) ? 0x1 : 0x0))
   t91 = (v10838 * v10836)
   t92 = (v10834 + v10840)
   t93 = (v10840 + v10502)
   t94 = (v10863 ^ v10884)
   t95 = (v10886 * v10884)
   t96 = (v10897 >> 0x3c)
   t97 = (v10906 >> 0x20)
   t98 = (v10908 >> (zext<64>(extract<7:0>(v10899)) & 0x3f))
   t99 = (v10915 ^ v10893)
  t100 = (v10922 * v10884)
  t101 = (v10929 ^ v10600)
  t102 = (v10974 + v10966)
  t103 = (v11035 * v11037)
  t104 = (v11067 * v11065)
  t105 = (v11077 + v11069)
  t106 = (v11098 + v11084)
  t107 = (v11178 + v11170)
  t108 = (v11210 * v11037)
  t109 = (v11299 - v11281)
  t110 = (v11301 + v11309)
  t111 = (v11334 - v11330)
  t112 = (v11336 - v11281)
  t113 = (v11344 + v11309)
  t114 = (v11402 * v8786)
  t115 = (v11330 + v11281)
  t116 = (v11637 + v11629)
  t117 = (v11706 * v8786)
  t118 = (v11788 - v11786)
  t119 = (v11790 - v11779)
  t120 = (v11808 + v11806)
  t121 = (v11779 + v11786)
  t122 = (v11844 + v11836)
  t123 = (v11846 + v11832)
  t124 = (v12213 - v12200)
  t125 = (v12245 - v12206)
  t126 = (v12316 + v12247)
  t127 = (v13332 - v13285)
  t128 = (v13348 + v13340)
  t129 = (v12206 + v12200)
  t130 = (v13358 + v13285)
  t131 = (v13566 - v13557)
  t132 = (v13576 + v13568)
  t133 = (v13595 - v13588)
  t134 = (v13605 + v13597)
  t135 = (v14054 - v13876)
  t136 = (v14070 + v14062)
  t137 = (v14072 + v14100)
  t138 = (v13557 + v12200)
  t139 = (v14112 + v13876)
  t140 = (v14298 + v14270)
  t141 = (v15392 - v15390)
  t142 = (v15394 + v14390)
  t143 = (v15402 - v15410)
  t144 = (v15412 + v15386)
  t145 = (v15428 + v15390)
  t146 = (v15430 + v15410)
  t147 = (v15484 - v15475)
  t148 = (v15494 + v15486)
  t149 = (v15482 - v15510)
  t150 = (v15525 + v15517)
  t151 = (v15535 - v15504)
  t152 = (v15551 + v15543)
  t153 = (v15553 + v15561)
  t154 = (v15475 + v15390)
  t155 = (v15573 + v15504)
  t156 = (v16830 * v16832)
  t157 = (v16832 * v16869)
  t158 = (v17165 + v16871)
  t159 = (v17172 + v17156)
  t160 = (v17308 + v17320)
  t161 = (v17441 - v17336)
  t162 = (v17563 * v13458)
  t163 = (v17574 - v17336)
  t164 = (v17555 - v17336)
  t165 = (v17604 + v17336)
  t166 = -(v17754)
  t167 = (v17778 - v17768)
  t168 = (v17793 + v17785)
  t169 = zext<?>(v17845)
  t170 = zext<?>(v17848)
  t171 = (v17856 >> 0x1d)
  t172 = concat(0x0, (((~(v17894) & ~(v17898)) == 1) ? 0x1 : 0x0))
  t173 = zext<?>(v17902)
  t174 = zext<?>(v17919)
  t175 = (v17911 << 0x1d)
  t176 = (v17849 | v17927)
  t177 = (v17858 >> 0x3a)
  t178 = concat(0x0, extract<7:0>(v17941))
  t179 = concat(extract<63:8>(v17973), (((~(v17965) & ~(v17969)) == 1) ? 0x1 : 0x0))
  t180 = concat(extract<63:8>(v17903), ((v17984 == 1) ? 0x1 : 0x0))
  t181 = concat(0x0, ((((~(v17894) & ~(v17898)) == 1) ? 0x1 : 0x0) & ((v17984 == 1) ? 0x1 : 0x0)))
  t182 = concat(0x0, (((((~(v17894) & ~(v17898)) == 1) ? 0x1 : 0x0) & ((v17984 == 1) ? 0x1 : 0x0)) | (((~(v17965) & ~(v17969)) == 1) ? 0x1 : 0x0)))
  t183 = concat(0x0, ((((((~(v17894) & ~(v17898)) == 1) ? 0x1 : 0x0) & ((v17984 == 1) ? 0x1 : 0x0)) | (((~(v17965) & ~(v17969)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17941)))
  t184 = (v17934 & v18010)
  t185 = zext<?>(v18020)
  t186 = (v18021 << 0x3a)
  t187 = (v18012 | v18023)
  t188 = (v18084 - v17826)
  t189 = (v18202 - v17826)
  t190 = (v18219 - v17826)
  t191 = (v17826 + v18096)
  t192 = (v18223 - v18096)
  t193 = (v18231 - v18096)
  t194 = -(v18277)
  t195 = (v18361 * v18357)
  t196 = (v18379 + v18339)
  t197 = (v18403 + v18411)
  t198 = (v18462 * v18359)
  t199 = (v18468 + v18425)
  t200 = (v18533 * v18359)
  t201 = (v18379 - v18425)
  t202 = (v18540 - v18425)
  t203 = (v18525 + v18544)
  t204 = (v18589 + v18544)
  t205 = (v18544 + v18509)
  t206 = (v18711 * v18718)
  t207 = (v18728 * v18724)
  t208 = (v18776 * v18718)
  t209 = (v18782 + v18030)
  t210 = (v18718 * v18754)
  t211 = (v18762 + v18812)
  t212 = (v18802 - v18812)
  t213 = (v18882 * v18726)
  t214 = (v18888 * v18726)
  t215 = (v18957 - v18925)
  t216 = (v18899 + v18971)
  t217 = (v18907 - v18971)
  t218 = (v19008 - v18925)
  t219 = (v19016 - v18925)
  t220 = zext<?>(v19890)
  t221 = (v19893 * v19891)
  t222 = zext<?>(v19899)
  t223 = zext<?>(v19911)
  t224 = (v19941 & 0xf)
  t225 = (v19943 - 0x10)
  t226 = (v19819 - v19950)
  t227 = (v19891 - v19950)
  t228 = (v19811 + v19950)
  t229 = (v19958 + 0x80)
  t230 = (v19974 - 0x80)
  t231 = (v20144 + 0x80)
  t232 = (v20152 - 0x80)
  t233 = (v20321 + 0x80)
  t234 = (v20329 - 0x80)
  t235 = (v20498 + 0x80)
  t236 = (v20506 - 0x80)
  t237 = (v20675 + 0x80)
  t238 = (v20683 - 0x80)
  t239 = (v20852 + 0x80)
  t240 = (v20860 - 0x80)
  t241 = (0xf + v21037)
  t242 = (v21054 & 0xfffffffffffffff0)
  t243 = (v21063 >> 0x4)
  t244 = zext<?>(v22019)
  t245 = zext<?>(v22022)
  t246 = zext<?>(v22039)
  t247 = zext<?>(v22042)
  t248 = (v22050 >> 0x16)
  t249 = zext<?>(v22059)
  t250 = zext<?>(v22062)
  t251 = zext<?>(v22087)
  t252 = zext<?>(v22103)
  t253 = zext<?>(v22114)
  t254 = (v22104 << 0x16)
  t255 = (v22043 | v22122)
  t256 = (v22136 >> 0x2c)
  t257 = zext<?>(v22164)
  t258 = zext<?>(v22178)
  t259 = (v22179 << 0x2c)
  t260 = (v22129 & v22194)
  t261 = (v22196 | v22187)
  t262 = (v22210 - v22203)
  t263 = zext<?>(v22263)
  t264 = zext<?>(v22272)
  t265 = concat(0x0, ((v22289 == 1) ? 0x1 : 0x0))
  t266 = zext<?>(v22297)
  t267 = (v22300 << 0x16)
  t268 = (v22273 | v22302)
  t269 = concat(0x0, ((v22328 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v22332)
  t271 = zext<?>(v22340)
  t272 = (v22341 << 0x2c)
  t273 = (v22309 & v22194)
  t274 = (v22356 | v22349)
  t275 = (v22648 - v22424)
  t276 = (v22912 - v22424)
  t277 = (v22424 + v22908)
  t278 = (v22914 - v22908)
  t279 = extract<63:56>(v2059)
  t280 = extract<55:48>(v2059)
  t281 = extract<47:40>(v2059)
  t282 = extract<39:32>(v2059)
  t283 = extract<31:24>(v2059)
  t284 = extract<23:16>(v2059)
  t285 = extract<15:8>(v2059)
  t286 = extract<63:56>(v2050)
  t287 = extract<55:48>(v2050)
  t288 = extract<47:40>(v2050)
  t289 = extract<39:32>(v2050)
  t290 = extract<31:24>(v2050)
  t291 = extract<23:16>(v2050)
  t292 = extract<15:8>(v2050)
  t293 = extract<63:56>(v2056)
  t294 = extract<55:48>(v2056)
  t295 = extract<47:40>(v2056)
  t296 = extract<39:32>(v2056)
  t297 = extract<31:24>(v2056)
  t298 = extract<23:16>(v2056)
  t299 = extract<15:8>(v2056)
  t300 = extract<63:56>(v2048)
  t301 = extract<55:48>(v2048)
  t302 = extract<47:40>(v2048)
  t303 = extract<39:32>(v2048)
  t304 = extract<31:24>(v2048)
  t305 = extract<23:16>(v2048)
  t306 = extract<15:8>(v2048)
  t307 = extract<63:56>(v2049)
  t308 = extract<55:48>(v2049)
  t309 = extract<47:40>(v2049)
  t310 = extract<39:32>(v2049)
  t311 = extract<31:24>(v2049)
  t312 = extract<23:16>(v2049)
  t313 = extract<15:8>(v2049)
  t314 = extract<63:56>(v2055)
  t315 = extract<55:48>(v2055)
  t316 = extract<47:40>(v2055)
  t317 = extract<39:32>(v2055)
  t318 = extract<31:24>(v2055)
  t319 = extract<23:16>(v2055)
  t320 = extract<15:8>(v2055)
  t321 = extract<63:56>(v2054)
  t322 = extract<55:48>(v2054)
  t323 = extract<47:40>(v2054)
  t324 = extract<39:32>(v2054)
  t325 = extract<31:24>(v2054)
  t326 = extract<23:16>(v2054)
  t327 = extract<15:8>(v2054)
  t328 = extract<63:56>(v2051)
  t329 = extract<55:48>(v2051)
  t330 = extract<47:40>(v2051)
  t331 = extract<39:32>(v2051)
  t332 = extract<31:24>(v2051)
  t333 = extract<23:16>(v2051)
  t334 = extract<15:8>(v2051)
  t335 = extract<63:56>(v2247)
  t336 = extract<55:48>(v2247)
  t337 = extract<47:40>(v2247)
  t338 = extract<39:32>(v2247)
  t339 = extract<31:24>(v2247)
  t340 = extract<23:16>(v2247)
  t341 = extract<15:8>(v2247)
  t342 = extract<63:56>(v2058)
  t343 = extract<55:48>(v2058)
  t344 = extract<47:40>(v2058)
  t345 = extract<39:32>(v2058)
  t346 = extract<31:24>(v2058)
  t347 = extract<23:16>(v2058)
  t348 = extract<15:8>(v2058)
  t349 = extract<63:56>(v2053)
  t350 = extract<55:48>(v2053)
  t351 = extract<47:40>(v2053)
  t352 = extract<39:32>(v2053)
  t353 = extract<31:24>(v2053)
  t354 = extract<23:16>(v2053)
  t355 = extract<15:8>(v2053)
  t356 = extract<63:56>(v2057)
  t357 = extract<55:48>(v2057)
  t358 = extract<47:40>(v2057)
  t359 = extract<39:32>(v2057)
  t360 = extract<31:24>(v2057)
  t361 = extract<23:16>(v2057)
  t362 = extract<15:8>(v2057)
  t363 = extract<63:56>(v2838)
  t364 = extract<55:48>(v2838)
  t365 = extract<47:40>(v2838)
  t366 = extract<39:32>(v2838)
  t367 = extract<31:24>(v2838)
  t368 = extract<23:16>(v2838)
  t369 = extract<15:8>(v2838)
  t370 = extract<63:56>(v2851)
  t371 = extract<55:48>(v2851)
  t372 = extract<47:40>(v2851)
  t373 = extract<39:32>(v2851)
  t374 = extract<31:24>(v2851)
  t375 = extract<23:16>(v2851)
  t376 = extract<15:8>(v2851)
  t377 = extract<63:56>(v2923)
  t378 = extract<55:48>(v2923)
  t379 = extract<47:40>(v2923)
  t380 = extract<39:32>(v2923)
  t381 = extract<31:24>(v2923)
  t382 = extract<23:16>(v2923)
  t383 = extract<15:8>(v2923)
  t384 = extract<63:56>(v2993)
  t385 = extract<55:48>(v2993)
  t386 = extract<47:40>(v2993)
  t387 = extract<39:32>(v2993)
  t388 = extract<31:24>(v2993)
  t389 = extract<23:16>(v2993)
  t390 = extract<15:8>(v2993)
  t391 = extract<63:56>(v3006)
  t392 = extract<55:48>(v3006)
  t393 = extract<47:40>(v3006)
  t394 = extract<39:32>(v3006)
  t395 = extract<31:24>(v3006)
  t396 = extract<23:16>(v3006)
  t397 = extract<15:8>(v3006)
  t398 = extract<63:56>(v3019)
  t399 = extract<55:48>(v3019)
  t400 = extract<47:40>(v3019)
  t401 = extract<39:32>(v3019)
  t402 = extract<31:24>(v3019)
  t403 = extract<23:16>(v3019)
  t404 = extract<15:8>(v3019)
  t405 = extract<63:56>(v3032)
  t406 = extract<55:48>(v3032)
  t407 = extract<47:40>(v3032)
  t408 = extract<39:32>(v3032)
  t409 = extract<31:24>(v3032)
  t410 = extract<23:16>(v3032)
  t411 = extract<15:8>(v3032)
  t412 = extract<63:56>(v3395)
  t413 = extract<55:48>(v3395)
  t414 = extract<47:40>(v3395)
  t415 = extract<39:32>(v3395)
  t416 = extract<31:24>(v3395)
  t417 = extract<23:16>(v3395)
  t418 = extract<15:8>(v3395)
  t419 = extract<63:56>(v2864)
  t420 = extract<55:48>(v2864)
  t421 = extract<47:40>(v2864)
  t422 = extract<39:32>(v2864)
  t423 = extract<31:24>(v2864)
  t424 = extract<23:16>(v2864)
  t425 = extract<15:8>(v2864)
  t426 = extract<63:56>(v4908)
  t427 = extract<55:48>(v4908)
  t428 = extract<47:40>(v4908)
  t429 = extract<39:32>(v4908)
  t430 = extract<31:24>(v4908)
  t431 = extract<23:16>(v4908)
  t432 = extract<15:8>(v4908)
  t433 = extract<63:56>(v6889)
  t434 = extract<55:48>(v6889)
  t435 = extract<47:40>(v6889)
  t436 = extract<39:32>(v6889)
  t437 = extract<31:24>(v6889)
  t438 = extract<23:16>(v6889)
  t439 = extract<15:8>(v6889)
  t440 = extract<63:56>(v7127)
  t441 = extract<55:48>(v7127)
  t442 = extract<47:40>(v7127)
  t443 = extract<39:32>(v7127)
  t444 = extract<31:24>(v7127)
  t445 = extract<23:16>(v7127)
  t446 = extract<15:8>(v7127)
  t447 = extract<63:56>(v7397)
  t448 = extract<55:48>(v7397)
  t449 = extract<47:40>(v7397)
  t450 = extract<39:32>(v7397)
  t451 = extract<31:24>(v7397)
  t452 = extract<23:16>(v7397)
  t453 = extract<15:8>(v7397)
  t454 = extract<63:56>(v7505)
  t455 = extract<55:48>(v7505)
  t456 = extract<47:40>(v7505)
  t457 = extract<39:32>(v7505)
  t458 = extract<31:24>(v7505)
  t459 = extract<23:16>(v7505)
  t460 = extract<15:8>(v7505)
  t461 = extract<63:56>(v7609)
  t462 = extract<55:48>(v7609)
  t463 = extract<47:40>(v7609)
  t464 = extract<39:32>(v7609)
  t465 = extract<31:24>(v7609)
  t466 = extract<23:16>(v7609)
  t467 = extract<15:8>(v7609)
  t468 = extract<63:56>(v8077)
  t469 = extract<55:48>(v8077)
  t470 = extract<47:40>(v8077)
  t471 = extract<39:32>(v8077)
  t472 = extract<31:24>(v8077)
  t473 = extract<23:16>(v8077)
  t474 = extract<15:8>(v8077)
  t475 = extract<63:56>(v8559)
  t476 = extract<55:48>(v8559)
  t477 = extract<47:40>(v8559)
  t478 = extract<39:32>(v8559)
  t479 = extract<31:24>(v8559)
  t480 = extract<23:16>(v8559)
  t481 = extract<15:8>(v8559)
  t482 = extract<63:56>(v8599)
  t483 = extract<55:48>(v8599)
  t484 = extract<47:40>(v8599)
  t485 = extract<39:32>(v8599)
  t486 = extract<31:24>(v8599)
  t487 = extract<23:16>(v8599)
  t488 = extract<15:8>(v8599)
  t489 = extract<63:56>(v8612)
  t490 = extract<55:48>(v8612)
  t491 = extract<47:40>(v8612)
  t492 = extract<39:32>(v8612)
  t493 = extract<31:24>(v8612)
  t494 = extract<23:16>(v8612)
  t495 = extract<15:8>(v8612)
  t496 = extract<63:56>(v8773)
  t497 = extract<55:48>(v8773)
  t498 = extract<47:40>(v8773)
  t499 = extract<39:32>(v8773)
  t500 = extract<31:24>(v8773)
  t501 = extract<23:16>(v8773)
  t502 = extract<15:8>(v8773)
  t503 = extract<63:56>(v8786)
  t504 = extract<55:48>(v8786)
  t505 = extract<47:40>(v8786)
  t506 = extract<39:32>(v8786)
  t507 = extract<31:24>(v8786)
  t508 = extract<23:16>(v8786)
  t509 = extract<15:8>(v8786)
  t510 = extract<63:56>(v8799)
  t511 = extract<55:48>(v8799)
  t512 = extract<47:40>(v8799)
  t513 = extract<39:32>(v8799)
  t514 = extract<31:24>(v8799)
  t515 = extract<23:16>(v8799)
  t516 = extract<15:8>(v8799)
  t517 = extract<63:56>(v8812)
  t518 = extract<55:48>(v8812)
  t519 = extract<47:40>(v8812)
  t520 = extract<39:32>(v8812)
  t521 = extract<31:24>(v8812)
  t522 = extract<23:16>(v8812)
  t523 = extract<15:8>(v8812)
  t524 = extract<63:56>(v8625)
  t525 = extract<55:48>(v8625)
  t526 = extract<47:40>(v8625)
  t527 = extract<39:32>(v8625)
  t528 = extract<31:24>(v8625)
  t529 = extract<23:16>(v8625)
  t530 = extract<15:8>(v8625)
  t531 = extract<63:56>(v9196)
  t532 = extract<55:48>(v9196)
  t533 = extract<47:40>(v9196)
  t534 = extract<39:32>(v9196)
  t535 = extract<31:24>(v9196)
  t536 = extract<23:16>(v9196)
  t537 = extract<15:8>(v9196)
  t538 = extract<63:56>(v10844)
  t539 = extract<55:48>(v10844)
  t540 = extract<47:40>(v10844)
  t541 = extract<39:32>(v10844)
  t542 = extract<31:24>(v10844)
  t543 = extract<23:16>(v10844)
  t544 = extract<15:8>(v10844)
  t545 = extract<63:56>(v10865)
  t546 = extract<55:48>(v10865)
  t547 = extract<47:40>(v10865)
  t548 = extract<39:32>(v10865)
  t549 = extract<31:24>(v10865)
  t550 = extract<23:16>(v10865)
  t551 = extract<15:8>(v10865)
  t552 = extract<63:56>(v11243)
  t553 = extract<55:48>(v11243)
  t554 = extract<47:40>(v11243)
  t555 = extract<39:32>(v11243)
  t556 = extract<31:24>(v11243)
  t557 = extract<23:16>(v11243)
  t558 = extract<15:8>(v11243)
  t559 = extract<63:56>(v11569)
  t560 = extract<55:48>(v11569)
  t561 = extract<47:40>(v11569)
  t562 = extract<39:32>(v11569)
  t563 = extract<31:24>(v11569)
  t564 = extract<23:16>(v11569)
  t565 = extract<15:8>(v11569)
  t566 = extract<63:56>(v11687)
  t567 = extract<55:48>(v11687)
  t568 = extract<47:40>(v11687)
  t569 = extract<39:32>(v11687)
  t570 = extract<31:24>(v11687)
  t571 = extract<23:16>(v11687)
  t572 = extract<15:8>(v11687)
  t573 = extract<63:56>(v11758)
  t574 = extract<55:48>(v11758)
  t575 = extract<47:40>(v11758)
  t576 = extract<39:32>(v11758)
  t577 = extract<31:24>(v11758)
  t578 = extract<23:16>(v11758)
  t579 = extract<15:8>(v11758)
  t580 = extract<63:56>(v11854)
  t581 = extract<55:48>(v11854)
  t582 = extract<47:40>(v11854)
  t583 = extract<39:32>(v11854)
  t584 = extract<31:24>(v11854)
  t585 = extract<23:16>(v11854)
  t586 = extract<15:8>(v11854)
  t587 = extract<63:56>(v12160)
  t588 = extract<55:48>(v12160)
  t589 = extract<47:40>(v12160)
  t590 = extract<39:32>(v12160)
  t591 = extract<31:24>(v12160)
  t592 = extract<23:16>(v12160)
  t593 = extract<15:8>(v12160)
  t594 = extract<63:56>(v12215)
  t595 = extract<55:48>(v12215)
  t596 = extract<47:40>(v12215)
  t597 = extract<39:32>(v12215)
  t598 = extract<31:24>(v12215)
  t599 = extract<23:16>(v12215)
  t600 = extract<15:8>(v12215)
  t601 = extract<63:56>(v12200)
  t602 = extract<55:48>(v12200)
  t603 = extract<47:40>(v12200)
  t604 = extract<39:32>(v12200)
  t605 = extract<31:24>(v12200)
  t606 = extract<23:16>(v12200)
  t607 = extract<15:8>(v12200)
  t608 = extract<63:56>(v13458)
  t609 = extract<55:48>(v13458)
  t610 = extract<47:40>(v13458)
  t611 = extract<39:32>(v13458)
  t612 = extract<31:24>(v13458)
  t613 = extract<23:16>(v13458)
  t614 = extract<15:8>(v13458)
  t615 = extract<63:56>(v13471)
  t616 = extract<55:48>(v13471)
  t617 = extract<47:40>(v13471)
  t618 = extract<39:32>(v13471)
  t619 = extract<31:24>(v13471)
  t620 = extract<23:16>(v13471)
  t621 = extract<15:8>(v13471)
  t622 = extract<63:56>(v13484)
  t623 = extract<55:48>(v13484)
  t624 = extract<47:40>(v13484)
  t625 = extract<39:32>(v13484)
  t626 = extract<31:24>(v13484)
  t627 = extract<23:16>(v13484)
  t628 = extract<15:8>(v13484)
  t629 = extract<63:56>(v13497)
  t630 = extract<55:48>(v13497)
  t631 = extract<47:40>(v13497)
  t632 = extract<39:32>(v13497)
  t633 = extract<31:24>(v13497)
  t634 = extract<23:16>(v13497)
  t635 = extract<15:8>(v13497)
  t636 = extract<63:56>(v13523)
  t637 = extract<55:48>(v13523)
  t638 = extract<47:40>(v13523)
  t639 = extract<39:32>(v13523)
  t640 = extract<31:24>(v13523)
  t641 = extract<23:16>(v13523)
  t642 = extract<15:8>(v13523)
  t643 = extract<63:56>(v14308)
  t644 = extract<55:48>(v14308)
  t645 = extract<47:40>(v14308)
  t646 = extract<39:32>(v14308)
  t647 = extract<31:24>(v14308)
  t648 = extract<23:16>(v14308)
  t649 = extract<15:8>(v14308)
  t650 = extract<63:56>(v15452)
  t651 = extract<55:48>(v15452)
  t652 = extract<47:40>(v15452)
  t653 = extract<39:32>(v15452)
  t654 = extract<31:24>(v15452)
  t655 = extract<23:16>(v15452)
  t656 = extract<15:8>(v15452)
  t657 = extract<63:56>(v15593)
  t658 = extract<55:48>(v15593)
  t659 = extract<47:40>(v15593)
  t660 = extract<39:32>(v15593)
  t661 = extract<31:24>(v15593)
  t662 = extract<23:16>(v15593)
  t663 = extract<15:8>(v15593)
  t664 = extract<63:56>(v16834)
  t665 = extract<55:48>(v16834)
  t666 = extract<47:40>(v16834)
  t667 = extract<39:32>(v16834)
  t668 = extract<31:24>(v16834)
  t669 = extract<23:16>(v16834)
  t670 = extract<15:8>(v16834)
  t671 = extract<63:56>(v17712)
  t672 = extract<55:48>(v17712)
  t673 = extract<47:40>(v17712)
  t674 = extract<39:32>(v17712)
  t675 = extract<31:24>(v17712)
  t676 = extract<23:16>(v17712)
  t677 = extract<15:8>(v17712)
  t678 = extract<31:0>((v17843 + v17814))
  t679 = (v17845 & 0x1fffffff)
  t680 = (0x350 - v17848)
  t681 = (extract<31:0>(v17860) + extract<31:0>(v17900))
  t682 = (0x1fffffff & v17902)
  t683 = -(v17919)
  t684 = (v17902 & 0x1fffffff)
  t685 = ((((((~(v17894) & ~(v17898)) == 1) ? 0x1 : 0x0) & ((v17984 == 1) ? 0x1 : 0x0)) | (((~(v17965) & ~(v17969)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v17941))
  t686 = zext<?>(v18019)
  t687 = extract<63:56>(v18863)
  t688 = extract<55:48>(v18863)
  t689 = extract<47:40>(v18863)
  t690 = extract<39:32>(v18863)
  t691 = extract<31:24>(v18863)
  t692 = extract<23:16>(v18863)
  t693 = extract<15:8>(v18863)
  t694 = extract<63:56>(v19191)
  t695 = extract<55:48>(v19191)
  t696 = extract<47:40>(v19191)
  t697 = extract<39:32>(v19191)
  t698 = extract<31:24>(v19191)
  t699 = extract<23:16>(v19191)
  t700 = extract<15:8>(v19191)
  t701 = extract<63:56>(v18329)
  t702 = extract<55:48>(v18329)
  t703 = extract<47:40>(v18329)
  t704 = extract<39:32>(v18329)
  t705 = extract<31:24>(v18329)
  t706 = extract<23:16>(v18329)
  t707 = extract<15:8>(v18329)
  t708 = extract<63:56>(v18701)
  t709 = extract<55:48>(v18701)
  t710 = extract<47:40>(v18701)
  t711 = extract<39:32>(v18701)
  t712 = extract<31:24>(v18701)
  t713 = extract<23:16>(v18701)
  t714 = extract<15:8>(v18701)
  t715 = extract<63:56>(v19226)
  t716 = extract<55:48>(v19226)
  t717 = extract<47:40>(v19226)
  t718 = extract<39:32>(v19226)
  t719 = extract<31:24>(v19226)
  t720 = extract<23:16>(v19226)
  t721 = extract<15:8>(v19226)
  t722 = extract<63:56>(v19112)
  t723 = extract<55:48>(v19112)
  t724 = extract<47:40>(v19112)
  t725 = extract<39:32>(v19112)
  t726 = extract<31:24>(v19112)
  t727 = extract<23:16>(v19112)
  t728 = extract<15:8>(v19112)
  t729 = extract<7:0>(v19821)
  t730 = zext<?>(v19889)
  t731 = zext<?>(v19895)
  t732 = (v19811 - 0xf)
  t733 = concat(v19895, v19895)
  t734 = (v19811 - 0x20)
  t735 = (v19811 - 0x80000)
  t736 = extract<63:56>(v19895)
  t737 = extract<55:48>(v19895)
  t738 = extract<47:40>(v19895)
  t739 = extract<39:32>(v19895)
  t740 = extract<31:24>(v19895)
  t741 = extract<23:16>(v19895)
  t742 = extract<15:8>(v19895)
  t743 = extract<7:0>(v19895)
  t744 = (v21037 - 0x80)
  t745 = extract<63:56>(v19805)
  t746 = extract<55:48>(v19805)
  t747 = extract<47:40>(v19805)
  t748 = extract<39:32>(v19805)
  t749 = extract<31:24>(v19805)
  t750 = extract<23:16>(v19805)
  t751 = extract<15:8>(v19805)
  t752 = extract<63:56>(v19883)
  t753 = extract<55:48>(v19883)
  t754 = extract<47:40>(v19883)
  t755 = extract<39:32>(v19883)
  t756 = extract<31:24>(v19883)
  t757 = extract<23:16>(v19883)
  t758 = extract<15:8>(v19883)
  t759 = extract<63:56>(v21037)
  t760 = extract<55:48>(v21037)
  t761 = extract<47:40>(v21037)
  t762 = extract<39:32>(v21037)
  t763 = extract<31:24>(v21037)
  t764 = extract<23:16>(v21037)
  t765 = extract<15:8>(v21037)
  t766 = extract<63:56>(v21300)
  t767 = extract<55:48>(v21300)
  t768 = extract<47:40>(v21300)
  t769 = extract<39:32>(v21300)
  t770 = extract<31:24>(v21300)
  t771 = extract<23:16>(v21300)
  t772 = extract<15:8>(v21300)
  t773 = extract<63:56>(v19839)
  t774 = extract<55:48>(v19839)
  t775 = extract<47:40>(v19839)
  t776 = extract<39:32>(v19839)
  t777 = extract<31:24>(v19839)
  t778 = extract<23:16>(v19839)
  t779 = extract<15:8>(v19839)
  t780 = extract<63:56>(v21029)
  t781 = extract<55:48>(v21029)
  t782 = extract<47:40>(v21029)
  t783 = extract<39:32>(v21029)
  t784 = extract<31:24>(v21029)
  t785 = extract<23:16>(v21029)
  t786 = extract<15:8>(v21029)
  t787 = extract<63:56>(v19966)
  t788 = extract<55:48>(v19966)
  t789 = extract<47:40>(v19966)
  t790 = extract<39:32>(v19966)
  t791 = extract<31:24>(v19966)
  t792 = extract<23:16>(v19966)
  t793 = extract<15:8>(v19966)
  t794 = extract<63:56>(v19827)
  t795 = extract<55:48>(v19827)
  t796 = extract<47:40>(v19827)
  t797 = extract<39:32>(v19827)
  t798 = extract<31:24>(v19827)
  t799 = extract<23:16>(v19827)
  t800 = extract<15:8>(v19827)
  t801 = extract<63:56>(v19831)
  t802 = extract<55:48>(v19831)
  t803 = extract<47:40>(v19831)
  t804 = extract<39:32>(v19831)
  t805 = extract<31:24>(v19831)
  t806 = extract<23:16>(v19831)
  t807 = extract<15:8>(v19831)
  t808 = extract<63:56>(v21427)
  t809 = extract<55:48>(v21427)
  t810 = extract<47:40>(v21427)
  t811 = extract<39:32>(v21427)
  t812 = extract<31:24>(v21427)
  t813 = extract<23:16>(v21427)
  t814 = extract<15:8>(v21427)
  t815 = extract<63:56>(v21056)
  t816 = extract<55:48>(v21056)
  t817 = extract<47:40>(v21056)
  t818 = extract<39:32>(v21056)
  t819 = extract<31:24>(v21056)
  t820 = extract<23:16>(v21056)
  t821 = extract<15:8>(v21056)
  t822 = extract<63:56>(v21424)
  t823 = extract<55:48>(v21424)
  t824 = extract<47:40>(v21424)
  t825 = extract<39:32>(v21424)
  t826 = extract<31:24>(v21424)
  t827 = extract<23:16>(v21424)
  t828 = extract<15:8>(v21424)
  t829 = extract<63:56>(v19847)
  t830 = extract<55:48>(v19847)
  t831 = extract<47:40>(v19847)
  t832 = extract<39:32>(v19847)
  t833 = extract<31:24>(v19847)
  t834 = extract<23:16>(v19847)
  t835 = extract<15:8>(v19847)
  t836 = extract<63:56>(v19851)
  t837 = extract<55:48>(v19851)
  t838 = extract<47:40>(v19851)
  t839 = extract<39:32>(v19851)
  t840 = extract<31:24>(v19851)
  t841 = extract<23:16>(v19851)
  t842 = extract<15:8>(v19851)
  t843 = extract<63:56>(v21588)
  t844 = extract<55:48>(v21588)
  t845 = extract<47:40>(v21588)
  t846 = extract<39:32>(v21588)
  t847 = extract<31:24>(v21588)
  t848 = extract<23:16>(v21588)
  t849 = extract<15:8>(v21588)
  t850 = extract<63:56>(v19861)
  t851 = extract<55:48>(v19861)
  t852 = extract<47:40>(v19861)
  t853 = extract<39:32>(v19861)
  t854 = extract<31:24>(v19861)
  t855 = extract<23:16>(v19861)
  t856 = extract<15:8>(v19861)
  t857 = extract<31:0>(v21969)
  t858 = (v22019 & 0x3fffff)
  t859 = extract<31:24>(v22022)
  t860 = extract<23:16>(v22022)
  t861 = extract<15:8>(v22022)
  t862 = extract<31:0>((0x928 + v21969))
  t863 = (v22039 & 0x3fffff)
  t864 = extract<31:0>(v22052)
  t865 = (v22059 & 0x3fffff)
  t866 = extract<31:24>(v22062)
  t867 = extract<23:16>(v22062)
  t868 = extract<15:8>(v22062)
  t869 = (v22042 - v22022)
  t870 = extract<63:56>(v22052)
  t871 = extract<55:48>(v22052)
  t872 = extract<47:40>(v22052)
  t873 = extract<39:32>(v22052)
  t874 = extract<31:24>(v22052)
  t875 = extract<23:16>(v22052)
  t876 = extract<15:8>(v22052)
  t877 = (v22087 + zext<?>(v22081))
  t878 = (v22103 & 0x3fffff)
  t879 = extract<63:56>(v21969)
  t880 = extract<55:48>(v21969)
  t881 = extract<47:40>(v21969)
  t882 = extract<39:32>(v21969)
  t883 = extract<31:24>(v21969)
  t884 = extract<23:16>(v21969)
  t885 = extract<15:8>(v21969)
  t886 = (v22114 - v22062)
  t887 = extract<31:0>(v22149)
  t888 = extract<63:56>(v22149)
  t889 = extract<55:48>(v22149)
  t890 = extract<47:40>(v22149)
  t891 = extract<39:32>(v22149)
  t892 = extract<31:24>(v22149)
  t893 = extract<23:16>(v22149)
  t894 = extract<15:8>(v22149)
  t895 = (v22164 + zext<?>(v22158))
  t896 = extract<63:56>(v22212)
  t897 = extract<55:48>(v22212)
  t898 = extract<47:40>(v22212)
  t899 = extract<39:32>(v22212)
  t900 = extract<31:24>(v22212)
  t901 = extract<23:16>(v22212)
  t902 = extract<15:8>(v22212)
  t903 = extract<63:56>(v22203)
  t904 = extract<55:48>(v22203)
  t905 = extract<47:40>(v22203)
  t906 = extract<39:32>(v22203)
  t907 = extract<31:24>(v22203)
  t908 = extract<23:16>(v22203)
  t909 = extract<15:8>(v22203)
  t910 = (extract<31:0>(v21969) + 0x934)
  t911 = (v22263 & 0x3fffff)
  t912 = (v22272 - 0x934)
  t913 = extract<31:0>((v22295 + v22090))
  t914 = (v22297 & 0x3fffff)
  t915 = (extract<31:0>(v22330) & extract<31:0>(v22295))
  t916 = (v22332 + extract<31:0>(v22149))
  t917 = extract<63:56>(v22922)
  t918 = extract<55:48>(v22922)
  t919 = extract<47:40>(v22922)
  t920 = extract<39:32>(v22922)
  t921 = extract<31:24>(v22922)
  t922 = extract<23:16>(v22922)
  t923 = extract<15:8>(v22922)
  t924 = extract<63:56>(v22962)
  t925 = extract<55:48>(v22962)
  t926 = extract<47:40>(v22962)
  t927 = extract<39:32>(v22962)
  t928 = extract<31:24>(v22962)
  t929 = extract<23:16>(v22962)
  t930 = extract<15:8>(v22962)
  t931 = extract<63:56>(v22975)
  t932 = extract<55:48>(v22975)
  t933 = extract<47:40>(v22975)
  t934 = extract<39:32>(v22975)
  t935 = extract<31:24>(v22975)
  t936 = extract<23:16>(v22975)
  t937 = extract<15:8>(v22975)
  t938 = extract<63:56>(v23001)
  t939 = extract<55:48>(v23001)
  t940 = extract<47:40>(v23001)
  t941 = extract<39:32>(v23001)
  t942 = extract<31:24>(v23001)
  t943 = extract<23:16>(v23001)
  t944 = extract<15:8>(v23001)
  t945 = extract<63:56>(v23014)
  t946 = extract<55:48>(v23014)
  t947 = extract<47:40>(v23014)
  t948 = extract<39:32>(v23014)
  t949 = extract<31:24>(v23014)
  t950 = extract<23:16>(v23014)
  t951 = extract<15:8>(v23014)
  t952 = extract<63:56>(v23040)
  t953 = extract<55:48>(v23040)
  t954 = extract<47:40>(v23040)
  t955 = extract<39:32>(v23040)
  t956 = extract<31:24>(v23040)
  t957 = extract<23:16>(v23040)
  t958 = extract<15:8>(v23040)
  t959 = extract<63:56>(v23053)
  t960 = extract<55:48>(v23053)
  t961 = extract<47:40>(v23053)
  t962 = extract<39:32>(v23053)
  t963 = extract<31:24>(v23053)
  t964 = extract<23:16>(v23053)
  t965 = extract<15:8>(v23053)
  t966 = extract<63:56>(v23066)
  t967 = extract<55:48>(v23066)
  t968 = extract<47:40>(v23066)
  t969 = extract<39:32>(v23066)
  t970 = extract<31:24>(v23066)
  t971 = extract<23:16>(v23066)
  t972 = extract<15:8>(v23066)
  t973 = extract<63:56>(v23079)
  t974 = extract<55:48>(v23079)
  t975 = extract<47:40>(v23079)
  t976 = extract<39:32>(v23079)
  t977 = extract<31:24>(v23079)
  t978 = extract<23:16>(v23079)
  t979 = extract<15:8>(v23079)
  t980 = extract<63:56>(v23105)
  t981 = extract<55:48>(v23105)
  t982 = extract<47:40>(v23105)
  t983 = extract<39:32>(v23105)
  t984 = extract<31:24>(v23105)
  t985 = extract<23:16>(v23105)
  t986 = extract<15:8>(v23105)
  t987 = extract<63:56>(v23118)
  t988 = extract<55:48>(v23118)
  t989 = extract<47:40>(v23118)
  t990 = extract<39:32>(v23118)
  t991 = extract<31:24>(v23118)
  t992 = extract<23:16>(v23118)
  t993 = extract<15:8>(v23118)
  t994 = extract<63:56>(v23131)
  t995 = extract<55:48>(v23131)
  t996 = extract<47:40>(v23131)
  t997 = extract<39:32>(v23131)
  t998 = extract<31:24>(v23131)
  t999 = extract<23:16>(v23131)
  t1000 = extract<15:8>(v23131)
  t1001 = extract<63:56>(v23144)
  t1002 = extract<55:48>(v23144)
  t1003 = extract<47:40>(v23144)
  t1004 = extract<39:32>(v23144)
  t1005 = extract<31:24>(v23144)
  t1006 = extract<23:16>(v23144)
  t1007 = extract<15:8>(v23144)
  t1008 = extract<63:56>(v23157)
  t1009 = extract<55:48>(v23157)
  t1010 = extract<47:40>(v23157)
  t1011 = extract<39:32>(v23157)
  t1012 = extract<31:24>(v23157)
  t1013 = extract<23:16>(v23157)
  t1014 = extract<15:8>(v23157)
  t1015 = extract<63:56>(v23183)
  t1016 = extract<55:48>(v23183)
  t1017 = extract<47:40>(v23183)
  t1018 = extract<39:32>(v23183)
  t1019 = extract<31:24>(v23183)
  t1020 = extract<23:16>(v23183)
  t1021 = extract<15:8>(v23183)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e146b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180e4223a: mov rbp, rsp
    rbp = v2803;

    // 0x180e42244: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180e4224f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180e42258: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180e42264: mov r10, qword ptr [r12 + 0x178]
    r10 = v2057;

    // 0x180e4226c: mov r11, qword ptr [r12 + 0x1ac]
    r11 = v2764;

    // 0x180e422b3: sub rcx, r10
    rcx = t1;

    // 0x180e422ba: sub rcx, rax
    rcx = t2;

    // 0x180e422c7: add rdx, rcx
    rdx = t3;

    // 0x180e422ca: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180e422da: add rax, r10
    rax = t4;

    // 0x180e422dd: add rax, rdx
    rax = v2977;

    // 0x180e422e0: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180e422ec: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180e422fb: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180e4230a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180e42319: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180e42334: mov rcx, qword ptr [r12 + 0x19c]
    rcx = v2736;

    // 0x180e42343: mov rcx, qword ptr [r12 + 0x1a4]
    rcx = v2749;

    // 0x180e42367: mov rsi, r9
    rsi = v3099;

    // 0x180e4236a: xor rsi, rax
    rsi = v3101;

    // 0x180e42371: mov rcx, rsi
    rcx = v3112;

    // 0x180e42378: mov rdx, rsi
    rdx = v3112;

    // 0x180e42393: mov rdi, r9
    rdi = v3099;

    // 0x180e42396: xor rdi, rsi
    rdi = v3152;

    // 0x180e4239d: mov rcx, rdi
    rcx = v3163;

    // 0x180e423a4: mov rax, rdi
    rax = v3163;

    // 0x180e423c2: mov rdi, r9
    rdi = v3099;

    // 0x180e423c5: xor rdi, rsi
    rdi = v3210;

    // 0x180e423cc: mov rcx, rdi
    rcx = v3221;

    // 0x180e423d3: mov r8, rdi
    r8 = v3221;

    // 0x180e423da: shr r8, cl
    r8 = v3236;

    // 0x180e4240e: mov rdi, r9
    rdi = v3099;

    // 0x180e42411: xor rdi, rsi
    rdi = v3293;

    // 0x180e42418: mov rcx, rdi
    rcx = v3304;

    // 0x180e4241f: mov r8, rdi
    r8 = v3304;

    // 0x180e4244a: mov rdi, r11
    rdi = v2866;

    // 0x180e42462: sub rdx, r10
    rdx = t5;

    // 0x180e42465: mov r12, rdx
    r12 = v3395;

    // 0x180e42483: mov rdx, r9
    rdx = v3099;

    // 0x180e42486: mov r14, r9
    r14 = v3099;

    // 0x180e4249a: mov rcx, r9
    rcx = v3099;

    // 0x180e424b3: sub r9, rdx
    r9 = v3485;

    // 0x180e424d2: mov r9, rdx
    r9 = v3446;

    // 0x180e424d5: mov r13, rdx
    r13 = v3446;

    // 0x180e42500: lea rax, [r8 + r12]
    rax = t6;

    // 0x180e42504: imul rax, rcx
    rax = v3646;

    // 0x180e42508: add r8, qword ptr [rbp - 0x10]
    r8 = t7;

    // 0x180e4250c: sub r8, rax
    r8 = t8;

    // 0x180e4250f: add rsi, r10
    rsi = t9;

    // 0x180e42512: add rsi, rax
    rsi = t10;

    // 0x180e4251a: add rsi, r8
    rsi = v3676;

    // 0x180e4252f: mov rax, rdi
    rax = v3698;

    // 0x180e4253f: add rcx, rdi
    rcx = v3720;

    // 0x180e4255c: mov r12, rdx
    r12 = v3446;

    // 0x180e42562: mov rsi, r12
    rsi = v3778;

    // 0x180e42569: mov r8, rsi
    r8 = v3787;

    // 0x180e4256c: sub r8, r12
    r8 = v3794;

    // 0x180e4256f: sub r8, r12
    r8 = v3796;

    // 0x180e42572: mov rdx, r11
    rdx = v3459;

    // 0x180e42579: mov rcx, r11
    rcx = v3459;

    // 0x180e4257c: sub rcx, rdx
    rcx = v3821;

    // 0x180e4257f: sub rcx, rdx
    rcx = v3823;

    // 0x180e42582: mov rax, rcx
    rax = v3831;

    // 0x180e42589: sub rsi, r12
    rsi = v3787;

    // 0x180e4258c: mov rbx, rsi
    rbx = v3848;

    // 0x180e42593: add rbx, r8
    rbx = v3804;

    // 0x180e42596: mov r15, rbx
    r15 = v3865;

    // 0x180e42599: add rbx, rax
    rbx = v3841;

    // 0x180e4259f: mov r9, r10
    r9 = v3883;

    // 0x180e425a6: sub r9, r10
    r9 = v3892;

    // 0x180e425a9: sub r9, r10
    r9 = v3899;

    // 0x180e425ac: sub r11, rdx
    r11 = v3459;

    // 0x180e425ba: sub rax, r14
    rax = v3934;

    // 0x180e425bd: add r11, rsi
    r11 = v3848;

    // 0x180e425c4: add r11, rsi
    r11 = v3952;

    // 0x180e425cb: add r11, rcx
    r11 = v3967;

    // 0x180e425ce: add r11, r9
    r11 = v3907;

    // 0x180e425d1: mov rcx, r13
    rcx = v3560;

    // 0x180e425de: sub r11, rcx
    r11 = v3982;

    // 0x180e425eb: mov r14, rdi
    r14 = v3767;

    // 0x180e42602: mov rcx, rbx
    rcx = v3875;

    // 0x180e4260e: add rbx, r9
    rbx = v4055;

    // 0x180e42631: mov rsi, rdx
    rsi = v3814;

    // 0x180e42646: add rsi, r12
    rsi = v4129;

    // 0x180e426a6: or r11, rcx
    r11 = v4048;

    // 0x180e426b3: mov r15, r11
    r15 = v4346;

    // 0x180e426b6: xor r15, rdi
    r15 = v4353;

    // 0x180e426bd: mov rcx, r15
    rcx = v4364;

    // 0x180e426c4: mov rax, r15
    rax = v4364;

    // 0x180e426cb: shr rax, cl
    rax = v4379;

    // 0x180e426d8: mov rdx, r11
    rdx = v4346;

    // 0x180e426db: xor rdx, r10
    rdx = v4393;

    // 0x180e426e2: mov rcx, rdx
    rcx = v4404;

    // 0x180e426e9: mov r8, rdx
    r8 = v4404;

    // 0x180e4271b: mov rdi, r11
    rdi = v4346;

    // 0x180e4271e: xor rdi, rax
    rdi = v4471;

    // 0x180e42725: mov rcx, rdi
    rcx = v4482;

    // 0x180e4272c: mov r10, rdi
    r10 = v4482;

    // 0x180e4275a: xor r11, rdx
    r11 = v4545;

    // 0x180e42761: mov rcx, r11
    rcx = v4554;

    // 0x180e42768: mov rdi, r11
    rdi = v4554;

    // 0x180e4276f: shr rdi, cl
    rdi = v4569;

    // 0x180e427a0: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3633;

    // 0x180e427af: imul rax, r13
    rax = v4016;

    // 0x180e427b3: mov rsi, rax
    rsi = v4668;

    // 0x180e427c4: mov r10, qword ptr [rbp - 0x20]
    r10 = v2866;

    // 0x180e427cb: mov r11, qword ptr [rbp - 0x18]
    r11 = v3395;

    // 0x180e427cf: sub r11, r8
    r11 = t11;

    // 0x180e427dc: add r11, rcx
    r11 = t12;

    // 0x180e427df: mov rax, r9
    rax = v4655;

    // 0x180e427e2: imul rax, r11
    rax = v4708;

    // 0x180e427e6: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2923;

    // 0x180e427ea: sub rdi, rax
    rdi = t13;

    // 0x180e427ed: sub rdi, r8
    rdi = t14;

    // 0x180e427f0: add rdi, rcx
    rdi = t15;

    // 0x180e42800: mov rbx, qword ptr [rbp - 8]
    rbx = v2908;

    // 0x180e42827: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2838;

    // 0x180e42832: sub rcx, rdx
    rcx = t16;

    // 0x180e42835: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3058;

    // 0x180e42849: add rdx, r11
    rdx = v4708;

    // 0x180e4284c: sub rdx, rdi
    rdx = v4856;

    // 0x180e4284f: sub rdx, rax
    rdx = t17;

    // 0x180e42852: add r8, qword ptr [rbp - 0x58]
    r8 = t18;

    // 0x180e42856: add r8, rax
    r8 = t19;

    // 0x180e42859: add r8, rdi
    r8 = v4888;

    // 0x180e42860: add r8, rdx
    r8 = v4896;

    // 0x180e42871: mov r15, qword ptr [rbp - 0x40]
    r15 = v3084;

    // 0x180e42875: mov rsi, r15
    rsi = v4929;

    // 0x180e4287f: mov rcx, rsi
    rcx = v4940;

    // 0x180e42886: mov rax, rsi
    rax = v4940;

    // 0x180e4289a: mov r8, r15
    r8 = v4929;

    // 0x180e428a4: mov rcx, r8
    rcx = v4980;

    // 0x180e428ab: mov r14, r8
    r14 = v4980;

    // 0x180e428dd: mov rsi, r15
    rsi = v4929;

    // 0x180e428e7: mov rcx, rsi
    rcx = v5058;

    // 0x180e428ee: mov rdi, rsi
    rdi = v5058;

    // 0x180e42919: mov rdi, r15
    rdi = v4929;

    // 0x180e42923: mov rcx, rdi
    rcx = v5125;

    // 0x180e4292a: mov r8, rdi
    r8 = v5125;

    // 0x180e42958: mov rdi, r9
    rdi = v4655;

    // 0x180e4295b: mov r11, r9
    r11 = v4655;

    // 0x180e4295e: imul r11, rdx
    r11 = v5188;

    // 0x180e42983: imul r9, rdi
    r9 = v5233;

    // 0x180e42998: mov rdi, rdx
    rdi = v5249;

    // 0x180e429b2: mov rax, qword ptr [rbp - 0xe0]
    rax = v3045;

    // 0x180e429b9: mov rbx, rax
    rbx = v5277;

    // 0x180e429bc: xor rbx, r8
    rbx = v5275;

    // 0x180e429c3: mov rcx, rbx
    rcx = v5288;

    // 0x180e429ca: mov r10, rbx
    r10 = v5288;

    // 0x180e429e5: mov r12, rax
    r12 = v5277;

    // 0x180e429e8: xor r12, rbx
    r12 = v5328;

    // 0x180e429ef: mov rcx, r12
    rcx = v5339;

    // 0x180e429f6: mov r8, r12
    r8 = v5339;

    // 0x180e42a21: mov r13, rax
    r13 = v5277;

    // 0x180e42a24: xor r13, r12
    r13 = v5395;

    // 0x180e42a2b: mov rcx, r13
    rcx = v5406;

    // 0x180e42a32: mov r10, r13
    r10 = v5406;

    // 0x180e42a50: xor rax, r12
    rax = v5453;

    // 0x180e42a57: mov rcx, rax
    rcx = v5462;

    // 0x180e42a5e: mov r13, rax
    r13 = v5462;

    // 0x180e42a9d: mov rsi, rax
    rsi = v5552;

    // 0x180e42ab5: mov rcx, r15
    rcx = v5581;

    // 0x180e42abc: mov rdx, r15
    rdx = v5581;

    // 0x180e42acd: mov rax, qword ptr [rbp - 0xf0]
    rax = v3071;

    // 0x180e42ae6: mov r10, rax
    r10 = v5630;

    // 0x180e42ae9: mov r15, rax
    r15 = v5630;

    // 0x180e42af3: mov rcx, r10
    rcx = v5651;

    // 0x180e42afa: mov rax, r10
    rax = v5651;

    // 0x180e42b1c: mov r14, r15
    r14 = v5642;

    // 0x180e42b26: mov rcx, r14
    rcx = v5720;

    // 0x180e42b2d: mov r10, r14
    r10 = v5720;

    // 0x180e42b34: shr r10, cl
    r10 = v5735;

    // 0x180e42b58: mov r8, r15
    r8 = v5642;

    // 0x180e42b5b: mov r13, r15
    r13 = v5642;

    // 0x180e42b65: mov rcx, r8
    rcx = v5789;

    // 0x180e42b6c: mov r15, r8
    r15 = v5789;

    // 0x180e42b8d: sub r9, rdi
    r9 = v5235;

    // 0x180e42ba4: mov rdx, qword ptr [rbp - 0x20]
    rdx = v2866;

    // 0x180e42bab: mov rbx, qword ptr [rbp - 0x68]
    rbx = v4804;

    // 0x180e42bb2: sub r9, rax
    r9 = v5845;

    // 0x180e42bdf: mov r12, r13
    r12 = v5780;

    // 0x180e42be2: mov rsi, r13
    rsi = v5780;

    // 0x180e42bf3: mov rcx, r12
    rcx = v5956;

    // 0x180e42bfa: mov r13, r12
    r13 = v5956;

    // 0x180e42c20: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3767;

    // 0x180e42c27: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4668;

    // 0x180e42c2f: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4768;

    // 0x180e42c45: mov r15, qword ptr [rbp - 0x70]
    r15 = v4908;

    // 0x180e42c5a: mov r12, rsi
    r12 = v5936;

    // 0x180e42c64: mov rcx, r12
    rcx = v6067;

    // 0x180e42c6b: mov rsi, r12
    rsi = v6067;

    // 0x180e42c96: sub r9, r8
    r9 = v5888;

    // 0x180e42cad: mov rbx, rdx
    rbx = v6098;

    // 0x180e42cb4: sub r9, rcx
    r9 = v6143;

    // 0x180e42ccb: add r11, qword ptr [rbp - 0x100]
    r11 = v6204;

    // 0x180e42cd2: add r11, rax
    r11 = v6212;

    // 0x180e42cd5: add r11, r8
    r11 = v6220;

    // 0x180e42cd8: add r11, rcx
    r11 = v6228;

    // 0x180e42cf0: add rax, r10
    rax = v6246;

    // 0x180e42cf3: mov r9, rax
    r9 = v6260;

    // 0x180e42d04: mov rax, rdx
    rax = v6281;

    // 0x180e42d07: or rax, rcx
    rax = v6283;

    // 0x180e42d0d: add rax, rdx
    rax = v6294;

    // 0x180e42d16: add rdx, rcx
    rdx = v6283;

    // 0x180e42d39: or rax, rsi
    rax = v6359;

    // 0x180e42d3f: mov rsi, rdx
    rsi = v6382;

    // 0x180e42d42: or rsi, rcx
    rsi = v6283;

    // 0x180e42d45: add rcx, rdx
    rcx = v6283;

    // 0x180e42d54: add rdx, rsi
    rdx = v6401;

    // 0x180e42d6b: or rdx, rdi
    rdx = v6458;

    // 0x180e42d78: mov rsi, r13
    rsi = v6052;

    // 0x180e42d7b: xor rsi, r8
    rsi = v6479;

    // 0x180e42d82: mov rcx, rsi
    rcx = v6490;

    // 0x180e42d89: mov rdi, rsi
    rdi = v6490;

    // 0x180e42da0: mov r14, r13
    r14 = v6052;

    // 0x180e42da3: xor r14, r10
    r14 = v6526;

    // 0x180e42daa: mov rcx, r14
    rcx = v6537;

    // 0x180e42db1: mov rsi, r14
    rsi = v6537;

    // 0x180e42dd3: mov r10, r13
    r10 = v6052;

    // 0x180e42dd6: xor r10, r8
    r10 = v6588;

    // 0x180e42ddd: mov rcx, r10
    rcx = v6599;

    // 0x180e42de4: mov r14, r10
    r14 = v6599;

    // 0x180e42e1f: mov r10, r13
    r10 = v6052;

    // 0x180e42e22: xor r10, r8
    r10 = v6671;

    // 0x180e42e29: mov rcx, r10
    rcx = v6682;

    // 0x180e42e30: mov r14, r10
    r14 = v6682;

    // 0x180e42e51: sub rdx, rax
    rdx = v6472;

    // 0x180e42e6b: add rdx, rax
    rdx = v6375;

    // 0x180e42e78: mov rcx, qword ptr [rbp - 0x98]
    rcx = v2851;

    // 0x180e42e7f: imul rax, rcx
    rax = t20;

    // 0x180e42e83: sub rax, rdx
    rax = v6798;

    // 0x180e42e86: mov r11, qword ptr [rbp - 0xd8]
    r11 = v3633;

    // 0x180e42e8d: imul rax, r11
    rax = v6802;

    // 0x180e42e91: sub rcx, rdx
    rcx = v6796;

    // 0x180e42e94: sub rcx, rax
    rcx = t21;

    // 0x180e42e97: mov rsi, rcx
    rsi = v6824;

    // 0x180e42e9a: add rax, rdx
    rax = v6812;

    // 0x180e42e9d: or rbx, qword ptr [rbp - 0x38]
    rbx = v5906;

    // 0x180e42ea8: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5200;

    // 0x180e42eac: or rcx, qword ptr [rbp - 8]
    rcx = v5552;

    // 0x180e42eb0: or rcx, rbx
    rcx = v6842;

    // 0x180e42eb3: mov rdi, rcx
    rdi = v6869;

    // 0x180e42eb6: or rdi, r12
    rdi = v6254;

    // 0x180e42ebd: add rax, rsi
    rax = v6834;

    // 0x180e42ec0: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2673;

    // 0x180e42ece: mov r9, rdx
    r9 = v6897;

    // 0x180e42ef5: lea r8, [rsi + r13]
    r8 = v6945;

    // 0x180e42ef9: mov r10, r8
    r10 = v6947;

    // 0x180e42efc: sub r8, rdx
    r8 = v6947;

    // 0x180e42f02: mov rdx, r13
    rdx = v6052;

    // 0x180e42f34: mov r8, qword ptr [rbp - 0x138]
    r8 = v2993;

    // 0x180e42f3b: sub r8, rdx
    r8 = t22;

    // 0x180e42f3e: mov r10, r11
    r10 = v6810;

    // 0x180e42f41: mov rsi, r11
    rsi = v6810;

    // 0x180e42f44: or rsi, rcx
    rsi = v7073;

    // 0x180e42f47: imul rsi, r8
    rsi = v7063;

    // 0x180e42f4b: mov r8, qword ptr [rbp - 0x60]
    r8 = v2838;

    // 0x180e42f4f: sub r8, rdx
    r8 = t23;

    // 0x180e42f52: add rdx, rsi
    rdx = t24;

    // 0x180e42f55: sub r8, rsi
    r8 = t25;

    // 0x180e42f60: add r8, rdx
    r8 = v7096;

    // 0x180e42f63: mov r11, r9
    r11 = v6921;

    // 0x180e42f6a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v4139;

    // 0x180e42f71: mov rsi, qword ptr [rbp - 0x110]
    rsi = v4129;

    // 0x180e42f78: add rdx, rsi
    rdx = v7150;

    // 0x180e42f89: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v4218;

    // 0x180e42f9a: or rsi, rdx
    rsi = v7168;

    // 0x180e42f9d: mov r9, qword ptr [rbp - 0x120]
    r9 = v4290;

    // 0x180e42fa8: add r9, qword ptr [rbp - 0x128]
    r9 = v4193;

    // 0x180e42faf: mov r15, rsi
    r15 = v7200;

    // 0x180e42fbc: mov rbx, rsi
    rbx = v7200;

    // 0x180e42fc6: mov r14, qword ptr [rbp - 0x30]
    r14 = v6764;

    // 0x180e42fca: imul r9, r14
    r9 = v7245;

    // 0x180e42fd8: mov r8, qword ptr [rbp - 0x140]
    r8 = v3006;

    // 0x180e42fdf: imul rdx, r8
    rdx = t26;

    // 0x180e42fe3: mov rsi, r15
    rsi = v7226;

    // 0x180e42fe9: add rdx, rsi
    rdx = t27;

    // 0x180e42fec: imul rdx, r10
    rdx = v7290;

    // 0x180e42ff0: mov r15, r10
    r15 = v7071;

    // 0x180e42ff3: add r8, rsi
    r8 = t28;

    // 0x180e42ff6: sub r8, rdx
    r8 = t29;

    // 0x180e43007: mov r10, qword ptr [rbp - 0x20]
    r10 = v2866;

    // 0x180e43011: sub rcx, rdx
    rcx = t30;

    // 0x180e43014: sub rcx, r8
    rcx = v7343;

    // 0x180e43021: add rsi, rcx
    rsi = t31;

    // 0x180e43027: add r9, rdx
    r9 = t32;

    // 0x180e4302a: add r9, r8
    r9 = v7377;

    // 0x180e43031: add r9, rsi
    r9 = v7385;

    // 0x180e43045: mov rcx, r10
    rcx = v7326;

    // 0x180e43051: mov r9, qword ptr [rbp - 0x80]
    r9 = v6035;

    // 0x180e43058: mov r8, qword ptr [rbp - 0x48]
    r8 = v3698;

    // 0x180e4305f: sub r8, r9
    r8 = v7453;

    // 0x180e43066: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3019;

    // 0x180e4306d: sub rsi, r9
    rsi = v7472;

    // 0x180e43074: sub rsi, r8
    rsi = v7474;

    // 0x180e43077: mov r9, r15
    r9 = v7302;

    // 0x180e4307a: or rdi, r15
    rdi = v7302;

    // 0x180e4307d: imul rsi, rdi
    rsi = v7484;

    // 0x180e43081: add rsi, rcx
    rsi = v7501;

    // 0x180e4309b: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3032;

    // 0x180e430a2: imul rsi, rcx
    rsi = t33;

    // 0x180e430a6: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3058;

    // 0x180e430aa: sub rcx, rdi
    rcx = t34;

    // 0x180e430b3: mov r12, qword ptr [rbp - 8]
    r12 = v5552;

    // 0x180e430b7: or rax, r12
    rax = v7551;

    // 0x180e430ba: imul rax, rcx
    rax = v7541;

    // 0x180e430be: sub rsi, rdi
    rsi = t35;

    // 0x180e430c1: add rdi, rax
    rdi = t36;

    // 0x180e430c4: sub rsi, rax
    rsi = t37;

    // 0x180e430c7: sub rcx, rax
    rcx = t38;

    // 0x180e430ca: mov r13, qword ptr [rbp - 0x38]
    r13 = v5906;

    // 0x180e430d2: add rdi, rsi
    rdi = v7579;

    // 0x180e430d9: sub rcx, rsi
    rcx = v7595;

    // 0x180e430dc: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2825;

    // 0x180e430e3: mov rax, qword ptr [rbp - 0x58]
    rax = v2864;

    // 0x180e430e7: sub rax, rsi
    rax = t39;

    // 0x180e430ea: add rax, rdx
    rax = t40;

    // 0x180e430f7: add r11, rax
    r11 = t41;

    // 0x180e430fa: mov rax, rsi
    rax = v7636;

    // 0x180e43100: mov r8, qword ptr [rbp - 0x18]
    r8 = v5200;

    // 0x180e43108: mov rdx, rax
    rdx = v7668;

    // 0x180e4310b: sub rdx, r11
    rdx = v7682;

    // 0x180e4311f: mov rdi, rdx
    rdi = v7684;

    // 0x180e43122: sub rdi, rsi
    rdi = v7706;

    // 0x180e43125: mov r10, rsi
    r10 = v7702;

    // 0x180e43148: sub rdx, r10
    rdx = v7739;

    // 0x180e4314b: sub rdx, rsi
    rdx = v7762;

    // 0x180e4315b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2960;

    // 0x180e43176: sub rax, rdx
    rax = v7790;

    // 0x180e43179: add rsi, rdx
    rsi = v7788;

    // 0x180e43195: sub rax, rdx
    rax = v7812;

    // 0x180e431a5: mov rdi, rdx
    rdi = v7874;

    // 0x180e431a8: mov rax, qword ptr [rbp - 0x90]
    rax = v6116;

    // 0x180e431d2: imul rsi, r9
    rsi = v7908;

    // 0x180e431e7: sub rsi, r14
    rsi = v7916;

    // 0x180e431fb: sub rsi, rbx
    rsi = v7934;

    // 0x180e4320f: mov r12, qword ptr [rbp - 0x78]
    r12 = v6098;

    // 0x180e43246: sub rsi, r10
    rsi = v7956;

    // 0x180e4325a: mov r15, qword ptr [rbp - 0x68]
    r15 = v6254;

    // 0x180e4325e: or r12, r15
    r12 = v8064;

    // 0x180e43265: add rcx, qword ptr [rbp - 0x28]
    rcx = v7609;

    // 0x180e43269: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x180e43277: mov r13, qword ptr [rbp - 0x148]
    r13 = v3560;

    // 0x180e4327e: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v7200;

    // 0x180e43288: imul r13, qword ptr [rbp - 0x30]
    r13 = v8102;

    // 0x180e4328d: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5220;

    // 0x180e43291: imul rcx, r9
    rcx = v8114;

    // 0x180e43299: mov rcx, r9
    rcx = v7492;

    // 0x180e4329c: or rcx, qword ptr [rbp - 0x18]
    rcx = v8131;

    // 0x180e432a0: mov r9, qword ptr [rbp - 0x60]
    r9 = v7226;

    // 0x180e432a7: mov rax, qword ptr [rbp - 0xe0]
    rax = v3045;

    // 0x180e432ae: add rax, r9
    rax = v8142;

    // 0x180e432b5: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3071;

    // 0x180e432bc: add rdx, r9
    rdx = v8164;

    // 0x180e432bf: sub rdx, rcx
    rdx = v8166;

    // 0x180e432c7: sub rax, rcx
    rax = v8152;

    // 0x180e432ca: sub rax, rdx
    rax = v8186;

    // 0x180e432d5: add r9, qword ptr [rbp - 0x70]
    r9 = v6052;

    // 0x180e432d9: sub r9, rcx
    r9 = v8206;

    // 0x180e432dc: add rcx, rdi
    rcx = v8100;

    // 0x180e432e2: sub r9, rax
    r9 = v8214;

    // 0x180e432e5: sub r9, rdx
    r9 = v8238;

    // 0x180e432e8: add rcx, rdx
    rcx = v8182;

    // 0x180e432eb: add rcx, rax
    rcx = v8202;

    // 0x180e432f2: add rcx, r9
    rcx = v8270;

    // 0x180e432f5: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x180e43304: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2825;

    // 0x180e4330b: add r11, rdi
    r11 = v8295;

    // 0x180e4330e: add r11, qword ptr [rbp - 0x20]
    r11 = v8297;

    // 0x180e43312: add r11, qword ptr [rbp - 0x58]
    r11 = v8305;

    // 0x180e43323: add rcx, qword ptr [rbp - 0xa0]
    rcx = v8323;

    // 0x180e43332: mov rcx, qword ptr [rbp - 0x50]
    rcx = v7820;

    // 0x180e43339: add rcx, qword ptr [rbp - 0x48]
    rcx = v8352;

    // 0x180e4333d: mov rax, rcx
    rax = v8360;

    // 0x180e4334d: add rcx, qword ptr [rbp - 0xa8]
    rcx = v8372;

    // 0x180e43366: add rcx, qword ptr [rbp - 0xb0]
    rcx = v8399;

    // 0x180e43375: mov rax, qword ptr [rbp - 0x40]
    rax = v5680;

    // 0x180e43389: add rcx, qword ptr [rbp - 0x38]
    rcx = v8432;

    // 0x180e43395: sub rsi, r8
    rsi = v8042;

    // 0x180e433a9: mov rax, qword ptr [rbp - 0x10]
    rax = v8116;

    // 0x180e433b4: add rax, r14
    rax = v8483;

    // 0x180e433b7: add rax, rbx
    rax = v8491;

    // 0x180e433ba: add rax, r10
    rax = v8499;

    // 0x180e433bd: add rax, r8
    rax = v8507;

    // 0x180e433c0: add rax, rcx
    rax = v8515;

    // 0x180e433ca: mov rcx, rax
    rcx = v8531;

    // 0x180e433e1: pop rbp
    rbp = v2057;

    // 0x180c43297: mov rbp, rsp
    rbp = v8564;

    // 0x180c432a1: mov rax, qword ptr [r12]
    rax = v6268;

    // 0x180c432a9: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180c432b2: mov rax, qword ptr [r12 + 0x38]
    rax = v6889;

    // 0x180c432bb: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x180c432c3: mov r11, qword ptr [r12 + 0x198]
    r11 = v8331;

    // 0x180c432ea: mov rax, rcx
    rax = v8655;

    // 0x180c4330c: mov rcx, r8
    rcx = v8689;

    // 0x180c4330f: sub rcx, r15
    rcx = t42;

    // 0x180c43312: mov rsi, rcx
    rsi = v8693;

    // 0x180c43315: sub rsi, rdx
    rsi = t43;

    // 0x180c43322: add rdi, rsi
    rdi = t44;

    // 0x180c43325: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x180c43335: add rdx, r15
    rdx = t45;

    // 0x180c43338: add rdx, rdi
    rdx = v8738;

    // 0x180c43345: mov rdi, r11
    rdi = v8627;

    // 0x180c43353: mov rsi, qword ptr [r12 + 0x78]
    rsi = v7127;

    // 0x180c4335c: mov rsi, qword ptr [r12 + 0x80]
    rsi = v7397;

    // 0x180c43368: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v7505;

    // 0x180c43377: mov rsi, qword ptr [r12 + 0x120]
    rsi = v8077;

    // 0x180c43383: mov rsi, qword ptr [r12 + 0x170]
    rsi = v8274;

    // 0x180c433ad: mov rsi, rcx
    rsi = v8693;

    // 0x180c433b0: sub rsi, rdx
    rsi = t46;

    // 0x180c433bd: add r11, rsi
    r11 = t47;

    // 0x180c433de: imul r11, r9
    r11 = v8874;

    // 0x180c433e2: add rdx, r15
    rdx = t48;

    // 0x180c433ec: add rdx, r11
    rdx = t49;

    // 0x180c433f9: mov rdx, qword ptr [rsi + rdx]
    rdx = v2960;

    // 0x180c4340d: imul rsi, r9
    rsi = v8954;

    // 0x180c43416: mov rax, rdi
    rax = v8756;

    // 0x180c4344a: mov r11, r8
    r11 = v9024;

    // 0x180c4345a: mov rbx, rdx
    rbx = v8942;

    // 0x180c43463: mov rdi, rdx
    rdi = v8942;

    // 0x180c4346a: mov r14, rdx
    r14 = v8942;

    // 0x180c434a5: sub rcx, rdi
    rcx = t50;

    // 0x180c434b2: add r8, rcx
    r8 = t51;

    // 0x180c434b5: imul r8, r9
    r8 = v9176;

    // 0x180c434b9: add rdi, r15
    rdi = t52;

    // 0x180c434bc: add rdi, r8
    rdi = t53;

    // 0x180c434cd: mov r15, qword ptr [rbp - 0x70]
    r15 = v8840;

    // 0x180c434d1: mov r10, r15
    r10 = v9217;

    // 0x180c434d4: xor r10, r8
    r10 = v9215;

    // 0x180c434db: mov rcx, r10
    rcx = v9228;

    // 0x180c434e2: mov rdi, r10
    rdi = v9228;

    // 0x180c434f9: mov r14, r15
    r14 = v9217;

    // 0x180c434fc: xor r14, r11
    r14 = v9264;

    // 0x180c43503: mov rcx, r14
    rcx = v9275;

    // 0x180c4350a: mov r10, r14
    r10 = v9275;

    // 0x180c4352c: mov r14, r15
    r14 = v9217;

    // 0x180c4352f: mov rax, r15
    rax = v9217;

    // 0x180c43532: xor r14, r11
    r14 = v9326;

    // 0x180c43539: mov rcx, r14
    rcx = v9339;

    // 0x180c43540: mov r15, r14
    r15 = v9339;

    // 0x180c43578: mov r14, rax
    r14 = v9330;

    // 0x180c4357b: xor r14, r10
    r14 = v9405;

    // 0x180c43582: mov rcx, r14
    rcx = v9416;

    // 0x180c43589: mov r15, r14
    r15 = v9416;

    // 0x180c435be: mov r14, rax
    r14 = v9330;

    // 0x180c435c1: xor r14, r11
    r14 = v9488;

    // 0x180c435c8: mov rcx, r14
    rcx = v9499;

    // 0x180c435cf: mov r15, r14
    r15 = v9499;

    // 0x180c43609: mov rdi, rdx
    rdi = v8942;

    // 0x180c43613: mov rcx, rdi
    rcx = v9589;

    // 0x180c4361a: mov r10, rdi
    r10 = v9589;

    // 0x180c43631: mov r15, rdx
    r15 = v8942;

    // 0x180c4363b: mov rcx, r15
    rcx = v9636;

    // 0x180c43642: mov rdi, r15
    rdi = v9636;

    // 0x180c43664: mov r14, rdx
    r14 = v8942;

    // 0x180c4366e: mov rcx, r14
    rcx = v9698;

    // 0x180c43675: mov r15, r14
    r15 = v9698;

    // 0x180c436a7: mov rax, qword ptr [rbp - 0x38]
    rax = v8756;

    // 0x180c436bc: sub r10, r8
    r10 = v9787;

    // 0x180c436d4: mov r15, rdx
    r15 = v8942;

    // 0x180c436de: mov rcx, r15
    rcx = v9821;

    // 0x180c436ec: mov r12, r15
    r12 = v9821;

    // 0x180c43700: mov rax, qword ptr [rbp - 0x80]
    rax = v9139;

    // 0x180c43727: mov r11, rax
    r11 = v9918;

    // 0x180c4373b: mov rcx, rdx
    rcx = v9931;

    // 0x180c43742: mov r9, rdx
    r9 = v9931;

    // 0x180c43768: add r10, r8
    r10 = v9763;

    // 0x180c4376b: mov rax, r9
    rax = v9991;

    // 0x180c4376e: sub rax, r10
    rax = v10017;

    // 0x180c43782: add rbx, r10
    rbx = v10009;

    // 0x180c4378f: mov rax, qword ptr [rbp - 0x60]
    rax = v8825;

    // 0x180c43793: mov rdi, rax
    rdi = v10051;

    // 0x180c43796: xor rdi, rsi
    rdi = v10049;

    // 0x180c4379d: mov rcx, rdi
    rcx = v10062;

    // 0x180c437a4: mov rdx, rdi
    rdx = v10062;

    // 0x180c437b8: mov r11, rax
    r11 = v10051;

    // 0x180c437bb: mov r9, rax
    r9 = v10051;

    // 0x180c437be: xor r11, r10
    r11 = v10091;

    // 0x180c437c5: mov rcx, r11
    rcx = v10104;

    // 0x180c437cc: mov rax, r11
    rax = v10104;

    // 0x180c437fe: mov rdi, r9
    rdi = v10095;

    // 0x180c43801: xor rdi, rdx
    rdi = v10171;

    // 0x180c43808: mov rcx, rdi
    rcx = v10182;

    // 0x180c4380f: mov r10, rdi
    r10 = v10182;

    // 0x180c43830: mov r14, qword ptr [rbp - 0x38]
    r14 = v8756;

    // 0x180c43848: sub r15, rbx
    r15 = v10251;

    // 0x180c43869: mov rdi, r9
    rdi = v10095;

    // 0x180c4386c: xor rdi, rsi
    rdi = v10287;

    // 0x180c43873: mov rcx, rdi
    rcx = v10298;

    // 0x180c4387a: mov r10, rdi
    r10 = v10298;

    // 0x180c438a4: mov r12, rsi
    r12 = v10369;

    // 0x180c438b1: mov rdi, r9
    rdi = v10095;

    // 0x180c438b4: xor rdi, rsi
    rdi = v10373;

    // 0x180c438bb: mov rcx, rdi
    rcx = v10384;

    // 0x180c438c2: mov r10, rdi
    r10 = v10384;

    // 0x180c438e3: sub r10, rbx
    r10 = v10444;

    // 0x180c438e6: sub r10, r15
    r10 = v10451;

    // 0x180c43918: mov r11, qword ptr [rbp - 0x18]
    r11 = v8599;

    // 0x180c4391c: mov rdx, r11
    rdx = v10502;

    // 0x180c4391f: xor rdx, rsi
    rdx = t54;

    // 0x180c43922: imul rdx, rsi
    rdx = t55;

    // 0x180c43926: mov rcx, rdx
    rcx = v10513;

    // 0x180c43929: shr rcx, 0x3c
    rcx = t56;

    // 0x180c4392d: mov rax, rdx
    rax = v10513;

    // 0x180c43930: shr rax, 0x20
    rax = t57;

    // 0x180c43934: shr rax, cl
    rax = t58;

    // 0x180c43937: xor rax, rdx
    rax = t59;

    // 0x180c43944: mov r10, r11
    r10 = v10502;

    // 0x180c43947: xor r10, rdi
    r10 = t60;

    // 0x180c4394a: imul r10, rdi
    r10 = t61;

    // 0x180c4394e: mov rcx, r10
    rcx = v10560;

    // 0x180c43951: shr rcx, 0x3c
    rcx = t62;

    // 0x180c43955: mov r8, r10
    r8 = v10560;

    // 0x180c43958: shr r8, 0x20
    r8 = t63;

    // 0x180c4395c: shr r8, cl
    r8 = t64;

    // 0x180c4395f: imul rax, rsi
    rax = t65;

    // 0x180c43963: xor r8, r10
    r8 = t66;

    // 0x180c43966: imul r8, rdi
    r8 = t67;

    // 0x180c4396a: xor rax, r8
    rax = t68;

    // 0x180c43977: mov rdi, r11
    rdi = v10502;

    // 0x180c4397a: xor rdi, rsi
    rdi = t69;

    // 0x180c4397d: imul rdi, rsi
    rdi = t70;

    // 0x180c43981: mov rcx, rdi
    rcx = v10622;

    // 0x180c43984: shr rcx, 0x3c
    rcx = t71;

    // 0x180c43988: mov r10, rdi
    r10 = v10622;

    // 0x180c4398b: shr r10, 0x20
    r10 = t72;

    // 0x180c4398f: shr r10, cl
    r10 = t73;

    // 0x180c4399c: xor rcx, rax
    rcx = t74;

    // 0x180c4399f: xor r10, rdi
    r10 = t75;

    // 0x180c439a2: imul r10, rsi
    r10 = t76;

    // 0x180c439a6: xor r10, r8
    r10 = t77;

    // 0x180c439b3: xor rax, r10
    rax = t78;

    // 0x180c439b6: or rax, rcx
    rax = t79;

    // 0x180c439c3: mov rdi, r11
    rdi = v10502;

    // 0x180c439c6: xor rdi, rsi
    rdi = t80;

    // 0x180c439c9: imul rdi, rsi
    rdi = t81;

    // 0x180c439cd: mov rcx, rdi
    rcx = v10705;

    // 0x180c439d0: shr rcx, 0x3c
    rcx = t82;

    // 0x180c439d4: mov r10, rdi
    r10 = v10705;

    // 0x180c439d7: shr r10, 0x20
    r10 = t83;

    // 0x180c439db: shr r10, cl
    r10 = t84;

    // 0x180c439de: xor r10, rdi
    r10 = t85;

    // 0x180c439e1: imul r10, rsi
    r10 = t86;

    // 0x180c439e5: xor r10, r8
    r10 = t87;

    // 0x180c439f2: xor rcx, r10
    rcx = t88;

    // 0x180c439ff: add rsi, rbx
    rsi = v10041;

    // 0x180c43a0c: sub rdi, rsi
    rdi = v10780;

    // 0x180c43a21: or rcx, rax
    rcx = t89;

    // 0x180c43a24: sete r10b
    r10 = t90;

    // 0x180c43a35: mov rcx, qword ptr [rbp - 8]
    rcx = v9196;

    // 0x180c43a39: mov rdx, qword ptr [rax + rcx]
    rdx = v9863;

    // 0x180c43a47: mov rax, qword ptr [rbp - 0x40]
    rax = v8786;

    // 0x180c43a4b: imul rax, rcx
    rax = t91;

    // 0x180c43a4f: add rdx, rax
    rdx = t92;

    // 0x180c43a56: mov r10, r11
    r10 = v10502;

    // 0x180c43a59: add rax, r11
    rax = t93;

    // 0x180c43a6a: xor r10, r11
    r10 = t94;

    // 0x180c43a6d: imul r10, r11
    r10 = t95;

    // 0x180c43a71: mov rcx, r10
    rcx = v10893;

    // 0x180c43a74: shr rcx, 0x3c
    rcx = t96;

    // 0x180c43a78: mov rax, r10
    rax = v10893;

    // 0x180c43a7b: shr rax, 0x20
    rax = t97;

    // 0x180c43a7f: shr rax, cl
    rax = t98;

    // 0x180c43a82: xor rax, r10
    rax = t99;

    // 0x180c43a85: imul rax, r11
    rax = t100;

    // 0x180c43a89: xor rax, r8
    rax = t101;

    // 0x180c43a8c: mov rcx, rax
    rcx = v10933;

    // 0x180c43a8f: sub rcx, rbx
    rcx = v10940;

    // 0x180c43a92: sub rcx, r15
    rcx = v10942;

    // 0x180c43a95: sub rcx, r9
    rcx = v10950;

    // 0x180c43a98: sub rcx, rdi
    rcx = v10958;

    // 0x180c43aa5: add rdx, rcx
    rdx = t102;

    // 0x180c43aa8: mov r9, qword ptr [rbp - 0x78]
    r9 = v8586;

    // 0x180c43aac: add rsi, r9
    rsi = v10984;

    // 0x180c43aaf: add rsi, rdi
    rsi = v10986;

    // 0x180c43ac3: add rcx, rdx
    rcx = v11004;

    // 0x180c43ad4: mov r12, qword ptr [rbp - 0x20]
    r12 = v8612;

    // 0x180c43ad8: imul rcx, r12
    rcx = t103;

    // 0x180c43adc: mov r10, qword ptr [rbp - 0x58]
    r10 = v9560;

    // 0x180c43ae0: mov rdx, r10
    rdx = v11043;

    // 0x180c43af5: add r8, rcx
    r8 = v11039;

    // 0x180c43b02: mov rcx, r12
    rcx = v11037;

    // 0x180c43b05: imul rcx, rdi
    rcx = t104;

    // 0x180c43b13: mov r11, r14
    r11 = v10238;

    // 0x180c43b19: add rsi, rcx
    rsi = t105;

    // 0x180c43b34: add r15, rsi
    r15 = t106;

    // 0x180c43b44: mov r14, qword ptr [rbp - 0x50]
    r14 = v9962;

    // 0x180c43b5d: sub rsi, rbx
    rsi = v11135;

    // 0x180c43b60: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v10790;

    // 0x180c43b72: sub rax, rbx
    rax = v10933;

    // 0x180c43b75: sub rax, rsi
    rax = v11162;

    // 0x180c43b82: add rsi, rax
    rsi = t107;

    // 0x180c43b90: or r13, rdx
    r13 = v11145;

    // 0x180c43b96: imul rdi, r12
    rdi = t108;

    // 0x180c43b9a: add r15, rcx
    r15 = v11100;

    // 0x180c43b9d: add rdi, rcx
    rdi = v11217;

    // 0x180c43ba0: mov rdx, qword ptr [rbp - 0x68]
    rdx = v9769;

    // 0x180c43ba8: add r8, r15
    r8 = v11057;

    // 0x180c43baf: sub rdi, r15
    rdi = v11229;

    // 0x180c43bb2: mov r8, qword ptr [rbp - 0x28]
    r8 = v8655;

    // 0x180c43bb6: or r8, qword ptr [rbp - 0xc8]
    r8 = v11270;

    // 0x180c43bce: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8773;

    // 0x180c43bd2: sub rsi, r9
    rsi = t109;

    // 0x180c43bdf: add rsi, rcx
    rsi = t110;

    // 0x180c43be2: mov rax, r8
    rax = v11272;

    // 0x180c43be5: or rax, r14
    rax = v11319;

    // 0x180c43be8: mov rbx, r14
    rbx = v11118;

    // 0x180c43beb: imul rax, rsi
    rax = v11311;

    // 0x180c43bef: mov r11, qword ptr [rbp - 0x48]
    r11 = v8812;

    // 0x180c43bf3: sub r11, rax
    r11 = t111;

    // 0x180c43bf6: sub r11, r9
    r11 = t112;

    // 0x180c43bf9: add r11, rcx
    r11 = t113;

    // 0x180c43c0a: mov r14, qword ptr [rbp - 0xb0]
    r14 = v10261;

    // 0x180c43c19: mov r10, qword ptr [rbp - 0x10]
    r10 = v10844;

    // 0x180c43c32: imul rcx, qword ptr [rbp - 0x40]
    rcx = t114;

    // 0x180c43c37: sub rcx, r10
    rcx = v11409;

    // 0x180c43c3a: mov r11, rbx
    r11 = v11328;

    // 0x180c43c41: mov r9, qword ptr [rbp - 8]
    r9 = v10865;

    // 0x180c43c45: sub r9, r10
    r9 = v11427;

    // 0x180c43c48: sub r9, r11
    r9 = v11429;

    // 0x180c43c4b: mov r12, r14
    r12 = v11366;

    // 0x180c43c56: or r8, r14
    r8 = v11272;

    // 0x180c43c63: add r10, r15
    r10 = v11469;

    // 0x180c43c6a: sub r15, r10
    r15 = v11362;

    // 0x180c43c77: add rdx, r15
    rdx = v11491;

    // 0x180c43c7a: mov r14, rbx
    r14 = v11328;

    // 0x180c43c85: sub r15, rdx
    r15 = v11483;

    // 0x180c43c92: add rbx, r15
    rbx = v11526;

    // 0x180c43c99: mov rdx, r12
    rdx = v11445;

    // 0x180c43c9c: mov r9, qword ptr [rbp - 0xa8]
    r9 = v10415;

    // 0x180c43ca3: or rdx, r9
    rdx = v11542;

    // 0x180c43ca6: or rdx, r13
    rdx = v11203;

    // 0x180c43ca9: or rdx, r14
    rdx = v11501;

    // 0x180c43cb0: add rdi, qword ptr [rbp - 0x20]
    rdi = v11243;

    // 0x180c43cb4: mov r12, qword ptr [rbp - 0xb8]
    r12 = v8282;

    // 0x180c43cbb: mov r14, qword ptr [rbp - 0x18]
    r14 = v11016;

    // 0x180c43cc8: mov rdi, qword ptr [rbp - 0x48]
    rdi = v11368;

    // 0x180c43ccc: sub rsi, rdi
    rsi = v11311;

    // 0x180c43cd2: add rax, qword ptr [rbp - 0x28]
    rax = t115;

    // 0x180c43cd6: add rax, rdi
    rax = v11621;

    // 0x180c43ce3: add rdi, rax
    rdi = t116;

    // 0x180c43ce6: or r8, r9
    r8 = v11462;

    // 0x180c43ce9: sub r15, rbx
    r15 = v11518;

    // 0x180c43cf6: add rax, r15
    rax = v11662;

    // 0x180c43cfd: or r9, r13
    r9 = v11203;

    // 0x180c43d04: add rdi, rsi
    rdi = v11639;

    // 0x180c43d16: imul rdi, qword ptr [rbp - 0x40]
    rdi = t117;

    // 0x180c43d1b: add rdi, qword ptr [rbp - 0x10]
    rdi = v11708;

    // 0x180c43d1f: add rdi, r11
    rdi = v11712;

    // 0x180c43d22: sub rcx, r11
    rcx = v11413;

    // 0x180c43d25: mov rsi, qword ptr [rbp - 8]
    rsi = v11447;

    // 0x180c43d29: add rdi, rsi
    rdi = v11720;

    // 0x180c43d2c: sub rcx, rsi
    rcx = v11728;

    // 0x180c43d33: add rcx, rdi
    rcx = v11738;

    // 0x180c43d4c: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8625;

    // 0x180c43d53: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8799;

    // 0x180c43d5a: sub rdi, r9
    rdi = t118;

    // 0x180c43d5d: sub rdi, rsi
    rdi = t119;

    // 0x180c43d60: mov r11, rdi
    r11 = v11798;

    // 0x180c43d6d: add rdi, r11
    rdi = t120;

    // 0x180c43d70: or r8, r13
    r8 = v11647;

    // 0x180c43d73: or r8, qword ptr [rbp - 0x50]
    r8 = v11818;

    // 0x180c43d77: imul r8, rdi
    r8 = v11810;

    // 0x180c43d7b: add rsi, r9
    rsi = t121;

    // 0x180c43d88: add rdi, rsi
    rdi = t122;

    // 0x180c43d8b: add rdi, r8
    rdi = t123;

    // 0x180c43da0: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8840;

    // 0x180c43dc0: mov r11, qword ptr [rbp - 0x58]
    r11 = v9560;

    // 0x180c43dc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v8825;

    // 0x180c43dcc: add r8, r9
    r8 = v11883;

    // 0x180c43dd3: sub r9, r11
    r9 = v11883;

    // 0x180c43dd6: add r9, qword ptr [rbp - 0x80]
    r9 = v9139;

    // 0x180c43ddf: add rdi, r11
    rdi = v11905;

    // 0x180c43de2: sub r8, r11
    r8 = v11897;

    // 0x180c43de5: add rdi, r9
    rdi = v11925;

    // 0x180c43de8: sub r8, r9
    r8 = v11937;

    // 0x180c43def: add r8, rdi
    r8 = v11945;

    // 0x180c43dfa: mov rdi, qword ptr [rbp - 0x78]
    rdi = v8586;

    // 0x180c43dfe: mov rdx, qword ptr [rbp - 0x88]
    rdx = v11120;

    // 0x180c43e05: add rdx, rdi
    rdx = v11984;

    // 0x180c43e08: add rdx, qword ptr [rbp - 0x98]
    rdx = v11988;

    // 0x180c43e0f: mov r8, rdx
    r8 = v11996;

    // 0x180c43e1f: add rdx, qword ptr [rbp - 0x90]
    rdx = v12008;

    // 0x180c43e4a: add rsi, qword ptr [rbp - 0xe0]
    rsi = v8721;

    // 0x180c43e51: sub r15, rax
    r15 = v11654;

    // 0x180c43e5e: add rdx, r15
    rdx = v12080;

    // 0x180c43e65: add r10, rsi
    r10 = v12064;

    // 0x180c43e68: add r10, qword ptr [rbp - 0x30]
    r10 = v12094;

    // 0x180c43e6c: add r10, rbx
    r10 = v12102;

    // 0x180c43e6f: add r10, rax
    r10 = v12110;

    // 0x180c43e72: add r10, rdx
    r10 = v12118;

    // 0x180c43e8d: pop rbp
    rbp = v8559;

    // 0x18066f44a: mov rbp, rsp
    rbp = v12165;

    // 0x18066f454: mov rax, qword ptr [r12 + 0x170]
    rax = v11965;

    // 0x18066f463: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x18066f46b: mov r15, qword ptr [r12 + 0x198]
    r15 = v12016;

    // 0x18066f487: sub rcx, r13
    rcx = t124;

    // 0x18066f492: mov rdx, rcx
    rdx = v12215;

    // 0x18066f495: sub rdx, r10
    rdx = t125;

    // 0x18066f4b9: mov r8, rax
    r8 = v12272;

    // 0x18066f4bc: mov rbx, rax
    rbx = v12272;

    // 0x18066f4bf: xor r8, rdi
    r8 = v12274;

    // 0x18066f4c6: mov rcx, r8
    rcx = v12287;

    // 0x18066f4cd: mov rax, r8
    rax = v12287;

    // 0x18066f4e1: add r14, rdx
    r14 = t126;

    // 0x18066f4f5: mov rdi, rbx
    rdi = v12278;

    // 0x18066f4f8: xor rdi, rdx
    rdi = v12337;

    // 0x18066f4ff: mov rcx, rdi
    rcx = v12348;

    // 0x18066f506: mov r8, rdi
    r8 = v12348;

    // 0x18066f51a: mov r9, r8
    r9 = v12384;

    // 0x18066f534: mov rdi, rbx
    rdi = v12278;

    // 0x18066f537: xor rdi, rax
    rdi = v12406;

    // 0x18066f53e: mov rcx, rdi
    rcx = v12417;

    // 0x18066f545: mov r8, rdi
    r8 = v12417;

    // 0x18066f56f: or rcx, rdx
    rcx = v12399;

    // 0x18066f586: mov rdi, rbx
    rdi = v12278;

    // 0x18066f589: xor rdi, rdx
    rdi = v12511;

    // 0x18066f590: mov rcx, rdi
    rcx = v12522;

    // 0x18066f597: mov r8, rdi
    r8 = v12522;

    // 0x18066f5d0: mov rdi, rbx
    rdi = v12278;

    // 0x18066f5d3: xor rdi, rdx
    rdi = v12598;

    // 0x18066f5da: mov rcx, rdi
    rcx = v12609;

    // 0x18066f5e1: mov r9, rdi
    r9 = v12609;

    // 0x18066f603: mov rdx, rbx
    rdx = v12278;

    // 0x18066f606: xor rdx, rax
    rdx = v12667;

    // 0x18066f60d: mov rcx, rdx
    rcx = v12678;

    // 0x18066f614: mov rdi, rdx
    rdi = v12678;

    // 0x18066f628: mov rax, r9
    rax = v12663;

    // 0x18066f642: mov rdi, rbx
    rdi = v12278;

    // 0x18066f645: xor rdi, rdx
    rdi = v12736;

    // 0x18066f64c: mov rcx, rdi
    rcx = v12747;

    // 0x18066f653: mov r8, rdi
    r8 = v12747;

    // 0x18066f68e: mov r8, rbx
    r8 = v12278;

    // 0x18066f691: xor r8, rdi
    r8 = v12834;

    // 0x18066f698: mov rcx, r8
    rcx = v12845;

    // 0x18066f69f: mov r9, r8
    r9 = v12845;

    // 0x18066f6d2: mov r9, rcx
    r9 = v12933;

    // 0x18066f6e3: mov rdi, rbx
    rdi = v12278;

    // 0x18066f6e6: xor rdi, rdx
    rdi = v12948;

    // 0x18066f6ed: mov rcx, rdi
    rcx = v12959;

    // 0x18066f6f4: mov rax, rdi
    rax = v12959;

    // 0x18066f70f: mov rdi, rbx
    rdi = v12278;

    // 0x18066f712: xor rdi, rdx
    rdi = v12999;

    // 0x18066f719: mov rcx, rdi
    rcx = v13010;

    // 0x18066f720: mov rsi, rdi
    rsi = v13010;

    // 0x18066f73e: mov rdi, rbx
    rdi = v12278;

    // 0x18066f745: xor rdi, rdx
    rdi = v13057;

    // 0x18066f74c: mov rcx, rdi
    rcx = v13079;

    // 0x18066f753: mov r8, rdi
    r8 = v13079;

    // 0x18066f795: mov rdi, rbx
    rdi = v12278;

    // 0x18066f798: xor rdi, rdx
    rdi = v13162;

    // 0x18066f79f: mov rcx, rdi
    rcx = v13173;

    // 0x18066f7a6: mov r8, rdi
    r8 = v13173;

    // 0x18066f7e2: or rcx, r11
    rcx = v13249;

    // 0x18066f7e9: imul r14, rcx
    r14 = v12318;

    // 0x18066f7ff: mov rsi, rdx
    rsi = v13306;

    // 0x18066f813: mov r11, r15
    r11 = v12202;

    // 0x18066f819: sub rcx, r14
    rcx = t127;

    // 0x18066f826: add rdx, rcx
    rdx = t128;

    // 0x18066f829: add r10, r13
    r10 = t129;

    // 0x18066f82c: add r10, r14
    r10 = t130;

    // 0x18066f833: add r10, rdx
    r10 = v13366;

    // 0x18066f852: add rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18066f85e: mov rax, qword ptr [r12]
    rax = v11579;

    // 0x18066f869: mov rax, qword ptr [r12 + 0x38]
    rax = v11569;

    // 0x18066f872: mov rax, qword ptr [r12 + 0x78]
    rax = v11687;

    // 0x18066f87e: mov rax, qword ptr [r12 + 0x80]
    rax = v11758;

    // 0x18066f88d: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x18066f89c: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x18066f8a8: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v11854;

    // 0x18066f8de: mov rax, r11
    rax = v13330;

    // 0x18066f8e4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12215;

    // 0x18066f8e8: mov rcx, rdx
    rcx = v13564;

    // 0x18066f8eb: sub rcx, rsi
    rcx = t131;

    // 0x18066f8f8: add r9, rcx
    r9 = t132;

    // 0x18066f908: mov rcx, rdx
    rcx = v13564;

    // 0x18066f90b: sub rcx, r14
    rcx = t133;

    // 0x18066f918: add r10, rcx
    r10 = t134;

    // 0x18066f925: mov rdx, r15
    rdx = v13551;

    // 0x18066f928: xor rdx, r8
    rdx = v13615;

    // 0x18066f92f: mov rcx, rdx
    rcx = v13626;

    // 0x18066f936: mov rdi, rdx
    rdi = v13626;

    // 0x18066f94d: mov rbx, r15
    rbx = v13551;

    // 0x18066f950: xor rbx, r11
    rbx = v13662;

    // 0x18066f957: mov rcx, rbx
    rcx = v13673;

    // 0x18066f95e: mov rdx, rbx
    rdx = v13673;

    // 0x18066f980: mov r11, r15
    r11 = v13551;

    // 0x18066f983: xor r11, r8
    r11 = v13724;

    // 0x18066f98a: mov rcx, r11
    rcx = v13735;

    // 0x18066f991: mov rbx, r11
    rbx = v13735;

    // 0x18066f9cc: mov r11, r15
    r11 = v13551;

    // 0x18066f9cf: xor r11, r8
    r11 = v13807;

    // 0x18066f9d6: mov rcx, r11
    rcx = v13818;

    // 0x18066f9dd: mov rbx, r11
    rbx = v13818;

    // 0x18066f9fe: mov r13, qword ptr [rbp - 0x40]
    r13 = v13267;

    // 0x18066fa02: imul r9, r13
    r9 = v13578;

    // 0x18066fa0c: mov rdx, r15
    rdx = v13551;

    // 0x18066fa13: mov rdi, r15
    rdi = v13551;

    // 0x18066fa2c: sub r8, r15
    r8 = v13917;

    // 0x18066fa47: mov rdi, r15
    rdi = v13551;

    // 0x18066fa69: sub r14, r9
    r14 = t135;

    // 0x18066fa76: add rdx, r14
    rdx = t136;

    // 0x18066fa82: imul r10, rcx
    r10 = v13607;

    // 0x18066fa86: add rdx, r10
    rdx = t137;

    // 0x18066fa89: add rsi, qword ptr [rbp - 0x48]
    rsi = t138;

    // 0x18066fa8d: add rsi, r9
    rsi = t139;

    // 0x18066fa90: mov r9, qword ptr [rbp - 8]
    r9 = v13306;

    // 0x18066fa98: add rsi, rdx
    rsi = v14120;

    // 0x18066fab3: mov r10, qword ptr [rbp - 0x20]
    r10 = v13510;

    // 0x18066faec: imul rsi, r13
    rsi = v14192;

    // 0x18066fafa: add rcx, rdx
    rcx = v14228;

    // 0x18066fb22: mov rdx, qword ptr [rbp - 0x10]
    rdx = v12933;

    // 0x18066fb2a: mov rax, qword ptr [rbp - 0x18]
    rax = v12215;

    // 0x18066fb2e: add rax, rsi
    rax = t140;

    // 0x18066fb31: imul rdx, rax
    rdx = v14300;

    // 0x18066fb40: mov rsi, rdi
    rsi = v14144;

    // 0x18066fb51: lea rdx, [rdi + rax]
    rdx = v14343;

    // 0x18066fb73: mov rdx, rsi
    rdx = v14390;

    // 0x18066fb92: mov rcx, rax
    rcx = v14423;

    // 0x18066fba6: mov rsi, r14
    rsi = v14452;

    // 0x18066fba9: mov rdi, rcx
    rdi = v14443;

    // 0x18066fbb3: sub r14, rcx
    r14 = v14452;

    // 0x18066fbb6: sub r14, rcx
    r14 = v14474;

    // 0x18066fbc3: mov rcx, r10
    rcx = v14492;

    // 0x18066fbca: mov r9, rcx
    r9 = v14501;

    // 0x18066fbcd: sub rcx, r10
    rcx = v14501;

    // 0x18066fbd0: sub rcx, r10
    rcx = v14510;

    // 0x18066fbda: sub r9, r10
    r9 = v14508;

    // 0x18066fbdd: sub rsi, rdi
    rsi = v14459;

    // 0x18066fbe0: mov r11, r9
    r11 = v14545;

    // 0x18066fbe7: mov r13, r15
    r13 = v13551;

    // 0x18066fbfc: mov rdi, r14
    rdi = v14482;

    // 0x18066fc03: mov rax, rsi
    rax = v14553;

    // 0x18066fc0a: mov r8, r9
    r8 = v14545;

    // 0x18066fc11: add r8, rcx
    r8 = v14518;

    // 0x18066fc1e: mov rdx, r8
    rdx = v14624;

    // 0x18066fc37: add r14, r8
    r14 = v14624;

    // 0x18066fc3a: add rsi, r9
    rsi = v14545;

    // 0x18066fc3d: add rsi, r12
    rsi = v14643;

    // 0x18066fc40: add rsi, r11
    rsi = v14563;

    // 0x18066fc43: add rax, rdi
    rax = v14599;

    // 0x18066fc46: add rax, rsi
    rax = v14695;

    // 0x18066fc54: sub rax, r15
    rax = v14711;

    // 0x18066fc5f: sub rax, rcx
    rax = v14733;

    // 0x18066fc96: mov rdi, rsi
    rdi = v14785;

    // 0x18066fca5: mov rdx, qword ptr [rbp - 0x20]
    rdx = v14423;

    // 0x18066fcb7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v14443;

    // 0x18066fcc2: or rdx, r10
    rdx = v14856;

    // 0x18066fd0a: mov rax, r9
    rax = v14928;

    // 0x18066fd3e: mov rdx, rsi
    rdx = v14785;

    // 0x18066fd41: xor rdx, rax
    rdx = v15075;

    // 0x18066fd48: mov rcx, rdx
    rcx = v15086;

    // 0x18066fd4f: mov r13, rdx
    r13 = v15086;

    // 0x18066fd63: mov r8, rsi
    r8 = v14785;

    // 0x18066fd66: xor r8, rdi
    r8 = v15115;

    // 0x18066fd6d: mov rcx, r8
    rcx = v15126;

    // 0x18066fd74: mov r9, r8
    r9 = v15126;

    // 0x18066fda6: mov rdi, rsi
    rdi = v14785;

    // 0x18066fda9: xor rdi, rdx
    rdi = v15193;

    // 0x18066fdb0: mov rcx, rdi
    rcx = v15204;

    // 0x18066fdb7: mov r8, rdi
    r8 = v15204;

    // 0x18066fde5: xor rsi, rax
    rsi = v15267;

    // 0x18066fdec: mov rcx, rsi
    rcx = v15276;

    // 0x18066fdf3: mov rdi, rsi
    rdi = v15276;

    // 0x18066fe30: mov r8, qword ptr [rbp - 0x30]
    r8 = v14087;

    // 0x18066fe3a: imul rax, qword ptr [rbp - 0x78]
    rax = v14526;

    // 0x18066fe3f: mov r12, qword ptr [rbp - 0x48]
    r12 = v12200;

    // 0x18066fe43: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14270;

    // 0x18066fe4a: sub rcx, r12
    rcx = t141;

    // 0x18066fe4d: add rcx, qword ptr [rbp - 0x80]
    rcx = t142;

    // 0x18066fe51: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14308;

    // 0x18066fe55: sub rcx, rdx
    rcx = t143;

    // 0x18066fe58: add rcx, rax
    rcx = t144;

    // 0x18066fe5b: mov rax, qword ptr [rbp - 0x28]
    rax = v14250;

    // 0x18066fe5f: add rax, r12
    rax = t145;

    // 0x18066fe62: add rax, rdx
    rax = t146;

    // 0x18066fe65: mov r9, qword ptr [rbp - 8]
    r9 = v13306;

    // 0x18066fe6d: add rax, rcx
    rax = v15438;

    // 0x18066fe7e: mov r13, qword ptr [rbp - 0xb0]
    r13 = v13555;

    // 0x18066fe88: mov rsi, qword ptr [rbp - 0x18]
    rsi = v12215;

    // 0x18066fe8c: mov rcx, rsi
    rcx = v15482;

    // 0x18066fe8f: sub rcx, rdi
    rcx = t147;

    // 0x18066fe9c: add rax, rcx
    rax = t148;

    // 0x18066fe9f: imul rax, qword ptr [rbp - 0x40]
    rax = v15496;

    // 0x18066feb1: sub rsi, rcx
    rsi = t149;

    // 0x18066febe: add rdx, rsi
    rdx = t150;

    // 0x18066fec4: sub rcx, rax
    rcx = t151;

    // 0x18066fed1: add rsi, rcx
    rsi = t152;

    // 0x18066fed4: imul rdx, r8
    rdx = v15527;

    // 0x18066fed8: add rsi, rdx
    rsi = t153;

    // 0x18066fedb: add rdi, r12
    rdi = t154;

    // 0x18066fede: add rdi, rax
    rdi = t155;

    // 0x18066fee5: add rdi, rsi
    rdi = v15581;

    // 0x18066fef9: mov r12, qword ptr [rbp - 0x60]
    r12 = v12278;

    // 0x18066fefd: mov rdx, r12
    rdx = v15614;

    // 0x18066ff00: xor rdx, rax
    rdx = v15612;

    // 0x18066ff07: mov rcx, rdx
    rcx = v15625;

    // 0x18066ff0e: mov rsi, rdx
    rsi = v15625;

    // 0x18066ff4f: mov rdi, r12
    rdi = v15614;

    // 0x18066ff52: xor rdi, rsi
    rdi = v15703;

    // 0x18066ff59: mov rcx, rdi
    rcx = v15714;

    // 0x18066ff60: mov r8, rdi
    r8 = v15714;

    // 0x18066ff6a: mov r15, qword ptr [rbp - 0x58]
    r15 = v12821;

    // 0x18066ff7f: sub r8, rax
    r8 = v15763;

    // 0x18066ff99: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v12257;

    // 0x18066ffa0: mov r8, rbx
    r8 = v15790;

    // 0x18066ffa3: xor r8, rdi
    r8 = v15788;

    // 0x18066ffaa: mov rcx, r8
    rcx = v15801;

    // 0x18066ffb1: mov rsi, r8
    rsi = v15801;

    // 0x18066ffc8: mov r11, rbx
    r11 = v15790;

    // 0x18066ffcb: xor r11, r9
    r11 = v15837;

    // 0x18066ffd2: mov rcx, r11
    rcx = v15848;

    // 0x18066ffd9: mov r8, r11
    r8 = v15848;

    // 0x18066fffb: mov r9, rbx
    r9 = v15790;

    // 0x18066fffe: xor r9, rdi
    r9 = v15899;

    // 0x180670005: mov rcx, r9
    rcx = v15910;

    // 0x18067000c: mov r11, r9
    r11 = v15910;

    // 0x18067005c: mov r9, rbx
    r9 = v15790;

    // 0x18067005f: xor r9, r8
    r9 = v16017;

    // 0x180670066: mov rcx, r9
    rcx = v16028;

    // 0x18067006d: mov r11, r9
    r11 = v16028;

    // 0x1806700a2: mov r9, rcx
    r9 = v16106;

    // 0x1806700b3: mov rdi, r12
    rdi = v15614;

    // 0x1806700b6: xor rdi, rsi
    rdi = v16126;

    // 0x1806700bd: mov rcx, rdi
    rcx = v16137;

    // 0x1806700c4: mov r8, rdi
    r8 = v16137;

    // 0x1806700dc: add rdx, rax
    rdx = v15682;

    // 0x1806700df: sub r8, rdx
    r8 = v16177;

    // 0x1806700ef: imul rax, r9
    rax = v16202;

    // 0x1806700f3: add rax, rdx
    rax = v16210;

    // 0x18067010d: mov r14, qword ptr [rbp - 0xb8]
    r14 = v14144;

    // 0x180670114: mov r9, r14
    r9 = v16234;

    // 0x180670117: xor r9, r8
    r9 = v16232;

    // 0x18067011e: mov rcx, r9
    rcx = v16245;

    // 0x180670125: mov rdi, r9
    rdi = v16245;

    // 0x180670132: mov r13, qword ptr [rbp - 8]
    r13 = v13306;

    // 0x180670148: or rcx, rsi
    rcx = v16278;

    // 0x180670160: sub rsi, rdx
    rsi = v16340;

    // 0x180670174: mov r10, r14
    r10 = v16234;

    // 0x180670177: xor r10, r9
    r10 = v16367;

    // 0x18067017e: mov rcx, r10
    rcx = v16378;

    // 0x180670185: mov r8, r10
    r8 = v16378;

    // 0x1806701b0: mov r10, r14
    r10 = v16234;

    // 0x1806701b3: xor r10, rdi
    r10 = v16434;

    // 0x1806701ba: mov rcx, r10
    rcx = v16445;

    // 0x1806701c1: mov r11, r10
    r11 = v16445;

    // 0x1806701e2: mov rdi, qword ptr [rbp - 0x30]
    rdi = v14087;

    // 0x180670208: mov r9, r14
    r9 = v16234;

    // 0x18067020b: xor r9, rdi
    r9 = v16543;

    // 0x180670212: mov rcx, r9
    rcx = v16554;

    // 0x180670219: mov r10, r9
    r10 = v16554;

    // 0x180670248: mov r11, rdi
    r11 = v16617;

    // 0x180670259: xor r14, rdi
    r14 = v16637;

    // 0x180670260: mov rcx, r14
    rcx = v16646;

    // 0x180670267: mov r10, r14
    r10 = v16646;

    // 0x180670282: mov rcx, r10
    rcx = v16686;

    // 0x180670288: sub rcx, rdx
    rcx = v16706;

    // 0x18067028b: sub rcx, rsi
    rcx = v16714;

    // 0x1806702a2: add rax, rdx
    rax = v16740;

    // 0x1806702a5: add rax, rsi
    rax = v16748;

    // 0x1806702b9: add rcx, rdi
    rcx = v16766;

    // 0x1806702c3: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v13551;

    // 0x1806702e9: mov r14, qword ptr [rbp - 0x70]
    r14 = v13458;

    // 0x1806702ed: imul rsi, r14
    rsi = t156;

    // 0x1806702f5: mov r13, r15
    r13 = v15745;

    // 0x1806702f8: or r13, qword ptr [rbp - 0x50]
    r13 = v13402;

    // 0x18067030a: imul r14, r8
    r14 = t157;

    // 0x180670314: mov rcx, rdx
    rcx = v16797;

    // 0x180670334: mov rax, rdx
    rax = v16797;

    // 0x180670340: mov r9, rdx
    r9 = v16797;

    // 0x180670343: mov rsi, rdx
    rsi = v16797;

    // 0x180670377: mov r11, rsi
    r11 = v16942;

    // 0x18067037a: mov r10, rsi
    r10 = v16942;

    // 0x1806703b0: mov rcx, qword ptr [rbp - 0x28]
    rcx = v15452;

    // 0x1806703b4: mov r12, qword ptr [rax + rcx]
    r12 = v14144;

    // 0x1806703d8: add rdi, r14
    rdi = t158;

    // 0x1806703e5: mov rsi, qword ptr [rbp - 0x60]
    rsi = v12278;

    // 0x1806703e9: mov r10, rsi
    r10 = v17182;

    // 0x1806703ec: xor r10, rax
    r10 = v17180;

    // 0x1806703f3: mov rcx, r10
    rcx = v17193;

    // 0x1806703fa: mov rdx, r10
    rdx = v17193;

    // 0x180670401: shr rdx, cl
    rdx = v17208;

    // 0x180670404: add rdi, r9
    rdi = t159;

    // 0x180670411: xor rsi, r11
    rsi = v17230;

    // 0x180670418: mov rcx, rsi
    rcx = v17239;

    // 0x18067041f: mov r9, rsi
    r9 = v17239;

    // 0x180670458: sub r14, rdi
    r14 = v16871;

    // 0x18067045b: add rsi, r14
    rsi = t160;

    // 0x18067045e: imul rsi, qword ptr [rbp - 0x10]
    rsi = v17328;

    // 0x18067046b: mov r10, rdx
    r10 = v17340;

    // 0x18067046e: or r10, rcx
    r10 = v17342;

    // 0x180670474: add r10, rdx
    r10 = v17353;

    // 0x18067047e: add rdx, rcx
    rdx = v17342;

    // 0x1806704a3: or r10, r11
    r10 = v17418;

    // 0x1806704a6: mov rdx, r14
    rdx = v17320;

    // 0x1806704a9: sub rdx, rsi
    rdx = t161;

    // 0x1806704ac: lea r11, [rdx + r10]
    r11 = v17443;

    // 0x1806704bb: mov r13, rbx
    r13 = v17457;

    // 0x1806704be: or r13, rcx
    r13 = v17342;

    // 0x1806704c1: add rcx, rbx
    rcx = v17342;

    // 0x1806704c7: add r13, rbx
    r13 = v17476;

    // 0x1806704e2: add r13, r14
    r13 = v17320;

    // 0x1806704e9: add r13, rax
    r13 = v17540;

    // 0x1806704ef: imul r8, qword ptr [rbp - 0x70]
    r8 = t162;

    // 0x1806704f4: sub r8, rdi
    r8 = v17570;

    // 0x1806704f7: sub r8, rsi
    r8 = t163;

    // 0x180670508: add rax, rdx
    rax = v17443;

    // 0x18067050b: add rdi, qword ptr [rbp - 0x78]
    rdi = v16834;

    // 0x18067050f: sub r13, rsi
    r13 = t164;

    // 0x180670512: add rdi, rsi
    rdi = t165;

    // 0x180670515: sub r13, r11
    r13 = v17612;

    // 0x180670518: sub r8, r11
    r8 = v17582;

    // 0x18067051b: sub rax, r11
    rax = v17596;

    // 0x18067051e: add rdi, r11
    rdi = v17620;

    // 0x180670526: sub r8, r13
    r8 = v17636;

    // 0x180670529: sub rax, r13
    rax = v17644;

    // 0x18067052c: add rdi, r13
    rdi = v17652;

    // 0x180670534: sub rax, r8
    rax = v17672;

    // 0x180670537: add rdi, r8
    rdi = v17680;

    // 0x18067053f: add rdi, rax
    rdi = v17700;

    // 0x180670550: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v13555;

    // 0x180670567: mov rbx, rcx
    rbx = v17744;

    // 0x18067056a: mov r14, qword ptr [rbp - 0x108]
    r14 = v13471;

    // 0x180670571: sub rbx, r14
    rbx = t166;

    // 0x180670579: add r14, rbx
    r14 = v17754;

    // 0x180670589: sub rax, r14
    rax = t167;

    // 0x180670596: add r11, rax
    r11 = t168;

    // 0x1806705b8: add r14, r11
    r14 = v17768;

    // 0x1806705c0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v12200;

    // 0x1806705c4: lea r12d, [rdx + rax]
    r12 = t169;

    // 0x1806705c8: and r12d, r15d
    r12 = t170;

    // 0x1806705cb: mov r10, rdx
    r10 = v17843;

    // 0x1806705ce: mov r8, rdx
    r8 = v17843;

    // 0x1806705d1: shr r10, 0x1d
    r10 = t171;

    // 0x1806705d5: mov rdi, rax
    rdi = v17814;

    // 0x1806705e7: seta dl
    rdx = t172;

    // 0x1806705ea: add r10d, edx
    r10 = t173;

    // 0x1806705ed: add edi, r10d
    rdi = t173;

    // 0x1806705f0: and r15d, edi
    r15 = t174;

    // 0x1806705f3: shl rdi, 0x1d
    rdi = t175;

    // 0x1806705f7: or r12, rdi
    r12 = t176;

    // 0x1806705fa: shr r8, 0x3a
    r8 = t177;

    // 0x180670602: add al, r8b
    rax = t178;

    // 0x180670612: mov rdi, qword ptr [rbp - 0x88]
    rdi = v15593;

    // 0x180670619: mov rsi, qword ptr [rsi + rdi]
    rsi = v14144;

    // 0x18067061d: seta dil
    rdi = t179;

    // 0x180670628: sete r10b
    r10 = t180;

    // 0x18067062c: and dl, r10b
    rdx = t181;

    // 0x18067062f: or dl, dil
    rdx = t182;

    // 0x180670632: add dl, al
    rdx = t183;

    // 0x18067063e: and r12, rax
    r12 = t184;

    // 0x180670641: movzx eax, dl
    rax = t185;

    // 0x180670644: shl rax, 0x3a
    rax = t186;

    // 0x180670648: or r12, rax
    r12 = t187;

    // 0x180670655: mov rax, rsi
    rax = v17975;

    // 0x18067065b: mov rdx, qword ptr [rbp - 0x80]
    rdx = v16808;

    // 0x180670666: lea rdx, [rsi + r15]
    rdx = v18037;

    // 0x18067066a: mov r13, rsi
    r13 = v17975;

    // 0x180670671: mov rdi, rdx
    rdi = v18059;

    // 0x180670674: sub rdx, rax
    rdx = v18059;

    // 0x180670677: mov r8, r12
    r8 = v18030;

    // 0x18067067a: sub r8, r14
    r8 = t188;

    // 0x18067067d: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16106;

    // 0x180670681: imul r8, rsi
    r8 = v18086;

    // 0x180670692: mov r10, r13
    r10 = v18061;

    // 0x1806706ca: add r11, rbx
    r11 = v17764;

    // 0x1806706db: sub r10, r14
    r10 = t189;

    // 0x1806706de: sub r15, r14
    r15 = t190;

    // 0x1806706e1: lea rax, [r14 + r8]
    rax = t191;

    // 0x1806706e5: sub r10, r8
    r10 = t192;

    // 0x1806706e8: add r11, r8
    r11 = v18096;

    // 0x1806706eb: sub r15, r8
    r15 = t193;

    // 0x1806706f3: add rax, r10
    rax = v18239;

    // 0x1806706f6: add r11, r10
    r11 = v18249;

    // 0x1806706f9: sub r15, r10
    r15 = v18257;

    // 0x1806706fc: neg r11
    r11 = t194;

    // 0x1806706ff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v16510;

    // 0x180670707: add rax, r11
    rax = v18269;

    // 0x18067070a: sub r15, r11
    r15 = v18285;

    // 0x18067070d: mov r14, qword ptr [rbp - 8]
    r14 = v16617;

    // 0x180670715: add r15, rax
    r15 = v18307;

    // 0x180670733: mov rdi, qword ptr [rbp - 0x110]
    rdi = v13484;

    // 0x18067073a: mov rax, rdi
    rax = v18359;

    // 0x18067073d: imul rax, rbx
    rax = t195;

    // 0x180670741: add rcx, rax
    rcx = v18363;

    // 0x180670749: sub rax, rcx
    rax = v18363;

    // 0x18067074c: mov r8, qword ptr [rbp - 0x28]
    r8 = v17125;

    // 0x180670750: add r8, rax
    r8 = v18379;

    // 0x180670758: lea r11, [rax + r10]
    r11 = t196;

    // 0x18067075c: sub r11, r8
    r11 = v18401;

    // 0x180670769: add r11, r9
    r11 = t197;

    // 0x18067076c: imul r11, rsi
    r11 = v18413;

    // 0x180670770: add r11, r8
    r11 = v18421;

    // 0x180670773: mov r8, qword ptr [rbp - 0xe8]
    r8 = v14930;

    // 0x18067077a: mov r9, qword ptr [rbp - 0xc0]
    r9 = v14880;

    // 0x180670781: add r8, r9
    r8 = v18435;

    // 0x18067079f: imul r13, rdi
    r13 = t198;

    // 0x1806707a3: add r13, rcx
    r13 = v18464;

    // 0x1806707a6: add r13, r11
    r13 = t199;

    // 0x1806707b0: mov r9, qword ptr [rbp - 0x20]
    r9 = v14998;

    // 0x1806707bc: or r9, r8
    r9 = v18455;

    // 0x1806707bf: mov r8, qword ptr [rbp - 0xf8]
    r8 = v15024;

    // 0x1806707ca: add r8, qword ptr [rbp - 0x100]
    r8 = v14978;

    // 0x1806707d4: imul rbx, rdi
    rbx = t200;

    // 0x1806707d8: sub rax, r11
    rax = t201;

    // 0x1806707db: sub rbx, r11
    rbx = t202;

    // 0x1806707de: sub rbx, rcx
    rbx = v18552;

    // 0x1806707e1: add r8, rax
    r8 = t203;

    // 0x1806707f6: add r11, rax
    r11 = t204;

    // 0x1806707f9: add rax, r9
    rax = t205;

    // 0x180670801: add r13, rax
    r13 = v18476;

    // 0x180670804: sub r8, rax
    r8 = v18568;

    // 0x180670807: sub rbx, rax
    rbx = v18560;

    // 0x18067080a: sub r11, rax
    r11 = v18593;

    // 0x18067080d: mov rax, r8
    rax = v18621;

    // 0x180670810: mov r10, qword ptr [rbp - 0x38]
    r10 = v16303;

    // 0x180670818: add r13, rax
    r13 = v18613;

    // 0x18067081b: sub rbx, rax
    rbx = v18629;

    // 0x18067081e: sub r11, rax
    r11 = v18637;

    // 0x180670825: add r13, rbx
    r13 = v18653;

    // 0x180670828: sub r11, rbx
    r11 = v18669;

    // 0x18067082f: add r11, r13
    r11 = v18681;

    // 0x18067083f: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v13497;

    // 0x180670846: imul rax, rdi
    rax = t206;

    // 0x180670854: mov rcx, qword ptr [rbp - 0x120]
    rcx = v13523;

    // 0x18067085b: mov r14, rcx
    r14 = v18726;

    // 0x18067085e: imul r14, rbx
    r14 = t207;

    // 0x180670862: mov rsi, qword ptr [rbp - 0x60]
    rsi = v17975;

    // 0x180670866: add rsi, r14
    rsi = v18730;

    // 0x180670869: mov r8, qword ptr [rbp - 0x68]
    r8 = v16851;

    // 0x18067087f: mov r13, r8
    r13 = v18750;

    // 0x180670886: add r13, rax
    r13 = v18720;

    // 0x18067089b: imul rax, rdi
    rax = t208;

    // 0x18067089f: add rax, r8
    rax = v18778;

    // 0x1806708a2: add rax, r12
    rax = t209;

    // 0x1806708a5: imul rdi, r9
    rdi = t210;

    // 0x1806708a9: add rdi, r8
    rdi = v18798;

    // 0x1806708ac: mov r12, qword ptr [rbp - 0x10]
    r12 = v16106;

    // 0x1806708b0: imul rax, r12
    rax = v18790;

    // 0x1806708b4: add r13, rax
    r13 = t211;

    // 0x1806708b7: sub rdi, rax
    rdi = t212;

    // 0x1806708ba: mov r8, rdx
    r8 = v18301;

    // 0x1806708bd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v16278;

    // 0x1806708c1: or r8, rdx
    r8 = v18834;

    // 0x1806708c4: or r8, r10
    r8 = v18647;

    // 0x1806708c7: mov r10, qword ptr [rbp - 8]
    r10 = v16617;

    // 0x1806708cb: or r8, r10
    r8 = v18850;

    // 0x1806708d2: add rdi, r13
    rdi = v18816;

    // 0x1806708e6: imul rax, rcx
    rax = t213;

    // 0x1806708ed: imul rbx, rcx
    rbx = t214;

    // 0x1806708f1: add rax, rsi
    rax = v18884;

    // 0x1806708f4: sub rbx, rsi
    rbx = v18895;

    // 0x1806708f7: sub r14, rsi
    r14 = v18730;

    // 0x1806708fa: mov r9, rbx
    r9 = v18907;

    // 0x1806708fd: imul r9, r12
    r9 = v18923;

    // 0x180670901: mov r13, qword ptr [rbp - 0xb0]
    r13 = v13555;

    // 0x180670913: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17125;

    // 0x18067091a: lea rsi, [r14 + rdi]
    rsi = v18915;

    // 0x18067091e: sub rsi, r9
    rsi = t215;

    // 0x180670925: lea rcx, [r9 + rsi]
    rcx = v18925;

    // 0x180670929: add rax, rcx
    rax = t216;

    // 0x18067092c: sub rbx, rcx
    rbx = t217;

    // 0x18067092f: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v14144;

    // 0x180670936: mov r12, rdx
    r12 = v18989;

    // 0x18067094d: add r12, r14
    r12 = v18915;

    // 0x180670950: add rcx, r14
    rcx = v18915;

    // 0x180670953: sub r12, r9
    r12 = t218;

    // 0x180670956: sub rcx, r9
    rcx = t219;

    // 0x180670959: sub r12, rsi
    r12 = v19024;

    // 0x18067095c: sub rcx, rsi
    rcx = v19032;

    // 0x18067095f: mov r14, qword ptr [rbp - 0x38]
    r14 = v16303;

    // 0x180670967: add rax, r12
    rax = v18973;

    // 0x18067096a: sub rbx, r12
    rbx = v18981;

    // 0x18067096d: sub rcx, r12
    rcx = v19048;

    // 0x180670970: mov r13, qword ptr [rbp - 0x30]
    r13 = v16510;

    // 0x180670978: add rax, rbx
    rax = v19062;

    // 0x18067097b: sub rcx, rbx
    rcx = v19078;

    // 0x180670982: add rcx, rax
    rcx = v19092;

    // 0x180670985: mov rsi, qword ptr [rbp - 0x128]
    rsi = v13536;

    // 0x18067098c: mov r10, qword ptr [rbp - 0x48]
    r10 = v18339;

    // 0x1806709a2: mov r9, qword ptr [rbp - 0x98]
    r9 = v16077;

    // 0x1806709b7: mov rbx, qword ptr [rbp - 0x140]
    rbx = v12578;

    // 0x1806709be: or rbx, qword ptr [rbp - 0x148]
    rbx = v12491;

    // 0x1806709c5: mov r12, qword ptr [rbp - 0x118]
    r12 = v11577;

    // 0x1806709cc: mov rbx, qword ptr [rbp - 0x90]
    rbx = v16778;

    // 0x1806709d7: mov rdi, qword ptr [rbp - 0x70]
    rdi = v17712;

    // 0x1806709ed: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v18863;

    // 0x180670a0b: or r9, r8
    r9 = v18852;

    // 0x180670a12: mov rax, r10
    rax = v19122;

    // 0x180670a22: add rax, r9
    rax = v19266;

    // 0x180670a2d: mov rax, qword ptr [rbp - 0xd8]
    rax = v12257;

    // 0x180670a34: mov rcx, rdx
    rcx = v18989;

    // 0x180670a37: sub rax, rdx
    rax = v19301;

    // 0x180670a3a: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13249;

    // 0x180670a41: mov r10, qword ptr [rbp - 0x10]
    r10 = v16106;

    // 0x180670a45: or rdx, r10
    rdx = v19313;

    // 0x180670a4c: add rdx, rcx
    rdx = v19303;

    // 0x180670a59: mov rcx, qword ptr [rbp - 0x20]
    rcx = v18509;

    // 0x180670a61: sub rcx, rdx
    rcx = v19338;

    // 0x180670a69: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v13551;

    // 0x180670a70: sub rdi, rdx
    rdi = v19356;

    // 0x180670a73: sub rdi, rcx
    rdi = v19358;

    // 0x180670a7a: mov rsi, qword ptr [rbp - 0x150]
    rsi = v12187;

    // 0x180670a81: sub rsi, rdx
    rsi = v19378;

    // 0x180670a84: sub rax, rdx
    rax = v19340;

    // 0x180670a87: add rdx, rcx
    rdx = v19352;

    // 0x180670a8a: sub rsi, rcx
    rsi = v19380;

    // 0x180670a8d: sub rax, rcx
    rax = v19388;

    // 0x180670a90: add rdx, rdi
    rdx = v19374;

    // 0x180670a93: sub rsi, rdi
    rsi = v19404;

    // 0x180670a96: sub rax, rdi
    rax = v19412;

    // 0x180670a9d: add rdx, rsi
    rdx = v19444;

    // 0x180670aa0: sub rax, rsi
    rax = v19436;

    // 0x180670aa3: mov r9, qword ptr [rbp - 8]
    r9 = v16617;

    // 0x180670aab: add rax, rdx
    rax = v19448;

    // 0x180670ac0: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v13445;

    // 0x180670ace: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v16686;

    // 0x180670ad8: sub rdx, rax
    rdx = v19507;

    // 0x180670af2: add rdx, rax
    rdx = v19533;

    // 0x180670af9: add rdx, rcx
    rdx = v19535;

    // 0x180670b56: add rax, rcx
    rax = v19619;

    // 0x180670b5e: sub rcx, rax
    rcx = v19615;

    // 0x180670b6b: add rdx, rcx
    rdx = v19641;

    // 0x180670b6e: imul rdx, r10
    rdx = v19643;

    // 0x180670b87: sub rcx, rsi
    rcx = v19655;

    // 0x180670b9b: sub rcx, rdi
    rcx = v19677;

    // 0x180670baf: add rax, qword ptr [rbp - 0x138]
    rax = v13426;

    // 0x180670bb9: add rax, rsi
    rax = v19729;

    // 0x180670bbc: add rax, rdi
    rax = v19737;

    // 0x180670bbf: add rax, r8
    rax = v19745;

    // 0x180670bd9: pop rbp
    rbp = v12160;

    // 0x1803a0ac6: mov rsp, r12
    rsp = v19176;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v19191;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v18329;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18701;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v19226;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v19112;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v19282;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8077;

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
    rax = v19470;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1802925d0: mov rax, rcx
    rax = v19819;

    // 0x1802925d3: mov r9, rcx
    r9 = v19819;

    // 0x1802925dd: movzx edx, dl
    rdx = t220;

    // 0x1802925ea: imul r11, rdx
    r11 = t221;

    // 0x1802925ee: movq xmm0, r11
    zmm0 = t222;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = t223;

    // 0x180292896: mov r9, rcx
    r9 = v19819;

    // 0x180292899: and r9, 0xf
    r9 = t224;

    // 0x18029289d: sub r9, 0x10
    r9 = t225;

    // 0x1802928a1: sub rcx, r9
    rcx = t226;

    // 0x1802928a4: sub rdx, r9
    rdx = t227;

    // 0x1802928a7: add r8, r9
    r8 = t228;

    // 0x1802928e7: add rcx, 0x80
    rcx = t229;

    // 0x1802928ee: sub r8, 0x80
    r8 = t230;

    // 0x1802928e7: add rcx, 0x80
    rcx = t231;

    // 0x1802928ee: sub r8, 0x80
    r8 = t232;

    // 0x1802928e7: add rcx, 0x80
    rcx = t233;

    // 0x1802928ee: sub r8, 0x80
    r8 = t234;

    // 0x1802928e7: add rcx, 0x80
    rcx = t235;

    // 0x1802928ee: sub r8, 0x80
    r8 = t236;

    // 0x1802928e7: add rcx, 0x80
    rcx = t237;

    // 0x1802928ee: sub r8, 0x80
    r8 = t238;

    // 0x1802928e7: add rcx, 0x80
    rcx = t239;

    // 0x1802928ee: sub r8, 0x80
    r8 = t240;

    // 0x1802928fe: lea r9, [r8 + 0xf]
    r9 = t241;

    // 0x180292902: and r9, 0xfffffffffffffff0
    r9 = t242;

    // 0x180292906: mov r11, r9
    r11 = v21056;

    // 0x180292909: shr r11, 4
    r11 = t243;

    // 0x180390143: pop rax
    rax = v19883;

    // 0x18039025e: pop rbx
    rbx = v19839;

    // 0x18039025f: pop rax
    rax = v21300;

    // 0x1803901b4: pop rax
    rax = v21427;

    // 0x1801a5a55: mov rax, qword ptr [r12]
    rax = v21854;

    // 0x18054e30f: mov rbp, rsp
    rbp = v21947;

    // 0x18054e312: sub rsp, 0x2d0
    rsp = 0x7fff001feb60;

    // 0x18054e319: mov rdx, qword ptr [r12 + 0x178]
    rdx = v19861;

    // 0x18054e321: mov rsi, qword ptr [r12 + 0x198]
    rsi = v21908;

    // 0x18054e35d: mov eax, edx
    rax = t244;

    // 0x18054e35f: and eax, ebx
    rax = t245;

    // 0x18054e361: mov esi, eax
    rsi = t245;

    // 0x18054e366: lea r14d, [rdx + 0x928]
    r14 = t246;

    // 0x18054e36d: and r14d, ebx
    r14 = t247;

    // 0x18054e370: mov rcx, rdx
    rcx = v21969;

    // 0x18054e373: shr rcx, 0x16
    rcx = t248;

    // 0x18054e377: mov eax, ecx
    rax = t249;

    // 0x18054e379: and eax, ebx
    rax = t250;

    // 0x18054e37b: mov edi, eax
    rdi = t250;

    // 0x18054e383: mov eax, ecx
    rax = t251;

    // 0x18054e385: mov r9, rcx
    r9 = v22052;

    // 0x18054e38c: adc eax, 0
    rax = t252;

    // 0x18054e38f: mov ecx, eax
    rcx = t252;

    // 0x18054e391: and ecx, ebx
    rcx = t253;

    // 0x18054e393: shl rax, 0x16
    rax = t254;

    // 0x18054e397: or r14, rax
    r14 = t255;

    // 0x18054e39a: mov r8, rdx
    r8 = v21969;

    // 0x18054e3a4: shr r8, 0x2c
    r8 = t256;

    // 0x18054e3aa: mov eax, r8d
    rax = t257;

    // 0x18054e3b1: adc eax, 0
    rax = t258;

    // 0x18054e3b4: shl rax, 0x2c
    rax = t259;

    // 0x18054e3c2: and r14, r10
    r14 = t260;

    // 0x18054e3c5: or r14, rax
    r14 = t261;

    // 0x18054e3cf: sub rcx, r14
    rcx = t262;

    // 0x18054e3d9: mov r15, r14
    r15 = v22203;

    // 0x18054e3e3: mov rax, rcx
    rax = v22212;

    // 0x18054e3e6: imul rax, r13
    rax = v22244;

    // 0x18054e3f6: add edx, ecx
    rdx = t263;

    // 0x18054e3f8: and edx, ebx
    rdx = t264;

    // 0x18054e3fe: setb sil
    rsi = t265;

    // 0x18054e402: lea ecx, [rsi + r9]
    rcx = t266;

    // 0x18054e406: mov rdi, rcx
    rdi = v22298;

    // 0x18054e409: shl rdi, 0x16
    rdi = t267;

    // 0x18054e40d: or rdx, rdi
    rdx = t268;

    // 0x18054e418: sete dil
    rdi = t269;

    // 0x18054e41c: and edi, esi
    rdi = t270;

    // 0x18054e41e: add edi, r8d
    rdi = t271;

    // 0x18054e421: shl rdi, 0x2c
    rdi = t272;

    // 0x18054e425: and rdx, r10
    rdx = t273;

    // 0x18054e428: mov rcx, qword ptr [r12 + 0x190]
    rcx = v19887;

    // 0x18054e452: mov r10, rsi
    r10 = v22382;

    // 0x18054e45c: mov rcx, r10
    rcx = v22395;

    // 0x18054e463: mov r9, r10
    r9 = v22395;

    // 0x18054e46d: or rdx, rdi
    rdx = t274;

    // 0x18054e481: mov r10, rsi
    r10 = v22382;

    // 0x18054e48b: mov rcx, r10
    rcx = v22453;

    // 0x18054e492: mov rdi, r10
    rdi = v22453;

    // 0x18054e4bd: mov r10, rsi
    r10 = v22382;

    // 0x18054e4c7: mov rcx, r10
    rcx = v22520;

    // 0x18054e4ce: mov r11, r10
    r11 = v22520;

    // 0x18054e500: mov rcx, rsi
    rcx = v22585;

    // 0x18054e507: mov r11, rsi
    r11 = v22585;

    // 0x18054e532: sub rcx, rdx
    rcx = t275;

    // 0x18054e541: mov r10, rsi
    r10 = v22669;

    // 0x18054e5ce: imul rcx, rsi
    rcx = v22650;

    // 0x18054e5d9: sub rsi, rdx
    rsi = t276;

    // 0x18054e5dc: add rdx, rcx
    rdx = t277;

    // 0x18054e5e3: sub rsi, rcx
    rsi = t278;

    // 0x18054e5e6: mov rcx, qword ptr [r12]
    rcx = v21887;

    // 0x18054e5f1: mov rcx, qword ptr [r12 + 8]
    rcx = v19805;

    // 0x18054e5fd: mov rcx, qword ptr [r12 + 0x38]
    rcx = v21037;

    // 0x18054e609: mov rcx, qword ptr [r12 + 0x50]
    rcx = v21411;

    // 0x18054e615: mov rcx, qword ptr [r12 + 0x78]
    rcx = v21029;

    // 0x18054e621: mov rcx, qword ptr [r12 + 0x80]
    rcx = v19966;

    // 0x18054e630: mov rcx, qword ptr [r12 + 0x88]
    rcx = v21074;

    // 0x18054e63f: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v19827;

    // 0x18054e64e: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v19831;

    // 0x18054e65d: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v21056;

    // 0x18054e66c: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v21424;

    // 0x18054e67b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v19841;

    // 0x18054e68a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v19847;

    // 0x18054e699: mov rcx, qword ptr [r12 + 0x138]
    rcx = v19851;

    // 0x18054e6a8: mov rcx, qword ptr [r12 + 0x170]
    rcx = v21588;

    // 0x18054e6b7: mov rcx, qword ptr [r12 + 0x188]
    rcx = v19895;

    // 0x18054e6c6: mov rcx, qword ptr [r12 + 0x180]
    rcx = v19895;

    // 0x18054e6d5: mov rax, qword ptr [rax + r15]
    rax = v12578;

    // 0x18054e6e0: imul rsi, r13
    rsi = v22941;

    // 0x18054e6f2: mov r10, rdx
    r10 = v23198;

    // 0x18054e760: mov r15, r10
    r15 = v23211;

    // 0x18054e76f: mov r13, qword ptr [rbp - 0xb8]
    r13 = v21971;

    // 0x18054e79f: mov rsi, rdx
    rsi = v23423;

    // 0x18054ea00: mov rax, qword ptr [rbp - 0x1d8]
    rax = v23211;

    // 0x18054ea15: mov rdi, qword ptr [rbp - 0x100]
    rdi = v23423;

    // 0x18054ea36: mov rcx, qword ptr [rbp - 0x78]
    rcx = v23564;

    // 0x18054ea74: mov rsi, qword ptr [rbp - 0x1a0]
    rsi = v23470;

    // 0x18054eaac: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v24042;

    // 0x18054eb2a: mov r15, qword ptr [rbp - 8]
    r15 = v23871;

    // 0x18054eb36: shr r13d, 1
    r13 = 0x1b6;

    // 0x18054eb6b: sub r10d, r9d
    r10 = 0x73b;

    // 0x18054eb8d: add esi, ecx
    rsi = 0x14f58;

    // 0x18054eb8f: mov rcx, qword ptr [rbp - 0x108]
    rcx = v23450;

    // 0x18054eb9c: sub r14d, eax
    r14 = 0x14c86;

    // 0x18054eba4: and r8d, eax
    r8 = 0x22f;

    // 0x18054ebac: and r11d, eax
    r11 = 0x5ed;

    // 0x18054ebb2: and edi, eax
    rdi = 0x486;

    // 0x18054ebb4: mov ebx, 0x7ff
    rbx = 0x7ff;

    // 0x18054ebc6: and edx, ecx
    rdx = 0xc0;

    // 0x18054ebc8: and eax, r14d
    rax = 0x10080;

    // 0x18054ebda: adc r12w, 0
    r12 = 0x5;

    // 0x18054ebdf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v23940;

    // 0x18054ebe6: mov r9, qword ptr [rbp - 0x18]
    r9 = v24205;

    // 0x18054ebea: lea ecx, [rcx + r9*2]
    rcx = 0xdb28a;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t279;
    *(uint8_t*)0x7fff001fee4e = t280;
    *(uint8_t*)0x7fff001fee4d = t281;
    *(uint8_t*)0x7fff001fee4c = t282;
    *(uint8_t*)0x7fff001fee4b = t283;
    *(uint8_t*)0x7fff001fee4a = t284;
    *(uint8_t*)0x7fff001fee49 = t285;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t286;
    *(uint8_t*)0x7fff001fee7e = t287;
    *(uint8_t*)0x7fff001fee7d = t288;
    *(uint8_t*)0x7fff001fee7c = t289;
    *(uint8_t*)0x7fff001fee7b = t290;
    *(uint8_t*)0x7fff001fee7a = t291;
    *(uint8_t*)0x7fff001fee79 = t292;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t293;
    *(uint8_t*)0x7fff001fee26 = t294;
    *(uint8_t*)0x7fff001fee25 = t295;
    *(uint8_t*)0x7fff001fee24 = t296;
    *(uint8_t*)0x7fff001fee23 = t297;
    *(uint8_t*)0x7fff001fee22 = t298;
    *(uint8_t*)0x7fff001fee21 = t299;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t300;
    *(uint8_t*)0x7fff001feebe = t301;
    *(uint8_t*)0x7fff001feebd = t302;
    *(uint8_t*)0x7fff001feebc = t303;
    *(uint8_t*)0x7fff001feebb = t304;
    *(uint8_t*)0x7fff001feeba = t305;
    *(uint8_t*)0x7fff001feeb9 = t306;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t307;
    *(uint8_t*)0x7fff001feec6 = t308;
    *(uint8_t*)0x7fff001feec5 = t309;
    *(uint8_t*)0x7fff001feec4 = t310;
    *(uint8_t*)0x7fff001feec3 = t311;
    *(uint8_t*)0x7fff001feec2 = t312;
    *(uint8_t*)0x7fff001feec1 = t313;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t314;
    *(uint8_t*)0x7fff001feee6 = t315;
    *(uint8_t*)0x7fff001feee5 = t316;
    *(uint8_t*)0x7fff001feee4 = t317;
    *(uint8_t*)0x7fff001feee3 = t318;
    *(uint8_t*)0x7fff001feee2 = t319;
    *(uint8_t*)0x7fff001feee1 = t320;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t321;
    *(uint8_t*)0x7fff001feefe = t322;
    *(uint8_t*)0x7fff001feefd = t323;
    *(uint8_t*)0x7fff001feefc = t324;
    *(uint8_t*)0x7fff001feefb = t325;
    *(uint8_t*)0x7fff001feefa = t326;
    *(uint8_t*)0x7fff001feef9 = t327;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t328;
    *(uint8_t*)0x7fff001fef0e = t329;
    *(uint8_t*)0x7fff001fef0d = t330;
    *(uint8_t*)0x7fff001fef0c = t331;
    *(uint8_t*)0x7fff001fef0b = t332;
    *(uint8_t*)0x7fff001fef0a = t333;
    *(uint8_t*)0x7fff001fef09 = t334;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t335;
    *(uint8_t*)0x7fff001fef36 = t336;
    *(uint8_t*)0x7fff001fef35 = t337;
    *(uint8_t*)0x7fff001fef34 = t338;
    *(uint8_t*)0x7fff001fef33 = t339;
    *(uint8_t*)0x7fff001fef32 = t340;
    *(uint8_t*)0x7fff001fef31 = t341;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t349;
    *(uint8_t*)0x7fff001fef7e = t350;
    *(uint8_t*)0x7fff001fef7d = t351;
    *(uint8_t*)0x7fff001fef7c = t352;
    *(uint8_t*)0x7fff001fef7b = t353;
    *(uint8_t*)0x7fff001fef7a = t354;
    *(uint8_t*)0x7fff001fef79 = t355;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t356;
    *(uint8_t*)0x7fff001fefbe = t357;
    *(uint8_t*)0x7fff001fefbd = t358;
    *(uint8_t*)0x7fff001fefbc = t359;
    *(uint8_t*)0x7fff001fefbb = t360;
    *(uint8_t*)0x7fff001fefba = t361;
    *(uint8_t*)0x7fff001fefb9 = t362;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803db43a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e147c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e1480: mov dword ptr [r12 + 0x198], 0xf171602c
    *(uint32_t*)0x7fff001fefd8 = 0xf171602c;

    // 0x1800e1496: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x1800e14a8: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x1800e14bd: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x180e42239: push rbp
    *(uint8_t*)0x7fff001fee37 = t356;
    *(uint8_t*)0x7fff001fee36 = t357;
    *(uint8_t*)0x7fff001fee35 = t358;
    *(uint8_t*)0x7fff001fee34 = t359;
    *(uint8_t*)0x7fff001fee33 = t360;
    *(uint8_t*)0x7fff001fee32 = t361;
    *(uint8_t*)0x7fff001fee31 = t362;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180e42248: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2825;

    // 0x180e42254: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t363;
    *(uint8_t*)0x7fff001fedd6 = t364;
    *(uint8_t*)0x7fff001fedd5 = t365;
    *(uint8_t*)0x7fff001fedd4 = t366;
    *(uint8_t*)0x7fff001fedd3 = t367;
    *(uint8_t*)0x7fff001fedd2 = t368;
    *(uint8_t*)0x7fff001fedd1 = t369;
    *(uint64_t*)0x7fff001fedd0 = v2838;

    // 0x180e4225d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t370;
    *(uint8_t*)0x7fff001fed9e = t371;
    *(uint8_t*)0x7fff001fed9d = t372;
    *(uint8_t*)0x7fff001fed9c = t373;
    *(uint8_t*)0x7fff001fed9b = t374;
    *(uint8_t*)0x7fff001fed9a = t375;
    *(uint8_t*)0x7fff001fed99 = t376;
    *(uint64_t*)0x7fff001fed98 = v2851;

    // 0x180e4228b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaa79653c8bfa43b;

    // 0x180e422a1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xeaa79653c8bfa43c;

    // 0x180e422a8: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2908;

    // 0x180e422b6: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t377;
    *(uint8_t*)0x7fff001fee26 = t378;
    *(uint8_t*)0x7fff001fee25 = t379;
    *(uint8_t*)0x7fff001fee24 = t380;
    *(uint8_t*)0x7fff001fee23 = t381;
    *(uint8_t*)0x7fff001fee22 = t382;
    *(uint8_t*)0x7fff001fee21 = t383;
    *(uint64_t*)0x7fff001fee20 = v2923;

    // 0x180e422cf: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v2960;

    // 0x180e422e5: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t384;
    *(uint8_t*)0x7fff001fecfe = t385;
    *(uint8_t*)0x7fff001fecfd = t386;
    *(uint8_t*)0x7fff001fecfc = t387;
    *(uint8_t*)0x7fff001fecfb = t388;
    *(uint8_t*)0x7fff001fecfa = t389;
    *(uint8_t*)0x7fff001fecf9 = t390;
    *(uint64_t*)0x7fff001fecf8 = v2993;

    // 0x180e422f4: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t391;
    *(uint8_t*)0x7fff001fecf6 = t392;
    *(uint8_t*)0x7fff001fecf5 = t393;
    *(uint8_t*)0x7fff001fecf4 = t394;
    *(uint8_t*)0x7fff001fecf3 = t395;
    *(uint8_t*)0x7fff001fecf2 = t396;
    *(uint8_t*)0x7fff001fecf1 = t397;
    *(uint64_t*)0x7fff001fecf0 = v3006;

    // 0x180e42303: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t398;
    *(uint8_t*)0x7fff001fed96 = t399;
    *(uint8_t*)0x7fff001fed95 = t400;
    *(uint8_t*)0x7fff001fed94 = t401;
    *(uint8_t*)0x7fff001fed93 = t402;
    *(uint8_t*)0x7fff001fed92 = t403;
    *(uint8_t*)0x7fff001fed91 = t404;
    *(uint64_t*)0x7fff001fed90 = v3019;

    // 0x180e42312: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t405;
    *(uint8_t*)0x7fff001fed8e = t406;
    *(uint8_t*)0x7fff001fed8d = t407;
    *(uint8_t*)0x7fff001fed8c = t408;
    *(uint8_t*)0x7fff001fed8b = t409;
    *(uint8_t*)0x7fff001fed8a = t410;
    *(uint8_t*)0x7fff001fed89 = t411;
    *(uint64_t*)0x7fff001fed88 = v3032;

    // 0x180e42321: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3045;

    // 0x180e42330: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3058;

    // 0x180e4233c: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3071;

    // 0x180e4234b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3084;

    // 0x180e4244d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2866;

    // 0x180e4245b: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x180e42468: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t412;
    *(uint8_t*)0x7fff001fee1e = t413;
    *(uint8_t*)0x7fff001fee1d = t414;
    *(uint8_t*)0x7fff001fee1c = t415;
    *(uint8_t*)0x7fff001fee1b = t416;
    *(uint8_t*)0x7fff001fee1a = t417;
    *(uint8_t*)0x7fff001fee19 = t418;
    *(uint64_t*)0x7fff001fee18 = v3395;

    // 0x180e4246c: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t419;
    *(uint8_t*)0x7fff001fedde = t420;
    *(uint8_t*)0x7fff001feddd = t421;
    *(uint8_t*)0x7fff001feddc = t422;
    *(uint8_t*)0x7fff001feddb = t423;
    *(uint8_t*)0x7fff001fedda = t424;
    *(uint8_t*)0x7fff001fedd9 = t425;
    *(uint64_t*)0x7fff001fedd8 = v2864;

    // 0x180e424b9: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180e424c3: cmp r9, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e424f9: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3633;

    // 0x180e4252b: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v3698;

    // 0x180e42549: cmp rcx, rax
    *(bytes<0>*)<sym> = v3730;

    // 0x180e425af: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v3560;

    // 0x180e425ee: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3767;

    // 0x180e42618: cmp r15, r8
    *(bytes<0>*)<sym> = v4039;

    // 0x180e4261f: cmp rcx, r15
    *(bytes<0>*)<sym> = v4048;

    // 0x180e42625: cmp rbx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e42638: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v4139;

    // 0x180e4264d: mov qword ptr [rbp - 0x110], r12
    *(uint64_t*)0x7fff001fed20 = v4129;

    // 0x180e42657: mov qword ptr [rbp - 0x128], rsi
    *(uint64_t*)0x7fff001fed08 = v4193;

    // 0x180e42665: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v4218;

    // 0x180e42674: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v4159;

    // 0x180e4267b: cmp r12, r8
    *(bytes<0>*)<sym> = v4129;

    // 0x180e42682: mov dword ptr [rbp - 0xcc], edi
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x180e42688: cmp rsi, r8
    *(bytes<0>*)<sym> = v4193;

    // 0x180e4268f: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v4290;

    // 0x180e427b6: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v4668;

    // 0x180e42808: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4768;

    // 0x180e4281c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5bcf571f038cdaac;

    // 0x180e42823: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4804;

    // 0x180e4283c: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x3c5c580;

    // 0x180e42863: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t426;
    *(uint8_t*)0x7fff001fedc6 = t427;
    *(uint8_t*)0x7fff001fedc5 = t428;
    *(uint8_t*)0x7fff001fedc4 = t429;
    *(uint8_t*)0x7fff001fedc3 = t430;
    *(uint8_t*)0x7fff001fedc2 = t431;
    *(uint8_t*)0x7fff001fedc1 = t432;
    *(uint64_t*)0x7fff001fedc0 = v4908;

    // 0x180e42967: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v5200;

    // 0x180e4297b: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5220;

    // 0x180e4299b: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5249;

    // 0x180e42aa0: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5552;

    // 0x180e42b07: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5680;

    // 0x180e42bc6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5906;

    // 0x180e42be5: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v5780;

    // 0x180e42c1d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcf889441b8f3cba8;

    // 0x180e42c37: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v6035;

    // 0x180e42c85: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6116;

    // 0x180e42cb0: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v6098;

    // 0x180e42cf6: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v6260;

    // 0x180e42d1b: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e42d22: cmp rdx, rax
    *(bytes<0>*)<sym> = v6318;

    // 0x180e42d4d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x180e42d5e: cmp rcx, rdx
    *(bytes<0>*)<sym> = v6393;

    // 0x180e42e63: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6764;

    // 0x180e42ea1: mov qword ptr [rbp - 0x98], rbx
    *(uint64_t*)0x7fff001fed98 = v6842;

    // 0x180e42ec7: mov qword ptr [rdx], r9
    *(uint64_t*)0x7fff001fee40 = v6268;

    // 0x180e42eca: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t433;
    *(uint8_t*)0x7fff001fee7e = t434;
    *(uint8_t*)0x7fff001fee7d = t435;
    *(uint8_t*)0x7fff001fee7c = t436;
    *(uint8_t*)0x7fff001fee7b = t437;
    *(uint8_t*)0x7fff001fee7a = t438;
    *(uint8_t*)0x7fff001fee79 = t439;
    *(uint64_t*)0x7fff001fee78 = v6889;

    // 0x180e42f05: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v6052;

    // 0x180e42f18: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e42f21: cmp r10, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180e42f58: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v6254;

    // 0x180e42f66: mov qword ptr [r9 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t440;
    *(uint8_t*)0x7fff001feebe = t441;
    *(uint8_t*)0x7fff001feebd = t442;
    *(uint8_t*)0x7fff001feebc = t443;
    *(uint8_t*)0x7fff001feebb = t444;
    *(uint8_t*)0x7fff001feeba = t445;
    *(uint8_t*)0x7fff001feeb9 = t446;
    *(uint64_t*)0x7fff001feeb8 = v7127;

    // 0x180e42f82: cmp rdx, qword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = v7168;

    // 0x180e42fb5: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v7226;

    // 0x180e42fbf: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v7200;

    // 0x180e43034: mov qword ptr [r11 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t447;
    *(uint8_t*)0x7fff001feec6 = t448;
    *(uint8_t*)0x7fff001feec5 = t449;
    *(uint8_t*)0x7fff001feec4 = t450;
    *(uint8_t*)0x7fff001feec3 = t451;
    *(uint8_t*)0x7fff001feec2 = t452;
    *(uint8_t*)0x7fff001feec1 = t453;
    *(uint64_t*)0x7fff001feec0 = v7397;

    // 0x180e43084: mov qword ptr [r11 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t454;
    *(uint8_t*)0x7fff001fef0e = t455;
    *(uint8_t*)0x7fff001fef0d = t456;
    *(uint8_t*)0x7fff001fef0c = t457;
    *(uint8_t*)0x7fff001fef0b = t458;
    *(uint8_t*)0x7fff001fef0a = t459;
    *(uint8_t*)0x7fff001fef09 = t460;
    *(uint64_t*)0x7fff001fef08 = v7505;

    // 0x180e430d5: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t461;
    *(uint8_t*)0x7fff001fee0e = t462;
    *(uint8_t*)0x7fff001fee0d = t463;
    *(uint8_t*)0x7fff001fee0c = t464;
    *(uint8_t*)0x7fff001fee0b = t465;
    *(uint8_t*)0x7fff001fee0a = t466;
    *(uint8_t*)0x7fff001fee09 = t467;
    *(uint64_t*)0x7fff001fee08 = v7609;

    // 0x180e43128: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7702;

    // 0x180e43144: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7747;

    // 0x180e4317c: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7820;

    // 0x180e43191: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7849;

    // 0x180e43217: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v7980;

    // 0x180e43222: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v7995;

    // 0x180e43237: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v8012;

    // 0x180e43242: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v8027;

    // 0x180e43270: mov qword ptr [rax + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t468;
    *(uint8_t*)0x7fff001fef66 = t469;
    *(uint8_t*)0x7fff001fef65 = t470;
    *(uint8_t*)0x7fff001fef64 = t471;
    *(uint8_t*)0x7fff001fef63 = t472;
    *(uint8_t*)0x7fff001fef62 = t473;
    *(uint8_t*)0x7fff001fef61 = t474;
    *(uint64_t*)0x7fff001fef60 = v8077;

    // 0x180e43295: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8116;

    // 0x180e432fc: mov qword ptr [r12 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v8274;

    // 0x180e4332a: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8331;

    // 0x180e43354: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8380;

    // 0x180e4336d: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8401;

    // 0x180e4338d: mov qword ptr [r12 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8440;

    // 0x180c43296: push rbp
    *(uint8_t*)0x7fff001fee37 = t475;
    *(uint8_t*)0x7fff001fee36 = t476;
    *(uint8_t*)0x7fff001fee35 = t477;
    *(uint8_t*)0x7fff001fee34 = t478;
    *(uint8_t*)0x7fff001fee33 = t479;
    *(uint8_t*)0x7fff001fee32 = t480;
    *(uint8_t*)0x7fff001fee31 = t481;
    *(uint64_t*)0x7fff001fee30 = v8559;

    // 0x180c432a5: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v8586;

    // 0x180c432ae: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t482;
    *(uint8_t*)0x7fff001fee1e = t483;
    *(uint8_t*)0x7fff001fee1d = t484;
    *(uint8_t*)0x7fff001fee1c = t485;
    *(uint8_t*)0x7fff001fee1b = t486;
    *(uint8_t*)0x7fff001fee1a = t487;
    *(uint8_t*)0x7fff001fee19 = t488;
    *(uint64_t*)0x7fff001fee18 = v8599;

    // 0x180c432b7: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t489;
    *(uint8_t*)0x7fff001fee16 = t490;
    *(uint8_t*)0x7fff001fee15 = t491;
    *(uint8_t*)0x7fff001fee14 = t492;
    *(uint8_t*)0x7fff001fee13 = t493;
    *(uint8_t*)0x7fff001fee12 = t494;
    *(uint8_t*)0x7fff001fee11 = t495;
    *(uint64_t*)0x7fff001fee10 = v8612;

    // 0x180c432e4: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbaf78d5abd98cd21;

    // 0x180c432ed: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8655;

    // 0x180c432fe: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbaf78d5abd98cd22;

    // 0x180c4332a: mov qword ptr [rbp - 0xe0], rsi
    *(uint64_t*)0x7fff001fed50 = v8721;

    // 0x180c43358: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t496;
    *(uint8_t*)0x7fff001fee06 = t497;
    *(uint8_t*)0x7fff001fee05 = t498;
    *(uint8_t*)0x7fff001fee04 = t499;
    *(uint8_t*)0x7fff001fee03 = t500;
    *(uint8_t*)0x7fff001fee02 = t501;
    *(uint8_t*)0x7fff001fee01 = t502;
    *(uint64_t*)0x7fff001fee00 = v8773;

    // 0x180c43364: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t503;
    *(uint8_t*)0x7fff001fedf6 = t504;
    *(uint8_t*)0x7fff001fedf5 = t505;
    *(uint8_t*)0x7fff001fedf4 = t506;
    *(uint8_t*)0x7fff001fedf3 = t507;
    *(uint8_t*)0x7fff001fedf2 = t508;
    *(uint8_t*)0x7fff001fedf1 = t509;
    *(uint64_t*)0x7fff001fedf0 = v8786;

    // 0x180c43370: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t510;
    *(uint8_t*)0x7fff001fed5e = t511;
    *(uint8_t*)0x7fff001fed5d = t512;
    *(uint8_t*)0x7fff001fed5c = t513;
    *(uint8_t*)0x7fff001fed5b = t514;
    *(uint8_t*)0x7fff001fed5a = t515;
    *(uint8_t*)0x7fff001fed59 = t516;
    *(uint64_t*)0x7fff001fed58 = v8799;

    // 0x180c4337f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t517;
    *(uint8_t*)0x7fff001fedee = t518;
    *(uint8_t*)0x7fff001feded = t519;
    *(uint8_t*)0x7fff001fedec = t520;
    *(uint8_t*)0x7fff001fedeb = t521;
    *(uint8_t*)0x7fff001fedea = t522;
    *(uint8_t*)0x7fff001fede9 = t523;
    *(uint64_t*)0x7fff001fede8 = v8812;

    // 0x180c4338b: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v8825;

    // 0x180c4339c: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v8840;

    // 0x180c433ca: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x78ccc7df4128cf60;

    // 0x180c433e5: mov qword ptr [rbp - 0xd0], r15
    *(uint8_t*)0x7fff001fed67 = t524;
    *(uint8_t*)0x7fff001fed66 = t525;
    *(uint8_t*)0x7fff001fed65 = t526;
    *(uint8_t*)0x7fff001fed64 = t527;
    *(uint8_t*)0x7fff001fed63 = t528;
    *(uint8_t*)0x7fff001fed62 = t529;
    *(uint8_t*)0x7fff001fed61 = t530;
    *(uint64_t*)0x7fff001fed60 = v8625;

    // 0x180c43419: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8756;

    // 0x180c43432: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v9002;

    // 0x180c43478: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x888a80a4a3;

    // 0x180c43481: cmp r11, r8
    *(bytes<0>*)<sym> = 0x15014842;

    // 0x180c43494: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v9139;

    // 0x180c434bf: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t531;
    *(uint8_t*)0x7fff001fee2e = t532;
    *(uint8_t*)0x7fff001fee2d = t533;
    *(uint8_t*)0x7fff001fee2c = t534;
    *(uint8_t*)0x7fff001fee2b = t535;
    *(uint8_t*)0x7fff001fee2a = t536;
    *(uint8_t*)0x7fff001fee29 = t537;
    *(uint64_t*)0x7fff001fee28 = v9196;

    // 0x180c435ed: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9915274a0b640163;

    // 0x180c435fb: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9560;

    // 0x180c436ae: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v9769;

    // 0x180c436e5: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v8282;

    // 0x180c43704: mov qword ptr [rcx + rsi], rax
    *(uint64_t*)0x7fff001fed48 = v9863;

    // 0x180c43721: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1bb775c398b88322;

    // 0x180c43753: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v9962;

    // 0x180c43761: mov qword ptr [rbp - 0xc0], r9
    *(uint64_t*)0x7fff001fed70 = v9991;

    // 0x180c4384e: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v10261;

    // 0x180c4389d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb738b5a0a2aca925;

    // 0x180c438d2: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v10415;

    // 0x180c43907: cmp r14, rax
    *(bytes<0>*)<sym> = 0x2ba2027c76981d88;

    // 0x180c43a13: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v10790;

    // 0x180c43a52: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v10844;

    // 0x180c43a5c: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t545;
    *(uint8_t*)0x7fff001fee2e = t546;
    *(uint8_t*)0x7fff001fee2d = t547;
    *(uint8_t*)0x7fff001fee2c = t548;
    *(uint8_t*)0x7fff001fee2b = t549;
    *(uint8_t*)0x7fff001fee2a = t550;
    *(uint8_t*)0x7fff001fee29 = t551;
    *(uint64_t*)0x7fff001fee28 = v10865;

    // 0x180c43ac6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11016;

    // 0x180c43b4c: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v11120;

    // 0x180c43b6b: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v11147;

    // 0x180c43b89: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v11188;

    // 0x180c43bab: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t552;
    *(uint8_t*)0x7fff001fee16 = t553;
    *(uint8_t*)0x7fff001fee15 = t554;
    *(uint8_t*)0x7fff001fee14 = t555;
    *(uint8_t*)0x7fff001fee13 = t556;
    *(uint8_t*)0x7fff001fee12 = t557;
    *(uint8_t*)0x7fff001fee11 = t558;
    *(uint64_t*)0x7fff001fee10 = v11243;

    // 0x180c43bca: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v11281;

    // 0x180c43c15: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v11368;

    // 0x180c43c21: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v11385;

    // 0x180c43c52: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v11447;

    // 0x180c43c81: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11503;

    // 0x180c43cbf: mov qword ptr [r12], r14
    *(uint64_t*)0x7fff001fee40 = v11579;

    // 0x180c43cc3: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t559;
    *(uint8_t*)0x7fff001fee7e = t560;
    *(uint8_t*)0x7fff001fee7d = t561;
    *(uint8_t*)0x7fff001fee7c = t562;
    *(uint8_t*)0x7fff001fee7b = t563;
    *(uint8_t*)0x7fff001fee7a = t564;
    *(uint8_t*)0x7fff001fee79 = t565;
    *(uint64_t*)0x7fff001fee78 = v11569;

    // 0x180c43d07: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t566;
    *(uint8_t*)0x7fff001feebe = t567;
    *(uint8_t*)0x7fff001feebd = t568;
    *(uint8_t*)0x7fff001feebc = t569;
    *(uint8_t*)0x7fff001feebb = t570;
    *(uint8_t*)0x7fff001feeba = t571;
    *(uint8_t*)0x7fff001feeb9 = t572;
    *(uint64_t*)0x7fff001feeb8 = v11687;

    // 0x180c43d36: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t573;
    *(uint8_t*)0x7fff001feec6 = t574;
    *(uint8_t*)0x7fff001feec5 = t575;
    *(uint8_t*)0x7fff001feec4 = t576;
    *(uint8_t*)0x7fff001feec3 = t577;
    *(uint8_t*)0x7fff001feec2 = t578;
    *(uint8_t*)0x7fff001feec1 = t579;
    *(uint64_t*)0x7fff001feec0 = v11758;

    // 0x180c43d8e: mov qword ptr [r12 + 0xc8], rdi
    *(uint8_t*)0x7fff001fef0f = t580;
    *(uint8_t*)0x7fff001fef0e = t581;
    *(uint8_t*)0x7fff001fef0d = t582;
    *(uint8_t*)0x7fff001fef0c = t583;
    *(uint8_t*)0x7fff001fef0b = t584;
    *(uint8_t*)0x7fff001fef0a = t585;
    *(uint8_t*)0x7fff001fef09 = t586;
    *(uint64_t*)0x7fff001fef08 = v11854;

    // 0x180c43df2: mov qword ptr [r12 + 0x170], r8
    *(uint64_t*)0x7fff001fefb0 = v11965;

    // 0x180c43e26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12016;

    // 0x180c43e42: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v12045;

    // 0x18066f449: push rbp
    *(uint8_t*)0x7fff001fee37 = t587;
    *(uint8_t*)0x7fff001fee36 = t588;
    *(uint8_t*)0x7fff001fee35 = t589;
    *(uint8_t*)0x7fff001fee34 = t590;
    *(uint8_t*)0x7fff001fee33 = t591;
    *(uint8_t*)0x7fff001fee32 = t592;
    *(uint8_t*)0x7fff001fee31 = t593;
    *(uint64_t*)0x7fff001fee30 = v12160;

    // 0x18066f45c: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v12187;

    // 0x18066f48a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t594;
    *(uint8_t*)0x7fff001fee1e = t595;
    *(uint8_t*)0x7fff001fee1d = t596;
    *(uint8_t*)0x7fff001fee1c = t597;
    *(uint8_t*)0x7fff001fee1b = t598;
    *(uint8_t*)0x7fff001fee1a = t599;
    *(uint8_t*)0x7fff001fee19 = t600;
    *(uint64_t*)0x7fff001fee18 = v12215;

    // 0x18066f48e: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = t601;
    *(uint8_t*)0x7fff001fedee = t602;
    *(uint8_t*)0x7fff001feded = t603;
    *(uint8_t*)0x7fff001fedec = t604;
    *(uint8_t*)0x7fff001fedeb = t605;
    *(uint8_t*)0x7fff001fedea = t606;
    *(uint8_t*)0x7fff001fede9 = t607;
    *(uint64_t*)0x7fff001fede8 = v12200;

    // 0x18066f4a6: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v12257;

    // 0x18066f559: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v12395;

    // 0x18066f572: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12491;

    // 0x18066f5bb: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v12578;

    // 0x18066f5ee: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v12638;

    // 0x18066f667: mov qword ptr [rbp - 0xa0], r9
    *(uint64_t*)0x7fff001fed90 = v12663;

    // 0x18066f680: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v12821;

    // 0x18066f6c3: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v12901;

    // 0x18066f6d5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12933;

    // 0x18066f741: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v12278;

    // 0x18066f774: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v13046;

    // 0x18066f7db: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v13249;

    // 0x18066f7e5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13267;

    // 0x18066f7f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc5929de35d39b800;

    // 0x18066f802: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v13306;

    // 0x18066f838: test rax, rax
    *(bytes<0>*)<sym> = v13155;

    // 0x18066f840: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13402;

    // 0x18066f857: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1;
    *(uint8_t*)0x7fff001fecfb = 0x7f;
    *(uint8_t*)0x7fff001fecfa = 0xff;
    *(uint8_t*)0x7fff001fecf9 = 0xb6;
    *(uint64_t*)0x7fff001fecf8 = v13426;

    // 0x18066f862: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x61;
    *(uint8_t*)0x7fff001fed56 = 0x98;
    *(uint8_t*)0x7fff001fed55 = 0x5d;
    *(uint8_t*)0x7fff001fed54 = 0x81;
    *(uint64_t*)0x7fff001fed50 = v13445;

    // 0x18066f86e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t608;
    *(uint8_t*)0x7fff001fedc6 = t609;
    *(uint8_t*)0x7fff001fedc5 = t610;
    *(uint8_t*)0x7fff001fedc4 = t611;
    *(uint8_t*)0x7fff001fedc3 = t612;
    *(uint8_t*)0x7fff001fedc2 = t613;
    *(uint8_t*)0x7fff001fedc1 = t614;
    *(uint64_t*)0x7fff001fedc0 = v13458;

    // 0x18066f877: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t615;
    *(uint8_t*)0x7fff001fed2e = t616;
    *(uint8_t*)0x7fff001fed2d = t617;
    *(uint8_t*)0x7fff001fed2c = t618;
    *(uint8_t*)0x7fff001fed2b = t619;
    *(uint8_t*)0x7fff001fed2a = t620;
    *(uint8_t*)0x7fff001fed29 = t621;
    *(uint64_t*)0x7fff001fed28 = v13471;

    // 0x18066f886: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t622;
    *(uint8_t*)0x7fff001fed26 = t623;
    *(uint8_t*)0x7fff001fed25 = t624;
    *(uint8_t*)0x7fff001fed24 = t625;
    *(uint8_t*)0x7fff001fed23 = t626;
    *(uint8_t*)0x7fff001fed22 = t627;
    *(uint8_t*)0x7fff001fed21 = t628;
    *(uint64_t*)0x7fff001fed20 = v13484;

    // 0x18066f895: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t629;
    *(uint8_t*)0x7fff001fed6e = t630;
    *(uint8_t*)0x7fff001fed6d = t631;
    *(uint8_t*)0x7fff001fed6c = t632;
    *(uint8_t*)0x7fff001fed6b = t633;
    *(uint8_t*)0x7fff001fed6a = t634;
    *(uint8_t*)0x7fff001fed69 = t635;
    *(uint64_t*)0x7fff001fed68 = v13497;

    // 0x18066f8a4: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v13510;

    // 0x18066f8b0: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t636;
    *(uint8_t*)0x7fff001fed16 = t637;
    *(uint8_t*)0x7fff001fed15 = t638;
    *(uint8_t*)0x7fff001fed14 = t639;
    *(uint8_t*)0x7fff001fed13 = t640;
    *(uint8_t*)0x7fff001fed12 = t641;
    *(uint8_t*)0x7fff001fed11 = t642;
    *(uint64_t*)0x7fff001fed10 = v13523;

    // 0x18066f8bf: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v13536;

    // 0x18066fa32: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x18066fa39: cmp r8, rdi
    *(bytes<0>*)<sym> = v13927;

    // 0x18066fa7e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v14087;

    // 0x18066fad9: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x6d;
    *(uint8_t*)0x7fff001fed86 = 0x17;
    *(uint8_t*)0x7fff001fed85 = 0x5f;
    *(uint8_t*)0x7fff001fed84 = 0x75;
    *(uint64_t*)0x7fff001fed80 = v13555;

    // 0x18066fb0a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v14250;

    // 0x18066fb1b: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v14270;

    // 0x18066fb35: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t643;
    *(uint8_t*)0x7fff001fee26 = t644;
    *(uint8_t*)0x7fff001fee25 = t645;
    *(uint8_t*)0x7fff001fee24 = t646;
    *(uint8_t*)0x7fff001fee23 = t647;
    *(uint8_t*)0x7fff001fee22 = t648;
    *(uint8_t*)0x7fff001fee21 = t649;
    *(uint64_t*)0x7fff001fee20 = v14308;

    // 0x18066fb39: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v14144;

    // 0x18066fb58: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18066fb68: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14144;

    // 0x18066fb76: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v14390;

    // 0x18066fb7a: mov qword ptr [rbp - 0x118], r12
    *(uint64_t*)0x7fff001fed18 = v11577;

    // 0x18066fb8e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14423;

    // 0x18066fbac: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v14443;

    // 0x18066fbd6: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v14526;

    // 0x18066fbea: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v13551;

    // 0x18066fc2d: cmp rcx, rdx
    *(bytes<0>*)<sym> = v14518;

    // 0x18066fc6f: cmp r14, rdx
    *(bytes<0>*)<sym> = v14753;

    // 0x18066fc9f: cmp rdx, rdi
    *(bytes<0>*)<sym> = v14815;

    // 0x18066fcc8: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v14880;

    // 0x18066fcd5: cmp rdx, r10
    *(bytes<0>*)<sym> = v14880;

    // 0x18066fce3: mov qword ptr [rbp - 0xe8], r15
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint64_t*)0x7fff001fed48 = v14930;

    // 0x18066fcf1: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v14950;

    // 0x18066fd03: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v14978;

    // 0x18066fd0f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14998;

    // 0x18066fd13: cmp rdi, r10
    *(bytes<0>*)<sym> = v14978;

    // 0x18066fd19: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v15024;

    // 0x18066fe70: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t650;
    *(uint8_t*)0x7fff001fee0e = t651;
    *(uint8_t*)0x7fff001fee0d = t652;
    *(uint8_t*)0x7fff001fee0c = t653;
    *(uint8_t*)0x7fff001fee0b = t654;
    *(uint8_t*)0x7fff001fee0a = t655;
    *(uint8_t*)0x7fff001fee09 = t656;
    *(uint64_t*)0x7fff001fee08 = v15452;

    // 0x18066fee8: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t657;
    *(uint8_t*)0x7fff001fedae = t658;
    *(uint8_t*)0x7fff001fedad = t659;
    *(uint8_t*)0x7fff001fedac = t660;
    *(uint8_t*)0x7fff001fedab = t661;
    *(uint8_t*)0x7fff001fedaa = t662;
    *(uint8_t*)0x7fff001feda9 = t663;
    *(uint64_t*)0x7fff001feda8 = v15593;

    // 0x18066ff3a: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v12901;

    // 0x18067003e: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v15745;

    // 0x180670047: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v15997;

    // 0x18067008e: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v16077;

    // 0x1806700a5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16106;

    // 0x180670139: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v16278;

    // 0x180670144: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v16303;

    // 0x18067014b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v16316;

    // 0x1806701ed: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v16510;

    // 0x180670237: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x653b514e5bd5772b;

    // 0x18067024b: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v16617;

    // 0x18067027b: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8b = 0x22;
    *(uint8_t*)0x7fff001fed8a = 0x1d;
    *(uint8_t*)0x7fff001fed89 = 0xe8;
    *(uint64_t*)0x7fff001fed88 = v16686;

    // 0x1806702bc: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0xa1;
    *(uint8_t*)0x7fff001feda6 = 0x6;
    *(uint8_t*)0x7fff001feda5 = 0xa7;
    *(uint8_t*)0x7fff001feda4 = 0xd1;
    *(uint64_t*)0x7fff001feda0 = v16778;

    // 0x1806702d5: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v16808;

    // 0x1806702f1: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t664;
    *(uint8_t*)0x7fff001fedbe = t665;
    *(uint8_t*)0x7fff001fedbd = t666;
    *(uint8_t*)0x7fff001fedbc = t667;
    *(uint8_t*)0x7fff001fedbb = t668;
    *(uint8_t*)0x7fff001fedba = t669;
    *(uint8_t*)0x7fff001fedb9 = t670;
    *(uint64_t*)0x7fff001fedb8 = v16834;

    // 0x1806702fc: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v16851;

    // 0x180670353: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180670359: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x159f540f;

    // 0x180670396: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806703a0: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x3686152;

    // 0x1806703b8: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17125;

    // 0x180670484: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18067048b: cmp rdx, r10
    *(bytes<0>*)<sym> = v17377;

    // 0x1806704d3: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x1806704d9: cmp rcx, r13
    *(bytes<0>*)<sym> = v17468;

    // 0x180670542: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t671;
    *(uint8_t*)0x7fff001fedc6 = t672;
    *(uint8_t*)0x7fff001fedc5 = t673;
    *(uint8_t*)0x7fff001fedc4 = t674;
    *(uint8_t*)0x7fff001fedc3 = t675;
    *(uint8_t*)0x7fff001fedc2 = t676;
    *(uint8_t*)0x7fff001fedc1 = t677;
    *(uint64_t*)0x7fff001fedc0 = v17712;

    // 0x1806705c4: lea r12d, [rdx + rax]
    *(bytes<0>*)<sym> = t678;

    // 0x1806705c8: and r12d, r15d
    *(bytes<0>*)<sym> = t679;

    // 0x1806705e4: cmp esi, r12d
    *(bytes<0>*)<sym> = t680;

    // 0x1806705ea: add r10d, edx
    *(bytes<0>*)<sym> = t681;

    // 0x1806705f0: and r15d, edi
    *(bytes<0>*)<sym> = t682;

    // 0x180670605: cmp r13d, r15d
    *(bytes<0>*)<sym> = t683;

    // 0x180670621: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t684;

    // 0x180670641: movzx eax, dl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x18067066d: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17975;

    // 0x1806706a9: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806706b2: cmp rdi, r15
    *(bytes<0>*)<sym> = 0x0;

    // 0x180670725: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x77;
    *(uint8_t*)0x7fff001fedee = 0x28;
    *(uint8_t*)0x7fff001feded = 0x98;
    *(uint8_t*)0x7fff001fedec = 0x54;
    *(uint64_t*)0x7fff001fede8 = v18339;

    // 0x1806707a9: cmp r8, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v18455;

    // 0x1806707ee: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v18509;

    // 0x1806708d5: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t687;
    *(uint8_t*)0x7fff001fed6e = t688;
    *(uint8_t*)0x7fff001fed6d = t689;
    *(uint8_t*)0x7fff001fed6c = t690;
    *(uint8_t*)0x7fff001fed6b = t691;
    *(uint8_t*)0x7fff001fed6a = t692;
    *(uint8_t*)0x7fff001fed69 = t693;
    *(uint64_t*)0x7fff001fed68 = v18863;

    // 0x1806709d3: mov qword ptr [r12], rbx
    *(uint64_t*)0x7fff001fee40 = v19178;

    // 0x1806709db: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t694;
    *(uint8_t*)0x7fff001fee7e = t695;
    *(uint8_t*)0x7fff001fee7d = t696;
    *(uint8_t*)0x7fff001fee7c = t697;
    *(uint8_t*)0x7fff001fee7b = t698;
    *(uint8_t*)0x7fff001fee7a = t699;
    *(uint8_t*)0x7fff001fee79 = t700;
    *(uint64_t*)0x7fff001fee78 = v19191;

    // 0x1806709e0: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t701;
    *(uint8_t*)0x7fff001feebe = t702;
    *(uint8_t*)0x7fff001feebd = t703;
    *(uint8_t*)0x7fff001feebc = t704;
    *(uint8_t*)0x7fff001feebb = t705;
    *(uint8_t*)0x7fff001feeba = t706;
    *(uint8_t*)0x7fff001feeb9 = t707;
    *(uint64_t*)0x7fff001feeb8 = v18329;

    // 0x1806709e5: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t708;
    *(uint8_t*)0x7fff001feec6 = t709;
    *(uint8_t*)0x7fff001feec5 = t710;
    *(uint8_t*)0x7fff001feec4 = t711;
    *(uint8_t*)0x7fff001feec3 = t712;
    *(uint8_t*)0x7fff001feec2 = t713;
    *(uint8_t*)0x7fff001feec1 = t714;
    *(uint64_t*)0x7fff001feec0 = v18701;

    // 0x1806709f4: mov qword ptr [r12 + 0xb8], rdi
    *(uint8_t*)0x7fff001feeff = t715;
    *(uint8_t*)0x7fff001feefe = t716;
    *(uint8_t*)0x7fff001feefd = t717;
    *(uint8_t*)0x7fff001feefc = t718;
    *(uint8_t*)0x7fff001feefb = t719;
    *(uint8_t*)0x7fff001feefa = t720;
    *(uint8_t*)0x7fff001feef9 = t721;
    *(uint64_t*)0x7fff001feef8 = v19226;

    // 0x1806709fc: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t722;
    *(uint8_t*)0x7fff001fef0e = t723;
    *(uint8_t*)0x7fff001fef0d = t724;
    *(uint8_t*)0x7fff001fef0c = t725;
    *(uint8_t*)0x7fff001fef0b = t726;
    *(uint8_t*)0x7fff001fef0a = t727;
    *(uint8_t*)0x7fff001fef09 = t728;
    *(uint64_t*)0x7fff001fef08 = v19112;

    // 0x180670a25: mov qword ptr [r12 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v19282;

    // 0x180670aae: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v19470;

    // 0x180670afc: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v19547;

    // 0x180670b0e: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xa7;
    *(uint8_t*)0x7fff001fefe6 = 0xf;
    *(uint8_t*)0x7fff001fefe5 = 0xc0;
    *(uint8_t*)0x7fff001fefe3 = 0xf3;
    *(uint8_t*)0x7fff001fefe2 = 0x6d;
    *(uint8_t*)0x7fff001fefe1 = 0x9;
    *(uint64_t*)0x7fff001fefe0 = v19566;

    // 0x180670b20: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0x39;
    *(uint8_t*)0x7fff001fefee = 0x54;
    *(uint8_t*)0x7fff001fefed = 0x15;
    *(uint8_t*)0x7fff001fefeb = 0x87;
    *(uint8_t*)0x7fff001fefea = 0x72;
    *(uint8_t*)0x7fff001fefe9 = 0x9d;
    *(uint64_t*)0x7fff001fefe8 = v19579;

    // 0x180670b35: mov qword ptr [r12 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0xd6;
    *(uint8_t*)0x7fff001feff6 = 0x9;
    *(uint8_t*)0x7fff001feff5 = 0xe2;
    *(uint8_t*)0x7fff001feff4 = 0x56;
    *(uint8_t*)0x7fff001feff3 = 0x13;
    *(uint8_t*)0x7fff001feff2 = 0x90;
    *(uint8_t*)0x7fff001feff1 = 0xa2;
    *(uint64_t*)0x7fff001feff0 = v19594;

    // 0x1803a0ad6: call 0x1802925d0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = 0x1803a0adb;

    // 0x1802925dd: movzx edx, dl
    *(bytes<0>*)<sym> = t729;
    *(bytes<0>*)<sym> = t730;

    // 0x1802925ee: movq xmm0, r11
    *(bytes<0>*)<sym> = t731;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t732;

    // 0x180292680: punpcklqdq xmm0, xmm0
    *(bytes<0>*)<sym> = t733;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t734;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = t735;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t230;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x36f = t736;
    *(uint8_t*)0x36e = t737;
    *(uint8_t*)0x36d = t738;
    *(uint8_t*)0x36c = t739;
    *(uint8_t*)0x36b = t740;
    *(uint8_t*)0x36a = t741;
    *(uint8_t*)0x369 = t742;
    *(uint8_t*)0x368 = t743;
    *(uint8_t*)0x367 = t736;
    *(uint8_t*)0x366 = t737;
    *(uint8_t*)0x365 = t738;
    *(uint8_t*)0x364 = t739;
    *(uint8_t*)0x363 = t740;
    *(uint8_t*)0x362 = t741;
    *(uint8_t*)0x361 = t742;
    *(uint128_t*)0x360 = v19911;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x37f = t736;
    *(uint8_t*)0x37e = t737;
    *(uint8_t*)0x37d = t738;
    *(uint8_t*)0x37c = t739;
    *(uint8_t*)0x37b = t740;
    *(uint8_t*)0x37a = t741;
    *(uint8_t*)0x379 = t742;
    *(uint8_t*)0x378 = t743;
    *(uint8_t*)0x377 = t736;
    *(uint8_t*)0x376 = t737;
    *(uint8_t*)0x375 = t738;
    *(uint8_t*)0x374 = t739;
    *(uint8_t*)0x373 = t740;
    *(uint8_t*)0x372 = t741;
    *(uint8_t*)0x371 = t742;
    *(uint128_t*)0x370 = v19911;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x38f = t736;
    *(uint8_t*)0x38e = t737;
    *(uint8_t*)0x38d = t738;
    *(uint8_t*)0x38c = t739;
    *(uint8_t*)0x38b = t740;
    *(uint8_t*)0x38a = t741;
    *(uint8_t*)0x389 = t742;
    *(uint8_t*)0x388 = t743;
    *(uint8_t*)0x387 = t736;
    *(uint8_t*)0x386 = t737;
    *(uint8_t*)0x385 = t738;
    *(uint8_t*)0x384 = t739;
    *(uint8_t*)0x383 = t740;
    *(uint8_t*)0x382 = t741;
    *(uint8_t*)0x381 = t742;
    *(uint128_t*)0x380 = v19911;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x39f = t736;
    *(uint8_t*)0x39e = t737;
    *(uint8_t*)0x39d = t738;
    *(uint8_t*)0x39c = t739;
    *(uint8_t*)0x39b = t740;
    *(uint8_t*)0x39a = t741;
    *(uint8_t*)0x399 = t742;
    *(uint8_t*)0x398 = t743;
    *(uint8_t*)0x397 = t736;
    *(uint8_t*)0x396 = t737;
    *(uint8_t*)0x395 = t738;
    *(uint8_t*)0x394 = t739;
    *(uint8_t*)0x393 = t740;
    *(uint8_t*)0x392 = t741;
    *(uint8_t*)0x391 = t742;
    *(uint128_t*)0x390 = v19911;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x3af = t736;
    *(uint8_t*)0x3ae = t737;
    *(uint8_t*)0x3ad = t738;
    *(uint8_t*)0x3ac = t739;
    *(uint8_t*)0x3ab = t740;
    *(uint8_t*)0x3aa = t741;
    *(uint8_t*)0x3a9 = t742;
    *(uint8_t*)0x3a8 = t743;
    *(uint8_t*)0x3a7 = t736;
    *(uint8_t*)0x3a6 = t737;
    *(uint8_t*)0x3a5 = t738;
    *(uint8_t*)0x3a4 = t739;
    *(uint8_t*)0x3a3 = t740;
    *(uint8_t*)0x3a2 = t741;
    *(uint8_t*)0x3a1 = t742;
    *(uint128_t*)0x3a0 = v19911;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x3bf = t736;
    *(uint8_t*)0x3be = t737;
    *(uint8_t*)0x3bd = t738;
    *(uint8_t*)0x3bc = t739;
    *(uint8_t*)0x3bb = t740;
    *(uint8_t*)0x3ba = t741;
    *(uint8_t*)0x3b9 = t742;
    *(uint8_t*)0x3b8 = t743;
    *(uint8_t*)0x3b7 = t736;
    *(uint8_t*)0x3b6 = t737;
    *(uint8_t*)0x3b5 = t738;
    *(uint8_t*)0x3b4 = t739;
    *(uint8_t*)0x3b3 = t740;
    *(uint8_t*)0x3b2 = t741;
    *(uint8_t*)0x3b1 = t742;
    *(uint128_t*)0x3b0 = v19911;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x3cf = t736;
    *(uint8_t*)0x3ce = t737;
    *(uint8_t*)0x3cd = t738;
    *(uint8_t*)0x3cc = t739;
    *(uint8_t*)0x3cb = t740;
    *(uint8_t*)0x3ca = t741;
    *(uint8_t*)0x3c9 = t742;
    *(uint8_t*)0x3c8 = t743;
    *(uint8_t*)0x3c7 = t736;
    *(uint8_t*)0x3c6 = t737;
    *(uint8_t*)0x3c5 = t738;
    *(uint8_t*)0x3c4 = t739;
    *(uint8_t*)0x3c3 = t740;
    *(uint8_t*)0x3c2 = t741;
    *(uint8_t*)0x3c1 = t742;
    *(uint128_t*)0x3c0 = v19911;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x3df = t736;
    *(uint8_t*)0x3de = t737;
    *(uint8_t*)0x3dd = t738;
    *(uint8_t*)0x3dc = t739;
    *(uint8_t*)0x3db = t740;
    *(uint8_t*)0x3da = t741;
    *(uint8_t*)0x3d9 = t742;
    *(uint8_t*)0x3d8 = t743;
    *(uint8_t*)0x3d7 = t736;
    *(uint8_t*)0x3d6 = t737;
    *(uint8_t*)0x3d5 = t738;
    *(uint8_t*)0x3d4 = t739;
    *(uint8_t*)0x3d3 = t740;
    *(uint8_t*)0x3d2 = t741;
    *(uint8_t*)0x3d1 = t742;
    *(uint128_t*)0x3d0 = v19911;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t232;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x3ef = t736;
    *(uint8_t*)0x3ee = t737;
    *(uint8_t*)0x3ed = t738;
    *(uint8_t*)0x3ec = t739;
    *(uint8_t*)0x3eb = t740;
    *(uint8_t*)0x3ea = t741;
    *(uint8_t*)0x3e9 = t742;
    *(uint8_t*)0x3e8 = t743;
    *(uint8_t*)0x3e7 = t736;
    *(uint8_t*)0x3e6 = t737;
    *(uint8_t*)0x3e5 = t738;
    *(uint8_t*)0x3e4 = t739;
    *(uint8_t*)0x3e3 = t740;
    *(uint8_t*)0x3e2 = t741;
    *(uint8_t*)0x3e1 = t742;
    *(uint128_t*)0x3e0 = v19911;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x3ff = t736;
    *(uint8_t*)0x3fe = t737;
    *(uint8_t*)0x3fd = t738;
    *(uint8_t*)0x3fc = t739;
    *(uint8_t*)0x3fb = t740;
    *(uint8_t*)0x3fa = t741;
    *(uint8_t*)0x3f9 = t742;
    *(uint8_t*)0x3f8 = t743;
    *(uint8_t*)0x3f7 = t736;
    *(uint8_t*)0x3f6 = t737;
    *(uint8_t*)0x3f5 = t738;
    *(uint8_t*)0x3f4 = t739;
    *(uint8_t*)0x3f3 = t740;
    *(uint8_t*)0x3f2 = t741;
    *(uint8_t*)0x3f1 = t742;
    *(uint128_t*)0x3f0 = v19911;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x40f = t736;
    *(uint8_t*)0x40e = t737;
    *(uint8_t*)0x40d = t738;
    *(uint8_t*)0x40c = t739;
    *(uint8_t*)0x40b = t740;
    *(uint8_t*)0x40a = t741;
    *(uint8_t*)0x409 = t742;
    *(uint8_t*)0x408 = t743;
    *(uint8_t*)0x407 = t736;
    *(uint8_t*)0x406 = t737;
    *(uint8_t*)0x405 = t738;
    *(uint8_t*)0x404 = t739;
    *(uint8_t*)0x403 = t740;
    *(uint8_t*)0x402 = t741;
    *(uint8_t*)0x401 = t742;
    *(uint128_t*)0x400 = v19911;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x41f = t736;
    *(uint8_t*)0x41e = t737;
    *(uint8_t*)0x41d = t738;
    *(uint8_t*)0x41c = t739;
    *(uint8_t*)0x41b = t740;
    *(uint8_t*)0x41a = t741;
    *(uint8_t*)0x419 = t742;
    *(uint8_t*)0x418 = t743;
    *(uint8_t*)0x417 = t736;
    *(uint8_t*)0x416 = t737;
    *(uint8_t*)0x415 = t738;
    *(uint8_t*)0x414 = t739;
    *(uint8_t*)0x413 = t740;
    *(uint8_t*)0x412 = t741;
    *(uint8_t*)0x411 = t742;
    *(uint128_t*)0x410 = v19911;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x42f = t736;
    *(uint8_t*)0x42e = t737;
    *(uint8_t*)0x42d = t738;
    *(uint8_t*)0x42c = t739;
    *(uint8_t*)0x42b = t740;
    *(uint8_t*)0x42a = t741;
    *(uint8_t*)0x429 = t742;
    *(uint8_t*)0x428 = t743;
    *(uint8_t*)0x427 = t736;
    *(uint8_t*)0x426 = t737;
    *(uint8_t*)0x425 = t738;
    *(uint8_t*)0x424 = t739;
    *(uint8_t*)0x423 = t740;
    *(uint8_t*)0x422 = t741;
    *(uint8_t*)0x421 = t742;
    *(uint128_t*)0x420 = v19911;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x43f = t736;
    *(uint8_t*)0x43e = t737;
    *(uint8_t*)0x43d = t738;
    *(uint8_t*)0x43c = t739;
    *(uint8_t*)0x43b = t740;
    *(uint8_t*)0x43a = t741;
    *(uint8_t*)0x439 = t742;
    *(uint8_t*)0x438 = t743;
    *(uint8_t*)0x437 = t736;
    *(uint8_t*)0x436 = t737;
    *(uint8_t*)0x435 = t738;
    *(uint8_t*)0x434 = t739;
    *(uint8_t*)0x433 = t740;
    *(uint8_t*)0x432 = t741;
    *(uint8_t*)0x431 = t742;
    *(uint128_t*)0x430 = v19911;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x44f = t736;
    *(uint8_t*)0x44e = t737;
    *(uint8_t*)0x44d = t738;
    *(uint8_t*)0x44c = t739;
    *(uint8_t*)0x44b = t740;
    *(uint8_t*)0x44a = t741;
    *(uint8_t*)0x449 = t742;
    *(uint8_t*)0x448 = t743;
    *(uint8_t*)0x447 = t736;
    *(uint8_t*)0x446 = t737;
    *(uint8_t*)0x445 = t738;
    *(uint8_t*)0x444 = t739;
    *(uint8_t*)0x443 = t740;
    *(uint8_t*)0x442 = t741;
    *(uint8_t*)0x441 = t742;
    *(uint128_t*)0x440 = v19911;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x45f = t736;
    *(uint8_t*)0x45e = t737;
    *(uint8_t*)0x45d = t738;
    *(uint8_t*)0x45c = t739;
    *(uint8_t*)0x45b = t740;
    *(uint8_t*)0x45a = t741;
    *(uint8_t*)0x459 = t742;
    *(uint8_t*)0x458 = t743;
    *(uint8_t*)0x457 = t736;
    *(uint8_t*)0x456 = t737;
    *(uint8_t*)0x455 = t738;
    *(uint8_t*)0x454 = t739;
    *(uint8_t*)0x453 = t740;
    *(uint8_t*)0x452 = t741;
    *(uint8_t*)0x451 = t742;
    *(uint128_t*)0x450 = v19911;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t234;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x46f = t736;
    *(uint8_t*)0x46e = t737;
    *(uint8_t*)0x46d = t738;
    *(uint8_t*)0x46c = t739;
    *(uint8_t*)0x46b = t740;
    *(uint8_t*)0x46a = t741;
    *(uint8_t*)0x469 = t742;
    *(uint8_t*)0x468 = t743;
    *(uint8_t*)0x467 = t736;
    *(uint8_t*)0x466 = t737;
    *(uint8_t*)0x465 = t738;
    *(uint8_t*)0x464 = t739;
    *(uint8_t*)0x463 = t740;
    *(uint8_t*)0x462 = t741;
    *(uint8_t*)0x461 = t742;
    *(uint128_t*)0x460 = v19911;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x47f = t736;
    *(uint8_t*)0x47e = t737;
    *(uint8_t*)0x47d = t738;
    *(uint8_t*)0x47c = t739;
    *(uint8_t*)0x47b = t740;
    *(uint8_t*)0x47a = t741;
    *(uint8_t*)0x479 = t742;
    *(uint8_t*)0x478 = t743;
    *(uint8_t*)0x477 = t736;
    *(uint8_t*)0x476 = t737;
    *(uint8_t*)0x475 = t738;
    *(uint8_t*)0x474 = t739;
    *(uint8_t*)0x473 = t740;
    *(uint8_t*)0x472 = t741;
    *(uint8_t*)0x471 = t742;
    *(uint128_t*)0x470 = v19911;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x48f = t736;
    *(uint8_t*)0x48e = t737;
    *(uint8_t*)0x48d = t738;
    *(uint8_t*)0x48c = t739;
    *(uint8_t*)0x48b = t740;
    *(uint8_t*)0x48a = t741;
    *(uint8_t*)0x489 = t742;
    *(uint8_t*)0x488 = t743;
    *(uint8_t*)0x487 = t736;
    *(uint8_t*)0x486 = t737;
    *(uint8_t*)0x485 = t738;
    *(uint8_t*)0x484 = t739;
    *(uint8_t*)0x483 = t740;
    *(uint8_t*)0x482 = t741;
    *(uint8_t*)0x481 = t742;
    *(uint128_t*)0x480 = v19911;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x49f = t736;
    *(uint8_t*)0x49e = t737;
    *(uint8_t*)0x49d = t738;
    *(uint8_t*)0x49c = t739;
    *(uint8_t*)0x49b = t740;
    *(uint8_t*)0x49a = t741;
    *(uint8_t*)0x499 = t742;
    *(uint8_t*)0x498 = t743;
    *(uint8_t*)0x497 = t736;
    *(uint8_t*)0x496 = t737;
    *(uint8_t*)0x495 = t738;
    *(uint8_t*)0x494 = t739;
    *(uint8_t*)0x493 = t740;
    *(uint8_t*)0x492 = t741;
    *(uint8_t*)0x491 = t742;
    *(uint128_t*)0x490 = v19911;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x4af = t736;
    *(uint8_t*)0x4ae = t737;
    *(uint8_t*)0x4ad = t738;
    *(uint8_t*)0x4ac = t739;
    *(uint8_t*)0x4ab = t740;
    *(uint8_t*)0x4aa = t741;
    *(uint8_t*)0x4a9 = t742;
    *(uint8_t*)0x4a8 = t743;
    *(uint8_t*)0x4a7 = t736;
    *(uint8_t*)0x4a6 = t737;
    *(uint8_t*)0x4a5 = t738;
    *(uint8_t*)0x4a4 = t739;
    *(uint8_t*)0x4a3 = t740;
    *(uint8_t*)0x4a2 = t741;
    *(uint8_t*)0x4a1 = t742;
    *(uint128_t*)0x4a0 = v19911;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x4bf = t736;
    *(uint8_t*)0x4be = t737;
    *(uint8_t*)0x4bd = t738;
    *(uint8_t*)0x4bc = t739;
    *(uint8_t*)0x4bb = t740;
    *(uint8_t*)0x4ba = t741;
    *(uint8_t*)0x4b9 = t742;
    *(uint8_t*)0x4b8 = t743;
    *(uint8_t*)0x4b7 = t736;
    *(uint8_t*)0x4b6 = t737;
    *(uint8_t*)0x4b5 = t738;
    *(uint8_t*)0x4b4 = t739;
    *(uint8_t*)0x4b3 = t740;
    *(uint8_t*)0x4b2 = t741;
    *(uint8_t*)0x4b1 = t742;
    *(uint128_t*)0x4b0 = v19911;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x4cf = t736;
    *(uint8_t*)0x4ce = t737;
    *(uint8_t*)0x4cd = t738;
    *(uint8_t*)0x4cc = t739;
    *(uint8_t*)0x4cb = t740;
    *(uint8_t*)0x4ca = t741;
    *(uint8_t*)0x4c9 = t742;
    *(uint8_t*)0x4c8 = t743;
    *(uint8_t*)0x4c7 = t736;
    *(uint8_t*)0x4c6 = t737;
    *(uint8_t*)0x4c5 = t738;
    *(uint8_t*)0x4c4 = t739;
    *(uint8_t*)0x4c3 = t740;
    *(uint8_t*)0x4c2 = t741;
    *(uint8_t*)0x4c1 = t742;
    *(uint128_t*)0x4c0 = v19911;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x4df = t736;
    *(uint8_t*)0x4de = t737;
    *(uint8_t*)0x4dd = t738;
    *(uint8_t*)0x4dc = t739;
    *(uint8_t*)0x4db = t740;
    *(uint8_t*)0x4da = t741;
    *(uint8_t*)0x4d9 = t742;
    *(uint8_t*)0x4d8 = t743;
    *(uint8_t*)0x4d7 = t736;
    *(uint8_t*)0x4d6 = t737;
    *(uint8_t*)0x4d5 = t738;
    *(uint8_t*)0x4d4 = t739;
    *(uint8_t*)0x4d3 = t740;
    *(uint8_t*)0x4d2 = t741;
    *(uint8_t*)0x4d1 = t742;
    *(uint128_t*)0x4d0 = v19911;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t236;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x4ef = t736;
    *(uint8_t*)0x4ee = t737;
    *(uint8_t*)0x4ed = t738;
    *(uint8_t*)0x4ec = t739;
    *(uint8_t*)0x4eb = t740;
    *(uint8_t*)0x4ea = t741;
    *(uint8_t*)0x4e9 = t742;
    *(uint8_t*)0x4e8 = t743;
    *(uint8_t*)0x4e7 = t736;
    *(uint8_t*)0x4e6 = t737;
    *(uint8_t*)0x4e5 = t738;
    *(uint8_t*)0x4e4 = t739;
    *(uint8_t*)0x4e3 = t740;
    *(uint8_t*)0x4e2 = t741;
    *(uint8_t*)0x4e1 = t742;
    *(uint128_t*)0x4e0 = v19911;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x4ff = t736;
    *(uint8_t*)0x4fe = t737;
    *(uint8_t*)0x4fd = t738;
    *(uint8_t*)0x4fc = t739;
    *(uint8_t*)0x4fb = t740;
    *(uint8_t*)0x4fa = t741;
    *(uint8_t*)0x4f9 = t742;
    *(uint8_t*)0x4f8 = t743;
    *(uint8_t*)0x4f7 = t736;
    *(uint8_t*)0x4f6 = t737;
    *(uint8_t*)0x4f5 = t738;
    *(uint8_t*)0x4f4 = t739;
    *(uint8_t*)0x4f3 = t740;
    *(uint8_t*)0x4f2 = t741;
    *(uint8_t*)0x4f1 = t742;
    *(uint128_t*)0x4f0 = v19911;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x50f = t736;
    *(uint8_t*)0x50e = t737;
    *(uint8_t*)0x50d = t738;
    *(uint8_t*)0x50c = t739;
    *(uint8_t*)0x50b = t740;
    *(uint8_t*)0x50a = t741;
    *(uint8_t*)0x509 = t742;
    *(uint8_t*)0x508 = t743;
    *(uint8_t*)0x507 = t736;
    *(uint8_t*)0x506 = t737;
    *(uint8_t*)0x505 = t738;
    *(uint8_t*)0x504 = t739;
    *(uint8_t*)0x503 = t740;
    *(uint8_t*)0x502 = t741;
    *(uint8_t*)0x501 = t742;
    *(uint128_t*)0x500 = v19911;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x51f = t736;
    *(uint8_t*)0x51e = t737;
    *(uint8_t*)0x51d = t738;
    *(uint8_t*)0x51c = t739;
    *(uint8_t*)0x51b = t740;
    *(uint8_t*)0x51a = t741;
    *(uint8_t*)0x519 = t742;
    *(uint8_t*)0x518 = t743;
    *(uint8_t*)0x517 = t736;
    *(uint8_t*)0x516 = t737;
    *(uint8_t*)0x515 = t738;
    *(uint8_t*)0x514 = t739;
    *(uint8_t*)0x513 = t740;
    *(uint8_t*)0x512 = t741;
    *(uint8_t*)0x511 = t742;
    *(uint128_t*)0x510 = v19911;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x52f = t736;
    *(uint8_t*)0x52e = t737;
    *(uint8_t*)0x52d = t738;
    *(uint8_t*)0x52c = t739;
    *(uint8_t*)0x52b = t740;
    *(uint8_t*)0x52a = t741;
    *(uint8_t*)0x529 = t742;
    *(uint8_t*)0x528 = t743;
    *(uint8_t*)0x527 = t736;
    *(uint8_t*)0x526 = t737;
    *(uint8_t*)0x525 = t738;
    *(uint8_t*)0x524 = t739;
    *(uint8_t*)0x523 = t740;
    *(uint8_t*)0x522 = t741;
    *(uint8_t*)0x521 = t742;
    *(uint128_t*)0x520 = v19911;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x53f = t736;
    *(uint8_t*)0x53e = t737;
    *(uint8_t*)0x53d = t738;
    *(uint8_t*)0x53c = t739;
    *(uint8_t*)0x53b = t740;
    *(uint8_t*)0x53a = t741;
    *(uint8_t*)0x539 = t742;
    *(uint8_t*)0x538 = t743;
    *(uint8_t*)0x537 = t736;
    *(uint8_t*)0x536 = t737;
    *(uint8_t*)0x535 = t738;
    *(uint8_t*)0x534 = t739;
    *(uint8_t*)0x533 = t740;
    *(uint8_t*)0x532 = t741;
    *(uint8_t*)0x531 = t742;
    *(uint128_t*)0x530 = v19911;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x54f = t736;
    *(uint8_t*)0x54e = t737;
    *(uint8_t*)0x54d = t738;
    *(uint8_t*)0x54c = t739;
    *(uint8_t*)0x54b = t740;
    *(uint8_t*)0x54a = t741;
    *(uint8_t*)0x549 = t742;
    *(uint8_t*)0x548 = t743;
    *(uint8_t*)0x547 = t736;
    *(uint8_t*)0x546 = t737;
    *(uint8_t*)0x545 = t738;
    *(uint8_t*)0x544 = t739;
    *(uint8_t*)0x543 = t740;
    *(uint8_t*)0x542 = t741;
    *(uint8_t*)0x541 = t742;
    *(uint128_t*)0x540 = v19911;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x55f = t736;
    *(uint8_t*)0x55e = t737;
    *(uint8_t*)0x55d = t738;
    *(uint8_t*)0x55c = t739;
    *(uint8_t*)0x55b = t740;
    *(uint8_t*)0x55a = t741;
    *(uint8_t*)0x559 = t742;
    *(uint8_t*)0x558 = t743;
    *(uint8_t*)0x557 = t736;
    *(uint8_t*)0x556 = t737;
    *(uint8_t*)0x555 = t738;
    *(uint8_t*)0x554 = t739;
    *(uint8_t*)0x553 = t740;
    *(uint8_t*)0x552 = t741;
    *(uint8_t*)0x551 = t742;
    *(uint128_t*)0x550 = v19911;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t238;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x56f = t736;
    *(uint8_t*)0x56e = t737;
    *(uint8_t*)0x56d = t738;
    *(uint8_t*)0x56c = t739;
    *(uint8_t*)0x56b = t740;
    *(uint8_t*)0x56a = t741;
    *(uint8_t*)0x569 = t742;
    *(uint8_t*)0x568 = t743;
    *(uint8_t*)0x567 = t736;
    *(uint8_t*)0x566 = t737;
    *(uint8_t*)0x565 = t738;
    *(uint8_t*)0x564 = t739;
    *(uint8_t*)0x563 = t740;
    *(uint8_t*)0x562 = t741;
    *(uint8_t*)0x561 = t742;
    *(uint128_t*)0x560 = v19911;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x57f = t736;
    *(uint8_t*)0x57e = t737;
    *(uint8_t*)0x57d = t738;
    *(uint8_t*)0x57c = t739;
    *(uint8_t*)0x57b = t740;
    *(uint8_t*)0x57a = t741;
    *(uint8_t*)0x579 = t742;
    *(uint8_t*)0x578 = t743;
    *(uint8_t*)0x577 = t736;
    *(uint8_t*)0x576 = t737;
    *(uint8_t*)0x575 = t738;
    *(uint8_t*)0x574 = t739;
    *(uint8_t*)0x573 = t740;
    *(uint8_t*)0x572 = t741;
    *(uint8_t*)0x571 = t742;
    *(uint128_t*)0x570 = v19911;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x58f = t736;
    *(uint8_t*)0x58e = t737;
    *(uint8_t*)0x58d = t738;
    *(uint8_t*)0x58c = t739;
    *(uint8_t*)0x58b = t740;
    *(uint8_t*)0x58a = t741;
    *(uint8_t*)0x589 = t742;
    *(uint8_t*)0x588 = t743;
    *(uint8_t*)0x587 = t736;
    *(uint8_t*)0x586 = t737;
    *(uint8_t*)0x585 = t738;
    *(uint8_t*)0x584 = t739;
    *(uint8_t*)0x583 = t740;
    *(uint8_t*)0x582 = t741;
    *(uint8_t*)0x581 = t742;
    *(uint128_t*)0x580 = v19911;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x59f = t736;
    *(uint8_t*)0x59e = t737;
    *(uint8_t*)0x59d = t738;
    *(uint8_t*)0x59c = t739;
    *(uint8_t*)0x59b = t740;
    *(uint8_t*)0x59a = t741;
    *(uint8_t*)0x599 = t742;
    *(uint8_t*)0x598 = t743;
    *(uint8_t*)0x597 = t736;
    *(uint8_t*)0x596 = t737;
    *(uint8_t*)0x595 = t738;
    *(uint8_t*)0x594 = t739;
    *(uint8_t*)0x593 = t740;
    *(uint8_t*)0x592 = t741;
    *(uint8_t*)0x591 = t742;
    *(uint128_t*)0x590 = v19911;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x5af = t736;
    *(uint8_t*)0x5ae = t737;
    *(uint8_t*)0x5ad = t738;
    *(uint8_t*)0x5ac = t739;
    *(uint8_t*)0x5ab = t740;
    *(uint8_t*)0x5aa = t741;
    *(uint8_t*)0x5a9 = t742;
    *(uint8_t*)0x5a8 = t743;
    *(uint8_t*)0x5a7 = t736;
    *(uint8_t*)0x5a6 = t737;
    *(uint8_t*)0x5a5 = t738;
    *(uint8_t*)0x5a4 = t739;
    *(uint8_t*)0x5a3 = t740;
    *(uint8_t*)0x5a2 = t741;
    *(uint8_t*)0x5a1 = t742;
    *(uint128_t*)0x5a0 = v19911;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x5bf = t736;
    *(uint8_t*)0x5be = t737;
    *(uint8_t*)0x5bd = t738;
    *(uint8_t*)0x5bc = t739;
    *(uint8_t*)0x5bb = t740;
    *(uint8_t*)0x5ba = t741;
    *(uint8_t*)0x5b9 = t742;
    *(uint8_t*)0x5b8 = t743;
    *(uint8_t*)0x5b7 = t736;
    *(uint8_t*)0x5b6 = t737;
    *(uint8_t*)0x5b5 = t738;
    *(uint8_t*)0x5b4 = t739;
    *(uint8_t*)0x5b3 = t740;
    *(uint8_t*)0x5b2 = t741;
    *(uint8_t*)0x5b1 = t742;
    *(uint128_t*)0x5b0 = v19911;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x5cf = t736;
    *(uint8_t*)0x5ce = t737;
    *(uint8_t*)0x5cd = t738;
    *(uint8_t*)0x5cc = t739;
    *(uint8_t*)0x5cb = t740;
    *(uint8_t*)0x5ca = t741;
    *(uint8_t*)0x5c9 = t742;
    *(uint8_t*)0x5c8 = t743;
    *(uint8_t*)0x5c7 = t736;
    *(uint8_t*)0x5c6 = t737;
    *(uint8_t*)0x5c5 = t738;
    *(uint8_t*)0x5c4 = t739;
    *(uint8_t*)0x5c3 = t740;
    *(uint8_t*)0x5c2 = t741;
    *(uint8_t*)0x5c1 = t742;
    *(uint128_t*)0x5c0 = v19911;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x5df = t736;
    *(uint8_t*)0x5de = t737;
    *(uint8_t*)0x5dd = t738;
    *(uint8_t*)0x5dc = t739;
    *(uint8_t*)0x5db = t740;
    *(uint8_t*)0x5da = t741;
    *(uint8_t*)0x5d9 = t742;
    *(uint8_t*)0x5d8 = t743;
    *(uint8_t*)0x5d7 = t736;
    *(uint8_t*)0x5d6 = t737;
    *(uint8_t*)0x5d5 = t738;
    *(uint8_t*)0x5d4 = t739;
    *(uint8_t*)0x5d3 = t740;
    *(uint8_t*)0x5d2 = t741;
    *(uint8_t*)0x5d1 = t742;
    *(uint128_t*)0x5d0 = v19911;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t240;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x5ef = t736;
    *(uint8_t*)0x5ee = t737;
    *(uint8_t*)0x5ed = t738;
    *(uint8_t*)0x5ec = t739;
    *(uint8_t*)0x5eb = t740;
    *(uint8_t*)0x5ea = t741;
    *(uint8_t*)0x5e9 = t742;
    *(uint8_t*)0x5e8 = t743;
    *(uint8_t*)0x5e7 = t736;
    *(uint8_t*)0x5e6 = t737;
    *(uint8_t*)0x5e5 = t738;
    *(uint8_t*)0x5e4 = t739;
    *(uint8_t*)0x5e3 = t740;
    *(uint8_t*)0x5e2 = t741;
    *(uint8_t*)0x5e1 = t742;
    *(uint128_t*)0x5e0 = v19911;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x5ff = t736;
    *(uint8_t*)0x5fe = t737;
    *(uint8_t*)0x5fd = t738;
    *(uint8_t*)0x5fc = t739;
    *(uint8_t*)0x5fb = t740;
    *(uint8_t*)0x5fa = t741;
    *(uint8_t*)0x5f9 = t742;
    *(uint8_t*)0x5f8 = t743;
    *(uint8_t*)0x5f7 = t736;
    *(uint8_t*)0x5f6 = t737;
    *(uint8_t*)0x5f5 = t738;
    *(uint8_t*)0x5f4 = t739;
    *(uint8_t*)0x5f3 = t740;
    *(uint8_t*)0x5f2 = t741;
    *(uint8_t*)0x5f1 = t742;
    *(uint128_t*)0x5f0 = v19911;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x60f = t736;
    *(uint8_t*)0x60e = t737;
    *(uint8_t*)0x60d = t738;
    *(uint8_t*)0x60c = t739;
    *(uint8_t*)0x60b = t740;
    *(uint8_t*)0x60a = t741;
    *(uint8_t*)0x609 = t742;
    *(uint8_t*)0x608 = t743;
    *(uint8_t*)0x607 = t736;
    *(uint8_t*)0x606 = t737;
    *(uint8_t*)0x605 = t738;
    *(uint8_t*)0x604 = t739;
    *(uint8_t*)0x603 = t740;
    *(uint8_t*)0x602 = t741;
    *(uint8_t*)0x601 = t742;
    *(uint128_t*)0x600 = v19911;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x61f = t736;
    *(uint8_t*)0x61e = t737;
    *(uint8_t*)0x61d = t738;
    *(uint8_t*)0x61c = t739;
    *(uint8_t*)0x61b = t740;
    *(uint8_t*)0x61a = t741;
    *(uint8_t*)0x619 = t742;
    *(uint8_t*)0x618 = t743;
    *(uint8_t*)0x617 = t736;
    *(uint8_t*)0x616 = t737;
    *(uint8_t*)0x615 = t738;
    *(uint8_t*)0x614 = t739;
    *(uint8_t*)0x613 = t740;
    *(uint8_t*)0x612 = t741;
    *(uint8_t*)0x611 = t742;
    *(uint128_t*)0x610 = v19911;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x62f = t736;
    *(uint8_t*)0x62e = t737;
    *(uint8_t*)0x62d = t738;
    *(uint8_t*)0x62c = t739;
    *(uint8_t*)0x62b = t740;
    *(uint8_t*)0x62a = t741;
    *(uint8_t*)0x629 = t742;
    *(uint8_t*)0x628 = t743;
    *(uint8_t*)0x627 = t736;
    *(uint8_t*)0x626 = t737;
    *(uint8_t*)0x625 = t738;
    *(uint8_t*)0x624 = t739;
    *(uint8_t*)0x623 = t740;
    *(uint8_t*)0x622 = t741;
    *(uint8_t*)0x621 = t742;
    *(uint128_t*)0x620 = v19911;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x63f = t736;
    *(uint8_t*)0x63e = t737;
    *(uint8_t*)0x63d = t738;
    *(uint8_t*)0x63c = t739;
    *(uint8_t*)0x63b = t740;
    *(uint8_t*)0x63a = t741;
    *(uint8_t*)0x639 = t742;
    *(uint8_t*)0x638 = t743;
    *(uint8_t*)0x637 = t736;
    *(uint8_t*)0x636 = t737;
    *(uint8_t*)0x635 = t738;
    *(uint8_t*)0x634 = t739;
    *(uint8_t*)0x633 = t740;
    *(uint8_t*)0x632 = t741;
    *(uint8_t*)0x631 = t742;
    *(uint128_t*)0x630 = v19911;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x64f = t736;
    *(uint8_t*)0x64e = t737;
    *(uint8_t*)0x64d = t738;
    *(uint8_t*)0x64c = t739;
    *(uint8_t*)0x64b = t740;
    *(uint8_t*)0x64a = t741;
    *(uint8_t*)0x649 = t742;
    *(uint8_t*)0x648 = t743;
    *(uint8_t*)0x647 = t736;
    *(uint8_t*)0x646 = t737;
    *(uint8_t*)0x645 = t738;
    *(uint8_t*)0x644 = t739;
    *(uint8_t*)0x643 = t740;
    *(uint8_t*)0x642 = t741;
    *(uint8_t*)0x641 = t742;
    *(uint128_t*)0x640 = v19911;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x65f = t736;
    *(uint8_t*)0x65e = t737;
    *(uint8_t*)0x65d = t738;
    *(uint8_t*)0x65c = t739;
    *(uint8_t*)0x65b = t740;
    *(uint8_t*)0x65a = t741;
    *(uint8_t*)0x659 = t742;
    *(uint8_t*)0x658 = t743;
    *(uint8_t*)0x657 = t736;
    *(uint8_t*)0x656 = t737;
    *(uint8_t*)0x655 = t738;
    *(uint8_t*)0x654 = t739;
    *(uint8_t*)0x653 = t740;
    *(uint8_t*)0x652 = t741;
    *(uint8_t*)0x651 = t742;
    *(uint128_t*)0x650 = v19911;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t744;

    // 0x180292922: movdqu xmmword ptr [rcx + r9 - 0x70], xmm0
    *(uint8_t*)0x66f = t736;
    *(uint8_t*)0x66e = t737;
    *(uint8_t*)0x66d = t738;
    *(uint8_t*)0x66c = t739;
    *(uint8_t*)0x66b = t740;
    *(uint8_t*)0x66a = t741;
    *(uint8_t*)0x669 = t742;
    *(uint8_t*)0x668 = t743;
    *(uint8_t*)0x667 = t736;
    *(uint8_t*)0x666 = t737;
    *(uint8_t*)0x665 = t738;
    *(uint8_t*)0x664 = t739;
    *(uint8_t*)0x663 = t740;
    *(uint8_t*)0x662 = t741;
    *(uint8_t*)0x661 = t742;
    *(uint128_t*)0x660 = v19911;

    // 0x180292929: movdqu xmmword ptr [rcx + r9 - 0x60], xmm0
    *(uint8_t*)0x67f = t736;
    *(uint8_t*)0x67e = t737;
    *(uint8_t*)0x67d = t738;
    *(uint8_t*)0x67c = t739;
    *(uint8_t*)0x67b = t740;
    *(uint8_t*)0x67a = t741;
    *(uint8_t*)0x679 = t742;
    *(uint8_t*)0x678 = t743;
    *(uint8_t*)0x677 = t736;
    *(uint8_t*)0x676 = t737;
    *(uint8_t*)0x675 = t738;
    *(uint8_t*)0x674 = t739;
    *(uint8_t*)0x673 = t740;
    *(uint8_t*)0x672 = t741;
    *(uint8_t*)0x671 = t742;
    *(uint128_t*)0x670 = v19911;

    // 0x180292930: movdqu xmmword ptr [rcx + r9 - 0x50], xmm0
    *(uint8_t*)0x68f = t736;
    *(uint8_t*)0x68e = t737;
    *(uint8_t*)0x68d = t738;
    *(uint8_t*)0x68c = t739;
    *(uint8_t*)0x68b = t740;
    *(uint8_t*)0x68a = t741;
    *(uint8_t*)0x689 = t742;
    *(uint8_t*)0x688 = t743;
    *(uint8_t*)0x687 = t736;
    *(uint8_t*)0x686 = t737;
    *(uint8_t*)0x685 = t738;
    *(uint8_t*)0x684 = t739;
    *(uint8_t*)0x683 = t740;
    *(uint8_t*)0x682 = t741;
    *(uint8_t*)0x681 = t742;
    *(uint128_t*)0x680 = v19911;

    // 0x180292937: movdqu xmmword ptr [rcx + r9 - 0x40], xmm0
    *(uint8_t*)0x69f = t736;
    *(uint8_t*)0x69e = t737;
    *(uint8_t*)0x69d = t738;
    *(uint8_t*)0x69c = t739;
    *(uint8_t*)0x69b = t740;
    *(uint8_t*)0x69a = t741;
    *(uint8_t*)0x699 = t742;
    *(uint8_t*)0x698 = t743;
    *(uint8_t*)0x697 = t736;
    *(uint8_t*)0x696 = t737;
    *(uint8_t*)0x695 = t738;
    *(uint8_t*)0x694 = t739;
    *(uint8_t*)0x693 = t740;
    *(uint8_t*)0x692 = t741;
    *(uint8_t*)0x691 = t742;
    *(uint128_t*)0x690 = v19911;

    // 0x18029293e: movdqu xmmword ptr [rcx + r9 - 0x30], xmm0
    *(uint8_t*)0x6af = t736;
    *(uint8_t*)0x6ae = t737;
    *(uint8_t*)0x6ad = t738;
    *(uint8_t*)0x6ac = t739;
    *(uint8_t*)0x6ab = t740;
    *(uint8_t*)0x6aa = t741;
    *(uint8_t*)0x6a9 = t742;
    *(uint8_t*)0x6a8 = t743;
    *(uint8_t*)0x6a7 = t736;
    *(uint8_t*)0x6a6 = t737;
    *(uint8_t*)0x6a5 = t738;
    *(uint8_t*)0x6a4 = t739;
    *(uint8_t*)0x6a3 = t740;
    *(uint8_t*)0x6a2 = t741;
    *(uint8_t*)0x6a1 = t742;
    *(uint128_t*)0x6a0 = v19911;

    // 0x180292945: movdqu xmmword ptr [rcx + r9 - 0x20], xmm0
    *(uint8_t*)0x6bf = t736;
    *(uint8_t*)0x6be = t737;
    *(uint8_t*)0x6bd = t738;
    *(uint8_t*)0x6bc = t739;
    *(uint8_t*)0x6bb = t740;
    *(uint8_t*)0x6ba = t741;
    *(uint8_t*)0x6b9 = t742;
    *(uint8_t*)0x6b8 = t743;
    *(uint8_t*)0x6b7 = t736;
    *(uint8_t*)0x6b6 = t737;
    *(uint8_t*)0x6b5 = t738;
    *(uint8_t*)0x6b4 = t739;
    *(uint8_t*)0x6b3 = t740;
    *(uint8_t*)0x6b2 = t741;
    *(uint8_t*)0x6b1 = t742;
    *(uint128_t*)0x6b0 = v19911;

    // 0x18029294c: movdqu xmmword ptr [rcx + r8 - 0x10], xmm0
    *(uint8_t*)0x6cf = t736;
    *(uint8_t*)0x6ce = t737;
    *(uint8_t*)0x6cd = t738;
    *(uint8_t*)0x6cc = t739;
    *(uint8_t*)0x6cb = t740;
    *(uint8_t*)0x6ca = t741;
    *(uint8_t*)0x6c9 = t742;
    *(uint8_t*)0x6c8 = t743;
    *(uint8_t*)0x6c7 = t736;
    *(uint8_t*)0x6c6 = t737;
    *(uint8_t*)0x6c5 = t738;
    *(uint8_t*)0x6c4 = t739;
    *(uint8_t*)0x6c3 = t740;
    *(uint8_t*)0x6c2 = t741;
    *(uint8_t*)0x6c1 = t742;
    *(uint128_t*)0x6c0 = v19911;

    // 0x180292953: movdqu xmmword ptr [rax], xmm0
    *(uint8_t*)0x35f = t736;
    *(uint8_t*)0x35e = t737;
    *(uint8_t*)0x35d = t738;
    *(uint8_t*)0x35c = t739;
    *(uint8_t*)0x35b = t740;
    *(uint8_t*)0x35a = t741;
    *(uint8_t*)0x359 = t742;
    *(uint8_t*)0x358 = t743;
    *(uint8_t*)0x357 = t736;
    *(uint8_t*)0x356 = t737;
    *(uint8_t*)0x355 = t738;
    *(uint8_t*)0x354 = t739;
    *(uint8_t*)0x353 = t740;
    *(uint8_t*)0x352 = t741;
    *(uint8_t*)0x351 = t742;
    *(uint128_t*)0x350 = v19911;

    // 0x1803a0ae3: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x1803a0ae8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t745;
    *(uint8_t*)0x7fff001fee4e = t746;
    *(uint8_t*)0x7fff001fee4d = t747;
    *(uint8_t*)0x7fff001fee4c = t748;
    *(uint8_t*)0x7fff001fee4b = t749;
    *(uint8_t*)0x7fff001fee4a = t750;
    *(uint8_t*)0x7fff001fee49 = t751;
    *(uint64_t*)0x7fff001fee48 = v19805;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t752;
    *(uint8_t*)0x7fff001fee36 = t753;
    *(uint8_t*)0x7fff001fee35 = t754;
    *(uint8_t*)0x7fff001fee34 = t755;
    *(uint8_t*)0x7fff001fee33 = t756;
    *(uint8_t*)0x7fff001fee32 = t757;
    *(uint8_t*)0x7fff001fee31 = t758;
    *(uint64_t*)0x7fff001fee30 = v19883;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v21286;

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
    *(uint8_t*)0x7fff001fee7f = t759;
    *(uint8_t*)0x7fff001fee7e = t760;
    *(uint8_t*)0x7fff001fee7d = t761;
    *(uint8_t*)0x7fff001fee7c = t762;
    *(uint8_t*)0x7fff001fee7b = t763;
    *(uint8_t*)0x7fff001fee7a = t764;
    *(uint8_t*)0x7fff001fee79 = t765;
    *(uint64_t*)0x7fff001fee78 = v21037;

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
    *(uint8_t*)0x7fff001fee2f = t766;
    *(uint8_t*)0x7fff001fee2e = t767;
    *(uint8_t*)0x7fff001fee2d = t768;
    *(uint8_t*)0x7fff001fee2c = t769;
    *(uint8_t*)0x7fff001fee2b = t770;
    *(uint8_t*)0x7fff001fee2a = t771;
    *(uint8_t*)0x7fff001fee29 = t772;
    *(uint64_t*)0x7fff001fee28 = v21300;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t773;
    *(uint8_t*)0x7fff001fee26 = t774;
    *(uint8_t*)0x7fff001fee25 = t775;
    *(uint8_t*)0x7fff001fee24 = t776;
    *(uint8_t*)0x7fff001fee23 = t777;
    *(uint8_t*)0x7fff001fee22 = t778;
    *(uint8_t*)0x7fff001fee21 = t779;
    *(uint64_t*)0x7fff001fee20 = v19839;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v21411;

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
    *(uint8_t*)0x7fff001feebf = t780;
    *(uint8_t*)0x7fff001feebe = t781;
    *(uint8_t*)0x7fff001feebd = t782;
    *(uint8_t*)0x7fff001feebc = t783;
    *(uint8_t*)0x7fff001feebb = t784;
    *(uint8_t*)0x7fff001feeba = t785;
    *(uint8_t*)0x7fff001feeb9 = t786;
    *(uint64_t*)0x7fff001feeb8 = v21029;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t787;
    *(uint8_t*)0x7fff001feec6 = t788;
    *(uint8_t*)0x7fff001feec5 = t789;
    *(uint8_t*)0x7fff001feec4 = t790;
    *(uint8_t*)0x7fff001feec3 = t791;
    *(uint8_t*)0x7fff001feec2 = t792;
    *(uint8_t*)0x7fff001feec1 = t793;
    *(uint64_t*)0x7fff001feec0 = v19966;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x1;
    *(uint8_t*)0x7fff001feecb = 0x80;
    *(uint8_t*)0x7fff001feeca = 0x29;
    *(uint8_t*)0x7fff001feec9 = 0x29;
    *(uint64_t*)0x7fff001feec8 = v21074;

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
    *(uint8_t*)0x7fff001feee7 = t794;
    *(uint8_t*)0x7fff001feee6 = t795;
    *(uint8_t*)0x7fff001feee5 = t796;
    *(uint8_t*)0x7fff001feee4 = t797;
    *(uint8_t*)0x7fff001feee3 = t798;
    *(uint8_t*)0x7fff001feee2 = t799;
    *(uint8_t*)0x7fff001feee1 = t800;
    *(uint64_t*)0x7fff001feee0 = v19827;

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
    *(uint8_t*)0x7fff001feeff = t801;
    *(uint8_t*)0x7fff001feefe = t802;
    *(uint8_t*)0x7fff001feefd = t803;
    *(uint8_t*)0x7fff001feefc = t804;
    *(uint8_t*)0x7fff001feefb = t805;
    *(uint8_t*)0x7fff001feefa = t806;
    *(uint8_t*)0x7fff001feef9 = t807;
    *(uint64_t*)0x7fff001feef8 = v19831;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t808;
    *(uint8_t*)0x7fff001fee36 = t809;
    *(uint8_t*)0x7fff001fee35 = t810;
    *(uint8_t*)0x7fff001fee34 = t811;
    *(uint8_t*)0x7fff001fee33 = t812;
    *(uint8_t*)0x7fff001fee32 = t813;
    *(uint8_t*)0x7fff001fee31 = t814;
    *(uint64_t*)0x7fff001fee30 = v21427;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v21575;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t815;
    *(uint8_t*)0x7fff001fef0e = t816;
    *(uint8_t*)0x7fff001fef0d = t817;
    *(uint8_t*)0x7fff001fef0c = t818;
    *(uint8_t*)0x7fff001fef0b = t819;
    *(uint8_t*)0x7fff001fef0a = t820;
    *(uint8_t*)0x7fff001fef09 = t821;
    *(uint64_t*)0x7fff001fef08 = v21056;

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
    *(uint8_t*)0x7fff001fef37 = t822;
    *(uint8_t*)0x7fff001fef36 = t823;
    *(uint8_t*)0x7fff001fef35 = t824;
    *(uint8_t*)0x7fff001fef34 = t825;
    *(uint8_t*)0x7fff001fef33 = t826;
    *(uint8_t*)0x7fff001fef32 = t827;
    *(uint8_t*)0x7fff001fef31 = t828;
    *(uint64_t*)0x7fff001fef30 = v21424;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v19841;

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
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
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
    *(uint8_t*)0x7fff001fef67 = t829;
    *(uint8_t*)0x7fff001fef66 = t830;
    *(uint8_t*)0x7fff001fef65 = t831;
    *(uint8_t*)0x7fff001fef64 = t832;
    *(uint8_t*)0x7fff001fef63 = t833;
    *(uint8_t*)0x7fff001fef62 = t834;
    *(uint8_t*)0x7fff001fef61 = t835;
    *(uint64_t*)0x7fff001fef60 = v19847;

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
    *(uint8_t*)0x7fff001fef7f = t836;
    *(uint8_t*)0x7fff001fef7e = t837;
    *(uint8_t*)0x7fff001fef7d = t838;
    *(uint8_t*)0x7fff001fef7c = t839;
    *(uint8_t*)0x7fff001fef7b = t840;
    *(uint8_t*)0x7fff001fef7a = t841;
    *(uint8_t*)0x7fff001fef79 = t842;
    *(uint64_t*)0x7fff001fef78 = v19851;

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
    *(uint8_t*)0x7fff001fefb7 = t843;
    *(uint8_t*)0x7fff001fefb6 = t844;
    *(uint8_t*)0x7fff001fefb5 = t845;
    *(uint8_t*)0x7fff001fefb4 = t846;
    *(uint8_t*)0x7fff001fefb3 = t847;
    *(uint8_t*)0x7fff001fefb2 = t848;
    *(uint8_t*)0x7fff001fefb1 = t849;
    *(uint64_t*)0x7fff001fefb0 = v21588;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t850;
    *(uint8_t*)0x7fff001fefbe = t851;
    *(uint8_t*)0x7fff001fefbd = t852;
    *(uint8_t*)0x7fff001fefbc = t853;
    *(uint8_t*)0x7fff001fefbb = t854;
    *(uint8_t*)0x7fff001fefba = t855;
    *(uint8_t*)0x7fff001fefb9 = t856;
    *(uint64_t*)0x7fff001fefb8 = v19861;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = t736;
    *(uint8_t*)0x7fff001fefce = t737;
    *(uint8_t*)0x7fff001fefcd = t738;
    *(uint8_t*)0x7fff001fefcc = t739;
    *(uint8_t*)0x7fff001fefcb = t740;
    *(uint8_t*)0x7fff001fefca = t741;
    *(uint8_t*)0x7fff001fefc9 = t742;
    *(uint8_t*)0x7fff001fefc8 = t743;
    *(uint8_t*)0x7fff001fefc7 = t736;
    *(uint8_t*)0x7fff001fefc6 = t737;
    *(uint8_t*)0x7fff001fefc5 = t738;
    *(uint8_t*)0x7fff001fefc4 = t739;
    *(uint8_t*)0x7fff001fefc3 = t740;
    *(uint8_t*)0x7fff001fefc2 = t741;
    *(uint8_t*)0x7fff001fefc1 = t742;
    *(uint128_t*)0x7fff001fefc0 = v19911;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x80;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v19887;

    // 0x1803a0af2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v21854;

    // 0x1801a5a66: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x84;
    *(uint8_t*)0x7fff001fee46 = 0x35;
    *(uint8_t*)0x7fff001fee45 = 0xdb;
    *(uint8_t*)0x7fff001fee44 = 0x36;
    *(uint8_t*)0x7fff001fee43 = 0xda;
    *(uint8_t*)0x7fff001fee42 = 0xe9;
    *(uint8_t*)0x7fff001fee41 = 0xf;
    *(uint64_t*)0x7fff001fee40 = v21887;

    // 0x1801a5a77: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0xf9;
    *(uint8_t*)0x7fff001fefdd = 0x8e;
    *(uint8_t*)0x7fff001fefdb = 0x47;
    *(uint8_t*)0x7fff001fefda = 0x8f;
    *(uint8_t*)0x7fff001fefd9 = 0x2c;
    *(uint64_t*)0x7fff001fefd8 = v21908;

    // 0x18054e30e: push rbp
    *(uint8_t*)0x7fff001fee37 = t850;
    *(uint8_t*)0x7fff001fee36 = t851;
    *(uint8_t*)0x7fff001fee35 = t852;
    *(uint8_t*)0x7fff001fee34 = t853;
    *(uint8_t*)0x7fff001fee33 = t854;
    *(uint8_t*)0x7fff001fee32 = t855;
    *(uint8_t*)0x7fff001fee31 = t856;
    *(uint64_t*)0x7fff001fee30 = v19861;

    // 0x18054e329: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0xf6;
    *(uint8_t*)0x7fff001fed7e = 0xf9;
    *(uint8_t*)0x7fff001fed7d = 0x8e;
    *(uint8_t*)0x7fff001fed7c = 0x81;
    *(uint8_t*)0x7fff001fed7b = 0x47;
    *(uint8_t*)0x7fff001fed7a = 0x8f;
    *(uint8_t*)0x7fff001fed79 = 0x2c;
    *(uint64_t*)0x7fff001fed78 = v21971;

    // 0x18054e33a: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5103362529418ccb;

    // 0x18054e33d: setb byte ptr [rbp - 0x198]
    *(uint8_t*)0x7fff001fec98 = 0x0;

    // 0x18054e351: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5103362529418ccc;

    // 0x18054e35d: mov eax, edx
    *(bytes<0>*)<sym> = t857;

    // 0x18054e35f: and eax, ebx
    *(bytes<0>*)<sym> = t858;

    // 0x18054e363: mov dword ptr [rbp - 0x50], eax
    *(uint8_t*)0x7fff001fede3 = t859;
    *(uint8_t*)0x7fff001fede2 = t860;
    *(uint8_t*)0x7fff001fede1 = t861;
    *(uint32_t*)0x7fff001fede0 = v22022;

    // 0x18054e366: lea r14d, [rdx + 0x928]
    *(bytes<0>*)<sym> = t862;

    // 0x18054e36d: and r14d, ebx
    *(bytes<0>*)<sym> = t863;

    // 0x18054e377: mov eax, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x18054e379: and eax, ebx
    *(bytes<0>*)<sym> = t865;

    // 0x18054e37d: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = t866;
    *(uint8_t*)0x7fff001fedea = t867;
    *(uint8_t*)0x7fff001fede9 = t868;
    *(uint32_t*)0x7fff001fede8 = v22062;

    // 0x18054e380: cmp r14d, esi
    *(bytes<0>*)<sym> = t869;

    // 0x18054e383: mov eax, ecx
    *(bytes<0>*)<sym> = t864;

    // 0x18054e388: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t870;
    *(uint8_t*)0x7fff001fedf6 = t871;
    *(uint8_t*)0x7fff001fedf5 = t872;
    *(uint8_t*)0x7fff001fedf4 = t873;
    *(uint8_t*)0x7fff001fedf3 = t874;
    *(uint8_t*)0x7fff001fedf2 = t875;
    *(uint8_t*)0x7fff001fedf1 = t876;
    *(uint64_t*)0x7fff001fedf0 = v22052;

    // 0x18054e38c: adc eax, 0
    *(bytes<0>*)<sym> = t877;

    // 0x18054e391: and ecx, ebx
    *(bytes<0>*)<sym> = t878;

    // 0x18054e39d: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t879;
    *(uint8_t*)0x7fff001fed76 = t880;
    *(uint8_t*)0x7fff001fed75 = t881;
    *(uint8_t*)0x7fff001fed74 = t882;
    *(uint8_t*)0x7fff001fed73 = t883;
    *(uint8_t*)0x7fff001fed72 = t884;
    *(uint8_t*)0x7fff001fed71 = t885;
    *(uint64_t*)0x7fff001fed70 = v21969;

    // 0x18054e3a8: cmp ecx, edi
    *(bytes<0>*)<sym> = t886;

    // 0x18054e3aa: mov eax, r8d
    *(bytes<0>*)<sym> = t887;

    // 0x18054e3ad: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t888;
    *(uint8_t*)0x7fff001fedb6 = t889;
    *(uint8_t*)0x7fff001fedb5 = t890;
    *(uint8_t*)0x7fff001fedb4 = t891;
    *(uint8_t*)0x7fff001fedb3 = t892;
    *(uint8_t*)0x7fff001fedb2 = t893;
    *(uint8_t*)0x7fff001fedb1 = t894;
    *(uint64_t*)0x7fff001fedb0 = v22149;

    // 0x18054e3b1: adc eax, 0
    *(bytes<0>*)<sym> = t895;

    // 0x18054e3d2: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t896;
    *(uint8_t*)0x7fff001fed46 = t897;
    *(uint8_t*)0x7fff001fed45 = t898;
    *(uint8_t*)0x7fff001fed44 = t899;
    *(uint8_t*)0x7fff001fed43 = t900;
    *(uint8_t*)0x7fff001fed42 = t901;
    *(uint8_t*)0x7fff001fed41 = t902;
    *(uint64_t*)0x7fff001fed40 = v22212;

    // 0x18054e3dc: mov qword ptr [rbp - 0x118], r14
    *(uint8_t*)0x7fff001fed1f = t903;
    *(uint8_t*)0x7fff001fed1e = t904;
    *(uint8_t*)0x7fff001fed1d = t905;
    *(uint8_t*)0x7fff001fed1c = t906;
    *(uint8_t*)0x7fff001fed1b = t907;
    *(uint8_t*)0x7fff001fed1a = t908;
    *(uint8_t*)0x7fff001fed19 = t909;
    *(uint64_t*)0x7fff001fed18 = v22203;

    // 0x18054e3ea: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22015;

    // 0x18054e3f6: add edx, ecx
    *(bytes<0>*)<sym> = t910;

    // 0x18054e3f8: and edx, ebx
    *(bytes<0>*)<sym> = t911;

    // 0x18054e3fc: cmp edx, ecx
    *(bytes<0>*)<sym> = t912;

    // 0x18054e402: lea ecx, [rsi + r9]
    *(bytes<0>*)<sym> = t913;

    // 0x18054e412: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = t914;

    // 0x18054e41c: and edi, esi
    *(bytes<0>*)<sym> = t915;

    // 0x18054e41e: add edi, r8d
    *(bytes<0>*)<sym> = t916;

    // 0x18054e430: mov qword ptr [rbp - 0x2d0], rcx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x1;
    *(uint8_t*)0x7fff001feb63 = 0x80;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v22363;

    // 0x18054e544: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x2;
    *(uint64_t*)0x7fff001fed20 = v22669;

    // 0x18054e552: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x7ff;

    // 0x18054e55f: mov qword ptr [rbp - 0x1e0], r14
    *(uint8_t*)0x7fff001fec57 = 0x8b;
    *(uint8_t*)0x7fff001fec56 = 0x2c;
    *(uint8_t*)0x7fff001fec55 = 0x40;
    *(uint8_t*)0x7fff001fec54 = 0xab;
    *(uint8_t*)0x7fff001fec53 = 0x80;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v22378;

    // 0x18054e56e: test esi, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054e58e: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054e5ca: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22895;

    // 0x18054e5df: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t917;
    *(uint8_t*)0x7fff001fee16 = t918;
    *(uint8_t*)0x7fff001fee15 = t919;
    *(uint8_t*)0x7fff001fee14 = t920;
    *(uint8_t*)0x7fff001fee13 = t921;
    *(uint8_t*)0x7fff001fee12 = t922;
    *(uint8_t*)0x7fff001fee11 = t923;
    *(uint64_t*)0x7fff001fee10 = v22922;

    // 0x18054e5ea: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x84;
    *(uint8_t*)0x7fff001fec76 = 0x35;
    *(uint8_t*)0x7fff001fec75 = 0xdb;
    *(uint8_t*)0x7fff001fec74 = 0x36;
    *(uint8_t*)0x7fff001fec73 = 0xda;
    *(uint8_t*)0x7fff001fec72 = 0xe9;
    *(uint8_t*)0x7fff001fec71 = 0xf;
    *(uint64_t*)0x7fff001fec70 = v22949;

    // 0x18054e5f6: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t924;
    *(uint8_t*)0x7fff001fed0e = t925;
    *(uint8_t*)0x7fff001fed0d = t926;
    *(uint8_t*)0x7fff001fed0c = t927;
    *(uint8_t*)0x7fff001fed0b = t928;
    *(uint8_t*)0x7fff001fed0a = t929;
    *(uint8_t*)0x7fff001fed09 = t930;
    *(uint64_t*)0x7fff001fed08 = v22962;

    // 0x18054e602: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t931;
    *(uint8_t*)0x7fff001fec8e = t932;
    *(uint8_t*)0x7fff001fec8d = t933;
    *(uint8_t*)0x7fff001fec8c = t934;
    *(uint8_t*)0x7fff001fec8b = t935;
    *(uint8_t*)0x7fff001fec8a = t936;
    *(uint8_t*)0x7fff001fec89 = t937;
    *(uint64_t*)0x7fff001fec88 = v22975;

    // 0x18054e60e: mov qword ptr [rbp - 0x2c8], rcx
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x1;
    *(uint8_t*)0x7fff001feb6b = 0x7f;
    *(uint8_t*)0x7fff001feb6a = 0xff;
    *(uint8_t*)0x7fff001feb69 = 0xb6;
    *(uint64_t*)0x7fff001feb68 = v22988;

    // 0x18054e61a: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t938;
    *(uint8_t*)0x7fff001fec86 = t939;
    *(uint8_t*)0x7fff001fec85 = t940;
    *(uint8_t*)0x7fff001fec84 = t941;
    *(uint8_t*)0x7fff001fec83 = t942;
    *(uint8_t*)0x7fff001fec82 = t943;
    *(uint8_t*)0x7fff001fec81 = t944;
    *(uint64_t*)0x7fff001fec80 = v23001;

    // 0x18054e629: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t945;
    *(uint8_t*)0x7fff001fec7e = t946;
    *(uint8_t*)0x7fff001fec7d = t947;
    *(uint8_t*)0x7fff001fec7c = t948;
    *(uint8_t*)0x7fff001fec7b = t949;
    *(uint8_t*)0x7fff001fec7a = t950;
    *(uint8_t*)0x7fff001fec79 = t951;
    *(uint64_t*)0x7fff001fec78 = v23014;

    // 0x18054e638: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x80;
    *(uint8_t*)0x7fff001fed12 = 0x29;
    *(uint8_t*)0x7fff001fed11 = 0x29;
    *(uint64_t*)0x7fff001fed10 = v23027;

    // 0x18054e647: mov qword ptr [rbp - 0x298], rcx
    *(uint8_t*)0x7fff001feb9f = t952;
    *(uint8_t*)0x7fff001feb9e = t953;
    *(uint8_t*)0x7fff001feb9d = t954;
    *(uint8_t*)0x7fff001feb9c = t955;
    *(uint8_t*)0x7fff001feb9b = t956;
    *(uint8_t*)0x7fff001feb9a = t957;
    *(uint8_t*)0x7fff001feb99 = t958;
    *(uint64_t*)0x7fff001feb98 = v23040;

    // 0x18054e656: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t959;
    *(uint8_t*)0x7fff001fec4e = t960;
    *(uint8_t*)0x7fff001fec4d = t961;
    *(uint8_t*)0x7fff001fec4c = t962;
    *(uint8_t*)0x7fff001fec4b = t963;
    *(uint8_t*)0x7fff001fec4a = t964;
    *(uint8_t*)0x7fff001fec49 = t965;
    *(uint64_t*)0x7fff001fec48 = v23053;

    // 0x18054e665: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t966;
    *(uint8_t*)0x7fff001fed3e = t967;
    *(uint8_t*)0x7fff001fed3d = t968;
    *(uint8_t*)0x7fff001fed3c = t969;
    *(uint8_t*)0x7fff001fed3b = t970;
    *(uint8_t*)0x7fff001fed3a = t971;
    *(uint8_t*)0x7fff001fed39 = t972;
    *(uint64_t*)0x7fff001fed38 = v23066;

    // 0x18054e674: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = t973;
    *(uint8_t*)0x7fff001feb96 = t974;
    *(uint8_t*)0x7fff001feb95 = t975;
    *(uint8_t*)0x7fff001feb94 = t976;
    *(uint8_t*)0x7fff001feb93 = t977;
    *(uint8_t*)0x7fff001feb92 = t978;
    *(uint8_t*)0x7fff001feb91 = t979;
    *(uint64_t*)0x7fff001feb90 = v23079;

    // 0x18054e683: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v23092;

    // 0x18054e692: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec3f = t980;
    *(uint8_t*)0x7fff001fec3e = t981;
    *(uint8_t*)0x7fff001fec3d = t982;
    *(uint8_t*)0x7fff001fec3c = t983;
    *(uint8_t*)0x7fff001fec3b = t984;
    *(uint8_t*)0x7fff001fec3a = t985;
    *(uint8_t*)0x7fff001fec39 = t986;
    *(uint64_t*)0x7fff001fec38 = v23105;

    // 0x18054e6a1: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = t987;
    *(uint8_t*)0x7fff001feb8e = t988;
    *(uint8_t*)0x7fff001feb8d = t989;
    *(uint8_t*)0x7fff001feb8c = t990;
    *(uint8_t*)0x7fff001feb8b = t991;
    *(uint8_t*)0x7fff001feb8a = t992;
    *(uint8_t*)0x7fff001feb89 = t993;
    *(uint64_t*)0x7fff001feb88 = v23118;

    // 0x18054e6b0: mov qword ptr [rbp - 0x2b0], rcx
    *(uint8_t*)0x7fff001feb87 = t994;
    *(uint8_t*)0x7fff001feb86 = t995;
    *(uint8_t*)0x7fff001feb85 = t996;
    *(uint8_t*)0x7fff001feb84 = t997;
    *(uint8_t*)0x7fff001feb83 = t998;
    *(uint8_t*)0x7fff001feb82 = t999;
    *(uint8_t*)0x7fff001feb81 = t1000;
    *(uint64_t*)0x7fff001feb80 = v23131;

    // 0x18054e6bf: mov qword ptr [rbp - 0x2c0], rcx
    *(uint8_t*)0x7fff001feb77 = t1001;
    *(uint8_t*)0x7fff001feb76 = t1002;
    *(uint8_t*)0x7fff001feb75 = t1003;
    *(uint8_t*)0x7fff001feb74 = t1004;
    *(uint8_t*)0x7fff001feb73 = t1005;
    *(uint8_t*)0x7fff001feb72 = t1006;
    *(uint8_t*)0x7fff001feb71 = t1007;
    *(uint64_t*)0x7fff001feb70 = v23144;

    // 0x18054e6ce: mov qword ptr [rbp - 0x2b8], rcx
    *(uint8_t*)0x7fff001feb7f = t1008;
    *(uint8_t*)0x7fff001feb7e = t1009;
    *(uint8_t*)0x7fff001feb7d = t1010;
    *(uint8_t*)0x7fff001feb7c = t1011;
    *(uint8_t*)0x7fff001feb7b = t1012;
    *(uint8_t*)0x7fff001feb7a = t1013;
    *(uint8_t*)0x7fff001feb79 = t1014;
    *(uint64_t*)0x7fff001feb78 = v23157;

    // 0x18054e6d9: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v23170;

    // 0x18054e6e4: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t1015;
    *(uint8_t*)0x7fff001fedfe = t1016;
    *(uint8_t*)0x7fff001fedfd = t1017;
    *(uint8_t*)0x7fff001fedfc = t1018;
    *(uint8_t*)0x7fff001fedfb = t1019;
    *(uint8_t*)0x7fff001fedfa = t1020;
    *(uint8_t*)0x7fff001fedf9 = t1021;
    *(uint64_t*)0x7fff001fedf8 = v23183;

    // 0x18054e701: cmp sil, 7
    *(bytes<0>*)<sym> = 0xfd;

    // 0x18054e708: cmp dl, cl
    *(bytes<0>*)<sym> = 0x5;

    // 0x18054e710: cmp dl, sil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18054e730: test dil, dil
    *(bytes<0>*)<sym> = 0x1;

    // 0x18054e738: cmp r8b, 3
    *(bytes<0>*)<sym> = 0x1;

    // 0x18054e741: cmp sil, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x18054e74b: cmp r9b, r8b
    *(bytes<0>*)<sym> = 0xfc;

    // 0x18054e763: mov qword ptr [rbp - 0x1d8], r10
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v23211;

    // 0x18054e77f: mov dword ptr [rbp - 0xb0], ecx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x70;

    // 0x18054e788: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v23450;

    // 0x18054e799: mov dword ptr [rbp - 0x1c8], edi
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint8_t*)0x7fff001fec68 = 0x0;
    *(uint32_t*)0x7fff001fec68 = 0x0;

    // 0x18054e7a2: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v23423;

    // 0x18054e7ad: mov qword ptr [rbp - 0x1a0], r8
    *(uint64_t*)0x7fff001fec90 = v23470;

    // 0x18054e7b8: mov qword ptr [rbp - 0x290], rdx
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint64_t*)0x7fff001feba0 = v23514;

    // 0x18054e7db: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v23564;

    // 0x18054e7e6: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v23584;

    // 0x18054e7f2: mov dword ptr [rbp - 0x90], edx
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x18054e7fa: cmp ax, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054e800: mov dword ptr [rbp - 0x60], edx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x18054e80c: cmp r9w, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054e813: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x18054e83d: mov dword ptr [rbp - 0x190], edx
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x18054e84d: mov dword ptr [rbp - 0x170], edi
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint8_t*)0x7fff001fecc0 = 0x0;
    *(uint32_t*)0x7fff001fecc0 = 0x0;

    // 0x18054e868: mov dword ptr [rbp - 0x168], edi
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint32_t*)0x7fff001fecc8 = 0x0;

    // 0x18054e872: mov dword ptr [rbp - 0xe8], esi
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x18054e8aa: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3;
    *(uint64_t*)0x7fff001fee28 = v23871;

    // 0x18054e8b5: cmp r14d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054e8c0: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x9;
    *(uint32_t*)0x7fff001fee08 = 0x96b;

    // 0x18054e8cf: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x18054e8e1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x1;
    *(uint64_t*)0x7fff001fee00 = v23940;

    // 0x18054e8e7: cmp r13w, dx
    *(bytes<0>*)<sym> = 0x1ad;

    // 0x18054e8ef: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v23973;

    // 0x18054e8fe: mov dword ptr [rbp - 0x188], esi
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint8_t*)0x7fff001feca8 = 0x1;
    *(uint32_t*)0x7fff001feca8 = 0x1;

    // 0x18054e927: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x2;
    *(uint64_t*)0x7fff001fed60 = v24042;

    // 0x18054e93d: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v21850;

    // 0x18054e953: mov dword ptr [rbp - 0x178], r15d
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x3;
    *(uint8_t*)0x7fff001fecb8 = 0x68;
    *(uint32_t*)0x7fff001fecb8 = 0x368;

    // 0x18054e960: mov dword ptr [rbp - 0x180], ecx
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint8_t*)0x7fff001fecb0 = 0x68;
    *(uint32_t*)0x7fff001fecb0 = 0x68;

    // 0x18054e969: cmp r8w, di
    *(bytes<0>*)<sym> = 0x200;

    // 0x18054e99b: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x6;
    *(uint8_t*)0x7fff001fee19 = 0xd9;
    *(uint64_t*)0x7fff001fee18 = v24205;

    // 0x18054e9c5: mov dword ptr [rbp - 0x158], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x1;
    *(uint32_t*)0x7fff001fecd8 = 0x14c;

    // 0x18054e9d5: mov dword ptr [rbp - 0x160], eax
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3;
    *(uint8_t*)0x7fff001fecd0 = 0x7b;
    *(uint32_t*)0x7fff001fecd0 = 0x37b;

    // 0x18054e9de: mov dword ptr [rbp - 0xd8], eax
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0xd;

    // 0x18054e9f6: cmp r15d, dword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054ea0e: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v24347;

    // 0x18054ea1f: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v24367;

    // 0x18054ea2e: cmp word ptr [rbp - 0x70], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054ea41: test ecx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054ea50: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054ea67: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054ea7e: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v24515;

    // 0x18054ea8b: mov dword ptr [rbp - 0xa4], esi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x18054ea9b: cmp dword ptr [rbp - 0xe8], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054eab3: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054eaba: test r11d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18054ead5: cmp dword ptr [rbp - 0x188], ecx
    *(bytes<0>*)<sym> = 0xfffffa37;

    // 0x18054eaf2: cmp word ptr [rbp - 0x158], r14w
    *(bytes<0>*)<sym> = 0xfdc9;

    // 0x18054eb12: cmp dx, r13w
    *(bytes<0>*)<sym> = 0xfffc;

    // 0x18054eb1e: cmp dx, word ptr [rbp - 0x180]
    *(bytes<0>*)<sym> = 0x300;

    // 0x18054eb2e: cmp r13w, r15w
    *(bytes<0>*)<sym> = 0x54;

    // 0x18054eb55: cmp r14w, word ptr [rbp - 0x160]
    *(bytes<0>*)<sym> = 0x8;

    // 0x18054ebd6: cmp dx, r15w
    *(bytes<0>*)<sym> = 0xfda8;
```
