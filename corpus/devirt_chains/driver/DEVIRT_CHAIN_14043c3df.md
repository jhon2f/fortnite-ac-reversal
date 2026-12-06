# Devirtualized pseudocode — chain driver_14043c3df

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043c3df` |
| seed | `0xc7ed450e0c472835` |
| insns_emulated | `3549` |
| expected_insns | `905` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8c0626d6462bf9a4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 871 |
| raw mem_writes | 6128 |
| stmts after lifting | 1919 |
| constant-only writes before fold | 1066 |
| constant-only writes after fold  | 1066 |
| byte-stores coalesced | 90 |
| stmts killed by DCE | 560 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.49 |

## Final register state (meta.final_regs)

```
   rax = 0x8c0626d6462be578
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x8c0626d6462bf9a6
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2055), 0x0)
    t2 = (v2943 + v2935)
    t3 = (v3042 - v2931)
    t4 = (v3057 + v3035)
    t5 = (v3065 - v2968)
    t6 = (v3073 - v2995)
    t7 = (v3089 + v3081)
    t8 = -(v3099)
    t9 = (v3140 + v3099)
   t10 = (v3156 + v3164)
   t11 = concat(extract<63:8>(v2055), 0x1)
   t12 = (v3993 - v3989)
   t13 = (v4390 - v4003)
   t14 = (v4398 + v4003)
   t15 = (v4422 + v4414)
   t16 = (v4424 + v4474)
   t17 = (v4955 ^ v4953)
   t18 = (v4957 * v4953)
   t19 = (v4968 >> 0x3c)
   t20 = (v4977 >> 0x20)
   t21 = (v4979 >> (zext<64>(extract<7:0>(v4970)) & 0x3f))
   t22 = (v4986 ^ v4964)
   t23 = (v5011 * v4953)
   t24 = (v5024 ^ v5022)
   t25 = (v5026 * v5022)
   t26 = (v5037 >> 0x3c)
   t27 = (v5046 >> 0x20)
   t28 = (v5048 >> (zext<64>(extract<7:0>(v5039)) & 0x3f))
   t29 = (v5055 ^ v5033)
   t30 = (v5062 * v5022)
   t31 = (v5069 ^ v5018)
   t32 = (v5080 ^ v5073)
   t33 = (v5091 ^ v5089)
   t34 = (v5093 * v5089)
   t35 = (v5104 >> 0x3c)
   t36 = (v5113 >> 0x20)
   t37 = (v5115 >> (zext<64>(extract<7:0>(v5106)) & 0x3f))
   t38 = (v5122 ^ v5100)
   t39 = (v5129 * v5089)
   t40 = (v5136 ^ v5018)
   t41 = (v5149 ^ v5147)
   t42 = (v5151 * v5147)
   t43 = (v5162 >> 0x3c)
   t44 = (v5171 >> 0x20)
   t45 = (v5173 >> (zext<64>(extract<7:0>(v5164)) & 0x3f))
   t46 = (v5187 ^ v5140)
   t47 = (v5189 | v5082)
   t48 = (v5180 ^ v5158)
   t49 = (v5203 * v5147)
   t50 = (v5210 ^ v5018)
   t51 = (v5221 ^ v5214)
   t52 = (v5223 | v5196)
   t53 = concat(0x0, ((v5284 == 1) ? 0x1 : 0x0))
   t54 = (v5292 ^ v5290)
   t55 = (v5294 * v5290)
   t56 = (v5305 >> 0x3c)
   t57 = (v5314 >> 0x20)
   t58 = (v5316 >> (zext<64>(extract<7:0>(v5307)) & 0x3f))
   t59 = zext<?>(v5330)
   t60 = (v5323 ^ v5301)
   t61 = (v5349 * v5290)
   t62 = (v5356 ^ v5018)
   t63 = (v5386 - v5378)
   t64 = (v5396 + v5388)
   t65 = (v5398 * v5331)
   t66 = (v5406 + v5378)
   t67 = (v5616 - v5410)
   t68 = (v5828 - v5410)
   t69 = (v5830 - v5639)
   t70 = (v5846 + v5838)
   t71 = (v5858 ^ v5856)
   t72 = (v5860 * v5856)
   t73 = (v5871 >> 0x3c)
   t74 = (v5880 >> 0x20)
   t75 = (v5882 >> (zext<64>(extract<7:0>(v5873)) & 0x3f))
   t76 = (v5889 ^ v5867)
   t77 = (v5905 ^ v5903)
   t78 = (v5907 * v5903)
   t79 = (v5918 >> 0x3c)
   t80 = (v5927 >> 0x20)
   t81 = (v5929 >> (zext<64>(extract<7:0>(v5920)) & 0x3f))
   t82 = (v5896 * v5856)
   t83 = (v5936 ^ v5914)
   t84 = (v5947 * v5903)
   t85 = (v5954 ^ v5943)
   t86 = (v5967 ^ v5965)
   t87 = (v5969 * v5965)
   t88 = (v5980 >> 0x3c)
   t89 = (v5989 >> 0x20)
   t90 = (v5991 >> (zext<64>(extract<7:0>(v5982)) & 0x3f))
   t91 = (v6005 ^ v5958)
   t92 = (v5998 ^ v5976)
   t93 = (v6014 * v5965)
   t94 = (v6021 ^ v5943)
   t95 = (v6032 ^ v6025)
   t96 = (v6034 | v6007)
   t97 = (v6050 ^ v6048)
   t98 = (v6052 * v6048)
   t99 = (v6063 >> 0x3c)
  t100 = (v6072 >> 0x20)
  t101 = (v6074 >> (zext<64>(extract<7:0>(v6065)) & 0x3f))
  t102 = (v6081 ^ v6059)
  t103 = (v6088 * v6048)
  t104 = (v6095 ^ v5943)
  t105 = (v6106 ^ v6099)
  t106 = (v6132 + v5410)
  t107 = (v6142 - v6134)
  t108 = (v6108 | v6041)
  t109 = concat(0x0, ((v6181 == 1) ? 0x1 : 0x0))
  t110 = (v4754 ^ v6185)
  t111 = (v6187 * v6185)
  t112 = (v6198 >> 0x3c)
  t113 = (v6207 >> 0x20)
  t114 = (v6209 >> (zext<64>(extract<7:0>(v6200)) & 0x3f))
  t115 = zext<?>(v6223)
  t116 = (v6216 ^ v6194)
  t117 = (v6231 * v6185)
  t118 = (v6238 ^ v5943)
  t119 = (v6242 - v5410)
  t120 = (v6249 - v5639)
  t121 = (v6265 - v6165)
  t122 = (v6281 + v6273)
  t123 = (v6134 + v4715)
  t124 = (v6291 + v6165)
  t125 = (v6307 + v6299)
  t126 = (v6283 * v6224)
  t127 = (v6309 + v6317)
  t128 = (v6380 | v5240)
  t129 = (v6389 * v6382)
  t130 = -(v6397)
  t131 = (v6421 - v6397)
  t132 = (v6397 + v6417)
  t133 = (v6423 - v6417)
  t134 = (v6417 + v6393)
  t135 = (v6391 - v6447)
  t136 = (v6471 + v6499)
  t137 = (v6511 - v6499)
  t138 = (v6513 * v6224)
  t139 = (v6521 + v6503)
  t140 = (v6559 - v6561)
  t141 = (v6563 * v6382)
  t142 = (v6575 - v6561)
  t143 = (v6571 + v6561)
  t144 = (v6577 - v6571)
  t145 = (v6604 | v6224)
  t146 = (v6606 | v6597)
  t147 = (v6587 * v6613)
  t148 = (v6620 + v6585)
  t149 = (v6656 & v6666)
  t150 = (v6645 >> 0x25)
  t151 = zext<?>(v6700)
  t152 = zext<?>(v6716)
  t153 = zext<?>(v6740)
  t154 = (v6741 << 0x25)
  t155 = (v6763 - v6756)
  t156 = (v6765 * v6382)
  t157 = (v6777 - v6756)
  t158 = (v6779 - v6773)
  t159 = (v6787 * v6613)
  t160 = (v6795 + v6773)
  t161 = (v6799 + v6756)
  t162 = (v6858 * v6866)
  t163 = (v6850 + v6868)
  t164 = (v6846 + v6868)
  t165 = (v6874 - v6868)
  t166 = -(v6890)
  t167 = (v6882 + v6914)
  t168 = (v6898 - v6914)
  t169 = (v6906 - v6914)
  t170 = (v6918 + v6944)
  t171 = (v6934 - v6944)
  t172 = (v6956 * v6224)
  t173 = (v6964 + v6948)
  t174 = (v7008 * v6382)
  t175 = (v7022 - v7016)
  t176 = (v7030 * v6613)
  t177 = (v7038 + v7016)
  t178 = (v5821 - v7069)
  t179 = (v7079 + v7071)
  t180 = (v7069 + v4715)
  t181 = (v7099 + v7097)
  t182 = (v7172 * v6866)
  t183 = (v7162 - v7180)
  t184 = (v7192 + v7184)
  t185 = (v7184 - v7202)
  t186 = (v7214 + v7206)
  t187 = (v7236 + v7228)
  t188 = (v7228 - v7246)
  t189 = (v7258 + v7250)
  t190 = (v7260 * v6224)
  t191 = (v7280 + v7180)
  t192 = (v7288 + v7202)
  t193 = (v7304 + v7246)
  t194 = (v7312 + v7268)
  t195 = (v7328 + v7320)
  t196 = (v7330 + v6321)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v2947)
  t282 = extract<55:48>(v2947)
  t283 = extract<47:40>(v2947)
  t284 = extract<39:32>(v2947)
  t285 = extract<31:24>(v2947)
  t286 = extract<23:16>(v2947)
  t287 = extract<15:8>(v2947)
  t288 = extract<63:56>(v3179)
  t289 = extract<55:48>(v3179)
  t290 = extract<47:40>(v3179)
  t291 = extract<39:32>(v3179)
  t292 = extract<31:24>(v3179)
  t293 = extract<23:16>(v3179)
  t294 = extract<15:8>(v3179)
  t295 = extract<63:56>(v4728)
  t296 = extract<55:48>(v4728)
  t297 = extract<47:40>(v4728)
  t298 = extract<39:32>(v4728)
  t299 = extract<31:24>(v4728)
  t300 = extract<23:16>(v4728)
  t301 = extract<15:8>(v4728)
  t302 = extract<63:56>(v4741)
  t303 = extract<55:48>(v4741)
  t304 = extract<47:40>(v4741)
  t305 = extract<39:32>(v4741)
  t306 = extract<31:24>(v4741)
  t307 = extract<23:16>(v4741)
  t308 = extract<15:8>(v4741)
  t309 = extract<63:56>(v4756)
  t310 = extract<55:48>(v4756)
  t311 = extract<47:40>(v4756)
  t312 = extract<39:32>(v4756)
  t313 = extract<31:24>(v4756)
  t314 = extract<23:16>(v4756)
  t315 = extract<15:8>(v4756)
  t316 = extract<63:56>(v4769)
  t317 = extract<55:48>(v4769)
  t318 = extract<47:40>(v4769)
  t319 = extract<39:32>(v4769)
  t320 = extract<31:24>(v4769)
  t321 = extract<23:16>(v4769)
  t322 = extract<15:8>(v4769)
  t323 = extract<63:56>(v4782)
  t324 = extract<55:48>(v4782)
  t325 = extract<47:40>(v4782)
  t326 = extract<39:32>(v4782)
  t327 = extract<31:24>(v4782)
  t328 = extract<23:16>(v4782)
  t329 = extract<15:8>(v4782)
  t330 = extract<63:56>(v4795)
  t331 = extract<55:48>(v4795)
  t332 = extract<47:40>(v4795)
  t333 = extract<39:32>(v4795)
  t334 = extract<31:24>(v4795)
  t335 = extract<23:16>(v4795)
  t336 = extract<15:8>(v4795)
  t337 = extract<63:56>(v4808)
  t338 = extract<55:48>(v4808)
  t339 = extract<47:40>(v4808)
  t340 = extract<39:32>(v4808)
  t341 = extract<31:24>(v4808)
  t342 = extract<23:16>(v4808)
  t343 = extract<15:8>(v4808)
  t344 = (extract<31:0>(v5288) & 0x1)
  t345 = extract<63:56>(v5331)
  t346 = extract<55:48>(v5331)
  t347 = extract<47:40>(v5331)
  t348 = extract<39:32>(v5331)
  t349 = extract<31:24>(v5330)
  t350 = extract<23:16>(v5330)
  t351 = extract<15:8>(v5330)
  t352 = extract<63:56>(v5360)
  t353 = extract<55:48>(v5360)
  t354 = extract<47:40>(v5360)
  t355 = extract<39:32>(v5360)
  t356 = extract<31:24>(v5360)
  t357 = extract<23:16>(v5360)
  t358 = extract<15:8>(v5360)
  t359 = extract<63:56>(v4478)
  t360 = extract<55:48>(v4478)
  t361 = extract<47:40>(v4478)
  t362 = extract<39:32>(v4478)
  t363 = extract<31:24>(v4478)
  t364 = extract<23:16>(v4478)
  t365 = extract<15:8>(v4478)
  t366 = (extract<31:0>(v6183) & 0x1)
  t367 = extract<63:56>(v6321)
  t368 = extract<55:48>(v6321)
  t369 = extract<47:40>(v6321)
  t370 = extract<39:32>(v6321)
  t371 = extract<31:24>(v6321)
  t372 = extract<23:16>(v6321)
  t373 = extract<15:8>(v6321)
  t374 = extract<63:56>(v6329)
  t375 = extract<55:48>(v6329)
  t376 = extract<47:40>(v6329)
  t377 = extract<39:32>(v6329)
  t378 = extract<31:24>(v6329)
  t379 = extract<23:16>(v6329)
  t380 = extract<15:8>(v6329)
  t381 = extract<63:56>(v6525)
  t382 = extract<55:48>(v6525)
  t383 = extract<47:40>(v6525)
  t384 = extract<39:32>(v6525)
  t385 = extract<31:24>(v6525)
  t386 = extract<23:16>(v6525)
  t387 = extract<15:8>(v6525)
  t388 = extract<63:56>(v6624)
  t389 = extract<55:48>(v6624)
  t390 = extract<47:40>(v6624)
  t391 = extract<39:32>(v6624)
  t392 = extract<31:24>(v6624)
  t393 = extract<23:16>(v6624)
  t394 = extract<15:8>(v6624)
  t395 = extract<31:0>(v6691)
  t396 = (extract<31:0>(v6691) + zext<?>(v6710))
  t397 = (v6716 - (v6700 + zext<?>(v6734)))
  t398 = extract<63:56>(v6807)
  t399 = extract<55:48>(v6807)
  t400 = extract<47:40>(v6807)
  t401 = extract<39:32>(v6807)
  t402 = extract<31:24>(v6807)
  t403 = extract<23:16>(v6807)
  t404 = extract<15:8>(v6807)
  t405 = extract<63:56>(v6968)
  t406 = extract<55:48>(v6968)
  t407 = extract<47:40>(v6968)
  t408 = extract<39:32>(v6968)
  t409 = extract<31:24>(v6968)
  t410 = extract<23:16>(v6968)
  t411 = extract<15:8>(v6968)
  t412 = extract<63:56>(v7050)
  t413 = extract<55:48>(v7050)
  t414 = extract<47:40>(v7050)
  t415 = extract<39:32>(v7050)
  t416 = extract<31:24>(v7050)
  t417 = extract<23:16>(v7050)
  t418 = extract<15:8>(v7050)
  t419 = extract<63:56>(v7115)
  t420 = extract<55:48>(v7115)
  t421 = extract<47:40>(v7115)
  t422 = extract<39:32>(v7115)
  t423 = extract<31:24>(v7115)
  t424 = extract<23:16>(v7115)
  t425 = extract<15:8>(v7115)
  t426 = extract<7:0>(v7406)
  t427 = (0x2 * extract<7:0>(v7406))
  t428 = (0x3 * extract<7:0>(v7406))
  t429 = (0x4 * extract<7:0>(v7406))
  t430 = (0x5 * extract<7:0>(v7406))
  t431 = (0x6 * extract<7:0>(v7406))
  t432 = (0x7 * extract<7:0>(v7406))
  t433 = (0x8 * extract<7:0>(v7406))
  t434 = (0x9 * extract<7:0>(v7406))
  t435 = (0xa * extract<7:0>(v7406))
  t436 = (0xb * extract<7:0>(v7406))
  t437 = (0xc * extract<7:0>(v7406))
  t438 = (0xd * extract<7:0>(v7406))
  t439 = (0xe * extract<7:0>(v7406))
  t440 = (0xf * extract<7:0>(v7406))
  t441 = (0x10 * extract<7:0>(v7406))
  t442 = (0x11 * extract<7:0>(v7406))
  t443 = (0x12 * extract<7:0>(v7406))
  t444 = (0x13 * extract<7:0>(v7406))
  t445 = (0x14 * extract<7:0>(v7406))
  t446 = (0x15 * extract<7:0>(v7406))
  t447 = (0x16 * extract<7:0>(v7406))
  t448 = (0x17 * extract<7:0>(v7406))
  t449 = (0x18 * extract<7:0>(v7406))
  t450 = (0x19 * extract<7:0>(v7406))
  t451 = (0x1a * extract<7:0>(v7406))
  t452 = (0x1b * extract<7:0>(v7406))
  t453 = (0x1c * extract<7:0>(v7406))
  t454 = (0x1d * extract<7:0>(v7406))
  t455 = (0x1e * extract<7:0>(v7406))
  t456 = (0x1f * extract<7:0>(v7406))
  t457 = (0x20 * extract<7:0>(v7406))
  t458 = (0x21 * extract<7:0>(v7406))
  t459 = (0x22 * extract<7:0>(v7406))
  t460 = (0x23 * extract<7:0>(v7406))
  t461 = (0x24 * extract<7:0>(v7406))
  t462 = (0x25 * extract<7:0>(v7406))
  t463 = (0x26 * extract<7:0>(v7406))
  t464 = (0x27 * extract<7:0>(v7406))
  t465 = (0x28 * extract<7:0>(v7406))
  t466 = (0x29 * extract<7:0>(v7406))
  t467 = (0x2a * extract<7:0>(v7406))
  t468 = (0x2b * extract<7:0>(v7406))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14267f66a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fc63fe: mov rbp, rsp
    rbp = v2770;

    // 0x140fc6408: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x140fc6410: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140fc6432: setb r15b
    r15 = t1;

    // 0x140fc6449: mov r9, rsi
    r9 = v2834;

    // 0x140fc6453: mov rsi, rcx
    rsi = v2838;

    // 0x140fc6459: mov rdx, rsi
    rdx = v2842;

    // 0x140fc646c: imul rdi, r9
    rdi = v2862;

    // 0x140fc6470: mov r10, r9
    r10 = v2836;

    // 0x140fc6491: mov rdi, r8
    rdi = v2792;

    // 0x140fc64a1: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x140fc64a6: mov r14, r12
    r14 = v2673;

    // 0x140fc64a9: add rax, r9
    rax = t2;

    // 0x140fc64cd: mov rsi, rdx
    rsi = v2985;

    // 0x140fc64d0: imul rsi, r10
    rsi = v2993;

    // 0x140fc64d4: mov r12, r10
    r12 = v2874;

    // 0x140fc64ef: mov rbx, r10
    rbx = v3029;

    // 0x140fc64ff: mov r10, qword ptr [r14 + 0x120]
    r10 = v2057;

    // 0x140fc6506: mov rax, r14
    rax = v2945;

    // 0x140fc6510: sub r10, rdi
    r10 = t3;

    // 0x140fc6513: add r10, r8
    r10 = t4;

    // 0x140fc6516: sub r10, r13
    r10 = t5;

    // 0x140fc6519: sub r10, rsi
    r10 = t6;

    // 0x140fc6526: add r8, r10
    r8 = t7;

    // 0x140fc6529: imul r8, rbx
    r8 = v3091;

    // 0x140fc652d: mov r14, rbx
    r14 = v3031;

    // 0x140fc654b: sub rdx, r8
    rdx = t8;

    // 0x140fc654e: add r13, r8
    r13 = t9;

    // 0x140fc6551: imul rdx, rbx
    rdx = v3148;

    // 0x140fc6559: add r13, rdx
    r13 = t10;

    // 0x140fc656d: mov r13, rax
    r13 = v3044;

    // 0x140fc6574: mov rdx, qword ptr [rax + 0xa8]
    rdx = v2315;

    // 0x140fc6592: or r15b, r14b
    r15 = t11;

    // 0x140fc6599: imul rdi, rax
    rdi = v3240;

    // 0x140fc65f0: imul rsi, r12
    rsi = v3360;

    // 0x140fc6614: imul rcx, r14
    rcx = v3399;

    // 0x140fc663e: mov r10, rsi
    r10 = v3454;

    // 0x140fc6641: imul r8, rbx
    r8 = v3438;

    // 0x140fc6645: mov rdi, qword ptr [r13 + 0xf0]
    rdi = v2406;

    // 0x140fc664c: mov rsi, rdi
    rsi = v3468;

    // 0x140fc665d: mov rax, rsi
    rax = v3472;

    // 0x140fc6663: mov rcx, rax
    rcx = v3483;

    // 0x140fc6698: add rax, rcx
    rax = v3488;

    // 0x140fc66cb: mov rcx, rax
    rcx = v3562;

    // 0x140fc66d6: mov r14, rax
    r14 = v3562;

    // 0x140fc670d: mov r10, rax
    r10 = v3562;

    // 0x140fc676a: mov r8, rax
    r8 = v3918;

    // 0x140fc6778: mov rax, rdi
    rax = v3468;

    // 0x140fc67a8: add rcx, rsi
    rcx = v3960;

    // 0x140fc67af: imul rdi, qword ptr [rbp - 8]
    rdi = v3987;

    // 0x140fc67b4: mov r12, qword ptr [rbp - 0x48]
    r12 = v2947;

    // 0x140fc67b8: sub r12, rdi
    r12 = t12;

    // 0x140fc67bb: imul r12, qword ptr [rbp - 0x10]
    r12 = v3995;

    // 0x140fc67e5: mov r14, rcx
    r14 = v3979;

    // 0x140fc67ec: mov r11, rcx
    r11 = v3979;

    // 0x140fc682f: mov r13, rcx
    r13 = v3979;

    // 0x140fc68ab: sub r9, r12
    r9 = t13;

    // 0x140fc68ae: add rdi, r12
    rdi = t14;

    // 0x140fc68bb: add rax, rdi
    rax = t15;

    // 0x140fc68c8: mov r13, qword ptr [rbp - 0x58]
    r13 = v3468;

    // 0x140fc68cc: mov rdi, r13
    rdi = v4434;

    // 0x140fc68cf: xor rdi, rdx
    rdi = v4432;

    // 0x140fc68d6: mov rcx, rdi
    rcx = v4445;

    // 0x140fc68dd: mov rsi, rdi
    rsi = v4445;

    // 0x140fc68e7: imul r9, qword ptr [rbp - 0x40]
    r9 = v4406;

    // 0x140fc68ec: add rax, r9
    rax = t16;

    // 0x140fc6900: mov r8, r13
    r8 = v4434;

    // 0x140fc6903: xor r8, rdx
    r8 = v4497;

    // 0x140fc690a: mov rcx, r8
    rcx = v4508;

    // 0x140fc6911: mov rdi, r8
    rdi = v4508;

    // 0x140fc692f: mov r10, r13
    r10 = v4434;

    // 0x140fc6932: xor r10, r9
    r10 = v4555;

    // 0x140fc6939: mov rcx, r10
    rcx = v4566;

    // 0x140fc6940: mov r8, r10
    r8 = v4566;

    // 0x140fc696b: mov r9, r13
    r9 = v4434;

    // 0x140fc696e: xor r9, rsi
    r9 = v4623;

    // 0x140fc6975: mov rcx, r9
    rcx = v4634;

    // 0x140fc697c: mov r10, r9
    r10 = v4634;

    // 0x140fc69b0: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3044;

    // 0x140fc69b4: mov rsi, qword ptr [rcx]
    rsi = v2710;

    // 0x140fc69bb: mov rsi, qword ptr [rcx + 8]
    rsi = v2048;

    // 0x140fc69c3: mov rsi, qword ptr [rcx + 0x30]
    rsi = v2050;

    // 0x140fc69ce: mov rbx, qword ptr [rcx + 0x88]
    rbx = v2058;

    // 0x140fc69d5: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x140fc69e3: mov rsi, qword ptr [rcx + 0xf8]
    rsi = v2053;

    // 0x140fc69f1: mov rsi, qword ptr [rcx + 0x100]
    rsi = v2055;

    // 0x140fc69ff: mov rsi, qword ptr [rcx + 0x150]
    rsi = v2403;

    // 0x140fc6a0a: mov rsi, qword ptr [rcx + 0x170]
    rsi = v2049;

    // 0x140fc6a22: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2884;

    // 0x140fc6a38: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3179;

    // 0x140fc6a52: mov r9, r13
    r9 = v4434;

    // 0x140fc6a55: xor r9, rsi
    r9 = v4857;

    // 0x140fc6a5c: mov rcx, r9
    rcx = v4868;

    // 0x140fc6a63: mov r11, r9
    r11 = v4868;

    // 0x140fc6a77: mov r10, qword ptr [rbp - 0x68]
    r10 = v3302;

    // 0x140fc6a7b: mov r14, qword ptr [rbp - 0x20]
    r14 = v3272;

    // 0x140fc6aa0: mov r10, rsi
    r10 = v4949;

    // 0x140fc6aad: mov r9, rbx
    r9 = v4754;

    // 0x140fc6ab0: xor r9, rsi
    r9 = t17;

    // 0x140fc6ab3: imul r9, rsi
    r9 = t18;

    // 0x140fc6ab7: mov rcx, r9
    rcx = v4964;

    // 0x140fc6aba: shr rcx, 0x3c
    rcx = t19;

    // 0x140fc6abe: mov rdi, r9
    rdi = v4964;

    // 0x140fc6ac1: shr rdi, 0x20
    rdi = t20;

    // 0x140fc6ac5: shr rdi, cl
    rdi = t21;

    // 0x140fc6ad2: xor rdi, r9
    rdi = t22;

    // 0x140fc6ad5: imul rdi, rsi
    rdi = t23;

    // 0x140fc6ae3: mov r8, rbx
    r8 = v4754;

    // 0x140fc6ae6: xor r8, rsi
    r8 = t24;

    // 0x140fc6ae9: imul r8, rsi
    r8 = t25;

    // 0x140fc6aed: mov rcx, r8
    rcx = v5033;

    // 0x140fc6af0: shr rcx, 0x3c
    rcx = t26;

    // 0x140fc6af4: mov r9, r8
    r9 = v5033;

    // 0x140fc6af7: shr r9, 0x20
    r9 = t27;

    // 0x140fc6afb: shr r9, cl
    r9 = t28;

    // 0x140fc6afe: xor r9, r8
    r9 = t29;

    // 0x140fc6b01: imul r9, rsi
    r9 = t30;

    // 0x140fc6b05: xor r9, rdi
    r9 = t31;

    // 0x140fc6b12: xor rsi, r9
    rsi = t32;

    // 0x140fc6b1f: mov r11, rbx
    r11 = v4754;

    // 0x140fc6b22: xor r11, r9
    r11 = t33;

    // 0x140fc6b25: imul r11, r9
    r11 = t34;

    // 0x140fc6b29: mov rcx, r11
    rcx = v5100;

    // 0x140fc6b2c: shr rcx, 0x3c
    rcx = t35;

    // 0x140fc6b30: mov r8, r11
    r8 = v5100;

    // 0x140fc6b33: shr r8, 0x20
    r8 = t36;

    // 0x140fc6b37: shr r8, cl
    r8 = t37;

    // 0x140fc6b3a: xor r8, r11
    r8 = t38;

    // 0x140fc6b3d: imul r8, r9
    r8 = t39;

    // 0x140fc6b41: xor r8, rdi
    r8 = t40;

    // 0x140fc6b4e: mov r11, rbx
    r11 = v4754;

    // 0x140fc6b51: xor r11, r9
    r11 = t41;

    // 0x140fc6b54: imul r11, r9
    r11 = t42;

    // 0x140fc6b58: mov rcx, r11
    rcx = v5158;

    // 0x140fc6b5b: shr rcx, 0x3c
    rcx = t43;

    // 0x140fc6b5f: mov r14, r11
    r14 = v5158;

    // 0x140fc6b62: shr r14, 0x20
    r14 = t44;

    // 0x140fc6b66: shr r14, cl
    r14 = t45;

    // 0x140fc6b73: xor rcx, r8
    rcx = t46;

    // 0x140fc6b76: or rcx, rsi
    rcx = t47;

    // 0x140fc6b79: xor r14, r11
    r14 = t48;

    // 0x140fc6b7c: imul r14, r9
    r14 = t49;

    // 0x140fc6b80: xor r14, rdi
    r14 = t50;

    // 0x140fc6b8d: xor r8, r14
    r8 = t51;

    // 0x140fc6b94: mov r10, qword ptr [rbp - 0x50]
    r10 = v2794;

    // 0x140fc6b9b: mov r11, qword ptr [rbp - 8]
    r11 = v2874;

    // 0x140fc6bb0: sub rsi, rdx
    rsi = v5258;

    // 0x140fc6bb3: imul rsi, r9
    rsi = v5260;

    // 0x140fc6bba: or r8, rcx
    r8 = t52;

    // 0x140fc6bbd: sete r9b
    r9 = t53;

    // 0x140fc6bc1: mov r14, r9
    r14 = v5286;

    // 0x140fc6bce: mov r9, rbx
    r9 = v4754;

    // 0x140fc6bd1: xor r9, r8
    r9 = t54;

    // 0x140fc6bd4: imul r9, r8
    r9 = t55;

    // 0x140fc6bd8: mov rcx, r9
    rcx = v5301;

    // 0x140fc6bdb: shr rcx, 0x3c
    rcx = t56;

    // 0x140fc6bdf: mov r15, r9
    r15 = v5301;

    // 0x140fc6be2: shr r15, 0x20
    r15 = t57;

    // 0x140fc6be6: shr r15, cl
    r15 = t58;

    // 0x140fc6be9: and r14d, r11d
    r14 = t59;

    // 0x140fc6bf0: xor r15, r9
    r15 = t60;

    // 0x140fc6bf3: imul r15, r8
    r15 = t61;

    // 0x140fc6bf7: xor r15, rdi
    r15 = t62;

    // 0x140fc6c01: add rsi, rdx
    rsi = v5268;

    // 0x140fc6c04: mov rcx, r15
    rcx = v5360;

    // 0x140fc6c07: sub rcx, rsi
    rcx = t63;

    // 0x140fc6c14: add r12, rcx
    r12 = t64;

    // 0x140fc6c17: imul r12, r14
    r12 = t65;

    // 0x140fc6c1b: add r12, rsi
    r12 = t66;

    // 0x140fc6c28: mov r14, r13
    r14 = v4434;

    // 0x140fc6c2b: mov rdx, r13
    rdx = v4434;

    // 0x140fc6c2e: xor rdx, rdi
    rdx = v5418;

    // 0x140fc6c35: mov rcx, rdx
    rcx = v5431;

    // 0x140fc6c3c: mov rsi, rdx
    rsi = v5431;

    // 0x140fc6c53: mov r9, r13
    r9 = v4434;

    // 0x140fc6c56: xor r9, r8
    r9 = v5467;

    // 0x140fc6c5d: mov rcx, r9
    rcx = v5478;

    // 0x140fc6c64: mov rdx, r9
    rdx = v5478;

    // 0x140fc6c86: mov r8, r13
    r8 = v4434;

    // 0x140fc6c89: xor r8, rdi
    r8 = v5529;

    // 0x140fc6c90: mov rcx, r8
    rcx = v5540;

    // 0x140fc6c97: mov r9, r8
    r9 = v5540;

    // 0x140fc6cc8: mov r10, qword ptr [rbp - 0x10]
    r10 = v3103;

    // 0x140fc6cd9: sub r13, r12
    r13 = t67;

    // 0x140fc6ce4: imul r13, rdi
    r13 = v5618;

    // 0x140fc6cf9: mov r8, r14
    r8 = v5420;

    // 0x140fc6cfc: mov r11, r14
    r11 = v5420;

    // 0x140fc6cff: xor r8, rdi
    r8 = v5652;

    // 0x140fc6d06: mov rcx, r8
    rcx = v5665;

    // 0x140fc6d0d: mov r9, r8
    r9 = v5665;

    // 0x140fc6d21: mov r14, qword ptr [rbp - 0x18]
    r14 = v3490;

    // 0x140fc6d51: mov r8, rcx
    r8 = v5750;

    // 0x140fc6d62: mov rsi, r11
    rsi = v5656;

    // 0x140fc6d65: xor rsi, rax
    rsi = v5770;

    // 0x140fc6d6c: mov rcx, rsi
    rcx = v5781;

    // 0x140fc6d73: mov r15, rsi
    r15 = v5781;

    // 0x140fc6d87: mov rax, r15
    rax = v5821;

    // 0x140fc6d8a: sub rax, r12
    rax = t68;

    // 0x140fc6d8d: sub rax, r13
    rax = t69;

    // 0x140fc6d9a: add r11, rax
    r11 = t70;

    // 0x140fc6da7: mov rdx, rbx
    rdx = v4754;

    // 0x140fc6daa: xor rdx, rax
    rdx = t71;

    // 0x140fc6dad: imul rdx, rax
    rdx = t72;

    // 0x140fc6db1: mov rcx, rdx
    rcx = v5867;

    // 0x140fc6db4: shr rcx, 0x3c
    rcx = t73;

    // 0x140fc6db8: mov rdi, rdx
    rdi = v5867;

    // 0x140fc6dbb: shr rdi, 0x20
    rdi = t74;

    // 0x140fc6dbf: shr rdi, cl
    rdi = t75;

    // 0x140fc6dc2: xor rdi, rdx
    rdi = t76;

    // 0x140fc6dcf: mov r14, rbx
    r14 = v4754;

    // 0x140fc6dd2: xor r14, rsi
    r14 = t77;

    // 0x140fc6dd5: imul r14, rsi
    r14 = t78;

    // 0x140fc6dd9: mov rcx, r14
    rcx = v5914;

    // 0x140fc6ddc: shr rcx, 0x3c
    rcx = t79;

    // 0x140fc6de0: mov rdx, r14
    rdx = v5914;

    // 0x140fc6de3: shr rdx, 0x20
    rdx = t80;

    // 0x140fc6de7: shr rdx, cl
    rdx = t81;

    // 0x140fc6dea: imul rdi, rax
    rdi = t82;

    // 0x140fc6dee: xor rdx, r14
    rdx = t83;

    // 0x140fc6df1: imul rdx, rsi
    rdx = t84;

    // 0x140fc6df5: xor rdx, rdi
    rdx = t85;

    // 0x140fc6e02: mov rsi, rbx
    rsi = v4754;

    // 0x140fc6e05: xor rsi, rax
    rsi = t86;

    // 0x140fc6e08: imul rsi, rax
    rsi = t87;

    // 0x140fc6e0c: mov rcx, rsi
    rcx = v5976;

    // 0x140fc6e0f: shr rcx, 0x3c
    rcx = t88;

    // 0x140fc6e13: mov r14, rsi
    r14 = v5976;

    // 0x140fc6e16: shr r14, 0x20
    r14 = t89;

    // 0x140fc6e1a: shr r14, cl
    r14 = t90;

    // 0x140fc6e27: xor rcx, rdx
    rcx = t91;

    // 0x140fc6e2a: xor r14, rsi
    r14 = t92;

    // 0x140fc6e2d: imul r14, rax
    r14 = t93;

    // 0x140fc6e31: xor r14, rdi
    r14 = t94;

    // 0x140fc6e3e: xor rdx, r14
    rdx = t95;

    // 0x140fc6e41: or rdx, rcx
    rdx = t96;

    // 0x140fc6e4e: mov rsi, rbx
    rsi = v4754;

    // 0x140fc6e51: xor rsi, rax
    rsi = t97;

    // 0x140fc6e54: imul rsi, rax
    rsi = t98;

    // 0x140fc6e58: mov rcx, rsi
    rcx = v6059;

    // 0x140fc6e5b: shr rcx, 0x3c
    rcx = t99;

    // 0x140fc6e5f: mov r14, rsi
    r14 = v6059;

    // 0x140fc6e62: shr r14, 0x20
    r14 = t100;

    // 0x140fc6e66: shr r14, cl
    r14 = t101;

    // 0x140fc6e69: xor r14, rsi
    r14 = t102;

    // 0x140fc6e6c: imul r14, rax
    r14 = t103;

    // 0x140fc6e70: xor r14, rdi
    r14 = t104;

    // 0x140fc6e7d: xor rcx, r14
    rcx = t105;

    // 0x140fc6e84: mov r8, qword ptr [rbp - 0x40]
    r8 = v3122;

    // 0x140fc6e8b: mov r9, qword ptr [rbp - 0x50]
    r9 = v2794;

    // 0x140fc6e92: lea rax, [r11 + r13]
    rax = v5639;

    // 0x140fc6e96: add rax, r12
    rax = t106;

    // 0x140fc6ea3: sub rsi, rax
    rsi = t107;

    // 0x140fc6eae: imul rsi, r10
    rsi = v6144;

    // 0x140fc6eb5: or rcx, rdx
    rcx = t108;

    // 0x140fc6eb8: sete r14b
    r14 = t109;

    // 0x140fc6ec6: xor rbx, rdx
    rbx = t110;

    // 0x140fc6ec9: imul rbx, rdx
    rbx = t111;

    // 0x140fc6ecd: mov rcx, rbx
    rcx = v6194;

    // 0x140fc6ed0: shr rcx, 0x3c
    rcx = t112;

    // 0x140fc6ed4: mov r10, rbx
    r10 = v6194;

    // 0x140fc6ed7: shr r10, 0x20
    r10 = t113;

    // 0x140fc6edb: shr r10, cl
    r10 = t114;

    // 0x140fc6ede: and r14d, r8d
    r14 = t115;

    // 0x140fc6ee1: xor r10, rbx
    r10 = t116;

    // 0x140fc6ee4: imul r10, rdx
    r10 = t117;

    // 0x140fc6ee8: xor r10, rdi
    r10 = t118;

    // 0x140fc6eeb: sub r10, r12
    r10 = t119;

    // 0x140fc6eee: sub r10, r13
    r10 = t120;

    // 0x140fc6ef1: sub r10, r11
    r10 = v6257;

    // 0x140fc6ef4: sub r10, rsi
    r10 = t121;

    // 0x140fc6f01: add rcx, r10
    rcx = t122;

    // 0x140fc6f04: add rax, qword ptr [rbp - 0x38]
    rax = t123;

    // 0x140fc6f08: add rax, rsi
    rax = t124;

    // 0x140fc6f15: add rdx, rax
    rdx = t125;

    // 0x140fc6f18: imul rcx, r14
    rcx = t126;

    // 0x140fc6f1c: add rdx, rcx
    rdx = t127;

    // 0x140fc6f1f: mov r13, rdx
    r13 = v6321;

    // 0x140fc6f2f: mov r12, qword ptr [rbp - 0x70]
    r12 = v4825;

    // 0x140fc6f33: mov rax, r12
    rax = v6359;

    // 0x140fc6f39: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4795;

    // 0x140fc6f3d: sub rsi, rax
    rsi = v6370;

    // 0x140fc6f40: mov rcx, qword ptr [rbp - 8]
    rcx = v5331;

    // 0x140fc6f44: or rcx, qword ptr [rbp - 0x28]
    rcx = t128;

    // 0x140fc6f48: mov rdx, rsi
    rdx = v6372;

    // 0x140fc6f4b: mov r8, rsi
    r8 = v6372;

    // 0x140fc6f4e: imul rdx, rcx
    rdx = t129;

    // 0x140fc6f52: add rax, rdx
    rax = v6393;

    // 0x140fc6f55: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4842;

    // 0x140fc6f59: sub rsi, rax
    rsi = t130;

    // 0x140fc6f5c: mov r10, qword ptr [rbp - 0x20]
    r10 = v5626;

    // 0x140fc6f60: imul rsi, r10
    rsi = v6407;

    // 0x140fc6f64: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4728;

    // 0x140fc6f68: sub rdi, rax
    rdi = t131;

    // 0x140fc6f6b: add rax, rsi
    rax = t132;

    // 0x140fc6f6e: sub rdi, rsi
    rdi = t133;

    // 0x140fc6f71: add rsi, rdx
    rsi = t134;

    // 0x140fc6f74: sub r8, rsi
    r8 = t135;

    // 0x140fc6f77: mov rdx, rdi
    rdx = v6439;

    // 0x140fc6f7a: mov r11, qword ptr [rbp - 0x10]
    r11 = v5750;

    // 0x140fc6f82: add rax, rdx
    rax = v6431;

    // 0x140fc6f85: mov rsi, r8
    rsi = v6455;

    // 0x140fc6f88: sub rsi, rdx
    rsi = v6479;

    // 0x140fc6f8b: sub rdi, rdx
    rdi = v6439;

    // 0x140fc6f8e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6152;

    // 0x140fc6f92: imul rsi, rbx
    rsi = v6481;

    // 0x140fc6f96: add rax, rsi
    rax = t136;

    // 0x140fc6f99: mov rdx, rdi
    rdx = v6489;

    // 0x140fc6f9c: sub rdx, rsi
    rdx = t137;

    // 0x140fc6f9f: imul rdx, r14
    rdx = t138;

    // 0x140fc6fa3: add rdx, rax
    rdx = t139;

    // 0x140fc6fa6: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3044;

    // 0x140fc6fb1: mov r13, qword ptr [rbp - 0x68]
    r13 = v3302;

    // 0x140fc6fb5: mov rax, r13
    rax = v6557;

    // 0x140fc6fb8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4769;

    // 0x140fc6fbf: sub rax, rdx
    rax = t140;

    // 0x140fc6fc2: imul rax, rcx
    rax = t141;

    // 0x140fc6fc6: mov r9, qword ptr [rbp - 0x98]
    r9 = v4741;

    // 0x140fc6fcd: sub r9, rdx
    r9 = t142;

    // 0x140fc6fd0: lea r8, [rax + rdx]
    r8 = t143;

    // 0x140fc6fd4: sub r9, rax
    r9 = t144;

    // 0x140fc6fd7: mov rdx, r11
    rdx = v6465;

    // 0x140fc6fda: or rdx, r10
    rdx = v6415;

    // 0x140fc6fdd: mov rsi, rbx
    rsi = v6497;

    // 0x140fc6fe0: or rsi, r14
    rsi = t145;

    // 0x140fc6fe3: or rsi, rdx
    rsi = t146;

    // 0x140fc6fe6: imul r9, rsi
    r9 = t147;

    // 0x140fc6fea: add r9, r8
    r9 = t148;

    // 0x140fc6ff1: mov rax, r12
    rax = v6359;

    // 0x140fc6ff4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4782;

    // 0x140fc6ffb: or rax, r9
    rax = v6645;

    // 0x140fc6ffe: lea r8, [r12 + r9]
    r8 = v6645;

    // 0x140fc7002: mov r10, r8
    r10 = v6654;

    // 0x140fc7012: mov r11, r12
    r11 = v6359;

    // 0x140fc7018: and r10, rax
    r10 = t149;

    // 0x140fc701f: shr r9, 0x25
    r9 = t150;

    // 0x140fc7026: or ebx, r9d
    rbx = t151;

    // 0x140fc702c: adc r12d, r9d
    r12 = t152;

    // 0x140fc7035: sbb r12d, ebx
    r12 = t153;

    // 0x140fc7038: shl r12, 0x25
    r12 = t154;

    // 0x140fc703c: or r12, r8
    r12 = v6749;

    // 0x140fc703f: mov r8, r13
    r8 = v6557;

    // 0x140fc7042: sub r8, r12
    r8 = t155;

    // 0x140fc7045: imul r8, rcx
    r8 = t156;

    // 0x140fc7049: mov r9, qword ptr [rbp - 0xb0]
    r9 = v4756;

    // 0x140fc7050: sub r9, r12
    r9 = t157;

    // 0x140fc7053: sub r9, r8
    r9 = t158;

    // 0x140fc7056: imul r9, rsi
    r9 = t159;

    // 0x140fc705a: add r9, r8
    r9 = t160;

    // 0x140fc705d: add r9, r12
    r9 = t161;

    // 0x140fc7071: mov rax, qword ptr [rbp - 0xc0]
    rax = v3918;

    // 0x140fc707c: mov r10, qword ptr [rbp - 0x58]
    r10 = v3468;

    // 0x140fc7080: sub rax, r10
    rax = v6828;

    // 0x140fc7083: mov r11, qword ptr [rbp - 0x28]
    r11 = v5240;

    // 0x140fc7087: imul rax, r11
    rax = v6836;

    // 0x140fc708b: add r10, rax
    r10 = v6846;

    // 0x140fc7091: mov rbx, qword ptr [rbp - 8]
    rbx = v5331;

    // 0x140fc7095: imul r8, rbx
    r8 = t162;

    // 0x140fc7099: mov r9, qword ptr [rbp - 0x48]
    r9 = v4364;

    // 0x140fc70a0: add r10, r8
    r10 = t163;

    // 0x140fc70a3: add rax, r8
    rax = t164;

    // 0x140fc70a6: sub r9, r8
    r9 = t165;

    // 0x140fc70a9: neg rax
    rax = t166;

    // 0x140fc70ac: imul rdx, rax
    rdx = v6906;

    // 0x140fc70b0: add r10, rdx
    r10 = t167;

    // 0x140fc70b3: sub r9, rdx
    r9 = t168;

    // 0x140fc70b6: sub rax, rdx
    rax = t169;

    // 0x140fc70b9: mov r12, qword ptr [rbp - 0x18]
    r12 = v6152;

    // 0x140fc70bd: imul r9, r12
    r9 = v6926;

    // 0x140fc70c1: add r10, r9
    r10 = t170;

    // 0x140fc70c4: sub rax, r9
    rax = t171;

    // 0x140fc70c7: imul rax, r14
    rax = t172;

    // 0x140fc70cb: add rax, r10
    rax = t173;

    // 0x140fc70e3: mov r8, qword ptr [rbp - 0x30]
    r8 = v4842;

    // 0x140fc70e7: sub rax, r8
    rax = v6989;

    // 0x140fc70f7: imul rdx, rcx
    rdx = t174;

    // 0x140fc70fb: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4808;

    // 0x140fc7102: sub rcx, r8
    rcx = v7020;

    // 0x140fc7105: sub rcx, rdx
    rcx = t175;

    // 0x140fc7108: imul rcx, rsi
    rcx = t176;

    // 0x140fc710c: add rcx, rdx
    rcx = t177;

    // 0x140fc710f: add rcx, r8
    rcx = v7042;

    // 0x140fc7119: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5360;

    // 0x140fc7120: sub r15, rcx
    r15 = t178;

    // 0x140fc712d: add rax, r15
    rax = t179;

    // 0x140fc7130: add rcx, qword ptr [rbp - 0x38]
    rcx = t180;

    // 0x140fc7134: mov rdx, rcx
    rdx = v7089;

    // 0x140fc7141: add rcx, rdx
    rcx = t181;

    // 0x140fc7144: mov r10, qword ptr [rbp - 0x10]
    r10 = v5750;

    // 0x140fc714c: add rcx, rax
    rcx = v7101;

    // 0x140fc7160: mov rax, qword ptr [rbp - 0xa0]
    rax = v4993;

    // 0x140fc7183: add rax, rdx
    rax = v7148;

    // 0x140fc7186: imul rax, r11
    rax = v7150;

    // 0x140fc719a: imul rsi, rbx
    rsi = t182;

    // 0x140fc719e: sub rdx, rsi
    rdx = t183;

    // 0x140fc71ab: add r8, rdx
    r8 = t184;

    // 0x140fc71ae: imul r8, qword ptr [rbp - 0x20]
    r8 = v7194;

    // 0x140fc71b3: sub rdx, r8
    rdx = t185;

    // 0x140fc71c0: add r9, rdx
    r9 = t186;

    // 0x140fc71c7: sub rdx, r9
    rdx = v7206;

    // 0x140fc71d4: add r10, rdx
    r10 = t187;

    // 0x140fc71d7: imul r10, r12
    r10 = v7238;

    // 0x140fc71db: sub rdx, r10
    rdx = t188;

    // 0x140fc71e8: add r11, rdx
    r11 = t189;

    // 0x140fc71eb: imul r11, r14
    r11 = t190;

    // 0x140fc71ef: add rcx, qword ptr [rbp - 0xc8]
    rcx = v2931;

    // 0x140fc71f9: add rcx, rsi
    rcx = t191;

    // 0x140fc71fc: add rcx, r8
    rcx = t192;

    // 0x140fc71ff: add rcx, r9
    rcx = v7296;

    // 0x140fc7202: add rcx, r10
    rcx = t193;

    // 0x140fc7205: add rcx, r11
    rcx = t194;

    // 0x140fc7212: add rax, rcx
    rax = t195;

    // 0x140fc7215: add rax, qword ptr [rbp - 0x40]
    rax = t196;

    // 0x140fc7219: mov r12, rdi
    r12 = v6533;

    // 0x140fc7223: pop rbp
    rbp = v2057;

    // 0x1403a9668: mov rsp, r12
    rsp = v7346;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6525;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6624;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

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
    r9 = v6807;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6968;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7050;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a9678: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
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
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x14043c3f6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14267f67b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14267f68c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fc63fd: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fc642f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xbbde46d8329b4cf9;

    // 0x140fc6442: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xbbde46d8329b4cfa;

    // 0x140fc6479: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v2884;

    // 0x140fc648d: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2912;

    // 0x140fc64ac: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t281;
    *(uint8_t*)0x7fff001fedee = t282;
    *(uint8_t*)0x7fff001feded = t283;
    *(uint8_t*)0x7fff001fedec = t284;
    *(uint8_t*)0x7fff001fedeb = t285;
    *(uint8_t*)0x7fff001fedea = t286;
    *(uint8_t*)0x7fff001fede9 = t287;
    *(uint64_t*)0x7fff001fede8 = v2947;

    // 0x140fc64d7: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v2874;

    // 0x140fc64e8: cmp r11, r8
    *(bytes<0>*)<sym> = 0x6b074a51a0c57a38;

    // 0x140fc6509: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2931;

    // 0x140fc653c: cmp r11, r10
    *(bytes<0>*)<sym> = 0x3eae65fb6e7b45e;

    // 0x140fc6555: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3122;

    // 0x140fc655c: mov qword ptr [rbp - 0x28], r13
    *(uint8_t*)0x7fff001fee0f = t288;
    *(uint8_t*)0x7fff001fee0e = t289;
    *(uint8_t*)0x7fff001fee0d = t290;
    *(uint8_t*)0x7fff001fee0c = t291;
    *(uint8_t*)0x7fff001fee0b = t292;
    *(uint8_t*)0x7fff001fee0a = t293;
    *(uint8_t*)0x7fff001fee09 = t294;
    *(uint64_t*)0x7fff001fee08 = v3179;

    // 0x140fc6570: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xee;
    *(uint64_t*)0x7fff001fedd0 = v3044;

    // 0x140fc658e: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v3103;

    // 0x140fc65a0: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3272;

    // 0x140fc65be: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xa4;
    *(uint8_t*)0x7fff001fedce = 0x4b;
    *(uint8_t*)0x7fff001fedcd = 0xa8;
    *(uint8_t*)0x7fff001fedcc = 0x35;
    *(uint8_t*)0x7fff001fedcb = 0xbe;
    *(uint8_t*)0x7fff001fedca = 0x10;
    *(uint8_t*)0x7fff001fedc9 = 0xb8;
    *(uint64_t*)0x7fff001fedc8 = v3302;

    // 0x140fc65dc: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0xee;
    *(uint8_t*)0x7fff001fede6 = 0x31;
    *(uint8_t*)0x7fff001fede5 = 0x31;
    *(uint8_t*)0x7fff001fede4 = 0x97;
    *(uint8_t*)0x7fff001fede3 = 0x56;
    *(uint8_t*)0x7fff001fede2 = 0xfa;
    *(uint8_t*)0x7fff001fede1 = 0xdb;
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x140fc6669: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3490;

    // 0x140fc66e7: cmp r8d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc66ee: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x5c34f;

    // 0x140fc672d: test r14d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc673c: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6746: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x2a54cf;

    // 0x140fc676d: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xc7;
    *(uint8_t*)0x7fff001fed76 = 0x76;
    *(uint8_t*)0x7fff001fed75 = 0xea;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x33;
    *(uint8_t*)0x7fff001fed72 = 0xc5;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v3918;

    // 0x140fc6774: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3468;

    // 0x140fc67fd: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6806: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6842: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6852: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6864: test r11d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc6872: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fc689d: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x8c;
    *(uint8_t*)0x7fff001fedee = 0x6;
    *(uint8_t*)0x7fff001feded = 0x26;
    *(uint8_t*)0x7fff001fedec = 0xd6;
    *(uint8_t*)0x7fff001fedeb = 0x46;
    *(uint8_t*)0x7fff001fedea = 0x2b;
    *(uint8_t*)0x7fff001fede9 = 0xe5;
    *(uint64_t*)0x7fff001fede8 = v4364;

    // 0x140fc69b7: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0xc2;
    *(uint8_t*)0x7fff001fedfe = 0x95;
    *(uint8_t*)0x7fff001fedfd = 0x22;
    *(uint8_t*)0x7fff001fedfc = 0x2;
    *(uint8_t*)0x7fff001fedfb = 0xba;
    *(uint8_t*)0x7fff001fedfa = 0x6f;
    *(uint8_t*)0x7fff001fedf9 = 0x59;
    *(uint64_t*)0x7fff001fedf8 = v4715;

    // 0x140fc69bf: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t295;
    *(uint8_t*)0x7fff001fedb6 = t296;
    *(uint8_t*)0x7fff001fedb5 = t297;
    *(uint8_t*)0x7fff001fedb4 = t298;
    *(uint8_t*)0x7fff001fedb3 = t299;
    *(uint8_t*)0x7fff001fedb2 = t300;
    *(uint8_t*)0x7fff001fedb1 = t301;
    *(uint64_t*)0x7fff001fedb0 = v4728;

    // 0x140fc69c7: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t302;
    *(uint8_t*)0x7fff001fed9e = t303;
    *(uint8_t*)0x7fff001fed9d = t304;
    *(uint8_t*)0x7fff001fed9c = t305;
    *(uint8_t*)0x7fff001fed9b = t306;
    *(uint8_t*)0x7fff001fed9a = t307;
    *(uint8_t*)0x7fff001fed99 = t308;
    *(uint64_t*)0x7fff001fed98 = v4741;

    // 0x140fc69dc: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t309;
    *(uint8_t*)0x7fff001fed86 = t310;
    *(uint8_t*)0x7fff001fed85 = t311;
    *(uint8_t*)0x7fff001fed84 = t312;
    *(uint8_t*)0x7fff001fed83 = t313;
    *(uint8_t*)0x7fff001fed82 = t314;
    *(uint8_t*)0x7fff001fed81 = t315;
    *(uint64_t*)0x7fff001fed80 = v4756;

    // 0x140fc69ea: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t316;
    *(uint8_t*)0x7fff001feda6 = t317;
    *(uint8_t*)0x7fff001feda5 = t318;
    *(uint8_t*)0x7fff001feda4 = t319;
    *(uint8_t*)0x7fff001feda3 = t320;
    *(uint8_t*)0x7fff001feda2 = t321;
    *(uint8_t*)0x7fff001feda1 = t322;
    *(uint64_t*)0x7fff001feda0 = v4769;

    // 0x140fc69f8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t323;
    *(uint8_t*)0x7fff001fed8e = t324;
    *(uint8_t*)0x7fff001fed8d = t325;
    *(uint8_t*)0x7fff001fed8c = t326;
    *(uint8_t*)0x7fff001fed8b = t327;
    *(uint8_t*)0x7fff001fed8a = t328;
    *(uint8_t*)0x7fff001fed89 = t329;
    *(uint64_t*)0x7fff001fed88 = v4782;

    // 0x140fc6a06: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t330;
    *(uint8_t*)0x7fff001fedbe = t331;
    *(uint8_t*)0x7fff001fedbd = t332;
    *(uint8_t*)0x7fff001fedbc = t333;
    *(uint8_t*)0x7fff001fedbb = t334;
    *(uint8_t*)0x7fff001fedba = t335;
    *(uint8_t*)0x7fff001fedb9 = t336;
    *(uint64_t*)0x7fff001fedb8 = v4795;

    // 0x140fc6a11: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t337;
    *(uint8_t*)0x7fff001fed7e = t338;
    *(uint8_t*)0x7fff001fed7d = t339;
    *(uint8_t*)0x7fff001fed7c = t340;
    *(uint8_t*)0x7fff001fed7b = t341;
    *(uint8_t*)0x7fff001fed7a = t342;
    *(uint8_t*)0x7fff001fed79 = t343;
    *(uint64_t*)0x7fff001fed78 = v4808;

    // 0x140fc6a2a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4825;

    // 0x140fc6a40: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4842;

    // 0x140fc6a7f: mov qword ptr [rcx + r14], r10
    *(uint8_t*)0x7fff001fed67 = 0xa4;
    *(uint8_t*)0x7fff001fed66 = 0x4b;
    *(uint8_t*)0x7fff001fed65 = 0xa8;
    *(uint8_t*)0x7fff001fed64 = 0x35;
    *(uint8_t*)0x7fff001fed63 = 0xbe;
    *(uint8_t*)0x7fff001fed62 = 0x10;
    *(uint8_t*)0x7fff001fed61 = 0xb8;
    *(uint64_t*)0x7fff001fed60 = v4899;

    // 0x140fc6a99: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc7411e9a80c10e74;

    // 0x140fc6acb: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4993;

    // 0x140fc6ba2: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5240;

    // 0x140fc6be9: and r14d, r11d
    *(bytes<0>*)<sym> = t344;

    // 0x140fc6bec: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = t345;
    *(uint8_t*)0x7fff001fee2e = t346;
    *(uint8_t*)0x7fff001fee2d = t347;
    *(uint8_t*)0x7fff001fee2c = t348;
    *(uint8_t*)0x7fff001fee2b = t349;
    *(uint8_t*)0x7fff001fee2a = t350;
    *(uint8_t*)0x7fff001fee29 = t351;
    *(uint64_t*)0x7fff001fee28 = v5331;

    // 0x140fc6bfa: mov qword ptr [rbp - 0x88], r15
    *(uint8_t*)0x7fff001fedaf = t352;
    *(uint8_t*)0x7fff001fedae = t353;
    *(uint8_t*)0x7fff001fedad = t354;
    *(uint8_t*)0x7fff001fedac = t355;
    *(uint8_t*)0x7fff001fedab = t356;
    *(uint8_t*)0x7fff001fedaa = t357;
    *(uint8_t*)0x7fff001feda9 = t358;
    *(uint64_t*)0x7fff001feda8 = v5360;

    // 0x140fc6ce0: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5626;

    // 0x140fc6d25: mov qword ptr [rcx + r14], rax
    *(uint8_t*)0x7fff001ff00f = t359;
    *(uint8_t*)0x7fff001ff00e = t360;
    *(uint8_t*)0x7fff001ff00d = t361;
    *(uint8_t*)0x7fff001ff00c = t362;
    *(uint8_t*)0x7fff001ff00b = t363;
    *(uint8_t*)0x7fff001ff00a = t364;
    *(uint8_t*)0x7fff001ff009 = t365;
    *(uint64_t*)0x7fff001ff008 = v4478;

    // 0x140fc6d40: cmp r9, rax
    *(bytes<0>*)<sym> = 0x7b6de716a2041d8;

    // 0x140fc6d54: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5750;

    // 0x140fc6eaa: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6152;

    // 0x140fc6ede: and r14d, r8d
    *(bytes<0>*)<sym> = t366;

    // 0x140fc6f22: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t367;
    *(uint8_t*)0x7fff001fedf6 = t368;
    *(uint8_t*)0x7fff001fedf5 = t369;
    *(uint8_t*)0x7fff001fedf4 = t370;
    *(uint8_t*)0x7fff001fedf3 = t371;
    *(uint8_t*)0x7fff001fedf2 = t372;
    *(uint8_t*)0x7fff001fedf1 = t373;
    *(uint64_t*)0x7fff001fedf0 = v6321;

    // 0x140fc6faa: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t374;
    *(uint8_t*)0x7fff001fee46 = t375;
    *(uint8_t*)0x7fff001fee45 = t376;
    *(uint8_t*)0x7fff001fee44 = t377;
    *(uint8_t*)0x7fff001fee43 = t378;
    *(uint8_t*)0x7fff001fee42 = t379;
    *(uint8_t*)0x7fff001fee41 = t380;
    *(uint64_t*)0x7fff001fee40 = v6329;

    // 0x140fc6fad: mov qword ptr [rdi + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t381;
    *(uint8_t*)0x7fff001fee4e = t382;
    *(uint8_t*)0x7fff001fee4d = t383;
    *(uint8_t*)0x7fff001fee4c = t384;
    *(uint8_t*)0x7fff001fee4b = t385;
    *(uint8_t*)0x7fff001fee4a = t386;
    *(uint8_t*)0x7fff001fee49 = t387;
    *(uint64_t*)0x7fff001fee48 = v6525;

    // 0x140fc6fed: mov qword ptr [rdi + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
    *(uint64_t*)0x7fff001fee70 = v6624;

    // 0x140fc7026: or ebx, r9d
    *(bytes<0>*)<sym> = t395;

    // 0x140fc7029: cmp r10, r11
    *(bytes<0>*)<sym> = v6677;

    // 0x140fc702c: adc r12d, r9d
    *(bytes<0>*)<sym> = t396;

    // 0x140fc7032: cmp r10, r8
    *(bytes<0>*)<sym> = v6677;

    // 0x140fc7035: sbb r12d, ebx
    *(bytes<0>*)<sym> = t397;

    // 0x140fc7060: mov qword ptr [rdi + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t398;
    *(uint8_t*)0x7fff001fef2e = t399;
    *(uint8_t*)0x7fff001fef2d = t400;
    *(uint8_t*)0x7fff001fef2c = t401;
    *(uint8_t*)0x7fff001fef2b = t402;
    *(uint8_t*)0x7fff001fef2a = t403;
    *(uint8_t*)0x7fff001fef29 = t404;
    *(uint64_t*)0x7fff001fef28 = v6807;

    // 0x140fc70ce: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t405;
    *(uint8_t*)0x7fff001fef36 = t406;
    *(uint8_t*)0x7fff001fef35 = t407;
    *(uint8_t*)0x7fff001fef34 = t408;
    *(uint8_t*)0x7fff001fef33 = t409;
    *(uint8_t*)0x7fff001fef32 = t410;
    *(uint8_t*)0x7fff001fef31 = t411;
    *(uint64_t*)0x7fff001fef30 = v6968;

    // 0x140fc7112: mov qword ptr [rdi + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t412;
    *(uint8_t*)0x7fff001fefb6 = t413;
    *(uint8_t*)0x7fff001fefb5 = t414;
    *(uint8_t*)0x7fff001fefb4 = t415;
    *(uint8_t*)0x7fff001fefb3 = t416;
    *(uint8_t*)0x7fff001fefb2 = t417;
    *(uint8_t*)0x7fff001fefb1 = t418;
    *(uint64_t*)0x7fff001fefb0 = v7050;

    // 0x140fc714f: mov qword ptr [rdi + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t419;
    *(uint8_t*)0x7fff001fefde = t420;
    *(uint8_t*)0x7fff001fefdd = t421;
    *(uint8_t*)0x7fff001fefdc = t422;
    *(uint8_t*)0x7fff001fefdb = t423;
    *(uint8_t*)0x7fff001fefda = t424;
    *(uint8_t*)0x7fff001fefd9 = t425;
    *(uint64_t*)0x7fff001fefd8 = v7115;

    // 0x1403a966b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x96;
    *(uint64_t*)0x7fff001fee38 = 0x1403a9670;

    // 0x1403a9678: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x96;
    *(uint64_t*)0x7fff001feff8 = 0x1403a967c;

    // 0x8c0626d6462be578: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t426;
    *(uint8_t*)0x8c0626d6462be578 = t426;

    // 0x8c0626d6462be57a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t427;
    *(uint8_t*)0x8c0626d6462be578 = t427;

    // 0x8c0626d6462be57c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t428;
    *(uint8_t*)0x8c0626d6462be578 = t428;

    // 0x8c0626d6462be57e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t429;
    *(uint8_t*)0x8c0626d6462be578 = t429;

    // 0x8c0626d6462be580: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t430;
    *(uint8_t*)0x8c0626d6462be578 = t430;

    // 0x8c0626d6462be582: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t431;
    *(uint8_t*)0x8c0626d6462be578 = t431;

    // 0x8c0626d6462be584: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t432;
    *(uint8_t*)0x8c0626d6462be578 = t432;

    // 0x8c0626d6462be586: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t433;
    *(uint8_t*)0x8c0626d6462be578 = t433;

    // 0x8c0626d6462be588: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t434;
    *(uint8_t*)0x8c0626d6462be578 = t434;

    // 0x8c0626d6462be58a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t435;
    *(uint8_t*)0x8c0626d6462be578 = t435;

    // 0x8c0626d6462be58c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t436;
    *(uint8_t*)0x8c0626d6462be578 = t436;

    // 0x8c0626d6462be58e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t437;
    *(uint8_t*)0x8c0626d6462be578 = t437;

    // 0x8c0626d6462be590: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t438;
    *(uint8_t*)0x8c0626d6462be578 = t438;

    // 0x8c0626d6462be592: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t439;
    *(uint8_t*)0x8c0626d6462be578 = t439;

    // 0x8c0626d6462be594: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t440;
    *(uint8_t*)0x8c0626d6462be578 = t440;

    // 0x8c0626d6462be596: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t441;
    *(uint8_t*)0x8c0626d6462be578 = t441;

    // 0x8c0626d6462be598: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t442;
    *(uint8_t*)0x8c0626d6462be578 = t442;

    // 0x8c0626d6462be59a: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t443;
    *(uint8_t*)0x8c0626d6462be578 = t443;

    // 0x8c0626d6462be59c: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t444;
    *(uint8_t*)0x8c0626d6462be578 = t444;

    // 0x8c0626d6462be59e: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t445;
    *(uint8_t*)0x8c0626d6462be578 = t445;

    // 0x8c0626d6462be5a0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t446;
    *(uint8_t*)0x8c0626d6462be578 = t446;

    // 0x8c0626d6462be5a2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t447;
    *(uint8_t*)0x8c0626d6462be578 = t447;

    // 0x8c0626d6462be5a4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t448;
    *(uint8_t*)0x8c0626d6462be578 = t448;

    // 0x8c0626d6462be5a6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t449;
    *(uint8_t*)0x8c0626d6462be578 = t449;

    // 0x8c0626d6462be5a8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t450;
    *(uint8_t*)0x8c0626d6462be578 = t450;

    // 0x8c0626d6462be5aa: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t451;
    *(uint8_t*)0x8c0626d6462be578 = t451;

    // 0x8c0626d6462be5ac: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t452;
    *(uint8_t*)0x8c0626d6462be578 = t452;

    // 0x8c0626d6462be5ae: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t453;
    *(uint8_t*)0x8c0626d6462be578 = t453;

    // 0x8c0626d6462be5b0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t454;
    *(uint8_t*)0x8c0626d6462be578 = t454;

    // 0x8c0626d6462be5b2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t455;
    *(uint8_t*)0x8c0626d6462be578 = t455;

    // 0x8c0626d6462be5b4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t456;
    *(uint8_t*)0x8c0626d6462be578 = t456;

    // 0x8c0626d6462be5b6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t457;
    *(uint8_t*)0x8c0626d6462be578 = t457;

    // 0x8c0626d6462be5b8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t458;
    *(uint8_t*)0x8c0626d6462be578 = t458;

    // 0x8c0626d6462be5ba: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t459;
    *(uint8_t*)0x8c0626d6462be578 = t459;

    // 0x8c0626d6462be5bc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t460;
    *(uint8_t*)0x8c0626d6462be578 = t460;

    // 0x8c0626d6462be5be: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t461;
    *(uint8_t*)0x8c0626d6462be578 = t461;

    // 0x8c0626d6462be5c0: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t462;
    *(uint8_t*)0x8c0626d6462be578 = t462;

    // 0x8c0626d6462be5c2: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t463;
    *(uint8_t*)0x8c0626d6462be578 = t463;

    // 0x8c0626d6462be5c4: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t464;
    *(uint8_t*)0x8c0626d6462be578 = t464;

    // 0x8c0626d6462be5c6: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t465;
    *(uint8_t*)0x8c0626d6462be578 = t465;

    // 0x8c0626d6462be5c8: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t466;
    *(uint8_t*)0x8c0626d6462be578 = t466;

    // 0x8c0626d6462be5ca: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t467;
    *(uint8_t*)0x8c0626d6462be578 = t467;

    // 0x8c0626d6462be5cc: add byte ptr [rax], al
    *(uint8_t*)0x8c0626d6462be578 = t468;
    *(uint8_t*)0x8c0626d6462be578 = t468;
```
