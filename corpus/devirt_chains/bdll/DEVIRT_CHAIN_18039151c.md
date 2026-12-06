# Devirtualized pseudocode — chain bdll_18039151c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18039151c` |
| seed | `0x72e7eb1a4b9fc4f8` |
| insns_emulated | `3104` |
| expected_insns | `1017` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x580dc39674038c5f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 975 |
| raw mem_writes | 5367 |
| stmts after lifting | 2446 |
| constant-only writes before fold | 1367 |
| constant-only writes after fold  | 1367 |
| byte-stores coalesced | 134 |
| stmts killed by DCE | 715 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 6.33 |

## Final register state (meta.final_regs)

```
   rax = 0x84ffebdb9f032522
   rcx = 0xa868b7f35f0c8f71
   rdx = 0x15c8
   r12 = 0xcfa5ef6e24be4bb
   r13 = 0x0
   rsp = 0x7fff001fef48
   rip = 0x580dc39674038c61
```

## CSE common sub-expressions

```
    t1 = (v3116 + v3345)
    t2 = (v2885 + v3025)
    t3 = (v3400 - v3385)
    t4 = (v3402 + v3410)
    t5 = (v3472 - v3420)
    t6 = (v3480 + v3410)
    t7 = (v3507 + v3420)
    t8 = (v3515 + v3523)
    t9 = (v3541 + v3392)
   t10 = (v3548 - v3558)
   t11 = (v3575 + v3567)
   t12 = (v3589 - v3585)
   t13 = (v3605 + v3597)
   t14 = (v3615 + v3585)
   t15 = (v3623 + v3642)
   t16 = (v3726 - v3537)
   t17 = (v3749 + v3728)
   t18 = (v3756 - v3690)
   t19 = (v3772 + v3764)
   t20 = (v5127 ^ v5123)
   t21 = (v5129 * v5123)
   t22 = (v5140 >> 0x3c)
   t23 = (v5149 >> 0x20)
   t24 = (v5151 >> (zext<64>(extract<7:0>(v5142)) & 0x3f))
   t25 = (v5158 ^ v5136)
   t26 = (v5174 ^ v5172)
   t27 = (v5176 * v5172)
   t28 = (v5187 >> 0x3c)
   t29 = (v5196 >> 0x20)
   t30 = (v5198 >> (zext<64>(extract<7:0>(v5189)) & 0x3f))
   t31 = (v5165 * v5123)
   t32 = (v5205 ^ v5183)
   t33 = (v5216 * v5172)
   t34 = (v5212 ^ v5223)
   t35 = (v5236 ^ v5234)
   t36 = (v5238 * v5234)
   t37 = (v5249 >> 0x3c)
   t38 = (v5258 >> 0x20)
   t39 = (v5260 >> (zext<64>(extract<7:0>(v5251)) & 0x3f))
   t40 = (v5274 ^ v5227)
   t41 = (v5267 ^ v5245)
   t42 = (v5294 * v5234)
   t43 = (v5301 ^ v5223)
   t44 = (v5312 ^ v5305)
   t45 = (v5412 | v5321)
   t46 = concat(0x0, ((v5419 == 1) ? 0x1 : 0x0))
   t47 = (v5425 ^ v5423)
   t48 = (v5427 * v5423)
   t49 = (v5438 >> 0x3c)
   t50 = (v5447 >> 0x20)
   t51 = (v5449 >> (zext<64>(extract<7:0>(v5440)) & 0x3f))
   t52 = concat(0x0, (((v5419 == 1) ? 0x1 : 0x0) & 0x1))
   t53 = (v5456 ^ v5434)
   t54 = (v5485 * v5423)
   t55 = (v5492 ^ v5223)
   t56 = (v5503 ^ v5496)
   t57 = concat(0x0, ((v5517 == 1) ? 0x1 : 0x0))
   t58 = (v5536 ^ v5534)
   t59 = (v5538 * v5534)
   t60 = (v5549 >> 0x3c)
   t61 = (v5558 >> 0x20)
   t62 = (v5560 >> (zext<64>(extract<7:0>(v5551)) & 0x3f))
   t63 = zext<?>(v5575)
   t64 = zext<?>(v5578)
   t65 = (v5567 ^ v5545)
   t66 = (v5599 * v5534)
   t67 = (v5606 ^ v5223)
   t68 = (v5610 - v5377)
   t69 = (v5617 - v5408)
   t70 = (v5675 + v5625)
   t71 = (v5677 * v5586)
   t72 = (v5408 + v5685)
   t73 = (v5689 + v5377)
   t74 = (v5710 - v5702)
   t75 = (v6048 - v5685)
   t76 = (v6056 - v5878)
   t77 = (v6072 + v6064)
   t78 = (v6090 + v5689)
   t79 = (v6098 + v5878)
   t80 = (v6106 + v6118)
   t81 = (v6149 - v6151)
   t82 = (v6165 | v6172)
   t83 = (v6185 * v6153)
   t84 = zext<?>(v6205)
   t85 = zext<?>(v6208)
   t86 = (v6216 >> 0x15)
   t87 = concat(0x0, ((v6234 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v6242)
   t89 = (v6251 << 0x15)
   t90 = (v6209 | v6253)
   t91 = (v6267 >> 0x2a)
   t92 = concat(0x0, ((v6288 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v6292)
   t94 = zext<?>(v6300)
   t95 = (v6309 & v6260)
   t96 = zext<?>(v6318)
   t97 = (v6301 << 0x2a)
   t98 = (v6311 | v6326)
   t99 = (v6147 >> 0x3f)
  t100 = concat(extract<63:8>(v6319), ((v6352 == 1) ? 0x1 : 0x0))
  t101 = concat(0x0, (((v6234 == 1) ? 0x1 : 0x0) & ((v6352 == 1) ? 0x1 : 0x0)))
  t102 = concat(0x0, ((((v6234 == 1) ? 0x1 : 0x0) & ((v6352 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6340)))
  t103 = zext<?>(v6371)
  t104 = (v6372 << 0x3f)
  t105 = ((extract<0:0>((v6333 >> 0x3f)) == 0) ? v6333 : (v6333 & (v6333 - 0x8000000000000000)))
  t106 = (v6382 | v6374)
  t107 = (v6391 - v6151)
  t108 = (v6393 - v6192)
  t109 = (v6409 + v6192)
  t110 = (v6413 + v6151)
  t111 = (v6172 | v6161)
  t112 = (v6456 - v6458)
  t113 = concat(extract<63:8>(v6421), 0x0)
  t114 = zext<?>(v6470)
  t115 = concat(extract<63:8>(v6471), 0xa6)
  t116 = (v6514 * v6507)
  t117 = (v6384 - v6458)
  t118 = (v6520 - v6516)
  t119 = (v6516 + v6458)
  t120 = (v6544 + v6536)
  t121 = (v6507 * v3364)
  t122 = zext<?>(v6560)
  t123 = (v6561 + v3345)
  t124 = (v6563 - v6556)
  t125 = (v6556 + v3325)
  t126 = (v6587 + v6579)
  t127 = (v6589 + v6597)
  t128 = (v6620 * v6622)
  t129 = (v6630 * v6628)
  t130 = (v6636 * v6622)
  t131 = (v6632 - v6665)
  t132 = (v6624 + v6689)
  t133 = (v6643 - v6689)
  t134 = (v6669 + v6713)
  t135 = (v6705 * v6440)
  t136 = (v6697 + v6742)
  t137 = (v6723 - v6742)
  t138 = (v6762 + v6746)
  t139 = (v6774 | v5276)
  t140 = (v6713 - v6783)
  t141 = (v6776 | v5314)
  t142 = concat(extract<63:8>(v6804), ((v6809 == 0) ? 0x1 : 0x0))
  t143 = concat(extract<63:8>(v6804), (((v6809 == 0) ? 0x1 : 0x0) & 0xa6))
  t144 = zext<?>(v6828)
  t145 = (v6829 | v6196)
  t146 = (v6842 * v6785)
  t147 = (v6849 + v6783)
  t148 = (v6872 | v6440)
  t149 = (v6883 * v3728)
  t150 = (v6903 + v6458)
  t151 = (v7039 * v7041)
  t152 = (v7049 * v7047)
  t153 = (v7055 * v7041)
  t154 = (v7031 ^ v7066)
  t155 = (v7075 * v7068)
  t156 = (v7068 + v7051)
  t157 = (v7043 + v7089)
  t158 = (v7051 - v7089)
  t159 = (v7077 + v7101)
  t160 = (v7062 - v7121)
  t161 = (v7148 ^ v7066)
  t162 = (v7156 + v7101)
  t163 = (v7129 * v6440)
  t164 = (v7163 - v7171)
  t165 = (v7191 + v7171)
  t166 = (v7199 + v7209)
  t167 = (v7221 - v7223)
  t168 = (v6174 | v7207)
  t169 = (v7225 * v7240)
  t170 = (v7247 + v7223)
  t171 = (v7066 - v7270)
  t172 = (v7272 * v7240)
  t173 = (v7280 + v7270)
  t174 = (v7889 * v6440)
  t175 = (v7879 - v7897)
  t176 = (v7911 + v7909)
  t177 = (v7933 + v7897)
  t178 = (v7941 + v7921)
  t179 = (v7957 + v7949)
  t180 = (v7959 + v6128)
  t181 = zext<?>(v8177)
  t182 = (v8182 * v8180)
  t183 = (v8188 >> 0x20)
  t184 = (v8197 >> 0x3c)
  t185 = (v8190 >> (zext<64>(extract<7:0>(v8199)) & 0x3f))
  t186 = (v8206 ^ v8184)
  t187 = (v8213 * v8180)
  t188 = (v8220 ^ v8029)
  t189 = (0x118 + v8007)
  t190 = (v8233 * v8224)
  t191 = (v8239 ^ v8029)
  t192 = (v8241 ^ v8235)
  t193 = (v8255 * v8224)
  t194 = (v8261 - v8257)
  t195 = extract<63:56>(v2059)
  t196 = extract<55:48>(v2059)
  t197 = extract<47:40>(v2059)
  t198 = extract<39:32>(v2059)
  t199 = extract<31:24>(v2059)
  t200 = extract<23:16>(v2059)
  t201 = extract<15:8>(v2059)
  t202 = extract<63:56>(v2050)
  t203 = extract<55:48>(v2050)
  t204 = extract<47:40>(v2050)
  t205 = extract<39:32>(v2050)
  t206 = extract<31:24>(v2050)
  t207 = extract<23:16>(v2050)
  t208 = extract<15:8>(v2050)
  t209 = extract<63:56>(v2056)
  t210 = extract<55:48>(v2056)
  t211 = extract<47:40>(v2056)
  t212 = extract<39:32>(v2056)
  t213 = extract<31:24>(v2056)
  t214 = extract<23:16>(v2056)
  t215 = extract<15:8>(v2056)
  t216 = extract<63:56>(v2048)
  t217 = extract<55:48>(v2048)
  t218 = extract<47:40>(v2048)
  t219 = extract<39:32>(v2048)
  t220 = extract<31:24>(v2048)
  t221 = extract<23:16>(v2048)
  t222 = extract<15:8>(v2048)
  t223 = extract<63:56>(v2049)
  t224 = extract<55:48>(v2049)
  t225 = extract<47:40>(v2049)
  t226 = extract<39:32>(v2049)
  t227 = extract<31:24>(v2049)
  t228 = extract<23:16>(v2049)
  t229 = extract<15:8>(v2049)
  t230 = extract<63:56>(v2055)
  t231 = extract<55:48>(v2055)
  t232 = extract<47:40>(v2055)
  t233 = extract<39:32>(v2055)
  t234 = extract<31:24>(v2055)
  t235 = extract<23:16>(v2055)
  t236 = extract<15:8>(v2055)
  t237 = extract<63:56>(v2054)
  t238 = extract<55:48>(v2054)
  t239 = extract<47:40>(v2054)
  t240 = extract<39:32>(v2054)
  t241 = extract<31:24>(v2054)
  t242 = extract<23:16>(v2054)
  t243 = extract<15:8>(v2054)
  t244 = extract<63:56>(v2051)
  t245 = extract<55:48>(v2051)
  t246 = extract<47:40>(v2051)
  t247 = extract<39:32>(v2051)
  t248 = extract<31:24>(v2051)
  t249 = extract<23:16>(v2051)
  t250 = extract<15:8>(v2051)
  t251 = extract<63:56>(v2247)
  t252 = extract<55:48>(v2247)
  t253 = extract<47:40>(v2247)
  t254 = extract<39:32>(v2247)
  t255 = extract<31:24>(v2247)
  t256 = extract<23:16>(v2247)
  t257 = extract<15:8>(v2247)
  t258 = extract<63:56>(v2058)
  t259 = extract<55:48>(v2058)
  t260 = extract<47:40>(v2058)
  t261 = extract<39:32>(v2058)
  t262 = extract<31:24>(v2058)
  t263 = extract<23:16>(v2058)
  t264 = extract<15:8>(v2058)
  t265 = extract<63:56>(v2053)
  t266 = extract<55:48>(v2053)
  t267 = extract<47:40>(v2053)
  t268 = extract<39:32>(v2053)
  t269 = extract<31:24>(v2053)
  t270 = extract<23:16>(v2053)
  t271 = extract<15:8>(v2053)
  t272 = extract<63:56>(v2057)
  t273 = extract<55:48>(v2057)
  t274 = extract<47:40>(v2057)
  t275 = extract<39:32>(v2057)
  t276 = extract<31:24>(v2057)
  t277 = extract<23:16>(v2057)
  t278 = extract<15:8>(v2057)
  t279 = extract<63:56>(v2973)
  t280 = extract<55:48>(v2973)
  t281 = extract<47:40>(v2973)
  t282 = extract<39:32>(v2973)
  t283 = extract<31:24>(v2973)
  t284 = extract<23:16>(v2973)
  t285 = extract<15:8>(v2973)
  t286 = extract<63:56>(v2986)
  t287 = extract<55:48>(v2986)
  t288 = extract<47:40>(v2986)
  t289 = extract<39:32>(v2986)
  t290 = extract<31:24>(v2986)
  t291 = extract<23:16>(v2986)
  t292 = extract<15:8>(v2986)
  t293 = extract<63:56>(v3012)
  t294 = extract<55:48>(v3012)
  t295 = extract<47:40>(v3012)
  t296 = extract<39:32>(v3012)
  t297 = extract<31:24>(v3012)
  t298 = extract<23:16>(v3012)
  t299 = extract<15:8>(v3012)
  t300 = extract<63:56>(v3025)
  t301 = extract<55:48>(v3025)
  t302 = extract<47:40>(v3025)
  t303 = extract<39:32>(v3025)
  t304 = extract<31:24>(v3025)
  t305 = extract<23:16>(v3025)
  t306 = extract<15:8>(v3025)
  t307 = extract<63:56>(v3038)
  t308 = extract<55:48>(v3038)
  t309 = extract<47:40>(v3038)
  t310 = extract<39:32>(v3038)
  t311 = extract<31:24>(v3038)
  t312 = extract<23:16>(v3038)
  t313 = extract<15:8>(v3038)
  t314 = extract<63:56>(v3051)
  t315 = extract<55:48>(v3051)
  t316 = extract<47:40>(v3051)
  t317 = extract<39:32>(v3051)
  t318 = extract<31:24>(v3051)
  t319 = extract<23:16>(v3051)
  t320 = extract<15:8>(v3051)
  t321 = extract<63:56>(v3064)
  t322 = extract<55:48>(v3064)
  t323 = extract<47:40>(v3064)
  t324 = extract<39:32>(v3064)
  t325 = extract<31:24>(v3064)
  t326 = extract<23:16>(v3064)
  t327 = extract<15:8>(v3064)
  t328 = extract<63:56>(v3077)
  t329 = extract<55:48>(v3077)
  t330 = extract<47:40>(v3077)
  t331 = extract<39:32>(v3077)
  t332 = extract<31:24>(v3077)
  t333 = extract<23:16>(v3077)
  t334 = extract<15:8>(v3077)
  t335 = extract<63:56>(v3364)
  t336 = extract<55:48>(v3364)
  t337 = extract<47:40>(v3364)
  t338 = extract<39:32>(v3364)
  t339 = extract<31:24>(v3364)
  t340 = extract<23:16>(v3364)
  t341 = extract<15:8>(v3364)
  t342 = extract<63:56>(v3728)
  t343 = extract<55:48>(v3728)
  t344 = extract<47:40>(v3728)
  t345 = extract<39:32>(v3728)
  t346 = extract<31:24>(v3728)
  t347 = extract<23:16>(v3728)
  t348 = extract<15:8>(v3728)
  t349 = extract<63:56>(v5276)
  t350 = extract<55:48>(v5276)
  t351 = extract<47:40>(v5276)
  t352 = extract<39:32>(v5276)
  t353 = extract<31:24>(v5276)
  t354 = extract<23:16>(v5276)
  t355 = extract<15:8>(v5276)
  t356 = extract<63:56>(v5314)
  t357 = extract<55:48>(v5314)
  t358 = extract<47:40>(v5314)
  t359 = extract<39:32>(v5314)
  t360 = extract<31:24>(v5314)
  t361 = extract<23:16>(v5314)
  t362 = extract<15:8>(v5314)
  t363 = extract<63:56>(v5512)
  t364 = extract<55:48>(v5512)
  t365 = extract<47:40>(v5512)
  t366 = extract<39:32>(v5512)
  t367 = extract<31:24>(v5512)
  t368 = extract<23:16>(v5512)
  t369 = extract<15:8>(v5512)
  t370 = (((v5419 == 1) ? 0x1 : 0x0) & 0x1)
  t371 = zext<?>(v5574)
  t372 = (extract<31:0>(v5532) & v5575)
  t373 = extract<63:56>(v5579)
  t374 = extract<55:48>(v5579)
  t375 = extract<47:40>(v5579)
  t376 = extract<39:32>(v5579)
  t377 = extract<31:24>(v5578)
  t378 = extract<23:16>(v5578)
  t379 = extract<15:8>(v5578)
  t380 = extract<63:56>(v5689)
  t381 = extract<55:48>(v5689)
  t382 = extract<47:40>(v5689)
  t383 = extract<39:32>(v5689)
  t384 = extract<31:24>(v5689)
  t385 = extract<23:16>(v5689)
  t386 = extract<15:8>(v5689)
  t387 = extract<63:56>(v6128)
  t388 = extract<55:48>(v6128)
  t389 = extract<47:40>(v6128)
  t390 = extract<39:32>(v6128)
  t391 = extract<31:24>(v6128)
  t392 = extract<23:16>(v6128)
  t393 = extract<15:8>(v6128)
  t394 = extract<31:0>((v6147 + v6203))
  t395 = (v6205 & 0x1fffff)
  t396 = (v6208 - 0x14b0)
  t397 = (extract<31:0>(v6218) + extract<31:0>(v6240))
  t398 = (v6242 & 0x1fffff)
  t399 = (extract<31:0>(v6290) & extract<31:0>(v6240))
  t400 = (v6292 + extract<31:0>(v6269))
  t401 = (v6242 | v6300)
  t402 = (v6318 & 0x1fffff)
  t403 = ((((v6234 == 1) ? 0x1 : 0x0) & ((v6352 == 1) ? 0x1 : 0x0)) ^ extract<7:0>(v6340))
  t404 = zext<?>(v6370)
  t405 = extract<63:56>(v6421)
  t406 = extract<55:48>(v6421)
  t407 = extract<47:40>(v6421)
  t408 = extract<39:32>(v6421)
  t409 = extract<31:24>(v6421)
  t410 = extract<23:16>(v6421)
  t411 = extract<15:8>(v6421)
  t412 = extract<31:0>(v6468)
  t413 = extract<31:0>(v3064)
  t414 = extract<63:56>(v6601)
  t415 = extract<55:48>(v6601)
  t416 = extract<47:40>(v6601)
  t417 = extract<39:32>(v6601)
  t418 = extract<31:24>(v6601)
  t419 = extract<23:16>(v6601)
  t420 = extract<15:8>(v6601)
  t421 = extract<63:56>(v6440)
  t422 = extract<55:48>(v6440)
  t423 = extract<47:40>(v6440)
  t424 = extract<39:32>(v6440)
  t425 = extract<31:24>(v6440)
  t426 = extract<23:16>(v6440)
  t427 = extract<15:8>(v6440)
  t428 = (((v6809 == 0) ? 0x1 : 0x0) & 0xa6)
  t429 = zext<?>(v6827)
  t430 = extract<63:56>(v6853)
  t431 = extract<55:48>(v6853)
  t432 = extract<47:40>(v6853)
  t433 = extract<39:32>(v6853)
  t434 = extract<31:24>(v6853)
  t435 = extract<23:16>(v6853)
  t436 = extract<15:8>(v6853)
  t437 = extract<63:56>(v6874)
  t438 = extract<55:48>(v6874)
  t439 = extract<47:40>(v6874)
  t440 = extract<39:32>(v6874)
  t441 = extract<31:24>(v6874)
  t442 = extract<23:16>(v6874)
  t443 = extract<15:8>(v6874)
  t444 = extract<63:56>(v7251)
  t445 = extract<55:48>(v7251)
  t446 = extract<47:40>(v7251)
  t447 = extract<39:32>(v7251)
  t448 = extract<31:24>(v7251)
  t449 = extract<23:16>(v7251)
  t450 = extract<15:8>(v7251)
  t451 = extract<63:56>(v7352)
  t452 = extract<55:48>(v7352)
  t453 = extract<47:40>(v7352)
  t454 = extract<39:32>(v7352)
  t455 = extract<31:24>(v7352)
  t456 = extract<23:16>(v7352)
  t457 = extract<15:8>(v7352)
  t458 = extract<63:56>(v7365)
  t459 = extract<55:48>(v7365)
  t460 = extract<47:40>(v7365)
  t461 = extract<39:32>(v7365)
  t462 = extract<31:24>(v7365)
  t463 = extract<23:16>(v7365)
  t464 = extract<15:8>(v7365)
  t465 = extract<63:56>(v6548)
  t466 = extract<55:48>(v6548)
  t467 = extract<47:40>(v6548)
  t468 = extract<39:32>(v6548)
  t469 = extract<31:24>(v6548)
  t470 = extract<23:16>(v6548)
  t471 = extract<15:8>(v6548)
  t472 = extract<63:56>(v7389)
  t473 = extract<55:48>(v7389)
  t474 = extract<47:40>(v7389)
  t475 = extract<39:32>(v7389)
  t476 = extract<31:24>(v7389)
  t477 = extract<23:16>(v7389)
  t478 = extract<15:8>(v7389)
  t479 = extract<63:56>(v6766)
  t480 = extract<55:48>(v6766)
  t481 = extract<47:40>(v6766)
  t482 = extract<39:32>(v6766)
  t483 = extract<31:24>(v6766)
  t484 = extract<23:16>(v6766)
  t485 = extract<15:8>(v6766)
  t486 = extract<63:56>(v7413)
  t487 = extract<55:48>(v7413)
  t488 = extract<47:40>(v7413)
  t489 = extract<39:32>(v7413)
  t490 = extract<31:24>(v7413)
  t491 = extract<23:16>(v7413)
  t492 = extract<15:8>(v7413)
  t493 = extract<63:56>(v6907)
  t494 = extract<55:48>(v6907)
  t495 = extract<47:40>(v6907)
  t496 = extract<39:32>(v6907)
  t497 = extract<31:24>(v6907)
  t498 = extract<23:16>(v6907)
  t499 = extract<15:8>(v6907)
  t500 = extract<63:56>(v7213)
  t501 = extract<55:48>(v7213)
  t502 = extract<47:40>(v7213)
  t503 = extract<39:32>(v7213)
  t504 = extract<31:24>(v7213)
  t505 = extract<23:16>(v7213)
  t506 = extract<15:8>(v7213)
  t507 = extract<63:56>(v7461)
  t508 = extract<55:48>(v7461)
  t509 = extract<47:40>(v7461)
  t510 = extract<39:32>(v7461)
  t511 = extract<31:24>(v7461)
  t512 = extract<23:16>(v7461)
  t513 = extract<15:8>(v7461)
  t514 = extract<63:56>(v7284)
  t515 = extract<55:48>(v7284)
  t516 = extract<47:40>(v7284)
  t517 = extract<39:32>(v7284)
  t518 = extract<31:24>(v7284)
  t519 = extract<23:16>(v7284)
  t520 = extract<15:8>(v7284)
  t521 = extract<63:56>(v8023)
  t522 = extract<55:48>(v8023)
  t523 = extract<47:40>(v8023)
  t524 = extract<39:32>(v8023)
  t525 = extract<31:24>(v8023)
  t526 = extract<23:16>(v8023)
  t527 = extract<15:8>(v8023)
  t528 = extract<63:56>(v8027)
  t529 = extract<55:48>(v8027)
  t530 = extract<47:40>(v8027)
  t531 = extract<39:32>(v8027)
  t532 = extract<31:24>(v8027)
  t533 = extract<23:16>(v8027)
  t534 = extract<15:8>(v8027)
  t535 = extract<63:56>(v8043)
  t536 = extract<55:48>(v8043)
  t537 = extract<47:40>(v8043)
  t538 = extract<39:32>(v8043)
  t539 = extract<31:24>(v8043)
  t540 = extract<23:16>(v8043)
  t541 = extract<15:8>(v8043)
  t542 = extract<63:56>(v8001)
  t543 = extract<55:48>(v8001)
  t544 = extract<47:40>(v8001)
  t545 = extract<39:32>(v8001)
  t546 = extract<31:24>(v8001)
  t547 = extract<23:16>(v8001)
  t548 = extract<15:8>(v8001)
  t549 = extract<63:56>(v8057)
  t550 = extract<55:48>(v8057)
  t551 = extract<47:40>(v8057)
  t552 = extract<39:32>(v8057)
  t553 = extract<31:24>(v8057)
  t554 = extract<23:16>(v8057)
  t555 = extract<15:8>(v8057)
  t556 = extract<63:56>(v8035)
  t557 = extract<55:48>(v8035)
  t558 = extract<47:40>(v8035)
  t559 = extract<39:32>(v8035)
  t560 = extract<31:24>(v8035)
  t561 = extract<23:16>(v8035)
  t562 = extract<15:8>(v8035)
  t563 = extract<31:0>(v8015)
  t564 = extract<7:0>(v8257)
  t565 = (0x2 * extract<7:0>(v8257))
  t566 = (0x3 * extract<7:0>(v8257))
  t567 = (0x4 * extract<7:0>(v8257))
  t568 = (0x5 * extract<7:0>(v8257))
  t569 = (0x6 * extract<7:0>(v8257))
  t570 = (0x7 * extract<7:0>(v8257))
  t571 = (0x8 * extract<7:0>(v8257))
  t572 = (0x9 * extract<7:0>(v8257))
  t573 = (0xa * extract<7:0>(v8257))
  t574 = (0xb * extract<7:0>(v8257))
  t575 = (0xc * extract<7:0>(v8257))
  t576 = (0xd * extract<7:0>(v8257))
  t577 = (0xe * extract<7:0>(v8257))
  t578 = (0xf * extract<7:0>(v8257))
  t579 = (0x10 * extract<7:0>(v8257))
  t580 = (0x11 * extract<7:0>(v8257))
  t581 = (0x12 * extract<7:0>(v8257))
  t582 = (0x13 * extract<7:0>(v8257))
  t583 = (0x14 * extract<7:0>(v8257))
  t584 = (0x15 * extract<7:0>(v8257))
  t585 = (0x16 * extract<7:0>(v8257))
  t586 = (0x17 * extract<7:0>(v8257))
  t587 = (0x18 * extract<7:0>(v8257))
  t588 = (0x19 * extract<7:0>(v8257))
  t589 = (0x1a * extract<7:0>(v8257))
  t590 = (0x1b * extract<7:0>(v8257))
  t591 = (0x1c * extract<7:0>(v8257))
  t592 = (0x1d * extract<7:0>(v8257))
  t593 = (0x1e * extract<7:0>(v8257))
  t594 = (0x1f * extract<7:0>(v8257))
  t595 = (0x20 * extract<7:0>(v8257))
  t596 = (0x21 * extract<7:0>(v8257))
  t597 = (0x22 * extract<7:0>(v8257))
  t598 = (0x23 * extract<7:0>(v8257))
  t599 = (0x24 * extract<7:0>(v8257))
  t600 = (0x25 * extract<7:0>(v8257))
  t601 = (0x26 * extract<7:0>(v8257))
  t602 = (0x27 * extract<7:0>(v8257))
  t603 = (0x28 * extract<7:0>(v8257))
  t604 = (0x29 * extract<7:0>(v8257))
  t605 = (0x2a * extract<7:0>(v8257))
  t606 = (0x2b * extract<7:0>(v8257))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18021b449: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1806ae54d: mov rbp, rsp
    rbp = v2783;

    // 0x1806ae557: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1806ae55f: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1806ae578: mov r9, rax
    r9 = v2818;

    // 0x1806ae5b3: mov r8, rcx
    r8 = v2877;

    // 0x1806ae5d2: mov rsi, rax
    rsi = v2891;

    // 0x1806ae5e5: imul rdi, r8
    rdi = v2911;

    // 0x1806ae5e9: mov r14, r8
    r14 = v2879;

    // 0x1806ae60c: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1806ae617: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1806ae620: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1806ae629: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1806ae635: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1806ae641: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x1806ae650: mov r15, qword ptr [r12 + 0xb8]
    r15 = v2054;

    // 0x1806ae65c: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x1806ae66b: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1806ae677: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1806ae686: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x1806ae692: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1806ae69e: mov r10, qword ptr [r12 + 0x78]
    r10 = v2048;

    // 0x1806ae6be: mov rsi, rax
    rsi = v2891;

    // 0x1806ae6d1: imul rdi, r14
    rdi = v3152;

    // 0x1806ae6e5: mov rdx, qword ptr [rsi + rdx]
    rdx = v2952;

    // 0x1806ae6fd: mov rsi, rax
    rsi = v2891;

    // 0x1806ae710: imul rdi, r14
    rdi = v3216;

    // 0x1806ae724: mov rdx, qword ptr [rsi + rdx]
    rdx = v2952;

    // 0x1806ae73c: mov rsi, rax
    rsi = v2891;

    // 0x1806ae74f: imul rdi, r14
    rdi = v3280;

    // 0x1806ae763: mov rdx, qword ptr [rsi + rdx]
    rdx = v2952;

    // 0x1806ae796: add r10, rsi
    r10 = t1;

    // 0x1806ae7ad: add rcx, r8
    rcx = t2;

    // 0x1806ae7b0: mov rsi, rcx
    rsi = v3392;

    // 0x1806ae7b3: sub rsi, rdx
    rsi = t3;

    // 0x1806ae7c0: add rsi, rdi
    rsi = t4;

    // 0x1806ae7c3: imul rsi, r14
    rsi = v3412;

    // 0x1806ae7c7: mov r13, r14
    r13 = v2923;

    // 0x1806ae7f3: mov r8, rax
    r8 = v2891;

    // 0x1806ae7f9: sub r8, rsi
    r8 = t5;

    // 0x1806ae7fc: add r8, rdi
    r8 = t6;

    // 0x1806ae809: add rdx, rsi
    rdx = t7;

    // 0x1806ae80c: imul r8, r14
    r8 = v3488;

    // 0x1806ae810: add rdx, r8
    rdx = t8;

    // 0x1806ae81d: mov r10, qword ptr [rsi + rdx]
    r10 = v2952;

    // 0x1806ae82e: add rdx, rcx
    rdx = t9;

    // 0x1806ae83e: mov r8, rbx
    r8 = v2807;

    // 0x1806ae841: sub rdx, rcx
    rdx = t10;

    // 0x1806ae84e: add rsi, rdx
    rsi = t11;

    // 0x1806ae851: imul rsi, r13
    rsi = v3577;

    // 0x1806ae858: sub rax, rsi
    rax = t12;

    // 0x1806ae865: add rdx, rax
    rdx = t13;

    // 0x1806ae86b: add rcx, rsi
    rcx = t14;

    // 0x1806ae872: imul rdx, r14
    rdx = v3607;

    // 0x1806ae876: add rcx, rdx
    rcx = t15;

    // 0x1806ae883: mov rdi, qword ptr [rax + rcx]
    rdi = v2952;

    // 0x1806ae89e: imul rbx, rax
    rbx = v3660;

    // 0x1806ae8b8: mov rdx, rax
    rdx = v3722;

    // 0x1806ae8bb: mov rax, r15
    rax = v3038;

    // 0x1806ae8be: sub rax, r10
    rax = t16;

    // 0x1806ae8d5: add rsi, rax
    rsi = t17;

    // 0x1806ae8d8: sub rsi, rbx
    rsi = t18;

    // 0x1806ae8e5: add r13, rsi
    r13 = t19;

    // 0x1806ae8e8: imul r13, rdx
    r13 = v3774;

    // 0x1806ae8f5: mov rcx, rdi
    rcx = v3656;

    // 0x1806ae91e: mov r14, r10
    r14 = v3537;

    // 0x1806ae98f: mov rax, qword ptr [rbp - 0x40]
    rax = v3090;

    // 0x1806ae9b7: mov rax, r10
    rax = v3537;

    // 0x1806ae9ef: imul rax, qword ptr [rbp - 0x20]
    rax = v4180;

    // 0x1806aea24: mov r11, r10
    r11 = v3537;

    // 0x1806aea2e: mov rcx, r11
    rcx = v4244;

    // 0x1806aea35: mov r9, r11
    r9 = v4244;

    // 0x1806aea3c: shr r9, cl
    r9 = v4259;

    // 0x1806aea4c: mov r15, r10
    r15 = v3537;

    // 0x1806aea56: mov rcx, r15
    rcx = v4291;

    // 0x1806aea5d: mov r14, r15
    r14 = v4291;

    // 0x1806aea7f: mov r15, r10
    r15 = v3537;

    // 0x1806aea89: mov rcx, r15
    rcx = v4353;

    // 0x1806aea97: mov r12, r15
    r12 = v4353;

    // 0x1806aeacf: mov r15, r10
    r15 = v3537;

    // 0x1806aead9: mov rcx, r15
    rcx = v4441;

    // 0x1806aeae0: mov r12, r15
    r12 = v4441;

    // 0x1806aeb27: mov rcx, r10
    rcx = v4535;

    // 0x1806aeb2e: mov r12, r10
    r12 = v4535;

    // 0x1806aeb64: mov r13, qword ptr [rbp - 0x78]
    r13 = v3656;

    // 0x1806aeb68: mov r8, r13
    r8 = v4610;

    // 0x1806aeb72: mov rcx, r8
    rcx = v4621;

    // 0x1806aeb79: mov rax, r8
    rax = v4621;

    // 0x1806aeb9b: mov r9, r13
    r9 = v4610;

    // 0x1806aeba5: mov rcx, r9
    rcx = v4683;

    // 0x1806aebac: mov rdx, r9
    rdx = v4683;

    // 0x1806aebca: mov r9, r13
    r9 = v4610;

    // 0x1806aebcd: mov r10, r13
    r10 = v4610;

    // 0x1806aebd7: mov rcx, r9
    rcx = v4743;

    // 0x1806aebde: mov r11, r9
    r11 = v4743;

    // 0x1806aec13: mov r8, rax
    r8 = v4812;

    // 0x1806aec1d: mov r12, qword ptr [rbp - 0x38]
    r12 = v3565;

    // 0x1806aec24: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2923;

    // 0x1806aec38: sub r13, rsi
    r13 = v4856;

    // 0x1806aec42: imul r13, rax
    r13 = v4866;

    // 0x1806aec46: mov rax, rcx
    rax = v4774;

    // 0x1806aec59: mov r9, r10
    r9 = v4734;

    // 0x1806aec63: mov rcx, r9
    rcx = v4900;

    // 0x1806aec6a: mov r11, r9
    r11 = v4900;

    // 0x1806aec99: mov r11, rax
    r11 = v4981;

    // 0x1806aeca6: mov r8, r10
    r8 = v4734;

    // 0x1806aecb0: mov rcx, r8
    rcx = v4996;

    // 0x1806aecb7: mov r9, r8
    r9 = v4996;

    // 0x1806aecdf: mov rax, qword ptr [rbp - 0xa8]
    rax = v2960;

    // 0x1806aece6: add rax, rsi
    rax = v5074;

    // 0x1806aeced: add rsi, r13
    rsi = v4874;

    // 0x1806aecf0: mov rax, r9
    rax = v5056;

    // 0x1806aed0d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3038;

    // 0x1806aed11: mov r8, r14
    r8 = v5125;

    // 0x1806aed14: xor r8, rdx
    r8 = t20;

    // 0x1806aed17: imul r8, rdx
    r8 = t21;

    // 0x1806aed1b: mov rcx, r8
    rcx = v5136;

    // 0x1806aed1e: shr rcx, 0x3c
    rcx = t22;

    // 0x1806aed22: mov rax, r8
    rax = v5136;

    // 0x1806aed25: shr rax, 0x20
    rax = t23;

    // 0x1806aed29: shr rax, cl
    rax = t24;

    // 0x1806aed2c: xor rax, r8
    rax = t25;

    // 0x1806aed39: mov r9, r14
    r9 = v5125;

    // 0x1806aed3c: xor r9, r8
    r9 = t26;

    // 0x1806aed3f: imul r9, r8
    r9 = t27;

    // 0x1806aed43: mov rcx, r9
    rcx = v5183;

    // 0x1806aed46: shr rcx, 0x3c
    rcx = t28;

    // 0x1806aed4a: mov r15, r9
    r15 = v5183;

    // 0x1806aed4d: shr r15, 0x20
    r15 = t29;

    // 0x1806aed51: shr r15, cl
    r15 = t30;

    // 0x1806aed54: imul rax, rdx
    rax = t31;

    // 0x1806aed58: xor r15, r9
    r15 = t32;

    // 0x1806aed5b: imul r15, r8
    r15 = t33;

    // 0x1806aed5f: xor rax, r15
    rax = t34;

    // 0x1806aed6c: mov r8, r14
    r8 = v5125;

    // 0x1806aed6f: xor r8, rdx
    r8 = t35;

    // 0x1806aed72: imul r8, rdx
    r8 = t36;

    // 0x1806aed76: mov rcx, r8
    rcx = v5245;

    // 0x1806aed79: shr rcx, 0x3c
    rcx = t37;

    // 0x1806aed7d: mov r9, r8
    r9 = v5245;

    // 0x1806aed80: shr r9, 0x20
    r9 = t38;

    // 0x1806aed84: shr r9, cl
    r9 = t39;

    // 0x1806aed91: xor rcx, rax
    rcx = t40;

    // 0x1806aed9b: xor r9, r8
    r9 = t41;

    // 0x1806aed9e: imul r9, rdx
    r9 = t42;

    // 0x1806aeda2: xor r9, r15
    r9 = t43;

    // 0x1806aedaf: xor rax, r9
    rax = t44;

    // 0x1806aedb2: mov r8, rax
    r8 = v5314;

    // 0x1806aedbc: mov r9, r10
    r9 = v5115;

    // 0x1806aedca: mov r10, r12
    r10 = v4832;

    // 0x1806aedd8: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3468;

    // 0x1806aedde: add rsi, r9
    rsi = v5095;

    // 0x1806aedf8: imul r11, rax
    r11 = v5387;

    // 0x1806aedfc: mov rax, rcx
    rax = v5276;

    // 0x1806aedff: or rax, r8
    rax = t45;

    // 0x1806aee02: sete bl
    rbx = t46;

    // 0x1806aee0f: mov r8, r14
    r8 = v5125;

    // 0x1806aee12: xor r8, rax
    r8 = t47;

    // 0x1806aee15: imul r8, rax
    r8 = t48;

    // 0x1806aee19: mov rcx, r8
    rcx = v5434;

    // 0x1806aee1c: shr rcx, 0x3c
    rcx = t49;

    // 0x1806aee20: mov r9, r8
    r9 = v5434;

    // 0x1806aee23: shr r9, 0x20
    r9 = t50;

    // 0x1806aee27: shr r9, cl
    r9 = t51;

    // 0x1806aee2a: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4188;

    // 0x1806aee2e: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4214;

    // 0x1806aee39: and bl, dl
    rbx = t52;

    // 0x1806aee3b: xor r9, r8
    r9 = t53;

    // 0x1806aee3e: imul r9, rax
    r9 = t54;

    // 0x1806aee42: xor r9, r15
    r9 = t55;

    // 0x1806aee51: xor rcx, r9
    rcx = t56;

    // 0x1806aee58: sete al
    rax = t57;

    // 0x1806aee5b: mov r8, rax
    r8 = v5530;

    // 0x1806aee68: mov rdx, r14
    rdx = v5125;

    // 0x1806aee6b: xor rdx, rdi
    rdx = t58;

    // 0x1806aee6e: imul rdx, rdi
    rdx = t59;

    // 0x1806aee72: mov rcx, rdx
    rcx = v5545;

    // 0x1806aee75: shr rcx, 0x3c
    rcx = t60;

    // 0x1806aee79: mov rax, rdx
    rax = v5545;

    // 0x1806aee7c: shr rax, 0x20
    rax = t61;

    // 0x1806aee80: shr rax, cl
    rax = t62;

    // 0x1806aee83: movzx ecx, bl
    rcx = t63;

    // 0x1806aee86: and r8d, ecx
    r8 = t64;

    // 0x1806aee89: mov r10, r8
    r10 = v5579;

    // 0x1806aee90: xor rax, rdx
    rax = t65;

    // 0x1806aee93: imul rax, rdi
    rax = t66;

    // 0x1806aee97: xor rax, r15
    rax = t67;

    // 0x1806aee9a: sub rax, rsi
    rax = t68;

    // 0x1806aee9d: sub rax, r11
    rax = t69;

    // 0x1806aeeaa: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3090;

    // 0x1806aeeae: mov rbx, rdi
    rbx = v5635;

    // 0x1806aeeb1: xor rbx, r9
    rbx = v5633;

    // 0x1806aeeb8: mov rcx, rbx
    rcx = v5646;

    // 0x1806aeebf: mov r8, rbx
    r8 = v5646;

    // 0x1806aeed3: add r15, rax
    r15 = t70;

    // 0x1806aeed6: imul r15, r10
    r15 = t71;

    // 0x1806aeeda: lea rax, [r11 + r15]
    rax = t72;

    // 0x1806aeee2: add rax, rsi
    rax = t73;

    // 0x1806aeeef: sub r10, rax
    r10 = t74;

    // 0x1806aef03: mov rbx, rdi
    rbx = v5635;

    // 0x1806aef06: xor rbx, r9
    rbx = v5731;

    // 0x1806aef0d: mov rcx, rbx
    rcx = v5742;

    // 0x1806aef14: mov rdx, rbx
    rdx = v5742;

    // 0x1806aef32: mov rbx, rdi
    rbx = v5635;

    // 0x1806aef35: xor rbx, r9
    rbx = v5789;

    // 0x1806aef3c: mov rcx, rbx
    rcx = v5800;

    // 0x1806aef43: mov r14, rbx
    r14 = v5800;

    // 0x1806aef74: mov rax, qword ptr [rbp - 0x28]
    rax = v3724;

    // 0x1806aef7e: imul r10, r8
    r10 = v5712;

    // 0x1806aef93: mov r12, rdi
    r12 = v5635;

    // 0x1806aef96: xor r12, r9
    r12 = v5891;

    // 0x1806aef9d: mov rcx, r12
    rcx = v5902;

    // 0x1806aefa4: mov rbx, r12
    rbx = v5902;

    // 0x1806aefd9: xor rdi, r9
    rdi = v5975;

    // 0x1806aefe0: mov rcx, rdi
    rcx = v5984;

    // 0x1806aefe7: mov rbx, rdi
    rbx = v5984;

    // 0x1806af008: sub rbx, r15
    rbx = t75;

    // 0x1806af00b: sub rbx, r10
    rbx = t76;

    // 0x1806af018: add rax, rbx
    rax = t77;

    // 0x1806af01f: add r13, qword ptr [rbp - 0xb8]
    r13 = v6082;

    // 0x1806af026: add r13, qword ptr [rbp - 0x10]
    r13 = t78;

    // 0x1806af02a: add r13, r10
    r13 = t79;

    // 0x1806af03b: add r13, rcx
    r13 = t80;

    // 0x1806af03e: add r13, rax
    r13 = v6120;

    // 0x1806af045: mov r11, qword ptr [rbp - 0x58]
    r11 = v2973;

    // 0x1806af049: mov rcx, r11
    rcx = v6147;

    // 0x1806af04c: mov rbx, qword ptr [rbp - 0x110]
    rbx = v3246;

    // 0x1806af053: sub rcx, rbx
    rcx = t81;

    // 0x1806af056: mov r13, qword ptr [rbp - 0xc0]
    r13 = v5395;

    // 0x1806af05d: mov r9, r13
    r9 = v6161;

    // 0x1806af064: mov r14, qword ptr [rbp - 0x18]
    r14 = v5579;

    // 0x1806af068: or r9, r14
    r9 = t82;

    // 0x1806af06b: mov rax, r9
    rax = v6174;

    // 0x1806af06e: mov r15, qword ptr [rbp - 0xa0]
    r15 = v5027;

    // 0x1806af075: or rax, r15
    rax = v6181;

    // 0x1806af078: imul rax, rcx
    rax = t83;

    // 0x1806af07c: or r12, r8
    r12 = v5876;

    // 0x1806af084: lea esi, [r11 + rdi]
    rsi = t84;

    // 0x1806af088: and esi, 0x1fffff
    rsi = t85;

    // 0x1806af08e: mov rdx, r11
    rdx = v6147;

    // 0x1806af091: shr rdx, 0x15
    rdx = t86;

    // 0x1806af099: setb cl
    rcx = t87;

    // 0x1806af09c: add edx, ecx
    rdx = t88;

    // 0x1806af09e: mov rdi, rdx
    rdi = v6243;

    // 0x1806af0a1: shl rdi, 0x15
    rdi = t89;

    // 0x1806af0a5: or rsi, rdi
    rsi = t90;

    // 0x1806af0a8: mov rdi, r11
    rdi = v6147;

    // 0x1806af0ab: shr rdi, 0x2a
    rdi = t91;

    // 0x1806af0b8: sete r10b
    r10 = t92;

    // 0x1806af0bc: and r10d, ecx
    r10 = t93;

    // 0x1806af0bf: add r10d, edi
    r10 = t94;

    // 0x1806af0cc: and r8, rsi
    r8 = t95;

    // 0x1806af0cf: or edx, r10d
    rdx = t96;

    // 0x1806af0d2: shl r10, 0x2a
    r10 = t97;

    // 0x1806af0d6: or r8, r10
    r8 = t98;

    // 0x1806af0d9: shr r11, 0x3f
    r11 = t99;

    // 0x1806af0e3: sete dl
    rdx = t100;

    // 0x1806af0e6: and cl, dl
    rcx = t101;

    // 0x1806af0e8: xor cl, r11b
    rcx = t102;

    // 0x1806af0eb: movzx ecx, cl
    rcx = t103;

    // 0x1806af0ee: shl rcx, 0x3f
    rcx = t104;

    // 0x1806af0f2: btr r8, 0x3f
    r8 = t105;

    // 0x1806af0f7: or r8, rcx
    r8 = t106;

    // 0x1806af0fa: mov rdx, r8
    rdx = v6384;

    // 0x1806af0fd: sub rdx, rbx
    rdx = t107;

    // 0x1806af100: sub rdx, rax
    rdx = t108;

    // 0x1806af103: imul rdx, r12
    rdx = v6401;

    // 0x1806af107: add rdx, rax
    rdx = t109;

    // 0x1806af10a: add rdx, rbx
    rdx = t110;

    // 0x1806af111: or r14, r13
    r14 = t111;

    // 0x1806af114: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4963;

    // 0x1806af122: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2986;

    // 0x1806af126: mov r11, qword ptr [rbp - 0xf8]
    r11 = v3537;

    // 0x1806af12d: sub rsi, r11
    rsi = t112;

    // 0x1806af130: mov dl, byte ptr [rbp - 2]
    rdx = t113;

    // 0x1806af133: mov eax, edx
    rax = t114;

    // 0x1806af139: or al, r13b
    rax = t115;

    // 0x1806af14d: or rax, r14
    rax = v6440;

    // 0x1806af150: mov rcx, rsi
    rcx = v6460;

    // 0x1806af153: imul rcx, rax
    rcx = t116;

    // 0x1806af157: sub r8, r11
    r8 = t117;

    // 0x1806af15a: sub r8, rcx
    r8 = t118;

    // 0x1806af15d: add rcx, r11
    rcx = t119;

    // 0x1806af160: imul r8, r12
    r8 = v6528;

    // 0x1806af164: add r8, rcx
    r8 = t120;

    // 0x1806af167: imul rax, qword ptr [rbp - 0x118]
    rax = t121;

    // 0x1806af16f: mov ecx, dword ptr [rbp - 0x48]
    rcx = t122;

    // 0x1806af172: add rcx, qword ptr [rbp - 0x128]
    rcx = t123;

    // 0x1806af179: sub rcx, rax
    rcx = t124;

    // 0x1806af17c: add rax, qword ptr [rbp - 0x138]
    rax = t125;

    // 0x1806af18d: add rdx, rax
    rdx = t126;

    // 0x1806af190: imul rcx, r12
    rcx = v6571;

    // 0x1806af194: add rdx, rcx
    rdx = t127;

    // 0x1806af1a5: mov rax, qword ptr [rbp - 0x68]
    rax = v3012;

    // 0x1806af1a9: imul rcx, rax
    rcx = t128;

    // 0x1806af1b7: mov rdi, rax
    rdi = v6622;

    // 0x1806af1ba: imul rdi, rsi
    rdi = t129;

    // 0x1806af1c1: imul rsi, rax
    rsi = t130;

    // 0x1806af1cf: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4027;

    // 0x1806af1da: add rdx, rdi
    rdx = v6632;

    // 0x1806af1dd: mov r10, qword ptr [rbp - 0x20]
    r10 = v4838;

    // 0x1806af1e1: imul rdx, r10
    rdx = v6655;

    // 0x1806af1e5: sub rdi, rdx
    rdi = t131;

    // 0x1806af1e8: add rax, rdi
    rax = v6669;

    // 0x1806af1ef: add rdx, rax
    rdx = v6665;

    // 0x1806af1f2: add rcx, rdx
    rcx = t132;

    // 0x1806af1f5: sub rsi, rdx
    rsi = t133;

    // 0x1806af1f8: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3025;

    // 0x1806af1ff: add rdi, rdx
    rdi = t134;

    // 0x1806af202: sub rdi, rax
    rdi = v6715;

    // 0x1806af209: imul rsi, r14
    rsi = t135;

    // 0x1806af20d: add rcx, rsi
    rcx = t136;

    // 0x1806af210: sub rdi, rsi
    rdi = t137;

    // 0x1806af213: imul rdi, r12
    rdi = v6754;

    // 0x1806af217: add rdi, rcx
    rdi = t138;

    // 0x1806af21a: mov rax, qword ptr [rbp - 0x50]
    rax = v5512;

    // 0x1806af21e: or rax, qword ptr [rbp - 0xd0]
    rax = t139;

    // 0x1806af225: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3103;

    // 0x1806af229: sub rdx, rcx
    rdx = t140;

    // 0x1806af235: or rax, qword ptr [rbp - 0xd8]
    rax = t141;

    // 0x1806af23c: setne al
    rax = t142;

    // 0x1806af23f: or al, bl
    rax = t142;

    // 0x1806af241: and al, sil
    rax = t143;

    // 0x1806af244: movzx eax, al
    rax = t144;

    // 0x1806af24b: or rax, r12
    rax = t145;

    // 0x1806af24e: imul rax, rdx
    rax = t146;

    // 0x1806af252: add rax, rcx
    rax = t147;

    // 0x1806af259: mov rax, r12
    rax = v6196;

    // 0x1806af25c: or rax, r14
    rax = t148;

    // 0x1806af25f: mov r12, r15
    r12 = v6183;

    // 0x1806af262: or r15, rax
    r15 = v6874;

    // 0x1806af265: mov r13, rax
    r13 = v6874;

    // 0x1806af26c: imul r15, qword ptr [rbp - 0x120]
    r15 = t149;

    // 0x1806af274: add r15, r11
    r15 = t150;

    // 0x1806af277: mov rcx, r10
    rcx = v6663;

    // 0x1806af27a: mov rsi, r10
    rsi = v6663;

    // 0x1806af27d: mov r10, qword ptr [rbp - 0x80]
    r10 = v2805;

    // 0x1806af281: imul rcx, r10
    rcx = v6919;

    // 0x1806af285: mov rax, rcx
    rax = v6921;

    // 0x1806af2c3: mov rcx, r10
    rcx = v6965;

    // 0x1806af2ca: add rax, rdx
    rax = v6933;

    // 0x1806af2cd: sub rcx, rdx
    rcx = v6973;

    // 0x1806af2d4: add rcx, rax
    rcx = v6979;

    // 0x1806af2e5: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3565;

    // 0x1806af303: mov r10, qword ptr [rbp - 0x170]
    r10 = v3051;

    // 0x1806af30a: imul rdx, r10
    rdx = t151;

    // 0x1806af318: mov rcx, r10
    rcx = v7041;

    // 0x1806af31b: imul rcx, r11
    rcx = t152;

    // 0x1806af322: imul r11, r10
    r11 = t153;

    // 0x1806af326: mov r14, qword ptr [rbp - 0x180]
    r14 = v3077;

    // 0x1806af32d: xor rax, r14
    rax = t154;

    // 0x1806af33a: imul r13, rax
    r13 = t155;

    // 0x1806af33e: add rax, rcx
    rax = t156;

    // 0x1806af341: imul rax, rsi
    rax = v7081;

    // 0x1806af345: add rdx, rax
    rdx = t157;

    // 0x1806af348: sub rcx, rax
    rcx = t158;

    // 0x1806af34b: add r13, rcx
    r13 = t159;

    // 0x1806af352: add rax, r13
    rax = v7089;

    // 0x1806af355: sub r11, rax
    r11 = t160;

    // 0x1806af372: xor rbx, r14
    rbx = t161;

    // 0x1806af375: add rbx, rcx
    rbx = t162;

    // 0x1806af378: imul r11, qword ptr [rbp - 0x18]
    r11 = t163;

    // 0x1806af37d: sub rbx, r11
    rbx = t164;

    // 0x1806af380: sub rbx, r13
    rbx = v7175;

    // 0x1806af383: add r13, rdx
    r13 = v7093;

    // 0x1806af386: add r13, r11
    r13 = t165;

    // 0x1806af389: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6196;

    // 0x1806af38d: imul rbx, rcx
    rbx = v7183;

    // 0x1806af391: add r13, rbx
    r13 = t166;

    // 0x1806af394: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3064;

    // 0x1806af398: mov rax, qword ptr [rbp - 0x188]
    rax = v3182;

    // 0x1806af39f: sub rdx, rax
    rdx = t167;

    // 0x1806af3a2: or r9, rcx
    r9 = t168;

    // 0x1806af3a5: or r9, r12
    r9 = v7233;

    // 0x1806af3a8: imul rdx, r9
    rdx = t169;

    // 0x1806af3ac: add rdx, rax
    rdx = t170;

    // 0x1806af3b3: mov rax, qword ptr [rbp - 0x178]
    rax = v3310;

    // 0x1806af3ba: sub r14, rax
    r14 = t171;

    // 0x1806af3bd: imul r14, r9
    r14 = t172;

    // 0x1806af3c1: add r14, rax
    r14 = t173;

    // 0x1806af3c4: mov rax, qword ptr [rbp - 0x150]
    rax = v3985;

    // 0x1806af3cf: mov r10, qword ptr [rbp - 0x158]
    r10 = v3911;

    // 0x1806af3d6: or r10, rax
    r10 = v7294;

    // 0x1806af3e3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3090;

    // 0x1806af3f9: mov r9, qword ptr [rbp - 0x78]
    r9 = v3656;

    // 0x1806af40f: mov rdx, qword ptr [rbp - 0x130]
    rdx = v2673;

    // 0x1806af416: mov r12, qword ptr [rbp - 0x28]
    r12 = v6128;

    // 0x1806af41d: mov r12, qword ptr [rbp - 0x58]
    r12 = v6421;

    // 0x1806af429: mov r8, qword ptr [rbp - 0x60]
    r8 = v6601;

    // 0x1806af438: mov rsi, qword ptr [rbp - 0x68]
    rsi = v6853;

    // 0x1806af44a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v6999;

    // 0x1806af45c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7251;

    // 0x1806af471: mov r12, rdx
    r12 = v7350;

    // 0x1806af4c5: or r10, rdx
    r10 = v7591;

    // 0x1806af4da: add rdx, rcx
    rdx = v7320;

    // 0x1806af4e5: mov r9, qword ptr [rbp - 0x20]
    r9 = v4838;

    // 0x1806af4ed: add rax, rsi
    rax = v7634;

    // 0x1806af4f0: sub rdx, rsi
    rdx = v7613;

    // 0x1806af4f3: sub r11, rsi
    r11 = v7628;

    // 0x1806af4f6: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5027;

    // 0x1806af501: add rax, rdx
    rax = v7664;

    // 0x1806af504: sub r11, rdx
    r11 = v7654;

    // 0x1806af50c: add r11, rax
    r11 = v7668;

    // 0x1806af521: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3656;

    // 0x1806af52c: add rax, rcx
    rax = v7709;

    // 0x1806af545: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2960;

    // 0x1806af574: add rdx, rcx
    rdx = v7781;

    // 0x1806af589: mov rdi, qword ptr [rbp - 0x190]
    rdi = v2999;

    // 0x1806af5a9: mov rsi, r9
    rsi = v7632;

    // 0x1806af5ac: imul rax, r9
    rax = v7843;

    // 0x1806af5ba: imul rsi, rcx
    rsi = v7851;

    // 0x1806af5d6: sub rsi, rcx
    rsi = v7853;

    // 0x1806af5e6: imul rdx, qword ptr [rbp - 0x18]
    rdx = t174;

    // 0x1806af5eb: sub rsi, rdx
    rsi = t175;

    // 0x1806af5ee: mov r8, rsi
    r8 = v7901;

    // 0x1806af5fb: add rsi, r8
    rsi = t176;

    // 0x1806af5fe: imul rsi, qword ptr [rbp - 0x10]
    rsi = v7913;

    // 0x1806af606: add rax, rcx
    rax = v7925;

    // 0x1806af609: add rax, rdx
    rax = t177;

    // 0x1806af60c: add rax, rsi
    rax = t178;

    // 0x1806af619: add rcx, rax
    rcx = t179;

    // 0x1806af61c: add rcx, qword ptr [rbp - 0x28]
    rcx = t180;

    // 0x1806af627: pop rbp
    rbp = v2057;

    // 0x1803dc399: mov rsp, r12
    rsp = v7487;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7365;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6548;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7389;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6766;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7413;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6907;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7213;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7461;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7284;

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
    rax = v7688;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1801b8822: mov rsi, r9
    rsi = v8029;

    // 0x1801b8825: mov rbx, r8
    rbx = v8007;

    // 0x1801b8828: mov r14, rdx
    r14 = v8017;

    // 0x1801b882b: mov ebp, ecx
    rbp = t181;

    // 0x1801b8837: mov rdx, r9
    rdx = v8029;

    // 0x1801b883a: imul rdx, rax
    rdx = t182;

    // 0x1801b883e: mov r12, rdx
    r12 = v8184;

    // 0x1801b8841: shr r12, 0x20
    r12 = t183;

    // 0x1801b8845: mov rcx, rdx
    rcx = v8184;

    // 0x1801b8848: shr rcx, 0x3c
    rcx = t184;

    // 0x1801b884c: shr r12, cl
    r12 = t185;

    // 0x1801b884f: xor r12, rdx
    r12 = t186;

    // 0x1801b8852: imul r12, rax
    r12 = t187;

    // 0x1801b8856: xor r12, r9
    r12 = t188;

    // 0x1801b8859: lea rdi, [r8 + 0x118]
    rdi = t189;

    // 0x1801b886a: imul rax, r12
    rax = t190;

    // 0x1801b8878: xor rcx, r9
    rcx = t191;

    // 0x1801b887b: xor rcx, rax
    rcx = t192;

    // 0x1801b8888: imul rax, r12
    rax = t193;

    // 0x1801b8893: sub r8, rax
    r8 = t194;

    // 0x1801b8896: mov rdx, rdi
    rdx = v8231;

    // 0x1801b8899: call r8
    rsp = 0x7fff001fef48;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t195;
    *(uint8_t*)0x7fff001fee4e = t196;
    *(uint8_t*)0x7fff001fee4d = t197;
    *(uint8_t*)0x7fff001fee4c = t198;
    *(uint8_t*)0x7fff001fee4b = t199;
    *(uint8_t*)0x7fff001fee4a = t200;
    *(uint8_t*)0x7fff001fee49 = t201;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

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
    *(uint8_t*)0x7fff001fee7f = t202;
    *(uint8_t*)0x7fff001fee7e = t203;
    *(uint8_t*)0x7fff001fee7d = t204;
    *(uint8_t*)0x7fff001fee7c = t205;
    *(uint8_t*)0x7fff001fee7b = t206;
    *(uint8_t*)0x7fff001fee7a = t207;
    *(uint8_t*)0x7fff001fee79 = t208;
    *(uint64_t*)0x7fff001fee78 = v2050;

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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t209;
    *(uint8_t*)0x7fff001fee26 = t210;
    *(uint8_t*)0x7fff001fee25 = t211;
    *(uint8_t*)0x7fff001fee24 = t212;
    *(uint8_t*)0x7fff001fee23 = t213;
    *(uint8_t*)0x7fff001fee22 = t214;
    *(uint8_t*)0x7fff001fee21 = t215;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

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
    *(uint8_t*)0x7fff001feebf = t216;
    *(uint8_t*)0x7fff001feebe = t217;
    *(uint8_t*)0x7fff001feebd = t218;
    *(uint8_t*)0x7fff001feebc = t219;
    *(uint8_t*)0x7fff001feebb = t220;
    *(uint8_t*)0x7fff001feeba = t221;
    *(uint8_t*)0x7fff001feeb9 = t222;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t223;
    *(uint8_t*)0x7fff001feec6 = t224;
    *(uint8_t*)0x7fff001feec5 = t225;
    *(uint8_t*)0x7fff001feec4 = t226;
    *(uint8_t*)0x7fff001feec3 = t227;
    *(uint8_t*)0x7fff001feec2 = t228;
    *(uint8_t*)0x7fff001feec1 = t229;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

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
    *(uint8_t*)0x7fff001feee7 = t230;
    *(uint8_t*)0x7fff001feee6 = t231;
    *(uint8_t*)0x7fff001feee5 = t232;
    *(uint8_t*)0x7fff001feee4 = t233;
    *(uint8_t*)0x7fff001feee3 = t234;
    *(uint8_t*)0x7fff001feee2 = t235;
    *(uint8_t*)0x7fff001feee1 = t236;
    *(uint64_t*)0x7fff001feee0 = v2055;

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
    *(uint8_t*)0x7fff001feeff = t237;
    *(uint8_t*)0x7fff001feefe = t238;
    *(uint8_t*)0x7fff001feefd = t239;
    *(uint8_t*)0x7fff001feefc = t240;
    *(uint8_t*)0x7fff001feefb = t241;
    *(uint8_t*)0x7fff001feefa = t242;
    *(uint8_t*)0x7fff001feef9 = t243;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t244;
    *(uint8_t*)0x7fff001fef0e = t245;
    *(uint8_t*)0x7fff001fef0d = t246;
    *(uint8_t*)0x7fff001fef0c = t247;
    *(uint8_t*)0x7fff001fef0b = t248;
    *(uint8_t*)0x7fff001fef0a = t249;
    *(uint8_t*)0x7fff001fef09 = t250;
    *(uint64_t*)0x7fff001fef08 = v2051;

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
    *(uint8_t*)0x7fff001fef37 = t251;
    *(uint8_t*)0x7fff001fef36 = t252;
    *(uint8_t*)0x7fff001fef35 = t253;
    *(uint8_t*)0x7fff001fef34 = t254;
    *(uint8_t*)0x7fff001fef33 = t255;
    *(uint8_t*)0x7fff001fef32 = t256;
    *(uint8_t*)0x7fff001fef31 = t257;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
    *(uint64_t*)0x7fff001fef60 = v2058;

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
    *(uint8_t*)0x7fff001fef7f = t265;
    *(uint8_t*)0x7fff001fef7e = t266;
    *(uint8_t*)0x7fff001fef7d = t267;
    *(uint8_t*)0x7fff001fef7c = t268;
    *(uint8_t*)0x7fff001fef7b = t269;
    *(uint8_t*)0x7fff001fef7a = t270;
    *(uint8_t*)0x7fff001fef79 = t271;
    *(uint64_t*)0x7fff001fef78 = v2053;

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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t272;
    *(uint8_t*)0x7fff001fefbe = t273;
    *(uint8_t*)0x7fff001fefbd = t274;
    *(uint8_t*)0x7fff001fefbc = t275;
    *(uint8_t*)0x7fff001fefbb = t276;
    *(uint8_t*)0x7fff001fefba = t277;
    *(uint8_t*)0x7fff001fefb9 = t278;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180391533: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18021b45a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18021b468: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x18021b47d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1806ae54c: push rbp
    *(uint8_t*)0x7fff001fee37 = t272;
    *(uint8_t*)0x7fff001fee36 = t273;
    *(uint8_t*)0x7fff001fee35 = t274;
    *(uint8_t*)0x7fff001fee34 = t275;
    *(uint8_t*)0x7fff001fee33 = t276;
    *(uint8_t*)0x7fff001fee32 = t277;
    *(uint8_t*)0x7fff001fee31 = t278;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1806ae57b: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2805;

    // 0x1806ae596: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x57fbf2668d1d5199;

    // 0x1806ae59d: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1806ae5ad: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x57fbf2668d1d519a;

    // 0x1806ae610: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0xca;
    *(uint8_t*)0x7fff001fed8e = 0x8c;
    *(uint8_t*)0x7fff001fed8d = 0x3a;
    *(uint8_t*)0x7fff001fed8c = 0x70;
    *(uint8_t*)0x7fff001fed8b = 0x57;
    *(uint8_t*)0x7fff001fed8a = 0xf0;
    *(uint8_t*)0x7fff001fed89 = 0x17;
    *(uint64_t*)0x7fff001fed88 = v2960;

    // 0x1806ae61c: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t279;
    *(uint8_t*)0x7fff001fedde = t280;
    *(uint8_t*)0x7fff001feddd = t281;
    *(uint8_t*)0x7fff001feddc = t282;
    *(uint8_t*)0x7fff001feddb = t283;
    *(uint8_t*)0x7fff001fedda = t284;
    *(uint8_t*)0x7fff001fedd9 = t285;
    *(uint64_t*)0x7fff001fedd8 = v2973;

    // 0x1806ae625: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t286;
    *(uint8_t*)0x7fff001fedd6 = t287;
    *(uint8_t*)0x7fff001fedd5 = t288;
    *(uint8_t*)0x7fff001fedd4 = t289;
    *(uint8_t*)0x7fff001fedd3 = t290;
    *(uint8_t*)0x7fff001fedd2 = t291;
    *(uint8_t*)0x7fff001fedd1 = t292;
    *(uint64_t*)0x7fff001fedd0 = v2986;

    // 0x1806ae62e: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2999;

    // 0x1806ae63d: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t293;
    *(uint8_t*)0x7fff001fedce = t294;
    *(uint8_t*)0x7fff001fedcd = t295;
    *(uint8_t*)0x7fff001fedcc = t296;
    *(uint8_t*)0x7fff001fedcb = t297;
    *(uint8_t*)0x7fff001fedca = t298;
    *(uint8_t*)0x7fff001fedc9 = t299;
    *(uint64_t*)0x7fff001fedc8 = v3012;

    // 0x1806ae649: mov qword ptr [rbp - 0x148], r8
    *(uint8_t*)0x7fff001fecef = t300;
    *(uint8_t*)0x7fff001fecee = t301;
    *(uint8_t*)0x7fff001feced = t302;
    *(uint8_t*)0x7fff001fecec = t303;
    *(uint8_t*)0x7fff001feceb = t304;
    *(uint8_t*)0x7fff001fecea = t305;
    *(uint8_t*)0x7fff001fece9 = t306;
    *(uint64_t*)0x7fff001fece8 = v3025;

    // 0x1806ae658: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = t307;
    *(uint8_t*)0x7fff001fee26 = t308;
    *(uint8_t*)0x7fff001fee25 = t309;
    *(uint8_t*)0x7fff001fee24 = t310;
    *(uint8_t*)0x7fff001fee23 = t311;
    *(uint8_t*)0x7fff001fee22 = t312;
    *(uint8_t*)0x7fff001fee21 = t313;
    *(uint64_t*)0x7fff001fee20 = v3038;

    // 0x1806ae664: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = t314;
    *(uint8_t*)0x7fff001fecc6 = t315;
    *(uint8_t*)0x7fff001fecc5 = t316;
    *(uint8_t*)0x7fff001fecc4 = t317;
    *(uint8_t*)0x7fff001fecc3 = t318;
    *(uint8_t*)0x7fff001fecc2 = t319;
    *(uint8_t*)0x7fff001fecc1 = t320;
    *(uint64_t*)0x7fff001fecc0 = v3051;

    // 0x1806ae673: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t321;
    *(uint8_t*)0x7fff001fedee = t322;
    *(uint8_t*)0x7fff001feded = t323;
    *(uint8_t*)0x7fff001fedec = t324;
    *(uint8_t*)0x7fff001fedeb = t325;
    *(uint8_t*)0x7fff001fedea = t326;
    *(uint8_t*)0x7fff001fede9 = t327;
    *(uint64_t*)0x7fff001fede8 = v3064;

    // 0x1806ae67f: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t328;
    *(uint8_t*)0x7fff001fecb6 = t329;
    *(uint8_t*)0x7fff001fecb5 = t330;
    *(uint8_t*)0x7fff001fecb4 = t331;
    *(uint8_t*)0x7fff001fecb3 = t332;
    *(uint8_t*)0x7fff001fecb2 = t333;
    *(uint8_t*)0x7fff001fecb1 = t334;
    *(uint64_t*)0x7fff001fecb0 = v3077;

    // 0x1806ae68e: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3090;

    // 0x1806ae69a: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v3103;

    // 0x1806ae6ad: mov qword ptr [rsi + rdx], rdi
    *(uint64_t*)0x7fff001fed80 = v2952;

    // 0x1806ae6e9: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x49;
    *(uint8_t*)0x7fff001fecae = 0x51;
    *(uint8_t*)0x7fff001fecad = 0x43;
    *(uint8_t*)0x7fff001fecac = 0x60;
    *(uint8_t*)0x7fff001fecab = 0x80;
    *(uint8_t*)0x7fff001fecaa = 0xbc;
    *(uint8_t*)0x7fff001feca9 = 0x19;
    *(uint64_t*)0x7fff001feca8 = v3182;

    // 0x1806ae728: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x49;
    *(uint8_t*)0x7fff001fed26 = 0x51;
    *(uint8_t*)0x7fff001fed25 = 0x43;
    *(uint8_t*)0x7fff001fed24 = 0x60;
    *(uint8_t*)0x7fff001fed23 = 0x80;
    *(uint8_t*)0x7fff001fed22 = 0xbc;
    *(uint8_t*)0x7fff001fed21 = 0x19;
    *(uint64_t*)0x7fff001fed20 = v3246;

    // 0x1806ae767: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x49;
    *(uint8_t*)0x7fff001fecbe = 0x51;
    *(uint8_t*)0x7fff001fecbd = 0x43;
    *(uint8_t*)0x7fff001fecbc = 0x60;
    *(uint8_t*)0x7fff001fecbb = 0x80;
    *(uint8_t*)0x7fff001fecba = 0xbc;
    *(uint8_t*)0x7fff001fecb9 = 0x19;
    *(uint64_t*)0x7fff001fecb8 = v3310;

    // 0x1806ae77b: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x21;
    *(uint8_t*)0x7fff001fecfe = 0x23;
    *(uint8_t*)0x7fff001fecfd = 0x9a;
    *(uint8_t*)0x7fff001fecfc = 0x68;
    *(uint8_t*)0x7fff001fecfb = 0xb1;
    *(uint8_t*)0x7fff001fecfa = 0x66;
    *(uint8_t*)0x7fff001fecf9 = 0x11;
    *(uint64_t*)0x7fff001fecf8 = v3325;

    // 0x1806ae78f: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x4c;
    *(uint8_t*)0x7fff001fed0e = 0x43;
    *(uint8_t*)0x7fff001fed0d = 0x1c;
    *(uint8_t*)0x7fff001fed0c = 0x53;
    *(uint8_t*)0x7fff001fed0b = 0x4e;
    *(uint8_t*)0x7fff001fed0a = 0xce;
    *(uint8_t*)0x7fff001fed09 = 0x57;
    *(uint64_t*)0x7fff001fed08 = v3345;

    // 0x1806ae799: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t335;
    *(uint8_t*)0x7fff001fed1e = t336;
    *(uint8_t*)0x7fff001fed1d = t337;
    *(uint8_t*)0x7fff001fed1c = t338;
    *(uint8_t*)0x7fff001fed1b = t339;
    *(uint8_t*)0x7fff001fed1a = t340;
    *(uint8_t*)0x7fff001fed19 = t341;
    *(uint64_t*)0x7fff001fed18 = v3364;

    // 0x1806ae7ca: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2923;

    // 0x1806ae7d8: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x3b5bcca9471e0947;

    // 0x1806ae7db: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1806ae7ec: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x3b5bcca9471e0948;

    // 0x1806ae7ff: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x43;
    *(uint8_t*)0x7fff001fecf6 = 0x32;
    *(uint8_t*)0x7fff001fecf5 = 0x8a;
    *(uint8_t*)0x7fff001fecf4 = 0x25;
    *(uint8_t*)0x7fff001fecf3 = 0x9a;
    *(uint8_t*)0x7fff001fecf2 = 0x16;
    *(uint8_t*)0x7fff001fecf1 = 0x50;
    *(uint64_t*)0x7fff001fecf0 = v2822;

    // 0x1806ae86e: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v3468;

    // 0x1806ae89a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3677;

    // 0x1806ae8ae: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0xc6;
    *(uint8_t*)0x7fff001fedfe = 0xa4;
    *(uint8_t*)0x7fff001fedfd = 0x5b;
    *(uint8_t*)0x7fff001fedfc = 0x3;
    *(uint8_t*)0x7fff001fedfb = 0x6a;
    *(uint8_t*)0x7fff001fedfa = 0x2;
    *(uint8_t*)0x7fff001fedf9 = 0x77;
    *(uint64_t*)0x7fff001fedf8 = v3565;

    // 0x1806ae8b2: cmp r8, rdx
    *(bytes<0>*)<sym> = 0xdf3f94c6f88ae4a;

    // 0x1806ae8c1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t342;
    *(uint8_t*)0x7fff001fed16 = t343;
    *(uint8_t*)0x7fff001fed15 = t344;
    *(uint8_t*)0x7fff001fed14 = t345;
    *(uint8_t*)0x7fff001fed13 = t346;
    *(uint8_t*)0x7fff001fed12 = t347;
    *(uint8_t*)0x7fff001fed11 = t348;
    *(uint64_t*)0x7fff001fed10 = v3728;

    // 0x1806ae8ec: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3724;

    // 0x1806ae8f8: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x49;
    *(uint8_t*)0x7fff001fedbe = 0x51;
    *(uint8_t*)0x7fff001fedbd = 0x43;
    *(uint8_t*)0x7fff001fedbc = 0x60;
    *(uint8_t*)0x7fff001fedbb = 0x80;
    *(uint8_t*)0x7fff001fedba = 0xbc;
    *(uint8_t*)0x7fff001fedb9 = 0x19;
    *(uint64_t*)0x7fff001fedb8 = v3656;

    // 0x1806ae918: mov dword ptr [rbp - 0x8c], eax
    *(uint8_t*)0x7fff001feda7 = 0x2;
    *(uint8_t*)0x7fff001feda6 = 0x28;
    *(uint8_t*)0x7fff001feda5 = 0x6c;
    *(uint8_t*)0x7fff001feda4 = 0x10;
    *(uint32_t*)0x7fff001feda4 = 0x2286c10;

    // 0x1806ae92b: test r8d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x743e6c4;

    // 0x1806ae93c: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3898;

    // 0x1806ae948: cmp edi, r15d
    *(bytes<0>*)<sym> = 0xbc193c;

    // 0x1806ae94b: mov qword ptr [rbp - 0x158], r15
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3911;

    // 0x1806ae955: mov dword ptr [rbp - 0x90], eax
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint8_t*)0x7fff001feda0 = 0x1;
    *(uint32_t*)0x7fff001feda0 = 0x1;

    // 0x1806ae961: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0xd5;
    *(uint8_t*)0x7fff001fedaa = 0xd7;
    *(uint8_t*)0x7fff001feda9 = 0x93;
    *(uint8_t*)0x7fff001feda8 = 0xf0;
    *(uint32_t*)0x7fff001feda8 = 0xd5d793f0;

    // 0x1806ae969: mov dword ptr [rbp - 0x94], edi
    *(uint8_t*)0x7fff001fed9f = 0xd5;
    *(uint8_t*)0x7fff001fed9e = 0xd7;
    *(uint8_t*)0x7fff001fed9d = 0x93;
    *(uint8_t*)0x7fff001fed9c = 0xef;
    *(uint32_t*)0x7fff001fed9c = 0xd5d793ef;

    // 0x1806ae971: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3985;

    // 0x1806ae97c: mov dword ptr [rbp - 0x84], eax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1806ae988: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4027;

    // 0x1806ae9a6: cmp edi, r11d
    *(bytes<0>*)<sym> = 0x4;

    // 0x1806ae9be: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x1;
    *(uint64_t*)0x7fff001fecd0 = v4117;

    // 0x1806ae9c5: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806ae9f4: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4188;

    // 0x1806aea13: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xcb;
    *(uint8_t*)0x7fff001fed6e = 0xbb;
    *(uint8_t*)0x7fff001fed6d = 0x2c;
    *(uint8_t*)0x7fff001fed6c = 0xcc;
    *(uint8_t*)0x7fff001fed6b = 0x70;
    *(uint8_t*)0x7fff001fed6a = 0xad;
    *(uint8_t*)0x7fff001fed69 = 0xe8;
    *(uint64_t*)0x7fff001fed68 = v4214;

    // 0x1806aea90: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v2673;

    // 0x1806aeb07: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x49;
    *(uint8_t*)0x7fff001fed3e = 0x51;
    *(uint8_t*)0x7fff001fed3d = 0x43;
    *(uint8_t*)0x7fff001fed3c = 0x60;
    *(uint8_t*)0x7fff001fed3b = 0x80;
    *(uint8_t*)0x7fff001fed3a = 0xbc;
    *(uint8_t*)0x7fff001fed39 = 0x19;
    *(uint64_t*)0x7fff001fed38 = v3537;

    // 0x1806aeb38: mov dword ptr [r13 + rax], r8d
    *(uint8_t*)0xb = 0x0;
    *(uint8_t*)0xa = 0x0;
    *(uint8_t*)0x9 = 0x0;
    *(uint8_t*)0x8 = 0x0;
    *(uint32_t*)0x8 = 0x0;

    // 0x1806aeb53: cmp r12, rax
    *(bytes<0>*)<sym> = 0xe78b2d58e230ec1f;

    // 0x1806aebf5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0xc4;
    *(uint8_t*)0x7fff001fed4e = 0x1d;
    *(uint8_t*)0x7fff001fed4d = 0xaf;
    *(uint8_t*)0x7fff001fed4c = 0xc4;
    *(uint8_t*)0x7fff001fed4b = 0xee;
    *(uint8_t*)0x7fff001fed4a = 0x9e;
    *(uint8_t*)0x7fff001fed49 = 0xf9;
    *(uint64_t*)0x7fff001fed48 = v4774;

    // 0x1806aec16: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xd1;
    *(uint8_t*)0x7fff001fed46 = 0xd3;
    *(uint8_t*)0x7fff001fed45 = 0xe5;
    *(uint8_t*)0x7fff001fed44 = 0x2e;
    *(uint8_t*)0x7fff001fed43 = 0xc1;
    *(uint8_t*)0x7fff001fed42 = 0xc3;
    *(uint8_t*)0x7fff001fed41 = 0xac;
    *(uint64_t*)0x7fff001fed40 = v4812;

    // 0x1806aec2a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4838;

    // 0x1806aec8f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xd5;
    *(uint8_t*)0x7fff001fed56 = 0x51;
    *(uint8_t*)0x7fff001fed55 = 0x94;
    *(uint8_t*)0x7fff001fed54 = 0x32;
    *(uint8_t*)0x7fff001fed53 = 0x1a;
    *(uint8_t*)0x7fff001fed52 = 0xd8;
    *(uint8_t*)0x7fff001fed51 = 0xdc;
    *(uint64_t*)0x7fff001fed50 = v4963;

    // 0x1806aecc7: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5027;

    // 0x1806aecd8: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xad;
    *(uint8_t*)0x7fff001fed36 = 0x5f;
    *(uint8_t*)0x7fff001fed35 = 0xdc;
    *(uint8_t*)0x7fff001fed34 = 0x41;
    *(uint8_t*)0x7fff001fed33 = 0x45;
    *(uint8_t*)0x7fff001fed32 = 0x93;
    *(uint8_t*)0x7fff001fed31 = 0x65;
    *(uint64_t*)0x7fff001fed30 = v5056;

    // 0x1806aece9: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0xca;
    *(uint8_t*)0x7fff001fee06 = 0x8c;
    *(uint8_t*)0x7fff001fee05 = 0x3a;
    *(uint8_t*)0x7fff001fee04 = 0x70;
    *(uint8_t*)0x7fff001fee03 = 0x57;
    *(uint8_t*)0x7fff001fee02 = 0xf0;
    *(uint8_t*)0x7fff001fee01 = 0x17;
    *(uint64_t*)0x7fff001fee00 = v5076;

    // 0x1806aed94: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t349;
    *(uint8_t*)0x7fff001fed66 = t350;
    *(uint8_t*)0x7fff001fed65 = t351;
    *(uint8_t*)0x7fff001fed64 = t352;
    *(uint8_t*)0x7fff001fed63 = t353;
    *(uint8_t*)0x7fff001fed62 = t354;
    *(uint8_t*)0x7fff001fed61 = t355;
    *(uint64_t*)0x7fff001fed60 = v5276;

    // 0x1806aedb5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t356;
    *(uint8_t*)0x7fff001fed5e = t357;
    *(uint8_t*)0x7fff001fed5d = t358;
    *(uint8_t*)0x7fff001fed5c = t359;
    *(uint8_t*)0x7fff001fed5b = t360;
    *(uint8_t*)0x7fff001fed5a = t361;
    *(uint8_t*)0x7fff001fed59 = t362;
    *(uint64_t*)0x7fff001fed58 = v5314;

    // 0x1806aedc3: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5336;

    // 0x1806aedd2: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xa6;

    // 0x1806aedf1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v5395;

    // 0x1806aee35: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001fed87 = 0xcb;
    *(uint8_t*)0x7fff001fed86 = 0xbb;
    *(uint8_t*)0x7fff001fed85 = 0x2c;
    *(uint8_t*)0x7fff001fed84 = 0xcc;
    *(uint8_t*)0x7fff001fed83 = 0x70;
    *(uint8_t*)0x7fff001fed82 = 0xad;
    *(uint8_t*)0x7fff001fed81 = 0xe8;
    *(uint64_t*)0x7fff001fed80 = v5465;

    // 0x1806aee54: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t363;
    *(uint8_t*)0x7fff001fede6 = t364;
    *(uint8_t*)0x7fff001fede5 = t365;
    *(uint8_t*)0x7fff001fede4 = t366;
    *(uint8_t*)0x7fff001fede3 = t367;
    *(uint8_t*)0x7fff001fede2 = t368;
    *(uint8_t*)0x7fff001fede1 = t369;
    *(uint64_t*)0x7fff001fede0 = v5512;

    // 0x1806aee83: movzx ecx, bl
    *(bytes<0>*)<sym> = t370;
    *(bytes<0>*)<sym> = t371;

    // 0x1806aee86: and r8d, ecx
    *(bytes<0>*)<sym> = t372;

    // 0x1806aee8c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t373;
    *(uint8_t*)0x7fff001fee1e = t374;
    *(uint8_t*)0x7fff001fee1d = t375;
    *(uint8_t*)0x7fff001fee1c = t376;
    *(uint8_t*)0x7fff001fee1b = t377;
    *(uint8_t*)0x7fff001fee1a = t378;
    *(uint8_t*)0x7fff001fee19 = t379;
    *(uint64_t*)0x7fff001fee18 = v5579;

    // 0x1806aeede: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t380;
    *(uint8_t*)0x7fff001fee26 = t381;
    *(uint8_t*)0x7fff001fee25 = t382;
    *(uint8_t*)0x7fff001fee24 = t383;
    *(uint8_t*)0x7fff001fee23 = t384;
    *(uint8_t*)0x7fff001fee22 = t385;
    *(uint8_t*)0x7fff001fee21 = t386;
    *(uint64_t*)0x7fff001fee20 = v5689;

    // 0x1806aefc8: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdeb0b32b56d6428a;

    // 0x1806af041: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t387;
    *(uint8_t*)0x7fff001fee0e = t388;
    *(uint8_t*)0x7fff001fee0d = t389;
    *(uint8_t*)0x7fff001fee0c = t390;
    *(uint8_t*)0x7fff001fee0b = t391;
    *(uint8_t*)0x7fff001fee0a = t392;
    *(uint8_t*)0x7fff001fee09 = t393;
    *(uint64_t*)0x7fff001fee08 = v6128;

    // 0x1806af084: lea esi, [r11 + rdi]
    *(bytes<0>*)<sym> = t394;

    // 0x1806af088: and esi, 0x1fffff
    *(bytes<0>*)<sym> = t395;

    // 0x1806af097: cmp esi, edi
    *(bytes<0>*)<sym> = t396;

    // 0x1806af09c: add edx, ecx
    *(bytes<0>*)<sym> = t397;

    // 0x1806af0b2: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t398;

    // 0x1806af0bc: and r10d, ecx
    *(bytes<0>*)<sym> = t399;

    // 0x1806af0bf: add r10d, edi
    *(bytes<0>*)<sym> = t400;

    // 0x1806af0cf: or edx, r10d
    *(bytes<0>*)<sym> = t401;

    // 0x1806af0dd: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t402;

    // 0x1806af0eb: movzx ecx, cl
    *(bytes<0>*)<sym> = t403;
    *(bytes<0>*)<sym> = t404;

    // 0x1806af10d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t405;
    *(uint8_t*)0x7fff001fedde = t406;
    *(uint8_t*)0x7fff001feddd = t407;
    *(uint8_t*)0x7fff001feddc = t408;
    *(uint8_t*)0x7fff001feddb = t409;
    *(uint8_t*)0x7fff001fedda = t410;
    *(uint8_t*)0x7fff001fedd9 = t411;
    *(uint64_t*)0x7fff001fedd8 = v6421;

    // 0x1806af133: mov eax, edx
    *(bytes<0>*)<sym> = t412;

    // 0x1806af16f: mov ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t413;

    // 0x1806af197: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t414;
    *(uint8_t*)0x7fff001fedd6 = t415;
    *(uint8_t*)0x7fff001fedd5 = t416;
    *(uint8_t*)0x7fff001fedd4 = t417;
    *(uint8_t*)0x7fff001fedd3 = t418;
    *(uint8_t*)0x7fff001fedd2 = t419;
    *(uint8_t*)0x7fff001fedd1 = t420;
    *(uint64_t*)0x7fff001fedd0 = v6601;

    // 0x1806af205: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t421;
    *(uint8_t*)0x7fff001fee1e = t422;
    *(uint8_t*)0x7fff001fee1d = t423;
    *(uint8_t*)0x7fff001fee1c = t424;
    *(uint8_t*)0x7fff001fee1b = t425;
    *(uint8_t*)0x7fff001fee1a = t426;
    *(uint8_t*)0x7fff001fee19 = t427;
    *(uint64_t*)0x7fff001fee18 = v6440;

    // 0x1806af244: movzx eax, al
    *(bytes<0>*)<sym> = t428;
    *(bytes<0>*)<sym> = t429;

    // 0x1806af247: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6196;

    // 0x1806af255: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t430;
    *(uint8_t*)0x7fff001fedce = t431;
    *(uint8_t*)0x7fff001fedcd = t432;
    *(uint8_t*)0x7fff001fedcc = t433;
    *(uint8_t*)0x7fff001fedcb = t434;
    *(uint8_t*)0x7fff001fedca = t435;
    *(uint8_t*)0x7fff001fedc9 = t436;
    *(uint64_t*)0x7fff001fedc8 = v6853;

    // 0x1806af268: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t437;
    *(uint8_t*)0x7fff001fedc6 = t438;
    *(uint8_t*)0x7fff001fedc5 = t439;
    *(uint8_t*)0x7fff001fedc4 = t440;
    *(uint8_t*)0x7fff001fedc3 = t441;
    *(uint8_t*)0x7fff001fedc2 = t442;
    *(uint8_t*)0x7fff001fedc1 = t443;
    *(uint64_t*)0x7fff001fedc0 = v6874;

    // 0x1806af2d7: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v6999;

    // 0x1806af3af: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t444;
    *(uint8_t*)0x7fff001fedee = t445;
    *(uint8_t*)0x7fff001feded = t446;
    *(uint8_t*)0x7fff001fedec = t447;
    *(uint8_t*)0x7fff001fedeb = t448;
    *(uint8_t*)0x7fff001fedea = t449;
    *(uint8_t*)0x7fff001fede9 = t450;
    *(uint64_t*)0x7fff001fede8 = v7251;

    // 0x1806af409: cmp dword ptr [rbp - 0x8c], edx
    *(bytes<0>*)<sym> = 0x2286c10;

    // 0x1806af41a: mov qword ptr [rdx], r12
    *(uint8_t*)0x7fff001fee47 = t451;
    *(uint8_t*)0x7fff001fee46 = t452;
    *(uint8_t*)0x7fff001fee45 = t453;
    *(uint8_t*)0x7fff001fee44 = t454;
    *(uint8_t*)0x7fff001fee43 = t455;
    *(uint8_t*)0x7fff001fee42 = t456;
    *(uint8_t*)0x7fff001fee41 = t457;
    *(uint64_t*)0x7fff001fee40 = v7352;

    // 0x1806af421: mov qword ptr [rdx + 8], r12
    *(uint8_t*)0x7fff001fee4f = t458;
    *(uint8_t*)0x7fff001fee4e = t459;
    *(uint8_t*)0x7fff001fee4d = t460;
    *(uint8_t*)0x7fff001fee4c = t461;
    *(uint8_t*)0x7fff001fee4b = t462;
    *(uint8_t*)0x7fff001fee4a = t463;
    *(uint8_t*)0x7fff001fee49 = t464;
    *(uint64_t*)0x7fff001fee48 = v7365;

    // 0x1806af425: mov qword ptr [rdx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t465;
    *(uint8_t*)0x7fff001fee7e = t466;
    *(uint8_t*)0x7fff001fee7d = t467;
    *(uint8_t*)0x7fff001fee7c = t468;
    *(uint8_t*)0x7fff001fee7b = t469;
    *(uint8_t*)0x7fff001fee7a = t470;
    *(uint8_t*)0x7fff001fee79 = t471;
    *(uint64_t*)0x7fff001fee78 = v6548;

    // 0x1806af42d: mov qword ptr [rdx + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t472;
    *(uint8_t*)0x7fff001feebe = t473;
    *(uint8_t*)0x7fff001feebd = t474;
    *(uint8_t*)0x7fff001feebc = t475;
    *(uint8_t*)0x7fff001feebb = t476;
    *(uint8_t*)0x7fff001feeba = t477;
    *(uint8_t*)0x7fff001feeb9 = t478;
    *(uint64_t*)0x7fff001feeb8 = v7389;

    // 0x1806af431: mov qword ptr [rdx + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t479;
    *(uint8_t*)0x7fff001feec6 = t480;
    *(uint8_t*)0x7fff001feec5 = t481;
    *(uint8_t*)0x7fff001feec4 = t482;
    *(uint8_t*)0x7fff001feec3 = t483;
    *(uint8_t*)0x7fff001feec2 = t484;
    *(uint8_t*)0x7fff001feec1 = t485;
    *(uint64_t*)0x7fff001feec0 = v6766;

    // 0x1806af43c: mov qword ptr [rdx + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t486;
    *(uint8_t*)0x7fff001feee6 = t487;
    *(uint8_t*)0x7fff001feee5 = t488;
    *(uint8_t*)0x7fff001feee4 = t489;
    *(uint8_t*)0x7fff001feee3 = t490;
    *(uint8_t*)0x7fff001feee2 = t491;
    *(uint8_t*)0x7fff001feee1 = t492;
    *(uint64_t*)0x7fff001feee0 = v7413;

    // 0x1806af443: mov qword ptr [rdx + 0xb8], r15
    *(uint8_t*)0x7fff001feeff = t493;
    *(uint8_t*)0x7fff001feefe = t494;
    *(uint8_t*)0x7fff001feefd = t495;
    *(uint8_t*)0x7fff001feefc = t496;
    *(uint8_t*)0x7fff001feefb = t497;
    *(uint8_t*)0x7fff001feefa = t498;
    *(uint8_t*)0x7fff001feef9 = t499;
    *(uint64_t*)0x7fff001feef8 = v6907;

    // 0x1806af44e: mov qword ptr [rdx + 0xc0], rsi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7437;

    // 0x1806af455: mov qword ptr [rdx + 0xc8], r13
    *(uint8_t*)0x7fff001fef0f = t500;
    *(uint8_t*)0x7fff001fef0e = t501;
    *(uint8_t*)0x7fff001fef0d = t502;
    *(uint8_t*)0x7fff001fef0c = t503;
    *(uint8_t*)0x7fff001fef0b = t504;
    *(uint8_t*)0x7fff001fef0a = t505;
    *(uint8_t*)0x7fff001fef09 = t506;
    *(uint64_t*)0x7fff001fef08 = v7213;

    // 0x1806af460: mov qword ptr [rdx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t507;
    *(uint8_t*)0x7fff001fef36 = t508;
    *(uint8_t*)0x7fff001fef35 = t509;
    *(uint8_t*)0x7fff001fef34 = t510;
    *(uint8_t*)0x7fff001fef33 = t511;
    *(uint8_t*)0x7fff001fef32 = t512;
    *(uint8_t*)0x7fff001fef31 = t513;
    *(uint64_t*)0x7fff001fef30 = v7461;

    // 0x1806af46a: mov qword ptr [rdx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t514;
    *(uint8_t*)0x7fff001fef66 = t515;
    *(uint8_t*)0x7fff001fef65 = t516;
    *(uint8_t*)0x7fff001fef64 = t517;
    *(uint8_t*)0x7fff001fef63 = t518;
    *(uint8_t*)0x7fff001fef62 = t519;
    *(uint8_t*)0x7fff001fef61 = t520;
    *(uint64_t*)0x7fff001fef60 = v7284;

    // 0x1806af476: test dword ptr [rbp - 0x88], 0x7ffffff
    *(bytes<0>*)<sym> = 0x5d793f0;

    // 0x1806af48f: test dword ptr [rbp - 0x94], 0x7ffffff
    *(bytes<0>*)<sym> = 0x5d793ef;

    // 0x1806af50f: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7688;

    // 0x1806af52f: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v7723;

    // 0x1806af577: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v7793;

    // 0x1806af597: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7824;

    // 0x1803dc39c: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc3;
    *(uint64_t*)0x7fff001fee38 = 0x1803dc3a1;

    // 0x1803dc3a9: call 0x1801b8814
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc3;
    *(uint64_t*)0x7fff001feff8 = 0x1803dc3ae;

    // 0x1801b8814: push r15
    *(uint8_t*)0x7fff001feff7 = t521;
    *(uint8_t*)0x7fff001feff6 = t522;
    *(uint8_t*)0x7fff001feff5 = t523;
    *(uint8_t*)0x7fff001feff4 = t524;
    *(uint8_t*)0x7fff001feff3 = t525;
    *(uint8_t*)0x7fff001feff2 = t526;
    *(uint8_t*)0x7fff001feff1 = t527;
    *(uint64_t*)0x7fff001feff0 = v8023;

    // 0x1801b8816: push r14
    *(uint8_t*)0x7fff001fefef = t528;
    *(uint8_t*)0x7fff001fefee = t529;
    *(uint8_t*)0x7fff001fefed = t530;
    *(uint8_t*)0x7fff001fefec = t531;
    *(uint8_t*)0x7fff001fefeb = t532;
    *(uint8_t*)0x7fff001fefea = t533;
    *(uint8_t*)0x7fff001fefe9 = t534;
    *(uint64_t*)0x7fff001fefe8 = v8027;

    // 0x1801b8818: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v8037;

    // 0x1801b881a: push rsi
    *(uint8_t*)0x7fff001fefdf = t535;
    *(uint8_t*)0x7fff001fefde = t536;
    *(uint8_t*)0x7fff001fefdd = t537;
    *(uint8_t*)0x7fff001fefdc = t538;
    *(uint8_t*)0x7fff001fefdb = t539;
    *(uint8_t*)0x7fff001fefda = t540;
    *(uint8_t*)0x7fff001fefd9 = t541;
    *(uint64_t*)0x7fff001fefd8 = v8043;

    // 0x1801b881b: push rdi
    *(uint8_t*)0x7fff001fefd7 = t542;
    *(uint8_t*)0x7fff001fefd6 = t543;
    *(uint8_t*)0x7fff001fefd5 = t544;
    *(uint8_t*)0x7fff001fefd4 = t545;
    *(uint8_t*)0x7fff001fefd3 = t546;
    *(uint8_t*)0x7fff001fefd2 = t547;
    *(uint8_t*)0x7fff001fefd1 = t548;
    *(uint64_t*)0x7fff001fefd0 = v8001;

    // 0x1801b881c: push rbp
    *(uint8_t*)0x7fff001fefcf = t549;
    *(uint8_t*)0x7fff001fefce = t550;
    *(uint8_t*)0x7fff001fefcd = t551;
    *(uint8_t*)0x7fff001fefcc = t552;
    *(uint8_t*)0x7fff001fefcb = t553;
    *(uint8_t*)0x7fff001fefca = t554;
    *(uint8_t*)0x7fff001fefc9 = t555;
    *(uint64_t*)0x7fff001fefc8 = v8057;

    // 0x1801b881d: push rbx
    *(uint8_t*)0x7fff001fefc7 = t556;
    *(uint8_t*)0x7fff001fefc6 = t557;
    *(uint8_t*)0x7fff001fefc5 = t558;
    *(uint8_t*)0x7fff001fefc4 = t559;
    *(uint8_t*)0x7fff001fefc3 = t560;
    *(uint8_t*)0x7fff001fefc2 = t561;
    *(uint8_t*)0x7fff001fefc1 = t562;
    *(uint64_t*)0x7fff001fefc0 = v8035;

    // 0x1801b882b: mov ebp, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x1801b8899: call r8
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x80;
    *(uint8_t*)0x7fff001fef4a = 0x1b;
    *(uint8_t*)0x7fff001fef49 = 0x88;
    *(uint64_t*)0x7fff001fef48 = 0x1801b889c;

    // 0x580dc39674037cd3: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t564;
    *(uint8_t*)0x84ffebdb9f032522 = t564;

    // 0x580dc39674037cd5: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t565;
    *(uint8_t*)0x84ffebdb9f032522 = t565;

    // 0x580dc39674037cd7: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t566;
    *(uint8_t*)0x84ffebdb9f032522 = t566;

    // 0x580dc39674037cd9: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t567;
    *(uint8_t*)0x84ffebdb9f032522 = t567;

    // 0x580dc39674037cdb: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t568;
    *(uint8_t*)0x84ffebdb9f032522 = t568;

    // 0x580dc39674037cdd: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t569;
    *(uint8_t*)0x84ffebdb9f032522 = t569;

    // 0x580dc39674037cdf: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t570;
    *(uint8_t*)0x84ffebdb9f032522 = t570;

    // 0x580dc39674037ce1: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t571;
    *(uint8_t*)0x84ffebdb9f032522 = t571;

    // 0x580dc39674037ce3: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t572;
    *(uint8_t*)0x84ffebdb9f032522 = t572;

    // 0x580dc39674037ce5: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t573;
    *(uint8_t*)0x84ffebdb9f032522 = t573;

    // 0x580dc39674037ce7: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t574;
    *(uint8_t*)0x84ffebdb9f032522 = t574;

    // 0x580dc39674037ce9: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t575;
    *(uint8_t*)0x84ffebdb9f032522 = t575;

    // 0x580dc39674037ceb: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t576;
    *(uint8_t*)0x84ffebdb9f032522 = t576;

    // 0x580dc39674037ced: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t577;
    *(uint8_t*)0x84ffebdb9f032522 = t577;

    // 0x580dc39674037cef: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t578;
    *(uint8_t*)0x84ffebdb9f032522 = t578;

    // 0x580dc39674037cf1: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t579;
    *(uint8_t*)0x84ffebdb9f032522 = t579;

    // 0x580dc39674037cf3: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t580;
    *(uint8_t*)0x84ffebdb9f032522 = t580;

    // 0x580dc39674037cf5: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t581;
    *(uint8_t*)0x84ffebdb9f032522 = t581;

    // 0x580dc39674037cf7: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t582;
    *(uint8_t*)0x84ffebdb9f032522 = t582;

    // 0x580dc39674037cf9: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t583;
    *(uint8_t*)0x84ffebdb9f032522 = t583;

    // 0x580dc39674037cfb: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t584;
    *(uint8_t*)0x84ffebdb9f032522 = t584;

    // 0x580dc39674037cfd: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t585;
    *(uint8_t*)0x84ffebdb9f032522 = t585;

    // 0x580dc39674037cff: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t586;
    *(uint8_t*)0x84ffebdb9f032522 = t586;

    // 0x580dc39674037d01: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t587;
    *(uint8_t*)0x84ffebdb9f032522 = t587;

    // 0x580dc39674037d03: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t588;
    *(uint8_t*)0x84ffebdb9f032522 = t588;

    // 0x580dc39674037d05: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t589;
    *(uint8_t*)0x84ffebdb9f032522 = t589;

    // 0x580dc39674037d07: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t590;
    *(uint8_t*)0x84ffebdb9f032522 = t590;

    // 0x580dc39674037d09: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t591;
    *(uint8_t*)0x84ffebdb9f032522 = t591;

    // 0x580dc39674037d0b: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t592;
    *(uint8_t*)0x84ffebdb9f032522 = t592;

    // 0x580dc39674037d0d: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t593;
    *(uint8_t*)0x84ffebdb9f032522 = t593;

    // 0x580dc39674037d0f: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t594;
    *(uint8_t*)0x84ffebdb9f032522 = t594;

    // 0x580dc39674037d11: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t595;
    *(uint8_t*)0x84ffebdb9f032522 = t595;

    // 0x580dc39674037d13: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t596;
    *(uint8_t*)0x84ffebdb9f032522 = t596;

    // 0x580dc39674037d15: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t597;
    *(uint8_t*)0x84ffebdb9f032522 = t597;

    // 0x580dc39674037d17: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t598;
    *(uint8_t*)0x84ffebdb9f032522 = t598;

    // 0x580dc39674037d19: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t599;
    *(uint8_t*)0x84ffebdb9f032522 = t599;

    // 0x580dc39674037d1b: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t600;
    *(uint8_t*)0x84ffebdb9f032522 = t600;

    // 0x580dc39674037d1d: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t601;
    *(uint8_t*)0x84ffebdb9f032522 = t601;

    // 0x580dc39674037d1f: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t602;
    *(uint8_t*)0x84ffebdb9f032522 = t602;

    // 0x580dc39674037d21: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t603;
    *(uint8_t*)0x84ffebdb9f032522 = t603;

    // 0x580dc39674037d23: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t604;
    *(uint8_t*)0x84ffebdb9f032522 = t604;

    // 0x580dc39674037d25: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t605;
    *(uint8_t*)0x84ffebdb9f032522 = t605;

    // 0x580dc39674037d27: add byte ptr [rax], al
    *(uint8_t*)0x84ffebdb9f032522 = t606;
    *(uint8_t*)0x84ffebdb9f032522 = t606;
```
