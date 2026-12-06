# Devirtualized pseudocode — chain driver_1403ec122

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ec122` |
| seed | `0x782d576df73ead51` |
| insns_emulated | `4000` |
| expected_insns | `1266` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25aa8` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1210 |
| raw mem_writes | 6743 |
| stmts after lifting | 7953 |
| constant-only writes before fold | 6956 |
| constant-only writes after fold  | 6956 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 6165 |
| CSE duplicate RHS avoided | 9 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25aaa
```

## CSE common sub-expressions

```
    t1 = (v2859 - v2844)
    t2 = (v2869 - v2850)
    t3 = (v2879 + v2871)
    t4 = concat(extract<63:8>(v2403), 0x0)
    t5 = (v2850 + v2844)
    t6 = (v3289 - v3076)
    t7 = (v2861 - v3551)
    t8 = (v3591 - v3587)
    t9 = (v3607 + v3599)
   t10 = (v3551 + v3016)
   t11 = (v3617 + v3587)
   t12 = (v3733 - v3735)
   t13 = (v3745 + v3735)
   t14 = (v4877 ^ v4875)
   t15 = (v4879 * v4875)
   t16 = (v4890 >> 0x3c)
   t17 = (v4899 >> 0x20)
   t18 = (v4901 >> (zext<64>(extract<7:0>(v4892)) & 0x3f))
   t19 = (v4908 ^ v4886)
   t20 = (v4923 * v4875)
   t21 = (v4936 ^ v4934)
   t22 = (v4938 * v4934)
   t23 = (v4949 >> 0x3c)
   t24 = (v4958 >> 0x20)
   t25 = (v4960 >> (zext<64>(extract<7:0>(v4951)) & 0x3f))
   t26 = (v4967 ^ v4945)
   t27 = (v4974 * v4934)
   t28 = (v4930 ^ v4981)
   t29 = (v5032 ^ v5025)
   t30 = concat(0x0, ((v5046 == 0) ? 0x1 : 0x0))
   t31 = (v5063 ^ v5061)
   t32 = (v5065 * v5061)
   t33 = (v5076 >> 0x3c)
   t34 = (v5085 >> 0x20)
   t35 = (v5087 >> (zext<64>(extract<7:0>(v5078)) & 0x3f))
   t36 = (v5094 ^ v5072)
   t37 = (v5101 * v5061)
   t38 = (v5108 ^ v4981)
   t39 = (v5119 ^ v5112)
   t40 = concat(0x0, ((v5133 == 0) ? 0x1 : 0x0))
   t41 = (v5150 ^ v5148)
   t42 = (v5154 * v5148)
   t43 = (v5165 >> 0x3c)
   t44 = (v5174 >> 0x20)
   t45 = (v5176 >> (zext<64>(extract<7:0>(v5167)) & 0x3f))
   t46 = (v5183 ^ v5161)
   t47 = (v5190 * v5148)
   t48 = (v5197 ^ v4981)
   t49 = (v5208 ^ v5201)
   t50 = concat(0x0, ((v5222 == 0) ? 0x1 : 0x0))
   t51 = (v5128 | v5041)
   t52 = (v5237 | v5217)
   t53 = concat(0x0, ((v5249 == 1) ? 0x1 : 0x0))
   t54 = (v5277 ^ v5275)
   t55 = (v5279 * v5275)
   t56 = (v5290 >> 0x3c)
   t57 = (v5299 >> 0x20)
   t58 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
   t59 = (v5308 ^ v5286)
   t60 = (v5315 * v5275)
   t61 = (v5322 ^ v4981)
   t62 = (v5344 - v5006)
   t63 = (v5373 + v5365)
   t64 = (v5709 ^ v5705)
   t65 = (v5711 * v5705)
   t66 = (v5722 >> 0x3c)
   t67 = (v5731 >> 0x20)
   t68 = (v5733 >> (zext<64>(extract<7:0>(v5724)) & 0x3f))
   t69 = (v5740 ^ v5718)
   t70 = (v5747 * v5705)
   t71 = (v5760 ^ v5758)
   t72 = (v5762 * v5758)
   t73 = (v5773 >> 0x3c)
   t74 = (v5782 >> 0x20)
   t75 = (v5784 >> (zext<64>(extract<7:0>(v5775)) & 0x3f))
   t76 = (v5791 ^ v5769)
   t77 = (v5798 * v5758)
   t78 = (v5805 ^ v5754)
   t79 = (v5816 ^ v5809)
   t80 = (v5827 ^ v5825)
   t81 = (v5829 * v5825)
   t82 = (v5840 >> 0x3c)
   t83 = (v5849 >> 0x20)
   t84 = (v5851 >> (zext<64>(extract<7:0>(v5842)) & 0x3f))
   t85 = (v5858 ^ v5836)
   t86 = (v5865 * v5825)
   t87 = (v5872 ^ v5754)
   t88 = (v5707 ^ v5883)
   t89 = (v5885 * v5883)
   t90 = (v5896 >> 0x3c)
   t91 = (v5905 >> 0x20)
   t92 = (v5907 >> (zext<64>(extract<7:0>(v5898)) & 0x3f))
   t93 = (v5921 ^ v5876)
   t94 = (v5923 | v5818)
   t95 = (v5914 ^ v5892)
   t96 = (v5937 * v5883)
   t97 = (v5944 ^ v5754)
   t98 = (v5955 ^ v5948)
   t99 = (v5957 | v5930)
  t100 = concat(extract<63:8>(v5964), ((v5969 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v5981)
  t102 = (v6822 - v6809)
  t103 = (v6983 - v6975)
  t104 = (v7082 + v2844)
  t105 = (v7097 - v7089)
  t106 = (v7099 + v7107)
  t107 = (v7123 - v7089)
  t108 = (v7133 + v7107)
  t109 = (v7160 - v7089)
  t110 = (v7162 + v7151)
  t111 = (v7182 - v7178)
  t112 = (v7198 + v7190)
  t113 = (v7216 - v7089)
  t114 = (v7228 - v7178)
  t115 = (v7252 + v7244)
  t116 = (v7109 - v7262)
  t117 = (v7262 + v7089)
  t118 = (v7324 + v7316)
  t119 = (v7374 - v7376)
  t120 = (v7503 | v5048)
  t121 = (v7512 | v7505)
  t122 = (v7514 | v2906)
  t123 = (v7546 * v7528)
  t124 = (v7552 + v7548)
  t125 = (v7554 * v3089)
  t126 = (v7925 - v7873)
  t127 = (v7987 ^ v3143)
  t128 = (v8008 * v7995)
  t129 = (v7995 - v7943)
  t130 = (v8010 - v7943)
  t131 = (v8014 - v8004)
  t132 = (v8022 - v8004)
  t133 = (v8062 - v8054)
  t134 = (v8266 ^ v8274)
  t135 = (v8283 - v8276)
  t136 = (v8317 * v7528)
  t137 = (v8323 + v8319)
  t138 = (v8375 - v8368)
  t139 = (v8385 + v8377)
  t140 = (v8401 - v8395)
  t141 = (v8417 + v8409)
  t142 = (v8387 - v8395)
  t143 = (v8395 + v8368)
  t144 = (v8469 + v8461)
  t145 = (v8313 + v8276)
  t146 = (v8506 - v8276)
  t147 = -(v8531)
  t148 = (v8553 - v8531)
  t149 = (v8555 - v8549)
  t150 = (v8325 * v2844)
  t151 = (v8531 + v8549)
  t152 = (v8830 - v8531)
  t153 = (v8837 + v8847)
  t154 = (v8854 - v8549)
  t155 = (v8878 - v8870)
  t156 = (v8960 + v2844)
  t157 = (v8962 + v8953)
  t158 = (v9055 + v5326)
  t159 = (v9532 * v9530)
  t160 = (v9538 >> 0x20)
  t161 = (v9547 >> 0x3c)
  t162 = (v9540 >> (zext<64>(extract<7:0>(v9549)) & 0x3f))
  t163 = (v9556 ^ v9534)
  t164 = (v9565 * v9530)
  t165 = (v9572 ^ v9526)
  t166 = (v9597 * v9576)
  t167 = -(v9599)
  t168 = (v9615 * v9576)
  t169 = (v9621 ^ v9526)
  t170 = (v9623 ^ v9617)
  t171 = (v9637 * v9576)
  t172 = (v9643 - v9639)
  t173 = extract<63:56>(v2048)
  t174 = extract<55:48>(v2048)
  t175 = extract<47:40>(v2048)
  t176 = extract<39:32>(v2048)
  t177 = extract<31:24>(v2048)
  t178 = extract<23:16>(v2048)
  t179 = extract<15:8>(v2048)
  t180 = extract<63:56>(v2050)
  t181 = extract<55:48>(v2050)
  t182 = extract<47:40>(v2050)
  t183 = extract<39:32>(v2050)
  t184 = extract<31:24>(v2050)
  t185 = extract<23:16>(v2050)
  t186 = extract<15:8>(v2050)
  t187 = extract<63:56>(v2054)
  t188 = extract<55:48>(v2054)
  t189 = extract<47:40>(v2054)
  t190 = extract<39:32>(v2054)
  t191 = extract<31:24>(v2054)
  t192 = extract<23:16>(v2054)
  t193 = extract<15:8>(v2054)
  t194 = extract<63:56>(v2058)
  t195 = extract<55:48>(v2058)
  t196 = extract<47:40>(v2058)
  t197 = extract<39:32>(v2058)
  t198 = extract<31:24>(v2058)
  t199 = extract<23:16>(v2058)
  t200 = extract<15:8>(v2058)
  t201 = extract<63:56>(v2056)
  t202 = extract<55:48>(v2056)
  t203 = extract<47:40>(v2056)
  t204 = extract<39:32>(v2056)
  t205 = extract<31:24>(v2056)
  t206 = extract<23:16>(v2056)
  t207 = extract<15:8>(v2056)
  t208 = extract<63:56>(v2051)
  t209 = extract<55:48>(v2051)
  t210 = extract<47:40>(v2051)
  t211 = extract<39:32>(v2051)
  t212 = extract<31:24>(v2051)
  t213 = extract<23:16>(v2051)
  t214 = extract<15:8>(v2051)
  t215 = extract<63:56>(v2053)
  t216 = extract<55:48>(v2053)
  t217 = extract<47:40>(v2053)
  t218 = extract<39:32>(v2053)
  t219 = extract<31:24>(v2053)
  t220 = extract<23:16>(v2053)
  t221 = extract<15:8>(v2053)
  t222 = extract<63:56>(v2055)
  t223 = extract<55:48>(v2055)
  t224 = extract<47:40>(v2055)
  t225 = extract<39:32>(v2055)
  t226 = extract<31:24>(v2055)
  t227 = extract<23:16>(v2055)
  t228 = extract<15:8>(v2055)
  t229 = extract<63:56>(v2057)
  t230 = extract<55:48>(v2057)
  t231 = extract<47:40>(v2057)
  t232 = extract<39:32>(v2057)
  t233 = extract<31:24>(v2057)
  t234 = extract<23:16>(v2057)
  t235 = extract<15:8>(v2057)
  t236 = extract<63:56>(v2403)
  t237 = extract<55:48>(v2403)
  t238 = extract<47:40>(v2403)
  t239 = extract<39:32>(v2403)
  t240 = extract<31:24>(v2403)
  t241 = extract<23:16>(v2403)
  t242 = extract<15:8>(v2403)
  t243 = extract<63:56>(v2059)
  t244 = extract<55:48>(v2059)
  t245 = extract<47:40>(v2059)
  t246 = extract<39:32>(v2059)
  t247 = extract<31:24>(v2059)
  t248 = extract<23:16>(v2059)
  t249 = extract<15:8>(v2059)
  t250 = extract<63:56>(v2049)
  t251 = extract<55:48>(v2049)
  t252 = extract<47:40>(v2049)
  t253 = extract<39:32>(v2049)
  t254 = extract<31:24>(v2049)
  t255 = extract<23:16>(v2049)
  t256 = extract<15:8>(v2049)
  t257 = extract<63:56>(v2844)
  t258 = extract<55:48>(v2844)
  t259 = extract<47:40>(v2844)
  t260 = extract<39:32>(v2844)
  t261 = extract<31:24>(v2844)
  t262 = extract<23:16>(v2844)
  t263 = extract<15:8>(v2844)
  t264 = extract<63:56>(v3037)
  t265 = extract<55:48>(v3037)
  t266 = extract<47:40>(v3037)
  t267 = extract<39:32>(v3037)
  t268 = extract<31:24>(v3037)
  t269 = extract<23:16>(v3037)
  t270 = extract<15:8>(v3037)
  t271 = extract<63:56>(v3050)
  t272 = extract<55:48>(v3050)
  t273 = extract<47:40>(v3050)
  t274 = extract<39:32>(v3050)
  t275 = extract<31:24>(v3050)
  t276 = extract<23:16>(v3050)
  t277 = extract<15:8>(v3050)
  t278 = extract<63:56>(v3063)
  t279 = extract<55:48>(v3063)
  t280 = extract<47:40>(v3063)
  t281 = extract<39:32>(v3063)
  t282 = extract<31:24>(v3063)
  t283 = extract<23:16>(v3063)
  t284 = extract<15:8>(v3063)
  t285 = extract<63:56>(v3076)
  t286 = extract<55:48>(v3076)
  t287 = extract<47:40>(v3076)
  t288 = extract<39:32>(v3076)
  t289 = extract<31:24>(v3076)
  t290 = extract<23:16>(v3076)
  t291 = extract<15:8>(v3076)
  t292 = extract<63:56>(v3104)
  t293 = extract<55:48>(v3104)
  t294 = extract<47:40>(v3104)
  t295 = extract<39:32>(v3104)
  t296 = extract<31:24>(v3104)
  t297 = extract<23:16>(v3104)
  t298 = extract<15:8>(v3104)
  t299 = extract<63:56>(v3130)
  t300 = extract<55:48>(v3130)
  t301 = extract<47:40>(v3130)
  t302 = extract<39:32>(v3130)
  t303 = extract<31:24>(v3130)
  t304 = extract<23:16>(v3130)
  t305 = extract<15:8>(v3130)
  t306 = extract<63:56>(v3143)
  t307 = extract<55:48>(v3143)
  t308 = extract<47:40>(v3143)
  t309 = extract<39:32>(v3143)
  t310 = extract<31:24>(v3143)
  t311 = extract<23:16>(v3143)
  t312 = extract<15:8>(v3143)
  t313 = extract<63:56>(v3156)
  t314 = extract<55:48>(v3156)
  t315 = extract<47:40>(v3156)
  t316 = extract<39:32>(v3156)
  t317 = extract<31:24>(v3156)
  t318 = extract<23:16>(v3156)
  t319 = extract<15:8>(v3156)
  t320 = extract<63:56>(v3169)
  t321 = extract<55:48>(v3169)
  t322 = extract<47:40>(v3169)
  t323 = extract<39:32>(v3169)
  t324 = extract<31:24>(v3169)
  t325 = extract<23:16>(v3169)
  t326 = extract<15:8>(v3169)
  t327 = extract<63:56>(v3182)
  t328 = extract<55:48>(v3182)
  t329 = extract<47:40>(v3182)
  t330 = extract<39:32>(v3182)
  t331 = extract<31:24>(v3182)
  t332 = extract<23:16>(v3182)
  t333 = extract<15:8>(v3182)
  t334 = extract<63:56>(v3639)
  t335 = extract<55:48>(v3639)
  t336 = extract<47:40>(v3639)
  t337 = extract<39:32>(v3639)
  t338 = extract<31:24>(v3639)
  t339 = extract<23:16>(v3639)
  t340 = extract<15:8>(v3639)
  t341 = extract<63:56>(v3749)
  t342 = extract<55:48>(v3749)
  t343 = extract<47:40>(v3749)
  t344 = extract<39:32>(v3749)
  t345 = extract<31:24>(v3749)
  t346 = extract<23:16>(v3749)
  t347 = extract<15:8>(v3749)
  t348 = extract<63:56>(v5326)
  t349 = extract<55:48>(v5326)
  t350 = extract<47:40>(v5326)
  t351 = extract<39:32>(v5326)
  t352 = extract<31:24>(v5326)
  t353 = extract<23:16>(v5326)
  t354 = extract<15:8>(v5326)
  t355 = ((v5969 == 1) ? 0x1 : 0x0)
  t356 = zext<?>(v5980)
  t357 = extract<63:56>(v7340)
  t358 = extract<55:48>(v7340)
  t359 = extract<47:40>(v7340)
  t360 = extract<39:32>(v7340)
  t361 = extract<31:24>(v7340)
  t362 = extract<23:16>(v7340)
  t363 = extract<15:8>(v7340)
  t364 = extract<63:56>(v7528)
  t365 = extract<55:48>(v7528)
  t366 = extract<47:40>(v7528)
  t367 = extract<39:32>(v7528)
  t368 = extract<31:24>(v7528)
  t369 = extract<23:16>(v7528)
  t370 = extract<15:8>(v7528)
  t371 = extract<63:56>(v7562)
  t372 = extract<55:48>(v7562)
  t373 = extract<47:40>(v7562)
  t374 = extract<39:32>(v7562)
  t375 = extract<31:24>(v7562)
  t376 = extract<23:16>(v7562)
  t377 = extract<15:8>(v7562)
  t378 = extract<63:56>(v7674)
  t379 = extract<55:48>(v7674)
  t380 = extract<47:40>(v7674)
  t381 = extract<39:32>(v7674)
  t382 = extract<31:24>(v7674)
  t383 = extract<23:16>(v7674)
  t384 = extract<15:8>(v7674)
  t385 = extract<63:56>(v8487)
  t386 = extract<55:48>(v8487)
  t387 = extract<47:40>(v8487)
  t388 = extract<39:32>(v8487)
  t389 = extract<31:24>(v8487)
  t390 = extract<23:16>(v8487)
  t391 = extract<15:8>(v8487)
  t392 = extract<63:56>(v8508)
  t393 = extract<55:48>(v8508)
  t394 = extract<47:40>(v8508)
  t395 = extract<39:32>(v8508)
  t396 = extract<31:24>(v8508)
  t397 = extract<23:16>(v8508)
  t398 = extract<15:8>(v8508)
  t399 = extract<63:56>(v8707)
  t400 = extract<55:48>(v8707)
  t401 = extract<47:40>(v8707)
  t402 = extract<39:32>(v8707)
  t403 = extract<31:24>(v8707)
  t404 = extract<23:16>(v8707)
  t405 = extract<15:8>(v8707)
  t406 = extract<63:56>(v8733)
  t407 = extract<55:48>(v8733)
  t408 = extract<47:40>(v8733)
  t409 = extract<39:32>(v8733)
  t410 = extract<31:24>(v8733)
  t411 = extract<23:16>(v8733)
  t412 = extract<15:8>(v8733)
  t413 = extract<63:56>(v8772)
  t414 = extract<55:48>(v8772)
  t415 = extract<47:40>(v8772)
  t416 = extract<39:32>(v8772)
  t417 = extract<31:24>(v8772)
  t418 = extract<23:16>(v8772)
  t419 = extract<15:8>(v8772)
  t420 = extract<63:56>(v8575)
  t421 = extract<55:48>(v8575)
  t422 = extract<47:40>(v8575)
  t423 = extract<39:32>(v8575)
  t424 = extract<31:24>(v8575)
  t425 = extract<23:16>(v8575)
  t426 = extract<15:8>(v8575)
  t427 = extract<63:56>(v8479)
  t428 = extract<55:48>(v8479)
  t429 = extract<47:40>(v8479)
  t430 = extract<39:32>(v8479)
  t431 = extract<31:24>(v8479)
  t432 = extract<23:16>(v8479)
  t433 = extract<15:8>(v8479)
  t434 = extract<63:56>(v8932)
  t435 = extract<55:48>(v8932)
  t436 = extract<47:40>(v8932)
  t437 = extract<39:32>(v8932)
  t438 = extract<31:24>(v8932)
  t439 = extract<23:16>(v8932)
  t440 = extract<15:8>(v8932)
  t441 = extract<63:56>(v9135)
  t442 = extract<55:48>(v9135)
  t443 = extract<47:40>(v9135)
  t444 = extract<39:32>(v9135)
  t445 = extract<31:24>(v9135)
  t446 = extract<23:16>(v9135)
  t447 = extract<15:8>(v9135)
  t448 = extract<63:56>(v9412)
  t449 = extract<55:48>(v9412)
  t450 = extract<47:40>(v9412)
  t451 = extract<39:32>(v9412)
  t452 = extract<31:24>(v9412)
  t453 = extract<23:16>(v9412)
  t454 = extract<15:8>(v9412)
  t455 = extract<63:56>(v9444)
  t456 = extract<55:48>(v9444)
  t457 = extract<47:40>(v9444)
  t458 = extract<39:32>(v9444)
  t459 = extract<31:24>(v9444)
  t460 = extract<23:16>(v9444)
  t461 = extract<15:8>(v9444)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142b373cd: mov rax, qword ptr [r12]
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

    // 0x141d53556: add rsi, r11
    rsi = t5;

    // 0x141d53559: mov rdi, r11
    rdi = v2844;

    // 0x141d53563: add rsi, rdx
    rsi = v3008;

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

    // 0x141d5366a: mov rcx, r13
    rcx = v2857;

    // 0x141d5366d: sub rcx, rbx
    rcx = t6;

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

    // 0x141d536e2: add rsi, r14
    rsi = v3437;

    // 0x141d53706: mov r8, r13
    r8 = v2857;

    // 0x141d53717: mov rsi, rax
    rsi = v3403;

    // 0x141d53721: add rdx, r11
    rdx = v3509;

    // 0x141d53752: mov r14, qword ptr [rbp - 0x18]
    r14 = v2966;

    // 0x141d53756: imul r11, r14
    r11 = v3577;

    // 0x141d5375a: sub r10, rax
    r10 = t7;

    // 0x141d5375d: sub r10, r11
    r10 = t8;

    // 0x141d5376a: add r9, r10
    r9 = t9;

    // 0x141d5376d: add rax, rdi
    rax = t10;

    // 0x141d53770: add rax, r11
    rax = t11;

    // 0x141d53773: mov r10, qword ptr [rbp - 8]
    r10 = v2936;

    // 0x141d5377b: add rax, r9
    rax = v3625;

    // 0x141d537af: imul rcx, r14
    rcx = v3686;

    // 0x141d537d3: mov rax, qword ptr [rbp - 0x30]
    rax = v3143;

    // 0x141d537d7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3076;

    // 0x141d537de: sub rax, rdi
    rax = t12;

    // 0x141d537e1: imul rax, r14
    rax = v3737;

    // 0x141d537e5: add rax, rdi
    rax = t13;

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

    // 0x141d5386b: imul r11, r14
    r11 = v3918;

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

    // 0x141d53a0f: xor rsi, r11
    rsi = v4401;

    // 0x141d53a16: mov rcx, rsi
    rcx = v4412;

    // 0x141d53a1d: mov r8, rsi
    r8 = v4412;

    // 0x141d53a34: mov r14, rax
    r14 = v4399;

    // 0x141d53a37: xor r14, rbx
    r14 = v4448;

    // 0x141d53a3e: mov rcx, r14
    rcx = v4459;

    // 0x141d53a45: mov rsi, r14
    rsi = v4459;

    // 0x141d53a67: mov rbx, rax
    rbx = v4399;

    // 0x141d53a6a: mov rdx, rax
    rdx = v4399;

    // 0x141d53a6d: xor rbx, r11
    rbx = v4510;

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

    // 0x141d53ae0: imul r8, rax
    r8 = v4642;

    // 0x141d53af4: mov r14, rdx
    r14 = v4514;

    // 0x141d53afe: xor r14, r11
    r14 = v4663;

    // 0x141d53b05: mov rcx, r14
    rcx = v4685;

    // 0x141d53b0c: mov r15, r14
    r15 = v4685;

    // 0x141d53b1d: mov rcx, r10
    rcx = v4620;

    // 0x141d53b57: mov r11, rdx
    r11 = v4514;

    // 0x141d53b5a: xor r11, r10
    r11 = v4785;

    // 0x141d53b61: mov rcx, r11
    rcx = v4796;

    // 0x141d53b68: mov rbx, r11
    rbx = v4796;

    // 0x141d53b7c: add r8, r9
    r8 = v4650;

    // 0x141d53b93: mov rax, rcx
    rax = v4869;

    // 0x141d53ba0: mov r10, rdi
    r10 = v3735;

    // 0x141d53ba3: xor r10, r9
    r10 = t14;

    // 0x141d53ba6: imul r10, r9
    r10 = t15;

    // 0x141d53baa: mov rcx, r10
    rcx = v4886;

    // 0x141d53bad: shr rcx, 0x3c
    rcx = t16;

    // 0x141d53bb1: mov r11, r10
    r11 = v4886;

    // 0x141d53bb4: shr r11, 0x20
    r11 = t17;

    // 0x141d53bb8: shr r11, cl
    r11 = t18;

    // 0x141d53bbb: add rax, r8
    rax = v4843;

    // 0x141d53bbe: xor r11, r10
    r11 = t19;

    // 0x141d53bc1: imul r11, r9
    r11 = t20;

    // 0x141d53bcf: mov r10, rdi
    r10 = v3735;

    // 0x141d53bd2: xor r10, r8
    r10 = t21;

    // 0x141d53bd5: imul r10, r8
    r10 = t22;

    // 0x141d53bd9: mov rcx, r10
    rcx = v4945;

    // 0x141d53bdc: shr rcx, 0x3c
    rcx = t23;

    // 0x141d53be0: mov r9, r10
    r9 = v4945;

    // 0x141d53be3: shr r9, 0x20
    r9 = t24;

    // 0x141d53be7: shr r9, cl
    r9 = t25;

    // 0x141d53bea: xor r9, r10
    r9 = t26;

    // 0x141d53bed: imul r9, r8
    r9 = t27;

    // 0x141d53bf1: mov rsi, qword ptr [rbp - 8]
    rsi = v2936;

    // 0x141d53c07: mov r13, rax
    r13 = v4915;

    // 0x141d53c15: xor r11, r9
    r11 = t28;

    // 0x141d53c24: xor r10, r11
    r10 = t29;

    // 0x141d53c27: setne al
    rax = t30;

    // 0x141d53c3b: mov rbx, rdi
    rbx = v3735;

    // 0x141d53c3e: xor rbx, r11
    rbx = t31;

    // 0x141d53c41: imul rbx, r11
    rbx = t32;

    // 0x141d53c45: mov rcx, rbx
    rcx = v5072;

    // 0x141d53c48: shr rcx, 0x3c
    rcx = t33;

    // 0x141d53c4c: mov r14, rbx
    r14 = v5072;

    // 0x141d53c4f: shr r14, 0x20
    r14 = t34;

    // 0x141d53c53: shr r14, cl
    r14 = t35;

    // 0x141d53c56: xor r14, rbx
    r14 = t36;

    // 0x141d53c59: imul r14, r11
    r14 = t37;

    // 0x141d53c5d: xor r14, r9
    r14 = t38;

    // 0x141d53c6c: xor r11, r14
    r11 = t39;

    // 0x141d53c6f: setne al
    rax = t40;

    // 0x141d53c80: mov r14, rdi
    r14 = v3735;

    // 0x141d53c83: mov rdx, rdi
    rdx = v3735;

    // 0x141d53c86: xor r14, rbx
    r14 = t41;

    // 0x141d53c89: imul r14, rbx
    r14 = t42;

    // 0x141d53c8d: mov rcx, r14
    rcx = v5161;

    // 0x141d53c90: shr rcx, 0x3c
    rcx = t43;

    // 0x141d53c94: mov r15, r14
    r15 = v5161;

    // 0x141d53c97: shr r15, 0x20
    r15 = t44;

    // 0x141d53c9b: shr r15, cl
    r15 = t45;

    // 0x141d53c9e: xor r15, r14
    r15 = t46;

    // 0x141d53ca1: imul r15, rbx
    r15 = t47;

    // 0x141d53ca5: xor r15, r9
    r15 = t48;

    // 0x141d53cb4: xor rcx, r15
    rcx = t49;

    // 0x141d53cb7: setne al
    rax = t50;

    // 0x141d53cc1: or r11, r10
    r11 = t51;

    // 0x141d53cc4: or r11, rcx
    r11 = t52;

    // 0x141d53ccc: sete al
    rax = t53;

    // 0x141d53cd1: mov rsi, rax
    rsi = v5255;

    // 0x141d53ce2: mov r10, rdx
    r10 = v5152;

    // 0x141d53ce5: xor r10, rdi
    r10 = t54;

    // 0x141d53ce8: imul r10, rdi
    r10 = t55;

    // 0x141d53cec: mov rcx, r10
    rcx = v5286;

    // 0x141d53cef: shr rcx, 0x3c
    rcx = t56;

    // 0x141d53cf3: mov rax, r10
    rax = v5286;

    // 0x141d53cf6: shr rax, 0x20
    rax = t57;

    // 0x141d53cfa: shr rax, cl
    rax = t58;

    // 0x141d53cfd: xor rax, r10
    rax = t59;

    // 0x141d53d00: imul rax, rdi
    rax = t60;

    // 0x141d53d04: xor rax, r9
    rax = t61;

    // 0x141d53d0e: mov rcx, rax
    rcx = v5326;

    // 0x141d53d15: sub rcx, r13
    rcx = t62;

    // 0x141d53d18: sub rcx, r8
    rcx = v5357;

    // 0x141d53d25: add rdi, rcx
    rdi = t63;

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

    // 0x141d53da9: shr r14, cl
    r14 = v5520;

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

    // 0x141d53e50: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3169;

    // 0x141d53e57: mov r12, rdx
    r12 = v5707;

    // 0x141d53e5a: xor r12, r15
    r12 = t64;

    // 0x141d53e5d: imul r12, r15
    r12 = t65;

    // 0x141d53e61: mov rcx, r12
    rcx = v5718;

    // 0x141d53e64: shr rcx, 0x3c
    rcx = t66;

    // 0x141d53e68: mov r14, r12
    r14 = v5718;

    // 0x141d53e6b: shr r14, 0x20
    r14 = t67;

    // 0x141d53e6f: shr r14, cl
    r14 = t68;

    // 0x141d53e72: xor r14, r12
    r14 = t69;

    // 0x141d53e75: imul r14, r15
    r14 = t70;

    // 0x141d53e83: mov r12, rdx
    r12 = v5707;

    // 0x141d53e86: xor r12, r15
    r12 = t71;

    // 0x141d53e89: imul r12, r15
    r12 = t72;

    // 0x141d53e8d: mov rcx, r12
    rcx = v5769;

    // 0x141d53e90: shr rcx, 0x3c
    rcx = t73;

    // 0x141d53e94: mov r13, r12
    r13 = v5769;

    // 0x141d53e97: shr r13, 0x20
    r13 = t74;

    // 0x141d53e9b: shr r13, cl
    r13 = t75;

    // 0x141d53e9e: xor r13, r12
    r13 = t76;

    // 0x141d53ea1: imul r13, r15
    r13 = t77;

    // 0x141d53ea5: xor r13, r14
    r13 = t78;

    // 0x141d53eb2: xor r15, r13
    r15 = t79;

    // 0x141d53ebf: mov rax, rdx
    rax = v5707;

    // 0x141d53ec2: xor rax, r13
    rax = t80;

    // 0x141d53ec5: imul rax, r13
    rax = t81;

    // 0x141d53ec9: mov rcx, rax
    rcx = v5836;

    // 0x141d53ecc: shr rcx, 0x3c
    rcx = t82;

    // 0x141d53ed0: mov r12, rax
    r12 = v5836;

    // 0x141d53ed3: shr r12, 0x20
    r12 = t83;

    // 0x141d53ed7: shr r12, cl
    r12 = t84;

    // 0x141d53eda: xor r12, rax
    r12 = t85;

    // 0x141d53edd: imul r12, r13
    r12 = t86;

    // 0x141d53ee1: xor r12, r14
    r12 = t87;

    // 0x141d53eee: xor rdx, rsi
    rdx = t88;

    // 0x141d53ef1: imul rdx, rsi
    rdx = t89;

    // 0x141d53ef5: mov rcx, rdx
    rcx = v5892;

    // 0x141d53ef8: shr rcx, 0x3c
    rcx = t90;

    // 0x141d53efc: mov r13, rdx
    r13 = v5892;

    // 0x141d53eff: shr r13, 0x20
    r13 = t91;

    // 0x141d53f03: shr r13, cl
    r13 = t92;

    // 0x141d53f10: xor rcx, r12
    rcx = t93;

    // 0x141d53f13: or rcx, r15
    rcx = t94;

    // 0x141d53f16: xor r13, rdx
    r13 = t95;

    // 0x141d53f19: imul r13, rsi
    r13 = t96;

    // 0x141d53f1d: xor r13, r14
    r13 = t97;

    // 0x141d53f2a: xor rax, r13
    rax = t98;

    // 0x141d53f2d: or rax, rcx
    rax = t99;

    // 0x141d53f30: sete al
    rax = t100;

    // 0x141d53f33: or al, bl
    rax = t100;

    // 0x141d53f35: movzx eax, al
    rax = t101;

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

    // 0x141d53f80: sub rax, r8
    rax = v6075;

    // 0x141d53f83: sub rax, rdi
    rax = v6083;

    // 0x141d53f86: sub rax, r11
    rax = v6091;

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
    rdx = t102;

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

    // 0x141d541d2: imul rbx, r8
    rbx = v6896;

    // 0x141d541ee: mov r10, rax
    r10 = v6866;

    // 0x141d54207: add rbx, r9
    rbx = v6904;

    // 0x141d5420a: mov rax, rsi
    rax = v6847;

    // 0x141d5420d: sub rax, rbx
    rax = t103;

    // 0x141d54210: mov r9, qword ptr [rbp - 8]
    r9 = v5255;

    // 0x141d54214: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5008;

    // 0x141d54218: or r9, rsi
    r9 = v6995;

    // 0x141d54226: add rcx, r13
    rcx = v7015;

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
    rcx = t104;

    // 0x141d54260: mov r11, qword ptr [rbp - 0x70]
    r11 = v3050;

    // 0x141d54264: sub r11, rcx
    r11 = t105;

    // 0x141d54271: add r11, r12
    r11 = t106;

    // 0x141d54274: mov rbx, rdx
    rbx = v6849;

    // 0x141d5427b: mov r9, qword ptr [rbp - 0x30]
    r9 = v3143;

    // 0x141d5427f: sub r9, rcx
    r9 = t107;

    // 0x141d54282: sub r9, rbx
    r9 = v7125;

    // 0x141d54285: add r9, r12
    r9 = t108;

    // 0x141d54295: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3403;

    // 0x141d5429c: mov rax, rdx
    rax = v7158;

    // 0x141d5429f: sub rax, rcx
    rax = t109;

    // 0x141d542a2: add rax, r12
    rax = t110;

    // 0x141d542a5: imul r9, r8
    r9 = v7141;

    // 0x141d542a9: sub rax, rbx
    rax = v7170;

    // 0x141d542ac: sub rax, r9
    rax = t111;

    // 0x141d542b9: add r13, rax
    r13 = t112;

    // 0x141d542c0: mov r10, rsi
    r10 = v6995;

    // 0x141d542d1: sub rax, rcx
    rax = t113;

    // 0x141d542d4: sub rax, rbx
    rax = v7220;

    // 0x141d542d7: sub rax, r9
    rax = t114;

    // 0x141d542da: sub rax, r13
    rax = v7236;

    // 0x141d542e7: add r12, rax
    r12 = t115;

    // 0x141d542ea: add r9, rbx
    r9 = v7178;

    // 0x141d542ed: sub r11, r9
    r11 = t116;

    // 0x141d542f0: add r9, rcx
    r9 = t117;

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
    rax = t118;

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
    rdx = t119;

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
    rcx = v7402;

    // 0x141d54388: mov rax, rdx
    rax = v7378;

    // 0x141d5438f: add rax, r12
    rax = v7376;

    // 0x141d54399: mov rax, qword ptr [rbp - 0x140]
    rax = v5224;

    // 0x141d543a0: or rax, qword ptr [rbp - 0x148]
    rax = t120;

    // 0x141d543a7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5135;

    // 0x141d543ab: or rcx, rax
    rcx = t121;

    // 0x141d543ae: or rcx, qword ptr [rbp - 0x1a0]
    rcx = t122;

    // 0x141d543b5: or rcx, r8
    rcx = v7521;

    // 0x141d543c6: imul rax, rcx
    rax = t123;

    // 0x141d543d4: add rcx, rax
    rcx = t124;

    // 0x141d543d7: imul rcx, qword ptr [rbp - 0xe8]
    rcx = t125;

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
    rcx = t126;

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
    r10 = t127;

    // 0x141d54535: mov r11, qword ptr [rbp - 0x108]
    r11 = v6864;

    // 0x141d5453c: imul r15, r11
    r15 = v7966;

    // 0x141d5454a: imul rdi, r10
    rdi = t128;

    // 0x141d5454e: sub r10, rsi
    r10 = t129;

    // 0x141d54551: sub rdi, rsi
    rdi = t130;

    // 0x141d54557: sub r10, r15
    r10 = t131;

    // 0x141d5455a: sub rdi, r15
    rdi = t132;

    // 0x141d5455d: add r15, rax
    r15 = v8004;

    // 0x141d54560: mov rax, rcx
    rax = v7927;

    // 0x141d54563: sub rax, r15
    rax = t133;

    // 0x141d5456b: add rsi, r10
    rsi = v8072;

    // 0x141d5456e: sub rdi, r10
    rdi = v8046;

    // 0x141d54571: sub rax, r10
    rax = v8064;

    // 0x141d54579: add rsi, rdi
    rsi = v8100;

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

    // 0x141d545d0: imul rsi, r11
    rsi = v8192;

    // 0x141d545d7: mov rax, rcx
    rax = v8202;

    // 0x141d545e1: add rax, rdx
    rax = v8214;

    // 0x141d54602: mov rax, qword ptr [rbp - 0xa8]
    rax = v3156;

    // 0x141d54609: xor rcx, rax
    rcx = t134;

    // 0x141d5460c: mov rdx, qword ptr [rbp - 0x1b0]
    rdx = v3130;

    // 0x141d54613: sub rdx, rcx
    rdx = t135;

    // 0x141d54616: mov rsi, r11
    rsi = v8002;

    // 0x141d54619: mov rbx, r11
    rbx = v8002;

    // 0x141d5461c: or rsi, rdi
    rsi = v8293;

    // 0x141d5461f: mov r15, rdi
    r15 = v8159;

    // 0x141d54622: or r13, rsi
    r13 = v8297;

    // 0x141d54625: imul r13, rdx
    r13 = v8285;

    // 0x141d54633: imul rdi, qword ptr [rbp - 0x18]
    rdi = t136;

    // 0x141d54642: add rdx, rdi
    rdx = t137;

    // 0x141d54645: mov rdi, qword ptr [rbp - 0x170]
    rdi = v4514;

    // 0x141d5464c: sub rax, rdi
    rax = v8274;

    // 0x141d54654: add rax, rdi
    rax = v8333;

    // 0x141d5466b: mov rax, qword ptr [rbp - 0xd0]
    rax = v3169;

    // 0x141d54672: sub rax, rdi
    rax = t138;

    // 0x141d5467f: add r10, rax
    r10 = t139;

    // 0x141d54682: imul rsi, r10
    rsi = v8387;

    // 0x141d54686: mov rax, qword ptr [rbp - 0x58]
    rax = v6921;

    // 0x141d5468d: sub rax, rsi
    rax = t140;

    // 0x141d5469a: add r8, rax
    r8 = t141;

    // 0x141d5469d: mov rax, qword ptr [rbp - 0x138]
    rax = v6997;

    // 0x141d546a8: sub r10, rsi
    r10 = t142;

    // 0x141d546ab: sub r10, r8
    r10 = v8433;

    // 0x141d546b2: add rsi, rdi
    rsi = t143;

    // 0x141d546b5: add rsi, r8
    rsi = v8453;

    // 0x141d546c2: add r8, rsi
    r8 = t144;

    // 0x141d546c5: add r8, r10
    r8 = v8471;

    // 0x141d546c8: add r13, rcx
    r13 = t145;

    // 0x141d546cf: mov r11, qword ptr [rbp - 0xb0]
    r11 = v3182;

    // 0x141d546d6: sub r11, rcx
    r11 = t146;

    // 0x141d546e4: add rcx, r11
    rcx = v8276;

    // 0x141d546e7: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7429;

    // 0x141d546eb: sub rsi, rcx
    rsi = t147;

    // 0x141d546ee: imul rsi, rbx
    rsi = v8541;

    // 0x141d546f2: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3076;

    // 0x141d546f9: sub r13, rcx
    r13 = t148;

    // 0x141d546fc: sub r13, rsi
    r13 = t149;

    // 0x141d54703: imul rdx, qword ptr [rbp - 0xa0]
    rdx = t150;

    // 0x141d5470b: lea rdi, [rcx + rsi]
    rdi = t151;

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
    r10 = t152;

    // 0x141d547e7: add r10, rax
    r10 = t153;

    // 0x141d547ea: sub r10, rsi
    r10 = t154;

    // 0x141d547ed: add rsi, r11
    rsi = v8549;

    // 0x141d547f0: mov rax, qword ptr [rbp - 0xb0]
    rax = v8508;

    // 0x141d547f7: sub rax, rsi
    rax = t155;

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
    rcx = t156;

    // 0x141d54843: add rcx, rax
    rcx = t157;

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
    rcx = t158;

    // 0x141d54903: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4377;

    // 0x141d54923: add rcx, rdx
    rcx = v9168;

    // 0x141d54926: imul rcx, qword ptr [rbp - 0xf8]
    rcx = v9170;

    // 0x141d54946: sub rdx, rsi
    rdx = v9182;

    // 0x141d5495b: sub rdx, rdi
    rdx = v9204;

    // 0x141d54970: sub rdx, r8
    rdx = v9226;

    // 0x141d54984: sub rdx, r9
    rdx = v9248;

    // 0x141d54998: add rax, r15
    rax = v9029;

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

    // 0x140428f04: mov rsp, r12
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

    // 0x14014ff78: mov rsi, r8
    rsi = v9398;

    // 0x14014ff7b: mov rax, rcx
    rax = v9392;

    // 0x14014ff88: mov r10, rsi
    r10 = v9526;

    // 0x14014ff8b: imul r10, r8
    r10 = t159;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9534;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t160;

    // 0x14014ff96: mov rcx, r10
    rcx = v9534;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t161;

    // 0x14014ff9d: shr rbx, cl
    rbx = t162;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9448;

    // 0x14014ffa3: xor rbx, r10
    rbx = t163;

    // 0x14014ffa6: imul rbx, r8
    rbx = t164;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t165;

    // 0x14014ffb1: or rax, r9
    rax = v9422;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t166;

    // 0x14014ffc9: neg rcx
    rcx = t167;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t168;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t169;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t170;

    // 0x14014fff8: imul rdx, rbx
    rdx = t171;

    // 0x140150003: sub r9, rdx
    r9 = t172;

    // 0x140150006: mov rdx, rax
    rdx = v9590;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t173;
    *(uint8_t*)0x7fff001fee4e = t174;
    *(uint8_t*)0x7fff001fee4d = t175;
    *(uint8_t*)0x7fff001fee4c = t176;
    *(uint8_t*)0x7fff001fee4b = t177;
    *(uint8_t*)0x7fff001fee4a = t178;
    *(uint8_t*)0x7fff001fee49 = t179;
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
    *(uint8_t*)0x7fff001fee77 = t180;
    *(uint8_t*)0x7fff001fee76 = t181;
    *(uint8_t*)0x7fff001fee75 = t182;
    *(uint8_t*)0x7fff001fee74 = t183;
    *(uint8_t*)0x7fff001fee73 = t184;
    *(uint8_t*)0x7fff001fee72 = t185;
    *(uint8_t*)0x7fff001fee71 = t186;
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
    *(uint8_t*)0x7fff001fee97 = t187;
    *(uint8_t*)0x7fff001fee96 = t188;
    *(uint8_t*)0x7fff001fee95 = t189;
    *(uint8_t*)0x7fff001fee94 = t190;
    *(uint8_t*)0x7fff001fee93 = t191;
    *(uint8_t*)0x7fff001fee92 = t192;
    *(uint8_t*)0x7fff001fee91 = t193;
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
    *(uint8_t*)0x7fff001feecf = t194;
    *(uint8_t*)0x7fff001feece = t195;
    *(uint8_t*)0x7fff001feecd = t196;
    *(uint8_t*)0x7fff001feecc = t197;
    *(uint8_t*)0x7fff001feecb = t198;
    *(uint8_t*)0x7fff001feeca = t199;
    *(uint8_t*)0x7fff001feec9 = t200;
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
    *(uint8_t*)0x7fff001fee27 = t201;
    *(uint8_t*)0x7fff001fee26 = t202;
    *(uint8_t*)0x7fff001fee25 = t203;
    *(uint8_t*)0x7fff001fee24 = t204;
    *(uint8_t*)0x7fff001fee23 = t205;
    *(uint8_t*)0x7fff001fee22 = t206;
    *(uint8_t*)0x7fff001fee21 = t207;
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
    *(uint8_t*)0x7fff001fef2f = t208;
    *(uint8_t*)0x7fff001fef2e = t209;
    *(uint8_t*)0x7fff001fef2d = t210;
    *(uint8_t*)0x7fff001fef2c = t211;
    *(uint8_t*)0x7fff001fef2b = t212;
    *(uint8_t*)0x7fff001fef2a = t213;
    *(uint8_t*)0x7fff001fef29 = t214;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t215;
    *(uint8_t*)0x7fff001fef3e = t216;
    *(uint8_t*)0x7fff001fef3d = t217;
    *(uint8_t*)0x7fff001fef3c = t218;
    *(uint8_t*)0x7fff001fef3b = t219;
    *(uint8_t*)0x7fff001fef3a = t220;
    *(uint8_t*)0x7fff001fef39 = t221;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t222;
    *(uint8_t*)0x7fff001fef46 = t223;
    *(uint8_t*)0x7fff001fef45 = t224;
    *(uint8_t*)0x7fff001fef44 = t225;
    *(uint8_t*)0x7fff001fef43 = t226;
    *(uint8_t*)0x7fff001fef42 = t227;
    *(uint8_t*)0x7fff001fef41 = t228;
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
    *(uint8_t*)0x7fff001fef67 = t229;
    *(uint8_t*)0x7fff001fef66 = t230;
    *(uint8_t*)0x7fff001fef65 = t231;
    *(uint8_t*)0x7fff001fef64 = t232;
    *(uint8_t*)0x7fff001fef63 = t233;
    *(uint8_t*)0x7fff001fef62 = t234;
    *(uint8_t*)0x7fff001fef61 = t235;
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
    *(uint8_t*)0x7fff001fef97 = t236;
    *(uint8_t*)0x7fff001fef96 = t237;
    *(uint8_t*)0x7fff001fef95 = t238;
    *(uint8_t*)0x7fff001fef94 = t239;
    *(uint8_t*)0x7fff001fef93 = t240;
    *(uint8_t*)0x7fff001fef92 = t241;
    *(uint8_t*)0x7fff001fef91 = t242;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t243;
    *(uint8_t*)0x7fff001fef9e = t244;
    *(uint8_t*)0x7fff001fef9d = t245;
    *(uint8_t*)0x7fff001fef9c = t246;
    *(uint8_t*)0x7fff001fef9b = t247;
    *(uint8_t*)0x7fff001fef9a = t248;
    *(uint8_t*)0x7fff001fef99 = t249;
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
    *(uint8_t*)0x7fff001fefb7 = t250;
    *(uint8_t*)0x7fff001fefb6 = t251;
    *(uint8_t*)0x7fff001fefb5 = t252;
    *(uint8_t*)0x7fff001fefb4 = t253;
    *(uint8_t*)0x7fff001fefb3 = t254;
    *(uint8_t*)0x7fff001fefb2 = t255;
    *(uint8_t*)0x7fff001fefb1 = t256;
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

    // 0x1403ec139: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142b373de: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142b373ec: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142b373fe: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x142b37410: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x142b37425: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141d5349f: push rbp
    *(uint8_t*)0x7fff001fee37 = t229;
    *(uint8_t*)0x7fff001fee36 = t230;
    *(uint8_t*)0x7fff001fee35 = t231;
    *(uint8_t*)0x7fff001fee34 = t232;
    *(uint8_t*)0x7fff001fee33 = t233;
    *(uint8_t*)0x7fff001fee32 = t234;
    *(uint8_t*)0x7fff001fee31 = t235;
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
    *(bytes<0>*)<sym> = 0xa8e4be096beb2b5d;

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
    *(bytes<0>*)<sym> = 0xa8e4be096beb2b5e;

    // 0x141d5351f: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2936;

    // 0x141d5352f: cmp r15, r8
    *(bytes<0>*)<sym> = 0x57abd315403eda;

    // 0x141d53535: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2966;

    // 0x141d53543: cmp r15, r8
    *(bytes<0>*)<sym> = 0x57abd315403ed9;

    // 0x141d5355c: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t257;
    *(uint8_t*)0x7fff001fed96 = t258;
    *(uint8_t*)0x7fff001fed95 = t259;
    *(uint8_t*)0x7fff001fed94 = t260;
    *(uint8_t*)0x7fff001fed93 = t261;
    *(uint8_t*)0x7fff001fed92 = t262;
    *(uint8_t*)0x7fff001fed91 = t263;
    *(uint64_t*)0x7fff001fed90 = v2844;

    // 0x141d5356b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t264;
    *(uint8_t*)0x7fff001fedae = t265;
    *(uint8_t*)0x7fff001fedad = t266;
    *(uint8_t*)0x7fff001fedac = t267;
    *(uint8_t*)0x7fff001fedab = t268;
    *(uint8_t*)0x7fff001fedaa = t269;
    *(uint8_t*)0x7fff001feda9 = t270;
    *(uint64_t*)0x7fff001feda8 = v3037;

    // 0x141d53577: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t271;
    *(uint8_t*)0x7fff001fedc6 = t272;
    *(uint8_t*)0x7fff001fedc5 = t273;
    *(uint8_t*)0x7fff001fedc4 = t274;
    *(uint8_t*)0x7fff001fedc3 = t275;
    *(uint8_t*)0x7fff001fedc2 = t276;
    *(uint8_t*)0x7fff001fedc1 = t277;
    *(uint64_t*)0x7fff001fedc0 = v3050;

    // 0x141d53580: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t278;
    *(uint8_t*)0x7fff001feda6 = t279;
    *(uint8_t*)0x7fff001feda5 = t280;
    *(uint8_t*)0x7fff001feda4 = t281;
    *(uint8_t*)0x7fff001feda3 = t282;
    *(uint8_t*)0x7fff001feda2 = t283;
    *(uint8_t*)0x7fff001feda1 = t284;
    *(uint64_t*)0x7fff001feda0 = v3063;

    // 0x141d5358f: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = t285;
    *(uint8_t*)0x7fff001fed56 = t286;
    *(uint8_t*)0x7fff001fed55 = t287;
    *(uint8_t*)0x7fff001fed54 = t288;
    *(uint8_t*)0x7fff001fed53 = t289;
    *(uint8_t*)0x7fff001fed52 = t290;
    *(uint8_t*)0x7fff001fed51 = t291;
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
    *(uint8_t*)0x7fff001fed9f = t292;
    *(uint8_t*)0x7fff001fed9e = t293;
    *(uint8_t*)0x7fff001fed9d = t294;
    *(uint8_t*)0x7fff001fed9c = t295;
    *(uint8_t*)0x7fff001fed9b = t296;
    *(uint8_t*)0x7fff001fed9a = t297;
    *(uint8_t*)0x7fff001fed99 = t298;
    *(uint64_t*)0x7fff001fed98 = v3104;

    // 0x141d535c4: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3117;

    // 0x141d535d0: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t299;
    *(uint8_t*)0x7fff001fec86 = t300;
    *(uint8_t*)0x7fff001fec85 = t301;
    *(uint8_t*)0x7fff001fec84 = t302;
    *(uint8_t*)0x7fff001fec83 = t303;
    *(uint8_t*)0x7fff001fec82 = t304;
    *(uint8_t*)0x7fff001fec81 = t305;
    *(uint64_t*)0x7fff001fec80 = v3130;

    // 0x141d535df: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t306;
    *(uint8_t*)0x7fff001fee06 = t307;
    *(uint8_t*)0x7fff001fee05 = t308;
    *(uint8_t*)0x7fff001fee04 = t309;
    *(uint8_t*)0x7fff001fee03 = t310;
    *(uint8_t*)0x7fff001fee02 = t311;
    *(uint8_t*)0x7fff001fee01 = t312;
    *(uint64_t*)0x7fff001fee00 = v3143;

    // 0x141d535eb: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t313;
    *(uint8_t*)0x7fff001fed8e = t314;
    *(uint8_t*)0x7fff001fed8d = t315;
    *(uint8_t*)0x7fff001fed8c = t316;
    *(uint8_t*)0x7fff001fed8b = t317;
    *(uint8_t*)0x7fff001fed8a = t318;
    *(uint8_t*)0x7fff001fed89 = t319;
    *(uint64_t*)0x7fff001fed88 = v3156;

    // 0x141d535fa: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t320;
    *(uint8_t*)0x7fff001fed66 = t321;
    *(uint8_t*)0x7fff001fed65 = t322;
    *(uint8_t*)0x7fff001fed64 = t323;
    *(uint8_t*)0x7fff001fed63 = t324;
    *(uint8_t*)0x7fff001fed62 = t325;
    *(uint8_t*)0x7fff001fed61 = t326;
    *(uint64_t*)0x7fff001fed60 = v3169;

    // 0x141d53609: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t327;
    *(uint8_t*)0x7fff001fed86 = t328;
    *(uint8_t*)0x7fff001fed85 = t329;
    *(uint8_t*)0x7fff001fed84 = t330;
    *(uint8_t*)0x7fff001fed83 = t331;
    *(uint8_t*)0x7fff001fed82 = t332;
    *(uint8_t*)0x7fff001fed81 = t333;
    *(uint64_t*)0x7fff001fed80 = v3182;

    // 0x141d53618: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = 0x54;
    *(uint8_t*)0x7fff001fec7e = 0xc3;
    *(uint8_t*)0x7fff001fec7d = 0x30;
    *(uint8_t*)0x7fff001fec7c = 0xa5;
    *(uint8_t*)0x7fff001fec7b = 0x57;
    *(uint8_t*)0x7fff001fec7a = 0xcf;
    *(uint8_t*)0x7fff001fec79 = 0x9d;
    *(uint64_t*)0x7fff001fec78 = v3195;

    // 0x141d53627: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3208;

    // 0x141d5364e: cmp r8, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d53674: mov qword ptr [rbp - 0x28], rcx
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
    *(uint8_t*)0x7fff001fec9f = t334;
    *(uint8_t*)0x7fff001fec9e = t335;
    *(uint8_t*)0x7fff001fec9d = t336;
    *(uint8_t*)0x7fff001fec9c = t337;
    *(uint8_t*)0x7fff001fec9b = t338;
    *(uint8_t*)0x7fff001fec9a = t339;
    *(uint8_t*)0x7fff001fec99 = t340;
    *(uint64_t*)0x7fff001fec98 = v3639;

    // 0x141d537e8: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t341;
    *(uint8_t*)0x7fff001fecae = t342;
    *(uint8_t*)0x7fff001fecad = t343;
    *(uint8_t*)0x7fff001fecac = t344;
    *(uint8_t*)0x7fff001fecab = t345;
    *(uint8_t*)0x7fff001fecaa = t346;
    *(uint8_t*)0x7fff001feca9 = t347;
    *(uint64_t*)0x7fff001feca8 = v3749;

    // 0x141d537ff: cmp r15, r11
    *(bytes<0>*)<sym> = 0x62ac1a0a79cc8902;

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
    *(uint8_t*)0x7fff001fedff = 0x38;
    *(uint8_t*)0x7fff001fedfe = 0xc1;
    *(uint8_t*)0x7fff001fedfd = 0xb;
    *(uint8_t*)0x7fff001fedfc = 0xbd;
    *(uint8_t*)0x7fff001fedfb = 0x44;
    *(uint8_t*)0x7fff001fedfa = 0x5;
    *(uint8_t*)0x7fff001fedf9 = 0x6a;
    *(uint64_t*)0x7fff001fedf8 = v2846;

    // 0x141d538a9: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x14;
    *(uint8_t*)0x7fff001fecb1 = 0xff;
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
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint32_t*)0x0 = 0x0;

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
    *(uint8_t*)0x7fff001fecdf = 0x91;
    *(uint8_t*)0x7fff001fecde = 0x72;
    *(uint8_t*)0x7fff001fecdd = 0x86;
    *(uint8_t*)0x7fff001fecdc = 0xfd;
    *(uint8_t*)0x7fff001fecdb = 0x48;
    *(uint8_t*)0x7fff001fecda = 0xca;
    *(uint8_t*)0x7fff001fecd9 = 0x8;
    *(uint64_t*)0x7fff001fecd8 = v4554;

    // 0x141d53ab3: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = 0xa3;
    *(uint8_t*)0x7fff001fecd6 = 0x6;
    *(uint8_t*)0x7fff001fecd5 = 0x9;
    *(uint8_t*)0x7fff001fecd4 = 0xa7;
    *(uint8_t*)0x7fff001fecd3 = 0xa5;
    *(uint8_t*)0x7fff001fecd2 = 0x6e;
    *(uint8_t*)0x7fff001fecd1 = 0x6c;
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
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v4514;

    // 0x141d53b32: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0xec;
    *(uint8_t*)0x7fff001fece6 = 0x87;
    *(uint8_t*)0x7fff001fece5 = 0x1b;
    *(uint8_t*)0x7fff001fece4 = 0x9d;
    *(uint8_t*)0x7fff001fece3 = 0x73;
    *(uint8_t*)0x7fff001fece2 = 0x2c;
    *(uint8_t*)0x7fff001fece1 = 0x62;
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
    *(uint8_t*)0x7fff001fecbf = t348;
    *(uint8_t*)0x7fff001fecbe = t349;
    *(uint8_t*)0x7fff001fecbd = t350;
    *(uint8_t*)0x7fff001fecbc = t351;
    *(uint8_t*)0x7fff001fecbb = t352;
    *(uint8_t*)0x7fff001fecba = t353;
    *(uint8_t*)0x7fff001fecb9 = t354;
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
    *(bytes<0>*)<sym> = t355;
    *(bytes<0>*)<sym> = t356;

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
    *(uint8_t*)0x7fff001feccf = 0x91;
    *(uint8_t*)0x7fff001fecce = 0x96;
    *(uint8_t*)0x7fff001feccd = 0x70;
    *(uint8_t*)0x7fff001feccc = 0xba;
    *(uint8_t*)0x7fff001feccb = 0x17;
    *(uint8_t*)0x7fff001fecca = 0x3f;
    *(uint8_t*)0x7fff001fecc9 = 0xf9;
    *(uint64_t*)0x7fff001fecc8 = v6055;

    // 0x141d53fb4: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xcb;
    *(uint8_t*)0x7fff001fedd6 = 0xa;
    *(uint8_t*)0x7fff001fedd5 = 0xfb;
    *(uint8_t*)0x7fff001fedd4 = 0x4f;
    *(uint8_t*)0x7fff001fedd3 = 0x20;
    *(uint8_t*)0x7fff001fedd2 = 0x42;
    *(uint8_t*)0x7fff001fedd1 = 0xc;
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
    *(uint8_t*)0x7fff001fed04 = 0x7e;
    *(uint8_t*)0x7fff001fed03 = 0x1;
    *(uint8_t*)0x7fff001fed02 = 0xbc;
    *(uint8_t*)0x7fff001fed01 = 0x83;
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
    *(uint8_t*)0x7fff001feddf = 0xc8;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x5b;
    *(uint8_t*)0x7fff001feddc = 0xb1;
    *(uint8_t*)0x7fff001feddb = 0xbe;
    *(uint8_t*)0x7fff001fedda = 0x7;
    *(uint8_t*)0x7fff001fedd9 = 0x50;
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
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7061;

    // 0x141d5431f: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t357;
    *(uint8_t*)0x7fff001fedc6 = t358;
    *(uint8_t*)0x7fff001fedc5 = t359;
    *(uint8_t*)0x7fff001fedc4 = t360;
    *(uint8_t*)0x7fff001fedc3 = t361;
    *(uint8_t*)0x7fff001fedc2 = t362;
    *(uint8_t*)0x7fff001fedc1 = t363;
    *(uint64_t*)0x7fff001fedc0 = v7340;

    // 0x141d54373: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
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
    *(uint8_t*)0x7fff001feda7 = 0x43;
    *(uint8_t*)0x7fff001feda6 = 0xf7;
    *(uint8_t*)0x7fff001feda5 = 0xb5;
    *(uint8_t*)0x7fff001feda4 = 0x79;
    *(uint8_t*)0x7fff001feda3 = 0xa2;
    *(uint8_t*)0x7fff001feda2 = 0x67;
    *(uint8_t*)0x7fff001feda1 = 0x94;
    *(uint64_t*)0x7fff001feda0 = v7484;

    // 0x141d543b8: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t364;
    *(uint8_t*)0x7fff001fee1e = t365;
    *(uint8_t*)0x7fff001fee1d = t366;
    *(uint8_t*)0x7fff001fee1c = t367;
    *(uint8_t*)0x7fff001fee1b = t368;
    *(uint8_t*)0x7fff001fee1a = t369;
    *(uint8_t*)0x7fff001fee19 = t370;
    *(uint64_t*)0x7fff001fee18 = v7528;

    // 0x141d543df: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t371;
    *(uint8_t*)0x7fff001fede6 = t372;
    *(uint8_t*)0x7fff001fede5 = t373;
    *(uint8_t*)0x7fff001fede4 = t374;
    *(uint8_t*)0x7fff001fede3 = t375;
    *(uint8_t*)0x7fff001fede2 = t376;
    *(uint8_t*)0x7fff001fede1 = t377;
    *(uint64_t*)0x7fff001fede0 = v7562;

    // 0x141d5441e: cmp dword ptr [rbp - 0x20], eax
    *(bytes<0>*)<sym> = 0x4000001;

    // 0x141d54427: cmp esi, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x141d54444: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0xe7 = t378;
    *(uint8_t*)0xe6 = t379;
    *(uint8_t*)0xe5 = t380;
    *(uint8_t*)0xe4 = t381;
    *(uint8_t*)0xe3 = t382;
    *(uint8_t*)0xe2 = t383;
    *(uint8_t*)0xe1 = t384;
    *(uint64_t*)0xe0 = v7674;

    // 0x141d5446e: cmp r14d, edi
    *(bytes<0>*)<sym> = 0xffc86f8d;

    // 0x141d5448c: mov qword ptr [r14 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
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
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8126;

    // 0x141d545e4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0xff;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0xff;
    *(uint8_t*)0x7fff001fedf2 = 0xff;
    *(uint8_t*)0x7fff001fedf1 = 0xff;
    *(uint64_t*)0x7fff001fedf0 = v8236;

    // 0x141d54657: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8347;

    // 0x141d546cb: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t385;
    *(uint8_t*)0x7fff001fee06 = t386;
    *(uint8_t*)0x7fff001fee05 = t387;
    *(uint8_t*)0x7fff001fee04 = t388;
    *(uint8_t*)0x7fff001fee03 = t389;
    *(uint8_t*)0x7fff001fee02 = t390;
    *(uint8_t*)0x7fff001fee01 = t391;
    *(uint64_t*)0x7fff001fee00 = v8487;

    // 0x141d546d9: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t392;
    *(uint8_t*)0x7fff001fed86 = t393;
    *(uint8_t*)0x7fff001fed85 = t394;
    *(uint8_t*)0x7fff001fed84 = t395;
    *(uint8_t*)0x7fff001fed83 = t396;
    *(uint8_t*)0x7fff001fed82 = t397;
    *(uint8_t*)0x7fff001fed81 = t398;
    *(uint64_t*)0x7fff001fed80 = v8508;

    // 0x141d54732: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x30;

    // 0x141d54747: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d54755: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = 0xcb;
    *(uint8_t*)0x7fff001fee46 = 0xa;
    *(uint8_t*)0x7fff001fee45 = 0xfb;
    *(uint8_t*)0x7fff001fee44 = 0x4f;
    *(uint8_t*)0x7fff001fee43 = 0x20;
    *(uint8_t*)0x7fff001fee42 = 0x42;
    *(uint8_t*)0x7fff001fee41 = 0xc;
    *(uint64_t*)0x7fff001fee40 = v8681;

    // 0x141d54760: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v8694;

    // 0x141d54769: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t399;
    *(uint8_t*)0x7fff001fee76 = t400;
    *(uint8_t*)0x7fff001fee75 = t401;
    *(uint8_t*)0x7fff001fee74 = t402;
    *(uint8_t*)0x7fff001fee73 = t403;
    *(uint8_t*)0x7fff001fee72 = t404;
    *(uint8_t*)0x7fff001fee71 = t405;
    *(uint64_t*)0x7fff001fee70 = v8707;

    // 0x141d54775: mov qword ptr [r12 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = 0x43;
    *(uint8_t*)0x7fff001fee96 = 0xf7;
    *(uint8_t*)0x7fff001fee95 = 0xb5;
    *(uint8_t*)0x7fff001fee94 = 0x79;
    *(uint8_t*)0x7fff001fee93 = 0xa2;
    *(uint8_t*)0x7fff001fee92 = 0x67;
    *(uint8_t*)0x7fff001fee91 = 0x94;
    *(uint64_t*)0x7fff001fee90 = v8720;

    // 0x141d5477e: mov qword ptr [r12 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t406;
    *(uint8_t*)0x7fff001feeee = t407;
    *(uint8_t*)0x7fff001feeed = t408;
    *(uint8_t*)0x7fff001feeec = t409;
    *(uint8_t*)0x7fff001feeeb = t410;
    *(uint8_t*)0x7fff001feeea = t411;
    *(uint8_t*)0x7fff001feee9 = t412;
    *(uint64_t*)0x7fff001feee8 = v8733;

    // 0x141d5478d: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v8746;

    // 0x141d54799: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v8759;

    // 0x141d547a5: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t413;
    *(uint8_t*)0x7fff001fef3e = t414;
    *(uint8_t*)0x7fff001fef3d = t415;
    *(uint8_t*)0x7fff001fef3c = t416;
    *(uint8_t*)0x7fff001fef3b = t417;
    *(uint8_t*)0x7fff001fef3a = t418;
    *(uint8_t*)0x7fff001fef39 = t419;
    *(uint64_t*)0x7fff001fef38 = v8772;

    // 0x141d547ad: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
    *(uint64_t*)0x7fff001fef60 = v8575;

    // 0x141d547bc: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8796;

    // 0x141d547c8: mov qword ptr [r12 + 0x158], r8
    *(uint8_t*)0x7fff001fef9f = t427;
    *(uint8_t*)0x7fff001fef9e = t428;
    *(uint8_t*)0x7fff001fef9d = t429;
    *(uint8_t*)0x7fff001fef9c = t430;
    *(uint8_t*)0x7fff001fef9b = t431;
    *(uint8_t*)0x7fff001fef9a = t432;
    *(uint8_t*)0x7fff001fef99 = t433;
    *(uint64_t*)0x7fff001fef98 = v8479;

    // 0x141d5481c: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t434;
    *(uint8_t*)0x7fff001fefb6 = t435;
    *(uint8_t*)0x7fff001fefb5 = t436;
    *(uint8_t*)0x7fff001fefb4 = t437;
    *(uint8_t*)0x7fff001fefb3 = t438;
    *(uint8_t*)0x7fff001fefb2 = t439;
    *(uint8_t*)0x7fff001fefb1 = t440;
    *(uint64_t*)0x7fff001fefb0 = v8932;

    // 0x141d5486e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9008;

    // 0x141d548d0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9103;

    // 0x141d548e2: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9122;

    // 0x141d548f1: mov qword ptr [r12 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t441;
    *(uint8_t*)0x7fff001feff6 = t442;
    *(uint8_t*)0x7fff001feff5 = t443;
    *(uint8_t*)0x7fff001feff4 = t444;
    *(uint8_t*)0x7fff001feff3 = t445;
    *(uint8_t*)0x7fff001feff2 = t446;
    *(uint8_t*)0x7fff001feff1 = t447;
    *(uint64_t*)0x7fff001feff0 = v9135;

    // 0x140428f07: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x8f;
    *(uint64_t*)0x7fff001fee38 = 0x140428f0c;

    // 0x140428f14: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x8f;
    *(uint64_t*)0x7fff001feff8 = 0x140428f18;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = 0x43;
    *(uint8_t*)0x7fff001feff6 = 0xf7;
    *(uint8_t*)0x7fff001feff5 = 0xb5;
    *(uint8_t*)0x7fff001feff4 = 0x79;
    *(uint8_t*)0x7fff001feff3 = 0xa2;
    *(uint8_t*)0x7fff001feff2 = 0x67;
    *(uint8_t*)0x7fff001feff1 = 0x94;
    *(uint64_t*)0x7fff001feff0 = v9404;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t448;
    *(uint8_t*)0x7fff001fefee = t449;
    *(uint8_t*)0x7fff001fefed = t450;
    *(uint8_t*)0x7fff001fefec = t451;
    *(uint8_t*)0x7fff001fefeb = t452;
    *(uint8_t*)0x7fff001fefea = t453;
    *(uint8_t*)0x7fff001fefe9 = t454;
    *(uint64_t*)0x7fff001fefe8 = v9412;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t455;
    *(uint8_t*)0x7fff001fefe6 = t456;
    *(uint8_t*)0x7fff001fefe5 = t457;
    *(uint8_t*)0x7fff001fefe4 = t458;
    *(uint8_t*)0x7fff001fefe3 = t459;
    *(uint8_t*)0x7fff001fefe2 = t460;
    *(uint8_t*)0x7fff001fefe1 = t461;
    *(uint64_t*)0x7fff001fefe0 = v9444;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v9442;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25aa8: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
