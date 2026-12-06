# Devirtualized pseudocode — chain driver_1403e5504

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e5504` |
| seed | `0xb13c4e713c209678` |
| insns_emulated | `1878` |
| expected_insns | `1747` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1710 |
| raw mem_writes | 1679 |
| stmts after lifting | 3389 |
| constant-only writes before fold | 2130 |
| constant-only writes after fold  | 2130 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1493 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.10 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3273 ^ v3271)
    t2 = (v3275 * v3271)
    t3 = (v3286 >> 0x3c)
    t4 = (v3314 >> 0x36)
    t5 = zext<?>(v3325)
    t6 = (v3318 >> (zext<64>(extract<7:0>(v3288)) & 0x3f))
    t7 = (v3328 ^ v3282)
    t8 = (v3344 ^ v2905)
    t9 = (v3346 * v2905)
   t10 = (v3357 >> 0x3c)
   t11 = (v3366 >> 0x36)
   t12 = zext<?>(v3377)
   t13 = (v3370 >> (zext<64>(extract<7:0>(v3359)) & 0x3f))
   t14 = (v3337 * v3271)
   t15 = (v3380 ^ v3353)
   t16 = (v3391 * v2905)
   t17 = (v3387 ^ v3398)
   t18 = (v3411 ^ v3409)
   t19 = (v3413 * v3409)
   t20 = (v3424 >> 0x3c)
   t21 = (v3433 >> 0x36)
   t22 = zext<?>(v3446)
   t23 = (v3437 >> (zext<64>(extract<7:0>(v3426)) & 0x3f))
   t24 = (v3444 ^ v3402)
   t25 = (v3449 ^ v3420)
   t26 = (v3463 * v3409)
   t27 = (v3470 ^ v3398)
   t28 = (v3481 ^ v3474)
   t29 = (v2831 ^ v3490)
   t30 = (v3492 * v3490)
   t31 = (v3503 >> 0x3c)
   t32 = (v3512 >> 0x36)
   t33 = zext<?>(v3523)
   t34 = (v3516 >> (zext<64>(extract<7:0>(v3505)) & 0x3f))
   t35 = (v3483 | v3456)
   t36 = (v3526 ^ v3499)
   t37 = (v3540 * v3490)
   t38 = (v3547 ^ v3398)
   t39 = (v3558 ^ v3551)
   t40 = (v3560 | v3533)
   t41 = concat(0x0, ((v3579 == 0) ? 0x1 : 0x0))
   t42 = (v5004 ^ v5002)
   t43 = (v5006 * v5002)
   t44 = (v5017 >> 0x3c)
   t45 = (v5026 >> 0x1c)
   t46 = zext<?>(v5037)
   t47 = (v5030 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
   t48 = (v5049 ^ v5047)
   t49 = (v5051 * v5047)
   t50 = (v5062 >> 0x3c)
   t51 = (v5071 >> 0x1c)
   t52 = zext<?>(v5082)
   t53 = (v5075 >> (zext<64>(extract<7:0>(v5064)) & 0x3f))
   t54 = (v5040 ^ v5013)
   t55 = (v5092 * v5002)
   t56 = (v5085 ^ v5058)
   t57 = (v5103 * v5047)
   t58 = (v5099 ^ v5110)
   t59 = (v5123 ^ v5121)
   t60 = (v5125 * v5121)
   t61 = (v5136 >> 0x3c)
   t62 = (v5145 >> 0x1c)
   t63 = zext<?>(v5156)
   t64 = (v5149 >> (zext<64>(extract<7:0>(v5138)) & 0x3f))
   t65 = (v5166 ^ v5114)
   t66 = (v5159 ^ v5132)
   t67 = (v5175 * v5121)
   t68 = (v5182 ^ v5110)
   t69 = (v5000 ^ v5193)
   t70 = (v5195 * v5193)
   t71 = (v5206 >> 0x3c)
   t72 = (v5215 >> 0x1c)
   t73 = zext<?>(v5226)
   t74 = (v5219 >> (zext<64>(extract<7:0>(v5208)) & 0x3f))
   t75 = (v5236 ^ v5186)
   t76 = (v5238 | v5168)
   t77 = (v5229 ^ v5202)
   t78 = (v5252 * v5193)
   t79 = (v5259 ^ v5110)
   t80 = (v5270 ^ v5263)
   t81 = (v5272 | v5245)
   t82 = concat(extract<63:8>(v5245), ((v5284 == 1) ? 0x1 : 0x0))
   t83 = zext<?>(v5296)
   t84 = (v5926 + v5935)
   t85 = (v5956 + v5948)
   t86 = (v6300 * v5935)
   t87 = (v6748 & v6746)
   t88 = (0x30 + v6729)
   t89 = (v6757 & v6746)
   t90 = (v6766 >> 0x25)
   t91 = zext<?>(v6783)
   t92 = zext<?>(v6786)
   t93 = (v6787 << 0x25)
   t94 = (v6795 | v6759)
   t95 = concat(extract<63:8>(v6759), 0x0)
   t96 = (v6866 - v6802)
   t97 = (v6908 * v6731)
   t98 = (v6925 >> 0x25)
   t99 = (v6910 + 0x14)
  t100 = (v6934 & v6746)
  t101 = zext<?>(v6957)
  t102 = (v6958 << 0x25)
  t103 = (v6966 | v6942)
  t104 = (v6980 - v6973)
  t105 = (v6729 + 0x38)
  t106 = (v7005 & v6746)
  t107 = zext<?>(v7028)
  t108 = (v7029 << 0x25)
  t109 = (v7037 | v7013)
  t110 = (v7192 - v7044)
  t111 = (v8857 ^ v8853)
  t112 = (v8859 * v8853)
  t113 = (v8870 >> 0x3c)
  t114 = (v8896 >> 0x20)
  t115 = zext<?>(v8907)
  t116 = (v8900 >> (zext<64>(extract<7:0>(v8872)) & 0x3f))
  t117 = (v8929 ^ v8927)
  t118 = (v8931 * v8927)
  t119 = (v8942 >> 0x3c)
  t120 = (v8951 >> 0x20)
  t121 = zext<?>(v8962)
  t122 = (v8955 >> (zext<64>(extract<7:0>(v8944)) & 0x3f))
  t123 = (v8910 ^ v8866)
  t124 = (v8972 * v8853)
  t125 = (v8965 ^ v8938)
  t126 = (v8983 * v8927)
  t127 = (v8979 ^ v8990)
  t128 = (v9003 ^ v9001)
  t129 = (v9005 * v9001)
  t130 = (v9016 >> 0x3c)
  t131 = (v9025 >> 0x20)
  t132 = zext<?>(v9036)
  t133 = (v9029 >> (zext<64>(extract<7:0>(v9018)) & 0x3f))
  t134 = (v9046 ^ v8994)
  t135 = (v9039 ^ v9012)
  t136 = (v9055 * v9001)
  t137 = (v9062 ^ v8990)
  t138 = (v9073 ^ v9066)
  t139 = concat(extract<63:8>(v9066), 0x1)
  t140 = (v9082 | v9048)
  t141 = concat(extract<63:8>(v8938), ((v9157 == 1) ? 0x1 : 0x0))
  t142 = (v9174 ^ v9172)
  t143 = (v9176 * v9172)
  t144 = (v9187 >> 0x3c)
  t145 = (v9196 >> 0x20)
  t146 = zext<?>(v9207)
  t147 = (v9200 >> (zext<64>(extract<7:0>(v9189)) & 0x3f))
  t148 = (v9210 ^ v9183)
  t149 = (v9217 * v9172)
  t150 = concat(extract<63:8>(v8938), (((v9157 == 1) ? 0x1 : 0x0) & 0x1))
  t151 = (v9224 ^ v8990)
  t152 = (v9242 ^ v9235)
  t153 = concat(0x0, ((v9256 == 1) ? 0x1 : 0x0))
  t154 = (v9275 ^ v9273)
  t155 = (v9277 * v9273)
  t156 = (v9288 >> 0x3c)
  t157 = (v9297 >> 0x20)
  t158 = zext<?>(v9308)
  t159 = (v9301 >> (zext<64>(extract<7:0>(v9290)) & 0x3f))
  t160 = zext<?>(v9319)
  t161 = zext<?>(v9322)
  t162 = (v9311 ^ v9284)
  t163 = (v9343 * v9273)
  t164 = (v9350 ^ v8990)
  t165 = (v9372 - v9120)
  t166 = (v9374 - v9139)
  t167 = (v9403 + v9395)
  t168 = (v9405 * v9330)
  t169 = concat(extract<63:8>(v9330), 0x0)
  t170 = zext<?>(v9637)
  t171 = concat(extract<63:8>(v9638), 0x0)
  t172 = (v9647 + v9631)
  t173 = (v9649 + v9382)
  t174 = (v9665 - v9657)
  t175 = (v9883 - v9631)
  t176 = (v9907 + v9899)
  t177 = (v9657 + v7696)
  t178 = (v9933 + v9925)
  t179 = (v10005 * v10064)
  t180 = (v10094 - v9970)
  t181 = (v10104 + v10096)
  t182 = (v10106 * v10064)
  t183 = (v10116 + v10124)
  t184 = (v10143 | v9152)
  t185 = concat(0x7b567b3d614329, ((v10150 == 0) ? 0x1 : 0x0))
  t186 = concat(0x7b567b3d614329, (((v10150 == 0) ? 0x1 : 0x0) & 0x5a))
  t187 = zext<?>(v10169)
  t188 = (v10181 * v10172)
  t189 = (v10185 + v7232)
  t190 = (v10258 * v10064)
  t191 = (v10519 * v6731)
  t192 = (v10521 * v10172)
  t193 = (v10525 + v6910)
  t194 = (v10539 * v10064)
  t195 = (v10827 + v9354)
  t196 = (v10835 - v10855)
  t197 = (v10875 + v10867)
  t198 = (v10877 * v10885)
  t199 = (v10887 + v10859)
  t200 = (v10797 - v10891)
  t201 = (v11205 * v10885)
  t202 = (v11195 - v11213)
  t203 = (v11225 + v11217)
  t204 = (v11245 + v11239)
  t205 = (v11281 + v11213)
  t206 = (v11313 + v11305)
  t207 = (v11315 + v10670)
  t208 = (v11499 * v11497)
  t209 = (v11505 >> 0x20)
  t210 = (v11514 >> 0x3c)
  t211 = (v11507 >> (zext<64>(extract<7:0>(v11516)) & 0x3f))
  t212 = (v11523 ^ v11501)
  t213 = (v11532 * v11497)
  t214 = (v11539 ^ v11493)
  t215 = (v11495 << 0x30)
  t216 = (v11550 | v11389)
  t217 = (v11564 * v11543)
  t218 = -(v11566)
  t219 = (v11582 * v11543)
  t220 = (v11588 ^ v11493)
  t221 = (v11590 ^ v11584)
  t222 = (v11604 * v11543)
  t223 = (v11610 - v11606)
  t224 = (v11676 * v11674)
  t225 = (v11682 >> 0x20)
  t226 = (v11691 >> 0x3c)
  t227 = (v11684 >> (zext<64>(extract<7:0>(v11693)) & 0x3f))
  t228 = (v11700 ^ v11678)
  t229 = (v11707 * v11674)
  t230 = (v11714 ^ v11672)
  t231 = (v11725 * v11718)
  t232 = (v11731 ^ v11727)
  t233 = (v11740 * v11718)
  t234 = (v11746 ^ v11742)
  t235 = (v11755 * v11718)
  t236 = (v11761 ^ v11757)
  t237 = (v11780 * v11670)
  t238 = extract<127:64>((zext<?>(v11780) * zext<?>(v11670)))
  t239 = extract<63:0>(bvudiv(concat(v11783, v11782), 0x0))
  t240 = extract<63:0>(bvurem(concat(v11783, v11782), 0x0))
  t241 = extract<63:56>(v2048)
  t242 = extract<55:48>(v2048)
  t243 = extract<47:40>(v2048)
  t244 = extract<39:32>(v2048)
  t245 = extract<31:24>(v2048)
  t246 = extract<23:16>(v2048)
  t247 = extract<15:8>(v2048)
  t248 = extract<63:56>(v2050)
  t249 = extract<55:48>(v2050)
  t250 = extract<47:40>(v2050)
  t251 = extract<39:32>(v2050)
  t252 = extract<31:24>(v2050)
  t253 = extract<23:16>(v2050)
  t254 = extract<15:8>(v2050)
  t255 = extract<63:56>(v2054)
  t256 = extract<55:48>(v2054)
  t257 = extract<47:40>(v2054)
  t258 = extract<39:32>(v2054)
  t259 = extract<31:24>(v2054)
  t260 = extract<23:16>(v2054)
  t261 = extract<15:8>(v2054)
  t262 = extract<63:56>(v2058)
  t263 = extract<55:48>(v2058)
  t264 = extract<47:40>(v2058)
  t265 = extract<39:32>(v2058)
  t266 = extract<31:24>(v2058)
  t267 = extract<23:16>(v2058)
  t268 = extract<15:8>(v2058)
  t269 = extract<63:56>(v2056)
  t270 = extract<55:48>(v2056)
  t271 = extract<47:40>(v2056)
  t272 = extract<39:32>(v2056)
  t273 = extract<31:24>(v2056)
  t274 = extract<23:16>(v2056)
  t275 = extract<15:8>(v2056)
  t276 = extract<63:56>(v2051)
  t277 = extract<55:48>(v2051)
  t278 = extract<47:40>(v2051)
  t279 = extract<39:32>(v2051)
  t280 = extract<31:24>(v2051)
  t281 = extract<23:16>(v2051)
  t282 = extract<15:8>(v2051)
  t283 = extract<63:56>(v2053)
  t284 = extract<55:48>(v2053)
  t285 = extract<47:40>(v2053)
  t286 = extract<39:32>(v2053)
  t287 = extract<31:24>(v2053)
  t288 = extract<23:16>(v2053)
  t289 = extract<15:8>(v2053)
  t290 = extract<63:56>(v2055)
  t291 = extract<55:48>(v2055)
  t292 = extract<47:40>(v2055)
  t293 = extract<39:32>(v2055)
  t294 = extract<31:24>(v2055)
  t295 = extract<23:16>(v2055)
  t296 = extract<15:8>(v2055)
  t297 = extract<63:56>(v2057)
  t298 = extract<55:48>(v2057)
  t299 = extract<47:40>(v2057)
  t300 = extract<39:32>(v2057)
  t301 = extract<31:24>(v2057)
  t302 = extract<23:16>(v2057)
  t303 = extract<15:8>(v2057)
  t304 = extract<63:56>(v2403)
  t305 = extract<55:48>(v2403)
  t306 = extract<47:40>(v2403)
  t307 = extract<39:32>(v2403)
  t308 = extract<31:24>(v2403)
  t309 = extract<23:16>(v2403)
  t310 = extract<15:8>(v2403)
  t311 = extract<63:56>(v2059)
  t312 = extract<55:48>(v2059)
  t313 = extract<47:40>(v2059)
  t314 = extract<39:32>(v2059)
  t315 = extract<31:24>(v2059)
  t316 = extract<23:16>(v2059)
  t317 = extract<15:8>(v2059)
  t318 = extract<63:56>(v2049)
  t319 = extract<55:48>(v2049)
  t320 = extract<47:40>(v2049)
  t321 = extract<39:32>(v2049)
  t322 = extract<31:24>(v2049)
  t323 = extract<23:16>(v2049)
  t324 = extract<15:8>(v2049)
  t325 = extract<31:0>(v3288)
  t326 = extract<31:0>(v3359)
  t327 = extract<31:0>(v3426)
  t328 = extract<31:0>(v3505)
  t329 = extract<31:0>(v5019)
  t330 = extract<31:0>(v5064)
  t331 = extract<31:0>(v5138)
  t332 = extract<31:0>(v5208)
  t333 = ((v5284 == 1) ? 0x1 : 0x0)
  t334 = zext<?>(v5295)
  t335 = extract<63:56>(v5935)
  t336 = extract<55:48>(v5935)
  t337 = extract<47:40>(v5935)
  t338 = extract<39:32>(v5935)
  t339 = extract<31:24>(v5935)
  t340 = extract<23:16>(v5935)
  t341 = extract<15:8>(v5935)
  t342 = extract<63:56>(v6308)
  t343 = extract<55:48>(v6308)
  t344 = extract<47:40>(v6308)
  t345 = extract<39:32>(v6308)
  t346 = extract<31:24>(v6308)
  t347 = extract<23:16>(v6308)
  t348 = extract<15:8>(v6308)
  t349 = extract<63:56>(v6702)
  t350 = extract<55:48>(v6702)
  t351 = extract<47:40>(v6702)
  t352 = extract<39:32>(v6702)
  t353 = extract<31:24>(v6702)
  t354 = extract<23:16>(v6702)
  t355 = extract<15:8>(v6702)
  t356 = extract<63:56>(v6731)
  t357 = extract<55:48>(v6731)
  t358 = extract<47:40>(v6731)
  t359 = extract<39:32>(v6731)
  t360 = extract<31:24>(v6731)
  t361 = extract<23:16>(v6731)
  t362 = extract<15:8>(v6731)
  t363 = (v6759 - v6750)
  t364 = extract<31:0>(v6768)
  t365 = (v6783 + zext<?>(v6777))
  t366 = extract<63:56>(v6910)
  t367 = extract<55:48>(v6910)
  t368 = extract<47:40>(v6910)
  t369 = extract<39:32>(v6910)
  t370 = extract<31:24>(v6910)
  t371 = extract<23:16>(v6910)
  t372 = extract<15:8>(v6910)
  t373 = (v6942 - 0x14)
  t374 = (extract<31:0>(v6927) + zext<?>(v6951))
  t375 = (v7013 - 0x38)
  t376 = (extract<31:0>(v6768) + zext<?>(v7022))
  t377 = extract<63:56>(v7709)
  t378 = extract<55:48>(v7709)
  t379 = extract<47:40>(v7709)
  t380 = extract<39:32>(v7709)
  t381 = extract<31:24>(v7709)
  t382 = extract<23:16>(v7709)
  t383 = extract<15:8>(v7709)
  t384 = extract<63:56>(v7722)
  t385 = extract<55:48>(v7722)
  t386 = extract<47:40>(v7722)
  t387 = extract<39:32>(v7722)
  t388 = extract<31:24>(v7722)
  t389 = extract<23:16>(v7722)
  t390 = extract<15:8>(v7722)
  t391 = extract<63:56>(v7735)
  t392 = extract<55:48>(v7735)
  t393 = extract<47:40>(v7735)
  t394 = extract<39:32>(v7735)
  t395 = extract<31:24>(v7735)
  t396 = extract<23:16>(v7735)
  t397 = extract<15:8>(v7735)
  t398 = extract<63:56>(v7761)
  t399 = extract<55:48>(v7761)
  t400 = extract<47:40>(v7761)
  t401 = extract<39:32>(v7761)
  t402 = extract<31:24>(v7761)
  t403 = extract<23:16>(v7761)
  t404 = extract<15:8>(v7761)
  t405 = extract<31:0>(v8872)
  t406 = extract<31:0>(v8944)
  t407 = extract<31:0>(v9018)
  t408 = extract<63:56>(v9152)
  t409 = extract<55:48>(v9152)
  t410 = extract<47:40>(v9152)
  t411 = extract<39:32>(v9152)
  t412 = extract<31:24>(v9152)
  t413 = extract<23:16>(v9152)
  t414 = extract<15:8>(v9152)
  t415 = extract<31:0>(v9189)
  t416 = extract<63:56>(v9251)
  t417 = extract<55:48>(v9251)
  t418 = extract<47:40>(v9251)
  t419 = extract<39:32>(v9251)
  t420 = extract<31:24>(v9251)
  t421 = extract<23:16>(v9251)
  t422 = extract<15:8>(v9251)
  t423 = extract<31:0>(v9290)
  t424 = (((v9157 == 1) ? 0x1 : 0x0) & 0x1)
  t425 = zext<?>(v9318)
  t426 = (extract<31:0>(v9271) & v9319)
  t427 = extract<63:56>(v9323)
  t428 = extract<55:48>(v9323)
  t429 = extract<47:40>(v9323)
  t430 = extract<39:32>(v9323)
  t431 = extract<31:24>(v9322)
  t432 = extract<23:16>(v9322)
  t433 = extract<15:8>(v9322)
  t434 = extract<63:56>(v9354)
  t435 = extract<55:48>(v9354)
  t436 = extract<47:40>(v9354)
  t437 = extract<39:32>(v9354)
  t438 = extract<31:24>(v9354)
  t439 = extract<23:16>(v9354)
  t440 = extract<15:8>(v9354)
  t441 = extract<31:0>(v9635)
  t442 = extract<63:56>(v9947)
  t443 = extract<55:48>(v9947)
  t444 = extract<47:40>(v9947)
  t445 = extract<39:32>(v9947)
  t446 = extract<31:24>(v9947)
  t447 = extract<23:16>(v9947)
  t448 = extract<15:8>(v9947)
  t449 = extract<63:56>(v10075)
  t450 = extract<55:48>(v10075)
  t451 = extract<47:40>(v10075)
  t452 = extract<39:32>(v10075)
  t453 = extract<31:24>(v10075)
  t454 = extract<23:16>(v10075)
  t455 = extract<15:8>(v10075)
  t456 = (((v10150 == 0) ? 0x1 : 0x0) & 0x5a)
  t457 = zext<?>(v10168)
  t458 = extract<63:56>(v10270)
  t459 = extract<55:48>(v10270)
  t460 = extract<47:40>(v10270)
  t461 = extract<39:32>(v10270)
  t462 = extract<31:24>(v10270)
  t463 = extract<23:16>(v10270)
  t464 = extract<15:8>(v10270)
  t465 = extract<63:56>(v10670)
  t466 = extract<55:48>(v10670)
  t467 = extract<47:40>(v10670)
  t468 = extract<39:32>(v10670)
  t469 = extract<31:24>(v10670)
  t470 = extract<23:16>(v10670)
  t471 = extract<15:8>(v10670)
  t472 = extract<63:56>(v10683)
  t473 = extract<55:48>(v10683)
  t474 = extract<47:40>(v10683)
  t475 = extract<39:32>(v10683)
  t476 = extract<31:24>(v10683)
  t477 = extract<23:16>(v10683)
  t478 = extract<15:8>(v10683)
  t479 = extract<63:56>(v10128)
  t480 = extract<55:48>(v10128)
  t481 = extract<47:40>(v10128)
  t482 = extract<39:32>(v10128)
  t483 = extract<31:24>(v10128)
  t484 = extract<23:16>(v10128)
  t485 = extract<15:8>(v10128)
  t486 = extract<63:56>(v10189)
  t487 = extract<55:48>(v10189)
  t488 = extract<47:40>(v10189)
  t489 = extract<39:32>(v10189)
  t490 = extract<31:24>(v10189)
  t491 = extract<23:16>(v10189)
  t492 = extract<15:8>(v10189)
  t493 = extract<63:56>(v10718)
  t494 = extract<55:48>(v10718)
  t495 = extract<47:40>(v10718)
  t496 = extract<39:32>(v10718)
  t497 = extract<31:24>(v10718)
  t498 = extract<23:16>(v10718)
  t499 = extract<15:8>(v10718)
  t500 = extract<63:56>(v10529)
  t501 = extract<55:48>(v10529)
  t502 = extract<47:40>(v10529)
  t503 = extract<39:32>(v10529)
  t504 = extract<31:24>(v10529)
  t505 = extract<23:16>(v10529)
  t506 = extract<15:8>(v10529)
  t507 = extract<63:56>(v10551)
  t508 = extract<55:48>(v10551)
  t509 = extract<47:40>(v10551)
  t510 = extract<39:32>(v10551)
  t511 = extract<31:24>(v10551)
  t512 = extract<23:16>(v10551)
  t513 = extract<15:8>(v10551)
  t514 = extract<63:56>(v10913)
  t515 = extract<55:48>(v10913)
  t516 = extract<47:40>(v10913)
  t517 = extract<39:32>(v10913)
  t518 = extract<31:24>(v10913)
  t519 = extract<23:16>(v10913)
  t520 = extract<15:8>(v10913)
  t521 = extract<63:56>(v11371)
  t522 = extract<55:48>(v11371)
  t523 = extract<47:40>(v11371)
  t524 = extract<39:32>(v11371)
  t525 = extract<31:24>(v11371)
  t526 = extract<23:16>(v11371)
  t527 = extract<15:8>(v11371)
  t528 = extract<63:56>(v11379)
  t529 = extract<55:48>(v11379)
  t530 = extract<47:40>(v11379)
  t531 = extract<39:32>(v11379)
  t532 = extract<31:24>(v11379)
  t533 = extract<23:16>(v11379)
  t534 = extract<15:8>(v11379)
  t535 = extract<63:56>(v11411)
  t536 = extract<55:48>(v11411)
  t537 = extract<47:40>(v11411)
  t538 = extract<39:32>(v11411)
  t539 = extract<31:24>(v11411)
  t540 = extract<23:16>(v11411)
  t541 = extract<15:8>(v11411)
  t542 = extract<63:56>(v11409)
  t543 = extract<55:48>(v11409)
  t544 = extract<47:40>(v11409)
  t545 = extract<39:32>(v11409)
  t546 = extract<31:24>(v11409)
  t547 = extract<23:16>(v11409)
  t548 = extract<15:8>(v11409)
  t549 = extract<63:56>(v11493)
  t550 = extract<55:48>(v11493)
  t551 = extract<47:40>(v11493)
  t552 = extract<39:32>(v11493)
  t553 = extract<31:24>(v11493)
  t554 = extract<23:16>(v11493)
  t555 = extract<15:8>(v11493)
  t556 = extract<63:56>(v11530)
  t557 = extract<55:48>(v11530)
  t558 = extract<47:40>(v11530)
  t559 = extract<39:32>(v11530)
  t560 = extract<31:24>(v11530)
  t561 = extract<23:16>(v11530)
  t562 = extract<15:8>(v11530)
  t563 = extract<63:56>(v11543)
  t564 = extract<55:48>(v11543)
  t565 = extract<47:40>(v11543)
  t566 = extract<39:32>(v11543)
  t567 = extract<31:24>(v11543)
  t568 = extract<23:16>(v11543)
  t569 = extract<15:8>(v11543)
  t570 = (v11748 & v11733)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140eadbbc: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1409aa2b9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1409aa2c1: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1409aa2c9: mov r13, qword ptr [r12 + 0x1b0]
    r13 = v2770;

    // 0x1409aa2db: mov r9, rax
    r9 = v2829;

    // 0x1409aa2de: mov rbx, rax
    rbx = v2829;

    // 0x1409aa2e1: xor r9, rsi
    r9 = v2835;

    // 0x1409aa2e8: mov rdx, r9
    rdx = v2848;

    // 0x1409aa2f6: mov rdi, r9
    rdi = v2848;

    // 0x1409aa310: mov r11, rbx
    r11 = v2839;

    // 0x1409aa313: mov r15, rbx
    r15 = v2839;

    // 0x1409aa316: xor r11, r10
    r11 = v2905;

    // 0x1409aa31d: mov rdx, r11
    rdx = v2918;

    // 0x1409aa324: mov r9, r11
    r9 = v2918;

    // 0x1409aa353: mov r14, r15
    r14 = v2909;

    // 0x1409aa356: xor r14, rbx
    r14 = v2975;

    // 0x1409aa35d: mov rdx, r14
    rdx = v2986;

    // 0x1409aa364: mov r11, r14
    r11 = v2986;

    // 0x1409aa392: mov r14, r15
    r14 = v2909;

    // 0x1409aa395: mov rbp, r15
    rbp = v2909;

    // 0x1409aa39d: xor r14, rbx
    r14 = v3047;

    // 0x1409aa3a4: mov rdx, r14
    rdx = v3071;

    // 0x1409aa3ab: mov r15, r14
    r15 = v3071;

    // 0x1409aa3e4: mov r11, rbp
    r11 = v3051;

    // 0x1409aa3e7: xor r11, r9
    r11 = v3154;

    // 0x1409aa3ee: mov rdx, r11
    rdx = v3165;

    // 0x1409aa3f5: mov r14, r11
    r14 = v3165;

    // 0x1409aa449: mov r9, r8
    r9 = v2831;

    // 0x1409aa44c: xor r9, rbx
    r9 = t1;

    // 0x1409aa44f: imul r9, rbx
    r9 = t2;

    // 0x1409aa453: mov rdx, r9
    rdx = v3282;

    // 0x1409aa456: shr rdx, 0x3c
    rdx = t3;

    // 0x1409aa45d: mov rbp, r13
    rbp = v2833;

    // 0x1409aa464: mov r11, r9
    r11 = v3282;

    // 0x1409aa469: shr r11, cl
    r11 = t4;

    // 0x1409aa46c: mov ecx, edx
    rcx = t5;

    // 0x1409aa46e: shr r11, cl
    r11 = t6;

    // 0x1409aa471: mov r13, qword ptr [r12 + 0x198]
    r13 = v2729;

    // 0x1409aa479: xor r11, r9
    r11 = t7;

    // 0x1409aa47c: mov r14, r8
    r14 = v2831;

    // 0x1409aa47f: xor r14, r10
    r14 = t8;

    // 0x1409aa482: imul r14, r10
    r14 = t9;

    // 0x1409aa486: mov rdx, r14
    rdx = v3353;

    // 0x1409aa489: shr rdx, 0x3c
    rdx = t10;

    // 0x1409aa48d: mov r9, r14
    r9 = v3353;

    // 0x1409aa492: shr r9, cl
    r9 = t11;

    // 0x1409aa495: mov ecx, edx
    rcx = t12;

    // 0x1409aa497: shr r9, cl
    r9 = t13;

    // 0x1409aa49a: imul r11, rbx
    r11 = t14;

    // 0x1409aa49e: xor r9, r14
    r9 = t15;

    // 0x1409aa4a1: imul r9, r10
    r9 = t16;

    // 0x1409aa4a5: xor r11, r9
    r11 = t17;

    // 0x1409aa4b2: mov r14, r8
    r14 = v2831;

    // 0x1409aa4b5: xor r14, rbx
    r14 = t18;

    // 0x1409aa4b8: imul r14, rbx
    r14 = t19;

    // 0x1409aa4bc: mov rdx, r14
    rdx = v3420;

    // 0x1409aa4bf: shr rdx, 0x3c
    rdx = t20;

    // 0x1409aa4c3: mov r15, r14
    r15 = v3420;

    // 0x1409aa4c8: shr r15, cl
    r15 = t21;

    // 0x1409aa4d5: mov ecx, edx
    rcx = t22;

    // 0x1409aa4d7: shr r15, cl
    r15 = t23;

    // 0x1409aa4da: xor r10, r11
    r10 = t24;

    // 0x1409aa4dd: xor r15, r14
    r15 = t25;

    // 0x1409aa4e0: imul r15, rbx
    r15 = t26;

    // 0x1409aa4e4: xor r15, r9
    r15 = t27;

    // 0x1409aa4f1: xor r11, r15
    r11 = t28;

    // 0x1409aa4fe: xor r8, rbx
    r8 = t29;

    // 0x1409aa501: imul r8, rbx
    r8 = t30;

    // 0x1409aa505: mov rdx, r8
    rdx = v3499;

    // 0x1409aa508: shr rdx, 0x3c
    rdx = t31;

    // 0x1409aa50c: mov r14, r8
    r14 = v3499;

    // 0x1409aa511: shr r14, cl
    r14 = t32;

    // 0x1409aa514: mov ecx, edx
    rcx = t33;

    // 0x1409aa516: shr r14, cl
    r14 = t34;

    // 0x1409aa519: or r11, r10
    r11 = t35;

    // 0x1409aa51c: xor r14, r8
    r14 = t36;

    // 0x1409aa51f: imul r14, rbx
    r14 = t37;

    // 0x1409aa523: xor r14, r9
    r14 = t38;

    // 0x1409aa530: xor rcx, r14
    rcx = t39;

    // 0x1409aa535: or rcx, r11
    rcx = t40;

    // 0x1409aa538: setne dl
    rdx = t41;

    // 0x1409aa53b: mov rbx, rdx
    rbx = v3581;

    // 0x1409aa548: mov r11, r13
    r11 = v3335;

    // 0x1409aa54b: mov r10, r13
    r10 = v3335;

    // 0x1409aa555: mov rdx, r10
    rdx = v3598;

    // 0x1409aa55c: mov r8, r10
    r8 = v3598;

    // 0x1409aa566: shr r8, cl
    r8 = v3615;

    // 0x1409aa56b: mov r13, rbx
    r13 = v3631;

    // 0x1409aa584: mov r10, r11
    r10 = v3587;

    // 0x1409aa587: mov r14, r11
    r14 = v3587;

    // 0x1409aa591: mov rdx, r10
    rdx = v3675;

    // 0x1409aa598: mov r11, r10
    r11 = v3675;

    // 0x1409aa5a5: xor r11, r10
    r11 = v3675;

    // 0x1409aa5c6: mov rbx, r14
    rbx = v3666;

    // 0x1409aa5c9: mov r15, r14
    r15 = v3666;

    // 0x1409aa5d3: mov rdx, rbx
    rdx = v3748;

    // 0x1409aa5da: mov r14, rbx
    r14 = v3748;

    // 0x1409aa5f1: sub r9, rsi
    r9 = v3772;

    // 0x1409aa61f: mov r11, r15
    r11 = v3739;

    // 0x1409aa62e: mov rdx, r11
    rdx = v3853;

    // 0x1409aa635: mov r14, r11
    r14 = v3853;

    // 0x1409aa645: xor r14, r11
    r14 = v3853;

    // 0x1409aa661: mov rbx, rdx
    rbx = v3928;

    // 0x1409aa66e: mov r11, r15
    r11 = v3739;

    // 0x1409aa678: mov rdx, r11
    rdx = v3943;

    // 0x1409aa684: mov r15, r11
    r15 = v3943;

    // 0x1409aa69f: xor r15, r11
    r15 = v3943;

    // 0x1409aa6ae: add r9, rsi
    r9 = v3248;

    // 0x1409aa6b1: mov rax, r15
    rax = v4018;

    // 0x1409aa6b4: sub rax, r9
    rax = v4044;

    // 0x1409aa6db: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2755;

    // 0x1409aa6e3: add rcx, r9
    rcx = v4036;

    // 0x1409aa6e6: mov r15, rcx
    r15 = v4089;

    // 0x1409aa6f3: mov r8, rdi
    r8 = v4087;

    // 0x1409aa6fd: mov rdx, r8
    rdx = v4110;

    // 0x1409aa70a: mov r9, r8
    r9 = v4110;

    // 0x1409aa724: mov rbx, rdi
    rbx = v4087;

    // 0x1409aa72e: mov rdx, rbx
    rdx = v4178;

    // 0x1409aa735: mov r8, rbx
    r8 = v4178;

    // 0x1409aa75a: mov r11, rdi
    r11 = v4087;

    // 0x1409aa764: mov rdx, r11
    rdx = v4244;

    // 0x1409aa76b: mov rbx, r11
    rbx = v4244;

    // 0x1409aa7b1: sub r12, r15
    r12 = v4333;

    // 0x1409aa7cc: mov r10, rdi
    r10 = v4087;

    // 0x1409aa7d6: mov rdx, r10
    rdx = v4378;

    // 0x1409aa7dd: mov r11, r10
    r11 = v4378;

    // 0x1409aa809: mov r10, rdx
    r10 = v4453;

    // 0x1409aa81d: mov rdx, rdi
    rdx = v4466;

    // 0x1409aa824: mov rbx, rdi
    rbx = v4466;

    // 0x1409aa847: mov rax, rbx
    rax = v4530;

    // 0x1409aa84a: sub rax, r15
    rax = v4537;

    // 0x1409aa84d: sub rax, r12
    rax = v4539;

    // 0x1409aa884: mov r13, qword ptr [rsp + 0x10]
    r13 = v2673;

    // 0x1409aa889: mov rax, qword ptr [r13 + 0x1a0]
    rax = v2742;

    // 0x1409aa89a: mov r8, rax
    r8 = v4623;

    // 0x1409aa89d: mov r9, rax
    r9 = v4623;

    // 0x1409aa8a7: mov rdx, r8
    rdx = v4638;

    // 0x1409aa8b9: mov rsi, r8
    rsi = v4638;

    // 0x1409aa8d7: mov r8, r9
    r8 = v4629;

    // 0x1409aa8da: mov r10, r9
    r10 = v4629;

    // 0x1409aa8e4: mov rdx, r8
    rdx = v4723;

    // 0x1409aa8eb: mov r9, r8
    r9 = v4723;

    // 0x1409aa919: mov r9, r10
    r9 = v4714;

    // 0x1409aa91c: mov r11, r10
    r11 = v4714;

    // 0x1409aa92b: mov rdx, r9
    rdx = v4807;

    // 0x1409aa932: mov r10, r9
    r10 = v4807;

    // 0x1409aa960: mov r10, r11
    r10 = v4787;

    // 0x1409aa96a: mov rdx, r10
    rdx = v4878;

    // 0x1409aa971: mov r11, r10
    r11 = v4878;

    // 0x1409aa9a1: add r14, qword ptr [rsp]
    r14 = v4097;

    // 0x1409aa9af: sub r15, r14
    r15 = v4964;

    // 0x1409aa9c5: mov r10, qword ptr [r13 + 8]
    r10 = v2048;

    // 0x1409aa9d3: mov rbp, r10
    rbp = v5000;

    // 0x1409aa9d6: xor rbp, rdi
    rbp = t42;

    // 0x1409aa9d9: imul rbp, rdi
    rbp = t43;

    // 0x1409aa9dd: mov rdx, rbp
    rdx = v5013;

    // 0x1409aa9e0: shr rdx, 0x3c
    rdx = t44;

    // 0x1409aa9e4: mov r9, rbp
    r9 = v5013;

    // 0x1409aa9e9: shr r9, cl
    r9 = t45;

    // 0x1409aa9ec: mov ecx, edx
    rcx = t46;

    // 0x1409aa9ee: shr r9, cl
    r9 = t47;

    // 0x1409aa9fb: mov rdx, r10
    rdx = v5000;

    // 0x1409aa9fe: xor rdx, r8
    rdx = t48;

    // 0x1409aaa01: imul rdx, r8
    rdx = t49;

    // 0x1409aaa05: mov r13, rdx
    r13 = v5058;

    // 0x1409aaa08: shr r13, 0x3c
    r13 = t50;

    // 0x1409aaa0c: mov r11, rdx
    r11 = v5058;

    // 0x1409aaa11: shr r11, cl
    r11 = t51;

    // 0x1409aaa14: mov ecx, r13d
    rcx = t52;

    // 0x1409aaa17: shr r11, cl
    r11 = t53;

    // 0x1409aaa1a: xor r9, rbp
    r9 = t54;

    // 0x1409aaa1d: imul r9, rdi
    r9 = t55;

    // 0x1409aaa21: xor r11, rdx
    r11 = t56;

    // 0x1409aaa24: imul r11, r8
    r11 = t57;

    // 0x1409aaa28: xor r9, r11
    r9 = t58;

    // 0x1409aaa35: mov r8, r10
    r8 = v5000;

    // 0x1409aaa38: xor r8, rdi
    r8 = t59;

    // 0x1409aaa3b: imul r8, rdi
    r8 = t60;

    // 0x1409aaa3f: mov rdx, r8
    rdx = v5132;

    // 0x1409aaa42: shr rdx, 0x3c
    rdx = t61;

    // 0x1409aaa46: mov r13, r8
    r13 = v5132;

    // 0x1409aaa4b: shr r13, cl
    r13 = t62;

    // 0x1409aaa4e: mov ecx, edx
    rcx = t63;

    // 0x1409aaa50: shr r13, cl
    r13 = t64;

    // 0x1409aaa5d: xor rbp, r9
    rbp = t65;

    // 0x1409aaa60: xor r13, r8
    r13 = t66;

    // 0x1409aaa63: imul r13, rdi
    r13 = t67;

    // 0x1409aaa67: xor r13, r11
    r13 = t68;

    // 0x1409aaa74: xor r10, rdi
    r10 = t69;

    // 0x1409aaa77: imul r10, rdi
    r10 = t70;

    // 0x1409aaa7b: mov rdx, r10
    rdx = v5202;

    // 0x1409aaa7e: shr rdx, 0x3c
    rdx = t71;

    // 0x1409aaa82: mov r8, r10
    r8 = v5202;

    // 0x1409aaa87: shr r8, cl
    r8 = t72;

    // 0x1409aaa8a: mov ecx, edx
    rcx = t73;

    // 0x1409aaa8c: shr r8, cl
    r8 = t74;

    // 0x1409aaa99: xor rcx, r13
    rcx = t75;

    // 0x1409aaa9c: or rcx, rbp
    rcx = t76;

    // 0x1409aaa9f: xor r8, r10
    r8 = t77;

    // 0x1409aaaa2: imul r8, rdi
    r8 = t78;

    // 0x1409aaaa6: xor r8, r11
    r8 = t79;

    // 0x1409aaab3: xor rdx, r8
    rdx = t80;

    // 0x1409aaab6: or rdx, rcx
    rdx = t81;

    // 0x1409aaab9: sete cl
    rcx = t82;

    // 0x1409aaabc: or cl, r12b
    rcx = t82;

    // 0x1409aaabf: movzx ecx, cl
    rcx = t83;

    // 0x1409aaac2: mov r9, qword ptr [rsp + 0x40]
    r9 = v4608;

    // 0x1409aaad4: mov r12, qword ptr [rsp + 0x48]
    r12 = v4714;

    // 0x1409aaad9: mov r8, r12
    r8 = v5310;

    // 0x1409aaae3: mov rdx, r8
    rdx = v5321;

    // 0x1409aaaea: mov r11, r8
    r11 = v5321;

    // 0x1409aab1d: mov rsi, rax
    rsi = v5384;

    // 0x1409aab2a: mov r10, qword ptr [rsp + 0x38]
    r10 = v3631;

    // 0x1409aab33: mov rax, qword ptr [rsp + 0x10]
    rax = v2673;

    // 0x1409aab38: mov r8, qword ptr [rax]
    r8 = v2710;

    // 0x1409aab3b: add rdi, r8
    rdi = v5404;

    // 0x1409aab3e: mov rax, rdx
    rax = v5374;

    // 0x1409aab44: mov rdx, qword ptr [rsp + 0xd0]
    rdx = v3989;

    // 0x1409aab58: sub rdi, rax
    rdi = v5406;

    // 0x1409aab5e: mov rbx, rsi
    rbx = v5449;

    // 0x1409aab6e: sub r11, qword ptr [rsp]
    r11 = v5365;

    // 0x1409aab72: sub r11, qword ptr [rsp + 0x18]
    r11 = v5489;

    // 0x1409aab77: sub r11, qword ptr [rsp + 0x20]
    r11 = v5497;

    // 0x1409aab7c: sub r11, r15
    r11 = v5505;

    // 0x1409aab8c: add r14, r8
    r14 = v5404;

    // 0x1409aab97: add r14, r15
    r14 = v5531;

    // 0x1409aaba7: mov rsi, r9
    rsi = v5301;

    // 0x1409aabb3: add rcx, rax
    rcx = v5560;

    // 0x1409aabba: mov r15, rdx
    r15 = v5424;

    // 0x1409aabbd: mov rcx, rdx
    rcx = v5424;

    // 0x1409aabc0: mov rax, qword ptr [rsp + 0x70]
    rax = v2909;

    // 0x1409aabdf: mov r9, rbp
    r9 = v5627;

    // 0x1409aabe2: sub r9, rax
    r9 = v5631;

    // 0x1409aabed: mov rax, qword ptr [rsp + 0x60]
    rax = v3739;

    // 0x1409aabf2: lea rdi, [r9 + rax]
    rdi = v5652;

    // 0x1409aabf6: mov rcx, qword ptr [rsp + 0x58]
    rcx = v4315;

    // 0x1409aac21: add r12, r9
    r12 = v5688;

    // 0x1409aac24: sub r12, rdi
    r12 = v5692;

    // 0x1409aac27: mov rdi, qword ptr [rsp + 8]
    rdi = v4501;

    // 0x1409aac3e: or rdi, qword ptr [rsp + 0x50]
    rdi = v4974;

    // 0x1409aac4b: mov rax, rcx
    rax = v5656;

    // 0x1409aac4e: mov rcx, qword ptr [rsp + 0x68]
    rcx = v3230;

    // 0x1409aac53: or rax, rcx
    rax = v5760;

    // 0x1409aac56: or rax, rdx
    rax = v5424;

    // 0x1409aac59: or rax, rdi
    rax = v5740;

    // 0x1409aace5: add rcx, r11
    rcx = v5869;

    // 0x1409aacf1: or r10, rsi
    r10 = v5568;

    // 0x1409aacf4: or r10, rax
    r10 = v5776;

    // 0x1409aad0f: add r9, rax
    r9 = v5914;

    // 0x1409aad21: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2673;

    // 0x1409aad26: mov rcx, qword ptr [rdi + 0x120]
    rcx = v2057;

    // 0x1409aad32: add rax, rcx
    rax = t84;

    // 0x1409aad3f: add rbx, rax
    rbx = t85;

    // 0x1409aad4c: add rcx, r14
    rcx = v5966;

    // 0x1409aad4f: mov rdx, rcx
    rdx = v5968;

    // 0x1409aad56: sub r14, rdx
    r14 = v5802;

    // 0x1409aad59: add rbx, r14
    rbx = v5958;

    // 0x1409aad5c: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x1409aad82: add rsi, r12
    rsi = v6029;

    // 0x1409aad85: mov r8, rsi
    r8 = v6031;

    // 0x1409aad8c: sub r12, r8
    r12 = v5825;

    // 0x1409aad8f: add r13, r12
    r13 = v6021;

    // 0x1409aad92: sub r11, qword ptr [rsp + 8]
    r11 = v5865;

    // 0x1409aada1: add rax, r11
    rax = v6069;

    // 0x1409aada8: mov r14, qword ptr [rsp + 0x58]
    r14 = v4315;

    // 0x1409aadb1: mov r12, qword ptr [rsp]
    r12 = v5585;

    // 0x1409aadc4: mov r12, r14
    r12 = v6083;

    // 0x1409aadc7: sub r11, rax
    r11 = v6061;

    // 0x1409aadca: mov r15, rax
    r15 = v6079;

    // 0x1409aadd7: add r14, r11
    r14 = v6122;

    // 0x1409aade5: mov r9, qword ptr [rsp + 0xa0]
    r9 = v5610;

    // 0x1409aadfb: mov rdi, qword ptr [rsp + 0x70]
    rdi = v2909;

    // 0x1409aae04: mov r12, rax
    r12 = v6157;

    // 0x1409aae07: mov rax, qword ptr [rsp + 0x88]
    rax = v5658;

    // 0x1409aae0f: sub rbp, rax
    rbp = v5627;

    // 0x1409aae12: add rbp, r12
    rbp = v6161;

    // 0x1409aae15: mov r12, qword ptr [rsp + 0x60]
    r12 = v3739;

    // 0x1409aae23: add r12, qword ptr [rsp + 0x98]
    r12 = v6183;

    // 0x1409aae2b: add r9, rdi
    r9 = v6155;

    // 0x1409aae2e: sub r12, rax
    r12 = v6187;

    // 0x1409aae31: add r9, rax
    r9 = v6163;

    // 0x1409aae34: mov rdi, qword ptr [rsp + 0x48]
    rdi = v5710;

    // 0x1409aae39: sub rbp, rdi
    rbp = v6173;

    // 0x1409aae3c: sub r12, rdi
    r12 = v6203;

    // 0x1409aae3f: add r9, rdi
    r9 = v6219;

    // 0x1409aae48: sub r12, rbp
    r12 = v6229;

    // 0x1409aae4b: add r9, rbp
    r9 = v6245;

    // 0x1409aae4e: mov rax, qword ptr [rsp + 0x40]
    rax = v5301;

    // 0x1409aae57: add r9, r12
    r9 = v6267;

    // 0x1409aae5a: mov r12, qword ptr [rsp + 0x10]
    r12 = v2673;

    // 0x1409aae7f: add r10, r9
    r10 = v6298;

    // 0x1409aae82: imul r10, qword ptr [rsp + 0x28]
    r10 = t86;

    // 0x1409aae90: sub rcx, rdx
    rcx = v5968;

    // 0x1409aae93: add rdx, qword ptr [rsp + 0xb0]
    rdx = v5785;

    // 0x1409aae9b: sub rcx, rbx
    rcx = v6323;

    // 0x1409aae9e: add rdx, rbx
    rdx = v6085;

    // 0x1409aaeab: add rdi, rdx
    rdi = v6355;

    // 0x1409aaeae: mov r9, qword ptr [rsp + 0xc8]
    r9 = v5740;

    // 0x1409aaeb6: or r9, rax
    r9 = v6265;

    // 0x1409aaeb9: mov r10, rax
    r10 = v6265;

    // 0x1409aaec0: add rdi, rcx
    rdi = v6357;

    // 0x1409aaecb: sub rsi, r8
    rsi = v6031;

    // 0x1409aaece: add r8, qword ptr [rsp + 0xc0]
    r8 = v5808;

    // 0x1409aaed6: sub rsi, r13
    rsi = v6399;

    // 0x1409aaed9: add r8, r13
    r8 = v6106;

    // 0x1409aaee6: add rcx, r8
    rcx = v6431;

    // 0x1409aaeed: add rcx, rsi
    rcx = v6433;

    // 0x1409aaef8: mov rcx, qword ptr [rsp + 0x20]
    rcx = v5725;

    // 0x1409aaefd: mov rdx, qword ptr [rsp + 0x30]
    rdx = v5441;

    // 0x1409aaf02: sub rdx, rcx
    rdx = v6466;

    // 0x1409aaf18: mov rsi, qword ptr [rsp + 0x78]
    rsi = v5470;

    // 0x1409aaf1d: sub rsi, rcx
    rsi = v6490;

    // 0x1409aaf20: mov rdx, rcx
    rdx = v6464;

    // 0x1409aaf23: sub rsi, rax
    rsi = v6492;

    // 0x1409aaf37: mov rsi, qword ptr [rsp + 0xa8]
    rsi = v5426;

    // 0x1409aaf3f: add rsi, qword ptr [rsp + 0x18]
    rsi = v5831;

    // 0x1409aaf44: add rsi, rdx
    rsi = v6500;

    // 0x1409aaf47: add rsi, rax
    rsi = v6486;

    // 0x1409aaf54: add rax, rsi
    rax = v6550;

    // 0x1409aaf57: add rax, rcx
    rax = v6552;

    // 0x1409aaf74: add rax, qword ptr [rsp + 0xb8]
    rax = v6581;

    // 0x1409aaf94: sub r11, r14
    r11 = v6112;

    // 0x1409aafa1: add r11, rcx
    r11 = v6622;

    // 0x1409aafa8: add rax, qword ptr [rsp + 0x38]
    rax = v5998;

    // 0x1409aafad: add rax, qword ptr [rsp + 8]
    rax = v6636;

    // 0x1409aafb2: add rax, r15
    rax = v6644;

    // 0x1409aafb5: add rax, r14
    rax = v6652;

    // 0x1409aafb8: add rax, r11
    rax = v6660;

    // 0x1409aafd3: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6707;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6308;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6589;

    // 0x1418a23a5: mov rax, rcx
    rax = v6729;

    // 0x1418a23a8: and rax, r10
    rax = t87;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t88;

    // 0x1418a23af: and rdx, r10
    rdx = t89;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6729;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t90;

    // 0x1418a23bc: mov esi, r13d
    rsi = t91;

    // 0x1418a23bf: adc esi, 0
    rsi = t92;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t93;

    // 0x1418a23c6: or rsi, rdx
    rsi = t94;

    // 0x1418a23d6: seta dl
    rdx = t95;

    // 0x1418a240c: mov rdx, r9
    rdx = v6864;

    // 0x1418a240f: sub rdx, rsi
    rdx = t96;

    // 0x1418a2433: imul rdx, rdi
    rdx = t97;

    // 0x1418a243e: mov r11, rdx
    r11 = v6910;

    // 0x1418a2441: shr r11, 0x25
    r11 = t98;

    // 0x1418a2445: add rdx, 0x14
    rdx = t99;

    // 0x1418a2449: and rdx, r10
    rdx = t100;

    // 0x1418a2450: adc r11d, 0
    r11 = t101;

    // 0x1418a2454: shl r11, 0x25
    r11 = t102;

    // 0x1418a2458: or r11, rdx
    r11 = t103;

    // 0x1418a245b: mov rdx, r9
    rdx = v6864;

    // 0x1418a245e: sub rdx, r11
    rdx = t104;

    // 0x1418a2469: add rcx, 0x38
    rcx = t105;

    // 0x1418a246d: and rcx, r10
    rcx = t106;

    // 0x1418a2474: adc r13d, 0
    r13 = t107;

    // 0x1418a2478: shl r13, 0x25
    r13 = t108;

    // 0x1418a247c: or r13, rcx
    r13 = t109;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v6864;

    // 0x1418a249a: mov rdx, rcx
    rdx = v7064;

    // 0x1418a24b4: add r14, r8
    r14 = v7096;

    // 0x1418a24e9: add r8, rdx
    r8 = v7154;

    // 0x1418a24f3: mov rcx, r9
    rcx = v6864;

    // 0x1418a24f6: sub rcx, r13
    rcx = t110;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v6102;

    // 0x1418a2525: mov rdx, r8
    rdx = v7232;

    // 0x1418a2574: mov rdi, rax
    rdi = v7351;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6560;

    // 0x1418a258d: mov r12, r14
    r12 = v7361;

    // 0x1418a2597: mov rdx, r12
    rdx = v7385;

    // 0x1418a25a5: mov r15, r12
    r15 = v7385;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7361;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7465;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7465;

    // 0x1418a25fd: mov r8, r14
    r8 = v7361;

    // 0x1418a2607: mov rdx, r8
    rdx = v7531;

    // 0x1418a260e: mov r9, r8
    r9 = v7531;

    // 0x1418a2663: mov rdx, r14
    rdx = v7361;

    // 0x1418a266d: mov r8, rdx
    r8 = v7661;

    // 0x1418a2674: mov r9, rdx
    r9 = v7661;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6279;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v6089;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v6271;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6380;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6445;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v6876;

    // 0x1418a2714: mov rdx, r14
    rdx = v7861;

    // 0x1418a271b: mov r8, r14
    r8 = v7861;

    // 0x1418a275d: mov rsi, r10
    rsi = v7787;

    // 0x1418a2760: mov r15, r10
    r15 = v7787;

    // 0x1418a276a: mov rdx, r15
    rdx = v7970;

    // 0x1418a2771: mov r10, r15
    r10 = v7970;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6990;

    // 0x1418a2797: mov r8, rsi
    r8 = v7959;

    // 0x1418a279a: mov r12, rsi
    r12 = v7959;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8031;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8031;

    // 0x1418a27d3: mov r8, r12
    r8 = v8022;

    // 0x1418a27dd: mov rdx, r8
    rdx = v8104;

    // 0x1418a27e4: mov r9, r8
    r9 = v8104;

    // 0x1418a27fe: mov r14, rcx
    r14 = v8139;

    // 0x1418a2835: mov r8, r12
    r8 = v8022;

    // 0x1418a283f: mov rdx, r8
    rdx = v8217;

    // 0x1418a2846: mov r9, r8
    r9 = v8217;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7595;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v6744;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7202;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7748;

    // 0x1418a28b9: mov r8, r10
    r8 = v8371;

    // 0x1418a28bc: xor r8, rsi
    r8 = v8369;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8382;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8382;

    // 0x1418a28ef: mov r9, r10
    r9 = v8371;

    // 0x1418a28f2: xor r9, r8
    r9 = v8443;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8454;

    // 0x1418a2900: mov rsi, r9
    rsi = v8454;

    // 0x1418a292e: mov r8, r10
    r8 = v8371;

    // 0x1418a2931: mov r11, r10
    r11 = v8371;

    // 0x1418a2934: xor r8, rdi
    r8 = v8514;

    // 0x1418a293b: mov rdx, r8
    rdx = v8527;

    // 0x1418a2942: mov r10, r8
    r10 = v8527;

    // 0x1418a297c: mov r13, r14
    r13 = v8331;

    // 0x1418a297f: sub rdi, r14
    rdi = v8609;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8613;

    // 0x1418a2997: mov r10, r11
    r10 = v8518;

    // 0x1418a299a: mov r14, r11
    r14 = v8518;

    // 0x1418a299d: xor r10, r9
    r10 = v8634;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8647;

    // 0x1418a29ab: mov r11, r10
    r11 = v8647;

    // 0x1418a29d7: mov r10, rdx
    r10 = v8722;

    // 0x1418a29e7: mov r9, r14
    r9 = v8638;

    // 0x1418a29ea: xor r9, r8
    r9 = v8728;

    // 0x1418a29f1: mov rdx, r9
    rdx = v8739;

    // 0x1418a29f8: mov r11, r9
    r11 = v8739;

    // 0x1418a2a1d: add rdi, r13
    rdi = v8621;

    // 0x1418a2a20: mov rax, r11
    rax = v8801;

    // 0x1418a2a37: mov r10, rcx
    r10 = v8847;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7722;

    // 0x1418a2a48: mov r9, r14
    r9 = v8855;

    // 0x1418a2a4b: xor r9, r8
    r9 = t111;

    // 0x1418a2a4e: imul r9, r8
    r9 = t112;

    // 0x1418a2a52: mov rdx, r9
    rdx = v8866;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t113;

    // 0x1418a2a60: mov rsi, r9
    rsi = v8866;

    // 0x1418a2a65: shr rsi, cl
    rsi = t114;

    // 0x1418a2a68: mov ecx, edx
    rcx = t115;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t116;

    // 0x1418a2a6d: add r10, rdi
    r10 = v8819;

    // 0x1418a2a70: mov r11, r10
    r11 = v8917;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v8855;

    // 0x1418a2a80: xor rbx, r10
    rbx = t117;

    // 0x1418a2a83: imul rbx, r10
    rbx = t118;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v8938;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t119;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v8938;

    // 0x1418a2a93: shr rdi, cl
    rdi = t120;

    // 0x1418a2a96: mov ecx, edx
    rcx = t121;

    // 0x1418a2a98: shr rdi, cl
    rdi = t122;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t123;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t124;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t125;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t126;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t127;

    // 0x1418a2ab6: mov r9, r14
    r9 = v8855;

    // 0x1418a2ab9: xor r9, r8
    r9 = t128;

    // 0x1418a2abc: imul r9, r8
    r9 = t129;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9012;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t130;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9012;

    // 0x1418a2acc: shr r10, cl
    r10 = t131;

    // 0x1418a2acf: mov ecx, edx
    rcx = t132;

    // 0x1418a2ad1: shr r10, cl
    r10 = t133;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t134;

    // 0x1418a2ae1: xor r10, r9
    r10 = t135;

    // 0x1418a2ae4: imul r10, r8
    r10 = t136;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t137;

    // 0x1418a2af5: xor rdx, r10
    rdx = t138;

    // 0x1418a2af8: mov r8, rdx
    r8 = v9075;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8344;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t139;

    // 0x1418a2b1c: mov r15, r11
    r15 = v8925;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v9112;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v9135;

    // 0x1418a2b31: or r8, rcx
    r8 = t140;

    // 0x1418a2b3b: sete bl
    rbx = t141;

    // 0x1418a2b48: mov r8, r14
    r8 = v8855;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t142;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t143;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9183;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t144;

    // 0x1418a2b59: mov r9, r8
    r9 = v9183;

    // 0x1418a2b5e: shr r9, cl
    r9 = t145;

    // 0x1418a2b61: mov ecx, edx
    rcx = t146;

    // 0x1418a2b63: shr r9, cl
    r9 = t147;

    // 0x1418a2b66: xor r9, r8
    r9 = t148;

    // 0x1418a2b69: imul r9, rsi
    r9 = t149;

    // 0x1418a2b6d: and bl, r10b
    rbx = t150;

    // 0x1418a2b70: xor r9, rdi
    r9 = t151;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t152;

    // 0x1418a2b89: sete cl
    rcx = t153;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9269;

    // 0x1418a2b99: mov r8, r14
    r8 = v8855;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t154;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t155;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9284;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t156;

    // 0x1418a2baa: mov r11, r8
    r11 = v9284;

    // 0x1418a2baf: shr r11, cl
    r11 = t157;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t158;

    // 0x1418a2bb4: shr r11, cl
    r11 = t159;

    // 0x1418a2bb7: movzx eax, bl
    rax = t160;

    // 0x1418a2bba: and r9d, eax
    r9 = t161;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9323;

    // 0x1418a2bc4: xor r11, r8
    r11 = t162;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t163;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t164;

    // 0x1418a2bd5: mov rax, r11
    rax = v9354;

    // 0x1418a2bd8: sub rax, r15
    rax = t165;

    // 0x1418a2bdb: mov r14, r15
    r14 = v9120;

    // 0x1418a2be2: sub rax, r13
    rax = t166;

    // 0x1418a2bef: add r13, rax
    r13 = t167;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8022;

    // 0x1418a2bff: mov r8, r12
    r8 = v8022;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9426;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v6744;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9426;

    // 0x1418a2c39: mov r8, r12
    r8 = v8022;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9500;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9500;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8022;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9571;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9571;

    // 0x1418a2cad: imul r13, r10
    r13 = t168;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t169;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t170;

    // 0x1418a2cb8: and dl, r15b
    rdx = t171;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9135;

    // 0x1418a2cbf: add rsi, r13
    rsi = t172;

    // 0x1418a2cc2: add rsi, r14
    rsi = t173;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t174;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v9721;

    // 0x1418a2d02: mov r15, r12
    r15 = v9721;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7104;

    // 0x1418a2d56: mov r8, r11
    r8 = v9813;

    // 0x1418a2d5d: mov r12, r11
    r12 = v9813;

    // 0x1418a2d7b: mov rax, r12
    rax = v9866;

    // 0x1418a2d86: sub rax, r13
    rax = t175;

    // 0x1418a2d89: sub rax, rdi
    rax = v9891;

    // 0x1418a2d96: add rcx, rax
    rcx = t176;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t177;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v9917;

    // 0x1418a2daa: add rax, rsi
    rax = t178;

    // 0x1418a2db1: add rax, rcx
    rax = v9935;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v6744;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9800;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7709;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10003;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9675;

    // 0x1418a2e00: or r9, r14
    r9 = v9848;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9323;

    // 0x1418a2e07: imul rax, r9
    rax = t179;

    // 0x1418a2e0b: add rax, rsi
    rax = v10071;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7722;

    // 0x1418a2e16: sub rax, rdx
    rax = t180;

    // 0x1418a2e23: add rsi, rax
    rsi = t181;

    // 0x1418a2e33: imul rsi, r9
    rsi = t182;

    // 0x1418a2e37: add r13, rsi
    r13 = t183;

    // 0x1418a2e3a: or r14, r8
    r14 = v10024;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9251;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t184;

    // 0x1418a2e4b: setne bl
    rbx = t185;

    // 0x1418a2e4e: or bl, dil
    rbx = t185;

    // 0x1418a2e51: and bl, r10b
    rbx = t186;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t187;

    // 0x1418a2e58: or r8, r14
    r8 = v10170;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t188;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t189;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9800;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10242;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v7735;

    // 0x1418a2ea4: sub rax, r15
    rax = v10256;

    // 0x1418a2ea7: imul rax, r9
    rax = t190;

    // 0x1418a2eab: add rax, r15
    rax = v10266;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8022;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7748;

    // 0x1418a2ed9: add r15, r14
    r15 = v10293;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8270;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7173;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8193;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v7832;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v10348;

    // 0x1418a2f22: or rcx, rax
    rcx = v10355;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8596;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v10369;

    // 0x1418a2f31: or rcx, rax
    rcx = v10362;

    // 0x1418a2f34: mov rax, r15
    rax = v10305;

    // 0x1418a2f37: imul rcx, r15
    rcx = v10305;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8005;

    // 0x1418a2f45: add rbx, r14
    rbx = v10402;

    // 0x1418a2f50: sub rax, rbx
    rax = v10424;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9323;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10440;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7774;

    // 0x1418a2f6a: add rsi, r14
    rsi = v10455;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v10459;

    // 0x1418a2f73: add rcx, rbx
    rcx = v10420;

    // 0x1418a2f76: sub rsi, rax
    rsi = v10475;

    // 0x1418a2f79: add rcx, rax
    rcx = v10449;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10507;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t191;

    // 0x1418a2f96: imul rsi, r8
    rsi = t192;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t193;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7761;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10537;

    // 0x1418a2fab: imul rax, r9
    rax = t194;

    // 0x1418a2faf: add rax, rdi
    rax = v10547;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10453;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10453;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7288;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7314;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7435;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v6279;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v9947;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v10075;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10270;

    // 0x1418a3069: mov rdx, rcx
    rdx = v10797;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8311;

    // 0x1418a307a: add rdx, rsi
    rdx = v10790;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7696;

    // 0x1418a3081: mov rsi, r8
    rsi = v10823;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t195;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10371;

    // 0x1418a309f: imul rdi, r9
    rdi = v10845;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t196;

    // 0x1418a30b3: add rdi, rsi
    rdi = t197;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9323;

    // 0x1418a30ba: imul rdi, rax
    rdi = t198;

    // 0x1418a30be: add rdi, rdx
    rdi = t199;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t200;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v9848;

    // 0x1418a30cc: add rcx, rdi
    rcx = v10891;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v7060;

    // 0x1418a30e1: mov rdi, r8
    rdi = v10823;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v10938;

    // 0x1418a30f8: add rsi, rcx
    rsi = v10934;

    // 0x1418a3108: imul rcx, r9
    rcx = v10964;

    // 0x1418a3123: add rsi, rdx
    rsi = v10994;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7575;

    // 0x1418a3155: imul rsi, r9
    rsi = v11049;

    // 0x1418a317d: add rdx, rdi
    rdx = v11089;

    // 0x1418a319d: add rcx, rdx
    rcx = v11027;

    // 0x1418a31bf: add rdx, rcx
    rdx = v11159;

    // 0x1418a31c2: imul rdx, r9
    rdx = v11161;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11183;

    // 0x1418a31eb: imul rdi, rax
    rdi = t201;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t202;

    // 0x1418a31fc: add r8, rcx
    r8 = t203;

    // 0x1418a3212: sub rcx, r8
    rcx = v11217;

    // 0x1418a3215: add rcx, r9
    rcx = t204;

    // 0x1418a321c: add r10, rbx
    r10 = v10932;

    // 0x1418a3225: add r10, rdi
    r10 = t205;

    // 0x1418a3228: add r10, r8
    r10 = v11289;

    // 0x1418a322b: add r10, rcx
    r10 = v11297;

    // 0x1418a3238: add rcx, r10
    rcx = t206;

    // 0x1418a323b: add rcx, r14
    rcx = t207;

    // 0x1418a323e: mov r12, r11
    r12 = v10668;

    // 0x1418a3248: pop rbp
    rbp = v6702;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11331;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10683;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10128;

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
    r9 = v10718;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10511;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10529;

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
    rdx = v10551;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11365;

    // 0x14014ff7b: mov rax, rcx
    rax = v11359;

    // 0x14014ff88: mov r10, rsi
    r10 = v11493;

    // 0x14014ff8b: imul r10, r8
    r10 = t208;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11501;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t209;

    // 0x14014ff96: mov rcx, r10
    rcx = v11501;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t210;

    // 0x14014ff9d: shr rbx, cl
    rbx = t211;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11415;

    // 0x14014ffa3: xor rbx, r10
    rbx = t212;

    // 0x14014ffa6: imul rbx, r8
    rbx = t213;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t214;

    // 0x14014ffad: shl rax, 0x30
    rax = t215;

    // 0x14014ffb1: or rax, r9
    rax = t216;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t217;

    // 0x14014ffc9: neg rcx
    rcx = t218;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t219;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t220;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t221;

    // 0x14014fff8: imul rdx, rbx
    rdx = t222;

    // 0x140150003: sub r9, rdx
    r9 = t223;

    // 0x140150006: mov rdx, rax
    rdx = v11557;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11620;

    // 0x140097d94: mov rax, rcx
    rax = v11597;

    // 0x140097da1: mov r10, rcx
    r10 = v11597;

    // 0x140097da4: imul r10, rdx
    r10 = t224;

    // 0x140097da8: mov rsi, r10
    rsi = v11678;

    // 0x140097dab: shr rsi, 0x20
    rsi = t225;

    // 0x140097daf: mov rcx, r10
    rcx = v11678;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t226;

    // 0x140097db6: shr rsi, cl
    rsi = t227;

    // 0x140097db9: xor rsi, r10
    rsi = t228;

    // 0x140097dbc: imul rsi, rdx
    rsi = t229;

    // 0x140097dc0: xor rsi, rax
    rsi = t230;

    // 0x140097dcd: imul rax, rsi
    rax = t231;

    // 0x140097ddb: xor rcx, rax
    rcx = t232;

    // 0x140097de8: imul rax, rsi
    rax = t233;

    // 0x140097df6: xor r11, rax
    r11 = t234;

    // 0x140097e03: imul rax, rsi
    rax = t235;

    // 0x140097e11: xor rsi, rax
    rsi = t236;

    // 0x140097e14: mov r10, rcx
    r10 = v11733;

    // 0x140097e1c: mov rax, r10
    rax = v11770;

    // 0x140097e1f: mul r9
    rax = t237;
    rdx = t238;

    // 0x140097e22: div r8
    rax = t239;
    rdx = t240;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t241;
    *(uint8_t*)0x7fff001fee4e = t242;
    *(uint8_t*)0x7fff001fee4d = t243;
    *(uint8_t*)0x7fff001fee4c = t244;
    *(uint8_t*)0x7fff001fee4b = t245;
    *(uint8_t*)0x7fff001fee4a = t246;
    *(uint8_t*)0x7fff001fee49 = t247;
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
    *(uint8_t*)0x7fff001fee77 = t248;
    *(uint8_t*)0x7fff001fee76 = t249;
    *(uint8_t*)0x7fff001fee75 = t250;
    *(uint8_t*)0x7fff001fee74 = t251;
    *(uint8_t*)0x7fff001fee73 = t252;
    *(uint8_t*)0x7fff001fee72 = t253;
    *(uint8_t*)0x7fff001fee71 = t254;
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
    *(uint8_t*)0x7fff001fee97 = t255;
    *(uint8_t*)0x7fff001fee96 = t256;
    *(uint8_t*)0x7fff001fee95 = t257;
    *(uint8_t*)0x7fff001fee94 = t258;
    *(uint8_t*)0x7fff001fee93 = t259;
    *(uint8_t*)0x7fff001fee92 = t260;
    *(uint8_t*)0x7fff001fee91 = t261;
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
    *(uint8_t*)0x7fff001feecf = t262;
    *(uint8_t*)0x7fff001feece = t263;
    *(uint8_t*)0x7fff001feecd = t264;
    *(uint8_t*)0x7fff001feecc = t265;
    *(uint8_t*)0x7fff001feecb = t266;
    *(uint8_t*)0x7fff001feeca = t267;
    *(uint8_t*)0x7fff001feec9 = t268;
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
    *(uint8_t*)0x7fff001fee27 = t269;
    *(uint8_t*)0x7fff001fee26 = t270;
    *(uint8_t*)0x7fff001fee25 = t271;
    *(uint8_t*)0x7fff001fee24 = t272;
    *(uint8_t*)0x7fff001fee23 = t273;
    *(uint8_t*)0x7fff001fee22 = t274;
    *(uint8_t*)0x7fff001fee21 = t275;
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
    *(uint8_t*)0x7fff001fef2f = t276;
    *(uint8_t*)0x7fff001fef2e = t277;
    *(uint8_t*)0x7fff001fef2d = t278;
    *(uint8_t*)0x7fff001fef2c = t279;
    *(uint8_t*)0x7fff001fef2b = t280;
    *(uint8_t*)0x7fff001fef2a = t281;
    *(uint8_t*)0x7fff001fef29 = t282;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t283;
    *(uint8_t*)0x7fff001fef3e = t284;
    *(uint8_t*)0x7fff001fef3d = t285;
    *(uint8_t*)0x7fff001fef3c = t286;
    *(uint8_t*)0x7fff001fef3b = t287;
    *(uint8_t*)0x7fff001fef3a = t288;
    *(uint8_t*)0x7fff001fef39 = t289;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t290;
    *(uint8_t*)0x7fff001fef46 = t291;
    *(uint8_t*)0x7fff001fef45 = t292;
    *(uint8_t*)0x7fff001fef44 = t293;
    *(uint8_t*)0x7fff001fef43 = t294;
    *(uint8_t*)0x7fff001fef42 = t295;
    *(uint8_t*)0x7fff001fef41 = t296;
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
    *(uint8_t*)0x7fff001fef67 = t297;
    *(uint8_t*)0x7fff001fef66 = t298;
    *(uint8_t*)0x7fff001fef65 = t299;
    *(uint8_t*)0x7fff001fef64 = t300;
    *(uint8_t*)0x7fff001fef63 = t301;
    *(uint8_t*)0x7fff001fef62 = t302;
    *(uint8_t*)0x7fff001fef61 = t303;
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
    *(uint8_t*)0x7fff001fef97 = t304;
    *(uint8_t*)0x7fff001fef96 = t305;
    *(uint8_t*)0x7fff001fef95 = t306;
    *(uint8_t*)0x7fff001fef94 = t307;
    *(uint8_t*)0x7fff001fef93 = t308;
    *(uint8_t*)0x7fff001fef92 = t309;
    *(uint8_t*)0x7fff001fef91 = t310;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t311;
    *(uint8_t*)0x7fff001fef9e = t312;
    *(uint8_t*)0x7fff001fef9d = t313;
    *(uint8_t*)0x7fff001fef9c = t314;
    *(uint8_t*)0x7fff001fef9b = t315;
    *(uint8_t*)0x7fff001fef9a = t316;
    *(uint8_t*)0x7fff001fef99 = t317;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t318;
    *(uint8_t*)0x7fff001fefb6 = t319;
    *(uint8_t*)0x7fff001fefb5 = t320;
    *(uint8_t*)0x7fff001fefb4 = t321;
    *(uint8_t*)0x7fff001fefb3 = t322;
    *(uint8_t*)0x7fff001fefb2 = t323;
    *(uint8_t*)0x7fff001fefb1 = t324;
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

    // 0x1403e551b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140eadbcd: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140eadbdb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140eadbed: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140eadbff: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140eadc14: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1409aa2b1: push rbp
    *(uint8_t*)0x7fff001fee37 = t297;
    *(uint8_t*)0x7fff001fee36 = t298;
    *(uint8_t*)0x7fff001fee35 = t299;
    *(uint8_t*)0x7fff001fee34 = t300;
    *(uint8_t*)0x7fff001fee33 = t301;
    *(uint8_t*)0x7fff001fee32 = t302;
    *(uint8_t*)0x7fff001fee31 = t303;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1409aa398: mov qword ptr [rsp + 0x70], r15
    *(uint64_t*)0x7fff001fedc8 = v2909;

    // 0x1409aa416: cmp r14, rax
    *(bytes<0>*)<sym> = 0x97ce4247f7f081dd;

    // 0x1409aa423: mov qword ptr [rsp + 0x68], rax
    *(uint64_t*)0x7fff001fedc0 = v3230;

    // 0x1409aa438: cmp r13, rax
    *(bytes<0>*)<sym> = 0xd657a51a0169a73e;

    // 0x1409aa46c: mov ecx, edx
    *(bytes<0>*)<sym> = t325;

    // 0x1409aa495: mov ecx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x1409aa4d5: mov ecx, edx
    *(bytes<0>*)<sym> = t327;

    // 0x1409aa514: mov ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x1409aa56e: mov qword ptr [rsp + 0x38], rbx
    *(uint64_t*)0x7fff001fed90 = v3631;

    // 0x1409aa622: mov qword ptr [rsp + 0x60], r15
    *(uint64_t*)0x7fff001fedb8 = v3739;

    // 0x1409aa65b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xeaf4ba5d14d1384b;

    // 0x1409aa67f: mov qword ptr [rsp + 0x10], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1409aa697: mov qword ptr [rsp + 0xd0], rbx
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v3989;

    // 0x1409aa6a9: mov qword ptr [rsp + 0x30], r15
    *(uint64_t*)0x7fff001fed88 = v4018;

    // 0x1409aa6d4: cmp rbp, rax
    *(bytes<0>*)<sym> = 0xa47c2cc881219d9e;

    // 0x1409aa7a2: mov qword ptr [rsp + 0x58], r9
    *(uint64_t*)0x7fff001fedb0 = v4315;

    // 0x1409aa7b4: mov qword ptr [rsp], r15
    *(uint64_t*)0x7fff001fed58 = v4097;

    // 0x1409aa803: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x76e28df7e4e3d1;

    // 0x1409aa838: mov qword ptr [rsp + 8], r10
    *(uint64_t*)0x7fff001fed60 = v4501;

    // 0x1409aa850: mov qword ptr [rsp + 0x18], r12
    *(uint64_t*)0x7fff001fed70 = v4354;

    // 0x1409aa866: mov qword ptr [rsp + 0x20], r15
    *(uint64_t*)0x7fff001fed78 = v4576;

    // 0x1409aa878: cmp rbp, rax
    *(bytes<0>*)<sym> = 0x3f32a86f3314b63c;

    // 0x1409aa87f: mov qword ptr [rsp + 0x40], r14
    *(uint64_t*)0x7fff001fed98 = v4608;

    // 0x1409aa8b0: mov qword ptr [rsp + 0x28], rbp
    *(uint64_t*)0x7fff001fed80 = v3297;

    // 0x1409aa91f: mov qword ptr [rsp + 0x48], r10
    *(uint64_t*)0x7fff001feda0 = v4714;

    // 0x1409aa9b5: mov qword ptr [rsp + 0x50], rdx
    *(uint64_t*)0x7fff001feda8 = v4974;

    // 0x1409aa9ec: mov ecx, edx
    *(bytes<0>*)<sym> = t329;

    // 0x1409aaa14: mov ecx, r13d
    *(bytes<0>*)<sym> = t330;

    // 0x1409aaa4e: mov ecx, edx
    *(bytes<0>*)<sym> = t331;

    // 0x1409aaa8a: mov ecx, edx
    *(bytes<0>*)<sym> = t332;

    // 0x1409aaabf: movzx ecx, cl
    *(bytes<0>*)<sym> = t333;
    *(bytes<0>*)<sym> = t334;

    // 0x1409aab50: mov qword ptr [rsp + 0xa8], rax
    *(uint64_t*)0x7fff001fee00 = v5426;

    // 0x1409aab61: mov qword ptr [rsp + 0x30], rdi
    *(uint64_t*)0x7fff001fed88 = v5441;

    // 0x1409aab69: mov qword ptr [rsp + 0x78], rdi
    *(uint64_t*)0x7fff001fedd0 = v5470;

    // 0x1409aab8f: mov qword ptr [rsp + 0x80], r8
    *(uint64_t*)0x7fff001fedd8 = v5404;

    // 0x1409aabaa: mov qword ptr [rsp + 0x40], r9
    *(uint64_t*)0x7fff001fed98 = v5301;

    // 0x1409aabb6: mov qword ptr [rsp], rcx
    *(uint64_t*)0x7fff001fed58 = v5585;

    // 0x1409aabc9: mov qword ptr [rsp + 0xa0], rcx
    *(uint64_t*)0x7fff001fedf8 = v5610;

    // 0x1409aabe5: mov qword ptr [rsp + 0x98], r9
    *(uint64_t*)0x7fff001fedf0 = v5633;

    // 0x1409aabff: mov qword ptr [rsp + 0x88], rdi
    *(uint64_t*)0x7fff001fede0 = v5658;

    // 0x1409aac15: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001fede8 = v5675;

    // 0x1409aac30: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001feda0 = v5710;

    // 0x1409aac39: mov qword ptr [rsp + 0x20], rbx
    *(uint64_t*)0x7fff001fed78 = v5725;

    // 0x1409aac43: mov qword ptr [rsp + 0xc8], rdi
    *(uint64_t*)0x7fff001fee20 = v5740;

    // 0x1409aac6a: mov qword ptr [rsp + 0xb0], rdx
    *(uint64_t*)0x7fff001fee08 = v5785;

    // 0x1409aac8e: mov qword ptr [rsp + 0xc0], rdx
    *(uint64_t*)0x7fff001fee18 = v5808;

    // 0x1409aacb2: mov qword ptr [rsp + 0x18], rdx
    *(uint64_t*)0x7fff001fed70 = v5831;

    // 0x1409aacc5: mov qword ptr [rsp + 0xb8], rdx
    *(uint64_t*)0x7fff001fee10 = v5848;

    // 0x1409aacec: mov qword ptr [rsp + 8], rcx
    *(uint64_t*)0x7fff001fed60 = v5879;

    // 0x1409aad2d: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fed87 = t335;
    *(uint8_t*)0x7fff001fed86 = t336;
    *(uint8_t*)0x7fff001fed85 = t337;
    *(uint8_t*)0x7fff001fed84 = t338;
    *(uint8_t*)0x7fff001fed83 = t339;
    *(uint8_t*)0x7fff001fed82 = t340;
    *(uint8_t*)0x7fff001fed81 = t341;
    *(uint64_t*)0x7fff001fed80 = v5935;

    // 0x1409aad63: mov qword ptr [rsp + 0x38], rax
    *(uint64_t*)0x7fff001fed90 = v5998;

    // 0x1409aadb5: mov qword ptr [rdi], r12
    *(uint64_t*)0x7fff001fee40 = v6089;

    // 0x1409aadde: mov qword ptr [rdi + 0xa8], r9
    *(uint64_t*)0x7fff001feee8 = v6102;

    // 0x1409aae5f: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v6271;

    // 0x1409aae88: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t342;
    *(uint8_t*)0x7fff001fef66 = t343;
    *(uint8_t*)0x7fff001fef65 = t344;
    *(uint8_t*)0x7fff001fef64 = t345;
    *(uint8_t*)0x7fff001fef63 = t346;
    *(uint8_t*)0x7fff001fef62 = t347;
    *(uint8_t*)0x7fff001fef61 = t348;
    *(uint64_t*)0x7fff001fef60 = v6308;

    // 0x1409aaec3: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6380;

    // 0x1409aaef0: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6445;

    // 0x1409aaf5a: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v6560;

    // 0x1409aaf7c: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6589;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t349;
    *(uint8_t*)0x7fff001fee36 = t350;
    *(uint8_t*)0x7fff001fee35 = t351;
    *(uint8_t*)0x7fff001fee34 = t352;
    *(uint8_t*)0x7fff001fee33 = t353;
    *(uint8_t*)0x7fff001fee32 = t354;
    *(uint8_t*)0x7fff001fee31 = t355;
    *(uint64_t*)0x7fff001fee30 = v6702;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t356;
    *(uint8_t*)0x7fff001fece6 = t357;
    *(uint8_t*)0x7fff001fece5 = t358;
    *(uint8_t*)0x7fff001fece4 = t359;
    *(uint8_t*)0x7fff001fece3 = t360;
    *(uint8_t*)0x7fff001fece2 = t361;
    *(uint8_t*)0x7fff001fece1 = t362;
    *(uint64_t*)0x7fff001fece0 = v6731;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t363;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t364;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t365;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v6876;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t366;
    *(uint8_t*)0x7fff001fecee = t367;
    *(uint8_t*)0x7fff001feced = t368;
    *(uint8_t*)0x7fff001fecec = t369;
    *(uint8_t*)0x7fff001feceb = t370;
    *(uint8_t*)0x7fff001fecea = t371;
    *(uint8_t*)0x7fff001fece9 = t372;
    *(uint64_t*)0x7fff001fece8 = v6910;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t373;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t374;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6990;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t375;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t376;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v7104;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7060;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7173;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7202;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v7217;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v7232;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v7288;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7314;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6744;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6279;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7435;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v7575;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v7595;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7637;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v7696;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t377;
    *(uint8_t*)0x7fff001fede6 = t378;
    *(uint8_t*)0x7fff001fede5 = t379;
    *(uint8_t*)0x7fff001fede4 = t380;
    *(uint8_t*)0x7fff001fede3 = t381;
    *(uint8_t*)0x7fff001fede2 = t382;
    *(uint8_t*)0x7fff001fede1 = t383;
    *(uint64_t*)0x7fff001fede0 = v7709;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t384;
    *(uint8_t*)0x7fff001fedd6 = t385;
    *(uint8_t*)0x7fff001fedd5 = t386;
    *(uint8_t*)0x7fff001fedd4 = t387;
    *(uint8_t*)0x7fff001fedd3 = t388;
    *(uint8_t*)0x7fff001fedd2 = t389;
    *(uint8_t*)0x7fff001fedd1 = t390;
    *(uint64_t*)0x7fff001fedd0 = v7722;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t391;
    *(uint8_t*)0x7fff001fedde = t392;
    *(uint8_t*)0x7fff001feddd = t393;
    *(uint8_t*)0x7fff001feddc = t394;
    *(uint8_t*)0x7fff001feddb = t395;
    *(uint8_t*)0x7fff001fedda = t396;
    *(uint8_t*)0x7fff001fedd9 = t397;
    *(uint64_t*)0x7fff001fedd8 = v7735;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7748;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t398;
    *(uint8_t*)0x7fff001fed36 = t399;
    *(uint8_t*)0x7fff001fed35 = t400;
    *(uint8_t*)0x7fff001fed34 = t401;
    *(uint8_t*)0x7fff001fed33 = t402;
    *(uint8_t*)0x7fff001fed32 = t403;
    *(uint8_t*)0x7fff001fed31 = t404;
    *(uint64_t*)0x7fff001fed30 = v7761;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v7774;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v7832;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v7928;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8005;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v8139;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8193;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v8270;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8311;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8005;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8596;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8772;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8801;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t405;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t406;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t407;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9122;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v9135;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t408;
    *(uint8_t*)0x7fff001fed9e = t409;
    *(uint8_t*)0x7fff001fed9d = t410;
    *(uint8_t*)0x7fff001fed9c = t411;
    *(uint8_t*)0x7fff001fed9b = t412;
    *(uint8_t*)0x7fff001fed9a = t413;
    *(uint8_t*)0x7fff001fed99 = t414;
    *(uint64_t*)0x7fff001fed98 = v9152;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t415;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t416;
    *(uint8_t*)0x7fff001feda6 = t417;
    *(uint8_t*)0x7fff001feda5 = t418;
    *(uint8_t*)0x7fff001feda4 = t419;
    *(uint8_t*)0x7fff001feda3 = t420;
    *(uint8_t*)0x7fff001feda2 = t421;
    *(uint8_t*)0x7fff001feda1 = t422;
    *(uint64_t*)0x7fff001feda0 = v9251;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t423;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t424;
    *(bytes<0>*)<sym> = t425;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t426;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t427;
    *(uint8_t*)0x7fff001fee1e = t428;
    *(uint8_t*)0x7fff001fee1d = t429;
    *(uint8_t*)0x7fff001fee1c = t430;
    *(uint8_t*)0x7fff001fee1b = t431;
    *(uint8_t*)0x7fff001fee1a = t432;
    *(uint8_t*)0x7fff001fee19 = t433;
    *(uint64_t*)0x7fff001fee18 = v9323;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t434;
    *(uint8_t*)0x7fff001fed96 = t435;
    *(uint8_t*)0x7fff001fed95 = t436;
    *(uint8_t*)0x7fff001fed94 = t437;
    *(uint8_t*)0x7fff001fed93 = t438;
    *(uint8_t*)0x7fff001fed92 = t439;
    *(uint8_t*)0x7fff001fed91 = t440;
    *(uint64_t*)0x7fff001fed90 = v9354;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v9120;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t441;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9675;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v8022;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t442;
    *(uint8_t*)0x7fff001fee0e = t443;
    *(uint8_t*)0x7fff001fee0d = t444;
    *(uint8_t*)0x7fff001fee0c = t445;
    *(uint8_t*)0x7fff001fee0b = t446;
    *(uint8_t*)0x7fff001fee0a = t447;
    *(uint8_t*)0x7fff001fee09 = t448;
    *(uint64_t*)0x7fff001fee08 = v9947;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9848;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t449;
    *(uint8_t*)0x7fff001fede6 = t450;
    *(uint8_t*)0x7fff001fede5 = t451;
    *(uint8_t*)0x7fff001fede4 = t452;
    *(uint8_t*)0x7fff001fede3 = t453;
    *(uint8_t*)0x7fff001fede2 = t454;
    *(uint8_t*)0x7fff001fede1 = t455;
    *(uint64_t*)0x7fff001fede0 = v10075;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t456;
    *(bytes<0>*)<sym> = t457;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t458;
    *(uint8_t*)0x7fff001fedde = t459;
    *(uint8_t*)0x7fff001feddd = t460;
    *(uint8_t*)0x7fff001feddc = t461;
    *(uint8_t*)0x7fff001feddb = t462;
    *(uint8_t*)0x7fff001fedda = t463;
    *(uint8_t*)0x7fff001fedd9 = t464;
    *(uint64_t*)0x7fff001fedd8 = v10270;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10371;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10619;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t465;
    *(uint8_t*)0x7fff001fee46 = t466;
    *(uint8_t*)0x7fff001fee45 = t467;
    *(uint8_t*)0x7fff001fee44 = t468;
    *(uint8_t*)0x7fff001fee43 = t469;
    *(uint8_t*)0x7fff001fee42 = t470;
    *(uint8_t*)0x7fff001fee41 = t471;
    *(uint64_t*)0x7fff001fee40 = v10670;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
    *(uint64_t*)0x7fff001fee48 = v10683;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
    *(uint64_t*)0x7fff001fee70 = v10128;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t486;
    *(uint8_t*)0x7fff001feeee = t487;
    *(uint8_t*)0x7fff001feeed = t488;
    *(uint8_t*)0x7fff001feeec = t489;
    *(uint8_t*)0x7fff001feeeb = t490;
    *(uint8_t*)0x7fff001feeea = t491;
    *(uint8_t*)0x7fff001feee9 = t492;
    *(uint64_t*)0x7fff001feee8 = v10189;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t493;
    *(uint8_t*)0x7fff001fef2e = t494;
    *(uint8_t*)0x7fff001fef2d = t495;
    *(uint8_t*)0x7fff001fef2c = t496;
    *(uint8_t*)0x7fff001fef2b = t497;
    *(uint8_t*)0x7fff001fef2a = t498;
    *(uint8_t*)0x7fff001fef29 = t499;
    *(uint64_t*)0x7fff001fef28 = v10718;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v10511;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t500;
    *(uint8_t*)0x7fff001fef66 = t501;
    *(uint8_t*)0x7fff001fef65 = t502;
    *(uint8_t*)0x7fff001fef64 = t503;
    *(uint8_t*)0x7fff001fef63 = t504;
    *(uint8_t*)0x7fff001fef62 = t505;
    *(uint8_t*)0x7fff001fef61 = t506;
    *(uint64_t*)0x7fff001fef60 = v10529;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t507;
    *(uint8_t*)0x7fff001fefb6 = t508;
    *(uint8_t*)0x7fff001fefb5 = t509;
    *(uint8_t*)0x7fff001fefb4 = t510;
    *(uint8_t*)0x7fff001fefb3 = t511;
    *(uint8_t*)0x7fff001fefb2 = t512;
    *(uint8_t*)0x7fff001fefb1 = t513;
    *(uint64_t*)0x7fff001fefb0 = v10551;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t514;
    *(uint8_t*)0x7fff001fefde = t515;
    *(uint8_t*)0x7fff001fefdd = t516;
    *(uint8_t*)0x7fff001fefdc = t517;
    *(uint8_t*)0x7fff001fefdb = t518;
    *(uint8_t*)0x7fff001fefda = t519;
    *(uint8_t*)0x7fff001fefd9 = t520;
    *(uint64_t*)0x7fff001fefd8 = v10913;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v11006;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v11101;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v11134;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t521;
    *(uint8_t*)0x7fff001feff6 = t522;
    *(uint8_t*)0x7fff001feff5 = t523;
    *(uint8_t*)0x7fff001feff4 = t524;
    *(uint8_t*)0x7fff001feff3 = t525;
    *(uint8_t*)0x7fff001feff2 = t526;
    *(uint8_t*)0x7fff001feff1 = t527;
    *(uint64_t*)0x7fff001feff0 = v11371;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t528;
    *(uint8_t*)0x7fff001fefee = t529;
    *(uint8_t*)0x7fff001fefed = t530;
    *(uint8_t*)0x7fff001fefec = t531;
    *(uint8_t*)0x7fff001fefeb = t532;
    *(uint8_t*)0x7fff001fefea = t533;
    *(uint8_t*)0x7fff001fefe9 = t534;
    *(uint64_t*)0x7fff001fefe8 = v11379;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t535;
    *(uint8_t*)0x7fff001fefe6 = t536;
    *(uint8_t*)0x7fff001fefe5 = t537;
    *(uint8_t*)0x7fff001fefe4 = t538;
    *(uint8_t*)0x7fff001fefe3 = t539;
    *(uint8_t*)0x7fff001fefe2 = t540;
    *(uint8_t*)0x7fff001fefe1 = t541;
    *(uint64_t*)0x7fff001fefe0 = v11411;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t542;
    *(uint8_t*)0x7fff001fefde = t543;
    *(uint8_t*)0x7fff001fefdd = t544;
    *(uint8_t*)0x7fff001fefdc = t545;
    *(uint8_t*)0x7fff001fefdb = t546;
    *(uint8_t*)0x7fff001fefda = t547;
    *(uint8_t*)0x7fff001fefd9 = t548;
    *(uint64_t*)0x7fff001fefd8 = v11409;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t549;
    *(uint8_t*)0x7fff001fefa6 = t550;
    *(uint8_t*)0x7fff001fefa5 = t551;
    *(uint8_t*)0x7fff001fefa4 = t552;
    *(uint8_t*)0x7fff001fefa3 = t553;
    *(uint8_t*)0x7fff001fefa2 = t554;
    *(uint8_t*)0x7fff001fefa1 = t555;
    *(uint64_t*)0x7fff001fefa0 = v11493;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t556;
    *(uint8_t*)0x7fff001fef9e = t557;
    *(uint8_t*)0x7fff001fef9d = t558;
    *(uint8_t*)0x7fff001fef9c = t559;
    *(uint8_t*)0x7fff001fef9b = t560;
    *(uint8_t*)0x7fff001fef9a = t561;
    *(uint8_t*)0x7fff001fef99 = t562;
    *(uint64_t*)0x7fff001fef98 = v11530;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t563;
    *(uint8_t*)0x7fff001fef96 = t564;
    *(uint8_t*)0x7fff001fef95 = t565;
    *(uint8_t*)0x7fff001fef94 = t566;
    *(uint8_t*)0x7fff001fef93 = t567;
    *(uint8_t*)0x7fff001fef92 = t568;
    *(uint8_t*)0x7fff001fef91 = t569;
    *(uint64_t*)0x7fff001fef90 = v11543;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t570;
```
