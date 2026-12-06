# Devirtualized pseudocode — chain driver_1403d641f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d641f` |
| seed | `0x1ee192387dc85d14` |
| insns_emulated | `3485` |
| expected_insns | `1022` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2588a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1014 |
| raw mem_writes | 5888 |
| stmts after lifting | 2258 |
| constant-only writes before fold | 1239 |
| constant-only writes after fold  | 1239 |
| byte-stores coalesced | 114 |
| stmts killed by DCE | 651 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.79 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2588c
```

## CSE common sub-expressions

```
    t1 = (v2966 ^ v2962)
    t2 = (v2968 * v2962)
    t3 = (v2979 >> 0x3c)
    t4 = (v2988 >> 0x20)
    t5 = (v2990 >> (zext<64>(extract<7:0>(v2981)) & 0x3f))
    t6 = (v2997 ^ v2975)
    t7 = (v3004 * v2962)
    t8 = (v3017 ^ v3015)
    t9 = (v3019 * v3015)
   t10 = (v3030 >> 0x3c)
   t11 = (v3039 >> 0x20)
   t12 = (v3041 >> (zext<64>(extract<7:0>(v3032)) & 0x3f))
   t13 = (v3048 ^ v3026)
   t14 = (v3055 * v3015)
   t15 = (v3011 ^ v3062)
   t16 = (v3077 ^ v3075)
   t17 = (v3090 * v3075)
   t18 = (v3101 >> 0x3c)
   t19 = (v3110 >> 0x20)
   t20 = (v3112 >> (zext<64>(extract<7:0>(v3103)) & 0x3f))
   t21 = (v3126 ^ v3066)
   t22 = (v3119 ^ v3097)
   t23 = (v3135 * v3075)
   t24 = (v3142 ^ v3073)
   t25 = (v3164 ^ v3146)
   t26 = (v3166 | v3128)
   t27 = (v2964 ^ v3180)
   t28 = (v3182 * v3180)
   t29 = (v3193 >> 0x3c)
   t30 = (v3202 >> 0x20)
   t31 = (v3204 >> (zext<64>(extract<7:0>(v3195)) & 0x3f))
   t32 = (v3211 ^ v3189)
   t33 = (v3218 * v3180)
   t34 = (v3225 ^ v3073)
   t35 = (v3236 ^ v3229)
   t36 = (v3238 | v3173)
   t37 = concat(0x0, ((v3259 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v3269)
   t39 = (v3314 | v3277)
   t40 = (v3328 * v3321)
   t41 = (v3334 + v3330)
   t42 = (v3336 * v2057)
   t43 = (v4627 ^ v4623)
   t44 = (v4629 * v4623)
   t45 = (v4640 >> 0x3c)
   t46 = (v4649 >> 0x20)
   t47 = (v4651 >> (zext<64>(extract<7:0>(v4642)) & 0x3f))
   t48 = (v4658 ^ v4636)
   t49 = (v4694 * v4623)
   t50 = (v4707 ^ v4705)
   t51 = (v4709 * v4705)
   t52 = (v4720 >> 0x3c)
   t53 = (v4729 >> 0x20)
   t54 = (v4731 >> (zext<64>(extract<7:0>(v4722)) & 0x3f))
   t55 = (v4738 ^ v4716)
   t56 = (v4745 * v4705)
   t57 = (v4701 ^ v4752)
   t58 = (v4765 ^ v4763)
   t59 = (v4767 * v4763)
   t60 = (v4778 >> 0x3c)
   t61 = (v4787 >> 0x20)
   t62 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
   t63 = (v4803 + v4756)
   t64 = (v4796 ^ v4774)
   t65 = (v4813 * v4763)
   t66 = (v4820 ^ v4752)
   t67 = (v4833 ^ v4831)
   t68 = (v4835 * v4831)
   t69 = (v4846 >> 0x3c)
   t70 = (v4855 >> 0x20)
   t71 = (v4857 >> (zext<64>(extract<7:0>(v4848)) & 0x3f))
   t72 = (v4871 ^ v4824)
   t73 = (v4864 ^ v4842)
   t74 = (v4880 * v4831)
   t75 = (v4887 ^ v4752)
   t76 = (v4898 ^ v4891)
   t77 = (v4900 | v4873)
   t78 = concat(0x0, ((v4940 == 1) ? 0x1 : 0x0))
   t79 = (v4625 ^ v4944)
   t80 = (v4946 * v4944)
   t81 = (v4957 >> 0x3c)
   t82 = (v4966 >> 0x20)
   t83 = (v4968 >> (zext<64>(extract<7:0>(v4959)) & 0x3f))
   t84 = (v4975 ^ v4953)
   t85 = (v4982 * v4944)
   t86 = (v4989 ^ v4752)
   t87 = concat(0x0, ((v5008 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5033)
   t89 = (v4805 * v5041)
   t90 = (v5443 - v5241)
   t91 = (v5495 + v5445)
   t92 = (v5637 - v5567)
   t93 = (v5639 + v5647)
   t94 = (v5982 - v5974)
   t95 = (v5992 + v5984)
   t96 = (v6030 - v6006)
   t97 = (v6059 ^ v6057)
   t98 = (v6061 * v6057)
   t99 = (v6072 >> 0x3c)
  t100 = (v6081 >> 0x20)
  t101 = (v6085 >> (zext<64>(extract<7:0>(v6074)) & 0x3f))
  t102 = (v6099 - v6006)
  t103 = (v6101 - v6053)
  t104 = (v6092 ^ v6083)
  t105 = (v6117 * v6057)
  t106 = (v6124 ^ v3073)
  t107 = (v6152 - v6006)
  t108 = (v6154 - v6053)
  t109 = (v6178 + v6170)
  t110 = (v6006 + v3361)
  t111 = (v6188 + v6053)
  t112 = (v6212 + v6204)
  t113 = (v6180 * v3270)
  t114 = (v6214 + v6222)
  t115 = (v3428 + v4193)
  t116 = (v6279 + v6277)
  t117 = (v6289 * v6281)
  t118 = (v6303 - v6291)
  t119 = (v6313 + v6305)
  t120 = (v6299 + v6315)
  t121 = (v6305 + v6277)
  t122 = (v6508 + v6315)
  t123 = (v6374 + v6378)
  t124 = (v6281 - v6590)
  t125 = (v6590 + v6262)
  t126 = (v6662 - v6678)
  t127 = (v6670 + v6678)
  t128 = (v6698 + v6690)
  t129 = (v6682 * v6710)
  t130 = (v6700 + v6717)
  t131 = (v6773 - v6775)
  t132 = (v6777 * v6785)
  t133 = (v6792 + v6775)
  t134 = (v6842 & v6840)
  t135 = (v6830 & v6840)
  t136 = (v6819 >> 0x23)
  t137 = zext<?>(v6874)
  t138 = zext<?>(v6890)
  t139 = zext<?>(v6914)
  t140 = (v6942 << 0x23)
  t141 = (v6958 - v6951)
  t142 = (v6960 * v6785)
  t143 = (v6968 + v6951)
  t144 = (v6995 * v5034)
  t145 = (v7005 - v6997)
  t146 = (v7017 + v7009)
  t147 = (v6991 - v6997)
  t148 = (v7058 + v7050)
  t149 = (v7050 + v6993)
  t150 = (v7140 | v7142)
  t151 = (v7167 * v7144)
  t152 = (v6997 + v7029)
  t153 = (v7211 + v7203)
  t154 = (v7213 + v7175)
  t155 = (v3465 + v4283)
  t156 = (v7346 + v7344)
  t157 = (v7360 - v7356)
  t158 = (v7333 + v7362)
  t159 = (v7390 + v7344)
  t160 = (v7348 - v7356)
  t161 = (v7420 - v7408)
  t162 = (v7428 * v6710)
  t163 = (v7356 + v7233)
  t164 = (v7448 + v7408)
  t165 = (v7464 + v7456)
  t166 = (v7466 + v7436)
  t167 = (v7609 + v7601)
  t168 = (v7611 * v7627)
  t169 = (v7643 + v7629)
  t170 = (v7670 * v7672)
  t171 = (v7678 * v7672)
  t172 = (v7680 + v7684)
  t173 = (v7684 + v7704)
  t174 = (v7734 + v7726)
  t175 = (v7726 - v7744)
  t176 = (v7756 + v7748)
  t177 = (v7778 + v7770)
  t178 = (v7780 * v7627)
  t179 = (v7674 + v3387)
  t180 = (v7816 + v7744)
  t181 = (v7832 + v7788)
  t182 = (v7840 + v6226)
  t183 = (v7856 + v7848)
  t184 = (v8032 * v8030)
  t185 = (v8038 >> 0x20)
  t186 = (v8047 >> 0x3c)
  t187 = (v8040 >> (zext<64>(extract<7:0>(v8049)) & 0x3f))
  t188 = (v8056 ^ v8034)
  t189 = (v8065 * v8030)
  t190 = (v8072 ^ v8026)
  t191 = (v8028 << 0x30)
  t192 = (v8083 | v7922)
  t193 = (v8097 * v8076)
  t194 = -(v8099)
  t195 = (v8115 * v8076)
  t196 = (v8121 ^ v8026)
  t197 = (v8123 ^ v8117)
  t198 = (v8137 * v8076)
  t199 = (v8143 - v8139)
  t200 = extract<63:56>(v2048)
  t201 = extract<55:48>(v2048)
  t202 = extract<47:40>(v2048)
  t203 = extract<39:32>(v2048)
  t204 = extract<31:24>(v2048)
  t205 = extract<23:16>(v2048)
  t206 = extract<15:8>(v2048)
  t207 = extract<63:56>(v2050)
  t208 = extract<55:48>(v2050)
  t209 = extract<47:40>(v2050)
  t210 = extract<39:32>(v2050)
  t211 = extract<31:24>(v2050)
  t212 = extract<23:16>(v2050)
  t213 = extract<15:8>(v2050)
  t214 = extract<63:56>(v2054)
  t215 = extract<55:48>(v2054)
  t216 = extract<47:40>(v2054)
  t217 = extract<39:32>(v2054)
  t218 = extract<31:24>(v2054)
  t219 = extract<23:16>(v2054)
  t220 = extract<15:8>(v2054)
  t221 = extract<63:56>(v2058)
  t222 = extract<55:48>(v2058)
  t223 = extract<47:40>(v2058)
  t224 = extract<39:32>(v2058)
  t225 = extract<31:24>(v2058)
  t226 = extract<23:16>(v2058)
  t227 = extract<15:8>(v2058)
  t228 = extract<63:56>(v2056)
  t229 = extract<55:48>(v2056)
  t230 = extract<47:40>(v2056)
  t231 = extract<39:32>(v2056)
  t232 = extract<31:24>(v2056)
  t233 = extract<23:16>(v2056)
  t234 = extract<15:8>(v2056)
  t235 = extract<63:56>(v2051)
  t236 = extract<55:48>(v2051)
  t237 = extract<47:40>(v2051)
  t238 = extract<39:32>(v2051)
  t239 = extract<31:24>(v2051)
  t240 = extract<23:16>(v2051)
  t241 = extract<15:8>(v2051)
  t242 = extract<63:56>(v2053)
  t243 = extract<55:48>(v2053)
  t244 = extract<47:40>(v2053)
  t245 = extract<39:32>(v2053)
  t246 = extract<31:24>(v2053)
  t247 = extract<23:16>(v2053)
  t248 = extract<15:8>(v2053)
  t249 = extract<63:56>(v2055)
  t250 = extract<55:48>(v2055)
  t251 = extract<47:40>(v2055)
  t252 = extract<39:32>(v2055)
  t253 = extract<31:24>(v2055)
  t254 = extract<23:16>(v2055)
  t255 = extract<15:8>(v2055)
  t256 = extract<63:56>(v2057)
  t257 = extract<55:48>(v2057)
  t258 = extract<47:40>(v2057)
  t259 = extract<39:32>(v2057)
  t260 = extract<31:24>(v2057)
  t261 = extract<23:16>(v2057)
  t262 = extract<15:8>(v2057)
  t263 = extract<63:56>(v2403)
  t264 = extract<55:48>(v2403)
  t265 = extract<47:40>(v2403)
  t266 = extract<39:32>(v2403)
  t267 = extract<31:24>(v2403)
  t268 = extract<23:16>(v2403)
  t269 = extract<15:8>(v2403)
  t270 = extract<63:56>(v2059)
  t271 = extract<55:48>(v2059)
  t272 = extract<47:40>(v2059)
  t273 = extract<39:32>(v2059)
  t274 = extract<31:24>(v2059)
  t275 = extract<23:16>(v2059)
  t276 = extract<15:8>(v2059)
  t277 = extract<63:56>(v2049)
  t278 = extract<55:48>(v2049)
  t279 = extract<47:40>(v2049)
  t280 = extract<39:32>(v2049)
  t281 = extract<31:24>(v2049)
  t282 = extract<23:16>(v2049)
  t283 = extract<15:8>(v2049)
  t284 = extract<63:56>(v2964)
  t285 = extract<55:48>(v2964)
  t286 = extract<47:40>(v2964)
  t287 = extract<39:32>(v2964)
  t288 = extract<31:24>(v2964)
  t289 = extract<23:16>(v2964)
  t290 = extract<15:8>(v2964)
  t291 = extract<63:56>(v3073)
  t292 = extract<55:48>(v3073)
  t293 = extract<47:40>(v3073)
  t294 = extract<39:32>(v3073)
  t295 = extract<31:24>(v3073)
  t296 = extract<23:16>(v3073)
  t297 = extract<15:8>(v3073)
  t298 = (extract<31:0>(v3267) & 0x1)
  t299 = extract<63:56>(v3270)
  t300 = extract<55:48>(v3270)
  t301 = extract<47:40>(v3270)
  t302 = extract<39:32>(v3270)
  t303 = extract<31:24>(v3269)
  t304 = extract<23:16>(v3269)
  t305 = extract<15:8>(v3269)
  t306 = extract<63:56>(v3346)
  t307 = extract<55:48>(v3346)
  t308 = extract<47:40>(v3346)
  t309 = extract<39:32>(v3346)
  t310 = extract<31:24>(v3346)
  t311 = extract<23:16>(v3346)
  t312 = extract<15:8>(v3346)
  t313 = extract<63:56>(v3374)
  t314 = extract<55:48>(v3374)
  t315 = extract<47:40>(v3374)
  t316 = extract<39:32>(v3374)
  t317 = extract<31:24>(v3374)
  t318 = extract<23:16>(v3374)
  t319 = extract<15:8>(v3374)
  t320 = extract<63:56>(v3389)
  t321 = extract<55:48>(v3389)
  t322 = extract<47:40>(v3389)
  t323 = extract<39:32>(v3389)
  t324 = extract<31:24>(v3389)
  t325 = extract<23:16>(v3389)
  t326 = extract<15:8>(v3389)
  t327 = extract<63:56>(v3402)
  t328 = extract<55:48>(v3402)
  t329 = extract<47:40>(v3402)
  t330 = extract<39:32>(v3402)
  t331 = extract<31:24>(v3402)
  t332 = extract<23:16>(v3402)
  t333 = extract<15:8>(v3402)
  t334 = extract<63:56>(v3415)
  t335 = extract<55:48>(v3415)
  t336 = extract<47:40>(v3415)
  t337 = extract<39:32>(v3415)
  t338 = extract<31:24>(v3415)
  t339 = extract<23:16>(v3415)
  t340 = extract<15:8>(v3415)
  t341 = extract<63:56>(v3428)
  t342 = extract<55:48>(v3428)
  t343 = extract<47:40>(v3428)
  t344 = extract<39:32>(v3428)
  t345 = extract<31:24>(v3428)
  t346 = extract<23:16>(v3428)
  t347 = extract<15:8>(v3428)
  t348 = extract<63:56>(v3465)
  t349 = extract<55:48>(v3465)
  t350 = extract<47:40>(v3465)
  t351 = extract<39:32>(v3465)
  t352 = extract<31:24>(v3465)
  t353 = extract<23:16>(v3465)
  t354 = extract<15:8>(v3465)
  t355 = extract<63:56>((v3428 + v4193))
  t356 = extract<55:48>((v3428 + v4193))
  t357 = extract<47:40>((v3428 + v4193))
  t358 = extract<39:32>((v3428 + v4193))
  t359 = extract<31:24>((v3428 + v4193))
  t360 = extract<23:16>((v3428 + v4193))
  t361 = extract<15:8>((v3428 + v4193))
  t362 = extract<63:56>((v3465 + v4283))
  t363 = extract<55:48>((v3465 + v4283))
  t364 = extract<47:40>((v3465 + v4283))
  t365 = extract<39:32>((v3465 + v4283))
  t366 = extract<31:24>((v3465 + v4283))
  t367 = extract<23:16>((v3465 + v4283))
  t368 = extract<15:8>((v3465 + v4283))
  t369 = (v4993 - v5000)
  t370 = (extract<31:0>(v5031) & extract<31:0>(v4942))
  t371 = extract<63:56>(v5034)
  t372 = extract<55:48>(v5034)
  t373 = extract<47:40>(v5034)
  t374 = extract<39:32>(v5034)
  t375 = extract<31:24>(v5033)
  t376 = extract<23:16>(v5033)
  t377 = extract<15:8>(v5033)
  t378 = extract<63:56>(v6226)
  t379 = extract<55:48>(v6226)
  t380 = extract<47:40>(v6226)
  t381 = extract<39:32>(v6226)
  t382 = extract<31:24>(v6226)
  t383 = extract<23:16>(v6226)
  t384 = extract<15:8>(v6226)
  t385 = extract<63:56>(v6710)
  t386 = extract<55:48>(v6710)
  t387 = extract<47:40>(v6710)
  t388 = extract<39:32>(v6710)
  t389 = extract<63:56>(v6734)
  t390 = extract<55:48>(v6734)
  t391 = extract<47:40>(v6734)
  t392 = extract<39:32>(v6734)
  t393 = extract<31:24>(v6734)
  t394 = extract<23:16>(v6734)
  t395 = extract<15:8>(v6734)
  t396 = extract<63:56>(v6796)
  t397 = extract<55:48>(v6796)
  t398 = extract<47:40>(v6796)
  t399 = extract<39:32>(v6796)
  t400 = extract<31:24>(v6796)
  t401 = extract<23:16>(v6796)
  t402 = extract<15:8>(v6796)
  t403 = extract<31:0>(v6858)
  t404 = (v6851 - v6844)
  t405 = (extract<31:0>(v6858) + zext<?>(v6884))
  t406 = (v6890 - (v6874 + zext<?>(v6908)))
  t407 = extract<63:56>(v6972)
  t408 = extract<55:48>(v6972)
  t409 = extract<47:40>(v6972)
  t410 = extract<39:32>(v6972)
  t411 = extract<31:24>(v6972)
  t412 = extract<23:16>(v6972)
  t413 = extract<15:8>(v6972)
  t414 = extract<63:56>(v7255)
  t415 = extract<55:48>(v7255)
  t416 = extract<47:40>(v7255)
  t417 = extract<39:32>(v7255)
  t418 = extract<31:24>(v7255)
  t419 = extract<23:16>(v7255)
  t420 = extract<15:8>(v7255)
  t421 = extract<63:56>(v7268)
  t422 = extract<55:48>(v7268)
  t423 = extract<47:40>(v7268)
  t424 = extract<39:32>(v7268)
  t425 = extract<31:24>(v7268)
  t426 = extract<23:16>(v7268)
  t427 = extract<15:8>(v7268)
  t428 = extract<63:56>(v7281)
  t429 = extract<55:48>(v7281)
  t430 = extract<47:40>(v7281)
  t431 = extract<39:32>(v7281)
  t432 = extract<31:24>(v7281)
  t433 = extract<23:16>(v7281)
  t434 = extract<15:8>(v7281)
  t435 = extract<63:56>(v7294)
  t436 = extract<55:48>(v7294)
  t437 = extract<47:40>(v7294)
  t438 = extract<39:32>(v7294)
  t439 = extract<31:24>(v7294)
  t440 = extract<23:16>(v7294)
  t441 = extract<15:8>(v7294)
  t442 = extract<63:56>(v7221)
  t443 = extract<55:48>(v7221)
  t444 = extract<47:40>(v7221)
  t445 = extract<39:32>(v7221)
  t446 = extract<31:24>(v7221)
  t447 = extract<23:16>(v7221)
  t448 = extract<15:8>(v7221)
  t449 = extract<63:56>(v7318)
  t450 = extract<55:48>(v7318)
  t451 = extract<47:40>(v7318)
  t452 = extract<39:32>(v7318)
  t453 = extract<31:24>(v7318)
  t454 = extract<23:16>(v7318)
  t455 = extract<15:8>(v7318)
  t456 = extract<63:56>(v7474)
  t457 = extract<55:48>(v7474)
  t458 = extract<47:40>(v7474)
  t459 = extract<39:32>(v7474)
  t460 = extract<31:24>(v7474)
  t461 = extract<23:16>(v7474)
  t462 = extract<15:8>(v7474)
  t463 = extract<63:56>(v7651)
  t464 = extract<55:48>(v7651)
  t465 = extract<47:40>(v7651)
  t466 = extract<39:32>(v7651)
  t467 = extract<31:24>(v7651)
  t468 = extract<23:16>(v7651)
  t469 = extract<15:8>(v7651)
  t470 = extract<63:56>(v7904)
  t471 = extract<55:48>(v7904)
  t472 = extract<47:40>(v7904)
  t473 = extract<39:32>(v7904)
  t474 = extract<31:24>(v7904)
  t475 = extract<23:16>(v7904)
  t476 = extract<15:8>(v7904)
  t477 = extract<63:56>(v7912)
  t478 = extract<55:48>(v7912)
  t479 = extract<47:40>(v7912)
  t480 = extract<39:32>(v7912)
  t481 = extract<31:24>(v7912)
  t482 = extract<23:16>(v7912)
  t483 = extract<15:8>(v7912)
  t484 = extract<63:56>(v7944)
  t485 = extract<55:48>(v7944)
  t486 = extract<47:40>(v7944)
  t487 = extract<39:32>(v7944)
  t488 = extract<31:24>(v7944)
  t489 = extract<23:16>(v7944)
  t490 = extract<15:8>(v7944)
  t491 = extract<63:56>(v7942)
  t492 = extract<55:48>(v7942)
  t493 = extract<47:40>(v7942)
  t494 = extract<39:32>(v7942)
  t495 = extract<31:24>(v7942)
  t496 = extract<23:16>(v7942)
  t497 = extract<15:8>(v7942)
  t498 = extract<7:0>(v8090)
  t499 = (0x2 * extract<7:0>(v8090))
  t500 = (0x3 * extract<7:0>(v8090))
  t501 = (0x4 * extract<7:0>(v8090))
  t502 = (0x5 * extract<7:0>(v8090))
  t503 = (0x6 * extract<7:0>(v8090))
  t504 = (0x7 * extract<7:0>(v8090))
  t505 = (0x8 * extract<7:0>(v8090))
  t506 = (0x9 * extract<7:0>(v8090))
  t507 = (0xa * extract<7:0>(v8090))
  t508 = (0xb * extract<7:0>(v8090))
  t509 = (0xc * extract<7:0>(v8090))
  t510 = (0xd * extract<7:0>(v8090))
  t511 = (0xe * extract<7:0>(v8090))
  t512 = (0xf * extract<7:0>(v8090))
  t513 = (0x10 * extract<7:0>(v8090))
  t514 = (0x11 * extract<7:0>(v8090))
  t515 = (0x12 * extract<7:0>(v8090))
  t516 = (0x13 * extract<7:0>(v8090))
  t517 = (0x14 * extract<7:0>(v8090))
  t518 = (0x15 * extract<7:0>(v8090))
  t519 = (0x16 * extract<7:0>(v8090))
  t520 = (0x17 * extract<7:0>(v8090))
  t521 = (0x18 * extract<7:0>(v8090))
  t522 = (0x19 * extract<7:0>(v8090))
  t523 = (0x1a * extract<7:0>(v8090))
  t524 = (0x1b * extract<7:0>(v8090))
  t525 = (0x1c * extract<7:0>(v8090))
  t526 = (0x1d * extract<7:0>(v8090))
  t527 = (0x1e * extract<7:0>(v8090))
  t528 = (0x1f * extract<7:0>(v8090))
  t529 = (0x20 * extract<7:0>(v8090))
  t530 = (0x21 * extract<7:0>(v8090))
  t531 = (0x22 * extract<7:0>(v8090))
  t532 = (0x23 * extract<7:0>(v8090))
  t533 = (0x24 * extract<7:0>(v8090))
  t534 = (0x25 * extract<7:0>(v8090))
  t535 = (0x26 * extract<7:0>(v8090))
  t536 = (0x27 * extract<7:0>(v8090))
  t537 = (0x28 * extract<7:0>(v8090))
  t538 = (0x29 * extract<7:0>(v8090))
  t539 = (0x2a * extract<7:0>(v8090))
  t540 = (0x2b * extract<7:0>(v8090))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14185b58c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140baa86d: mov rbp, rsp
    rbp = v2770;

    // 0x140baa877: mov r11, qword ptr [r12 + 0x88]
    r11 = v2058;

    // 0x140baa87f: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x140baa8b4: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140baa8db: mov rcx, r15
    rcx = v2880;

    // 0x140baa8ee: imul rsi, rbx
    rsi = v2900;

    // 0x140baa922: mov rax, r11
    rax = v2792;

    // 0x140baa925: mov r10, r11
    r10 = v2792;

    // 0x140baa928: xor r10, r9
    r10 = t1;

    // 0x140baa92b: imul r10, r9
    r10 = t2;

    // 0x140baa92f: mov rcx, r10
    rcx = v2975;

    // 0x140baa932: shr rcx, 0x3c
    rcx = t3;

    // 0x140baa936: mov r8, r10
    r8 = v2975;

    // 0x140baa939: shr r8, 0x20
    r8 = t4;

    // 0x140baa93d: shr r8, cl
    r8 = t5;

    // 0x140baa940: xor r8, r10
    r8 = t6;

    // 0x140baa943: imul r8, r9
    r8 = t7;

    // 0x140baa951: mov r10, r11
    r10 = v2792;

    // 0x140baa954: xor r10, r9
    r10 = t8;

    // 0x140baa957: imul r10, r9
    r10 = t9;

    // 0x140baa95b: mov rcx, r10
    rcx = v3026;

    // 0x140baa95e: shr rcx, 0x3c
    rcx = t10;

    // 0x140baa962: mov r11, r10
    r11 = v3026;

    // 0x140baa965: shr r11, 0x20
    r11 = t11;

    // 0x140baa969: shr r11, cl
    r11 = t12;

    // 0x140baa96c: xor r11, r10
    r11 = t13;

    // 0x140baa96f: imul r11, r9
    r11 = t14;

    // 0x140baa973: xor r8, r11
    r8 = t15;

    // 0x140baa976: mov r13, r11
    r13 = v3062;

    // 0x140baa983: mov r10, rax
    r10 = v2964;

    // 0x140baa98a: xor r10, r9
    r10 = t16;

    // 0x140baa98d: imul r10, r9
    r10 = t17;

    // 0x140baa991: mov rcx, r10
    rcx = v3097;

    // 0x140baa994: shr rcx, 0x3c
    rcx = t18;

    // 0x140baa998: mov r11, r10
    r11 = v3097;

    // 0x140baa99b: shr r11, 0x20
    r11 = t19;

    // 0x140baa99f: shr r11, cl
    r11 = t20;

    // 0x140baa9ac: xor rcx, r8
    rcx = t21;

    // 0x140baa9af: xor r11, r10
    r11 = t22;

    // 0x140baa9b2: imul r11, r9
    r11 = t23;

    // 0x140baa9b6: xor r11, r13
    r11 = t24;

    // 0x140baa9c7: xor r8, r11
    r8 = t25;

    // 0x140baa9ca: or r8, rcx
    r8 = t26;

    // 0x140baa9d7: xor rax, r9
    rax = t27;

    // 0x140baa9da: imul rax, r9
    rax = t28;

    // 0x140baa9de: mov rcx, rax
    rcx = v3189;

    // 0x140baa9e1: shr rcx, 0x3c
    rcx = t29;

    // 0x140baa9e5: mov r11, rax
    r11 = v3189;

    // 0x140baa9e8: shr r11, 0x20
    r11 = t30;

    // 0x140baa9ec: shr r11, cl
    r11 = t31;

    // 0x140baa9ef: xor r11, rax
    r11 = t32;

    // 0x140baa9f2: imul r11, r9
    r11 = t33;

    // 0x140baa9f6: xor r11, r13
    r11 = t34;

    // 0x140baaa03: xor rcx, r11
    rcx = t35;

    // 0x140baaa0f: or rcx, r8
    rcx = t36;

    // 0x140baaa21: sete cl
    rcx = t37;

    // 0x140baaa24: and ecx, ebx
    rcx = t38;

    // 0x140baaa26: mov rsi, rcx
    rsi = v3270;

    // 0x140baaa30: mov r11, r9
    r11 = v3247;

    // 0x140baaa3d: or rcx, r14
    rcx = v3312;

    // 0x140baaa40: or rcx, rsi
    rcx = t39;

    // 0x140baaa4d: imul rsi, rcx
    rsi = t40;

    // 0x140baaa5b: add rcx, rsi
    rcx = t41;

    // 0x140baaa62: imul rcx, qword ptr [r12 + 0x120]
    rcx = t42;

    // 0x140baaa72: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140baaa7d: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140baaa86: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140baaa8e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140baaa9a: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x140baaaa9: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x140baaab8: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140baaac1: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x140baaad7: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140baaafc: mov r14, qword ptr [rbp - 0x48]
    r14 = v2794;

    // 0x140baab03: mov rdx, r15
    rdx = v2880;

    // 0x140baab16: imul rsi, rbx
    rsi = v3522;

    // 0x140baab1a: mov r13, qword ptr [rbp - 0x30]
    r13 = v2845;

    // 0x140baab4e: mov rdx, r15
    rdx = v2880;

    // 0x140baab61: imul rsi, rbx
    rsi = v3597;

    // 0x140baabb2: mov rsi, rdx
    rsi = v3681;

    // 0x140baabbc: mov rcx, rsi
    rcx = v3700;

    // 0x140baabc3: mov rdi, rsi
    rdi = v3700;

    // 0x140baabe1: mov rcx, rdx
    rcx = v3745;

    // 0x140baabe8: mov rax, rdx
    rax = v3745;

    // 0x140baac21: imul rdx, rbx
    rdx = v3826;

    // 0x140baac4e: mov rdi, rdx
    rdi = v3867;

    // 0x140baac5b: mov rcx, rdi
    rcx = v3882;

    // 0x140baac6e: mov rcx, r8
    rcx = v3387;

    // 0x140baac8f: add rbx, rsi
    rbx = v3932;

    // 0x140baac9f: mov r8, r13
    r8 = v3534;

    // 0x140baacb2: mov rax, r10
    rax = v3856;

    // 0x140baacb5: mov r11, r10
    r11 = v3856;

    // 0x140baacbf: mov rcx, r11
    rcx = v3992;

    // 0x140baacc6: mov r10, r11
    r10 = v3992;

    // 0x140baacee: mov r11, rax
    r11 = v3981;

    // 0x140baacf8: mov rcx, r11
    rcx = v4053;

    // 0x140baacff: mov r8, r11
    r8 = v4053;

    // 0x140baad2a: mov r11, rax
    r11 = v3981;

    // 0x140baad2d: mov rsi, rax
    rsi = v3981;

    // 0x140baad3b: mov rcx, r11
    rcx = v4133;

    // 0x140baad42: mov r14, r11
    r14 = v4133;

    // 0x140baad6d: mov r11, r13
    r11 = v3534;

    // 0x140baad89: mov r13, qword ptr [rbp - 0x50]
    r13 = v3789;

    // 0x140baadc9: mov r13, qword ptr [rbp - 0x38]
    r13 = v2843;

    // 0x140baadcd: imul rbx, r13
    rbx = v3944;

    // 0x140baade9: mov r11, rsi
    r11 = v4113;

    // 0x140baadf3: mov rcx, r11
    rcx = v4359;

    // 0x140baadfa: mov r14, r11
    r14 = v4359;

    // 0x140baae26: mov rsi, rcx
    rsi = v4420;

    // 0x140baae37: mov r11, qword ptr [rbp - 0x48]
    r11 = v2794;

    // 0x140baae4e: mov r15, qword ptr [rbp - 0x88]
    r15 = v3387;

    // 0x140baae55: mov rdi, r15
    rdi = v4469;

    // 0x140baae5e: mov rax, qword ptr [rbp - 0x18]
    rax = v3247;

    // 0x140baae66: add rdi, r9
    rdi = v4481;

    // 0x140baae6d: sub rdi, r12
    rdi = v4495;

    // 0x140baae7d: add r12, rdx
    r12 = v3867;

    // 0x140baae80: mov rbx, r12
    rbx = v4525;

    // 0x140baae90: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2845;

    // 0x140baaea7: mov rdx, rsi
    rdx = v4544;

    // 0x140baaec8: add rsi, rdi
    rsi = v4594;

    // 0x140baaee2: mov rax, qword ptr [rbp - 0x10]
    rax = v2964;

    // 0x140baaee6: mov r11, rax
    r11 = v4625;

    // 0x140baaee9: xor r11, r10
    r11 = t43;

    // 0x140baaeec: imul r11, r10
    r11 = t44;

    // 0x140baaef0: mov rcx, r11
    rcx = v4636;

    // 0x140baaef3: shr rcx, 0x3c
    rcx = t45;

    // 0x140baaef7: mov rdi, r11
    rdi = v4636;

    // 0x140baaefa: shr rdi, 0x20
    rdi = t46;

    // 0x140baaefe: shr rdi, cl
    rdi = t47;

    // 0x140baaf18: xor rdi, r11
    rdi = t48;

    // 0x140baaf1b: imul rdi, r10
    rdi = t49;

    // 0x140baaf29: mov r11, rax
    r11 = v4625;

    // 0x140baaf2c: xor r11, r10
    r11 = t50;

    // 0x140baaf2f: imul r11, r10
    r11 = t51;

    // 0x140baaf33: mov rcx, r11
    rcx = v4716;

    // 0x140baaf36: shr rcx, 0x3c
    rcx = t52;

    // 0x140baaf3a: mov rdx, r11
    rdx = v4716;

    // 0x140baaf3d: shr rdx, 0x20
    rdx = t53;

    // 0x140baaf41: shr rdx, cl
    rdx = t54;

    // 0x140baaf44: xor rdx, r11
    rdx = t55;

    // 0x140baaf47: imul rdx, r10
    rdx = t56;

    // 0x140baaf4b: xor rdi, rdx
    rdi = t57;

    // 0x140baaf58: mov r15, rax
    r15 = v4625;

    // 0x140baaf5b: xor r15, r11
    r15 = t58;

    // 0x140baaf5e: imul r15, r11
    r15 = t59;

    // 0x140baaf62: mov rcx, r15
    rcx = v4774;

    // 0x140baaf65: shr rcx, 0x3c
    rcx = t60;

    // 0x140baaf69: mov r10, r15
    r10 = v4774;

    // 0x140baaf6c: shr r10, 0x20
    r10 = t61;

    // 0x140baaf70: shr r10, cl
    r10 = t62;

    // 0x140baaf7d: add r14, rdi
    r14 = t63;

    // 0x140baaf80: xor r10, r15
    r10 = t64;

    // 0x140baaf83: imul r10, r11
    r10 = t65;

    // 0x140baaf87: xor r10, rdx
    r10 = t66;

    // 0x140baaf94: mov r11, rax
    r11 = v4625;

    // 0x140baaf97: xor r11, rdi
    r11 = t67;

    // 0x140baaf9a: imul r11, rdi
    r11 = t68;

    // 0x140baaf9e: mov rcx, r11
    rcx = v4842;

    // 0x140baafa1: shr rcx, 0x3c
    rcx = t69;

    // 0x140baafa5: mov r15, r11
    r15 = v4842;

    // 0x140baafa8: shr r15, 0x20
    r15 = t70;

    // 0x140baafac: shr r15, cl
    r15 = t71;

    // 0x140baafb9: xor rcx, r10
    rcx = t72;

    // 0x140baafbc: xor r15, r11
    r15 = t73;

    // 0x140baafbf: imul r15, rdi
    r15 = t74;

    // 0x140baafc3: xor r15, rdx
    r15 = t75;

    // 0x140baafd0: xor r10, r15
    r10 = t76;

    // 0x140baafd3: imul r9, r13
    r9 = v4517;

    // 0x140baafd7: imul rsi, r13
    rsi = v4606;

    // 0x140baafe2: mov r12, r13
    r12 = v4315;

    // 0x140baafe7: or r10, rcx
    r10 = t77;

    // 0x140baafea: sete dil
    rdi = t78;

    // 0x140baaff8: xor rax, r10
    rax = t79;

    // 0x140baaffb: imul rax, r10
    rax = t80;

    // 0x140baafff: mov rcx, rax
    rcx = v4953;

    // 0x140bab002: shr rcx, 0x3c
    rcx = t81;

    // 0x140bab006: mov r15, rax
    r15 = v4953;

    // 0x140bab009: shr r15, 0x20
    r15 = t82;

    // 0x140bab00d: shr r15, cl
    r15 = t83;

    // 0x140bab010: xor r15, rax
    r15 = t84;

    // 0x140bab013: imul r15, r10
    r15 = t85;

    // 0x140bab017: xor r15, rdx
    r15 = t86;

    // 0x140bab02e: mov rax, qword ptr [rbp - 0x28]
    rax = v4317;

    // 0x140bab046: sete al
    rax = t87;

    // 0x140bab049: and eax, edi
    rax = t88;

    // 0x140bab04b: mov r10, rax
    r10 = v5034;

    // 0x140bab05c: mov r13, qword ptr [rbp - 0x30]
    r13 = v2845;

    // 0x140bab060: mov rsi, r13
    rsi = v5056;

    // 0x140bab06a: mov rcx, rsi
    rcx = v5067;

    // 0x140bab071: mov rax, rsi
    rax = v5067;

    // 0x140bab088: mov r9, r13
    r9 = v5056;

    // 0x140bab092: mov rcx, r9
    rcx = v5114;

    // 0x140bab099: mov rsi, r9
    rsi = v5114;

    // 0x140bab0bb: mov rdi, r13
    rdi = v5056;

    // 0x140bab0c5: mov rcx, rdi
    rcx = v5176;

    // 0x140bab0cc: mov r9, rdi
    r9 = v5176;

    // 0x140bab0fa: imul r14, r10
    r14 = t89;

    // 0x140bab117: mov rdi, r13
    rdi = v5056;

    // 0x140bab121: mov rcx, rdi
    rcx = v5283;

    // 0x140bab128: mov r9, rdi
    r9 = v5283;

    // 0x140bab12f: shr r9, cl
    r9 = v5298;

    // 0x140bab15a: mov rdi, rcx
    rdi = v5354;

    // 0x140bab16b: mov rsi, r13
    rsi = v5056;

    // 0x140bab175: mov rcx, rsi
    rcx = v5385;

    // 0x140bab17c: mov r9, rsi
    r9 = v5385;

    // 0x140bab197: mov rdx, r9
    rdx = v5425;

    // 0x140bab19a: sub rdx, r14
    rdx = t90;

    // 0x140bab1a7: mov rax, qword ptr [rbp - 0x40]
    rax = v3981;

    // 0x140bab1b2: mov rcx, rax
    rcx = v5464;

    // 0x140bab1b9: mov r15, rax
    r15 = v5464;

    // 0x140bab1bc: mov r9, rax
    r9 = v5464;

    // 0x140bab1d0: add rax, rdx
    rax = t91;

    // 0x140bab1e7: mov rsi, r11
    rsi = v5027;

    // 0x140bab1ea: xor rsi, rdx
    rsi = v5523;

    // 0x140bab1f1: mov rcx, rsi
    rcx = v5534;

    // 0x140bab1f8: mov r8, rsi
    r8 = v5534;

    // 0x140bab206: add rax, r14
    rax = v5241;

    // 0x140bab21a: mov rdi, r11
    rdi = v5027;

    // 0x140bab21d: xor rdi, rdx
    rdi = v5586;

    // 0x140bab224: mov rcx, rdi
    rcx = v5597;

    // 0x140bab22b: mov rsi, rdi
    rsi = v5597;

    // 0x140bab23c: mov rdx, r15
    rdx = v5516;

    // 0x140bab23f: sub rdx, rax
    rdx = t92;

    // 0x140bab24c: add rdx, rcx
    rdx = t93;

    // 0x140bab24f: mov r13, qword ptr [rbp - 0x58]
    r13 = v4420;

    // 0x140bab277: mov r9, r11
    r9 = v5027;

    // 0x140bab27a: xor r9, r8
    r9 = v5689;

    // 0x140bab281: mov rcx, r9
    rcx = v5700;

    // 0x140bab288: mov rbx, r9
    rbx = v5700;

    // 0x140bab2ba: mov rbx, r11
    rbx = v5027;

    // 0x140bab2bd: xor rbx, r9
    rbx = v5766;

    // 0x140bab2c4: mov rcx, rbx
    rcx = v5777;

    // 0x140bab2cb: mov r14, rbx
    r14 = v5777;

    // 0x140bab2f7: mov r10, rcx
    r10 = v5838;

    // 0x140bab304: mov r9, r11
    r9 = v5027;

    // 0x140bab307: xor r9, r8
    r9 = v5847;

    // 0x140bab30e: mov rcx, r9
    rcx = v5858;

    // 0x140bab315: mov r14, r9
    r14 = v5858;

    // 0x140bab330: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2794;

    // 0x140bab33f: mov r8, r15
    r8 = v5516;

    // 0x140bab352: add rdx, rax
    rdx = v5567;

    // 0x140bab355: mov rcx, r8
    rcx = v5955;

    // 0x140bab358: sub rcx, rdx
    rcx = t94;

    // 0x140bab365: add rax, rcx
    rax = t95;

    // 0x140bab36c: add rax, rdx
    rax = v5974;

    // 0x140bab383: sub rdx, rax
    rdx = t96;

    // 0x140bab38d: imul rdx, rcx
    rdx = v6032;

    // 0x140bab39b: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2964;

    // 0x140bab39f: xor rdi, rsi
    rdi = t97;

    // 0x140bab3a2: imul rdi, rsi
    rdi = t98;

    // 0x140bab3a6: mov rcx, rdi
    rcx = v6068;

    // 0x140bab3a9: shr rcx, 0x3c
    rcx = t99;

    // 0x140bab3ad: mov r14, rdi
    r14 = v6068;

    // 0x140bab3b0: mov r8, rdi
    r8 = v6068;

    // 0x140bab3b3: shr r14, 0x20
    r14 = t100;

    // 0x140bab3b7: shr r14, cl
    r14 = t101;

    // 0x140bab3c4: sub rdi, rax
    rdi = t102;

    // 0x140bab3c7: sub rdi, rdx
    rdi = t103;

    // 0x140bab3ca: xor r14, r8
    r14 = t104;

    // 0x140bab3cd: imul r14, rsi
    r14 = t105;

    // 0x140bab3d1: xor r14, qword ptr [rbp - 8]
    r14 = t106;

    // 0x140bab3e1: mov rcx, r14
    rcx = v6128;

    // 0x140bab3e4: sub rcx, rax
    rcx = t107;

    // 0x140bab3e7: sub rcx, rdx
    rcx = t108;

    // 0x140bab3ea: sub rcx, rdi
    rcx = v6162;

    // 0x140bab3f7: add rsi, rcx
    rsi = t109;

    // 0x140bab3fa: add rax, qword ptr [rbp - 0x98]
    rax = t110;

    // 0x140bab401: add rax, rdx
    rax = t111;

    // 0x140bab404: add rax, rdi
    rax = v6196;

    // 0x140bab411: add rcx, rax
    rcx = t112;

    // 0x140bab414: imul rsi, qword ptr [rbp - 0x68]
    rsi = t113;

    // 0x140bab419: add rcx, rsi
    rcx = t114;

    // 0x140bab42a: lea rax, [r11 + rcx]
    rax = v6245;

    // 0x140bab445: mov rax, qword ptr [rbp - 0x30]
    rax = v2845;

    // 0x140bab45b: mov r8, qword ptr [rbp - 0x20]
    r8 = t115;

    // 0x140bab45f: add r8, r9
    r8 = t116;

    // 0x140bab462: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5034;

    // 0x140bab466: imul rbx, r8
    rbx = t117;

    // 0x140bab474: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4229;

    // 0x140bab47c: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4193;

    // 0x140bab483: sub r10, rbx
    r10 = t118;

    // 0x140bab490: add rdi, r10
    rdi = t119;

    // 0x140bab493: add rdx, rdi
    rdx = t120;

    // 0x140bab49b: mov r12, r11
    r12 = v5027;

    // 0x140bab4b4: add r10, r9
    r10 = t121;

    // 0x140bab4b7: mov rsi, r11
    rsi = v5027;

    // 0x140bab4ba: mov r13, r11
    r13 = v5027;

    // 0x140bab4c7: xor rsi, r11
    rsi = v6390;

    // 0x140bab4ce: mov rcx, rsi
    rcx = v6399;

    // 0x140bab4d5: mov r9, rsi
    r9 = v6399;

    // 0x140bab4e6: mov r11, r13
    r11 = v6388;

    // 0x140bab4f3: xor r11, rcx
    r11 = v6441;

    // 0x140bab4fa: mov rcx, r11
    rcx = v6450;

    // 0x140bab501: mov rsi, r11
    rsi = v6450;

    // 0x140bab530: add rax, rdi
    rax = t122;

    // 0x140bab533: add r12, r10
    r12 = t123;

    // 0x140bab536: mov r11, qword ptr [rbp - 0x48]
    r11 = v2794;

    // 0x140bab543: mov r9, qword ptr [rbp - 0xc8]
    r9 = v5014;

    // 0x140bab54a: mov rdi, r9
    rdi = v6547;

    // 0x140bab550: add rdi, r10
    rdi = v6378;

    // 0x140bab553: sub r12, rdx
    r12 = v6520;

    // 0x140bab556: sub rax, rdx
    rax = v6512;

    // 0x140bab559: sub rdi, rdx
    rdi = v6558;

    // 0x140bab55c: add rdx, rbx
    rdx = v6291;

    // 0x140bab55f: sub r8, rdx
    r8 = t124;

    // 0x140bab562: add rdx, qword ptr [rbp - 8]
    rdx = t125;

    // 0x140bab56b: sub rax, r12
    rax = v6574;

    // 0x140bab56e: sub rdi, r12
    rdi = v6582;

    // 0x140bab571: sub r8, r12
    r8 = v6598;

    // 0x140bab574: add rdx, r12
    rdx = v6606;

    // 0x140bab57c: sub rdi, rax
    rdi = v6626;

    // 0x140bab57f: sub r8, rax
    r8 = v6634;

    // 0x140bab582: add rdx, rax
    rdx = v6642;

    // 0x140bab585: imul rdi, qword ptr [rbp - 0x38]
    rdi = v6654;

    // 0x140bab58a: sub r8, rdi
    r8 = t126;

    // 0x140bab58d: add rdx, rdi
    rdx = t127;

    // 0x140bab59a: add rdi, rdx
    rdi = t128;

    // 0x140bab59d: mov rax, qword ptr [rbp - 0x68]
    rax = v3270;

    // 0x140bab5a1: or rax, qword ptr [rbp - 0x10]
    rax = v6708;

    // 0x140bab5a5: imul r8, rax
    r8 = t129;

    // 0x140bab5a9: mov rcx, rax
    rcx = v6710;

    // 0x140bab5b0: add rdi, r8
    rdi = t130;

    // 0x140bab5b7: mov rax, r11
    rax = v6528;

    // 0x140bab5c2: or rax, qword ptr [rbp - 0x128]
    rax = v2813;

    // 0x140bab5c9: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3374;

    // 0x140bab5cd: mov r8, qword ptr [rbp - 0x118]
    r8 = v3415;

    // 0x140bab5d4: sub rdx, r8
    rdx = t131;

    // 0x140bab5d7: or rax, rcx
    rax = v6721;

    // 0x140bab5da: imul rdx, rax
    rdx = t132;

    // 0x140bab5de: add rdx, r8
    rdx = t133;

    // 0x140bab5e5: mov r10, r9
    r10 = v6547;

    // 0x140bab5e8: mov r8, r9
    r8 = v6547;

    // 0x140bab5eb: mov r12, qword ptr [rbp - 0x120]
    r12 = v3402;

    // 0x140bab5f2: or r8, r12
    r8 = v6819;

    // 0x140bab5f5: lea rdi, [r9 + r12]
    rdi = v6819;

    // 0x140bab5f9: mov r9, rdi
    r9 = v6828;

    // 0x140bab609: mov r11, r12
    r11 = v6819;

    // 0x140bab60c: and r11, r8
    r11 = t134;

    // 0x140bab60f: and r9, r8
    r9 = t135;

    // 0x140bab612: shr r12, 0x23
    r12 = t136;

    // 0x140bab61d: or ebx, r12d
    rbx = t137;

    // 0x140bab623: adc r10d, r12d
    r10 = t138;

    // 0x140bab62c: sbb r10d, ebx
    r10 = t139;

    // 0x140bab62f: mov r11, r10
    r11 = v6915;

    // 0x140bab639: mov r9, qword ptr [rbp - 0xf8]
    r9 = v4675;

    // 0x140bab640: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4911;

    // 0x140bab64b: mov r8, r11
    r8 = v6923;

    // 0x140bab64e: shl r8, 0x23
    r8 = t140;

    // 0x140bab652: or r8, rdi
    r8 = v6944;

    // 0x140bab655: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3389;

    // 0x140bab659: sub rcx, r8
    rcx = t141;

    // 0x140bab65c: imul rcx, rax
    rcx = t142;

    // 0x140bab660: add rcx, r8
    rcx = t143;

    // 0x140bab671: mov rbx, qword ptr [rbp - 0x90]
    rbx = v4249;

    // 0x140bab67c: imul rdi, qword ptr [rbp - 0x28]
    rdi = t144;

    // 0x140bab68b: mov r11, qword ptr [rbp - 0x30]
    r11 = v2845;

    // 0x140bab693: sub r9, rdi
    r9 = t145;

    // 0x140bab6a0: add r8, r9
    r8 = t146;

    // 0x140bab6b1: mov rcx, r13
    rcx = v6388;

    // 0x140bab6bf: sub rax, rdi
    rax = t147;

    // 0x140bab6c2: mov r12, qword ptr [rbp - 0x108]
    r12 = v4249;

    // 0x140bab6c9: add r12, rax
    r12 = t148;

    // 0x140bab6cc: add r9, r12
    r9 = v7060;

    // 0x140bab6cf: mov r13, r12
    r13 = v7060;

    // 0x140bab6e0: add r12, r13
    r12 = v7076;

    // 0x140bab6e3: add rax, rbx
    rax = t149;

    // 0x140bab6eb: sub r9, r8
    r9 = v7068;

    // 0x140bab6ee: mov r13, qword ptr [rbp - 0x58]
    r13 = v4420;

    // 0x140bab6f6: sub r12, r8
    r12 = v7084;

    // 0x140bab6f9: sub r12, r9
    r12 = v7118;

    // 0x140bab6fc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5894;

    // 0x140bab704: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6710;

    // 0x140bab708: mov r10, qword ptr [rbp - 0x38]
    r10 = v6040;

    // 0x140bab70c: or rbx, r10
    rbx = t150;

    // 0x140bab70f: sub rax, r8
    rax = v7092;

    // 0x140bab712: sub rax, r9
    rax = v7151;

    // 0x140bab715: sub rax, r12
    rax = v7159;

    // 0x140bab718: imul rax, rbx
    rax = t151;

    // 0x140bab71c: add rdi, r11
    rdi = t152;

    // 0x140bab71f: add rdi, r8
    rdi = v7179;

    // 0x140bab722: add rdi, r9
    rdi = v7187;

    // 0x140bab725: add rdi, r12
    rdi = v7195;

    // 0x140bab732: add r8, rdi
    r8 = t153;

    // 0x140bab735: add r8, rax
    r8 = t154;

    // 0x140bab742: mov r9, qword ptr [rbp - 0x50]
    r9 = v4229;

    // 0x140bab74c: mov r11, qword ptr [rbp - 0xd0]
    r11 = v5332;

    // 0x140bab75a: mov r12, qword ptr [rbp - 0x100]
    r12 = v2673;

    // 0x140bab761: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6226;

    // 0x140bab769: mov rcx, qword ptr [rbp - 8]
    rcx = v6734;

    // 0x140bab772: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6796;

    // 0x140bab77b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v6972;

    // 0x140bab78f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3346;

    // 0x140bab7a5: or rax, r13
    rax = v7331;

    // 0x140bab7b2: mov rdi, qword ptr [rbp - 0x80]
    rdi = t155;

    // 0x140bab7b6: add rdi, rcx
    rdi = t156;

    // 0x140bab7b9: imul rax, rdi
    rax = v7348;

    // 0x140bab7bd: mov r8, qword ptr [rbp - 0x110]
    r8 = v4283;

    // 0x140bab7c4: sub r8, rax
    r8 = t157;

    // 0x140bab7c7: add rsi, r8
    rsi = t158;

    // 0x140bab7ca: add r8, qword ptr [rbp - 0xb8]
    r8 = v7362;

    // 0x140bab7d5: sub r8, rsi
    r8 = v7378;

    // 0x140bab7d8: add r8, rcx
    r8 = t159;

    // 0x140bab7db: mov rbx, r10
    rbx = v7142;

    // 0x140bab7de: imul r8, r10
    r8 = v7398;

    // 0x140bab7e2: sub rdi, rax
    rdi = t160;

    // 0x140bab7e5: sub rdi, rsi
    rdi = v7412;

    // 0x140bab7e8: sub rdi, r8
    rdi = t161;

    // 0x140bab7eb: imul rdi, qword ptr [rbp - 0x20]
    rdi = t162;

    // 0x140bab7f0: add rax, r9
    rax = t163;

    // 0x140bab7f3: add rax, rsi
    rax = v7440;

    // 0x140bab7f6: add rax, r8
    rax = t164;

    // 0x140bab803: add rcx, rax
    rcx = t165;

    // 0x140bab806: add rcx, rdi
    rcx = t166;

    // 0x140bab822: mov r8, qword ptr [rbp - 0x60]
    r8 = v5354;

    // 0x140bab82a: sub r15, rax
    r15 = v5516;

    // 0x140bab83a: mov rdi, r13
    rdi = v7112;

    // 0x140bab841: add r15, rax
    r15 = v7505;

    // 0x140bab844: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v5955;

    // 0x140bab84b: sub rcx, r15
    rcx = v7541;

    // 0x140bab85f: mov r9, rdx
    r9 = v7134;

    // 0x140bab862: sub r14, r15
    r14 = v6128;

    // 0x140bab869: sub r14, rax
    r14 = v7567;

    // 0x140bab876: sub rax, rcx
    rax = v7585;

    // 0x140bab879: mov r15, qword ptr [rbp - 0x10]
    r15 = v6135;

    // 0x140bab881: sub r14, rax
    r14 = v7577;

    // 0x140bab88e: add rdx, r14
    rdx = t167;

    // 0x140bab891: add rcx, qword ptr [rbp - 0x98]
    rcx = v3361;

    // 0x140bab898: mov r10, qword ptr [rbp - 0x68]
    r10 = v3270;

    // 0x140bab89c: imul rdx, r10
    rdx = t168;

    // 0x140bab8a0: add rcx, rax
    rcx = v7619;

    // 0x140bab8b0: add rax, rdx
    rax = t169;

    // 0x140bab8c5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5034;

    // 0x140bab8c9: imul rax, rcx
    rax = t170;

    // 0x140bab8d7: imul rsi, rcx
    rsi = t171;

    // 0x140bab8e5: lea rdx, [rsi + rcx]
    rdx = t172;

    // 0x140bab8ed: sub rsi, rdx
    rsi = v7680;

    // 0x140bab8f4: sub rsi, rdi
    rsi = v7692;

    // 0x140bab8f7: mov r11, rdi
    r11 = v7700;

    // 0x140bab8fa: add rcx, rsi
    rcx = t173;

    // 0x140bab901: sub rsi, rcx
    rsi = v7704;

    // 0x140bab90e: add rdi, rsi
    rdi = t174;

    // 0x140bab911: imul rdi, rbx
    rdi = v7736;

    // 0x140bab915: sub rsi, rdi
    rsi = t175;

    // 0x140bab922: add r8, rsi
    r8 = t176;

    // 0x140bab929: sub rsi, r8
    rsi = v7748;

    // 0x140bab936: add r9, rsi
    r9 = t177;

    // 0x140bab939: imul r9, r10
    r9 = t178;

    // 0x140bab93d: add rax, qword ptr [rbp - 0x88]
    rax = t179;

    // 0x140bab944: add rax, rdx
    rax = v7792;

    // 0x140bab947: add rax, r11
    rax = v7800;

    // 0x140bab94a: add rax, rcx
    rax = v7808;

    // 0x140bab94d: add rax, rdi
    rax = t180;

    // 0x140bab950: add rax, r8
    rax = v7824;

    // 0x140bab953: add rax, r9
    rax = t181;

    // 0x140bab956: add rax, qword ptr [rbp - 0x18]
    rax = t182;

    // 0x140bab964: add rcx, rax
    rcx = t183;

    // 0x140bab96e: pop rbp
    rbp = v2057;

    // 0x140472985: mov rsp, r12
    rsp = v7253;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7268;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7281;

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
    r9 = v7294;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7221;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7318;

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
    rdx = v7474;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7898;

    // 0x14014ff7b: mov rax, rcx
    rax = v7892;

    // 0x14014ff88: mov r10, rsi
    r10 = v8026;

    // 0x14014ff8b: imul r10, r8
    r10 = t184;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8034;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t185;

    // 0x14014ff96: mov rcx, r10
    rcx = v8034;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t186;

    // 0x14014ff9d: shr rbx, cl
    rbx = t187;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7948;

    // 0x14014ffa3: xor rbx, r10
    rbx = t188;

    // 0x14014ffa6: imul rbx, r8
    rbx = t189;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t190;

    // 0x14014ffad: shl rax, 0x30
    rax = t191;

    // 0x14014ffb1: or rax, r9
    rax = t192;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t193;

    // 0x14014ffc9: neg rcx
    rcx = t194;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t195;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t196;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t197;

    // 0x14014fff8: imul rdx, rbx
    rdx = t198;

    // 0x140150003: sub r9, rdx
    r9 = t199;

    // 0x140150006: mov rdx, rax
    rdx = v8090;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t200;
    *(uint8_t*)0x7fff001fee4e = t201;
    *(uint8_t*)0x7fff001fee4d = t202;
    *(uint8_t*)0x7fff001fee4c = t203;
    *(uint8_t*)0x7fff001fee4b = t204;
    *(uint8_t*)0x7fff001fee4a = t205;
    *(uint8_t*)0x7fff001fee49 = t206;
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
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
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
    *(uint8_t*)0x7fff001fee97 = t214;
    *(uint8_t*)0x7fff001fee96 = t215;
    *(uint8_t*)0x7fff001fee95 = t216;
    *(uint8_t*)0x7fff001fee94 = t217;
    *(uint8_t*)0x7fff001fee93 = t218;
    *(uint8_t*)0x7fff001fee92 = t219;
    *(uint8_t*)0x7fff001fee91 = t220;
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
    *(uint8_t*)0x7fff001feecf = t221;
    *(uint8_t*)0x7fff001feece = t222;
    *(uint8_t*)0x7fff001feecd = t223;
    *(uint8_t*)0x7fff001feecc = t224;
    *(uint8_t*)0x7fff001feecb = t225;
    *(uint8_t*)0x7fff001feeca = t226;
    *(uint8_t*)0x7fff001feec9 = t227;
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
    *(uint8_t*)0x7fff001fee27 = t228;
    *(uint8_t*)0x7fff001fee26 = t229;
    *(uint8_t*)0x7fff001fee25 = t230;
    *(uint8_t*)0x7fff001fee24 = t231;
    *(uint8_t*)0x7fff001fee23 = t232;
    *(uint8_t*)0x7fff001fee22 = t233;
    *(uint8_t*)0x7fff001fee21 = t234;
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
    *(uint8_t*)0x7fff001fef2f = t235;
    *(uint8_t*)0x7fff001fef2e = t236;
    *(uint8_t*)0x7fff001fef2d = t237;
    *(uint8_t*)0x7fff001fef2c = t238;
    *(uint8_t*)0x7fff001fef2b = t239;
    *(uint8_t*)0x7fff001fef2a = t240;
    *(uint8_t*)0x7fff001fef29 = t241;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t242;
    *(uint8_t*)0x7fff001fef3e = t243;
    *(uint8_t*)0x7fff001fef3d = t244;
    *(uint8_t*)0x7fff001fef3c = t245;
    *(uint8_t*)0x7fff001fef3b = t246;
    *(uint8_t*)0x7fff001fef3a = t247;
    *(uint8_t*)0x7fff001fef39 = t248;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t249;
    *(uint8_t*)0x7fff001fef46 = t250;
    *(uint8_t*)0x7fff001fef45 = t251;
    *(uint8_t*)0x7fff001fef44 = t252;
    *(uint8_t*)0x7fff001fef43 = t253;
    *(uint8_t*)0x7fff001fef42 = t254;
    *(uint8_t*)0x7fff001fef41 = t255;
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
    *(uint8_t*)0x7fff001fef67 = t256;
    *(uint8_t*)0x7fff001fef66 = t257;
    *(uint8_t*)0x7fff001fef65 = t258;
    *(uint8_t*)0x7fff001fef64 = t259;
    *(uint8_t*)0x7fff001fef63 = t260;
    *(uint8_t*)0x7fff001fef62 = t261;
    *(uint8_t*)0x7fff001fef61 = t262;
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
    *(uint8_t*)0x7fff001fef97 = t263;
    *(uint8_t*)0x7fff001fef96 = t264;
    *(uint8_t*)0x7fff001fef95 = t265;
    *(uint8_t*)0x7fff001fef94 = t266;
    *(uint8_t*)0x7fff001fef93 = t267;
    *(uint8_t*)0x7fff001fef92 = t268;
    *(uint8_t*)0x7fff001fef91 = t269;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t270;
    *(uint8_t*)0x7fff001fef9e = t271;
    *(uint8_t*)0x7fff001fef9d = t272;
    *(uint8_t*)0x7fff001fef9c = t273;
    *(uint8_t*)0x7fff001fef9b = t274;
    *(uint8_t*)0x7fff001fef9a = t275;
    *(uint8_t*)0x7fff001fef99 = t276;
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
    *(uint8_t*)0x7fff001fefb7 = t277;
    *(uint8_t*)0x7fff001fefb6 = t278;
    *(uint8_t*)0x7fff001fefb5 = t279;
    *(uint8_t*)0x7fff001fefb4 = t280;
    *(uint8_t*)0x7fff001fefb3 = t281;
    *(uint8_t*)0x7fff001fefb2 = t282;
    *(uint8_t*)0x7fff001fefb1 = t283;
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

    // 0x1403d6436: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14185b59d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14185b5ae: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140baa86c: push rbp
    *(uint8_t*)0x7fff001fee37 = t256;
    *(uint8_t*)0x7fff001fee36 = t257;
    *(uint8_t*)0x7fff001fee35 = t258;
    *(uint8_t*)0x7fff001fee34 = t259;
    *(uint8_t*)0x7fff001fee33 = t260;
    *(uint8_t*)0x7fff001fee32 = t261;
    *(uint8_t*)0x7fff001fee31 = t262;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140baa894: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x501231bd9e55a6b7;

    // 0x140baa89b: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v2813;

    // 0x140baa8ae: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x501231bd9e55a6b8;

    // 0x140baa8bc: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf0;
    *(uint64_t*)0x7fff001fee00 = v2845;

    // 0x140baa8cd: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0xf7;
    *(uint8_t*)0x7fff001fedee = 0x7c;
    *(uint8_t*)0x7fff001feded = 0xbe;
    *(uint8_t*)0x7fff001fedec = 0x23;
    *(uint8_t*)0x7fff001fedeb = 0xe8;
    *(uint8_t*)0x7fff001fedea = 0xd3;
    *(uint8_t*)0x7fff001fede9 = 0xe0;
    *(uint64_t*)0x7fff001fede8 = v2794;

    // 0x140baa986: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v2964;

    // 0x140baa9b9: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t291;
    *(uint8_t*)0x7fff001fee2e = t292;
    *(uint8_t*)0x7fff001fee2d = t293;
    *(uint8_t*)0x7fff001fee2c = t294;
    *(uint8_t*)0x7fff001fee2b = t295;
    *(uint8_t*)0x7fff001fee2a = t296;
    *(uint8_t*)0x7fff001fee29 = t297;
    *(uint64_t*)0x7fff001fee28 = v3073;

    // 0x140baaa24: and ecx, ebx
    *(bytes<0>*)<sym> = t298;

    // 0x140baaa29: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t299;
    *(uint8_t*)0x7fff001fedce = t300;
    *(uint8_t*)0x7fff001fedcd = t301;
    *(uint8_t*)0x7fff001fedcc = t302;
    *(uint8_t*)0x7fff001fedcb = t303;
    *(uint8_t*)0x7fff001fedca = t304;
    *(uint8_t*)0x7fff001fedc9 = t305;
    *(uint64_t*)0x7fff001fedc8 = v3270;

    // 0x140baaa33: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3247;

    // 0x140baaa6b: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t306;
    *(uint8_t*)0x7fff001fed06 = t307;
    *(uint8_t*)0x7fff001fed05 = t308;
    *(uint8_t*)0x7fff001fed04 = t309;
    *(uint8_t*)0x7fff001fed03 = t310;
    *(uint8_t*)0x7fff001fed02 = t311;
    *(uint8_t*)0x7fff001fed01 = t312;
    *(uint64_t*)0x7fff001fed00 = v3346;

    // 0x140baaa76: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x89;
    *(uint8_t*)0x7fff001fed9e = 0x58;
    *(uint8_t*)0x7fff001fed9d = 0xc1;
    *(uint8_t*)0x7fff001fed9c = 0x5d;
    *(uint8_t*)0x7fff001fed9b = 0xb2;
    *(uint8_t*)0x7fff001fed9a = 0x1;
    *(uint8_t*)0x7fff001fed99 = 0x42;
    *(uint64_t*)0x7fff001fed98 = v3361;

    // 0x140baaa82: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t313;
    *(uint8_t*)0x7fff001fedc6 = t314;
    *(uint8_t*)0x7fff001fedc5 = t315;
    *(uint8_t*)0x7fff001fedc4 = t316;
    *(uint8_t*)0x7fff001fedc3 = t317;
    *(uint8_t*)0x7fff001fedc2 = t318;
    *(uint8_t*)0x7fff001fedc1 = t319;
    *(uint64_t*)0x7fff001fedc0 = v3374;

    // 0x140baaa96: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t320;
    *(uint8_t*)0x7fff001fedbe = t321;
    *(uint8_t*)0x7fff001fedbd = t322;
    *(uint8_t*)0x7fff001fedbc = t323;
    *(uint8_t*)0x7fff001fedbb = t324;
    *(uint8_t*)0x7fff001fedba = t325;
    *(uint8_t*)0x7fff001fedb9 = t326;
    *(uint64_t*)0x7fff001fedb8 = v3389;

    // 0x140baaaa2: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t327;
    *(uint8_t*)0x7fff001fed16 = t328;
    *(uint8_t*)0x7fff001fed15 = t329;
    *(uint8_t*)0x7fff001fed14 = t330;
    *(uint8_t*)0x7fff001fed13 = t331;
    *(uint8_t*)0x7fff001fed12 = t332;
    *(uint8_t*)0x7fff001fed11 = t333;
    *(uint64_t*)0x7fff001fed10 = v3402;

    // 0x140baaab1: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t334;
    *(uint8_t*)0x7fff001fed1e = t335;
    *(uint8_t*)0x7fff001fed1d = t336;
    *(uint8_t*)0x7fff001fed1c = t337;
    *(uint8_t*)0x7fff001fed1b = t338;
    *(uint8_t*)0x7fff001fed1a = t339;
    *(uint8_t*)0x7fff001fed19 = t340;
    *(uint64_t*)0x7fff001fed18 = v3415;

    // 0x140baaabd: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t341;
    *(uint8_t*)0x7fff001fee16 = t342;
    *(uint8_t*)0x7fff001fee15 = t343;
    *(uint8_t*)0x7fff001fee14 = t344;
    *(uint8_t*)0x7fff001fee13 = t345;
    *(uint8_t*)0x7fff001fee12 = t346;
    *(uint8_t*)0x7fff001fee11 = t347;
    *(uint64_t*)0x7fff001fee10 = v3428;

    // 0x140baaac9: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3441;

    // 0x140baaad0: mov qword ptr [rbp - 0x100], r12
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xee;
    *(uint64_t*)0x7fff001fed30 = v2673;

    // 0x140baaadf: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t348;
    *(uint8_t*)0x7fff001fedb6 = t349;
    *(uint8_t*)0x7fff001fedb5 = t350;
    *(uint8_t*)0x7fff001fedb4 = t351;
    *(uint8_t*)0x7fff001fedb3 = t352;
    *(uint8_t*)0x7fff001fedb2 = t353;
    *(uint8_t*)0x7fff001fedb1 = t354;
    *(uint64_t*)0x7fff001fedb0 = v3465;

    // 0x140baaaed: movdqu xmmword ptr [rcx + rdx], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed88 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x57;
    *(uint8_t*)0x7fff001fed86 = 0xd6;
    *(uint8_t*)0x7fff001fed85 = 0x12;
    *(uint8_t*)0x7fff001fed84 = 0x5e;
    *(uint128_t*)0x7fff001fed80 = 0x57d6125e58b566cc;

    // 0x140baab3d: mov word ptr [rsi + rcx], dx
    *(uint16_t*)0x7fff001fed80 = 0x5944;

    // 0x140baab65: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2843;

    // 0x140baab88: mov dword ptr [rsi + rcx], edx
    *(uint8_t*)0x7fff001fed83 = 0x77;
    *(uint8_t*)0x7fff001fed82 = 0x52;
    *(uint8_t*)0x7fff001fed81 = 0xa8;
    *(uint32_t*)0x7fff001fed80 = 0x7752a8bc;

    // 0x140baac00: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3789;

    // 0x140baac51: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3387;

    // 0x140baad30: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3981;

    // 0x140baad74: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x1b;
    *(uint8_t*)0x7fff001fed46 = 0x7c;
    *(uint8_t*)0x7fff001fed45 = 0x55;
    *(uint8_t*)0x7fff001fed44 = 0x20;
    *(uint8_t*)0x7fff001fed43 = 0xb7;
    *(uint8_t*)0x7fff001fed42 = 0x87;
    *(uint8_t*)0x7fff001fed41 = 0x50;
    *(uint64_t*)0x7fff001fed40 = v4193;

    // 0x140baad7b: add qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t355;
    *(uint8_t*)0x7fff001fee16 = t356;
    *(uint8_t*)0x7fff001fee15 = t357;
    *(uint8_t*)0x7fff001fee14 = t358;
    *(uint8_t*)0x7fff001fee13 = t359;
    *(uint8_t*)0x7fff001fee12 = t360;
    *(uint8_t*)0x7fff001fee11 = t361;
    *(uint64_t*)0x7fff001fee10 = t115;

    // 0x140baad90: mov qword ptr [rbp - 0x50], r13
    *(uint8_t*)0x7fff001fede7 = 0xf4;
    *(uint8_t*)0x7fff001fede6 = 0x82;
    *(uint8_t*)0x7fff001fede5 = 0xcd;
    *(uint8_t*)0x7fff001fede4 = 0x80;
    *(uint8_t*)0x7fff001fede3 = 0xea;
    *(uint8_t*)0x7fff001fede2 = 0xc1;
    *(uint8_t*)0x7fff001fede1 = 0x49;
    *(uint64_t*)0x7fff001fede0 = v4229;

    // 0x140baada2: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = 0xa2;
    *(uint8_t*)0x7fff001fed2e = 0xab;
    *(uint8_t*)0x7fff001fed2d = 0x1f;
    *(uint8_t*)0x7fff001fed2c = 0x59;
    *(uint8_t*)0x7fff001fed2b = 0x94;
    *(uint8_t*)0x7fff001fed2a = 0x3c;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v4249;

    // 0x140baada9: add qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0xa2;
    *(uint8_t*)0x7fff001feda6 = 0xab;
    *(uint8_t*)0x7fff001feda5 = 0x1f;
    *(uint8_t*)0x7fff001feda4 = 0x59;
    *(uint8_t*)0x7fff001feda3 = 0x94;
    *(uint8_t*)0x7fff001feda2 = 0x3c;
    *(uint8_t*)0x7fff001feda1 = 0x70;
    *(uint64_t*)0x7fff001feda0 = v4249;

    // 0x140baadbe: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x54;
    *(uint8_t*)0x7fff001fed26 = 0xc2;
    *(uint8_t*)0x7fff001fed25 = 0xb5;
    *(uint8_t*)0x7fff001fed24 = 0x17;
    *(uint8_t*)0x7fff001fed23 = 0x81;
    *(uint8_t*)0x7fff001fed22 = 0xfa;
    *(uint8_t*)0x7fff001fed21 = 0x45;
    *(uint64_t*)0x7fff001fed20 = v4283;

    // 0x140baadc5: add qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t362;
    *(uint8_t*)0x7fff001fedb6 = t363;
    *(uint8_t*)0x7fff001fedb5 = t364;
    *(uint8_t*)0x7fff001fedb4 = t365;
    *(uint8_t*)0x7fff001fedb3 = t366;
    *(uint8_t*)0x7fff001fedb2 = t367;
    *(uint8_t*)0x7fff001fedb1 = t368;
    *(uint64_t*)0x7fff001fedb0 = t155;

    // 0x140baadd1: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v4317;

    // 0x140baae18: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x94d3cd5425f6b0bf;

    // 0x140baae29: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4420;

    // 0x140baaf11: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x14;
    *(uint8_t*)0x7fff001fed39 = 0xff;
    *(uint64_t*)0x7fff001fed38 = v4675;

    // 0x140baafdb: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x2;
    *(uint64_t*)0x7fff001fed48 = v4911;

    // 0x140bab024: cmp r15, rcx
    *(bytes<0>*)<sym> = t369;

    // 0x140bab036: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5014;

    // 0x140bab049: and eax, edi
    *(bytes<0>*)<sym> = t370;

    // 0x140bab04e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t371;
    *(uint8_t*)0x7fff001fee0e = t372;
    *(uint8_t*)0x7fff001fee0d = t373;
    *(uint8_t*)0x7fff001fee0c = t374;
    *(uint8_t*)0x7fff001fee0b = t375;
    *(uint8_t*)0x7fff001fee0a = t376;
    *(uint8_t*)0x7fff001fee09 = t377;
    *(uint64_t*)0x7fff001fee08 = v5034;

    // 0x140bab103: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = 0xfe;
    *(uint8_t*)0x7fff001fed5e = 0xf7;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xbe;
    *(uint8_t*)0x7fff001fed5b = 0xbd;
    *(uint8_t*)0x7fff001fed5a = 0xfd;
    *(uint8_t*)0x7fff001fed59 = 0x8d;
    *(uint64_t*)0x7fff001fed58 = v5252;

    // 0x140bab149: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x25;
    *(uint8_t*)0x7fff001fed66 = 0x85;
    *(uint8_t*)0x7fff001fed65 = 0x8e;
    *(uint8_t*)0x7fff001fed64 = 0x3d;
    *(uint8_t*)0x7fff001fed63 = 0x6c;
    *(uint8_t*)0x7fff001fed62 = 0xae;
    *(uint8_t*)0x7fff001fed61 = 0x7f;
    *(uint64_t*)0x7fff001fed60 = v5332;

    // 0x140bab15d: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5354;

    // 0x140bab190: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x26;
    *(uint8_t*)0x7fff001fed56 = 0x60;
    *(uint8_t*)0x7fff001fed55 = 0x43;
    *(uint8_t*)0x7fff001fed54 = 0xfa;
    *(uint8_t*)0x7fff001fed53 = 0x76;
    *(uint8_t*)0x7fff001fed52 = 0xa1;
    *(uint8_t*)0x7fff001fed51 = 0x3e;
    *(uint64_t*)0x7fff001fed50 = v5425;

    // 0x140bab266: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bab2a9: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bab2e9: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bab325: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5894;

    // 0x140bab34b: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x75;
    *(uint8_t*)0x7fff001fed76 = 0x2f;
    *(uint8_t*)0x7fff001fed75 = 0xc4;
    *(uint8_t*)0x7fff001fed74 = 0x45;
    *(uint8_t*)0x7fff001fed73 = 0x43;
    *(uint8_t*)0x7fff001fed72 = 0xf4;
    *(uint8_t*)0x7fff001fed71 = 0x6f;
    *(uint64_t*)0x7fff001fed70 = v5955;

    // 0x140bab389: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6040;

    // 0x140bab3d9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6135;

    // 0x140bab41c: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t378;
    *(uint8_t*)0x7fff001fee1e = t379;
    *(uint8_t*)0x7fff001fee1d = t380;
    *(uint8_t*)0x7fff001fee1c = t381;
    *(uint8_t*)0x7fff001fee1b = t382;
    *(uint8_t*)0x7fff001fee1a = t383;
    *(uint8_t*)0x7fff001fee19 = t384;
    *(uint64_t*)0x7fff001fee18 = v6226;

    // 0x140bab44d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6262;

    // 0x140bab4a2: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140bab5ac: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t385;
    *(uint8_t*)0x7fff001fee16 = t386;
    *(uint8_t*)0x7fff001fee15 = t387;
    *(uint8_t*)0x7fff001fee14 = t388;
    *(uint8_t*)0x7fff001fee13 = t303;
    *(uint8_t*)0x7fff001fee12 = t304;
    *(uint8_t*)0x7fff001fee11 = t305;
    *(uint64_t*)0x7fff001fee10 = v6710;

    // 0x140bab5b3: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t389;
    *(uint8_t*)0x7fff001fee2e = t390;
    *(uint8_t*)0x7fff001fee2d = t391;
    *(uint8_t*)0x7fff001fee2c = t392;
    *(uint8_t*)0x7fff001fee2b = t393;
    *(uint8_t*)0x7fff001fee2a = t394;
    *(uint8_t*)0x7fff001fee29 = t395;
    *(uint64_t*)0x7fff001fee28 = v6734;

    // 0x140bab5e1: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t396;
    *(uint8_t*)0x7fff001fedc6 = t397;
    *(uint8_t*)0x7fff001fedc5 = t398;
    *(uint8_t*)0x7fff001fedc4 = t399;
    *(uint8_t*)0x7fff001fedc3 = t400;
    *(uint8_t*)0x7fff001fedc2 = t401;
    *(uint8_t*)0x7fff001fedc1 = t402;
    *(uint64_t*)0x7fff001fedc0 = v6796;

    // 0x140bab61d: or ebx, r12d
    *(bytes<0>*)<sym> = t403;

    // 0x140bab620: cmp r9, r11
    *(bytes<0>*)<sym> = t404;

    // 0x140bab623: adc r10d, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x140bab629: cmp r9, rdi
    *(bytes<0>*)<sym> = v6851;

    // 0x140bab62c: sbb r10d, ebx
    *(bytes<0>*)<sym> = t406;

    // 0x140bab647: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v6927;

    // 0x140bab663: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t407;
    *(uint8_t*)0x7fff001fedbe = t408;
    *(uint8_t*)0x7fff001fedbd = t409;
    *(uint8_t*)0x7fff001fedbc = t410;
    *(uint8_t*)0x7fff001fedbb = t411;
    *(uint8_t*)0x7fff001fedba = t412;
    *(uint8_t*)0x7fff001fedb9 = t413;
    *(uint64_t*)0x7fff001fedb8 = v6972;

    // 0x140bab6b4: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6388;

    // 0x140bab765: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = t414;
    *(uint8_t*)0x7fff001fee46 = t415;
    *(uint8_t*)0x7fff001fee45 = t416;
    *(uint8_t*)0x7fff001fee44 = t417;
    *(uint8_t*)0x7fff001fee43 = t418;
    *(uint8_t*)0x7fff001fee42 = t419;
    *(uint8_t*)0x7fff001fee41 = t420;
    *(uint64_t*)0x7fff001fee40 = v7255;

    // 0x140bab76d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t421;
    *(uint8_t*)0x7fff001fee4e = t422;
    *(uint8_t*)0x7fff001fee4d = t423;
    *(uint8_t*)0x7fff001fee4c = t424;
    *(uint8_t*)0x7fff001fee4b = t425;
    *(uint8_t*)0x7fff001fee4a = t426;
    *(uint8_t*)0x7fff001fee49 = t427;
    *(uint64_t*)0x7fff001fee48 = v7268;

    // 0x140bab776: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t428;
    *(uint8_t*)0x7fff001fee76 = t429;
    *(uint8_t*)0x7fff001fee75 = t430;
    *(uint8_t*)0x7fff001fee74 = t431;
    *(uint8_t*)0x7fff001fee73 = t432;
    *(uint8_t*)0x7fff001fee72 = t433;
    *(uint8_t*)0x7fff001fee71 = t434;
    *(uint64_t*)0x7fff001fee70 = v7281;

    // 0x140bab77f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t435;
    *(uint8_t*)0x7fff001fef2e = t436;
    *(uint8_t*)0x7fff001fef2d = t437;
    *(uint8_t*)0x7fff001fef2c = t438;
    *(uint8_t*)0x7fff001fef2b = t439;
    *(uint8_t*)0x7fff001fef2a = t440;
    *(uint8_t*)0x7fff001fef29 = t441;
    *(uint64_t*)0x7fff001fef28 = v7294;

    // 0x140bab787: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t442;
    *(uint8_t*)0x7fff001fef36 = t443;
    *(uint8_t*)0x7fff001fef35 = t444;
    *(uint8_t*)0x7fff001fef34 = t445;
    *(uint8_t*)0x7fff001fef33 = t446;
    *(uint8_t*)0x7fff001fef32 = t447;
    *(uint8_t*)0x7fff001fef31 = t448;
    *(uint64_t*)0x7fff001fef30 = v7221;

    // 0x140bab796: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t449;
    *(uint8_t*)0x7fff001fef66 = t450;
    *(uint8_t*)0x7fff001fef65 = t451;
    *(uint8_t*)0x7fff001fef64 = t452;
    *(uint8_t*)0x7fff001fef63 = t453;
    *(uint8_t*)0x7fff001fef62 = t454;
    *(uint8_t*)0x7fff001fef61 = t455;
    *(uint64_t*)0x7fff001fef60 = v7318;

    // 0x140bab809: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t456;
    *(uint8_t*)0x7fff001fefb6 = t457;
    *(uint8_t*)0x7fff001fefb5 = t458;
    *(uint8_t*)0x7fff001fefb4 = t459;
    *(uint8_t*)0x7fff001fefb3 = t460;
    *(uint8_t*)0x7fff001fefb2 = t461;
    *(uint8_t*)0x7fff001fefb1 = t462;
    *(uint64_t*)0x7fff001fefb0 = v7474;

    // 0x140bab8b3: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t463;
    *(uint8_t*)0x7fff001fefde = t464;
    *(uint8_t*)0x7fff001fefdd = t465;
    *(uint8_t*)0x7fff001fefdc = t466;
    *(uint8_t*)0x7fff001fefdb = t467;
    *(uint8_t*)0x7fff001fefda = t468;
    *(uint8_t*)0x7fff001fefd9 = t469;
    *(uint64_t*)0x7fff001fefd8 = v7651;

    // 0x140472988: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x29;
    *(uint64_t*)0x7fff001fee38 = 0x14047298d;

    // 0x140472995: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x29;
    *(uint64_t*)0x7fff001feff8 = 0x140472999;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t470;
    *(uint8_t*)0x7fff001feff6 = t471;
    *(uint8_t*)0x7fff001feff5 = t472;
    *(uint8_t*)0x7fff001feff4 = t473;
    *(uint8_t*)0x7fff001feff3 = t474;
    *(uint8_t*)0x7fff001feff2 = t475;
    *(uint8_t*)0x7fff001feff1 = t476;
    *(uint64_t*)0x7fff001feff0 = v7904;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t477;
    *(uint8_t*)0x7fff001fefee = t478;
    *(uint8_t*)0x7fff001fefed = t479;
    *(uint8_t*)0x7fff001fefec = t480;
    *(uint8_t*)0x7fff001fefeb = t481;
    *(uint8_t*)0x7fff001fefea = t482;
    *(uint8_t*)0x7fff001fefe9 = t483;
    *(uint64_t*)0x7fff001fefe8 = v7912;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t484;
    *(uint8_t*)0x7fff001fefe6 = t485;
    *(uint8_t*)0x7fff001fefe5 = t486;
    *(uint8_t*)0x7fff001fefe4 = t487;
    *(uint8_t*)0x7fff001fefe3 = t488;
    *(uint8_t*)0x7fff001fefe2 = t489;
    *(uint8_t*)0x7fff001fefe1 = t490;
    *(uint64_t*)0x7fff001fefe0 = v7944;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t491;
    *(uint8_t*)0x7fff001fefde = t492;
    *(uint8_t*)0x7fff001fefdd = t493;
    *(uint8_t*)0x7fff001fefdc = t494;
    *(uint8_t*)0x7fff001fefdb = t495;
    *(uint8_t*)0x7fff001fefda = t496;
    *(uint8_t*)0x7fff001fefd9 = t497;
    *(uint64_t*)0x7fff001fefd8 = v7942;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t516;
    *(uint8_t*)0x0 = t516;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t517;
    *(uint8_t*)0x0 = t517;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t518;
    *(uint8_t*)0x0 = t518;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t519;
    *(uint8_t*)0x0 = t519;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t520;
    *(uint8_t*)0x0 = t520;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t521;
    *(uint8_t*)0x0 = t521;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t522;
    *(uint8_t*)0x0 = t522;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t523;
    *(uint8_t*)0x0 = t523;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t524;
    *(uint8_t*)0x0 = t524;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t525;
    *(uint8_t*)0x0 = t525;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t526;
    *(uint8_t*)0x0 = t526;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t527;
    *(uint8_t*)0x0 = t527;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t528;
    *(uint8_t*)0x0 = t528;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t529;
    *(uint8_t*)0x0 = t529;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t530;
    *(uint8_t*)0x0 = t530;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t531;
    *(uint8_t*)0x0 = t531;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t532;
    *(uint8_t*)0x0 = t532;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t533;
    *(uint8_t*)0x0 = t533;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t534;
    *(uint8_t*)0x0 = t534;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t535;
    *(uint8_t*)0x0 = t535;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t536;
    *(uint8_t*)0x0 = t536;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t537;
    *(uint8_t*)0x0 = t537;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t538;
    *(uint8_t*)0x0 = t538;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t539;
    *(uint8_t*)0x0 = t539;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t540;
    *(uint8_t*)0x0 = t540;
```
