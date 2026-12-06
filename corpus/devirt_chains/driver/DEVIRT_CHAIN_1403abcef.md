# Devirtualized pseudocode — chain driver_1403abcef

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403abcef` |
| seed | `0x7cc82e2e12670cd5` |
| insns_emulated | `3508` |
| expected_insns | `983` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6c3a18dcbf005b90` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 972 |
| raw mem_writes | 5967 |
| stmts after lifting | 2159 |
| constant-only writes before fold | 1195 |
| constant-only writes after fold  | 1195 |
| byte-stores coalesced | 103 |
| stmts killed by DCE | 609 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0x6c3a18dcbf004890
   rcx = 0xe68fe44c67fc81fe
   rdx = 0x93ac86566e213664
   r12 = 0x600000000400
   r13 = 0x7fff001ff068
   rsp = 0x7fff001fefa8
   rip = 0x6c3a18dcbf005b92
```

## CSE common sub-expressions

```
    t1 = (v2895 - v3088)
    t2 = (v3247 - v3088)
    t3 = (v3249 - v3243)
    t4 = (v3243 + v3088)
    t5 = (v3980 ^ v3976)
    t6 = (v3982 * v3976)
    t7 = (v3993 >> 0x3c)
    t8 = (v4002 >> 0x20)
    t9 = (v4004 >> (zext<64>(extract<7:0>(v3995)) & 0x3f))
   t10 = (v4031 ^ v4018)
   t11 = (v4033 * v4018)
   t12 = (v4044 >> 0x3c)
   t13 = (v4053 >> 0x20)
   t14 = (v4055 >> (zext<64>(extract<7:0>(v4046)) & 0x3f))
   t15 = (v4011 ^ v3989)
   t16 = (v4069 * v3976)
   t17 = (v4062 ^ v4040)
   t18 = (v4080 * v4018)
   t19 = (v4076 ^ v4087)
   t20 = (v4098 ^ v4091)
   t21 = (v4109 ^ v4107)
   t22 = (v4111 * v4107)
   t23 = (v4122 >> 0x3c)
   t24 = (v4131 >> 0x20)
   t25 = (v4133 >> (zext<64>(extract<7:0>(v4124)) & 0x3f))
   t26 = (v4140 ^ v4118)
   t27 = (v4147 * v4107)
   t28 = (v4154 ^ v4087)
   t29 = (v4165 ^ v4158)
   t30 = (v4176 ^ v4174)
   t31 = (v4178 * v4174)
   t32 = (v4189 >> 0x3c)
   t33 = (v4198 >> 0x20)
   t34 = (v4200 >> (zext<64>(extract<7:0>(v4191)) & 0x3f))
   t35 = (v4167 | v4100)
   t36 = (v4207 ^ v4185)
   t37 = (v4221 * v4174)
   t38 = (v4228 ^ v4087)
   t39 = (v4239 ^ v4232)
   t40 = (v4241 | v4214)
   t41 = concat(0x0, ((v4302 == 1) ? 0x1 : 0x0))
   t42 = (v3978 ^ v4306)
   t43 = (v4308 * v4306)
   t44 = (v4319 >> 0x3c)
   t45 = (v4328 >> 0x20)
   t46 = (v4330 >> (zext<64>(extract<7:0>(v4321)) & 0x3f))
   t47 = zext<?>(v4344)
   t48 = (v4337 ^ v4315)
   t49 = (v4363 * v4306)
   t50 = (v4370 ^ v4087)
   t51 = (v4374 - v4381)
   t52 = (v4397 + v4389)
   t53 = (v4399 * v4345)
   t54 = (v4449 + v4381)
   t55 = (v4617 - v4453)
   t56 = (v4812 - v4453)
   t57 = (v4814 - v4640)
   t58 = (v4830 + v4822)
   t59 = (v5140 + v4453)
   t60 = (v5150 - v5142)
   t61 = (v5266 - v4453)
   t62 = (v5268 - v4640)
   t63 = (v5300 + v5292)
   t64 = (v5142 + v2792)
   t65 = (v5318 + v5343)
   t66 = (v5456 & v5452)
   t67 = (v5458 + v5458)
   t68 = (v5452 + v5454)
   t69 = (v5473 - v5465)
   t70 = (v5491 - v5444)
   t71 = (v5493 + v5501)
   t72 = (v5511 * v5503)
   t73 = (v5519 & v5517)
   t74 = (v5481 & v5517)
   t75 = (v5535 >> 0x25)
   t76 = (v5454 >> 0x24)
   t77 = zext<?>(v5551)
   t78 = (v5483 & v5517)
   t79 = concat(0x0, (((~(v5575) & ~(v5579)) == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v5583)
   t81 = zext<?>(v5599)
   t82 = zext<?>(v5608)
   t83 = zext<?>(v5617)
   t84 = (v5618 << 0x25)
   t85 = (v5559 - v5444)
   t86 = (v5633 + v5626)
   t87 = (v5641 - v5513)
   t88 = (v5649 + v5501)
   t89 = (v5678 - v5513)
   t90 = (v5513 + v5665)
   t91 = (v5686 - v5665)
   t92 = (v5503 - v5694)
   t93 = (v5732 + v5724)
   t94 = (v5444 + v5694)
   t95 = (v5786 + v5778)
   t96 = (v6331 - v6261)
   t97 = (v6324 * v6333)
   t98 = (v6261 + v6341)
   t99 = (v6453 - v6345)
  t100 = (v6537 + v6530)
  t101 = (v6341 + v6555)
  t102 = (v6333 - v6559)
  t103 = (v6577 - v6345)
  t104 = (v6345 + v6555)
  t105 = (v6584 - v6555)
  t106 = (v6618 + v6610)
  t107 = (v6693 - v6695)
  t108 = (v6721 + v6695)
  t109 = (v6795 - v6746)
  t110 = (v6797 - v6788)
  t111 = (v6813 + v6805)
  t112 = (v6870 - v6746)
  t113 = (v6872 - v5383)
  t114 = (v6888 + v6880)
  t115 = (v6907 | v6322)
  t116 = (v6928 * v6890)
  t117 = (v6941 + v6935)
  t118 = zext<?>(v6967)
  t119 = zext<?>(v6972)
  t120 = zext<?>(v6980)
  t121 = zext<?>(v6983)
  t122 = zext<?>(v6991)
  t123 = zext<?>(v7000)
  t124 = zext<?>(v7003)
  t125 = zext<?>(v7011)
  t126 = zext<?>(v7020)
  t127 = zext<?>(v7029)
  t128 = zext<?>(v7038)
  t129 = (v7046 >> 0x19)
  t130 = zext<?>(v7055)
  t131 = zext<?>(v7058)
  t132 = (v7068 >> 0x18)
  t133 = zext<?>(v7077)
  t134 = concat(0x0, (((~(v7094) & ~(v7098)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7110)
  t136 = zext<?>(v7138)
  t137 = zext<?>(v7147)
  t138 = (v7148 << 0x19)
  t139 = (v7039 | v7158)
  t140 = zext<?>(v7172)
  t141 = zext<?>(v7180)
  t142 = (v7188 >> 0x32)
  t143 = (v6965 >> 0x31)
  t144 = zext<?>(v7204)
  t145 = zext<?>(v7212)
  t146 = zext<?>(v7221)
  t147 = concat(0x0, ((v7242 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7246)
  t149 = concat(0x0, (((~(v7263) & ~(v7267)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v7271)
  t151 = zext<?>(v7279)
  t152 = concat(extract<63:16>(v7190), (extract<15:0>(v7190) + zext<?>(v7289)))
  t153 = zext<?>(v7390)
  t154 = (v7165 & v7399)
  t155 = zext<?>(v7408)
  t156 = (v7409 << 0x32)
  t157 = (v7401 - v7424)
  t158 = (v7426 + v7417)
  t159 = (v7424 + v7444)
  t160 = (v7462 - v7460)
  t161 = (v7474 * v7482)
  t162 = (v7482 * v7464)
  t163 = (v6862 - v7460)
  t164 = (v7492 - v7488)
  t165 = (v7464 - v7488)
  t166 = (v7514 - v7510)
  t167 = (v7530 - v7460)
  t168 = (v7532 - v7488)
  t169 = (v7488 + v7424)
  t170 = (v7548 + v7444)
  t171 = (v7572 - v7510)
  t172 = (v7556 + v7510)
  t173 = (v7724 - v7484)
  t174 = (v7734 + v7726)
  t175 = (v7726 - v7744)
  t176 = (v7756 + v7748)
  t177 = (v7758 + 0x82e39)
  t178 = (v7786 + v7778)
  t179 = (v7810 + v7808)
  t180 = (v7824 + v7484)
  t181 = (v7832 + v7744)
  t182 = (v7872 + v7864)
  t183 = (v7874 + v5353)
  t184 = (v8060 * v8058)
  t185 = (v8066 >> 0x20)
  t186 = (v8075 >> 0x3c)
  t187 = (v8068 >> (zext<64>(extract<7:0>(v8077)) & 0x3f))
  t188 = (v8084 ^ v8062)
  t189 = (v8091 * v8058)
  t190 = (v8098 ^ v8054)
  t191 = (v8122 * v8102)
  t192 = (v8128 ^ v8054)
  t193 = (v8130 ^ v8124)
  t194 = (v8102 * v8056)
  t195 = (v8148 - v8144)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v2818)
  t288 = extract<55:48>(v2818)
  t289 = extract<47:40>(v2818)
  t290 = extract<39:32>(v2818)
  t291 = extract<31:24>(v2818)
  t292 = extract<23:16>(v2818)
  t293 = extract<15:8>(v2818)
  t294 = extract<63:56>(v2997)
  t295 = extract<55:48>(v2997)
  t296 = extract<47:40>(v2997)
  t297 = extract<39:32>(v2997)
  t298 = extract<31:24>(v2997)
  t299 = extract<23:16>(v2997)
  t300 = extract<15:8>(v2997)
  t301 = extract<63:56>(v3010)
  t302 = extract<55:48>(v3010)
  t303 = extract<47:40>(v3010)
  t304 = extract<39:32>(v3010)
  t305 = extract<31:24>(v3010)
  t306 = extract<23:16>(v3010)
  t307 = extract<15:8>(v3010)
  t308 = extract<63:56>(v3036)
  t309 = extract<55:48>(v3036)
  t310 = extract<47:40>(v3036)
  t311 = extract<39:32>(v3036)
  t312 = extract<31:24>(v3036)
  t313 = extract<23:16>(v3036)
  t314 = extract<15:8>(v3036)
  t315 = extract<63:56>(v3062)
  t316 = extract<55:48>(v3062)
  t317 = extract<47:40>(v3062)
  t318 = extract<39:32>(v3062)
  t319 = extract<31:24>(v3062)
  t320 = extract<23:16>(v3062)
  t321 = extract<15:8>(v3062)
  t322 = extract<63:56>(v3075)
  t323 = extract<55:48>(v3075)
  t324 = extract<47:40>(v3075)
  t325 = extract<39:32>(v3075)
  t326 = extract<31:24>(v3075)
  t327 = extract<23:16>(v3075)
  t328 = extract<15:8>(v3075)
  t329 = extract<63:56>(v3090)
  t330 = extract<55:48>(v3090)
  t331 = extract<47:40>(v3090)
  t332 = extract<39:32>(v3090)
  t333 = extract<31:24>(v3090)
  t334 = extract<23:16>(v3090)
  t335 = extract<15:8>(v3090)
  t336 = extract<63:56>(v3088)
  t337 = extract<55:48>(v3088)
  t338 = extract<47:40>(v3088)
  t339 = extract<39:32>(v3088)
  t340 = extract<31:24>(v3088)
  t341 = extract<23:16>(v3088)
  t342 = extract<15:8>(v3088)
  t343 = (extract<31:0>(v4304) & 0x1)
  t344 = extract<63:56>(v4345)
  t345 = extract<55:48>(v4345)
  t346 = extract<47:40>(v4345)
  t347 = extract<39:32>(v4345)
  t348 = extract<31:24>(v4344)
  t349 = extract<23:16>(v4344)
  t350 = extract<15:8>(v4344)
  t351 = extract<63:56>(v5353)
  t352 = extract<55:48>(v5353)
  t353 = extract<47:40>(v5353)
  t354 = extract<39:32>(v5353)
  t355 = extract<31:24>(v5353)
  t356 = extract<23:16>(v5353)
  t357 = extract<15:8>(v5353)
  t358 = (extract<31:0>(v5544) & 0x7e60c78)
  t359 = (v5559 - v5528)
  t360 = (extract<31:0>(v5581) | v5551)
  t361 = (v5528 - v5521)
  t362 = (extract<31:0>(v5537) + zext<?>(v5593))
  t363 = (v5599 - v5583)
  t364 = (v5608 + 0x3f3063c)
  t365 = extract<63:56>(v5824)
  t366 = extract<55:48>(v5824)
  t367 = extract<47:40>(v5824)
  t368 = extract<39:32>(v5824)
  t369 = extract<31:24>(v5824)
  t370 = extract<23:16>(v5824)
  t371 = extract<15:8>(v5824)
  t372 = extract<63:56>(v6674)
  t373 = extract<55:48>(v6674)
  t374 = extract<47:40>(v6674)
  t375 = extract<39:32>(v6674)
  t376 = extract<31:24>(v6674)
  t377 = extract<23:16>(v6674)
  t378 = extract<15:8>(v6674)
  t379 = extract<63:56>(v6727)
  t380 = extract<55:48>(v6727)
  t381 = extract<47:40>(v6727)
  t382 = extract<39:32>(v6727)
  t383 = extract<31:24>(v6727)
  t384 = extract<23:16>(v6727)
  t385 = extract<15:8>(v6727)
  t386 = extract<31:0>(v6965)
  t387 = (v6967 & 0x1ffffff)
  t388 = (v6980 & 0x358985)
  t389 = (v6983 + v6983)
  t390 = extract<31:0>((0x1358985 + v6965))
  t391 = (v7000 & 0x1ffffff)
  t392 = -(v6991)
  t393 = (v7011 + extract<31:0>(v6965))
  t394 = (v7020 + 0x1358985)
  t395 = (v7029 & 0x1ffffff)
  t396 = extract<31:0>(v7048)
  t397 = (v7055 & 0x1ffffff)
  t398 = (extract<31:0>(v7070) & 0x9992b3)
  t399 = (v7038 - v7003)
  t400 = (v7003 - v6972)
  t401 = ((extract<31:0>(v7048) + 0x4cc959) + zext<?>(v7104))
  t402 = (v7110 - v7077)
  t403 = (v7138 - extract<31:0>(v7100))
  t404 = (v7147 & 0x1ffffff)
  t405 = (v7110 & 0x1ffffff)
  t406 = (extract<31:0>(v7197) & 0x29d6)
  t407 = (v7077 + extract<31:0>(v7100))
  t408 = -(v7212)
  t409 = (v7221 & 0x1ffffff)
  t410 = (extract<31:0>(v7244) & extract<31:0>(v7100))
  t411 = (v7172 - v7180)
  t412 = (extract<31:0>(v7269) | v7246)
  t413 = (v7271 | v7204)
  t414 = (v7180 - v7058)
  t415 = extract<63:56>(v7297)
  t416 = extract<55:48>(v7297)
  t417 = extract<47:40>(v7297)
  t418 = extract<39:32>(v7297)
  t419 = extract<31:24>(v7297)
  t420 = extract<23:16>(v7297)
  t421 = extract<15:8>(v7297)
  t422 = extract<63:56>(v7310)
  t423 = extract<55:48>(v7310)
  t424 = extract<47:40>(v7310)
  t425 = extract<39:32>(v7310)
  t426 = extract<31:24>(v7310)
  t427 = extract<23:16>(v7310)
  t428 = extract<15:8>(v7310)
  t429 = extract<63:56>(v7323)
  t430 = extract<55:48>(v7323)
  t431 = extract<47:40>(v7323)
  t432 = extract<39:32>(v7323)
  t433 = extract<31:24>(v7323)
  t434 = extract<23:16>(v7323)
  t435 = extract<15:8>(v7323)
  t436 = extract<63:56>(v7336)
  t437 = extract<55:48>(v7336)
  t438 = extract<47:40>(v7336)
  t439 = extract<39:32>(v7336)
  t440 = extract<31:24>(v7336)
  t441 = extract<23:16>(v7336)
  t442 = extract<15:8>(v7336)
  t443 = extract<63:56>(v6949)
  t444 = extract<55:48>(v6949)
  t445 = extract<47:40>(v6949)
  t446 = extract<39:32>(v6949)
  t447 = extract<31:24>(v6949)
  t448 = extract<23:16>(v6949)
  t449 = extract<15:8>(v6949)
  t450 = (extract<31:0>(v7382) - v7279)
  t451 = (v7390 + 0x34eb)
  t452 = extract<63:56>(v7640)
  t453 = extract<55:48>(v7640)
  t454 = extract<47:40>(v7640)
  t455 = extract<39:32>(v7640)
  t456 = extract<31:24>(v7640)
  t457 = extract<23:16>(v7640)
  t458 = extract<15:8>(v7640)
  t459 = extract<63:56>(v7930)
  t460 = extract<55:48>(v7930)
  t461 = extract<47:40>(v7930)
  t462 = extract<39:32>(v7930)
  t463 = extract<31:24>(v7930)
  t464 = extract<23:16>(v7930)
  t465 = extract<15:8>(v7930)
  t466 = extract<63:56>(v7938)
  t467 = extract<55:48>(v7938)
  t468 = extract<47:40>(v7938)
  t469 = extract<39:32>(v7938)
  t470 = extract<31:24>(v7938)
  t471 = extract<23:16>(v7938)
  t472 = extract<15:8>(v7938)
  t473 = extract<63:56>(v7970)
  t474 = extract<55:48>(v7970)
  t475 = extract<47:40>(v7970)
  t476 = extract<39:32>(v7970)
  t477 = extract<31:24>(v7970)
  t478 = extract<23:16>(v7970)
  t479 = extract<15:8>(v7970)
  t480 = extract<63:56>(v7968)
  t481 = extract<55:48>(v7968)
  t482 = extract<47:40>(v7968)
  t483 = extract<39:32>(v7968)
  t484 = extract<31:24>(v7968)
  t485 = extract<23:16>(v7968)
  t486 = extract<15:8>(v7968)
  t487 = extract<63:56>(v7924)
  t488 = extract<55:48>(v7924)
  t489 = extract<47:40>(v7924)
  t490 = extract<39:32>(v7924)
  t491 = extract<31:24>(v7924)
  t492 = extract<23:16>(v7924)
  t493 = extract<15:8>(v7924)
  t494 = extract<7:0>(v8150)
  t495 = (0x2 * extract<7:0>(v8150))
  t496 = (0x3 * extract<7:0>(v8150))
  t497 = (0x4 * extract<7:0>(v8150))
  t498 = (0x5 * extract<7:0>(v8150))
  t499 = (0x6 * extract<7:0>(v8150))
  t500 = (0x7 * extract<7:0>(v8150))
  t501 = (0x8 * extract<7:0>(v8150))
  t502 = (0x9 * extract<7:0>(v8150))
  t503 = (0xa * extract<7:0>(v8150))
  t504 = (0xb * extract<7:0>(v8150))
  t505 = (0xc * extract<7:0>(v8150))
  t506 = (0xd * extract<7:0>(v8150))
  t507 = (0xe * extract<7:0>(v8150))
  t508 = (0xf * extract<7:0>(v8150))
  t509 = (0x10 * extract<7:0>(v8150))
  t510 = (0x11 * extract<7:0>(v8150))
  t511 = (0x12 * extract<7:0>(v8150))
  t512 = (0x13 * extract<7:0>(v8150))
  t513 = (0x14 * extract<7:0>(v8150))
  t514 = (0x15 * extract<7:0>(v8150))
  t515 = (0x16 * extract<7:0>(v8150))
  t516 = (0x17 * extract<7:0>(v8150))
  t517 = (0x18 * extract<7:0>(v8150))
  t518 = (0x19 * extract<7:0>(v8150))
  t519 = (0x1a * extract<7:0>(v8150))
  t520 = (0x1b * extract<7:0>(v8150))
  t521 = (0x1c * extract<7:0>(v8150))
  t522 = (0x1d * extract<7:0>(v8150))
  t523 = (0x1e * extract<7:0>(v8150))
  t524 = (0x1f * extract<7:0>(v8150))
  t525 = (0x20 * extract<7:0>(v8150))
  t526 = (0x21 * extract<7:0>(v8150))
  t527 = (0x22 * extract<7:0>(v8150))
  t528 = (0x23 * extract<7:0>(v8150))
  t529 = (0x24 * extract<7:0>(v8150))
  t530 = (0x25 * extract<7:0>(v8150))
  t531 = (0x26 * extract<7:0>(v8150))
  t532 = (0x27 * extract<7:0>(v8150))
  t533 = (0x28 * extract<7:0>(v8150))
  t534 = (0x29 * extract<7:0>(v8150))
  t535 = (0x2a * extract<7:0>(v8150))
  t536 = (0x2b * extract<7:0>(v8150))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14136b9f3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142363464: mov rbp, rsp
    rbp = v2770;

    // 0x14236346e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142363476: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14236347f: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142363488: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x142363490: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1423634c3: mov r8, rcx
    r8 = v2882;

    // 0x1423634da: mov rcx, rdi
    rcx = v2831;

    // 0x1423634f4: mov r14, r8
    r14 = v2884;

    // 0x142363518: mov rbx, rdi
    rbx = v2831;

    // 0x142363522: mov r9, rdx
    r9 = v2974;

    // 0x142363531: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x14236353a: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x142363546: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x142363555: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142363561: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x14236356d: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x14236357c: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x14236358b: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x142363593: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142363616: sub rax, r10
    rax = t1;

    // 0x142363619: imul rax, rsi
    rax = v3235;

    // 0x14236361d: mov rcx, r11
    rcx = v3062;

    // 0x142363620: sub rcx, r10
    rcx = t2;

    // 0x142363623: sub rcx, rax
    rcx = t3;

    // 0x142363626: add rax, r10
    rax = t4;

    // 0x14236362d: mov rax, qword ptr [rcx + rax]
    rax = v3152;

    // 0x14236365b: imul r11, rsi
    r11 = v3307;

    // 0x1423636ae: imul r9, r8
    r9 = v3395;

    // 0x1423636e0: add r11, r10
    r11 = v3450;

    // 0x142363704: mov rcx, rdi
    rcx = v3023;

    // 0x14236371d: imul r9, rsi
    r9 = v3521;

    // 0x142363731: imul rcx, r8
    rcx = v3560;

    // 0x142363742: add rcx, rax
    rcx = v3580;

    // 0x142363756: mov r10, r13
    r10 = v2995;

    // 0x142363760: mov rcx, r10
    rcx = v3630;

    // 0x142363767: mov rax, r10
    rax = v3630;

    // 0x14236377e: mov rbx, r13
    rbx = v2995;

    // 0x142363788: mov rcx, rbx
    rcx = v3677;

    // 0x14236378f: mov r11, rbx
    r11 = v3677;

    // 0x1423637b1: mov rbx, r13
    rbx = v2995;

    // 0x1423637bb: mov rcx, rbx
    rcx = v3739;

    // 0x1423637c2: mov r14, rbx
    r14 = v3739;

    // 0x1423637fa: mov rbx, r13
    rbx = v2995;

    // 0x142363804: mov rcx, rbx
    rcx = v3816;

    // 0x14236380b: mov r14, rbx
    r14 = v3816;

    // 0x14236383e: mov r11, r13
    r11 = v2995;

    // 0x142363848: mov rcx, r11
    rcx = v3899;

    // 0x14236384f: mov r14, r11
    r14 = v3899;

    // 0x142363885: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2997;

    // 0x142363889: mov rbx, rdx
    rbx = v3978;

    // 0x14236388c: xor rbx, r9
    rbx = t5;

    // 0x14236388f: imul rbx, r9
    rbx = t6;

    // 0x142363893: mov rcx, rbx
    rcx = v3989;

    // 0x142363896: shr rcx, 0x3c
    rcx = t7;

    // 0x14236389a: mov r10, rbx
    r10 = v3989;

    // 0x14236389d: shr r10, 0x20
    r10 = t8;

    // 0x1423638a1: shr r10, cl
    r10 = t9;

    // 0x1423638b5: mov r12, rdx
    r12 = v3978;

    // 0x1423638b8: xor r12, r14
    r12 = t10;

    // 0x1423638bb: imul r12, r14
    r12 = t11;

    // 0x1423638bf: mov rcx, r12
    rcx = v4040;

    // 0x1423638c2: shr rcx, 0x3c
    rcx = t12;

    // 0x1423638c6: mov r11, r12
    r11 = v4040;

    // 0x1423638c9: shr r11, 0x20
    r11 = t13;

    // 0x1423638cd: shr r11, cl
    r11 = t14;

    // 0x1423638d0: xor r10, rbx
    r10 = t15;

    // 0x1423638d3: imul r10, r9
    r10 = t16;

    // 0x1423638d7: xor r11, r12
    r11 = t17;

    // 0x1423638da: imul r11, r14
    r11 = t18;

    // 0x1423638de: xor r10, r11
    r10 = t19;

    // 0x1423638eb: xor r9, r10
    r9 = t20;

    // 0x1423638f8: mov rbx, rdx
    rbx = v3978;

    // 0x1423638fb: xor rbx, r10
    rbx = t21;

    // 0x1423638fe: imul rbx, r10
    rbx = t22;

    // 0x142363902: mov rcx, rbx
    rcx = v4118;

    // 0x142363905: shr rcx, 0x3c
    rcx = t23;

    // 0x142363909: mov r12, rbx
    r12 = v4118;

    // 0x14236390c: shr r12, 0x20
    r12 = t24;

    // 0x142363910: shr r12, cl
    r12 = t25;

    // 0x142363913: xor r12, rbx
    r12 = t26;

    // 0x142363916: imul r12, r10
    r12 = t27;

    // 0x14236391a: xor r12, r11
    r12 = t28;

    // 0x142363927: xor r14, r12
    r14 = t29;

    // 0x142363934: mov rbx, rdx
    rbx = v3978;

    // 0x142363937: xor rbx, r10
    rbx = t30;

    // 0x14236393a: imul rbx, r10
    rbx = t31;

    // 0x14236393e: mov rcx, rbx
    rcx = v4185;

    // 0x142363941: shr rcx, 0x3c
    rcx = t32;

    // 0x142363945: mov r12, rbx
    r12 = v4185;

    // 0x142363948: shr r12, 0x20
    r12 = t33;

    // 0x14236394c: shr r12, cl
    r12 = t34;

    // 0x14236394f: or r14, r9
    r14 = t35;

    // 0x142363952: xor r12, rbx
    r12 = t36;

    // 0x142363955: imul r12, r10
    r12 = t37;

    // 0x142363959: xor r12, r11
    r12 = t38;

    // 0x142363966: xor rcx, r12
    rcx = t39;

    // 0x14236397c: sub rbx, rax
    rbx = v4268;

    // 0x142363986: imul rbx, rdi
    rbx = v4278;

    // 0x14236398c: or rcx, r14
    rcx = t40;

    // 0x14236398f: sete dil
    rdi = t41;

    // 0x14236399d: xor rdx, r9
    rdx = t42;

    // 0x1423639a0: imul rdx, r9
    rdx = t43;

    // 0x1423639a4: mov rcx, rdx
    rcx = v4315;

    // 0x1423639a7: shr rcx, 0x3c
    rcx = t44;

    // 0x1423639ab: mov r12, rdx
    r12 = v4315;

    // 0x1423639ae: shr r12, 0x20
    r12 = t45;

    // 0x1423639b2: shr r12, cl
    r12 = t46;

    // 0x1423639b5: and edi, esi
    rdi = t47;

    // 0x1423639bb: xor r12, rdx
    r12 = t48;

    // 0x1423639be: imul r12, r9
    r12 = t49;

    // 0x1423639c2: xor r12, r11
    r12 = t50;

    // 0x1423639c5: add rbx, rax
    rbx = v4286;

    // 0x1423639c8: sub r12, rbx
    r12 = t51;

    // 0x1423639d5: add r10, r12
    r10 = t52;

    // 0x1423639e2: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3049;

    // 0x1423639e6: mov r11, rdx
    r11 = v4409;

    // 0x1423639e9: xor r11, r9
    r11 = v4407;

    // 0x1423639f0: mov rcx, r11
    rcx = v4420;

    // 0x1423639f7: mov rax, r11
    rax = v4420;

    // 0x142363a01: imul r10, rdi
    r10 = t53;

    // 0x142363a05: add r10, rbx
    r10 = t54;

    // 0x142363a19: mov r11, rdx
    r11 = v4409;

    // 0x142363a1c: xor r11, r9
    r11 = v4472;

    // 0x142363a23: mov rcx, r11
    rcx = v4483;

    // 0x142363a2a: mov rbx, r11
    rbx = v4483;

    // 0x142363a48: mov r11, rdx
    r11 = v4409;

    // 0x142363a4b: mov rsi, rdx
    rsi = v4409;

    // 0x142363a4e: xor r11, r9
    r11 = v4530;

    // 0x142363a55: mov rcx, r11
    rcx = v4543;

    // 0x142363a5c: mov r14, r11
    r14 = v4543;

    // 0x142363a9a: sub rdi, r10
    rdi = t55;

    // 0x142363aa5: imul rdi, rax
    rdi = v4619;

    // 0x142363abd: mov r11, rsi
    r11 = v4534;

    // 0x142363ac0: xor r11, rdx
    r11 = v4660;

    // 0x142363ac7: mov rcx, r11
    rcx = v4671;

    // 0x142363ace: mov r14, r11
    r14 = v4671;

    // 0x142363afd: mov r8, rax
    r8 = v4734;

    // 0x142363b0a: mov r9, rsi
    r9 = v4534;

    // 0x142363b0d: xor r9, rdx
    r9 = v4743;

    // 0x142363b14: mov rcx, r9
    rcx = v4754;

    // 0x142363b1b: mov rax, r9
    rax = v4754;

    // 0x142363b36: mov rcx, rax
    rcx = v4794;

    // 0x142363b39: sub rcx, r10
    rcx = t56;

    // 0x142363b3c: sub rcx, rdi
    rcx = t57;

    // 0x142363b49: add rsi, rcx
    rsi = t58;

    // 0x142363b56: mov rdx, r13
    rdx = v2995;

    // 0x142363b59: mov rbx, r13
    rbx = v2995;

    // 0x142363b63: mov rcx, rbx
    rcx = v4853;

    // 0x142363b6a: mov r11, rbx
    r11 = v4853;

    // 0x142363b7e: mov r14, rdx
    r14 = v4842;

    // 0x142363b88: mov rcx, r14
    rcx = v4893;

    // 0x142363b8f: mov rax, r14
    rax = v4893;

    // 0x142363bc1: mov rbx, rdx
    rbx = v4842;

    // 0x142363bcb: mov rcx, rbx
    rcx = v4971;

    // 0x142363bd2: mov r14, rbx
    r14 = v4971;

    // 0x142363bfd: mov r14, rdx
    r14 = v4842;

    // 0x142363c0e: mov rcx, r14
    rcx = v5049;

    // 0x142363c15: mov r13, r14
    r13 = v5049;

    // 0x142363c39: mov r13, r8
    r13 = v4741;

    // 0x142363c44: mov r12, qword ptr [rbp - 8]
    r12 = v2929;

    // 0x142363c4e: lea r14, [rdi + rsi]
    r14 = v4640;

    // 0x142363c52: add r14, r10
    r14 = t59;

    // 0x142363c5f: sub r9, r14
    r9 = t60;

    // 0x142363c7c: mov r11, rcx
    r11 = v5188;

    // 0x142363c89: mov rbx, rdx
    rbx = v4842;

    // 0x142363c93: mov rcx, rbx
    rcx = v5208;

    // 0x142363c9a: mov rdx, rbx
    rdx = v5208;

    // 0x142363cb5: mov rax, rdx
    rax = v5248;

    // 0x142363cb8: sub rax, r10
    rax = t61;

    // 0x142363cbb: sub rax, rdi
    rax = t62;

    // 0x142363cbe: sub rax, rsi
    rax = v5276;

    // 0x142363cc1: sub rax, r9
    rax = v5284;

    // 0x142363cce: add rcx, rax
    rcx = t63;

    // 0x142363cd1: add r14, qword ptr [rbp - 0x80]
    r14 = t64;

    // 0x142363cd5: add r14, r9
    r14 = v5310;

    // 0x142363cdc: mov r10, r11
    r10 = v5195;

    // 0x142363ced: add r14, rax
    r14 = t65;

    // 0x142363cf0: add r14, rcx
    r14 = v5345;

    // 0x142363d18: mov rax, qword ptr [rbp - 0x70]
    rax = v2831;

    // 0x142363d36: imul rax, qword ptr [rbp - 0x58]
    rax = v5432;

    // 0x142363d48: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3010;

    // 0x142363d4c: mov rdx, rbx
    rdx = v5454;

    // 0x142363d4f: and rdx, rcx
    rdx = t66;

    // 0x142363d52: add rdx, rdx
    rdx = t67;

    // 0x142363d55: add rcx, rbx
    rcx = t68;

    // 0x142363d58: mov r8, rcx
    r8 = v5473;

    // 0x142363d5b: sub rcx, rdx
    rcx = t69;

    // 0x142363d5e: mov r11, qword ptr [rbp - 0x10]
    r11 = v2805;

    // 0x142363d62: sub r11, rax
    r11 = t70;

    // 0x142363d6f: add r11, rsi
    r11 = t71;

    // 0x142363d72: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4345;

    // 0x142363d76: imul rdx, r11
    rdx = t72;

    // 0x142363d84: mov rdi, rbx
    rdi = v5454;

    // 0x142363d87: and rdi, r12
    rdi = t73;

    // 0x142363d8a: and r8, r12
    r8 = t74;

    // 0x142363d8d: mov r9, rbx
    r9 = v5454;

    // 0x142363d90: shr r9, 0x25
    r9 = t75;

    // 0x142363d94: shr rbx, 0x24
    rbx = t76;

    // 0x142363d98: and ebx, 0x7e60c78
    rbx = t77;

    // 0x142363d9e: and rcx, r12
    rcx = t78;

    // 0x142363da7: seta r14b
    r14 = t79;

    // 0x142363dab: or r14d, ebx
    r14 = t80;

    // 0x142363db1: adc r9d, 0
    r9 = t81;

    // 0x142363db5: sub r9d, r14d
    r9 = t82;

    // 0x142363db8: add r9d, 0x3f3063c
    r9 = t83;

    // 0x142363dbf: shl r9, 0x25
    r9 = t84;

    // 0x142363dc3: sub rcx, rax
    rcx = t85;

    // 0x142363dc6: add rcx, r9
    rcx = t86;

    // 0x142363dc9: sub rcx, rdx
    rcx = t87;

    // 0x142363dcc: add rcx, rsi
    rcx = t88;

    // 0x142363dcf: imul rcx, qword ptr [rbp - 0x28]
    rcx = v5657;

    // 0x142363de4: sub rsi, rdx
    rsi = t89;

    // 0x142363de7: add rdx, rcx
    rdx = t90;

    // 0x142363dea: sub rsi, rcx
    rsi = t91;

    // 0x142363ded: sub r11, rdx
    r11 = t92;

    // 0x142363df0: mov rcx, r11
    rcx = v5710;

    // 0x142363df7: sub rsi, rcx
    rsi = v5702;

    // 0x142363e04: add rdi, rsi
    rdi = t93;

    // 0x142363e07: add rax, rdx
    rax = t94;

    // 0x142363e0a: sub r11, rcx
    r11 = v5710;

    // 0x142363e0d: add rax, rcx
    rax = v5742;

    // 0x142363e15: sub r11, rdi
    r11 = v5750;

    // 0x142363e18: add rax, rdi
    rax = v5758;

    // 0x142363e25: add rcx, rax
    rcx = t95;

    // 0x142363e28: mov rdi, rcx
    rdi = v5788;

    // 0x142363e2f: mov r8, qword ptr [rbp - 0x50]
    r8 = v3049;

    // 0x142363e33: mov rsi, r8
    rsi = v5802;

    // 0x142363e44: mov rax, rsi
    rax = v5806;

    // 0x142363e4a: mov rcx, rax
    rcx = v5817;

    // 0x142363e4d: add rdi, r11
    rdi = v5796;

    // 0x142363e66: mov r11, r8
    r11 = v5802;

    // 0x142363e82: mov rsi, rax
    rsi = v5885;

    // 0x142363e87: add rsi, rcx
    rsi = v5822;

    // 0x142363eb6: mov rcx, rsi
    rcx = v5900;

    // 0x142363ec3: mov r8, rsi
    r8 = v5900;

    // 0x142363ef6: mov rax, rsi
    rax = v5900;

    // 0x142363f57: mov rsi, r11
    rsi = v5857;

    // 0x142363f68: mov rax, rsi
    rax = v6270;

    // 0x142363f6e: mov r8, rax
    r8 = v6281;

    // 0x142363f81: mov rsi, rcx
    rsi = v6306;

    // 0x142363f84: or rsi, qword ptr [rbp - 0x78]
    rsi = v3181;

    // 0x142363f88: mov r14, qword ptr [rbp - 0x20]
    r14 = v4345;

    // 0x142363f8c: or rsi, r14
    rsi = v6322;

    // 0x142363f8f: mov r10, qword ptr [rbp - 0x30]
    r10 = v2818;

    // 0x142363f93: sub r10, rdi
    r10 = t96;

    // 0x142363f96: imul rsi, r10
    rsi = t97;

    // 0x142363f9a: add rdi, rsi
    rdi = t98;

    // 0x142363fb7: add rax, r8
    rax = v6286;

    // 0x142363fc6: lea r8, [rax + rbx]
    r8 = v6385;

    // 0x142363fcd: add rbx, rbx
    rbx = v6389;

    // 0x142363fd0: mov r9, r8
    r9 = v6387;

    // 0x142363fd3: sub r8, rbx
    r8 = v6387;

    // 0x142363fd6: mov rbx, rax
    rbx = v6369;

    // 0x142363fe2: mov rbx, rax
    rbx = v6369;

    // 0x142364017: sub r8, rdi
    r8 = t99;

    // 0x14236401a: add r8, rdx
    r8 = t100;

    // 0x14236401d: mov r9, qword ptr [rbp - 0x28]
    r9 = v4627;

    // 0x142364021: imul r8, r9
    r8 = v6545;

    // 0x142364025: add rsi, r8
    rsi = t101;

    // 0x142364028: sub r10, rsi
    r10 = t102;

    // 0x142364038: sub rax, rdi
    rax = t103;

    // 0x14236403b: lea rdx, [rdi + r8]
    rdx = t104;

    // 0x14236403f: sub rax, r8
    rax = t105;

    // 0x142364042: mov rsi, r10
    rsi = v6567;

    // 0x142364045: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4741;

    // 0x14236404d: sub rax, rsi
    rax = v6594;

    // 0x14236405a: add rdi, rax
    rdi = t106;

    // 0x14236405d: add rdx, rsi
    rdx = v6592;

    // 0x142364060: mov rax, r10
    rax = v6567;

    // 0x142364063: sub rax, rsi
    rax = v6636;

    // 0x142364066: mov r10, qword ptr [rbp - 0x18]
    r10 = v5160;

    // 0x14236406e: add rdx, rdi
    rdx = v6628;

    // 0x142364071: sub rax, rdi
    rax = v6638;

    // 0x142364074: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5195;

    // 0x14236407c: add rax, rdx
    rax = v6652;

    // 0x142364083: mov rax, qword ptr [rbp - 0x38]
    rax = v3036;

    // 0x142364087: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4842;

    // 0x14236408e: sub rax, rdi
    rax = t107;

    // 0x142364091: or rcx, rsi
    rcx = v6668;

    // 0x142364094: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2852;

    // 0x14236409b: or rdx, rcx
    rdx = v6712;

    // 0x14236409e: imul rax, rdx
    rax = v6697;

    // 0x1423640a2: mov rsi, rdx
    rsi = v6714;

    // 0x1423640a5: add rax, rdi
    rax = t108;

    // 0x1423640ac: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2831;

    // 0x1423640c7: imul rdx, rsi
    rdx = v6766;

    // 0x1423640df: mov r8, qword ptr [rbp - 0xc8]
    r8 = v3062;

    // 0x1423640e6: sub r8, rdi
    r8 = t109;

    // 0x1423640e9: sub r8, rsi
    r8 = t110;

    // 0x1423640f6: add rax, r8
    rax = t111;

    // 0x1423640f9: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3336;

    // 0x142364100: or r11, r10
    r11 = v6646;

    // 0x142364103: mov r15, r10
    r15 = v6646;

    // 0x142364106: or r11, rbx
    r11 = v6604;

    // 0x142364109: or r11, rcx
    r11 = v6705;

    // 0x142364120: mov rax, qword ptr [rbp - 0xd0]
    rax = v3088;

    // 0x142364127: sub rax, rdi
    rax = t112;

    // 0x14236412a: sub rax, qword ptr [rbp - 0x98]
    rax = t113;

    // 0x14236413b: add rsi, rax
    rsi = t114;

    // 0x14236413e: mov rax, qword ptr [rbp - 0x78]
    rax = v3181;

    // 0x142364142: or rax, r9
    rax = v6553;

    // 0x142364145: or rax, r15
    rax = v6900;

    // 0x142364148: or rax, r14
    rax = t115;

    // 0x14236414b: or rax, rcx
    rax = v6914;

    // 0x14236414e: or rax, rbx
    rax = v6921;

    // 0x142364151: imul rax, rsi
    rax = t116;

    // 0x142364166: add rsi, rax
    rsi = t117;

    // 0x142364169: add r11, r10
    r11 = v6862;

    // 0x14236416c: mov rax, qword ptr [rbp - 0x60]
    rax = v3010;

    // 0x142364170: mov r9d, eax
    r9 = t118;

    // 0x142364178: and r9d, ebx
    r9 = t119;

    // 0x14236417b: mov ecx, eax
    rcx = t120;

    // 0x14236417d: and ecx, 0x358985
    rcx = t121;

    // 0x142364183: add ecx, ecx
    rcx = t122;

    // 0x142364185: lea r13d, [rax + 0x1358985]
    r13 = t123;

    // 0x14236418c: and r13d, ebx
    r13 = t124;

    // 0x14236418f: neg ecx
    rcx = t125;

    // 0x142364191: add ecx, eax
    rcx = t126;

    // 0x142364193: add ecx, 0x1358985
    rcx = t127;

    // 0x142364199: and ecx, ebx
    rcx = t128;

    // 0x14236419b: mov rdi, rax
    rdi = v6965;

    // 0x14236419e: shr rdi, 0x19
    rdi = t129;

    // 0x1423641a2: mov r8d, edi
    r8 = t130;

    // 0x1423641a5: and r8d, ebx
    r8 = t131;

    // 0x1423641ae: mov rbx, rax
    rbx = v6965;

    // 0x1423641b1: shr rbx, 0x18
    rbx = t132;

    // 0x1423641b5: and ebx, 0x9992b3
    rbx = t133;

    // 0x1423641c1: seta r15b
    r15 = t134;

    // 0x1423641c8: adc edi, 0x4cc959
    rdi = t135;

    // 0x1423641d8: mov r13, qword ptr [rbp - 0xd8]
    r13 = v3473;

    // 0x1423641df: mov r14, qword ptr [rbp - 0xc0]
    r14 = v3600;

    // 0x1423641ea: mov r9d, edi
    r9 = t135;

    // 0x1423641ed: sub r9d, ebx
    r9 = t136;

    // 0x1423641f0: sub r9d, r15d
    r9 = t137;

    // 0x1423641f3: mov r13d, r9d
    r13 = t137;

    // 0x1423641f6: shl r9, 0x19
    r9 = t138;

    // 0x1423641fa: or rcx, r9
    rcx = t139;

    // 0x1423641fd: and r13d, r12d
    r13 = t140;

    // 0x142364200: and edi, r12d
    rdi = t141;

    // 0x142364203: mov r9, rax
    r9 = v6965;

    // 0x142364206: shr r9, 0x32
    r9 = t142;

    // 0x14236420a: shr rax, 0x31
    rax = t143;

    // 0x14236420e: and eax, 0x29d6
    rax = t144;

    // 0x142364213: add ebx, r15d
    rbx = t145;

    // 0x142364216: neg ebx
    rbx = t146;

    // 0x142364221: sete r14b
    r14 = t147;

    // 0x142364225: and r14d, r15d
    r14 = t148;

    // 0x14236422d: seta bl
    rbx = t149;

    // 0x142364230: or ebx, r14d
    rbx = t150;

    // 0x142364233: or ebx, eax
    rbx = t151;

    // 0x142364238: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14236423f: mov rdi, qword ptr [rbp - 8]
    rdi = v5353;

    // 0x142364247: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5824;

    // 0x14236424f: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6674;

    // 0x142364257: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6727;

    // 0x142364277: adc r9w, 0
    r9 = t152;

    // 0x14236427c: sub r9d, ebx
    r9 = t153;

    // 0x142364289: and rcx, rax
    rcx = t154;

    // 0x14236428c: add r9d, 0x34eb
    r9 = t155;

    // 0x142364293: shl r9, 0x32
    r9 = t156;

    // 0x142364297: mov rax, qword ptr [rbp - 0x68]
    rax = v2997;

    // 0x14236429b: sub rcx, rax
    rcx = t157;

    // 0x14236429e: add rcx, r9
    rcx = t158;

    // 0x1423642a1: mov r14, qword ptr [rbp - 0x58]
    r14 = v4250;

    // 0x1423642a5: imul rcx, r14
    rcx = v7434;

    // 0x1423642b3: imul rdx, r14
    rdx = v7448;

    // 0x1423642c1: imul r14, rsi
    r14 = v7454;

    // 0x1423642c5: lea rdi, [rax + rcx]
    rdi = t159;

    // 0x1423642c9: mov rbx, qword ptr [rbp - 0x100]
    rbx = v3090;

    // 0x1423642d0: sub rbx, rdi
    rbx = t160;

    // 0x1423642e0: mov r8, qword ptr [rbp - 0x20]
    r8 = v4345;

    // 0x1423642e4: imul rsi, r8
    rsi = t161;

    // 0x1423642e8: imul r8, rbx
    r8 = t162;

    // 0x1423642ec: sub r10, rdi
    r10 = t163;

    // 0x1423642ef: sub r10, r8
    r10 = t164;

    // 0x1423642f2: mov r15, qword ptr [rbp - 0x28]
    r15 = v4627;

    // 0x1423642f6: imul r10, r15
    r10 = v7500;

    // 0x1423642fa: sub rbx, r8
    rbx = t165;

    // 0x1423642fd: sub rbx, r10
    rbx = t166;

    // 0x142364300: mov r9, qword ptr [rbp - 0x108]
    r9 = v3075;

    // 0x142364307: sub r9, rdi
    r9 = t167;

    // 0x14236430a: sub r9, r8
    r9 = t168;

    // 0x14236430d: add r8, rax
    r8 = t169;

    // 0x142364310: add r8, rcx
    r8 = t170;

    // 0x142364313: mov rcx, rbx
    rcx = v7522;

    // 0x142364316: mov r11, qword ptr [rbp - 0x48]
    r11 = v4741;

    // 0x14236431e: sub r9, rcx
    r9 = v7540;

    // 0x142364321: sub r9, r10
    r9 = t171;

    // 0x142364324: add r8, r10
    r8 = t172;

    // 0x142364327: sub rbx, rcx
    rbx = v7522;

    // 0x14236432a: add r8, rcx
    r8 = v7588;

    // 0x14236432d: mov r12, qword ptr [rbp - 0x18]
    r12 = v5160;

    // 0x142364335: sub rbx, r9
    rbx = v7596;

    // 0x142364338: add r8, r9
    r8 = v7604;

    // 0x14236433b: mov r10, qword ptr [rbp - 0x40]
    r10 = v5195;

    // 0x142364343: add r8, rbx
    r8 = v7626;

    // 0x14236434d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4794;

    // 0x142364354: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5248;

    // 0x14236436f: mov rdi, rcx
    rdi = v7681;

    // 0x142364383: add rcx, rax
    rcx = v7693;

    // 0x14236438d: mov r8, r14
    r8 = v7456;

    // 0x142364390: sub r8, rsi
    r8 = t173;

    // 0x14236439d: add rax, r8
    rax = t174;

    // 0x1423643a0: imul rax, r15
    rax = v7736;

    // 0x1423643a4: sub r8, rax
    r8 = t175;

    // 0x1423643b1: add rcx, r8
    rcx = t176;

    // 0x1423643b4: add rcx, 0x82e39
    rcx = t177;

    // 0x1423643bf: sub r8, rcx
    r8 = v7748;

    // 0x1423643cc: add rdi, r8
    rdi = t178;

    // 0x1423643d3: sub r8, rdi
    r8 = v7778;

    // 0x1423643d6: mov r9, r8
    r9 = v7800;

    // 0x1423643e3: add r8, r9
    r8 = t179;

    // 0x1423643f1: add rdx, rsi
    rdx = t180;

    // 0x1423643f4: add rdx, rax
    rdx = t181;

    // 0x1423643f7: add rdx, rcx
    rdx = v7840;

    // 0x1423643fa: add rdx, rdi
    rdx = v7848;

    // 0x1423643fd: add rdx, r8
    rdx = v7856;

    // 0x14236440a: add rax, rdx
    rax = t182;

    // 0x14236440d: add rax, qword ptr [rbp - 8]
    rax = t183;

    // 0x142364411: mov r12, r13
    r12 = v7295;

    // 0x14236441b: pop rbp
    rbp = v2057;

    // 0x140444f65: mov rsp, r12
    rsp = v7890;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7310;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7323;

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
    r9 = v7336;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6778;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6957;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6949;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7640;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14002569f: mov rsi, rdx
    rsi = v7974;

    // 0x1400256a2: mov rax, rcx
    rax = v7918;

    // 0x1400256a5: movabs rdx, 0x93ac86566e213664
    rdx = 0x93ac86566e213664;

    // 0x1400256af: movabs r9, 0xff51afd7ed558ccd
    r9 = 0xff51afd7ed558ccd;

    // 0x1400256b9: mov r10, rcx
    r10 = v7918;

    // 0x1400256bc: imul r10, r9
    r10 = t184;

    // 0x1400256c0: mov rbx, r10
    rbx = v8062;

    // 0x1400256c3: shr rbx, 0x20
    rbx = t185;

    // 0x1400256c7: mov rcx, r10
    rcx = v8062;

    // 0x1400256ca: shr rcx, 0x3c
    rcx = t186;

    // 0x1400256ce: shr rbx, cl
    rbx = t187;

    // 0x1400256d1: xor rbx, r10
    rbx = t188;

    // 0x1400256d4: imul rbx, r9
    rbx = t189;

    // 0x1400256d8: xor rbx, rax
    rbx = t190;

    // 0x1400256de: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x1400256f1: imul rcx, rbx
    rcx = t191;

    // 0x1400256ff: xor rdi, rax
    rdi = t192;

    // 0x140025702: xor rdi, rcx
    rdi = t193;

    // 0x140025705: imul rbx, rdx
    rbx = t194;

    // 0x140025710: sub rax, rbx
    rax = t195;

    // 0x140025713: mov rcx, rdi
    rcx = v8137;

    // 0x140025716: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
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
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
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
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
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
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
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

    // 0x1403abd06: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14136ba04: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14136ba15: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142363463: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142363472: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0xa2;
    *(uint8_t*)0x7fff001fedb6 = 0x9e;
    *(uint8_t*)0x7fff001fedb5 = 0x35;
    *(uint8_t*)0x7fff001fedb4 = 0xa0;
    *(uint8_t*)0x7fff001fedb3 = 0x60;
    *(uint8_t*)0x7fff001fedb2 = 0x4f;
    *(uint8_t*)0x7fff001fedb1 = 0xae;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14236347b: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t280;
    *(uint8_t*)0x7fff001fee26 = t281;
    *(uint8_t*)0x7fff001fee25 = t282;
    *(uint8_t*)0x7fff001fee24 = t283;
    *(uint8_t*)0x7fff001fee23 = t284;
    *(uint8_t*)0x7fff001fee22 = t285;
    *(uint8_t*)0x7fff001fee21 = t286;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x142363484: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t287;
    *(uint8_t*)0x7fff001fee06 = t288;
    *(uint8_t*)0x7fff001fee05 = t289;
    *(uint8_t*)0x7fff001fee04 = t290;
    *(uint8_t*)0x7fff001fee03 = t291;
    *(uint8_t*)0x7fff001fee02 = t292;
    *(uint8_t*)0x7fff001fee01 = t293;
    *(uint64_t*)0x7fff001fee00 = v2818;

    // 0x1423634a4: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9c9fc7e3422c157;

    // 0x1423634aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v2852;

    // 0x1423634bd: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf9c9fc7e3422c158;

    // 0x142363504: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xdc;
    *(uint8_t*)0x7fff001fed4e = 0x13;
    *(uint8_t*)0x7fff001fed4d = 0x13;
    *(uint8_t*)0x7fff001fed4c = 0x5f;
    *(uint8_t*)0x7fff001fed4b = 0x72;
    *(uint8_t*)0x7fff001fed4a = 0xbd;
    *(uint8_t*)0x7fff001fed49 = 0xad;
    *(uint64_t*)0x7fff001fed48 = v2933;

    // 0x14236351b: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x142363525: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x9;
    *(uint8_t*)0x7fff001fed56 = 0x41;
    *(uint8_t*)0x7fff001fed55 = 0x98;
    *(uint8_t*)0x7fff001fed54 = 0xe1;
    *(uint8_t*)0x7fff001fed53 = 0x27;
    *(uint8_t*)0x7fff001fed52 = 0x60;
    *(uint8_t*)0x7fff001fed51 = 0xb0;
    *(uint64_t*)0x7fff001fed50 = v2974;

    // 0x142363536: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t294;
    *(uint8_t*)0x7fff001fedce = t295;
    *(uint8_t*)0x7fff001fedcd = t296;
    *(uint8_t*)0x7fff001fedcc = t297;
    *(uint8_t*)0x7fff001fedcb = t298;
    *(uint8_t*)0x7fff001fedca = t299;
    *(uint8_t*)0x7fff001fedc9 = t300;
    *(uint64_t*)0x7fff001fedc8 = v2997;

    // 0x142363542: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t301;
    *(uint8_t*)0x7fff001fedd6 = t302;
    *(uint8_t*)0x7fff001fedd5 = t303;
    *(uint8_t*)0x7fff001fedd4 = t304;
    *(uint8_t*)0x7fff001fedd3 = t305;
    *(uint8_t*)0x7fff001fedd2 = t306;
    *(uint8_t*)0x7fff001fedd1 = t307;
    *(uint64_t*)0x7fff001fedd0 = v3010;

    // 0x14236354e: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3023;

    // 0x14236355d: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t308;
    *(uint8_t*)0x7fff001fedfe = t309;
    *(uint8_t*)0x7fff001fedfd = t310;
    *(uint8_t*)0x7fff001fedfc = t311;
    *(uint8_t*)0x7fff001fedfb = t312;
    *(uint8_t*)0x7fff001fedfa = t313;
    *(uint8_t*)0x7fff001fedf9 = t314;
    *(uint64_t*)0x7fff001fedf8 = v3036;

    // 0x142363569: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3049;

    // 0x142363575: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t315;
    *(uint8_t*)0x7fff001fed6e = t316;
    *(uint8_t*)0x7fff001fed6d = t317;
    *(uint8_t*)0x7fff001fed6c = t318;
    *(uint8_t*)0x7fff001fed6b = t319;
    *(uint8_t*)0x7fff001fed6a = t320;
    *(uint8_t*)0x7fff001fed69 = t321;
    *(uint64_t*)0x7fff001fed68 = v3062;

    // 0x142363584: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t322;
    *(uint8_t*)0x7fff001fed2e = t323;
    *(uint8_t*)0x7fff001fed2d = t324;
    *(uint8_t*)0x7fff001fed2c = t325;
    *(uint8_t*)0x7fff001fed2b = t326;
    *(uint8_t*)0x7fff001fed2a = t327;
    *(uint8_t*)0x7fff001fed29 = t328;
    *(uint64_t*)0x7fff001fed28 = v3075;

    // 0x14236359b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t329;
    *(uint8_t*)0x7fff001fed36 = t330;
    *(uint8_t*)0x7fff001fed35 = t331;
    *(uint8_t*)0x7fff001fed34 = t332;
    *(uint8_t*)0x7fff001fed33 = t333;
    *(uint8_t*)0x7fff001fed32 = t334;
    *(uint8_t*)0x7fff001fed31 = t335;
    *(uint64_t*)0x7fff001fed30 = v3090;

    // 0x1423635a2: mov qword ptr [rsi + rax], r9
    *(uint64_t*)0x7fff001fed20 = v2982;

    // 0x1423635ed: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5d451ddccf5f0b0f;

    // 0x1423635f4: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3181;

    // 0x142363604: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x5d451ddccf5f0b10;

    // 0x14236360b: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fed27 = 0xf5;
    *(uint8_t*)0x7fff001fed26 = 0x42;
    *(uint8_t*)0x7fff001fed25 = 0x27;
    *(uint8_t*)0x7fff001fed24 = 0x1d;
    *(uint8_t*)0x7fff001fed23 = 0xf7;
    *(uint8_t*)0x7fff001fed22 = 0xbe;
    *(uint8_t*)0x7fff001fed21 = 0xd0;
    *(uint64_t*)0x7fff001fed20 = v3152;

    // 0x14236360f: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t336;
    *(uint8_t*)0x7fff001fed66 = t337;
    *(uint8_t*)0x7fff001fed65 = t338;
    *(uint8_t*)0x7fff001fed64 = t339;
    *(uint8_t*)0x7fff001fed63 = t340;
    *(uint8_t*)0x7fff001fed62 = t341;
    *(uint8_t*)0x7fff001fed61 = t342;
    *(uint64_t*)0x7fff001fed60 = v3088;

    // 0x14236366c: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x32397c94a0018495;

    // 0x142363673: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3336;

    // 0x142363687: cmp r15, r9
    *(bytes<0>*)<sym> = 0x32397c94a0018496;

    // 0x1423636d8: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v2929;

    // 0x1423636e3: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x6b;
    *(uint8_t*)0x7fff001fed5e = 0x15;
    *(uint8_t*)0x7fff001fed5d = 0xf3;
    *(uint8_t*)0x7fff001fed5c = 0xd5;
    *(uint8_t*)0x7fff001fed5b = 0x3d;
    *(uint8_t*)0x7fff001fed5a = 0x37;
    *(uint8_t*)0x7fff001fed59 = 0x92;
    *(uint64_t*)0x7fff001fed58 = v3473;

    // 0x142363745: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0x2;
    *(uint8_t*)0x7fff001fed71 = 0x56;
    *(uint64_t*)0x7fff001fed70 = v3600;

    // 0x14236386f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa9ca97925b76ca41;

    // 0x1423638ae: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x14236396e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4250;

    // 0x1423639b5: and edi, esi
    *(bytes<0>*)<sym> = t343;

    // 0x1423639b7: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t344;
    *(uint8_t*)0x7fff001fee16 = t345;
    *(uint8_t*)0x7fff001fee15 = t346;
    *(uint8_t*)0x7fff001fee14 = t347;
    *(uint8_t*)0x7fff001fee13 = t348;
    *(uint8_t*)0x7fff001fee12 = t349;
    *(uint8_t*)0x7fff001fee11 = t350;
    *(uint64_t*)0x7fff001fee10 = v4345;

    // 0x142363aa1: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4627;

    // 0x142363aec: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xa7b43b6f6d3b998b;

    // 0x142363b2f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x18;
    *(uint8_t*)0x7fff001fed8e = 0xfd;
    *(uint8_t*)0x7fff001fed8d = 0x2d;
    *(uint8_t*)0x7fff001fed8c = 0x49;
    *(uint8_t*)0x7fff001fed8b = 0xb2;
    *(uint8_t*)0x7fff001fed8a = 0x1a;
    *(uint8_t*)0x7fff001fed89 = 0x6a;
    *(uint64_t*)0x7fff001fed88 = v4794;

    // 0x142363c00: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x60;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x4;
    *(uint64_t*)0x7fff001feda0 = v4842;

    // 0x142363c3c: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4741;

    // 0x142363c66: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5160;

    // 0x142363cae: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x88;
    *(uint8_t*)0x7fff001fedae = 0x27;
    *(uint8_t*)0x7fff001fedad = 0x7c;
    *(uint8_t*)0x7fff001fedac = 0xc2;
    *(uint8_t*)0x7fff001fedab = 0x53;
    *(uint8_t*)0x7fff001fedaa = 0xad;
    *(uint8_t*)0x7fff001feda9 = 0xef;
    *(uint64_t*)0x7fff001feda8 = v5248;

    // 0x142363cdf: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5195;

    // 0x142363cf3: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t351;
    *(uint8_t*)0x7fff001fee2e = t352;
    *(uint8_t*)0x7fff001fee2d = t353;
    *(uint8_t*)0x7fff001fee2c = t354;
    *(uint8_t*)0x7fff001fee2b = t355;
    *(uint8_t*)0x7fff001fee2a = t356;
    *(uint8_t*)0x7fff001fee29 = t357;
    *(uint64_t*)0x7fff001fee28 = v5353;

    // 0x142363d11: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x85;
    *(uint8_t*)0x7fff001fed9e = 0x1f;
    *(uint8_t*)0x7fff001fed9d = 0x75;
    *(uint8_t*)0x7fff001fed9c = 0x5a;
    *(uint8_t*)0x7fff001fed9b = 0x96;
    *(uint8_t*)0x7fff001fed9a = 0x39;
    *(uint8_t*)0x7fff001fed99 = 0xbb;
    *(uint64_t*)0x7fff001fed98 = v5383;

    // 0x142363d1f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x85;
    *(uint8_t*)0x7fff001fed96 = 0x1f;
    *(uint8_t*)0x7fff001fed95 = 0xf5;
    *(uint8_t*)0x7fff001fed94 = 0x59;
    *(uint8_t*)0x7fff001fed93 = 0x96;
    *(uint8_t*)0x7fff001fed92 = 0x59;
    *(uint8_t*)0x7fff001fed91 = 0xab;
    *(uint64_t*)0x7fff001fed90 = v5403;

    // 0x142363d98: and ebx, 0x7e60c78
    *(bytes<0>*)<sym> = t358;

    // 0x142363da4: cmp rcx, r8
    *(bytes<0>*)<sym> = t359;

    // 0x142363dab: or r14d, ebx
    *(bytes<0>*)<sym> = t360;

    // 0x142363dae: cmp r8, rdi
    *(bytes<0>*)<sym> = t361;

    // 0x142363db1: adc r9d, 0
    *(bytes<0>*)<sym> = t362;

    // 0x142363db5: sub r9d, r14d
    *(bytes<0>*)<sym> = t363;

    // 0x142363db8: add r9d, 0x3f3063c
    *(bytes<0>*)<sym> = t364;

    // 0x142363e50: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v5824;

    // 0x142363ed3: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142363ed9: cmp r13d, edi
    *(bytes<0>*)<sym> = 0x3e5a3a;

    // 0x142363f11: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142363f20: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142363f34: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xdaac5f;

    // 0x142363ffa: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x142364004: cmp r9, rbx
    *(bytes<0>*)<sym> = v6446;

    // 0x14236407f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t372;
    *(uint8_t*)0x7fff001fee06 = t373;
    *(uint8_t*)0x7fff001fee05 = t374;
    *(uint8_t*)0x7fff001fee04 = t375;
    *(uint8_t*)0x7fff001fee03 = t376;
    *(uint8_t*)0x7fff001fee02 = t377;
    *(uint8_t*)0x7fff001fee01 = t378;
    *(uint64_t*)0x7fff001fee00 = v6674;

    // 0x1423640a8: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t379;
    *(uint8_t*)0x7fff001fedfe = t380;
    *(uint8_t*)0x7fff001fedfd = t381;
    *(uint8_t*)0x7fff001fedfc = t382;
    *(uint8_t*)0x7fff001fedfb = t383;
    *(uint8_t*)0x7fff001fedfa = t384;
    *(uint8_t*)0x7fff001fedf9 = t385;
    *(uint64_t*)0x7fff001fedf8 = v6727;

    // 0x142364170: mov r9d, eax
    *(bytes<0>*)<sym> = t386;

    // 0x142364178: and r9d, ebx
    *(bytes<0>*)<sym> = t387;

    // 0x14236417b: mov ecx, eax
    *(bytes<0>*)<sym> = t386;

    // 0x14236417d: and ecx, 0x358985
    *(bytes<0>*)<sym> = t388;

    // 0x142364183: add ecx, ecx
    *(bytes<0>*)<sym> = t389;

    // 0x142364185: lea r13d, [rax + 0x1358985]
    *(bytes<0>*)<sym> = t390;

    // 0x14236418c: and r13d, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x14236418f: neg ecx
    *(bytes<0>*)<sym> = t392;

    // 0x142364191: add ecx, eax
    *(bytes<0>*)<sym> = t393;

    // 0x142364193: add ecx, 0x1358985
    *(bytes<0>*)<sym> = t394;

    // 0x142364199: and ecx, ebx
    *(bytes<0>*)<sym> = t395;

    // 0x1423641a2: mov r8d, edi
    *(bytes<0>*)<sym> = t396;

    // 0x1423641a5: and r8d, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x1423641b5: and ebx, 0x9992b3
    *(bytes<0>*)<sym> = t398;

    // 0x1423641be: cmp ecx, r13d
    *(bytes<0>*)<sym> = t399;

    // 0x1423641c5: cmp r13d, r9d
    *(bytes<0>*)<sym> = t400;

    // 0x1423641c8: adc edi, 0x4cc959
    *(bytes<0>*)<sym> = t401;

    // 0x1423641e6: mov qword ptr [r9 + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x2;
    *(uint8_t*)0x7fff001ff009 = 0x56;
    *(uint64_t*)0x7fff001ff008 = v7123;

    // 0x1423641ed: sub r9d, ebx
    *(bytes<0>*)<sym> = t402;

    // 0x1423641f0: sub r9d, r15d
    *(bytes<0>*)<sym> = t403;

    // 0x1423641fd: and r13d, r12d
    *(bytes<0>*)<sym> = t404;

    // 0x142364200: and edi, r12d
    *(bytes<0>*)<sym> = t405;

    // 0x14236420e: and eax, 0x29d6
    *(bytes<0>*)<sym> = t406;

    // 0x142364213: add ebx, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x142364216: neg ebx
    *(bytes<0>*)<sym> = t408;

    // 0x14236421b: test ebx, 0x1ffffff
    *(bytes<0>*)<sym> = t409;

    // 0x142364225: and r14d, r15d
    *(bytes<0>*)<sym> = t410;

    // 0x14236422a: cmp r13d, edi
    *(bytes<0>*)<sym> = t411;

    // 0x142364230: or ebx, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x142364233: or ebx, eax
    *(bytes<0>*)<sym> = t413;

    // 0x142364235: cmp edi, r8d
    *(bytes<0>*)<sym> = t414;

    // 0x142364243: mov qword ptr [r13], rdi
    *(uint8_t*)0x7fff001fee47 = t415;
    *(uint8_t*)0x7fff001fee46 = t416;
    *(uint8_t*)0x7fff001fee45 = t417;
    *(uint8_t*)0x7fff001fee44 = t418;
    *(uint8_t*)0x7fff001fee43 = t419;
    *(uint8_t*)0x7fff001fee42 = t420;
    *(uint8_t*)0x7fff001fee41 = t421;
    *(uint64_t*)0x7fff001fee40 = v7297;

    // 0x14236424b: mov qword ptr [r13 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
    *(uint64_t*)0x7fff001fee48 = v7310;

    // 0x142364253: mov qword ptr [r13 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
    *(uint64_t*)0x7fff001fee70 = v7323;

    // 0x14236425b: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t436;
    *(uint8_t*)0x7fff001fef2e = t437;
    *(uint8_t*)0x7fff001fef2d = t438;
    *(uint8_t*)0x7fff001fef2c = t439;
    *(uint8_t*)0x7fff001fef2b = t440;
    *(uint8_t*)0x7fff001fef2a = t441;
    *(uint8_t*)0x7fff001fef29 = t442;
    *(uint64_t*)0x7fff001fef28 = v7336;

    // 0x142364262: mov qword ptr [r13 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v6778;

    // 0x142364269: mov qword ptr [r13 + 0xf8], r11
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x7f;
    *(uint8_t*)0x7fff001fef3c = 0xff;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x1f;
    *(uint8_t*)0x7fff001fef39 = 0xf0;
    *(uint64_t*)0x7fff001fef38 = v6957;

    // 0x142364270: mov qword ptr [r13 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t443;
    *(uint8_t*)0x7fff001fef9e = t444;
    *(uint8_t*)0x7fff001fef9d = t445;
    *(uint8_t*)0x7fff001fef9c = t446;
    *(uint8_t*)0x7fff001fef9b = t447;
    *(uint8_t*)0x7fff001fef9a = t448;
    *(uint8_t*)0x7fff001fef99 = t449;
    *(uint64_t*)0x7fff001fef98 = v6949;

    // 0x14236427c: sub r9d, ebx
    *(bytes<0>*)<sym> = t450;

    // 0x14236428c: add r9d, 0x34eb
    *(bytes<0>*)<sym> = t451;

    // 0x142364346: mov qword ptr [r13 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t452;
    *(uint8_t*)0x7fff001fefb6 = t453;
    *(uint8_t*)0x7fff001fefb5 = t454;
    *(uint8_t*)0x7fff001fefb4 = t455;
    *(uint8_t*)0x7fff001fefb3 = t456;
    *(uint8_t*)0x7fff001fefb2 = t457;
    *(uint8_t*)0x7fff001fefb1 = t458;
    *(uint64_t*)0x7fff001fefb0 = v7640;

    // 0x142364386: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7705;

    // 0x140444f68: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x4f;
    *(uint64_t*)0x7fff001fee38 = 0x140444f6d;

    // 0x140444f75: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x4f;
    *(uint64_t*)0x7fff001feff8 = 0x140444f79;

    // 0x140025696: push r14
    *(uint8_t*)0x7fff001feff7 = t459;
    *(uint8_t*)0x7fff001feff6 = t460;
    *(uint8_t*)0x7fff001feff5 = t461;
    *(uint8_t*)0x7fff001feff4 = t462;
    *(uint8_t*)0x7fff001feff3 = t463;
    *(uint8_t*)0x7fff001feff2 = t464;
    *(uint8_t*)0x7fff001feff1 = t465;
    *(uint64_t*)0x7fff001feff0 = v7930;

    // 0x140025698: push rsi
    *(uint8_t*)0x7fff001fefef = t466;
    *(uint8_t*)0x7fff001fefee = t467;
    *(uint8_t*)0x7fff001fefed = t468;
    *(uint8_t*)0x7fff001fefec = t469;
    *(uint8_t*)0x7fff001fefeb = t470;
    *(uint8_t*)0x7fff001fefea = t471;
    *(uint8_t*)0x7fff001fefe9 = t472;
    *(uint64_t*)0x7fff001fefe8 = v7938;

    // 0x140025699: push rdi
    *(uint8_t*)0x7fff001fefe7 = t473;
    *(uint8_t*)0x7fff001fefe6 = t474;
    *(uint8_t*)0x7fff001fefe5 = t475;
    *(uint8_t*)0x7fff001fefe4 = t476;
    *(uint8_t*)0x7fff001fefe3 = t477;
    *(uint8_t*)0x7fff001fefe2 = t478;
    *(uint8_t*)0x7fff001fefe1 = t479;
    *(uint64_t*)0x7fff001fefe0 = v7970;

    // 0x14002569a: push rbx
    *(uint8_t*)0x7fff001fefdf = t480;
    *(uint8_t*)0x7fff001fefde = t481;
    *(uint8_t*)0x7fff001fefdd = t482;
    *(uint8_t*)0x7fff001fefdc = t483;
    *(uint8_t*)0x7fff001fefdb = t484;
    *(uint8_t*)0x7fff001fefda = t485;
    *(uint8_t*)0x7fff001fefd9 = t486;
    *(uint64_t*)0x7fff001fefd8 = v7968;

    // 0x1400256db: mov qword ptr [rsi], r8
    *(uint8_t*)0x7fff001ff06f = t487;
    *(uint8_t*)0x7fff001ff06e = t488;
    *(uint8_t*)0x7fff001ff06d = t489;
    *(uint8_t*)0x7fff001ff06c = t490;
    *(uint8_t*)0x7fff001ff06b = t491;
    *(uint8_t*)0x7fff001ff06a = t492;
    *(uint8_t*)0x7fff001ff069 = t493;
    *(uint64_t*)0x7fff001ff068 = v7924;

    // 0x140025716: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x2;
    *(uint8_t*)0x7fff001fefa9 = 0x57;
    *(uint64_t*)0x7fff001fefa8 = 0x140025718;

    // 0x6c3a18dcbf004890: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t494;
    *(uint8_t*)0x6c3a18dcbf004890 = t494;

    // 0x6c3a18dcbf004892: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t495;
    *(uint8_t*)0x6c3a18dcbf004890 = t495;

    // 0x6c3a18dcbf004894: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t496;
    *(uint8_t*)0x6c3a18dcbf004890 = t496;

    // 0x6c3a18dcbf004896: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t497;
    *(uint8_t*)0x6c3a18dcbf004890 = t497;

    // 0x6c3a18dcbf004898: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t498;
    *(uint8_t*)0x6c3a18dcbf004890 = t498;

    // 0x6c3a18dcbf00489a: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t499;
    *(uint8_t*)0x6c3a18dcbf004890 = t499;

    // 0x6c3a18dcbf00489c: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t500;
    *(uint8_t*)0x6c3a18dcbf004890 = t500;

    // 0x6c3a18dcbf00489e: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t501;
    *(uint8_t*)0x6c3a18dcbf004890 = t501;

    // 0x6c3a18dcbf0048a0: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t502;
    *(uint8_t*)0x6c3a18dcbf004890 = t502;

    // 0x6c3a18dcbf0048a2: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t503;
    *(uint8_t*)0x6c3a18dcbf004890 = t503;

    // 0x6c3a18dcbf0048a4: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t504;
    *(uint8_t*)0x6c3a18dcbf004890 = t504;

    // 0x6c3a18dcbf0048a6: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t505;
    *(uint8_t*)0x6c3a18dcbf004890 = t505;

    // 0x6c3a18dcbf0048a8: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t506;
    *(uint8_t*)0x6c3a18dcbf004890 = t506;

    // 0x6c3a18dcbf0048aa: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t507;
    *(uint8_t*)0x6c3a18dcbf004890 = t507;

    // 0x6c3a18dcbf0048ac: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t508;
    *(uint8_t*)0x6c3a18dcbf004890 = t508;

    // 0x6c3a18dcbf0048ae: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t509;
    *(uint8_t*)0x6c3a18dcbf004890 = t509;

    // 0x6c3a18dcbf0048b0: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t510;
    *(uint8_t*)0x6c3a18dcbf004890 = t510;

    // 0x6c3a18dcbf0048b2: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t511;
    *(uint8_t*)0x6c3a18dcbf004890 = t511;

    // 0x6c3a18dcbf0048b4: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t512;
    *(uint8_t*)0x6c3a18dcbf004890 = t512;

    // 0x6c3a18dcbf0048b6: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t513;
    *(uint8_t*)0x6c3a18dcbf004890 = t513;

    // 0x6c3a18dcbf0048b8: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t514;
    *(uint8_t*)0x6c3a18dcbf004890 = t514;

    // 0x6c3a18dcbf0048ba: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t515;
    *(uint8_t*)0x6c3a18dcbf004890 = t515;

    // 0x6c3a18dcbf0048bc: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t516;
    *(uint8_t*)0x6c3a18dcbf004890 = t516;

    // 0x6c3a18dcbf0048be: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t517;
    *(uint8_t*)0x6c3a18dcbf004890 = t517;

    // 0x6c3a18dcbf0048c0: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t518;
    *(uint8_t*)0x6c3a18dcbf004890 = t518;

    // 0x6c3a18dcbf0048c2: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t519;
    *(uint8_t*)0x6c3a18dcbf004890 = t519;

    // 0x6c3a18dcbf0048c4: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t520;
    *(uint8_t*)0x6c3a18dcbf004890 = t520;

    // 0x6c3a18dcbf0048c6: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t521;
    *(uint8_t*)0x6c3a18dcbf004890 = t521;

    // 0x6c3a18dcbf0048c8: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t522;
    *(uint8_t*)0x6c3a18dcbf004890 = t522;

    // 0x6c3a18dcbf0048ca: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t523;
    *(uint8_t*)0x6c3a18dcbf004890 = t523;

    // 0x6c3a18dcbf0048cc: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t524;
    *(uint8_t*)0x6c3a18dcbf004890 = t524;

    // 0x6c3a18dcbf0048ce: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t525;
    *(uint8_t*)0x6c3a18dcbf004890 = t525;

    // 0x6c3a18dcbf0048d0: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t526;
    *(uint8_t*)0x6c3a18dcbf004890 = t526;

    // 0x6c3a18dcbf0048d2: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t527;
    *(uint8_t*)0x6c3a18dcbf004890 = t527;

    // 0x6c3a18dcbf0048d4: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t528;
    *(uint8_t*)0x6c3a18dcbf004890 = t528;

    // 0x6c3a18dcbf0048d6: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t529;
    *(uint8_t*)0x6c3a18dcbf004890 = t529;

    // 0x6c3a18dcbf0048d8: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t530;
    *(uint8_t*)0x6c3a18dcbf004890 = t530;

    // 0x6c3a18dcbf0048da: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t531;
    *(uint8_t*)0x6c3a18dcbf004890 = t531;

    // 0x6c3a18dcbf0048dc: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t532;
    *(uint8_t*)0x6c3a18dcbf004890 = t532;

    // 0x6c3a18dcbf0048de: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t533;
    *(uint8_t*)0x6c3a18dcbf004890 = t533;

    // 0x6c3a18dcbf0048e0: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t534;
    *(uint8_t*)0x6c3a18dcbf004890 = t534;

    // 0x6c3a18dcbf0048e2: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t535;
    *(uint8_t*)0x6c3a18dcbf004890 = t535;

    // 0x6c3a18dcbf0048e4: add byte ptr [rax], al
    *(uint8_t*)0x6c3a18dcbf004890 = t536;
    *(uint8_t*)0x6c3a18dcbf004890 = t536;
```
