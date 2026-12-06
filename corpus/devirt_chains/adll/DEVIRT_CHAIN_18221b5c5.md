# Devirtualized pseudocode — chain adll_18221b5c5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221b5c5` |
| seed | `0x88387c384330db` |
| insns_emulated | `4018` |
| expected_insns | `1055` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x16aa` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 979 |
| raw mem_writes | 7235 |
| stmts after lifting | 2496 |
| constant-only writes before fold | 1459 |
| constant-only writes after fold  | 1459 |
| byte-stores coalesced | 142 |
| stmts killed by DCE | 742 |
| CSE duplicate RHS avoided | 79 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.93 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x7fff001ff060
   rdx = 0x4
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x16ac
```

## CSE common sub-expressions

```
    t1 = (v5033 ^ v5029)
    t2 = (v5035 * v5029)
    t3 = (v5046 >> 0x3c)
    t4 = (v5055 >> 0x20)
    t5 = (v5057 >> (zext<64>(extract<7:0>(v5048)) & 0x3f))
    t6 = (v5064 ^ v5042)
    t7 = (v5090 * v5029)
    t8 = (v5105 ^ v5103)
    t9 = (v5107 * v5103)
   t10 = (v5118 >> 0x3c)
   t11 = (v5127 >> 0x20)
   t12 = (v5129 >> (zext<64>(extract<7:0>(v5120)) & 0x3f))
   t13 = (v5136 ^ v5114)
   t14 = (v5152 ^ v5150)
   t15 = (v5156 * v5150)
   t16 = (v5167 >> 0x3c)
   t17 = (v5176 >> 0x20)
   t18 = (v5178 >> (zext<64>(extract<7:0>(v5169)) & 0x3f))
   t19 = (v5143 * v5103)
   t20 = (v5185 ^ v5163)
   t21 = (v5196 * v5150)
   t22 = (v5203 ^ v5192)
   t23 = (v5216 ^ v5214)
   t24 = (v5220 * v5214)
   t25 = (v5231 >> 0x3c)
   t26 = (v5240 >> 0x20)
   t27 = (v5242 >> (zext<64>(extract<7:0>(v5233)) & 0x3f))
   t28 = (v5256 ^ v5207)
   t29 = (v5249 ^ v5227)
   t30 = (v5265 * v5214)
   t31 = (v5272 ^ v5192)
   t32 = (v5283 ^ v5276)
   t33 = (v5294 - v5292)
   t34 = (v5101 ^ v5192)
   t35 = (v5400 + v5382)
   t36 = (v5285 | v5258)
   t37 = concat(0x0, ((v5422 == 1) ? 0x1 : 0x0))
   t38 = (v5428 ^ v5426)
   t39 = (v5430 * v5426)
   t40 = (v5441 >> 0x3c)
   t41 = (v5450 >> 0x20)
   t42 = (v5452 >> (zext<64>(extract<7:0>(v5443)) & 0x3f))
   t43 = (v5459 ^ v5437)
   t44 = (v5483 * v5426)
   t45 = (v5490 ^ v5192)
   t46 = concat(0x0, ((v5509 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5528)
   t48 = (v5402 * v5536)
   t49 = (v5764 - v5738)
   t50 = (v5774 + v5738)
   t51 = (v5955 - v5962)
   t52 = (v5978 + v5970)
   t53 = (v6013 - v5992)
   t54 = (v6040 - v5992)
   t55 = (v6042 - v6036)
   t56 = (v6062 ^ v6058)
   t57 = (v6064 * v6058)
   t58 = (v6075 >> 0x3c)
   t59 = (v6084 >> 0x20)
   t60 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t61 = (v6102 ^ v6100)
   t62 = (v6106 * v6100)
   t63 = (v6117 >> 0x3c)
   t64 = (v6126 >> 0x20)
   t65 = (v6128 >> (zext<64>(extract<7:0>(v6119)) & 0x3f))
   t66 = (v6093 ^ v6071)
   t67 = (v6142 * v6058)
   t68 = (v6135 ^ v6113)
   t69 = (v6153 * v6100)
   t70 = (v6160 ^ v6149)
   t71 = concat(extract<63:8>(v6060), ((v6223 == 1) ? 0x1 : 0x0))
   t72 = (v6229 ^ v6227)
   t73 = (v6231 * v6227)
   t74 = (v6242 >> 0x3c)
   t75 = (v6251 >> 0x20)
   t76 = (v6253 >> (zext<64>(extract<7:0>(v6244)) & 0x3f))
   t77 = (v6260 ^ v6238)
   t78 = (v6284 * v6227)
   t79 = (v6291 ^ v6149)
   t80 = concat(extract<63:8>(v6208), ((v6310 == 1) ? 0x1 : 0x0))
   t81 = (v6320 ^ v6318)
   t82 = (v6322 * v6318)
   t83 = (v6333 >> 0x3c)
   t84 = (v6342 >> 0x20)
   t85 = (v6344 >> (zext<64>(extract<7:0>(v6335)) & 0x3f))
   t86 = (v6351 ^ v6329)
   t87 = (v6371 * v6318)
   t88 = (v6378 ^ v6149)
   t89 = concat(0xca077035460dfc, ((v6397 == 1) ? 0x1 : 0x0))
   t90 = (v6403 ^ v6401)
   t91 = (v6405 * v6401)
   t92 = (v6416 >> 0x3c)
   t93 = (v6425 >> 0x20)
   t94 = (v6427 >> (zext<64>(extract<7:0>(v6418)) & 0x3f))
   t95 = (v6434 ^ v6412)
   t96 = (v6441 * v6401)
   t97 = (v6448 ^ v6149)
   t98 = (v6470 - v5992)
   t99 = (v6472 - v6036)
  t100 = (v6496 + v6488)
  t101 = (v5992 + v2792)
  t102 = (v6506 + v6036)
  t103 = (v6530 + v6522)
  t104 = zext<?>(v6540)
  t105 = concat(extract<63:8>(v6541), (((v6310 == 1) ? 0x1 : 0x0) & ((v6223 == 1) ? 0x1 : 0x0)))
  t106 = concat(extract<63:8>(v6541), ((((v6310 == 1) ? 0x1 : 0x0) & ((v6223 == 1) ? 0x1 : 0x0)) & ((v6397 == 1) ? 0x1 : 0x0)))
  t107 = zext<?>(v6557)
  t108 = zext<?>(v6561)
  t109 = (v6598 & v6600)
  t110 = (v6602 + v6602)
  t111 = (v6617 + v6600)
  t112 = (v6619 - v6609)
  t113 = (v6639 & v6637)
  t114 = (v6627 & v6637)
  t115 = (v6655 >> 0x27)
  t116 = (v6600 >> 0x26)
  t117 = zext<?>(v6671)
  t118 = zext<?>(v6687)
  t119 = (v6629 & v6637)
  t120 = zext<?>(v6711)
  t121 = zext<?>(v6733)
  t122 = (v6734 << 0x27)
  t123 = (v6742 | v6696)
  t124 = (v6789 - v6749)
  t125 = (v6758 | v5529)
  t126 = (v6837 | v6819)
  t127 = (v6791 * v6839)
  t128 = (v6846 + v6749)
  t129 = (v6880 - v6749)
  t130 = (v6890 * v6812)
  t131 = (v6900 - v6749)
  t132 = (v6907 - v6892)
  t133 = (v6923 + v6915)
  t134 = (v6749 + v6892)
  t135 = (v6882 - v6892)
  t136 = (v6933 + v6949)
  t137 = (v6941 - v6949)
  t138 = (v7027 - v7025)
  t139 = (v7029 * v6839)
  t140 = (v7037 + v7025)
  t141 = concat(extract<63:8>(v6060), (((v6223 == 1) ? 0x1 : 0x0) & ((v6397 == 1) ? 0x1 : 0x0)))
  t142 = concat(extract<63:8>(v6060), ((((v6223 == 1) ? 0x1 : 0x0) & ((v6397 == 1) ? 0x1 : 0x0)) & ((v6310 == 1) ? 0x1 : 0x0)))
  t143 = zext<?>(v7102)
  t144 = (v7220 + v7025)
  t145 = (v7250 - v7252)
  t146 = (v7299 - v4426)
  t147 = (v7309 + v7301)
  t148 = (v7311 * v6839)
  t149 = (v7319 + v4446)
  t150 = (v7344 - v7342)
  t151 = (v7354 * v7346)
  t152 = -(v7342)
  t153 = (v7342 + v7356)
  t154 = (v7362 - v7356)
  t155 = (v7346 - v7356)
  t156 = (v7370 + v7396)
  t157 = (v7408 - v7396)
  t158 = (v7418 + v7400)
  t159 = (v7553 + v7561)
  t160 = (v7563 * v5529)
  t161 = (v7553 - v7565)
  t162 = (v7565 + v7544)
  t163 = (v7594 - v7577)
  t164 = (v7596 + v7587)
  t165 = (v7604 - v7622)
  t166 = (v7634 + v7626)
  t167 = (v7644 * v7561)
  t168 = (v7646 + v7569)
  t169 = (v7650 - v7622)
  t170 = (v7577 + v7622)
  t171 = (v7658 - v7676)
  t172 = (v7666 + v7676)
  t173 = (v7696 + v7688)
  t174 = (v7740 - v7733)
  t175 = (v7750 + v7742)
  t176 = (v6812 * v7904)
  t177 = (v7914 - v7922)
  t178 = (v7904 - v7922)
  t179 = (v7922 + v4281)
  t180 = (v7942 - v7958)
  t181 = (v7950 + v7958)
  t182 = (v8017 + v8003)
  t183 = (v8035 + v8027)
  t184 = (v8080 + v5382)
  t185 = (v8107 * v8109)
  t186 = (v8115 * v8109)
  t187 = (v8121 + v8117)
  t188 = (v8117 - v8131)
  t189 = (v8143 + v8135)
  t190 = (v8135 - v8153)
  t191 = (v8165 + v8157)
  t192 = (v8111 + v3118)
  t193 = (v8179 + v8131)
  t194 = (v8187 + v8153)
  t195 = (v8211 + v8203)
  t196 = (v8213 + v6577)
  t197 = extract<63:56>(v2056)
  t198 = extract<55:48>(v2056)
  t199 = extract<47:40>(v2056)
  t200 = extract<39:32>(v2056)
  t201 = extract<31:24>(v2056)
  t202 = extract<23:16>(v2056)
  t203 = extract<15:8>(v2056)
  t204 = extract<63:56>(v2055)
  t205 = extract<55:48>(v2055)
  t206 = extract<47:40>(v2055)
  t207 = extract<39:32>(v2055)
  t208 = extract<31:24>(v2055)
  t209 = extract<23:16>(v2055)
  t210 = extract<15:8>(v2055)
  t211 = extract<63:56>(v2049)
  t212 = extract<55:48>(v2049)
  t213 = extract<47:40>(v2049)
  t214 = extract<39:32>(v2049)
  t215 = extract<31:24>(v2049)
  t216 = extract<23:16>(v2049)
  t217 = extract<15:8>(v2049)
  t218 = extract<63:56>(v2053)
  t219 = extract<55:48>(v2053)
  t220 = extract<47:40>(v2053)
  t221 = extract<39:32>(v2053)
  t222 = extract<31:24>(v2053)
  t223 = extract<23:16>(v2053)
  t224 = extract<15:8>(v2053)
  t225 = extract<63:56>(v2054)
  t226 = extract<55:48>(v2054)
  t227 = extract<47:40>(v2054)
  t228 = extract<39:32>(v2054)
  t229 = extract<31:24>(v2054)
  t230 = extract<23:16>(v2054)
  t231 = extract<15:8>(v2054)
  t232 = extract<63:56>(v2050)
  t233 = extract<55:48>(v2050)
  t234 = extract<47:40>(v2050)
  t235 = extract<39:32>(v2050)
  t236 = extract<31:24>(v2050)
  t237 = extract<23:16>(v2050)
  t238 = extract<15:8>(v2050)
  t239 = extract<63:56>(v2059)
  t240 = extract<55:48>(v2059)
  t241 = extract<47:40>(v2059)
  t242 = extract<39:32>(v2059)
  t243 = extract<31:24>(v2059)
  t244 = extract<23:16>(v2059)
  t245 = extract<15:8>(v2059)
  t246 = extract<63:56>(v2058)
  t247 = extract<55:48>(v2058)
  t248 = extract<47:40>(v2058)
  t249 = extract<39:32>(v2058)
  t250 = extract<31:24>(v2058)
  t251 = extract<23:16>(v2058)
  t252 = extract<15:8>(v2058)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2048)
  t261 = extract<55:48>(v2048)
  t262 = extract<47:40>(v2048)
  t263 = extract<39:32>(v2048)
  t264 = extract<31:24>(v2048)
  t265 = extract<23:16>(v2048)
  t266 = extract<15:8>(v2048)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2805)
  t275 = extract<55:48>(v2805)
  t276 = extract<47:40>(v2805)
  t277 = extract<39:32>(v2805)
  t278 = extract<31:24>(v2805)
  t279 = extract<23:16>(v2805)
  t280 = extract<15:8>(v2805)
  t281 = extract<63:56>(v2897)
  t282 = extract<55:48>(v2897)
  t283 = extract<47:40>(v2897)
  t284 = extract<39:32>(v2897)
  t285 = extract<31:24>(v2897)
  t286 = extract<23:16>(v2897)
  t287 = extract<15:8>(v2897)
  t288 = extract<63:56>(v2943)
  t289 = extract<55:48>(v2943)
  t290 = extract<47:40>(v2943)
  t291 = extract<39:32>(v2943)
  t292 = extract<31:24>(v2943)
  t293 = extract<23:16>(v2943)
  t294 = extract<15:8>(v2943)
  t295 = extract<63:56>(v2986)
  t296 = extract<55:48>(v2986)
  t297 = extract<47:40>(v2986)
  t298 = extract<39:32>(v2986)
  t299 = extract<31:24>(v2986)
  t300 = extract<23:16>(v2986)
  t301 = extract<15:8>(v2986)
  t302 = extract<63:56>(v2999)
  t303 = extract<55:48>(v2999)
  t304 = extract<47:40>(v2999)
  t305 = extract<39:32>(v2999)
  t306 = extract<31:24>(v2999)
  t307 = extract<23:16>(v2999)
  t308 = extract<15:8>(v2999)
  t309 = extract<63:56>(v3012)
  t310 = extract<55:48>(v3012)
  t311 = extract<47:40>(v3012)
  t312 = extract<39:32>(v3012)
  t313 = extract<31:24>(v3012)
  t314 = extract<23:16>(v3012)
  t315 = extract<15:8>(v3012)
  t316 = extract<63:56>(v3053)
  t317 = extract<55:48>(v3053)
  t318 = extract<47:40>(v3053)
  t319 = extract<39:32>(v3053)
  t320 = extract<31:24>(v3053)
  t321 = extract<23:16>(v3053)
  t322 = extract<15:8>(v3053)
  t323 = extract<63:56>(v3066)
  t324 = extract<55:48>(v3066)
  t325 = extract<47:40>(v3066)
  t326 = extract<39:32>(v3066)
  t327 = extract<31:24>(v3066)
  t328 = extract<23:16>(v3066)
  t329 = extract<15:8>(v3066)
  t330 = extract<63:56>(v2831)
  t331 = extract<55:48>(v2831)
  t332 = extract<47:40>(v2831)
  t333 = extract<39:32>(v2831)
  t334 = extract<31:24>(v2831)
  t335 = extract<23:16>(v2831)
  t336 = extract<15:8>(v2831)
  t337 = extract<63:56>(v2984)
  t338 = extract<55:48>(v2984)
  t339 = extract<47:40>(v2984)
  t340 = extract<39:32>(v2984)
  t341 = extract<31:24>(v2984)
  t342 = extract<23:16>(v2984)
  t343 = extract<15:8>(v2984)
  t344 = extract<63:56>(v3025)
  t345 = extract<55:48>(v3025)
  t346 = extract<47:40>(v3025)
  t347 = extract<39:32>(v3025)
  t348 = extract<31:24>(v3025)
  t349 = extract<23:16>(v3025)
  t350 = extract<15:8>(v3025)
  t351 = extract<63:56>(v3569)
  t352 = extract<55:48>(v3569)
  t353 = extract<47:40>(v3569)
  t354 = extract<39:32>(v3569)
  t355 = extract<31:24>(v3569)
  t356 = extract<23:16>(v3569)
  t357 = extract<15:8>(v3569)
  t358 = extract<63:56>(v5382)
  t359 = extract<55:48>(v5382)
  t360 = extract<47:40>(v5382)
  t361 = extract<39:32>(v5382)
  t362 = extract<31:24>(v5382)
  t363 = extract<23:16>(v5382)
  t364 = extract<15:8>(v5382)
  t365 = (v5494 - v5501)
  t366 = (extract<31:0>(v5526) & extract<31:0>(v5424))
  t367 = extract<63:56>(v5529)
  t368 = extract<55:48>(v5529)
  t369 = extract<47:40>(v5529)
  t370 = extract<39:32>(v5529)
  t371 = extract<31:24>(v5528)
  t372 = extract<23:16>(v5528)
  t373 = extract<15:8>(v5528)
  t374 = (v6208 - v6215)
  t375 = (v6295 - v6302)
  t376 = ((v6310 == 1) ? 0x1 : 0x0)
  t377 = (v6382 - v6389)
  t378 = extract<63:56>(v6452)
  t379 = extract<55:48>(v6452)
  t380 = extract<47:40>(v6452)
  t381 = extract<39:32>(v6452)
  t382 = extract<31:24>(v6452)
  t383 = extract<23:16>(v6452)
  t384 = extract<15:8>(v6452)
  t385 = extract<31:0>(v6312)
  t386 = extract<31:0>(v6399)
  t387 = ((((v6310 == 1) ? 0x1 : 0x0) & ((v6223 == 1) ? 0x1 : 0x0)) & ((v6397 == 1) ? 0x1 : 0x0))
  t388 = zext<?>(v6560)
  t389 = extract<63:56>(v6577)
  t390 = extract<55:48>(v6577)
  t391 = extract<47:40>(v6577)
  t392 = extract<39:32>(v6577)
  t393 = extract<31:24>(v6577)
  t394 = extract<23:16>(v6577)
  t395 = extract<15:8>(v6577)
  t396 = (extract<31:0>(v6664) & 0x1e85e8b)
  t397 = (v6648 - v6641)
  t398 = (extract<31:0>(v6657) + zext<?>(v6681))
  t399 = (v6648 - v6696)
  t400 = (v6687 - (v6671 + zext<?>(v6705)))
  t401 = (v6711 + 0x1f42f45)
  t402 = extract<63:56>(v6585)
  t403 = extract<55:48>(v6585)
  t404 = extract<47:40>(v6585)
  t405 = extract<39:32>(v6585)
  t406 = extract<31:24>(v6585)
  t407 = extract<23:16>(v6585)
  t408 = extract<15:8>(v6585)
  t409 = extract<63:56>(v6839)
  t410 = extract<55:48>(v6839)
  t411 = extract<47:40>(v6839)
  t412 = extract<39:32>(v6839)
  t413 = extract<31:24>(v6839)
  t414 = extract<23:16>(v6839)
  t415 = extract<15:8>(v6839)
  t416 = extract<63:56>(v6861)
  t417 = extract<55:48>(v6861)
  t418 = extract<47:40>(v6861)
  t419 = extract<39:32>(v6861)
  t420 = extract<31:24>(v6861)
  t421 = extract<23:16>(v6861)
  t422 = extract<15:8>(v6861)
  t423 = extract<63:56>(v7004)
  t424 = extract<55:48>(v7004)
  t425 = extract<47:40>(v7004)
  t426 = extract<39:32>(v7004)
  t427 = extract<31:24>(v7004)
  t428 = extract<23:16>(v7004)
  t429 = extract<15:8>(v7004)
  t430 = extract<63:56>(v7041)
  t431 = extract<55:48>(v7041)
  t432 = extract<47:40>(v7041)
  t433 = extract<39:32>(v7041)
  t434 = extract<31:24>(v7041)
  t435 = extract<23:16>(v7041)
  t436 = extract<15:8>(v7041)
  t437 = ((((v6223 == 1) ? 0x1 : 0x0) & ((v6397 == 1) ? 0x1 : 0x0)) & ((v6310 == 1) ? 0x1 : 0x0))
  t438 = zext<?>(v7101)
  t439 = extract<63:56>(v7323)
  t440 = extract<55:48>(v7323)
  t441 = extract<47:40>(v7323)
  t442 = extract<39:32>(v7323)
  t443 = extract<31:24>(v7323)
  t444 = extract<23:16>(v7323)
  t445 = extract<15:8>(v7323)
  t446 = extract<63:56>(v7422)
  t447 = extract<55:48>(v7422)
  t448 = extract<47:40>(v7422)
  t449 = extract<39:32>(v7422)
  t450 = extract<31:24>(v7422)
  t451 = extract<23:16>(v7422)
  t452 = extract<15:8>(v7422)
  t453 = extract<63:56>(v7712)
  t454 = extract<55:48>(v7712)
  t455 = extract<47:40>(v7712)
  t456 = extract<39:32>(v7712)
  t457 = extract<31:24>(v7712)
  t458 = extract<23:16>(v7712)
  t459 = extract<15:8>(v7712)
  t460 = extract<63:56>(v7982)
  t461 = extract<55:48>(v7982)
  t462 = extract<47:40>(v7982)
  t463 = extract<39:32>(v7982)
  t464 = extract<31:24>(v7982)
  t465 = extract<23:16>(v7982)
  t466 = extract<15:8>(v7982)
  t467 = extract<63:56>(v8088)
  t468 = extract<55:48>(v8088)
  t469 = extract<47:40>(v8088)
  t470 = extract<39:32>(v8088)
  t471 = extract<31:24>(v8088)
  t472 = extract<23:16>(v8088)
  t473 = extract<15:8>(v8088)
  t474 = extract<7:0>(v8315)
  t475 = (0x2 * extract<7:0>(v8315))
  t476 = (0x3 * extract<7:0>(v8315))
  t477 = (0x4 * extract<7:0>(v8315))
  t478 = (0x5 * extract<7:0>(v8315))
  t479 = (0x6 * extract<7:0>(v8315))
  t480 = (0x7 * extract<7:0>(v8315))
  t481 = (0x8 * extract<7:0>(v8315))
  t482 = (0x9 * extract<7:0>(v8315))
  t483 = (0xa * extract<7:0>(v8315))
  t484 = (0xb * extract<7:0>(v8315))
  t485 = (0xc * extract<7:0>(v8315))
  t486 = (0xd * extract<7:0>(v8315))
  t487 = (0xe * extract<7:0>(v8315))
  t488 = (0xf * extract<7:0>(v8315))
  t489 = (0x10 * extract<7:0>(v8315))
  t490 = (0x11 * extract<7:0>(v8315))
  t491 = (0x12 * extract<7:0>(v8315))
  t492 = (0x13 * extract<7:0>(v8315))
  t493 = (0x14 * extract<7:0>(v8315))
  t494 = (0x15 * extract<7:0>(v8315))
  t495 = (0x16 * extract<7:0>(v8315))
  t496 = (0x17 * extract<7:0>(v8315))
  t497 = (0x18 * extract<7:0>(v8315))
  t498 = (0x19 * extract<7:0>(v8315))
  t499 = (0x1a * extract<7:0>(v8315))
  t500 = (0x1b * extract<7:0>(v8315))
  t501 = (0x1c * extract<7:0>(v8315))
  t502 = (0x1d * extract<7:0>(v8315))
  t503 = (0x1e * extract<7:0>(v8315))
  t504 = (0x1f * extract<7:0>(v8315))
  t505 = (0x20 * extract<7:0>(v8315))
  t506 = (0x21 * extract<7:0>(v8315))
  t507 = (0x22 * extract<7:0>(v8315))
  t508 = (0x23 * extract<7:0>(v8315))
  t509 = (0x24 * extract<7:0>(v8315))
  t510 = (0x25 * extract<7:0>(v8315))
  t511 = (0x26 * extract<7:0>(v8315))
  t512 = (0x27 * extract<7:0>(v8315))
  t513 = (0x28 * extract<7:0>(v8315))
  t514 = (0x29 * extract<7:0>(v8315))
  t515 = (0x2a * extract<7:0>(v8315))
  t516 = (0x2b * extract<7:0>(v8315))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x18224961d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822caae5: mov rbp, rsp
    rbp = v2770;

    // 0x1822caaef: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822caafa: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822cab0c: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x1822cab11: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1822cab38: mov rdi, r12
    rdi = v2673;

    // 0x1822cab3b: mov r12, qword ptr [r12 + 0x148]
    r12 = v2484;

    // 0x1822cab4d: mov rdx, r15
    rdx = v2869;

    // 0x1822cab60: mov rax, qword ptr [rdi + 0x30]
    rax = v2049;

    // 0x1822cab6b: imul r8, rbx
    r8 = v2889;

    // 0x1822cab75: mov r9, rdi
    r9 = v2863;

    // 0x1822cab7f: mov rax, qword ptr [rdi + 0x38]
    rax = v2053;

    // 0x1822caba4: mov r8, qword ptr [rdi + 0x50]
    r8 = v2054;

    // 0x1822caba8: mov rdx, qword ptr [rdi + 0x68]
    rdx = v2050;

    // 0x1822cabb3: mov rdx, qword ptr [rdi + 0xd8]
    rdx = v2059;

    // 0x1822cabc1: mov r11, qword ptr [rdi + 0x118]
    r11 = v2058;

    // 0x1822cabcf: mov r14, qword ptr [rdi + 0x130]
    r14 = v2057;

    // 0x1822cabf2: mov rdi, qword ptr [r9 + 0x160]
    rdi = v2048;

    // 0x1822cac00: mov rdi, qword ptr [r9 + 0x168]
    rdi = v2051;

    // 0x1822cac2a: mov r10, qword ptr [r9 + 0x188]
    r10 = v2598;

    // 0x1822cac38: mov rdi, qword ptr [r9 + 0x190]
    rdi = v2652;

    // 0x1822cac61: mov rsi, r15
    rsi = v2869;

    // 0x1822cac74: imul r9, rbx
    r9 = v3165;

    // 0x1822cac99: mov rsi, r15
    rsi = v2869;

    // 0x1822cacac: imul r8, rbx
    r8 = v3227;

    // 0x1822cacd1: mov rsi, r15
    rsi = v2869;

    // 0x1822cace4: imul r8, rbx
    r8 = v3289;

    // 0x1822cacf8: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x1822cad0d: mov rcx, r15
    rcx = v2869;

    // 0x1822cad20: imul rsi, rbx
    rsi = v3353;

    // 0x1822cad45: mov rcx, r15
    rcx = v2869;

    // 0x1822cad58: imul rsi, rbx
    rsi = v3415;

    // 0x1822cad7d: mov rcx, r15
    rcx = v2869;

    // 0x1822cad90: imul rsi, rbx
    rsi = v3477;

    // 0x1822cadb5: mov rcx, r15
    rcx = v2869;

    // 0x1822cadc8: imul rdx, rbx
    rdx = v3539;

    // 0x1822caddc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2805;

    // 0x1822cae10: mov r11, rsi
    r11 = v3600;

    // 0x1822cae13: mov rsi, rdx
    rsi = v3610;

    // 0x1822cae21: mov r14, r10
    r14 = v3591;

    // 0x1822cae4b: mov r10, r8
    r10 = v3677;

    // 0x1822cae84: or r8, rdi
    r8 = v3658;

    // 0x1822cae8f: sub rax, rcx
    rax = v3769;

    // 0x1822cae96: add rcx, rdx
    rcx = v3732;

    // 0x1822caed0: sub rcx, rdx
    rcx = v3840;

    // 0x1822caed6: add rax, rdx
    rax = v3856;

    // 0x1822caee1: add rax, rcx
    rax = v3864;

    // 0x1822caf1b: sub rcx, rdx
    rcx = v3952;

    // 0x1822caf21: add rax, rdx
    rax = v3968;

    // 0x1822caf28: add rax, rcx
    rax = v3976;

    // 0x1822caf54: mov rdx, r15
    rdx = v2869;

    // 0x1822caf74: mov rsi, r11
    rsi = v3620;

    // 0x1822caf8e: add rdx, r9
    rdx = v4084;

    // 0x1822caf91: mov rsi, rcx
    rsi = v4043;

    // 0x1822caf94: imul rsi, rbx
    rsi = v4100;

    // 0x1822cafb1: imul r9, r10
    r9 = v4116;

    // 0x1822cafbf: add rax, rcx
    rax = v4160;

    // 0x1822cafda: mov r8, r13
    r8 = v2833;

    // 0x1822cb01c: mov r9, rbx
    r9 = v2861;

    // 0x1822cb01f: imul rax, rbx
    rax = v4271;

    // 0x1822cb034: mov rsi, rdx
    rsi = v4281;

    // 0x1822cb069: imul rdx, rbx
    rdx = v4342;

    // 0x1822cb08b: mov rcx, r15
    rcx = v2869;

    // 0x1822cb09e: imul rdx, rbx
    rdx = v4396;

    // 0x1822cb0d7: mov rsi, rdx
    rsi = v4446;

    // 0x1822cb0ee: mov rcx, r15
    rcx = v2869;

    // 0x1822cb101: imul rdx, rbx
    rdx = v4501;

    // 0x1822cb17d: mov rcx, r11
    rcx = v3620;

    // 0x1822cb1ab: imul rax, r9
    rax = v4700;

    // 0x1822cb1b9: mov rdx, r12
    rdx = v2865;

    // 0x1822cb203: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3639;

    // 0x1822cb20b: add rax, r15
    rax = v4805;

    // 0x1822cb20e: imul rcx, r9
    rcx = v4770;

    // 0x1822cb212: mov r11, r9
    r11 = v4273;

    // 0x1822cb229: imul r15, qword ptr [rbp - 0x70]
    r15 = v4854;

    // 0x1822cb231: mov rax, qword ptr [rbp - 0x38]
    rax = v4572;

    // 0x1822cb239: sub rbx, rax
    rbx = v4585;

    // 0x1822cb23c: mov rcx, rax
    rcx = v4876;

    // 0x1822cb23f: mov rax, qword ptr [rbp - 0x20]
    rax = v4544;

    // 0x1822cb246: add rax, rcx
    rax = v4892;

    // 0x1822cb249: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3751;

    // 0x1822cb251: add rax, rbx
    rax = v4900;

    // 0x1822cb25c: sub rsi, r13
    rsi = v4614;

    // 0x1822cb269: add r10, r13
    r10 = v4945;

    // 0x1822cb270: add r10, rsi
    r10 = v4964;

    // 0x1822cb277: mov rax, qword ptr [rbp - 0x30]
    rax = v4643;

    // 0x1822cb27f: sub rdi, rax
    rdi = v4662;

    // 0x1822cb289: add r14, rax
    r14 = v5013;

    // 0x1822cb296: mov rsi, qword ptr [rbp - 0x98]
    rsi = v2986;

    // 0x1822cb29d: mov rdx, rsi
    rdx = v5031;

    // 0x1822cb2a0: xor rdx, rax
    rdx = t1;

    // 0x1822cb2a3: imul rdx, rax
    rdx = t2;

    // 0x1822cb2a7: mov rcx, rdx
    rcx = v5042;

    // 0x1822cb2aa: shr rcx, 0x3c
    rcx = t3;

    // 0x1822cb2ae: mov r8, rdx
    r8 = v5042;

    // 0x1822cb2b1: shr r8, 0x20
    r8 = t4;

    // 0x1822cb2b5: shr r8, cl
    r8 = t5;

    // 0x1822cb2b8: add r14, rdi
    r14 = v5021;

    // 0x1822cb2bf: xor r8, rdx
    r8 = t6;

    // 0x1822cb2c2: imul r8, rax
    r8 = t7;

    // 0x1822cb2c6: mov r10, r8
    r10 = v5097;

    // 0x1822cb2d3: mov rdx, rsi
    rdx = v5031;

    // 0x1822cb2d6: xor rdx, rax
    rdx = t8;

    // 0x1822cb2d9: imul rdx, rax
    rdx = t9;

    // 0x1822cb2dd: mov rcx, rdx
    rcx = v5114;

    // 0x1822cb2e0: shr rcx, 0x3c
    rcx = t10;

    // 0x1822cb2e4: mov r8, rdx
    r8 = v5114;

    // 0x1822cb2e7: shr r8, 0x20
    r8 = t11;

    // 0x1822cb2eb: shr r8, cl
    r8 = t12;

    // 0x1822cb2ee: xor r8, rdx
    r8 = t13;

    // 0x1822cb2fb: mov rdi, rsi
    rdi = v5031;

    // 0x1822cb2fe: mov r9, rsi
    r9 = v5031;

    // 0x1822cb301: xor rdi, rdx
    rdi = t14;

    // 0x1822cb304: imul rdi, rdx
    rdi = t15;

    // 0x1822cb308: mov rcx, rdi
    rcx = v5163;

    // 0x1822cb30b: shr rcx, 0x3c
    rcx = t16;

    // 0x1822cb30f: mov rsi, rdi
    rsi = v5163;

    // 0x1822cb312: shr rsi, 0x20
    rsi = t17;

    // 0x1822cb316: shr rsi, cl
    rsi = t18;

    // 0x1822cb319: imul r8, rax
    r8 = t19;

    // 0x1822cb31d: xor rsi, rdi
    rsi = t20;

    // 0x1822cb320: imul rsi, rdx
    rsi = t21;

    // 0x1822cb324: xor rsi, r8
    rsi = t22;

    // 0x1822cb331: mov rdx, r9
    rdx = v5154;

    // 0x1822cb334: mov rbx, r9
    rbx = v5154;

    // 0x1822cb337: xor rdx, rax
    rdx = t23;

    // 0x1822cb33a: imul rdx, rax
    rdx = t24;

    // 0x1822cb33e: mov rcx, rdx
    rcx = v5227;

    // 0x1822cb341: shr rcx, 0x3c
    rcx = t25;

    // 0x1822cb345: mov rdi, rdx
    rdi = v5227;

    // 0x1822cb348: shr rdi, 0x20
    rdi = t26;

    // 0x1822cb34c: shr rdi, cl
    rdi = t27;

    // 0x1822cb359: xor rcx, rsi
    rcx = t28;

    // 0x1822cb35c: xor rdi, rdx
    rdi = t29;

    // 0x1822cb35f: imul rdi, rax
    rdi = t30;

    // 0x1822cb363: xor rdi, r8
    rdi = t31;

    // 0x1822cb370: xor rdx, rdi
    rdx = t32;

    // 0x1822cb373: mov r9, qword ptr [rbp - 0x88]
    r9 = v2897;

    // 0x1822cb381: sub rax, r9
    rax = t33;

    // 0x1822cb384: imul rax, r11
    rax = v5296;

    // 0x1822cb39b: mov r13, qword ptr [rbp - 0x68]
    r13 = v4203;

    // 0x1822cb3b4: mov r12, r13
    r12 = v5330;

    // 0x1822cb3c6: xor r10, r8
    r10 = t34;

    // 0x1822cb3da: add r13, r10
    r13 = t35;

    // 0x1822cb3df: or rdx, rcx
    rdx = t36;

    // 0x1822cb3e2: sete sil
    rsi = t37;

    // 0x1822cb3f0: mov rdi, rbx
    rdi = v5218;

    // 0x1822cb3f3: xor rdi, rdx
    rdi = t38;

    // 0x1822cb3f6: imul rdi, rdx
    rdi = t39;

    // 0x1822cb3fa: mov rcx, rdi
    rcx = v5437;

    // 0x1822cb3fd: shr rcx, 0x3c
    rcx = t40;

    // 0x1822cb401: mov r10, rdi
    r10 = v5437;

    // 0x1822cb404: shr r10, 0x20
    r10 = t41;

    // 0x1822cb408: shr r10, cl
    r10 = t42;

    // 0x1822cb415: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4446;

    // 0x1822cb41c: mov r14, qword ptr [rbp - 0x28]
    r14 = v4720;

    // 0x1822cb424: xor r10, rdi
    r10 = t43;

    // 0x1822cb427: imul r10, rdx
    r10 = t44;

    // 0x1822cb42b: xor r10, r8
    r10 = t45;

    // 0x1822cb448: sete al
    rax = t46;

    // 0x1822cb44b: and eax, esi
    rax = t47;

    // 0x1822cb44d: mov r10, rax
    r10 = v5529;

    // 0x1822cb45e: mov rax, rcx
    rax = v5522;

    // 0x1822cb461: mov r8, rcx
    r8 = v5522;

    // 0x1822cb464: xor r8, rsi
    r8 = v5549;

    // 0x1822cb46b: mov rcx, r8
    rcx = v5562;

    // 0x1822cb472: mov rdx, r8
    rdx = v5562;

    // 0x1822cb486: mov r9, rax
    r9 = v5551;

    // 0x1822cb489: mov r11, rax
    r11 = v5551;

    // 0x1822cb48c: xor r9, rdi
    r9 = v5591;

    // 0x1822cb493: mov rcx, r9
    rcx = v5604;

    // 0x1822cb49a: mov rax, r9
    rax = v5604;

    // 0x1822cb4cc: mov rdi, r11
    rdi = v5595;

    // 0x1822cb4cf: xor rdi, rdx
    rdi = v5671;

    // 0x1822cb4d6: mov rcx, rdi
    rcx = v5682;

    // 0x1822cb4dd: mov r8, rdi
    r8 = v5682;

    // 0x1822cb4fe: imul r13, r10
    r13 = t48;

    // 0x1822cb505: mov r8, qword ptr [rbp - 0x18]
    r8 = v4273;

    // 0x1822cb51d: sub rdx, r13
    rdx = t49;

    // 0x1822cb520: imul rdx, rdi
    rdx = v5766;

    // 0x1822cb538: mov rdi, r11
    rdi = v5595;

    // 0x1822cb53b: xor rdi, rsi
    rdi = v5787;

    // 0x1822cb542: mov rcx, rdi
    rcx = v5809;

    // 0x1822cb549: mov r9, rdi
    r9 = v5809;

    // 0x1822cb550: shr r9, cl
    r9 = v5824;

    // 0x1822cb573: mov r10, rsi
    r10 = v5880;

    // 0x1822cb580: mov rdi, r11
    rdi = v5595;

    // 0x1822cb583: xor rdi, rsi
    rdi = v5884;

    // 0x1822cb58a: mov rcx, rdi
    rcx = v5895;

    // 0x1822cb591: mov r9, rdi
    r9 = v5895;

    // 0x1822cb5b0: add rdx, r13
    rdx = t50;

    // 0x1822cb5b3: sub r9, rdx
    r9 = t51;

    // 0x1822cb5c0: add r14, r9
    r14 = t52;

    // 0x1822cb5c7: add r14, rdx
    r14 = v5962;

    // 0x1822cb5ca: mov r11, r12
    r11 = v5358;

    // 0x1822cb5d0: mov r8, qword ptr [rbp - 0x70]
    r8 = v3677;

    // 0x1822cb5e1: sub rdx, r14
    rdx = t53;

    // 0x1822cb5eb: imul rdx, rax
    rdx = v6015;

    // 0x1822cb5f9: sub rax, r14
    rax = t54;

    // 0x1822cb5fc: sub rax, rdx
    rax = t55;

    // 0x1822cb609: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2943;

    // 0x1822cb610: mov rdi, r12
    rdi = v6060;

    // 0x1822cb613: xor rdi, rsi
    rdi = t56;

    // 0x1822cb616: imul rdi, rsi
    rdi = t57;

    // 0x1822cb61a: mov rcx, rdi
    rcx = v6071;

    // 0x1822cb61d: shr rcx, 0x3c
    rcx = t58;

    // 0x1822cb621: mov r15, rdi
    r15 = v6071;

    // 0x1822cb624: shr r15, 0x20
    r15 = t59;

    // 0x1822cb628: shr r15, cl
    r15 = t60;

    // 0x1822cb635: mov r10, r12
    r10 = v6060;

    // 0x1822cb638: mov r13, r12
    r13 = v6060;

    // 0x1822cb63b: xor r10, r9
    r10 = t61;

    // 0x1822cb63e: imul r10, r9
    r10 = t62;

    // 0x1822cb642: mov rcx, r10
    rcx = v6113;

    // 0x1822cb645: shr rcx, 0x3c
    rcx = t63;

    // 0x1822cb649: mov rbx, r10
    rbx = v6113;

    // 0x1822cb64c: shr rbx, 0x20
    rbx = t64;

    // 0x1822cb650: shr rbx, cl
    rbx = t65;

    // 0x1822cb653: xor r15, rdi
    r15 = t66;

    // 0x1822cb656: imul r15, rsi
    r15 = t67;

    // 0x1822cb65a: xor rbx, r10
    rbx = t68;

    // 0x1822cb65d: imul rbx, r9
    rbx = t69;

    // 0x1822cb661: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3639;

    // 0x1822cb668: mov r8, qword ptr [rbp - 0x80]
    r8 = v3658;

    // 0x1822cb681: xor rbx, r15
    rbx = t70;

    // 0x1822cb691: sete r12b
    r12 = t71;

    // 0x1822cb69f: mov rdi, r13
    rdi = v6104;

    // 0x1822cb6a2: xor rdi, rsi
    rdi = t72;

    // 0x1822cb6a5: imul rdi, rsi
    rdi = t73;

    // 0x1822cb6a9: mov rcx, rdi
    rcx = v6238;

    // 0x1822cb6ac: shr rcx, 0x3c
    rcx = t74;

    // 0x1822cb6b0: mov r9, rdi
    r9 = v6238;

    // 0x1822cb6b3: shr r9, 0x20
    r9 = t75;

    // 0x1822cb6b7: shr r9, cl
    r9 = t76;

    // 0x1822cb6c4: mov r10, qword ptr [rbp - 0x28]
    r10 = v5595;

    // 0x1822cb6c8: mov r11, qword ptr [rbp - 0x20]
    r11 = v4914;

    // 0x1822cb6d0: xor r9, rdi
    r9 = t77;

    // 0x1822cb6d3: imul r9, rsi
    r9 = t78;

    // 0x1822cb6d7: xor r9, r15
    r9 = t79;

    // 0x1822cb6e7: sete bl
    rbx = t80;

    // 0x1822cb6f7: mov rdi, r13
    rdi = v6104;

    // 0x1822cb6fa: xor rdi, rsi
    rdi = t81;

    // 0x1822cb6fd: imul rdi, rsi
    rdi = t82;

    // 0x1822cb701: mov rcx, rdi
    rcx = v6329;

    // 0x1822cb704: shr rcx, 0x3c
    rcx = t83;

    // 0x1822cb708: mov r9, rdi
    r9 = v6329;

    // 0x1822cb70b: shr r9, 0x20
    r9 = t84;

    // 0x1822cb70f: shr r9, cl
    r9 = t85;

    // 0x1822cb71c: mov r10, qword ptr [rbp - 0x58]
    r10 = v4976;

    // 0x1822cb728: xor r9, rdi
    r9 = t86;

    // 0x1822cb72b: imul r9, rsi
    r9 = t87;

    // 0x1822cb72f: xor r9, r15
    r9 = t88;

    // 0x1822cb73f: sete r10b
    r10 = t89;

    // 0x1822cb74d: mov r9, r13
    r9 = v6104;

    // 0x1822cb750: xor r9, rsi
    r9 = t90;

    // 0x1822cb753: imul r9, rsi
    r9 = t91;

    // 0x1822cb757: mov rcx, r9
    rcx = v6412;

    // 0x1822cb75a: shr rcx, 0x3c
    rcx = t92;

    // 0x1822cb75e: mov rdi, r9
    rdi = v6412;

    // 0x1822cb761: shr rdi, 0x20
    rdi = t93;

    // 0x1822cb765: shr rdi, cl
    rdi = t94;

    // 0x1822cb768: xor rdi, r9
    rdi = t95;

    // 0x1822cb76b: imul rdi, rsi
    rdi = t96;

    // 0x1822cb76f: xor rdi, r15
    rdi = t97;

    // 0x1822cb776: mov rcx, rdi
    rcx = v6452;

    // 0x1822cb779: sub rcx, r14
    rcx = t98;

    // 0x1822cb77c: sub rcx, rdx
    rcx = t99;

    // 0x1822cb77f: sub rcx, rax
    rcx = v6480;

    // 0x1822cb78c: add rsi, rcx
    rsi = t100;

    // 0x1822cb78f: add r14, qword ptr [rbp - 0xc8]
    r14 = t101;

    // 0x1822cb796: add r14, rdx
    r14 = t102;

    // 0x1822cb799: add r14, rax
    r14 = v6514;

    // 0x1822cb7a6: add rcx, r14
    rcx = t103;

    // 0x1822cb7a9: mov eax, ebx
    rax = t104;

    // 0x1822cb7ab: and al, r12b
    rax = t105;

    // 0x1822cb7ae: and al, r10b
    rax = t106;

    // 0x1822cb7b1: mov ebx, r10d
    rbx = t107;

    // 0x1822cb7b4: movzx eax, al
    rax = t108;

    // 0x1822cb7be: mov r8, rax
    r8 = v6564;

    // 0x1822cb7c1: add rcx, rsi
    rcx = v6532;

    // 0x1822cb7c4: mov rdi, rcx
    rdi = v6577;

    // 0x1822cb7d5: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3053;

    // 0x1822cb7dc: and rax, r11
    rax = t109;

    // 0x1822cb7df: add rax, rax
    rax = t110;

    // 0x1822cb7ec: add rcx, r11
    rcx = t111;

    // 0x1822cb7ef: mov rdx, rcx
    rdx = v6619;

    // 0x1822cb7f2: sub rcx, rax
    rcx = t112;

    // 0x1822cb7ff: mov r9, r11
    r9 = v6600;

    // 0x1822cb802: and r9, rsi
    r9 = t113;

    // 0x1822cb805: and rdx, rsi
    rdx = t114;

    // 0x1822cb808: mov rax, r11
    rax = v6600;

    // 0x1822cb80b: shr rax, 0x27
    rax = t115;

    // 0x1822cb80f: shr r11, 0x26
    r11 = t116;

    // 0x1822cb813: and r11d, 0x1e85e8b
    r11 = t117;

    // 0x1822cb81d: adc eax, 0
    rax = t118;

    // 0x1822cb820: and rcx, rsi
    rcx = t119;

    // 0x1822cb826: sbb eax, r11d
    rax = t120;

    // 0x1822cb833: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5071;

    // 0x1822cb83f: add eax, 0x1f42f45
    rax = t121;

    // 0x1822cb844: shl rax, 0x27
    rax = t122;

    // 0x1822cb848: or rax, rcx
    rax = t123;

    // 0x1822cb84b: mov r14, qword ptr [rbp - 0x18]
    r14 = v5926;

    // 0x1822cb84f: or r14, qword ptr [rbp - 0xe8]
    r14 = v5746;

    // 0x1822cb85a: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2863;

    // 0x1822cb864: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2805;

    // 0x1822cb868: sub rcx, rax
    rcx = t124;

    // 0x1822cb86b: mov r15, qword ptr [rbp - 0x38]
    r15 = v6191;

    // 0x1822cb86f: mov r9, r15
    r9 = v6799;

    // 0x1822cb872: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6023;

    // 0x1822cb876: or r9, rdi
    r9 = v6803;

    // 0x1822cb879: or r14, qword ptr [rbp - 0x10]
    r14 = t125;

    // 0x1822cb87d: or r9, r8
    r9 = v6805;

    // 0x1822cb884: mov r10, r14
    r10 = v6812;

    // 0x1822cb887: or r10, r9
    r10 = t126;

    // 0x1822cb88a: imul rcx, r10
    rcx = t127;

    // 0x1822cb892: add rcx, rax
    rcx = t128;

    // 0x1822cb899: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2897;

    // 0x1822cb8a0: sub rcx, rax
    rcx = t129;

    // 0x1822cb8a3: mov rdx, rcx
    rdx = v6882;

    // 0x1822cb8a6: imul rdx, r14
    rdx = t130;

    // 0x1822cb8b4: mov r13, qword ptr [rbp - 0x68]
    r13 = v4203;

    // 0x1822cb8bb: sub r9, rax
    r9 = t131;

    // 0x1822cb8be: sub r9, rdx
    r9 = t132;

    // 0x1822cb8cb: add r11, r9
    r11 = t133;

    // 0x1822cb8ce: add rax, rdx
    rax = t134;

    // 0x1822cb8d1: sub rcx, rdx
    rcx = t135;

    // 0x1822cb8d4: imul r11, rdi
    r11 = v6925;

    // 0x1822cb8d8: add rax, r11
    rax = t136;

    // 0x1822cb8db: sub rcx, r11
    rcx = t137;

    // 0x1822cb8de: mov rdx, r8
    rdx = v6575;

    // 0x1822cb8e5: or rdx, r15
    rdx = v6799;

    // 0x1822cb8f0: add rcx, rax
    rcx = v6953;

    // 0x1822cb8f3: mov rdi, rsi
    rdi = v6776;

    // 0x1822cb8fa: mov r11, qword ptr [rbp - 0x98]
    r11 = v2986;

    // 0x1822cb901: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2943;

    // 0x1822cb908: sub rcx, r11
    rcx = t138;

    // 0x1822cb90b: imul rcx, r10
    rcx = t139;

    // 0x1822cb90f: add rcx, r11
    rcx = t140;

    // 0x1822cb916: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3639;

    // 0x1822cb920: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3658;

    // 0x1822cb928: and r12b, bl
    r12 = t141;

    // 0x1822cb92b: and r12b, byte ptr [rbp - 1]
    r12 = t142;

    // 0x1822cb92f: movzx r10d, r12b
    r10 = t143;

    // 0x1822cb939: mov r12, qword ptr [rbp - 0x148]
    r12 = v2971;

    // 0x1822cb940: mov rbx, r12
    rbx = v7119;

    // 0x1822cb947: mov rsi, qword ptr [rbp - 0x150]
    rsi = v2958;

    // 0x1822cb94e: mov rax, rsi
    rax = v7127;

    // 0x1822cb954: mov rcx, rax
    rcx = v7131;

    // 0x1822cb957: mov r9, rdx
    r9 = v7132;

    // 0x1822cb95a: or r9, rbx
    r9 = v7123;

    // 0x1822cb97c: add rdx, rbx
    rdx = v7160;

    // 0x1822cb97f: add rdx, r9
    rdx = v7149;

    // 0x1822cb982: add rax, rsi
    rax = v7127;

    // 0x1822cb990: mov r12, rdi
    r12 = v7012;

    // 0x1822cb993: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3610;

    // 0x1822cb99a: add rcx, r11
    rcx = t144;

    // 0x1822cb9aa: or r9, qword ptr [rbp - 0x108]
    r9 = v3709;

    // 0x1822cb9b1: mov rax, rcx
    rax = v7222;

    // 0x1822cb9b4: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2865;

    // 0x1822cb9bb: sub rax, r11
    rax = t145;

    // 0x1822cb9be: or r9, r15
    r9 = v6799;

    // 0x1822cb9c1: or r9, r8
    r9 = v6575;

    // 0x1822cb9c8: add rax, qword ptr [rbp - 0x110]
    rax = v3732;

    // 0x1822cb9d3: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2999;

    // 0x1822cb9da: sub rcx, qword ptr [rbp - 0xf8]
    rcx = t146;

    // 0x1822cb9eb: add rax, rcx
    rax = t147;

    // 0x1822cb9ee: imul rax, qword ptr [rbp - 0x50]
    rax = t148;

    // 0x1822cb9f3: add rax, qword ptr [rbp - 0x90]
    rax = t149;

    // 0x1822cba01: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2897;

    // 0x1822cba08: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3012;

    // 0x1822cba0f: sub rsi, rdx
    rsi = t150;

    // 0x1822cba12: mov rax, qword ptr [rbp - 0x10]
    rax = v5529;

    // 0x1822cba16: imul rax, rsi
    rax = t151;

    // 0x1822cba20: sub rcx, rdx
    rcx = t152;

    // 0x1822cba23: add rdx, rax
    rdx = t153;

    // 0x1822cba26: sub rcx, rax
    rcx = t154;

    // 0x1822cba29: sub rsi, rax
    rsi = t155;

    // 0x1822cba2c: mov r13, qword ptr [rbp - 0x18]
    r13 = v6758;

    // 0x1822cba30: imul rcx, r13
    rcx = v7378;

    // 0x1822cba34: add rdx, rcx
    rdx = t156;

    // 0x1822cba37: mov rax, rsi
    rax = v7386;

    // 0x1822cba3a: sub rax, rcx
    rax = t157;

    // 0x1822cba3d: imul rax, qword ptr [rbp - 0x60]
    rax = v7410;

    // 0x1822cba42: add rax, rdx
    rax = t158;

    // 0x1822cba4c: mov rbx, qword ptr [rbp - 0x158]
    rbx = v3040;

    // 0x1822cba53: mov rsi, rbx
    rsi = v7441;

    // 0x1822cba5a: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3027;

    // 0x1822cba61: mov rax, rdi
    rax = v7449;

    // 0x1822cba67: mov rcx, rax
    rcx = v7453;

    // 0x1822cba6a: mov r8, rdx
    r8 = v7454;

    // 0x1822cba6d: or r8, rsi
    r8 = v7445;

    // 0x1822cba8f: add rdx, rsi
    rdx = v7482;

    // 0x1822cba92: add rdx, r8
    rdx = v7471;

    // 0x1822cba95: add rax, rdi
    rax = v7449;

    // 0x1822cbab5: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4203;

    // 0x1822cbac9: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3053;

    // 0x1822cbad0: lea rax, [rcx + rbx]
    rax = t159;

    // 0x1822cbad4: imul rax, qword ptr [rbp - 0x10]
    rax = t160;

    // 0x1822cbad9: sub rcx, rax
    rcx = t161;

    // 0x1822cbadc: add rax, rdx
    rax = t162;

    // 0x1822cbaec: mov rsi, r11
    rsi = v7252;

    // 0x1822cbaef: sub rsi, rax
    rsi = t163;

    // 0x1822cbaf2: add rsi, rdx
    rsi = t164;

    // 0x1822cbaf5: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5595;

    // 0x1822cbaf9: add rdx, rcx
    rdx = v7569;

    // 0x1822cbafc: imul rdx, r13
    rdx = v7614;

    // 0x1822cbb00: sub rsi, rdx
    rsi = t165;

    // 0x1822cbb0d: add r8, rsi
    r8 = t166;

    // 0x1822cbb1a: imul rsi, rbx
    rsi = t167;

    // 0x1822cbb1e: add rsi, rcx
    rsi = t168;

    // 0x1822cbb21: sub rsi, rdx
    rsi = t169;

    // 0x1822cbb24: add rax, rdx
    rax = t170;

    // 0x1822cbb27: mov r15, qword ptr [rbp - 0x30]
    r15 = v6023;

    // 0x1822cbb2b: imul r8, r15
    r8 = v7636;

    // 0x1822cbb2f: sub rsi, r8
    rsi = t171;

    // 0x1822cbb32: add rax, r8
    rax = t172;

    // 0x1822cbb3f: add rcx, rax
    rcx = t173;

    // 0x1822cbb42: mov r11, qword ptr [rbp - 0x40]
    r11 = v6982;

    // 0x1822cbb4a: add rcx, rsi
    rcx = v7698;

    // 0x1822cbb62: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3066;

    // 0x1822cbb69: sub rdx, rax
    rdx = t174;

    // 0x1822cbb76: add rcx, rdx
    rcx = t175;

    // 0x1822cbb8a: add rsi, rcx
    rsi = v7760;

    // 0x1822cbb8d: mov r9, qword ptr [rbp - 0x170]
    r9 = v3092;

    // 0x1822cbb94: mov r8, r9
    r8 = v7782;

    // 0x1822cbb9b: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3079;

    // 0x1822cbba2: mov rax, rbx
    rax = v7790;

    // 0x1822cbba8: mov rcx, rax
    rcx = v7794;

    // 0x1822cbbab: mov rdi, rdx
    rdi = v7795;

    // 0x1822cbbae: or rdi, r8
    rdi = v7786;

    // 0x1822cbbd0: add rdx, r8
    rdx = v7823;

    // 0x1822cbbd3: add rdx, rdi
    rdx = v7812;

    // 0x1822cbbd6: add rax, rbx
    rax = v7790;

    // 0x1822cbbf4: mov rax, qword ptr [rbp - 0xc0]
    rax = v3105;

    // 0x1822cbc0f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4233;

    // 0x1822cbc1d: imul r14, rax
    r14 = t176;

    // 0x1822cbc21: sub rcx, r14
    rcx = t177;

    // 0x1822cbc24: add rcx, qword ptr [rbp - 0x28]
    rcx = v7926;

    // 0x1822cbc28: sub rax, r14
    rax = t178;

    // 0x1822cbc2b: add r14, qword ptr [rbp - 0x128]
    r14 = t179;

    // 0x1822cbc32: imul rcx, r15
    rcx = v7934;

    // 0x1822cbc36: sub rax, rcx
    rax = t180;

    // 0x1822cbc39: add r14, rcx
    r14 = t181;

    // 0x1822cbc40: add r14, rax
    r14 = v7970;

    // 0x1822cbc55: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v2792;

    // 0x1822cbc64: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6452;

    // 0x1822cbc68: add rdx, rsi
    rdx = t182;

    // 0x1822cbc6b: sub rdx, rax
    rdx = v8019;

    // 0x1822cbc78: add rcx, rdx
    rcx = t183;

    // 0x1822cbc8a: add rdx, rax
    rdx = v8049;

    // 0x1822cbc8d: add rdx, rcx
    rdx = v8051;

    // 0x1822cbca5: add rax, qword ptr [rbp - 0xf0]
    rax = t184;

    // 0x1822cbcbe: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5529;

    // 0x1822cbcc2: imul rax, rdx
    rax = t185;

    // 0x1822cbcd0: imul rcx, rdx
    rcx = t186;

    // 0x1822cbcde: add rdx, rcx
    rdx = t187;

    // 0x1822cbce1: imul rdx, r13
    rdx = v8123;

    // 0x1822cbce5: sub rcx, rdx
    rcx = t188;

    // 0x1822cbcf2: add rsi, rcx
    rsi = t189;

    // 0x1822cbcf5: imul rsi, r15
    rsi = v8145;

    // 0x1822cbcf9: sub rcx, rsi
    rcx = t190;

    // 0x1822cbd06: add rdi, rcx
    rdi = t191;

    // 0x1822cbd0d: add rax, qword ptr [rbp - 0xb8]
    rax = t192;

    // 0x1822cbd14: add rax, rdx
    rax = t193;

    // 0x1822cbd17: add rax, rsi
    rax = t194;

    // 0x1822cbd1a: add rax, rdi
    rax = v8195;

    // 0x1822cbd27: add rcx, rax
    rcx = t195;

    // 0x1822cbd2a: add rcx, qword ptr [rbp - 0x58]
    rcx = t196;

    // 0x1822cbd35: pop rbp
    rbp = v2057;

    // 0x1822228c1: mov rsp, r12
    rsp = v7218;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6861;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v7004;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v7041;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7280;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a24e: mov r10, qword ptr [rsp + 0x98]
    r10 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v7323;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a29b: mov r11, qword ptr [rsp + 0x118]
    r11 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v7422;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7712;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7774;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7982;

    // 0x1822228d1: call r15
    rsp = 0x7fff001feff8;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t204;
    *(uint8_t*)0x7fff001fee6e = t205;
    *(uint8_t*)0x7fff001fee6d = t206;
    *(uint8_t*)0x7fff001fee6c = t207;
    *(uint8_t*)0x7fff001fee6b = t208;
    *(uint8_t*)0x7fff001fee6a = t209;
    *(uint8_t*)0x7fff001fee69 = t210;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t211;
    *(uint8_t*)0x7fff001fee76 = t212;
    *(uint8_t*)0x7fff001fee75 = t213;
    *(uint8_t*)0x7fff001fee74 = t214;
    *(uint8_t*)0x7fff001fee73 = t215;
    *(uint8_t*)0x7fff001fee72 = t216;
    *(uint8_t*)0x7fff001fee71 = t217;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t218;
    *(uint8_t*)0x7fff001fee7e = t219;
    *(uint8_t*)0x7fff001fee7d = t220;
    *(uint8_t*)0x7fff001fee7c = t221;
    *(uint8_t*)0x7fff001fee7b = t222;
    *(uint8_t*)0x7fff001fee7a = t223;
    *(uint8_t*)0x7fff001fee79 = t224;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t225;
    *(uint8_t*)0x7fff001fee96 = t226;
    *(uint8_t*)0x7fff001fee95 = t227;
    *(uint8_t*)0x7fff001fee94 = t228;
    *(uint8_t*)0x7fff001fee93 = t229;
    *(uint8_t*)0x7fff001fee92 = t230;
    *(uint8_t*)0x7fff001fee91 = t231;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t232;
    *(uint8_t*)0x7fff001feeae = t233;
    *(uint8_t*)0x7fff001feead = t234;
    *(uint8_t*)0x7fff001feeac = t235;
    *(uint8_t*)0x7fff001feeab = t236;
    *(uint8_t*)0x7fff001feeaa = t237;
    *(uint8_t*)0x7fff001feea9 = t238;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t239;
    *(uint8_t*)0x7fff001fef1e = t240;
    *(uint8_t*)0x7fff001fef1d = t241;
    *(uint8_t*)0x7fff001fef1c = t242;
    *(uint8_t*)0x7fff001fef1b = t243;
    *(uint8_t*)0x7fff001fef1a = t244;
    *(uint8_t*)0x7fff001fef19 = t245;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t246;
    *(uint8_t*)0x7fff001fef5e = t247;
    *(uint8_t*)0x7fff001fef5d = t248;
    *(uint8_t*)0x7fff001fef5c = t249;
    *(uint8_t*)0x7fff001fef5b = t250;
    *(uint8_t*)0x7fff001fef5a = t251;
    *(uint8_t*)0x7fff001fef59 = t252;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t253;
    *(uint8_t*)0x7fff001fef76 = t254;
    *(uint8_t*)0x7fff001fef75 = t255;
    *(uint8_t*)0x7fff001fef74 = t256;
    *(uint8_t*)0x7fff001fef73 = t257;
    *(uint8_t*)0x7fff001fef72 = t258;
    *(uint8_t*)0x7fff001fef71 = t259;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t260;
    *(uint8_t*)0x7fff001fefa6 = t261;
    *(uint8_t*)0x7fff001fefa5 = t262;
    *(uint8_t*)0x7fff001fefa4 = t263;
    *(uint8_t*)0x7fff001fefa3 = t264;
    *(uint8_t*)0x7fff001fefa2 = t265;
    *(uint8_t*)0x7fff001fefa1 = t266;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t267;
    *(uint8_t*)0x7fff001fefae = t268;
    *(uint8_t*)0x7fff001fefad = t269;
    *(uint8_t*)0x7fff001fefac = t270;
    *(uint8_t*)0x7fff001fefab = t271;
    *(uint8_t*)0x7fff001fefaa = t272;
    *(uint8_t*)0x7fff001fefa9 = t273;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t197;
    *(uint8_t*)0x7fff001fee26 = t198;
    *(uint8_t*)0x7fff001fee25 = t199;
    *(uint8_t*)0x7fff001fee24 = t200;
    *(uint8_t*)0x7fff001fee23 = t201;
    *(uint8_t*)0x7fff001fee22 = t202;
    *(uint8_t*)0x7fff001fee21 = t203;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221b5dc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18224962e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18224963f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822caae4: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822caaf3: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x1f;
    *(uint8_t*)0x7fff001fed6e = 0x1b;
    *(uint8_t*)0x7fff001fed6d = 0xeb;
    *(uint8_t*)0x7fff001fed6c = 0x80;
    *(uint8_t*)0x7fff001fed6b = 0xd5;
    *(uint8_t*)0x7fff001fed6a = 0xa7;
    *(uint8_t*)0x7fff001fed69 = 0x47;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1822caaff: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t274;
    *(uint8_t*)0x7fff001fedf6 = t275;
    *(uint8_t*)0x7fff001fedf5 = t276;
    *(uint8_t*)0x7fff001fedf4 = t277;
    *(uint8_t*)0x7fff001fedf3 = t278;
    *(uint8_t*)0x7fff001fedf2 = t279;
    *(uint8_t*)0x7fff001fedf1 = t280;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x1822cab08: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x1822cab32: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x41919cd9697fd28e;

    // 0x1822cab64: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t281;
    *(uint8_t*)0x7fff001fedae = t282;
    *(uint8_t*)0x7fff001fedad = t283;
    *(uint8_t*)0x7fff001fedac = t284;
    *(uint8_t*)0x7fff001fedab = t285;
    *(uint8_t*)0x7fff001fedaa = t286;
    *(uint8_t*)0x7fff001feda9 = t287;
    *(uint64_t*)0x7fff001feda8 = v2897;

    // 0x1822cab78: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v2863;

    // 0x1822cab83: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t288;
    *(uint8_t*)0x7fff001fed8e = t289;
    *(uint8_t*)0x7fff001fed8d = t290;
    *(uint8_t*)0x7fff001fed8c = t291;
    *(uint8_t*)0x7fff001fed8b = t292;
    *(uint8_t*)0x7fff001fed8a = t293;
    *(uint8_t*)0x7fff001fed89 = t294;
    *(uint64_t*)0x7fff001fed88 = v2943;

    // 0x1822cab92: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2958;

    // 0x1822cab9d: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v2971;

    // 0x1822cabac: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t295;
    *(uint8_t*)0x7fff001fed9e = t296;
    *(uint8_t*)0x7fff001fed9d = t297;
    *(uint8_t*)0x7fff001fed9c = t298;
    *(uint8_t*)0x7fff001fed9b = t299;
    *(uint8_t*)0x7fff001fed9a = t300;
    *(uint8_t*)0x7fff001fed99 = t301;
    *(uint64_t*)0x7fff001fed98 = v2986;

    // 0x1822cabba: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t302;
    *(uint8_t*)0x7fff001fecfe = t303;
    *(uint8_t*)0x7fff001fecfd = t304;
    *(uint8_t*)0x7fff001fecfc = t305;
    *(uint8_t*)0x7fff001fecfb = t306;
    *(uint8_t*)0x7fff001fecfa = t307;
    *(uint8_t*)0x7fff001fecf9 = t308;
    *(uint64_t*)0x7fff001fecf8 = v2999;

    // 0x1822cabc8: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = t309;
    *(uint8_t*)0x7fff001fecf6 = t310;
    *(uint8_t*)0x7fff001fecf5 = t311;
    *(uint8_t*)0x7fff001fecf4 = t312;
    *(uint8_t*)0x7fff001fecf3 = t313;
    *(uint8_t*)0x7fff001fecf2 = t314;
    *(uint8_t*)0x7fff001fecf1 = t315;
    *(uint64_t*)0x7fff001fecf0 = v3012;

    // 0x1822cabdd: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3027;

    // 0x1822cabeb: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3040;

    // 0x1822cabf9: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t316;
    *(uint8_t*)0x7fff001fed86 = t317;
    *(uint8_t*)0x7fff001fed85 = t318;
    *(uint8_t*)0x7fff001fed84 = t319;
    *(uint8_t*)0x7fff001fed83 = t320;
    *(uint8_t*)0x7fff001fed82 = t321;
    *(uint8_t*)0x7fff001fed81 = t322;
    *(uint64_t*)0x7fff001fed80 = v3053;

    // 0x1822cac07: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t323;
    *(uint8_t*)0x7fff001fecce = t324;
    *(uint8_t*)0x7fff001feccd = t325;
    *(uint8_t*)0x7fff001feccc = t326;
    *(uint8_t*)0x7fff001feccb = t327;
    *(uint8_t*)0x7fff001fecca = t328;
    *(uint8_t*)0x7fff001fecc9 = t329;
    *(uint64_t*)0x7fff001fecc8 = v3066;

    // 0x1822cac15: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3079;

    // 0x1822cac23: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3092;

    // 0x1822cac31: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3105;

    // 0x1822cac3f: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x1;
    *(uint8_t*)0x7fff001fed7b = 0x7f;
    *(uint8_t*)0x7fff001fed7a = 0xff;
    *(uint8_t*)0x7fff001fed79 = 0xbd;
    *(uint64_t*)0x7fff001fed78 = v3118;

    // 0x1822cac50: mov qword ptr [r9 + rsi], rcx
    *(uint8_t*)0x7fff001fed57 = t330;
    *(uint8_t*)0x7fff001fed56 = t331;
    *(uint8_t*)0x7fff001fed55 = t332;
    *(uint8_t*)0x7fff001fed54 = t333;
    *(uint8_t*)0x7fff001fed53 = t334;
    *(uint8_t*)0x7fff001fed52 = t335;
    *(uint8_t*)0x7fff001fed51 = t336;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x1822cac88: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001fed57 = t337;
    *(uint8_t*)0x7fff001fed56 = t338;
    *(uint8_t*)0x7fff001fed55 = t339;
    *(uint8_t*)0x7fff001fed54 = t340;
    *(uint8_t*)0x7fff001fed53 = t341;
    *(uint8_t*)0x7fff001fed52 = t342;
    *(uint8_t*)0x7fff001fed51 = t343;
    *(uint64_t*)0x7fff001fed50 = v2984;

    // 0x1822cacc0: mov qword ptr [rsi + rcx], rax
    *(uint8_t*)0x7fff001fed57 = t288;
    *(uint8_t*)0x7fff001fed56 = t289;
    *(uint8_t*)0x7fff001fed55 = t290;
    *(uint8_t*)0x7fff001fed54 = t291;
    *(uint8_t*)0x7fff001fed53 = t292;
    *(uint8_t*)0x7fff001fed52 = t293;
    *(uint8_t*)0x7fff001fed51 = t294;
    *(uint64_t*)0x7fff001fed50 = v2943;

    // 0x1822cacfc: mov qword ptr [rsi + rcx], rax
    *(uint64_t*)0x7fff001fed50 = v3319;

    // 0x1822cad34: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fed57 = t309;
    *(uint8_t*)0x7fff001fed56 = t310;
    *(uint8_t*)0x7fff001fed55 = t311;
    *(uint8_t*)0x7fff001fed54 = t312;
    *(uint8_t*)0x7fff001fed53 = t313;
    *(uint8_t*)0x7fff001fed52 = t314;
    *(uint8_t*)0x7fff001fed51 = t315;
    *(uint64_t*)0x7fff001fed50 = v3012;

    // 0x1822cad6c: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed57 = t302;
    *(uint8_t*)0x7fff001fed56 = t303;
    *(uint8_t*)0x7fff001fed55 = t304;
    *(uint8_t*)0x7fff001fed54 = t305;
    *(uint8_t*)0x7fff001fed53 = t306;
    *(uint8_t*)0x7fff001fed52 = t307;
    *(uint8_t*)0x7fff001fed51 = t308;
    *(uint64_t*)0x7fff001fed50 = v2999;

    // 0x1822cada4: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fed57 = t344;
    *(uint8_t*)0x7fff001fed56 = t345;
    *(uint8_t*)0x7fff001fed55 = t346;
    *(uint8_t*)0x7fff001fed54 = t347;
    *(uint8_t*)0x7fff001fed53 = t348;
    *(uint8_t*)0x7fff001fed52 = t349;
    *(uint8_t*)0x7fff001fed51 = t350;
    *(uint64_t*)0x7fff001fed50 = v3025;

    // 0x1822cade0: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fed57 = t351;
    *(uint8_t*)0x7fff001fed56 = t352;
    *(uint8_t*)0x7fff001fed55 = t353;
    *(uint8_t*)0x7fff001fed54 = t354;
    *(uint8_t*)0x7fff001fed53 = t355;
    *(uint8_t*)0x7fff001fed52 = t356;
    *(uint8_t*)0x7fff001fed51 = t357;
    *(uint64_t*)0x7fff001fed50 = v3569;

    // 0x1822cae16: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0xff;
    *(uint8_t*)0x7fff001fed36 = 0xff;
    *(uint8_t*)0x7fff001fed35 = 0xff;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0xff;
    *(uint8_t*)0x7fff001fed32 = 0xff;
    *(uint8_t*)0x7fff001fed31 = 0xff;
    *(uint64_t*)0x7fff001fed30 = v3610;

    // 0x1822cae30: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xfede2bcb612c1492;

    // 0x1822cae44: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1cda73a4a2f320b2;

    // 0x1822cae4e: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3677;

    // 0x1822cae5f: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x1cda73a4a2f320b1;

    // 0x1822cae66: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3709;

    // 0x1822cae7d: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v3732;

    // 0x1822cae87: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3658;

    // 0x1822caea8: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint8_t*)0x7fff001ff088 = 0x30;
    *(uint32_t*)0x7fff001ff088 = 0x30;

    // 0x1822caedd: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v3751;

    // 0x1822caeee: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint8_t*)0x7fff001ff098 = 0x0;
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x0;
    *(uint8_t*)0x7fff001ff094 = 0x0;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x0;
    *(uint8_t*)0x7fff001ff091 = 0x0;
    *(uint128_t*)0x7fff001ff090 = 0x0;

    // 0x1822caf14: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3639;

    // 0x1822caf44: mov dword ptr [rdx + rax], ecx
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint8_t*)0x7fff001ff0a0 = 0x0;
    *(uint32_t*)0x7fff001ff0a0 = 0x0;

    // 0x1822cafcc: movups xmmword ptr [rcx + rax], xmm0
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint8_t*)0x7fff001ff0b0 = 0x0;
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint128_t*)0x7fff001ff0a8 = 0x0;

    // 0x1822cb007: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x8d;
    *(uint8_t*)0x7fff001fed06 = 0x4a;
    *(uint8_t*)0x7fff001fed05 = 0x73;
    *(uint8_t*)0x7fff001fed04 = 0xa9;
    *(uint8_t*)0x7fff001fed03 = 0x91;
    *(uint8_t*)0x7fff001fed02 = 0x37;
    *(uint8_t*)0x7fff001fed01 = 0xb;
    *(uint64_t*)0x7fff001fed00 = v4233;

    // 0x1822cb011: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x12;
    *(uint8_t*)0x7fff001fed16 = 0x7;
    *(uint8_t*)0x7fff001fed15 = 0xc2;
    *(uint8_t*)0x7fff001fed14 = 0xcc;
    *(uint8_t*)0x7fff001fed13 = 0xe4;
    *(uint8_t*)0x7fff001fed12 = 0x56;
    *(uint8_t*)0x7fff001fed11 = 0x93;
    *(uint64_t*)0x7fff001fed10 = v4252;

    // 0x1822cb030: mov qword ptr [rax + rdx], rcx
    *(uint64_t*)0x7fff001fed50 = v4214;

    // 0x1822cb037: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x72;
    *(uint8_t*)0x7fff001fed0e = 0xb6;
    *(uint8_t*)0x7fff001fed0d = 0xc;
    *(uint8_t*)0x7fff001fed0c = 0x55;
    *(uint8_t*)0x7fff001fed0b = 0x6e;
    *(uint8_t*)0x7fff001fed0a = 0xe8;
    *(uint8_t*)0x7fff001fed09 = 0xe4;
    *(uint64_t*)0x7fff001fed08 = v4281;

    // 0x1822cb07a: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fed50 = v4300;

    // 0x1822cb0b5: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x1b;
    *(uint8_t*)0x7fff001fed3e = 0x3;
    *(uint8_t*)0x7fff001fed3d = 0xf7;
    *(uint8_t*)0x7fff001fed3c = 0x77;
    *(uint8_t*)0x7fff001fed3b = 0x21;
    *(uint8_t*)0x7fff001fed3a = 0xc2;
    *(uint8_t*)0x7fff001fed39 = 0x1f;
    *(uint64_t*)0x7fff001fed38 = v4426;

    // 0x1822cb0d3: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001fed50 = v4446;

    // 0x1822cb0da: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x84;
    *(uint8_t*)0x7fff001feda6 = 0xae;
    *(uint8_t*)0x7fff001feda5 = 0xf3;
    *(uint8_t*)0x7fff001feda4 = 0xa9;
    *(uint8_t*)0x7fff001feda3 = 0x71;
    *(uint8_t*)0x7fff001feda2 = 0x29;
    *(uint8_t*)0x7fff001feda1 = 0xe;
    *(uint64_t*)0x7fff001feda0 = v4446;

    // 0x1822cb115: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed50 = v4467;

    // 0x1822cb126: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4544;

    // 0x1822cb13b: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4572;

    // 0x1822cb183: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4643;

    // 0x1822cb197: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0xd9;
    *(uint8_t*)0x7fff001fedce = 0x54;
    *(uint8_t*)0x7fff001fedcd = 0x5e;
    *(uint8_t*)0x7fff001fedcc = 0x9f;
    *(uint8_t*)0x7fff001fedcb = 0x2b;
    *(uint8_t*)0x7fff001fedca = 0xee;
    *(uint8_t*)0x7fff001fedc9 = 0x37;
    *(uint64_t*)0x7fff001fedc8 = v4203;

    // 0x1822cb1b5: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4720;

    // 0x1822cb215: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v4273;

    // 0x1822cb254: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4914;

    // 0x1822cb262: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2865;

    // 0x1822cb273: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v4976;

    // 0x1822cb2bb: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v5071;

    // 0x1822cb3ae: mov dword ptr [rbp - 0x48], esi
    *(uint32_t*)0x7fff001fede8 = 0x11000000;

    // 0x1822cb3c3: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x2;

    // 0x1822cb3c9: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t358;
    *(uint8_t*)0x7fff001fed46 = t359;
    *(uint8_t*)0x7fff001fed45 = t360;
    *(uint8_t*)0x7fff001fed44 = t361;
    *(uint8_t*)0x7fff001fed43 = t362;
    *(uint8_t*)0x7fff001fed42 = t363;
    *(uint8_t*)0x7fff001fed41 = t364;
    *(uint64_t*)0x7fff001fed40 = v5382;

    // 0x1822cb420: mov qword ptr [rcx + r14], rbx
    *(uint64_t*)0x7fff001fed50 = v5468;

    // 0x1822cb438: cmp r10, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x1822cb43b: mov qword ptr [rax + r9], rbx
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0xae;
    *(uint8_t*)0x7fff001fed55 = 0xf3;
    *(uint8_t*)0x7fff001fed54 = 0xa9;
    *(uint8_t*)0x7fff001fed53 = 0x71;
    *(uint8_t*)0x7fff001fed52 = 0x29;
    *(uint8_t*)0x7fff001fed51 = 0xe;
    *(uint64_t*)0x7fff001fed50 = v5468;

    // 0x1822cb44b: and eax, esi
    *(bytes<0>*)<sym> = t366;

    // 0x1822cb450: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t367;
    *(uint8_t*)0x7fff001fee26 = t368;
    *(uint8_t*)0x7fff001fee25 = t369;
    *(uint8_t*)0x7fff001fee24 = t370;
    *(uint8_t*)0x7fff001fee23 = t371;
    *(uint8_t*)0x7fff001fee22 = t372;
    *(uint8_t*)0x7fff001fee21 = t373;
    *(uint64_t*)0x7fff001fee20 = v5529;

    // 0x1822cb50c: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v5746;

    // 0x1822cb534: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5595;

    // 0x1822cb56c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x2524faf26e0b3880;

    // 0x1822cb5a2: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5926;

    // 0x1822cb5e7: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6023;

    // 0x1822cb679: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6191;

    // 0x1822cb68e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x1822cb6cc: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v6269;

    // 0x1822cb6e4: cmp r9, rcx
    *(bytes<0>*)<sym> = t375;

    // 0x1822cb6ea: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = t376;
    *(uint8_t*)0x7fff001fee2f = t376;

    // 0x1822cb724: mov dword ptr [rcx + r10], r11d
    *(uint8_t*)0x7fff001ff02b = 0x11;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x11000000;

    // 0x1822cb73c: cmp r9, rcx
    *(bytes<0>*)<sym> = t377;

    // 0x1822cb772: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t378;
    *(uint8_t*)0x7fff001fee16 = t379;
    *(uint8_t*)0x7fff001fee15 = t380;
    *(uint8_t*)0x7fff001fee14 = t381;
    *(uint8_t*)0x7fff001fee13 = t382;
    *(uint8_t*)0x7fff001fee12 = t383;
    *(uint8_t*)0x7fff001fee11 = t384;
    *(uint64_t*)0x7fff001fee10 = v6452;

    // 0x1822cb7a9: mov eax, ebx
    *(bytes<0>*)<sym> = t385;

    // 0x1822cb7b1: mov ebx, r10d
    *(bytes<0>*)<sym> = t386;

    // 0x1822cb7b4: movzx eax, al
    *(bytes<0>*)<sym> = t387;
    *(bytes<0>*)<sym> = t388;

    // 0x1822cb7c7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t389;
    *(uint8_t*)0x7fff001fedde = t390;
    *(uint8_t*)0x7fff001feddd = t391;
    *(uint8_t*)0x7fff001feddc = t392;
    *(uint8_t*)0x7fff001feddb = t393;
    *(uint8_t*)0x7fff001fedda = t394;
    *(uint8_t*)0x7fff001fedd9 = t395;
    *(uint64_t*)0x7fff001fedd8 = v6577;

    // 0x1822cb813: and r11d, 0x1e85e8b
    *(bytes<0>*)<sym> = t396;

    // 0x1822cb81a: cmp rdx, r9
    *(bytes<0>*)<sym> = t397;

    // 0x1822cb81d: adc eax, 0
    *(bytes<0>*)<sym> = t398;

    // 0x1822cb823: cmp rdx, rcx
    *(bytes<0>*)<sym> = t399;

    // 0x1822cb826: sbb eax, r11d
    *(bytes<0>*)<sym> = t400;

    // 0x1822cb83b: mov dword ptr [rdx + rsi], r9d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x2;
    *(uint32_t*)0x7fff001ff020 = 0x2;

    // 0x1822cb83f: add eax, 0x1f42f45
    *(bytes<0>*)<sym> = t401;

    // 0x1822cb856: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6758;

    // 0x1822cb861: mov qword ptr [rsi], rdi
    *(uint8_t*)0x7fff001fee47 = t402;
    *(uint8_t*)0x7fff001fee46 = t403;
    *(uint8_t*)0x7fff001fee45 = t404;
    *(uint8_t*)0x7fff001fee44 = t405;
    *(uint8_t*)0x7fff001fee43 = t406;
    *(uint8_t*)0x7fff001fee42 = t407;
    *(uint8_t*)0x7fff001fee41 = t408;
    *(uint64_t*)0x7fff001fee40 = v6585;

    // 0x1822cb880: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6819;

    // 0x1822cb88e: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t409;
    *(uint8_t*)0x7fff001fede6 = t410;
    *(uint8_t*)0x7fff001fede5 = t411;
    *(uint8_t*)0x7fff001fede4 = t412;
    *(uint8_t*)0x7fff001fede3 = t413;
    *(uint8_t*)0x7fff001fede2 = t414;
    *(uint8_t*)0x7fff001fede1 = t415;
    *(uint64_t*)0x7fff001fede0 = v6839;

    // 0x1822cb895: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v6861;

    // 0x1822cb8e1: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6575;

    // 0x1822cb8e8: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6982;

    // 0x1822cb8f6: mov qword ptr [rsi + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
    *(uint64_t*)0x7fff001fee70 = v7004;

    // 0x1822cb912: mov qword ptr [rsi + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t430;
    *(uint8_t*)0x7fff001fee7e = t431;
    *(uint8_t*)0x7fff001fee7d = t432;
    *(uint8_t*)0x7fff001fee7c = t433;
    *(uint8_t*)0x7fff001fee7b = t434;
    *(uint8_t*)0x7fff001fee7a = t435;
    *(uint8_t*)0x7fff001fee79 = t436;
    *(uint64_t*)0x7fff001fee78 = v7041;

    // 0x1822cb92f: movzx r10d, r12b
    *(bytes<0>*)<sym> = t437;
    *(bytes<0>*)<sym> = t438;

    // 0x1822cb988: mov qword ptr [rdi + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint64_t*)0x7fff001fee88 = v7188;

    // 0x1822cb98c: mov qword ptr [rdi + 0x40], rax
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint64_t*)0x7fff001fee80 = v7180;

    // 0x1822cb9cf: mov qword ptr [rdi + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x7f;
    *(uint8_t*)0x7fff001feeac = 0xff;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x1f;
    *(uint8_t*)0x7fff001feea9 = 0xf0;
    *(uint64_t*)0x7fff001feea8 = v7280;

    // 0x1822cb9fa: mov qword ptr [rdi + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t439;
    *(uint8_t*)0x7fff001fef1e = t440;
    *(uint8_t*)0x7fff001fef1d = t441;
    *(uint8_t*)0x7fff001fef1c = t442;
    *(uint8_t*)0x7fff001fef1b = t443;
    *(uint8_t*)0x7fff001fef1a = t444;
    *(uint8_t*)0x7fff001fef19 = t445;
    *(uint64_t*)0x7fff001fef18 = v7323;

    // 0x1822cba45: mov qword ptr [rdi + 0x118], rax
    *(uint8_t*)0x7fff001fef5f = t446;
    *(uint8_t*)0x7fff001fef5e = t447;
    *(uint8_t*)0x7fff001fef5d = t448;
    *(uint8_t*)0x7fff001fef5c = t449;
    *(uint8_t*)0x7fff001fef5b = t450;
    *(uint8_t*)0x7fff001fef5a = t451;
    *(uint8_t*)0x7fff001fef59 = t452;
    *(uint64_t*)0x7fff001fef58 = v7422;

    // 0x1822cba9b: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7510;

    // 0x1822cbaa3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v7502;

    // 0x1822cbb4d: mov qword ptr [r12 + 0x160], rcx
    *(uint8_t*)0x7fff001fefa7 = t453;
    *(uint8_t*)0x7fff001fefa6 = t454;
    *(uint8_t*)0x7fff001fefa5 = t455;
    *(uint8_t*)0x7fff001fefa4 = t456;
    *(uint8_t*)0x7fff001fefa3 = t457;
    *(uint8_t*)0x7fff001fefa2 = t458;
    *(uint8_t*)0x7fff001fefa1 = t459;
    *(uint64_t*)0x7fff001fefa0 = v7712;

    // 0x1822cbbdc: mov qword ptr [r12 + 0x168], rsi
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v7774;

    // 0x1822cbbe4: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v7851;

    // 0x1822cbbec: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7843;

    // 0x1822cbc43: mov qword ptr [r12 + 0x188], r14
    *(uint8_t*)0x7fff001fefcf = t460;
    *(uint8_t*)0x7fff001fefce = t461;
    *(uint8_t*)0x7fff001fefcd = t462;
    *(uint8_t*)0x7fff001fefcc = t463;
    *(uint8_t*)0x7fff001fefcb = t464;
    *(uint8_t*)0x7fff001fefca = t465;
    *(uint8_t*)0x7fff001fefc9 = t466;
    *(uint64_t*)0x7fff001fefc8 = v7982;

    // 0x1822cbc90: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x61;
    *(uint8_t*)0x7fff001fefde = 0xff;
    *(uint8_t*)0x7fff001fefdd = 0x64;
    *(uint8_t*)0x7fff001fefdc = 0x71;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x9a;
    *(uint8_t*)0x7fff001fefd9 = 0x2e;
    *(uint64_t*)0x7fff001fefd8 = v8059;

    // 0x1822cbcac: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t467;
    *(uint8_t*)0x7fff001fefe6 = t468;
    *(uint8_t*)0x7fff001fefe5 = t469;
    *(uint8_t*)0x7fff001fefe4 = t470;
    *(uint8_t*)0x7fff001fefe3 = t471;
    *(uint8_t*)0x7fff001fefe2 = t472;
    *(uint8_t*)0x7fff001fefe1 = t473;
    *(uint64_t*)0x7fff001fefe0 = v8088;

    // 0x1822228c4: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x28;
    *(uint64_t*)0x7fff001fee38 = 0x1822228c9;

    // 0x1822228d1: call r15
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x28;
    *(uint64_t*)0x7fff001feff8 = 0x1822228d4;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;
```
