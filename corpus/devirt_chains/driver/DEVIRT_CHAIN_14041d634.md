# Devirtualized pseudocode — chain driver_14041d634

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041d634` |
| seed | `0xaf9f4c0541ff8a4d` |
| insns_emulated | `3958` |
| expected_insns | `1255` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a6a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1195 |
| raw mem_writes | 6688 |
| stmts after lifting | 2759 |
| constant-only writes before fold | 1254 |
| constant-only writes after fold  | 1254 |
| byte-stores coalesced | 143 |
| stmts killed by DCE | 676 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a6c
```

## CSE common sub-expressions

```
    t1 = (v3472 >> 0x26)
    t2 = zext<?>(v3483)
    t3 = (v3491 >> 0x23)
    t4 = zext<?>(v3502)
    t5 = zext<?>(v3505)
    t6 = zext<?>(v3513)
    t7 = zext<?>(v3516)
    t8 = zext<?>(v3524)
    t9 = (v3536 & v3532)
   t10 = zext<?>(v3545)
   t11 = zext<?>(v3550)
   t12 = zext<?>(v3558)
   t13 = (v3566 & v3493)
   t14 = (v3559 + (v3568 * 0x8))
   t15 = concat(0x0, (((~(v3586) & ~(v3590)) == 1) ? 0x1 : 0x0))
   t16 = zext<?>(v3607)
   t17 = (v3616 << 0x26)
   t18 = (v3575 + v3534)
   t19 = (v3625 + v3618)
   t20 = (v3618 + v3625)
   t21 = (v3635 + 0xc)
   t22 = (v3534 >> 0x27)
   t23 = zext<?>(v3658)
   t24 = zext<?>(v3666)
   t25 = (v3633 & v3675)
   t26 = (v3643 & v3675)
   t27 = concat(0x0, (((~(v3700) & ~(v3704)) == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v3729)
   t29 = (v3684 - v3430)
   t30 = (v3738 - v3447)
   t31 = (v3730 << 0x27)
   t32 = (v3748 + v3756)
   t33 = concat(v1039, v1037, v1035, v1033, v1031, v1029, v1027, v1025)
   t34 = (v4192 | v4190)
   t35 = (v4201 - v4194)
   t36 = (v4231 + v3112)
   t37 = (v4233 + v4224)
   t38 = (v4474 & v4476)
   t39 = (v4496 & v4476)
   t40 = (v4927 + v4929)
   t41 = (v4931 + v4920)
   t42 = (v4941 | v4929)
   t43 = (v4933 - v4943)
   t44 = (v4920 + v4929)
   t45 = (v4958 - v4943)
   t46 = (v4927 + v4976)
   t47 = (v4968 & v4978)
   t48 = (v4950 + v4976)
   t49 = (v4997 - v4988)
   t50 = (v5017 >> 0x27)
   t51 = zext<?>(v5028)
   t52 = zext<?>(v5031)
   t53 = zext<?>(v5039)
   t54 = (v4966 & v5081)
   t55 = (v4986 & v5081)
   t56 = (v4995 & v5081)
   t57 = (v5005 & v5081)
   t58 = (v4976 + v5015)
   t59 = (v5111 & v5081)
   t60 = zext<?>(v5134)
   t61 = (v4929 >> 0x27)
   t62 = zext<?>(v5167)
   t63 = concat(0x0, (((~(v5184) & ~(v5188)) == 1) ? 0x1 : 0x0))
   t64 = concat(0x0, (((~(v5201) & ~(v5205)) == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5217)
   t66 = zext<?>(v5226)
   t67 = zext<?>(v5235)
   t68 = zext<?>(v5238)
   t69 = zext<?>(v5247)
   t70 = zext<?>(v5256)
   t71 = zext<?>(v5265)
   t72 = zext<?>(v5273)
   t73 = zext<?>(v5282)
   t74 = zext<?>(v5291)
   t75 = zext<?>(v5300)
   t76 = zext<?>(v5309)
   t77 = zext<?>(v5318)
   t78 = zext<?>(v5335)
   t79 = (v5007 & v5344)
   t80 = zext<?>(v5361)
   t81 = (v5362 << 0x27)
   t82 = (v5387 | v5346)
   t83 = (v5753 * v2969)
   t84 = (v5761 ^ v5759)
   t85 = (v5765 * v5759)
   t86 = (v5776 >> 0x3c)
   t87 = (v5785 >> 0x20)
   t88 = (v5787 >> (zext<64>(extract<7:0>(v5778)) & 0x3f))
   t89 = (v5794 ^ v5772)
   t90 = (v5810 ^ v5808)
   t91 = (v5812 * v5808)
   t92 = (v5823 >> 0x3c)
   t93 = (v5832 >> 0x20)
   t94 = (v5834 >> (zext<64>(extract<7:0>(v5825)) & 0x3f))
   t95 = (v5801 * v5759)
   t96 = (v5841 ^ v5819)
   t97 = (v5852 * v5808)
   t98 = (v5848 ^ v5859)
   t99 = (v5872 ^ v5870)
  t100 = (v5876 * v5870)
  t101 = (v5887 >> 0x3c)
  t102 = (v5896 >> 0x20)
  t103 = (v5898 >> (zext<64>(extract<7:0>(v5889)) & 0x3f))
  t104 = (v5912 + v5863)
  t105 = (v5905 ^ v5883)
  t106 = (v5922 * v5870)
  t107 = (v5929 ^ v5859)
  t108 = (v5940 ^ v5933)
  t109 = (v5951 ^ v5949)
  t110 = (v5964 * v5949)
  t111 = (v5975 >> 0x3c)
  t112 = (v5984 >> 0x20)
  t113 = (v5986 >> (zext<64>(extract<7:0>(v5977)) & 0x3f))
  t114 = (v5993 ^ v5971)
  t115 = (v6000 * v5949)
  t116 = (v6007 ^ v5859)
  t117 = (v6018 ^ v6011)
  t118 = (v6020 | v5942)
  t119 = concat(0x0, ((v6039 == 1) ? 0x1 : 0x0))
  t120 = (v6045 ^ v6043)
  t121 = (v6047 * v6043)
  t122 = (v6058 >> 0x3c)
  t123 = (v6067 >> 0x20)
  t124 = (v6069 >> (zext<64>(extract<7:0>(v6060)) & 0x3f))
  t125 = (v6076 ^ v6054)
  t126 = (v6083 * v6043)
  t127 = (v6090 ^ v5859)
  t128 = concat(0x0, ((v6116 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6120)
  t130 = (v6121 * v5914)
  t131 = (v6136 ^ v6132)
  t132 = (v6138 * v6132)
  t133 = (v6149 >> 0x3c)
  t134 = (v6158 >> 0x20)
  t135 = (v6160 >> (zext<64>(extract<7:0>(v6151)) & 0x3f))
  t136 = (v6176 ^ v6174)
  t137 = (v6178 * v6174)
  t138 = (v6189 >> 0x3c)
  t139 = (v6198 >> 0x20)
  t140 = (v6200 >> (zext<64>(extract<7:0>(v6191)) & 0x3f))
  t141 = (v6167 ^ v6145)
  t142 = (v6214 * v6132)
  t143 = (v6207 ^ v6185)
  t144 = (v6225 * v6174)
  t145 = (v6232 ^ v6221)
  t146 = (v6243 ^ v6236)
  t147 = (v6254 ^ v6252)
  t148 = (v6256 * v6252)
  t149 = (v6267 >> 0x3c)
  t150 = (v6276 >> 0x20)
  t151 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t152 = (v6285 ^ v6263)
  t153 = (v6292 * v6252)
  t154 = (v6299 ^ v6221)
  t155 = (v6310 ^ v6303)
  t156 = (v6321 ^ v6319)
  t157 = (v6323 * v6319)
  t158 = (v6334 >> 0x3c)
  t159 = (v6343 >> 0x20)
  t160 = (v6345 >> (zext<64>(extract<7:0>(v6336)) & 0x3f))
  t161 = (v6312 | v6245)
  t162 = (v6352 ^ v6330)
  t163 = (v6366 * v6319)
  t164 = (v6373 ^ v6221)
  t165 = (v6384 ^ v6377)
  t166 = (v6413 - v6128)
  t167 = (v6415 + 0xed734)
  t168 = (v6386 | v6359)
  t169 = concat(0x0, ((v6458 == 1) ? 0x1 : 0x0))
  t170 = (v6466 ^ v6464)
  t171 = (v6468 * v6464)
  t172 = (v6479 >> 0x3c)
  t173 = (v6488 >> 0x20)
  t174 = (v6490 >> (zext<64>(extract<7:0>(v6481)) & 0x3f))
  t175 = zext<?>(v6504)
  t176 = (v6497 ^ v6475)
  t177 = (v6523 * v6464)
  t178 = (v6530 ^ v6221)
  t179 = (v6541 + v6128)
  t180 = (v6128 + v6431)
  t181 = (v6534 - v6562)
  t182 = (v6578 + v6570)
  t183 = (v6580 * v6505)
  t184 = (v6632 ^ v6628)
  t185 = (v6634 * v6628)
  t186 = (v6645 >> 0x3c)
  t187 = (v6654 >> 0x20)
  t188 = (v6656 >> (zext<64>(extract<7:0>(v6647)) & 0x3f))
  t189 = (v6663 ^ v6641)
  t190 = (v6679 ^ v6677)
  t191 = (v6681 * v6677)
  t192 = (v6692 >> 0x3c)
  t193 = (v6701 >> 0x20)
  t194 = (v6703 >> (zext<64>(extract<7:0>(v6694)) & 0x3f))
  t195 = (v6670 * v6628)
  t196 = (v6710 ^ v6688)
  t197 = (v6721 * v6677)
  t198 = (v6728 ^ v6717)
  t199 = (v6741 ^ v6739)
  t200 = (v6743 * v6739)
  t201 = (v6754 >> 0x3c)
  t202 = (v6763 >> 0x20)
  t203 = (v6765 >> (zext<64>(extract<7:0>(v6756)) & 0x3f))
  t204 = (v6779 ^ v6732)
  t205 = (v6772 ^ v6750)
  t206 = (v6788 * v6739)
  t207 = (v6795 ^ v6717)
  t208 = (v6806 ^ v6799)
  t209 = (v6808 | v6781)
  t210 = (v6824 ^ v6822)
  t211 = (v6828 * v6822)
  t212 = (v6839 >> 0x3c)
  t213 = (v6848 >> 0x20)
  t214 = (v6850 >> (zext<64>(extract<7:0>(v6841)) & 0x3f))
  t215 = (v6857 ^ v6835)
  t216 = (v6864 * v6822)
  t217 = (v6871 ^ v6717)
  t218 = (v6882 ^ v6875)
  t219 = (v6562 + v6592)
  t220 = (v6910 - v6902)
  t221 = -(v6902)
  t222 = (v6884 | v6815)
  t223 = concat(0x0, ((v6946 == 1) ? 0x1 : 0x0))
  t224 = (v6952 ^ v6950)
  t225 = (v6954 * v6950)
  t226 = (v6965 >> 0x3c)
  t227 = (v6974 >> 0x20)
  t228 = (v6976 >> (zext<64>(extract<7:0>(v6967)) & 0x3f))
  t229 = zext<?>(v6990)
  t230 = (v6983 ^ v6961)
  t231 = (v7009 * v6950)
  t232 = (v7016 ^ v6717)
  t233 = (v7038 - v6930)
  t234 = (v7059 + v7020)
  t235 = (v7061 + v7040)
  t236 = (v7069 * v6991)
  t237 = (v6930 + v7077)
  t238 = (v6920 - v7092)
  t239 = (v7161 + v7111)
  t240 = (v7541 | v7543)
  t241 = (v7545 | v7563)
  t242 = (v7565 | v7532)
  t243 = (v7469 * v7592)
  t244 = (v7653 + v7635)
  t245 = (v7655 - v7077)
  t246 = (v7663 - v7671)
  t247 = (v7681 + v7673)
  t248 = (v7691 + v6543)
  t249 = (v7693 + v6588)
  t250 = (v7701 + v7092)
  t251 = (v7709 + v7671)
  t252 = (v7717 + v7731)
  t253 = (v7760 | v7530)
  t254 = (v7769 * v7771)
  t255 = (v7779 * v7773)
  t256 = (v7781 + v5874)
  t257 = (v7773 * v7793)
  t258 = (v7799 * v7771)
  t259 = (v7771 * v7777)
  t260 = (v7801 + v7795)
  t261 = (v7805 + v7795)
  t262 = (v7543 | v6928)
  t263 = (v7809 * v7825)
  t264 = (v7785 + v7832)
  t265 = (v7817 - v7832)
  t266 = (v7899 + v7838)
  t267 = (v7937 - v7939)
  t268 = (v7949 + v7939)
  t269 = (v7987 | v7532)
  t270 = (v8009 * v7989)
  t271 = (v8038 - v8021)
  t272 = (v8040 + v8031)
  t273 = (v8056 + v8021)
  t274 = (v8085 * v8093)
  t275 = (v8118 * v8120)
  t276 = (v8128 * v8126)
  t277 = (v8130 + v2837)
  t278 = (v8122 * v8142)
  t279 = (v8150 + v8144)
  t280 = (v8162 + v8144)
  t281 = (v8154 * v7836)
  t282 = (v8134 + v8174)
  t283 = (v8166 - v8174)
  t284 = (v8207 + v8191)
  t285 = (v8257 & v8259)
  t286 = (v8247 & v8259)
  t287 = (v8282 >> 0x27)
  t288 = zext<?>(v8293)
  t289 = zext<?>(v8309)
  t290 = zext<?>(v8333)
  t291 = (v8334 << 0x27)
  t292 = -(v8349)
  t293 = (v8351 + v8342)
  t294 = (v8367 + v8349)
  t295 = (v8506 * v8178)
  t296 = -(v8522)
  t297 = (v8542 + v8526)
  t298 = (v8565 - v8567)
  t299 = (v8569 * v8093)
  t300 = (v8577 + v8567)
  t301 = (v8600 * v8602)
  t302 = (v8604 - v8608)
  t303 = (v8620 + v8608)
  t304 = (v8632 * v8634)
  t305 = (v8636 - v8640)
  t306 = (v8692 * v8700)
  t307 = (v8686 - v8702)
  t308 = (v8706 + v8714)
  t309 = (v8716 + 0xba6ae)
  t310 = (v8718 * v8726)
  t311 = (v8726 | v8700)
  t312 = (v8602 - v8624)
  t313 = (v8732 * v8739)
  t314 = -(v8624)
  t315 = (v8624 + v8747)
  t316 = (v8753 - v8747)
  t317 = (v8779 + v8761)
  t318 = (v8802 - v8804)
  t319 = (v8806 * v7989)
  t320 = (v8804 + v8814)
  t321 = (v8828 - v8814)
  t322 = (v8844 + v8852)
  t323 = (v8862 + v8836)
  t324 = (v8634 - v8640)
  t325 = (v8650 + v8640)
  t326 = (v8885 - v8650)
  t327 = (v8907 | v8905)
  t328 = (v8918 * v8903)
  t329 = (v8925 + v8893)
  t330 = -(v8952)
  t331 = (v8962 + v8952)
  t332 = (v8993 + v7020)
  t333 = (v9015 - v9011)
  t334 = (v9039 + v9031)
  t335 = (v9041 * v6991)
  t336 = (v9049 + v9023)
  t337 = (v9061 - v9053)
  t338 = (v9161 + v6543)
  t339 = (v8706 - v8728)
  t340 = (v9196 + v9188)
  t341 = (v9188 - v9206)
  t342 = (v9218 + v9210)
  t343 = (v9232 + v8702)
  t344 = (v9240 + v8728)
  t345 = (v9248 + v9206)
  t346 = (v9264 + v7741)
  t347 = (v9280 + v9272)
  t348 = (v9458 * v9456)
  t349 = (v9464 >> 0x20)
  t350 = (v9473 >> 0x3c)
  t351 = (v9466 >> (zext<64>(extract<7:0>(v9475)) & 0x3f))
  t352 = (v9482 ^ v9460)
  t353 = (v9491 * v9456)
  t354 = (v9498 ^ v9452)
  t355 = (v9454 << 0x30)
  t356 = (v9509 | v9348)
  t357 = (v9523 * v9502)
  t358 = -(v9525)
  t359 = (v9541 * v9502)
  t360 = (v9547 ^ v9452)
  t361 = (v9549 ^ v9543)
  t362 = (v9563 * v9502)
  t363 = (v9569 - v9565)
  t364 = extract<63:56>(v2048)
  t365 = extract<55:48>(v2048)
  t366 = extract<47:40>(v2048)
  t367 = extract<39:32>(v2048)
  t368 = extract<31:24>(v2048)
  t369 = extract<23:16>(v2048)
  t370 = extract<15:8>(v2048)
  t371 = extract<63:56>(v2050)
  t372 = extract<55:48>(v2050)
  t373 = extract<47:40>(v2050)
  t374 = extract<39:32>(v2050)
  t375 = extract<31:24>(v2050)
  t376 = extract<23:16>(v2050)
  t377 = extract<15:8>(v2050)
  t378 = extract<63:56>(v2054)
  t379 = extract<55:48>(v2054)
  t380 = extract<47:40>(v2054)
  t381 = extract<39:32>(v2054)
  t382 = extract<31:24>(v2054)
  t383 = extract<23:16>(v2054)
  t384 = extract<15:8>(v2054)
  t385 = extract<63:56>(v2058)
  t386 = extract<55:48>(v2058)
  t387 = extract<47:40>(v2058)
  t388 = extract<39:32>(v2058)
  t389 = extract<31:24>(v2058)
  t390 = extract<23:16>(v2058)
  t391 = extract<15:8>(v2058)
  t392 = extract<63:56>(v2056)
  t393 = extract<55:48>(v2056)
  t394 = extract<47:40>(v2056)
  t395 = extract<39:32>(v2056)
  t396 = extract<31:24>(v2056)
  t397 = extract<23:16>(v2056)
  t398 = extract<15:8>(v2056)
  t399 = extract<63:56>(v2051)
  t400 = extract<55:48>(v2051)
  t401 = extract<47:40>(v2051)
  t402 = extract<39:32>(v2051)
  t403 = extract<31:24>(v2051)
  t404 = extract<23:16>(v2051)
  t405 = extract<15:8>(v2051)
  t406 = extract<63:56>(v2053)
  t407 = extract<55:48>(v2053)
  t408 = extract<47:40>(v2053)
  t409 = extract<39:32>(v2053)
  t410 = extract<31:24>(v2053)
  t411 = extract<23:16>(v2053)
  t412 = extract<15:8>(v2053)
  t413 = extract<63:56>(v2055)
  t414 = extract<55:48>(v2055)
  t415 = extract<47:40>(v2055)
  t416 = extract<39:32>(v2055)
  t417 = extract<31:24>(v2055)
  t418 = extract<23:16>(v2055)
  t419 = extract<15:8>(v2055)
  t420 = extract<63:56>(v2057)
  t421 = extract<55:48>(v2057)
  t422 = extract<47:40>(v2057)
  t423 = extract<39:32>(v2057)
  t424 = extract<31:24>(v2057)
  t425 = extract<23:16>(v2057)
  t426 = extract<15:8>(v2057)
  t427 = extract<63:56>(v2403)
  t428 = extract<55:48>(v2403)
  t429 = extract<47:40>(v2403)
  t430 = extract<39:32>(v2403)
  t431 = extract<31:24>(v2403)
  t432 = extract<23:16>(v2403)
  t433 = extract<15:8>(v2403)
  t434 = extract<63:56>(v2059)
  t435 = extract<55:48>(v2059)
  t436 = extract<47:40>(v2059)
  t437 = extract<39:32>(v2059)
  t438 = extract<31:24>(v2059)
  t439 = extract<23:16>(v2059)
  t440 = extract<15:8>(v2059)
  t441 = extract<63:56>(v2049)
  t442 = extract<55:48>(v2049)
  t443 = extract<47:40>(v2049)
  t444 = extract<39:32>(v2049)
  t445 = extract<31:24>(v2049)
  t446 = extract<23:16>(v2049)
  t447 = extract<15:8>(v2049)
  t448 = extract<63:56>(v2969)
  t449 = extract<55:48>(v2969)
  t450 = extract<47:40>(v2969)
  t451 = extract<39:32>(v2969)
  t452 = extract<31:24>(v2969)
  t453 = extract<23:16>(v2969)
  t454 = extract<15:8>(v2969)
  t455 = extract<63:56>(v2982)
  t456 = extract<55:48>(v2982)
  t457 = extract<47:40>(v2982)
  t458 = extract<39:32>(v2982)
  t459 = extract<31:24>(v2982)
  t460 = extract<23:16>(v2982)
  t461 = extract<15:8>(v2982)
  t462 = extract<63:56>(v3008)
  t463 = extract<55:48>(v3008)
  t464 = extract<47:40>(v3008)
  t465 = extract<39:32>(v3008)
  t466 = extract<31:24>(v3008)
  t467 = extract<23:16>(v3008)
  t468 = extract<15:8>(v3008)
  t469 = extract<63:56>(v3021)
  t470 = extract<55:48>(v3021)
  t471 = extract<47:40>(v3021)
  t472 = extract<39:32>(v3021)
  t473 = extract<31:24>(v3021)
  t474 = extract<23:16>(v3021)
  t475 = extract<15:8>(v3021)
  t476 = extract<63:56>(v3047)
  t477 = extract<55:48>(v3047)
  t478 = extract<47:40>(v3047)
  t479 = extract<39:32>(v3047)
  t480 = extract<31:24>(v3047)
  t481 = extract<23:16>(v3047)
  t482 = extract<15:8>(v3047)
  t483 = extract<63:56>(v3073)
  t484 = extract<55:48>(v3073)
  t485 = extract<47:40>(v3073)
  t486 = extract<39:32>(v3073)
  t487 = extract<31:24>(v3073)
  t488 = extract<23:16>(v3073)
  t489 = extract<15:8>(v3073)
  t490 = extract<63:56>(v3086)
  t491 = extract<55:48>(v3086)
  t492 = extract<47:40>(v3086)
  t493 = extract<39:32>(v3086)
  t494 = extract<31:24>(v3086)
  t495 = extract<23:16>(v3086)
  t496 = extract<15:8>(v3086)
  t497 = extract<63:56>(v3099)
  t498 = extract<55:48>(v3099)
  t499 = extract<47:40>(v3099)
  t500 = extract<39:32>(v3099)
  t501 = extract<31:24>(v3099)
  t502 = extract<23:16>(v3099)
  t503 = extract<15:8>(v3099)
  t504 = extract<63:56>(v3112)
  t505 = extract<55:48>(v3112)
  t506 = extract<47:40>(v3112)
  t507 = extract<39:32>(v3112)
  t508 = extract<31:24>(v3112)
  t509 = extract<23:16>(v3112)
  t510 = extract<15:8>(v3112)
  t511 = extract<63:56>(v3125)
  t512 = extract<55:48>(v3125)
  t513 = extract<47:40>(v3125)
  t514 = extract<39:32>(v3125)
  t515 = extract<31:24>(v3125)
  t516 = extract<23:16>(v3125)
  t517 = extract<15:8>(v3125)
  t518 = extract<63:56>(v3138)
  t519 = extract<55:48>(v3138)
  t520 = extract<47:40>(v3138)
  t521 = extract<39:32>(v3138)
  t522 = extract<31:24>(v3138)
  t523 = extract<23:16>(v3138)
  t524 = extract<15:8>(v3138)
  t525 = (extract<31:0>(v3474) & 0x7ffff)
  t526 = extract<31:0>(v3495)
  t527 = (v3502 & 0x7)
  t528 = extract<31:0>((v3506 + (v3484 * 0x8)))
  t529 = (extract<31:0>(v3495) & 0x1fc00000)
  t530 = (v3516 | v3513)
  t531 = extract<31:0>(v3493)
  t532 = (v3545 & 0x7ffff)
  t533 = (v3550 << 0x3)
  t534 = (v3559 - v3575)
  t535 = (extract<31:0>(v3592) + v3524)
  t536 = (v3607 >> 0x1)
  t537 = (v3658 + extract<31:0>(v3651))
  t538 = (v3538 - v3677)
  t539 = (v3684 - v3677)
  t540 = ((extract<31:0>(v3706) + v3666) + zext<?>(v3723))
  t541 = extract<63:56>(v4203)
  t542 = extract<55:48>(v4203)
  t543 = extract<47:40>(v4203)
  t544 = extract<39:32>(v4203)
  t545 = extract<31:24>(v4203)
  t546 = extract<23:16>(v4203)
  t547 = extract<15:8>(v4203)
  t548 = extract<63:56>(v4241)
  t549 = extract<55:48>(v4241)
  t550 = extract<47:40>(v4241)
  t551 = extract<39:32>(v4241)
  t552 = extract<31:24>(v4241)
  t553 = extract<23:16>(v4241)
  t554 = extract<15:8>(v4241)
  t555 = extract<63:56>(v4478)
  t556 = extract<55:48>(v4478)
  t557 = extract<47:40>(v4478)
  t558 = extract<39:32>(v4478)
  t559 = extract<31:24>(v4478)
  t560 = extract<23:16>(v4478)
  t561 = extract<15:8>(v4478)
  t562 = extract<63:56>(v4498)
  t563 = extract<55:48>(v4498)
  t564 = extract<47:40>(v4498)
  t565 = extract<39:32>(v4498)
  t566 = extract<31:24>(v4498)
  t567 = extract<23:16>(v4498)
  t568 = extract<15:8>(v4498)
  t569 = extract<31:0>(v5019)
  t570 = (v5028 | 0x17ffe00)
  t571 = (extract<31:0>(v5019) - v5031)
  t572 = (v5119 - v4478)
  t573 = (v5039 + zext<?>(v5128))
  t574 = (0x7013f30 | extract<31:0>(v5151))
  t575 = (v4498 - v5083)
  t576 = (v5090 - v5083)
  t577 = (v5119 - v5097)
  t578 = (v5134 - zext<?>(v5211))
  t579 = (0x17ffe00 + v5217)
  t580 = extract<31:0>((v5158 + v5151))
  t581 = (v5235 - v5167)
  t582 = (v5238 + extract<31:0>(v5190))
  t583 = (v5247 - extract<31:0>(v5207))
  t584 = (v5256 & v5226)
  t585 = (v5217 + extract<31:0>(v5151))
  t586 = (v5273 + 0x17ffe00)
  t587 = (v5282 + 0x7013f30)
  t588 = (v5291 - v5167)
  t589 = (v5300 + extract<31:0>(v5190))
  t590 = (v5309 - extract<31:0>(v5207))
  t591 = (v5104 - v5090)
  t592 = (v5318 + zext<?>(v5329))
  t593 = (v5104 - v5346)
  t594 = (v5335 - (v5265 + zext<?>(v5355)))
  t595 = extract<63:56>(v5394)
  t596 = extract<55:48>(v5394)
  t597 = extract<47:40>(v5394)
  t598 = extract<39:32>(v5394)
  t599 = extract<31:24>(v5394)
  t600 = extract<23:16>(v5394)
  t601 = extract<15:8>(v5394)
  t602 = extract<63:56>(v5874)
  t603 = extract<55:48>(v5874)
  t604 = extract<47:40>(v5874)
  t605 = extract<39:32>(v5874)
  t606 = extract<31:24>(v5874)
  t607 = extract<23:16>(v5874)
  t608 = extract<15:8>(v5874)
  t609 = (v6094 - v6101)
  t610 = (extract<31:0>(v6118) & extract<31:0>(v6041))
  t611 = extract<63:56>(v6431)
  t612 = extract<55:48>(v6431)
  t613 = extract<47:40>(v6431)
  t614 = extract<39:32>(v6431)
  t615 = extract<31:24>(v6431)
  t616 = extract<23:16>(v6431)
  t617 = extract<15:8>(v6431)
  t618 = (extract<31:0>(v6462) & 0x1)
  t619 = extract<63:56>(v6505)
  t620 = extract<55:48>(v6505)
  t621 = extract<47:40>(v6505)
  t622 = extract<39:32>(v6505)
  t623 = extract<31:24>(v6504)
  t624 = extract<23:16>(v6504)
  t625 = extract<15:8>(v6504)
  t626 = extract<63:56>(v6543)
  t627 = extract<55:48>(v6543)
  t628 = extract<47:40>(v6543)
  t629 = extract<39:32>(v6543)
  t630 = extract<31:24>(v6543)
  t631 = extract<23:16>(v6543)
  t632 = extract<15:8>(v6543)
  t633 = extract<63:56>(v6588)
  t634 = extract<55:48>(v6588)
  t635 = extract<47:40>(v6588)
  t636 = extract<39:32>(v6588)
  t637 = extract<31:24>(v6588)
  t638 = extract<23:16>(v6588)
  t639 = extract<15:8>(v6588)
  t640 = (0x1 & extract<31:0>(v6948))
  t641 = extract<63:56>(v6991)
  t642 = extract<55:48>(v6991)
  t643 = extract<47:40>(v6991)
  t644 = extract<39:32>(v6991)
  t645 = extract<31:24>(v6990)
  t646 = extract<23:16>(v6990)
  t647 = extract<15:8>(v6990)
  t648 = extract<63:56>(v7020)
  t649 = extract<55:48>(v7020)
  t650 = extract<47:40>(v7020)
  t651 = extract<39:32>(v7020)
  t652 = extract<31:24>(v7020)
  t653 = extract<23:16>(v7020)
  t654 = extract<15:8>(v7020)
  t655 = extract<63:56>(v7040)
  t656 = extract<55:48>(v7040)
  t657 = extract<47:40>(v7040)
  t658 = extract<39:32>(v7040)
  t659 = extract<31:24>(v7040)
  t660 = extract<23:16>(v7040)
  t661 = extract<15:8>(v7040)
  t662 = extract<63:56>(v7077)
  t663 = extract<55:48>(v7077)
  t664 = extract<47:40>(v7077)
  t665 = extract<39:32>(v7077)
  t666 = extract<31:24>(v7077)
  t667 = extract<23:16>(v7077)
  t668 = extract<15:8>(v7077)
  t669 = extract<63:56>(v7092)
  t670 = extract<55:48>(v7092)
  t671 = extract<47:40>(v7092)
  t672 = extract<39:32>(v7092)
  t673 = extract<31:24>(v7092)
  t674 = extract<23:16>(v7092)
  t675 = extract<15:8>(v7092)
  t676 = extract<63:56>(v7342)
  t677 = extract<55:48>(v7342)
  t678 = extract<47:40>(v7342)
  t679 = extract<39:32>(v7342)
  t680 = extract<31:24>(v7342)
  t681 = extract<23:16>(v7342)
  t682 = extract<15:8>(v7342)
  t683 = extract<63:56>(v7545)
  t684 = extract<55:48>(v7545)
  t685 = extract<47:40>(v7545)
  t686 = extract<39:32>(v7545)
  t687 = extract<31:24>(v7545)
  t688 = extract<23:16>(v7545)
  t689 = extract<15:8>(v7545)
  t690 = extract<63:56>(v7565)
  t691 = extract<55:48>(v7565)
  t692 = extract<47:40>(v7565)
  t693 = extract<39:32>(v7565)
  t694 = extract<31:24>(v7565)
  t695 = extract<23:16>(v7565)
  t696 = extract<15:8>(v7565)
  t697 = extract<63:56>(v7592)
  t698 = extract<55:48>(v7592)
  t699 = extract<47:40>(v7592)
  t700 = extract<39:32>(v7592)
  t701 = extract<31:24>(v7592)
  t702 = extract<23:16>(v7592)
  t703 = extract<15:8>(v7592)
  t704 = extract<63:56>(v7741)
  t705 = extract<55:48>(v7741)
  t706 = extract<47:40>(v7741)
  t707 = extract<39:32>(v7741)
  t708 = extract<31:24>(v7741)
  t709 = extract<23:16>(v7741)
  t710 = extract<15:8>(v7741)
  t711 = extract<63:56>(v7903)
  t712 = extract<55:48>(v7903)
  t713 = extract<47:40>(v7903)
  t714 = extract<39:32>(v7903)
  t715 = extract<31:24>(v7903)
  t716 = extract<23:16>(v7903)
  t717 = extract<15:8>(v7903)
  t718 = extract<63:56>(v7955)
  t719 = extract<55:48>(v7955)
  t720 = extract<47:40>(v7955)
  t721 = extract<39:32>(v7955)
  t722 = extract<31:24>(v7955)
  t723 = extract<23:16>(v7955)
  t724 = extract<15:8>(v7955)
  t725 = extract<63:56>(v7622)
  t726 = extract<55:48>(v7622)
  t727 = extract<47:40>(v7622)
  t728 = extract<39:32>(v7622)
  t729 = extract<31:24>(v7622)
  t730 = extract<23:16>(v7622)
  t731 = extract<15:8>(v7622)
  t732 = extract<63:56>(v7989)
  t733 = extract<55:48>(v7989)
  t734 = extract<47:40>(v7989)
  t735 = extract<39:32>(v7989)
  t736 = extract<31:24>(v7989)
  t737 = extract<23:16>(v7989)
  t738 = extract<15:8>(v7989)
  t739 = extract<63:56>(v8062)
  t740 = extract<55:48>(v8062)
  t741 = extract<47:40>(v8062)
  t742 = extract<39:32>(v8062)
  t743 = extract<31:24>(v8062)
  t744 = extract<23:16>(v8062)
  t745 = extract<15:8>(v8062)
  t746 = extract<63:56>(v8099)
  t747 = extract<55:48>(v8099)
  t748 = extract<47:40>(v8099)
  t749 = extract<39:32>(v8099)
  t750 = extract<31:24>(v8099)
  t751 = extract<23:16>(v8099)
  t752 = extract<15:8>(v8099)
  t753 = extract<63:56>(v7836)
  t754 = extract<55:48>(v7836)
  t755 = extract<47:40>(v7836)
  t756 = extract<39:32>(v7836)
  t757 = extract<31:24>(v7836)
  t758 = extract<23:16>(v7836)
  t759 = extract<15:8>(v7836)
  t760 = extract<63:56>(v8213)
  t761 = extract<55:48>(v8213)
  t762 = extract<47:40>(v8213)
  t763 = extract<39:32>(v8213)
  t764 = extract<31:24>(v8213)
  t765 = extract<23:16>(v8213)
  t766 = extract<15:8>(v8213)
  t767 = extract<31:0>(v8284)
  t768 = (v8268 - v8261)
  t769 = (extract<31:0>(v8284) + zext<?>(v8303))
  t770 = (v8309 - (v8293 + zext<?>(v8327)))
  t771 = extract<63:56>(v8382)
  t772 = extract<55:48>(v8382)
  t773 = extract<47:40>(v8382)
  t774 = extract<39:32>(v8382)
  t775 = extract<31:24>(v8382)
  t776 = extract<23:16>(v8382)
  t777 = extract<15:8>(v8382)
  t778 = extract<63:56>(v8546)
  t779 = extract<55:48>(v8546)
  t780 = extract<47:40>(v8546)
  t781 = extract<39:32>(v8546)
  t782 = extract<31:24>(v8546)
  t783 = extract<23:16>(v8546)
  t784 = extract<15:8>(v8546)
  t785 = extract<63:56>(v8581)
  t786 = extract<55:48>(v8581)
  t787 = extract<47:40>(v8581)
  t788 = extract<39:32>(v8581)
  t789 = extract<31:24>(v8581)
  t790 = extract<23:16>(v8581)
  t791 = extract<15:8>(v8581)
  t792 = extract<63:56>(v8783)
  t793 = extract<55:48>(v8783)
  t794 = extract<47:40>(v8783)
  t795 = extract<39:32>(v8783)
  t796 = extract<31:24>(v8783)
  t797 = extract<23:16>(v8783)
  t798 = extract<15:8>(v8783)
  t799 = extract<63:56>(v8866)
  t800 = extract<55:48>(v8866)
  t801 = extract<47:40>(v8866)
  t802 = extract<39:32>(v8866)
  t803 = extract<31:24>(v8866)
  t804 = extract<23:16>(v8866)
  t805 = extract<15:8>(v8866)
  t806 = extract<63:56>(v8929)
  t807 = extract<55:48>(v8929)
  t808 = extract<47:40>(v8929)
  t809 = extract<39:32>(v8929)
  t810 = extract<31:24>(v8929)
  t811 = extract<23:16>(v8929)
  t812 = extract<15:8>(v8929)
  t813 = extract<63:56>(v8966)
  t814 = extract<55:48>(v8966)
  t815 = extract<47:40>(v8966)
  t816 = extract<39:32>(v8966)
  t817 = extract<31:24>(v8966)
  t818 = extract<23:16>(v8966)
  t819 = extract<15:8>(v8966)
  t820 = extract<63:56>(v9075)
  t821 = extract<55:48>(v9075)
  t822 = extract<47:40>(v9075)
  t823 = extract<39:32>(v9075)
  t824 = extract<31:24>(v9075)
  t825 = extract<23:16>(v9075)
  t826 = extract<15:8>(v9075)
  t827 = extract<63:56>(v9169)
  t828 = extract<55:48>(v9169)
  t829 = extract<47:40>(v9169)
  t830 = extract<39:32>(v9169)
  t831 = extract<31:24>(v9169)
  t832 = extract<23:16>(v9169)
  t833 = extract<15:8>(v9169)
  t834 = extract<63:56>(v9330)
  t835 = extract<55:48>(v9330)
  t836 = extract<47:40>(v9330)
  t837 = extract<39:32>(v9330)
  t838 = extract<31:24>(v9330)
  t839 = extract<23:16>(v9330)
  t840 = extract<15:8>(v9330)
  t841 = extract<63:56>(v9338)
  t842 = extract<55:48>(v9338)
  t843 = extract<47:40>(v9338)
  t844 = extract<39:32>(v9338)
  t845 = extract<31:24>(v9338)
  t846 = extract<23:16>(v9338)
  t847 = extract<15:8>(v9338)
  t848 = extract<63:56>(v9370)
  t849 = extract<55:48>(v9370)
  t850 = extract<47:40>(v9370)
  t851 = extract<39:32>(v9370)
  t852 = extract<31:24>(v9370)
  t853 = extract<23:16>(v9370)
  t854 = extract<15:8>(v9370)
  t855 = extract<63:56>(v9368)
  t856 = extract<55:48>(v9368)
  t857 = extract<47:40>(v9368)
  t858 = extract<39:32>(v9368)
  t859 = extract<31:24>(v9368)
  t860 = extract<23:16>(v9368)
  t861 = extract<15:8>(v9368)
  t862 = extract<7:0>(v9516)
  t863 = (0x2 * extract<7:0>(v9516))
  t864 = (0x3 * extract<7:0>(v9516))
  t865 = (0x4 * extract<7:0>(v9516))
  t866 = (0x5 * extract<7:0>(v9516))
  t867 = (0x6 * extract<7:0>(v9516))
  t868 = (0x7 * extract<7:0>(v9516))
  t869 = (0x8 * extract<7:0>(v9516))
  t870 = (0x9 * extract<7:0>(v9516))
  t871 = (0xa * extract<7:0>(v9516))
  t872 = (0xb * extract<7:0>(v9516))
  t873 = (0xc * extract<7:0>(v9516))
  t874 = (0xd * extract<7:0>(v9516))
  t875 = (0xe * extract<7:0>(v9516))
  t876 = (0xf * extract<7:0>(v9516))
  t877 = (0x10 * extract<7:0>(v9516))
  t878 = (0x11 * extract<7:0>(v9516))
  t879 = (0x12 * extract<7:0>(v9516))
  t880 = (0x13 * extract<7:0>(v9516))
  t881 = (0x14 * extract<7:0>(v9516))
  t882 = (0x15 * extract<7:0>(v9516))
  t883 = (0x16 * extract<7:0>(v9516))
  t884 = (0x17 * extract<7:0>(v9516))
  t885 = (0x18 * extract<7:0>(v9516))
  t886 = (0x19 * extract<7:0>(v9516))
  t887 = (0x1a * extract<7:0>(v9516))
  t888 = (0x1b * extract<7:0>(v9516))
  t889 = (0x1c * extract<7:0>(v9516))
  t890 = (0x1d * extract<7:0>(v9516))
  t891 = (0x1e * extract<7:0>(v9516))
  t892 = (0x1f * extract<7:0>(v9516))
  t893 = (0x20 * extract<7:0>(v9516))
  t894 = (0x21 * extract<7:0>(v9516))
  t895 = (0x22 * extract<7:0>(v9516))
  t896 = (0x23 * extract<7:0>(v9516))
  t897 = (0x24 * extract<7:0>(v9516))
  t898 = (0x25 * extract<7:0>(v9516))
  t899 = (0x26 * extract<7:0>(v9516))
  t900 = (0x27 * extract<7:0>(v9516))
  t901 = (0x28 * extract<7:0>(v9516))
  t902 = (0x29 * extract<7:0>(v9516))
  t903 = (0x2a * extract<7:0>(v9516))
  t904 = (0x2b * extract<7:0>(v9516))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14242ca19: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141efd70c: mov rbp, rsp
    rbp = v2770;

    // 0x141efd716: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141efd740: mov rax, rcx
    rax = v2814;

    // 0x141efd746: mov r10, rax
    r10 = v2822;

    // 0x141efd752: mov rdi, rcx
    rdi = v2814;

    // 0x141efd755: mov r8, rcx
    r8 = v2814;

    // 0x141efd764: mov rbx, rdi
    rbx = v2839;

    // 0x141efd76a: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x141efd78b: mov r9, rdx
    r9 = v2906;

    // 0x141efd7b3: mov rsi, r15
    rsi = v2910;

    // 0x141efd7b9: imul rsi, r9
    rsi = v2944;

    // 0x141efd7bd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141efd7c8: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141efd7d1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141efd7e6: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141efd7ef: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141efd7fe: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141efd80d: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x141efd81c: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x141efd82b: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x141efd83a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141efd846: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2057;

    // 0x141efd855: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x141efd864: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141efd873: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x141efd89f: mov rcx, r15
    rcx = v2910;

    // 0x141efd8a5: imul rcx, r9
    rcx = v3205;

    // 0x141efd8a9: mov rcx, qword ptr [rcx + rdx]
    rcx = v2934;

    // 0x141efd8c1: mov rsi, r10
    rsi = v2829;

    // 0x141efd8d6: mov rdi, r15
    rdi = v2910;

    // 0x141efd8dc: imul rdi, r9
    rdi = v3286;

    // 0x141efd906: mov rdx, r15
    rdx = v2910;

    // 0x141efd90c: imul rdx, r9
    rdx = v3365;

    // 0x141efd910: mov rax, r9
    rax = v2908;

    // 0x141efd930: mov r9, r15
    r9 = v2910;

    // 0x141efd936: imul r9, rax
    r9 = v3439;

    // 0x141efd94e: mov r11, qword ptr [rbp - 0x40]
    r11 = v3008;

    // 0x141efd952: mov r8, r11
    r8 = v3470;

    // 0x141efd955: shr r8, 0x26
    r8 = t1;

    // 0x141efd95e: and r8d, ebx
    r8 = t2;

    // 0x141efd961: mov rbx, r11
    rbx = v3470;

    // 0x141efd964: mov r15, r11
    r15 = v3470;

    // 0x141efd967: shr rbx, 0x23
    rbx = t3;

    // 0x141efd96b: mov r11d, ebx
    r11 = t4;

    // 0x141efd96e: and r11d, 7
    r11 = t5;

    // 0x141efd972: lea r8d, [r11 + r8*8]
    r8 = t6;

    // 0x141efd976: and ebx, 0x1fc00000
    rbx = t7;

    // 0x141efd97c: or ebx, r8d
    rbx = t8;

    // 0x141efd989: mov rax, qword ptr [rbp - 0x48]
    rax = v3086;

    // 0x141efd98d: mov r8, rax
    r8 = v3534;

    // 0x141efd990: and r8, r11
    r8 = t9;

    // 0x141efd993: mov r14d, r15d
    r14 = t10;

    // 0x141efd99c: and r14d, r11d
    r14 = t11;

    // 0x141efd99f: shl r14d, 3
    r14 = t12;

    // 0x141efd9ad: and r11, r15
    r11 = t13;

    // 0x141efd9b0: lea r15, [r14 + r11*8]
    r15 = t14;

    // 0x141efd9ba: seta r11b
    r11 = t15;

    // 0x141efd9be: mov rdi, qword ptr [rdi + r10]
    rdi = v2934;

    // 0x141efd9c9: add r11d, ebx
    r11 = t16;

    // 0x141efd9cc: mov rdi, r11
    rdi = v3608;

    // 0x141efd9cf: shl rdi, 0x26
    rdi = t17;

    // 0x141efd9d3: add r15, rax
    r15 = t18;

    // 0x141efd9d6: lea r10, [r15 + rdi]
    r10 = t19;

    // 0x141efd9da: add rdi, r15
    rdi = t20;

    // 0x141efd9dd: add rdi, 0xc
    rdi = t21;

    // 0x141efd9e1: shr rax, 0x27
    rax = t22;

    // 0x141efd9e5: shr r11d, 1
    r11 = t23;

    // 0x141efd9e8: add r11d, eax
    r11 = t24;

    // 0x141efd9f5: and r10, rax
    r10 = t25;

    // 0x141efd9f8: and rdi, rax
    rdi = t26;

    // 0x141efda00: seta al
    rax = t27;

    // 0x141efda03: mov rcx, qword ptr [rdx + rcx]
    rcx = v2934;

    // 0x141efda11: adc eax, r11d
    rax = t28;

    // 0x141efda14: sub rdi, rsi
    rdi = t29;

    // 0x141efda1b: sub rdi, r9
    rdi = t30;

    // 0x141efda1e: shl rax, 0x27
    rax = t31;

    // 0x141efda22: add rdi, rax
    rdi = t32;

    // 0x141efda33: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3034;

    // 0x141efda54: mov r11, r13
    r11 = v3468;

    // 0x141efda57: imul rdi, r13
    rdi = v3763;

    // 0x141efda5b: imul rax, r13
    rax = v3802;

    // 0x141efda5f: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2837;

    // 0x141efda7a: mov r9, qword ptr [rbp - 0x10]
    r9 = v2829;

    // 0x141efda81: mov r10, qword ptr [rbp - 0x38]
    r10 = v2863;

    // 0x141efda9d: mov rcx, r8
    rcx = v3782;

    // 0x141efdaa0: mov r13, r8
    r13 = v3782;

    // 0x141efdaa6: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2908;

    // 0x141efdaaa: imul rcx, rbx
    rcx = v3886;

    // 0x141efdab1: mov rdx, rdi
    rdx = v3855;

    // 0x141efdad7: add rsi, rdx
    rsi = v3951;

    // 0x141efdae2: imul rsi, r11
    rsi = v3959;

    // 0x141efdb04: mov rax, r13
    rax = v3884;

    // 0x141efdb0a: imul rax, rbx
    rax = v4029;

    // 0x141efdb11: mov rsi, rdx
    rsi = v3967;

    // 0x141efdb1b: mov rdx, qword ptr [rbp - 8]
    rdx = v2995;

    // 0x141efdb1f: lea rcx, [rsi + rdx]
    rcx = v4062;

    // 0x141efdb3a: imul rcx, r11
    rcx = v4111;

    // 0x141efdb3e: mov rdx, qword ptr [rcx + rax]
    rdx = t33;

    // 0x141efdb46: mov rax, qword ptr [rbp - 0xc0]
    rax = v2792;

    // 0x141efdb50: mov rcx, rax
    rcx = v4138;

    // 0x141efdb5d: mov r13, qword ptr [rbp - 0x78]
    r13 = v2873;

    // 0x141efdb67: mov r9, rcx
    r9 = v4146;

    // 0x141efdb80: mov rax, rdx
    rax = v4123;

    // 0x141efdb83: or rax, rcx
    rax = t34;

    // 0x141efdb86: mov rcx, rdx
    rcx = v4123;

    // 0x141efdb89: sub rcx, rax
    rcx = t35;

    // 0x141efdbaa: add rcx, qword ptr [rbp - 0xb8]
    rcx = t36;

    // 0x141efdbb1: add rcx, rax
    rcx = t37;

    // 0x141efdbbd: mov r10, rdi
    r10 = v3984;

    // 0x141efdbc4: mov r15, rdi
    r15 = v3984;

    // 0x141efdbd8: mov rcx, r14
    rcx = v4298;

    // 0x141efdbe6: mov rsi, rbx
    rsi = v4311;

    // 0x141efdbf8: add rsi, rdi
    rsi = v4324;

    // 0x141efdbfb: mov rdx, rsi
    rdx = v4339;

    // 0x141efdbfe: add rsi, rcx
    rsi = v4304;

    // 0x141efdc0b: add r11, rsi
    r11 = v4357;

    // 0x141efdc28: add rdi, rsi
    rdi = v4384;

    // 0x141efdc2b: mov rax, rdi
    rax = v4386;

    // 0x141efdc55: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3810;

    // 0x141efdc59: imul r9, rcx
    r9 = v4434;

    // 0x141efdc61: imul r8, rcx
    r8 = v4182;

    // 0x141efdc69: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4123;

    // 0x141efdc77: and rcx, r8
    rcx = t38;

    // 0x141efdc81: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4241;

    // 0x141efdc85: and rcx, r8
    rcx = t39;

    // 0x141efdcb3: mov rdx, r8
    rdx = v4476;

    // 0x141efdcb6: mov r13, rdi
    r13 = v4396;

    // 0x141efdcdd: mov r9, r13
    r9 = v4577;

    // 0x141efdd1c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3984;

    // 0x141efdd33: mov rsi, rcx
    rsi = v4536;

    // 0x141efdd3c: mov r10, qword ptr [rbp - 0x80]
    r10 = v4518;

    // 0x141efdd53: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4557;

    // 0x141efdd87: mov r11, rsi
    r11 = v4867;

    // 0x141efddab: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4203;

    // 0x141efddb2: mov r15, qword ptr [rbp - 0x28]
    r15 = v4241;

    // 0x141efddb6: lea rax, [rsi + r15]
    rax = t40;

    // 0x141efddba: add rax, rdi
    rax = t41;

    // 0x141efddbd: mov rdx, rdi
    rdx = v4920;

    // 0x141efddc0: or rdx, r15
    rdx = t42;

    // 0x141efddc3: sub rax, rdx
    rax = t43;

    // 0x141efddc6: add rdi, r15
    rdi = t44;

    // 0x141efddc9: mov r8, rdi
    r8 = v4958;

    // 0x141efddcc: sub rdi, rdx
    rdi = t45;

    // 0x141efddd5: add rsi, r12
    rsi = t46;

    // 0x141efddd8: mov r14, rdi
    r14 = v4968;

    // 0x141efdddb: and rdi, rsi
    rdi = t47;

    // 0x141efddde: mov rdx, rsi
    rdx = v4978;

    // 0x141efdde1: add rax, r12
    rax = t48;

    // 0x141efdde4: mov rsi, rax
    rsi = v4997;

    // 0x141efdde7: sub rax, rdi
    rax = t49;

    // 0x141efddea: mov r10, qword ptr [rbp - 0x48]
    r10 = v4123;

    // 0x141efddee: mov rdi, r10
    rdi = v5015;

    // 0x141efddf1: shr rdi, 0x27
    rdi = t50;

    // 0x141efddfa: mov r9d, edi
    r9 = t51;

    // 0x141efddfd: or r9d, ebx
    r9 = t52;

    // 0x141efde00: sub edi, r9d
    rdi = t53;

    // 0x141efde25: and r8, r9
    r8 = t54;

    // 0x141efde28: and r14, r9
    r14 = t55;

    // 0x141efde2b: and rdx, r9
    rdx = t56;

    // 0x141efde2e: and rsi, r9
    rsi = t57;

    // 0x141efde31: add r12, r10
    r12 = t58;

    // 0x141efde34: and r12, r9
    r12 = t59;

    // 0x141efde3e: adc edi, 0
    rdi = t60;

    // 0x141efde41: add rcx, r13
    rcx = v4903;

    // 0x141efde44: shr r15, 0x27
    r15 = t61;

    // 0x141efde4e: or r9d, r15d
    r9 = t62;

    // 0x141efde5b: seta r10b
    r10 = t63;

    // 0x141efde65: seta r11b
    r11 = t64;

    // 0x141efde6c: sbb edi, 0
    rdi = t65;

    // 0x141efde6f: add ebx, edi
    rbx = t66;

    // 0x141efde71: lea r8d, [rcx + r15]
    r8 = t67;

    // 0x141efde75: sub r8d, r9d
    r8 = t68;

    // 0x141efde78: add r8d, r10d
    r8 = t69;

    // 0x141efde7b: sub r8d, r11d
    r8 = t70;

    // 0x141efde7e: and r8d, ebx
    r8 = t71;

    // 0x141efde81: add edi, r15d
    rdi = t72;

    // 0x141efde84: add edi, 0x17ffe00
    rdi = t73;

    // 0x141efde8a: add edi, ecx
    rdi = t74;

    // 0x141efde8c: sub edi, r9d
    rdi = t75;

    // 0x141efde8f: add edi, r10d
    rdi = t76;

    // 0x141efde92: sub edi, r11d
    rdi = t77;

    // 0x141efde98: adc edi, 0
    rdi = t78;

    // 0x141efdea5: and rax, rcx
    rax = t79;

    // 0x141efdeab: sbb edi, r8d
    rdi = t80;

    // 0x141efdeae: mov rcx, qword ptr [rbp - 8]
    rcx = v2995;

    // 0x141efdeb9: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4444;

    // 0x141efdec1: shl rdi, 0x27
    rdi = t81;

    // 0x141efdec5: or rdi, rax
    rdi = t82;

    // 0x141efdec8: mov rax, qword ptr [rbp - 0x58]
    rax = v4459;

    // 0x141efded5: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2837;

    // 0x141efdef0: mov r9, qword ptr [rbp - 0x38]
    r9 = v2863;

    // 0x141efdf0b: mov r11, qword ptr [rbp - 0x78]
    r11 = v2873;

    // 0x141efdf12: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v3034;

    // 0x141efdf19: mov rdx, rsi
    rdx = v5474;

    // 0x141efdf22: mov rcx, r8
    rcx = v5372;

    // 0x141efdf28: mov r14, qword ptr [rbp - 0x30]
    r14 = v2908;

    // 0x141efdf2c: imul rcx, r14
    rcx = v5496;

    // 0x141efdf43: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3810;

    // 0x141efdf47: imul rcx, rbx
    rcx = v5528;

    // 0x141efdf64: mov rcx, r9
    rcx = v5437;

    // 0x141efdf71: mov rdx, rcx
    rdx = v5589;

    // 0x141efdf81: mov rcx, rsi
    rcx = v5474;

    // 0x141efdf8a: mov rax, r8
    rax = v5372;

    // 0x141efdf90: imul rax, r14
    rax = v5627;

    // 0x141efdfa7: imul rax, rbx
    rax = v5657;

    // 0x141efdfee: imul rcx, rbx
    rcx = v5701;

    // 0x141efe004: imul rcx, qword ptr [rbp - 0x70]
    rcx = t83;

    // 0x141efe013: mov rax, rcx
    rax = v5755;

    // 0x141efe016: mov r9, rcx
    r9 = v5755;

    // 0x141efe019: xor rax, rsi
    rax = t84;

    // 0x141efe01c: imul rax, rsi
    rax = t85;

    // 0x141efe020: mov rcx, rax
    rcx = v5772;

    // 0x141efe023: shr rcx, 0x3c
    rcx = t86;

    // 0x141efe027: mov rdx, rax
    rdx = v5772;

    // 0x141efe02a: shr rdx, 0x20
    rdx = t87;

    // 0x141efe02e: shr rdx, cl
    rdx = t88;

    // 0x141efe031: xor rdx, rax
    rdx = t89;

    // 0x141efe03e: mov r8, r9
    r8 = v5763;

    // 0x141efe041: xor r8, rdi
    r8 = t90;

    // 0x141efe044: imul r8, rdi
    r8 = t91;

    // 0x141efe048: mov rcx, r8
    rcx = v5819;

    // 0x141efe04b: shr rcx, 0x3c
    rcx = t92;

    // 0x141efe04f: mov rax, r8
    rax = v5819;

    // 0x141efe052: shr rax, 0x20
    rax = t93;

    // 0x141efe056: shr rax, cl
    rax = t94;

    // 0x141efe059: imul rdx, rsi
    rdx = t95;

    // 0x141efe05d: xor rax, r8
    rax = t96;

    // 0x141efe060: imul rax, rdi
    rax = t97;

    // 0x141efe064: xor rdx, rax
    rdx = t98;

    // 0x141efe071: mov r8, r9
    r8 = v5763;

    // 0x141efe074: mov r10, r9
    r10 = v5763;

    // 0x141efe077: xor r8, rdi
    r8 = t99;

    // 0x141efe07a: imul r8, rdi
    r8 = t100;

    // 0x141efe07e: mov rcx, r8
    rcx = v5883;

    // 0x141efe081: shr rcx, 0x3c
    rcx = t101;

    // 0x141efe085: mov r9, r8
    r9 = v5883;

    // 0x141efe088: shr r9, 0x20
    r9 = t102;

    // 0x141efe08c: shr r9, cl
    r9 = t103;

    // 0x141efe099: add rsi, rdx
    rsi = t104;

    // 0x141efe09c: xor r9, r8
    r9 = t105;

    // 0x141efe09f: imul r9, rdi
    r9 = t106;

    // 0x141efe0a3: xor r9, rax
    r9 = t107;

    // 0x141efe0b0: xor rdx, r9
    rdx = t108;

    // 0x141efe0bd: mov r8, r10
    r8 = v5874;

    // 0x141efe0c4: xor r8, rdi
    r8 = t109;

    // 0x141efe0c7: imul r8, rdi
    r8 = t110;

    // 0x141efe0cb: mov rcx, r8
    rcx = v5971;

    // 0x141efe0ce: shr rcx, 0x3c
    rcx = t111;

    // 0x141efe0d2: mov r9, r8
    r9 = v5971;

    // 0x141efe0d5: shr r9, 0x20
    r9 = t112;

    // 0x141efe0d9: shr r9, cl
    r9 = t113;

    // 0x141efe0dc: xor r9, r8
    r9 = t114;

    // 0x141efe0df: imul r9, rdi
    r9 = t115;

    // 0x141efe0e3: xor r9, rax
    r9 = t116;

    // 0x141efe0f0: xor rcx, r9
    rcx = t117;

    // 0x141efe0f5: or rcx, rdx
    rcx = t118;

    // 0x141efe0f8: sete dil
    rdi = t119;

    // 0x141efe106: mov r8, r10
    r8 = v5874;

    // 0x141efe109: xor r8, rdx
    r8 = t120;

    // 0x141efe10c: imul r8, rdx
    r8 = t121;

    // 0x141efe110: mov rcx, r8
    rcx = v6054;

    // 0x141efe113: shr rcx, 0x3c
    rcx = t122;

    // 0x141efe117: mov r9, r8
    r9 = v6054;

    // 0x141efe11a: shr r9, 0x20
    r9 = t123;

    // 0x141efe11e: shr r9, cl
    r9 = t124;

    // 0x141efe121: xor r9, r8
    r9 = t125;

    // 0x141efe124: imul r9, rdx
    r9 = t126;

    // 0x141efe128: xor r9, rax
    r9 = t127;

    // 0x141efe13a: sete dl
    rdx = t128;

    // 0x141efe13d: and edx, edi
    rdx = t129;

    // 0x141efe13f: imul rdx, rsi
    rdx = t130;

    // 0x141efe14d: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3021;

    // 0x141efe154: mov rdi, rbx
    rdi = v6134;

    // 0x141efe157: xor rdi, rsi
    rdi = t131;

    // 0x141efe15a: imul rdi, rsi
    rdi = t132;

    // 0x141efe15e: mov rcx, rdi
    rcx = v6145;

    // 0x141efe161: shr rcx, 0x3c
    rcx = t133;

    // 0x141efe165: mov rax, rdi
    rax = v6145;

    // 0x141efe168: shr rax, 0x20
    rax = t134;

    // 0x141efe16c: shr rax, cl
    rax = t135;

    // 0x141efe179: mov r9, rbx
    r9 = v6134;

    // 0x141efe17c: xor r9, r8
    r9 = t136;

    // 0x141efe17f: imul r9, r8
    r9 = t137;

    // 0x141efe183: mov rcx, r9
    rcx = v6185;

    // 0x141efe186: shr rcx, 0x3c
    rcx = t138;

    // 0x141efe18a: mov r10, r9
    r10 = v6185;

    // 0x141efe18d: shr r10, 0x20
    r10 = t139;

    // 0x141efe191: shr r10, cl
    r10 = t140;

    // 0x141efe194: xor rax, rdi
    rax = t141;

    // 0x141efe197: imul rax, rsi
    rax = t142;

    // 0x141efe19b: xor r10, r9
    r10 = t143;

    // 0x141efe19e: imul r10, r8
    r10 = t144;

    // 0x141efe1a2: xor r10, rax
    r10 = t145;

    // 0x141efe1af: xor rsi, r10
    rsi = t146;

    // 0x141efe1bc: mov r8, rbx
    r8 = v6134;

    // 0x141efe1bf: xor r8, rdi
    r8 = t147;

    // 0x141efe1c2: imul r8, rdi
    r8 = t148;

    // 0x141efe1c6: mov rcx, r8
    rcx = v6263;

    // 0x141efe1c9: shr rcx, 0x3c
    rcx = t149;

    // 0x141efe1cd: mov r9, r8
    r9 = v6263;

    // 0x141efe1d0: shr r9, 0x20
    r9 = t150;

    // 0x141efe1d4: shr r9, cl
    r9 = t151;

    // 0x141efe1d7: xor r9, r8
    r9 = t152;

    // 0x141efe1da: imul r9, rdi
    r9 = t153;

    // 0x141efe1de: xor r9, rax
    r9 = t154;

    // 0x141efe1eb: xor rdi, r9
    rdi = t155;

    // 0x141efe1f8: mov r9, rbx
    r9 = v6134;

    // 0x141efe1fb: xor r9, r8
    r9 = t156;

    // 0x141efe1fe: imul r9, r8
    r9 = t157;

    // 0x141efe202: mov rcx, r9
    rcx = v6330;

    // 0x141efe205: shr rcx, 0x3c
    rcx = t158;

    // 0x141efe209: mov r10, r9
    r10 = v6330;

    // 0x141efe20c: shr r10, 0x20
    r10 = t159;

    // 0x141efe210: shr r10, cl
    r10 = t160;

    // 0x141efe213: or rdi, rsi
    rdi = t161;

    // 0x141efe216: xor r10, r9
    r10 = t162;

    // 0x141efe219: imul r10, r8
    r10 = t163;

    // 0x141efe21d: xor r10, rax
    r10 = t164;

    // 0x141efe22a: xor rcx, r10
    rcx = t165;

    // 0x141efe241: sub r13, rdx
    r13 = t166;

    // 0x141efe244: add r13, 0xed734
    r13 = t167;

    // 0x141efe24b: imul r13, rsi
    r13 = v6423;

    // 0x141efe255: or rcx, rdi
    rcx = t168;

    // 0x141efe258: sete sil
    rsi = t169;

    // 0x141efe25c: mov r9, rsi
    r9 = v6460;

    // 0x141efe269: mov rdi, rbx
    rdi = v6134;

    // 0x141efe26c: xor rdi, rsi
    rdi = t170;

    // 0x141efe26f: imul rdi, rsi
    rdi = t171;

    // 0x141efe273: mov rcx, rdi
    rcx = v6475;

    // 0x141efe276: shr rcx, 0x3c
    rcx = t172;

    // 0x141efe27a: mov r8, rdi
    r8 = v6475;

    // 0x141efe27d: shr r8, 0x20
    r8 = t173;

    // 0x141efe281: shr r8, cl
    r8 = t174;

    // 0x141efe284: and r9d, r14d
    r9 = t175;

    // 0x141efe28b: xor r8, rdi
    r8 = t176;

    // 0x141efe28e: imul r8, rsi
    r8 = t177;

    // 0x141efe292: xor r8, rax
    r8 = t178;

    // 0x141efe295: mov rax, qword ptr [rbp - 0xc8]
    rax = v2956;

    // 0x141efe29c: add rax, rdx
    rax = t179;

    // 0x141efe2a3: add rdx, r13
    rdx = t180;

    // 0x141efe2a6: sub r8, rdx
    r8 = t181;

    // 0x141efe2b3: add rax, r8
    rax = t182;

    // 0x141efe2b6: imul rax, r9
    rax = t183;

    // 0x141efe2ba: mov r14, rax
    r14 = v6588;

    // 0x141efe2d3: mov r10, r11
    r10 = v5465;

    // 0x141efe2d9: mov r11, rcx
    r11 = v6624;

    // 0x141efe2e6: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3008;

    // 0x141efe2ea: mov rdi, rbx
    rdi = v6630;

    // 0x141efe2ed: xor rdi, rsi
    rdi = t184;

    // 0x141efe2f0: imul rdi, rsi
    rdi = t185;

    // 0x141efe2f4: mov rcx, rdi
    rcx = v6641;

    // 0x141efe2f7: shr rcx, 0x3c
    rcx = t186;

    // 0x141efe2fb: mov rax, rdi
    rax = v6641;

    // 0x141efe2fe: shr rax, 0x20
    rax = t187;

    // 0x141efe302: shr rax, cl
    rax = t188;

    // 0x141efe305: xor rax, rdi
    rax = t189;

    // 0x141efe312: mov r9, rbx
    r9 = v6630;

    // 0x141efe315: xor r9, r8
    r9 = t190;

    // 0x141efe318: imul r9, r8
    r9 = t191;

    // 0x141efe31c: mov rcx, r9
    rcx = v6688;

    // 0x141efe31f: shr rcx, 0x3c
    rcx = t192;

    // 0x141efe323: mov rdi, r9
    rdi = v6688;

    // 0x141efe326: shr rdi, 0x20
    rdi = t193;

    // 0x141efe32a: shr rdi, cl
    rdi = t194;

    // 0x141efe32d: imul rax, rsi
    rax = t195;

    // 0x141efe331: xor rdi, r9
    rdi = t196;

    // 0x141efe334: imul rdi, r8
    rdi = t197;

    // 0x141efe338: xor rdi, rax
    rdi = t198;

    // 0x141efe345: mov r8, rbx
    r8 = v6630;

    // 0x141efe348: xor r8, rsi
    r8 = t199;

    // 0x141efe34b: imul r8, rsi
    r8 = t200;

    // 0x141efe34f: mov rcx, r8
    rcx = v6750;

    // 0x141efe352: shr rcx, 0x3c
    rcx = t201;

    // 0x141efe356: mov r9, r8
    r9 = v6750;

    // 0x141efe359: shr r9, 0x20
    r9 = t202;

    // 0x141efe35d: shr r9, cl
    r9 = t203;

    // 0x141efe36a: xor rcx, rdi
    rcx = t204;

    // 0x141efe36d: xor r9, r8
    r9 = t205;

    // 0x141efe370: imul r9, rsi
    r9 = t206;

    // 0x141efe374: xor r9, rax
    r9 = t207;

    // 0x141efe381: xor rsi, r9
    rsi = t208;

    // 0x141efe384: or rsi, rcx
    rsi = t209;

    // 0x141efe391: mov r8, rbx
    r8 = v6630;

    // 0x141efe394: mov r15, rbx
    r15 = v6630;

    // 0x141efe397: xor r8, rdi
    r8 = t210;

    // 0x141efe39a: imul r8, rdi
    r8 = t211;

    // 0x141efe39e: mov rcx, r8
    rcx = v6835;

    // 0x141efe3a1: shr rcx, 0x3c
    rcx = t212;

    // 0x141efe3a5: mov r9, r8
    r9 = v6835;

    // 0x141efe3a8: shr r9, 0x20
    r9 = t213;

    // 0x141efe3ac: shr r9, cl
    r9 = t214;

    // 0x141efe3af: xor r9, r8
    r9 = t215;

    // 0x141efe3b2: imul r9, rdi
    r9 = t216;

    // 0x141efe3b6: xor r9, rax
    r9 = t217;

    // 0x141efe3c3: xor rcx, r9
    rcx = t218;

    // 0x141efe3c6: mov rbx, r10
    rbx = v6622;

    // 0x141efe3ce: add rdx, r14
    rdx = t219;

    // 0x141efe3db: sub r10, rdx
    r10 = t220;

    // 0x141efe3de: neg rdx
    rdx = t221;

    // 0x141efe3e5: imul r10, r12
    r10 = v6912;

    // 0x141efe3eb: or rcx, rsi
    rcx = t222;

    // 0x141efe3ee: sete dil
    rdi = t223;

    // 0x141efe3fc: mov r9, r15
    r9 = v6826;

    // 0x141efe3ff: xor r9, rsi
    r9 = t224;

    // 0x141efe402: imul r9, rsi
    r9 = t225;

    // 0x141efe406: mov rcx, r9
    rcx = v6961;

    // 0x141efe409: shr rcx, 0x3c
    rcx = t226;

    // 0x141efe40d: mov r8, r9
    r8 = v6961;

    // 0x141efe410: shr r8, 0x20
    r8 = t227;

    // 0x141efe414: shr r8, cl
    r8 = t228;

    // 0x141efe417: and r11d, edi
    r11 = t229;

    // 0x141efe41e: xor r8, r9
    r8 = t230;

    // 0x141efe421: imul r8, rsi
    r8 = t231;

    // 0x141efe425: xor r8, rax
    r8 = t232;

    // 0x141efe42f: mov rax, rdx
    rax = v6920;

    // 0x141efe432: sub rax, r10
    rax = t233;

    // 0x141efe446: add rcx, r8
    rcx = t234;

    // 0x141efe449: add rcx, rax
    rcx = t235;

    // 0x141efe44c: imul rcx, r11
    rcx = t236;

    // 0x141efe457: add r10, rcx
    r10 = t237;

    // 0x141efe461: sub rdx, r10
    rdx = t238;

    // 0x141efe46e: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3984;

    // 0x141efe472: mov r14, rsi
    r14 = v7121;

    // 0x141efe475: xor r14, rax
    r14 = v7119;

    // 0x141efe47c: mov rcx, r14
    rcx = v7132;

    // 0x141efe483: mov r9, r14
    r9 = v7132;

    // 0x141efe497: add rcx, rdx
    rcx = t239;

    // 0x141efe49a: mov r11, rcx
    r11 = v7163;

    // 0x141efe4ae: mov r14, rsi
    r14 = v7121;

    // 0x141efe4b1: xor r14, rdx
    r14 = v7184;

    // 0x141efe4b8: mov rcx, r14
    rcx = v7195;

    // 0x141efe4bf: mov r10, r14
    r10 = v7195;

    // 0x141efe4dd: mov r14, rsi
    r14 = v7121;

    // 0x141efe4e0: xor r14, rdx
    r14 = v7242;

    // 0x141efe4e7: mov rcx, r14
    rcx = v7253;

    // 0x141efe4ee: mov r15, r14
    r15 = v7253;

    // 0x141efe51f: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3810;

    // 0x141efe52e: imul r11, rax
    r11 = v7171;

    // 0x141efe549: mov r14, rsi
    r14 = v7121;

    // 0x141efe54c: xor r14, r9
    r14 = v7366;

    // 0x141efe553: mov rcx, r14
    rcx = v7377;

    // 0x141efe55a: mov r15, r14
    r15 = v7377;

    // 0x141efe58f: mov r15, rsi
    r15 = v7121;

    // 0x141efe592: mov r9, qword ptr [rbp - 8]
    r9 = v2995;

    // 0x141efe596: sub r9, rsi
    r9 = v7467;

    // 0x141efe5a3: mov rdx, rsi
    rdx = v7121;

    // 0x141efe5a6: xor rdx, r13
    rdx = v7477;

    // 0x141efe5ad: mov rcx, rdx
    rcx = v7488;

    // 0x141efe5b4: mov rax, rdx
    rax = v7488;

    // 0x141efe5c2: mov r14, r12
    r14 = v6928;

    // 0x141efe5c5: mov rbx, qword ptr [rbp - 0x60]
    rbx = v6395;

    // 0x141efe5c9: or r14, rbx
    r14 = v7528;

    // 0x141efe5cc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6505;

    // 0x141efe5d0: mov rcx, rdi
    rcx = v7539;

    // 0x141efe5d3: mov r8, qword ptr [rbp - 0x58]
    r8 = v6991;

    // 0x141efe5d7: or rcx, r8
    rcx = t240;

    // 0x141efe5de: mov r11, qword ptr [rbp - 0x28]
    r11 = v7329;

    // 0x141efe5e2: or rcx, r11
    rcx = t241;

    // 0x141efe5ec: or rcx, r14
    rcx = t242;

    // 0x141efe5ef: mov rsi, qword ptr [rbp - 0x18]
    rsi = v7447;

    // 0x141efe5f3: or rcx, rsi
    rcx = v7583;

    // 0x141efe5fd: imul r9, rcx
    r9 = t243;

    // 0x141efe601: add r9, r15
    r9 = v7610;

    // 0x141efe604: mov r15, r9
    r15 = v7614;

    // 0x141efe615: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7040;

    // 0x141efe61c: add rcx, rax
    rcx = t244;

    // 0x141efe61f: sub rcx, qword ptr [rbp - 0x100]
    rcx = t245;

    // 0x141efe626: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v7342;

    // 0x141efe62d: sub rcx, rdx
    rcx = t246;

    // 0x141efe63a: add rax, rcx
    rax = t247;

    // 0x141efe63d: mov r9, qword ptr [rbp - 0x10]
    r9 = v6431;

    // 0x141efe641: add r9, qword ptr [rbp - 0x30]
    r9 = t248;

    // 0x141efe645: add r9, qword ptr [rbp - 0x118]
    r9 = t249;

    // 0x141efe64c: add r9, qword ptr [rbp - 0x108]
    r9 = t250;

    // 0x141efe653: add r9, rdx
    r9 = t251;

    // 0x141efe65a: mov rdx, rsi
    rdx = v7590;

    // 0x141efe667: add r9, rcx
    r9 = t252;

    // 0x141efe66a: add r9, rax
    r9 = v7733;

    // 0x141efe671: mov rax, rdi
    rax = v7539;

    // 0x141efe674: or rax, rbx
    rax = t253;

    // 0x141efe677: mov rcx, rax
    rcx = v7762;

    // 0x141efe67a: mov r10, qword ptr [rbp - 0x70]
    r10 = v2969;

    // 0x141efe67e: imul rcx, r10
    rcx = t254;

    // 0x141efe690: imul rsi, rcx
    rsi = t255;

    // 0x141efe694: add rsi, qword ptr [rbp - 0x20]
    rsi = t256;

    // 0x141efe6a2: imul rcx, rdi
    rcx = t257;

    // 0x141efe6b0: imul rdi, r10
    rdi = t258;

    // 0x141efe6b4: imul r10, rbx
    r10 = t259;

    // 0x141efe6b8: add rdi, rcx
    rdi = t260;

    // 0x141efe6bb: add r10, rcx
    r10 = t261;

    // 0x141efe6be: or r8, r12
    r8 = t262;

    // 0x141efe6c1: imul rdi, r8
    rdi = t263;

    // 0x141efe6c5: mov rbx, r8
    rbx = v7825;

    // 0x141efe6c8: add rsi, rdi
    rsi = t264;

    // 0x141efe6cb: mov r12, qword ptr [rbp - 0x78]
    r12 = v2873;

    // 0x141efe6d8: mov r13, qword ptr [rbp - 0x98]
    r13 = v5542;

    // 0x141efe6df: mov r8, r13
    r8 = v7865;

    // 0x141efe6e5: sub r10, rdi
    r10 = t265;

    // 0x141efe6e8: add r10, r8
    r10 = v7876;

    // 0x141efe6eb: or rdx, r11
    rdx = v7563;

    // 0x141efe6ee: imul r10, rdx
    r10 = v7884;

    // 0x141efe6f2: add r10, rsi
    r10 = t266;

    // 0x141efe6f5: mov r11, qword ptr [rbp - 0x120]
    r11 = v2673;

    // 0x141efe703: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3021;

    // 0x141efe70a: mov rcx, r8
    rcx = v7935;

    // 0x141efe70d: mov rsi, qword ptr [rbp - 0x128]
    rsi = v2982;

    // 0x141efe714: sub rcx, rsi
    rcx = t267;

    // 0x141efe717: imul rcx, rdx
    rcx = v7941;

    // 0x141efe71b: mov r10, rdx
    r10 = v7892;

    // 0x141efe71e: add rcx, rsi
    rcx = t268;

    // 0x141efe729: mov r15, r11
    r15 = v7911;

    // 0x141efe72c: mov rdx, qword ptr [rbp - 8]
    rdx = v7545;

    // 0x141efe730: or rdx, r14
    rdx = t269;

    // 0x141efe737: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3008;

    // 0x141efe73b: sub rcx, r13
    rcx = v8007;

    // 0x141efe73e: imul rcx, rdx
    rcx = t270;

    // 0x141efe742: add rcx, r13
    rcx = v8017;

    // 0x141efe745: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v5048;

    // 0x141efe750: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v4647;

    // 0x141efe757: sub rsi, rcx
    rsi = t271;

    // 0x141efe75a: add rsi, rdi
    rsi = t272;

    // 0x141efe75d: imul rsi, r10
    rsi = v8048;

    // 0x141efe761: mov r11, r10
    r11 = v7953;

    // 0x141efe764: add rsi, rcx
    rsi = t273;

    // 0x141efe76b: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3855;

    // 0x141efe772: mov rsi, r8
    rsi = v7935;

    // 0x141efe775: sub rsi, rcx
    rsi = v8083;

    // 0x141efe778: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v7592;

    // 0x141efe77f: imul rsi, rdx
    rsi = t274;

    // 0x141efe783: add rsi, rcx
    rsi = v8095;

    // 0x141efe78d: mov rsi, rax
    rsi = v7762;

    // 0x141efe790: mov r10, qword ptr [rbp - 0xc0]
    r10 = v2792;

    // 0x141efe797: imul rsi, r10
    rsi = t275;

    // 0x141efe7a5: mov rdi, rsi
    rdi = v8122;

    // 0x141efe7a8: imul rdi, rcx
    rdi = t276;

    // 0x141efe7ac: add rdi, qword ptr [rbp - 0xa8]
    rdi = t277;

    // 0x141efe7bd: imul rsi, r8
    rsi = t278;

    // 0x141efe7cf: add r8, rsi
    r8 = t279;

    // 0x141efe7d6: add rcx, rsi
    rcx = t280;

    // 0x141efe7d9: imul r8, rbx
    r8 = t281;

    // 0x141efe7dd: mov r14, rbx
    r14 = v7836;

    // 0x141efe7e4: add rdi, r8
    rdi = t282;

    // 0x141efe7e7: sub rcx, r8
    rcx = t283;

    // 0x141efe7ea: imul rcx, r11
    rcx = v8199;

    // 0x141efe7ee: mov rbx, r11
    rbx = v8060;

    // 0x141efe7f1: add rcx, rdi
    rcx = t284;

    // 0x141efe7fb: mov rsi, r13
    rsi = v7865;

    // 0x141efe7fe: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3112;

    // 0x141efe805: or rsi, r9
    rsi = v8234;

    // 0x141efe808: lea rcx, [r9 + r13]
    rcx = v8234;

    // 0x141efe80c: mov r10, r13
    r10 = v7865;

    // 0x141efe80f: mov rdi, rcx
    rdi = v8243;

    // 0x141efe815: mov rsi, r9
    rsi = v8234;

    // 0x141efe822: and rsi, r11
    rsi = t285;

    // 0x141efe825: and rdi, r11
    rdi = t286;

    // 0x141efe82c: mov r8, r9
    r8 = v8234;

    // 0x141efe82f: shr r8, 0x27
    r8 = t287;

    // 0x141efe833: mov r9, r10
    r9 = v8275;

    // 0x141efe836: or r10d, r8d
    r10 = t288;

    // 0x141efe83c: adc r9d, r8d
    r9 = t289;

    // 0x141efe845: sbb r9d, r10d
    r9 = t290;

    // 0x141efe848: shl r9, 0x27
    r9 = t291;

    // 0x141efe84c: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3047;

    // 0x141efe853: sub rcx, rsi
    rcx = t292;

    // 0x141efe856: add rcx, r9
    rcx = t293;

    // 0x141efe859: imul rcx, rbx
    rcx = v8359;

    // 0x141efe861: add rcx, rsi
    rcx = t294;

    // 0x141efe879: mov r9, qword ptr [rbp - 0x148]
    r9 = v3060;

    // 0x141efe89a: add rsi, rcx
    rsi = v8407;

    // 0x141efe8a7: mov rcx, r12
    rcx = v7846;

    // 0x141efe8c5: or rcx, r9
    rcx = v8479;

    // 0x141efe8da: add rax, r8
    rax = v8453;

    // 0x141efe8dd: add r12, rax
    r12 = v8490;

    // 0x141efe8e0: add rax, qword ptr [rbp - 0x138]
    rax = v3967;

    // 0x141efe8e7: imul r12, r14
    r12 = t295;

    // 0x141efe8eb: add rsi, r12
    rsi = v8522;

    // 0x141efe8ee: sub rax, r12
    rax = t296;

    // 0x141efe8f1: imul rax, rbx
    rax = v8534;

    // 0x141efe8f5: add rax, rsi
    rax = t297;

    // 0x141efe8ff: mov rax, qword ptr [rbp - 0x160]
    rax = v3073;

    // 0x141efe906: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4123;

    // 0x141efe90a: sub rax, rcx
    rax = t298;

    // 0x141efe90d: imul rax, rdx
    rax = t299;

    // 0x141efe911: add rax, rcx
    rax = t300;

    // 0x141efe925: mov r13, qword ptr [rbp - 0x168]
    r13 = v3099;

    // 0x141efe92c: imul rax, r13
    rax = t301;

    // 0x141efe930: mov rcx, qword ptr [rbp - 0x158]
    rcx = v3594;

    // 0x141efe937: sub rax, rcx
    rax = t302;

    // 0x141efe93a: mov r10, qword ptr [rbp - 0x60]
    r10 = v6395;

    // 0x141efe93e: imul rax, r10
    rax = v8610;

    // 0x141efe942: add rax, rcx
    rax = t303;

    // 0x141efe94f: mov r11, qword ptr [rbp - 0x170]
    r11 = v3125;

    // 0x141efe956: imul r12, r11
    r12 = t304;

    // 0x141efe95a: mov r9, qword ptr [rbp - 0x150]
    r9 = v3708;

    // 0x141efe961: sub r12, r9
    r12 = t305;

    // 0x141efe964: imul r12, r10
    r12 = v8642;

    // 0x141efe968: mov r8, qword ptr [rbp - 0xc8]
    r8 = v2956;

    // 0x141efe96f: sub r8, qword ptr [rbp - 0x38]
    r8 = v8654;

    // 0x141efe980: imul r14, r10
    r14 = v8666;

    // 0x141efe98e: imul rcx, r10
    rcx = v8678;

    // 0x141efe99c: imul r10, rdi
    r10 = v8684;

    // 0x141efe9ad: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6505;

    // 0x141efe9b1: imul rdi, rsi
    rdi = t306;

    // 0x141efe9b5: sub r10, rdi
    r10 = t307;

    // 0x141efe9c2: lea rbx, [r10 + rdx]
    rbx = t308;

    // 0x141efe9c6: add rbx, 0xba6ae
    rbx = t309;

    // 0x141efe9cd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v7836;

    // 0x141efe9d1: imul rbx, rdx
    rbx = t310;

    // 0x141efe9d5: or rdx, rsi
    rdx = t311;

    // 0x141efe9d8: sub r13, rax
    r13 = t312;

    // 0x141efe9db: imul rdx, r13
    rdx = t313;

    // 0x141efe9df: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3855;

    // 0x141efe9e6: sub r13, rax
    r13 = t314;

    // 0x141efe9e9: add rax, rdx
    rax = t315;

    // 0x141efe9ec: sub r13, rdx
    r13 = t316;

    // 0x141efe9ef: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8211;

    // 0x141efe9f3: imul r13, rsi
    r13 = v8769;

    // 0x141efe9f7: add r13, rax
    r13 = t317;

    // 0x141efea01: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3112;

    // 0x141efea08: mov rax, qword ptr [rbp - 0x178]
    rax = v3217;

    // 0x141efea0f: sub rdx, rax
    rdx = t318;

    // 0x141efea12: imul rdx, qword ptr [rbp - 8]
    rdx = t319;

    // 0x141efea17: mov r13, qword ptr [rbp - 0x130]
    r13 = v4406;

    // 0x141efea28: add rax, rdx
    rax = t320;

    // 0x141efea2b: sub r13, rdx
    r13 = t321;

    // 0x141efea38: add r13, rdx
    r13 = t322;

    // 0x141efea3b: imul r13, rsi
    r13 = v8854;

    // 0x141efea3f: add r13, rax
    r13 = t323;

    // 0x141efea49: sub r11, r9
    r11 = t324;

    // 0x141efea4c: lea rax, [r12 + r9]
    rax = t325;

    // 0x141efea50: sub r11, r12
    r11 = t326;

    // 0x141efea53: mov rdx, r11
    rdx = v8895;

    // 0x141efea56: mov r11, qword ptr [rbp - 0x80]
    r11 = v6928;

    // 0x141efea5a: mov r9, qword ptr [rbp - 0x88]
    r9 = v7565;

    // 0x141efea61: or r9, r11
    r9 = t327;

    // 0x141efea64: mov r12, qword ptr [rbp - 0x18]
    r12 = v7447;

    // 0x141efea68: or r9, r12
    r9 = v8909;

    // 0x141efea6b: imul r9, rdx
    r9 = t328;

    // 0x141efea6f: add r9, rax
    r9 = t329;

    // 0x141efea79: mov r9, qword ptr [rbp - 0x38]
    r9 = v5669;

    // 0x141efea7d: mov rax, r9
    rax = v8948;

    // 0x141efea80: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3138;

    // 0x141efea87: sub rax, rdx
    rax = t330;

    // 0x141efea8a: imul rax, rsi
    rax = v8954;

    // 0x141efea8e: add rax, rdx
    rax = t331;

    // 0x141efea98: add r9, r14
    r9 = v8674;

    // 0x141efeaab: imul rax, r11
    rax = v9003;

    // 0x141efeaaf: add r8, qword ptr [rbp - 0x90]
    r8 = t332;

    // 0x141efeab9: sub r8, rax
    r8 = t333;

    // 0x141efeac6: add rax, r8
    rax = t334;

    // 0x141efeac9: imul rax, qword ptr [rbp - 0x58]
    rax = t335;

    // 0x141efeace: add rax, r9
    rax = t336;

    // 0x141efeadb: sub rdx, rax
    rdx = t337;

    // 0x141efeae2: add rdx, rax
    rdx = v9053;

    // 0x141efeaec: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2956;

    // 0x141efeaf3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8435;

    // 0x141efeb1c: add rdx, rax
    rdx = v9126;

    // 0x141efeb30: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3034;

    // 0x141efeb3a: add rax, qword ptr [rbp - 0x30]
    rax = t338;

    // 0x141efeb45: sub r10, rbx
    r10 = t339;

    // 0x141efeb52: add rax, r10
    rax = t340;

    // 0x141efeb55: imul rax, qword ptr [rbp - 0x28]
    rax = v9198;

    // 0x141efeb5a: sub r10, rax
    r10 = t341;

    // 0x141efeb67: add rdx, r10
    rdx = t342;

    // 0x141efeb71: add rcx, rdi
    rcx = t343;

    // 0x141efeb74: add rcx, rbx
    rcx = t344;

    // 0x141efeb77: add rcx, rax
    rcx = t345;

    // 0x141efeb7a: add rcx, rdx
    rcx = v9256;

    // 0x141efeb7d: add rcx, qword ptr [rbp - 0x10]
    rcx = t346;

    // 0x141efeb8b: add rax, rcx
    rax = t347;

    // 0x141efeb8e: mov r12, r15
    r12 = v7985;

    // 0x141efeb98: pop rbp
    rbp = v2057;

    // 0x1403df854: mov rsp, r12
    rsp = v9290;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7903;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7955;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v7622;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8062;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8099;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8382;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8546;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8581;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8783;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8866;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8929;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8966;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9324;

    // 0x14014ff7b: mov rax, rcx
    rax = v9318;

    // 0x14014ff88: mov r10, rsi
    r10 = v9452;

    // 0x14014ff8b: imul r10, r8
    r10 = t348;

    // 0x14014ff8f: mov rbx, r10
    rbx = v9460;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t349;

    // 0x14014ff96: mov rcx, r10
    rcx = v9460;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t350;

    // 0x14014ff9d: shr rbx, cl
    rbx = t351;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9374;

    // 0x14014ffa3: xor rbx, r10
    rbx = t352;

    // 0x14014ffa6: imul rbx, r8
    rbx = t353;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t354;

    // 0x14014ffad: shl rax, 0x30
    rax = t355;

    // 0x14014ffb1: or rax, r9
    rax = t356;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t357;

    // 0x14014ffc9: neg rcx
    rcx = t358;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t359;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t360;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t361;

    // 0x14014fff8: imul rdx, rbx
    rdx = t362;

    // 0x140150003: sub r9, rdx
    r9 = t363;

    // 0x140150006: mov rdx, rax
    rdx = v9516;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t364;
    *(uint8_t*)0x7fff001fee4e = t365;
    *(uint8_t*)0x7fff001fee4d = t366;
    *(uint8_t*)0x7fff001fee4c = t367;
    *(uint8_t*)0x7fff001fee4b = t368;
    *(uint8_t*)0x7fff001fee4a = t369;
    *(uint8_t*)0x7fff001fee49 = t370;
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
    *(uint8_t*)0x7fff001fee77 = t371;
    *(uint8_t*)0x7fff001fee76 = t372;
    *(uint8_t*)0x7fff001fee75 = t373;
    *(uint8_t*)0x7fff001fee74 = t374;
    *(uint8_t*)0x7fff001fee73 = t375;
    *(uint8_t*)0x7fff001fee72 = t376;
    *(uint8_t*)0x7fff001fee71 = t377;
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
    *(uint8_t*)0x7fff001fee97 = t378;
    *(uint8_t*)0x7fff001fee96 = t379;
    *(uint8_t*)0x7fff001fee95 = t380;
    *(uint8_t*)0x7fff001fee94 = t381;
    *(uint8_t*)0x7fff001fee93 = t382;
    *(uint8_t*)0x7fff001fee92 = t383;
    *(uint8_t*)0x7fff001fee91 = t384;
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
    *(uint8_t*)0x7fff001feecf = t385;
    *(uint8_t*)0x7fff001feece = t386;
    *(uint8_t*)0x7fff001feecd = t387;
    *(uint8_t*)0x7fff001feecc = t388;
    *(uint8_t*)0x7fff001feecb = t389;
    *(uint8_t*)0x7fff001feeca = t390;
    *(uint8_t*)0x7fff001feec9 = t391;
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
    *(uint8_t*)0x7fff001fee27 = t392;
    *(uint8_t*)0x7fff001fee26 = t393;
    *(uint8_t*)0x7fff001fee25 = t394;
    *(uint8_t*)0x7fff001fee24 = t395;
    *(uint8_t*)0x7fff001fee23 = t396;
    *(uint8_t*)0x7fff001fee22 = t397;
    *(uint8_t*)0x7fff001fee21 = t398;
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
    *(uint8_t*)0x7fff001fef2f = t399;
    *(uint8_t*)0x7fff001fef2e = t400;
    *(uint8_t*)0x7fff001fef2d = t401;
    *(uint8_t*)0x7fff001fef2c = t402;
    *(uint8_t*)0x7fff001fef2b = t403;
    *(uint8_t*)0x7fff001fef2a = t404;
    *(uint8_t*)0x7fff001fef29 = t405;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t406;
    *(uint8_t*)0x7fff001fef3e = t407;
    *(uint8_t*)0x7fff001fef3d = t408;
    *(uint8_t*)0x7fff001fef3c = t409;
    *(uint8_t*)0x7fff001fef3b = t410;
    *(uint8_t*)0x7fff001fef3a = t411;
    *(uint8_t*)0x7fff001fef39 = t412;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t413;
    *(uint8_t*)0x7fff001fef46 = t414;
    *(uint8_t*)0x7fff001fef45 = t415;
    *(uint8_t*)0x7fff001fef44 = t416;
    *(uint8_t*)0x7fff001fef43 = t417;
    *(uint8_t*)0x7fff001fef42 = t418;
    *(uint8_t*)0x7fff001fef41 = t419;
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
    *(uint8_t*)0x7fff001fef67 = t420;
    *(uint8_t*)0x7fff001fef66 = t421;
    *(uint8_t*)0x7fff001fef65 = t422;
    *(uint8_t*)0x7fff001fef64 = t423;
    *(uint8_t*)0x7fff001fef63 = t424;
    *(uint8_t*)0x7fff001fef62 = t425;
    *(uint8_t*)0x7fff001fef61 = t426;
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
    *(uint8_t*)0x7fff001fef97 = t427;
    *(uint8_t*)0x7fff001fef96 = t428;
    *(uint8_t*)0x7fff001fef95 = t429;
    *(uint8_t*)0x7fff001fef94 = t430;
    *(uint8_t*)0x7fff001fef93 = t431;
    *(uint8_t*)0x7fff001fef92 = t432;
    *(uint8_t*)0x7fff001fef91 = t433;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t434;
    *(uint8_t*)0x7fff001fef9e = t435;
    *(uint8_t*)0x7fff001fef9d = t436;
    *(uint8_t*)0x7fff001fef9c = t437;
    *(uint8_t*)0x7fff001fef9b = t438;
    *(uint8_t*)0x7fff001fef9a = t439;
    *(uint8_t*)0x7fff001fef99 = t440;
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
    *(uint8_t*)0x7fff001fefb7 = t441;
    *(uint8_t*)0x7fff001fefb6 = t442;
    *(uint8_t*)0x7fff001fefb5 = t443;
    *(uint8_t*)0x7fff001fefb4 = t444;
    *(uint8_t*)0x7fff001fefb3 = t445;
    *(uint8_t*)0x7fff001fefb2 = t446;
    *(uint8_t*)0x7fff001fefb1 = t447;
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

    // 0x14041d64b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14242ca2a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14242ca3b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141efd70b: push rbp
    *(uint8_t*)0x7fff001fee37 = t420;
    *(uint8_t*)0x7fff001fee36 = t421;
    *(uint8_t*)0x7fff001fee35 = t422;
    *(uint8_t*)0x7fff001fee34 = t423;
    *(uint8_t*)0x7fff001fee33 = t424;
    *(uint8_t*)0x7fff001fee32 = t425;
    *(uint8_t*)0x7fff001fee31 = t426;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141efd71e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v2792;

    // 0x141efd75f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x215409000;

    // 0x141efd785: cmp r11, rax
    *(bytes<0>*)<sym> = 0x7014469a0075c478;

    // 0x141efd7a2: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = 0xc6;
    *(uint8_t*)0x7fff001fedbe = 0x6b;
    *(uint8_t*)0x7fff001fedbd = 0x27;
    *(uint8_t*)0x7fff001fedbc = 0xc0;
    *(uint8_t*)0x7fff001fedbb = 0xc1;
    *(uint8_t*)0x7fff001fedba = 0xc;
    *(uint8_t*)0x7fff001fedb9 = 0x7b;
    *(uint64_t*)0x7fff001fedb8 = v2873;

    // 0x141efd7c1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x25;
    *(uint8_t*)0x7fff001fed6e = 0x37;
    *(uint8_t*)0x7fff001fed6d = 0x8d;
    *(uint8_t*)0x7fff001fed6c = 0x95;
    *(uint8_t*)0x7fff001fed6b = 0x59;
    *(uint8_t*)0x7fff001fed6a = 0x6e;
    *(uint8_t*)0x7fff001fed69 = 0x34;
    *(uint64_t*)0x7fff001fed68 = v2956;

    // 0x141efd7cd: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t448;
    *(uint8_t*)0x7fff001fedc6 = t449;
    *(uint8_t*)0x7fff001fedc5 = t450;
    *(uint8_t*)0x7fff001fedc4 = t451;
    *(uint8_t*)0x7fff001fedc3 = t452;
    *(uint8_t*)0x7fff001fedc2 = t453;
    *(uint8_t*)0x7fff001fedc1 = t454;
    *(uint64_t*)0x7fff001fedc0 = v2969;

    // 0x141efd7d6: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t455;
    *(uint8_t*)0x7fff001fed0e = t456;
    *(uint8_t*)0x7fff001fed0d = t457;
    *(uint8_t*)0x7fff001fed0c = t458;
    *(uint8_t*)0x7fff001fed0b = t459;
    *(uint8_t*)0x7fff001fed0a = t460;
    *(uint8_t*)0x7fff001fed09 = t461;
    *(uint64_t*)0x7fff001fed08 = v2982;

    // 0x141efd7e2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2995;

    // 0x141efd7eb: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t462;
    *(uint8_t*)0x7fff001fedf6 = t463;
    *(uint8_t*)0x7fff001fedf5 = t464;
    *(uint8_t*)0x7fff001fedf4 = t465;
    *(uint8_t*)0x7fff001fedf3 = t466;
    *(uint8_t*)0x7fff001fedf2 = t467;
    *(uint8_t*)0x7fff001fedf1 = t468;
    *(uint64_t*)0x7fff001fedf0 = v3008;

    // 0x141efd7f7: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t469;
    *(uint8_t*)0x7fff001fed66 = t470;
    *(uint8_t*)0x7fff001fed65 = t471;
    *(uint8_t*)0x7fff001fed64 = t472;
    *(uint8_t*)0x7fff001fed63 = t473;
    *(uint8_t*)0x7fff001fed62 = t474;
    *(uint8_t*)0x7fff001fed61 = t475;
    *(uint64_t*)0x7fff001fed60 = v3021;

    // 0x141efd806: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3034;

    // 0x141efd815: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t476;
    *(uint8_t*)0x7fff001fecf6 = t477;
    *(uint8_t*)0x7fff001fecf5 = t478;
    *(uint8_t*)0x7fff001fecf4 = t479;
    *(uint8_t*)0x7fff001fecf3 = t480;
    *(uint8_t*)0x7fff001fecf2 = t481;
    *(uint8_t*)0x7fff001fecf1 = t482;
    *(uint64_t*)0x7fff001fecf0 = v3047;

    // 0x141efd824: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3060;

    // 0x141efd833: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t483;
    *(uint8_t*)0x7fff001fecd6 = t484;
    *(uint8_t*)0x7fff001fecd5 = t485;
    *(uint8_t*)0x7fff001fecd4 = t486;
    *(uint8_t*)0x7fff001fecd3 = t487;
    *(uint8_t*)0x7fff001fecd2 = t488;
    *(uint8_t*)0x7fff001fecd1 = t489;
    *(uint64_t*)0x7fff001fecd0 = v3073;

    // 0x141efd842: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t490;
    *(uint8_t*)0x7fff001fedee = t491;
    *(uint8_t*)0x7fff001feded = t492;
    *(uint8_t*)0x7fff001fedec = t493;
    *(uint8_t*)0x7fff001fedeb = t494;
    *(uint8_t*)0x7fff001fedea = t495;
    *(uint8_t*)0x7fff001fede9 = t496;
    *(uint64_t*)0x7fff001fede8 = v3086;

    // 0x141efd84e: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t497;
    *(uint8_t*)0x7fff001fecce = t498;
    *(uint8_t*)0x7fff001feccd = t499;
    *(uint8_t*)0x7fff001feccc = t500;
    *(uint8_t*)0x7fff001feccb = t501;
    *(uint8_t*)0x7fff001fecca = t502;
    *(uint8_t*)0x7fff001fecc9 = t503;
    *(uint64_t*)0x7fff001fecc8 = v3099;

    // 0x141efd85d: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t504;
    *(uint8_t*)0x7fff001fed7e = t505;
    *(uint8_t*)0x7fff001fed7d = t506;
    *(uint8_t*)0x7fff001fed7c = t507;
    *(uint8_t*)0x7fff001fed7b = t508;
    *(uint8_t*)0x7fff001fed7a = t509;
    *(uint8_t*)0x7fff001fed79 = t510;
    *(uint64_t*)0x7fff001fed78 = v3112;

    // 0x141efd86c: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t511;
    *(uint8_t*)0x7fff001fecc6 = t512;
    *(uint8_t*)0x7fff001fecc5 = t513;
    *(uint8_t*)0x7fff001fecc4 = t514;
    *(uint8_t*)0x7fff001fecc3 = t515;
    *(uint8_t*)0x7fff001fecc2 = t516;
    *(uint8_t*)0x7fff001fecc1 = t517;
    *(uint64_t*)0x7fff001fecc0 = v3125;

    // 0x141efd87b: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = t518;
    *(uint8_t*)0x7fff001fecb6 = t519;
    *(uint8_t*)0x7fff001fecb5 = t520;
    *(uint8_t*)0x7fff001fecb4 = t521;
    *(uint8_t*)0x7fff001fecb3 = t522;
    *(uint8_t*)0x7fff001fecb2 = t523;
    *(uint8_t*)0x7fff001fecb1 = t524;
    *(uint64_t*)0x7fff001fecb0 = v3138;

    // 0x141efd882: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fed4f = 0xdb;
    *(uint8_t*)0x7fff001fed4e = 0xd4;
    *(uint8_t*)0x7fff001fed4d = 0xc9;
    *(uint8_t*)0x7fff001fed4c = 0x37;
    *(uint8_t*)0x7fff001fed4b = 0x51;
    *(uint8_t*)0x7fff001fed4a = 0xc2;
    *(uint8_t*)0x7fff001fed49 = 0x52;
    *(uint64_t*)0x7fff001fed48 = v2934;

    // 0x141efd890: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xd8;

    // 0x141efd8ad: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = 0xdb;
    *(uint8_t*)0x7fff001fecbe = 0xd4;
    *(uint8_t*)0x7fff001fecbd = 0xc9;
    *(uint8_t*)0x7fff001fecbc = 0x37;
    *(uint8_t*)0x7fff001fecbb = 0x51;
    *(uint8_t*)0x7fff001fecba = 0xc2;
    *(uint8_t*)0x7fff001fecb9 = 0x52;
    *(uint64_t*)0x7fff001fecb8 = v3217;

    // 0x141efd8be: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xe0;

    // 0x141efd8c4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v2829;

    // 0x141efd8e9: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x76;
    *(uint8_t*)0x7fff001fed8e = 0xf6;
    *(uint8_t*)0x7fff001fed8d = 0x36;
    *(uint8_t*)0x7fff001fed8c = 0xe2;
    *(uint8_t*)0x7fff001fed8b = 0x15;
    *(uint8_t*)0x7fff001fed8a = 0x40;
    *(uint8_t*)0x7fff001fed89 = 0x90;
    *(uint64_t*)0x7fff001fed88 = v2837;

    // 0x141efd8f3: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x215409000;

    // 0x141efd8f8: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2863;

    // 0x141efd913: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v2908;

    // 0x141efd921: cmp r8, rsi
    *(bytes<0>*)<sym> = 0xf0;

    // 0x141efd947: cmp r11, r8
    *(bytes<0>*)<sym> = 0x47679074587334a;

    // 0x141efd95e: and r8d, ebx
    *(bytes<0>*)<sym> = t525;

    // 0x141efd96b: mov r11d, ebx
    *(bytes<0>*)<sym> = t526;

    // 0x141efd96e: and r11d, 7
    *(bytes<0>*)<sym> = t527;

    // 0x141efd972: lea r8d, [r11 + r8*8]
    *(bytes<0>*)<sym> = t528;

    // 0x141efd976: and ebx, 0x1fc00000
    *(bytes<0>*)<sym> = t529;

    // 0x141efd97c: or ebx, r8d
    *(bytes<0>*)<sym> = t530;

    // 0x141efd993: mov r14d, r15d
    *(bytes<0>*)<sym> = t531;

    // 0x141efd99c: and r14d, r11d
    *(bytes<0>*)<sym> = t532;

    // 0x141efd99f: shl r14d, 3
    *(bytes<0>*)<sym> = t533;

    // 0x141efd9b7: cmp r14, r15
    *(bytes<0>*)<sym> = t534;

    // 0x141efd9c2: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001fecdf = 0xdb;
    *(uint8_t*)0x7fff001fecde = 0xd4;
    *(uint8_t*)0x7fff001fecdd = 0xc9;
    *(uint8_t*)0x7fff001fecdc = 0x37;
    *(uint8_t*)0x7fff001fecdb = 0x51;
    *(uint8_t*)0x7fff001fecda = 0xc2;
    *(uint8_t*)0x7fff001fecd9 = 0x52;
    *(uint64_t*)0x7fff001fecd8 = v3594;

    // 0x141efd9c9: add r11d, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x141efd9e5: shr r11d, 1
    *(bytes<0>*)<sym> = t536;

    // 0x141efd9e8: add r11d, eax
    *(bytes<0>*)<sym> = t537;

    // 0x141efd9fd: cmp r8, r10
    *(bytes<0>*)<sym> = t538;

    // 0x141efda07: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xdb;
    *(uint8_t*)0x7fff001fece6 = 0xd4;
    *(uint8_t*)0x7fff001fece5 = 0xc9;
    *(uint8_t*)0x7fff001fece4 = 0x37;
    *(uint8_t*)0x7fff001fece3 = 0x51;
    *(uint8_t*)0x7fff001fece2 = 0xc2;
    *(uint8_t*)0x7fff001fece1 = 0x52;
    *(uint64_t*)0x7fff001fece0 = v3708;

    // 0x141efda0e: cmp rdi, r10
    *(bytes<0>*)<sym> = t539;

    // 0x141efda11: adc eax, r11d
    *(bytes<0>*)<sym> = t540;

    // 0x141efda7e: cmp rdx, r9
    *(bytes<0>*)<sym> = 0xf8;

    // 0x141efda8f: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3855;

    // 0x141efdac9: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x141efdade: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3810;

    // 0x141efdaf4: cmp rax, r9
    *(bytes<0>*)<sym> = 0x100;

    // 0x141efdb14: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3967;

    // 0x141efdb2a: cmp rcx, rsi
    *(bytes<0>*)<sym> = v4066;

    // 0x141efdb42: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = v1039;
    *(uint8_t*)0x7fff001fedee = v1037;
    *(uint8_t*)0x7fff001feded = v1035;
    *(uint8_t*)0x7fff001fedec = v1033;
    *(uint8_t*)0x7fff001fedeb = v1031;
    *(uint8_t*)0x7fff001fedea = v1029;
    *(uint8_t*)0x7fff001fede9 = v1027;
    *(uint64_t*)0x7fff001fede8 = v4123;

    // 0x141efdb6a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4146;

    // 0x141efdb8c: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t541;
    *(uint8_t*)0x7fff001fed96 = t542;
    *(uint8_t*)0x7fff001fed95 = t543;
    *(uint8_t*)0x7fff001fed94 = t544;
    *(uint8_t*)0x7fff001fed93 = t545;
    *(uint8_t*)0x7fff001fed92 = t546;
    *(uint8_t*)0x7fff001fed91 = t547;
    *(uint64_t*)0x7fff001fed90 = v4203;

    // 0x141efdbb4: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t548;
    *(uint8_t*)0x7fff001fee0e = t549;
    *(uint8_t*)0x7fff001fee0d = t550;
    *(uint8_t*)0x7fff001fee0c = t551;
    *(uint8_t*)0x7fff001fee0b = t552;
    *(uint8_t*)0x7fff001fee0a = t553;
    *(uint8_t*)0x7fff001fee09 = t554;
    *(uint64_t*)0x7fff001fee08 = v4241;

    // 0x141efdbc0: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3984;

    // 0x141efdbf4: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4324;

    // 0x141efdc3e: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x20;
    *(uint8_t*)0x7fff001fed06 = 0xba;
    *(uint8_t*)0x7fff001fed05 = 0x25;
    *(uint8_t*)0x7fff001fed04 = 0x90;
    *(uint8_t*)0x7fff001fed03 = 0x9e;
    *(uint8_t*)0x7fff001fed02 = 0xd0;
    *(uint8_t*)0x7fff001fed01 = 0x51;
    *(uint64_t*)0x7fff001fed00 = v4406;

    // 0x141efdc5d: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4444;

    // 0x141efdc65: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v4459;

    // 0x141efdc7a: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t555;
    *(uint8_t*)0x7fff001feda6 = t556;
    *(uint8_t*)0x7fff001feda5 = t557;
    *(uint8_t*)0x7fff001feda4 = t558;
    *(uint8_t*)0x7fff001feda3 = t559;
    *(uint8_t*)0x7fff001feda2 = t560;
    *(uint8_t*)0x7fff001feda1 = t561;
    *(uint64_t*)0x7fff001feda0 = v4478;

    // 0x141efdc88: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t562;
    *(uint8_t*)0x7fff001fed9e = t563;
    *(uint8_t*)0x7fff001fed9d = t564;
    *(uint8_t*)0x7fff001fed9c = t565;
    *(uint8_t*)0x7fff001fed9b = t566;
    *(uint8_t*)0x7fff001fed9a = t567;
    *(uint8_t*)0x7fff001fed99 = t568;
    *(uint64_t*)0x7fff001fed98 = v4498;

    // 0x141efdc9c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4518;

    // 0x141efdcac: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4557;

    // 0x141efdcc5: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x141efdcf0: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x79;
    *(uint8_t*)0x7fff001fed5b = 0x82;
    *(uint8_t*)0x7fff001fed5a = 0xb6;
    *(uint8_t*)0x7fff001fed59 = 0x41;
    *(uint64_t*)0x7fff001fed58 = v4647;

    // 0x141efdcfe: cmp rsi, r11
    *(bytes<0>*)<sym> = 0xffffff962f87bd41;

    // 0x141efdd40: cmp qword ptr [rbp - 0x20], r10
    *(bytes<0>*)<sym> = v4324;

    // 0x141efdd47: cmp rcx, r10
    *(bytes<0>*)<sym> = v4536;

    // 0x141efdd5a: cmp qword ptr [rbp - 0xd8], rdx
    *(bytes<0>*)<sym> = 0xffffffff5f6ffaae;

    // 0x141efdd77: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x1052ce03a9;

    // 0x141efdd97: cmp r12, rdi
    *(bytes<0>*)<sym> = 0x2b00000000;

    // 0x141efddfa: mov r9d, edi
    *(bytes<0>*)<sym> = t569;

    // 0x141efddfd: or r9d, ebx
    *(bytes<0>*)<sym> = t570;

    // 0x141efde00: sub edi, r9d
    *(bytes<0>*)<sym> = t571;

    // 0x141efde0a: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0xc0;
    *(uint8_t*)0x7fff001fed91 = 0x70;
    *(uint64_t*)0x7fff001fed90 = v5048;

    // 0x141efde37: cmp r12, qword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t572;

    // 0x141efde3e: adc edi, 0
    *(bytes<0>*)<sym> = t573;

    // 0x141efde4e: or r9d, r15d
    *(bytes<0>*)<sym> = t574;

    // 0x141efde54: cmp qword ptr [rbp - 0x98], r8
    *(bytes<0>*)<sym> = t575;

    // 0x141efde62: cmp r14, r8
    *(bytes<0>*)<sym> = t576;

    // 0x141efde69: cmp r12, rdx
    *(bytes<0>*)<sym> = t577;

    // 0x141efde6c: sbb edi, 0
    *(bytes<0>*)<sym> = t578;

    // 0x141efde6f: add ebx, edi
    *(bytes<0>*)<sym> = t579;

    // 0x141efde71: lea r8d, [rcx + r15]
    *(bytes<0>*)<sym> = t580;

    // 0x141efde75: sub r8d, r9d
    *(bytes<0>*)<sym> = t581;

    // 0x141efde78: add r8d, r10d
    *(bytes<0>*)<sym> = t582;

    // 0x141efde7b: sub r8d, r11d
    *(bytes<0>*)<sym> = t583;

    // 0x141efde7e: and r8d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x141efde81: add edi, r15d
    *(bytes<0>*)<sym> = t585;

    // 0x141efde84: add edi, 0x17ffe00
    *(bytes<0>*)<sym> = t586;

    // 0x141efde8a: add edi, ecx
    *(bytes<0>*)<sym> = t587;

    // 0x141efde8c: sub edi, r9d
    *(bytes<0>*)<sym> = t588;

    // 0x141efde8f: add edi, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x141efde92: sub edi, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x141efde95: cmp rsi, r14
    *(bytes<0>*)<sym> = t591;

    // 0x141efde98: adc edi, 0
    *(bytes<0>*)<sym> = t592;

    // 0x141efdea8: cmp rsi, rax
    *(bytes<0>*)<sym> = t593;

    // 0x141efdeab: sbb edi, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x141efdebd: mov qword ptr [rdx + r8], rcx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x60;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x4;
    *(uint64_t*)0x7fff001ff070 = v5370;

    // 0x141efdecc: mov qword ptr [rax + r8], rdi
    *(uint8_t*)0x7fff001ff07f = t595;
    *(uint8_t*)0x7fff001ff07e = t596;
    *(uint8_t*)0x7fff001ff07d = t597;
    *(uint8_t*)0x7fff001ff07c = t598;
    *(uint8_t*)0x7fff001ff07b = t599;
    *(uint8_t*)0x7fff001ff07a = t600;
    *(uint8_t*)0x7fff001ff079 = t601;
    *(uint64_t*)0x7fff001ff078 = v5394;

    // 0x141efdeed: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x215409000;

    // 0x141efdf4f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5542;

    // 0x141efdf60: cmp rax, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = 0x110;

    // 0x141efdfaf: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5669;

    // 0x141efdff2: mov qword ptr [rcx + r8], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5728;

    // 0x141efe0c0: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t602;
    *(uint8_t*)0x7fff001fee16 = t603;
    *(uint8_t*)0x7fff001fee15 = t604;
    *(uint8_t*)0x7fff001fee14 = t605;
    *(uint8_t*)0x7fff001fee13 = t606;
    *(uint8_t*)0x7fff001fee12 = t607;
    *(uint8_t*)0x7fff001fee11 = t608;
    *(uint64_t*)0x7fff001fee10 = v5874;

    // 0x141efe137: cmp r9, rax
    *(bytes<0>*)<sym> = t609;

    // 0x141efe13d: and edx, edi
    *(bytes<0>*)<sym> = t610;

    // 0x141efe233: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6395;

    // 0x141efe24f: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t611;
    *(uint8_t*)0x7fff001fee26 = t612;
    *(uint8_t*)0x7fff001fee25 = t613;
    *(uint8_t*)0x7fff001fee24 = t614;
    *(uint8_t*)0x7fff001fee23 = t615;
    *(uint8_t*)0x7fff001fee22 = t616;
    *(uint8_t*)0x7fff001fee21 = t617;
    *(uint64_t*)0x7fff001fee20 = v6431;

    // 0x141efe284: and r9d, r14d
    *(bytes<0>*)<sym> = t618;

    // 0x141efe287: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t619;
    *(uint8_t*)0x7fff001fede6 = t620;
    *(uint8_t*)0x7fff001fede5 = t621;
    *(uint8_t*)0x7fff001fede4 = t622;
    *(uint8_t*)0x7fff001fede3 = t623;
    *(uint8_t*)0x7fff001fede2 = t624;
    *(uint8_t*)0x7fff001fede1 = t625;
    *(uint64_t*)0x7fff001fede0 = v6505;

    // 0x141efe29f: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t626;
    *(uint8_t*)0x7fff001fee06 = t627;
    *(uint8_t*)0x7fff001fee05 = t628;
    *(uint8_t*)0x7fff001fee04 = t629;
    *(uint8_t*)0x7fff001fee03 = t630;
    *(uint8_t*)0x7fff001fee02 = t631;
    *(uint8_t*)0x7fff001fee01 = t632;
    *(uint64_t*)0x7fff001fee00 = v6543;

    // 0x141efe2bd: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t633;
    *(uint8_t*)0x7fff001fed1e = t634;
    *(uint8_t*)0x7fff001fed1d = t635;
    *(uint8_t*)0x7fff001fed1c = t636;
    *(uint8_t*)0x7fff001fed1b = t637;
    *(uint8_t*)0x7fff001fed1a = t638;
    *(uint8_t*)0x7fff001fed19 = t639;
    *(uint64_t*)0x7fff001fed18 = v6588;

    // 0x141efe2d0: cmp r11, rax
    *(bytes<0>*)<sym> = 0x257ee7b1284acade;

    // 0x141efe417: and r11d, edi
    *(bytes<0>*)<sym> = t640;

    // 0x141efe41a: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = t641;
    *(uint8_t*)0x7fff001fedde = t642;
    *(uint8_t*)0x7fff001feddd = t643;
    *(uint8_t*)0x7fff001feddc = t644;
    *(uint8_t*)0x7fff001feddb = t645;
    *(uint8_t*)0x7fff001fedda = t646;
    *(uint8_t*)0x7fff001fedd9 = t647;
    *(uint64_t*)0x7fff001fedd8 = v6991;

    // 0x141efe428: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = t648;
    *(uint8_t*)0x7fff001feda6 = t649;
    *(uint8_t*)0x7fff001feda5 = t650;
    *(uint8_t*)0x7fff001feda4 = t651;
    *(uint8_t*)0x7fff001feda3 = t652;
    *(uint8_t*)0x7fff001feda2 = t653;
    *(uint8_t*)0x7fff001feda1 = t654;
    *(uint64_t*)0x7fff001feda0 = v7020;

    // 0x141efe435: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t655;
    *(uint8_t*)0x7fff001fed26 = t656;
    *(uint8_t*)0x7fff001fed25 = t657;
    *(uint8_t*)0x7fff001fed24 = t658;
    *(uint8_t*)0x7fff001fed23 = t659;
    *(uint8_t*)0x7fff001fed22 = t660;
    *(uint8_t*)0x7fff001fed21 = t661;
    *(uint64_t*)0x7fff001fed20 = v7040;

    // 0x141efe450: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t662;
    *(uint8_t*)0x7fff001fed36 = t663;
    *(uint8_t*)0x7fff001fed35 = t664;
    *(uint8_t*)0x7fff001fed34 = t665;
    *(uint8_t*)0x7fff001fed33 = t666;
    *(uint8_t*)0x7fff001fed32 = t667;
    *(uint8_t*)0x7fff001fed31 = t668;
    *(uint64_t*)0x7fff001fed30 = v7077;

    // 0x141efe45a: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t669;
    *(uint8_t*)0x7fff001fed2e = t670;
    *(uint8_t*)0x7fff001fed2d = t671;
    *(uint8_t*)0x7fff001fed2c = t672;
    *(uint8_t*)0x7fff001fed2b = t673;
    *(uint8_t*)0x7fff001fed2a = t674;
    *(uint8_t*)0x7fff001fed29 = t675;
    *(uint64_t*)0x7fff001fed28 = v7092;

    // 0x141efe52a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7329;

    // 0x141efe532: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = t676;
    *(uint8_t*)0x7fff001fed3e = t677;
    *(uint8_t*)0x7fff001fed3d = t678;
    *(uint8_t*)0x7fff001fed3c = t679;
    *(uint8_t*)0x7fff001fed3b = t680;
    *(uint8_t*)0x7fff001fed3a = t681;
    *(uint8_t*)0x7fff001fed39 = t682;
    *(uint64_t*)0x7fff001fed38 = v7342;

    // 0x141efe57b: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb108e083dd0bdcd3;

    // 0x141efe58b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7447;

    // 0x141efe5be: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6928;

    // 0x141efe5da: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t683;
    *(uint8_t*)0x7fff001fee2e = t684;
    *(uint8_t*)0x7fff001fee2d = t685;
    *(uint8_t*)0x7fff001fee2c = t686;
    *(uint8_t*)0x7fff001fee2b = t687;
    *(uint8_t*)0x7fff001fee2a = t688;
    *(uint8_t*)0x7fff001fee29 = t689;
    *(uint64_t*)0x7fff001fee28 = v7545;

    // 0x141efe5e5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t690;
    *(uint8_t*)0x7fff001fedae = t691;
    *(uint8_t*)0x7fff001fedad = t692;
    *(uint8_t*)0x7fff001fedac = t693;
    *(uint8_t*)0x7fff001fedab = t694;
    *(uint8_t*)0x7fff001fedaa = t695;
    *(uint8_t*)0x7fff001feda9 = t696;
    *(uint64_t*)0x7fff001feda8 = v7565;

    // 0x141efe5f6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t697;
    *(uint8_t*)0x7fff001fed46 = t698;
    *(uint8_t*)0x7fff001fed45 = t699;
    *(uint8_t*)0x7fff001fed44 = t700;
    *(uint8_t*)0x7fff001fed43 = t701;
    *(uint8_t*)0x7fff001fed42 = t702;
    *(uint8_t*)0x7fff001fed41 = t703;
    *(uint64_t*)0x7fff001fed40 = v7592;

    // 0x141efe611: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x43;
    *(uint8_t*)0x7fff001fedce = 0x96;
    *(uint8_t*)0x7fff001fedcd = 0x85;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x37;
    *(uint8_t*)0x7fff001fedca = 0x8f;
    *(uint8_t*)0x7fff001fedc9 = 0xcf;
    *(uint64_t*)0x7fff001fedc8 = v7635;

    // 0x141efe66d: mov qword ptr [rbp - 0x10], r9
    *(uint8_t*)0x7fff001fee27 = t704;
    *(uint8_t*)0x7fff001fee26 = t705;
    *(uint8_t*)0x7fff001fee25 = t706;
    *(uint8_t*)0x7fff001fee24 = t707;
    *(uint8_t*)0x7fff001fee23 = t708;
    *(uint8_t*)0x7fff001fee22 = t709;
    *(uint8_t*)0x7fff001fee21 = t710;
    *(uint64_t*)0x7fff001fee20 = v7741;

    // 0x141efe6fc: mov qword ptr [r11], r9
    *(uint8_t*)0x7fff001fee47 = t704;
    *(uint8_t*)0x7fff001fee46 = t705;
    *(uint8_t*)0x7fff001fee45 = t706;
    *(uint8_t*)0x7fff001fee44 = t707;
    *(uint8_t*)0x7fff001fee43 = t708;
    *(uint8_t*)0x7fff001fee42 = t709;
    *(uint8_t*)0x7fff001fee41 = t710;
    *(uint64_t*)0x7fff001fee40 = v7741;

    // 0x141efe6ff: mov qword ptr [r11 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t711;
    *(uint8_t*)0x7fff001fee4e = t712;
    *(uint8_t*)0x7fff001fee4d = t713;
    *(uint8_t*)0x7fff001fee4c = t714;
    *(uint8_t*)0x7fff001fee4b = t715;
    *(uint8_t*)0x7fff001fee4a = t716;
    *(uint8_t*)0x7fff001fee49 = t717;
    *(uint64_t*)0x7fff001fee48 = v7903;

    // 0x141efe721: mov qword ptr [r11 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t718;
    *(uint8_t*)0x7fff001fee76 = t719;
    *(uint8_t*)0x7fff001fee75 = t720;
    *(uint8_t*)0x7fff001fee74 = t721;
    *(uint8_t*)0x7fff001fee73 = t722;
    *(uint8_t*)0x7fff001fee72 = t723;
    *(uint8_t*)0x7fff001fee71 = t724;
    *(uint64_t*)0x7fff001fee70 = v7955;

    // 0x141efe725: mov qword ptr [r11 + 0x48], r15
    *(uint8_t*)0x7fff001fee8f = t725;
    *(uint8_t*)0x7fff001fee8e = t726;
    *(uint8_t*)0x7fff001fee8d = t727;
    *(uint8_t*)0x7fff001fee8c = t728;
    *(uint8_t*)0x7fff001fee8b = t729;
    *(uint8_t*)0x7fff001fee8a = t730;
    *(uint8_t*)0x7fff001fee89 = t731;
    *(uint64_t*)0x7fff001fee88 = v7622;

    // 0x141efe733: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t732;
    *(uint8_t*)0x7fff001fee2e = t733;
    *(uint8_t*)0x7fff001fee2d = t734;
    *(uint8_t*)0x7fff001fee2c = t735;
    *(uint8_t*)0x7fff001fee2b = t736;
    *(uint8_t*)0x7fff001fee2a = t737;
    *(uint8_t*)0x7fff001fee29 = t738;
    *(uint64_t*)0x7fff001fee28 = v7989;

    // 0x141efe767: mov qword ptr [r15 + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t739;
    *(uint8_t*)0x7fff001fee96 = t740;
    *(uint8_t*)0x7fff001fee95 = t741;
    *(uint8_t*)0x7fff001fee94 = t742;
    *(uint8_t*)0x7fff001fee93 = t743;
    *(uint8_t*)0x7fff001fee92 = t744;
    *(uint8_t*)0x7fff001fee91 = t745;
    *(uint64_t*)0x7fff001fee90 = v8062;

    // 0x141efe786: mov qword ptr [r15 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t746;
    *(uint8_t*)0x7fff001feece = t747;
    *(uint8_t*)0x7fff001feecd = t748;
    *(uint8_t*)0x7fff001feecc = t749;
    *(uint8_t*)0x7fff001feecb = t750;
    *(uint8_t*)0x7fff001feeca = t751;
    *(uint8_t*)0x7fff001feec9 = t752;
    *(uint64_t*)0x7fff001feec8 = v8099;

    // 0x141efe7e0: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t753;
    *(uint8_t*)0x7fff001fee16 = t754;
    *(uint8_t*)0x7fff001fee15 = t755;
    *(uint8_t*)0x7fff001fee14 = t756;
    *(uint8_t*)0x7fff001fee13 = t757;
    *(uint8_t*)0x7fff001fee12 = t758;
    *(uint8_t*)0x7fff001fee11 = t759;
    *(uint64_t*)0x7fff001fee10 = v7836;

    // 0x141efe7f4: mov qword ptr [r15 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t760;
    *(uint8_t*)0x7fff001feeee = t761;
    *(uint8_t*)0x7fff001feeed = t762;
    *(uint8_t*)0x7fff001feeec = t763;
    *(uint8_t*)0x7fff001feeeb = t764;
    *(uint8_t*)0x7fff001feeea = t765;
    *(uint8_t*)0x7fff001feee9 = t766;
    *(uint64_t*)0x7fff001feee8 = v8213;

    // 0x141efe836: or r10d, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x141efe839: cmp rdi, rsi
    *(bytes<0>*)<sym> = t768;

    // 0x141efe83c: adc r9d, r8d
    *(bytes<0>*)<sym> = t769;

    // 0x141efe842: cmp rdi, rcx
    *(bytes<0>*)<sym> = v8268;

    // 0x141efe845: sbb r9d, r10d
    *(bytes<0>*)<sym> = t770;

    // 0x141efe85d: mov qword ptr [rbp - 0x70], rbx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8211;

    // 0x141efe864: mov qword ptr [r15 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t771;
    *(uint8_t*)0x7fff001fef2e = t772;
    *(uint8_t*)0x7fff001fef2d = t773;
    *(uint8_t*)0x7fff001fef2c = t774;
    *(uint8_t*)0x7fff001fef2b = t775;
    *(uint8_t*)0x7fff001fef2a = t776;
    *(uint8_t*)0x7fff001fef29 = t777;
    *(uint64_t*)0x7fff001fef28 = v8382;

    // 0x141efe8ad: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0xdb;
    *(uint8_t*)0x7fff001fedf6 = 0xd;
    *(uint8_t*)0x7fff001fedf5 = 0xad;
    *(uint8_t*)0x7fff001fedf4 = 0x6b;
    *(uint8_t*)0x7fff001fedf3 = 0x50;
    *(uint8_t*)0x7fff001fedf2 = 0xf0;
    *(uint8_t*)0x7fff001fedf1 = 0xb;
    *(uint64_t*)0x7fff001fedf0 = v8435;

    // 0x141efe8f8: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t778;
    *(uint8_t*)0x7fff001fef36 = t779;
    *(uint8_t*)0x7fff001fef35 = t780;
    *(uint8_t*)0x7fff001fef34 = t781;
    *(uint8_t*)0x7fff001fef33 = t782;
    *(uint8_t*)0x7fff001fef32 = t783;
    *(uint8_t*)0x7fff001fef31 = t784;
    *(uint64_t*)0x7fff001fef30 = v8546;

    // 0x141efe914: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t785;
    *(uint8_t*)0x7fff001fef3e = t786;
    *(uint8_t*)0x7fff001fef3d = t787;
    *(uint8_t*)0x7fff001fef3c = t788;
    *(uint8_t*)0x7fff001fef3b = t789;
    *(uint8_t*)0x7fff001fef3a = t790;
    *(uint8_t*)0x7fff001fef39 = t791;
    *(uint64_t*)0x7fff001fef38 = v8581;

    // 0x141efe9fa: mov qword ptr [r15 + 0x120], r13
    *(uint8_t*)0x7fff001fef67 = t792;
    *(uint8_t*)0x7fff001fef66 = t793;
    *(uint8_t*)0x7fff001fef65 = t794;
    *(uint8_t*)0x7fff001fef64 = t795;
    *(uint8_t*)0x7fff001fef63 = t796;
    *(uint8_t*)0x7fff001fef62 = t797;
    *(uint8_t*)0x7fff001fef61 = t798;
    *(uint64_t*)0x7fff001fef60 = v8783;

    // 0x141efea42: mov qword ptr [r15 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t799;
    *(uint8_t*)0x7fff001fef96 = t800;
    *(uint8_t*)0x7fff001fef95 = t801;
    *(uint8_t*)0x7fff001fef94 = t802;
    *(uint8_t*)0x7fff001fef93 = t803;
    *(uint8_t*)0x7fff001fef92 = t804;
    *(uint8_t*)0x7fff001fef91 = t805;
    *(uint64_t*)0x7fff001fef90 = v8866;

    // 0x141efea72: mov qword ptr [r15 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t806;
    *(uint8_t*)0x7fff001fef9e = t807;
    *(uint8_t*)0x7fff001fef9d = t808;
    *(uint8_t*)0x7fff001fef9c = t809;
    *(uint8_t*)0x7fff001fef9b = t810;
    *(uint8_t*)0x7fff001fef9a = t811;
    *(uint8_t*)0x7fff001fef99 = t812;
    *(uint64_t*)0x7fff001fef98 = v8929;

    // 0x141efea91: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t813;
    *(uint8_t*)0x7fff001fefb6 = t814;
    *(uint8_t*)0x7fff001fefb5 = t815;
    *(uint8_t*)0x7fff001fefb4 = t816;
    *(uint8_t*)0x7fff001fefb3 = t817;
    *(uint8_t*)0x7fff001fefb2 = t818;
    *(uint8_t*)0x7fff001fefb1 = t819;
    *(uint64_t*)0x7fff001fefb0 = v8966;

    // 0x141efeae5: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t820;
    *(uint8_t*)0x7fff001fefde = t821;
    *(uint8_t*)0x7fff001fefdd = t822;
    *(uint8_t*)0x7fff001fefdc = t823;
    *(uint8_t*)0x7fff001fefdb = t824;
    *(uint8_t*)0x7fff001fefda = t825;
    *(uint8_t*)0x7fff001fefd9 = t826;
    *(uint64_t*)0x7fff001fefd8 = v9075;

    // 0x141efeb1f: mov qword ptr [r15 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9138;

    // 0x141efeb3e: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t827;
    *(uint8_t*)0x7fff001fefee = t828;
    *(uint8_t*)0x7fff001fefed = t829;
    *(uint8_t*)0x7fff001fefec = t830;
    *(uint8_t*)0x7fff001fefeb = t831;
    *(uint8_t*)0x7fff001fefea = t832;
    *(uint8_t*)0x7fff001fefe9 = t833;
    *(uint64_t*)0x7fff001fefe8 = v9169;

    // 0x1403df857: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xf8;
    *(uint64_t*)0x7fff001fee38 = 0x1403df85c;

    // 0x1403df864: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xf8;
    *(uint64_t*)0x7fff001feff8 = 0x1403df868;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t834;
    *(uint8_t*)0x7fff001feff6 = t835;
    *(uint8_t*)0x7fff001feff5 = t836;
    *(uint8_t*)0x7fff001feff4 = t837;
    *(uint8_t*)0x7fff001feff3 = t838;
    *(uint8_t*)0x7fff001feff2 = t839;
    *(uint8_t*)0x7fff001feff1 = t840;
    *(uint64_t*)0x7fff001feff0 = v9330;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t841;
    *(uint8_t*)0x7fff001fefee = t842;
    *(uint8_t*)0x7fff001fefed = t843;
    *(uint8_t*)0x7fff001fefec = t844;
    *(uint8_t*)0x7fff001fefeb = t845;
    *(uint8_t*)0x7fff001fefea = t846;
    *(uint8_t*)0x7fff001fefe9 = t847;
    *(uint64_t*)0x7fff001fefe8 = v9338;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t848;
    *(uint8_t*)0x7fff001fefe6 = t849;
    *(uint8_t*)0x7fff001fefe5 = t850;
    *(uint8_t*)0x7fff001fefe4 = t851;
    *(uint8_t*)0x7fff001fefe3 = t852;
    *(uint8_t*)0x7fff001fefe2 = t853;
    *(uint8_t*)0x7fff001fefe1 = t854;
    *(uint64_t*)0x7fff001fefe0 = v9370;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t855;
    *(uint8_t*)0x7fff001fefde = t856;
    *(uint8_t*)0x7fff001fefdd = t857;
    *(uint8_t*)0x7fff001fefdc = t858;
    *(uint8_t*)0x7fff001fefdb = t859;
    *(uint8_t*)0x7fff001fefda = t860;
    *(uint8_t*)0x7fff001fefd9 = t861;
    *(uint64_t*)0x7fff001fefd8 = v9368;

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
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t875;
    *(uint8_t*)0x0 = t875;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t876;
    *(uint8_t*)0x0 = t876;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t877;
    *(uint8_t*)0x0 = t877;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t878;
    *(uint8_t*)0x0 = t878;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t879;
    *(uint8_t*)0x0 = t879;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t880;
    *(uint8_t*)0x0 = t880;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t881;
    *(uint8_t*)0x0 = t881;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t882;
    *(uint8_t*)0x0 = t882;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t883;
    *(uint8_t*)0x0 = t883;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t884;
    *(uint8_t*)0x0 = t884;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t885;
    *(uint8_t*)0x0 = t885;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t886;
    *(uint8_t*)0x0 = t886;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t887;
    *(uint8_t*)0x0 = t887;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t888;
    *(uint8_t*)0x0 = t888;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t889;
    *(uint8_t*)0x0 = t889;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t890;
    *(uint8_t*)0x0 = t890;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t891;
    *(uint8_t*)0x0 = t891;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t892;
    *(uint8_t*)0x0 = t892;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t893;
    *(uint8_t*)0x0 = t893;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t894;
    *(uint8_t*)0x0 = t894;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t895;
    *(uint8_t*)0x0 = t895;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t896;
    *(uint8_t*)0x0 = t896;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t897;
    *(uint8_t*)0x0 = t897;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;
```
