# Devirtualized pseudocode — chain bdll_1803b31f5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803b31f5` |
| seed | `0xc671fdf222f22532` |
| insns_emulated | `3883` |
| expected_insns | `1343` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x2bb11267f88dd562` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1296 |
| raw mem_writes | 6303 |
| stmts after lifting | 2831 |
| constant-only writes before fold | 1583 |
| constant-only writes after fold  | 1583 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 909 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.28 |

## Final register state (meta.final_regs)

```
   rax = 0x2bb11267f88dc272
   rcx = 0x7d31b83fa178550d
   rdx = 0x1fcf80dd6a7fca10
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x2bb11267f88dd564
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2835)
    t2 = zext<?>(v2840)
    t3 = (v2848 >> 0x1e)
    t4 = concat(0x0, ((v2866 == 1) ? 0x1 : 0x0))
    t5 = zext<?>(v2874)
    t6 = (v2883 << 0x1e)
    t7 = (v2841 | v2885)
    t8 = (v2899 >> 0x3c)
    t9 = concat(extract<63:8>(v2875), ((v2913 == 1) ? 0x1 : 0x0))
   t10 = concat(0x0, (((v2866 == 1) ? 0x1 : 0x0) & ((v2913 == 1) ? 0x1 : 0x0)))
   t11 = concat(0x0, ((((v2866 == 1) ? 0x1 : 0x0) & ((v2913 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2901)))
   t12 = zext<?>(v2933)
   t13 = (v2934 << 0x3c)
   t14 = (v2892 & v2943)
   t15 = (v2945 | v2936)
   t16 = (v3025 - v2952)
   t17 = zext<?>(v3555)
   t18 = zext<?>(v3558)
   t19 = zext<?>(v3575)
   t20 = zext<?>(v3578)
   t21 = (v2805 >> 0x17)
   t22 = zext<?>(v3615)
   t23 = zext<?>(v3618)
   t24 = zext<?>(v3645)
   t25 = zext<?>(v3648)
   t26 = (v3649 << 0x17)
   t27 = (v3579 | v3659)
   t28 = zext<?>(v3673)
   t29 = (v3553 >> 0x2e)
   t30 = zext<?>(v3707)
   t31 = zext<?>(v3710)
   t32 = (v3666 & v3719)
   t33 = (v3721 + v3399)
   t34 = (v3711 << 0x2e)
   t35 = (v3728 + v3736)
   t36 = (v3743 - v3390)
   t37 = (v3751 - v3547)
   t38 = zext<?>(v4982)
   t39 = zext<?>(v4987)
   t40 = zext<?>(v5005)
   t41 = (v5006 << 0x17)
   t42 = (v4988 | v5016)
   t43 = zext<?>(v5030)
   t44 = zext<?>(v5048)
   t45 = (v5049 << 0x2e)
   t46 = (v5023 & v5066)
   t47 = (v5068 | v5064)
   t48 = (v5075 - v5278)
   t49 = (v5280 - v4976)
   t50 = (v5670 ^ v5666)
   t51 = (v5672 * v5666)
   t52 = (v5683 >> 0x3c)
   t53 = (v5692 >> 0x20)
   t54 = (v5694 >> (zext<64>(extract<7:0>(v5685)) & 0x3f))
   t55 = (v5701 ^ v5679)
   t56 = (v5718 * v5666)
   t57 = (v5731 ^ v5729)
   t58 = (v5733 * v5729)
   t59 = (v5744 >> 0x3c)
   t60 = (v5753 >> 0x20)
   t61 = (v5755 >> (zext<64>(extract<7:0>(v5746)) & 0x3f))
   t62 = (v5762 ^ v5740)
   t63 = (v5769 * v5729)
   t64 = (v5725 ^ v5776)
   t65 = (v5787 ^ v5780)
   t66 = (v5809 ^ v5807)
   t67 = (v5811 * v5807)
   t68 = (v5822 >> 0x3c)
   t69 = (v5831 >> 0x20)
   t70 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
   t71 = (v5840 ^ v5818)
   t72 = (v5847 * v5807)
   t73 = (v5854 ^ v5776)
   t74 = (v5867 ^ v5865)
   t75 = (v5869 * v5865)
   t76 = (v5880 >> 0x3c)
   t77 = (v5889 >> 0x20)
   t78 = (v5891 >> (zext<64>(extract<7:0>(v5882)) & 0x3f))
   t79 = (v5905 ^ v5858)
   t80 = (v5898 ^ v5876)
   t81 = (v5925 * v5865)
   t82 = (v5932 ^ v5776)
   t83 = (v5943 ^ v5936)
   t84 = (v5907 | v5789)
   t85 = (v6075 | v5952)
   t86 = concat(0x0, ((v6094 == 1) ? 0x1 : 0x0))
   t87 = (v6100 ^ v6098)
   t88 = (v6102 * v6098)
   t89 = (v6113 >> 0x3c)
   t90 = (v6122 >> 0x20)
   t91 = (v6124 >> (zext<64>(extract<7:0>(v6115)) & 0x3f))
   t92 = (v6131 ^ v6109)
   t93 = (v6140 * v6098)
   t94 = (v6147 ^ v5776)
   t95 = (v6053 + v6151)
   t96 = (v6179 + v6171)
   t97 = -(v7582)
   t98 = (v7556 - v7582)
   t99 = zext<?>(v7673)
  t100 = zext<?>(v7678)
  t101 = zext<?>(v7686)
  t102 = zext<?>(v7695)
  t103 = zext<?>(v7702)
  t104 = (v7671 >> 0x1d)
  t105 = (v7718 >> 0x1d)
  t106 = zext<?>(v7727)
  t107 = zext<?>(v7735)
  t108 = zext<?>(v7740)
  t109 = zext<?>(v7748)
  t110 = zext<?>(v7756)
  t111 = (v7766 >> 0x1e)
  t112 = (v7777 >> 0x1e)
  t113 = zext<?>(v7786)
  t114 = zext<?>(v7789)
  t115 = concat(0x0, (((~(v7806) & ~(v7810)) == 1) ? 0x1 : 0x0))
  t116 = concat(0x0, (((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0))
  t117 = zext<?>(v7831)
  t118 = zext<?>(v7842)
  t119 = zext<?>(v7851)
  t120 = (v7852 << 0x1e)
  t121 = (v7757 | v7862)
  t122 = (v7876 >> 0x3b)
  t123 = (v7885 >> 0x3b)
  t124 = zext<?>(v7894)
  t125 = zext<?>(v7902)
  t126 = zext<?>(v7910)
  t127 = (v7918 >> 0x3c)
  t128 = (v7927 >> 0x3c)
  t129 = concat(extract<63:8>(v7790), (((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v7946)
  t131 = concat(extract<63:8>(v7947), ((v7960 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, ((((~(v7806) & ~(v7810)) == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)))
  t133 = concat(0x0, (((((~(v7806) & ~(v7810)) == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)) | (((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0)))
  t134 = concat(extract<63:8>(v7947), (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v7988)
  t136 = zext<?>(v7997)
  t137 = concat(extract<63:8>(v7998), ((v8011 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) & ((v8011 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, (((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) & ((v8011 == 1) ? 0x1 : 0x0)) | (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, ((((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) & ((v8011 == 1) ? 0x1 : 0x0)) | (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7894)))
  t141 = concat(extract<63:8>(v7929), (extract<7:0>(v7929) + extract<7:0>(v7920)))
  t142 = concat(extract<63:8>(v7929), ((extract<7:0>(v7929) + extract<7:0>(v7920)) + (((((~(v7806) & ~(v7810)) == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)) | (((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0))))
  t143 = concat(extract<63:8>(v7929), (((extract<7:0>(v7929) + extract<7:0>(v7920)) + (((((~(v7806) & ~(v7810)) == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)) | (((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0))) - ((((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) & ((v8011 == 1) ? 0x1 : 0x0)) | (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7894))))
  t144 = zext<?>(v8062)
  t145 = (v8063 << 0x3c)
  t146 = (v7869 & v8072)
  t147 = (v8074 | v8065)
  t148 = (v8090 * v8081)
  t149 = (v8104 * v8098)
  t150 = (v8106 + v8092)
  t151 = (v8098 * v8088)
  t152 = (v8102 * v8081)
  t153 = (v8118 + v8122)
  t154 = (v8134 + v8126)
  t155 = (v8168 + v8126)
  t156 = (v8126 + v3039)
  t157 = (v8187 - v8203)
  t158 = (v8195 - v8203)
  t159 = (v8203 + v8110)
  t160 = (v8207 + v8231)
  t161 = (v8478 + v8503)
  t162 = (v8478 + v3052)
  t163 = (v8505 - v8523)
  t164 = (v8513 - v8523)
  t165 = (v8543 - v8561)
  t166 = (v8551 - v8561)
  t167 = (v8573 + v8589)
  t168 = (v7676 - v8081)
  t169 = -(v8081)
  t170 = (v8081 + v8665)
  t171 = (v8671 - v8665)
  t172 = (v8633 - v8665)
  t173 = (v8776 - v8509)
  t174 = (v8778 - v8496)
  t175 = (v8794 + v8786)
  t176 = (v8828 + v8845)
  t177 = (v8957 ^ v8959)
  t178 = (v9130 | v5789)
  t179 = (v9132 | v5907)
  t180 = concat(extract<63:8>(v9223), ((v9156 == 0) ? 0x1 : 0x0))
  t181 = concat(0x0, (0x1 | ((v9156 == 0) ? 0x1 : 0x0)))
  t182 = zext<?>(v9272)
  t183 = (v9325 - v9323)
  t184 = (v9327 - v9316)
  t185 = (v9345 + v9343)
  t186 = (v9376 + v9362)
  t187 = (v9403 - v8961)
  t188 = (v9413 + v8961)
  t189 = (v9436 - v9323)
  t190 = (v9438 - v8148)
  t191 = (v9456 + v9454)
  t192 = (v9474 + v9466)
  t193 = (v9602 + v6151)
  t194 = (v9983 * v9981)
  t195 = (v9989 >> 0x20)
  t196 = (v9998 >> 0x3c)
  t197 = (v9991 >> (zext<64>(extract<7:0>(v10000)) & 0x3f))
  t198 = (v10007 ^ v9985)
  t199 = (v10014 * v9981)
  t200 = (v10021 ^ v9823)
  t201 = (v10049 * v10025)
  t202 = (v10055 ^ v9823)
  t203 = (v10057 ^ v10051)
  t204 = (v10071 * v10025)
  t205 = (v10077 ^ v10073)
  t206 = (v10025 * v9979)
  t207 = (v10116 - v10112)
  t208 = extract<63:56>(v2059)
  t209 = extract<55:48>(v2059)
  t210 = extract<47:40>(v2059)
  t211 = extract<39:32>(v2059)
  t212 = extract<31:24>(v2059)
  t213 = extract<23:16>(v2059)
  t214 = extract<15:8>(v2059)
  t215 = extract<63:56>(v2050)
  t216 = extract<55:48>(v2050)
  t217 = extract<47:40>(v2050)
  t218 = extract<39:32>(v2050)
  t219 = extract<31:24>(v2050)
  t220 = extract<23:16>(v2050)
  t221 = extract<15:8>(v2050)
  t222 = extract<63:56>(v2056)
  t223 = extract<55:48>(v2056)
  t224 = extract<47:40>(v2056)
  t225 = extract<39:32>(v2056)
  t226 = extract<31:24>(v2056)
  t227 = extract<23:16>(v2056)
  t228 = extract<15:8>(v2056)
  t229 = extract<63:56>(v2048)
  t230 = extract<55:48>(v2048)
  t231 = extract<47:40>(v2048)
  t232 = extract<39:32>(v2048)
  t233 = extract<31:24>(v2048)
  t234 = extract<23:16>(v2048)
  t235 = extract<15:8>(v2048)
  t236 = extract<63:56>(v2049)
  t237 = extract<55:48>(v2049)
  t238 = extract<47:40>(v2049)
  t239 = extract<39:32>(v2049)
  t240 = extract<31:24>(v2049)
  t241 = extract<23:16>(v2049)
  t242 = extract<15:8>(v2049)
  t243 = extract<63:56>(v2055)
  t244 = extract<55:48>(v2055)
  t245 = extract<47:40>(v2055)
  t246 = extract<39:32>(v2055)
  t247 = extract<31:24>(v2055)
  t248 = extract<23:16>(v2055)
  t249 = extract<15:8>(v2055)
  t250 = extract<63:56>(v2054)
  t251 = extract<55:48>(v2054)
  t252 = extract<47:40>(v2054)
  t253 = extract<39:32>(v2054)
  t254 = extract<31:24>(v2054)
  t255 = extract<23:16>(v2054)
  t256 = extract<15:8>(v2054)
  t257 = extract<63:56>(v2051)
  t258 = extract<55:48>(v2051)
  t259 = extract<47:40>(v2051)
  t260 = extract<39:32>(v2051)
  t261 = extract<31:24>(v2051)
  t262 = extract<23:16>(v2051)
  t263 = extract<15:8>(v2051)
  t264 = extract<63:56>(v2247)
  t265 = extract<55:48>(v2247)
  t266 = extract<47:40>(v2247)
  t267 = extract<39:32>(v2247)
  t268 = extract<31:24>(v2247)
  t269 = extract<23:16>(v2247)
  t270 = extract<15:8>(v2247)
  t271 = extract<63:56>(v2058)
  t272 = extract<55:48>(v2058)
  t273 = extract<47:40>(v2058)
  t274 = extract<39:32>(v2058)
  t275 = extract<31:24>(v2058)
  t276 = extract<23:16>(v2058)
  t277 = extract<15:8>(v2058)
  t278 = extract<63:56>(v2053)
  t279 = extract<55:48>(v2053)
  t280 = extract<47:40>(v2053)
  t281 = extract<39:32>(v2053)
  t282 = extract<31:24>(v2053)
  t283 = extract<23:16>(v2053)
  t284 = extract<15:8>(v2053)
  t285 = extract<63:56>(v2057)
  t286 = extract<55:48>(v2057)
  t287 = extract<47:40>(v2057)
  t288 = extract<39:32>(v2057)
  t289 = extract<31:24>(v2057)
  t290 = extract<23:16>(v2057)
  t291 = extract<15:8>(v2057)
  t292 = extract<63:56>(v2807)
  t293 = extract<55:48>(v2807)
  t294 = extract<47:40>(v2807)
  t295 = extract<39:32>(v2807)
  t296 = extract<31:24>(v2807)
  t297 = extract<23:16>(v2807)
  t298 = extract<15:8>(v2807)
  t299 = extract<31:0>((0x10 + v2805))
  t300 = (v2835 & 0x3fffffff)
  t301 = (v2840 - 0x10)
  t302 = (extract<31:0>(v2850) + extract<31:0>(v2872))
  t303 = (v2874 & 0x3fffffff)
  t304 = ((((v2866 == 1) ? 0x1 : 0x0) & ((v2913 == 1) ? 0x1 : 0x0)) + extract<7:0>(v2901))
  t305 = zext<?>(v2932)
  t306 = extract<63:56>(v3039)
  t307 = extract<55:48>(v3039)
  t308 = extract<47:40>(v3039)
  t309 = extract<39:32>(v3039)
  t310 = extract<31:24>(v3039)
  t311 = extract<23:16>(v3039)
  t312 = extract<15:8>(v3039)
  t313 = extract<63:56>(v3052)
  t314 = extract<55:48>(v3052)
  t315 = extract<47:40>(v3052)
  t316 = extract<39:32>(v3052)
  t317 = extract<31:24>(v3052)
  t318 = extract<23:16>(v3052)
  t319 = extract<15:8>(v3052)
  t320 = extract<63:56>(v3065)
  t321 = extract<55:48>(v3065)
  t322 = extract<47:40>(v3065)
  t323 = extract<39:32>(v3065)
  t324 = extract<31:24>(v3065)
  t325 = extract<23:16>(v3065)
  t326 = extract<15:8>(v3065)
  t327 = extract<63:56>(v3078)
  t328 = extract<55:48>(v3078)
  t329 = extract<47:40>(v3078)
  t330 = extract<39:32>(v3078)
  t331 = extract<31:24>(v3078)
  t332 = extract<23:16>(v3078)
  t333 = extract<15:8>(v3078)
  t334 = extract<63:56>(v3093)
  t335 = extract<55:48>(v3093)
  t336 = extract<47:40>(v3093)
  t337 = extract<39:32>(v3093)
  t338 = extract<31:24>(v3093)
  t339 = extract<23:16>(v3093)
  t340 = extract<15:8>(v3093)
  t341 = extract<63:56>(v3106)
  t342 = extract<55:48>(v3106)
  t343 = extract<47:40>(v3106)
  t344 = extract<39:32>(v3106)
  t345 = extract<31:24>(v3106)
  t346 = extract<23:16>(v3106)
  t347 = extract<15:8>(v3106)
  t348 = extract<63:56>(v3132)
  t349 = extract<55:48>(v3132)
  t350 = extract<47:40>(v3132)
  t351 = extract<39:32>(v3132)
  t352 = extract<31:24>(v3132)
  t353 = extract<23:16>(v3132)
  t354 = extract<15:8>(v3132)
  t355 = extract<63:56>(v3145)
  t356 = extract<55:48>(v3145)
  t357 = extract<47:40>(v3145)
  t358 = extract<39:32>(v3145)
  t359 = extract<31:24>(v3145)
  t360 = extract<23:16>(v3145)
  t361 = extract<15:8>(v3145)
  t362 = extract<63:56>(v3171)
  t363 = extract<55:48>(v3171)
  t364 = extract<47:40>(v3171)
  t365 = extract<39:32>(v3171)
  t366 = extract<31:24>(v3171)
  t367 = extract<23:16>(v3171)
  t368 = extract<15:8>(v3171)
  t369 = extract<31:0>(v3553)
  t370 = (v3555 & 0x7fffff)
  t371 = extract<31:24>(v3558)
  t372 = extract<23:16>(v3558)
  t373 = extract<15:8>(v3558)
  t374 = extract<31:0>((0x68 + v2805))
  t375 = (v3575 & 0x7fffff)
  t376 = extract<63:56>(v2805)
  t377 = extract<55:48>(v2805)
  t378 = extract<47:40>(v2805)
  t379 = extract<39:32>(v2805)
  t380 = extract<31:24>(v2805)
  t381 = extract<23:16>(v2805)
  t382 = extract<15:8>(v2805)
  t383 = extract<63:56>(v3597)
  t384 = extract<55:48>(v3597)
  t385 = extract<47:40>(v3597)
  t386 = extract<39:32>(v3597)
  t387 = extract<31:24>(v3597)
  t388 = extract<23:16>(v3597)
  t389 = extract<15:8>(v3597)
  t390 = extract<31:0>(v3597)
  t391 = (v3615 & 0x7fffff)
  t392 = extract<31:24>(v3618)
  t393 = extract<23:16>(v3618)
  t394 = extract<15:8>(v3618)
  t395 = (v3578 - v3558)
  t396 = (v3645 + zext<?>(v3639))
  t397 = (v3648 & 0x7fffff)
  t398 = extract<63:56>(v3681)
  t399 = extract<55:48>(v3681)
  t400 = extract<47:40>(v3681)
  t401 = extract<39:32>(v3681)
  t402 = extract<31:24>(v3681)
  t403 = extract<23:16>(v3681)
  t404 = extract<15:8>(v3681)
  t405 = (v3673 - v3618)
  t406 = extract<31:0>(v3681)
  t407 = (v3707 + zext<?>(v3701))
  t408 = extract<31:0>((0x70 + v4980))
  t409 = (v4982 & 0x7fffff)
  t410 = (v4987 - v3558)
  t411 = (extract<31:0>(v5003) + zext<?>(v4997))
  t412 = (v5005 & 0x7fffff)
  t413 = (v5030 - v3618)
  t414 = (extract<31:0>(v5046) + zext<?>(v5040))
  t415 = extract<63:56>(v5789)
  t416 = extract<55:48>(v5789)
  t417 = extract<47:40>(v5789)
  t418 = extract<39:32>(v5789)
  t419 = extract<31:24>(v5789)
  t420 = extract<23:16>(v5789)
  t421 = extract<15:8>(v5789)
  t422 = extract<63:56>(v5907)
  t423 = extract<55:48>(v5907)
  t424 = extract<47:40>(v5907)
  t425 = extract<39:32>(v5907)
  t426 = extract<31:24>(v5907)
  t427 = extract<23:16>(v5907)
  t428 = extract<15:8>(v5907)
  t429 = extract<63:56>(v5945)
  t430 = extract<55:48>(v5945)
  t431 = extract<47:40>(v5945)
  t432 = extract<39:32>(v5945)
  t433 = extract<31:24>(v5945)
  t434 = extract<23:16>(v5945)
  t435 = extract<15:8>(v5945)
  t436 = extract<63:56>(v6151)
  t437 = extract<55:48>(v6151)
  t438 = extract<47:40>(v6151)
  t439 = extract<39:32>(v6151)
  t440 = extract<31:24>(v6151)
  t441 = extract<23:16>(v6151)
  t442 = extract<15:8>(v6151)
  t443 = extract<63:56>(v7652)
  t444 = extract<55:48>(v7652)
  t445 = extract<47:40>(v7652)
  t446 = extract<39:32>(v7652)
  t447 = extract<31:24>(v7652)
  t448 = extract<23:16>(v7652)
  t449 = extract<15:8>(v7652)
  t450 = extract<31:0>(v7671)
  t451 = (v7673 & extract<31:0>(v7676))
  t452 = (v7678 + v7678)
  t453 = extract<31:0>((v7671 + v7676))
  t454 = (v7695 - v7686)
  t455 = (extract<31:0>(v7711) & extract<31:0>(v7720))
  t456 = extract<31:0>(v7676)
  t457 = (v7735 & 0x3fffffff)
  t458 = (v7695 & 0x3fffffff)
  t459 = (v7702 & 0x3fffffff)
  t460 = extract<31:0>((v7770 + v7779))
  t461 = (extract<31:0>(v7779) & 0x3fffffff)
  t462 = (v7740 - v7748)
  t463 = (v7756 - v7748)
  t464 = (v7786 + extract<31:0>(v7812))
  t465 = (v7831 - v7727)
  t466 = (v7842 - extract<31:0>(v7829))
  t467 = (extract<31:0>(v7887) & extract<31:0>(v7878))
  t468 = (v7831 & 0x3fffffff)
  t469 = (v7851 & 0x3fffffff)
  t470 = (v7789 - v7902)
  t471 = (extract<31:0>(v7770) + extract<31:0>(v7812))
  t472 = (v7946 & 0x3fffffff)
  t473 = (v7910 - v7902)
  t474 = (v7727 + extract<31:0>(v7829))
  t475 = -(v7988)
  t476 = (v7997 & 0x3fffffff)
  t477 = (((extract<7:0>(v7929) + extract<7:0>(v7920)) + (((((~(v7806) & ~(v7810)) == 1) ? 0x1 : 0x0) & ((v7960 == 1) ? 0x1 : 0x0)) | (((~(v7938) & ~(v7942)) == 1) ? 0x1 : 0x0))) - ((((((~(v7823) & ~(v7827)) == 1) ? 0x1 : 0x0) & ((v8011 == 1) ? 0x1 : 0x0)) | (((~(v7980) & ~(v7984)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v7894)))
  t478 = zext<?>(v8061)
  t479 = extract<63:56>(v8267)
  t480 = extract<55:48>(v8267)
  t481 = extract<47:40>(v8267)
  t482 = extract<39:32>(v8267)
  t483 = extract<31:24>(v8267)
  t484 = extract<23:16>(v8267)
  t485 = extract<15:8>(v8267)
  t486 = extract<63:56>(v8325)
  t487 = extract<55:48>(v8325)
  t488 = extract<47:40>(v8325)
  t489 = extract<39:32>(v8325)
  t490 = extract<31:24>(v8325)
  t491 = extract<23:16>(v8325)
  t492 = extract<15:8>(v8325)
  t493 = extract<63:56>(v8757)
  t494 = extract<55:48>(v8757)
  t495 = extract<47:40>(v8757)
  t496 = extract<39:32>(v8757)
  t497 = extract<31:24>(v8757)
  t498 = extract<23:16>(v8757)
  t499 = extract<15:8>(v8757)
  t500 = extract<63:56>(v8877)
  t501 = extract<55:48>(v8877)
  t502 = extract<47:40>(v8877)
  t503 = extract<39:32>(v8877)
  t504 = extract<31:24>(v8877)
  t505 = extract<23:16>(v8877)
  t506 = extract<15:8>(v8877)
  t507 = extract<63:56>(v9173)
  t508 = extract<55:48>(v9173)
  t509 = extract<47:40>(v9173)
  t510 = extract<39:32>(v9173)
  t511 = extract<31:24>(v9173)
  t512 = extract<23:16>(v9173)
  t513 = extract<15:8>(v9173)
  t514 = extract<63:56>(v9186)
  t515 = extract<55:48>(v9186)
  t516 = extract<47:40>(v9186)
  t517 = extract<39:32>(v9186)
  t518 = extract<31:24>(v9186)
  t519 = extract<23:16>(v9186)
  t520 = extract<15:8>(v9186)
  t521 = extract<63:56>(v8625)
  t522 = extract<55:48>(v8625)
  t523 = extract<47:40>(v8625)
  t524 = extract<39:32>(v8625)
  t525 = extract<31:24>(v8625)
  t526 = extract<23:16>(v8625)
  t527 = extract<15:8>(v8625)
  t528 = extract<63:56>(v9210)
  t529 = extract<55:48>(v9210)
  t530 = extract<47:40>(v9210)
  t531 = extract<39:32>(v9210)
  t532 = extract<31:24>(v9210)
  t533 = extract<23:16>(v9210)
  t534 = extract<15:8>(v9210)
  t535 = extract<63:56>(v9223)
  t536 = extract<55:48>(v9223)
  t537 = extract<47:40>(v9223)
  t538 = extract<39:32>(v9223)
  t539 = extract<31:24>(v9223)
  t540 = extract<23:16>(v9223)
  t541 = extract<15:8>(v9223)
  t542 = extract<63:56>(v9126)
  t543 = extract<55:48>(v9126)
  t544 = extract<47:40>(v9126)
  t545 = extract<39:32>(v9126)
  t546 = extract<31:24>(v9126)
  t547 = extract<23:16>(v9126)
  t548 = extract<15:8>(v9126)
  t549 = (0x1 | ((v9156 == 0) ? 0x1 : 0x0))
  t550 = zext<?>(v9271)
  t551 = extract<63:56>(v9384)
  t552 = extract<55:48>(v9384)
  t553 = extract<47:40>(v9384)
  t554 = extract<39:32>(v9384)
  t555 = extract<31:24>(v9384)
  t556 = extract<23:16>(v9384)
  t557 = extract<15:8>(v9384)
  t558 = extract<63:56>(v9417)
  t559 = extract<55:48>(v9417)
  t560 = extract<47:40>(v9417)
  t561 = extract<39:32>(v9417)
  t562 = extract<31:24>(v9417)
  t563 = extract<23:16>(v9417)
  t564 = extract<15:8>(v9417)
  t565 = extract<63:56>(v9482)
  t566 = extract<55:48>(v9482)
  t567 = extract<47:40>(v9482)
  t568 = extract<39:32>(v9482)
  t569 = extract<31:24>(v9482)
  t570 = extract<23:16>(v9482)
  t571 = extract<15:8>(v9482)
  t572 = extract<63:56>(v9610)
  t573 = extract<55:48>(v9610)
  t574 = extract<47:40>(v9610)
  t575 = extract<39:32>(v9610)
  t576 = extract<31:24>(v9610)
  t577 = extract<23:16>(v9610)
  t578 = extract<15:8>(v9610)
  t579 = extract<63:56>(v9829)
  t580 = extract<55:48>(v9829)
  t581 = extract<47:40>(v9829)
  t582 = extract<39:32>(v9829)
  t583 = extract<31:24>(v9829)
  t584 = extract<23:16>(v9829)
  t585 = extract<15:8>(v9829)
  t586 = extract<63:56>(v9833)
  t587 = extract<55:48>(v9833)
  t588 = extract<47:40>(v9833)
  t589 = extract<39:32>(v9833)
  t590 = extract<31:24>(v9833)
  t591 = extract<23:16>(v9833)
  t592 = extract<15:8>(v9833)
  t593 = extract<63:56>(v9853)
  t594 = extract<55:48>(v9853)
  t595 = extract<47:40>(v9853)
  t596 = extract<39:32>(v9853)
  t597 = extract<31:24>(v9853)
  t598 = extract<23:16>(v9853)
  t599 = extract<15:8>(v9853)
  t600 = extract<63:56>(v9849)
  t601 = extract<55:48>(v9849)
  t602 = extract<47:40>(v9849)
  t603 = extract<39:32>(v9849)
  t604 = extract<31:24>(v9849)
  t605 = extract<23:16>(v9849)
  t606 = extract<15:8>(v9849)
  t607 = extract<63:56>(v9807)
  t608 = extract<55:48>(v9807)
  t609 = extract<47:40>(v9807)
  t610 = extract<39:32>(v9807)
  t611 = extract<31:24>(v9807)
  t612 = extract<23:16>(v9807)
  t613 = extract<15:8>(v9807)
  t614 = extract<63:56>(v9841)
  t615 = extract<55:48>(v9841)
  t616 = extract<47:40>(v9841)
  t617 = extract<39:32>(v9841)
  t618 = extract<31:24>(v9841)
  t619 = extract<23:16>(v9841)
  t620 = extract<15:8>(v9841)
  t621 = extract<7:0>(v10118)
  t622 = (0x2 * extract<7:0>(v10118))
  t623 = (0x3 * extract<7:0>(v10118))
  t624 = (0x4 * extract<7:0>(v10118))
  t625 = (0x5 * extract<7:0>(v10118))
  t626 = (0x6 * extract<7:0>(v10118))
  t627 = (0x7 * extract<7:0>(v10118))
  t628 = (0x8 * extract<7:0>(v10118))
  t629 = (0x9 * extract<7:0>(v10118))
  t630 = (0xa * extract<7:0>(v10118))
  t631 = (0xb * extract<7:0>(v10118))
  t632 = (0xc * extract<7:0>(v10118))
  t633 = (0xd * extract<7:0>(v10118))
  t634 = (0xe * extract<7:0>(v10118))
  t635 = (0xf * extract<7:0>(v10118))
  t636 = (0x10 * extract<7:0>(v10118))
  t637 = (0x11 * extract<7:0>(v10118))
  t638 = (0x12 * extract<7:0>(v10118))
  t639 = (0x13 * extract<7:0>(v10118))
  t640 = (0x14 * extract<7:0>(v10118))
  t641 = (0x15 * extract<7:0>(v10118))
  t642 = (0x16 * extract<7:0>(v10118))
  t643 = (0x17 * extract<7:0>(v10118))
  t644 = (0x18 * extract<7:0>(v10118))
  t645 = (0x19 * extract<7:0>(v10118))
  t646 = (0x1a * extract<7:0>(v10118))
  t647 = (0x1b * extract<7:0>(v10118))
  t648 = (0x1c * extract<7:0>(v10118))
  t649 = (0x1d * extract<7:0>(v10118))
  t650 = (0x1e * extract<7:0>(v10118))
  t651 = (0x1f * extract<7:0>(v10118))
  t652 = (0x20 * extract<7:0>(v10118))
  t653 = (0x21 * extract<7:0>(v10118))
  t654 = (0x22 * extract<7:0>(v10118))
  t655 = (0x23 * extract<7:0>(v10118))
  t656 = (0x24 * extract<7:0>(v10118))
  t657 = (0x25 * extract<7:0>(v10118))
  t658 = (0x26 * extract<7:0>(v10118))
  t659 = (0x27 * extract<7:0>(v10118))
  t660 = (0x28 * extract<7:0>(v10118))
  t661 = (0x29 * extract<7:0>(v10118))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18170d08a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181106c4c: mov rbp, rsp
    rbp = v2770;

    // 0x181106c56: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x181106c61: mov r11, qword ptr [r12 + 8]
    r11 = v2059;

    // 0x181106c66: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x181106c72: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x181106c7e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x181106c86: lea eax, [r11 + 0x10]
    rax = t1;

    // 0x181106c8f: and eax, ecx
    rax = t2;

    // 0x181106c91: mov rcx, r11
    rcx = v2805;

    // 0x181106c94: shr rcx, 0x1e
    rcx = t3;

    // 0x181106c9d: setb dl
    rdx = t4;

    // 0x181106ca0: add ecx, edx
    rcx = t5;

    // 0x181106ca2: mov rsi, rcx
    rsi = v2875;

    // 0x181106ca5: shl rsi, 0x1e
    rsi = t6;

    // 0x181106ca9: or rax, rsi
    rax = t7;

    // 0x181106cac: mov rsi, r11
    rsi = v2805;

    // 0x181106caf: shr rsi, 0x3c
    rsi = t8;

    // 0x181106cb9: sete cl
    rcx = t9;

    // 0x181106cbc: and dl, cl
    rdx = t10;

    // 0x181106cbe: add dl, sil
    rdx = t11;

    // 0x181106cc1: movzx ecx, dl
    rcx = t12;

    // 0x181106cc4: shl rcx, 0x3c
    rcx = t13;

    // 0x181106cd2: and rax, rdx
    rax = t14;

    // 0x181106cd5: or rax, rcx
    rax = t15;

    // 0x181106d15: sub rcx, rax
    rcx = t16;

    // 0x181106d1c: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x181106d28: mov rdx, qword ptr [r12 + 0x80]
    rdx = v2049;

    // 0x181106d37: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x181106d46: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v2054;

    // 0x181106d52: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x181106d5a: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x181106d69: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x181106d87: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2058;

    // 0x181106d96: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x181106da5: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2411;

    // 0x181106db1: mov rdx, qword ptr [r12 + 0x178]
    rdx = v2057;

    // 0x181106dce: mov rdx, r15
    rdx = v3184;

    // 0x181106dd1: xor rdx, rax
    rdx = v3186;

    // 0x181106dd8: mov rcx, rdx
    rcx = v3197;

    // 0x181106ddf: mov rsi, rdx
    rsi = v3197;

    // 0x181106df0: mov rdi, rsi
    rdi = v3233;

    // 0x181106dfd: mov rsi, r15
    rsi = v3184;

    // 0x181106e00: xor rsi, rdx
    rsi = v3239;

    // 0x181106e07: mov rcx, rsi
    rcx = v3250;

    // 0x181106e0e: mov rax, rsi
    rax = v3250;

    // 0x181106e22: mov r8, rdi
    r8 = v3237;

    // 0x181106e2f: mov rsi, r15
    rsi = v3184;

    // 0x181106e32: xor rsi, rdx
    rsi = v3299;

    // 0x181106e39: mov rcx, rsi
    rcx = v3310;

    // 0x181106e40: mov rdi, rsi
    rdi = v3310;

    // 0x181106e61: mov rbx, r8
    rbx = v3297;

    // 0x181106eaa: or r8, rcx
    r8 = v3341;

    // 0x181106ebb: mov r9, r15
    r9 = v3184;

    // 0x181106ebe: xor r9, r8
    r9 = v3457;

    // 0x181106ec5: mov rcx, r9
    rcx = v3468;

    // 0x181106ecc: mov r10, r9
    r10 = v3468;

    // 0x181106efb: imul rsi, rcx
    rsi = v3433;

    // 0x181106f04: mov rdx, r11
    rdx = v2805;

    // 0x181106f07: mov ecx, edx
    rcx = t17;

    // 0x181106f09: and ecx, edi
    rcx = t18;

    // 0x181106f0b: mov r10d, ecx
    r10 = t18;

    // 0x181106f11: lea ecx, [r11 + 0x68]
    rcx = t19;

    // 0x181106f15: and ecx, edi
    rcx = t20;

    // 0x181106f1b: shr r11, 0x17
    r11 = t21;

    // 0x181106f23: mov ebx, r11d
    rbx = t22;

    // 0x181106f26: and ebx, edi
    rbx = t23;

    // 0x181106f28: mov r8d, ebx
    r8 = t23;

    // 0x181106f3a: mov edi, r11d
    rdi = t24;

    // 0x181106f3d: adc edi, 0
    rdi = t25;

    // 0x181106f40: mov ebx, edi
    rbx = t25;

    // 0x181106f42: shl rdi, 0x17
    rdi = t26;

    // 0x181106f46: or rcx, rdi
    rcx = t27;

    // 0x181106f49: and ebx, r9d
    rbx = t28;

    // 0x181106f4c: shr rdx, 0x2e
    rdx = t29;

    // 0x181106f5a: mov edi, edx
    rdi = t30;

    // 0x181106f5c: adc edi, 0
    rdi = t31;

    // 0x181106f69: and rcx, r8
    rcx = t32;

    // 0x181106f6c: add rcx, r14
    rcx = t33;

    // 0x181106f6f: shl rdi, 0x2e
    rdi = t34;

    // 0x181106f73: add rcx, rdi
    rcx = t35;

    // 0x181106f76: sub rcx, rax
    rcx = t36;

    // 0x181106f79: sub rcx, rsi
    rcx = t37;

    // 0x181106f87: add rax, rcx
    rax = v3775;

    // 0x181106fae: mov rax, r15
    rax = v3184;

    // 0x181106fb1: mov r10, r15
    r10 = v3184;

    // 0x181106fba: mov r15, rax
    r15 = v3825;

    // 0x181106feb: mov r9, r10
    r9 = v3823;

    // 0x181106ff2: mov r13, r10
    r13 = v3823;

    // 0x181107028: mov r14, rsi
    r14 = v3797;

    // 0x181107035: mov r11, rsi
    r11 = v3797;

    // 0x1811070dc: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3823;

    // 0x1811070eb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3797;

    // 0x181107164: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4149;

    // 0x18110716c: or r9, rsi
    r9 = v4562;

    // 0x181107187: or r9, rsi
    r9 = v4586;

    // 0x18110719a: mov rdi, r9
    rdi = v4602;

    // 0x18110719d: xor rdi, rsi
    rdi = v4623;

    // 0x1811071a4: mov rcx, rdi
    rcx = v4634;

    // 0x1811071ab: mov rdx, rdi
    rdx = v4634;

    // 0x1811071cc: mov rdi, r9
    rdi = v4602;

    // 0x1811071cf: xor rdi, rsi
    rdi = v4686;

    // 0x1811071d6: mov rcx, rdi
    rcx = v4697;

    // 0x1811071dd: mov r8, rdi
    r8 = v4697;

    // 0x181107208: mov r8, r9
    r8 = v4602;

    // 0x18110720b: xor r8, rdi
    r8 = v4753;

    // 0x181107212: mov rcx, r8
    rcx = v4764;

    // 0x181107219: mov r10, r8
    r10 = v4764;

    // 0x181107220: shr r10, cl
    r10 = v4779;

    // 0x181107244: xor r9, rdi
    r9 = v4820;

    // 0x18110724b: mov rcx, r9
    rcx = v4829;

    // 0x181107252: mov r10, r9
    r10 = v4829;

    // 0x181107299: or rax, qword ptr [rbp - 0x18]
    rax = v4956;

    // 0x1811072a2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2805;

    // 0x1811072a6: lea edi, [rcx + 0x70]
    rdi = t38;

    // 0x1811072ae: and edi, esi
    rdi = t39;

    // 0x1811072b3: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3597;

    // 0x1811072b7: adc edx, 0
    rdx = t40;

    // 0x1811072ba: mov ecx, edx
    rcx = t40;

    // 0x1811072bc: shl rdx, 0x17
    rdx = t41;

    // 0x1811072c0: or rdi, rdx
    rdi = t42;

    // 0x1811072c3: and ecx, esi
    rcx = t43;

    // 0x1811072cb: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3681;

    // 0x1811072d2: adc ecx, 0
    rcx = t44;

    // 0x1811072d5: shl rcx, 0x2e
    rcx = t45;

    // 0x1811072d9: mov rdx, rcx
    rdx = v5057;

    // 0x1811072e6: and rdi, rcx
    rdi = t46;

    // 0x1811072e9: or rdi, rdx
    rdi = t47;

    // 0x1811072fa: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3091;

    // 0x18110731b: mov rbx, rcx
    rbx = v5113;

    // 0x181107328: mov r13, qword ptr [rbp - 0x38]
    r13 = v3158;

    // 0x18110732c: mov r8, r13
    r8 = v5125;

    // 0x18110732f: xor r8, rdx
    r8 = v5123;

    // 0x181107336: mov rcx, r8
    rcx = v5136;

    // 0x18110733d: mov r11, r8
    r11 = v5136;

    // 0x181107351: mov r10, r13
    r10 = v5125;

    // 0x181107354: xor r10, r9
    r10 = v5165;

    // 0x18110735b: mov rcx, r10
    rcx = v5176;

    // 0x181107362: mov rsi, r10
    rsi = v5176;

    // 0x181107384: mov r8, r13
    r8 = v5125;

    // 0x181107387: xor r8, rdx
    r8 = v5227;

    // 0x18110738e: mov rcx, r8
    rcx = v5238;

    // 0x181107395: mov r9, r8
    r9 = v5238;

    // 0x1811073a6: mov r14, qword ptr [rbp - 0x68]
    r14 = v3991;

    // 0x1811073aa: sub rdi, r14
    rdi = t48;

    // 0x1811073ad: sub rdi, rax
    rdi = t49;

    // 0x1811073b0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3012;

    // 0x1811073ca: mov rcx, r11
    rcx = v5317;

    // 0x181107409: mov r10, r13
    r10 = v5125;

    // 0x18110740c: xor r10, r9
    r10 = v5402;

    // 0x181107413: mov rcx, r10
    rcx = v5413;

    // 0x18110741a: mov r11, r10
    r11 = v5413;

    // 0x181107453: mov rdx, r13
    rdx = v5125;

    // 0x181107456: xor rdx, r9
    rdx = v5489;

    // 0x18110745d: mov rcx, rdx
    rcx = v5500;

    // 0x181107464: mov r11, rdx
    r11 = v5500;

    // 0x18110746e: or r10, r8
    r10 = v5487;

    // 0x1811074b3: mov r8, qword ptr [rbp - 0x80]
    r8 = v3823;

    // 0x1811074b7: xor r8, rsi
    r8 = v5608;

    // 0x1811074be: mov rcx, r8
    rcx = v5619;

    // 0x1811074c5: mov rax, r8
    rax = v5619;

    // 0x1811074e4: mov r8, qword ptr [rbp - 0x48]
    r8 = v2805;

    // 0x1811074e8: mov r11, r8
    r11 = v5668;

    // 0x1811074eb: xor r11, r10
    r11 = t50;

    // 0x1811074ee: imul r11, r10
    r11 = t51;

    // 0x1811074f2: mov rcx, r11
    rcx = v5679;

    // 0x1811074f5: shr rcx, 0x3c
    rcx = t52;

    // 0x1811074f9: mov rsi, r11
    rsi = v5679;

    // 0x1811074fc: shr rsi, 0x20
    rsi = t53;

    // 0x181107500: shr rsi, cl
    rsi = t54;

    // 0x181107510: xor rsi, r11
    rsi = t55;

    // 0x181107513: imul rsi, r10
    rsi = t56;

    // 0x181107521: mov r11, r8
    r11 = v5668;

    // 0x181107524: xor r11, rax
    r11 = t57;

    // 0x181107527: imul r11, rax
    r11 = t58;

    // 0x18110752b: mov rcx, r11
    rcx = v5740;

    // 0x18110752e: shr rcx, 0x3c
    rcx = t59;

    // 0x181107532: mov r10, r11
    r10 = v5740;

    // 0x181107535: shr r10, 0x20
    r10 = t60;

    // 0x181107539: shr r10, cl
    r10 = t61;

    // 0x18110753c: xor r10, r11
    r10 = t62;

    // 0x18110753f: imul r10, rax
    r10 = t63;

    // 0x181107543: xor rsi, r10
    rsi = t64;

    // 0x181107550: xor r14, rsi
    r14 = t65;

    // 0x181107564: mov r11, r8
    r11 = v5668;

    // 0x181107567: xor r11, rsi
    r11 = t66;

    // 0x18110756a: imul r11, rsi
    r11 = t67;

    // 0x18110756e: mov rcx, r11
    rcx = v5818;

    // 0x181107571: shr rcx, 0x3c
    rcx = t68;

    // 0x181107575: mov rax, r11
    rax = v5818;

    // 0x181107578: shr rax, 0x20
    rax = t69;

    // 0x18110757c: shr rax, cl
    rax = t70;

    // 0x18110757f: xor rax, r11
    rax = t71;

    // 0x181107582: imul rax, rsi
    rax = t72;

    // 0x181107586: xor rax, r10
    rax = t73;

    // 0x181107593: mov r11, r8
    r11 = v5668;

    // 0x181107596: xor r11, rsi
    r11 = t74;

    // 0x181107599: imul r11, rsi
    r11 = t75;

    // 0x18110759d: mov rcx, r11
    rcx = v5876;

    // 0x1811075a0: shr rcx, 0x3c
    rcx = t76;

    // 0x1811075a4: mov rbx, r11
    rbx = v5876;

    // 0x1811075a7: shr rbx, 0x20
    rbx = t77;

    // 0x1811075ab: shr rbx, cl
    rbx = t78;

    // 0x1811075b8: xor rdx, rax
    rdx = t79;

    // 0x1811075c2: xor rbx, r11
    rbx = t80;

    // 0x1811075c5: imul rbx, rsi
    rbx = t81;

    // 0x1811075c9: xor rbx, r10
    rbx = t82;

    // 0x1811075d6: xor rax, rbx
    rax = t83;

    // 0x1811075d9: mov r11, rax
    r11 = v5945;

    // 0x1811075e3: or r15, qword ptr [rbp - 0x28]
    r15 = v5590;

    // 0x1811075eb: imul r12, r15
    r12 = v5358;

    // 0x1811075f6: mov rax, qword ptr [rbp - 0x60]
    rax = v5337;

    // 0x181107600: imul r9, qword ptr [rbp - 0x18]
    r9 = v6008;

    // 0x18110760c: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2833;

    // 0x181107610: mov r15, qword ptr [rbp - 0x10]
    r15 = v3012;

    // 0x18110762f: or rdx, r14
    rdx = t84;

    // 0x181107635: or rdx, r11
    rdx = t85;

    // 0x181107638: sete r14b
    r14 = t86;

    // 0x181107646: mov rbx, r8
    rbx = v5668;

    // 0x181107649: xor rbx, r11
    rbx = t87;

    // 0x18110764c: imul rbx, r11
    rbx = t88;

    // 0x181107650: mov rcx, rbx
    rcx = v6109;

    // 0x181107653: shr rcx, 0x3c
    rcx = t89;

    // 0x181107657: mov r9, rbx
    r9 = v6109;

    // 0x18110765a: shr r9, 0x20
    r9 = t90;

    // 0x18110765e: shr r9, cl
    r9 = t91;

    // 0x181107665: xor r9, rbx
    r9 = t92;

    // 0x181107668: imul r9, r11
    r9 = t93;

    // 0x18110766c: xor r9, r10
    r9 = t94;

    // 0x181107676: lea rcx, [rax + r9]
    rcx = t95;

    // 0x18110767a: sub rcx, rsi
    rcx = v6169;

    // 0x181107687: add rdi, rcx
    rdi = t96;

    // 0x1811076a3: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3797;

    // 0x1811076b0: mov rbx, rcx
    rbx = v6230;

    // 0x1811076b3: mov r14, rcx
    r14 = v6230;

    // 0x1811076ba: mov r10, r8
    r10 = v6138;

    // 0x1811076e6: or r9, r11
    r9 = v6330;

    // 0x1811076f5: mov r11, r14
    r11 = v6251;

    // 0x1811076fc: mov r14, r8
    r14 = v6138;

    // 0x18110774f: or r9, r12
    r9 = v6511;

    // 0x18110775c: mov rbx, r9
    rbx = v6518;

    // 0x18110775f: xor rbx, r11
    rbx = v6525;

    // 0x181107766: mov rcx, rbx
    rcx = v6536;

    // 0x18110776d: mov r10, rbx
    r10 = v6536;

    // 0x181107788: mov r14, r9
    r14 = v6518;

    // 0x18110778b: xor r14, r11
    r14 = v6576;

    // 0x181107792: mov rcx, r14
    rcx = v6587;

    // 0x181107799: mov rbx, r14
    rbx = v6587;

    // 0x1811077c4: mov r14, r9
    r14 = v6518;

    // 0x1811077c7: xor r14, r10
    r14 = v6643;

    // 0x1811077ce: mov rcx, r14
    rcx = v6654;

    // 0x1811077d5: mov r15, r14
    r15 = v6654;

    // 0x1811077f6: or rcx, r11
    rcx = v6636;

    // 0x181107807: mov r14, r9
    r14 = v6518;

    // 0x18110780a: xor r14, r11
    r14 = v6719;

    // 0x181107811: mov rcx, r14
    rcx = v6730;

    // 0x181107818: mov r12, r14
    r12 = v6730;

    // 0x181107829: mov r11, qword ptr [rbp - 0x10]
    r11 = v3012;

    // 0x181107858: xor r9, r10
    r9 = v6809;

    // 0x18110785f: mov rcx, r9
    rcx = v6818;

    // 0x181107866: mov r11, r9
    r11 = v6818;

    // 0x181107884: sub rax, rsi
    rax = v6876;

    // 0x181107887: sub rax, rdi
    rax = v6884;

    // 0x181107897: mov rax, qword ptr [rbp - 0xe8]
    rax = v2792;

    // 0x18110789e: mov r9, qword ptr [rbp - 0x70]
    r9 = v5317;

    // 0x1811078ac: mov r9, qword ptr [rbp - 0x90]
    r9 = v5983;

    // 0x1811078bd: add r9, rsi
    r9 = v6943;

    // 0x1811078c0: add r9, rdi
    r9 = v6951;

    // 0x1811078d4: mov r14, rdx
    r14 = v6802;

    // 0x1811078db: add rax, rcx
    rax = v6969;

    // 0x181107904: mov r9, r8
    r9 = v6138;

    // 0x181107929: mov r8, rdi
    r8 = v7117;

    // 0x181107930: or rax, r8
    rax = v7127;

    // 0x18110796f: or rax, rcx
    rax = v7213;

    // 0x181107974: mov rsi, qword ptr [rbp - 0x100]
    rsi = v5469;

    // 0x181107985: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5573;

    // 0x18110798f: mov rdi, rax
    rdi = v7229;

    // 0x1811079a4: add rcx, rax
    rcx = v7229;

    // 0x1811079a7: mov r8, qword ptr [rbp - 0x80]
    r8 = v3823;

    // 0x1811079da: mov r9, rdx
    r9 = v7387;

    // 0x1811079e1: or rsi, r9
    rsi = v7397;

    // 0x1811079e4: mov r11, qword ptr [rbp - 0x98]
    r11 = v3834;

    // 0x181107a19: add rsi, rdx
    rsi = v7490;

    // 0x181107a2a: sub rdx, rax
    rdx = v7514;

    // 0x181107a2d: add rsi, rdx
    rsi = v7518;

    // 0x181107a35: add rcx, rsi
    rcx = v7534;

    // 0x181107a38: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2807;

    // 0x181107a3f: add rdi, rdx
    rdi = v7546;

    // 0x181107a42: sub rdi, rsi
    rdi = v7548;

    // 0x181107a45: add rdx, qword ptr [rbp - 0x30]
    rdx = v3797;

    // 0x181107a49: sub rdx, rsi
    rdx = v7564;

    // 0x181107a4c: mov rax, rdi
    rax = v7556;

    // 0x181107a4f: imul rax, qword ptr [rbp - 0x18]
    rax = v7580;

    // 0x181107a54: add rcx, rax
    rcx = v7582;

    // 0x181107a57: sub rdx, rax
    rdx = t97;

    // 0x181107a5a: sub rdi, rax
    rdi = t98;

    // 0x181107a62: add rcx, rdx
    rcx = v7586;

    // 0x181107a65: sub rdi, rdx
    rdi = v7602;

    // 0x181107a68: or r14, qword ptr [rbp - 0x20]
    r14 = v6189;

    // 0x181107a74: add rdi, rcx
    rdi = v7614;

    // 0x181107a7e: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3078;

    // 0x181107a82: mov eax, ecx
    rax = t99;

    // 0x181107a84: mov r11, qword ptr [rbp - 0x150]
    r11 = v3065;

    // 0x181107a8b: and eax, r11d
    rax = t100;

    // 0x181107a8e: add eax, eax
    rax = t101;

    // 0x181107a90: lea r10d, [rcx + r11]
    r10 = t102;

    // 0x181107a94: mov rsi, rcx
    rsi = v7671;

    // 0x181107a97: mov r9d, r10d
    r9 = t102;

    // 0x181107a9a: sub r10d, eax
    r10 = t103;

    // 0x181107a9d: shr rcx, 0x1d
    rcx = t104;

    // 0x181107aa1: mov rax, r11
    rax = v7676;

    // 0x181107aa4: shr rax, 0x1d
    rax = t105;

    // 0x181107aa8: and ecx, eax
    rcx = t106;

    // 0x181107aaa: mov eax, r11d
    rax = t107;

    // 0x181107ab2: and eax, edx
    rax = t108;

    // 0x181107ab4: and r9d, edx
    r9 = t109;

    // 0x181107ab7: and r10d, edx
    r10 = t110;

    // 0x181107ac0: mov rdi, rsi
    rdi = v7698;

    // 0x181107ac3: mov rbx, rsi
    rbx = v7698;

    // 0x181107ac6: shr rdi, 0x1e
    rdi = t111;

    // 0x181107aca: mov r8, r11
    r8 = v7676;

    // 0x181107acd: shr r8, 0x1e
    r8 = t112;

    // 0x181107ad1: lea r14d, [rdi + r8]
    r14 = t113;

    // 0x181107ad5: and r8d, r15d
    r8 = t114;

    // 0x181107add: seta dl
    rdx = t115;

    // 0x181107ae5: seta sil
    rsi = t116;

    // 0x181107ae9: add r14d, edx
    r14 = t117;

    // 0x181107aec: mov r9d, r14d
    r9 = t117;

    // 0x181107aef: sub r14d, ecx
    r14 = t118;

    // 0x181107af2: sub r14d, esi
    r14 = t119;

    // 0x181107af5: mov r12d, r14d
    r12 = t119;

    // 0x181107af8: shl r14, 0x1e
    r14 = t120;

    // 0x181107afc: or r10, r14
    r10 = t121;

    // 0x181107aff: mov rax, r11
    rax = v7676;

    // 0x181107b02: shr rax, 0x3b
    rax = t122;

    // 0x181107b06: mov r13, rbx
    r13 = v7768;

    // 0x181107b09: shr r13, 0x3b
    r13 = t123;

    // 0x181107b0d: and r13d, eax
    r13 = t124;

    // 0x181107b10: and r9d, r15d
    r9 = t125;

    // 0x181107b13: and r12d, r15d
    r12 = t126;

    // 0x181107b16: mov r14, r11
    r14 = v7676;

    // 0x181107b19: shr r14, 0x3c
    r14 = t127;

    // 0x181107b1d: mov rax, rbx
    rax = v7768;

    // 0x181107b20: shr rax, 0x3c
    rax = t128;

    // 0x181107b27: seta r8b
    r8 = t129;

    // 0x181107b2b: add edi, edx
    rdi = t130;

    // 0x181107b33: sete dil
    rdi = t131;

    // 0x181107b37: and dl, dil
    rdx = t132;

    // 0x181107b3a: or dl, r8b
    rdx = t133;

    // 0x181107b40: seta dil
    rdi = t134;

    // 0x181107b44: add ecx, esi
    rcx = t135;

    // 0x181107b46: neg ecx
    rcx = t136;

    // 0x181107b4e: sete cl
    rcx = t137;

    // 0x181107b51: and sil, cl
    rsi = t138;

    // 0x181107b54: or sil, dil
    rsi = t139;

    // 0x181107b57: add sil, r13b
    rsi = t140;

    // 0x181107b5a: add al, r14b
    rax = t141;

    // 0x181107b5d: add al, dl
    rax = t142;

    // 0x181107b5f: sub al, sil
    rax = t143;

    // 0x181107b62: movzx eax, al
    rax = t144;

    // 0x181107b65: shl rax, 0x3c
    rax = t145;

    // 0x181107b73: and r10, rbx
    r10 = t146;

    // 0x181107b76: or r10, rax
    r10 = t147;

    // 0x181107b87: imul rdx, r10
    rdx = t148;

    // 0x181107b8b: mov rax, qword ptr [rbp - 0x68]
    rax = v5965;

    // 0x181107b8f: imul rax, r10
    rax = v8081;

    // 0x181107ba1: imul rsi, rax
    rsi = t149;

    // 0x181107ba5: add rsi, rdx
    rsi = t150;

    // 0x181107ba8: imul rax, rcx
    rax = t151;

    // 0x181107bac: imul rdi, r10
    rdi = t152;

    // 0x181107bb0: add rax, rdi
    rax = t153;

    // 0x181107bb3: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2805;

    // 0x181107bb7: add rdi, rax
    rdi = t154;

    // 0x181107bc4: mov r14, qword ptr [rbp - 0x50]
    r14 = v2833;

    // 0x181107bd2: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3091;

    // 0x181107be3: add rcx, rax
    rcx = t155;

    // 0x181107be6: add rax, qword ptr [rbp - 0x158]
    rax = t156;

    // 0x181107bed: imul rdi, qword ptr [rbp - 0x18]
    rdi = v8136;

    // 0x181107bf2: sub rcx, rdi
    rcx = t157;

    // 0x181107bf5: sub rax, rdi
    rax = t158;

    // 0x181107bf8: add rdi, rsi
    rdi = t159;

    // 0x181107c05: add rcx, rsi
    rcx = t160;

    // 0x181107c08: mov r12, qword ptr [rbp - 0x40]
    r12 = v6035;

    // 0x181107c10: sub rax, rcx
    rax = v8215;

    // 0x181107c13: add rdi, rcx
    rdi = v8223;

    // 0x181107c1b: add rdi, rax
    rdi = v8255;

    // 0x181107c22: mov r8, qword ptr [rbp - 0x148]
    r8 = v4355;

    // 0x181107c30: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4374;

    // 0x181107c3a: mov r9, qword ptr [rbp - 0x140]
    r9 = v4470;

    // 0x181107c47: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3145;

    // 0x181107c55: mov r13, qword ptr [rbp - 0x120]
    r13 = v5302;

    // 0x181107c68: or r8, rax
    r8 = v8296;

    // 0x181107c85: or r8, rax
    r8 = v8392;

    // 0x181107c88: mov rax, r9
    rax = v8313;

    // 0x181107c8f: mov rsi, rdi
    rsi = v8303;

    // 0x181107c92: or rsi, rax
    rsi = v8408;

    // 0x181107ca0: add rsi, rax
    rsi = v8433;

    // 0x181107ca3: mov rax, rsi
    rax = v8440;

    // 0x181107ca6: mov rcx, r8
    rcx = v8399;

    // 0x181107ca9: mov rbx, qword ptr [rbp - 0x38]
    rbx = v7256;

    // 0x181107ccd: add rdi, r8
    rdi = v8399;

    // 0x181107cd3: add rax, rsi
    rax = v8478;

    // 0x181107ce3: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3106;

    // 0x181107cea: lea r14, [rsi + rcx]
    r14 = t161;

    // 0x181107cf2: mov r15, rdx
    r15 = v8166;

    // 0x181107cf9: add rsi, qword ptr [rbp - 0x168]
    rsi = t162;

    // 0x181107d00: mov r8, qword ptr [rbp - 0x28]
    r8 = v4956;

    // 0x181107d04: imul rax, r8
    rax = v8486;

    // 0x181107d0b: sub r14, rax
    r14 = t163;

    // 0x181107d11: sub rsi, rax
    rsi = t164;

    // 0x181107d14: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3529;

    // 0x181107d18: imul r14, rdx
    r14 = v8535;

    // 0x181107d1c: add rdi, r14
    rdi = v8561;

    // 0x181107d1f: sub rcx, r14
    rcx = t165;

    // 0x181107d22: sub rsi, r14
    rsi = t166;

    // 0x181107d2f: add rcx, rax
    rcx = t167;

    // 0x181107d36: add rdi, rcx
    rdi = v8565;

    // 0x181107d39: sub rsi, rcx
    rsi = v8581;

    // 0x181107d3c: mov r14, qword ptr [rbp - 0x58]
    r14 = v7630;

    // 0x181107d44: add rsi, rdi
    rsi = v8603;

    // 0x181107d47: sub r11, r10
    r11 = t168;

    // 0x181107d53: mov rdi, rbx
    rdi = v8452;

    // 0x181107d59: or r8, rdx
    r8 = v8559;

    // 0x181107d5c: mov rcx, r8
    rcx = v8656;

    // 0x181107d5f: imul rcx, r11
    rcx = v8633;

    // 0x181107d63: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3797;

    // 0x181107d67: sub rdx, r10
    rdx = t169;

    // 0x181107d6a: add r10, rcx
    r10 = t170;

    // 0x181107d6d: sub rdx, rcx
    rdx = t171;

    // 0x181107d70: sub r11, rcx
    r11 = t172;

    // 0x181107d73: mov rcx, rdx
    rcx = v8687;

    // 0x181107d7a: add r10, rcx
    r10 = v8679;

    // 0x181107d7d: sub r11, rcx
    r11 = v8695;

    // 0x181107d80: sub rdx, rcx
    rdx = v8687;

    // 0x181107d88: add r10, r11
    r10 = v8709;

    // 0x181107d8b: sub rdx, r11
    rdx = v8725;

    // 0x181107d93: add rdx, r10
    rdx = v8737;

    // 0x181107d9a: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3078;

    // 0x181107d9e: sub rcx, r15
    rcx = t173;

    // 0x181107da1: sub rcx, r9
    rcx = t174;

    // 0x181107dae: add r12, rcx
    r12 = t175;

    // 0x181107db1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2833;

    // 0x181107dbf: mov r9, qword ptr [rbp - 0xe0]
    r9 = v2976;

    // 0x181107dc6: or r9, rcx
    r9 = v8819;

    // 0x181107dcc: mov rbx, r14
    rbx = v8619;

    // 0x181107dcf: or r9, r14
    r9 = v8821;

    // 0x181107dd2: imul r12, r9
    r12 = v8796;

    // 0x181107dde: mov r11, qword ptr [rbp - 0x108]
    r11 = v6138;

    // 0x181107de5: mov r10, r11
    r10 = v8866;

    // 0x181107deb: add r13, r12
    r13 = t176;

    // 0x181107df2: mov rax, rdi
    rax = v8647;

    // 0x181107e15: add r13, r10
    r13 = v8870;

    // 0x181107e18: mov rax, qword ptr [rbp - 0x80]
    rax = v3823;

    // 0x181107e1c: mov r12, rax
    r12 = v8922;

    // 0x181107e22: sub r14, r10
    r14 = v8910;

    // 0x181107e25: add r12, r14
    r12 = v8933;

    // 0x181107e28: add rax, r14
    rax = v8933;

    // 0x181107e2b: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3145;

    // 0x181107e32: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3106;

    // 0x181107e39: xor rdi, rdx
    rdi = t177;

    // 0x181107e3c: lea r10, [r14 + rdi]
    r10 = v8961;

    // 0x181107e40: add r14, qword ptr [rbp - 0x170]
    r14 = v3093;

    // 0x181107e47: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4956;

    // 0x181107e4f: add r13, r12
    r13 = v8980;

    // 0x181107e52: sub rax, r12
    rax = v8949;

    // 0x181107e55: sub r10, r12
    r10 = v8968;

    // 0x181107e58: sub r14, r12
    r14 = v8970;

    // 0x181107e5b: mov r12, qword ptr [rbp - 0x18]
    r12 = v3529;

    // 0x181107e63: add r13, rax
    r13 = v9018;

    // 0x181107e66: sub r10, rax
    r10 = v9000;

    // 0x181107e69: sub r14, rax
    r14 = v9008;

    // 0x181107e6c: mov r15, qword ptr [rbp - 0x40]
    r15 = v6035;

    // 0x181107e74: add r13, r10
    r13 = v9048;

    // 0x181107e77: sub r14, r10
    r14 = v9038;

    // 0x181107e7e: add r14, r13
    r14 = v9052;

    // 0x181107e81: mov rax, qword ptr [rbp - 0x128]
    rax = v5590;

    // 0x181107e88: or rax, r12
    rax = v9080;

    // 0x181107e8e: or rbx, r15
    rbx = v9046;

    // 0x181107e91: or rax, rbx
    rax = v9089;

    // 0x181107e9e: imul r10, rax
    r10 = v9110;

    // 0x181107eaf: imul r12, rdx
    r12 = v8959;

    // 0x181107eb3: mov rax, qword ptr [rbp - 0x130]
    rax = v5945;

    // 0x181107eba: or rax, qword ptr [rbp - 0x138]
    rax = t178;

    // 0x181107ec1: mov r10, qword ptr [rbp - 0x178]
    r10 = v3119;

    // 0x181107ec8: mov rcx, r11
    rcx = v8866;

    // 0x181107ece: or rax, qword ptr [rbp - 0xa0]
    rax = t179;

    // 0x181107ed5: mov rdx, qword ptr [rbp - 0x160]
    rdx = v2673;

    // 0x181107edc: mov r13, qword ptr [rbp - 0x90]
    r13 = v6994;

    // 0x181107ee6: mov rax, qword ptr [rbp - 0xc0]
    rax = v7652;

    // 0x181107ef1: mov rax, qword ptr [rbp - 0x48]
    rax = v8267;

    // 0x181107f00: mov rax, qword ptr [rbp - 0x30]
    rax = v8757;

    // 0x181107f0b: mov rax, qword ptr [rbp - 0x78]
    rax = v8877;

    // 0x181107f24: mov r12, rdx
    r12 = v9158;

    // 0x181107f27: setne al
    rax = t180;

    // 0x181107f2a: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2976;

    // 0x181107f31: or sil, al
    rsi = t181;

    // 0x181107f34: movzx eax, sil
    rax = t182;

    // 0x181107f3b: mov r11, qword ptr [rbp - 0x10]
    r11 = v6802;

    // 0x181107f46: add rax, r10
    rax = v9139;

    // 0x181107f5e: mov r10, qword ptr [rbp - 0xb8]
    r10 = v3091;

    // 0x181107f65: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3132;

    // 0x181107f6c: sub rsi, r10
    rsi = t183;

    // 0x181107f6f: sub rsi, rax
    rsi = t184;

    // 0x181107f72: mov r14, rsi
    r14 = v9335;

    // 0x181107f7f: add rsi, r14
    rsi = t185;

    // 0x181107f82: or rbx, r8
    rbx = v8656;

    // 0x181107f85: imul rbx, rsi
    rbx = v9347;

    // 0x181107f99: add rsi, rbx
    rsi = t186;

    // 0x181107fa3: mov rax, qword ptr [rbp - 0xc8]
    rax = v3145;

    // 0x181107faa: sub rax, rdi
    rax = t187;

    // 0x181107fad: imul rax, r9
    rax = v9405;

    // 0x181107fb1: add rax, rdi
    rax = t188;

    // 0x181107fbb: mov rax, qword ptr [rbp - 0x188]
    rax = v3171;

    // 0x181107fc2: sub rax, r10
    rax = t189;

    // 0x181107fc5: sub rax, qword ptr [rbp - 0x88]
    rax = t190;

    // 0x181107fcc: mov rcx, rax
    rcx = v9446;

    // 0x181107fd9: add rax, rcx
    rax = t191;

    // 0x181107fdc: imul rax, r9
    rax = v9458;

    // 0x181107fe0: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8168;

    // 0x181107ff4: add rcx, rax
    rcx = t192;

    // 0x181107fff: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2792;

    // 0x181108006: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5337;

    // 0x18110801a: mov rcx, qword ptr [rbp - 0x118]
    rcx = v6858;

    // 0x181108025: mov r8, qword ptr [rbp - 0x20]
    r8 = v6189;

    // 0x18110802d: sub rcx, rax
    rcx = v9525;

    // 0x181108030: mov rdx, rcx
    rdx = v9539;

    // 0x181108040: add rax, qword ptr [rbp - 0x110]
    rax = v6914;

    // 0x181108058: add rdx, rcx
    rdx = v9569;

    // 0x181108070: add rax, qword ptr [rbp - 0xa8]
    rax = t193;

    // 0x181108089: mov rax, qword ptr [rbp - 0x68]
    rax = v5965;

    // 0x18110808d: imul rcx, rax
    rcx = v9629;

    // 0x1811080a2: imul rdx, rax
    rdx = v9645;

    // 0x1811080b3: imul rax, qword ptr [rbp - 0x18]
    rax = v9653;

    // 0x1811080cc: sub rdx, rsi
    rdx = v9665;

    // 0x1811080e0: sub rdx, rdi
    rdx = v9687;

    // 0x1811080f7: add rax, rsi
    rax = v9731;

    // 0x1811080fa: add rax, rdi
    rax = v9739;

    // 0x1811080fd: add rax, r8
    rax = v9747;

    // 0x181108117: pop rbp
    rbp = v2057;

    // 0x1803b398c: mov rsp, r12
    rsp = v9258;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9173;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9186;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8625;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9210;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v9223;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v9072;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v9126;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v9295;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v9384;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v9417;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v2411;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9482;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18009c515: mov rsi, rcx
    rsi = v9821;

    // 0x18009c52c: mov r8, rdx
    r8 = v9823;

    // 0x18009c52f: imul r8, rax
    r8 = t194;

    // 0x18009c533: mov r15, r8
    r15 = v9985;

    // 0x18009c536: shr r15, 0x20
    r15 = t195;

    // 0x18009c53a: mov rcx, r8
    rcx = v9985;

    // 0x18009c53d: shr rcx, 0x3c
    rcx = t196;

    // 0x18009c541: shr r15, cl
    r15 = t197;

    // 0x18009c544: xor r15, r8
    r15 = t198;

    // 0x18009c547: imul r15, rax
    r15 = t199;

    // 0x18009c54b: xor r15, rdx
    r15 = t200;

    // 0x18009c569: imul rax, r15
    rax = t201;

    // 0x18009c577: xor rdi, rdx
    rdi = t202;

    // 0x18009c57a: xor rdi, rax
    rdi = t203;

    // 0x18009c587: imul rax, r15
    rax = t204;

    // 0x18009c595: xor rbx, rax
    rbx = t205;

    // 0x18009c5d5: and r8d, 0x1ff
    r8 = 0x0;

    // 0x18009c5dc: shr r9, 9
    r9 = 0x0;

    // 0x18009c5e0: imul r15, r14
    r15 = t206;

    // 0x18009c5eb: sub rax, r15
    rax = t207;

    // 0x18009c5ee: mov rcx, rdi
    rcx = v10064;

    // 0x18009c5f1: mov rdx, rbx
    rdx = v10079;

    // 0x18009c5f8: pop rbx
    rbx = v9841;

    // 0x18009c5f9: pop rdi
    rdi = v9807;

    // 0x18009c5fa: pop rsi
    rsi = v9849;

    // 0x18009c5fb: pop r12
    r12 = v9843;

    // 0x18009c5fd: pop r13
    r13 = v9853;

    // 0x18009c5ff: pop r14
    r14 = v9833;

    // 0x18009c601: pop r15
    r15 = v9829;
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t208;
    *(uint8_t*)0x7fff001fee4e = t209;
    *(uint8_t*)0x7fff001fee4d = t210;
    *(uint8_t*)0x7fff001fee4c = t211;
    *(uint8_t*)0x7fff001fee4b = t212;
    *(uint8_t*)0x7fff001fee4a = t213;
    *(uint8_t*)0x7fff001fee49 = t214;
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
    *(uint8_t*)0x7fff001fee7f = t215;
    *(uint8_t*)0x7fff001fee7e = t216;
    *(uint8_t*)0x7fff001fee7d = t217;
    *(uint8_t*)0x7fff001fee7c = t218;
    *(uint8_t*)0x7fff001fee7b = t219;
    *(uint8_t*)0x7fff001fee7a = t220;
    *(uint8_t*)0x7fff001fee79 = t221;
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
    *(uint8_t*)0x7fff001fee27 = t222;
    *(uint8_t*)0x7fff001fee26 = t223;
    *(uint8_t*)0x7fff001fee25 = t224;
    *(uint8_t*)0x7fff001fee24 = t225;
    *(uint8_t*)0x7fff001fee23 = t226;
    *(uint8_t*)0x7fff001fee22 = t227;
    *(uint8_t*)0x7fff001fee21 = t228;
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
    *(uint8_t*)0x7fff001feebf = t229;
    *(uint8_t*)0x7fff001feebe = t230;
    *(uint8_t*)0x7fff001feebd = t231;
    *(uint8_t*)0x7fff001feebc = t232;
    *(uint8_t*)0x7fff001feebb = t233;
    *(uint8_t*)0x7fff001feeba = t234;
    *(uint8_t*)0x7fff001feeb9 = t235;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t236;
    *(uint8_t*)0x7fff001feec6 = t237;
    *(uint8_t*)0x7fff001feec5 = t238;
    *(uint8_t*)0x7fff001feec4 = t239;
    *(uint8_t*)0x7fff001feec3 = t240;
    *(uint8_t*)0x7fff001feec2 = t241;
    *(uint8_t*)0x7fff001feec1 = t242;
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
    *(uint8_t*)0x7fff001feee7 = t243;
    *(uint8_t*)0x7fff001feee6 = t244;
    *(uint8_t*)0x7fff001feee5 = t245;
    *(uint8_t*)0x7fff001feee4 = t246;
    *(uint8_t*)0x7fff001feee3 = t247;
    *(uint8_t*)0x7fff001feee2 = t248;
    *(uint8_t*)0x7fff001feee1 = t249;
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
    *(uint8_t*)0x7fff001feeff = t250;
    *(uint8_t*)0x7fff001feefe = t251;
    *(uint8_t*)0x7fff001feefd = t252;
    *(uint8_t*)0x7fff001feefc = t253;
    *(uint8_t*)0x7fff001feefb = t254;
    *(uint8_t*)0x7fff001feefa = t255;
    *(uint8_t*)0x7fff001feef9 = t256;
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
    *(uint8_t*)0x7fff001fef0f = t257;
    *(uint8_t*)0x7fff001fef0e = t258;
    *(uint8_t*)0x7fff001fef0d = t259;
    *(uint8_t*)0x7fff001fef0c = t260;
    *(uint8_t*)0x7fff001fef0b = t261;
    *(uint8_t*)0x7fff001fef0a = t262;
    *(uint8_t*)0x7fff001fef09 = t263;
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
    *(uint8_t*)0x7fff001fef37 = t264;
    *(uint8_t*)0x7fff001fef36 = t265;
    *(uint8_t*)0x7fff001fef35 = t266;
    *(uint8_t*)0x7fff001fef34 = t267;
    *(uint8_t*)0x7fff001fef33 = t268;
    *(uint8_t*)0x7fff001fef32 = t269;
    *(uint8_t*)0x7fff001fef31 = t270;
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
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t271;
    *(uint8_t*)0x7fff001fef66 = t272;
    *(uint8_t*)0x7fff001fef65 = t273;
    *(uint8_t*)0x7fff001fef64 = t274;
    *(uint8_t*)0x7fff001fef63 = t275;
    *(uint8_t*)0x7fff001fef62 = t276;
    *(uint8_t*)0x7fff001fef61 = t277;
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
    *(uint8_t*)0x7fff001fef7f = t278;
    *(uint8_t*)0x7fff001fef7e = t279;
    *(uint8_t*)0x7fff001fef7d = t280;
    *(uint8_t*)0x7fff001fef7c = t281;
    *(uint8_t*)0x7fff001fef7b = t282;
    *(uint8_t*)0x7fff001fef7a = t283;
    *(uint8_t*)0x7fff001fef79 = t284;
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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t285;
    *(uint8_t*)0x7fff001fefbe = t286;
    *(uint8_t*)0x7fff001fefbd = t287;
    *(uint8_t*)0x7fff001fefbc = t288;
    *(uint8_t*)0x7fff001fefbb = t289;
    *(uint8_t*)0x7fff001fefba = t290;
    *(uint8_t*)0x7fff001fefb9 = t291;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803b320c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18170d09b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18170d0ac: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181106c4b: push rbp
    *(uint8_t*)0x7fff001fee37 = t285;
    *(uint8_t*)0x7fff001fee36 = t286;
    *(uint8_t*)0x7fff001fee35 = t287;
    *(uint8_t*)0x7fff001fee34 = t288;
    *(uint8_t*)0x7fff001fee33 = t289;
    *(uint8_t*)0x7fff001fee32 = t290;
    *(uint8_t*)0x7fff001fee31 = t291;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181106c5a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xd7;
    *(uint8_t*)0x7fff001fed4e = 0x66;
    *(uint8_t*)0x7fff001fed4d = 0xa2;
    *(uint8_t*)0x7fff001fed4c = 0xb1;
    *(uint8_t*)0x7fff001fed4b = 0xba;
    *(uint8_t*)0x7fff001fed4a = 0xe;
    *(uint8_t*)0x7fff001fed49 = 0xef;
    *(uint64_t*)0x7fff001fed48 = v2792;

    // 0x181106c6b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t292;
    *(uint8_t*)0x7fff001fed76 = t293;
    *(uint8_t*)0x7fff001fed75 = t294;
    *(uint8_t*)0x7fff001fed74 = t295;
    *(uint8_t*)0x7fff001fed73 = t296;
    *(uint8_t*)0x7fff001fed72 = t297;
    *(uint8_t*)0x7fff001fed71 = t298;
    *(uint64_t*)0x7fff001fed70 = v2807;

    // 0x181106c77: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x1;
    *(uint8_t*)0x7fff001feca3 = 0x7f;
    *(uint8_t*)0x7fff001feca2 = 0xff;
    *(uint8_t*)0x7fff001feca1 = 0xb6;
    *(uint64_t*)0x7fff001feca0 = v2820;

    // 0x181106c86: lea eax, [r11 + 0x10]
    *(bytes<0>*)<sym> = t299;

    // 0x181106c8f: and eax, ecx
    *(bytes<0>*)<sym> = t300;

    // 0x181106c9a: cmp eax, 0x10
    *(bytes<0>*)<sym> = t301;

    // 0x181106ca0: add ecx, edx
    *(bytes<0>*)<sym> = t302;

    // 0x181106cb3: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t303;

    // 0x181106cc1: movzx ecx, dl
    *(bytes<0>*)<sym> = t304;
    *(bytes<0>*)<sym> = t305;

    // 0x181106ce4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbad235bbee2ba9c9;

    // 0x181106cea: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v2976;

    // 0x181106cfb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbad235bbee2ba9ca;

    // 0x181106cfe: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = 0x6e;
    *(uint8_t*)0x7fff001fede6 = 0x84;
    *(uint8_t*)0x7fff001fede5 = 0xcb;
    *(uint8_t*)0x7fff001fede4 = 0x8d;
    *(uint8_t*)0x7fff001fede3 = 0x7a;
    *(uint8_t*)0x7fff001fede2 = 0xa3;
    *(uint8_t*)0x7fff001fede1 = 0x71;
    *(uint64_t*)0x7fff001fede0 = v2833;

    // 0x181106d0a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3012;

    // 0x181106d21: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t306;
    *(uint8_t*)0x7fff001fecde = t307;
    *(uint8_t*)0x7fff001fecdd = t308;
    *(uint8_t*)0x7fff001fecdc = t309;
    *(uint8_t*)0x7fff001fecdb = t310;
    *(uint8_t*)0x7fff001fecda = t311;
    *(uint8_t*)0x7fff001fecd9 = t312;
    *(uint64_t*)0x7fff001fecd8 = v3039;

    // 0x181106d30: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = t313;
    *(uint8_t*)0x7fff001fecce = t314;
    *(uint8_t*)0x7fff001feccd = t315;
    *(uint8_t*)0x7fff001feccc = t316;
    *(uint8_t*)0x7fff001feccb = t317;
    *(uint8_t*)0x7fff001fecca = t318;
    *(uint8_t*)0x7fff001fecc9 = t319;
    *(uint64_t*)0x7fff001fecc8 = v3052;

    // 0x181106d3f: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t320;
    *(uint8_t*)0x7fff001fece6 = t321;
    *(uint8_t*)0x7fff001fece5 = t322;
    *(uint8_t*)0x7fff001fece4 = t323;
    *(uint8_t*)0x7fff001fece3 = t324;
    *(uint8_t*)0x7fff001fece2 = t325;
    *(uint8_t*)0x7fff001fece1 = t326;
    *(uint64_t*)0x7fff001fece0 = v3065;

    // 0x181106d4e: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t327;
    *(uint8_t*)0x7fff001fedbe = t328;
    *(uint8_t*)0x7fff001fedbd = t329;
    *(uint8_t*)0x7fff001fedbc = t330;
    *(uint8_t*)0x7fff001fedbb = t331;
    *(uint8_t*)0x7fff001fedba = t332;
    *(uint8_t*)0x7fff001fedb9 = t333;
    *(uint64_t*)0x7fff001fedb8 = v3078;

    // 0x181106d62: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t334;
    *(uint8_t*)0x7fff001fecc6 = t335;
    *(uint8_t*)0x7fff001fecc5 = t336;
    *(uint8_t*)0x7fff001fecc4 = t337;
    *(uint8_t*)0x7fff001fecc3 = t338;
    *(uint8_t*)0x7fff001fecc2 = t339;
    *(uint8_t*)0x7fff001fecc1 = t340;
    *(uint64_t*)0x7fff001fecc0 = v3093;

    // 0x181106d71: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t341;
    *(uint8_t*)0x7fff001fed5e = t342;
    *(uint8_t*)0x7fff001fed5d = t343;
    *(uint8_t*)0x7fff001fed5c = t344;
    *(uint8_t*)0x7fff001fed5b = t345;
    *(uint8_t*)0x7fff001fed5a = t346;
    *(uint8_t*)0x7fff001fed59 = t347;
    *(uint64_t*)0x7fff001fed58 = v3106;

    // 0x181106d80: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x60;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x4;
    *(uint64_t*)0x7fff001fecb8 = v3119;

    // 0x181106d8f: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t348;
    *(uint8_t*)0x7fff001fecb6 = t349;
    *(uint8_t*)0x7fff001fecb5 = t350;
    *(uint8_t*)0x7fff001fecb4 = t351;
    *(uint8_t*)0x7fff001fecb3 = t352;
    *(uint8_t*)0x7fff001fecb2 = t353;
    *(uint8_t*)0x7fff001fecb1 = t354;
    *(uint64_t*)0x7fff001fecb0 = v3132;

    // 0x181106d9e: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t355;
    *(uint8_t*)0x7fff001fed6e = t356;
    *(uint8_t*)0x7fff001fed6d = t357;
    *(uint8_t*)0x7fff001fed6c = t358;
    *(uint8_t*)0x7fff001fed6b = t359;
    *(uint8_t*)0x7fff001fed6a = t360;
    *(uint8_t*)0x7fff001fed69 = t361;
    *(uint64_t*)0x7fff001fed68 = v3145;

    // 0x181106dad: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3158;

    // 0x181106db9: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t362;
    *(uint8_t*)0x7fff001fecae = t363;
    *(uint8_t*)0x7fff001fecad = t364;
    *(uint8_t*)0x7fff001fecac = t365;
    *(uint8_t*)0x7fff001fecab = t366;
    *(uint8_t*)0x7fff001fecaa = t367;
    *(uint8_t*)0x7fff001feca9 = t368;
    *(uint64_t*)0x7fff001feca8 = v3171;

    // 0x181106e64: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v3297;

    // 0x181106e8f: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v3091;

    // 0x181106e9d: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3418;

    // 0x181106eea: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181106ef7: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v3529;

    // 0x181106f07: mov ecx, edx
    *(bytes<0>*)<sym> = t369;

    // 0x181106f09: and ecx, edi
    *(bytes<0>*)<sym> = t370;

    // 0x181106f0e: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = t371;
    *(uint8_t*)0x7fff001fedd2 = t372;
    *(uint8_t*)0x7fff001fedd1 = t373;
    *(uint32_t*)0x7fff001fedd0 = v3558;

    // 0x181106f11: lea ecx, [r11 + 0x68]
    *(bytes<0>*)<sym> = t374;

    // 0x181106f15: and ecx, edi
    *(bytes<0>*)<sym> = t375;

    // 0x181106f17: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t376;
    *(uint8_t*)0x7fff001fedee = t377;
    *(uint8_t*)0x7fff001feded = t378;
    *(uint8_t*)0x7fff001fedec = t379;
    *(uint8_t*)0x7fff001fedeb = t380;
    *(uint8_t*)0x7fff001fedea = t381;
    *(uint8_t*)0x7fff001fede9 = t382;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x181106f1f: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = t383;
    *(uint8_t*)0x7fff001fedc6 = t384;
    *(uint8_t*)0x7fff001fedc5 = t385;
    *(uint8_t*)0x7fff001fedc4 = t386;
    *(uint8_t*)0x7fff001fedc3 = t387;
    *(uint8_t*)0x7fff001fedc2 = t388;
    *(uint8_t*)0x7fff001fedc1 = t389;
    *(uint64_t*)0x7fff001fedc0 = v3597;

    // 0x181106f23: mov ebx, r11d
    *(bytes<0>*)<sym> = t390;

    // 0x181106f26: and ebx, edi
    *(bytes<0>*)<sym> = t391;

    // 0x181106f2b: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = t392;
    *(uint8_t*)0x7fff001fed92 = t393;
    *(uint8_t*)0x7fff001fed91 = t394;
    *(uint32_t*)0x7fff001fed90 = v3618;

    // 0x181106f37: cmp ecx, r10d
    *(bytes<0>*)<sym> = t395;

    // 0x181106f3a: mov edi, r11d
    *(bytes<0>*)<sym> = t390;

    // 0x181106f3d: adc edi, 0
    *(bytes<0>*)<sym> = t396;

    // 0x181106f49: and ebx, r9d
    *(bytes<0>*)<sym> = t397;

    // 0x181106f50: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t398;
    *(uint8_t*)0x7fff001fed8e = t399;
    *(uint8_t*)0x7fff001fed8d = t400;
    *(uint8_t*)0x7fff001fed8c = t401;
    *(uint8_t*)0x7fff001fed8b = t402;
    *(uint8_t*)0x7fff001fed8a = t403;
    *(uint8_t*)0x7fff001fed89 = t404;
    *(uint64_t*)0x7fff001fed88 = v3681;

    // 0x181106f57: cmp ebx, r8d
    *(bytes<0>*)<sym> = t405;

    // 0x181106f5a: mov edi, edx
    *(bytes<0>*)<sym> = t406;

    // 0x181106f5c: adc edi, 0
    *(bytes<0>*)<sym> = t407;

    // 0x181106fc1: mov dword ptr [rbp - 0xb0], edi
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x181106fc9: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xc0000008;

    // 0x181106fce: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x181106fee: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v3823;

    // 0x181106ff9: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xc0000001;

    // 0x18110701c: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v3991;

    // 0x181107024: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3797;

    // 0x181107053: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18110705c: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107074: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4149;

    // 0x18110708d: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x1000;

    // 0x181107097: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811070a0: mov qword ptr [rbp - 0x160], r12
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x7f;
    *(uint8_t*)0x7fff001fecd4 = 0xff;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x1f;
    *(uint8_t*)0x7fff001fecd1 = 0xee;
    *(uint64_t*)0x7fff001fecd0 = v2673;

    // 0x1811070b0: cmp dword ptr [rbp - 0xb0], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811070b9: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811070cc: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811070f1: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v4355;

    // 0x1811070ff: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4374;

    // 0x181107108: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107110: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107121: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107127: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v3834;

    // 0x181107134: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v4470;

    // 0x181107140: mov dword ptr [rbp - 0xcc], esi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x18110714e: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18110715c: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811071b8: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x181107295: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4956;

    // 0x1811072a6: lea edi, [rcx + 0x70]
    *(bytes<0>*)<sym> = t408;

    // 0x1811072ae: and edi, esi
    *(bytes<0>*)<sym> = t409;

    // 0x1811072b0: cmp edi, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t410;

    // 0x1811072b7: adc edx, 0
    *(bytes<0>*)<sym> = t411;

    // 0x1811072c3: and ecx, esi
    *(bytes<0>*)<sym> = t412;

    // 0x1811072c5: cmp ecx, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t413;

    // 0x1811072d2: adc ecx, 0
    *(bytes<0>*)<sym> = t414;

    // 0x1811073bc: mov qword ptr [rbp - 0x120], rbx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v5302;

    // 0x1811073c6: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x1a;
    *(uint8_t*)0x7fff001fedc6 = 0x8;
    *(uint8_t*)0x7fff001fedc5 = 0xd8;
    *(uint8_t*)0x7fff001fedc4 = 0x18;
    *(uint8_t*)0x7fff001fedc3 = 0xb5;
    *(uint8_t*)0x7fff001fedc2 = 0x9;
    *(uint8_t*)0x7fff001fedc1 = 0xe3;
    *(uint64_t*)0x7fff001fedc0 = v5317;

    // 0x1811073d0: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xe5;
    *(uint8_t*)0x7fff001fedd6 = 0xf7;
    *(uint8_t*)0x7fff001fedd5 = 0x27;
    *(uint8_t*)0x7fff001fedd4 = 0xe7;
    *(uint8_t*)0x7fff001fedd3 = 0x4a;
    *(uint8_t*)0x7fff001fedd2 = 0xf6;
    *(uint8_t*)0x7fff001fedd1 = 0x1c;
    *(uint64_t*)0x7fff001fedd0 = v5337;

    // 0x1811073f4: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5382;

    // 0x18110743e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x58;
    *(uint8_t*)0x7fff001fed36 = 0x93;
    *(uint8_t*)0x7fff001fed35 = 0xf4;
    *(uint8_t*)0x7fff001fed34 = 0x70;
    *(uint8_t*)0x7fff001fed33 = 0x1a;
    *(uint8_t*)0x7fff001fed32 = 0x27;
    *(uint8_t*)0x7fff001fed31 = 0x19;
    *(uint64_t*)0x7fff001fed30 = v5469;

    // 0x181107487: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6d667548861f567a;

    // 0x181107491: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5573;

    // 0x1811074a2: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v5590;

    // 0x181107553: mov qword ptr [rbp - 0x138], r14
    *(uint8_t*)0x7fff001fecff = t415;
    *(uint8_t*)0x7fff001fecfe = t416;
    *(uint8_t*)0x7fff001fecfd = t417;
    *(uint8_t*)0x7fff001fecfc = t418;
    *(uint8_t*)0x7fff001fecfb = t419;
    *(uint8_t*)0x7fff001fecfa = t420;
    *(uint8_t*)0x7fff001fecf9 = t421;
    *(uint64_t*)0x7fff001fecf8 = v5789;

    // 0x1811075bb: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t422;
    *(uint8_t*)0x7fff001fed96 = t423;
    *(uint8_t*)0x7fff001fed95 = t424;
    *(uint8_t*)0x7fff001fed94 = t425;
    *(uint8_t*)0x7fff001fed93 = t426;
    *(uint8_t*)0x7fff001fed92 = t427;
    *(uint8_t*)0x7fff001fed91 = t428;
    *(uint64_t*)0x7fff001fed90 = v5907;

    // 0x1811075dc: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t429;
    *(uint8_t*)0x7fff001fed06 = t430;
    *(uint8_t*)0x7fff001fed05 = t431;
    *(uint8_t*)0x7fff001fed04 = t432;
    *(uint8_t*)0x7fff001fed03 = t433;
    *(uint8_t*)0x7fff001fed02 = t434;
    *(uint8_t*)0x7fff001fed01 = t435;
    *(uint64_t*)0x7fff001fed00 = v5945;

    // 0x1811075e7: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5965;

    // 0x1811075ef: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v5983;

    // 0x181107605: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x1c;
    *(uint8_t*)0x7fff001fed3e = 0x9b;
    *(uint8_t*)0x7fff001fed3d = 0x4b;
    *(uint8_t*)0x7fff001fed3c = 0xdf;
    *(uint8_t*)0x7fff001fed3b = 0x7;
    *(uint8_t*)0x7fff001fed3a = 0x9b;
    *(uint8_t*)0x7fff001fed39 = 0x8e;
    *(uint64_t*)0x7fff001fed38 = v6016;

    // 0x181107617: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6035;

    // 0x18110766f: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = t436;
    *(uint8_t*)0x7fff001fed8e = t437;
    *(uint8_t*)0x7fff001fed8d = t438;
    *(uint8_t*)0x7fff001fed8c = t439;
    *(uint8_t*)0x7fff001fed8b = t440;
    *(uint8_t*)0x7fff001fed8a = t441;
    *(uint8_t*)0x7fff001fed89 = t442;
    *(uint64_t*)0x7fff001fed88 = v6151;

    // 0x18110768d: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6189;

    // 0x1811076c3: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811076cc: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107706: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107710: test ebx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107725: test r10d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18110783d: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18110787a: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = 0x83;
    *(uint8_t*)0x7fff001fed1e = 0xa2;
    *(uint8_t*)0x7fff001fed1d = 0x55;
    *(uint8_t*)0x7fff001fed1c = 0xa3;
    *(uint8_t*)0x7fff001fed1b = 0xc1;
    *(uint8_t*)0x7fff001fed1a = 0x10;
    *(uint8_t*)0x7fff001fed19 = 0x88;
    *(uint64_t*)0x7fff001fed18 = v6858;

    // 0x1811078a5: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0xf1;
    *(uint8_t*)0x7fff001fed26 = 0x6f;
    *(uint8_t*)0x7fff001fed25 = 0x7a;
    *(uint8_t*)0x7fff001fed24 = 0xca;
    *(uint8_t*)0x7fff001fed23 = 0x6f;
    *(uint8_t*)0x7fff001fed22 = 0x18;
    *(uint8_t*)0x7fff001fed21 = 0xd2;
    *(uint64_t*)0x7fff001fed20 = v6914;

    // 0x1811078d7: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6802;

    // 0x1811078de: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0xdf;
    *(uint8_t*)0x7fff001feda6 = 0xd1;
    *(uint8_t*)0x7fff001feda5 = 0x48;
    *(uint8_t*)0x7fff001feda4 = 0x1b;
    *(uint8_t*)0x7fff001feda3 = 0x13;
    *(uint8_t*)0x7fff001feda2 = 0x83;
    *(uint8_t*)0x7fff001feda1 = 0xa1;
    *(uint64_t*)0x7fff001feda0 = v6994;

    // 0x181107907: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6138;

    // 0x181107918: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18110791f: cmp eax, edi
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x181107946: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18110798b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7256;

    // 0x1811079c7: cmp dword ptr [rbp - 0x58], edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1811079d0: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfffffe01;

    // 0x1811079f2: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107a07: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107a6c: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7630;

    // 0x181107a77: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = t443;
    *(uint8_t*)0x7fff001fed76 = t444;
    *(uint8_t*)0x7fff001fed75 = t445;
    *(uint8_t*)0x7fff001fed74 = t446;
    *(uint8_t*)0x7fff001fed73 = t447;
    *(uint8_t*)0x7fff001fed72 = t448;
    *(uint8_t*)0x7fff001fed71 = t449;
    *(uint64_t*)0x7fff001fed70 = v7652;

    // 0x181107a82: mov eax, ecx
    *(bytes<0>*)<sym> = t450;

    // 0x181107a8b: and eax, r11d
    *(bytes<0>*)<sym> = t451;

    // 0x181107a8e: add eax, eax
    *(bytes<0>*)<sym> = t452;

    // 0x181107a90: lea r10d, [rcx + r11]
    *(bytes<0>*)<sym> = t453;

    // 0x181107a9a: sub r10d, eax
    *(bytes<0>*)<sym> = t454;

    // 0x181107aa8: and ecx, eax
    *(bytes<0>*)<sym> = t455;

    // 0x181107aaa: mov eax, r11d
    *(bytes<0>*)<sym> = t456;

    // 0x181107ab2: and eax, edx
    *(bytes<0>*)<sym> = t457;

    // 0x181107ab4: and r9d, edx
    *(bytes<0>*)<sym> = t458;

    // 0x181107ab7: and r10d, edx
    *(bytes<0>*)<sym> = t459;

    // 0x181107ad1: lea r14d, [rdi + r8]
    *(bytes<0>*)<sym> = t460;

    // 0x181107ad5: and r8d, r15d
    *(bytes<0>*)<sym> = t461;

    // 0x181107ada: cmp eax, r9d
    *(bytes<0>*)<sym> = t462;

    // 0x181107ae2: cmp r10d, r9d
    *(bytes<0>*)<sym> = t463;

    // 0x181107ae9: add r14d, edx
    *(bytes<0>*)<sym> = t464;

    // 0x181107aef: sub r14d, ecx
    *(bytes<0>*)<sym> = t465;

    // 0x181107af2: sub r14d, esi
    *(bytes<0>*)<sym> = t466;

    // 0x181107b0d: and r13d, eax
    *(bytes<0>*)<sym> = t467;

    // 0x181107b10: and r9d, r15d
    *(bytes<0>*)<sym> = t468;

    // 0x181107b13: and r12d, r15d
    *(bytes<0>*)<sym> = t469;

    // 0x181107b24: cmp r8d, r9d
    *(bytes<0>*)<sym> = t470;

    // 0x181107b2b: add edi, edx
    *(bytes<0>*)<sym> = t471;

    // 0x181107b2d: test edi, 0x3fffffff
    *(bytes<0>*)<sym> = t472;

    // 0x181107b3d: cmp r12d, r9d
    *(bytes<0>*)<sym> = t473;

    // 0x181107b44: add ecx, esi
    *(bytes<0>*)<sym> = t474;

    // 0x181107b46: neg ecx
    *(bytes<0>*)<sym> = t475;

    // 0x181107b48: test ecx, 0x3fffffff
    *(bytes<0>*)<sym> = t476;

    // 0x181107b62: movzx eax, al
    *(bytes<0>*)<sym> = t477;
    *(bytes<0>*)<sym> = t478;

    // 0x181107bcb: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0xf4;
    *(uint8_t*)0x7fff001fedae = 0xe;
    *(uint8_t*)0x7fff001fedad = 0xb6;
    *(uint8_t*)0x7fff001fedac = 0xc2;
    *(uint8_t*)0x7fff001fedab = 0x30;
    *(uint8_t*)0x7fff001fedaa = 0x76;
    *(uint8_t*)0x7fff001feda9 = 0x4;
    *(uint64_t*)0x7fff001feda8 = v8148;

    // 0x181107bdc: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xf4;
    *(uint8_t*)0x7fff001fed9e = 0xf;
    *(uint8_t*)0x7fff001fed9d = 0x36;
    *(uint8_t*)0x7fff001fed9c = 0xc1;
    *(uint8_t*)0x7fff001fed9b = 0x30;
    *(uint8_t*)0x7fff001fed9a = 0x95;
    *(uint8_t*)0x7fff001fed99 = 0xf4;
    *(uint64_t*)0x7fff001fed98 = v8168;

    // 0x181107c1e: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t479;
    *(uint8_t*)0x7fff001fedee = t480;
    *(uint8_t*)0x7fff001feded = t481;
    *(uint8_t*)0x7fff001fedec = t482;
    *(uint8_t*)0x7fff001fedeb = t483;
    *(uint8_t*)0x7fff001fedea = t484;
    *(uint8_t*)0x7fff001fede9 = t485;
    *(uint64_t*)0x7fff001fede8 = v8267;

    // 0x181107c37: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x27;

    // 0x181107c5c: mov qword ptr [r13 + rsi], rcx
    *(uint8_t*)0x7fff001fed47 = t486;
    *(uint8_t*)0x7fff001fed46 = t487;
    *(uint8_t*)0x7fff001fed45 = t488;
    *(uint8_t*)0x7fff001fed44 = t489;
    *(uint8_t*)0x7fff001fed43 = t490;
    *(uint8_t*)0x7fff001fed42 = t491;
    *(uint8_t*)0x7fff001fed41 = t492;
    *(uint64_t*)0x7fff001fed40 = v8325;

    // 0x181107c6b: cmp r15d, dword ptr [rbp - 0xcc]
    *(bytes<0>*)<sym> = 0x0;

    // 0x181107d96: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t493;
    *(uint8_t*)0x7fff001fee06 = t494;
    *(uint8_t*)0x7fff001fee05 = t495;
    *(uint8_t*)0x7fff001fee04 = t496;
    *(uint8_t*)0x7fff001fee03 = t497;
    *(uint8_t*)0x7fff001fee02 = t498;
    *(uint8_t*)0x7fff001fee01 = t499;
    *(uint64_t*)0x7fff001fee00 = v8757;

    // 0x181107dee: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t500;
    *(uint8_t*)0x7fff001fedbe = t501;
    *(uint8_t*)0x7fff001fedbd = t502;
    *(uint8_t*)0x7fff001fedbc = t503;
    *(uint8_t*)0x7fff001fedbb = t504;
    *(uint8_t*)0x7fff001fedba = t505;
    *(uint8_t*)0x7fff001fedb9 = t506;
    *(uint64_t*)0x7fff001fedb8 = v8877;

    // 0x181107ee3: mov qword ptr [rdx], r13
    *(uint8_t*)0x7fff001fee47 = 0xdf;
    *(uint8_t*)0x7fff001fee46 = 0xd1;
    *(uint8_t*)0x7fff001fee45 = 0x48;
    *(uint8_t*)0x7fff001fee44 = 0x1b;
    *(uint8_t*)0x7fff001fee43 = 0x13;
    *(uint8_t*)0x7fff001fee42 = 0x83;
    *(uint8_t*)0x7fff001fee41 = 0xa1;
    *(uint64_t*)0x7fff001fee40 = v9160;

    // 0x181107eed: mov qword ptr [rdx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t507;
    *(uint8_t*)0x7fff001fee7e = t508;
    *(uint8_t*)0x7fff001fee7d = t509;
    *(uint8_t*)0x7fff001fee7c = t510;
    *(uint8_t*)0x7fff001fee7b = t511;
    *(uint8_t*)0x7fff001fee7a = t512;
    *(uint8_t*)0x7fff001fee79 = t513;
    *(uint64_t*)0x7fff001fee78 = v9173;

    // 0x181107ef5: mov qword ptr [rdx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t514;
    *(uint8_t*)0x7fff001feebe = t515;
    *(uint8_t*)0x7fff001feebd = t516;
    *(uint8_t*)0x7fff001feebc = t517;
    *(uint8_t*)0x7fff001feebb = t518;
    *(uint8_t*)0x7fff001feeba = t519;
    *(uint8_t*)0x7fff001feeb9 = t520;
    *(uint64_t*)0x7fff001feeb8 = v9186;

    // 0x181107ef9: mov qword ptr [rdx + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t521;
    *(uint8_t*)0x7fff001feec6 = t522;
    *(uint8_t*)0x7fff001feec5 = t523;
    *(uint8_t*)0x7fff001feec4 = t524;
    *(uint8_t*)0x7fff001feec3 = t525;
    *(uint8_t*)0x7fff001feec2 = t526;
    *(uint8_t*)0x7fff001feec1 = t527;
    *(uint64_t*)0x7fff001feec0 = v8625;

    // 0x181107f04: mov qword ptr [rdx + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t528;
    *(uint8_t*)0x7fff001feee6 = t529;
    *(uint8_t*)0x7fff001feee5 = t530;
    *(uint8_t*)0x7fff001feee4 = t531;
    *(uint8_t*)0x7fff001feee3 = t532;
    *(uint8_t*)0x7fff001feee2 = t533;
    *(uint8_t*)0x7fff001feee1 = t534;
    *(uint64_t*)0x7fff001feee0 = v9210;

    // 0x181107f0f: mov qword ptr [rdx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t535;
    *(uint8_t*)0x7fff001feefe = t536;
    *(uint8_t*)0x7fff001feefd = t537;
    *(uint8_t*)0x7fff001feefc = t538;
    *(uint8_t*)0x7fff001feefb = t539;
    *(uint8_t*)0x7fff001feefa = t540;
    *(uint8_t*)0x7fff001feef9 = t541;
    *(uint64_t*)0x7fff001feef8 = v9223;

    // 0x181107f16: mov qword ptr [rdx + 0xc8], r14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint64_t*)0x7fff001fef08 = v9072;

    // 0x181107f1d: mov qword ptr [rdx + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = t542;
    *(uint8_t*)0x7fff001fef36 = t543;
    *(uint8_t*)0x7fff001fef35 = t544;
    *(uint8_t*)0x7fff001fef34 = t545;
    *(uint8_t*)0x7fff001fef33 = t546;
    *(uint8_t*)0x7fff001fef32 = t547;
    *(uint8_t*)0x7fff001fef31 = t548;
    *(uint64_t*)0x7fff001fef30 = v9126;

    // 0x181107f34: movzx eax, sil
    *(bytes<0>*)<sym> = t549;
    *(bytes<0>*)<sym> = t550;

    // 0x181107f49: mov qword ptr [rdx + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v9295;

    // 0x181107f9c: mov qword ptr [rdx + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t551;
    *(uint8_t*)0x7fff001fef66 = t552;
    *(uint8_t*)0x7fff001fef65 = t553;
    *(uint8_t*)0x7fff001fef64 = t554;
    *(uint8_t*)0x7fff001fef63 = t555;
    *(uint8_t*)0x7fff001fef62 = t556;
    *(uint8_t*)0x7fff001fef61 = t557;
    *(uint64_t*)0x7fff001fef60 = v9384;

    // 0x181107fb4: mov qword ptr [rdx + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = t558;
    *(uint8_t*)0x7fff001fef7e = t559;
    *(uint8_t*)0x7fff001fef7d = t560;
    *(uint8_t*)0x7fff001fef7c = t561;
    *(uint8_t*)0x7fff001fef7b = t562;
    *(uint8_t*)0x7fff001fef7a = t563;
    *(uint8_t*)0x7fff001fef79 = t564;
    *(uint64_t*)0x7fff001fef78 = v9417;

    // 0x181107ff7: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t565;
    *(uint8_t*)0x7fff001fefbe = t566;
    *(uint8_t*)0x7fff001fefbd = t567;
    *(uint8_t*)0x7fff001fefbc = t568;
    *(uint8_t*)0x7fff001fefbb = t569;
    *(uint8_t*)0x7fff001fefba = t570;
    *(uint8_t*)0x7fff001fefb9 = t571;
    *(uint64_t*)0x7fff001fefb8 = v9482;

    // 0x18110805b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9581;

    // 0x181108077: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t572;
    *(uint8_t*)0x7fff001fefe6 = t573;
    *(uint8_t*)0x7fff001fefe5 = t574;
    *(uint8_t*)0x7fff001fefe4 = t575;
    *(uint8_t*)0x7fff001fefe3 = t576;
    *(uint8_t*)0x7fff001fefe2 = t577;
    *(uint8_t*)0x7fff001fefe1 = t578;
    *(uint64_t*)0x7fff001fefe0 = v9610;

    // 0x1803b398f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x39;
    *(uint64_t*)0x7fff001fee38 = 0x1803b3994;

    // 0x1803b399c: call 0x18009c506
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x39;
    *(uint64_t*)0x7fff001feff8 = 0x1803b39a1;

    // 0x18009c506: push r15
    *(uint8_t*)0x7fff001feff7 = t579;
    *(uint8_t*)0x7fff001feff6 = t580;
    *(uint8_t*)0x7fff001feff5 = t581;
    *(uint8_t*)0x7fff001feff4 = t582;
    *(uint8_t*)0x7fff001feff3 = t583;
    *(uint8_t*)0x7fff001feff2 = t584;
    *(uint8_t*)0x7fff001feff1 = t585;
    *(uint64_t*)0x7fff001feff0 = v9829;

    // 0x18009c508: push r14
    *(uint8_t*)0x7fff001fefef = t586;
    *(uint8_t*)0x7fff001fefee = t587;
    *(uint8_t*)0x7fff001fefed = t588;
    *(uint8_t*)0x7fff001fefec = t589;
    *(uint8_t*)0x7fff001fefeb = t590;
    *(uint8_t*)0x7fff001fefea = t591;
    *(uint8_t*)0x7fff001fefe9 = t592;
    *(uint64_t*)0x7fff001fefe8 = v9833;

    // 0x18009c50a: push r13
    *(uint8_t*)0x7fff001fefe7 = t593;
    *(uint8_t*)0x7fff001fefe6 = t594;
    *(uint8_t*)0x7fff001fefe5 = t595;
    *(uint8_t*)0x7fff001fefe4 = t596;
    *(uint8_t*)0x7fff001fefe3 = t597;
    *(uint8_t*)0x7fff001fefe2 = t598;
    *(uint8_t*)0x7fff001fefe1 = t599;
    *(uint64_t*)0x7fff001fefe0 = v9853;

    // 0x18009c50c: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9843;

    // 0x18009c50e: push rsi
    *(uint8_t*)0x7fff001fefd7 = t600;
    *(uint8_t*)0x7fff001fefd6 = t601;
    *(uint8_t*)0x7fff001fefd5 = t602;
    *(uint8_t*)0x7fff001fefd4 = t603;
    *(uint8_t*)0x7fff001fefd3 = t604;
    *(uint8_t*)0x7fff001fefd2 = t605;
    *(uint8_t*)0x7fff001fefd1 = t606;
    *(uint64_t*)0x7fff001fefd0 = v9849;

    // 0x18009c50f: push rdi
    *(uint8_t*)0x7fff001fefcf = t607;
    *(uint8_t*)0x7fff001fefce = t608;
    *(uint8_t*)0x7fff001fefcd = t609;
    *(uint8_t*)0x7fff001fefcc = t610;
    *(uint8_t*)0x7fff001fefcb = t611;
    *(uint8_t*)0x7fff001fefca = t612;
    *(uint8_t*)0x7fff001fefc9 = t613;
    *(uint64_t*)0x7fff001fefc8 = v9807;

    // 0x18009c510: push rbx
    *(uint8_t*)0x7fff001fefc7 = t614;
    *(uint8_t*)0x7fff001fefc6 = t615;
    *(uint8_t*)0x7fff001fefc5 = t616;
    *(uint8_t*)0x7fff001fefc4 = t617;
    *(uint8_t*)0x7fff001fefc3 = t618;
    *(uint8_t*)0x7fff001fefc2 = t619;
    *(uint8_t*)0x7fff001fefc1 = t620;
    *(uint64_t*)0x7fff001fefc0 = v9841;

    // 0x18009c555: mov qword ptr [rcx], 0
    *(uint8_t*)0x7 = 0x0;
    *(uint8_t*)0x6 = 0x0;
    *(uint8_t*)0x5 = 0x0;
    *(uint8_t*)0x4 = 0x0;
    *(uint8_t*)0x3 = 0x0;
    *(uint8_t*)0x2 = 0x0;
    *(uint8_t*)0x1 = 0x0;
    *(uint64_t*)0x0 = 0x0;

    // 0x18009c598: test r9, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x2bb11267f88dc272: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t621;
    *(uint8_t*)0x2bb11267f88dc272 = t621;

    // 0x2bb11267f88dc274: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t622;
    *(uint8_t*)0x2bb11267f88dc272 = t622;

    // 0x2bb11267f88dc276: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t623;
    *(uint8_t*)0x2bb11267f88dc272 = t623;

    // 0x2bb11267f88dc278: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t624;
    *(uint8_t*)0x2bb11267f88dc272 = t624;

    // 0x2bb11267f88dc27a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t625;
    *(uint8_t*)0x2bb11267f88dc272 = t625;

    // 0x2bb11267f88dc27c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t626;
    *(uint8_t*)0x2bb11267f88dc272 = t626;

    // 0x2bb11267f88dc27e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t627;
    *(uint8_t*)0x2bb11267f88dc272 = t627;

    // 0x2bb11267f88dc280: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t628;
    *(uint8_t*)0x2bb11267f88dc272 = t628;

    // 0x2bb11267f88dc282: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t629;
    *(uint8_t*)0x2bb11267f88dc272 = t629;

    // 0x2bb11267f88dc284: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t630;
    *(uint8_t*)0x2bb11267f88dc272 = t630;

    // 0x2bb11267f88dc286: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t631;
    *(uint8_t*)0x2bb11267f88dc272 = t631;

    // 0x2bb11267f88dc288: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t632;
    *(uint8_t*)0x2bb11267f88dc272 = t632;

    // 0x2bb11267f88dc28a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t633;
    *(uint8_t*)0x2bb11267f88dc272 = t633;

    // 0x2bb11267f88dc28c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t634;
    *(uint8_t*)0x2bb11267f88dc272 = t634;

    // 0x2bb11267f88dc28e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t635;
    *(uint8_t*)0x2bb11267f88dc272 = t635;

    // 0x2bb11267f88dc290: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t636;
    *(uint8_t*)0x2bb11267f88dc272 = t636;

    // 0x2bb11267f88dc292: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t637;
    *(uint8_t*)0x2bb11267f88dc272 = t637;

    // 0x2bb11267f88dc294: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t638;
    *(uint8_t*)0x2bb11267f88dc272 = t638;

    // 0x2bb11267f88dc296: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t639;
    *(uint8_t*)0x2bb11267f88dc272 = t639;

    // 0x2bb11267f88dc298: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t640;
    *(uint8_t*)0x2bb11267f88dc272 = t640;

    // 0x2bb11267f88dc29a: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t641;
    *(uint8_t*)0x2bb11267f88dc272 = t641;

    // 0x2bb11267f88dc29c: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t642;
    *(uint8_t*)0x2bb11267f88dc272 = t642;

    // 0x2bb11267f88dc29e: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t643;
    *(uint8_t*)0x2bb11267f88dc272 = t643;

    // 0x2bb11267f88dc2a0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t644;
    *(uint8_t*)0x2bb11267f88dc272 = t644;

    // 0x2bb11267f88dc2a2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t645;
    *(uint8_t*)0x2bb11267f88dc272 = t645;

    // 0x2bb11267f88dc2a4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t646;
    *(uint8_t*)0x2bb11267f88dc272 = t646;

    // 0x2bb11267f88dc2a6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t647;
    *(uint8_t*)0x2bb11267f88dc272 = t647;

    // 0x2bb11267f88dc2a8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t648;
    *(uint8_t*)0x2bb11267f88dc272 = t648;

    // 0x2bb11267f88dc2aa: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t649;
    *(uint8_t*)0x2bb11267f88dc272 = t649;

    // 0x2bb11267f88dc2ac: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t650;
    *(uint8_t*)0x2bb11267f88dc272 = t650;

    // 0x2bb11267f88dc2ae: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t651;
    *(uint8_t*)0x2bb11267f88dc272 = t651;

    // 0x2bb11267f88dc2b0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t652;
    *(uint8_t*)0x2bb11267f88dc272 = t652;

    // 0x2bb11267f88dc2b2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t653;
    *(uint8_t*)0x2bb11267f88dc272 = t653;

    // 0x2bb11267f88dc2b4: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t654;
    *(uint8_t*)0x2bb11267f88dc272 = t654;

    // 0x2bb11267f88dc2b6: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t655;
    *(uint8_t*)0x2bb11267f88dc272 = t655;

    // 0x2bb11267f88dc2b8: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t656;
    *(uint8_t*)0x2bb11267f88dc272 = t656;

    // 0x2bb11267f88dc2ba: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t657;
    *(uint8_t*)0x2bb11267f88dc272 = t657;

    // 0x2bb11267f88dc2bc: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t658;
    *(uint8_t*)0x2bb11267f88dc272 = t658;

    // 0x2bb11267f88dc2be: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t659;
    *(uint8_t*)0x2bb11267f88dc272 = t659;

    // 0x2bb11267f88dc2c0: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t660;
    *(uint8_t*)0x2bb11267f88dc272 = t660;

    // 0x2bb11267f88dc2c2: add byte ptr [rax], al
    *(uint8_t*)0x2bb11267f88dc272 = t661;
    *(uint8_t*)0x2bb11267f88dc272 = t661;
```
