# Devirtualized pseudocode — chain driver_1403b795c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403b795c` |
| seed | `0x5917f8bb617b3763` |
| insns_emulated | `4000` |
| expected_insns | `1992` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd24c82` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2859 |
| raw mem_writes | 4159 |
| stmts after lifting | 5450 |
| constant-only writes before fold | 3476 |
| constant-only writes after fold  | 3476 |
| byte-stores coalesced | 251 |
| stmts killed by DCE | 2696 |
| CSE duplicate RHS avoided | 72 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.57 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd24c84
```

## CSE common sub-expressions

```
    t1 = (v4814 ^ v4810)
    t2 = (v4816 * v4810)
    t3 = (v4827 >> 0x3c)
    t4 = (v4836 >> 0x20)
    t5 = (v4838 >> (zext<64>(extract<7:0>(v4829)) & 0x3f))
    t6 = (v4845 ^ v4823)
    t7 = (v4862 * v4810)
    t8 = (v4875 ^ v4873)
    t9 = (v4877 * v4873)
   t10 = (v4888 >> 0x3c)
   t11 = (v4897 >> 0x20)
   t12 = (v4899 >> (zext<64>(extract<7:0>(v4890)) & 0x3f))
   t13 = (v4906 ^ v4884)
   t14 = (v4913 * v4873)
   t15 = (v4920 ^ v4869)
   t16 = (v5015 ^ v5008)
   t17 = concat(0x0, ((v5029 == 1) ? 0x1 : 0x0))
   t18 = zext<?>(v5044)
   t19 = (v5056 ^ v5054)
   t20 = (v5060 * v5054)
   t21 = (v5071 >> 0x3c)
   t22 = (v5080 >> 0x20)
   t23 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t24 = (v5089 ^ v5067)
   t25 = (v5096 * v5054)
   t26 = (v5103 ^ v4869)
   t27 = (v5123 ^ v5116)
   t28 = concat(0x0, ((v5137 == 1) ? 0x1 : 0x0))
   t29 = zext<?>(v5152)
   t30 = (v5164 ^ v5162)
   t31 = (v5166 * v5162)
   t32 = (v5177 >> 0x3c)
   t33 = (v5186 >> 0x20)
   t34 = (v5188 >> (zext<64>(extract<7:0>(v5179)) & 0x3f))
   t35 = (v5195 ^ v5173)
   t36 = (v5219 * v5162)
   t37 = (v5226 ^ v4869)
   t38 = (v5237 ^ v5230)
   t39 = concat(0x0, ((v5244 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5270)
   t41 = (v5058 ^ v5298)
   t42 = (v5300 * v5298)
   t43 = (v5311 >> 0x3c)
   t44 = (v5320 >> 0x20)
   t45 = (v5322 >> (zext<64>(extract<7:0>(v5313)) & 0x3f))
   t46 = (v5329 ^ v5307)
   t47 = (v5336 * v5298)
   t48 = (v5343 ^ v4869)
   t49 = (v5365 - v4986)
   t50 = (v5396 + v5388)
   t51 = (v5940 * v5942)
   t52 = (v5969 * v5967)
   t53 = (v5971 + v5944)
   t54 = (v5963 * v5938)
   t55 = (v5996 * v5942)
   t56 = (v6002 + v5998)
   t57 = (v6018 + v6010)
   t58 = (v6028 * v5967)
   t59 = (v6020 + v5992)
   t60 = (v6030 + v5992)
   t61 = (v6119 - v6117)
   t62 = (v6137 - v6117)
   t63 = (v6139 - v6131)
   t64 = (v6117 + v6159)
   t65 = -(v6159)
   t66 = (v6346 * v6348)
   t67 = (v6360 * v6358)
   t68 = (v6362 + v6350)
   t69 = (v6354 * v6344)
   t70 = (v6378 * v6348)
   t71 = (v6380 * v6358)
   t72 = (v6382 + v6135)
   t73 = (v6390 + v6374)
   t74 = (v6386 + v6374)
   t75 = concat(extract<63:8>(v6418), 0x0)
   t76 = concat(extract<63:8>(v6418), 0x30)
   t77 = (v6624 * v6626)
   t78 = (v6640 * v6638)
   t79 = (v6642 + v6628)
   t80 = (v6634 * v6622)
   t81 = (v6778 * v6626)
   t82 = (v6780 + v6654)
   t83 = (v6792 + v6784)
   t84 = (v6794 + v6771)
   t85 = (v6646 + v6810)
   t86 = (v6654 - v6810)
   t87 = (v6638 * v6626)
   t88 = (v6834 * v6626)
   t89 = (v6830 + v6822)
   t90 = (v6836 + v6822)
   t91 = concat(extract<63:8>(v6626), 0x30)
   t92 = (v6965 - v3171)
   t93 = (v6975 + v6967)
   t94 = (v6985 | v5132)
   t95 = concat(extract<63:8>(v6810), 0x1)
   t96 = concat(extract<63:8>(v6626), 0x31)
   t97 = (v6987 | v5024)
   t98 = concat(0x0, ((v7008 == 0) ? 0x1 : 0x0))
   t99 = concat(0x0, (((v7008 == 0) ? 0x1 : 0x0) | 0x1))
  t100 = concat(0x0, ((((v7008 == 0) ? 0x1 : 0x0) | 0x1) & 0x31))
  t101 = zext<?>(v7125)
  t102 = (v7128 * v6977)
  t103 = (v7135 + v3191)
  t104 = zext<?>(v7197)
  t105 = zext<?>(v7207)
  t106 = zext<?>(v7210)
  t107 = (v7229 + v5347)
  t108 = zext<?>(v7302)
  t109 = zext<?>(v7305)
  t110 = zext<?>(v7314)
  t111 = (v7237 >> 0x20)
  t112 = zext<?>(v7444)
  t113 = zext<?>(v7453)
  t114 = (v11402 * v11404)
  t115 = (v11394 + v11404)
  t116 = concat(extract<63:8>(v11404), 0x1)
  t117 = concat(extract<63:8>(v11404), 0xd)
  t118 = (v11406 + v11394)
  t119 = (v11487 - v11465)
  t120 = (v11410 - v11465)
  t121 = (v11469 - v11465)
  t122 = (v11477 - v11465)
  t123 = (v11465 + v11384)
  t124 = (v11621 + v11613)
  t125 = (v11661 - v11663)
  t126 = (v11689 + v11663)
  t127 = (v11761 * v11763)
  t128 = zext<?>(v11807)
  t129 = zext<?>(v11815)
  t130 = zext<?>(v11832)
  t131 = zext<?>(v11835)
  t132 = zext<?>(v11843)
  t133 = (v11805 >> 0x18)
  t134 = zext<?>(v11865)
  t135 = zext<?>(v11868)
  t136 = zext<?>(v11887)
  t137 = zext<?>(v11890)
  t138 = concat(0x0, (((~(v11924) & ~(v11928)) == 1) ? 0x1 : 0x0))
  t139 = zext<?>(v11942)
  t140 = zext<?>(v11958)
  t141 = zext<?>(v11967)
  t142 = (v11959 << 0x18)
  t143 = (v11989 >> 0x30)
  t144 = zext<?>(v12029)
  t145 = concat(0x0, (((~(v12101) & ~(v12105)) == 1) ? 0x1 : 0x0))
  t146 = zext<?>(v12183)
  t147 = zext<?>(v12192)
  t148 = concat(0x0, ((v12213 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v12217)
  t150 = zext<?>(v12225)
  t151 = zext<?>(v12233)
  t152 = zext<?>(v12244)
  t153 = zext<?>(v12261)
  t154 = (v12272 & v11982)
  t155 = (v12270 << 0x30)
  t156 = (v12274 - v12288)
  t157 = (v12290 + v12281)
  t158 = (v12310 * v12288)
  t159 = (v12590 * v12592)
  t160 = (v12773 * v12769)
  t161 = (v12775 + v12594)
  t162 = (v12769 * v12588)
  t163 = (v12791 * v12767)
  t164 = (v12793 + v12787)
  t165 = (v12825 * v12767)
  t166 = (v12831 * v12767)
  t167 = (v12827 + v12817)
  t168 = (v12833 + v12817)
  t169 = (v12907 - v12900)
  t170 = (v12909 + v12917)
  t171 = -(v12927)
  t172 = (v12933 - v12900)
  t173 = (v12941 + v12917)
  t174 = (v13067 - v13065)
  t175 = (v13117 + v12900)
  t176 = (v13145 + v13143)
  t177 = (v14268 ^ v13090)
  t178 = (v14663 + v12879)
  t179 = (v17567 - v17569)
  t180 = zext<?>(v17658)
  t181 = zext<?>(v17666)
  t182 = zext<?>(v17681)
  t183 = zext<?>(v17684)
  t184 = zext<?>(v17692)
  t185 = (v17707 >> 0x1b)
  t186 = zext<?>(v17716)
  t187 = zext<?>(v17719)
  t188 = zext<?>(v17736)
  t189 = zext<?>(v17739)
  t190 = concat(0x0, (((~(v17773) & ~(v17777)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v17791)
  t192 = zext<?>(v17807)
  t193 = zext<?>(v17816)
  t194 = (v17808 << 0x1b)
  t195 = (v17656 >> 0x36)
  t196 = zext<?>(v17854)
  t197 = concat(0x0, (((~(v17936) & ~(v17940)) == 1) ? 0x1 : 0x0))
  t198 = zext<?>(v17985)
  t199 = zext<?>(v17994)
  t200 = concat(0x0, ((v18015 == 1) ? 0x1 : 0x0))
  t201 = zext<?>(v18019)
  t202 = zext<?>(v18027)
  t203 = zext<?>(v18035)
  t204 = zext<?>(v18044)
  t205 = zext<?>(v18061)
  t206 = (v18070 & v17831)
  t207 = (v18062 << 0x36)
  t208 = (v18072 | v18079)
  t209 = (v18093 - v18086)
  t210 = (v18383 + v14667)
  t211 = (v18440 + v18434)
  t212 = (v18990 * v18988)
  t213 = (v18996 >> 0x20)
  t214 = (v19005 >> 0x3c)
  t215 = (v18998 >> (zext<64>(extract<7:0>(v19007)) & 0x3f))
  t216 = (v19014 ^ v18992)
  t217 = (v19023 * v18988)
  t218 = (v19030 ^ v18984)
  t219 = (v19055 * v19034)
  t220 = -(v19057)
  t221 = (v19073 * v19034)
  t222 = (v19079 ^ v18984)
  t223 = (v19081 ^ v19075)
  t224 = (v19095 * v19034)
  t225 = (v19101 - v19097)
  t226 = extract<63:56>(v2048)
  t227 = extract<55:48>(v2048)
  t228 = extract<47:40>(v2048)
  t229 = extract<39:32>(v2048)
  t230 = extract<31:24>(v2048)
  t231 = extract<23:16>(v2048)
  t232 = extract<15:8>(v2048)
  t233 = extract<63:56>(v2050)
  t234 = extract<55:48>(v2050)
  t235 = extract<47:40>(v2050)
  t236 = extract<39:32>(v2050)
  t237 = extract<31:24>(v2050)
  t238 = extract<23:16>(v2050)
  t239 = extract<15:8>(v2050)
  t240 = extract<63:56>(v2054)
  t241 = extract<55:48>(v2054)
  t242 = extract<47:40>(v2054)
  t243 = extract<39:32>(v2054)
  t244 = extract<31:24>(v2054)
  t245 = extract<23:16>(v2054)
  t246 = extract<15:8>(v2054)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2056)
  t255 = extract<55:48>(v2056)
  t256 = extract<47:40>(v2056)
  t257 = extract<39:32>(v2056)
  t258 = extract<31:24>(v2056)
  t259 = extract<23:16>(v2056)
  t260 = extract<15:8>(v2056)
  t261 = extract<63:56>(v2051)
  t262 = extract<55:48>(v2051)
  t263 = extract<47:40>(v2051)
  t264 = extract<39:32>(v2051)
  t265 = extract<31:24>(v2051)
  t266 = extract<23:16>(v2051)
  t267 = extract<15:8>(v2051)
  t268 = extract<63:56>(v2053)
  t269 = extract<55:48>(v2053)
  t270 = extract<47:40>(v2053)
  t271 = extract<39:32>(v2053)
  t272 = extract<31:24>(v2053)
  t273 = extract<23:16>(v2053)
  t274 = extract<15:8>(v2053)
  t275 = extract<63:56>(v2055)
  t276 = extract<55:48>(v2055)
  t277 = extract<47:40>(v2055)
  t278 = extract<39:32>(v2055)
  t279 = extract<31:24>(v2055)
  t280 = extract<23:16>(v2055)
  t281 = extract<15:8>(v2055)
  t282 = extract<63:56>(v2057)
  t283 = extract<55:48>(v2057)
  t284 = extract<47:40>(v2057)
  t285 = extract<39:32>(v2057)
  t286 = extract<31:24>(v2057)
  t287 = extract<23:16>(v2057)
  t288 = extract<15:8>(v2057)
  t289 = extract<63:56>(v2403)
  t290 = extract<55:48>(v2403)
  t291 = extract<47:40>(v2403)
  t292 = extract<39:32>(v2403)
  t293 = extract<31:24>(v2403)
  t294 = extract<23:16>(v2403)
  t295 = extract<15:8>(v2403)
  t296 = extract<63:56>(v2059)
  t297 = extract<55:48>(v2059)
  t298 = extract<47:40>(v2059)
  t299 = extract<39:32>(v2059)
  t300 = extract<31:24>(v2059)
  t301 = extract<23:16>(v2059)
  t302 = extract<15:8>(v2059)
  t303 = extract<63:56>(v2049)
  t304 = extract<55:48>(v2049)
  t305 = extract<47:40>(v2049)
  t306 = extract<39:32>(v2049)
  t307 = extract<31:24>(v2049)
  t308 = extract<23:16>(v2049)
  t309 = extract<15:8>(v2049)
  t310 = extract<63:56>(v4227)
  t311 = extract<55:48>(v4227)
  t312 = extract<47:40>(v4227)
  t313 = extract<39:32>(v4227)
  t314 = extract<31:24>(v4227)
  t315 = extract<23:16>(v4227)
  t316 = extract<15:8>(v4227)
  t317 = extract<63:56>(v4240)
  t318 = extract<55:48>(v4240)
  t319 = extract<47:40>(v4240)
  t320 = extract<39:32>(v4240)
  t321 = extract<31:24>(v4240)
  t322 = extract<23:16>(v4240)
  t323 = extract<15:8>(v4240)
  t324 = extract<63:56>(v4266)
  t325 = extract<55:48>(v4266)
  t326 = extract<47:40>(v4266)
  t327 = extract<39:32>(v4266)
  t328 = extract<31:24>(v4266)
  t329 = extract<23:16>(v4266)
  t330 = extract<15:8>(v4266)
  t331 = extract<63:56>(v4279)
  t332 = extract<55:48>(v4279)
  t333 = extract<47:40>(v4279)
  t334 = extract<39:32>(v4279)
  t335 = extract<31:24>(v4279)
  t336 = extract<23:16>(v4279)
  t337 = extract<15:8>(v4279)
  t338 = extract<63:56>(v4292)
  t339 = extract<55:48>(v4292)
  t340 = extract<47:40>(v4292)
  t341 = extract<39:32>(v4292)
  t342 = extract<31:24>(v4292)
  t343 = extract<23:16>(v4292)
  t344 = extract<15:8>(v4292)
  t345 = extract<63:56>(v4305)
  t346 = extract<55:48>(v4305)
  t347 = extract<47:40>(v4305)
  t348 = extract<39:32>(v4305)
  t349 = extract<31:24>(v4305)
  t350 = extract<23:16>(v4305)
  t351 = extract<15:8>(v4305)
  t352 = extract<63:56>(v4318)
  t353 = extract<55:48>(v4318)
  t354 = extract<47:40>(v4318)
  t355 = extract<39:32>(v4318)
  t356 = extract<31:24>(v4318)
  t357 = extract<23:16>(v4318)
  t358 = extract<15:8>(v4318)
  t359 = extract<63:56>(v5024)
  t360 = extract<55:48>(v5024)
  t361 = extract<47:40>(v5024)
  t362 = extract<39:32>(v5024)
  t363 = extract<31:24>(v5024)
  t364 = extract<23:16>(v5024)
  t365 = extract<15:8>(v5024)
  t366 = extract<31:0>(v5042)
  t367 = ((v5029 == 1) ? 0x1 : 0x0)
  t368 = extract<63:56>(v5132)
  t369 = extract<55:48>(v5132)
  t370 = extract<47:40>(v5132)
  t371 = extract<39:32>(v5132)
  t372 = extract<31:24>(v5132)
  t373 = extract<23:16>(v5132)
  t374 = extract<15:8>(v5132)
  t375 = extract<31:0>(v5150)
  t376 = extract<63:56>(v5239)
  t377 = extract<55:48>(v5239)
  t378 = extract<47:40>(v5239)
  t379 = extract<39:32>(v5239)
  t380 = extract<31:24>(v5239)
  t381 = extract<23:16>(v5239)
  t382 = extract<15:8>(v5239)
  t383 = ((v5244 == 1) ? 0x1 : 0x0)
  t384 = extract<31:0>(v5259)
  t385 = (v5152 & extract<31:0>(v5259))
  t386 = extract<63:56>(v5347)
  t387 = extract<55:48>(v5347)
  t388 = extract<47:40>(v5347)
  t389 = extract<39:32>(v5347)
  t390 = extract<31:24>(v5347)
  t391 = extract<23:16>(v5347)
  t392 = extract<15:8>(v5347)
  t393 = extract<63:56>(v6098)
  t394 = extract<55:48>(v6098)
  t395 = extract<47:40>(v6098)
  t396 = extract<39:32>(v6098)
  t397 = extract<31:24>(v6098)
  t398 = extract<23:16>(v6098)
  t399 = extract<15:8>(v6098)
  t400 = extract<63:56>(v6438)
  t401 = extract<55:48>(v6438)
  t402 = extract<47:40>(v6438)
  t403 = extract<39:32>(v6438)
  t404 = extract<31:24>(v6438)
  t405 = extract<23:16>(v6438)
  t406 = extract<15:8>(v6438)
  t407 = extract<63:56>(v7025)
  t408 = extract<55:48>(v7025)
  t409 = extract<47:40>(v7025)
  t410 = extract<39:32>(v7025)
  t411 = extract<31:24>(v7025)
  t412 = extract<23:16>(v7025)
  t413 = extract<15:8>(v7025)
  t414 = extract<63:56>(v6200)
  t415 = extract<55:48>(v6200)
  t416 = extract<47:40>(v6200)
  t417 = extract<39:32>(v6200)
  t418 = extract<31:24>(v6200)
  t419 = extract<23:16>(v6200)
  t420 = extract<15:8>(v6200)
  t421 = extract<63:56>(v7062)
  t422 = extract<55:48>(v7062)
  t423 = extract<47:40>(v7062)
  t424 = extract<39:32>(v7062)
  t425 = extract<31:24>(v7062)
  t426 = extract<23:16>(v7062)
  t427 = extract<15:8>(v7062)
  t428 = extract<63:56>(v6910)
  t429 = extract<55:48>(v6910)
  t430 = extract<47:40>(v6910)
  t431 = extract<39:32>(v6910)
  t432 = extract<31:24>(v6910)
  t433 = extract<23:16>(v6910)
  t434 = extract<15:8>(v6910)
  t435 = extract<63:56>(v6961)
  t436 = extract<55:48>(v6961)
  t437 = extract<47:40>(v6961)
  t438 = extract<39:32>(v6961)
  t439 = extract<31:24>(v6961)
  t440 = extract<23:16>(v6961)
  t441 = extract<15:8>(v6961)
  t442 = ((((v7008 == 0) ? 0x1 : 0x0) | 0x1) & 0x31)
  t443 = zext<?>(v7124)
  t444 = extract<63:56>(v7139)
  t445 = extract<55:48>(v7139)
  t446 = extract<47:40>(v7139)
  t447 = extract<39:32>(v7139)
  t448 = extract<31:24>(v7139)
  t449 = extract<23:16>(v7139)
  t450 = extract<15:8>(v7139)
  t451 = (v7207 & extract<31:0>(v5150))
  t452 = extract<31:0>(v7237)
  t453 = (v7302 - 0x88dc6fef)
  t454 = (v7305 + 0x88dc6fe8)
  t455 = (extract<31:0>(v7437) - 0x5cf27731)
  t456 = (v7444 + 0x5cf27731)
  t457 = extract<63:56>(v8266)
  t458 = extract<55:48>(v8266)
  t459 = extract<47:40>(v8266)
  t460 = extract<39:32>(v8266)
  t461 = extract<31:24>(v8266)
  t462 = extract<23:16>(v8266)
  t463 = extract<15:8>(v8266)
  t464 = extract<63:56>(v8279)
  t465 = extract<55:48>(v8279)
  t466 = extract<47:40>(v8279)
  t467 = extract<39:32>(v8279)
  t468 = extract<31:24>(v8279)
  t469 = extract<23:16>(v8279)
  t470 = extract<15:8>(v8279)
  t471 = extract<63:56>(v8305)
  t472 = extract<55:48>(v8305)
  t473 = extract<47:40>(v8305)
  t474 = extract<39:32>(v8305)
  t475 = extract<31:24>(v8305)
  t476 = extract<23:16>(v8305)
  t477 = extract<15:8>(v8305)
  t478 = extract<63:56>(v8318)
  t479 = extract<55:48>(v8318)
  t480 = extract<47:40>(v8318)
  t481 = extract<39:32>(v8318)
  t482 = extract<31:24>(v8318)
  t483 = extract<23:16>(v8318)
  t484 = extract<15:8>(v8318)
  t485 = extract<63:56>(v8331)
  t486 = extract<55:48>(v8331)
  t487 = extract<47:40>(v8331)
  t488 = extract<39:32>(v8331)
  t489 = extract<31:24>(v8331)
  t490 = extract<23:16>(v8331)
  t491 = extract<15:8>(v8331)
  t492 = extract<63:56>(v8346)
  t493 = extract<55:48>(v8346)
  t494 = extract<47:40>(v8346)
  t495 = extract<39:32>(v8346)
  t496 = extract<31:24>(v8346)
  t497 = extract<23:16>(v8346)
  t498 = extract<15:8>(v8346)
  t499 = extract<63:56>(v8359)
  t500 = extract<55:48>(v8359)
  t501 = extract<47:40>(v8359)
  t502 = extract<39:32>(v8359)
  t503 = extract<31:24>(v8359)
  t504 = extract<23:16>(v8359)
  t505 = extract<15:8>(v8359)
  t506 = extract<63:56>(v8372)
  t507 = extract<55:48>(v8372)
  t508 = extract<47:40>(v8372)
  t509 = extract<39:32>(v8372)
  t510 = extract<31:24>(v8372)
  t511 = extract<23:16>(v8372)
  t512 = extract<15:8>(v8372)
  t513 = extract<63:56>(v8385)
  t514 = extract<55:48>(v8385)
  t515 = extract<47:40>(v8385)
  t516 = extract<39:32>(v8385)
  t517 = extract<31:24>(v8385)
  t518 = extract<23:16>(v8385)
  t519 = extract<15:8>(v8385)
  t520 = extract<63:56>(v11635)
  t521 = extract<55:48>(v11635)
  t522 = extract<47:40>(v11635)
  t523 = extract<39:32>(v11635)
  t524 = extract<31:24>(v11635)
  t525 = extract<23:16>(v11635)
  t526 = extract<15:8>(v11635)
  t527 = extract<31:0>(v11805)
  t528 = (v11832 & 0xffffff)
  t529 = (v11815 & 0xffffff)
  t530 = extract<31:0>(v11858)
  t531 = (v11865 & 0xffffff)
  t532 = -(v11843)
  t533 = (v11887 & 0xffffff)
  t534 = -(extract<31:0>(v11930))
  t535 = (0xffffff & v11958)
  t536 = extract<63:56>(v11991)
  t537 = extract<55:48>(v11991)
  t538 = extract<47:40>(v11991)
  t539 = extract<39:32>(v11991)
  t540 = extract<31:24>(v11991)
  t541 = extract<23:16>(v11991)
  t542 = extract<15:8>(v11991)
  t543 = extract<31:0>(v11991)
  t544 = (v11967 - v11942)
  t545 = extract<63:56>(v12122)
  t546 = extract<55:48>(v12122)
  t547 = extract<47:40>(v12122)
  t548 = extract<39:32>(v12122)
  t549 = extract<31:24>(v12122)
  t550 = extract<23:16>(v12122)
  t551 = extract<15:8>(v12122)
  t552 = extract<63:56>(v11693)
  t553 = extract<55:48>(v11693)
  t554 = extract<47:40>(v11693)
  t555 = extract<39:32>(v11693)
  t556 = extract<31:24>(v11693)
  t557 = extract<23:16>(v11693)
  t558 = extract<15:8>(v11693)
  t559 = extract<63:56>(v11773)
  t560 = extract<55:48>(v11773)
  t561 = extract<47:40>(v11773)
  t562 = extract<39:32>(v11773)
  t563 = extract<31:24>(v11773)
  t564 = extract<23:16>(v11773)
  t565 = extract<15:8>(v11773)
  t566 = (v11890 + extract<31:0>(v11930))
  t567 = -(v12183)
  t568 = (v12192 & 0xffffff)
  t569 = (extract<31:0>(v12215) & extract<31:0>(v11930))
  t570 = (v12217 | extract<31:0>(v12181))
  t571 = (v12225 + v12029)
  t572 = (v12244 - v12233)
  t573 = extract<63:56>(v12338)
  t574 = extract<55:48>(v12338)
  t575 = extract<47:40>(v12338)
  t576 = extract<39:32>(v12338)
  t577 = extract<31:24>(v12338)
  t578 = extract<23:16>(v12338)
  t579 = extract<15:8>(v12338)
  t580 = extract<63:56>(v12879)
  t581 = extract<55:48>(v12879)
  t582 = extract<47:40>(v12879)
  t583 = extract<39:32>(v12879)
  t584 = extract<31:24>(v12879)
  t585 = extract<23:16>(v12879)
  t586 = extract<15:8>(v12879)
  t587 = extract<63:56>(v13090)
  t588 = extract<55:48>(v13090)
  t589 = extract<47:40>(v13090)
  t590 = extract<39:32>(v13090)
  t591 = extract<31:24>(v13090)
  t592 = extract<23:16>(v13090)
  t593 = extract<15:8>(v13090)
  t594 = extract<63:56>(v13159)
  t595 = extract<55:48>(v13159)
  t596 = extract<47:40>(v13159)
  t597 = extract<39:32>(v13159)
  t598 = extract<31:24>(v13159)
  t599 = extract<23:16>(v13159)
  t600 = extract<15:8>(v13159)
  t601 = extract<63:56>(v14643)
  t602 = extract<55:48>(v14643)
  t603 = extract<47:40>(v14643)
  t604 = extract<39:32>(v14643)
  t605 = extract<31:24>(v14643)
  t606 = extract<23:16>(v14643)
  t607 = extract<15:8>(v14643)
  t608 = extract<63:56>(v14667)
  t609 = extract<55:48>(v14667)
  t610 = extract<47:40>(v14667)
  t611 = extract<39:32>(v14667)
  t612 = extract<31:24>(v14667)
  t613 = extract<23:16>(v14667)
  t614 = extract<15:8>(v14667)
  t615 = extract<63:56>(v14686)
  t616 = extract<55:48>(v14686)
  t617 = extract<47:40>(v14686)
  t618 = extract<39:32>(v14686)
  t619 = extract<31:24>(v14686)
  t620 = extract<23:16>(v14686)
  t621 = extract<15:8>(v14686)
  t622 = extract<63:56>(v15616)
  t623 = extract<55:48>(v15616)
  t624 = extract<47:40>(v15616)
  t625 = extract<39:32>(v15616)
  t626 = extract<31:24>(v15616)
  t627 = extract<23:16>(v15616)
  t628 = extract<15:8>(v15616)
  t629 = extract<63:56>(v15629)
  t630 = extract<55:48>(v15629)
  t631 = extract<47:40>(v15629)
  t632 = extract<39:32>(v15629)
  t633 = extract<31:24>(v15629)
  t634 = extract<23:16>(v15629)
  t635 = extract<15:8>(v15629)
  t636 = extract<63:56>(v15642)
  t637 = extract<55:48>(v15642)
  t638 = extract<47:40>(v15642)
  t639 = extract<39:32>(v15642)
  t640 = extract<31:24>(v15642)
  t641 = extract<23:16>(v15642)
  t642 = extract<15:8>(v15642)
  t643 = extract<63:56>(v15655)
  t644 = extract<55:48>(v15655)
  t645 = extract<47:40>(v15655)
  t646 = extract<39:32>(v15655)
  t647 = extract<31:24>(v15655)
  t648 = extract<23:16>(v15655)
  t649 = extract<15:8>(v15655)
  t650 = extract<63:56>(v15668)
  t651 = extract<55:48>(v15668)
  t652 = extract<47:40>(v15668)
  t653 = extract<39:32>(v15668)
  t654 = extract<31:24>(v15668)
  t655 = extract<23:16>(v15668)
  t656 = extract<15:8>(v15668)
  t657 = extract<63:56>(v15681)
  t658 = extract<55:48>(v15681)
  t659 = extract<47:40>(v15681)
  t660 = extract<39:32>(v15681)
  t661 = extract<31:24>(v15681)
  t662 = extract<23:16>(v15681)
  t663 = extract<15:8>(v15681)
  t664 = extract<63:56>(v17635)
  t665 = extract<55:48>(v17635)
  t666 = extract<47:40>(v17635)
  t667 = extract<39:32>(v17635)
  t668 = extract<31:24>(v17635)
  t669 = extract<23:16>(v17635)
  t670 = extract<15:8>(v17635)
  t671 = extract<31:0>(v17656)
  t672 = (v17681 & 0x7ffffff)
  t673 = (v17666 & 0x7ffffff)
  t674 = extract<31:0>(v17709)
  t675 = (v17716 & 0x7ffffff)
  t676 = -(v17692)
  t677 = (v17736 & 0x7ffffff)
  t678 = -(extract<31:0>(v17779))
  t679 = (0x7ffffff & v17807)
  t680 = extract<31:0>(v17845)
  t681 = (v17816 - v17791)
  t682 = extract<63:56>(v17970)
  t683 = extract<55:48>(v17970)
  t684 = extract<47:40>(v17970)
  t685 = extract<39:32>(v17970)
  t686 = extract<31:24>(v17970)
  t687 = extract<23:16>(v17970)
  t688 = extract<15:8>(v17970)
  t689 = (v17739 + extract<31:0>(v17779))
  t690 = -(v17985)
  t691 = (v17994 & 0x7ffffff)
  t692 = (extract<31:0>(v18017) & extract<31:0>(v17779))
  t693 = (v18019 | extract<31:0>(v17983))
  t694 = (v18027 + v17854)
  t695 = (v18044 - v18035)
  t696 = extract<63:56>(v18107)
  t697 = extract<55:48>(v18107)
  t698 = extract<47:40>(v18107)
  t699 = extract<39:32>(v18107)
  t700 = extract<31:24>(v18107)
  t701 = extract<23:16>(v18107)
  t702 = extract<15:8>(v18107)
  t703 = extract<63:56>(v18448)
  t704 = extract<55:48>(v18448)
  t705 = extract<47:40>(v18448)
  t706 = extract<39:32>(v18448)
  t707 = extract<31:24>(v18448)
  t708 = extract<23:16>(v18448)
  t709 = extract<15:8>(v18448)
  t710 = extract<63:56>(v18467)
  t711 = extract<55:48>(v18467)
  t712 = extract<47:40>(v18467)
  t713 = extract<39:32>(v18467)
  t714 = extract<31:24>(v18467)
  t715 = extract<23:16>(v18467)
  t716 = extract<15:8>(v18467)
  t717 = extract<63:56>(v18862)
  t718 = extract<55:48>(v18862)
  t719 = extract<47:40>(v18862)
  t720 = extract<39:32>(v18862)
  t721 = extract<31:24>(v18862)
  t722 = extract<23:16>(v18862)
  t723 = extract<15:8>(v18862)
  t724 = extract<63:56>(v18870)
  t725 = extract<55:48>(v18870)
  t726 = extract<47:40>(v18870)
  t727 = extract<39:32>(v18870)
  t728 = extract<31:24>(v18870)
  t729 = extract<23:16>(v18870)
  t730 = extract<15:8>(v18870)
  t731 = extract<63:56>(v18902)
  t732 = extract<55:48>(v18902)
  t733 = extract<47:40>(v18902)
  t734 = extract<39:32>(v18902)
  t735 = extract<31:24>(v18902)
  t736 = extract<23:16>(v18902)
  t737 = extract<15:8>(v18902)
  t738 = extract<63:56>(v18900)
  t739 = extract<55:48>(v18900)
  t740 = extract<47:40>(v18900)
  t741 = extract<39:32>(v18900)
  t742 = extract<31:24>(v18900)
  t743 = extract<23:16>(v18900)
  t744 = extract<15:8>(v18900)
  t745 = extract<7:0>(v19048)
  t746 = (0x2 * extract<7:0>(v19048))
  t747 = (0x3 * extract<7:0>(v19048))
  t748 = (0x4 * extract<7:0>(v19048))
  t749 = (0x5 * extract<7:0>(v19048))
  t750 = (0x6 * extract<7:0>(v19048))
  t751 = (0x7 * extract<7:0>(v19048))
  t752 = (0x8 * extract<7:0>(v19048))
  t753 = (0x9 * extract<7:0>(v19048))
  t754 = (0xa * extract<7:0>(v19048))
  t755 = (0xb * extract<7:0>(v19048))
  t756 = (0xc * extract<7:0>(v19048))
  t757 = (0xd * extract<7:0>(v19048))
  t758 = (0xe * extract<7:0>(v19048))
  t759 = (0xf * extract<7:0>(v19048))
  t760 = (0x10 * extract<7:0>(v19048))
  t761 = (0x11 * extract<7:0>(v19048))
  t762 = (0x12 * extract<7:0>(v19048))
  t763 = (0x13 * extract<7:0>(v19048))
  t764 = (0x14 * extract<7:0>(v19048))
  t765 = (0x15 * extract<7:0>(v19048))
  t766 = (0x16 * extract<7:0>(v19048))
  t767 = (0x17 * extract<7:0>(v19048))
  t768 = (0x18 * extract<7:0>(v19048))
  t769 = (0x19 * extract<7:0>(v19048))
  t770 = (0x1a * extract<7:0>(v19048))
  t771 = (0x1b * extract<7:0>(v19048))
  t772 = (0x1c * extract<7:0>(v19048))
  t773 = (0x1d * extract<7:0>(v19048))
  t774 = (0x1e * extract<7:0>(v19048))
  t775 = (0x1f * extract<7:0>(v19048))
  t776 = (0x20 * extract<7:0>(v19048))
  t777 = (0x21 * extract<7:0>(v19048))
  t778 = (0x22 * extract<7:0>(v19048))
  t779 = (0x23 * extract<7:0>(v19048))
  t780 = (0x24 * extract<7:0>(v19048))
  t781 = (0x25 * extract<7:0>(v19048))
  t782 = (0x26 * extract<7:0>(v19048))
  t783 = (0x27 * extract<7:0>(v19048))
  t784 = (0x28 * extract<7:0>(v19048))
  t785 = (0x29 * extract<7:0>(v19048))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141be7caf: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140732f13: mov rbp, rsp
    rbp = v2770;

    // 0x140732f1d: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x140732f25: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x140732f2d: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140732f4c: mov rax, rcx
    rax = v2809;

    // 0x140732fb5: imul rdx, rax
    rdx = v2829;

    // 0x140732fe8: imul rdx, rax
    rdx = v3000;

    // 0x140732ffb: mov r9, r8
    r9 = v2794;

    // 0x140733013: mov r13, rdx
    r13 = v3075;

    // 0x140733028: add r13, r12
    r13 = v3099;

    // 0x140733032: mov r15, rbx
    r15 = v3111;

    // 0x140733039: add r15, r13
    r15 = v3103;

    // 0x140733049: add rax, rax
    rax = v3134;

    // 0x140733056: add rcx, r15
    rcx = v3149;

    // 0x140733059: mov rdi, rcx
    rdi = v3151;

    // 0x14073305c: sub rcx, rax
    rcx = v3151;

    // 0x1407330a4: mov r14, r11
    r14 = v3219;

    // 0x1407330ab: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x14073314a: mov r12, qword ptr [rbp - 0x40]
    r12 = v2794;

    // 0x14073314e: mov rdx, r12
    rdx = v3492;

    // 0x140733151: xor rdx, rax
    rdx = v3490;

    // 0x140733158: mov rcx, rdx
    rcx = v3503;

    // 0x14073315f: mov rdi, rdx
    rdi = v3503;

    // 0x140733176: mov r8, r12
    r8 = v3492;

    // 0x140733179: xor r8, rsi
    r8 = v3539;

    // 0x140733180: mov rcx, r8
    rcx = v3550;

    // 0x140733187: mov rdx, r8
    rdx = v3550;

    // 0x1407331a9: mov rsi, r12
    rsi = v3492;

    // 0x1407331ac: xor rsi, rax
    rsi = v3601;

    // 0x1407331b3: mov rcx, rsi
    rcx = v3612;

    // 0x1407331ba: mov r9, rsi
    r9 = v3612;

    // 0x1407331f2: mov rdi, r12
    rdi = v3492;

    // 0x1407331f5: xor rdi, rax
    rdi = v3678;

    // 0x1407331fc: mov rcx, rdi
    rcx = v3689;

    // 0x140733203: mov r9, rdi
    r9 = v3689;

    // 0x140733236: mov rdi, r12
    rdi = v3492;

    // 0x140733239: xor rdi, rsi
    rdi = v3761;

    // 0x140733240: mov rcx, rdi
    rcx = v3772;

    // 0x140733247: mov r9, rdi
    r9 = v3772;

    // 0x140733280: mov r9, qword ptr [rbp - 0x18]
    r9 = v2796;

    // 0x1407332a9: mov rsi, r12
    rsi = v3492;

    // 0x1407332ac: xor rsi, rax
    rsi = v3884;

    // 0x1407332b3: mov rcx, rsi
    rcx = v3895;

    // 0x1407332ba: mov rdx, rsi
    rdx = v3895;

    // 0x1407332d5: mov rsi, r12
    rsi = v3492;

    // 0x1407332d8: xor rsi, rax
    rsi = v3935;

    // 0x1407332df: mov rcx, rsi
    rcx = v3946;

    // 0x1407332e6: mov r8, rsi
    r8 = v3946;

    // 0x140733317: sub r14, r11
    r14 = v4029;

    // 0x140733321: imul r14, rax
    r14 = v4039;

    // 0x14073334c: mov rsi, r12
    rsi = v3492;

    // 0x14073334f: xor rsi, rax
    rsi = v4086;

    // 0x140733356: mov rcx, rsi
    rcx = v4097;

    // 0x14073335d: mov r8, rsi
    r8 = v4097;

    // 0x140733396: mov rsi, r12
    rsi = v3492;

    // 0x140733399: xor rsi, rax
    rsi = v4172;

    // 0x1407333a0: mov rcx, rsi
    rcx = v4183;

    // 0x1407333a7: mov r8, rsi
    r8 = v4183;

    // 0x1407333b1: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x1407333b8: mov r15, qword ptr [rcx]
    r15 = v2710;

    // 0x1407333c2: mov rdi, qword ptr [rcx + 8]
    rdi = v2048;

    // 0x1407333ca: mov rdi, qword ptr [rcx + 0x30]
    rdi = v2050;

    // 0x1407333d5: mov rdi, qword ptr [rcx + 0xc0]
    rdi = v2390;

    // 0x1407333e3: mov rdi, qword ptr [rcx + 0xe8]
    rdi = v2051;

    // 0x1407333ee: mov rdi, qword ptr [rcx + 0x100]
    rdi = v2055;

    // 0x1407333fc: mov rdi, qword ptr [rcx + 0x150]
    rdi = v2403;

    // 0x14073340a: mov rdi, qword ptr [rcx + 0x158]
    rdi = v2059;

    // 0x140733418: mov rcx, qword ptr [rcx + 0x170]
    rcx = v2049;

    // 0x140733430: mov rdi, qword ptr [rbp - 0x60]
    rdi = v3191;

    // 0x140733434: mov r10, qword ptr [rbp - 0x10]
    r10 = v2951;

    // 0x14073346f: mov r8, rdi
    r8 = v4403;

    // 0x140733472: xor r8, rax
    r8 = v4405;

    // 0x140733479: mov rcx, r8
    rcx = v4416;

    // 0x140733480: mov rsi, r8
    rsi = v4416;

    // 0x140733497: mov r10, rdi
    r10 = v4403;

    // 0x14073349a: xor r10, r9
    r10 = v4452;

    // 0x1407334a1: mov rcx, r10
    rcx = v4463;

    // 0x1407334a8: mov r8, r10
    r8 = v4463;

    // 0x1407334ca: mov r9, rdi
    r9 = v4403;

    // 0x1407334cd: xor r9, rax
    r9 = v4514;

    // 0x1407334d4: mov rcx, r9
    rcx = v4525;

    // 0x1407334db: mov r10, r9
    r10 = v4525;

    // 0x140733512: or r8, rcx
    r8 = v4556;

    // 0x140733522: mov r8, rdi
    r8 = v4403;

    // 0x14073352c: xor r8, rdx
    r8 = v4615;

    // 0x140733533: mov rcx, r8
    rcx = v4637;

    // 0x14073353a: mov r9, r8
    r9 = v4637;

    // 0x140733572: xor rdi, rax
    rdi = v4712;

    // 0x140733579: mov rcx, rdi
    rcx = v4721;

    // 0x140733580: mov r8, rdi
    r8 = v4721;

    // 0x14073359b: lea rax, [r11 + r15]
    rax = v4214;

    // 0x1407335a6: add r11, r14
    r11 = v4047;

    // 0x1407335a9: mov rax, r8
    rax = v4761;

    // 0x1407335b9: mov r9, qword ptr [rbp - 0x98]
    r9 = v4305;

    // 0x1407335c0: mov rsi, r9
    rsi = v4812;

    // 0x1407335c3: xor rsi, rdx
    rsi = t1;

    // 0x1407335c6: imul rsi, rdx
    rsi = t2;

    // 0x1407335ca: mov rcx, rsi
    rcx = v4823;

    // 0x1407335cd: shr rcx, 0x3c
    rcx = t3;

    // 0x1407335d1: mov r8, rsi
    r8 = v4823;

    // 0x1407335d4: shr r8, 0x20
    r8 = t4;

    // 0x1407335d8: shr r8, cl
    r8 = t5;

    // 0x1407335e8: xor r8, rsi
    r8 = t6;

    // 0x1407335eb: imul r8, rdx
    r8 = t7;

    // 0x1407335f9: mov rdx, r9
    rdx = v4812;

    // 0x1407335fc: xor rdx, rax
    rdx = t8;

    // 0x1407335ff: imul rdx, rax
    rdx = t9;

    // 0x140733603: mov rcx, rdx
    rcx = v4884;

    // 0x140733606: shr rcx, 0x3c
    rcx = t10;

    // 0x14073360a: mov rsi, rdx
    rsi = v4884;

    // 0x14073360d: shr rsi, 0x20
    rsi = t11;

    // 0x140733611: shr rsi, cl
    rsi = t12;

    // 0x140733614: xor rsi, rdx
    rsi = t13;

    // 0x140733617: imul rsi, rax
    rsi = t14;

    // 0x140733625: imul r15, r10
    r15 = v4854;

    // 0x140733650: xor rsi, r8
    rsi = t15;

    // 0x14073365f: xor rcx, rsi
    rcx = t16;

    // 0x140733669: sete al
    rax = t17;

    // 0x14073366c: mov ebx, eax
    rbx = t18;

    // 0x14073367b: mov rdx, r9
    rdx = v4812;

    // 0x14073367e: mov r10, r9
    r10 = v4812;

    // 0x140733681: xor rdx, rax
    rdx = t19;

    // 0x140733684: imul rdx, rax
    rdx = t20;

    // 0x140733688: mov rcx, rdx
    rcx = v5067;

    // 0x14073368b: shr rcx, 0x3c
    rcx = t21;

    // 0x14073368f: mov rsi, rdx
    rsi = v5067;

    // 0x140733692: shr rsi, 0x20
    rsi = t22;

    // 0x140733696: shr rsi, cl
    rsi = t23;

    // 0x140733699: xor rsi, rdx
    rsi = t24;

    // 0x14073369c: imul rsi, rax
    rsi = t25;

    // 0x1407336a0: mov edx, ebx
    rdx = t18;

    // 0x1407336a4: xor rsi, r8
    rsi = t26;

    // 0x1407336b3: xor rcx, rsi
    rcx = t27;

    // 0x1407336bd: sete al
    rax = t28;

    // 0x1407336c0: mov ebx, eax
    rbx = t29;

    // 0x1407336cf: mov rsi, r9
    rsi = v4812;

    // 0x1407336d2: xor rsi, rax
    rsi = t30;

    // 0x1407336d5: imul rsi, rax
    rsi = t31;

    // 0x1407336d9: mov rcx, rsi
    rcx = v5173;

    // 0x1407336dc: shr rcx, 0x3c
    rcx = t32;

    // 0x1407336e0: mov r9, rsi
    r9 = v5173;

    // 0x1407336e3: shr r9, 0x20
    r9 = t33;

    // 0x1407336e7: shr r9, cl
    r9 = t34;

    // 0x1407336f4: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3472;

    // 0x1407336fb: mov r13, qword ptr [rbp - 0x30]
    r13 = v3020;

    // 0x140733703: xor r9, rsi
    r9 = t35;

    // 0x140733706: imul r9, rax
    r9 = t36;

    // 0x14073370a: xor r9, r8
    r9 = t37;

    // 0x140733717: xor rax, r9
    rax = t38;

    // 0x140733726: sete cl
    rcx = t39;

    // 0x14073372c: mov eax, ebx
    rax = t29;

    // 0x14073372e: and eax, ecx
    rax = t40;

    // 0x140733732: mov rsi, rax
    rsi = v5278;

    // 0x140733743: xor r10, rax
    r10 = t41;

    // 0x140733746: imul r10, rax
    r10 = t42;

    // 0x14073374a: mov rcx, r10
    rcx = v5307;

    // 0x14073374d: shr rcx, 0x3c
    rcx = t43;

    // 0x140733751: mov rdi, r10
    rdi = v5307;

    // 0x140733754: shr rdi, 0x20
    rdi = t44;

    // 0x140733758: shr rdi, cl
    rdi = t45;

    // 0x14073375b: xor rdi, r10
    rdi = t46;

    // 0x14073375e: imul rdi, rax
    rdi = t47;

    // 0x140733762: xor rdi, r8
    rdi = t48;

    // 0x14073376c: mov rax, rdi
    rax = v5347;

    // 0x14073376f: mov rdi, r11
    rdi = v4986;

    // 0x140733779: sub rax, r11
    rax = t49;

    // 0x14073377c: sub rax, r15
    rax = v5380;

    // 0x140733789: add r11, rax
    r11 = t50;

    // 0x140733796: mov rdx, r12
    rdx = v3492;

    // 0x140733799: xor rdx, rax
    rdx = v5406;

    // 0x1407337a0: mov rcx, rdx
    rcx = v5417;

    // 0x1407337a7: mov r8, rdx
    r8 = v5417;

    // 0x1407337c6: sub r9, rbx
    r9 = v5454;

    // 0x1407337da: mov r13, r12
    r13 = v3492;

    // 0x1407337dd: mov rsi, r12
    rsi = v3492;

    // 0x1407337e0: xor r13, rax
    r13 = v5481;

    // 0x1407337e7: mov rcx, r13
    rcx = v5494;

    // 0x1407337ee: mov rdx, r13
    rdx = v5494;

    // 0x1407337ff: mov rax, qword ptr [rbp - 0x18]
    rax = v2796;

    // 0x140733843: mov rax, r12
    rax = v3492;

    // 0x140733846: xor rax, rdi
    rax = v5603;

    // 0x14073384d: mov rcx, rax
    rcx = v5614;

    // 0x140733854: mov r8, rax
    r8 = v5614;

    // 0x140733887: xor r12, r10
    r12 = v5687;

    // 0x14073388e: mov rcx, r12
    rcx = v5696;

    // 0x140733895: mov r8, r12
    r8 = v5696;

    // 0x1407338c0: mov r10, rcx
    r10 = v5757;

    // 0x1407338cd: xor rsi, rax
    rsi = v5766;

    // 0x1407338d4: mov rcx, rsi
    rcx = v5775;

    // 0x1407338db: mov r8, rsi
    r8 = v5775;

    // 0x1407338f9: sub r8, r15
    r8 = v5829;

    // 0x1407338fc: sub r8, r11
    r8 = v5837;

    // 0x1407338ff: sub r8, r9
    r8 = v5845;

    // 0x14073391a: add r14, rbx
    r14 = v5879;

    // 0x14073391d: add r14, r9
    r14 = v5887;

    // 0x140733931: mov rbx, r10
    rbx = v5804;

    // 0x140733934: add rcx, rax
    rcx = v5905;

    // 0x140733949: mov r9, qword ptr [rbp - 0x48]
    r9 = v4227;

    // 0x14073394d: imul r8, r9
    r8 = t51;

    // 0x140733951: mov r11, qword ptr [rbp - 0x10]
    r11 = v4931;

    // 0x140733955: mov rax, r11
    rax = v5948;

    // 0x140733958: mov r10, qword ptr [rbp - 0x50]
    r10 = v4011;

    // 0x14073395f: mov rdx, rax
    rdx = v5954;

    // 0x140733962: imul rdx, r9
    rdx = v5942;

    // 0x140733970: mov rcx, rdx
    rcx = v5963;

    // 0x140733973: imul rcx, rsi
    rcx = t52;

    // 0x140733977: add rcx, r8
    rcx = t53;

    // 0x140733988: imul rdx, rdi
    rdx = t54;

    // 0x140733990: imul rdi, r9
    rdi = t55;

    // 0x14073399b: add r8, rdi
    r8 = t56;

    // 0x1407339a8: add rdi, r8
    rdi = t57;

    // 0x1407339ab: mov r8, r9
    r8 = v5942;

    // 0x1407339ae: imul r8, rsi
    r8 = t58;

    // 0x1407339b2: add rdi, rdx
    rdi = t59;

    // 0x1407339b5: add r8, rdx
    r8 = t60;

    // 0x1407339b8: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5278;

    // 0x1407339bc: or rdx, qword ptr [rbp - 0xa0]
    rdx = v4968;

    // 0x1407339c7: add rcx, rdi
    rcx = v5975;

    // 0x1407339ca: sub r8, rdi
    r8 = v6042;

    // 0x1407339cd: mov rsi, rbx
    rsi = v5917;

    // 0x1407339d0: mov r12, rbx
    r12 = v5917;

    // 0x1407339d3: mov r9, qword ptr [rbp - 0x90]
    r9 = v5560;

    // 0x1407339da: or rsi, r9
    rsi = v6083;

    // 0x1407339e1: mov rbx, rsi
    rbx = v6085;

    // 0x1407339e4: add r8, rcx
    r8 = v6063;

    // 0x1407339eb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v4240;

    // 0x1407339f2: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4292;

    // 0x1407339f9: sub rdi, rsi
    rdi = t61;

    // 0x1407339fc: mov rcx, r11
    rcx = v5948;

    // 0x1407339ff: imul rdi, r11
    rdi = v6121;

    // 0x140733a03: mov r11, qword ptr [rbp - 0x60]
    r11 = v3191;

    // 0x140733a07: mov r14, r11
    r14 = v6135;

    // 0x140733a0a: sub r14, rsi
    r14 = t62;

    // 0x140733a0d: sub r14, rdi
    r14 = t63;

    // 0x140733a14: add r14, rdi
    r14 = v6131;

    // 0x140733a17: add rsi, r14
    rsi = t64;

    // 0x140733a1a: neg r14
    r14 = t65;

    // 0x140733a21: mov r15, rbx
    r15 = v6096;

    // 0x140733a28: add r14, rsi
    r14 = v6167;

    // 0x140733a39: mov r13, qword ptr [rbp - 0x68]
    r13 = v2792;

    // 0x140733a41: mov r8, rdx
    r8 = v6052;

    // 0x140733a44: or r8, r10
    r8 = v5952;

    // 0x140733a47: or r8, rcx
    r8 = v6220;

    // 0x140733a4a: imul r8, r13
    r8 = v6212;

    // 0x140733a58: mov rcx, r8
    rcx = v6234;

    // 0x140733a82: mov rbx, r9
    rbx = v6083;

    // 0x140733a85: add rcx, rsi
    rcx = v6246;

    // 0x140733a88: mov rdi, r13
    rdi = v6276;

    // 0x140733a8b: sub rdi, rsi
    rdi = v6298;

    // 0x140733a92: mov r9, r12
    r9 = v6081;

    // 0x140733a9c: add rdi, rcx
    rdi = v6290;

    // 0x140733ab1: mov r13, qword ptr [rbp - 0x58]
    r13 = v4266;

    // 0x140733ab5: imul rdi, r13
    rdi = t66;

    // 0x140733ab9: imul rax, r13
    rax = v6348;

    // 0x140733ac7: mov rcx, rax
    rcx = v6354;

    // 0x140733aca: imul rcx, r8
    rcx = t67;

    // 0x140733ace: add rcx, rdi
    rcx = t68;

    // 0x140733ad1: imul rax, rsi
    rax = t69;

    // 0x140733ad9: mov rdi, r13
    rdi = v6348;

    // 0x140733adc: imul rsi, r13
    rsi = t70;

    // 0x140733ae0: imul rdi, r8
    rdi = t71;

    // 0x140733ae4: add rsi, r11
    rsi = t72;

    // 0x140733ae7: add rsi, rax
    rsi = t73;

    // 0x140733aea: add rdi, rax
    rdi = t74;

    // 0x140733af1: add rcx, rsi
    rcx = v6366;

    // 0x140733af4: sub rdi, rsi
    rdi = v6406;

    // 0x140733afb: add rdi, rcx
    rdi = v6418;

    // 0x140733b10: mov r10, qword ptr [rbp - 0x40]
    r10 = v2794;

    // 0x140733b18: mov cl, byte ptr [rbp - 2]
    rcx = t75;

    // 0x140733b1b: or cl, byte ptr [rbp - 1]
    rcx = t76;

    // 0x140733b24: mov r13, qword ptr [rbp - 0x10]
    r13 = v4931;

    // 0x140733b28: or rcx, r13
    rcx = v6485;

    // 0x140733b39: mov rsi, rcx
    rsi = v6494;

    // 0x140733b40: add rsi, rdi
    rsi = v6463;

    // 0x140733b4f: add rax, qword ptr [rbp - 0xb8]
    rax = v3472;

    // 0x140733b68: add rax, rcx
    rax = v6524;

    // 0x140733b6f: sub rcx, rax
    rcx = v6514;

    // 0x140733b72: add rdi, rcx
    rdi = v6554;

    // 0x140733b75: add r10, rcx
    r10 = v6554;

    // 0x140733b78: mov rcx, r10
    rcx = v6570;

    // 0x140733b7b: add rax, rsi
    rax = v6506;

    // 0x140733b82: mov r12, rbx
    r12 = v6288;

    // 0x140733b85: sub rcx, rdi
    rcx = v6578;

    // 0x140733b88: add rax, rdi
    rax = v6588;

    // 0x140733b8f: add rax, rcx
    rax = v6610;

    // 0x140733ba0: mov r9, qword ptr [rbp - 0x110]
    r9 = v4279;

    // 0x140733ba7: imul rsi, r9
    rsi = t77;

    // 0x140733bab: mov r15, qword ptr [rbp - 0x50]
    r15 = v4011;

    // 0x140733baf: imul r15, r9
    r15 = v6626;

    // 0x140733bbd: mov r11, r15
    r11 = v6634;

    // 0x140733bc0: imul r11, rdi
    r11 = t78;

    // 0x140733bc4: add r11, rsi
    r11 = t79;

    // 0x140733bc7: imul r15, rcx
    r15 = t80;

    // 0x140733bd5: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4403;

    // 0x140733bdc: mov r8, rbx
    r8 = v6660;

    // 0x140733bdf: xor r8, rsi
    r8 = v6658;

    // 0x140733be6: mov rcx, r8
    rcx = v6671;

    // 0x140733bed: mov r10, r8
    r10 = v6671;

    // 0x140733c08: xor rbx, r8
    rbx = v6711;

    // 0x140733c0f: mov rcx, rbx
    rcx = v6720;

    // 0x140733c16: mov rsi, rbx
    rsi = v6720;

    // 0x140733c27: mov rcx, r10
    rcx = v6707;

    // 0x140733c3e: imul rcx, r9
    rcx = t81;

    // 0x140733c42: add rcx, r15
    rcx = t82;

    // 0x140733c4f: add rbx, rcx
    rbx = t83;

    // 0x140733c52: add rbx, r8
    rbx = t84;

    // 0x140733c55: imul rbx, r13
    rbx = v6802;

    // 0x140733c59: add r11, rbx
    r11 = t85;

    // 0x140733c5c: sub r15, rbx
    r15 = t86;

    // 0x140733c5f: imul rdi, r9
    rdi = t87;

    // 0x140733c6d: imul rcx, r9
    rcx = t88;

    // 0x140733c71: add rdi, r15
    rdi = t89;

    // 0x140733c74: add rcx, r15
    rcx = t90;

    // 0x140733c7b: add r11, rdx
    r11 = v6814;

    // 0x140733c7e: sub rcx, rdx
    rcx = v6848;

    // 0x140733c81: sub rdi, rdx
    rdi = v6840;

    // 0x140733c88: add r11, rcx
    r11 = v6860;

    // 0x140733c8b: sub rdi, rcx
    rdi = v6876;

    // 0x140733c8e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v6081;

    // 0x140733c99: add rdi, r11
    rdi = v6888;

    // 0x140733c9f: mov r9b, byte ptr [rbp - 1]
    r9 = t91;

    // 0x140733cac: or rcx, r12
    rcx = v6931;

    // 0x140733cb9: imul rdx, rcx
    rdx = v6945;

    // 0x140733cca: imul rcx, qword ptr [rbp - 0x98]
    rcx = v4305;

    // 0x140733cd2: mov r8, qword ptr [rbp - 0x120]
    r8 = v4318;

    // 0x140733cd9: sub r8, qword ptr [rbp - 0x130]
    r8 = t92;

    // 0x140733cea: add rdx, r8
    rdx = t93;

    // 0x140733ced: mov r8, qword ptr [rbp - 0xe8]
    r8 = v5239;

    // 0x140733cf4: or r8, qword ptr [rbp - 0xf0]
    r8 = t94;

    // 0x140733cfb: mov bl, byte ptr [rbp - 4]
    rbx = t95;

    // 0x140733cfe: or r9b, bl
    r9 = t96;

    // 0x140733d01: or r8, qword ptr [rbp - 0x108]
    r8 = t97;

    // 0x140733d08: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2673;

    // 0x140733d0f: mov r13, qword ptr [rbp - 0x38]
    r13 = v5919;

    // 0x140733d16: mov r8, qword ptr [rbp - 0x48]
    r8 = v6098;

    // 0x140733d22: mov r8, qword ptr [rbp - 0x68]
    r8 = v6325;

    // 0x140733d2d: mov r8, qword ptr [rbp - 0x58]
    r8 = v6438;

    // 0x140733d4d: setne al
    rax = t98;

    // 0x140733d50: or al, bl
    rax = t99;

    // 0x140733d52: and al, r9b
    rax = t100;

    // 0x140733d55: movzx eax, al
    rax = t101;

    // 0x140733d58: or rax, qword ptr [rbp - 0x18]
    rax = v7126;

    // 0x140733d5c: imul rax, rdx
    rax = t102;

    // 0x140733d60: add rax, qword ptr [rbp - 0x60]
    rax = t103;

    // 0x140733d89: mov eax, dword ptr [rbp - 0x6c]
    rax = t104;

    // 0x140733d8f: mov r10d, dword ptr [rbp - 0x74]
    r10 = t105;

    // 0x140733d93: and r10d, dword ptr [rbp - 0x70]
    r10 = t106;

    // 0x140733da4: mov r15, qword ptr [rbp - 0x118]
    r15 = v4214;

    // 0x140733dae: add rax, qword ptr [rbp - 0x100]
    rax = t107;

    // 0x140733dca: mov r8, qword ptr [rbp - 0x50]
    r8 = v4011;

    // 0x140733de8: mov edi, eax
    rdi = t108;

    // 0x140733dea: sub edi, ebx
    rdi = t109;

    // 0x140733dec: add edi, edx
    rdi = t110;

    // 0x140733e39: shr rax, 0x20
    rax = t111;

    // 0x140733e3d: sub eax, esi
    rax = t112;

    // 0x140733e3f: add eax, edx
    rax = t113;

    // 0x140733e60: mov r10, qword ptr [rbp - 0xc0]
    r10 = v4253;

    // 0x140733efc: mov rcx, r8
    rcx = v7259;

    // 0x140733eff: imul rax, r8
    rax = v7688;

    // 0x140733f0d: imul r8, rcx
    r8 = v7696;

    // 0x140733f1e: imul rcx, qword ptr [rbp - 0x10]
    rcx = v7704;

    // 0x140733f3b: sub r8, rdx
    r8 = v7716;

    // 0x140733f50: sub r8, rsi
    r8 = v7738;

    // 0x140733f68: sub r8, rdi
    r8 = v7760;

    // 0x140733f6b: mov r9, r8
    r9 = v7782;

    // 0x140733f85: add rax, rdx
    rax = v7814;

    // 0x140733f88: add rax, rsi
    rax = v7822;

    // 0x140733f8b: add rax, rdi
    rax = v7830;

    // 0x140733f8e: add rax, r8
    rax = v7838;

    // 0x140733fa1: mov r12, r11
    r12 = v7010;

    // 0x140733fab: pop rbp
    rbp = v2057;

    // 0x141224b77: mov rax, qword ptr [r12]
    rax = v7012;

    // 0x1427ac4eb: mov rbp, rsp
    rbp = v7991;

    // 0x1427ac4f5: mov r10, qword ptr [r12 + 0x1a8]
    r10 = v7952;

    // 0x1427ac520: mov rdi, rcx
    rdi = v8046;

    // 0x1427ac523: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1427ac57b: mov r9, rdi
    r9 = v8048;

    // 0x1427ac5a5: mov r11, rdx
    r11 = v8179;

    // 0x1427ac5af: mov rax, qword ptr [r12 + 0xa8]
    rax = v7049;

    // 0x1427ac5e2: mov rdi, qword ptr [r12]
    rdi = v7931;

    // 0x1427ac5ed: mov rdi, qword ptr [r12 + 8]
    rdi = v7025;

    // 0x1427ac5f6: mov rdi, qword ptr [r12 + 0x30]
    rdi = v6200;

    // 0x1427ac60b: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1427ac617: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1427ac623: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v7062;

    // 0x1427ac632: mov r13, qword ptr [r12 + 0xf0]
    r13 = v6614;

    // 0x1427ac63a: mov rdi, qword ptr [r12 + 0x100]
    rdi = v6910;

    // 0x1427ac649: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1427ac658: mov rdi, qword ptr [r12 + 0x158]
    rdi = v6961;

    // 0x1427ac667: mov rdi, qword ptr [r12 + 0x170]
    rdi = v7139;

    // 0x1427ac6a7: add r8, rdx
    r8 = v8063;

    // 0x1427ac6bd: mov rdi, rsi
    rdi = v8475;

    // 0x1427ac6d4: sub rcx, rdx
    rcx = v8499;

    // 0x1427ac6f4: sub rcx, rdx
    rcx = v8534;

    // 0x1427ac6fb: add r8, rsi
    r8 = v8450;

    // 0x1427ac702: sub rcx, rsi
    rcx = v8542;

    // 0x1427ac712: mov rdi, rax
    rdi = v8583;

    // 0x1427ac715: mov rcx, r13
    rcx = v8344;

    // 0x1427ac726: mov rax, rcx
    rax = v8595;

    // 0x1427ac72c: mov rsi, rax
    rsi = v8606;

    // 0x1427ac758: add rax, rsi
    rax = v8611;

    // 0x1427ac788: mov r8, rax
    r8 = v8648;

    // 0x1427ac78f: mov rdi, rax
    rdi = v8648;

    // 0x1427ac7d4: mov r11, rax
    r11 = v8648;

    // 0x1427ac83c: mov r9, rax
    r9 = v9028;

    // 0x1427ac83f: mov rcx, r13
    rcx = v8344;

    // 0x1427ac850: mov rax, rcx
    rax = v9039;

    // 0x1427ac856: mov rsi, rax
    rsi = v9050;

    // 0x1427ac859: mov rdi, rdx
    rdi = v9051;

    // 0x1427ac87e: add rax, rsi
    rax = v9055;

    // 0x1427ac88d: add rcx, rax
    rcx = v9103;

    // 0x1427ac89d: add rdi, rdi
    rdi = v9115;

    // 0x1427ac8a0: mov rsi, rcx
    rsi = v9105;

    // 0x1427ac8a3: sub rcx, rdi
    rcx = v9105;

    // 0x1427ac8a6: mov rdi, rax
    rdi = v9087;

    // 0x1427ac8bc: mov rdi, rax
    rdi = v9087;

    // 0x1427ac8f0: mov rax, rdx
    rax = v9249;

    // 0x1427ac90c: mov r15, qword ptr [rbp - 0x10]
    r15 = v8013;

    // 0x1427ac91a: sub rcx, rax
    rcx = v9311;

    // 0x1427ac92a: add rax, r9
    rax = v9035;

    // 0x1427ac937: mov rdi, r13
    rdi = v8344;

    // 0x1427ac93a: xor rdi, rdx
    rdi = v9345;

    // 0x1427ac941: mov rcx, rdi
    rcx = v9356;

    // 0x1427ac948: mov rsi, rdi
    rsi = v9356;

    // 0x1427ac94f: shr rsi, cl
    rsi = v9371;

    // 0x1427ac957: add r8, rax
    r8 = v9337;

    // 0x1427ac96f: mov rdi, r13
    rdi = v8344;

    // 0x1427ac972: xor rdi, rdx
    rdi = v9419;

    // 0x1427ac979: mov rcx, rdi
    rcx = v9430;

    // 0x1427ac980: mov rax, rdi
    rax = v9430;

    // 0x1427ac987: shr rax, cl
    rax = v9445;

    // 0x1427ac9c0: mov rdi, r13
    rdi = v8344;

    // 0x1427ac9c3: xor rdi, rsi
    rdi = v9522;

    // 0x1427ac9ca: mov rcx, rdi
    rcx = v9533;

    // 0x1427ac9d1: mov r8, rdi
    r8 = v9533;

    // 0x1427ac9fc: mov r8, r13
    r8 = v8344;

    // 0x1427ac9ff: xor r8, rdi
    r8 = v9589;

    // 0x1427aca06: mov rcx, r8
    rcx = v9600;

    // 0x1427aca0d: mov r9, r8
    r9 = v9600;

    // 0x1427aca53: mov rsi, r13
    rsi = v8344;

    // 0x1427aca56: xor rsi, rax
    rsi = v9699;

    // 0x1427aca5d: mov rcx, rsi
    rcx = v9710;

    // 0x1427aca64: mov rdx, rsi
    rdx = v9710;

    // 0x1427aca7f: mov rdi, r13
    rdi = v8344;

    // 0x1427aca82: xor rdi, rsi
    rdi = v9750;

    // 0x1427aca89: mov rcx, rdi
    rcx = v9761;

    // 0x1427aca90: mov rax, rdi
    rax = v9761;

    // 0x1427acaba: mov rdi, rsi
    rdi = v9810;

    // 0x1427acac8: mov r9, qword ptr [rbp - 0xd0]
    r9 = v8179;

    // 0x1427acaf6: add r11, rdi
    r11 = v9869;

    // 0x1427acb36: mov rsi, r13
    rsi = v8344;

    // 0x1427acb39: xor rsi, rax
    rsi = v9942;

    // 0x1427acb40: mov rcx, rsi
    rcx = v9953;

    // 0x1427acb47: mov r8, rsi
    r8 = v9953;

    // 0x1427acb85: mov r8, r13
    r8 = v8344;

    // 0x1427acb8f: xor r8, rsi
    r8 = v10037;

    // 0x1427acb96: mov rcx, r8
    rcx = v10059;

    // 0x1427acb9d: mov r10, r8
    r10 = v10059;

    // 0x1427acbd7: xor r13, rsi
    r13 = v10134;

    // 0x1427acbde: mov rcx, r13
    rcx = v10143;

    // 0x1427acbe5: mov r10, r13
    r10 = v10143;

    // 0x1427acbf6: mov r14, rcx
    r14 = v10181;

    // 0x1427acc0e: mov r9, qword ptr [rbp - 0x30]
    r9 = v8292;

    // 0x1427acc12: mov r8, r9
    r8 = v10214;

    // 0x1427acc1c: mov rcx, r8
    rcx = v10225;

    // 0x1427acc23: mov rsi, r8
    rsi = v10225;

    // 0x1427acc48: mov rdx, r9
    rdx = v10214;

    // 0x1427acc52: mov rcx, rdx
    rcx = v10294;

    // 0x1427acc59: mov rbx, rdx
    rbx = v10294;

    // 0x1427acc6a: sub rdi, r11
    rdi = v9865;

    // 0x1427acc7a: add r13, rdi
    r13 = v10344;

    // 0x1427acc81: mov rcx, r15
    rcx = v9294;

    // 0x1427acc8b: mov r8, qword ptr [rbp - 0x80]
    r8 = v8475;

    // 0x1427acc94: sub rdi, r13
    rdi = v10334;

    // 0x1427acca1: add rcx, rdi
    rcx = v10398;

    // 0x1427accb2: mov r10, rcx
    r10 = v10421;

    // 0x1427accdd: mov rdx, r9
    rdx = v10214;

    // 0x1427acce7: mov rcx, rdx
    rcx = v10473;

    // 0x1427accee: mov rbx, rdx
    rbx = v10473;

    // 0x1427acd27: mov rdx, r9
    rdx = v10214;

    // 0x1427acd31: mov rcx, rdx
    rcx = v10559;

    // 0x1427acd38: mov rbx, rdx
    rbx = v10559;

    // 0x1427acd70: mov r14, rcx
    r14 = v10636;

    // 0x1427acd7d: mov rbx, r9
    rbx = v10214;

    // 0x1427acd87: mov rcx, rbx
    rcx = v10656;

    // 0x1427acd8e: mov r8, rbx
    r8 = v10656;

    // 0x1427acdb6: lea rax, [rdi + r8]
    rax = v10716;

    // 0x1427acdc1: sub rax, r10
    rax = v10734;

    // 0x1427acde0: mov rbx, rdi
    rbx = v10390;

    // 0x1427acde3: sub rbx, rax
    rbx = v10782;

    // 0x1427acdf0: mov r10, qword ptr [rbp - 0x28]
    r10 = v8420;

    // 0x1427acdf4: mov r15, r10
    r15 = v10794;

    // 0x1427acdf7: xor r15, r14
    r15 = v10792;

    // 0x1427acdfe: mov rcx, r15
    rcx = v10805;

    // 0x1427ace05: mov rax, r15
    rax = v10805;

    // 0x1427ace19: add r8, rbx
    r8 = v10834;

    // 0x1427ace2d: mov r14, r10
    r14 = v10794;

    // 0x1427ace30: xor r14, rbx
    r14 = v10855;

    // 0x1427ace37: mov rcx, r14
    rcx = v10866;

    // 0x1427ace3e: mov r15, r14
    r15 = v10866;

    // 0x1427ace4f: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8048;

    // 0x1427ace88: mov r14, r10
    r14 = v10794;

    // 0x1427ace8b: xor r14, rsi
    r14 = v10967;

    // 0x1427ace92: mov rcx, r14
    rcx = v10978;

    // 0x1427ace99: mov r15, r14
    r15 = v10978;

    // 0x1427aced3: mov r15, r10
    r15 = v10794;

    // 0x1427aced6: xor r15, r14
    r15 = v11060;

    // 0x1427acedd: mov rcx, r15
    rcx = v11071;

    // 0x1427aceeb: mov r12, r15
    r12 = v11071;

    // 0x1427acef5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v8554;

    // 0x1427acef9: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8617;

    // 0x1427acefd: mov r11, qword ptr [rbp - 0x50]
    r11 = v9389;

    // 0x1427acf30: mov r14, rcx
    r14 = v11176;

    // 0x1427acf3d: mov rbx, r10
    rbx = v10794;

    // 0x1427acf40: xor rbx, r11
    rbx = v11185;

    // 0x1427acf47: mov rcx, rbx
    rcx = v11196;

    // 0x1427acf4e: mov rdx, rbx
    rdx = v11196;

    // 0x1427acf66: add rdi, rdx
    rdi = v11236;

    // 0x1427acf69: sub rdi, qword ptr [rbp - 0xe8]
    rdi = v11254;

    // 0x1427acf70: sub rdi, r9
    rdi = v11262;

    // 0x1427acf73: sub rdi, r8
    rdi = v11270;

    // 0x1427acf83: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9827;

    // 0x1427acf8a: add rcx, qword ptr [rbp - 0xe0]
    rcx = v8253;

    // 0x1427acf91: add rcx, qword ptr [rbp - 0xf8]
    rcx = v11298;

    // 0x1427acf98: add rcx, r13
    rcx = v11306;

    // 0x1427acf9b: add rcx, qword ptr [rbp - 0xf0]
    rcx = v11314;

    // 0x1427acfa2: add rcx, r8
    rcx = v11322;

    // 0x1427acfa5: mov rdx, rcx
    rdx = v11330;

    // 0x1427acfb9: add rcx, rax
    rcx = v11342;

    // 0x1427acfca: mov r8, qword ptr [rbp - 0x10]
    r8 = v8013;

    // 0x1427acfec: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8266;

    // 0x1427acff0: imul rsi, rcx
    rsi = t114;

    // 0x1427acff4: lea rdi, [rax + rcx]
    rdi = t115;

    // 0x1427acff8: mov cl, byte ptr [rbp - 0x60]
    rcx = t116;

    // 0x1427acffe: or cl, bl
    rcx = t117;

    // 0x1427ad010: mov r8, r10
    r8 = v10794;

    // 0x1427ad013: mov r15, r10
    r15 = v10794;

    // 0x1427ad019: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10181;

    // 0x1427ad01d: or rcx, r9
    rcx = v11425;

    // 0x1427ad020: imul rcx, rdi
    rcx = v11410;

    // 0x1427ad024: add r8, rax
    r8 = v11394;

    // 0x1427ad027: add rsi, rax
    rsi = t118;

    // 0x1427ad02a: mov r9, qword ptr [rbp - 0x30]
    r9 = v8292;

    // 0x1427ad031: sub rax, rcx
    rax = t119;

    // 0x1427ad034: sub rdi, rcx
    rdi = t120;

    // 0x1427ad037: sub r8, rcx
    r8 = t121;

    // 0x1427ad03a: sub rsi, rcx
    rsi = t122;

    // 0x1427ad03d: add rcx, rdx
    rcx = t123;

    // 0x1427ad048: sub rdi, rax
    rdi = v11503;

    // 0x1427ad04b: sub r8, rax
    r8 = v11511;

    // 0x1427ad04e: sub rsi, rax
    rsi = v11519;

    // 0x1427ad051: add rcx, rax
    rcx = v11527;

    // 0x1427ad05c: sub r8, rdi
    r8 = v11547;

    // 0x1427ad05f: sub rsi, rdi
    rsi = v11555;

    // 0x1427ad062: add rcx, rdi
    rcx = v11563;

    // 0x1427ad065: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10917;

    // 0x1427ad06d: sub rsi, r8
    rsi = v11583;

    // 0x1427ad070: add rcx, r8
    rcx = v11591;

    // 0x1427ad07d: add rax, rcx
    rax = t124;

    // 0x1427ad084: add rax, rsi
    rax = v11623;

    // 0x1427ad08e: mov rax, qword ptr [rbp - 0xd8]
    rax = v8279;

    // 0x1427ad095: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8372;

    // 0x1427ad09c: sub rax, rcx
    rax = t125;

    // 0x1427ad0a7: or r10, r14
    r10 = v11675;

    // 0x1427ad0aa: imul r10, rax
    r10 = v11665;

    // 0x1427ad0ae: add r10, rcx
    r10 = t126;

    // 0x1427ad0b1: mov rcx, r14
    rcx = v11183;

    // 0x1427ad0b8: or rcx, rdx
    rcx = v11599;

    // 0x1427ad0d1: add rdx, r9
    rdx = v11485;

    // 0x1427ad0e2: mov rax, qword ptr [rbp - 0x150]
    rax = v8305;

    // 0x1427ad0e9: imul r12, rax
    r12 = t127;

    // 0x1427ad0f1: add r12, rax
    r12 = v11763;

    // 0x1427ad0fe: mov rax, qword ptr [rbp - 0x158]
    rax = v8194;

    // 0x1427ad10d: add r11, rax
    r11 = v11783;

    // 0x1427ad110: mov rcx, r15
    rcx = v11447;

    // 0x1427ad115: mov r13, qword ptr [rbp - 0x18]
    r13 = v8318;

    // 0x1427ad119: or eax, r13d
    rax = t128;

    // 0x1427ad11c: lea r8d, [r15 + r13]
    r8 = t129;

    // 0x1427ad120: mov r9, r15
    r9 = v11447;

    // 0x1427ad123: mov ecx, r8d
    rcx = t129;

    // 0x1427ad12e: mov esi, r13d
    rsi = t130;

    // 0x1427ad131: and esi, edx
    rsi = t131;

    // 0x1427ad133: and ecx, edx
    rcx = t132;

    // 0x1427ad138: shr r13, 0x18
    r13 = t133;

    // 0x1427ad13c: mov r15d, r13d
    r15 = t134;

    // 0x1427ad13f: and r15d, edx
    r15 = t135;

    // 0x1427ad142: mov r14, r9
    r14 = v11818;

    // 0x1427ad145: mov rax, r9
    rax = v11818;

    // 0x1427ad14c: lea ebx, [r14 + r13]
    rbx = t136;

    // 0x1427ad150: or r13d, r14d
    r13 = t137;

    // 0x1427ad161: seta r9b
    r9 = t138;

    // 0x1427ad165: add ebx, edi
    rbx = t136;

    // 0x1427ad167: mov esi, ebx
    rsi = t136;

    // 0x1427ad169: and esi, edx
    rsi = t139;

    // 0x1427ad16e: sub ebx, r9d
    rbx = t140;

    // 0x1427ad171: and edx, ebx
    rdx = t141;

    // 0x1427ad173: shl rbx, 0x18
    rbx = t142;

    // 0x1427ad177: or r8, rbx
    r8 = v11975;

    // 0x1427ad17a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v8318;

    // 0x1427ad17e: shr rcx, 0x30
    rcx = t143;

    // 0x1427ad190: or ebx, ecx
    rbx = t144;

    // 0x1427ad1b5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v7872;

    // 0x1427ad1bc: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11354;

    // 0x1427ad1c3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11635;

    // 0x1427ad1cf: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11742;

    // 0x1427ad1e2: seta al
    rax = t145;

    // 0x1427ad1e5: add r13d, r9d
    r13 = t146;

    // 0x1427ad1e8: neg r13d
    r13 = t147;

    // 0x1427ad1f4: sete cl
    rcx = t148;

    // 0x1427ad1f7: and ecx, r9d
    rcx = t149;

    // 0x1427ad1fa: or ecx, eax
    rcx = t150;

    // 0x1427ad1fc: add ecx, ebx
    rcx = t151;

    // 0x1427ad1fe: mov rax, qword ptr [rbp - 0x28]
    rax = v12009;

    // 0x1427ad202: add eax, dword ptr [rbp - 0x18]
    rax = t152;

    // 0x1427ad205: add eax, r15d
    rax = t152;

    // 0x1427ad208: sub eax, ecx
    rax = t153;

    // 0x1427ad20a: mov rcx, rax
    rcx = v12262;

    // 0x1427ad217: and rax, r8
    rax = t154;

    // 0x1427ad21a: shl rcx, 0x30
    rcx = t155;

    // 0x1427ad21e: mov rdx, qword ptr [rbp - 0x160]
    rdx = v8331;

    // 0x1427ad225: sub rax, rdx
    rax = t156;

    // 0x1427ad228: add rax, rcx
    rax = t157;

    // 0x1427ad23a: imul rcx, rdx
    rcx = t158;

    // 0x1427ad23e: add rdx, rax
    rdx = v12288;

    // 0x1427ad241: sub rcx, rax
    rcx = v12312;

    // 0x1427ad244: mov rbx, qword ptr [rbp - 0x20]
    rbx = v11183;

    // 0x1427ad24c: add rcx, rdx
    rcx = v12316;

    // 0x1427ad260: mov rdi, qword ptr [rbp - 0x168]
    rdi = v8398;

    // 0x1427ad26b: mov r9, qword ptr [rbp - 0xc8]
    r9 = v9810;

    // 0x1427ad272: mov rcx, r9
    rcx = v12365;

    // 0x1427ad287: add rdx, rax
    rdx = v12361;

    // 0x1427ad2a6: add rax, rsi
    rax = v12389;

    // 0x1427ad2a9: mov r10, qword ptr [rbp - 0x120]
    r10 = v9035;

    // 0x1427ad2b3: mov r11, qword ptr [rbp - 0x110]
    r11 = v9879;

    // 0x1427ad2c8: mov rsi, qword ptr [rbp - 0x108]
    rsi = v8344;

    // 0x1427ad2d3: add rsi, rax
    rsi = v12399;

    // 0x1427ad2d6: sub rsi, r10
    rsi = v12431;

    // 0x1427ad2d9: mov rdi, rsi
    rdi = v12439;

    // 0x1427ad2dc: mov r13, qword ptr [rbp - 0x38]
    r13 = v10181;

    // 0x1427ad2e4: add rcx, rax
    rcx = v12399;

    // 0x1427ad2e7: sub rax, r10
    rax = v12399;

    // 0x1427ad2ea: sub rax, rdi
    rax = v12463;

    // 0x1427ad2f4: add rdx, r10
    rdx = v12379;

    // 0x1427ad2f7: mov r15, qword ptr [rbp - 0xc0]
    r15 = v10408;

    // 0x1427ad306: add rdx, r8
    rdx = v12487;

    // 0x1427ad309: sub rsi, r8
    rsi = v12439;

    // 0x1427ad30c: sub rcx, r10
    rcx = v12455;

    // 0x1427ad30f: sub rcx, rdi
    rcx = v12519;

    // 0x1427ad312: sub rcx, rax
    rcx = v12527;

    // 0x1427ad315: mov r12, qword ptr [rbp - 0xb8]
    r12 = v10687;

    // 0x1427ad320: add rdx, rsi
    rdx = v12503;

    // 0x1427ad323: sub rcx, rsi
    rcx = v12535;

    // 0x1427ad32b: add rcx, rdx
    rcx = v12549;

    // 0x1427ad343: mov r8, qword ptr [rbp - 0x170]
    r8 = v8346;

    // 0x1427ad34a: imul rdx, r8
    rdx = t159;

    // 0x1427ad367: mov rdi, qword ptr [rbp - 0x130]
    rdi = v9509;

    // 0x1427ad370: or rdi, rax
    rdi = v12604;

    // 0x1427ad373: mov rsi, rdi
    rsi = v12637;

    // 0x1427ad396: add rax, rdi
    rax = v12662;

    // 0x1427ad399: mov r9, r11
    r9 = v12417;

    // 0x1427ad3a4: sub rdi, rax
    rdi = v12658;

    // 0x1427ad3b1: add r10, rdi
    r10 = v12697;

    // 0x1427ad3b4: mov rax, r13
    rax = v12449;

    // 0x1427ad3bf: mov r13, r15
    r13 = v12495;

    // 0x1427ad3c2: or rax, r15
    rax = v12495;

    // 0x1427ad3c5: mov r11, r12
    r11 = v12543;

    // 0x1427ad3c8: mov r15, qword ptr [rbp - 0x60]
    r15 = v11425;

    // 0x1427ad3cc: or r15, r12
    r15 = v12735;

    // 0x1427ad3cf: or r15, rax
    r15 = v12737;

    // 0x1427ad3d2: or rax, r9
    rax = v12672;

    // 0x1427ad3d5: mov r9, rsi
    r9 = v12644;

    // 0x1427ad3d8: or r9, rax
    r9 = v12758;

    // 0x1427ad3db: mov rsi, r8
    rsi = v12592;

    // 0x1427ad3de: imul r9, r8
    r9 = v12592;

    // 0x1427ad3ec: imul r8, r9
    r8 = t160;

    // 0x1427ad3f0: add r8, rdx
    r8 = t161;

    // 0x1427ad3f3: imul r9, rcx
    r9 = t162;

    // 0x1427ad401: imul rcx, rsi
    rcx = t163;

    // 0x1427ad405: add rcx, r9
    rcx = t164;

    // 0x1427ad40c: add r8, rcx
    r8 = v12779;

    // 0x1427ad40f: sub r9, rcx
    r9 = v12787;

    // 0x1427ad41c: imul rcx, rsi
    rcx = t165;

    // 0x1427ad42a: imul rdx, rsi
    rdx = t166;

    // 0x1427ad42e: add rcx, r9
    rcx = t167;

    // 0x1427ad431: add rdx, r9
    rdx = t168;

    // 0x1427ad434: mov r12, qword ptr [rbp - 0x70]
    r12 = v10917;

    // 0x1427ad43c: add r8, rcx
    r8 = v12809;

    // 0x1427ad43f: sub rdx, rcx
    rdx = v12845;

    // 0x1427ad446: add rdx, r8
    rdx = v12859;

    // 0x1427ad45e: mov rsi, qword ptr [rbp - 0x178]
    rsi = v8385;

    // 0x1427ad465: sub rsi, r9
    rsi = t169;

    // 0x1427ad472: add rsi, rcx
    rsi = t170;

    // 0x1427ad475: imul r15, rsi
    r15 = v12919;

    // 0x1427ad479: mov rbx, qword ptr [rbp - 0x180]
    rbx = v8433;

    // 0x1427ad480: sub rbx, r15
    rbx = t171;

    // 0x1427ad483: sub rbx, r9
    rbx = t172;

    // 0x1427ad486: add rbx, rcx
    rbx = t173;

    // 0x1427ad489: sub rdi, r10
    rdi = v12689;

    // 0x1427ad496: add rcx, rdi
    rcx = v12965;

    // 0x1427ad4a1: mov r10, r12
    r10 = v12853;

    // 0x1427ad4a8: sub rdi, rcx
    rdi = v12957;

    // 0x1427ad4b5: add rcx, rdi
    rcx = v13004;

    // 0x1427ad4c0: sub rdi, rcx
    rdi = v12996;

    // 0x1427ad4cd: add r8, rdi
    r8 = v13037;

    // 0x1427ad4d4: or r10, r11
    r10 = v12733;

    // 0x1427ad4d7: or r10, rax
    r10 = v12751;

    // 0x1427ad4da: mov rax, qword ptr [rbp - 0xd8]
    rax = v8279;

    // 0x1427ad4e1: mov r11, qword ptr [rbp - 0x188]
    r11 = v8359;

    // 0x1427ad4e8: sub r11, rax
    r11 = t174;

    // 0x1427ad4eb: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11183;

    // 0x1427ad4ef: or r10, rcx
    r10 = v13077;

    // 0x1427ad4f6: add r10, rax
    r10 = v13065;

    // 0x1427ad500: sub rsi, rbx
    rsi = v12919;

    // 0x1427ad503: mov rax, r15
    rax = v12927;

    // 0x1427ad509: add rax, r9
    rax = t175;

    // 0x1427ad50c: add rax, rbx
    rax = v13127;

    // 0x1427ad50f: mov rdx, rax
    rdx = v13135;

    // 0x1427ad51c: add rax, rdx
    rax = t176;

    // 0x1427ad523: add rax, rsi
    rax = v13147;

    // 0x1427ad553: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8253;

    // 0x1427ad55a: mov rax, qword ptr [rbp - 0x48]
    rax = v8050;

    // 0x1427ad617: mov r12, qword ptr [rbp - 0xb0]
    r12 = v7872;

    // 0x1427ad6a9: sub rdi, r8
    rdi = v13029;

    // 0x1427ad6b6: add rax, rdi
    rax = v13614;

    // 0x1427ad6be: add rsi, qword ptr [rbp - 0x48]
    rsi = v8050;

    // 0x1427ad6c2: add rsi, qword ptr [rbp - 0x18]
    rsi = v13628;

    // 0x1427ad6c6: add rsi, qword ptr [rbp - 0x28]
    rsi = v13636;

    // 0x1427ad6ca: add rsi, qword ptr [rbp - 0x10]
    rsi = v13644;

    // 0x1427ad6ce: add rsi, qword ptr [rbp - 0x38]
    rsi = v13652;

    // 0x1427ad6d2: add rsi, r8
    rsi = v13660;

    // 0x1427ad6d5: add rsi, rax
    rsi = v13668;

    // 0x1427ad6f0: pop rbp
    rbp = v7886;

    // 0x142744531: mov rbp, rsp
    rbp = v13715;

    // 0x14274453b: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142744547: mov r10, qword ptr [r12 + 0xf0]
    r10 = v12569;

    // 0x14274458f: mov rax, rcx
    rax = v13810;

    // 0x1427445a0: mov rcx, r14
    rcx = v13827;

    // 0x1427445ba: add rdi, rdx
    rdi = v13859;

    // 0x1427445e4: mov rax, rsi
    rax = v13915;

    // 0x1427445f5: mov rdi, r10
    rdi = v13750;

    // 0x1427445ff: mov rcx, rdi
    rcx = v13941;

    // 0x142744606: mov r8, rdi
    r8 = v13941;

    // 0x142744617: mov r9, r8
    r9 = v13977;

    // 0x142744624: mov r8, r10
    r8 = v13750;

    // 0x14274462e: mov rcx, r8
    rcx = v13994;

    // 0x142744635: mov rsi, r8
    rsi = v13994;

    // 0x142744649: mov r11, r9
    r11 = v13981;

    // 0x142744656: mov r8, r10
    r8 = v13750;

    // 0x142744660: mov rcx, r8
    rcx = v14054;

    // 0x142744667: mov r9, r8
    r9 = v14054;

    // 0x1427446ad: mov rdi, r10
    rdi = v13750;

    // 0x1427446b7: mov rcx, rdi
    rcx = v14161;

    // 0x1427446be: mov r8, rdi
    r8 = v14161;

    // 0x14274470f: mov rbx, rsi
    rbx = v14260;

    // 0x142744720: mov r8, r13
    r8 = v14270;

    // 0x14274472a: mov rcx, r8
    rcx = v14283;

    // 0x142744731: mov rdi, r8
    rdi = v14283;

    // 0x142744745: mov r10, r13
    r10 = v14270;

    // 0x14274474f: mov rcx, r10
    rcx = v14323;

    // 0x142744756: mov r11, r10
    r11 = v14323;

    // 0x14274477e: mov r10, rcx
    r10 = v14383;

    // 0x142744795: or rcx, rax
    rcx = v14416;

    // 0x1427447a2: imul rdx, rcx
    rdx = v14430;

    // 0x1427447b3: mov r11, rcx
    r11 = v14438;

    // 0x1427447dc: add rax, rcx
    rax = v14479;

    // 0x1427447f0: mov rax, qword ptr [r12 + 0xa8]
    rax = v11793;

    // 0x14274480f: mov r9, r13
    r9 = v14270;

    // 0x142744819: mov rcx, r9
    rcx = v14546;

    // 0x142744820: mov r14, r9
    r14 = v14546;

    // 0x142744848: mov r8, r13
    r8 = v14270;

    // 0x142744852: mov rcx, r8
    rcx = v14607;

    // 0x142744859: mov r9, r8
    r9 = v14607;

    // 0x142744866: xor rbx, qword ptr [r12 + 0x150]
    rbx = t177;

    // 0x142744880: add rcx, qword ptr [r12 + 0x100]
    rcx = t178;

    // 0x14274488f: imul r11, qword ptr [r12 + 0x120]
    r11 = v2057;

    // 0x1427448d6: mov r9, r13
    r9 = v14270;

    // 0x1427448e4: mov rcx, r9
    rcx = v14772;

    // 0x1427448eb: mov r10, r9
    r10 = v14772;

    // 0x142744937: mov rcx, r13
    rcx = v14884;

    // 0x14274493e: mov r10, r13
    r10 = v14884;

    // 0x142744977: mov rdi, rcx
    rdi = v14965;

    // 0x142744992: add rcx, rsi
    rcx = v14995;

    // 0x142744995: mov r8, qword ptr [rbp - 0x10]
    r8 = v13810;

    // 0x1427449be: lea rsi, [r11 + rcx]
    rsi = v14707;

    // 0x1427449e7: sub rdx, rdi
    rdx = v15094;

    // 0x1427449fa: add r11, rcx
    r11 = v15120;

    // 0x1427449fd: add r11, rdi
    r11 = v15128;

    // 0x142744a05: add r11, rsi
    r11 = v15136;

    // 0x142744a44: mov rdi, qword ptr [rbp - 0x70]
    rdi = v13750;

    // 0x142744a48: mov rcx, rdi
    rcx = v15225;

    // 0x142744a59: mov rax, rcx
    rax = v15229;

    // 0x142744a5f: mov rbx, rax
    rbx = v15240;

    // 0x142744a85: mov r11, rdx
    r11 = v15275;

    // 0x142744a88: mov rcx, rax
    rcx = v15274;

    // 0x142744abc: mov rsi, rcx
    rsi = v15283;

    // 0x142744ac9: mov rdi, rcx
    rdi = v15283;

    // 0x142744afc: mov rax, rcx
    rax = v15283;

    // 0x142744b39: mov rax, qword ptr [rbp - 0x90]
    rax = v13424;

    // 0x142744b40: mov rcx, qword ptr [rax]
    rcx = v12109;

    // 0x142744b4a: mov rcx, qword ptr [rax + 8]
    rcx = v12122;

    // 0x142744b52: mov rcx, qword ptr [rax + 0x30]
    rcx = v11693;

    // 0x142744b5a: mov rcx, qword ptr [rax + 0x88]
    rcx = v2058;

    // 0x142744b68: mov rcx, qword ptr [rax + 0xe8]
    rcx = v12338;

    // 0x142744b76: mov rcx, qword ptr [rax + 0x158]
    rcx = v6961;

    // 0x142744b84: mov rcx, qword ptr [rax + 0x170]
    rcx = v13159;

    // 0x142744b9c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13867;

    // 0x142744bca: mov rdx, qword ptr [rbp - 0x30]
    rdx = v13737;

    // 0x142744bd1: add r10, r12
    r10 = v15760;

    // 0x142744bf5: add rax, rcx
    rax = v15796;

    // 0x142744c02: mov r12, qword ptr [rbp - 0xa8]
    r12 = v13752;

    // 0x142744c23: mov rdi, r14
    rdi = v15698;

    // 0x142744c26: xor rdi, rsi
    rdi = v15845;

    // 0x142744c2d: mov rcx, rdi
    rcx = v15856;

    // 0x142744c34: mov r13, rdi
    r13 = v15856;

    // 0x142744c4b: mov r10, rcx
    r10 = v15887;

    // 0x142744c5f: mov rsi, r14
    rsi = v15698;

    // 0x142744c62: xor rsi, rdx
    rsi = v15908;

    // 0x142744c69: mov rcx, rsi
    rcx = v15919;

    // 0x142744c70: mov rdi, rsi
    rdi = v15919;

    // 0x142744c7d: mov r9, rdi
    r9 = v15948;

    // 0x142744c8a: mov r8, r14
    r8 = v15698;

    // 0x142744c8d: xor r8, rdi
    r8 = v15957;

    // 0x142744c94: mov rcx, r8
    rcx = v15968;

    // 0x142744c9b: mov rsi, r8
    rsi = v15968;

    // 0x142744cbd: mov rdi, r14
    rdi = v15698;

    // 0x142744cc0: xor rdi, rdx
    rdi = v16019;

    // 0x142744cc7: mov rcx, rdi
    rcx = v16030;

    // 0x142744cce: mov r8, rdi
    r8 = v16030;

    // 0x142744d3a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v14487;

    // 0x142744d53: mov rdi, r14
    rdi = v15698;

    // 0x142744d56: xor rdi, rsi
    rdi = v16192;

    // 0x142744d5d: mov rcx, rdi
    rcx = v16203;

    // 0x142744d64: mov r8, rdi
    r8 = v16203;

    // 0x142744d78: mov r9, qword ptr [rbp - 0x48]
    r9 = v15148;

    // 0x142744d9c: mov r8, rcx
    r8 = v16282;

    // 0x142744da9: mov r9, qword ptr [rbp - 0x70]
    r9 = v13750;

    // 0x142744dad: mov rdi, r9
    rdi = v16288;

    // 0x142744db7: mov rcx, rdi
    rcx = v16299;

    // 0x142744dbe: mov rsi, rdi
    rsi = v16299;

    // 0x142744dcb: mov r11, r8
    r11 = v16328;

    // 0x142744de3: mov r8, r9
    r8 = v16288;

    // 0x142744de6: mov rbx, r9
    rbx = v16288;

    // 0x142744df0: mov rcx, r8
    rcx = v16372;

    // 0x142744df7: mov rax, r8
    rax = v16372;

    // 0x142744e29: mov rcx, r9
    rcx = v16437;

    // 0x142744e30: mov rsi, r9
    rsi = v16437;

    // 0x142744e4e: mov r9, rbx
    r9 = v16363;

    // 0x142744e58: mov rcx, r9
    rcx = v16495;

    // 0x142744e5f: mov r10, r9
    r10 = v16495;

    // 0x142744ea1: mov rax, qword ptr [rbp - 0x10]
    rax = v13810;

    // 0x142744ea8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14965;

    // 0x142744ebc: mov rdi, qword ptr [rbp - 0x50]
    rdi = v14270;

    // 0x142744ec7: mov rcx, rdi
    rcx = v16622;

    // 0x142744ece: mov r8, rdi
    r8 = v16622;

    // 0x142744ef1: sub rax, rdx
    rax = v16680;

    // 0x142744ef8: add rax, rdx
    rax = v16567;

    // 0x142744efb: mov rcx, r8
    rcx = v16662;

    // 0x142744efe: sub rcx, rax
    rcx = v16702;

    // 0x142744f1c: mov rsi, rbx
    rsi = v16363;

    // 0x142744f26: mov rcx, rsi
    rcx = v16737;

    // 0x142744f2d: mov r10, rsi
    r10 = v16737;

    // 0x142744f37: add r9, rax
    r9 = v16694;

    // 0x142744f4b: mov rdx, rbx
    rdx = v16363;

    // 0x142744f55: mov rcx, rdx
    rcx = v16796;

    // 0x142744f5c: mov rsi, rdx
    rsi = v16796;

    // 0x142744f87: mov rsi, rbx
    rsi = v16363;

    // 0x142744f91: mov rcx, rsi
    rcx = v16863;

    // 0x142744f98: mov rdi, rsi
    rdi = v16863;

    // 0x142744fbc: mov r11, qword ptr [rbp - 0x38]
    r11 = v15038;

    // 0x142744fd1: sub rax, r9
    rax = v16941;

    // 0x142744fe8: mov rdi, rbx
    rdi = v16363;

    // 0x142744ff2: mov rcx, rdi
    rcx = v16975;

    // 0x142744ff9: mov r8, rdi
    r8 = v16975;

    // 0x14274500d: mov rdi, r11
    rdi = v17015;

    // 0x142745031: mov rsi, rbx
    rsi = v16363;

    // 0x14274503b: mov rcx, rsi
    rcx = v17061;

    // 0x142745042: mov r11, rsi
    r11 = v17061;

    // 0x142745061: mov rdx, r11
    rdx = v17110;

    // 0x142745064: sub rdx, r9
    rdx = v17128;

    // 0x142745067: sub rdx, rax
    rdx = v17130;

    // 0x14274507b: mov rcx, rbx
    rcx = v17155;

    // 0x142745082: mov rsi, rbx
    rsi = v17155;

    // 0x1427450b0: add rdx, r9
    rdx = v16766;

    // 0x1427450b3: sub rsi, r9
    rsi = v17205;

    // 0x1427450b6: sub rsi, rax
    rsi = v17237;

    // 0x1427450b9: sub rsi, rcx
    rsi = v17245;

    // 0x1427450bc: mov rax, qword ptr [rbp - 0x18]
    rax = v13915;

    // 0x1427450d0: sub rax, rdx
    rax = v17272;

    // 0x1427450d7: mov r9, rcx
    r9 = v17270;

    // 0x1427450de: sub rsi, rax
    rsi = v17253;

    // 0x1427450ee: add rdx, qword ptr [rbp - 0xa0]
    rdx = v15603;

    // 0x1427450f5: add rdx, rax
    rdx = v17317;

    // 0x142745105: mov rdi, qword ptr [rbp - 0x98]
    rdi = v14231;

    // 0x142745110: add rax, rcx
    rax = v17335;

    // 0x14274512d: mov rdx, r14
    rdx = v15698;

    // 0x142745133: mov rsi, qword ptr [rbp - 0x60]
    rsi = v14643;

    // 0x142745137: sub rsi, rdx
    rsi = v17403;

    // 0x142745145: add rsi, rdx
    rsi = v17396;

    // 0x142745148: mov rcx, qword ptr [rbp - 0x30]
    rcx = v13737;

    // 0x14274514c: sub rcx, rsi
    rcx = v17436;

    // 0x142745152: mov r8, qword ptr [rbp - 0x78]
    r8 = v15616;

    // 0x142745156: sub r8, rsi
    r8 = v17454;

    // 0x142745159: mov rax, r8
    rax = v17456;

    // 0x14274515c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v16593;

    // 0x142745164: sub rcx, rax
    rcx = v17446;

    // 0x142745174: add rsi, rax
    rsi = v17468;

    // 0x142745177: sub r8, rax
    r8 = v17456;

    // 0x14274517a: mov r11, qword ptr [rbp - 0x20]
    r11 = v16923;

    // 0x142745182: add rsi, rdx
    rsi = v17508;

    // 0x142745185: sub r8, rdx
    r8 = v17498;

    // 0x142745188: or r15, r9
    r15 = v17286;

    // 0x14274518b: mov rax, r15
    rax = v17528;

    // 0x14274518e: or rax, rdi
    rax = v17343;

    // 0x142745195: add r8, rsi
    r8 = v17512;

    // 0x14274519c: mov rax, qword ptr [rbp - 0x80]
    rax = v15629;

    // 0x1427451a0: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15668;

    // 0x1427451a7: sub rax, rdx
    rax = t179;

    // 0x1427451aa: or r15, r11
    r15 = v17506;

    // 0x1427451b1: mov rsi, rdi
    rsi = v17343;

    // 0x1427451b4: or rsi, r13
    rsi = v16584;

    // 0x1427451b7: or rsi, rbx
    rsi = v17466;

    // 0x1427451ba: or rsi, r15
    rsi = v17579;

    // 0x1427451c5: add rax, rdx
    rax = v17569;

    // 0x1427451cf: mov r10, qword ptr [rbp - 0xc8]
    r10 = v15642;

    // 0x1427451d6: or eax, r10d
    rax = t180;

    // 0x1427451d9: lea r9d, [r14 + r10]
    r9 = t181;

    // 0x1427451dd: mov ecx, r9d
    rcx = t181;

    // 0x1427451e9: mov esi, r10d
    rsi = t182;

    // 0x1427451ec: and esi, r15d
    rsi = t183;

    // 0x1427451ef: and ecx, r15d
    rcx = t184;

    // 0x1427451f5: mov rbx, r10
    rbx = v17656;

    // 0x1427451f8: shr rbx, 0x1b
    rbx = t185;

    // 0x1427451fc: mov r8d, ebx
    r8 = t186;

    // 0x1427451ff: and r8d, r15d
    r8 = t187;

    // 0x142745202: mov rdi, r14
    rdi = v15698;

    // 0x142745209: lea eax, [rdi + rbx]
    rax = t188;

    // 0x14274520c: or ebx, edi
    rbx = t189;

    // 0x14274521b: seta r12b
    r12 = t190;

    // 0x14274521f: add eax, edx
    rax = t188;

    // 0x142745221: mov ecx, eax
    rcx = t188;

    // 0x142745223: and ecx, r15d
    rcx = t191;

    // 0x142745228: sub eax, r12d
    rax = t192;

    // 0x14274522b: and r15d, eax
    r15 = t193;

    // 0x14274522e: shl rax, 0x1b
    rax = t194;

    // 0x142745232: or r9, rax
    r9 = v17824;

    // 0x142745239: shr r10, 0x36
    r10 = t195;

    // 0x142745240: or esi, r10d
    rsi = t196;

    // 0x142745252: mov r13, qword ptr [rbp - 0xb8]
    r13 = v16095;

    // 0x14274527c: mov r13, qword ptr [rbp - 0x90]
    r13 = v13424;

    // 0x142745283: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17349;

    // 0x14274528b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v17548;

    // 0x142745293: mov rcx, qword ptr [rbp - 0x80]
    rcx = v17635;

    // 0x14274529b: seta al
    rax = t197;

    // 0x14274529e: add ebx, r12d
    rbx = t198;

    // 0x1427452a1: neg ebx
    rbx = t199;

    // 0x1427452ab: sete cl
    rcx = t200;

    // 0x1427452ae: and ecx, r12d
    rcx = t201;

    // 0x1427452b1: or ecx, eax
    rcx = t202;

    // 0x1427452b3: add ecx, esi
    rcx = t203;

    // 0x1427452b5: add r14d, r10d
    r14 = t204;

    // 0x1427452b8: add r14d, r8d
    r14 = t204;

    // 0x1427452bb: sub r14d, ecx
    r14 = t205;

    // 0x1427452c8: and rax, r9
    rax = t206;

    // 0x1427452cb: shl r14, 0x36
    r14 = t207;

    // 0x1427452cf: or rax, r14
    rax = t208;

    // 0x1427452d2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v15655;

    // 0x1427452d9: sub rcx, rax
    rcx = t209;

    // 0x1427452e1: add rcx, rax
    rcx = v18086;

    // 0x1427452f9: mov r8, qword ptr [rbp - 0x70]
    r8 = v13750;

    // 0x14274530b: mov r11, qword ptr [rbp - 0x48]
    r11 = v16328;

    // 0x14274531d: add rbx, r15
    rbx = v18144;

    // 0x142745320: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v16584;

    // 0x142745339: mov rdx, rsi
    rdx = v18160;

    // 0x142745340: add rdx, rdi
    rdx = v18132;

    // 0x142745355: add rax, rsi
    rax = v18186;

    // 0x142745358: mov r10, qword ptr [rbp - 0x28]
    r10 = v16593;

    // 0x142745360: add rdx, rax
    rdx = v18172;

    // 0x142745363: sub rsi, rax
    rsi = v18180;

    // 0x142745387: add rax, rsi
    rax = v18226;

    // 0x14274538a: add rcx, rsi
    rcx = v18234;

    // 0x14274538d: add rdi, rsi
    rdi = v18240;

    // 0x142745390: mov r12, qword ptr [rbp - 0x20]
    r12 = v16923;

    // 0x142745398: add rdx, rax
    rdx = v18204;

    // 0x14274539b: sub rcx, rax
    rcx = v18252;

    // 0x14274539e: sub rdi, rax
    rdi = v18260;

    // 0x1427453a1: mov rax, rcx
    rax = v18282;

    // 0x1427453a4: mov r8, qword ptr [rbp - 0x38]
    r8 = v17092;

    // 0x1427453ac: add rdx, rax
    rdx = v18274;

    // 0x1427453af: sub rdi, rax
    rdi = v18290;

    // 0x1427453b2: sub rcx, rax
    rcx = v18282;

    // 0x1427453b5: mov r14, qword ptr [rbp - 0x68]
    r14 = v17270;

    // 0x1427453bd: add rdx, rdi
    rdx = v18306;

    // 0x1427453c0: sub rcx, rdi
    rcx = v18322;

    // 0x1427453c3: mov r9, qword ptr [rbp - 0x98]
    r9 = v14231;

    // 0x1427453ce: add rcx, rdx
    rcx = v18336;

    // 0x1427453f4: add rcx, qword ptr [rbp - 0x110]
    rcx = t210;

    // 0x1427453fb: mov rdx, qword ptr [rbp - 0x100]
    rdx = v14737;

    // 0x142745409: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v14846;

    // 0x142745413: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v14948;

    // 0x14274541d: or rdx, r9
    rdx = v18413;

    // 0x142745420: or rdx, qword ptr [rbp - 0x60]
    rdx = v18420;

    // 0x142745424: imul rdx, rcx
    rdx = v18385;

    // 0x142745435: add rcx, rdx
    rcx = t211;

    // 0x14274543f: mov rax, qword ptr [rbp - 0x118]
    rax = v14686;

    // 0x14274544d: mov rax, qword ptr [rbp - 0xe8]
    rax = v15681;

    // 0x142745454: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16177;

    // 0x142745458: sub rax, rcx
    rax = v18480;

    // 0x142745460: add rax, rcx
    rax = v18482;

    // 0x14274546a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v16131;

    // 0x142745471: mov rdx, qword ptr [rbp - 0x50]
    rdx = v16662;

    // 0x142745489: add rax, rcx
    rax = v18515;

    // 0x14274548c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v17110;

    // 0x1427454a4: add rcx, rax
    rcx = v18541;

    // 0x1427454cc: add rdx, rax
    rdx = v18601;

    // 0x1427454e4: sub r15, rbx
    r15 = v18140;

    // 0x1427454f1: add rcx, r15
    rcx = v18646;

    // 0x1427454f8: sub r15, rcx
    r15 = v18638;

    // 0x142745505: add rdx, r15
    rdx = v18668;

    // 0x14274550c: sub r15, rdx
    r15 = v18660;

    // 0x142745519: add rsi, r15
    rsi = v18690;

    // 0x142745520: sub r15, rsi
    r15 = v18682;

    // 0x14274552d: add rdi, r15
    rdi = v18712;

    // 0x142745534: sub r15, rdi
    r15 = v18704;

    // 0x142745541: add r8, r15
    r8 = v18734;

    // 0x142745548: add rax, qword ptr [rbp - 0x30]
    rax = v13737;

    // 0x14274554c: add rax, rbx
    rax = v18748;

    // 0x14274554f: add rax, rcx
    rax = v18756;

    // 0x142745552: add rax, rdx
    rax = v18764;

    // 0x142745555: add rax, rsi
    rax = v18772;

    // 0x142745558: add rax, rdi
    rax = v18780;

    // 0x14274555b: add rax, r8
    rax = v18788;

    // 0x14274556f: mov r12, r13
    r12 = v17942;

    // 0x142745579: pop rbp
    rbp = v13710;

    // 0x1404012b0: mov rsp, r12
    rsp = v18822;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17957;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17970;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12146;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11773;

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
    r9 = v18107;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18358;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18448;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v18467;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13090;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6961;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18496;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v18856;

    // 0x14014ff7b: mov rax, rcx
    rax = v18850;

    // 0x14014ff88: mov r10, rsi
    r10 = v18984;

    // 0x14014ff8b: imul r10, r8
    r10 = t212;

    // 0x14014ff8f: mov rbx, r10
    rbx = v18992;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t213;

    // 0x14014ff96: mov rcx, r10
    rcx = v18992;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t214;

    // 0x14014ff9d: shr rbx, cl
    rbx = t215;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v18906;

    // 0x14014ffa3: xor rbx, r10
    rbx = t216;

    // 0x14014ffa6: imul rbx, r8
    rbx = t217;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t218;

    // 0x14014ffb1: or rax, r9
    rax = v18880;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t219;

    // 0x14014ffc9: neg rcx
    rcx = t220;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t221;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t222;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t223;

    // 0x14014fff8: imul rdx, rbx
    rdx = t224;

    // 0x140150003: sub r9, rdx
    r9 = t225;

    // 0x140150006: mov rdx, rax
    rdx = v19048;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t226;
    *(uint8_t*)0x7fff001fee4e = t227;
    *(uint8_t*)0x7fff001fee4d = t228;
    *(uint8_t*)0x7fff001fee4c = t229;
    *(uint8_t*)0x7fff001fee4b = t230;
    *(uint8_t*)0x7fff001fee4a = t231;
    *(uint8_t*)0x7fff001fee49 = t232;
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
    *(uint8_t*)0x7fff001fee77 = t233;
    *(uint8_t*)0x7fff001fee76 = t234;
    *(uint8_t*)0x7fff001fee75 = t235;
    *(uint8_t*)0x7fff001fee74 = t236;
    *(uint8_t*)0x7fff001fee73 = t237;
    *(uint8_t*)0x7fff001fee72 = t238;
    *(uint8_t*)0x7fff001fee71 = t239;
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
    *(uint8_t*)0x7fff001fee97 = t240;
    *(uint8_t*)0x7fff001fee96 = t241;
    *(uint8_t*)0x7fff001fee95 = t242;
    *(uint8_t*)0x7fff001fee94 = t243;
    *(uint8_t*)0x7fff001fee93 = t244;
    *(uint8_t*)0x7fff001fee92 = t245;
    *(uint8_t*)0x7fff001fee91 = t246;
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
    *(uint8_t*)0x7fff001feecf = t247;
    *(uint8_t*)0x7fff001feece = t248;
    *(uint8_t*)0x7fff001feecd = t249;
    *(uint8_t*)0x7fff001feecc = t250;
    *(uint8_t*)0x7fff001feecb = t251;
    *(uint8_t*)0x7fff001feeca = t252;
    *(uint8_t*)0x7fff001feec9 = t253;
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
    *(uint8_t*)0x7fff001fee27 = t254;
    *(uint8_t*)0x7fff001fee26 = t255;
    *(uint8_t*)0x7fff001fee25 = t256;
    *(uint8_t*)0x7fff001fee24 = t257;
    *(uint8_t*)0x7fff001fee23 = t258;
    *(uint8_t*)0x7fff001fee22 = t259;
    *(uint8_t*)0x7fff001fee21 = t260;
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
    *(uint8_t*)0x7fff001fef2f = t261;
    *(uint8_t*)0x7fff001fef2e = t262;
    *(uint8_t*)0x7fff001fef2d = t263;
    *(uint8_t*)0x7fff001fef2c = t264;
    *(uint8_t*)0x7fff001fef2b = t265;
    *(uint8_t*)0x7fff001fef2a = t266;
    *(uint8_t*)0x7fff001fef29 = t267;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t268;
    *(uint8_t*)0x7fff001fef3e = t269;
    *(uint8_t*)0x7fff001fef3d = t270;
    *(uint8_t*)0x7fff001fef3c = t271;
    *(uint8_t*)0x7fff001fef3b = t272;
    *(uint8_t*)0x7fff001fef3a = t273;
    *(uint8_t*)0x7fff001fef39 = t274;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t275;
    *(uint8_t*)0x7fff001fef46 = t276;
    *(uint8_t*)0x7fff001fef45 = t277;
    *(uint8_t*)0x7fff001fef44 = t278;
    *(uint8_t*)0x7fff001fef43 = t279;
    *(uint8_t*)0x7fff001fef42 = t280;
    *(uint8_t*)0x7fff001fef41 = t281;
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
    *(uint8_t*)0x7fff001fef67 = t282;
    *(uint8_t*)0x7fff001fef66 = t283;
    *(uint8_t*)0x7fff001fef65 = t284;
    *(uint8_t*)0x7fff001fef64 = t285;
    *(uint8_t*)0x7fff001fef63 = t286;
    *(uint8_t*)0x7fff001fef62 = t287;
    *(uint8_t*)0x7fff001fef61 = t288;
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
    *(uint8_t*)0x7fff001fef97 = t289;
    *(uint8_t*)0x7fff001fef96 = t290;
    *(uint8_t*)0x7fff001fef95 = t291;
    *(uint8_t*)0x7fff001fef94 = t292;
    *(uint8_t*)0x7fff001fef93 = t293;
    *(uint8_t*)0x7fff001fef92 = t294;
    *(uint8_t*)0x7fff001fef91 = t295;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t296;
    *(uint8_t*)0x7fff001fef9e = t297;
    *(uint8_t*)0x7fff001fef9d = t298;
    *(uint8_t*)0x7fff001fef9c = t299;
    *(uint8_t*)0x7fff001fef9b = t300;
    *(uint8_t*)0x7fff001fef9a = t301;
    *(uint8_t*)0x7fff001fef99 = t302;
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
    *(uint8_t*)0x7fff001fefb7 = t303;
    *(uint8_t*)0x7fff001fefb6 = t304;
    *(uint8_t*)0x7fff001fefb5 = t305;
    *(uint8_t*)0x7fff001fefb4 = t306;
    *(uint8_t*)0x7fff001fefb3 = t307;
    *(uint8_t*)0x7fff001fefb2 = t308;
    *(uint8_t*)0x7fff001fefb1 = t309;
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

    // 0x1403b7973: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141be7cc0: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141be7cd1: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140732f12: push rbp
    *(uint8_t*)0x7fff001fee37 = t282;
    *(uint8_t*)0x7fff001fee36 = t283;
    *(uint8_t*)0x7fff001fee35 = t284;
    *(uint8_t*)0x7fff001fee34 = t285;
    *(uint8_t*)0x7fff001fee33 = t286;
    *(uint8_t*)0x7fff001fee32 = t287;
    *(uint8_t*)0x7fff001fee31 = t288;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140732f69: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6bcdefa72b7266e9;

    // 0x140732f6c: setb byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x140732f7c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x6bcdefa72b7266ea;

    // 0x140732f83: mov dword ptr [rbp - 0x24], esi
    *(uint32_t*)0x7fff001fee0c = 0x0;

    // 0x140732f92: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc1b05e06b921840a;

    // 0x140732f99: mov dword ptr [rbp - 0x1c], edi
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x140732fa6: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc1b05e06b9218409;

    // 0x140732fac: mov byte ptr [rbp - 4], al
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x140732fb9: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140732fc3: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2951;

    // 0x140732fd4: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2796;

    // 0x140732ff2: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3020;

    // 0x140732ffe: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x14073301a: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x14073306c: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v3171;

    // 0x140733080: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v3191;

    // 0x1407330d0: cmp r12, r13
    *(bytes<0>*)<sym> = v3099;

    // 0x1407330f7: cmp r11, r13
    *(bytes<0>*)<sym> = v3219;

    // 0x140733112: cmp rdi, r15
    *(bytes<0>*)<sym> = v3235;

    // 0x140733125: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140733139: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3472;

    // 0x140733268: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa2de88fa9c17764c;

    // 0x140733284: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe688b29dd2ce025;

    // 0x140733287: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x140733298: cmp r9, rax
    *(bytes<0>*)<sym> = 0xe688b29dd2ce026;

    // 0x1407332fd: mov dword ptr [rbp - 0x20], ecx
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x140733303: mov dword ptr [rbp - 0x7c], r13d
    *(uint32_t*)0x7fff001fedb4 = 0x1;

    // 0x140733309: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4011;

    // 0x140733334: cmp r8, rax
    *(bytes<0>*)<sym> = 0xbe52bc299020c775;

    // 0x14073337d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x5473f00a7f09f5b1;

    // 0x1407333bb: mov qword ptr [rbp - 0x118], r15
    *(uint64_t*)0x7fff001fed18 = v4214;

    // 0x1407333c6: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t310;
    *(uint8_t*)0x7fff001fedee = t311;
    *(uint8_t*)0x7fff001feded = t312;
    *(uint8_t*)0x7fff001fedec = t313;
    *(uint8_t*)0x7fff001fedeb = t314;
    *(uint8_t*)0x7fff001fedea = t315;
    *(uint8_t*)0x7fff001fede9 = t316;
    *(uint64_t*)0x7fff001fede8 = v4227;

    // 0x1407333ce: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t317;
    *(uint8_t*)0x7fff001fed56 = t318;
    *(uint8_t*)0x7fff001fed55 = t319;
    *(uint8_t*)0x7fff001fed54 = t320;
    *(uint8_t*)0x7fff001fed53 = t321;
    *(uint8_t*)0x7fff001fed52 = t322;
    *(uint8_t*)0x7fff001fed51 = t323;
    *(uint64_t*)0x7fff001fed50 = v4240;

    // 0x1407333dc: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v4253;

    // 0x1407333ea: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t324;
    *(uint8_t*)0x7fff001fedde = t325;
    *(uint8_t*)0x7fff001feddd = t326;
    *(uint8_t*)0x7fff001feddc = t327;
    *(uint8_t*)0x7fff001feddb = t328;
    *(uint8_t*)0x7fff001fedda = t329;
    *(uint8_t*)0x7fff001fedd9 = t330;
    *(uint64_t*)0x7fff001fedd8 = v4266;

    // 0x1407333f5: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t331;
    *(uint8_t*)0x7fff001fed26 = t332;
    *(uint8_t*)0x7fff001fed25 = t333;
    *(uint8_t*)0x7fff001fed24 = t334;
    *(uint8_t*)0x7fff001fed23 = t335;
    *(uint8_t*)0x7fff001fed22 = t336;
    *(uint8_t*)0x7fff001fed21 = t337;
    *(uint64_t*)0x7fff001fed20 = v4279;

    // 0x140733403: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t338;
    *(uint8_t*)0x7fff001fed5e = t339;
    *(uint8_t*)0x7fff001fed5d = t340;
    *(uint8_t*)0x7fff001fed5c = t341;
    *(uint8_t*)0x7fff001fed5b = t342;
    *(uint8_t*)0x7fff001fed5a = t343;
    *(uint8_t*)0x7fff001fed59 = t344;
    *(uint64_t*)0x7fff001fed58 = v4292;

    // 0x140733411: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t345;
    *(uint8_t*)0x7fff001fed9e = t346;
    *(uint8_t*)0x7fff001fed9d = t347;
    *(uint8_t*)0x7fff001fed9c = t348;
    *(uint8_t*)0x7fff001fed9b = t349;
    *(uint8_t*)0x7fff001fed9a = t350;
    *(uint8_t*)0x7fff001fed99 = t351;
    *(uint64_t*)0x7fff001fed98 = v4305;

    // 0x14073341f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v4318;

    // 0x140733438: mov qword ptr [rcx + r10], rdi
    *(uint64_t*)0x7fff001fecf8 = v4333;

    // 0x140733457: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd0315d7a83b3b524;

    // 0x14073345f: mov dword ptr [rbp - 0x80], ecx
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x140733525: mov qword ptr [rbp - 0xf8], rdi
    *(uint64_t*)0x7fff001fed38 = v4403;

    // 0x140733558: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140733565: mov dword ptr [rbp - 0x78], ebx
    *(uint32_t*)0x7fff001fedb8 = 0x1;

    // 0x140733594: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v4761;

    // 0x14073359f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4779;

    // 0x140733621: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4931;

    // 0x140733629: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v4949;

    // 0x140733635: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4968;

    // 0x140733662: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t359;
    *(uint8_t*)0x7fff001fed2e = t360;
    *(uint8_t*)0x7fff001fed2d = t361;
    *(uint8_t*)0x7fff001fed2c = t362;
    *(uint8_t*)0x7fff001fed2b = t363;
    *(uint8_t*)0x7fff001fed2a = t364;
    *(uint8_t*)0x7fff001fed29 = t365;
    *(uint64_t*)0x7fff001fed28 = v5024;

    // 0x14073366c: mov ebx, eax
    *(bytes<0>*)<sym> = t366;

    // 0x14073366e: mov dword ptr [rbp - 0x74], eax
    *(uint8_t*)0x7fff001fedbc = t367;
    *(uint32_t*)0x7fff001fedbc = t366;

    // 0x1407336b6: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t368;
    *(uint8_t*)0x7fff001fed46 = t369;
    *(uint8_t*)0x7fff001fed45 = t370;
    *(uint8_t*)0x7fff001fed44 = t371;
    *(uint8_t*)0x7fff001fed43 = t372;
    *(uint8_t*)0x7fff001fed42 = t373;
    *(uint8_t*)0x7fff001fed41 = t374;
    *(uint64_t*)0x7fff001fed40 = v5132;

    // 0x1407336c0: mov ebx, eax
    *(bytes<0>*)<sym> = t375;

    // 0x1407336c2: mov dword ptr [rbp - 0x70], eax
    *(uint32_t*)0x7fff001fedc0 = t375;

    // 0x1407336ff: mov qword ptr [rcx + r13], rdi
    *(uint64_t*)0x7fff001fecf8 = v5204;

    // 0x14073371a: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t376;
    *(uint8_t*)0x7fff001fed4e = t377;
    *(uint8_t*)0x7fff001fed4d = t378;
    *(uint8_t*)0x7fff001fed4c = t379;
    *(uint8_t*)0x7fff001fed4b = t380;
    *(uint8_t*)0x7fff001fed4a = t381;
    *(uint8_t*)0x7fff001fed49 = t382;
    *(uint64_t*)0x7fff001fed48 = v5239;

    // 0x140733729: mov dword ptr [rbp - 0x6c], ecx
    *(uint8_t*)0x7fff001fedc4 = t383;
    *(uint32_t*)0x7fff001fedc4 = t384;

    // 0x14073372e: and eax, ecx
    *(bytes<0>*)<sym> = t385;

    // 0x140733735: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5278;

    // 0x140733765: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = t386;
    *(uint8_t*)0x7fff001fed36 = t387;
    *(uint8_t*)0x7fff001fed35 = t388;
    *(uint8_t*)0x7fff001fed34 = t389;
    *(uint8_t*)0x7fff001fed33 = t390;
    *(uint8_t*)0x7fff001fed32 = t391;
    *(uint8_t*)0x7fff001fed31 = t392;
    *(uint64_t*)0x7fff001fed30 = v5347;

    // 0x140733772: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4986;

    // 0x140733817: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5560;

    // 0x140733832: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5b40085ac6791b68;

    // 0x140733877: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe6b0786af3264c45;

    // 0x1407338b3: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x6841dd218631fa49;

    // 0x140733937: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5919;

    // 0x1407339e7: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t393;
    *(uint8_t*)0x7fff001fedee = t394;
    *(uint8_t*)0x7fff001feded = t395;
    *(uint8_t*)0x7fff001fedec = t396;
    *(uint8_t*)0x7fff001fedeb = t397;
    *(uint8_t*)0x7fff001fedea = t398;
    *(uint8_t*)0x7fff001fede9 = t399;
    *(uint64_t*)0x7fff001fede8 = v6098;

    // 0x140733a24: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v6096;

    // 0x140733a95: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v6081;

    // 0x140733a9f: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6325;

    // 0x140733afe: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t400;
    *(uint8_t*)0x7fff001fedde = t401;
    *(uint8_t*)0x7fff001feddd = t402;
    *(uint8_t*)0x7fff001feddc = t403;
    *(uint8_t*)0x7fff001feddb = t404;
    *(uint8_t*)0x7fff001fedda = t405;
    *(uint8_t*)0x7fff001fedd9 = t406;
    *(uint64_t*)0x7fff001fedd8 = v6438;

    // 0x140733d13: mov qword ptr [r11], r13
    *(uint64_t*)0x7fff001fee40 = v7012;

    // 0x140733d1a: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t407;
    *(uint8_t*)0x7fff001fee4e = t408;
    *(uint8_t*)0x7fff001fee4d = t409;
    *(uint8_t*)0x7fff001fee4c = t410;
    *(uint8_t*)0x7fff001fee4b = t411;
    *(uint8_t*)0x7fff001fee4a = t412;
    *(uint8_t*)0x7fff001fee49 = t413;
    *(uint64_t*)0x7fff001fee48 = v7025;

    // 0x140733d1e: mov qword ptr [r11 + 0x30], r14
    *(uint8_t*)0x7fff001fee77 = t414;
    *(uint8_t*)0x7fff001fee76 = t415;
    *(uint8_t*)0x7fff001fee75 = t416;
    *(uint8_t*)0x7fff001fee74 = t417;
    *(uint8_t*)0x7fff001fee73 = t418;
    *(uint8_t*)0x7fff001fee72 = t419;
    *(uint8_t*)0x7fff001fee71 = t420;
    *(uint64_t*)0x7fff001fee70 = v6200;

    // 0x140733d26: mov qword ptr [r11 + 0xa8], r8
    *(uint64_t*)0x7fff001feee8 = v7049;

    // 0x140733d31: mov qword ptr [r11 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t421;
    *(uint8_t*)0x7fff001fef2e = t422;
    *(uint8_t*)0x7fff001fef2d = t423;
    *(uint8_t*)0x7fff001fef2c = t424;
    *(uint8_t*)0x7fff001fef2b = t425;
    *(uint8_t*)0x7fff001fef2a = t426;
    *(uint8_t*)0x7fff001fef29 = t427;
    *(uint64_t*)0x7fff001fef28 = v7062;

    // 0x140733d38: mov qword ptr [r11 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6614;

    // 0x140733d3f: mov qword ptr [r11 + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t428;
    *(uint8_t*)0x7fff001fef46 = t429;
    *(uint8_t*)0x7fff001fef45 = t430;
    *(uint8_t*)0x7fff001fef44 = t431;
    *(uint8_t*)0x7fff001fef43 = t432;
    *(uint8_t*)0x7fff001fef42 = t433;
    *(uint8_t*)0x7fff001fef41 = t434;
    *(uint64_t*)0x7fff001fef40 = v6910;

    // 0x140733d46: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t435;
    *(uint8_t*)0x7fff001fef9e = t436;
    *(uint8_t*)0x7fff001fef9d = t437;
    *(uint8_t*)0x7fff001fef9c = t438;
    *(uint8_t*)0x7fff001fef9b = t439;
    *(uint8_t*)0x7fff001fef9a = t440;
    *(uint8_t*)0x7fff001fef99 = t441;
    *(uint64_t*)0x7fff001fef98 = v6961;

    // 0x140733d55: movzx eax, al
    *(bytes<0>*)<sym> = t442;
    *(bytes<0>*)<sym> = t443;

    // 0x140733d64: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t444;
    *(uint8_t*)0x7fff001fefb6 = t445;
    *(uint8_t*)0x7fff001fefb5 = t446;
    *(uint8_t*)0x7fff001fefb4 = t447;
    *(uint8_t*)0x7fff001fefb3 = t448;
    *(uint8_t*)0x7fff001fefb2 = t449;
    *(uint8_t*)0x7fff001fefb1 = t450;
    *(uint64_t*)0x7fff001fefb0 = v7139;

    // 0x140733d89: mov eax, dword ptr [rbp - 0x6c]
    *(bytes<0>*)<sym> = t384;

    // 0x140733d8f: mov r10d, dword ptr [rbp - 0x74]
    *(bytes<0>*)<sym> = t366;

    // 0x140733d93: and r10d, dword ptr [rbp - 0x70]
    *(bytes<0>*)<sym> = t451;

    // 0x140733de8: mov edi, eax
    *(bytes<0>*)<sym> = t452;

    // 0x140733dea: sub edi, ebx
    *(bytes<0>*)<sym> = t453;

    // 0x140733dec: add edi, edx
    *(bytes<0>*)<sym> = t454;

    // 0x140733e3d: sub eax, esi
    *(bytes<0>*)<sym> = t455;

    // 0x140733e3f: add eax, edx
    *(bytes<0>*)<sym> = t456;

    // 0x140733eeb: mov qword ptr [r11 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v7669;

    // 0x140472d9d: mov dword ptr [r12 + 0x1a0], ecx
    *(uint32_t*)0x7fff001fefe0 = 0x340;

    // 0x140472da5: mov dword ptr [r12 + 0x1a4], edx
    *(uint32_t*)0x7fff001fefe4 = 0x0;

    // 0x141224b88: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7931;

    // 0x141224b99: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v7952;

    // 0x1427ac4ea: push rbp
    *(uint64_t*)0x7fff001fee30 = v7886;

    // 0x1427ac507: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8b1c105f12c95755;

    // 0x1427ac51a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8b1c105f12c95756;

    // 0x1427ac52b: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8050;

    // 0x1427ac57e: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8048;

    // 0x1427ac58c: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf480b4f69fa25f63;

    // 0x1427ac59f: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf480b4f69fa25f64;

    // 0x1427ac5a8: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v8179;

    // 0x1427ac5b7: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x7f;
    *(uint8_t*)0x7fff001fecdc = 0xff;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x1f;
    *(uint8_t*)0x7fff001fecd9 = 0xf0;
    *(uint64_t*)0x7fff001fecd8 = v8194;

    // 0x1427ac5ce: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v8013;

    // 0x1427ac5e6: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v8253;

    // 0x1427ac5f2: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = t457;
    *(uint8_t*)0x7fff001fedde = t458;
    *(uint8_t*)0x7fff001feddd = t459;
    *(uint8_t*)0x7fff001feddc = t460;
    *(uint8_t*)0x7fff001feddb = t461;
    *(uint8_t*)0x7fff001fedda = t462;
    *(uint8_t*)0x7fff001fedd9 = t463;
    *(uint64_t*)0x7fff001fedd8 = v8266;

    // 0x1427ac5fb: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t464;
    *(uint8_t*)0x7fff001fed5e = t465;
    *(uint8_t*)0x7fff001fed5d = t466;
    *(uint8_t*)0x7fff001fed5c = t467;
    *(uint8_t*)0x7fff001fed5b = t468;
    *(uint8_t*)0x7fff001fed5a = t469;
    *(uint8_t*)0x7fff001fed59 = t470;
    *(uint64_t*)0x7fff001fed58 = v8279;

    // 0x1427ac607: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v8292;

    // 0x1427ac610: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t471;
    *(uint8_t*)0x7fff001fece6 = t472;
    *(uint8_t*)0x7fff001fece5 = t473;
    *(uint8_t*)0x7fff001fece4 = t474;
    *(uint8_t*)0x7fff001fece3 = t475;
    *(uint8_t*)0x7fff001fece2 = t476;
    *(uint8_t*)0x7fff001fece1 = t477;
    *(uint64_t*)0x7fff001fece0 = v8305;

    // 0x1427ac61f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t478;
    *(uint8_t*)0x7fff001fee1e = t479;
    *(uint8_t*)0x7fff001fee1d = t480;
    *(uint8_t*)0x7fff001fee1c = t481;
    *(uint8_t*)0x7fff001fee1b = t482;
    *(uint8_t*)0x7fff001fee1a = t483;
    *(uint8_t*)0x7fff001fee19 = t484;
    *(uint64_t*)0x7fff001fee18 = v8318;

    // 0x1427ac62b: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t485;
    *(uint8_t*)0x7fff001fecd6 = t486;
    *(uint8_t*)0x7fff001fecd5 = t487;
    *(uint8_t*)0x7fff001fecd4 = t488;
    *(uint8_t*)0x7fff001fecd3 = t489;
    *(uint8_t*)0x7fff001fecd2 = t490;
    *(uint8_t*)0x7fff001fecd1 = t491;
    *(uint64_t*)0x7fff001fecd0 = v8331;

    // 0x1427ac642: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t492;
    *(uint8_t*)0x7fff001fecc6 = t493;
    *(uint8_t*)0x7fff001fecc5 = t494;
    *(uint8_t*)0x7fff001fecc4 = t495;
    *(uint8_t*)0x7fff001fecc3 = t496;
    *(uint8_t*)0x7fff001fecc2 = t497;
    *(uint8_t*)0x7fff001fecc1 = t498;
    *(uint64_t*)0x7fff001fecc0 = v8346;

    // 0x1427ac651: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = t499;
    *(uint8_t*)0x7fff001fecae = t500;
    *(uint8_t*)0x7fff001fecad = t501;
    *(uint8_t*)0x7fff001fecac = t502;
    *(uint8_t*)0x7fff001fecab = t503;
    *(uint8_t*)0x7fff001fecaa = t504;
    *(uint8_t*)0x7fff001feca9 = t505;
    *(uint64_t*)0x7fff001feca8 = v8359;

    // 0x1427ac660: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t506;
    *(uint8_t*)0x7fff001fecee = t507;
    *(uint8_t*)0x7fff001feced = t508;
    *(uint8_t*)0x7fff001fecec = t509;
    *(uint8_t*)0x7fff001feceb = t510;
    *(uint8_t*)0x7fff001fecea = t511;
    *(uint8_t*)0x7fff001fece9 = t512;
    *(uint64_t*)0x7fff001fece8 = v8372;

    // 0x1427ac66f: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t513;
    *(uint8_t*)0x7fff001fecbe = t514;
    *(uint8_t*)0x7fff001fecbd = t515;
    *(uint8_t*)0x7fff001fecbc = t516;
    *(uint8_t*)0x7fff001fecbb = t517;
    *(uint8_t*)0x7fff001fecba = t518;
    *(uint8_t*)0x7fff001fecb9 = t519;
    *(uint64_t*)0x7fff001fecb8 = v8385;

    // 0x1427ac67e: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8398;

    // 0x1427ac694: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8420;

    // 0x1427ac69c: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v8433;

    // 0x1427ac6b6: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc46df06d6b1cab8e;

    // 0x1427ac6c0: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v8475;

    // 0x1427ac6fe: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v8554;

    // 0x1427ac73a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v8617;

    // 0x1427ac79f: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac7a8: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac7ea: test r8d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac7fa: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac811: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac8ce: cmp rsi, rdi
    *(bytes<0>*)<sym> = v9174;

    // 0x1427ac8d7: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ac8e9: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xd7;
    *(uint8_t*)0x7fff001fecfe = 0xff;
    *(uint8_t*)0x7fff001fecfd = 0xbe;
    *(uint8_t*)0x7fff001fecfc = 0x32;
    *(uint8_t*)0x7fff001fecfb = 0x15;
    *(uint8_t*)0x7fff001fecfa = 0x90;
    *(uint8_t*)0x7fff001fecf9 = 0xb5;
    *(uint64_t*)0x7fff001fecf8 = v9249;

    // 0x1427ac8f3: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v9035;

    // 0x1427ac95a: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9389;

    // 0x1427ac997: mov dword ptr [rbp - 8], ebx
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x1427ac9af: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v9509;

    // 0x1427aca31: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v9656;

    // 0x1427aca43: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1427acaa9: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v9810;

    // 0x1427acac1: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v9827;

    // 0x1427acafc: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v9879;

    // 0x1427acb07: mov qword ptr [rbp - 0xf8], r11
    *(uint64_t*)0x7fff001fed38 = v9892;

    // 0x1427acb1d: cmp rax, rcx
    *(bytes<0>*)<sym> = 0xe098279b9449a264;

    // 0x1427acb26: mov dword ptr [rbp - 0xa4], esi
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1427acb6c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb30f7b8c797e071d;

    // 0x1427acb75: mov dword ptr [rbp - 0x9c], esi
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1427acb88: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v8344;

    // 0x1427acbbd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x329ee686dbe775c7;

    // 0x1427acbc7: mov dword ptr [rbp - 0xa0], esi
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1427acbf9: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v10181;

    // 0x1427acc30: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0xb2;
    *(uint8_t*)0x7fff001fecf6 = 0x84;
    *(uint8_t*)0x7fff001fecf5 = 0x96;
    *(uint8_t*)0x7fff001fecf4 = 0x83;
    *(uint8_t*)0x7fff001fecf3 = 0x9c;
    *(uint8_t*)0x7fff001fecf2 = 0x6;
    *(uint8_t*)0x7fff001fecf1 = 0x4c;
    *(uint64_t*)0x7fff001fecf0 = v10254;

    // 0x1427acca7: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v10408;

    // 0x1427accc4: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbff46eb42d5cb342;

    // 0x1427acccd: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x1427acd0e: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xba68bcb59fa84494;

    // 0x1427acd17: mov dword ptr [rbp - 0x94], ecx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x1427acd56: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x58175a2eff8128f5;

    // 0x1427acd61: mov dword ptr [rbp - 0x90], ecx
    *(uint32_t*)0x7fff001feda0 = 0x0;

    // 0x1427acd9e: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v10687;

    // 0x1427acdaf: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0xe7;
    *(uint8_t*)0x7fff001fed0e = 0x98;
    *(uint8_t*)0x7fff001fed0d = 0xf3;
    *(uint8_t*)0x7fff001fed0c = 0xc3;
    *(uint8_t*)0x7fff001fed0b = 0x54;
    *(uint8_t*)0x7fff001fed0a = 0xa1;
    *(uint8_t*)0x7fff001fed09 = 0x2c;
    *(uint64_t*)0x7fff001fed08 = v10716;

    // 0x1427acdba: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v10425;

    // 0x1427acdd9: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v10769;

    // 0x1427ace5b: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v10917;

    // 0x1427ace72: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xb60edbfabb372b5b;

    // 0x1427ace78: mov dword ptr [rbp - 0x8c], ebx
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x1427acebd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6db2f27d283be2b0;

    // 0x1427acec3: mov dword ptr [rbp - 0x88], edx
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1427acee4: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v7872;

    // 0x1427acf01: mov qword ptr [rbx + rcx], r11
    *(uint8_t*)0x7fff001feca7 = 0xc3;
    *(uint8_t*)0x7fff001feca6 = 0x2;
    *(uint8_t*)0x7fff001feca5 = 0xc5;
    *(uint8_t*)0x7fff001feca4 = 0x3d;
    *(uint8_t*)0x7fff001feca3 = 0x55;
    *(uint8_t*)0x7fff001feca2 = 0x5a;
    *(uint8_t*)0x7fff001feca1 = 0x6a;
    *(uint64_t*)0x7fff001feca0 = v11115;

    // 0x1427acf19: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xe13c363c3847630c;

    // 0x1427acf24: mov dword ptr [rbp - 0x84], ebx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint32_t*)0x7fff001fedac = 0x0;

    // 0x1427acf62: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v11236;

    // 0x1427acfbc: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v11354;

    // 0x1427ad008: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v11425;

    // 0x1427ad087: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t520;
    *(uint8_t*)0x7fff001fedde = t521;
    *(uint8_t*)0x7fff001feddd = t522;
    *(uint8_t*)0x7fff001feddc = t523;
    *(uint8_t*)0x7fff001feddb = t524;
    *(uint8_t*)0x7fff001fedda = t525;
    *(uint8_t*)0x7fff001fedd9 = t526;
    *(uint64_t*)0x7fff001fedd8 = v11635;

    // 0x1427ad0b4: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v11183;

    // 0x1427ad0bb: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v11714;

    // 0x1427ad0d4: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v11742;

    // 0x1427ad119: or eax, r13d
    *(bytes<0>*)<sym> = t527;

    // 0x1427ad11c: lea r8d, [r15 + r13]
    *(bytes<0>*)<sym> = t527;

    // 0x1427ad12e: mov esi, r13d
    *(bytes<0>*)<sym> = t527;

    // 0x1427ad131: and esi, edx
    *(bytes<0>*)<sym> = t528;

    // 0x1427ad133: and ecx, edx
    *(bytes<0>*)<sym> = t529;

    // 0x1427ad13c: mov r15d, r13d
    *(bytes<0>*)<sym> = t530;

    // 0x1427ad13f: and r15d, edx
    *(bytes<0>*)<sym> = t531;

    // 0x1427ad14c: lea ebx, [r14 + r13]
    *(bytes<0>*)<sym> = t530;

    // 0x1427ad150: or r13d, r14d
    *(bytes<0>*)<sym> = t530;

    // 0x1427ad155: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ad15e: cmp r8d, ecx
    *(bytes<0>*)<sym> = t532;

    // 0x1427ad169: and esi, edx
    *(bytes<0>*)<sym> = t533;

    // 0x1427ad16e: sub ebx, r9d
    *(bytes<0>*)<sym> = t534;

    // 0x1427ad171: and edx, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x1427ad182: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t536;
    *(uint8_t*)0x7fff001fee1e = t537;
    *(uint8_t*)0x7fff001fee1d = t538;
    *(uint8_t*)0x7fff001fee1c = t539;
    *(uint8_t*)0x7fff001fee1b = t540;
    *(uint8_t*)0x7fff001fee1a = t541;
    *(uint8_t*)0x7fff001fee19 = t542;
    *(uint64_t*)0x7fff001fee18 = v11991;

    // 0x1427ad18a: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v12009;

    // 0x1427ad190: or ebx, ecx
    *(bytes<0>*)<sym> = t543;

    // 0x1427ad194: cmp r15d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ad1a0: test r14d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1427ad1b3: cmp edx, esi
    *(bytes<0>*)<sym> = t544;

    // 0x1427ad1c0: mov qword ptr [r14], rdx
    *(uint64_t*)0x7fff001fee40 = v12109;

    // 0x1427ad1c7: mov qword ptr [r14 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t545;
    *(uint8_t*)0x7fff001fee4e = t546;
    *(uint8_t*)0x7fff001fee4d = t547;
    *(uint8_t*)0x7fff001fee4c = t548;
    *(uint8_t*)0x7fff001fee4b = t549;
    *(uint8_t*)0x7fff001fee4a = t550;
    *(uint8_t*)0x7fff001fee49 = t551;
    *(uint64_t*)0x7fff001fee48 = v12122;

    // 0x1427ad1cb: mov qword ptr [r14 + 0x30], r10
    *(uint8_t*)0x7fff001fee77 = t552;
    *(uint8_t*)0x7fff001fee76 = t553;
    *(uint8_t*)0x7fff001fee75 = t554;
    *(uint8_t*)0x7fff001fee74 = t555;
    *(uint8_t*)0x7fff001fee73 = t556;
    *(uint8_t*)0x7fff001fee72 = t557;
    *(uint8_t*)0x7fff001fee71 = t558;
    *(uint64_t*)0x7fff001fee70 = v11693;

    // 0x1427ad1d3: mov qword ptr [r14 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v12146;

    // 0x1427ad1d7: mov qword ptr [r14 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t559;
    *(uint8_t*)0x7fff001fee96 = t560;
    *(uint8_t*)0x7fff001fee95 = t561;
    *(uint8_t*)0x7fff001fee94 = t562;
    *(uint8_t*)0x7fff001fee93 = t563;
    *(uint8_t*)0x7fff001fee92 = t564;
    *(uint8_t*)0x7fff001fee91 = t565;
    *(uint64_t*)0x7fff001fee90 = v11773;

    // 0x1427ad1db: mov qword ptr [r14 + 0xa8], r11
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v11793;

    // 0x1427ad1e5: add r13d, r9d
    *(bytes<0>*)<sym> = t566;

    // 0x1427ad1e8: neg r13d
    *(bytes<0>*)<sym> = t567;

    // 0x1427ad1ed: test r13d, 0xffffff
    *(bytes<0>*)<sym> = t568;

    // 0x1427ad1f7: and ecx, r9d
    *(bytes<0>*)<sym> = t569;

    // 0x1427ad1fa: or ecx, eax
    *(bytes<0>*)<sym> = t570;

    // 0x1427ad1fc: add ecx, ebx
    *(bytes<0>*)<sym> = t571;

    // 0x1427ad202: add eax, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t543;

    // 0x1427ad208: sub eax, ecx
    *(bytes<0>*)<sym> = t572;

    // 0x1427ad24f: mov qword ptr [r14 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t573;
    *(uint8_t*)0x7fff001fef2e = t574;
    *(uint8_t*)0x7fff001fef2d = t575;
    *(uint8_t*)0x7fff001fef2c = t576;
    *(uint8_t*)0x7fff001fef2b = t577;
    *(uint8_t*)0x7fff001fef2a = t578;
    *(uint8_t*)0x7fff001fef29 = t579;
    *(uint64_t*)0x7fff001fef28 = v12338;

    // 0x1427ad32e: mov qword ptr [r14 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v12569;

    // 0x1427ad35b: cmp qword ptr [rbp - 0x118], 0
    *(bytes<0>*)<sym> = v9656;

    // 0x1427ad3a0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v12674;

    // 0x1427ad3bb: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v12709;

    // 0x1427ad449: mov qword ptr [r14 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t580;
    *(uint8_t*)0x7fff001fef46 = t581;
    *(uint8_t*)0x7fff001fef45 = t582;
    *(uint8_t*)0x7fff001fef44 = t583;
    *(uint8_t*)0x7fff001fef43 = t584;
    *(uint8_t*)0x7fff001fef42 = t585;
    *(uint8_t*)0x7fff001fef41 = t586;
    *(uint64_t*)0x7fff001fef40 = v12879;

    // 0x1427ad49d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12975;

    // 0x1427ad4bc: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13014;

    // 0x1427ad4f9: mov qword ptr [r14 + 0x150], r10
    *(uint8_t*)0x7fff001fef97 = t587;
    *(uint8_t*)0x7fff001fef96 = t588;
    *(uint8_t*)0x7fff001fef95 = t589;
    *(uint8_t*)0x7fff001fef94 = t590;
    *(uint8_t*)0x7fff001fef93 = t591;
    *(uint8_t*)0x7fff001fef92 = t592;
    *(uint8_t*)0x7fff001fef91 = t593;
    *(uint64_t*)0x7fff001fef90 = v13090;

    // 0x1427ad526: mov qword ptr [r14 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t594;
    *(uint8_t*)0x7fff001fefb6 = t595;
    *(uint8_t*)0x7fff001fefb5 = t596;
    *(uint8_t*)0x7fff001fefb4 = t597;
    *(uint8_t*)0x7fff001fefb3 = t598;
    *(uint8_t*)0x7fff001fefb2 = t599;
    *(uint8_t*)0x7fff001fefb1 = t600;
    *(uint64_t*)0x7fff001fefb0 = v13159;

    // 0x1427ad61e: mov dword ptr [r12 + 0x198], r14d
    *(uint32_t*)0x7fff001fefd8 = 0xa22e76bd;

    // 0x1427ad664: mov dword ptr [r12 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x569bd11;

    // 0x1427ad676: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13558;

    // 0x1427ad68f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v13581;

    // 0x142744530: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x40;
    *(uint8_t*)0x7fff001fee32 = 0x3f;
    *(uint8_t*)0x7fff001fee31 = 0x38;
    *(uint64_t*)0x7fff001fee30 = v13710;

    // 0x142744543: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x1;
    *(uint8_t*)0x7fff001fee03 = 0x40;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x3d;
    *(uint64_t*)0x7fff001fee00 = v13737;

    // 0x142744570: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcdc2a0702dead071;

    // 0x142744576: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v13780;

    // 0x142744589: cmp r15, rax
    *(bytes<0>*)<sym> = 0xcdc2a0702dead072;

    // 0x142744592: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v13810;

    // 0x1427445bd: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v13867;

    // 0x1427445cb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x24f4ecfde18d9e67;

    // 0x1427445dd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x24f4ecfde18d9e68;

    // 0x1427445e7: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v13915;

    // 0x142744688: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v14041;

    // 0x1427446a9: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xbb;
    *(uint8_t*)0x7fff001fedc6 = 0xec;
    *(uint8_t*)0x7fff001fedc5 = 0xec;
    *(uint8_t*)0x7fff001fedc4 = 0x41;
    *(uint8_t*)0x7fff001fedc3 = 0xf;
    *(uint8_t*)0x7fff001fedc2 = 0xba;
    *(uint8_t*)0x7fff001fedc1 = 0x75;
    *(uint64_t*)0x7fff001fedc0 = v13750;

    // 0x1427446de: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x38940214dd162382;

    // 0x1427446ee: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14231;

    // 0x142744781: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x6c;
    *(uint8_t*)0x7fff001fed2e = 0xfc;
    *(uint8_t*)0x7fff001fed2d = 0xd4;
    *(uint8_t*)0x7fff001fed2c = 0x59;
    *(uint8_t*)0x7fff001fed2b = 0xee;
    *(uint8_t*)0x7fff001fed2a = 0xa8;
    *(uint8_t*)0x7fff001fed29 = 0xa4;
    *(uint64_t*)0x7fff001fed28 = v14383;

    // 0x1427447df: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v14487;

    // 0x14274486e: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = t601;
    *(uint8_t*)0x7fff001fedd6 = t602;
    *(uint8_t*)0x7fff001fedd5 = t603;
    *(uint8_t*)0x7fff001fedd4 = t604;
    *(uint8_t*)0x7fff001fedd3 = t605;
    *(uint8_t*)0x7fff001fedd2 = t606;
    *(uint8_t*)0x7fff001fedd1 = t607;
    *(uint64_t*)0x7fff001fedd0 = v14643;

    // 0x142744888: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t608;
    *(uint8_t*)0x7fff001fed26 = t609;
    *(uint8_t*)0x7fff001fed25 = t610;
    *(uint8_t*)0x7fff001fed24 = t611;
    *(uint8_t*)0x7fff001fed23 = t612;
    *(uint8_t*)0x7fff001fed22 = t613;
    *(uint8_t*)0x7fff001fed21 = t614;
    *(uint64_t*)0x7fff001fed20 = v14667;

    // 0x142744898: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t615;
    *(uint8_t*)0x7fff001fed1e = t616;
    *(uint8_t*)0x7fff001fed1d = t617;
    *(uint8_t*)0x7fff001fed1c = t618;
    *(uint8_t*)0x7fff001fed1b = t619;
    *(uint8_t*)0x7fff001fed1a = t620;
    *(uint8_t*)0x7fff001fed19 = t621;
    *(uint64_t*)0x7fff001fed18 = v14686;

    // 0x1427448c5: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14737;

    // 0x1427448d9: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v14270;

    // 0x1427448ff: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v14592;

    // 0x142744916: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v14846;

    // 0x14274495f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8ebecdef1f2daa11;

    // 0x142744966: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v14948;

    // 0x14274497a: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v14965;

    // 0x1427449aa: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xac4f0d53cec8018e;

    // 0x1427449e0: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v15038;

    // 0x142744a08: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v15148;

    // 0x142744a16: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x5;
    *(uint8_t*)0x7fff001fed8e = 0x69;
    *(uint8_t*)0x7fff001fed8d = 0xbd;
    *(uint8_t*)0x7fff001fed8c = 0x11;
    *(uint8_t*)0x7fff001fed8b = 0xa2;
    *(uint8_t*)0x7fff001fed8a = 0x2e;
    *(uint8_t*)0x7fff001fed89 = 0x76;
    *(uint64_t*)0x7fff001fed88 = v13752;

    // 0x142744a30: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v13424;

    // 0x142744ad9: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x75dbf0;

    // 0x142744ae0: cmp eax, edx
    *(bytes<0>*)<sym> = 0xff955308;

    // 0x142744b1a: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffe6f7f;

    // 0x142744b26: test edi, 0x7fffff
    *(bytes<0>*)<sym> = 0x7e6f7f;

    // 0x142744b36: cmp esi, r14d
    *(bytes<0>*)<sym> = 0xffe8c945;

    // 0x142744b43: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6c;
    *(uint8_t*)0x7fff001fed96 = 0x1d;
    *(uint8_t*)0x7fff001fed95 = 0x42;
    *(uint8_t*)0x7fff001fed94 = 0xc9;
    *(uint8_t*)0x7fff001fed93 = 0x14;
    *(uint8_t*)0x7fff001fed92 = 0x8f;
    *(uint8_t*)0x7fff001fed91 = 0xdf;
    *(uint64_t*)0x7fff001fed90 = v15603;

    // 0x142744b4e: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t622;
    *(uint8_t*)0x7fff001fedbe = t623;
    *(uint8_t*)0x7fff001fedbd = t624;
    *(uint8_t*)0x7fff001fedbc = t625;
    *(uint8_t*)0x7fff001fedbb = t626;
    *(uint8_t*)0x7fff001fedba = t627;
    *(uint8_t*)0x7fff001fedb9 = t628;
    *(uint64_t*)0x7fff001fedb8 = v15616;

    // 0x142744b56: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t629;
    *(uint8_t*)0x7fff001fedb6 = t630;
    *(uint8_t*)0x7fff001fedb5 = t631;
    *(uint8_t*)0x7fff001fedb4 = t632;
    *(uint8_t*)0x7fff001fedb3 = t633;
    *(uint8_t*)0x7fff001fedb2 = t634;
    *(uint8_t*)0x7fff001fedb1 = t635;
    *(uint64_t*)0x7fff001fedb0 = v15629;

    // 0x142744b61: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t636;
    *(uint8_t*)0x7fff001fed6e = t637;
    *(uint8_t*)0x7fff001fed6d = t638;
    *(uint8_t*)0x7fff001fed6c = t639;
    *(uint8_t*)0x7fff001fed6b = t640;
    *(uint8_t*)0x7fff001fed6a = t641;
    *(uint8_t*)0x7fff001fed69 = t642;
    *(uint64_t*)0x7fff001fed68 = v15642;

    // 0x142744b6f: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t643;
    *(uint8_t*)0x7fff001fed66 = t644;
    *(uint8_t*)0x7fff001fed65 = t645;
    *(uint8_t*)0x7fff001fed64 = t646;
    *(uint8_t*)0x7fff001fed63 = t647;
    *(uint8_t*)0x7fff001fed62 = t648;
    *(uint8_t*)0x7fff001fed61 = t649;
    *(uint64_t*)0x7fff001fed60 = v15655;

    // 0x142744b7d: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t650;
    *(uint8_t*)0x7fff001fed76 = t651;
    *(uint8_t*)0x7fff001fed75 = t652;
    *(uint8_t*)0x7fff001fed74 = t653;
    *(uint8_t*)0x7fff001fed73 = t654;
    *(uint8_t*)0x7fff001fed72 = t655;
    *(uint8_t*)0x7fff001fed71 = t656;
    *(uint64_t*)0x7fff001fed70 = v15668;

    // 0x142744b8b: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t657;
    *(uint8_t*)0x7fff001fed4e = t658;
    *(uint8_t*)0x7fff001fed4d = t659;
    *(uint8_t*)0x7fff001fed4c = t660;
    *(uint8_t*)0x7fff001fed4b = t661;
    *(uint8_t*)0x7fff001fed4a = t662;
    *(uint8_t*)0x7fff001fed49 = t663;
    *(uint64_t*)0x7fff001fed48 = v15681;

    // 0x142744bc3: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x74;
    *(uint8_t*)0x7fff001fed56 = 0x95;
    *(uint8_t*)0x7fff001fed55 = 0x96;
    *(uint8_t*)0x7fff001fed54 = 0x13;
    *(uint8_t*)0x7fff001fed53 = 0xcb;
    *(uint8_t*)0x7fff001fed52 = 0xfa;
    *(uint8_t*)0x7fff001fed51 = 0xc1;
    *(uint64_t*)0x7fff001fed50 = v15740;

    // 0x142744d01: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v16095;

    // 0x142744d11: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xe1;

    // 0x142744d17: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xa5;
    *(uint8_t*)0x7fff001fed5e = 0x7f;
    *(uint8_t*)0x7fff001fed5d = 0x8d;
    *(uint8_t*)0x7fff001fed5c = 0x7c;
    *(uint8_t*)0x7fff001fed5b = 0x59;
    *(uint8_t*)0x7fff001fed5a = 0xaa;
    *(uint8_t*)0x7fff001fed59 = 0x8;
    *(uint64_t*)0x7fff001fed58 = v16131;

    // 0x142744d42: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v16177;

    // 0x142744d7c: mov qword ptr [rcx + r9], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v15808;

    // 0x142744d96: cmp r8, rax
    *(bytes<0>*)<sym> = 0xb142148e4f47d59c;

    // 0x142744dce: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16328;

    // 0x142744eae: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16593;

    // 0x142744ee3: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x8;
    *(uint8_t*)0x7fff001fede6 = 0x58;
    *(uint8_t*)0x7fff001fede5 = 0x41;
    *(uint8_t*)0x7fff001fede4 = 0xd3;
    *(uint8_t*)0x7fff001fede3 = 0xde;
    *(uint8_t*)0x7fff001fede2 = 0xe8;
    *(uint8_t*)0x7fff001fede1 = 0xc0;
    *(uint64_t*)0x7fff001fede0 = v16662;

    // 0x142744fc3: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v16923;

    // 0x142745020: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x7911bf8ead645554;

    // 0x14274505d: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x7d;
    *(uint8_t*)0x7fff001fedf6 = 0x8b;
    *(uint8_t*)0x7fff001fedf5 = 0x19;
    *(uint8_t*)0x7fff001fedf4 = 0x52;
    *(uint8_t*)0x7fff001fedf3 = 0x5a;
    *(uint8_t*)0x7fff001fedf2 = 0x7c;
    *(uint8_t*)0x7fff001fedf1 = 0x3;
    *(uint64_t*)0x7fff001fedf0 = v17110;

    // 0x1427450a4: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v17092;

    // 0x1427450da: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17270;

    // 0x142745113: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x86;
    *(uint8_t*)0x7fff001fee1e = 0x2e;
    *(uint8_t*)0x7fff001fee1d = 0xdb;
    *(uint8_t*)0x7fff001fee1c = 0xe2;
    *(uint8_t*)0x7fff001fee1b = 0xe;
    *(uint8_t*)0x7fff001fee1a = 0x4c;
    *(uint8_t*)0x7fff001fee19 = 0x32;
    *(uint64_t*)0x7fff001fee18 = v17349;

    // 0x14274513a: mov qword ptr [rbp - 0xb0], r13
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16584;

    // 0x142745198: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v17548;

    // 0x1427451ad: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17579;

    // 0x1427451bd: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v17613;

    // 0x1427451c8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t664;
    *(uint8_t*)0x7fff001fedb6 = t665;
    *(uint8_t*)0x7fff001fedb5 = t666;
    *(uint8_t*)0x7fff001fedb4 = t667;
    *(uint8_t*)0x7fff001fedb3 = t668;
    *(uint8_t*)0x7fff001fedb2 = t669;
    *(uint8_t*)0x7fff001fedb1 = t670;
    *(uint64_t*)0x7fff001fedb0 = v17635;

    // 0x1427451d6: or eax, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x1427451d9: lea r9d, [r14 + r10]
    *(bytes<0>*)<sym> = t671;

    // 0x1427451e9: mov esi, r10d
    *(bytes<0>*)<sym> = t671;

    // 0x1427451ec: and esi, r15d
    *(bytes<0>*)<sym> = t672;

    // 0x1427451ef: and ecx, r15d
    *(bytes<0>*)<sym> = t673;

    // 0x1427451fc: mov r8d, ebx
    *(bytes<0>*)<sym> = t674;

    // 0x1427451ff: and r8d, r15d
    *(bytes<0>*)<sym> = t675;

    // 0x142745209: lea eax, [rdi + rbx]
    *(bytes<0>*)<sym> = t674;

    // 0x14274520c: or ebx, edi
    *(bytes<0>*)<sym> = t674;

    // 0x142745210: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745218: cmp r9d, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x142745223: and ecx, r15d
    *(bytes<0>*)<sym> = t677;

    // 0x142745228: sub eax, r12d
    *(bytes<0>*)<sym> = t678;

    // 0x14274522b: and r15d, eax
    *(bytes<0>*)<sym> = t679;

    // 0x142745240: or esi, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x142745245: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14274525d: mov byte ptr [r13 + r8], r11b
    *(uint8_t*)0x7fff001feda8 = 0xe1;

    // 0x142745267: test edi, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142745279: cmp r15d, ecx
    *(bytes<0>*)<sym> = t681;

    // 0x142745287: mov qword ptr [r13], rcx
    *(uint8_t*)0x7fff001fee47 = 0x86;
    *(uint8_t*)0x7fff001fee46 = 0x2e;
    *(uint8_t*)0x7fff001fee45 = 0xdb;
    *(uint8_t*)0x7fff001fee44 = 0xe2;
    *(uint8_t*)0x7fff001fee43 = 0xe;
    *(uint8_t*)0x7fff001fee42 = 0x4c;
    *(uint8_t*)0x7fff001fee41 = 0x32;
    *(uint64_t*)0x7fff001fee40 = v17944;

    // 0x14274528f: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v17957;

    // 0x142745297: mov qword ptr [r13 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t682;
    *(uint8_t*)0x7fff001fee76 = t683;
    *(uint8_t*)0x7fff001fee75 = t684;
    *(uint8_t*)0x7fff001fee74 = t685;
    *(uint8_t*)0x7fff001fee73 = t686;
    *(uint8_t*)0x7fff001fee72 = t687;
    *(uint8_t*)0x7fff001fee71 = t688;
    *(uint64_t*)0x7fff001fee70 = v17970;

    // 0x14274529e: add ebx, r12d
    *(bytes<0>*)<sym> = t689;

    // 0x1427452a1: neg ebx
    *(bytes<0>*)<sym> = t690;

    // 0x1427452a5: test ebx, 0x7ffffff
    *(bytes<0>*)<sym> = t691;

    // 0x1427452ae: and ecx, r12d
    *(bytes<0>*)<sym> = t692;

    // 0x1427452b1: or ecx, eax
    *(bytes<0>*)<sym> = t693;

    // 0x1427452b3: add ecx, esi
    *(bytes<0>*)<sym> = t694;

    // 0x1427452b5: add r14d, r10d
    *(bytes<0>*)<sym> = t680;

    // 0x1427452bb: sub r14d, ecx
    *(bytes<0>*)<sym> = t695;

    // 0x1427452e4: mov qword ptr [r13 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t696;
    *(uint8_t*)0x7fff001fef2e = t697;
    *(uint8_t*)0x7fff001fef2d = t698;
    *(uint8_t*)0x7fff001fef2c = t699;
    *(uint8_t*)0x7fff001fef2b = t700;
    *(uint8_t*)0x7fff001fef2a = t701;
    *(uint8_t*)0x7fff001fef29 = t702;
    *(uint64_t*)0x7fff001fef28 = v18107;

    // 0x1427453d1: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v18358;

    // 0x142745438: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t703;
    *(uint8_t*)0x7fff001fef46 = t704;
    *(uint8_t*)0x7fff001fef45 = t705;
    *(uint8_t*)0x7fff001fef44 = t706;
    *(uint8_t*)0x7fff001fef43 = t707;
    *(uint8_t*)0x7fff001fef42 = t708;
    *(uint8_t*)0x7fff001fef41 = t709;
    *(uint64_t*)0x7fff001fef40 = v18448;

    // 0x142745446: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t710;
    *(uint8_t*)0x7fff001fef66 = t711;
    *(uint8_t*)0x7fff001fef65 = t712;
    *(uint8_t*)0x7fff001fef64 = t713;
    *(uint8_t*)0x7fff001fef63 = t714;
    *(uint8_t*)0x7fff001fef62 = t715;
    *(uint8_t*)0x7fff001fef61 = t716;
    *(uint64_t*)0x7fff001fef60 = v18467;

    // 0x142745463: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18496;

    // 0x1427454cf: mov qword ptr [r13 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v18613;

    // 0x1404012b3: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x12;
    *(uint64_t*)0x7fff001fee38 = 0x1404012b8;

    // 0x1404012c0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x40;
    *(uint8_t*)0x7fff001feff9 = 0x12;
    *(uint64_t*)0x7fff001feff8 = 0x1404012c4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t717;
    *(uint8_t*)0x7fff001feff6 = t718;
    *(uint8_t*)0x7fff001feff5 = t719;
    *(uint8_t*)0x7fff001feff4 = t720;
    *(uint8_t*)0x7fff001feff3 = t721;
    *(uint8_t*)0x7fff001feff2 = t722;
    *(uint8_t*)0x7fff001feff1 = t723;
    *(uint64_t*)0x7fff001feff0 = v18862;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t724;
    *(uint8_t*)0x7fff001fefee = t725;
    *(uint8_t*)0x7fff001fefed = t726;
    *(uint8_t*)0x7fff001fefec = t727;
    *(uint8_t*)0x7fff001fefeb = t728;
    *(uint8_t*)0x7fff001fefea = t729;
    *(uint8_t*)0x7fff001fefe9 = t730;
    *(uint64_t*)0x7fff001fefe8 = v18870;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t731;
    *(uint8_t*)0x7fff001fefe6 = t732;
    *(uint8_t*)0x7fff001fefe5 = t733;
    *(uint8_t*)0x7fff001fefe4 = t734;
    *(uint8_t*)0x7fff001fefe3 = t735;
    *(uint8_t*)0x7fff001fefe2 = t736;
    *(uint8_t*)0x7fff001fefe1 = t737;
    *(uint64_t*)0x7fff001fefe0 = v18902;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t738;
    *(uint8_t*)0x7fff001fefde = t739;
    *(uint8_t*)0x7fff001fefdd = t740;
    *(uint8_t*)0x7fff001fefdc = t741;
    *(uint8_t*)0x7fff001fefdb = t742;
    *(uint8_t*)0x7fff001fefda = t743;
    *(uint8_t*)0x7fff001fefd9 = t744;
    *(uint64_t*)0x7fff001fefd8 = v18900;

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
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t778;
    *(uint8_t*)0x0 = t778;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t779;
    *(uint8_t*)0x0 = t779;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t780;
    *(uint8_t*)0x0 = t780;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t781;
    *(uint8_t*)0x0 = t781;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t782;
    *(uint8_t*)0x0 = t782;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t783;
    *(uint8_t*)0x0 = t783;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t784;
    *(uint8_t*)0x0 = t784;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t785;
    *(uint8_t*)0x0 = t785;
```
