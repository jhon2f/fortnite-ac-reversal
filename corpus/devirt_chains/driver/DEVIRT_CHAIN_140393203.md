# Devirtualized pseudocode — chain driver_140393203

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140393203` |
| seed | `0xda4ba38eda65d8de` |
| insns_emulated | `3366` |
| expected_insns | `891` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xdcb2e7e611b9899c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 853 |
| raw mem_writes | 5869 |
| stmts after lifting | 1980 |
| constant-only writes before fold | 1122 |
| constant-only writes after fold  | 1122 |
| byte-stores coalesced | 99 |
| stmts killed by DCE | 576 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.55 |

## Final register state (meta.final_regs)

```
   rax = 0xdcb2e7e611b976c2
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xdcb2e7e611b9899e
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = (v4589 ^ v4585)
    t3 = (v4591 * v4585)
    t4 = (v4602 >> 0x3c)
    t5 = (v4611 >> 0x20)
    t6 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
    t7 = (v4629 ^ v4627)
    t8 = (v4633 * v4627)
    t9 = (v4644 >> 0x3c)
   t10 = (v4653 >> 0x20)
   t11 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t12 = (v4620 ^ v4598)
   t13 = (v4669 * v4585)
   t14 = (v4662 ^ v4640)
   t15 = (v4680 * v4627)
   t16 = (v4676 ^ v4687)
   t17 = (v4698 ^ v4691)
   t18 = (v4709 ^ v4707)
   t19 = (v4711 * v4707)
   t20 = (v4722 >> 0x3c)
   t21 = (v4731 >> 0x20)
   t22 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t23 = (v4740 ^ v4718)
   t24 = (v4747 * v4707)
   t25 = (v4754 ^ v4687)
   t26 = (v4765 ^ v4758)
   t27 = (v4776 ^ v4774)
   t28 = (v4778 * v4774)
   t29 = (v4789 >> 0x3c)
   t30 = (v4798 >> 0x20)
   t31 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t32 = (v4767 | v4700)
   t33 = (v4807 ^ v4785)
   t34 = (v4821 * v4774)
   t35 = (v4828 ^ v4687)
   t36 = (v4839 ^ v4832)
   t37 = (v4841 | v4814)
   t38 = concat(0x0, ((v4893 == 1) ? 0x1 : 0x0))
   t39 = zext<?>(v4899)
   t40 = (v4922 ^ v4920)
   t41 = (v4924 * v4920)
   t42 = (v4935 >> 0x3c)
   t43 = (v4944 >> 0x20)
   t44 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t45 = (v4953 ^ v4931)
   t46 = (v4960 * v4920)
   t47 = (v4967 ^ v4687)
   t48 = (v4997 - v4989)
   t49 = (v5007 + v4999)
   t50 = (v5021 ^ v5017)
   t51 = (v5023 * v5017)
   t52 = (v5034 >> 0x3c)
   t53 = (v5043 >> 0x20)
   t54 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
   t55 = (v5009 * v4907)
   t56 = (v5059 + v4989)
   t57 = (v5052 ^ v5030)
   t58 = (v5071 * v5017)
   t59 = (v5084 ^ v5082)
   t60 = (v5086 * v5082)
   t61 = (v5097 >> 0x3c)
   t62 = (v5106 >> 0x20)
   t63 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t64 = (v5115 ^ v5093)
   t65 = (v5122 * v5082)
   t66 = (v5129 ^ v5078)
   t67 = (v5142 ^ v5140)
   t68 = (v5144 * v5140)
   t69 = (v5155 >> 0x3c)
   t70 = (v5164 >> 0x20)
   t71 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t72 = (v5180 ^ v5133)
   t73 = (v5173 ^ v5151)
   t74 = (v5189 * v5140)
   t75 = (v5196 ^ v5078)
   t76 = (v5207 ^ v5200)
   t77 = (v5227 - v5063)
   t78 = (v5209 | v5182)
   t79 = concat(extract<63:8>(v5256), ((v5261 == 1) ? 0x1 : 0x0))
   t80 = concat(extract<63:8>(v5256), (((v5261 == 1) ? 0x1 : 0x0) & 0x1))
   t81 = (v5274 ^ v5272)
   t82 = (v5276 * v5272)
   t83 = (v5287 >> 0x3c)
   t84 = (v5296 >> 0x20)
   t85 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t86 = (v5305 ^ v5283)
   t87 = (v5312 * v5272)
   t88 = (v5319 ^ v5078)
   t89 = concat(0x0, ((v5345 == 1) ? 0x1 : 0x0))
   t90 = (v5359 ^ v5357)
   t91 = (v5361 * v5357)
   t92 = (v5372 >> 0x3c)
   t93 = (v5381 >> 0x20)
   t94 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t95 = zext<?>(v5398)
   t96 = zext<?>(v5401)
   t97 = (v5390 ^ v5368)
   t98 = (v5422 * v5357)
   t99 = (v5429 ^ v5078)
  t100 = (v5433 - v5063)
  t101 = (v5440 - v5254)
  t102 = (v5469 + v5461)
  t103 = (v5471 * v5409)
  t104 = (v5448 + v5668)
  t105 = (v5683 + v5063)
  t106 = (v5693 - v5685)
  t107 = (v5916 - v5063)
  t108 = (v5918 - v5254)
  t109 = (v5926 - v5668)
  t110 = (v5950 + v5942)
  t111 = (v5685 + v2792)
  t112 = (v5976 + v5968)
  t113 = (v6117 * v6119)
  t114 = (v6210 * v6218)
  t115 = (v6200 - v6220)
  t116 = (v6243 + v6235)
  t117 = (v6235 - v6255)
  t118 = (v6278 + v6270)
  t119 = (v6280 * v6288)
  t120 = (v6288 | v6253)
  t121 = (v6325 - v6317)
  t122 = (v6335 + v6327)
  t123 = (v6337 * v6218)
  t124 = (v6345 + v6317)
  t125 = (v5909 - v6349)
  t126 = (v6365 + v6357)
  t127 = (v6270 - v6290)
  t128 = (v6383 + v6375)
  t129 = (v6407 + v6399)
  t130 = (v6447 - v6161)
  t131 = (v6449 + v6013)
  t132 = (v6121 - v6161)
  t133 = (v6465 * v6218)
  t134 = -(v6161)
  t135 = (v6481 - v6475)
  t136 = (v6489 * v6294)
  t137 = (v6457 - v6475)
  t138 = (v6501 - v6497)
  t139 = (v6517 + v6509)
  t140 = (v6475 + v6161)
  t141 = (v6527 + v6497)
  t142 = (v6581 - v6583)
  t143 = (v6593 | v6473)
  t144 = (v6585 * v6595)
  t145 = (v6602 + v6583)
  t146 = (v6445 - v6617)
  t147 = (v6627 + v6635)
  t148 = (v6643 * v6294)
  t149 = (v6655 - v6617)
  t150 = (v6657 - v6651)
  t151 = (v6651 + v6617)
  t152 = (v6777 * v6595)
  t153 = (v6785 - v6779)
  t154 = (v6803 + v6795)
  t155 = (v6769 - v6779)
  t156 = (v6805 * v6294)
  t157 = (v6813 + v6829)
  t158 = (v6821 - v6829)
  t159 = (v6978 * v6294)
  t160 = -(v7010)
  t161 = (v7002 + v7010)
  t162 = (v7030 + v7022)
  t163 = (v7067 * v6595)
  t164 = (v7081 - v7075)
  t165 = (v7089 * v6294)
  t166 = (v7097 + v7075)
  t167 = -(v7101)
  t168 = (v6349 + v2792)
  t169 = (v7156 + v7148)
  t170 = (v7193 + v6220)
  t171 = (v7201 + v6255)
  t172 = (v7209 + v6290)
  t173 = (v7241 + v7233)
  t174 = (v7243 + v5990)
  t175 = extract<63:56>(v2048)
  t176 = extract<55:48>(v2048)
  t177 = extract<47:40>(v2048)
  t178 = extract<39:32>(v2048)
  t179 = extract<31:24>(v2048)
  t180 = extract<23:16>(v2048)
  t181 = extract<15:8>(v2048)
  t182 = extract<63:56>(v2050)
  t183 = extract<55:48>(v2050)
  t184 = extract<47:40>(v2050)
  t185 = extract<39:32>(v2050)
  t186 = extract<31:24>(v2050)
  t187 = extract<23:16>(v2050)
  t188 = extract<15:8>(v2050)
  t189 = extract<63:56>(v2054)
  t190 = extract<55:48>(v2054)
  t191 = extract<47:40>(v2054)
  t192 = extract<39:32>(v2054)
  t193 = extract<31:24>(v2054)
  t194 = extract<23:16>(v2054)
  t195 = extract<15:8>(v2054)
  t196 = extract<63:56>(v2058)
  t197 = extract<55:48>(v2058)
  t198 = extract<47:40>(v2058)
  t199 = extract<39:32>(v2058)
  t200 = extract<31:24>(v2058)
  t201 = extract<23:16>(v2058)
  t202 = extract<15:8>(v2058)
  t203 = extract<63:56>(v2056)
  t204 = extract<55:48>(v2056)
  t205 = extract<47:40>(v2056)
  t206 = extract<39:32>(v2056)
  t207 = extract<31:24>(v2056)
  t208 = extract<23:16>(v2056)
  t209 = extract<15:8>(v2056)
  t210 = extract<63:56>(v2051)
  t211 = extract<55:48>(v2051)
  t212 = extract<47:40>(v2051)
  t213 = extract<39:32>(v2051)
  t214 = extract<31:24>(v2051)
  t215 = extract<23:16>(v2051)
  t216 = extract<15:8>(v2051)
  t217 = extract<63:56>(v2053)
  t218 = extract<55:48>(v2053)
  t219 = extract<47:40>(v2053)
  t220 = extract<39:32>(v2053)
  t221 = extract<31:24>(v2053)
  t222 = extract<23:16>(v2053)
  t223 = extract<15:8>(v2053)
  t224 = extract<63:56>(v2055)
  t225 = extract<55:48>(v2055)
  t226 = extract<47:40>(v2055)
  t227 = extract<39:32>(v2055)
  t228 = extract<31:24>(v2055)
  t229 = extract<23:16>(v2055)
  t230 = extract<15:8>(v2055)
  t231 = extract<63:56>(v2057)
  t232 = extract<55:48>(v2057)
  t233 = extract<47:40>(v2057)
  t234 = extract<39:32>(v2057)
  t235 = extract<31:24>(v2057)
  t236 = extract<23:16>(v2057)
  t237 = extract<15:8>(v2057)
  t238 = extract<63:56>(v2403)
  t239 = extract<55:48>(v2403)
  t240 = extract<47:40>(v2403)
  t241 = extract<39:32>(v2403)
  t242 = extract<31:24>(v2403)
  t243 = extract<23:16>(v2403)
  t244 = extract<15:8>(v2403)
  t245 = extract<63:56>(v2059)
  t246 = extract<55:48>(v2059)
  t247 = extract<47:40>(v2059)
  t248 = extract<39:32>(v2059)
  t249 = extract<31:24>(v2059)
  t250 = extract<23:16>(v2059)
  t251 = extract<15:8>(v2059)
  t252 = extract<63:56>(v2049)
  t253 = extract<55:48>(v2049)
  t254 = extract<47:40>(v2049)
  t255 = extract<39:32>(v2049)
  t256 = extract<31:24>(v2049)
  t257 = extract<23:16>(v2049)
  t258 = extract<15:8>(v2049)
  t259 = extract<63:56>(v2805)
  t260 = extract<55:48>(v2805)
  t261 = extract<47:40>(v2805)
  t262 = extract<39:32>(v2805)
  t263 = extract<31:24>(v2805)
  t264 = extract<23:16>(v2805)
  t265 = extract<15:8>(v2805)
  t266 = extract<63:56>(v2818)
  t267 = extract<55:48>(v2818)
  t268 = extract<47:40>(v2818)
  t269 = extract<39:32>(v2818)
  t270 = extract<31:24>(v2818)
  t271 = extract<23:16>(v2818)
  t272 = extract<15:8>(v2818)
  t273 = extract<63:56>(v2831)
  t274 = extract<55:48>(v2831)
  t275 = extract<47:40>(v2831)
  t276 = extract<39:32>(v2831)
  t277 = extract<31:24>(v2831)
  t278 = extract<23:16>(v2831)
  t279 = extract<15:8>(v2831)
  t280 = extract<63:56>(v2910)
  t281 = extract<55:48>(v2910)
  t282 = extract<47:40>(v2910)
  t283 = extract<39:32>(v2910)
  t284 = extract<31:24>(v2910)
  t285 = extract<23:16>(v2910)
  t286 = extract<15:8>(v2910)
  t287 = extract<63:56>(v2949)
  t288 = extract<55:48>(v2949)
  t289 = extract<47:40>(v2949)
  t290 = extract<39:32>(v2949)
  t291 = extract<31:24>(v2949)
  t292 = extract<23:16>(v2949)
  t293 = extract<15:8>(v2949)
  t294 = extract<63:56>(v2975)
  t295 = extract<55:48>(v2975)
  t296 = extract<47:40>(v2975)
  t297 = extract<39:32>(v2975)
  t298 = extract<31:24>(v2975)
  t299 = extract<23:16>(v2975)
  t300 = extract<15:8>(v2975)
  t301 = extract<63:56>(v2988)
  t302 = extract<55:48>(v2988)
  t303 = extract<47:40>(v2988)
  t304 = extract<39:32>(v2988)
  t305 = extract<31:24>(v2988)
  t306 = extract<23:16>(v2988)
  t307 = extract<15:8>(v2988)
  t308 = (extract<31:0>(v4897) & 0x1)
  t309 = extract<63:56>(v4900)
  t310 = extract<55:48>(v4900)
  t311 = extract<47:40>(v4900)
  t312 = extract<39:32>(v4900)
  t313 = extract<31:24>(v4899)
  t314 = extract<23:16>(v4899)
  t315 = extract<15:8>(v4899)
  t316 = extract<63:56>(v4971)
  t317 = extract<55:48>(v4971)
  t318 = extract<47:40>(v4971)
  t319 = extract<39:32>(v4971)
  t320 = extract<31:24>(v4971)
  t321 = extract<23:16>(v4971)
  t322 = extract<15:8>(v4971)
  t323 = (v5323 - v5330)
  t324 = (((v5261 == 1) ? 0x1 : 0x0) & 0x1)
  t325 = zext<?>(v5397)
  t326 = (extract<31:0>(v5355) & v5398)
  t327 = extract<63:56>(v5402)
  t328 = extract<55:48>(v5402)
  t329 = extract<47:40>(v5402)
  t330 = extract<39:32>(v5402)
  t331 = extract<31:24>(v5401)
  t332 = extract<23:16>(v5401)
  t333 = extract<15:8>(v5401)
  t334 = extract<63:56>(v5254)
  t335 = extract<55:48>(v5254)
  t336 = extract<47:40>(v5254)
  t337 = extract<39:32>(v5254)
  t338 = extract<31:24>(v5254)
  t339 = extract<23:16>(v5254)
  t340 = extract<15:8>(v5254)
  t341 = extract<63:56>(v5990)
  t342 = extract<55:48>(v5990)
  t343 = extract<47:40>(v5990)
  t344 = extract<39:32>(v5990)
  t345 = extract<31:24>(v5990)
  t346 = extract<23:16>(v5990)
  t347 = extract<15:8>(v5990)
  t348 = extract<63:56>(v6220)
  t349 = extract<55:48>(v6220)
  t350 = extract<47:40>(v6220)
  t351 = extract<39:32>(v6220)
  t352 = extract<31:24>(v6220)
  t353 = extract<23:16>(v6220)
  t354 = extract<15:8>(v6220)
  t355 = extract<63:56>(v6255)
  t356 = extract<55:48>(v6255)
  t357 = extract<47:40>(v6255)
  t358 = extract<39:32>(v6255)
  t359 = extract<31:24>(v6255)
  t360 = extract<23:16>(v6255)
  t361 = extract<15:8>(v6255)
  t362 = extract<63:56>(v6557)
  t363 = extract<55:48>(v6557)
  t364 = extract<47:40>(v6557)
  t365 = extract<39:32>(v6557)
  t366 = extract<31:24>(v6557)
  t367 = extract<23:16>(v6557)
  t368 = extract<15:8>(v6557)
  t369 = extract<63:56>(v6547)
  t370 = extract<55:48>(v6547)
  t371 = extract<47:40>(v6547)
  t372 = extract<39:32>(v6547)
  t373 = extract<31:24>(v6547)
  t374 = extract<23:16>(v6547)
  t375 = extract<15:8>(v6547)
  t376 = extract<63:56>(v6595)
  t377 = extract<55:48>(v6595)
  t378 = extract<47:40>(v6595)
  t379 = extract<39:32>(v6595)
  t380 = extract<31:24>(v6595)
  t381 = extract<23:16>(v6595)
  t382 = extract<15:8>(v6595)
  t383 = extract<63:56>(v6685)
  t384 = extract<55:48>(v6685)
  t385 = extract<47:40>(v6685)
  t386 = extract<39:32>(v6685)
  t387 = extract<31:24>(v6685)
  t388 = extract<23:16>(v6685)
  t389 = extract<15:8>(v6685)
  t390 = extract<63:56>(v6853)
  t391 = extract<55:48>(v6853)
  t392 = extract<47:40>(v6853)
  t393 = extract<39:32>(v6853)
  t394 = extract<31:24>(v6853)
  t395 = extract<23:16>(v6853)
  t396 = extract<15:8>(v6853)
  t397 = extract<63:56>(v7044)
  t398 = extract<55:48>(v7044)
  t399 = extract<47:40>(v7044)
  t400 = extract<39:32>(v7044)
  t401 = extract<31:24>(v7044)
  t402 = extract<23:16>(v7044)
  t403 = extract<15:8>(v7044)
  t404 = extract<63:56>(v7129)
  t405 = extract<55:48>(v7129)
  t406 = extract<47:40>(v7129)
  t407 = extract<39:32>(v7129)
  t408 = extract<31:24>(v7129)
  t409 = extract<23:16>(v7129)
  t410 = extract<15:8>(v7129)
  t411 = extract<63:56>(v7166)
  t412 = extract<55:48>(v7166)
  t413 = extract<47:40>(v7166)
  t414 = extract<39:32>(v7166)
  t415 = extract<31:24>(v7166)
  t416 = extract<23:16>(v7166)
  t417 = extract<15:8>(v7166)
  t418 = extract<7:0>(v7317)
  t419 = (0x2 * extract<7:0>(v7317))
  t420 = (0x3 * extract<7:0>(v7317))
  t421 = (0x4 * extract<7:0>(v7317))
  t422 = (0x5 * extract<7:0>(v7317))
  t423 = (0x6 * extract<7:0>(v7317))
  t424 = (0x7 * extract<7:0>(v7317))
  t425 = (0x8 * extract<7:0>(v7317))
  t426 = (0x9 * extract<7:0>(v7317))
  t427 = (0xa * extract<7:0>(v7317))
  t428 = (0xb * extract<7:0>(v7317))
  t429 = (0xc * extract<7:0>(v7317))
  t430 = (0xd * extract<7:0>(v7317))
  t431 = (0xe * extract<7:0>(v7317))
  t432 = (0xf * extract<7:0>(v7317))
  t433 = (0x10 * extract<7:0>(v7317))
  t434 = (0x11 * extract<7:0>(v7317))
  t435 = (0x12 * extract<7:0>(v7317))
  t436 = (0x13 * extract<7:0>(v7317))
  t437 = (0x14 * extract<7:0>(v7317))
  t438 = (0x15 * extract<7:0>(v7317))
  t439 = (0x16 * extract<7:0>(v7317))
  t440 = (0x17 * extract<7:0>(v7317))
  t441 = (0x18 * extract<7:0>(v7317))
  t442 = (0x19 * extract<7:0>(v7317))
  t443 = (0x1a * extract<7:0>(v7317))
  t444 = (0x1b * extract<7:0>(v7317))
  t445 = (0x1c * extract<7:0>(v7317))
  t446 = (0x1d * extract<7:0>(v7317))
  t447 = (0x1e * extract<7:0>(v7317))
  t448 = (0x1f * extract<7:0>(v7317))
  t449 = (0x20 * extract<7:0>(v7317))
  t450 = (0x21 * extract<7:0>(v7317))
  t451 = (0x22 * extract<7:0>(v7317))
  t452 = (0x23 * extract<7:0>(v7317))
  t453 = (0x24 * extract<7:0>(v7317))
  t454 = (0x25 * extract<7:0>(v7317))
  t455 = (0x26 * extract<7:0>(v7317))
  t456 = (0x27 * extract<7:0>(v7317))
  t457 = (0x28 * extract<7:0>(v7317))
  t458 = (0x29 * extract<7:0>(v7317))
  t459 = (0x2a * extract<7:0>(v7317))
  t460 = (0x2b * extract<7:0>(v7317))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140228a28: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1429da259: mov rbp, rsp
    rbp = v2770;

    // 0x1429da263: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1429da26e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1429da277: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1429da283: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1429da28c: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1429da2b3: mov r9, rcx
    r9 = v2872;

    // 0x1429da2b6: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1429da2c5: mov rcx, rax
    rcx = v2878;

    // 0x1429da2cb: mov rsi, rcx
    rsi = v2882;

    // 0x1429da2de: mov rsi, qword ptr [r12 + 0x88]
    rsi = v2058;

    // 0x1429da2ea: imul rdi, r9
    rdi = v2902;

    // 0x1429da2ee: mov r13, r9
    r13 = v2874;

    // 0x1429da2f4: mov r9, r8
    r9 = v2876;

    // 0x1429da2fa: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1429da302: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x1429da311: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1429da31d: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x1429da32c: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2049;

    // 0x1429da370: mov r14, rdi
    r14 = v3042;

    // 0x1429da386: mov r15, rdi
    r15 = v3063;

    // 0x1429da396: setb bl
    rbx = t1;

    // 0x1429da39c: mov rsi, rax
    rsi = v3079;

    // 0x1429da3af: or bl, r14b
    rbx = t1;

    // 0x1429da3b9: mov r10, r8
    r10 = v2947;

    // 0x1429da3bf: add rdx, rdi
    rdx = v3122;

    // 0x1429da3cc: mov rbx, r11
    rbx = v2844;

    // 0x1429da3fd: mov rdx, rax
    rdx = v3079;

    // 0x1429da417: add r11, rdi
    r11 = v3213;

    // 0x1429da437: imul rdx, r13
    rdx = v3248;

    // 0x1429da43f: mov rcx, r10
    rcx = v3120;

    // 0x1429da487: imul rdi, r15
    rdi = v3338;

    // 0x1429da4af: add r8, rcx
    r8 = v3420;

    // 0x1429da4d3: imul rdx, r13
    rdx = v3481;

    // 0x1429da4f7: imul rcx, r15
    rcx = v3520;

    // 0x1429da521: mov r8, rdx
    r8 = v3575;

    // 0x1429da528: mov r9, qword ptr [rbp - 0x68]
    r9 = v2962;

    // 0x1429da52c: mov rcx, r9
    rcx = v3589;

    // 0x1429da53d: mov rax, rcx
    rax = v3593;

    // 0x1429da543: mov rsi, rax
    rsi = v3604;

    // 0x1429da546: add r8, rdi
    r8 = v3583;

    // 0x1429da571: mov rax, r9
    rax = v3589;

    // 0x1429da584: mov r9, rdx
    r9 = v3684;

    // 0x1429da594: add rax, rsi
    rax = v3609;

    // 0x1429da5bf: mov rdx, rax
    rdx = v3699;

    // 0x1429da5cd: mov r12, rax
    r12 = v3699;

    // 0x1429da60f: mov rdi, rax
    rdi = v3699;

    // 0x1429da690: mov rax, qword ptr [rbp - 0x80]
    rax = v2937;

    // 0x1429da6b1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3140;

    // 0x1429da6bb: mov r15, qword ptr [rbp - 0x38]
    r15 = v3065;

    // 0x1429da6bf: imul rsi, r15
    rsi = v4117;

    // 0x1429da6e8: add rax, rdi
    rax = v4178;

    // 0x1429da6f9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2962;

    // 0x1429da6fd: mov rdi, rsi
    rdi = v4211;

    // 0x1429da700: xor rdi, rax
    rdi = v4209;

    // 0x1429da707: mov rcx, rdi
    rcx = v4222;

    // 0x1429da70e: mov r11, rdi
    r11 = v4222;

    // 0x1429da722: mov r9, rsi
    r9 = v4211;

    // 0x1429da725: mov r10, rsi
    r10 = v4211;

    // 0x1429da728: xor r9, r8
    r9 = v4251;

    // 0x1429da72f: mov rcx, r9
    rcx = v4264;

    // 0x1429da736: mov rsi, r9
    rsi = v4264;

    // 0x1429da758: mov r8, r10
    r8 = v4255;

    // 0x1429da75b: xor r8, rdi
    r8 = v4315;

    // 0x1429da762: mov rcx, r8
    rcx = v4326;

    // 0x1429da769: mov rax, r8
    rax = v4326;

    // 0x1429da787: mov r8, r10
    r8 = v4255;

    // 0x1429da78a: xor r8, rdi
    r8 = v4373;

    // 0x1429da791: mov rcx, r8
    rcx = v4384;

    // 0x1429da798: mov r9, r8
    r9 = v4384;

    // 0x1429da7ed: mov r9, r10
    r9 = v4255;

    // 0x1429da7f0: xor r9, r8
    r9 = v4493;

    // 0x1429da7f7: mov rcx, r9
    rcx = v4504;

    // 0x1429da7fe: mov r10, r9
    r10 = v4504;

    // 0x1429da829: mov r14, rcx
    r14 = v4565;

    // 0x1429da83a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2831;

    // 0x1429da83e: mov r9, rsi
    r9 = v4587;

    // 0x1429da841: xor r9, rdi
    r9 = t2;

    // 0x1429da844: imul r9, rdi
    r9 = t3;

    // 0x1429da848: mov rcx, r9
    rcx = v4598;

    // 0x1429da84b: shr rcx, 0x3c
    rcx = t4;

    // 0x1429da84f: mov r8, r9
    r8 = v4598;

    // 0x1429da852: shr r8, 0x20
    r8 = t5;

    // 0x1429da856: shr r8, cl
    r8 = t6;

    // 0x1429da863: mov r11, rsi
    r11 = v4587;

    // 0x1429da866: mov rbx, rsi
    rbx = v4587;

    // 0x1429da869: xor r11, r10
    r11 = t7;

    // 0x1429da86c: imul r11, r10
    r11 = t8;

    // 0x1429da870: mov rcx, r11
    rcx = v4640;

    // 0x1429da873: shr rcx, 0x3c
    rcx = t9;

    // 0x1429da877: mov rsi, r11
    rsi = v4640;

    // 0x1429da87a: shr rsi, 0x20
    rsi = t10;

    // 0x1429da87e: shr rsi, cl
    rsi = t11;

    // 0x1429da881: xor r8, r9
    r8 = t12;

    // 0x1429da884: imul r8, rdi
    r8 = t13;

    // 0x1429da888: xor rsi, r11
    rsi = t14;

    // 0x1429da88b: imul rsi, r10
    rsi = t15;

    // 0x1429da88f: xor r8, rsi
    r8 = t16;

    // 0x1429da89c: xor rdi, r8
    rdi = t17;

    // 0x1429da8a9: mov r9, rbx
    r9 = v4631;

    // 0x1429da8ac: xor r9, r8
    r9 = t18;

    // 0x1429da8af: imul r9, r8
    r9 = t19;

    // 0x1429da8b3: mov rcx, r9
    rcx = v4718;

    // 0x1429da8b6: shr rcx, 0x3c
    rcx = t20;

    // 0x1429da8ba: mov r10, r9
    r10 = v4718;

    // 0x1429da8bd: shr r10, 0x20
    r10 = t21;

    // 0x1429da8c1: shr r10, cl
    r10 = t22;

    // 0x1429da8c4: xor r10, r9
    r10 = t23;

    // 0x1429da8c7: imul r10, r8
    r10 = t24;

    // 0x1429da8cb: xor r10, rsi
    r10 = t25;

    // 0x1429da8d8: xor r8, r10
    r8 = t26;

    // 0x1429da8e5: mov r10, rbx
    r10 = v4631;

    // 0x1429da8e8: xor r10, r9
    r10 = t27;

    // 0x1429da8eb: imul r10, r9
    r10 = t28;

    // 0x1429da8ef: mov rcx, r10
    rcx = v4785;

    // 0x1429da8f2: shr rcx, 0x3c
    rcx = t29;

    // 0x1429da8f6: mov r11, r10
    r11 = v4785;

    // 0x1429da8f9: shr r11, 0x20
    r11 = t30;

    // 0x1429da8fd: shr r11, cl
    r11 = t31;

    // 0x1429da900: or r8, rdi
    r8 = t32;

    // 0x1429da903: xor r11, r10
    r11 = t33;

    // 0x1429da906: imul r11, r9
    r11 = t34;

    // 0x1429da90a: xor r11, rsi
    r11 = t35;

    // 0x1429da917: xor rcx, r11
    rcx = t36;

    // 0x1429da920: mov r9, qword ptr [rbp - 0x28]
    r9 = v2927;

    // 0x1429da935: sub r11, rax
    r11 = v4874;

    // 0x1429da938: imul r11, rdi
    r11 = v4876;

    // 0x1429da93c: or rcx, r8
    rcx = t37;

    // 0x1429da944: sete cl
    rcx = t38;

    // 0x1429da947: and ecx, r9d
    rcx = t39;

    // 0x1429da94a: mov r9, rcx
    r9 = v4900;

    // 0x1429da95b: mov r8, rbx
    r8 = v4631;

    // 0x1429da95e: xor r8, rdi
    r8 = t40;

    // 0x1429da961: imul r8, rdi
    r8 = t41;

    // 0x1429da965: mov rcx, r8
    rcx = v4931;

    // 0x1429da968: shr rcx, 0x3c
    rcx = t42;

    // 0x1429da96c: mov r10, r8
    r10 = v4931;

    // 0x1429da96f: shr r10, 0x20
    r10 = t43;

    // 0x1429da973: shr r10, cl
    r10 = t44;

    // 0x1429da976: xor r10, r8
    r10 = t45;

    // 0x1429da979: imul r10, rdi
    r10 = t46;

    // 0x1429da97d: xor r10, rsi
    r10 = t47;

    // 0x1429da987: add r11, rax
    r11 = v4884;

    // 0x1429da98a: mov rcx, r10
    rcx = v4971;

    // 0x1429da98d: sub rcx, r11
    rcx = t48;

    // 0x1429da99a: add r13, rcx
    r13 = t49;

    // 0x1429da9a7: mov r12, qword ptr [rbp - 0x48]
    r12 = v2910;

    // 0x1429da9ab: mov r8, r12
    r8 = v5019;

    // 0x1429da9ae: xor r8, rdi
    r8 = t50;

    // 0x1429da9b1: imul r8, rdi
    r8 = t51;

    // 0x1429da9b5: mov rcx, r8
    rcx = v5030;

    // 0x1429da9b8: shr rcx, 0x3c
    rcx = t52;

    // 0x1429da9bc: mov rsi, r8
    rsi = v5030;

    // 0x1429da9bf: shr rsi, 0x20
    rsi = t53;

    // 0x1429da9c3: shr rsi, cl
    rsi = t54;

    // 0x1429da9c6: imul r13, r9
    r13 = t55;

    // 0x1429da9ca: add r13, r11
    r13 = t56;

    // 0x1429da9cd: xor rsi, r8
    rsi = t57;

    // 0x1429da9d0: imul rsi, rdi
    rsi = t58;

    // 0x1429da9de: mov r9, r12
    r9 = v5019;

    // 0x1429da9e1: xor r9, r8
    r9 = t59;

    // 0x1429da9e4: imul r9, r8
    r9 = t60;

    // 0x1429da9e8: mov rcx, r9
    rcx = v5093;

    // 0x1429da9eb: shr rcx, 0x3c
    rcx = t61;

    // 0x1429da9ef: mov rdi, r9
    rdi = v5093;

    // 0x1429da9f2: shr rdi, 0x20
    rdi = t62;

    // 0x1429da9f6: shr rdi, cl
    rdi = t63;

    // 0x1429da9f9: xor rdi, r9
    rdi = t64;

    // 0x1429da9fc: imul rdi, r8
    rdi = t65;

    // 0x1429daa00: xor rdi, rsi
    rdi = t66;

    // 0x1429daa0d: mov r9, r12
    r9 = v5019;

    // 0x1429daa10: xor r9, r8
    r9 = t67;

    // 0x1429daa13: imul r9, r8
    r9 = t68;

    // 0x1429daa17: mov rcx, r9
    rcx = v5151;

    // 0x1429daa1a: shr rcx, 0x3c
    rcx = t69;

    // 0x1429daa1e: mov r10, r9
    r10 = v5151;

    // 0x1429daa21: shr r10, 0x20
    r10 = t70;

    // 0x1429daa25: shr r10, cl
    r10 = t71;

    // 0x1429daa32: xor rcx, rdi
    rcx = t72;

    // 0x1429daa35: xor r10, r9
    r10 = t73;

    // 0x1429daa38: imul r10, r8
    r10 = t74;

    // 0x1429daa3c: xor r10, rsi
    r10 = t75;

    // 0x1429daa49: xor rdi, r10
    rdi = t76;

    // 0x1429daa4c: mov r8, r15
    r8 = v4144;

    // 0x1429daa5e: sub rax, r13
    rax = t77;

    // 0x1429daa6c: imul rax, r9
    rax = v5229;

    // 0x1429daa70: mov r14, rax
    r14 = v5250;

    // 0x1429daa73: or rdi, rcx
    rdi = t78;

    // 0x1429daa76: sete dil
    rdi = t79;

    // 0x1429daa7a: and dil, r8b
    rdi = t80;

    // 0x1429daa87: mov r9, r12
    r9 = v5019;

    // 0x1429daa8a: xor r9, r8
    r9 = t81;

    // 0x1429daa8d: imul r9, r8
    r9 = t82;

    // 0x1429daa91: mov rcx, r9
    rcx = v5283;

    // 0x1429daa94: shr rcx, 0x3c
    rcx = t83;

    // 0x1429daa98: mov r11, r9
    r11 = v5283;

    // 0x1429daa9b: shr r11, 0x20
    r11 = t84;

    // 0x1429daa9f: shr r11, cl
    r11 = t85;

    // 0x1429daaa2: xor r11, r9
    r11 = t86;

    // 0x1429daaa5: imul r11, r8
    r11 = t87;

    // 0x1429daaa9: xor r11, rsi
    r11 = t88;

    // 0x1429daac6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3443;

    // 0x1429daace: sete r9b
    r9 = t89;

    // 0x1429daad2: mov rbx, r9
    rbx = v5353;

    // 0x1429daadf: mov r10, r12
    r10 = v5019;

    // 0x1429daae2: xor r10, r8
    r10 = t90;

    // 0x1429daae5: imul r10, r8
    r10 = t91;

    // 0x1429daae9: mov rcx, r10
    rcx = v5368;

    // 0x1429daaec: shr rcx, 0x3c
    rcx = t92;

    // 0x1429daaf0: mov r9, r10
    r9 = v5368;

    // 0x1429daaf3: shr r9, 0x20
    r9 = t93;

    // 0x1429daaf7: shr r9, cl
    r9 = t94;

    // 0x1429daafa: movzx ecx, dil
    rcx = t95;

    // 0x1429daafe: and ebx, ecx
    rbx = t96;

    // 0x1429dab00: mov rax, rbx
    rax = v5402;

    // 0x1429dab07: xor r9, r10
    r9 = t97;

    // 0x1429dab0a: imul r9, r8
    r9 = t98;

    // 0x1429dab0e: xor r9, rsi
    r9 = t99;

    // 0x1429dab11: sub r9, r13
    r9 = t100;

    // 0x1429dab14: mov r12, r14
    r12 = v5254;

    // 0x1429dab1b: sub r9, r14
    r9 = t101;

    // 0x1429dab28: add rsi, r9
    rsi = t102;

    // 0x1429dab35: mov r10, r11
    r10 = v5351;

    // 0x1429dab38: mov r8, r11
    r8 = v5351;

    // 0x1429dab3b: xor r8, rdi
    r8 = v5479;

    // 0x1429dab42: mov rcx, r8
    rcx = v5492;

    // 0x1429dab49: mov r9, r8
    r9 = v5492;

    // 0x1429dab5d: mov rbx, r10
    rbx = v5481;

    // 0x1429dab60: xor rbx, r11
    rbx = v5521;

    // 0x1429dab67: mov rcx, rbx
    rcx = v5532;

    // 0x1429dab6e: mov r14, rbx
    r14 = v5532;

    // 0x1429daba0: mov r11, r10
    r11 = v5481;

    // 0x1429daba3: mov r15, r10
    r15 = v5481;

    // 0x1429daba6: xor r11, r8
    r11 = v5599;

    // 0x1429dabad: mov rcx, r11
    rcx = v5612;

    // 0x1429dabb4: mov rbx, r11
    rbx = v5612;

    // 0x1429dabd5: imul rsi, rax
    rsi = t103;

    // 0x1429dabdc: mov r10, qword ptr [rbp - 8]
    r10 = v3044;

    // 0x1429dabe3: lea r11, [r12 + rsi]
    r11 = t104;

    // 0x1429dabe7: add r11, r13
    r11 = t105;

    // 0x1429dabf4: sub rbx, r11
    rbx = t106;

    // 0x1429dac14: mov r14, r15
    r14 = v5603;

    // 0x1429dac17: mov rax, r15
    rax = v5603;

    // 0x1429dac1e: xor r14, r8
    r14 = v5729;

    // 0x1429dac25: mov rcx, r14
    rcx = v5753;

    // 0x1429dac2c: mov r12, r14
    r12 = v5753;

    // 0x1429dac40: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3611;

    // 0x1429dac44: mov r15, qword ptr [rbp - 0x40]
    r15 = v4190;

    // 0x1429dac74: mov rdi, rdx
    rdi = v5840;

    // 0x1429dac85: xor rax, rdx
    rax = v5860;

    // 0x1429dac8c: mov rcx, rax
    rcx = v5869;

    // 0x1429dac93: mov r14, rax
    r14 = v5869;

    // 0x1429daca7: mov rcx, r14
    rcx = v5909;

    // 0x1429dacaa: sub rcx, r13
    rcx = t107;

    // 0x1429dacad: sub rcx, qword ptr [rbp - 0x30]
    rcx = t108;

    // 0x1429dacb1: sub rcx, rsi
    rcx = t109;

    // 0x1429dacb4: sub rcx, rbx
    rcx = v5934;

    // 0x1429dacc1: add rax, rcx
    rax = t110;

    // 0x1429dacc4: add r11, qword ptr [rbp - 0x90]
    r11 = t111;

    // 0x1429daccb: add r11, rbx
    r11 = v5960;

    // 0x1429dacd8: add rcx, r11
    rcx = t112;

    // 0x1429dacdf: add rcx, rax
    rcx = v5978;

    // 0x1429dacf0: mov rax, qword ptr [rbp - 0x10]
    rax = v3140;

    // 0x1429dad3f: mov rax, qword ptr [rbp - 0x88]
    rax = v3003;

    // 0x1429dad53: mov r12, qword ptr [rbp - 0x58]
    r12 = v2805;

    // 0x1429dad57: imul r8, r12
    r8 = t113;

    // 0x1429dad5b: sub r12, rax
    r12 = v6119;

    // 0x1429dad5e: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4565;

    // 0x1429dad62: mov rcx, rdx
    rcx = v6133;

    // 0x1429dad65: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4856;

    // 0x1429dad69: or rcx, rsi
    rcx = v6137;

    // 0x1429dad70: imul r12, rcx
    r12 = v6125;

    // 0x1429dad74: add r12, rax
    r12 = v6157;

    // 0x1429dad8f: add rax, rcx
    rax = v6175;

    // 0x1429dad92: imul rax, rsi
    rax = v6177;

    // 0x1429dadaa: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4900;

    // 0x1429dadae: imul rax, rdi
    rax = t114;

    // 0x1429dadb6: sub rcx, rax
    rcx = t115;

    // 0x1429dadc3: add r9, rcx
    r9 = t116;

    // 0x1429dadc6: mov rax, qword ptr [rbp - 0xb8]
    rax = v5237;

    // 0x1429dadcd: imul r9, rax
    r9 = v6245;

    // 0x1429dadd8: sub rcx, r9
    rcx = t117;

    // 0x1429dade5: add r13, rcx
    r13 = t118;

    // 0x1429dade8: mov r11, qword ptr [rbp - 0x38]
    r11 = v5402;

    // 0x1429dadec: imul r13, r11
    r13 = t119;

    // 0x1429dadf0: or r11, rax
    r11 = t120;

    // 0x1429dadfd: mov rax, qword ptr [rbp - 0x50]
    rax = v4449;

    // 0x1429dae04: imul r9, rsi
    r9 = v6305;

    // 0x1429dae0b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4971;

    // 0x1429dae12: sub rax, r9
    rax = t121;

    // 0x1429dae1f: add r10, rax
    r10 = t122;

    // 0x1429dae22: imul r10, rdi
    r10 = t123;

    // 0x1429dae26: add r10, r9
    r10 = t124;

    // 0x1429dae29: sub r14, r10
    r14 = t125;

    // 0x1429dae36: add r15, r14
    r15 = t126;

    // 0x1429dae39: sub rcx, r13
    rcx = t127;

    // 0x1429dae46: add rbx, rcx
    rbx = t128;

    // 0x1429dae49: mov rax, qword ptr [rbp - 0x48]
    rax = v5703;

    // 0x1429dae51: sub rcx, rbx
    rcx = v6375;

    // 0x1429dae5e: add rdx, rcx
    rdx = t129;

    // 0x1429dae61: mov r14, qword ptr [rbp - 0x40]
    r14 = v5840;

    // 0x1429dae71: or r14, rax
    r14 = v6393;

    // 0x1429dae74: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3120;

    // 0x1429dae7b: mov rax, rsi
    rax = v6445;

    // 0x1429dae7e: sub rax, r12
    rax = t130;

    // 0x1429dae81: add rax, qword ptr [rbp - 0x30]
    rax = t131;

    // 0x1429dae85: sub r8, r12
    r8 = t132;

    // 0x1429dae88: mov r9, rdi
    r9 = v6218;

    // 0x1429dae8b: imul r8, rdi
    r8 = t133;

    // 0x1429dae8f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5603;

    // 0x1429dae93: sub rcx, r12
    rcx = t134;

    // 0x1429dae96: sub rcx, r8
    rcx = t135;

    // 0x1429dae99: imul rcx, r11
    rcx = t136;

    // 0x1429dae9d: sub rax, r8
    rax = t137;

    // 0x1429daea0: sub rax, rcx
    rax = t138;

    // 0x1429daead: add rdx, rax
    rdx = t139;

    // 0x1429daeb0: add r8, r12
    r8 = t140;

    // 0x1429daeb3: add r8, rcx
    r8 = t141;

    // 0x1429daeba: add r8, rdx
    r8 = v6535;

    // 0x1429daebd: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1429daec4: mov rax, qword ptr [rbp - 0x18]
    rax = v5990;

    // 0x1429daed1: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2818;

    // 0x1429daed8: mov rax, qword ptr [rbp - 0xe0]
    rax = v2975;

    // 0x1429daedf: sub rdx, rax
    rdx = t142;

    // 0x1429daee2: mov rdi, qword ptr [rbp - 8]
    rdi = v6139;

    // 0x1429daee6: or rdi, r9
    rdi = t143;

    // 0x1429daee9: imul rdx, rdi
    rdx = t144;

    // 0x1429daef1: add rdx, rax
    rdx = t145;

    // 0x1429daf05: sub rsi, rdx
    rsi = t146;

    // 0x1429daf08: add rax, rsi
    rax = t147;

    // 0x1429daf0b: imul rax, r11
    rax = t148;

    // 0x1429daf0f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1429daf13: sub rcx, rdx
    rcx = t149;

    // 0x1429daf16: sub rcx, rax
    rcx = t150;

    // 0x1429daf19: add rax, rdx
    rax = t151;

    // 0x1429daf20: add rax, rcx
    rax = v6673;

    // 0x1429daf28: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3003;

    // 0x1429daf2f: mov rax, rsi
    rax = v6704;

    // 0x1429daf43: mov rcx, rsi
    rcx = v6704;

    // 0x1429daf57: or rcx, rax
    rcx = v6753;

    // 0x1429daf5a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2949;

    // 0x1429daf61: sub rsi, rcx
    rsi = v6767;

    // 0x1429daf64: mov rax, rsi
    rax = v6769;

    // 0x1429daf67: imul rax, rdi
    rax = t152;

    // 0x1429daf6b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6053;

    // 0x1429daf72: sub rdi, rcx
    rdi = v6783;

    // 0x1429daf75: mov rdx, rcx
    rdx = v6760;

    // 0x1429daf78: sub rdi, rax
    rdi = t153;

    // 0x1429daf85: add rcx, rdi
    rcx = t154;

    // 0x1429daf88: add rdx, rax
    rdx = v6779;

    // 0x1429daf8b: sub rsi, rax
    rsi = t155;

    // 0x1429daf8e: imul rcx, r11
    rcx = t156;

    // 0x1429daf92: add rdx, rcx
    rdx = t157;

    // 0x1429daf95: sub rsi, rcx
    rsi = t158;

    // 0x1429daf9c: add rsi, rdx
    rsi = v6833;

    // 0x1429dafb1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v4565;

    // 0x1429dafc3: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2962;

    // 0x1429dafcb: mov r9, qword ptr [rbp - 0xa0]
    r9 = v6073;

    // 0x1429dafe6: add r9, rdi
    r9 = v6888;

    // 0x1429dafec: add rcx, r8
    rcx = v6920;

    // 0x1429dafef: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6928;

    // 0x1429daff4: add rdi, rcx
    rdi = v6936;

    // 0x1429daffa: mov rax, rdx
    rax = v6948;

    // 0x1429db005: sub r8, rax
    r8 = v6962;

    // 0x1429db008: add r8, qword ptr [rbp - 0xc8]
    r8 = v4079;

    // 0x1429db012: sub rdx, rax
    rdx = v6948;

    // 0x1429db015: add rcx, rax
    rcx = v6986;

    // 0x1429db018: imul r8, r11
    r8 = t159;

    // 0x1429db01c: sub rdx, r8
    rdx = t160;

    // 0x1429db01f: add rcx, r8
    rcx = t161;

    // 0x1429db02c: add rax, rcx
    rax = t162;

    // 0x1429db033: add rax, rdx
    rax = v7032;

    // 0x1429db03e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2988;

    // 0x1429db045: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5603;

    // 0x1429db049: sub rcx, rdx
    rcx = v7063;

    // 0x1429db04c: imul rcx, qword ptr [rbp - 8]
    rcx = t163;

    // 0x1429db051: mov rax, qword ptr [rbp - 0x60]
    rax = v2831;

    // 0x1429db055: sub rax, rdx
    rax = v7079;

    // 0x1429db058: sub rax, rcx
    rax = t164;

    // 0x1429db05b: imul rax, r11
    rax = t165;

    // 0x1429db05f: add rax, rcx
    rax = t166;

    // 0x1429db062: add rdx, rax
    rdx = v7101;

    // 0x1429db065: neg rax
    rax = t167;

    // 0x1429db06c: add rax, rdx
    rax = v7109;

    // 0x1429db077: add r10, qword ptr [rbp - 0x90]
    r10 = t168;

    // 0x1429db088: add rax, r10
    rax = t169;

    // 0x1429db08b: add rax, r15
    rax = v7158;

    // 0x1429db096: add rsi, qword ptr [rbp - 0x80]
    rsi = v2937;

    // 0x1429db09e: add rsi, qword ptr [rbp - 0x58]
    rsi = t170;

    // 0x1429db0a2: add rsi, qword ptr [rbp - 0x98]
    rsi = t171;

    // 0x1429db0a9: add rsi, r13
    rsi = t172;

    // 0x1429db0ac: add rsi, rbx
    rsi = v7217;

    // 0x1429db0af: add rsi, qword ptr [rbp - 0x50]
    rsi = v7225;

    // 0x1429db0bd: add rax, rsi
    rax = t173;

    // 0x1429db0c0: add rax, qword ptr [rbp - 0x18]
    rax = t174;

    // 0x1429db0cb: pop rbp
    rbp = v2057;

    // 0x1403ea7f5: mov rsp, r12
    rsp = v6555;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6547;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6685;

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
    r9 = v6853;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7044;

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
    rdx = v7129;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403ea805: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t175;
    *(uint8_t*)0x7fff001fee4e = t176;
    *(uint8_t*)0x7fff001fee4d = t177;
    *(uint8_t*)0x7fff001fee4c = t178;
    *(uint8_t*)0x7fff001fee4b = t179;
    *(uint8_t*)0x7fff001fee4a = t180;
    *(uint8_t*)0x7fff001fee49 = t181;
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
    *(uint8_t*)0x7fff001fee77 = t182;
    *(uint8_t*)0x7fff001fee76 = t183;
    *(uint8_t*)0x7fff001fee75 = t184;
    *(uint8_t*)0x7fff001fee74 = t185;
    *(uint8_t*)0x7fff001fee73 = t186;
    *(uint8_t*)0x7fff001fee72 = t187;
    *(uint8_t*)0x7fff001fee71 = t188;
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
    *(uint8_t*)0x7fff001fee97 = t189;
    *(uint8_t*)0x7fff001fee96 = t190;
    *(uint8_t*)0x7fff001fee95 = t191;
    *(uint8_t*)0x7fff001fee94 = t192;
    *(uint8_t*)0x7fff001fee93 = t193;
    *(uint8_t*)0x7fff001fee92 = t194;
    *(uint8_t*)0x7fff001fee91 = t195;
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
    *(uint8_t*)0x7fff001feecf = t196;
    *(uint8_t*)0x7fff001feece = t197;
    *(uint8_t*)0x7fff001feecd = t198;
    *(uint8_t*)0x7fff001feecc = t199;
    *(uint8_t*)0x7fff001feecb = t200;
    *(uint8_t*)0x7fff001feeca = t201;
    *(uint8_t*)0x7fff001feec9 = t202;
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
    *(uint8_t*)0x7fff001fee27 = t203;
    *(uint8_t*)0x7fff001fee26 = t204;
    *(uint8_t*)0x7fff001fee25 = t205;
    *(uint8_t*)0x7fff001fee24 = t206;
    *(uint8_t*)0x7fff001fee23 = t207;
    *(uint8_t*)0x7fff001fee22 = t208;
    *(uint8_t*)0x7fff001fee21 = t209;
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
    *(uint8_t*)0x7fff001fef2f = t210;
    *(uint8_t*)0x7fff001fef2e = t211;
    *(uint8_t*)0x7fff001fef2d = t212;
    *(uint8_t*)0x7fff001fef2c = t213;
    *(uint8_t*)0x7fff001fef2b = t214;
    *(uint8_t*)0x7fff001fef2a = t215;
    *(uint8_t*)0x7fff001fef29 = t216;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t217;
    *(uint8_t*)0x7fff001fef3e = t218;
    *(uint8_t*)0x7fff001fef3d = t219;
    *(uint8_t*)0x7fff001fef3c = t220;
    *(uint8_t*)0x7fff001fef3b = t221;
    *(uint8_t*)0x7fff001fef3a = t222;
    *(uint8_t*)0x7fff001fef39 = t223;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t224;
    *(uint8_t*)0x7fff001fef46 = t225;
    *(uint8_t*)0x7fff001fef45 = t226;
    *(uint8_t*)0x7fff001fef44 = t227;
    *(uint8_t*)0x7fff001fef43 = t228;
    *(uint8_t*)0x7fff001fef42 = t229;
    *(uint8_t*)0x7fff001fef41 = t230;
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
    *(uint8_t*)0x7fff001fef67 = t231;
    *(uint8_t*)0x7fff001fef66 = t232;
    *(uint8_t*)0x7fff001fef65 = t233;
    *(uint8_t*)0x7fff001fef64 = t234;
    *(uint8_t*)0x7fff001fef63 = t235;
    *(uint8_t*)0x7fff001fef62 = t236;
    *(uint8_t*)0x7fff001fef61 = t237;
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
    *(uint8_t*)0x7fff001fef97 = t238;
    *(uint8_t*)0x7fff001fef96 = t239;
    *(uint8_t*)0x7fff001fef95 = t240;
    *(uint8_t*)0x7fff001fef94 = t241;
    *(uint8_t*)0x7fff001fef93 = t242;
    *(uint8_t*)0x7fff001fef92 = t243;
    *(uint8_t*)0x7fff001fef91 = t244;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t245;
    *(uint8_t*)0x7fff001fef9e = t246;
    *(uint8_t*)0x7fff001fef9d = t247;
    *(uint8_t*)0x7fff001fef9c = t248;
    *(uint8_t*)0x7fff001fef9b = t249;
    *(uint8_t*)0x7fff001fef9a = t250;
    *(uint8_t*)0x7fff001fef99 = t251;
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
    *(uint8_t*)0x7fff001fefb7 = t252;
    *(uint8_t*)0x7fff001fefb6 = t253;
    *(uint8_t*)0x7fff001fefb5 = t254;
    *(uint8_t*)0x7fff001fefb4 = t255;
    *(uint8_t*)0x7fff001fefb3 = t256;
    *(uint8_t*)0x7fff001fefb2 = t257;
    *(uint8_t*)0x7fff001fefb1 = t258;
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

    // 0x14039321a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140228a39: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140228a4a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429da258: push rbp
    *(uint8_t*)0x7fff001fee37 = t231;
    *(uint8_t*)0x7fff001fee36 = t232;
    *(uint8_t*)0x7fff001fee35 = t233;
    *(uint8_t*)0x7fff001fee34 = t234;
    *(uint8_t*)0x7fff001fee33 = t235;
    *(uint8_t*)0x7fff001fee32 = t236;
    *(uint8_t*)0x7fff001fee31 = t237;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1429da267: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x74;
    *(uint8_t*)0x7fff001feda6 = 0x95;
    *(uint8_t*)0x7fff001feda5 = 0x1;
    *(uint8_t*)0x7fff001feda4 = 0x7e;
    *(uint8_t*)0x7fff001feda3 = 0xd7;
    *(uint8_t*)0x7fff001feda2 = 0xc5;
    *(uint8_t*)0x7fff001feda1 = 0x1e;
    *(uint64_t*)0x7fff001feda0 = v2792;

    // 0x1429da273: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t259;
    *(uint8_t*)0x7fff001fedde = t260;
    *(uint8_t*)0x7fff001feddd = t261;
    *(uint8_t*)0x7fff001feddc = t262;
    *(uint8_t*)0x7fff001feddb = t263;
    *(uint8_t*)0x7fff001fedda = t264;
    *(uint8_t*)0x7fff001fedd9 = t265;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1429da27c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t266;
    *(uint8_t*)0x7fff001fed46 = t267;
    *(uint8_t*)0x7fff001fed45 = t268;
    *(uint8_t*)0x7fff001fed44 = t269;
    *(uint8_t*)0x7fff001fed43 = t270;
    *(uint8_t*)0x7fff001fed42 = t271;
    *(uint8_t*)0x7fff001fed41 = t272;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x1429da288: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t273;
    *(uint8_t*)0x7fff001fedd6 = t274;
    *(uint8_t*)0x7fff001fedd5 = t275;
    *(uint8_t*)0x7fff001fedd4 = t276;
    *(uint8_t*)0x7fff001fedd3 = t277;
    *(uint8_t*)0x7fff001fedd2 = t278;
    *(uint8_t*)0x7fff001fedd1 = t279;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1429da2ad: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa914e6980bd58210;

    // 0x1429da2e6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t280;
    *(uint8_t*)0x7fff001fedee = t281;
    *(uint8_t*)0x7fff001feded = t282;
    *(uint8_t*)0x7fff001fedec = t283;
    *(uint8_t*)0x7fff001fedeb = t284;
    *(uint8_t*)0x7fff001fedea = t285;
    *(uint8_t*)0x7fff001fede9 = t286;
    *(uint64_t*)0x7fff001fede8 = v2910;

    // 0x1429da30a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t287;
    *(uint8_t*)0x7fff001fed4e = t288;
    *(uint8_t*)0x7fff001fed4d = t289;
    *(uint8_t*)0x7fff001fed4c = t290;
    *(uint8_t*)0x7fff001fed4b = t291;
    *(uint8_t*)0x7fff001fed4a = t292;
    *(uint8_t*)0x7fff001fed49 = t293;
    *(uint64_t*)0x7fff001fed48 = v2949;

    // 0x1429da319: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2962;

    // 0x1429da325: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t294;
    *(uint8_t*)0x7fff001fed56 = t295;
    *(uint8_t*)0x7fff001fed55 = t296;
    *(uint8_t*)0x7fff001fed54 = t297;
    *(uint8_t*)0x7fff001fed53 = t298;
    *(uint8_t*)0x7fff001fed52 = t299;
    *(uint8_t*)0x7fff001fed51 = t300;
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x1429da334: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t301;
    *(uint8_t*)0x7fff001fed3e = t302;
    *(uint8_t*)0x7fff001fed3d = t303;
    *(uint8_t*)0x7fff001fed3c = t304;
    *(uint8_t*)0x7fff001fed3b = t305;
    *(uint8_t*)0x7fff001fed3a = t306;
    *(uint8_t*)0x7fff001fed39 = t307;
    *(uint64_t*)0x7fff001fed38 = v2988;

    // 0x1429da349: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v3003;

    // 0x1429da369: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xfbe35ea77dd88266;

    // 0x1429da37f: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x415d93180d0437c8;

    // 0x1429da393: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x415d93180d0437c7;

    // 0x1429da3ec: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf0;
    *(uint64_t*)0x7fff001ff020 = v3159;

    // 0x1429da43b: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v2927;

    // 0x1429da442: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xf0;
    *(uint64_t*)0x7fff001fed58 = v3120;

    // 0x1429da449: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2937;

    // 0x1429da483: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v3065;

    // 0x1429da4a7: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3044;

    // 0x1429da4b2: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3443;

    // 0x1429da549: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v3611;

    // 0x1429da552: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v3140;

    // 0x1429da5c6: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x7f;
    *(uint8_t*)0x7fff001fed64 = 0xff;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x1f;
    *(uint8_t*)0x7fff001fed61 = 0xee;
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1429da5dd: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da5e5: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da628: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da62e: test edx, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da643: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da64f: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1429da65f: mov dword ptr [rdi + r11], r14d
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint8_t*)0x7fff001ff028 = 0x0;
    *(uint32_t*)0x7fff001ff028 = 0x0;

    // 0x1429da689: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0xdc;
    *(uint8_t*)0x7fff001fed6e = 0xb2;
    *(uint8_t*)0x7fff001fed6d = 0xe7;
    *(uint8_t*)0x7fff001fed6c = 0xe6;
    *(uint8_t*)0x7fff001fed6b = 0x11;
    *(uint8_t*)0x7fff001fed6a = 0xb9;
    *(uint8_t*)0x7fff001fed69 = 0x76;
    *(uint64_t*)0x7fff001fed68 = v4079;

    // 0x1429da6eb: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4190;

    // 0x1429da7c9: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v4449;

    // 0x1429da81c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4eb787e48562d221;

    // 0x1429da82c: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4565;

    // 0x1429da927: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4856;

    // 0x1429da947: and ecx, r9d
    *(bytes<0>*)<sym> = t308;

    // 0x1429da94d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t309;
    *(uint8_t*)0x7fff001fee0e = t310;
    *(uint8_t*)0x7fff001fee0d = t311;
    *(uint8_t*)0x7fff001fee0c = t312;
    *(uint8_t*)0x7fff001fee0b = t313;
    *(uint8_t*)0x7fff001fee0a = t314;
    *(uint8_t*)0x7fff001fee09 = t315;
    *(uint64_t*)0x7fff001fee08 = v4900;

    // 0x1429da980: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t316;
    *(uint8_t*)0x7fff001fed76 = t317;
    *(uint8_t*)0x7fff001fed75 = t318;
    *(uint8_t*)0x7fff001fed74 = t319;
    *(uint8_t*)0x7fff001fed73 = t320;
    *(uint8_t*)0x7fff001fed72 = t321;
    *(uint8_t*)0x7fff001fed71 = t322;
    *(uint64_t*)0x7fff001fed70 = v4971;

    // 0x1429daa65: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5237;

    // 0x1429daab9: cmp r11, rcx
    *(bytes<0>*)<sym> = t323;

    // 0x1429daafa: movzx ecx, dil
    *(bytes<0>*)<sym> = t324;
    *(bytes<0>*)<sym> = t325;

    // 0x1429daafe: and ebx, ecx
    *(bytes<0>*)<sym> = t326;

    // 0x1429dab03: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t327;
    *(uint8_t*)0x7fff001fedfe = t328;
    *(uint8_t*)0x7fff001fedfd = t329;
    *(uint8_t*)0x7fff001fedfc = t330;
    *(uint8_t*)0x7fff001fedfb = t331;
    *(uint8_t*)0x7fff001fedfa = t332;
    *(uint8_t*)0x7fff001fedf9 = t333;
    *(uint64_t*)0x7fff001fedf8 = v5402;

    // 0x1429dab17: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t334;
    *(uint8_t*)0x7fff001fee06 = t335;
    *(uint8_t*)0x7fff001fee05 = t336;
    *(uint8_t*)0x7fff001fee04 = t337;
    *(uint8_t*)0x7fff001fee03 = t338;
    *(uint8_t*)0x7fff001fee02 = t339;
    *(uint8_t*)0x7fff001fee01 = t340;
    *(uint64_t*)0x7fff001fee00 = v5254;

    // 0x1429dabfb: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5703;

    // 0x1429dac1a: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5603;

    // 0x1429dac48: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0xdc;
    *(uint8_t*)0x7fff001ff00e = 0xb2;
    *(uint8_t*)0x7fff001ff00d = 0xe7;
    *(uint8_t*)0x7fff001ff00c = 0xe6;
    *(uint8_t*)0x7fff001ff00b = 0x11;
    *(uint8_t*)0x7fff001ff00a = 0xb9;
    *(uint8_t*)0x7fff001ff009 = 0x76;
    *(uint64_t*)0x7fff001ff008 = v5786;

    // 0x1429dac63: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x5f36fd616d3c186f;

    // 0x1429dac77: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5840;

    // 0x1429dace2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t341;
    *(uint8_t*)0x7fff001fee1e = t342;
    *(uint8_t*)0x7fff001fee1d = t343;
    *(uint8_t*)0x7fff001fee1c = t344;
    *(uint8_t*)0x7fff001fee1b = t345;
    *(uint8_t*)0x7fff001fee1a = t346;
    *(uint8_t*)0x7fff001fee19 = t347;
    *(uint64_t*)0x7fff001fee18 = v5990;

    // 0x1429dacf7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x2a;
    *(uint8_t*)0x7fff001fee06 = 0x5f;
    *(uint8_t*)0x7fff001fee05 = 0x37;
    *(uint8_t*)0x7fff001fee04 = 0x4f;
    *(uint8_t*)0x7fff001fee03 = 0x2;
    *(uint8_t*)0x7fff001fee02 = 0xda;
    *(uint8_t*)0x7fff001fee01 = 0xa3;
    *(uint64_t*)0x7fff001fee00 = v6013;

    // 0x1429dad08: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x8a;
    *(uint8_t*)0x7fff001fed86 = 0xdb;
    *(uint8_t*)0x7fff001fed85 = 0x4;
    *(uint8_t*)0x7fff001fed84 = 0x1a;
    *(uint8_t*)0x7fff001fed83 = 0xa7;
    *(uint8_t*)0x7fff001fed82 = 0xb7;
    *(uint8_t*)0x7fff001fed81 = 0xeb;
    *(uint64_t*)0x7fff001fed80 = v6033;

    // 0x1429dad1c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1a;
    *(uint8_t*)0x7fff001fed8e = 0x3b;
    *(uint8_t*)0x7fff001fed8d = 0x2e;
    *(uint8_t*)0x7fff001fed8c = 0xa4;
    *(uint8_t*)0x7fff001fed8b = 0x35;
    *(uint8_t*)0x7fff001fed8a = 0x46;
    *(uint8_t*)0x7fff001fed89 = 0x63;
    *(uint64_t*)0x7fff001fed88 = v6053;

    // 0x1429dad30: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xac;
    *(uint8_t*)0x7fff001fed96 = 0x23;
    *(uint8_t*)0x7fff001fed95 = 0x4f;
    *(uint8_t*)0x7fff001fed94 = 0x8e;
    *(uint8_t*)0x7fff001fed93 = 0x55;
    *(uint8_t*)0x7fff001fed92 = 0x9d;
    *(uint8_t*)0x7fff001fed91 = 0x37;
    *(uint64_t*)0x7fff001fed90 = v6073;

    // 0x1429dad6c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6139;

    // 0x1429dad96: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x15;
    *(uint8_t*)0x7fff001fee26 = 0xdc;
    *(uint8_t*)0x7fff001fee25 = 0xf1;
    *(uint8_t*)0x7fff001fee24 = 0xea;
    *(uint8_t*)0x7fff001fee23 = 0xc2;
    *(uint8_t*)0x7fff001fee22 = 0xb7;
    *(uint8_t*)0x7fff001fee21 = 0x13;
    *(uint64_t*)0x7fff001fee20 = v6185;

    // 0x1429dadb2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t348;
    *(uint8_t*)0x7fff001fedde = t349;
    *(uint8_t*)0x7fff001feddd = t350;
    *(uint8_t*)0x7fff001feddc = t351;
    *(uint8_t*)0x7fff001feddb = t352;
    *(uint8_t*)0x7fff001fedda = t353;
    *(uint8_t*)0x7fff001fedd9 = t354;
    *(uint64_t*)0x7fff001fedd8 = v6220;

    // 0x1429dadd1: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t355;
    *(uint8_t*)0x7fff001fed9e = t356;
    *(uint8_t*)0x7fff001fed9d = t357;
    *(uint8_t*)0x7fff001fed9c = t358;
    *(uint8_t*)0x7fff001fed9b = t359;
    *(uint8_t*)0x7fff001fed9a = t360;
    *(uint8_t*)0x7fff001fed99 = t361;
    *(uint64_t*)0x7fff001fed98 = v6255;

    // 0x1429dae6d: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6423;

    // 0x1429daec8: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t362;
    *(uint8_t*)0x7fff001fee46 = t363;
    *(uint8_t*)0x7fff001fee45 = t364;
    *(uint8_t*)0x7fff001fee44 = t365;
    *(uint8_t*)0x7fff001fee43 = t366;
    *(uint8_t*)0x7fff001fee42 = t367;
    *(uint8_t*)0x7fff001fee41 = t368;
    *(uint64_t*)0x7fff001fee40 = v6557;

    // 0x1429daecc: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t369;
    *(uint8_t*)0x7fff001fee4e = t370;
    *(uint8_t*)0x7fff001fee4d = t371;
    *(uint8_t*)0x7fff001fee4c = t372;
    *(uint8_t*)0x7fff001fee4b = t373;
    *(uint8_t*)0x7fff001fee4a = t374;
    *(uint8_t*)0x7fff001fee49 = t375;
    *(uint64_t*)0x7fff001fee48 = v6547;

    // 0x1429daeed: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t376;
    *(uint8_t*)0x7fff001fee2e = t377;
    *(uint8_t*)0x7fff001fee2d = t378;
    *(uint8_t*)0x7fff001fee2c = t379;
    *(uint8_t*)0x7fff001fee2b = t380;
    *(uint8_t*)0x7fff001fee2a = t381;
    *(uint8_t*)0x7fff001fee29 = t382;
    *(uint64_t*)0x7fff001fee28 = v6595;

    // 0x1429daf23: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t383;
    *(uint8_t*)0x7fff001fee76 = t384;
    *(uint8_t*)0x7fff001fee75 = t385;
    *(uint8_t*)0x7fff001fee74 = t386;
    *(uint8_t*)0x7fff001fee73 = t387;
    *(uint8_t*)0x7fff001fee72 = t388;
    *(uint8_t*)0x7fff001fee71 = t389;
    *(uint64_t*)0x7fff001fee70 = v6685;

    // 0x1429daf9f: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t390;
    *(uint8_t*)0x7fff001fef2e = t391;
    *(uint8_t*)0x7fff001fef2d = t392;
    *(uint8_t*)0x7fff001fef2c = t393;
    *(uint8_t*)0x7fff001fef2b = t394;
    *(uint8_t*)0x7fff001fef2a = t395;
    *(uint8_t*)0x7fff001fef29 = t396;
    *(uint64_t*)0x7fff001fef28 = v6853;

    // 0x1429db036: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t397;
    *(uint8_t*)0x7fff001fef36 = t398;
    *(uint8_t*)0x7fff001fef35 = t399;
    *(uint8_t*)0x7fff001fef34 = t400;
    *(uint8_t*)0x7fff001fef33 = t401;
    *(uint8_t*)0x7fff001fef32 = t402;
    *(uint8_t*)0x7fff001fef31 = t403;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x1429db06f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t404;
    *(uint8_t*)0x7fff001fefb6 = t405;
    *(uint8_t*)0x7fff001fefb5 = t406;
    *(uint8_t*)0x7fff001fefb4 = t407;
    *(uint8_t*)0x7fff001fefb3 = t408;
    *(uint8_t*)0x7fff001fefb2 = t409;
    *(uint8_t*)0x7fff001fefb1 = t410;
    *(uint64_t*)0x7fff001fefb0 = v7129;

    // 0x1429db08e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t411;
    *(uint8_t*)0x7fff001fefde = t412;
    *(uint8_t*)0x7fff001fefdd = t413;
    *(uint8_t*)0x7fff001fefdc = t414;
    *(uint8_t*)0x7fff001fefdb = t415;
    *(uint8_t*)0x7fff001fefda = t416;
    *(uint8_t*)0x7fff001fefd9 = t417;
    *(uint64_t*)0x7fff001fefd8 = v7166;

    // 0x1403ea7f8: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa7;
    *(uint64_t*)0x7fff001fee38 = 0x1403ea7fd;

    // 0x1403ea805: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa8;
    *(uint64_t*)0x7fff001feff8 = 0x1403ea809;

    // 0xdcb2e7e611b976c2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t418;
    *(uint8_t*)0xdcb2e7e611b976c2 = t418;

    // 0xdcb2e7e611b976c4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t419;
    *(uint8_t*)0xdcb2e7e611b976c2 = t419;

    // 0xdcb2e7e611b976c6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t420;
    *(uint8_t*)0xdcb2e7e611b976c2 = t420;

    // 0xdcb2e7e611b976c8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t421;
    *(uint8_t*)0xdcb2e7e611b976c2 = t421;

    // 0xdcb2e7e611b976ca: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t422;
    *(uint8_t*)0xdcb2e7e611b976c2 = t422;

    // 0xdcb2e7e611b976cc: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t423;
    *(uint8_t*)0xdcb2e7e611b976c2 = t423;

    // 0xdcb2e7e611b976ce: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t424;
    *(uint8_t*)0xdcb2e7e611b976c2 = t424;

    // 0xdcb2e7e611b976d0: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t425;
    *(uint8_t*)0xdcb2e7e611b976c2 = t425;

    // 0xdcb2e7e611b976d2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t426;
    *(uint8_t*)0xdcb2e7e611b976c2 = t426;

    // 0xdcb2e7e611b976d4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t427;
    *(uint8_t*)0xdcb2e7e611b976c2 = t427;

    // 0xdcb2e7e611b976d6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t428;
    *(uint8_t*)0xdcb2e7e611b976c2 = t428;

    // 0xdcb2e7e611b976d8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t429;
    *(uint8_t*)0xdcb2e7e611b976c2 = t429;

    // 0xdcb2e7e611b976da: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t430;
    *(uint8_t*)0xdcb2e7e611b976c2 = t430;

    // 0xdcb2e7e611b976dc: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t431;
    *(uint8_t*)0xdcb2e7e611b976c2 = t431;

    // 0xdcb2e7e611b976de: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t432;
    *(uint8_t*)0xdcb2e7e611b976c2 = t432;

    // 0xdcb2e7e611b976e0: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t433;
    *(uint8_t*)0xdcb2e7e611b976c2 = t433;

    // 0xdcb2e7e611b976e2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t434;
    *(uint8_t*)0xdcb2e7e611b976c2 = t434;

    // 0xdcb2e7e611b976e4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t435;
    *(uint8_t*)0xdcb2e7e611b976c2 = t435;

    // 0xdcb2e7e611b976e6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t436;
    *(uint8_t*)0xdcb2e7e611b976c2 = t436;

    // 0xdcb2e7e611b976e8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t437;
    *(uint8_t*)0xdcb2e7e611b976c2 = t437;

    // 0xdcb2e7e611b976ea: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t438;
    *(uint8_t*)0xdcb2e7e611b976c2 = t438;

    // 0xdcb2e7e611b976ec: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t439;
    *(uint8_t*)0xdcb2e7e611b976c2 = t439;

    // 0xdcb2e7e611b976ee: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t440;
    *(uint8_t*)0xdcb2e7e611b976c2 = t440;

    // 0xdcb2e7e611b976f0: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t441;
    *(uint8_t*)0xdcb2e7e611b976c2 = t441;

    // 0xdcb2e7e611b976f2: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t442;
    *(uint8_t*)0xdcb2e7e611b976c2 = t442;

    // 0xdcb2e7e611b976f4: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t443;
    *(uint8_t*)0xdcb2e7e611b976c2 = t443;

    // 0xdcb2e7e611b976f6: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t444;
    *(uint8_t*)0xdcb2e7e611b976c2 = t444;

    // 0xdcb2e7e611b976f8: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t445;
    *(uint8_t*)0xdcb2e7e611b976c2 = t445;

    // 0xdcb2e7e611b976fa: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t446;
    *(uint8_t*)0xdcb2e7e611b976c2 = t446;

    // 0xdcb2e7e611b976fc: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t447;
    *(uint8_t*)0xdcb2e7e611b976c2 = t447;

    // 0xdcb2e7e611b976fe: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t448;
    *(uint8_t*)0xdcb2e7e611b976c2 = t448;

    // 0xdcb2e7e611b97700: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t449;
    *(uint8_t*)0xdcb2e7e611b976c2 = t449;

    // 0xdcb2e7e611b97702: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t450;
    *(uint8_t*)0xdcb2e7e611b976c2 = t450;

    // 0xdcb2e7e611b97704: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t451;
    *(uint8_t*)0xdcb2e7e611b976c2 = t451;

    // 0xdcb2e7e611b97706: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t452;
    *(uint8_t*)0xdcb2e7e611b976c2 = t452;

    // 0xdcb2e7e611b97708: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t453;
    *(uint8_t*)0xdcb2e7e611b976c2 = t453;

    // 0xdcb2e7e611b9770a: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t454;
    *(uint8_t*)0xdcb2e7e611b976c2 = t454;

    // 0xdcb2e7e611b9770c: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t455;
    *(uint8_t*)0xdcb2e7e611b976c2 = t455;

    // 0xdcb2e7e611b9770e: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t456;
    *(uint8_t*)0xdcb2e7e611b976c2 = t456;

    // 0xdcb2e7e611b97710: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t457;
    *(uint8_t*)0xdcb2e7e611b976c2 = t457;

    // 0xdcb2e7e611b97712: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t458;
    *(uint8_t*)0xdcb2e7e611b976c2 = t458;

    // 0xdcb2e7e611b97714: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t459;
    *(uint8_t*)0xdcb2e7e611b976c2 = t459;

    // 0xdcb2e7e611b97716: add byte ptr [rax], al
    *(uint8_t*)0xdcb2e7e611b976c2 = t460;
    *(uint8_t*)0xdcb2e7e611b976c2 = t460;
```
