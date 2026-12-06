# Devirtualized pseudocode — chain driver_14041950b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14041950b` |
| seed | `0x22f90441c0b9b575` |
| insns_emulated | `3857` |
| expected_insns | `1160` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048c4f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1140 |
| raw mem_writes | 6612 |
| stmts after lifting | 2678 |
| constant-only writes before fold | 1324 |
| constant-only writes after fold  | 1324 |
| byte-stores coalesced | 149 |
| stmts killed by DCE | 786 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.68 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048c51
```

## CSE common sub-expressions

```
    t1 = (v3886 - v3884)
    t2 = (v3888 - v3877)
    t3 = (v3904 + v3896)
    t4 = (v3937 + v3923)
    t5 = zext<?>(v5017)
    t6 = zext<?>(v5026)
    t7 = (v5342 * v5344)
    t8 = (v5352 ^ v5350)
    t9 = (v5356 * v5350)
   t10 = (v5367 >> 0x3c)
   t11 = (v5376 >> 0x20)
   t12 = (v5378 >> (zext<64>(extract<7:0>(v5369)) & 0x3f))
   t13 = (v5385 ^ v5363)
   t14 = (v5404 * v5350)
   t15 = (v5415 ^ v5417)
   t16 = (v5419 * v5417)
   t17 = (v5430 >> 0x3c)
   t18 = (v5439 >> 0x20)
   t19 = (v5441 >> (zext<64>(extract<7:0>(v5432)) & 0x3f))
   t20 = (v5448 ^ v5426)
   t21 = (v5455 * v5417)
   t22 = (v5462 ^ v5411)
   t23 = (v5473 ^ v5477)
   t24 = (v5479 * v5477)
   t25 = (v5490 >> 0x3c)
   t26 = (v5499 >> 0x20)
   t27 = (v5501 >> (zext<64>(extract<7:0>(v5492)) & 0x3f))
   t28 = (v5515 + v5466)
   t29 = (v5508 ^ v5486)
   t30 = (v5525 * v5477)
   t31 = (v5532 ^ v5411)
   t32 = (v5543 ^ v5556)
   t33 = (v5558 * v5556)
   t34 = (v5569 >> 0x3c)
   t35 = (v5578 >> 0x20)
   t36 = (v5580 >> (zext<64>(extract<7:0>(v5571)) & 0x3f))
   t37 = (v5594 ^ v5536)
   t38 = (v5587 ^ v5565)
   t39 = (v5603 * v5556)
   t40 = (v5610 ^ v5411)
   t41 = (v5621 ^ v5614)
   t42 = (v5623 | v5596)
   t43 = zext<?>(v5646)
   t44 = concat(0x0, ((v5642 == 1) ? 0x1 : 0x0))
   t45 = (v5651 ^ v5653)
   t46 = (v5655 * v5653)
   t47 = (v5666 >> 0x3c)
   t48 = (v5675 >> 0x20)
   t49 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t50 = (v5684 ^ v5662)
   t51 = (v5717 * v5653)
   t52 = (v5724 ^ v5411)
   t53 = concat(0x0, ((v5750 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v5754)
   t55 = (v5755 * v5517)
   t56 = (v5770 ^ v5766)
   t57 = (v5772 * v5766)
   t58 = (v5783 >> 0x3c)
   t59 = (v5792 >> 0x20)
   t60 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
   t61 = (v5801 ^ v5779)
   t62 = (v5817 ^ v5815)
   t63 = (v5819 * v5815)
   t64 = (v5830 >> 0x3c)
   t65 = (v5839 >> 0x20)
   t66 = (v5841 >> (zext<64>(extract<7:0>(v5832)) & 0x3f))
   t67 = (v5808 * v5766)
   t68 = (v5848 ^ v5826)
   t69 = (v5859 * v5815)
   t70 = (v5855 ^ v5866)
   t71 = (v5879 ^ v5877)
   t72 = (v5881 * v5877)
   t73 = (v5892 >> 0x3c)
   t74 = (v5901 >> 0x20)
   t75 = (v5903 >> (zext<64>(extract<7:0>(v5894)) & 0x3f))
   t76 = (v5917 ^ v5870)
   t77 = (v5910 ^ v5888)
   t78 = (v5926 * v5877)
   t79 = (v5933 ^ v5866)
   t80 = (v5944 ^ v5937)
   t81 = (v5946 | v5919)
   t82 = (v5962 ^ v5960)
   t83 = (v5966 * v5960)
   t84 = (v5977 >> 0x3c)
   t85 = (v5986 >> 0x20)
   t86 = (v5988 >> (zext<64>(extract<7:0>(v5979)) & 0x3f))
   t87 = (v5995 ^ v5973)
   t88 = (v6002 * v5960)
   t89 = (v6009 ^ v5866)
   t90 = (v6020 ^ v6013)
   t91 = (v6053 - v5762)
   t92 = (v6055 + 0x104aff)
   t93 = (v6022 | v5953)
   t94 = concat(0x0, ((v6080 == 1) ? 0x1 : 0x0))
   t95 = zext<?>(v6086)
   t96 = (v6109 ^ v6107)
   t97 = (v6111 * v6107)
   t98 = (v6122 >> 0x3c)
   t99 = (v6131 >> 0x20)
  t100 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
  t101 = (v6140 ^ v6118)
  t102 = (v6147 * v6107)
  t103 = (v6154 ^ v5866)
  t104 = (v6165 + v5762)
  t105 = (v5762 + v6071)
  t106 = (v6158 - v6186)
  t107 = (v6202 + v6194)
  t108 = (v6216 ^ v6212)
  t109 = (v6218 * v6212)
  t110 = (v6229 >> 0x3c)
  t111 = (v6238 >> 0x20)
  t112 = (v6240 >> (zext<64>(extract<7:0>(v6231)) & 0x3f))
  t113 = (v5344 ^ v6254)
  t114 = (v6256 * v6254)
  t115 = (v6267 >> 0x3c)
  t116 = (v6276 >> 0x20)
  t117 = (v6278 >> (zext<64>(extract<7:0>(v6269)) & 0x3f))
  t118 = (v6247 ^ v6225)
  t119 = (v6292 * v6212)
  t120 = (v6285 ^ v6263)
  t121 = (v6303 * v6254)
  t122 = (v6310 ^ v6299)
  t123 = (v6321 ^ v6314)
  t124 = (v6332 ^ v6330)
  t125 = (v6334 * v6330)
  t126 = (v6345 >> 0x3c)
  t127 = (v6354 >> 0x20)
  t128 = (v6356 >> (zext<64>(extract<7:0>(v6347)) & 0x3f))
  t129 = (v6363 ^ v6341)
  t130 = (v6370 * v6330)
  t131 = (v6377 ^ v6299)
  t132 = (v6388 ^ v6381)
  t133 = (v6204 * v6094)
  t134 = (v6186 + v6397)
  t135 = (v6431 - v6423)
  t136 = (v6390 | v6323)
  t137 = concat(0x37918e, ((v6463 == 1) ? 0x1 : 0x0))
  t138 = concat(0x37918e, (((v6463 == 1) ? 0x1 : 0x0) & 0x1))
  t139 = (v6476 ^ v6474)
  t140 = (v6478 * v6474)
  t141 = (v6489 >> 0x3c)
  t142 = (v6498 >> 0x20)
  t143 = (v6500 >> (zext<64>(extract<7:0>(v6491)) & 0x3f))
  t144 = (v6507 ^ v6485)
  t145 = (v6514 * v6474)
  t146 = (v6521 ^ v6299)
  t147 = concat(0x0, ((v6540 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v6547)
  t149 = zext<?>(v6550)
  t150 = (v6573 ^ v6571)
  t151 = (v6575 * v6571)
  t152 = (v6586 >> 0x3c)
  t153 = (v6595 >> 0x20)
  t154 = (v6597 >> (zext<64>(extract<7:0>(v6588)) & 0x3f))
  t155 = (v6604 ^ v6582)
  t156 = (v6611 * v6571)
  t157 = (v6618 ^ v6299)
  t158 = (v6640 - v6423)
  t159 = (v6642 - v6454)
  t160 = (v6658 + v6650)
  t161 = (v6660 * v6558)
  t162 = (v6710 + v6454)
  t163 = (v6727 - v6423)
  t164 = (v6729 - v6714)
  t165 = (v7082 - v6423)
  t166 = (v7089 - v6454)
  t167 = (v7097 - v6710)
  t168 = (v7105 - v6916)
  t169 = (v7121 + v7113)
  t170 = (v6071 + v6167)
  t171 = (v7131 + v6397)
  t172 = (v7139 + v6714)
  t173 = (v7147 + v6916)
  t174 = (v7163 + v7155)
  t175 = (v7363 * v7356)
  t176 = (v7337 - v7365)
  t177 = (v7377 + v7369)
  t178 = (v7389 + v7365)
  t179 = (v7329 - v7393)
  t180 = (v7401 * v7409)
  t181 = (v7411 + v7393)
  t182 = (v7433 - v4140)
  t183 = (v7443 + v7435)
  t184 = zext<?>(v7453)
  t185 = (v7469 * v7467)
  t186 = (v7471 + v2996)
  t187 = (v7425 + v7475)
  t188 = (v7356 * v7445)
  t189 = (v7445 - v7519)
  t190 = (v7519 + v7576)
  t191 = (v7576 - v7454)
  t192 = (v7612 * v7354)
  t193 = (v7606 - v7620)
  t194 = (v7643 + v7635)
  t195 = (v7635 - v7653)
  t196 = (v7676 + v7668)
  t197 = (v7678 * v7409)
  t198 = (v7668 - v7688)
  t199 = (v7711 + v7703)
  t200 = (v7703 - v7723)
  t201 = (v7746 + v7738)
  t202 = (v7782 + v2792)
  t203 = (v7802 + v7794)
  t204 = (v7804 * v7686)
  t205 = -(v7415)
  t206 = (v7845 + v7835)
  t207 = (v7883 * v7885)
  t208 = (v7891 * v7885)
  t209 = (v7887 + v7493)
  t210 = (v7898 - v7493)
  t211 = (v7475 - v7493)
  t212 = (v7926 * v7928)
  t213 = (v7934 + v7918)
  t214 = (v7936 - v7930)
  t215 = (v7954 + v7952)
  t216 = (v7930 + v7966)
  t217 = (v7902 + v7970)
  t218 = (v7910 - v7970)
  t219 = (v7988 + v7918)
  t220 = (v7990 - v7930)
  t221 = (v7998 - v7966)
  t222 = (v7980 * v7686)
  t223 = (v7972 + v8014)
  t224 = (v8006 - v8014)
  t225 = (v8034 + v8026)
  t226 = (v8044 + v8018)
  t227 = (v7501 | v7928)
  t228 = (v8081 | v7686)
  t229 = (v8088 | v7775)
  t230 = (v8073 * v8097)
  t231 = (v8104 + v8071)
  t232 = (v8127 - v8129)
  t233 = (v8131 * v8097)
  t234 = (v8139 + v8129)
  t235 = (v8162 - v8164)
  t236 = (v8166 * v8097)
  t237 = (v8174 + v8164)
  t238 = (v8199 - v8201)
  t239 = (v8203 + v8211)
  t240 = (v8221 * v8213)
  t241 = (v8201 + v8223)
  t242 = (v8237 - v8227)
  t243 = (v8239 + v8211)
  t244 = (v8213 - v8255)
  t245 = (v8261 - v8223)
  t246 = (v8269 * v8095)
  t247 = (v8281 - v8227)
  t248 = (v8283 - v8255)
  t249 = (v8291 - v8277)
  t250 = (v8309 + v8307)
  t251 = (v8255 + v8227)
  t252 = (v8319 + v8277)
  t253 = (v8335 + v8327)
  t254 = (v8337 + v8345)
  t255 = (v7594 + v7454)
  t256 = -(v8368)
  t257 = (v8386 * v8378)
  t258 = (v8368 + v8388)
  t259 = (v8400 - v8392)
  t260 = (v8388 + v8410)
  t261 = (v8378 - v8414)
  t262 = (v8422 * v8095)
  t263 = (v8434 - v8392)
  t264 = (v8436 - v8430)
  t265 = (v8444 - v8410)
  t266 = (v8462 + v8460)
  t267 = (v8410 + v8392)
  t268 = (v8472 + v8430)
  t269 = (v8480 + v8488)
  t270 = (v8511 - v8513)
  t271 = (v8515 * v8097)
  t272 = (v8523 + v8513)
  t273 = (v8235 - v8546)
  t274 = (v8548 * v8097)
  t275 = (v8556 + v8546)
  t276 = (v8579 - v8581)
  t277 = (v8583 * v8097)
  t278 = (v8591 + v8581)
  t279 = (v4494 - v7519)
  t280 = (v8620 - v8616)
  t281 = (v8622 * v8095)
  t282 = (v4182 - v7519)
  t283 = (v8634 - v8616)
  t284 = (v8636 - v8630)
  t285 = (v7578 + v8616)
  t286 = (v8656 + v8630)
  t287 = (v8664 + v8652)
  t288 = (v8729 + v6167)
  t289 = (v8756 + v7620)
  t290 = (v8764 + v7653)
  t291 = (v8772 + v7688)
  t292 = (v8780 + v7723)
  t293 = (v8804 + v8796)
  t294 = (v8806 + v7177)
  t295 = (v9059 * v9057)
  t296 = (v9065 >> 0x20)
  t297 = (v9074 >> 0x3c)
  t298 = (v9067 >> (zext<64>(extract<7:0>(v9076)) & 0x3f))
  t299 = (v9083 ^ v9061)
  t300 = (v9090 * v9057)
  t301 = (v9097 ^ v9051)
  t302 = (v9108 * v9101)
  t303 = (v9114 ^ v9110)
  t304 = (v9116 * v9049)
  t305 = (v9127 * v9101)
  t306 = -(v9129)
  t307 = (v9145 * v9101)
  t308 = -(v9147)
  t309 = (v9163 * v9101)
  t310 = (v9169 ^ v9051)
  t311 = (v9171 ^ v9165)
  t312 = (v9053 * v9101)
  t313 = (v9205 - v9201)
  t314 = extract<63:56>(v2048)
  t315 = extract<55:48>(v2048)
  t316 = extract<47:40>(v2048)
  t317 = extract<39:32>(v2048)
  t318 = extract<31:24>(v2048)
  t319 = extract<23:16>(v2048)
  t320 = extract<15:8>(v2048)
  t321 = extract<63:56>(v2050)
  t322 = extract<55:48>(v2050)
  t323 = extract<47:40>(v2050)
  t324 = extract<39:32>(v2050)
  t325 = extract<31:24>(v2050)
  t326 = extract<23:16>(v2050)
  t327 = extract<15:8>(v2050)
  t328 = extract<63:56>(v2054)
  t329 = extract<55:48>(v2054)
  t330 = extract<47:40>(v2054)
  t331 = extract<39:32>(v2054)
  t332 = extract<31:24>(v2054)
  t333 = extract<23:16>(v2054)
  t334 = extract<15:8>(v2054)
  t335 = extract<63:56>(v2058)
  t336 = extract<55:48>(v2058)
  t337 = extract<47:40>(v2058)
  t338 = extract<39:32>(v2058)
  t339 = extract<31:24>(v2058)
  t340 = extract<23:16>(v2058)
  t341 = extract<15:8>(v2058)
  t342 = extract<63:56>(v2056)
  t343 = extract<55:48>(v2056)
  t344 = extract<47:40>(v2056)
  t345 = extract<39:32>(v2056)
  t346 = extract<31:24>(v2056)
  t347 = extract<23:16>(v2056)
  t348 = extract<15:8>(v2056)
  t349 = extract<63:56>(v2051)
  t350 = extract<55:48>(v2051)
  t351 = extract<47:40>(v2051)
  t352 = extract<39:32>(v2051)
  t353 = extract<31:24>(v2051)
  t354 = extract<23:16>(v2051)
  t355 = extract<15:8>(v2051)
  t356 = extract<63:56>(v2053)
  t357 = extract<55:48>(v2053)
  t358 = extract<47:40>(v2053)
  t359 = extract<39:32>(v2053)
  t360 = extract<31:24>(v2053)
  t361 = extract<23:16>(v2053)
  t362 = extract<15:8>(v2053)
  t363 = extract<63:56>(v2055)
  t364 = extract<55:48>(v2055)
  t365 = extract<47:40>(v2055)
  t366 = extract<39:32>(v2055)
  t367 = extract<31:24>(v2055)
  t368 = extract<23:16>(v2055)
  t369 = extract<15:8>(v2055)
  t370 = extract<63:56>(v2057)
  t371 = extract<55:48>(v2057)
  t372 = extract<47:40>(v2057)
  t373 = extract<39:32>(v2057)
  t374 = extract<31:24>(v2057)
  t375 = extract<23:16>(v2057)
  t376 = extract<15:8>(v2057)
  t377 = extract<63:56>(v2403)
  t378 = extract<55:48>(v2403)
  t379 = extract<47:40>(v2403)
  t380 = extract<39:32>(v2403)
  t381 = extract<31:24>(v2403)
  t382 = extract<23:16>(v2403)
  t383 = extract<15:8>(v2403)
  t384 = extract<63:56>(v2059)
  t385 = extract<55:48>(v2059)
  t386 = extract<47:40>(v2059)
  t387 = extract<39:32>(v2059)
  t388 = extract<31:24>(v2059)
  t389 = extract<23:16>(v2059)
  t390 = extract<15:8>(v2059)
  t391 = extract<63:56>(v2049)
  t392 = extract<55:48>(v2049)
  t393 = extract<47:40>(v2049)
  t394 = extract<39:32>(v2049)
  t395 = extract<31:24>(v2049)
  t396 = extract<23:16>(v2049)
  t397 = extract<15:8>(v2049)
  t398 = extract<63:56>(v2805)
  t399 = extract<55:48>(v2805)
  t400 = extract<47:40>(v2805)
  t401 = extract<39:32>(v2805)
  t402 = extract<31:24>(v2805)
  t403 = extract<23:16>(v2805)
  t404 = extract<15:8>(v2805)
  t405 = extract<63:56>(v2818)
  t406 = extract<55:48>(v2818)
  t407 = extract<47:40>(v2818)
  t408 = extract<39:32>(v2818)
  t409 = extract<31:24>(v2818)
  t410 = extract<23:16>(v2818)
  t411 = extract<15:8>(v2818)
  t412 = extract<63:56>(v2970)
  t413 = extract<55:48>(v2970)
  t414 = extract<47:40>(v2970)
  t415 = extract<39:32>(v2970)
  t416 = extract<31:24>(v2970)
  t417 = extract<23:16>(v2970)
  t418 = extract<15:8>(v2970)
  t419 = extract<63:56>(v2983)
  t420 = extract<55:48>(v2983)
  t421 = extract<47:40>(v2983)
  t422 = extract<39:32>(v2983)
  t423 = extract<31:24>(v2983)
  t424 = extract<23:16>(v2983)
  t425 = extract<15:8>(v2983)
  t426 = extract<63:56>(v3009)
  t427 = extract<55:48>(v3009)
  t428 = extract<47:40>(v3009)
  t429 = extract<39:32>(v3009)
  t430 = extract<31:24>(v3009)
  t431 = extract<23:16>(v3009)
  t432 = extract<15:8>(v3009)
  t433 = extract<63:56>(v3035)
  t434 = extract<55:48>(v3035)
  t435 = extract<47:40>(v3035)
  t436 = extract<39:32>(v3035)
  t437 = extract<31:24>(v3035)
  t438 = extract<23:16>(v3035)
  t439 = extract<15:8>(v3035)
  t440 = extract<63:56>(v3048)
  t441 = extract<55:48>(v3048)
  t442 = extract<47:40>(v3048)
  t443 = extract<39:32>(v3048)
  t444 = extract<31:24>(v3048)
  t445 = extract<23:16>(v3048)
  t446 = extract<15:8>(v3048)
  t447 = extract<63:56>(v3061)
  t448 = extract<55:48>(v3061)
  t449 = extract<47:40>(v3061)
  t450 = extract<39:32>(v3061)
  t451 = extract<31:24>(v3061)
  t452 = extract<23:16>(v3061)
  t453 = extract<15:8>(v3061)
  t454 = extract<63:56>(v3074)
  t455 = extract<55:48>(v3074)
  t456 = extract<47:40>(v3074)
  t457 = extract<39:32>(v3074)
  t458 = extract<31:24>(v3074)
  t459 = extract<23:16>(v3074)
  t460 = extract<15:8>(v3074)
  t461 = extract<63:56>(v3087)
  t462 = extract<55:48>(v3087)
  t463 = extract<47:40>(v3087)
  t464 = extract<39:32>(v3087)
  t465 = extract<31:24>(v3087)
  t466 = extract<23:16>(v3087)
  t467 = extract<15:8>(v3087)
  t468 = extract<63:56>(v3945)
  t469 = extract<55:48>(v3945)
  t470 = extract<47:40>(v3945)
  t471 = extract<39:32>(v3945)
  t472 = extract<31:24>(v3945)
  t473 = extract<23:16>(v3945)
  t474 = extract<15:8>(v3945)
  t475 = (extract<31:0>(v5015) - 0x925fc90d)
  t476 = (v5017 + 0x56d1c8d)
  t477 = extract<63:56>(v5475)
  t478 = extract<55:48>(v5475)
  t479 = extract<47:40>(v5475)
  t480 = extract<39:32>(v5475)
  t481 = extract<31:24>(v5475)
  t482 = extract<23:16>(v5475)
  t483 = extract<15:8>(v5475)
  t484 = extract<31:0>((0xfffffffffa92e373 + (v5644 + v5035)))
  t485 = extract<31:24>((0xfffffffffa92e373 + (v5644 + v5035)))
  t486 = extract<23:16>((0xfffffffffa92e373 + (v5644 + v5035)))
  t487 = extract<15:8>((0xfffffffffa92e373 + (v5644 + v5035)))
  t488 = extract<7:0>((0xfffffffffa92e373 + (v5644 + v5035)))
  t489 = (v5728 - v5735)
  t490 = (extract<31:0>(v5752) & extract<31:0>(v5649))
  t491 = (extract<31:0>(v6084) & 0x1)
  t492 = extract<63:56>(v6087)
  t493 = extract<55:48>(v6087)
  t494 = extract<47:40>(v6087)
  t495 = extract<39:32>(v6087)
  t496 = extract<31:24>(v6086)
  t497 = extract<23:16>(v6086)
  t498 = extract<15:8>(v6086)
  t499 = extract<63:56>(v6167)
  t500 = extract<55:48>(v6167)
  t501 = extract<47:40>(v6167)
  t502 = extract<39:32>(v6167)
  t503 = extract<31:24>(v6167)
  t504 = extract<23:16>(v6167)
  t505 = extract<15:8>(v6167)
  t506 = extract<63:56>(v6397)
  t507 = extract<55:48>(v6397)
  t508 = extract<47:40>(v6397)
  t509 = extract<39:32>(v6397)
  t510 = extract<31:24>(v6397)
  t511 = extract<23:16>(v6397)
  t512 = extract<15:8>(v6397)
  t513 = (v6525 - v6532)
  t514 = (((v6463 == 1) ? 0x1 : 0x0) & 0x1)
  t515 = zext<?>(v6546)
  t516 = (extract<31:0>(v6544) & v6547)
  t517 = extract<63:56>(v6551)
  t518 = extract<55:48>(v6551)
  t519 = extract<47:40>(v6551)
  t520 = extract<39:32>(v6551)
  t521 = extract<31:24>(v6550)
  t522 = extract<23:16>(v6550)
  t523 = extract<15:8>(v6550)
  t524 = extract<63:56>(v6622)
  t525 = extract<55:48>(v6622)
  t526 = extract<47:40>(v6622)
  t527 = extract<39:32>(v6622)
  t528 = extract<31:24>(v6622)
  t529 = extract<23:16>(v6622)
  t530 = extract<15:8>(v6622)
  t531 = extract<63:56>(v6714)
  t532 = extract<55:48>(v6714)
  t533 = extract<47:40>(v6714)
  t534 = extract<39:32>(v6714)
  t535 = extract<31:24>(v6714)
  t536 = extract<23:16>(v6714)
  t537 = extract<15:8>(v6714)
  t538 = extract<63:56>(v7177)
  t539 = extract<55:48>(v7177)
  t540 = extract<47:40>(v7177)
  t541 = extract<39:32>(v7177)
  t542 = extract<31:24>(v7177)
  t543 = extract<23:16>(v7177)
  t544 = extract<15:8>(v7177)
  t545 = extract<31:0>(v5475)
  t546 = extract<63:56>(v7454)
  t547 = extract<55:48>(v7454)
  t548 = extract<47:40>(v7454)
  t549 = extract<39:32>(v7454)
  t550 = extract<63:56>(v7356)
  t551 = extract<55:48>(v7356)
  t552 = extract<47:40>(v7356)
  t553 = extract<39:32>(v7356)
  t554 = extract<63:56>((v4494 - v7519))
  t555 = extract<55:48>((v4494 - v7519))
  t556 = extract<47:40>((v4494 - v7519))
  t557 = extract<39:32>((v4494 - v7519))
  t558 = extract<31:24>((v4494 - v7519))
  t559 = extract<23:16>((v4494 - v7519))
  t560 = extract<15:8>((v4494 - v7519))
  t561 = extract<63:56>(v7540)
  t562 = extract<55:48>(v7540)
  t563 = extract<47:40>(v7540)
  t564 = extract<39:32>(v7540)
  t565 = extract<31:24>(v7540)
  t566 = extract<23:16>(v7540)
  t567 = extract<15:8>(v7540)
  t568 = extract<63:56>((v4182 - v7519))
  t569 = extract<55:48>((v4182 - v7519))
  t570 = extract<47:40>((v4182 - v7519))
  t571 = extract<39:32>((v4182 - v7519))
  t572 = extract<31:24>((v4182 - v7519))
  t573 = extract<23:16>((v4182 - v7519))
  t574 = extract<15:8>((v4182 - v7519))
  t575 = extract<63:56>(v7620)
  t576 = extract<55:48>(v7620)
  t577 = extract<47:40>(v7620)
  t578 = extract<39:32>(v7620)
  t579 = extract<31:24>(v7620)
  t580 = extract<23:16>(v7620)
  t581 = extract<15:8>(v7620)
  t582 = extract<63:56>(v7653)
  t583 = extract<55:48>(v7653)
  t584 = extract<47:40>(v7653)
  t585 = extract<39:32>(v7653)
  t586 = extract<31:24>(v7653)
  t587 = extract<23:16>(v7653)
  t588 = extract<15:8>(v7653)
  t589 = extract<63:56>(v7688)
  t590 = extract<55:48>(v7688)
  t591 = extract<47:40>(v7688)
  t592 = extract<39:32>(v7688)
  t593 = extract<31:24>(v7688)
  t594 = extract<23:16>(v7688)
  t595 = extract<15:8>(v7688)
  t596 = extract<63:56>(v7723)
  t597 = extract<55:48>(v7723)
  t598 = extract<47:40>(v7723)
  t599 = extract<39:32>(v7723)
  t600 = extract<31:24>(v7723)
  t601 = extract<23:16>(v7723)
  t602 = extract<15:8>(v7723)
  t603 = extract<63:56>(v7816)
  t604 = extract<55:48>(v7816)
  t605 = extract<47:40>(v7816)
  t606 = extract<39:32>(v7816)
  t607 = extract<31:24>(v7816)
  t608 = extract<23:16>(v7816)
  t609 = extract<15:8>(v7816)
  t610 = extract<63:56>(v7859)
  t611 = extract<55:48>(v7859)
  t612 = extract<47:40>(v7859)
  t613 = extract<39:32>(v7859)
  t614 = extract<31:24>(v7859)
  t615 = extract<23:16>(v7859)
  t616 = extract<15:8>(v7859)
  t617 = extract<63:56>(v7849)
  t618 = extract<55:48>(v7849)
  t619 = extract<47:40>(v7849)
  t620 = extract<39:32>(v7849)
  t621 = extract<31:24>(v7849)
  t622 = extract<23:16>(v7849)
  t623 = extract<15:8>(v7849)
  t624 = extract<63:56>(v8048)
  t625 = extract<55:48>(v8048)
  t626 = extract<47:40>(v8048)
  t627 = extract<39:32>(v8048)
  t628 = extract<31:24>(v8048)
  t629 = extract<23:16>(v8048)
  t630 = extract<15:8>(v8048)
  t631 = extract<63:56>(v8108)
  t632 = extract<55:48>(v8108)
  t633 = extract<47:40>(v8108)
  t634 = extract<39:32>(v8108)
  t635 = extract<31:24>(v8108)
  t636 = extract<23:16>(v8108)
  t637 = extract<15:8>(v8108)
  t638 = extract<63:56>(v8143)
  t639 = extract<55:48>(v8143)
  t640 = extract<47:40>(v8143)
  t641 = extract<39:32>(v8143)
  t642 = extract<31:24>(v8143)
  t643 = extract<23:16>(v8143)
  t644 = extract<15:8>(v8143)
  t645 = extract<63:56>(v8178)
  t646 = extract<55:48>(v8178)
  t647 = extract<47:40>(v8178)
  t648 = extract<39:32>(v8178)
  t649 = extract<31:24>(v8178)
  t650 = extract<23:16>(v8178)
  t651 = extract<15:8>(v8178)
  t652 = extract<63:56>(v8349)
  t653 = extract<55:48>(v8349)
  t654 = extract<47:40>(v8349)
  t655 = extract<39:32>(v8349)
  t656 = extract<31:24>(v8349)
  t657 = extract<23:16>(v8349)
  t658 = extract<15:8>(v8349)
  t659 = extract<63:56>(v8492)
  t660 = extract<55:48>(v8492)
  t661 = extract<47:40>(v8492)
  t662 = extract<39:32>(v8492)
  t663 = extract<31:24>(v8492)
  t664 = extract<23:16>(v8492)
  t665 = extract<15:8>(v8492)
  t666 = extract<63:56>(v8527)
  t667 = extract<55:48>(v8527)
  t668 = extract<47:40>(v8527)
  t669 = extract<39:32>(v8527)
  t670 = extract<31:24>(v8527)
  t671 = extract<23:16>(v8527)
  t672 = extract<15:8>(v8527)
  t673 = extract<63:56>(v8560)
  t674 = extract<55:48>(v8560)
  t675 = extract<47:40>(v8560)
  t676 = extract<39:32>(v8560)
  t677 = extract<31:24>(v8560)
  t678 = extract<23:16>(v8560)
  t679 = extract<15:8>(v8560)
  t680 = extract<63:56>(v8595)
  t681 = extract<55:48>(v8595)
  t682 = extract<47:40>(v8595)
  t683 = extract<39:32>(v8595)
  t684 = extract<31:24>(v8595)
  t685 = extract<23:16>(v8595)
  t686 = extract<15:8>(v8595)
  t687 = extract<63:56>(v8672)
  t688 = extract<55:48>(v8672)
  t689 = extract<47:40>(v8672)
  t690 = extract<39:32>(v8672)
  t691 = extract<31:24>(v8672)
  t692 = extract<23:16>(v8672)
  t693 = extract<15:8>(v8672)
  t694 = extract<63:56>(v8691)
  t695 = extract<55:48>(v8691)
  t696 = extract<47:40>(v8691)
  t697 = extract<39:32>(v8691)
  t698 = extract<31:24>(v8691)
  t699 = extract<23:16>(v8691)
  t700 = extract<15:8>(v8691)
  t701 = extract<63:56>(v8737)
  t702 = extract<55:48>(v8737)
  t703 = extract<47:40>(v8737)
  t704 = extract<39:32>(v8737)
  t705 = extract<31:24>(v8737)
  t706 = extract<23:16>(v8737)
  t707 = extract<15:8>(v8737)
  t708 = extract<63:56>(v8886)
  t709 = extract<55:48>(v8886)
  t710 = extract<47:40>(v8886)
  t711 = extract<39:32>(v8886)
  t712 = extract<31:24>(v8886)
  t713 = extract<23:16>(v8886)
  t714 = extract<15:8>(v8886)
  t715 = extract<63:56>(v8862)
  t716 = extract<55:48>(v8862)
  t717 = extract<47:40>(v8862)
  t718 = extract<39:32>(v8862)
  t719 = extract<31:24>(v8862)
  t720 = extract<23:16>(v8862)
  t721 = extract<15:8>(v8862)
  t722 = extract<63:56>(v8884)
  t723 = extract<55:48>(v8884)
  t724 = extract<47:40>(v8884)
  t725 = extract<39:32>(v8884)
  t726 = extract<31:24>(v8884)
  t727 = extract<23:16>(v8884)
  t728 = extract<15:8>(v8884)
  t729 = extract<63:56>(v8860)
  t730 = extract<55:48>(v8860)
  t731 = extract<47:40>(v8860)
  t732 = extract<39:32>(v8860)
  t733 = extract<31:24>(v8860)
  t734 = extract<23:16>(v8860)
  t735 = extract<15:8>(v8860)
  t736 = extract<63:56>(v8870)
  t737 = extract<55:48>(v8870)
  t738 = extract<47:40>(v8870)
  t739 = extract<39:32>(v8870)
  t740 = extract<31:24>(v8870)
  t741 = extract<23:16>(v8870)
  t742 = extract<15:8>(v8870)
  t743 = extract<63:56>(v8902)
  t744 = extract<55:48>(v8902)
  t745 = extract<47:40>(v8902)
  t746 = extract<39:32>(v8902)
  t747 = extract<31:24>(v8902)
  t748 = extract<23:16>(v8902)
  t749 = extract<15:8>(v8902)
  t750 = extract<63:56>(v8892)
  t751 = extract<55:48>(v8892)
  t752 = extract<47:40>(v8892)
  t753 = extract<39:32>(v8892)
  t754 = extract<31:24>(v8892)
  t755 = extract<23:16>(v8892)
  t756 = extract<15:8>(v8892)
  t757 = extract<63:56>(v8900)
  t758 = extract<55:48>(v8900)
  t759 = extract<47:40>(v8900)
  t760 = extract<39:32>(v8900)
  t761 = extract<31:24>(v8900)
  t762 = extract<23:16>(v8900)
  t763 = extract<15:8>(v8900)
  t764 = extract<63:56>(v8906)
  t765 = extract<55:48>(v8906)
  t766 = extract<47:40>(v8906)
  t767 = extract<39:32>(v8906)
  t768 = extract<31:24>(v8906)
  t769 = extract<23:16>(v8906)
  t770 = extract<15:8>(v8906)
  t771 = extract<7:0>(v9207)
  t772 = (0x2 * extract<7:0>(v9207))
  t773 = (0x3 * extract<7:0>(v9207))
  t774 = (0x4 * extract<7:0>(v9207))
  t775 = (0x5 * extract<7:0>(v9207))
  t776 = (0x6 * extract<7:0>(v9207))
  t777 = (0x7 * extract<7:0>(v9207))
  t778 = (0x8 * extract<7:0>(v9207))
  t779 = (0x9 * extract<7:0>(v9207))
  t780 = (0xa * extract<7:0>(v9207))
  t781 = (0xb * extract<7:0>(v9207))
  t782 = (0xc * extract<7:0>(v9207))
  t783 = (0xd * extract<7:0>(v9207))
  t784 = (0xe * extract<7:0>(v9207))
  t785 = (0xf * extract<7:0>(v9207))
  t786 = (0x10 * extract<7:0>(v9207))
  t787 = (0x11 * extract<7:0>(v9207))
  t788 = (0x12 * extract<7:0>(v9207))
  t789 = (0x13 * extract<7:0>(v9207))
  t790 = (0x14 * extract<7:0>(v9207))
  t791 = (0x15 * extract<7:0>(v9207))
  t792 = (0x16 * extract<7:0>(v9207))
  t793 = (0x17 * extract<7:0>(v9207))
  t794 = (0x18 * extract<7:0>(v9207))
  t795 = (0x19 * extract<7:0>(v9207))
  t796 = (0x1a * extract<7:0>(v9207))
  t797 = (0x1b * extract<7:0>(v9207))
  t798 = (0x1c * extract<7:0>(v9207))
  t799 = (0x1d * extract<7:0>(v9207))
  t800 = (0x1e * extract<7:0>(v9207))
  t801 = (0x1f * extract<7:0>(v9207))
  t802 = (0x20 * extract<7:0>(v9207))
  t803 = (0x21 * extract<7:0>(v9207))
  t804 = (0x22 * extract<7:0>(v9207))
  t805 = (0x23 * extract<7:0>(v9207))
  t806 = (0x24 * extract<7:0>(v9207))
  t807 = (0x25 * extract<7:0>(v9207))
  t808 = (0x26 * extract<7:0>(v9207))
  t809 = (0x27 * extract<7:0>(v9207))
  t810 = (0x28 * extract<7:0>(v9207))
  t811 = (0x29 * extract<7:0>(v9207))
  t812 = (0x2a * extract<7:0>(v9207))
  t813 = (0x2b * extract<7:0>(v9207))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14278daf2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422b4168: mov rbp, rsp
    rbp = v2770;

    // 0x1422b4172: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422b417a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1422b4186: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1422b4192: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1422b419a: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1422b41db: mov rdx, rcx
    rdx = v2879;

    // 0x1422b41ee: imul rdi, r14
    rdi = v2899;

    // 0x1422b4225: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1422b4231: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1422b4240: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1422b424c: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x1422b425b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1422b426a: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1422b4276: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1422b4285: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1422b4294: mov r8, qword ptr [r12 + 0x158]
    r8 = v2059;

    // 0x1422b42a3: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1422b42cd: mov rdi, rcx
    rdi = v2879;

    // 0x1422b42e0: imul r8, r14
    r8 = v3134;

    // 0x1422b42f4: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b430c: mov rdi, rcx
    rdi = v2879;

    // 0x1422b431f: imul r8, r14
    r8 = v3198;

    // 0x1422b4333: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b434b: mov rdi, rcx
    rdi = v2879;

    // 0x1422b435e: imul r8, r14
    r8 = v3262;

    // 0x1422b4372: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b438a: mov rdi, rcx
    rdi = v2879;

    // 0x1422b439d: imul r8, r14
    r8 = v3326;

    // 0x1422b43b1: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b43c9: mov rdi, rcx
    rdi = v2879;

    // 0x1422b43dc: imul r8, r14
    r8 = v3390;

    // 0x1422b43f0: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b4408: mov rdi, rcx
    rdi = v2879;

    // 0x1422b441b: imul r8, r14
    r8 = v3454;

    // 0x1422b442f: mov rsi, qword ptr [rdi + rsi]
    rsi = v2938;

    // 0x1422b4454: mov rdi, r11
    rdi = v2996;

    // 0x1422b446d: imul r9, r14
    r9 = v3543;

    // 0x1422b4497: mov r11, rcx
    r11 = v2879;

    // 0x1422b44aa: imul r10, rax
    r10 = v3600;

    // 0x1422b44ec: imul rsi, rbx
    rsi = v3674;

    // 0x1422b4508: mov r12, r13
    r12 = v2831;

    // 0x1422b4549: mov r11, r14
    r11 = v2875;

    // 0x1422b4550: imul rdi, r14
    rdi = v3756;

    // 0x1422b4554: mov rsi, r12
    rsi = v3729;

    // 0x1422b4570: imul r8, rax
    r8 = v3810;

    // 0x1422b4574: mov r9, rax
    r9 = v3584;

    // 0x1422b4597: mov r14, qword ptr [rbp - 0x60]
    r14 = v2996;

    // 0x1422b459b: mov rax, qword ptr [rbp - 0x30]
    rax = v3035;

    // 0x1422b459f: sub rax, r14
    rax = t1;

    // 0x1422b45a2: sub rax, r8
    rax = t2;

    // 0x1422b45af: add r10, rax
    r10 = t3;

    // 0x1422b45b7: imul r10, rdx
    r10 = v3906;

    // 0x1422b45cb: add rdx, r10
    rdx = t4;

    // 0x1422b45ce: imul rsi, rbx
    rsi = v3867;

    // 0x1422b460d: imul rdx, r11
    rdx = v3987;

    // 0x1422b4611: mov rsi, r12
    rsi = v3729;

    // 0x1422b4631: mov rax, r9
    rax = v3847;

    // 0x1422b4638: imul rdi, r9
    rdi = v4028;

    // 0x1422b466f: mov r11, r8
    r11 = v4108;

    // 0x1422b46a7: imul r8, rax
    r8 = v4144;

    // 0x1422b46ab: mov rdi, r9
    rdi = v4182;

    // 0x1422b46b5: imul rdi, rbx
    rdi = v4207;

    // 0x1422b46d7: imul rsi, rbx
    rsi = v4098;

    // 0x1422b4739: mov r10, qword ptr [rbp - 0x20]
    r10 = v2875;

    // 0x1422b473d: imul rbx, r10
    rbx = v4354;

    // 0x1422b4741: mov rax, r12
    rax = v3729;

    // 0x1422b4761: mov r13, qword ptr [rbp - 0x38]
    r13 = v3847;

    // 0x1422b4765: imul rsi, r13
    rsi = v4397;

    // 0x1422b47a7: imul r11, r13
    r11 = v4494;

    // 0x1422b47ab: mov rax, qword ptr [rbp - 0x30]
    rax = v4182;

    // 0x1422b47b2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3629;

    // 0x1422b47b6: imul rax, rsi
    rax = v4519;

    // 0x1422b47d7: imul rcx, rax
    rcx = v4551;

    // 0x1422b47ee: imul rax, rsi
    rax = v4584;

    // 0x1422b4816: imul rcx, r10
    rcx = v4642;

    // 0x1422b4851: imul rcx, r13
    rcx = v4691;

    // 0x1422b4878: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3022;

    // 0x1422b487f: mov r14, rdi
    r14 = v4770;

    // 0x1422b4885: mov rax, rdi
    rax = v4770;

    // 0x1422b4896: mov r10, rdx
    r10 = v4797;

    // 0x1422b48a4: mov rsi, r9
    rsi = v4810;

    // 0x1422b48b6: add rsi, rcx
    rsi = v4823;

    // 0x1422b48b9: mov r8, rsi
    r8 = v4838;

    // 0x1422b48bc: add rsi, r10
    rsi = v4803;

    // 0x1422b48d9: mov rcx, rsi
    rcx = v4848;

    // 0x1422b48df: mov r13, rsi
    r13 = v4848;

    // 0x1422b48e2: add rsi, r12
    rsi = v4872;

    // 0x1422b48e5: add rcx, rcx
    rcx = v4876;

    // 0x1422b48e8: mov r12, rsi
    r12 = v4885;

    // 0x1422b48eb: sub rsi, rcx
    rsi = v4885;

    // 0x1422b4916: mov rax, qword ptr [rbp - 0x10]
    rax = v3629;

    // 0x1422b491a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v4456;

    // 0x1422b4921: imul rdi, rax
    rdi = v4978;

    // 0x1422b4936: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3048;

    // 0x1422b493d: sub r14d, edx
    r14 = t5;

    // 0x1422b4940: add r14d, 0x56d1c8d
    r14 = t6;

    // 0x1422b4947: imul r14d, eax
    r14 = t6;

    // 0x1422b494b: mov rdx, qword ptr [rbp - 8]
    rdx = v4749;

    // 0x1422b494f: imul rdx, rax
    rdx = v5039;

    // 0x1422b4974: mov r15, r10
    r15 = v4865;

    // 0x1422b49d0: mov rax, qword ptr [rbp - 0x60]
    rax = v2996;

    // 0x1422b49d8: mov rax, r15
    rax = v5241;

    // 0x1422b49fc: mov r15, qword ptr [rbp - 0x38]
    r15 = v3847;

    // 0x1422b4a00: imul rsi, r15
    rsi = v5275;

    // 0x1422b4a2e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v3074;

    // 0x1422b4a35: imul rcx, r11
    rcx = t7;

    // 0x1422b4a43: mov rsi, rcx
    rsi = v5346;

    // 0x1422b4a46: mov rdi, rcx
    rdi = v5346;

    // 0x1422b4a49: xor rsi, rdx
    rsi = t8;

    // 0x1422b4a4c: imul rsi, rdx
    rsi = t9;

    // 0x1422b4a50: mov rcx, rsi
    rcx = v5363;

    // 0x1422b4a53: shr rcx, 0x3c
    rcx = t10;

    // 0x1422b4a57: mov r10, rsi
    r10 = v5363;

    // 0x1422b4a5a: shr r10, 0x20
    r10 = t11;

    // 0x1422b4a5e: shr r10, cl
    r10 = t12;

    // 0x1422b4a61: imul rax, qword ptr [rbp - 0x10]
    rax = v5316;

    // 0x1422b4a69: xor r10, rsi
    r10 = t13;

    // 0x1422b4a6c: imul r10, rdx
    r10 = t14;

    // 0x1422b4a70: mov rax, rdi
    rax = v5354;

    // 0x1422b4a7d: xor rax, rsi
    rax = t15;

    // 0x1422b4a80: imul rax, rsi
    rax = t16;

    // 0x1422b4a84: mov rcx, rax
    rcx = v5426;

    // 0x1422b4a87: shr rcx, 0x3c
    rcx = t17;

    // 0x1422b4a8b: mov rdx, rax
    rdx = v5426;

    // 0x1422b4a8e: shr rdx, 0x20
    rdx = t18;

    // 0x1422b4a92: shr rdx, cl
    rdx = t19;

    // 0x1422b4a95: xor rdx, rax
    rdx = t20;

    // 0x1422b4a98: imul rdx, rsi
    rdx = t21;

    // 0x1422b4a9c: xor rdx, r10
    rdx = t22;

    // 0x1422b4a9f: mov rsi, rdi
    rsi = v5354;

    // 0x1422b4aa2: mov r9, rdi
    r9 = v5354;

    // 0x1422b4aaf: xor rsi, rdi
    rsi = t23;

    // 0x1422b4ab2: imul rsi, rdi
    rsi = t24;

    // 0x1422b4ab6: mov rcx, rsi
    rcx = v5486;

    // 0x1422b4ab9: shr rcx, 0x3c
    rcx = t25;

    // 0x1422b4abd: mov rax, rsi
    rax = v5486;

    // 0x1422b4ac0: shr rax, 0x20
    rax = t26;

    // 0x1422b4ac4: shr rax, cl
    rax = t27;

    // 0x1422b4ad1: add rbx, rdx
    rbx = t28;

    // 0x1422b4ad4: xor rax, rsi
    rax = t29;

    // 0x1422b4ad7: imul rax, rdi
    rax = t30;

    // 0x1422b4adb: xor rax, r10
    rax = t31;

    // 0x1422b4ade: mov rdx, r9
    rdx = v5475;

    // 0x1422b4aef: xor rdx, rsi
    rdx = t32;

    // 0x1422b4af2: imul rdx, rsi
    rdx = t33;

    // 0x1422b4af6: mov rcx, rdx
    rcx = v5565;

    // 0x1422b4af9: shr rcx, 0x3c
    rcx = t34;

    // 0x1422b4afd: mov rdi, rdx
    rdi = v5565;

    // 0x1422b4b00: shr rdi, 0x20
    rdi = t35;

    // 0x1422b4b04: shr rdi, cl
    rdi = t36;

    // 0x1422b4b11: xor rcx, rax
    rcx = t37;

    // 0x1422b4b14: xor rdi, rdx
    rdi = t38;

    // 0x1422b4b17: imul rdi, rsi
    rdi = t39;

    // 0x1422b4b1b: xor rdi, r10
    rdi = t40;

    // 0x1422b4b28: xor rdx, rdi
    rdx = t41;

    // 0x1422b4b2d: or rdx, rcx
    rdx = t42;

    // 0x1422b4b30: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4997;

    // 0x1422b4b34: lea edx, [rcx + r14 - 0x56d1c8d]
    rdx = t43;

    // 0x1422b4b3c: sete al
    rax = t44;

    // 0x1422b4b3f: mov rsi, r9
    rsi = v5475;

    // 0x1422b4b4c: xor rsi, rdi
    rsi = t45;

    // 0x1422b4b4f: imul rsi, rdi
    rsi = t46;

    // 0x1422b4b53: mov rcx, rsi
    rcx = v5662;

    // 0x1422b4b56: shr rcx, 0x3c
    rcx = t47;

    // 0x1422b4b5a: mov r9, rsi
    r9 = v5662;

    // 0x1422b4b5d: shr r9, 0x20
    r9 = t48;

    // 0x1422b4b61: shr r9, cl
    r9 = t49;

    // 0x1422b4b6e: mov r14, qword ptr [rbp - 0x40]
    r14 = v4604;

    // 0x1422b4b76: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4720;

    // 0x1422b4b7d: mov rdx, qword ptr [rbp - 8]
    rdx = v5041;

    // 0x1422b4b85: xor r9, rsi
    r9 = t50;

    // 0x1422b4b88: imul r9, rdi
    r9 = t51;

    // 0x1422b4b8c: xor r9, r10
    r9 = t52;

    // 0x1422b4b9f: sete r12b
    r12 = t53;

    // 0x1422b4ba3: and r12d, eax
    r12 = t54;

    // 0x1422b4ba6: imul r12, rbx
    r12 = t55;

    // 0x1422b4bb4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2983;

    // 0x1422b4bbb: mov rdi, rdx
    rdi = v5768;

    // 0x1422b4bbe: xor rdi, rsi
    rdi = t56;

    // 0x1422b4bc1: imul rdi, rsi
    rdi = t57;

    // 0x1422b4bc5: mov rcx, rdi
    rcx = v5779;

    // 0x1422b4bc8: shr rcx, 0x3c
    rcx = t58;

    // 0x1422b4bcc: mov rax, rdi
    rax = v5779;

    // 0x1422b4bcf: shr rax, 0x20
    rax = t59;

    // 0x1422b4bd3: shr rax, cl
    rax = t60;

    // 0x1422b4bd6: xor rax, rdi
    rax = t61;

    // 0x1422b4be3: mov r9, rdx
    r9 = v5768;

    // 0x1422b4be6: xor r9, r8
    r9 = t62;

    // 0x1422b4be9: imul r9, r8
    r9 = t63;

    // 0x1422b4bed: mov rcx, r9
    rcx = v5826;

    // 0x1422b4bf0: shr rcx, 0x3c
    rcx = t64;

    // 0x1422b4bf4: mov rdi, r9
    rdi = v5826;

    // 0x1422b4bf7: shr rdi, 0x20
    rdi = t65;

    // 0x1422b4bfb: shr rdi, cl
    rdi = t66;

    // 0x1422b4bfe: imul rax, rsi
    rax = t67;

    // 0x1422b4c02: xor rdi, r9
    rdi = t68;

    // 0x1422b4c05: imul rdi, r8
    rdi = t69;

    // 0x1422b4c09: xor rax, rdi
    rax = t70;

    // 0x1422b4c16: mov r8, rdx
    r8 = v5768;

    // 0x1422b4c19: xor r8, rsi
    r8 = t71;

    // 0x1422b4c1c: imul r8, rsi
    r8 = t72;

    // 0x1422b4c20: mov rcx, r8
    rcx = v5888;

    // 0x1422b4c23: shr rcx, 0x3c
    rcx = t73;

    // 0x1422b4c27: mov r9, r8
    r9 = v5888;

    // 0x1422b4c2a: shr r9, 0x20
    r9 = t74;

    // 0x1422b4c2e: shr r9, cl
    r9 = t75;

    // 0x1422b4c3b: xor rcx, rax
    rcx = t76;

    // 0x1422b4c3e: xor r9, r8
    r9 = t77;

    // 0x1422b4c41: imul r9, rsi
    r9 = t78;

    // 0x1422b4c45: xor r9, rdi
    r9 = t79;

    // 0x1422b4c52: xor rsi, r9
    rsi = t80;

    // 0x1422b4c55: or rsi, rcx
    rsi = t81;

    // 0x1422b4c62: mov r8, rdx
    r8 = v5768;

    // 0x1422b4c65: mov r10, rdx
    r10 = v5768;

    // 0x1422b4c68: xor r8, rax
    r8 = t82;

    // 0x1422b4c6b: imul r8, rax
    r8 = t83;

    // 0x1422b4c6f: mov rcx, r8
    rcx = v5973;

    // 0x1422b4c72: shr rcx, 0x3c
    rcx = t84;

    // 0x1422b4c76: mov r9, r8
    r9 = v5973;

    // 0x1422b4c79: shr r9, 0x20
    r9 = t85;

    // 0x1422b4c7d: shr r9, cl
    r9 = t86;

    // 0x1422b4c80: xor r9, r8
    r9 = t87;

    // 0x1422b4c83: imul r9, rax
    r9 = t88;

    // 0x1422b4c87: xor r9, rdi
    r9 = t89;

    // 0x1422b4c94: xor rcx, r9
    rcx = t90;

    // 0x1422b4c97: mov r13, qword ptr [rbp - 0x28]
    r13 = v2833;

    // 0x1422b4c9e: mov rax, qword ptr [rbp - 0x20]
    rax = v2875;

    // 0x1422b4cb6: sub rdx, r12
    rdx = t91;

    // 0x1422b4cb9: add rdx, 0x104aff
    rdx = t92;

    // 0x1422b4cc0: imul rdx, r8
    rdx = v6063;

    // 0x1422b4cc4: or rcx, rsi
    rcx = t93;

    // 0x1422b4ccc: sete cl
    rcx = t94;

    // 0x1422b4ccf: and ecx, eax
    rcx = t95;

    // 0x1422b4cd1: mov r9, rcx
    r9 = v6087;

    // 0x1422b4ce2: mov r8, r10
    r8 = v5964;

    // 0x1422b4ce5: xor r8, rsi
    r8 = t96;

    // 0x1422b4ce8: imul r8, rsi
    r8 = t97;

    // 0x1422b4cec: mov rcx, r8
    rcx = v6118;

    // 0x1422b4cef: shr rcx, 0x3c
    rcx = t98;

    // 0x1422b4cf3: mov r10, r8
    r10 = v6118;

    // 0x1422b4cf6: shr r10, 0x20
    r10 = t99;

    // 0x1422b4cfa: shr r10, cl
    r10 = t100;

    // 0x1422b4cfd: xor r10, r8
    r10 = t101;

    // 0x1422b4d00: imul r10, rsi
    r10 = t102;

    // 0x1422b4d04: xor r10, rdi
    r10 = t103;

    // 0x1422b4d07: mov rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x1422b4d0b: add rax, r12
    rax = t104;

    // 0x1422b4d12: add r12, rdx
    r12 = t105;

    // 0x1422b4d15: sub r10, r12
    r10 = t106;

    // 0x1422b4d22: add r14, r10
    r14 = t107;

    // 0x1422b4d2f: mov rax, r11
    rax = v5344;

    // 0x1422b4d32: mov r8, r11
    r8 = v5344;

    // 0x1422b4d35: xor r8, rsi
    r8 = t108;

    // 0x1422b4d38: imul r8, rsi
    r8 = t109;

    // 0x1422b4d3c: mov rcx, r8
    rcx = v6225;

    // 0x1422b4d3f: shr rcx, 0x3c
    rcx = t110;

    // 0x1422b4d43: mov rdi, r8
    rdi = v6225;

    // 0x1422b4d46: shr rdi, 0x20
    rdi = t111;

    // 0x1422b4d4a: shr rdi, cl
    rdi = t112;

    // 0x1422b4d57: xor r11, r10
    r11 = t113;

    // 0x1422b4d5a: imul r11, r10
    r11 = t114;

    // 0x1422b4d5e: mov rcx, r11
    rcx = v6263;

    // 0x1422b4d61: shr rcx, 0x3c
    rcx = t115;

    // 0x1422b4d65: mov rbx, r11
    rbx = v6263;

    // 0x1422b4d68: shr rbx, 0x20
    rbx = t116;

    // 0x1422b4d6c: shr rbx, cl
    rbx = t117;

    // 0x1422b4d6f: xor rdi, r8
    rdi = t118;

    // 0x1422b4d72: imul rdi, rsi
    rdi = t119;

    // 0x1422b4d76: xor rbx, r11
    rbx = t120;

    // 0x1422b4d79: imul rbx, r10
    rbx = t121;

    // 0x1422b4d7d: xor rbx, rdi
    rbx = t122;

    // 0x1422b4d8a: xor rsi, rbx
    rsi = t123;

    // 0x1422b4d97: mov r10, rax
    r10 = v6214;

    // 0x1422b4d9a: xor r10, r8
    r10 = t124;

    // 0x1422b4d9d: imul r10, r8
    r10 = t125;

    // 0x1422b4da1: mov rcx, r10
    rcx = v6341;

    // 0x1422b4da4: shr rcx, 0x3c
    rcx = t126;

    // 0x1422b4da8: mov r11, r10
    r11 = v6341;

    // 0x1422b4dab: shr r11, 0x20
    r11 = t127;

    // 0x1422b4daf: shr r11, cl
    r11 = t128;

    // 0x1422b4db2: xor r11, r10
    r11 = t129;

    // 0x1422b4db5: imul r11, r8
    r11 = t130;

    // 0x1422b4db9: xor r11, rdi
    r11 = t131;

    // 0x1422b4dc6: xor rcx, r11
    rcx = t132;

    // 0x1422b4dc9: imul r14, r9
    r14 = t133;

    // 0x1422b4dd4: mov r9, r15
    r9 = v5300;

    // 0x1422b4dda: add r12, r14
    r12 = t134;

    // 0x1422b4de7: sub r13, r12
    r13 = t135;

    // 0x1422b4df2: imul r13, r8
    r13 = v6433;

    // 0x1422b4df6: or rcx, rsi
    rcx = t136;

    // 0x1422b4df9: sete bl
    rbx = t137;

    // 0x1422b4dfc: and bl, r9b
    rbx = t138;

    // 0x1422b4e09: mov r8, rax
    r8 = v6214;

    // 0x1422b4e0c: xor r8, rsi
    r8 = t139;

    // 0x1422b4e0f: imul r8, rsi
    r8 = t140;

    // 0x1422b4e13: mov rcx, r8
    rcx = v6485;

    // 0x1422b4e16: shr rcx, 0x3c
    rcx = t141;

    // 0x1422b4e1a: mov r10, r8
    r10 = v6485;

    // 0x1422b4e1d: shr r10, 0x20
    r10 = t142;

    // 0x1422b4e21: shr r10, cl
    r10 = t143;

    // 0x1422b4e24: xor r10, r8
    r10 = t144;

    // 0x1422b4e27: imul r10, rsi
    r10 = t145;

    // 0x1422b4e2b: xor r10, rdi
    r10 = t146;

    // 0x1422b4e40: sete sil
    rsi = t147;

    // 0x1422b4e44: movzx ecx, bl
    rcx = t148;

    // 0x1422b4e47: and esi, ecx
    rsi = t149;

    // 0x1422b4e49: mov r10, rsi
    r10 = v6551;

    // 0x1422b4e5d: mov r8, rax
    r8 = v6214;

    // 0x1422b4e60: xor r8, rsi
    r8 = t150;

    // 0x1422b4e63: imul r8, rsi
    r8 = t151;

    // 0x1422b4e67: mov rcx, r8
    rcx = v6582;

    // 0x1422b4e6a: shr rcx, 0x3c
    rcx = t152;

    // 0x1422b4e6e: mov rax, r8
    rax = v6582;

    // 0x1422b4e71: shr rax, 0x20
    rax = t153;

    // 0x1422b4e75: shr rax, cl
    rax = t154;

    // 0x1422b4e78: xor rax, r8
    rax = t155;

    // 0x1422b4e7b: imul rax, rsi
    rax = t156;

    // 0x1422b4e7f: xor rax, rdi
    rax = t157;

    // 0x1422b4e86: mov rcx, rax
    rcx = v6622;

    // 0x1422b4e89: sub rcx, r12
    rcx = t158;

    // 0x1422b4e8c: sub rcx, r13
    rcx = t159;

    // 0x1422b4e99: add r11, rcx
    r11 = t160;

    // 0x1422b4ea6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3712;

    // 0x1422b4ead: mov r14, rdi
    r14 = v6670;

    // 0x1422b4eb0: xor r14, rbx
    r14 = v6668;

    // 0x1422b4eb7: mov rcx, r14
    rcx = v6681;

    // 0x1422b4ebe: mov rsi, r14
    rsi = v6681;

    // 0x1422b4ec8: imul r11, r10
    r11 = t161;

    // 0x1422b4ecc: lea rax, [r11 + r13]
    rax = t162;

    // 0x1422b4ede: sub r10, r12
    r10 = t163;

    // 0x1422b4ee1: sub r10, rax
    r10 = t164;

    // 0x1422b4ef5: mov r15, rdi
    r15 = v6670;

    // 0x1422b4ef8: xor r15, r14
    r15 = v6756;

    // 0x1422b4eff: mov rcx, r15
    rcx = v6767;

    // 0x1422b4f06: mov rbx, r15
    rbx = v6767;

    // 0x1422b4f31: mov rax, rdi
    rax = v6670;

    // 0x1422b4f34: xor rax, rsi
    rax = v6823;

    // 0x1422b4f3b: mov rcx, rax
    rcx = v6834;

    // 0x1422b4f42: mov r15, rax
    r15 = v6834;

    // 0x1422b4f63: mov r9, qword ptr [rbp - 0x28]
    r9 = v2833;

    // 0x1422b4f6a: mov r15, qword ptr [rbp - 0x10]
    r15 = v3629;

    // 0x1422b4f78: imul r10, rcx
    r10 = v6737;

    // 0x1422b4f90: mov r14, rdi
    r14 = v6670;

    // 0x1422b4f93: xor r14, rax
    r14 = v6936;

    // 0x1422b4f9a: mov rcx, r14
    rcx = v6947;

    // 0x1422b4fa1: mov r15, r14
    r15 = v6947;

    // 0x1422b4fd3: xor rdi, rax
    rdi = v7013;

    // 0x1422b4fda: mov rcx, rdi
    rcx = v7022;

    // 0x1422b4fe1: mov r15, rdi
    r15 = v7022;

    // 0x1422b5003: sub r15, r12
    r15 = t165;

    // 0x1422b5006: sub r15, r13
    r15 = t166;

    // 0x1422b5009: sub r15, r11
    r15 = t167;

    // 0x1422b500c: sub r15, r10
    r15 = t168;

    // 0x1422b5019: add rax, r15
    rax = t169;

    // 0x1422b501c: add rdx, qword ptr [rbp - 0x20]
    rdx = t170;

    // 0x1422b5020: add rdx, qword ptr [rbp - 0x78]
    rdx = t171;

    // 0x1422b5024: add rdx, qword ptr [rbp - 0x70]
    rdx = t172;

    // 0x1422b5028: add rdx, r10
    rdx = t173;

    // 0x1422b5035: add rcx, rdx
    rcx = t174;

    // 0x1422b503c: add rcx, rax
    rcx = v7165;

    // 0x1422b50c3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v2805;

    // 0x1422b50ca: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v3712;

    // 0x1422b50d1: sub rsi, rdi
    rsi = v7325;

    // 0x1422b50d4: sub rcx, rdi
    rcx = v7198;

    // 0x1422b50df: mov rbx, qword ptr [rbp - 8]
    rbx = v6087;

    // 0x1422b50e3: or r8, rbx
    r8 = v7354;

    // 0x1422b50e6: mov rdx, rsi
    rdx = v7329;

    // 0x1422b50e9: imul rdx, r8
    rdx = t175;

    // 0x1422b50ed: sub rcx, rdx
    rcx = t176;

    // 0x1422b50fa: add rdi, rcx
    rdi = t177;

    // 0x1422b50fd: mov r11, qword ptr [rbp - 0x40]
    r11 = v6441;

    // 0x1422b5101: imul rdi, r11
    rdi = v7379;

    // 0x1422b5105: add rdi, rdx
    rdi = t178;

    // 0x1422b5108: sub rsi, rdi
    rsi = t179;

    // 0x1422b510b: mov r9, qword ptr [rbp - 0x118]
    r9 = v6551;

    // 0x1422b5112: imul rsi, r9
    rsi = t180;

    // 0x1422b5116: add rsi, rdi
    rsi = t181;

    // 0x1422b5126: mov rax, qword ptr [rbp - 0xa0]
    rax = v3087;

    // 0x1422b512d: sub rax, qword ptr [rbp - 0x98]
    rax = t182;

    // 0x1422b513e: add r10, rax
    r10 = t183;

    // 0x1422b5141: mov r15d, dword ptr [rbp - 0x18]
    r15 = t184;

    // 0x1422b5156: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v2818;

    // 0x1422b515d: imul rdi, rdx
    rdi = t185;

    // 0x1422b5161: add rdi, qword ptr [rbp - 0x60]
    rdi = t186;

    // 0x1422b5165: add rcx, rdi
    rcx = t187;

    // 0x1422b5168: mov r12, qword ptr [rbp - 0x88]
    r12 = v6035;

    // 0x1422b516f: imul rcx, r12
    rcx = v7483;

    // 0x1422b5173: mov r14, r11
    r14 = v7387;

    // 0x1422b5176: mov rax, r11
    rax = v7387;

    // 0x1422b5180: imul r8, r10
    r8 = t188;

    // 0x1422b518b: sub r10, r8
    r10 = t189;

    // 0x1422b5199: mov r11, qword ptr [rbp - 0x50]
    r11 = v4232;

    // 0x1422b519d: add r8, r11
    r8 = t190;

    // 0x1422b51a0: sub r11, r15
    r11 = t191;

    // 0x1422b51a3: imul r11, r12
    r11 = v7586;

    // 0x1422b51b1: imul r13, r12
    r13 = v7598;

    // 0x1422b51bf: imul r12, r15
    r12 = v7604;

    // 0x1422b51d0: imul r15, rbx
    r15 = t192;

    // 0x1422b51d8: sub r12, r15
    r12 = t193;

    // 0x1422b51e5: add rbx, r12
    rbx = t194;

    // 0x1422b51e8: imul rbx, rax
    rbx = v7645;

    // 0x1422b51f0: sub r12, rbx
    r12 = t195;

    // 0x1422b51fd: add rbx, r12
    rbx = t196;

    // 0x1422b5200: mov r15, r9
    r15 = v7409;

    // 0x1422b5203: imul rbx, r9
    rbx = t197;

    // 0x1422b520b: sub r12, rbx
    r12 = t198;

    // 0x1422b5218: add rbx, r12
    rbx = t199;

    // 0x1422b521b: mov r9, qword ptr [rbp - 0x80]
    r9 = v6903;

    // 0x1422b521f: imul rbx, r9
    rbx = v7713;

    // 0x1422b522a: sub r12, rbx
    r12 = t200;

    // 0x1422b5237: add rbx, r12
    rbx = t201;

    // 0x1422b523a: mov r12, rbx
    r12 = v7748;

    // 0x1422b523d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v7053;

    // 0x1422b524f: or rbx, r9
    rbx = v7721;

    // 0x1422b5252: mov r12, qword ptr [rbp - 0x38]
    r12 = v6622;

    // 0x1422b5256: add r12, qword ptr [rbp - 0x58]
    r12 = t202;

    // 0x1422b525a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3712;

    // 0x1422b5261: sub r12, r10
    r12 = v7784;

    // 0x1422b526e: add r9, r12
    r9 = t203;

    // 0x1422b5271: imul r9, r15
    r9 = t204;

    // 0x1422b5275: add r9, r10
    r9 = v7812;

    // 0x1422b527c: lea r9, [rsi + r10]
    r9 = v7415;

    // 0x1422b5280: neg rsi
    rsi = t205;

    // 0x1422b5283: imul rsi, rbx
    rsi = v7837;

    // 0x1422b5287: add rsi, r9
    rsi = t206;

    // 0x1422b528a: mov rax, qword ptr [rbp - 0xc8]
    rax = v2673;

    // 0x1422b5291: mov r12, qword ptr [rbp - 0x10]
    r12 = v7177;

    // 0x1422b52a6: mov rax, qword ptr [rbp - 0xe0]
    rax = v2818;

    // 0x1422b52ad: imul r9, rax
    r9 = t207;

    // 0x1422b52b4: imul rdx, rax
    rdx = t208;

    // 0x1422b52b8: add r9, rcx
    r9 = t209;

    // 0x1422b52bb: sub rdx, rcx
    rdx = t210;

    // 0x1422b52be: sub rdi, rcx
    rdi = t211;

    // 0x1422b52c1: mov rcx, rdx
    rcx = v7910;

    // 0x1422b52c4: mov r10, qword ptr [rbp - 8]
    r10 = v6087;

    // 0x1422b52c8: imul rcx, r10
    rcx = t212;

    // 0x1422b52cc: mov rax, qword ptr [rbp - 0x78]
    rax = v7216;

    // 0x1422b52d0: add rax, rdi
    rax = t213;

    // 0x1422b52d3: sub rax, rcx
    rax = t214;

    // 0x1422b52d6: mov rsi, rax
    rsi = v7944;

    // 0x1422b52e3: add rax, rsi
    rax = t215;

    // 0x1422b52e6: mov r12, qword ptr [rbp - 0x40]
    r12 = v6441;

    // 0x1422b52ea: imul rax, r12
    rax = v7956;

    // 0x1422b52ee: lea rsi, [rcx + rax]
    rsi = t216;

    // 0x1422b52f2: add r9, rsi
    r9 = t217;

    // 0x1422b52f5: sub rdx, rsi
    rdx = t218;

    // 0x1422b52f8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7236;

    // 0x1422b52fc: add rsi, rdi
    rsi = t219;

    // 0x1422b52ff: sub rsi, rcx
    rsi = t220;

    // 0x1422b5302: sub rsi, rax
    rsi = t221;

    // 0x1422b5305: imul rdx, r15
    rdx = t222;

    // 0x1422b5309: add r9, rdx
    r9 = t223;

    // 0x1422b530c: sub rsi, rdx
    rsi = t224;

    // 0x1422b5319: add rax, rsi
    rax = t225;

    // 0x1422b531c: imul rax, rbx
    rax = v8036;

    // 0x1422b5320: add rax, r9
    rax = t226;

    // 0x1422b5323: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2673;

    // 0x1422b532e: mov rax, qword ptr [rbp - 0x140]
    rax = v2957;

    // 0x1422b5335: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3420;

    // 0x1422b533f: or r14, r10
    r14 = t227;

    // 0x1422b5342: or r14, r15
    r14 = t228;

    // 0x1422b5345: mov r10, r15
    r10 = v7686;

    // 0x1422b5348: or r14, rbx
    r14 = t229;

    // 0x1422b534b: imul rax, r14
    rax = t230;

    // 0x1422b534f: add rax, rcx
    rax = t231;

    // 0x1422b5356: mov rax, qword ptr [rbp - 0x148]
    rax = v2970;

    // 0x1422b535d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3484;

    // 0x1422b5364: sub rax, rcx
    rax = t232;

    // 0x1422b5367: imul rax, r14
    rax = t233;

    // 0x1422b536b: add rax, rcx
    rax = t234;

    // 0x1422b5372: mov rax, qword ptr [rbp - 0xc0]
    rax = v2983;

    // 0x1422b5379: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3356;

    // 0x1422b5380: sub rax, rcx
    rax = t235;

    // 0x1422b5383: imul rax, r14
    rax = t236;

    // 0x1422b5387: add rax, rcx
    rax = t237;

    // 0x1422b5391: mov r15, rdi
    r15 = v8056;

    // 0x1422b5394: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3009;

    // 0x1422b539b: mov r9, qword ptr [rbp - 0x108]
    r9 = v7256;

    // 0x1422b53a2: sub rdx, r9
    rdx = t238;

    // 0x1422b53af: add rdx, rsi
    rdx = t239;

    // 0x1422b53b2: mov rax, qword ptr [rbp - 0x18]
    rax = v7356;

    // 0x1422b53b6: imul rax, rdx
    rax = t240;

    // 0x1422b53ba: add r9, rax
    r9 = t241;

    // 0x1422b53bd: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3061;

    // 0x1422b53c4: mov rcx, rdi
    rcx = v8235;

    // 0x1422b53c7: sub rcx, r9
    rcx = t242;

    // 0x1422b53ca: add rcx, rsi
    rcx = t243;

    // 0x1422b53cd: imul rcx, r12
    rcx = v8247;

    // 0x1422b53d1: mov rsi, r12
    rsi = v7964;

    // 0x1422b53d4: sub rdx, rcx
    rdx = t244;

    // 0x1422b53d7: sub rdx, rax
    rdx = t245;

    // 0x1422b53da: imul rdx, r10
    rdx = t246;

    // 0x1422b53de: mov rax, qword ptr [rbp - 0x100]
    rax = v7276;

    // 0x1422b53e5: sub rax, r9
    rax = t247;

    // 0x1422b53e8: sub rax, rcx
    rax = t248;

    // 0x1422b53eb: sub rax, rdx
    rax = t249;

    // 0x1422b53ee: mov r12, rax
    r12 = v8299;

    // 0x1422b53fb: add rax, r12
    rax = t250;

    // 0x1422b53fe: add rcx, r9
    rcx = t251;

    // 0x1422b5401: add rcx, rdx
    rcx = t252;

    // 0x1422b540e: add rdx, rcx
    rdx = t253;

    // 0x1422b5411: imul rax, rbx
    rax = v8311;

    // 0x1422b5415: add rdx, rax
    rdx = t254;

    // 0x1422b541f: add r11, qword ptr [rbp - 0x98]
    r11 = t255;

    // 0x1422b5426: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3022;

    // 0x1422b542d: sub rcx, r11
    rcx = t256;

    // 0x1422b5430: mov rax, qword ptr [rbp - 8]
    rax = v6087;

    // 0x1422b5434: imul rax, rcx
    rax = t257;

    // 0x1422b5438: add r11, rax
    r11 = t258;

    // 0x1422b543b: mov r9, qword ptr [rbp - 0x90]
    r9 = v5241;

    // 0x1422b5442: sub r9, r11
    r9 = t259;

    // 0x1422b5445: imul r9, rsi
    r9 = v8402;

    // 0x1422b5449: add rax, r9
    rax = t260;

    // 0x1422b544c: sub rcx, rax
    rcx = t261;

    // 0x1422b544f: imul rcx, r10
    rcx = t262;

    // 0x1422b5453: mov rax, qword ptr [rbp - 0x120]
    rax = v4154;

    // 0x1422b545a: sub rax, r11
    rax = t263;

    // 0x1422b545d: sub rax, rcx
    rax = t264;

    // 0x1422b5460: sub rax, r9
    rax = t265;

    // 0x1422b5463: mov rdx, rax
    rdx = v8452;

    // 0x1422b5470: add rax, rdx
    rax = t266;

    // 0x1422b5473: add r9, r11
    r9 = t267;

    // 0x1422b5476: add r9, rcx
    r9 = t268;

    // 0x1422b5479: imul rax, rbx
    rax = v8464;

    // 0x1422b547d: add r9, rax
    r9 = t269;

    // 0x1422b5487: mov rax, qword ptr [rbp - 0xe8]
    rax = v3048;

    // 0x1422b548e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3228;

    // 0x1422b5495: sub rax, rcx
    rax = t270;

    // 0x1422b5498: imul rax, r14
    rax = t271;

    // 0x1422b549c: add rax, rcx
    rax = t272;

    // 0x1422b54a6: mov rcx, qword ptr [rbp - 0x170]
    rcx = v3164;

    // 0x1422b54ad: sub rdi, rcx
    rdi = t273;

    // 0x1422b54b0: imul rdi, r14
    rdi = t274;

    // 0x1422b54b4: add rdi, rcx
    rdi = t275;

    // 0x1422b54be: mov rax, qword ptr [rbp - 0xb8]
    rax = v3074;

    // 0x1422b54c5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3292;

    // 0x1422b54cc: sub rax, rcx
    rax = t276;

    // 0x1422b54cf: imul rax, r14
    rax = t277;

    // 0x1422b54d3: add rax, rcx
    rax = t278;

    // 0x1422b54dd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = t279;

    // 0x1422b54e4: imul rcx, rsi
    rcx = v8614;

    // 0x1422b54e8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v7540;

    // 0x1422b54ef: sub rsi, rcx
    rsi = t280;

    // 0x1422b54f2: imul rsi, r10
    rsi = t281;

    // 0x1422b54f6: mov rax, qword ptr [rbp - 0x30]
    rax = t282;

    // 0x1422b54fa: sub rax, rcx
    rax = t283;

    // 0x1422b54fd: sub rax, rsi
    rax = t284;

    // 0x1422b5500: imul rax, rbx
    rax = v8644;

    // 0x1422b5504: add r8, rcx
    r8 = t285;

    // 0x1422b5507: add r8, rsi
    r8 = t286;

    // 0x1422b550a: add r8, rax
    r8 = t287;

    // 0x1422b5514: mov rax, qword ptr [rbp - 0x58]
    rax = v7816;

    // 0x1422b5541: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2996;

    // 0x1422b5548: add rax, qword ptr [rbp - 0x20]
    rax = t288;

    // 0x1422b5556: add r13, qword ptr [rbp - 0x28]
    r13 = t289;

    // 0x1422b555a: add r13, qword ptr [rbp - 0x50]
    r13 = t290;

    // 0x1422b555e: add r13, qword ptr [rbp - 0x48]
    r13 = t291;

    // 0x1422b5562: add r13, qword ptr [rbp - 0xa8]
    r13 = t292;

    // 0x1422b5569: add r13, qword ptr [rbp - 0xa0]
    r13 = v8788;

    // 0x1422b557a: add rax, r13
    rax = t293;

    // 0x1422b557d: add rax, qword ptr [rbp - 0x10]
    rax = t294;

    // 0x1422b5581: mov r12, r15
    r12 = v8197;

    // 0x1422b558b: pop rbp
    rbp = v2057;

    // 0x14044c6f0: mov rsp, r12
    rsp = v8822;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7849;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8048;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8108;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8143;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8178;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8349;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8492;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8527;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8560;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8595;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8672;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v8880;

    // 0x1401c07ec: mov rsi, r8
    rsi = v8856;

    // 0x1401c07f4: mov r15, rcx
    r15 = v8850;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t43;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v3945;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v9051;

    // 0x1401c0827: imul r8, rdx
    r8 = t295;

    // 0x1401c082b: mov r13, r8
    r13 = v9061;

    // 0x1401c082e: shr r13, 0x20
    r13 = t296;

    // 0x1401c0832: mov rcx, r8
    rcx = v9061;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t297;

    // 0x1401c0839: shr r13, cl
    r13 = t298;

    // 0x1401c083c: xor r13, r8
    r13 = t299;

    // 0x1401c083f: imul r13, rdx
    r13 = t300;

    // 0x1401c0843: xor r13, rbx
    r13 = t301;

    // 0x1401c0850: imul rcx, r13
    rcx = t302;

    // 0x1401c085e: xor r14, rcx
    r14 = t303;

    // 0x1401c0861: imul r14, rax
    r14 = t304;

    // 0x1401c086f: imul rax, r13
    rax = t305;

    // 0x1401c087a: neg rax
    rax = t306;

    // 0x1401c088b: imul rax, r13
    rax = t307;

    // 0x1401c0896: neg rax
    rax = t308;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t309;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t310;

    // 0x1401c08b8: xor rbp, rax
    rbp = t311;

    // 0x1401c08bb: mov r9, rcx
    r9 = v9143;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t312;

    // 0x1401c08d0: sub rax, r12
    rax = t313;

    // 0x1401c08d3: mov r8, rbp
    r8 = v9178;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t314;
    *(uint8_t*)0x7fff001fee4e = t315;
    *(uint8_t*)0x7fff001fee4d = t316;
    *(uint8_t*)0x7fff001fee4c = t317;
    *(uint8_t*)0x7fff001fee4b = t318;
    *(uint8_t*)0x7fff001fee4a = t319;
    *(uint8_t*)0x7fff001fee49 = t320;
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
    *(uint8_t*)0x7fff001fee77 = t321;
    *(uint8_t*)0x7fff001fee76 = t322;
    *(uint8_t*)0x7fff001fee75 = t323;
    *(uint8_t*)0x7fff001fee74 = t324;
    *(uint8_t*)0x7fff001fee73 = t325;
    *(uint8_t*)0x7fff001fee72 = t326;
    *(uint8_t*)0x7fff001fee71 = t327;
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
    *(uint8_t*)0x7fff001fee97 = t328;
    *(uint8_t*)0x7fff001fee96 = t329;
    *(uint8_t*)0x7fff001fee95 = t330;
    *(uint8_t*)0x7fff001fee94 = t331;
    *(uint8_t*)0x7fff001fee93 = t332;
    *(uint8_t*)0x7fff001fee92 = t333;
    *(uint8_t*)0x7fff001fee91 = t334;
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
    *(uint8_t*)0x7fff001feecf = t335;
    *(uint8_t*)0x7fff001feece = t336;
    *(uint8_t*)0x7fff001feecd = t337;
    *(uint8_t*)0x7fff001feecc = t338;
    *(uint8_t*)0x7fff001feecb = t339;
    *(uint8_t*)0x7fff001feeca = t340;
    *(uint8_t*)0x7fff001feec9 = t341;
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
    *(uint8_t*)0x7fff001fee27 = t342;
    *(uint8_t*)0x7fff001fee26 = t343;
    *(uint8_t*)0x7fff001fee25 = t344;
    *(uint8_t*)0x7fff001fee24 = t345;
    *(uint8_t*)0x7fff001fee23 = t346;
    *(uint8_t*)0x7fff001fee22 = t347;
    *(uint8_t*)0x7fff001fee21 = t348;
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
    *(uint8_t*)0x7fff001fef2f = t349;
    *(uint8_t*)0x7fff001fef2e = t350;
    *(uint8_t*)0x7fff001fef2d = t351;
    *(uint8_t*)0x7fff001fef2c = t352;
    *(uint8_t*)0x7fff001fef2b = t353;
    *(uint8_t*)0x7fff001fef2a = t354;
    *(uint8_t*)0x7fff001fef29 = t355;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t356;
    *(uint8_t*)0x7fff001fef3e = t357;
    *(uint8_t*)0x7fff001fef3d = t358;
    *(uint8_t*)0x7fff001fef3c = t359;
    *(uint8_t*)0x7fff001fef3b = t360;
    *(uint8_t*)0x7fff001fef3a = t361;
    *(uint8_t*)0x7fff001fef39 = t362;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t363;
    *(uint8_t*)0x7fff001fef46 = t364;
    *(uint8_t*)0x7fff001fef45 = t365;
    *(uint8_t*)0x7fff001fef44 = t366;
    *(uint8_t*)0x7fff001fef43 = t367;
    *(uint8_t*)0x7fff001fef42 = t368;
    *(uint8_t*)0x7fff001fef41 = t369;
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
    *(uint8_t*)0x7fff001fef67 = t370;
    *(uint8_t*)0x7fff001fef66 = t371;
    *(uint8_t*)0x7fff001fef65 = t372;
    *(uint8_t*)0x7fff001fef64 = t373;
    *(uint8_t*)0x7fff001fef63 = t374;
    *(uint8_t*)0x7fff001fef62 = t375;
    *(uint8_t*)0x7fff001fef61 = t376;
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
    *(uint8_t*)0x7fff001fef97 = t377;
    *(uint8_t*)0x7fff001fef96 = t378;
    *(uint8_t*)0x7fff001fef95 = t379;
    *(uint8_t*)0x7fff001fef94 = t380;
    *(uint8_t*)0x7fff001fef93 = t381;
    *(uint8_t*)0x7fff001fef92 = t382;
    *(uint8_t*)0x7fff001fef91 = t383;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t384;
    *(uint8_t*)0x7fff001fef9e = t385;
    *(uint8_t*)0x7fff001fef9d = t386;
    *(uint8_t*)0x7fff001fef9c = t387;
    *(uint8_t*)0x7fff001fef9b = t388;
    *(uint8_t*)0x7fff001fef9a = t389;
    *(uint8_t*)0x7fff001fef99 = t390;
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
    *(uint8_t*)0x7fff001fefb7 = t391;
    *(uint8_t*)0x7fff001fefb6 = t392;
    *(uint8_t*)0x7fff001fefb5 = t393;
    *(uint8_t*)0x7fff001fefb4 = t394;
    *(uint8_t*)0x7fff001fefb3 = t395;
    *(uint8_t*)0x7fff001fefb2 = t396;
    *(uint8_t*)0x7fff001fefb1 = t397;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x140419522: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14278db03: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14278db14: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422b4167: push rbp
    *(uint8_t*)0x7fff001fee37 = t370;
    *(uint8_t*)0x7fff001fee36 = t371;
    *(uint8_t*)0x7fff001fee35 = t372;
    *(uint8_t*)0x7fff001fee34 = t373;
    *(uint8_t*)0x7fff001fee33 = t374;
    *(uint8_t*)0x7fff001fee32 = t375;
    *(uint8_t*)0x7fff001fee31 = t376;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422b4176: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1422b417f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1422b418b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t405;
    *(uint8_t*)0x7fff001fed56 = t406;
    *(uint8_t*)0x7fff001fed55 = t407;
    *(uint8_t*)0x7fff001fed54 = t408;
    *(uint8_t*)0x7fff001fed53 = t409;
    *(uint8_t*)0x7fff001fed52 = t410;
    *(uint8_t*)0x7fff001fed51 = t411;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x1422b41b9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa4fde6f01639bdcf;

    // 0x1422b41cd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa4fde6f01639bdd0;

    // 0x1422b4212: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1422b421e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v2957;

    // 0x1422b422a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t412;
    *(uint8_t*)0x7fff001fecee = t413;
    *(uint8_t*)0x7fff001feced = t414;
    *(uint8_t*)0x7fff001fecec = t415;
    *(uint8_t*)0x7fff001feceb = t416;
    *(uint8_t*)0x7fff001fecea = t417;
    *(uint8_t*)0x7fff001fece9 = t418;
    *(uint64_t*)0x7fff001fece8 = v2970;

    // 0x1422b4239: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t419;
    *(uint8_t*)0x7fff001fed76 = t420;
    *(uint8_t*)0x7fff001fed75 = t421;
    *(uint8_t*)0x7fff001fed74 = t422;
    *(uint8_t*)0x7fff001fed73 = t423;
    *(uint8_t*)0x7fff001fed72 = t424;
    *(uint8_t*)0x7fff001fed71 = t425;
    *(uint64_t*)0x7fff001fed70 = v2983;

    // 0x1422b4248: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2996;

    // 0x1422b4254: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t426;
    *(uint8_t*)0x7fff001fecde = t427;
    *(uint8_t*)0x7fff001fecdd = t428;
    *(uint8_t*)0x7fff001fecdc = t429;
    *(uint8_t*)0x7fff001fecdb = t430;
    *(uint8_t*)0x7fff001fecda = t431;
    *(uint8_t*)0x7fff001fecd9 = t432;
    *(uint64_t*)0x7fff001fecd8 = v3009;

    // 0x1422b4263: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3022;

    // 0x1422b4272: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t433;
    *(uint8_t*)0x7fff001fee06 = t434;
    *(uint8_t*)0x7fff001fee05 = t435;
    *(uint8_t*)0x7fff001fee04 = t436;
    *(uint8_t*)0x7fff001fee03 = t437;
    *(uint8_t*)0x7fff001fee02 = t438;
    *(uint8_t*)0x7fff001fee01 = t439;
    *(uint64_t*)0x7fff001fee00 = v3035;

    // 0x1422b427e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t440;
    *(uint8_t*)0x7fff001fed4e = t441;
    *(uint8_t*)0x7fff001fed4d = t442;
    *(uint8_t*)0x7fff001fed4c = t443;
    *(uint8_t*)0x7fff001fed4b = t444;
    *(uint8_t*)0x7fff001fed4a = t445;
    *(uint8_t*)0x7fff001fed49 = t446;
    *(uint64_t*)0x7fff001fed48 = v3048;

    // 0x1422b428d: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t447;
    *(uint8_t*)0x7fff001fecd6 = t448;
    *(uint8_t*)0x7fff001fecd5 = t449;
    *(uint8_t*)0x7fff001fecd4 = t450;
    *(uint8_t*)0x7fff001fecd3 = t451;
    *(uint8_t*)0x7fff001fecd2 = t452;
    *(uint8_t*)0x7fff001fecd1 = t453;
    *(uint64_t*)0x7fff001fecd0 = v3061;

    // 0x1422b429c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t454;
    *(uint8_t*)0x7fff001fed7e = t455;
    *(uint8_t*)0x7fff001fed7d = t456;
    *(uint8_t*)0x7fff001fed7c = t457;
    *(uint8_t*)0x7fff001fed7b = t458;
    *(uint8_t*)0x7fff001fed7a = t459;
    *(uint8_t*)0x7fff001fed79 = t460;
    *(uint64_t*)0x7fff001fed78 = v3074;

    // 0x1422b42ab: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t461;
    *(uint8_t*)0x7fff001fed96 = t462;
    *(uint8_t*)0x7fff001fed95 = t463;
    *(uint8_t*)0x7fff001fed94 = t464;
    *(uint8_t*)0x7fff001fed93 = t465;
    *(uint8_t*)0x7fff001fed92 = t466;
    *(uint8_t*)0x7fff001fed91 = t467;
    *(uint64_t*)0x7fff001fed90 = v3087;

    // 0x1422b42bc: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fedcf = 0x3b;
    *(uint8_t*)0x7fff001fedce = 0x46;
    *(uint8_t*)0x7fff001fedcd = 0x3e;
    *(uint8_t*)0x7fff001fedcc = 0x12;
    *(uint8_t*)0x7fff001fedcb = 0x7c;
    *(uint8_t*)0x7fff001fedca = 0xac;
    *(uint8_t*)0x7fff001fedc9 = 0x6a;
    *(uint64_t*)0x7fff001fedc8 = v2938;

    // 0x1422b42f8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0x3b;
    *(uint8_t*)0x7fff001fecc6 = 0x46;
    *(uint8_t*)0x7fff001fecc5 = 0x3e;
    *(uint8_t*)0x7fff001fecc4 = 0x12;
    *(uint8_t*)0x7fff001fecc3 = 0x7c;
    *(uint8_t*)0x7fff001fecc2 = 0xac;
    *(uint8_t*)0x7fff001fecc1 = 0x6a;
    *(uint64_t*)0x7fff001fecc0 = v3164;

    // 0x1422b4337: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x3b;
    *(uint8_t*)0x7fff001fecce = 0x46;
    *(uint8_t*)0x7fff001feccd = 0x3e;
    *(uint8_t*)0x7fff001feccc = 0x12;
    *(uint8_t*)0x7fff001feccb = 0x7c;
    *(uint8_t*)0x7fff001fecca = 0xac;
    *(uint8_t*)0x7fff001fecc9 = 0x6a;
    *(uint64_t*)0x7fff001fecc8 = v3228;

    // 0x1422b4376: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x3b;
    *(uint8_t*)0x7fff001fece6 = 0x46;
    *(uint8_t*)0x7fff001fece5 = 0x3e;
    *(uint8_t*)0x7fff001fece4 = 0x12;
    *(uint8_t*)0x7fff001fece3 = 0x7c;
    *(uint8_t*)0x7fff001fece2 = 0xac;
    *(uint8_t*)0x7fff001fece1 = 0x6a;
    *(uint64_t*)0x7fff001fece0 = v3292;

    // 0x1422b43b5: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x3b;
    *(uint8_t*)0x7fff001fecfe = 0x46;
    *(uint8_t*)0x7fff001fecfd = 0x3e;
    *(uint8_t*)0x7fff001fecfc = 0x12;
    *(uint8_t*)0x7fff001fecfb = 0x7c;
    *(uint8_t*)0x7fff001fecfa = 0xac;
    *(uint8_t*)0x7fff001fecf9 = 0x6a;
    *(uint64_t*)0x7fff001fecf8 = v3356;

    // 0x1422b43f4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x3b;
    *(uint8_t*)0x7fff001fed06 = 0x46;
    *(uint8_t*)0x7fff001fed05 = 0x3e;
    *(uint8_t*)0x7fff001fed04 = 0x12;
    *(uint8_t*)0x7fff001fed03 = 0x7c;
    *(uint8_t*)0x7fff001fed02 = 0xac;
    *(uint8_t*)0x7fff001fed01 = 0x6a;
    *(uint64_t*)0x7fff001fed00 = v3420;

    // 0x1422b4433: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x3b;
    *(uint8_t*)0x7fff001fed0e = 0x46;
    *(uint8_t*)0x7fff001fed0d = 0x3e;
    *(uint8_t*)0x7fff001fed0c = 0x12;
    *(uint8_t*)0x7fff001fed0b = 0x7c;
    *(uint8_t*)0x7fff001fed0a = 0xac;
    *(uint8_t*)0x7fff001fed09 = 0x6a;
    *(uint64_t*)0x7fff001fed08 = v3484;

    // 0x1422b447b: cmp r15, r8
    *(bytes<0>*)<sym> = 0x6ead330c941060bd;

    // 0x1422b448d: cmp r15, r8
    *(bytes<0>*)<sym> = 0x6ead330c941060be;

    // 0x1422b44ba: cmp r15, r11
    *(bytes<0>*)<sym> = 0x4615b5da908c542;

    // 0x1422b4501: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3712;

    // 0x1422b454c: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2875;

    // 0x1422b45d2: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x7fff001ff03f = t468;
    *(uint8_t*)0x7fff001ff03e = t469;
    *(uint8_t*)0x7fff001ff03d = t470;
    *(uint8_t*)0x7fff001ff03c = t471;
    *(uint8_t*)0x7fff001ff03b = t472;
    *(uint8_t*)0x7fff001ff03a = t473;
    *(uint8_t*)0x7fff001ff039 = t474;
    *(uint64_t*)0x7fff001ff038 = v3945;

    // 0x1422b4634: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3847;

    // 0x1422b468c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xc4;
    *(uint8_t*)0x7fff001fed16 = 0x7f;
    *(uint8_t*)0x7fff001fed15 = 0x67;
    *(uint8_t*)0x7fff001fed14 = 0x58;
    *(uint8_t*)0x7fff001fed13 = 0x2c;
    *(uint8_t*)0x7fff001fed12 = 0xb4;
    *(uint8_t*)0x7fff001fed11 = 0x57;
    *(uint64_t*)0x7fff001fed10 = v4154;

    // 0x1422b46a3: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4182;

    // 0x1422b46b1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3629;

    // 0x1422b46c6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4232;

    // 0x1422b46ca: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v4140;

    // 0x1422b46db: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v4270;

    // 0x1422b477c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v4456;

    // 0x1422b47a0: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v4494;

    // 0x1422b47f5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4604;

    // 0x1422b4858: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4720;

    // 0x1422b486f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4749;

    // 0x1422b48b2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4823;

    // 0x1422b4925: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x1422b4932: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4997;

    // 0x1422b493d: sub r14d, edx
    *(bytes<0>*)<sym> = t475;

    // 0x1422b4940: add r14d, 0x56d1c8d
    *(bytes<0>*)<sym> = t476;

    // 0x1422b4953: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5041;

    // 0x1422b497d: cmp qword ptr [rbp - 0x18], r8
    *(bytes<0>*)<sym> = v4823;

    // 0x1422b4984: mov qword ptr [rdi + rbx], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v4541;

    // 0x1422b4988: cmp r10, r8
    *(bytes<0>*)<sym> = v4865;

    // 0x1422b4997: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422b49b2: cmp r12, r13
    *(bytes<0>*)<sym> = v5074;

    // 0x1422b49c9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = 0xb4;
    *(uint8_t*)0x7fff001feda6 = 0x94;
    *(uint8_t*)0x7fff001feda5 = 0x32;
    *(uint8_t*)0x7fff001feda4 = 0xf6;
    *(uint8_t*)0x7fff001feda3 = 0x9b;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x39;
    *(uint64_t*)0x7fff001feda0 = v5241;

    // 0x1422b4ae1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t477;
    *(uint8_t*)0x7fff001fee1e = t478;
    *(uint8_t*)0x7fff001fee1d = t479;
    *(uint8_t*)0x7fff001fee1c = t480;
    *(uint8_t*)0x7fff001fee1b = t481;
    *(uint8_t*)0x7fff001fee1a = t482;
    *(uint8_t*)0x7fff001fee19 = t483;
    *(uint64_t*)0x7fff001fee18 = v5475;

    // 0x1422b4b34: lea edx, [rcx + r14 - 0x56d1c8d]
    *(bytes<0>*)<sym> = t484;

    // 0x1422b4b72: mov dword ptr [rcx + r14], edx
    *(uint8_t*)0x7fff001ff023 = t485;
    *(uint8_t*)0x7fff001ff022 = t486;
    *(uint8_t*)0x7fff001ff021 = t487;
    *(uint8_t*)0x7fff001ff020 = t488;
    *(uint32_t*)0x7fff001ff020 = v5646;

    // 0x1422b4b81: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v5396;

    // 0x1422b4b9c: cmp r9, rcx
    *(bytes<0>*)<sym> = t489;

    // 0x1422b4ba3: and r12d, eax
    *(bytes<0>*)<sym> = t490;

    // 0x1422b4ca5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6035;

    // 0x1422b4ccf: and ecx, eax
    *(bytes<0>*)<sym> = t491;

    // 0x1422b4cd4: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t492;
    *(uint8_t*)0x7fff001fee2e = t493;
    *(uint8_t*)0x7fff001fee2d = t494;
    *(uint8_t*)0x7fff001fee2c = t495;
    *(uint8_t*)0x7fff001fee2b = t496;
    *(uint8_t*)0x7fff001fee2a = t497;
    *(uint8_t*)0x7fff001fee29 = t498;
    *(uint64_t*)0x7fff001fee28 = v6087;

    // 0x1422b4d0e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t499;
    *(uint8_t*)0x7fff001fee16 = t500;
    *(uint8_t*)0x7fff001fee15 = t501;
    *(uint8_t*)0x7fff001fee14 = t502;
    *(uint8_t*)0x7fff001fee13 = t503;
    *(uint8_t*)0x7fff001fee12 = t504;
    *(uint8_t*)0x7fff001fee11 = t505;
    *(uint64_t*)0x7fff001fee10 = v6167;

    // 0x1422b4dcd: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t506;
    *(uint8_t*)0x7fff001fedbe = t507;
    *(uint8_t*)0x7fff001fedbd = t508;
    *(uint8_t*)0x7fff001fedbc = t509;
    *(uint8_t*)0x7fff001fedbb = t510;
    *(uint8_t*)0x7fff001fedba = t511;
    *(uint8_t*)0x7fff001fedb9 = t512;
    *(uint64_t*)0x7fff001fedb8 = v6397;

    // 0x1422b4dee: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6441;

    // 0x1422b4e38: cmp r10, rcx
    *(bytes<0>*)<sym> = t513;

    // 0x1422b4e44: movzx ecx, bl
    *(bytes<0>*)<sym> = t514;
    *(bytes<0>*)<sym> = t515;

    // 0x1422b4e47: and esi, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1422b4e4c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t517;
    *(uint8_t*)0x7fff001fed1e = t518;
    *(uint8_t*)0x7fff001fed1d = t519;
    *(uint8_t*)0x7fff001fed1c = t520;
    *(uint8_t*)0x7fff001fed1b = t521;
    *(uint8_t*)0x7fff001fed1a = t522;
    *(uint8_t*)0x7fff001fed19 = t523;
    *(uint64_t*)0x7fff001fed18 = v6551;

    // 0x1422b4e82: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t524;
    *(uint8_t*)0x7fff001fedfe = t525;
    *(uint8_t*)0x7fff001fedfd = t526;
    *(uint8_t*)0x7fff001fedfc = t527;
    *(uint8_t*)0x7fff001fedfb = t528;
    *(uint8_t*)0x7fff001fedfa = t529;
    *(uint8_t*)0x7fff001fedf9 = t530;
    *(uint64_t*)0x7fff001fedf8 = v6622;

    // 0x1422b4ed0: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t531;
    *(uint8_t*)0x7fff001fedc6 = t532;
    *(uint8_t*)0x7fff001fedc5 = t533;
    *(uint8_t*)0x7fff001fedc4 = t534;
    *(uint8_t*)0x7fff001fedc3 = t535;
    *(uint8_t*)0x7fff001fedc2 = t536;
    *(uint8_t*)0x7fff001fedc1 = t537;
    *(uint64_t*)0x7fff001fedc0 = v6714;

    // 0x1422b4f74: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v6903;

    // 0x1422b4fc2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaecf62e284c4f65d;

    // 0x1422b4ff2: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7053;

    // 0x1422b503f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t538;
    *(uint8_t*)0x7fff001fee26 = t539;
    *(uint8_t*)0x7fff001fee25 = t540;
    *(uint8_t*)0x7fff001fee24 = t541;
    *(uint8_t*)0x7fff001fee23 = t542;
    *(uint8_t*)0x7fff001fee22 = t543;
    *(uint8_t*)0x7fff001fee21 = t544;
    *(uint64_t*)0x7fff001fee20 = v7177;

    // 0x1422b506a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x26;
    *(uint8_t*)0x7fff001fedbe = 0x97;
    *(uint8_t*)0x7fff001fedbd = 0xdb;
    *(uint8_t*)0x7fff001fedbc = 0xfc;
    *(uint8_t*)0x7fff001fedbb = 0x41;
    *(uint8_t*)0x7fff001fedba = 0xe5;
    *(uint8_t*)0x7fff001fedb9 = 0x69;
    *(uint64_t*)0x7fff001fedb8 = v7216;

    // 0x1422b507b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0xef;
    *(uint8_t*)0x7fff001fedc6 = 0xae;
    *(uint8_t*)0x7fff001fedc5 = 0x72;
    *(uint8_t*)0x7fff001fedc4 = 0xed;
    *(uint8_t*)0x7fff001fedc3 = 0x8c;
    *(uint8_t*)0x7fff001fedc2 = 0x4e;
    *(uint8_t*)0x7fff001fedc1 = 0xf6;
    *(uint64_t*)0x7fff001fedc0 = v7236;

    // 0x1422b508c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x9e;
    *(uint8_t*)0x7fff001fed2e = 0x79;
    *(uint8_t*)0x7fff001fed2d = 0xa5;
    *(uint8_t*)0x7fff001fed2c = 0x64;
    *(uint8_t*)0x7fff001fed2b = 0xf2;
    *(uint8_t*)0x7fff001fed2a = 0x86;
    *(uint8_t*)0x7fff001fed29 = 0x76;
    *(uint64_t*)0x7fff001fed28 = v7256;

    // 0x1422b50a0: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x89;
    *(uint8_t*)0x7fff001fed36 = 0x17;
    *(uint8_t*)0x7fff001fed35 = 0xd2;
    *(uint8_t*)0x7fff001fed34 = 0x2f;
    *(uint8_t*)0x7fff001fed33 = 0xf4;
    *(uint8_t*)0x7fff001fed32 = 0x7f;
    *(uint8_t*)0x7fff001fed31 = 0x72;
    *(uint64_t*)0x7fff001fed30 = v7276;

    // 0x1422b50b4: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x11;
    *(uint8_t*)0x7fff001fed3e = 0x31;
    *(uint8_t*)0x7fff001fed3d = 0x59;
    *(uint8_t*)0x7fff001fed3c = 0x1e;
    *(uint8_t*)0x7fff001fed3b = 0x8a;
    *(uint8_t*)0x7fff001fed3a = 0xc3;
    *(uint8_t*)0x7fff001fed39 = 0xf7;
    *(uint64_t*)0x7fff001fed38 = v7296;

    // 0x1422b5141: mov r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t545;

    // 0x1422b5145: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t546;
    *(uint8_t*)0x7fff001fed9e = t547;
    *(uint8_t*)0x7fff001fed9d = t548;
    *(uint8_t*)0x7fff001fed9c = t549;
    *(uint8_t*)0x7fff001fed9b = t481;
    *(uint8_t*)0x7fff001fed9a = t482;
    *(uint8_t*)0x7fff001fed99 = t483;
    *(uint64_t*)0x7fff001fed98 = v7454;

    // 0x1422b517c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t550;
    *(uint8_t*)0x7fff001fee1e = t551;
    *(uint8_t*)0x7fff001fee1d = t552;
    *(uint8_t*)0x7fff001fee1c = t553;
    *(uint8_t*)0x7fff001fee1b = t496;
    *(uint8_t*)0x7fff001fee1a = t497;
    *(uint8_t*)0x7fff001fee19 = t498;
    *(uint64_t*)0x7fff001fee18 = v7356;

    // 0x1422b5184: sub qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t554;
    *(uint8_t*)0x7fff001fed5e = t555;
    *(uint8_t*)0x7fff001fed5d = t556;
    *(uint8_t*)0x7fff001fed5c = t557;
    *(uint8_t*)0x7fff001fed5b = t558;
    *(uint8_t*)0x7fff001fed5a = t559;
    *(uint8_t*)0x7fff001fed59 = t560;
    *(uint64_t*)0x7fff001fed58 = t279;

    // 0x1422b518e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t561;
    *(uint8_t*)0x7fff001fed46 = t562;
    *(uint8_t*)0x7fff001fed45 = t563;
    *(uint8_t*)0x7fff001fed44 = t564;
    *(uint8_t*)0x7fff001fed43 = t565;
    *(uint8_t*)0x7fff001fed42 = t566;
    *(uint8_t*)0x7fff001fed41 = t567;
    *(uint64_t*)0x7fff001fed40 = v7540;

    // 0x1422b5195: sub qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t568;
    *(uint8_t*)0x7fff001fee06 = t569;
    *(uint8_t*)0x7fff001fee05 = t570;
    *(uint8_t*)0x7fff001fee04 = t571;
    *(uint8_t*)0x7fff001fee03 = t572;
    *(uint8_t*)0x7fff001fee02 = t573;
    *(uint8_t*)0x7fff001fee01 = t574;
    *(uint64_t*)0x7fff001fee00 = t282;

    // 0x1422b51d4: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t575;
    *(uint8_t*)0x7fff001fee0e = t576;
    *(uint8_t*)0x7fff001fee0d = t577;
    *(uint8_t*)0x7fff001fee0c = t578;
    *(uint8_t*)0x7fff001fee0b = t579;
    *(uint8_t*)0x7fff001fee0a = t580;
    *(uint8_t*)0x7fff001fee09 = t581;
    *(uint64_t*)0x7fff001fee08 = v7620;

    // 0x1422b51ec: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t582;
    *(uint8_t*)0x7fff001fede6 = t583;
    *(uint8_t*)0x7fff001fede5 = t584;
    *(uint8_t*)0x7fff001fede4 = t585;
    *(uint8_t*)0x7fff001fede3 = t586;
    *(uint8_t*)0x7fff001fede2 = t587;
    *(uint8_t*)0x7fff001fede1 = t588;
    *(uint64_t*)0x7fff001fede0 = v7653;

    // 0x1422b5207: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = t589;
    *(uint8_t*)0x7fff001fedee = t590;
    *(uint8_t*)0x7fff001feded = t591;
    *(uint8_t*)0x7fff001fedec = t592;
    *(uint8_t*)0x7fff001fedeb = t593;
    *(uint8_t*)0x7fff001fedea = t594;
    *(uint8_t*)0x7fff001fede9 = t595;
    *(uint64_t*)0x7fff001fede8 = v7688;

    // 0x1422b5223: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = t596;
    *(uint8_t*)0x7fff001fed8e = t597;
    *(uint8_t*)0x7fff001fed8d = t598;
    *(uint8_t*)0x7fff001fed8c = t599;
    *(uint8_t*)0x7fff001fed8b = t600;
    *(uint8_t*)0x7fff001fed8a = t601;
    *(uint8_t*)0x7fff001fed89 = t602;
    *(uint64_t*)0x7fff001fed88 = v7723;

    // 0x1422b5248: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7760;

    // 0x1422b5278: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t603;
    *(uint8_t*)0x7fff001fedde = t604;
    *(uint8_t*)0x7fff001feddd = t605;
    *(uint8_t*)0x7fff001feddc = t606;
    *(uint8_t*)0x7fff001feddb = t607;
    *(uint8_t*)0x7fff001fedda = t608;
    *(uint8_t*)0x7fff001fedd9 = t609;
    *(uint64_t*)0x7fff001fedd8 = v7816;

    // 0x1422b5295: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t610;
    *(uint8_t*)0x7fff001fee46 = t611;
    *(uint8_t*)0x7fff001fee45 = t612;
    *(uint8_t*)0x7fff001fee44 = t613;
    *(uint8_t*)0x7fff001fee43 = t614;
    *(uint8_t*)0x7fff001fee42 = t615;
    *(uint8_t*)0x7fff001fee41 = t616;
    *(uint64_t*)0x7fff001fee40 = v7859;

    // 0x1422b5298: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t617;
    *(uint8_t*)0x7fff001fee4e = t618;
    *(uint8_t*)0x7fff001fee4d = t619;
    *(uint8_t*)0x7fff001fee4c = t620;
    *(uint8_t*)0x7fff001fee4b = t621;
    *(uint8_t*)0x7fff001fee4a = t622;
    *(uint8_t*)0x7fff001fee49 = t623;
    *(uint64_t*)0x7fff001fee48 = v7849;

    // 0x1422b532a: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t624;
    *(uint8_t*)0x7fff001fee76 = t625;
    *(uint8_t*)0x7fff001fee75 = t626;
    *(uint8_t*)0x7fff001fee74 = t627;
    *(uint8_t*)0x7fff001fee73 = t628;
    *(uint8_t*)0x7fff001fee72 = t629;
    *(uint8_t*)0x7fff001fee71 = t630;
    *(uint64_t*)0x7fff001fee70 = v8048;

    // 0x1422b5352: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t631;
    *(uint8_t*)0x7fff001fee8e = t632;
    *(uint8_t*)0x7fff001fee8d = t633;
    *(uint8_t*)0x7fff001fee8c = t634;
    *(uint8_t*)0x7fff001fee8b = t635;
    *(uint8_t*)0x7fff001fee8a = t636;
    *(uint8_t*)0x7fff001fee89 = t637;
    *(uint64_t*)0x7fff001fee88 = v8108;

    // 0x1422b536e: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t638;
    *(uint8_t*)0x7fff001fee96 = t639;
    *(uint8_t*)0x7fff001fee95 = t640;
    *(uint8_t*)0x7fff001fee94 = t641;
    *(uint8_t*)0x7fff001fee93 = t642;
    *(uint8_t*)0x7fff001fee92 = t643;
    *(uint8_t*)0x7fff001fee91 = t644;
    *(uint64_t*)0x7fff001fee90 = v8143;

    // 0x1422b538a: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v8178;

    // 0x1422b5418: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t652;
    *(uint8_t*)0x7fff001fef2e = t653;
    *(uint8_t*)0x7fff001fef2d = t654;
    *(uint8_t*)0x7fff001fef2c = t655;
    *(uint8_t*)0x7fff001fef2b = t656;
    *(uint8_t*)0x7fff001fef2a = t657;
    *(uint8_t*)0x7fff001fef29 = t658;
    *(uint64_t*)0x7fff001fef28 = v8349;

    // 0x1422b5480: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t659;
    *(uint8_t*)0x7fff001fef36 = t660;
    *(uint8_t*)0x7fff001fef35 = t661;
    *(uint8_t*)0x7fff001fef34 = t662;
    *(uint8_t*)0x7fff001fef33 = t663;
    *(uint8_t*)0x7fff001fef32 = t664;
    *(uint8_t*)0x7fff001fef31 = t665;
    *(uint64_t*)0x7fff001fef30 = v8492;

    // 0x1422b549f: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t666;
    *(uint8_t*)0x7fff001fef66 = t667;
    *(uint8_t*)0x7fff001fef65 = t668;
    *(uint8_t*)0x7fff001fef64 = t669;
    *(uint8_t*)0x7fff001fef63 = t670;
    *(uint8_t*)0x7fff001fef62 = t671;
    *(uint8_t*)0x7fff001fef61 = t672;
    *(uint64_t*)0x7fff001fef60 = v8527;

    // 0x1422b54b7: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t673;
    *(uint8_t*)0x7fff001fef96 = t674;
    *(uint8_t*)0x7fff001fef95 = t675;
    *(uint8_t*)0x7fff001fef94 = t676;
    *(uint8_t*)0x7fff001fef93 = t677;
    *(uint8_t*)0x7fff001fef92 = t678;
    *(uint8_t*)0x7fff001fef91 = t679;
    *(uint64_t*)0x7fff001fef90 = v8560;

    // 0x1422b54d6: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t680;
    *(uint8_t*)0x7fff001fef9e = t681;
    *(uint8_t*)0x7fff001fef9d = t682;
    *(uint8_t*)0x7fff001fef9c = t683;
    *(uint8_t*)0x7fff001fef9b = t684;
    *(uint8_t*)0x7fff001fef9a = t685;
    *(uint8_t*)0x7fff001fef99 = t686;
    *(uint64_t*)0x7fff001fef98 = v8595;

    // 0x1422b550d: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t687;
    *(uint8_t*)0x7fff001fefb6 = t688;
    *(uint8_t*)0x7fff001fefb5 = t689;
    *(uint8_t*)0x7fff001fefb4 = t690;
    *(uint8_t*)0x7fff001fefb3 = t691;
    *(uint8_t*)0x7fff001fefb2 = t692;
    *(uint8_t*)0x7fff001fefb1 = t693;
    *(uint64_t*)0x7fff001fefb0 = v8672;

    // 0x1422b5518: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t694;
    *(uint8_t*)0x7fff001fefde = t695;
    *(uint8_t*)0x7fff001fefdd = t696;
    *(uint8_t*)0x7fff001fefdc = t697;
    *(uint8_t*)0x7fff001fefdb = t698;
    *(uint8_t*)0x7fff001fefda = t699;
    *(uint8_t*)0x7fff001fefd9 = t700;
    *(uint64_t*)0x7fff001fefd8 = v8691;

    // 0x1422b5530: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8706;

    // 0x1422b554c: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t701;
    *(uint8_t*)0x7fff001fefee = t702;
    *(uint8_t*)0x7fff001fefed = t703;
    *(uint8_t*)0x7fff001fefec = t704;
    *(uint8_t*)0x7fff001fefeb = t705;
    *(uint8_t*)0x7fff001fefea = t706;
    *(uint8_t*)0x7fff001fefe9 = t707;
    *(uint64_t*)0x7fff001fefe8 = v8737;

    // 0x14044c6f3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14044c6f8;

    // 0x14044c700: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0xc7;
    *(uint64_t*)0x7fff001feff8 = 0x14044c704;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t708;
    *(uint8_t*)0x7fff001feff6 = t709;
    *(uint8_t*)0x7fff001feff5 = t710;
    *(uint8_t*)0x7fff001feff4 = t711;
    *(uint8_t*)0x7fff001feff3 = t712;
    *(uint8_t*)0x7fff001feff2 = t713;
    *(uint8_t*)0x7fff001feff1 = t714;
    *(uint64_t*)0x7fff001feff0 = v8886;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t715;
    *(uint8_t*)0x7fff001fefee = t716;
    *(uint8_t*)0x7fff001fefed = t717;
    *(uint8_t*)0x7fff001fefec = t718;
    *(uint8_t*)0x7fff001fefeb = t719;
    *(uint8_t*)0x7fff001fefea = t720;
    *(uint8_t*)0x7fff001fefe9 = t721;
    *(uint64_t*)0x7fff001fefe8 = v8862;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t722;
    *(uint8_t*)0x7fff001fefe6 = t723;
    *(uint8_t*)0x7fff001fefe5 = t724;
    *(uint8_t*)0x7fff001fefe4 = t725;
    *(uint8_t*)0x7fff001fefe3 = t726;
    *(uint8_t*)0x7fff001fefe2 = t727;
    *(uint8_t*)0x7fff001fefe1 = t728;
    *(uint64_t*)0x7fff001fefe0 = v8884;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = t729;
    *(uint8_t*)0x7fff001fefde = t730;
    *(uint8_t*)0x7fff001fefdd = t731;
    *(uint8_t*)0x7fff001fefdc = t732;
    *(uint8_t*)0x7fff001fefdb = t733;
    *(uint8_t*)0x7fff001fefda = t734;
    *(uint8_t*)0x7fff001fefd9 = t735;
    *(uint64_t*)0x7fff001fefd8 = v8860;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t736;
    *(uint8_t*)0x7fff001fefd6 = t737;
    *(uint8_t*)0x7fff001fefd5 = t738;
    *(uint8_t*)0x7fff001fefd4 = t739;
    *(uint8_t*)0x7fff001fefd3 = t740;
    *(uint8_t*)0x7fff001fefd2 = t741;
    *(uint8_t*)0x7fff001fefd1 = t742;
    *(uint64_t*)0x7fff001fefd0 = v8870;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t743;
    *(uint8_t*)0x7fff001fefce = t744;
    *(uint8_t*)0x7fff001fefcd = t745;
    *(uint8_t*)0x7fff001fefcc = t746;
    *(uint8_t*)0x7fff001fefcb = t747;
    *(uint8_t*)0x7fff001fefca = t748;
    *(uint8_t*)0x7fff001fefc9 = t749;
    *(uint64_t*)0x7fff001fefc8 = v8902;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t750;
    *(uint8_t*)0x7fff001fefc6 = t751;
    *(uint8_t*)0x7fff001fefc5 = t752;
    *(uint8_t*)0x7fff001fefc4 = t753;
    *(uint8_t*)0x7fff001fefc3 = t754;
    *(uint8_t*)0x7fff001fefc2 = t755;
    *(uint8_t*)0x7fff001fefc1 = t756;
    *(uint64_t*)0x7fff001fefc0 = v8892;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t757;
    *(uint8_t*)0x7fff001fefbe = t758;
    *(uint8_t*)0x7fff001fefbd = t759;
    *(uint8_t*)0x7fff001fefbc = t760;
    *(uint8_t*)0x7fff001fefbb = t761;
    *(uint8_t*)0x7fff001fefba = t762;
    *(uint8_t*)0x7fff001fefb9 = t763;
    *(uint64_t*)0x7fff001fefb8 = v8900;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t764;
    *(uint8_t*)0x7fff001fef16 = t765;
    *(uint8_t*)0x7fff001fef15 = t766;
    *(uint8_t*)0x7fff001fef14 = t767;
    *(uint8_t*)0x7fff001fef13 = t768;
    *(uint8_t*)0x7fff001fef12 = t769;
    *(uint8_t*)0x7fff001fef11 = t770;
    *(uint64_t*)0x7fff001fef10 = v8906;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t771;
    *(uint8_t*)0xc7ac146427047829 = t771;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t772;
    *(uint8_t*)0xc7ac146427047829 = t772;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t773;
    *(uint8_t*)0xc7ac146427047829 = t773;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t774;
    *(uint8_t*)0xc7ac146427047829 = t774;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t775;
    *(uint8_t*)0xc7ac146427047829 = t775;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t776;
    *(uint8_t*)0xc7ac146427047829 = t776;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t777;
    *(uint8_t*)0xc7ac146427047829 = t777;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t778;
    *(uint8_t*)0xc7ac146427047829 = t778;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t779;
    *(uint8_t*)0xc7ac146427047829 = t779;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t780;
    *(uint8_t*)0xc7ac146427047829 = t780;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t781;
    *(uint8_t*)0xc7ac146427047829 = t781;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t782;
    *(uint8_t*)0xc7ac146427047829 = t782;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t783;
    *(uint8_t*)0xc7ac146427047829 = t783;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t784;
    *(uint8_t*)0xc7ac146427047829 = t784;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t785;
    *(uint8_t*)0xc7ac146427047829 = t785;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t786;
    *(uint8_t*)0xc7ac146427047829 = t786;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t787;
    *(uint8_t*)0xc7ac146427047829 = t787;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t788;
    *(uint8_t*)0xc7ac146427047829 = t788;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t789;
    *(uint8_t*)0xc7ac146427047829 = t789;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t790;
    *(uint8_t*)0xc7ac146427047829 = t790;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t791;
    *(uint8_t*)0xc7ac146427047829 = t791;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t792;
    *(uint8_t*)0xc7ac146427047829 = t792;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t793;
    *(uint8_t*)0xc7ac146427047829 = t793;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t794;
    *(uint8_t*)0xc7ac146427047829 = t794;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t795;
    *(uint8_t*)0xc7ac146427047829 = t795;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t796;
    *(uint8_t*)0xc7ac146427047829 = t796;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t797;
    *(uint8_t*)0xc7ac146427047829 = t797;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t798;
    *(uint8_t*)0xc7ac146427047829 = t798;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t799;
    *(uint8_t*)0xc7ac146427047829 = t799;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t800;
    *(uint8_t*)0xc7ac146427047829 = t800;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t801;
    *(uint8_t*)0xc7ac146427047829 = t801;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t802;
    *(uint8_t*)0xc7ac146427047829 = t802;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t803;
    *(uint8_t*)0xc7ac146427047829 = t803;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t804;
    *(uint8_t*)0xc7ac146427047829 = t804;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t805;
    *(uint8_t*)0xc7ac146427047829 = t805;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t806;
    *(uint8_t*)0xc7ac146427047829 = t806;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t807;
    *(uint8_t*)0xc7ac146427047829 = t807;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t808;
    *(uint8_t*)0xc7ac146427047829 = t808;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t809;
    *(uint8_t*)0xc7ac146427047829 = t809;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t810;
    *(uint8_t*)0xc7ac146427047829 = t810;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t811;
    *(uint8_t*)0xc7ac146427047829 = t811;

    // 0xc7ac14642704787b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t812;
    *(uint8_t*)0xc7ac146427047829 = t812;

    // 0xc7ac14642704787d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t813;
    *(uint8_t*)0xc7ac146427047829 = t813;
```
