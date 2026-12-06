# Devirtualized pseudocode — chain driver_1403cdbfd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403cdbfd` |
| seed | `0x681f233c4b99f946` |
| insns_emulated | `3453` |
| expected_insns | `956` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9831cae27ba33922` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 899 |
| raw mem_writes | 6069 |
| stmts after lifting | 2182 |
| constant-only writes before fold | 1173 |
| constant-only writes after fold  | 1173 |
| byte-stores coalesced | 118 |
| stmts killed by DCE | 602 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.92 |

## Final register state (meta.final_regs)

```
   rax = 0x9831cae27ba3261c
   rcx = 0x600000000400
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x9831cae27ba33924
```

## CSE common sub-expressions

```
    t1 = (v3414 * v3384)
    t2 = (v3463 + v3444)
    t3 = (v3722 & v3720)
    t4 = (v3769 >> 0x15)
    t5 = (v3771 & v3720)
    t6 = (v3936 >> 0x2a)
    t7 = zext<?>(v3956)
    t8 = zext<?>(v3979)
    t9 = zext<?>(v3982)
   t10 = zext<?>(v3996)
   t11 = (v4418 - v4420)
   t12 = (v4422 + v4411)
   t13 = (v4438 - v4420)
   t14 = (v4430 - v4448)
   t15 = (v4460 + v4452)
   t16 = (v4448 + v4420)
   t17 = (v5048 ^ v5046)
   t18 = (v5050 * v5046)
   t19 = (v5061 >> 0x3c)
   t20 = (v5070 >> 0x20)
   t21 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t22 = (v5079 ^ v5057)
   t23 = (v5095 ^ v5093)
   t24 = (v5097 * v5093)
   t25 = (v5108 >> 0x3c)
   t26 = (v5117 >> 0x20)
   t27 = (v5119 >> (zext<64>(extract<7:0>(v5110)) & 0x3f))
   t28 = (v5086 * v5046)
   t29 = (v5126 ^ v5104)
   t30 = (v5137 * v5093)
   t31 = (v5144 ^ v5133)
   t32 = (v5157 ^ v5155)
   t33 = (v5159 * v5155)
   t34 = (v5170 >> 0x3c)
   t35 = (v5179 >> 0x20)
   t36 = (v5181 >> (zext<64>(extract<7:0>(v5172)) & 0x3f))
   t37 = (v5195 ^ v5148)
   t38 = (v5188 ^ v5166)
   t39 = (v5217 * v5155)
   t40 = (v5224 ^ v5133)
   t41 = (v5235 ^ v5228)
   t42 = (v5293 | v5237)
   t43 = concat(0x0, ((v5300 == 1) ? 0x1 : 0x0))
   t44 = (v5306 ^ v5304)
   t45 = (v5308 * v5304)
   t46 = (v5319 >> 0x3c)
   t47 = (v5328 >> 0x20)
   t48 = (v5330 >> (zext<64>(extract<7:0>(v5321)) & 0x3f))
   t49 = concat(0x0, (((v5300 == 1) ? 0x1 : 0x0) & 0x1))
   t50 = (v5337 ^ v5315)
   t51 = (v5351 * v5304)
   t52 = (v5358 ^ v5133)
   t53 = (v5369 ^ v5362)
   t54 = concat(0x0, ((v5383 == 1) ? 0x1 : 0x0))
   t55 = (v4420 ^ v5400)
   t56 = (v5402 * v5400)
   t57 = (v5413 >> 0x3c)
   t58 = (v5422 >> 0x20)
   t59 = (v5424 >> (zext<64>(extract<7:0>(v5415)) & 0x3f))
   t60 = zext<?>(v5439)
   t61 = zext<?>(v5442)
   t62 = (v5431 ^ v5409)
   t63 = (v5463 * v5400)
   t64 = (v5470 ^ v5133)
   t65 = (v5492 - v5038)
   t66 = (v5494 - v5289)
   t67 = (v5514 ^ v5510)
   t68 = (v5516 * v5510)
   t69 = (v5527 >> 0x3c)
   t70 = (v5536 >> 0x20)
   t71 = (v5538 >> (zext<64>(extract<7:0>(v5529)) & 0x3f))
   t72 = (v5552 + v5502)
   t73 = (v5545 ^ v5523)
   t74 = (v5562 * v5510)
   t75 = (v5575 ^ v5573)
   t76 = (v5577 * v5573)
   t77 = (v5588 >> 0x3c)
   t78 = (v5597 >> 0x20)
   t79 = (v5599 >> (zext<64>(extract<7:0>(v5590)) & 0x3f))
   t80 = (v5606 ^ v5584)
   t81 = (v5613 * v5573)
   t82 = (v5620 ^ v5569)
   t83 = (v5631 ^ v5624)
   t84 = (v5642 ^ v5640)
   t85 = (v5644 * v5640)
   t86 = (v5655 >> 0x3c)
   t87 = (v5664 >> 0x20)
   t88 = (v5666 >> (zext<64>(extract<7:0>(v5657)) & 0x3f))
   t89 = (v5673 ^ v5651)
   t90 = (v5680 * v5640)
   t91 = (v5687 ^ v5569)
   t92 = (v5700 ^ v5698)
   t93 = (v5702 * v5698)
   t94 = (v5713 >> 0x3c)
   t95 = (v5722 >> 0x20)
   t96 = (v5724 >> (zext<64>(extract<7:0>(v5715)) & 0x3f))
   t97 = (v5738 ^ v5691)
   t98 = (v5740 | v5633)
   t99 = (v5731 ^ v5709)
  t100 = (v5754 * v5698)
  t101 = (v5761 ^ v5569)
  t102 = (v5772 ^ v5765)
  t103 = (v5554 * v5450)
  t104 = (v5289 + v5781)
  t105 = (v5796 + v5038)
  t106 = (v5806 - v5798)
  t107 = (v5774 | v5747)
  t108 = concat(0x0, ((v5845 == 1) ? 0x1 : 0x0))
  t109 = (v5851 ^ v5849)
  t110 = (v5853 * v5849)
  t111 = (v5864 >> 0x3c)
  t112 = (v5873 >> 0x20)
  t113 = (v5875 >> (zext<64>(extract<7:0>(v5866)) & 0x3f))
  t114 = (v5882 ^ v5860)
  t115 = (v5913 * v5849)
  t116 = (v5920 ^ v5569)
  t117 = (v5942 - v5038)
  t118 = (v5944 - v5289)
  t119 = (v5952 - v5781)
  t120 = (v5976 + v5968)
  t121 = (v5798 + v4093)
  t122 = (v6002 + v5994)
  t123 = (v6039 * v6046)
  t124 = (v6046 * v6056)
  t125 = -(v6078)
  t126 = (v6084 + v6070)
  t127 = (v6111 + v3444)
  t128 = (v6127 * v6129)
  t129 = (v6119 - v6078)
  t130 = (v6135 - v6131)
  t131 = (v6151 + v6143)
  t132 = (v6078 + v6062)
  t133 = (v6169 - v6131)
  t134 = (v6161 + v6131)
  t135 = (v6230 - v6223)
  t136 = (v6240 + v6232)
  t137 = (v6250 | v5237)
  t138 = (v6252 | v5197)
  t139 = concat(extract<63:8>(v6323), ((v6328 == 0) ? 0x1 : 0x0))
  t140 = concat(extract<63:8>(v6323), (((v6328 == 0) ? 0x1 : 0x0) & 0x6))
  t141 = zext<?>(v6347)
  t142 = (v6350 * v6242)
  t143 = (v6408 | v6402)
  t144 = (v6422 * v6415)
  t145 = (v6428 + v6424)
  t146 = (v6430 * v4119)
  t147 = (v6549 | v6076)
  t148 = (v6572 * v6564)
  t149 = (v6605 + v6597)
  t150 = (v6609 * v6553)
  t151 = (v6755 * v6779)
  t152 = (v6763 - v6781)
  t153 = (v6771 + v6781)
  t154 = (v6801 + v6793)
  t155 = (v6607 - v6840)
  t156 = (v6855 + v6847)
  t157 = (v6887 + v6881)
  t158 = (v6916 * v6918)
  t159 = (v6935 * v6931)
  t160 = (v6937 + v6920)
  t161 = (v6931 * v6914)
  t162 = (v6953 * v6918)
  t163 = (v6959 * v6918)
  t164 = (v6955 + v6949)
  t165 = (v6961 + v6949)
  t166 = (v6965 * v6779)
  t167 = (v6941 + v6981)
  t168 = (v6973 - v6981)
  t169 = (v7028 * v7030)
  t170 = (v7062 * v7030)
  t171 = (v7050 + v7078)
  t172 = -(v7078)
  t173 = (v7042 * v7030)
  t174 = (v7098 + v7090)
  t175 = (v7102 * v6632)
  t176 = (v7114 * v7030)
  t177 = (v7116 + v7090)
  t178 = (v7082 + v7110)
  t179 = (v7120 - v7110)
  t180 = (v7169 * v7176)
  t181 = (v7196 * v7030)
  t182 = (v7198 + v6597)
  t183 = (v7176 * v7182)
  t184 = (v7188 + v7216)
  t185 = (v7202 - v7216)
  t186 = -(v7216)
  t187 = (v7236 + v7214)
  t188 = (v7313 + v5474)
  t189 = (v7307 + v5924)
  t190 = (v7321 * v6985)
  t191 = (v7329 - v7337)
  t192 = (v7349 + v7341)
  t193 = (v7359 + v7337)
  t194 = (v7375 + v7367)
  t195 = (v7448 * v6985)
  t196 = (v7438 - v7456)
  t197 = (v7468 + v7460)
  t198 = (v7490 + v7482)
  t199 = (v7520 + v7456)
  t200 = (v7552 + v7544)
  t201 = (v7554 + v6016)
  t202 = extract<63:56>(v2048)
  t203 = extract<55:48>(v2048)
  t204 = extract<47:40>(v2048)
  t205 = extract<39:32>(v2048)
  t206 = extract<31:24>(v2048)
  t207 = extract<23:16>(v2048)
  t208 = extract<15:8>(v2048)
  t209 = extract<63:56>(v2050)
  t210 = extract<55:48>(v2050)
  t211 = extract<47:40>(v2050)
  t212 = extract<39:32>(v2050)
  t213 = extract<31:24>(v2050)
  t214 = extract<23:16>(v2050)
  t215 = extract<15:8>(v2050)
  t216 = extract<63:56>(v2054)
  t217 = extract<55:48>(v2054)
  t218 = extract<47:40>(v2054)
  t219 = extract<39:32>(v2054)
  t220 = extract<31:24>(v2054)
  t221 = extract<23:16>(v2054)
  t222 = extract<15:8>(v2054)
  t223 = extract<63:56>(v2058)
  t224 = extract<55:48>(v2058)
  t225 = extract<47:40>(v2058)
  t226 = extract<39:32>(v2058)
  t227 = extract<31:24>(v2058)
  t228 = extract<23:16>(v2058)
  t229 = extract<15:8>(v2058)
  t230 = extract<63:56>(v2056)
  t231 = extract<55:48>(v2056)
  t232 = extract<47:40>(v2056)
  t233 = extract<39:32>(v2056)
  t234 = extract<31:24>(v2056)
  t235 = extract<23:16>(v2056)
  t236 = extract<15:8>(v2056)
  t237 = extract<63:56>(v2051)
  t238 = extract<55:48>(v2051)
  t239 = extract<47:40>(v2051)
  t240 = extract<39:32>(v2051)
  t241 = extract<31:24>(v2051)
  t242 = extract<23:16>(v2051)
  t243 = extract<15:8>(v2051)
  t244 = extract<63:56>(v2053)
  t245 = extract<55:48>(v2053)
  t246 = extract<47:40>(v2053)
  t247 = extract<39:32>(v2053)
  t248 = extract<31:24>(v2053)
  t249 = extract<23:16>(v2053)
  t250 = extract<15:8>(v2053)
  t251 = extract<63:56>(v2055)
  t252 = extract<55:48>(v2055)
  t253 = extract<47:40>(v2055)
  t254 = extract<39:32>(v2055)
  t255 = extract<31:24>(v2055)
  t256 = extract<23:16>(v2055)
  t257 = extract<15:8>(v2055)
  t258 = extract<63:56>(v2057)
  t259 = extract<55:48>(v2057)
  t260 = extract<47:40>(v2057)
  t261 = extract<39:32>(v2057)
  t262 = extract<31:24>(v2057)
  t263 = extract<23:16>(v2057)
  t264 = extract<15:8>(v2057)
  t265 = extract<63:56>(v2403)
  t266 = extract<55:48>(v2403)
  t267 = extract<47:40>(v2403)
  t268 = extract<39:32>(v2403)
  t269 = extract<31:24>(v2403)
  t270 = extract<23:16>(v2403)
  t271 = extract<15:8>(v2403)
  t272 = extract<63:56>(v2059)
  t273 = extract<55:48>(v2059)
  t274 = extract<47:40>(v2059)
  t275 = extract<39:32>(v2059)
  t276 = extract<31:24>(v2059)
  t277 = extract<23:16>(v2059)
  t278 = extract<15:8>(v2059)
  t279 = extract<63:56>(v2049)
  t280 = extract<55:48>(v2049)
  t281 = extract<47:40>(v2049)
  t282 = extract<39:32>(v2049)
  t283 = extract<31:24>(v2049)
  t284 = extract<23:16>(v2049)
  t285 = extract<15:8>(v2049)
  t286 = extract<63:56>(v3380)
  t287 = extract<55:48>(v3380)
  t288 = extract<47:40>(v3380)
  t289 = extract<39:32>(v3380)
  t290 = extract<31:24>(v3380)
  t291 = extract<23:16>(v3380)
  t292 = extract<15:8>(v3380)
  t293 = extract<63:56>(v3444)
  t294 = extract<55:48>(v3444)
  t295 = extract<47:40>(v3444)
  t296 = extract<39:32>(v3444)
  t297 = extract<31:24>(v3444)
  t298 = extract<23:16>(v3444)
  t299 = extract<15:8>(v3444)
  t300 = extract<63:56>(v3476)
  t301 = extract<55:48>(v3476)
  t302 = extract<47:40>(v3476)
  t303 = extract<39:32>(v3476)
  t304 = extract<31:24>(v3476)
  t305 = extract<23:16>(v3476)
  t306 = extract<15:8>(v3476)
  t307 = extract<63:56>(v3718)
  t308 = extract<55:48>(v3718)
  t309 = extract<47:40>(v3718)
  t310 = extract<39:32>(v3718)
  t311 = extract<31:24>(v3718)
  t312 = extract<23:16>(v3718)
  t313 = extract<15:8>(v3718)
  t314 = (0x1fffff & extract<31:0>(v3949))
  t315 = extract<31:0>(v3949)
  t316 = (v3979 >> 0x15)
  t317 = extract<31:0>(v3778)
  t318 = extract<63:56>(v4106)
  t319 = extract<55:48>(v4106)
  t320 = extract<47:40>(v4106)
  t321 = extract<39:32>(v4106)
  t322 = extract<31:24>(v4106)
  t323 = extract<23:16>(v4106)
  t324 = extract<15:8>(v4106)
  t325 = extract<63:56>(v4119)
  t326 = extract<55:48>(v4119)
  t327 = extract<47:40>(v4119)
  t328 = extract<39:32>(v4119)
  t329 = extract<31:24>(v4119)
  t330 = extract<23:16>(v4119)
  t331 = extract<15:8>(v4119)
  t332 = extract<63:56>(v4132)
  t333 = extract<55:48>(v4132)
  t334 = extract<47:40>(v4132)
  t335 = extract<39:32>(v4132)
  t336 = extract<31:24>(v4132)
  t337 = extract<23:16>(v4132)
  t338 = extract<15:8>(v4132)
  t339 = extract<63:56>(v4145)
  t340 = extract<55:48>(v4145)
  t341 = extract<47:40>(v4145)
  t342 = extract<39:32>(v4145)
  t343 = extract<31:24>(v4145)
  t344 = extract<23:16>(v4145)
  t345 = extract<15:8>(v4145)
  t346 = extract<63:56>(v4158)
  t347 = extract<55:48>(v4158)
  t348 = extract<47:40>(v4158)
  t349 = extract<39:32>(v4158)
  t350 = extract<31:24>(v4158)
  t351 = extract<23:16>(v4158)
  t352 = extract<15:8>(v4158)
  t353 = extract<63:56>(v4171)
  t354 = extract<55:48>(v4171)
  t355 = extract<47:40>(v4171)
  t356 = extract<39:32>(v4171)
  t357 = extract<31:24>(v4171)
  t358 = extract<23:16>(v4171)
  t359 = extract<15:8>(v4171)
  t360 = extract<63:56>(v4482)
  t361 = extract<55:48>(v4482)
  t362 = extract<47:40>(v4482)
  t363 = extract<39:32>(v4482)
  t364 = extract<31:24>(v4482)
  t365 = extract<23:16>(v4482)
  t366 = extract<15:8>(v4482)
  t367 = extract<63:56>(v5197)
  t368 = extract<55:48>(v5197)
  t369 = extract<47:40>(v5197)
  t370 = extract<39:32>(v5197)
  t371 = extract<31:24>(v5197)
  t372 = extract<23:16>(v5197)
  t373 = extract<15:8>(v5197)
  t374 = extract<63:56>(v5237)
  t375 = extract<55:48>(v5237)
  t376 = extract<47:40>(v5237)
  t377 = extract<39:32>(v5237)
  t378 = extract<31:24>(v5237)
  t379 = extract<23:16>(v5237)
  t380 = extract<15:8>(v5237)
  t381 = extract<63:56>(v5378)
  t382 = extract<55:48>(v5378)
  t383 = extract<47:40>(v5378)
  t384 = extract<39:32>(v5378)
  t385 = extract<31:24>(v5378)
  t386 = extract<23:16>(v5378)
  t387 = extract<15:8>(v5378)
  t388 = (((v5300 == 1) ? 0x1 : 0x0) & 0x1)
  t389 = zext<?>(v5438)
  t390 = (extract<31:0>(v5398) & v5439)
  t391 = extract<63:56>(v5443)
  t392 = extract<55:48>(v5443)
  t393 = extract<47:40>(v5443)
  t394 = extract<39:32>(v5443)
  t395 = extract<31:24>(v5442)
  t396 = extract<23:16>(v5442)
  t397 = extract<15:8>(v5442)
  t398 = extract<63:56>(v5474)
  t399 = extract<55:48>(v5474)
  t400 = extract<47:40>(v5474)
  t401 = extract<39:32>(v5474)
  t402 = extract<31:24>(v5474)
  t403 = extract<23:16>(v5474)
  t404 = extract<15:8>(v5474)
  t405 = extract<63:56>(v5893)
  t406 = extract<55:48>(v5893)
  t407 = extract<47:40>(v5893)
  t408 = extract<39:32>(v5893)
  t409 = extract<31:24>(v5893)
  t410 = extract<23:16>(v5893)
  t411 = extract<15:8>(v5893)
  t412 = extract<63:56>(v5924)
  t413 = extract<55:48>(v5924)
  t414 = extract<47:40>(v5924)
  t415 = extract<39:32>(v5924)
  t416 = extract<31:24>(v5924)
  t417 = extract<23:16>(v5924)
  t418 = extract<15:8>(v5924)
  t419 = extract<63:56>(v6016)
  t420 = extract<55:48>(v6016)
  t421 = extract<47:40>(v6016)
  t422 = extract<39:32>(v6016)
  t423 = extract<31:24>(v6016)
  t424 = extract<23:16>(v6016)
  t425 = extract<15:8>(v6016)
  t426 = (((v6328 == 0) ? 0x1 : 0x0) & 0x6)
  t427 = zext<?>(v6346)
  t428 = extract<63:56>(v6024)
  t429 = extract<55:48>(v6024)
  t430 = extract<47:40>(v6024)
  t431 = extract<39:32>(v6024)
  t432 = extract<31:24>(v6024)
  t433 = extract<23:16>(v6024)
  t434 = extract<15:8>(v6024)
  t435 = extract<63:56>(v6213)
  t436 = extract<55:48>(v6213)
  t437 = extract<47:40>(v6213)
  t438 = extract<39:32>(v6213)
  t439 = extract<31:24>(v6213)
  t440 = extract<23:16>(v6213)
  t441 = extract<15:8>(v6213)
  t442 = extract<63:56>(v6371)
  t443 = extract<55:48>(v6371)
  t444 = extract<47:40>(v6371)
  t445 = extract<39:32>(v6371)
  t446 = extract<31:24>(v6371)
  t447 = extract<23:16>(v6371)
  t448 = extract<15:8>(v6371)
  t449 = extract<63:56>(v6438)
  t450 = extract<55:48>(v6438)
  t451 = extract<47:40>(v6438)
  t452 = extract<39:32>(v6438)
  t453 = extract<31:24>(v6438)
  t454 = extract<23:16>(v6438)
  t455 = extract<15:8>(v6438)
  t456 = extract<63:56>(v6617)
  t457 = extract<55:48>(v6617)
  t458 = extract<47:40>(v6617)
  t459 = extract<39:32>(v6617)
  t460 = extract<31:24>(v6617)
  t461 = extract<23:16>(v6617)
  t462 = extract<15:8>(v6617)
  t463 = extract<63:56>(v6632)
  t464 = extract<55:48>(v6632)
  t465 = extract<47:40>(v6632)
  t466 = extract<39:32>(v6632)
  t467 = extract<31:24>(v6632)
  t468 = extract<23:16>(v6632)
  t469 = extract<15:8>(v6632)
  t470 = extract<63:56>(v6817)
  t471 = extract<55:48>(v6817)
  t472 = extract<47:40>(v6817)
  t473 = extract<39:32>(v6817)
  t474 = extract<31:24>(v6817)
  t475 = extract<23:16>(v6817)
  t476 = extract<15:8>(v6817)
  t477 = extract<63:56>(v6895)
  t478 = extract<55:48>(v6895)
  t479 = extract<47:40>(v6895)
  t480 = extract<39:32>(v6895)
  t481 = extract<31:24>(v6895)
  t482 = extract<23:16>(v6895)
  t483 = extract<15:8>(v6895)
  t484 = extract<63:56>(v7007)
  t485 = extract<55:48>(v7007)
  t486 = extract<47:40>(v7007)
  t487 = extract<39:32>(v7007)
  t488 = extract<31:24>(v7007)
  t489 = extract<23:16>(v7007)
  t490 = extract<15:8>(v7007)
  t491 = extract<63:56>(v7148)
  t492 = extract<55:48>(v7148)
  t493 = extract<47:40>(v7148)
  t494 = extract<39:32>(v7148)
  t495 = extract<31:24>(v7148)
  t496 = extract<23:16>(v7148)
  t497 = extract<15:8>(v7148)
  t498 = extract<63:56>(v7280)
  t499 = extract<55:48>(v7280)
  t500 = extract<47:40>(v7280)
  t501 = extract<39:32>(v7280)
  t502 = extract<31:24>(v7280)
  t503 = extract<23:16>(v7280)
  t504 = extract<15:8>(v7280)
  t505 = extract<63:56>(v7391)
  t506 = extract<55:48>(v7391)
  t507 = extract<47:40>(v7391)
  t508 = extract<39:32>(v7391)
  t509 = extract<31:24>(v7391)
  t510 = extract<23:16>(v7391)
  t511 = extract<15:8>(v7391)
  t512 = extract<7:0>(v7630)
  t513 = (0x2 * extract<7:0>(v7630))
  t514 = (0x3 * extract<7:0>(v7630))
  t515 = (0x4 * extract<7:0>(v7630))
  t516 = (0x5 * extract<7:0>(v7630))
  t517 = (0x6 * extract<7:0>(v7630))
  t518 = (0x7 * extract<7:0>(v7630))
  t519 = (0x8 * extract<7:0>(v7630))
  t520 = (0x9 * extract<7:0>(v7630))
  t521 = (0xa * extract<7:0>(v7630))
  t522 = (0xb * extract<7:0>(v7630))
  t523 = (0xc * extract<7:0>(v7630))
  t524 = (0xd * extract<7:0>(v7630))
  t525 = (0xe * extract<7:0>(v7630))
  t526 = (0xf * extract<7:0>(v7630))
  t527 = (0x10 * extract<7:0>(v7630))
  t528 = (0x11 * extract<7:0>(v7630))
  t529 = (0x12 * extract<7:0>(v7630))
  t530 = (0x13 * extract<7:0>(v7630))
  t531 = (0x14 * extract<7:0>(v7630))
  t532 = (0x15 * extract<7:0>(v7630))
  t533 = (0x16 * extract<7:0>(v7630))
  t534 = (0x17 * extract<7:0>(v7630))
  t535 = (0x18 * extract<7:0>(v7630))
  t536 = (0x19 * extract<7:0>(v7630))
  t537 = (0x1a * extract<7:0>(v7630))
  t538 = (0x1b * extract<7:0>(v7630))
  t539 = (0x1c * extract<7:0>(v7630))
  t540 = (0x1d * extract<7:0>(v7630))
  t541 = (0x1e * extract<7:0>(v7630))
  t542 = (0x1f * extract<7:0>(v7630))
  t543 = (0x20 * extract<7:0>(v7630))
  t544 = (0x21 * extract<7:0>(v7630))
  t545 = (0x22 * extract<7:0>(v7630))
  t546 = (0x23 * extract<7:0>(v7630))
  t547 = (0x24 * extract<7:0>(v7630))
  t548 = (0x25 * extract<7:0>(v7630))
  t549 = (0x26 * extract<7:0>(v7630))
  t550 = (0x27 * extract<7:0>(v7630))
  t551 = (0x28 * extract<7:0>(v7630))
  t552 = (0x29 * extract<7:0>(v7630))
  t553 = (0x2a * extract<7:0>(v7630))
  t554 = (0x2b * extract<7:0>(v7630))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14004958b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140758d11: mov rbp, rsp
    rbp = v2770;

    // 0x140758d1b: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140758d23: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140758d32: mov rbx, qword ptr [r12 + 0xf0]
    rbx = v2406;

    // 0x140758d3a: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140758d71: mov r8, rdx
    r8 = v2849;

    // 0x140758d7e: mov rcx, rsi
    rcx = v2855;

    // 0x140758d91: imul rdx, r8
    rdx = v2875;

    // 0x140758d95: mov r13, r8
    r13 = v2851;

    // 0x140758dd4: mov r8, rbx
    r8 = v2807;

    // 0x140758dd7: xor r8, rdi
    r8 = v2965;

    // 0x140758dde: mov rcx, r8
    rcx = v2976;

    // 0x140758de5: mov rdx, r8
    rdx = v2976;

    // 0x140758df9: mov r10, rbx
    r10 = v2807;

    // 0x140758dfc: xor r10, r9
    r10 = v3005;

    // 0x140758e03: mov rcx, r10
    rcx = v3016;

    // 0x140758e0a: mov r15, r10
    r15 = v3016;

    // 0x140758e3c: mov r8, rbx
    r8 = v2807;

    // 0x140758e3f: xor r8, rdx
    r8 = v3083;

    // 0x140758e46: mov rcx, r8
    rcx = v3094;

    // 0x140758e4d: mov r9, r8
    r9 = v3094;

    // 0x140758e8e: mov r8, rbx
    r8 = v2807;

    // 0x140758e91: xor r8, rdi
    r8 = v3185;

    // 0x140758e98: mov rcx, r8
    rcx = v3196;

    // 0x140758e9f: mov r9, r8
    r9 = v3196;

    // 0x140758f0e: or rax, rdx
    rax = v3279;

    // 0x140758f18: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x140758f1d: mov rsi, rax
    rsi = v3362;

    // 0x140758f20: mov rax, rdx
    rax = v3380;

    // 0x140758f42: imul rdx, rax
    rdx = t1;

    // 0x140758f50: mov rax, rsi
    rax = v3397;

    // 0x140758f5e: add rdx, rax
    rdx = v3421;

    // 0x140758f71: add rax, rdx
    rax = t2;

    // 0x140758f7b: imul r8, r13
    r8 = v3327;

    // 0x140758fc6: imul rax, rdx
    rax = v3570;

    // 0x140758ff5: mov rsi, rdx
    rsi = v3629;

    // 0x140759026: add r8, rdx
    r8 = v3687;

    // 0x14075902d: mov r12, qword ptr [r12 + 0x150]
    r12 = v2403;

    // 0x14075903a: mov r14, r12
    r14 = v3718;

    // 0x14075903d: and r14, rax
    r14 = t3;

    // 0x140759040: mov r8, rbx
    r8 = v2807;

    // 0x140759046: mov r9, rbx
    r9 = v2807;

    // 0x140759049: mov r11, rbx
    r11 = v2807;

    // 0x14075905a: mov rdx, r12
    rdx = v3718;

    // 0x14075905d: shr rdx, 0x15
    rdx = t4;

    // 0x140759061: and rdx, rax
    rdx = t5;

    // 0x140759064: mov r15, r14
    r15 = v3724;

    // 0x14075906b: mov rsi, r14
    rsi = v3724;

    // 0x140759072: mov rax, rsi
    rax = v3793;

    // 0x140759079: mov rdi, rdx
    rdi = v3778;

    // 0x140759080: mov r10, rdi
    r10 = v3808;

    // 0x140759087: add r10, r15
    r10 = v3787;

    // 0x14075908a: mov rcx, r10
    rcx = v3821;

    // 0x14075908d: add r10, rax
    r10 = v3799;

    // 0x1407590b1: add rax, rax
    rax = v3868;

    // 0x1407590be: add r10, rcx
    r10 = v3883;

    // 0x1407590c5: sub r10, rax
    r10 = v3885;

    // 0x1407590c8: mov rcx, rbx
    rcx = v2807;

    // 0x1407590dc: mov rax, r12
    rax = v3718;

    // 0x1407590e6: shr rax, 0x2a
    rax = t6;

    // 0x1407590ea: and ebx, eax
    rbx = t7;

    // 0x1407590f4: mov r8d, eax
    r8 = t8;

    // 0x1407590f7: shr r8d, 0x15
    r8 = t9;

    // 0x140759102: mov r8d, edx
    r8 = t10;

    // 0x14075911b: mov r9, r13
    r9 = v3859;

    // 0x140759146: mov r15, qword ptr [rbp - 0x88]
    r15 = v2673;

    // 0x14075914d: mov r12, qword ptr [r15]
    r12 = v2710;

    // 0x140759157: mov r12, qword ptr [r15 + 0x30]
    r12 = v2050;

    // 0x140759162: mov r12, qword ptr [r15 + 0x88]
    r12 = v2058;

    // 0x14075916d: mov r12, qword ptr [r15 + 0xf8]
    r12 = v2053;

    // 0x14075917b: mov r12, qword ptr [r15 + 0x120]
    r12 = v2057;

    // 0x140759189: mov r11, qword ptr [r15 + 0x158]
    r11 = v2059;

    // 0x140759197: mov r12, qword ptr [r15 + 0x170]
    r12 = v2049;

    // 0x1407591af: mov r12, qword ptr [rbp - 0x30]
    r12 = v2908;

    // 0x1407591b3: mov r11, qword ptr [rbp - 0x68]
    r11 = v2946;

    // 0x140759202: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4027;

    // 0x14075922b: mov rdx, rcx
    rdx = v4387;

    // 0x14075923f: mov r12, qword ptr [rbp - 0x80]
    r12 = v2809;

    // 0x140759246: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2794;

    // 0x14075924d: mov r15, qword ptr [rbp - 0xd0]
    r15 = v4158;

    // 0x140759254: sub rcx, r15
    rcx = t11;

    // 0x140759257: add rcx, rax
    rcx = t12;

    // 0x14075925a: mov rax, rdx
    rax = v4394;

    // 0x14075925d: sub rax, r15
    rax = t13;

    // 0x140759260: imul rax, qword ptr [rbp - 0x20]
    rax = v4440;

    // 0x140759265: sub rcx, rax
    rcx = t14;

    // 0x140759272: add rdx, rcx
    rdx = t15;

    // 0x140759275: add rax, r15
    rax = t16;

    // 0x14075927d: add rdx, rax
    rdx = v4470;

    // 0x14075928e: mov r9, qword ptr [rbp - 0xb0]
    r9 = v2807;

    // 0x140759295: mov rdx, r9
    rdx = v4503;

    // 0x140759298: xor rdx, rsi
    rdx = v4501;

    // 0x14075929f: mov rcx, rdx
    rcx = v4514;

    // 0x1407592a6: mov rax, rdx
    rax = v4514;

    // 0x1407592bd: mov r8, r9
    r8 = v4503;

    // 0x1407592c0: xor r8, rdi
    r8 = v4550;

    // 0x1407592c7: mov rcx, r8
    rcx = v4561;

    // 0x1407592ce: mov rdx, r8
    rdx = v4561;

    // 0x1407592ed: mov rdi, r9
    rdi = v4503;

    // 0x1407592f0: mov r10, r9
    r10 = v4503;

    // 0x1407592f3: xor rdi, rsi
    rdi = v4605;

    // 0x1407592fa: mov rcx, rdi
    rcx = v4618;

    // 0x140759301: mov r8, rdi
    r8 = v4618;

    // 0x140759322: mov r11, qword ptr [rbp - 0x48]
    r11 = v2887;

    // 0x140759358: mov r9, r10
    r9 = v4609;

    // 0x14075935b: mov rbx, r10
    rbx = v4609;

    // 0x14075935e: xor r9, r8
    r9 = v4741;

    // 0x140759365: mov rcx, r9
    rcx = v4754;

    // 0x14075936c: mov r10, r9
    r10 = v4754;

    // 0x14075937d: or rdi, r11
    rdi = v4739;

    // 0x1407593a5: mov r10, rbx
    r10 = v4745;

    // 0x1407593a8: xor r10, r9
    r10 = v4837;

    // 0x1407593af: mov rcx, r10
    rcx = v4848;

    // 0x1407593b6: mov r11, r10
    r11 = v4848;

    // 0x1407593e6: or rcx, r8
    rcx = v4917;

    // 0x1407593e9: mov r10, rcx
    r10 = v4919;

    // 0x1407593f6: mov r8, rbx
    r8 = v4745;

    // 0x1407593f9: xor r8, rdx
    r8 = v4928;

    // 0x140759400: mov rcx, r8
    rcx = v4939;

    // 0x140759407: mov r9, r8
    r9 = v4939;

    // 0x140759423: imul rsi, r10
    rsi = v4667;

    // 0x140759442: add r14, rsi
    r14 = v5008;

    // 0x14075944f: mov rdi, r15
    rdi = v4420;

    // 0x140759452: xor rdi, rsi
    rdi = t17;

    // 0x140759455: imul rdi, rsi
    rdi = t18;

    // 0x140759459: mov rcx, rdi
    rcx = v5057;

    // 0x14075945c: shr rcx, 0x3c
    rcx = t19;

    // 0x140759460: mov rax, rdi
    rax = v5057;

    // 0x140759463: shr rax, 0x20
    rax = t20;

    // 0x140759467: shr rax, cl
    rax = t21;

    // 0x14075946a: xor rax, rdi
    rax = t22;

    // 0x140759477: mov r9, r15
    r9 = v4420;

    // 0x14075947a: xor r9, r8
    r9 = t23;

    // 0x14075947d: imul r9, r8
    r9 = t24;

    // 0x140759481: mov rcx, r9
    rcx = v5104;

    // 0x140759484: shr rcx, 0x3c
    rcx = t25;

    // 0x140759488: mov rdi, r9
    rdi = v5104;

    // 0x14075948b: shr rdi, 0x20
    rdi = t26;

    // 0x14075948f: shr rdi, cl
    rdi = t27;

    // 0x140759492: imul rax, rsi
    rax = t28;

    // 0x140759496: xor rdi, r9
    rdi = t29;

    // 0x140759499: imul rdi, r8
    rdi = t30;

    // 0x14075949d: xor rdi, rax
    rdi = t31;

    // 0x1407594aa: mov r8, r15
    r8 = v4420;

    // 0x1407594ad: xor r8, rsi
    r8 = t32;

    // 0x1407594b0: imul r8, rsi
    r8 = t33;

    // 0x1407594b4: mov rcx, r8
    rcx = v5166;

    // 0x1407594b7: shr rcx, 0x3c
    rcx = t34;

    // 0x1407594bb: mov r9, r8
    r9 = v5166;

    // 0x1407594be: shr r9, 0x20
    r9 = t35;

    // 0x1407594c2: shr r9, cl
    r9 = t36;

    // 0x1407594cf: xor rcx, rdi
    rcx = t37;

    // 0x1407594d2: mov rdi, rcx
    rdi = v5197;

    // 0x1407594dc: xor r9, r8
    r9 = t38;

    // 0x1407594df: imul r9, rsi
    r9 = t39;

    // 0x1407594e3: xor r9, rax
    r9 = t40;

    // 0x1407594f0: xor r8, r9
    r8 = t41;

    // 0x1407594fd: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3530;

    // 0x140759517: imul rsi, rcx
    rsi = v5268;

    // 0x14075951b: mov rcx, rdi
    rcx = v5204;

    // 0x14075951e: or rcx, r8
    rcx = t42;

    // 0x140759521: sete bl
    rbx = t43;

    // 0x14075952e: mov r8, r15
    r8 = v4420;

    // 0x140759531: xor r8, rdi
    r8 = t44;

    // 0x140759534: imul r8, rdi
    r8 = t45;

    // 0x140759538: mov rcx, r8
    rcx = v5315;

    // 0x14075953b: shr rcx, 0x3c
    rcx = t46;

    // 0x14075953f: mov r9, r8
    r9 = v5315;

    // 0x140759542: shr r9, 0x20
    r9 = t47;

    // 0x140759546: shr r9, cl
    r9 = t48;

    // 0x140759549: and bl, dl
    rbx = t49;

    // 0x14075954b: xor r9, r8
    r9 = t50;

    // 0x14075954e: imul r9, rdi
    r9 = t51;

    // 0x140759552: xor r9, rax
    r9 = t52;

    // 0x140759561: xor rdx, r9
    rdx = t53;

    // 0x14075956b: sete cl
    rcx = t54;

    // 0x14075956e: mov r9, rcx
    r9 = v5396;

    // 0x14075957b: xor r15, r8
    r15 = t55;

    // 0x14075957e: imul r15, r8
    r15 = t56;

    // 0x140759582: mov rcx, r15
    rcx = v5409;

    // 0x140759585: shr rcx, 0x3c
    rcx = t57;

    // 0x140759589: mov r10, r15
    r10 = v5409;

    // 0x14075958c: shr r10, 0x20
    r10 = t58;

    // 0x140759590: shr r10, cl
    r10 = t59;

    // 0x140759593: movzx ecx, bl
    rcx = t60;

    // 0x140759596: and r9d, ecx
    r9 = t61;

    // 0x140759599: mov rdi, r9
    rdi = v5443;

    // 0x1407595a0: xor r10, r15
    r10 = t62;

    // 0x1407595a3: imul r10, r8
    r10 = t63;

    // 0x1407595a7: xor r10, rax
    r10 = t64;

    // 0x1407595ae: mov r8, r10
    r8 = v5474;

    // 0x1407595b1: sub r8, r14
    r8 = t65;

    // 0x1407595b4: sub r8, rsi
    r8 = t66;

    // 0x1407595c1: mov r11, qword ptr [rbp - 0x40]
    r11 = v4119;

    // 0x1407595c5: mov r10, r11
    r10 = v5512;

    // 0x1407595c8: xor r10, r9
    r10 = t67;

    // 0x1407595cb: imul r10, r9
    r10 = t68;

    // 0x1407595cf: mov rcx, r10
    rcx = v5523;

    // 0x1407595d2: shr rcx, 0x3c
    rcx = t69;

    // 0x1407595d6: mov rax, r10
    rax = v5523;

    // 0x1407595d9: shr rax, 0x20
    rax = t70;

    // 0x1407595dd: shr rax, cl
    rax = t71;

    // 0x1407595ea: add r13, r8
    r13 = t72;

    // 0x1407595ed: xor rax, r10
    rax = t73;

    // 0x1407595f0: imul rax, r9
    rax = t74;

    // 0x1407595fe: mov r9, r11
    r9 = v5512;

    // 0x140759601: xor r9, r8
    r9 = t75;

    // 0x140759604: imul r9, r8
    r9 = t76;

    // 0x140759608: mov rcx, r9
    rcx = v5584;

    // 0x14075960b: shr rcx, 0x3c
    rcx = t77;

    // 0x14075960f: mov r10, r9
    r10 = v5584;

    // 0x140759612: shr r10, 0x20
    r10 = t78;

    // 0x140759616: shr r10, cl
    r10 = t79;

    // 0x140759619: xor r10, r9
    r10 = t80;

    // 0x14075961c: imul r10, r8
    r10 = t81;

    // 0x140759620: xor r10, rax
    r10 = t82;

    // 0x14075962d: xor r8, r10
    r8 = t83;

    // 0x14075963a: mov rbx, r11
    rbx = v5512;

    // 0x14075963d: xor rbx, r10
    rbx = t84;

    // 0x140759640: imul rbx, r10
    rbx = t85;

    // 0x140759644: mov rcx, rbx
    rcx = v5651;

    // 0x140759647: shr rcx, 0x3c
    rcx = t86;

    // 0x14075964b: mov r9, rbx
    r9 = v5651;

    // 0x14075964e: shr r9, 0x20
    r9 = t87;

    // 0x140759652: shr r9, cl
    r9 = t88;

    // 0x140759655: xor r9, rbx
    r9 = t89;

    // 0x140759658: imul r9, r10
    r9 = t90;

    // 0x14075965c: xor r9, rax
    r9 = t91;

    // 0x140759669: mov rbx, r11
    rbx = v5512;

    // 0x14075966c: xor rbx, r10
    rbx = t92;

    // 0x14075966f: imul rbx, r10
    rbx = t93;

    // 0x140759673: mov rcx, rbx
    rcx = v5709;

    // 0x140759676: shr rcx, 0x3c
    rcx = t94;

    // 0x14075967a: mov r15, rbx
    r15 = v5709;

    // 0x14075967d: shr r15, 0x20
    r15 = t95;

    // 0x140759681: shr r15, cl
    r15 = t96;

    // 0x14075968e: xor rcx, r9
    rcx = t97;

    // 0x140759691: or rcx, r8
    rcx = t98;

    // 0x140759694: xor r15, rbx
    r15 = t99;

    // 0x140759697: imul r15, r10
    r15 = t100;

    // 0x14075969b: xor r15, rax
    r15 = t101;

    // 0x1407596a8: xor r8, r15
    r8 = t102;

    // 0x1407596ab: imul r13, rdi
    r13 = t103;

    // 0x1407596af: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3629;

    // 0x1407596b9: lea r10, [rsi + r13]
    r10 = t104;

    // 0x1407596bd: add r10, r14
    r10 = t105;

    // 0x1407596ca: sub rbx, r10
    rbx = t106;

    // 0x1407596db: or r8, rcx
    r8 = t107;

    // 0x1407596de: sete dil
    rdi = t108;

    // 0x1407596ec: mov r12, r11
    r12 = v5512;

    // 0x1407596ef: xor r12, r15
    r12 = t109;

    // 0x1407596f2: imul r12, r15
    r12 = t110;

    // 0x1407596f6: mov rcx, r12
    rcx = v5860;

    // 0x1407596f9: shr rcx, 0x3c
    rcx = t111;

    // 0x1407596fd: mov r9, r12
    r9 = v5860;

    // 0x140759700: shr r9, 0x20
    r9 = t112;

    // 0x140759704: shr r9, cl
    r9 = t113;

    // 0x140759711: mov r8, qword ptr [rbp - 0x60]
    r8 = v3699;

    // 0x140759715: mov r11, qword ptr [rbp - 0x50]
    r11 = v4482;

    // 0x14075971f: xor r9, r12
    r9 = t114;

    // 0x140759722: imul r9, r15
    r9 = t115;

    // 0x140759726: xor r9, rax
    r9 = t116;

    // 0x14075972d: mov rax, r9
    rax = v5924;

    // 0x140759730: sub rax, r14
    rax = t117;

    // 0x140759733: sub rax, rsi
    rax = t118;

    // 0x140759736: sub rax, r13
    rax = t119;

    // 0x140759739: sub rax, rbx
    rax = v5960;

    // 0x140759746: add rcx, rax
    rcx = t120;

    // 0x140759749: add r10, qword ptr [rbp - 0xc0]
    r10 = t121;

    // 0x140759750: add r10, rbx
    r10 = v5986;

    // 0x14075975d: add rax, r10
    rax = t122;

    // 0x140759764: add rax, rcx
    rax = v6004;

    // 0x140759767: mov r11, rax
    r11 = v6016;

    // 0x14075977b: mov rax, qword ptr [rbp - 0x108]
    rax = v3380;

    // 0x140759782: imul rcx, rax
    rcx = t123;

    // 0x140759786: mov rdx, rcx
    rdx = v6048;

    // 0x140759789: mov r9, qword ptr [rbp - 0x110]
    r9 = v3397;

    // 0x14075979e: add r9, rdx
    r9 = v6052;

    // 0x1407597a1: imul rax, rcx
    rax = t124;

    // 0x1407597a5: mov r8, qword ptr [rbp - 0x118]
    r8 = v3476;

    // 0x1407597ac: mov r14, qword ptr [rbp - 0x38]
    r14 = v5276;

    // 0x1407597b0: imul r8, r14
    r8 = v6074;

    // 0x1407597b4: mov r10, qword ptr [rbp - 0x120]
    r10 = v3429;

    // 0x1407597bb: sub r10, r8
    r10 = t125;

    // 0x1407597be: add r10, rax
    r10 = t126;

    // 0x1407597cb: mov r13, qword ptr [rbp - 0x80]
    r13 = v2809;

    // 0x1407597d9: add rax, qword ptr [rbp - 0x70]
    rax = t127;

    // 0x1407597dd: mov rcx, r10
    rcx = v6092;

    // 0x1407597e0: mov r12, qword ptr [rbp - 0x30]
    r12 = v5443;

    // 0x1407597e4: imul rcx, r12
    rcx = t128;

    // 0x1407597e8: sub rax, r8
    rax = t129;

    // 0x1407597eb: sub rax, rcx
    rax = t130;

    // 0x1407597f8: add rdx, rax
    rdx = t131;

    // 0x1407597fb: add r8, r9
    r8 = t132;

    // 0x1407597fe: mov rax, r10
    rax = v6092;

    // 0x140759801: sub rax, rcx
    rax = t133;

    // 0x140759804: add r8, rcx
    r8 = t134;

    // 0x140759807: mov r9, qword ptr [rbp - 0x20]
    r9 = v5816;

    // 0x14075980f: sub rax, rdx
    rax = v6171;

    // 0x140759812: add r8, rdx
    r8 = v6179;

    // 0x140759819: add r8, rax
    r8 = v6201;

    // 0x140759829: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4106;

    // 0x140759830: sub rdx, rax
    rdx = t135;

    // 0x14075983d: add rcx, rdx
    rcx = t136;

    // 0x140759840: mov rbx, qword ptr [rbp - 0xd8]
    rbx = v5378;

    // 0x140759847: or rbx, qword ptr [rbp - 0xe0]
    rbx = t137;

    // 0x14075985b: mov rsi, rdi
    rsi = v5906;

    // 0x140759862: or rsi, r9
    rsi = v6187;

    // 0x140759865: mov r10, rsi
    r10 = v6294;

    // 0x140759873: or rbx, qword ptr [rbp - 0xe8]
    rbx = t138;

    // 0x14075987a: setne bl
    rbx = t139;

    // 0x14075987d: or bl, sil
    rbx = t139;

    // 0x140759880: and bl, dl
    rbx = t140;

    // 0x140759882: movzx edx, bl
    rdx = t141;

    // 0x140759885: or rdx, r10
    rdx = v6348;

    // 0x140759888: imul rdx, rcx
    rdx = t142;

    // 0x140759899: add rcx, rdx
    rcx = v6357;

    // 0x14075989c: mov rax, qword ptr [rbp - 0x128]
    rax = v3344;

    // 0x1407598a3: or rax, r9
    rax = v6187;

    // 0x1407598a6: or rax, r14
    rax = v6076;

    // 0x1407598a9: or rax, rdi
    rax = v6388;

    // 0x1407598ac: mov rdx, rax
    rdx = v6395;

    // 0x1407598af: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3279;

    // 0x1407598b6: mov rax, r15
    rax = v6404;

    // 0x1407598b9: or rax, r12
    rax = v6129;

    // 0x1407598bc: or rax, rdx
    rax = t143;

    // 0x1407598c9: imul rdx, rax
    rdx = t144;

    // 0x1407598d7: add rax, rdx
    rax = t145;

    // 0x1407598da: imul rax, qword ptr [rbp - 0x40]
    rax = t146;

    // 0x1407598fb: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v4897;

    // 0x140759906: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2673;

    // 0x140759923: mov rax, qword ptr [rbp - 0x10]
    rax = v4726;

    // 0x140759931: mov rsi, r12
    rsi = v6129;

    // 0x140759934: mov r8, r14
    r8 = v6076;

    // 0x140759937: or rsi, r14
    rsi = t147;

    // 0x14075993a: mov rax, qword ptr [rbp - 0xa0]
    rax = v3362;

    // 0x140759941: mov r13, rax
    r13 = v6560;

    // 0x140759944: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4171;

    // 0x14075995d: imul r14, rcx
    r14 = t148;

    // 0x14075996b: mov r10, rax
    r10 = v6566;

    // 0x140759979: add r14, rax
    r14 = v6574;

    // 0x14075997c: mov rax, qword ptr [rbp - 0x90]
    rax = v4132;

    // 0x140759983: mov r11, rax
    r11 = v6605;

    // 0x140759986: add rax, r14
    rax = t149;

    // 0x140759989: imul rax, rsi
    rax = t150;

    // 0x140759994: or rsi, r15
    rsi = v6553;

    // 0x1407599a5: imul rdi, qword ptr [rbp - 0x28]
    rdi = v6650;

    // 0x1407599bb: or r15, qword ptr [rbp - 0x48]
    r15 = v4677;

    // 0x1407599bf: mov rax, qword ptr [rbp - 0xb0]
    rax = v2807;

    // 0x1407599c6: sub rax, r9
    rax = v6677;

    // 0x1407599d3: add rax, r12
    rax = v6687;

    // 0x1407599d6: imul r15, rax
    r15 = v6689;

    // 0x1407599da: add r9, r15
    r9 = v6697;

    // 0x1407599ea: mov rdx, qword ptr [rbp - 0x98]
    rdx = v4387;

    // 0x1407599f5: add rdx, r12
    rdx = v6719;

    // 0x1407599f8: add rcx, r12
    rcx = v6721;

    // 0x1407599fe: mov r15, r8
    r15 = v6551;

    // 0x140759a01: imul rdx, r8
    rdx = v6725;

    // 0x140759a0e: mov r12, qword ptr [rbp - 0x30]
    r12 = v5443;

    // 0x140759a12: imul rcx, r12
    rcx = t151;

    // 0x140759a16: sub rax, rcx
    rax = t152;

    // 0x140759a19: add rdx, rcx
    rdx = t153;

    // 0x140759a26: add rcx, rdx
    rcx = t154;

    // 0x140759a29: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6294;

    // 0x140759a31: add rcx, rax
    rcx = v6803;

    // 0x140759a34: mov r8, qword ptr [rbp - 0x88]
    r8 = v2673;

    // 0x140759a50: sub r11, rax
    r11 = t155;

    // 0x140759a5d: add rcx, r11
    rcx = t156;

    // 0x140759a60: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3599;

    // 0x140759a67: or rdx, qword ptr [rbp - 0x78]
    rdx = v6865;

    // 0x140759a6b: or rdx, qword ptr [rbp - 0x18]
    rdx = v6867;

    // 0x140759a6f: imul rdx, rcx
    rdx = v6857;

    // 0x140759a80: add rcx, rdx
    rcx = t157;

    // 0x140759a98: mov r9, qword ptr [rbp - 0x130]
    r9 = v4145;

    // 0x140759a9f: imul rcx, r9
    rcx = t158;

    // 0x140759aa3: or r13, r15
    r13 = v6749;

    // 0x140759aa6: imul r13, r9
    r13 = v6918;

    // 0x140759ab4: imul rdx, r13
    rdx = t159;

    // 0x140759ab8: add rdx, rcx
    rdx = t160;

    // 0x140759abb: imul r13, rax
    r13 = t161;

    // 0x140759ac9: imul rax, r9
    rax = t162;

    // 0x140759ad7: imul rcx, r9
    rcx = t163;

    // 0x140759adb: add rax, r13
    rax = t164;

    // 0x140759ade: add rcx, r13
    rcx = t165;

    // 0x140759ae1: imul rax, r12
    rax = t166;

    // 0x140759ae5: mov r13, r12
    r13 = v6779;

    // 0x140759ae8: add rdx, rax
    rdx = t167;

    // 0x140759aeb: sub rcx, rax
    rcx = t168;

    // 0x140759af2: add rcx, rdx
    rcx = v6987;

    // 0x140759b0a: mov r11, qword ptr [rbp - 0x138]
    r11 = v3718;

    // 0x140759b11: imul rcx, r11
    rcx = t169;

    // 0x140759b15: mov r15, qword ptr [rbp - 0x10]
    r15 = v6527;

    // 0x140759b27: mov r9, r15
    r9 = v7038;

    // 0x140759b2e: add r9, rcx
    r9 = v7032;

    // 0x140759b3f: imul rax, r11
    rax = t170;

    // 0x140759b43: add rax, r15
    rax = v7064;

    // 0x140759b46: mov r12, qword ptr [rbp - 0x48]
    r12 = v4677;

    // 0x140759b4a: imul rax, r12
    rax = v7068;

    // 0x140759b4e: add r9, rax
    r9 = t171;

    // 0x140759b51: sub r15, rax
    r15 = t172;

    // 0x140759b54: imul rdx, r11
    rdx = t173;

    // 0x140759b58: add rdx, r15
    rdx = t174;

    // 0x140759b5b: imul rdx, qword ptr [rbp - 0x40]
    rdx = t175;

    // 0x140759b6a: imul rax, r11
    rax = t176;

    // 0x140759b6e: add rax, r15
    rax = t177;

    // 0x140759b71: add r9, rdx
    r9 = t178;

    // 0x140759b74: sub rax, rdx
    rax = t179;

    // 0x140759b7b: add rax, r9
    rax = v7128;

    // 0x140759b92: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4171;

    // 0x140759b99: imul rax, rcx
    rax = t180;

    // 0x140759bab: add r10, rax
    r10 = v7178;

    // 0x140759bb8: imul rax, r11
    rax = t181;

    // 0x140759bbc: add rax, r14
    rax = t182;

    // 0x140759bbf: imul rcx, rdx
    rcx = t183;

    // 0x140759bc3: mov rdx, rcx
    rdx = v7210;

    // 0x140759bc6: mov rsi, qword ptr [rbp - 0x90]
    rsi = v6617;

    // 0x140759bcd: add r10, rsi
    r10 = t184;

    // 0x140759bd0: sub rax, rsi
    rax = t185;

    // 0x140759bd3: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v6582;

    // 0x140759bda: sub rcx, rsi
    rcx = t186;

    // 0x140759bdd: add rcx, rdx
    rcx = t187;

    // 0x140759be0: mov r11, qword ptr [rbp - 0x20]
    r11 = v5816;

    // 0x140759be8: add r10, rax
    r10 = v7218;

    // 0x140759beb: sub rcx, rax
    rcx = v7244;

    // 0x140759bee: mov r9, qword ptr [rbp - 0x18]
    r9 = v5906;

    // 0x140759bf6: add rcx, r10
    rcx = v7258;

    // 0x140759c0a: imul rax, r12
    rax = v7299;

    // 0x140759c18: imul rcx, r12
    rcx = v7305;

    // 0x140759c29: add rdx, qword ptr [rbp - 0x68]
    rdx = t188;

    // 0x140759c2d: add rcx, qword ptr [rbp - 0x60]
    rcx = t189;

    // 0x140759c31: imul rdx, r13
    rdx = t190;

    // 0x140759c35: sub rcx, rdx
    rcx = t191;

    // 0x140759c42: add rsi, rcx
    rsi = t192;

    // 0x140759c4c: add rax, rdx
    rax = t193;

    // 0x140759c59: add rcx, rax
    rcx = t194;

    // 0x140759c60: mov r10, r9
    r10 = v7274;

    // 0x140759c63: add rcx, rsi
    rcx = v7377;

    // 0x140759c77: imul rdx, qword ptr [rbp - 0x28]
    rdx = v7410;

    // 0x140759c7c: sub rdi, rbx
    rdi = v6652;

    // 0x140759c8c: imul rsi, qword ptr [rbp - 0x38]
    rsi = v7426;

    // 0x140759ca1: imul rax, r13
    rax = t195;

    // 0x140759ca5: sub rdi, rax
    rdi = t196;

    // 0x140759cb2: add rcx, rdi
    rcx = t197;

    // 0x140759cb9: sub rdi, rcx
    rdi = v7460;

    // 0x140759cc6: add r9, rdi
    r9 = t198;

    // 0x140759cd4: add rdx, rbx
    rdx = v7504;

    // 0x140759cda: add rdx, rax
    rdx = t199;

    // 0x140759cdd: add rdx, rcx
    rdx = v7528;

    // 0x140759ce0: add rdx, r9
    rdx = v7536;

    // 0x140759ced: add rax, rdx
    rax = t200;

    // 0x140759cf0: add rax, qword ptr [rbp - 0x50]
    rax = t201;

    // 0x140759cf4: mov r12, r8
    r12 = v6825;

    // 0x140759cfe: pop rbp
    rbp = v2057;

    // 0x14047ddb1: mov rsp, r12
    rsp = v7570;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6213;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6371;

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
    rsi = v6438;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6817;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6895;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7007;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7148;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7280;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047ddc1: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t202;
    *(uint8_t*)0x7fff001fee4e = t203;
    *(uint8_t*)0x7fff001fee4d = t204;
    *(uint8_t*)0x7fff001fee4c = t205;
    *(uint8_t*)0x7fff001fee4b = t206;
    *(uint8_t*)0x7fff001fee4a = t207;
    *(uint8_t*)0x7fff001fee49 = t208;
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
    *(uint8_t*)0x7fff001fee77 = t209;
    *(uint8_t*)0x7fff001fee76 = t210;
    *(uint8_t*)0x7fff001fee75 = t211;
    *(uint8_t*)0x7fff001fee74 = t212;
    *(uint8_t*)0x7fff001fee73 = t213;
    *(uint8_t*)0x7fff001fee72 = t214;
    *(uint8_t*)0x7fff001fee71 = t215;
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
    *(uint8_t*)0x7fff001fee97 = t216;
    *(uint8_t*)0x7fff001fee96 = t217;
    *(uint8_t*)0x7fff001fee95 = t218;
    *(uint8_t*)0x7fff001fee94 = t219;
    *(uint8_t*)0x7fff001fee93 = t220;
    *(uint8_t*)0x7fff001fee92 = t221;
    *(uint8_t*)0x7fff001fee91 = t222;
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
    *(uint8_t*)0x7fff001feecf = t223;
    *(uint8_t*)0x7fff001feece = t224;
    *(uint8_t*)0x7fff001feecd = t225;
    *(uint8_t*)0x7fff001feecc = t226;
    *(uint8_t*)0x7fff001feecb = t227;
    *(uint8_t*)0x7fff001feeca = t228;
    *(uint8_t*)0x7fff001feec9 = t229;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t230;
    *(uint8_t*)0x7fff001fee26 = t231;
    *(uint8_t*)0x7fff001fee25 = t232;
    *(uint8_t*)0x7fff001fee24 = t233;
    *(uint8_t*)0x7fff001fee23 = t234;
    *(uint8_t*)0x7fff001fee22 = t235;
    *(uint8_t*)0x7fff001fee21 = t236;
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
    *(uint8_t*)0x7fff001fef2f = t237;
    *(uint8_t*)0x7fff001fef2e = t238;
    *(uint8_t*)0x7fff001fef2d = t239;
    *(uint8_t*)0x7fff001fef2c = t240;
    *(uint8_t*)0x7fff001fef2b = t241;
    *(uint8_t*)0x7fff001fef2a = t242;
    *(uint8_t*)0x7fff001fef29 = t243;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t244;
    *(uint8_t*)0x7fff001fef3e = t245;
    *(uint8_t*)0x7fff001fef3d = t246;
    *(uint8_t*)0x7fff001fef3c = t247;
    *(uint8_t*)0x7fff001fef3b = t248;
    *(uint8_t*)0x7fff001fef3a = t249;
    *(uint8_t*)0x7fff001fef39 = t250;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t251;
    *(uint8_t*)0x7fff001fef46 = t252;
    *(uint8_t*)0x7fff001fef45 = t253;
    *(uint8_t*)0x7fff001fef44 = t254;
    *(uint8_t*)0x7fff001fef43 = t255;
    *(uint8_t*)0x7fff001fef42 = t256;
    *(uint8_t*)0x7fff001fef41 = t257;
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
    *(uint8_t*)0x7fff001fef67 = t258;
    *(uint8_t*)0x7fff001fef66 = t259;
    *(uint8_t*)0x7fff001fef65 = t260;
    *(uint8_t*)0x7fff001fef64 = t261;
    *(uint8_t*)0x7fff001fef63 = t262;
    *(uint8_t*)0x7fff001fef62 = t263;
    *(uint8_t*)0x7fff001fef61 = t264;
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
    *(uint8_t*)0x7fff001fef97 = t265;
    *(uint8_t*)0x7fff001fef96 = t266;
    *(uint8_t*)0x7fff001fef95 = t267;
    *(uint8_t*)0x7fff001fef94 = t268;
    *(uint8_t*)0x7fff001fef93 = t269;
    *(uint8_t*)0x7fff001fef92 = t270;
    *(uint8_t*)0x7fff001fef91 = t271;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t272;
    *(uint8_t*)0x7fff001fef9e = t273;
    *(uint8_t*)0x7fff001fef9d = t274;
    *(uint8_t*)0x7fff001fef9c = t275;
    *(uint8_t*)0x7fff001fef9b = t276;
    *(uint8_t*)0x7fff001fef9a = t277;
    *(uint8_t*)0x7fff001fef99 = t278;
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
    *(uint8_t*)0x7fff001fefb7 = t279;
    *(uint8_t*)0x7fff001fefb6 = t280;
    *(uint8_t*)0x7fff001fefb5 = t281;
    *(uint8_t*)0x7fff001fefb4 = t282;
    *(uint8_t*)0x7fff001fefb3 = t283;
    *(uint8_t*)0x7fff001fefb2 = t284;
    *(uint8_t*)0x7fff001fefb1 = t285;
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

    // 0x1403cdc14: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14004959c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1400495ad: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140758d10: push rbp
    *(uint8_t*)0x7fff001fee37 = t258;
    *(uint8_t*)0x7fff001fee36 = t259;
    *(uint8_t*)0x7fff001fee35 = t260;
    *(uint8_t*)0x7fff001fee34 = t261;
    *(uint8_t*)0x7fff001fee33 = t262;
    *(uint8_t*)0x7fff001fee32 = t263;
    *(uint8_t*)0x7fff001fee31 = t264;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140758d2b: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v2794;

    // 0x140758d59: cmp r11, rax
    *(bytes<0>*)<sym> = 0x5c61e2d3ca17264d;

    // 0x140758d6b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5c61e2d3ca17264e;

    // 0x140758d9b: mov qword ptr [rbp - 0x100], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x140758da5: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2908;

    // 0x140758dc6: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v2946;

    // 0x140758e61: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3063;

    // 0x140758eb3: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v2887;

    // 0x140758ec6: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x6bbcac92c491f25c;

    // 0x140758ed6: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3279;

    // 0x140758ee7: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xc0;
    *(uint8_t*)0x7fff001fedb6 = 0xb6;
    *(uint8_t*)0x7fff001fedb5 = 0xe9;
    *(uint8_t*)0x7fff001fedb4 = 0x66;
    *(uint8_t*)0x7fff001fedb3 = 0x1c;
    *(uint8_t*)0x7fff001fedb2 = 0x78;
    *(uint8_t*)0x7fff001fedb1 = 0xb6;
    *(uint64_t*)0x7fff001fedb0 = v2809;

    // 0x140758f07: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3344;

    // 0x140758f11: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v3362;

    // 0x140758f23: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t286;
    *(uint8_t*)0x7fff001fed2e = t287;
    *(uint8_t*)0x7fff001fed2d = t288;
    *(uint8_t*)0x7fff001fed2c = t289;
    *(uint8_t*)0x7fff001fed2b = t290;
    *(uint8_t*)0x7fff001fed2a = t291;
    *(uint8_t*)0x7fff001fed29 = t292;
    *(uint64_t*)0x7fff001fed28 = v3380;

    // 0x140758f2e: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3397;

    // 0x140758f57: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3429;

    // 0x140758f61: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t293;
    *(uint8_t*)0x7fff001fedc6 = t294;
    *(uint8_t*)0x7fff001fedc5 = t295;
    *(uint8_t*)0x7fff001fedc4 = t296;
    *(uint8_t*)0x7fff001fedc3 = t297;
    *(uint8_t*)0x7fff001fedc2 = t298;
    *(uint8_t*)0x7fff001fedc1 = t299;
    *(uint64_t*)0x7fff001fedc0 = v3444;

    // 0x140758f6a: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v2673;

    // 0x140758f74: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t300;
    *(uint8_t*)0x7fff001fed1e = t301;
    *(uint8_t*)0x7fff001fed1d = t302;
    *(uint8_t*)0x7fff001fed1c = t303;
    *(uint8_t*)0x7fff001fed1b = t304;
    *(uint8_t*)0x7fff001fed1a = t305;
    *(uint8_t*)0x7fff001fed19 = t306;
    *(uint64_t*)0x7fff001fed18 = v3476;

    // 0x140758f89: cmp r11, rax
    *(bytes<0>*)<sym> = 0x27edefe3e26bc23b;

    // 0x140758f8c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140758f9c: cmp r11, rax
    *(bytes<0>*)<sym> = 0x27edefe3e26bc23c;

    // 0x140758fa2: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3530;

    // 0x140758fd6: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf6c78ca975debf17;

    // 0x140758fdc: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v3599;

    // 0x140758fef: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf6c78ca975debf18;

    // 0x140758ff8: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3629;

    // 0x140759029: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3699;

    // 0x14075904c: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v2807;

    // 0x14075909d: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3841;

    // 0x1407590c1: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v3885;

    // 0x1407590df: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = t307;
    *(uint8_t*)0x7fff001fecfe = t308;
    *(uint8_t*)0x7fff001fecfd = t309;
    *(uint8_t*)0x7fff001fecfc = t310;
    *(uint8_t*)0x7fff001fecfb = t311;
    *(uint8_t*)0x7fff001fecfa = t312;
    *(uint8_t*)0x7fff001fecf9 = t313;
    *(uint64_t*)0x7fff001fecf8 = v3718;

    // 0x1407590ea: and ebx, eax
    *(bytes<0>*)<sym> = t314;

    // 0x1407590f0: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3964;

    // 0x1407590f4: mov r8d, eax
    *(bytes<0>*)<sym> = t315;

    // 0x1407590f7: shr r8d, 0x15
    *(bytes<0>*)<sym> = t316;

    // 0x140759102: mov r8d, edx
    *(bytes<0>*)<sym> = t317;

    // 0x140759122: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v4027;

    // 0x14075913e: cmp r15, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v3787;

    // 0x140759150: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0xce;
    *(uint8_t*)0x7fff001fed76 = 0x59;
    *(uint8_t*)0x7fff001fed75 = 0x20;
    *(uint8_t*)0x7fff001fed74 = 0x94;
    *(uint8_t*)0x7fff001fed73 = 0xb8;
    *(uint8_t*)0x7fff001fed72 = 0xb6;
    *(uint8_t*)0x7fff001fed71 = 0xf4;
    *(uint64_t*)0x7fff001fed70 = v4093;

    // 0x14075915b: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = t318;
    *(uint8_t*)0x7fff001fed3e = t319;
    *(uint8_t*)0x7fff001fed3d = t320;
    *(uint8_t*)0x7fff001fed3c = t321;
    *(uint8_t*)0x7fff001fed3b = t322;
    *(uint8_t*)0x7fff001fed3a = t323;
    *(uint8_t*)0x7fff001fed39 = t324;
    *(uint64_t*)0x7fff001fed38 = v4106;

    // 0x140759169: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = t325;
    *(uint8_t*)0x7fff001fedf6 = t326;
    *(uint8_t*)0x7fff001fedf5 = t327;
    *(uint8_t*)0x7fff001fedf4 = t328;
    *(uint8_t*)0x7fff001fedf3 = t329;
    *(uint8_t*)0x7fff001fedf2 = t330;
    *(uint8_t*)0x7fff001fedf1 = t331;
    *(uint64_t*)0x7fff001fedf0 = v4119;

    // 0x140759174: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = t332;
    *(uint8_t*)0x7fff001feda6 = t333;
    *(uint8_t*)0x7fff001feda5 = t334;
    *(uint8_t*)0x7fff001feda4 = t335;
    *(uint8_t*)0x7fff001feda3 = t336;
    *(uint8_t*)0x7fff001feda2 = t337;
    *(uint8_t*)0x7fff001feda1 = t338;
    *(uint64_t*)0x7fff001feda0 = v4132;

    // 0x140759182: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t339;
    *(uint8_t*)0x7fff001fed06 = t340;
    *(uint8_t*)0x7fff001fed05 = t341;
    *(uint8_t*)0x7fff001fed04 = t342;
    *(uint8_t*)0x7fff001fed03 = t343;
    *(uint8_t*)0x7fff001fed02 = t344;
    *(uint8_t*)0x7fff001fed01 = t345;
    *(uint64_t*)0x7fff001fed00 = v4145;

    // 0x140759190: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = t346;
    *(uint8_t*)0x7fff001fed66 = t347;
    *(uint8_t*)0x7fff001fed65 = t348;
    *(uint8_t*)0x7fff001fed64 = t349;
    *(uint8_t*)0x7fff001fed63 = t350;
    *(uint8_t*)0x7fff001fed62 = t351;
    *(uint8_t*)0x7fff001fed61 = t352;
    *(uint64_t*)0x7fff001fed60 = v4158;

    // 0x14075919e: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = t353;
    *(uint8_t*)0x7fff001fed7e = t354;
    *(uint8_t*)0x7fff001fed7d = t355;
    *(uint8_t*)0x7fff001fed7c = t356;
    *(uint8_t*)0x7fff001fed7b = t357;
    *(uint8_t*)0x7fff001fed7a = t358;
    *(uint8_t*)0x7fff001fed79 = t359;
    *(uint64_t*)0x7fff001fed78 = v4171;

    // 0x1407591b7: mov qword ptr [r15 + r12], r11
    *(uint8_t*)0x7fff001fecef = 0x79;
    *(uint8_t*)0x7fff001fecee = 0xf7;
    *(uint8_t*)0x7fff001feced = 0xc5;
    *(uint8_t*)0x7fff001fecec = 0x1a;
    *(uint8_t*)0x7fff001feceb = 0x67;
    *(uint8_t*)0x7fff001fecea = 0x5f;
    *(uint8_t*)0x7fff001fece9 = 0xd3;
    *(uint64_t*)0x7fff001fece8 = v4188;

    // 0x1407591cf: cmp r13, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v3859;

    // 0x1407591ff: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140759218: cmp rdx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x14075922e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x98;
    *(uint8_t*)0x7fff001fed9e = 0x31;
    *(uint8_t*)0x7fff001fed9d = 0xca;
    *(uint8_t*)0x7fff001fed9c = 0xe2;
    *(uint8_t*)0x7fff001fed9b = 0x7b;
    *(uint8_t*)0x7fff001fed9a = 0xa3;
    *(uint8_t*)0x7fff001fed99 = 0x26;
    *(uint64_t*)0x7fff001fed98 = v4387;

    // 0x140759280: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t360;
    *(uint8_t*)0x7fff001fede6 = t361;
    *(uint8_t*)0x7fff001fede5 = t362;
    *(uint8_t*)0x7fff001fede4 = t363;
    *(uint8_t*)0x7fff001fede3 = t364;
    *(uint8_t*)0x7fff001fede2 = t365;
    *(uint8_t*)0x7fff001fede1 = t366;
    *(uint64_t*)0x7fff001fede0 = v4482;

    // 0x140759329: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v4677;

    // 0x14075933f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xcb9279e752d76073;

    // 0x140759346: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v4726;

    // 0x140759393: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xe6;
    *(uint8_t*)0x7fff001fedde = 0xb4;
    *(uint8_t*)0x7fff001feddd = 0xe5;
    *(uint8_t*)0x7fff001feddc = 0x75;
    *(uint8_t*)0x7fff001feddb = 0xcb;
    *(uint8_t*)0x7fff001fedda = 0x26;
    *(uint8_t*)0x7fff001fedd9 = 0x1a;
    *(uint64_t*)0x7fff001fedd8 = v4817;

    // 0x1407593d7: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x82;
    *(uint8_t*)0x7fff001fed46 = 0x89;
    *(uint8_t*)0x7fff001fed45 = 0xb0;
    *(uint8_t*)0x7fff001fed44 = 0x7f;
    *(uint8_t*)0x7fff001fed43 = 0xc;
    *(uint8_t*)0x7fff001fed42 = 0x39;
    *(uint8_t*)0x7fff001fed41 = 0x4e;
    *(uint64_t*)0x7fff001fed40 = v4897;

    // 0x140759414: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v4968;

    // 0x1407594d5: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t367;
    *(uint8_t*)0x7fff001fed4e = t368;
    *(uint8_t*)0x7fff001fed4d = t369;
    *(uint8_t*)0x7fff001fed4c = t370;
    *(uint8_t*)0x7fff001fed4b = t371;
    *(uint8_t*)0x7fff001fed4a = t372;
    *(uint8_t*)0x7fff001fed49 = t373;
    *(uint64_t*)0x7fff001fed48 = v5197;

    // 0x1407594f3: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t374;
    *(uint8_t*)0x7fff001fed56 = t375;
    *(uint8_t*)0x7fff001fed55 = t376;
    *(uint8_t*)0x7fff001fed54 = t377;
    *(uint8_t*)0x7fff001fed53 = t378;
    *(uint8_t*)0x7fff001fed52 = t379;
    *(uint8_t*)0x7fff001fed51 = t380;
    *(uint64_t*)0x7fff001fed50 = v5237;

    // 0x140759513: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5276;

    // 0x140759564: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t381;
    *(uint8_t*)0x7fff001fed5e = t382;
    *(uint8_t*)0x7fff001fed5d = t383;
    *(uint8_t*)0x7fff001fed5c = t384;
    *(uint8_t*)0x7fff001fed5b = t385;
    *(uint8_t*)0x7fff001fed5a = t386;
    *(uint8_t*)0x7fff001fed59 = t387;
    *(uint64_t*)0x7fff001fed58 = v5378;

    // 0x140759593: movzx ecx, bl
    *(bytes<0>*)<sym> = t388;
    *(bytes<0>*)<sym> = t389;

    // 0x140759596: and r9d, ecx
    *(bytes<0>*)<sym> = t390;

    // 0x14075959c: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t391;
    *(uint8_t*)0x7fff001fee06 = t392;
    *(uint8_t*)0x7fff001fee05 = t393;
    *(uint8_t*)0x7fff001fee04 = t394;
    *(uint8_t*)0x7fff001fee03 = t395;
    *(uint8_t*)0x7fff001fee02 = t396;
    *(uint8_t*)0x7fff001fee01 = t397;
    *(uint64_t*)0x7fff001fee00 = v5443;

    // 0x1407595aa: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t398;
    *(uint8_t*)0x7fff001fedce = t399;
    *(uint8_t*)0x7fff001fedcd = t400;
    *(uint8_t*)0x7fff001fedcc = t401;
    *(uint8_t*)0x7fff001fedcb = t402;
    *(uint8_t*)0x7fff001fedca = t403;
    *(uint8_t*)0x7fff001fedc9 = t404;
    *(uint64_t*)0x7fff001fedc8 = v5474;

    // 0x1407596d1: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5816;

    // 0x140759719: mov qword ptr [rcx + r8], r11
    *(uint8_t*)0x7fff001ff00f = t405;
    *(uint8_t*)0x7fff001ff00e = t406;
    *(uint8_t*)0x7fff001ff00d = t407;
    *(uint8_t*)0x7fff001ff00c = t408;
    *(uint8_t*)0x7fff001ff00b = t409;
    *(uint8_t*)0x7fff001ff00a = t410;
    *(uint8_t*)0x7fff001ff009 = t411;
    *(uint64_t*)0x7fff001ff008 = v5893;

    // 0x140759729: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t412;
    *(uint8_t*)0x7fff001fedd6 = t413;
    *(uint8_t*)0x7fff001fedd5 = t414;
    *(uint8_t*)0x7fff001fedd4 = t415;
    *(uint8_t*)0x7fff001fedd3 = t416;
    *(uint8_t*)0x7fff001fedd2 = t417;
    *(uint8_t*)0x7fff001fedd1 = t418;
    *(uint64_t*)0x7fff001fedd0 = v5924;

    // 0x14075976a: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t419;
    *(uint8_t*)0x7fff001fede6 = t420;
    *(uint8_t*)0x7fff001fede5 = t421;
    *(uint8_t*)0x7fff001fede4 = t422;
    *(uint8_t*)0x7fff001fede3 = t423;
    *(uint8_t*)0x7fff001fede2 = t424;
    *(uint8_t*)0x7fff001fede1 = t425;
    *(uint64_t*)0x7fff001fede0 = v6016;

    // 0x140759857: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6263;

    // 0x14075985e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5906;

    // 0x140759868: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6294;

    // 0x140759882: movzx edx, bl
    *(bytes<0>*)<sym> = t426;
    *(bytes<0>*)<sym> = t427;

    // 0x14075990d: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = t428;
    *(uint8_t*)0x7fff001fee46 = t429;
    *(uint8_t*)0x7fff001fee45 = t430;
    *(uint8_t*)0x7fff001fee44 = t431;
    *(uint8_t*)0x7fff001fee43 = t432;
    *(uint8_t*)0x7fff001fee42 = t433;
    *(uint8_t*)0x7fff001fee41 = t434;
    *(uint64_t*)0x7fff001fee40 = v6024;

    // 0x140759910: mov qword ptr [rdx + 8], r8
    *(uint8_t*)0x7fff001fee4f = t435;
    *(uint8_t*)0x7fff001fee4e = t436;
    *(uint8_t*)0x7fff001fee4d = t437;
    *(uint8_t*)0x7fff001fee4c = t438;
    *(uint8_t*)0x7fff001fee4b = t439;
    *(uint8_t*)0x7fff001fee4a = t440;
    *(uint8_t*)0x7fff001fee49 = t441;
    *(uint64_t*)0x7fff001fee48 = v6213;

    // 0x140759914: mov qword ptr [rdx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t442;
    *(uint8_t*)0x7fff001fee76 = t443;
    *(uint8_t*)0x7fff001fee75 = t444;
    *(uint8_t*)0x7fff001fee74 = t445;
    *(uint8_t*)0x7fff001fee73 = t446;
    *(uint8_t*)0x7fff001fee72 = t447;
    *(uint8_t*)0x7fff001fee71 = t448;
    *(uint64_t*)0x7fff001fee70 = v6371;

    // 0x140759918: mov qword ptr [rdx + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t449;
    *(uint8_t*)0x7fff001feece = t450;
    *(uint8_t*)0x7fff001feecd = t451;
    *(uint8_t*)0x7fff001feecc = t452;
    *(uint8_t*)0x7fff001feecb = t453;
    *(uint8_t*)0x7fff001feeca = t454;
    *(uint8_t*)0x7fff001feec9 = t455;
    *(uint64_t*)0x7fff001feec8 = v6438;

    // 0x140759929: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6527;

    // 0x140759972: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6582;

    // 0x14075998d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t456;
    *(uint8_t*)0x7fff001feda6 = t457;
    *(uint8_t*)0x7fff001feda5 = t458;
    *(uint8_t*)0x7fff001feda4 = t459;
    *(uint8_t*)0x7fff001feda3 = t460;
    *(uint8_t*)0x7fff001feda2 = t461;
    *(uint8_t*)0x7fff001feda1 = t462;
    *(uint64_t*)0x7fff001feda0 = v6617;

    // 0x140759997: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t463;
    *(uint8_t*)0x7fff001fedf6 = t464;
    *(uint8_t*)0x7fff001fedf5 = t465;
    *(uint8_t*)0x7fff001fedf4 = t466;
    *(uint8_t*)0x7fff001fedf3 = t467;
    *(uint8_t*)0x7fff001fedf2 = t468;
    *(uint8_t*)0x7fff001fedf1 = t469;
    *(uint64_t*)0x7fff001fedf0 = v6632;

    // 0x140759a3b: mov qword ptr [r8 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t470;
    *(uint8_t*)0x7fff001fef36 = t471;
    *(uint8_t*)0x7fff001fef35 = t472;
    *(uint8_t*)0x7fff001fef34 = t473;
    *(uint8_t*)0x7fff001fef33 = t474;
    *(uint8_t*)0x7fff001fef32 = t475;
    *(uint8_t*)0x7fff001fef31 = t476;
    *(uint64_t*)0x7fff001fef30 = v6817;

    // 0x140759a83: mov qword ptr [r8 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t477;
    *(uint8_t*)0x7fff001fef3e = t478;
    *(uint8_t*)0x7fff001fef3d = t479;
    *(uint8_t*)0x7fff001fef3c = t480;
    *(uint8_t*)0x7fff001fef3b = t481;
    *(uint8_t*)0x7fff001fef3a = t482;
    *(uint8_t*)0x7fff001fef39 = t483;
    *(uint64_t*)0x7fff001fef38 = v6895;

    // 0x140759af5: mov qword ptr [r8 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t484;
    *(uint8_t*)0x7fff001fef66 = t485;
    *(uint8_t*)0x7fff001fef65 = t486;
    *(uint8_t*)0x7fff001fef64 = t487;
    *(uint8_t*)0x7fff001fef63 = t488;
    *(uint8_t*)0x7fff001fef62 = t489;
    *(uint8_t*)0x7fff001fef61 = t490;
    *(uint64_t*)0x7fff001fef60 = v7007;

    // 0x140759b7e: mov qword ptr [r8 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t491;
    *(uint8_t*)0x7fff001fef96 = t492;
    *(uint8_t*)0x7fff001fef95 = t493;
    *(uint8_t*)0x7fff001fef94 = t494;
    *(uint8_t*)0x7fff001fef93 = t495;
    *(uint8_t*)0x7fff001fef92 = t496;
    *(uint8_t*)0x7fff001fef91 = t497;
    *(uint64_t*)0x7fff001fef90 = v7148;

    // 0x140759bf9: mov qword ptr [r8 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t498;
    *(uint8_t*)0x7fff001fefb6 = t499;
    *(uint8_t*)0x7fff001fefb5 = t500;
    *(uint8_t*)0x7fff001fefb4 = t501;
    *(uint8_t*)0x7fff001fefb3 = t502;
    *(uint8_t*)0x7fff001fefb2 = t503;
    *(uint8_t*)0x7fff001fefb1 = t504;
    *(uint64_t*)0x7fff001fefb0 = v7280;

    // 0x140759c66: mov qword ptr [r8 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t505;
    *(uint8_t*)0x7fff001fefde = t506;
    *(uint8_t*)0x7fff001fefdd = t507;
    *(uint8_t*)0x7fff001fefdc = t508;
    *(uint8_t*)0x7fff001fefdb = t509;
    *(uint8_t*)0x7fff001fefda = t510;
    *(uint8_t*)0x7fff001fefd9 = t511;
    *(uint64_t*)0x7fff001fefd8 = v7391;

    // 0x14047ddb4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xdd;
    *(uint64_t*)0x7fff001fee38 = 0x14047ddb9;

    // 0x14047ddc1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xdd;
    *(uint64_t*)0x7fff001feff8 = 0x14047ddc5;

    // 0x9831cae27ba3261c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t512;
    *(uint8_t*)0x9831cae27ba3261c = t512;

    // 0x9831cae27ba3261e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t513;
    *(uint8_t*)0x9831cae27ba3261c = t513;

    // 0x9831cae27ba32620: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t514;
    *(uint8_t*)0x9831cae27ba3261c = t514;

    // 0x9831cae27ba32622: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t515;
    *(uint8_t*)0x9831cae27ba3261c = t515;

    // 0x9831cae27ba32624: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t516;
    *(uint8_t*)0x9831cae27ba3261c = t516;

    // 0x9831cae27ba32626: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t517;
    *(uint8_t*)0x9831cae27ba3261c = t517;

    // 0x9831cae27ba32628: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t518;
    *(uint8_t*)0x9831cae27ba3261c = t518;

    // 0x9831cae27ba3262a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t519;
    *(uint8_t*)0x9831cae27ba3261c = t519;

    // 0x9831cae27ba3262c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t520;
    *(uint8_t*)0x9831cae27ba3261c = t520;

    // 0x9831cae27ba3262e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t521;
    *(uint8_t*)0x9831cae27ba3261c = t521;

    // 0x9831cae27ba32630: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t522;
    *(uint8_t*)0x9831cae27ba3261c = t522;

    // 0x9831cae27ba32632: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t523;
    *(uint8_t*)0x9831cae27ba3261c = t523;

    // 0x9831cae27ba32634: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t524;
    *(uint8_t*)0x9831cae27ba3261c = t524;

    // 0x9831cae27ba32636: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t525;
    *(uint8_t*)0x9831cae27ba3261c = t525;

    // 0x9831cae27ba32638: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t526;
    *(uint8_t*)0x9831cae27ba3261c = t526;

    // 0x9831cae27ba3263a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t527;
    *(uint8_t*)0x9831cae27ba3261c = t527;

    // 0x9831cae27ba3263c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t528;
    *(uint8_t*)0x9831cae27ba3261c = t528;

    // 0x9831cae27ba3263e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t529;
    *(uint8_t*)0x9831cae27ba3261c = t529;

    // 0x9831cae27ba32640: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t530;
    *(uint8_t*)0x9831cae27ba3261c = t530;

    // 0x9831cae27ba32642: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t531;
    *(uint8_t*)0x9831cae27ba3261c = t531;

    // 0x9831cae27ba32644: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t532;
    *(uint8_t*)0x9831cae27ba3261c = t532;

    // 0x9831cae27ba32646: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t533;
    *(uint8_t*)0x9831cae27ba3261c = t533;

    // 0x9831cae27ba32648: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t534;
    *(uint8_t*)0x9831cae27ba3261c = t534;

    // 0x9831cae27ba3264a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t535;
    *(uint8_t*)0x9831cae27ba3261c = t535;

    // 0x9831cae27ba3264c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t536;
    *(uint8_t*)0x9831cae27ba3261c = t536;

    // 0x9831cae27ba3264e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t537;
    *(uint8_t*)0x9831cae27ba3261c = t537;

    // 0x9831cae27ba32650: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t538;
    *(uint8_t*)0x9831cae27ba3261c = t538;

    // 0x9831cae27ba32652: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t539;
    *(uint8_t*)0x9831cae27ba3261c = t539;

    // 0x9831cae27ba32654: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t540;
    *(uint8_t*)0x9831cae27ba3261c = t540;

    // 0x9831cae27ba32656: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t541;
    *(uint8_t*)0x9831cae27ba3261c = t541;

    // 0x9831cae27ba32658: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t542;
    *(uint8_t*)0x9831cae27ba3261c = t542;

    // 0x9831cae27ba3265a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t543;
    *(uint8_t*)0x9831cae27ba3261c = t543;

    // 0x9831cae27ba3265c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t544;
    *(uint8_t*)0x9831cae27ba3261c = t544;

    // 0x9831cae27ba3265e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t545;
    *(uint8_t*)0x9831cae27ba3261c = t545;

    // 0x9831cae27ba32660: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t546;
    *(uint8_t*)0x9831cae27ba3261c = t546;

    // 0x9831cae27ba32662: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t547;
    *(uint8_t*)0x9831cae27ba3261c = t547;

    // 0x9831cae27ba32664: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t548;
    *(uint8_t*)0x9831cae27ba3261c = t548;

    // 0x9831cae27ba32666: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t549;
    *(uint8_t*)0x9831cae27ba3261c = t549;

    // 0x9831cae27ba32668: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t550;
    *(uint8_t*)0x9831cae27ba3261c = t550;

    // 0x9831cae27ba3266a: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t551;
    *(uint8_t*)0x9831cae27ba3261c = t551;

    // 0x9831cae27ba3266c: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t552;
    *(uint8_t*)0x9831cae27ba3261c = t552;

    // 0x9831cae27ba3266e: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t553;
    *(uint8_t*)0x9831cae27ba3261c = t553;

    // 0x9831cae27ba32670: add byte ptr [rax], al
    *(uint8_t*)0x9831cae27ba3261c = t554;
    *(uint8_t*)0x9831cae27ba3261c = t554;
```
