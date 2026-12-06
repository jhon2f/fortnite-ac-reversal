# Devirtualized pseudocode — chain driver_14041a3c4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041a3c4` |
| seed | `0x3ca04225da4ba95e` |
| insns_emulated | `4000` |
| expected_insns | `1037` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25c72` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1008 |
| raw mem_writes | 6995 |
| stmts after lifting | 8003 |
| constant-only writes before fold | 7070 |
| constant-only writes after fold  | 7070 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 6359 |
| CSE duplicate RHS avoided | 11 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25c74
```

## CSE common sub-expressions

```
    t1 = (v2894 - v2890)
    t2 = (v2906 - v2850)
    t3 = (v2916 + v2908)
    t4 = (v2850 + v2890)
    t5 = (v3130 & v3126)
    t6 = (0xa0 + v2983)
    t7 = (v3139 & v3126)
    t8 = (v2983 >> 0x22)
    t9 = zext<?>(v3163)
   t10 = zext<?>(v3166)
   t11 = (v3167 << 0x22)
   t12 = (v3175 | v3141)
   t13 = (v3191 - v3182)
   t14 = (v3216 - v3209)
   t15 = (v3226 + v3218)
   t16 = (v3209 + v2890)
   t17 = (v3343 + v3050)
   t18 = (v3380 + v3350)
   t19 = (v3410 - v3403)
   t20 = (v3420 + v3412)
   t21 = (v3307 - v3240)
   t22 = (v3439 + v3432)
   t23 = (v3447 - v3403)
   t24 = (v3475 + v3467)
   t25 = (v3403 + v3240)
   t26 = (0x20 + v3128)
   t27 = (v3600 & v3602)
   t28 = zext<?>(v3619)
   t29 = zext<?>(v3622)
   t30 = (v3623 << 0x22)
   t31 = (v3631 | v3604)
   t32 = (v3647 - v3638)
   t33 = (v3753 - v3746)
   t34 = (v3763 + v3755)
   t35 = (v3746 + v3493)
   t36 = (v3128 + v3804)
   t37 = (v3806 & v3602)
   t38 = zext<?>(v3823)
   t39 = (v3824 << 0x22)
   t40 = (v3839 | v3808)
   t41 = (v3855 - v3846)
   t42 = (v2898 - v3873)
   t43 = (v3888 + v3880)
   t44 = (v3873 + v3493)
   t45 = (v4191 + v3050)
   t46 = (v4208 + v4200)
   t47 = (v4232 + v4224)
   t48 = (v4109 + v2970)
   t49 = (v4242 - v4088)
   t50 = (v4902 ^ v4898)
   t51 = (v4904 * v4898)
   t52 = (v4915 >> 0x3c)
   t53 = (v4924 >> 0x20)
   t54 = (v4926 >> (zext<64>(extract<7:0>(v4917)) & 0x3f))
   t55 = (v4942 ^ v4940)
   t56 = (v4944 * v4940)
   t57 = (v4955 >> 0x3c)
   t58 = (v4964 >> 0x20)
   t59 = (v4966 >> (zext<64>(extract<7:0>(v4957)) & 0x3f))
   t60 = (v4933 ^ v4911)
   t61 = (v4980 * v4898)
   t62 = (v4973 ^ v4951)
   t63 = (v4991 * v4940)
   t64 = (v4998 ^ v4987)
   t65 = (v5078 ^ v5071)
   t66 = concat(extract<63:8>(v4951), ((v5085 == 1) ? 0x1 : 0x0))
   t67 = (v5106 ^ v5104)
   t68 = (v5108 * v5104)
   t69 = (v5119 >> 0x3c)
   t70 = (v5128 >> 0x20)
   t71 = (v5130 >> (zext<64>(extract<7:0>(v5121)) & 0x3f))
   t72 = (v5137 ^ v5115)
   t73 = (v5144 * v5104)
   t74 = (v5151 ^ v4987)
   t75 = (v5162 ^ v5155)
   t76 = concat(0x0, ((v5169 == 1) ? 0x1 : 0x0))
   t77 = (v5190 ^ v5188)
   t78 = (v5192 * v5188)
   t79 = (v5203 >> 0x3c)
   t80 = (v5212 >> 0x20)
   t81 = (v5214 >> (zext<64>(extract<7:0>(v5205)) & 0x3f))
   t82 = (v5221 ^ v5199)
   t83 = (v5228 * v5188)
   t84 = (v5235 ^ v4987)
   t85 = (v5246 ^ v5239)
   t86 = concat(extract<63:8>(v5239), ((v5253 == 1) ? 0x1 : 0x0))
   t87 = (v5274 ^ v5272)
   t88 = (v5276 * v5272)
   t89 = (v5287 >> 0x3c)
   t90 = (v5283 >> 0x20)
   t91 = (v5298 >> (zext<64>(extract<7:0>(v5291)) & 0x3f))
   t92 = (v5305 ^ v5289)
   t93 = (v5312 * v5272)
   t94 = (v5319 ^ v4987)
   t95 = (v5346 + v5338)
   t96 = zext<?>(v5356)
   t97 = concat(extract<63:8>(v5357), (((v5169 == 1) ? 0x1 : 0x0) & ((v5085 == 1) ? 0x1 : 0x0)))
   t98 = concat(extract<63:8>(v5357), ((((v5169 == 1) ? 0x1 : 0x0) & ((v5085 == 1) ? 0x1 : 0x0)) & ((v5253 == 1) ? 0x1 : 0x0)))
   t99 = zext<?>(v5374)
  t100 = (v5403 ^ v5399)
  t101 = (v5405 * v5399)
  t102 = (v5416 >> 0x3c)
  t103 = (v5425 >> 0x20)
  t104 = (v5427 >> (zext<64>(extract<7:0>(v5418)) & 0x3f))
  t105 = (v5434 ^ v5412)
  t106 = (v5449 * v5399)
  t107 = (v5462 ^ v5460)
  t108 = (v5466 * v5460)
  t109 = (v5477 >> 0x3c)
  t110 = (v5486 >> 0x20)
  t111 = (v5488 >> (zext<64>(extract<7:0>(v5479)) & 0x3f))
  t112 = (v5495 ^ v5473)
  t113 = (v5502 * v5460)
  t114 = (v5456 ^ v5509)
  t115 = (v5571 ^ v5564)
  t116 = concat(0x0, ((v5585 == 0) ? 0x1 : 0x0))
  t117 = (v5602 ^ v5600)
  t118 = (v5604 * v5600)
  t119 = (v5615 >> 0x3c)
  t120 = (v5624 >> 0x20)
  t121 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t122 = (v5633 ^ v5611)
  t123 = (v5640 * v5600)
  t124 = (v5647 ^ v5509)
  t125 = (v5658 ^ v5651)
  t126 = concat(0x0, ((v5672 == 0) ? 0x1 : 0x0))
  t127 = (v5689 ^ v5687)
  t128 = (v5693 * v5687)
  t129 = (v5704 >> 0x3c)
  t130 = (v5713 >> 0x20)
  t131 = (v5715 >> (zext<64>(extract<7:0>(v5706)) & 0x3f))
  t132 = (v5722 ^ v5700)
  t133 = (v5729 * v5687)
  t134 = (v5736 ^ v5509)
  t135 = (v5747 ^ v5740)
  t136 = concat(0x0, ((v5761 == 0) ? 0x1 : 0x0))
  t137 = (v5667 | v5580)
  t138 = (v5776 | v5756)
  t139 = concat(0x0, ((v5795 == 1) ? 0x1 : 0x0))
  t140 = (v5801 ^ v5799)
  t141 = (v5803 * v5799)
  t142 = (v5814 >> 0x3c)
  t143 = (v5823 >> 0x20)
  t144 = (v5825 >> (zext<64>(extract<7:0>(v5816)) & 0x3f))
  t145 = (v5832 ^ v5810)
  t146 = (v5839 * v5799)
  t147 = (v5846 ^ v5509)
  t148 = (v5928 + v5878)
  t149 = concat(extract<63:8>(v5700), 0x0)
  t150 = (v6456 * v6458)
  t151 = (v6631 * v6633)
  t152 = (v6633 - v6639)
  t153 = (v6635 - v6655)
  t154 = (v6677 - v6655)
  t155 = (v6700 + v6692)
  t156 = (v6799 | v6801)
  t157 = (v6812 | v6803)
  t158 = concat(0x0, (((v5672 == 0) ? 0x1 : 0x0) | ((v5585 == 0) ? 0x1 : 0x0)))
  t159 = concat(0x0, (((v5761 == 0) ? 0x1 : 0x0) | 0x1))
  t160 = concat(0x0, ((((v5761 == 0) ? 0x1 : 0x0) | 0x1) | (((v5672 == 0) ? 0x1 : 0x0) | ((v5585 == 0) ? 0x1 : 0x0))))
  t161 = (v6814 | v6828)
  t162 = concat(0x0, (((((v5761 == 0) ? 0x1 : 0x0) | 0x1) | (((v5672 == 0) ? 0x1 : 0x0) | ((v5585 == 0) ? 0x1 : 0x0))) & 0xf))
  t163 = zext<?>(v6886)
  t164 = (v6889 * v6789)
  t165 = (v6902 + v6896)
  t166 = (v6925 * v6918)
  t167 = (v6931 + v6927)
  t168 = (v6933 * v2970)
  t169 = (v7205 - v7166)
  t170 = (v7223 + v7215)
  t171 = (v7299 | v5080)
  t172 = (v7308 - v7310)
  t173 = concat(extract<63:8>(v7215), 0x1)
  t174 = (v7301 | v5164)
  t175 = concat(0x0, ((v7334 == 0) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v7334 == 0) ? 0x1 : 0x0) | 0x1))
  t177 = concat(0x0, ((((v7334 == 0) ? 0x1 : 0x0) | 0x1) & 0xf))
  t178 = zext<?>(v7443)
  t179 = (v7446 * v7312)
  t180 = (v7453 + v7310)
  t181 = concat(extract<63:8>(v7444), ((v5085 == 1) ? 0x1 : 0x0))
  t182 = concat(extract<63:8>(v7444), (((v5085 == 1) ? 0x1 : 0x0) & ((v5253 == 1) ? 0x1 : 0x0)))
  t183 = concat(extract<63:8>(v7444), ((((v5085 == 1) ? 0x1 : 0x0) & ((v5253 == 1) ? 0x1 : 0x0)) & ((v5169 == 1) ? 0x1 : 0x0)))
  t184 = zext<?>(v7517)
  t185 = (v7686 * v7688)
  t186 = (v7821 + v5850)
  t187 = (v8216 * v8214)
  t188 = (v8222 >> 0x20)
  t189 = (v8231 >> 0x3c)
  t190 = (v8224 >> (zext<64>(extract<7:0>(v8233)) & 0x3f))
  t191 = (v8240 ^ v8218)
  t192 = (v8249 * v8214)
  t193 = (v8256 ^ v8210)
  t194 = (v8281 * v8260)
  t195 = -(v8283)
  t196 = (v8299 * v8260)
  t197 = (v8305 ^ v8210)
  t198 = (v8307 ^ v8301)
  t199 = (v8321 * v8260)
  t200 = (v8327 - v8323)
  t201 = extract<63:56>(v2048)
  t202 = extract<55:48>(v2048)
  t203 = extract<47:40>(v2048)
  t204 = extract<39:32>(v2048)
  t205 = extract<31:24>(v2048)
  t206 = extract<23:16>(v2048)
  t207 = extract<15:8>(v2048)
  t208 = extract<63:56>(v2050)
  t209 = extract<55:48>(v2050)
  t210 = extract<47:40>(v2050)
  t211 = extract<39:32>(v2050)
  t212 = extract<31:24>(v2050)
  t213 = extract<23:16>(v2050)
  t214 = extract<15:8>(v2050)
  t215 = extract<63:56>(v2054)
  t216 = extract<55:48>(v2054)
  t217 = extract<47:40>(v2054)
  t218 = extract<39:32>(v2054)
  t219 = extract<31:24>(v2054)
  t220 = extract<23:16>(v2054)
  t221 = extract<15:8>(v2054)
  t222 = extract<63:56>(v2058)
  t223 = extract<55:48>(v2058)
  t224 = extract<47:40>(v2058)
  t225 = extract<39:32>(v2058)
  t226 = extract<31:24>(v2058)
  t227 = extract<23:16>(v2058)
  t228 = extract<15:8>(v2058)
  t229 = extract<63:56>(v2056)
  t230 = extract<55:48>(v2056)
  t231 = extract<47:40>(v2056)
  t232 = extract<39:32>(v2056)
  t233 = extract<31:24>(v2056)
  t234 = extract<23:16>(v2056)
  t235 = extract<15:8>(v2056)
  t236 = extract<63:56>(v2051)
  t237 = extract<55:48>(v2051)
  t238 = extract<47:40>(v2051)
  t239 = extract<39:32>(v2051)
  t240 = extract<31:24>(v2051)
  t241 = extract<23:16>(v2051)
  t242 = extract<15:8>(v2051)
  t243 = extract<63:56>(v2053)
  t244 = extract<55:48>(v2053)
  t245 = extract<47:40>(v2053)
  t246 = extract<39:32>(v2053)
  t247 = extract<31:24>(v2053)
  t248 = extract<23:16>(v2053)
  t249 = extract<15:8>(v2053)
  t250 = extract<63:56>(v2055)
  t251 = extract<55:48>(v2055)
  t252 = extract<47:40>(v2055)
  t253 = extract<39:32>(v2055)
  t254 = extract<31:24>(v2055)
  t255 = extract<23:16>(v2055)
  t256 = extract<15:8>(v2055)
  t257 = extract<63:56>(v2057)
  t258 = extract<55:48>(v2057)
  t259 = extract<47:40>(v2057)
  t260 = extract<39:32>(v2057)
  t261 = extract<31:24>(v2057)
  t262 = extract<23:16>(v2057)
  t263 = extract<15:8>(v2057)
  t264 = extract<63:56>(v2403)
  t265 = extract<55:48>(v2403)
  t266 = extract<47:40>(v2403)
  t267 = extract<39:32>(v2403)
  t268 = extract<31:24>(v2403)
  t269 = extract<23:16>(v2403)
  t270 = extract<15:8>(v2403)
  t271 = extract<63:56>(v2059)
  t272 = extract<55:48>(v2059)
  t273 = extract<47:40>(v2059)
  t274 = extract<39:32>(v2059)
  t275 = extract<31:24>(v2059)
  t276 = extract<23:16>(v2059)
  t277 = extract<15:8>(v2059)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2818)
  t286 = extract<55:48>(v2818)
  t287 = extract<47:40>(v2818)
  t288 = extract<39:32>(v2818)
  t289 = extract<31:24>(v2818)
  t290 = extract<23:16>(v2818)
  t291 = extract<15:8>(v2818)
  t292 = extract<63:56>(v2831)
  t293 = extract<55:48>(v2831)
  t294 = extract<47:40>(v2831)
  t295 = extract<39:32>(v2831)
  t296 = extract<31:24>(v2831)
  t297 = extract<23:16>(v2831)
  t298 = extract<15:8>(v2831)
  t299 = extract<63:56>(v2970)
  t300 = extract<55:48>(v2970)
  t301 = extract<47:40>(v2970)
  t302 = extract<39:32>(v2970)
  t303 = extract<31:24>(v2970)
  t304 = extract<23:16>(v2970)
  t305 = extract<15:8>(v2970)
  t306 = extract<63:56>(v3011)
  t307 = extract<55:48>(v3011)
  t308 = extract<47:40>(v3011)
  t309 = extract<39:32>(v3011)
  t310 = extract<31:24>(v3011)
  t311 = extract<23:16>(v3011)
  t312 = extract<15:8>(v3011)
  t313 = extract<63:56>(v3037)
  t314 = extract<55:48>(v3037)
  t315 = extract<47:40>(v3037)
  t316 = extract<39:32>(v3037)
  t317 = extract<31:24>(v3037)
  t318 = extract<23:16>(v3037)
  t319 = extract<15:8>(v3037)
  t320 = extract<63:56>(v3078)
  t321 = extract<55:48>(v3078)
  t322 = extract<47:40>(v3078)
  t323 = extract<39:32>(v3078)
  t324 = extract<31:24>(v3078)
  t325 = extract<23:16>(v3078)
  t326 = extract<15:8>(v3078)
  t327 = (v3141 - v3132)
  t328 = extract<31:0>(v3148)
  t329 = (v3163 + zext<?>(v3157))
  t330 = extract<63:56>(v3350)
  t331 = extract<55:48>(v3350)
  t332 = extract<47:40>(v3350)
  t333 = extract<39:32>(v3350)
  t334 = extract<31:24>(v3350)
  t335 = extract<23:16>(v3350)
  t336 = extract<15:8>(v3350)
  t337 = extract<63:56>(v3050)
  t338 = extract<55:48>(v3050)
  t339 = extract<47:40>(v3050)
  t340 = extract<39:32>(v3050)
  t341 = extract<31:24>(v3050)
  t342 = extract<23:16>(v3050)
  t343 = extract<15:8>(v3050)
  t344 = extract<63:56>(v3382)
  t345 = extract<55:48>(v3382)
  t346 = extract<47:40>(v3382)
  t347 = extract<39:32>(v3382)
  t348 = extract<31:24>(v3382)
  t349 = extract<23:16>(v3382)
  t350 = extract<15:8>(v3382)
  t351 = extract<63:56>(v3128)
  t352 = extract<55:48>(v3128)
  t353 = extract<47:40>(v3128)
  t354 = extract<39:32>(v3128)
  t355 = extract<31:24>(v3128)
  t356 = extract<23:16>(v3128)
  t357 = extract<15:8>(v3128)
  t358 = (v3604 - v3132)
  t359 = (v3619 + zext<?>(v3613))
  t360 = extract<63:56>(v3493)
  t361 = extract<55:48>(v3493)
  t362 = extract<47:40>(v3493)
  t363 = extract<39:32>(v3493)
  t364 = extract<31:24>(v3493)
  t365 = extract<23:16>(v3493)
  t366 = extract<15:8>(v3493)
  t367 = (v3808 - v3804)
  t368 = (extract<31:0>(v3148) + zext<?>(v3817))
  t369 = extract<63:56>(v5080)
  t370 = extract<55:48>(v5080)
  t371 = extract<47:40>(v5080)
  t372 = extract<39:32>(v5080)
  t373 = extract<31:24>(v5080)
  t374 = extract<23:16>(v5080)
  t375 = extract<15:8>(v5080)
  t376 = ((v5085 == 1) ? 0x1 : 0x0)
  t377 = extract<63:56>(v5164)
  t378 = extract<55:48>(v5164)
  t379 = extract<47:40>(v5164)
  t380 = extract<39:32>(v5164)
  t381 = extract<31:24>(v5164)
  t382 = extract<23:16>(v5164)
  t383 = extract<15:8>(v5164)
  t384 = ((v5169 == 1) ? 0x1 : 0x0)
  t385 = extract<63:56>(v5248)
  t386 = extract<55:48>(v5248)
  t387 = extract<47:40>(v5248)
  t388 = extract<39:32>(v5248)
  t389 = extract<31:24>(v5248)
  t390 = extract<23:16>(v5248)
  t391 = extract<15:8>(v5248)
  t392 = ((v5253 == 1) ? 0x1 : 0x0)
  t393 = extract<31:0>(v5182)
  t394 = ((((v5169 == 1) ? 0x1 : 0x0) & ((v5085 == 1) ? 0x1 : 0x0)) & ((v5253 == 1) ? 0x1 : 0x0))
  t395 = zext<?>(v5373)
  t396 = extract<63:56>(v5850)
  t397 = extract<55:48>(v5850)
  t398 = extract<47:40>(v5850)
  t399 = extract<39:32>(v5850)
  t400 = extract<31:24>(v5850)
  t401 = extract<23:16>(v5850)
  t402 = extract<15:8>(v5850)
  t403 = (((((v5761 == 0) ? 0x1 : 0x0) | 0x1) | (((v5672 == 0) ? 0x1 : 0x0) | ((v5585 == 0) ? 0x1 : 0x0))) & 0xf)
  t404 = zext<?>(v6885)
  t405 = extract<63:56>(v6758)
  t406 = extract<55:48>(v6758)
  t407 = extract<47:40>(v6758)
  t408 = extract<39:32>(v6758)
  t409 = extract<31:24>(v6758)
  t410 = extract<23:16>(v6758)
  t411 = extract<15:8>(v6758)
  t412 = extract<63:56>(v6910)
  t413 = extract<55:48>(v6910)
  t414 = extract<47:40>(v6910)
  t415 = extract<39:32>(v6910)
  t416 = extract<31:24>(v6910)
  t417 = extract<23:16>(v6910)
  t418 = extract<15:8>(v6910)
  t419 = extract<63:56>(v6941)
  t420 = extract<55:48>(v6941)
  t421 = extract<47:40>(v6941)
  t422 = extract<39:32>(v6941)
  t423 = extract<31:24>(v6941)
  t424 = extract<23:16>(v6941)
  t425 = extract<15:8>(v6941)
  t426 = ((((v7334 == 0) ? 0x1 : 0x0) | 0x1) & 0xf)
  t427 = zext<?>(v7442)
  t428 = extract<63:56>(v7457)
  t429 = extract<55:48>(v7457)
  t430 = extract<47:40>(v7457)
  t431 = extract<39:32>(v7457)
  t432 = extract<31:24>(v7457)
  t433 = extract<23:16>(v7457)
  t434 = extract<15:8>(v7457)
  t435 = ((((v5085 == 1) ? 0x1 : 0x0) & ((v5253 == 1) ? 0x1 : 0x0)) & ((v5169 == 1) ? 0x1 : 0x0))
  t436 = zext<?>(v7516)
  t437 = extract<63:56>(v8088)
  t438 = extract<55:48>(v8088)
  t439 = extract<47:40>(v8088)
  t440 = extract<39:32>(v8088)
  t441 = extract<31:24>(v8088)
  t442 = extract<23:16>(v8088)
  t443 = extract<15:8>(v8088)
  t444 = extract<63:56>(v8096)
  t445 = extract<55:48>(v8096)
  t446 = extract<47:40>(v8096)
  t447 = extract<39:32>(v8096)
  t448 = extract<31:24>(v8096)
  t449 = extract<23:16>(v8096)
  t450 = extract<15:8>(v8096)
  t451 = extract<63:56>(v8128)
  t452 = extract<55:48>(v8128)
  t453 = extract<47:40>(v8128)
  t454 = extract<39:32>(v8128)
  t455 = extract<31:24>(v8128)
  t456 = extract<23:16>(v8128)
  t457 = extract<15:8>(v8128)
  t458 = extract<63:56>(v8126)
  t459 = extract<55:48>(v8126)
  t460 = extract<47:40>(v8126)
  t461 = extract<39:32>(v8126)
  t462 = extract<31:24>(v8126)
  t463 = extract<23:16>(v8126)
  t464 = extract<15:8>(v8126)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019280e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140e0adef: mov rbp, rsp
    rbp = v2783;

    // 0x140e0adf9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140e0ae04: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140e0ae0d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140e0ae19: mov rdi, r12
    rdi = v2673;

    // 0x140e0ae1c: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x140e0ae56: mov r15, qword ptr [rdi + 0x158]
    r15 = v2059;

    // 0x140e0ae64: mov r13, rax
    r13 = v2892;

    // 0x140e0ae67: mov rcx, rax
    rcx = v2892;

    // 0x140e0ae6a: sub r13, r15
    r13 = t1;

    // 0x140e0ae6d: mov rdx, r13
    rdx = v2898;

    // 0x140e0ae70: sub rdx, r8
    rdx = t2;

    // 0x140e0ae7d: add rsi, rdx
    rsi = t3;

    // 0x140e0ae8c: add r8, r15
    r8 = t4;

    // 0x140e0ae8f: add r8, rsi
    r8 = v2943;

    // 0x140e0ae99: mov rax, qword ptr [rdi + 0x50]
    rax = v2054;

    // 0x140e0aea4: mov r10, qword ptr [rdi + 0x88]
    r10 = v2058;

    // 0x140e0aeab: mov rax, qword ptr [rdi + 0xa8]
    rax = v2315;

    // 0x140e0aeb6: mov rax, qword ptr [rdi + 0xc0]
    rax = v2390;

    // 0x140e0aec4: mov rax, qword ptr [rdi + 0xe8]
    rax = v2051;

    // 0x140e0aecf: mov rdx, qword ptr [rdi + 0xf0]
    rdx = v2406;

    // 0x140e0aedd: mov rax, qword ptr [rdi + 0x100]
    rax = v2055;

    // 0x140e0aeeb: mov rsi, qword ptr [rdi + 0x120]
    rsi = v2057;

    // 0x140e0af0e: mov rax, qword ptr [rdi + 0x170]
    rax = v2049;

    // 0x140e0af1c: mov rax, qword ptr [rdi + 0x198]
    rax = v2729;

    // 0x140e0af4d: mov rdi, r10
    rdi = v2983;

    // 0x140e0af50: mov r8, r10
    r8 = v2983;

    // 0x140e0af53: and r8, rax
    r8 = t5;

    // 0x140e0af56: lea r9, [r10 + 0xa0]
    r9 = t6;

    // 0x140e0af5d: and r9, rax
    r9 = t7;

    // 0x140e0af60: shr r10, 0x22
    r10 = t8;

    // 0x140e0af67: mov r11d, r10d
    r11 = t9;

    // 0x140e0af6a: adc r11d, 0
    r11 = t10;

    // 0x140e0af6e: shl r11, 0x22
    r11 = t11;

    // 0x140e0af72: or r11, r9
    r11 = t12;

    // 0x140e0af75: mov rax, rcx
    rax = v2896;

    // 0x140e0af78: mov r9, rcx
    r9 = v2896;

    // 0x140e0af7b: sub r9, r11
    r9 = t13;

    // 0x140e0af94: mov r11, r13
    r11 = v2898;

    // 0x140e0af97: sub r11, r9
    r11 = t14;

    // 0x140e0afa4: add rbx, r11
    rbx = t15;

    // 0x140e0afab: mov rcx, r15
    rcx = v2890;

    // 0x140e0afae: add r9, r15
    r9 = t16;

    // 0x140e0afb1: add r9, rbx
    r9 = v3242;

    // 0x140e0afe2: mov r15, qword ptr [rbp - 0x10]
    r15 = v2985;

    // 0x140e0afe6: mov r11, r15
    r11 = v3307;

    // 0x140e0b00d: add rbx, rsi
    rbx = t17;

    // 0x140e0b028: add r11, rbx
    r11 = t18;

    // 0x140e0b03c: mov r11, r13
    r11 = v2898;

    // 0x140e0b03f: sub r11, r9
    r11 = t19;

    // 0x140e0b04c: add rbx, r11
    rbx = t20;

    // 0x140e0b05c: sub r15, rcx
    r15 = t21;

    // 0x140e0b05f: add r15, r11
    r15 = t22;

    // 0x140e0b066: sub r15, r9
    r15 = t23;

    // 0x140e0b069: sub r15, rbx
    r15 = v3459;

    // 0x140e0b076: add r11, r15
    r11 = t24;

    // 0x140e0b079: add r9, rcx
    r9 = t25;

    // 0x140e0b07c: mov rax, rcx
    rax = v3240;

    // 0x140e0b07f: add r9, rbx
    r9 = v3485;

    // 0x140e0b08a: add r9, r11
    r9 = v3495;

    // 0x140e0b0c7: lea r9, [rdi + 0x20]
    r9 = t26;

    // 0x140e0b0d5: and r9, rdx
    r9 = t27;

    // 0x140e0b0db: mov r8d, r10d
    r8 = t28;

    // 0x140e0b0de: adc r8d, 0
    r8 = t29;

    // 0x140e0b0e2: shl r8, 0x22
    r8 = t30;

    // 0x140e0b0e6: or r8, r9
    r8 = t31;

    // 0x140e0b0f0: mov r9, rcx
    r9 = v3645;

    // 0x140e0b0f3: sub r9, r8
    r9 = t32;

    // 0x140e0b0fe: mov r9, r8
    r9 = v3661;

    // 0x140e0b10e: add r11, r8
    r11 = v3672;

    // 0x140e0b114: mov rbx, r8
    rbx = v3661;

    // 0x140e0b12b: mov r9, rcx
    r9 = v3645;

    // 0x140e0b147: mov r11, r13
    r11 = v2898;

    // 0x140e0b14a: sub r11, r9
    r11 = t33;

    // 0x140e0b157: add r15, r11
    r15 = t34;

    // 0x140e0b165: add r9, rax
    r9 = t35;

    // 0x140e0b168: add r9, r15
    r9 = v3788;

    // 0x140e0b171: lea r15, [rdi + r11]
    r15 = t36;

    // 0x140e0b175: and r15, rdx
    r15 = t37;

    // 0x140e0b17b: adc r10d, 0
    r10 = t38;

    // 0x140e0b18e: shl r10, 0x22
    r10 = t39;

    // 0x140e0b192: or r10, r15
    r10 = t40;

    // 0x140e0b195: mov rdx, rcx
    rdx = v3645;

    // 0x140e0b198: mov r9, rcx
    r9 = v3645;

    // 0x140e0b19b: sub r9, r10
    r9 = t41;

    // 0x140e0b1b3: sub r13, r9
    r13 = t42;

    // 0x140e0b1c0: add r11, r13
    r11 = t43;

    // 0x140e0b1c7: add r9, rax
    r9 = t44;

    // 0x140e0b1ca: add r9, r11
    r9 = v3902;

    // 0x140e0b1d7: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3104;

    // 0x140e0b1e5: or rcx, rdi
    rcx = v3929;

    // 0x140e0b1f3: or rax, r10
    rax = v3956;

    // 0x140e0b228: mov rdi, rdx
    rdi = v3853;

    // 0x140e0b22b: mov r13, rdx
    r13 = v3853;

    // 0x140e0b22e: mov r11, qword ptr [rbp - 0x98]
    r11 = v2998;

    // 0x140e0b238: mov r9, rdi
    r9 = v4023;

    // 0x140e0b252: add rax, r10
    rax = v4055;

    // 0x140e0b267: mov rax, r11
    rax = v4021;

    // 0x140e0b26a: mov rcx, r11
    rcx = v4021;

    // 0x140e0b2cd: mov rbx, rax
    rbx = v4090;

    // 0x140e0b2d3: add r11, rsi
    r11 = t45;

    // 0x140e0b2d6: add r11, rbx
    r11 = t46;

    // 0x140e0b2d9: sub r11, rdi
    r11 = v4216;

    // 0x140e0b2e6: add rbx, r11
    rbx = t47;

    // 0x140e0b2e9: add r10, qword ptr [rbp - 0x90]
    r10 = t48;

    // 0x140e0b2f0: sub r10, rcx
    r10 = t49;

    // 0x140e0b2f3: sub r10, rdi
    r10 = v4250;

    // 0x140e0b2f9: mov r11, rcx
    r11 = v4088;

    // 0x140e0b2fc: add r9, rdi
    r9 = v4266;

    // 0x140e0b303: sub r10, rbx
    r10 = v4258;

    // 0x140e0b306: add r9, rbx
    r9 = v4276;

    // 0x140e0b309: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3296;

    // 0x140e0b311: add r9, r10
    r9 = v4296;

    // 0x140e0b336: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2985;

    // 0x140e0b33a: mov rcx, r13
    rcx = v4019;

    // 0x140e0b354: mov r13, r12
    r13 = v2888;

    // 0x140e0b364: mov r12, r14
    r12 = v2846;

    // 0x140e0b36a: sub rcx, rdi
    rcx = v4389;

    // 0x140e0b37d: add rdx, rdi
    rdx = v4415;

    // 0x140e0b384: add rdx, r9
    rdx = v4423;

    // 0x140e0b3b8: add rdx, r10
    rdx = v4473;

    // 0x140e0b3bf: add rax, rdx
    rax = v4491;

    // 0x140e0b3d3: mov rdx, r8
    rdx = v3661;

    // 0x140e0b3d6: xor rdx, rax
    rdx = v4530;

    // 0x140e0b3dd: mov rcx, rdx
    rcx = v4541;

    // 0x140e0b3e4: mov rdi, rdx
    rdi = v4541;

    // 0x140e0b3fb: mov r11, r8
    r11 = v3661;

    // 0x140e0b3fe: xor r11, r9
    r11 = v4577;

    // 0x140e0b405: mov rcx, r11
    rcx = v4588;

    // 0x140e0b40c: mov rdx, r11
    rdx = v4588;

    // 0x140e0b42e: mov r11, r8
    r11 = v3661;

    // 0x140e0b431: xor r11, r9
    r11 = v4639;

    // 0x140e0b438: mov rcx, r11
    rcx = v4650;

    // 0x140e0b43f: mov rbx, r11
    rbx = v4650;

    // 0x140e0b47d: mov r9, r8
    r9 = v3661;

    // 0x140e0b480: xor r9, rdi
    r9 = v4723;

    // 0x140e0b487: mov rcx, r9
    rcx = v4734;

    // 0x140e0b48e: mov r11, r9
    r11 = v4734;

    // 0x140e0b495: shr r11, cl
    r11 = v4749;

    // 0x140e0b4c2: xor r8, rdi
    r8 = v4807;

    // 0x140e0b4c9: mov rcx, r8
    rcx = v4816;

    // 0x140e0b4d0: mov r9, r8
    r9 = v4816;

    // 0x140e0b508: mov r10, qword ptr [rbp - 0x28]
    r10 = v3128;

    // 0x140e0b50c: mov r9, r10
    r9 = v4900;

    // 0x140e0b50f: xor r9, r8
    r9 = t50;

    // 0x140e0b512: imul r9, r8
    r9 = t51;

    // 0x140e0b516: mov rcx, r9
    rcx = v4911;

    // 0x140e0b519: shr rcx, 0x3c
    rcx = t52;

    // 0x140e0b51d: mov rdi, r9
    rdi = v4911;

    // 0x140e0b520: shr rdi, 0x20
    rdi = t53;

    // 0x140e0b524: shr rdi, cl
    rdi = t54;

    // 0x140e0b531: mov rbx, r10
    rbx = v4900;

    // 0x140e0b534: xor rbx, r11
    rbx = t55;

    // 0x140e0b537: imul rbx, r11
    rbx = t56;

    // 0x140e0b53b: mov rcx, rbx
    rcx = v4951;

    // 0x140e0b53e: shr rcx, 0x3c
    rcx = t57;

    // 0x140e0b542: mov r15, rbx
    r15 = v4951;

    // 0x140e0b545: shr r15, 0x20
    r15 = t58;

    // 0x140e0b549: shr r15, cl
    r15 = t59;

    // 0x140e0b54c: xor rdi, r9
    rdi = t60;

    // 0x140e0b54f: imul rdi, r8
    rdi = t61;

    // 0x140e0b553: xor r15, rbx
    r15 = t62;

    // 0x140e0b556: imul r15, r11
    r15 = t63;

    // 0x140e0b582: sub rdx, rax
    rdx = v5057;

    // 0x140e0b589: xor r15, rdi
    r15 = t64;

    // 0x140e0b596: xor rcx, r15
    rcx = t65;

    // 0x140e0b5a0: sete bl
    rbx = t66;

    // 0x140e0b5b0: mov r9, r10
    r9 = v4900;

    // 0x140e0b5b3: xor r9, r8
    r9 = t67;

    // 0x140e0b5b6: imul r9, r8
    r9 = t68;

    // 0x140e0b5ba: mov rcx, r9
    rcx = v5115;

    // 0x140e0b5bd: shr rcx, 0x3c
    rcx = t69;

    // 0x140e0b5c1: mov r11, r9
    r11 = v5115;

    // 0x140e0b5c4: shr r11, 0x20
    r11 = t70;

    // 0x140e0b5c8: shr r11, cl
    r11 = t71;

    // 0x140e0b5cb: xor r11, r9
    r11 = t72;

    // 0x140e0b5ce: imul r11, r8
    r11 = t73;

    // 0x140e0b5d2: xor r11, rdi
    r11 = t74;

    // 0x140e0b5df: xor rcx, r11
    rcx = t75;

    // 0x140e0b5e9: sete sil
    rsi = t76;

    // 0x140e0b5fb: mov r9, r10
    r9 = v4900;

    // 0x140e0b5fe: xor r9, r8
    r9 = t77;

    // 0x140e0b601: imul r9, r8
    r9 = t78;

    // 0x140e0b605: mov rcx, r9
    rcx = v5199;

    // 0x140e0b608: shr rcx, 0x3c
    rcx = t79;

    // 0x140e0b60c: mov r11, r9
    r11 = v5199;

    // 0x140e0b60f: shr r11, 0x20
    r11 = t80;

    // 0x140e0b613: shr r11, cl
    r11 = t81;

    // 0x140e0b616: xor r11, r9
    r11 = t82;

    // 0x140e0b619: imul r11, r8
    r11 = t83;

    // 0x140e0b61d: xor r11, rdi
    r11 = t84;

    // 0x140e0b62a: xor rcx, r11
    rcx = t85;

    // 0x140e0b634: sete r11b
    r11 = t86;

    // 0x140e0b646: mov r9, r10
    r9 = v4900;

    // 0x140e0b649: xor r9, r8
    r9 = t87;

    // 0x140e0b64c: imul r9, r8
    r9 = t88;

    // 0x140e0b650: mov rcx, r9
    rcx = v5283;

    // 0x140e0b653: mov r10, r9
    r10 = v5283;

    // 0x140e0b656: shr rcx, 0x3c
    rcx = t89;

    // 0x140e0b65a: shr r9, 0x20
    r9 = t90;

    // 0x140e0b65e: shr r9, cl
    r9 = t91;

    // 0x140e0b661: xor r9, r10
    r9 = t92;

    // 0x140e0b664: imul r9, r8
    r9 = t93;

    // 0x140e0b668: xor r9, rdi
    r9 = t94;

    // 0x140e0b66b: add rdx, rax
    rdx = v5022;

    // 0x140e0b66e: sub r9, rdx
    r9 = v5323;

    // 0x140e0b67b: add r10, r9
    r10 = t95;

    // 0x140e0b67e: mov eax, esi
    rax = t96;

    // 0x140e0b680: and al, bl
    rax = t97;

    // 0x140e0b682: and al, r11b
    rax = t98;

    // 0x140e0b685: movzx eax, al
    rax = t99;

    // 0x140e0b69d: mov r14, qword ptr [rbp - 0x18]
    r14 = v2818;

    // 0x140e0b6a1: mov r8, r14
    r8 = v5401;

    // 0x140e0b6a4: xor r8, rax
    r8 = t100;

    // 0x140e0b6a7: imul r8, rax
    r8 = t101;

    // 0x140e0b6ab: mov rcx, r8
    rcx = v5412;

    // 0x140e0b6ae: shr rcx, 0x3c
    rcx = t102;

    // 0x140e0b6b2: mov rdi, r8
    rdi = v5412;

    // 0x140e0b6b5: shr rdi, 0x20
    rdi = t103;

    // 0x140e0b6b9: shr rdi, cl
    rdi = t104;

    // 0x140e0b6bc: add r10, rdx
    r10 = v5330;

    // 0x140e0b6bf: xor rdi, r8
    rdi = t105;

    // 0x140e0b6c2: imul rdi, rax
    rdi = t106;

    // 0x140e0b6d0: mov r8, r14
    r8 = v5401;

    // 0x140e0b6d3: mov rsi, r14
    rsi = v5401;

    // 0x140e0b6d6: xor r8, rdx
    r8 = t107;

    // 0x140e0b6d9: imul r8, rdx
    r8 = t108;

    // 0x140e0b6dd: mov rcx, r8
    rcx = v5473;

    // 0x140e0b6e0: shr rcx, 0x3c
    rcx = t109;

    // 0x140e0b6e4: mov rax, r8
    rax = v5473;

    // 0x140e0b6e7: shr rax, 0x20
    rax = t110;

    // 0x140e0b6eb: shr rax, cl
    rax = t111;

    // 0x140e0b6ee: xor rax, r8
    rax = t112;

    // 0x140e0b6f1: imul rax, rdx
    rax = t113;

    // 0x140e0b6f5: mov r14, r12
    r14 = v4387;

    // 0x140e0b6ff: mov r11, qword ptr [rbp - 0x68]
    r11 = v4176;

    // 0x140e0b710: sub r12, r10
    r12 = v5537;

    // 0x140e0b71e: xor rdi, rax
    rdi = t114;

    // 0x140e0b72d: xor rdx, rdi
    rdx = t115;

    // 0x140e0b730: setne cl
    rcx = t116;

    // 0x140e0b744: mov r8, rsi
    r8 = v5464;

    // 0x140e0b747: xor r8, rdi
    r8 = t117;

    // 0x140e0b74a: imul r8, rdi
    r8 = t118;

    // 0x140e0b74e: mov rcx, r8
    rcx = v5611;

    // 0x140e0b751: shr rcx, 0x3c
    rcx = t119;

    // 0x140e0b755: mov rbx, r8
    rbx = v5611;

    // 0x140e0b758: shr rbx, 0x20
    rbx = t120;

    // 0x140e0b75c: shr rbx, cl
    rbx = t121;

    // 0x140e0b75f: xor rbx, r8
    rbx = t122;

    // 0x140e0b762: imul rbx, rdi
    rbx = t123;

    // 0x140e0b766: xor rbx, rax
    rbx = t124;

    // 0x140e0b775: xor rdi, rbx
    rdi = t125;

    // 0x140e0b778: setne cl
    rcx = t126;

    // 0x140e0b78c: mov rbx, rsi
    rbx = v5464;

    // 0x140e0b78f: mov r13, rsi
    r13 = v5464;

    // 0x140e0b792: xor rbx, r8
    rbx = t127;

    // 0x140e0b795: imul rbx, r8
    rbx = t128;

    // 0x140e0b799: mov rcx, rbx
    rcx = v5700;

    // 0x140e0b79c: shr rcx, 0x3c
    rcx = t129;

    // 0x140e0b7a0: mov r15, rbx
    r15 = v5700;

    // 0x140e0b7a3: shr r15, 0x20
    r15 = t130;

    // 0x140e0b7a7: shr r15, cl
    r15 = t131;

    // 0x140e0b7aa: xor r15, rbx
    r15 = t132;

    // 0x140e0b7ad: imul r15, r8
    r15 = t133;

    // 0x140e0b7b1: xor r15, rax
    r15 = t134;

    // 0x140e0b7c0: xor rcx, r15
    rcx = t135;

    // 0x140e0b7c3: setne sil
    rsi = t136;

    // 0x140e0b7ce: or rdi, rdx
    rdi = t137;

    // 0x140e0b7d4: or rdi, rcx
    rdi = t138;

    // 0x140e0b7d7: sete r9b
    r9 = t139;

    // 0x140e0b7e5: mov rdi, r13
    rdi = v5691;

    // 0x140e0b7e8: xor rdi, rdx
    rdi = t140;

    // 0x140e0b7eb: imul rdi, rdx
    rdi = t141;

    // 0x140e0b7ef: mov rcx, rdi
    rcx = v5810;

    // 0x140e0b7f2: shr rcx, 0x3c
    rcx = t142;

    // 0x140e0b7f6: mov rsi, rdi
    rsi = v5810;

    // 0x140e0b7f9: shr rsi, 0x20
    rsi = t143;

    // 0x140e0b7fd: shr rsi, cl
    rsi = t144;

    // 0x140e0b800: xor rsi, rdi
    rsi = t145;

    // 0x140e0b803: imul rsi, rdx
    rsi = t146;

    // 0x140e0b807: xor rsi, rax
    rsi = t147;

    // 0x140e0b811: mov rax, rsi
    rax = v5850;

    // 0x140e0b814: sub rax, r10
    rax = v5868;

    // 0x140e0b817: sub rax, r12
    rax = v5870;

    // 0x140e0b824: mov r13, qword ptr [rbp - 0x78]
    r13 = v2926;

    // 0x140e0b828: mov r15, r13
    r15 = v5888;

    // 0x140e0b832: mov rcx, r15
    rcx = v5899;

    // 0x140e0b839: mov r8, r15
    r8 = v5899;

    // 0x140e0b84d: add rsi, rax
    rsi = t148;

    // 0x140e0b861: mov rdx, r13
    rdx = v5888;

    // 0x140e0b86b: mov rcx, rdx
    rcx = v5960;

    // 0x140e0b872: mov r15, rdx
    r15 = v5960;

    // 0x140e0b898: add rdi, r10
    rdi = v5441;

    // 0x140e0b8a5: sub r9, rdi
    r9 = v6041;

    // 0x140e0b8d1: mov rdx, r13
    rdx = v5888;

    // 0x140e0b8db: mov rcx, rdx
    rcx = v6100;

    // 0x140e0b8e2: mov rax, rdx
    rax = v6100;

    // 0x140e0b915: mov rdx, r13
    rdx = v5888;

    // 0x140e0b91f: mov rcx, rdx
    rcx = v6174;

    // 0x140e0b926: mov r15, rdx
    r15 = v6174;

    // 0x140e0b947: sete bl
    rbx = t149;

    // 0x140e0b957: mov rdx, r13
    rdx = v5888;

    // 0x140e0b961: mov rcx, rdx
    rcx = v6248;

    // 0x140e0b968: mov r15, rdx
    r15 = v6248;

    // 0x140e0b97c: mov r14, qword ptr [rbp - 0x30]
    r14 = v4435;

    // 0x140e0b980: mov r13, qword ptr [rbp - 0xc8]
    r13 = v4511;

    // 0x140e0b995: sub r15, r10
    r15 = v6305;

    // 0x140e0b998: sub r15, r12
    r15 = v6312;

    // 0x140e0b99b: sub r15, rsi
    r15 = v6320;

    // 0x140e0b99e: sub r15, r9
    r15 = v6328;

    // 0x140e0b9ae: add rdi, qword ptr [rbp - 0xa8]
    rdi = v2805;

    // 0x140e0b9b5: add rdi, r9
    rdi = v6354;

    // 0x140e0b9c5: mov rdx, rax
    rdx = v6372;

    // 0x140e0b9d7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4387;

    // 0x140e0b9e3: mov rax, qword ptr [rbp - 0x80]
    rax = v4073;

    // 0x140e0b9ee: add rdx, rsi
    rdx = v6380;

    // 0x140e0b9ff: mov r8, qword ptr [rbp - 0x18]
    r8 = v2818;

    // 0x140e0ba03: imul rdx, r8
    rdx = t150;

    // 0x140e0ba07: sub r8, rax
    r8 = v6458;

    // 0x140e0ba0a: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5039;

    // 0x140e0ba0e: or rsi, qword ptr [rbp - 0x28]
    rsi = v5547;

    // 0x140e0ba12: or rsi, qword ptr [rbp - 0x10]
    rsi = v5377;

    // 0x140e0ba16: or rsi, qword ptr [rbp - 0x20]
    rsi = v5004;

    // 0x140e0ba1a: mov rcx, r8
    rcx = v6464;

    // 0x140e0ba21: mov r14, rsi
    r14 = v6488;

    // 0x140e0ba28: add rax, rcx
    rax = v6497;

    // 0x140e0ba2b: sub rdx, rax
    rdx = v6460;

    // 0x140e0ba2e: mov r11, qword ptr [rbp - 0x48]
    r11 = v6000;

    // 0x140e0ba43: mov rbx, rdi
    rbx = v6405;

    // 0x140e0ba46: sub rsi, rax
    rsi = v6538;

    // 0x140e0ba49: sub rsi, rdx
    rsi = v6547;

    // 0x140e0ba59: add rax, rdx
    rax = v6532;

    // 0x140e0ba5c: add rdx, rcx
    rdx = v6497;

    // 0x140e0ba5f: sub r8, rdx
    r8 = v6464;

    // 0x140e0ba62: mov r13, qword ptr [rbp - 0x50]
    r13 = v6051;

    // 0x140e0ba6a: add rax, r9
    rax = v6599;

    // 0x140e0ba6d: sub r8, r9
    r8 = v6589;

    // 0x140e0ba74: add r8, rax
    r8 = v6603;

    // 0x140e0ba81: mov rdx, qword ptr [rbp - 0x120]
    rdx = v2831;

    // 0x140e0ba88: imul rdi, rdx
    rdi = t151;

    // 0x140e0ba8c: mov rcx, qword ptr [rbp - 0x108]
    rcx = v3037;

    // 0x140e0ba93: sub rdx, rcx
    rdx = t152;

    // 0x140e0ba96: mov rax, r14
    rax = v6501;

    // 0x140e0ba9d: add rcx, rax
    rcx = v6639;

    // 0x140e0baa0: sub rdi, rcx
    rdi = t153;

    // 0x140e0bab4: sub rsi, rcx
    rsi = t154;

    // 0x140e0bab7: sub rsi, rdi
    rsi = v6684;

    // 0x140e0bac4: add r9, rsi
    r9 = t155;

    // 0x140e0bac7: add rax, rdi
    rax = v6671;

    // 0x140e0baca: sub rdx, rax
    rdx = v6641;

    // 0x140e0bacd: add rdi, rcx
    rdi = v6655;

    // 0x140e0bad4: sub rdx, r9
    rdx = v6718;

    // 0x140e0bad7: add rdi, r9
    rdi = v6726;

    // 0x140e0bade: add rdi, rdx
    rdi = v6746;

    // 0x140e0baee: mov r14, rbx
    r14 = v6545;

    // 0x140e0baf1: mov rax, qword ptr [rbp - 0x78]
    rax = v2926;

    // 0x140e0bb05: mov r11, qword ptr [rbp - 0xb8]
    r11 = v5674;

    // 0x140e0bb0c: mov rax, r11
    rax = v6797;

    // 0x140e0bb0f: mov r10, qword ptr [rbp - 0xc0]
    r10 = v5587;

    // 0x140e0bb16: or rax, r10
    rax = t156;

    // 0x140e0bb19: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v5763;

    // 0x140e0bb20: mov r9, rbx
    r9 = v6810;

    // 0x140e0bb23: or r9, rax
    r9 = t157;

    // 0x140e0bb26: or r11b, r10b
    r11 = t158;

    // 0x140e0bb29: mov rax, qword ptr [rbp - 0xf8]
    rax = v4146;

    // 0x140e0bb30: or bl, al
    rbx = t159;

    // 0x140e0bb32: or bl, r11b
    rbx = t160;

    // 0x140e0bb35: or r9, rax
    r9 = t161;

    // 0x140e0bb42: and bl, al
    rbx = t162;

    // 0x140e0bb44: mov r15, r12
    r15 = v6398;

    // 0x140e0bb47: or r15, r13
    r15 = v6597;

    // 0x140e0bb4a: mov r14, r13
    r14 = v6597;

    // 0x140e0bb4d: movzx eax, bl
    rax = t163;

    // 0x140e0bb50: or rax, r15
    rax = v6887;

    // 0x140e0bb53: imul rax, rsi
    rax = t164;

    // 0x140e0bb64: add r10, rax
    r10 = t165;

    // 0x140e0bb67: or r9, r15
    r9 = v6844;

    // 0x140e0bb74: imul rax, r9
    rax = t166;

    // 0x140e0bb82: add rsi, rax
    rsi = t167;

    // 0x140e0bb85: imul rsi, qword ptr [rbp - 0x90]
    rsi = t168;

    // 0x140e0bb8d: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4073;

    // 0x140e0bb91: mov rax, rdx
    rax = v6945;

    // 0x140e0bbb9: or rdx, rax
    rdx = v6992;

    // 0x140e0bbbc: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3011;

    // 0x140e0bbc0: sub rcx, rdx
    rcx = v7006;

    // 0x140e0bbc3: mov rax, qword ptr [rbp - 0x18]
    rax = v6488;

    // 0x140e0bbc7: mov r13, qword ptr [rbp - 0x48]
    r13 = v6000;

    // 0x140e0bbcb: or rax, r13
    rax = v7018;

    // 0x140e0bbd2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v3493;

    // 0x140e0bbd9: sub r9, rdx
    r9 = v7031;

    // 0x140e0bbe0: sub r9, rax
    r9 = v7033;

    // 0x140e0bbe3: sub rcx, rax
    rcx = v7008;

    // 0x140e0bbea: add rbx, r9
    rbx = v7059;

    // 0x140e0bbed: mov rax, rcx
    rax = v7051;

    // 0x140e0bbf0: sub rax, r9
    rax = v7071;

    // 0x140e0bbf7: mov r14, r12
    r14 = v6398;

    // 0x140e0bbfa: add rax, rbx
    rax = v7063;

    // 0x140e0bc01: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5377;

    // 0x140e0bc05: or rcx, qword ptr [rbp - 0x70]
    rcx = v5039;

    // 0x140e0bc1b: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3024;

    // 0x140e0bc32: or rcx, qword ptr [rbp - 0x20]
    rcx = v5004;

    // 0x140e0bc3a: add rbx, rcx
    rbx = v7128;

    // 0x140e0bc3d: mov rax, qword ptr [rbp - 0x88]
    rax = v4320;

    // 0x140e0bc4a: mov r9, r13
    r9 = v7018;

    // 0x140e0bc4d: or r9, qword ptr [rbp - 0x28]
    r9 = v5547;

    // 0x140e0bc55: mov r12, qword ptr [rbp - 0x128]
    r12 = v3350;

    // 0x140e0bc5c: sub r12, rbx
    r12 = t169;

    // 0x140e0bc5f: sub r12, rax
    r12 = v7207;

    // 0x140e0bc6c: add r13, r12
    r13 = t170;

    // 0x140e0bc6f: sub rdx, rax
    rdx = v7147;

    // 0x140e0bc72: sub rdx, rcx
    rdx = v7233;

    // 0x140e0bc75: add rax, rbx
    rax = v7166;

    // 0x140e0bc7d: sub rdx, r13
    rdx = v7241;

    // 0x140e0bc80: add rax, r13
    rax = v7249;

    // 0x140e0bc94: add rcx, rdx
    rcx = v7279;

    // 0x140e0bc97: mov rax, qword ptr [rbp - 0xd8]
    rax = v5248;

    // 0x140e0bc9e: or rax, qword ptr [rbp - 0xf0]
    rax = t171;

    // 0x140e0bca5: mov r13, qword ptr [rbp - 0x100]
    r13 = v3050;

    // 0x140e0bcac: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3091;

    // 0x140e0bcb3: sub r13, rdx
    r13 = t172;

    // 0x140e0bcb6: mov r12b, byte ptr [rbp - 8]
    r12 = t173;

    // 0x140e0bcbd: or rax, qword ptr [rbp - 0xe8]
    rax = t174;

    // 0x140e0bcc4: mov rbx, qword ptr [rbp - 0x140]
    rbx = v2844;

    // 0x140e0bccb: mov rax, qword ptr [rbp - 0x30]
    rax = v6437;

    // 0x140e0bce2: mov rax, qword ptr [rbp - 0x58]
    rax = v7087;

    // 0x140e0bcf4: setne al
    rax = t175;

    // 0x140e0bcf7: or r9, r15
    r9 = v6876;

    // 0x140e0bcfa: or al, r12b
    rax = t176;

    // 0x140e0bcfd: and al, r11b
    rax = t177;

    // 0x140e0bd00: movzx eax, al
    rax = t178;

    // 0x140e0bd03: or r9, rax
    r9 = v7444;

    // 0x140e0bd06: imul r9, r13
    r9 = t179;

    // 0x140e0bd0a: add r9, rdx
    r9 = t180;

    // 0x140e0bd0d: mov rdi, qword ptr [rbp - 0x148]
    rdi = v3065;

    // 0x140e0bd14: mov r10, qword ptr [rbp - 0x110]
    r10 = v3938;

    // 0x140e0bd1b: sub rdi, r10
    rdi = v7465;

    // 0x140e0bd1e: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3052;

    // 0x140e0bd25: mov r8, qword ptr [rbp - 0x118]
    r8 = v3963;

    // 0x140e0bd2c: sbb rsi, r8
    rsi = v7477;

    // 0x140e0bd36: mov al, byte ptr [rbp - 5]
    rax = t181;

    // 0x140e0bd39: and al, byte ptr [rbp - 4]
    rax = t182;

    // 0x140e0bd3c: and al, byte ptr [rbp - 6]
    rax = t183;

    // 0x140e0bd3f: movzx eax, al
    rax = t184;

    // 0x140e0bd42: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4376;

    // 0x140e0bd4e: mov r9, qword ptr [rbp - 0x38]
    r9 = v3296;

    // 0x140e0bd7c: mov r9, qword ptr [rbp - 0x48]
    r9 = v6000;

    // 0x140e0bd88: mov rax, rcx
    rax = v7622;

    // 0x140e0bd92: add rsi, rdx
    rsi = v7632;

    // 0x140e0bd95: add rax, r10
    rax = v7467;

    // 0x140e0bdb3: mov rax, qword ptr [rbp - 0x158]
    rax = v3078;

    // 0x140e0bdba: imul rcx, rax
    rcx = t185;

    // 0x140e0bdbe: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4320;

    // 0x140e0bdc5: sub rax, rsi
    rax = v7688;

    // 0x140e0bdc8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6488;

    // 0x140e0bdd0: add rsi, rdx
    rsi = v7706;

    // 0x140e0bdd3: mov r8, rdx
    r8 = v7706;

    // 0x140e0bdd6: sub rcx, rsi
    rcx = v7690;

    // 0x140e0bdd9: mov rdi, r9
    rdi = v7606;

    // 0x140e0bde0: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3493;

    // 0x140e0bde7: sub rdx, rsi
    rdx = v7734;

    // 0x140e0bdea: add rsi, rcx
    rsi = v7730;

    // 0x140e0bded: sub rdx, rcx
    rdx = v7736;

    // 0x140e0bdf0: add rcx, r8
    rcx = v7718;

    // 0x140e0bdf3: sub rax, rcx
    rax = v7696;

    // 0x140e0bdf6: mov r9, qword ptr [rbp - 0x50]
    r9 = v6051;

    // 0x140e0bdfe: add rsi, rdx
    rsi = v7778;

    // 0x140e0be01: sub rax, rdx
    rax = v7768;

    // 0x140e0be08: add rax, rsi
    rax = v7782;

    // 0x140e0be1c: add rax, qword ptr [rbp - 0xd0]
    rax = t186;

    // 0x140e0be38: mov r8, rdi
    r8 = v7728;

    // 0x140e0be3b: add rcx, rax
    rcx = v7833;

    // 0x140e0be4f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5004;

    // 0x140e0be6f: add rcx, rdx
    rcx = v7880;

    // 0x140e0be77: sub rdx, rcx
    rdx = v7876;

    // 0x140e0be84: add rsi, rdx
    rsi = v7902;

    // 0x140e0be8c: sub rdx, rsi
    rdx = v7894;

    // 0x140e0be99: add rdi, rdx
    rdi = v7924;

    // 0x140e0bea0: sub rdx, rdi
    rdx = v7916;

    // 0x140e0bead: add r8, rdx
    r8 = v7946;

    // 0x140e0beb4: sub rdx, r8
    rdx = v7938;

    // 0x140e0bec1: add r9, rdx
    r9 = v7968;

    // 0x140e0bec8: add rax, qword ptr [rbp - 0x98]
    rax = v2998;

    // 0x140e0becf: add rax, rcx
    rax = v7982;

    // 0x140e0bed2: add rax, rsi
    rax = v7990;

    // 0x140e0bed5: add rax, rdi
    rax = v7998;

    // 0x140e0bed8: add rax, r8
    rax = v8006;

    // 0x140e0bedb: add rax, r9
    rax = v8014;

    // 0x140e0beef: mov r12, rbx
    r12 = v7336;

    // 0x140e0bef9: pop rbp
    rbp = v2057;

    // 0x1403e8156: mov rsp, r12
    rsp = v8048;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6623;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6758;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6910;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6941;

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
    r9 = v7395;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7291;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7457;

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
    rdx = v7802;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8082;

    // 0x14014ff7b: mov rax, rcx
    rax = v8076;

    // 0x14014ff88: mov r10, rsi
    r10 = v8210;

    // 0x14014ff8b: imul r10, r8
    r10 = t187;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8218;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t188;

    // 0x14014ff96: mov rcx, r10
    rcx = v8218;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t189;

    // 0x14014ff9d: shr rbx, cl
    rbx = t190;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8132;

    // 0x14014ffa3: xor rbx, r10
    rbx = t191;

    // 0x14014ffa6: imul rbx, r8
    rbx = t192;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t193;

    // 0x14014ffb1: or rax, r9
    rax = v8106;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t194;

    // 0x14014ffc9: neg rcx
    rcx = t195;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t196;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t197;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t198;

    // 0x14014fff8: imul rdx, rbx
    rdx = t199;

    // 0x140150003: sub r9, rdx
    r9 = t200;

    // 0x140150006: mov rdx, rax
    rdx = v8274;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t201;
    *(uint8_t*)0x7fff001fee4e = t202;
    *(uint8_t*)0x7fff001fee4d = t203;
    *(uint8_t*)0x7fff001fee4c = t204;
    *(uint8_t*)0x7fff001fee4b = t205;
    *(uint8_t*)0x7fff001fee4a = t206;
    *(uint8_t*)0x7fff001fee49 = t207;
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
    *(uint8_t*)0x7fff001fee77 = t208;
    *(uint8_t*)0x7fff001fee76 = t209;
    *(uint8_t*)0x7fff001fee75 = t210;
    *(uint8_t*)0x7fff001fee74 = t211;
    *(uint8_t*)0x7fff001fee73 = t212;
    *(uint8_t*)0x7fff001fee72 = t213;
    *(uint8_t*)0x7fff001fee71 = t214;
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
    *(uint8_t*)0x7fff001fee97 = t215;
    *(uint8_t*)0x7fff001fee96 = t216;
    *(uint8_t*)0x7fff001fee95 = t217;
    *(uint8_t*)0x7fff001fee94 = t218;
    *(uint8_t*)0x7fff001fee93 = t219;
    *(uint8_t*)0x7fff001fee92 = t220;
    *(uint8_t*)0x7fff001fee91 = t221;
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
    *(uint8_t*)0x7fff001feecf = t222;
    *(uint8_t*)0x7fff001feece = t223;
    *(uint8_t*)0x7fff001feecd = t224;
    *(uint8_t*)0x7fff001feecc = t225;
    *(uint8_t*)0x7fff001feecb = t226;
    *(uint8_t*)0x7fff001feeca = t227;
    *(uint8_t*)0x7fff001feec9 = t228;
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
    *(uint8_t*)0x7fff001fee27 = t229;
    *(uint8_t*)0x7fff001fee26 = t230;
    *(uint8_t*)0x7fff001fee25 = t231;
    *(uint8_t*)0x7fff001fee24 = t232;
    *(uint8_t*)0x7fff001fee23 = t233;
    *(uint8_t*)0x7fff001fee22 = t234;
    *(uint8_t*)0x7fff001fee21 = t235;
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
    *(uint8_t*)0x7fff001fef2f = t236;
    *(uint8_t*)0x7fff001fef2e = t237;
    *(uint8_t*)0x7fff001fef2d = t238;
    *(uint8_t*)0x7fff001fef2c = t239;
    *(uint8_t*)0x7fff001fef2b = t240;
    *(uint8_t*)0x7fff001fef2a = t241;
    *(uint8_t*)0x7fff001fef29 = t242;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t243;
    *(uint8_t*)0x7fff001fef3e = t244;
    *(uint8_t*)0x7fff001fef3d = t245;
    *(uint8_t*)0x7fff001fef3c = t246;
    *(uint8_t*)0x7fff001fef3b = t247;
    *(uint8_t*)0x7fff001fef3a = t248;
    *(uint8_t*)0x7fff001fef39 = t249;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t250;
    *(uint8_t*)0x7fff001fef46 = t251;
    *(uint8_t*)0x7fff001fef45 = t252;
    *(uint8_t*)0x7fff001fef44 = t253;
    *(uint8_t*)0x7fff001fef43 = t254;
    *(uint8_t*)0x7fff001fef42 = t255;
    *(uint8_t*)0x7fff001fef41 = t256;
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
    *(uint8_t*)0x7fff001fef67 = t257;
    *(uint8_t*)0x7fff001fef66 = t258;
    *(uint8_t*)0x7fff001fef65 = t259;
    *(uint8_t*)0x7fff001fef64 = t260;
    *(uint8_t*)0x7fff001fef63 = t261;
    *(uint8_t*)0x7fff001fef62 = t262;
    *(uint8_t*)0x7fff001fef61 = t263;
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
    *(uint8_t*)0x7fff001fef97 = t264;
    *(uint8_t*)0x7fff001fef96 = t265;
    *(uint8_t*)0x7fff001fef95 = t266;
    *(uint8_t*)0x7fff001fef94 = t267;
    *(uint8_t*)0x7fff001fef93 = t268;
    *(uint8_t*)0x7fff001fef92 = t269;
    *(uint8_t*)0x7fff001fef91 = t270;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t271;
    *(uint8_t*)0x7fff001fef9e = t272;
    *(uint8_t*)0x7fff001fef9d = t273;
    *(uint8_t*)0x7fff001fef9c = t274;
    *(uint8_t*)0x7fff001fef9b = t275;
    *(uint8_t*)0x7fff001fef9a = t276;
    *(uint8_t*)0x7fff001fef99 = t277;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t278;
    *(uint8_t*)0x7fff001fefb6 = t279;
    *(uint8_t*)0x7fff001fefb5 = t280;
    *(uint8_t*)0x7fff001fefb4 = t281;
    *(uint8_t*)0x7fff001fefb3 = t282;
    *(uint8_t*)0x7fff001fefb2 = t283;
    *(uint8_t*)0x7fff001fefb1 = t284;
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

    // 0x14041a3db: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019281f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019282d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140192842: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x140e0adee: push rbp
    *(uint8_t*)0x7fff001fee37 = t257;
    *(uint8_t*)0x7fff001fee36 = t258;
    *(uint8_t*)0x7fff001fee35 = t259;
    *(uint8_t*)0x7fff001fee34 = t260;
    *(uint8_t*)0x7fff001fee33 = t261;
    *(uint8_t*)0x7fff001fee32 = t262;
    *(uint8_t*)0x7fff001fee31 = t263;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140e0adfd: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0xad;
    *(uint8_t*)0x7fff001fed8e = 0x21;
    *(uint8_t*)0x7fff001fed8d = 0x9a;
    *(uint8_t*)0x7fff001fed8c = 0xac;
    *(uint8_t*)0x7fff001fed8b = 0xf5;
    *(uint8_t*)0x7fff001fed8a = 0xb9;
    *(uint8_t*)0x7fff001fed89 = 0xe3;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x140e0ae09: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t285;
    *(uint8_t*)0x7fff001fee1e = t286;
    *(uint8_t*)0x7fff001fee1d = t287;
    *(uint8_t*)0x7fff001fee1c = t288;
    *(uint8_t*)0x7fff001fee1b = t289;
    *(uint8_t*)0x7fff001fee1a = t290;
    *(uint8_t*)0x7fff001fee19 = t291;
    *(uint64_t*)0x7fff001fee18 = v2818;

    // 0x140e0ae12: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t292;
    *(uint8_t*)0x7fff001fed16 = t293;
    *(uint8_t*)0x7fff001fed15 = t294;
    *(uint8_t*)0x7fff001fed14 = t295;
    *(uint8_t*)0x7fff001fed13 = t296;
    *(uint8_t*)0x7fff001fed12 = t297;
    *(uint8_t*)0x7fff001fed11 = t298;
    *(uint64_t*)0x7fff001fed10 = v2831;

    // 0x140e0ae3b: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc58ac8f07993ce9b;

    // 0x140e0ae4f: cmp r14, rax
    *(bytes<0>*)<sym> = 0xc58ac8f07993ce9c;

    // 0x140e0ae84: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x60;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x4;
    *(uint64_t*)0x7fff001fedb8 = v2926;

    // 0x140e0ae92: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x7f;
    *(uint8_t*)0x7fff001fecf4 = 0xff;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x1f;
    *(uint8_t*)0x7fff001fecf1 = 0xee;
    *(uint64_t*)0x7fff001fecf0 = v2844;

    // 0x140e0ae9d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t299;
    *(uint8_t*)0x7fff001feda6 = t300;
    *(uint8_t*)0x7fff001feda5 = t301;
    *(uint8_t*)0x7fff001feda4 = t302;
    *(uint8_t*)0x7fff001feda3 = t303;
    *(uint8_t*)0x7fff001feda2 = t304;
    *(uint8_t*)0x7fff001feda1 = t305;
    *(uint64_t*)0x7fff001feda0 = v2970;

    // 0x140e0aeb2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2985;

    // 0x140e0aebd: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x40;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x3d;
    *(uint64_t*)0x7fff001fed98 = v2998;

    // 0x140e0aecb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t306;
    *(uint8_t*)0x7fff001fedde = t307;
    *(uint8_t*)0x7fff001feddd = t308;
    *(uint8_t*)0x7fff001feddc = t309;
    *(uint8_t*)0x7fff001feddb = t310;
    *(uint8_t*)0x7fff001fedda = t311;
    *(uint8_t*)0x7fff001fedd9 = t312;
    *(uint64_t*)0x7fff001fedd8 = v3011;

    // 0x140e0aed6: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3024;

    // 0x140e0aee4: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t313;
    *(uint8_t*)0x7fff001fed2e = t314;
    *(uint8_t*)0x7fff001fed2d = t315;
    *(uint8_t*)0x7fff001fed2c = t316;
    *(uint8_t*)0x7fff001fed2b = t317;
    *(uint8_t*)0x7fff001fed2a = t318;
    *(uint8_t*)0x7fff001fed29 = t319;
    *(uint64_t*)0x7fff001fed28 = v3037;

    // 0x140e0aef9: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3052;

    // 0x140e0af07: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3065;

    // 0x140e0af15: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t320;
    *(uint8_t*)0x7fff001fecde = t321;
    *(uint8_t*)0x7fff001fecdd = t322;
    *(uint8_t*)0x7fff001fecdc = t323;
    *(uint8_t*)0x7fff001fecdb = t324;
    *(uint8_t*)0x7fff001fecda = t325;
    *(uint8_t*)0x7fff001fecd9 = t326;
    *(uint64_t*)0x7fff001fecd8 = v3078;

    // 0x140e0af23: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xbf;
    *(uint8_t*)0x7fff001fecfe = 0xad;
    *(uint8_t*)0x7fff001fecfd = 0xa3;
    *(uint8_t*)0x7fff001fecfc = 0x44;
    *(uint8_t*)0x7fff001fecfb = 0xb6;
    *(uint8_t*)0x7fff001fecfa = 0x8f;
    *(uint8_t*)0x7fff001fecf9 = 0x22;
    *(uint64_t*)0x7fff001fecf8 = v3091;

    // 0x140e0af31: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3104;

    // 0x140e0af3f: mov dword ptr [r9 + r8], edx
    *(uint8_t*)0x27 = 0x0;
    *(uint8_t*)0x26 = 0x0;
    *(uint8_t*)0x25 = 0x0;
    *(uint8_t*)0x24 = 0x0;
    *(uint32_t*)0x24 = 0x0;

    // 0x140e0af64: cmp r9, r8
    *(bytes<0>*)<sym> = t327;

    // 0x140e0af67: mov r11d, r10d
    *(bytes<0>*)<sym> = t328;

    // 0x140e0af6a: adc r11d, 0
    *(bytes<0>*)<sym> = t329;

    // 0x140e0afbe: movups xmmword ptr [r11 + r9], xmm0
    *(uint8_t*)0x37 = 0x0;
    *(uint8_t*)0x36 = 0x0;
    *(uint8_t*)0x35 = 0x0;
    *(uint8_t*)0x34 = 0x0;
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint8_t*)0x2f = 0x0;
    *(uint8_t*)0x2e = 0x0;
    *(uint8_t*)0x2d = 0x0;
    *(uint8_t*)0x2c = 0x0;
    *(uint8_t*)0x2b = 0x0;
    *(uint8_t*)0x2a = 0x0;
    *(uint8_t*)0x29 = 0x0;
    *(uint128_t*)0x28 = 0x0;

    // 0x140e0afcf: cmp r14, r9
    *(bytes<0>*)<sym> = 0x986a4c061cab282a;

    // 0x140e0b010: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t330;
    *(uint8_t*)0x7fff001fed0e = t331;
    *(uint8_t*)0x7fff001fed0d = t332;
    *(uint8_t*)0x7fff001fed0c = t333;
    *(uint8_t*)0x7fff001fed0b = t334;
    *(uint8_t*)0x7fff001fed0a = t335;
    *(uint8_t*)0x7fff001fed09 = t336;
    *(uint64_t*)0x7fff001fed08 = v3350;

    // 0x140e0b017: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t337;
    *(uint8_t*)0x7fff001fed36 = t338;
    *(uint8_t*)0x7fff001fed35 = t339;
    *(uint8_t*)0x7fff001fed34 = t340;
    *(uint8_t*)0x7fff001fed33 = t341;
    *(uint8_t*)0x7fff001fed32 = t342;
    *(uint8_t*)0x7fff001fed31 = t343;
    *(uint64_t*)0x7fff001fed30 = v3050;

    // 0x140e0b02b: mov qword ptr [r9 + rax], r11
    *(uint8_t*)0x7fff001fecc7 = t344;
    *(uint8_t*)0x7fff001fecc6 = t345;
    *(uint8_t*)0x7fff001fecc5 = t346;
    *(uint8_t*)0x7fff001fecc4 = t347;
    *(uint8_t*)0x7fff001fecc3 = t348;
    *(uint8_t*)0x7fff001fecc2 = t349;
    *(uint8_t*)0x7fff001fecc1 = t350;
    *(uint64_t*)0x7fff001fecc0 = v3382;

    // 0x140e0b082: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v3296;

    // 0x140e0b0bf: mov dword ptr [r11 + r9], ebx
    *(uint8_t*)0x4b = 0x0;
    *(uint8_t*)0x4a = 0x0;
    *(uint8_t*)0x49 = 0x0;
    *(uint8_t*)0x48 = 0x1;
    *(uint32_t*)0x48 = 0x1;

    // 0x140e0b0c3: mov qword ptr [rbp - 0x28], rdi
    *(uint8_t*)0x7fff001fee0f = t351;
    *(uint8_t*)0x7fff001fee0e = t352;
    *(uint8_t*)0x7fff001fee0d = t353;
    *(uint8_t*)0x7fff001fee0c = t354;
    *(uint8_t*)0x7fff001fee0b = t355;
    *(uint8_t*)0x7fff001fee0a = t356;
    *(uint8_t*)0x7fff001fee09 = t357;
    *(uint64_t*)0x7fff001fee08 = v3128;

    // 0x140e0b0d8: cmp r9, r8
    *(bytes<0>*)<sym> = t358;

    // 0x140e0b0db: mov r8d, r10d
    *(bytes<0>*)<sym> = t328;

    // 0x140e0b0de: adc r8d, 0
    *(bytes<0>*)<sym> = t359;

    // 0x140e0b11b: cmp r11, r9
    *(bytes<0>*)<sym> = v3682;

    // 0x140e0b15e: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t360;
    *(uint8_t*)0x7fff001fed96 = t361;
    *(uint8_t*)0x7fff001fed95 = t362;
    *(uint8_t*)0x7fff001fed94 = t363;
    *(uint8_t*)0x7fff001fed93 = t364;
    *(uint8_t*)0x7fff001fed92 = t365;
    *(uint8_t*)0x7fff001fed91 = t366;
    *(uint64_t*)0x7fff001fed90 = v3493;

    // 0x140e0b178: cmp r15, r11
    *(bytes<0>*)<sym> = t367;

    // 0x140e0b17b: adc r10d, 0
    *(bytes<0>*)<sym> = t368;

    // 0x140e0b189: mov word ptr [r11 + r9], bx
    *(uint8_t*)0x4f = 0x0;
    *(uint8_t*)0x4e = 0x0;
    *(uint16_t*)0x4e = 0x0;

    // 0x140e0b1e8: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3938;

    // 0x140e0b1f6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3963;

    // 0x140e0b215: movdqu xmmword ptr [rax + r9], xmm1
    *(uint8_t*)0x67 = 0x0;
    *(uint8_t*)0x66 = 0x0;
    *(uint8_t*)0x65 = 0x0;
    *(uint8_t*)0x64 = 0x0;
    *(uint8_t*)0x63 = 0x0;
    *(uint8_t*)0x62 = 0x0;
    *(uint8_t*)0x61 = 0x0;
    *(uint8_t*)0x60 = 0x0;
    *(uint8_t*)0x5f = 0x0;
    *(uint8_t*)0x5e = 0x0;
    *(uint8_t*)0x5d = 0x0;
    *(uint8_t*)0x5c = 0x0;
    *(uint8_t*)0x5b = 0x0;
    *(uint8_t*)0x5a = 0x0;
    *(uint8_t*)0x59 = 0x0;
    *(uint128_t*)0x58 = 0x0;

    // 0x140e0b263: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4073;

    // 0x140e0b29d: cmp r14, r11
    *(bytes<0>*)<sym> = 0xb7c861913ea4c147;

    // 0x140e0b2a3: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4146;

    // 0x140e0b2b6: cmp r14, r11
    *(bytes<0>*)<sym> = 0xb7c861913ea4c148;

    // 0x140e0b2bc: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4176;

    // 0x140e0b322: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v4320;

    // 0x140e0b387: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4435;

    // 0x140e0b3c2: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x14;
    *(uint8_t*)0x7fff001fed69 = 0xff;
    *(uint64_t*)0x7fff001fed68 = v4511;

    // 0x140e0b46a: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x17d8c83d55be5932;

    // 0x140e0b470: mov byte ptr [rbp - 7], bl
    *(uint8_t*)0x7fff001fee29 = 0x0;

    // 0x140e0b4ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x1f05b63616ea1778;

    // 0x140e0b4b5: mov dword ptr [rbp - 0x60], esi
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x140e0b4f4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5b0a1441358e1ed9;

    // 0x140e0b4fb: mov dword ptr [rbp - 0x5c], esi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x140e0b55f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5004;

    // 0x140e0b56a: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4376;

    // 0x140e0b574: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5039;

    // 0x140e0b599: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t369;
    *(uint8_t*)0x7fff001fed46 = t370;
    *(uint8_t*)0x7fff001fed45 = t371;
    *(uint8_t*)0x7fff001fed44 = t372;
    *(uint8_t*)0x7fff001fed43 = t373;
    *(uint8_t*)0x7fff001fed42 = t374;
    *(uint8_t*)0x7fff001fed41 = t375;
    *(uint64_t*)0x7fff001fed40 = v5080;

    // 0x140e0b5a3: mov byte ptr [rbp - 5], bl
    *(uint8_t*)0x7fff001fee2b = t376;
    *(uint8_t*)0x7fff001fee2b = t376;

    // 0x140e0b5e2: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t377;
    *(uint8_t*)0x7fff001fed4e = t378;
    *(uint8_t*)0x7fff001fed4d = t379;
    *(uint8_t*)0x7fff001fed4c = t380;
    *(uint8_t*)0x7fff001fed4b = t381;
    *(uint8_t*)0x7fff001fed4a = t382;
    *(uint8_t*)0x7fff001fed49 = t383;
    *(uint64_t*)0x7fff001fed48 = v5164;

    // 0x140e0b5ed: mov byte ptr [rbp - 6], sil
    *(uint8_t*)0x7fff001fee2a = t384;
    *(uint8_t*)0x7fff001fee2a = t384;

    // 0x140e0b62d: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t385;
    *(uint8_t*)0x7fff001fed5e = t386;
    *(uint8_t*)0x7fff001fed5d = t387;
    *(uint8_t*)0x7fff001fed5c = t388;
    *(uint8_t*)0x7fff001fed5b = t389;
    *(uint8_t*)0x7fff001fed5a = t390;
    *(uint8_t*)0x7fff001fed59 = t391;
    *(uint64_t*)0x7fff001fed58 = v5248;

    // 0x140e0b638: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = t392;
    *(uint8_t*)0x7fff001fee2c = t392;

    // 0x140e0b67e: mov eax, esi
    *(bytes<0>*)<sym> = t393;

    // 0x140e0b685: movzx eax, al
    *(bytes<0>*)<sym> = t394;
    *(bytes<0>*)<sym> = t395;

    // 0x140e0b68b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5377;

    // 0x140e0b6f8: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x4d;
    *(uint8_t*)0x7fff001fedf6 = 0x77;
    *(uint8_t*)0x7fff001fedf5 = 0x54;
    *(uint8_t*)0x7fff001fedf4 = 0x7e;
    *(uint8_t*)0x7fff001fedf3 = 0x3f;
    *(uint8_t*)0x7fff001fedf2 = 0x7e;
    *(uint8_t*)0x7fff001fedf1 = 0xb3;
    *(uint64_t*)0x7fff001fedf0 = v4387;

    // 0x140e0b716: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5547;

    // 0x140e0b733: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5587;

    // 0x140e0b77b: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5674;

    // 0x140e0b7c7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5763;

    // 0x140e0b80a: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t396;
    *(uint8_t*)0x7fff001fed66 = t397;
    *(uint8_t*)0x7fff001fed65 = t398;
    *(uint8_t*)0x7fff001fed64 = t399;
    *(uint8_t*)0x7fff001fed63 = t400;
    *(uint8_t*)0x7fff001fed62 = t401;
    *(uint8_t*)0x7fff001fed61 = t402;
    *(uint64_t*)0x7fff001fed60 = v5850;

    // 0x140e0b886: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6000;

    // 0x140e0b8ab: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6051;

    // 0x140e0b8c0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x4234633956d5794c;

    // 0x140e0b8c3: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140e0b900: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1c19df3c555df47a;

    // 0x140e0b907: mov byte ptr [rbp - 3], r11b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x140e0b944: cmp r15, rax
    *(bytes<0>*)<sym> = 0x40a462669cc6f5fe;

    // 0x140e0b94a: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140e0b987: mov qword ptr [rcx + r14], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6281;

    // 0x140e0b9f1: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xfc;
    *(uint8_t*)0x7fff001fee06 = 0x67;
    *(uint8_t*)0x7fff001fee05 = 0x4f;
    *(uint8_t*)0x7fff001fee04 = 0x23;
    *(uint8_t*)0x7fff001fee03 = 0x3d;
    *(uint8_t*)0x7fff001fee02 = 0xdc;
    *(uint8_t*)0x7fff001fee01 = 0x29;
    *(uint64_t*)0x7fff001fee00 = v6437;

    // 0x140e0ba24: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6488;

    // 0x140e0bb4d: movzx eax, bl
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x140e0bbfd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7087;

    // 0x140e0bc09: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7108;

    // 0x140e0bccf: mov qword ptr [rbx], rax
    *(uint8_t*)0x7fff001fee47 = 0xfc;
    *(uint8_t*)0x7fff001fee46 = 0x67;
    *(uint8_t*)0x7fff001fee45 = 0x4f;
    *(uint8_t*)0x7fff001fee44 = 0x23;
    *(uint8_t*)0x7fff001fee43 = 0x3d;
    *(uint8_t*)0x7fff001fee42 = 0xdc;
    *(uint8_t*)0x7fff001fee41 = 0x29;
    *(uint64_t*)0x7fff001fee40 = v7338;

    // 0x140e0bcd2: mov qword ptr [rbx + 8], r8
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6623;

    // 0x140e0bcd6: mov qword ptr [rbx + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t405;
    *(uint8_t*)0x7fff001fee76 = t406;
    *(uint8_t*)0x7fff001fee75 = t407;
    *(uint8_t*)0x7fff001fee74 = t408;
    *(uint8_t*)0x7fff001fee73 = t409;
    *(uint8_t*)0x7fff001fee72 = t410;
    *(uint8_t*)0x7fff001fee71 = t411;
    *(uint64_t*)0x7fff001fee70 = v6758;

    // 0x140e0bcda: mov qword ptr [rbx + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t412;
    *(uint8_t*)0x7fff001fee8e = t413;
    *(uint8_t*)0x7fff001fee8d = t414;
    *(uint8_t*)0x7fff001fee8c = t415;
    *(uint8_t*)0x7fff001fee8b = t416;
    *(uint8_t*)0x7fff001fee8a = t417;
    *(uint8_t*)0x7fff001fee89 = t418;
    *(uint64_t*)0x7fff001fee88 = v6910;

    // 0x140e0bcde: mov qword ptr [rbx + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t419;
    *(uint8_t*)0x7fff001fee96 = t420;
    *(uint8_t*)0x7fff001fee95 = t421;
    *(uint8_t*)0x7fff001fee94 = t422;
    *(uint8_t*)0x7fff001fee93 = t423;
    *(uint8_t*)0x7fff001fee92 = t424;
    *(uint8_t*)0x7fff001fee91 = t425;
    *(uint64_t*)0x7fff001fee90 = v6941;

    // 0x140e0bce6: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7395;

    // 0x140e0bced: mov qword ptr [rbx + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7291;

    // 0x140e0bd00: movzx eax, al
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x140e0bd2f: mov qword ptr [rbx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
    *(uint64_t*)0x7fff001fef60 = v7457;

    // 0x140e0bd3f: movzx eax, al
    *(bytes<0>*)<sym> = t435;
    *(bytes<0>*)<sym> = t436;

    // 0x140e0bd9b: mov qword ptr [rbx + 0x168], rsi
    *(uint64_t*)0x7fff001fefa8 = v7656;

    // 0x140e0bda2: mov qword ptr [rbx + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v7648;

    // 0x140e0be0b: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7802;

    // 0x140e0be3e: mov qword ptr [rbx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7847;

    // 0x1403e8159: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x81;
    *(uint64_t*)0x7fff001fee38 = 0x1403e815e;

    // 0x1403e8166: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x81;
    *(uint64_t*)0x7fff001feff8 = 0x1403e816a;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t437;
    *(uint8_t*)0x7fff001feff6 = t438;
    *(uint8_t*)0x7fff001feff5 = t439;
    *(uint8_t*)0x7fff001feff4 = t440;
    *(uint8_t*)0x7fff001feff3 = t441;
    *(uint8_t*)0x7fff001feff2 = t442;
    *(uint8_t*)0x7fff001feff1 = t443;
    *(uint64_t*)0x7fff001feff0 = v8088;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t444;
    *(uint8_t*)0x7fff001fefee = t445;
    *(uint8_t*)0x7fff001fefed = t446;
    *(uint8_t*)0x7fff001fefec = t447;
    *(uint8_t*)0x7fff001fefeb = t448;
    *(uint8_t*)0x7fff001fefea = t449;
    *(uint8_t*)0x7fff001fefe9 = t450;
    *(uint64_t*)0x7fff001fefe8 = v8096;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t451;
    *(uint8_t*)0x7fff001fefe6 = t452;
    *(uint8_t*)0x7fff001fefe5 = t453;
    *(uint8_t*)0x7fff001fefe4 = t454;
    *(uint8_t*)0x7fff001fefe3 = t455;
    *(uint8_t*)0x7fff001fefe2 = t456;
    *(uint8_t*)0x7fff001fefe1 = t457;
    *(uint64_t*)0x7fff001fefe0 = v8128;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t458;
    *(uint8_t*)0x7fff001fefde = t459;
    *(uint8_t*)0x7fff001fefdd = t460;
    *(uint8_t*)0x7fff001fefdc = t461;
    *(uint8_t*)0x7fff001fefdb = t462;
    *(uint8_t*)0x7fff001fefda = t463;
    *(uint8_t*)0x7fff001fefd9 = t464;
    *(uint64_t*)0x7fff001fefd8 = v8126;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25c72: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
