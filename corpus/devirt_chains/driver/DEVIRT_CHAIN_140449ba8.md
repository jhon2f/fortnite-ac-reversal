# Devirtualized pseudocode — chain driver_140449ba8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449ba8` |
| seed | `0x48b09e1d228e6447` |
| insns_emulated | `3952` |
| expected_insns | `1266` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x6e5991a22caef2a8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1205 |
| raw mem_writes | 6664 |
| stmts after lifting | 2771 |
| constant-only writes before fold | 1646 |
| constant-only writes after fold  | 1646 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 878 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x6e5991a22caede6a
   rcx = 0x4445c1c2ef107e2e
   rdx = 0x1572fe16f328196f
   r12 = 0x600000000400
   r13 = 0x1572fe16f328196f
   rsp = 0x7fff001fefa8
   rip = 0x6e5991a22caef2aa
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2844)
    t2 = (v2869 - v2850)
    t3 = (v2879 + v2871)
    t4 = concat(extract<63:8>(v2403), 0x1)
    t5 = (v2850 + v2844)
    t6 = (v3008 + v3004)
    t7 = (v3289 - v3076)
    t8 = (v2861 - v3551)
    t9 = (v3607 + v3599)
   t10 = (v3551 + v3016)
   t11 = (v3733 - v3735)
   t12 = (v4877 ^ v4875)
   t13 = (v4879 * v4875)
   t14 = (v4890 >> 0x3c)
   t15 = (v4899 >> 0x20)
   t16 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
   t17 = (v4908 ^ v4886)
   t18 = (v4923 * v4875)
   t19 = (v4936 ^ v4934)
   t20 = (v4938 * v4934)
   t21 = (v4949 >> 0x3c)
   t22 = (v4958 >> 0x20)
   t23 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t24 = (v4967 ^ v4945)
   t25 = (v4974 * v4934)
   t26 = (v4930 ^ v4981)
   t27 = (v5032 ^ v5025)
   t28 = concat(0x0, ((v5046 == 0) ? 0x1 : 0x0))
   t29 = (v5063 ^ v5061)
   t30 = (v5065 * v5061)
   t31 = (v5076 >> 0x3c)
   t32 = (v5085 >> 0x20)
   t33 = (v5087 >> (zext<64>(extract<7:0>(v5078)) & 0x3f))
   t34 = (v5094 ^ v5072)
   t35 = (v5101 * v5061)
   t36 = (v5108 ^ v4981)
   t37 = (v5119 ^ v5112)
   t38 = concat(0x0, ((v5133 == 0) ? 0x1 : 0x0))
   t39 = (v5150 ^ v5148)
   t40 = (v5154 * v5148)
   t41 = (v5165 >> 0x3c)
   t42 = (v5174 >> 0x20)
   t43 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t44 = (v5183 ^ v5161)
   t45 = (v5190 * v5148)
   t46 = (v5197 ^ v4981)
   t47 = (v5208 ^ v5201)
   t48 = concat(0x0, ((v5222 == 0) ? 0x1 : 0x0))
   t49 = (v5128 | v5041)
   t50 = (v5237 | v5217)
   t51 = concat(0x0, ((v5249 == 1) ? 0x1 : 0x0))
   t52 = (v5277 ^ v5275)
   t53 = (v5279 * v5275)
   t54 = (v5290 >> 0x3c)
   t55 = (v5299 >> 0x20)
   t56 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
   t57 = (v5308 ^ v5286)
   t58 = (v5315 * v5275)
   t59 = (v5322 ^ v4981)
   t60 = (v5373 + v5365)
   t61 = (v5709 ^ v5705)
   t62 = (v5711 * v5705)
   t63 = (v5722 >> 0x3c)
   t64 = (v5731 >> 0x20)
   t65 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t66 = (v5740 ^ v5718)
   t67 = (v5747 * v5705)
   t68 = (v5760 ^ v5758)
   t69 = (v5762 * v5758)
   t70 = (v5773 >> 0x3c)
   t71 = (v5782 >> 0x20)
   t72 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t73 = (v5791 ^ v5769)
   t74 = (v5798 * v5758)
   t75 = (v5805 ^ v5754)
   t76 = (v5816 ^ v5809)
   t77 = (v5827 ^ v5825)
   t78 = (v5829 * v5825)
   t79 = (v5840 >> 0x3c)
   t80 = (v5849 >> 0x20)
   t81 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
   t82 = (v5858 ^ v5836)
   t83 = (v5865 * v5825)
   t84 = (v5872 ^ v5754)
   t85 = (v5707 ^ v5883)
   t86 = (v5885 * v5883)
   t87 = (v5896 >> 0x3c)
   t88 = (v5905 >> 0x20)
   t89 = (v5907 >> (zext<64>(extract<7:0>(v5898)) & 0x3f))
   t90 = (v5921 ^ v5876)
   t91 = (v5923 | v5818)
   t92 = (v5914 ^ v5892)
   t93 = (v5937 * v5883)
   t94 = (v5944 ^ v5754)
   t95 = (v5955 ^ v5948)
   t96 = (v5957 | v5930)
   t97 = concat(extract<63:8>(v5964), ((v5969 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v5981)
   t99 = (v6822 - v6809)
  t100 = (v7082 + v2844)
  t101 = (v7097 - v7089)
  t102 = (v7099 + v7107)
  t103 = (v7123 - v7089)
  t104 = (v7133 + v7107)
  t105 = (v7160 - v7089)
  t106 = (v7162 + v7151)
  t107 = (v7198 + v7190)
  t108 = (v7216 - v7089)
  t109 = (v7252 + v7244)
  t110 = (v7324 + v7316)
  t111 = (v7374 - v7376)
  t112 = (v7480 + v7376)
  t113 = (v7503 | v5048)
  t114 = (v7512 | v7505)
  t115 = (v7514 | v2906)
  t116 = (v7546 * v7528)
  t117 = (v7552 + v7548)
  t118 = (v7554 * v3089)
  t119 = (v7925 - v7873)
  t120 = (v7987 ^ v3143)
  t121 = (v8008 * v7995)
  t122 = (v7995 - v7943)
  t123 = (v8010 - v7943)
  t124 = (v8266 ^ v8274)
  t125 = (v8283 - v8276)
  t126 = (v8317 * v7528)
  t127 = (v8323 + v8319)
  t128 = (v8274 - v8333)
  t129 = (v8343 + v8333)
  t130 = (v8375 - v8368)
  t131 = (v8385 + v8377)
  t132 = (v8506 - v8276)
  t133 = (v8539 - v8531)
  t134 = (v8553 - v8531)
  t135 = (v8325 * v2844)
  t136 = (v8830 - v8531)
  t137 = (v8837 + v8847)
  t138 = (v8960 + v2844)
  t139 = (v8962 + v8953)
  t140 = (v9055 + v5326)
  t141 = (v9532 * v9530)
  t142 = (v9538 >> 0x20)
  t143 = (v9547 >> 0x3c)
  t144 = (v9540 >> (zext<64>(extract<7:0>(v9549)) & 0x3f))
  t145 = (v9556 ^ v9534)
  t146 = (v9565 * v9530)
  t147 = (v9572 ^ v9448)
  t148 = (v9610 * v9576)
  t149 = (v9616 ^ v9448)
  t150 = (v9618 ^ v9612)
  t151 = (v9576 * v9563)
  t152 = (v9636 - v9632)
  t153 = extract<63:56>(v2048)
  t154 = extract<55:48>(v2048)
  t155 = extract<47:40>(v2048)
  t156 = extract<39:32>(v2048)
  t157 = extract<31:24>(v2048)
  t158 = extract<23:16>(v2048)
  t159 = extract<15:8>(v2048)
  t160 = extract<63:56>(v2050)
  t161 = extract<55:48>(v2050)
  t162 = extract<47:40>(v2050)
  t163 = extract<39:32>(v2050)
  t164 = extract<31:24>(v2050)
  t165 = extract<23:16>(v2050)
  t166 = extract<15:8>(v2050)
  t167 = extract<63:56>(v2054)
  t168 = extract<55:48>(v2054)
  t169 = extract<47:40>(v2054)
  t170 = extract<39:32>(v2054)
  t171 = extract<31:24>(v2054)
  t172 = extract<23:16>(v2054)
  t173 = extract<15:8>(v2054)
  t174 = extract<63:56>(v2058)
  t175 = extract<55:48>(v2058)
  t176 = extract<47:40>(v2058)
  t177 = extract<39:32>(v2058)
  t178 = extract<31:24>(v2058)
  t179 = extract<23:16>(v2058)
  t180 = extract<15:8>(v2058)
  t181 = extract<63:56>(v2056)
  t182 = extract<55:48>(v2056)
  t183 = extract<47:40>(v2056)
  t184 = extract<39:32>(v2056)
  t185 = extract<31:24>(v2056)
  t186 = extract<23:16>(v2056)
  t187 = extract<15:8>(v2056)
  t188 = extract<63:56>(v2051)
  t189 = extract<55:48>(v2051)
  t190 = extract<47:40>(v2051)
  t191 = extract<39:32>(v2051)
  t192 = extract<31:24>(v2051)
  t193 = extract<23:16>(v2051)
  t194 = extract<15:8>(v2051)
  t195 = extract<63:56>(v2053)
  t196 = extract<55:48>(v2053)
  t197 = extract<47:40>(v2053)
  t198 = extract<39:32>(v2053)
  t199 = extract<31:24>(v2053)
  t200 = extract<23:16>(v2053)
  t201 = extract<15:8>(v2053)
  t202 = extract<63:56>(v2055)
  t203 = extract<55:48>(v2055)
  t204 = extract<47:40>(v2055)
  t205 = extract<39:32>(v2055)
  t206 = extract<31:24>(v2055)
  t207 = extract<23:16>(v2055)
  t208 = extract<15:8>(v2055)
  t209 = extract<63:56>(v2057)
  t210 = extract<55:48>(v2057)
  t211 = extract<47:40>(v2057)
  t212 = extract<39:32>(v2057)
  t213 = extract<31:24>(v2057)
  t214 = extract<23:16>(v2057)
  t215 = extract<15:8>(v2057)
  t216 = extract<63:56>(v2403)
  t217 = extract<55:48>(v2403)
  t218 = extract<47:40>(v2403)
  t219 = extract<39:32>(v2403)
  t220 = extract<31:24>(v2403)
  t221 = extract<23:16>(v2403)
  t222 = extract<15:8>(v2403)
  t223 = extract<63:56>(v2059)
  t224 = extract<55:48>(v2059)
  t225 = extract<47:40>(v2059)
  t226 = extract<39:32>(v2059)
  t227 = extract<31:24>(v2059)
  t228 = extract<23:16>(v2059)
  t229 = extract<15:8>(v2059)
  t230 = extract<63:56>(v2049)
  t231 = extract<55:48>(v2049)
  t232 = extract<47:40>(v2049)
  t233 = extract<39:32>(v2049)
  t234 = extract<31:24>(v2049)
  t235 = extract<23:16>(v2049)
  t236 = extract<15:8>(v2049)
  t237 = extract<63:56>(v2844)
  t238 = extract<55:48>(v2844)
  t239 = extract<47:40>(v2844)
  t240 = extract<39:32>(v2844)
  t241 = extract<31:24>(v2844)
  t242 = extract<23:16>(v2844)
  t243 = extract<15:8>(v2844)
  t244 = extract<63:56>(v3037)
  t245 = extract<55:48>(v3037)
  t246 = extract<47:40>(v3037)
  t247 = extract<39:32>(v3037)
  t248 = extract<31:24>(v3037)
  t249 = extract<23:16>(v3037)
  t250 = extract<15:8>(v3037)
  t251 = extract<63:56>(v3050)
  t252 = extract<55:48>(v3050)
  t253 = extract<47:40>(v3050)
  t254 = extract<39:32>(v3050)
  t255 = extract<31:24>(v3050)
  t256 = extract<23:16>(v3050)
  t257 = extract<15:8>(v3050)
  t258 = extract<63:56>(v3063)
  t259 = extract<55:48>(v3063)
  t260 = extract<47:40>(v3063)
  t261 = extract<39:32>(v3063)
  t262 = extract<31:24>(v3063)
  t263 = extract<23:16>(v3063)
  t264 = extract<15:8>(v3063)
  t265 = extract<63:56>(v3076)
  t266 = extract<55:48>(v3076)
  t267 = extract<47:40>(v3076)
  t268 = extract<39:32>(v3076)
  t269 = extract<31:24>(v3076)
  t270 = extract<23:16>(v3076)
  t271 = extract<15:8>(v3076)
  t272 = extract<63:56>(v3104)
  t273 = extract<55:48>(v3104)
  t274 = extract<47:40>(v3104)
  t275 = extract<39:32>(v3104)
  t276 = extract<31:24>(v3104)
  t277 = extract<23:16>(v3104)
  t278 = extract<15:8>(v3104)
  t279 = extract<63:56>(v3130)
  t280 = extract<55:48>(v3130)
  t281 = extract<47:40>(v3130)
  t282 = extract<39:32>(v3130)
  t283 = extract<31:24>(v3130)
  t284 = extract<23:16>(v3130)
  t285 = extract<15:8>(v3130)
  t286 = extract<63:56>(v3143)
  t287 = extract<55:48>(v3143)
  t288 = extract<47:40>(v3143)
  t289 = extract<39:32>(v3143)
  t290 = extract<31:24>(v3143)
  t291 = extract<23:16>(v3143)
  t292 = extract<15:8>(v3143)
  t293 = extract<63:56>(v3156)
  t294 = extract<55:48>(v3156)
  t295 = extract<47:40>(v3156)
  t296 = extract<39:32>(v3156)
  t297 = extract<31:24>(v3156)
  t298 = extract<23:16>(v3156)
  t299 = extract<15:8>(v3156)
  t300 = extract<63:56>(v3169)
  t301 = extract<55:48>(v3169)
  t302 = extract<47:40>(v3169)
  t303 = extract<39:32>(v3169)
  t304 = extract<31:24>(v3169)
  t305 = extract<23:16>(v3169)
  t306 = extract<15:8>(v3169)
  t307 = extract<63:56>(v3182)
  t308 = extract<55:48>(v3182)
  t309 = extract<47:40>(v3182)
  t310 = extract<39:32>(v3182)
  t311 = extract<31:24>(v3182)
  t312 = extract<23:16>(v3182)
  t313 = extract<15:8>(v3182)
  t314 = extract<63:56>(v3299)
  t315 = extract<55:48>(v3299)
  t316 = extract<47:40>(v3299)
  t317 = extract<39:32>(v3299)
  t318 = extract<31:24>(v3299)
  t319 = extract<23:16>(v3299)
  t320 = extract<15:8>(v3299)
  t321 = extract<63:56>(v3639)
  t322 = extract<55:48>(v3639)
  t323 = extract<47:40>(v3639)
  t324 = extract<39:32>(v3639)
  t325 = extract<31:24>(v3639)
  t326 = extract<23:16>(v3639)
  t327 = extract<15:8>(v3639)
  t328 = extract<63:56>(v3749)
  t329 = extract<55:48>(v3749)
  t330 = extract<47:40>(v3749)
  t331 = extract<39:32>(v3749)
  t332 = extract<31:24>(v3749)
  t333 = extract<23:16>(v3749)
  t334 = extract<15:8>(v3749)
  t335 = extract<63:56>(v5326)
  t336 = extract<55:48>(v5326)
  t337 = extract<47:40>(v5326)
  t338 = extract<39:32>(v5326)
  t339 = extract<31:24>(v5326)
  t340 = extract<23:16>(v5326)
  t341 = extract<15:8>(v5326)
  t342 = ((v5969 == 1) ? 0x1 : 0x0)
  t343 = zext<?>(v5980)
  t344 = extract<63:56>(v7340)
  t345 = extract<55:48>(v7340)
  t346 = extract<47:40>(v7340)
  t347 = extract<39:32>(v7340)
  t348 = extract<31:24>(v7340)
  t349 = extract<23:16>(v7340)
  t350 = extract<15:8>(v7340)
  t351 = extract<63:56>(v7484)
  t352 = extract<55:48>(v7484)
  t353 = extract<47:40>(v7484)
  t354 = extract<39:32>(v7484)
  t355 = extract<31:24>(v7484)
  t356 = extract<23:16>(v7484)
  t357 = extract<15:8>(v7484)
  t358 = extract<63:56>(v7528)
  t359 = extract<55:48>(v7528)
  t360 = extract<47:40>(v7528)
  t361 = extract<39:32>(v7528)
  t362 = extract<31:24>(v7528)
  t363 = extract<23:16>(v7528)
  t364 = extract<15:8>(v7528)
  t365 = extract<63:56>(v7562)
  t366 = extract<55:48>(v7562)
  t367 = extract<47:40>(v7562)
  t368 = extract<39:32>(v7562)
  t369 = extract<31:24>(v7562)
  t370 = extract<23:16>(v7562)
  t371 = extract<15:8>(v7562)
  t372 = extract<63:56>(v7674)
  t373 = extract<55:48>(v7674)
  t374 = extract<47:40>(v7674)
  t375 = extract<39:32>(v7674)
  t376 = extract<31:24>(v7674)
  t377 = extract<23:16>(v7674)
  t378 = extract<15:8>(v7674)
  t379 = extract<63:56>(v8347)
  t380 = extract<55:48>(v8347)
  t381 = extract<47:40>(v8347)
  t382 = extract<39:32>(v8347)
  t383 = extract<31:24>(v8347)
  t384 = extract<23:16>(v8347)
  t385 = extract<15:8>(v8347)
  t386 = extract<63:56>(v8487)
  t387 = extract<55:48>(v8487)
  t388 = extract<47:40>(v8487)
  t389 = extract<39:32>(v8487)
  t390 = extract<31:24>(v8487)
  t391 = extract<23:16>(v8487)
  t392 = extract<15:8>(v8487)
  t393 = extract<63:56>(v8508)
  t394 = extract<55:48>(v8508)
  t395 = extract<47:40>(v8508)
  t396 = extract<39:32>(v8508)
  t397 = extract<31:24>(v8508)
  t398 = extract<23:16>(v8508)
  t399 = extract<15:8>(v8508)
  t400 = extract<63:56>(v8707)
  t401 = extract<55:48>(v8707)
  t402 = extract<47:40>(v8707)
  t403 = extract<39:32>(v8707)
  t404 = extract<31:24>(v8707)
  t405 = extract<23:16>(v8707)
  t406 = extract<15:8>(v8707)
  t407 = extract<63:56>(v8720)
  t408 = extract<55:48>(v8720)
  t409 = extract<47:40>(v8720)
  t410 = extract<39:32>(v8720)
  t411 = extract<31:24>(v8720)
  t412 = extract<23:16>(v8720)
  t413 = extract<15:8>(v8720)
  t414 = extract<63:56>(v8733)
  t415 = extract<55:48>(v8733)
  t416 = extract<47:40>(v8733)
  t417 = extract<39:32>(v8733)
  t418 = extract<31:24>(v8733)
  t419 = extract<23:16>(v8733)
  t420 = extract<15:8>(v8733)
  t421 = extract<63:56>(v8772)
  t422 = extract<55:48>(v8772)
  t423 = extract<47:40>(v8772)
  t424 = extract<39:32>(v8772)
  t425 = extract<31:24>(v8772)
  t426 = extract<23:16>(v8772)
  t427 = extract<15:8>(v8772)
  t428 = extract<63:56>(v8575)
  t429 = extract<55:48>(v8575)
  t430 = extract<47:40>(v8575)
  t431 = extract<39:32>(v8575)
  t432 = extract<31:24>(v8575)
  t433 = extract<23:16>(v8575)
  t434 = extract<15:8>(v8575)
  t435 = extract<63:56>(v8796)
  t436 = extract<55:48>(v8796)
  t437 = extract<47:40>(v8796)
  t438 = extract<39:32>(v8796)
  t439 = extract<31:24>(v8796)
  t440 = extract<23:16>(v8796)
  t441 = extract<15:8>(v8796)
  t442 = extract<63:56>(v8932)
  t443 = extract<55:48>(v8932)
  t444 = extract<47:40>(v8932)
  t445 = extract<39:32>(v8932)
  t446 = extract<31:24>(v8932)
  t447 = extract<23:16>(v8932)
  t448 = extract<15:8>(v8932)
  t449 = extract<63:56>(v9135)
  t450 = extract<55:48>(v9135)
  t451 = extract<47:40>(v9135)
  t452 = extract<39:32>(v9135)
  t453 = extract<31:24>(v9135)
  t454 = extract<23:16>(v9135)
  t455 = extract<15:8>(v9135)
  t456 = extract<63:56>(v9404)
  t457 = extract<55:48>(v9404)
  t458 = extract<47:40>(v9404)
  t459 = extract<39:32>(v9404)
  t460 = extract<31:24>(v9404)
  t461 = extract<23:16>(v9404)
  t462 = extract<15:8>(v9404)
  t463 = extract<63:56>(v9412)
  t464 = extract<55:48>(v9412)
  t465 = extract<47:40>(v9412)
  t466 = extract<39:32>(v9412)
  t467 = extract<31:24>(v9412)
  t468 = extract<23:16>(v9412)
  t469 = extract<15:8>(v9412)
  t470 = extract<63:56>(v9442)
  t471 = extract<55:48>(v9442)
  t472 = extract<47:40>(v9442)
  t473 = extract<39:32>(v9442)
  t474 = extract<31:24>(v9442)
  t475 = extract<23:16>(v9442)
  t476 = extract<15:8>(v9442)
  t477 = extract<7:0>(v9638)
  t478 = (0x2 * extract<7:0>(v9638))
  t479 = (0x3 * extract<7:0>(v9638))
  t480 = (0x4 * extract<7:0>(v9638))
  t481 = (0x5 * extract<7:0>(v9638))
  t482 = (0x6 * extract<7:0>(v9638))
  t483 = (0x7 * extract<7:0>(v9638))
  t484 = (0x8 * extract<7:0>(v9638))
  t485 = (0x9 * extract<7:0>(v9638))
  t486 = (0xa * extract<7:0>(v9638))
  t487 = (0xb * extract<7:0>(v9638))
  t488 = (0xc * extract<7:0>(v9638))
  t489 = (0xd * extract<7:0>(v9638))
  t490 = (0xe * extract<7:0>(v9638))
  t491 = (0xf * extract<7:0>(v9638))
  t492 = (0x10 * extract<7:0>(v9638))
  t493 = (0x11 * extract<7:0>(v9638))
  t494 = (0x12 * extract<7:0>(v9638))
  t495 = (0x13 * extract<7:0>(v9638))
  t496 = (0x14 * extract<7:0>(v9638))
  t497 = (0x15 * extract<7:0>(v9638))
  t498 = (0x16 * extract<7:0>(v9638))
  t499 = (0x17 * extract<7:0>(v9638))
  t500 = (0x18 * extract<7:0>(v9638))
  t501 = (0x19 * extract<7:0>(v9638))
  t502 = (0x1a * extract<7:0>(v9638))
  t503 = (0x1b * extract<7:0>(v9638))
  t504 = (0x1c * extract<7:0>(v9638))
  t505 = (0x1d * extract<7:0>(v9638))
  t506 = (0x1e * extract<7:0>(v9638))
  t507 = (0x1f * extract<7:0>(v9638))
  t508 = (0x20 * extract<7:0>(v9638))
  t509 = (0x21 * extract<7:0>(v9638))
  t510 = (0x22 * extract<7:0>(v9638))
  t511 = (0x23 * extract<7:0>(v9638))
  t512 = (0x24 * extract<7:0>(v9638))
  t513 = (0x25 * extract<7:0>(v9638))
  t514 = (0x26 * extract<7:0>(v9638))
  t515 = (0x27 * extract<7:0>(v9638))
  t516 = (0x28 * extract<7:0>(v9638))
  t517 = (0x29 * extract<7:0>(v9638))
  t518 = (0x2a * extract<7:0>(v9638))
  t519 = (0x2b * extract<7:0>(v9638))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ab761a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d534a0: mov rbp, rsp
    rbp = v2809;

    // 0x141d534aa: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141d534b5: mov r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x141d534bd: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x141d534d9: mov r10, r13
    r10 = v2857;

    // 0x141d534dc: sub r10, r11
    r10 = t1;

    // 0x141d534df: mov rdi, r10
    rdi = v2861;

    // 0x141d534e2: sub rdi, rsi
    rdi = t2;

    // 0x141d534ef: add rdx, rdi
    rdx = t3;

    // 0x141d53546: setb bl
    rbx = t4;

    // 0x141d5354c: or bl, al
    rbx = t4;

    // 0x141d53552: imul rdx, r9
    rdx = v2881;

    // 0x141d53556: add rsi, r11
    rsi = t5;

    // 0x141d53559: mov rdi, r11
    rdi = v2844;

    // 0x141d53563: add rsi, rdx
    rsi = t6;

    // 0x141d53566: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141d53572: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141d5357b: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141d53587: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x141d53596: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141d535a5: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141d535ad: mov r8, qword ptr [r12 + 0xe8]
    r8 = v2051;

    // 0x141d535bc: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141d535c8: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x141d535d7: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x141d535e3: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x141d535f2: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141d53601: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x141d53610: mov r8, qword ptr [r12 + 0x198]
    r8 = v2729;

    // 0x141d5361f: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x141d53659: or rsi, r8
    rsi = v3236;

    // 0x141d5365c: mov r8, r13
    r8 = v2857;

    // 0x141d53662: imul r8, r9
    r8 = v3275;

    // 0x141d5366a: mov rcx, r13
    rcx = v2857;

    // 0x141d5366d: sub rcx, rbx
    rcx = t7;

    // 0x141d53670: imul rcx, r9
    rcx = v3291;

    // 0x141d53691: lea r11, [rax + r8]
    r11 = v3331;

    // 0x141d536ab: mov rcx, rax
    rcx = v3372;

    // 0x141d536bf: mov r8, r13
    r8 = v2857;

    // 0x141d536c2: mov rax, rdx
    rax = v3102;

    // 0x141d536c8: mov r11, r8
    r11 = v3405;

    // 0x141d536db: imul r14, r9
    r14 = v3425;

    // 0x141d53706: mov r8, r13
    r8 = v2857;

    // 0x141d5370c: imul r8, r9
    r8 = v3493;

    // 0x141d53710: imul r11, r9
    r11 = v3483;

    // 0x141d53717: mov rsi, rax
    rsi = v3403;

    // 0x141d53752: mov r14, qword ptr [rbp - 0x18]
    r14 = v2966;

    // 0x141d5375a: sub r10, rax
    r10 = t8;

    // 0x141d5375d: sub r10, r11
    r10 = v3591;

    // 0x141d5376a: add r9, r10
    r9 = t9;

    // 0x141d5376d: add rax, rdi
    rax = t10;

    // 0x141d53770: add rax, r11
    rax = v3617;

    // 0x141d53773: mov r10, qword ptr [rbp - 8]
    r10 = v2936;

    // 0x141d5377b: add rax, r9
    rax = v3625;

    // 0x141d537b3: add rcx, rax
    rcx = v3660;

    // 0x141d537d3: mov rax, qword ptr [rbp - 0x30]
    rax = v3143;

    // 0x141d537d7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3076;

    // 0x141d537de: sub rax, rdi
    rax = t11;

    // 0x141d537e5: add rax, rdi
    rax = v3735;

    // 0x141d53805: mov rdx, rax
    rdx = v3789;

    // 0x141d5380f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3089;

    // 0x141d53816: sub r13, r9
    r13 = v3804;

    // 0x141d5382c: add rcx, r9
    rcx = v3840;

    // 0x141d53833: add rcx, r11
    rcx = v3848;

    // 0x141d5387f: sub r9, r11
    r9 = v3939;

    // 0x141d53892: add rcx, r11
    rcx = v3965;

    // 0x141d538a6: add rax, r14
    rax = v3983;

    // 0x141d538ba: mov rax, qword ptr [rbp - 0x40]
    rax = v3117;

    // 0x141d538be: mov r14, rax
    r14 = v4016;

    // 0x141d538c1: xor r14, r9
    r14 = v4014;

    // 0x141d538c8: mov rcx, r14
    rcx = v4027;

    // 0x141d538cf: mov r11, r14
    r11 = v4027;

    // 0x141d538ea: mov r12, rax
    r12 = v4016;

    // 0x141d538ed: xor r12, r15
    r12 = v4056;

    // 0x141d538f4: mov rcx, r12
    rcx = v4078;

    // 0x141d538fb: mov r13, r12
    r13 = v4078;

    // 0x141d5392d: mov r15, rax
    r15 = v4016;

    // 0x141d53930: xor r15, r14
    r15 = v4146;

    // 0x141d53937: mov rcx, r15
    rcx = v4157;

    // 0x141d5393e: mov r12, r15
    r12 = v4157;

    // 0x141d53969: mov r12, rax
    r12 = v4016;

    // 0x141d5396c: xor r12, r14
    r12 = v4213;

    // 0x141d53973: mov rcx, r12
    rcx = v4224;

    // 0x141d5397a: mov r13, r12
    r13 = v4224;

    // 0x141d539af: mov r12, rax
    r12 = v4016;

    // 0x141d539b2: xor r12, r15
    r12 = v4296;

    // 0x141d539b9: mov rcx, r12
    rcx = v4307;

    // 0x141d539c0: mov r13, r12
    r13 = v4307;

    // 0x141d539ca: mov rax, qword ptr [rbp - 0x28]
    rax = v3299;

    // 0x141d539f3: mov r10, rax
    r10 = v4377;

    // 0x141d539fa: mov rax, qword ptr [rbp - 0x50]
    rax = v3372;

    // 0x141d53a0c: mov rsi, rax
    rsi = v4399;

    // 0x141d53a16: mov rcx, rsi
    rcx = v4412;

    // 0x141d53a1d: mov r8, rsi
    r8 = v4412;

    // 0x141d53a34: mov r14, rax
    r14 = v4399;

    // 0x141d53a3e: mov rcx, r14
    rcx = v4459;

    // 0x141d53a45: mov rsi, r14
    rsi = v4459;

    // 0x141d53a67: mov rbx, rax
    rbx = v4399;

    // 0x141d53a6a: mov rdx, rax
    rdx = v4399;

    // 0x141d53a74: mov rcx, rbx
    rcx = v4523;

    // 0x141d53a7b: mov r14, rbx
    r14 = v4523;

    // 0x141d53a92: mov rcx, rax
    rcx = v4554;

    // 0x141d53abe: mov r12, qword ptr [rbp - 0x38]
    r12 = v2846;

    // 0x141d53ac5: mov r10, qword ptr [rbp - 0x18]
    r10 = v2966;

    // 0x141d53add: sub r8, r9
    r8 = v4640;

    // 0x141d53af4: mov r14, rdx
    r14 = v4514;

    // 0x141d53b05: mov rcx, r14
    rcx = v4685;

    // 0x141d53b0c: mov r15, r14
    r15 = v4685;

    // 0x141d53b1d: mov rcx, r10
    rcx = v4620;

    // 0x141d53b57: mov r11, rdx
    r11 = v4514;

    // 0x141d53b61: mov rcx, r11
    rcx = v4796;

    // 0x141d53b68: mov rbx, r11
    rbx = v4796;

    // 0x141d53b7c: add r8, r9
    r8 = v4612;

    // 0x141d53b7f: sub rbx, r8
    rbx = v4836;

    // 0x141d53b93: mov rax, rcx
    rax = v4869;

    // 0x141d53ba0: mov r10, rdi
    r10 = v3735;

    // 0x141d53ba3: xor r10, r9
    r10 = t12;

    // 0x141d53ba6: imul r10, r9
    r10 = t13;

    // 0x141d53baa: mov rcx, r10
    rcx = v4886;

    // 0x141d53bad: shr rcx, 0x3c
    rcx = t14;

    // 0x141d53bb1: mov r11, r10
    r11 = v4886;

    // 0x141d53bb4: shr r11, 0x20
    r11 = t15;

    // 0x141d53bb8: shr r11, cl
    r11 = t16;

    // 0x141d53bbb: add rax, r8
    rax = v4843;

    // 0x141d53bbe: xor r11, r10
    r11 = t17;

    // 0x141d53bc1: imul r11, r9
    r11 = t18;

    // 0x141d53bcf: mov r10, rdi
    r10 = v3735;

    // 0x141d53bd2: xor r10, r8
    r10 = t19;

    // 0x141d53bd5: imul r10, r8
    r10 = t20;

    // 0x141d53bd9: mov rcx, r10
    rcx = v4945;

    // 0x141d53bdc: shr rcx, 0x3c
    rcx = t21;

    // 0x141d53be0: mov r9, r10
    r9 = v4945;

    // 0x141d53be3: shr r9, 0x20
    r9 = t22;

    // 0x141d53be7: shr r9, cl
    r9 = t23;

    // 0x141d53bea: xor r9, r10
    r9 = t24;

    // 0x141d53bed: imul r9, r8
    r9 = t25;

    // 0x141d53bf1: mov rsi, qword ptr [rbp - 8]
    rsi = v2936;

    // 0x141d53c04: sub r8, rax
    r8 = v4996;

    // 0x141d53c07: mov r13, rax
    r13 = v4915;

    // 0x141d53c15: xor r11, r9
    r11 = t26;

    // 0x141d53c24: xor r10, r11
    r10 = t27;

    // 0x141d53c27: setne al
    rax = t28;

    // 0x141d53c3b: mov rbx, rdi
    rbx = v3735;

    // 0x141d53c3e: xor rbx, r11
    rbx = t29;

    // 0x141d53c41: imul rbx, r11
    rbx = t30;

    // 0x141d53c45: mov rcx, rbx
    rcx = v5072;

    // 0x141d53c48: shr rcx, 0x3c
    rcx = t31;

    // 0x141d53c4c: mov r14, rbx
    r14 = v5072;

    // 0x141d53c4f: shr r14, 0x20
    r14 = t32;

    // 0x141d53c53: shr r14, cl
    r14 = t33;

    // 0x141d53c56: xor r14, rbx
    r14 = t34;

    // 0x141d53c59: imul r14, r11
    r14 = t35;

    // 0x141d53c5d: xor r14, r9
    r14 = t36;

    // 0x141d53c6c: xor r11, r14
    r11 = t37;

    // 0x141d53c6f: setne al
    rax = t38;

    // 0x141d53c80: mov r14, rdi
    r14 = v3735;

    // 0x141d53c83: mov rdx, rdi
    rdx = v3735;

    // 0x141d53c86: xor r14, rbx
    r14 = t39;

    // 0x141d53c89: imul r14, rbx
    r14 = t40;

    // 0x141d53c8d: mov rcx, r14
    rcx = v5161;

    // 0x141d53c90: shr rcx, 0x3c
    rcx = t41;

    // 0x141d53c94: mov r15, r14
    r15 = v5161;

    // 0x141d53c97: shr r15, 0x20
    r15 = t42;

    // 0x141d53c9b: shr r15, cl
    r15 = t43;

    // 0x141d53c9e: xor r15, r14
    r15 = t44;

    // 0x141d53ca1: imul r15, rbx
    r15 = t45;

    // 0x141d53ca5: xor r15, r9
    r15 = t46;

    // 0x141d53cb4: xor rcx, r15
    rcx = t47;

    // 0x141d53cb7: setne al
    rax = t48;

    // 0x141d53cc1: or r11, r10
    r11 = t49;

    // 0x141d53cc4: or r11, rcx
    r11 = t50;

    // 0x141d53ccc: sete al
    rax = t51;

    // 0x141d53cd1: mov rsi, rax
    rsi = v5255;

    // 0x141d53ce2: mov r10, rdx
    r10 = v5152;

    // 0x141d53ce5: xor r10, rdi
    r10 = t52;

    // 0x141d53ce8: imul r10, rdi
    r10 = t53;

    // 0x141d53cec: mov rcx, r10
    rcx = v5286;

    // 0x141d53cef: shr rcx, 0x3c
    rcx = t54;

    // 0x141d53cf3: mov rax, r10
    rax = v5286;

    // 0x141d53cf6: shr rax, 0x20
    rax = t55;

    // 0x141d53cfa: shr rax, cl
    rax = t56;

    // 0x141d53cfd: xor rax, r10
    rax = t57;

    // 0x141d53d00: imul rax, rdi
    rax = t58;

    // 0x141d53d04: xor rax, r9
    rax = t59;

    // 0x141d53d0e: mov rcx, rax
    rcx = v5326;

    // 0x141d53d15: sub rcx, r13
    rcx = v5344;

    // 0x141d53d18: sub rcx, r8
    rcx = v5357;

    // 0x141d53d25: add rdi, rcx
    rdi = t60;

    // 0x141d53d32: mov rax, qword ptr [rbp - 0x20]
    rax = v3208;

    // 0x141d53d36: mov r11, rax
    r11 = v5385;

    // 0x141d53d40: mov rcx, r11
    rcx = v5396;

    // 0x141d53d47: mov r9, r11
    r9 = v5396;

    // 0x141d53d5e: mov r14, rax
    r14 = v5385;

    // 0x141d53d68: mov rcx, r14
    rcx = v5443;

    // 0x141d53d6f: mov r11, r14
    r11 = v5443;

    // 0x141d53d91: mov rbx, rax
    rbx = v5385;

    // 0x141d53d9b: mov rcx, rbx
    rcx = v5505;

    // 0x141d53da2: mov r14, rbx
    r14 = v5505;

    // 0x141d53ddd: mov r11, rax
    r11 = v5385;

    // 0x141d53de7: mov rcx, r11
    rcx = v5588;

    // 0x141d53dee: mov r14, r11
    r14 = v5588;

    // 0x141d53e13: mov rax, qword ptr [rbp - 0x10]
    rax = v3789;

    // 0x141d53e21: add r10, r13
    r10 = v5006;

    // 0x141d53e2e: sub r11, r10
    r11 = v5669;

    // 0x141d53e50: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3169;

    // 0x141d53e57: mov r12, rdx
    r12 = v5707;

    // 0x141d53e5a: xor r12, r15
    r12 = t61;

    // 0x141d53e5d: imul r12, r15
    r12 = t62;

    // 0x141d53e61: mov rcx, r12
    rcx = v5718;

    // 0x141d53e64: shr rcx, 0x3c
    rcx = t63;

    // 0x141d53e68: mov r14, r12
    r14 = v5718;

    // 0x141d53e6b: shr r14, 0x20
    r14 = t64;

    // 0x141d53e6f: shr r14, cl
    r14 = t65;

    // 0x141d53e72: xor r14, r12
    r14 = t66;

    // 0x141d53e75: imul r14, r15
    r14 = t67;

    // 0x141d53e83: mov r12, rdx
    r12 = v5707;

    // 0x141d53e86: xor r12, r15
    r12 = t68;

    // 0x141d53e89: imul r12, r15
    r12 = t69;

    // 0x141d53e8d: mov rcx, r12
    rcx = v5769;

    // 0x141d53e90: shr rcx, 0x3c
    rcx = t70;

    // 0x141d53e94: mov r13, r12
    r13 = v5769;

    // 0x141d53e97: shr r13, 0x20
    r13 = t71;

    // 0x141d53e9b: shr r13, cl
    r13 = t72;

    // 0x141d53e9e: xor r13, r12
    r13 = t73;

    // 0x141d53ea1: imul r13, r15
    r13 = t74;

    // 0x141d53ea5: xor r13, r14
    r13 = t75;

    // 0x141d53eb2: xor r15, r13
    r15 = t76;

    // 0x141d53ebf: mov rax, rdx
    rax = v5707;

    // 0x141d53ec2: xor rax, r13
    rax = t77;

    // 0x141d53ec5: imul rax, r13
    rax = t78;

    // 0x141d53ec9: mov rcx, rax
    rcx = v5836;

    // 0x141d53ecc: shr rcx, 0x3c
    rcx = t79;

    // 0x141d53ed0: mov r12, rax
    r12 = v5836;

    // 0x141d53ed3: shr r12, 0x20
    r12 = t80;

    // 0x141d53ed7: shr r12, cl
    r12 = t81;

    // 0x141d53eda: xor r12, rax
    r12 = t82;

    // 0x141d53edd: imul r12, r13
    r12 = t83;

    // 0x141d53ee1: xor r12, r14
    r12 = t84;

    // 0x141d53eee: xor rdx, rsi
    rdx = t85;

    // 0x141d53ef1: imul rdx, rsi
    rdx = t86;

    // 0x141d53ef5: mov rcx, rdx
    rcx = v5892;

    // 0x141d53ef8: shr rcx, 0x3c
    rcx = t87;

    // 0x141d53efc: mov r13, rdx
    r13 = v5892;

    // 0x141d53eff: shr r13, 0x20
    r13 = t88;

    // 0x141d53f03: shr r13, cl
    r13 = t89;

    // 0x141d53f10: xor rcx, r12
    rcx = t90;

    // 0x141d53f13: or rcx, r15
    rcx = t91;

    // 0x141d53f16: xor r13, rdx
    r13 = t92;

    // 0x141d53f19: imul r13, rsi
    r13 = t93;

    // 0x141d53f1d: xor r13, r14
    r13 = t94;

    // 0x141d53f2a: xor rax, r13
    rax = t95;

    // 0x141d53f2d: or rax, rcx
    rax = t96;

    // 0x141d53f30: sete al
    rax = t97;

    // 0x141d53f33: or al, bl
    rax = t97;

    // 0x141d53f35: movzx eax, al
    rax = t98;

    // 0x141d53f3b: mov rsi, rax
    rsi = v5984;

    // 0x141d53f4c: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3208;

    // 0x141d53f57: mov rcx, rdx
    rcx = v6015;

    // 0x141d53f5e: mov rbx, rdx
    rbx = v6015;

    // 0x141d53f79: mov rax, rbx
    rax = v6055;

    // 0x141d53f7c: sub rax, qword ptr [rbp - 0x60]
    rax = v6073;

    // 0x141d53f80: sub rax, r8
    rax = v6075;

    // 0x141d53f83: sub rax, rdi
    rax = v6083;

    // 0x141d53f86: sub rax, r11
    rax = v6091;

    // 0x141d53f96: add r10, qword ptr [rbp - 0x100]
    r10 = v2831;

    // 0x141d53f9d: add r10, r11
    r10 = v6117;

    // 0x141d53fb1: add rax, rcx
    rax = v6135;

    // 0x141d53fbd: mov r12, qword ptr [rbp - 0x40]
    r12 = v3117;

    // 0x141d53fc1: mov rdx, r12
    rdx = v6168;

    // 0x141d53fc7: mov rcx, r12
    rcx = v6168;

    // 0x141d53fd1: mov rax, qword ptr [rbp - 0x38]
    rax = v2846;

    // 0x141d53fe3: mov r14, r9
    r14 = v6216;

    // 0x141d53ff1: add r14, r11
    r14 = v6229;

    // 0x141d53ffb: mov r10, r8
    r10 = v6241;

    // 0x141d54002: add r10, r14
    r10 = v6233;

    // 0x141d54098: mov rdi, r15
    rdi = v6271;

    // 0x141d5414c: mov rax, qword ptr [rbp - 0x20]
    rax = v6348;

    // 0x141d5417e: mov rax, qword ptr [rbp - 0x48]
    rax = v3445;

    // 0x141d54186: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3037;

    // 0x141d5418d: sub rdx, rsi
    rdx = t99;

    // 0x141d54190: mov r10, rsi
    r10 = v6809;

    // 0x141d5419a: mov r9, rdx
    r9 = v6824;

    // 0x141d5419d: mov rsi, rdx
    rsi = v6824;

    // 0x141d541a0: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4377;

    // 0x141d541a8: mov rax, qword ptr [rbp - 0xf0]
    rax = v4767;

    // 0x141d541af: or rax, qword ptr [rbp - 0xf8]
    rax = v4622;

    // 0x141d541b6: mov r8, rax
    r8 = v6857;

    // 0x141d541b9: mov rax, qword ptr [rbp - 0x38]
    rax = v2846;

    // 0x141d541c5: mov rbx, r15
    rbx = v6820;

    // 0x141d541cb: lea rcx, [r9 + r10]
    rcx = v6832;

    // 0x141d541ee: mov r10, rax
    r10 = v6866;

    // 0x141d541f4: sub r12, rbx
    r12 = v6941;

    // 0x141d54204: add rcx, rbx
    rcx = v6894;

    // 0x141d54207: add rbx, r9
    rbx = v6851;

    // 0x141d5420a: mov rax, rsi
    rax = v6847;

    // 0x141d5420d: sub rax, rbx
    rax = v6983;

    // 0x141d54210: mov r9, qword ptr [rbp - 8]
    r9 = v5255;

    // 0x141d54214: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5008;

    // 0x141d54218: or r9, rsi
    r9 = v6995;

    // 0x141d54226: add rcx, r13
    rcx = v6967;

    // 0x141d54229: sub rax, r13
    rax = v6985;

    // 0x141d5422c: mov r9, qword ptr [rbp - 0x10]
    r9 = v5984;

    // 0x141d54230: mov r14, qword ptr [rbp - 0xc8]
    r14 = v5679;

    // 0x141d54237: or r9, r14
    r9 = v7037;

    // 0x141d54242: add rax, rcx
    rax = v7019;

    // 0x141d54259: add rcx, qword ptr [rbp - 0xa0]
    rcx = t100;

    // 0x141d54260: mov r11, qword ptr [rbp - 0x70]
    r11 = v3050;

    // 0x141d54264: sub r11, rcx
    r11 = t101;

    // 0x141d54271: add r11, r12
    r11 = t102;

    // 0x141d54274: mov rbx, rdx
    rbx = v6849;

    // 0x141d5427b: mov r9, qword ptr [rbp - 0x30]
    r9 = v3143;

    // 0x141d5427f: sub r9, rcx
    r9 = t103;

    // 0x141d54282: sub r9, rbx
    r9 = v7125;

    // 0x141d54285: add r9, r12
    r9 = t104;

    // 0x141d54295: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3403;

    // 0x141d5429c: mov rax, rdx
    rax = v7158;

    // 0x141d5429f: sub rax, rcx
    rax = t105;

    // 0x141d542a2: add rax, r12
    rax = t106;

    // 0x141d542a9: sub rax, rbx
    rax = v7170;

    // 0x141d542ac: sub rax, r9
    rax = v7182;

    // 0x141d542b9: add r13, rax
    r13 = t107;

    // 0x141d542c0: mov r10, rsi
    r10 = v6995;

    // 0x141d542d1: sub rax, rcx
    rax = t108;

    // 0x141d542d4: sub rax, rbx
    rax = v7220;

    // 0x141d542d7: sub rax, r9
    rax = v7228;

    // 0x141d542da: sub rax, r13
    rax = v7236;

    // 0x141d542e7: add r12, rax
    r12 = t109;

    // 0x141d542ea: add r9, rbx
    r9 = v7119;

    // 0x141d542ed: sub r11, r9
    r11 = v7109;

    // 0x141d542f0: add r9, rcx
    r9 = v7089;

    // 0x141d542f3: sub r11, r13
    r11 = v7270;

    // 0x141d542f6: add r9, r13
    r9 = v7278;

    // 0x141d542f9: mov rcx, qword ptr [rbp - 8]
    rcx = v5255;

    // 0x141d54301: sub r11, r12
    r11 = v7286;

    // 0x141d54304: add r9, r12
    r9 = v7294;

    // 0x141d54311: add rax, r9
    rax = t110;

    // 0x141d54314: mov r8, qword ptr [rbp - 0x48]
    r8 = v7039;

    // 0x141d5431c: add rax, r11
    rax = v7326;

    // 0x141d54323: mov rsi, qword ptr [rbp - 0x150]
    rsi = v4743;

    // 0x141d54331: mov r11, qword ptr [rbp - 0x38]
    r11 = v2846;

    // 0x141d5433a: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3063;

    // 0x141d54341: mov r12, qword ptr [rbp - 0x50]
    r12 = v3372;

    // 0x141d54345: sub rdx, r12
    rdx = t111;

    // 0x141d54348: mov r13, r14
    r13 = v7037;

    // 0x141d5434b: or r13, r10
    r13 = v7212;

    // 0x141d5434e: or r13, rcx
    r13 = v7302;

    // 0x141d54351: or r13, qword ptr [rbp - 0x10]
    r13 = v5984;

    // 0x141d5436b: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3530;

    // 0x141d54381: or rcx, r13
    rcx = v7458;

    // 0x141d54388: mov rax, rdx
    rax = v7378;

    // 0x141d5438b: imul rax, rcx
    rax = v7478;

    // 0x141d5438f: add rax, r12
    rax = t112;

    // 0x141d54399: mov rax, qword ptr [rbp - 0x140]
    rax = v5224;

    // 0x141d543a0: or rax, qword ptr [rbp - 0x148]
    rax = t113;

    // 0x141d543a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5135;

    // 0x141d543ab: or rcx, rax
    rcx = t114;

    // 0x141d543ae: or rcx, qword ptr [rbp - 0x1a0]
    rcx = t115;

    // 0x141d543b5: or rcx, r8
    rcx = v7521;

    // 0x141d543c6: imul rax, rcx
    rax = t116;

    // 0x141d543d4: add rcx, rax
    rcx = t117;

    // 0x141d543d7: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t118;

    // 0x141d543e3: mov rax, qword ptr [rbp - 0x128]
    rax = v6298;

    // 0x141d543ec: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6254;

    // 0x141d54436: mov rcx, qword ptr [rbp - 0x198]
    rcx = v3639;

    // 0x141d5443d: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3749;

    // 0x141d5445d: or rsi, rax
    rsi = v7627;

    // 0x141d5447e: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3860;

    // 0x141d54485: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3995;

    // 0x141d54490: mov rcx, qword ptr [rbp - 0x120]
    rcx = v6592;

    // 0x141d544ce: or rsi, r14
    rsi = v7866;

    // 0x141d544d1: mov rdi, r15
    rdi = v6820;

    // 0x141d544f2: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3104;

    // 0x141d544f9: sub rcx, rsi
    rcx = t119;

    // 0x141d544fc: mov rax, rcx
    rax = v7927;

    // 0x141d544ff: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4377;

    // 0x141d54507: add rsi, rax
    rsi = v7873;

    // 0x141d54511: add r15, rdi
    r15 = v7958;

    // 0x141d5451e: mov r8, r11
    r8 = v7368;

    // 0x141d54531: xor r10, qword ptr [rbp - 0x30]
    r10 = t120;

    // 0x141d54535: mov r11, qword ptr [rbp - 0x108]
    r11 = v6864;

    // 0x141d5454a: imul rdi, r10
    rdi = t121;

    // 0x141d5454e: sub r10, rsi
    r10 = t122;

    // 0x141d54551: sub rdi, rsi
    rdi = t123;

    // 0x141d54554: add rsi, r15
    rsi = v7943;

    // 0x141d54557: sub r10, r15
    r10 = v8014;

    // 0x141d5455a: sub rdi, r15
    rdi = v8022;

    // 0x141d5455d: add r15, rax
    r15 = v7939;

    // 0x141d54560: mov rax, rcx
    rax = v7927;

    // 0x141d54563: sub rax, r15
    rax = v8062;

    // 0x141d5456b: add rsi, r10
    rsi = v8030;

    // 0x141d5456e: sub rdi, r10
    rdi = v8046;

    // 0x141d54571: sub rax, r10
    rax = v8064;

    // 0x141d54579: add rsi, rdi
    rsi = v8076;

    // 0x141d5457c: sub rax, rdi
    rax = v8092;

    // 0x141d5457f: mov r14, qword ptr [rbp - 0x48]
    r14 = v7039;

    // 0x141d54587: add rax, rsi
    rax = v8104;

    // 0x141d54591: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3117;

    // 0x141d54595: mov r10, qword ptr [rbp - 0x130]
    r10 = v6809;

    // 0x141d5459f: mov rax, rcx
    rax = v8149;

    // 0x141d545a2: mov rdi, rdx
    rdi = v7937;

    // 0x141d545b9: sub rdx, rax
    rdx = v8174;

    // 0x141d545c9: lea rdx, [rax + r10]
    rdx = v8147;

    // 0x141d545cd: sub rcx, rax
    rcx = v8149;

    // 0x141d545d4: add rdx, rsi
    rdx = v8200;

    // 0x141d545d7: mov rax, rcx
    rax = v8202;

    // 0x141d545da: sub rax, rsi
    rax = v8222;

    // 0x141d545e1: add rax, rdx
    rax = v8214;

    // 0x141d54602: mov rax, qword ptr [rbp - 0xa8]
    rax = v3156;

    // 0x141d54609: xor rcx, rax
    rcx = t124;

    // 0x141d5460c: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3130;

    // 0x141d54613: sub rdx, rcx
    rdx = t125;

    // 0x141d54616: mov rsi, r11
    rsi = v8002;

    // 0x141d54619: mov rbx, r11
    rbx = v8002;

    // 0x141d5461c: or rsi, rdi
    rsi = v8159;

    // 0x141d5461f: mov r15, rdi
    r15 = v8159;

    // 0x141d54622: or r13, rsi
    r13 = v8297;

    // 0x141d54633: imul rdi, qword ptr [rbp - 0x18]
    rdi = t126;

    // 0x141d54642: add rdx, rdi
    rdx = t127;

    // 0x141d54645: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4514;

    // 0x141d5464c: sub rax, rdi
    rax = t128;

    // 0x141d5464f: imul rax, qword ptr [rbp - 0x78]
    rax = v8335;

    // 0x141d54654: add rax, rdi
    rax = t129;

    // 0x141d5466b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3169;

    // 0x141d54672: sub rax, rdi
    rax = t130;

    // 0x141d5467f: add r10, rax
    r10 = t131;

    // 0x141d54686: mov rax, qword ptr [rbp - 0x58]
    rax = v6921;

    // 0x141d5468d: sub rax, rsi
    rax = v8401;

    // 0x141d5469d: mov rax, qword ptr [rbp - 0x138]
    rax = v6997;

    // 0x141d546a8: sub r10, rsi
    r10 = v8387;

    // 0x141d546ab: sub r10, r8
    r10 = v8433;

    // 0x141d546b2: add rsi, rdi
    rsi = v8368;

    // 0x141d546b5: add rsi, r8
    rsi = v8453;

    // 0x141d546c5: add r8, r10
    r8 = v8471;

    // 0x141d546c8: add r13, rcx
    r13 = v8276;

    // 0x141d546cf: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3182;

    // 0x141d546d6: sub r11, rcx
    r11 = t132;

    // 0x141d546e4: add rcx, r11
    rcx = v8276;

    // 0x141d546e7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7429;

    // 0x141d546eb: sub rsi, rcx
    rsi = t133;

    // 0x141d546f2: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3076;

    // 0x141d546f9: sub r13, rcx
    r13 = t134;

    // 0x141d546fc: sub r13, rsi
    r13 = v8555;

    // 0x141d54703: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t135;

    // 0x141d5470b: lea rdi, [rcx + rsi]
    rdi = v8531;

    // 0x141d5470f: add rdi, r13
    rdi = v8579;

    // 0x141d54712: mov rax, qword ptr [rbp - 0x1b8]
    rax = v3195;

    // 0x141d54725: mov r14, rax
    r14 = v8589;

    // 0x141d5474a: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v2673;

    // 0x141d54751: mov r14, qword ptr [rbp - 0x60]
    r14 = v6147;

    // 0x141d54759: mov r9, qword ptr [rbp - 0x88]
    r9 = v7061;

    // 0x141d54765: mov r9, qword ptr [rbp - 0x70]
    r9 = v7340;

    // 0x141d5476e: mov r9, qword ptr [rbp - 0x90]
    r9 = v7484;

    // 0x141d5477a: mov r9, qword ptr [rbp - 0x50]
    r9 = v7562;

    // 0x141d54786: mov r9, qword ptr [rbp - 0x98]
    r9 = v8126;

    // 0x141d54795: mov r9, qword ptr [rbp - 0x40]
    r9 = v8236;

    // 0x141d547a1: mov r9, qword ptr [rbp - 0x30]
    r9 = v8487;

    // 0x141d547b5: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8347;

    // 0x141d547dd: sub r10, rcx
    r10 = t136;

    // 0x141d547e7: add r10, rax
    r10 = t137;

    // 0x141d547ea: sub r10, rsi
    r10 = v8854;

    // 0x141d547ed: add rsi, r11
    rsi = v8527;

    // 0x141d547f0: mov rax, qword ptr [rbp - 0xb0]
    rax = v8508;

    // 0x141d547f7: sub rax, rsi
    rax = v8878;

    // 0x141d547fa: sub r10, r13
    r10 = v8862;

    // 0x141d547fd: sub rax, r13
    rax = v8880;

    // 0x141d54800: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5679;

    // 0x141d5480b: add rdi, r10
    rdi = v8581;

    // 0x141d5480e: sub rax, r10
    rax = v8896;

    // 0x141d54811: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5984;

    // 0x141d54819: add rax, rdi
    rax = v8910;

    // 0x141d5483c: add rcx, qword ptr [rbp - 0xa0]
    rcx = t138;

    // 0x141d54843: add rcx, rax
    rcx = t139;

    // 0x141d5484a: mov r10, rdx
    r10 = v8904;

    // 0x141d54857: sub rax, rcx
    rax = v8984;

    // 0x141d54864: add rdx, rcx
    rdx = v8994;

    // 0x141d5486b: add rdx, rax
    rdx = v8996;

    // 0x141d54876: mov rdx, qword ptr [rbp - 0x100]
    rdx = v2831;

    // 0x141d5487d: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3403;

    // 0x141d548a5: sub rdx, rax
    rdx = v9027;

    // 0x141d548c6: add rdx, rax
    rdx = v9089;

    // 0x141d548cd: add rdx, rsi
    rdx = v9091;

    // 0x141d548ea: add rcx, qword ptr [rbp - 0x178]
    rcx = t140;

    // 0x141d54903: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4377;

    // 0x141d54923: add rcx, rdx
    rcx = v9168;

    // 0x141d5492e: sub rdx, rcx
    rdx = v9164;

    // 0x141d5493b: add rsi, rdx
    rsi = v9190;

    // 0x141d54946: sub rdx, rsi
    rdx = v9182;

    // 0x141d54953: add rdi, rdx
    rdi = v9212;

    // 0x141d5495b: sub rdx, rdi
    rdx = v9204;

    // 0x141d54968: add r8, rdx
    r8 = v9234;

    // 0x141d54970: sub rdx, r8
    rdx = v9226;

    // 0x141d5497d: add r9, rdx
    r9 = v9256;

    // 0x141d54984: sub rdx, r9
    rdx = v9248;

    // 0x141d54991: add r10, rdx
    r10 = v9278;

    // 0x141d54998: add rax, r15
    rax = v9029;

    // 0x141d5499b: add rax, rcx
    rax = v9292;

    // 0x141d5499e: add rax, rsi
    rax = v9300;

    // 0x141d549a1: add rax, rdi
    rax = v9308;

    // 0x141d549a4: add rax, r8
    rax = v9316;

    // 0x141d549a7: add rax, r9
    rax = v9324;

    // 0x141d549aa: add rax, r10
    rax = v9332;

    // 0x141d549c4: pop rbp
    rbp = v2057;

    // 0x1403de9bc: mov rsp, r12
    rsp = v8679;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8694;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8707;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8720;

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
    r9 = v8746;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8759;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8772;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8575;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8796;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8479;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8932;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000b5b3: mov rsi, r8
    rsi = v9398;

    // 0x14000b5b6: mov rax, rcx
    rax = v9392;

    // 0x14000b5b9: movabs r8, 0xff51afd7ed558ccd
    r8 = 0xff51afd7ed558ccd;

    // 0x14000b5c3: mov r10, rdx
    r10 = v9448;

    // 0x14000b5c6: imul r10, r8
    r10 = t141;

    // 0x14000b5ca: mov rbx, r10
    rbx = v9534;

    // 0x14000b5cd: shr rbx, 0x20
    rbx = t142;

    // 0x14000b5d1: mov rcx, r10
    rcx = v9534;

    // 0x14000b5d4: shr rcx, 0x3c
    rcx = t143;

    // 0x14000b5d8: shr rbx, cl
    rbx = t144;

    // 0x14000b5e5: xor rbx, r10
    rbx = t145;

    // 0x14000b5e8: imul rbx, r8
    rbx = t146;

    // 0x14000b5ec: xor rbx, rdx
    rbx = t147;

    // 0x14000b5f9: mov r14, qword ptr gs:[0x188]
    r14 = 0x0;

    // 0x14000b60c: imul rax, rbx
    rax = t148;

    // 0x14000b61a: xor rdi, rdx
    rdi = t149;

    // 0x14000b61d: xor rdi, rax
    rdi = t150;

    // 0x14000b620: imul rbx, rcx
    rbx = t151;

    // 0x14000b62b: sub rax, rbx
    rax = t152;

    // 0x14000b62e: mov rcx, rdi
    rcx = v9625;

    // 0x14000b631: call rax
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t153;
    *(uint8_t*)0x7fff001fee4e = t154;
    *(uint8_t*)0x7fff001fee4d = t155;
    *(uint8_t*)0x7fff001fee4c = t156;
    *(uint8_t*)0x7fff001fee4b = t157;
    *(uint8_t*)0x7fff001fee4a = t158;
    *(uint8_t*)0x7fff001fee49 = t159;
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
    *(uint8_t*)0x7fff001fee77 = t160;
    *(uint8_t*)0x7fff001fee76 = t161;
    *(uint8_t*)0x7fff001fee75 = t162;
    *(uint8_t*)0x7fff001fee74 = t163;
    *(uint8_t*)0x7fff001fee73 = t164;
    *(uint8_t*)0x7fff001fee72 = t165;
    *(uint8_t*)0x7fff001fee71 = t166;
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
    *(uint8_t*)0x7fff001fee97 = t167;
    *(uint8_t*)0x7fff001fee96 = t168;
    *(uint8_t*)0x7fff001fee95 = t169;
    *(uint8_t*)0x7fff001fee94 = t170;
    *(uint8_t*)0x7fff001fee93 = t171;
    *(uint8_t*)0x7fff001fee92 = t172;
    *(uint8_t*)0x7fff001fee91 = t173;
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
    *(uint8_t*)0x7fff001feecf = t174;
    *(uint8_t*)0x7fff001feece = t175;
    *(uint8_t*)0x7fff001feecd = t176;
    *(uint8_t*)0x7fff001feecc = t177;
    *(uint8_t*)0x7fff001feecb = t178;
    *(uint8_t*)0x7fff001feeca = t179;
    *(uint8_t*)0x7fff001feec9 = t180;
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
    *(uint8_t*)0x7fff001fee27 = t181;
    *(uint8_t*)0x7fff001fee26 = t182;
    *(uint8_t*)0x7fff001fee25 = t183;
    *(uint8_t*)0x7fff001fee24 = t184;
    *(uint8_t*)0x7fff001fee23 = t185;
    *(uint8_t*)0x7fff001fee22 = t186;
    *(uint8_t*)0x7fff001fee21 = t187;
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
    *(uint8_t*)0x7fff001fef2f = t188;
    *(uint8_t*)0x7fff001fef2e = t189;
    *(uint8_t*)0x7fff001fef2d = t190;
    *(uint8_t*)0x7fff001fef2c = t191;
    *(uint8_t*)0x7fff001fef2b = t192;
    *(uint8_t*)0x7fff001fef2a = t193;
    *(uint8_t*)0x7fff001fef29 = t194;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t195;
    *(uint8_t*)0x7fff001fef3e = t196;
    *(uint8_t*)0x7fff001fef3d = t197;
    *(uint8_t*)0x7fff001fef3c = t198;
    *(uint8_t*)0x7fff001fef3b = t199;
    *(uint8_t*)0x7fff001fef3a = t200;
    *(uint8_t*)0x7fff001fef39 = t201;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t202;
    *(uint8_t*)0x7fff001fef46 = t203;
    *(uint8_t*)0x7fff001fef45 = t204;
    *(uint8_t*)0x7fff001fef44 = t205;
    *(uint8_t*)0x7fff001fef43 = t206;
    *(uint8_t*)0x7fff001fef42 = t207;
    *(uint8_t*)0x7fff001fef41 = t208;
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
    *(uint8_t*)0x7fff001fef67 = t209;
    *(uint8_t*)0x7fff001fef66 = t210;
    *(uint8_t*)0x7fff001fef65 = t211;
    *(uint8_t*)0x7fff001fef64 = t212;
    *(uint8_t*)0x7fff001fef63 = t213;
    *(uint8_t*)0x7fff001fef62 = t214;
    *(uint8_t*)0x7fff001fef61 = t215;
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
    *(uint8_t*)0x7fff001fef97 = t216;
    *(uint8_t*)0x7fff001fef96 = t217;
    *(uint8_t*)0x7fff001fef95 = t218;
    *(uint8_t*)0x7fff001fef94 = t219;
    *(uint8_t*)0x7fff001fef93 = t220;
    *(uint8_t*)0x7fff001fef92 = t221;
    *(uint8_t*)0x7fff001fef91 = t222;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t223;
    *(uint8_t*)0x7fff001fef9e = t224;
    *(uint8_t*)0x7fff001fef9d = t225;
    *(uint8_t*)0x7fff001fef9c = t226;
    *(uint8_t*)0x7fff001fef9b = t227;
    *(uint8_t*)0x7fff001fef9a = t228;
    *(uint8_t*)0x7fff001fef99 = t229;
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
    *(uint8_t*)0x7fff001fefb7 = t230;
    *(uint8_t*)0x7fff001fefb6 = t231;
    *(uint8_t*)0x7fff001fefb5 = t232;
    *(uint8_t*)0x7fff001fefb4 = t233;
    *(uint8_t*)0x7fff001fefb3 = t234;
    *(uint8_t*)0x7fff001fefb2 = t235;
    *(uint8_t*)0x7fff001fefb1 = t236;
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

    // 0x140449bbf: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ab762b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ab7639: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141ab764b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141ab765d: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141ab7672: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141d5349f: push rbp
    *(uint8_t*)0x7fff001fee37 = t209;
    *(uint8_t*)0x7fff001fee36 = t210;
    *(uint8_t*)0x7fff001fee35 = t211;
    *(uint8_t*)0x7fff001fee34 = t212;
    *(uint8_t*)0x7fff001fee33 = t213;
    *(uint8_t*)0x7fff001fee32 = t214;
    *(uint8_t*)0x7fff001fee31 = t215;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d534ae: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x38;
    *(uint8_t*)0x7fff001fed36 = 0x4f;
    *(uint8_t*)0x7fff001fed35 = 0x94;
    *(uint8_t*)0x7fff001fed34 = 0xee;
    *(uint8_t*)0x7fff001fed33 = 0x13;
    *(uint8_t*)0x7fff001fed32 = 0x3d;
    *(uint8_t*)0x7fff001fed31 = 0xca;
    *(uint64_t*)0x7fff001fed30 = v2831;

    // 0x141d534ff: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x7ed8b10a71e0650f;

    // 0x141d53506: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v2906;

    // 0x141d53519: cmp r15, r8
    *(bytes<0>*)<sym> = 0x7ed8b10a71e06510;

    // 0x141d5351f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2936;

    // 0x141d5352f: cmp r15, r8
    *(bytes<0>*)<sym> = 0xd64b9ed41b35788c;

    // 0x141d53535: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2966;

    // 0x141d53543: cmp r15, r8
    *(bytes<0>*)<sym> = 0xd64b9ed41b35788b;

    // 0x141d5355c: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t237;
    *(uint8_t*)0x7fff001fed96 = t238;
    *(uint8_t*)0x7fff001fed95 = t239;
    *(uint8_t*)0x7fff001fed94 = t240;
    *(uint8_t*)0x7fff001fed93 = t241;
    *(uint8_t*)0x7fff001fed92 = t242;
    *(uint8_t*)0x7fff001fed91 = t243;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x141d5356b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t244;
    *(uint8_t*)0x7fff001fedae = t245;
    *(uint8_t*)0x7fff001fedad = t246;
    *(uint8_t*)0x7fff001fedac = t247;
    *(uint8_t*)0x7fff001fedab = t248;
    *(uint8_t*)0x7fff001fedaa = t249;
    *(uint8_t*)0x7fff001feda9 = t250;
    *(uint64_t*)0x7fff001feda8 = v3037;

    // 0x141d53577: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t251;
    *(uint8_t*)0x7fff001fedc6 = t252;
    *(uint8_t*)0x7fff001fedc5 = t253;
    *(uint8_t*)0x7fff001fedc4 = t254;
    *(uint8_t*)0x7fff001fedc3 = t255;
    *(uint8_t*)0x7fff001fedc2 = t256;
    *(uint8_t*)0x7fff001fedc1 = t257;
    *(uint64_t*)0x7fff001fedc0 = v3050;

    // 0x141d53580: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t258;
    *(uint8_t*)0x7fff001feda6 = t259;
    *(uint8_t*)0x7fff001feda5 = t260;
    *(uint8_t*)0x7fff001feda4 = t261;
    *(uint8_t*)0x7fff001feda3 = t262;
    *(uint8_t*)0x7fff001feda2 = t263;
    *(uint8_t*)0x7fff001feda1 = t264;
    *(uint64_t*)0x7fff001feda0 = v3063;

    // 0x141d5358f: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t265;
    *(uint8_t*)0x7fff001fed56 = t266;
    *(uint8_t*)0x7fff001fed55 = t267;
    *(uint8_t*)0x7fff001fed54 = t268;
    *(uint8_t*)0x7fff001fed53 = t269;
    *(uint8_t*)0x7fff001fed52 = t270;
    *(uint8_t*)0x7fff001fed51 = t271;
    *(uint64_t*)0x7fff001fed50 = v3076;

    // 0x141d5359e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xf0;
    *(uint64_t*)0x7fff001fed48 = v3089;

    // 0x141d535b5: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t272;
    *(uint8_t*)0x7fff001fed9e = t273;
    *(uint8_t*)0x7fff001fed9d = t274;
    *(uint8_t*)0x7fff001fed9c = t275;
    *(uint8_t*)0x7fff001fed9b = t276;
    *(uint8_t*)0x7fff001fed9a = t277;
    *(uint8_t*)0x7fff001fed99 = t278;
    *(uint64_t*)0x7fff001fed98 = v3104;

    // 0x141d535c4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3117;

    // 0x141d535d0: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t279;
    *(uint8_t*)0x7fff001fec86 = t280;
    *(uint8_t*)0x7fff001fec85 = t281;
    *(uint8_t*)0x7fff001fec84 = t282;
    *(uint8_t*)0x7fff001fec83 = t283;
    *(uint8_t*)0x7fff001fec82 = t284;
    *(uint8_t*)0x7fff001fec81 = t285;
    *(uint64_t*)0x7fff001fec80 = v3130;

    // 0x141d535df: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t286;
    *(uint8_t*)0x7fff001fee06 = t287;
    *(uint8_t*)0x7fff001fee05 = t288;
    *(uint8_t*)0x7fff001fee04 = t289;
    *(uint8_t*)0x7fff001fee03 = t290;
    *(uint8_t*)0x7fff001fee02 = t291;
    *(uint8_t*)0x7fff001fee01 = t292;
    *(uint64_t*)0x7fff001fee00 = v3143;

    // 0x141d535eb: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t293;
    *(uint8_t*)0x7fff001fed8e = t294;
    *(uint8_t*)0x7fff001fed8d = t295;
    *(uint8_t*)0x7fff001fed8c = t296;
    *(uint8_t*)0x7fff001fed8b = t297;
    *(uint8_t*)0x7fff001fed8a = t298;
    *(uint8_t*)0x7fff001fed89 = t299;
    *(uint64_t*)0x7fff001fed88 = v3156;

    // 0x141d535fa: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t300;
    *(uint8_t*)0x7fff001fed66 = t301;
    *(uint8_t*)0x7fff001fed65 = t302;
    *(uint8_t*)0x7fff001fed64 = t303;
    *(uint8_t*)0x7fff001fed63 = t304;
    *(uint8_t*)0x7fff001fed62 = t305;
    *(uint8_t*)0x7fff001fed61 = t306;
    *(uint64_t*)0x7fff001fed60 = v3169;

    // 0x141d53609: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t307;
    *(uint8_t*)0x7fff001fed86 = t308;
    *(uint8_t*)0x7fff001fed85 = t309;
    *(uint8_t*)0x7fff001fed84 = t310;
    *(uint8_t*)0x7fff001fed83 = t311;
    *(uint8_t*)0x7fff001fed82 = t312;
    *(uint8_t*)0x7fff001fed81 = t313;
    *(uint64_t*)0x7fff001fed80 = v3182;

    // 0x141d53618: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x8a;
    *(uint8_t*)0x7fff001fec7e = 0xf3;
    *(uint8_t*)0x7fff001fec7d = 0xb9;
    *(uint8_t*)0x7fff001fec7c = 0xd6;
    *(uint8_t*)0x7fff001fec7b = 0x8e;
    *(uint8_t*)0x7fff001fec7a = 0x6c;
    *(uint8_t*)0x7fff001fec79 = 0xe0;
    *(uint64_t*)0x7fff001fec78 = v3195;

    // 0x141d53627: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3208;

    // 0x141d5364e: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d53674: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t314;
    *(uint8_t*)0x7fff001fee0e = t315;
    *(uint8_t*)0x7fff001fee0d = t316;
    *(uint8_t*)0x7fff001fee0c = t317;
    *(uint8_t*)0x7fff001fee0b = t318;
    *(uint8_t*)0x7fff001fee0a = t319;
    *(uint8_t*)0x7fff001fee09 = t320;
    *(uint64_t*)0x7fff001fee08 = v3299;

    // 0x141d5369c: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d536ae: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3372;

    // 0x141d536e5: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3445;

    // 0x141d5371a: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v3403;

    // 0x141d53724: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3530;

    // 0x141d5377e: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t321;
    *(uint8_t*)0x7fff001fec9e = t322;
    *(uint8_t*)0x7fff001fec9d = t323;
    *(uint8_t*)0x7fff001fec9c = t324;
    *(uint8_t*)0x7fff001fec9b = t325;
    *(uint8_t*)0x7fff001fec9a = t326;
    *(uint8_t*)0x7fff001fec99 = t327;
    *(uint64_t*)0x7fff001fec98 = v3639;

    // 0x141d537e8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t328;
    *(uint8_t*)0x7fff001fecae = t329;
    *(uint8_t*)0x7fff001fecad = t330;
    *(uint8_t*)0x7fff001fecac = t331;
    *(uint8_t*)0x7fff001fecab = t332;
    *(uint8_t*)0x7fff001fecaa = t333;
    *(uint8_t*)0x7fff001feca9 = t334;
    *(uint64_t*)0x7fff001feca8 = v3749;

    // 0x141d537ff: cmp r15, r11
    *(bytes<0>*)<sym> = 0x38a00d0b7fc1c2b4;

    // 0x141d53808: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3789;

    // 0x141d53836: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x11;
    *(uint8_t*)0x7fff001feca6 = 0x60;
    *(uint8_t*)0x7fff001feca5 = 0x7b;
    *(uint8_t*)0x7fff001feca4 = 0xc7;
    *(uint8_t*)0x7fff001feca3 = 0xc8;
    *(uint8_t*)0x7fff001feca2 = 0x94;
    *(uint8_t*)0x7fff001feca1 = 0xcc;
    *(uint64_t*)0x7fff001feca0 = v3860;

    // 0x141d53857: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0xe;
    *(uint8_t*)0x7fff001fedfe = 0xb4;
    *(uint8_t*)0x7fff001fedfd = 0xfe;
    *(uint8_t*)0x7fff001fedfc = 0xbe;
    *(uint8_t*)0x7fff001fedfb = 0x49;
    *(uint8_t*)0x7fff001fedfa = 0xfa;
    *(uint8_t*)0x7fff001fedf9 = 0xa4;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x141d538a9: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0xb5;
    *(uint64_t*)0x7fff001fecb0 = v3995;

    // 0x141d538e3: mov qword ptr [rbp - 0x1a8], r12
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x7f;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x1f;
    *(uint8_t*)0x7fff001fec89 = 0xee;
    *(uint64_t*)0x7fff001fec88 = v2673;

    // 0x141d539ce: mov dword ptr [rax + rdi], ebx
    *(uint8_t*)0x7fff001fec73 = 0xfc;
    *(uint8_t*)0x7fff001fec72 = 0x90;
    *(uint8_t*)0x7fff001fec71 = 0x3d;
    *(uint8_t*)0x7fff001fec70 = 0xd2;
    *(uint32_t*)0x7fff001fec70 = 0xfc903dd2;

    // 0x141d539e5: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4e5bae2e56cb0eaa;

    // 0x141d539f6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4377;

    // 0x141d53a95: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x11;
    *(uint8_t*)0x7fff001fecde = 0xe0;
    *(uint8_t*)0x7fff001fecdd = 0xd2;
    *(uint8_t*)0x7fff001fecdc = 0x35;
    *(uint8_t*)0x7fff001fecdb = 0xf6;
    *(uint8_t*)0x7fff001fecda = 0x23;
    *(uint8_t*)0x7fff001fecd9 = 0x34;
    *(uint64_t*)0x7fff001fecd8 = v4554;

    // 0x141d53ab3: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0x53;
    *(uint8_t*)0x7fff001fecd6 = 0x2d;
    *(uint8_t*)0x7fff001fecd5 = 0x86;
    *(uint8_t*)0x7fff001fecd4 = 0x2c;
    *(uint8_t*)0x7fff001fecd3 = 0xfd;
    *(uint8_t*)0x7fff001fecd2 = 0x1e;
    *(uint8_t*)0x7fff001fecd1 = 0xbf;
    *(uint64_t*)0x7fff001fecd0 = v4594;

    // 0x141d53acc: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4622;

    // 0x141d53af7: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0xfc;
    *(uint8_t*)0x7fff001fecc2 = 0x90;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v4514;

    // 0x141d53b32: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x94;
    *(uint8_t*)0x7fff001fece6 = 0x64;
    *(uint8_t*)0x7fff001fece5 = 0x9f;
    *(uint8_t*)0x7fff001fece4 = 0x73;
    *(uint8_t*)0x7fff001fece3 = 0x5d;
    *(uint8_t*)0x7fff001fece2 = 0xb1;
    *(uint8_t*)0x7fff001fece1 = 0x6c;
    *(uint64_t*)0x7fff001fece0 = v4743;

    // 0x141d53b46: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4767;

    // 0x141d53c0d: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v5008;

    // 0x141d53c2a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5048;

    // 0x141d53c72: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5135;

    // 0x141d53cba: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v5224;

    // 0x141d53cd4: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5255;

    // 0x141d53d07: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t335;
    *(uint8_t*)0x7fff001fecbe = t336;
    *(uint8_t*)0x7fff001fecbd = t337;
    *(uint8_t*)0x7fff001fecbc = t338;
    *(uint8_t*)0x7fff001fecbb = t339;
    *(uint8_t*)0x7fff001fecba = t340;
    *(uint8_t*)0x7fff001fecb9 = t341;
    *(uint64_t*)0x7fff001fecb8 = v5326;

    // 0x141d53d11: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v5006;

    // 0x141d53e35: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5679;

    // 0x141d53f35: movzx eax, al
    *(bytes<0>*)<sym> = t342;
    *(bytes<0>*)<sym> = t343;

    // 0x141d53f3e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5984;

    // 0x141d53f72: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = 0x43;
    *(uint8_t*)0x7fff001fecce = 0x33;
    *(uint8_t*)0x7fff001feccd = 0x1a;
    *(uint8_t*)0x7fff001feccc = 0xb1;
    *(uint8_t*)0x7fff001feccb = 0x6c;
    *(uint8_t*)0x7fff001fecca = 0x7c;
    *(uint8_t*)0x7fff001fecc9 = 0x79;
    *(uint64_t*)0x7fff001fecc8 = v6055;

    // 0x141d53fb4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xc0;
    *(uint8_t*)0x7fff001fedd6 = 0xab;
    *(uint8_t*)0x7fff001fedd5 = 0xa8;
    *(uint8_t*)0x7fff001fedd4 = 0x56;
    *(uint8_t*)0x7fff001fedd3 = 0x89;
    *(uint8_t*)0x7fff001fedd2 = 0x8a;
    *(uint8_t*)0x7fff001fedd1 = 0xa3;
    *(uint64_t*)0x7fff001fedd0 = v6147;

    // 0x141d5402c: mov qword ptr [rbp - 0x128], r13
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6298;

    // 0x141d54042: mov dword ptr [rbp - 0xbc], edi
    *(uint8_t*)0x7fff001fed77 = 0x7;
    *(uint8_t*)0x7fff001fed76 = 0x8c;
    *(uint8_t*)0x7fff001fed75 = 0x87;
    *(uint8_t*)0x7fff001fed74 = 0xa2;
    *(uint32_t*)0x7fff001fed74 = 0x78c87a2;

    // 0x141d54051: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x7;
    *(uint8_t*)0x7fff001fee12 = 0x8c;
    *(uint8_t*)0x7fff001fee11 = 0x87;
    *(uint64_t*)0x7fff001fee10 = v6348;

    // 0x141d54058: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v6254;

    // 0x141d54064: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d540a2: cmp r11, r14
    *(bytes<0>*)<sym> = v6229;

    // 0x141d540a9: cmp r15, r14
    *(bytes<0>*)<sym> = v6271;

    // 0x141d540c0: cmp r13d, ebx
    *(bytes<0>*)<sym> = 0x78c87a2;

    // 0x141d540c8: mov dword ptr [rbp - 0xb4], esi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141d540de: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v6585;

    // 0x141d540e5: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v6592;

    // 0x141d54101: mov dword ptr [rbp - 0xb8], eax
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x37;
    *(uint8_t*)0x7fff001fed79 = 0x90;
    *(uint8_t*)0x7fff001fed78 = 0x72;
    *(uint32_t*)0x7fff001fed78 = 0x379072;

    // 0x141d54135: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54142: cmp r15d, edx
    *(bytes<0>*)<sym> = 0x379072;

    // 0x141d54193: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1f;
    *(uint8_t*)0x7fff001fed03 = 0x80;
    *(uint8_t*)0x7fff001fed02 = 0x6f;
    *(uint8_t*)0x7fff001fed01 = 0x20;
    *(uint64_t*)0x7fff001fed00 = v6809;

    // 0x141d541d6: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6864;

    // 0x141d541ea: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0xfe;
    *(uint8_t*)0x7fff001fedde = 0x75;
    *(uint8_t*)0x7fff001feddd = 0xae;
    *(uint8_t*)0x7fff001feddc = 0xb2;
    *(uint8_t*)0x7fff001feddb = 0xb3;
    *(uint8_t*)0x7fff001fedda = 0xf8;
    *(uint8_t*)0x7fff001fedd9 = 0x9e;
    *(uint64_t*)0x7fff001fedd8 = v6921;

    // 0x141d5421b: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6997;

    // 0x141d5423a: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7039;

    // 0x141d54245: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1f;
    *(uint8_t*)0x7fff001fedab = 0x80;
    *(uint8_t*)0x7fff001fedaa = 0x6f;
    *(uint8_t*)0x7fff001feda9 = 0x20;
    *(uint64_t*)0x7fff001feda8 = v7061;

    // 0x141d5431f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t344;
    *(uint8_t*)0x7fff001fedc6 = t345;
    *(uint8_t*)0x7fff001fedc5 = t346;
    *(uint8_t*)0x7fff001fedc4 = t347;
    *(uint8_t*)0x7fff001fedc3 = t348;
    *(uint8_t*)0x7fff001fedc2 = t349;
    *(uint8_t*)0x7fff001fedc1 = t350;
    *(uint64_t*)0x7fff001fedc0 = v7340;

    // 0x141d54373: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0xfc;
    *(uint8_t*)0x7fff001fedca = 0x90;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v7429;

    // 0x141d54384: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v7460;

    // 0x141d54392: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t351;
    *(uint8_t*)0x7fff001feda6 = t352;
    *(uint8_t*)0x7fff001feda5 = t353;
    *(uint8_t*)0x7fff001feda4 = t354;
    *(uint8_t*)0x7fff001feda3 = t355;
    *(uint8_t*)0x7fff001feda2 = t356;
    *(uint8_t*)0x7fff001feda1 = t357;
    *(uint64_t*)0x7fff001feda0 = v7484;

    // 0x141d543b8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t358;
    *(uint8_t*)0x7fff001fee1e = t359;
    *(uint8_t*)0x7fff001fee1d = t360;
    *(uint8_t*)0x7fff001fee1c = t361;
    *(uint8_t*)0x7fff001fee1b = t362;
    *(uint8_t*)0x7fff001fee1a = t363;
    *(uint8_t*)0x7fff001fee19 = t364;
    *(uint64_t*)0x7fff001fee18 = v7528;

    // 0x141d543df: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t365;
    *(uint8_t*)0x7fff001fede6 = t366;
    *(uint8_t*)0x7fff001fede5 = t367;
    *(uint8_t*)0x7fff001fede4 = t368;
    *(uint8_t*)0x7fff001fede3 = t369;
    *(uint8_t*)0x7fff001fede2 = t370;
    *(uint8_t*)0x7fff001fede1 = t371;
    *(uint64_t*)0x7fff001fede0 = v7562;

    // 0x141d5441e: cmp dword ptr [rbp - 0x20], eax
    *(bytes<0>*)<sym> = 0x4000001;

    // 0x141d54427: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141d54444: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0xc7 = t372;
    *(uint8_t*)0xc6 = t373;
    *(uint8_t*)0xc5 = t374;
    *(uint8_t*)0xc4 = t375;
    *(uint8_t*)0xc3 = t376;
    *(uint8_t*)0xc2 = t377;
    *(uint8_t*)0xc1 = t378;
    *(uint64_t*)0xc0 = v7674;

    // 0x141d5446e: cmp r14d, edi
    *(bytes<0>*)<sym> = 0xffc86f8d;

    // 0x141d5448c: mov qword ptr [r14 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0xb5;
    *(uint64_t*)0x7fff001ff008 = v7772;

    // 0x141d5449f: cmp ecx, 0x7c86f8e
    *(bytes<0>*)<sym> = 0xf8379073;

    // 0x141d544af: cmp edi, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = 0x1;

    // 0x141d5458a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x3;
    *(uint8_t*)0x7fff001fed9a = 0x8c;
    *(uint8_t*)0x7fff001fed99 = 0x87;
    *(uint64_t*)0x7fff001fed98 = v8126;

    // 0x141d545e4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x1f;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0x6f;
    *(uint8_t*)0x7fff001fedf1 = 0x20;
    *(uint64_t*)0x7fff001fedf0 = v8236;

    // 0x141d54657: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t379;
    *(uint8_t*)0x7fff001fed8e = t380;
    *(uint8_t*)0x7fff001fed8d = t381;
    *(uint8_t*)0x7fff001fed8c = t382;
    *(uint8_t*)0x7fff001fed8b = t383;
    *(uint8_t*)0x7fff001fed8a = t384;
    *(uint8_t*)0x7fff001fed89 = t385;
    *(uint64_t*)0x7fff001fed88 = v8347;

    // 0x141d546cb: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t386;
    *(uint8_t*)0x7fff001fee06 = t387;
    *(uint8_t*)0x7fff001fee05 = t388;
    *(uint8_t*)0x7fff001fee04 = t389;
    *(uint8_t*)0x7fff001fee03 = t390;
    *(uint8_t*)0x7fff001fee02 = t391;
    *(uint8_t*)0x7fff001fee01 = t392;
    *(uint64_t*)0x7fff001fee00 = v8487;

    // 0x141d546d9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t393;
    *(uint8_t*)0x7fff001fed86 = t394;
    *(uint8_t*)0x7fff001fed85 = t395;
    *(uint8_t*)0x7fff001fed84 = t396;
    *(uint8_t*)0x7fff001fed83 = t397;
    *(uint8_t*)0x7fff001fed82 = t398;
    *(uint8_t*)0x7fff001fed81 = t399;
    *(uint64_t*)0x7fff001fed80 = v8508;

    // 0x141d54732: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x30;

    // 0x141d54747: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54755: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xc0;
    *(uint8_t*)0x7fff001fee46 = 0xab;
    *(uint8_t*)0x7fff001fee45 = 0xa8;
    *(uint8_t*)0x7fff001fee44 = 0x56;
    *(uint8_t*)0x7fff001fee43 = 0x89;
    *(uint8_t*)0x7fff001fee42 = 0x8a;
    *(uint8_t*)0x7fff001fee41 = 0xa3;
    *(uint64_t*)0x7fff001fee40 = v8681;

    // 0x141d54760: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1f;
    *(uint8_t*)0x7fff001fee4b = 0x80;
    *(uint8_t*)0x7fff001fee4a = 0x6f;
    *(uint8_t*)0x7fff001fee49 = 0x20;
    *(uint64_t*)0x7fff001fee48 = v8694;

    // 0x141d54769: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v8707;

    // 0x141d54775: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t407;
    *(uint8_t*)0x7fff001fee96 = t408;
    *(uint8_t*)0x7fff001fee95 = t409;
    *(uint8_t*)0x7fff001fee94 = t410;
    *(uint8_t*)0x7fff001fee93 = t411;
    *(uint8_t*)0x7fff001fee92 = t412;
    *(uint8_t*)0x7fff001fee91 = t413;
    *(uint64_t*)0x7fff001fee90 = v8720;

    // 0x141d5477e: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t414;
    *(uint8_t*)0x7fff001feeee = t415;
    *(uint8_t*)0x7fff001feeed = t416;
    *(uint8_t*)0x7fff001feeec = t417;
    *(uint8_t*)0x7fff001feeeb = t418;
    *(uint8_t*)0x7fff001feeea = t419;
    *(uint8_t*)0x7fff001feee9 = t420;
    *(uint64_t*)0x7fff001feee8 = v8733;

    // 0x141d5478d: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x3;
    *(uint8_t*)0x7fff001fef2a = 0x8c;
    *(uint8_t*)0x7fff001fef29 = 0x87;
    *(uint64_t*)0x7fff001fef28 = v8746;

    // 0x141d54799: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x1f;
    *(uint8_t*)0x7fff001fef33 = 0x80;
    *(uint8_t*)0x7fff001fef32 = 0x6f;
    *(uint8_t*)0x7fff001fef31 = 0x20;
    *(uint64_t*)0x7fff001fef30 = v8759;

    // 0x141d547a5: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t421;
    *(uint8_t*)0x7fff001fef3e = t422;
    *(uint8_t*)0x7fff001fef3d = t423;
    *(uint8_t*)0x7fff001fef3c = t424;
    *(uint8_t*)0x7fff001fef3b = t425;
    *(uint8_t*)0x7fff001fef3a = t426;
    *(uint8_t*)0x7fff001fef39 = t427;
    *(uint64_t*)0x7fff001fef38 = v8772;

    // 0x141d547ad: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t428;
    *(uint8_t*)0x7fff001fef66 = t429;
    *(uint8_t*)0x7fff001fef65 = t430;
    *(uint8_t*)0x7fff001fef64 = t431;
    *(uint8_t*)0x7fff001fef63 = t432;
    *(uint8_t*)0x7fff001fef62 = t433;
    *(uint8_t*)0x7fff001fef61 = t434;
    *(uint64_t*)0x7fff001fef60 = v8575;

    // 0x141d547bc: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t435;
    *(uint8_t*)0x7fff001fef96 = t436;
    *(uint8_t*)0x7fff001fef95 = t437;
    *(uint8_t*)0x7fff001fef94 = t438;
    *(uint8_t*)0x7fff001fef93 = t439;
    *(uint8_t*)0x7fff001fef92 = t440;
    *(uint8_t*)0x7fff001fef91 = t441;
    *(uint64_t*)0x7fff001fef90 = v8796;

    // 0x141d547c8: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x3;
    *(uint8_t*)0x7fff001fef9a = 0xff;
    *(uint8_t*)0x7fff001fef99 = 0xff;
    *(uint64_t*)0x7fff001fef98 = v8479;

    // 0x141d5481c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t442;
    *(uint8_t*)0x7fff001fefb6 = t443;
    *(uint8_t*)0x7fff001fefb5 = t444;
    *(uint8_t*)0x7fff001fefb4 = t445;
    *(uint8_t*)0x7fff001fefb3 = t446;
    *(uint8_t*)0x7fff001fefb2 = t447;
    *(uint8_t*)0x7fff001fefb1 = t448;
    *(uint64_t*)0x7fff001fefb0 = v8932;

    // 0x141d5486e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9008;

    // 0x141d548d0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9103;

    // 0x141d548e2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9122;

    // 0x141d548f1: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t449;
    *(uint8_t*)0x7fff001feff6 = t450;
    *(uint8_t*)0x7fff001feff5 = t451;
    *(uint8_t*)0x7fff001feff4 = t452;
    *(uint8_t*)0x7fff001feff3 = t453;
    *(uint8_t*)0x7fff001feff2 = t454;
    *(uint8_t*)0x7fff001feff1 = t455;
    *(uint64_t*)0x7fff001feff0 = v9135;

    // 0x1403de9bf: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xe9;
    *(uint64_t*)0x7fff001fee38 = 0x1403de9c4;

    // 0x1403de9cc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xe9;
    *(uint64_t*)0x7fff001feff8 = 0x1403de9d0;

    // 0x14000b5aa: push r14
    *(uint8_t*)0x7fff001feff7 = t456;
    *(uint8_t*)0x7fff001feff6 = t457;
    *(uint8_t*)0x7fff001feff5 = t458;
    *(uint8_t*)0x7fff001feff4 = t459;
    *(uint8_t*)0x7fff001feff3 = t460;
    *(uint8_t*)0x7fff001feff2 = t461;
    *(uint8_t*)0x7fff001feff1 = t462;
    *(uint64_t*)0x7fff001feff0 = v9404;

    // 0x14000b5ac: push rsi
    *(uint8_t*)0x7fff001fefef = t463;
    *(uint8_t*)0x7fff001fefee = t464;
    *(uint8_t*)0x7fff001fefed = t465;
    *(uint8_t*)0x7fff001fefec = t466;
    *(uint8_t*)0x7fff001fefeb = t467;
    *(uint8_t*)0x7fff001fefea = t468;
    *(uint8_t*)0x7fff001fefe9 = t469;
    *(uint64_t*)0x7fff001fefe8 = v9412;

    // 0x14000b5ad: push rdi
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x3;
    *(uint8_t*)0x7fff001fefe2 = 0xff;
    *(uint8_t*)0x7fff001fefe1 = 0xff;
    *(uint64_t*)0x7fff001fefe0 = v9444;

    // 0x14000b5ae: push rbx
    *(uint8_t*)0x7fff001fefdf = t470;
    *(uint8_t*)0x7fff001fefde = t471;
    *(uint8_t*)0x7fff001fefdd = t472;
    *(uint8_t*)0x7fff001fefdc = t473;
    *(uint8_t*)0x7fff001fefdb = t474;
    *(uint8_t*)0x7fff001fefda = t475;
    *(uint8_t*)0x7fff001fefd9 = t476;
    *(uint64_t*)0x7fff001fefd8 = v9442;

    // 0x14000b5f6: mov qword ptr [rsi], rax
    *(uint8_t*)0xffffffffffffffe7 = 0x7e;
    *(uint8_t*)0xffffffffffffffe6 = 0x1;
    *(uint8_t*)0xffffffffffffffe5 = 0xbc;
    *(uint8_t*)0xffffffffffffffe4 = 0x83;
    *(uint8_t*)0xffffffffffffffe3 = 0x97;
    *(uint8_t*)0xffffffffffffffe2 = 0x8c;
    *(uint8_t*)0xffffffffffffffe1 = 0x87;
    *(uint64_t*)0xffffffffffffffe0 = v9590;

    // 0x14000b631: call rax
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0xb6;
    *(uint64_t*)0x7fff001fefa8 = 0x14000b633;

    // 0x6e5991a22caede6a: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t477;
    *(uint8_t*)0x6e5991a22caede6a = t477;

    // 0x6e5991a22caede6c: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t478;
    *(uint8_t*)0x6e5991a22caede6a = t478;

    // 0x6e5991a22caede6e: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t479;
    *(uint8_t*)0x6e5991a22caede6a = t479;

    // 0x6e5991a22caede70: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t480;
    *(uint8_t*)0x6e5991a22caede6a = t480;

    // 0x6e5991a22caede72: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t481;
    *(uint8_t*)0x6e5991a22caede6a = t481;

    // 0x6e5991a22caede74: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t482;
    *(uint8_t*)0x6e5991a22caede6a = t482;

    // 0x6e5991a22caede76: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t483;
    *(uint8_t*)0x6e5991a22caede6a = t483;

    // 0x6e5991a22caede78: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t484;
    *(uint8_t*)0x6e5991a22caede6a = t484;

    // 0x6e5991a22caede7a: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t485;
    *(uint8_t*)0x6e5991a22caede6a = t485;

    // 0x6e5991a22caede7c: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t486;
    *(uint8_t*)0x6e5991a22caede6a = t486;

    // 0x6e5991a22caede7e: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t487;
    *(uint8_t*)0x6e5991a22caede6a = t487;

    // 0x6e5991a22caede80: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t488;
    *(uint8_t*)0x6e5991a22caede6a = t488;

    // 0x6e5991a22caede82: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t489;
    *(uint8_t*)0x6e5991a22caede6a = t489;

    // 0x6e5991a22caede84: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t490;
    *(uint8_t*)0x6e5991a22caede6a = t490;

    // 0x6e5991a22caede86: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t491;
    *(uint8_t*)0x6e5991a22caede6a = t491;

    // 0x6e5991a22caede88: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t492;
    *(uint8_t*)0x6e5991a22caede6a = t492;

    // 0x6e5991a22caede8a: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t493;
    *(uint8_t*)0x6e5991a22caede6a = t493;

    // 0x6e5991a22caede8c: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t494;
    *(uint8_t*)0x6e5991a22caede6a = t494;

    // 0x6e5991a22caede8e: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t495;
    *(uint8_t*)0x6e5991a22caede6a = t495;

    // 0x6e5991a22caede90: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t496;
    *(uint8_t*)0x6e5991a22caede6a = t496;

    // 0x6e5991a22caede92: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t497;
    *(uint8_t*)0x6e5991a22caede6a = t497;

    // 0x6e5991a22caede94: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t498;
    *(uint8_t*)0x6e5991a22caede6a = t498;

    // 0x6e5991a22caede96: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t499;
    *(uint8_t*)0x6e5991a22caede6a = t499;

    // 0x6e5991a22caede98: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t500;
    *(uint8_t*)0x6e5991a22caede6a = t500;

    // 0x6e5991a22caede9a: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t501;
    *(uint8_t*)0x6e5991a22caede6a = t501;

    // 0x6e5991a22caede9c: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t502;
    *(uint8_t*)0x6e5991a22caede6a = t502;

    // 0x6e5991a22caede9e: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t503;
    *(uint8_t*)0x6e5991a22caede6a = t503;

    // 0x6e5991a22caedea0: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t504;
    *(uint8_t*)0x6e5991a22caede6a = t504;

    // 0x6e5991a22caedea2: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t505;
    *(uint8_t*)0x6e5991a22caede6a = t505;

    // 0x6e5991a22caedea4: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t506;
    *(uint8_t*)0x6e5991a22caede6a = t506;

    // 0x6e5991a22caedea6: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t507;
    *(uint8_t*)0x6e5991a22caede6a = t507;

    // 0x6e5991a22caedea8: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t508;
    *(uint8_t*)0x6e5991a22caede6a = t508;

    // 0x6e5991a22caedeaa: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t509;
    *(uint8_t*)0x6e5991a22caede6a = t509;

    // 0x6e5991a22caedeac: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t510;
    *(uint8_t*)0x6e5991a22caede6a = t510;

    // 0x6e5991a22caedeae: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t511;
    *(uint8_t*)0x6e5991a22caede6a = t511;

    // 0x6e5991a22caedeb0: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t512;
    *(uint8_t*)0x6e5991a22caede6a = t512;

    // 0x6e5991a22caedeb2: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t513;
    *(uint8_t*)0x6e5991a22caede6a = t513;

    // 0x6e5991a22caedeb4: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t514;
    *(uint8_t*)0x6e5991a22caede6a = t514;

    // 0x6e5991a22caedeb6: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t515;
    *(uint8_t*)0x6e5991a22caede6a = t515;

    // 0x6e5991a22caedeb8: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t516;
    *(uint8_t*)0x6e5991a22caede6a = t516;

    // 0x6e5991a22caedeba: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t517;
    *(uint8_t*)0x6e5991a22caede6a = t517;

    // 0x6e5991a22caedebc: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t518;
    *(uint8_t*)0x6e5991a22caede6a = t518;

    // 0x6e5991a22caedebe: add byte ptr [rax], al
    *(uint8_t*)0x6e5991a22caede6a = t519;
    *(uint8_t*)0x6e5991a22caede6a = t519;
```
