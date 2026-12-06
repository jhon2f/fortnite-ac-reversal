# Devirtualized pseudocode — chain driver_1403e0741

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e0741` |
| seed | `0xcac51c119b7930e8` |
| insns_emulated | `1035` |
| expected_insns | `891` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 918 |
| raw mem_writes | 1320 |
| stmts after lifting | 2238 |
| constant-only writes before fold | 1353 |
| constant-only writes after fold  | 1353 |
| byte-stores coalesced | 131 |
| stmts killed by DCE | 778 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x21ad7d4647644a01
   r13 = 0x0
   rsp = 0x7fff001fee10
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x0)
    t2 = concat(extract<63:8>(v2403), 0x1)
    t3 = (v4589 ^ v4585)
    t4 = (v4591 * v4585)
    t5 = (v4602 >> 0x3c)
    t6 = (v4611 >> 0x20)
    t7 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
    t8 = (v4629 ^ v4627)
    t9 = (v4633 * v4627)
   t10 = (v4644 >> 0x3c)
   t11 = (v4653 >> 0x20)
   t12 = (v4655 >> (zext<64>(extract<7:0>(v4646)) & 0x3f))
   t13 = (v4620 ^ v4598)
   t14 = (v4669 * v4585)
   t15 = (v4662 ^ v4640)
   t16 = (v4680 * v4627)
   t17 = (v4676 ^ v4687)
   t18 = (v4698 ^ v4691)
   t19 = (v4709 ^ v4707)
   t20 = (v4711 * v4707)
   t21 = (v4722 >> 0x3c)
   t22 = (v4731 >> 0x20)
   t23 = (v4733 >> (zext<64>(extract<7:0>(v4724)) & 0x3f))
   t24 = (v4740 ^ v4718)
   t25 = (v4747 * v4707)
   t26 = (v4754 ^ v4687)
   t27 = (v4765 ^ v4758)
   t28 = (v4776 ^ v4774)
   t29 = (v4778 * v4774)
   t30 = (v4789 >> 0x3c)
   t31 = (v4798 >> 0x20)
   t32 = (v4800 >> (zext<64>(extract<7:0>(v4791)) & 0x3f))
   t33 = (v4767 | v4700)
   t34 = (v4807 ^ v4785)
   t35 = (v4821 * v4774)
   t36 = (v4828 ^ v4687)
   t37 = (v4839 ^ v4832)
   t38 = (v4841 | v4814)
   t39 = concat(0x0, ((v4893 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v4899)
   t41 = (v4922 ^ v4920)
   t42 = (v4924 * v4920)
   t43 = (v4935 >> 0x3c)
   t44 = (v4944 >> 0x20)
   t45 = (v4946 >> (zext<64>(extract<7:0>(v4937)) & 0x3f))
   t46 = (v4953 ^ v4931)
   t47 = (v4960 * v4920)
   t48 = (v4967 ^ v4687)
   t49 = (v4997 - v4989)
   t50 = (v5007 + v4999)
   t51 = (v5021 ^ v5017)
   t52 = (v5023 * v5017)
   t53 = (v5034 >> 0x3c)
   t54 = (v5043 >> 0x20)
   t55 = (v5045 >> (zext<64>(extract<7:0>(v5036)) & 0x3f))
   t56 = (v5009 * v4907)
   t57 = (v5059 + v4989)
   t58 = (v5052 ^ v5030)
   t59 = (v5071 * v5017)
   t60 = (v5084 ^ v5082)
   t61 = (v5086 * v5082)
   t62 = (v5097 >> 0x3c)
   t63 = (v5106 >> 0x20)
   t64 = (v5108 >> (zext<64>(extract<7:0>(v5099)) & 0x3f))
   t65 = (v5115 ^ v5093)
   t66 = (v5122 * v5082)
   t67 = (v5129 ^ v5078)
   t68 = (v5142 ^ v5140)
   t69 = (v5144 * v5140)
   t70 = (v5155 >> 0x3c)
   t71 = (v5164 >> 0x20)
   t72 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t73 = (v5180 ^ v5133)
   t74 = (v5173 ^ v5151)
   t75 = (v5189 * v5140)
   t76 = (v5196 ^ v5078)
   t77 = (v5207 ^ v5200)
   t78 = (v5227 - v5063)
   t79 = (v5209 | v5182)
   t80 = concat(extract<63:8>(v5256), ((v5261 == 1) ? 0x1 : 0x0))
   t81 = concat(extract<63:8>(v5256), (((v5261 == 1) ? 0x1 : 0x0) & 0x1))
   t82 = (v5274 ^ v5272)
   t83 = (v5276 * v5272)
   t84 = (v5287 >> 0x3c)
   t85 = (v5296 >> 0x20)
   t86 = (v5298 >> (zext<64>(extract<7:0>(v5289)) & 0x3f))
   t87 = (v5305 ^ v5283)
   t88 = (v5312 * v5272)
   t89 = (v5319 ^ v5078)
   t90 = concat(0x0, ((v5345 == 1) ? 0x1 : 0x0))
   t91 = (v5359 ^ v5357)
   t92 = (v5361 * v5357)
   t93 = (v5372 >> 0x3c)
   t94 = (v5381 >> 0x20)
   t95 = (v5383 >> (zext<64>(extract<7:0>(v5374)) & 0x3f))
   t96 = zext<?>(v5398)
   t97 = zext<?>(v5401)
   t98 = (v5390 ^ v5368)
   t99 = (v5422 * v5357)
  t100 = (v5429 ^ v5078)
  t101 = (v5433 - v5063)
  t102 = (v5440 - v5254)
  t103 = (v5469 + v5461)
  t104 = (v5471 * v5409)
  t105 = (v5448 + v5668)
  t106 = (v5683 + v5063)
  t107 = (v5693 - v5685)
  t108 = (v5916 - v5063)
  t109 = (v5918 - v5254)
  t110 = (v5926 - v5668)
  t111 = (v5934 - v5716)
  t112 = (v5950 + v5942)
  t113 = (v5685 + v2792)
  t114 = (v5960 + v5716)
  t115 = (v5976 + v5968)
  t116 = (v6117 * v6119)
  t117 = (v6210 * v6218)
  t118 = (v6200 - v6220)
  t119 = (v6243 + v6235)
  t120 = (v6235 - v6255)
  t121 = (v6278 + v6270)
  t122 = (v6280 * v6288)
  t123 = (v6288 | v6253)
  t124 = (v6325 - v6317)
  t125 = (v6335 + v6327)
  t126 = (v6337 * v6218)
  t127 = (v6345 + v6317)
  t128 = (v5909 - v6349)
  t129 = (v6365 + v6357)
  t130 = (v6270 - v6290)
  t131 = (v6383 + v6375)
  t132 = (v6375 - v6395)
  t133 = (v6407 + v6399)
  t134 = (v6447 - v6161)
  t135 = (v6449 + v6013)
  t136 = (v6121 - v6161)
  t137 = (v6465 * v6218)
  t138 = -(v6161)
  t139 = (v6481 - v6475)
  t140 = (v6489 * v6294)
  t141 = (v6457 - v6475)
  t142 = (v6501 - v6497)
  t143 = (v6517 + v6509)
  t144 = (v6475 + v6161)
  t145 = (v6527 + v6497)
  t146 = (v6535 + v6543)
  t147 = (v6581 - v6583)
  t148 = (v6593 | v6473)
  t149 = (v6585 * v6595)
  t150 = (v6602 + v6583)
  t151 = (v6445 - v6617)
  t152 = (v6627 + v6635)
  t153 = (v6643 * v6294)
  t154 = (v6655 - v6617)
  t155 = (v6657 - v6651)
  t156 = (v6651 + v6617)
  t157 = (v6673 + v6681)
  t158 = (v6777 * v6595)
  t159 = (v6785 - v6779)
  t160 = (v6803 + v6795)
  t161 = (v6769 - v6779)
  t162 = (v6805 * v6294)
  t163 = (v6813 + v6829)
  t164 = (v6821 - v6829)
  t165 = (v6849 + v6833)
  t166 = (v6978 * v6294)
  t167 = -(v7010)
  t168 = (v7002 + v7010)
  t169 = (v7030 + v7022)
  t170 = (v7032 + v7040)
  t171 = (v7067 * v6595)
  t172 = (v7081 - v7075)
  t173 = (v7089 * v6294)
  t174 = (v7097 + v7075)
  t175 = -(v7101)
  t176 = (v7125 + v7109)
  t177 = (v6349 + v2792)
  t178 = (v7156 + v7148)
  t179 = (v7193 + v6220)
  t180 = (v7201 + v6255)
  t181 = (v7209 + v6290)
  t182 = (v7217 + v6395)
  t183 = (v7241 + v7233)
  t184 = (v7243 + v5990)
  t185 = (v7341 * v7556)
  t186 = (v7562 >> 0x20)
  t187 = (v7571 >> 0x3c)
  t188 = (v7564 >> (zext<64>(extract<7:0>(v7573)) & 0x3f))
  t189 = (v7580 ^ v7558)
  t190 = (v7589 * v7556)
  t191 = (v7596 ^ v7552)
  t192 = (v7607 * v7600)
  t193 = (v7613 ^ v7609)
  t194 = concat(extract<63:8>(v7615), 0x0)
  t195 = concat(extract<63:8>(v7615), 0x8)
  t196 = extract<63:56>(v2048)
  t197 = extract<55:48>(v2048)
  t198 = extract<47:40>(v2048)
  t199 = extract<39:32>(v2048)
  t200 = extract<31:24>(v2048)
  t201 = extract<23:16>(v2048)
  t202 = extract<15:8>(v2048)
  t203 = extract<63:56>(v2050)
  t204 = extract<55:48>(v2050)
  t205 = extract<47:40>(v2050)
  t206 = extract<39:32>(v2050)
  t207 = extract<31:24>(v2050)
  t208 = extract<23:16>(v2050)
  t209 = extract<15:8>(v2050)
  t210 = extract<63:56>(v2054)
  t211 = extract<55:48>(v2054)
  t212 = extract<47:40>(v2054)
  t213 = extract<39:32>(v2054)
  t214 = extract<31:24>(v2054)
  t215 = extract<23:16>(v2054)
  t216 = extract<15:8>(v2054)
  t217 = extract<63:56>(v2058)
  t218 = extract<55:48>(v2058)
  t219 = extract<47:40>(v2058)
  t220 = extract<39:32>(v2058)
  t221 = extract<31:24>(v2058)
  t222 = extract<23:16>(v2058)
  t223 = extract<15:8>(v2058)
  t224 = extract<63:56>(v2056)
  t225 = extract<55:48>(v2056)
  t226 = extract<47:40>(v2056)
  t227 = extract<39:32>(v2056)
  t228 = extract<31:24>(v2056)
  t229 = extract<23:16>(v2056)
  t230 = extract<15:8>(v2056)
  t231 = extract<63:56>(v2051)
  t232 = extract<55:48>(v2051)
  t233 = extract<47:40>(v2051)
  t234 = extract<39:32>(v2051)
  t235 = extract<31:24>(v2051)
  t236 = extract<23:16>(v2051)
  t237 = extract<15:8>(v2051)
  t238 = extract<63:56>(v2053)
  t239 = extract<55:48>(v2053)
  t240 = extract<47:40>(v2053)
  t241 = extract<39:32>(v2053)
  t242 = extract<31:24>(v2053)
  t243 = extract<23:16>(v2053)
  t244 = extract<15:8>(v2053)
  t245 = extract<63:56>(v2055)
  t246 = extract<55:48>(v2055)
  t247 = extract<47:40>(v2055)
  t248 = extract<39:32>(v2055)
  t249 = extract<31:24>(v2055)
  t250 = extract<23:16>(v2055)
  t251 = extract<15:8>(v2055)
  t252 = extract<63:56>(v2057)
  t253 = extract<55:48>(v2057)
  t254 = extract<47:40>(v2057)
  t255 = extract<39:32>(v2057)
  t256 = extract<31:24>(v2057)
  t257 = extract<23:16>(v2057)
  t258 = extract<15:8>(v2057)
  t259 = extract<63:56>(v2403)
  t260 = extract<55:48>(v2403)
  t261 = extract<47:40>(v2403)
  t262 = extract<39:32>(v2403)
  t263 = extract<31:24>(v2403)
  t264 = extract<23:16>(v2403)
  t265 = extract<15:8>(v2403)
  t266 = extract<63:56>(v2059)
  t267 = extract<55:48>(v2059)
  t268 = extract<47:40>(v2059)
  t269 = extract<39:32>(v2059)
  t270 = extract<31:24>(v2059)
  t271 = extract<23:16>(v2059)
  t272 = extract<15:8>(v2059)
  t273 = extract<63:56>(v2049)
  t274 = extract<55:48>(v2049)
  t275 = extract<47:40>(v2049)
  t276 = extract<39:32>(v2049)
  t277 = extract<31:24>(v2049)
  t278 = extract<23:16>(v2049)
  t279 = extract<15:8>(v2049)
  t280 = extract<63:56>(v2805)
  t281 = extract<55:48>(v2805)
  t282 = extract<47:40>(v2805)
  t283 = extract<39:32>(v2805)
  t284 = extract<31:24>(v2805)
  t285 = extract<23:16>(v2805)
  t286 = extract<15:8>(v2805)
  t287 = extract<63:56>(v2818)
  t288 = extract<55:48>(v2818)
  t289 = extract<47:40>(v2818)
  t290 = extract<39:32>(v2818)
  t291 = extract<31:24>(v2818)
  t292 = extract<23:16>(v2818)
  t293 = extract<15:8>(v2818)
  t294 = extract<63:56>(v2831)
  t295 = extract<55:48>(v2831)
  t296 = extract<47:40>(v2831)
  t297 = extract<39:32>(v2831)
  t298 = extract<31:24>(v2831)
  t299 = extract<23:16>(v2831)
  t300 = extract<15:8>(v2831)
  t301 = extract<63:56>(v2910)
  t302 = extract<55:48>(v2910)
  t303 = extract<47:40>(v2910)
  t304 = extract<39:32>(v2910)
  t305 = extract<31:24>(v2910)
  t306 = extract<23:16>(v2910)
  t307 = extract<15:8>(v2910)
  t308 = extract<63:56>(v2949)
  t309 = extract<55:48>(v2949)
  t310 = extract<47:40>(v2949)
  t311 = extract<39:32>(v2949)
  t312 = extract<31:24>(v2949)
  t313 = extract<23:16>(v2949)
  t314 = extract<15:8>(v2949)
  t315 = extract<63:56>(v2975)
  t316 = extract<55:48>(v2975)
  t317 = extract<47:40>(v2975)
  t318 = extract<39:32>(v2975)
  t319 = extract<31:24>(v2975)
  t320 = extract<23:16>(v2975)
  t321 = extract<15:8>(v2975)
  t322 = extract<63:56>(v2988)
  t323 = extract<55:48>(v2988)
  t324 = extract<47:40>(v2988)
  t325 = extract<39:32>(v2988)
  t326 = extract<31:24>(v2988)
  t327 = extract<23:16>(v2988)
  t328 = extract<15:8>(v2988)
  t329 = (extract<31:0>(v4897) & 0x1)
  t330 = extract<63:56>(v4900)
  t331 = extract<55:48>(v4900)
  t332 = extract<47:40>(v4900)
  t333 = extract<39:32>(v4900)
  t334 = extract<31:24>(v4899)
  t335 = extract<23:16>(v4899)
  t336 = extract<15:8>(v4899)
  t337 = extract<63:56>(v4971)
  t338 = extract<55:48>(v4971)
  t339 = extract<47:40>(v4971)
  t340 = extract<39:32>(v4971)
  t341 = extract<31:24>(v4971)
  t342 = extract<23:16>(v4971)
  t343 = extract<15:8>(v4971)
  t344 = (v5323 - v5330)
  t345 = (((v5261 == 1) ? 0x1 : 0x0) & 0x1)
  t346 = zext<?>(v5397)
  t347 = (extract<31:0>(v5355) & v5398)
  t348 = extract<63:56>(v5402)
  t349 = extract<55:48>(v5402)
  t350 = extract<47:40>(v5402)
  t351 = extract<39:32>(v5402)
  t352 = extract<31:24>(v5401)
  t353 = extract<23:16>(v5401)
  t354 = extract<15:8>(v5401)
  t355 = extract<63:56>(v5254)
  t356 = extract<55:48>(v5254)
  t357 = extract<47:40>(v5254)
  t358 = extract<39:32>(v5254)
  t359 = extract<31:24>(v5254)
  t360 = extract<23:16>(v5254)
  t361 = extract<15:8>(v5254)
  t362 = extract<63:56>(v5990)
  t363 = extract<55:48>(v5990)
  t364 = extract<47:40>(v5990)
  t365 = extract<39:32>(v5990)
  t366 = extract<31:24>(v5990)
  t367 = extract<23:16>(v5990)
  t368 = extract<15:8>(v5990)
  t369 = extract<63:56>(v6220)
  t370 = extract<55:48>(v6220)
  t371 = extract<47:40>(v6220)
  t372 = extract<39:32>(v6220)
  t373 = extract<31:24>(v6220)
  t374 = extract<23:16>(v6220)
  t375 = extract<15:8>(v6220)
  t376 = extract<63:56>(v6255)
  t377 = extract<55:48>(v6255)
  t378 = extract<47:40>(v6255)
  t379 = extract<39:32>(v6255)
  t380 = extract<31:24>(v6255)
  t381 = extract<23:16>(v6255)
  t382 = extract<15:8>(v6255)
  t383 = extract<63:56>(v6557)
  t384 = extract<55:48>(v6557)
  t385 = extract<47:40>(v6557)
  t386 = extract<39:32>(v6557)
  t387 = extract<31:24>(v6557)
  t388 = extract<23:16>(v6557)
  t389 = extract<15:8>(v6557)
  t390 = extract<63:56>(v6547)
  t391 = extract<55:48>(v6547)
  t392 = extract<47:40>(v6547)
  t393 = extract<39:32>(v6547)
  t394 = extract<31:24>(v6547)
  t395 = extract<23:16>(v6547)
  t396 = extract<15:8>(v6547)
  t397 = extract<63:56>(v6595)
  t398 = extract<55:48>(v6595)
  t399 = extract<47:40>(v6595)
  t400 = extract<39:32>(v6595)
  t401 = extract<31:24>(v6595)
  t402 = extract<23:16>(v6595)
  t403 = extract<15:8>(v6595)
  t404 = extract<63:56>(v6685)
  t405 = extract<55:48>(v6685)
  t406 = extract<47:40>(v6685)
  t407 = extract<39:32>(v6685)
  t408 = extract<31:24>(v6685)
  t409 = extract<23:16>(v6685)
  t410 = extract<15:8>(v6685)
  t411 = extract<63:56>(v6853)
  t412 = extract<55:48>(v6853)
  t413 = extract<47:40>(v6853)
  t414 = extract<39:32>(v6853)
  t415 = extract<31:24>(v6853)
  t416 = extract<23:16>(v6853)
  t417 = extract<15:8>(v6853)
  t418 = extract<63:56>(v7044)
  t419 = extract<55:48>(v7044)
  t420 = extract<47:40>(v7044)
  t421 = extract<39:32>(v7044)
  t422 = extract<31:24>(v7044)
  t423 = extract<23:16>(v7044)
  t424 = extract<15:8>(v7044)
  t425 = extract<63:56>(v7129)
  t426 = extract<55:48>(v7129)
  t427 = extract<47:40>(v7129)
  t428 = extract<39:32>(v7129)
  t429 = extract<31:24>(v7129)
  t430 = extract<23:16>(v7129)
  t431 = extract<15:8>(v7129)
  t432 = extract<63:56>(v7166)
  t433 = extract<55:48>(v7166)
  t434 = extract<47:40>(v7166)
  t435 = extract<39:32>(v7166)
  t436 = extract<31:24>(v7166)
  t437 = extract<23:16>(v7166)
  t438 = extract<15:8>(v7166)
  t439 = extract<63:56>(v7321)
  t440 = extract<55:48>(v7321)
  t441 = extract<47:40>(v7321)
  t442 = extract<39:32>(v7321)
  t443 = extract<31:24>(v7321)
  t444 = extract<23:16>(v7321)
  t445 = extract<15:8>(v7321)
  t446 = extract<63:56>(v7297)
  t447 = extract<55:48>(v7297)
  t448 = extract<47:40>(v7297)
  t449 = extract<39:32>(v7297)
  t450 = extract<31:24>(v7297)
  t451 = extract<23:16>(v7297)
  t452 = extract<15:8>(v7297)
  t453 = extract<63:56>(v7319)
  t454 = extract<55:48>(v7319)
  t455 = extract<47:40>(v7319)
  t456 = extract<39:32>(v7319)
  t457 = extract<31:24>(v7319)
  t458 = extract<23:16>(v7319)
  t459 = extract<15:8>(v7319)
  t460 = extract<63:56>(v7305)
  t461 = extract<55:48>(v7305)
  t462 = extract<47:40>(v7305)
  t463 = extract<39:32>(v7305)
  t464 = extract<31:24>(v7305)
  t465 = extract<23:16>(v7305)
  t466 = extract<15:8>(v7305)
  t467 = extract<63:56>(v7337)
  t468 = extract<55:48>(v7337)
  t469 = extract<47:40>(v7337)
  t470 = extract<39:32>(v7337)
  t471 = extract<31:24>(v7337)
  t472 = extract<23:16>(v7337)
  t473 = extract<15:8>(v7337)
  t474 = extract<63:56>(v7335)
  t475 = extract<55:48>(v7335)
  t476 = extract<47:40>(v7335)
  t477 = extract<39:32>(v7335)
  t478 = extract<31:24>(v7335)
  t479 = extract<23:16>(v7335)
  t480 = extract<15:8>(v7335)
  t481 = (v7615 - 0x40)
  t482 = (v7615 - 0x320)
  t483 = extract<63:56>(v7554)
  t484 = extract<55:48>(v7554)
  t485 = extract<47:40>(v7554)
  t486 = extract<39:32>(v7554)
  t487 = extract<31:24>(v7554)
  t488 = extract<23:16>(v7554)
  t489 = extract<15:8>(v7554)
  t490 = extract<63:56>(v7615)
  t491 = extract<55:48>(v7615)
  t492 = extract<47:40>(v7615)
  t493 = extract<39:32>(v7615)
  t494 = extract<31:24>(v7615)
  t495 = extract<23:16>(v7615)
  t496 = extract<15:8>(v7615)
  t497 = extract<63:56>(v7552)
  t498 = extract<55:48>(v7552)
  t499 = extract<47:40>(v7552)
  t500 = extract<39:32>(v7552)
  t501 = extract<31:24>(v7552)
  t502 = extract<23:16>(v7552)
  t503 = extract<15:8>(v7552)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1426ff2e4: mov rax, qword ptr [r12]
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
    rbx = t2;

    // 0x1429da3b5: imul rdi, rsi
    rdi = v3099;

    // 0x1429da3b9: mov r10, r8
    r10 = v2947;

    // 0x1429da3cc: mov rbx, r11
    rbx = v2844;

    // 0x1429da3fd: mov rdx, rax
    rdx = v3079;

    // 0x1429da410: imul rdi, rsi
    rdi = v3201;

    // 0x1429da437: imul rdx, r13
    rdx = v3248;

    // 0x1429da43f: mov rcx, r10
    rcx = v3120;

    // 0x1429da487: imul rdi, r15
    rdi = v3338;

    // 0x1429da4ab: imul rcx, r14
    rcx = v3396;

    // 0x1429da4d3: imul rdx, r13
    rdx = v3481;

    // 0x1429da4f7: imul rcx, r15
    rcx = v3520;

    // 0x1429da521: mov r8, rdx
    r8 = v3575;

    // 0x1429da524: imul rdi, r14
    rdi = v3559;

    // 0x1429da528: mov r9, qword ptr [rbp - 0x68]
    r9 = v2962;

    // 0x1429da52c: mov rcx, r9
    rcx = v3589;

    // 0x1429da53d: mov rax, rcx
    rax = v3593;

    // 0x1429da543: mov rsi, rax
    rsi = v3604;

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

    // 0x1429da6e3: imul rdi, qword ptr [rbp - 8]
    rdi = v4160;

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
    r9 = t3;

    // 0x1429da844: imul r9, rdi
    r9 = t4;

    // 0x1429da848: mov rcx, r9
    rcx = v4598;

    // 0x1429da84b: shr rcx, 0x3c
    rcx = t5;

    // 0x1429da84f: mov r8, r9
    r8 = v4598;

    // 0x1429da852: shr r8, 0x20
    r8 = t6;

    // 0x1429da856: shr r8, cl
    r8 = t7;

    // 0x1429da863: mov r11, rsi
    r11 = v4587;

    // 0x1429da866: mov rbx, rsi
    rbx = v4587;

    // 0x1429da869: xor r11, r10
    r11 = t8;

    // 0x1429da86c: imul r11, r10
    r11 = t9;

    // 0x1429da870: mov rcx, r11
    rcx = v4640;

    // 0x1429da873: shr rcx, 0x3c
    rcx = t10;

    // 0x1429da877: mov rsi, r11
    rsi = v4640;

    // 0x1429da87a: shr rsi, 0x20
    rsi = t11;

    // 0x1429da87e: shr rsi, cl
    rsi = t12;

    // 0x1429da881: xor r8, r9
    r8 = t13;

    // 0x1429da884: imul r8, rdi
    r8 = t14;

    // 0x1429da888: xor rsi, r11
    rsi = t15;

    // 0x1429da88b: imul rsi, r10
    rsi = t16;

    // 0x1429da88f: xor r8, rsi
    r8 = t17;

    // 0x1429da89c: xor rdi, r8
    rdi = t18;

    // 0x1429da8a9: mov r9, rbx
    r9 = v4631;

    // 0x1429da8ac: xor r9, r8
    r9 = t19;

    // 0x1429da8af: imul r9, r8
    r9 = t20;

    // 0x1429da8b3: mov rcx, r9
    rcx = v4718;

    // 0x1429da8b6: shr rcx, 0x3c
    rcx = t21;

    // 0x1429da8ba: mov r10, r9
    r10 = v4718;

    // 0x1429da8bd: shr r10, 0x20
    r10 = t22;

    // 0x1429da8c1: shr r10, cl
    r10 = t23;

    // 0x1429da8c4: xor r10, r9
    r10 = t24;

    // 0x1429da8c7: imul r10, r8
    r10 = t25;

    // 0x1429da8cb: xor r10, rsi
    r10 = t26;

    // 0x1429da8d8: xor r8, r10
    r8 = t27;

    // 0x1429da8e5: mov r10, rbx
    r10 = v4631;

    // 0x1429da8e8: xor r10, r9
    r10 = t28;

    // 0x1429da8eb: imul r10, r9
    r10 = t29;

    // 0x1429da8ef: mov rcx, r10
    rcx = v4785;

    // 0x1429da8f2: shr rcx, 0x3c
    rcx = t30;

    // 0x1429da8f6: mov r11, r10
    r11 = v4785;

    // 0x1429da8f9: shr r11, 0x20
    r11 = t31;

    // 0x1429da8fd: shr r11, cl
    r11 = t32;

    // 0x1429da900: or r8, rdi
    r8 = t33;

    // 0x1429da903: xor r11, r10
    r11 = t34;

    // 0x1429da906: imul r11, r9
    r11 = t35;

    // 0x1429da90a: xor r11, rsi
    r11 = t36;

    // 0x1429da917: xor rcx, r11
    rcx = t37;

    // 0x1429da920: mov r9, qword ptr [rbp - 0x28]
    r9 = v2927;

    // 0x1429da935: sub r11, rax
    r11 = v4874;

    // 0x1429da938: imul r11, rdi
    r11 = v4876;

    // 0x1429da93c: or rcx, r8
    rcx = t38;

    // 0x1429da944: sete cl
    rcx = t39;

    // 0x1429da947: and ecx, r9d
    rcx = t40;

    // 0x1429da94a: mov r9, rcx
    r9 = v4900;

    // 0x1429da95b: mov r8, rbx
    r8 = v4631;

    // 0x1429da95e: xor r8, rdi
    r8 = t41;

    // 0x1429da961: imul r8, rdi
    r8 = t42;

    // 0x1429da965: mov rcx, r8
    rcx = v4931;

    // 0x1429da968: shr rcx, 0x3c
    rcx = t43;

    // 0x1429da96c: mov r10, r8
    r10 = v4931;

    // 0x1429da96f: shr r10, 0x20
    r10 = t44;

    // 0x1429da973: shr r10, cl
    r10 = t45;

    // 0x1429da976: xor r10, r8
    r10 = t46;

    // 0x1429da979: imul r10, rdi
    r10 = t47;

    // 0x1429da97d: xor r10, rsi
    r10 = t48;

    // 0x1429da987: add r11, rax
    r11 = v4884;

    // 0x1429da98a: mov rcx, r10
    rcx = v4971;

    // 0x1429da98d: sub rcx, r11
    rcx = t49;

    // 0x1429da99a: add r13, rcx
    r13 = t50;

    // 0x1429da9a7: mov r12, qword ptr [rbp - 0x48]
    r12 = v2910;

    // 0x1429da9ab: mov r8, r12
    r8 = v5019;

    // 0x1429da9ae: xor r8, rdi
    r8 = t51;

    // 0x1429da9b1: imul r8, rdi
    r8 = t52;

    // 0x1429da9b5: mov rcx, r8
    rcx = v5030;

    // 0x1429da9b8: shr rcx, 0x3c
    rcx = t53;

    // 0x1429da9bc: mov rsi, r8
    rsi = v5030;

    // 0x1429da9bf: shr rsi, 0x20
    rsi = t54;

    // 0x1429da9c3: shr rsi, cl
    rsi = t55;

    // 0x1429da9c6: imul r13, r9
    r13 = t56;

    // 0x1429da9ca: add r13, r11
    r13 = t57;

    // 0x1429da9cd: xor rsi, r8
    rsi = t58;

    // 0x1429da9d0: imul rsi, rdi
    rsi = t59;

    // 0x1429da9de: mov r9, r12
    r9 = v5019;

    // 0x1429da9e1: xor r9, r8
    r9 = t60;

    // 0x1429da9e4: imul r9, r8
    r9 = t61;

    // 0x1429da9e8: mov rcx, r9
    rcx = v5093;

    // 0x1429da9eb: shr rcx, 0x3c
    rcx = t62;

    // 0x1429da9ef: mov rdi, r9
    rdi = v5093;

    // 0x1429da9f2: shr rdi, 0x20
    rdi = t63;

    // 0x1429da9f6: shr rdi, cl
    rdi = t64;

    // 0x1429da9f9: xor rdi, r9
    rdi = t65;

    // 0x1429da9fc: imul rdi, r8
    rdi = t66;

    // 0x1429daa00: xor rdi, rsi
    rdi = t67;

    // 0x1429daa0d: mov r9, r12
    r9 = v5019;

    // 0x1429daa10: xor r9, r8
    r9 = t68;

    // 0x1429daa13: imul r9, r8
    r9 = t69;

    // 0x1429daa17: mov rcx, r9
    rcx = v5151;

    // 0x1429daa1a: shr rcx, 0x3c
    rcx = t70;

    // 0x1429daa1e: mov r10, r9
    r10 = v5151;

    // 0x1429daa21: shr r10, 0x20
    r10 = t71;

    // 0x1429daa25: shr r10, cl
    r10 = t72;

    // 0x1429daa32: xor rcx, rdi
    rcx = t73;

    // 0x1429daa35: xor r10, r9
    r10 = t74;

    // 0x1429daa38: imul r10, r8
    r10 = t75;

    // 0x1429daa3c: xor r10, rsi
    r10 = t76;

    // 0x1429daa49: xor rdi, r10
    rdi = t77;

    // 0x1429daa4c: mov r8, r15
    r8 = v4144;

    // 0x1429daa5e: sub rax, r13
    rax = t78;

    // 0x1429daa6c: imul rax, r9
    rax = v5229;

    // 0x1429daa70: mov r14, rax
    r14 = v5250;

    // 0x1429daa73: or rdi, rcx
    rdi = t79;

    // 0x1429daa76: sete dil
    rdi = t80;

    // 0x1429daa7a: and dil, r8b
    rdi = t81;

    // 0x1429daa87: mov r9, r12
    r9 = v5019;

    // 0x1429daa8a: xor r9, r8
    r9 = t82;

    // 0x1429daa8d: imul r9, r8
    r9 = t83;

    // 0x1429daa91: mov rcx, r9
    rcx = v5283;

    // 0x1429daa94: shr rcx, 0x3c
    rcx = t84;

    // 0x1429daa98: mov r11, r9
    r11 = v5283;

    // 0x1429daa9b: shr r11, 0x20
    r11 = t85;

    // 0x1429daa9f: shr r11, cl
    r11 = t86;

    // 0x1429daaa2: xor r11, r9
    r11 = t87;

    // 0x1429daaa5: imul r11, r8
    r11 = t88;

    // 0x1429daaa9: xor r11, rsi
    r11 = t89;

    // 0x1429daac6: mov r8, qword ptr [rbp - 0x20]
    r8 = v3443;

    // 0x1429daace: sete r9b
    r9 = t90;

    // 0x1429daad2: mov rbx, r9
    rbx = v5353;

    // 0x1429daadf: mov r10, r12
    r10 = v5019;

    // 0x1429daae2: xor r10, r8
    r10 = t91;

    // 0x1429daae5: imul r10, r8
    r10 = t92;

    // 0x1429daae9: mov rcx, r10
    rcx = v5368;

    // 0x1429daaec: shr rcx, 0x3c
    rcx = t93;

    // 0x1429daaf0: mov r9, r10
    r9 = v5368;

    // 0x1429daaf3: shr r9, 0x20
    r9 = t94;

    // 0x1429daaf7: shr r9, cl
    r9 = t95;

    // 0x1429daafa: movzx ecx, dil
    rcx = t96;

    // 0x1429daafe: and ebx, ecx
    rbx = t97;

    // 0x1429dab00: mov rax, rbx
    rax = v5402;

    // 0x1429dab07: xor r9, r10
    r9 = t98;

    // 0x1429dab0a: imul r9, r8
    r9 = t99;

    // 0x1429dab0e: xor r9, rsi
    r9 = t100;

    // 0x1429dab11: sub r9, r13
    r9 = t101;

    // 0x1429dab14: mov r12, r14
    r12 = v5254;

    // 0x1429dab1b: sub r9, r14
    r9 = t102;

    // 0x1429dab28: add rsi, r9
    rsi = t103;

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
    rsi = t104;

    // 0x1429dabdc: mov r10, qword ptr [rbp - 8]
    r10 = v3044;

    // 0x1429dabe3: lea r11, [r12 + rsi]
    r11 = t105;

    // 0x1429dabe7: add r11, r13
    r11 = t106;

    // 0x1429dabf4: sub rbx, r11
    rbx = t107;

    // 0x1429dabff: imul rbx, rax
    rbx = v5695;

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
    rcx = t108;

    // 0x1429dacad: sub rcx, qword ptr [rbp - 0x30]
    rcx = t109;

    // 0x1429dacb1: sub rcx, rsi
    rcx = t110;

    // 0x1429dacb4: sub rcx, rbx
    rcx = t111;

    // 0x1429dacc1: add rax, rcx
    rax = t112;

    // 0x1429dacc4: add r11, qword ptr [rbp - 0x90]
    r11 = t113;

    // 0x1429daccb: add r11, rbx
    r11 = t114;

    // 0x1429dacd8: add rcx, r11
    rcx = t115;

    // 0x1429dacdf: add rcx, rax
    rcx = v5978;

    // 0x1429dacf0: mov rax, qword ptr [rbp - 0x10]
    rax = v3140;

    // 0x1429dad3f: mov rax, qword ptr [rbp - 0x88]
    rax = v3003;

    // 0x1429dad53: mov r12, qword ptr [rbp - 0x58]
    r12 = v2805;

    // 0x1429dad57: imul r8, r12
    r8 = t116;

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
    rax = t117;

    // 0x1429dadb6: sub rcx, rax
    rcx = t118;

    // 0x1429dadc3: add r9, rcx
    r9 = t119;

    // 0x1429dadc6: mov rax, qword ptr [rbp - 0xb8]
    rax = v5237;

    // 0x1429dadcd: imul r9, rax
    r9 = v6245;

    // 0x1429dadd8: sub rcx, r9
    rcx = t120;

    // 0x1429dade5: add r13, rcx
    r13 = t121;

    // 0x1429dade8: mov r11, qword ptr [rbp - 0x38]
    r11 = v5402;

    // 0x1429dadec: imul r13, r11
    r13 = t122;

    // 0x1429dadf0: or r11, rax
    r11 = t123;

    // 0x1429dadfd: mov rax, qword ptr [rbp - 0x50]
    rax = v4449;

    // 0x1429dae04: imul r9, rsi
    r9 = v6305;

    // 0x1429dae0b: mov rax, qword ptr [rbp - 0xc0]
    rax = v4971;

    // 0x1429dae12: sub rax, r9
    rax = t124;

    // 0x1429dae1f: add r10, rax
    r10 = t125;

    // 0x1429dae22: imul r10, rdi
    r10 = t126;

    // 0x1429dae26: add r10, r9
    r10 = t127;

    // 0x1429dae29: sub r14, r10
    r14 = t128;

    // 0x1429dae36: add r15, r14
    r15 = t129;

    // 0x1429dae39: sub rcx, r13
    rcx = t130;

    // 0x1429dae46: add rbx, rcx
    rbx = t131;

    // 0x1429dae49: mov rax, qword ptr [rbp - 0x48]
    rax = v5703;

    // 0x1429dae4d: imul rbx, rax
    rbx = v6385;

    // 0x1429dae51: sub rcx, rbx
    rcx = t132;

    // 0x1429dae5e: add rdx, rcx
    rdx = t133;

    // 0x1429dae61: mov r14, qword ptr [rbp - 0x40]
    r14 = v5840;

    // 0x1429dae71: or r14, rax
    r14 = v6393;

    // 0x1429dae74: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3120;

    // 0x1429dae7b: mov rax, rsi
    rax = v6445;

    // 0x1429dae7e: sub rax, r12
    rax = t134;

    // 0x1429dae81: add rax, qword ptr [rbp - 0x30]
    rax = t135;

    // 0x1429dae85: sub r8, r12
    r8 = t136;

    // 0x1429dae88: mov r9, rdi
    r9 = v6218;

    // 0x1429dae8b: imul r8, rdi
    r8 = t137;

    // 0x1429dae8f: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5603;

    // 0x1429dae93: sub rcx, r12
    rcx = t138;

    // 0x1429dae96: sub rcx, r8
    rcx = t139;

    // 0x1429dae99: imul rcx, r11
    rcx = t140;

    // 0x1429dae9d: sub rax, r8
    rax = t141;

    // 0x1429daea0: sub rax, rcx
    rax = t142;

    // 0x1429daead: add rdx, rax
    rdx = t143;

    // 0x1429daeb0: add r8, r12
    r8 = t144;

    // 0x1429daeb3: add r8, rcx
    r8 = t145;

    // 0x1429daeb6: imul rdx, r14
    rdx = v6519;

    // 0x1429daeba: add r8, rdx
    r8 = t146;

    // 0x1429daebd: mov r12, qword ptr [rbp - 0xd0]
    r12 = v2673;

    // 0x1429daec4: mov rax, qword ptr [rbp - 0x18]
    rax = v5990;

    // 0x1429daed1: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2818;

    // 0x1429daed8: mov rax, qword ptr [rbp - 0xe0]
    rax = v2975;

    // 0x1429daedf: sub rdx, rax
    rdx = t147;

    // 0x1429daee2: mov rdi, qword ptr [rbp - 8]
    rdi = v6139;

    // 0x1429daee6: or rdi, r9
    rdi = t148;

    // 0x1429daee9: imul rdx, rdi
    rdx = t149;

    // 0x1429daef1: add rdx, rax
    rdx = t150;

    // 0x1429daf05: sub rsi, rdx
    rsi = t151;

    // 0x1429daf08: add rax, rsi
    rax = t152;

    // 0x1429daf0b: imul rax, r11
    rax = t153;

    // 0x1429daf0f: mov rcx, qword ptr [rbp - 0x60]
    rcx = v2831;

    // 0x1429daf13: sub rcx, rdx
    rcx = t154;

    // 0x1429daf16: sub rcx, rax
    rcx = t155;

    // 0x1429daf19: add rax, rdx
    rax = t156;

    // 0x1429daf1c: imul rcx, r14
    rcx = v6665;

    // 0x1429daf20: add rax, rcx
    rax = t157;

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
    rax = t158;

    // 0x1429daf6b: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v6053;

    // 0x1429daf72: sub rdi, rcx
    rdi = v6783;

    // 0x1429daf75: mov rdx, rcx
    rdx = v6760;

    // 0x1429daf78: sub rdi, rax
    rdi = t159;

    // 0x1429daf85: add rcx, rdi
    rcx = t160;

    // 0x1429daf88: add rdx, rax
    rdx = v6779;

    // 0x1429daf8b: sub rsi, rax
    rsi = t161;

    // 0x1429daf8e: imul rcx, r11
    rcx = t162;

    // 0x1429daf92: add rdx, rcx
    rdx = t163;

    // 0x1429daf95: sub rsi, rcx
    rsi = t164;

    // 0x1429daf98: imul rsi, r14
    rsi = v6841;

    // 0x1429daf9c: add rsi, rdx
    rsi = t165;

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
    r8 = t166;

    // 0x1429db01c: sub rdx, r8
    rdx = t167;

    // 0x1429db01f: add rcx, r8
    rcx = t168;

    // 0x1429db02c: add rax, rcx
    rax = t169;

    // 0x1429db02f: imul rdx, r14
    rdx = v7014;

    // 0x1429db033: add rax, rdx
    rax = t170;

    // 0x1429db03e: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2988;

    // 0x1429db045: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5603;

    // 0x1429db049: sub rcx, rdx
    rcx = v7063;

    // 0x1429db04c: imul rcx, qword ptr [rbp - 8]
    rcx = t171;

    // 0x1429db051: mov rax, qword ptr [rbp - 0x60]
    rax = v2831;

    // 0x1429db055: sub rax, rdx
    rax = v7079;

    // 0x1429db058: sub rax, rcx
    rax = t172;

    // 0x1429db05b: imul rax, r11
    rax = t173;

    // 0x1429db05f: add rax, rcx
    rax = t174;

    // 0x1429db062: add rdx, rax
    rdx = v7101;

    // 0x1429db065: neg rax
    rax = t175;

    // 0x1429db068: imul rax, r14
    rax = v7117;

    // 0x1429db06c: add rax, rdx
    rax = t176;

    // 0x1429db077: add r10, qword ptr [rbp - 0x90]
    r10 = t177;

    // 0x1429db088: add rax, r10
    rax = t178;

    // 0x1429db08b: add rax, r15
    rax = v7158;

    // 0x1429db096: add rsi, qword ptr [rbp - 0x80]
    rsi = v2937;

    // 0x1429db09e: add rsi, qword ptr [rbp - 0x58]
    rsi = t179;

    // 0x1429db0a2: add rsi, qword ptr [rbp - 0x98]
    rsi = t180;

    // 0x1429db0a9: add rsi, r13
    rsi = t181;

    // 0x1429db0ac: add rsi, rbx
    rsi = t182;

    // 0x1429db0af: add rsi, qword ptr [rbp - 0x50]
    rsi = v7225;

    // 0x1429db0bd: add rax, rsi
    rax = t183;

    // 0x1429db0c0: add rax, qword ptr [rbp - 0x18]
    rax = t184;

    // 0x1429db0cb: pop rbp
    rbp = v2057;

    // 0x14042be7c: mov rsp, r12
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

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7129;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001ac2a: mov rsi, r8
    rsi = v7291;

    // 0x14001ac2d: mov rbx, rdx
    rbx = v7341;

    // 0x14001ac30: mov rdi, rcx
    rdi = v7285;

    // 0x14001ac3d: imul rdx, rax
    rdx = t185;

    // 0x14001ac41: mov r15, rdx
    r15 = v7558;

    // 0x14001ac44: shr r15, 0x20
    r15 = t186;

    // 0x14001ac48: mov rcx, rdx
    rcx = v7558;

    // 0x14001ac4b: shr rcx, 0x3c
    rcx = t187;

    // 0x14001ac4f: shr r15, cl
    r15 = t188;

    // 0x14001ac52: movabs r12, 0x21ad7d4647644a01
    r12 = 0x21ad7d4647644a01;

    // 0x14001ac5c: xor r15, rdx
    r15 = t189;

    // 0x14001ac5f: imul r15, rax
    r15 = t190;

    // 0x14001ac63: xor r15, rbx
    r15 = t191;

    // 0x14001ac70: imul rax, r15
    rax = t192;

    // 0x14001ac7e: xor r8, rax
    r8 = t193;

    // 0x14001ac81: xor r13d, r13d
    r13 = 0x0;

    // 0x14001ac84: lea r14, [rsp + 0x20]
    r14 = 0x7fff001feec0;

    // 0x14001ac89: mov rcx, r14
    rcx = v7629;

    // 0x14027c200: mov rax, rcx
    rax = v7631;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee10;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t194;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t195;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t196;
    *(uint8_t*)0x7fff001fee4e = t197;
    *(uint8_t*)0x7fff001fee4d = t198;
    *(uint8_t*)0x7fff001fee4c = t199;
    *(uint8_t*)0x7fff001fee4b = t200;
    *(uint8_t*)0x7fff001fee4a = t201;
    *(uint8_t*)0x7fff001fee49 = t202;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t210;
    *(uint8_t*)0x7fff001fee96 = t211;
    *(uint8_t*)0x7fff001fee95 = t212;
    *(uint8_t*)0x7fff001fee94 = t213;
    *(uint8_t*)0x7fff001fee93 = t214;
    *(uint8_t*)0x7fff001fee92 = t215;
    *(uint8_t*)0x7fff001fee91 = t216;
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
    *(uint8_t*)0x7fff001feecf = t217;
    *(uint8_t*)0x7fff001feece = t218;
    *(uint8_t*)0x7fff001feecd = t219;
    *(uint8_t*)0x7fff001feecc = t220;
    *(uint8_t*)0x7fff001feecb = t221;
    *(uint8_t*)0x7fff001feeca = t222;
    *(uint8_t*)0x7fff001feec9 = t223;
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
    *(uint8_t*)0x7fff001fee27 = t224;
    *(uint8_t*)0x7fff001fee26 = t225;
    *(uint8_t*)0x7fff001fee25 = t226;
    *(uint8_t*)0x7fff001fee24 = t227;
    *(uint8_t*)0x7fff001fee23 = t228;
    *(uint8_t*)0x7fff001fee22 = t229;
    *(uint8_t*)0x7fff001fee21 = t230;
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
    *(uint8_t*)0x7fff001fef2f = t231;
    *(uint8_t*)0x7fff001fef2e = t232;
    *(uint8_t*)0x7fff001fef2d = t233;
    *(uint8_t*)0x7fff001fef2c = t234;
    *(uint8_t*)0x7fff001fef2b = t235;
    *(uint8_t*)0x7fff001fef2a = t236;
    *(uint8_t*)0x7fff001fef29 = t237;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t238;
    *(uint8_t*)0x7fff001fef3e = t239;
    *(uint8_t*)0x7fff001fef3d = t240;
    *(uint8_t*)0x7fff001fef3c = t241;
    *(uint8_t*)0x7fff001fef3b = t242;
    *(uint8_t*)0x7fff001fef3a = t243;
    *(uint8_t*)0x7fff001fef39 = t244;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t245;
    *(uint8_t*)0x7fff001fef46 = t246;
    *(uint8_t*)0x7fff001fef45 = t247;
    *(uint8_t*)0x7fff001fef44 = t248;
    *(uint8_t*)0x7fff001fef43 = t249;
    *(uint8_t*)0x7fff001fef42 = t250;
    *(uint8_t*)0x7fff001fef41 = t251;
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
    *(uint8_t*)0x7fff001fef67 = t252;
    *(uint8_t*)0x7fff001fef66 = t253;
    *(uint8_t*)0x7fff001fef65 = t254;
    *(uint8_t*)0x7fff001fef64 = t255;
    *(uint8_t*)0x7fff001fef63 = t256;
    *(uint8_t*)0x7fff001fef62 = t257;
    *(uint8_t*)0x7fff001fef61 = t258;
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

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t259;
    *(uint8_t*)0x7fff001fef96 = t260;
    *(uint8_t*)0x7fff001fef95 = t261;
    *(uint8_t*)0x7fff001fef94 = t262;
    *(uint8_t*)0x7fff001fef93 = t263;
    *(uint8_t*)0x7fff001fef92 = t264;
    *(uint8_t*)0x7fff001fef91 = t265;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t266;
    *(uint8_t*)0x7fff001fef9e = t267;
    *(uint8_t*)0x7fff001fef9d = t268;
    *(uint8_t*)0x7fff001fef9c = t269;
    *(uint8_t*)0x7fff001fef9b = t270;
    *(uint8_t*)0x7fff001fef9a = t271;
    *(uint8_t*)0x7fff001fef99 = t272;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t273;
    *(uint8_t*)0x7fff001fefb6 = t274;
    *(uint8_t*)0x7fff001fefb5 = t275;
    *(uint8_t*)0x7fff001fefb4 = t276;
    *(uint8_t*)0x7fff001fefb3 = t277;
    *(uint8_t*)0x7fff001fefb2 = t278;
    *(uint8_t*)0x7fff001fefb1 = t279;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403e0758: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1426ff2f5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1426ff306: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1429da258: push rbp
    *(uint8_t*)0x7fff001fee37 = t252;
    *(uint8_t*)0x7fff001fee36 = t253;
    *(uint8_t*)0x7fff001fee35 = t254;
    *(uint8_t*)0x7fff001fee34 = t255;
    *(uint8_t*)0x7fff001fee33 = t256;
    *(uint8_t*)0x7fff001fee32 = t257;
    *(uint8_t*)0x7fff001fee31 = t258;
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
    *(uint8_t*)0x7fff001feddf = t280;
    *(uint8_t*)0x7fff001fedde = t281;
    *(uint8_t*)0x7fff001feddd = t282;
    *(uint8_t*)0x7fff001feddc = t283;
    *(uint8_t*)0x7fff001feddb = t284;
    *(uint8_t*)0x7fff001fedda = t285;
    *(uint8_t*)0x7fff001fedd9 = t286;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x1429da27c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t287;
    *(uint8_t*)0x7fff001fed46 = t288;
    *(uint8_t*)0x7fff001fed45 = t289;
    *(uint8_t*)0x7fff001fed44 = t290;
    *(uint8_t*)0x7fff001fed43 = t291;
    *(uint8_t*)0x7fff001fed42 = t292;
    *(uint8_t*)0x7fff001fed41 = t293;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x1429da288: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t294;
    *(uint8_t*)0x7fff001fedd6 = t295;
    *(uint8_t*)0x7fff001fedd5 = t296;
    *(uint8_t*)0x7fff001fedd4 = t297;
    *(uint8_t*)0x7fff001fedd3 = t298;
    *(uint8_t*)0x7fff001fedd2 = t299;
    *(uint8_t*)0x7fff001fedd1 = t300;
    *(uint64_t*)0x7fff001fedd0 = v2831;

    // 0x1429da2ad: cmp r11, rax
    *(bytes<0>*)<sym> = 0xae07f4f39cf298c4;

    // 0x1429da2e6: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t301;
    *(uint8_t*)0x7fff001fedee = t302;
    *(uint8_t*)0x7fff001feded = t303;
    *(uint8_t*)0x7fff001fedec = t304;
    *(uint8_t*)0x7fff001fedeb = t305;
    *(uint8_t*)0x7fff001fedea = t306;
    *(uint8_t*)0x7fff001fede9 = t307;
    *(uint64_t*)0x7fff001fede8 = v2910;

    // 0x1429da30a: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = t308;
    *(uint8_t*)0x7fff001fed4e = t309;
    *(uint8_t*)0x7fff001fed4d = t310;
    *(uint8_t*)0x7fff001fed4c = t311;
    *(uint8_t*)0x7fff001fed4b = t312;
    *(uint8_t*)0x7fff001fed4a = t313;
    *(uint8_t*)0x7fff001fed49 = t314;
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
    *(uint8_t*)0x7fff001fed57 = t315;
    *(uint8_t*)0x7fff001fed56 = t316;
    *(uint8_t*)0x7fff001fed55 = t317;
    *(uint8_t*)0x7fff001fed54 = t318;
    *(uint8_t*)0x7fff001fed53 = t319;
    *(uint8_t*)0x7fff001fed52 = t320;
    *(uint8_t*)0x7fff001fed51 = t321;
    *(uint64_t*)0x7fff001fed50 = v2975;

    // 0x1429da334: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = t322;
    *(uint8_t*)0x7fff001fed3e = t323;
    *(uint8_t*)0x7fff001fed3d = t324;
    *(uint8_t*)0x7fff001fed3c = t325;
    *(uint8_t*)0x7fff001fed3b = t326;
    *(uint8_t*)0x7fff001fed3a = t327;
    *(uint8_t*)0x7fff001fed39 = t328;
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
    *(bytes<0>*)<sym> = 0xd66d030ef5991a;

    // 0x1429da37f: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x4650a1739e214e7c;

    // 0x1429da393: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x4650a1739e214e7b;

    // 0x1429da3ec: mov qword ptr [rdi + rdx], r8
    *(uint8_t*)0x7fff001fed37 = 0x3;
    *(uint8_t*)0x7fff001fed36 = 0xb;
    *(uint8_t*)0x7fff001fed35 = 0x71;
    *(uint8_t*)0x7fff001fed34 = 0xe1;
    *(uint64_t*)0x7fff001fed30 = v3159;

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
    *(uint8_t*)0x7fff001fed33 = 0x7d;
    *(uint8_t*)0x7fff001fed32 = 0x9d;
    *(uint8_t*)0x7fff001fed31 = 0x18;
    *(uint32_t*)0x7fff001fed30 = 0x7d9d18cc;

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
    *(bytes<0>*)<sym> = t329;

    // 0x1429da94d: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t330;
    *(uint8_t*)0x7fff001fee0e = t331;
    *(uint8_t*)0x7fff001fee0d = t332;
    *(uint8_t*)0x7fff001fee0c = t333;
    *(uint8_t*)0x7fff001fee0b = t334;
    *(uint8_t*)0x7fff001fee0a = t335;
    *(uint8_t*)0x7fff001fee09 = t336;
    *(uint64_t*)0x7fff001fee08 = v4900;

    // 0x1429da980: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = t337;
    *(uint8_t*)0x7fff001fed76 = t338;
    *(uint8_t*)0x7fff001fed75 = t339;
    *(uint8_t*)0x7fff001fed74 = t340;
    *(uint8_t*)0x7fff001fed73 = t341;
    *(uint8_t*)0x7fff001fed72 = t342;
    *(uint8_t*)0x7fff001fed71 = t343;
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
    *(bytes<0>*)<sym> = t344;

    // 0x1429daafa: movzx ecx, dil
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x1429daafe: and ebx, ecx
    *(bytes<0>*)<sym> = t347;

    // 0x1429dab03: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t348;
    *(uint8_t*)0x7fff001fedfe = t349;
    *(uint8_t*)0x7fff001fedfd = t350;
    *(uint8_t*)0x7fff001fedfc = t351;
    *(uint8_t*)0x7fff001fedfb = t352;
    *(uint8_t*)0x7fff001fedfa = t353;
    *(uint8_t*)0x7fff001fedf9 = t354;
    *(uint64_t*)0x7fff001fedf8 = v5402;

    // 0x1429dab17: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t355;
    *(uint8_t*)0x7fff001fee06 = t356;
    *(uint8_t*)0x7fff001fee05 = t357;
    *(uint8_t*)0x7fff001fee04 = t358;
    *(uint8_t*)0x7fff001fee03 = t359;
    *(uint8_t*)0x7fff001fee02 = t360;
    *(uint8_t*)0x7fff001fee01 = t361;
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
    *(uint64_t*)0x7fff001fee10 = v5603;

    // 0x1429dac48: mov qword ptr [rcx + rdx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xab;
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
    *(uint8_t*)0x7fff001fee1f = t362;
    *(uint8_t*)0x7fff001fee1e = t363;
    *(uint8_t*)0x7fff001fee1d = t364;
    *(uint8_t*)0x7fff001fee1c = t365;
    *(uint8_t*)0x7fff001fee1b = t366;
    *(uint8_t*)0x7fff001fee1a = t367;
    *(uint8_t*)0x7fff001fee19 = t368;
    *(uint64_t*)0x7fff001fee18 = v5990;

    // 0x1429dacf7: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x2f;
    *(uint8_t*)0x7fff001fee06 = 0x52;
    *(uint8_t*)0x7fff001fee05 = 0x25;
    *(uint8_t*)0x7fff001fee04 = 0xa8;
    *(uint8_t*)0x7fff001fee03 = 0x9c;
    *(uint8_t*)0x7fff001fee02 = 0x37;
    *(uint8_t*)0x7fff001fee01 = 0x8a;
    *(uint64_t*)0x7fff001fee00 = v6013;

    // 0x1429dad08: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x8f;
    *(uint8_t*)0x7fff001fed86 = 0xd6;
    *(uint8_t*)0x7fff001fed85 = 0x16;
    *(uint8_t*)0x7fff001fed84 = 0xfd;
    *(uint8_t*)0x7fff001fed83 = 0x39;
    *(uint8_t*)0x7fff001fed82 = 0x5a;
    *(uint8_t*)0x7fff001fed81 = 0xc2;
    *(uint64_t*)0x7fff001fed80 = v6033;

    // 0x1429dad1c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x1f;
    *(uint8_t*)0x7fff001fed8e = 0x36;
    *(uint8_t*)0x7fff001fed8d = 0x3c;
    *(uint8_t*)0x7fff001fed8c = 0x43;
    *(uint8_t*)0x7fff001fed8b = 0xab;
    *(uint8_t*)0x7fff001fed8a = 0xab;
    *(uint8_t*)0x7fff001fed89 = 0x4a;
    *(uint64_t*)0x7fff001fed88 = v6053;

    // 0x1429dad30: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa9;
    *(uint8_t*)0x7fff001fed96 = 0x2e;
    *(uint8_t*)0x7fff001fed95 = 0x5d;
    *(uint8_t*)0x7fff001fed94 = 0x69;
    *(uint8_t*)0x7fff001fed93 = 0xcb;
    *(uint8_t*)0x7fff001fed92 = 0x70;
    *(uint8_t*)0x7fff001fed91 = 0x1e;
    *(uint64_t*)0x7fff001fed90 = v6073;

    // 0x1429dad6c: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6139;

    // 0x1429dad96: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v6185;

    // 0x1429dadb2: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t369;
    *(uint8_t*)0x7fff001fedde = t370;
    *(uint8_t*)0x7fff001feddd = t371;
    *(uint8_t*)0x7fff001feddc = t372;
    *(uint8_t*)0x7fff001feddb = t373;
    *(uint8_t*)0x7fff001fedda = t374;
    *(uint8_t*)0x7fff001fedd9 = t375;
    *(uint64_t*)0x7fff001fedd8 = v6220;

    // 0x1429dadd1: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t376;
    *(uint8_t*)0x7fff001fed9e = t377;
    *(uint8_t*)0x7fff001fed9d = t378;
    *(uint8_t*)0x7fff001fed9c = t379;
    *(uint8_t*)0x7fff001fed9b = t380;
    *(uint8_t*)0x7fff001fed9a = t381;
    *(uint8_t*)0x7fff001fed99 = t382;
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
    *(uint8_t*)0x7fff001fee47 = t383;
    *(uint8_t*)0x7fff001fee46 = t384;
    *(uint8_t*)0x7fff001fee45 = t385;
    *(uint8_t*)0x7fff001fee44 = t386;
    *(uint8_t*)0x7fff001fee43 = t387;
    *(uint8_t*)0x7fff001fee42 = t388;
    *(uint8_t*)0x7fff001fee41 = t389;
    *(uint64_t*)0x7fff001fee40 = v6557;

    // 0x1429daecc: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t390;
    *(uint8_t*)0x7fff001fee4e = t391;
    *(uint8_t*)0x7fff001fee4d = t392;
    *(uint8_t*)0x7fff001fee4c = t393;
    *(uint8_t*)0x7fff001fee4b = t394;
    *(uint8_t*)0x7fff001fee4a = t395;
    *(uint8_t*)0x7fff001fee49 = t396;
    *(uint64_t*)0x7fff001fee48 = v6547;

    // 0x1429daeed: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t397;
    *(uint8_t*)0x7fff001fee2e = t398;
    *(uint8_t*)0x7fff001fee2d = t399;
    *(uint8_t*)0x7fff001fee2c = t400;
    *(uint8_t*)0x7fff001fee2b = t401;
    *(uint8_t*)0x7fff001fee2a = t402;
    *(uint8_t*)0x7fff001fee29 = t403;
    *(uint64_t*)0x7fff001fee28 = v6595;

    // 0x1429daf23: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
    *(uint64_t*)0x7fff001fee70 = v6685;

    // 0x1429daf9f: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t411;
    *(uint8_t*)0x7fff001fef2e = t412;
    *(uint8_t*)0x7fff001fef2d = t413;
    *(uint8_t*)0x7fff001fef2c = t414;
    *(uint8_t*)0x7fff001fef2b = t415;
    *(uint8_t*)0x7fff001fef2a = t416;
    *(uint8_t*)0x7fff001fef29 = t417;
    *(uint64_t*)0x7fff001fef28 = v6853;

    // 0x1429db036: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t418;
    *(uint8_t*)0x7fff001fef36 = t419;
    *(uint8_t*)0x7fff001fef35 = t420;
    *(uint8_t*)0x7fff001fef34 = t421;
    *(uint8_t*)0x7fff001fef33 = t422;
    *(uint8_t*)0x7fff001fef32 = t423;
    *(uint8_t*)0x7fff001fef31 = t424;
    *(uint64_t*)0x7fff001fef30 = v7044;

    // 0x1429db06f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t425;
    *(uint8_t*)0x7fff001fefb6 = t426;
    *(uint8_t*)0x7fff001fefb5 = t427;
    *(uint8_t*)0x7fff001fefb4 = t428;
    *(uint8_t*)0x7fff001fefb3 = t429;
    *(uint8_t*)0x7fff001fefb2 = t430;
    *(uint8_t*)0x7fff001fefb1 = t431;
    *(uint64_t*)0x7fff001fefb0 = v7129;

    // 0x1429db08e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t432;
    *(uint8_t*)0x7fff001fefde = t433;
    *(uint8_t*)0x7fff001fefdd = t434;
    *(uint8_t*)0x7fff001fefdc = t435;
    *(uint8_t*)0x7fff001fefdb = t436;
    *(uint8_t*)0x7fff001fefda = t437;
    *(uint8_t*)0x7fff001fefd9 = t438;
    *(uint64_t*)0x7fff001fefd8 = v7166;

    // 0x14042be7f: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0xbe;
    *(uint64_t*)0x7fff001fee38 = 0x14042be84;

    // 0x14042be8c: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0xbe;
    *(uint64_t*)0x7fff001feff8 = 0x14042be90;

    // 0x14001abe8: push r15
    *(uint8_t*)0x7fff001feff7 = t439;
    *(uint8_t*)0x7fff001feff6 = t440;
    *(uint8_t*)0x7fff001feff5 = t441;
    *(uint8_t*)0x7fff001feff4 = t442;
    *(uint8_t*)0x7fff001feff3 = t443;
    *(uint8_t*)0x7fff001feff2 = t444;
    *(uint8_t*)0x7fff001feff1 = t445;
    *(uint64_t*)0x7fff001feff0 = v7321;

    // 0x14001abea: push r14
    *(uint8_t*)0x7fff001fefef = t446;
    *(uint8_t*)0x7fff001fefee = t447;
    *(uint8_t*)0x7fff001fefed = t448;
    *(uint8_t*)0x7fff001fefec = t449;
    *(uint8_t*)0x7fff001fefeb = t450;
    *(uint8_t*)0x7fff001fefea = t451;
    *(uint8_t*)0x7fff001fefe9 = t452;
    *(uint64_t*)0x7fff001fefe8 = v7297;

    // 0x14001abec: push r13
    *(uint8_t*)0x7fff001fefe7 = t453;
    *(uint8_t*)0x7fff001fefe6 = t454;
    *(uint8_t*)0x7fff001fefe5 = t455;
    *(uint8_t*)0x7fff001fefe4 = t456;
    *(uint8_t*)0x7fff001fefe3 = t457;
    *(uint8_t*)0x7fff001fefe2 = t458;
    *(uint8_t*)0x7fff001fefe1 = t459;
    *(uint64_t*)0x7fff001fefe0 = v7319;

    // 0x14001abee: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v7295;

    // 0x14001abf0: push rsi
    *(uint8_t*)0x7fff001fefd7 = t460;
    *(uint8_t*)0x7fff001fefd6 = t461;
    *(uint8_t*)0x7fff001fefd5 = t462;
    *(uint8_t*)0x7fff001fefd4 = t463;
    *(uint8_t*)0x7fff001fefd3 = t464;
    *(uint8_t*)0x7fff001fefd2 = t465;
    *(uint8_t*)0x7fff001fefd1 = t466;
    *(uint64_t*)0x7fff001fefd0 = v7305;

    // 0x14001abf1: push rdi
    *(uint8_t*)0x7fff001fefcf = t467;
    *(uint8_t*)0x7fff001fefce = t468;
    *(uint8_t*)0x7fff001fefcd = t469;
    *(uint8_t*)0x7fff001fefcc = t470;
    *(uint8_t*)0x7fff001fefcb = t471;
    *(uint8_t*)0x7fff001fefca = t472;
    *(uint8_t*)0x7fff001fefc9 = t473;
    *(uint64_t*)0x7fff001fefc8 = v7337;

    // 0x14001abf2: push rbx
    *(uint8_t*)0x7fff001fefc7 = t474;
    *(uint8_t*)0x7fff001fefc6 = t475;
    *(uint8_t*)0x7fff001fefc5 = t476;
    *(uint8_t*)0x7fff001fefc4 = t477;
    *(uint8_t*)0x7fff001fefc3 = t478;
    *(uint8_t*)0x7fff001fefc2 = t479;
    *(uint8_t*)0x7fff001fefc1 = t480;
    *(uint64_t*)0x7fff001fefc0 = v7335;

    // 0x14001abfa: movdqa xmmword ptr [rsp + 0x110], xmm10
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14001ac04: movdqa xmmword ptr [rsp + 0x100], xmm9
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

    // 0x14001ac0e: movdqa xmmword ptr [rsp + 0xf0], xmm8
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14001ac18: movdqa xmmword ptr [rsp + 0xe0], xmm7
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

    // 0x14001ac21: movdqa xmmword ptr [rsp + 0xd0], xmm6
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

    // 0x14001ac8e: call 0x14027c200
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x1;
    *(uint8_t*)0x7fff001fee99 = 0xac;
    *(uint64_t*)0x7fff001fee98 = 0x14001ac93;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t481;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t482;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fee97 = t483;
    *(uint8_t*)0x7fff001fee96 = t484;
    *(uint8_t*)0x7fff001fee95 = t485;
    *(uint8_t*)0x7fff001fee94 = t486;
    *(uint8_t*)0x7fff001fee93 = t487;
    *(uint8_t*)0x7fff001fee92 = t488;
    *(uint8_t*)0x7fff001fee91 = t489;
    *(uint64_t*)0x7fff001fee90 = v7554;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x1;
    *(uint8_t*)0x7fff001fee8b = 0x40;
    *(uint8_t*)0x7fff001fee8a = 0x27;
    *(uint8_t*)0x7fff001fee89 = 0xc3;
    *(uint64_t*)0x7fff001fee88 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001fee87 = 0x1;
    *(uint8_t*)0x7fff001fee86 = 0x1;
    *(uint8_t*)0x7fff001fee85 = 0x1;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x1;
    *(uint8_t*)0x7fff001fee82 = 0x1;
    *(uint8_t*)0x7fff001fee81 = 0x1;
    *(uint64_t*)0x7fff001fee80 = v7656;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001fee7f = t490;
    *(uint8_t*)0x7fff001fee7e = t491;
    *(uint8_t*)0x7fff001fee7d = t492;
    *(uint8_t*)0x7fff001fee7c = t493;
    *(uint8_t*)0x7fff001fee7b = t494;
    *(uint8_t*)0x7fff001fee7a = t495;
    *(uint8_t*)0x7fff001fee79 = t496;
    *(uint64_t*)0x7fff001fee78 = v7615;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v7658;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x7f;
    *(uint8_t*)0x7fff001fee6c = 0xff;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x1f;
    *(uint8_t*)0x7fff001fee69 = 0xee;
    *(uint64_t*)0x7fff001fee68 = v7631;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x7f;
    *(uint8_t*)0x7fff001fee64 = 0xff;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x1f;
    *(uint8_t*)0x7fff001fee61 = 0xee;
    *(uint64_t*)0x7fff001fee60 = v7652;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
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

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x27;
    *(uint8_t*)0x7fff001fee29 = 0xc3;
    *(uint64_t*)0x7fff001fee28 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee27 = t497;
    *(uint8_t*)0x7fff001fee26 = t498;
    *(uint8_t*)0x7fff001fee25 = t499;
    *(uint8_t*)0x7fff001fee24 = t500;
    *(uint8_t*)0x7fff001fee23 = t501;
    *(uint8_t*)0x7fff001fee22 = t502;
    *(uint8_t*)0x7fff001fee21 = t503;
    *(uint64_t*)0x7fff001fee20 = v7552;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x3;
    *(uint8_t*)0x7fff001fee11 = 0x6;
    *(uint32_t*)0x7fff001fee10 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee17 = 0x2;
    *(uint8_t*)0x7fff001fee16 = 0x10;
    *(uint8_t*)0x7fff001fee15 = 0x8;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint32_t*)0x7fff001fee14 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee1b = 0x7f;
    *(uint8_t*)0x7fff001fee1a = 0xba;
    *(uint8_t*)0x7fff001fee19 = 0xe3;
    *(uint32_t*)0x7fff001fee18 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee1f = 0xbf;
    *(uint8_t*)0x7fff001fee1e = 0xeb;
    *(uint8_t*)0x7fff001fee1d = 0xfb;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint32_t*)0x7fff001fee1c = 0xbfebfbff;
```
