# Devirtualized pseudocode — chain driver_14045e3b1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045e3b1` |
| seed | `0xaf5d45bff2f0ad4` |
| insns_emulated | `3689` |
| expected_insns | `1025` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb75025aa16b4331d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 977 |
| raw mem_writes | 6287 |
| stmts after lifting | 2144 |
| constant-only writes before fold | 1256 |
| constant-only writes after fold  | 1256 |
| byte-stores coalesced | 100 |
| stmts killed by DCE | 629 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.41 |

## Final register state (meta.final_regs)

```
   rax = 0xb75025aa16b41ec9
   rcx = 0x0
   rdx = 0x150
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb75025aa16b4331f
```

## CSE common sub-expressions

```
    t1 = (v3073 * v2984)
    t2 = (v3075 - v3055)
    t3 = (v3079 + v3087)
    t4 = (v3108 + v3114)
    t5 = (v3180 - v3208)
    t6 = (v3255 + v3245)
    t7 = (v3262 - v3238)
    t8 = (v3278 + v3270)
    t9 = (v3301 - v3288)
   t10 = (v3317 + v3309)
   t11 = (v3238 + v3208)
   t12 = (v2856 - v3331)
   t13 = (v3350 - v3288)
   t14 = (v3358 - v3327)
   t15 = (v3374 + v3366)
   t16 = (v3331 + v3288)
   t17 = (v3384 + v3327)
   t18 = (v3392 + v3400)
   t19 = (v3414 + v3245)
   t20 = (v3421 - v3431)
   t21 = (v3446 + v3438)
   t22 = (v3456 + v3431)
   t23 = (v3470 - v3460)
   t24 = (v3485 + v3477)
   t25 = (v3503 - v3460)
   t26 = (v3510 - v3497)
   t27 = (v3526 + v3518)
   t28 = (v3460 + v3208)
   t29 = (v3536 + v3497)
   t30 = (v3544 + v3552)
   t31 = (v5688 ^ v5684)
   t32 = (v5690 * v5684)
   t33 = (v5701 >> 0x3c)
   t34 = (v5710 >> 0x20)
   t35 = (v5712 >> (zext<64>(extract<7:0>(v5703)) & 0x3f))
   t36 = (v5728 ^ v5726)
   t37 = (v5730 * v5726)
   t38 = (v5741 >> 0x3c)
   t39 = (v5750 >> 0x20)
   t40 = (v5752 >> (zext<64>(extract<7:0>(v5743)) & 0x3f))
   t41 = (v5719 ^ v5697)
   t42 = (v5766 * v5684)
   t43 = (v5759 ^ v5737)
   t44 = (v5777 * v5726)
   t45 = (v5773 ^ v5784)
   t46 = (v5795 ^ v5788)
   t47 = (v5806 ^ v5804)
   t48 = (v5808 * v5804)
   t49 = (v5819 >> 0x3c)
   t50 = (v5828 >> 0x20)
   t51 = (v5830 >> (zext<64>(extract<7:0>(v5821)) & 0x3f))
   t52 = (v5837 ^ v5815)
   t53 = (v5844 * v5804)
   t54 = (v5851 ^ v5784)
   t55 = (v5862 ^ v5855)
   t56 = (v5864 | v5797)
   t57 = concat(extract<63:8>(v5797), ((v5926 == 1) ? 0x1 : 0x0))
   t58 = (v5932 ^ v5930)
   t59 = (v5936 * v5930)
   t60 = (v5947 >> 0x3c)
   t61 = (v5956 >> 0x20)
   t62 = (v5958 >> (zext<64>(extract<7:0>(v5949)) & 0x3f))
   t63 = concat(extract<63:8>(v5797), (((v5926 == 1) ? 0x1 : 0x0) & 0x1))
   t64 = (v5965 ^ v5943)
   t65 = (v5996 * v5930)
   t66 = (v6003 ^ v5784)
   t67 = concat(0x0, ((v6022 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v6029)
   t69 = zext<?>(v6032)
   t70 = (v5934 ^ v6040)
   t71 = (v6042 * v6040)
   t72 = (v6053 >> 0x3c)
   t73 = (v6062 >> 0x20)
   t74 = (v6064 >> (zext<64>(extract<7:0>(v6055)) & 0x3f))
   t75 = (v6071 ^ v6049)
   t76 = (v6078 * v6040)
   t77 = (v6085 ^ v5784)
   t78 = (v6089 - v5275)
   t79 = (v6096 - v5458)
   t80 = (v6112 - v5917)
   t81 = (v6128 + v6120)
   t82 = (v6130 * v6033)
   t83 = (v6162 + v6154)
   t84 = (v6189 - v6191)
   t85 = (v6220 >> 0x30)
   t86 = (v6222 - v6237)
   t87 = (v6193 - v6255)
   t88 = -(v6255)
   t89 = -(v6298)
   t90 = (v6290 - v6239)
   t91 = (v6326 - v6314)
   t92 = (v6251 + v6237)
   t93 = (v6358 - v6342)
   t94 = (v6350 + v6342)
   t95 = (v6360 - v6378)
   t96 = (v6368 + v6378)
   t97 = (v6382 * v6158)
   t98 = (v6390 + v6398)
   t99 = (v6432 - v6425)
  t100 = (v6442 + v6434)
  t101 = (v6444 - v6501)
  t102 = (v6576 - v6603)
  t103 = (v6633 | v6376)
  t104 = (v6607 * v6635)
  t105 = (v6625 + v6642)
  t106 = (v6665 - v3055)
  t107 = (v6667 + v6675)
  t108 = (v6707 - v6703)
  t109 = (v6677 - v6703)
  t110 = (v6703 + v3114)
  t111 = (v6717 - v6733)
  t112 = (v6725 + v6733)
  t113 = (v6737 * v6635)
  t114 = (v6745 + v6753)
  t115 = (v6774 - v6767)
  t116 = (v6776 + v6784)
  t117 = zext<?>(v6802)
  t118 = zext<?>(v6805)
  t119 = (v6813 >> 0x1d)
  t120 = zext<?>(v6824)
  t121 = zext<?>(v6827)
  t122 = zext<?>(v6835)
  t123 = zext<?>(v6838)
  t124 = concat(0x0, ((v6859 == 0) ? 0x1 : 0x0))
  t125 = concat(0x0, (((~(v6872) & ~(v6876)) == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6880)
  t127 = zext<?>(v6891)
  t128 = zext<?>(v6896)
  t129 = zext<?>(v6904)
  t130 = zext<?>(v6913)
  t131 = zext<?>(v6922)
  t132 = (v6914 << 0x1d)
  t133 = zext<?>(v6937)
  t134 = (v6938 | v6930)
  t135 = concat(extract<63:8>(v6881), ((v6957 == 1) ? 0x1 : 0x0))
  t136 = concat(0x0, (((v6859 == 0) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0)))
  t137 = concat(0x7ff, ((v6972 == 1) ? 0x1 : 0x0))
  t138 = concat(0x7ff, (((v6972 == 1) ? 0x1 : 0x0) | (((v6859 == 0) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0))))
  t139 = zext<?>(v6987)
  t140 = zext<?>(v6996)
  t141 = concat(extract<63:8>(v6997), ((v7010 == 1) ? 0x1 : 0x0))
  t142 = concat(0x0, ((((~(v6872) & ~(v6876)) == 1) ? 0x1 : 0x0) & ((v7010 == 1) ? 0x1 : 0x0)))
  t143 = concat(extract<63:8>(v6897), (((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0))
  t144 = concat(extract<63:8>(v6897), ((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) | ((((~(v6872) & ~(v6876)) == 1) ? 0x1 : 0x0) & ((v7010 == 1) ? 0x1 : 0x0))))
  t145 = (v7038 & v6945)
  t146 = concat(0x7ff, ((((v6972 == 1) ? 0x1 : 0x0) | (((v6859 == 0) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0))) - ((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) | ((((~(v6872) & ~(v6876)) == 1) ? 0x1 : 0x0) & ((v7010 == 1) ? 0x1 : 0x0)))))
  t147 = zext<?>(v7056)
  t148 = (v7057 << 0x3a)
  t149 = (v7059 + v7066)
  t150 = (v7040 - v7076)
  t151 = (v7068 + v7084)
  t152 = (v6786 - v7104)
  t153 = (v7139 - v7100)
  t154 = (v7163 + v7155)
  t155 = (v7179 - v7175)
  t156 = (v7187 * v6635)
  t157 = (v7100 + v7076)
  t158 = (v7207 + v7175)
  t159 = (v7223 + v7215)
  t160 = (v7225 + v7195)
  t161 = (v7354 * v7380)
  t162 = (v7372 + v7382)
  t163 = -(v7403)
  t164 = concat(extract<63:8>(v7386), 0x1)
  t165 = (v7561 - v7403)
  t166 = (v7563 + v7554)
  t167 = (v7571 - v7548)
  t168 = (v7587 + v7579)
  t169 = (v7597 + v7548)
  t170 = (v7403 + v7601)
  t171 = -(v7601)
  t172 = (v7617 * v7380)
  t173 = (v7627 + v7609)
  t174 = (v7926 * v7625)
  t175 = (v7978 + v7934)
  t176 = (v7994 + v7986)
  t177 = (v7996 + v6170)
  t178 = extract<63:56>(v2048)
  t179 = extract<55:48>(v2048)
  t180 = extract<47:40>(v2048)
  t181 = extract<39:32>(v2048)
  t182 = extract<31:24>(v2048)
  t183 = extract<23:16>(v2048)
  t184 = extract<15:8>(v2048)
  t185 = extract<63:56>(v2050)
  t186 = extract<55:48>(v2050)
  t187 = extract<47:40>(v2050)
  t188 = extract<39:32>(v2050)
  t189 = extract<31:24>(v2050)
  t190 = extract<23:16>(v2050)
  t191 = extract<15:8>(v2050)
  t192 = extract<63:56>(v2054)
  t193 = extract<55:48>(v2054)
  t194 = extract<47:40>(v2054)
  t195 = extract<39:32>(v2054)
  t196 = extract<31:24>(v2054)
  t197 = extract<23:16>(v2054)
  t198 = extract<15:8>(v2054)
  t199 = extract<63:56>(v2058)
  t200 = extract<55:48>(v2058)
  t201 = extract<47:40>(v2058)
  t202 = extract<39:32>(v2058)
  t203 = extract<31:24>(v2058)
  t204 = extract<23:16>(v2058)
  t205 = extract<15:8>(v2058)
  t206 = extract<63:56>(v2056)
  t207 = extract<55:48>(v2056)
  t208 = extract<47:40>(v2056)
  t209 = extract<39:32>(v2056)
  t210 = extract<31:24>(v2056)
  t211 = extract<23:16>(v2056)
  t212 = extract<15:8>(v2056)
  t213 = extract<63:56>(v2051)
  t214 = extract<55:48>(v2051)
  t215 = extract<47:40>(v2051)
  t216 = extract<39:32>(v2051)
  t217 = extract<31:24>(v2051)
  t218 = extract<23:16>(v2051)
  t219 = extract<15:8>(v2051)
  t220 = extract<63:56>(v2053)
  t221 = extract<55:48>(v2053)
  t222 = extract<47:40>(v2053)
  t223 = extract<39:32>(v2053)
  t224 = extract<31:24>(v2053)
  t225 = extract<23:16>(v2053)
  t226 = extract<15:8>(v2053)
  t227 = extract<63:56>(v2055)
  t228 = extract<55:48>(v2055)
  t229 = extract<47:40>(v2055)
  t230 = extract<39:32>(v2055)
  t231 = extract<31:24>(v2055)
  t232 = extract<23:16>(v2055)
  t233 = extract<15:8>(v2055)
  t234 = extract<63:56>(v2057)
  t235 = extract<55:48>(v2057)
  t236 = extract<47:40>(v2057)
  t237 = extract<39:32>(v2057)
  t238 = extract<31:24>(v2057)
  t239 = extract<23:16>(v2057)
  t240 = extract<15:8>(v2057)
  t241 = extract<63:56>(v2403)
  t242 = extract<55:48>(v2403)
  t243 = extract<47:40>(v2403)
  t244 = extract<39:32>(v2403)
  t245 = extract<31:24>(v2403)
  t246 = extract<23:16>(v2403)
  t247 = extract<15:8>(v2403)
  t248 = extract<63:56>(v2059)
  t249 = extract<55:48>(v2059)
  t250 = extract<47:40>(v2059)
  t251 = extract<39:32>(v2059)
  t252 = extract<31:24>(v2059)
  t253 = extract<23:16>(v2059)
  t254 = extract<15:8>(v2059)
  t255 = extract<63:56>(v2049)
  t256 = extract<55:48>(v2049)
  t257 = extract<47:40>(v2049)
  t258 = extract<39:32>(v2049)
  t259 = extract<31:24>(v2049)
  t260 = extract<23:16>(v2049)
  t261 = extract<15:8>(v2049)
  t262 = extract<63:56>(v2984)
  t263 = extract<55:48>(v2984)
  t264 = extract<47:40>(v2984)
  t265 = extract<39:32>(v2984)
  t266 = extract<31:24>(v2984)
  t267 = extract<23:16>(v2984)
  t268 = extract<15:8>(v2984)
  t269 = extract<63:56>(v3089)
  t270 = extract<55:48>(v3089)
  t271 = extract<47:40>(v3089)
  t272 = extract<39:32>(v3089)
  t273 = extract<31:24>(v3089)
  t274 = extract<23:16>(v3089)
  t275 = extract<15:8>(v3089)
  t276 = extract<63:56>(v3154)
  t277 = extract<55:48>(v3154)
  t278 = extract<47:40>(v3154)
  t279 = extract<39:32>(v3154)
  t280 = extract<31:24>(v3154)
  t281 = extract<23:16>(v3154)
  t282 = extract<15:8>(v3154)
  t283 = extract<63:56>(v3167)
  t284 = extract<55:48>(v3167)
  t285 = extract<47:40>(v3167)
  t286 = extract<39:32>(v3167)
  t287 = extract<31:24>(v3167)
  t288 = extract<23:16>(v3167)
  t289 = extract<15:8>(v3167)
  t290 = extract<63:56>(v3193)
  t291 = extract<55:48>(v3193)
  t292 = extract<47:40>(v3193)
  t293 = extract<39:32>(v3193)
  t294 = extract<31:24>(v3193)
  t295 = extract<23:16>(v3193)
  t296 = extract<15:8>(v3193)
  t297 = extract<63:56>(v3210)
  t298 = extract<55:48>(v3210)
  t299 = extract<47:40>(v3210)
  t300 = extract<39:32>(v3210)
  t301 = extract<31:24>(v3210)
  t302 = extract<23:16>(v3210)
  t303 = extract<15:8>(v3210)
  t304 = extract<63:56>(v3133)
  t305 = extract<55:48>(v3133)
  t306 = extract<47:40>(v3133)
  t307 = extract<39:32>(v3133)
  t308 = extract<31:24>(v3133)
  t309 = extract<23:16>(v3133)
  t310 = extract<15:8>(v3133)
  t311 = extract<63:56>(v3208)
  t312 = extract<55:48>(v3208)
  t313 = extract<47:40>(v3208)
  t314 = extract<39:32>(v3208)
  t315 = extract<31:24>(v3208)
  t316 = extract<23:16>(v3208)
  t317 = extract<15:8>(v3208)
  t318 = extract<63:56>(v4164)
  t319 = extract<55:48>(v4164)
  t320 = extract<47:40>(v4164)
  t321 = extract<39:32>(v4164)
  t322 = extract<31:24>(v4164)
  t323 = extract<23:16>(v4164)
  t324 = extract<15:8>(v4164)
  t325 = (v6007 - v6014)
  t326 = (((v5926 == 1) ? 0x1 : 0x0) & 0x1)
  t327 = zext<?>(v6028)
  t328 = (extract<31:0>(v6026) & v6029)
  t329 = extract<63:56>(v6170)
  t330 = extract<55:48>(v6170)
  t331 = extract<47:40>(v6170)
  t332 = extract<39:32>(v6170)
  t333 = extract<31:24>(v6170)
  t334 = extract<23:16>(v6170)
  t335 = extract<15:8>(v6170)
  t336 = extract<63:56>(v6158)
  t337 = extract<55:48>(v6158)
  t338 = extract<47:40>(v6158)
  t339 = extract<39:32>(v6158)
  t340 = extract<31:24>(v6032)
  t341 = extract<23:16>(v6032)
  t342 = extract<15:8>(v6032)
  t343 = extract<63:56>(v6646)
  t344 = extract<55:48>(v6646)
  t345 = extract<47:40>(v6646)
  t346 = extract<39:32>(v6646)
  t347 = extract<31:24>(v6646)
  t348 = extract<23:16>(v6646)
  t349 = extract<15:8>(v6646)
  t350 = extract<31:0>(v6800)
  t351 = (v6802 & 0x1fffffff)
  t352 = extract<31:0>(v6815)
  t353 = (v6824 | 0x7ffff)
  t354 = extract<31:0>((0xffffffffffffffff + v6800))
  t355 = (v6835 & 0x1fffffff)
  t356 = (v6838 - 0x1fffffff)
  t357 = (v6805 - v6838)
  t358 = (extract<31:0>(v6815) + extract<31:0>(v6861))
  t359 = extract<31:0>((v6881 + v6889))
  t360 = (v6891 & 0x1fffffff)
  t361 = (v6891 - v6827)
  t362 = (v6904 - extract<31:0>(v6878))
  t363 = (0x1fffffff & v6913)
  t364 = (extract<31:0>(v6800) & 0x1fffffff)
  t365 = (v6880 & 0x1fffffff)
  t366 = (v6896 - 0x7ffff)
  t367 = (v6827 + extract<31:0>(v6878))
  t368 = -(v6987)
  t369 = (v6996 & 0x1ff80001)
  t370 = (v6922 - v6896)
  t371 = ((((v6972 == 1) ? 0x1 : 0x0) | (((v6859 == 0) ? 0x1 : 0x0) & ((v6957 == 1) ? 0x1 : 0x0))) - ((((~(v7023) & ~(v7027)) == 1) ? 0x1 : 0x0) | ((((~(v6872) & ~(v6876)) == 1) ? 0x1 : 0x0) & ((v7010 == 1) ? 0x1 : 0x0))))
  t372 = zext<?>(v7055)
  t373 = extract<63:56>(v7424)
  t374 = extract<55:48>(v7424)
  t375 = extract<47:40>(v7424)
  t376 = extract<39:32>(v7424)
  t377 = extract<31:24>(v7424)
  t378 = extract<23:16>(v7424)
  t379 = extract<15:8>(v7424)
  t380 = extract<63:56>(v6415)
  t381 = extract<55:48>(v6415)
  t382 = extract<47:40>(v6415)
  t383 = extract<39:32>(v6415)
  t384 = extract<31:24>(v6415)
  t385 = extract<23:16>(v6415)
  t386 = extract<15:8>(v6415)
  t387 = extract<63:56>(v7448)
  t388 = extract<55:48>(v7448)
  t389 = extract<47:40>(v7448)
  t390 = extract<39:32>(v7448)
  t391 = extract<31:24>(v7448)
  t392 = extract<23:16>(v7448)
  t393 = extract<15:8>(v7448)
  t394 = extract<63:56>(v6757)
  t395 = extract<55:48>(v6757)
  t396 = extract<47:40>(v6757)
  t397 = extract<39:32>(v6757)
  t398 = extract<31:24>(v6757)
  t399 = extract<23:16>(v6757)
  t400 = extract<15:8>(v6757)
  t401 = extract<63:56>(v7233)
  t402 = extract<55:48>(v7233)
  t403 = extract<47:40>(v7233)
  t404 = extract<39:32>(v7233)
  t405 = extract<31:24>(v7233)
  t406 = extract<23:16>(v7233)
  t407 = extract<15:8>(v7233)
  t408 = extract<63:56>(v7386)
  t409 = extract<55:48>(v7386)
  t410 = extract<47:40>(v7386)
  t411 = extract<39:32>(v7386)
  t412 = extract<31:24>(v7386)
  t413 = extract<23:16>(v7386)
  t414 = extract<15:8>(v7386)
  t415 = extract<63:56>(v7631)
  t416 = extract<55:48>(v7631)
  t417 = extract<47:40>(v7631)
  t418 = extract<39:32>(v7631)
  t419 = extract<31:24>(v7631)
  t420 = extract<23:16>(v7631)
  t421 = extract<15:8>(v7631)
  t422 = extract<7:0>(v8072)
  t423 = (0x2 * extract<7:0>(v8072))
  t424 = (0x3 * extract<7:0>(v8072))
  t425 = (0x4 * extract<7:0>(v8072))
  t426 = (0x5 * extract<7:0>(v8072))
  t427 = (0x6 * extract<7:0>(v8072))
  t428 = (0x7 * extract<7:0>(v8072))
  t429 = (0x8 * extract<7:0>(v8072))
  t430 = (0x9 * extract<7:0>(v8072))
  t431 = (0xa * extract<7:0>(v8072))
  t432 = (0xb * extract<7:0>(v8072))
  t433 = (0xc * extract<7:0>(v8072))
  t434 = (0xd * extract<7:0>(v8072))
  t435 = (0xe * extract<7:0>(v8072))
  t436 = (0xf * extract<7:0>(v8072))
  t437 = (0x10 * extract<7:0>(v8072))
  t438 = (0x11 * extract<7:0>(v8072))
  t439 = (0x12 * extract<7:0>(v8072))
  t440 = (0x13 * extract<7:0>(v8072))
  t441 = (0x14 * extract<7:0>(v8072))
  t442 = (0x15 * extract<7:0>(v8072))
  t443 = (0x16 * extract<7:0>(v8072))
  t444 = (0x17 * extract<7:0>(v8072))
  t445 = (0x18 * extract<7:0>(v8072))
  t446 = (0x19 * extract<7:0>(v8072))
  t447 = (0x1a * extract<7:0>(v8072))
  t448 = (0x1b * extract<7:0>(v8072))
  t449 = (0x1c * extract<7:0>(v8072))
  t450 = (0x1d * extract<7:0>(v8072))
  t451 = (0x1e * extract<7:0>(v8072))
  t452 = (0x1f * extract<7:0>(v8072))
  t453 = (0x20 * extract<7:0>(v8072))
  t454 = (0x21 * extract<7:0>(v8072))
  t455 = (0x22 * extract<7:0>(v8072))
  t456 = (0x23 * extract<7:0>(v8072))
  t457 = (0x24 * extract<7:0>(v8072))
  t458 = (0x25 * extract<7:0>(v8072))
  t459 = (0x26 * extract<7:0>(v8072))
  t460 = (0x27 * extract<7:0>(v8072))
  t461 = (0x28 * extract<7:0>(v8072))
  t462 = (0x29 * extract<7:0>(v8072))
  t463 = (0x2a * extract<7:0>(v8072))
  t464 = (0x2b * extract<7:0>(v8072))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142759586: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142ab1e89: mov rbp, rsp
    rbp = v2770;

    // 0x142ab1e93: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142ab1e9b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x142ab1edd: mov rdi, rsi
    rdi = v2852;

    // 0x142ab1ee7: mov rsi, rax
    rsi = v2856;

    // 0x142ab1f01: mov rsi, rdx
    rsi = v2889;

    // 0x142ab1f04: imul rsi, rdi
    rsi = v2897;

    // 0x142ab1f08: mov r13, rdi
    r13 = v2854;

    // 0x142ab1f1f: mov r10, r9
    r10 = v2922;

    // 0x142ab1f42: imul r9, r10
    r9 = v2953;

    // 0x142ab1f46: mov r15, r10
    r15 = v2924;

    // 0x142ab1f59: mov r14, qword ptr [r12 + 0x88]
    r14 = v2058;

    // 0x142ab1f72: imul rdx, r10
    rdx = v3007;

    // 0x142ab1f76: mov rbx, r10
    rbx = v2997;

    // 0x142ab1fa3: imul rdx, r14
    rdx = t1;

    // 0x142ab1fa7: sub rdx, rdi
    rdx = t2;

    // 0x142ab1fb4: add rdx, rsi
    rdx = t3;

    // 0x142ab1fbe: imul rdx, r15
    rdx = v3089;

    // 0x142ab1fd6: add rdx, rsi
    rdx = t4;

    // 0x142ab1fd9: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x142ab1fe4: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x142ab1fed: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x142ab1ff6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x142ab2005: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x142ab2014: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x142ab201c: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x142ab2024: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x142ab204e: sub r8, rdi
    r8 = t5;

    // 0x142ab205e: add rdx, r8
    rdx = t6;

    // 0x142ab2061: sub rdx, r10
    rdx = t7;

    // 0x142ab206e: add rcx, rdx
    rcx = t8;

    // 0x142ab2071: imul rcx, r13
    rcx = v3280;

    // 0x142ab2085: sub rdx, rcx
    rdx = t9;

    // 0x142ab2092: add rsi, rdx
    rsi = t10;

    // 0x142ab2095: imul rsi, r15
    rsi = v3319;

    // 0x142ab2099: add r10, rdi
    r10 = t11;

    // 0x142ab20a3: sub rax, r10
    rax = t12;

    // 0x142ab20a6: sub rax, rcx
    rax = t13;

    // 0x142ab20a9: sub rax, rsi
    rax = t14;

    // 0x142ab20b6: add rdx, rax
    rdx = t15;

    // 0x142ab20b9: add r10, rcx
    r10 = t16;

    // 0x142ab20bc: add r10, rsi
    r10 = t17;

    // 0x142ab20bf: imul rdx, rbx
    rdx = v3376;

    // 0x142ab20c3: add r10, rdx
    r10 = t18;

    // 0x142ab20d3: add rax, r8
    rax = t19;

    // 0x142ab20e3: sub rax, rcx
    rax = t20;

    // 0x142ab20f0: add r9, rax
    r9 = t21;

    // 0x142ab20f3: imul r9, r13
    r9 = v3448;

    // 0x142ab20f7: add r9, rcx
    r9 = t22;

    // 0x142ab2107: sub rax, r9
    rax = t23;

    // 0x142ab2114: add rcx, rax
    rcx = t24;

    // 0x142ab2117: mov rsi, r15
    rsi = v2965;

    // 0x142ab211a: imul rcx, r15
    rcx = v3487;

    // 0x142ab212b: sub rax, r9
    rax = t25;

    // 0x142ab212e: sub rax, rcx
    rax = t26;

    // 0x142ab213b: add rdx, rax
    rdx = t27;

    // 0x142ab213e: add r9, rdi
    r9 = t28;

    // 0x142ab2141: add r9, rcx
    r9 = t29;

    // 0x142ab2144: imul rdx, rbx
    rdx = v3528;

    // 0x142ab214c: add r9, rdx
    r9 = t30;

    // 0x142ab2179: imul rdi, r13
    rdi = v3603;

    // 0x142ab217d: mov r15, r13
    r15 = v2903;

    // 0x142ab21a0: imul rcx, rsi
    rcx = v3644;

    // 0x142ab21cf: imul rdx, rbx
    rdx = v3694;

    // 0x142ab2208: imul r8, r13
    r8 = v3780;

    // 0x142ab2230: mov rax, r14
    rax = v3206;

    // 0x142ab2260: add r11, rcx
    r11 = v3849;

    // 0x142ab2263: imul rbx, rsi
    rbx = v3819;

    // 0x142ab229c: mov rcx, r11
    rcx = v3868;

    // 0x142ab22a9: mov rsi, r11
    rsi = v3868;

    // 0x142ab22db: mov r12, r11
    r12 = v3868;

    // 0x142ab2312: mov rcx, qword ptr [rcx + r10]
    rcx = v3133;

    // 0x142ab2352: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3180;

    // 0x142ab2383: mov r8, rcx
    r8 = v4289;

    // 0x142ab2390: mov rsi, rdi
    rsi = v4179;

    // 0x142ab2393: xor rsi, rdx
    rsi = v4299;

    // 0x142ab239a: mov rcx, rsi
    rcx = v4310;

    // 0x142ab23a1: mov r9, rsi
    r9 = v4310;

    // 0x142ab23ab: imul rax, qword ptr [rbp - 8]
    rax = v4263;

    // 0x142ab23cb: mov rdx, rdi
    rdx = v4179;

    // 0x142ab23ce: mov r11, rdi
    r11 = v4179;

    // 0x142ab23d1: xor rdx, rax
    rdx = v4373;

    // 0x142ab23d8: mov rcx, rdx
    rcx = v4386;

    // 0x142ab23df: mov r8, rdx
    r8 = v4386;

    // 0x142ab23f3: xor rdi, rsi
    rdi = v4415;

    // 0x142ab23fa: mov rcx, rdi
    rcx = v4424;

    // 0x142ab2401: mov r10, rdi
    r10 = v4424;

    // 0x142ab240b: mov rcx, r8
    rcx = v4408;

    // 0x142ab2455: mov rsi, r11
    rsi = v4377;

    // 0x142ab2458: xor rsi, rax
    rsi = v4537;

    // 0x142ab245f: mov rcx, rsi
    rcx = v4548;

    // 0x142ab2466: mov rdi, rsi
    rdi = v4548;

    // 0x142ab24a1: mov rsi, r11
    rsi = v4377;

    // 0x142ab24a4: xor rsi, rdx
    rsi = v4636;

    // 0x142ab24ab: mov rcx, rsi
    rcx = v4647;

    // 0x142ab24b2: mov rdi, rsi
    rdi = v4647;

    // 0x142ab24e5: mov r10, rcx
    r10 = v4724;

    // 0x142ab24f6: mov rdx, r11
    rdx = v4377;

    // 0x142ab24f9: xor rdx, rax
    rdx = v4744;

    // 0x142ab2500: mov rcx, rdx
    rcx = v4755;

    // 0x142ab2507: mov r9, rdx
    r9 = v4755;

    // 0x142ab251e: mov rdi, r11
    rdi = v4377;

    // 0x142ab2521: xor rdi, rsi
    rdi = v4791;

    // 0x142ab2528: mov rcx, rdi
    rcx = v4802;

    // 0x142ab252f: mov rdx, rdi
    rdx = v4802;

    // 0x142ab2551: mov rsi, r11
    rsi = v4377;

    // 0x142ab2554: xor rsi, rax
    rsi = v4853;

    // 0x142ab255b: mov rcx, rsi
    rcx = v4864;

    // 0x142ab2562: mov rdi, rsi
    rdi = v4864;

    // 0x142ab25a2: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2794;

    // 0x142ab25b9: sub r10, r8
    r10 = v4977;

    // 0x142ab25bc: imul r10, rax
    r10 = v4979;

    // 0x142ab25c0: mov rax, rcx
    rax = v4895;

    // 0x142ab25d3: mov rsi, r11
    rsi = v4377;

    // 0x142ab25da: xor rsi, rdx
    rsi = v5002;

    // 0x142ab25e1: mov rcx, rsi
    rcx = v5024;

    // 0x142ab25e8: mov rdi, rsi
    rdi = v5024;

    // 0x142ab2621: mov r15, rcx
    r15 = v5104;

    // 0x142ab2632: mov rdx, r11
    rdx = v4377;

    // 0x142ab2635: xor rdx, rax
    rdx = v5124;

    // 0x142ab263c: mov rcx, rdx
    rcx = v5135;

    // 0x142ab2643: mov rsi, rdx
    rsi = v5135;

    // 0x142ab265e: add r10, r8
    r10 = v4987;

    // 0x142ab2661: mov rax, rsi
    rax = v5175;

    // 0x142ab267e: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3206;

    // 0x142ab2682: mov rdx, rdi
    rdx = v5223;

    // 0x142ab2685: xor rdx, rax
    rdx = v5221;

    // 0x142ab268c: mov rcx, rdx
    rcx = v5234;

    // 0x142ab2693: mov r8, rdx
    r8 = v5234;

    // 0x142ab26a1: add rsi, r10
    rsi = v5193;

    // 0x142ab26a4: mov r10, rsi
    r10 = v5267;

    // 0x142ab26b8: mov rsi, rdi
    rsi = v5223;

    // 0x142ab26bb: mov r9, rdi
    r9 = v5223;

    // 0x142ab26be: xor rsi, rdx
    rsi = v5288;

    // 0x142ab26c5: mov rcx, rsi
    rcx = v5301;

    // 0x142ab26cc: mov rax, rsi
    rax = v5301;

    // 0x142ab26ea: mov rsi, rdi
    rsi = v5223;

    // 0x142ab26ed: xor rsi, rdx
    rsi = v5348;

    // 0x142ab26f4: mov rcx, rsi
    rcx = v5359;

    // 0x142ab26fb: mov rdi, rsi
    rdi = v5359;

    // 0x142ab272b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3495;

    // 0x142ab2746: imul r15, rdx
    r15 = v5437;

    // 0x142ab275d: mov rdi, r9
    rdi = v5292;

    // 0x142ab2760: mov rsi, r9
    rsi = v5292;

    // 0x142ab2763: xor rsi, rdx
    rsi = v5478;

    // 0x142ab276a: mov rcx, rsi
    rcx = v5491;

    // 0x142ab2771: mov r9, rsi
    r9 = v5491;

    // 0x142ab279f: mov r11, rcx
    r11 = v5554;

    // 0x142ab27b0: mov rdx, rdi
    rdx = v5480;

    // 0x142ab27b3: xor rdx, rax
    rdx = v5574;

    // 0x142ab27ba: mov rcx, rdx
    rcx = v5585;

    // 0x142ab27c1: mov rsi, rdx
    rsi = v5585;

    // 0x142ab27dc: mov rax, rsi
    rax = v5625;

    // 0x142ab27e2: mov rdi, r10
    rdi = v5275;

    // 0x142ab2806: mov r12, qword ptr [rbp - 0x88]
    r12 = v2984;

    // 0x142ab280d: mov rsi, r12
    rsi = v5686;

    // 0x142ab2810: xor rsi, rdx
    rsi = t31;

    // 0x142ab2813: imul rsi, rdx
    rsi = t32;

    // 0x142ab2817: mov rcx, rsi
    rcx = v5697;

    // 0x142ab281a: shr rcx, 0x3c
    rcx = t33;

    // 0x142ab281e: mov rax, rsi
    rax = v5697;

    // 0x142ab2821: shr rax, 0x20
    rax = t34;

    // 0x142ab2825: shr rax, cl
    rax = t35;

    // 0x142ab2832: mov r10, r12
    r10 = v5686;

    // 0x142ab2835: xor r10, r8
    r10 = t36;

    // 0x142ab2838: imul r10, r8
    r10 = t37;

    // 0x142ab283c: mov rcx, r10
    rcx = v5737;

    // 0x142ab283f: shr rcx, 0x3c
    rcx = t38;

    // 0x142ab2843: mov r13, r10
    r13 = v5737;

    // 0x142ab2846: shr r13, 0x20
    r13 = t39;

    // 0x142ab284a: shr r13, cl
    r13 = t40;

    // 0x142ab284d: xor rax, rsi
    rax = t41;

    // 0x142ab2850: imul rax, rdx
    rax = t42;

    // 0x142ab2854: xor r13, r10
    r13 = t43;

    // 0x142ab2857: imul r13, r8
    r13 = t44;

    // 0x142ab285b: xor rax, r13
    rax = t45;

    // 0x142ab2868: xor rdx, rax
    rdx = t46;

    // 0x142ab2875: mov rsi, r12
    rsi = v5686;

    // 0x142ab2878: xor rsi, rax
    rsi = t47;

    // 0x142ab287b: imul rsi, rax
    rsi = t48;

    // 0x142ab287f: mov rcx, rsi
    rcx = v5815;

    // 0x142ab2882: shr rcx, 0x3c
    rcx = t49;

    // 0x142ab2886: mov r8, rsi
    r8 = v5815;

    // 0x142ab2889: shr r8, 0x20
    r8 = t50;

    // 0x142ab288d: shr r8, cl
    r8 = t51;

    // 0x142ab2890: xor r8, rsi
    r8 = t52;

    // 0x142ab2893: imul r8, rax
    r8 = t53;

    // 0x142ab2897: xor r8, r13
    r8 = t54;

    // 0x142ab28a4: xor rcx, r8
    rcx = t55;

    // 0x142ab28ab: mov r11, qword ptr [rbp - 8]
    r11 = v3019;

    // 0x142ab28b2: lea r9, [r15 + r14]
    r9 = v5458;

    // 0x142ab28cd: imul rax, rsi
    rax = v5896;

    // 0x142ab28d1: or rcx, rdx
    rcx = t56;

    // 0x142ab28d4: sete dl
    rdx = t57;

    // 0x142ab28e1: mov r8, r12
    r8 = v5686;

    // 0x142ab28e4: mov rdi, r12
    rdi = v5686;

    // 0x142ab28e7: xor r8, rsi
    r8 = t58;

    // 0x142ab28ea: imul r8, rsi
    r8 = t59;

    // 0x142ab28ee: mov rcx, r8
    rcx = v5943;

    // 0x142ab28f1: shr rcx, 0x3c
    rcx = t60;

    // 0x142ab28f5: mov r10, r8
    r10 = v5943;

    // 0x142ab28f8: shr r10, 0x20
    r10 = t61;

    // 0x142ab28fc: shr r10, cl
    r10 = t62;

    // 0x142ab2909: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3722;

    // 0x142ab290d: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4343;

    // 0x142ab2918: and dl, r11b
    rdx = t63;

    // 0x142ab291b: xor r10, r8
    r10 = t64;

    // 0x142ab291e: imul r10, rsi
    r10 = t65;

    // 0x142ab2922: xor r10, r13
    r10 = t66;

    // 0x142ab2937: sete sil
    rsi = t67;

    // 0x142ab293b: movzx ecx, dl
    rcx = t68;

    // 0x142ab293e: and esi, ecx
    rsi = t69;

    // 0x142ab294a: xor rdi, rdx
    rdi = t70;

    // 0x142ab294d: imul rdi, rdx
    rdi = t71;

    // 0x142ab2951: mov rcx, rdi
    rcx = v6049;

    // 0x142ab2954: shr rcx, 0x3c
    rcx = t72;

    // 0x142ab2958: mov r8, rdi
    r8 = v6049;

    // 0x142ab295b: shr r8, 0x20
    r8 = t73;

    // 0x142ab295f: shr r8, cl
    r8 = t74;

    // 0x142ab2962: xor r8, rdi
    r8 = t75;

    // 0x142ab2965: imul r8, rdx
    r8 = t76;

    // 0x142ab2969: xor r8, r13
    r8 = t77;

    // 0x142ab296c: sub r8, qword ptr [rbp - 0xa0]
    r8 = t78;

    // 0x142ab2973: sub r8, r15
    r8 = t79;

    // 0x142ab2976: sub r8, r14
    r8 = v6104;

    // 0x142ab2979: sub r8, rax
    r8 = t80;

    // 0x142ab2986: add rcx, r8
    rcx = t81;

    // 0x142ab2993: imul rcx, rsi
    rcx = t82;

    // 0x142ab2997: mov r11, rsi
    r11 = v6033;

    // 0x142ab29a7: add r9, rcx
    r9 = t83;

    // 0x142ab29ae: mov rdi, qword ptr [rbp - 0x30]
    rdi = v3154;

    // 0x142ab29b2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v4164;

    // 0x142ab29b6: sub rdi, rbx
    rdi = t84;

    // 0x142ab29b9: mov r9, qword ptr [rbp - 0x18]
    r9 = v2794;

    // 0x142ab29c6: mov r12, rbx
    r12 = v6191;

    // 0x142ab29c9: shr r12, cl
    r12 = t85;

    // 0x142ab29cc: mov r10, qword ptr [rbp - 0x40]
    r10 = v4724;

    // 0x142ab29d0: mov rdx, r10
    rdx = v6229;

    // 0x142ab29d7: lea rax, [rbx + rdx]
    rax = v6191;

    // 0x142ab29db: mov r15, rbx
    r15 = v6191;

    // 0x142ab29de: sub r12, rax
    r12 = t86;

    // 0x142ab29e1: mov r8, qword ptr [rbp - 0x10]
    r8 = v4959;

    // 0x142ab29e5: imul r12, r8
    r12 = v6241;

    // 0x142ab29e9: add rdx, r12
    rdx = v6251;

    // 0x142ab29ec: sub rdi, rdx
    rdi = t87;

    // 0x142ab29ef: mov rsi, rdi
    rsi = v6263;

    // 0x142ab29f2: mov r13, qword ptr [rbp - 0x60]
    r13 = v5104;

    // 0x142ab29fa: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5554;

    // 0x142ab29fe: or rbx, qword ptr [rbp - 0x80]
    rbx = v5445;

    // 0x142ab2a02: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4377;

    // 0x142ab2a06: sub rcx, rdx
    rcx = t88;

    // 0x142ab2a09: add rdx, rsi
    rdx = v6255;

    // 0x142ab2a0c: neg rdx
    rdx = t89;

    // 0x142ab2a0f: imul rdx, rbx
    rdx = v6306;

    // 0x142ab2a13: sub rcx, r15
    rcx = t90;

    // 0x142ab2a16: sub rcx, rsi
    rcx = v6318;

    // 0x142ab2a19: sub rcx, rdx
    rcx = t91;

    // 0x142ab2a1c: add rdx, rsi
    rdx = v6314;

    // 0x142ab2a1f: add r12, rax
    r12 = t92;

    // 0x142ab2a22: mov rax, rdi
    rax = v6263;

    // 0x142ab2a25: sub rax, rdx
    rax = t93;

    // 0x142ab2a28: add r12, rdx
    r12 = t94;

    // 0x142ab2a2b: mov r15, qword ptr [rbp - 0x58]
    r15 = v5904;

    // 0x142ab2a2f: imul rcx, r15
    rcx = v6334;

    // 0x142ab2a33: sub rax, rcx
    rax = t95;

    // 0x142ab2a36: add r12, rcx
    r12 = t96;

    // 0x142ab2a39: imul rax, r11
    rax = t97;

    // 0x142ab2a3d: mov r14, r11
    r14 = v6158;

    // 0x142ab2a44: add r12, rax
    r12 = t98;

    // 0x142ab2a54: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3167;

    // 0x142ab2a58: sub rdx, rdi
    rdx = t99;

    // 0x142ab2a65: add rax, rdx
    rax = t100;

    // 0x142ab2a68: mov rdx, r10
    rdx = v6229;

    // 0x142ab2a7c: mov r11, r9
    r11 = v6201;

    // 0x142ab2a7f: add rdi, rdx
    rdi = v6425;

    // 0x142ab2a92: imul rcx, r8
    rcx = v6487;

    // 0x142ab2a96: mov r10, r8
    r10 = v6249;

    // 0x142ab2a99: add rdx, rcx
    rdx = v6495;

    // 0x142ab2a9c: sub rax, rdx
    rax = t101;

    // 0x142ab2a9f: mov rdx, rax
    rdx = v6509;

    // 0x142ab2aa2: mov r9, r13
    r9 = v6273;

    // 0x142ab2abc: sub rsi, rdx
    rsi = v6542;

    // 0x142ab2acf: sub rax, rdx
    rax = v6509;

    // 0x142ab2ad2: add rcx, rdx
    rcx = v6568;

    // 0x142ab2ad9: imul r8, rbx
    r8 = v6560;

    // 0x142ab2add: sub rax, r8
    rax = t102;

    // 0x142ab2af0: mov r11, r14
    r11 = v6402;

    // 0x142ab2af3: or r11, r15
    r11 = t103;

    // 0x142ab2af6: imul rax, r11
    rax = t104;

    // 0x142ab2afa: add rdx, rax
    rdx = t105;

    // 0x142ab2b01: mov rax, qword ptr [rbp - 0x88]
    rax = v2984;

    // 0x142ab2b08: sub rax, qword ptr [rbp - 0xe8]
    rax = t106;

    // 0x142ab2b19: add rax, rcx
    rax = t107;

    // 0x142ab2b1c: mov r13, qword ptr [rbp - 0x40]
    r13 = v4724;

    // 0x142ab2b20: mov r14, r13
    r14 = v6685;

    // 0x142ab2b23: or r14, r10
    r14 = v6499;

    // 0x142ab2b26: or r14, r9
    r14 = v6689;

    // 0x142ab2b29: imul r14, rax
    r14 = v6677;

    // 0x142ab2b2d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3089;

    // 0x142ab2b34: sub rcx, r14
    rcx = t108;

    // 0x142ab2b37: sub rax, r14
    rax = t109;

    // 0x142ab2b3a: add r14, qword ptr [rbp - 0xf8]
    r14 = t110;

    // 0x142ab2b41: imul rcx, rbx
    rcx = v6709;

    // 0x142ab2b45: sub rax, rcx
    rax = t111;

    // 0x142ab2b48: add r14, rcx
    r14 = t112;

    // 0x142ab2b4b: imul rax, r11
    rax = t113;

    // 0x142ab2b4f: add r14, rax
    r14 = t114;

    // 0x142ab2b60: mov r10, qword ptr [rbp - 0x108]
    r10 = v3193;

    // 0x142ab2b67: sub r10, r9
    r10 = t115;

    // 0x142ab2b74: add r10, rax
    r10 = t116;

    // 0x142ab2b81: mov r8, qword ptr [rbp - 0x70]
    r8 = v4164;

    // 0x142ab2b85: mov ebx, r8d
    rbx = t117;

    // 0x142ab2b88: and ebx, r15d
    rbx = t118;

    // 0x142ab2b8b: mov rcx, r8
    rcx = v6800;

    // 0x142ab2b8e: shr rcx, 0x1d
    rcx = t119;

    // 0x142ab2b97: mov edx, ecx
    rdx = t120;

    // 0x142ab2b99: or edx, eax
    rdx = t121;

    // 0x142ab2b9b: lea eax, [r8 - 1]
    rax = t122;

    // 0x142ab2b9f: and eax, r15d
    rax = t123;

    // 0x142ab2ba7: setne dil
    rdi = t124;

    // 0x142ab2baf: seta sil
    rsi = t125;

    // 0x142ab2bb3: add ecx, edi
    rcx = t126;

    // 0x142ab2bba: lea ebx, [rcx + rax]
    rbx = t127;

    // 0x142ab2bbd: mov eax, ebx
    rax = t127;

    // 0x142ab2bbf: and eax, r15d
    rax = t128;

    // 0x142ab2bc2: sub ebx, edx
    rbx = t129;

    // 0x142ab2bc4: sub ebx, esi
    rbx = t130;

    // 0x142ab2bc6: and r15d, ebx
    r15 = t131;

    // 0x142ab2bc9: shl rbx, 0x1d
    rbx = t132;

    // 0x142ab2bcd: and r8d, 0x1fffffff
    r8 = t133;

    // 0x142ab2bd4: or r8, rbx
    r8 = t134;

    // 0x142ab2bdd: sete cl
    rcx = t135;

    // 0x142ab2be0: and dil, cl
    rdi = t136;

    // 0x142ab2bea: setb cl
    rcx = t137;

    // 0x142ab2bed: or cl, dil
    rcx = t138;

    // 0x142ab2bf0: add edx, esi
    rdx = t139;

    // 0x142ab2bf2: neg edx
    rdx = t140;

    // 0x142ab2bfa: sete dl
    rdx = t141;

    // 0x142ab2bfd: and sil, dl
    rsi = t142;

    // 0x142ab2c03: seta al
    rax = t143;

    // 0x142ab2c06: or al, sil
    rax = t144;

    // 0x142ab2c13: and rdx, r8
    rdx = t145;

    // 0x142ab2c16: sub cl, al
    rcx = t146;

    // 0x142ab2c18: movzx eax, cl
    rax = t147;

    // 0x142ab2c1b: shl rax, 0x3a
    rax = t148;

    // 0x142ab2c29: add rax, rcx
    rax = t149;

    // 0x142ab2c2c: add r9, r13
    r9 = v6767;

    // 0x142ab2c2f: sub rdx, r9
    rdx = t150;

    // 0x142ab2c32: add rax, rdx
    rax = t151;

    // 0x142ab2c35: imul rax, qword ptr [rbp - 0x10]
    rax = v7092;

    // 0x142ab2c3a: add r13, rax
    r13 = v7100;

    // 0x142ab2c3d: sub r10, r13
    r10 = t152;

    // 0x142ab2c40: mov rcx, r10
    rcx = v7112;

    // 0x142ab2c43: mov r13, qword ptr [rbp - 0x60]
    r13 = v5104;

    // 0x142ab2c55: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2794;

    // 0x142ab2c5f: sub rdx, rax
    rdx = t153;

    // 0x142ab2c62: sub rdx, rcx
    rdx = v7147;

    // 0x142ab2c6f: add rsi, rdx
    rsi = t154;

    // 0x142ab2c72: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6281;

    // 0x142ab2c76: imul rsi, rbx
    rsi = v7165;

    // 0x142ab2c7a: sub r10, rcx
    r10 = v7112;

    // 0x142ab2c7d: sub r10, rsi
    r10 = t155;

    // 0x142ab2c80: imul r10, r11
    r10 = t156;

    // 0x142ab2c84: add rax, r9
    rax = t157;

    // 0x142ab2c87: add rax, rcx
    rax = v7199;

    // 0x142ab2c8a: add rax, rsi
    rax = t158;

    // 0x142ab2c97: add r9, rax
    r9 = t159;

    // 0x142ab2c9a: add r9, r10
    r9 = t160;

    // 0x142ab2c9d: mov rdx, rdi
    rdx = v7130;

    // 0x142ab2cb1: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3206;

    // 0x142ab2ccb: mov rsi, qword ptr [rbp - 0x120]
    rsi = v2822;

    // 0x142ab2cd2: or rcx, rsi
    rcx = v7285;

    // 0x142ab2cd5: or rcx, rbx
    rcx = v7173;

    // 0x142ab2cd8: mov r10, rbx
    r10 = v7173;

    // 0x142ab2cdb: or rcx, r13
    rcx = v7294;

    // 0x142ab2cde: imul rcx, rdi
    rcx = v7268;

    // 0x142ab2ce5: mov r11, qword ptr [rbp - 0xd8]
    r11 = v4223;

    // 0x142ab2cf5: mov r15, qword ptr [rbp - 0x58]
    r15 = v5904;

    // 0x142ab2cf9: imul r11, r15
    r11 = v7332;

    // 0x142ab2d10: mov r8, qword ptr [rbp - 0x28]
    r8 = v6158;

    // 0x142ab2d14: imul rdi, r8
    rdi = t161;

    // 0x142ab2d18: add rax, rdi
    rax = t162;

    // 0x142ab2d1b: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5080;

    // 0x142ab2d29: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3210;

    // 0x142ab2d30: mov rbx, qword ptr [rbp - 0x78]
    rbx = v4377;

    // 0x142ab2d34: sub rbx, rdx
    rbx = t163;

    // 0x142ab2d3e: mov r11, qword ptr [rbp - 0x100]
    r11 = v2673;

    // 0x142ab2d45: mov rcx, qword ptr [rbp - 8]
    rcx = v6170;

    // 0x142ab2d50: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6646;

    // 0x142ab2d6d: setne al
    rax = t164;

    // 0x142ab2d79: mov r14, qword ptr [rbp - 0x10]
    r14 = v4959;

    // 0x142ab2d82: mov rcx, rsi
    rcx = v7285;

    // 0x142ab2d8f: imul rax, rbx
    rax = v7407;

    // 0x142ab2da1: mov rsi, qword ptr [rbp - 0x110]
    rsi = v3208;

    // 0x142ab2da8: sub rsi, rdx
    rsi = t165;

    // 0x142ab2dab: add rsi, rcx
    rsi = t166;

    // 0x142ab2dae: sub rsi, rax
    rsi = t167;

    // 0x142ab2dbb: add rcx, rsi
    rcx = t168;

    // 0x142ab2dbe: imul rcx, r15
    rcx = v7589;

    // 0x142ab2dc2: add rcx, rax
    rcx = t169;

    // 0x142ab2dc5: add rdx, rcx
    rdx = t170;

    // 0x142ab2dc8: neg rcx
    rcx = t171;

    // 0x142ab2dcb: mov rbx, r8
    rbx = v7380;

    // 0x142ab2dce: imul rcx, r8
    rcx = t172;

    // 0x142ab2dd2: add rcx, rdx
    rcx = t173;

    // 0x142ab2de6: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3141;

    // 0x142ab2dfb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5625;

    // 0x142ab2e05: sub rdx, rax
    rdx = v7676;

    // 0x142ab2e1f: add rdx, rax
    rdx = v7702;

    // 0x142ab2e22: mov r9, qword ptr [rbp - 0x20]
    r9 = v5554;

    // 0x142ab2e2a: add rdx, rcx
    rdx = v7704;

    // 0x142ab2e7b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4724;

    // 0x142ab2e9b: add rcx, rdx
    rcx = v7806;

    // 0x142ab2e9e: imul rcx, r14
    rcx = v7808;

    // 0x142ab2eb6: sub rdx, rsi
    rdx = v7820;

    // 0x142ab2ec6: imul rdi, qword ptr [rbp - 0x80]
    rdi = v7852;

    // 0x142ab2ee6: sub rdx, r8
    rdx = v7864;

    // 0x142ab2ef6: imul r9, r15
    r9 = v7904;

    // 0x142ab2f0a: imul r10, rbx
    r10 = t174;

    // 0x142ab2f0e: add rax, qword ptr [rbp - 0x90]
    rax = v3180;

    // 0x142ab2f18: add rax, rsi
    rax = v7946;

    // 0x142ab2f1e: add rax, r8
    rax = v7962;

    // 0x142ab2f24: add rax, r10
    rax = t175;

    // 0x142ab2f31: add rcx, rax
    rcx = t176;

    // 0x142ab2f34: add rcx, qword ptr [rbp - 8]
    rcx = t177;

    // 0x142ab2f38: mov r12, r11
    r12 = v7422;

    // 0x142ab2f42: pop rbp
    rbp = v2057;

    // 0x1403bcd72: mov rsp, r12
    rsp = v8012;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6415;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7448;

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
    rsi = v6757;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7233;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7386;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7631;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403bcd82: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t178;
    *(uint8_t*)0x7fff001fee4e = t179;
    *(uint8_t*)0x7fff001fee4d = t180;
    *(uint8_t*)0x7fff001fee4c = t181;
    *(uint8_t*)0x7fff001fee4b = t182;
    *(uint8_t*)0x7fff001fee4a = t183;
    *(uint8_t*)0x7fff001fee49 = t184;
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
    *(uint8_t*)0x7fff001fee77 = t185;
    *(uint8_t*)0x7fff001fee76 = t186;
    *(uint8_t*)0x7fff001fee75 = t187;
    *(uint8_t*)0x7fff001fee74 = t188;
    *(uint8_t*)0x7fff001fee73 = t189;
    *(uint8_t*)0x7fff001fee72 = t190;
    *(uint8_t*)0x7fff001fee71 = t191;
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
    *(uint8_t*)0x7fff001fee97 = t192;
    *(uint8_t*)0x7fff001fee96 = t193;
    *(uint8_t*)0x7fff001fee95 = t194;
    *(uint8_t*)0x7fff001fee94 = t195;
    *(uint8_t*)0x7fff001fee93 = t196;
    *(uint8_t*)0x7fff001fee92 = t197;
    *(uint8_t*)0x7fff001fee91 = t198;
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
    *(uint8_t*)0x7fff001feecf = t199;
    *(uint8_t*)0x7fff001feece = t200;
    *(uint8_t*)0x7fff001feecd = t201;
    *(uint8_t*)0x7fff001feecc = t202;
    *(uint8_t*)0x7fff001feecb = t203;
    *(uint8_t*)0x7fff001feeca = t204;
    *(uint8_t*)0x7fff001feec9 = t205;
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
    *(uint8_t*)0x7fff001fee27 = t206;
    *(uint8_t*)0x7fff001fee26 = t207;
    *(uint8_t*)0x7fff001fee25 = t208;
    *(uint8_t*)0x7fff001fee24 = t209;
    *(uint8_t*)0x7fff001fee23 = t210;
    *(uint8_t*)0x7fff001fee22 = t211;
    *(uint8_t*)0x7fff001fee21 = t212;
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
    *(uint8_t*)0x7fff001fef2f = t213;
    *(uint8_t*)0x7fff001fef2e = t214;
    *(uint8_t*)0x7fff001fef2d = t215;
    *(uint8_t*)0x7fff001fef2c = t216;
    *(uint8_t*)0x7fff001fef2b = t217;
    *(uint8_t*)0x7fff001fef2a = t218;
    *(uint8_t*)0x7fff001fef29 = t219;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t220;
    *(uint8_t*)0x7fff001fef3e = t221;
    *(uint8_t*)0x7fff001fef3d = t222;
    *(uint8_t*)0x7fff001fef3c = t223;
    *(uint8_t*)0x7fff001fef3b = t224;
    *(uint8_t*)0x7fff001fef3a = t225;
    *(uint8_t*)0x7fff001fef39 = t226;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t227;
    *(uint8_t*)0x7fff001fef46 = t228;
    *(uint8_t*)0x7fff001fef45 = t229;
    *(uint8_t*)0x7fff001fef44 = t230;
    *(uint8_t*)0x7fff001fef43 = t231;
    *(uint8_t*)0x7fff001fef42 = t232;
    *(uint8_t*)0x7fff001fef41 = t233;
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
    *(uint8_t*)0x7fff001fef67 = t234;
    *(uint8_t*)0x7fff001fef66 = t235;
    *(uint8_t*)0x7fff001fef65 = t236;
    *(uint8_t*)0x7fff001fef64 = t237;
    *(uint8_t*)0x7fff001fef63 = t238;
    *(uint8_t*)0x7fff001fef62 = t239;
    *(uint8_t*)0x7fff001fef61 = t240;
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
    *(uint8_t*)0x7fff001fef97 = t241;
    *(uint8_t*)0x7fff001fef96 = t242;
    *(uint8_t*)0x7fff001fef95 = t243;
    *(uint8_t*)0x7fff001fef94 = t244;
    *(uint8_t*)0x7fff001fef93 = t245;
    *(uint8_t*)0x7fff001fef92 = t246;
    *(uint8_t*)0x7fff001fef91 = t247;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t248;
    *(uint8_t*)0x7fff001fef9e = t249;
    *(uint8_t*)0x7fff001fef9d = t250;
    *(uint8_t*)0x7fff001fef9c = t251;
    *(uint8_t*)0x7fff001fef9b = t252;
    *(uint8_t*)0x7fff001fef9a = t253;
    *(uint8_t*)0x7fff001fef99 = t254;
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
    *(uint8_t*)0x7fff001fefb7 = t255;
    *(uint8_t*)0x7fff001fefb6 = t256;
    *(uint8_t*)0x7fff001fefb5 = t257;
    *(uint8_t*)0x7fff001fefb4 = t258;
    *(uint8_t*)0x7fff001fefb3 = t259;
    *(uint8_t*)0x7fff001fefb2 = t260;
    *(uint8_t*)0x7fff001fefb1 = t261;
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

    // 0x14045e3c8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142759597: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427595a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142ab1e88: push rbp
    *(uint8_t*)0x7fff001fee37 = t234;
    *(uint8_t*)0x7fff001fee36 = t235;
    *(uint8_t*)0x7fff001fee35 = t236;
    *(uint8_t*)0x7fff001fee34 = t237;
    *(uint8_t*)0x7fff001fee33 = t238;
    *(uint8_t*)0x7fff001fee32 = t239;
    *(uint8_t*)0x7fff001fee31 = t240;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142ab1ebc: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa1a2a8e007a45507;

    // 0x142ab1ec3: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v2822;

    // 0x142ab1ed6: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa1a2a8e007a45508;

    // 0x142ab1eed: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2792;

    // 0x142ab1f18: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x7cb9277be79f19a4;

    // 0x142ab1f56: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x163841adc0fe6bfa;

    // 0x142ab1f61: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = t262;
    *(uint8_t*)0x7fff001fedae = t263;
    *(uint8_t*)0x7fff001fedad = t264;
    *(uint8_t*)0x7fff001fedac = t265;
    *(uint8_t*)0x7fff001fedab = t266;
    *(uint8_t*)0x7fff001fedaa = t267;
    *(uint8_t*)0x7fff001feda9 = t268;
    *(uint64_t*)0x7fff001feda8 = v2984;

    // 0x142ab1f92: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x9d;
    *(uint8_t*)0x7fff001fed4e = 0xb5;
    *(uint8_t*)0x7fff001fed4d = 0x3e;
    *(uint8_t*)0x7fff001fed4c = 0x42;
    *(uint8_t*)0x7fff001fed4b = 0x37;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0x41;
    *(uint64_t*)0x7fff001fed48 = v3055;

    // 0x142ab1fb7: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t269;
    *(uint8_t*)0x7fff001fed46 = t270;
    *(uint8_t*)0x7fff001fed45 = t271;
    *(uint8_t*)0x7fff001fed44 = t272;
    *(uint8_t*)0x7fff001fed43 = t273;
    *(uint8_t*)0x7fff001fed42 = t274;
    *(uint8_t*)0x7fff001fed41 = t275;
    *(uint64_t*)0x7fff001fed40 = v3089;

    // 0x142ab1fcf: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xa7;
    *(uint8_t*)0x7fff001fed3e = 0xdf;
    *(uint8_t*)0x7fff001fed3d = 0x3d;
    *(uint8_t*)0x7fff001fed3c = 0x4b;
    *(uint8_t*)0x7fff001fed3b = 0x2;
    *(uint8_t*)0x7fff001fed3a = 0xdf;
    *(uint8_t*)0x7fff001fed39 = 0x1f;
    *(uint64_t*)0x7fff001fed38 = v3114;

    // 0x142ab1fdd: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x86;
    *(uint8_t*)0x7fff001fed9e = 0x64;
    *(uint8_t*)0x7fff001fed9d = 0xdd;
    *(uint8_t*)0x7fff001fed9c = 0x6b;
    *(uint8_t*)0x7fff001fed9b = 0xdd;
    *(uint8_t*)0x7fff001fed9a = 0x5f;
    *(uint8_t*)0x7fff001fed99 = 0x4d;
    *(uint64_t*)0x7fff001fed98 = v3141;

    // 0x142ab1fe9: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t276;
    *(uint8_t*)0x7fff001fee06 = t277;
    *(uint8_t*)0x7fff001fee05 = t278;
    *(uint8_t*)0x7fff001fee04 = t279;
    *(uint8_t*)0x7fff001fee03 = t280;
    *(uint8_t*)0x7fff001fee02 = t281;
    *(uint8_t*)0x7fff001fee01 = t282;
    *(uint64_t*)0x7fff001fee00 = v3154;

    // 0x142ab1ff2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t283;
    *(uint8_t*)0x7fff001fedfe = t284;
    *(uint8_t*)0x7fff001fedfd = t285;
    *(uint8_t*)0x7fff001fedfc = t286;
    *(uint8_t*)0x7fff001fedfb = t287;
    *(uint8_t*)0x7fff001fedfa = t288;
    *(uint8_t*)0x7fff001fedf9 = t289;
    *(uint64_t*)0x7fff001fedf8 = v3167;

    // 0x142ab1ffe: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3180;

    // 0x142ab200d: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t290;
    *(uint8_t*)0x7fff001fed2e = t291;
    *(uint8_t*)0x7fff001fed2d = t292;
    *(uint8_t*)0x7fff001fed2c = t293;
    *(uint8_t*)0x7fff001fed2b = t294;
    *(uint8_t*)0x7fff001fed2a = t295;
    *(uint8_t*)0x7fff001fed29 = t296;
    *(uint64_t*)0x7fff001fed28 = v3193;

    // 0x142ab202c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t297;
    *(uint8_t*)0x7fff001fed1e = t298;
    *(uint8_t*)0x7fff001fed1d = t299;
    *(uint8_t*)0x7fff001fed1c = t300;
    *(uint8_t*)0x7fff001fed1b = t301;
    *(uint8_t*)0x7fff001fed1a = t302;
    *(uint8_t*)0x7fff001fed19 = t303;
    *(uint64_t*)0x7fff001fed18 = v3210;

    // 0x142ab203d: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed0f = t304;
    *(uint8_t*)0x7fff001fed0e = t305;
    *(uint8_t*)0x7fff001fed0d = t306;
    *(uint8_t*)0x7fff001fed0c = t307;
    *(uint8_t*)0x7fff001fed0b = t308;
    *(uint8_t*)0x7fff001fed0a = t309;
    *(uint8_t*)0x7fff001fed09 = t310;
    *(uint64_t*)0x7fff001fed08 = v3133;

    // 0x142ab209c: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t311;
    *(uint8_t*)0x7fff001fed26 = t312;
    *(uint8_t*)0x7fff001fed25 = t313;
    *(uint8_t*)0x7fff001fed24 = t314;
    *(uint8_t*)0x7fff001fed23 = t315;
    *(uint8_t*)0x7fff001fed22 = t316;
    *(uint8_t*)0x7fff001fed21 = t317;
    *(uint64_t*)0x7fff001fed20 = v3208;

    // 0x142ab2148: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v3019;

    // 0x142ab21a4: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3495;

    // 0x142ab21d6: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3722;

    // 0x142ab21f4: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0xdd;
    *(uint8_t*)0x7fff001fee1e = 0xd0;
    *(uint8_t*)0x7fff001fee1d = 0x62;
    *(uint8_t*)0x7fff001fee1c = 0x48;
    *(uint8_t*)0x7fff001fee1b = 0x96;
    *(uint8_t*)0x7fff001fee1a = 0x2a;
    *(uint8_t*)0x7fff001fee19 = 0xf4;
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x142ab222c: mov qword ptr [rbp - 0x68], r14
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v3206;

    // 0x142ab2267: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x142ab22b8: cmp r14d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab22be: cmp eax, edi
    *(bytes<0>*)<sym> = 0x6b41ec9;

    // 0x142ab22ee: test esi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab22fb: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142ab2305: cmp ecx, r13d
    *(bytes<0>*)<sym> = 0x5025aa1;

    // 0x142ab2316: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t318;
    *(uint8_t*)0x7fff001fedc6 = t319;
    *(uint8_t*)0x7fff001fedc5 = t320;
    *(uint8_t*)0x7fff001fedc4 = t321;
    *(uint8_t*)0x7fff001fedc3 = t322;
    *(uint8_t*)0x7fff001fedc2 = t323;
    *(uint8_t*)0x7fff001fedc1 = t324;
    *(uint64_t*)0x7fff001fedc0 = v4164;

    // 0x142ab234b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0xb7;
    *(uint8_t*)0x7fff001fed5e = 0x50;
    *(uint8_t*)0x7fff001fed5d = 0x25;
    *(uint8_t*)0x7fff001fed5c = 0xaa;
    *(uint8_t*)0x7fff001fed5b = 0x16;
    *(uint8_t*)0x7fff001fed5a = 0xb4;
    *(uint8_t*)0x7fff001fed59 = 0x1e;
    *(uint64_t*)0x7fff001fed58 = v4223;

    // 0x142ab23b3: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xb7;
    *(uint8_t*)0x7fff001fed8e = 0x50;
    *(uint8_t*)0x7fff001fed8d = 0x25;
    *(uint8_t*)0x7fff001fed8c = 0xaa;
    *(uint8_t*)0x7fff001fed8b = 0x16;
    *(uint8_t*)0x7fff001fed8a = 0xb4;
    *(uint8_t*)0x7fff001fed89 = 0x1e;
    *(uint64_t*)0x7fff001fed88 = v4343;

    // 0x142ab241f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x62;
    *(uint8_t*)0x7fff001fed56 = 0x4a;
    *(uint8_t*)0x7fff001fed55 = 0x48;
    *(uint8_t*)0x7fff001fed54 = 0xaa;
    *(uint8_t*)0x7fff001fed53 = 0x3b;
    *(uint8_t*)0x7fff001fed52 = 0x4c;
    *(uint8_t*)0x7fff001fed51 = 0x13;
    *(uint64_t*)0x7fff001fed50 = v4477;

    // 0x142ab2448: mov dword ptr [rbp - 0x4c], eax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x1;
    *(uint32_t*)0x7fff001fede4 = 0x1;

    // 0x142ab248c: mov dword ptr [rbp - 0x48], eax
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede8 = 0x1;
    *(uint32_t*)0x7fff001fede8 = 0x1;

    // 0x142ab24d2: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x769139355c4490b1;

    // 0x142ab24d8: mov dword ptr [rbp - 0x44], edx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint32_t*)0x7fff001fedec = 0x1;

    // 0x142ab24e8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4724;

    // 0x142ab2579: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x7f;
    *(uint8_t*)0x7fff001fed76 = 0xe2;
    *(uint8_t*)0x7fff001fed75 = 0x3d;
    *(uint8_t*)0x7fff001fed74 = 0xa6;
    *(uint8_t*)0x7fff001fed73 = 0x5b;
    *(uint8_t*)0x7fff001fed72 = 0x7;
    *(uint8_t*)0x7fff001fed71 = 0x3b;
    *(uint64_t*)0x7fff001fed70 = v4895;

    // 0x142ab2597: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0xa8;
    *(uint8_t*)0x7fff001fed6e = 0x63;
    *(uint8_t*)0x7fff001fed6d = 0xc1;
    *(uint8_t*)0x7fff001fed6c = 0xa6;
    *(uint8_t*)0x7fff001fed6b = 0xd3;
    *(uint8_t*)0x7fff001fed6a = 0x4e;
    *(uint8_t*)0x7fff001fed69 = 0xc5;
    *(uint64_t*)0x7fff001fed68 = v4933;

    // 0x142ab25ab: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4959;

    // 0x142ab25d6: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4377;

    // 0x142ab260c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0xb1;
    *(uint8_t*)0x7fff001fed7e = 0x42;
    *(uint8_t*)0x7fff001fed7d = 0xb2;
    *(uint8_t*)0x7fff001fed7c = 0xcb;
    *(uint8_t*)0x7fff001fed7b = 0xeb;
    *(uint8_t*)0x7fff001fed7a = 0xab;
    *(uint8_t*)0x7fff001fed79 = 0x40;
    *(uint64_t*)0x7fff001fed78 = v5080;

    // 0x142ab2624: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5104;

    // 0x142ab2657: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = 0xd9;
    *(uint8_t*)0x7fff001fed66 = 0x10;
    *(uint8_t*)0x7fff001fed65 = 0xe0;
    *(uint8_t*)0x7fff001fed64 = 0x96;
    *(uint8_t*)0x7fff001fed63 = 0x56;
    *(uint8_t*)0x7fff001fed62 = 0xf7;
    *(uint8_t*)0x7fff001fed61 = 0x61;
    *(uint64_t*)0x7fff001fed60 = v5175;

    // 0x142ab2742: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5445;

    // 0x142ab278f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x6f4c8523f55d5fb5;

    // 0x142ab27a2: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5554;

    // 0x142ab27d5: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x4b;
    *(uint8_t*)0x7fff001fed86 = 0x5f;
    *(uint8_t*)0x7fff001fed85 = 0x88;
    *(uint8_t*)0x7fff001fed84 = 0x9e;
    *(uint8_t*)0x7fff001fed83 = 0x9b;
    *(uint8_t*)0x7fff001fed82 = 0x2d;
    *(uint8_t*)0x7fff001fed81 = 0xd2;
    *(uint64_t*)0x7fff001fed80 = v5625;

    // 0x142ab27e5: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0xf8;
    *(uint8_t*)0x7fff001fed96 = 0x90;
    *(uint8_t*)0x7fff001fed95 = 0x5d;
    *(uint8_t*)0x7fff001fed94 = 0x71;
    *(uint8_t*)0x7fff001fed93 = 0xb5;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0x7c;
    *(uint64_t*)0x7fff001fed90 = v5275;

    // 0x142ab28c9: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v5904;

    // 0x142ab2914: mov qword ptr [rcx + rbx], r12
    *(uint8_t*)0x7fff001ff00f = 0xb7;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x25;
    *(uint8_t*)0x7fff001ff00c = 0xaa;
    *(uint8_t*)0x7fff001ff00b = 0x16;
    *(uint8_t*)0x7fff001ff00a = 0xb4;
    *(uint8_t*)0x7fff001ff009 = 0x1e;
    *(uint64_t*)0x7fff001ff008 = v5976;

    // 0x142ab292f: cmp r10, rcx
    *(bytes<0>*)<sym> = t325;

    // 0x142ab293b: movzx ecx, dl
    *(bytes<0>*)<sym> = t326;
    *(bytes<0>*)<sym> = t327;

    // 0x142ab293e: and esi, ecx
    *(bytes<0>*)<sym> = t328;

    // 0x142ab29aa: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t329;
    *(uint8_t*)0x7fff001fee2e = t330;
    *(uint8_t*)0x7fff001fee2d = t331;
    *(uint8_t*)0x7fff001fee2c = t332;
    *(uint8_t*)0x7fff001fee2b = t333;
    *(uint8_t*)0x7fff001fee2a = t334;
    *(uint8_t*)0x7fff001fee29 = t335;
    *(uint64_t*)0x7fff001fee28 = v6170;

    // 0x142ab2a40: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t336;
    *(uint8_t*)0x7fff001fee0e = t337;
    *(uint8_t*)0x7fff001fee0d = t338;
    *(uint8_t*)0x7fff001fee0c = t339;
    *(uint8_t*)0x7fff001fee0b = t340;
    *(uint8_t*)0x7fff001fee0a = t341;
    *(uint8_t*)0x7fff001fee09 = t342;
    *(uint64_t*)0x7fff001fee08 = v6158;

    // 0x142ab2ad5: mov qword ptr [rbp - 0x30], rbx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6281;

    // 0x142ab2afd: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t343;
    *(uint8_t*)0x7fff001fedfe = t344;
    *(uint8_t*)0x7fff001fedfd = t345;
    *(uint8_t*)0x7fff001fedfc = t346;
    *(uint8_t*)0x7fff001fedfb = t347;
    *(uint8_t*)0x7fff001fedfa = t348;
    *(uint8_t*)0x7fff001fedf9 = t349;
    *(uint64_t*)0x7fff001fedf8 = v6646;

    // 0x142ab2b85: mov ebx, r8d
    *(bytes<0>*)<sym> = t350;

    // 0x142ab2b88: and ebx, r15d
    *(bytes<0>*)<sym> = t351;

    // 0x142ab2b97: mov edx, ecx
    *(bytes<0>*)<sym> = t352;

    // 0x142ab2b99: or edx, eax
    *(bytes<0>*)<sym> = t353;

    // 0x142ab2b9b: lea eax, [r8 - 1]
    *(bytes<0>*)<sym> = t354;

    // 0x142ab2b9f: and eax, r15d
    *(bytes<0>*)<sym> = t355;

    // 0x142ab2ba4: cmp eax, r15d
    *(bytes<0>*)<sym> = t356;

    // 0x142ab2bad: cmp ebx, eax
    *(bytes<0>*)<sym> = t357;

    // 0x142ab2bb3: add ecx, edi
    *(bytes<0>*)<sym> = t358;

    // 0x142ab2bba: lea ebx, [rcx + rax]
    *(bytes<0>*)<sym> = t359;

    // 0x142ab2bbf: and eax, r15d
    *(bytes<0>*)<sym> = t360;

    // 0x142ab2bc2: sub ebx, edx
    *(bytes<0>*)<sym> = t361;

    // 0x142ab2bc4: sub ebx, esi
    *(bytes<0>*)<sym> = t362;

    // 0x142ab2bc6: and r15d, ebx
    *(bytes<0>*)<sym> = t363;

    // 0x142ab2bcd: and r8d, 0x1fffffff
    *(bytes<0>*)<sym> = t364;

    // 0x142ab2bd7: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t365;

    // 0x142ab2be8: cmp eax, ecx
    *(bytes<0>*)<sym> = t366;

    // 0x142ab2bf0: add edx, esi
    *(bytes<0>*)<sym> = t367;

    // 0x142ab2bf2: neg edx
    *(bytes<0>*)<sym> = t368;

    // 0x142ab2bf4: test edx, 0x1ff80001
    *(bytes<0>*)<sym> = t369;

    // 0x142ab2c00: cmp r15d, eax
    *(bytes<0>*)<sym> = t370;

    // 0x142ab2c18: movzx eax, cl
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x142ab2d49: mov qword ptr [r11], rcx
    *(uint8_t*)0x7fff001fee47 = t373;
    *(uint8_t*)0x7fff001fee46 = t374;
    *(uint8_t*)0x7fff001fee45 = t375;
    *(uint8_t*)0x7fff001fee44 = t376;
    *(uint8_t*)0x7fff001fee43 = t377;
    *(uint8_t*)0x7fff001fee42 = t378;
    *(uint8_t*)0x7fff001fee41 = t379;
    *(uint64_t*)0x7fff001fee40 = v7424;

    // 0x142ab2d4c: mov qword ptr [r11 + 8], r12
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
    *(uint64_t*)0x7fff001fee48 = v6415;

    // 0x142ab2d54: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
    *(uint64_t*)0x7fff001fee70 = v7448;

    // 0x142ab2d58: mov qword ptr [r11 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t394;
    *(uint8_t*)0x7fff001feece = t395;
    *(uint8_t*)0x7fff001feecd = t396;
    *(uint8_t*)0x7fff001feecc = t397;
    *(uint8_t*)0x7fff001feecb = t398;
    *(uint8_t*)0x7fff001feeca = t399;
    *(uint8_t*)0x7fff001feec9 = t400;
    *(uint64_t*)0x7fff001feec8 = v6757;

    // 0x142ab2d5f: mov qword ptr [r11 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t401;
    *(uint8_t*)0x7fff001fef2e = t402;
    *(uint8_t*)0x7fff001fef2d = t403;
    *(uint8_t*)0x7fff001fef2c = t404;
    *(uint8_t*)0x7fff001fef2b = t405;
    *(uint8_t*)0x7fff001fef2a = t406;
    *(uint8_t*)0x7fff001fef29 = t407;
    *(uint64_t*)0x7fff001fef28 = v7233;

    // 0x142ab2d66: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t408;
    *(uint8_t*)0x7fff001fef36 = t409;
    *(uint8_t*)0x7fff001fef35 = t410;
    *(uint8_t*)0x7fff001fef34 = t411;
    *(uint8_t*)0x7fff001fef33 = t412;
    *(uint8_t*)0x7fff001fef32 = t413;
    *(uint8_t*)0x7fff001fef31 = t414;
    *(uint64_t*)0x7fff001fef30 = v7386;

    // 0x142ab2dd5: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t415;
    *(uint8_t*)0x7fff001fefb6 = t416;
    *(uint8_t*)0x7fff001fefb5 = t417;
    *(uint8_t*)0x7fff001fefb4 = t418;
    *(uint8_t*)0x7fff001fefb3 = t419;
    *(uint8_t*)0x7fff001fefb2 = t420;
    *(uint8_t*)0x7fff001fefb1 = t421;
    *(uint64_t*)0x7fff001fefb0 = v7631;

    // 0x142ab2e2d: mov qword ptr [r11 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x13;
    *(uint8_t*)0x7fff001fefde = 0x41;
    *(uint8_t*)0x7fff001fefdd = 0x80;
    *(uint8_t*)0x7fff001fefdc = 0x81;
    *(uint8_t*)0x7fff001fefdb = 0x6d;
    *(uint8_t*)0x7fff001fefda = 0xef;
    *(uint8_t*)0x7fff001fefd9 = 0x9a;
    *(uint64_t*)0x7fff001fefd8 = v7718;

    // 0x142ab2e3e: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x78;
    *(uint8_t*)0x7fff001fefe6 = 0x91;
    *(uint8_t*)0x7fff001fefe5 = 0xc6;
    *(uint8_t*)0x7fff001fefe4 = 0x28;
    *(uint8_t*)0x7fff001fefe3 = 0xbd;
    *(uint8_t*)0x7fff001fefe2 = 0xaa;
    *(uint8_t*)0x7fff001fefe1 = 0xb7;
    *(uint64_t*)0x7fff001fefe0 = v7737;

    // 0x142ab2e4f: mov qword ptr [r11 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = 0xb2;
    *(uint8_t*)0x7fff001fefee = 0xae;
    *(uint8_t*)0x7fff001fefed = 0x99;
    *(uint8_t*)0x7fff001fefec = 0x89;
    *(uint8_t*)0x7fff001fefeb = 0x2f;
    *(uint8_t*)0x7fff001fefea = 0x7f;
    *(uint8_t*)0x7fff001fefe9 = 0x3d;
    *(uint64_t*)0x7fff001fefe8 = v7750;

    // 0x142ab2e6a: mov qword ptr [r11 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = 0x98;
    *(uint8_t*)0x7fff001feff6 = 0xba;
    *(uint8_t*)0x7fff001feff5 = 0x6;
    *(uint8_t*)0x7fff001feff4 = 0xca;
    *(uint8_t*)0x7fff001feff3 = 0xda;
    *(uint8_t*)0x7fff001feff2 = 0x7;
    *(uint8_t*)0x7fff001feff1 = 0x59;
    *(uint64_t*)0x7fff001feff0 = v7773;

    // 0x1403bcd75: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xcd;
    *(uint64_t*)0x7fff001fee38 = 0x1403bcd7a;

    // 0x1403bcd82: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xcd;
    *(uint64_t*)0x7fff001feff8 = 0x1403bcd86;

    // 0xb75025aa16b41ec9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t422;
    *(uint8_t*)0xb75025aa16b41ec9 = t422;

    // 0xb75025aa16b41ecb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t423;
    *(uint8_t*)0xb75025aa16b41ec9 = t423;

    // 0xb75025aa16b41ecd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t424;
    *(uint8_t*)0xb75025aa16b41ec9 = t424;

    // 0xb75025aa16b41ecf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t425;
    *(uint8_t*)0xb75025aa16b41ec9 = t425;

    // 0xb75025aa16b41ed1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t426;
    *(uint8_t*)0xb75025aa16b41ec9 = t426;

    // 0xb75025aa16b41ed3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t427;
    *(uint8_t*)0xb75025aa16b41ec9 = t427;

    // 0xb75025aa16b41ed5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t428;
    *(uint8_t*)0xb75025aa16b41ec9 = t428;

    // 0xb75025aa16b41ed7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t429;
    *(uint8_t*)0xb75025aa16b41ec9 = t429;

    // 0xb75025aa16b41ed9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t430;
    *(uint8_t*)0xb75025aa16b41ec9 = t430;

    // 0xb75025aa16b41edb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t431;
    *(uint8_t*)0xb75025aa16b41ec9 = t431;

    // 0xb75025aa16b41edd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t432;
    *(uint8_t*)0xb75025aa16b41ec9 = t432;

    // 0xb75025aa16b41edf: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t433;
    *(uint8_t*)0xb75025aa16b41ec9 = t433;

    // 0xb75025aa16b41ee1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t434;
    *(uint8_t*)0xb75025aa16b41ec9 = t434;

    // 0xb75025aa16b41ee3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t435;
    *(uint8_t*)0xb75025aa16b41ec9 = t435;

    // 0xb75025aa16b41ee5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t436;
    *(uint8_t*)0xb75025aa16b41ec9 = t436;

    // 0xb75025aa16b41ee7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t437;
    *(uint8_t*)0xb75025aa16b41ec9 = t437;

    // 0xb75025aa16b41ee9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t438;
    *(uint8_t*)0xb75025aa16b41ec9 = t438;

    // 0xb75025aa16b41eeb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t439;
    *(uint8_t*)0xb75025aa16b41ec9 = t439;

    // 0xb75025aa16b41eed: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t440;
    *(uint8_t*)0xb75025aa16b41ec9 = t440;

    // 0xb75025aa16b41eef: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t441;
    *(uint8_t*)0xb75025aa16b41ec9 = t441;

    // 0xb75025aa16b41ef1: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t442;
    *(uint8_t*)0xb75025aa16b41ec9 = t442;

    // 0xb75025aa16b41ef3: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t443;
    *(uint8_t*)0xb75025aa16b41ec9 = t443;

    // 0xb75025aa16b41ef5: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t444;
    *(uint8_t*)0xb75025aa16b41ec9 = t444;

    // 0xb75025aa16b41ef7: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t445;
    *(uint8_t*)0xb75025aa16b41ec9 = t445;

    // 0xb75025aa16b41ef9: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t446;
    *(uint8_t*)0xb75025aa16b41ec9 = t446;

    // 0xb75025aa16b41efb: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t447;
    *(uint8_t*)0xb75025aa16b41ec9 = t447;

    // 0xb75025aa16b41efd: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t448;
    *(uint8_t*)0xb75025aa16b41ec9 = t448;

    // 0xb75025aa16b41eff: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t449;
    *(uint8_t*)0xb75025aa16b41ec9 = t449;

    // 0xb75025aa16b41f01: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t450;
    *(uint8_t*)0xb75025aa16b41ec9 = t450;

    // 0xb75025aa16b41f03: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t451;
    *(uint8_t*)0xb75025aa16b41ec9 = t451;

    // 0xb75025aa16b41f05: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t452;
    *(uint8_t*)0xb75025aa16b41ec9 = t452;

    // 0xb75025aa16b41f07: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t453;
    *(uint8_t*)0xb75025aa16b41ec9 = t453;

    // 0xb75025aa16b41f09: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t454;
    *(uint8_t*)0xb75025aa16b41ec9 = t454;

    // 0xb75025aa16b41f0b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t455;
    *(uint8_t*)0xb75025aa16b41ec9 = t455;

    // 0xb75025aa16b41f0d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t456;
    *(uint8_t*)0xb75025aa16b41ec9 = t456;

    // 0xb75025aa16b41f0f: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t457;
    *(uint8_t*)0xb75025aa16b41ec9 = t457;

    // 0xb75025aa16b41f11: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t458;
    *(uint8_t*)0xb75025aa16b41ec9 = t458;

    // 0xb75025aa16b41f13: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t459;
    *(uint8_t*)0xb75025aa16b41ec9 = t459;

    // 0xb75025aa16b41f15: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t460;
    *(uint8_t*)0xb75025aa16b41ec9 = t460;

    // 0xb75025aa16b41f17: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t461;
    *(uint8_t*)0xb75025aa16b41ec9 = t461;

    // 0xb75025aa16b41f19: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t462;
    *(uint8_t*)0xb75025aa16b41ec9 = t462;

    // 0xb75025aa16b41f1b: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t463;
    *(uint8_t*)0xb75025aa16b41ec9 = t463;

    // 0xb75025aa16b41f1d: add byte ptr [rax], al
    *(uint8_t*)0xb75025aa16b41ec9 = t464;
    *(uint8_t*)0xb75025aa16b41ec9 = t464;
```
