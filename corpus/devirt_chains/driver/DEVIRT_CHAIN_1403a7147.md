# Devirtualized pseudocode — chain driver_1403a7147

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a7147` |
| seed | `0xcd8d76b448270567` |
| insns_emulated | `3561` |
| expected_insns | `1468` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255a6` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1380 |
| raw mem_writes | 5609 |
| stmts after lifting | 3081 |
| constant-only writes before fold | 1963 |
| constant-only writes after fold  | 1963 |
| byte-stores coalesced | 164 |
| stmts killed by DCE | 1285 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 6.70 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255a8
```

## CSE common sub-expressions

```
    t1 = (v2975 ^ v2403)
    t2 = (v5171 ^ v5169)
    t3 = (v5173 * v5169)
    t4 = (v5184 >> 0x3c)
    t5 = (v5193 >> 0x20)
    t6 = (v5195 >> (zext<64>(extract<7:0>(v5186)) & 0x3f))
    t7 = (v5211 ^ v5209)
    t8 = (v5215 * v5209)
    t9 = (v5226 >> 0x3c)
   t10 = (v5235 >> 0x20)
   t11 = (v5237 >> (zext<64>(extract<7:0>(v5228)) & 0x3f))
   t12 = (v5202 ^ v5180)
   t13 = (v5251 * v5169)
   t14 = (v5244 ^ v5222)
   t15 = (v5262 * v5209)
   t16 = (v5258 ^ v5269)
   t17 = concat(0x0, ((v5337 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5341)
   t19 = (v5355 ^ v5351)
   t20 = (v5357 * v5351)
   t21 = (v5368 >> 0x3c)
   t22 = (v5377 >> 0x20)
   t23 = (v5379 >> (zext<64>(extract<7:0>(v5370)) & 0x3f))
   t24 = (v5386 ^ v5364)
   t25 = (v5393 * v5351)
   t26 = (v5400 ^ v5269)
   t27 = concat(0x0, ((v5435 == 1) ? 0x1 : 0x0))
   t28 = zext<?>(v5439)
   t29 = (v5451 ^ v5449)
   t30 = (v5464 * v5449)
   t31 = (v5475 >> 0x3c)
   t32 = (v5484 >> 0x20)
   t33 = (v5486 >> (zext<64>(extract<7:0>(v5477)) & 0x3f))
   t34 = (v5493 ^ v5471)
   t35 = (v5500 * v5449)
   t36 = (v5507 ^ v5269)
   t37 = concat(0x0, ((v5533 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5537)
   t39 = (v5549 ^ v5547)
   t40 = (v5551 * v5547)
   t41 = (v5562 >> 0x3c)
   t42 = (v5571 >> 0x20)
   t43 = (v5573 >> (zext<64>(extract<7:0>(v5564)) & 0x3f))
   t44 = zext<?>(v5589)
   t45 = (v5580 ^ v5558)
   t46 = (v5617 * v5547)
   t47 = (v5624 ^ v5269)
   t48 = (v5717 + v5667)
   t49 = -(v6280)
   t50 = (v6313 + v6292)
   t51 = (v6338 + v6292)
   t52 = (v6444 + v6436)
   t53 = concat(extract<63:8>(v6509), 0x1)
   t54 = -(v6892)
   t55 = (v7003 * v4592)
   t56 = (v7300 - v7298)
   t57 = (v7310 + v7298)
   t58 = zext<?>(v7358)
   t59 = zext<?>(v7368)
   t60 = zext<?>(v7371)
   t61 = (v7404 + v5628)
   t62 = zext<?>(v7430)
   t63 = zext<?>(v7441)
   t64 = (v7412 >> 0x20)
   t65 = zext<?>(v7478)
   t66 = zext<?>(v7487)
   t67 = (v8161 ^ v2403)
   t68 = (v8781 - v9445)
   t69 = -(v9485)
   t70 = (v9485 + v9509)
   t71 = (v9513 - v9509)
   t72 = (v9573 - v9575)
   t73 = (v9594 + v9575)
   t74 = (v9631 & v9629)
   t75 = (v9619 & v9629)
   t76 = (v9647 >> 0x24)
   t77 = zext<?>(v9665)
   t78 = zext<?>(v9681)
   t79 = zext<?>(v9705)
   t80 = (v9706 << 0x24)
   t81 = (v9608 - v9732)
   t82 = (v9828 * v9732)
   t83 = (v9732 - v9834)
   t84 = (v9830 - v9834)
   t85 = (v9834 + v9844)
   t86 = (v9848 - v9844)
   t87 = (v10050 - v10048)
   t88 = -(v10048)
   t89 = (v10090 + v10074)
   t90 = (v10501 * v10499)
   t91 = (v10507 >> 0x20)
   t92 = (v10516 >> 0x3c)
   t93 = (v10509 >> (zext<64>(extract<7:0>(v10518)) & 0x3f))
   t94 = (v10525 ^ v10503)
   t95 = (v10534 * v10499)
   t96 = (v10541 ^ v10495)
   t97 = (v10497 << 0x30)
   t98 = (v10552 | v10391)
   t99 = (v10566 * v10545)
  t100 = -(v10568)
  t101 = (v10584 * v10545)
  t102 = (v10590 ^ v10495)
  t103 = (v10592 ^ v10586)
  t104 = (v10606 * v10545)
  t105 = (v10612 - v10608)
  t106 = extract<63:56>(v2048)
  t107 = extract<55:48>(v2048)
  t108 = extract<47:40>(v2048)
  t109 = extract<39:32>(v2048)
  t110 = extract<31:24>(v2048)
  t111 = extract<23:16>(v2048)
  t112 = extract<15:8>(v2048)
  t113 = extract<63:56>(v2050)
  t114 = extract<55:48>(v2050)
  t115 = extract<47:40>(v2050)
  t116 = extract<39:32>(v2050)
  t117 = extract<31:24>(v2050)
  t118 = extract<23:16>(v2050)
  t119 = extract<15:8>(v2050)
  t120 = extract<63:56>(v2054)
  t121 = extract<55:48>(v2054)
  t122 = extract<47:40>(v2054)
  t123 = extract<39:32>(v2054)
  t124 = extract<31:24>(v2054)
  t125 = extract<23:16>(v2054)
  t126 = extract<15:8>(v2054)
  t127 = extract<63:56>(v2058)
  t128 = extract<55:48>(v2058)
  t129 = extract<47:40>(v2058)
  t130 = extract<39:32>(v2058)
  t131 = extract<31:24>(v2058)
  t132 = extract<23:16>(v2058)
  t133 = extract<15:8>(v2058)
  t134 = extract<63:56>(v2056)
  t135 = extract<55:48>(v2056)
  t136 = extract<47:40>(v2056)
  t137 = extract<39:32>(v2056)
  t138 = extract<31:24>(v2056)
  t139 = extract<23:16>(v2056)
  t140 = extract<15:8>(v2056)
  t141 = extract<63:56>(v2051)
  t142 = extract<55:48>(v2051)
  t143 = extract<47:40>(v2051)
  t144 = extract<39:32>(v2051)
  t145 = extract<31:24>(v2051)
  t146 = extract<23:16>(v2051)
  t147 = extract<15:8>(v2051)
  t148 = extract<63:56>(v2053)
  t149 = extract<55:48>(v2053)
  t150 = extract<47:40>(v2053)
  t151 = extract<39:32>(v2053)
  t152 = extract<31:24>(v2053)
  t153 = extract<23:16>(v2053)
  t154 = extract<15:8>(v2053)
  t155 = extract<63:56>(v2055)
  t156 = extract<55:48>(v2055)
  t157 = extract<47:40>(v2055)
  t158 = extract<39:32>(v2055)
  t159 = extract<31:24>(v2055)
  t160 = extract<23:16>(v2055)
  t161 = extract<15:8>(v2055)
  t162 = extract<63:56>(v2057)
  t163 = extract<55:48>(v2057)
  t164 = extract<47:40>(v2057)
  t165 = extract<39:32>(v2057)
  t166 = extract<31:24>(v2057)
  t167 = extract<23:16>(v2057)
  t168 = extract<15:8>(v2057)
  t169 = extract<63:56>(v2403)
  t170 = extract<55:48>(v2403)
  t171 = extract<47:40>(v2403)
  t172 = extract<39:32>(v2403)
  t173 = extract<31:24>(v2403)
  t174 = extract<23:16>(v2403)
  t175 = extract<15:8>(v2403)
  t176 = extract<63:56>(v2059)
  t177 = extract<55:48>(v2059)
  t178 = extract<47:40>(v2059)
  t179 = extract<39:32>(v2059)
  t180 = extract<31:24>(v2059)
  t181 = extract<23:16>(v2059)
  t182 = extract<15:8>(v2059)
  t183 = extract<63:56>(v2049)
  t184 = extract<55:48>(v2049)
  t185 = extract<47:40>(v2049)
  t186 = extract<39:32>(v2049)
  t187 = extract<31:24>(v2049)
  t188 = extract<23:16>(v2049)
  t189 = extract<15:8>(v2049)
  t190 = extract<63:56>(v3279)
  t191 = extract<55:48>(v3279)
  t192 = extract<47:40>(v3279)
  t193 = extract<39:32>(v3279)
  t194 = extract<31:24>(v3279)
  t195 = extract<23:16>(v3279)
  t196 = extract<15:8>(v3279)
  t197 = extract<63:56>(v4562)
  t198 = extract<55:48>(v4562)
  t199 = extract<47:40>(v4562)
  t200 = extract<39:32>(v4562)
  t201 = extract<31:24>(v4562)
  t202 = extract<23:16>(v4562)
  t203 = extract<15:8>(v4562)
  t204 = extract<63:56>(v4575)
  t205 = extract<55:48>(v4575)
  t206 = extract<47:40>(v4575)
  t207 = extract<39:32>(v4575)
  t208 = extract<31:24>(v4575)
  t209 = extract<23:16>(v4575)
  t210 = extract<15:8>(v4575)
  t211 = extract<63:56>(v4592)
  t212 = extract<55:48>(v4592)
  t213 = extract<47:40>(v4592)
  t214 = extract<39:32>(v4592)
  t215 = extract<31:24>(v4592)
  t216 = extract<23:16>(v4592)
  t217 = extract<15:8>(v4592)
  t218 = extract<63:56>(v4605)
  t219 = extract<55:48>(v4605)
  t220 = extract<47:40>(v4605)
  t221 = extract<39:32>(v4605)
  t222 = extract<31:24>(v4605)
  t223 = extract<23:16>(v4605)
  t224 = extract<15:8>(v4605)
  t225 = extract<63:56>(v4588)
  t226 = extract<55:48>(v4588)
  t227 = extract<47:40>(v4588)
  t228 = extract<39:32>(v4588)
  t229 = extract<31:24>(v4588)
  t230 = extract<23:16>(v4588)
  t231 = extract<15:8>(v4588)
  t232 = (v5315 - v5322)
  t233 = extract<31:0>(v5339)
  t234 = ((v5337 == 1) ? 0x1 : 0x0)
  t235 = (v5413 - v5420)
  t236 = extract<31:0>(v5437)
  t237 = extract<63:56>(v5353)
  t238 = extract<55:48>(v5353)
  t239 = extract<47:40>(v5353)
  t240 = extract<39:32>(v5353)
  t241 = extract<31:24>(v5353)
  t242 = extract<23:16>(v5353)
  t243 = extract<15:8>(v5353)
  t244 = (v5511 - v5518)
  t245 = extract<31:0>(v5535)
  t246 = ((v5533 == 1) ? 0x1 : 0x0)
  t247 = (v5439 & v5537)
  t248 = extract<63:56>(v5628)
  t249 = extract<55:48>(v5628)
  t250 = extract<47:40>(v5628)
  t251 = extract<39:32>(v5628)
  t252 = extract<31:24>(v5628)
  t253 = extract<23:16>(v5628)
  t254 = extract<15:8>(v5628)
  t255 = extract<63:56>(v6509)
  t256 = extract<55:48>(v6509)
  t257 = extract<47:40>(v6509)
  t258 = extract<39:32>(v6509)
  t259 = extract<31:24>(v6509)
  t260 = extract<23:16>(v6509)
  t261 = extract<15:8>(v6509)
  t262 = extract<63:56>(v6757)
  t263 = extract<55:48>(v6757)
  t264 = extract<47:40>(v6757)
  t265 = extract<39:32>(v6757)
  t266 = extract<31:24>(v6757)
  t267 = extract<23:16>(v6757)
  t268 = extract<15:8>(v6757)
  t269 = extract<63:56>(v6982)
  t270 = extract<55:48>(v6982)
  t271 = extract<47:40>(v6982)
  t272 = extract<39:32>(v6982)
  t273 = extract<31:24>(v6982)
  t274 = extract<23:16>(v6982)
  t275 = extract<15:8>(v6982)
  t276 = extract<63:56>(v7314)
  t277 = extract<55:48>(v7314)
  t278 = extract<47:40>(v7314)
  t279 = extract<39:32>(v7314)
  t280 = extract<31:24>(v7314)
  t281 = extract<23:16>(v7314)
  t282 = extract<15:8>(v7314)
  t283 = (v7368 & extract<31:0>(v5437))
  t284 = extract<31:0>(v7412)
  t285 = (v7430 + 0x4c069f82)
  t286 = extract<31:0>(v7471)
  t287 = (v7478 + 0xec42ed0f)
  t288 = extract<63:56>(v8019)
  t289 = extract<55:48>(v8019)
  t290 = extract<47:40>(v8019)
  t291 = extract<39:32>(v8019)
  t292 = extract<31:24>(v8019)
  t293 = extract<23:16>(v8019)
  t294 = extract<15:8>(v8019)
  t295 = extract<63:56>(v8608)
  t296 = extract<55:48>(v8608)
  t297 = extract<47:40>(v8608)
  t298 = extract<39:32>(v8608)
  t299 = extract<31:24>(v8608)
  t300 = extract<23:16>(v8608)
  t301 = extract<15:8>(v8608)
  t302 = extract<63:56>(v8783)
  t303 = extract<55:48>(v8783)
  t304 = extract<47:40>(v8783)
  t305 = extract<39:32>(v8783)
  t306 = extract<31:24>(v8783)
  t307 = extract<23:16>(v8783)
  t308 = extract<15:8>(v8783)
  t309 = extract<63:56>(v8796)
  t310 = extract<55:48>(v8796)
  t311 = extract<47:40>(v8796)
  t312 = extract<39:32>(v8796)
  t313 = extract<31:24>(v8796)
  t314 = extract<23:16>(v8796)
  t315 = extract<15:8>(v8796)
  t316 = extract<63:56>(v8809)
  t317 = extract<55:48>(v8809)
  t318 = extract<47:40>(v8809)
  t319 = extract<39:32>(v8809)
  t320 = extract<31:24>(v8809)
  t321 = extract<23:16>(v8809)
  t322 = extract<15:8>(v8809)
  t323 = extract<63:56>(v8822)
  t324 = extract<55:48>(v8822)
  t325 = extract<47:40>(v8822)
  t326 = extract<39:32>(v8822)
  t327 = extract<31:24>(v8822)
  t328 = extract<23:16>(v8822)
  t329 = extract<15:8>(v8822)
  t330 = extract<63:56>(v8848)
  t331 = extract<55:48>(v8848)
  t332 = extract<47:40>(v8848)
  t333 = extract<39:32>(v8848)
  t334 = extract<31:24>(v8848)
  t335 = extract<23:16>(v8848)
  t336 = extract<15:8>(v8848)
  t337 = extract<63:56>(v8861)
  t338 = extract<55:48>(v8861)
  t339 = extract<47:40>(v8861)
  t340 = extract<39:32>(v8861)
  t341 = extract<31:24>(v8861)
  t342 = extract<23:16>(v8861)
  t343 = extract<15:8>(v8861)
  t344 = extract<63:56>(v8874)
  t345 = extract<55:48>(v8874)
  t346 = extract<47:40>(v8874)
  t347 = extract<39:32>(v8874)
  t348 = extract<31:24>(v8874)
  t349 = extract<23:16>(v8874)
  t350 = extract<15:8>(v8874)
  t351 = extract<63:56>(v9541)
  t352 = extract<55:48>(v9541)
  t353 = extract<47:40>(v9541)
  t354 = extract<39:32>(v9541)
  t355 = extract<31:24>(v9541)
  t356 = extract<23:16>(v9541)
  t357 = extract<15:8>(v9541)
  t358 = extract<31:0>(v9649)
  t359 = (v9640 - v9633)
  t360 = (extract<31:0>(v9649) + zext<?>(v9675))
  t361 = (v9681 - (v9665 + zext<?>(v9699)))
  t362 = extract<63:56>(v9598)
  t363 = extract<55:48>(v9598)
  t364 = extract<47:40>(v9598)
  t365 = extract<39:32>(v9598)
  t366 = extract<31:24>(v9598)
  t367 = extract<23:16>(v9598)
  t368 = extract<15:8>(v9598)
  t369 = extract<63:56>(v9778)
  t370 = extract<55:48>(v9778)
  t371 = extract<47:40>(v9778)
  t372 = extract<39:32>(v9778)
  t373 = extract<31:24>(v9778)
  t374 = extract<23:16>(v9778)
  t375 = extract<15:8>(v9778)
  t376 = extract<63:56>(v9876)
  t377 = extract<55:48>(v9876)
  t378 = extract<47:40>(v9876)
  t379 = extract<39:32>(v9876)
  t380 = extract<31:24>(v9876)
  t381 = extract<23:16>(v9876)
  t382 = extract<15:8>(v9876)
  t383 = extract<63:56>(v10029)
  t384 = extract<55:48>(v10029)
  t385 = extract<47:40>(v10029)
  t386 = extract<39:32>(v10029)
  t387 = extract<31:24>(v10029)
  t388 = extract<23:16>(v10029)
  t389 = extract<15:8>(v10029)
  t390 = extract<63:56>(v10094)
  t391 = extract<55:48>(v10094)
  t392 = extract<47:40>(v10094)
  t393 = extract<39:32>(v10094)
  t394 = extract<31:24>(v10094)
  t395 = extract<23:16>(v10094)
  t396 = extract<15:8>(v10094)
  t397 = extract<63:56>(v10373)
  t398 = extract<55:48>(v10373)
  t399 = extract<47:40>(v10373)
  t400 = extract<39:32>(v10373)
  t401 = extract<31:24>(v10373)
  t402 = extract<23:16>(v10373)
  t403 = extract<15:8>(v10373)
  t404 = extract<63:56>(v10381)
  t405 = extract<55:48>(v10381)
  t406 = extract<47:40>(v10381)
  t407 = extract<39:32>(v10381)
  t408 = extract<31:24>(v10381)
  t409 = extract<23:16>(v10381)
  t410 = extract<15:8>(v10381)
  t411 = extract<63:56>(v10413)
  t412 = extract<55:48>(v10413)
  t413 = extract<47:40>(v10413)
  t414 = extract<39:32>(v10413)
  t415 = extract<31:24>(v10413)
  t416 = extract<23:16>(v10413)
  t417 = extract<15:8>(v10413)
  t418 = extract<63:56>(v10411)
  t419 = extract<55:48>(v10411)
  t420 = extract<47:40>(v10411)
  t421 = extract<39:32>(v10411)
  t422 = extract<31:24>(v10411)
  t423 = extract<23:16>(v10411)
  t424 = extract<15:8>(v10411)
  t425 = extract<7:0>(v10559)
  t426 = (0x2 * extract<7:0>(v10559))
  t427 = (0x3 * extract<7:0>(v10559))
  t428 = (0x4 * extract<7:0>(v10559))
  t429 = (0x5 * extract<7:0>(v10559))
  t430 = (0x6 * extract<7:0>(v10559))
  t431 = (0x7 * extract<7:0>(v10559))
  t432 = (0x8 * extract<7:0>(v10559))
  t433 = (0x9 * extract<7:0>(v10559))
  t434 = (0xa * extract<7:0>(v10559))
  t435 = (0xb * extract<7:0>(v10559))
  t436 = (0xc * extract<7:0>(v10559))
  t437 = (0xd * extract<7:0>(v10559))
  t438 = (0xe * extract<7:0>(v10559))
  t439 = (0xf * extract<7:0>(v10559))
  t440 = (0x10 * extract<7:0>(v10559))
  t441 = (0x11 * extract<7:0>(v10559))
  t442 = (0x12 * extract<7:0>(v10559))
  t443 = (0x13 * extract<7:0>(v10559))
  t444 = (0x14 * extract<7:0>(v10559))
  t445 = (0x15 * extract<7:0>(v10559))
  t446 = (0x16 * extract<7:0>(v10559))
  t447 = (0x17 * extract<7:0>(v10559))
  t448 = (0x18 * extract<7:0>(v10559))
  t449 = (0x19 * extract<7:0>(v10559))
  t450 = (0x1a * extract<7:0>(v10559))
  t451 = (0x1b * extract<7:0>(v10559))
  t452 = (0x1c * extract<7:0>(v10559))
  t453 = (0x1d * extract<7:0>(v10559))
  t454 = (0x1e * extract<7:0>(v10559))
  t455 = (0x1f * extract<7:0>(v10559))
  t456 = (0x20 * extract<7:0>(v10559))
  t457 = (0x21 * extract<7:0>(v10559))
  t458 = (0x22 * extract<7:0>(v10559))
  t459 = (0x23 * extract<7:0>(v10559))
  t460 = (0x24 * extract<7:0>(v10559))
  t461 = (0x25 * extract<7:0>(v10559))
  t462 = (0x26 * extract<7:0>(v10559))
  t463 = (0x27 * extract<7:0>(v10559))
  t464 = (0x28 * extract<7:0>(v10559))
  t465 = (0x29 * extract<7:0>(v10559))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142435b48: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14110e5d2: mov rbp, rsp
    rbp = v2770;

    // 0x14110e5dc: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14110e5e4: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x14110e5ec: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x14110e64b: mov rax, rdi
    rax = v2884;

    // 0x14110e661: imul rdx, rcx
    rdx = v2906;

    // 0x14110e68d: mov r8, rdx
    r8 = v2967;

    // 0x14110e6a0: mov rax, rdi
    rax = v2986;

    // 0x14110e6b3: imul rdx, rcx
    rdx = v3006;

    // 0x14110e6ce: mov rax, rdi
    rax = v2986;

    // 0x14110e6e1: imul rdx, rcx
    rdx = v3066;

    // 0x14110e71d: mov rax, rdi
    rax = v2986;

    // 0x14110e730: imul rdx, rcx
    rdx = v3164;

    // 0x14110e783: xor r8, qword ptr [r12 + 0x150]
    r8 = t1;

    // 0x14110e792: imul rax, rcx
    rax = v3271;

    // 0x14110e7a8: mov rsi, rdx
    rsi = v3318;

    // 0x14110e7bc: mov rdi, r9
    rdi = v2796;

    // 0x14110e7e3: add r11, rdx
    r11 = v3389;

    // 0x14110e7ed: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14110e7fe: mov rcx, r14
    rcx = v3420;

    // 0x14110e81d: mov rcx, r9
    rcx = v3473;

    // 0x14110e82b: mov r11, rdx
    r11 = v3486;

    // 0x14110e832: add r11, rax
    r11 = v3458;

    // 0x14110e835: mov r13, r11
    r13 = v3499;

    // 0x14110e838: add r11, rcx
    r11 = v3479;

    // 0x14110e885: mov rcx, r11
    rcx = v3509;

    // 0x14110e8cc: mov r14, qword ptr [rbp - 0x70]
    r14 = v3420;

    // 0x14110e8ec: mov rax, r8
    rax = v3546;

    // 0x14110e985: mov rax, rcx
    rax = v4029;

    // 0x14110e9aa: add rax, rcx
    rax = v4077;

    // 0x14110e9be: mov r8, qword ptr [rbp - 0x70]
    r8 = v3420;

    // 0x14110e9c2: mov rax, r8
    rax = v4110;

    // 0x14110e9c5: xor rax, rdx
    rax = v4108;

    // 0x14110e9cc: mov rcx, rax
    rcx = v4121;

    // 0x14110e9d3: mov rsi, rax
    rsi = v4121;

    // 0x14110e9e0: mov r9, rsi
    r9 = v4150;

    // 0x14110e9ed: mov rdi, r8
    rdi = v4110;

    // 0x14110e9f0: mov r10, r8
    r10 = v4110;

    // 0x14110e9f3: xor rdi, rsi
    rdi = v4159;

    // 0x14110e9fa: mov rcx, rdi
    rcx = v4172;

    // 0x14110ea01: mov rax, rdi
    rax = v4172;

    // 0x14110ea08: shr rax, cl
    rax = v4187;

    // 0x14110ea20: mov rsi, r8
    rsi = v4110;

    // 0x14110ea23: xor rsi, rdx
    rsi = v4216;

    // 0x14110ea2a: mov rcx, rsi
    rcx = v4227;

    // 0x14110ea31: mov rdi, rsi
    rdi = v4227;

    // 0x14110ea8d: mov rsi, r10
    rsi = v4163;

    // 0x14110ea90: xor rsi, rdx
    rsi = v4350;

    // 0x14110ea97: mov rcx, rsi
    rcx = v4361;

    // 0x14110ea9e: mov rdi, rsi
    rdi = v4361;

    // 0x14110eae4: mov rsi, r10
    rsi = v4163;

    // 0x14110eae7: xor rsi, rdx
    rsi = v4456;

    // 0x14110eaee: mov rcx, rsi
    rcx = v4467;

    // 0x14110eaf5: mov rdi, rsi
    rdi = v4467;

    // 0x14110eb20: mov rax, qword ptr [rbp - 0x78]
    rax = v2673;

    // 0x14110eb24: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x14110eb2b: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x14110eb33: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x14110eb3e: mov rdi, qword ptr [rax + 0x50]
    rdi = v2054;

    // 0x14110eb42: mov r15, qword ptr [rax + 0xe8]
    r15 = v2051;

    // 0x14110eb49: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x14110eb57: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x14110eb6f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2937;

    // 0x14110eb9b: mov rsi, r10
    rsi = v4163;

    // 0x14110eb9e: mov r9, r10
    r9 = v4163;

    // 0x14110eba1: xor r9, rdx
    r9 = v4659;

    // 0x14110eba8: mov rcx, r9
    rcx = v4672;

    // 0x14110ebaf: mov rax, r9
    rax = v4672;

    // 0x14110ebb6: shr rax, cl
    rax = v4687;

    // 0x14110ebc3: mov r11, rsi
    r11 = v4661;

    // 0x14110ebc6: mov r12, rsi
    r12 = v4661;

    // 0x14110ebc9: xor r11, r10
    r11 = v4701;

    // 0x14110ebd0: mov rcx, r11
    rcx = v4714;

    // 0x14110ebd7: mov rsi, r11
    rsi = v4714;

    // 0x14110ebff: mov r10, rcx
    r10 = v4774;

    // 0x14110ec13: mov rdx, r12
    rdx = v4705;

    // 0x14110ec16: xor rdx, rax
    rdx = v4794;

    // 0x14110ec1d: mov rcx, rdx
    rcx = v4805;

    // 0x14110ec24: mov r9, rdx
    r9 = v4805;

    // 0x14110ec5a: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2796;

    // 0x14110ec7e: sub rax, r8
    rax = v4920;

    // 0x14110ec85: mov rcx, r10
    rcx = v4781;

    // 0x14110ec98: mov r10, r12
    r10 = v4705;

    // 0x14110ec9b: xor r10, r9
    r10 = v4945;

    // 0x14110eca2: mov rcx, r10
    rcx = v4956;

    // 0x14110eca9: mov r11, r10
    r11 = v4956;

    // 0x14110ecbd: mov r13, qword ptr [rbp - 8]
    r13 = v3026;

    // 0x14110ecf5: mov r10, rdx
    r10 = v5053;

    // 0x14110ed06: mov rdi, r12
    rdi = v4705;

    // 0x14110ed09: xor rdi, rdx
    rdi = v5073;

    // 0x14110ed10: mov rcx, rdi
    rcx = v5084;

    // 0x14110ed17: mov r9, rdi
    r9 = v5084;

    // 0x14110ed2b: add rax, r8
    rax = v4890;

    // 0x14110ed2e: sub r9, rax
    r9 = v5124;

    // 0x14110ed42: add r13, rax
    r13 = v5131;

    // 0x14110ed4f: mov r8, r15
    r8 = v4590;

    // 0x14110ed52: xor r8, rsi
    r8 = t2;

    // 0x14110ed55: imul r8, rsi
    r8 = t3;

    // 0x14110ed59: mov rcx, r8
    rcx = v5180;

    // 0x14110ed5c: shr rcx, 0x3c
    rcx = t4;

    // 0x14110ed60: mov rdx, r8
    rdx = v5180;

    // 0x14110ed63: shr rdx, 0x20
    rdx = t5;

    // 0x14110ed67: shr rdx, cl
    rdx = t6;

    // 0x14110ed74: mov r10, r15
    r10 = v4590;

    // 0x14110ed77: mov rdi, r15
    rdi = v4590;

    // 0x14110ed7a: xor r10, r9
    r10 = t7;

    // 0x14110ed7d: imul r10, r9
    r10 = t8;

    // 0x14110ed81: mov rcx, r10
    rcx = v5222;

    // 0x14110ed84: shr rcx, 0x3c
    rcx = t9;

    // 0x14110ed88: mov rax, r10
    rax = v5222;

    // 0x14110ed8b: shr rax, 0x20
    rax = t10;

    // 0x14110ed8f: shr rax, cl
    rax = t11;

    // 0x14110ed92: xor rdx, r8
    rdx = t12;

    // 0x14110ed95: imul rdx, rsi
    rdx = t13;

    // 0x14110ed99: xor rax, r10
    rax = t14;

    // 0x14110ed9c: imul rax, r9
    rax = t15;

    // 0x14110eda9: mov r14, rbx
    r14 = v4894;

    // 0x14110edb6: sub rsi, r13
    rsi = v5286;

    // 0x14110edc7: mov r15, rsi
    r15 = v5309;

    // 0x14110edca: xor rdx, rax
    rdx = t16;

    // 0x14110eddc: sete sil
    rsi = t17;

    // 0x14110ede0: mov ebx, esi
    rbx = t18;

    // 0x14110edf2: mov r9, rdi
    r9 = v5213;

    // 0x14110edf5: mov rsi, rdi
    rsi = v5213;

    // 0x14110edf8: xor rsi, rdx
    rsi = t19;

    // 0x14110edfb: imul rsi, rdx
    rsi = t20;

    // 0x14110edff: mov rcx, rsi
    rcx = v5364;

    // 0x14110ee02: shr rcx, 0x3c
    rcx = t21;

    // 0x14110ee06: mov r8, rsi
    r8 = v5364;

    // 0x14110ee09: shr r8, 0x20
    r8 = t22;

    // 0x14110ee0d: shr r8, cl
    r8 = t23;

    // 0x14110ee10: xor r8, rsi
    r8 = t24;

    // 0x14110ee13: imul r8, rdx
    r8 = t25;

    // 0x14110ee17: mov edx, ebx
    rdx = t18;

    // 0x14110ee1c: xor r8, rax
    r8 = t26;

    // 0x14110ee2e: sete sil
    rsi = t27;

    // 0x14110ee32: mov edi, esi
    rdi = t28;

    // 0x14110ee44: mov r8, r9
    r8 = v5353;

    // 0x14110ee4e: xor r8, rsi
    r8 = t29;

    // 0x14110ee51: imul r8, rsi
    r8 = t30;

    // 0x14110ee55: mov rcx, r8
    rcx = v5471;

    // 0x14110ee58: shr rcx, 0x3c
    rcx = t31;

    // 0x14110ee5c: mov r10, r8
    r10 = v5471;

    // 0x14110ee5f: shr r10, 0x20
    r10 = t32;

    // 0x14110ee63: shr r10, cl
    r10 = t33;

    // 0x14110ee66: xor r10, r8
    r10 = t34;

    // 0x14110ee69: imul r10, rsi
    r10 = t35;

    // 0x14110ee6d: xor r10, rax
    r10 = t36;

    // 0x14110ee7f: sete sil
    rsi = t37;

    // 0x14110ee83: mov r8d, esi
    r8 = t38;

    // 0x14110ee96: mov r10, r9
    r10 = v5353;

    // 0x14110ee99: xor r10, rsi
    r10 = t39;

    // 0x14110ee9c: imul r10, rsi
    r10 = t40;

    // 0x14110eea0: mov rcx, r10
    rcx = v5558;

    // 0x14110eea3: shr rcx, 0x3c
    rcx = t41;

    // 0x14110eea7: mov r11, r10
    r11 = v5558;

    // 0x14110eeaa: shr r11, 0x20
    r11 = t42;

    // 0x14110eeae: shr r11, cl
    r11 = t43;

    // 0x14110eeb1: mov ecx, edi
    rcx = t28;

    // 0x14110eeb3: and ecx, r8d
    rcx = t44;

    // 0x14110eeb8: mov r8, rcx
    r8 = v5597;

    // 0x14110eec2: xor r11, r10
    r11 = t45;

    // 0x14110eec5: imul r11, rsi
    r11 = t46;

    // 0x14110eec9: xor r11, rax
    r11 = t47;

    // 0x14110eed3: mov rdx, r11
    rdx = v5628;

    // 0x14110eed6: sub rdx, r13
    rdx = v5646;

    // 0x14110eedd: sub rdx, r15
    rdx = v5648;

    // 0x14110eeea: mov rsi, r12
    rsi = v4705;

    // 0x14110eeed: mov r11, r12
    r11 = v4705;

    // 0x14110eef0: xor r11, r10
    r11 = v5675;

    // 0x14110eef7: mov rcx, r11
    rcx = v5688;

    // 0x14110eefe: mov rax, r11
    rax = v5688;

    // 0x14110ef12: add rdi, rdx
    rdi = t48;

    // 0x14110ef26: mov r10, r12
    r10 = v4705;

    // 0x14110ef29: xor r10, rdx
    r10 = v5738;

    // 0x14110ef30: mov rcx, r10
    rcx = v5749;

    // 0x14110ef37: mov r11, r10
    r11 = v5749;

    // 0x14110ef4c: mov r8, qword ptr [rbp - 0x80]
    r8 = v3318;

    // 0x14110ef5a: add rbx, r13
    rbx = v5161;

    // 0x14110ef67: sub r9, rbx
    r9 = v5814;

    // 0x14110ef9a: mov r11, r12
    r11 = v4705;

    // 0x14110ef9d: xor r11, r10
    r11 = v5874;

    // 0x14110efa4: mov rcx, r11
    rcx = v5885;

    // 0x14110efab: mov r14, r11
    r14 = v5885;

    // 0x14110efbf: mov r15, qword ptr [rbp - 0x48]
    r15 = v3086;

    // 0x14110efc3: mov r12, qword ptr [rbp - 0x40]
    r12 = v3124;

    // 0x14110effd: mov r14, rsi
    r14 = v5677;

    // 0x14110f000: xor r14, r11
    r14 = v5984;

    // 0x14110f007: mov rcx, r14
    rcx = v5995;

    // 0x14110f00e: mov r12, r14
    r12 = v5995;

    // 0x14110f022: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3233;

    // 0x14110f029: mov r15, qword ptr [rbp - 0x18]
    r15 = v3195;

    // 0x14110f05e: mov r8, rcx
    r8 = v6089;

    // 0x14110f06b: xor rsi, r10
    rsi = v6098;

    // 0x14110f072: mov rcx, rsi
    rcx = v6107;

    // 0x14110f079: mov rdx, rsi
    rdx = v6107;

    // 0x14110f094: mov rax, rdx
    rax = v6147;

    // 0x14110f097: sub rax, r13
    rax = v6165;

    // 0x14110f09a: sub rax, qword ptr [rbp - 0x58]
    rax = v6167;

    // 0x14110f09e: sub rax, rdi
    rax = v6175;

    // 0x14110f0a1: sub rax, r9
    rax = v6183;

    // 0x14110f0b1: add rbx, qword ptr [rbp - 0x28]
    rbx = v4549;

    // 0x14110f0b5: add rbx, r9
    rbx = v6209;

    // 0x14110f0bc: mov r9, r8
    r9 = v6096;

    // 0x14110f0cc: add rbx, rcx
    rbx = v6233;

    // 0x14110f0d3: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4872;

    // 0x14110f0da: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4562;

    // 0x14110f0fe: mov rdx, rsi
    rdx = v6262;

    // 0x14110f101: add rax, rsi
    rax = v6262;

    // 0x14110f104: mov rsi, rcx
    rsi = v6276;

    // 0x14110f107: sub rsi, rdx
    rsi = t49;

    // 0x14110f114: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2796;

    // 0x14110f12b: add rdx, rsi
    rdx = t50;

    // 0x14110f13f: add rdi, rsi
    rdi = t51;

    // 0x14110f142: mov r15, qword ptr [rbp - 8]
    r15 = v5053;

    // 0x14110f146: mov rsi, r15
    rsi = v6354;

    // 0x14110f149: mov r14, qword ptr [rbp - 0xb8]
    r14 = v4907;

    // 0x14110f150: or rsi, r14
    rsi = v6358;

    // 0x14110f15b: add rax, rdx
    rax = v6282;

    // 0x14110f15e: sub rcx, rdx
    rcx = v6276;

    // 0x14110f161: sub rdi, rdx
    rdi = v6346;

    // 0x14110f164: mov r10, qword ptr [rbp - 0xe0]
    r10 = v5597;

    // 0x14110f16b: mov rsi, r10
    rsi = v6406;

    // 0x14110f16e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5296;

    // 0x14110f175: or rsi, r8
    rsi = v6410;

    // 0x14110f17c: mov rdx, rcx
    rdx = v6390;

    // 0x14110f183: sub rdi, rdx
    rdi = v6398;

    // 0x14110f190: add rsi, rdi
    rsi = t52;

    // 0x14110f193: add rax, rdx
    rax = v6382;

    // 0x14110f196: sub rcx, rdx
    rcx = v6390;

    // 0x14110f199: mov r12, qword ptr [rbp - 0x10]
    r12 = v5824;

    // 0x14110f1a1: add rax, rsi
    rax = v6454;

    // 0x14110f1a4: sub rcx, rsi
    rcx = v6462;

    // 0x14110f1a7: mov r11, r9
    r11 = v6229;

    // 0x14110f1b2: add rcx, rax
    rcx = v6476;

    // 0x14110f1c0: mov rsi, rax
    rsi = v6517;

    // 0x14110f1c3: or rsi, rdx
    rsi = v6519;

    // 0x14110f1c6: add rdx, rax
    rdx = v6519;

    // 0x14110f1cc: lea rdi, [rax + rsi]
    rdi = v6538;

    // 0x14110f1f2: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3401;

    // 0x14110f1f9: mov rsi, qword ptr [rbp - 0x138]
    rsi = v4089;

    // 0x14110f215: or rsi, r9
    rsi = v6615;

    // 0x14110f218: mov r9, qword ptr [rbp - 0xe8]
    r9 = v5029;

    // 0x14110f22c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v4575;

    // 0x14110f233: sub rdx, rsi
    rdx = v6642;

    // 0x14110f236: or r10, r11
    r10 = v6492;

    // 0x14110f239: mov r11, r8
    r11 = v6410;

    // 0x14110f23c: or r11, r12
    r11 = v6470;

    // 0x14110f23f: mov r8, r10
    r8 = v6652;

    // 0x14110f242: or r8, r11
    r8 = v6661;

    // 0x14110f252: mov r9, qword ptr [rbp - 0x78]
    r9 = v2673;

    // 0x14110f25d: setne cl
    rcx = t53;

    // 0x14110f260: or cl, al
    rcx = t53;

    // 0x14110f262: and cl, dil
    rcx = t53;

    // 0x14110f268: or rcx, r8
    rcx = v6733;

    // 0x14110f26f: imul rdx, rcx
    rdx = v6644;

    // 0x14110f273: add rdx, rsi
    rdx = v6753;

    // 0x14110f27a: mov rax, qword ptr [rbp - 0x128]
    rax = v4326;

    // 0x14110f288: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4635;

    // 0x14110f292: or r11, r14
    r11 = v6358;

    // 0x14110f295: or r11, r10
    r11 = v6652;

    // 0x14110f298: or rcx, r15
    rcx = v6787;

    // 0x14110f29b: or rcx, r11
    rcx = v6808;

    // 0x14110f29e: mov rax, rcx
    rax = v6815;

    // 0x14110f2ab: imul rcx, rax
    rcx = v6824;

    // 0x14110f2bc: imul rsi, qword ptr [rbp - 0x60]
    rsi = v2792;

    // 0x14110f2c8: mov rdx, r9
    rdx = v6693;

    // 0x14110f2ec: mov rax, qword ptr [rbp - 0xc8]
    rax = v4872;

    // 0x14110f2f3: mov rsi, rax
    rsi = v6888;

    // 0x14110f2f6: mov r9, qword ptr [rbp - 0x100]
    r9 = v5353;

    // 0x14110f307: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4622;

    // 0x14110f31f: add rcx, r9
    rcx = v6892;

    // 0x14110f322: sub rdi, r9
    rdi = t54;

    // 0x14110f333: add rdi, r9
    rdi = v6936;

    // 0x14110f33b: add rcx, rdi
    rcx = v6928;

    // 0x14110f33e: sub r9, rdi
    r9 = v6946;

    // 0x14110f345: add r9, rcx
    r9 = v6962;

    // 0x14110f348: mov r8, rdx
    r8 = v6855;

    // 0x14110f35c: imul rdi, qword ptr [rbp - 0xd0]
    rdi = t55;

    // 0x14110f371: add rdi, r10
    rdi = v7005;

    // 0x14110f378: mov rdx, rax
    rdx = v6888;

    // 0x14110f3a5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3420;

    // 0x14110f3bb: mov rcx, rdx
    rcx = v7055;

    // 0x14110f3c2: add rcx, r14
    rcx = v7051;

    // 0x14110f3d2: mov rax, qword ptr [rbp - 0xd8]
    rax = v3233;

    // 0x14110f3d9: add rax, r9
    rax = v7085;

    // 0x14110f3dc: add rax, rdx
    rax = v7087;

    // 0x14110f3e8: mov r14, rdx
    r14 = v7075;

    // 0x14110f3eb: sub r14, rax
    r14 = v7111;

    // 0x14110f3ee: add r14, rsi
    r14 = v7107;

    // 0x14110f3f1: add rdx, r9
    rdx = v7081;

    // 0x14110f3f4: add rcx, rax
    rcx = v7103;

    // 0x14110f3f7: sub rdx, rax
    rdx = v7129;

    // 0x14110f3fa: mov r9, r14
    r9 = v7121;

    // 0x14110f402: sub rdx, r9
    rdx = v7145;

    // 0x14110f405: add rdx, qword ptr [rbp - 0x150]
    rdx = v4029;

    // 0x14110f40c: add rcx, r9
    rcx = v7155;

    // 0x14110f40f: sub r14, r9
    r14 = v7121;

    // 0x14110f417: add rcx, rdx
    rcx = v7191;

    // 0x14110f41a: sub r14, rdx
    r14 = v7183;

    // 0x14110f422: add r14, rcx
    r14 = v7195;

    // 0x14110f42c: add r10, qword ptr [rbp - 0xd0]
    r10 = v4592;

    // 0x14110f433: or r11, qword ptr [rbp - 8]
    r11 = v5053;

    // 0x14110f437: sub r10, rdi
    r10 = v7234;

    // 0x14110f43e: add rdi, rbx
    rdi = v6859;

    // 0x14110f44e: add rax, r10
    rax = v7257;

    // 0x14110f458: mov rax, qword ptr [rbp - 0x160]
    rax = v3279;

    // 0x14110f45f: mov rcx, qword ptr [rbp - 0x148]
    rcx = v4605;

    // 0x14110f466: sub rcx, rax
    rcx = t56;

    // 0x14110f469: imul rcx, qword ptr [rbp - 0x68]
    rcx = v7302;

    // 0x14110f46e: add rcx, rax
    rcx = t57;

    // 0x14110f48d: mov eax, dword ptr [rbp - 0x8c]
    rax = t58;

    // 0x14110f496: mov r10d, dword ptr [rbp - 0x94]
    r10 = t59;

    // 0x14110f49d: and r10d, dword ptr [rbp - 0x90]
    r10 = t60;

    // 0x14110f4a7: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4549;

    // 0x14110f4ab: mov rax, qword ptr [rbp - 0x50]
    rax = v2794;

    // 0x14110f4cd: add rdx, qword ptr [rbp - 0x130]
    rdx = t61;

    // 0x14110f4de: mov r9, qword ptr [rbp - 0xb0]
    r9 = v5296;

    // 0x14110f4e9: mov edi, edx
    rdi = t62;

    // 0x14110f4eb: sub edi, esi
    rdi = t62;

    // 0x14110f4ed: add edi, r8d
    rdi = t63;

    // 0x14110f501: shr rdx, 0x20
    rdx = t64;

    // 0x14110f505: sub edx, eax
    rdx = t65;

    // 0x14110f507: add edx, r8d
    rdx = t66;

    // 0x14110f58d: mov r14, qword ptr [rbp - 0x78]
    r14 = v2673;

    // 0x14110f5ca: mov r12, r14
    r12 = v7657;

    // 0x14110f617: add rax, r13
    rax = v7841;

    // 0x14110f622: sub r13, rax
    r13 = v7041;

    // 0x14110f62f: add rdx, r13
    rdx = v7863;

    // 0x14110f637: sub r13, rdx
    r13 = v7855;

    // 0x14110f644: add rsi, r13
    rsi = v7885;

    // 0x14110f64c: sub r13, rsi
    r13 = v7877;

    // 0x14110f659: add rdi, r13
    rdi = v7907;

    // 0x14110f661: sub r13, rdi
    r13 = v7899;

    // 0x14110f66e: lea r8, [rcx + r13]
    r8 = v7929;

    // 0x14110f67e: add r15, qword ptr [rbp - 0x50]
    r15 = v2794;

    // 0x14110f682: add r15, rax
    r15 = v7945;

    // 0x14110f685: add r15, rdx
    r15 = v7953;

    // 0x14110f688: add r15, rsi
    r15 = v7961;

    // 0x14110f68b: add r15, rdi
    r15 = v7969;

    // 0x14110f68e: add r15, r8
    r15 = v7977;

    // 0x14110f6a9: pop rbp
    rbp = v2057;

    // 0x140232148: mov rbp, rsp
    rbp = v8024;

    // 0x140232152: mov r8, qword ptr [r12 + 0xa8]
    r8 = v6840;

    // 0x140232161: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1402321a3: mov rax, rdx
    rax = v8061;

    // 0x1402321ad: mov rdx, rsi
    rdx = v8059;

    // 0x1402321b0: mov rdi, rsi
    rdi = v8059;

    // 0x14023222e: imul rdx, r13
    rdx = v8224;

    // 0x140232256: mov r11, rax
    r11 = v8105;

    // 0x14023227d: imul rsi, r13
    rsi = v8304;

    // 0x140232288: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7215;

    // 0x14023229a: mov rdi, rdx
    rdi = v8353;

    // 0x14023229d: xor rdi, r9
    rdi = v8355;

    // 0x1402322a4: mov rcx, rdi
    rcx = v8366;

    // 0x1402322ab: mov rsi, rdi
    rsi = v8366;

    // 0x1402322bf: mov rax, rdx
    rax = v8353;

    // 0x1402322c2: xor rax, r8
    rax = v8395;

    // 0x1402322c9: mov rcx, rax
    rcx = v8406;

    // 0x1402322d0: mov r14, rax
    r14 = v8406;

    // 0x1402322e8: mov rax, r14
    rax = v8453;

    // 0x1402322f5: mov r14, rdx
    r14 = v8353;

    // 0x1402322f8: mov r8, rdx
    r8 = v8353;

    // 0x1402322fb: xor r8, rdi
    r8 = v8459;

    // 0x140232302: mov rcx, r8
    rcx = v8472;

    // 0x140232309: mov rdx, r8
    rdx = v8472;

    // 0x140232327: mov r8, r14
    r8 = v8461;

    // 0x14023232a: mov rdi, r14
    rdi = v8461;

    // 0x140232334: xor r8, r9
    r8 = v8519;

    // 0x14023233b: mov rcx, r8
    rcx = v8543;

    // 0x140232342: mov r14, r8
    r14 = v8543;

    // 0x140232370: xor rbx, qword ptr [r12 + 0x150]
    rbx = t67;

    // 0x140232383: imul r10, r13
    r10 = v8142;

    // 0x140232387: imul r15, r13
    r15 = v8188;

    // 0x140232395: mov r9, r12
    r9 = v7757;

    // 0x1402323b7: xor rdi, r8
    rdi = v8691;

    // 0x1402323be: mov rcx, rdi
    rcx = v8700;

    // 0x1402323c5: mov r13, rdi
    r13 = v8700;

    // 0x1402323ea: mov rax, qword ptr [r9]
    rax = v6241;

    // 0x1402323f1: mov r8, qword ptr [r9 + 8]
    r8 = v6509;

    // 0x1402323f5: mov rax, qword ptr [r9 + 0x30]
    rax = v6757;

    // 0x1402323fd: mov rax, qword ptr [r9 + 0x50]
    rax = v2054;

    // 0x140232405: mov rax, qword ptr [r9 + 0x88]
    rax = v2058;

    // 0x140232410: mov rax, qword ptr [r9 + 0xe8]
    rax = v6982;

    // 0x14023241e: mov rax, qword ptr [r9 + 0x100]
    rax = v7279;

    // 0x14023242c: mov rax, qword ptr [r9 + 0x120]
    rax = v2057;

    // 0x14023243a: mov rax, qword ptr [r9 + 0x158]
    rax = v2059;

    // 0x140232445: mov rax, qword ptr [r9 + 0x170]
    rax = v7314;

    // 0x14023246c: mov r10, rcx
    r10 = v8897;

    // 0x14023247d: mov rsi, rdi
    rsi = v8891;

    // 0x140232480: xor rsi, rdx
    rsi = v8917;

    // 0x140232487: mov rcx, rsi
    rcx = v8928;

    // 0x14023248e: mov r13, rsi
    r13 = v8928;

    // 0x1402324a2: mov r14, rdi
    r14 = v8891;

    // 0x1402324a5: xor r14, rbx
    r14 = v8957;

    // 0x1402324ac: mov rcx, r14
    rcx = v8968;

    // 0x1402324b3: mov r15, r14
    r15 = v8968;

    // 0x1402324cf: mov r10, qword ptr [rbp - 0x30]
    r10 = v8094;

    // 0x1402324e3: sub rdx, r12
    rdx = v9034;

    // 0x1402324ed: imul rdx, rax
    rdx = v9036;

    // 0x140232514: mov r15, rdi
    r15 = v8891;

    // 0x140232517: mov rbx, rdi
    rbx = v8891;

    // 0x14023251a: xor rbx, r11
    rbx = v9094;

    // 0x140232521: mov rcx, rbx
    rcx = v9107;

    // 0x140232528: mov r14, rbx
    r14 = v9107;

    // 0x14023253c: mov rax, qword ptr [rbp - 0x18]
    rax = v8244;

    // 0x140232540: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8334;

    // 0x140232577: mov r10, r15
    r10 = v9096;

    // 0x14023257e: xor r10, rbx
    r10 = v9206;

    // 0x140232585: mov rcx, r10
    rcx = v9228;

    // 0x14023258c: mov r14, r10
    r14 = v9228;

    // 0x1402325c6: xor r15, r14
    r15 = v9305;

    // 0x1402325cd: mov rcx, r15
    rcx = v9314;

    // 0x1402325d4: mov r10, r15
    r10 = v9314;

    // 0x1402325ea: mov rcx, r10
    rcx = v9361;

    // 0x1402325ed: sub rcx, r12
    rcx = v9368;

    // 0x140232600: add r12, qword ptr [rbp - 0x40]
    r12 = v8768;

    // 0x140232618: add rax, rsi
    rax = v9414;

    // 0x14023261f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v8796;

    // 0x140232623: sub r8, rsi
    r8 = t68;

    // 0x140232626: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8105;

    // 0x140232630: mov rdx, r9
    rdx = v8889;

    // 0x14023263b: add r8, rsi
    r8 = v9445;

    // 0x14023264c: sub rdx, r8
    rdx = t69;

    // 0x14023264f: mov r11, qword ptr [rbp - 0x48]
    r11 = v9044;

    // 0x140232653: imul rdx, r11
    rdx = v9499;

    // 0x140232657: sub rcx, r8
    rcx = t69;

    // 0x14023265a: add r8, rdx
    r8 = t70;

    // 0x14023265d: sub rcx, rdx
    rcx = t71;

    // 0x140232664: add rcx, r8
    rcx = v9521;

    // 0x140232667: mov r12, qword ptr [rbp - 0x58]
    r12 = v8663;

    // 0x140232674: mov rcx, qword ptr [rbp - 0x60]
    rcx = v8861;

    // 0x140232678: mov rax, qword ptr [rbp - 0x68]
    rax = v8783;

    // 0x14023267c: sub rcx, rax
    rcx = t72;

    // 0x14023267f: mov r13, rbx
    r13 = v9343;

    // 0x140232682: or r13, r11
    r13 = v9507;

    // 0x140232685: imul rcx, r13
    rcx = v9577;

    // 0x140232689: add rcx, rax
    rcx = t73;

    // 0x14023268c: mov rsi, r9
    rsi = v8889;

    // 0x14023268f: mov rax, qword ptr [rbp - 0x70]
    rax = v8809;

    // 0x140232693: or rsi, rax
    rsi = v9608;

    // 0x140232696: lea rdx, [r9 + rax]
    rdx = v9608;

    // 0x14023269a: mov rdi, rdx
    rdi = v9617;

    // 0x1402326aa: mov r8, rax
    r8 = v9608;

    // 0x1402326ad: and r8, rsi
    r8 = t74;

    // 0x1402326b0: and rdi, rsi
    rdi = t75;

    // 0x1402326b3: mov r14, rax
    r14 = v9608;

    // 0x1402326b6: shr r14, 0x24
    r14 = t76;

    // 0x1402326c1: or r15d, r14d
    r15 = t77;

    // 0x1402326c7: adc r9d, r14d
    r9 = t78;

    // 0x1402326d0: sbb r9d, r15d
    r9 = t79;

    // 0x1402326d8: shl r9, 0x24
    r9 = t80;

    // 0x1402326dc: or r9, rdx
    r9 = v9725;

    // 0x1402326df: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8105;

    // 0x1402326e8: sub rax, r9
    rax = t81;

    // 0x1402326f1: or rdx, rbx
    rdx = v9343;

    // 0x1402326f8: add rdx, r9
    rdx = v9732;

    // 0x14023270d: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8046;

    // 0x14023271c: add rdx, rsi
    rdx = v9799;

    // 0x140232731: imul rdx, r9
    rdx = t82;

    // 0x140232735: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8822;

    // 0x14023273c: sub r9, rsi
    r9 = t83;

    // 0x14023273f: imul r9, r11
    r9 = v9836;

    // 0x140232743: sub rdx, rsi
    rdx = t84;

    // 0x140232746: add rsi, r9
    rsi = t85;

    // 0x140232749: sub rdx, r9
    rdx = t86;

    // 0x140232750: add rdx, rsi
    rdx = v9856;

    // 0x140232765: mov r14, qword ptr [rbp - 0x90]
    r14 = v8461;

    // 0x140232774: add rax, r14
    rax = v9897;

    // 0x140232789: mov r15, qword ptr [rbp - 0x38]
    r15 = v8897;

    // 0x14023279b: add rax, rdx
    rax = v9934;

    // 0x14023279e: imul rax, r11
    rax = v9936;

    // 0x1402327a2: mov rsi, r11
    rsi = v9507;

    // 0x1402327a5: mov r11, qword ptr [rbp - 0x98]
    r11 = v8835;

    // 0x1402327be: add rdi, r11
    rdi = v9950;

    // 0x1402327dd: add r11, r8
    r11 = v9972;

    // 0x1402327e4: add r11, rdi
    r11 = v9962;

    // 0x1402327f2: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v8848;

    // 0x1402327f9: sub rdi, rsi
    rdi = v10015;

    // 0x1402327fc: imul rdi, r13
    rdi = v10017;

    // 0x140232800: add rdi, rsi
    rdi = v10025;

    // 0x14023280b: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8608;

    // 0x140232812: mov r11, qword ptr [rbp - 0xa8]
    r11 = v8874;

    // 0x140232819: sub r11, rsi
    r11 = t87;

    // 0x140232820: mov rdi, qword ptr [rbp - 0x80]
    rdi = v9096;

    // 0x140232824: sub rdi, rsi
    rdi = t88;

    // 0x140232827: add rsi, r11
    rsi = v10048;

    // 0x14023282a: sub rdi, r11
    rdi = v10066;

    // 0x14023282d: imul rdi, r13
    rdi = v10082;

    // 0x140232831: add rdi, rsi
    rdi = t89;

    // 0x140232846: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8768;

    // 0x1402328df: add rcx, qword ptr [rbp - 0xc8]
    rcx = v8059;

    // 0x1402328e9: add rcx, rsi
    rcx = v10301;

    // 0x140232904: pop rbp
    rbp = v8019;

    // 0x140464527: mov rsp, r12
    rsp = v9549;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9541;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9598;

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
    rsi = v9778;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9876;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9907;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9994;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10029;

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
    rdx = v10094;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v10367;

    // 0x14014ff7b: mov rax, rcx
    rax = v10361;

    // 0x14014ff88: mov r10, rsi
    r10 = v10495;

    // 0x14014ff8b: imul r10, r8
    r10 = t90;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10503;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t91;

    // 0x14014ff96: mov rcx, r10
    rcx = v10503;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t92;

    // 0x14014ff9d: shr rbx, cl
    rbx = t93;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v10417;

    // 0x14014ffa3: xor rbx, r10
    rbx = t94;

    // 0x14014ffa6: imul rbx, r8
    rbx = t95;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t96;

    // 0x14014ffad: shl rax, 0x30
    rax = t97;

    // 0x14014ffb1: or rax, r9
    rax = t98;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t99;

    // 0x14014ffc9: neg rcx
    rcx = t100;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t101;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t102;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t103;

    // 0x14014fff8: imul rdx, rbx
    rdx = t104;

    // 0x140150003: sub r9, rdx
    r9 = t105;

    // 0x140150006: mov rdx, rax
    rdx = v10559;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t106;
    *(uint8_t*)0x7fff001fee4e = t107;
    *(uint8_t*)0x7fff001fee4d = t108;
    *(uint8_t*)0x7fff001fee4c = t109;
    *(uint8_t*)0x7fff001fee4b = t110;
    *(uint8_t*)0x7fff001fee4a = t111;
    *(uint8_t*)0x7fff001fee49 = t112;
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
    *(uint8_t*)0x7fff001fee77 = t113;
    *(uint8_t*)0x7fff001fee76 = t114;
    *(uint8_t*)0x7fff001fee75 = t115;
    *(uint8_t*)0x7fff001fee74 = t116;
    *(uint8_t*)0x7fff001fee73 = t117;
    *(uint8_t*)0x7fff001fee72 = t118;
    *(uint8_t*)0x7fff001fee71 = t119;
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
    *(uint8_t*)0x7fff001fee97 = t120;
    *(uint8_t*)0x7fff001fee96 = t121;
    *(uint8_t*)0x7fff001fee95 = t122;
    *(uint8_t*)0x7fff001fee94 = t123;
    *(uint8_t*)0x7fff001fee93 = t124;
    *(uint8_t*)0x7fff001fee92 = t125;
    *(uint8_t*)0x7fff001fee91 = t126;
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
    *(uint8_t*)0x7fff001feecf = t127;
    *(uint8_t*)0x7fff001feece = t128;
    *(uint8_t*)0x7fff001feecd = t129;
    *(uint8_t*)0x7fff001feecc = t130;
    *(uint8_t*)0x7fff001feecb = t131;
    *(uint8_t*)0x7fff001feeca = t132;
    *(uint8_t*)0x7fff001feec9 = t133;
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
    *(uint8_t*)0x7fff001fee27 = t134;
    *(uint8_t*)0x7fff001fee26 = t135;
    *(uint8_t*)0x7fff001fee25 = t136;
    *(uint8_t*)0x7fff001fee24 = t137;
    *(uint8_t*)0x7fff001fee23 = t138;
    *(uint8_t*)0x7fff001fee22 = t139;
    *(uint8_t*)0x7fff001fee21 = t140;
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
    *(uint8_t*)0x7fff001fef2f = t141;
    *(uint8_t*)0x7fff001fef2e = t142;
    *(uint8_t*)0x7fff001fef2d = t143;
    *(uint8_t*)0x7fff001fef2c = t144;
    *(uint8_t*)0x7fff001fef2b = t145;
    *(uint8_t*)0x7fff001fef2a = t146;
    *(uint8_t*)0x7fff001fef29 = t147;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t148;
    *(uint8_t*)0x7fff001fef3e = t149;
    *(uint8_t*)0x7fff001fef3d = t150;
    *(uint8_t*)0x7fff001fef3c = t151;
    *(uint8_t*)0x7fff001fef3b = t152;
    *(uint8_t*)0x7fff001fef3a = t153;
    *(uint8_t*)0x7fff001fef39 = t154;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t155;
    *(uint8_t*)0x7fff001fef46 = t156;
    *(uint8_t*)0x7fff001fef45 = t157;
    *(uint8_t*)0x7fff001fef44 = t158;
    *(uint8_t*)0x7fff001fef43 = t159;
    *(uint8_t*)0x7fff001fef42 = t160;
    *(uint8_t*)0x7fff001fef41 = t161;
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
    *(uint8_t*)0x7fff001fef67 = t162;
    *(uint8_t*)0x7fff001fef66 = t163;
    *(uint8_t*)0x7fff001fef65 = t164;
    *(uint8_t*)0x7fff001fef64 = t165;
    *(uint8_t*)0x7fff001fef63 = t166;
    *(uint8_t*)0x7fff001fef62 = t167;
    *(uint8_t*)0x7fff001fef61 = t168;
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
    *(uint8_t*)0x7fff001fef97 = t169;
    *(uint8_t*)0x7fff001fef96 = t170;
    *(uint8_t*)0x7fff001fef95 = t171;
    *(uint8_t*)0x7fff001fef94 = t172;
    *(uint8_t*)0x7fff001fef93 = t173;
    *(uint8_t*)0x7fff001fef92 = t174;
    *(uint8_t*)0x7fff001fef91 = t175;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t176;
    *(uint8_t*)0x7fff001fef9e = t177;
    *(uint8_t*)0x7fff001fef9d = t178;
    *(uint8_t*)0x7fff001fef9c = t179;
    *(uint8_t*)0x7fff001fef9b = t180;
    *(uint8_t*)0x7fff001fef9a = t181;
    *(uint8_t*)0x7fff001fef99 = t182;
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
    *(uint8_t*)0x7fff001fefb7 = t183;
    *(uint8_t*)0x7fff001fefb6 = t184;
    *(uint8_t*)0x7fff001fefb5 = t185;
    *(uint8_t*)0x7fff001fefb4 = t186;
    *(uint8_t*)0x7fff001fefb3 = t187;
    *(uint8_t*)0x7fff001fefb2 = t188;
    *(uint8_t*)0x7fff001fefb1 = t189;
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

    // 0x1403a715e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142435b59: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142435b6a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14110e5d1: push rbp
    *(uint8_t*)0x7fff001fee37 = t162;
    *(uint8_t*)0x7fff001fee36 = t163;
    *(uint8_t*)0x7fff001fee35 = t164;
    *(uint8_t*)0x7fff001fee34 = t165;
    *(uint8_t*)0x7fff001fee33 = t166;
    *(uint8_t*)0x7fff001fee32 = t167;
    *(uint8_t*)0x7fff001fee31 = t168;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14110e60d: cmp r9, rax
    *(bytes<0>*)<sym> = 0xea79709ccfa086b2;

    // 0x14110e613: mov dword ptr [rbp - 0x2c], ecx
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x14110e622: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf633ab06da6c1ffc;

    // 0x14110e636: cmp r9, rax
    *(bytes<0>*)<sym> = 0xf633ab06da6c1ffb;

    // 0x14110e668: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v2794;

    // 0x14110e66f: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2937;

    // 0x14110e6bd: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v3026;

    // 0x14110e6eb: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3086;

    // 0x14110e70c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3124;

    // 0x14110e737: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x14110e73e: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3195;

    // 0x14110e75f: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0xfc;
    *(uint8_t*)0x7fff001fed5e = 0xc9;
    *(uint8_t*)0x7fff001fed5d = 0xaf;
    *(uint8_t*)0x7fff001fed5c = 0x17;
    *(uint8_t*)0x7fff001fed5b = 0x3d;
    *(uint8_t*)0x7fff001fed5a = 0x81;
    *(uint8_t*)0x7fff001fed59 = 0xd5;
    *(uint64_t*)0x7fff001fed58 = v3233;

    // 0x14110e78b: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t190;
    *(uint8_t*)0x7fff001fecd6 = t191;
    *(uint8_t*)0x7fff001fecd5 = t192;
    *(uint8_t*)0x7fff001fecd4 = t193;
    *(uint8_t*)0x7fff001fecd3 = t194;
    *(uint8_t*)0x7fff001fecd2 = t195;
    *(uint8_t*)0x7fff001fecd1 = t196;
    *(uint64_t*)0x7fff001fecd0 = v3279;

    // 0x14110e7a2: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe82e8ab120eabe2e;

    // 0x14110e7ab: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v3318;

    // 0x14110e7bf: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v2796;

    // 0x14110e7e6: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xeb;
    *(uint8_t*)0x7fff001fecf6 = 0x1b;
    *(uint8_t*)0x7fff001fecf5 = 0x32;
    *(uint8_t*)0x7fff001fecf4 = 0x71;
    *(uint8_t*)0x7fff001fecf3 = 0x66;
    *(uint8_t*)0x7fff001fecf2 = 0x69;
    *(uint8_t*)0x7fff001fecf1 = 0x5;
    *(uint64_t*)0x7fff001fecf0 = v3401;

    // 0x14110e7f5: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3420;

    // 0x14110e812: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3458;

    // 0x14110e83b: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v2673;

    // 0x14110e899: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e8a1: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e8f6: cmp qword ptr [rbp - 0x28], r13
    *(bytes<0>*)<sym> = v3458;

    // 0x14110e8fe: cmp r8, r13
    *(bytes<0>*)<sym> = v3546;

    // 0x14110e90d: test ecx, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e91f: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e940: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e94e: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14110e97a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0xea;
    *(uint8_t*)0x7fff001fece6 = 0x23;
    *(uint8_t*)0x7fff001fece5 = 0x34;
    *(uint8_t*)0x7fff001fece4 = 0x64;
    *(uint8_t*)0x7fff001fece3 = 0xa2;
    *(uint8_t*)0x7fff001fece2 = 0x15;
    *(uint8_t*)0x7fff001fece1 = 0x53;
    *(uint64_t*)0x7fff001fece0 = v4029;

    // 0x14110e9ad: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0xa;
    *(uint8_t*)0x7fff001fecfe = 0x39;
    *(uint8_t*)0x7fff001fecfd = 0xee;
    *(uint8_t*)0x7fff001fecfc = 0xeb;
    *(uint8_t*)0x7fff001fecfb = 0x2c;
    *(uint8_t*)0x7fff001fecfa = 0xa2;
    *(uint8_t*)0x7fff001fecf9 = 0x68;
    *(uint64_t*)0x7fff001fecf8 = v4089;

    // 0x14110ea45: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = 0x6d;
    *(uint8_t*)0x7fff001fecde = 0x51;
    *(uint8_t*)0x7fff001fecdd = 0x4a;
    *(uint8_t*)0x7fff001fecdc = 0xbd;
    *(uint8_t*)0x7fff001fecdb = 0x9f;
    *(uint8_t*)0x7fff001fecda = 0xbe;
    *(uint8_t*)0x7fff001fecd9 = 0x92;
    *(uint64_t*)0x7fff001fecd8 = v4267;

    // 0x14110ea6a: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5651fe198924446f;

    // 0x14110ea71: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v4326;

    // 0x14110ea7d: mov dword ptr [rbp - 0x98], edx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x14110eac0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x58865a63f9f095a4;

    // 0x14110eac7: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4432;

    // 0x14110ead4: mov dword ptr [rbp - 0x9c], edx
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x14110eb1d: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x4e630a177c31cd59;

    // 0x14110eb27: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4549;

    // 0x14110eb2f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t197;
    *(uint8_t*)0x7fff001fedfe = t198;
    *(uint8_t*)0x7fff001fedfd = t199;
    *(uint8_t*)0x7fff001fedfc = t200;
    *(uint8_t*)0x7fff001fedfb = t201;
    *(uint8_t*)0x7fff001fedfa = t202;
    *(uint8_t*)0x7fff001fedf9 = t203;
    *(uint64_t*)0x7fff001fedf8 = v4562;

    // 0x14110eb37: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t204;
    *(uint8_t*)0x7fff001fed26 = t205;
    *(uint8_t*)0x7fff001fed25 = t206;
    *(uint8_t*)0x7fff001fed24 = t207;
    *(uint8_t*)0x7fff001fed23 = t208;
    *(uint8_t*)0x7fff001fed22 = t209;
    *(uint8_t*)0x7fff001fed21 = t210;
    *(uint64_t*)0x7fff001fed20 = v4575;

    // 0x14110eb50: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t211;
    *(uint8_t*)0x7fff001fed66 = t212;
    *(uint8_t*)0x7fff001fed65 = t213;
    *(uint8_t*)0x7fff001fed64 = t214;
    *(uint8_t*)0x7fff001fed63 = t215;
    *(uint8_t*)0x7fff001fed62 = t216;
    *(uint8_t*)0x7fff001fed61 = t217;
    *(uint64_t*)0x7fff001fed60 = v4592;

    // 0x14110eb5e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t218;
    *(uint8_t*)0x7fff001fecee = t219;
    *(uint8_t*)0x7fff001feced = t220;
    *(uint8_t*)0x7fff001fecec = t221;
    *(uint8_t*)0x7fff001feceb = t222;
    *(uint8_t*)0x7fff001fecea = t223;
    *(uint8_t*)0x7fff001fece9 = t224;
    *(uint64_t*)0x7fff001fece8 = v4605;

    // 0x14110eb77: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4622;

    // 0x14110eb82: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4635;

    // 0x14110ec02: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x97;
    *(uint8_t*)0x7fff001fed46 = 0x36;
    *(uint8_t*)0x7fff001fed45 = 0xf1;
    *(uint8_t*)0x7fff001fed44 = 0x10;
    *(uint8_t*)0x7fff001fed43 = 0xd6;
    *(uint8_t*)0x7fff001fed42 = 0xc;
    *(uint8_t*)0x7fff001fed41 = 0xae;
    *(uint64_t*)0x7fff001fed40 = v4774;

    // 0x14110ec45: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xf3;
    *(uint8_t*)0x7fff001fed3e = 0x99;
    *(uint8_t*)0x7fff001fed3d = 0x2f;
    *(uint8_t*)0x7fff001fed3c = 0x70;
    *(uint8_t*)0x7fff001fed3b = 0x9a;
    *(uint8_t*)0x7fff001fed3a = 0x86;
    *(uint8_t*)0x7fff001fed39 = 0xe1;
    *(uint64_t*)0x7fff001fed38 = v4854;

    // 0x14110ec4f: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v4872;

    // 0x14110ec6d: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v4907;

    // 0x14110ecc1: mov qword ptr [rcx + r13], rdi
    *(uint8_t*)0x7fff001feccf = t225;
    *(uint8_t*)0x7fff001fecce = t226;
    *(uint8_t*)0x7fff001feccd = t227;
    *(uint8_t*)0x7fff001feccc = t228;
    *(uint8_t*)0x7fff001feccb = t229;
    *(uint8_t*)0x7fff001fecca = t230;
    *(uint8_t*)0x7fff001fecc9 = t231;
    *(uint64_t*)0x7fff001fecc8 = v4588;

    // 0x14110ece1: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x92;
    *(uint8_t*)0x7fff001fed4e = 0xa8;
    *(uint8_t*)0x7fff001fed4d = 0xfc;
    *(uint8_t*)0x7fff001fed4c = 0x60;
    *(uint8_t*)0x7fff001fed4b = 0x8f;
    *(uint8_t*)0x7fff001fed4a = 0x6b;
    *(uint8_t*)0x7fff001fed49 = 0x48;
    *(uint64_t*)0x7fff001fed48 = v5029;

    // 0x14110ecf8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5053;

    // 0x14110edbc: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5296;

    // 0x14110edd9: cmp rdx, rcx
    *(bytes<0>*)<sym> = t232;

    // 0x14110ede0: mov ebx, esi
    *(bytes<0>*)<sym> = t233;

    // 0x14110ede2: mov dword ptr [rbp - 0x94], esi
    *(uint8_t*)0x7fff001fed9c = t234;
    *(uint32_t*)0x7fff001fed9c = t233;

    // 0x14110ee2b: cmp r8, rcx
    *(bytes<0>*)<sym> = t235;

    // 0x14110ee32: mov edi, esi
    *(bytes<0>*)<sym> = t236;

    // 0x14110ee34: mov dword ptr [rbp - 0x90], esi
    *(uint32_t*)0x7fff001feda0 = t236;

    // 0x14110ee47: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = t237;
    *(uint8_t*)0x7fff001fed36 = t238;
    *(uint8_t*)0x7fff001fed35 = t239;
    *(uint8_t*)0x7fff001fed34 = t240;
    *(uint8_t*)0x7fff001fed33 = t241;
    *(uint8_t*)0x7fff001fed32 = t242;
    *(uint8_t*)0x7fff001fed31 = t243;
    *(uint64_t*)0x7fff001fed30 = v5353;

    // 0x14110ee7c: cmp r10, rcx
    *(bytes<0>*)<sym> = t244;

    // 0x14110ee83: mov r8d, esi
    *(bytes<0>*)<sym> = t245;

    // 0x14110ee86: mov dword ptr [rbp - 0x8c], esi
    *(uint8_t*)0x7fff001feda4 = t246;
    *(uint32_t*)0x7fff001feda4 = t245;

    // 0x14110eeb3: and ecx, r8d
    *(bytes<0>*)<sym> = t247;

    // 0x14110eebb: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5597;

    // 0x14110eecc: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t248;
    *(uint8_t*)0x7fff001fed06 = t249;
    *(uint8_t*)0x7fff001fed05 = t250;
    *(uint8_t*)0x7fff001fed04 = t251;
    *(uint8_t*)0x7fff001fed03 = t252;
    *(uint8_t*)0x7fff001fed02 = t253;
    *(uint8_t*)0x7fff001fed01 = t254;
    *(uint64_t*)0x7fff001fed00 = v5628;

    // 0x14110eed9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5313;

    // 0x14110ef6d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5824;

    // 0x14110ef84: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x48224f7d3b4fe1de;

    // 0x14110ef8a: mov dword ptr [rbp - 0x88], edx
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x14110efc7: mov qword ptr [rcx + r15], r12
    *(uint64_t*)0x7fff001fecc8 = v5918;

    // 0x14110efe7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5404f43ec46e1d67;

    // 0x14110efed: mov dword ptr [rbp - 0x84], edx
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x14110f02d: mov qword ptr [rcx + r15], r8
    *(uint64_t*)0x7fff001fecc8 = v6026;

    // 0x14110f045: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x50548675ec0c67b;

    // 0x14110f08d: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x1f;
    *(uint8_t*)0x7fff001fed2e = 0xdc;
    *(uint8_t*)0x7fff001fed2d = 0x35;
    *(uint8_t*)0x7fff001fed2c = 0x8a;
    *(uint8_t*)0x7fff001fed2b = 0xb4;
    *(uint8_t*)0x7fff001fed2a = 0x31;
    *(uint8_t*)0x7fff001fed29 = 0xc8;
    *(uint64_t*)0x7fff001fed28 = v6147;

    // 0x14110f0cf: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6241;

    // 0x14110f153: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6360;

    // 0x14110f178: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6412;

    // 0x14110f1aa: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v6229;

    // 0x14110f1da: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfffffffffff80001;

    // 0x14110f1e1: cmp rdx, rdi
    *(bytes<0>*)<sym> = v6530;

    // 0x14110f200: mov qword ptr [rax + rdx], rsi
    *(uint8_t*)0x7fff001feccf = 0xa;
    *(uint8_t*)0x7fff001fecce = 0x39;
    *(uint8_t*)0x7fff001feccd = 0xee;
    *(uint8_t*)0x7fff001feccc = 0xeb;
    *(uint8_t*)0x7fff001feccb = 0x2c;
    *(uint8_t*)0x7fff001fecca = 0xa2;
    *(uint8_t*)0x7fff001fecc9 = 0x68;
    *(uint64_t*)0x7fff001fecc8 = v6593;

    // 0x14110f256: mov qword ptr [r9], rbx
    *(uint64_t*)0x7fff001fee40 = v6241;

    // 0x14110f259: mov qword ptr [r9 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t255;
    *(uint8_t*)0x7fff001fee4e = t256;
    *(uint8_t*)0x7fff001fee4d = t257;
    *(uint8_t*)0x7fff001fee4c = t258;
    *(uint8_t*)0x7fff001fee4b = t259;
    *(uint8_t*)0x7fff001fee4a = t260;
    *(uint8_t*)0x7fff001fee49 = t261;
    *(uint64_t*)0x7fff001fee48 = v6509;

    // 0x14110f26b: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v6735;

    // 0x14110f276: mov qword ptr [r9 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t262;
    *(uint8_t*)0x7fff001fee76 = t263;
    *(uint8_t*)0x7fff001fee75 = t264;
    *(uint8_t*)0x7fff001fee74 = t265;
    *(uint8_t*)0x7fff001fee73 = t266;
    *(uint8_t*)0x7fff001fee72 = t267;
    *(uint8_t*)0x7fff001fee71 = t268;
    *(uint64_t*)0x7fff001fee70 = v6757;

    // 0x14110f2c1: mov qword ptr [r9 + 0xa8], rsi
    *(uint64_t*)0x7fff001feee8 = v6840;

    // 0x14110f2e5: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v6868;

    // 0x14110f34b: mov qword ptr [rdx + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t269;
    *(uint8_t*)0x7fff001fef2e = t270;
    *(uint8_t*)0x7fff001fef2d = t271;
    *(uint8_t*)0x7fff001fef2c = t272;
    *(uint8_t*)0x7fff001fef2b = t273;
    *(uint8_t*)0x7fff001fef2a = t274;
    *(uint8_t*)0x7fff001fef29 = t275;
    *(uint64_t*)0x7fff001fef28 = v6982;

    // 0x14110f425: mov qword ptr [r8 + 0xf0], r14
    *(uint64_t*)0x7fff001fef30 = v7215;

    // 0x14110f451: mov qword ptr [r8 + 0x100], rax
    *(uint64_t*)0x7fff001fef40 = v7279;

    // 0x14110f471: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t276;
    *(uint8_t*)0x7fff001fefb6 = t277;
    *(uint8_t*)0x7fff001fefb5 = t278;
    *(uint8_t*)0x7fff001fefb4 = t279;
    *(uint8_t*)0x7fff001fefb3 = t280;
    *(uint8_t*)0x7fff001fefb2 = t281;
    *(uint8_t*)0x7fff001fefb1 = t282;
    *(uint64_t*)0x7fff001fefb0 = v7314;

    // 0x14110f48a: mov dword ptr [rbp - 0x20], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x14110f48d: mov eax, dword ptr [rbp - 0x8c]
    *(bytes<0>*)<sym> = t245;

    // 0x14110f496: mov r10d, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t233;

    // 0x14110f49d: and r10d, dword ptr [rbp - 0x90]
    *(bytes<0>*)<sym> = t283;

    // 0x14110f4e9: mov edi, edx
    *(bytes<0>*)<sym> = t284;

    // 0x14110f4ed: add edi, r8d
    *(bytes<0>*)<sym> = t285;

    // 0x14110f505: sub edx, eax
    *(bytes<0>*)<sym> = t286;

    // 0x14110f507: add edx, r8d
    *(bytes<0>*)<sym> = t287;

    // 0x14110f5dc: mov dword ptr [r14 + 0x1a0], esi
    *(uint32_t*)0x7fff001fefe0 = 0xb3f9607e;

    // 0x14110f5ea: mov dword ptr [r14 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x13bd12f1;

    // 0x14110f606: mov qword ptr [r14 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7822;

    // 0x140232147: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v8019;

    // 0x14023215a: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xf0;
    *(uint64_t*)0x7fff001fed80 = v8046;

    // 0x14023217b: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce561;

    // 0x14023217e: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14023218f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x17550629bccce562;

    // 0x1402321b3: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v8059;

    // 0x140232238: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0xa9;
    *(uint8_t*)0x7fff001fee1e = 0xc;
    *(uint8_t*)0x7fff001fee1d = 0x6d;
    *(uint8_t*)0x7fff001fee1c = 0xf1;
    *(uint64_t*)0x7fff001fee18 = v8244;

    // 0x140232259: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x89;
    *(uint8_t*)0x7fff001fee0d = 0xa3;
    *(uint8_t*)0x7fff001fee0c = 0x6c;
    *(uint8_t*)0x7fff001fee0b = 0x79;
    *(uint8_t*)0x7fff001fee0a = 0x12;
    *(uint8_t*)0x7fff001fee09 = 0x44;
    *(uint64_t*)0x7fff001fee08 = v8105;

    // 0x140232284: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x1;
    *(uint64_t*)0x7fff001fee20 = v8334;

    // 0x14023232d: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8461;

    // 0x140232378: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t295;
    *(uint8_t*)0x7fff001fed7e = t296;
    *(uint8_t*)0x7fff001fed7d = t297;
    *(uint8_t*)0x7fff001fed7c = t298;
    *(uint8_t*)0x7fff001fed7b = t299;
    *(uint8_t*)0x7fff001fed7a = t300;
    *(uint8_t*)0x7fff001fed79 = t301;
    *(uint64_t*)0x7fff001fed78 = v8608;

    // 0x14023237f: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8094;

    // 0x14023238e: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x30;
    *(uint8_t*)0x7fff001fed76 = 0x6c;
    *(uint8_t*)0x7fff001fed75 = 0x2a;
    *(uint8_t*)0x7fff001fed74 = 0x95;
    *(uint8_t*)0x7fff001fed73 = 0x98;
    *(uint8_t*)0x7fff001fed72 = 0xcd;
    *(uint8_t*)0x7fff001fed71 = 0xad;
    *(uint64_t*)0x7fff001fed70 = v8645;

    // 0x1402323e3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xcd7a25865c533982;

    // 0x1402323e6: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v8663;

    // 0x1402323ed: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x61;
    *(uint8_t*)0x7fff001fedf6 = 0x17;
    *(uint8_t*)0x7fff001fedf5 = 0x59;
    *(uint8_t*)0x7fff001fedf4 = 0xbd;
    *(uint8_t*)0x7fff001fedf3 = 0x80;
    *(uint8_t*)0x7fff001fedf2 = 0xe5;
    *(uint8_t*)0x7fff001fedf1 = 0x3a;
    *(uint64_t*)0x7fff001fedf0 = v8768;

    // 0x1402323f9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t302;
    *(uint8_t*)0x7fff001fedce = t303;
    *(uint8_t*)0x7fff001fedcd = t304;
    *(uint8_t*)0x7fff001fedcc = t305;
    *(uint8_t*)0x7fff001fedcb = t306;
    *(uint8_t*)0x7fff001fedca = t307;
    *(uint8_t*)0x7fff001fedc9 = t308;
    *(uint64_t*)0x7fff001fedc8 = v8783;

    // 0x140232401: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t309;
    *(uint8_t*)0x7fff001fede6 = t310;
    *(uint8_t*)0x7fff001fede5 = t311;
    *(uint8_t*)0x7fff001fede4 = t312;
    *(uint8_t*)0x7fff001fede3 = t313;
    *(uint8_t*)0x7fff001fede2 = t314;
    *(uint8_t*)0x7fff001fede1 = t315;
    *(uint64_t*)0x7fff001fede0 = v8796;

    // 0x14023240c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t316;
    *(uint8_t*)0x7fff001fedc6 = t317;
    *(uint8_t*)0x7fff001fedc5 = t318;
    *(uint8_t*)0x7fff001fedc4 = t319;
    *(uint8_t*)0x7fff001fedc3 = t320;
    *(uint8_t*)0x7fff001fedc2 = t321;
    *(uint8_t*)0x7fff001fedc1 = t322;
    *(uint64_t*)0x7fff001fedc0 = v8809;

    // 0x140232417: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t323;
    *(uint8_t*)0x7fff001fedae = t324;
    *(uint8_t*)0x7fff001fedad = t325;
    *(uint8_t*)0x7fff001fedac = t326;
    *(uint8_t*)0x7fff001fedab = t327;
    *(uint8_t*)0x7fff001fedaa = t328;
    *(uint8_t*)0x7fff001feda9 = t329;
    *(uint64_t*)0x7fff001feda8 = v8822;

    // 0x140232425: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8835;

    // 0x140232433: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t330;
    *(uint8_t*)0x7fff001fed96 = t331;
    *(uint8_t*)0x7fff001fed95 = t332;
    *(uint8_t*)0x7fff001fed94 = t333;
    *(uint8_t*)0x7fff001fed93 = t334;
    *(uint8_t*)0x7fff001fed92 = t335;
    *(uint8_t*)0x7fff001fed91 = t336;
    *(uint64_t*)0x7fff001fed90 = v8848;

    // 0x140232441: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t337;
    *(uint8_t*)0x7fff001fedd6 = t338;
    *(uint8_t*)0x7fff001fedd5 = t339;
    *(uint8_t*)0x7fff001fedd4 = t340;
    *(uint8_t*)0x7fff001fedd3 = t341;
    *(uint8_t*)0x7fff001fedd2 = t342;
    *(uint8_t*)0x7fff001fedd1 = t343;
    *(uint64_t*)0x7fff001fedd0 = v8861;

    // 0x14023244c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t344;
    *(uint8_t*)0x7fff001fed8e = t345;
    *(uint8_t*)0x7fff001fed8d = t346;
    *(uint8_t*)0x7fff001fed8c = t347;
    *(uint8_t*)0x7fff001fed8b = t348;
    *(uint8_t*)0x7fff001fed8a = t349;
    *(uint8_t*)0x7fff001fed89 = t350;
    *(uint64_t*)0x7fff001fed88 = v8874;

    // 0x14023246f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8897;

    // 0x1402324e9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9044;

    // 0x140232500: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa1a27353f7ffea84;

    // 0x140232507: mov dword ptr [rbp - 0x1c], esi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140232544: mov qword ptr [rcx + rax], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v9140;

    // 0x140232563: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xcf7d47991f1e1c4d;

    // 0x14023256a: mov dword ptr [rbp - 0x18], esi
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x14023257a: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9096;

    // 0x1402325aa: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x339b61d3fd8a344e;

    // 0x1402325b5: mov dword ptr [rbp - 0x10], ecx
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x14023261b: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x13;
    *(uint8_t*)0x7fff001fedbe = 0x38;
    *(uint8_t*)0x7fff001fedbd = 0x3;
    *(uint8_t*)0x7fff001fedbc = 0x54;
    *(uint8_t*)0x7fff001fedbb = 0x6c;
    *(uint8_t*)0x7fff001fedba = 0x2e;
    *(uint8_t*)0x7fff001fedb9 = 0x4a;
    *(uint64_t*)0x7fff001fedb8 = v9426;

    // 0x14023266b: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = 0x13;
    *(uint8_t*)0x7fff001fee46 = 0x38;
    *(uint8_t*)0x7fff001fee45 = 0x3;
    *(uint8_t*)0x7fff001fee44 = 0x54;
    *(uint8_t*)0x7fff001fee43 = 0x6c;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0x4a;
    *(uint64_t*)0x7fff001fee40 = v9426;

    // 0x14023266f: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t351;
    *(uint8_t*)0x7fff001fee4e = t352;
    *(uint8_t*)0x7fff001fee4d = t353;
    *(uint8_t*)0x7fff001fee4c = t354;
    *(uint8_t*)0x7fff001fee4b = t355;
    *(uint8_t*)0x7fff001fee4a = t356;
    *(uint8_t*)0x7fff001fee49 = t357;
    *(uint64_t*)0x7fff001fee48 = v9541;

    // 0x1402326c1: or r15d, r14d
    *(bytes<0>*)<sym> = t358;

    // 0x1402326c4: cmp rdi, r8
    *(bytes<0>*)<sym> = t359;

    // 0x1402326c7: adc r9d, r14d
    *(bytes<0>*)<sym> = t360;

    // 0x1402326cd: cmp rdi, rdx
    *(bytes<0>*)<sym> = v9640;

    // 0x1402326d0: sbb r9d, r15d
    *(bytes<0>*)<sym> = t361;

    // 0x1402326d3: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t362;
    *(uint8_t*)0x7fff001fee76 = t363;
    *(uint8_t*)0x7fff001fee75 = t364;
    *(uint8_t*)0x7fff001fee74 = t365;
    *(uint8_t*)0x7fff001fee73 = t366;
    *(uint8_t*)0x7fff001fee72 = t367;
    *(uint8_t*)0x7fff001fee71 = t368;
    *(uint64_t*)0x7fff001fee70 = v9598;

    // 0x1402326fb: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t369;
    *(uint8_t*)0x7fff001feece = t370;
    *(uint8_t*)0x7fff001feecd = t371;
    *(uint8_t*)0x7fff001feecc = t372;
    *(uint8_t*)0x7fff001feecb = t373;
    *(uint8_t*)0x7fff001feeca = t374;
    *(uint8_t*)0x7fff001feec9 = t375;
    *(uint64_t*)0x7fff001feec8 = v9778;

    // 0x14023271f: mov qword ptr [r12 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v9809;

    // 0x140232753: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t376;
    *(uint8_t*)0x7fff001fef2e = t377;
    *(uint8_t*)0x7fff001fef2d = t378;
    *(uint8_t*)0x7fff001fef2c = t379;
    *(uint8_t*)0x7fff001fef2b = t380;
    *(uint8_t*)0x7fff001fef2a = t381;
    *(uint8_t*)0x7fff001fef29 = t382;
    *(uint64_t*)0x7fff001fef28 = v9876;

    // 0x140232777: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9907;

    // 0x1402327e7: mov qword ptr [r12 + 0x100], r11
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v9994;

    // 0x140232803: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t383;
    *(uint8_t*)0x7fff001fef66 = t384;
    *(uint8_t*)0x7fff001fef65 = t385;
    *(uint8_t*)0x7fff001fef64 = t386;
    *(uint8_t*)0x7fff001fef63 = t387;
    *(uint8_t*)0x7fff001fef62 = t388;
    *(uint8_t*)0x7fff001fef61 = t389;
    *(uint64_t*)0x7fff001fef60 = v10029;

    // 0x140232834: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t390;
    *(uint8_t*)0x7fff001fefb6 = t391;
    *(uint8_t*)0x7fff001fefb5 = t392;
    *(uint8_t*)0x7fff001fefb4 = t393;
    *(uint8_t*)0x7fff001fefb3 = t394;
    *(uint8_t*)0x7fff001fefb2 = t395;
    *(uint8_t*)0x7fff001fefb1 = t396;
    *(uint64_t*)0x7fff001fefb0 = v10094;

    // 0x140232872: mov dword ptr [r12 + 0x198], esi
    *(uint32_t*)0x7fff001fefd8 = 0xa6714ecc;

    // 0x14023288b: mov dword ptr [r12 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0x2f1bd2e3;

    // 0x14023289d: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v10223;

    // 0x1402328b5: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v10246;

    // 0x14046452a: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x46;
    *(uint8_t*)0x7fff001fee39 = 0x45;
    *(uint64_t*)0x7fff001fee38 = 0x14046452f;

    // 0x140464537: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x46;
    *(uint8_t*)0x7fff001feff9 = 0x45;
    *(uint64_t*)0x7fff001feff8 = 0x14046453b;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t397;
    *(uint8_t*)0x7fff001feff6 = t398;
    *(uint8_t*)0x7fff001feff5 = t399;
    *(uint8_t*)0x7fff001feff4 = t400;
    *(uint8_t*)0x7fff001feff3 = t401;
    *(uint8_t*)0x7fff001feff2 = t402;
    *(uint8_t*)0x7fff001feff1 = t403;
    *(uint64_t*)0x7fff001feff0 = v10373;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t404;
    *(uint8_t*)0x7fff001fefee = t405;
    *(uint8_t*)0x7fff001fefed = t406;
    *(uint8_t*)0x7fff001fefec = t407;
    *(uint8_t*)0x7fff001fefeb = t408;
    *(uint8_t*)0x7fff001fefea = t409;
    *(uint8_t*)0x7fff001fefe9 = t410;
    *(uint64_t*)0x7fff001fefe8 = v10381;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t411;
    *(uint8_t*)0x7fff001fefe6 = t412;
    *(uint8_t*)0x7fff001fefe5 = t413;
    *(uint8_t*)0x7fff001fefe4 = t414;
    *(uint8_t*)0x7fff001fefe3 = t415;
    *(uint8_t*)0x7fff001fefe2 = t416;
    *(uint8_t*)0x7fff001fefe1 = t417;
    *(uint64_t*)0x7fff001fefe0 = v10413;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t418;
    *(uint8_t*)0x7fff001fefde = t419;
    *(uint8_t*)0x7fff001fefdd = t420;
    *(uint8_t*)0x7fff001fefdc = t421;
    *(uint8_t*)0x7fff001fefdb = t422;
    *(uint8_t*)0x7fff001fefda = t423;
    *(uint8_t*)0x7fff001fefd9 = t424;
    *(uint64_t*)0x7fff001fefd8 = v10411;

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
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t438;
    *(uint8_t*)0x0 = t438;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t439;
    *(uint8_t*)0x0 = t439;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t440;
    *(uint8_t*)0x0 = t440;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t441;
    *(uint8_t*)0x0 = t441;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t442;
    *(uint8_t*)0x0 = t442;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t443;
    *(uint8_t*)0x0 = t443;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t444;
    *(uint8_t*)0x0 = t444;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t445;
    *(uint8_t*)0x0 = t445;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t446;
    *(uint8_t*)0x0 = t446;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t447;
    *(uint8_t*)0x0 = t447;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t448;
    *(uint8_t*)0x0 = t448;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t449;
    *(uint8_t*)0x0 = t449;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t450;
    *(uint8_t*)0x0 = t450;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t451;
    *(uint8_t*)0x0 = t451;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t452;
    *(uint8_t*)0x0 = t452;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t453;
    *(uint8_t*)0x0 = t453;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t454;
    *(uint8_t*)0x0 = t454;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t455;
    *(uint8_t*)0x0 = t455;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t456;
    *(uint8_t*)0x0 = t456;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t457;
    *(uint8_t*)0x0 = t457;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t458;
    *(uint8_t*)0x0 = t458;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t459;
    *(uint8_t*)0x0 = t459;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t460;
    *(uint8_t*)0x0 = t460;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t461;
    *(uint8_t*)0x0 = t461;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t462;
    *(uint8_t*)0x0 = t462;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t463;
    *(uint8_t*)0x0 = t463;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t464;
    *(uint8_t*)0x0 = t464;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t465;
    *(uint8_t*)0x0 = t465;
```
