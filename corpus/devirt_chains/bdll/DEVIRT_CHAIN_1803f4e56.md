# Devirtualized pseudocode — chain bdll_1803f4e56

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f4e56` |
| seed | `0xfcf9fbb5d5c6879d` |
| insns_emulated | `3869` |
| expected_insns | `1137` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9c9542f79b2e8d79` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1124 |
| raw mem_writes | 6579 |
| stmts after lifting | 2581 |
| constant-only writes before fold | 1527 |
| constant-only writes after fold  | 1527 |
| byte-stores coalesced | 141 |
| stmts killed by DCE | 845 |
| CSE duplicate RHS avoided | 57 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.52 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x5d630ae8f8c71d4c
   rdx = 0xe947f6ddac3225c0
   r12 = 0x128c4b25c57d7479
   r13 = 0x180304148
   rsp = 0x7fff001fef18
   rip = 0x9c9542f79b2e8d7b
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2053), 0x0)
    t2 = (v2920 - v2831)
    t3 = (v2930 - v2837)
    t4 = (v2940 + v2932)
    t5 = (v2837 + v2831)
    t6 = (v2990 - v2983)
    t7 = (v3000 + v2992)
    t8 = (v2983 + v2831)
    t9 = (v2922 - v3054)
   t10 = (v3069 + v3061)
   t11 = (v3054 + v2831)
   t12 = (v4827 ^ v4825)
   t13 = (v4829 * v4825)
   t14 = (v4840 >> 0x3c)
   t15 = (v4849 >> 0x20)
   t16 = (v4851 >> (zext<64>(extract<7:0>(v4842)) & 0x3f))
   t17 = (v4867 ^ v4865)
   t18 = (v4869 * v4865)
   t19 = (v4880 >> 0x3c)
   t20 = (v4889 >> 0x20)
   t21 = (v4891 >> (zext<64>(extract<7:0>(v4882)) & 0x3f))
   t22 = (v4858 ^ v4836)
   t23 = (v4905 * v4825)
   t24 = (v4898 ^ v4876)
   t25 = (v4916 * v4865)
   t26 = (v4912 ^ v4923)
   t27 = (v4934 ^ v4927)
   t28 = (v4945 ^ v4943)
   t29 = (v4947 * v4943)
   t30 = (v4958 >> 0x3c)
   t31 = (v4967 >> 0x20)
   t32 = (v4969 >> (zext<64>(extract<7:0>(v4960)) & 0x3f))
   t33 = (v4976 ^ v4954)
   t34 = (v4983 * v4943)
   t35 = (v4990 ^ v4923)
   t36 = (v5001 ^ v4994)
   t37 = (v5012 ^ v5010)
   t38 = (v5016 * v5010)
   t39 = (v5027 >> 0x3c)
   t40 = (v5036 >> 0x20)
   t41 = (v5038 >> (zext<64>(extract<7:0>(v5029)) & 0x3f))
   t42 = (v5003 | v4936)
   t43 = (v5045 ^ v5023)
   t44 = (v5059 * v5010)
   t45 = (v5066 ^ v4923)
   t46 = (v5077 ^ v5070)
   t47 = (v5079 | v5052)
   t48 = concat(0x0, ((v5148 == 1) ? 0x1 : 0x0))
   t49 = (v5336 ^ v5334)
   t50 = (v5349 * v5334)
   t51 = (v5360 >> 0x3c)
   t52 = (v5369 >> 0x20)
   t53 = (v5371 >> (zext<64>(extract<7:0>(v5362)) & 0x3f))
   t54 = (v5378 ^ v5356)
   t55 = (v5385 * v5334)
   t56 = (v5392 ^ v4923)
   t57 = (v5414 - v4766)
   t58 = (v5448 + v5440)
   t59 = (v5962 - v5960)
   t60 = -(v5960)
   t61 = (v5988 + v6323)
   t62 = (v5996 + v6348)
   t63 = (v6295 - v6348)
   t64 = (v6433 - v6435)
   t65 = (v6437 + v6426)
   t66 = (v6453 - v6435)
   t67 = (v6481 + v6479)
   t68 = (v6491 + v6501)
   t69 = (v6493 - v6501)
   t70 = (v6705 - v6698)
   t71 = (v6768 - v6784)
   t72 = zext<?>(v6901)
   t73 = (v6914 >> 0x19)
   t74 = zext<?>(v6952)
   t75 = zext<?>(v6960)
   t76 = (v6988 >> 0x1a)
   t77 = zext<?>(v6999)
   t78 = concat(0x0, (((~(v7017) & ~(v7021)) == 1) ? 0x1 : 0x0))
   t79 = zext<?>(v7042)
   t80 = zext<?>(v7053)
   t81 = zext<?>(v7077)
   t82 = (v7069 << 0x1a)
   t83 = (v6961 | v7085)
   t84 = (v7108 >> 0x33)
   t85 = (v7124 >> 0x34)
   t86 = concat(0x0, (((~(v7149) & ~(v7153)) == 1) ? 0x1 : 0x0))
   t87 = zext<?>(v7157)
   t88 = concat(0x0, ((v7178 == 1) ? 0x1 : 0x0))
   t89 = zext<?>(v7182)
   t90 = zext<?>(v7190)
   t91 = zext<?>(v7269)
   t92 = zext<?>(v7278)
   t93 = (v7295 & v7092)
   t94 = (v7287 << 0x34)
   t95 = (v7297 | v7304)
   t96 = (v7340 * v7342)
   t97 = (v7342 - v7311)
   t98 = (v7344 - v7311)
   t99 = (v7423 - v7409)
  t100 = (v7407 - v7409)
  t101 = (v7568 * v7570)
  t102 = (v7570 - v7311)
  t103 = (v7598 - v7588)
  t104 = (v7613 + v7605)
  t105 = (v7572 - v7588)
  t106 = (v8075 + v5396)
  t107 = (v8133 + v8125)
  t108 = (v8610 * v8768)
  t109 = (v8774 >> 0x20)
  t110 = (v8783 >> 0x3c)
  t111 = (v8776 >> (zext<64>(extract<7:0>(v8785)) & 0x3f))
  t112 = (v8792 ^ v8770)
  t113 = (v8803 * v8768)
  t114 = (v8810 ^ v8764)
  t115 = (v8842 * v8814)
  t116 = (v8848 ^ v8844)
  t117 = extract<63:0>(bvsdiv(0x0, sext<?>(v8850)))
  t118 = extract<63:0>(bvsmod(0x0, sext<?>(v8850)))
  t119 = (v8865 * v8814)
  t120 = (v8871 ^ v8867)
  t121 = (v8880 >> (zext<64>(extract<7:0>(v8873)) & 0x3f))
  t122 = (v8862 + v8873)
  t123 = (v8891 * v8814)
  t124 = (v8897 ^ v8893)
  t125 = (v8906 - v8882)
  t126 = (v8882 + v8862)
  t127 = (((v8926 | v8930) == 1) ? v8889 : v8916)
  t128 = (((~(v8947) & ~(v8951)) == 1) ? v8899 : v8943)
  t129 = (v8850 * v8953)
  t130 = (v8959 * v8814)
  t131 = (v8965 ^ v8764)
  t132 = (v8967 ^ v8961)
  t133 = (v8981 * v8814)
  t134 = (v8987 - v8983)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2247)
  t192 = extract<55:48>(v2247)
  t193 = extract<47:40>(v2247)
  t194 = extract<39:32>(v2247)
  t195 = extract<31:24>(v2247)
  t196 = extract<23:16>(v2247)
  t197 = extract<15:8>(v2247)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v2962)
  t220 = extract<55:48>(v2962)
  t221 = extract<47:40>(v2962)
  t222 = extract<39:32>(v2962)
  t223 = extract<31:24>(v2962)
  t224 = extract<23:16>(v2962)
  t225 = extract<15:8>(v2962)
  t226 = extract<63:56>(v2831)
  t227 = extract<55:48>(v2831)
  t228 = extract<47:40>(v2831)
  t229 = extract<39:32>(v2831)
  t230 = extract<31:24>(v2831)
  t231 = extract<23:16>(v2831)
  t232 = extract<15:8>(v2831)
  t233 = extract<63:56>(v3033)
  t234 = extract<55:48>(v3033)
  t235 = extract<47:40>(v3033)
  t236 = extract<39:32>(v3033)
  t237 = extract<31:24>(v3033)
  t238 = extract<23:16>(v3033)
  t239 = extract<15:8>(v3033)
  t240 = extract<63:56>(v3131)
  t241 = extract<55:48>(v3131)
  t242 = extract<47:40>(v3131)
  t243 = extract<39:32>(v3131)
  t244 = extract<31:24>(v3131)
  t245 = extract<23:16>(v3131)
  t246 = extract<15:8>(v3131)
  t247 = extract<63:56>(v5165)
  t248 = extract<55:48>(v5165)
  t249 = extract<47:40>(v5165)
  t250 = extract<39:32>(v5165)
  t251 = extract<31:24>(v5165)
  t252 = extract<23:16>(v5165)
  t253 = extract<15:8>(v5165)
  t254 = extract<63:56>(v5191)
  t255 = extract<55:48>(v5191)
  t256 = extract<47:40>(v5191)
  t257 = extract<39:32>(v5191)
  t258 = extract<31:24>(v5191)
  t259 = extract<23:16>(v5191)
  t260 = extract<15:8>(v5191)
  t261 = extract<63:56>(v5204)
  t262 = extract<55:48>(v5204)
  t263 = extract<47:40>(v5204)
  t264 = extract<39:32>(v5204)
  t265 = extract<31:24>(v5204)
  t266 = extract<23:16>(v5204)
  t267 = extract<15:8>(v5204)
  t268 = extract<63:56>(v5217)
  t269 = extract<55:48>(v5217)
  t270 = extract<47:40>(v5217)
  t271 = extract<39:32>(v5217)
  t272 = extract<31:24>(v5217)
  t273 = extract<23:16>(v5217)
  t274 = extract<15:8>(v5217)
  t275 = extract<63:56>(v5230)
  t276 = extract<55:48>(v5230)
  t277 = extract<47:40>(v5230)
  t278 = extract<39:32>(v5230)
  t279 = extract<31:24>(v5230)
  t280 = extract<23:16>(v5230)
  t281 = extract<15:8>(v5230)
  t282 = extract<63:56>(v5243)
  t283 = extract<55:48>(v5243)
  t284 = extract<47:40>(v5243)
  t285 = extract<39:32>(v5243)
  t286 = extract<31:24>(v5243)
  t287 = extract<23:16>(v5243)
  t288 = extract<15:8>(v5243)
  t289 = extract<63:56>(v5269)
  t290 = extract<55:48>(v5269)
  t291 = extract<47:40>(v5269)
  t292 = extract<39:32>(v5269)
  t293 = extract<31:24>(v5269)
  t294 = extract<23:16>(v5269)
  t295 = extract<15:8>(v5269)
  t296 = extract<63:56>(v5014)
  t297 = extract<55:48>(v5014)
  t298 = extract<47:40>(v5014)
  t299 = extract<39:32>(v5014)
  t300 = extract<31:24>(v5014)
  t301 = extract<23:16>(v5014)
  t302 = extract<15:8>(v5014)
  t303 = extract<63:56>(v5396)
  t304 = extract<55:48>(v5396)
  t305 = extract<47:40>(v5396)
  t306 = extract<39:32>(v5396)
  t307 = extract<31:24>(v5396)
  t308 = extract<23:16>(v5396)
  t309 = extract<15:8>(v5396)
  t310 = extract<63:56>(v5998)
  t311 = extract<55:48>(v5998)
  t312 = extract<47:40>(v5998)
  t313 = extract<39:32>(v5998)
  t314 = extract<31:24>(v5998)
  t315 = extract<23:16>(v5998)
  t316 = extract<15:8>(v5998)
  t317 = extract<63:56>(v6323)
  t318 = extract<55:48>(v6323)
  t319 = extract<47:40>(v6323)
  t320 = extract<39:32>(v6323)
  t321 = extract<31:24>(v6323)
  t322 = extract<23:16>(v6323)
  t323 = extract<15:8>(v6323)
  t324 = extract<63:56>(v6403)
  t325 = extract<55:48>(v6403)
  t326 = extract<47:40>(v6403)
  t327 = extract<39:32>(v6403)
  t328 = extract<31:24>(v6403)
  t329 = extract<23:16>(v6403)
  t330 = extract<15:8>(v6403)
  t331 = extract<63:56>(v6525)
  t332 = extract<55:48>(v6525)
  t333 = extract<47:40>(v6525)
  t334 = extract<39:32>(v6525)
  t335 = extract<31:24>(v6525)
  t336 = extract<23:16>(v6525)
  t337 = extract<15:8>(v6525)
  t338 = extract<31:0>(v6881)
  t339 = (v6901 & 0x3ffffff)
  t340 = extract<31:0>(v6992)
  t341 = -(v6952)
  t342 = (v6999 + extract<31:0>(v7023))
  t343 = (v7042 & 0x3ffffff)
  t344 = (0x3ffffff & v7042)
  t345 = -(v7053)
  t346 = (extract<31:0>(v6992) + extract<31:0>(v7023))
  t347 = (v7157 & 0x3ffffff)
  t348 = (extract<31:0>(v7180) & extract<31:0>(v7023))
  t349 = (v7182 | extract<31:0>(v7155))
  t350 = extract<31:0>(v7126)
  t351 = (v7269 + v7190)
  t352 = extract<63:56>(v7467)
  t353 = extract<55:48>(v7467)
  t354 = extract<47:40>(v7467)
  t355 = extract<39:32>(v7467)
  t356 = extract<31:24>(v7467)
  t357 = extract<23:16>(v7467)
  t358 = extract<15:8>(v7467)
  t359 = extract<63:56>(v7868)
  t360 = extract<55:48>(v7868)
  t361 = extract<47:40>(v7868)
  t362 = extract<39:32>(v7868)
  t363 = extract<31:24>(v7868)
  t364 = extract<23:16>(v7868)
  t365 = extract<15:8>(v7868)
  t366 = extract<63:56>(v7881)
  t367 = extract<55:48>(v7881)
  t368 = extract<47:40>(v7881)
  t369 = extract<39:32>(v7881)
  t370 = extract<31:24>(v7881)
  t371 = extract<23:16>(v7881)
  t372 = extract<15:8>(v7881)
  t373 = extract<63:56>(v7390)
  t374 = extract<55:48>(v7390)
  t375 = extract<47:40>(v7390)
  t376 = extract<39:32>(v7390)
  t377 = extract<31:24>(v7390)
  t378 = extract<23:16>(v7390)
  t379 = extract<15:8>(v7390)
  t380 = extract<63:56>(v7929)
  t381 = extract<55:48>(v7929)
  t382 = extract<47:40>(v7929)
  t383 = extract<39:32>(v7929)
  t384 = extract<31:24>(v7929)
  t385 = extract<23:16>(v7929)
  t386 = extract<15:8>(v7929)
  t387 = extract<63:56>(v7657)
  t388 = extract<55:48>(v7657)
  t389 = extract<47:40>(v7657)
  t390 = extract<39:32>(v7657)
  t391 = extract<31:24>(v7657)
  t392 = extract<23:16>(v7657)
  t393 = extract<15:8>(v7657)
  t394 = extract<63:56>(v8604)
  t395 = extract<55:48>(v8604)
  t396 = extract<47:40>(v8604)
  t397 = extract<39:32>(v8604)
  t398 = extract<31:24>(v8604)
  t399 = extract<23:16>(v8604)
  t400 = extract<15:8>(v8604)
  t401 = extract<63:56>(v8628)
  t402 = extract<55:48>(v8628)
  t403 = extract<47:40>(v8628)
  t404 = extract<39:32>(v8628)
  t405 = extract<31:24>(v8628)
  t406 = extract<23:16>(v8628)
  t407 = extract<15:8>(v8628)
  t408 = extract<63:56>(v8624)
  t409 = extract<55:48>(v8624)
  t410 = extract<47:40>(v8624)
  t411 = extract<39:32>(v8624)
  t412 = extract<31:24>(v8624)
  t413 = extract<23:16>(v8624)
  t414 = extract<15:8>(v8624)
  t415 = extract<63:56>(v8638)
  t416 = extract<55:48>(v8638)
  t417 = extract<47:40>(v8638)
  t418 = extract<39:32>(v8638)
  t419 = extract<31:24>(v8638)
  t420 = extract<23:16>(v8638)
  t421 = extract<15:8>(v8638)
  t422 = extract<63:56>(v8616)
  t423 = extract<55:48>(v8616)
  t424 = extract<47:40>(v8616)
  t425 = extract<39:32>(v8616)
  t426 = extract<31:24>(v8616)
  t427 = extract<23:16>(v8616)
  t428 = extract<15:8>(v8616)
  t429 = (v8916 - v8889)
  t430 = extract<63:56>(v8889)
  t431 = extract<55:48>(v8889)
  t432 = extract<47:40>(v8889)
  t433 = extract<39:32>(v8889)
  t434 = extract<31:24>(v8889)
  t435 = extract<23:16>(v8889)
  t436 = extract<15:8>(v8889)
  t437 = (v8862 - v8908)
  t438 = extract<63:56>(v8799)
  t439 = extract<55:48>(v8799)
  t440 = extract<47:40>(v8799)
  t441 = extract<39:32>(v8799)
  t442 = extract<31:24>(v8799)
  t443 = extract<23:16>(v8799)
  t444 = extract<15:8>(v8799)
  t445 = extract<7:0>(v8983)
  t446 = (0x2 * extract<7:0>(v8983))
  t447 = (0x3 * extract<7:0>(v8983))
  t448 = (0x4 * extract<7:0>(v8983))
  t449 = (0x5 * extract<7:0>(v8983))
  t450 = (0x6 * extract<7:0>(v8983))
  t451 = (0x7 * extract<7:0>(v8983))
  t452 = (0x8 * extract<7:0>(v8983))
  t453 = (0x9 * extract<7:0>(v8983))
  t454 = (0xa * extract<7:0>(v8983))
  t455 = (0xb * extract<7:0>(v8983))
  t456 = (0xc * extract<7:0>(v8983))
  t457 = (0xd * extract<7:0>(v8983))
  t458 = (0xe * extract<7:0>(v8983))
  t459 = (0xf * extract<7:0>(v8983))
  t460 = (0x10 * extract<7:0>(v8983))
  t461 = (0x11 * extract<7:0>(v8983))
  t462 = (0x12 * extract<7:0>(v8983))
  t463 = (0x13 * extract<7:0>(v8983))
  t464 = (0x14 * extract<7:0>(v8983))
  t465 = (0x15 * extract<7:0>(v8983))
  t466 = (0x16 * extract<7:0>(v8983))
  t467 = (0x17 * extract<7:0>(v8983))
  t468 = (0x18 * extract<7:0>(v8983))
  t469 = (0x19 * extract<7:0>(v8983))
  t470 = (0x1a * extract<7:0>(v8983))
  t471 = (0x1b * extract<7:0>(v8983))
  t472 = (0x1c * extract<7:0>(v8983))
  t473 = (0x1d * extract<7:0>(v8983))
  t474 = (0x1e * extract<7:0>(v8983))
  t475 = (0x1f * extract<7:0>(v8983))
  t476 = (0x20 * extract<7:0>(v8983))
  t477 = (0x21 * extract<7:0>(v8983))
  t478 = (0x22 * extract<7:0>(v8983))
  t479 = (0x23 * extract<7:0>(v8983))
  t480 = (0x24 * extract<7:0>(v8983))
  t481 = (0x25 * extract<7:0>(v8983))
  t482 = (0x26 * extract<7:0>(v8983))
  t483 = (0x27 * extract<7:0>(v8983))
  t484 = (0x28 * extract<7:0>(v8983))
  t485 = (0x29 * extract<7:0>(v8983))
  t486 = (0x2a * extract<7:0>(v8983))
  t487 = (0x2b * extract<7:0>(v8983))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800e5bc4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18083760b: mov rbp, rsp
    rbp = v2809;

    // 0x180837615: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x18083761d: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x180837650: seta r13b
    r13 = t1;

    // 0x180837666: mov r8, qword ptr [r12 + 0x1a8]
    r8 = v2755;

    // 0x180837692: sub rsi, rdi
    rsi = t2;

    // 0x180837695: mov r9, rsi
    r9 = v2922;

    // 0x180837698: sub r9, r11
    r9 = t3;

    // 0x1808376a5: add r10, r9
    r10 = t4;

    // 0x1808376ac: add r11, rdi
    r11 = t5;

    // 0x1808376af: add r11, r10
    r11 = v2954;

    // 0x1808376c3: mov r9, rsi
    r9 = v2922;

    // 0x1808376c6: sub r9, rdx
    r9 = t6;

    // 0x1808376d3: add r10, r9
    r10 = t7;

    // 0x1808376e1: add rdx, rdi
    rdx = t8;

    // 0x1808376e4: add rdx, r10
    rdx = v3025;

    // 0x1808376f8: sub rsi, rdx
    rsi = t9;

    // 0x180837705: add r10, rsi
    r10 = t10;

    // 0x18083770c: add rdx, rdi
    rdx = t11;

    // 0x180837719: mov r11, r8
    r11 = v2889;

    // 0x180837723: mov rcx, r11
    rcx = v3102;

    // 0x18083772a: mov r9, r11
    r9 = v3102;

    // 0x180837734: add rdx, r10
    rdx = v3083;

    // 0x18083774c: mov r10, r8
    r10 = v2889;

    // 0x180837756: mov rcx, r10
    rcx = v3172;

    // 0x18083775d: mov rdx, r10
    rdx = v3172;

    // 0x180837774: mov r11, r8
    r11 = v2889;

    // 0x18083777e: mov rcx, r11
    rcx = v3219;

    // 0x180837785: mov rbx, r11
    rbx = v3219;

    // 0x1808377d7: mov rbx, r8
    rbx = v2889;

    // 0x1808377e1: mov rcx, rbx
    rcx = v3338;

    // 0x1808377e8: mov r14, rbx
    r14 = v3338;

    // 0x1808377ef: shr r14, cl
    r14 = v3353;

    // 0x18083782e: mov rcx, r8
    rcx = v3439;

    // 0x180837835: mov r11, r8
    r11 = v3439;

    // 0x18083786c: mov rdx, rcx
    rdx = v3520;

    // 0x180837873: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180837885: mov r8, rdi
    r8 = v3540;

    // 0x180837888: xor r8, r10
    r8 = v3542;

    // 0x18083788f: mov rcx, r8
    rcx = v3553;

    // 0x180837896: mov r9, r8
    r9 = v3553;

    // 0x1808378ad: mov rbx, rdi
    rbx = v3540;

    // 0x1808378b0: xor rbx, r11
    rbx = v3589;

    // 0x1808378b7: mov rcx, rbx
    rcx = v3600;

    // 0x1808378be: mov r8, rbx
    r8 = v3600;

    // 0x1808378e0: mov r11, rdi
    r11 = v3540;

    // 0x1808378e3: xor r11, r10
    r11 = v3651;

    // 0x1808378ea: mov rcx, r11
    rcx = v3662;

    // 0x1808378f1: mov rbx, r11
    rbx = v3662;

    // 0x180837939: sub r9, rsi
    r9 = v3751;

    // 0x18083793c: imul r9, rdx
    r9 = v3753;

    // 0x180837954: mov r11, rdi
    r11 = v3540;

    // 0x180837957: xor r11, r10
    r11 = v3785;

    // 0x18083795e: mov rcx, r11
    rcx = v3796;

    // 0x180837965: mov r14, r11
    r14 = v3796;

    // 0x180837991: mov rdx, rcx
    rdx = v3877;

    // 0x1808379a1: mov r11, rdi
    r11 = v3540;

    // 0x1808379a4: xor r11, r10
    r11 = v3883;

    // 0x1808379ab: mov rcx, r11
    rcx = v3894;

    // 0x1808379b2: mov rbx, r11
    rbx = v3894;

    // 0x1808379d6: add r9, rsi
    r9 = v3761;

    // 0x1808379d9: mov rax, rbx
    rax = v3952;

    // 0x1808379f0: add rcx, r9
    rcx = v3970;

    // 0x1808379f3: mov rsi, rcx
    rsi = v4002;

    // 0x1808379f6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x180837a08: mov r9, rcx
    r9 = v4012;

    // 0x180837a0b: mov rdx, rcx
    rdx = v4012;

    // 0x180837a15: mov rcx, r9
    rcx = v4027;

    // 0x180837a1c: mov r8, r9
    r8 = v4027;

    // 0x180837a30: mov r11, rdx
    r11 = v4018;

    // 0x180837a3a: mov rcx, r11
    rcx = v4067;

    // 0x180837a41: mov rbx, r11
    rbx = v4067;

    // 0x180837aa5: mov r11, rdx
    r11 = v4018;

    // 0x180837aaf: mov rcx, r11
    rcx = v4219;

    // 0x180837ab6: mov rbx, r11
    rbx = v4219;

    // 0x180837ae5: mov rbx, rdx
    rbx = v4018;

    // 0x180837af6: mov rcx, rbx
    rcx = v4300;

    // 0x180837afd: mov r15, rbx
    r15 = v4300;

    // 0x180837b2f: mov r15, rdi
    r15 = v3540;

    // 0x180837b32: xor r15, rbx
    r15 = v4366;

    // 0x180837b39: mov rcx, r15
    rcx = v4377;

    // 0x180837b40: mov r11, r15
    r11 = v4377;

    // 0x180837b5b: mov rax, rdi
    rax = v3540;

    // 0x180837b5e: xor rax, r12
    rax = v4417;

    // 0x180837b65: mov rcx, rax
    rcx = v4428;

    // 0x180837b6c: mov r13, rax
    r13 = v4428;

    // 0x180837ba5: mov r15, rdi
    r15 = v3540;

    // 0x180837ba8: xor r15, rax
    r15 = v4495;

    // 0x180837baf: mov rcx, r15
    rcx = v4517;

    // 0x180837bb6: mov r12, r15
    r12 = v4517;

    // 0x180837be1: xor rdi, rax
    rdi = v4573;

    // 0x180837be8: mov rcx, rdi
    rcx = v4582;

    // 0x180837bef: mov r13, rdi
    r13 = v4582;

    // 0x180837c2d: mov rdi, rdx
    rdi = v4018;

    // 0x180837c37: mov rcx, rdi
    rcx = v4686;

    // 0x180837c3e: mov r11, rdi
    r11 = v4686;

    // 0x180837c64: mov rax, r11
    rax = v4746;

    // 0x180837c67: mov r13, rsi
    r13 = v4010;

    // 0x180837c6d: mov r14, qword ptr [rbp - 0x28]
    r14 = v4174;

    // 0x180837c71: sub rax, r14
    rax = v4768;

    // 0x180837c92: mov rdx, qword ptr [rbp - 0x70]
    rdx = v2833;

    // 0x180837c9d: mov rax, qword ptr [rbp - 0xa0]
    rax = v2673;

    // 0x180837ca4: mov rsi, qword ptr [rax + 8]
    rsi = v2059;

    // 0x180837cb2: mov rbx, rsi
    rbx = v4823;

    // 0x180837cb5: xor rbx, r10
    rbx = t12;

    // 0x180837cb8: imul rbx, r10
    rbx = t13;

    // 0x180837cbc: mov rcx, rbx
    rcx = v4836;

    // 0x180837cbf: shr rcx, 0x3c
    rcx = t14;

    // 0x180837cc3: mov r11, rbx
    r11 = v4836;

    // 0x180837cc6: shr r11, 0x20
    r11 = t15;

    // 0x180837cca: shr r11, cl
    r11 = t16;

    // 0x180837cd7: mov r15, rsi
    r15 = v4823;

    // 0x180837cda: xor r15, rax
    r15 = t17;

    // 0x180837cdd: imul r15, rax
    r15 = t18;

    // 0x180837ce1: mov rcx, r15
    rcx = v4876;

    // 0x180837ce4: shr rcx, 0x3c
    rcx = t19;

    // 0x180837ce8: mov r8, r15
    r8 = v4876;

    // 0x180837ceb: shr r8, 0x20
    r8 = t20;

    // 0x180837cef: shr r8, cl
    r8 = t21;

    // 0x180837cf2: xor r11, rbx
    r11 = t22;

    // 0x180837cf5: imul r11, r10
    r11 = t23;

    // 0x180837cf9: xor r8, r15
    r8 = t24;

    // 0x180837cfc: imul r8, rax
    r8 = t25;

    // 0x180837d00: xor r11, r8
    r11 = t26;

    // 0x180837d0d: xor r10, r11
    r10 = t27;

    // 0x180837d1a: mov r11, rsi
    r11 = v4823;

    // 0x180837d1d: xor r11, rax
    r11 = t28;

    // 0x180837d20: imul r11, rax
    r11 = t29;

    // 0x180837d24: mov rcx, r11
    rcx = v4954;

    // 0x180837d27: shr rcx, 0x3c
    rcx = t30;

    // 0x180837d2b: mov rbx, r11
    rbx = v4954;

    // 0x180837d2e: shr rbx, 0x20
    rbx = t31;

    // 0x180837d32: shr rbx, cl
    rbx = t32;

    // 0x180837d35: xor rbx, r11
    rbx = t33;

    // 0x180837d38: imul rbx, rax
    rbx = t34;

    // 0x180837d3c: xor rbx, r8
    rbx = t35;

    // 0x180837d49: xor r11, rbx
    r11 = t36;

    // 0x180837d56: mov rbx, rsi
    rbx = v4823;

    // 0x180837d59: mov r9, rsi
    r9 = v4823;

    // 0x180837d5c: xor rbx, rax
    rbx = t37;

    // 0x180837d5f: imul rbx, rax
    rbx = t38;

    // 0x180837d63: mov rcx, rbx
    rcx = v5023;

    // 0x180837d66: shr rcx, 0x3c
    rcx = t39;

    // 0x180837d6a: mov r15, rbx
    r15 = v5023;

    // 0x180837d6d: shr r15, 0x20
    r15 = t40;

    // 0x180837d71: shr r15, cl
    r15 = t41;

    // 0x180837d74: or r11, r10
    r11 = t42;

    // 0x180837d77: xor r15, rbx
    r15 = t43;

    // 0x180837d7a: imul r15, rax
    r15 = t44;

    // 0x180837d7e: xor r15, r8
    r15 = t45;

    // 0x180837d8b: xor rax, r15
    rax = t46;

    // 0x180837d97: mov rsi, r14
    rsi = v4776;

    // 0x180837d9a: add r10, r13
    r10 = v4766;

    // 0x180837db1: mov r15, rcx
    r15 = v5117;

    // 0x180837dbd: or rax, r11
    rax = t47;

    // 0x180837dc0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2673;

    // 0x180837dc7: mov rdx, qword ptr [r11]
    rdx = v2710;

    // 0x180837dd1: mov rax, qword ptr [r11 + 0x38]
    rax = v2050;

    // 0x180837ddc: mov rax, qword ptr [r11 + 0x50]
    rax = v2234;

    // 0x180837de7: mov rax, qword ptr [r11 + 0x78]
    rax = v2048;

    // 0x180837def: mov rax, qword ptr [r11 + 0x80]
    rax = v2049;

    // 0x180837dfa: mov rax, qword ptr [r11 + 0xb8]
    rax = v2054;

    // 0x180837e08: mov rax, qword ptr [r11 + 0xc8]
    rax = v2051;

    // 0x180837e16: mov rax, qword ptr [r11 + 0xf0]
    rax = v2247;

    // 0x180837e2f: mov rax, qword ptr [r11 + 0x120]
    rax = v2058;

    // 0x180837e4b: mov rax, qword ptr [r11 + 0x1a0]
    rax = v2742;

    // 0x180837e63: mov r11, qword ptr [rbp - 0x18]
    r11 = v2962;

    // 0x180837e72: sete cl
    rcx = t48;

    // 0x180837e82: mov r11, r9
    r11 = v5014;

    // 0x180837e8c: xor r11, rax
    r11 = t49;

    // 0x180837e8f: imul r11, rax
    r11 = t50;

    // 0x180837e93: mov rcx, r11
    rcx = v5356;

    // 0x180837e96: shr rcx, 0x3c
    rcx = t51;

    // 0x180837e9a: mov r14, r11
    r14 = v5356;

    // 0x180837e9d: shr r14, 0x20
    r14 = t52;

    // 0x180837ea1: shr r14, cl
    r14 = t53;

    // 0x180837ea4: xor r14, r11
    r14 = t54;

    // 0x180837ea7: imul r14, rax
    r14 = t55;

    // 0x180837eab: xor r14, r8
    r14 = t56;

    // 0x180837eb5: mov rax, r14
    rax = v5396;

    // 0x180837eb8: sub rax, r13
    rax = t57;

    // 0x180837ebb: sub rax, rsi
    rax = v5416;

    // 0x180837ebe: sub rax, rdi
    rax = v5424;

    // 0x180837ec1: sub rax, rbx
    rax = v5432;

    // 0x180837ece: add rcx, rax
    rcx = t58;

    // 0x180837ed4: add r10, rbx
    r10 = v5458;

    // 0x180837eec: add rax, rcx
    rax = v5476;

    // 0x180837ef6: mov rax, r9
    rax = v5014;

    // 0x180837ef9: mov r13, qword ptr [rbp - 0xb8]
    r13 = v5312;

    // 0x180837f00: sub rax, r13
    rax = v5518;

    // 0x180837f03: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4161;

    // 0x180837f07: or rcx, r15
    rcx = v5123;

    // 0x180837f11: or r12, rcx
    r12 = v5532;

    // 0x180837f1b: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4717;

    // 0x180837f1f: or rcx, r12
    rcx = v5550;

    // 0x180837f22: mov r8, rcx
    r8 = v5570;

    // 0x180837f41: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3859;

    // 0x180837f53: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3033;

    // 0x180837f6a: mov rcx, r8
    rcx = v5577;

    // 0x180837f6d: or rcx, rdx
    rcx = v5654;

    // 0x180837f74: mov rbx, rcx
    rbx = v5676;

    // 0x180837f81: mov rdi, rsi
    rdi = v5636;

    // 0x180837f84: xor rdi, rdx
    rdi = v5682;

    // 0x180837f8b: mov rcx, rdi
    rcx = v5693;

    // 0x180837f92: mov rax, rdi
    rax = v5693;

    // 0x180837fa9: mov r11, rsi
    r11 = v5636;

    // 0x180837fac: xor r11, r8
    r11 = v5729;

    // 0x180837fb3: mov rcx, r11
    rcx = v5740;

    // 0x180837fba: mov rdi, r11
    rdi = v5740;

    // 0x180837fdc: mov r8, rsi
    r8 = v5636;

    // 0x180837fdf: xor r8, rdx
    r8 = v5791;

    // 0x180837fe6: mov rcx, r8
    rcx = v5802;

    // 0x180837fed: mov r11, r8
    r11 = v5802;

    // 0x180838028: mov rdi, rsi
    rdi = v5636;

    // 0x18083802b: xor rdi, rdx
    rdi = v5874;

    // 0x180838032: mov rcx, rdi
    rcx = v5885;

    // 0x180838039: mov r11, rdi
    r11 = v5885;

    // 0x18083805a: add rbx, r13
    rbx = v5520;

    // 0x180838061: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5243;

    // 0x180838065: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5165;

    // 0x18083806c: sub rdx, rcx
    rdx = t59;

    // 0x18083806f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3520;

    // 0x180838077: mov r15, r13
    r15 = v5520;

    // 0x18083807a: sub r15, rcx
    r15 = t60;

    // 0x18083807d: sub r15, rdi
    r15 = v5980;

    // 0x180838080: lea r9, [rdi + rcx]
    r9 = v5960;

    // 0x180838084: sub rcx, r13
    rcx = v5960;

    // 0x180838087: mov r10, rcx
    r10 = v5998;

    // 0x180838094: mov rcx, rsi
    rcx = v5636;

    // 0x18083809b: mov r8, rsi
    r8 = v5636;

    // 0x180838103: mov r8, qword ptr [rbp - 0x20]
    r8 = v3131;

    // 0x18083811b: mov r8, rsi
    r8 = v5636;

    // 0x18083813a: sub rdx, rdi
    rdx = v5964;

    // 0x180838146: imul rax, r10
    rax = v6006;

    // 0x18083814e: add r15, rax
    r15 = t61;

    // 0x180838151: mov r10, qword ptr [rbp - 0x90]
    r10 = v3733;

    // 0x180838158: imul r15, r10
    r15 = v6338;

    // 0x18083815c: add r9, r15
    r9 = t62;

    // 0x18083815f: sub rdx, r15
    rdx = t63;

    // 0x180838162: mov r8, qword ptr [rbp - 0x48]
    r8 = v4717;

    // 0x180838166: or r8, qword ptr [rbp - 0xd0]
    r8 = v3923;

    // 0x180838171: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5550;

    // 0x180838178: or rcx, r8
    rcx = v6370;

    // 0x18083817f: mov r13, rcx
    r13 = v6390;

    // 0x180838182: add rdx, r9
    rdx = v6352;

    // 0x180838196: mov r14, qword ptr [rbp - 0x70]
    r14 = v2833;

    // 0x18083819d: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2831;

    // 0x1808381a4: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5014;

    // 0x1808381ab: sub rcx, r9
    rcx = t64;

    // 0x1808381ae: add rcx, rax
    rcx = t65;

    // 0x1808381b1: mov r8, qword ptr [rbp - 0x80]
    r8 = v5191;

    // 0x1808381b5: sub r8, r9
    r8 = t66;

    // 0x1808381b8: mov r11, qword ptr [rbp - 0x40]
    r11 = v3520;

    // 0x1808381bc: mov rax, r11
    rax = v6463;

    // 0x1808381c3: sub rcx, rax
    rcx = v6445;

    // 0x1808381c6: mov rdx, rcx
    rdx = v6471;

    // 0x1808381d3: add rcx, rdx
    rcx = t67;

    // 0x1808381d6: lea rdx, [rax + r9]
    rdx = v6435;

    // 0x1808381da: sub r8, rax
    r8 = v6455;

    // 0x1808381dd: imul rcx, r10
    rcx = v6483;

    // 0x1808381e1: add rdx, rcx
    rdx = t68;

    // 0x1808381e4: sub r8, rcx
    r8 = t69;

    // 0x1808381eb: add r8, rdx
    r8 = v6505;

    // 0x1808381f2: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4018;

    // 0x1808381f9: mov rax, rdi
    rax = v6544;

    // 0x1808381fc: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5256;

    // 0x18083821c: mov rcx, rax
    rcx = v6581;

    // 0x180838222: mov r9, rdi
    r9 = v6544;

    // 0x180838229: mov rdx, r8
    rdx = v6548;

    // 0x180838232: mov rbx, rdi
    rbx = v6611;

    // 0x18083823f: mov rdi, r8
    rdi = v6548;

    // 0x180838266: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5204;

    // 0x18083826a: sub rcx, r9
    rcx = t70;

    // 0x18083826d: mov rax, rcx
    rax = v6707;

    // 0x180838270: mov rdi, rcx
    rdi = v6707;

    // 0x18083828e: sub rcx, rax
    rcx = v6740;

    // 0x18083829e: mov rcx, rdi
    rcx = v6717;

    // 0x1808382a1: sub rcx, rax
    rcx = v6766;

    // 0x1808382a4: add rax, r9
    rax = v6698;

    // 0x1808382a7: imul rdx, r10
    rdx = v6758;

    // 0x1808382ae: sub rcx, rdx
    rcx = t71;

    // 0x1808382b5: add rcx, rax
    rcx = v6788;

    // 0x1808382bc: mov rax, qword ptr [rbp - 0xe8]
    rax = v5217;

    // 0x1808382c3: sub rax, rsi
    rax = v6827;

    // 0x1808382c6: mov r11, qword ptr [rbp - 0x28]
    r11 = v5605;

    // 0x1808382ca: or r11, qword ptr [rbp - 0x98]
    r11 = v5117;

    // 0x1808382d1: or r11, qword ptr [rbp - 0x38]
    r11 = v4161;

    // 0x1808382d5: or r11, qword ptr [rbp - 0x18]
    r11 = v5327;

    // 0x1808382d9: or r11, qword ptr [rbp - 0x20]
    r11 = v6370;

    // 0x1808382e1: add r11, rsi
    r11 = v5636;

    // 0x1808382e7: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5269;

    // 0x1808382f9: lea r8d, [r12 + rdx]
    r8 = t72;

    // 0x1808382fd: mov eax, r8d
    rax = t72;

    // 0x180838300: sub r8d, ecx
    r8 = t72;

    // 0x180838303: mov r10, rdx
    r10 = v6881;

    // 0x180838306: mov rbx, rdx
    rbx = v6881;

    // 0x180838309: shr r10, 0x19
    r10 = t73;

    // 0x18083830d: mov rcx, r12
    rcx = v6206;

    // 0x180838321: and eax, ecx
    rax = t74;

    // 0x180838323: and r8d, ecx
    r8 = t75;

    // 0x180838326: mov rdx, r12
    rdx = v6206;

    // 0x180838339: mov rsi, rbx
    rsi = v6916;

    // 0x18083833c: mov rcx, rbx
    rcx = v6916;

    // 0x18083833f: shr rsi, 0x1a
    rsi = t76;

    // 0x180838343: add edx, esi
    rdx = t77;

    // 0x180838349: seta bl
    rbx = t78;

    // 0x180838356: add edx, ebx
    rdx = t79;

    // 0x180838358: mov edi, edx
    rdi = t79;

    // 0x18083835a: and edi, r15d
    rdi = t80;

    // 0x18083835d: sub edx, r10d
    rdx = t79;

    // 0x180838360: sub edx, r14d
    rdx = t79;

    // 0x180838363: and r15d, edx
    r15 = t81;

    // 0x180838366: shl rdx, 0x1a
    rdx = t82;

    // 0x18083836a: or r8, rdx
    r8 = t83;

    // 0x18083836d: mov rax, r12
    rax = v6206;

    // 0x180838374: mov rdx, rcx
    rdx = v6990;

    // 0x180838377: shr rdx, 0x33
    rdx = t84;

    // 0x18083837e: mov r12, rcx
    r12 = v6990;

    // 0x180838381: shr r12, 0x34
    r12 = t85;

    // 0x18083838e: seta cl
    rcx = t86;

    // 0x180838391: add esi, ebx
    rsi = t87;

    // 0x18083839c: sete r13b
    r13 = t88;

    // 0x1808383a0: and r13d, ebx
    r13 = t89;

    // 0x1808383a3: or r13d, ecx
    r13 = t90;

    // 0x1808383c8: add eax, r12d
    rax = t91;

    // 0x1808383cb: add eax, r13d
    rax = t92;

    // 0x1808383ce: sub eax, esi
    rax = t92;

    // 0x1808383da: and rcx, r8
    rcx = t93;

    // 0x1808383dd: shl rax, 0x34
    rax = t94;

    // 0x1808383e1: or rcx, rax
    rcx = t95;

    // 0x1808383e4: mov rax, qword ptr [rbp - 0x60]
    rax = v5654;

    // 0x1808383e8: or rax, qword ptr [rbp - 0x48]
    rax = v4717;

    // 0x1808383ec: mov rdx, rax
    rdx = v7320;

    // 0x1808383ef: mov rdi, rax
    rdi = v7320;

    // 0x1808383f2: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v5532;

    // 0x1808383f9: or rdx, rbx
    rdx = v7331;

    // 0x180838406: mov rsi, qword ptr [rbp - 0x108]
    rsi = v5230;

    // 0x18083840d: imul rax, rsi
    rax = t96;

    // 0x180838411: sub rsi, rcx
    rsi = t97;

    // 0x180838418: sub rax, rcx
    rax = t98;

    // 0x18083841b: sub rax, rsi
    rax = v7360;

    // 0x18083841e: add rsi, rcx
    rsi = v7311;

    // 0x180838421: mov r8, qword ptr [rbp - 0x18]
    r8 = v5327;

    // 0x180838429: add rax, rsi
    rax = v7376;

    // 0x18083842c: mov r14, qword ptr [rbp - 0x50]
    r14 = v6310;

    // 0x180838430: or r14, qword ptr [rbp - 0x28]
    r14 = v7398;

    // 0x180838434: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5998;

    // 0x180838438: imul r14, rdx
    r14 = v7407;

    // 0x18083843c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5312;

    // 0x180838443: add rsi, r14
    rsi = v7409;

    // 0x180838446: mov r10, qword ptr [rbp - 0x58]
    r10 = v6323;

    // 0x18083844a: sub r10, r14
    r10 = t99;

    // 0x18083844d: sub rdx, r14
    rdx = t100;

    // 0x180838450: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3923;

    // 0x18083845b: add rsi, r10
    rsi = v7415;

    // 0x18083845e: sub rdx, r10
    rdx = v7433;

    // 0x180838469: add rdx, rsi
    rdx = v7447;

    // 0x180838470: or rbx, qword ptr [rbp - 0x90]
    rbx = v3733;

    // 0x180838477: or rbx, r8
    rbx = v7486;

    // 0x18083847a: or rbx, qword ptr [rbp - 0x20]
    rbx = v7493;

    // 0x18083847e: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3503;

    // 0x18083848c: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3401;

    // 0x180838496: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5256;

    // 0x1808384a3: or rbx, qword ptr [rbp - 0x40]
    rbx = v7500;

    // 0x1808384a7: imul rbx, rdx
    rbx = v7527;

    // 0x1808384ae: or rdi, qword ptr [rbp - 0x38]
    rdi = v4161;

    // 0x1808384bc: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v5269;

    // 0x1808384c3: imul rsi, rdx
    rsi = t101;

    // 0x1808384c7: sub rdx, rcx
    rdx = t102;

    // 0x1808384ce: add rdx, rcx
    rdx = v7311;

    // 0x1808384df: sub rcx, rdx
    rcx = t103;

    // 0x1808384ec: add rdi, rcx
    rdi = t104;

    // 0x1808384f7: sub rsi, rdx
    rsi = t105;

    // 0x1808384fa: add rdx, rdi
    rdx = v7588;

    // 0x1808384fd: sub rsi, rdi
    rsi = v7627;

    // 0x180838500: mov rdi, r8
    rdi = v7384;

    // 0x180838507: add rsi, rdx
    rsi = v7635;

    // 0x18083850a: mov r14, qword ptr [rbp - 0x138]
    r14 = v3540;

    // 0x180838511: mov rcx, r14
    rcx = v7665;

    // 0x180838514: mov rdx, qword ptr [rbp - 0x120]
    rdx = v5295;

    // 0x18083851e: mov r8, r15
    r8 = v7535;

    // 0x180838521: imul r8, rcx
    r8 = v7671;

    // 0x180838539: mov rcx, qword ptr [rbp - 0x128]
    rcx = v5282;

    // 0x180838548: add rdx, rcx
    rdx = v7706;

    // 0x180838555: mov r15, qword ptr [rbp - 0x110]
    r15 = v5152;

    // 0x18083857d: mov r10, r14
    r10 = v7665;

    // 0x180838580: mov r12, r14
    r12 = v7665;

    // 0x18083859b: or rdi, r10
    rdi = v7761;

    // 0x1808385a5: mov r8, qword ptr [rbp - 0xa0]
    r8 = v2673;

    // 0x1808385ac: mov r14, qword ptr [rbp - 0x118]
    r14 = v5499;

    // 0x1808385b6: mov r9, qword ptr [rbp - 0x68]
    r9 = v5941;

    // 0x1808385be: mov r9, qword ptr [rbp - 0x88]
    r9 = v6403;

    // 0x1808385c9: mov r9, qword ptr [rbp - 0x80]
    r9 = v6525;

    // 0x1808385d1: mov r9, qword ptr [rbp - 0x78]
    r9 = v6808;

    // 0x1808385ea: mov rax, qword ptr [rbp - 0x10]
    rax = v7467;

    // 0x180838603: mov rax, qword ptr [rbp - 0xa8]
    rax = v7685;

    // 0x180838618: mov r11, r8
    r11 = v7840;

    // 0x180838634: or rdx, rax
    rdx = v8000;

    // 0x180838637: sub rdx, rcx
    rdx = v8016;

    // 0x180838647: mov r8, qword ptr [rbp - 0x38]
    r8 = v4161;

    // 0x18083864f: add rax, rcx
    rax = v7744;

    // 0x180838652: mov rcx, rax
    rcx = v8047;

    // 0x180838658: mov r9, qword ptr [rbp - 0x48]
    r9 = v4717;

    // 0x180838660: mov r10, r15
    r10 = v7726;

    // 0x180838663: mov rdx, r15
    rdx = v7726;

    // 0x180838666: sub rdx, rax
    rdx = v8073;

    // 0x180838669: mov rsi, rdx
    rsi = v8075;

    // 0x18083866c: sub rsi, rcx
    rsi = v8083;

    // 0x18083867c: add rdx, qword ptr [rbp - 0x130]
    rdx = t106;

    // 0x180838683: mov r15, qword ptr [rbp - 0x98]
    r15 = v5117;

    // 0x18083868e: sub rdx, rcx
    rdx = v8103;

    // 0x180838691: sub rdx, rdi
    rdx = v8117;

    // 0x18083869e: add rsi, rdx
    rsi = t107;

    // 0x1808386a1: add rcx, rax
    rcx = v8047;

    // 0x1808386a4: add rcx, rdi
    rcx = v8113;

    // 0x1808386b1: add rax, rcx
    rax = v8159;

    // 0x1808386b4: mov r12, qword ptr [rbp - 0x18]
    r12 = v5327;

    // 0x1808386bc: add rax, rsi
    rax = v8161;

    // 0x1808386c6: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6557;

    // 0x1808386cd: mov rax, qword ptr [rbp - 0x168]
    rax = v3263;

    // 0x1808386d4: mov rdi, qword ptr [rbp - 0x148]
    rdi = v4746;

    // 0x1808386e1: mov rsi, rax
    rsi = v8215;

    // 0x1808386e4: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5178;

    // 0x180838702: or rdx, r9
    rdx = v8241;

    // 0x180838705: imul rdx, rcx
    rdx = v8231;

    // 0x18083874f: add rcx, rax
    rcx = v8313;

    // 0x180838763: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3520;

    // 0x180838775: add rax, rcx
    rax = v8352;

    // 0x180838778: imul rax, qword ptr [rbp - 0x90]
    rax = v8354;

    // 0x180838794: sub rcx, rdx
    rcx = v8366;

    // 0x1808387b6: sub rcx, rdi
    rcx = v8388;

    // 0x1808387c0: sub rcx, r8
    rcx = v8416;

    // 0x1808387d4: sub rcx, r9
    rcx = v8436;

    // 0x1808387e8: add rsi, rbx
    rsi = v8225;

    // 0x1808387ee: add rsi, rdx
    rsi = v8488;

    // 0x1808387f1: add rsi, rdi
    rsi = v8496;

    // 0x1808387f4: add rsi, r8
    rsi = v8504;

    // 0x1808387f7: add rsi, r9
    rsi = v8512;

    // 0x1808387fa: add rsi, r10
    rsi = v8520;

    // 0x18083880d: mov r12, r11
    r12 = v7988;

    // 0x180838817: pop rbp
    rbp = v2057;

    // 0x1803c6623: mov rsp, r12
    rsp = v8554;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v7855;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v7868;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v7881;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v7894;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6871;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7390;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7929;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v7553;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7657;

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
    rax = v7964;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v7716;

    // 0x1801c151d: mov rsi, r9
    rsi = v8610;

    // 0x1801c1520: mov rbx, rcx
    rbx = v8596;

    // 0x1801c152d: imul r9, rax
    r9 = t108;

    // 0x1801c1531: mov rdi, r9
    rdi = v8770;

    // 0x1801c1534: shr rdi, 0x20
    rdi = t109;

    // 0x1801c1538: mov rcx, r9
    rcx = v8770;

    // 0x1801c153b: shr rcx, 0x3c
    rcx = t110;

    // 0x1801c153f: shr rdi, cl
    rdi = t111;

    // 0x1801c1542: mov r11, r8
    r11 = v8588;

    // 0x1801c1545: mov r13, rdx
    r13 = v8598;

    // 0x1801c1548: xor rdi, r9
    rdi = t112;

    // 0x1801c154b: imul rdi, rax
    rdi = t113;

    // 0x1801c154f: xor rdi, rsi
    rdi = t114;

    // 0x1801c1552: mov r14, qword ptr [rbx + 8]
    r14 = 0x0;

    // 0x1801c15b9: mov rbp, r14
    rbp = v8821;

    // 0x1801c15bc: sub rbp, qword ptr [rbx]
    rbp = v8832;

    // 0x1801c15c9: imul rax, rdi
    rax = t115;

    // 0x1801c15d7: xor r8, rax
    r8 = t116;

    // 0x1801c15da: mov rax, rbp
    rax = v8834;

    // 0x1801c15df: idiv r8
    rax = t117;
    rdx = t118;

    // 0x1801c15ec: imul rdx, rdi
    rdx = t119;

    // 0x1801c15fa: xor rcx, rdx
    rcx = t120;

    // 0x1801c15fd: mov r12, rax
    r12 = v8862;

    // 0x1801c1600: shr r12, cl
    r12 = t121;

    // 0x1801c1603: lea r9, [rax + rcx]
    r9 = t122;

    // 0x1801c1611: imul rcx, rdi
    rcx = t123;

    // 0x1801c161f: xor rdx, rcx
    rdx = t124;

    // 0x1801c1622: mov rcx, rdx
    rcx = v8899;

    // 0x1801c1625: sub rcx, r12
    rcx = t125;

    // 0x1801c1628: add r12, rax
    r12 = t126;

    // 0x1801c1633: cmovbe r12, r9
    r12 = t127;

    // 0x1801c163a: cmova r12, rdx
    r12 = t128;

    // 0x1801c163e: imul r8, r12
    r8 = t129;

    // 0x1801c164c: imul rax, rdi
    rax = t130;

    // 0x1801c165a: xor rcx, rsi
    rcx = t131;

    // 0x1801c165d: xor rcx, rax
    rcx = t132;

    // 0x1801c166a: imul rax, rdi
    rax = t133;

    // 0x1801c1675: sub r9, rax
    r9 = t134;

    // 0x1801c1678: mov rdx, r8
    rdx = v8955;

    // 0x1801c1680: call r9
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee7f = t142;
    *(uint8_t*)0x7fff001fee7e = t143;
    *(uint8_t*)0x7fff001fee7d = t144;
    *(uint8_t*)0x7fff001fee7c = t145;
    *(uint8_t*)0x7fff001fee7b = t146;
    *(uint8_t*)0x7fff001fee7a = t147;
    *(uint8_t*)0x7fff001fee79 = t148;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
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
    *(uint8_t*)0x7fff001feebf = t156;
    *(uint8_t*)0x7fff001feebe = t157;
    *(uint8_t*)0x7fff001feebd = t158;
    *(uint8_t*)0x7fff001feebc = t159;
    *(uint8_t*)0x7fff001feebb = t160;
    *(uint8_t*)0x7fff001feeba = t161;
    *(uint8_t*)0x7fff001feeb9 = t162;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t163;
    *(uint8_t*)0x7fff001feec6 = t164;
    *(uint8_t*)0x7fff001feec5 = t165;
    *(uint8_t*)0x7fff001feec4 = t166;
    *(uint8_t*)0x7fff001feec3 = t167;
    *(uint8_t*)0x7fff001feec2 = t168;
    *(uint8_t*)0x7fff001feec1 = t169;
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
    *(uint8_t*)0x7fff001feee7 = t170;
    *(uint8_t*)0x7fff001feee6 = t171;
    *(uint8_t*)0x7fff001feee5 = t172;
    *(uint8_t*)0x7fff001feee4 = t173;
    *(uint8_t*)0x7fff001feee3 = t174;
    *(uint8_t*)0x7fff001feee2 = t175;
    *(uint8_t*)0x7fff001feee1 = t176;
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
    *(uint8_t*)0x7fff001feeff = t177;
    *(uint8_t*)0x7fff001feefe = t178;
    *(uint8_t*)0x7fff001feefd = t179;
    *(uint8_t*)0x7fff001feefc = t180;
    *(uint8_t*)0x7fff001feefb = t181;
    *(uint8_t*)0x7fff001feefa = t182;
    *(uint8_t*)0x7fff001feef9 = t183;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t184;
    *(uint8_t*)0x7fff001fef0e = t185;
    *(uint8_t*)0x7fff001fef0d = t186;
    *(uint8_t*)0x7fff001fef0c = t187;
    *(uint8_t*)0x7fff001fef0b = t188;
    *(uint8_t*)0x7fff001fef0a = t189;
    *(uint8_t*)0x7fff001fef09 = t190;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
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
    *(uint8_t*)0x7fff001fef37 = t191;
    *(uint8_t*)0x7fff001fef36 = t192;
    *(uint8_t*)0x7fff001fef35 = t193;
    *(uint8_t*)0x7fff001fef34 = t194;
    *(uint8_t*)0x7fff001fef33 = t195;
    *(uint8_t*)0x7fff001fef32 = t196;
    *(uint8_t*)0x7fff001fef31 = t197;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef7f = t205;
    *(uint8_t*)0x7fff001fef7e = t206;
    *(uint8_t*)0x7fff001fef7d = t207;
    *(uint8_t*)0x7fff001fef7c = t208;
    *(uint8_t*)0x7fff001fef7b = t209;
    *(uint8_t*)0x7fff001fef7a = t210;
    *(uint8_t*)0x7fff001fef79 = t211;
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
    *(uint8_t*)0x7fff001fefbf = t212;
    *(uint8_t*)0x7fff001fefbe = t213;
    *(uint8_t*)0x7fff001fefbd = t214;
    *(uint8_t*)0x7fff001fefbc = t215;
    *(uint8_t*)0x7fff001fefbb = t216;
    *(uint8_t*)0x7fff001fefba = t217;
    *(uint8_t*)0x7fff001fefb9 = t218;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f4e6d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800e5bd5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800e5be3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1800e5bf5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x1800e5c07: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x1800e5c1c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x18083760a: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18083763c: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa058479705c8136f;

    // 0x18083763f: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18083764d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa058479705c81370;

    // 0x180837660: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8f48502322f7908;

    // 0x180837678: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x8f48502322f7907;

    // 0x1808376b2: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t219;
    *(uint8_t*)0x7fff001fee1e = t220;
    *(uint8_t*)0x7fff001fee1d = t221;
    *(uint8_t*)0x7fff001fee1c = t222;
    *(uint8_t*)0x7fff001fee1b = t223;
    *(uint8_t*)0x7fff001fee1a = t224;
    *(uint8_t*)0x7fff001fee19 = t225;
    *(uint64_t*)0x7fff001fee18 = v2962;

    // 0x1808376da: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t226;
    *(uint8_t*)0x7fff001fecf6 = t227;
    *(uint8_t*)0x7fff001fecf5 = t228;
    *(uint8_t*)0x7fff001fecf4 = t229;
    *(uint8_t*)0x7fff001fecf3 = t230;
    *(uint8_t*)0x7fff001fecf2 = t231;
    *(uint8_t*)0x7fff001fecf1 = t232;
    *(uint64_t*)0x7fff001fecf0 = v2831;

    // 0x1808376e7: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t233;
    *(uint8_t*)0x7fff001fedd6 = t234;
    *(uint8_t*)0x7fff001fedd5 = t235;
    *(uint8_t*)0x7fff001fedd4 = t236;
    *(uint8_t*)0x7fff001fedd3 = t237;
    *(uint8_t*)0x7fff001fedd2 = t238;
    *(uint8_t*)0x7fff001fedd1 = t239;
    *(uint64_t*)0x7fff001fedd0 = v3033;

    // 0x180837737: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t240;
    *(uint8_t*)0x7fff001fee16 = t241;
    *(uint8_t*)0x7fff001fee15 = t242;
    *(uint8_t*)0x7fff001fee14 = t243;
    *(uint8_t*)0x7fff001fee13 = t244;
    *(uint8_t*)0x7fff001fee12 = t245;
    *(uint8_t*)0x7fff001fee11 = t246;
    *(uint64_t*)0x7fff001fee10 = v3131;

    // 0x18083779d: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x44;
    *(uint8_t*)0x7fff001fecce = 0xc2;
    *(uint8_t*)0x7fff001feccd = 0x87;
    *(uint8_t*)0x7fff001feccc = 0xa0;
    *(uint8_t*)0x7fff001feccb = 0x94;
    *(uint8_t*)0x7fff001fecca = 0xb7;
    *(uint8_t*)0x7fff001fecc9 = 0xca;
    *(uint64_t*)0x7fff001fecc8 = v3263;

    // 0x1808377c6: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3314;

    // 0x18083780e: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v3401;

    // 0x180837855: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x137ce2e349495228;

    // 0x18083785b: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3503;

    // 0x18083786f: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3520;

    // 0x180837928: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3733;

    // 0x180837943: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3765;

    // 0x18083798a: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3859;

    // 0x1808379be: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3923;

    // 0x1808379cf: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = 0xa;
    *(uint8_t*)0x7fff001fece6 = 0x6b;
    *(uint8_t*)0x7fff001fece5 = 0xd6;
    *(uint8_t*)0x7fff001fece4 = 0xdb;
    *(uint8_t*)0x7fff001fece3 = 0xbb;
    *(uint8_t*)0x7fff001fece2 = 0xc1;
    *(uint8_t*)0x7fff001fece1 = 0xc3;
    *(uint64_t*)0x7fff001fece0 = v3952;

    // 0x180837a59: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x29;
    *(uint8_t*)0x7fff001fedc6 = 0xc5;
    *(uint8_t*)0x7fff001fedc5 = 0xe7;
    *(uint8_t*)0x7fff001fedc4 = 0xc7;
    *(uint8_t*)0x7fff001fedc3 = 0x5d;
    *(uint8_t*)0x7fff001fedc2 = 0xb;
    *(uint8_t*)0x7fff001fedc1 = 0x42;
    *(uint64_t*)0x7fff001fedc0 = v2833;

    // 0x180837a7b: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4161;

    // 0x180837a83: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v4174;

    // 0x180837a94: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfc69a79ede131be1;

    // 0x180837ad4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdd98381649845d77;

    // 0x180837ae8: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xed;
    *(uint8_t*)0x7fff001fed46 = 0x63;
    *(uint8_t*)0x7fff001fed45 = 0x34;
    *(uint8_t*)0x7fff001fed44 = 0x6;
    *(uint8_t*)0x7fff001fed43 = 0xa;
    *(uint8_t*)0x7fff001fed42 = 0xc4;
    *(uint8_t*)0x7fff001fed41 = 0xa2;
    *(uint64_t*)0x7fff001fed40 = v4018;

    // 0x180837b1e: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x68f17cddf0bfa4d4;

    // 0x180837b4a: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v2673;

    // 0x180837b9e: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3540;

    // 0x180837c4f: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4717;

    // 0x180837c5d: mov qword ptr [rbp - 0x148], r11
    *(uint8_t*)0x7fff001fecef = 0x26;
    *(uint8_t*)0x7fff001fecee = 0x4d;
    *(uint8_t*)0x7fff001feced = 0x81;
    *(uint8_t*)0x7fff001fecec = 0xe7;
    *(uint8_t*)0x7fff001feceb = 0xdf;
    *(uint8_t*)0x7fff001fecea = 0xfe;
    *(uint8_t*)0x7fff001fece9 = 0x65;
    *(uint64_t*)0x7fff001fece8 = v4746;

    // 0x180837c96: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x65f09f31d7b1359c;

    // 0x180837db4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5117;

    // 0x180837dca: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = 0x3;
    *(uint8_t*)0x7fff001fed26 = 0x42;
    *(uint8_t*)0x7fff001fed25 = 0x54;
    *(uint8_t*)0x7fff001fed24 = 0xa9;
    *(uint8_t*)0x7fff001fed23 = 0xa4;
    *(uint8_t*)0x7fff001fed22 = 0x4;
    *(uint8_t*)0x7fff001fed21 = 0x3e;
    *(uint64_t*)0x7fff001fed20 = v5152;

    // 0x180837dd5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t247;
    *(uint8_t*)0x7fff001fedae = t248;
    *(uint8_t*)0x7fff001fedad = t249;
    *(uint8_t*)0x7fff001fedac = t250;
    *(uint8_t*)0x7fff001fedab = t251;
    *(uint8_t*)0x7fff001fedaa = t252;
    *(uint8_t*)0x7fff001feda9 = t253;
    *(uint64_t*)0x7fff001feda8 = v5165;

    // 0x180837de0: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v5178;

    // 0x180837deb: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t254;
    *(uint8_t*)0x7fff001fedb6 = t255;
    *(uint8_t*)0x7fff001fedb5 = t256;
    *(uint8_t*)0x7fff001fedb4 = t257;
    *(uint8_t*)0x7fff001fedb3 = t258;
    *(uint8_t*)0x7fff001fedb2 = t259;
    *(uint8_t*)0x7fff001fedb1 = t260;
    *(uint64_t*)0x7fff001fedb0 = v5191;

    // 0x180837df6: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t261;
    *(uint8_t*)0x7fff001fedbe = t262;
    *(uint8_t*)0x7fff001fedbd = t263;
    *(uint8_t*)0x7fff001fedbc = t264;
    *(uint8_t*)0x7fff001fedbb = t265;
    *(uint8_t*)0x7fff001fedba = t266;
    *(uint8_t*)0x7fff001fedb9 = t267;
    *(uint64_t*)0x7fff001fedb8 = v5204;

    // 0x180837e01: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t268;
    *(uint8_t*)0x7fff001fed4e = t269;
    *(uint8_t*)0x7fff001fed4d = t270;
    *(uint8_t*)0x7fff001fed4c = t271;
    *(uint8_t*)0x7fff001fed4b = t272;
    *(uint8_t*)0x7fff001fed4a = t273;
    *(uint8_t*)0x7fff001fed49 = t274;
    *(uint64_t*)0x7fff001fed48 = v5217;

    // 0x180837e0f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t275;
    *(uint8_t*)0x7fff001fed2e = t276;
    *(uint8_t*)0x7fff001fed2d = t277;
    *(uint8_t*)0x7fff001fed2c = t278;
    *(uint8_t*)0x7fff001fed2b = t279;
    *(uint8_t*)0x7fff001fed2a = t280;
    *(uint8_t*)0x7fff001fed29 = t281;
    *(uint64_t*)0x7fff001fed28 = v5230;

    // 0x180837e1d: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t282;
    *(uint8_t*)0x7fff001fee26 = t283;
    *(uint8_t*)0x7fff001fee25 = t284;
    *(uint8_t*)0x7fff001fee24 = t285;
    *(uint8_t*)0x7fff001fee23 = t286;
    *(uint8_t*)0x7fff001fee22 = t287;
    *(uint8_t*)0x7fff001fee21 = t288;
    *(uint64_t*)0x7fff001fee20 = v5243;

    // 0x180837e28: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x4;
    *(uint64_t*)0x7fff001fed80 = v5256;

    // 0x180837e36: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t289;
    *(uint8_t*)0x7fff001fed76 = t290;
    *(uint8_t*)0x7fff001fed75 = t291;
    *(uint8_t*)0x7fff001fed74 = t292;
    *(uint8_t*)0x7fff001fed73 = t293;
    *(uint8_t*)0x7fff001fed72 = t294;
    *(uint8_t*)0x7fff001fed71 = t295;
    *(uint64_t*)0x7fff001fed70 = v5269;

    // 0x180837e44: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5282;

    // 0x180837e52: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x64;
    *(uint8_t*)0x7fff001fed16 = 0x6e;
    *(uint8_t*)0x7fff001fed15 = 0xe2;
    *(uint8_t*)0x7fff001fed14 = 0x6e;
    *(uint8_t*)0x7fff001fed13 = 0x96;
    *(uint8_t*)0x7fff001fed12 = 0xe5;
    *(uint8_t*)0x7fff001fed11 = 0x5c;
    *(uint64_t*)0x7fff001fed10 = v5295;

    // 0x180837e6b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5312;

    // 0x180837e85: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t296;
    *(uint8_t*)0x7fff001fed56 = t297;
    *(uint8_t*)0x7fff001fed55 = t298;
    *(uint8_t*)0x7fff001fed54 = t299;
    *(uint8_t*)0x7fff001fed53 = t300;
    *(uint8_t*)0x7fff001fed52 = t301;
    *(uint8_t*)0x7fff001fed51 = t302;
    *(uint64_t*)0x7fff001fed50 = v5014;

    // 0x180837eae: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = t303;
    *(uint8_t*)0x7fff001fed06 = t304;
    *(uint8_t*)0x7fff001fed05 = t305;
    *(uint8_t*)0x7fff001fed04 = t306;
    *(uint8_t*)0x7fff001fed03 = t307;
    *(uint8_t*)0x7fff001fed02 = t308;
    *(uint8_t*)0x7fff001fed01 = t309;
    *(uint64_t*)0x7fff001fed00 = v5396;

    // 0x180837ee4: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5327;

    // 0x180837eef: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x11;
    *(uint8_t*)0x7fff001fed1e = 0x20;
    *(uint8_t*)0x7fff001fed1d = 0xef;
    *(uint8_t*)0x7fff001fed1c = 0x91;
    *(uint8_t*)0x7fff001fed1b = 0xca;
    *(uint8_t*)0x7fff001fed1a = 0x64;
    *(uint8_t*)0x7fff001fed19 = 0x1e;
    *(uint64_t*)0x7fff001fed18 = v5499;

    // 0x180837f0a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5532;

    // 0x180837f14: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5550;

    // 0x180837f25: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5570;

    // 0x180837f3d: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5605;

    // 0x180837f66: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5654;

    // 0x18083805d: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5941;

    // 0x18083808a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t310;
    *(uint8_t*)0x7fff001fee26 = t311;
    *(uint8_t*)0x7fff001fee25 = t312;
    *(uint8_t*)0x7fff001fee24 = t313;
    *(uint8_t*)0x7fff001fee23 = t314;
    *(uint8_t*)0x7fff001fee22 = t315;
    *(uint8_t*)0x7fff001fee21 = t316;
    *(uint64_t*)0x7fff001fee20 = v5998;

    // 0x1808380cf: cmp r14d, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1808380e2: test r12d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808380f6: cmp r8d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180838142: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6310;

    // 0x18083814a: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t317;
    *(uint8_t*)0x7fff001fedde = t318;
    *(uint8_t*)0x7fff001feddd = t319;
    *(uint8_t*)0x7fff001feddc = t320;
    *(uint8_t*)0x7fff001feddb = t321;
    *(uint8_t*)0x7fff001fedda = t322;
    *(uint8_t*)0x7fff001fedd9 = t323;
    *(uint64_t*)0x7fff001fedd8 = v6323;

    // 0x18083816d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6370;

    // 0x180838185: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t324;
    *(uint8_t*)0x7fff001fedae = t325;
    *(uint8_t*)0x7fff001fedad = t326;
    *(uint8_t*)0x7fff001fedac = t327;
    *(uint8_t*)0x7fff001fedab = t328;
    *(uint8_t*)0x7fff001fedaa = t329;
    *(uint8_t*)0x7fff001feda9 = t330;
    *(uint64_t*)0x7fff001feda8 = v6403;

    // 0x1808381ee: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t331;
    *(uint8_t*)0x7fff001fedb6 = t332;
    *(uint8_t*)0x7fff001fedb5 = t333;
    *(uint8_t*)0x7fff001fedb4 = t334;
    *(uint8_t*)0x7fff001fedb3 = t335;
    *(uint8_t*)0x7fff001fedb2 = t336;
    *(uint8_t*)0x7fff001fedb1 = t337;
    *(uint64_t*)0x7fff001fedb0 = v6525;

    // 0x18083820d: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6557;

    // 0x180838250: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x60ac4a25b;

    // 0x180838259: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808382b8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x1;
    *(uint8_t*)0x7fff001fedbb = 0x80;
    *(uint8_t*)0x7fff001fedba = 0x30;
    *(uint8_t*)0x7fff001fedb9 = 0x41;
    *(uint64_t*)0x7fff001fedb8 = v6808;

    // 0x1808382f9: lea r8d, [r12 + rdx]
    *(bytes<0>*)<sym> = t338;

    // 0x180838321: and eax, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x180838323: and r8d, ecx
    *(bytes<0>*)<sym> = t339;

    // 0x180838343: add edx, esi
    *(bytes<0>*)<sym> = t340;

    // 0x180838347: cmp edi, eax
    *(bytes<0>*)<sym> = t341;

    // 0x18083834f: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180838356: add edx, ebx
    *(bytes<0>*)<sym> = t342;

    // 0x18083835a: and edi, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x180838363: and r15d, edx
    *(bytes<0>*)<sym> = t344;

    // 0x18083838b: cmp r13d, edi
    *(bytes<0>*)<sym> = t345;

    // 0x180838391: add esi, ebx
    *(bytes<0>*)<sym> = t346;

    // 0x180838396: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = t347;

    // 0x1808383a0: and r13d, ebx
    *(bytes<0>*)<sym> = t348;

    // 0x1808383a3: or r13d, ecx
    *(bytes<0>*)<sym> = t349;

    // 0x1808383a8: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808383b6: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808383c8: add eax, r12d
    *(bytes<0>*)<sym> = t350;

    // 0x1808383cb: add eax, r13d
    *(bytes<0>*)<sym> = t351;

    // 0x18083846c: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t352;
    *(uint8_t*)0x7fff001fee26 = t353;
    *(uint8_t*)0x7fff001fee25 = t354;
    *(uint8_t*)0x7fff001fee24 = t355;
    *(uint8_t*)0x7fff001fee23 = t356;
    *(uint8_t*)0x7fff001fee22 = t357;
    *(uint8_t*)0x7fff001fee21 = t358;
    *(uint64_t*)0x7fff001fee20 = v7467;

    // 0x180838528: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7685;

    // 0x18083858d: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x24;

    // 0x1808385a2: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808385b3: mov qword ptr [r8], r14
    *(uint8_t*)0x7fff001fee47 = 0x11;
    *(uint8_t*)0x7fff001fee46 = 0x20;
    *(uint8_t*)0x7fff001fee45 = 0xef;
    *(uint8_t*)0x7fff001fee44 = 0x91;
    *(uint8_t*)0x7fff001fee43 = 0xca;
    *(uint8_t*)0x7fff001fee42 = 0x64;
    *(uint8_t*)0x7fff001fee41 = 0x1e;
    *(uint64_t*)0x7fff001fee40 = v7842;

    // 0x1808385ba: mov qword ptr [r8 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7855;

    // 0x1808385c5: mov qword ptr [r8 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t359;
    *(uint8_t*)0x7fff001fee7e = t360;
    *(uint8_t*)0x7fff001fee7d = t361;
    *(uint8_t*)0x7fff001fee7c = t362;
    *(uint8_t*)0x7fff001fee7b = t363;
    *(uint8_t*)0x7fff001fee7a = t364;
    *(uint8_t*)0x7fff001fee79 = t365;
    *(uint64_t*)0x7fff001fee78 = v7868;

    // 0x1808385cd: mov qword ptr [r8 + 0x78], r9
    *(uint8_t*)0x7fff001feebf = t366;
    *(uint8_t*)0x7fff001feebe = t367;
    *(uint8_t*)0x7fff001feebd = t368;
    *(uint8_t*)0x7fff001feebc = t369;
    *(uint8_t*)0x7fff001feebb = t370;
    *(uint8_t*)0x7fff001feeba = t371;
    *(uint8_t*)0x7fff001feeb9 = t372;
    *(uint64_t*)0x7fff001feeb8 = v7881;

    // 0x1808385d5: mov qword ptr [r8 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x1;
    *(uint8_t*)0x7fff001feec3 = 0x80;
    *(uint8_t*)0x7fff001feec2 = 0x30;
    *(uint8_t*)0x7fff001feec1 = 0x41;
    *(uint64_t*)0x7fff001feec0 = v7894;

    // 0x1808385dc: mov qword ptr [r8 + 0xb8], r11
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v6871;

    // 0x1808385e3: mov qword ptr [r8 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t373;
    *(uint8_t*)0x7fff001fef0e = t374;
    *(uint8_t*)0x7fff001fef0d = t375;
    *(uint8_t*)0x7fff001fef0c = t376;
    *(uint8_t*)0x7fff001fef0b = t377;
    *(uint8_t*)0x7fff001fef0a = t378;
    *(uint8_t*)0x7fff001fef09 = t379;
    *(uint64_t*)0x7fff001fef08 = v7390;

    // 0x1808385ee: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t380;
    *(uint8_t*)0x7fff001fef36 = t381;
    *(uint8_t*)0x7fff001fef35 = t382;
    *(uint8_t*)0x7fff001fef34 = t383;
    *(uint8_t*)0x7fff001fef33 = t384;
    *(uint8_t*)0x7fff001fef32 = t385;
    *(uint8_t*)0x7fff001fef31 = t386;
    *(uint64_t*)0x7fff001fef30 = v7929;

    // 0x1808385f5: mov qword ptr [r8 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v7553;

    // 0x1808385fc: mov qword ptr [r8 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t387;
    *(uint8_t*)0x7fff001fef66 = t388;
    *(uint8_t*)0x7fff001fef65 = t389;
    *(uint8_t*)0x7fff001fef64 = t390;
    *(uint8_t*)0x7fff001fef63 = t391;
    *(uint8_t*)0x7fff001fef62 = t392;
    *(uint8_t*)0x7fff001fef61 = t393;
    *(uint64_t*)0x7fff001fef60 = v7657;

    // 0x18083860a: mov qword ptr [r8 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7964;

    // 0x180838611: mov qword ptr [r8 + 0x190], rdx
    *(uint64_t*)0x7fff001fefd0 = v7716;

    // 0x1808386bf: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8175;

    // 0x180838719: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8269;

    // 0x18083872a: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v8288;

    // 0x180838752: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v8325;

    // 0x1803c6626: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x1803c662b;

    // 0x1803c6633: call 0x1801c150a
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x1803c6638;

    // 0x1801c150a: push r15
    *(uint8_t*)0x7fff001feff7 = t394;
    *(uint8_t*)0x7fff001feff6 = t395;
    *(uint8_t*)0x7fff001feff5 = t396;
    *(uint8_t*)0x7fff001feff4 = t397;
    *(uint8_t*)0x7fff001feff3 = t398;
    *(uint8_t*)0x7fff001feff2 = t399;
    *(uint8_t*)0x7fff001feff1 = t400;
    *(uint64_t*)0x7fff001feff0 = v8604;

    // 0x1801c150c: push r14
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v8608;

    // 0x1801c150e: push r13
    *(uint8_t*)0x7fff001fefe7 = t401;
    *(uint8_t*)0x7fff001fefe6 = t402;
    *(uint8_t*)0x7fff001fefe5 = t403;
    *(uint8_t*)0x7fff001fefe4 = t404;
    *(uint8_t*)0x7fff001fefe3 = t405;
    *(uint8_t*)0x7fff001fefe2 = t406;
    *(uint8_t*)0x7fff001fefe1 = t407;
    *(uint64_t*)0x7fff001fefe0 = v8628;

    // 0x1801c1510: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v8618;

    // 0x1801c1512: push rsi
    *(uint8_t*)0x7fff001fefd7 = t408;
    *(uint8_t*)0x7fff001fefd6 = t409;
    *(uint8_t*)0x7fff001fefd5 = t410;
    *(uint8_t*)0x7fff001fefd4 = t411;
    *(uint8_t*)0x7fff001fefd3 = t412;
    *(uint8_t*)0x7fff001fefd2 = t413;
    *(uint8_t*)0x7fff001fefd1 = t414;
    *(uint64_t*)0x7fff001fefd0 = v8624;

    // 0x1801c1513: push rdi
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v8582;

    // 0x1801c1514: push rbp
    *(uint8_t*)0x7fff001fefc7 = t415;
    *(uint8_t*)0x7fff001fefc6 = t416;
    *(uint8_t*)0x7fff001fefc5 = t417;
    *(uint8_t*)0x7fff001fefc4 = t418;
    *(uint8_t*)0x7fff001fefc3 = t419;
    *(uint8_t*)0x7fff001fefc2 = t420;
    *(uint8_t*)0x7fff001fefc1 = t421;
    *(uint64_t*)0x7fff001fefc0 = v8638;

    // 0x1801c1515: push rbx
    *(uint8_t*)0x7fff001fefbf = t422;
    *(uint8_t*)0x7fff001fefbe = t423;
    *(uint8_t*)0x7fff001fefbd = t424;
    *(uint8_t*)0x7fff001fefbc = t425;
    *(uint8_t*)0x7fff001fefbb = t426;
    *(uint8_t*)0x7fff001fefba = t427;
    *(uint8_t*)0x7fff001fefb9 = t428;
    *(uint64_t*)0x7fff001fefb8 = v8616;

    // 0x1801c1556: cmp r14, qword ptr [rbx + 0x10]
    *(bytes<0>*)<sym> = v8821;

    // 0x1801c15dd: cqo
    *(bytes<0>*)<sym> = 0x0;

    // 0x1801c162b: cmp r12, r9
    *(bytes<0>*)<sym> = t429;

    // 0x1801c162e: mov qword ptr [rsp + 0x60], r9
    *(uint8_t*)0x7fff001fef87 = t430;
    *(uint8_t*)0x7fff001fef86 = t431;
    *(uint8_t*)0x7fff001fef85 = t432;
    *(uint8_t*)0x7fff001fef84 = t433;
    *(uint8_t*)0x7fff001fef83 = t434;
    *(uint8_t*)0x7fff001fef82 = t435;
    *(uint8_t*)0x7fff001fef81 = t436;
    *(uint64_t*)0x7fff001fef80 = v8889;

    // 0x1801c1637: cmp rax, rcx
    *(bytes<0>*)<sym> = t437;

    // 0x1801c167b: mov qword ptr [rsp + 0x30], r11
    *(uint8_t*)0x7fff001fef57 = t438;
    *(uint8_t*)0x7fff001fef56 = t439;
    *(uint8_t*)0x7fff001fef55 = t440;
    *(uint8_t*)0x7fff001fef54 = t441;
    *(uint8_t*)0x7fff001fef53 = t442;
    *(uint8_t*)0x7fff001fef52 = t443;
    *(uint8_t*)0x7fff001fef51 = t444;
    *(uint64_t*)0x7fff001fef50 = v8799;

    // 0x1801c1680: call r9
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1c;
    *(uint8_t*)0x7fff001fef19 = 0x16;
    *(uint64_t*)0x7fff001fef18 = 0x1801c1683;

    // 0x9c9542f79b2e7923: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x9c9542f79b2e7925: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x9c9542f79b2e7927: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x9c9542f79b2e7929: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x9c9542f79b2e792b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x9c9542f79b2e792d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x9c9542f79b2e792f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x9c9542f79b2e7931: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x9c9542f79b2e7933: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x9c9542f79b2e7935: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x9c9542f79b2e7937: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x9c9542f79b2e7939: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x9c9542f79b2e793b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x9c9542f79b2e793d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x9c9542f79b2e793f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x9c9542f79b2e7941: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x9c9542f79b2e7943: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x9c9542f79b2e7945: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x9c9542f79b2e7947: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x9c9542f79b2e7949: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x9c9542f79b2e794b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x9c9542f79b2e794d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x9c9542f79b2e794f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x9c9542f79b2e7951: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x9c9542f79b2e7953: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x9c9542f79b2e7955: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x9c9542f79b2e7957: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x9c9542f79b2e7959: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x9c9542f79b2e795b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x9c9542f79b2e795d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x9c9542f79b2e795f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x9c9542f79b2e7961: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x9c9542f79b2e7963: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x9c9542f79b2e7965: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x9c9542f79b2e7967: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x9c9542f79b2e7969: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x9c9542f79b2e796b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x9c9542f79b2e796d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x9c9542f79b2e796f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x9c9542f79b2e7971: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x9c9542f79b2e7973: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x9c9542f79b2e7975: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x9c9542f79b2e7977: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;
```
