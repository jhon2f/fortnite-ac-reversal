# Devirtualized pseudocode — chain driver_1403969a4

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403969a4` |
| seed | `0x9b6003ed74153a4e` |
| insns_emulated | `10000` |
| expected_insns | `1229` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x15d8b71a5f8b5c6f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1148 |
| raw mem_writes | 18721 |
| stmts after lifting | 19869 |
| constant-only writes before fold | 18892 |
| constant-only writes after fold  | 18892 |
| byte-stores coalesced | 122 |
| stmts killed by DCE | 18185 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.51 |

## Final register state (meta.final_regs)

```
   rax = 0x15d8b71a5f8b1865
   rcx = 0x1
   rdx = 0x7fff001ff0b0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x15d8b71a5f8b5c71
```

## CSE common sub-expressions

```
    t1 = (v3953 * v3938)
    t2 = zext<?>(v3976)
    t3 = zext<?>(v3979)
    t4 = zext<?>(v3987)
    t5 = zext<?>(v3997)
    t6 = zext<?>(v4007)
    t7 = zext<?>(v4010)
    t8 = (v3955 >> 0x20)
    t9 = zext<?>(v4025)
   t10 = zext<?>(v4033)
   t11 = zext<?>(v4041)
   t12 = zext<?>(v4049)
   t13 = zext<?>(v4057)
   t14 = (v4069 & v4067)
   t15 = zext<?>(v4078)
   t16 = zext<?>(v4086)
   t17 = zext<?>(v4095)
   t18 = zext<?>(v4098)
   t19 = (v4241 << 0x20)
   t20 = (v4087 + v4065)
   t21 = (v4252 + v4243)
   t22 = (v4262 + 0x1020)
   t23 = (v4278 >> 0x21)
   t24 = zext<?>(v4298)
   t25 = zext<?>(v4306)
   t26 = (v4260 & v4067)
   t27 = (v4270 & v4067)
   t28 = concat(0x0, (((~(v4338) & ~(v4342)) == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v4354)
   t30 = (v4355 << 0x21)
   t31 = (v4322 - v4370)
   t32 = (v4372 + v4363)
   t33 = (v4250 - v4370)
   t34 = (v5348 * v5346)
   t35 = zext<?>(v5356)
   t36 = zext<?>(v5359)
   t37 = zext<?>(v5369)
   t38 = zext<?>(v5372)
   t39 = (v5389 >> 0x15)
   t40 = zext<?>(v5398)
   t41 = zext<?>(v5401)
   t42 = zext<?>(v5434)
   t43 = (v5435 << 0x15)
   t44 = (v5373 | v5445)
   t45 = zext<?>(v5459)
   t46 = (v5487 >> 0x2a)
   t47 = zext<?>(v5496)
   t48 = zext<?>(v5499)
   t49 = (v5564 & v5452)
   t50 = zext<?>(v5573)
   t51 = zext<?>(v5582)
   t52 = (v5574 << 0x2a)
   t53 = (v5566 | v5590)
   t54 = (v5350 >> 0x3f)
   t55 = zext<?>(v5618)
   t56 = concat(extract<63:8>(v5590), 0x0)
   t57 = concat(0x0, extract<7:0>(v5611))
   t58 = zext<?>(v5681)
   t59 = (v5682 << 0x3f)
   t60 = ((extract<0:0>((v5597 >> 0x3f)) == 0) ? v5597 : (v5597 & (v5597 - 0x8000000000000000)))
   t61 = (v5692 | v5684)
   t62 = (v5703 ^ v5701)
   t63 = (v5705 * v5701)
   t64 = (v5716 >> 0x3c)
   t65 = (v5725 >> 0x20)
   t66 = (v5727 >> (zext<64>(extract<7:0>(v5718)) & 0x3f))
   t67 = (v5734 ^ v5712)
   t68 = (v5741 * v5701)
   t69 = (v5756 ^ v5754)
   t70 = (v5758 * v5754)
   t71 = (v5769 >> 0x3c)
   t72 = (v5778 >> 0x20)
   t73 = (v5780 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
   t74 = (v5787 ^ v5765)
   t75 = (v5794 * v5754)
   t76 = (v5805 ^ v5801)
   t77 = (v5837 ^ v5835)
   t78 = (v5839 * v5835)
   t79 = (v5850 >> 0x3c)
   t80 = (v5859 >> 0x20)
   t81 = (v5861 >> (zext<64>(extract<7:0>(v5852)) & 0x3f))
   t82 = (v5875 + v5827)
   t83 = (v5868 ^ v5846)
   t84 = (v5887 * v5835)
   t85 = (v5894 ^ v5801)
   t86 = concat(0x0, ((v5927 == 0) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v5927 == 1) ? 0x1 : 0x0))
   t88 = (v5946 ^ v5944)
   t89 = (v5948 * v5944)
   t90 = (v5959 >> 0x3c)
   t91 = (v5968 >> 0x20)
   t92 = (v5970 >> (zext<64>(extract<7:0>(v5961)) & 0x3f))
   t93 = (v5977 ^ v5955)
   t94 = (v5984 * v5944)
   t95 = (v5991 ^ v5801)
   t96 = concat(0x0, ((v6033 == 0) ? 0x1 : 0x0))
   t97 = concat(0x0, ((v6033 == 1) ? 0x1 : 0x0))
   t98 = (v5694 ^ v6050)
   t99 = (v6052 * v6050)
  t100 = (v6063 >> 0x3c)
  t101 = (v6072 >> 0x20)
  t102 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
  t103 = (v6081 ^ v6059)
  t104 = (v6088 * v6050)
  t105 = (v6095 ^ v5801)
  t106 = concat(0x0, ((v6121 == 0) ? 0x1 : 0x0))
  t107 = concat(0x0, ((v6121 == 1) ? 0x1 : 0x0))
  t108 = zext<?>(v6140)
  t109 = (v6172 ^ v6168)
  t110 = (v6174 * v6168)
  t111 = (v6185 >> 0x3c)
  t112 = (v6194 >> 0x20)
  t113 = (v6196 >> (zext<64>(extract<7:0>(v6187)) & 0x3f))
  t114 = (v6203 ^ v6181)
  t115 = (v6219 ^ v6217)
  t116 = (v6221 * v6217)
  t117 = (v6232 >> 0x3c)
  t118 = (v6241 >> 0x20)
  t119 = (v6243 >> (zext<64>(extract<7:0>(v6234)) & 0x3f))
  t120 = (v6210 * v6168)
  t121 = (v6250 ^ v6228)
  t122 = (v6261 * v6217)
  t123 = (v6257 ^ v6268)
  t124 = (v6283 ^ v6276)
  t125 = concat(0x0, ((v6297 == 1) ? 0x1 : 0x0))
  t126 = (v6314 ^ v6316)
  t127 = (v6318 * v6316)
  t128 = (v6329 >> 0x3c)
  t129 = (v6338 >> 0x20)
  t130 = (v6340 >> (zext<64>(extract<7:0>(v6331)) & 0x3f))
  t131 = (v6347 ^ v6325)
  t132 = (v6361 * v6316)
  t133 = (v6368 ^ v6268)
  t134 = (v6379 ^ v6372)
  t135 = concat(0x0, ((v6393 == 1) ? 0x1 : 0x0))
  t136 = (v6410 ^ v6408)
  t137 = (v6412 * v6408)
  t138 = (v6423 >> 0x3c)
  t139 = (v6432 >> 0x20)
  t140 = (v6434 >> (zext<64>(extract<7:0>(v6425)) & 0x3f))
  t141 = (v6441 ^ v6419)
  t142 = (v6448 * v6408)
  t143 = (v6455 ^ v6268)
  t144 = (v6466 ^ v6459)
  t145 = concat(0x0, ((v6473 == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v6490)
  t147 = (v6520 ^ v6518)
  t148 = (v6522 * v6518)
  t149 = (v6533 >> 0x3c)
  t150 = (v6542 >> 0x20)
  t151 = (v6544 >> (zext<64>(extract<7:0>(v6535)) & 0x3f))
  t152 = (v6551 ^ v6529)
  t153 = (v6558 * v6518)
  t154 = (v6565 ^ v6268)
  t155 = (v6645 + v6595)
  t156 = (v7311 * v7313)
  t157 = (v7315 + v7323)
  t158 = (v7345 * v7313)
  t159 = (v7347 + v7323)
  t160 = (v7323 + v7313)
  t161 = (v7537 - v7546)
  t162 = (v7556 + v7548)
  t163 = (v7676 * v7643)
  t164 = (v7662 * v7643)
  t165 = (v7714 * v7643)
  t166 = -(v7643)
  t167 = (v7728 + v7752)
  t168 = (v7767 + v7791)
  t169 = (v7921 * v7923)
  t170 = (v7941 | v6035)
  t171 = (v7894 | v6123)
  t172 = (v7950 | v7943)
  t173 = (v7964 * v7957)
  t174 = (v7970 + v7966)
  t175 = (v7752 - v7980)
  t176 = (v7982 + v7990)
  t177 = (v8133 | v6292)
  t178 = (v7972 * v8148)
  t179 = (v8135 | v6388)
  t180 = concat(extract<63:8>(v7857), ((v8180 == 0) ? 0x1 : 0x0))
  t181 = concat(0x0, (((v6033 == 0) ? 0x1 : 0x0) | v6133))
  t182 = concat(extract<63:8>(v7857), (((v8180 == 0) ? 0x1 : 0x0) | 0x1))
  t183 = concat(0x0, (((v5927 == 0) ? 0x1 : 0x0) | 0x1))
  t184 = concat(0x0, ((((v5927 == 0) ? 0x1 : 0x0) | 0x1) | (((v6033 == 0) ? 0x1 : 0x0) | v6133)))
  t185 = concat(extract<63:8>(v7857), ((((v8180 == 0) ? 0x1 : 0x0) | 0x1) & 0x91))
  t186 = zext<?>(v8324)
  t187 = zext<?>(v8328)
  t188 = zext<?>(v8331)
  t189 = (v8346 * v8339)
  t190 = (v8371 * v8339)
  t191 = (v8377 + v8373)
  t192 = (v8446 * v8444)
  t193 = (v8492 - v8484)
  t194 = (v8494 + v8502)
  t195 = (v8894 + v5807)
  t196 = zext<?>(v8917)
  t197 = zext<?>(v8930)
  t198 = (v8902 >> 0x20)
  t199 = extract<63:56>(v2048)
  t200 = extract<55:48>(v2048)
  t201 = extract<47:40>(v2048)
  t202 = extract<39:32>(v2048)
  t203 = extract<31:24>(v2048)
  t204 = extract<23:16>(v2048)
  t205 = extract<15:8>(v2048)
  t206 = extract<63:56>(v2050)
  t207 = extract<55:48>(v2050)
  t208 = extract<47:40>(v2050)
  t209 = extract<39:32>(v2050)
  t210 = extract<31:24>(v2050)
  t211 = extract<23:16>(v2050)
  t212 = extract<15:8>(v2050)
  t213 = extract<63:56>(v2054)
  t214 = extract<55:48>(v2054)
  t215 = extract<47:40>(v2054)
  t216 = extract<39:32>(v2054)
  t217 = extract<31:24>(v2054)
  t218 = extract<23:16>(v2054)
  t219 = extract<15:8>(v2054)
  t220 = extract<63:56>(v2058)
  t221 = extract<55:48>(v2058)
  t222 = extract<47:40>(v2058)
  t223 = extract<39:32>(v2058)
  t224 = extract<31:24>(v2058)
  t225 = extract<23:16>(v2058)
  t226 = extract<15:8>(v2058)
  t227 = extract<63:56>(v2056)
  t228 = extract<55:48>(v2056)
  t229 = extract<47:40>(v2056)
  t230 = extract<39:32>(v2056)
  t231 = extract<31:24>(v2056)
  t232 = extract<23:16>(v2056)
  t233 = extract<15:8>(v2056)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2053)
  t242 = extract<55:48>(v2053)
  t243 = extract<47:40>(v2053)
  t244 = extract<39:32>(v2053)
  t245 = extract<31:24>(v2053)
  t246 = extract<23:16>(v2053)
  t247 = extract<15:8>(v2053)
  t248 = extract<63:56>(v2055)
  t249 = extract<55:48>(v2055)
  t250 = extract<47:40>(v2055)
  t251 = extract<39:32>(v2055)
  t252 = extract<31:24>(v2055)
  t253 = extract<23:16>(v2055)
  t254 = extract<15:8>(v2055)
  t255 = extract<63:56>(v2057)
  t256 = extract<55:48>(v2057)
  t257 = extract<47:40>(v2057)
  t258 = extract<39:32>(v2057)
  t259 = extract<31:24>(v2057)
  t260 = extract<23:16>(v2057)
  t261 = extract<15:8>(v2057)
  t262 = extract<63:56>(v2403)
  t263 = extract<55:48>(v2403)
  t264 = extract<47:40>(v2403)
  t265 = extract<39:32>(v2403)
  t266 = extract<31:24>(v2403)
  t267 = extract<23:16>(v2403)
  t268 = extract<15:8>(v2403)
  t269 = extract<63:56>(v2059)
  t270 = extract<55:48>(v2059)
  t271 = extract<47:40>(v2059)
  t272 = extract<39:32>(v2059)
  t273 = extract<31:24>(v2059)
  t274 = extract<23:16>(v2059)
  t275 = extract<15:8>(v2059)
  t276 = extract<63:56>(v2049)
  t277 = extract<55:48>(v2049)
  t278 = extract<47:40>(v2049)
  t279 = extract<39:32>(v2049)
  t280 = extract<31:24>(v2049)
  t281 = extract<23:16>(v2049)
  t282 = extract<15:8>(v2049)
  t283 = extract<63:56>(v3938)
  t284 = extract<55:48>(v3938)
  t285 = extract<47:40>(v3938)
  t286 = extract<39:32>(v3938)
  t287 = extract<31:24>(v3938)
  t288 = extract<23:16>(v3938)
  t289 = extract<15:8>(v3938)
  t290 = extract<31:0>(v3955)
  t291 = (v3976 >> 0x18)
  t292 = (v3979 << 0x3)
  t293 = (v3987 << 0x18)
  t294 = (v4007 & 0xffff)
  t295 = (0xffff & extract<31:0>(v4018))
  t296 = (extract<31:0>(v4018) >> 0x18)
  t297 = (v4033 << 0x3)
  t298 = (v4041 << 0x18)
  t299 = (v3987 >> 0x18)
  t300 = (v4010 << 0x3)
  t301 = (v3997 + v4078)
  t302 = extract<31:0>((v4050 + (v4026 * 0x8)))
  t303 = ((v4095 + v4057) + zext<?>(v4089))
  t304 = extract<63:56>(v4122)
  t305 = extract<55:48>(v4122)
  t306 = extract<47:40>(v4122)
  t307 = extract<39:32>(v4122)
  t308 = extract<31:24>(v4122)
  t309 = extract<23:16>(v4122)
  t310 = extract<15:8>(v4122)
  t311 = extract<63:56>(v4135)
  t312 = extract<55:48>(v4135)
  t313 = extract<47:40>(v4135)
  t314 = extract<39:32>(v4135)
  t315 = extract<31:24>(v4135)
  t316 = extract<23:16>(v4135)
  t317 = extract<15:8>(v4135)
  t318 = extract<63:56>(v4148)
  t319 = extract<55:48>(v4148)
  t320 = extract<47:40>(v4148)
  t321 = extract<39:32>(v4148)
  t322 = extract<31:24>(v4148)
  t323 = extract<23:16>(v4148)
  t324 = extract<15:8>(v4148)
  t325 = extract<63:56>(v4161)
  t326 = extract<55:48>(v4161)
  t327 = extract<47:40>(v4161)
  t328 = extract<39:32>(v4161)
  t329 = extract<31:24>(v4161)
  t330 = extract<23:16>(v4161)
  t331 = extract<15:8>(v4161)
  t332 = extract<63:56>(v4174)
  t333 = extract<55:48>(v4174)
  t334 = extract<47:40>(v4174)
  t335 = extract<39:32>(v4174)
  t336 = extract<31:24>(v4174)
  t337 = extract<23:16>(v4174)
  t338 = extract<15:8>(v4174)
  t339 = extract<63:56>(v4200)
  t340 = extract<55:48>(v4200)
  t341 = extract<47:40>(v4200)
  t342 = extract<39:32>(v4200)
  t343 = extract<31:24>(v4200)
  t344 = extract<23:16>(v4200)
  t345 = extract<15:8>(v4200)
  t346 = extract<63:56>(v4213)
  t347 = extract<55:48>(v4213)
  t348 = extract<47:40>(v4213)
  t349 = extract<39:32>(v4213)
  t350 = extract<31:24>(v4213)
  t351 = extract<23:16>(v4213)
  t352 = extract<15:8>(v4213)
  t353 = extract<63:56>(v4065)
  t354 = extract<55:48>(v4065)
  t355 = extract<47:40>(v4065)
  t356 = extract<39:32>(v4065)
  t357 = extract<31:24>(v4065)
  t358 = extract<23:16>(v4065)
  t359 = extract<15:8>(v4065)
  t360 = (v4098 >> 0x1)
  t361 = (v4298 + extract<31:0>(v4291))
  t362 = (v4071 - v4315)
  t363 = (v4322 - v4315)
  t364 = ((extract<31:0>(v4344) + v4306) + zext<?>(v4348))
  t365 = extract<31:0>(v5350)
  t366 = (v5356 & 0x1fffff)
  t367 = (v5369 & 0x1fffff)
  t368 = extract<31:0>(v5391)
  t369 = (v5398 & 0x1fffff)
  t370 = (v5434 & 0x1fffff)
  t371 = extract<31:0>(v5489)
  t372 = (v5496 & 0x1fffff)
  t373 = (0x1fffff & v5573)
  t374 = extract<31:0>(v5611)
  t375 = extract<7:0>(v5611)
  t376 = zext<?>(v5680)
  t377 = extract<63:56>(v5807)
  t378 = extract<55:48>(v5807)
  t379 = extract<47:40>(v5807)
  t380 = extract<39:32>(v5807)
  t381 = extract<31:24>(v5807)
  t382 = extract<23:16>(v5807)
  t383 = extract<15:8>(v5807)
  t384 = (v5898 - v5905)
  t385 = (v6004 - v6011)
  t386 = (v6099 - v6106)
  t387 = (extract<31:0>(v6138) & extract<31:0>(v6048))
  t388 = extract<63:56>(v6292)
  t389 = extract<55:48>(v6292)
  t390 = extract<47:40>(v6292)
  t391 = extract<39:32>(v6292)
  t392 = extract<31:24>(v6292)
  t393 = extract<23:16>(v6292)
  t394 = extract<15:8>(v6292)
  t395 = extract<63:56>(v6388)
  t396 = extract<55:48>(v6388)
  t397 = extract<47:40>(v6388)
  t398 = extract<39:32>(v6388)
  t399 = extract<31:24>(v6388)
  t400 = extract<23:16>(v6388)
  t401 = extract<15:8>(v6388)
  t402 = extract<63:56>(v6468)
  t403 = extract<55:48>(v6468)
  t404 = extract<47:40>(v6468)
  t405 = extract<39:32>(v6468)
  t406 = extract<31:24>(v6468)
  t407 = extract<23:16>(v6468)
  t408 = extract<15:8>(v6468)
  t409 = (extract<31:0>(v6488) & extract<31:0>(v6406))
  t410 = extract<63:56>(v7622)
  t411 = extract<55:48>(v7622)
  t412 = extract<47:40>(v7622)
  t413 = extract<39:32>(v7622)
  t414 = extract<31:24>(v7622)
  t415 = extract<23:16>(v7622)
  t416 = extract<15:8>(v7622)
  t417 = extract<63:56>(v8210)
  t418 = extract<55:48>(v8210)
  t419 = extract<47:40>(v8210)
  t420 = extract<39:32>(v8210)
  t421 = extract<31:24>(v8210)
  t422 = extract<23:16>(v8210)
  t423 = extract<15:8>(v8210)
  t424 = extract<63:56>(v7857)
  t425 = extract<55:48>(v7857)
  t426 = extract<47:40>(v7857)
  t427 = extract<39:32>(v7857)
  t428 = extract<31:24>(v7857)
  t429 = extract<23:16>(v7857)
  t430 = extract<15:8>(v7857)
  t431 = extract<63:56>(v7933)
  t432 = extract<55:48>(v7933)
  t433 = extract<47:40>(v7933)
  t434 = extract<39:32>(v7933)
  t435 = extract<31:24>(v7933)
  t436 = extract<23:16>(v7933)
  t437 = extract<15:8>(v7933)
  t438 = extract<63:56>(v8150)
  t439 = extract<55:48>(v8150)
  t440 = extract<47:40>(v8150)
  t441 = extract<39:32>(v8150)
  t442 = extract<31:24>(v8150)
  t443 = extract<23:16>(v8150)
  t444 = extract<15:8>(v8150)
  t445 = extract<63:56>(v8004)
  t446 = extract<55:48>(v8004)
  t447 = extract<47:40>(v8004)
  t448 = extract<39:32>(v8004)
  t449 = extract<31:24>(v8004)
  t450 = extract<23:16>(v8004)
  t451 = extract<15:8>(v8004)
  t452 = ((((v5927 == 0) ? 0x1 : 0x0) | 0x1) | (((v6033 == 0) ? 0x1 : 0x0) | v6133))
  t453 = zext<?>(v8323)
  t454 = ((((v8180 == 0) ? 0x1 : 0x0) | 0x1) & 0x91)
  t455 = zext<?>(v8327)
  t456 = (v8328 & v8324)
  t457 = extract<63:56>(v8352)
  t458 = extract<55:48>(v8352)
  t459 = extract<47:40>(v8352)
  t460 = extract<39:32>(v8352)
  t461 = extract<31:24>(v8352)
  t462 = extract<23:16>(v8352)
  t463 = extract<15:8>(v8352)
  t464 = extract<63:56>(v8429)
  t465 = extract<55:48>(v8429)
  t466 = extract<47:40>(v8429)
  t467 = extract<39:32>(v8429)
  t468 = extract<31:24>(v8429)
  t469 = extract<23:16>(v8429)
  t470 = extract<15:8>(v8429)
  t471 = extract<63:56>(v8456)
  t472 = extract<55:48>(v8456)
  t473 = extract<47:40>(v8456)
  t474 = extract<39:32>(v8456)
  t475 = extract<31:24>(v8456)
  t476 = extract<23:16>(v8456)
  t477 = extract<15:8>(v8456)
  t478 = (0x756d3106 - extract<31:0>(v8902))
  t479 = extract<31:0>(v8902)
  t480 = extract<31:24>(v8902)
  t481 = extract<23:16>(v8902)
  t482 = extract<15:8>(v8902)
  t483 = extract<7:0>(v8902)
  t484 = extract<31:24>(v8946)
  t485 = extract<23:16>(v8946)
  t486 = extract<15:8>(v8946)
  t487 = extract<7:0>(v8946)
  t488 = extract<31:0>(v8946)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141aaa5a9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1423945f4: mov rbp, rsp
    rbp = v2770;

    // 0x1423945fe: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14239460d: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x14239465c: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x142394685: add r8, rcx
    r8 = v2932;

    // 0x142394698: mov r15, r12
    r15 = v2898;

    // 0x1423946b7: mov r13, r9
    r13 = v3010;

    // 0x1423946be: add r13, rcx
    r13 = v2981;

    // 0x1423946c8: mov rcx, rsi
    rcx = v3031;

    // 0x1423946cf: add rcx, r13
    rcx = v3023;

    // 0x14239470f: mov rdi, rcx
    rdi = v3044;

    // 0x14239471e: mov r14, rcx
    r14 = v3044;

    // 0x142394773: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2898;

    // 0x142394781: mov rdx, r11
    rdx = v3061;

    // 0x1423947a6: mov r15, qword ptr [rbp - 0x28]
    r15 = v2805;

    // 0x1423947e2: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v2673;

    // 0x142394806: mov r9, rcx
    r9 = v3534;

    // 0x142394813: mov rsi, rdi
    rsi = v3505;

    // 0x14239481d: mov rcx, rsi
    rcx = v3554;

    // 0x142394824: mov r8, rsi
    r8 = v3554;

    // 0x142394831: mov r11, r9
    r11 = v3583;

    // 0x14239484c: mov rdx, rdi
    rdx = v3505;

    // 0x142394856: mov rcx, rdx
    rcx = v3625;

    // 0x14239485d: mov rsi, rdx
    rsi = v3625;

    // 0x142394864: shr rsi, cl
    rsi = v3640;

    // 0x142394888: mov rsi, rdi
    rsi = v3505;

    // 0x142394896: mov rcx, rsi
    rcx = v3703;

    // 0x14239489d: mov r9, rsi
    r9 = v3703;

    // 0x1423948d4: mov rsi, rdi
    rsi = v3505;

    // 0x1423948de: mov rcx, rsi
    rcx = v3797;

    // 0x1423948e5: mov r9, rsi
    r9 = v3797;

    // 0x142394925: mov rdi, rbx
    rdi = v3503;

    // 0x142394928: add rax, qword ptr [rbx + 0xc0]
    rax = v2390;

    // 0x142394957: mov r12, r15
    r12 = v3394;

    // 0x14239495e: mov rax, qword ptr [rbx + 0x158]
    rax = v2059;

    // 0x14239497a: imul rsi, rax
    rsi = t1;

    // 0x142394987: mov ebx, esi
    rbx = t2;

    // 0x142394989: shr ebx, cl
    rbx = t3;

    // 0x14239498b: shl ebx, 3
    rbx = t4;

    // 0x14239498e: mov edx, ebx
    rdx = t4;

    // 0x142394990: shl edx, cl
    rdx = t5;

    // 0x142394998: mov r10d, esi
    r10 = t6;

    // 0x14239499b: and r10d, r9d
    r10 = t7;

    // 0x14239499e: shr rsi, 0x20
    rsi = t8;

    // 0x1423949a2: and r9d, esi
    r9 = t9;

    // 0x1423949a5: shr esi, cl
    rsi = t10;

    // 0x1423949a7: shl esi, 3
    rsi = t11;

    // 0x1423949aa: shl esi, cl
    rsi = t12;

    // 0x1423949ac: shr ebx, cl
    rbx = t13;

    // 0x1423949ae: mov r13, qword ptr [rdi + 0x100]
    r13 = v2055;

    // 0x1423949bf: mov rcx, r13
    rcx = v4065;

    // 0x1423949c2: and rcx, rax
    rcx = t14;

    // 0x1423949c5: shl r10d, 3
    r10 = t15;

    // 0x1423949c9: add edx, r10d
    rdx = t16;

    // 0x1423949cc: lea esi, [rsi + r9*8]
    rsi = t17;

    // 0x1423949d0: adc esi, ebx
    rsi = t18;

    // 0x1423949d2: mov r9, rdi
    r9 = v3882;

    // 0x1423949d5: mov r10, qword ptr [rdi]
    r10 = v2710;

    // 0x1423949df: mov r10, qword ptr [rdi + 8]
    r10 = v2048;

    // 0x1423949e7: mov r10, qword ptr [rdi + 0x30]
    r10 = v2050;

    // 0x1423949ef: mov r10, qword ptr [rdi + 0x50]
    r10 = v2054;

    // 0x1423949fa: mov r10, qword ptr [rdi + 0x88]
    r10 = v2058;

    // 0x142394a08: mov r10, qword ptr [rdi + 0xe8]
    r10 = v2051;

    // 0x142394a24: mov rdi, qword ptr [rdi + 0x150]
    rdi = v2403;

    // 0x142394a2f: mov r10, qword ptr [r9 + 0x170]
    r10 = v2049;

    // 0x142394a47: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2940;

    // 0x142394a4f: mov r9, rsi
    r9 = v4099;

    // 0x142394a52: shl r9, 0x20
    r9 = t19;

    // 0x142394a56: mov r11, r13
    r11 = v4065;

    // 0x142394a59: add rdx, r13
    rdx = t20;

    // 0x142394a5c: lea r10, [rdx + r9]
    r10 = t21;

    // 0x142394a60: add rdx, r9
    rdx = t21;

    // 0x142394a63: add rdx, 0x1020
    rdx = t22;

    // 0x142394a6a: mov r9, r13
    r9 = v4065;

    // 0x142394a74: shr r9, 0x21
    r9 = t23;

    // 0x142394a78: shr esi, 1
    rsi = t24;

    // 0x142394a7a: add esi, r9d
    rsi = t25;

    // 0x142394a7d: and r10, rax
    r10 = t26;

    // 0x142394a80: and rdx, rax
    rdx = t27;

    // 0x142394a89: seta r9b
    r9 = t28;

    // 0x142394a90: adc r9d, esi
    r9 = t29;

    // 0x142394a93: shl r9, 0x21
    r9 = t30;

    // 0x142394a9e: sub rdx, r15
    rdx = t31;

    // 0x142394aa1: add rdx, r9
    rdx = t32;

    // 0x142394ab1: lea rsi, [rcx + rdx]
    rsi = v4394;

    // 0x142394ac9: add rsi, rcx
    rsi = v4435;

    // 0x142394ad9: lea rdx, [rsi + rcx]
    rdx = v4457;

    // 0x142394ae0: mov r10, rsi
    r10 = v4455;

    // 0x142394af2: or r10, rdx
    r10 = v4461;

    // 0x142394aff: mov rdx, rsi
    rdx = v4455;

    // 0x142394b02: xor rsi, rdi
    rsi = v4507;

    // 0x142394b09: mov rcx, rsi
    rcx = v4518;

    // 0x142394b10: mov rax, rsi
    rax = v4518;

    // 0x142394b27: mov r9, rdx
    r9 = v4509;

    // 0x142394b2a: xor r9, rsi
    r9 = v4554;

    // 0x142394b31: mov rcx, r9
    rcx = v4565;

    // 0x142394b38: mov r8, r9
    r8 = v4565;

    // 0x142394b54: mov rsi, rdi
    rsi = v4609;

    // 0x142394b89: mov r9, rdx
    r9 = v4509;

    // 0x142394b90: xor r9, rax
    r9 = v4674;

    // 0x142394b97: mov rcx, r9
    rcx = v4696;

    // 0x142394b9e: mov rbx, r9
    rbx = v4696;

    // 0x142394bde: mov rax, rdx
    rax = v4509;

    // 0x142394be1: xor rax, rcx
    rax = v4792;

    // 0x142394be8: mov rdx, rcx
    rdx = v4792;

    // 0x142394beb: mov rcx, rax
    rcx = v4803;

    // 0x142394bf2: mov r9, rax
    r9 = v4803;

    // 0x142394c2c: imul rsi, rcx
    rsi = v4613;

    // 0x142394c30: mov rdx, rcx
    rdx = v4892;

    // 0x142394c43: mov r10, qword ptr [rbp - 0xa0]
    r10 = v2792;

    // 0x142394c4d: mov rcx, rdi
    rcx = v4924;

    // 0x142394c60: mov rcx, r10
    rcx = v4922;

    // 0x142394c76: imul r9, rdx
    r9 = v4944;

    // 0x142394c8a: mov r13, r12
    r13 = v3934;

    // 0x142394c8d: mov r9, rdi
    r9 = v4924;

    // 0x142394ca0: sub r11, r15
    r11 = t33;

    // 0x142394ca3: mov r8, qword ptr [rbp - 0x18]
    r8 = v2885;

    // 0x142394cae: sub rax, r11
    rax = v5037;

    // 0x142394cbe: imul rbx, rdx
    rbx = v5015;

    // 0x142394ce7: add r11, r15
    r11 = v4370;

    // 0x142394d23: imul rsi, rdx
    rsi = v5164;

    // 0x142394d2a: mov rsi, rcx
    rsi = v5194;

    // 0x142394d37: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3505;

    // 0x142394d42: mov rcx, rdi
    rcx = v5215;

    // 0x142394d49: mov rdx, rdi
    rdx = v5215;

    // 0x142394d8a: sub r15, rax
    r15 = v5296;

    // 0x142394d98: add r15, rax
    r15 = v5283;

    // 0x142394dad: mov rax, qword ptr [rbp - 0xa8]
    rax = v4148;

    // 0x142394db4: imul rax, rcx
    rax = t34;

    // 0x142394dbd: mov ecx, eax
    rcx = t35;

    // 0x142394dbf: and ecx, edi
    rcx = t36;

    // 0x142394dc1: mov r14, r9
    r14 = v5143;

    // 0x142394dc4: lea r8d, [r9 + rax]
    r8 = t37;

    // 0x142394dc8: and r8d, edi
    r8 = t38;

    // 0x142394dcb: mov rdx, r9
    rdx = v5143;

    // 0x142394dd2: mov r10, rax
    r10 = v5350;

    // 0x142394dd5: shr r10, 0x15
    r10 = t39;

    // 0x142394dd9: mov r9d, r10d
    r9 = t40;

    // 0x142394ddc: and r9d, edi
    r9 = t41;

    // 0x142394dec: add r10d, edx
    r10 = t42;

    // 0x142394def: mov r13d, r10d
    r13 = t42;

    // 0x142394df2: shl r10, 0x15
    r10 = t43;

    // 0x142394df6: or r8, r10
    r8 = t44;

    // 0x142394df9: and r13d, edi
    r13 = t45;

    // 0x142394dfc: mov rsi, r14
    rsi = v5367;

    // 0x142394e0a: mov rcx, rax
    rcx = v5350;

    // 0x142394e0d: shr rcx, 0x2a
    rcx = t46;

    // 0x142394e11: mov r12d, ecx
    r12 = t47;

    // 0x142394e14: and r12d, edi
    r12 = t48;

    // 0x142394e42: and rdx, r8
    rdx = t49;

    // 0x142394e45: add ecx, r13d
    rcx = t50;

    // 0x142394e48: and edi, ecx
    rdi = t51;

    // 0x142394e4a: shl rcx, 0x2a
    rcx = t52;

    // 0x142394e4e: or rdx, rcx
    rdx = t53;

    // 0x142394e55: shr rax, 0x3f
    rax = t54;

    // 0x142394e59: xor eax, r14d
    rax = t55;

    // 0x142394e5f: seta cl
    rcx = t56;

    // 0x142394e79: xor sil, al
    rsi = t57;

    // 0x142394e7c: movzx eax, sil
    rax = t58;

    // 0x142394e80: shl rax, 0x3f
    rax = t59;

    // 0x142394e84: btr rdx, 0x3f
    rdx = t60;

    // 0x142394e89: or rdx, rax
    rdx = t61;

    // 0x142394e96: mov rsi, rdx
    rsi = v5694;

    // 0x142394e99: xor rsi, rax
    rsi = t62;

    // 0x142394e9c: imul rsi, rax
    rsi = t63;

    // 0x142394ea0: mov rcx, rsi
    rcx = v5712;

    // 0x142394ea3: shr rcx, 0x3c
    rcx = t64;

    // 0x142394ea7: mov rdi, rsi
    rdi = v5712;

    // 0x142394eaa: shr rdi, 0x20
    rdi = t65;

    // 0x142394eae: shr rdi, cl
    rdi = t66;

    // 0x142394eb1: xor rdi, rsi
    rdi = t67;

    // 0x142394eb4: imul rdi, rax
    rdi = t68;

    // 0x142394eb8: mov r8, rdi
    r8 = v5748;

    // 0x142394ec5: mov rdi, rdx
    rdi = v5694;

    // 0x142394ec8: xor rdi, rax
    rdi = t69;

    // 0x142394ecb: imul rdi, rax
    rdi = t70;

    // 0x142394ecf: mov rcx, rdi
    rcx = v5765;

    // 0x142394ed2: shr rcx, 0x3c
    rcx = t71;

    // 0x142394ed6: mov rsi, rdi
    rsi = v5765;

    // 0x142394ed9: shr rsi, 0x20
    rsi = t72;

    // 0x142394edd: shr rsi, cl
    rsi = t73;

    // 0x142394ee0: xor rsi, rdi
    rsi = t74;

    // 0x142394ee3: imul rsi, rax
    rsi = t75;

    // 0x142394ee7: mov rax, r8
    rax = v5752;

    // 0x142394eea: xor rax, rsi
    rax = t76;

    // 0x142394ef4: mov r11, r15
    r11 = v5323;

    // 0x142394ef7: sub rax, r15
    rax = v5807;

    // 0x142394f04: mov r8, rdx
    r8 = v5694;

    // 0x142394f07: xor r8, rdi
    r8 = t77;

    // 0x142394f0a: imul r8, rdi
    r8 = t78;

    // 0x142394f0e: mov rcx, r8
    rcx = v5846;

    // 0x142394f11: shr rcx, 0x3c
    rcx = t79;

    // 0x142394f15: mov r9, r8
    r9 = v5846;

    // 0x142394f18: shr r9, 0x20
    r9 = t80;

    // 0x142394f1c: shr r9, cl
    r9 = t81;

    // 0x142394f29: add rcx, rax
    rcx = t82;

    // 0x142394f2c: mov rbx, rcx
    rbx = v5877;

    // 0x142394f2f: xor r9, r8
    r9 = t83;

    // 0x142394f32: imul r9, rdi
    r9 = t84;

    // 0x142394f36: xor r9, rsi
    r9 = t85;

    // 0x142394f4a: setne cl
    rcx = t86;

    // 0x142394f51: sete dil
    rdi = t87;

    // 0x142394f5f: mov r8, rdx
    r8 = v5694;

    // 0x142394f62: xor r8, rax
    r8 = t88;

    // 0x142394f65: imul r8, rax
    r8 = t89;

    // 0x142394f69: mov rcx, r8
    rcx = v5955;

    // 0x142394f6c: shr rcx, 0x3c
    rcx = t90;

    // 0x142394f70: mov r9, r8
    r9 = v5955;

    // 0x142394f73: shr r9, 0x20
    r9 = t91;

    // 0x142394f77: shr r9, cl
    r9 = t92;

    // 0x142394f7a: xor r9, r8
    r9 = t93;

    // 0x142394f7d: imul r9, rax
    r9 = t94;

    // 0x142394f81: mov r15, qword ptr [rbp - 0x18]
    r15 = v2885;

    // 0x142394f88: xor r9, rsi
    r9 = t95;

    // 0x142394f9d: setne r8b
    r8 = t96;

    // 0x142394fa8: sete al
    rax = t97;

    // 0x142394fb5: xor rdx, r8
    rdx = t98;

    // 0x142394fb8: imul rdx, r8
    rdx = t99;

    // 0x142394fbc: mov rcx, rdx
    rcx = v6059;

    // 0x142394fbf: shr rcx, 0x3c
    rcx = t100;

    // 0x142394fc3: mov r9, rdx
    r9 = v6059;

    // 0x142394fc6: shr r9, 0x20
    r9 = t101;

    // 0x142394fca: shr r9, cl
    r9 = t102;

    // 0x142394fcd: xor r9, rdx
    r9 = t103;

    // 0x142394fd0: imul r9, r8
    r9 = t104;

    // 0x142394fd4: xor r9, rsi
    r9 = t105;

    // 0x142394fe6: setne dl
    rdx = t106;

    // 0x142394ff5: sete cl
    rcx = t107;

    // 0x142394ff8: and ecx, eax
    rcx = t108;

    // 0x142394ffc: mov r10, rcx
    r10 = v6148;

    // 0x14239500d: mov r9, qword ptr [rbp - 0x80]
    r9 = v4200;

    // 0x142395011: mov rdx, r9
    rdx = v6170;

    // 0x142395014: xor rdx, rsi
    rdx = t109;

    // 0x142395017: imul rdx, rsi
    rdx = t110;

    // 0x14239501b: mov rcx, rdx
    rcx = v6181;

    // 0x14239501e: shr rcx, 0x3c
    rcx = t111;

    // 0x142395022: mov rax, rdx
    rax = v6181;

    // 0x142395025: shr rax, 0x20
    rax = t112;

    // 0x142395029: shr rax, cl
    rax = t113;

    // 0x14239502c: xor rax, rdx
    rax = t114;

    // 0x142395039: mov r8, r9
    r8 = v6170;

    // 0x14239503c: xor r8, rdi
    r8 = t115;

    // 0x14239503f: imul r8, rdi
    r8 = t116;

    // 0x142395043: mov rcx, r8
    rcx = v6228;

    // 0x142395046: shr rcx, 0x3c
    rcx = t117;

    // 0x14239504a: mov rdx, r8
    rdx = v6228;

    // 0x14239504d: shr rdx, 0x20
    rdx = t118;

    // 0x142395051: shr rdx, cl
    rdx = t119;

    // 0x142395054: imul rax, rsi
    rax = t120;

    // 0x142395058: xor rdx, r8
    rdx = t121;

    // 0x14239505b: imul rdx, rdi
    rdx = t122;

    // 0x142395063: xor rax, rdx
    rax = t123;

    // 0x142395072: xor rcx, rax
    rcx = t124;

    // 0x14239507c: sete sil
    rsi = t125;

    // 0x142395080: mov r10, r9
    r10 = v6170;

    // 0x142395083: mov rax, r9
    rax = v6170;

    // 0x142395090: xor rax, r8
    rax = t126;

    // 0x142395093: imul rax, r8
    rax = t127;

    // 0x142395097: mov rcx, rax
    rcx = v6325;

    // 0x14239509a: shr rcx, 0x3c
    rcx = t128;

    // 0x14239509e: mov rdi, rax
    rdi = v6325;

    // 0x1423950a1: shr rdi, 0x20
    rdi = t129;

    // 0x1423950a5: shr rdi, cl
    rdi = t130;

    // 0x1423950ab: xor rdi, rax
    rdi = t131;

    // 0x1423950ae: imul rdi, r8
    rdi = t132;

    // 0x1423950b2: xor rdi, rdx
    rdi = t133;

    // 0x1423950c1: xor rcx, rdi
    rcx = t134;

    // 0x1423950cb: sete al
    rax = t135;

    // 0x1423950d8: mov r8, r9
    r8 = v6170;

    // 0x1423950db: xor r8, rdi
    r8 = t136;

    // 0x1423950de: imul r8, rdi
    r8 = t137;

    // 0x1423950e2: mov rcx, r8
    rcx = v6419;

    // 0x1423950e5: shr rcx, 0x3c
    rcx = t138;

    // 0x1423950e9: mov r9, r8
    r9 = v6419;

    // 0x1423950ec: shr r9, 0x20
    r9 = t139;

    // 0x1423950f0: shr r9, cl
    r9 = t140;

    // 0x1423950f3: xor r9, r8
    r9 = t141;

    // 0x1423950f6: imul r9, rdi
    r9 = t142;

    // 0x1423950fa: xor r9, rdx
    r9 = t143;

    // 0x142395107: xor rcx, r9
    rcx = t144;

    // 0x142395116: sete cl
    rcx = t145;

    // 0x142395119: and ecx, eax
    rcx = t146;

    // 0x14239511d: mov r8, rcx
    r8 = v6498;

    // 0x14239512e: mov rdi, r10
    rdi = v6312;

    // 0x142395131: xor rdi, rsi
    rdi = t147;

    // 0x142395134: imul rdi, rsi
    rdi = t148;

    // 0x142395138: mov rcx, rdi
    rcx = v6529;

    // 0x14239513b: shr rcx, 0x3c
    rcx = t149;

    // 0x14239513f: mov rax, rdi
    rax = v6529;

    // 0x142395142: shr rax, 0x20
    rax = t150;

    // 0x142395146: shr rax, cl
    rax = t151;

    // 0x142395149: xor rax, rdi
    rax = t152;

    // 0x14239514c: imul rax, rsi
    rax = t153;

    // 0x142395150: xor rax, rdx
    rax = t154;

    // 0x142395153: sub rax, r11
    rax = v6569;

    // 0x14239515d: sub rax, rbx
    rax = v6576;

    // 0x14239516a: mov r15, qword ptr [rbp - 0x30]
    r15 = v4509;

    // 0x14239516e: mov rsi, r15
    rsi = v6605;

    // 0x142395171: xor rsi, rdx
    rsi = v6603;

    // 0x142395178: mov rcx, rsi
    rcx = v6616;

    // 0x14239517f: mov rdi, rsi
    rdi = v6616;

    // 0x142395193: add r9, rax
    r9 = t155;

    // 0x1423951ac: mov r14, qword ptr [rbp - 0x78]
    r14 = v3936;

    // 0x1423951c1: add rsi, r11
    rsi = v5825;

    // 0x1423951ce: sub r8, rsi
    r8 = v6720;

    // 0x1423951dc: mov rax, rdi
    rax = v6666;

    // 0x1423951df: sub rax, r11
    rax = v6747;

    // 0x1423951e2: sub rax, rbx
    rax = v6749;

    // 0x1423951e5: sub rax, r9
    rax = v6757;

    // 0x1423951e8: sub rax, r8
    rax = v6765;

    // 0x1423951f5: mov r11, r15
    r11 = v6605;

    // 0x1423951f8: xor r11, rdx
    r11 = v6781;

    // 0x1423951ff: mov rcx, r11
    rcx = v6792;

    // 0x142395206: mov rbx, r11
    rbx = v6792;

    // 0x14239520d: shr rbx, cl
    rbx = v6807;

    // 0x14239522e: mov r11, r15
    r11 = v6605;

    // 0x142395231: mov r10, r15
    r10 = v6605;

    // 0x142395234: xor r11, rdx
    r11 = v6842;

    // 0x14239523b: mov rcx, r11
    rcx = v6855;

    // 0x142395242: mov rax, r11
    rax = v6855;

    // 0x142395253: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4903;

    // 0x142395283: mov r11, r15
    r11 = v6605;

    // 0x142395286: xor r11, rdx
    r11 = v6945;

    // 0x14239528d: mov rcx, r11
    rcx = v6956;

    // 0x142395294: mov rbx, r11
    rbx = v6956;

    // 0x1423952c7: mov r14, r15
    r14 = v6605;

    // 0x1423952ca: xor r14, r11
    r14 = v7029;

    // 0x1423952d1: mov rcx, r14
    rcx = v7040;

    // 0x1423952d8: mov rbx, r14
    rbx = v7040;

    // 0x1423952e2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5367;

    // 0x1423952f0: mov r12, qword ptr [rbp - 0x40]
    r12 = v5331;

    // 0x142395323: xor r10, rdx
    r10 = v7130;

    // 0x14239532a: mov rcx, r10
    rcx = v7139;

    // 0x142395331: mov r11, r10
    r11 = v7139;

    // 0x142395348: sub r11, qword ptr [rbp - 0xe0]
    r11 = v7186;

    // 0x14239534f: sub r11, qword ptr [rbp - 0xd8]
    r11 = v7193;

    // 0x142395356: sub r11, r9
    r11 = v7201;

    // 0x142395359: sub r11, r8
    r11 = v7209;

    // 0x14239535c: sub r11, rdi
    r11 = v7217;

    // 0x14239536c: add rsi, qword ptr [rbp - 0xc0]
    rsi = v4109;

    // 0x142395373: add rsi, r8
    rsi = v7243;

    // 0x142395376: add rsi, rdi
    rsi = v7251;

    // 0x14239538a: add rcx, rax
    rcx = v7269;

    // 0x14239539b: mov r10, qword ptr [rbp - 0x28]
    r10 = v2805;

    // 0x1423953ac: mov r11, qword ptr [rbp - 0x48]
    r11 = v4122;

    // 0x1423953b0: imul rdi, r11
    rdi = t156;

    // 0x1423953be: mov rcx, r8
    rcx = v7319;

    // 0x1423953c4: add rdi, rcx
    rdi = t157;

    // 0x1423953c7: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5306;

    // 0x1423953d9: imul rsi, r11
    rsi = t158;

    // 0x1423953dd: add rsi, rcx
    rsi = t159;

    // 0x1423953e0: sub rsi, rdi
    rsi = v7351;

    // 0x1423953e3: mov r12, qword ptr [rbp - 0x70]
    r12 = v6148;

    // 0x1423953e7: mov r9, r12
    r9 = v7367;

    // 0x1423953ea: or r9, qword ptr [rbp - 0x18]
    r9 = v6498;

    // 0x1423953f2: add rax, rdi
    rax = v7304;

    // 0x1423953f5: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5107;

    // 0x1423953ff: sub rdx, rsi
    rdx = v7392;

    // 0x142395405: add rcx, r11
    rcx = t160;

    // 0x142395408: sub rcx, rdi
    rcx = v7416;

    // 0x14239540b: sub rcx, rsi
    rcx = v7424;

    // 0x14239540e: add rax, rsi
    rax = v7382;

    // 0x142395411: mov rsi, rdx
    rsi = v7408;

    // 0x142395414: mov rdi, qword ptr [rbp - 8]
    rdi = v6730;

    // 0x14239541c: sub rcx, rsi
    rcx = v7432;

    // 0x14239541f: sub rdx, rsi
    rdx = v7408;

    // 0x142395422: add rax, rsi
    rax = v7440;

    // 0x142395425: mov r13, qword ptr [rbp - 0x20]
    r13 = v6897;

    // 0x14239542d: sub rdx, rcx
    rdx = v7464;

    // 0x142395430: add rax, rcx
    rax = v7472;

    // 0x142395444: add rcx, rdx
    rcx = v7504;

    // 0x142395458: mov rsi, r10
    rsi = v7302;

    // 0x14239545b: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4135;

    // 0x14239545f: sub rax, rcx
    rax = t161;

    // 0x14239546c: add rdx, rax
    rdx = t162;

    // 0x14239546f: mov rax, qword ptr [rbp - 0x118]
    rax = v4763;

    // 0x142395476: or rax, qword ptr [rbp - 0x120]
    rax = v4645;

    // 0x14239547d: or rax, qword ptr [rbp - 0x110]
    rax = v4863;

    // 0x14239549c: add rdx, rcx
    rdx = v7546;

    // 0x1423954a3: mov r10, rbx
    r10 = v7339;

    // 0x1423954a6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4148;

    // 0x1423954d0: add r10, rcx
    r10 = v7643;

    // 0x1423954dd: imul rax, rcx
    rax = t163;

    // 0x1423954e1: add rax, r14
    rax = v7678;

    // 0x1423954e8: imul rdi, rcx
    rdi = t164;

    // 0x1423954ec: sub r14, rax
    r14 = v7658;

    // 0x1423954ef: add rdi, r14
    rdi = v7694;

    // 0x1423954fc: imul r11, rcx
    r11 = t165;

    // 0x142395500: add r11, r14
    r11 = v7716;

    // 0x142395503: sub r14, rcx
    r14 = t166;

    // 0x142395506: add rax, r10
    rax = v7668;

    // 0x142395509: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6498;

    // 0x14239551e: add r14, r10
    r14 = t167;

    // 0x142395521: sub r14, rdi
    r14 = v7759;

    // 0x142395524: sub r11, rdi
    r11 = v7720;

    // 0x142395527: add rax, rdi
    rax = v7736;

    // 0x142395534: add r14, rcx
    r14 = t168;

    // 0x142395537: mov rdi, r14
    rdi = v7793;

    // 0x14239553a: mov r12, qword ptr [rbp - 8]
    r12 = v6730;

    // 0x142395542: sub r11, rdi
    r11 = v7775;

    // 0x142395545: sub r14, rdi
    r14 = v7793;

    // 0x142395548: add rax, rdi
    rax = v7783;

    // 0x14239554f: sub r14, r11
    r14 = v7817;

    // 0x142395552: add rax, r11
    rax = v7825;

    // 0x142395559: add rax, r14
    rax = v7845;

    // 0x14239555c: mov r11, r13
    r11 = v7480;

    // 0x14239555f: mov rsi, r13
    rsi = v7480;

    // 0x142395562: or r11, r12
    r11 = v7803;

    // 0x142395565: mov rcx, qword ptr [rbp - 0x178]
    rcx = v2855;

    // 0x14239556c: mov rbx, rcx
    rbx = v7876;

    // 0x14239556f: or rbx, rdx
    rbx = v7878;

    // 0x142395572: or rbx, r15
    rbx = v7880;

    // 0x142395575: or rbx, r11
    rbx = v7887;

    // 0x142395578: or r11, r15
    r11 = v7168;

    // 0x14239557b: mov rdx, r15
    rdx = v7168;

    // 0x14239558c: mov r14, qword ptr [rbp - 0x148]
    r14 = v4161;

    // 0x142395593: imul rdi, r14
    rdi = t169;

    // 0x14239559b: add rdi, r14
    rdi = v7923;

    // 0x14239559e: mov r14, qword ptr [rbp - 0x38]
    r14 = v5929;

    // 0x1423955a2: or r14, qword ptr [rbp - 0x90]
    r14 = t170;

    // 0x1423955a9: or rbx, qword ptr [rbp - 0x88]
    rbx = t171;

    // 0x1423955b0: or rbx, r14
    rbx = t172;

    // 0x1423955bd: imul r15, rbx
    r15 = t173;

    // 0x1423955cb: add r14, r15
    r14 = t174;

    // 0x1423955ce: mov rbx, qword ptr [rbp - 0x150]
    rbx = v4174;

    // 0x1423955d5: sub r10, rbx
    r10 = t175;

    // 0x1423955e2: add r10, r15
    r10 = t176;

    // 0x1423955e9: add r10, rbx
    r10 = v7980;

    // 0x1423955f6: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2898;

    // 0x14239560f: mov r13, qword ptr [rbp - 0x158]
    r13 = v3583;

    // 0x142395619: or r9, qword ptr [rbp - 0x10]
    r9 = v5306;

    // 0x142395621: add r15, r13
    r15 = v8026;

    // 0x142395627: mov r13, r8
    r13 = v8055;

    // 0x142395631: add r15, r13
    r15 = v8047;

    // 0x142395634: sub rbx, r13
    rbx = v8069;

    // 0x142395637: sub r8, r13
    r8 = v8055;

    // 0x14239563e: add r15, rbx
    r15 = v8077;

    // 0x142395641: sub r8, rbx
    r8 = v8093;

    // 0x142395648: add r8, r15
    r8 = v8105;

    // 0x14239564b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v6468;

    // 0x142395652: or rsi, qword ptr [rbp - 0xf8]
    rsi = t177;

    // 0x142395659: mov rdx, qword ptr [rbp - 0x28]
    rdx = v2805;

    // 0x142395663: mov r12, qword ptr [rbp - 0xa0]
    r12 = v2792;

    // 0x14239566a: imul r14, r12
    r14 = t178;

    // 0x14239566e: mov r15, qword ptr [rbp - 0x130]
    r15 = v4065;

    // 0x142395675: mov rdx, qword ptr [rbp - 0x98]
    rdx = v5367;

    // 0x14239567c: sub r15, rdx
    r15 = v8154;

    // 0x14239567f: mov rbx, rcx
    rbx = v7876;

    // 0x142395685: or rsi, qword ptr [rbp - 0xf0]
    rsi = t179;

    // 0x14239568c: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2673;

    // 0x142395693: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7281;

    // 0x14239569a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7516;

    // 0x1423956a2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7622;

    // 0x1423956ca: mov r10, rcx
    r10 = v8182;

    // 0x1423956cd: setne al
    rax = t180;

    // 0x1423956d0: mov rdi, qword ptr [rbp - 0x90]
    rdi = v6035;

    // 0x1423956d7: or dil, byte ptr [rbp - 0x88]
    rdi = t181;

    // 0x1423956de: mov rsi, rbx
    rsi = v8166;

    // 0x1423956e1: or al, sil
    rax = t182;

    // 0x1423956e4: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5929;

    // 0x1423956e8: or cl, sil
    rcx = t183;

    // 0x1423956eb: or cl, dil
    rcx = t184;

    // 0x1423956ee: and al, r13b
    rax = t185;

    // 0x1423956f1: movzx esi, cl
    rsi = t186;

    // 0x1423956f4: movzx eax, al
    rax = t187;

    // 0x1423956f7: and eax, esi
    rax = t188;

    // 0x1423956f9: or rax, r11
    rax = v8332;

    // 0x1423956fc: mov rcx, r15
    rcx = v8158;

    // 0x1423956ff: imul rcx, rax
    rcx = t189;

    // 0x142395703: add rcx, rdx
    rcx = v8348;

    // 0x142395717: imul rsi, rax
    rsi = t190;

    // 0x142395725: add rax, rsi
    rax = t191;

    // 0x142395737: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7168;

    // 0x14239573b: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7591;

    // 0x14239573f: or rcx, rdx
    rcx = v8404;

    // 0x14239574c: imul rax, rcx
    rax = v8413;

    // 0x14239575d: imul rcx, qword ptr [rbp - 0x80]
    rcx = v4200;

    // 0x142395769: mov rax, qword ptr [rbp - 0x170]
    rax = v3938;

    // 0x14239577a: imul rcx, rax
    rcx = t192;

    // 0x142395782: add rcx, rax
    rcx = v8444;

    // 0x14239579d: mov rsi, qword ptr [rbp - 0x168]
    rsi = v4213;

    // 0x1423957a4: sub rsi, rax
    rsi = t193;

    // 0x1423957b1: add rsi, rcx
    rsi = t194;

    // 0x1423957b8: mov rdi, qword ptr [rbp - 0x140]
    rdi = v5090;

    // 0x1423957c2: sub rdi, r9
    rdi = v8518;

    // 0x1423957c8: mov rcx, rdi
    rcx = v8534;

    // 0x1423957cb: sub rsi, r9
    rsi = v8504;

    // 0x1423957ce: add r9, rax
    r9 = v8484;

    // 0x1423957d1: mov rax, rdi
    rax = v8534;

    // 0x1423957d4: mov r14, qword ptr [rbp - 8]
    r14 = v6730;

    // 0x1423957dc: sub rsi, rax
    rsi = v8544;

    // 0x1423957df: sub rcx, rax
    rcx = v8542;

    // 0x1423957e2: add r9, rax
    r9 = v8552;

    // 0x1423957e5: mov r15, qword ptr [rbp - 0x20]
    r15 = v6897;

    // 0x1423957ed: sub rcx, rsi
    rcx = v8576;

    // 0x1423957f0: add r9, rsi
    r9 = v8584;

    // 0x142395804: mov r11, rdx
    r11 = v8402;

    // 0x142395807: add rax, rcx
    rax = v8616;

    // 0x14239581b: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4109;

    // 0x14239583d: mov r8, qword ptr [rbp - 0x10]
    r8 = v5306;

    // 0x14239584e: mov r9, qword ptr [rbp - 0x70]
    r9 = v6148;

    // 0x1423958c9: add rax, qword ptr [rbp - 0x128]
    rax = t195;

    // 0x1423958d4: sub ecx, eax
    rcx = t196;

    // 0x1423958d9: add ecx, eax
    rcx = t197;

    // 0x1423958e2: shr rax, 0x20
    rax = t198;

    // 0x142395909: add rax, rcx
    rax = v8966;

    // 0x142395910: sub rcx, rax
    rcx = v8962;

    // 0x14239591d: add rdx, rcx
    rdx = v8988;

    // 0x142395924: sub rcx, rdx
    rcx = v8980;

    // 0x142395931: add rsi, rcx
    rsi = v9010;

    // 0x142395939: sub rcx, rsi
    rcx = v9002;

    // 0x142395946: add rdi, rcx
    rdi = v9032;

    // 0x14239594d: sub rcx, rdi
    rcx = v9024;

    // 0x14239595a: add r8, rcx
    r8 = v9054;

    // 0x142395961: sub rcx, r8
    rcx = v9046;

    // 0x14239596e: add r9, rcx
    r9 = v9076;

    // 0x142395975: add rax, qword ptr [rbp - 0x180]
    rax = v3884;

    // 0x14239597c: add rax, rdx
    rax = v9090;

    // 0x14239597f: add rax, rsi
    rax = v9098;

    // 0x142395982: add rax, rdi
    rax = v9106;

    // 0x142395985: add rax, r8
    rax = v9114;

    // 0x142395988: add rax, r9
    rax = v9122;

    // 0x14239599c: mov r12, r10
    r12 = v8278;

    // 0x1423959a6: pop rbp
    rbp = v2057;

    // 0x140496121: mov rsp, r12
    rsp = v9156;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8197;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8210;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7857;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7933;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8004;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8125;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8352;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8387;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8429;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8456;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8630;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140496131: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t199;
    *(uint8_t*)0x7fff001fee4e = t200;
    *(uint8_t*)0x7fff001fee4d = t201;
    *(uint8_t*)0x7fff001fee4c = t202;
    *(uint8_t*)0x7fff001fee4b = t203;
    *(uint8_t*)0x7fff001fee4a = t204;
    *(uint8_t*)0x7fff001fee49 = t205;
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
    *(uint8_t*)0x7fff001fee77 = t206;
    *(uint8_t*)0x7fff001fee76 = t207;
    *(uint8_t*)0x7fff001fee75 = t208;
    *(uint8_t*)0x7fff001fee74 = t209;
    *(uint8_t*)0x7fff001fee73 = t210;
    *(uint8_t*)0x7fff001fee72 = t211;
    *(uint8_t*)0x7fff001fee71 = t212;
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
    *(uint8_t*)0x7fff001fee97 = t213;
    *(uint8_t*)0x7fff001fee96 = t214;
    *(uint8_t*)0x7fff001fee95 = t215;
    *(uint8_t*)0x7fff001fee94 = t216;
    *(uint8_t*)0x7fff001fee93 = t217;
    *(uint8_t*)0x7fff001fee92 = t218;
    *(uint8_t*)0x7fff001fee91 = t219;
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
    *(uint8_t*)0x7fff001feecf = t220;
    *(uint8_t*)0x7fff001feece = t221;
    *(uint8_t*)0x7fff001feecd = t222;
    *(uint8_t*)0x7fff001feecc = t223;
    *(uint8_t*)0x7fff001feecb = t224;
    *(uint8_t*)0x7fff001feeca = t225;
    *(uint8_t*)0x7fff001feec9 = t226;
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
    *(uint8_t*)0x7fff001fee27 = t227;
    *(uint8_t*)0x7fff001fee26 = t228;
    *(uint8_t*)0x7fff001fee25 = t229;
    *(uint8_t*)0x7fff001fee24 = t230;
    *(uint8_t*)0x7fff001fee23 = t231;
    *(uint8_t*)0x7fff001fee22 = t232;
    *(uint8_t*)0x7fff001fee21 = t233;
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
    *(uint8_t*)0x7fff001fef2f = t234;
    *(uint8_t*)0x7fff001fef2e = t235;
    *(uint8_t*)0x7fff001fef2d = t236;
    *(uint8_t*)0x7fff001fef2c = t237;
    *(uint8_t*)0x7fff001fef2b = t238;
    *(uint8_t*)0x7fff001fef2a = t239;
    *(uint8_t*)0x7fff001fef29 = t240;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t241;
    *(uint8_t*)0x7fff001fef3e = t242;
    *(uint8_t*)0x7fff001fef3d = t243;
    *(uint8_t*)0x7fff001fef3c = t244;
    *(uint8_t*)0x7fff001fef3b = t245;
    *(uint8_t*)0x7fff001fef3a = t246;
    *(uint8_t*)0x7fff001fef39 = t247;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t248;
    *(uint8_t*)0x7fff001fef46 = t249;
    *(uint8_t*)0x7fff001fef45 = t250;
    *(uint8_t*)0x7fff001fef44 = t251;
    *(uint8_t*)0x7fff001fef43 = t252;
    *(uint8_t*)0x7fff001fef42 = t253;
    *(uint8_t*)0x7fff001fef41 = t254;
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
    *(uint8_t*)0x7fff001fef67 = t255;
    *(uint8_t*)0x7fff001fef66 = t256;
    *(uint8_t*)0x7fff001fef65 = t257;
    *(uint8_t*)0x7fff001fef64 = t258;
    *(uint8_t*)0x7fff001fef63 = t259;
    *(uint8_t*)0x7fff001fef62 = t260;
    *(uint8_t*)0x7fff001fef61 = t261;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t262;
    *(uint8_t*)0x7fff001fef96 = t263;
    *(uint8_t*)0x7fff001fef95 = t264;
    *(uint8_t*)0x7fff001fef94 = t265;
    *(uint8_t*)0x7fff001fef93 = t266;
    *(uint8_t*)0x7fff001fef92 = t267;
    *(uint8_t*)0x7fff001fef91 = t268;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t269;
    *(uint8_t*)0x7fff001fef9e = t270;
    *(uint8_t*)0x7fff001fef9d = t271;
    *(uint8_t*)0x7fff001fef9c = t272;
    *(uint8_t*)0x7fff001fef9b = t273;
    *(uint8_t*)0x7fff001fef9a = t274;
    *(uint8_t*)0x7fff001fef99 = t275;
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
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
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

    // 0x1403969bb: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141aaa5ba: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141aaa5cb: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1423945f3: push rbp
    *(uint8_t*)0x7fff001fee37 = t255;
    *(uint8_t*)0x7fff001fee36 = t256;
    *(uint8_t*)0x7fff001fee35 = t257;
    *(uint8_t*)0x7fff001fee34 = t258;
    *(uint8_t*)0x7fff001fee33 = t259;
    *(uint8_t*)0x7fff001fee32 = t260;
    *(uint8_t*)0x7fff001fee31 = t261;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142394606: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x142394615: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x1b;
    *(uint8_t*)0x7fff001fee0e = 0x2b;
    *(uint8_t*)0x7fff001fee0d = 0x6f;
    *(uint8_t*)0x7fff001fee0c = 0x8e;
    *(uint8_t*)0x7fff001fee0b = 0xd9;
    *(uint8_t*)0x7fff001fee0a = 0xea;
    *(uint8_t*)0x7fff001fee09 = 0x6b;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x142394619: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x142394639: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdd1230895234a3af;

    // 0x14239463f: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v2855;

    // 0x142394652: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdd1230895234a3b0;

    // 0x142394658: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v2885;

    // 0x142394688: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2940;

    // 0x142394691: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v2898;

    // 0x1423946a5: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v2981;

    // 0x14239471b: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14239472e: cmp r10d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394734: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xf8b1865;

    // 0x14239478b: cmp qword ptr [rbp - 8], r13
    *(bytes<0>*)<sym> = v2981;

    // 0x142394798: cmp r13, r11
    *(bytes<0>*)<sym> = v3054;

    // 0x1423947bc: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423947c7: test r14d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1423947df: cmp edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0xd8b71a5;

    // 0x142394834: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x15;
    *(uint8_t*)0x7fff001fecde = 0xd8;
    *(uint8_t*)0x7fff001fecdd = 0xb7;
    *(uint8_t*)0x7fff001fecdc = 0x1a;
    *(uint8_t*)0x7fff001fecdb = 0x5f;
    *(uint8_t*)0x7fff001fecda = 0x8b;
    *(uint8_t*)0x7fff001fecd9 = 0x18;
    *(uint64_t*)0x7fff001fecd8 = v3583;

    // 0x14239488b: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3505;

    // 0x1423948ae: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3610;

    // 0x142394903: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe2ad257cab9d3d3;

    // 0x142394910: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3858;

    // 0x14239492f: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v3884;

    // 0x142394940: cmp r15, rax
    *(bytes<0>*)<sym> = 0x79e47ea82aa5c3ab;

    // 0x142394954: cmp r15, rax
    *(bytes<0>*)<sym> = 0x79e47ea82aa5c3ac;

    // 0x142394965: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t283;
    *(uint8_t*)0x7fff001fecc6 = t284;
    *(uint8_t*)0x7fff001fecc5 = t285;
    *(uint8_t*)0x7fff001fecc4 = t286;
    *(uint8_t*)0x7fff001fecc3 = t287;
    *(uint8_t*)0x7fff001fecc2 = t288;
    *(uint8_t*)0x7fff001fecc1 = t289;
    *(uint64_t*)0x7fff001fecc0 = v3938;

    // 0x142394987: mov ebx, esi
    *(bytes<0>*)<sym> = t290;

    // 0x142394989: shr ebx, cl
    *(bytes<0>*)<sym> = t291;

    // 0x14239498b: shl ebx, 3
    *(bytes<0>*)<sym> = t292;

    // 0x142394990: shl edx, cl
    *(bytes<0>*)<sym> = t293;

    // 0x142394998: mov r10d, esi
    *(bytes<0>*)<sym> = t290;

    // 0x14239499b: and r10d, r9d
    *(bytes<0>*)<sym> = t294;

    // 0x1423949a2: and r9d, esi
    *(bytes<0>*)<sym> = t295;

    // 0x1423949a5: shr esi, cl
    *(bytes<0>*)<sym> = t296;

    // 0x1423949a7: shl esi, 3
    *(bytes<0>*)<sym> = t297;

    // 0x1423949aa: shl esi, cl
    *(bytes<0>*)<sym> = t298;

    // 0x1423949ac: shr ebx, cl
    *(bytes<0>*)<sym> = t299;

    // 0x1423949c5: shl r10d, 3
    *(bytes<0>*)<sym> = t300;

    // 0x1423949c9: add edx, r10d
    *(bytes<0>*)<sym> = t301;

    // 0x1423949cc: lea esi, [rsi + r9*8]
    *(bytes<0>*)<sym> = t302;

    // 0x1423949d0: adc esi, ebx
    *(bytes<0>*)<sym> = t303;

    // 0x1423949d8: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x2d;
    *(uint8_t*)0x7fff001fed76 = 0x3c;
    *(uint8_t*)0x7fff001fed75 = 0xb0;
    *(uint8_t*)0x7fff001fed74 = 0x43;
    *(uint8_t*)0x7fff001fed73 = 0x6a;
    *(uint8_t*)0x7fff001fed72 = 0x6a;
    *(uint8_t*)0x7fff001fed71 = 0x58;
    *(uint64_t*)0x7fff001fed70 = v4109;

    // 0x1423949e3: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t304;
    *(uint8_t*)0x7fff001fedee = t305;
    *(uint8_t*)0x7fff001feded = t306;
    *(uint8_t*)0x7fff001fedec = t307;
    *(uint8_t*)0x7fff001fedeb = t308;
    *(uint8_t*)0x7fff001fedea = t309;
    *(uint8_t*)0x7fff001fede9 = t310;
    *(uint64_t*)0x7fff001fede8 = v4122;

    // 0x1423949eb: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t311;
    *(uint8_t*)0x7fff001fede6 = t312;
    *(uint8_t*)0x7fff001fede5 = t313;
    *(uint8_t*)0x7fff001fede4 = t314;
    *(uint8_t*)0x7fff001fede3 = t315;
    *(uint8_t*)0x7fff001fede2 = t316;
    *(uint8_t*)0x7fff001fede1 = t317;
    *(uint64_t*)0x7fff001fede0 = v4135;

    // 0x1423949f3: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = t318;
    *(uint8_t*)0x7fff001fed8e = t319;
    *(uint8_t*)0x7fff001fed8d = t320;
    *(uint8_t*)0x7fff001fed8c = t321;
    *(uint8_t*)0x7fff001fed8b = t322;
    *(uint8_t*)0x7fff001fed8a = t323;
    *(uint8_t*)0x7fff001fed89 = t324;
    *(uint64_t*)0x7fff001fed88 = v4148;

    // 0x142394a01: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001fecef = t325;
    *(uint8_t*)0x7fff001fecee = t326;
    *(uint8_t*)0x7fff001feced = t327;
    *(uint8_t*)0x7fff001fecec = t328;
    *(uint8_t*)0x7fff001feceb = t329;
    *(uint8_t*)0x7fff001fecea = t330;
    *(uint8_t*)0x7fff001fece9 = t331;
    *(uint64_t*)0x7fff001fece8 = v4161;

    // 0x142394a0f: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t332;
    *(uint8_t*)0x7fff001fece6 = t333;
    *(uint8_t*)0x7fff001fece5 = t334;
    *(uint8_t*)0x7fff001fece4 = t335;
    *(uint8_t*)0x7fff001fece3 = t336;
    *(uint8_t*)0x7fff001fece2 = t337;
    *(uint8_t*)0x7fff001fece1 = t338;
    *(uint64_t*)0x7fff001fece0 = v4174;

    // 0x142394a1d: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v4187;

    // 0x142394a2b: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = t339;
    *(uint8_t*)0x7fff001fedb6 = t340;
    *(uint8_t*)0x7fff001fedb5 = t341;
    *(uint8_t*)0x7fff001fedb4 = t342;
    *(uint8_t*)0x7fff001fedb3 = t343;
    *(uint8_t*)0x7fff001fedb2 = t344;
    *(uint8_t*)0x7fff001fedb1 = t345;
    *(uint64_t*)0x7fff001fedb0 = v4200;

    // 0x142394a36: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t346;
    *(uint8_t*)0x7fff001fecce = t347;
    *(uint8_t*)0x7fff001feccd = t348;
    *(uint8_t*)0x7fff001feccc = t349;
    *(uint8_t*)0x7fff001feccb = t350;
    *(uint8_t*)0x7fff001fecca = t351;
    *(uint8_t*)0x7fff001fecc9 = t352;
    *(uint64_t*)0x7fff001fecc8 = v4213;

    // 0x142394a4b: mov qword ptr [r9 + rdi], r11
    *(uint8_t*)0x7fff001ff00f = 0x15;
    *(uint8_t*)0x7fff001ff00e = 0xd8;
    *(uint8_t*)0x7fff001ff00d = 0xb7;
    *(uint8_t*)0x7fff001ff00c = 0x1a;
    *(uint8_t*)0x7fff001ff00b = 0x5f;
    *(uint8_t*)0x7fff001ff00a = 0x8b;
    *(uint8_t*)0x7fff001ff009 = 0x18;
    *(uint64_t*)0x7fff001ff008 = v3590;

    // 0x142394a6d: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = t353;
    *(uint8_t*)0x7fff001fed06 = t354;
    *(uint8_t*)0x7fff001fed05 = t355;
    *(uint8_t*)0x7fff001fed04 = t356;
    *(uint8_t*)0x7fff001fed03 = t357;
    *(uint8_t*)0x7fff001fed02 = t358;
    *(uint8_t*)0x7fff001fed01 = t359;
    *(uint64_t*)0x7fff001fed00 = v4065;

    // 0x142394a78: shr esi, 1
    *(bytes<0>*)<sym> = t360;

    // 0x142394a7a: add esi, r9d
    *(bytes<0>*)<sym> = t361;

    // 0x142394a86: cmp rcx, r10
    *(bytes<0>*)<sym> = t362;

    // 0x142394a8d: cmp rdx, r10
    *(bytes<0>*)<sym> = t363;

    // 0x142394a90: adc r9d, esi
    *(bytes<0>*)<sym> = t364;

    // 0x142394abc: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394ae7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394b6f: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4645;

    // 0x142394b7c: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint8_t*)0x7fff001fedd0 = 0x1;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x142394b8c: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4509;

    // 0x142394baf: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v4605;

    // 0x142394bc5: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4763;

    // 0x142394bd1: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint32_t*)0x7fff001fedcc = 0x1;

    // 0x142394c18: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4863;

    // 0x142394c27: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint32_t*)0x7fff001fedd4 = 0x1;

    // 0x142394cc2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v4903;

    // 0x142394cd1: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5090;

    // 0x142394ce0: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5107;

    // 0x142394cee: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3936;

    // 0x142394d5e: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xa0;
    *(uint8_t*)0x7fff001fecfe = 0x5b;
    *(uint8_t*)0x7fff001fecfd = 0xa3;
    *(uint8_t*)0x7fff001fecfc = 0xd3;
    *(uint8_t*)0x7fff001fecfb = 0x6a;
    *(uint8_t*)0x7fff001fecfa = 0x67;
    *(uint8_t*)0x7fff001fecf9 = 0xe8;
    *(uint64_t*)0x7fff001fecf8 = v5255;

    // 0x142394d90: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5306;

    // 0x142394d9f: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5331;

    // 0x142394dbd: mov ecx, eax
    *(bytes<0>*)<sym> = t365;

    // 0x142394dbf: and ecx, edi
    *(bytes<0>*)<sym> = t366;

    // 0x142394dc4: lea r8d, [r9 + rax]
    *(bytes<0>*)<sym> = t365;

    // 0x142394dc8: and r8d, edi
    *(bytes<0>*)<sym> = t367;

    // 0x142394dd9: mov r9d, r10d
    *(bytes<0>*)<sym> = t368;

    // 0x142394ddc: and r9d, edi
    *(bytes<0>*)<sym> = t369;

    // 0x142394de2: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394dec: add r10d, edx
    *(bytes<0>*)<sym> = t368;

    // 0x142394df9: and r13d, edi
    *(bytes<0>*)<sym> = t370;

    // 0x142394dff: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5367;

    // 0x142394e11: mov r12d, ecx
    *(bytes<0>*)<sym> = t371;

    // 0x142394e14: and r12d, edi
    *(bytes<0>*)<sym> = t372;

    // 0x142394e19: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394e22: test edx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394e45: add ecx, r13d
    *(bytes<0>*)<sym> = t371;

    // 0x142394e48: and edi, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x142394e59: xor eax, r14d
    *(bytes<0>*)<sym> = t374;

    // 0x142394e5c: cmp r12d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394e68: test r13d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142394e7c: movzx eax, sil
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x142394eed: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t377;
    *(uint8_t*)0x7fff001fed0e = t378;
    *(uint8_t*)0x7fff001fed0d = t379;
    *(uint8_t*)0x7fff001fed0c = t380;
    *(uint8_t*)0x7fff001fed0b = t381;
    *(uint8_t*)0x7fff001fed0a = t382;
    *(uint8_t*)0x7fff001fed09 = t383;
    *(uint64_t*)0x7fff001fed08 = v5807;

    // 0x142394f47: cmp r9, rax
    *(bytes<0>*)<sym> = t384;

    // 0x142394f4d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5929;

    // 0x142394f9a: cmp r9, rcx
    *(bytes<0>*)<sym> = t385;

    // 0x142394fa1: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6035;

    // 0x142394fe3: cmp r9, rcx
    *(bytes<0>*)<sym> = t386;

    // 0x142394fe9: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6123;

    // 0x142394ff8: and ecx, eax
    *(bytes<0>*)<sym> = t387;

    // 0x142394fff: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6148;

    // 0x142395075: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v6292;

    // 0x1423950c4: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t395;
    *(uint8_t*)0x7fff001fed46 = t396;
    *(uint8_t*)0x7fff001fed45 = t397;
    *(uint8_t*)0x7fff001fed44 = t398;
    *(uint8_t*)0x7fff001fed43 = t399;
    *(uint8_t*)0x7fff001fed42 = t400;
    *(uint8_t*)0x7fff001fed41 = t401;
    *(uint64_t*)0x7fff001fed40 = v6388;

    // 0x14239510a: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t402;
    *(uint8_t*)0x7fff001fed4e = t403;
    *(uint8_t*)0x7fff001fed4d = t404;
    *(uint8_t*)0x7fff001fed4c = t405;
    *(uint8_t*)0x7fff001fed4b = t406;
    *(uint8_t*)0x7fff001fed4a = t407;
    *(uint8_t*)0x7fff001fed49 = t408;
    *(uint64_t*)0x7fff001fed48 = v6468;

    // 0x142395119: and ecx, eax
    *(bytes<0>*)<sym> = t409;

    // 0x142395120: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6498;

    // 0x142395156: mov qword ptr [rbp - 0xd8], rbx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v6272;

    // 0x1423951a1: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0xc6;
    *(uint8_t*)0x7fff001fed36 = 0x6b;
    *(uint8_t*)0x7fff001fed35 = 0xb7;
    *(uint8_t*)0x7fff001fed34 = 0x7d;
    *(uint8_t*)0x7fff001fed33 = 0x2b;
    *(uint8_t*)0x7fff001fed32 = 0x81;
    *(uint8_t*)0x7fff001fed31 = 0x31;
    *(uint64_t*)0x7fff001fed30 = v6666;

    // 0x1423951ba: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5825;

    // 0x1423951d4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6730;

    // 0x14239525a: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6897;

    // 0x142395272: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x65644bdb93b91955;

    // 0x1423952b7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x8930b233ec5d938d;

    // 0x1423952f4: mov qword ptr [r12 + r15], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7069;

    // 0x14239530f: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd4198c034557e2ae;

    // 0x14239538d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0xa7;
    *(uint8_t*)0x7fff001fee06 = 0xd1;
    *(uint8_t*)0x7fff001fee05 = 0xc7;
    *(uint8_t*)0x7fff001fee04 = 0x6a;
    *(uint8_t*)0x7fff001fee03 = 0x4f;
    *(uint8_t*)0x7fff001fee02 = 0xea;
    *(uint8_t*)0x7fff001fee01 = 0x88;
    *(uint64_t*)0x7fff001fee00 = v7281;

    // 0x142395447: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7516;

    // 0x14239548e: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7591;

    // 0x14239549f: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t410;
    *(uint8_t*)0x7fff001fede6 = t411;
    *(uint8_t*)0x7fff001fede5 = t412;
    *(uint8_t*)0x7fff001fede4 = t413;
    *(uint8_t*)0x7fff001fede3 = t414;
    *(uint8_t*)0x7fff001fede2 = t415;
    *(uint8_t*)0x7fff001fede1 = t416;
    *(uint64_t*)0x7fff001fede0 = v7622;

    // 0x14239557e: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7168;

    // 0x142395697: mov qword ptr [rcx], rsi
    *(uint8_t*)0x7fff001fee47 = 0xa7;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0xc7;
    *(uint8_t*)0x7fff001fee44 = 0x6a;
    *(uint8_t*)0x7fff001fee43 = 0x4f;
    *(uint8_t*)0x7fff001fee42 = 0xea;
    *(uint8_t*)0x7fff001fee41 = 0x88;
    *(uint64_t*)0x7fff001fee40 = v8184;

    // 0x14239569e: mov qword ptr [rcx + 8], rsi
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8197;

    // 0x1423956a6: mov qword ptr [rcx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t417;
    *(uint8_t*)0x7fff001fee76 = t418;
    *(uint8_t*)0x7fff001fee75 = t419;
    *(uint8_t*)0x7fff001fee74 = t420;
    *(uint8_t*)0x7fff001fee73 = t421;
    *(uint8_t*)0x7fff001fee72 = t422;
    *(uint8_t*)0x7fff001fee71 = t423;
    *(uint64_t*)0x7fff001fee70 = v8210;

    // 0x1423956aa: mov qword ptr [rcx + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t424;
    *(uint8_t*)0x7fff001fee96 = t425;
    *(uint8_t*)0x7fff001fee95 = t426;
    *(uint8_t*)0x7fff001fee94 = t427;
    *(uint8_t*)0x7fff001fee93 = t428;
    *(uint8_t*)0x7fff001fee92 = t429;
    *(uint8_t*)0x7fff001fee91 = t430;
    *(uint64_t*)0x7fff001fee90 = v7857;

    // 0x1423956ae: mov qword ptr [rcx + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t431;
    *(uint8_t*)0x7fff001feece = t432;
    *(uint8_t*)0x7fff001feecd = t433;
    *(uint8_t*)0x7fff001feecc = t434;
    *(uint8_t*)0x7fff001feecb = t435;
    *(uint8_t*)0x7fff001feeca = t436;
    *(uint8_t*)0x7fff001feec9 = t437;
    *(uint64_t*)0x7fff001feec8 = v7933;

    // 0x1423956b5: mov qword ptr [rcx + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t438;
    *(uint8_t*)0x7fff001feeee = t439;
    *(uint8_t*)0x7fff001feeed = t440;
    *(uint8_t*)0x7fff001feeec = t441;
    *(uint8_t*)0x7fff001feeeb = t442;
    *(uint8_t*)0x7fff001feeea = t443;
    *(uint8_t*)0x7fff001feee9 = t444;
    *(uint64_t*)0x7fff001feee8 = v8150;

    // 0x1423956bc: mov qword ptr [rcx + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t445;
    *(uint8_t*)0x7fff001fef2e = t446;
    *(uint8_t*)0x7fff001fef2d = t447;
    *(uint8_t*)0x7fff001fef2c = t448;
    *(uint8_t*)0x7fff001fef2b = t449;
    *(uint8_t*)0x7fff001fef2a = t450;
    *(uint8_t*)0x7fff001fef29 = t451;
    *(uint64_t*)0x7fff001fef28 = v8004;

    // 0x1423956c3: mov qword ptr [rcx + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x15;
    *(uint8_t*)0x7fff001fef36 = 0xd8;
    *(uint8_t*)0x7fff001fef35 = 0xb7;
    *(uint8_t*)0x7fff001fef34 = 0x1a;
    *(uint8_t*)0x7fff001fef33 = 0x5f;
    *(uint8_t*)0x7fff001fef32 = 0x8b;
    *(uint8_t*)0x7fff001fef31 = 0x18;
    *(uint64_t*)0x7fff001fef30 = v8125;

    // 0x1423956f1: movzx esi, cl
    *(bytes<0>*)<sym> = t452;
    *(bytes<0>*)<sym> = t453;

    // 0x1423956f4: movzx eax, al
    *(bytes<0>*)<sym> = t454;
    *(bytes<0>*)<sym> = t455;

    // 0x1423956f7: and eax, esi
    *(bytes<0>*)<sym> = t456;

    // 0x142395706: mov qword ptr [r10 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t457;
    *(uint8_t*)0x7fff001fef46 = t458;
    *(uint8_t*)0x7fff001fef45 = t459;
    *(uint8_t*)0x7fff001fef44 = t460;
    *(uint8_t*)0x7fff001fef43 = t461;
    *(uint8_t*)0x7fff001fef42 = t462;
    *(uint8_t*)0x7fff001fef41 = t463;
    *(uint64_t*)0x7fff001fef40 = v8352;

    // 0x142395730: mov qword ptr [r10 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8387;

    // 0x142395762: mov qword ptr [r10 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t464;
    *(uint8_t*)0x7fff001fef96 = t465;
    *(uint8_t*)0x7fff001fef95 = t466;
    *(uint8_t*)0x7fff001fef94 = t467;
    *(uint8_t*)0x7fff001fef93 = t468;
    *(uint8_t*)0x7fff001fef92 = t469;
    *(uint8_t*)0x7fff001fef91 = t470;
    *(uint64_t*)0x7fff001fef90 = v8429;

    // 0x142395785: mov qword ptr [r10 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t471;
    *(uint8_t*)0x7fff001fef9e = t472;
    *(uint8_t*)0x7fff001fef9d = t473;
    *(uint8_t*)0x7fff001fef9c = t474;
    *(uint8_t*)0x7fff001fef9b = t475;
    *(uint8_t*)0x7fff001fef9a = t476;
    *(uint8_t*)0x7fff001fef99 = t477;
    *(uint64_t*)0x7fff001fef98 = v8456;

    // 0x14239580a: mov qword ptr [r10 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8630;

    // 0x142395872: mov dword ptr [r10 + 0x198], edx
    *(uint8_t*)0x7fff001fefdb = 0x1b;
    *(uint8_t*)0x7fff001fefda = 0x9e;
    *(uint8_t*)0x7fff001fefd9 = 0xa5;
    *(uint32_t*)0x7fff001fefd8 = 0x1b9ea5b6;

    // 0x1423958b5: mov dword ptr [r10 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = 0x84;
    *(uint8_t*)0x7fff001fefde = 0x4f;
    *(uint8_t*)0x7fff001fefdd = 0xa;
    *(uint8_t*)0x7fff001fefdc = 0xf7;
    *(uint32_t*)0x7fff001fefdc = 0x844f0af7;

    // 0x1423958d4: sub ecx, eax
    *(bytes<0>*)<sym> = t478;

    // 0x1423958d9: add ecx, eax
    *(bytes<0>*)<sym> = t479;

    // 0x1423958db: mov dword ptr [r10 + 0x1a0], ecx
    *(uint8_t*)0x7fff001fefe3 = t480;
    *(uint8_t*)0x7fff001fefe2 = t481;
    *(uint8_t*)0x7fff001fefe1 = t482;
    *(uint8_t*)0x7fff001fefe0 = t483;
    *(uint32_t*)0x7fff001fefe0 = v8930;

    // 0x1423958e6: mov dword ptr [r10 + 0x1a4], eax
    *(uint8_t*)0x7fff001fefe7 = t484;
    *(uint8_t*)0x7fff001fefe6 = t485;
    *(uint8_t*)0x7fff001fefe5 = t486;
    *(uint8_t*)0x7fff001fefe4 = t487;
    *(uint32_t*)0x7fff001fefe4 = t488;

    // 0x140496124: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x61;
    *(uint64_t*)0x7fff001fee38 = 0x140496129;

    // 0x140496131: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x61;
    *(uint64_t*)0x7fff001feff8 = 0x140496135;

    // 0x15d8b71a5f8b5c6f: add byte ptr [rax], al
    *(uint8_t*)0x15d8b71a5f8b1865 = 0x5e;
```
