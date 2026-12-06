# Devirtualized pseudocode — chain driver_1403d9571

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d9571` |
| seed | `0xf11121f43127ed88` |
| insns_emulated | `3385` |
| expected_insns | `974` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x58e94134648ce490` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 966 |
| raw mem_writes | 5784 |
| stmts after lifting | 2210 |
| constant-only writes before fold | 1219 |
| constant-only writes after fold  | 1219 |
| byte-stores coalesced | 113 |
| stmts killed by DCE | 688 |
| CSE duplicate RHS avoided | 64 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.74 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x82586f477a862d17
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x58e94134648ce492
```

## CSE common sub-expressions

```
    t1 = zext<?>(v3116)
    t2 = (v4765 ^ v4761)
    t3 = (v4767 * v4761)
    t4 = (v4778 >> 0x3c)
    t5 = (v4787 >> 0x20)
    t6 = (v4789 >> (zext<64>(extract<7:0>(v4780)) & 0x3f))
    t7 = (v4796 ^ v4774)
    t8 = (v4823 * v4761)
    t9 = (v4836 ^ v4834)
   t10 = (v4838 * v4834)
   t11 = (v4849 >> 0x3c)
   t12 = (v4858 >> 0x20)
   t13 = (v4860 >> (zext<64>(extract<7:0>(v4851)) & 0x3f))
   t14 = (v4867 ^ v4845)
   t15 = (v4874 * v4834)
   t16 = (v4830 ^ v4881)
   t17 = (v4892 ^ v4885)
   t18 = (v4903 ^ v4901)
   t19 = (v4905 * v4901)
   t20 = (v4916 >> 0x3c)
   t21 = (v4925 >> 0x20)
   t22 = (v4927 >> (zext<64>(extract<7:0>(v4918)) & 0x3f))
   t23 = (v4934 ^ v4912)
   t24 = (v4941 * v4901)
   t25 = (v4948 ^ v4881)
   t26 = (v4961 ^ v4959)
   t27 = (v4963 * v4959)
   t28 = (v4974 >> 0x3c)
   t29 = (v4983 >> 0x20)
   t30 = (v4985 >> (zext<64>(extract<7:0>(v4976)) & 0x3f))
   t31 = (v4999 ^ v4952)
   t32 = (v5001 | v4894)
   t33 = (v4992 ^ v4970)
   t34 = (v5015 * v4959)
   t35 = (v5022 ^ v4881)
   t36 = (v5033 ^ v5026)
   t37 = (v5035 | v5008)
   t38 = concat(0x0, ((v5117 == 1) ? 0x1 : 0x0))
   t39 = (v4763 ^ v5172)
   t40 = (v5174 * v5172)
   t41 = (v5185 >> 0x3c)
   t42 = (v5194 >> 0x20)
   t43 = (v5196 >> (zext<64>(extract<7:0>(v5187)) & 0x3f))
   t44 = (v5203 ^ v5181)
   t45 = (v5225 * v5172)
   t46 = (v5232 ^ v4881)
   t47 = (v5243 - v5101)
   t48 = (v5259 + v5251)
   t49 = zext<?>(v5269)
   t50 = (v5261 * v5270)
   t51 = (v5101 + v5288)
   t52 = -(v5312)
   t53 = (v5327 + v5335)
   t54 = (v5391 + v5343)
   t55 = (v5753 - v5288)
   t56 = (v5785 + v5777)
   t57 = (v5803 + v5312)
   t58 = (v5835 + v5827)
   t59 = (v5872 * v5874)
   t60 = (v5876 - v5880)
   t61 = (v5874 - v5898)
   t62 = -(v5898)
   t63 = (v5906 - v5986)
   t64 = (v5986 + v5898)
   t65 = (v6004 - v5898)
   t66 = (v5930 - v5982)
   t67 = (v6014 - v5982)
   t68 = (v6038 * v5270)
   t69 = (v6022 - v6040)
   t70 = (v6030 - v6040)
   t71 = (v5996 + v6064)
   t72 = (v6088 - v6064)
   t73 = (v6169 & v6171)
   t74 = (v6173 + v6173)
   t75 = (v6171 + v6188)
   t76 = (v6190 - v6180)
   t77 = (v6211 - v6204)
   t78 = (v6213 + v6221)
   t79 = (v6192 & v6246)
   t80 = (v6255 >> 0x2a)
   t81 = (v6264 >> 0x29)
   t82 = zext<?>(v6273)
   t83 = zext<?>(v6289)
   t84 = (v6194 & v6246)
   t85 = zext<?>(v6313)
   t86 = zext<?>(v6322)
   t87 = (v6323 << 0x2a)
   t88 = (v6331 | v6298)
   t89 = (v6409 - v6338)
   t90 = (v6411 * v6402)
   t91 = (v6419 + v6338)
   t92 = (v6338 - v6345)
   t93 = (v6442 + v6450)
   t94 = (v6460 - v6470)
   t95 = (v6470 + v6345)
   t96 = (v6490 + v6482)
   t97 = (v6474 * v6509)
   t98 = (v6492 + v6527)
   t99 = (v6583 & v6585)
  t100 = (v6585 - v6587)
  t101 = (v6610 - v6587)
  t102 = (v6633 + v6625)
  t103 = (v6651 + v6659)
  t104 = (v6643 - v6659)
  t105 = (v6671 * v6509)
  t106 = (v6679 + v6663)
  t107 = zext<?>(v6753)
  t108 = zext<?>(v6763)
  t109 = (v6778 * v6771)
  t110 = (v6784 + v6780)
  t111 = (v6786 * v6565)
  t112 = (v6855 - v6587)
  t113 = -(v6587)
  t114 = (v6909 + v6927)
  t115 = (v6917 - v6927)
  t116 = (v6939 * v6509)
  t117 = (v6947 + v6931)
  t118 = (v7075 * v5270)
  t119 = (v7059 - v7079)
  t120 = (v7105 + v4281)
  t121 = (v7077 - v7121)
  t122 = (v7129 + v7121)
  t123 = (v7191 & v6876)
  t124 = (v7187 >> 0x2a)
  t125 = zext<?>(v7215)
  t126 = (v7216 << 0x2a)
  t127 = (v7237 | v7193)
  t128 = (v7251 - v7244)
  t129 = (v7253 * v6402)
  t130 = (v7261 + v7244)
  t131 = (v7310 * v7312)
  t132 = (v7314 - v7292)
  t133 = (v7312 - v7334)
  t134 = (v7342 - v7380)
  t135 = (v7406 - v7376)
  t136 = (v7422 * v7424)
  t137 = (v7414 - v7426)
  t138 = (v7390 - v7426)
  t139 = (v7625 * v7424)
  t140 = (v7617 - v7633)
  t141 = (v7637 + v7643)
  t142 = (v7673 + v7663)
  t143 = (v7697 + v7695)
  t144 = (v7727 + v7633)
  t145 = (v7767 + v7759)
  t146 = (v7769 + v5851)
  t147 = (v7951 * v7949)
  t148 = (v7957 >> 0x20)
  t149 = (v7966 >> 0x3c)
  t150 = (v7959 >> (zext<64>(extract<7:0>(v7968)) & 0x3f))
  t151 = (v7975 ^ v7953)
  t152 = (v7984 * v7949)
  t153 = (v7991 ^ v7945)
  t154 = (v7947 << 0x30)
  t155 = (v8002 | v7841)
  t156 = (v8016 * v7995)
  t157 = -(v8018)
  t158 = (v8034 * v7995)
  t159 = (v8040 ^ v7945)
  t160 = (v8042 ^ v8036)
  t161 = (v8056 * v7995)
  t162 = (v8062 - v8058)
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v3023)
  t248 = extract<55:48>(v3023)
  t249 = extract<47:40>(v3023)
  t250 = extract<39:32>(v3023)
  t251 = extract<31:24>(v3023)
  t252 = extract<23:16>(v3023)
  t253 = extract<15:8>(v3023)
  t254 = extract<63:56>(v3036)
  t255 = extract<55:48>(v3036)
  t256 = extract<47:40>(v3036)
  t257 = extract<39:32>(v3036)
  t258 = extract<31:24>(v3036)
  t259 = extract<23:16>(v3036)
  t260 = extract<15:8>(v3036)
  t261 = extract<63:56>(v3062)
  t262 = extract<55:48>(v3062)
  t263 = extract<47:40>(v3062)
  t264 = extract<39:32>(v3062)
  t265 = extract<31:24>(v3062)
  t266 = extract<23:16>(v3062)
  t267 = extract<15:8>(v3062)
  t268 = extract<63:56>(v3075)
  t269 = extract<55:48>(v3075)
  t270 = extract<47:40>(v3075)
  t271 = extract<39:32>(v3075)
  t272 = extract<31:24>(v3075)
  t273 = extract<23:16>(v3075)
  t274 = extract<15:8>(v3075)
  t275 = extract<63:56>(v3090)
  t276 = extract<55:48>(v3090)
  t277 = extract<47:40>(v3090)
  t278 = extract<39:32>(v3090)
  t279 = extract<31:24>(v3090)
  t280 = extract<23:16>(v3090)
  t281 = extract<15:8>(v3090)
  t282 = extract<63:56>(v3103)
  t283 = extract<55:48>(v3103)
  t284 = extract<47:40>(v3103)
  t285 = extract<39:32>(v3103)
  t286 = extract<31:24>(v3103)
  t287 = extract<23:16>(v3103)
  t288 = extract<15:8>(v3103)
  t289 = extract<31:0>(v2057)
  t290 = extract<63:56>(v3126)
  t291 = extract<55:48>(v3126)
  t292 = extract<47:40>(v3126)
  t293 = extract<39:32>(v3126)
  t294 = extract<31:24>(v3126)
  t295 = extract<23:16>(v3126)
  t296 = extract<15:8>(v3126)
  t297 = extract<63:56>(v3139)
  t298 = extract<55:48>(v3139)
  t299 = extract<47:40>(v3139)
  t300 = extract<39:32>(v3139)
  t301 = extract<31:24>(v3139)
  t302 = extract<23:16>(v3139)
  t303 = extract<15:8>(v3139)
  t304 = extract<63:56>(v3152)
  t305 = extract<55:48>(v3152)
  t306 = extract<47:40>(v3152)
  t307 = extract<39:32>(v3152)
  t308 = extract<31:24>(v3152)
  t309 = extract<23:16>(v3152)
  t310 = extract<15:8>(v3152)
  t311 = extract<7:0>(v2057)
  t312 = (extract<31:0>(v5170) & 0x1)
  t313 = extract<63:56>(v5270)
  t314 = extract<55:48>(v5270)
  t315 = extract<47:40>(v5270)
  t316 = extract<39:32>(v5270)
  t317 = extract<31:24>(v5269)
  t318 = extract<23:16>(v5269)
  t319 = extract<15:8>(v5269)
  t320 = extract<63:56>(v5312)
  t321 = extract<55:48>(v5312)
  t322 = extract<47:40>(v5312)
  t323 = extract<39:32>(v5312)
  t324 = extract<31:24>(v5312)
  t325 = extract<23:16>(v5312)
  t326 = extract<15:8>(v5312)
  t327 = extract<63:56>(v5851)
  t328 = extract<55:48>(v5851)
  t329 = extract<47:40>(v5851)
  t330 = extract<39:32>(v5851)
  t331 = extract<31:24>(v5851)
  t332 = extract<23:16>(v5851)
  t333 = extract<15:8>(v5851)
  t334 = extract<63:56>(v5859)
  t335 = extract<55:48>(v5859)
  t336 = extract<47:40>(v5859)
  t337 = extract<39:32>(v5859)
  t338 = extract<31:24>(v5859)
  t339 = extract<23:16>(v5859)
  t340 = extract<15:8>(v5859)
  t341 = extract<63:56>(v6137)
  t342 = extract<55:48>(v6137)
  t343 = extract<47:40>(v6137)
  t344 = extract<39:32>(v6137)
  t345 = extract<31:24>(v6137)
  t346 = extract<23:16>(v6137)
  t347 = extract<15:8>(v6137)
  t348 = (extract<31:0>(v6266) & 0xe8a25)
  t349 = (v6248 - v6188)
  t350 = (extract<31:0>(v6257) + zext<?>(v6283))
  t351 = (v6248 - v6298)
  t352 = (v6289 - (v6273 + zext<?>(v6307)))
  t353 = (v6313 + 0x74512)
  t354 = extract<63:56>(v6423)
  t355 = extract<55:48>(v6423)
  t356 = extract<47:40>(v6423)
  t357 = extract<39:32>(v6423)
  t358 = extract<31:24>(v6423)
  t359 = extract<23:16>(v6423)
  t360 = extract<15:8>(v6423)
  t361 = extract<63:56>(v6531)
  t362 = extract<55:48>(v6531)
  t363 = extract<47:40>(v6531)
  t364 = extract<39:32>(v6531)
  t365 = extract<31:24>(v6531)
  t366 = extract<23:16>(v6531)
  t367 = extract<15:8>(v6531)
  t368 = extract<63:56>(v6683)
  t369 = extract<55:48>(v6683)
  t370 = extract<47:40>(v6683)
  t371 = extract<39:32>(v6683)
  t372 = extract<31:24>(v6683)
  t373 = extract<23:16>(v6683)
  t374 = extract<15:8>(v6683)
  t375 = extract<63:56>(v6702)
  t376 = extract<55:48>(v6702)
  t377 = extract<47:40>(v6702)
  t378 = extract<39:32>(v6702)
  t379 = extract<31:24>(v6702)
  t380 = extract<23:16>(v6702)
  t381 = extract<15:8>(v6702)
  t382 = (0x1 | v5269)
  t383 = (0x1 & v6753)
  t384 = extract<63:56>(v6794)
  t385 = extract<55:48>(v6794)
  t386 = extract<47:40>(v6794)
  t387 = extract<39:32>(v6794)
  t388 = extract<31:24>(v6794)
  t389 = extract<23:16>(v6794)
  t390 = extract<15:8>(v6794)
  t391 = extract<63:56>(v6951)
  t392 = extract<55:48>(v6951)
  t393 = extract<47:40>(v6951)
  t394 = extract<39:32>(v6951)
  t395 = extract<31:24>(v6951)
  t396 = extract<23:16>(v6951)
  t397 = extract<15:8>(v6951)
  t398 = (extract<31:0>(v7200) + zext<?>(v7209))
  t399 = extract<63:56>(v7179)
  t400 = extract<55:48>(v7179)
  t401 = extract<47:40>(v7179)
  t402 = extract<39:32>(v7179)
  t403 = extract<31:24>(v7179)
  t404 = extract<23:16>(v7179)
  t405 = extract<15:8>(v7179)
  t406 = extract<63:56>(v7273)
  t407 = extract<55:48>(v7273)
  t408 = extract<47:40>(v7273)
  t409 = extract<39:32>(v7273)
  t410 = extract<31:24>(v7273)
  t411 = extract<23:16>(v7273)
  t412 = extract<15:8>(v7273)
  t413 = extract<63:56>(v7482)
  t414 = extract<55:48>(v7482)
  t415 = extract<47:40>(v7482)
  t416 = extract<39:32>(v7482)
  t417 = extract<31:24>(v7482)
  t418 = extract<23:16>(v7482)
  t419 = extract<15:8>(v7482)
  t420 = extract<63:56>(v7823)
  t421 = extract<55:48>(v7823)
  t422 = extract<47:40>(v7823)
  t423 = extract<39:32>(v7823)
  t424 = extract<31:24>(v7823)
  t425 = extract<23:16>(v7823)
  t426 = extract<15:8>(v7823)
  t427 = extract<63:56>(v7831)
  t428 = extract<55:48>(v7831)
  t429 = extract<47:40>(v7831)
  t430 = extract<39:32>(v7831)
  t431 = extract<31:24>(v7831)
  t432 = extract<23:16>(v7831)
  t433 = extract<15:8>(v7831)
  t434 = extract<63:56>(v7863)
  t435 = extract<55:48>(v7863)
  t436 = extract<47:40>(v7863)
  t437 = extract<39:32>(v7863)
  t438 = extract<31:24>(v7863)
  t439 = extract<23:16>(v7863)
  t440 = extract<15:8>(v7863)
  t441 = extract<63:56>(v7861)
  t442 = extract<55:48>(v7861)
  t443 = extract<47:40>(v7861)
  t444 = extract<39:32>(v7861)
  t445 = extract<31:24>(v7861)
  t446 = extract<23:16>(v7861)
  t447 = extract<15:8>(v7861)
  t448 = extract<7:0>(v8009)
  t449 = (0x2 * extract<7:0>(v8009))
  t450 = (0x3 * extract<7:0>(v8009))
  t451 = (0x4 * extract<7:0>(v8009))
  t452 = (0x5 * extract<7:0>(v8009))
  t453 = (0x6 * extract<7:0>(v8009))
  t454 = (0x7 * extract<7:0>(v8009))
  t455 = (0x8 * extract<7:0>(v8009))
  t456 = (0x9 * extract<7:0>(v8009))
  t457 = (0xa * extract<7:0>(v8009))
  t458 = (0xb * extract<7:0>(v8009))
  t459 = (0xc * extract<7:0>(v8009))
  t460 = (0xd * extract<7:0>(v8009))
  t461 = (0xe * extract<7:0>(v8009))
  t462 = (0xf * extract<7:0>(v8009))
  t463 = (0x10 * extract<7:0>(v8009))
  t464 = (0x11 * extract<7:0>(v8009))
  t465 = (0x12 * extract<7:0>(v8009))
  t466 = (0x13 * extract<7:0>(v8009))
  t467 = (0x14 * extract<7:0>(v8009))
  t468 = (0x15 * extract<7:0>(v8009))
  t469 = (0x16 * extract<7:0>(v8009))
  t470 = (0x17 * extract<7:0>(v8009))
  t471 = (0x18 * extract<7:0>(v8009))
  t472 = (0x19 * extract<7:0>(v8009))
  t473 = (0x1a * extract<7:0>(v8009))
  t474 = (0x1b * extract<7:0>(v8009))
  t475 = (0x1c * extract<7:0>(v8009))
  t476 = (0x1d * extract<7:0>(v8009))
  t477 = (0x1e * extract<7:0>(v8009))
  t478 = (0x1f * extract<7:0>(v8009))
  t479 = (0x20 * extract<7:0>(v8009))
  t480 = (0x21 * extract<7:0>(v8009))
  t481 = (0x22 * extract<7:0>(v8009))
  t482 = (0x23 * extract<7:0>(v8009))
  t483 = (0x24 * extract<7:0>(v8009))
  t484 = (0x25 * extract<7:0>(v8009))
  t485 = (0x26 * extract<7:0>(v8009))
  t486 = (0x27 * extract<7:0>(v8009))
  t487 = (0x28 * extract<7:0>(v8009))
  t488 = (0x29 * extract<7:0>(v8009))
  t489 = (0x2a * extract<7:0>(v8009))
  t490 = (0x2b * extract<7:0>(v8009))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140123663: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141435ea4: mov rbp, rsp
    rbp = v2770;

    // 0x141435eae: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141435eb6: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141435ec2: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x141435ee2: mov r10, rcx
    r10 = v2825;

    // 0x141435f11: mov r14, r11
    r14 = v2870;

    // 0x141435f50: mov rdi, r13
    rdi = v2945;

    // 0x141435f59: sub r9, rsi
    r9 = v2957;

    // 0x141435f5f: add r8, rsi
    r8 = v2973;

    // 0x141435f62: mov rsi, r11
    rsi = v2932;

    // 0x141435f65: or rsi, r14
    rsi = v2872;

    // 0x141435f6c: add r8, r9
    r8 = v2981;

    // 0x141435f6f: mov r9, qword ptr [r12]
    r9 = v2710;

    // 0x141435f7a: mov r9, qword ptr [r12 + 8]
    r9 = v2048;

    // 0x141435f86: mov r9, qword ptr [r12 + 0x30]
    r9 = v2050;

    // 0x141435f98: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x141435fa4: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141435fb0: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x141435fb8: mov r9, qword ptr [r12 + 0xe8]
    r9 = v2051;

    // 0x141435fc7: mov r9, qword ptr [r12 + 0x100]
    r9 = v2055;

    // 0x141435fd6: mov eax, dword ptr [r12 + 0x120]
    rax = t1;

    // 0x141435fe1: mov r14, qword ptr [r12 + 0x150]
    r14 = v2403;

    // 0x141435ff0: mov r9, qword ptr [r12 + 0x158]
    r9 = v2059;

    // 0x141435fff: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x141436041: sub r8, r9
    r8 = v3203;

    // 0x141436047: add rax, r9
    rax = v3219;

    // 0x14143604e: add rax, r8
    rax = v3227;

    // 0x14143607a: sub r8, r9
    r8 = v3283;

    // 0x141436080: add rax, r9
    rax = v3299;

    // 0x141436087: add rax, r8
    rax = v3307;

    // 0x1414360b3: sub r8, rax
    r8 = v3359;

    // 0x1414360b9: mov r14, rdx
    r14 = v2792;

    // 0x1414360c3: add r9, rax
    r9 = v3379;

    // 0x1414360ca: add r9, r8
    r9 = v3400;

    // 0x1414360fc: sub rdi, r8
    rdi = v3472;

    // 0x141436109: add rax, r8
    rax = v3488;

    // 0x141436110: add rax, rdi
    rax = v3507;

    // 0x14143613b: sub rdi, rcx
    rdi = v3565;

    // 0x141436145: add rax, rcx
    rax = v3589;

    // 0x141436148: add rax, rdi
    rax = v3597;

    // 0x14143615c: mov rdx, r10
    rdx = v2829;

    // 0x141436194: add rdi, rcx
    rdi = v3626;

    // 0x1414361a5: add rax, rsi
    rax = v3707;

    // 0x1414361ae: mov r8, qword ptr [rbp - 0x10]
    r8 = v2902;

    // 0x1414361b2: imul rax, r8
    rax = v3725;

    // 0x1414361e1: add rdi, rdx
    rdi = v3782;

    // 0x141436209: mov r9, qword ptr [rbp - 0x80]
    r9 = v2794;

    // 0x14143620d: mov rcx, r9
    rcx = v3850;

    // 0x14143621e: mov rax, rcx
    rax = v3854;

    // 0x141436224: mov rdi, rax
    rdi = v3865;

    // 0x14143623e: imul rax, r8
    rax = v3885;

    // 0x141436260: mov rsi, rdx
    rsi = v3922;

    // 0x141436263: add rax, rdi
    rax = v3870;

    // 0x14143629a: mov rdi, rax
    rdi = v3928;

    // 0x1414362a7: mov rcx, rax
    rcx = v3928;

    // 0x1414362c6: mov r15d, dword ptr [rbp - 8]
    r15 = t1;

    // 0x1414362ca: mov r12, qword ptr [rbp - 0x40]
    r12 = v3239;

    // 0x1414362f2: mov r15, rax
    r15 = v3928;

    // 0x141436379: add r14, rcx
    r14 = v4335;

    // 0x141436386: mov r8, qword ptr [rbp - 0x80]
    r8 = v2794;

    // 0x14143638a: mov rsi, r8
    rsi = v4357;

    // 0x14143638d: xor rsi, rdx
    rsi = v4355;

    // 0x141436394: mov rcx, rsi
    rcx = v4368;

    // 0x14143639b: mov rax, rsi
    rax = v4368;

    // 0x1414363b2: mov rdi, r8
    rdi = v4357;

    // 0x1414363b5: mov r12, r8
    r12 = v4357;

    // 0x1414363b8: xor rdi, rsi
    rdi = v4404;

    // 0x1414363bf: mov rcx, rdi
    rcx = v4417;

    // 0x1414363c6: mov r8, rdi
    r8 = v4417;

    // 0x1414363ee: mov r15, qword ptr [rbp - 0x38]
    r15 = v2818;

    // 0x141436403: add rcx, r10
    rcx = v4480;

    // 0x141436417: mov rdi, r12
    rdi = v4408;

    // 0x14143641a: xor rdi, rsi
    rdi = v4509;

    // 0x141436421: mov rcx, rdi
    rcx = v4520;

    // 0x141436428: mov r9, rdi
    r9 = v4520;

    // 0x141436453: mov rdi, r12
    rdi = v4408;

    // 0x141436456: xor rdi, rsi
    rdi = v4576;

    // 0x14143645d: mov rcx, rdi
    rcx = v4587;

    // 0x141436464: mov r9, rdi
    r9 = v4587;

    // 0x1414364a6: mov r9, r12
    r9 = v4408;

    // 0x1414364a9: xor r9, r8
    r9 = v4665;

    // 0x1414364b0: mov rcx, r9
    rcx = v4676;

    // 0x1414364b7: mov r11, r9
    r11 = v4676;

    // 0x1414364cb: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3049;

    // 0x1414364cf: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3319;

    // 0x1414364f3: mov r11, rcx
    r11 = v4757;

    // 0x141436500: mov r13, qword ptr [rbp - 0x50]
    r13 = v3075;

    // 0x141436504: mov r9, r13
    r9 = v4763;

    // 0x141436507: xor r9, rax
    r9 = t2;

    // 0x14143650a: imul r9, rax
    r9 = t3;

    // 0x14143650e: mov rcx, r9
    rcx = v4774;

    // 0x141436511: shr rcx, 0x3c
    rcx = t4;

    // 0x141436515: mov r8, r9
    r8 = v4774;

    // 0x141436518: shr r8, 0x20
    r8 = t5;

    // 0x14143651c: shr r8, cl
    r8 = t6;

    // 0x141436522: mov rdi, r11
    rdi = v4803;

    // 0x141436529: xor r8, r9
    r8 = t7;

    // 0x14143652c: imul r8, rax
    r8 = t8;

    // 0x14143653a: mov r9, r13
    r9 = v4763;

    // 0x14143653d: xor r9, rsi
    r9 = t9;

    // 0x141436540: imul r9, rsi
    r9 = t10;

    // 0x141436544: mov rcx, r9
    rcx = v4845;

    // 0x141436547: shr rcx, 0x3c
    rcx = t11;

    // 0x14143654b: mov rax, r9
    rax = v4845;

    // 0x14143654e: shr rax, 0x20
    rax = t12;

    // 0x141436552: shr rax, cl
    rax = t13;

    // 0x141436555: xor rax, r9
    rax = t14;

    // 0x141436558: imul rax, rsi
    rax = t15;

    // 0x14143655c: xor r8, rax
    r8 = t16;

    // 0x141436569: xor rsi, r8
    rsi = t17;

    // 0x141436576: mov r11, r13
    r11 = v4763;

    // 0x141436579: xor r11, r9
    r11 = t18;

    // 0x14143657c: imul r11, r9
    r11 = t19;

    // 0x141436580: mov rcx, r11
    rcx = v4912;

    // 0x141436583: shr rcx, 0x3c
    rcx = t20;

    // 0x141436587: mov r8, r11
    r8 = v4912;

    // 0x14143658a: shr r8, 0x20
    r8 = t21;

    // 0x14143658e: shr r8, cl
    r8 = t22;

    // 0x141436591: xor r8, r11
    r8 = t23;

    // 0x141436594: imul r8, r9
    r8 = t24;

    // 0x141436598: xor r8, rax
    r8 = t25;

    // 0x1414365a5: mov r11, r13
    r11 = v4763;

    // 0x1414365a8: xor r11, r9
    r11 = t26;

    // 0x1414365ab: imul r11, r9
    r11 = t27;

    // 0x1414365af: mov rcx, r11
    rcx = v4970;

    // 0x1414365b2: shr rcx, 0x3c
    rcx = t28;

    // 0x1414365b6: mov rbx, r11
    rbx = v4970;

    // 0x1414365b9: shr rbx, 0x20
    rbx = t29;

    // 0x1414365bd: shr rbx, cl
    rbx = t30;

    // 0x1414365ca: xor rcx, r8
    rcx = t31;

    // 0x1414365cd: or rcx, rsi
    rcx = t32;

    // 0x1414365d0: xor rbx, r11
    rbx = t33;

    // 0x1414365d3: imul rbx, r9
    rbx = t34;

    // 0x1414365d7: xor rbx, rax
    rbx = t35;

    // 0x1414365e4: xor rsi, rbx
    rsi = t36;

    // 0x1414365e7: mov rdx, qword ptr [rbp - 8]
    rdx = v4490;

    // 0x1414365f3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2902;

    // 0x1414365fc: sub r10, rdx
    r10 = v4469;

    // 0x141436609: add r8, r10
    r8 = v5078;

    // 0x141436613: imul r8, rdx
    r8 = v5080;

    // 0x141436619: or rsi, rcx
    rsi = t37;

    // 0x141436626: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3412;

    // 0x14143663b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3519;

    // 0x141436651: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3605;

    // 0x14143665d: sete dl
    rdx = t38;

    // 0x14143666a: xor r13, rsi
    r13 = t39;

    // 0x14143666d: imul r13, rsi
    r13 = t40;

    // 0x141436671: mov rcx, r13
    rcx = v5181;

    // 0x141436674: shr rcx, 0x3c
    rcx = t41;

    // 0x141436678: mov r11, r13
    r11 = v5181;

    // 0x14143667b: shr r11, 0x20
    r11 = t42;

    // 0x14143667f: shr r11, cl
    r11 = t43;

    // 0x14143668c: mov rbx, qword ptr [rbp - 0x60]
    rbx = v3794;

    // 0x141436694: xor r11, r13
    r11 = t44;

    // 0x141436697: imul r11, rsi
    r11 = t45;

    // 0x14143669b: xor r11, rax
    r11 = t46;

    // 0x14143669e: add r11, r10
    r11 = v5236;

    // 0x1414366a1: sub r11, r8
    r11 = t47;

    // 0x1414366ae: add r13, r11
    r13 = t48;

    // 0x1414366b1: and edx, edi
    rdx = t49;

    // 0x1414366b7: imul r13, rdx
    r13 = t50;

    // 0x1414366c7: lea rdx, [r8 + r13]
    rdx = t51;

    // 0x1414366d2: mov rax, r10
    rax = v5070;

    // 0x1414366d5: sub rax, rdx
    rax = t52;

    // 0x1414366e2: lea r9, [rax + rdx]
    r9 = t53;

    // 0x1414366ea: sub rax, r9
    rax = v5327;

    // 0x1414366f7: mov rsi, r12
    rsi = v4408;

    // 0x1414366fa: xor r12, r14
    r12 = v5351;

    // 0x141436701: mov rcx, r12
    rcx = v5362;

    // 0x141436708: mov r11, r12
    r11 = v5362;

    // 0x14143671c: add rdi, rax
    rdi = t54;

    // 0x141436730: mov r12, rsi
    r12 = v5353;

    // 0x141436733: xor r12, r14
    r12 = v5412;

    // 0x14143673a: mov rcx, r12
    rcx = v5423;

    // 0x141436741: mov rdx, r12
    rdx = v5423;

    // 0x14143676c: mov rax, rsi
    rax = v5353;

    // 0x14143676f: xor rax, r11
    rax = v5479;

    // 0x141436776: mov rcx, rax
    rcx = v5490;

    // 0x14143677d: mov r12, rax
    r12 = v5490;

    // 0x14143679e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2870;

    // 0x1414367c6: mov r14, rsi
    r14 = v5353;

    // 0x1414367c9: xor r14, rax
    r14 = v5590;

    // 0x1414367d0: mov rcx, r14
    rcx = v5601;

    // 0x1414367d7: mov r12, r14
    r12 = v5601;

    // 0x1414367fd: mov rbx, rcx
    rbx = v5665;

    // 0x14143680a: xor rsi, rax
    rsi = v5669;

    // 0x141436811: mov rcx, rsi
    rcx = v5678;

    // 0x141436818: mov r14, rsi
    r14 = v5678;

    // 0x141436836: add r10, r14
    r10 = v5727;

    // 0x14143683c: sub r10, r13
    r10 = t55;

    // 0x14143683f: sub r10, r9
    r10 = v5761;

    // 0x141436842: sub r10, rdi
    r10 = v5769;

    // 0x14143684f: add rax, r10
    rax = t56;

    // 0x141436852: add r15, qword ptr [rbp - 0xa0]
    r15 = v3010;

    // 0x141436859: add r15, qword ptr [rbp - 8]
    r15 = v5795;

    // 0x14143685d: add r15, qword ptr [rbp - 0xb0]
    r15 = t57;

    // 0x141436864: add r15, r9
    r15 = v5811;

    // 0x141436867: add r15, rdi
    r15 = v5819;

    // 0x141436874: add rcx, r15
    rcx = t58;

    // 0x14143687b: mov r15, rbx
    r15 = v5709;

    // 0x14143687e: add rcx, rax
    rcx = v5837;

    // 0x141436881: mov rbx, rcx
    rbx = v5851;

    // 0x141436892: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3023;

    // 0x141436899: imul rax, r8
    rax = t59;

    // 0x14143689d: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3103;

    // 0x1414368a4: sub rax, r9
    rax = t60;

    // 0x1414368a7: mov r10, qword ptr [rbp - 0x38]
    r10 = v2818;

    // 0x1414368ab: mov rcx, r10
    rcx = v5890;

    // 0x1414368b2: add r9, rcx
    r9 = v5880;

    // 0x1414368b5: sub r8, r9
    r8 = t61;

    // 0x1414368b8: mov r11, qword ptr [rbp - 0x20]
    r11 = v4803;

    // 0x1414368bc: mov rdx, r11
    rdx = v5914;

    // 0x1414368c3: add rcx, rdx
    rcx = v5918;

    // 0x1414368c6: sub rax, rcx
    rax = v5882;

    // 0x1414368c9: mov r14, qword ptr [rbp - 0x58]
    r14 = v2807;

    // 0x1414368d6: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5140;

    // 0x1414368dd: sub rsi, r9
    rsi = t62;

    // 0x1414368e0: sub rsi, rdx
    rsi = v5966;

    // 0x1414368e3: imul rsi, qword ptr [rbp - 0x40]
    rsi = v5974;

    // 0x1414368e8: lea rcx, [rdx + rsi]
    rcx = v5982;

    // 0x1414368ec: sub r8, rcx
    r8 = t63;

    // 0x1414368ef: add rcx, r9
    rcx = t64;

    // 0x1414368f2: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3126;

    // 0x1414368f9: sub rdi, r9
    rdi = t65;

    // 0x1414368fc: sub rdi, rdx
    rdi = v6006;

    // 0x1414368ff: sub rax, rsi
    rax = t66;

    // 0x141436902: sub rdi, rsi
    rdi = t67;

    // 0x141436905: mov rdx, r8
    rdx = v5988;

    // 0x141436908: imul rdx, qword ptr [rbp - 0x18]
    rdx = t68;

    // 0x14143690d: sub rax, rdx
    rax = t69;

    // 0x141436915: sub rdi, rdx
    rdi = t70;

    // 0x141436918: add rdx, rax
    rdx = v6040;

    // 0x14143691b: sub rdi, rax
    rdi = v6056;

    // 0x14143691e: add rcx, rdx
    rcx = t71;

    // 0x141436921: mov rax, r8
    rax = v5988;

    // 0x141436924: sub rax, rdx
    rax = t72;

    // 0x141436927: mov rsi, qword ptr [rbp - 0x28]
    rsi = v5557;

    // 0x14143692f: add rcx, rdi
    rcx = v6080;

    // 0x141436932: sub rax, rdi
    rax = v6090;

    // 0x141436939: mov r13, r15
    r13 = v5849;

    // 0x141436940: add rax, rcx
    rax = v6104;

    // 0x141436943: mov rcx, qword ptr [rbp - 0x88]
    rcx = v2673;

    // 0x14143695b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3075;

    // 0x14143695f: and rcx, rbx
    rcx = t73;

    // 0x141436962: add rcx, rcx
    rcx = t74;

    // 0x14143696f: lea rax, [rbx + r8]
    rax = t75;

    // 0x141436973: mov r9, rax
    r9 = v6190;

    // 0x141436976: sub rax, rcx
    rax = t76;

    // 0x141436986: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3036;

    // 0x14143698a: sub rcx, rdx
    rcx = t77;

    // 0x141436997: add rcx, rdi
    rcx = t78;

    // 0x14143699a: mov r15, r11
    r15 = v5914;

    // 0x14143699d: or r15, r10
    r15 = v5890;

    // 0x1414369a0: mov rdi, r15
    rdi = v6233;

    // 0x1414369b1: and r9, r12
    r9 = t79;

    // 0x1414369b4: mov r11, rbx
    r11 = v6171;

    // 0x1414369b7: shr r11, 0x2a
    r11 = t80;

    // 0x1414369bb: mov r10, rbx
    r10 = v6171;

    // 0x1414369be: shr r10, 0x29
    r10 = t81;

    // 0x1414369c2: and r10d, 0xe8a25
    r10 = t82;

    // 0x1414369cc: adc r11d, 0
    r11 = t83;

    // 0x1414369d0: and rax, r12
    rax = t84;

    // 0x1414369d6: sbb r11d, r10d
    r11 = t85;

    // 0x1414369d9: add r11d, 0x74512
    r11 = t86;

    // 0x1414369e0: shl r11, 0x2a
    r11 = t87;

    // 0x1414369e4: or r11, rax
    r11 = t88;

    // 0x1414369e7: add rdx, rdi
    rdx = v6204;

    // 0x1414369ea: mov r12, r13
    r12 = v6124;

    // 0x1414369ed: or r12, rsi
    r12 = v6098;

    // 0x1414369f0: mov rax, r14
    rax = v5938;

    // 0x141436a01: or r14, qword ptr [rbp - 0x90]
    r14 = v2932;

    // 0x141436a08: mov r9, qword ptr [rbp - 0x10]
    r9 = v5299;

    // 0x141436a0c: or r14, r9
    r14 = v6384;

    // 0x141436a0f: mov r8, qword ptr [rbp - 0x18]
    r8 = v5270;

    // 0x141436a13: or r14, r8
    r14 = v6393;

    // 0x141436a16: or r14, r12
    r14 = v6395;

    // 0x141436a19: mov r10, rbx
    r10 = v6171;

    // 0x141436a1c: sub r10, r11
    r10 = t89;

    // 0x141436a1f: imul r10, r14
    r10 = t90;

    // 0x141436a23: add r10, r11
    r10 = t91;

    // 0x141436a2a: sub r11, rdx
    r11 = t92;

    // 0x141436a37: add r11, r10
    r11 = t93;

    // 0x141436a3a: sub rcx, rdi
    rcx = v6223;

    // 0x141436a3d: mov rbx, qword ptr [rbp - 0x40]
    rbx = v5088;

    // 0x141436a41: imul r11, rbx
    r11 = v6452;

    // 0x141436a45: sub rcx, r11
    rcx = t94;

    // 0x141436a48: add r11, rdx
    r11 = t95;

    // 0x141436a55: add rdx, r11
    rdx = t96;

    // 0x141436a58: mov rdi, r9
    rdi = v6384;

    // 0x141436a5b: or rdi, r8
    rdi = v6393;

    // 0x141436a5e: or rdi, r12
    rdi = v6502;

    // 0x141436a65: imul rcx, rdi
    rcx = t97;

    // 0x141436a69: add rdx, rcx
    rdx = t98;

    // 0x141436a6c: mov r9, qword ptr [rbp - 0x88]
    r9 = v2673;

    // 0x141436a81: mov rcx, rax
    rcx = v6362;

    // 0x141436a91: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2792;

    // 0x141436a9e: mov r8, rdx
    r8 = v6575;

    // 0x141436aa1: mov rax, qword ptr [rbp - 0xd8]
    rax = v3062;

    // 0x141436aa8: and r8, rax
    r8 = t99;

    // 0x141436aab: sub rax, r8
    rax = t100;

    // 0x141436aae: mov rsi, r15
    rsi = v6233;

    // 0x141436ac2: sub r10, r8
    r10 = t101;

    // 0x141436ac5: sub r10, rsi
    r10 = v6617;

    // 0x141436ad2: add r11, r10
    r11 = t102;

    // 0x141436ad5: sub rax, rsi
    rax = v6594;

    // 0x141436ad8: add rsi, r8
    rsi = v6587;

    // 0x141436adb: imul r11, rbx
    r11 = v6635;

    // 0x141436adf: add rsi, r11
    rsi = t103;

    // 0x141436ae2: sub rax, r11
    rax = t104;

    // 0x141436ae5: imul rax, rdi
    rax = t105;

    // 0x141436ae9: add rax, rsi
    rax = t106;

    // 0x141436af0: mov rax, qword ptr [rbp - 0x50]
    rax = v6423;

    // 0x141436afb: mov rax, qword ptr [rbp - 0x38]
    rax = v2818;

    // 0x141436b13: or rsi, qword ptr [rbp - 0x20]
    rsi = v6726;

    // 0x141436b1d: or r11d, dword ptr [rbp - 0x18]
    r11 = t107;

    // 0x141436b25: and r10d, r11d
    r10 = t108;

    // 0x141436b28: or r10, r12
    r10 = v6764;

    // 0x141436b35: imul r11, r10
    r11 = t109;

    // 0x141436b43: add r10, r11
    r10 = t110;

    // 0x141436b46: imul r10, r13
    r10 = t111;

    // 0x141436b4a: mov r12, r9
    r12 = v6539;

    // 0x141436b54: mov rax, qword ptr [rbp - 0x48]
    rax = v5140;

    // 0x141436b58: mov r10, rax
    r10 = v6811;

    // 0x141436b70: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3090;

    // 0x141436b77: sub r11, r8
    r11 = t112;

    // 0x141436b8f: sub rax, r8
    rax = t113;

    // 0x141436b92: sub rax, r15
    rax = v6885;

    // 0x141436b95: add rax, r10
    rax = v6893;

    // 0x141436b98: add r8, r15
    r8 = v6587;

    // 0x141436b9b: sub r11, r15
    r11 = v6857;

    // 0x141436b9e: mov r13, rbx
    r13 = v6468;

    // 0x141436ba1: imul rax, rbx
    rax = v6901;

    // 0x141436ba5: add r8, rax
    r8 = t114;

    // 0x141436ba8: sub r11, rax
    r11 = t115;

    // 0x141436bab: imul r11, rdi
    r11 = t116;

    // 0x141436baf: add r11, r8
    r11 = t117;

    // 0x141436bba: mov rcx, r12
    rcx = v6798;

    // 0x141436bcb: mov r15, qword ptr [rbp - 0x80]
    r15 = v2794;

    // 0x141436be1: mov r8, rsi
    r8 = v6982;

    // 0x141436be8: add r8, r10
    r8 = v6978;

    // 0x141436c01: mov r12, qword ptr [rbp - 0x58]
    r12 = v2807;

    // 0x141436c08: add rbx, r10
    rbx = v7016;

    // 0x141436c18: mov rbx, r15
    rbx = v6976;

    // 0x141436c1f: add rdi, rsi
    rdi = v7033;

    // 0x141436c22: imul rdi, r13
    rdi = v7047;

    // 0x141436c29: add rbx, rsi
    rbx = v7059;

    // 0x141436c2c: mov r11, rbx
    r11 = v7067;

    // 0x141436c2f: mov r15, rbx
    r15 = v7067;

    // 0x141436c32: imul r11, qword ptr [rbp - 0x18]
    r11 = t118;

    // 0x141436c37: sub rsi, r11
    rsi = t119;

    // 0x141436c3a: mov rbx, rsi
    rbx = v7083;

    // 0x141436c3d: add rsi, r10
    rsi = v7083;

    // 0x141436c45: sub rsi, rbx
    rsi = v7093;

    // 0x141436c48: add rsi, qword ptr [rbp - 0xc8]
    rsi = t120;

    // 0x141436c4f: add rbx, r11
    rbx = v7079;

    // 0x141436c52: add rdi, r8
    rdi = v7055;

    // 0x141436c55: sub r15, rbx
    r15 = t121;

    // 0x141436c58: add rdi, rbx
    rdi = t122;

    // 0x141436c60: sub r15, rsi
    r15 = v7137;

    // 0x141436c63: add rdi, rsi
    rdi = v7145;

    // 0x141436c66: mov rbx, qword ptr [rbp - 0x60]
    rbx = v5849;

    // 0x141436c6e: add rdi, r15
    rdi = v7165;

    // 0x141436c71: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3139;

    // 0x141436c78: mov rax, qword ptr [rbp - 0x68]
    rax = v5123;

    // 0x141436c7c: lea rsi, [rax + r8]
    rsi = v7187;

    // 0x141436c80: and rsi, r9
    rsi = t123;

    // 0x141436c83: shr r8, 0x2a
    r8 = t124;

    // 0x141436c8a: adc r8d, 0
    r8 = t125;

    // 0x141436c8e: mov r15, rcx
    r15 = v6970;

    // 0x141436c98: shl r8, 0x2a
    r8 = t126;

    // 0x141436c9c: or r8, rsi
    r8 = t127;

    // 0x141436c9f: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3126;

    // 0x141436ca6: sub rcx, r8
    rcx = t128;

    // 0x141436ca9: imul rcx, r14
    rcx = t129;

    // 0x141436cad: add rcx, r8
    rcx = t130;

    // 0x141436cb0: mov rsi, rcx
    rsi = v7265;

    // 0x141436cd2: mov r9, qword ptr [rbp - 0xf0]
    r9 = v3152;

    // 0x141436cd9: imul rcx, r9
    rcx = t131;

    // 0x141436cdd: sub rcx, rdx
    rcx = t132;

    // 0x141436ce0: mov rsi, rcx
    rsi = v7318;

    // 0x141436ce3: mov r10, qword ptr [rbp - 0x38]
    r10 = v2818;

    // 0x141436ceb: add rdx, rsi
    rdx = v7292;

    // 0x141436cee: sub r9, rdx
    r9 = t133;

    // 0x141436cf1: mov rdi, r9
    rdi = v7342;

    // 0x141436cf4: mov r11, qword ptr [rbp - 0x20]
    r11 = v4803;

    // 0x141436cfc: mov rax, qword ptr [rbp - 0x70]
    rax = v5157;

    // 0x141436d03: sub rax, rdi
    rax = v7360;

    // 0x141436d06: imul rax, r13
    rax = v7368;

    // 0x141436d0a: lea r8, [rdi + rax]
    r8 = v7376;

    // 0x141436d11: sub r9, r8
    r9 = t134;

    // 0x141436d14: add rdi, rsi
    rdi = v7330;

    // 0x141436d17: sub rcx, rdi
    rcx = v7318;

    // 0x141436d1a: sub rcx, rax
    rcx = t135;

    // 0x141436d1d: mov rsi, r9
    rsi = v7390;

    // 0x141436d20: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5270;

    // 0x141436d24: imul rsi, rdi
    rsi = t136;

    // 0x141436d28: add rdx, rsi
    rdx = v7426;

    // 0x141436d2b: sub rcx, rsi
    rcx = t137;

    // 0x141436d2e: sub r9, rsi
    r9 = t138;

    // 0x141436d31: mov r14, qword ptr [rbp - 0x10]
    r14 = v5299;

    // 0x141436d39: add rdx, rcx
    rdx = v7430;

    // 0x141436d3c: mov rsi, r9
    rsi = v7446;

    // 0x141436d3f: sub rsi, rcx
    rsi = v7468;

    // 0x141436d47: add rsi, rdx
    rsi = v7460;

    // 0x141436d5b: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3010;

    // 0x141436d77: add rcx, rax
    rcx = v7525;

    // 0x141436d7a: mov r12, r15
    r12 = v7224;

    // 0x141436daa: mov rsi, r10
    rsi = v7328;

    // 0x141436dbb: lea rcx, [r8 + rax]
    rcx = v7587;

    // 0x141436dc3: sub r8, rcx
    r8 = v7583;

    // 0x141436dd0: add rdx, r8
    rdx = v7603;

    // 0x141436dd3: imul rdx, r13
    rdx = v7605;

    // 0x141436ddd: imul rax, rdi
    rax = t139;

    // 0x141436def: sub r8, rax
    r8 = t140;

    // 0x141436df2: add rdi, r8
    rdi = t141;

    // 0x141436df9: sub r8, rdi
    r8 = v7643;

    // 0x141436dfc: mov r9, rdi
    r9 = v7659;

    // 0x141436e09: add rdi, r8
    rdi = t142;

    // 0x141436e11: sub r8, rdi
    r8 = v7663;

    // 0x141436e14: mov r10, r8
    r10 = v7687;

    // 0x141436e21: add r8, r10
    r8 = t143;

    // 0x141436e28: add rsi, qword ptr [rbp - 0xa8]
    rsi = v3088;

    // 0x141436e2f: add rsi, rcx
    rsi = v7711;

    // 0x141436e35: add rsi, rax
    rsi = t144;

    // 0x141436e38: add rsi, r9
    rsi = v7735;

    // 0x141436e3b: add rsi, rdi
    rsi = v7743;

    // 0x141436e3e: add rsi, r8
    rsi = v7751;

    // 0x141436e4b: add rax, rsi
    rax = t145;

    // 0x141436e4e: add rax, qword ptr [rbp - 8]
    rax = t146;

    // 0x141436e59: pop rbp
    rbp = v2057;

    // 0x1403b37e1: mov rsp, r12
    rsp = v7535;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6137;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6531;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6683;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6702;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v6951;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7179;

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

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7273;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7482;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7817;

    // 0x14014ff7b: mov rax, rcx
    rax = v7811;

    // 0x14014ff88: mov r10, rsi
    r10 = v7945;

    // 0x14014ff8b: imul r10, r8
    r10 = t147;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7953;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t148;

    // 0x14014ff96: mov rcx, r10
    rcx = v7953;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t149;

    // 0x14014ff9d: shr rbx, cl
    rbx = t150;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7867;

    // 0x14014ffa3: xor rbx, r10
    rbx = t151;

    // 0x14014ffa6: imul rbx, r8
    rbx = t152;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t153;

    // 0x14014ffad: shl rax, 0x30
    rax = t154;

    // 0x14014ffb1: or rax, r9
    rax = t155;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t156;

    // 0x14014ffc9: neg rcx
    rcx = t157;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t158;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t159;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t160;

    // 0x14014fff8: imul rdx, rbx
    rdx = t161;

    // 0x140150003: sub r9, rdx
    r9 = t162;

    // 0x140150006: mov rdx, rax
    rdx = v8009;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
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
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x1403d9588: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140123674: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140123685: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141435ea3: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141435ebe: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2794;

    // 0x141435f0a: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xa025ac15ffdb4770;

    // 0x141435f14: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2870;

    // 0x141435f24: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x497f968d6c6ef92;

    // 0x141435f2a: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2902;

    // 0x141435f3b: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x497f968d6c6ef91;

    // 0x141435f42: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2932;

    // 0x141435f73: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x2d;
    *(uint8_t*)0x7fff001fed96 = 0x6e;
    *(uint8_t*)0x7fff001fed95 = 0x85;
    *(uint8_t*)0x7fff001fed94 = 0x53;
    *(uint8_t*)0x7fff001fed93 = 0xa8;
    *(uint8_t*)0x7fff001fed92 = 0x55;
    *(uint8_t*)0x7fff001fed91 = 0x47;
    *(uint64_t*)0x7fff001fed90 = v3010;

    // 0x141435f7f: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = t247;
    *(uint8_t*)0x7fff001fed76 = t248;
    *(uint8_t*)0x7fff001fed75 = t249;
    *(uint8_t*)0x7fff001fed74 = t250;
    *(uint8_t*)0x7fff001fed73 = t251;
    *(uint8_t*)0x7fff001fed72 = t252;
    *(uint8_t*)0x7fff001fed71 = t253;
    *(uint64_t*)0x7fff001fed70 = v3023;

    // 0x141435f8b: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t254;
    *(uint8_t*)0x7fff001fedbe = t255;
    *(uint8_t*)0x7fff001fedbd = t256;
    *(uint8_t*)0x7fff001fedbc = t257;
    *(uint8_t*)0x7fff001fedbb = t258;
    *(uint8_t*)0x7fff001fedba = t259;
    *(uint8_t*)0x7fff001fedb9 = t260;
    *(uint64_t*)0x7fff001fedb8 = v3036;

    // 0x141435f94: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3049;

    // 0x141435f9d: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t261;
    *(uint8_t*)0x7fff001fed5e = t262;
    *(uint8_t*)0x7fff001fed5d = t263;
    *(uint8_t*)0x7fff001fed5c = t264;
    *(uint8_t*)0x7fff001fed5b = t265;
    *(uint8_t*)0x7fff001fed5a = t266;
    *(uint8_t*)0x7fff001fed59 = t267;
    *(uint64_t*)0x7fff001fed58 = v3062;

    // 0x141435fac: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t268;
    *(uint8_t*)0x7fff001fede6 = t269;
    *(uint8_t*)0x7fff001fede5 = t270;
    *(uint8_t*)0x7fff001fede4 = t271;
    *(uint8_t*)0x7fff001fede3 = t272;
    *(uint8_t*)0x7fff001fede2 = t273;
    *(uint8_t*)0x7fff001fede1 = t274;
    *(uint64_t*)0x7fff001fede0 = v3075;

    // 0x141435fc0: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t275;
    *(uint8_t*)0x7fff001fed56 = t276;
    *(uint8_t*)0x7fff001fed55 = t277;
    *(uint8_t*)0x7fff001fed54 = t278;
    *(uint8_t*)0x7fff001fed53 = t279;
    *(uint8_t*)0x7fff001fed52 = t280;
    *(uint8_t*)0x7fff001fed51 = t281;
    *(uint64_t*)0x7fff001fed50 = v3090;

    // 0x141435fcf: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = t282;
    *(uint8_t*)0x7fff001fed7e = t283;
    *(uint8_t*)0x7fff001fed7d = t284;
    *(uint8_t*)0x7fff001fed7c = t285;
    *(uint8_t*)0x7fff001fed7b = t286;
    *(uint8_t*)0x7fff001fed7a = t287;
    *(uint8_t*)0x7fff001fed79 = t288;
    *(uint64_t*)0x7fff001fed78 = v3103;

    // 0x141435fd6: mov eax, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t289;

    // 0x141435fde: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = t223;
    *(uint8_t*)0x7fff001fee2a = t224;
    *(uint8_t*)0x7fff001fee29 = t225;
    *(uint32_t*)0x7fff001fee28 = v3116;

    // 0x141435fe9: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = t290;
    *(uint8_t*)0x7fff001fed9e = t291;
    *(uint8_t*)0x7fff001fed9d = t292;
    *(uint8_t*)0x7fff001fed9c = t293;
    *(uint8_t*)0x7fff001fed9b = t294;
    *(uint8_t*)0x7fff001fed9a = t295;
    *(uint8_t*)0x7fff001fed99 = t296;
    *(uint64_t*)0x7fff001fed98 = v3126;

    // 0x141435ff8: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t297;
    *(uint8_t*)0x7fff001fed4e = t298;
    *(uint8_t*)0x7fff001fed4d = t299;
    *(uint8_t*)0x7fff001fed4c = t300;
    *(uint8_t*)0x7fff001fed4b = t301;
    *(uint8_t*)0x7fff001fed4a = t302;
    *(uint8_t*)0x7fff001fed49 = t303;
    *(uint64_t*)0x7fff001fed48 = v3139;

    // 0x141436007: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t304;
    *(uint8_t*)0x7fff001fed46 = t305;
    *(uint8_t*)0x7fff001fed45 = t306;
    *(uint8_t*)0x7fff001fed44 = t307;
    *(uint8_t*)0x7fff001fed43 = t308;
    *(uint8_t*)0x7fff001fed42 = t309;
    *(uint8_t*)0x7fff001fed41 = t310;
    *(uint64_t*)0x7fff001fed40 = v3152;

    // 0x141436018: mov qword ptr [r9 + r8], r14
    *(uint8_t*)0x7fff001ff037 = t290;
    *(uint8_t*)0x7fff001ff036 = t291;
    *(uint8_t*)0x7fff001ff035 = t292;
    *(uint8_t*)0x7fff001ff034 = t293;
    *(uint8_t*)0x7fff001ff033 = t294;
    *(uint8_t*)0x7fff001ff032 = t295;
    *(uint8_t*)0x7fff001ff031 = t296;
    *(uint64_t*)0x7fff001ff030 = v3126;

    // 0x141436051: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3239;

    // 0x14143608a: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3319;

    // 0x1414360bc: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xf0;
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1414360cd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3412;

    // 0x141436102: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v3088;

    // 0x141436113: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3519;

    // 0x14143614b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3605;

    // 0x14143618c: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x1414361e4: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3794;

    // 0x1414361f2: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x7a;
    *(uint8_t*)0x7fff001fedde = 0x7;
    *(uint8_t*)0x7fff001feddd = 0x9c;
    *(uint8_t*)0x7fff001feddc = 0x54;
    *(uint8_t*)0x7fff001feddb = 0xc1;
    *(uint8_t*)0x7fff001fedda = 0xfd;
    *(uint8_t*)0x7fff001fedd9 = 0x37;
    *(uint64_t*)0x7fff001fedd8 = v2807;

    // 0x141436227: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x141436242: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3895;

    // 0x1414362b6: cmp r9d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1414362ce: mov dword ptr [r13 + r12], r15d
    *(uint8_t*)0x7fff001ff03b = t223;
    *(uint8_t*)0x7fff001ff03a = t224;
    *(uint8_t*)0x7fff001ff039 = t225;
    *(uint8_t*)0x7fff001ff038 = t311;
    *(uint32_t*)0x7fff001ff038 = v3116;

    // 0x1414362d3: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x7fab38;

    // 0x141436317: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141436320: cmp edi, r11d
    *(bytes<0>*)<sym> = 0xe9600;

    // 0x141436345: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x57;
    *(uint8_t*)0x7fff001fed6e = 0xd7;
    *(uint8_t*)0x7fff001fed6d = 0x7;
    *(uint8_t*)0x7fff001fed6c = 0x4b;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x7f;
    *(uint8_t*)0x7fff001fed69 = 0xab;
    *(uint64_t*)0x7fff001fed68 = v4281;

    // 0x141436409: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4490;

    // 0x1414364d3: mov qword ptr [rcx + rdi], rdx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x60;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x4;
    *(uint64_t*)0x7fff001ff028 = v4707;

    // 0x1414364ed: cmp r11, rax
    *(bytes<0>*)<sym> = 0xb5adb96f81cd71bf;

    // 0x141436525: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v4803;

    // 0x1414365ef: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5044;

    // 0x14143660f: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5088;

    // 0x14143662d: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5123;

    // 0x141436643: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5140;

    // 0x141436659: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5157;

    // 0x141436690: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4347;

    // 0x1414366b1: and edx, edi
    *(bytes<0>*)<sym> = t312;

    // 0x1414366b3: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t313;
    *(uint8_t*)0x7fff001fee1e = t314;
    *(uint8_t*)0x7fff001fee1d = t315;
    *(uint8_t*)0x7fff001fee1c = t316;
    *(uint8_t*)0x7fff001fee1b = t317;
    *(uint8_t*)0x7fff001fee1a = t318;
    *(uint8_t*)0x7fff001fee19 = t319;
    *(uint64_t*)0x7fff001fee18 = v5270;

    // 0x1414366c3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5299;

    // 0x1414366cb: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t320;
    *(uint8_t*)0x7fff001fed86 = t321;
    *(uint8_t*)0x7fff001fed85 = t322;
    *(uint8_t*)0x7fff001fed84 = t323;
    *(uint8_t*)0x7fff001fed83 = t324;
    *(uint8_t*)0x7fff001fed82 = t325;
    *(uint8_t*)0x7fff001fed81 = t326;
    *(uint64_t*)0x7fff001fed80 = v5312;

    // 0x1414367aa: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5557;

    // 0x1414367f7: cmp r12, rax
    *(bytes<0>*)<sym> = 0xa37bf4923eaedef3;

    // 0x141436832: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x9a;
    *(uint8_t*)0x7fff001fee06 = 0x62;
    *(uint8_t*)0x7fff001fee05 = 0x46;
    *(uint8_t*)0x7fff001fee04 = 0xc3;
    *(uint8_t*)0x7fff001fee03 = 0xd7;
    *(uint8_t*)0x7fff001fee02 = 0x7d;
    *(uint8_t*)0x7fff001fee01 = 0x96;
    *(uint64_t*)0x7fff001fee00 = v5727;

    // 0x141436884: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t327;
    *(uint8_t*)0x7fff001fee2e = t328;
    *(uint8_t*)0x7fff001fee2d = t329;
    *(uint8_t*)0x7fff001fee2c = t330;
    *(uint8_t*)0x7fff001fee2b = t331;
    *(uint8_t*)0x7fff001fee2a = t332;
    *(uint8_t*)0x7fff001fee29 = t333;
    *(uint64_t*)0x7fff001fee28 = v5851;

    // 0x14143693c: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5849;

    // 0x14143694a: mov qword ptr [rcx], rbx
    *(uint8_t*)0x7fff001fee47 = t334;
    *(uint8_t*)0x7fff001fee46 = t335;
    *(uint8_t*)0x7fff001fee45 = t336;
    *(uint8_t*)0x7fff001fee44 = t337;
    *(uint8_t*)0x7fff001fee43 = t338;
    *(uint8_t*)0x7fff001fee42 = t339;
    *(uint8_t*)0x7fff001fee41 = t340;
    *(uint64_t*)0x7fff001fee40 = v5859;

    // 0x14143694d: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t341;
    *(uint8_t*)0x7fff001fee4e = t342;
    *(uint8_t*)0x7fff001fee4d = t343;
    *(uint8_t*)0x7fff001fee4c = t344;
    *(uint8_t*)0x7fff001fee4b = t345;
    *(uint8_t*)0x7fff001fee4a = t346;
    *(uint8_t*)0x7fff001fee49 = t347;
    *(uint64_t*)0x7fff001fee48 = v6137;

    // 0x1414369c2: and r10d, 0xe8a25
    *(bytes<0>*)<sym> = t348;

    // 0x1414369c9: cmp r9, r8
    *(bytes<0>*)<sym> = t349;

    // 0x1414369cc: adc r11d, 0
    *(bytes<0>*)<sym> = t350;

    // 0x1414369d3: cmp r9, rax
    *(bytes<0>*)<sym> = t351;

    // 0x1414369d6: sbb r11d, r10d
    *(bytes<0>*)<sym> = t352;

    // 0x1414369d9: add r11d, 0x74512
    *(bytes<0>*)<sym> = t353;

    // 0x141436a26: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t354;
    *(uint8_t*)0x7fff001fede6 = t355;
    *(uint8_t*)0x7fff001fede5 = t356;
    *(uint8_t*)0x7fff001fede4 = t357;
    *(uint8_t*)0x7fff001fede3 = t358;
    *(uint8_t*)0x7fff001fede2 = t359;
    *(uint8_t*)0x7fff001fede1 = t360;
    *(uint64_t*)0x7fff001fede0 = v6423;

    // 0x141436a61: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6355;

    // 0x141436a73: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t361;
    *(uint8_t*)0x7fff001fee76 = t362;
    *(uint8_t*)0x7fff001fee75 = t363;
    *(uint8_t*)0x7fff001fee74 = t364;
    *(uint8_t*)0x7fff001fee73 = t365;
    *(uint8_t*)0x7fff001fee72 = t366;
    *(uint8_t*)0x7fff001fee71 = t367;
    *(uint64_t*)0x7fff001fee70 = v6531;

    // 0x141436aec: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t368;
    *(uint8_t*)0x7fff001fee96 = t369;
    *(uint8_t*)0x7fff001fee95 = t370;
    *(uint8_t*)0x7fff001fee94 = t371;
    *(uint8_t*)0x7fff001fee93 = t372;
    *(uint8_t*)0x7fff001fee92 = t373;
    *(uint8_t*)0x7fff001fee91 = t374;
    *(uint64_t*)0x7fff001fee90 = v6683;

    // 0x141436af4: mov qword ptr [r9 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t375;
    *(uint8_t*)0x7fff001feece = t376;
    *(uint8_t*)0x7fff001feecd = t377;
    *(uint8_t*)0x7fff001feecc = t378;
    *(uint8_t*)0x7fff001feecb = t379;
    *(uint8_t*)0x7fff001feeca = t380;
    *(uint8_t*)0x7fff001feec9 = t381;
    *(uint64_t*)0x7fff001feec8 = v6702;

    // 0x141436b1d: or r11d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t382;

    // 0x141436b25: and r10d, r11d
    *(bytes<0>*)<sym> = t383;

    // 0x141436b4d: mov qword ptr [r9 + 0xa8], r10
    *(uint8_t*)0x7fff001feeef = t384;
    *(uint8_t*)0x7fff001feeee = t385;
    *(uint8_t*)0x7fff001feeed = t386;
    *(uint8_t*)0x7fff001feeec = t387;
    *(uint8_t*)0x7fff001feeeb = t388;
    *(uint8_t*)0x7fff001feeea = t389;
    *(uint8_t*)0x7fff001feee9 = t390;
    *(uint64_t*)0x7fff001feee8 = v6794;

    // 0x141436bb2: mov qword ptr [r12 + 0xe8], r11
    *(uint8_t*)0x7fff001fef2f = t391;
    *(uint8_t*)0x7fff001fef2e = t392;
    *(uint8_t*)0x7fff001fef2d = t393;
    *(uint8_t*)0x7fff001fef2c = t394;
    *(uint8_t*)0x7fff001fef2b = t395;
    *(uint8_t*)0x7fff001fef2a = t396;
    *(uint8_t*)0x7fff001fef29 = t397;
    *(uint64_t*)0x7fff001fef28 = v6951;

    // 0x141436c87: cmp rsi, rax
    *(bytes<0>*)<sym> = v7193;

    // 0x141436c8a: adc r8d, 0
    *(bytes<0>*)<sym> = t398;

    // 0x141436c91: mov qword ptr [rcx + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t399;
    *(uint8_t*)0x7fff001fef36 = t400;
    *(uint8_t*)0x7fff001fef35 = t401;
    *(uint8_t*)0x7fff001fef34 = t402;
    *(uint8_t*)0x7fff001fef33 = t403;
    *(uint8_t*)0x7fff001fef32 = t404;
    *(uint8_t*)0x7fff001fef31 = t405;
    *(uint64_t*)0x7fff001fef30 = v7179;

    // 0x141436cc1: mov qword ptr [r15 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t406;
    *(uint8_t*)0x7fff001fef96 = t407;
    *(uint8_t*)0x7fff001fef95 = t408;
    *(uint8_t*)0x7fff001fef94 = t409;
    *(uint8_t*)0x7fff001fef93 = t410;
    *(uint8_t*)0x7fff001fef92 = t411;
    *(uint8_t*)0x7fff001fef91 = t412;
    *(uint64_t*)0x7fff001fef90 = v7273;

    // 0x141436d4a: mov qword ptr [r15 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t413;
    *(uint8_t*)0x7fff001fefb6 = t414;
    *(uint8_t*)0x7fff001fefb5 = t415;
    *(uint8_t*)0x7fff001fefb4 = t416;
    *(uint8_t*)0x7fff001fefb3 = t417;
    *(uint8_t*)0x7fff001fefb2 = t418;
    *(uint8_t*)0x7fff001fefb1 = t419;
    *(uint64_t*)0x7fff001fefb0 = v7482;

    // 0x141436d7d: mov qword ptr [r15 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7527;

    // 0x141436d91: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7550;

    // 0x1403b37e4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0x37;
    *(uint64_t*)0x7fff001fee38 = 0x1403b37e9;

    // 0x1403b37f1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0x37;
    *(uint64_t*)0x7fff001feff8 = 0x1403b37f5;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t420;
    *(uint8_t*)0x7fff001feff6 = t421;
    *(uint8_t*)0x7fff001feff5 = t422;
    *(uint8_t*)0x7fff001feff4 = t423;
    *(uint8_t*)0x7fff001feff3 = t424;
    *(uint8_t*)0x7fff001feff2 = t425;
    *(uint8_t*)0x7fff001feff1 = t426;
    *(uint64_t*)0x7fff001feff0 = v7823;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t427;
    *(uint8_t*)0x7fff001fefee = t428;
    *(uint8_t*)0x7fff001fefed = t429;
    *(uint8_t*)0x7fff001fefec = t430;
    *(uint8_t*)0x7fff001fefeb = t431;
    *(uint8_t*)0x7fff001fefea = t432;
    *(uint8_t*)0x7fff001fefe9 = t433;
    *(uint64_t*)0x7fff001fefe8 = v7831;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t434;
    *(uint8_t*)0x7fff001fefe6 = t435;
    *(uint8_t*)0x7fff001fefe5 = t436;
    *(uint8_t*)0x7fff001fefe4 = t437;
    *(uint8_t*)0x7fff001fefe3 = t438;
    *(uint8_t*)0x7fff001fefe2 = t439;
    *(uint8_t*)0x7fff001fefe1 = t440;
    *(uint64_t*)0x7fff001fefe0 = v7863;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t441;
    *(uint8_t*)0x7fff001fefde = t442;
    *(uint8_t*)0x7fff001fefdd = t443;
    *(uint8_t*)0x7fff001fefdc = t444;
    *(uint8_t*)0x7fff001fefdb = t445;
    *(uint8_t*)0x7fff001fefda = t446;
    *(uint8_t*)0x7fff001fefd9 = t447;
    *(uint64_t*)0x7fff001fefd8 = v7861;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x58e94134648cd280: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x58e94134648cd282: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x58e94134648cd284: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x58e94134648cd286: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x58e94134648cd288: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x58e94134648cd28a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x58e94134648cd28c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x58e94134648cd28e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x58e94134648cd290: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x58e94134648cd292: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x58e94134648cd294: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x58e94134648cd296: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x58e94134648cd298: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x58e94134648cd29a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x58e94134648cd29c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x58e94134648cd29e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x58e94134648cd2a0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x58e94134648cd2a2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;

    // 0x58e94134648cd2a4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t466;
    *(uint8_t*)0x0 = t466;

    // 0x58e94134648cd2a6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t467;
    *(uint8_t*)0x0 = t467;

    // 0x58e94134648cd2a8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t468;
    *(uint8_t*)0x0 = t468;

    // 0x58e94134648cd2aa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t469;
    *(uint8_t*)0x0 = t469;

    // 0x58e94134648cd2ac: add byte ptr [rax], al
    *(uint8_t*)0x0 = t470;
    *(uint8_t*)0x0 = t470;

    // 0x58e94134648cd2ae: add byte ptr [rax], al
    *(uint8_t*)0x0 = t471;
    *(uint8_t*)0x0 = t471;

    // 0x58e94134648cd2b0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t472;
    *(uint8_t*)0x0 = t472;

    // 0x58e94134648cd2b2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x58e94134648cd2b4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x58e94134648cd2b6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x58e94134648cd2b8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x58e94134648cd2ba: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0x58e94134648cd2bc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0x58e94134648cd2be: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0x58e94134648cd2c0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x58e94134648cd2c2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x58e94134648cd2c4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x58e94134648cd2c6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x58e94134648cd2c8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x58e94134648cd2ca: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x58e94134648cd2cc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x58e94134648cd2ce: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x58e94134648cd2d0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x58e94134648cd2d2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x58e94134648cd2d4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;
```
