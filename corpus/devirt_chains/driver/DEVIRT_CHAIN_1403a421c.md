# Devirtualized pseudocode — chain driver_1403a421c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a421c` |
| seed | `0xfc49b968ece33ac4` |
| insns_emulated | `3509` |
| expected_insns | `1434` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc639994abd068c1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1305 |
| raw mem_writes | 5829 |
| stmts after lifting | 3188 |
| constant-only writes before fold | 1704 |
| constant-only writes after fold  | 1704 |
| byte-stores coalesced | 181 |
| stmts killed by DCE | 1026 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.66 |

## Final register state (meta.final_regs)

```
   rax = 0xc639994abd05907
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xc639994abd068c3
```

## CSE common sub-expressions

```
    t1 = (v2868 * v2805)
    t2 = (v2951 * v2805)
    t3 = (v2953 + v2782)
    t4 = (v2957 + 0xffffffffffffff00)
    t5 = (v2965 - v2861)
    t6 = (v2981 + v2973)
    t7 = (v2861 + v2874)
    t8 = (v3008 + v3004)
    t9 = (v5911 ^ v5907)
   t10 = (v5913 * v5907)
   t11 = (v5924 >> 0x3c)
   t12 = (v5933 >> 0x20)
   t13 = (v5935 >> (zext<64>(extract<7:0>(v5926)) & 0x3f))
   t14 = (v5942 ^ v5920)
   t15 = (v5969 * v5907)
   t16 = (v5982 ^ v5980)
   t17 = (v5986 * v5980)
   t18 = (v5997 >> 0x3c)
   t19 = (v6006 >> 0x20)
   t20 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
   t21 = (v6015 ^ v5993)
   t22 = (v6022 * v5980)
   t23 = (v5976 ^ v6029)
   t24 = (v6040 ^ v6033)
   t25 = (v5909 ^ v6049)
   t26 = (v6051 * v6049)
   t27 = (v6062 >> 0x3c)
   t28 = (v6071 >> 0x20)
   t29 = (v6073 >> (zext<64>(extract<7:0>(v6064)) & 0x3f))
   t30 = (v6080 ^ v6058)
   t31 = (v6087 * v6049)
   t32 = (v6094 ^ v6029)
   t33 = (v6107 ^ v6105)
   t34 = (v6111 * v6105)
   t35 = (v6122 >> 0x3c)
   t36 = (v6131 >> 0x20)
   t37 = (v6133 >> (zext<64>(extract<7:0>(v6124)) & 0x3f))
   t38 = (v6147 ^ v6098)
   t39 = (v6149 | v6042)
   t40 = (v6140 ^ v6118)
   t41 = (v6163 * v6105)
   t42 = (v6170 ^ v6029)
   t43 = (v6181 ^ v6174)
   t44 = (v6183 | v6156)
   t45 = concat(0x0, ((v6242 == 1) ? 0x1 : 0x0))
   t46 = (v6250 ^ v6248)
   t47 = (v6252 * v6248)
   t48 = (v6263 >> 0x3c)
   t49 = (v6272 >> 0x20)
   t50 = (v6274 >> (zext<64>(extract<7:0>(v6265)) & 0x3f))
   t51 = zext<?>(v6288)
   t52 = (v6281 ^ v6259)
   t53 = (v6307 * v6248)
   t54 = (v6314 ^ v6029)
   t55 = (v6344 - v6336)
   t56 = (v6354 + v6346)
   t57 = (v6356 * v6289)
   t58 = (v6364 + v6336)
   t59 = (v6382 ^ v6378)
   t60 = (v6384 * v6378)
   t61 = (v6395 >> 0x3c)
   t62 = (v6404 >> 0x20)
   t63 = (v6406 >> (zext<64>(extract<7:0>(v6397)) & 0x3f))
   t64 = (v6422 ^ v6420)
   t65 = (v6426 * v6420)
   t66 = (v6437 >> 0x3c)
   t67 = (v6446 >> 0x20)
   t68 = (v6448 >> (zext<64>(extract<7:0>(v6439)) & 0x3f))
   t69 = (v6413 ^ v6391)
   t70 = (v6462 * v6378)
   t71 = (v6455 ^ v6433)
   t72 = (v6473 * v6420)
   t73 = (v6469 ^ v6480)
   t74 = (v6491 ^ v6484)
   t75 = (v6504 ^ v6500)
   t76 = (v6506 * v6500)
   t77 = (v6517 >> 0x3c)
   t78 = (v6526 >> 0x20)
   t79 = (v6528 >> (zext<64>(extract<7:0>(v6519)) & 0x3f))
   t80 = (v6535 ^ v6513)
   t81 = (v6542 * v6500)
   t82 = (v6549 ^ v6480)
   t83 = (v6560 ^ v6553)
   t84 = (v6593 - v6376)
   t85 = (v6562 | v6493)
   t86 = concat(0x45a614, ((v6627 == 1) ? 0x1 : 0x0))
   t87 = concat(0x45a614, (((v6627 == 1) ? 0x1 : 0x0) & 0x1))
   t88 = (v6640 ^ v6638)
   t89 = (v6642 * v6638)
   t90 = (v6653 >> 0x3c)
   t91 = (v6662 >> 0x20)
   t92 = (v6664 >> (zext<64>(extract<7:0>(v6655)) & 0x3f))
   t93 = (v6671 ^ v6649)
   t94 = (v6678 * v6638)
   t95 = (v6685 ^ v6480)
   t96 = concat(0x0, ((v6704 == 1) ? 0x1 : 0x0))
   t97 = zext<?>(v6711)
   t98 = zext<?>(v6714)
   t99 = (v6737 ^ v6735)
  t100 = (v6739 * v6735)
  t101 = (v6750 >> 0x3c)
  t102 = (v6759 >> 0x20)
  t103 = (v6761 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
  t104 = (v6768 ^ v6746)
  t105 = (v6775 * v6735)
  t106 = (v6782 ^ v6480)
  t107 = (v6804 - v6376)
  t108 = (v6819 - v6620)
  t109 = (v6848 + v6827)
  t110 = (v6862 ^ v6858)
  t111 = (v6864 * v6858)
  t112 = (v6875 >> 0x3c)
  t113 = (v6884 >> 0x20)
  t114 = (v6886 >> (zext<64>(extract<7:0>(v6877)) & 0x3f))
  t115 = (v6902 ^ v6900)
  t116 = (v6904 * v6900)
  t117 = (v6915 >> 0x3c)
  t118 = (v6924 >> 0x20)
  t119 = (v6926 >> (zext<64>(extract<7:0>(v6917)) & 0x3f))
  t120 = (v6893 ^ v6871)
  t121 = (v6940 * v6858)
  t122 = (v6933 ^ v6911)
  t123 = (v6951 * v6900)
  t124 = (v6850 * v6722)
  t125 = (v6835 + v6962)
  t126 = (v6966 + v6806)
  t127 = (v6985 - v6968)
  t128 = (v6968 + v2792)
  t129 = (v6958 ^ v6947)
  t130 = concat(extract<63:8>(v6722), ((v7043 == 1) ? 0x1 : 0x0))
  t131 = (v7070 ^ v7068)
  t132 = (v7072 * v7068)
  t133 = (v7083 >> 0x3c)
  t134 = (v7092 >> 0x20)
  t135 = (v7094 >> (zext<64>(extract<7:0>(v7085)) & 0x3f))
  t136 = (v7101 ^ v7079)
  t137 = (v7138 * v7068)
  t138 = (v7145 ^ v6947)
  t139 = concat(0x0, ((v7171 == 1) ? 0x1 : 0x0))
  t140 = (v7233 ^ v7231)
  t141 = (v7235 * v7231)
  t142 = (v7246 >> 0x3c)
  t143 = (v7255 >> 0x20)
  t144 = (v7257 >> (zext<64>(extract<7:0>(v7248)) & 0x3f))
  t145 = (v7264 ^ v7242)
  t146 = (v7286 * v7231)
  t147 = zext<?>(v7297)
  t148 = concat(extract<63:8>(v7298), (((v7043 == 1) ? 0x1 : 0x0) & ((v7171 == 1) ? 0x1 : 0x0)))
  t149 = concat(extract<63:8>(v7298), 0x0)
  t150 = (v7293 ^ v6947)
  t151 = concat(0x0, ((v7336 == 1) ? 0x1 : 0x0))
  t152 = zext<?>(v7355)
  t153 = (v7367 ^ v7365)
  t154 = (v7369 * v7365)
  t155 = (v7380 >> 0x3c)
  t156 = (v7389 >> 0x20)
  t157 = (v7391 >> (zext<64>(extract<7:0>(v7382)) & 0x3f))
  t158 = (v7398 ^ v7376)
  t159 = (v7441 * v7365)
  t160 = (v7448 ^ v6947)
  t161 = (v7470 - v6376)
  t162 = (v7472 - v6620)
  t163 = (v7480 - v6962)
  t164 = (v7504 + v7496)
  t165 = (v7570 * v2844)
  t166 = (v7620 + v2870)
  t167 = zext<?>(v7748)
  t168 = zext<?>(v7751)
  t169 = (v7759 >> 0x19)
  t170 = concat(0x0, (((~(v7795) & ~(v7799)) == 1) ? 0x1 : 0x0))
  t171 = zext<?>(v7820)
  t172 = zext<?>(v7837)
  t173 = (v7829 << 0x19)
  t174 = (v7752 | v7845)
  t175 = (v7624 >> 0x32)
  t176 = zext<?>(v7873)
  t177 = concat(0x0, (((~(v7891) & ~(v7895)) == 1) ? 0x1 : 0x0))
  t178 = concat(0x0, ((v7917 == 1) ? 0x1 : 0x0))
  t179 = zext<?>(v7921)
  t180 = zext<?>(v7929)
  t181 = zext<?>(v7937)
  t182 = (v7946 & v7852)
  t183 = (v7938 << 0x32)
  t184 = (v7948 | v7955)
  t185 = (v7962 >>a 0x5)
  t186 = (v8032 - v8034)
  t187 = (v7969 + v8036)
  t188 = (v8082 - v8078)
  t189 = (v8094 + v8078)
  t190 = (v8129 - v8098)
  t191 = (v8137 * v8145)
  t192 = (v8147 + v8098)
  t193 = (v8159 - v8151)
  t194 = (v8183 + v8151)
  t195 = (v8165 - v8187)
  t196 = (v8195 * v8203)
  t197 = (v8205 + v8187)
  t198 = -(v8217)
  t199 = (v8227 - v8034)
  t200 = (v8237 + v8229)
  t201 = (v8253 + v8030)
  t202 = (v8209 + v8034)
  t203 = (v8285 + v8277)
  t204 = (v8335 + v8337)
  t205 = (v8337 - v8347)
  t206 = (v8361 | v8092)
  t207 = (v8347 + v8357)
  t208 = -(v8381)
  t209 = (v8391 * v8363)
  t210 = (v8405 | v8181)
  t211 = (v8357 + v8401)
  t212 = -(v8414)
  t213 = (v8430 * v8407)
  t214 = (v8451 - v8399)
  t215 = (v8455 - v8401)
  t216 = (v8463 - v8432)
  t217 = (v8479 + v8471)
  t218 = (v8401 + v8399)
  t219 = (v8422 - v8432)
  t220 = (v8489 + v8432)
  t221 = (v8558 - v8034)
  t222 = (v8608 + v8034)
  t223 = (v8339 + v8635)
  t224 = (v8657 + v8665)
  t225 = (v8701 - v8703)
  t226 = (v8713 + v8705)
  t227 = (v8732 | v8407)
  t228 = (v8746 * v8715)
  t229 = (v8760 - v8750)
  t230 = (v8776 + v8768)
  t231 = (v8715 - v8750)
  t232 = (v8750 + v8703)
  t233 = (v8822 + v8814)
  t234 = zext<?>(v8938)
  t235 = concat(extract<63:8>(v8939), (((v7336 == 1) ? 0x1 : 0x0) & ((v7043 == 1) ? 0x1 : 0x0)))
  t236 = concat(extract<63:8>(v8939), 0x0)
  t237 = -(v9104)
  t238 = (v9104 + v9116)
  t239 = -(v9128)
  t240 = (v9116 + v9149)
  t241 = -(v9153)
  t242 = (v9169 - v9104)
  t243 = (v9104 * v9120)
  t244 = (v8748 * v9215)
  t245 = (v9225 - v9233)
  t246 = (v9215 - v9233)
  t247 = (v9297 - v3145)
  t248 = (v9309 + v9301)
  t249 = (v9330 + v6318)
  t250 = (v9332 * v9340)
  t251 = (v9346 - v9342)
  t252 = (v9356 + v9348)
  t253 = (v9358 * v9366)
  t254 = (v9368 + v9342)
  t255 = (v9380 - v9372)
  t256 = (v9407 - v9372)
  t257 = (v9425 + v9417)
  t258 = (v9479 * v9340)
  t259 = zext<?>(v9487)
  t260 = (v9505 * v9340)
  t261 = (v9528 - v9481)
  t262 = (v9495 - v9513)
  t263 = (v9563 + v9555)
  t264 = zext<?>(v9617)
  t265 = (v9618 * v3145)
  t266 = (v9629 * v9625)
  t267 = (v9635 + v9631)
  t268 = (v9555 - v9573)
  t269 = (v9701 + v9693)
  t270 = (v9703 * v9366)
  t271 = (v9693 - v9711)
  t272 = (v9736 + v9728)
  t273 = (v9149 + v9128)
  t274 = (v9769 + v9481)
  t275 = (v9785 + v9787)
  t276 = (v9789 - v9551)
  t277 = (v9777 + v9551)
  t278 = (v9797 * v9726)
  t279 = -(v9821)
  t280 = (v9813 + v9821)
  t281 = (v9888 * v9882)
  t282 = (v9896 + v9886)
  t283 = (v9933 + v9935)
  t284 = (v9937 + v9929)
  t285 = (v9959 + v9953)
  t286 = (v10015 * v9625)
  t287 = (v10017 + v3145)
  t288 = (v9935 - v10056)
  t289 = -(v10056)
  t290 = (v10074 - v10068)
  t291 = (v10082 * v8363)
  t292 = (v10090 + v10068)
  t293 = (v10056 + v10094)
  t294 = -(v10094)
  t295 = (v10117 * v10102)
  t296 = (v10125 + v10109)
  t297 = (v9372 + v2792)
  t298 = (v10164 + v10156)
  t299 = (v10207 + v9513)
  t300 = (v10215 + v9573)
  t301 = (v10223 + v9711)
  t302 = (v10255 + v10247)
  t303 = (v10257 + v7538)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2050)
  t312 = extract<55:48>(v2050)
  t313 = extract<47:40>(v2050)
  t314 = extract<39:32>(v2050)
  t315 = extract<31:24>(v2050)
  t316 = extract<23:16>(v2050)
  t317 = extract<15:8>(v2050)
  t318 = extract<63:56>(v2054)
  t319 = extract<55:48>(v2054)
  t320 = extract<47:40>(v2054)
  t321 = extract<39:32>(v2054)
  t322 = extract<31:24>(v2054)
  t323 = extract<23:16>(v2054)
  t324 = extract<15:8>(v2054)
  t325 = extract<63:56>(v2058)
  t326 = extract<55:48>(v2058)
  t327 = extract<47:40>(v2058)
  t328 = extract<39:32>(v2058)
  t329 = extract<31:24>(v2058)
  t330 = extract<23:16>(v2058)
  t331 = extract<15:8>(v2058)
  t332 = extract<63:56>(v2056)
  t333 = extract<55:48>(v2056)
  t334 = extract<47:40>(v2056)
  t335 = extract<39:32>(v2056)
  t336 = extract<31:24>(v2056)
  t337 = extract<23:16>(v2056)
  t338 = extract<15:8>(v2056)
  t339 = extract<63:56>(v2051)
  t340 = extract<55:48>(v2051)
  t341 = extract<47:40>(v2051)
  t342 = extract<39:32>(v2051)
  t343 = extract<31:24>(v2051)
  t344 = extract<23:16>(v2051)
  t345 = extract<15:8>(v2051)
  t346 = extract<63:56>(v2053)
  t347 = extract<55:48>(v2053)
  t348 = extract<47:40>(v2053)
  t349 = extract<39:32>(v2053)
  t350 = extract<31:24>(v2053)
  t351 = extract<23:16>(v2053)
  t352 = extract<15:8>(v2053)
  t353 = extract<63:56>(v2055)
  t354 = extract<55:48>(v2055)
  t355 = extract<47:40>(v2055)
  t356 = extract<39:32>(v2055)
  t357 = extract<31:24>(v2055)
  t358 = extract<23:16>(v2055)
  t359 = extract<15:8>(v2055)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2403)
  t368 = extract<55:48>(v2403)
  t369 = extract<47:40>(v2403)
  t370 = extract<39:32>(v2403)
  t371 = extract<31:24>(v2403)
  t372 = extract<23:16>(v2403)
  t373 = extract<15:8>(v2403)
  t374 = extract<63:56>(v2059)
  t375 = extract<55:48>(v2059)
  t376 = extract<47:40>(v2059)
  t377 = extract<39:32>(v2059)
  t378 = extract<31:24>(v2059)
  t379 = extract<23:16>(v2059)
  t380 = extract<15:8>(v2059)
  t381 = extract<63:56>(v2049)
  t382 = extract<55:48>(v2049)
  t383 = extract<47:40>(v2049)
  t384 = extract<39:32>(v2049)
  t385 = extract<31:24>(v2049)
  t386 = extract<23:16>(v2049)
  t387 = extract<15:8>(v2049)
  t388 = extract<63:56>(v2805)
  t389 = extract<55:48>(v2805)
  t390 = extract<47:40>(v2805)
  t391 = extract<39:32>(v2805)
  t392 = extract<31:24>(v2805)
  t393 = extract<23:16>(v2805)
  t394 = extract<15:8>(v2805)
  t395 = extract<63:56>(v2818)
  t396 = extract<55:48>(v2818)
  t397 = extract<47:40>(v2818)
  t398 = extract<39:32>(v2818)
  t399 = extract<31:24>(v2818)
  t400 = extract<23:16>(v2818)
  t401 = extract<15:8>(v2818)
  t402 = extract<63:56>(v2844)
  t403 = extract<55:48>(v2844)
  t404 = extract<47:40>(v2844)
  t405 = extract<39:32>(v2844)
  t406 = extract<31:24>(v2844)
  t407 = extract<23:16>(v2844)
  t408 = extract<15:8>(v2844)
  t409 = extract<63:56>(v2870)
  t410 = extract<55:48>(v2870)
  t411 = extract<47:40>(v2870)
  t412 = extract<39:32>(v2870)
  t413 = extract<31:24>(v2870)
  t414 = extract<23:16>(v2870)
  t415 = extract<15:8>(v2870)
  t416 = extract<63:56>(v2991)
  t417 = extract<55:48>(v2991)
  t418 = extract<47:40>(v2991)
  t419 = extract<39:32>(v2991)
  t420 = extract<31:24>(v2991)
  t421 = extract<23:16>(v2991)
  t422 = extract<15:8>(v2991)
  t423 = extract<63:56>(v3067)
  t424 = extract<55:48>(v3067)
  t425 = extract<47:40>(v3067)
  t426 = extract<39:32>(v3067)
  t427 = extract<31:24>(v3067)
  t428 = extract<23:16>(v3067)
  t429 = extract<15:8>(v3067)
  t430 = extract<63:56>(v3093)
  t431 = extract<55:48>(v3093)
  t432 = extract<47:40>(v3093)
  t433 = extract<39:32>(v3093)
  t434 = extract<31:24>(v3093)
  t435 = extract<23:16>(v3093)
  t436 = extract<15:8>(v3093)
  t437 = extract<63:56>(v3106)
  t438 = extract<55:48>(v3106)
  t439 = extract<47:40>(v3106)
  t440 = extract<39:32>(v3106)
  t441 = extract<31:24>(v3106)
  t442 = extract<23:16>(v3106)
  t443 = extract<15:8>(v3106)
  t444 = extract<63:56>(v3119)
  t445 = extract<55:48>(v3119)
  t446 = extract<47:40>(v3119)
  t447 = extract<39:32>(v3119)
  t448 = extract<31:24>(v3119)
  t449 = extract<23:16>(v3119)
  t450 = extract<15:8>(v3119)
  t451 = extract<63:56>(v3132)
  t452 = extract<55:48>(v3132)
  t453 = extract<47:40>(v3132)
  t454 = extract<39:32>(v3132)
  t455 = extract<31:24>(v3132)
  t456 = extract<23:16>(v3132)
  t457 = extract<15:8>(v3132)
  t458 = extract<63:56>(v3145)
  t459 = extract<55:48>(v3145)
  t460 = extract<47:40>(v3145)
  t461 = extract<39:32>(v3145)
  t462 = extract<31:24>(v3145)
  t463 = extract<23:16>(v3145)
  t464 = extract<15:8>(v3145)
  t465 = extract<63:56>(v3158)
  t466 = extract<55:48>(v3158)
  t467 = extract<47:40>(v3158)
  t468 = extract<39:32>(v3158)
  t469 = extract<31:24>(v3158)
  t470 = extract<23:16>(v3158)
  t471 = extract<15:8>(v3158)
  t472 = (extract<31:0>(v6246) & 0x1)
  t473 = extract<63:56>(v6289)
  t474 = extract<55:48>(v6289)
  t475 = extract<47:40>(v6289)
  t476 = extract<39:32>(v6289)
  t477 = extract<31:24>(v6288)
  t478 = extract<23:16>(v6288)
  t479 = extract<15:8>(v6288)
  t480 = extract<63:56>(v6318)
  t481 = extract<55:48>(v6318)
  t482 = extract<47:40>(v6318)
  t483 = extract<39:32>(v6318)
  t484 = extract<31:24>(v6318)
  t485 = extract<23:16>(v6318)
  t486 = extract<15:8>(v6318)
  t487 = (v6689 - v6696)
  t488 = (((v6627 == 1) ? 0x1 : 0x0) & 0x1)
  t489 = zext<?>(v6710)
  t490 = (extract<31:0>(v6708) & v6711)
  t491 = extract<63:56>(v6715)
  t492 = extract<55:48>(v6715)
  t493 = extract<47:40>(v6715)
  t494 = extract<39:32>(v6715)
  t495 = extract<31:24>(v6714)
  t496 = extract<23:16>(v6714)
  t497 = extract<15:8>(v6714)
  t498 = extract<63:56>(v6786)
  t499 = extract<55:48>(v6786)
  t500 = extract<47:40>(v6786)
  t501 = extract<39:32>(v6786)
  t502 = extract<31:24>(v6786)
  t503 = extract<23:16>(v6786)
  t504 = extract<15:8>(v6786)
  t505 = extract<63:56>(v6376)
  t506 = extract<55:48>(v6376)
  t507 = extract<47:40>(v6376)
  t508 = extract<39:32>(v6376)
  t509 = extract<31:24>(v6376)
  t510 = extract<23:16>(v6376)
  t511 = extract<15:8>(v6376)
  t512 = extract<63:56>(v6620)
  t513 = extract<55:48>(v6620)
  t514 = extract<47:40>(v6620)
  t515 = extract<39:32>(v6620)
  t516 = extract<31:24>(v6620)
  t517 = extract<23:16>(v6620)
  t518 = extract<15:8>(v6620)
  t519 = (v7028 - v7035)
  t520 = extract<63:56>(v7045)
  t521 = extract<55:48>(v7045)
  t522 = extract<47:40>(v7045)
  t523 = extract<39:32>(v7045)
  t524 = extract<31:24>(v7045)
  t525 = extract<23:16>(v7045)
  t526 = extract<15:8>(v7045)
  t527 = ((v7043 == 1) ? 0x1 : 0x0)
  t528 = extract<63:56>(v7110)
  t529 = extract<55:48>(v7110)
  t530 = extract<47:40>(v7110)
  t531 = extract<39:32>(v7110)
  t532 = extract<31:24>(v7110)
  t533 = extract<23:16>(v7110)
  t534 = extract<15:8>(v7110)
  t535 = extract<63:56>(v7123)
  t536 = extract<55:48>(v7123)
  t537 = extract<47:40>(v7123)
  t538 = extract<39:32>(v7123)
  t539 = extract<31:24>(v7123)
  t540 = extract<23:16>(v7123)
  t541 = extract<15:8>(v7123)
  t542 = (v7149 - v7156)
  t543 = extract<63:56>(v7188)
  t544 = extract<55:48>(v7188)
  t545 = extract<47:40>(v7188)
  t546 = extract<39:32>(v7188)
  t547 = extract<31:24>(v7188)
  t548 = extract<23:16>(v7188)
  t549 = extract<15:8>(v7188)
  t550 = extract<63:56>(v7203)
  t551 = extract<55:48>(v7203)
  t552 = extract<47:40>(v7203)
  t553 = extract<39:32>(v7203)
  t554 = extract<31:24>(v7203)
  t555 = extract<23:16>(v7203)
  t556 = extract<15:8>(v7203)
  t557 = extract<63:56>(v7271)
  t558 = extract<55:48>(v7271)
  t559 = extract<47:40>(v7271)
  t560 = extract<39:32>(v7271)
  t561 = extract<31:24>(v7271)
  t562 = extract<23:16>(v7271)
  t563 = extract<15:8>(v7271)
  t564 = extract<31:0>(v7062)
  t565 = (v7314 - v7321)
  t566 = extract<63:56>(v7338)
  t567 = extract<55:48>(v7338)
  t568 = extract<47:40>(v7338)
  t569 = extract<39:32>(v7338)
  t570 = extract<31:24>(v7338)
  t571 = extract<23:16>(v7338)
  t572 = extract<15:8>(v7338)
  t573 = extract<31:0>(v7353)
  t574 = extract<63:56>(v7452)
  t575 = extract<55:48>(v7452)
  t576 = extract<47:40>(v7452)
  t577 = extract<39:32>(v7452)
  t578 = extract<31:24>(v7452)
  t579 = extract<23:16>(v7452)
  t580 = extract<15:8>(v7452)
  t581 = extract<63:56>(v7538)
  t582 = extract<55:48>(v7538)
  t583 = extract<47:40>(v7538)
  t584 = extract<39:32>(v7538)
  t585 = extract<31:24>(v7538)
  t586 = extract<23:16>(v7538)
  t587 = extract<15:8>(v7538)
  t588 = extract<31:0>((v7624 + v7712))
  t589 = (v7748 & 0x1ffffff)
  t590 = (0x2 - v7751)
  t591 = (extract<31:0>(v7761) + extract<31:0>(v7801))
  t592 = (0x1ffffff & v7820)
  t593 = extract<31:0>(v7859)
  t594 = -(v7837)
  t595 = (v7820 & 0x1ffffff)
  t596 = (extract<31:0>(v7919) & extract<31:0>(v7801))
  t597 = (v7921 | extract<31:0>(v7903))
  t598 = (v7929 + v7873)
  t599 = extract<63:56>(v8311)
  t600 = extract<55:48>(v8311)
  t601 = extract<47:40>(v8311)
  t602 = extract<39:32>(v8311)
  t603 = extract<31:24>(v8311)
  t604 = extract<23:16>(v8311)
  t605 = extract<15:8>(v8311)
  t606 = extract<63:56>(v8301)
  t607 = extract<55:48>(v8301)
  t608 = extract<47:40>(v8301)
  t609 = extract<39:32>(v8301)
  t610 = extract<31:24>(v8301)
  t611 = extract<23:16>(v8301)
  t612 = extract<15:8>(v8301)
  t613 = extract<63:56>(v8363)
  t614 = extract<55:48>(v8363)
  t615 = extract<47:40>(v8363)
  t616 = extract<39:32>(v8363)
  t617 = extract<31:24>(v8363)
  t618 = extract<23:16>(v8363)
  t619 = extract<15:8>(v8363)
  t620 = extract<63:56>(v8407)
  t621 = extract<55:48>(v8407)
  t622 = extract<47:40>(v8407)
  t623 = extract<39:32>(v8407)
  t624 = extract<31:24>(v8407)
  t625 = extract<23:16>(v8407)
  t626 = extract<15:8>(v8407)
  t627 = extract<63:56>(v8539)
  t628 = extract<55:48>(v8539)
  t629 = extract<47:40>(v8539)
  t630 = extract<39:32>(v8539)
  t631 = extract<31:24>(v8539)
  t632 = extract<23:16>(v8539)
  t633 = extract<15:8>(v8539)
  t634 = extract<63:56>(v8614)
  t635 = extract<55:48>(v8614)
  t636 = extract<47:40>(v8614)
  t637 = extract<39:32>(v8614)
  t638 = extract<31:24>(v8614)
  t639 = extract<23:16>(v8614)
  t640 = extract<15:8>(v8614)
  t641 = extract<63:56>(v8682)
  t642 = extract<55:48>(v8682)
  t643 = extract<47:40>(v8682)
  t644 = extract<39:32>(v8682)
  t645 = extract<31:24>(v8682)
  t646 = extract<23:16>(v8682)
  t647 = extract<15:8>(v8682)
  t648 = extract<63:56>(v8836)
  t649 = extract<55:48>(v8836)
  t650 = extract<47:40>(v8836)
  t651 = extract<39:32>(v8836)
  t652 = extract<31:24>(v8836)
  t653 = extract<23:16>(v8836)
  t654 = extract<15:8>(v8836)
  t655 = extract<63:56>(v9128)
  t656 = extract<55:48>(v9128)
  t657 = extract<47:40>(v9128)
  t658 = extract<39:32>(v9128)
  t659 = extract<31:24>(v9128)
  t660 = extract<23:16>(v9128)
  t661 = extract<15:8>(v9128)
  t662 = extract<63:56>(v9179)
  t663 = extract<55:48>(v9179)
  t664 = extract<47:40>(v9179)
  t665 = extract<39:32>(v9179)
  t666 = extract<31:24>(v9179)
  t667 = extract<23:16>(v9179)
  t668 = extract<15:8>(v9179)
  t669 = extract<63:56>(v9198)
  t670 = extract<55:48>(v9198)
  t671 = extract<47:40>(v9198)
  t672 = extract<39:32>(v9198)
  t673 = extract<31:24>(v9198)
  t674 = extract<23:16>(v9198)
  t675 = extract<15:8>(v9198)
  t676 = extract<63:56>(v9237)
  t677 = extract<55:48>(v9237)
  t678 = extract<47:40>(v9237)
  t679 = extract<39:32>(v9237)
  t680 = extract<31:24>(v9237)
  t681 = extract<23:16>(v9237)
  t682 = extract<15:8>(v9237)
  t683 = extract<63:56>(v9311)
  t684 = extract<55:48>(v9311)
  t685 = extract<47:40>(v9311)
  t686 = extract<39:32>(v9311)
  t687 = extract<31:24>(v9311)
  t688 = extract<23:16>(v9311)
  t689 = extract<15:8>(v9311)
  t690 = extract<63:56>(v9427)
  t691 = extract<55:48>(v9427)
  t692 = extract<47:40>(v9427)
  t693 = extract<39:32>(v9427)
  t694 = extract<31:24>(v9427)
  t695 = extract<23:16>(v9427)
  t696 = extract<15:8>(v9427)
  t697 = (0x64 & v6288)
  t698 = extract<63:56>(v9513)
  t699 = extract<55:48>(v9513)
  t700 = extract<47:40>(v9513)
  t701 = extract<39:32>(v9513)
  t702 = extract<31:24>(v9513)
  t703 = extract<23:16>(v9513)
  t704 = extract<15:8>(v9513)
  t705 = extract<63:56>(v9530)
  t706 = extract<55:48>(v9530)
  t707 = extract<47:40>(v9530)
  t708 = extract<39:32>(v9530)
  t709 = extract<31:24>(v9530)
  t710 = extract<23:16>(v9530)
  t711 = extract<15:8>(v9530)
  t712 = extract<63:56>(v9573)
  t713 = extract<55:48>(v9573)
  t714 = extract<47:40>(v9573)
  t715 = extract<39:32>(v9573)
  t716 = extract<31:24>(v9573)
  t717 = extract<23:16>(v9573)
  t718 = extract<15:8>(v9573)
  t719 = (v9487 | v6714)
  t720 = extract<63:56>(v9711)
  t721 = extract<55:48>(v9711)
  t722 = extract<47:40>(v9711)
  t723 = extract<39:32>(v9711)
  t724 = extract<31:24>(v9711)
  t725 = extract<23:16>(v9711)
  t726 = extract<15:8>(v9711)
  t727 = extract<63:56>(v9845)
  t728 = extract<55:48>(v9845)
  t729 = extract<47:40>(v9845)
  t730 = extract<39:32>(v9845)
  t731 = extract<31:24>(v9845)
  t732 = extract<23:16>(v9845)
  t733 = extract<15:8>(v9845)
  t734 = extract<63:56>(v9900)
  t735 = extract<55:48>(v9900)
  t736 = extract<47:40>(v9900)
  t737 = extract<39:32>(v9900)
  t738 = extract<31:24>(v9900)
  t739 = extract<23:16>(v9900)
  t740 = extract<15:8>(v9900)
  t741 = extract<63:56>(v9967)
  t742 = extract<55:48>(v9967)
  t743 = extract<47:40>(v9967)
  t744 = extract<39:32>(v9967)
  t745 = extract<31:24>(v9967)
  t746 = extract<23:16>(v9967)
  t747 = extract<15:8>(v9967)
  t748 = extract<63:56>(v9996)
  t749 = extract<55:48>(v9996)
  t750 = extract<47:40>(v9996)
  t751 = extract<39:32>(v9996)
  t752 = extract<31:24>(v9996)
  t753 = extract<23:16>(v9996)
  t754 = extract<15:8>(v9996)
  t755 = extract<63:56>(v10037)
  t756 = extract<55:48>(v10037)
  t757 = extract<47:40>(v10037)
  t758 = extract<39:32>(v10037)
  t759 = extract<31:24>(v10037)
  t760 = extract<23:16>(v10037)
  t761 = extract<15:8>(v10037)
  t762 = extract<63:56>(v10129)
  t763 = extract<55:48>(v10129)
  t764 = extract<47:40>(v10129)
  t765 = extract<39:32>(v10129)
  t766 = extract<31:24>(v10129)
  t767 = extract<23:16>(v10129)
  t768 = extract<15:8>(v10129)
  t769 = extract<63:56>(v10174)
  t770 = extract<55:48>(v10174)
  t771 = extract<47:40>(v10174)
  t772 = extract<39:32>(v10174)
  t773 = extract<31:24>(v10174)
  t774 = extract<23:16>(v10174)
  t775 = extract<15:8>(v10174)
  t776 = extract<7:0>(v10331)
  t777 = (0x2 * extract<7:0>(v10331))
  t778 = (0x3 * extract<7:0>(v10331))
  t779 = (0x4 * extract<7:0>(v10331))
  t780 = (0x5 * extract<7:0>(v10331))
  t781 = (0x6 * extract<7:0>(v10331))
  t782 = (0x7 * extract<7:0>(v10331))
  t783 = (0x8 * extract<7:0>(v10331))
  t784 = (0x9 * extract<7:0>(v10331))
  t785 = (0xa * extract<7:0>(v10331))
  t786 = (0xb * extract<7:0>(v10331))
  t787 = (0xc * extract<7:0>(v10331))
  t788 = (0xd * extract<7:0>(v10331))
  t789 = (0xe * extract<7:0>(v10331))
  t790 = (0xf * extract<7:0>(v10331))
  t791 = (0x10 * extract<7:0>(v10331))
  t792 = (0x11 * extract<7:0>(v10331))
  t793 = (0x12 * extract<7:0>(v10331))
  t794 = (0x13 * extract<7:0>(v10331))
  t795 = (0x14 * extract<7:0>(v10331))
  t796 = (0x15 * extract<7:0>(v10331))
  t797 = (0x16 * extract<7:0>(v10331))
  t798 = (0x17 * extract<7:0>(v10331))
  t799 = (0x18 * extract<7:0>(v10331))
  t800 = (0x19 * extract<7:0>(v10331))
  t801 = (0x1a * extract<7:0>(v10331))
  t802 = (0x1b * extract<7:0>(v10331))
  t803 = (0x1c * extract<7:0>(v10331))
  t804 = (0x1d * extract<7:0>(v10331))
  t805 = (0x1e * extract<7:0>(v10331))
  t806 = (0x1f * extract<7:0>(v10331))
  t807 = (0x20 * extract<7:0>(v10331))
  t808 = (0x21 * extract<7:0>(v10331))
  t809 = (0x22 * extract<7:0>(v10331))
  t810 = (0x23 * extract<7:0>(v10331))
  t811 = (0x24 * extract<7:0>(v10331))
  t812 = (0x25 * extract<7:0>(v10331))
  t813 = (0x26 * extract<7:0>(v10331))
  t814 = (0x27 * extract<7:0>(v10331))
  t815 = (0x28 * extract<7:0>(v10331))
  t816 = (0x29 * extract<7:0>(v10331))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142a59416: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421d80ec: mov rbp, rsp
    rbp = v2770;

    // 0x1421d80f6: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1421d8101: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x1421d810d: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1421d8125: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1421d812e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1421d814d: imul rcx, r9
    rcx = t1;

    // 0x1421d8151: mov rsi, rcx
    rsi = v2870;

    // 0x1421d816d: mov r8, rdx
    r8 = v2904;

    // 0x1421d8189: mov rdi, rdx
    rdi = v2936;

    // 0x1421d819a: imul rcx, r9
    rcx = t2;

    // 0x1421d819e: add rcx, rbp
    rcx = t3;

    // 0x1421d81a1: add rcx, -0x100
    rcx = t4;

    // 0x1421d81a8: sub rcx, rax
    rcx = t5;

    // 0x1421d81b5: add rdx, rcx
    rdx = t6;

    // 0x1421d81b8: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1421d81c7: imul rdx, rdi
    rdx = v2983;

    // 0x1421d81cb: add rax, rsi
    rax = t7;

    // 0x1421d81ce: add rax, rdx
    rax = t8;

    // 0x1421d81d1: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x1421d81e9: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2390;

    // 0x1421d820f: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1421d821e: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1421d822d: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v2053;

    // 0x1421d823c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1421d824b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1421d825a: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x1421d8269: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1421d8278: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1421d82ad: mov rdx, rcx
    rdx = v3186;

    // 0x1421d82f1: mov rdx, r8
    rdx = v2906;

    // 0x1421d82f4: or rdx, rdi
    rdx = v3261;

    // 0x1421d82f7: imul rsi, rdx
    rsi = v3206;

    // 0x1421d8325: imul rsi, rdx
    rsi = v3333;

    // 0x1421d8347: mov rsi, r10
    rsi = v3024;

    // 0x1421d8367: mov r8, r15
    r8 = v3173;

    // 0x1421d836a: xor r8, rdi
    r8 = v3411;

    // 0x1421d8371: mov rcx, r8
    rcx = v3422;

    // 0x1421d8378: mov r13, r8
    r13 = v3422;

    // 0x1421d838f: mov r10, r15
    r10 = v3173;

    // 0x1421d8392: xor r10, r9
    r10 = v3458;

    // 0x1421d8399: mov rcx, r10
    rcx = v3469;

    // 0x1421d83a0: mov r8, r10
    r8 = v3469;

    // 0x1421d83c2: mov r9, r15
    r9 = v3173;

    // 0x1421d83cc: xor r9, rdi
    r9 = v3520;

    // 0x1421d83d3: mov rcx, r9
    rcx = v3542;

    // 0x1421d83da: mov r10, r9
    r10 = v3542;

    // 0x1421d840c: mov r14, rbx
    r14 = v3381;

    // 0x1421d8414: or r8, rcx
    r8 = v3573;

    // 0x1421d8425: xor r15, r8
    r15 = v3644;

    // 0x1421d842c: mov rcx, r15
    rcx = v3653;

    // 0x1421d8433: mov r10, r15
    r10 = v3653;

    // 0x1421d8473: imul rdx, rax
    rdx = v3403;

    // 0x1421d8477: mov r10, rax
    r10 = v3729;

    // 0x1421d84a1: mov rax, r14
    rax = v3620;

    // 0x1421d84aa: mov r15, rbx
    r15 = v3381;

    // 0x1421d84ad: mov r8, qword ptr [rbp - 0x10]
    r8 = v2936;

    // 0x1421d84b1: imul rcx, r8
    rcx = v3780;

    // 0x1421d84cc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3261;

    // 0x1421d84d0: imul rax, rdi
    rax = v3843;

    // 0x1421d8517: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3024;

    // 0x1421d851e: mov r13, rbx
    r13 = v3937;

    // 0x1421d8656: mov rax, r9
    rax = v4291;

    // 0x1421d86ab: imul rax, r10
    rax = v4379;

    // 0x1421d86df: imul rcx, r8
    rcx = v4418;

    // 0x1421d86f6: mov rdx, r15
    rdx = v3806;

    // 0x1421d871c: imul rsi, rdi
    rsi = v4465;

    // 0x1421d8774: mov r11, qword ptr [rbp - 0x130]
    r11 = v3080;

    // 0x1421d877b: mov rdx, r11
    rdx = v4633;

    // 0x1421d8781: mov rax, r11
    rax = v4633;

    // 0x1421d8792: mov rdi, rcx
    rdi = v4660;

    // 0x1421d87a7: mov rsi, r12
    rsi = v4684;

    // 0x1421d87bc: add rsi, r8
    rsi = v4697;

    // 0x1421d87bf: mov r8, rsi
    r8 = v4712;

    // 0x1421d87c2: add rsi, rdi
    rsi = v4666;

    // 0x1421d87cf: add r15, r15
    r15 = v4732;

    // 0x1421d87dc: add r10, rsi
    r10 = v4747;

    // 0x1421d87df: mov rdi, r10
    rdi = v4749;

    // 0x1421d87e2: sub r10, r15
    r10 = v4749;

    // 0x1421d87f7: add r15, rdx
    r15 = v4767;

    // 0x1421d8801: add r15, rax
    r15 = v4790;

    // 0x1421d8808: add rcx, r15
    rcx = v4794;

    // 0x1421d880f: add r12, rcx
    r12 = v4809;

    // 0x1421d8812: mov rax, qword ptr [rbp - 0x68]
    rax = v3915;

    // 0x1421d8816: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3959;

    // 0x1421d8822: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3997;

    // 0x1421d882e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4035;

    // 0x1421d883a: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4073;

    // 0x1421d8846: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4111;

    // 0x1421d8852: mov rcx, qword ptr [rbp - 0x78]
    rcx = v4149;

    // 0x1421d885e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4187;

    // 0x1421d886a: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4225;

    // 0x1421d887c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4263;

    // 0x1421d888e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4311;

    // 0x1421d889a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4565;

    // 0x1421d88a6: imul r14, qword ptr [rbp - 0x10]
    r14 = v4623;

    // 0x1421d88bb: mov rcx, rsi
    rcx = v4722;

    // 0x1421d88ce: mov r11, rdx
    r11 = v5034;

    // 0x1421d88d1: mov rsi, rdx
    rsi = v5034;

    // 0x1421d8904: mov r8, qword ptr [rbp - 0x28]
    r8 = v3353;

    // 0x1421d8913: mov rdx, rsi
    rdx = v5061;

    // 0x1421d893d: mov rax, qword ptr [rbp - 0xb0]
    rax = v3814;

    // 0x1421d8944: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3853;

    // 0x1421d895d: mov rcx, r11
    rcx = v5243;

    // 0x1421d8967: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3039;

    // 0x1421d898b: imul rdx, qword ptr [rbp - 0x50]
    rdx = v5285;

    // 0x1421d89b0: mov r15, qword ptr [rbp - 0x68]
    r15 = v3915;

    // 0x1421d89b8: add rax, rcx
    rax = v5341;

    // 0x1421d89cc: mov r12, qword ptr [rbp - 0x108]
    r12 = v2857;

    // 0x1421d89d6: mov rcx, rsi
    rcx = v5263;

    // 0x1421d89f3: mov rbx, rax
    rbx = v5407;

    // 0x1421d8a13: mov r11, rcx
    r11 = v5436;

    // 0x1421d8a30: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3173;

    // 0x1421d8a37: xor rsi, rdx
    rsi = v5463;

    // 0x1421d8a3e: mov rcx, rsi
    rcx = v5474;

    // 0x1421d8a45: mov rdi, rsi
    rdi = v5474;

    // 0x1421d8a5c: mov r14, rcx
    r14 = v5505;

    // 0x1421d8a81: mov r10, r8
    r10 = v5226;

    // 0x1421d8a84: mov rsi, r8
    rsi = v5226;

    // 0x1421d8a87: xor rsi, rdx
    rsi = v5543;

    // 0x1421d8a8e: mov rcx, rsi
    rcx = v5556;

    // 0x1421d8a95: mov rax, rsi
    rax = v5556;

    // 0x1421d8aac: xor r8, rdi
    r8 = v5592;

    // 0x1421d8ab3: mov rcx, r8
    rcx = v5601;

    // 0x1421d8aba: mov rsi, r8
    rsi = v5601;

    // 0x1421d8adc: mov rdi, r10
    rdi = v5545;

    // 0x1421d8ae6: xor rdi, rdx
    rdi = v5652;

    // 0x1421d8aed: mov rcx, rdi
    rcx = v5674;

    // 0x1421d8af4: mov r8, rdi
    r8 = v5674;

    // 0x1421d8afb: shr r8, cl
    r8 = v5689;

    // 0x1421d8b43: mov r13, r15
    r13 = v5349;

    // 0x1421d8b6d: mov rdi, r10
    rdi = v5545;

    // 0x1421d8b70: xor rdi, rsi
    rdi = v5826;

    // 0x1421d8b77: mov rcx, rdi
    rcx = v5837;

    // 0x1421d8b7e: mov r8, rdi
    r8 = v5837;

    // 0x1421d8b85: shr r8, cl
    r8 = v5852;

    // 0x1421d8ba9: mov rdi, rax
    rdi = v5898;

    // 0x1421d8bb6: mov r8, qword ptr [rbp - 0x110]
    r8 = v2805;

    // 0x1421d8bbd: mov rdx, r8
    rdx = v5909;

    // 0x1421d8bc0: xor rdx, rax
    rdx = t9;

    // 0x1421d8bc3: imul rdx, rax
    rdx = t10;

    // 0x1421d8bc7: mov rcx, rdx
    rcx = v5920;

    // 0x1421d8bca: shr rcx, 0x3c
    rcx = t11;

    // 0x1421d8bce: mov rsi, rdx
    rsi = v5920;

    // 0x1421d8bd1: shr rsi, 0x20
    rsi = t12;

    // 0x1421d8bd5: shr rsi, cl
    rsi = t13;

    // 0x1421d8bde: mov r11, rdi
    r11 = v5949;

    // 0x1421d8be5: xor rsi, rdx
    rsi = t14;

    // 0x1421d8be8: imul rsi, rax
    rsi = t15;

    // 0x1421d8bf6: mov rdi, r8
    rdi = v5909;

    // 0x1421d8bf9: mov r10, r8
    r10 = v5909;

    // 0x1421d8bfc: xor rdi, rdx
    rdi = t16;

    // 0x1421d8bff: imul rdi, rdx
    rdi = t17;

    // 0x1421d8c03: mov rcx, rdi
    rcx = v5993;

    // 0x1421d8c06: shr rcx, 0x3c
    rcx = t18;

    // 0x1421d8c0a: mov rax, rdi
    rax = v5993;

    // 0x1421d8c0d: shr rax, 0x20
    rax = t19;

    // 0x1421d8c11: shr rax, cl
    rax = t20;

    // 0x1421d8c14: xor rax, rdi
    rax = t21;

    // 0x1421d8c17: imul rax, rdx
    rax = t22;

    // 0x1421d8c1b: xor rsi, rax
    rsi = t23;

    // 0x1421d8c28: xor rdx, rsi
    rdx = t24;

    // 0x1421d8c35: xor r8, rdi
    r8 = t25;

    // 0x1421d8c38: imul r8, rdi
    r8 = t26;

    // 0x1421d8c3c: mov rcx, r8
    rcx = v6058;

    // 0x1421d8c3f: shr rcx, 0x3c
    rcx = t27;

    // 0x1421d8c43: mov rsi, r8
    rsi = v6058;

    // 0x1421d8c46: shr rsi, 0x20
    rsi = t28;

    // 0x1421d8c4a: shr rsi, cl
    rsi = t29;

    // 0x1421d8c4d: xor rsi, r8
    rsi = t30;

    // 0x1421d8c50: imul rsi, rdi
    rsi = t31;

    // 0x1421d8c54: xor rsi, rax
    rsi = t32;

    // 0x1421d8c61: mov r8, r10
    r8 = v5984;

    // 0x1421d8c64: mov rbx, r10
    rbx = v5984;

    // 0x1421d8c67: xor r8, rdi
    r8 = t33;

    // 0x1421d8c6a: imul r8, rdi
    r8 = t34;

    // 0x1421d8c6e: mov rcx, r8
    rcx = v6118;

    // 0x1421d8c71: shr rcx, 0x3c
    rcx = t35;

    // 0x1421d8c75: mov r10, r8
    r10 = v6118;

    // 0x1421d8c78: shr r10, 0x20
    r10 = t36;

    // 0x1421d8c7c: shr r10, cl
    r10 = t37;

    // 0x1421d8c89: xor rcx, rsi
    rcx = t38;

    // 0x1421d8c8c: or rcx, rdx
    rcx = t39;

    // 0x1421d8c8f: xor r10, r8
    r10 = t40;

    // 0x1421d8c92: imul r10, rdi
    r10 = t41;

    // 0x1421d8c96: xor r10, rax
    r10 = t42;

    // 0x1421d8ca3: xor rsi, r10
    rsi = t43;

    // 0x1421d8ca6: imul r9, r11
    r9 = v5535;

    // 0x1421d8cad: mov r11, qword ptr [rbp - 0x10]
    r11 = v2936;

    // 0x1421d8cc5: imul rdx, rdi
    rdx = v6218;

    // 0x1421d8ccb: or rsi, rcx
    rsi = t44;

    // 0x1421d8cce: sete dil
    rdi = t45;

    // 0x1421d8cd2: mov r8, rdi
    r8 = v6244;

    // 0x1421d8cdf: mov rdi, rbx
    rdi = v6109;

    // 0x1421d8ce2: xor rdi, rsi
    rdi = t46;

    // 0x1421d8ce5: imul rdi, rsi
    rdi = t47;

    // 0x1421d8ce9: mov rcx, rdi
    rcx = v6259;

    // 0x1421d8cec: shr rcx, 0x3c
    rcx = t48;

    // 0x1421d8cf0: mov r10, rdi
    r10 = v6259;

    // 0x1421d8cf3: shr r10, 0x20
    r10 = t49;

    // 0x1421d8cf7: shr r10, cl
    r10 = t50;

    // 0x1421d8cfa: and r8d, r11d
    r8 = t51;

    // 0x1421d8d01: xor r10, rdi
    r10 = t52;

    // 0x1421d8d04: imul r10, rsi
    r10 = t53;

    // 0x1421d8d08: xor r10, rax
    r10 = t54;

    // 0x1421d8d15: mov rax, r10
    rax = v6318;

    // 0x1421d8d18: sub rax, rdx
    rax = t55;

    // 0x1421d8d25: add rcx, rax
    rcx = t56;

    // 0x1421d8d28: imul rcx, r8
    rcx = t57;

    // 0x1421d8d2c: add rcx, rdx
    rcx = t58;

    // 0x1421d8d2f: mov r9, rcx
    r9 = v6368;

    // 0x1421d8d3c: mov rax, qword ptr [rbp - 0x98]
    rax = v3145;

    // 0x1421d8d43: mov rdi, rax
    rdi = v6380;

    // 0x1421d8d46: xor rdi, rsi
    rdi = t59;

    // 0x1421d8d49: imul rdi, rsi
    rdi = t60;

    // 0x1421d8d4d: mov rcx, rdi
    rcx = v6391;

    // 0x1421d8d50: shr rcx, 0x3c
    rcx = t61;

    // 0x1421d8d54: mov rdx, rdi
    rdx = v6391;

    // 0x1421d8d57: shr rdx, 0x20
    rdx = t62;

    // 0x1421d8d5b: shr rdx, cl
    rdx = t63;

    // 0x1421d8d68: mov r10, rax
    r10 = v6380;

    // 0x1421d8d6b: mov r11, rax
    r11 = v6380;

    // 0x1421d8d6e: xor r10, r8
    r10 = t64;

    // 0x1421d8d71: imul r10, r8
    r10 = t65;

    // 0x1421d8d75: mov rcx, r10
    rcx = v6433;

    // 0x1421d8d78: shr rcx, 0x3c
    rcx = t66;

    // 0x1421d8d7c: mov rax, r10
    rax = v6433;

    // 0x1421d8d7f: shr rax, 0x20
    rax = t67;

    // 0x1421d8d83: shr rax, cl
    rax = t68;

    // 0x1421d8d86: xor rdx, rdi
    rdx = t69;

    // 0x1421d8d89: imul rdx, rsi
    rdx = t70;

    // 0x1421d8d8d: xor rax, r10
    rax = t71;

    // 0x1421d8d90: imul rax, r8
    rax = t72;

    // 0x1421d8d94: xor rdx, rax
    rdx = t73;

    // 0x1421d8da1: xor rsi, rdx
    rsi = t74;

    // 0x1421d8dae: mov r10, r11
    r10 = v6424;

    // 0x1421d8db1: mov rdi, r11
    rdi = v6424;

    // 0x1421d8db4: xor rdi, rdx
    rdi = t75;

    // 0x1421d8db7: imul rdi, rdx
    rdi = t76;

    // 0x1421d8dbb: mov rcx, rdi
    rcx = v6513;

    // 0x1421d8dbe: shr rcx, 0x3c
    rcx = t77;

    // 0x1421d8dc2: mov r8, rdi
    r8 = v6513;

    // 0x1421d8dc5: shr r8, 0x20
    r8 = t78;

    // 0x1421d8dc9: shr r8, cl
    r8 = t79;

    // 0x1421d8dcc: xor r8, rdi
    r8 = t80;

    // 0x1421d8dcf: imul r8, rdx
    r8 = t81;

    // 0x1421d8dd3: xor r8, rax
    r8 = t82;

    // 0x1421d8de0: xor rcx, r8
    rcx = t83;

    // 0x1421d8def: mov r8, qword ptr [rbp - 0x50]
    r8 = v3261;

    // 0x1421d8e00: sub rdi, r9
    rdi = t84;

    // 0x1421d8e0d: imul rdi, rdx
    rdi = v6595;

    // 0x1421d8e11: mov r11, rdi
    r11 = v6616;

    // 0x1421d8e14: or rcx, rsi
    rcx = t85;

    // 0x1421d8e17: sete bl
    rbx = t86;

    // 0x1421d8e1a: and bl, r8b
    rbx = t87;

    // 0x1421d8e27: mov rdi, r10
    rdi = v6502;

    // 0x1421d8e2a: xor rdi, rsi
    rdi = t88;

    // 0x1421d8e2d: imul rdi, rsi
    rdi = t89;

    // 0x1421d8e31: mov rcx, rdi
    rcx = v6649;

    // 0x1421d8e34: shr rcx, 0x3c
    rcx = t90;

    // 0x1421d8e38: mov r8, rdi
    r8 = v6649;

    // 0x1421d8e3b: shr r8, 0x20
    r8 = t91;

    // 0x1421d8e3f: shr r8, cl
    r8 = t92;

    // 0x1421d8e42: xor r8, rdi
    r8 = t93;

    // 0x1421d8e45: imul r8, rsi
    r8 = t94;

    // 0x1421d8e49: xor r8, rax
    r8 = t95;

    // 0x1421d8e5e: sete sil
    rsi = t96;

    // 0x1421d8e62: movzx ecx, bl
    rcx = t97;

    // 0x1421d8e65: and esi, ecx
    rsi = t98;

    // 0x1421d8e67: mov rdx, rsi
    rdx = v6715;

    // 0x1421d8e78: mov rdi, r10
    rdi = v6502;

    // 0x1421d8e7b: xor rdi, rsi
    rdi = t99;

    // 0x1421d8e7e: imul rdi, rsi
    rdi = t100;

    // 0x1421d8e82: mov rcx, rdi
    rcx = v6746;

    // 0x1421d8e85: shr rcx, 0x3c
    rcx = t101;

    // 0x1421d8e89: mov r8, rdi
    r8 = v6746;

    // 0x1421d8e8c: shr r8, 0x20
    r8 = t102;

    // 0x1421d8e90: shr r8, cl
    r8 = t103;

    // 0x1421d8e93: xor r8, rdi
    r8 = t104;

    // 0x1421d8e96: imul r8, rsi
    r8 = t105;

    // 0x1421d8e9a: xor r8, rax
    r8 = t106;

    // 0x1421d8ea4: mov rax, r8
    rax = v6786;

    // 0x1421d8ea7: mov r8, r9
    r8 = v6376;

    // 0x1421d8eb1: sub rax, r9
    rax = t107;

    // 0x1421d8eb4: sub rax, r11
    rax = t108;

    // 0x1421d8eb7: mov r15, r11
    r15 = v6620;

    // 0x1421d8ecb: add r9, rax
    r9 = t109;

    // 0x1421d8ed8: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3158;

    // 0x1421d8edf: mov rsi, r10
    rsi = v6860;

    // 0x1421d8ee2: xor rsi, rax
    rsi = t110;

    // 0x1421d8ee5: imul rsi, rax
    rsi = t111;

    // 0x1421d8ee9: mov rcx, rsi
    rcx = v6871;

    // 0x1421d8eec: shr rcx, 0x3c
    rcx = t112;

    // 0x1421d8ef0: mov r14, rsi
    r14 = v6871;

    // 0x1421d8ef3: shr r14, 0x20
    r14 = t113;

    // 0x1421d8ef7: shr r14, cl
    r14 = t114;

    // 0x1421d8f04: mov r11, r10
    r11 = v6860;

    // 0x1421d8f07: xor r11, rdi
    r11 = t115;

    // 0x1421d8f0a: imul r11, rdi
    r11 = t116;

    // 0x1421d8f0e: mov rcx, r11
    rcx = v6911;

    // 0x1421d8f11: shr rcx, 0x3c
    rcx = t117;

    // 0x1421d8f15: mov rbx, r11
    rbx = v6911;

    // 0x1421d8f18: shr rbx, 0x20
    rbx = t118;

    // 0x1421d8f1c: shr rbx, cl
    rbx = t119;

    // 0x1421d8f1f: xor r14, rsi
    r14 = t120;

    // 0x1421d8f22: imul r14, rax
    r14 = t121;

    // 0x1421d8f26: xor rbx, r11
    rbx = t122;

    // 0x1421d8f29: imul rbx, rdi
    rbx = t123;

    // 0x1421d8f2d: imul r9, rdx
    r9 = t124;

    // 0x1421d8f31: lea rax, [r15 + r9]
    rax = t125;

    // 0x1421d8f35: add rax, r8
    rax = t126;

    // 0x1421d8f48: sub r12, rax
    r12 = t127;

    // 0x1421d8f4b: add rax, qword ptr [rbp - 0x148]
    rax = t128;

    // 0x1421d8f60: add rax, r12
    rax = v6995;

    // 0x1421d8f63: xor rbx, r14
    rbx = t129;

    // 0x1421d8f73: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3106;

    // 0x1421d8f81: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4836;

    // 0x1421d8f89: sete dl
    rdx = t130;

    // 0x1421d8f99: mov rdi, r10
    rdi = v6860;

    // 0x1421d8f9c: xor rdi, rsi
    rdi = t131;

    // 0x1421d8f9f: imul rdi, rsi
    rdi = t132;

    // 0x1421d8fa3: mov rcx, rdi
    rcx = v7079;

    // 0x1421d8fa6: shr rcx, 0x3c
    rcx = t133;

    // 0x1421d8faa: mov r11, rdi
    r11 = v7079;

    // 0x1421d8fad: shr r11, 0x20
    r11 = t134;

    // 0x1421d8fb1: shr r11, cl
    r11 = t135;

    // 0x1421d8fb4: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4853;

    // 0x1421d8fb8: mov r15, qword ptr [rbp - 0x20]
    r15 = v2844;

    // 0x1421d8fc0: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v3093;

    // 0x1421d8fc7: mov r15, qword ptr [rbp - 0x48]
    r15 = v4870;

    // 0x1421d8fcf: xor r11, rdi
    r11 = t136;

    // 0x1421d8fd2: imul r11, rsi
    r11 = t137;

    // 0x1421d8fd6: xor r11, r14
    r11 = t138;

    // 0x1421d8fe9: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2831;

    // 0x1421d8ff0: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4887;

    // 0x1421d8ff8: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2991;

    // 0x1421d8fff: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4904;

    // 0x1421d9007: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3145;

    // 0x1421d900e: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4921;

    // 0x1421d9016: sete r15b
    r15 = t139;

    // 0x1421d9028: mov r11, r10
    r11 = v6860;

    // 0x1421d902b: xor r11, rdi
    r11 = t140;

    // 0x1421d902e: imul r11, rdi
    r11 = t141;

    // 0x1421d9032: mov rcx, r11
    rcx = v7242;

    // 0x1421d9035: shr rcx, 0x3c
    rcx = t142;

    // 0x1421d9039: mov rbx, r11
    rbx = v7242;

    // 0x1421d903c: shr rbx, 0x20
    rbx = t143;

    // 0x1421d9040: shr rbx, cl
    rbx = t144;

    // 0x1421d9043: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3119;

    // 0x1421d904a: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4938;

    // 0x1421d9052: xor rbx, r11
    rbx = t145;

    // 0x1421d9055: imul rbx, rdi
    rbx = t146;

    // 0x1421d9059: mov edi, edx
    rdi = t147;

    // 0x1421d905b: and dil, r15b
    rdi = t148;

    // 0x1421d905e: and dil, r13b
    rdi = t149;

    // 0x1421d9061: xor rbx, r14
    rbx = t150;

    // 0x1421d9073: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v3132;

    // 0x1421d907a: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4955;

    // 0x1421d9085: sete dl
    rdx = t151;

    // 0x1421d9088: mov r11d, edx
    r11 = t152;

    // 0x1421d9098: mov rbx, r10
    rbx = v6860;

    // 0x1421d909b: xor rbx, r13
    rbx = t153;

    // 0x1421d909e: imul rbx, r13
    rbx = t154;

    // 0x1421d90a2: mov rcx, rbx
    rcx = v7376;

    // 0x1421d90a5: shr rcx, 0x3c
    rcx = t155;

    // 0x1421d90a9: mov r10, rbx
    r10 = v7376;

    // 0x1421d90ac: shr r10, 0x20
    r10 = t156;

    // 0x1421d90b0: shr r10, cl
    r10 = t157;

    // 0x1421d90b3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4972;

    // 0x1421d90bf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4989;

    // 0x1421d90c3: mov rsi, qword ptr [rbp - 0x180]
    rsi = v4341;

    // 0x1421d90ce: xor r10, rbx
    r10 = t158;

    // 0x1421d90d1: imul r10, r13
    r10 = t159;

    // 0x1421d90d5: xor r10, r14
    r10 = t160;

    // 0x1421d90dc: mov rcx, r10
    rcx = v7452;

    // 0x1421d90df: sub rcx, qword ptr [rbp - 0x150]
    rcx = t161;

    // 0x1421d90e6: sub rcx, qword ptr [rbp - 0x158]
    rcx = t162;

    // 0x1421d90ed: sub rcx, r9
    rcx = t163;

    // 0x1421d90f0: sub rcx, r12
    rcx = v7488;

    // 0x1421d90fd: add rdx, rcx
    rdx = t164;

    // 0x1421d910f: add rdx, rax
    rdx = v7020;

    // 0x1421d9120: mov r15, qword ptr [rbp - 0x108]
    r15 = v2857;

    // 0x1421d9141: mov r9, qword ptr [rbp - 0x118]
    r9 = v3173;

    // 0x1421d9148: mov r8, r9
    r8 = v7580;

    // 0x1421d914b: xor r8, rdi
    r8 = v7578;

    // 0x1421d9152: mov rcx, r8
    rcx = v7591;

    // 0x1421d9159: mov rdx, r8
    rdx = v7591;

    // 0x1421d9163: imul rax, qword ptr [rbp - 0x20]
    rax = t165;

    // 0x1421d9168: add rax, qword ptr [rbp - 0x1c0]
    rax = t166;

    // 0x1421d9180: mov r8, r9
    r8 = v7580;

    // 0x1421d9183: xor r8, rdi
    r8 = v7643;

    // 0x1421d918a: mov rcx, r8
    rcx = v7654;

    // 0x1421d918d: mov r9, r8
    r9 = v7654;

    // 0x1421d91d1: lea r8d, [rax + rdx]
    r8 = t167;

    // 0x1421d91d5: and r8d, edi
    r8 = t168;

    // 0x1421d91d8: mov r9, rax
    r9 = v7624;

    // 0x1421d91db: shr r9, 0x19
    r9 = t169;

    // 0x1421d91df: mov r13, rdx
    r13 = v7712;

    // 0x1421d91f2: seta r14b
    r14 = t170;

    // 0x1421d91f6: mov rsi, qword ptr [rbp - 0x188]
    rsi = v4536;

    // 0x1421d91fd: mov r10, qword ptr [rbp - 0x18]
    r10 = v5006;

    // 0x1421d9201: mov r11, qword ptr [rbp - 0x178]
    r11 = v5355;

    // 0x1421d920c: add r9d, r14d
    r9 = t171;

    // 0x1421d920f: add r13d, r9d
    r13 = t171;

    // 0x1421d9212: and edi, r13d
    rdi = t172;

    // 0x1421d9215: shl r13, 0x19
    r13 = t173;

    // 0x1421d9219: or r8, r13
    r8 = t174;

    // 0x1421d921c: shr rax, 0x32
    rax = t175;

    // 0x1421d9224: add edx, eax
    rdx = t176;

    // 0x1421d922b: mov rsi, qword ptr [rbp - 0x160]
    rsi = v5739;

    // 0x1421d923f: seta al
    rax = t177;

    // 0x1421d924b: sete dil
    rdi = t178;

    // 0x1421d924f: and edi, r14d
    rdi = t179;

    // 0x1421d9252: or edi, eax
    rdi = t180;

    // 0x1421d9254: add edi, edx
    rdi = t181;

    // 0x1421d9260: and rax, r8
    rax = t182;

    // 0x1421d9263: shl rdi, 0x32
    rdi = t183;

    // 0x1421d9267: or rax, rdi
    rax = t184;

    // 0x1421d926a: sar rax, cl
    rax = t185;

    // 0x1421d926d: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5754;

    // 0x1421d927a: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5769;

    // 0x1421d9295: mov rcx, r15
    rcx = v7559;

    // 0x1421d92a9: mov rdi, rdx
    rdi = v8030;

    // 0x1421d92ac: mov r12, qword ptr [rbp - 0x110]
    r12 = v2805;

    // 0x1421d92b3: sub rdi, r12
    rdi = t186;

    // 0x1421d92b6: add rax, rdi
    rax = t187;

    // 0x1421d92bf: mov r8, qword ptr [rbp - 0x128]
    r8 = v3712;

    // 0x1421d92c9: mov r10, qword ptr [rbp - 0x70]
    r10 = v5949;

    // 0x1421d92cd: imul rax, r10
    rax = v8044;

    // 0x1421d92d1: lea rcx, [rdi + r8]
    rcx = v8036;

    // 0x1421d92d5: sub rcx, rax
    rcx = t188;

    // 0x1421d92d8: mov r11, qword ptr [rbp - 0x28]
    r11 = v6198;

    // 0x1421d92dc: imul rcx, r11
    rcx = v8084;

    // 0x1421d92e0: add rcx, rax
    rcx = t189;

    // 0x1421d92e3: mov r15, qword ptr [rbp - 0x198]
    r15 = v5106;

    // 0x1421d92ee: add r15, qword ptr [rbp - 0x1a0]
    r15 = v5034;

    // 0x1421d9303: add r8, rdi
    r8 = v8036;

    // 0x1421d9306: sub r8, rcx
    r8 = t190;

    // 0x1421d9309: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6289;

    // 0x1421d930d: imul r8, rbx
    r8 = t191;

    // 0x1421d9311: add r8, rcx
    r8 = t192;

    // 0x1421d9314: lea rcx, [rdi + r15]
    rcx = v8036;

    // 0x1421d931c: add r15, rdi
    r15 = v8036;

    // 0x1421d931f: sub rcx, r8
    rcx = t193;

    // 0x1421d9322: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v6603;

    // 0x1421d9329: imul rcx, rsi
    rcx = v8173;

    // 0x1421d932d: add rcx, r8
    rcx = t194;

    // 0x1421d9330: sub r15, rcx
    r15 = t195;

    // 0x1421d9333: mov r8, qword ptr [rbp - 0x50]
    r8 = v6715;

    // 0x1421d9337: imul r15, r8
    r15 = t196;

    // 0x1421d933b: add r15, rcx
    r15 = t197;

    // 0x1421d933e: mov rax, r15
    rax = v8209;

    // 0x1421d9341: neg rax
    rax = t198;

    // 0x1421d9344: mov rcx, rax
    rcx = v8219;

    // 0x1421d9347: sub rcx, r12
    rcx = t199;

    // 0x1421d9354: add rdi, rcx
    rdi = t200;

    // 0x1421d9357: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7003;

    // 0x1421d9362: sub rax, rdi
    rax = v8219;

    // 0x1421d9365: add rax, rdx
    rax = t201;

    // 0x1421d9368: add r15, r12
    r15 = t202;

    // 0x1421d936b: add r15, rdi
    r15 = v8269;

    // 0x1421d9378: add rcx, r15
    rcx = t203;

    // 0x1421d937b: mov r15, qword ptr [rbp - 0x58]
    r15 = v7516;

    // 0x1421d9383: add rcx, rax
    rcx = v8287;

    // 0x1421d9386: mov r13, qword ptr [rbp - 0x120]
    r13 = v2673;

    // 0x1421d938d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7538;

    // 0x1421d93a3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2844;

    // 0x1421d93a7: add rax, rcx
    rax = t204;

    // 0x1421d93aa: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v2818;

    // 0x1421d93b1: sub rcx, rdi
    rcx = t205;

    // 0x1421d93b4: imul rcx, r10
    rcx = v8349;

    // 0x1421d93b8: mov r10, rbx
    r10 = v8145;

    // 0x1421d93bb: or r10, r11
    r10 = t206;

    // 0x1421d93c5: add rdi, rcx
    rdi = t207;

    // 0x1421d93c8: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5545;

    // 0x1421d93cf: sub rdx, rdi
    rdx = t208;

    // 0x1421d93d2: mov r14, rdi
    r14 = v8381;

    // 0x1421d93d5: imul rdx, r10
    rdx = t209;

    // 0x1421d93d9: mov r11, r8
    r11 = v8203;

    // 0x1421d93dc: or r11, rsi
    r11 = t210;

    // 0x1421d93df: add rcx, rdx
    rcx = t211;

    // 0x1421d93e2: neg rcx
    rcx = t212;

    // 0x1421d93e5: mov rdi, rcx
    rdi = v8422;

    // 0x1421d93e8: imul rdi, r11
    rdi = t213;

    // 0x1421d93fd: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3024;

    // 0x1421d9408: sub r8, r14
    r8 = t214;

    // 0x1421d940b: sub r8, rdx
    r8 = t215;

    // 0x1421d940e: sub r8, rdi
    r8 = t216;

    // 0x1421d941b: add rbx, r8
    rbx = t217;

    // 0x1421d941e: add rdx, r14
    rdx = t218;

    // 0x1421d9421: sub rcx, rdi
    rcx = t219;

    // 0x1421d9424: add rdx, rdi
    rdx = t220;

    // 0x1421d942b: sub rcx, rbx
    rcx = v8497;

    // 0x1421d942e: add rdx, rbx
    rdx = v8505;

    // 0x1421d9431: mov rbx, r15
    rbx = v8295;

    // 0x1421d9438: add rdx, rcx
    rdx = v8525;

    // 0x1421d943f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v2831;

    // 0x1421d9446: sub rcx, r12
    rcx = t221;

    // 0x1421d9458: mov rdx, r14
    rdx = v8583;

    // 0x1421d945b: mov r15, qword ptr [rbp - 0x1c8]
    r15 = v3885;

    // 0x1421d9462: or rdx, r15
    rdx = v8592;

    // 0x1421d9465: or rdx, rbx
    rdx = v8594;

    // 0x1421d9468: imul rcx, rdx
    rcx = v8560;

    // 0x1421d946c: mov rsi, rdx
    rsi = v8601;

    // 0x1421d946f: add rcx, r12
    rcx = t222;

    // 0x1421d9484: add rax, rcx
    rax = t223;

    // 0x1421d9495: mov r8, r10
    r8 = v8449;

    // 0x1421d94a5: imul rax, rsi
    rax = v8639;

    // 0x1421d94a9: mov r10, rsi
    r10 = v8612;

    // 0x1421d94b0: add rdx, rax
    rdx = t224;

    // 0x1421d94b7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v2991;

    // 0x1421d94be: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8012;

    // 0x1421d94c2: sub rcx, rsi
    rcx = t225;

    // 0x1421d94cf: add rax, rcx
    rax = t226;

    // 0x1421d94d2: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v2904;

    // 0x1421d94d9: or rdx, r14
    rdx = v8583;

    // 0x1421d94dc: or rdx, qword ptr [rbp - 0x10]
    rdx = v6289;

    // 0x1421d94e0: or rdx, r11
    rdx = t227;

    // 0x1421d94e3: mov rcx, rdx
    rcx = v8739;

    // 0x1421d94e6: mov r12, rdx
    r12 = v8739;

    // 0x1421d94e9: imul rcx, rax
    rcx = t228;

    // 0x1421d9502: sub rdx, rcx
    rdx = t229;

    // 0x1421d950f: add rdi, rdx
    rdi = t230;

    // 0x1421d9512: sub rax, rcx
    rax = t231;

    // 0x1421d9515: add rcx, rsi
    rcx = t232;

    // 0x1421d951c: sub rax, rdi
    rax = v8786;

    // 0x1421d951f: add rcx, rdi
    rcx = v8794;

    // 0x1421d952c: add rdx, rcx
    rdx = t233;

    // 0x1421d9533: add rdx, rax
    rdx = v8824;

    // 0x1421d9566: mov rbx, r8
    rbx = v8653;

    // 0x1421d9576: imul rcx, r10
    rcx = v8863;

    // 0x1421d9587: mov rdi, qword ptr [rbp - 0x1e8]
    rdi = v3041;

    // 0x1421d9596: mov r8, qword ptr [rbp - 0x1f0]
    r8 = v3054;

    // 0x1421d95a7: mov edx, dword ptr [rbp - 0x38]
    rdx = t234;

    // 0x1421d95aa: and dl, byte ptr [rbp - 1]
    rdx = t235;

    // 0x1421d95ad: and dl, byte ptr [rbp - 0x68]
    rdx = t236;

    // 0x1421d95b3: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7218;

    // 0x1421d95b9: mov rdx, r15
    rdx = v8592;

    // 0x1421d95bc: mov r10, qword ptr [rbp - 0x20]
    r10 = v8568;

    // 0x1421d95c9: or rsi, rdx
    rsi = v8979;

    // 0x1421d95cc: mov rdx, r8
    rdx = v8919;

    // 0x1421d95cf: imul rdx, rsi
    rdx = v8993;

    // 0x1421d95d3: imul rsi, rdi
    rsi = v8907;

    // 0x1421d95f5: mov rax, qword ptr [rbp - 0x128]
    rax = v3712;

    // 0x1421d9614: or r11, rax
    r11 = v9086;

    // 0x1421d9617: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5545;

    // 0x1421d961e: mov r8, rdx
    r8 = v9100;

    // 0x1421d9621: mov r9, qword ptr [rbp - 0xe8]
    r9 = v3067;

    // 0x1421d9628: sub r8, r9
    r8 = t237;

    // 0x1421d962b: mov rdi, qword ptr [rbp - 0x70]
    rdi = v5949;

    // 0x1421d962f: imul r8, rdi
    r8 = v9106;

    // 0x1421d9645: lea rsi, [r9 + r8]
    rsi = t238;

    // 0x1421d964d: sub r11, rsi
    r11 = t239;

    // 0x1421d9650: imul r11, qword ptr [rbp - 0x28]
    r11 = v9141;

    // 0x1421d9655: add r8, r11
    r8 = t240;

    // 0x1421d9658: neg r8
    r8 = t241;

    // 0x1421d965b: mov rsi, r8
    rsi = v9161;

    // 0x1421d965e: sub rsi, r9
    rsi = t242;

    // 0x1421d9661: add rsi, rcx
    rsi = v9171;

    // 0x1421d9668: imul r9, rax
    r9 = t243;

    // 0x1421d9673: mov r13, qword ptr [rbp - 0xc0]
    r13 = v3132;

    // 0x1421d967a: sub r13, rdx
    r13 = v9213;

    // 0x1421d967d: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3158;

    // 0x1421d9684: sub r9, rdx
    r9 = v9223;

    // 0x1421d9687: imul r12, r13
    r12 = t244;

    // 0x1421d968b: lea rax, [r12 + rdx]
    rax = v9233;

    // 0x1421d9693: sub r9, r12
    r9 = t245;

    // 0x1421d9696: sub r13, r12
    r13 = t246;

    // 0x1421d9699: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3231;

    // 0x1421d96a0: or r14, rcx
    r14 = v9266;

    // 0x1421d96aa: mov r14, rcx
    r14 = v9286;

    // 0x1421d96bb: sub rax, qword ptr [rbp - 0x98]
    rax = t247;

    // 0x1421d96cc: add rcx, rax
    rcx = t248;

    // 0x1421d96dd: add rax, qword ptr [rbp - 0x1a8]
    rax = t249;

    // 0x1421d96e4: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6289;

    // 0x1421d96e8: imul rax, rsi
    rax = t250;

    // 0x1421d96ec: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6786;

    // 0x1421d96f3: sub rdx, rax
    rdx = t251;

    // 0x1421d9700: add r15, rdx
    r15 = t252;

    // 0x1421d9703: mov r10, qword ptr [rbp - 0x50]
    r10 = v6715;

    // 0x1421d9707: imul r15, r10
    r15 = t253;

    // 0x1421d970b: add r15, rax
    r15 = t254;

    // 0x1421d9718: sub rdx, r15
    rdx = t255;

    // 0x1421d971b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7003;

    // 0x1421d972a: mov rax, qword ptr [rbp - 0x48]
    rax = v7452;

    // 0x1421d972e: sub rax, r15
    rax = t256;

    // 0x1421d9731: sub rax, rdx
    rax = v9409;

    // 0x1421d973e: add rdx, rax
    rdx = t257;

    // 0x1421d974f: imul rbx, rdi
    rbx = v9446;

    // 0x1421d9760: imul rdx, qword ptr [rbp - 0x28]
    rdx = v9454;

    // 0x1421d9769: mov rax, rsi
    rax = v9340;

    // 0x1421d976c: mov r12, qword ptr [rbp - 0x30]
    r12 = v9179;

    // 0x1421d9770: imul r12, rsi
    r12 = t258;

    // 0x1421d9778: and r14d, eax
    r14 = t259;

    // 0x1421d978b: imul rdx, rsi
    rdx = t260;

    // 0x1421d9793: mov rdi, r8
    rdi = v9161;

    // 0x1421d9796: sub rdi, r12
    rdi = t261;

    // 0x1421d97a0: mov rax, qword ptr [rbp - 0xa8]
    rax = v6603;

    // 0x1421d97a7: imul rdi, rax
    rdi = v9530;

    // 0x1421d97ab: sub rbx, rdx
    rbx = t262;

    // 0x1421d97b8: add r8, rbx
    r8 = t263;

    // 0x1421d97bb: imul r8, rax
    r8 = v9565;

    // 0x1421d97ce: sub r13, r9
    r13 = v9258;

    // 0x1421d97d1: mov rdx, qword ptr [rbp - 0x58]
    rdx = v7516;

    // 0x1421d97d9: or r14d, r10d
    r14 = t264;

    // 0x1421d97dc: imul r14, qword ptr [rbp - 0x98]
    r14 = t265;

    // 0x1421d97ee: imul rsi, r14
    rsi = t266;

    // 0x1421d97f2: mov rax, qword ptr [rbp - 0x18]
    rax = v9311;

    // 0x1421d97f6: add rax, rsi
    rax = t267;

    // 0x1421d9801: mov r9, rcx
    r9 = v9390;

    // 0x1421d9804: sub rsi, rax
    rsi = v9631;

    // 0x1421d980b: mov rax, qword ptr [rbp - 0x20]
    rax = v9427;

    // 0x1421d9817: mov rcx, rdx
    rcx = v9611;

    // 0x1421d981a: sub rbx, r8
    rbx = t268;

    // 0x1421d9827: add rax, rbx
    rax = t269;

    // 0x1421d982a: imul rax, r10
    rax = t270;

    // 0x1421d9832: mov rdx, r10
    rdx = v9366;

    // 0x1421d9835: sub rbx, rax
    rbx = t271;

    // 0x1421d9842: add r10, rbx
    r10 = t272;

    // 0x1421d9849: sub rbx, r10
    rbx = v9728;

    // 0x1421d9850: or rcx, r9
    rcx = v9660;

    // 0x1421d9853: add r11, qword ptr [rbp - 0x40]
    r11 = t273;

    // 0x1421d9857: add r11, r12
    r11 = t274;

    // 0x1421d985a: mov r9, qword ptr [rbp - 0xe8]
    r9 = v9198;

    // 0x1421d9861: mov rax, qword ptr [rbp - 0xb8]
    rax = v9530;

    // 0x1421d9868: add r9, rax
    r9 = t275;

    // 0x1421d986b: sub r9, rdi
    r9 = t276;

    // 0x1421d9871: add r11, rdi
    r11 = t277;

    // 0x1421d9874: imul r9, rdx
    r9 = t278;

    // 0x1421d9878: sub rax, r9
    rax = t279;

    // 0x1421d987b: add r11, r9
    r11 = t280;

    // 0x1421d9882: add r11, rax
    r11 = v9833;

    // 0x1421d9885: mov r12, qword ptr [rbp - 0x120]
    r12 = v2673;

    // 0x1421d9894: mov r8, qword ptr [rbp - 0x78]
    r8 = v9268;

    // 0x1421d9898: or r8, rdx
    r8 = v9726;

    // 0x1421d989b: or r8, rcx
    r8 = v9868;

    // 0x1421d989e: mov r9, r8
    r9 = v9875;

    // 0x1421d98a1: mov rdi, qword ptr [rbp - 0x130]
    rdi = v3080;

    // 0x1421d98a8: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v5243;

    // 0x1421d98b2: imul rdi, r9
    rdi = t281;

    // 0x1421d98b6: add rdi, r8
    rdi = t282;

    // 0x1421d98cb: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3024;

    // 0x1421d98ee: mov r9, qword ptr [rbp - 0x140]
    r9 = v3106;

    // 0x1421d98f5: add r11, r9
    r11 = t283;

    // 0x1421d98f8: add r11, r8
    r11 = t284;

    // 0x1421d98fb: imul r11, qword ptr [rbp - 0x80]
    r11 = v9945;

    // 0x1421d990d: add r8, r11
    r8 = t285;

    // 0x1421d9918: mov rdi, qword ptr [rbp - 0x38]
    rdi = v9237;

    // 0x1421d991c: add rdi, qword ptr [rbp - 0xc0]
    rdi = v9986;

    // 0x1421d9923: add r13, rdi
    r13 = v9988;

    // 0x1421d9938: imul rdi, r14
    rdi = t286;

    // 0x1421d993c: add rdi, qword ptr [rbp - 0x98]
    rdi = t287;

    // 0x1421d9943: add rdi, qword ptr [rbp - 0x18]
    rdi = v10021;

    // 0x1421d9947: add rsi, rdi
    rsi = v10029;

    // 0x1421d9952: mov rax, qword ptr [rbp - 0xd8]
    rax = v3158;

    // 0x1421d9959: sub r9, rax
    r9 = t288;

    // 0x1421d995c: mov r8, qword ptr [rbp - 0x70]
    r8 = v5949;

    // 0x1421d9960: imul r9, r8
    r9 = v10058;

    // 0x1421d9964: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v5129;

    // 0x1421d996b: sub rdi, rax
    rdi = t289;

    // 0x1421d996e: sub rdi, r9
    rdi = t290;

    // 0x1421d9971: imul rdi, qword ptr [rbp - 0x90]
    rdi = t291;

    // 0x1421d9979: add rdi, r9
    rdi = t292;

    // 0x1421d997c: or rcx, qword ptr [rbp - 0x88]
    rcx = v8407;

    // 0x1421d9983: add rax, rdi
    rax = t293;

    // 0x1421d9986: neg rdi
    rdi = t294;

    // 0x1421d9989: imul rdi, rcx
    rdi = t295;

    // 0x1421d998d: add rdi, rax
    rdi = t296;

    // 0x1421d9998: add r15, qword ptr [rbp - 0x148]
    r15 = t297;

    // 0x1421d999f: add r15, qword ptr [rbp - 0x68]
    r15 = v10148;

    // 0x1421d99ad: add rax, r15
    rax = t298;

    // 0x1421d99b0: add rax, qword ptr [rbp - 0x20]
    rax = v10166;

    // 0x1421d99c6: imul rax, r8
    rax = v10193;

    // 0x1421d99d5: add rax, qword ptr [rbp - 0x30]
    rax = t299;

    // 0x1421d99d9: add rax, qword ptr [rbp - 0x28]
    rax = t300;

    // 0x1421d99dd: add rax, qword ptr [rbp - 0x10]
    rax = t301;

    // 0x1421d99e1: add rax, r10
    rax = v10231;

    // 0x1421d99e4: add rax, rbx
    rax = v10239;

    // 0x1421d99f1: add rcx, rax
    rcx = t302;

    // 0x1421d99f4: add rcx, qword ptr [rbp - 0x60]
    rcx = t303;

    // 0x1421d99ff: pop rbp
    rbp = v2057;

    // 0x140492bd1: mov rsp, r12
    rsp = v9853;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8301;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8539;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8614;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8682;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8836;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9845;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9900;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9967;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9996;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10037;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10129;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140492be1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t304;
    *(uint8_t*)0x7fff001fee4e = t305;
    *(uint8_t*)0x7fff001fee4d = t306;
    *(uint8_t*)0x7fff001fee4c = t307;
    *(uint8_t*)0x7fff001fee4b = t308;
    *(uint8_t*)0x7fff001fee4a = t309;
    *(uint8_t*)0x7fff001fee49 = t310;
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
    *(uint8_t*)0x7fff001fee77 = t311;
    *(uint8_t*)0x7fff001fee76 = t312;
    *(uint8_t*)0x7fff001fee75 = t313;
    *(uint8_t*)0x7fff001fee74 = t314;
    *(uint8_t*)0x7fff001fee73 = t315;
    *(uint8_t*)0x7fff001fee72 = t316;
    *(uint8_t*)0x7fff001fee71 = t317;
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
    *(uint8_t*)0x7fff001fee97 = t318;
    *(uint8_t*)0x7fff001fee96 = t319;
    *(uint8_t*)0x7fff001fee95 = t320;
    *(uint8_t*)0x7fff001fee94 = t321;
    *(uint8_t*)0x7fff001fee93 = t322;
    *(uint8_t*)0x7fff001fee92 = t323;
    *(uint8_t*)0x7fff001fee91 = t324;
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
    *(uint8_t*)0x7fff001feecf = t325;
    *(uint8_t*)0x7fff001feece = t326;
    *(uint8_t*)0x7fff001feecd = t327;
    *(uint8_t*)0x7fff001feecc = t328;
    *(uint8_t*)0x7fff001feecb = t329;
    *(uint8_t*)0x7fff001feeca = t330;
    *(uint8_t*)0x7fff001feec9 = t331;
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
    *(uint8_t*)0x7fff001fee27 = t332;
    *(uint8_t*)0x7fff001fee26 = t333;
    *(uint8_t*)0x7fff001fee25 = t334;
    *(uint8_t*)0x7fff001fee24 = t335;
    *(uint8_t*)0x7fff001fee23 = t336;
    *(uint8_t*)0x7fff001fee22 = t337;
    *(uint8_t*)0x7fff001fee21 = t338;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t339;
    *(uint8_t*)0x7fff001fef2e = t340;
    *(uint8_t*)0x7fff001fef2d = t341;
    *(uint8_t*)0x7fff001fef2c = t342;
    *(uint8_t*)0x7fff001fef2b = t343;
    *(uint8_t*)0x7fff001fef2a = t344;
    *(uint8_t*)0x7fff001fef29 = t345;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t346;
    *(uint8_t*)0x7fff001fef3e = t347;
    *(uint8_t*)0x7fff001fef3d = t348;
    *(uint8_t*)0x7fff001fef3c = t349;
    *(uint8_t*)0x7fff001fef3b = t350;
    *(uint8_t*)0x7fff001fef3a = t351;
    *(uint8_t*)0x7fff001fef39 = t352;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t353;
    *(uint8_t*)0x7fff001fef46 = t354;
    *(uint8_t*)0x7fff001fef45 = t355;
    *(uint8_t*)0x7fff001fef44 = t356;
    *(uint8_t*)0x7fff001fef43 = t357;
    *(uint8_t*)0x7fff001fef42 = t358;
    *(uint8_t*)0x7fff001fef41 = t359;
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
    *(uint8_t*)0x7fff001fef67 = t360;
    *(uint8_t*)0x7fff001fef66 = t361;
    *(uint8_t*)0x7fff001fef65 = t362;
    *(uint8_t*)0x7fff001fef64 = t363;
    *(uint8_t*)0x7fff001fef63 = t364;
    *(uint8_t*)0x7fff001fef62 = t365;
    *(uint8_t*)0x7fff001fef61 = t366;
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
    *(uint8_t*)0x7fff001fef97 = t367;
    *(uint8_t*)0x7fff001fef96 = t368;
    *(uint8_t*)0x7fff001fef95 = t369;
    *(uint8_t*)0x7fff001fef94 = t370;
    *(uint8_t*)0x7fff001fef93 = t371;
    *(uint8_t*)0x7fff001fef92 = t372;
    *(uint8_t*)0x7fff001fef91 = t373;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t374;
    *(uint8_t*)0x7fff001fef9e = t375;
    *(uint8_t*)0x7fff001fef9d = t376;
    *(uint8_t*)0x7fff001fef9c = t377;
    *(uint8_t*)0x7fff001fef9b = t378;
    *(uint8_t*)0x7fff001fef9a = t379;
    *(uint8_t*)0x7fff001fef99 = t380;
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
    *(uint8_t*)0x7fff001fefb7 = t381;
    *(uint8_t*)0x7fff001fefb6 = t382;
    *(uint8_t*)0x7fff001fefb5 = t383;
    *(uint8_t*)0x7fff001fefb4 = t384;
    *(uint8_t*)0x7fff001fefb3 = t385;
    *(uint8_t*)0x7fff001fefb2 = t386;
    *(uint8_t*)0x7fff001fefb1 = t387;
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

    // 0x1403a4233: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142a59427: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142a59438: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421d80eb: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421d80fa: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xc2;
    *(uint8_t*)0x7fff001fecee = 0x91;
    *(uint8_t*)0x7fff001feced = 0x1e;
    *(uint8_t*)0x7fff001fecec = 0x7f;
    *(uint8_t*)0x7fff001feceb = 0xa3;
    *(uint8_t*)0x7fff001fecea = 0xfe;
    *(uint8_t*)0x7fff001fece9 = 0xca;
    *(uint64_t*)0x7fff001fece8 = v2792;

    // 0x1421d8106: mov qword ptr [rbp - 0x110], r9
    *(uint8_t*)0x7fff001fed27 = t388;
    *(uint8_t*)0x7fff001fed26 = t389;
    *(uint8_t*)0x7fff001fed25 = t390;
    *(uint8_t*)0x7fff001fed24 = t391;
    *(uint8_t*)0x7fff001fed23 = t392;
    *(uint8_t*)0x7fff001fed22 = t393;
    *(uint8_t*)0x7fff001fed21 = t394;
    *(uint64_t*)0x7fff001fed20 = v2805;

    // 0x1421d8112: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t395;
    *(uint8_t*)0x7fff001fec56 = t396;
    *(uint8_t*)0x7fff001fec55 = t397;
    *(uint8_t*)0x7fff001fec54 = t398;
    *(uint8_t*)0x7fff001fec53 = t399;
    *(uint8_t*)0x7fff001fec52 = t400;
    *(uint8_t*)0x7fff001fec51 = t401;
    *(uint64_t*)0x7fff001fec50 = v2818;

    // 0x1421d811e: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x1421d812a: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t402;
    *(uint8_t*)0x7fff001fee16 = t403;
    *(uint8_t*)0x7fff001fee15 = t404;
    *(uint8_t*)0x7fff001fee14 = t405;
    *(uint8_t*)0x7fff001fee13 = t406;
    *(uint8_t*)0x7fff001fee12 = t407;
    *(uint8_t*)0x7fff001fee11 = t408;
    *(uint64_t*)0x7fff001fee10 = v2844;

    // 0x1421d8154: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = t409;
    *(uint8_t*)0x7fff001fec76 = t410;
    *(uint8_t*)0x7fff001fec75 = t411;
    *(uint8_t*)0x7fff001fec74 = t412;
    *(uint8_t*)0x7fff001fec73 = t413;
    *(uint8_t*)0x7fff001fec72 = t414;
    *(uint8_t*)0x7fff001fec71 = t415;
    *(uint64_t*)0x7fff001fec70 = v2870;

    // 0x1421d8167: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x35fb839cbc028baf;

    // 0x1421d8170: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2904;

    // 0x1421d8183: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x35fb839cbc028bb0;

    // 0x1421d818c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2936;

    // 0x1421d81c0: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t416;
    *(uint8_t*)0x7fff001fecfe = t417;
    *(uint8_t*)0x7fff001fecfd = t418;
    *(uint8_t*)0x7fff001fecfc = t419;
    *(uint8_t*)0x7fff001fecfb = t420;
    *(uint8_t*)0x7fff001fecfa = t421;
    *(uint8_t*)0x7fff001fecf9 = t422;
    *(uint64_t*)0x7fff001fecf8 = v2991;

    // 0x1421d81d9: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xf0;
    *(uint64_t*)0x7fff001fed50 = v3024;

    // 0x1421d81f9: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3041;

    // 0x1421d8208: mov qword ptr [rbp - 0x1f0], rcx
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3054;

    // 0x1421d8217: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t423;
    *(uint8_t*)0x7fff001fed4e = t424;
    *(uint8_t*)0x7fff001fed4d = t425;
    *(uint8_t*)0x7fff001fed4c = t426;
    *(uint8_t*)0x7fff001fed4b = t427;
    *(uint8_t*)0x7fff001fed4a = t428;
    *(uint8_t*)0x7fff001fed49 = t429;
    *(uint64_t*)0x7fff001fed48 = v3067;

    // 0x1421d8226: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3080;

    // 0x1421d8235: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = t430;
    *(uint8_t*)0x7fff001fec86 = t431;
    *(uint8_t*)0x7fff001fec85 = t432;
    *(uint8_t*)0x7fff001fec84 = t433;
    *(uint8_t*)0x7fff001fec83 = t434;
    *(uint8_t*)0x7fff001fec82 = t435;
    *(uint8_t*)0x7fff001fec81 = t436;
    *(uint64_t*)0x7fff001fec80 = v3093;

    // 0x1421d8244: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t437;
    *(uint8_t*)0x7fff001fecf6 = t438;
    *(uint8_t*)0x7fff001fecf5 = t439;
    *(uint8_t*)0x7fff001fecf4 = t440;
    *(uint8_t*)0x7fff001fecf3 = t441;
    *(uint8_t*)0x7fff001fecf2 = t442;
    *(uint8_t*)0x7fff001fecf1 = t443;
    *(uint64_t*)0x7fff001fecf0 = v3106;

    // 0x1421d8253: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t444;
    *(uint8_t*)0x7fff001fec7e = t445;
    *(uint8_t*)0x7fff001fec7d = t446;
    *(uint8_t*)0x7fff001fec7c = t447;
    *(uint8_t*)0x7fff001fec7b = t448;
    *(uint8_t*)0x7fff001fec7a = t449;
    *(uint8_t*)0x7fff001fec79 = t450;
    *(uint64_t*)0x7fff001fec78 = v3119;

    // 0x1421d8262: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t451;
    *(uint8_t*)0x7fff001fed76 = t452;
    *(uint8_t*)0x7fff001fed75 = t453;
    *(uint8_t*)0x7fff001fed74 = t454;
    *(uint8_t*)0x7fff001fed73 = t455;
    *(uint8_t*)0x7fff001fed72 = t456;
    *(uint8_t*)0x7fff001fed71 = t457;
    *(uint64_t*)0x7fff001fed70 = v3132;

    // 0x1421d8271: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t458;
    *(uint8_t*)0x7fff001fed9e = t459;
    *(uint8_t*)0x7fff001fed9d = t460;
    *(uint8_t*)0x7fff001fed9c = t461;
    *(uint8_t*)0x7fff001fed9b = t462;
    *(uint8_t*)0x7fff001fed9a = t463;
    *(uint8_t*)0x7fff001fed99 = t464;
    *(uint64_t*)0x7fff001fed98 = v3145;

    // 0x1421d8280: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t465;
    *(uint8_t*)0x7fff001fed5e = t466;
    *(uint8_t*)0x7fff001fed5d = t467;
    *(uint8_t*)0x7fff001fed5c = t468;
    *(uint8_t*)0x7fff001fed5b = t469;
    *(uint8_t*)0x7fff001fed5a = t470;
    *(uint8_t*)0x7fff001fed59 = t471;
    *(uint64_t*)0x7fff001fed58 = v3158;

    // 0x1421d82cc: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x969ed78d19db23d;

    // 0x1421d82d3: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3231;

    // 0x1421d82e6: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x969ed78d19db23e;

    // 0x1421d82ed: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v3261;

    // 0x1421d82fb: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v3039;

    // 0x1421d832f: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3353;

    // 0x1421d83c5: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v3173;

    // 0x1421d83fb: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v3498;

    // 0x1421d8451: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d8462: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3712;

    // 0x1421d847a: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3729;

    // 0x1421d84b8: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v3814;

    // 0x1421d84d4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3853;

    // 0x1421d84e7: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeb2c1ba469abbc4b;

    // 0x1421d84ed: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3885;

    // 0x1421d8500: cmp r11, rax
    *(bytes<0>*)<sym> = 0xeb2c1ba469abbc4c;

    // 0x1421d8506: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3915;

    // 0x1421d8534: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3959;

    // 0x1421d8555: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3997;

    // 0x1421d8576: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4035;

    // 0x1421d8597: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4073;

    // 0x1421d85b8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4111;

    // 0x1421d85d9: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4149;

    // 0x1421d85fa: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4187;

    // 0x1421d861b: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4225;

    // 0x1421d863f: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4263;

    // 0x1421d8669: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4311;

    // 0x1421d8687: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x49;
    *(uint8_t*)0x7fff001fecb6 = 0x8d;
    *(uint8_t*)0x7fff001fecb5 = 0xcc;
    *(uint8_t*)0x7fff001fecb4 = 0x64;
    *(uint8_t*)0x7fff001fecb3 = 0x6e;
    *(uint8_t*)0x7fff001fecb2 = 0x28;
    *(uint8_t*)0x7fff001fecb1 = 0x4d;
    *(uint64_t*)0x7fff001fecb0 = v4341;

    // 0x1421d8723: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x7f;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x1f;
    *(uint8_t*)0x7fff001feca9 = 0xf0;
    *(uint64_t*)0x7fff001feca8 = v4536;

    // 0x1421d873a: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4565;

    // 0x1421d8748: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x9c;
    *(uint8_t*)0x7fff001fed2e = 0xf5;
    *(uint8_t*)0x7fff001fed2d = 0xa3;
    *(uint8_t*)0x7fff001fed2c = 0x71;
    *(uint8_t*)0x7fff001fed2b = 0x45;
    *(uint8_t*)0x7fff001fed2a = 0xa6;
    *(uint8_t*)0x7fff001fed29 = 0x14;
    *(uint64_t*)0x7fff001fed28 = v2857;

    // 0x1421d8799: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xee;
    *(uint64_t*)0x7fff001fed10 = v2673;

    // 0x1421d87b5: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v4697;

    // 0x1421d881e: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4836;

    // 0x1421d882a: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v4853;

    // 0x1421d8836: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4870;

    // 0x1421d8842: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v4887;

    // 0x1421d884e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4904;

    // 0x1421d885a: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4921;

    // 0x1421d8866: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4938;

    // 0x1421d8875: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4955;

    // 0x1421d8887: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4972;

    // 0x1421d8896: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v4989;

    // 0x1421d88a2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5006;

    // 0x1421d88d4: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v5034;

    // 0x1421d88e2: cmp qword ptr [rbp - 0xd0], r8
    *(bytes<0>*)<sym> = v4697;

    // 0x1421d88ed: cmp rdx, r8
    *(bytes<0>*)<sym> = v5034;

    // 0x1421d88f3: mov qword ptr [rbp - 0x198], r15
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5106;

    // 0x1421d890c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v5129;

    // 0x1421d892e: cmp rdi, rcx
    *(bytes<0>*)<sym> = v5052;

    // 0x1421d8937: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421d8960: mov qword ptr [rbp - 0x1d0], r11
    *(uint8_t*)0x7fff001fec67 = 0xc;
    *(uint8_t*)0x7fff001fec66 = 0x63;
    *(uint8_t*)0x7fff001fec65 = 0x99;
    *(uint8_t*)0x7fff001fec64 = 0x94;
    *(uint8_t*)0x7fff001fec63 = 0xab;
    *(uint8_t*)0x7fff001fec62 = 0xd0;
    *(uint8_t*)0x7fff001fec61 = 0x59;
    *(uint64_t*)0x7fff001fec60 = v5243;

    // 0x1421d89bb: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0xc;
    *(uint8_t*)0x7fff001fecbe = 0x63;
    *(uint8_t*)0x7fff001fecbd = 0x99;
    *(uint8_t*)0x7fff001fecbc = 0x94;
    *(uint8_t*)0x7fff001fecbb = 0xab;
    *(uint8_t*)0x7fff001fecba = 0xd0;
    *(uint8_t*)0x7fff001fecb9 = 0x59;
    *(uint64_t*)0x7fff001fecb8 = v5355;

    // 0x1421d8adf: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5545;

    // 0x1421d8b26: mov qword ptr [rbp - 0x160], rbx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v5739;

    // 0x1421d8b31: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5754;

    // 0x1421d8b3c: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v5769;

    // 0x1421d8b55: mov dword ptr [rbp - 0xec], edx
    *(uint8_t*)0x7fff001fed47 = 0x34;
    *(uint8_t*)0x7fff001fed46 = 0xd8;
    *(uint8_t*)0x7fff001fed45 = 0xcf;
    *(uint8_t*)0x7fff001fed44 = 0x3d;
    *(uint32_t*)0x7fff001fed44 = 0x34d8cf3d;

    // 0x1421d8b9c: cmp r8, rax
    *(bytes<0>*)<sym> = 0x6286390f6263117c;

    // 0x1421d8be1: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5949;

    // 0x1421d8cb4: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6198;

    // 0x1421d8cfa: and r8d, r11d
    *(bytes<0>*)<sym> = t472;

    // 0x1421d8cfd: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t473;
    *(uint8_t*)0x7fff001fee26 = t474;
    *(uint8_t*)0x7fff001fee25 = t475;
    *(uint8_t*)0x7fff001fee24 = t476;
    *(uint8_t*)0x7fff001fee23 = t477;
    *(uint8_t*)0x7fff001fee22 = t478;
    *(uint8_t*)0x7fff001fee21 = t479;
    *(uint64_t*)0x7fff001fee20 = v6289;

    // 0x1421d8d0b: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = t480;
    *(uint8_t*)0x7fff001fec8e = t481;
    *(uint8_t*)0x7fff001fec8d = t482;
    *(uint8_t*)0x7fff001fec8c = t483;
    *(uint8_t*)0x7fff001fec8b = t484;
    *(uint8_t*)0x7fff001fec8a = t485;
    *(uint8_t*)0x7fff001fec89 = t486;
    *(uint64_t*)0x7fff001fec88 = v6318;

    // 0x1421d8de9: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = 0x64;

    // 0x1421d8e06: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6603;

    // 0x1421d8e56: cmp r8, rcx
    *(bytes<0>*)<sym> = t487;

    // 0x1421d8e62: movzx ecx, bl
    *(bytes<0>*)<sym> = t488;
    *(bytes<0>*)<sym> = t489;

    // 0x1421d8e65: and esi, ecx
    *(bytes<0>*)<sym> = t490;

    // 0x1421d8e6a: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t491;
    *(uint8_t*)0x7fff001fede6 = t492;
    *(uint8_t*)0x7fff001fede5 = t493;
    *(uint8_t*)0x7fff001fede4 = t494;
    *(uint8_t*)0x7fff001fede3 = t495;
    *(uint8_t*)0x7fff001fede2 = t496;
    *(uint8_t*)0x7fff001fede1 = t497;
    *(uint64_t*)0x7fff001fede0 = v6715;

    // 0x1421d8e9d: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t498;
    *(uint8_t*)0x7fff001feca6 = t499;
    *(uint8_t*)0x7fff001feca5 = t500;
    *(uint8_t*)0x7fff001feca4 = t501;
    *(uint8_t*)0x7fff001feca3 = t502;
    *(uint8_t*)0x7fff001feca2 = t503;
    *(uint8_t*)0x7fff001feca1 = t504;
    *(uint64_t*)0x7fff001feca0 = v6786;

    // 0x1421d8eaa: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t505;
    *(uint8_t*)0x7fff001fece6 = t506;
    *(uint8_t*)0x7fff001fece5 = t507;
    *(uint8_t*)0x7fff001fece4 = t508;
    *(uint8_t*)0x7fff001fece3 = t509;
    *(uint8_t*)0x7fff001fece2 = t510;
    *(uint8_t*)0x7fff001fece1 = t511;
    *(uint64_t*)0x7fff001fece0 = v6376;

    // 0x1421d8eba: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = t512;
    *(uint8_t*)0x7fff001fecde = t513;
    *(uint8_t*)0x7fff001fecdd = t514;
    *(uint8_t*)0x7fff001fecdc = t515;
    *(uint8_t*)0x7fff001fecdb = t516;
    *(uint8_t*)0x7fff001fecda = t517;
    *(uint8_t*)0x7fff001fecd9 = t518;
    *(uint64_t*)0x7fff001fecd8 = v6620;

    // 0x1421d8f55: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7003;

    // 0x1421d8f70: cmp rbx, rcx
    *(bytes<0>*)<sym> = t519;

    // 0x1421d8f85: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed37 = t520;
    *(uint8_t*)0x7fff001fed36 = t521;
    *(uint8_t*)0x7fff001fed35 = t522;
    *(uint8_t*)0x7fff001fed34 = t523;
    *(uint8_t*)0x7fff001fed33 = t524;
    *(uint8_t*)0x7fff001fed32 = t525;
    *(uint8_t*)0x7fff001fed31 = t526;
    *(uint64_t*)0x7fff001fed30 = v7045;

    // 0x1421d8f8c: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = t527;
    *(uint8_t*)0x7fff001fee2f = t527;

    // 0x1421d8fbc: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001fed37 = t528;
    *(uint8_t*)0x7fff001fed36 = t529;
    *(uint8_t*)0x7fff001fed35 = t530;
    *(uint8_t*)0x7fff001fed34 = t531;
    *(uint8_t*)0x7fff001fed33 = t532;
    *(uint8_t*)0x7fff001fed32 = t533;
    *(uint8_t*)0x7fff001fed31 = t534;
    *(uint64_t*)0x7fff001fed30 = v7110;

    // 0x1421d8fcb: mov qword ptr [r15 + r8], rcx
    *(uint8_t*)0x7fff001fed37 = t535;
    *(uint8_t*)0x7fff001fed36 = t536;
    *(uint8_t*)0x7fff001fed35 = t537;
    *(uint8_t*)0x7fff001fed34 = t538;
    *(uint8_t*)0x7fff001fed33 = t539;
    *(uint8_t*)0x7fff001fed32 = t540;
    *(uint8_t*)0x7fff001fed31 = t541;
    *(uint64_t*)0x7fff001fed30 = v7123;

    // 0x1421d8fe6: cmp r11, rcx
    *(bytes<0>*)<sym> = t542;

    // 0x1421d8ff4: mov qword ptr [rsi + r8], rcx
    *(uint64_t*)0x7fff001fed30 = v7173;

    // 0x1421d9003: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed37 = t543;
    *(uint8_t*)0x7fff001fed36 = t544;
    *(uint8_t*)0x7fff001fed35 = t545;
    *(uint8_t*)0x7fff001fed34 = t546;
    *(uint8_t*)0x7fff001fed33 = t547;
    *(uint8_t*)0x7fff001fed32 = t548;
    *(uint8_t*)0x7fff001fed31 = t549;
    *(uint64_t*)0x7fff001fed30 = v7188;

    // 0x1421d9012: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed37 = t550;
    *(uint8_t*)0x7fff001fed36 = t551;
    *(uint8_t*)0x7fff001fed35 = t552;
    *(uint8_t*)0x7fff001fed34 = t553;
    *(uint8_t*)0x7fff001fed33 = t554;
    *(uint8_t*)0x7fff001fed32 = t555;
    *(uint8_t*)0x7fff001fed31 = t556;
    *(uint64_t*)0x7fff001fed30 = v7203;

    // 0x1421d901a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7218;

    // 0x1421d904e: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed37 = t557;
    *(uint8_t*)0x7fff001fed36 = t558;
    *(uint8_t*)0x7fff001fed35 = t559;
    *(uint8_t*)0x7fff001fed34 = t560;
    *(uint8_t*)0x7fff001fed33 = t561;
    *(uint8_t*)0x7fff001fed32 = t562;
    *(uint8_t*)0x7fff001fed31 = t563;
    *(uint64_t*)0x7fff001fed30 = v7271;

    // 0x1421d9059: mov edi, edx
    *(bytes<0>*)<sym> = t564;

    // 0x1421d9070: cmp rbx, rcx
    *(bytes<0>*)<sym> = t565;

    // 0x1421d9081: mov qword ptr [rsi + r8], rcx
    *(uint8_t*)0x7fff001fed37 = t566;
    *(uint8_t*)0x7fff001fed36 = t567;
    *(uint8_t*)0x7fff001fed35 = t568;
    *(uint8_t*)0x7fff001fed34 = t569;
    *(uint8_t*)0x7fff001fed33 = t570;
    *(uint8_t*)0x7fff001fed32 = t571;
    *(uint8_t*)0x7fff001fed31 = t572;
    *(uint64_t*)0x7fff001fed30 = v7338;

    // 0x1421d9088: mov r11d, edx
    *(bytes<0>*)<sym> = t573;

    // 0x1421d908b: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = t573;

    // 0x1421d90ca: mov qword ptr [rcx + r8], rsi
    *(uint64_t*)0x7fff001fed30 = v7428;

    // 0x1421d90d8: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = t574;
    *(uint8_t*)0x7fff001fedee = t575;
    *(uint8_t*)0x7fff001feded = t576;
    *(uint8_t*)0x7fff001fedec = t577;
    *(uint8_t*)0x7fff001fedeb = t578;
    *(uint8_t*)0x7fff001fedea = t579;
    *(uint8_t*)0x7fff001fede9 = t580;
    *(uint64_t*)0x7fff001fede8 = v7452;

    // 0x1421d9107: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7516;

    // 0x1421d9112: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t581;
    *(uint8_t*)0x7fff001fedd6 = t582;
    *(uint8_t*)0x7fff001fedd5 = t583;
    *(uint8_t*)0x7fff001fedd4 = t584;
    *(uint8_t*)0x7fff001fedd3 = t585;
    *(uint8_t*)0x7fff001fedd2 = t586;
    *(uint8_t*)0x7fff001fedd1 = t587;
    *(uint64_t*)0x7fff001fedd0 = v7538;

    // 0x1421d91d1: lea r8d, [rax + rdx]
    *(bytes<0>*)<sym> = t588;

    // 0x1421d91d5: and r8d, edi
    *(bytes<0>*)<sym> = t589;

    // 0x1421d91ef: cmp ebx, r8d
    *(bytes<0>*)<sym> = t590;

    // 0x1421d9208: mov qword ptr [r10 + rsi], r11
    *(uint8_t*)0x7fff001ff00f = 0xc;
    *(uint8_t*)0x7fff001ff00e = 0x63;
    *(uint8_t*)0x7fff001ff00d = 0x99;
    *(uint8_t*)0x7fff001ff00c = 0x94;
    *(uint8_t*)0x7fff001ff00b = 0xab;
    *(uint8_t*)0x7fff001ff00a = 0xd0;
    *(uint8_t*)0x7fff001ff009 = 0x59;
    *(uint64_t*)0x7fff001ff008 = v7807;

    // 0x1421d920c: add r9d, r14d
    *(bytes<0>*)<sym> = t591;

    // 0x1421d9212: and edi, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x1421d9224: add edx, eax
    *(bytes<0>*)<sym> = t593;

    // 0x1421d9228: cmp r12d, edi
    *(bytes<0>*)<sym> = t594;

    // 0x1421d9244: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t595;

    // 0x1421d924f: and edi, r14d
    *(bytes<0>*)<sym> = t596;

    // 0x1421d9252: or edi, eax
    *(bytes<0>*)<sym> = t597;

    // 0x1421d9254: add edi, edx
    *(bytes<0>*)<sym> = t598;

    // 0x1421d9274: movdqu xmmword ptr [rcx + r10], xmm0
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint8_t*)0x7fff001fed38 = 0x0;
    *(uint8_t*)0x7fff001fed37 = 0x49;
    *(uint8_t*)0x7fff001fed36 = 0x8d;
    *(uint8_t*)0x7fff001fed35 = 0xcc;
    *(uint8_t*)0x7fff001fed34 = 0x64;
    *(uint128_t*)0x7fff001fed30 = 0x498dcc646e284d37;

    // 0x1421d9287: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001fed33 = 0x34;
    *(uint8_t*)0x7fff001fed32 = 0xd8;
    *(uint8_t*)0x7fff001fed31 = 0xcf;
    *(uint32_t*)0x7fff001fed30 = 0x34d8cf3d;

    // 0x1421d929b: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8012;

    // 0x1421d9391: mov qword ptr [r13], rdx
    *(uint8_t*)0x7fff001fee47 = t599;
    *(uint8_t*)0x7fff001fee46 = t600;
    *(uint8_t*)0x7fff001fee45 = t601;
    *(uint8_t*)0x7fff001fee44 = t602;
    *(uint8_t*)0x7fff001fee43 = t603;
    *(uint8_t*)0x7fff001fee42 = t604;
    *(uint8_t*)0x7fff001fee41 = t605;
    *(uint64_t*)0x7fff001fee40 = v8311;

    // 0x1421d9395: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t606;
    *(uint8_t*)0x7fff001fee4e = t607;
    *(uint8_t*)0x7fff001fee4d = t608;
    *(uint8_t*)0x7fff001fee4c = t609;
    *(uint8_t*)0x7fff001fee4b = t610;
    *(uint8_t*)0x7fff001fee4a = t611;
    *(uint8_t*)0x7fff001fee49 = t612;
    *(uint64_t*)0x7fff001fee48 = v8301;

    // 0x1421d93be: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = t613;
    *(uint8_t*)0x7fff001feda6 = t614;
    *(uint8_t*)0x7fff001feda5 = t615;
    *(uint8_t*)0x7fff001feda4 = t616;
    *(uint8_t*)0x7fff001feda3 = t617;
    *(uint8_t*)0x7fff001feda2 = t618;
    *(uint8_t*)0x7fff001feda1 = t619;
    *(uint64_t*)0x7fff001feda0 = v8363;

    // 0x1421d93ec: mov qword ptr [rbp - 0x88], r11
    *(uint8_t*)0x7fff001fedaf = t620;
    *(uint8_t*)0x7fff001fedae = t621;
    *(uint8_t*)0x7fff001fedad = t622;
    *(uint8_t*)0x7fff001fedac = t623;
    *(uint8_t*)0x7fff001fedab = t624;
    *(uint8_t*)0x7fff001fedaa = t625;
    *(uint8_t*)0x7fff001feda9 = t626;
    *(uint64_t*)0x7fff001feda8 = v8407;

    // 0x1421d943b: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t627;
    *(uint8_t*)0x7fff001fee76 = t628;
    *(uint8_t*)0x7fff001fee75 = t629;
    *(uint8_t*)0x7fff001fee74 = t630;
    *(uint8_t*)0x7fff001fee73 = t631;
    *(uint8_t*)0x7fff001fee72 = t632;
    *(uint8_t*)0x7fff001fee71 = t633;
    *(uint64_t*)0x7fff001fee70 = v8539;

    // 0x1421d944d: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v8568;

    // 0x1421d9472: mov qword ptr [r13 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t634;
    *(uint8_t*)0x7fff001fee8e = t635;
    *(uint8_t*)0x7fff001fee8d = t636;
    *(uint8_t*)0x7fff001fee8c = t637;
    *(uint8_t*)0x7fff001fee8b = t638;
    *(uint8_t*)0x7fff001fee8a = t639;
    *(uint8_t*)0x7fff001fee89 = t640;
    *(uint64_t*)0x7fff001fee88 = v8614;

    // 0x1421d94ac: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8612;

    // 0x1421d94b3: mov qword ptr [r13 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t641;
    *(uint8_t*)0x7fff001fee96 = t642;
    *(uint8_t*)0x7fff001fee95 = t643;
    *(uint8_t*)0x7fff001fee94 = t644;
    *(uint8_t*)0x7fff001fee93 = t645;
    *(uint8_t*)0x7fff001fee92 = t646;
    *(uint8_t*)0x7fff001fee91 = t647;
    *(uint64_t*)0x7fff001fee90 = v8682;

    // 0x1421d9536: mov qword ptr [r13 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t648;
    *(uint8_t*)0x7fff001feece = t649;
    *(uint8_t*)0x7fff001feecd = t650;
    *(uint8_t*)0x7fff001feecc = t651;
    *(uint8_t*)0x7fff001feecb = t652;
    *(uint8_t*)0x7fff001feeca = t653;
    *(uint8_t*)0x7fff001feec9 = t654;
    *(uint64_t*)0x7fff001feec8 = v8836;

    // 0x1421d95a0: mov qword ptr [r13 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8893;

    // 0x1421d95a7: mov edx, dword ptr [rbp - 0x38]
    *(bytes<0>*)<sym> = t573;

    // 0x1421d95dd: mov qword ptr [r13 + 0xd8], rsi
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v9003;

    // 0x1421d95e4: mov qword ptr [r13 + 0xe0], rdx
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v9011;

    // 0x1421d9649: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t655;
    *(uint8_t*)0x7fff001fedf6 = t656;
    *(uint8_t*)0x7fff001fedf5 = t657;
    *(uint8_t*)0x7fff001fedf4 = t658;
    *(uint8_t*)0x7fff001fedf3 = t659;
    *(uint8_t*)0x7fff001fedf2 = t660;
    *(uint8_t*)0x7fff001fedf1 = t661;
    *(uint64_t*)0x7fff001fedf0 = v9128;

    // 0x1421d9664: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t662;
    *(uint8_t*)0x7fff001fee06 = t663;
    *(uint8_t*)0x7fff001fee05 = t664;
    *(uint8_t*)0x7fff001fee04 = t665;
    *(uint8_t*)0x7fff001fee03 = t666;
    *(uint8_t*)0x7fff001fee02 = t667;
    *(uint8_t*)0x7fff001fee01 = t668;
    *(uint64_t*)0x7fff001fee00 = v9179;

    // 0x1421d966c: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t669;
    *(uint8_t*)0x7fff001fed4e = t670;
    *(uint8_t*)0x7fff001fed4d = t671;
    *(uint8_t*)0x7fff001fed4c = t672;
    *(uint8_t*)0x7fff001fed4b = t673;
    *(uint8_t*)0x7fff001fed4a = t674;
    *(uint8_t*)0x7fff001fed49 = t675;
    *(uint64_t*)0x7fff001fed48 = v9198;

    // 0x1421d968f: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t676;
    *(uint8_t*)0x7fff001fedfe = t677;
    *(uint8_t*)0x7fff001fedfd = t678;
    *(uint8_t*)0x7fff001fedfc = t679;
    *(uint8_t*)0x7fff001fedfb = t680;
    *(uint8_t*)0x7fff001fedfa = t681;
    *(uint8_t*)0x7fff001fedf9 = t682;
    *(uint64_t*)0x7fff001fedf8 = v9237;

    // 0x1421d96a3: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9268;

    // 0x1421d96cf: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t683;
    *(uint8_t*)0x7fff001fee1e = t684;
    *(uint8_t*)0x7fff001fee1d = t685;
    *(uint8_t*)0x7fff001fee1c = t686;
    *(uint8_t*)0x7fff001fee1b = t687;
    *(uint8_t*)0x7fff001fee1a = t688;
    *(uint8_t*)0x7fff001fee19 = t689;
    *(uint64_t*)0x7fff001fee18 = v9311;

    // 0x1421d9726: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9392;

    // 0x1421d9741: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t690;
    *(uint8_t*)0x7fff001fee16 = t691;
    *(uint8_t*)0x7fff001fee15 = t692;
    *(uint8_t*)0x7fff001fee14 = t693;
    *(uint8_t*)0x7fff001fee13 = t694;
    *(uint8_t*)0x7fff001fee12 = t695;
    *(uint8_t*)0x7fff001fee11 = t696;
    *(uint64_t*)0x7fff001fee10 = v9427;

    // 0x1421d9765: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xc7;
    *(uint8_t*)0x7fff001fedee = 0xfa;
    *(uint8_t*)0x7fff001feded = 0xbc;
    *(uint8_t*)0x7fff001fedec = 0xa6;
    *(uint8_t*)0x7fff001fedeb = 0xaf;
    *(uint8_t*)0x7fff001fedea = 0x70;
    *(uint8_t*)0x7fff001fede9 = 0xed;
    *(uint64_t*)0x7fff001fede8 = v9462;

    // 0x1421d9778: and r14d, eax
    *(bytes<0>*)<sym> = t697;

    // 0x1421d978f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t698;
    *(uint8_t*)0x7fff001fee06 = t699;
    *(uint8_t*)0x7fff001fee05 = t700;
    *(uint8_t*)0x7fff001fee04 = t701;
    *(uint8_t*)0x7fff001fee03 = t702;
    *(uint8_t*)0x7fff001fee02 = t703;
    *(uint8_t*)0x7fff001fee01 = t704;
    *(uint64_t*)0x7fff001fee00 = v9513;

    // 0x1421d9799: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t705;
    *(uint8_t*)0x7fff001fed7e = t706;
    *(uint8_t*)0x7fff001fed7d = t707;
    *(uint8_t*)0x7fff001fed7c = t708;
    *(uint8_t*)0x7fff001fed7b = t709;
    *(uint8_t*)0x7fff001fed7a = t710;
    *(uint8_t*)0x7fff001fed79 = t711;
    *(uint64_t*)0x7fff001fed78 = v9530;

    // 0x1421d97bf: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t712;
    *(uint8_t*)0x7fff001fee0e = t713;
    *(uint8_t*)0x7fff001fee0d = t714;
    *(uint8_t*)0x7fff001fee0c = t715;
    *(uint8_t*)0x7fff001fee0b = t716;
    *(uint8_t*)0x7fff001fee0a = t717;
    *(uint8_t*)0x7fff001fee09 = t718;
    *(uint64_t*)0x7fff001fee08 = v9573;

    // 0x1421d97c7: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9588;

    // 0x1421d97d9: or r14d, r10d
    *(bytes<0>*)<sym> = t719;

    // 0x1421d97fd: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9645;

    // 0x1421d9813: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9676;

    // 0x1421d982e: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t720;
    *(uint8_t*)0x7fff001fee26 = t721;
    *(uint8_t*)0x7fff001fee25 = t722;
    *(uint8_t*)0x7fff001fee24 = t723;
    *(uint8_t*)0x7fff001fee23 = t724;
    *(uint8_t*)0x7fff001fee22 = t725;
    *(uint8_t*)0x7fff001fee21 = t726;
    *(uint64_t*)0x7fff001fee20 = v9711;

    // 0x1421d988c: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t727;
    *(uint8_t*)0x7fff001fef2e = t728;
    *(uint8_t*)0x7fff001fef2d = t729;
    *(uint8_t*)0x7fff001fef2c = t730;
    *(uint8_t*)0x7fff001fef2b = t731;
    *(uint8_t*)0x7fff001fef2a = t732;
    *(uint8_t*)0x7fff001fef29 = t733;
    *(uint64_t*)0x7fff001fef28 = v9845;

    // 0x1421d98b9: mov qword ptr [r12 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t734;
    *(uint8_t*)0x7fff001fef36 = t735;
    *(uint8_t*)0x7fff001fef35 = t736;
    *(uint8_t*)0x7fff001fef34 = t737;
    *(uint8_t*)0x7fff001fef33 = t738;
    *(uint8_t*)0x7fff001fef32 = t739;
    *(uint8_t*)0x7fff001fef31 = t740;
    *(uint64_t*)0x7fff001fef30 = v9900;

    // 0x1421d9910: mov qword ptr [r12 + 0x100], r8
    *(uint8_t*)0x7fff001fef47 = t741;
    *(uint8_t*)0x7fff001fef46 = t742;
    *(uint8_t*)0x7fff001fef45 = t743;
    *(uint8_t*)0x7fff001fef44 = t744;
    *(uint8_t*)0x7fff001fef43 = t745;
    *(uint8_t*)0x7fff001fef42 = t746;
    *(uint8_t*)0x7fff001fef41 = t747;
    *(uint64_t*)0x7fff001fef40 = v9967;

    // 0x1421d9926: mov qword ptr [r12 + 0x150], r13
    *(uint8_t*)0x7fff001fef97 = t748;
    *(uint8_t*)0x7fff001fef96 = t749;
    *(uint8_t*)0x7fff001fef95 = t750;
    *(uint8_t*)0x7fff001fef94 = t751;
    *(uint8_t*)0x7fff001fef93 = t752;
    *(uint8_t*)0x7fff001fef92 = t753;
    *(uint8_t*)0x7fff001fef91 = t754;
    *(uint64_t*)0x7fff001fef90 = v9996;

    // 0x1421d994a: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t755;
    *(uint8_t*)0x7fff001fef9e = t756;
    *(uint8_t*)0x7fff001fef9d = t757;
    *(uint8_t*)0x7fff001fef9c = t758;
    *(uint8_t*)0x7fff001fef9b = t759;
    *(uint8_t*)0x7fff001fef9a = t760;
    *(uint8_t*)0x7fff001fef99 = t761;
    *(uint64_t*)0x7fff001fef98 = v10037;

    // 0x1421d9990: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t762;
    *(uint8_t*)0x7fff001fefb6 = t763;
    *(uint8_t*)0x7fff001fefb5 = t764;
    *(uint8_t*)0x7fff001fefb4 = t765;
    *(uint8_t*)0x7fff001fefb3 = t766;
    *(uint8_t*)0x7fff001fefb2 = t767;
    *(uint8_t*)0x7fff001fefb1 = t768;
    *(uint64_t*)0x7fff001fefb0 = v10129;

    // 0x1421d99b4: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t769;
    *(uint8_t*)0x7fff001fefde = t770;
    *(uint8_t*)0x7fff001fefdd = t771;
    *(uint8_t*)0x7fff001fefdc = t772;
    *(uint8_t*)0x7fff001fefdb = t773;
    *(uint8_t*)0x7fff001fefda = t774;
    *(uint8_t*)0x7fff001fefd9 = t775;
    *(uint64_t*)0x7fff001fefd8 = v10174;

    // 0x140492bd4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x2b;
    *(uint64_t*)0x7fff001fee38 = 0x140492bd9;

    // 0x140492be1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x2b;
    *(uint64_t*)0x7fff001feff8 = 0x140492be5;

    // 0xc639994abd05907: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t776;
    *(uint8_t*)0xc639994abd05907 = t776;

    // 0xc639994abd05909: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t777;
    *(uint8_t*)0xc639994abd05907 = t777;

    // 0xc639994abd0590b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t778;
    *(uint8_t*)0xc639994abd05907 = t778;

    // 0xc639994abd0590d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t779;
    *(uint8_t*)0xc639994abd05907 = t779;

    // 0xc639994abd0590f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t780;
    *(uint8_t*)0xc639994abd05907 = t780;

    // 0xc639994abd05911: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t781;
    *(uint8_t*)0xc639994abd05907 = t781;

    // 0xc639994abd05913: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t782;
    *(uint8_t*)0xc639994abd05907 = t782;

    // 0xc639994abd05915: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t783;
    *(uint8_t*)0xc639994abd05907 = t783;

    // 0xc639994abd05917: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t784;
    *(uint8_t*)0xc639994abd05907 = t784;

    // 0xc639994abd05919: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t785;
    *(uint8_t*)0xc639994abd05907 = t785;

    // 0xc639994abd0591b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t786;
    *(uint8_t*)0xc639994abd05907 = t786;

    // 0xc639994abd0591d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t787;
    *(uint8_t*)0xc639994abd05907 = t787;

    // 0xc639994abd0591f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t788;
    *(uint8_t*)0xc639994abd05907 = t788;

    // 0xc639994abd05921: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t789;
    *(uint8_t*)0xc639994abd05907 = t789;

    // 0xc639994abd05923: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t790;
    *(uint8_t*)0xc639994abd05907 = t790;

    // 0xc639994abd05925: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t791;
    *(uint8_t*)0xc639994abd05907 = t791;

    // 0xc639994abd05927: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t792;
    *(uint8_t*)0xc639994abd05907 = t792;

    // 0xc639994abd05929: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t793;
    *(uint8_t*)0xc639994abd05907 = t793;

    // 0xc639994abd0592b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t794;
    *(uint8_t*)0xc639994abd05907 = t794;

    // 0xc639994abd0592d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t795;
    *(uint8_t*)0xc639994abd05907 = t795;

    // 0xc639994abd0592f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t796;
    *(uint8_t*)0xc639994abd05907 = t796;

    // 0xc639994abd05931: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t797;
    *(uint8_t*)0xc639994abd05907 = t797;

    // 0xc639994abd05933: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t798;
    *(uint8_t*)0xc639994abd05907 = t798;

    // 0xc639994abd05935: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t799;
    *(uint8_t*)0xc639994abd05907 = t799;

    // 0xc639994abd05937: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t800;
    *(uint8_t*)0xc639994abd05907 = t800;

    // 0xc639994abd05939: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t801;
    *(uint8_t*)0xc639994abd05907 = t801;

    // 0xc639994abd0593b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t802;
    *(uint8_t*)0xc639994abd05907 = t802;

    // 0xc639994abd0593d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t803;
    *(uint8_t*)0xc639994abd05907 = t803;

    // 0xc639994abd0593f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t804;
    *(uint8_t*)0xc639994abd05907 = t804;

    // 0xc639994abd05941: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t805;
    *(uint8_t*)0xc639994abd05907 = t805;

    // 0xc639994abd05943: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t806;
    *(uint8_t*)0xc639994abd05907 = t806;

    // 0xc639994abd05945: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t807;
    *(uint8_t*)0xc639994abd05907 = t807;

    // 0xc639994abd05947: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t808;
    *(uint8_t*)0xc639994abd05907 = t808;

    // 0xc639994abd05949: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t809;
    *(uint8_t*)0xc639994abd05907 = t809;

    // 0xc639994abd0594b: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t810;
    *(uint8_t*)0xc639994abd05907 = t810;

    // 0xc639994abd0594d: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t811;
    *(uint8_t*)0xc639994abd05907 = t811;

    // 0xc639994abd0594f: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t812;
    *(uint8_t*)0xc639994abd05907 = t812;

    // 0xc639994abd05951: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t813;
    *(uint8_t*)0xc639994abd05907 = t813;

    // 0xc639994abd05953: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t814;
    *(uint8_t*)0xc639994abd05907 = t814;

    // 0xc639994abd05955: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t815;
    *(uint8_t*)0xc639994abd05907 = t815;

    // 0xc639994abd05957: add byte ptr [rax], al
    *(uint8_t*)0xc639994abd05907 = t816;
    *(uint8_t*)0xc639994abd05907 = t816;
```
