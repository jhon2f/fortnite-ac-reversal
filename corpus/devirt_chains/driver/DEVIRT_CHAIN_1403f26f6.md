# Devirtualized pseudocode — chain driver_1403f26f6

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f26f6` |
| seed | `0x3cc9d2c5eec627d` |
| insns_emulated | `3862` |
| expected_insns | `1306` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8074de2ef6e8df96` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1269 |
| raw mem_writes | 6132 |
| stmts after lifting | 2551 |
| constant-only writes before fold | 1368 |
| constant-only writes after fold  | 1368 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 787 |
| CSE duplicate RHS avoided | 71 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0x70b948951fffbde8
   rcx = 0xc8c435ea76d4930d
   rdx = 0x8074de2ef6e8cc50
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefb8
   rip = 0x8074de2ef6e8df98
```

## CSE common sub-expressions

```
    t1 = (v2949 * v2936)
    t2 = (v3032 + v2955)
    t3 = (v3376 ^ v3372)
    t4 = (v3378 * v3372)
    t5 = (v3389 >> 0x3c)
    t6 = (v3413 >> 0x3e)
    t7 = zext<?>(v3424)
    t8 = (v3417 >> (zext<64>(extract<7:0>(v3391)) & 0x3f))
    t9 = (v3427 ^ v3385)
   t10 = (v3434 * v3372)
   t11 = (v3447 ^ v3445)
   t12 = (v3449 * v3445)
   t13 = (v3460 >> 0x3c)
   t14 = (v3469 >> 0x3e)
   t15 = zext<?>(v3480)
   t16 = (v3473 >> (zext<64>(extract<7:0>(v3462)) & 0x3f))
   t17 = (v3483 ^ v3456)
   t18 = (v3490 * v3445)
   t19 = (v3497 ^ v3441)
   t20 = concat(0x0, ((v3544 == 1) ? 0x1 : 0x0))
   t21 = (v3550 ^ v3548)
   t22 = (v3552 * v3548)
   t23 = (v3563 >> 0x3c)
   t24 = (v3572 >> 0x3e)
   t25 = zext<?>(v3583)
   t26 = (v3576 >> (zext<64>(extract<7:0>(v3565)) & 0x3f))
   t27 = (v3586 ^ v3559)
   t28 = (v3714 * v3548)
   t29 = (v3721 ^ v3441)
   t30 = concat(0x0, ((v3758 == 1) ? 0x1 : 0x0))
   t31 = zext<?>(v3762)
   t32 = (v3767 ^ v3765)
   t33 = (v3769 * v3765)
   t34 = (v3780 >> 0x3c)
   t35 = (v3789 >> 0x3e)
   t36 = zext<?>(v3800)
   t37 = (v3793 >> (zext<64>(extract<7:0>(v3782)) & 0x3f))
   t38 = zext<?>(v3810)
   t39 = (v3803 ^ v3776)
   t40 = (v3825 * v3765)
   t41 = (v3832 ^ v3441)
   t42 = concat(0x0, ((v3858 == 1) ? 0x1 : 0x0))
   t43 = (v3871 ^ v3869)
   t44 = (v3873 * v3869)
   t45 = (v3884 >> 0x3c)
   t46 = (v3893 >> 0x3e)
   t47 = zext<?>(v3908)
   t48 = (v3901 >> (zext<64>(extract<7:0>(v3886)) & 0x3f))
   t49 = (v3911 ^ v3880)
   t50 = (v3918 * v3869)
   t51 = (v3931 ^ v3929)
   t52 = (v3933 * v3929)
   t53 = (v3944 >> 0x3c)
   t54 = (v3953 >> 0x3e)
   t55 = zext<?>(v3964)
   t56 = (v3957 >> (zext<64>(extract<7:0>(v3946)) & 0x3f))
   t57 = (v3967 ^ v3940)
   t58 = (v3974 * v3929)
   t59 = zext<?>(v3985)
   t60 = zext<?>(v3988)
   t61 = (v3981 ^ v3925)
   t62 = (v4003 ^ v3996)
   t63 = (v4012 + v4005)
   t64 = zext<?>(v4022)
   t65 = zext<?>(v4032)
   t66 = zext<?>(v4057)
   t67 = zext<?>(v4130)
   t68 = (v4149 * v4131)
   t69 = (v4151 + v3503)
   t70 = zext<?>(v4178)
   t71 = zext<?>(v4192)
   t72 = zext<?>(v4203)
   t73 = zext<?>(v4206)
   t74 = zext<?>(v4214)
   t75 = zext<?>(v4225)
   t76 = (v4014 >> 0x1e)
   t77 = zext<?>(v4310)
   t78 = zext<?>(v4340)
   t79 = zext<?>(v4348)
   t80 = zext<?>(v4378)
   t81 = zext<?>(v4477)
   t82 = concat(extract<63:16>(v4379), (extract<15:0>(v4378) + zext<?>(v4487)))
   t83 = zext<?>(v4501)
   t84 = zext<?>(v4515)
   t85 = zext<?>(v4527)
   t86 = concat(0x0, zext<?>(v4537))
   t87 = concat(extract<63:16>(v4379), ((extract<15:0>(v4378) + zext<?>(v4487)) + zext<?>(v4553)))
   t88 = zext<?>(v4567)
   t89 = zext<?>(v4576)
   t90 = zext<?>(v4585)
   t91 = zext<?>(v4593)
   t92 = (v4635 * v4643)
   t93 = (v4645 + v3503)
   t94 = concat(0x42eb299601404, v4609)
   t95 = zext<?>(v4665)
   t96 = concat(extract<63:8>(v4666), (v4609 >> 0x5))
   t97 = zext<?>(v4675)
   t98 = concat(extract<63:8>(v4676), (v4609 >> 0x4))
   t99 = concat(extract<63:8>(v4676), ((v4609 >> 0x4) & 0x4))
  t100 = concat(extract<63:8>(v4676), (((v4609 >> 0x4) & 0x4) + (v4609 >> 0x5)))
  t101 = concat(extract<63:8>(v4676), ((((v4609 >> 0x4) & 0x4) + (v4609 >> 0x5)) << 0x5))
  t102 = concat(0x42eb299601404, (v4609 & 0x1f))
  t103 = concat(0x42eb299601404, ((v4609 & 0x1f) | ((((v4609 >> 0x4) & 0x4) + (v4609 >> 0x5)) << 0x5)))
  t104 = concat(0x42eb299601404, (((v4609 & 0x1f) | ((((v4609 >> 0x4) & 0x4) + (v4609 >> 0x5)) << 0x5)) + 0x40))
  t105 = (v4894 * v4643)
  t106 = (v4947 + v4902)
  t107 = (v5132 ^ v5128)
  t108 = (v5134 * v5128)
  t109 = (v5145 >> 0x3c)
  t110 = (v5171 >> 0x24)
  t111 = zext<?>(v5182)
  t112 = (v5175 >> (zext<64>(extract<7:0>(v5147)) & 0x3f))
  t113 = (v5185 ^ v5141)
  t114 = (v5201 ^ v5199)
  t115 = (v5205 * v5199)
  t116 = (v5216 >> 0x3c)
  t117 = (v5225 >> 0x24)
  t118 = zext<?>(v5236)
  t119 = (v5229 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
  t120 = (v5192 * v5128)
  t121 = (v5239 ^ v5212)
  t122 = (v5250 * v5199)
  t123 = (v5246 ^ v5257)
  t124 = (v5130 ^ v5268)
  t125 = (v5270 * v5268)
  t126 = (v5281 >> 0x3c)
  t127 = (v5290 >> 0x24)
  t128 = zext<?>(v5301)
  t129 = (v5294 >> (zext<64>(extract<7:0>(v5283)) & 0x3f))
  t130 = (v5311 + v5261)
  t131 = (v5304 ^ v5277)
  t132 = (v5321 * v5268)
  t133 = (v5328 ^ v5257)
  t134 = (v5341 ^ v5339)
  t135 = (v5343 * v5339)
  t136 = (v5354 >> 0x3c)
  t137 = (v5363 >> 0x24)
  t138 = zext<?>(v5374)
  t139 = (v5367 >> (zext<64>(extract<7:0>(v5356)) & 0x3f))
  t140 = (v5384 ^ v5332)
  t141 = (v5377 ^ v5350)
  t142 = (v5393 * v5339)
  t143 = (v5400 ^ v5257)
  t144 = (v5411 ^ v5404)
  t145 = (v5413 | v5386)
  t146 = concat(0x0, ((v5432 == 1) ? 0x1 : 0x0))
  t147 = (v5438 ^ v5436)
  t148 = (v5440 * v5436)
  t149 = (v5451 >> 0x3c)
  t150 = (v5460 >> 0x24)
  t151 = zext<?>(v5471)
  t152 = (v5464 >> (zext<64>(extract<7:0>(v5453)) & 0x3f))
  t153 = (v5474 ^ v5447)
  t154 = (v5481 * v5436)
  t155 = (v5488 ^ v5257)
  t156 = concat(0x0, ((v5507 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v5513)
  t158 = (v5313 * v5521)
  t159 = (v5774 - v5750)
  t160 = (v5784 + v5750)
  t161 = (v5990 - v5982)
  t162 = (v6000 + v5992)
  t163 = (v6253 - v6077)
  t164 = (v6491 - v6077)
  t165 = (v6493 - v6276)
  t166 = (v6557 + v6501)
  t167 = (v6817 + v6077)
  t168 = (v6827 - v6819)
  t169 = (v6890 ^ v6888)
  t170 = (v6892 * v6888)
  t171 = (v6903 >> 0x3c)
  t172 = (v6912 >> 0x3e)
  t173 = zext<?>(v6925)
  t174 = (v6918 >> (zext<64>(extract<7:0>(v6905)) & 0x3f))
  t175 = (v6928 ^ v6914)
  t176 = (v6935 * v6888)
  t177 = (v6942 ^ v3441)
  t178 = (v6946 - v6077)
  t179 = (v6953 - v6276)
  t180 = (v6985 + v6977)
  t181 = (v6819 + v3593)
  t182 = (v7038 & v7034)
  t183 = (v7040 + v7040)
  t184 = (v7034 + v7036)
  t185 = (v7055 - v7047)
  t186 = (v7075 & v7073)
  t187 = (v7063 & v7073)
  t188 = (v7091 >> 0x22)
  t189 = (v7100 >> 0x21)
  t190 = zext<?>(v7109)
  t191 = (v7065 & v7073)
  t192 = concat(0x0, (((~(v7133) & ~(v7137)) == 1) ? 0x1 : 0x0))
  t193 = zext<?>(v7141)
  t194 = zext<?>(v7157)
  t195 = zext<?>(v7166)
  t196 = zext<?>(v7175)
  t197 = (v7176 << 0x22)
  t198 = (v7184 | v7117)
  t199 = (v7198 * v7200)
  t200 = (v7202 - v7191)
  t201 = (v7216 + v7191)
  t202 = (v7200 - v7220)
  t203 = (v7244 - v7220)
  t204 = (v7228 - v7268)
  t205 = (v7268 + v7220)
  t206 = (v7288 - v7220)
  t207 = (v7303 - v7264)
  t208 = (v7359 + v7351)
  t209 = (v7635 * v7637)
  t210 = (v7639 - v7628)
  t211 = (v7651 + v7628)
  t212 = (v7637 - v7655)
  t213 = zext<?>(v7691)
  t214 = zext<?>(v7696)
  t215 = zext<?>(v7704)
  t216 = zext<?>(v7707)
  t217 = zext<?>(v7715)
  t218 = zext<?>(v7724)
  t219 = zext<?>(v7727)
  t220 = zext<?>(v7735)
  t221 = zext<?>(v7744)
  t222 = zext<?>(v7747)
  t223 = zext<?>(v7756)
  t224 = (v7764 >> 0x1e)
  t225 = zext<?>(v7773)
  t226 = zext<?>(v7776)
  t227 = (v7786 >> 0x1d)
  t228 = zext<?>(v7795)
  t229 = concat(0x0, (((~(v7812) & ~(v7816)) == 1) ? 0x1 : 0x0))
  t230 = zext<?>(v7828)
  t231 = zext<?>(v7839)
  t232 = zext<?>(v7848)
  t233 = (v7849 << 0x1e)
  t234 = (v7757 | v7859)
  t235 = zext<?>(v7873)
  t236 = zext<?>(v7881)
  t237 = (v7889 >> 0x3c)
  t238 = (v7898 >> 0x3b)
  t239 = concat(extract<63:8>(v7900), (extract<7:0>(v7900) & 0xc))
  t240 = zext<?>(v7914)
  t241 = zext<?>(v7923)
  t242 = concat(extract<63:8>(v7924), ((v7937 == 1) ? 0x1 : 0x0))
  t243 = concat(0x0, ((((~(v7812) & ~(v7816)) == 1) ? 0x1 : 0x0) & ((v7937 == 1) ? 0x1 : 0x0)))
  t244 = concat(extract<63:8>(v7924), (((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0))
  t245 = concat(extract<63:8>(v7924), ((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) | ((((~(v7812) & ~(v7816)) == 1) ? 0x1 : 0x0) & ((v7937 == 1) ? 0x1 : 0x0))))
  t246 = concat(extract<63:8>(v7924), (((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) | ((((~(v7812) & ~(v7816)) == 1) ? 0x1 : 0x0) & ((v7937 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7900) & 0xc)))
  t247 = (0x48b82 + (v7980 + v7026))
  t248 = concat(extract<63:8>(v7891), (extract<7:0>(v7891) + zext<?>(v7974)))
  t249 = (v8027 & v7866)
  t250 = concat(extract<63:8>(v7891), ((extract<7:0>(v7891) + zext<?>(v7974)) - (((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) | ((((~(v7812) & ~(v7816)) == 1) ? 0x1 : 0x0) & ((v7937 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7900) & 0xc))))
  t251 = concat(extract<63:8>(v7891), (((extract<7:0>(v7891) + zext<?>(v7974)) - (((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) | ((((~(v7812) & ~(v7816)) == 1) ? 0x1 : 0x0) & ((v7937 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7900) & 0xc))) + 0xe))
  t252 = zext<?>(v8053)
  t253 = (v8054 << 0x3c)
  t254 = (v8029 - v7655)
  t255 = (v8063 + v8056)
  t256 = (v8071 - v7687)
  t257 = (v8093 + v7687)
  t258 = (v8177 * v8179)
  t259 = (v8181 - v8170)
  t260 = (v8195 + v8170)
  t261 = (v8179 - v8199)
  t262 = (v8221 - v8199)
  t263 = (v8199 + v8215)
  t264 = (v8228 - v8215)
  t265 = (v8252 + v8244)
  t266 = zext<?>(v8445)
  t267 = zext<?>(v8453)
  t268 = (v8505 * v8507)
  t269 = (v8509 + v8497)
  t270 = (v8497 + v8507)
  t271 = (v8513 - v8143)
  t272 = (v8521 - v8143)
  t273 = (v8537 - v8545)
  t274 = (v8545 + v8162)
  t275 = (v8568 + v8564)
  t276 = (v8677 * v8679)
  t277 = (v8681 - v8658)
  t278 = (v8693 + v8658)
  t279 = (v8705 & v7036)
  t280 = (v8707 + v8707)
  t281 = (v8722 + v7036)
  t282 = (v8724 - v8714)
  t283 = (v8679 - v8697)
  t284 = (v8760 & v8758)
  t285 = (v8732 & v8758)
  t286 = (v8776 >> 0x29)
  t287 = (v7036 >> 0x28)
  t288 = zext<?>(v8792)
  t289 = zext<?>(v8808)
  t290 = (v8734 & v8758)
  t291 = zext<?>(v8832)
  t292 = zext<?>(v8852)
  t293 = (v8853 << 0x29)
  t294 = (v8817 - v8697)
  t295 = (v8868 + v8861)
  t296 = (v8900 - v8898)
  t297 = (v8928 + v8926)
  t298 = (v8898 + v8697)
  t299 = (v8946 - v8697)
  t300 = (v8948 + v2970)
  t301 = (v8964 - v8894)
  t302 = (v9142 * v9144)
  t303 = (v9150 * v9144)
  t304 = (v9156 + v9152)
  t305 = (v9152 - v9166)
  t306 = (v9178 + v9170)
  t307 = (v9200 + v9192)
  t308 = (v9192 - v9210)
  t309 = (v9222 + v9214)
  t310 = (v9244 + v9236)
  t311 = (v9266 + v9258)
  t312 = (v9146 + v3658)
  t313 = (v9280 + v9166)
  t314 = (v9296 + v9210)
  t315 = (v9336 + v9328)
  t316 = (v9338 + v7982)
  t317 = (v9494 * v9492)
  t318 = (v9500 >> 0x20)
  t319 = (v9509 >> 0x3c)
  t320 = (v9502 >> (zext<64>(extract<7:0>(v9511)) & 0x3f))
  t321 = (v9518 ^ v9496)
  t322 = (v9525 * v9492)
  t323 = (v9532 ^ v9436)
  t324 = concat(extract<63:8>(v9430), 0x0)
  t325 = (v9547 * v9536)
  t326 = (v9553 ^ v9436)
  t327 = (v9555 ^ v9549)
  t328 = (v9569 * v9536)
  t329 = (v9575 - v9571)
  t330 = extract<63:56>(v2048)
  t331 = extract<55:48>(v2048)
  t332 = extract<47:40>(v2048)
  t333 = extract<39:32>(v2048)
  t334 = extract<31:24>(v2048)
  t335 = extract<23:16>(v2048)
  t336 = extract<15:8>(v2048)
  t337 = extract<63:56>(v2050)
  t338 = extract<55:48>(v2050)
  t339 = extract<47:40>(v2050)
  t340 = extract<39:32>(v2050)
  t341 = extract<31:24>(v2050)
  t342 = extract<23:16>(v2050)
  t343 = extract<15:8>(v2050)
  t344 = extract<63:56>(v2054)
  t345 = extract<55:48>(v2054)
  t346 = extract<47:40>(v2054)
  t347 = extract<39:32>(v2054)
  t348 = extract<31:24>(v2054)
  t349 = extract<23:16>(v2054)
  t350 = extract<15:8>(v2054)
  t351 = extract<63:56>(v2058)
  t352 = extract<55:48>(v2058)
  t353 = extract<47:40>(v2058)
  t354 = extract<39:32>(v2058)
  t355 = extract<31:24>(v2058)
  t356 = extract<23:16>(v2058)
  t357 = extract<15:8>(v2058)
  t358 = extract<63:56>(v2056)
  t359 = extract<55:48>(v2056)
  t360 = extract<47:40>(v2056)
  t361 = extract<39:32>(v2056)
  t362 = extract<31:24>(v2056)
  t363 = extract<23:16>(v2056)
  t364 = extract<15:8>(v2056)
  t365 = extract<63:56>(v2051)
  t366 = extract<55:48>(v2051)
  t367 = extract<47:40>(v2051)
  t368 = extract<39:32>(v2051)
  t369 = extract<31:24>(v2051)
  t370 = extract<23:16>(v2051)
  t371 = extract<15:8>(v2051)
  t372 = extract<63:56>(v2053)
  t373 = extract<55:48>(v2053)
  t374 = extract<47:40>(v2053)
  t375 = extract<39:32>(v2053)
  t376 = extract<31:24>(v2053)
  t377 = extract<23:16>(v2053)
  t378 = extract<15:8>(v2053)
  t379 = extract<63:56>(v2055)
  t380 = extract<55:48>(v2055)
  t381 = extract<47:40>(v2055)
  t382 = extract<39:32>(v2055)
  t383 = extract<31:24>(v2055)
  t384 = extract<23:16>(v2055)
  t385 = extract<15:8>(v2055)
  t386 = extract<63:56>(v2057)
  t387 = extract<55:48>(v2057)
  t388 = extract<47:40>(v2057)
  t389 = extract<39:32>(v2057)
  t390 = extract<31:24>(v2057)
  t391 = extract<23:16>(v2057)
  t392 = extract<15:8>(v2057)
  t393 = extract<63:56>(v2403)
  t394 = extract<55:48>(v2403)
  t395 = extract<47:40>(v2403)
  t396 = extract<39:32>(v2403)
  t397 = extract<31:24>(v2403)
  t398 = extract<23:16>(v2403)
  t399 = extract<15:8>(v2403)
  t400 = extract<63:56>(v2059)
  t401 = extract<55:48>(v2059)
  t402 = extract<47:40>(v2059)
  t403 = extract<39:32>(v2059)
  t404 = extract<31:24>(v2059)
  t405 = extract<23:16>(v2059)
  t406 = extract<15:8>(v2059)
  t407 = extract<63:56>(v2049)
  t408 = extract<55:48>(v2049)
  t409 = extract<47:40>(v2049)
  t410 = extract<39:32>(v2049)
  t411 = extract<31:24>(v2049)
  t412 = extract<23:16>(v2049)
  t413 = extract<15:8>(v2049)
  t414 = extract<63:56>(v2936)
  t415 = extract<55:48>(v2936)
  t416 = extract<47:40>(v2936)
  t417 = extract<39:32>(v2936)
  t418 = extract<31:24>(v2936)
  t419 = extract<23:16>(v2936)
  t420 = extract<15:8>(v2936)
  t421 = extract<63:56>(v2951)
  t422 = extract<55:48>(v2951)
  t423 = extract<47:40>(v2951)
  t424 = extract<39:32>(v2951)
  t425 = extract<31:24>(v2951)
  t426 = extract<23:16>(v2951)
  t427 = extract<15:8>(v2951)
  t428 = extract<31:0>(v3391)
  t429 = extract<31:0>(v3462)
  t430 = (v3522 - v3529)
  t431 = extract<31:0>(v3565)
  t432 = extract<63:56>(v3606)
  t433 = extract<55:48>(v3606)
  t434 = extract<47:40>(v3606)
  t435 = extract<39:32>(v3606)
  t436 = extract<31:24>(v3606)
  t437 = extract<23:16>(v3606)
  t438 = extract<15:8>(v3606)
  t439 = extract<63:56>(v3619)
  t440 = extract<55:48>(v3619)
  t441 = extract<47:40>(v3619)
  t442 = extract<39:32>(v3619)
  t443 = extract<31:24>(v3619)
  t444 = extract<23:16>(v3619)
  t445 = extract<15:8>(v3619)
  t446 = extract<63:56>(v3645)
  t447 = extract<55:48>(v3645)
  t448 = extract<47:40>(v3645)
  t449 = extract<39:32>(v3645)
  t450 = extract<31:24>(v3645)
  t451 = extract<23:16>(v3645)
  t452 = extract<15:8>(v3645)
  t453 = extract<63:56>(v3671)
  t454 = extract<55:48>(v3671)
  t455 = extract<47:40>(v3671)
  t456 = extract<39:32>(v3671)
  t457 = extract<31:24>(v3671)
  t458 = extract<23:16>(v3671)
  t459 = extract<15:8>(v3671)
  t460 = extract<63:56>(v3684)
  t461 = extract<55:48>(v3684)
  t462 = extract<47:40>(v3684)
  t463 = extract<39:32>(v3684)
  t464 = extract<31:24>(v3684)
  t465 = extract<23:16>(v3684)
  t466 = extract<15:8>(v3684)
  t467 = extract<63:56>(v3697)
  t468 = extract<55:48>(v3697)
  t469 = extract<47:40>(v3697)
  t470 = extract<39:32>(v3697)
  t471 = extract<31:24>(v3697)
  t472 = extract<23:16>(v3697)
  t473 = extract<15:8>(v3697)
  t474 = extract<63:56>(v3441)
  t475 = extract<55:48>(v3441)
  t476 = extract<47:40>(v3441)
  t477 = extract<39:32>(v3441)
  t478 = extract<31:24>(v3441)
  t479 = extract<23:16>(v3441)
  t480 = extract<15:8>(v3441)
  t481 = (v3736 - v3743)
  t482 = extract<31:0>(v3760)
  t483 = extract<31:0>(v3782)
  t484 = (v3762 & extract<31:0>(v3546))
  t485 = extract<31:24>(v3810)
  t486 = extract<23:16>(v3810)
  t487 = extract<15:8>(v3810)
  t488 = (v3836 - v3843)
  t489 = ((v3858 == 1) ? 0x1 : 0x0)
  t490 = extract<31:0>(v3860)
  t491 = extract<31:0>(v3886)
  t492 = extract<31:0>(v3946)
  t493 = extract<31:0>(v3981)
  t494 = (v3985 ^ extract<31:0>(v3925))
  t495 = (0x3fff8000 & extract<31:0>(v4014))
  t496 = (0x7fff & extract<31:0>(v4014))
  t497 = (v4022 >> 0xf)
  t498 = (v3810 & extract<31:0>(v3860))
  t499 = extract<63:56>(v4131)
  t500 = extract<55:48>(v4131)
  t501 = extract<47:40>(v4131)
  t502 = extract<39:32>(v4131)
  t503 = extract<31:24>(v4130)
  t504 = extract<23:16>(v4130)
  t505 = extract<15:8>(v4130)
  t506 = (v3988 ^ 0x2fe11a5)
  t507 = (v4178 + 0x77101eb)
  t508 = extract<31:0>((v4193 + v4188))
  t509 = (v4192 & 0xb2)
  t510 = (v4206 + v4206)
  t511 = (v4203 - v4214)
  t512 = extract<31:0>((0x77101eb + v4179))
  t513 = (v4192 & 0x3ffff)
  t514 = (v4203 & 0x3ffff)
  t515 = (v4310 >> 0x12)
  t516 = extract<31:24>(v4340)
  t517 = extract<23:16>(v4340)
  t518 = extract<15:8>(v4340)
  t519 = extract<7:0>(v4340)
  t520 = (v4340 >> 0x11)
  t521 = extract<31:0>(v4493)
  t522 = extract<63:56>(v4502)
  t523 = extract<55:48>(v4502)
  t524 = extract<47:40>(v4502)
  t525 = extract<39:32>(v4502)
  t526 = extract<31:24>(v4378)
  t527 = extract<23:16>(v4378)
  t528 = extract<15:8>((extract<15:0>(v4378) + zext<?>(v4487)))
  t529 = extract<31:0>((v4478 + (v4502 * 0x2)))
  t530 = (v4225 & 0x3ffff)
  t531 = (v4348 - v4527)
  t532 = (v4348 - 0xb2)
  t533 = extract<31:0>(v4559)
  t534 = (v4567 - extract<31:0>(v4543))
  t535 = (v4576 << 0x12)
  t536 = (v4585 | v4527)
  t537 = extract<31:24>(v4593)
  t538 = extract<23:16>(v4593)
  t539 = extract<15:8>(v4593)
  t540 = extract<7:0>(v4593)
  t541 = extract<31:0>(v4663)
  t542 = (((v4609 & 0x1f) | ((((v4609 >> 0x4) & 0x4) + (v4609 >> 0x5)) << 0x5)) + 0x40)
  t543 = extract<31:0>(v5147)
  t544 = extract<31:0>(v5218)
  t545 = extract<31:0>(v5283)
  t546 = extract<31:0>(v5356)
  t547 = extract<31:0>(v5453)
  t548 = (v5492 - v5499)
  t549 = (extract<31:0>(v5511) & extract<31:0>(v5434))
  t550 = extract<63:56>(v5514)
  t551 = extract<55:48>(v5514)
  t552 = extract<47:40>(v5514)
  t553 = extract<39:32>(v5514)
  t554 = extract<31:24>(v5513)
  t555 = extract<23:16>(v5513)
  t556 = extract<15:8>(v5513)
  t557 = extract<31:0>(v6905)
  t558 = (extract<31:0>(v7102) & 0xfc00b2c)
  t559 = (v7117 - v7084)
  t560 = (extract<31:0>(v7139) | v7109)
  t561 = (v7084 - v7077)
  t562 = (extract<31:0>(v7093) + zext<?>(v7151))
  t563 = (v7157 - v7141)
  t564 = (v7166 + 0x27e00596)
  t565 = extract<31:0>(v7036)
  t566 = (v7691 & 0x3fffffff)
  t567 = (v7704 & 0x148bc4cd)
  t568 = (v7707 + v7707)
  t569 = extract<31:0>((0x348bc4cd + v7036))
  t570 = (v7724 & 0x3fffffff)
  t571 = -(v7715)
  t572 = extract<31:0>((v7036 + v7736))
  t573 = (v7744 + 0x348bc4cd)
  t574 = (v7747 & 0x3fffffff)
  t575 = extract<31:0>(v7766)
  t576 = (v7773 & 0x3fffffff)
  t577 = (extract<31:0>(v7788) & 0x24aebb3f)
  t578 = (v7756 - v7727)
  t579 = (v7727 - v7696)
  t580 = ((extract<31:0>(v7766) + 0x12575d9f) + zext<?>(v7822))
  t581 = (v7828 - v7795)
  t582 = (v7839 - extract<31:0>(v7818))
  t583 = (v7848 & 0x3fffffff)
  t584 = (v7828 & 0x3fffffff)
  t585 = (v7795 + extract<31:0>(v7818))
  t586 = -(v7914)
  t587 = (v7923 & 0x3fffffff)
  t588 = (v7873 - v7881)
  t589 = (v7881 - v7776)
  t590 = extract<63:56>(v7982)
  t591 = extract<55:48>(v7982)
  t592 = extract<47:40>(v7982)
  t593 = extract<39:32>(v7982)
  t594 = extract<31:24>(v7982)
  t595 = extract<23:16>(v7982)
  t596 = extract<15:8>(v7982)
  t597 = extract<63:56>(v7395)
  t598 = extract<55:48>(v7395)
  t599 = extract<47:40>(v7395)
  t600 = extract<39:32>(v7395)
  t601 = extract<31:24>(v7395)
  t602 = extract<23:16>(v7395)
  t603 = extract<15:8>(v7395)
  t604 = (((extract<7:0>(v7891) + zext<?>(v7974)) - (((((~(v7950) & ~(v7954)) == 1) ? 0x1 : 0x0) | ((((~(v7812) & ~(v7816)) == 1) ? 0x1 : 0x0) & ((v7937 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7900) & 0xc))) + 0xe)
  t605 = zext<?>(v8052)
  t606 = extract<63:56>(v8101)
  t607 = extract<55:48>(v8101)
  t608 = extract<47:40>(v8101)
  t609 = extract<39:32>(v8101)
  t610 = extract<31:24>(v8101)
  t611 = extract<23:16>(v8101)
  t612 = extract<15:8>(v8101)
  t613 = extract<63:56>(v8266)
  t614 = extract<55:48>(v8266)
  t615 = extract<47:40>(v8266)
  t616 = extract<39:32>(v8266)
  t617 = extract<31:24>(v8266)
  t618 = extract<23:16>(v8266)
  t619 = extract<15:8>(v8266)
  t620 = (v4501 << 0x12)
  t621 = (v8445 + v4340)
  t622 = extract<63:56>(v8576)
  t623 = extract<55:48>(v8576)
  t624 = extract<47:40>(v8576)
  t625 = extract<39:32>(v8576)
  t626 = extract<31:24>(v8576)
  t627 = extract<23:16>(v8576)
  t628 = extract<15:8>(v8576)
  t629 = (extract<31:0>(v8785) & 0x23eb3b)
  t630 = (v8769 - v8762)
  t631 = (extract<31:0>(v8778) + zext<?>(v8802))
  t632 = (v8769 - v8817)
  t633 = (v8808 - (v8792 + zext<?>(v8826)))
  t634 = (v8832 + 0x51f59d)
  t635 = extract<63:56>(v9022)
  t636 = extract<55:48>(v9022)
  t637 = extract<47:40>(v9022)
  t638 = extract<39:32>(v9022)
  t639 = extract<31:24>(v9022)
  t640 = extract<23:16>(v9022)
  t641 = extract<15:8>(v9022)
  t642 = extract<63:56>(v9400)
  t643 = extract<55:48>(v9400)
  t644 = extract<47:40>(v9400)
  t645 = extract<39:32>(v9400)
  t646 = extract<31:24>(v9400)
  t647 = extract<23:16>(v9400)
  t648 = extract<15:8>(v9400)
  t649 = extract<63:56>(v9430)
  t650 = extract<55:48>(v9430)
  t651 = extract<47:40>(v9430)
  t652 = extract<39:32>(v9430)
  t653 = extract<31:24>(v9430)
  t654 = extract<23:16>(v9430)
  t655 = extract<15:8>(v9430)
  t656 = extract<7:0>(v9571)
  t657 = (0x2 * extract<7:0>(v9571))
  t658 = (0x3 * extract<7:0>(v9571))
  t659 = (0x4 * extract<7:0>(v9571))
  t660 = (0x5 * extract<7:0>(v9571))
  t661 = (0x6 * extract<7:0>(v9571))
  t662 = (0x7 * extract<7:0>(v9571))
  t663 = (0x8 * extract<7:0>(v9571))
  t664 = (0x9 * extract<7:0>(v9571))
  t665 = (0xa * extract<7:0>(v9571))
  t666 = (0xb * extract<7:0>(v9571))
  t667 = (0xc * extract<7:0>(v9571))
  t668 = (0xd * extract<7:0>(v9571))
  t669 = (0xe * extract<7:0>(v9571))
  t670 = (0xf * extract<7:0>(v9571))
  t671 = (0x10 * extract<7:0>(v9571))
  t672 = (0x11 * extract<7:0>(v9571))
  t673 = (0x12 * extract<7:0>(v9571))
  t674 = (0x13 * extract<7:0>(v9571))
  t675 = (0x14 * extract<7:0>(v9571))
  t676 = (0x15 * extract<7:0>(v9571))
  t677 = (0x16 * extract<7:0>(v9571))
  t678 = (0x17 * extract<7:0>(v9571))
  t679 = (0x18 * extract<7:0>(v9571))
  t680 = (0x19 * extract<7:0>(v9571))
  t681 = (0x1a * extract<7:0>(v9571))
  t682 = (0x1b * extract<7:0>(v9571))
  t683 = (0x1c * extract<7:0>(v9571))
  t684 = (0x1d * extract<7:0>(v9571))
  t685 = (0x1e * extract<7:0>(v9571))
  t686 = (0x1f * extract<7:0>(v9571))
  t687 = (0x20 * extract<7:0>(v9571))
  t688 = (0x21 * extract<7:0>(v9571))
  t689 = (0x22 * extract<7:0>(v9571))
  t690 = (0x23 * extract<7:0>(v9571))
  t691 = (0x24 * extract<7:0>(v9571))
  t692 = (0x25 * extract<7:0>(v9571))
  t693 = (0x26 * extract<7:0>(v9571))
  t694 = (0x27 * extract<7:0>(v9571))
  t695 = (0x28 * extract<7:0>(v9571))
  t696 = (0x29 * extract<7:0>(v9571))
  t697 = (0x2a * extract<7:0>(v9571))
  t698 = (0x2b * extract<7:0>(v9571))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14276b04b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1420efcbe: mov rbp, rsp
    rbp = v2770;

    // 0x1420efcc8: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1420efce2: mov r11, rcx
    r11 = v2811;

    // 0x1420efce9: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1420efd41: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x1420efd5a: imul rsi, rdx
    rsi = t1;

    // 0x1420efd5e: mov r8, rsi
    r8 = v2951;

    // 0x1420efd79: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1420efda9: add rbx, r8
    rbx = t2;

    // 0x1420efe73: mov r13, qword ptr [rbp - 0x50]
    r13 = v2951;

    // 0x1420efe77: mov rdi, r13
    rdi = v3374;

    // 0x1420efe7a: xor rdi, rsi
    rdi = t3;

    // 0x1420efe7d: imul rdi, rsi
    rdi = t4;

    // 0x1420efe81: mov rdx, rdi
    rdx = v3385;

    // 0x1420efe84: shr rdx, 0x3c
    rdx = t5;

    // 0x1420efe90: mov r8, rdi
    r8 = v3385;

    // 0x1420efe96: shr r8, cl
    r8 = t6;

    // 0x1420efe99: mov ecx, edx
    rcx = t7;

    // 0x1420efe9b: shr r8, cl
    r8 = t8;

    // 0x1420efe9e: xor r8, rdi
    r8 = t9;

    // 0x1420efea1: imul r8, rsi
    r8 = t10;

    // 0x1420efeaf: mov rdi, r13
    rdi = v3374;

    // 0x1420efeb2: xor rdi, rsi
    rdi = t11;

    // 0x1420efeb5: imul rdi, rsi
    rdi = t12;

    // 0x1420efeb9: mov rdx, rdi
    rdx = v3456;

    // 0x1420efebc: shr rdx, 0x3c
    rdx = t13;

    // 0x1420efec0: mov r11, rdi
    r11 = v3456;

    // 0x1420efec6: shr r11, cl
    r11 = t14;

    // 0x1420efec9: mov ecx, edx
    rcx = t15;

    // 0x1420efecb: shr r11, cl
    r11 = t16;

    // 0x1420efece: xor r11, rdi
    r11 = t17;

    // 0x1420efed1: imul r11, rsi
    r11 = t18;

    // 0x1420efee3: xor r11, r8
    r11 = t19;

    // 0x1420efef5: sete sil
    rsi = t20;

    // 0x1420eff03: mov r11, r13
    r11 = v3374;

    // 0x1420eff06: xor r11, rdi
    r11 = t21;

    // 0x1420eff09: imul r11, rdi
    r11 = t22;

    // 0x1420eff0d: mov rdx, r11
    rdx = v3559;

    // 0x1420eff10: shr rdx, 0x3c
    rdx = t23;

    // 0x1420eff14: mov r14, r11
    r14 = v3559;

    // 0x1420eff1a: shr r14, cl
    r14 = t24;

    // 0x1420eff1d: mov ecx, edx
    rcx = t25;

    // 0x1420eff1f: shr r14, cl
    r14 = t26;

    // 0x1420eff22: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1420eff2d: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1420eff39: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1420eff4e: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1420eff5d: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1420eff6c: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1420eff7b: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1420eff8a: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1420eff9d: xor r14, r11
    r14 = t27;

    // 0x1420effa0: imul r14, rdi
    r14 = t28;

    // 0x1420effab: xor r14, r8
    r14 = t29;

    // 0x1420effbd: sete cl
    rcx = t30;

    // 0x1420effc0: mov ebx, ecx
    rbx = t31;

    // 0x1420effcc: mov rdi, r13
    rdi = v3374;

    // 0x1420effcf: xor rdi, rax
    rdi = t32;

    // 0x1420effd2: imul rdi, rax
    rdi = t33;

    // 0x1420effd6: mov rdx, rdi
    rdx = v3776;

    // 0x1420effd9: shr rdx, 0x3c
    rdx = t34;

    // 0x1420effdd: mov r11, rdi
    r11 = v3776;

    // 0x1420effe3: shr r11, cl
    r11 = t35;

    // 0x1420effe6: mov ecx, edx
    rcx = t36;

    // 0x1420effe8: shr r11, cl
    r11 = t37;

    // 0x1420effeb: and ebx, esi
    rbx = t38;

    // 0x1420efff0: xor r11, rdi
    r11 = t39;

    // 0x1420efff3: imul r11, rax
    r11 = t40;

    // 0x1420efff7: xor r11, r8
    r11 = t41;

    // 0x1420f0009: sete bl
    rbx = t42;

    // 0x1420f001c: mov rdi, r13
    rdi = v3374;

    // 0x1420f001f: xor rdi, rsi
    rdi = t43;

    // 0x1420f0022: imul rdi, rsi
    rdi = t44;

    // 0x1420f0026: mov rdx, rdi
    rdx = v3880;

    // 0x1420f0029: shr rdx, 0x3c
    rdx = t45;

    // 0x1420f002d: mov rax, rdi
    rax = v3880;

    // 0x1420f0037: shr rax, cl
    rax = t46;

    // 0x1420f003a: mov ecx, edx
    rcx = t47;

    // 0x1420f003c: shr rax, cl
    rax = t48;

    // 0x1420f003f: xor rax, rdi
    rax = t49;

    // 0x1420f0042: imul rax, rsi
    rax = t50;

    // 0x1420f0050: mov rdi, r13
    rdi = v3374;

    // 0x1420f0053: xor rdi, rsi
    rdi = t51;

    // 0x1420f0056: imul rdi, rsi
    rdi = t52;

    // 0x1420f005a: mov rdx, rdi
    rdx = v3940;

    // 0x1420f005d: shr rdx, 0x3c
    rdx = t53;

    // 0x1420f0061: mov r11, rdi
    r11 = v3940;

    // 0x1420f0067: shr r11, cl
    r11 = t54;

    // 0x1420f006a: mov ecx, edx
    rcx = t55;

    // 0x1420f006c: shr r11, cl
    r11 = t56;

    // 0x1420f006f: xor r11, rdi
    r11 = t57;

    // 0x1420f0072: imul r11, rsi
    r11 = t58;

    // 0x1420f0076: mov esi, r11d
    rsi = t59;

    // 0x1420f0079: xor esi, eax
    rsi = t60;

    // 0x1420f007b: xor r11, rax
    r11 = t61;

    // 0x1420f0088: xor rcx, r11
    rcx = t62;

    // 0x1420f0095: add rdx, rcx
    rdx = t63;

    // 0x1420f0098: and r10d, edx
    r10 = t64;

    // 0x1420f00a1: and r9d, edx
    r9 = t65;

    // 0x1420f00a4: mov eax, r9d
    rax = t65;

    // 0x1420f00b2: shr r10d, 0xf
    r10 = t66;

    // 0x1420f00b6: mov r11d, r10d
    r11 = t66;

    // 0x1420f00ca: mov r12d, r9d
    r12 = t65;

    // 0x1420f00e2: mov eax, dword ptr [rbp - 0x38]
    rax = t38;

    // 0x1420f00e5: mov edi, eax
    rdi = t38;

    // 0x1420f00e7: and edi, ebx
    rdi = t67;

    // 0x1420f00ed: mov rax, qword ptr [rbp - 0x10]
    rax = v3353;

    // 0x1420f00f1: imul rax, rdi
    rax = t68;

    // 0x1420f00f5: add rax, qword ptr [rbp - 0x28]
    rax = t69;

    // 0x1420f0102: xor esi, 0x2fe11a5
    rsi = t70;

    // 0x1420f0112: lea eax, [rsi + rcx]
    rax = t70;

    // 0x1420f0115: add eax, 0x77101eb
    rax = t71;

    // 0x1420f011a: mov r13d, eax
    r13 = t71;

    // 0x1420f011d: lea ebx, [rax + rdi]
    rbx = t72;

    // 0x1420f0120: and eax, edi
    rax = t73;

    // 0x1420f0122: add eax, eax
    rax = t74;

    // 0x1420f0124: mov r15d, ebx
    r15 = t72;

    // 0x1420f0127: sub ebx, eax
    rbx = t75;

    // 0x1420f012e: shr rdx, 0x1e
    rdx = t76;

    // 0x1420f015a: lea eax, [rsi + 0x77101eb]
    rax = t77;

    // 0x1420f0172: and r13d, r8d
    r13 = t78;

    // 0x1420f0175: and r15d, r8d
    r15 = t79;

    // 0x1420f017b: mov r8, rdi
    r8 = v4188;

    // 0x1420f0189: shr eax, 0x12
    rax = t80;

    // 0x1420f01b7: mov edx, r13d
    rdx = t78;

    // 0x1420f01ba: shr edx, 0x11
    rdx = t81;

    // 0x1420f01c0: adc ax, 0
    rax = t82;

    // 0x1420f01c4: lea edi, [rax + rsi]
    rdi = t83;

    // 0x1420f01cb: lea edx, [rdx + rdi*2]
    rdx = t84;

    // 0x1420f01d5: and ebx, ecx
    rbx = t85;

    // 0x1420f01da: adc dx, 0
    rdx = t86;

    // 0x1420f01e1: adc ax, r9w
    rax = t87;

    // 0x1420f01e5: add eax, esi
    rax = t88;

    // 0x1420f01e7: sub eax, edx
    rax = t89;

    // 0x1420f01e9: shl eax, 0x12
    rax = t90;

    // 0x1420f01ec: or eax, ebx
    rax = t91;

    // 0x1420f01f5: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4163;

    // 0x1420f0207: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2792;

    // 0x1420f020e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3304;

    // 0x1420f0222: mov r15, qword ptr [rbp - 0x68]
    r15 = v4131;

    // 0x1420f0226: imul rcx, r15
    rcx = t92;

    // 0x1420f022a: add rcx, qword ptr [rbp - 0x28]
    rcx = t93;

    // 0x1420f022e: mov r10, qword ptr [rbp - 0x30]
    r10 = v2811;

    // 0x1420f0236: mov al, byte ptr [rcx + r11]
    rax = t94;

    // 0x1420f023a: mov edx, eax
    rdx = t95;

    // 0x1420f023c: shr dl, 5
    rdx = t96;

    // 0x1420f023f: mov ebx, eax
    rbx = t97;

    // 0x1420f0241: shr bl, 4
    rbx = t98;

    // 0x1420f0244: and bl, 4
    rbx = t99;

    // 0x1420f0247: add bl, dl
    rbx = t100;

    // 0x1420f0249: shl bl, 5
    rbx = t101;

    // 0x1420f024c: and al, 0x1f
    rax = t102;

    // 0x1420f024e: or al, bl
    rax = t103;

    // 0x1420f0250: add al, 0x40
    rax = t104;

    // 0x1420f0273: mov r9, rsi
    r9 = v4614;

    // 0x1420f0284: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2988;

    // 0x1420f0294: imul r11, r12
    r11 = v4783;

    // 0x1420f02c2: mov rbx, rsi
    rbx = v4842;

    // 0x1420f0303: imul rdi, r15
    rdi = t105;

    // 0x1420f031b: imul rdx, rbx
    rdx = v4867;

    // 0x1420f0322: add rax, rdi
    rax = t106;

    // 0x1420f032f: add r14, rax
    r14 = v4971;

    // 0x1420f0340: mov r11, r9
    r11 = v4759;

    // 0x1420f0363: imul rdx, rbx
    rdx = v5032;

    // 0x1420f03a2: add rcx, rsi
    rcx = v5097;

    // 0x1420f03b3: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3645;

    // 0x1420f03ba: mov rsi, r15
    rsi = v5130;

    // 0x1420f03bd: xor rsi, rax
    rsi = t107;

    // 0x1420f03c0: imul rsi, rax
    rsi = t108;

    // 0x1420f03c4: mov rdi, rsi
    rdi = v5141;

    // 0x1420f03c7: shr rdi, 0x3c
    rdi = t109;

    // 0x1420f03d4: mov r8, rsi
    r8 = v5141;

    // 0x1420f03d9: shr r8, cl
    r8 = t110;

    // 0x1420f03dc: mov ecx, edi
    rcx = t111;

    // 0x1420f03de: shr r8, cl
    r8 = t112;

    // 0x1420f03e1: xor r8, rsi
    r8 = t113;

    // 0x1420f03ee: mov r14, r15
    r14 = v5130;

    // 0x1420f03f1: mov r9, r15
    r9 = v5130;

    // 0x1420f03f4: xor r14, rbx
    r14 = t114;

    // 0x1420f03f7: imul r14, rbx
    r14 = t115;

    // 0x1420f03fb: mov rdi, r14
    rdi = v5212;

    // 0x1420f03fe: shr rdi, 0x3c
    rdi = t116;

    // 0x1420f0402: mov rsi, r14
    rsi = v5212;

    // 0x1420f0407: shr rsi, cl
    rsi = t117;

    // 0x1420f040a: mov ecx, edi
    rcx = t118;

    // 0x1420f040c: shr rsi, cl
    rsi = t119;

    // 0x1420f040f: imul r8, rax
    r8 = t120;

    // 0x1420f0413: xor rsi, r14
    rsi = t121;

    // 0x1420f0416: imul rsi, rbx
    rsi = t122;

    // 0x1420f041a: xor r8, rsi
    r8 = t123;

    // 0x1420f0427: xor r15, r14
    r15 = t124;

    // 0x1420f042a: imul r15, r14
    r15 = t125;

    // 0x1420f042e: mov rdi, r15
    rdi = v5277;

    // 0x1420f0431: shr rdi, 0x3c
    rdi = t126;

    // 0x1420f0435: mov rbx, r15
    rbx = v5277;

    // 0x1420f043a: shr rbx, cl
    rbx = t127;

    // 0x1420f043d: mov ecx, edi
    rcx = t128;

    // 0x1420f043f: shr rbx, cl
    rbx = t129;

    // 0x1420f044c: add r10, r8
    r10 = t130;

    // 0x1420f044f: xor rbx, r15
    rbx = t131;

    // 0x1420f0452: imul rbx, r14
    rbx = t132;

    // 0x1420f0456: xor rbx, rsi
    rbx = t133;

    // 0x1420f0463: mov r14, r9
    r14 = v5203;

    // 0x1420f0466: xor r14, r8
    r14 = t134;

    // 0x1420f0469: imul r14, r8
    r14 = t135;

    // 0x1420f046d: mov rdi, r14
    rdi = v5350;

    // 0x1420f0470: shr rdi, 0x3c
    rdi = t136;

    // 0x1420f0474: mov r15, r14
    r15 = v5350;

    // 0x1420f0479: shr r15, cl
    r15 = t137;

    // 0x1420f047c: mov ecx, edi
    rcx = t138;

    // 0x1420f047e: shr r15, cl
    r15 = t139;

    // 0x1420f048b: xor rcx, rbx
    rcx = t140;

    // 0x1420f048e: xor r15, r14
    r15 = t141;

    // 0x1420f0491: imul r15, r8
    r15 = t142;

    // 0x1420f0495: xor r15, rsi
    r15 = t143;

    // 0x1420f04a2: xor rdi, r15
    rdi = t144;

    // 0x1420f04a7: or rdi, rcx
    rdi = t145;

    // 0x1420f04aa: sete bl
    rbx = t146;

    // 0x1420f04b7: mov r14, r9
    r14 = v5203;

    // 0x1420f04ba: xor r14, r8
    r14 = t147;

    // 0x1420f04bd: imul r14, r8
    r14 = t148;

    // 0x1420f04c1: mov rdi, r14
    rdi = v5447;

    // 0x1420f04c4: shr rdi, 0x3c
    rdi = t149;

    // 0x1420f04c8: mov r15, r14
    r15 = v5447;

    // 0x1420f04cd: shr r15, cl
    r15 = t150;

    // 0x1420f04d0: mov ecx, edi
    rcx = t151;

    // 0x1420f04d2: shr r15, cl
    r15 = t152;

    // 0x1420f04d5: xor r15, r14
    r15 = t153;

    // 0x1420f04d8: imul r15, r8
    r15 = t154;

    // 0x1420f04dc: xor r15, rsi
    r15 = t155;

    // 0x1420f04f1: sete cl
    rcx = t156;

    // 0x1420f04f4: and ecx, ebx
    rcx = t157;

    // 0x1420f04f6: mov r13, rcx
    r13 = v5514;

    // 0x1420f0507: mov r9, qword ptr [rbp - 0x40]
    r9 = v3632;

    // 0x1420f050b: mov rbx, r9
    rbx = v5536;

    // 0x1420f0515: mov rdi, rbx
    rdi = v5547;

    // 0x1420f0525: mov r8, rbx
    r8 = v5547;

    // 0x1420f052f: shr r8, cl
    r8 = v5581;

    // 0x1420f0543: mov rbx, r9
    rbx = v5536;

    // 0x1420f054d: mov rdi, rbx
    rdi = v5619;

    // 0x1420f0554: mov r14, rbx
    r14 = v5619;

    // 0x1420f0582: mov r14, r9
    r14 = v5536;

    // 0x1420f058c: mov rdi, r14
    rdi = v5690;

    // 0x1420f0593: mov r15, r14
    r15 = v5690;

    // 0x1420f05b7: imul r10, r13
    r10 = t158;

    // 0x1420f05cf: sub r15, r10
    r15 = t159;

    // 0x1420f05d2: imul r15, rdi
    r15 = v5776;

    // 0x1420f05e6: mov r14, r9
    r14 = v5536;

    // 0x1420f05f0: mov rdi, r14
    rdi = v5808;

    // 0x1420f05f7: mov r13, r14
    r13 = v5808;

    // 0x1420f0624: mov rbx, rsi
    rbx = v5883;

    // 0x1420f0638: mov rdi, r9
    rdi = v5896;

    // 0x1420f063f: mov r14, r9
    r14 = v5896;

    // 0x1420f0642: mov rax, r9
    rax = v5896;

    // 0x1420f0655: mov r9, rbx
    r9 = v5933;

    // 0x1420f066d: add r15, r10
    r15 = t160;

    // 0x1420f0670: mov rcx, r14
    rcx = v5964;

    // 0x1420f0673: sub rcx, r15
    rcx = t161;

    // 0x1420f0680: add rax, rcx
    rax = t162;

    // 0x1420f068d: mov r13, qword ptr [rbp - 0x58]
    r13 = v2826;

    // 0x1420f0691: mov rbx, r13
    rbx = v6012;

    // 0x1420f0694: xor rbx, r8
    rbx = v6010;

    // 0x1420f069b: mov rdi, rbx
    rdi = v6023;

    // 0x1420f06ab: mov rsi, rbx
    rsi = v6023;

    // 0x1420f06bc: add rax, r15
    rax = v5982;

    // 0x1420f06d0: mov rbx, r13
    rbx = v6012;

    // 0x1420f06d3: xor rbx, r8
    rbx = v6096;

    // 0x1420f06da: mov rdi, rbx
    rdi = v6107;

    // 0x1420f06e1: mov r15, rbx
    r15 = v6107;

    // 0x1420f070f: mov r8, r13
    r8 = v6012;

    // 0x1420f0712: mov r10, r13
    r10 = v6012;

    // 0x1420f0715: xor r8, rsi
    r8 = v6167;

    // 0x1420f071c: mov rdi, r8
    rdi = v6180;

    // 0x1420f0723: mov r14, r8
    r14 = v6180;

    // 0x1420f074a: mov r13, r11
    r13 = v5004;

    // 0x1420f074d: mov r9, qword ptr [rbp - 0x60]
    r9 = v4844;

    // 0x1420f075e: sub r8, rax
    r8 = t163;

    // 0x1420f0769: imul r8, rsi
    r8 = v6255;

    // 0x1420f077d: mov r11, r10
    r11 = v6171;

    // 0x1420f0780: mov r14, r10
    r14 = v6171;

    // 0x1420f0783: xor r14, rsi
    r14 = v6289;

    // 0x1420f078a: mov rdi, r14
    rdi = v6302;

    // 0x1420f0791: mov r12, r14
    r12 = v6302;

    // 0x1420f07a8: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4983;

    // 0x1420f07ac: mov r10, qword ptr [rbp - 0x18]
    r10 = v5109;

    // 0x1420f07d4: mov r10, rsi
    r10 = v6394;

    // 0x1420f07e1: mov r9, r11
    r9 = v6291;

    // 0x1420f07e4: xor r9, rsi
    r9 = v6398;

    // 0x1420f07eb: mov rdi, r9
    rdi = v6409;

    // 0x1420f07f2: mov r11, r9
    r11 = v6409;

    // 0x1420f0817: mov r10, r11
    r10 = v6473;

    // 0x1420f081a: sub r10, rax
    r10 = t164;

    // 0x1420f081d: sub r10, r8
    r10 = t165;

    // 0x1420f082a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4188;

    // 0x1420f0831: mov r14, r11
    r14 = v6511;

    // 0x1420f083b: mov rdx, r14
    rdx = v6522;

    // 0x1420f0842: mov r9, r14
    r9 = v6522;

    // 0x1420f085e: add rdi, r10
    rdi = t166;

    // 0x1420f086b: mov r10, r11
    r10 = v6511;

    // 0x1420f0875: mov rdx, r10
    rdx = v6578;

    // 0x1420f087c: mov r15, r10
    r15 = v6578;

    // 0x1420f088a: xor r9, r14
    r9 = v6522;

    // 0x1420f0891: xor r15, r10
    r15 = v6578;

    // 0x1420f08a5: mov r14, r11
    r14 = v6511;

    // 0x1420f08af: mov rdx, r14
    rdx = v6651;

    // 0x1420f08b6: mov r10, r14
    r10 = v6651;

    // 0x1420f08d1: xor r10, r14
    r10 = v6651;

    // 0x1420f08e5: mov rcx, r11
    rcx = v6511;

    // 0x1420f08ef: mov rdx, rcx
    rdx = v6722;

    // 0x1420f08f6: mov r14, rcx
    r14 = v6722;

    // 0x1420f08f9: mov r11, rcx
    r11 = v6722;

    // 0x1420f0917: xor r14, r11
    r14 = v6737;

    // 0x1420f092e: mov r15, qword ptr [rbp - 0x10]
    r15 = v6444;

    // 0x1420f0936: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2811;

    // 0x1420f093f: lea r14, [r8 + rdi]
    r14 = v6276;

    // 0x1420f0943: add r14, rax
    r14 = t167;

    // 0x1420f0950: sub r9, r14
    r9 = t168;

    // 0x1420f096a: mov rcx, rsi
    rcx = v6806;

    // 0x1420f0982: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2951;

    // 0x1420f0986: xor rcx, rsi
    rcx = t169;

    // 0x1420f0989: imul rcx, rsi
    rcx = t170;

    // 0x1420f098d: mov rdx, rcx
    rdx = v6899;

    // 0x1420f0990: shr rdx, 0x3c
    rdx = t171;

    // 0x1420f0994: mov r10, rcx
    r10 = v6899;

    // 0x1420f0997: mov r11, rcx
    r11 = v6899;

    // 0x1420f099d: shr r10, cl
    r10 = t172;

    // 0x1420f09a0: mov ecx, edx
    rcx = t173;

    // 0x1420f09a2: shr r10, cl
    r10 = t174;

    // 0x1420f09a5: xor r10, r11
    r10 = t175;

    // 0x1420f09a8: imul r10, rsi
    r10 = t176;

    // 0x1420f09ac: xor r10, qword ptr [rbp - 0xd0]
    r10 = t177;

    // 0x1420f09b3: sub r10, rax
    r10 = t178;

    // 0x1420f09b6: sub r10, r8
    r10 = t179;

    // 0x1420f09b9: sub r10, rdi
    r10 = v6961;

    // 0x1420f09bc: sub r10, r9
    r10 = v6969;

    // 0x1420f09c9: add rax, r10
    rax = t180;

    // 0x1420f09cc: add r14, qword ptr [rbp - 0xb8]
    r14 = t181;

    // 0x1420f09d3: add r14, r9
    r14 = v6995;

    // 0x1420f09de: add r14, rax
    r14 = v7003;

    // 0x1420f09eb: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3645;

    // 0x1420f09f2: mov rcx, r11
    rcx = v7036;

    // 0x1420f09f5: and rcx, rax
    rcx = t182;

    // 0x1420f09f8: add rcx, rcx
    rcx = t183;

    // 0x1420f09fb: add rax, r11
    rax = t184;

    // 0x1420f09fe: mov rdx, rax
    rdx = v7055;

    // 0x1420f0a01: sub rax, rcx
    rax = t185;

    // 0x1420f0a0e: mov rsi, r11
    rsi = v7036;

    // 0x1420f0a11: and rsi, r8
    rsi = t186;

    // 0x1420f0a14: and rdx, r8
    rdx = t187;

    // 0x1420f0a17: mov rcx, r11
    rcx = v7036;

    // 0x1420f0a1a: shr rcx, 0x22
    rcx = t188;

    // 0x1420f0a1e: mov rdi, r11
    rdi = v7036;

    // 0x1420f0a21: shr rdi, 0x21
    rdi = t189;

    // 0x1420f0a25: and edi, 0xfc00b2c
    rdi = t190;

    // 0x1420f0a2b: and rax, r8
    rax = t191;

    // 0x1420f0a34: seta r8b
    r8 = t192;

    // 0x1420f0a38: or r8d, edi
    r8 = t193;

    // 0x1420f0a3e: adc ecx, 0
    rcx = t194;

    // 0x1420f0a41: sub ecx, r8d
    rcx = t195;

    // 0x1420f0a44: add ecx, 0x27e00596
    rcx = t196;

    // 0x1420f0a4a: shl rcx, 0x22
    rcx = t197;

    // 0x1420f0a4e: or rcx, rax
    rcx = t198;

    // 0x1420f0a5b: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3606;

    // 0x1420f0a62: imul rax, rdi
    rax = t199;

    // 0x1420f0a66: sub rax, rcx
    rax = t200;

    // 0x1420f0a69: mov r8, qword ptr [rbp - 0x48]
    r8 = v5756;

    // 0x1420f0a6d: imul rax, r8
    rax = v7206;

    // 0x1420f0a71: add rax, rcx
    rax = t201;

    // 0x1420f0a74: sub rdi, rax
    rdi = t202;

    // 0x1420f0a77: mov r10, qword ptr [rbp - 0x40]
    r10 = v5933;

    // 0x1420f0a7b: mov rcx, r10
    rcx = v7236;

    // 0x1420f0a82: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3684;

    // 0x1420f0a89: sub rdx, rax
    rdx = t203;

    // 0x1420f0a8c: sub rdx, rcx
    rdx = v7246;

    // 0x1420f0a8f: mov r12, qword ptr [rbp - 0x28]
    r12 = v6263;

    // 0x1420f0a93: imul rdx, r12
    rdx = v7254;

    // 0x1420f0a97: lea r9, [rcx + rdx]
    r9 = v7264;

    // 0x1420f0a9b: sub rdi, r9
    rdi = t204;

    // 0x1420f0a9e: add r9, rax
    r9 = t205;

    // 0x1420f0aaf: sub rsi, rax
    rsi = t206;

    // 0x1420f0ab2: sub rsi, rcx
    rsi = v7295;

    // 0x1420f0ab5: sub rsi, rdx
    rsi = t207;

    // 0x1420f0ab8: or r15, r13
    r15 = v6837;

    // 0x1420f0abf: mov rax, rdi
    rax = v7270;

    // 0x1420f0ac6: add r9, rax
    r9 = v7278;

    // 0x1420f0ac9: sub rsi, rax
    rsi = v7311;

    // 0x1420f0ad6: add r15, rsi
    r15 = t208;

    // 0x1420f0add: mov r13, qword ptr [rbp - 0x58]
    r13 = v2826;

    // 0x1420f0ae1: mov rdi, r13
    rdi = v7373;

    // 0x1420f0af2: mov rax, rdi
    rax = v7377;

    // 0x1420f0af8: mov rcx, rax
    rcx = v7388;

    // 0x1420f0afb: add r15, r9
    r15 = v7343;

    // 0x1420f0b10: mov rdx, r13
    rdx = v7373;

    // 0x1420f0b2c: add rax, rcx
    rax = v7393;

    // 0x1420f0b3b: lea rcx, [rax + rdi]
    rcx = v7474;

    // 0x1420f0b42: add rdi, rdi
    rdi = v7478;

    // 0x1420f0b45: mov rsi, rcx
    rsi = v7476;

    // 0x1420f0b48: sub rcx, rdi
    rcx = v7476;

    // 0x1420f0b4e: mov r9, rax
    r9 = v7458;

    // 0x1420f0b58: mov rdx, rax
    rdx = v7458;

    // 0x1420f0ba4: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v3619;

    // 0x1420f0bab: imul rdi, rbx
    rdi = t209;

    // 0x1420f0baf: sub rdi, r9
    rdi = t210;

    // 0x1420f0bb2: imul rdi, r8
    rdi = v7643;

    // 0x1420f0bb6: add rdi, r9
    rdi = t211;

    // 0x1420f0bb9: mov r8, r12
    r8 = v7262;

    // 0x1420f0bbc: or r8, r10
    r8 = v7663;

    // 0x1420f0bbf: or r8, qword ptr [rbp - 0x30]
    r8 = v7665;

    // 0x1420f0bc3: sub rbx, rdi
    rbx = t212;

    // 0x1420f0bc6: imul rbx, r8
    rbx = v7679;

    // 0x1420f0bca: mov edx, r11d
    rdx = t213;

    // 0x1420f0bd3: and edx, r10d
    rdx = t214;

    // 0x1420f0bd6: mov eax, r11d
    rax = t215;

    // 0x1420f0bd9: and eax, 0x148bc4cd
    rax = t216;

    // 0x1420f0bde: add eax, eax
    rax = t217;

    // 0x1420f0be0: lea r13d, [r11 + 0x348bc4cd]
    r13 = t218;

    // 0x1420f0be7: and r13d, r10d
    r13 = t219;

    // 0x1420f0bea: neg eax
    rax = t220;

    // 0x1420f0bec: lea r9d, [r11 + rax]
    r9 = t221;

    // 0x1420f0bf0: add r9d, 0x348bc4cd
    r9 = t222;

    // 0x1420f0bf7: and r9d, r10d
    r9 = t223;

    // 0x1420f0bfa: mov rcx, r11
    rcx = v7036;

    // 0x1420f0bfd: shr rcx, 0x1e
    rcx = t224;

    // 0x1420f0c01: mov esi, ecx
    rsi = t225;

    // 0x1420f0c03: and esi, r10d
    rsi = t226;

    // 0x1420f0c0b: mov r12, r11
    r12 = v7036;

    // 0x1420f0c0e: shr r12, 0x1d
    r12 = t227;

    // 0x1420f0c12: and r12d, 0x24aebb3f
    r12 = t228;

    // 0x1420f0c1f: seta r10b
    r10 = t229;

    // 0x1420f0c26: adc ecx, 0x12575d9f
    rcx = t230;

    // 0x1420f0c2c: mov r13d, ecx
    r13 = t230;

    // 0x1420f0c2f: sub r13d, r12d
    r13 = t231;

    // 0x1420f0c32: sub r13d, r10d
    r13 = t232;

    // 0x1420f0c35: mov edx, r13d
    rdx = t232;

    // 0x1420f0c38: shl r13, 0x1e
    r13 = t233;

    // 0x1420f0c3c: or r9, r13
    r9 = t234;

    // 0x1420f0c3f: and edx, eax
    rdx = t235;

    // 0x1420f0c41: and ecx, eax
    rcx = t236;

    // 0x1420f0c43: mov r13, r11
    r13 = v7036;

    // 0x1420f0c46: shr r13, 0x3c
    r13 = t237;

    // 0x1420f0c4a: mov rax, r11
    rax = v7036;

    // 0x1420f0c4d: shr rax, 0x3b
    rax = t238;

    // 0x1420f0c51: and al, 0xc
    rax = t239;

    // 0x1420f0c53: add r12d, r10d
    r12 = t240;

    // 0x1420f0c56: neg r12d
    r12 = t241;

    // 0x1420f0c60: sete r12b
    r12 = t242;

    // 0x1420f0c64: and r10b, r12b
    r10 = t243;

    // 0x1420f0c69: seta r12b
    r12 = t244;

    // 0x1420f0c6d: or r12b, r10b
    r12 = t245;

    // 0x1420f0c70: or r12b, al
    r12 = t246;

    // 0x1420f0c7f: lea rcx, [rax + r14 + 0x48b82]
    rcx = t247;

    // 0x1420f0c8b: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2673;

    // 0x1420f0c99: adc r13b, 0
    r13 = t248;

    // 0x1420f0ca7: and rcx, r9
    rcx = t249;

    // 0x1420f0caa: sub r13b, r12b
    r13 = t250;

    // 0x1420f0cad: add r13b, 0xe
    r13 = t251;

    // 0x1420f0cb1: movzx esi, r13b
    rsi = t252;

    // 0x1420f0cb5: shl rsi, 0x3c
    rsi = t253;

    // 0x1420f0cb9: sub rcx, rdi
    rcx = t254;

    // 0x1420f0cbc: add rcx, rsi
    rcx = t255;

    // 0x1420f0cbf: sub rcx, rbx
    rcx = t256;

    // 0x1420f0cc2: mov rax, qword ptr [rbp - 0x38]
    rax = v6881;

    // 0x1420f0cca: add rcx, rdi
    rcx = v7655;

    // 0x1420f0ccd: add rcx, rbx
    rcx = t257;

    // 0x1420f0cde: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2792;

    // 0x1420f0d09: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2988;

    // 0x1420f0d23: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3671;

    // 0x1420f0d2a: imul rcx, r9
    rcx = t258;

    // 0x1420f0d2e: sub rcx, rsi
    rcx = t259;

    // 0x1420f0d31: mov r13, qword ptr [rbp - 0x48]
    r13 = v5756;

    // 0x1420f0d35: imul rcx, r13
    rcx = v8185;

    // 0x1420f0d39: add rcx, rsi
    rcx = t260;

    // 0x1420f0d3c: sub r9, rcx
    r9 = t261;

    // 0x1420f0d3f: imul r9, r8
    r9 = v8207;

    // 0x1420f0d50: sub rsi, rcx
    rsi = t262;

    // 0x1420f0d53: add rcx, r9
    rcx = t263;

    // 0x1420f0d56: sub rsi, r9
    rsi = t264;

    // 0x1420f0d63: add r9, rsi
    r9 = t265;

    // 0x1420f0d6a: add r9, rcx
    r9 = v8236;

    // 0x1420f0d7e: mov r15, qword ptr [rbp - 0x88]
    r15 = v3658;

    // 0x1420f0d89: mov r10, qword ptr [rbp - 0x58]
    r10 = v2826;

    // 0x1420f0d8d: sub rsi, r10
    rsi = v8289;

    // 0x1420f0db7: imul rcx, r13
    rcx = v8305;

    // 0x1420f0dbb: mov rax, r13
    rax = v8193;

    // 0x1420f0dbe: mov rsi, r10
    rsi = v8293;

    // 0x1420f0dc1: add rsi, rcx
    rsi = v8332;

    // 0x1420f0dc4: mov r10, r15
    r10 = v8287;

    // 0x1420f0dcd: mov r15, qword ptr [rbp - 0x40]
    r15 = v5933;

    // 0x1420f0dd5: add rsi, r9
    rsi = v8340;

    // 0x1420f0dd8: add r9, rcx
    r9 = v8332;

    // 0x1420f0ddb: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6444;

    // 0x1420f0ddf: or rcx, qword ptr [rbp - 0x28]
    rcx = v6263;

    // 0x1420f0de6: imul r9, rcx
    r9 = v8397;

    // 0x1420f0dff: sub rcx, r9
    rcx = v8419;

    // 0x1420f0e07: add rcx, r9
    rcx = v8409;

    // 0x1420f0e0a: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4502;

    // 0x1420f0e0e: shl esi, 0x12
    rsi = t266;

    // 0x1420f0e11: add esi, dword ptr [rbp - 0x1c]
    rsi = t267;

    // 0x1420f0e14: sub rsi, rcx
    rsi = v8454;

    // 0x1420f0e17: mov r13, qword ptr [rbp - 0x38]
    r13 = v6881;

    // 0x1420f0e1f: add rsi, rcx
    rsi = v8435;

    // 0x1420f0e40: mov r9, qword ptr [rbp - 0xb0]
    r9 = v3684;

    // 0x1420f0e47: imul rsi, r9
    rsi = t268;

    // 0x1420f0e4b: add rsi, rcx
    rsi = t269;

    // 0x1420f0e4e: add rcx, r9
    rcx = t270;

    // 0x1420f0e51: sub rsi, r14
    rsi = t271;

    // 0x1420f0e54: sub rcx, r14
    rcx = t272;

    // 0x1420f0e57: imul rsi, rax
    rsi = v8529;

    // 0x1420f0e5b: sub rcx, rsi
    rcx = t273;

    // 0x1420f0e5e: or r8, r13
    r8 = v7672;

    // 0x1420f0e61: imul r8, rcx
    r8 = v8549;

    // 0x1420f0e65: add rsi, rdi
    rsi = t274;

    // 0x1420f0e68: add rsi, r8
    rsi = t275;

    // 0x1420f0e7e: or r9, qword ptr [rbp - 0x70]
    r9 = v4812;

    // 0x1420f0e82: or r9, qword ptr [rbp - 0x30]
    r9 = v7319;

    // 0x1420f0e89: mov r8, qword ptr [rbp - 0xf8]
    r8 = v3697;

    // 0x1420f0e90: sub r8, rsi
    r8 = v8624;

    // 0x1420f0e93: or r9, r13
    r9 = v8470;

    // 0x1420f0e96: mov rcx, rbx
    rcx = v8122;

    // 0x1420f0ea6: add r9, rsi
    r9 = v8622;

    // 0x1420f0eb3: mov r12, qword ptr [rbp - 0x108]
    r12 = v2936;

    // 0x1420f0eba: imul rcx, r12
    rcx = t276;

    // 0x1420f0ebe: sub rcx, rdi
    rcx = t277;

    // 0x1420f0ec1: imul rcx, rax
    rcx = v8685;

    // 0x1420f0ec5: add rcx, rdi
    rcx = t278;

    // 0x1420f0ed2: and rsi, r11
    rsi = t279;

    // 0x1420f0ed5: add rsi, rsi
    rsi = t280;

    // 0x1420f0ee2: add rdi, r11
    rdi = t281;

    // 0x1420f0ee5: mov r10, rdi
    r10 = v8724;

    // 0x1420f0ee8: sub rdi, rsi
    rdi = t282;

    // 0x1420f0eeb: sub r12, rcx
    r12 = t283;

    // 0x1420f0eee: mov rbx, r15
    rbx = v8366;

    // 0x1420f0ef1: mov r8, r15
    r8 = v8366;

    // 0x1420f0f02: mov r14, r11
    r14 = v7036;

    // 0x1420f0f05: and r14, rsi
    r14 = t284;

    // 0x1420f0f08: and r10, rsi
    r10 = t285;

    // 0x1420f0f0b: mov r15, r11
    r15 = v7036;

    // 0x1420f0f0e: shr r15, 0x29
    r15 = t286;

    // 0x1420f0f12: shr r11, 0x28
    r11 = t287;

    // 0x1420f0f16: and r11d, 0x23eb3b
    r11 = t288;

    // 0x1420f0f20: adc r15d, 0
    r15 = t289;

    // 0x1420f0f24: and rdi, rsi
    rdi = t290;

    // 0x1420f0f2a: sbb r15d, r11d
    r15 = t291;

    // 0x1420f0f34: add r15d, 0x51f59d
    r15 = t292;

    // 0x1420f0f3b: shl r15, 0x29
    r15 = t293;

    // 0x1420f0f3f: sub rdi, rcx
    rdi = t294;

    // 0x1420f0f42: add rdi, r15
    rdi = t295;

    // 0x1420f0f45: sub rdi, r8
    rdi = v8876;

    // 0x1420f0f48: mov r11, qword ptr [rbp - 0x28]
    r11 = v6263;

    // 0x1420f0f4c: imul rdi, r11
    rdi = v8884;

    // 0x1420f0f50: lea r9, [r8 + rdi]
    r9 = v8894;

    // 0x1420f0f54: mov r10, r12
    r10 = v8742;

    // 0x1420f0f57: sub r10, r9
    r10 = t296;

    // 0x1420f0f5a: mov rsi, r10
    rsi = v8902;

    // 0x1420f0f5d: mov r15, qword ptr [rbp - 0x10]
    r15 = v6444;

    // 0x1420f0f65: sub r10, rsi
    r10 = v8902;

    // 0x1420f0f68: mov r14, r10
    r14 = v8918;

    // 0x1420f0f75: add r10, r14
    r10 = t297;

    // 0x1420f0f78: add r9, rcx
    r9 = t298;

    // 0x1420f0f7b: mov r14, qword ptr [rbp - 0x110]
    r14 = v2992;

    // 0x1420f0f82: sub r14, rcx
    r14 = t299;

    // 0x1420f0f85: add r14, qword ptr [rbp - 0x118]
    r14 = t300;

    // 0x1420f0f8c: sub r14, r8
    r14 = v8956;

    // 0x1420f0f8f: sub r14, rdi
    r14 = t301;

    // 0x1420f0f92: add r9, rsi
    r9 = v8938;

    // 0x1420f0f95: sub r14, rsi
    r14 = v8972;

    // 0x1420f0f98: mov r8, qword ptr [rbp - 0x18]
    r8 = v6837;

    // 0x1420f0fa0: add r9, r10
    r9 = v8980;

    // 0x1420f0fa3: sub r14, r10
    r14 = v8988;

    // 0x1420f0faa: add r14, r9
    r14 = v9002;

    // 0x1420f0fc9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v6473;

    // 0x1420f0fcd: sub rdi, rcx
    rdi = v9055;

    // 0x1420f0fe1: add rsi, rcx
    rsi = v9051;

    // 0x1420f0fee: sub rcx, rsi
    rcx = v9087;

    // 0x1420f0ff1: add rsi, qword ptr [rbp - 0xb8]
    rsi = v3593;

    // 0x1420f1009: mov r14, r8
    r14 = v8996;

    // 0x1420f100c: add rdi, rcx
    rdi = v9107;

    // 0x1420f1016: mov r12, rdx
    r12 = v7995;

    // 0x1420f1023: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5514;

    // 0x1420f1027: imul rcx, rsi
    rcx = t302;

    // 0x1420f1035: imul r8, rsi
    r8 = t303;

    // 0x1420f1043: add rdi, r8
    rdi = t304;

    // 0x1420f1046: imul rdi, rax
    rdi = v9158;

    // 0x1420f104a: sub r8, rdi
    r8 = t305;

    // 0x1420f1057: add r9, r8
    r9 = t306;

    // 0x1420f105e: sub r8, r9
    r8 = v9170;

    // 0x1420f106b: add rsi, r8
    rsi = t307;

    // 0x1420f106e: imul rsi, r11
    rsi = v9202;

    // 0x1420f1072: sub r8, rsi
    r8 = t308;

    // 0x1420f107f: add r10, r8
    r10 = t309;

    // 0x1420f1086: sub r8, r10
    r8 = v9214;

    // 0x1420f1093: add rax, r8
    rax = t310;

    // 0x1420f109a: sub r8, rax
    r8 = v9236;

    // 0x1420f10a7: add r11, r8
    r11 = t311;

    // 0x1420f10ae: add rcx, qword ptr [rbp - 0x88]
    rcx = t312;

    // 0x1420f10b5: add rcx, rdi
    rcx = t313;

    // 0x1420f10b8: add rcx, r9
    rcx = v9288;

    // 0x1420f10bb: add rcx, rsi
    rcx = t314;

    // 0x1420f10be: add rcx, r10
    rcx = v9304;

    // 0x1420f10c1: add rcx, rax
    rcx = v9312;

    // 0x1420f10c4: add rcx, r11
    rcx = v9320;

    // 0x1420f10d1: add rdx, rcx
    rdx = t315;

    // 0x1420f10d4: add rdx, qword ptr [rbp - 0x50]
    rdx = t316;

    // 0x1420f10df: pop rbp
    rbp = v2057;

    // 0x14044c437: mov rsp, r12
    rsp = v9140;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7395;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8101;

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
    r9 = v8266;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8476;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8576;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8669;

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
    rdx = v9022;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140023664: mov rax, rcx
    rax = v9380;

    // 0x140023667: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x140023671: mov r9, rdx
    r9 = v9436;

    // 0x140023674: imul r9, r8
    r9 = t317;

    // 0x140023678: mov r10, r9
    r10 = v9496;

    // 0x14002367b: shr r10, 0x20
    r10 = t318;

    // 0x14002367f: mov rcx, r9
    rcx = v9496;

    // 0x140023682: shr rcx, 0x3c
    rcx = t319;

    // 0x140023686: shr r10, cl
    r10 = t320;

    // 0x140023689: xor r10, r9
    r10 = t321;

    // 0x14002368c: imul r10, r8
    r10 = t322;

    // 0x140023690: xor r10, rdx
    r10 = t323;

    // 0x140023693: mov bl, byte ptr [rax + 8]
    rbx = t324;

    // 0x140023696: mov rsi, qword ptr gs:[0x188]
    rsi = 0x0;

    // 0x1400236a9: imul rax, r10
    rax = t325;

    // 0x1400236b7: xor rcx, rdx
    rcx = t326;

    // 0x1400236ba: xor rcx, rax
    rcx = t327;

    // 0x1400236c7: imul rax, r10
    rax = t328;

    // 0x1400236d2: sub rdx, rax
    rdx = t329;

    // 0x1400236d5: call rdx
    rsp = 0x7fff001fefb8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t330;
    *(uint8_t*)0x7fff001fee4e = t331;
    *(uint8_t*)0x7fff001fee4d = t332;
    *(uint8_t*)0x7fff001fee4c = t333;
    *(uint8_t*)0x7fff001fee4b = t334;
    *(uint8_t*)0x7fff001fee4a = t335;
    *(uint8_t*)0x7fff001fee49 = t336;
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
    *(uint8_t*)0x7fff001fee77 = t337;
    *(uint8_t*)0x7fff001fee76 = t338;
    *(uint8_t*)0x7fff001fee75 = t339;
    *(uint8_t*)0x7fff001fee74 = t340;
    *(uint8_t*)0x7fff001fee73 = t341;
    *(uint8_t*)0x7fff001fee72 = t342;
    *(uint8_t*)0x7fff001fee71 = t343;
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
    *(uint8_t*)0x7fff001fee97 = t344;
    *(uint8_t*)0x7fff001fee96 = t345;
    *(uint8_t*)0x7fff001fee95 = t346;
    *(uint8_t*)0x7fff001fee94 = t347;
    *(uint8_t*)0x7fff001fee93 = t348;
    *(uint8_t*)0x7fff001fee92 = t349;
    *(uint8_t*)0x7fff001fee91 = t350;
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
    *(uint8_t*)0x7fff001feecf = t351;
    *(uint8_t*)0x7fff001feece = t352;
    *(uint8_t*)0x7fff001feecd = t353;
    *(uint8_t*)0x7fff001feecc = t354;
    *(uint8_t*)0x7fff001feecb = t355;
    *(uint8_t*)0x7fff001feeca = t356;
    *(uint8_t*)0x7fff001feec9 = t357;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t358;
    *(uint8_t*)0x7fff001fee26 = t359;
    *(uint8_t*)0x7fff001fee25 = t360;
    *(uint8_t*)0x7fff001fee24 = t361;
    *(uint8_t*)0x7fff001fee23 = t362;
    *(uint8_t*)0x7fff001fee22 = t363;
    *(uint8_t*)0x7fff001fee21 = t364;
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
    *(uint8_t*)0x7fff001fef2f = t365;
    *(uint8_t*)0x7fff001fef2e = t366;
    *(uint8_t*)0x7fff001fef2d = t367;
    *(uint8_t*)0x7fff001fef2c = t368;
    *(uint8_t*)0x7fff001fef2b = t369;
    *(uint8_t*)0x7fff001fef2a = t370;
    *(uint8_t*)0x7fff001fef29 = t371;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t372;
    *(uint8_t*)0x7fff001fef3e = t373;
    *(uint8_t*)0x7fff001fef3d = t374;
    *(uint8_t*)0x7fff001fef3c = t375;
    *(uint8_t*)0x7fff001fef3b = t376;
    *(uint8_t*)0x7fff001fef3a = t377;
    *(uint8_t*)0x7fff001fef39 = t378;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t379;
    *(uint8_t*)0x7fff001fef46 = t380;
    *(uint8_t*)0x7fff001fef45 = t381;
    *(uint8_t*)0x7fff001fef44 = t382;
    *(uint8_t*)0x7fff001fef43 = t383;
    *(uint8_t*)0x7fff001fef42 = t384;
    *(uint8_t*)0x7fff001fef41 = t385;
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
    *(uint8_t*)0x7fff001fef67 = t386;
    *(uint8_t*)0x7fff001fef66 = t387;
    *(uint8_t*)0x7fff001fef65 = t388;
    *(uint8_t*)0x7fff001fef64 = t389;
    *(uint8_t*)0x7fff001fef63 = t390;
    *(uint8_t*)0x7fff001fef62 = t391;
    *(uint8_t*)0x7fff001fef61 = t392;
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
    *(uint8_t*)0x7fff001fef97 = t393;
    *(uint8_t*)0x7fff001fef96 = t394;
    *(uint8_t*)0x7fff001fef95 = t395;
    *(uint8_t*)0x7fff001fef94 = t396;
    *(uint8_t*)0x7fff001fef93 = t397;
    *(uint8_t*)0x7fff001fef92 = t398;
    *(uint8_t*)0x7fff001fef91 = t399;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t400;
    *(uint8_t*)0x7fff001fef9e = t401;
    *(uint8_t*)0x7fff001fef9d = t402;
    *(uint8_t*)0x7fff001fef9c = t403;
    *(uint8_t*)0x7fff001fef9b = t404;
    *(uint8_t*)0x7fff001fef9a = t405;
    *(uint8_t*)0x7fff001fef99 = t406;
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
    *(uint8_t*)0x7fff001fefb7 = t407;
    *(uint8_t*)0x7fff001fefb6 = t408;
    *(uint8_t*)0x7fff001fefb5 = t409;
    *(uint8_t*)0x7fff001fefb4 = t410;
    *(uint8_t*)0x7fff001fefb3 = t411;
    *(uint8_t*)0x7fff001fefb2 = t412;
    *(uint8_t*)0x7fff001fefb1 = t413;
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

    // 0x1403f270d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14276b05c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14276b06d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1420efcbd: push rbp
    *(uint8_t*)0x7fff001fee37 = t386;
    *(uint8_t*)0x7fff001fee36 = t387;
    *(uint8_t*)0x7fff001fee35 = t388;
    *(uint8_t*)0x7fff001fee34 = t389;
    *(uint8_t*)0x7fff001fee33 = t390;
    *(uint8_t*)0x7fff001fee32 = t391;
    *(uint8_t*)0x7fff001fee31 = t392;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1420efcdc: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd514b00fb76ea386;

    // 0x1420efce5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v2811;

    // 0x1420efcf1: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v2826;

    // 0x1420efd1f: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1420efd29: mov dword ptr [rbp - 0x18], r9d
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1420efd49: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t414;
    *(uint8_t*)0x7fff001fed2e = t415;
    *(uint8_t*)0x7fff001fed2d = t416;
    *(uint8_t*)0x7fff001fed2c = t417;
    *(uint8_t*)0x7fff001fed2b = t418;
    *(uint8_t*)0x7fff001fed2a = t419;
    *(uint8_t*)0x7fff001fed29 = t420;
    *(uint64_t*)0x7fff001fed28 = v2936;

    // 0x1420efd61: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t421;
    *(uint8_t*)0x7fff001fede6 = t422;
    *(uint8_t*)0x7fff001fede5 = t423;
    *(uint8_t*)0x7fff001fede4 = t424;
    *(uint8_t*)0x7fff001fede3 = t425;
    *(uint8_t*)0x7fff001fede2 = t426;
    *(uint8_t*)0x7fff001fede1 = t427;
    *(uint64_t*)0x7fff001fede0 = v2951;

    // 0x1420efd72: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x92;
    *(uint8_t*)0x7fff001fed1e = 0x98;
    *(uint8_t*)0x7fff001fed1d = 0x9e;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0xf5;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xc;
    *(uint64_t*)0x7fff001fed18 = v2970;

    // 0x1420efd8e: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2988;

    // 0x1420efd95: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = 0x2b;
    *(uint8_t*)0x7fff001fed26 = 0x47;
    *(uint8_t*)0x7fff001fed25 = 0xf5;
    *(uint8_t*)0x7fff001fed24 = 0x30;
    *(uint8_t*)0x7fff001fed23 = 0xb1;
    *(uint8_t*)0x7fff001fed22 = 0x6f;
    *(uint8_t*)0x7fff001fed21 = 0x8d;
    *(uint64_t*)0x7fff001fed20 = v2992;

    // 0x1420efdf8: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420efe04: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420efe10: cmp edx, esi
    *(bytes<0>*)<sym> = 0x2b73d;

    // 0x1420efe24: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xb5;
    *(uint8_t*)0x7fff001fed32 = 0xb2;
    *(uint8_t*)0x7fff001fed31 = 0xb7;
    *(uint64_t*)0x7fff001fed30 = v3255;

    // 0x1420efe40: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3304;

    // 0x1420efe4e: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0xa0;
    *(uint8_t*)0x7fff001fedb6 = 0xc1;
    *(uint8_t*)0x7fff001fedb5 = 0x96;
    *(uint8_t*)0x7fff001fedb4 = 0x7e;
    *(uint8_t*)0x7fff001fedb3 = 0x94;
    *(uint8_t*)0x7fff001fedb2 = 0xbd;
    *(uint8_t*)0x7fff001fedb1 = 0x76;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1420efe65: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3353;

    // 0x1420efe99: mov ecx, edx
    *(bytes<0>*)<sym> = t428;

    // 0x1420efec9: mov ecx, edx
    *(bytes<0>*)<sym> = t429;

    // 0x1420efedf: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v3503;

    // 0x1420efef2: cmp r11, rcx
    *(bytes<0>*)<sym> = t430;

    // 0x1420eff1d: mov ecx, edx
    *(bytes<0>*)<sym> = t431;

    // 0x1420eff26: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xbe;
    *(uint8_t*)0x7fff001fed7e = 0x1e;
    *(uint8_t*)0x7fff001fed7d = 0x63;
    *(uint8_t*)0x7fff001fed7c = 0xa0;
    *(uint8_t*)0x7fff001fed7b = 0x4;
    *(uint8_t*)0x7fff001fed7a = 0x2d;
    *(uint8_t*)0x7fff001fed79 = 0x7d;
    *(uint64_t*)0x7fff001fed78 = v3593;

    // 0x1420eff32: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t432;
    *(uint8_t*)0x7fff001fed5e = t433;
    *(uint8_t*)0x7fff001fed5d = t434;
    *(uint8_t*)0x7fff001fed5c = t435;
    *(uint8_t*)0x7fff001fed5b = t436;
    *(uint8_t*)0x7fff001fed5a = t437;
    *(uint8_t*)0x7fff001fed59 = t438;
    *(uint64_t*)0x7fff001fed58 = v3606;

    // 0x1420eff3e: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t439;
    *(uint8_t*)0x7fff001fed4e = t440;
    *(uint8_t*)0x7fff001fed4d = t441;
    *(uint8_t*)0x7fff001fed4c = t442;
    *(uint8_t*)0x7fff001fed4b = t443;
    *(uint8_t*)0x7fff001fed4a = t444;
    *(uint8_t*)0x7fff001fed49 = t445;
    *(uint64_t*)0x7fff001fed48 = v3619;

    // 0x1420eff4a: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3632;

    // 0x1420eff56: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t446;
    *(uint8_t*)0x7fff001fed96 = t447;
    *(uint8_t*)0x7fff001fed95 = t448;
    *(uint8_t*)0x7fff001fed94 = t449;
    *(uint8_t*)0x7fff001fed93 = t450;
    *(uint8_t*)0x7fff001fed92 = t451;
    *(uint8_t*)0x7fff001fed91 = t452;
    *(uint64_t*)0x7fff001fed90 = v3645;

    // 0x1420eff65: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3658;

    // 0x1420eff74: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t453;
    *(uint8_t*)0x7fff001fed46 = t454;
    *(uint8_t*)0x7fff001fed45 = t455;
    *(uint8_t*)0x7fff001fed44 = t456;
    *(uint8_t*)0x7fff001fed43 = t457;
    *(uint8_t*)0x7fff001fed42 = t458;
    *(uint8_t*)0x7fff001fed41 = t459;
    *(uint64_t*)0x7fff001fed40 = v3671;

    // 0x1420eff83: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t460;
    *(uint8_t*)0x7fff001fed86 = t461;
    *(uint8_t*)0x7fff001fed85 = t462;
    *(uint8_t*)0x7fff001fed84 = t463;
    *(uint8_t*)0x7fff001fed83 = t464;
    *(uint8_t*)0x7fff001fed82 = t465;
    *(uint8_t*)0x7fff001fed81 = t466;
    *(uint64_t*)0x7fff001fed80 = v3684;

    // 0x1420eff92: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t467;
    *(uint8_t*)0x7fff001fed3e = t468;
    *(uint8_t*)0x7fff001fed3d = t469;
    *(uint8_t*)0x7fff001fed3c = t470;
    *(uint8_t*)0x7fff001fed3b = t471;
    *(uint8_t*)0x7fff001fed3a = t472;
    *(uint8_t*)0x7fff001fed39 = t473;
    *(uint64_t*)0x7fff001fed38 = v3697;

    // 0x1420effa4: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t474;
    *(uint8_t*)0x7fff001fed66 = t475;
    *(uint8_t*)0x7fff001fed65 = t476;
    *(uint8_t*)0x7fff001fed64 = t477;
    *(uint8_t*)0x7fff001fed63 = t478;
    *(uint8_t*)0x7fff001fed62 = t479;
    *(uint8_t*)0x7fff001fed61 = t480;
    *(uint64_t*)0x7fff001fed60 = v3441;

    // 0x1420effba: cmp r14, rax
    *(bytes<0>*)<sym> = t481;

    // 0x1420effc0: mov ebx, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1420effe6: mov ecx, edx
    *(bytes<0>*)<sym> = t483;

    // 0x1420effeb: and ebx, esi
    *(bytes<0>*)<sym> = t484;

    // 0x1420effed: mov dword ptr [rbp - 0x38], ebx
    *(uint8_t*)0x7fff001fedfb = t485;
    *(uint8_t*)0x7fff001fedfa = t486;
    *(uint8_t*)0x7fff001fedf9 = t487;
    *(uint32_t*)0x7fff001fedf8 = v3810;

    // 0x1420f0006: cmp r11, rax
    *(bytes<0>*)<sym> = t488;

    // 0x1420f000c: mov dword ptr [rbp - 0x94], ebx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = t489;
    *(uint32_t*)0x7fff001fed9c = t490;

    // 0x1420f0030: mov byte ptr [rbp - 1], r15b
    *(uint8_t*)0x7fff001fee2f = 0xfe;

    // 0x1420f003a: mov ecx, edx
    *(bytes<0>*)<sym> = t491;

    // 0x1420f006a: mov ecx, edx
    *(bytes<0>*)<sym> = t492;

    // 0x1420f0076: mov esi, r11d
    *(bytes<0>*)<sym> = t493;

    // 0x1420f0079: xor esi, eax
    *(bytes<0>*)<sym> = t494;

    // 0x1420f0098: and r10d, edx
    *(bytes<0>*)<sym> = t495;

    // 0x1420f00a1: and r9d, edx
    *(bytes<0>*)<sym> = t496;

    // 0x1420f00af: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x1420f00b2: shr r10d, 0xf
    *(bytes<0>*)<sym> = t497;

    // 0x1420f00c3: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1420f00e7: and edi, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1420f00e9: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t499;
    *(uint8_t*)0x7fff001fedce = t500;
    *(uint8_t*)0x7fff001fedcd = t501;
    *(uint8_t*)0x7fff001fedcc = t502;
    *(uint8_t*)0x7fff001fedcb = t503;
    *(uint8_t*)0x7fff001fedca = t504;
    *(uint8_t*)0x7fff001fedc9 = t505;
    *(uint64_t*)0x7fff001fedc8 = v4131;

    // 0x1420f00fe: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4163;

    // 0x1420f0102: xor esi, 0x2fe11a5
    *(bytes<0>*)<sym> = t506;

    // 0x1420f0115: add eax, 0x77101eb
    *(bytes<0>*)<sym> = t507;

    // 0x1420f011d: lea ebx, [rax + rdi]
    *(bytes<0>*)<sym> = t508;

    // 0x1420f0120: and eax, edi
    *(bytes<0>*)<sym> = t509;

    // 0x1420f0122: add eax, eax
    *(bytes<0>*)<sym> = t510;

    // 0x1420f0127: sub ebx, eax
    *(bytes<0>*)<sym> = t511;

    // 0x1420f015a: lea eax, [rsi + 0x77101eb]
    *(bytes<0>*)<sym> = t512;

    // 0x1420f0172: and r13d, r8d
    *(bytes<0>*)<sym> = t513;

    // 0x1420f0175: and r15d, r8d
    *(bytes<0>*)<sym> = t514;

    // 0x1420f017e: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4188;

    // 0x1420f0189: shr eax, 0x12
    *(bytes<0>*)<sym> = t515;

    // 0x1420f0193: cmp dword ptr [rbp - 0x70], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f019f: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f01b3: mov dword ptr [rbp - 0x1c], r13d
    *(uint8_t*)0x7fff001fee17 = t516;
    *(uint8_t*)0x7fff001fee16 = t517;
    *(uint8_t*)0x7fff001fee15 = t518;
    *(uint8_t*)0x7fff001fee14 = t519;
    *(uint32_t*)0x7fff001fee14 = v4340;

    // 0x1420f01ba: shr edx, 0x11
    *(bytes<0>*)<sym> = t520;

    // 0x1420f01bd: cmp r13d, r12d
    *(bytes<0>*)<sym> = v4340;

    // 0x1420f01c4: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t521;

    // 0x1420f01c7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = t522;
    *(uint8_t*)0x7fff001fedbe = t523;
    *(uint8_t*)0x7fff001fedbd = t524;
    *(uint8_t*)0x7fff001fedbc = t525;
    *(uint8_t*)0x7fff001fedbb = t526;
    *(uint8_t*)0x7fff001fedba = t527;
    *(uint8_t*)0x7fff001fedb9 = t528;
    *(uint64_t*)0x7fff001fedb8 = v4502;

    // 0x1420f01cb: lea edx, [rdx + rdi*2]
    *(bytes<0>*)<sym> = t529;

    // 0x1420f01d5: and ebx, ecx
    *(bytes<0>*)<sym> = t530;

    // 0x1420f01d7: cmp r15d, ebx
    *(bytes<0>*)<sym> = t531;

    // 0x1420f01de: cmp r15d, r10d
    *(bytes<0>*)<sym> = t532;

    // 0x1420f01e5: add eax, esi
    *(bytes<0>*)<sym> = t533;

    // 0x1420f01e7: sub eax, edx
    *(bytes<0>*)<sym> = t534;

    // 0x1420f01e9: shl eax, 0x12
    *(bytes<0>*)<sym> = t535;

    // 0x1420f01ec: or eax, ebx
    *(bytes<0>*)<sym> = t536;

    // 0x1420f01f9: mov dword ptr [rcx + r11], eax
    *(uint8_t*)0x7fff001feda3 = t537;
    *(uint8_t*)0x7fff001feda2 = t538;
    *(uint8_t*)0x7fff001feda1 = t539;
    *(uint8_t*)0x7fff001feda0 = t540;
    *(uint32_t*)0x7fff001feda0 = v4593;

    // 0x1420f023a: mov edx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x1420f023f: mov ebx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x1420f0252: mov byte ptr [rcx + r11], al
    *(uint8_t*)0x7fff001feda0 = t542;
    *(uint8_t*)0x7fff001feda0 = t542;

    // 0x1420f0270: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x80a4c739c9e430ca;

    // 0x1420f02a4: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x17ff6ee4705d8f1d;

    // 0x1420f02ab: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4812;

    // 0x1420f02bb: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x17ff6ee4705d8f1e;

    // 0x1420f0317: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v4844;

    // 0x1420f0332: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4983;

    // 0x1420f03a5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5109;

    // 0x1420f03dc: mov ecx, edi
    *(bytes<0>*)<sym> = t543;

    // 0x1420f040a: mov ecx, edi
    *(bytes<0>*)<sym> = t544;

    // 0x1420f043d: mov ecx, edi
    *(bytes<0>*)<sym> = t545;

    // 0x1420f047c: mov ecx, edi
    *(bytes<0>*)<sym> = t546;

    // 0x1420f04d0: mov ecx, edi
    *(bytes<0>*)<sym> = t547;

    // 0x1420f04e9: cmp r15, rcx
    *(bytes<0>*)<sym> = t548;

    // 0x1420f04f4: and ecx, ebx
    *(bytes<0>*)<sym> = t549;

    // 0x1420f04f9: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t550;
    *(uint8_t*)0x7fff001fedce = t551;
    *(uint8_t*)0x7fff001fedcd = t552;
    *(uint8_t*)0x7fff001fedcc = t553;
    *(uint8_t*)0x7fff001fedcb = t554;
    *(uint8_t*)0x7fff001fedca = t555;
    *(uint8_t*)0x7fff001fedc9 = t556;
    *(uint64_t*)0x7fff001fedc8 = v5514;

    // 0x1420f05c1: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5756;

    // 0x1420f061d: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfdc3bf3110296df9;

    // 0x1420f0658: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5933;

    // 0x1420f0666: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x22;
    *(uint8_t*)0x7fff001fed6e = 0xca;
    *(uint8_t*)0x7fff001fed6d = 0xda;
    *(uint8_t*)0x7fff001fed6c = 0xd5;
    *(uint8_t*)0x7fff001fed6b = 0x48;
    *(uint8_t*)0x7fff001fed6a = 0x29;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v5964;

    // 0x1420f0765: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6263;

    // 0x1420f07b0: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x36;
    *(uint64_t*)0x7fff001ff008 = v6339;

    // 0x1420f07cd: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfaa92180850ea8ed;

    // 0x1420f0805: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6444;

    // 0x1420f0813: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xf0;
    *(uint8_t*)0x7fff001fedd5 = 0x4b;
    *(uint8_t*)0x7fff001fedd4 = 0xe8;
    *(uint8_t*)0x7fff001fedd3 = 0x76;
    *(uint8_t*)0x7fff001fedd2 = 0xe1;
    *(uint8_t*)0x7fff001fedd1 = 0x39;
    *(uint64_t*)0x7fff001fedd0 = v6473;

    // 0x1420f095b: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6837;

    // 0x1420f09a0: mov ecx, edx
    *(bytes<0>*)<sym> = t557;

    // 0x1420f09da: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6881;

    // 0x1420f0a25: and edi, 0xfc00b2c
    *(bytes<0>*)<sym> = t558;

    // 0x1420f0a31: cmp rax, rdx
    *(bytes<0>*)<sym> = t559;

    // 0x1420f0a38: or r8d, edi
    *(bytes<0>*)<sym> = t560;

    // 0x1420f0a3b: cmp rdx, rsi
    *(bytes<0>*)<sym> = t561;

    // 0x1420f0a3e: adc ecx, 0
    *(bytes<0>*)<sym> = t562;

    // 0x1420f0a41: sub ecx, r8d
    *(bytes<0>*)<sym> = t563;

    // 0x1420f0a44: add ecx, 0x27e00596
    *(bytes<0>*)<sym> = t564;

    // 0x1420f0abb: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7319;

    // 0x1420f0b79: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1420f0b82: cmp rsi, rdx
    *(bytes<0>*)<sym> = v7537;

    // 0x1420f0bca: mov edx, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x1420f0bd3: and edx, r10d
    *(bytes<0>*)<sym> = t566;

    // 0x1420f0bd6: mov eax, r11d
    *(bytes<0>*)<sym> = t565;

    // 0x1420f0bd9: and eax, 0x148bc4cd
    *(bytes<0>*)<sym> = t567;

    // 0x1420f0bde: add eax, eax
    *(bytes<0>*)<sym> = t568;

    // 0x1420f0be0: lea r13d, [r11 + 0x348bc4cd]
    *(bytes<0>*)<sym> = t569;

    // 0x1420f0be7: and r13d, r10d
    *(bytes<0>*)<sym> = t570;

    // 0x1420f0bea: neg eax
    *(bytes<0>*)<sym> = t571;

    // 0x1420f0bec: lea r9d, [r11 + rax]
    *(bytes<0>*)<sym> = t572;

    // 0x1420f0bf0: add r9d, 0x348bc4cd
    *(bytes<0>*)<sym> = t573;

    // 0x1420f0bf7: and r9d, r10d
    *(bytes<0>*)<sym> = t574;

    // 0x1420f0c01: mov esi, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x1420f0c03: and esi, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x1420f0c12: and r12d, 0x24aebb3f
    *(bytes<0>*)<sym> = t577;

    // 0x1420f0c1c: cmp r9d, r13d
    *(bytes<0>*)<sym> = t578;

    // 0x1420f0c23: cmp r13d, edx
    *(bytes<0>*)<sym> = t579;

    // 0x1420f0c26: adc ecx, 0x12575d9f
    *(bytes<0>*)<sym> = t580;

    // 0x1420f0c2f: sub r13d, r12d
    *(bytes<0>*)<sym> = t581;

    // 0x1420f0c32: sub r13d, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x1420f0c3f: and edx, eax
    *(bytes<0>*)<sym> = t583;

    // 0x1420f0c41: and ecx, eax
    *(bytes<0>*)<sym> = t584;

    // 0x1420f0c53: add r12d, r10d
    *(bytes<0>*)<sym> = t585;

    // 0x1420f0c56: neg r12d
    *(bytes<0>*)<sym> = t586;

    // 0x1420f0c59: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = t587;

    // 0x1420f0c67: cmp edx, ecx
    *(bytes<0>*)<sym> = t588;

    // 0x1420f0c73: cmp ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x1420f0c87: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t590;
    *(uint8_t*)0x7fff001fede6 = t591;
    *(uint8_t*)0x7fff001fede5 = t592;
    *(uint8_t*)0x7fff001fede4 = t593;
    *(uint8_t*)0x7fff001fede3 = t594;
    *(uint8_t*)0x7fff001fede2 = t595;
    *(uint8_t*)0x7fff001fede1 = t596;
    *(uint64_t*)0x7fff001fede0 = v7982;

    // 0x1420f0c92: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t590;
    *(uint8_t*)0x7fff001fee46 = t591;
    *(uint8_t*)0x7fff001fee45 = t592;
    *(uint8_t*)0x7fff001fee44 = t593;
    *(uint8_t*)0x7fff001fee43 = t594;
    *(uint8_t*)0x7fff001fee42 = t595;
    *(uint8_t*)0x7fff001fee41 = t596;
    *(uint64_t*)0x7fff001fee40 = v7982;

    // 0x1420f0c95: mov qword ptr [rdx + 8], r15
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v7395;

    // 0x1420f0cb1: movzx esi, r13b
    *(bytes<0>*)<sym> = t604;
    *(bytes<0>*)<sym> = t605;

    // 0x1420f0cd0: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t606;
    *(uint8_t*)0x7fff001fee76 = t607;
    *(uint8_t*)0x7fff001fee75 = t608;
    *(uint8_t*)0x7fff001fee74 = t609;
    *(uint8_t*)0x7fff001fee73 = t610;
    *(uint8_t*)0x7fff001fee72 = t611;
    *(uint8_t*)0x7fff001fee71 = t612;
    *(uint64_t*)0x7fff001fee70 = v8101;

    // 0x1420f0d6d: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t613;
    *(uint8_t*)0x7fff001fef2e = t614;
    *(uint8_t*)0x7fff001fef2d = t615;
    *(uint8_t*)0x7fff001fef2c = t616;
    *(uint8_t*)0x7fff001fef2b = t617;
    *(uint8_t*)0x7fff001fef2a = t618;
    *(uint8_t*)0x7fff001fef29 = t619;
    *(uint64_t*)0x7fff001fef28 = v8266;

    // 0x1420f0e0e: shl esi, 0x12
    *(bytes<0>*)<sym> = t620;

    // 0x1420f0e11: add esi, dword ptr [rbp - 0x1c]
    *(bytes<0>*)<sym> = t621;

    // 0x1420f0e22: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8476;

    // 0x1420f0e6b: mov qword ptr [rdx + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = t622;
    *(uint8_t*)0x7fff001fef3e = t623;
    *(uint8_t*)0x7fff001fef3d = t624;
    *(uint8_t*)0x7fff001fef3c = t625;
    *(uint8_t*)0x7fff001fef3b = t626;
    *(uint8_t*)0x7fff001fef3a = t627;
    *(uint8_t*)0x7fff001fef39 = t628;
    *(uint64_t*)0x7fff001fef38 = v8576;

    // 0x1420f0f16: and r11d, 0x23eb3b
    *(bytes<0>*)<sym> = t629;

    // 0x1420f0f1d: cmp r10, r14
    *(bytes<0>*)<sym> = t630;

    // 0x1420f0f20: adc r15d, 0
    *(bytes<0>*)<sym> = t631;

    // 0x1420f0f27: cmp r10, rdi
    *(bytes<0>*)<sym> = t632;

    // 0x1420f0f2a: sbb r15d, r11d
    *(bytes<0>*)<sym> = t633;

    // 0x1420f0f2d: mov qword ptr [rdx + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v8669;

    // 0x1420f0f34: add r15d, 0x51f59d
    *(bytes<0>*)<sym> = t634;

    // 0x1420f0fad: mov qword ptr [rdx + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v9022;

    // 0x1420f100f: mov qword ptr [rdx + 0x198], rdi
    *(uint8_t*)0x7fff001fefdf = 0x8f;
    *(uint8_t*)0x7fff001fefde = 0x69;
    *(uint8_t*)0x7fff001fefdd = 0x92;
    *(uint8_t*)0x7fff001fefdc = 0xc;
    *(uint8_t*)0x7fff001fefdb = 0xe7;
    *(uint8_t*)0x7fff001fefda = 0xab;
    *(uint8_t*)0x7fff001fefd9 = 0x88;
    *(uint64_t*)0x7fff001fefd8 = v9121;

    // 0x14044c43a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14044c43f;

    // 0x14044c447: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14044c44b;

    // 0x14002365e: push rsi
    *(uint8_t*)0x7fff001feff7 = t642;
    *(uint8_t*)0x7fff001feff6 = t643;
    *(uint8_t*)0x7fff001feff5 = t644;
    *(uint8_t*)0x7fff001feff4 = t645;
    *(uint8_t*)0x7fff001feff3 = t646;
    *(uint8_t*)0x7fff001feff2 = t647;
    *(uint8_t*)0x7fff001feff1 = t648;
    *(uint64_t*)0x7fff001feff0 = v9400;

    // 0x14002365f: push rbx
    *(uint8_t*)0x7fff001fefef = t649;
    *(uint8_t*)0x7fff001fefee = t650;
    *(uint8_t*)0x7fff001fefed = t651;
    *(uint8_t*)0x7fff001fefec = t652;
    *(uint8_t*)0x7fff001fefeb = t653;
    *(uint8_t*)0x7fff001fefea = t654;
    *(uint8_t*)0x7fff001fefe9 = t655;
    *(uint64_t*)0x7fff001fefe8 = v9430;

    // 0x1400236d5: call rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x1;
    *(uint8_t*)0x7fff001fefbb = 0x40;
    *(uint8_t*)0x7fff001fefba = 0x2;
    *(uint8_t*)0x7fff001fefb9 = 0x36;
    *(uint64_t*)0x7fff001fefb8 = 0x1400236d7;

    // 0x8074de2ef6e8cc50: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t656;
    *(uint8_t*)0x70b948951fffbde8 = t656;

    // 0x8074de2ef6e8cc52: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t657;
    *(uint8_t*)0x70b948951fffbde8 = t657;

    // 0x8074de2ef6e8cc54: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t658;
    *(uint8_t*)0x70b948951fffbde8 = t658;

    // 0x8074de2ef6e8cc56: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t659;
    *(uint8_t*)0x70b948951fffbde8 = t659;

    // 0x8074de2ef6e8cc58: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t660;
    *(uint8_t*)0x70b948951fffbde8 = t660;

    // 0x8074de2ef6e8cc5a: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t661;
    *(uint8_t*)0x70b948951fffbde8 = t661;

    // 0x8074de2ef6e8cc5c: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t662;
    *(uint8_t*)0x70b948951fffbde8 = t662;

    // 0x8074de2ef6e8cc5e: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t663;
    *(uint8_t*)0x70b948951fffbde8 = t663;

    // 0x8074de2ef6e8cc60: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t664;
    *(uint8_t*)0x70b948951fffbde8 = t664;

    // 0x8074de2ef6e8cc62: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t665;
    *(uint8_t*)0x70b948951fffbde8 = t665;

    // 0x8074de2ef6e8cc64: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t666;
    *(uint8_t*)0x70b948951fffbde8 = t666;

    // 0x8074de2ef6e8cc66: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t667;
    *(uint8_t*)0x70b948951fffbde8 = t667;

    // 0x8074de2ef6e8cc68: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t668;
    *(uint8_t*)0x70b948951fffbde8 = t668;

    // 0x8074de2ef6e8cc6a: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t669;
    *(uint8_t*)0x70b948951fffbde8 = t669;

    // 0x8074de2ef6e8cc6c: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t670;
    *(uint8_t*)0x70b948951fffbde8 = t670;

    // 0x8074de2ef6e8cc6e: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t671;
    *(uint8_t*)0x70b948951fffbde8 = t671;

    // 0x8074de2ef6e8cc70: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t672;
    *(uint8_t*)0x70b948951fffbde8 = t672;

    // 0x8074de2ef6e8cc72: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t673;
    *(uint8_t*)0x70b948951fffbde8 = t673;

    // 0x8074de2ef6e8cc74: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t674;
    *(uint8_t*)0x70b948951fffbde8 = t674;

    // 0x8074de2ef6e8cc76: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t675;
    *(uint8_t*)0x70b948951fffbde8 = t675;

    // 0x8074de2ef6e8cc78: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t676;
    *(uint8_t*)0x70b948951fffbde8 = t676;

    // 0x8074de2ef6e8cc7a: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t677;
    *(uint8_t*)0x70b948951fffbde8 = t677;

    // 0x8074de2ef6e8cc7c: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t678;
    *(uint8_t*)0x70b948951fffbde8 = t678;

    // 0x8074de2ef6e8cc7e: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t679;
    *(uint8_t*)0x70b948951fffbde8 = t679;

    // 0x8074de2ef6e8cc80: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t680;
    *(uint8_t*)0x70b948951fffbde8 = t680;

    // 0x8074de2ef6e8cc82: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t681;
    *(uint8_t*)0x70b948951fffbde8 = t681;

    // 0x8074de2ef6e8cc84: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t682;
    *(uint8_t*)0x70b948951fffbde8 = t682;

    // 0x8074de2ef6e8cc86: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t683;
    *(uint8_t*)0x70b948951fffbde8 = t683;

    // 0x8074de2ef6e8cc88: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t684;
    *(uint8_t*)0x70b948951fffbde8 = t684;

    // 0x8074de2ef6e8cc8a: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t685;
    *(uint8_t*)0x70b948951fffbde8 = t685;

    // 0x8074de2ef6e8cc8c: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t686;
    *(uint8_t*)0x70b948951fffbde8 = t686;

    // 0x8074de2ef6e8cc8e: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t687;
    *(uint8_t*)0x70b948951fffbde8 = t687;

    // 0x8074de2ef6e8cc90: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t688;
    *(uint8_t*)0x70b948951fffbde8 = t688;

    // 0x8074de2ef6e8cc92: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t689;
    *(uint8_t*)0x70b948951fffbde8 = t689;

    // 0x8074de2ef6e8cc94: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t690;
    *(uint8_t*)0x70b948951fffbde8 = t690;

    // 0x8074de2ef6e8cc96: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t691;
    *(uint8_t*)0x70b948951fffbde8 = t691;

    // 0x8074de2ef6e8cc98: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t692;
    *(uint8_t*)0x70b948951fffbde8 = t692;

    // 0x8074de2ef6e8cc9a: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t693;
    *(uint8_t*)0x70b948951fffbde8 = t693;

    // 0x8074de2ef6e8cc9c: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t694;
    *(uint8_t*)0x70b948951fffbde8 = t694;

    // 0x8074de2ef6e8cc9e: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t695;
    *(uint8_t*)0x70b948951fffbde8 = t695;

    // 0x8074de2ef6e8cca0: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t696;
    *(uint8_t*)0x70b948951fffbde8 = t696;

    // 0x8074de2ef6e8cca2: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t697;
    *(uint8_t*)0x70b948951fffbde8 = t697;

    // 0x8074de2ef6e8cca4: add byte ptr [rax], al
    *(uint8_t*)0x70b948951fffbde8 = t698;
    *(uint8_t*)0x70b948951fffbde8 = t698;
```
