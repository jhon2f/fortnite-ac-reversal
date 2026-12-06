# Devirtualized pseudocode — chain driver_14042cba5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14042cba5` |
| seed | `0xa77847455232c3ed` |
| insns_emulated | `3844` |
| expected_insns | `1140` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1104 |
| raw mem_writes | 6540 |
| stmts after lifting | 2518 |
| constant-only writes before fold | 1328 |
| constant-only writes after fold  | 1328 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 735 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6e
```

## CSE common sub-expressions

```
    t1 = (v3054 ^ v3052)
    t2 = (v3058 * v3052)
    t3 = (v3069 >> 0x3c)
    t4 = (v3078 >> 0x20)
    t5 = (v3080 >> (zext<64>(extract<7:0>(v3071)) & 0x3f))
    t6 = (v3096 ^ v3094)
    t7 = (v3098 * v3094)
    t8 = (v3109 >> 0x3c)
    t9 = (v3118 >> 0x20)
   t10 = (v3120 >> (zext<64>(extract<7:0>(v3111)) & 0x3f))
   t11 = (v3087 ^ v3065)
   t12 = (v3134 * v3052)
   t13 = (v3127 ^ v3105)
   t14 = (v3145 * v3094)
   t15 = (v3152 ^ v3141)
   t16 = (v3163 ^ v3156)
   t17 = (v3185 ^ v3172)
   t18 = (v3187 * v3172)
   t19 = (v3198 >> 0x3c)
   t20 = (v3207 >> 0x20)
   t21 = (v3209 >> (zext<64>(extract<7:0>(v3200)) & 0x3f))
   t22 = (v3216 ^ v3194)
   t23 = (v3223 * v3172)
   t24 = (v3230 ^ v3141)
   t25 = (v3254 ^ v3234)
   t26 = (v3267 ^ v3265)
   t27 = (v3269 * v3265)
   t28 = (v3280 >> 0x3c)
   t29 = (v3289 >> 0x20)
   t30 = (v3291 >> (zext<64>(extract<7:0>(v3282)) & 0x3f))
   t31 = (v3263 | v3165)
   t32 = (v3298 ^ v3276)
   t33 = (v3323 * v3265)
   t34 = (v3378 ^ v3241)
   t35 = (v3644 ^ v3550)
   t36 = concat(0x0, ((v3658 == 1) ? 0x1 : 0x0))
   t37 = (v4013 ^ v4011)
   t38 = (v4015 * v4011)
   t39 = (v4026 >> 0x3c)
   t40 = (v4035 >> 0x20)
   t41 = (v4037 >> (zext<64>(extract<7:0>(v4028)) & 0x3f))
   t42 = (v4044 ^ v4022)
   t43 = (v4071 * v4011)
   t44 = (v4084 ^ v4082)
   t45 = (v4088 * v4082)
   t46 = (v4099 >> 0x3c)
   t47 = (v4108 >> 0x20)
   t48 = (v4110 >> (zext<64>(extract<7:0>(v4101)) & 0x3f))
   t49 = (v4117 ^ v4095)
   t50 = (v4124 * v4082)
   t51 = (v4078 ^ v4131)
   t52 = (v4144 ^ v4135)
   t53 = (v4086 ^ v4153)
   t54 = (v4168 * v4153)
   t55 = (v4179 >> 0x3c)
   t56 = (v4188 >> 0x20)
   t57 = (v4190 >> (zext<64>(extract<7:0>(v4181)) & 0x3f))
   t58 = (v4197 ^ v4175)
   t59 = (v4204 * v4153)
   t60 = (v4211 ^ v4142)
   t61 = (v4237 ^ v4235)
   t62 = (v4239 * v4235)
   t63 = (v4250 >> 0x3c)
   t64 = (v4259 >> 0x20)
   t65 = (v4261 >> (zext<64>(extract<7:0>(v4252)) & 0x3f))
   t66 = (v4275 ^ v4215)
   t67 = (v4277 | v4146)
   t68 = (v4268 ^ v4246)
   t69 = (v4291 * v4235)
   t70 = (v4298 ^ v4222)
   t71 = (v4309 ^ v4302)
   t72 = (v4311 | v4284)
   t73 = concat(0x0, ((v4349 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v4355)
   t75 = (v4389 | v4376)
   t76 = (v3653 | v3305)
   t77 = concat(extract<63:8>(v4420), ((v4425 == 0) ? 0x1 : 0x0))
   t78 = concat(extract<63:8>(v4420), (((v4425 == 0) ? 0x1 : 0x0) & 0xe0))
   t79 = concat(0x89e75e, (0x1 & (((v4425 == 0) ? 0x1 : 0x0) & 0xe0)))
   t80 = zext<?>(v4512)
   t81 = (v4531 * v4524)
   t82 = (v4548 + v4533)
   t83 = (v4558 * v4524)
   t84 = (v4564 + v4560)
   t85 = (v4723 * v4695)
   t86 = (v4757 & v4731)
   t87 = (v4773 >> 0x26)
   t88 = zext<?>(v4790)
   t89 = (v4791 << 0x26)
   t90 = (v4799 | v4759)
   t91 = (v4813 - v4806)
   t92 = (v4959 & v4731)
   t93 = zext<?>(v4989)
   t94 = (v4990 << 0x26)
   t95 = (v4998 | v4967)
   t96 = (v5278 - v5005)
   t97 = zext<?>(v5732)
   t98 = (v5740 * v5733)
   t99 = (v5765 - v5750)
  t100 = (v5722 - v5750)
  t101 = (v5773 - v5791)
  t102 = (v5803 + v5795)
  t103 = (v5813 + v5750)
  t104 = (v5821 + v5791)
  t105 = (v5829 + v5837)
  t106 = (v5930 ^ v5928)
  t107 = (v5932 * v5928)
  t108 = (v5943 >> 0x3c)
  t109 = (v5952 >> 0x20)
  t110 = (v5954 >> (zext<64>(extract<7:0>(v5945)) & 0x3f))
  t111 = (v5961 ^ v5939)
  t112 = (v5968 * v5928)
  t113 = (v5975 ^ v3141)
  t114 = (v6012 * v5997)
  t115 = (v5999 * v6018)
  t116 = (v6024 + v6020)
  t117 = (v6026 + v5979)
  t118 = concat(0x0, ((v6055 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v6061)
  t120 = (v6034 * v6062)
  t121 = (v6020 - v6080)
  t122 = (v6103 + v6095)
  t123 = (v6095 + v6220)
  t124 = (v6238 - v6126)
  t125 = (v6248 + v6240)
  t126 = (v6095 + v6353)
  t127 = (v6371 - v6126)
  t128 = (v6373 - v6258)
  t129 = (v6389 + v6381)
  t130 = (v6401 ^ v6399)
  t131 = (v6403 * v6399)
  t132 = (v6414 >> 0x3c)
  t133 = (v6423 >> 0x20)
  t134 = (v6425 >> (zext<64>(extract<7:0>(v6416)) & 0x3f))
  t135 = (v6432 ^ v6410)
  t136 = (v6439 * v6399)
  t137 = (v6446 ^ v4142)
  t138 = (v6450 + v6095)
  t139 = (v6126 + v6258)
  t140 = (v6095 - v6469)
  t141 = (v6487 + v6479)
  t142 = (v6461 - v6126)
  t143 = (v6497 - v6258)
  t144 = (v6519 - v6515)
  t145 = (v6535 + v6527)
  t146 = (v6545 + v4604)
  t147 = (v6547 + v6080)
  t148 = (v6555 + v6469)
  t149 = (v6571 + v6515)
  t150 = (v6537 * v6587)
  t151 = (v6579 + v6593)
  t152 = (v6595 + v6589)
  t153 = (v6673 * v5754)
  t154 = (v6718 * v6720)
  t155 = (v6722 + v6683)
  t156 = (v6726 - v6714)
  t157 = (v6734 * v6742)
  t158 = (v6748 * v6720)
  t159 = (v6750 + v6683)
  t160 = (v6767 - v6714)
  t161 = (v6801 - v6744)
  t162 = (v6817 - v6714)
  t163 = (v6825 - v6744)
  t164 = (v6841 + v6754)
  t165 = (v6843 - v6714)
  t166 = (v6851 - v6744)
  t167 = (v6714 + v6701)
  t168 = (v6867 + v6744)
  t169 = (v6833 - v6914)
  t170 = (v6859 - v6914)
  t171 = (v6875 + v6914)
  t172 = (v6926 - v6942)
  t173 = (v6934 + v6942)
  t174 = (v6946 * v6587)
  t175 = (v6954 + v6962)
  t176 = (v6998 * v7000)
  t177 = (v7008 * v7002)
  t178 = (v7014 * v7002)
  t179 = (v7010 + v7000)
  t180 = (v7045 - v7000)
  t181 = (v7191 + v7047)
  t182 = (v7195 + v7047)
  t183 = (v7213 - v7209)
  t184 = (v7229 + v7221)
  t185 = (v7257 * v7259)
  t186 = (v7249 + v7259)
  t187 = (v7267 * v7269)
  t188 = (v7261 + v7249)
  t189 = (v7275 - v7271)
  t190 = (v7243 | v6062)
  t191 = (v7298 | v7207)
  t192 = (v7283 * v7300)
  t193 = (v7322 + v7249)
  t194 = (v7324 - v7271)
  t195 = (v7332 - v7318)
  t196 = (v7265 - v7271)
  t197 = (v7348 - v7318)
  t198 = (v7271 + v7366)
  t199 = (v7385 + v7318)
  t200 = (v7356 - v7403)
  t201 = (v7393 + v7403)
  t202 = (v7407 * v7423)
  t203 = (v7415 + v7425)
  t204 = (v7020 + v7209)
  t205 = (v7458 - v7209)
  t206 = (v7016 - v7209)
  t207 = (v7450 + v7239)
  t208 = (v7466 - v7239)
  t209 = (v7474 - v7239)
  t210 = (v7482 + v7506)
  t211 = (v7498 - v7506)
  t212 = (v7518 * v7423)
  t213 = (v7526 + v7510)
  t214 = (v7549 * v4524)
  t215 = (v7555 + v7551)
  t216 = (v7557 * v2792)
  t217 = (v7580 & v7582)
  t218 = (v7584 + v7584)
  t219 = (v7582 + v7599)
  t220 = (v7601 - v7591)
  t221 = (v7603 & v7613)
  t222 = (v7622 >> 0x26)
  t223 = (v7582 >> 0x25)
  t224 = zext<?>(v7638)
  t225 = zext<?>(v7654)
  t226 = (v7605 & v7613)
  t227 = zext<?>(v7678)
  t228 = zext<?>(v7687)
  t229 = (v7688 << 0x26)
  t230 = (v7696 | v7663)
  t231 = (v7710 | v7269)
  t232 = (v7712 | v7291)
  t233 = (v7751 - v7703)
  t234 = (v7761 * v7753)
  t235 = (v7741 & v7767)
  t236 = (v7792 >> 0x29)
  t237 = zext<?>(v7803)
  t238 = zext<?>(v7819)
  t239 = zext<?>(v7843)
  t240 = (v7844 << 0x29)
  t241 = -(v7703)
  t242 = (v7859 - v7763)
  t243 = (v7867 + v7852)
  t244 = (v7763 + v7703)
  t245 = (v7885 - v7763)
  t246 = (v7883 + v7897)
  t247 = (v7887 - v7897)
  t248 = (v7909 * v7917)
  t249 = (v7919 + v7901)
  t250 = (v7985 * v7269)
  t251 = (v7991 * v7987)
  t252 = (v7997 * v7987)
  t253 = (v7993 + v7978)
  t254 = (v7999 - v7978)
  t255 = (v8021 * v8037)
  t256 = (v8003 + v8039)
  t257 = (v8029 - v8039)
  t258 = (v8061 | v8059)
  t259 = (v8051 * v8063)
  t260 = (v8070 + v8043)
  t261 = (v8106 + v7730)
  t262 = (v7719 | v8059)
  t263 = (v8116 * v8108)
  t264 = (v8123 + v6693)
  t265 = (v8170 - v8163)
  t266 = (v8180 + v8172)
  t267 = concat(extract<63:8>(v8172), 0xe0)
  t268 = (v8208 * v8182)
  t269 = (v8221 + v8215)
  t270 = (v8275 * v8277)
  t271 = (v8279 + v7249)
  t272 = (v7249 + v8277)
  t273 = (v8267 * v7269)
  t274 = (v8283 - v8309)
  t275 = (v8293 - v8309)
  t276 = (v8301 - v8309)
  t277 = (v8309 + v7366)
  t278 = (v8313 * v8347)
  t279 = (v8329 - v8349)
  t280 = (v8331 - v8349)
  t281 = (v8339 + v8349)
  t282 = (v8361 - v8377)
  t283 = (v8369 + v8377)
  t284 = (v8381 * v7917)
  t285 = (v8389 + v8397)
  t286 = (v8420 + v5979)
  t287 = (v8422 * v8037)
  t288 = (v8434 - v8430)
  t289 = (v8444 + v8430)
  t290 = (v8456 - v8448)
  t291 = (v8466 + v8458)
  t292 = (v8480 - v8448)
  t293 = (v8482 - v8476)
  t294 = (v8500 + v8498)
  t295 = (v8448 + v4604)
  t296 = (v8514 + v8476)
  t297 = (v8530 + v8522)
  t298 = (v8561 * v7269)
  t299 = (v8575 * v7269)
  t300 = (v8587 + v8583)
  t301 = (v8589 * v8347)
  t302 = (v8583 - v8597)
  t303 = (v8609 + v8601)
  t304 = (v8601 - v8619)
  t305 = (v8633 + v8631)
  t306 = (v8635 * v7917)
  t307 = (v8569 + v2794)
  t308 = (v8647 + v8597)
  t309 = (v8655 + v8619)
  t310 = (v8663 + v8643)
  t311 = (v8679 + v8671)
  t312 = (v8681 + v6603)
  t313 = (v8863 * v8861)
  t314 = (v8869 >> 0x20)
  t315 = (v8878 >> 0x3c)
  t316 = (v8871 >> (zext<64>(extract<7:0>(v8880)) & 0x3f))
  t317 = (v8887 ^ v8865)
  t318 = (v8896 * v8861)
  t319 = (v8903 ^ v8857)
  t320 = (v8859 << 0x30)
  t321 = (v8914 | v8753)
  t322 = (v8928 * v8907)
  t323 = -(v8930)
  t324 = (v8946 * v8907)
  t325 = (v8952 ^ v8857)
  t326 = (v8954 ^ v8948)
  t327 = (v8968 * v8907)
  t328 = (v8974 - v8970)
  t329 = extract<63:56>(v2048)
  t330 = extract<55:48>(v2048)
  t331 = extract<47:40>(v2048)
  t332 = extract<39:32>(v2048)
  t333 = extract<31:24>(v2048)
  t334 = extract<23:16>(v2048)
  t335 = extract<15:8>(v2048)
  t336 = extract<63:56>(v2050)
  t337 = extract<55:48>(v2050)
  t338 = extract<47:40>(v2050)
  t339 = extract<39:32>(v2050)
  t340 = extract<31:24>(v2050)
  t341 = extract<23:16>(v2050)
  t342 = extract<15:8>(v2050)
  t343 = extract<63:56>(v2054)
  t344 = extract<55:48>(v2054)
  t345 = extract<47:40>(v2054)
  t346 = extract<39:32>(v2054)
  t347 = extract<31:24>(v2054)
  t348 = extract<23:16>(v2054)
  t349 = extract<15:8>(v2054)
  t350 = extract<63:56>(v2058)
  t351 = extract<55:48>(v2058)
  t352 = extract<47:40>(v2058)
  t353 = extract<39:32>(v2058)
  t354 = extract<31:24>(v2058)
  t355 = extract<23:16>(v2058)
  t356 = extract<15:8>(v2058)
  t357 = extract<63:56>(v2056)
  t358 = extract<55:48>(v2056)
  t359 = extract<47:40>(v2056)
  t360 = extract<39:32>(v2056)
  t361 = extract<31:24>(v2056)
  t362 = extract<23:16>(v2056)
  t363 = extract<15:8>(v2056)
  t364 = extract<63:56>(v2051)
  t365 = extract<55:48>(v2051)
  t366 = extract<47:40>(v2051)
  t367 = extract<39:32>(v2051)
  t368 = extract<31:24>(v2051)
  t369 = extract<23:16>(v2051)
  t370 = extract<15:8>(v2051)
  t371 = extract<63:56>(v2053)
  t372 = extract<55:48>(v2053)
  t373 = extract<47:40>(v2053)
  t374 = extract<39:32>(v2053)
  t375 = extract<31:24>(v2053)
  t376 = extract<23:16>(v2053)
  t377 = extract<15:8>(v2053)
  t378 = extract<63:56>(v2055)
  t379 = extract<55:48>(v2055)
  t380 = extract<47:40>(v2055)
  t381 = extract<39:32>(v2055)
  t382 = extract<31:24>(v2055)
  t383 = extract<23:16>(v2055)
  t384 = extract<15:8>(v2055)
  t385 = extract<63:56>(v2057)
  t386 = extract<55:48>(v2057)
  t387 = extract<47:40>(v2057)
  t388 = extract<39:32>(v2057)
  t389 = extract<31:24>(v2057)
  t390 = extract<23:16>(v2057)
  t391 = extract<15:8>(v2057)
  t392 = extract<63:56>(v2403)
  t393 = extract<55:48>(v2403)
  t394 = extract<47:40>(v2403)
  t395 = extract<39:32>(v2403)
  t396 = extract<31:24>(v2403)
  t397 = extract<23:16>(v2403)
  t398 = extract<15:8>(v2403)
  t399 = extract<63:56>(v2059)
  t400 = extract<55:48>(v2059)
  t401 = extract<47:40>(v2059)
  t402 = extract<39:32>(v2059)
  t403 = extract<31:24>(v2059)
  t404 = extract<23:16>(v2059)
  t405 = extract<15:8>(v2059)
  t406 = extract<63:56>(v2049)
  t407 = extract<55:48>(v2049)
  t408 = extract<47:40>(v2049)
  t409 = extract<39:32>(v2049)
  t410 = extract<31:24>(v2049)
  t411 = extract<23:16>(v2049)
  t412 = extract<15:8>(v2049)
  t413 = extract<63:56>(v3056)
  t414 = extract<55:48>(v3056)
  t415 = extract<47:40>(v3056)
  t416 = extract<39:32>(v3056)
  t417 = extract<31:24>(v3056)
  t418 = extract<23:16>(v3056)
  t419 = extract<15:8>(v3056)
  t420 = extract<63:56>(v3141)
  t421 = extract<55:48>(v3141)
  t422 = extract<47:40>(v3141)
  t423 = extract<39:32>(v3141)
  t424 = extract<31:24>(v3141)
  t425 = extract<23:16>(v3141)
  t426 = extract<15:8>(v3141)
  t427 = extract<63:56>(v3305)
  t428 = extract<55:48>(v3305)
  t429 = extract<47:40>(v3305)
  t430 = extract<39:32>(v3305)
  t431 = extract<31:24>(v3305)
  t432 = extract<23:16>(v3305)
  t433 = extract<15:8>(v3305)
  t434 = extract<63:56>(v4086)
  t435 = extract<55:48>(v4086)
  t436 = extract<47:40>(v4086)
  t437 = extract<39:32>(v4086)
  t438 = extract<31:24>(v4086)
  t439 = extract<23:16>(v4086)
  t440 = extract<15:8>(v4086)
  t441 = extract<63:56>(v4142)
  t442 = extract<55:48>(v4142)
  t443 = extract<47:40>(v4142)
  t444 = extract<39:32>(v4142)
  t445 = extract<31:24>(v4142)
  t446 = extract<23:16>(v4142)
  t447 = extract<15:8>(v4142)
  t448 = (extract<31:0>(v4353) & 0x1)
  t449 = extract<63:56>(v4356)
  t450 = extract<55:48>(v4356)
  t451 = extract<47:40>(v4356)
  t452 = extract<39:32>(v4356)
  t453 = extract<31:24>(v4355)
  t454 = extract<23:16>(v4355)
  t455 = extract<15:8>(v4355)
  t456 = extract<63:56>(v4391)
  t457 = extract<55:48>(v4391)
  t458 = extract<47:40>(v4391)
  t459 = extract<39:32>(v4391)
  t460 = extract<31:24>(v4391)
  t461 = extract<23:16>(v4391)
  t462 = extract<15:8>(v4391)
  t463 = (0x1 & (((v4425 == 0) ? 0x1 : 0x0) & 0xe0))
  t464 = zext<?>(v4511)
  t465 = extract<63:56>(v4524)
  t466 = extract<55:48>(v4524)
  t467 = extract<47:40>(v4524)
  t468 = extract<39:32>(v4524)
  t469 = extract<31:24>(v4524)
  t470 = extract<23:16>(v4524)
  t471 = extract<15:8>(v4524)
  t472 = extract<63:56>(v4617)
  t473 = extract<55:48>(v4617)
  t474 = extract<47:40>(v4617)
  t475 = extract<39:32>(v4617)
  t476 = extract<31:24>(v4617)
  t477 = extract<23:16>(v4617)
  t478 = extract<15:8>(v4617)
  t479 = extract<63:56>(v4630)
  t480 = extract<55:48>(v4630)
  t481 = extract<47:40>(v4630)
  t482 = extract<39:32>(v4630)
  t483 = extract<31:24>(v4630)
  t484 = extract<23:16>(v4630)
  t485 = extract<15:8>(v4630)
  t486 = extract<63:56>(v4656)
  t487 = extract<55:48>(v4656)
  t488 = extract<47:40>(v4656)
  t489 = extract<39:32>(v4656)
  t490 = extract<31:24>(v4656)
  t491 = extract<23:16>(v4656)
  t492 = extract<15:8>(v4656)
  t493 = extract<63:56>(v4669)
  t494 = extract<55:48>(v4669)
  t495 = extract<47:40>(v4669)
  t496 = extract<39:32>(v4669)
  t497 = extract<31:24>(v4669)
  t498 = extract<23:16>(v4669)
  t499 = extract<15:8>(v4669)
  t500 = extract<63:56>(v4682)
  t501 = extract<55:48>(v4682)
  t502 = extract<47:40>(v4682)
  t503 = extract<39:32>(v4682)
  t504 = extract<31:24>(v4682)
  t505 = extract<23:16>(v4682)
  t506 = extract<15:8>(v4682)
  t507 = extract<63:56>(v4695)
  t508 = extract<55:48>(v4695)
  t509 = extract<47:40>(v4695)
  t510 = extract<39:32>(v4695)
  t511 = extract<31:24>(v4695)
  t512 = extract<23:16>(v4695)
  t513 = extract<15:8>(v4695)
  t514 = (extract<31:0>(v4775) + zext<?>(v4784))
  t515 = (extract<31:0>(v4775) + zext<?>(v4983))
  t516 = extract<63:56>(v5680)
  t517 = extract<55:48>(v5680)
  t518 = extract<47:40>(v5680)
  t519 = extract<39:32>(v5680)
  t520 = extract<31:24>(v5680)
  t521 = extract<23:16>(v5680)
  t522 = extract<15:8>(v5680)
  t523 = (extract<31:0>(v5730) & 0x1)
  t524 = extract<63:56>(v5979)
  t525 = extract<55:48>(v5979)
  t526 = extract<47:40>(v5979)
  t527 = extract<39:32>(v5979)
  t528 = extract<31:24>(v5979)
  t529 = extract<23:16>(v5979)
  t530 = extract<15:8>(v5979)
  t531 = extract<63:56>(v5754)
  t532 = extract<55:48>(v5754)
  t533 = extract<47:40>(v5754)
  t534 = extract<39:32>(v5754)
  t535 = extract<31:24>(v5732)
  t536 = extract<23:16>(v5732)
  t537 = extract<15:8>(v5732)
  t538 = (extract<31:0>(v6059) & extract<31:0>(v6057))
  t539 = extract<63:56>(v6062)
  t540 = extract<55:48>(v6062)
  t541 = extract<47:40>(v6062)
  t542 = extract<39:32>(v6062)
  t543 = extract<31:24>(v6061)
  t544 = extract<23:16>(v6061)
  t545 = extract<15:8>(v6061)
  t546 = extract<63:56>(v6603)
  t547 = extract<55:48>(v6603)
  t548 = extract<47:40>(v6603)
  t549 = extract<39:32>(v6603)
  t550 = extract<31:24>(v6603)
  t551 = extract<23:16>(v6603)
  t552 = extract<15:8>(v6603)
  t553 = extract<63:56>(v6611)
  t554 = extract<55:48>(v6611)
  t555 = extract<47:40>(v6611)
  t556 = extract<39:32>(v6611)
  t557 = extract<31:24>(v6611)
  t558 = extract<23:16>(v6611)
  t559 = extract<15:8>(v6611)
  t560 = extract<63:56>(v6966)
  t561 = extract<55:48>(v6966)
  t562 = extract<47:40>(v6966)
  t563 = extract<39:32>(v6966)
  t564 = extract<31:24>(v6966)
  t565 = extract<23:16>(v6966)
  t566 = extract<15:8>(v6966)
  t567 = extract<63:56>(v7300)
  t568 = extract<55:48>(v7300)
  t569 = extract<47:40>(v7300)
  t570 = extract<39:32>(v7300)
  t571 = extract<31:24>(v7300)
  t572 = extract<23:16>(v7300)
  t573 = extract<15:8>(v7300)
  t574 = extract<63:56>(v7429)
  t575 = extract<55:48>(v7429)
  t576 = extract<47:40>(v7429)
  t577 = extract<39:32>(v7429)
  t578 = extract<31:24>(v7429)
  t579 = extract<23:16>(v7429)
  t580 = extract<15:8>(v7429)
  t581 = extract<63:56>(v7530)
  t582 = extract<55:48>(v7530)
  t583 = extract<47:40>(v7530)
  t584 = extract<39:32>(v7530)
  t585 = extract<31:24>(v7530)
  t586 = extract<23:16>(v7530)
  t587 = extract<15:8>(v7530)
  t588 = extract<63:56>(v7565)
  t589 = extract<55:48>(v7565)
  t590 = extract<47:40>(v7565)
  t591 = extract<39:32>(v7565)
  t592 = extract<31:24>(v7565)
  t593 = extract<23:16>(v7565)
  t594 = extract<15:8>(v7565)
  t595 = (extract<31:0>(v7631) & 0x3f4c1b1)
  t596 = (v7615 - v7599)
  t597 = (extract<31:0>(v7624) + zext<?>(v7648))
  t598 = (v7615 - v7663)
  t599 = (v7654 - (v7638 + zext<?>(v7672)))
  t600 = (v7678 + 0x3fa60d8)
  t601 = extract<31:0>(v7794)
  t602 = (extract<31:0>(v7794) + zext<?>(v7813))
  t603 = (v7819 - (v7803 + zext<?>(v7837)))
  t604 = extract<63:56>(v7923)
  t605 = extract<55:48>(v7923)
  t606 = extract<47:40>(v7923)
  t607 = extract<39:32>(v7923)
  t608 = extract<31:24>(v7923)
  t609 = extract<23:16>(v7923)
  t610 = extract<15:8>(v7923)
  t611 = extract<63:56>(v8074)
  t612 = extract<55:48>(v8074)
  t613 = extract<47:40>(v8074)
  t614 = extract<39:32>(v8074)
  t615 = extract<31:24>(v8074)
  t616 = extract<23:16>(v8074)
  t617 = extract<15:8>(v8074)
  t618 = extract<63:56>(v8127)
  t619 = extract<55:48>(v8127)
  t620 = extract<47:40>(v8127)
  t621 = extract<39:32>(v8127)
  t622 = extract<31:24>(v8127)
  t623 = extract<23:16>(v8127)
  t624 = extract<15:8>(v8127)
  t625 = extract<63:56>(v8229)
  t626 = extract<55:48>(v8229)
  t627 = extract<47:40>(v8229)
  t628 = extract<39:32>(v8229)
  t629 = extract<31:24>(v8229)
  t630 = extract<23:16>(v8229)
  t631 = extract<15:8>(v8229)
  t632 = extract<63:56>(v8401)
  t633 = extract<55:48>(v8401)
  t634 = extract<47:40>(v8401)
  t635 = extract<39:32>(v8401)
  t636 = extract<31:24>(v8401)
  t637 = extract<23:16>(v8401)
  t638 = extract<15:8>(v8401)
  t639 = extract<63:56>(v8540)
  t640 = extract<55:48>(v8540)
  t641 = extract<47:40>(v8540)
  t642 = extract<39:32>(v8540)
  t643 = extract<31:24>(v8540)
  t644 = extract<23:16>(v8540)
  t645 = extract<15:8>(v8540)
  t646 = extract<63:56>(v8735)
  t647 = extract<55:48>(v8735)
  t648 = extract<47:40>(v8735)
  t649 = extract<39:32>(v8735)
  t650 = extract<31:24>(v8735)
  t651 = extract<23:16>(v8735)
  t652 = extract<15:8>(v8735)
  t653 = extract<63:56>(v8743)
  t654 = extract<55:48>(v8743)
  t655 = extract<47:40>(v8743)
  t656 = extract<39:32>(v8743)
  t657 = extract<31:24>(v8743)
  t658 = extract<23:16>(v8743)
  t659 = extract<15:8>(v8743)
  t660 = extract<63:56>(v8775)
  t661 = extract<55:48>(v8775)
  t662 = extract<47:40>(v8775)
  t663 = extract<39:32>(v8775)
  t664 = extract<31:24>(v8775)
  t665 = extract<23:16>(v8775)
  t666 = extract<15:8>(v8775)
  t667 = extract<63:56>(v8773)
  t668 = extract<55:48>(v8773)
  t669 = extract<47:40>(v8773)
  t670 = extract<39:32>(v8773)
  t671 = extract<31:24>(v8773)
  t672 = extract<23:16>(v8773)
  t673 = extract<15:8>(v8773)
  t674 = extract<7:0>(v8921)
  t675 = (0x2 * extract<7:0>(v8921))
  t676 = (0x3 * extract<7:0>(v8921))
  t677 = (0x4 * extract<7:0>(v8921))
  t678 = (0x5 * extract<7:0>(v8921))
  t679 = (0x6 * extract<7:0>(v8921))
  t680 = (0x7 * extract<7:0>(v8921))
  t681 = (0x8 * extract<7:0>(v8921))
  t682 = (0x9 * extract<7:0>(v8921))
  t683 = (0xa * extract<7:0>(v8921))
  t684 = (0xb * extract<7:0>(v8921))
  t685 = (0xc * extract<7:0>(v8921))
  t686 = (0xd * extract<7:0>(v8921))
  t687 = (0xe * extract<7:0>(v8921))
  t688 = (0xf * extract<7:0>(v8921))
  t689 = (0x10 * extract<7:0>(v8921))
  t690 = (0x11 * extract<7:0>(v8921))
  t691 = (0x12 * extract<7:0>(v8921))
  t692 = (0x13 * extract<7:0>(v8921))
  t693 = (0x14 * extract<7:0>(v8921))
  t694 = (0x15 * extract<7:0>(v8921))
  t695 = (0x16 * extract<7:0>(v8921))
  t696 = (0x17 * extract<7:0>(v8921))
  t697 = (0x18 * extract<7:0>(v8921))
  t698 = (0x19 * extract<7:0>(v8921))
  t699 = (0x1a * extract<7:0>(v8921))
  t700 = (0x1b * extract<7:0>(v8921))
  t701 = (0x1c * extract<7:0>(v8921))
  t702 = (0x1d * extract<7:0>(v8921))
  t703 = (0x1e * extract<7:0>(v8921))
  t704 = (0x1f * extract<7:0>(v8921))
  t705 = (0x20 * extract<7:0>(v8921))
  t706 = (0x21 * extract<7:0>(v8921))
  t707 = (0x22 * extract<7:0>(v8921))
  t708 = (0x23 * extract<7:0>(v8921))
  t709 = (0x24 * extract<7:0>(v8921))
  t710 = (0x25 * extract<7:0>(v8921))
  t711 = (0x26 * extract<7:0>(v8921))
  t712 = (0x27 * extract<7:0>(v8921))
  t713 = (0x28 * extract<7:0>(v8921))
  t714 = (0x29 * extract<7:0>(v8921))
  t715 = (0x2a * extract<7:0>(v8921))
  t716 = (0x2b * extract<7:0>(v8921))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e9757f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140980fce: mov rbp, rsp
    rbp = v2770;

    // 0x140980fd8: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x140980fe0: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x140980fef: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x14098104a: imul rax, rsi
    rax = v2893;

    // 0x1409810aa: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1409810af: imul rdx, rsi
    rdx = v3014;

    // 0x1409810c0: mov rdx, rcx
    rdx = v3038;

    // 0x1409810c3: mov r10, rcx
    r10 = v3038;

    // 0x1409810c6: xor rdx, rax
    rdx = t1;

    // 0x1409810c9: imul rdx, rax
    rdx = t2;

    // 0x1409810cd: mov rcx, rdx
    rcx = v3065;

    // 0x1409810d0: shr rcx, 0x3c
    rcx = t3;

    // 0x1409810d4: mov r11, rdx
    r11 = v3065;

    // 0x1409810d7: shr r11, 0x20
    r11 = t4;

    // 0x1409810db: shr r11, cl
    r11 = t5;

    // 0x1409810e8: mov rdi, r10
    rdi = v3056;

    // 0x1409810eb: xor rdi, rsi
    rdi = t6;

    // 0x1409810ee: imul rdi, rsi
    rdi = t7;

    // 0x1409810f2: mov rcx, rdi
    rcx = v3105;

    // 0x1409810f5: shr rcx, 0x3c
    rcx = t8;

    // 0x1409810f9: mov r9, rdi
    r9 = v3105;

    // 0x1409810fc: shr r9, 0x20
    r9 = t9;

    // 0x140981100: shr r9, cl
    r9 = t10;

    // 0x140981103: xor r11, rdx
    r11 = t11;

    // 0x140981106: imul r11, rax
    r11 = t12;

    // 0x14098110a: xor r9, rdi
    r9 = t13;

    // 0x14098110d: imul r9, rsi
    r9 = t14;

    // 0x140981111: xor r9, r11
    r9 = t15;

    // 0x14098111e: xor rax, r9
    rax = t16;

    // 0x140981132: mov rsi, r10
    rsi = v3056;

    // 0x140981135: xor rsi, rdx
    rsi = t17;

    // 0x140981138: imul rsi, rdx
    rsi = t18;

    // 0x14098113c: mov rcx, rsi
    rcx = v3194;

    // 0x14098113f: shr rcx, 0x3c
    rcx = t19;

    // 0x140981143: mov rdi, rsi
    rdi = v3194;

    // 0x140981146: shr rdi, 0x20
    rdi = t20;

    // 0x14098114a: shr rdi, cl
    rdi = t21;

    // 0x14098114d: xor rdi, rsi
    rdi = t22;

    // 0x140981150: imul rdi, rdx
    rdi = t23;

    // 0x140981154: xor rdi, r11
    rdi = t24;

    // 0x140981157: mov r15, r11
    r15 = v3141;

    // 0x14098116b: xor rcx, rdi
    rcx = t25;

    // 0x14098116e: mov r9, rcx
    r9 = v3256;

    // 0x14098117b: mov rsi, r10
    rsi = v3056;

    // 0x14098117e: xor rsi, rdx
    rsi = t26;

    // 0x140981181: imul rsi, rdx
    rsi = t27;

    // 0x140981185: mov rcx, rsi
    rcx = v3276;

    // 0x140981188: shr rcx, 0x3c
    rcx = t28;

    // 0x14098118c: mov rdi, rsi
    rdi = v3276;

    // 0x14098118f: shr rdi, 0x20
    rdi = t29;

    // 0x140981193: shr rdi, cl
    rdi = t30;

    // 0x140981196: or r9, rax
    r9 = t31;

    // 0x14098119d: xor rdi, rsi
    rdi = t32;

    // 0x1409811a0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1409811aa: mov r14, rax
    r14 = v3330;

    // 0x1409811b7: mov rsi, rcx
    rsi = v3332;

    // 0x1409811ba: mov r9, rcx
    r9 = v3332;

    // 0x1409811bd: xor rsi, rax
    rsi = v3336;

    // 0x1409811c4: mov rcx, rsi
    rcx = v3349;

    // 0x1409811cb: mov r10, rsi
    r10 = v3349;

    // 0x1409811d5: imul rdi, rdx
    rdi = t33;

    // 0x1409811e0: mov rbx, r10
    rbx = v3389;

    // 0x1409811ed: mov rsi, r9
    rsi = v3340;

    // 0x1409811f0: mov r10, r9
    r10 = v3340;

    // 0x1409811f3: xor rsi, rax
    rsi = v3395;

    // 0x1409811fa: mov rcx, rsi
    rcx = v3408;

    // 0x140981201: mov rdx, rsi
    rdx = v3408;

    // 0x140981218: mov r9, r14
    r9 = v3334;

    // 0x14098121b: xor r9, rsi
    r9 = v3444;

    // 0x140981222: mov rcx, r9
    rcx = v3455;

    // 0x140981229: mov r11, r9
    r11 = v3455;

    // 0x140981248: mov rsi, r14
    rsi = v3334;

    // 0x14098124b: xor rsi, rax
    rsi = v3499;

    // 0x140981252: mov rcx, rsi
    rcx = v3510;

    // 0x140981259: mov r9, rsi
    r9 = v3510;

    // 0x140981260: shr r9, cl
    r9 = v3525;

    // 0x14098126a: xor rdi, r15
    rdi = t34;

    // 0x14098126d: mov rax, rbx
    rax = v3393;

    // 0x140981276: mov r15, r11
    r15 = v3495;

    // 0x1409812b8: xor rdx, rdi
    rdx = t35;

    // 0x1409812bb: sete cl
    rcx = t36;

    // 0x1409812cc: mov rbx, r10
    rbx = v3399;

    // 0x1409812d3: mov r9, r10
    r9 = v3399;

    // 0x1409812d6: xor r9, rdi
    r9 = v3673;

    // 0x1409812dd: mov rcx, r9
    rcx = v3697;

    // 0x1409812e4: mov r10, r9
    r10 = v3697;

    // 0x140981309: xor rbx, r11
    rbx = v3755;

    // 0x140981310: mov rcx, rbx
    rcx = v3764;

    // 0x140981317: mov r9, rbx
    r9 = v3764;

    // 0x14098134d: mov r11, r14
    r11 = v3334;

    // 0x140981350: xor r11, r10
    r11 = v3831;

    // 0x140981357: mov rcx, r11
    rcx = v3853;

    // 0x14098135e: mov rbx, r11
    rbx = v3853;

    // 0x1409813a5: mov r11, r14
    r11 = v3334;

    // 0x1409813a8: xor r11, r10
    r11 = v3951;

    // 0x1409813af: mov rcx, r11
    rcx = v3962;

    // 0x1409813b6: mov r9, r11
    r9 = v3962;

    // 0x1409813ca: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1409813dc: mov rbx, rax
    rbx = v4009;

    // 0x1409813df: xor rbx, r11
    rbx = t37;

    // 0x1409813e2: imul rbx, r11
    rbx = t38;

    // 0x1409813e6: mov rcx, rbx
    rcx = v4022;

    // 0x1409813e9: shr rcx, 0x3c
    rcx = t39;

    // 0x1409813ed: mov r10, rbx
    r10 = v4022;

    // 0x1409813f0: shr r10, 0x20
    r10 = t40;

    // 0x1409813f4: shr r10, cl
    r10 = t41;

    // 0x14098140b: xor r10, rbx
    r10 = t42;

    // 0x14098140e: imul r10, r11
    r10 = t43;

    // 0x14098141c: mov r11, rax
    r11 = v4009;

    // 0x14098141f: mov rbx, rax
    rbx = v4009;

    // 0x140981422: xor r11, r9
    r11 = t44;

    // 0x140981425: imul r11, r9
    r11 = t45;

    // 0x140981429: mov rcx, r11
    rcx = v4095;

    // 0x14098142c: shr rcx, 0x3c
    rcx = t46;

    // 0x140981430: mov rax, r11
    rax = v4095;

    // 0x140981433: shr rax, 0x20
    rax = t47;

    // 0x140981437: shr rax, cl
    rax = t48;

    // 0x14098143a: xor rax, r11
    rax = t49;

    // 0x14098143d: imul rax, r9
    rax = t50;

    // 0x140981441: xor r10, rax
    r10 = t51;

    // 0x140981444: mov r14, rax
    r14 = v4131;

    // 0x140981451: xor r9, r10
    r9 = t52;

    // 0x14098145e: mov rax, rbx
    rax = v4086;

    // 0x140981468: xor rbx, r11
    rbx = t53;

    // 0x14098146b: imul rbx, r11
    rbx = t54;

    // 0x14098146f: mov rcx, rbx
    rcx = v4175;

    // 0x140981472: shr rcx, 0x3c
    rcx = t55;

    // 0x140981476: mov r10, rbx
    r10 = v4175;

    // 0x140981479: shr r10, 0x20
    r10 = t56;

    // 0x14098147d: shr r10, cl
    r10 = t57;

    // 0x140981480: xor r10, rbx
    r10 = t58;

    // 0x140981483: imul r10, r11
    r10 = t59;

    // 0x140981487: xor r10, r14
    r10 = t60;

    // 0x14098148a: mov r15, r14
    r15 = v4142;

    // 0x14098149e: mov rbx, rax
    rbx = v4155;

    // 0x1409814a1: xor rbx, r11
    rbx = t61;

    // 0x1409814a4: imul rbx, r11
    rbx = t62;

    // 0x1409814a8: mov rcx, rbx
    rcx = v4246;

    // 0x1409814ab: shr rcx, 0x3c
    rcx = t63;

    // 0x1409814af: mov r14, rbx
    r14 = v4246;

    // 0x1409814b2: shr r14, 0x20
    r14 = t64;

    // 0x1409814b6: shr r14, cl
    r14 = t65;

    // 0x1409814c3: xor rcx, r10
    rcx = t66;

    // 0x1409814c6: or rcx, r9
    rcx = t67;

    // 0x1409814c9: xor r14, rbx
    r14 = t68;

    // 0x1409814cc: imul r14, r11
    r14 = t69;

    // 0x1409814d0: xor r14, r15
    r14 = t70;

    // 0x1409814dd: xor r9, r14
    r9 = t71;

    // 0x1409814eb: mov r10, qword ptr [rbp - 0x30]
    r10 = v2936;

    // 0x1409814f5: or r9, rcx
    r9 = t72;

    // 0x1409814fd: sete cl
    rcx = t73;

    // 0x140981500: and ecx, r10d
    rcx = t74;

    // 0x14098150a: mov r11, r10
    r11 = v4333;

    // 0x140981518: mov r10, rcx
    r10 = v4356;

    // 0x14098151b: or r10, r9
    r10 = t75;

    // 0x14098152c: or rdx, qword ptr [rbp - 0x58]
    rdx = t76;

    // 0x140981530: setne dl
    rdx = t77;

    // 0x140981533: and dl, cl
    rdx = t78;

    // 0x14098153f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3884;

    // 0x140981543: or rcx, qword ptr [rbp - 0x60]
    rcx = v3795;

    // 0x14098154d: and al, dl
    rax = t79;

    // 0x140981558: movzx eax, al
    rax = t80;

    // 0x140981560: or rcx, r10
    rcx = v4391;

    // 0x14098156d: imul rax, rcx
    rax = t81;

    // 0x140981582: add rdx, rax
    rdx = t82;

    // 0x14098158f: imul rax, rcx
    rax = t83;

    // 0x14098159d: add rcx, rax
    rcx = t84;

    // 0x1409815c0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1409815c8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1409815d1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1409815e9: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1409815f8: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140981607: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140981613: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x140981658: mov rcx, rdi
    rcx = v4710;

    // 0x14098165e: imul rdx, rsi
    rdx = t85;

    // 0x140981662: lea rsi, [rdx + rdi]
    rsi = v4753;

    // 0x140981666: and rsi, r9
    rsi = t86;

    // 0x14098166d: mov rax, rdx
    rax = v4753;

    // 0x140981670: shr rax, 0x26
    rax = t87;

    // 0x140981677: adc edi, eax
    rdi = t88;

    // 0x140981679: shl rdi, 0x26
    rdi = t89;

    // 0x14098167d: or rdi, rsi
    rdi = t90;

    // 0x140981687: sub rcx, rdi
    rcx = t91;

    // 0x14098168a: mov r10, qword ptr [rbp - 0x40]
    r10 = v2849;

    // 0x14098168e: imul rcx, r10
    rcx = v4815;

    // 0x1409816a3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2864;

    // 0x1409816c8: imul rdi, r10
    rdi = v4852;

    // 0x1409816e6: imul r8, r11
    r8 = v4899;

    // 0x140981702: mov rcx, r15
    rcx = v4937;

    // 0x140981708: add rdx, r15
    rdx = v4753;

    // 0x14098170b: and rdx, r9
    rdx = t92;

    // 0x140981715: adc r15d, eax
    r15 = t93;

    // 0x140981718: shl r15, 0x26
    r15 = t94;

    // 0x14098171c: or r15, rdx
    r15 = t95;

    // 0x140981783: mov r8, rsi
    r8 = v5107;

    // 0x1409817a2: mov rsi, rdx
    rsi = v5091;

    // 0x1409817e6: sub r11, r15
    r11 = t96;

    // 0x1409817e9: imul r11, r10
    r11 = v5280;

    // 0x1409818b5: mov r13, qword ptr [rbp - 0xd8]
    r13 = v2807;

    // 0x1409818bf: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2792;

    // 0x1409818c3: mov rcx, rsi
    rcx = v5642;

    // 0x1409818e0: mov r10, qword ptr [rbp - 0x30]
    r10 = v2936;

    // 0x1409818e4: imul rax, r10
    rax = v5666;

    // 0x1409818e8: mov rcx, qword ptr [rbp - 0x20]
    rcx = v4682;

    // 0x140981918: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4617;

    // 0x14098191c: and edi, 1
    rdi = t97;

    // 0x140981922: mov r9, rsi
    r9 = v5642;

    // 0x140981925: imul rdx, rdi
    rdx = t98;

    // 0x140981929: mov r8, rdi
    r8 = v5733;

    // 0x14098193c: sub rsi, rdx
    rsi = t99;

    // 0x14098193f: sub rcx, rdx
    rcx = t100;

    // 0x140981942: mov rbx, qword ptr [rbp - 0x40]
    rbx = v2849;

    // 0x140981946: imul rcx, rbx
    rcx = v5781;

    // 0x14098194a: sub rsi, rcx
    rsi = t101;

    // 0x140981957: add rdi, rsi
    rdi = t102;

    // 0x14098195d: add rax, rdx
    rax = t103;

    // 0x140981960: add rax, rcx
    rax = t104;

    // 0x140981963: imul rdi, r10
    rdi = v5805;

    // 0x140981967: add rax, rdi
    rax = t105;

    // 0x140981994: imul rsi, r10
    rsi = v5877;

    // 0x1409819c7: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3056;

    // 0x1409819ce: xor rdx, rax
    rdx = t106;

    // 0x1409819d1: imul rdx, rax
    rdx = t107;

    // 0x1409819d5: mov rcx, rdx
    rcx = v5939;

    // 0x1409819d8: shr rcx, 0x3c
    rcx = t108;

    // 0x1409819dc: mov rsi, rdx
    rsi = v5939;

    // 0x1409819df: shr rsi, 0x20
    rsi = t109;

    // 0x1409819e3: shr rsi, cl
    rsi = t110;

    // 0x1409819e6: xor rsi, rdx
    rsi = t111;

    // 0x1409819e9: imul rsi, rax
    rsi = t112;

    // 0x1409819ed: xor rsi, qword ptr [rbp - 0x98]
    rsi = t113;

    // 0x140981a02: mov rdx, r8
    rdx = v5754;

    // 0x140981a09: mov r11, r8
    r11 = v5754;

    // 0x140981a0c: imul r11, rax
    r11 = t114;

    // 0x140981a1a: imul rdx, rax
    rdx = t115;

    // 0x140981a28: add rdi, rdx
    rdi = t116;

    // 0x140981a2b: add rdi, rsi
    rdi = t117;

    // 0x140981a35: sete al
    rax = t118;

    // 0x140981a38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3660;

    // 0x140981a3c: and ecx, eax
    rcx = t119;

    // 0x140981a42: imul rdi, rcx
    rdi = t120;

    // 0x140981a46: mov r10, rbx
    r10 = v5789;

    // 0x140981a4f: sub rdx, rdi
    rdx = t121;

    // 0x140981a5c: add rsi, rdx
    rsi = t122;

    // 0x140981a66: imul rsi, rax
    rsi = v6105;

    // 0x140981a78: mov r8, qword ptr [rbp - 0x78]
    r8 = v3631;

    // 0x140981a8d: mov r9, qword ptr [rbp - 0x68]
    r9 = v3399;

    // 0x140981a91: xor r9, rax
    r9 = v6169;

    // 0x140981a98: mov rcx, r9
    rcx = v6180;

    // 0x140981a9f: mov rbx, r9
    rbx = v6180;

    // 0x140981abb: lea rcx, [rdx + rbx]
    rcx = t123;

    // 0x140981abf: sub rcx, rsi
    rcx = t124;

    // 0x140981acc: add rax, rcx
    rax = t125;

    // 0x140981acf: imul rax, r8
    rax = v6250;

    // 0x140981ad3: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4053;

    // 0x140981aef: mov r15, qword ptr [rbp - 0x90]
    r15 = v3334;

    // 0x140981af6: xor r15, r14
    r15 = v6280;

    // 0x140981afd: mov rcx, r15
    rcx = v6291;

    // 0x140981b04: mov r10, r15
    r10 = v6291;

    // 0x140981b12: mov r8, qword ptr [rbp - 0x88]
    r8 = v3591;

    // 0x140981b35: lea rcx, [rdx + r10]
    rcx = t126;

    // 0x140981b39: sub rcx, rsi
    rcx = t127;

    // 0x140981b3c: sub rcx, rax
    rcx = t128;

    // 0x140981b49: add r12, rcx
    r12 = t129;

    // 0x140981b56: mov r10, qword ptr [rbp - 0x100]
    r10 = v4086;

    // 0x140981b5d: xor r10, r14
    r10 = t130;

    // 0x140981b60: imul r10, r14
    r10 = t131;

    // 0x140981b64: mov rcx, r10
    rcx = v6410;

    // 0x140981b67: shr rcx, 0x3c
    rcx = t132;

    // 0x140981b6b: mov r9, r10
    r9 = v6410;

    // 0x140981b6e: shr r9, 0x20
    r9 = t133;

    // 0x140981b72: shr r9, cl
    r9 = t134;

    // 0x140981b75: xor r9, r10
    r9 = t135;

    // 0x140981b78: imul r9, r14
    r9 = t136;

    // 0x140981b7c: xor r9, qword ptr [rbp - 0xf8]
    r9 = t137;

    // 0x140981b87: add r9, rdx
    r9 = t138;

    // 0x140981b8a: lea rcx, [rsi + rax]
    rcx = t139;

    // 0x140981b8e: sub rdx, rcx
    rdx = t140;

    // 0x140981b91: sub rdx, r12
    rdx = v6471;

    // 0x140981b9e: add r14, rdx
    r14 = t141;

    // 0x140981ba1: sub r9, rsi
    r9 = t142;

    // 0x140981ba4: sub r9, rax
    r9 = t143;

    // 0x140981ba7: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4376;

    // 0x140981bae: imul r14, rdx
    r14 = v6489;

    // 0x140981bb2: sub r9, r12
    r9 = v6505;

    // 0x140981bb5: sub r9, r14
    r9 = t144;

    // 0x140981bc2: add rax, r9
    rax = t145;

    // 0x140981bc5: mov rsi, r11
    rsi = v6014;

    // 0x140981bc8: add rsi, qword ptr [rbp - 0x70]
    rsi = t146;

    // 0x140981bcc: add rsi, rdi
    rsi = t147;

    // 0x140981bcf: add rsi, rcx
    rsi = t148;

    // 0x140981bd2: add rsi, r12
    rsi = v6563;

    // 0x140981bd5: add rsi, r14
    rsi = t149;

    // 0x140981bd8: mov r11, qword ptr [rbp - 0xc0]
    r11 = v4356;

    // 0x140981bdf: imul rax, r11
    rax = t150;

    // 0x140981bed: add rsi, rcx
    rsi = t151;

    // 0x140981bf0: add rsi, rax
    rsi = t152;

    // 0x140981bf3: mov r12, rsi
    r12 = v6603;

    // 0x140981c04: mov r10, r13
    r10 = v5633;

    // 0x140981c49: mov r15, rdi
    r15 = v6693;

    // 0x140981c53: imul rsi, qword ptr [rbp - 0x38]
    rsi = t153;

    // 0x140981c62: mov r8, qword ptr [rbp - 0x48]
    r8 = v4617;

    // 0x140981c66: imul rax, r8
    rax = t154;

    // 0x140981c6a: add rax, rcx
    rax = t155;

    // 0x140981c6d: sub rax, rsi
    rax = t156;

    // 0x140981c70: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6062;

    // 0x140981c74: imul rax, rdi
    rax = t157;

    // 0x140981c82: imul r9, r8
    r9 = t158;

    // 0x140981c86: mov rbx, rcx
    rbx = v6683;

    // 0x140981c90: add r9, rcx
    r9 = t159;

    // 0x140981c9c: mov r14, qword ptr [rbp - 0x60]
    r14 = v4710;

    // 0x140981ca3: sub r9, rsi
    r9 = t160;

    // 0x140981ca6: sub r9, rax
    r9 = t161;

    // 0x140981ca9: add r14, rbx
    r14 = v6754;

    // 0x140981cac: sub r14, rsi
    r14 = t162;

    // 0x140981caf: sub r14, rax
    r14 = t163;

    // 0x140981cb2: mov rcx, r8
    rcx = v6720;

    // 0x140981cb5: add rcx, rbx
    rcx = t164;

    // 0x140981cb8: sub rcx, rsi
    rcx = t165;

    // 0x140981cbb: sub rcx, rax
    rcx = t166;

    // 0x140981cbe: add rsi, r15
    rsi = t167;

    // 0x140981cc1: add rsi, rax
    rsi = t168;

    // 0x140981cc4: mov r15, qword ptr [rbp - 0x78]
    r15 = v6151;

    // 0x140981cc8: or r15, qword ptr [rbp - 0x88]
    r15 = v6883;

    // 0x140981ccf: mov rax, r15
    rax = v6885;

    // 0x140981cd2: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6113;

    // 0x140981cdd: imul r9, rax
    r9 = v6809;

    // 0x140981ce1: sub r14, r9
    r14 = t169;

    // 0x140981ce4: sub rcx, r9
    rcx = t170;

    // 0x140981ce7: add rsi, r9
    rsi = t171;

    // 0x140981cea: imul r14, rdx
    r14 = v6918;

    // 0x140981cee: sub rcx, r14
    rcx = t172;

    // 0x140981cf1: add rsi, r14
    rsi = t173;

    // 0x140981cf4: imul rcx, r11
    rcx = t174;

    // 0x140981cf8: add rsi, rcx
    rsi = t175;

    // 0x140981cfb: mov rax, qword ptr [rbp - 0xb0]
    rax = v2673;

    // 0x140981d09: mov rcx, rdi
    rcx = v6742;

    // 0x140981d0c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4643;

    // 0x140981d13: imul rcx, rdx
    rcx = t176;

    // 0x140981d25: imul r13, rcx
    r13 = t177;

    // 0x140981d33: imul r9, rcx
    r9 = t178;

    // 0x140981d37: add r13, rdx
    r13 = t179;

    // 0x140981d45: mov rsi, r9
    rsi = v7016;

    // 0x140981d48: sub rsi, rdx
    rsi = t180;

    // 0x140981d5c: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3399;

    // 0x140981d60: mov r14, rdi
    r14 = v7064;

    // 0x140981d63: xor r14, r8
    r14 = v7062;

    // 0x140981d6a: mov rcx, r14
    rcx = v7075;

    // 0x140981d71: mov rax, r14
    rax = v7075;

    // 0x140981d93: mov r14, rdi
    r14 = v7064;

    // 0x140981d96: xor r14, rdx
    r14 = v7124;

    // 0x140981d9d: mov rcx, r14
    rcx = v7135;

    // 0x140981da4: mov rdi, r14
    rdi = v7135;

    // 0x140981dcd: add r12, rsi
    r12 = t181;

    // 0x140981dd0: mov rcx, rbx
    rcx = v6894;

    // 0x140981dd3: imul r12, rbx
    r12 = v7199;

    // 0x140981dd7: add rax, rsi
    rax = t182;

    // 0x140981dda: sub rax, r12
    rax = t183;

    // 0x140981de7: add r14, rax
    r14 = t184;

    // 0x140981dea: imul r14, r15
    r14 = v7231;

    // 0x140981dee: mov r11, r15
    r11 = v6885;

    // 0x140981dfb: mov r10, qword ptr [rbp - 0x18]
    r10 = v6645;

    // 0x140981e0c: mov rax, qword ptr [rbp - 0xa8]
    rax = v4630;

    // 0x140981e13: imul rdx, rax
    rdx = t185;

    // 0x140981e17: lea rdi, [r15 + rax]
    rdi = t186;

    // 0x140981e1b: mov r8, rdi
    r8 = v7265;

    // 0x140981e1e: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5754;

    // 0x140981e22: imul r8, rbx
    r8 = t187;

    // 0x140981e26: add rdx, r15
    rdx = t188;

    // 0x140981e29: sub rdx, r8
    rdx = t189;

    // 0x140981e2c: or r11, qword ptr [rbp - 0x28]
    r11 = t190;

    // 0x140981e30: mov rax, r11
    rax = v7291;

    // 0x140981e33: or rax, rcx
    rax = t191;

    // 0x140981e3a: imul rdx, rax
    rdx = t192;

    // 0x140981e3e: mov rax, qword ptr [rbp - 0x20]
    rax = v4682;

    // 0x140981e42: add rax, r15
    rax = t193;

    // 0x140981e45: sub rax, r8
    rax = t194;

    // 0x140981e48: sub rax, rdx
    rax = t195;

    // 0x140981e4b: sub rdi, r8
    rdi = t196;

    // 0x140981e4e: sub rdi, rdx
    rdi = t197;

    // 0x140981e65: add r8, rcx
    r8 = t198;

    // 0x140981e68: add r8, rdx
    r8 = t199;

    // 0x140981e6b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4376;

    // 0x140981e72: imul rax, rdx
    rax = v7340;

    // 0x140981e76: sub rdi, rax
    rdi = t200;

    // 0x140981e79: add r8, rax
    r8 = t201;

    // 0x140981e7c: mov rax, qword ptr [rbp - 0xc0]
    rax = v4356;

    // 0x140981e83: imul rdi, rax
    rdi = t202;

    // 0x140981e87: add r8, rdi
    r8 = t203;

    // 0x140981e8a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x140981e95: add r13, r12
    r13 = t204;

    // 0x140981e98: add rsi, qword ptr [rbp - 0x90]
    rsi = v7047;

    // 0x140981e9f: sub rsi, r12
    rsi = t205;

    // 0x140981ea2: sub r9, r12
    r9 = t206;

    // 0x140981ea5: add r13, r14
    r13 = t207;

    // 0x140981ea8: sub rsi, r14
    rsi = t208;

    // 0x140981eab: sub r9, r14
    r9 = t209;

    // 0x140981eae: imul rsi, rdx
    rsi = v7490;

    // 0x140981eb2: add r13, rsi
    r13 = t210;

    // 0x140981eb5: sub r9, rsi
    r9 = t211;

    // 0x140981eb8: imul r9, rax
    r9 = t212;

    // 0x140981ebc: add r9, r13
    r9 = t213;

    // 0x140981ecd: imul rax, qword ptr [rbp - 0x128]
    rax = t214;

    // 0x140981edf: add rdx, rax
    rdx = t215;

    // 0x140981ee2: imul rdx, qword ptr [rbp - 0x80]
    rdx = t216;

    // 0x140981ef8: mov r8, qword ptr [rbp - 0xe0]
    r8 = v3056;

    // 0x140981eff: and rax, r8
    rax = t217;

    // 0x140981f02: add rax, rax
    rax = t218;

    // 0x140981f0f: lea rsi, [r8 + rdx]
    rsi = t219;

    // 0x140981f13: mov rdi, rsi
    rdi = v7601;

    // 0x140981f16: sub rsi, rax
    rsi = t220;

    // 0x140981f23: and rdi, rax
    rdi = t221;

    // 0x140981f26: mov r9, r8
    r9 = v7582;

    // 0x140981f29: shr r9, 0x26
    r9 = t222;

    // 0x140981f2d: shr r8, 0x25
    r8 = t223;

    // 0x140981f31: and r8d, 0x3f4c1b1
    r8 = t224;

    // 0x140981f3b: adc r9d, 0
    r9 = t225;

    // 0x140981f3f: and rsi, rax
    rsi = t226;

    // 0x140981f45: sbb r9d, r8d
    r9 = t227;

    // 0x140981f48: add r9d, 0x3fa60d8
    r9 = t228;

    // 0x140981f4f: shl r9, 0x26
    r9 = t229;

    // 0x140981f53: or r9, rsi
    r9 = t230;

    // 0x140981f56: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6113;

    // 0x140981f5a: or rsi, rbx
    rsi = t231;

    // 0x140981f5d: or rsi, r11
    rsi = t232;

    // 0x140981f60: mov rdi, qword ptr [rbp - 0x60]
    rdi = v4710;

    // 0x140981f64: mov rcx, rdi
    rcx = v7726;

    // 0x140981f67: mov r13, qword ptr [rbp - 0x138]
    r13 = v4669;

    // 0x140981f6e: or rcx, r13
    rcx = v7730;

    // 0x140981f71: lea rax, [rdi + r13]
    rax = v7730;

    // 0x140981f75: mov rdx, rax
    rdx = v7739;

    // 0x140981f7b: mov r11, qword ptr [rbp - 0x140]
    r11 = v4656;

    // 0x140981f82: sub r11, r9
    r11 = t233;

    // 0x140981f85: mov r14, rsi
    r14 = v7719;

    // 0x140981f88: imul r14, r11
    r14 = t234;

    // 0x140981f96: mov rcx, rdi
    rcx = v7726;

    // 0x140981f9c: and rdx, r10
    rdx = t235;

    // 0x140981fa3: mov r8, r13
    r8 = v7730;

    // 0x140981fa6: shr r8, 0x29
    r8 = t236;

    // 0x140981fad: or r12d, r8d
    r12 = t237;

    // 0x140981fb3: adc edi, r8d
    rdi = t238;

    // 0x140981fbc: sbb edi, r12d
    rdi = t239;

    // 0x140981fbf: shl rdi, 0x29
    rdi = t240;

    // 0x140981fc3: sub rax, r9
    rax = t241;

    // 0x140981fc6: sub rax, r14
    rax = t242;

    // 0x140981fc9: add rax, rdi
    rax = t243;

    // 0x140981fcc: lea rcx, [r14 + r9]
    rcx = t244;

    // 0x140981fd0: mov rdx, r11
    rdx = v7753;

    // 0x140981fd3: sub rdx, r14
    rdx = t245;

    // 0x140981fd6: mov r11, qword ptr [rbp - 0xb8]
    r11 = v4376;

    // 0x140981fdd: imul rax, r11
    rax = v7875;

    // 0x140981fe1: add rcx, rax
    rcx = t246;

    // 0x140981fe4: sub rdx, rax
    rdx = t247;

    // 0x140981fe7: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4356;

    // 0x140981fee: imul rdx, r10
    rdx = t248;

    // 0x140981ff2: add rdx, rcx
    rdx = t249;

    // 0x140981ff5: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14098200b: mov rax, qword ptr [rbp - 0x120]
    rax = v5091;

    // 0x140982028: mov rdx, rcx
    rdx = v7978;

    // 0x14098202b: imul rdx, rbx
    rdx = t250;

    // 0x140982039: imul rax, rdx
    rax = t251;

    // 0x140982047: imul rdi, rdx
    rdi = t252;

    // 0x14098204b: add rax, rcx
    rax = t253;

    // 0x14098204e: sub rdi, rcx
    rdi = t254;

    // 0x140982051: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5042;

    // 0x140982058: add rcx, rdi
    rcx = v8011;

    // 0x14098205b: add rdi, qword ptr [rbp - 0x90]
    rdi = v8011;

    // 0x140982062: mov r9, qword ptr [rbp - 0x28]
    r9 = v6062;

    // 0x140982066: imul rcx, r9
    rcx = t255;

    // 0x14098206a: add rax, rcx
    rax = t256;

    // 0x14098206d: sub rdi, rcx
    rdi = t257;

    // 0x140982070: mov rcx, qword ptr [rbp - 0x160]
    rcx = v4391;

    // 0x140982077: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6896;

    // 0x14098207b: or rdx, rcx
    rdx = t258;

    // 0x14098207e: imul rdi, rdx
    rdi = t259;

    // 0x140982082: add rdi, rax
    rdi = t260;

    // 0x14098208d: mov rax, qword ptr [rbp - 0x150]
    rax = v4574;

    // 0x14098209c: mov rax, qword ptr [rbp - 0x98]
    rax = v6683;

    // 0x1409820a3: add rax, r13
    rax = t261;

    // 0x1409820a6: or rsi, rcx
    rsi = t262;

    // 0x1409820a9: imul rsi, rax
    rsi = t263;

    // 0x1409820ad: add rsi, qword ptr [rbp - 0xa0]
    rsi = t264;

    // 0x1409820bc: mov rax, qword ptr [rbp - 0x158]
    rax = v4589;

    // 0x1409820d5: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v2807;

    // 0x1409820df: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4682;

    // 0x1409820e3: sub rdx, rax
    rdx = t265;

    // 0x1409820f0: add rcx, rdx
    rcx = t266;

    // 0x1409820f3: mov dl, byte ptr [rbp - 1]
    rdx = t267;

    // 0x1409820f6: or dl, byte ptr [rbp - 2]
    rdx = t267;

    // 0x1409820ff: or rdx, r10
    rdx = v7917;

    // 0x140982102: imul rdx, rcx
    rdx = t268;

    // 0x140982113: add rcx, rdx
    rcx = t269;

    // 0x140982146: mov rcx, qword ptr [rbp - 0x168]
    rcx = v4695;

    // 0x14098214d: imul rdx, rcx
    rdx = t270;

    // 0x140982151: add rdx, r15
    rdx = t271;

    // 0x140982154: mov rsi, qword ptr [rbp - 0x148]
    rsi = v4937;

    // 0x14098215b: add rsi, r15
    rsi = v7249;

    // 0x14098215e: add r15, rcx
    r15 = t272;

    // 0x140982161: imul rax, rbx
    rax = t273;

    // 0x140982165: sub rdx, rax
    rdx = t274;

    // 0x140982168: sub rsi, rax
    rsi = t275;

    // 0x14098216b: mov rcx, rsi
    rcx = v8321;

    // 0x14098216e: sub r15, rax
    r15 = t276;

    // 0x140982171: add rax, qword ptr [rbp - 0xa8]
    rax = t277;

    // 0x140982178: mov r8, qword ptr [rbp - 0x68]
    r8 = v7300;

    // 0x14098217c: imul rdx, r8
    rdx = t278;

    // 0x140982180: sub rcx, rdx
    rcx = t279;

    // 0x140982183: sub r15, rdx
    r15 = t280;

    // 0x140982186: add rax, rdx
    rax = t281;

    // 0x140982189: imul rcx, r11
    rcx = v8353;

    // 0x14098218d: sub r15, rcx
    r15 = t282;

    // 0x140982190: add rax, rcx
    rax = t283;

    // 0x140982193: imul r15, r10
    r15 = t284;

    // 0x140982197: add rax, r15
    rax = t285;

    // 0x1409821ac: add rcx, qword ptr [rbp - 0x30]
    rcx = t286;

    // 0x1409821b0: imul rcx, r9
    rcx = t287;

    // 0x1409821be: sub rax, rcx
    rax = t288;

    // 0x1409821c1: imul rax, qword ptr [rbp - 0x10]
    rax = v8436;

    // 0x1409821c6: add rax, rcx
    rax = t289;

    // 0x1409821c9: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6220;

    // 0x1409821cd: sub rdx, rax
    rdx = t290;

    // 0x1409821da: add rcx, rdx
    rcx = t291;

    // 0x1409821dd: imul rcx, qword ptr [rbp - 0x78]
    rcx = v8468;

    // 0x1409821e2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6353;

    // 0x1409821e6: sub rdx, rax
    rdx = t292;

    // 0x1409821e9: sub rdx, rcx
    rdx = t293;

    // 0x1409821ec: mov rsi, rdx
    rsi = v8490;

    // 0x1409821f9: add rdx, rsi
    rdx = t294;

    // 0x140982204: add rax, qword ptr [rbp - 0x70]
    rax = t295;

    // 0x140982208: add rax, rcx
    rax = t296;

    // 0x140982215: add rcx, rax
    rcx = t297;

    // 0x140982218: add rcx, rdx
    rcx = v8532;

    // 0x140982234: imul rsi, rbx
    rsi = t298;

    // 0x140982249: imul rdx, rbx
    rdx = t299;

    // 0x140982257: add rax, rdx
    rax = t300;

    // 0x14098225a: imul rax, r8
    rax = t301;

    // 0x14098225e: sub rdx, rax
    rdx = t302;

    // 0x14098226b: add rcx, rdx
    rcx = t303;

    // 0x14098226e: imul rcx, r11
    rcx = v8611;

    // 0x140982272: sub rdx, rcx
    rdx = t304;

    // 0x140982275: mov rdi, rdx
    rdi = v8623;

    // 0x140982282: add rdx, rdi
    rdx = t305;

    // 0x140982285: imul rdx, r10
    rdx = t306;

    // 0x140982289: add rsi, qword ptr [rbp - 0xe8]
    rsi = t307;

    // 0x140982290: add rsi, rax
    rsi = t308;

    // 0x140982293: add rsi, rcx
    rsi = t309;

    // 0x140982296: add rsi, rdx
    rsi = t310;

    // 0x1409822a3: add rax, rsi
    rax = t311;

    // 0x1409822a6: add rax, qword ptr [rbp - 0x50]
    rax = t312;

    // 0x1409822b1: pop rbp
    rbp = v2057;

    // 0x1403959a5: mov rsp, r12
    rsp = v7931;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6966;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7429;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7530;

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
    r9 = v7923;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8074;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8093;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8127;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8146;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8229;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8401;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8729;

    // 0x14014ff7b: mov rax, rcx
    rax = v8723;

    // 0x14014ff88: mov r10, rsi
    r10 = v8857;

    // 0x14014ff8b: imul r10, r8
    r10 = t313;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8865;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t314;

    // 0x14014ff96: mov rcx, r10
    rcx = v8865;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t315;

    // 0x14014ff9d: shr rbx, cl
    rbx = t316;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8779;

    // 0x14014ffa3: xor rbx, r10
    rbx = t317;

    // 0x14014ffa6: imul rbx, r8
    rbx = t318;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t319;

    // 0x14014ffad: shl rax, 0x30
    rax = t320;

    // 0x14014ffb1: or rax, r9
    rax = t321;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t322;

    // 0x14014ffc9: neg rcx
    rcx = t323;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t324;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t325;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t326;

    // 0x14014fff8: imul rdx, rbx
    rdx = t327;

    // 0x140150003: sub r9, rdx
    r9 = t328;

    // 0x140150006: mov rdx, rax
    rdx = v8921;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t329;
    *(uint8_t*)0x7fff001fee4e = t330;
    *(uint8_t*)0x7fff001fee4d = t331;
    *(uint8_t*)0x7fff001fee4c = t332;
    *(uint8_t*)0x7fff001fee4b = t333;
    *(uint8_t*)0x7fff001fee4a = t334;
    *(uint8_t*)0x7fff001fee49 = t335;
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
    *(uint8_t*)0x7fff001fee77 = t336;
    *(uint8_t*)0x7fff001fee76 = t337;
    *(uint8_t*)0x7fff001fee75 = t338;
    *(uint8_t*)0x7fff001fee74 = t339;
    *(uint8_t*)0x7fff001fee73 = t340;
    *(uint8_t*)0x7fff001fee72 = t341;
    *(uint8_t*)0x7fff001fee71 = t342;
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
    *(uint8_t*)0x7fff001fee97 = t343;
    *(uint8_t*)0x7fff001fee96 = t344;
    *(uint8_t*)0x7fff001fee95 = t345;
    *(uint8_t*)0x7fff001fee94 = t346;
    *(uint8_t*)0x7fff001fee93 = t347;
    *(uint8_t*)0x7fff001fee92 = t348;
    *(uint8_t*)0x7fff001fee91 = t349;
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
    *(uint8_t*)0x7fff001feecf = t350;
    *(uint8_t*)0x7fff001feece = t351;
    *(uint8_t*)0x7fff001feecd = t352;
    *(uint8_t*)0x7fff001feecc = t353;
    *(uint8_t*)0x7fff001feecb = t354;
    *(uint8_t*)0x7fff001feeca = t355;
    *(uint8_t*)0x7fff001feec9 = t356;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t357;
    *(uint8_t*)0x7fff001fee26 = t358;
    *(uint8_t*)0x7fff001fee25 = t359;
    *(uint8_t*)0x7fff001fee24 = t360;
    *(uint8_t*)0x7fff001fee23 = t361;
    *(uint8_t*)0x7fff001fee22 = t362;
    *(uint8_t*)0x7fff001fee21 = t363;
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
    *(uint8_t*)0x7fff001fef2f = t364;
    *(uint8_t*)0x7fff001fef2e = t365;
    *(uint8_t*)0x7fff001fef2d = t366;
    *(uint8_t*)0x7fff001fef2c = t367;
    *(uint8_t*)0x7fff001fef2b = t368;
    *(uint8_t*)0x7fff001fef2a = t369;
    *(uint8_t*)0x7fff001fef29 = t370;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t371;
    *(uint8_t*)0x7fff001fef3e = t372;
    *(uint8_t*)0x7fff001fef3d = t373;
    *(uint8_t*)0x7fff001fef3c = t374;
    *(uint8_t*)0x7fff001fef3b = t375;
    *(uint8_t*)0x7fff001fef3a = t376;
    *(uint8_t*)0x7fff001fef39 = t377;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t378;
    *(uint8_t*)0x7fff001fef46 = t379;
    *(uint8_t*)0x7fff001fef45 = t380;
    *(uint8_t*)0x7fff001fef44 = t381;
    *(uint8_t*)0x7fff001fef43 = t382;
    *(uint8_t*)0x7fff001fef42 = t383;
    *(uint8_t*)0x7fff001fef41 = t384;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t385;
    *(uint8_t*)0x7fff001fef66 = t386;
    *(uint8_t*)0x7fff001fef65 = t387;
    *(uint8_t*)0x7fff001fef64 = t388;
    *(uint8_t*)0x7fff001fef63 = t389;
    *(uint8_t*)0x7fff001fef62 = t390;
    *(uint8_t*)0x7fff001fef61 = t391;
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
    *(uint8_t*)0x7fff001fef97 = t392;
    *(uint8_t*)0x7fff001fef96 = t393;
    *(uint8_t*)0x7fff001fef95 = t394;
    *(uint8_t*)0x7fff001fef94 = t395;
    *(uint8_t*)0x7fff001fef93 = t396;
    *(uint8_t*)0x7fff001fef92 = t397;
    *(uint8_t*)0x7fff001fef91 = t398;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t399;
    *(uint8_t*)0x7fff001fef9e = t400;
    *(uint8_t*)0x7fff001fef9d = t401;
    *(uint8_t*)0x7fff001fef9c = t402;
    *(uint8_t*)0x7fff001fef9b = t403;
    *(uint8_t*)0x7fff001fef9a = t404;
    *(uint8_t*)0x7fff001fef99 = t405;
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
    *(uint8_t*)0x7fff001fefb7 = t406;
    *(uint8_t*)0x7fff001fefb6 = t407;
    *(uint8_t*)0x7fff001fefb5 = t408;
    *(uint8_t*)0x7fff001fefb4 = t409;
    *(uint8_t*)0x7fff001fefb3 = t410;
    *(uint8_t*)0x7fff001fefb2 = t411;
    *(uint8_t*)0x7fff001fefb1 = t412;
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

    // 0x14042cbbc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e97590: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e975a1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140980fcd: push rbp
    *(uint8_t*)0x7fff001fee37 = t385;
    *(uint8_t*)0x7fff001fee36 = t386;
    *(uint8_t*)0x7fff001fee35 = t387;
    *(uint8_t*)0x7fff001fee34 = t388;
    *(uint8_t*)0x7fff001fee33 = t389;
    *(uint8_t*)0x7fff001fee32 = t390;
    *(uint8_t*)0x7fff001fee31 = t391;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140980fe8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2794;

    // 0x14098100e: cmp r13, rax
    *(bytes<0>*)<sym> = 0x453631084b84c00f;

    // 0x140981021: cmp r13, rax
    *(bytes<0>*)<sym> = 0x453631084b84c010;

    // 0x140981028: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2849;

    // 0x140981036: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2864;

    // 0x140981058: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x37e85eddb411fdfb;

    // 0x14098105b: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x14098106b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x37e85eddb411fdfc;

    // 0x140981072: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2936;

    // 0x140981079: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2949;

    // 0x14098107d: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xf0;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x14098112b: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = t413;
    *(uint8_t*)0x7fff001fed56 = t414;
    *(uint8_t*)0x7fff001fed55 = t415;
    *(uint8_t*)0x7fff001fed54 = t416;
    *(uint8_t*)0x7fff001fed53 = t417;
    *(uint8_t*)0x7fff001fed52 = t418;
    *(uint8_t*)0x7fff001fed51 = t419;
    *(uint64_t*)0x7fff001fed50 = v3056;

    // 0x14098115a: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t420;
    *(uint8_t*)0x7fff001fed9e = t421;
    *(uint8_t*)0x7fff001fed9d = t422;
    *(uint8_t*)0x7fff001fed9c = t423;
    *(uint8_t*)0x7fff001fed9b = t424;
    *(uint8_t*)0x7fff001fed9a = t425;
    *(uint8_t*)0x7fff001fed99 = t426;
    *(uint64_t*)0x7fff001fed98 = v3141;

    // 0x140981199: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t427;
    *(uint8_t*)0x7fff001fedde = t428;
    *(uint8_t*)0x7fff001feddd = t429;
    *(uint8_t*)0x7fff001feddc = t430;
    *(uint8_t*)0x7fff001feddb = t431;
    *(uint8_t*)0x7fff001fedda = t432;
    *(uint8_t*)0x7fff001fedd9 = t433;
    *(uint64_t*)0x7fff001fedd8 = v3305;

    // 0x14098128b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3591;

    // 0x1409812a1: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v3613;

    // 0x1409812a8: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3631;

    // 0x1409812be: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3660;

    // 0x1409812cf: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3399;

    // 0x1409812f8: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3557;

    // 0x14098132e: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3795;

    // 0x140981346: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3334;

    // 0x140981375: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3884;

    // 0x140981380: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = 0xb2;
    *(uint8_t*)0x7fff001fed2e = 0x72;
    *(uint8_t*)0x7fff001fed2d = 0x50;
    *(uint8_t*)0x7fff001fed2c = 0x6e;
    *(uint8_t*)0x7fff001fed2b = 0x17;
    *(uint8_t*)0x7fff001fed2a = 0x19;
    *(uint8_t*)0x7fff001fed29 = 0x9d;
    *(uint64_t*)0x7fff001fed28 = v3573;

    // 0x140981397: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3933;

    // 0x140981404: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = 0xd;
    *(uint8_t*)0x7fff001fed46 = 0x61;
    *(uint8_t*)0x7fff001fed45 = 0xdf;
    *(uint8_t*)0x7fff001fed44 = 0x60;
    *(uint8_t*)0x7fff001fed43 = 0x18;
    *(uint8_t*)0x7fff001fed42 = 0x26;
    *(uint8_t*)0x7fff001fed41 = 0x80;
    *(uint64_t*)0x7fff001fed40 = v4053;

    // 0x140981461: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = t434;
    *(uint8_t*)0x7fff001fed36 = t435;
    *(uint8_t*)0x7fff001fed35 = t436;
    *(uint8_t*)0x7fff001fed34 = t437;
    *(uint8_t*)0x7fff001fed33 = t438;
    *(uint8_t*)0x7fff001fed32 = t439;
    *(uint8_t*)0x7fff001fed31 = t440;
    *(uint64_t*)0x7fff001fed30 = v4086;

    // 0x14098148d: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = t441;
    *(uint8_t*)0x7fff001fed3e = t442;
    *(uint8_t*)0x7fff001fed3d = t443;
    *(uint8_t*)0x7fff001fed3c = t444;
    *(uint8_t*)0x7fff001fed3b = t445;
    *(uint8_t*)0x7fff001fed3a = t446;
    *(uint8_t*)0x7fff001fed39 = t447;
    *(uint64_t*)0x7fff001fed38 = v4142;

    // 0x1409814e8: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xe0;

    // 0x140981500: and ecx, r10d
    *(bytes<0>*)<sym> = t448;

    // 0x140981503: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t449;
    *(uint8_t*)0x7fff001fed76 = t450;
    *(uint8_t*)0x7fff001fed75 = t451;
    *(uint8_t*)0x7fff001fed74 = t452;
    *(uint8_t*)0x7fff001fed73 = t453;
    *(uint8_t*)0x7fff001fed72 = t454;
    *(uint8_t*)0x7fff001fed71 = t455;
    *(uint64_t*)0x7fff001fed70 = v4356;

    // 0x140981511: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4376;

    // 0x14098151e: mov qword ptr [rbp - 0x160], r10
    *(uint8_t*)0x7fff001fecd7 = t456;
    *(uint8_t*)0x7fff001fecd6 = t457;
    *(uint8_t*)0x7fff001fecd5 = t458;
    *(uint8_t*)0x7fff001fecd4 = t459;
    *(uint8_t*)0x7fff001fecd3 = t460;
    *(uint8_t*)0x7fff001fecd2 = t461;
    *(uint8_t*)0x7fff001fecd1 = t462;
    *(uint64_t*)0x7fff001fecd0 = v4391;

    // 0x140981547: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4454;

    // 0x14098154f: or qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4454;

    // 0x140981558: movzx eax, al
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x140981571: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t465;
    *(uint8_t*)0x7fff001fed0e = t466;
    *(uint8_t*)0x7fff001fed0d = t467;
    *(uint8_t*)0x7fff001fed0c = t468;
    *(uint8_t*)0x7fff001fed0b = t469;
    *(uint8_t*)0x7fff001fed0a = t470;
    *(uint8_t*)0x7fff001fed09 = t471;
    *(uint64_t*)0x7fff001fed08 = v4524;

    // 0x1409815a9: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4574;

    // 0x1409815b9: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v4589;

    // 0x1409815c4: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x34;
    *(uint8_t*)0x7fff001fedc6 = 0xbe;
    *(uint8_t*)0x7fff001fedc5 = 0xa3;
    *(uint8_t*)0x7fff001fedc4 = 0x45;
    *(uint8_t*)0x7fff001fedc3 = 0x67;
    *(uint8_t*)0x7fff001fedc2 = 0xa3;
    *(uint8_t*)0x7fff001fedc1 = 0xf3;
    *(uint64_t*)0x7fff001fedc0 = v4604;

    // 0x1409815cd: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t472;
    *(uint8_t*)0x7fff001fedee = t473;
    *(uint8_t*)0x7fff001feded = t474;
    *(uint8_t*)0x7fff001fedec = t475;
    *(uint8_t*)0x7fff001fedeb = t476;
    *(uint8_t*)0x7fff001fedea = t477;
    *(uint8_t*)0x7fff001fede9 = t478;
    *(uint64_t*)0x7fff001fede8 = v4617;

    // 0x1409815d6: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t479;
    *(uint8_t*)0x7fff001fed8e = t480;
    *(uint8_t*)0x7fff001fed8d = t481;
    *(uint8_t*)0x7fff001fed8c = t482;
    *(uint8_t*)0x7fff001fed8b = t483;
    *(uint8_t*)0x7fff001fed8a = t484;
    *(uint8_t*)0x7fff001fed89 = t485;
    *(uint64_t*)0x7fff001fed88 = v4630;

    // 0x1409815e2: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v4643;

    // 0x1409815f1: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t486;
    *(uint8_t*)0x7fff001fecf6 = t487;
    *(uint8_t*)0x7fff001fecf5 = t488;
    *(uint8_t*)0x7fff001fecf4 = t489;
    *(uint8_t*)0x7fff001fecf3 = t490;
    *(uint8_t*)0x7fff001fecf2 = t491;
    *(uint8_t*)0x7fff001fecf1 = t492;
    *(uint64_t*)0x7fff001fecf0 = v4656;

    // 0x140981600: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t493;
    *(uint8_t*)0x7fff001fecfe = t494;
    *(uint8_t*)0x7fff001fecfd = t495;
    *(uint8_t*)0x7fff001fecfc = t496;
    *(uint8_t*)0x7fff001fecfb = t497;
    *(uint8_t*)0x7fff001fecfa = t498;
    *(uint8_t*)0x7fff001fecf9 = t499;
    *(uint64_t*)0x7fff001fecf8 = v4669;

    // 0x14098160f: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t500;
    *(uint8_t*)0x7fff001fee16 = t501;
    *(uint8_t*)0x7fff001fee15 = t502;
    *(uint8_t*)0x7fff001fee14 = t503;
    *(uint8_t*)0x7fff001fee13 = t504;
    *(uint8_t*)0x7fff001fee12 = t505;
    *(uint8_t*)0x7fff001fee11 = t506;
    *(uint64_t*)0x7fff001fee10 = v4682;

    // 0x14098161b: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t507;
    *(uint8_t*)0x7fff001fecce = t508;
    *(uint8_t*)0x7fff001feccd = t509;
    *(uint8_t*)0x7fff001feccc = t510;
    *(uint8_t*)0x7fff001feccb = t511;
    *(uint8_t*)0x7fff001fecca = t512;
    *(uint8_t*)0x7fff001fecc9 = t513;
    *(uint64_t*)0x7fff001fecc8 = v4695;

    // 0x140981654: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v4710;

    // 0x140981674: cmp rsi, rcx
    *(bytes<0>*)<sym> = v4759;

    // 0x140981677: adc edi, eax
    *(bytes<0>*)<sym> = t514;

    // 0x1409816fb: mov qword ptr [rbp - 0x148], r15
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4937;

    // 0x140981712: cmp rdx, rcx
    *(bytes<0>*)<sym> = v4967;

    // 0x140981715: adc r15d, eax
    *(bytes<0>*)<sym> = t515;

    // 0x14098171f: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0xcc;
    *(uint8_t*)0x7fff001fed5e = 0x6e;
    *(uint8_t*)0x7fff001fed5d = 0x25;
    *(uint8_t*)0x7fff001fed5c = 0xa;
    *(uint8_t*)0x7fff001fed5b = 0x89;
    *(uint8_t*)0x7fff001fed5a = 0xe7;
    *(uint8_t*)0x7fff001fed59 = 0x5e;
    *(uint64_t*)0x7fff001fed58 = v2807;

    // 0x140981745: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v5042;

    // 0x140981786: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x99;
    *(uint8_t*)0x7fff001fed19 = 0xd3;
    *(uint64_t*)0x7fff001fed18 = v5107;

    // 0x14098178d: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1409817a5: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x99;
    *(uint8_t*)0x7fff001fed11 = 0xd3;
    *(uint64_t*)0x7fff001fed10 = v5091;

    // 0x14098180d: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140981818: cmp di, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098183c: mov dword ptr [rbp - 0xcc], r13d
    *(uint8_t*)0x7fff001fed67 = 0x99;
    *(uint8_t*)0x7fff001fed66 = 0xd3;
    *(uint8_t*)0x7fff001fed65 = 0x98;
    *(uint8_t*)0x7fff001fed64 = 0x63;
    *(uint32_t*)0x7fff001fed64 = 0x99d39863;

    // 0x140981856: cmp r9w, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140981861: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140981871: cmp cx, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14098187d: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409818a7: mov dword ptr [r11 + r15], edx
    *(uint8_t*)0x7fff001fed6b = 0x63;
    *(uint8_t*)0x7fff001fed6a = 0x98;
    *(uint8_t*)0x7fff001fed69 = 0xd3;
    *(uint8_t*)0x7fff001fed68 = 0x99;
    *(uint32_t*)0x7fff001fed68 = 0x6398d399;

    // 0x1409818ec: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff097 = t516;
    *(uint8_t*)0x7fff001ff096 = t517;
    *(uint8_t*)0x7fff001ff095 = t518;
    *(uint8_t*)0x7fff001ff094 = t519;
    *(uint8_t*)0x7fff001ff093 = t520;
    *(uint8_t*)0x7fff001ff092 = t521;
    *(uint8_t*)0x7fff001ff091 = t522;
    *(uint64_t*)0x7fff001ff090 = v5680;

    // 0x14098191c: and edi, 1
    *(bytes<0>*)<sym> = t523;

    // 0x1409819b9: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5907;

    // 0x1409819f4: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t524;
    *(uint8_t*)0x7fff001fee06 = t525;
    *(uint8_t*)0x7fff001fee05 = t526;
    *(uint8_t*)0x7fff001fee04 = t527;
    *(uint8_t*)0x7fff001fee03 = t528;
    *(uint8_t*)0x7fff001fee02 = t529;
    *(uint8_t*)0x7fff001fee01 = t530;
    *(uint64_t*)0x7fff001fee00 = v5979;

    // 0x140981a05: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t531;
    *(uint8_t*)0x7fff001fedfe = t532;
    *(uint8_t*)0x7fff001fedfd = t533;
    *(uint8_t*)0x7fff001fedfc = t534;
    *(uint8_t*)0x7fff001fedfb = t535;
    *(uint8_t*)0x7fff001fedfa = t536;
    *(uint8_t*)0x7fff001fedf9 = t537;
    *(uint64_t*)0x7fff001fedf8 = v5754;

    // 0x140981a30: cmp qword ptr [rbp - 0x58], 0
    *(bytes<0>*)<sym> = v3305;

    // 0x140981a3c: and ecx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x140981a3e: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t539;
    *(uint8_t*)0x7fff001fee0e = t540;
    *(uint8_t*)0x7fff001fee0d = t541;
    *(uint8_t*)0x7fff001fee0c = t542;
    *(uint8_t*)0x7fff001fee0b = t543;
    *(uint8_t*)0x7fff001fee0a = t544;
    *(uint8_t*)0x7fff001fee09 = t545;
    *(uint64_t*)0x7fff001fee08 = v6062;

    // 0x140981a62: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6113;

    // 0x140981a6a: cmp qword ptr [rbp - 0x18], 0
    *(bytes<0>*)<sym> = v4454;

    // 0x140981a7f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6151;

    // 0x140981ab7: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x33;
    *(uint8_t*)0x7fff001fedde = 0x72;
    *(uint8_t*)0x7fff001feddd = 0xb5;
    *(uint8_t*)0x7fff001feddc = 0x6a;
    *(uint8_t*)0x7fff001feddb = 0x43;
    *(uint8_t*)0x7fff001fedda = 0x3b;
    *(uint8_t*)0x7fff001fedd9 = 0x23;
    *(uint64_t*)0x7fff001fedd8 = v6220;

    // 0x140981b1c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6324;

    // 0x140981b31: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x25;
    *(uint8_t*)0x7fff001fedf6 = 0x5c;
    *(uint8_t*)0x7fff001fedf5 = 0x54;
    *(uint8_t*)0x7fff001fedf4 = 0x29;
    *(uint8_t*)0x7fff001fedf3 = 0xfe;
    *(uint8_t*)0x7fff001fedf2 = 0x39;
    *(uint8_t*)0x7fff001fedf1 = 0x8d;
    *(uint64_t*)0x7fff001fedf0 = v6353;

    // 0x140981bf6: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t546;
    *(uint8_t*)0x7fff001fede6 = t547;
    *(uint8_t*)0x7fff001fede5 = t548;
    *(uint8_t*)0x7fff001fede4 = t549;
    *(uint8_t*)0x7fff001fede3 = t550;
    *(uint8_t*)0x7fff001fede2 = t551;
    *(uint8_t*)0x7fff001fede1 = t552;
    *(uint64_t*)0x7fff001fede0 = v6603;

    // 0x140981c1b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0xdb;
    *(uint8_t*)0x7fff001fee1e = 0xa6;
    *(uint8_t*)0x7fff001fee1d = 0xe;
    *(uint8_t*)0x7fff001fee1c = 0xac;
    *(uint8_t*)0x7fff001fee1b = 0x30;
    *(uint8_t*)0x7fff001fee1a = 0x66;
    *(uint8_t*)0x7fff001fee19 = 0xdf;
    *(uint64_t*)0x7fff001fee18 = v6645;

    // 0x140981c4c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x5c;
    *(uint8_t*)0x7fff001fed96 = 0xd7;
    *(uint8_t*)0x7fff001fed95 = 0x7c;
    *(uint8_t*)0x7fff001fed94 = 0xf0;
    *(uint8_t*)0x7fff001fed93 = 0x56;
    *(uint8_t*)0x7fff001fed92 = 0x6b;
    *(uint8_t*)0x7fff001fed91 = 0xa;
    *(uint64_t*)0x7fff001fed90 = v6693;

    // 0x140981c89: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xa3;
    *(uint8_t*)0x7fff001fed9e = 0x28;
    *(uint8_t*)0x7fff001fed9d = 0x83;
    *(uint8_t*)0x7fff001fed9c = 0xf;
    *(uint8_t*)0x7fff001fed9b = 0xa9;
    *(uint8_t*)0x7fff001fed9a = 0x94;
    *(uint8_t*)0x7fff001fed99 = 0xf5;
    *(uint64_t*)0x7fff001fed98 = v6683;

    // 0x140981cd9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6896;

    // 0x140981d02: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t553;
    *(uint8_t*)0x7fff001fee46 = t554;
    *(uint8_t*)0x7fff001fee45 = t555;
    *(uint8_t*)0x7fff001fee44 = t556;
    *(uint8_t*)0x7fff001fee43 = t557;
    *(uint8_t*)0x7fff001fee42 = t558;
    *(uint8_t*)0x7fff001fee41 = t559;
    *(uint64_t*)0x7fff001fee40 = v6611;

    // 0x140981d05: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t560;
    *(uint8_t*)0x7fff001fee4e = t561;
    *(uint8_t*)0x7fff001fee4d = t562;
    *(uint8_t*)0x7fff001fee4c = t563;
    *(uint8_t*)0x7fff001fee4b = t564;
    *(uint8_t*)0x7fff001fee4a = t565;
    *(uint8_t*)0x7fff001fee49 = t566;
    *(uint64_t*)0x7fff001fee48 = v6966;

    // 0x140981e36: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t567;
    *(uint8_t*)0x7fff001fedce = t568;
    *(uint8_t*)0x7fff001fedcd = t569;
    *(uint8_t*)0x7fff001fedcc = t570;
    *(uint8_t*)0x7fff001fedcb = t571;
    *(uint8_t*)0x7fff001fedca = t572;
    *(uint8_t*)0x7fff001fedc9 = t573;
    *(uint64_t*)0x7fff001fedc8 = v7300;

    // 0x140981e5e: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x5f;
    *(uint8_t*)0x7fff001fed8e = 0x16;
    *(uint8_t*)0x7fff001fed8d = 0xfb;
    *(uint8_t*)0x7fff001fed8c = 0xc;
    *(uint8_t*)0x7fff001fed8b = 0x55;
    *(uint8_t*)0x7fff001fed8a = 0xb2;
    *(uint8_t*)0x7fff001fed89 = 0xfa;
    *(uint64_t*)0x7fff001fed88 = v7366;

    // 0x140981e91: mov qword ptr [rcx + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t574;
    *(uint8_t*)0x7fff001fee76 = t575;
    *(uint8_t*)0x7fff001fee75 = t576;
    *(uint8_t*)0x7fff001fee74 = t577;
    *(uint8_t*)0x7fff001fee73 = t578;
    *(uint8_t*)0x7fff001fee72 = t579;
    *(uint8_t*)0x7fff001fee71 = t580;
    *(uint64_t*)0x7fff001fee70 = v7429;

    // 0x140981ebf: mov qword ptr [rcx + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t581;
    *(uint8_t*)0x7fff001fee8e = t582;
    *(uint8_t*)0x7fff001fee8d = t583;
    *(uint8_t*)0x7fff001fee8c = t584;
    *(uint8_t*)0x7fff001fee8b = t585;
    *(uint8_t*)0x7fff001fee8a = t586;
    *(uint8_t*)0x7fff001fee89 = t587;
    *(uint64_t*)0x7fff001fee88 = v7530;

    // 0x140981ee7: mov qword ptr [rcx + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t588;
    *(uint8_t*)0x7fff001feeee = t589;
    *(uint8_t*)0x7fff001feeed = t590;
    *(uint8_t*)0x7fff001feeec = t591;
    *(uint8_t*)0x7fff001feeeb = t592;
    *(uint8_t*)0x7fff001feeea = t593;
    *(uint8_t*)0x7fff001feee9 = t594;
    *(uint64_t*)0x7fff001feee8 = v7565;

    // 0x140981f31: and r8d, 0x3f4c1b1
    *(bytes<0>*)<sym> = t595;

    // 0x140981f38: cmp rdi, rdx
    *(bytes<0>*)<sym> = t596;

    // 0x140981f3b: adc r9d, 0
    *(bytes<0>*)<sym> = t597;

    // 0x140981f42: cmp rdi, rsi
    *(bytes<0>*)<sym> = t598;

    // 0x140981f45: sbb r9d, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x140981f48: add r9d, 0x3fa60d8
    *(bytes<0>*)<sym> = t600;

    // 0x140981fad: or r12d, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x140981fb0: cmp rdx, rcx
    *(bytes<0>*)<sym> = v7778;

    // 0x140981fb3: adc edi, r8d
    *(bytes<0>*)<sym> = t602;

    // 0x140981fb9: cmp rdx, rax
    *(bytes<0>*)<sym> = v7778;

    // 0x140981fbc: sbb edi, r12d
    *(bytes<0>*)<sym> = t603;

    // 0x140981ffc: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t604;
    *(uint8_t*)0x7fff001fef2e = t605;
    *(uint8_t*)0x7fff001fef2d = t606;
    *(uint8_t*)0x7fff001fef2c = t607;
    *(uint8_t*)0x7fff001fef2b = t608;
    *(uint8_t*)0x7fff001fef2a = t609;
    *(uint8_t*)0x7fff001fef29 = t610;
    *(uint64_t*)0x7fff001fef28 = v7923;

    // 0x140982085: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t611;
    *(uint8_t*)0x7fff001fef36 = t612;
    *(uint8_t*)0x7fff001fef35 = t613;
    *(uint8_t*)0x7fff001fef34 = t614;
    *(uint8_t*)0x7fff001fef33 = t615;
    *(uint8_t*)0x7fff001fef32 = t616;
    *(uint8_t*)0x7fff001fef31 = t617;
    *(uint64_t*)0x7fff001fef30 = v8074;

    // 0x140982094: mov qword ptr [r12 + 0x108], rax
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8093;

    // 0x1409820b4: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t618;
    *(uint8_t*)0x7fff001fef66 = t619;
    *(uint8_t*)0x7fff001fef65 = t620;
    *(uint8_t*)0x7fff001fef64 = t621;
    *(uint8_t*)0x7fff001fef63 = t622;
    *(uint8_t*)0x7fff001fef62 = t623;
    *(uint8_t*)0x7fff001fef61 = t624;
    *(uint64_t*)0x7fff001fef60 = v8127;

    // 0x1409820c3: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v8146;

    // 0x140982116: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t625;
    *(uint8_t*)0x7fff001fef9e = t626;
    *(uint8_t*)0x7fff001fef9d = t627;
    *(uint8_t*)0x7fff001fef9c = t628;
    *(uint8_t*)0x7fff001fef9b = t629;
    *(uint8_t*)0x7fff001fef9a = t630;
    *(uint8_t*)0x7fff001fef99 = t631;
    *(uint64_t*)0x7fff001fef98 = v8229;

    // 0x14098219a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t632;
    *(uint8_t*)0x7fff001fefb6 = t633;
    *(uint8_t*)0x7fff001fefb5 = t634;
    *(uint8_t*)0x7fff001fefb4 = t635;
    *(uint8_t*)0x7fff001fefb3 = t636;
    *(uint8_t*)0x7fff001fefb2 = t637;
    *(uint8_t*)0x7fff001fefb1 = t638;
    *(uint64_t*)0x7fff001fefb0 = v8401;

    // 0x14098221b: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t639;
    *(uint8_t*)0x7fff001fefde = t640;
    *(uint8_t*)0x7fff001fefdd = t641;
    *(uint8_t*)0x7fff001fefdc = t642;
    *(uint8_t*)0x7fff001fefdb = t643;
    *(uint8_t*)0x7fff001fefda = t644;
    *(uint8_t*)0x7fff001fefd9 = t645;
    *(uint64_t*)0x7fff001fefd8 = v8540;

    // 0x1403959a8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x59;
    *(uint64_t*)0x7fff001fee38 = 0x1403959ad;

    // 0x1403959b5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x59;
    *(uint64_t*)0x7fff001feff8 = 0x1403959b9;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t646;
    *(uint8_t*)0x7fff001feff6 = t647;
    *(uint8_t*)0x7fff001feff5 = t648;
    *(uint8_t*)0x7fff001feff4 = t649;
    *(uint8_t*)0x7fff001feff3 = t650;
    *(uint8_t*)0x7fff001feff2 = t651;
    *(uint8_t*)0x7fff001feff1 = t652;
    *(uint64_t*)0x7fff001feff0 = v8735;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v8743;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t660;
    *(uint8_t*)0x7fff001fefe6 = t661;
    *(uint8_t*)0x7fff001fefe5 = t662;
    *(uint8_t*)0x7fff001fefe4 = t663;
    *(uint8_t*)0x7fff001fefe3 = t664;
    *(uint8_t*)0x7fff001fefe2 = t665;
    *(uint8_t*)0x7fff001fefe1 = t666;
    *(uint64_t*)0x7fff001fefe0 = v8775;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t667;
    *(uint8_t*)0x7fff001fefde = t668;
    *(uint8_t*)0x7fff001fefdd = t669;
    *(uint8_t*)0x7fff001fefdc = t670;
    *(uint8_t*)0x7fff001fefdb = t671;
    *(uint8_t*)0x7fff001fefda = t672;
    *(uint8_t*)0x7fff001fefd9 = t673;
    *(uint64_t*)0x7fff001fefd8 = v8773;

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
    *(uint8_t*)0x0 = t674;
    *(uint8_t*)0x0 = t674;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t675;
    *(uint8_t*)0x0 = t675;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t676;
    *(uint8_t*)0x0 = t676;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t677;
    *(uint8_t*)0x0 = t677;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t678;
    *(uint8_t*)0x0 = t678;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t679;
    *(uint8_t*)0x0 = t679;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t680;
    *(uint8_t*)0x0 = t680;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t681;
    *(uint8_t*)0x0 = t681;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t682;
    *(uint8_t*)0x0 = t682;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t683;
    *(uint8_t*)0x0 = t683;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t684;
    *(uint8_t*)0x0 = t684;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t685;
    *(uint8_t*)0x0 = t685;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t686;
    *(uint8_t*)0x0 = t686;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;
```
