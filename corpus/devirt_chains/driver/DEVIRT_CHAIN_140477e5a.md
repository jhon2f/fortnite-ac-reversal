# Devirtualized pseudocode — chain driver_140477e5a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140477e5a` |
| seed | `0x3d51c7b8c3675754` |
| insns_emulated | `4000` |
| expected_insns | `1169` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x154ef49ec377f1a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1292 |
| raw mem_writes | 7386 |
| stmts after lifting | 8678 |
| constant-only writes before fold | 7157 |
| constant-only writes after fold  | 7157 |
| byte-stores coalesced | 267 |
| stmts killed by DCE | 6462 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa95ce1946517d2f3
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef08
   rip = 0x154ef49ec377f1aa
```

## CSE common sub-expressions

```
    t1 = (0x20 + v2792)
    t2 = (v2796 >> 0x26)
    t3 = (v2794 & v2807)
    t4 = zext<?>(v2824)
    t5 = (v2825 << 0x26)
    t6 = (v2833 | v2809)
    t7 = (v2849 - v2840)
    t8 = (v2863 ^ v2861)
    t9 = (v2865 * v2861)
   t10 = (v2876 >> 0x3c)
   t11 = (v2885 >> 0x20)
   t12 = (v2887 >> (zext<64>(extract<7:0>(v2878)) & 0x3f))
   t13 = (v2903 ^ v2901)
   t14 = (v2905 * v2901)
   t15 = (v2916 >> 0x3c)
   t16 = (v2925 >> 0x20)
   t17 = (v2927 >> (zext<64>(extract<7:0>(v2918)) & 0x3f))
   t18 = (v2894 ^ v2872)
   t19 = (v2941 * v2861)
   t20 = (v2934 ^ v2912)
   t21 = (v2952 * v2901)
   t22 = (v2959 ^ v2948)
   t23 = concat(extract<63:8>(v2963), ((v2978 == 1) ? 0x1 : 0x0))
   t24 = (v2999 ^ v2986)
   t25 = (v3001 * v2986)
   t26 = (v3012 >> 0x3c)
   t27 = (v3021 >> 0x20)
   t28 = (v3023 >> (zext<64>(extract<7:0>(v3014)) & 0x3f))
   t29 = (v3030 ^ v3008)
   t30 = (v3037 * v2986)
   t31 = (v3044 ^ v2948)
   t32 = concat(0x0, ((v3081 == 1) ? 0x1 : 0x0))
   t33 = (v3100 ^ v3098)
   t34 = (v3102 * v3098)
   t35 = (v3113 >> 0x3c)
   t36 = (v3122 >> 0x20)
   t37 = (v3124 >> (zext<64>(extract<7:0>(v3115)) & 0x3f))
   t38 = zext<?>(v3138)
   t39 = concat(extract<63:8>(v3139), (((v3081 == 1) ? 0x1 : 0x0) & ((v2978 == 1) ? 0x1 : 0x0)))
   t40 = (v3131 ^ v3109)
   t41 = (v3148 * v3098)
   t42 = (v3155 ^ v2948)
   t43 = concat(0x0, ((v3174 == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v3188)
   t45 = zext<?>(v3191)
   t46 = (v3210 * v2853)
   t47 = (v2840 + v3212)
   t48 = (v2853 - v3212)
   t49 = (v3691 + v3256)
   t50 = (v4298 | v3192)
   t51 = (v4202 * v4316)
   t52 = (v3997 + v4323)
   t53 = (v4342 - v4323)
   t54 = (v4774 * v4765)
   t55 = (v4788 - v4776)
   t56 = (v4804 + v4776)
   t57 = (v4814 + v4824)
   t58 = (v4878 * v4765)
   t59 = (v4884 - v4880)
   t60 = (v4880 + v4914)
   t61 = (v4968 * v4765)
   t62 = (v4970 - v4978)
   t63 = (v4990 + v4978)
   t64 = (v4998 + v5006)
   t65 = (v4765 * v5081)
   t66 = (v5124 - v5116)
   t67 = (v5140 + v5116)
   t68 = (v5148 + v5156)
   t69 = (v5408 ^ v5406)
   t70 = (v5410 * v5406)
   t71 = (v5421 >> 0x3c)
   t72 = (v5430 >> 0x20)
   t73 = (v5432 >> (zext<64>(extract<7:0>(v5423)) & 0x3f))
   t74 = (v5439 ^ v5417)
   t75 = (v5456 * v5406)
   t76 = (v5463 ^ v2948)
   t77 = (v5497 - v5489)
   t78 = (v5507 + v5499)
   t79 = (v5521 ^ v5517)
   t80 = (v5523 * v5517)
   t81 = (v5534 >> 0x3c)
   t82 = (v5543 >> 0x20)
   t83 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
   t84 = (v5552 ^ v5530)
   t85 = (v5568 ^ v5566)
   t86 = (v5570 * v5566)
   t87 = (v5581 >> 0x3c)
   t88 = (v5590 >> 0x20)
   t89 = (v5592 >> (zext<64>(extract<7:0>(v5583)) & 0x3f))
   t90 = (v5559 * v5517)
   t91 = (v5599 ^ v5577)
   t92 = (v5610 * v5566)
   t93 = (v5509 * v3192)
   t94 = (v5617 ^ v5606)
   t95 = concat(extract<63:8>(v5625), ((v5640 == 1) ? 0x1 : 0x0))
   t96 = (v5650 ^ v5648)
   t97 = (v5652 * v5648)
   t98 = (v5663 >> 0x3c)
   t99 = (v5672 >> 0x20)
  t100 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t101 = (v5681 ^ v5659)
  t102 = (v5688 * v5648)
  t103 = (v5695 ^ v5606)
  t104 = concat(0x0, ((v5721 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v5725)
  t106 = (v5737 ^ v5735)
  t107 = (v5739 * v5735)
  t108 = (v5750 >> 0x3c)
  t109 = (v5759 >> 0x20)
  t110 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
  t111 = (v5768 ^ v5746)
  t112 = (v5775 * v5735)
  t113 = concat(extract<63:8>(v5786), (((v5721 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0)))
  t114 = (v5782 ^ v5606)
  t115 = concat(0x0, ((v5817 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v5821)
  t117 = (v5833 ^ v5831)
  t118 = (v5835 * v5831)
  t119 = (v5846 >> 0x3c)
  t120 = (v5855 >> 0x20)
  t121 = (v5857 >> (zext<64>(extract<7:0>(v5848)) & 0x3f))
  t122 = (v5864 ^ v5842)
  t123 = (v5871 * v5831)
  t124 = (v5878 ^ v5606)
  t125 = (v5621 + v5489)
  t126 = (v5908 - v5900)
  t127 = (v5918 + v5910)
  t128 = zext<?>(v5987)
  t129 = zext<?>(v5990)
  t130 = (v5920 * v5991)
  t131 = (v6009 + v5900)
  t132 = (v6035 - v6033)
  t133 = (v5979 - v5900)
  t134 = (v6049 - v6009)
  t135 = (v6057 - v6045)
  t136 = (v6073 + v6065)
  t137 = (v6492 - v5900)
  t138 = (v6494 - v6009)
  t139 = (v6502 - v6045)
  t140 = (v6510 - v6207)
  t141 = (v6526 + v6518)
  t142 = (v6033 + v3733)
  t143 = (v6536 + v6045)
  t144 = (v6544 + v6207)
  t145 = (v6560 + v6552)
  t146 = (v6646 - v6629)
  t147 = (v6648 + v6656)
  t148 = (v6666 | v5991)
  t149 = (v6688 * v6658)
  t150 = (v6699 - v6695)
  t151 = (v6619 + v6701)
  t152 = zext<?>(v6736)
  t153 = zext<?>(v6739)
  t154 = (v6638 - v6749)
  t155 = (v6753 + v6740)
  t156 = (v6761 - v6695)
  t157 = (v6769 + v6656)
  t158 = (v6658 - v6749)
  t159 = (v6785 - v6695)
  t160 = (v6695 + v6629)
  t161 = (v6801 + v6749)
  t162 = (v6793 - v6817)
  t163 = (v6809 + v6817)
  t164 = (v6837 + v6829)
  t165 = zext<?>(v6859)
  t166 = concat(extract<63:8>(v6860), (((v5817 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0)))
  t167 = zext<?>(v6870)
  t168 = zext<?>(v6873)
  t169 = zext<?>(v6876)
  t170 = zext<?>(v6884)
  t171 = concat(extract<63:8>(v6885), (((v3174 == 1) ? 0x1 : 0x0) & ((v2978 == 1) ? 0x1 : 0x0)))
  t172 = zext<?>(v6895)
  t173 = zext<?>(v6900)
  t174 = zext<?>(v6962)
  t175 = zext<?>(v6970)
  t176 = zext<?>(v6978)
  t177 = (v6979 | v6986)
  t178 = (v7001 | v6995)
  t179 = (v7017 | v7008)
  t180 = (v7031 * v7024)
  t181 = (v7039 * v7037)
  t182 = extract<127:64>((zext<?>(v7039) * 0xeae197e32669693c))
  t183 = (v7042 + v7033)
  t184 = (v7041 + v7054)
  t185 = ((v7064 + v7046) + zext<?>(v7058))
  t186 = (v7162 * v7164)
  t187 = (v7172 | v6986)
  t188 = (v7174 | v7155)
  t189 = (v7188 * v7164)
  t190 = (v7194 * v7190)
  t191 = (v7196 + v7166)
  t192 = (v7208 * v7190)
  t193 = (v7216 * v7164)
  t194 = (v7164 * v7214)
  t195 = (v7243 >> 0x12)
  t196 = (v7245 + v7222)
  t197 = (v7218 + v7210)
  t198 = (v7252 + v7210)
  t199 = (v7200 + v7276)
  t200 = (v7268 - v7276)
  t201 = (v7309 + v7280)
  t202 = (v7334 | v7170)
  t203 = (v7341 | v6986)
  t204 = (v7348 | v7155)
  t205 = (v7369 * v7362)
  t206 = (v7375 + v7371)
  t207 = (v7377 * v3798)
  t208 = (v7604 + v2798)
  t209 = (v7608 * v7362)
  t210 = (v7616 + v7598)
  t211 = (v7679 * v7170)
  t212 = (v7691 - v7687)
  t213 = (v7728 + v7720)
  t214 = (v7730 + v7716)
  t215 = (v7757 * v7362)
  t216 = (v7763 + v7759)
  t217 = (v7788 * v7362)
  t218 = (v7794 + v7790)
  t219 = (v7819 * v7362)
  t220 = (v7825 + v7821)
  t221 = (v7827 * v6734)
  t222 = (v7850 * v7362)
  t223 = (v7856 + v7852)
  t224 = (v7858 * v3863)
  t225 = (v7881 * v7024)
  t226 = (v7889 * v7887)
  t227 = extract<127:64>((zext<?>(v7889) * 0x8948752d4be8e422))
  t228 = (v7892 + v7883)
  t229 = (v7896 + v7906)
  t230 = ((v7916 + v7898) + zext<?>(v7910))
  t231 = (v7983 * v7985)
  t232 = (v7181 * v7985)
  t233 = (v7995 * v7991)
  t234 = (v7997 + v7987)
  t235 = (v8009 * v7991)
  t236 = (v8017 * v7985)
  t237 = (v7985 * v8015)
  t238 = (v8019 + v8011)
  t239 = (v8027 + v8011)
  t240 = (v8001 + v8051)
  t241 = (v8043 - v8051)
  t242 = (v8071 + v8055)
  t243 = (v8094 * v7024)
  t244 = (v8102 * v8100)
  t245 = extract<127:64>((zext<?>(v8102) * 0x959921d4a976b84e))
  t246 = (v8105 + v8096)
  t247 = (v8104 + v8117)
  t248 = ((v8127 + v8109) + zext<?>(v8121))
  t249 = (v8240 - v8232)
  t250 = (v8250 + v8242)
  t251 = (v8252 * v8260)
  t252 = (v8262 + v8232)
  t253 = (v8274 - v8266)
  t254 = (v8284 + v8276)
  t255 = (v8286 * v8294)
  t256 = (v8300 - v8266)
  t257 = (v8266 + v8296)
  t258 = (v8302 - v8296)
  t259 = (v8326 - v8310)
  t260 = (v8318 - v8336)
  t261 = (v8350 + v8348)
  t262 = (v8310 + v3733)
  t263 = (v8360 + v8336)
  t264 = (v8376 + v8368)
  t265 = (v8447 * v8260)
  t266 = (v8437 - v8455)
  t267 = (v8467 + v8459)
  t268 = (v8469 * v8294)
  t269 = (v8459 - v8477)
  t270 = (v8489 + v8481)
  t271 = (v8481 - v8499)
  t272 = (v8511 + v8503)
  t273 = (v8503 - v8521)
  t274 = (v8533 + v8525)
  t275 = (v8555 + v8455)
  t276 = (v8563 + v8477)
  t277 = (v8571 + v8499)
  t278 = (v8579 + v8521)
  t279 = (v8603 + v8595)
  t280 = (v8605 + v6587)
  t281 = zext<?>(v9429)
  t282 = zext<?>(v9506)
  t283 = zext<?>(v9583)
  t284 = zext<?>(v9736)
  t285 = zext<?>(v9965)
  t286 = zext<?>(v10004)
  t287 = zext<?>(v10081)
  t288 = zext<?>(v10196)
  t289 = zext<?>(v10235)
  t290 = zext<?>(v10274)
  t291 = (v10408 << 0x12)
  t292 = (v10430 | v8649)
  t293 = (v10444 ^ v8705)
  t294 = (v10853 * v10851)
  t295 = (v10859 >> 0x20)
  t296 = (v10868 >> 0x3c)
  t297 = (v10861 >> (zext<64>(extract<7:0>(v10870)) & 0x3f))
  t298 = (v10877 ^ v10855)
  t299 = (v10886 * v10851)
  t300 = (v10893 ^ v10847)
  t301 = (v10918 * v10897)
  t302 = -(v10920)
  t303 = (v10936 * v10897)
  t304 = (v10942 ^ v10847)
  t305 = (v10944 ^ v10938)
  t306 = (v10958 * v10897)
  t307 = (v10964 - v10960)
  t308 = extract<63:56>(v2048)
  t309 = extract<55:48>(v2048)
  t310 = extract<47:40>(v2048)
  t311 = extract<39:32>(v2048)
  t312 = extract<31:24>(v2048)
  t313 = extract<23:16>(v2048)
  t314 = extract<15:8>(v2048)
  t315 = extract<63:56>(v2050)
  t316 = extract<55:48>(v2050)
  t317 = extract<47:40>(v2050)
  t318 = extract<39:32>(v2050)
  t319 = extract<31:24>(v2050)
  t320 = extract<23:16>(v2050)
  t321 = extract<15:8>(v2050)
  t322 = extract<63:56>(v2054)
  t323 = extract<55:48>(v2054)
  t324 = extract<47:40>(v2054)
  t325 = extract<39:32>(v2054)
  t326 = extract<31:24>(v2054)
  t327 = extract<23:16>(v2054)
  t328 = extract<15:8>(v2054)
  t329 = extract<63:56>(v2058)
  t330 = extract<55:48>(v2058)
  t331 = extract<47:40>(v2058)
  t332 = extract<39:32>(v2058)
  t333 = extract<31:24>(v2058)
  t334 = extract<23:16>(v2058)
  t335 = extract<15:8>(v2058)
  t336 = extract<63:56>(v2056)
  t337 = extract<55:48>(v2056)
  t338 = extract<47:40>(v2056)
  t339 = extract<39:32>(v2056)
  t340 = extract<31:24>(v2056)
  t341 = extract<23:16>(v2056)
  t342 = extract<15:8>(v2056)
  t343 = extract<63:56>(v2051)
  t344 = extract<55:48>(v2051)
  t345 = extract<47:40>(v2051)
  t346 = extract<39:32>(v2051)
  t347 = extract<31:24>(v2051)
  t348 = extract<23:16>(v2051)
  t349 = extract<15:8>(v2051)
  t350 = extract<63:56>(v2053)
  t351 = extract<55:48>(v2053)
  t352 = extract<47:40>(v2053)
  t353 = extract<39:32>(v2053)
  t354 = extract<31:24>(v2053)
  t355 = extract<23:16>(v2053)
  t356 = extract<15:8>(v2053)
  t357 = extract<63:56>(v2055)
  t358 = extract<55:48>(v2055)
  t359 = extract<47:40>(v2055)
  t360 = extract<39:32>(v2055)
  t361 = extract<31:24>(v2055)
  t362 = extract<23:16>(v2055)
  t363 = extract<15:8>(v2055)
  t364 = extract<63:56>(v2057)
  t365 = extract<55:48>(v2057)
  t366 = extract<47:40>(v2057)
  t367 = extract<39:32>(v2057)
  t368 = extract<31:24>(v2057)
  t369 = extract<23:16>(v2057)
  t370 = extract<15:8>(v2057)
  t371 = extract<63:56>(v2403)
  t372 = extract<55:48>(v2403)
  t373 = extract<47:40>(v2403)
  t374 = extract<39:32>(v2403)
  t375 = extract<31:24>(v2403)
  t376 = extract<23:16>(v2403)
  t377 = extract<15:8>(v2403)
  t378 = extract<63:56>(v2059)
  t379 = extract<55:48>(v2059)
  t380 = extract<47:40>(v2059)
  t381 = extract<39:32>(v2059)
  t382 = extract<31:24>(v2059)
  t383 = extract<23:16>(v2059)
  t384 = extract<15:8>(v2059)
  t385 = extract<63:56>(v2049)
  t386 = extract<55:48>(v2049)
  t387 = extract<47:40>(v2049)
  t388 = extract<39:32>(v2049)
  t389 = extract<31:24>(v2049)
  t390 = extract<23:16>(v2049)
  t391 = extract<15:8>(v2049)
  t392 = (v2809 - 0x20)
  t393 = (extract<31:0>(v2800) + zext<?>(v2818))
  t394 = (v2963 - v2970)
  t395 = ((v2978 == 1) ? 0x1 : 0x0)
  t396 = extract<63:56>(v2798)
  t397 = extract<55:48>(v2798)
  t398 = extract<47:40>(v2798)
  t399 = extract<39:32>(v2798)
  t400 = extract<31:24>(v2798)
  t401 = extract<23:16>(v2798)
  t402 = extract<15:8>(v2798)
  t403 = extract<63:56>(v2948)
  t404 = extract<55:48>(v2948)
  t405 = extract<47:40>(v2948)
  t406 = extract<39:32>(v2948)
  t407 = extract<31:24>(v2948)
  t408 = extract<23:16>(v2948)
  t409 = extract<15:8>(v2948)
  t410 = (v3048 - v3066)
  t411 = extract<31:0>(v3085)
  t412 = (v3159 - v3166)
  t413 = ((v3174 == 1) ? 0x1 : 0x0)
  t414 = extract<31:0>(v3178)
  t415 = (((v3081 == 1) ? 0x1 : 0x0) & ((v2978 == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v3187)
  t417 = (v3188 & extract<31:0>(v3178))
  t418 = extract<63:56>(v3192)
  t419 = extract<55:48>(v3192)
  t420 = extract<47:40>(v3192)
  t421 = extract<39:32>(v3192)
  t422 = extract<31:24>(v3191)
  t423 = extract<23:16>(v3191)
  t424 = extract<15:8>(v3191)
  t425 = extract<63:56>(v3746)
  t426 = extract<55:48>(v3746)
  t427 = extract<47:40>(v3746)
  t428 = extract<39:32>(v3746)
  t429 = extract<31:24>(v3746)
  t430 = extract<23:16>(v3746)
  t431 = extract<15:8>(v3746)
  t432 = extract<63:56>(v3785)
  t433 = extract<55:48>(v3785)
  t434 = extract<47:40>(v3785)
  t435 = extract<39:32>(v3785)
  t436 = extract<31:24>(v3785)
  t437 = extract<23:16>(v3785)
  t438 = extract<15:8>(v3785)
  t439 = extract<63:56>(v3798)
  t440 = extract<55:48>(v3798)
  t441 = extract<47:40>(v3798)
  t442 = extract<39:32>(v3798)
  t443 = extract<31:24>(v3798)
  t444 = extract<23:16>(v3798)
  t445 = extract<15:8>(v3798)
  t446 = extract<63:56>(v3850)
  t447 = extract<55:48>(v3850)
  t448 = extract<47:40>(v3850)
  t449 = extract<39:32>(v3850)
  t450 = extract<31:24>(v3850)
  t451 = extract<23:16>(v3850)
  t452 = extract<15:8>(v3850)
  t453 = extract<63:56>(v3863)
  t454 = extract<55:48>(v3863)
  t455 = extract<47:40>(v3863)
  t456 = extract<39:32>(v3863)
  t457 = extract<31:24>(v3863)
  t458 = extract<23:16>(v3863)
  t459 = extract<15:8>(v3863)
  t460 = extract<63:56>(v3902)
  t461 = extract<55:48>(v3902)
  t462 = extract<47:40>(v3902)
  t463 = extract<39:32>(v3902)
  t464 = extract<31:24>(v3902)
  t465 = extract<23:16>(v3902)
  t466 = extract<15:8>(v3902)
  t467 = extract<63:56>(v4316)
  t468 = extract<55:48>(v4316)
  t469 = extract<47:40>(v4316)
  t470 = extract<39:32>(v4316)
  t471 = extract<31:24>(v4316)
  t472 = extract<23:16>(v4316)
  t473 = extract<15:8>(v4316)
  t474 = extract<63:56>(v5467)
  t475 = extract<55:48>(v5467)
  t476 = extract<47:40>(v5467)
  t477 = extract<39:32>(v5467)
  t478 = extract<31:24>(v5467)
  t479 = extract<23:16>(v5467)
  t480 = extract<15:8>(v5467)
  t481 = (v5625 - v5632)
  t482 = ((v5640 == 1) ? 0x1 : 0x0)
  t483 = (v5699 - v5706)
  t484 = extract<31:0>(v5723)
  t485 = ((v5721 == 1) ? 0x1 : 0x0)
  t486 = (v5795 - v5802)
  t487 = extract<31:0>(v5819)
  t488 = extract<63:56>(v5882)
  t489 = extract<55:48>(v5882)
  t490 = extract<47:40>(v5882)
  t491 = extract<39:32>(v5882)
  t492 = extract<31:24>(v5882)
  t493 = extract<23:16>(v5882)
  t494 = extract<15:8>(v5882)
  t495 = (((v5721 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0))
  t496 = zext<?>(v5986)
  t497 = (v5987 & v5821)
  t498 = extract<63:56>(v5991)
  t499 = extract<55:48>(v5991)
  t500 = extract<47:40>(v5991)
  t501 = extract<39:32>(v5991)
  t502 = extract<31:24>(v5990)
  t503 = extract<23:16>(v5990)
  t504 = extract<15:8>(v5990)
  t505 = extract<63:56>(v6587)
  t506 = extract<55:48>(v6587)
  t507 = extract<47:40>(v6587)
  t508 = extract<39:32>(v6587)
  t509 = extract<31:24>(v6587)
  t510 = extract<23:16>(v6587)
  t511 = extract<15:8>(v6587)
  t512 = extract<63:56>(v6668)
  t513 = extract<55:48>(v6668)
  t514 = extract<47:40>(v6668)
  t515 = extract<39:32>(v6668)
  t516 = extract<31:24>(v6668)
  t517 = extract<23:16>(v6668)
  t518 = extract<15:8>(v6668)
  t519 = extract<31:0>(v6734)
  t520 = (v6736 & 0x3ffff)
  t521 = (((v5817 == 1) ? 0x1 : 0x0) & ((v5640 == 1) ? 0x1 : 0x0))
  t522 = zext<?>(v6869)
  t523 = (v6873 & v6870)
  t524 = (((v3174 == 1) ? 0x1 : 0x0) & ((v2978 == 1) ? 0x1 : 0x0))
  t525 = zext<?>(v6894)
  t526 = (extract<31:0>(v6898) & v6895)
  t527 = (v6900 | 0x1)
  t528 = (v6962 | v6876)
  t529 = (v6970 | 0x1)
  t530 = extract<63:56>(v7076)
  t531 = extract<55:48>(v7076)
  t532 = extract<47:40>(v7076)
  t533 = extract<39:32>(v7076)
  t534 = extract<31:24>(v7076)
  t535 = extract<23:16>(v7076)
  t536 = extract<15:8>(v7076)
  t537 = extract<63:56>(v6851)
  t538 = extract<55:48>(v6851)
  t539 = extract<47:40>(v6851)
  t540 = extract<39:32>(v6851)
  t541 = extract<31:24>(v6851)
  t542 = extract<23:16>(v6851)
  t543 = extract<15:8>(v6851)
  t544 = extract<63:56>(v7313)
  t545 = extract<55:48>(v7313)
  t546 = extract<47:40>(v7313)
  t547 = extract<39:32>(v7313)
  t548 = extract<31:24>(v7313)
  t549 = extract<23:16>(v7313)
  t550 = extract<15:8>(v7313)
  t551 = extract<63:56>(v7385)
  t552 = extract<55:48>(v7385)
  t553 = extract<47:40>(v7385)
  t554 = extract<39:32>(v7385)
  t555 = extract<31:24>(v7385)
  t556 = extract<23:16>(v7385)
  t557 = extract<15:8>(v7385)
  t558 = extract<63:56>(v7620)
  t559 = extract<55:48>(v7620)
  t560 = extract<47:40>(v7620)
  t561 = extract<39:32>(v7620)
  t562 = extract<31:24>(v7620)
  t563 = extract<23:16>(v7620)
  t564 = extract<15:8>(v7620)
  t565 = extract<63:56>(v7738)
  t566 = extract<55:48>(v7738)
  t567 = extract<47:40>(v7738)
  t568 = extract<39:32>(v7738)
  t569 = extract<31:24>(v7738)
  t570 = extract<23:16>(v7738)
  t571 = extract<15:8>(v7738)
  t572 = extract<63:56>(v7835)
  t573 = extract<55:48>(v7835)
  t574 = extract<47:40>(v7835)
  t575 = extract<39:32>(v7835)
  t576 = extract<31:24>(v7835)
  t577 = extract<23:16>(v7835)
  t578 = extract<15:8>(v7835)
  t579 = extract<63:56>(v7866)
  t580 = extract<55:48>(v7866)
  t581 = extract<47:40>(v7866)
  t582 = extract<39:32>(v7866)
  t583 = extract<31:24>(v7866)
  t584 = extract<23:16>(v7866)
  t585 = extract<15:8>(v7866)
  t586 = extract<63:56>(v8075)
  t587 = extract<55:48>(v8075)
  t588 = extract<47:40>(v8075)
  t589 = extract<39:32>(v8075)
  t590 = extract<31:24>(v8075)
  t591 = extract<23:16>(v8075)
  t592 = extract<15:8>(v8075)
  t593 = extract<63:56>(v8392)
  t594 = extract<55:48>(v8392)
  t595 = extract<47:40>(v8392)
  t596 = extract<39:32>(v8392)
  t597 = extract<31:24>(v8392)
  t598 = extract<23:16>(v8392)
  t599 = extract<15:8>(v8392)
  t600 = extract<63:56>(v8649)
  t601 = extract<55:48>(v8649)
  t602 = extract<47:40>(v8649)
  t603 = extract<39:32>(v8649)
  t604 = extract<31:24>(v8649)
  t605 = extract<23:16>(v8649)
  t606 = extract<15:8>(v8649)
  t607 = extract<63:56>(v8655)
  t608 = extract<55:48>(v8655)
  t609 = extract<47:40>(v8655)
  t610 = extract<39:32>(v8655)
  t611 = extract<31:24>(v8655)
  t612 = extract<23:16>(v8655)
  t613 = extract<15:8>(v8655)
  t614 = extract<63:56>(v8661)
  t615 = extract<55:48>(v8661)
  t616 = extract<47:40>(v8661)
  t617 = extract<39:32>(v8661)
  t618 = extract<31:24>(v8661)
  t619 = extract<23:16>(v8661)
  t620 = extract<15:8>(v8661)
  t621 = extract<63:56>(v8669)
  t622 = extract<55:48>(v8669)
  t623 = extract<47:40>(v8669)
  t624 = extract<39:32>(v8669)
  t625 = extract<31:24>(v8669)
  t626 = extract<23:16>(v8669)
  t627 = extract<15:8>(v8669)
  t628 = extract<63:56>(v8681)
  t629 = extract<55:48>(v8681)
  t630 = extract<47:40>(v8681)
  t631 = extract<39:32>(v8681)
  t632 = extract<31:24>(v8681)
  t633 = extract<23:16>(v8681)
  t634 = extract<15:8>(v8681)
  t635 = extract<63:56>(v8949)
  t636 = extract<55:48>(v8949)
  t637 = extract<47:40>(v8949)
  t638 = extract<39:32>(v8949)
  t639 = extract<31:24>(v8949)
  t640 = extract<23:16>(v8949)
  t641 = extract<15:8>(v8949)
  t642 = extract<63:56>(v8996)
  t643 = extract<55:48>(v8996)
  t644 = extract<47:40>(v8996)
  t645 = extract<39:32>(v8996)
  t646 = extract<31:24>(v8996)
  t647 = extract<23:16>(v8996)
  t648 = extract<15:8>(v8996)
  t649 = extract<63:56>(v8699)
  t650 = extract<55:48>(v8699)
  t651 = extract<47:40>(v8699)
  t652 = extract<39:32>(v8699)
  t653 = extract<31:24>(v8699)
  t654 = extract<23:16>(v8699)
  t655 = extract<15:8>(v8699)
  t656 = extract<63:56>(v8679)
  t657 = extract<55:48>(v8679)
  t658 = extract<47:40>(v8679)
  t659 = extract<39:32>(v8679)
  t660 = extract<31:24>(v8679)
  t661 = extract<23:16>(v8679)
  t662 = extract<15:8>(v8679)
  t663 = extract<63:56>(v9074)
  t664 = extract<55:48>(v9074)
  t665 = extract<47:40>(v9074)
  t666 = extract<39:32>(v9074)
  t667 = extract<31:24>(v9074)
  t668 = extract<23:16>(v9074)
  t669 = extract<15:8>(v9074)
  t670 = extract<63:56>(v8683)
  t671 = extract<55:48>(v8683)
  t672 = extract<47:40>(v8683)
  t673 = extract<39:32>(v8683)
  t674 = extract<31:24>(v8683)
  t675 = extract<23:16>(v8683)
  t676 = extract<15:8>(v8683)
  t677 = extract<63:56>(v8685)
  t678 = extract<55:48>(v8685)
  t679 = extract<47:40>(v8685)
  t680 = extract<39:32>(v8685)
  t681 = extract<31:24>(v8685)
  t682 = extract<23:16>(v8685)
  t683 = extract<15:8>(v8685)
  t684 = extract<63:56>(v8691)
  t685 = extract<55:48>(v8691)
  t686 = extract<47:40>(v8691)
  t687 = extract<39:32>(v8691)
  t688 = extract<31:24>(v8691)
  t689 = extract<23:16>(v8691)
  t690 = extract<15:8>(v8691)
  t691 = extract<63:56>(v9071)
  t692 = extract<55:48>(v9071)
  t693 = extract<47:40>(v9071)
  t694 = extract<39:32>(v9071)
  t695 = extract<31:24>(v9071)
  t696 = extract<23:16>(v9071)
  t697 = extract<15:8>(v9071)
  t698 = extract<63:56>(v8701)
  t699 = extract<55:48>(v8701)
  t700 = extract<47:40>(v8701)
  t701 = extract<39:32>(v8701)
  t702 = extract<31:24>(v8701)
  t703 = extract<23:16>(v8701)
  t704 = extract<15:8>(v8701)
  t705 = extract<63:56>(v8705)
  t706 = extract<55:48>(v8705)
  t707 = extract<47:40>(v8705)
  t708 = extract<39:32>(v8705)
  t709 = extract<31:24>(v8705)
  t710 = extract<23:16>(v8705)
  t711 = extract<15:8>(v8705)
  t712 = concat(v8762, v8763, v8764, v8765, v8766, v8767, v8768, v8769, v8743, v8744, v8745, v8746, v8747, v8748, v8749, v8750)
  t713 = concat(v8792, v8793, v8794, v8795, v8796, v8797, v8798, v8799, v8773, v8774, v8775, v8776, v8777, v8778, v8779, v8780)
  t714 = concat(v8833, v8834, v8835, v8836, v8837, v8838, v8839, v8840, v8822, v8823, v8824, v8825, v8826, v8827, v8828, v8829)
  t715 = concat(v8939, v8940, v8941, v8942, v8943, v8944, v8945, v8946, v8901, v8902, v8903, v8904, v8905, v8906, v8907, v8908)
  t716 = concat(v9129, v9130, v9131, v9132, v9133, v9134, v9135, v9136, v9118, v9119, v9120, v9121, v9122, v9123, v9124, v9125)
  t717 = concat(v9151, v9152, v9153, v9154, v9155, v9156, v9157, v9158, v9140, v9141, v9142, v9143, v9144, v9145, v9146, v9147)
  t718 = concat(v9192, v9193, v9194, v9195, v9196, v9197, v9198, v9199, v9173, v9174, v9175, v9176, v9177, v9178, v9179, v9180)
  t719 = concat(v9252, v9253, v9254, v9255, v9256, v9257, v9258, v9259, v9233, v9234, v9235, v9236, v9237, v9238, v9239, v9240)
  t720 = concat(v9282, v9283, v9284, v9285, v9286, v9287, v9288, v9289, v9263, v9264, v9265, v9266, v9267, v9268, v9269, v9270)
  t721 = concat(v9293, v9294, v9295, v9296, v9297, v9298, v9299, v9300, v9274, v9275, v9276, v9277, v9278, v9279, v9280, v9281)
  t722 = extract<63:56>(v10422)
  t723 = extract<55:48>(v10422)
  t724 = extract<47:40>(v10422)
  t725 = extract<39:32>(v10422)
  t726 = extract<31:24>(v10422)
  t727 = extract<23:16>(v10422)
  t728 = extract<15:8>(v10422)
  t729 = extract<63:56>(v10412)
  t730 = extract<55:48>(v10412)
  t731 = extract<47:40>(v10412)
  t732 = extract<39:32>(v10412)
  t733 = extract<31:24>(v10412)
  t734 = extract<23:16>(v10412)
  t735 = extract<15:8>(v10412)
  t736 = extract<63:56>(v10420)
  t737 = extract<55:48>(v10420)
  t738 = extract<47:40>(v10420)
  t739 = extract<39:32>(v10420)
  t740 = extract<31:24>(v10420)
  t741 = extract<23:16>(v10420)
  t742 = extract<15:8>(v10420)
  t743 = extract<63:56>(v10414)
  t744 = extract<55:48>(v10414)
  t745 = extract<47:40>(v10414)
  t746 = extract<39:32>(v10414)
  t747 = extract<31:24>(v10414)
  t748 = extract<23:16>(v10414)
  t749 = extract<15:8>(v10414)
  t750 = extract<63:56>(v10428)
  t751 = extract<55:48>(v10428)
  t752 = extract<47:40>(v10428)
  t753 = extract<39:32>(v10428)
  t754 = extract<31:24>(v10428)
  t755 = extract<23:16>(v10428)
  t756 = extract<15:8>(v10428)
  t757 = extract<63:56>(v10424)
  t758 = extract<55:48>(v10424)
  t759 = extract<47:40>(v10424)
  t760 = extract<39:32>(v10424)
  t761 = extract<31:24>(v10424)
  t762 = extract<23:16>(v10424)
  t763 = extract<15:8>(v10424)
  t764 = extract<63:56>(v10426)
  t765 = extract<55:48>(v10426)
  t766 = extract<47:40>(v10426)
  t767 = extract<39:32>(v10426)
  t768 = extract<31:24>(v10426)
  t769 = extract<23:16>(v10426)
  t770 = extract<15:8>(v10426)
  t771 = extract<63:56>(v10446)
  t772 = extract<55:48>(v10446)
  t773 = extract<47:40>(v10446)
  t774 = extract<39:32>(v10446)
  t775 = extract<31:24>(v10446)
  t776 = extract<23:16>(v10446)
  t777 = extract<15:8>(v10446)
  t778 = extract<63:56>(v10725)
  t779 = extract<55:48>(v10725)
  t780 = extract<47:40>(v10725)
  t781 = extract<39:32>(v10725)
  t782 = extract<31:24>(v10725)
  t783 = extract<23:16>(v10725)
  t784 = extract<15:8>(v10725)
  t785 = extract<63:56>(v10765)
  t786 = extract<55:48>(v10765)
  t787 = extract<47:40>(v10765)
  t788 = extract<39:32>(v10765)
  t789 = extract<31:24>(v10765)
  t790 = extract<23:16>(v10765)
  t791 = extract<15:8>(v10765)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141383a27: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1405213de: mov rbp, rsp
    rbp = v2770;

    // 0x1405213e8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1405213f0: lea rax, [rcx + 0x20]
    rax = t1;

    // 0x1405213f4: mov rdx, rcx
    rdx = v2792;

    // 0x1405213f7: mov rsi, rcx
    rsi = v2792;

    // 0x1405213fa: shr rdx, 0x26
    rdx = t2;

    // 0x140521408: and rax, rcx
    rax = t3;

    // 0x14052140f: adc edx, 0
    rdx = t4;

    // 0x140521412: shl rdx, 0x26
    rdx = t5;

    // 0x140521416: or rdx, rax
    rdx = t6;

    // 0x140521420: mov r9, rax
    r9 = v2847;

    // 0x140521423: mov r8, rax
    r8 = v2847;

    // 0x140521426: sub r9, rdx
    r9 = t7;

    // 0x140521433: mov rdi, rsi
    rdi = v2798;

    // 0x140521436: xor rdi, rax
    rdi = t8;

    // 0x140521439: imul rdi, rax
    rdi = t9;

    // 0x14052143d: mov rcx, rdi
    rcx = v2872;

    // 0x140521440: shr rcx, 0x3c
    rcx = t10;

    // 0x140521444: mov r14, rdi
    r14 = v2872;

    // 0x140521447: shr r14, 0x20
    r14 = t11;

    // 0x14052144b: shr r14, cl
    r14 = t12;

    // 0x140521458: mov r11, rsi
    r11 = v2798;

    // 0x14052145b: xor r11, r10
    r11 = t13;

    // 0x14052145e: imul r11, r10
    r11 = t14;

    // 0x140521462: mov rcx, r11
    rcx = v2912;

    // 0x140521465: shr rcx, 0x3c
    rcx = t15;

    // 0x140521469: mov rbx, r11
    rbx = v2912;

    // 0x14052146c: shr rbx, 0x20
    rbx = t16;

    // 0x140521470: shr rbx, cl
    rbx = t17;

    // 0x140521473: xor r14, rdi
    r14 = t18;

    // 0x140521476: imul r14, rax
    r14 = t19;

    // 0x14052147a: xor rbx, r11
    rbx = t20;

    // 0x14052147d: imul rbx, r10
    rbx = t21;

    // 0x140521481: xor rbx, r14
    rbx = t22;

    // 0x140521491: sete bl
    rbx = t23;

    // 0x1405214a8: mov rdi, rsi
    rdi = v2798;

    // 0x1405214ab: xor rdi, rax
    rdi = t24;

    // 0x1405214ae: imul rdi, rax
    rdi = t25;

    // 0x1405214b2: mov rcx, rdi
    rcx = v3008;

    // 0x1405214b5: shr rcx, 0x3c
    rcx = t26;

    // 0x1405214b9: mov r10, rdi
    r10 = v3008;

    // 0x1405214bc: shr r10, 0x20
    r10 = t27;

    // 0x1405214c0: shr r10, cl
    r10 = t28;

    // 0x1405214c3: xor r10, rdi
    r10 = t29;

    // 0x1405214c6: imul r10, rax
    r10 = t30;

    // 0x1405214ca: xor r10, r14
    r10 = t31;

    // 0x1405214e0: sete cl
    rcx = t32;

    // 0x1405214e3: mov r11, rcx
    r11 = v3083;

    // 0x1405214f7: mov rdi, rsi
    rdi = v2798;

    // 0x1405214fa: xor rdi, rax
    rdi = t33;

    // 0x1405214fd: imul rdi, rax
    rdi = t34;

    // 0x140521501: mov rcx, rdi
    rcx = v3109;

    // 0x140521504: shr rcx, 0x3c
    rcx = t35;

    // 0x140521508: mov r10, rdi
    r10 = v3109;

    // 0x14052150b: shr r10, 0x20
    r10 = t36;

    // 0x14052150f: shr r10, cl
    r10 = t37;

    // 0x140521512: mov ecx, r11d
    rcx = t38;

    // 0x140521515: and cl, bl
    rcx = t39;

    // 0x140521517: xor r10, rdi
    r10 = t40;

    // 0x14052151a: imul r10, rax
    r10 = t41;

    // 0x14052151e: xor r10, r14
    r10 = t42;

    // 0x140521533: sete al
    rax = t43;

    // 0x140521539: movzx ecx, cl
    rcx = t44;

    // 0x14052153c: and ecx, eax
    rcx = t45;

    // 0x140521542: mov rax, rcx
    rax = v3192;

    // 0x140521545: imul rax, r9
    rax = t46;

    // 0x140521549: add rdx, rax
    rdx = t47;

    // 0x14052154c: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x14052156b: sub r9, rax
    r9 = t48;

    // 0x14052157b: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x1405215a1: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1405215bd: mov r14, rax
    r14 = v3336;

    // 0x1405215c0: mov rbx, rax
    rbx = v3336;

    // 0x1405215c3: xor r14, r11
    r14 = v3338;

    // 0x1405215ca: mov rcx, r14
    rcx = v3351;

    // 0x1405215d1: mov rsi, r14
    rsi = v3351;

    // 0x1405215e8: mov r15, rax
    r15 = v3336;

    // 0x1405215eb: xor r15, r14
    r15 = v3387;

    // 0x1405215f2: mov rcx, r15
    rcx = v3398;

    // 0x1405215f9: mov r13, r15
    r13 = v3398;

    // 0x140521630: mov r14, rbx
    r14 = v3342;

    // 0x140521637: xor r14, r11
    r14 = v3475;

    // 0x14052163e: mov rcx, r14
    rcx = v3497;

    // 0x140521645: mov r15, r14
    r15 = v3497;

    // 0x140521682: mov r14, rbx
    r14 = v3342;

    // 0x140521685: xor r14, r11
    r14 = v3583;

    // 0x14052168c: mov rcx, r14
    rcx = v3594;

    // 0x140521693: mov r15, r14
    r15 = v3594;

    // 0x1405216cd: imul r10, rcx
    r10 = v3315;

    // 0x1405216d1: add r10, r9
    r10 = t49;

    // 0x1405216e4: mov r8, rdi
    r8 = v3254;

    // 0x1405216eb: imul r10, rdi
    r10 = v3695;

    // 0x1405216ef: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1405216fa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14052171e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14052172a: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140521736: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140521763: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140521772: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14052179f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1405217d0: mov rcx, r10
    rcx = v3941;

    // 0x1405217e7: mov rdx, r10
    rdx = v3941;

    // 0x1405217ea: mov rax, r10
    rax = v3941;

    // 0x1405217fb: or rdx, r9
    rdx = v3956;

    // 0x140521808: xor r10, r9
    r10 = v4004;

    // 0x14052180f: mov rcx, r10
    rcx = v4013;

    // 0x140521816: mov r12, r10
    r12 = v4013;

    // 0x14052182d: mov r15, rax
    r15 = v3965;

    // 0x140521830: xor r15, r11
    r15 = v4049;

    // 0x140521837: mov rcx, r15
    rcx = v4060;

    // 0x14052183e: mov r10, r15
    r10 = v4060;

    // 0x140521860: mov r11, rax
    r11 = v3965;

    // 0x14052186a: xor r11, r9
    r11 = v4111;

    // 0x140521871: mov rcx, r11
    rcx = v4133;

    // 0x140521878: mov r15, r11
    r15 = v4133;

    // 0x14052187f: shr r15, cl
    r15 = v4148;

    // 0x1405218ad: mov r10, rsi
    r10 = v4198;

    // 0x1405218b6: or r11, rcx
    r11 = v4164;

    // 0x1405218c7: mov r15, rax
    r15 = v3965;

    // 0x1405218ca: xor r15, r11
    r15 = v4226;

    // 0x1405218d1: mov rcx, r15
    rcx = v4237;

    // 0x1405218d8: mov r13, r15
    r13 = v4237;

    // 0x140521909: or rdi, qword ptr [rbp - 0x60]
    rdi = t50;

    // 0x14052190d: imul r10, rdi
    r10 = t51;

    // 0x14052191c: mov rcx, r9
    rcx = v4338;

    // 0x140521922: add rdx, r10
    rdx = t52;

    // 0x140521925: sub rcx, r10
    rcx = t53;

    // 0x140521928: imul rcx, r8
    rcx = v4358;

    // 0x140521939: mov r11, rax
    r11 = v4370;

    // 0x14052193c: xor r11, r10
    r11 = v4372;

    // 0x140521943: mov rcx, r11
    rcx = v4383;

    // 0x14052194a: mov rbx, r11
    rbx = v4383;

    // 0x140521965: mov r11, rax
    r11 = v4370;

    // 0x140521968: xor r11, r10
    r11 = v4423;

    // 0x14052196f: mov rcx, r11
    rcx = v4434;

    // 0x140521976: mov r15, r11
    r15 = v4434;

    // 0x140521995: mov r8, qword ptr [rbp - 0x98]
    r8 = v3273;

    // 0x14052199f: mov r14, rsi
    r14 = v4485;

    // 0x1405219d5: mov rdx, rax
    rdx = v4370;

    // 0x1405219d8: mov rsi, rax
    rsi = v4370;

    // 0x1405219e2: xor rdx, r15
    rdx = v4541;

    // 0x1405219e9: mov rcx, rdx
    rcx = v4565;

    // 0x1405219f0: mov rax, rdx
    rax = v4565;

    // 0x140521a31: xor rsi, rax
    rsi = v4657;

    // 0x140521a38: mov rcx, rsi
    rcx = v4666;

    // 0x140521a3f: mov r13, rsi
    r13 = v4666;

    // 0x140521a7b: or rcx, rdi
    rcx = v4316;

    // 0x140521a7e: mov rdi, r14
    rdi = v4493;

    // 0x140521a85: imul rax, rcx
    rax = t54;

    // 0x140521a8f: sub r11, rax
    r11 = t55;

    // 0x140521a95: mov r14, r8
    r14 = v4483;

    // 0x140521a98: add r10, rax
    r10 = t56;

    // 0x140521a9b: mov r8, qword ptr [rbp - 0x40]
    r8 = v3254;

    // 0x140521a9f: imul r11, r8
    r11 = v4796;

    // 0x140521aa3: add r10, r11
    r10 = t57;

    // 0x140521abf: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3224;

    // 0x140521ad7: imul rdx, rcx
    rdx = t58;

    // 0x140521ade: sub rax, rdx
    rax = t59;

    // 0x140521ae1: imul rax, r8
    rax = v4892;

    // 0x140521af5: add rdx, r11
    rdx = t60;

    // 0x140521b1d: imul rdx, rcx
    rdx = t61;

    // 0x140521b21: sub rax, rdx
    rax = t62;

    // 0x140521b27: add r15, rdx
    r15 = t63;

    // 0x140521b2a: imul rax, r8
    rax = v4982;

    // 0x140521b2e: add r15, rax
    r15 = t64;

    // 0x140521b48: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3811;

    // 0x140521b70: mov rdx, rdi
    rdx = v4772;

    // 0x140521ba1: imul rcx, rax
    rcx = t65;

    // 0x140521ba5: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5108;

    // 0x140521bad: sub rdi, rcx
    rdi = t66;

    // 0x140521bb3: add r9, rcx
    r9 = t67;

    // 0x140521bb6: imul rdi, r8
    rdi = v5132;

    // 0x140521bba: add r9, rdi
    r9 = t68;

    // 0x140521bca: mov r15, rsi
    r15 = v4859;

    // 0x140521bcd: mov rcx, r13
    rcx = v5029;

    // 0x140521be6: imul rax, r8
    rax = v5207;

    // 0x140521bea: mov r14, r8
    r14 = v4822;

    // 0x140521bfa: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4370;

    // 0x140521c01: xor rdi, rdx
    rdi = v5229;

    // 0x140521c08: mov rcx, rdi
    rcx = v5240;

    // 0x140521c0f: mov r8, rdi
    r8 = v5240;

    // 0x140521c42: mov r11, qword ptr [rbp - 0x88]
    r11 = v3965;

    // 0x140521c49: mov rdx, r11
    rdx = v5313;

    // 0x140521c4c: xor rdx, rax
    rdx = v5311;

    // 0x140521c53: mov rcx, rdx
    rcx = v5324;

    // 0x140521c5a: mov rsi, rdx
    rsi = v5324;

    // 0x140521c84: mov rax, rsi
    rax = v5364;

    // 0x140521c87: sub rax, rdi
    rax = v5396;

    // 0x140521c94: mov r8, qword ptr [rbp - 0xb8]
    r8 = v2798;

    // 0x140521c9b: xor r8, rsi
    r8 = t69;

    // 0x140521c9e: imul r8, rsi
    r8 = t70;

    // 0x140521ca2: mov rcx, r8
    rcx = v5417;

    // 0x140521ca5: shr rcx, 0x3c
    rcx = t71;

    // 0x140521ca9: mov r9, r8
    r9 = v5417;

    // 0x140521cac: shr r9, 0x20
    r9 = t72;

    // 0x140521cb0: shr r9, cl
    r9 = t73;

    // 0x140521cc0: xor r9, r8
    r9 = t74;

    // 0x140521cc3: imul r9, rsi
    r9 = t75;

    // 0x140521cc7: xor r9, qword ptr [rbp - 0x18]
    r9 = t76;

    // 0x140521cd2: imul rdx, qword ptr [rbp - 0x50]
    rdx = v5448;

    // 0x140521cd7: add rdx, rdi
    rdx = v5485;

    // 0x140521cda: mov rax, r9
    rax = v5467;

    // 0x140521cdd: sub rax, rdx
    rax = t77;

    // 0x140521cea: add r13, rax
    r13 = t78;

    // 0x140521cf7: mov r9, qword ptr [rbp - 0x90]
    r9 = v3850;

    // 0x140521cfe: mov rax, r9
    rax = v5519;

    // 0x140521d01: xor rax, rdi
    rax = t79;

    // 0x140521d04: imul rax, rdi
    rax = t80;

    // 0x140521d08: mov rcx, rax
    rcx = v5530;

    // 0x140521d0b: shr rcx, 0x3c
    rcx = t81;

    // 0x140521d0f: mov rsi, rax
    rsi = v5530;

    // 0x140521d12: shr rsi, 0x20
    rsi = t82;

    // 0x140521d16: shr rsi, cl
    rsi = t83;

    // 0x140521d19: xor rsi, rax
    rsi = t84;

    // 0x140521d26: mov r8, r9
    r8 = v5519;

    // 0x140521d29: xor r8, rax
    r8 = t85;

    // 0x140521d2c: imul r8, rax
    r8 = t86;

    // 0x140521d30: mov rcx, r8
    rcx = v5577;

    // 0x140521d33: shr rcx, 0x3c
    rcx = t87;

    // 0x140521d37: mov r10, r8
    r10 = v5577;

    // 0x140521d3a: shr r10, 0x20
    r10 = t88;

    // 0x140521d3e: shr r10, cl
    r10 = t89;

    // 0x140521d41: imul rsi, rdi
    rsi = t90;

    // 0x140521d45: xor r10, r8
    r10 = t91;

    // 0x140521d48: imul r10, rax
    r10 = t92;

    // 0x140521d4c: imul r13, qword ptr [rbp - 0x60]
    r13 = t93;

    // 0x140521d51: xor r10, rsi
    r10 = t94;

    // 0x140521d61: sete r10b
    r10 = t95;

    // 0x140521d73: mov rdi, r9
    rdi = v5519;

    // 0x140521d76: xor rdi, rax
    rdi = t96;

    // 0x140521d79: imul rdi, rax
    rdi = t97;

    // 0x140521d7d: mov rcx, rdi
    rcx = v5659;

    // 0x140521d80: shr rcx, 0x3c
    rcx = t98;

    // 0x140521d84: mov r8, rdi
    r8 = v5659;

    // 0x140521d87: shr r8, 0x20
    r8 = t99;

    // 0x140521d8b: shr r8, cl
    r8 = t100;

    // 0x140521d8e: xor r8, rdi
    r8 = t101;

    // 0x140521d91: imul r8, rax
    r8 = t102;

    // 0x140521d95: xor r8, rsi
    r8 = t103;

    // 0x140521da7: sete cl
    rcx = t104;

    // 0x140521daa: mov ebx, ecx
    rbx = t105;

    // 0x140521db9: mov rdi, r9
    rdi = v5519;

    // 0x140521dbc: xor rdi, rax
    rdi = t106;

    // 0x140521dbf: imul rdi, rax
    rdi = t107;

    // 0x140521dc3: mov rcx, rdi
    rcx = v5746;

    // 0x140521dc6: shr rcx, 0x3c
    rcx = t108;

    // 0x140521dca: mov r8, rdi
    r8 = v5746;

    // 0x140521dcd: shr r8, 0x20
    r8 = t109;

    // 0x140521dd1: shr r8, cl
    r8 = t110;

    // 0x140521dd4: xor r8, rdi
    r8 = t111;

    // 0x140521dd7: imul r8, rax
    r8 = t112;

    // 0x140521ddb: mov edi, ebx
    rdi = t105;

    // 0x140521ddd: and dil, r10b
    rdi = t113;

    // 0x140521de0: xor r8, rsi
    r8 = t114;

    // 0x140521df2: sete cl
    rcx = t115;

    // 0x140521df5: mov ebx, ecx
    rbx = t116;

    // 0x140521e04: mov r8, r9
    r8 = v5519;

    // 0x140521e07: xor r8, rax
    r8 = t117;

    // 0x140521e0a: imul r8, rax
    r8 = t118;

    // 0x140521e0e: mov rcx, r8
    rcx = v5842;

    // 0x140521e11: shr rcx, 0x3c
    rcx = t119;

    // 0x140521e15: mov r9, r8
    r9 = v5842;

    // 0x140521e18: shr r9, 0x20
    r9 = t120;

    // 0x140521e1c: shr r9, cl
    r9 = t121;

    // 0x140521e1f: xor r9, r8
    r9 = t122;

    // 0x140521e22: imul r9, rax
    r9 = t123;

    // 0x140521e26: xor r9, rsi
    r9 = t124;

    // 0x140521e30: add r13, rdx
    r13 = t125;

    // 0x140521e33: mov rax, r9
    rax = v5882;

    // 0x140521e36: sub rax, r13
    rax = t126;

    // 0x140521e43: add r9, rax
    r9 = t127;

    // 0x140521e50: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3342;

    // 0x140521e54: xor rdx, rax
    rdx = v5928;

    // 0x140521e5b: mov rcx, rdx
    rcx = v5939;

    // 0x140521e62: mov r10, rdx
    r10 = v5939;

    // 0x140521e77: movzx eax, dil
    rax = t128;

    // 0x140521e7b: and eax, ebx
    rax = t129;

    // 0x140521e81: imul r9, rax
    r9 = t130;

    // 0x140521e92: lea rsi, [r9 + r13]
    rsi = t131;

    // 0x140521ea0: sub rdi, rsi
    rdi = t132;

    // 0x140521ea3: imul rdi, rax
    rdi = v6037;

    // 0x140521ea7: sub r10, r13
    r10 = t133;

    // 0x140521eaa: sub r10, r9
    r10 = t134;

    // 0x140521ead: sub r10, rdi
    r10 = t135;

    // 0x140521eba: add r8, r10
    r8 = t136;

    // 0x140521ec7: mov r12, r11
    r12 = v5313;

    // 0x140521eca: xor r11, r10
    r11 = v6083;

    // 0x140521ed1: mov rcx, r11
    rcx = v6094;

    // 0x140521ed8: mov rdx, r11
    rdx = v6094;

    // 0x140521eec: mov r15, r12
    r15 = v6085;

    // 0x140521eef: xor r15, rbx
    r15 = v6123;

    // 0x140521ef6: mov rcx, r15
    rcx = v6134;

    // 0x140521efd: mov r14, r15
    r14 = v6134;

    // 0x140521f15: mov rax, qword ptr [rbp - 0x10]
    rax = v3673;

    // 0x140521f19: mov r15, qword ptr [rbp - 0x40]
    r15 = v3254;

    // 0x140521f24: imul r8, rax
    r8 = v6075;

    // 0x140521f4d: mov r11, r12
    r11 = v6085;

    // 0x140521f50: xor r11, r10
    r11 = v6246;

    // 0x140521f57: mov rcx, r11
    rcx = v6257;

    // 0x140521f5e: mov rbx, r11
    rbx = v6257;

    // 0x140521f93: mov rax, r12
    rax = v6085;

    // 0x140521f96: xor rax, r10
    rax = v6330;

    // 0x140521f9d: mov rcx, rax
    rcx = v6341;

    // 0x140521fa4: mov rbx, rax
    rbx = v6341;

    // 0x140521fab: shr rbx, cl
    rbx = v6356;

    // 0x140521fd6: xor r12, rax
    r12 = v6407;

    // 0x140521fdd: mov rcx, r12
    rcx = v6416;

    // 0x140521fe4: mov r11, r12
    r11 = v6416;

    // 0x140521ff7: mov r14, rcx
    r14 = v6454;

    // 0x14052200b: mov rax, r11
    rax = v6474;

    // 0x14052200e: sub rax, r13
    rax = t137;

    // 0x140522011: sub rax, r9
    rax = t138;

    // 0x140522014: sub rax, rdi
    rax = t139;

    // 0x140522017: sub rax, r8
    rax = t140;

    // 0x140522024: add rcx, rax
    rcx = t141;

    // 0x140522027: add rsi, qword ptr [rbp - 0xa8]
    rsi = t142;

    // 0x14052202e: add rsi, rdi
    rsi = t143;

    // 0x140522031: add rsi, r8
    rsi = t144;

    // 0x14052203e: add rax, rsi
    rax = t145;

    // 0x140522045: mov r11, r14
    r11 = v6461;

    // 0x14052204c: add rax, rcx
    rax = v6562;

    // 0x14052205d: mov r12, qword ptr [rbp - 0x30]
    r12 = v3224;

    // 0x14052207e: mov rcx, rsi
    rcx = v6629;

    // 0x140522084: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3746;

    // 0x14052208b: sub r9, rsi
    r9 = t146;

    // 0x140522098: add r9, rdi
    r9 = t147;

    // 0x14052209b: mov r8, qword ptr [rbp - 0x48]
    r8 = v4316;

    // 0x14052209f: or r8, qword ptr [rbp - 0x28]
    r8 = t148;

    // 0x1405220a7: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4747;

    // 0x1405220ab: or rdx, r8
    rdx = v6668;

    // 0x1405220ae: imul rdx, r9
    rdx = t149;

    // 0x1405220b2: mov r8, rcx
    r8 = v6638;

    // 0x1405220b5: sub r8, rdx
    r8 = t150;

    // 0x1405220b8: add rax, r8
    rax = t151;

    // 0x1405220ca: mov r14, qword ptr [rbp - 0x90]
    r14 = v3850;

    // 0x1405220d1: mov r8d, r14d
    r8 = t152;

    // 0x1405220d4: and r8d, ebx
    r8 = t153;

    // 0x1405220d7: mov r12, qword ptr [rbp - 0xc0]
    r12 = v6015;

    // 0x1405220de: imul rax, r12
    rax = v6709;

    // 0x1405220e2: sub rcx, rax
    rcx = t154;

    // 0x1405220e5: add rcx, r8
    rcx = t155;

    // 0x1405220e8: sub rcx, rdx
    rcx = t156;

    // 0x1405220eb: add rcx, rdi
    rcx = t157;

    // 0x1405220ee: sub r9, rax
    r9 = t158;

    // 0x1405220f1: sub r9, rdx
    r9 = t159;

    // 0x1405220f4: add rdx, rsi
    rdx = t160;

    // 0x1405220f7: add rdx, rax
    rdx = t161;

    // 0x1405220fa: imul rcx, qword ptr [rbp - 0x10]
    rcx = v6777;

    // 0x1405220ff: sub r9, rcx
    r9 = t162;

    // 0x140522102: add rdx, rcx
    rdx = t163;

    // 0x14052210f: add rcx, rdx
    rcx = t164;

    // 0x140522116: add rcx, r9
    rcx = v6839;

    // 0x140522119: mov eax, dword ptr [rbp - 0x68]
    rax = t165;

    // 0x14052211c: and al, byte ptr [rbp - 1]
    rax = t166;

    // 0x14052211f: movzx eax, al
    rax = t167;

    // 0x140522122: mov ebx, dword ptr [rbp - 0x6c]
    rbx = t168;

    // 0x140522125: and ebx, eax
    rbx = t169;

    // 0x140522127: mov eax, dword ptr [rbp - 0x7c]
    rax = t170;

    // 0x14052212a: and al, byte ptr [rbp - 2]
    rax = t171;

    // 0x14052212d: movzx eax, al
    rax = t172;

    // 0x140522130: mov rdx, qword ptr [rbp - 0x128]
    rdx = v3083;

    // 0x140522137: and edx, eax
    rdx = t173;

    // 0x14052213c: mov rax, qword ptr [rbp - 0x40]
    rax = v3254;

    // 0x14052215a: mov rax, rdx
    rax = v6901;

    // 0x14052215d: or eax, r12d
    rax = t174;

    // 0x140522160: or eax, ebx
    rax = t175;

    // 0x140522162: or eax, esi
    rax = t176;

    // 0x140522164: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v4730;

    // 0x14052216b: or rax, rbx
    rax = t177;

    // 0x14052216e: mov rdx, rax
    rdx = v6988;

    // 0x140522171: mov r15, qword ptr [rbp - 0xe8]
    r15 = v4528;

    // 0x140522178: mov rax, r15
    rax = v6997;

    // 0x14052217f: or rax, rdx
    rax = t178;

    // 0x140522182: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4628;

    // 0x140522189: or r11, r9
    r11 = v7015;

    // 0x14052218c: or r11, rax
    r11 = t179;

    // 0x140522199: imul rsi, r11
    rsi = t180;

    // 0x1405221a7: mov rax, r11
    rax = v7024;

    // 0x1405221aa: mul rdx
    rax = t181;
    rdx = t182;

    // 0x1405221ad: add rdx, rsi
    rdx = t183;

    // 0x1405221ba: add rax, rsi
    rax = t184;

    // 0x1405221c7: adc rsi, rdx
    rsi = t185;

    // 0x1405221ca: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2673;

    // 0x1405221d1: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6587;

    // 0x1405221dd: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3772;

    // 0x1405221e8: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3759;

    // 0x1405221f6: add rdx, rcx
    rdx = v7108;

    // 0x1405221f9: add rdx, rsi
    rdx = v7102;

    // 0x140522204: or r15, r9
    r15 = v6997;

    // 0x140522211: mov r10, qword ptr [rbp - 0x120]
    r10 = v3785;

    // 0x140522218: imul rcx, r10
    rcx = t186;

    // 0x14052221c: mov r9, qword ptr [rbp - 0x48]
    r9 = v6668;

    // 0x140522220: mov rdi, r9
    rdi = v7170;

    // 0x140522223: or rdi, rbx
    rdi = t187;

    // 0x140522226: or rdi, r15
    rdi = t188;

    // 0x140522229: mov rsi, rdi
    rsi = v7181;

    // 0x14052222c: imul rsi, r10
    rsi = t189;

    // 0x14052223a: imul rax, rsi
    rax = t190;

    // 0x14052223e: add rax, rcx
    rax = t191;

    // 0x14052224b: imul rdx, rsi
    rdx = t192;

    // 0x14052225d: imul rsi, r10
    rsi = t193;

    // 0x140522261: imul r10, rcx
    r10 = t194;

    // 0x140522265: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3224;

    // 0x14052226f: mov r8, r14
    r8 = v6734;

    // 0x140522272: shr r8, cl
    r8 = t195;

    // 0x140522275: add r8, r10
    r8 = t196;

    // 0x140522278: add rsi, rdx
    rsi = t197;

    // 0x14052227b: add r8, rdx
    r8 = t198;

    // 0x14052227e: imul rsi, r12
    rsi = v7260;

    // 0x140522282: add rax, rsi
    rax = t199;

    // 0x140522285: sub r8, rsi
    r8 = t200;

    // 0x140522288: mov r10, qword ptr [rbp - 0x18]
    r10 = v6461;

    // 0x14052228c: mov rsi, r10
    rsi = v7296;

    // 0x14052228f: mov rdx, qword ptr [rbp - 0x10]
    rdx = v6189;

    // 0x140522293: or rsi, rdx
    rsi = v7300;

    // 0x140522296: imul r8, rsi
    r8 = v7288;

    // 0x14052229a: add r8, rax
    r8 = t201;

    // 0x1405222a1: mov rax, r12
    rax = v6747;

    // 0x1405222a7: or rax, r9
    rax = t202;

    // 0x1405222aa: or rax, rbx
    rax = t203;

    // 0x1405222ad: or rax, r15
    rax = t204;

    // 0x1405222b0: or rax, r10
    rax = v7355;

    // 0x1405222bd: imul rcx, rax
    rcx = t205;

    // 0x1405222cb: add rdx, rcx
    rdx = t206;

    // 0x1405222ce: imul rdx, qword ptr [rbp - 0x130]
    rdx = t207;

    // 0x1405222e4: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4370;

    // 0x1405222eb: mov r8, r15
    r8 = v7402;

    // 0x1405222ee: xor r8, rdx
    r8 = v7400;

    // 0x1405222f5: mov rcx, r8
    rcx = v7413;

    // 0x1405222fc: mov r10, r8
    r10 = v7413;

    // 0x140522317: mov r8, r15
    r8 = v7402;

    // 0x14052231a: xor r8, rdx
    r8 = v7453;

    // 0x140522321: mov rcx, r8
    rcx = v7464;

    // 0x140522324: mov r15, r8
    r15 = v7464;

    // 0x140522356: mov r10, qword ptr [rbp - 0x98]
    r10 = v3273;

    // 0x14052235d: mov rcx, r10
    rcx = v7530;

    // 0x1405223a5: add r8, qword ptr [rbp - 0xb8]
    r8 = t208;

    // 0x1405223ac: imul r8, rax
    r8 = t209;

    // 0x1405223b0: add r8, rcx
    r8 = t210;

    // 0x1405223c4: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3965;

    // 0x1405223d9: add rdx, rcx
    rdx = v7647;

    // 0x1405223dc: mov r15, qword ptr [rbp - 0x58]
    r15 = v4747;

    // 0x1405223ee: mov r10, qword ptr [rbp - 0x168]
    r10 = v3323;

    // 0x1405223f9: sub rcx, rdx
    rcx = v7647;

    // 0x1405223fc: add r8, rcx
    r8 = v7671;

    // 0x1405223ff: imul r8, r9
    r8 = t211;

    // 0x140522403: add rcx, r10
    rcx = v7671;

    // 0x140522406: mov r10, rsi
    r10 = v7302;

    // 0x14052240c: sub rcx, r8
    rcx = t212;

    // 0x14052240f: imul rcx, r10
    rcx = v7708;

    // 0x140522413: add r8, rdx
    r8 = v7687;

    // 0x140522420: add rdx, r8
    rdx = t213;

    // 0x140522423: add rdx, rcx
    rdx = t214;

    // 0x140522437: imul rcx, rax
    rcx = t215;

    // 0x140522445: add rdx, rcx
    rdx = t216;

    // 0x140522461: imul rcx, rax
    rcx = t217;

    // 0x14052246f: add rdx, rcx
    rdx = t218;

    // 0x14052248b: imul rcx, rax
    rcx = t219;

    // 0x140522499: add rdx, rcx
    rdx = t220;

    // 0x14052249c: imul rdx, r14
    rdx = t221;

    // 0x1405224b1: imul rcx, rax
    rcx = t222;

    // 0x1405224bf: add rax, rcx
    rax = t223;

    // 0x1405224c2: imul rax, qword ptr [rbp - 0x148]
    rax = t224;

    // 0x1405224db: imul r8, r11
    r8 = t225;

    // 0x1405224e9: mov rax, r11
    rax = v7024;

    // 0x1405224ec: mul rcx
    rax = t226;
    rdx = t227;

    // 0x1405224ef: mov rcx, rax
    rcx = v7891;

    // 0x1405224f2: add rdx, r8
    rdx = t228;

    // 0x1405224ff: add rcx, rax
    rcx = t229;

    // 0x14052250c: adc r8, rdx
    r8 = t230;

    // 0x14052250f: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3889;

    // 0x14052251a: mov rax, rcx
    rax = v7908;

    // 0x140522520: mov r10, qword ptr [rbp - 0x158]
    r10 = v3876;

    // 0x14052252b: add rdx, r10
    rdx = v7941;

    // 0x14052252e: add rdx, r8
    rdx = v7928;

    // 0x140522549: mov r10, qword ptr [rbp - 0x160]
    r10 = v3902;

    // 0x140522550: imul rcx, r10
    rcx = t231;

    // 0x140522554: imul rdi, r10
    rdi = t232;

    // 0x140522562: imul rax, rdi
    rax = t233;

    // 0x140522566: add rax, rcx
    rax = t234;

    // 0x140522573: imul rcx, rdi
    rcx = t235;

    // 0x140522585: imul r8, r10
    r8 = t236;

    // 0x140522589: imul r10, rdx
    r10 = t237;

    // 0x14052258d: add r10, rbx
    r10 = v8023;

    // 0x140522590: add r8, rcx
    r8 = t238;

    // 0x140522593: add r10, rcx
    r10 = t239;

    // 0x140522596: imul r8, r12
    r8 = v8035;

    // 0x14052259a: add rax, r8
    rax = t240;

    // 0x14052259d: sub r10, r8
    r10 = t241;

    // 0x1405225a0: imul r10, rsi
    r10 = v8063;

    // 0x1405225a4: add r10, rax
    r10 = t242;

    // 0x1405225b8: imul rcx, r11
    rcx = t243;

    // 0x1405225c6: mov rax, r11
    rax = v7024;

    // 0x1405225c9: mul rdx
    rax = t244;
    rdx = t245;

    // 0x1405225cc: add rdx, rcx
    rdx = t246;

    // 0x1405225d9: add rax, rcx
    rax = t247;

    // 0x1405225e6: adc rcx, rdx
    rcx = t248;

    // 0x1405225e9: mov rdx, qword ptr [rbp - 0x170]
    rdx = v3928;

    // 0x1405225f4: mov rsi, qword ptr [rbp - 0x178]
    rsi = v3915;

    // 0x140522602: add rdx, rsi
    rdx = v8145;

    // 0x140522605: add rdx, rcx
    rdx = v8139;

    // 0x14052262b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v5364;

    // 0x14052262f: sub rdx, rax
    rdx = v8206;

    // 0x14052263f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4298;

    // 0x140522643: imul rcx, rsi
    rcx = v8218;

    // 0x140522647: add rcx, rax
    rcx = v8228;

    // 0x14052264a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5467;

    // 0x140522651: sub rdx, rcx
    rdx = t249;

    // 0x14052265e: add rax, rdx
    rax = t250;

    // 0x140522661: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3192;

    // 0x140522665: imul rax, rdi
    rax = t251;

    // 0x140522669: add rax, rcx
    rax = t252;

    // 0x14052266c: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v5882;

    // 0x140522673: sub rdx, rax
    rdx = t253;

    // 0x140522680: add rcx, rdx
    rcx = t254;

    // 0x140522683: mov r9, qword ptr [rbp - 0x28]
    r9 = v5991;

    // 0x140522687: imul rcx, r9
    rcx = t255;

    // 0x14052268b: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v6474;

    // 0x140522692: sub rdx, rax
    rdx = t256;

    // 0x140522695: add rax, rcx
    rax = t257;

    // 0x140522698: sub rdx, rcx
    rdx = t258;

    // 0x1405226a5: sub rcx, rax
    rcx = t259;

    // 0x1405226a8: imul rcx, r12
    rcx = v8328;

    // 0x1405226ac: sub rdx, rcx
    rdx = t260;

    // 0x1405226af: mov r10, rdx
    r10 = v8340;

    // 0x1405226bc: add rdx, r10
    rdx = t261;

    // 0x1405226bf: add rax, qword ptr [rbp - 0xa8]
    rax = t262;

    // 0x1405226c6: add rax, rcx
    rax = t263;

    // 0x1405226d3: add rcx, rax
    rcx = t264;

    // 0x1405226d6: mov r11, qword ptr [rbp - 0x18]
    r11 = v6461;

    // 0x1405226de: add rcx, rdx
    rcx = v8378;

    // 0x14052270e: add rcx, rdx
    rcx = v8423;

    // 0x140522711: imul rcx, rsi
    rcx = v8425;

    // 0x140522725: imul rsi, rdi
    rsi = t265;

    // 0x140522729: sub rdx, rsi
    rdx = t266;

    // 0x140522736: add rdi, rdx
    rdi = t267;

    // 0x140522739: imul rdi, r9
    rdi = t268;

    // 0x14052273d: sub rdx, rdi
    rdx = t269;

    // 0x14052274a: add r8, rdx
    r8 = t270;

    // 0x14052274d: imul r8, r12
    r8 = v8491;

    // 0x140522751: sub rdx, r8
    rdx = t271;

    // 0x14052275e: add r9, rdx
    r9 = t272;

    // 0x140522761: imul r9, qword ptr [rbp - 0x10]
    r9 = v8513;

    // 0x140522766: sub rdx, r9
    rdx = t273;

    // 0x140522773: add r10, rdx
    r10 = t274;

    // 0x14052277a: add rax, qword ptr [rbp - 0xb0]
    rax = v3811;

    // 0x140522784: add rax, rsi
    rax = t275;

    // 0x140522787: add rax, rdi
    rax = t276;

    // 0x14052278a: add rax, r8
    rax = t277;

    // 0x14052278d: add rax, r9
    rax = t278;

    // 0x140522790: add rax, r10
    rax = v8587;

    // 0x14052279d: add rcx, rax
    rcx = t279;

    // 0x1405227a0: add rcx, qword ptr [rbp - 0x20]
    rcx = t280;

    // 0x1405227a4: mov r12, r13
    r12 = v7074;

    // 0x1405227ae: pop rbp
    rbp = v2057;

    // 0x14047a9ed: mov rsp, r12
    rsp = v8621;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6851;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7313;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7385;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7620;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7738;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7773;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7804;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7835;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7866;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8075;

    // 0x14038d2f8: pop rax
    rax = v8681;

    // 0x14038d313: pop rax
    rax = v8949;

    // 0x14038d3d5: pop rbx
    rbx = v8699;

    // 0x14038d3d6: pop rax
    rax = v8996;

    // 0x1426c9aa3: mov rax, qword ptr [r12 + 0xb8]
    rax = v9058;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9374;

    // 0x14038efcd: mov rsp, r12
    rsp = v9341;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;
    zmm0 = t289;
    zmm0 = t290;

    // 0x14038f004: mov r12, rsp
    r12 = v9414;

    // 0x14187deab: mov rcx, qword ptr [r12 + 0x28]
    rcx = v8655;

    // 0x14187deb5: mov rsi, qword ptr [r12 + 0x48]
    rsi = v8661;

    // 0x14187deba: mov rdi, qword ptr [r12 + 0x80]
    rdi = v8669;

    // 0x14187ded2: mov r9, qword ptr [r12 + 0xf0]
    r9 = v8683;

    // 0x14187deda: mov r10, qword ptr [r12 + 0xf8]
    r10 = v8685;

    // 0x14187dee2: mov r11, qword ptr [r12 + 0x118]
    r11 = v8691;

    // 0x14187deea: mov rbx, qword ptr [r12 + 0x148]
    rbx = v9071;

    // 0x14187def2: mov r14, qword ptr [r12 + 0x150]
    r14 = v8701;

    // 0x14187defa: shl rcx, 0x12
    rcx = t291;

    // 0x14187defe: or rcx, qword ptr [r12]
    rcx = t292;

    // 0x14187df0c: xor r15, qword ptr [r12 + 0x168]
    r15 = t293;

    // 0x14187df67: mov rdi, rdx
    rdi = v10567;

    // 0x140485cc9: mov rsp, r12
    rsp = v10389;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v10586;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v10446;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v8661;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v10615;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v10628;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v10569;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v8683;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v8685;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v8691;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v10565;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v10446;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v10569;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10719;

    // 0x14014ff7b: mov rax, rcx
    rax = v10713;

    // 0x14014ff88: mov r10, rsi
    r10 = v10847;

    // 0x14014ff8b: imul r10, r8
    r10 = t294;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10855;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t295;

    // 0x14014ff96: mov rcx, r10
    rcx = v10855;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t296;

    // 0x14014ff9d: shr rbx, cl
    rbx = t297;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10769;

    // 0x14014ffa3: xor rbx, r10
    rbx = t298;

    // 0x14014ffa6: imul rbx, r8
    rbx = t299;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t300;

    // 0x14014ffb1: or rax, r9
    rax = v10743;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t301;

    // 0x14014ffc9: neg rcx
    rcx = t302;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t303;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t304;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t305;

    // 0x14014fff8: imul rdx, rbx
    rdx = t306;

    // 0x140150003: sub r9, rdx
    r9 = t307;

    // 0x140150006: mov rdx, rax
    rdx = v10911;

    // 0x140150009: call r9
    rsp = 0x7fff001fef08;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t308;
    *(uint8_t*)0x7fff001fee4e = t309;
    *(uint8_t*)0x7fff001fee4d = t310;
    *(uint8_t*)0x7fff001fee4c = t311;
    *(uint8_t*)0x7fff001fee4b = t312;
    *(uint8_t*)0x7fff001fee4a = t313;
    *(uint8_t*)0x7fff001fee49 = t314;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t315;
    *(uint8_t*)0x7fff001fee76 = t316;
    *(uint8_t*)0x7fff001fee75 = t317;
    *(uint8_t*)0x7fff001fee74 = t318;
    *(uint8_t*)0x7fff001fee73 = t319;
    *(uint8_t*)0x7fff001fee72 = t320;
    *(uint8_t*)0x7fff001fee71 = t321;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t322;
    *(uint8_t*)0x7fff001fee96 = t323;
    *(uint8_t*)0x7fff001fee95 = t324;
    *(uint8_t*)0x7fff001fee94 = t325;
    *(uint8_t*)0x7fff001fee93 = t326;
    *(uint8_t*)0x7fff001fee92 = t327;
    *(uint8_t*)0x7fff001fee91 = t328;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t329;
    *(uint8_t*)0x7fff001feece = t330;
    *(uint8_t*)0x7fff001feecd = t331;
    *(uint8_t*)0x7fff001feecc = t332;
    *(uint8_t*)0x7fff001feecb = t333;
    *(uint8_t*)0x7fff001feeca = t334;
    *(uint8_t*)0x7fff001feec9 = t335;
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
    *(uint8_t*)0x7fff001fee27 = t336;
    *(uint8_t*)0x7fff001fee26 = t337;
    *(uint8_t*)0x7fff001fee25 = t338;
    *(uint8_t*)0x7fff001fee24 = t339;
    *(uint8_t*)0x7fff001fee23 = t340;
    *(uint8_t*)0x7fff001fee22 = t341;
    *(uint8_t*)0x7fff001fee21 = t342;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t343;
    *(uint8_t*)0x7fff001fef2e = t344;
    *(uint8_t*)0x7fff001fef2d = t345;
    *(uint8_t*)0x7fff001fef2c = t346;
    *(uint8_t*)0x7fff001fef2b = t347;
    *(uint8_t*)0x7fff001fef2a = t348;
    *(uint8_t*)0x7fff001fef29 = t349;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t350;
    *(uint8_t*)0x7fff001fef3e = t351;
    *(uint8_t*)0x7fff001fef3d = t352;
    *(uint8_t*)0x7fff001fef3c = t353;
    *(uint8_t*)0x7fff001fef3b = t354;
    *(uint8_t*)0x7fff001fef3a = t355;
    *(uint8_t*)0x7fff001fef39 = t356;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t357;
    *(uint8_t*)0x7fff001fef46 = t358;
    *(uint8_t*)0x7fff001fef45 = t359;
    *(uint8_t*)0x7fff001fef44 = t360;
    *(uint8_t*)0x7fff001fef43 = t361;
    *(uint8_t*)0x7fff001fef42 = t362;
    *(uint8_t*)0x7fff001fef41 = t363;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t364;
    *(uint8_t*)0x7fff001fef66 = t365;
    *(uint8_t*)0x7fff001fef65 = t366;
    *(uint8_t*)0x7fff001fef64 = t367;
    *(uint8_t*)0x7fff001fef63 = t368;
    *(uint8_t*)0x7fff001fef62 = t369;
    *(uint8_t*)0x7fff001fef61 = t370;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t371;
    *(uint8_t*)0x7fff001fef96 = t372;
    *(uint8_t*)0x7fff001fef95 = t373;
    *(uint8_t*)0x7fff001fef94 = t374;
    *(uint8_t*)0x7fff001fef93 = t375;
    *(uint8_t*)0x7fff001fef92 = t376;
    *(uint8_t*)0x7fff001fef91 = t377;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t378;
    *(uint8_t*)0x7fff001fef9e = t379;
    *(uint8_t*)0x7fff001fef9d = t380;
    *(uint8_t*)0x7fff001fef9c = t381;
    *(uint8_t*)0x7fff001fef9b = t382;
    *(uint8_t*)0x7fff001fef9a = t383;
    *(uint8_t*)0x7fff001fef99 = t384;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t385;
    *(uint8_t*)0x7fff001fefb6 = t386;
    *(uint8_t*)0x7fff001fefb5 = t387;
    *(uint8_t*)0x7fff001fefb4 = t388;
    *(uint8_t*)0x7fff001fefb3 = t389;
    *(uint8_t*)0x7fff001fefb2 = t390;
    *(uint8_t*)0x7fff001fefb1 = t391;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140477e71: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141383a38: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141383a49: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1405213dd: push rbp
    *(uint8_t*)0x7fff001fee37 = t364;
    *(uint8_t*)0x7fff001fee36 = t365;
    *(uint8_t*)0x7fff001fee35 = t366;
    *(uint8_t*)0x7fff001fee34 = t367;
    *(uint8_t*)0x7fff001fee33 = t368;
    *(uint8_t*)0x7fff001fee32 = t369;
    *(uint8_t*)0x7fff001fee31 = t370;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14052140b: cmp rax, 0x20
    *(bytes<0>*)<sym> = t392;

    // 0x14052140f: adc edx, 0
    *(bytes<0>*)<sym> = t393;

    // 0x14052148e: cmp rbx, rax
    *(bytes<0>*)<sym> = t394;

    // 0x140521494: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t395;
    *(uint8_t*)0x7fff001fee2e = t395;

    // 0x1405214a1: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t396;
    *(uint8_t*)0x7fff001fed7e = t397;
    *(uint8_t*)0x7fff001fed7d = t398;
    *(uint8_t*)0x7fff001fed7c = t399;
    *(uint8_t*)0x7fff001fed7b = t400;
    *(uint8_t*)0x7fff001fed7a = t401;
    *(uint8_t*)0x7fff001fed79 = t402;
    *(uint64_t*)0x7fff001fed78 = v2798;

    // 0x1405214cd: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t403;
    *(uint8_t*)0x7fff001fee1e = t404;
    *(uint8_t*)0x7fff001fee1d = t405;
    *(uint8_t*)0x7fff001fee1c = t406;
    *(uint8_t*)0x7fff001fee1b = t407;
    *(uint8_t*)0x7fff001fee1a = t408;
    *(uint8_t*)0x7fff001fee19 = t409;
    *(uint64_t*)0x7fff001fee18 = v2948;

    // 0x1405214dd: cmp r10, rax
    *(bytes<0>*)<sym> = t410;

    // 0x1405214e6: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3083;

    // 0x140521512: mov ecx, r11d
    *(bytes<0>*)<sym> = t411;

    // 0x14052152b: cmp r10, rax
    *(bytes<0>*)<sym> = t412;

    // 0x140521536: mov dword ptr [rbp - 0x7c], eax
    *(uint8_t*)0x7fff001fedb4 = t413;
    *(uint32_t*)0x7fff001fedb4 = t414;

    // 0x140521539: movzx ecx, cl
    *(bytes<0>*)<sym> = t415;
    *(bytes<0>*)<sym> = t416;

    // 0x14052153c: and ecx, eax
    *(bytes<0>*)<sym> = t417;

    // 0x14052153e: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t418;
    *(uint8_t*)0x7fff001fedd6 = t419;
    *(uint8_t*)0x7fff001fedd5 = t420;
    *(uint8_t*)0x7fff001fedd4 = t421;
    *(uint8_t*)0x7fff001fedd3 = t422;
    *(uint8_t*)0x7fff001fedd2 = t423;
    *(uint8_t*)0x7fff001fedd1 = t424;
    *(uint64_t*)0x7fff001fedd0 = v3192;

    // 0x140521554: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3224;

    // 0x140521564: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2043e4228e80e03a;

    // 0x140521583: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3273;

    // 0x14052158d: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3286;

    // 0x1405215a9: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3323;

    // 0x14052161d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140521623: mov dword ptr [rbp - 0x74], eax
    *(uint32_t*)0x7fff001fedbc = 0x1;

    // 0x140521633: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3342;

    // 0x140521656: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3427;

    // 0x14052166a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140521674: mov dword ptr [rbp - 0x78], r11d
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x1405216b6: cmp r15, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x1405216c1: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x1;

    // 0x1405216c9: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3673;

    // 0x1405216d4: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1405216e7: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3254;

    // 0x1405216f3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x8f;
    *(uint8_t*)0x7fff001fed8e = 0xbd;
    *(uint8_t*)0x7fff001fed8d = 0xe5;
    *(uint8_t*)0x7fff001fed8c = 0xf2;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x31;
    *(uint8_t*)0x7fff001fed89 = 0x71;
    *(uint64_t*)0x7fff001fed88 = v3733;

    // 0x1405216ff: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t425;
    *(uint8_t*)0x7fff001fed3e = t426;
    *(uint8_t*)0x7fff001fed3d = t427;
    *(uint8_t*)0x7fff001fed3c = t428;
    *(uint8_t*)0x7fff001fed3b = t429;
    *(uint8_t*)0x7fff001fed3a = t430;
    *(uint8_t*)0x7fff001fed39 = t431;
    *(uint64_t*)0x7fff001fed38 = v3746;

    // 0x14052170b: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3759;

    // 0x140521717: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3772;

    // 0x140521723: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t432;
    *(uint8_t*)0x7fff001fed16 = t433;
    *(uint8_t*)0x7fff001fed15 = t434;
    *(uint8_t*)0x7fff001fed14 = t435;
    *(uint8_t*)0x7fff001fed13 = t436;
    *(uint8_t*)0x7fff001fed12 = t437;
    *(uint8_t*)0x7fff001fed11 = t438;
    *(uint64_t*)0x7fff001fed10 = v3785;

    // 0x14052172f: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t439;
    *(uint8_t*)0x7fff001fed06 = t440;
    *(uint8_t*)0x7fff001fed05 = t441;
    *(uint8_t*)0x7fff001fed04 = t442;
    *(uint8_t*)0x7fff001fed03 = t443;
    *(uint8_t*)0x7fff001fed02 = t444;
    *(uint8_t*)0x7fff001fed01 = t445;
    *(uint64_t*)0x7fff001fed00 = v3798;

    // 0x14052173e: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3811;

    // 0x14052174d: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3824;

    // 0x14052175c: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3837;

    // 0x14052176b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t446;
    *(uint8_t*)0x7fff001feda6 = t447;
    *(uint8_t*)0x7fff001feda5 = t448;
    *(uint8_t*)0x7fff001feda4 = t449;
    *(uint8_t*)0x7fff001feda3 = t450;
    *(uint8_t*)0x7fff001feda2 = t451;
    *(uint8_t*)0x7fff001feda1 = t452;
    *(uint64_t*)0x7fff001feda0 = v3850;

    // 0x14052177a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t453;
    *(uint8_t*)0x7fff001fecee = t454;
    *(uint8_t*)0x7fff001feced = t455;
    *(uint8_t*)0x7fff001fecec = t456;
    *(uint8_t*)0x7fff001feceb = t457;
    *(uint8_t*)0x7fff001fecea = t458;
    *(uint8_t*)0x7fff001fece9 = t459;
    *(uint64_t*)0x7fff001fece8 = v3863;

    // 0x140521789: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3876;

    // 0x140521798: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3889;

    // 0x1405217a7: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t460;
    *(uint8_t*)0x7fff001fecd6 = t461;
    *(uint8_t*)0x7fff001fecd5 = t462;
    *(uint8_t*)0x7fff001fecd4 = t463;
    *(uint8_t*)0x7fff001fecd3 = t464;
    *(uint8_t*)0x7fff001fecd2 = t465;
    *(uint8_t*)0x7fff001fecd1 = t466;
    *(uint64_t*)0x7fff001fecd0 = v3902;

    // 0x1405217b6: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3915;

    // 0x1405217c5: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3928;

    // 0x1405217f1: cmp r9, rcx
    *(bytes<0>*)<sym> = v3956;

    // 0x140521863: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3965;

    // 0x1405218f6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140521905: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v4298;

    // 0x140521911: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t467;
    *(uint8_t*)0x7fff001fedee = t468;
    *(uint8_t*)0x7fff001feded = t469;
    *(uint8_t*)0x7fff001fedec = t470;
    *(uint8_t*)0x7fff001fedeb = t471;
    *(uint8_t*)0x7fff001fedea = t472;
    *(uint8_t*)0x7fff001fede9 = t473;
    *(uint64_t*)0x7fff001fede8 = v4316;

    // 0x1405219c4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4528;

    // 0x1405219db: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4370;

    // 0x140521a16: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4628;

    // 0x140521a5f: cmp r13, rax
    *(bytes<0>*)<sym> = 0x3e77983440d82334;

    // 0x140521a65: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4730;

    // 0x140521a77: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4747;

    // 0x140521af8: movups xmmword ptr [rax + rdx], xmm0
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint128_t*)0x7fff001fec90 = 0x0;

    // 0x140521b5f: mov qword ptr [rax + r15], rdx
    *(uint8_t*)0x7fff001fec97 = 0x62;
    *(uint8_t*)0x7fff001fec96 = 0xaf;
    *(uint8_t*)0x7fff001fec95 = 0xe8;
    *(uint8_t*)0x7fff001fec94 = 0x89;
    *(uint8_t*)0x7fff001fec93 = 0x4;
    *(uint8_t*)0x7fff001fec92 = 0x37;
    *(uint8_t*)0x7fff001fec91 = 0x7e;
    *(uint64_t*)0x7fff001fec90 = v5039;

    // 0x140521c23: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0xe;
    *(uint8_t*)0x7fff001ff009 = 0x4;
    *(uint64_t*)0x7fff001ff008 = v5221;

    // 0x140521c31: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x24;
    *(uint8_t*)0x7fff001fed2e = 0x90;
    *(uint8_t*)0x7fff001fed2d = 0x4;
    *(uint8_t*)0x7fff001fed2c = 0x6f;
    *(uint8_t*)0x7fff001fed2b = 0xa4;
    *(uint8_t*)0x7fff001fed2a = 0x2b;
    *(uint8_t*)0x7fff001fed29 = 0xab;
    *(uint64_t*)0x7fff001fed28 = v5293;

    // 0x140521c6e: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5364;

    // 0x140521ccb: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t474;
    *(uint8_t*)0x7fff001fed36 = t475;
    *(uint8_t*)0x7fff001fed35 = t476;
    *(uint8_t*)0x7fff001fed34 = t477;
    *(uint8_t*)0x7fff001fed33 = t478;
    *(uint8_t*)0x7fff001fed32 = t479;
    *(uint8_t*)0x7fff001fed31 = t480;
    *(uint64_t*)0x7fff001fed30 = v5467;

    // 0x140521d5e: cmp r10, rax
    *(bytes<0>*)<sym> = t481;

    // 0x140521d65: mov byte ptr [rbp - 1], r10b
    *(uint8_t*)0x7fff001fee2f = t482;
    *(uint8_t*)0x7fff001fee2f = t482;

    // 0x140521da4: cmp r8, rax
    *(bytes<0>*)<sym> = t483;

    // 0x140521daa: mov ebx, ecx
    *(bytes<0>*)<sym> = t484;

    // 0x140521dac: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc4 = t485;
    *(uint32_t*)0x7fff001fedc4 = t484;

    // 0x140521def: cmp r8, rax
    *(bytes<0>*)<sym> = t486;

    // 0x140521df5: mov ebx, ecx
    *(bytes<0>*)<sym> = t487;

    // 0x140521df7: mov dword ptr [rbp - 0x68], ecx
    *(uint32_t*)0x7fff001fedc8 = t487;

    // 0x140521e29: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t488;
    *(uint8_t*)0x7fff001fed46 = t489;
    *(uint8_t*)0x7fff001fed45 = t490;
    *(uint8_t*)0x7fff001fed44 = t491;
    *(uint8_t*)0x7fff001fed43 = t492;
    *(uint8_t*)0x7fff001fed42 = t493;
    *(uint8_t*)0x7fff001fed41 = t494;
    *(uint64_t*)0x7fff001fed40 = v5882;

    // 0x140521e77: movzx eax, dil
    *(bytes<0>*)<sym> = t495;
    *(bytes<0>*)<sym> = t496;

    // 0x140521e7b: and eax, ebx
    *(bytes<0>*)<sym> = t497;

    // 0x140521e7d: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t498;
    *(uint8_t*)0x7fff001fee0e = t499;
    *(uint8_t*)0x7fff001fee0d = t500;
    *(uint8_t*)0x7fff001fee0c = t501;
    *(uint8_t*)0x7fff001fee0b = t502;
    *(uint8_t*)0x7fff001fee0a = t503;
    *(uint8_t*)0x7fff001fee09 = t504;
    *(uint64_t*)0x7fff001fee08 = v5991;

    // 0x140521e8b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v6015;

    // 0x140521f20: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6189;

    // 0x140521f37: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7402696940625422;

    // 0x140521f40: mov dword ptr [rbp - 0x64], eax
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x140521f82: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9884e7072cbf1974;

    // 0x140521fc5: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x318edaa69992f3ed;

    // 0x140522004: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0xde;
    *(uint8_t*)0x7fff001fed6e = 0x6d;
    *(uint8_t*)0x7fff001fed6d = 0x42;
    *(uint8_t*)0x7fff001fed6c = 0x8f;
    *(uint8_t*)0x7fff001fed6b = 0x70;
    *(uint8_t*)0x7fff001fed6a = 0x45;
    *(uint8_t*)0x7fff001fed69 = 0xc3;
    *(uint64_t*)0x7fff001fed68 = v6474;

    // 0x140522048: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v6461;

    // 0x14052204f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t505;
    *(uint8_t*)0x7fff001fee16 = t506;
    *(uint8_t*)0x7fff001fee15 = t507;
    *(uint8_t*)0x7fff001fee14 = t508;
    *(uint8_t*)0x7fff001fee13 = t509;
    *(uint8_t*)0x7fff001fee12 = t510;
    *(uint8_t*)0x7fff001fee11 = t511;
    *(uint64_t*)0x7fff001fee10 = v6587;

    // 0x1405220a3: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t512;
    *(uint8_t*)0x7fff001fedee = t513;
    *(uint8_t*)0x7fff001feded = t514;
    *(uint8_t*)0x7fff001fedec = t515;
    *(uint8_t*)0x7fff001fedeb = t516;
    *(uint8_t*)0x7fff001fedea = t517;
    *(uint8_t*)0x7fff001fede9 = t518;
    *(uint64_t*)0x7fff001fede8 = v6668;

    // 0x1405220d1: mov r8d, r14d
    *(bytes<0>*)<sym> = t519;

    // 0x1405220d4: and r8d, ebx
    *(bytes<0>*)<sym> = t520;

    // 0x140522119: mov eax, dword ptr [rbp - 0x68]
    *(bytes<0>*)<sym> = t487;

    // 0x14052211f: movzx eax, al
    *(bytes<0>*)<sym> = t521;
    *(bytes<0>*)<sym> = t522;

    // 0x140522122: mov ebx, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t484;

    // 0x140522125: and ebx, eax
    *(bytes<0>*)<sym> = t523;

    // 0x140522127: mov eax, dword ptr [rbp - 0x7c]
    *(bytes<0>*)<sym> = t414;

    // 0x14052212d: movzx eax, al
    *(bytes<0>*)<sym> = t524;
    *(bytes<0>*)<sym> = t525;

    // 0x140522137: and edx, eax
    *(bytes<0>*)<sym> = t526;

    // 0x14052215d: or eax, r12d
    *(bytes<0>*)<sym> = t527;

    // 0x140522160: or eax, ebx
    *(bytes<0>*)<sym> = t528;

    // 0x140522162: or eax, esi
    *(bytes<0>*)<sym> = t529;

    // 0x1405221d5: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t530;
    *(uint8_t*)0x7fff001fee46 = t531;
    *(uint8_t*)0x7fff001fee45 = t532;
    *(uint8_t*)0x7fff001fee44 = t533;
    *(uint8_t*)0x7fff001fee43 = t534;
    *(uint8_t*)0x7fff001fee42 = t535;
    *(uint8_t*)0x7fff001fee41 = t536;
    *(uint64_t*)0x7fff001fee40 = v7076;

    // 0x1405221d9: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t537;
    *(uint8_t*)0x7fff001fee4e = t538;
    *(uint8_t*)0x7fff001fee4d = t539;
    *(uint8_t*)0x7fff001fee4c = t540;
    *(uint8_t*)0x7fff001fee4b = t541;
    *(uint8_t*)0x7fff001fee4a = t542;
    *(uint8_t*)0x7fff001fee49 = t543;
    *(uint64_t*)0x7fff001fee48 = v6851;

    // 0x1405221fc: mov qword ptr [r13 + 0x18], rdx
    *(uint64_t*)0x7fff001fee58 = v7125;

    // 0x140522200: mov qword ptr [r13 + 0x10], rax
    *(uint64_t*)0x7fff001fee50 = v7112;

    // 0x14052229d: mov qword ptr [r13 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t544;
    *(uint8_t*)0x7fff001fee76 = t545;
    *(uint8_t*)0x7fff001fee75 = t546;
    *(uint8_t*)0x7fff001fee74 = t547;
    *(uint8_t*)0x7fff001fee73 = t548;
    *(uint8_t*)0x7fff001fee72 = t549;
    *(uint8_t*)0x7fff001fee71 = t550;
    *(uint64_t*)0x7fff001fee70 = v7313;

    // 0x1405222d6: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t551;
    *(uint8_t*)0x7fff001fee96 = t552;
    *(uint8_t*)0x7fff001fee95 = t553;
    *(uint8_t*)0x7fff001fee94 = t554;
    *(uint8_t*)0x7fff001fee93 = t555;
    *(uint8_t*)0x7fff001fee92 = t556;
    *(uint8_t*)0x7fff001fee91 = t557;
    *(uint64_t*)0x7fff001fee90 = v7385;

    // 0x14052237c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xfffffff4733bae1b;

    // 0x1405223b3: mov qword ptr [r13 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t558;
    *(uint8_t*)0x7fff001feece = t559;
    *(uint8_t*)0x7fff001feecd = t560;
    *(uint8_t*)0x7fff001feecc = t561;
    *(uint8_t*)0x7fff001feecb = t562;
    *(uint8_t*)0x7fff001feeca = t563;
    *(uint8_t*)0x7fff001feec9 = t564;
    *(uint64_t*)0x7fff001feec8 = v7620;

    // 0x140522426: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t565;
    *(uint8_t*)0x7fff001fef36 = t566;
    *(uint8_t*)0x7fff001fef35 = t567;
    *(uint8_t*)0x7fff001fef34 = t568;
    *(uint8_t*)0x7fff001fef33 = t569;
    *(uint8_t*)0x7fff001fef32 = t570;
    *(uint8_t*)0x7fff001fef31 = t571;
    *(uint64_t*)0x7fff001fef30 = v7738;

    // 0x140522450: mov qword ptr [r13 + 0x108], rdx
    *(uint64_t*)0x7fff001fef48 = v7773;

    // 0x14052247a: mov qword ptr [r13 + 0x128], rdx
    *(uint64_t*)0x7fff001fef68 = v7804;

    // 0x1405224a0: mov qword ptr [r13 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t572;
    *(uint8_t*)0x7fff001fef96 = t573;
    *(uint8_t*)0x7fff001fef95 = t574;
    *(uint8_t*)0x7fff001fef94 = t575;
    *(uint8_t*)0x7fff001fef93 = t576;
    *(uint8_t*)0x7fff001fef92 = t577;
    *(uint8_t*)0x7fff001fef91 = t578;
    *(uint64_t*)0x7fff001fef90 = v7835;

    // 0x1405224ca: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t579;
    *(uint8_t*)0x7fff001fef9e = t580;
    *(uint8_t*)0x7fff001fef9d = t581;
    *(uint8_t*)0x7fff001fef9c = t582;
    *(uint8_t*)0x7fff001fef9b = t583;
    *(uint8_t*)0x7fff001fef9a = t584;
    *(uint8_t*)0x7fff001fef99 = t585;
    *(uint64_t*)0x7fff001fef98 = v7866;

    // 0x140522531: mov qword ptr [r13 + 0x168], rdx
    *(uint64_t*)0x7fff001fefa8 = v7953;

    // 0x140522538: mov qword ptr [r13 + 0x160], rax
    *(uint64_t*)0x7fff001fefa0 = v7934;

    // 0x1405225a7: mov qword ptr [r13 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t586;
    *(uint8_t*)0x7fff001fefb6 = t587;
    *(uint8_t*)0x7fff001fefb5 = t588;
    *(uint8_t*)0x7fff001fefb4 = t589;
    *(uint8_t*)0x7fff001fefb3 = t590;
    *(uint8_t*)0x7fff001fefb2 = t591;
    *(uint8_t*)0x7fff001fefb1 = t592;
    *(uint64_t*)0x7fff001fefb0 = v8075;

    // 0x140522608: mov qword ptr [r13 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8162;

    // 0x14052260f: mov qword ptr [r13 + 0x178], rax
    *(uint64_t*)0x7fff001fefb8 = v8149;

    // 0x1405226e1: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t593;
    *(uint8_t*)0x7fff001fefde = t594;
    *(uint8_t*)0x7fff001fefdd = t595;
    *(uint8_t*)0x7fff001fefdc = t596;
    *(uint8_t*)0x7fff001fefdb = t597;
    *(uint8_t*)0x7fff001fefda = t598;
    *(uint8_t*)0x7fff001fefd9 = t599;
    *(uint64_t*)0x7fff001fefd8 = v8392;

    // 0x14047a9fd: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xaa;
    *(uint64_t*)0x7fff001feff8 = 0x14047aa01;

    // 0x14047a903: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x14047a908;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t600;
    *(uint8_t*)0x7fff001fee3e = t601;
    *(uint8_t*)0x7fff001fee3d = t602;
    *(uint8_t*)0x7fff001fee3c = t603;
    *(uint8_t*)0x7fff001fee3b = t604;
    *(uint8_t*)0x7fff001fee3a = t605;
    *(uint8_t*)0x7fff001fee39 = t606;
    *(uint64_t*)0x7fff001fee38 = v8649;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t607;
    *(uint8_t*)0x7fff001fee66 = t608;
    *(uint8_t*)0x7fff001fee65 = t609;
    *(uint8_t*)0x7fff001fee64 = t610;
    *(uint8_t*)0x7fff001fee63 = t611;
    *(uint8_t*)0x7fff001fee62 = t612;
    *(uint8_t*)0x7fff001fee61 = t613;
    *(uint64_t*)0x7fff001fee60 = v8655;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v8659;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t614;
    *(uint8_t*)0x7fff001fee86 = t615;
    *(uint8_t*)0x7fff001fee85 = t616;
    *(uint8_t*)0x7fff001fee84 = t617;
    *(uint8_t*)0x7fff001fee83 = t618;
    *(uint8_t*)0x7fff001fee82 = t619;
    *(uint8_t*)0x7fff001fee81 = t620;
    *(uint64_t*)0x7fff001fee80 = v8661;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t621;
    *(uint8_t*)0x7fff001feebe = t622;
    *(uint8_t*)0x7fff001feebd = t623;
    *(uint8_t*)0x7fff001feebc = t624;
    *(uint8_t*)0x7fff001feebb = t625;
    *(uint8_t*)0x7fff001feeba = t626;
    *(uint8_t*)0x7fff001feeb9 = t627;
    *(uint64_t*)0x7fff001feeb8 = v8669;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t628;
    *(uint8_t*)0x7fff001fee2e = t629;
    *(uint8_t*)0x7fff001fee2d = t630;
    *(uint8_t*)0x7fff001fee2c = t631;
    *(uint8_t*)0x7fff001fee2b = t632;
    *(uint8_t*)0x7fff001fee2a = t633;
    *(uint8_t*)0x7fff001fee29 = t634;
    *(uint64_t*)0x7fff001fee28 = v8681;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v8935;

    // 0x14038d2f9: movups xmmword ptr [rsp + 0x98], xmm15
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t635;
    *(uint8_t*)0x7fff001fee2e = t636;
    *(uint8_t*)0x7fff001fee2d = t637;
    *(uint8_t*)0x7fff001fee2c = t638;
    *(uint8_t*)0x7fff001fee2b = t639;
    *(uint8_t*)0x7fff001fee2a = t640;
    *(uint8_t*)0x7fff001fee29 = t641;
    *(uint64_t*)0x7fff001fee28 = v8949;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v8983;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t642;
    *(uint8_t*)0x7fff001fee26 = t643;
    *(uint8_t*)0x7fff001fee25 = t644;
    *(uint8_t*)0x7fff001fee24 = t645;
    *(uint8_t*)0x7fff001fee23 = t646;
    *(uint8_t*)0x7fff001fee22 = t647;
    *(uint8_t*)0x7fff001fee21 = t648;
    *(uint64_t*)0x7fff001fee20 = v8996;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t649;
    *(uint8_t*)0x7fff001fee1e = t650;
    *(uint8_t*)0x7fff001fee1d = t651;
    *(uint8_t*)0x7fff001fee1c = t652;
    *(uint8_t*)0x7fff001fee1b = t653;
    *(uint8_t*)0x7fff001fee1a = t654;
    *(uint8_t*)0x7fff001fee19 = t655;
    *(uint64_t*)0x7fff001fee18 = v8699;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v9058;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t656;
    *(uint8_t*)0x7fff001fef1e = t657;
    *(uint8_t*)0x7fff001fef1d = t658;
    *(uint8_t*)0x7fff001fef1c = t659;
    *(uint8_t*)0x7fff001fef1b = t660;
    *(uint8_t*)0x7fff001fef1a = t661;
    *(uint8_t*)0x7fff001fef19 = t662;
    *(uint64_t*)0x7fff001fef18 = v8679;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t663;
    *(uint8_t*)0x7fff001fef26 = t664;
    *(uint8_t*)0x7fff001fef25 = t665;
    *(uint8_t*)0x7fff001fef24 = t666;
    *(uint8_t*)0x7fff001fef23 = t667;
    *(uint8_t*)0x7fff001fef22 = t668;
    *(uint8_t*)0x7fff001fef21 = t669;
    *(uint64_t*)0x7fff001fef20 = v9074;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t670;
    *(uint8_t*)0x7fff001fef2e = t671;
    *(uint8_t*)0x7fff001fef2d = t672;
    *(uint8_t*)0x7fff001fef2c = t673;
    *(uint8_t*)0x7fff001fef2b = t674;
    *(uint8_t*)0x7fff001fef2a = t675;
    *(uint8_t*)0x7fff001fef29 = t676;
    *(uint64_t*)0x7fff001fef28 = v8683;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t677;
    *(uint8_t*)0x7fff001fef36 = t678;
    *(uint8_t*)0x7fff001fef35 = t679;
    *(uint8_t*)0x7fff001fef34 = t680;
    *(uint8_t*)0x7fff001fef33 = t681;
    *(uint8_t*)0x7fff001fef32 = t682;
    *(uint8_t*)0x7fff001fef31 = t683;
    *(uint64_t*)0x7fff001fef30 = v8685;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v8687;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t684;
    *(uint8_t*)0x7fff001fef56 = t685;
    *(uint8_t*)0x7fff001fef55 = t686;
    *(uint8_t*)0x7fff001fef54 = t687;
    *(uint8_t*)0x7fff001fef53 = t688;
    *(uint8_t*)0x7fff001fef52 = t689;
    *(uint8_t*)0x7fff001fef51 = t690;
    *(uint64_t*)0x7fff001fef50 = v8691;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint64_t*)0x7fff001fef58 = v8693;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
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
    *(uint8_t*)0x7fff001fef87 = t691;
    *(uint8_t*)0x7fff001fef86 = t692;
    *(uint8_t*)0x7fff001fef85 = t693;
    *(uint8_t*)0x7fff001fef84 = t694;
    *(uint8_t*)0x7fff001fef83 = t695;
    *(uint8_t*)0x7fff001fef82 = t696;
    *(uint8_t*)0x7fff001fef81 = t697;
    *(uint64_t*)0x7fff001fef80 = v9071;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t698;
    *(uint8_t*)0x7fff001fef8e = t699;
    *(uint8_t*)0x7fff001fef8d = t700;
    *(uint8_t*)0x7fff001fef8c = t701;
    *(uint8_t*)0x7fff001fef8b = t702;
    *(uint8_t*)0x7fff001fef8a = t703;
    *(uint8_t*)0x7fff001fef89 = t704;
    *(uint64_t*)0x7fff001fef88 = v8701;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t705;
    *(uint8_t*)0x7fff001fefa6 = t706;
    *(uint8_t*)0x7fff001fefa5 = t707;
    *(uint8_t*)0x7fff001fefa4 = t708;
    *(uint8_t*)0x7fff001fefa3 = t709;
    *(uint8_t*)0x7fff001fefa2 = t710;
    *(uint8_t*)0x7fff001fefa1 = t711;
    *(uint64_t*)0x7fff001fefa0 = v8705;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1426c9abe: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v9374;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v9396;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t712;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = v8762;
    *(uint8_t*)0x7fff001fedae = v8763;
    *(uint8_t*)0x7fff001fedad = v8764;
    *(uint8_t*)0x7fff001fedac = v8765;
    *(uint8_t*)0x7fff001fedab = v8766;
    *(uint8_t*)0x7fff001fedaa = v8767;
    *(uint8_t*)0x7fff001feda9 = v8768;
    *(uint8_t*)0x7fff001feda7 = v8743;
    *(uint8_t*)0x7fff001feda6 = v8744;
    *(uint8_t*)0x7fff001feda5 = v8745;
    *(uint8_t*)0x7fff001feda4 = v8746;
    *(uint8_t*)0x7fff001feda3 = v8747;
    *(uint8_t*)0x7fff001feda2 = v8748;
    *(uint8_t*)0x7fff001feda1 = v8749;
    *(uint128_t*)0x7fff001feda0 = v9429;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint8_t*)0x7fff001fedb8 = 0x0;
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint128_t*)0x7fff001fedb0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t713;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = v8792;
    *(uint8_t*)0x7fff001fedce = v8793;
    *(uint8_t*)0x7fff001fedcd = v8794;
    *(uint8_t*)0x7fff001fedcc = v8795;
    *(uint8_t*)0x7fff001fedcb = v8796;
    *(uint8_t*)0x7fff001fedca = v8797;
    *(uint8_t*)0x7fff001fedc9 = v8798;
    *(uint8_t*)0x7fff001fedc7 = v8773;
    *(uint8_t*)0x7fff001fedc6 = v8774;
    *(uint8_t*)0x7fff001fedc5 = v8775;
    *(uint8_t*)0x7fff001fedc4 = v8776;
    *(uint8_t*)0x7fff001fedc3 = v8777;
    *(uint8_t*)0x7fff001fedc2 = v8778;
    *(uint8_t*)0x7fff001fedc1 = v8779;
    *(uint128_t*)0x7fff001fedc0 = v9506;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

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
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t714;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = v8833;
    *(uint8_t*)0x7fff001fedee = v8834;
    *(uint8_t*)0x7fff001feded = v8835;
    *(uint8_t*)0x7fff001fedec = v8836;
    *(uint8_t*)0x7fff001fedeb = v8837;
    *(uint8_t*)0x7fff001fedea = v8838;
    *(uint8_t*)0x7fff001fede9 = v8839;
    *(uint8_t*)0x7fff001fede7 = v8822;
    *(uint8_t*)0x7fff001fede6 = v8823;
    *(uint8_t*)0x7fff001fede5 = v8824;
    *(uint8_t*)0x7fff001fede4 = v8825;
    *(uint8_t*)0x7fff001fede3 = v8826;
    *(uint8_t*)0x7fff001fede2 = v8827;
    *(uint8_t*)0x7fff001fede1 = v8828;
    *(uint128_t*)0x7fff001fede0 = v9583;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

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
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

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
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t715;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = v8939;
    *(uint8_t*)0x7fff001fee2e = v8940;
    *(uint8_t*)0x7fff001fee2d = v8941;
    *(uint8_t*)0x7fff001fee2c = v8942;
    *(uint8_t*)0x7fff001fee2b = v8943;
    *(uint8_t*)0x7fff001fee2a = v8944;
    *(uint8_t*)0x7fff001fee29 = v8945;
    *(uint8_t*)0x7fff001fee27 = v8901;
    *(uint8_t*)0x7fff001fee26 = v8902;
    *(uint8_t*)0x7fff001fee25 = v8903;
    *(uint8_t*)0x7fff001fee24 = v8904;
    *(uint8_t*)0x7fff001fee23 = v8905;
    *(uint8_t*)0x7fff001fee22 = v8906;
    *(uint8_t*)0x7fff001fee21 = v8907;
    *(uint128_t*)0x7fff001fee20 = v9736;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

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
    *(uint8_t*)0x7fff001fee45 = 0x7f;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x1f;
    *(uint8_t*)0x7fff001fee41 = 0xef;
    *(uint128_t*)0x7fff001fee40 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x3d;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t716;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v9129;
    *(uint8_t*)0x7fff001fee8e = v9130;
    *(uint8_t*)0x7fff001fee8d = v9131;
    *(uint8_t*)0x7fff001fee8c = v9132;
    *(uint8_t*)0x7fff001fee8b = v9133;
    *(uint8_t*)0x7fff001fee8a = v9134;
    *(uint8_t*)0x7fff001fee89 = v9135;
    *(uint8_t*)0x7fff001fee87 = v9118;
    *(uint8_t*)0x7fff001fee86 = v9119;
    *(uint8_t*)0x7fff001fee85 = v9120;
    *(uint8_t*)0x7fff001fee84 = v9121;
    *(uint8_t*)0x7fff001fee83 = v9122;
    *(uint8_t*)0x7fff001fee82 = v9123;
    *(uint8_t*)0x7fff001fee81 = v9124;
    *(uint128_t*)0x7fff001fee80 = v9965;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t717;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v9151;
    *(uint8_t*)0x7fff001fee9e = v9152;
    *(uint8_t*)0x7fff001fee9d = v9153;
    *(uint8_t*)0x7fff001fee9c = v9154;
    *(uint8_t*)0x7fff001fee9b = v9155;
    *(uint8_t*)0x7fff001fee9a = v9156;
    *(uint8_t*)0x7fff001fee99 = v9157;
    *(uint8_t*)0x7fff001fee97 = v9140;
    *(uint8_t*)0x7fff001fee96 = v9141;
    *(uint8_t*)0x7fff001fee95 = v9142;
    *(uint8_t*)0x7fff001fee94 = v9143;
    *(uint8_t*)0x7fff001fee93 = v9144;
    *(uint8_t*)0x7fff001fee92 = v9145;
    *(uint8_t*)0x7fff001fee91 = v9146;
    *(uint128_t*)0x7fff001fee90 = v10004;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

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
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t718;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v9192;
    *(uint8_t*)0x7fff001feebe = v9193;
    *(uint8_t*)0x7fff001feebd = v9194;
    *(uint8_t*)0x7fff001feebc = v9195;
    *(uint8_t*)0x7fff001feebb = v9196;
    *(uint8_t*)0x7fff001feeba = v9197;
    *(uint8_t*)0x7fff001feeb9 = v9198;
    *(uint8_t*)0x7fff001feeb7 = v9173;
    *(uint8_t*)0x7fff001feeb6 = v9174;
    *(uint8_t*)0x7fff001feeb5 = v9175;
    *(uint8_t*)0x7fff001feeb4 = v9176;
    *(uint8_t*)0x7fff001feeb3 = v9177;
    *(uint8_t*)0x7fff001feeb2 = v9178;
    *(uint8_t*)0x7fff001feeb1 = v9179;
    *(uint128_t*)0x7fff001feeb0 = v10081;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t719;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = v9252;
    *(uint8_t*)0x7fff001feeee = v9253;
    *(uint8_t*)0x7fff001feeed = v9254;
    *(uint8_t*)0x7fff001feeec = v9255;
    *(uint8_t*)0x7fff001feeeb = v9256;
    *(uint8_t*)0x7fff001feeea = v9257;
    *(uint8_t*)0x7fff001feee9 = v9258;
    *(uint8_t*)0x7fff001feee7 = v9233;
    *(uint8_t*)0x7fff001feee6 = v9234;
    *(uint8_t*)0x7fff001feee5 = v9235;
    *(uint8_t*)0x7fff001feee4 = v9236;
    *(uint8_t*)0x7fff001feee3 = v9237;
    *(uint8_t*)0x7fff001feee2 = v9238;
    *(uint8_t*)0x7fff001feee1 = v9239;
    *(uint128_t*)0x7fff001feee0 = v10196;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t720;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v9282;
    *(uint8_t*)0x7fff001feefe = v9283;
    *(uint8_t*)0x7fff001feefd = v9284;
    *(uint8_t*)0x7fff001feefc = v9285;
    *(uint8_t*)0x7fff001feefb = v9286;
    *(uint8_t*)0x7fff001feefa = v9287;
    *(uint8_t*)0x7fff001feef9 = v9288;
    *(uint8_t*)0x7fff001feef7 = v9263;
    *(uint8_t*)0x7fff001feef6 = v9264;
    *(uint8_t*)0x7fff001feef5 = v9265;
    *(uint8_t*)0x7fff001feef4 = v9266;
    *(uint8_t*)0x7fff001feef3 = v9267;
    *(uint8_t*)0x7fff001feef2 = v9268;
    *(uint8_t*)0x7fff001feef1 = v9269;
    *(uint128_t*)0x7fff001feef0 = v10235;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t721;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v9293;
    *(uint8_t*)0x7fff001fef0e = v9294;
    *(uint8_t*)0x7fff001fef0d = v9295;
    *(uint8_t*)0x7fff001fef0c = v9296;
    *(uint8_t*)0x7fff001fef0b = v9297;
    *(uint8_t*)0x7fff001fef0a = v9298;
    *(uint8_t*)0x7fff001fef09 = v9299;
    *(uint8_t*)0x7fff001fef07 = v9274;
    *(uint8_t*)0x7fff001fef06 = v9275;
    *(uint8_t*)0x7fff001fef05 = v9276;
    *(uint8_t*)0x7fff001fef04 = v9277;
    *(uint8_t*)0x7fff001fef03 = v9278;
    *(uint8_t*)0x7fff001fef02 = v9279;
    *(uint8_t*)0x7fff001fef01 = v9280;
    *(uint128_t*)0x7fff001fef00 = v10274;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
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

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14187df14: mov qword ptr [r8 - 8], r10
    *(uint8_t*)0x7fff001feff7 = t722;
    *(uint8_t*)0x7fff001feff6 = t723;
    *(uint8_t*)0x7fff001feff5 = t724;
    *(uint8_t*)0x7fff001feff4 = t725;
    *(uint8_t*)0x7fff001feff3 = t726;
    *(uint8_t*)0x7fff001feff2 = t727;
    *(uint8_t*)0x7fff001feff1 = t728;
    *(uint64_t*)0x7fff001feff0 = v10422;

    // 0x14187df18: mov qword ptr [r8 - 0x10], rsi
    *(uint8_t*)0x7fff001fefef = t729;
    *(uint8_t*)0x7fff001fefee = t730;
    *(uint8_t*)0x7fff001fefed = t731;
    *(uint8_t*)0x7fff001fefec = t732;
    *(uint8_t*)0x7fff001fefeb = t733;
    *(uint8_t*)0x7fff001fefea = t734;
    *(uint8_t*)0x7fff001fefe9 = t735;
    *(uint64_t*)0x7fff001fefe8 = v10412;

    // 0x14187df1c: mov qword ptr [r8 - 0x18], r9
    *(uint8_t*)0x7fff001fefe7 = t736;
    *(uint8_t*)0x7fff001fefe6 = t737;
    *(uint8_t*)0x7fff001fefe5 = t738;
    *(uint8_t*)0x7fff001fefe4 = t739;
    *(uint8_t*)0x7fff001fefe3 = t740;
    *(uint8_t*)0x7fff001fefe2 = t741;
    *(uint8_t*)0x7fff001fefe1 = t742;
    *(uint64_t*)0x7fff001fefe0 = v10420;

    // 0x14187df20: mov qword ptr [r8 - 0x20], rdx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v10410;

    // 0x14187df24: mov qword ptr [r8 - 0x28], rdi
    *(uint8_t*)0x7fff001fefd7 = t743;
    *(uint8_t*)0x7fff001fefd6 = t744;
    *(uint8_t*)0x7fff001fefd5 = t745;
    *(uint8_t*)0x7fff001fefd4 = t746;
    *(uint8_t*)0x7fff001fefd3 = t747;
    *(uint8_t*)0x7fff001fefd2 = t748;
    *(uint8_t*)0x7fff001fefd1 = t749;
    *(uint64_t*)0x7fff001fefd0 = v10414;

    // 0x14187df28: mov qword ptr [r8 - 0x30], r14
    *(uint8_t*)0x7fff001fefcf = t750;
    *(uint8_t*)0x7fff001fefce = t751;
    *(uint8_t*)0x7fff001fefcd = t752;
    *(uint8_t*)0x7fff001fefcc = t753;
    *(uint8_t*)0x7fff001fefcb = t754;
    *(uint8_t*)0x7fff001fefca = t755;
    *(uint8_t*)0x7fff001fefc9 = t756;
    *(uint64_t*)0x7fff001fefc8 = v10428;

    // 0x14187df2c: mov qword ptr [r8 - 0x38], r11
    *(uint8_t*)0x7fff001fefc7 = t757;
    *(uint8_t*)0x7fff001fefc6 = t758;
    *(uint8_t*)0x7fff001fefc5 = t759;
    *(uint8_t*)0x7fff001fefc4 = t760;
    *(uint8_t*)0x7fff001fefc3 = t761;
    *(uint8_t*)0x7fff001fefc2 = t762;
    *(uint8_t*)0x7fff001fefc1 = t763;
    *(uint64_t*)0x7fff001fefc0 = v10424;

    // 0x14187df30: mov qword ptr [r8 - 0x40], rbx
    *(uint8_t*)0x7fff001fefbf = t764;
    *(uint8_t*)0x7fff001fefbe = t765;
    *(uint8_t*)0x7fff001fefbd = t766;
    *(uint8_t*)0x7fff001fefbc = t767;
    *(uint8_t*)0x7fff001fefbb = t768;
    *(uint8_t*)0x7fff001fefba = t769;
    *(uint8_t*)0x7fff001fefb9 = t770;
    *(uint64_t*)0x7fff001fefb8 = v10426;

    // 0x14187df38: mov qword ptr [r8 - 0x48], 0xeac41ca
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0xe;
    *(uint8_t*)0x7fff001fefb2 = 0xac;
    *(uint8_t*)0x7fff001fefb1 = 0x41;
    *(uint64_t*)0x7fff001fefb0 = 0xeac41ca;

    // 0x14187df40: mov qword ptr [rax + 0x373f55], rdx
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v10541;

    // 0x14187df60: mov qword ptr [r8 - 0x90], rdi
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x14;
    *(uint8_t*)0x7fff001fef69 = 0xff;
    *(uint64_t*)0x7fff001fef68 = v10571;

    // 0x14187df6e: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v10586;

    // 0x14187df72: mov qword ptr [r12 + 0x28], r15
    *(uint8_t*)0x7fff001fedcf = t771;
    *(uint8_t*)0x7fff001fedce = t772;
    *(uint8_t*)0x7fff001fedcd = t773;
    *(uint8_t*)0x7fff001fedcc = t774;
    *(uint8_t*)0x7fff001fedcb = t775;
    *(uint8_t*)0x7fff001fedca = t776;
    *(uint8_t*)0x7fff001fedc9 = t777;
    *(uint64_t*)0x7fff001fedc8 = v10446;

    // 0x14187df81: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xff;
    *(uint64_t*)0x7fff001fee20 = v10615;

    // 0x14187df8c: mov qword ptr [r12 + 0xe0], rdx
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v10628;

    // 0x14187df94: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v10569;

    // 0x14187df9c: mov qword ptr [r12 + 0x148], rcx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint64_t*)0x7fff001feee8 = v10565;

    // 0x14187dfa4: mov qword ptr [r12 + 0x150], r15
    *(uint8_t*)0x7fff001feef7 = t771;
    *(uint8_t*)0x7fff001feef6 = t772;
    *(uint8_t*)0x7fff001feef5 = t773;
    *(uint8_t*)0x7fff001feef4 = t774;
    *(uint8_t*)0x7fff001feef3 = t775;
    *(uint8_t*)0x7fff001feef2 = t776;
    *(uint8_t*)0x7fff001feef1 = t777;
    *(uint64_t*)0x7fff001feef0 = v10446;

    // 0x14187dfac: mov qword ptr [r12 + 0x168], rsi
    *(uint64_t*)0x7fff001fef08 = v10569;

    // 0x140485ccc: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x48;
    *(uint8_t*)0x7fff001fed99 = 0x5c;
    *(uint64_t*)0x7fff001fed98 = 0x140485cd1;

    // 0x140485cd9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x1;
    *(uint8_t*)0x7fff001fef5b = 0x40;
    *(uint8_t*)0x7fff001fef5a = 0x48;
    *(uint8_t*)0x7fff001fef59 = 0x5c;
    *(uint64_t*)0x7fff001fef58 = 0x140485cdd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef57 = t778;
    *(uint8_t*)0x7fff001fef56 = t779;
    *(uint8_t*)0x7fff001fef55 = t780;
    *(uint8_t*)0x7fff001fef54 = t781;
    *(uint8_t*)0x7fff001fef53 = t782;
    *(uint8_t*)0x7fff001fef52 = t783;
    *(uint8_t*)0x7fff001fef51 = t784;
    *(uint64_t*)0x7fff001fef50 = v10725;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0xff;
    *(uint8_t*)0x7fff001fef4c = 0xff;
    *(uint8_t*)0x7fff001fef4b = 0xff;
    *(uint8_t*)0x7fff001fef4a = 0xff;
    *(uint8_t*)0x7fff001fef49 = 0xff;
    *(uint64_t*)0x7fff001fef48 = v10733;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef47 = t785;
    *(uint8_t*)0x7fff001fef46 = t786;
    *(uint8_t*)0x7fff001fef45 = t787;
    *(uint8_t*)0x7fff001fef44 = t788;
    *(uint8_t*)0x7fff001fef43 = t789;
    *(uint8_t*)0x7fff001fef42 = t790;
    *(uint8_t*)0x7fff001fef41 = t791;
    *(uint64_t*)0x7fff001fef40 = v10765;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v10763;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x15;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = 0x14015000c;

    // 0x154ef49ec377f1a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
