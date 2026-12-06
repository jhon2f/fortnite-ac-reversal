# Devirtualized pseudocode — chain driver_140476139

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476139` |
| seed | `0xbf8b692f4a6bb57a` |
| insns_emulated | `3947` |
| expected_insns | `1275` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xff548438909b43b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1186 |
| raw mem_writes | 6581 |
| stmts after lifting | 2631 |
| constant-only writes before fold | 1470 |
| constant-only writes after fold  | 1470 |
| byte-stores coalesced | 135 |
| stmts killed by DCE | 849 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0xff5484389099fd7
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xff548438909b43d
```

## CSE common sub-expressions

```
    t1 = (v5310 ^ v5306)
    t2 = (v5312 * v5306)
    t3 = (v5323 >> 0x3c)
    t4 = (v5332 >> 0x20)
    t5 = (v5334 >> (zext<64>(extract<7:0>(v5325)) & 0x3f))
    t6 = (v5341 ^ v5319)
    t7 = (v5359 ^ v5357)
    t8 = (v5361 * v5357)
    t9 = (v5372 >> 0x3c)
   t10 = (v5381 >> 0x20)
   t11 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t12 = (v5355 * v5306)
   t13 = (v5390 ^ v5368)
   t14 = (v5401 * v5357)
   t15 = (v5414 ^ v5412)
   t16 = (v5416 * v5412)
   t17 = (v5427 >> 0x3c)
   t18 = (v5436 >> 0x20)
   t19 = (v5438 >> (zext<64>(extract<7:0>(v5429)) & 0x3f))
   t20 = (v5445 ^ v5423)
   t21 = (v5452 * v5412)
   t22 = (v5459 ^ v5408)
   t23 = (v5470 ^ v5463)
   t24 = (v5481 ^ v5479)
   t25 = (v5485 * v5479)
   t26 = (v5496 >> 0x3c)
   t27 = (v5505 >> 0x20)
   t28 = (v5507 >> (zext<64>(extract<7:0>(v5498)) & 0x3f))
   t29 = (v5514 ^ v5492)
   t30 = (v5521 * v5479)
   t31 = (v5528 ^ v5408)
   t32 = (v5539 ^ v5532)
   t33 = (v5397 ^ v5408)
   t34 = (v5566 + v5548)
   t35 = (v5541 | v5472)
   t36 = concat(0x0, ((v5588 == 1) ? 0x1 : 0x0))
   t37 = (v5600 ^ v5598)
   t38 = (v5602 * v5598)
   t39 = (v5613 >> 0x3c)
   t40 = (v5622 >> 0x20)
   t41 = (v5624 >> (zext<64>(extract<7:0>(v5615)) & 0x3f))
   t42 = (v5631 ^ v5609)
   t43 = (v5647 * v5598)
   t44 = (v5654 ^ v5408)
   t45 = concat(0x0, ((v5680 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v5757)
   t47 = (v5568 * v5765)
   t48 = (v5970 - v5931)
   t49 = (v6251 - v6243)
   t50 = (v6261 + v6253)
   t51 = (v6505 - v6275)
   t52 = (v6710 - v6275)
   t53 = (v6737 ^ v6733)
   t54 = (v6739 * v6733)
   t55 = (v6750 >> 0x3c)
   t56 = (v6759 >> 0x20)
   t57 = (v6761 >> (zext<64>(extract<7:0>(v6752)) & 0x3f))
   t58 = (v6775 + v6725)
   t59 = (v6768 ^ v6746)
   t60 = (v6785 * v6733)
   t61 = (v6798 ^ v6796)
   t62 = (v6800 * v6796)
   t63 = (v6811 >> 0x3c)
   t64 = (v6820 >> 0x20)
   t65 = (v6822 >> (zext<64>(extract<7:0>(v6813)) & 0x3f))
   t66 = (v6829 ^ v6807)
   t67 = (v6836 * v6796)
   t68 = (v6843 ^ v6792)
   t69 = (v6854 ^ v6847)
   t70 = (v6865 ^ v6863)
   t71 = (v6867 * v6863)
   t72 = (v6878 >> 0x3c)
   t73 = (v6887 >> 0x20)
   t74 = (v6889 >> (zext<64>(extract<7:0>(v6880)) & 0x3f))
   t75 = (v6896 ^ v6874)
   t76 = (v6903 * v6863)
   t77 = (v6910 ^ v6792)
   t78 = (v6923 ^ v6921)
   t79 = (v6925 * v6921)
   t80 = (v6936 >> 0x3c)
   t81 = (v6945 >> 0x20)
   t82 = (v6947 >> (zext<64>(extract<7:0>(v6938)) & 0x3f))
   t83 = (v6961 ^ v6914)
   t84 = (v6963 | v6856)
   t85 = (v6954 ^ v6932)
   t86 = (v6977 * v6921)
   t87 = (v6984 ^ v6792)
   t88 = (v6995 ^ v6988)
   t89 = (v7029 - v7021)
   t90 = (v6997 | v6970)
   t91 = concat(0x0, ((v7061 == 1) ? 0x1 : 0x0))
   t92 = (v6735 ^ v7076)
   t93 = (v7078 * v7076)
   t94 = (v7089 >> 0x3c)
   t95 = (v7098 >> 0x20)
   t96 = (v7100 >> (zext<64>(extract<7:0>(v7091)) & 0x3f))
   t97 = (v7107 ^ v7085)
   t98 = (v7114 * v7076)
   t99 = (v7121 ^ v6792)
  t100 = (v7125 - v6275)
  t101 = (v7164 + v7156)
  t102 = (v7021 + v3078)
  t103 = (v7182 + v7196)
  t104 = (v7227 - v7225)
  t105 = (v7246 * v7229)
  t106 = (v7248 + v7225)
  t107 = (v7254 - v7252)
  t108 = (v7229 - v7298)
  t109 = -(v7252)
  t110 = (v7496 - v7489)
  t111 = (v7498 + v7528)
  t112 = (v7530 * v7510)
  t113 = (v7538 - v7532)
  t114 = (v7557 + v7528)
  t115 = (v7498 - v7532)
  t116 = (v7589 + v7528)
  t117 = (v7738 - v7731)
  t118 = (v7748 + v7740)
  t119 = (v7750 * v7809)
  t120 = (v7760 + v7816)
  t121 = (v7848 - v7841)
  t122 = (v7858 + v7850)
  t123 = (v7872 * v7809)
  t124 = (v7860 * v7809)
  t125 = (v7890 + v7884)
  t126 = (v7917 | v7919)
  t127 = (v5686 + v7919)
  t128 = (v7928 - v7921)
  t129 = (v7959 & v7961)
  t130 = (v7930 & v7961)
  t131 = (v7919 >> 0x24)
  t132 = zext<?>(v7995)
  t133 = zext<?>(v8011)
  t134 = (v7932 & v7961)
  t135 = zext<?>(v8035)
  t136 = (v8036 << 0x24)
  t137 = (v8044 | v8020)
  t138 = (v8058 | v8060)
  t139 = (v5686 + v8060)
  t140 = (v8069 - v8062)
  t141 = (v8081 - v8051)
  t142 = concat(extract<63:8>(v8062), 0x3c)
  t143 = concat(extract<63:8>(v8062), 0x3d)
  t144 = (v8124 & v8126)
  t145 = (v8071 & v8126)
  t146 = (v8060 >> 0x25)
  t147 = zext<?>(v8158)
  t148 = zext<?>(v8174)
  t149 = (v8073 & v8126)
  t150 = zext<?>(v8198)
  t151 = (v8199 << 0x25)
  t152 = (v8207 | v8183)
  t153 = (v8214 - v8051)
  t154 = (v8120 + v8051)
  t155 = (v8221 - v8120)
  t156 = (v8083 - v8120)
  t157 = (v8293 * v5758)
  t158 = (v8283 + v8295)
  t159 = (v8285 - v8295)
  t160 = (v8310 - v8295)
  t161 = (v8342 + v8326)
  t162 = (v8364 + v8356)
  t163 = concat(extract<63:8>(v8535), 0x1)
  t164 = (v8721 - v8728)
  t165 = (v8738 + v8730)
  t166 = (v8754 - v8728)
  t167 = concat(extract<63:8>(v8815), 0x3c)
  t168 = concat(extract<63:8>(v8815), 0x3d)
  t169 = (v8899 - v8901)
  t170 = (v8903 + v8911)
  t171 = (v8913 * v7510)
  t172 = (v8921 - v8915)
  t173 = (v8929 + v8911)
  t174 = (v8903 - v8915)
  t175 = (v8959 + v8911)
  t176 = (v9074 - v9076)
  t177 = (v9092 - v9076)
  t178 = (v9112 + v9110)
  t179 = (v9076 + v3078)
  t180 = (v9138 + v9130)
  t181 = (v9171 * v9173)
  t182 = (v9179 * v9173)
  t183 = (v9185 + v9181)
  t184 = (v9187 + 0x4ba60)
  t185 = (v9215 + v9207)
  t186 = (v9237 + v9229)
  t187 = (v9259 + v9251)
  t188 = (v9281 + v9273)
  t189 = (v9303 + v9295)
  t190 = (v9175 + v3143)
  t191 = (v9373 + v9365)
  t192 = (v9375 + v7206)
  t193 = extract<63:56>(v2048)
  t194 = extract<55:48>(v2048)
  t195 = extract<47:40>(v2048)
  t196 = extract<39:32>(v2048)
  t197 = extract<31:24>(v2048)
  t198 = extract<23:16>(v2048)
  t199 = extract<15:8>(v2048)
  t200 = extract<63:56>(v2050)
  t201 = extract<55:48>(v2050)
  t202 = extract<47:40>(v2050)
  t203 = extract<39:32>(v2050)
  t204 = extract<31:24>(v2050)
  t205 = extract<23:16>(v2050)
  t206 = extract<15:8>(v2050)
  t207 = extract<63:56>(v2054)
  t208 = extract<55:48>(v2054)
  t209 = extract<47:40>(v2054)
  t210 = extract<39:32>(v2054)
  t211 = extract<31:24>(v2054)
  t212 = extract<23:16>(v2054)
  t213 = extract<15:8>(v2054)
  t214 = extract<63:56>(v2058)
  t215 = extract<55:48>(v2058)
  t216 = extract<47:40>(v2058)
  t217 = extract<39:32>(v2058)
  t218 = extract<31:24>(v2058)
  t219 = extract<23:16>(v2058)
  t220 = extract<15:8>(v2058)
  t221 = extract<63:56>(v2056)
  t222 = extract<55:48>(v2056)
  t223 = extract<47:40>(v2056)
  t224 = extract<39:32>(v2056)
  t225 = extract<31:24>(v2056)
  t226 = extract<23:16>(v2056)
  t227 = extract<15:8>(v2056)
  t228 = extract<63:56>(v2051)
  t229 = extract<55:48>(v2051)
  t230 = extract<47:40>(v2051)
  t231 = extract<39:32>(v2051)
  t232 = extract<31:24>(v2051)
  t233 = extract<23:16>(v2051)
  t234 = extract<15:8>(v2051)
  t235 = extract<63:56>(v2053)
  t236 = extract<55:48>(v2053)
  t237 = extract<47:40>(v2053)
  t238 = extract<39:32>(v2053)
  t239 = extract<31:24>(v2053)
  t240 = extract<23:16>(v2053)
  t241 = extract<15:8>(v2053)
  t242 = extract<63:56>(v2055)
  t243 = extract<55:48>(v2055)
  t244 = extract<47:40>(v2055)
  t245 = extract<39:32>(v2055)
  t246 = extract<31:24>(v2055)
  t247 = extract<23:16>(v2055)
  t248 = extract<15:8>(v2055)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2403)
  t257 = extract<55:48>(v2403)
  t258 = extract<47:40>(v2403)
  t259 = extract<39:32>(v2403)
  t260 = extract<31:24>(v2403)
  t261 = extract<23:16>(v2403)
  t262 = extract<15:8>(v2403)
  t263 = extract<63:56>(v2059)
  t264 = extract<55:48>(v2059)
  t265 = extract<47:40>(v2059)
  t266 = extract<39:32>(v2059)
  t267 = extract<31:24>(v2059)
  t268 = extract<23:16>(v2059)
  t269 = extract<15:8>(v2059)
  t270 = extract<63:56>(v2049)
  t271 = extract<55:48>(v2049)
  t272 = extract<47:40>(v2049)
  t273 = extract<39:32>(v2049)
  t274 = extract<31:24>(v2049)
  t275 = extract<23:16>(v2049)
  t276 = extract<15:8>(v2049)
  t277 = extract<63:56>(v3091)
  t278 = extract<55:48>(v3091)
  t279 = extract<47:40>(v3091)
  t280 = extract<39:32>(v3091)
  t281 = extract<31:24>(v3091)
  t282 = extract<23:16>(v3091)
  t283 = extract<15:8>(v3091)
  t284 = extract<63:56>(v3104)
  t285 = extract<55:48>(v3104)
  t286 = extract<47:40>(v3104)
  t287 = extract<39:32>(v3104)
  t288 = extract<31:24>(v3104)
  t289 = extract<23:16>(v3104)
  t290 = extract<15:8>(v3104)
  t291 = extract<63:56>(v3117)
  t292 = extract<55:48>(v3117)
  t293 = extract<47:40>(v3117)
  t294 = extract<39:32>(v3117)
  t295 = extract<31:24>(v3117)
  t296 = extract<23:16>(v3117)
  t297 = extract<15:8>(v3117)
  t298 = extract<63:56>(v3130)
  t299 = extract<55:48>(v3130)
  t300 = extract<47:40>(v3130)
  t301 = extract<39:32>(v3130)
  t302 = extract<31:24>(v3130)
  t303 = extract<23:16>(v3130)
  t304 = extract<15:8>(v3130)
  t305 = extract<63:56>(v3156)
  t306 = extract<55:48>(v3156)
  t307 = extract<47:40>(v3156)
  t308 = extract<39:32>(v3156)
  t309 = extract<31:24>(v3156)
  t310 = extract<23:16>(v3156)
  t311 = extract<15:8>(v3156)
  t312 = extract<63:56>(v3169)
  t313 = extract<55:48>(v3169)
  t314 = extract<47:40>(v3169)
  t315 = extract<39:32>(v3169)
  t316 = extract<31:24>(v3169)
  t317 = extract<23:16>(v3169)
  t318 = extract<15:8>(v3169)
  t319 = extract<63:56>(v3182)
  t320 = extract<55:48>(v3182)
  t321 = extract<47:40>(v3182)
  t322 = extract<39:32>(v3182)
  t323 = extract<31:24>(v3182)
  t324 = extract<23:16>(v3182)
  t325 = extract<15:8>(v3182)
  t326 = extract<63:56>(v3195)
  t327 = extract<55:48>(v3195)
  t328 = extract<47:40>(v3195)
  t329 = extract<39:32>(v3195)
  t330 = extract<31:24>(v3195)
  t331 = extract<23:16>(v3195)
  t332 = extract<15:8>(v3195)
  t333 = extract<63:56>(v3208)
  t334 = extract<55:48>(v3208)
  t335 = extract<47:40>(v3208)
  t336 = extract<39:32>(v3208)
  t337 = extract<31:24>(v3208)
  t338 = extract<23:16>(v3208)
  t339 = extract<15:8>(v3208)
  t340 = extract<63:56>(v3221)
  t341 = extract<55:48>(v3221)
  t342 = extract<47:40>(v3221)
  t343 = extract<39:32>(v3221)
  t344 = extract<31:24>(v3221)
  t345 = extract<23:16>(v3221)
  t346 = extract<15:8>(v3221)
  t347 = extract<63:56>(v3234)
  t348 = extract<55:48>(v3234)
  t349 = extract<47:40>(v3234)
  t350 = extract<39:32>(v3234)
  t351 = extract<31:24>(v3234)
  t352 = extract<23:16>(v3234)
  t353 = extract<15:8>(v3234)
  t354 = extract<63:56>(v5548)
  t355 = extract<55:48>(v5548)
  t356 = extract<47:40>(v5548)
  t357 = extract<39:32>(v5548)
  t358 = extract<31:24>(v5548)
  t359 = extract<23:16>(v5548)
  t360 = extract<15:8>(v5548)
  t361 = (v5658 - v5665)
  t362 = (extract<31:0>(v5713) & extract<31:0>(v5596))
  t363 = extract<63:56>(v5758)
  t364 = extract<55:48>(v5758)
  t365 = extract<47:40>(v5758)
  t366 = extract<39:32>(v5758)
  t367 = extract<31:24>(v5757)
  t368 = extract<23:16>(v5757)
  t369 = extract<15:8>(v5757)
  t370 = extract<63:56>(v7206)
  t371 = extract<55:48>(v7206)
  t372 = extract<47:40>(v7206)
  t373 = extract<39:32>(v7206)
  t374 = extract<31:24>(v7206)
  t375 = extract<23:16>(v7206)
  t376 = extract<15:8>(v7206)
  t377 = extract<63:56>(v7468)
  t378 = extract<55:48>(v7468)
  t379 = extract<47:40>(v7468)
  t380 = extract<39:32>(v7468)
  t381 = extract<31:24>(v7468)
  t382 = extract<23:16>(v7468)
  t383 = extract<15:8>(v7468)
  t384 = extract<63:56>(v7510)
  t385 = extract<55:48>(v7510)
  t386 = extract<47:40>(v7510)
  t387 = extract<39:32>(v7510)
  t388 = extract<63:56>(v7820)
  t389 = extract<55:48>(v7820)
  t390 = extract<47:40>(v7820)
  t391 = extract<39:32>(v7820)
  t392 = extract<31:24>(v7820)
  t393 = extract<23:16>(v7820)
  t394 = extract<15:8>(v7820)
  t395 = extract<63:56>(v7898)
  t396 = extract<55:48>(v7898)
  t397 = extract<47:40>(v7898)
  t398 = extract<39:32>(v7898)
  t399 = extract<31:24>(v7898)
  t400 = extract<23:16>(v7898)
  t401 = extract<15:8>(v7898)
  t402 = extract<63:56>(v7940)
  t403 = extract<55:48>(v7940)
  t404 = extract<47:40>(v7940)
  t405 = extract<39:32>(v7940)
  t406 = extract<31:24>(v7940)
  t407 = extract<23:16>(v7940)
  t408 = extract<15:8>(v7940)
  t409 = extract<31:0>(v7986)
  t410 = (v7970 - v7963)
  t411 = (extract<31:0>(v7986) + zext<?>(v8005))
  t412 = (v7970 - v8020)
  t413 = (v8011 - (v7995 + zext<?>(v8029)))
  t414 = extract<31:0>(v8149)
  t415 = (v8135 - v8128)
  t416 = (extract<31:0>(v8149) + zext<?>(v8168))
  t417 = (v8135 - v8183)
  t418 = (v8174 - (v8158 + zext<?>(v8192)))
  t419 = extract<63:56>(v8552)
  t420 = extract<55:48>(v8552)
  t421 = extract<47:40>(v8552)
  t422 = extract<39:32>(v8552)
  t423 = extract<31:24>(v8552)
  t424 = extract<23:16>(v8552)
  t425 = extract<15:8>(v8552)
  t426 = extract<63:56>(v8565)
  t427 = extract<55:48>(v8565)
  t428 = extract<47:40>(v8565)
  t429 = extract<39:32>(v8565)
  t430 = extract<31:24>(v8565)
  t431 = extract<23:16>(v8565)
  t432 = extract<15:8>(v8565)
  t433 = extract<63:56>(v7719)
  t434 = extract<55:48>(v7719)
  t435 = extract<47:40>(v7719)
  t436 = extract<39:32>(v7719)
  t437 = extract<31:24>(v7719)
  t438 = extract<23:16>(v7719)
  t439 = extract<15:8>(v7719)
  t440 = extract<63:56>(v8589)
  t441 = extract<55:48>(v8589)
  t442 = extract<47:40>(v8589)
  t443 = extract<39:32>(v8589)
  t444 = extract<31:24>(v8589)
  t445 = extract<23:16>(v8589)
  t446 = extract<15:8>(v8589)
  t447 = extract<63:56>(v8602)
  t448 = extract<55:48>(v8602)
  t449 = extract<47:40>(v8602)
  t450 = extract<39:32>(v8602)
  t451 = extract<31:24>(v8602)
  t452 = extract<23:16>(v8602)
  t453 = extract<15:8>(v8602)
  t454 = extract<63:56>(v8615)
  t455 = extract<55:48>(v8615)
  t456 = extract<47:40>(v8615)
  t457 = extract<39:32>(v8615)
  t458 = extract<31:24>(v8615)
  t459 = extract<23:16>(v8615)
  t460 = extract<15:8>(v8615)
  t461 = extract<63:56>(v8273)
  t462 = extract<55:48>(v8273)
  t463 = extract<47:40>(v8273)
  t464 = extract<39:32>(v8273)
  t465 = extract<31:24>(v8273)
  t466 = extract<23:16>(v8273)
  t467 = extract<15:8>(v8273)
  t468 = extract<63:56>(v8437)
  t469 = extract<55:48>(v8437)
  t470 = extract<47:40>(v8437)
  t471 = extract<39:32>(v8437)
  t472 = extract<31:24>(v8437)
  t473 = extract<23:16>(v8437)
  t474 = extract<15:8>(v8437)
  t475 = extract<63:56>(v8535)
  t476 = extract<55:48>(v8535)
  t477 = extract<47:40>(v8535)
  t478 = extract<39:32>(v8535)
  t479 = extract<31:24>(v8535)
  t480 = extract<23:16>(v8535)
  t481 = extract<15:8>(v8535)
  t482 = extract<63:56>(v8704)
  t483 = extract<55:48>(v8704)
  t484 = extract<47:40>(v8704)
  t485 = extract<39:32>(v8704)
  t486 = extract<31:24>(v8704)
  t487 = extract<23:16>(v8704)
  t488 = extract<15:8>(v8704)
  t489 = extract<63:56>(v8815)
  t490 = extract<55:48>(v8815)
  t491 = extract<47:40>(v8815)
  t492 = extract<39:32>(v8815)
  t493 = extract<31:24>(v8815)
  t494 = extract<23:16>(v8815)
  t495 = extract<15:8>(v8815)
  t496 = extract<63:56>(v8880)
  t497 = extract<55:48>(v8880)
  t498 = extract<47:40>(v8880)
  t499 = extract<39:32>(v8880)
  t500 = extract<31:24>(v8880)
  t501 = extract<23:16>(v8880)
  t502 = extract<15:8>(v8880)
  t503 = extract<63:56>(v9055)
  t504 = extract<55:48>(v9055)
  t505 = extract<47:40>(v9055)
  t506 = extract<39:32>(v9055)
  t507 = extract<31:24>(v9055)
  t508 = extract<23:16>(v9055)
  t509 = extract<15:8>(v9055)
  t510 = extract<63:56>(v9152)
  t511 = extract<55:48>(v9152)
  t512 = extract<47:40>(v9152)
  t513 = extract<39:32>(v9152)
  t514 = extract<31:24>(v9152)
  t515 = extract<23:16>(v9152)
  t516 = extract<15:8>(v9152)
  t517 = extract<7:0>(v9449)
  t518 = (0x2 * extract<7:0>(v9449))
  t519 = (0x3 * extract<7:0>(v9449))
  t520 = (0x4 * extract<7:0>(v9449))
  t521 = (0x5 * extract<7:0>(v9449))
  t522 = (0x6 * extract<7:0>(v9449))
  t523 = (0x7 * extract<7:0>(v9449))
  t524 = (0x8 * extract<7:0>(v9449))
  t525 = (0x9 * extract<7:0>(v9449))
  t526 = (0xa * extract<7:0>(v9449))
  t527 = (0xb * extract<7:0>(v9449))
  t528 = (0xc * extract<7:0>(v9449))
  t529 = (0xd * extract<7:0>(v9449))
  t530 = (0xe * extract<7:0>(v9449))
  t531 = (0xf * extract<7:0>(v9449))
  t532 = (0x10 * extract<7:0>(v9449))
  t533 = (0x11 * extract<7:0>(v9449))
  t534 = (0x12 * extract<7:0>(v9449))
  t535 = (0x13 * extract<7:0>(v9449))
  t536 = (0x14 * extract<7:0>(v9449))
  t537 = (0x15 * extract<7:0>(v9449))
  t538 = (0x16 * extract<7:0>(v9449))
  t539 = (0x17 * extract<7:0>(v9449))
  t540 = (0x18 * extract<7:0>(v9449))
  t541 = (0x19 * extract<7:0>(v9449))
  t542 = (0x1a * extract<7:0>(v9449))
  t543 = (0x1b * extract<7:0>(v9449))
  t544 = (0x1c * extract<7:0>(v9449))
  t545 = (0x1d * extract<7:0>(v9449))
  t546 = (0x1e * extract<7:0>(v9449))
  t547 = (0x1f * extract<7:0>(v9449))
  t548 = (0x20 * extract<7:0>(v9449))
  t549 = (0x21 * extract<7:0>(v9449))
  t550 = (0x22 * extract<7:0>(v9449))
  t551 = (0x23 * extract<7:0>(v9449))
  t552 = (0x24 * extract<7:0>(v9449))
  t553 = (0x25 * extract<7:0>(v9449))
  t554 = (0x26 * extract<7:0>(v9449))
  t555 = (0x27 * extract<7:0>(v9449))
  t556 = (0x28 * extract<7:0>(v9449))
  t557 = (0x29 * extract<7:0>(v9449))
  t558 = (0x2a * extract<7:0>(v9449))
  t559 = (0x2b * extract<7:0>(v9449))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141f8bea1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422a8a75: mov rbp, rsp
    rbp = v2770;

    // 0x1422a8a84: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x1422a8a90: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x1422a8a9f: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1422a8ac7: mov rbx, rsi
    rbx = v2848;

    // 0x1422a8ae4: mov rax, rsi
    rax = v2880;

    // 0x1422a8af2: mov rdx, r14
    rdx = v2895;

    // 0x1422a8b16: add rcx, rsi
    rcx = v2940;

    // 0x1422a8b23: mov rsi, r9
    rsi = v2792;

    // 0x1422a8b37: lea rdi, [r15 + r9]
    rdi = v2792;

    // 0x1422a8b3e: mov r8, r9
    r8 = v2792;

    // 0x1422a8b45: mov rdx, r15
    rdx = v2969;

    // 0x1422a8b48: mov rax, r15
    rax = v2969;

    // 0x1422a8b84: mov r15, rdi
    r15 = v3074;

    // 0x1422a8b87: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1422a8b92: mov rsi, qword ptr [r12 + 8]
    rsi = v2048;

    // 0x1422a8b9e: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x1422a8baa: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x1422a8bb3: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1422a8bc2: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1422a8bd1: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1422a8be0: mov rsi, qword ptr [r12 + 0xf8]
    rsi = v2053;

    // 0x1422a8bef: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1422a8bfe: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1422a8c0d: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1422a8c1c: mov rsi, qword ptr [r12 + 0x158]
    rsi = v2059;

    // 0x1422a8c2b: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1422a8c48: mov rcx, rbx
    rcx = v2850;

    // 0x1422a8c4b: or rcx, r15
    rcx = v3260;

    // 0x1422a8c4e: mov rsi, r14
    rsi = v2895;

    // 0x1422a8c54: imul rsi, rcx
    rsi = v3271;

    // 0x1422a8c73: mov rdx, r9
    rdx = v2792;

    // 0x1422a8c7d: mov rcx, r10
    rcx = v3323;

    // 0x1422a8c83: mov rsi, r9
    rsi = v2792;

    // 0x1422a8cd4: mov rdx, r9
    rdx = v2792;

    // 0x1422a8cdd: mov rsi, r9
    rsi = v2792;

    // 0x1422a8cf4: mov rdx, rdi
    rdx = v3143;

    // 0x1422a8d2f: sub rsi, rdi
    rsi = v3557;

    // 0x1422a8d32: mov r9, rdi
    r9 = v3544;

    // 0x1422a8d73: sub r10, rcx
    r10 = v3488;

    // 0x1422a8d76: lea rax, [rcx + r14]
    rax = v2895;

    // 0x1422a8d81: add r9, r14
    r9 = v2895;

    // 0x1422a8d8c: add r14, rdi
    r14 = v2895;

    // 0x1422a8d93: sub rsi, rdi
    rsi = v3632;

    // 0x1422a8db7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2794;

    // 0x1422a8ddf: mov r15, qword ptr [rbp - 0x30]
    r15 = v2969;

    // 0x1422a8de3: mov rdi, r15
    rdi = v3773;

    // 0x1422a8de6: xor rdi, rdx
    rdi = v3771;

    // 0x1422a8ded: mov rcx, rdi
    rcx = v3784;

    // 0x1422a8df4: mov rsi, rdi
    rsi = v3784;

    // 0x1422a8e08: mov r9, r15
    r9 = v3773;

    // 0x1422a8e0b: xor r9, r8
    r9 = v3813;

    // 0x1422a8e12: mov rcx, r9
    rcx = v3824;

    // 0x1422a8e19: mov r14, r9
    r14 = v3824;

    // 0x1422a8e4f: mov r10, r11
    r10 = v2820;

    // 0x1422a8e68: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3577;

    // 0x1422a8eb8: mov rdi, r15
    rdi = v3773;

    // 0x1422a8ebb: xor rdi, rsi
    rdi = v4039;

    // 0x1422a8ec2: mov rcx, rdi
    rcx = v4050;

    // 0x1422a8ec9: mov r8, rdi
    r8 = v4050;

    // 0x1422a8f0e: xor r15, rsi
    r15 = v4149;

    // 0x1422a8f15: mov rcx, r15
    rcx = v4158;

    // 0x1422a8f1c: mov r8, r15
    r8 = v4158;

    // 0x1422a8f6b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2794;

    // 0x1422a8f82: add rcx, rdx
    rcx = v4293;

    // 0x1422a8f85: mov rax, qword ptr [rbp - 0x28]
    rax = v2880;

    // 0x1422a8f9a: lea rsi, [r11 + rcx]
    rsi = v3986;

    // 0x1422a8fbe: mov r9, qword ptr [rbp - 0x18]
    r9 = v3076;

    // 0x1422a8fc6: sub rdx, rdi
    rdx = v4353;

    // 0x1422a8fd9: add r11, rcx
    r11 = v4385;

    // 0x1422a8fdc: add r11, rdi
    r11 = v4393;

    // 0x1422a8fe7: add r11, rsi
    r11 = v4401;

    // 0x1422a8fff: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2899;

    // 0x1422a901a: add rsi, rcx
    rsi = v4456;

    // 0x1422a904e: sub rax, rcx
    rax = v4535;

    // 0x1422a9061: add rsi, rcx
    rsi = v4561;

    // 0x1422a9068: add rsi, rdx
    rsi = v4569;

    // 0x1422a9074: mov r8, qword ptr [rbp - 0xd0]
    r8 = v2807;

    // 0x1422a907b: mov r11, r8
    r11 = v4602;

    // 0x1422a908f: mov rax, r9
    rax = v4627;

    // 0x1422a90a4: mov rcx, r12
    rcx = v4651;

    // 0x1422a90b6: add rcx, rdx
    rcx = v4664;

    // 0x1422a90b9: mov r13, rcx
    r13 = v4679;

    // 0x1422a90bc: add rcx, rax
    rcx = v4633;

    // 0x1422a90f7: mov rdx, rcx
    rdx = v4689;

    // 0x1422a9159: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v2807;

    // 0x1422a9183: mov rsi, rdi
    rsi = v4706;

    // 0x1422a91e5: mov rdx, rax
    rdx = v5186;

    // 0x1422a91f2: mov r12, qword ptr [rbp - 0x60]
    r12 = v3912;

    // 0x1422a9206: mov rax, qword ptr [rbp - 0xf8]
    rax = v3143;

    // 0x1422a9210: mov rsi, rdx
    rsi = v5193;

    // 0x1422a9232: sub rdx, rcx
    rdx = v5256;

    // 0x1422a9242: add rcx, rsi
    rcx = v5226;

    // 0x1422a924a: add rax, rcx
    rax = v5286;

    // 0x1422a9257: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3221;

    // 0x1422a925e: mov rdx, r9
    rdx = v5308;

    // 0x1422a9261: xor rdx, rsi
    rdx = t1;

    // 0x1422a9264: imul rdx, rsi
    rdx = t2;

    // 0x1422a9268: mov rcx, rdx
    rcx = v5319;

    // 0x1422a926b: shr rcx, 0x3c
    rcx = t3;

    // 0x1422a926f: mov rdi, rdx
    rdi = v5319;

    // 0x1422a9272: shr rdi, 0x20
    rdi = t4;

    // 0x1422a9276: shr rdi, cl
    rdi = t5;

    // 0x1422a9279: xor rdi, rdx
    rdi = t6;

    // 0x1422a927c: mov r10, rdi
    r10 = v5348;

    // 0x1422a9289: mov r8, r9
    r8 = v5308;

    // 0x1422a928c: xor r8, rdi
    r8 = t7;

    // 0x1422a928f: imul r8, rdi
    r8 = t8;

    // 0x1422a9293: mov rcx, r8
    rcx = v5368;

    // 0x1422a9296: shr rcx, 0x3c
    rcx = t9;

    // 0x1422a929a: mov rdx, r8
    rdx = v5368;

    // 0x1422a929d: shr rdx, 0x20
    rdx = t10;

    // 0x1422a92a1: shr rdx, cl
    rdx = t11;

    // 0x1422a92a4: imul r10, rsi
    r10 = t12;

    // 0x1422a92a8: xor rdx, r8
    rdx = t13;

    // 0x1422a92ab: imul rdx, rdi
    rdx = t14;

    // 0x1422a92b9: mov rdi, r9
    rdi = v5308;

    // 0x1422a92bc: xor rdi, rsi
    rdi = t15;

    // 0x1422a92bf: imul rdi, rsi
    rdi = t16;

    // 0x1422a92c3: mov rcx, rdi
    rcx = v5423;

    // 0x1422a92c6: shr rcx, 0x3c
    rcx = t17;

    // 0x1422a92ca: mov r8, rdi
    r8 = v5423;

    // 0x1422a92cd: shr r8, 0x20
    r8 = t18;

    // 0x1422a92d1: shr r8, cl
    r8 = t19;

    // 0x1422a92d4: xor r8, rdi
    r8 = t20;

    // 0x1422a92d7: imul r8, rsi
    r8 = t21;

    // 0x1422a92db: xor r8, rdx
    r8 = t22;

    // 0x1422a92e8: xor rdi, r8
    rdi = t23;

    // 0x1422a92f5: mov r8, r9
    r8 = v5308;

    // 0x1422a92f8: mov rbx, r9
    rbx = v5308;

    // 0x1422a92fb: xor r8, rsi
    r8 = t24;

    // 0x1422a92fe: imul r8, rsi
    r8 = t25;

    // 0x1422a9302: mov rcx, r8
    rcx = v5492;

    // 0x1422a9305: shr rcx, 0x3c
    rcx = t26;

    // 0x1422a9309: mov r9, r8
    r9 = v5492;

    // 0x1422a930c: shr r9, 0x20
    r9 = t27;

    // 0x1422a9310: shr r9, cl
    r9 = t28;

    // 0x1422a9313: xor r9, r8
    r9 = t29;

    // 0x1422a9316: imul r9, rsi
    r9 = t30;

    // 0x1422a931a: xor r9, rdx
    r9 = t31;

    // 0x1422a9327: xor rcx, r9
    rcx = t32;

    // 0x1422a932a: xor r10, rdx
    r10 = t33;

    // 0x1422a933e: add r11, r10
    r11 = t34;

    // 0x1422a9343: or rcx, rdi
    rcx = t35;

    // 0x1422a9346: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3892;

    // 0x1422a934d: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3937;

    // 0x1422a9358: sete sil
    rsi = t36;

    // 0x1422a9366: mov r9, rbx
    r9 = v5483;

    // 0x1422a9369: xor r9, r8
    r9 = t37;

    // 0x1422a936c: imul r9, r8
    r9 = t38;

    // 0x1422a9370: mov rcx, r9
    rcx = v5609;

    // 0x1422a9373: shr rcx, 0x3c
    rcx = t39;

    // 0x1422a9377: mov r10, r9
    r10 = v5609;

    // 0x1422a937a: shr r10, 0x20
    r10 = t40;

    // 0x1422a937e: shr r10, cl
    r10 = t41;

    // 0x1422a9381: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3648;

    // 0x1422a9388: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3875;

    // 0x1422a9393: xor r10, r9
    r10 = t42;

    // 0x1422a9396: imul r10, r8
    r10 = t43;

    // 0x1422a939a: xor r10, rdx
    r10 = t44;

    // 0x1422a93ac: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3661;

    // 0x1422a93b0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3954;

    // 0x1422a93b8: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3684;

    // 0x1422a93bc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3969;

    // 0x1422a93d8: mov rdi, qword ptr [rbp - 0x68]
    rdi = v4424;

    // 0x1422a93e0: sete dl
    rdx = t45;

    // 0x1422a93e3: mov r9, rdx
    r9 = v5711;

    // 0x1422a93f0: mov rdi, rcx
    rdi = v5709;

    // 0x1422a93f3: mov rbx, rcx
    rbx = v5709;

    // 0x1422a93f6: xor rdi, rdx
    rdi = v5715;

    // 0x1422a93fd: mov rcx, rdi
    rcx = v5728;

    // 0x1422a9404: mov r8, rdi
    r8 = v5728;

    // 0x1422a940e: and r9d, esi
    r9 = t46;

    // 0x1422a9411: mov r10, r9
    r10 = v5758;

    // 0x1422a9429: mov rsi, rbx
    rsi = v5719;

    // 0x1422a942c: xor rsi, rdx
    rsi = v5789;

    // 0x1422a9433: mov rcx, rsi
    rcx = v5800;

    // 0x1422a943a: mov rdi, rsi
    rdi = v5800;

    // 0x1422a9458: mov rsi, rbx
    rsi = v5719;

    // 0x1422a945f: xor rsi, rdx
    rsi = v5847;

    // 0x1422a9466: mov rcx, rsi
    rcx = v5869;

    // 0x1422a946d: mov r9, rsi
    r9 = v5869;

    // 0x1422a9484: mov r14, rcx
    r14 = v5900;

    // 0x1422a9495: imul r11, r10
    r11 = t47;

    // 0x1422a94a5: mov r10, qword ptr [rbp - 0x28]
    r10 = v2880;

    // 0x1422a94ba: sub rsi, r11
    rsi = t48;

    // 0x1422a94e7: mov r9, rbx
    r9 = v5719;

    // 0x1422a94ea: xor r9, r8
    r9 = v6020;

    // 0x1422a94f1: mov rcx, r9
    rcx = v6031;

    // 0x1422a94f8: mov rbx, r9
    rbx = v6031;

    // 0x1422a94ff: shr rbx, cl
    rbx = v6046;

    // 0x1422a950c: mov r13, qword ptr [rbp - 0x70]
    r13 = v4581;

    // 0x1422a953d: mov rdi, rax
    rdi = v6134;

    // 0x1422a9540: mov rax, r10
    rax = v5950;

    // 0x1422a954c: mov rdx, rax
    rdx = v6147;

    // 0x1422a9559: mov r8, qword ptr [rbp - 0x30]
    r8 = v2969;

    // 0x1422a955d: xor r8, rax
    r8 = v6156;

    // 0x1422a9564: mov rcx, r8
    rcx = v6167;

    // 0x1422a956b: mov r9, r8
    r9 = v6167;

    // 0x1422a958d: add rsi, r11
    rsi = v5931;

    // 0x1422a9590: mov rcx, r9
    rcx = v6225;

    // 0x1422a9593: sub rcx, rsi
    rcx = t49;

    // 0x1422a95a0: add rax, rcx
    rax = t50;

    // 0x1422a95a7: add rax, rsi
    rax = v6243;

    // 0x1422a95b4: mov rdi, r15
    rdi = v5686;

    // 0x1422a95be: mov rcx, rdi
    rcx = v6294;

    // 0x1422a95c5: mov rsi, rdi
    rsi = v6294;

    // 0x1422a95dc: mov r9, r15
    r9 = v5686;

    // 0x1422a95e6: mov rcx, r9
    rcx = v6341;

    // 0x1422a95ed: mov rdi, r9
    rdi = v6341;

    // 0x1422a960f: mov r8, r15
    r8 = v5686;

    // 0x1422a9619: mov rcx, r8
    rcx = v6403;

    // 0x1422a9620: mov r9, r8
    r9 = v6403;

    // 0x1422a9637: mov r11, rcx
    r11 = v6434;

    // 0x1422a9659: mov r13, r12
    r13 = v5197;

    // 0x1422a965f: mov r10, qword ptr [rbp - 0x18]
    r10 = v3076;

    // 0x1422a9670: sub rsi, rax
    rsi = t51;

    // 0x1422a967e: mov rcx, r11
    rcx = v6441;

    // 0x1422a9692: mov r9, r15
    r9 = v5686;

    // 0x1422a969c: mov rcx, r9
    rcx = v6554;

    // 0x1422a96a3: mov r11, r9
    r11 = v6554;

    // 0x1422a96d0: mov r10, rcx
    r10 = v6635;

    // 0x1422a96dd: mov r11, r15
    r11 = v5686;

    // 0x1422a96e7: mov rcx, r11
    rcx = v6650;

    // 0x1422a96ee: mov r9, r11
    r9 = v6650;

    // 0x1422a970d: sub r9, rax
    r9 = t52;

    // 0x1422a9710: sub r9, rsi
    r9 = v6717;

    // 0x1422a971d: mov r12, qword ptr [rbp - 0x58]
    r12 = v3117;

    // 0x1422a9721: mov r11, r12
    r11 = v6735;

    // 0x1422a9724: xor r11, rdx
    r11 = t53;

    // 0x1422a9727: imul r11, rdx
    r11 = t54;

    // 0x1422a972b: mov rcx, r11
    rcx = v6746;

    // 0x1422a972e: shr rcx, 0x3c
    rcx = t55;

    // 0x1422a9732: mov r8, r11
    r8 = v6746;

    // 0x1422a9735: shr r8, 0x20
    r8 = t56;

    // 0x1422a9739: shr r8, cl
    r8 = t57;

    // 0x1422a9746: add rdi, r9
    rdi = t58;

    // 0x1422a9749: xor r8, r11
    r8 = t59;

    // 0x1422a974c: imul r8, rdx
    r8 = t60;

    // 0x1422a975a: mov r9, r12
    r9 = v6735;

    // 0x1422a975d: xor r9, rdx
    r9 = t61;

    // 0x1422a9760: imul r9, rdx
    r9 = t62;

    // 0x1422a9764: mov rcx, r9
    rcx = v6807;

    // 0x1422a9767: shr rcx, 0x3c
    rcx = t63;

    // 0x1422a976b: mov r11, r9
    r11 = v6807;

    // 0x1422a976e: shr r11, 0x20
    r11 = t64;

    // 0x1422a9772: shr r11, cl
    r11 = t65;

    // 0x1422a9775: xor r11, r9
    r11 = t66;

    // 0x1422a9778: imul r11, rdx
    r11 = t67;

    // 0x1422a977c: xor r11, r8
    r11 = t68;

    // 0x1422a9789: xor r9, r11
    r9 = t69;

    // 0x1422a9796: mov rbx, r12
    rbx = v6735;

    // 0x1422a9799: xor rbx, r11
    rbx = t70;

    // 0x1422a979c: imul rbx, r11
    rbx = t71;

    // 0x1422a97a0: mov rcx, rbx
    rcx = v6874;

    // 0x1422a97a3: shr rcx, 0x3c
    rcx = t72;

    // 0x1422a97a7: mov rdx, rbx
    rdx = v6874;

    // 0x1422a97aa: shr rdx, 0x20
    rdx = t73;

    // 0x1422a97ae: shr rdx, cl
    rdx = t74;

    // 0x1422a97b1: xor rdx, rbx
    rdx = t75;

    // 0x1422a97b4: imul rdx, r11
    rdx = t76;

    // 0x1422a97b8: xor rdx, r8
    rdx = t77;

    // 0x1422a97c5: mov rbx, r12
    rbx = v6735;

    // 0x1422a97c8: xor rbx, r11
    rbx = t78;

    // 0x1422a97cb: imul rbx, r11
    rbx = t79;

    // 0x1422a97cf: mov rcx, rbx
    rcx = v6932;

    // 0x1422a97d2: shr rcx, 0x3c
    rcx = t80;

    // 0x1422a97d6: mov r14, rbx
    r14 = v6932;

    // 0x1422a97d9: shr r14, 0x20
    r14 = t81;

    // 0x1422a97dd: shr r14, cl
    r14 = t82;

    // 0x1422a97ea: xor rcx, rdx
    rcx = t83;

    // 0x1422a97ed: or rcx, r9
    rcx = t84;

    // 0x1422a97f0: xor r14, rbx
    r14 = t85;

    // 0x1422a97f3: imul r14, r11
    r14 = t86;

    // 0x1422a97f7: xor r14, r8
    r14 = t87;

    // 0x1422a9804: xor rdx, r14
    rdx = t88;

    // 0x1422a980b: mov r10, qword ptr [rbp - 0x38]
    r10 = v3428;

    // 0x1422a9819: add r14, rax
    r14 = v6275;

    // 0x1422a9826: sub r9, r14
    r9 = t89;

    // 0x1422a9835: or rdx, rcx
    rdx = t90;

    // 0x1422a983d: sete cl
    rcx = t91;

    // 0x1422a9843: mov r10, rcx
    r10 = v7067;

    // 0x1422a9850: xor r12, rdx
    r12 = t92;

    // 0x1422a9853: imul r12, rdx
    r12 = t93;

    // 0x1422a9857: mov rcx, r12
    rcx = v7085;

    // 0x1422a985a: shr rcx, 0x3c
    rcx = t94;

    // 0x1422a985e: mov rbx, r12
    rbx = v7085;

    // 0x1422a9861: shr rbx, 0x20
    rbx = t95;

    // 0x1422a9865: shr rbx, cl
    rbx = t96;

    // 0x1422a9868: xor rbx, r12
    rbx = t97;

    // 0x1422a986b: imul rbx, rdx
    rbx = t98;

    // 0x1422a986f: xor rbx, r8
    rbx = t99;

    // 0x1422a9872: sub rbx, rax
    rbx = t100;

    // 0x1422a9875: sub rbx, rsi
    rbx = v7132;

    // 0x1422a9878: sub rbx, rdi
    rbx = v7140;

    // 0x1422a987b: sub rbx, r9
    rbx = v7148;

    // 0x1422a9888: add rax, rbx
    rax = t101;

    // 0x1422a988b: add r14, qword ptr [rbp - 0x100]
    r14 = t102;

    // 0x1422a9892: add r14, r9
    r14 = v7174;

    // 0x1422a9899: mov r11, r10
    r11 = v7074;

    // 0x1422a98a6: add r14, rcx
    r14 = t103;

    // 0x1422a98a9: add r14, rax
    r14 = v7198;

    // 0x1422a98b0: mov rax, qword ptr [rbp - 0xd8]
    rax = v3208;

    // 0x1422a98b7: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3091;

    // 0x1422a98be: sub r10, rax
    r10 = t104;

    // 0x1422a98c1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5758;

    // 0x1422a98c5: or rdi, qword ptr [rbp - 0x40]
    rdi = v7237;

    // 0x1422a98c9: mov rdx, rdi
    rdx = v7239;

    // 0x1422a98cc: imul rdx, r10
    rdx = t105;

    // 0x1422a98d0: lea rsi, [rdx + rax]
    rsi = t106;

    // 0x1422a98de: sub rax, rsi
    rax = t107;

    // 0x1422a98e1: mov r13, qword ptr [rbp - 0x30]
    r13 = v6196;

    // 0x1422a98e9: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3912;

    // 0x1422a98f5: mov r8, r15
    r8 = v5686;

    // 0x1422a98fb: add rdx, rax
    rdx = v7248;

    // 0x1422a98fe: sub r10, rdx
    r10 = t108;

    // 0x1422a9901: sub r8, rsi
    r8 = t109;

    // 0x1422a9906: mov r14, rbx
    r14 = v7270;

    // 0x1422a990f: mov rdx, r15
    rdx = v5686;

    // 0x1422a9915: sub rdx, rsi
    rdx = t109;

    // 0x1422a9918: lea rcx, [rsi + rax]
    rcx = v7252;

    // 0x1422a991c: sub r8, rax
    r8 = v7314;

    // 0x1422a991f: sub rdx, rax
    rdx = v7350;

    // 0x1422a9922: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6515;

    // 0x1422a992a: add rcx, r8
    rcx = v7358;

    // 0x1422a992d: sub r10, r8
    r10 = v7306;

    // 0x1422a9930: sub rdx, r8
    rdx = v7368;

    // 0x1422a9933: mov rax, r10
    rax = v7390;

    // 0x1422a9936: mov r12, qword ptr [rbp - 0x48]
    r12 = v6681;

    // 0x1422a993e: add rcx, rax
    rcx = v7382;

    // 0x1422a9941: sub rdx, rax
    rdx = v7398;

    // 0x1422a9944: sub r10, rax
    r10 = v7390;

    // 0x1422a9947: mov r9, qword ptr [rbp - 0x18]
    r9 = v7039;

    // 0x1422a994f: add rcx, rdx
    rcx = v7414;

    // 0x1422a9952: mov rax, r10
    rax = v7430;

    // 0x1422a9955: sub rax, rdx
    rax = v7452;

    // 0x1422a9958: mov rbx, r11
    rbx = v7194;

    // 0x1422a995f: add rax, rcx
    rax = v7444;

    // 0x1422a9976: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3104;

    // 0x1422a997d: sub rdx, rax
    rdx = t110;

    // 0x1422a9980: mov r8, rax
    r8 = v7489;

    // 0x1422a9983: mov rcx, r13
    rcx = v7264;

    // 0x1422a9986: or rcx, rdi
    rcx = v7239;

    // 0x1422a999a: lea r10, [rdx + r14]
    r10 = t111;

    // 0x1422a999e: imul r10, rcx
    r10 = t112;

    // 0x1422a99a2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5719;

    // 0x1422a99b0: sub rcx, r10
    rcx = t113;

    // 0x1422a99b3: add rcx, r14
    rcx = t114;

    // 0x1422a99b6: mov rax, rcx
    rax = v7565;

    // 0x1422a99bd: mov r11, rsi
    r11 = v7376;

    // 0x1422a99c0: sub rdx, r10
    rdx = t115;

    // 0x1422a99c3: sub rdx, rax
    rdx = v7581;

    // 0x1422a99c6: sub rcx, rax
    rcx = v7565;

    // 0x1422a99da: add r10, rsi
    r10 = v7532;

    // 0x1422a99dd: add r10, rax
    r10 = v7626;

    // 0x1422a99e0: add rdx, r14
    rdx = t116;

    // 0x1422a99e3: mov rax, rdx
    rax = v7642;

    // 0x1422a99e6: mov r14, r12
    r14 = v7408;

    // 0x1422a99ed: sub rcx, rax
    rcx = v7597;

    // 0x1422a99f0: sub rdx, rax
    rdx = v7642;

    // 0x1422a99f3: add r10, rax
    r10 = v7634;

    // 0x1422a99fa: sub rdx, rcx
    rdx = v7666;

    // 0x1422a99fd: add r10, rcx
    r10 = v7674;

    // 0x1422a9a00: mov r12, rbx
    r12 = v7462;

    // 0x1422a9a0e: add r10, rdx
    r10 = v7694;

    // 0x1422a9a1b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3912;

    // 0x1422a9a22: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3117;

    // 0x1422a9a26: sub rdx, rax
    rdx = t117;

    // 0x1422a9a33: add rcx, rdx
    rcx = t118;

    // 0x1422a9a43: or r12, r9
    r12 = v7438;

    // 0x1422a9a4a: or r12, r11
    r12 = v7579;

    // 0x1422a9a4d: or rdi, r12
    rdi = v7239;

    // 0x1422a9a50: or rdi, r14
    rdi = v7793;

    // 0x1422a9a53: mov rbx, r14
    rbx = v7652;

    // 0x1422a9a56: or rdi, r13
    rdi = v7800;

    // 0x1422a9a59: imul rcx, rdi
    rcx = t119;

    // 0x1422a9a5d: add rdx, rcx
    rdx = t120;

    // 0x1422a9a74: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3130;

    // 0x1422a9a7b: sub rdx, rax
    rdx = t121;

    // 0x1422a9a88: add rcx, rdx
    rcx = t122;

    // 0x1422a9a8b: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2792;

    // 0x1422a9a92: mov r8, qword ptr [rbp - 0x10]
    r8 = v5719;

    // 0x1422a9a96: sub rdx, r8
    rdx = v7868;

    // 0x1422a9a99: imul rdx, rdi
    rdx = t123;

    // 0x1422a9a9d: imul rcx, rdi
    rcx = t124;

    // 0x1422a9aae: add rsi, rcx
    rsi = t125;

    // 0x1422a9ab8: mov rax, r15
    rax = v5686;

    // 0x1422a9abb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3208;

    // 0x1422a9ac2: or rax, rdi
    rax = t126;

    // 0x1422a9ac5: lea rcx, [r15 + rdi]
    rcx = t127;

    // 0x1422a9ac9: mov rsi, rcx
    rsi = v7928;

    // 0x1422a9acc: sub rcx, rax
    rcx = t128;

    // 0x1422a9acf: add rdx, r8
    rdx = v7880;

    // 0x1422a9ad9: mov rdx, rdi
    rdx = v7919;

    // 0x1422a9ae6: and rdx, r8
    rdx = t129;

    // 0x1422a9ae9: and rsi, r8
    rsi = t130;

    // 0x1422a9aec: mov r13, r15
    r13 = v5686;

    // 0x1422a9af3: shr rdi, 0x24
    rdi = t131;

    // 0x1422a9afa: or eax, edi
    rax = t132;

    // 0x1422a9aff: adc r13d, edi
    r13 = t133;

    // 0x1422a9b02: and rcx, r8
    rcx = t134;

    // 0x1422a9b08: sbb r13d, eax
    r13 = t135;

    // 0x1422a9b0b: shl r13, 0x24
    r13 = t136;

    // 0x1422a9b0f: or r13, rcx
    r13 = t137;

    // 0x1422a9b12: mov rcx, r15
    rcx = v5686;

    // 0x1422a9b15: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3221;

    // 0x1422a9b1c: or rcx, rdx
    rcx = t138;

    // 0x1422a9b1f: lea rax, [r15 + rdx]
    rax = t139;

    // 0x1422a9b23: mov r8, rax
    r8 = v8069;

    // 0x1422a9b26: sub rax, rcx
    rax = t140;

    // 0x1422a9b29: mov r9, qword ptr [rbp - 0x140]
    r9 = v3156;

    // 0x1422a9b30: sub r9, r13
    r9 = t141;

    // 0x1422a9b33: mov cl, byte ptr [rbp - 0x50]
    rcx = t142;

    // 0x1422a9b36: or cl, byte ptr [rbp - 1]
    rcx = t143;

    // 0x1422a9b44: or r11, rbx
    r11 = v8104;

    // 0x1422a9b47: mov rdi, r9
    rdi = v8083;

    // 0x1422a9b4a: imul rdi, r11
    rdi = v8118;

    // 0x1422a9b4e: mov rsi, rdx
    rsi = v8060;

    // 0x1422a9b5b: and rsi, rbx
    rsi = t144;

    // 0x1422a9b5e: and r8, rbx
    r8 = t145;

    // 0x1422a9b65: shr rdx, 0x25
    rdx = t146;

    // 0x1422a9b6c: or ecx, edx
    rcx = t147;

    // 0x1422a9b71: adc r15d, edx
    r15 = t148;

    // 0x1422a9b74: and rax, rbx
    rax = t149;

    // 0x1422a9b7a: sbb r15d, ecx
    r15 = t150;

    // 0x1422a9b7d: shl r15, 0x25
    r15 = t151;

    // 0x1422a9b81: or r15, rax
    r15 = t152;

    // 0x1422a9b84: sub r15, r13
    r15 = t153;

    // 0x1422a9b87: lea rax, [rdi + r13]
    rax = t154;

    // 0x1422a9b8b: sub r15, rdi
    r15 = t155;

    // 0x1422a9b8e: sub r9, rdi
    r9 = t156;

    // 0x1422a9b96: add rax, r15
    rax = v8229;

    // 0x1422a9b99: sub r9, r15
    r9 = v8239;

    // 0x1422a9b9c: mov r13, qword ptr [rbp - 0x108]
    r13 = v7462;

    // 0x1422a9ba7: add r9, rax
    r9 = v8251;

    // 0x1422a9baa: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2807;

    // 0x1422a9bb1: mov rax, qword ptr [rbp - 0x120]
    rax = v5193;

    // 0x1422a9bbb: mov rcx, rdi
    rcx = v8285;

    // 0x1422a9bbe: imul rcx, qword ptr [rbp - 0x20]
    rcx = t157;

    // 0x1422a9bcd: mov r8, qword ptr [rbp - 0x60]
    r8 = v3912;

    // 0x1422a9bd7: add rax, rcx
    rax = t158;

    // 0x1422a9bda: sub rdi, rcx
    rdi = t159;

    // 0x1422a9bdd: sub rdx, rcx
    rdx = t160;

    // 0x1422a9bea: add rcx, rdi
    rcx = t161;

    // 0x1422a9bf2: sub rdx, rcx
    rdx = v8334;

    // 0x1422a9bff: add rsi, rdx
    rsi = t162;

    // 0x1422a9c02: add rax, rcx
    rax = v8318;

    // 0x1422a9c05: mov rdx, rdi
    rdx = v8326;

    // 0x1422a9c08: sub rdx, rcx
    rdx = v8382;

    // 0x1422a9c0b: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6196;

    // 0x1422a9c13: add rax, rsi
    rax = v8374;

    // 0x1422a9c16: sub rdx, rsi
    rdx = v8384;

    // 0x1422a9c19: mov rcx, r12
    rcx = v7786;

    // 0x1422a9c1c: mov r15, qword ptr [rbp - 0x48]
    r15 = v6681;

    // 0x1422a9c20: or rcx, r15
    rcx = v8416;

    // 0x1422a9c27: add rdx, rax
    rdx = v8398;

    // 0x1422a9c2a: mov rcx, rdx
    rcx = v8429;

    // 0x1422a9c2d: mov rdx, qword ptr [rbp - 0x148]
    rdx = v3169;

    // 0x1422a9c34: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5719;

    // 0x1422a9c38: sub rdx, rsi
    rdx = v8439;

    // 0x1422a9c3d: mov rdi, qword ptr [rbp - 0x88]
    rdi = v6095;

    // 0x1422a9c4e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6007;

    // 0x1422a9c57: mov rax, qword ptr [rbp - 0x130]
    rax = v4132;

    // 0x1422a9c65: or rax, qword ptr [rbp - 0x138]
    rax = v8480;

    // 0x1422a9c6c: or rax, r12
    rax = v8487;

    // 0x1422a9c76: or rax, r15
    rax = v8501;

    // 0x1422a9c79: or rax, rdi
    rax = v8508;

    // 0x1422a9c7c: imul rax, rdx
    rax = v8443;

    // 0x1422a9c80: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6617;

    // 0x1422a9c88: add rax, rsi
    rax = v8522;

    // 0x1422a9c8f: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x1422a9c96: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7206;

    // 0x1422a9c9e: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v7468;

    // 0x1422a9caf: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7940;

    // 0x1422a9cbb: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7820;

    // 0x1422a9cc7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v7898;

    // 0x1422a9cee: setne al
    rax = t163;

    // 0x1422a9cf1: or al, byte ptr [rbp - 1]
    rax = t163;

    // 0x1422a9cfb: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7768;

    // 0x1422a9cff: or rax, rdi
    rax = v8677;

    // 0x1422a9d0c: imul rcx, rax
    rcx = v8688;

    // 0x1422a9d1d: imul rax, qword ptr [rbp - 0x158]
    rax = v3182;

    // 0x1422a9d3a: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3195;

    // 0x1422a9d41: sub rax, rdx
    rax = t164;

    // 0x1422a9d4e: add rcx, rax
    rcx = t165;

    // 0x1422a9d55: mov r10, qword ptr [rbp - 0xd8]
    r10 = v3208;

    // 0x1422a9d5c: mov rax, r10
    rax = v8752;

    // 0x1422a9d5f: sub rax, rdx
    rax = t166;

    // 0x1422a9d62: sub rax, rcx
    rax = v8756;

    // 0x1422a9d65: mov r8, qword ptr [rbp - 0x28]
    r8 = v6515;

    // 0x1422a9d6d: add rax, rcx
    rax = v8748;

    // 0x1422a9d70: add rdx, rax
    rdx = v8728;

    // 0x1422a9d73: mov rcx, rdi
    rcx = v8679;

    // 0x1422a9d76: or rcx, r15
    rcx = v8416;

    // 0x1422a9d80: add rax, rdx
    rax = v8786;

    // 0x1422a9d8b: mov al, byte ptr [rbp - 0x50]
    rax = t167;

    // 0x1422a9d8e: or al, byte ptr [rbp - 2]
    rax = t168;

    // 0x1422a9d97: mov rdx, r10
    rdx = v8752;

    // 0x1422a9d9a: sub rdx, rsi
    rdx = v8852;

    // 0x1422a9da3: imul rax, rdx
    rax = v8854;

    // 0x1422a9da7: add rax, rsi
    rax = v8876;

    // 0x1422a9db2: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3234;

    // 0x1422a9db9: mov rcx, qword ptr [rbp - 0x118]
    rcx = v7489;

    // 0x1422a9dc0: sub rdx, rcx
    rdx = t169;

    // 0x1422a9dcd: lea rax, [rdx + rdi]
    rax = t170;

    // 0x1422a9dd1: imul rax, qword ptr [rbp - 0xc0]
    rax = t171;

    // 0x1422a9dd9: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v5692;

    // 0x1422a9de3: sub rsi, rax
    rsi = t172;

    // 0x1422a9de6: add rsi, rdi
    rsi = t173;

    // 0x1422a9de9: mov rcx, rsi
    rcx = v8937;

    // 0x1422a9df0: sub rdx, rax
    rdx = t174;

    // 0x1422a9df3: sub rdx, rcx
    rdx = v8951;

    // 0x1422a9df6: add rdx, rdi
    rdx = t175;

    // 0x1422a9df9: add rax, qword ptr [rbp - 0x68]
    rax = v8915;

    // 0x1422a9dfd: sub rsi, rcx
    rsi = v8937;

    // 0x1422a9e00: add rax, rcx
    rax = v8975;

    // 0x1422a9e03: mov rcx, rdx
    rcx = v8967;

    // 0x1422a9e0a: sub rsi, rcx
    rsi = v8983;

    // 0x1422a9e0d: sub rdx, rcx
    rdx = v8967;

    // 0x1422a9e10: add rax, rcx
    rax = v8991;

    // 0x1422a9e13: mov r10, qword ptr [rbp - 0x18]
    r10 = v7039;

    // 0x1422a9e1b: sub rdx, rsi
    rdx = v9013;

    // 0x1422a9e1e: add rax, rsi
    rax = v9021;

    // 0x1422a9e25: add rax, rdx
    rax = v9043;

    // 0x1422a9e3a: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5548;

    // 0x1422a9e41: sub rax, rdx
    rax = t176;

    // 0x1422a9e44: mov rsi, qword ptr [rbp - 0x40]
    rsi = v5952;

    // 0x1422a9e4c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6225;

    // 0x1422a9e53: sub rcx, rdx
    rcx = t177;

    // 0x1422a9e56: sub rcx, rax
    rcx = v9094;

    // 0x1422a9e59: mov rdi, rcx
    rdi = v9102;

    // 0x1422a9e66: add rcx, rdi
    rcx = t178;

    // 0x1422a9e69: add rdx, qword ptr [rbp - 0x100]
    rdx = t179;

    // 0x1422a9e70: add rdx, rax
    rdx = v9122;

    // 0x1422a9e7d: add rax, rdx
    rax = t180;

    // 0x1422a9e84: add rax, rcx
    rax = v9140;

    // 0x1422a9e99: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5758;

    // 0x1422a9e9d: imul rax, rcx
    rax = t181;

    // 0x1422a9eab: imul rdx, rcx
    rdx = t182;

    // 0x1422a9eb9: add rcx, rdx
    rcx = t183;

    // 0x1422a9ebc: add rcx, 0x4ba60
    rcx = t184;

    // 0x1422a9ec7: sub rdx, rcx
    rdx = v9181;

    // 0x1422a9ed4: add rsi, rdx
    rsi = t185;

    // 0x1422a9edb: sub rdx, rsi
    rdx = v9207;

    // 0x1422a9ee8: add rdi, rdx
    rdi = t186;

    // 0x1422a9eef: sub rdx, rdi
    rdx = v9229;

    // 0x1422a9efc: add r8, rdx
    r8 = t187;

    // 0x1422a9f03: sub rdx, r8
    rdx = v9251;

    // 0x1422a9f10: add r9, rdx
    r9 = t188;

    // 0x1422a9f17: sub rdx, r9
    rdx = v9273;

    // 0x1422a9f24: add r10, rdx
    r10 = t189;

    // 0x1422a9f2b: add rax, qword ptr [rbp - 0xf8]
    rax = t190;

    // 0x1422a9f32: add rax, rcx
    rax = v9317;

    // 0x1422a9f35: add rax, rsi
    rax = v9325;

    // 0x1422a9f38: add rax, rdi
    rax = v9333;

    // 0x1422a9f3b: add rax, r8
    rax = v9341;

    // 0x1422a9f3e: add rax, r9
    rax = v9349;

    // 0x1422a9f41: add rax, r10
    rax = v9357;

    // 0x1422a9f4e: add rcx, rax
    rcx = t191;

    // 0x1422a9f51: add rcx, qword ptr [rbp - 0x38]
    rcx = t192;

    // 0x1422a9f5c: pop rbp
    rbp = v2057;

    // 0x14041306c: mov rsp, r12
    rsp = v8550;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8565;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7719;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8589;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8602;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8615;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8273;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8437;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8535;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8704;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8815;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8880;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9055;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14041307c: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee77 = t200;
    *(uint8_t*)0x7fff001fee76 = t201;
    *(uint8_t*)0x7fff001fee75 = t202;
    *(uint8_t*)0x7fff001fee74 = t203;
    *(uint8_t*)0x7fff001fee73 = t204;
    *(uint8_t*)0x7fff001fee72 = t205;
    *(uint8_t*)0x7fff001fee71 = t206;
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
    *(uint8_t*)0x7fff001fee97 = t207;
    *(uint8_t*)0x7fff001fee96 = t208;
    *(uint8_t*)0x7fff001fee95 = t209;
    *(uint8_t*)0x7fff001fee94 = t210;
    *(uint8_t*)0x7fff001fee93 = t211;
    *(uint8_t*)0x7fff001fee92 = t212;
    *(uint8_t*)0x7fff001fee91 = t213;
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
    *(uint8_t*)0x7fff001feecf = t214;
    *(uint8_t*)0x7fff001feece = t215;
    *(uint8_t*)0x7fff001feecd = t216;
    *(uint8_t*)0x7fff001feecc = t217;
    *(uint8_t*)0x7fff001feecb = t218;
    *(uint8_t*)0x7fff001feeca = t219;
    *(uint8_t*)0x7fff001feec9 = t220;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t221;
    *(uint8_t*)0x7fff001fee26 = t222;
    *(uint8_t*)0x7fff001fee25 = t223;
    *(uint8_t*)0x7fff001fee24 = t224;
    *(uint8_t*)0x7fff001fee23 = t225;
    *(uint8_t*)0x7fff001fee22 = t226;
    *(uint8_t*)0x7fff001fee21 = t227;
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
    *(uint8_t*)0x7fff001fef2f = t228;
    *(uint8_t*)0x7fff001fef2e = t229;
    *(uint8_t*)0x7fff001fef2d = t230;
    *(uint8_t*)0x7fff001fef2c = t231;
    *(uint8_t*)0x7fff001fef2b = t232;
    *(uint8_t*)0x7fff001fef2a = t233;
    *(uint8_t*)0x7fff001fef29 = t234;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t235;
    *(uint8_t*)0x7fff001fef3e = t236;
    *(uint8_t*)0x7fff001fef3d = t237;
    *(uint8_t*)0x7fff001fef3c = t238;
    *(uint8_t*)0x7fff001fef3b = t239;
    *(uint8_t*)0x7fff001fef3a = t240;
    *(uint8_t*)0x7fff001fef39 = t241;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t242;
    *(uint8_t*)0x7fff001fef46 = t243;
    *(uint8_t*)0x7fff001fef45 = t244;
    *(uint8_t*)0x7fff001fef44 = t245;
    *(uint8_t*)0x7fff001fef43 = t246;
    *(uint8_t*)0x7fff001fef42 = t247;
    *(uint8_t*)0x7fff001fef41 = t248;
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
    *(uint8_t*)0x7fff001fef67 = t249;
    *(uint8_t*)0x7fff001fef66 = t250;
    *(uint8_t*)0x7fff001fef65 = t251;
    *(uint8_t*)0x7fff001fef64 = t252;
    *(uint8_t*)0x7fff001fef63 = t253;
    *(uint8_t*)0x7fff001fef62 = t254;
    *(uint8_t*)0x7fff001fef61 = t255;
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
    *(uint8_t*)0x7fff001fef97 = t256;
    *(uint8_t*)0x7fff001fef96 = t257;
    *(uint8_t*)0x7fff001fef95 = t258;
    *(uint8_t*)0x7fff001fef94 = t259;
    *(uint8_t*)0x7fff001fef93 = t260;
    *(uint8_t*)0x7fff001fef92 = t261;
    *(uint8_t*)0x7fff001fef91 = t262;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t263;
    *(uint8_t*)0x7fff001fef9e = t264;
    *(uint8_t*)0x7fff001fef9d = t265;
    *(uint8_t*)0x7fff001fef9c = t266;
    *(uint8_t*)0x7fff001fef9b = t267;
    *(uint8_t*)0x7fff001fef9a = t268;
    *(uint8_t*)0x7fff001fef99 = t269;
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
    *(uint8_t*)0x7fff001fefb7 = t270;
    *(uint8_t*)0x7fff001fefb6 = t271;
    *(uint8_t*)0x7fff001fefb5 = t272;
    *(uint8_t*)0x7fff001fefb4 = t273;
    *(uint8_t*)0x7fff001fefb3 = t274;
    *(uint8_t*)0x7fff001fefb2 = t275;
    *(uint8_t*)0x7fff001fefb1 = t276;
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

    // 0x140476150: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141f8beb2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141f8bec3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422a8a74: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422a8a8c: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v2794;

    // 0x1422a8a98: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v2807;

    // 0x1422a8ac0: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf702028cf76ef901;

    // 0x1422a8aca: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v2848;

    // 0x1422a8add: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf702028cf76ef902;

    // 0x1422a8ae7: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2880;

    // 0x1422a8af8: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v2899;

    // 0x1422a8b4b: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2969;

    // 0x1422a8b53: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a8b6a: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x7c4152957a90f3af;

    // 0x1422a8b6d: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1422a8b7d: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x7c4152957a90f3b0;

    // 0x1422a8b8b: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xb7;
    *(uint8_t*)0x7fff001fed36 = 0xa9;
    *(uint8_t*)0x7fff001fed35 = 0x31;
    *(uint8_t*)0x7fff001fed34 = 0xd9;
    *(uint8_t*)0x7fff001fed33 = 0xee;
    *(uint8_t*)0x7fff001fed32 = 0x71;
    *(uint8_t*)0x7fff001fed31 = 0x2f;
    *(uint64_t*)0x7fff001fed30 = v3078;

    // 0x1422a8b97: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t277;
    *(uint8_t*)0x7fff001fed56 = t278;
    *(uint8_t*)0x7fff001fed55 = t279;
    *(uint8_t*)0x7fff001fed54 = t280;
    *(uint8_t*)0x7fff001fed53 = t281;
    *(uint8_t*)0x7fff001fed52 = t282;
    *(uint8_t*)0x7fff001fed51 = t283;
    *(uint64_t*)0x7fff001fed50 = v3091;

    // 0x1422a8ba3: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t284;
    *(uint8_t*)0x7fff001fed76 = t285;
    *(uint8_t*)0x7fff001fed75 = t286;
    *(uint8_t*)0x7fff001fed74 = t287;
    *(uint8_t*)0x7fff001fed73 = t288;
    *(uint8_t*)0x7fff001fed72 = t289;
    *(uint8_t*)0x7fff001fed71 = t290;
    *(uint64_t*)0x7fff001fed70 = v3104;

    // 0x1422a8baf: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t291;
    *(uint8_t*)0x7fff001fedde = t292;
    *(uint8_t*)0x7fff001feddd = t293;
    *(uint8_t*)0x7fff001feddc = t294;
    *(uint8_t*)0x7fff001feddb = t295;
    *(uint8_t*)0x7fff001fedda = t296;
    *(uint8_t*)0x7fff001fedd9 = t297;
    *(uint64_t*)0x7fff001fedd8 = v3117;

    // 0x1422a8bbb: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t298;
    *(uint8_t*)0x7fff001fed6e = t299;
    *(uint8_t*)0x7fff001fed6d = t300;
    *(uint8_t*)0x7fff001fed6c = t301;
    *(uint8_t*)0x7fff001fed6b = t302;
    *(uint8_t*)0x7fff001fed6a = t303;
    *(uint8_t*)0x7fff001fed69 = t304;
    *(uint64_t*)0x7fff001fed68 = v3130;

    // 0x1422a8bca: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v3143;

    // 0x1422a8bd9: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t305;
    *(uint8_t*)0x7fff001fecf6 = t306;
    *(uint8_t*)0x7fff001fecf5 = t307;
    *(uint8_t*)0x7fff001fecf4 = t308;
    *(uint8_t*)0x7fff001fecf3 = t309;
    *(uint8_t*)0x7fff001fecf2 = t310;
    *(uint8_t*)0x7fff001fecf1 = t311;
    *(uint64_t*)0x7fff001fecf0 = v3156;

    // 0x1422a8be8: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t312;
    *(uint8_t*)0x7fff001fecee = t313;
    *(uint8_t*)0x7fff001feced = t314;
    *(uint8_t*)0x7fff001fecec = t315;
    *(uint8_t*)0x7fff001feceb = t316;
    *(uint8_t*)0x7fff001fecea = t317;
    *(uint8_t*)0x7fff001fece9 = t318;
    *(uint64_t*)0x7fff001fece8 = v3169;

    // 0x1422a8bf7: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t319;
    *(uint8_t*)0x7fff001fecde = t320;
    *(uint8_t*)0x7fff001fecdd = t321;
    *(uint8_t*)0x7fff001fecdc = t322;
    *(uint8_t*)0x7fff001fecdb = t323;
    *(uint8_t*)0x7fff001fecda = t324;
    *(uint8_t*)0x7fff001fecd9 = t325;
    *(uint64_t*)0x7fff001fecd8 = v3182;

    // 0x1422a8c06: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = t326;
    *(uint8_t*)0x7fff001fecd6 = t327;
    *(uint8_t*)0x7fff001fecd5 = t328;
    *(uint8_t*)0x7fff001fecd4 = t329;
    *(uint8_t*)0x7fff001fecd3 = t330;
    *(uint8_t*)0x7fff001fecd2 = t331;
    *(uint8_t*)0x7fff001fecd1 = t332;
    *(uint64_t*)0x7fff001fecd0 = v3195;

    // 0x1422a8c15: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t333;
    *(uint8_t*)0x7fff001fed5e = t334;
    *(uint8_t*)0x7fff001fed5d = t335;
    *(uint8_t*)0x7fff001fed5c = t336;
    *(uint8_t*)0x7fff001fed5b = t337;
    *(uint8_t*)0x7fff001fed5a = t338;
    *(uint8_t*)0x7fff001fed59 = t339;
    *(uint64_t*)0x7fff001fed58 = v3208;

    // 0x1422a8c24: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t340;
    *(uint8_t*)0x7fff001fed46 = t341;
    *(uint8_t*)0x7fff001fed45 = t342;
    *(uint8_t*)0x7fff001fed44 = t343;
    *(uint8_t*)0x7fff001fed43 = t344;
    *(uint8_t*)0x7fff001fed42 = t345;
    *(uint8_t*)0x7fff001fed41 = t346;
    *(uint64_t*)0x7fff001fed40 = v3221;

    // 0x1422a8c33: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t347;
    *(uint8_t*)0x7fff001fecce = t348;
    *(uint8_t*)0x7fff001feccd = t349;
    *(uint8_t*)0x7fff001feccc = t350;
    *(uint8_t*)0x7fff001feccb = t351;
    *(uint8_t*)0x7fff001fecca = t352;
    *(uint8_t*)0x7fff001fecc9 = t353;
    *(uint64_t*)0x7fff001fecc8 = v3234;

    // 0x1422a8c44: mov qword ptr [rsi + rcx], r8
    *(uint8_t*)0x7fff001ff077 = t333;
    *(uint8_t*)0x7fff001ff076 = t334;
    *(uint8_t*)0x7fff001ff075 = t335;
    *(uint8_t*)0x7fff001ff074 = t336;
    *(uint8_t*)0x7fff001ff073 = t337;
    *(uint8_t*)0x7fff001ff072 = t338;
    *(uint8_t*)0x7fff001ff071 = t339;
    *(uint64_t*)0x7fff001ff070 = v3208;

    // 0x1422a8c86: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x1422a8c91: cmp rcx, rdx
    *(bytes<0>*)<sym> = 0x30;

    // 0x1422a8caf: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4ea1dc240c37560f;

    // 0x1422a8cb2: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1422a8cc3: cmp r11, rdx
    *(bytes<0>*)<sym> = 0x4ea1dc240c375610;

    // 0x1422a8ce4: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x30;

    // 0x1422a8d17: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3076;

    // 0x1422a8d42: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3577;

    // 0x1422a8d7a: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3648;

    // 0x1422a8d84: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3661;

    // 0x1422a8d8f: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xec;
    *(uint64_t*)0x7fff001fede0 = v3684;

    // 0x1422a8dce: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3752;

    // 0x1422a8e35: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3875;

    // 0x1422a8e45: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3892;

    // 0x1422a8e64: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3937;

    // 0x1422a8e70: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3954;

    // 0x1422a8e78: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3969;

    // 0x1422a8e9d: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x8d5d2a4534d63dc5;

    // 0x1422a8ea4: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4024;

    // 0x1422a8edd: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v3871;

    // 0x1422a8eef: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa3e148e760e13a09;

    // 0x1422a8ef6: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4132;

    // 0x1422a8f29: mov dword ptr [rbp - 0xa0], r9d
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1422a8f46: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x4810bf928c7a1df0;

    // 0x1422a8f4c: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4236;

    // 0x1422a8f5b: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1422a8fdf: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v3428;

    // 0x1422a8fea: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v4424;

    // 0x1422a8ff8: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x1c;
    *(uint8_t*)0x7fff001fedd6 = 0xa0;
    *(uint8_t*)0x7fff001fedd5 = 0x3d;
    *(uint8_t*)0x7fff001fedd4 = 0xd9;
    *(uint8_t*)0x7fff001fedd3 = 0x85;
    *(uint8_t*)0x7fff001fedd2 = 0x89;
    *(uint8_t*)0x7fff001fedd1 = 0x75;
    *(uint64_t*)0x7fff001fedd0 = v3912;

    // 0x1422a906b: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4581;

    // 0x1422a9096: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x1422a90b2: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4664;

    // 0x1422a910a: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a9113: cmp r14d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a9138: test edx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a914a: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a918c: cmp qword ptr [rbp - 0x10], r13
    *(bytes<0>*)<sym> = v4664;

    // 0x1422a9193: cmp rdi, r13
    *(bytes<0>*)<sym> = v4706;

    // 0x1422a91ba: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422a9213: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0xf;
    *(uint8_t*)0x7fff001fed16 = 0xf5;
    *(uint8_t*)0x7fff001fed15 = 0x48;
    *(uint8_t*)0x7fff001fed14 = 0x43;
    *(uint8_t*)0x7fff001fed13 = 0x89;
    *(uint8_t*)0x7fff001fed12 = 0x9;
    *(uint8_t*)0x7fff001fed11 = 0x9f;
    *(uint64_t*)0x7fff001fed10 = v5193;

    // 0x1422a932d: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t354;
    *(uint8_t*)0x7fff001fed86 = t355;
    *(uint8_t*)0x7fff001fed85 = t356;
    *(uint8_t*)0x7fff001fed84 = t357;
    *(uint8_t*)0x7fff001fed83 = t358;
    *(uint8_t*)0x7fff001fed82 = t359;
    *(uint8_t*)0x7fff001fed81 = t360;
    *(uint64_t*)0x7fff001fed80 = v5548;

    // 0x1422a938f: mov word ptr [rbx + rcx], di
    *(uint8_t*)0x7fff001fecb9 = 0x12;
    *(uint8_t*)0x7fff001fecb8 = 0x47;
    *(uint16_t*)0x7fff001fecb8 = 0x1247;

    // 0x1422a93a9: cmp r10, rcx
    *(bytes<0>*)<sym> = t361;

    // 0x1422a93c7: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x12;
    *(uint64_t*)0x7fff001fed88 = v5692;

    // 0x1422a940e: and r9d, esi
    *(bytes<0>*)<sym> = t362;

    // 0x1422a9414: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t363;
    *(uint8_t*)0x7fff001fee16 = t364;
    *(uint8_t*)0x7fff001fee15 = t365;
    *(uint8_t*)0x7fff001fee14 = t366;
    *(uint8_t*)0x7fff001fee13 = t367;
    *(uint8_t*)0x7fff001fee12 = t368;
    *(uint8_t*)0x7fff001fee11 = t369;
    *(uint64_t*)0x7fff001fee10 = v5758;

    // 0x1422a945b: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5719;

    // 0x1422a9487: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x7f;
    *(uint8_t*)0x7fff001feda6 = 0xe8;
    *(uint8_t*)0x7fff001feda5 = 0x19;
    *(uint8_t*)0x7fff001feda4 = 0xd9;
    *(uint8_t*)0x7fff001feda3 = 0x91;
    *(uint8_t*)0x7fff001feda2 = 0x71;
    *(uint8_t*)0x7fff001feda1 = 0x22;
    *(uint64_t*)0x7fff001feda0 = v5900;

    // 0x1422a94ac: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5952;

    // 0x1422a94d6: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v6007;

    // 0x1422a9510: mov qword ptr [rcx + r13], rax
    *(uint8_t*)0x7fff001ff00f = 0xf;
    *(uint8_t*)0x7fff001ff00e = 0xf5;
    *(uint8_t*)0x7fff001ff00d = 0x48;
    *(uint8_t*)0x7fff001ff00c = 0x43;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x9;
    *(uint8_t*)0x7fff001ff009 = 0x9f;
    *(uint64_t*)0x7fff001ff008 = v5298;

    // 0x1422a952b: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xb7;
    *(uint8_t*)0x7fff001fedae = 0xee;
    *(uint8_t*)0x7fff001fedad = 0xb7;
    *(uint8_t*)0x7fff001fedac = 0xa2;
    *(uint8_t*)0x7fff001fedab = 0x4f;
    *(uint8_t*)0x7fff001fedaa = 0xf0;
    *(uint8_t*)0x7fff001feda9 = 0x6c;
    *(uint64_t*)0x7fff001feda8 = v6095;

    // 0x1422a9577: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6196;

    // 0x1422a9586: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0xb2;
    *(uint8_t*)0x7fff001fed96 = 0xa0;
    *(uint8_t*)0x7fff001fed95 = 0x1b;
    *(uint8_t*)0x7fff001fed94 = 0x43;
    *(uint8_t*)0x7fff001fed93 = 0x92;
    *(uint8_t*)0x7fff001fed92 = 0xb4;
    *(uint8_t*)0x7fff001fed91 = 0xb6;
    *(uint64_t*)0x7fff001fed90 = v6225;

    // 0x1422a963a: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0xd8;
    *(uint8_t*)0x7fff001fedb6 = 0x95;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x8f;
    *(uint8_t*)0x7fff001fedb3 = 0xaf;
    *(uint8_t*)0x7fff001fedb2 = 0x3a;
    *(uint8_t*)0x7fff001fedb1 = 0x5b;
    *(uint64_t*)0x7fff001fedb0 = v6434;

    // 0x1422a9655: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0xf8;
    *(uint8_t*)0x7fff001fedbe = 0x29;
    *(uint8_t*)0x7fff001fedbd = 0xe;
    *(uint8_t*)0x7fff001fedbc = 0x44;
    *(uint8_t*)0x7fff001fedbb = 0x68;
    *(uint8_t*)0x7fff001fedba = 0xd9;
    *(uint8_t*)0x7fff001fedb9 = 0x7;
    *(uint64_t*)0x7fff001fedb8 = v6474;

    // 0x1422a9676: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6515;

    // 0x1422a96c9: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x91;
    *(uint8_t*)0x7fff001fedc6 = 0x8;
    *(uint8_t*)0x7fff001fedc5 = 0x60;
    *(uint8_t*)0x7fff001fedc4 = 0xa7;
    *(uint8_t*)0x7fff001fedc3 = 0x8a;
    *(uint8_t*)0x7fff001fedc2 = 0xf9;
    *(uint8_t*)0x7fff001fedc1 = 0xb0;
    *(uint64_t*)0x7fff001fedc0 = v6617;

    // 0x1422a96ff: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6681;

    // 0x1422a982d: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7039;

    // 0x1422a98ac: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t370;
    *(uint8_t*)0x7fff001fedfe = t371;
    *(uint8_t*)0x7fff001fedfd = t372;
    *(uint8_t*)0x7fff001fedfc = t373;
    *(uint8_t*)0x7fff001fedfb = t374;
    *(uint8_t*)0x7fff001fedfa = t375;
    *(uint8_t*)0x7fff001fedf9 = t376;
    *(uint64_t*)0x7fff001fedf8 = v7206;

    // 0x1422a9962: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t377;
    *(uint8_t*)0x7fff001fed56 = t378;
    *(uint8_t*)0x7fff001fed55 = t379;
    *(uint8_t*)0x7fff001fed54 = t380;
    *(uint8_t*)0x7fff001fed53 = t381;
    *(uint8_t*)0x7fff001fed52 = t382;
    *(uint8_t*)0x7fff001fed51 = t383;
    *(uint64_t*)0x7fff001fed50 = v7468;

    // 0x1422a9989: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t384;
    *(uint8_t*)0x7fff001fed76 = t385;
    *(uint8_t*)0x7fff001fed75 = t386;
    *(uint8_t*)0x7fff001fed74 = t387;
    *(uint8_t*)0x7fff001fed73 = t367;
    *(uint8_t*)0x7fff001fed72 = t368;
    *(uint8_t*)0x7fff001fed71 = t369;
    *(uint64_t*)0x7fff001fed70 = v7510;

    // 0x1422a99a9: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x26;
    *(uint8_t*)0x7fff001fed1e = 0x2b;
    *(uint8_t*)0x7fff001fed1d = 0x5f;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x7;
    *(uint8_t*)0x7fff001fed1a = 0xed;
    *(uint8_t*)0x7fff001fed19 = 0x4c;
    *(uint64_t*)0x7fff001fed18 = v7489;

    // 0x1422a99d6: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7607;

    // 0x1422a9a03: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7462;

    // 0x1422a9a46: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7768;

    // 0x1422a9a60: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t388;
    *(uint8_t*)0x7fff001fed26 = t389;
    *(uint8_t*)0x7fff001fed25 = t390;
    *(uint8_t*)0x7fff001fed24 = t391;
    *(uint8_t*)0x7fff001fed23 = t392;
    *(uint8_t*)0x7fff001fed22 = t393;
    *(uint8_t*)0x7fff001fed21 = t394;
    *(uint64_t*)0x7fff001fed20 = v7820;

    // 0x1422a9ab1: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t395;
    *(uint8_t*)0x7fff001fed6e = t396;
    *(uint8_t*)0x7fff001fed6d = t397;
    *(uint8_t*)0x7fff001fed6c = t398;
    *(uint8_t*)0x7fff001fed6b = t399;
    *(uint8_t*)0x7fff001fed6a = t400;
    *(uint8_t*)0x7fff001fed69 = t401;
    *(uint64_t*)0x7fff001fed68 = v7898;

    // 0x1422a9ad2: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t402;
    *(uint8_t*)0x7fff001fed4e = t403;
    *(uint8_t*)0x7fff001fed4d = t404;
    *(uint8_t*)0x7fff001fed4c = t405;
    *(uint8_t*)0x7fff001fed4b = t406;
    *(uint8_t*)0x7fff001fed4a = t407;
    *(uint8_t*)0x7fff001fed49 = t408;
    *(uint64_t*)0x7fff001fed48 = v7940;

    // 0x1422a9afa: or eax, edi
    *(bytes<0>*)<sym> = t409;

    // 0x1422a9afc: cmp rsi, rdx
    *(bytes<0>*)<sym> = t410;

    // 0x1422a9aff: adc r13d, edi
    *(bytes<0>*)<sym> = t411;

    // 0x1422a9b05: cmp rsi, rcx
    *(bytes<0>*)<sym> = t412;

    // 0x1422a9b08: sbb r13d, eax
    *(bytes<0>*)<sym> = t413;

    // 0x1422a9b6c: or ecx, edx
    *(bytes<0>*)<sym> = t414;

    // 0x1422a9b6e: cmp r8, rsi
    *(bytes<0>*)<sym> = t415;

    // 0x1422a9b71: adc r15d, edx
    *(bytes<0>*)<sym> = t416;

    // 0x1422a9b77: cmp r8, rax
    *(bytes<0>*)<sym> = t417;

    // 0x1422a9b7a: sbb r15d, ecx
    *(bytes<0>*)<sym> = t418;

    // 0x1422a9c9a: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t419;
    *(uint8_t*)0x7fff001fee46 = t420;
    *(uint8_t*)0x7fff001fee45 = t421;
    *(uint8_t*)0x7fff001fee44 = t422;
    *(uint8_t*)0x7fff001fee43 = t423;
    *(uint8_t*)0x7fff001fee42 = t424;
    *(uint8_t*)0x7fff001fee41 = t425;
    *(uint64_t*)0x7fff001fee40 = v8552;

    // 0x1422a9ca5: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t426;
    *(uint8_t*)0x7fff001fee4e = t427;
    *(uint8_t*)0x7fff001fee4d = t428;
    *(uint8_t*)0x7fff001fee4c = t429;
    *(uint8_t*)0x7fff001fee4b = t430;
    *(uint8_t*)0x7fff001fee4a = t431;
    *(uint8_t*)0x7fff001fee49 = t432;
    *(uint64_t*)0x7fff001fee48 = v8565;

    // 0x1422a9caa: mov qword ptr [r12 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t433;
    *(uint8_t*)0x7fff001fee76 = t434;
    *(uint8_t*)0x7fff001fee75 = t435;
    *(uint8_t*)0x7fff001fee74 = t436;
    *(uint8_t*)0x7fff001fee73 = t437;
    *(uint8_t*)0x7fff001fee72 = t438;
    *(uint8_t*)0x7fff001fee71 = t439;
    *(uint64_t*)0x7fff001fee70 = v7719;

    // 0x1422a9cb6: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t440;
    *(uint8_t*)0x7fff001fee8e = t441;
    *(uint8_t*)0x7fff001fee8d = t442;
    *(uint8_t*)0x7fff001fee8c = t443;
    *(uint8_t*)0x7fff001fee8b = t444;
    *(uint8_t*)0x7fff001fee8a = t445;
    *(uint8_t*)0x7fff001fee89 = t446;
    *(uint64_t*)0x7fff001fee88 = v8589;

    // 0x1422a9cc2: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t447;
    *(uint8_t*)0x7fff001fee96 = t448;
    *(uint8_t*)0x7fff001fee95 = t449;
    *(uint8_t*)0x7fff001fee94 = t450;
    *(uint8_t*)0x7fff001fee93 = t451;
    *(uint8_t*)0x7fff001fee92 = t452;
    *(uint8_t*)0x7fff001fee91 = t453;
    *(uint64_t*)0x7fff001fee90 = v8602;

    // 0x1422a9cce: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t454;
    *(uint8_t*)0x7fff001feece = t455;
    *(uint8_t*)0x7fff001feecd = t456;
    *(uint8_t*)0x7fff001feecc = t457;
    *(uint8_t*)0x7fff001feecb = t458;
    *(uint8_t*)0x7fff001feeca = t459;
    *(uint8_t*)0x7fff001feec9 = t460;
    *(uint64_t*)0x7fff001feec8 = v8615;

    // 0x1422a9cd6: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t461;
    *(uint8_t*)0x7fff001fef2e = t462;
    *(uint8_t*)0x7fff001fef2d = t463;
    *(uint8_t*)0x7fff001fef2c = t464;
    *(uint8_t*)0x7fff001fef2b = t465;
    *(uint8_t*)0x7fff001fef2a = t466;
    *(uint8_t*)0x7fff001fef29 = t467;
    *(uint64_t*)0x7fff001fef28 = v8273;

    // 0x1422a9cde: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t468;
    *(uint8_t*)0x7fff001fef36 = t469;
    *(uint8_t*)0x7fff001fef35 = t470;
    *(uint8_t*)0x7fff001fef34 = t471;
    *(uint8_t*)0x7fff001fef33 = t472;
    *(uint8_t*)0x7fff001fef32 = t473;
    *(uint8_t*)0x7fff001fef31 = t474;
    *(uint64_t*)0x7fff001fef30 = v8437;

    // 0x1422a9ce6: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t475;
    *(uint8_t*)0x7fff001fef3e = t476;
    *(uint8_t*)0x7fff001fef3d = t477;
    *(uint8_t*)0x7fff001fef3c = t478;
    *(uint8_t*)0x7fff001fef3b = t479;
    *(uint8_t*)0x7fff001fef3a = t480;
    *(uint8_t*)0x7fff001fef39 = t481;
    *(uint64_t*)0x7fff001fef38 = v8535;

    // 0x1422a9d25: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t482;
    *(uint8_t*)0x7fff001fef46 = t483;
    *(uint8_t*)0x7fff001fef45 = t484;
    *(uint8_t*)0x7fff001fef44 = t485;
    *(uint8_t*)0x7fff001fef43 = t486;
    *(uint8_t*)0x7fff001fef42 = t487;
    *(uint8_t*)0x7fff001fef41 = t488;
    *(uint64_t*)0x7fff001fef40 = v8704;

    // 0x1422a9d83: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t489;
    *(uint8_t*)0x7fff001fef66 = t490;
    *(uint8_t*)0x7fff001fef65 = t491;
    *(uint8_t*)0x7fff001fef64 = t492;
    *(uint8_t*)0x7fff001fef63 = t493;
    *(uint8_t*)0x7fff001fef62 = t494;
    *(uint8_t*)0x7fff001fef61 = t495;
    *(uint64_t*)0x7fff001fef60 = v8815;

    // 0x1422a9daa: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t496;
    *(uint8_t*)0x7fff001fef96 = t497;
    *(uint8_t*)0x7fff001fef95 = t498;
    *(uint8_t*)0x7fff001fef94 = t499;
    *(uint8_t*)0x7fff001fef93 = t500;
    *(uint8_t*)0x7fff001fef92 = t501;
    *(uint8_t*)0x7fff001fef91 = t502;
    *(uint64_t*)0x7fff001fef90 = v8880;

    // 0x1422a9e28: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t503;
    *(uint8_t*)0x7fff001fefb6 = t504;
    *(uint8_t*)0x7fff001fefb5 = t505;
    *(uint8_t*)0x7fff001fefb4 = t506;
    *(uint8_t*)0x7fff001fefb3 = t507;
    *(uint8_t*)0x7fff001fefb2 = t508;
    *(uint8_t*)0x7fff001fefb1 = t509;
    *(uint64_t*)0x7fff001fefb0 = v9055;

    // 0x1422a9e87: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t510;
    *(uint8_t*)0x7fff001fefde = t511;
    *(uint8_t*)0x7fff001fefdd = t512;
    *(uint8_t*)0x7fff001fefdc = t513;
    *(uint8_t*)0x7fff001fefdb = t514;
    *(uint8_t*)0x7fff001fefda = t515;
    *(uint8_t*)0x7fff001fefd9 = t516;
    *(uint64_t*)0x7fff001fefd8 = v9152;

    // 0x14041306f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0x30;
    *(uint64_t*)0x7fff001fee38 = 0x140413074;

    // 0x14041307c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0x30;
    *(uint64_t*)0x7fff001feff8 = 0x140413080;

    // 0xff5484389099fd7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t517;
    *(uint8_t*)0xff5484389099fd7 = t517;

    // 0xff5484389099fd9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t518;
    *(uint8_t*)0xff5484389099fd7 = t518;

    // 0xff5484389099fdb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t519;
    *(uint8_t*)0xff5484389099fd7 = t519;

    // 0xff5484389099fdd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t520;
    *(uint8_t*)0xff5484389099fd7 = t520;

    // 0xff5484389099fdf: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t521;
    *(uint8_t*)0xff5484389099fd7 = t521;

    // 0xff5484389099fe1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t522;
    *(uint8_t*)0xff5484389099fd7 = t522;

    // 0xff5484389099fe3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t523;
    *(uint8_t*)0xff5484389099fd7 = t523;

    // 0xff5484389099fe5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t524;
    *(uint8_t*)0xff5484389099fd7 = t524;

    // 0xff5484389099fe7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t525;
    *(uint8_t*)0xff5484389099fd7 = t525;

    // 0xff5484389099fe9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t526;
    *(uint8_t*)0xff5484389099fd7 = t526;

    // 0xff5484389099feb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t527;
    *(uint8_t*)0xff5484389099fd7 = t527;

    // 0xff5484389099fed: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t528;
    *(uint8_t*)0xff5484389099fd7 = t528;

    // 0xff5484389099fef: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t529;
    *(uint8_t*)0xff5484389099fd7 = t529;

    // 0xff5484389099ff1: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t530;
    *(uint8_t*)0xff5484389099fd7 = t530;

    // 0xff5484389099ff3: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t531;
    *(uint8_t*)0xff5484389099fd7 = t531;

    // 0xff5484389099ff5: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t532;
    *(uint8_t*)0xff5484389099fd7 = t532;

    // 0xff5484389099ff7: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t533;
    *(uint8_t*)0xff5484389099fd7 = t533;

    // 0xff5484389099ff9: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t534;
    *(uint8_t*)0xff5484389099fd7 = t534;

    // 0xff5484389099ffb: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t535;
    *(uint8_t*)0xff5484389099fd7 = t535;

    // 0xff5484389099ffd: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t536;
    *(uint8_t*)0xff5484389099fd7 = t536;

    // 0xff5484389099fff: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t537;
    *(uint8_t*)0xff5484389099fd7 = t537;

    // 0xff548438909a001: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t538;
    *(uint8_t*)0xff5484389099fd7 = t538;

    // 0xff548438909a003: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t539;
    *(uint8_t*)0xff5484389099fd7 = t539;

    // 0xff548438909a005: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t540;
    *(uint8_t*)0xff5484389099fd7 = t540;

    // 0xff548438909a007: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t541;
    *(uint8_t*)0xff5484389099fd7 = t541;

    // 0xff548438909a009: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t542;
    *(uint8_t*)0xff5484389099fd7 = t542;

    // 0xff548438909a00b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t543;
    *(uint8_t*)0xff5484389099fd7 = t543;

    // 0xff548438909a00d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t544;
    *(uint8_t*)0xff5484389099fd7 = t544;

    // 0xff548438909a00f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t545;
    *(uint8_t*)0xff5484389099fd7 = t545;

    // 0xff548438909a011: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t546;
    *(uint8_t*)0xff5484389099fd7 = t546;

    // 0xff548438909a013: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t547;
    *(uint8_t*)0xff5484389099fd7 = t547;

    // 0xff548438909a015: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t548;
    *(uint8_t*)0xff5484389099fd7 = t548;

    // 0xff548438909a017: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t549;
    *(uint8_t*)0xff5484389099fd7 = t549;

    // 0xff548438909a019: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t550;
    *(uint8_t*)0xff5484389099fd7 = t550;

    // 0xff548438909a01b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t551;
    *(uint8_t*)0xff5484389099fd7 = t551;

    // 0xff548438909a01d: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t552;
    *(uint8_t*)0xff5484389099fd7 = t552;

    // 0xff548438909a01f: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t553;
    *(uint8_t*)0xff5484389099fd7 = t553;

    // 0xff548438909a021: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t554;
    *(uint8_t*)0xff5484389099fd7 = t554;

    // 0xff548438909a023: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t555;
    *(uint8_t*)0xff5484389099fd7 = t555;

    // 0xff548438909a025: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t556;
    *(uint8_t*)0xff5484389099fd7 = t556;

    // 0xff548438909a027: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t557;
    *(uint8_t*)0xff5484389099fd7 = t557;

    // 0xff548438909a029: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t558;
    *(uint8_t*)0xff5484389099fd7 = t558;

    // 0xff548438909a02b: add byte ptr [rax], al
    *(uint8_t*)0xff5484389099fd7 = t559;
    *(uint8_t*)0xff5484389099fd7 = t559;
```
