# Devirtualized pseudocode — chain adll_18221a876

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221a876` |
| seed | `0x7b02a43bf594a8d0` |
| insns_emulated | `966` |
| expected_insns | `875` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 854 |
| raw mem_writes | 1182 |
| stmts after lifting | 2036 |
| constant-only writes before fold | 1097 |
| constant-only writes after fold  | 1097 |
| byte-stores coalesced | 115 |
| stmts killed by DCE | 497 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.07 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x5c7e36b1b445cfbf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2839 - v2833)
    t2 = (v3254 - v2805)
    t3 = (v2837 - v3658)
    t4 = (v3660 - v3687)
    t5 = (v3713 + v3705)
    t6 = (v3687 + v3658)
    t7 = (v4666 ^ v4662)
    t8 = (v4668 * v4662)
    t9 = (v4679 >> 0x3c)
   t10 = (v4688 >> 0x20)
   t11 = (v4690 >> (zext<64>(extract<7:0>(v4681)) & 0x3f))
   t12 = (v4697 ^ v4675)
   t13 = (v4712 * v4662)
   t14 = (v4725 ^ v4723)
   t15 = (v4729 * v4723)
   t16 = (v4740 >> 0x3c)
   t17 = (v4749 >> 0x20)
   t18 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t19 = (v4758 ^ v4736)
   t20 = (v4765 * v4723)
   t21 = (v4772 ^ v4719)
   t22 = (v4783 ^ v4776)
   t23 = (v4807 ^ v4805)
   t24 = (v4811 * v4805)
   t25 = (v4822 >> 0x3c)
   t26 = (v4831 >> 0x20)
   t27 = (v4833 >> (zext<64>(extract<7:0>(v4824)) & 0x3f))
   t28 = (v4840 ^ v4818)
   t29 = (v4847 * v4805)
   t30 = (v4854 ^ v4719)
   t31 = (v4865 ^ v4858)
   t32 = (v4927 | v4867)
   t33 = concat(extract<63:8>(v4867), ((v4934 == 1) ? 0x1 : 0x0))
   t34 = concat(extract<63:8>(v4867), (((v4934 == 1) ? 0x1 : 0x0) & 0x1))
   t35 = (v4947 ^ v4945)
   t36 = (v4949 * v4945)
   t37 = (v4960 >> 0x3c)
   t38 = (v4969 >> 0x20)
   t39 = (v4971 >> (zext<64>(extract<7:0>(v4962)) & 0x3f))
   t40 = (v4978 ^ v4956)
   t41 = (v4985 * v4945)
   t42 = (v4992 ^ v4719)
   t43 = (v5003 ^ v4996)
   t44 = concat(0x0, ((v5010 == 1) ? 0x1 : 0x0))
   t45 = zext<?>(v5028)
   t46 = zext<?>(v5031)
   t47 = (v5054 ^ v5052)
   t48 = (v5056 * v5052)
   t49 = (v5067 >> 0x3c)
   t50 = (v5076 >> 0x20)
   t51 = (v5078 >> (zext<64>(extract<7:0>(v5069)) & 0x3f))
   t52 = (v5085 ^ v5063)
   t53 = (v5092 * v5052)
   t54 = (v5099 ^ v4719)
   t55 = (v5121 - v4704)
   t56 = (v5123 - v4925)
   t57 = (v5152 + v5131)
   t58 = (v5166 ^ v5162)
   t59 = (v5168 * v5162)
   t60 = (v5179 >> 0x3c)
   t61 = (v5188 >> 0x20)
   t62 = (v5190 >> (zext<64>(extract<7:0>(v5181)) & 0x3f))
   t63 = (v5217 ^ v5204)
   t64 = (v5219 * v5204)
   t65 = (v5230 >> 0x3c)
   t66 = (v5239 >> 0x20)
   t67 = (v5241 >> (zext<64>(extract<7:0>(v5232)) & 0x3f))
   t68 = (v5197 ^ v5175)
   t69 = (v5255 * v5162)
   t70 = (v5248 ^ v5226)
   t71 = (v5266 * v5204)
   t72 = (v5262 ^ v5273)
   t73 = (v5284 ^ v5277)
   t74 = (v5297 ^ v5293)
   t75 = (v5299 * v5293)
   t76 = (v5310 >> 0x3c)
   t77 = (v5319 >> 0x20)
   t78 = (v5321 >> (zext<64>(extract<7:0>(v5312)) & 0x3f))
   t79 = (v5328 ^ v5306)
   t80 = (v5335 * v5293)
   t81 = (v5342 ^ v5273)
   t82 = (v5353 ^ v5346)
   t83 = (v5154 * v5039)
   t84 = (v5139 + v5362)
   t85 = (v5377 + v4704)
   t86 = (v5387 - v5379)
   t87 = (v5355 | v5286)
   t88 = concat(0x7e0a38, ((v5419 == 1) ? 0x1 : 0x0))
   t89 = (v5425 ^ v5423)
   t90 = (v5429 * v5423)
   t91 = (v5440 >> 0x3c)
   t92 = (v5449 >> 0x20)
   t93 = (v5451 >> (zext<64>(extract<7:0>(v5442)) & 0x3f))
   t94 = (v5458 ^ v5436)
   t95 = (v5489 * v5423)
   t96 = (v5496 ^ v5273)
   t97 = concat(0x0, ((v5515 == 1) ? 0x1 : 0x0))
   t98 = (v5585 ^ v5583)
   t99 = (v5587 * v5583)
  t100 = (v5598 >> 0x3c)
  t101 = (v5607 >> 0x20)
  t102 = (v5609 >> (zext<64>(extract<7:0>(v5600)) & 0x3f))
  t103 = (v5616 ^ v5594)
  t104 = (v5623 * v5583)
  t105 = (v5630 ^ v5273)
  t106 = (v5652 - v4704)
  t107 = (v5654 - v4925)
  t108 = (v5662 - v5362)
  t109 = (v5686 + v5678)
  t110 = (v5379 + v2792)
  t111 = (v5712 + v5704)
  t112 = (v5758 - v5756)
  t113 = (v5760 - v5749)
  t114 = (v5778 + v5776)
  t115 = (v5844 - v5846)
  t116 = (v5864 - v5846)
  t117 = (v5846 + v5888)
  t118 = (v5848 - v5888)
  t119 = (v5946 | v4908)
  t120 = -(v5930)
  t121 = (v5955 * v5948)
  t122 = (v5922 + v5963)
  t123 = (v5938 - v5963)
  t124 = (v6044 - v5756)
  t125 = (v6046 - v6037)
  t126 = (v6062 + v6054)
  t127 = (v6095 * v6086)
  t128 = (v6064 * v6086)
  t129 = (v6101 + v6115)
  t130 = (v6131 - v6133)
  t131 = (v6115 - v6133)
  t132 = (v6135 - v6179)
  t133 = -(v6159)
  t134 = (v6159 + v6175)
  t135 = (v6195 - v6175)
  t136 = (v6229 * v5948)
  t137 = (v6221 + v6245)
  t138 = (v6257 - v6245)
  t139 = (v6097 + v5836)
  t140 = (v6306 - v6342)
  t141 = (v6400 * v5948)
  t142 = (v6392 + v6416)
  t143 = (v6408 - v6416)
  t144 = (v6450 - v6448)
  t145 = (v6474 - v6466)
  t146 = (v6452 - v6488)
  t147 = (v6484 + v6466)
  t148 = (v6520 - v6504)
  t149 = (v6530 * v5948)
  t150 = (v6542 - v6538)
  t151 = (v6550 + v6538)
  t152 = (v6606 | v4867)
  t153 = (v6608 | v4785)
  t154 = concat(extract<63:8>(v6683), ((v6631 == 0) ? 0x1 : 0x0))
  t155 = concat(extract<63:8>(v6683), (((v6631 == 0) ? 0x1 : 0x0) & 0xac))
  t156 = zext<?>(v6735)
  t157 = (v6738 * v6598)
  t158 = (v6745 + v4014)
  t159 = (v6796 - v6794)
  t160 = (v6806 + v6798)
  t161 = (v6808 * v6833)
  t162 = (v6825 - v6835)
  t163 = (v6841 - v6839)
  t164 = (v6857 + v6849)
  t165 = (v6877 + v6835)
  t166 = (v6893 + v6885)
  t167 = (v6926 + v5634)
  t168 = (v7053 * v6833)
  t169 = (v7045 - v7061)
  t170 = (v7073 + v7065)
  t171 = (v7111 + v7061)
  t172 = (v7135 + v7127)
  t173 = (v7137 + v6635)
  t174 = (v7297 * v7295)
  t175 = (v7303 >> 0x20)
  t176 = (v7312 >> 0x3c)
  t177 = (v7305 >> (zext<64>(extract<7:0>(v7314)) & 0x3f))
  t178 = (v7321 ^ v7299)
  t179 = (v7328 * v7295)
  t180 = (v7335 ^ v7187)
  t181 = (v7346 * v7339)
  t182 = (v7352 ^ v7348)
  t183 = (v7339 * v7369)
  t184 = (v7375 ^ v7371)
  t185 = (v7394 * v7293)
  t186 = extract<127:64>((zext<?>(v7394) * zext<?>(v7293)))
  t187 = extract<63:0>(bvudiv(concat(v7397, v7396), zext<?>(v7197)))
  t188 = extract<63:0>(bvurem(concat(v7397, v7396), zext<?>(v7197)))
  t189 = extract<63:56>(v2056)
  t190 = extract<55:48>(v2056)
  t191 = extract<47:40>(v2056)
  t192 = extract<39:32>(v2056)
  t193 = extract<31:24>(v2056)
  t194 = extract<23:16>(v2056)
  t195 = extract<15:8>(v2056)
  t196 = extract<63:56>(v2055)
  t197 = extract<55:48>(v2055)
  t198 = extract<47:40>(v2055)
  t199 = extract<39:32>(v2055)
  t200 = extract<31:24>(v2055)
  t201 = extract<23:16>(v2055)
  t202 = extract<15:8>(v2055)
  t203 = extract<63:56>(v2049)
  t204 = extract<55:48>(v2049)
  t205 = extract<47:40>(v2049)
  t206 = extract<39:32>(v2049)
  t207 = extract<31:24>(v2049)
  t208 = extract<23:16>(v2049)
  t209 = extract<15:8>(v2049)
  t210 = extract<63:56>(v2053)
  t211 = extract<55:48>(v2053)
  t212 = extract<47:40>(v2053)
  t213 = extract<39:32>(v2053)
  t214 = extract<31:24>(v2053)
  t215 = extract<23:16>(v2053)
  t216 = extract<15:8>(v2053)
  t217 = extract<63:56>(v2054)
  t218 = extract<55:48>(v2054)
  t219 = extract<47:40>(v2054)
  t220 = extract<39:32>(v2054)
  t221 = extract<31:24>(v2054)
  t222 = extract<23:16>(v2054)
  t223 = extract<15:8>(v2054)
  t224 = extract<63:56>(v2050)
  t225 = extract<55:48>(v2050)
  t226 = extract<47:40>(v2050)
  t227 = extract<39:32>(v2050)
  t228 = extract<31:24>(v2050)
  t229 = extract<23:16>(v2050)
  t230 = extract<15:8>(v2050)
  t231 = extract<63:56>(v2059)
  t232 = extract<55:48>(v2059)
  t233 = extract<47:40>(v2059)
  t234 = extract<39:32>(v2059)
  t235 = extract<31:24>(v2059)
  t236 = extract<23:16>(v2059)
  t237 = extract<15:8>(v2059)
  t238 = extract<63:56>(v2058)
  t239 = extract<55:48>(v2058)
  t240 = extract<47:40>(v2058)
  t241 = extract<39:32>(v2058)
  t242 = extract<31:24>(v2058)
  t243 = extract<23:16>(v2058)
  t244 = extract<15:8>(v2058)
  t245 = extract<63:56>(v2057)
  t246 = extract<55:48>(v2057)
  t247 = extract<47:40>(v2057)
  t248 = extract<39:32>(v2057)
  t249 = extract<31:24>(v2057)
  t250 = extract<23:16>(v2057)
  t251 = extract<15:8>(v2057)
  t252 = extract<63:56>(v2048)
  t253 = extract<55:48>(v2048)
  t254 = extract<47:40>(v2048)
  t255 = extract<39:32>(v2048)
  t256 = extract<31:24>(v2048)
  t257 = extract<23:16>(v2048)
  t258 = extract<15:8>(v2048)
  t259 = extract<63:56>(v2051)
  t260 = extract<55:48>(v2051)
  t261 = extract<47:40>(v2051)
  t262 = extract<39:32>(v2051)
  t263 = extract<31:24>(v2051)
  t264 = extract<23:16>(v2051)
  t265 = extract<15:8>(v2051)
  t266 = extract<63:56>(v2820)
  t267 = extract<55:48>(v2820)
  t268 = extract<47:40>(v2820)
  t269 = extract<39:32>(v2820)
  t270 = extract<31:24>(v2820)
  t271 = extract<23:16>(v2820)
  t272 = extract<15:8>(v2820)
  t273 = extract<63:56>(v2833)
  t274 = extract<55:48>(v2833)
  t275 = extract<47:40>(v2833)
  t276 = extract<39:32>(v2833)
  t277 = extract<31:24>(v2833)
  t278 = extract<23:16>(v2833)
  t279 = extract<15:8>(v2833)
  t280 = extract<63:56>(v2940)
  t281 = extract<55:48>(v2940)
  t282 = extract<47:40>(v2940)
  t283 = extract<39:32>(v2940)
  t284 = extract<31:24>(v2940)
  t285 = extract<23:16>(v2940)
  t286 = extract<15:8>(v2940)
  t287 = extract<63:56>(v2953)
  t288 = extract<55:48>(v2953)
  t289 = extract<47:40>(v2953)
  t290 = extract<39:32>(v2953)
  t291 = extract<31:24>(v2953)
  t292 = extract<23:16>(v2953)
  t293 = extract<15:8>(v2953)
  t294 = extract<63:56>(v2966)
  t295 = extract<55:48>(v2966)
  t296 = extract<47:40>(v2966)
  t297 = extract<39:32>(v2966)
  t298 = extract<31:24>(v2966)
  t299 = extract<23:16>(v2966)
  t300 = extract<15:8>(v2966)
  t301 = extract<63:56>(v2979)
  t302 = extract<55:48>(v2979)
  t303 = extract<47:40>(v2979)
  t304 = extract<39:32>(v2979)
  t305 = extract<31:24>(v2979)
  t306 = extract<23:16>(v2979)
  t307 = extract<15:8>(v2979)
  t308 = extract<63:56>(v2992)
  t309 = extract<55:48>(v2992)
  t310 = extract<47:40>(v2992)
  t311 = extract<39:32>(v2992)
  t312 = extract<31:24>(v2992)
  t313 = extract<23:16>(v2992)
  t314 = extract<15:8>(v2992)
  t315 = extract<63:56>(v3005)
  t316 = extract<55:48>(v3005)
  t317 = extract<47:40>(v3005)
  t318 = extract<39:32>(v3005)
  t319 = extract<31:24>(v3005)
  t320 = extract<23:16>(v3005)
  t321 = extract<15:8>(v3005)
  t322 = extract<63:56>(v3031)
  t323 = extract<55:48>(v3031)
  t324 = extract<47:40>(v3031)
  t325 = extract<39:32>(v3031)
  t326 = extract<31:24>(v3031)
  t327 = extract<23:16>(v3031)
  t328 = extract<15:8>(v3031)
  t329 = extract<63:56>(v3044)
  t330 = extract<55:48>(v3044)
  t331 = extract<47:40>(v3044)
  t332 = extract<39:32>(v3044)
  t333 = extract<31:24>(v3044)
  t334 = extract<23:16>(v3044)
  t335 = extract<15:8>(v3044)
  t336 = extract<63:56>(v2805)
  t337 = extract<55:48>(v2805)
  t338 = extract<47:40>(v2805)
  t339 = extract<39:32>(v2805)
  t340 = extract<31:24>(v2805)
  t341 = extract<23:16>(v2805)
  t342 = extract<15:8>(v2805)
  t343 = extract<63:56>(v3735)
  t344 = extract<55:48>(v3735)
  t345 = extract<47:40>(v3735)
  t346 = extract<39:32>(v3735)
  t347 = extract<31:24>(v3735)
  t348 = extract<23:16>(v3735)
  t349 = extract<15:8>(v3735)
  t350 = extract<63:56>(v4785)
  t351 = extract<55:48>(v4785)
  t352 = extract<47:40>(v4785)
  t353 = extract<39:32>(v4785)
  t354 = extract<31:24>(v4785)
  t355 = extract<23:16>(v4785)
  t356 = extract<15:8>(v4785)
  t357 = extract<63:56>(v4867)
  t358 = extract<55:48>(v4867)
  t359 = extract<47:40>(v4867)
  t360 = extract<39:32>(v4867)
  t361 = extract<31:24>(v4867)
  t362 = extract<23:16>(v4867)
  t363 = extract<15:8>(v4867)
  t364 = extract<63:56>(v5005)
  t365 = extract<55:48>(v5005)
  t366 = extract<47:40>(v5005)
  t367 = extract<39:32>(v5005)
  t368 = extract<31:24>(v5005)
  t369 = extract<23:16>(v5005)
  t370 = extract<15:8>(v5005)
  t371 = (((v4934 == 1) ? 0x1 : 0x0) & 0x1)
  t372 = zext<?>(v5027)
  t373 = (extract<31:0>(v5025) & v5028)
  t374 = extract<63:56>(v5032)
  t375 = extract<55:48>(v5032)
  t376 = extract<47:40>(v5032)
  t377 = extract<39:32>(v5032)
  t378 = extract<31:24>(v5031)
  t379 = extract<23:16>(v5031)
  t380 = extract<15:8>(v5031)
  t381 = extract<63:56>(v5103)
  t382 = extract<55:48>(v5103)
  t383 = extract<47:40>(v5103)
  t384 = extract<39:32>(v5103)
  t385 = extract<31:24>(v5103)
  t386 = extract<23:16>(v5103)
  t387 = extract<15:8>(v5103)
  t388 = (v5500 - v5507)
  t389 = extract<63:56>(v5634)
  t390 = extract<55:48>(v5634)
  t391 = extract<47:40>(v5634)
  t392 = extract<39:32>(v5634)
  t393 = extract<31:24>(v5634)
  t394 = extract<23:16>(v5634)
  t395 = extract<15:8>(v5634)
  t396 = extract<63:56>(v5726)
  t397 = extract<55:48>(v5726)
  t398 = extract<47:40>(v5726)
  t399 = extract<39:32>(v5726)
  t400 = extract<31:24>(v5726)
  t401 = extract<23:16>(v5726)
  t402 = extract<15:8>(v5726)
  t403 = extract<63:56>(v6016)
  t404 = extract<55:48>(v6016)
  t405 = extract<47:40>(v6016)
  t406 = extract<39:32>(v6016)
  t407 = extract<31:24>(v6016)
  t408 = extract<23:16>(v6016)
  t409 = extract<15:8>(v6016)
  t410 = extract<63:56>(v6273)
  t411 = extract<55:48>(v6273)
  t412 = extract<47:40>(v6273)
  t413 = extract<39:32>(v6273)
  t414 = extract<31:24>(v6273)
  t415 = extract<23:16>(v6273)
  t416 = extract<15:8>(v6273)
  t417 = extract<63:56>(v6635)
  t418 = extract<55:48>(v6635)
  t419 = extract<47:40>(v6635)
  t420 = extract<39:32>(v6635)
  t421 = extract<31:24>(v6635)
  t422 = extract<23:16>(v6635)
  t423 = extract<15:8>(v6635)
  t424 = extract<63:56>(v6300)
  t425 = extract<55:48>(v6300)
  t426 = extract<47:40>(v6300)
  t427 = extract<39:32>(v6300)
  t428 = extract<31:24>(v6300)
  t429 = extract<23:16>(v6300)
  t430 = extract<15:8>(v6300)
  t431 = extract<63:56>(v6659)
  t432 = extract<55:48>(v6659)
  t433 = extract<47:40>(v6659)
  t434 = extract<39:32>(v6659)
  t435 = extract<31:24>(v6659)
  t436 = extract<23:16>(v6659)
  t437 = extract<15:8>(v6659)
  t438 = extract<63:56>(v6123)
  t439 = extract<55:48>(v6123)
  t440 = extract<47:40>(v6123)
  t441 = extract<39:32>(v6123)
  t442 = extract<31:24>(v6123)
  t443 = extract<23:16>(v6123)
  t444 = extract<15:8>(v6123)
  t445 = extract<63:56>(v6683)
  t446 = extract<55:48>(v6683)
  t447 = extract<47:40>(v6683)
  t448 = extract<39:32>(v6683)
  t449 = extract<31:24>(v6683)
  t450 = extract<23:16>(v6683)
  t451 = extract<15:8>(v6683)
  t452 = extract<63:56>(v6440)
  t453 = extract<55:48>(v6440)
  t454 = extract<47:40>(v6440)
  t455 = extract<39:32>(v6440)
  t456 = extract<31:24>(v6440)
  t457 = extract<23:16>(v6440)
  t458 = extract<15:8>(v6440)
  t459 = extract<63:56>(v6578)
  t460 = extract<55:48>(v6578)
  t461 = extract<47:40>(v6578)
  t462 = extract<39:32>(v6578)
  t463 = extract<31:24>(v6578)
  t464 = extract<23:16>(v6578)
  t465 = extract<15:8>(v6578)
  t466 = (((v6631 == 0) ? 0x1 : 0x0) & 0xac)
  t467 = zext<?>(v6734)
  t468 = extract<63:56>(v6749)
  t469 = extract<55:48>(v6749)
  t470 = extract<47:40>(v6749)
  t471 = extract<39:32>(v6749)
  t472 = extract<31:24>(v6749)
  t473 = extract<23:16>(v6749)
  t474 = extract<15:8>(v6749)
  t475 = extract<63:56>(v6907)
  t476 = extract<55:48>(v6907)
  t477 = extract<47:40>(v6907)
  t478 = extract<39:32>(v6907)
  t479 = extract<31:24>(v6907)
  t480 = extract<23:16>(v6907)
  t481 = extract<15:8>(v6907)
  t482 = extract<63:56>(v7223)
  t483 = extract<55:48>(v7223)
  t484 = extract<47:40>(v7223)
  t485 = extract<39:32>(v7223)
  t486 = extract<31:24>(v7223)
  t487 = extract<23:16>(v7223)
  t488 = extract<15:8>(v7223)
  t489 = extract<63:56>(v7213)
  t490 = extract<55:48>(v7213)
  t491 = extract<47:40>(v7213)
  t492 = extract<39:32>(v7213)
  t493 = extract<31:24>(v7213)
  t494 = extract<23:16>(v7213)
  t495 = extract<15:8>(v7213)
  t496 = extract<63:56>(v7179)
  t497 = extract<55:48>(v7179)
  t498 = extract<47:40>(v7179)
  t499 = extract<39:32>(v7179)
  t500 = extract<31:24>(v7179)
  t501 = extract<23:16>(v7179)
  t502 = extract<15:8>(v7179)
  t503 = (v7235 & v7354)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182271b69: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x182229725: mov rbp, rsp
    rbp = v2770;

    // 0x18222972f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18222973a: mov r11, qword ptr [r12 + 8]
    r11 = v2056;

    // 0x18222974b: mov rax, qword ptr [r12 + 0x28]
    rax = v2055;

    // 0x182229757: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x18222975c: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x18222976b: mov rax, rcx
    rax = v2837;

    // 0x18222976e: sub rax, rdi
    rax = t1;

    // 0x1822297a3: mov r15, r8
    r15 = v2907;

    // 0x1822297c3: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2049;

    // 0x1822297cc: mov rdx, qword ptr [r12 + 0x38]
    rdx = v2053;

    // 0x1822297d5: mov rdx, qword ptr [r12 + 0x68]
    rdx = v2050;

    // 0x1822297de: mov rdx, qword ptr [r12 + 0xd8]
    rdx = v2059;

    // 0x1822297ed: mov rdx, qword ptr [r12 + 0x118]
    rdx = v2058;

    // 0x1822297fc: mov rdx, qword ptr [r12 + 0x130]
    rdx = v2057;

    // 0x182229808: mov rdx, qword ptr [r12 + 0x148]
    rdx = v2484;

    // 0x182229817: mov rdx, qword ptr [r12 + 0x160]
    rdx = v2048;

    // 0x182229826: mov rdx, qword ptr [r12 + 0x168]
    rdx = v2051;

    // 0x182229835: mov r14, qword ptr [r12 + 0x188]
    r14 = v2598;

    // 0x18222983d: mov r9, qword ptr [r12 + 0x190]
    r9 = v2652;

    // 0x182229851: mov rdi, rdx
    rdi = v3061;

    // 0x182229862: mov r8, rdi
    r8 = v3098;

    // 0x182229869: or rax, r8
    rax = v3065;

    // 0x182229894: or rdx, r8
    rdx = v3162;

    // 0x1822298b4: mov rax, rcx
    rax = v2837;

    // 0x1822298dc: mov rax, rcx
    rax = v2837;

    // 0x1822298e3: sub rax, r11
    rax = t2;

    // 0x1822298fb: mov rdi, rcx
    rdi = v2837;

    // 0x182229901: mov rdx, rdi
    rdx = v3301;

    // 0x18222991b: mov r11, r9
    r11 = v3059;

    // 0x18222991e: add rax, r8
    rax = v3333;

    // 0x182229989: mov rbx, r10
    rbx = v2835;

    // 0x18222999c: imul r13, rdx
    r13 = v3460;

    // 0x1822299c0: imul r9, r15
    r9 = v3499;

    // 0x1822299c8: mov r8, rdi
    r8 = v3301;

    // 0x1822299f0: add r13, r10
    r13 = v3569;

    // 0x182229a17: imul r8, rdx
    r8 = v3619;

    // 0x182229a25: mov r8, qword ptr [rbp - 0x20]
    r8 = v2953;

    // 0x182229a29: sub rcx, r8
    rcx = t3;

    // 0x182229a2c: mov rdi, rsi
    rdi = v2934;

    // 0x182229a48: sub rcx, r9
    rcx = t4;

    // 0x182229a55: add rdi, rcx
    rdi = t5;

    // 0x182229a5c: add r9, r8
    r9 = t6;

    // 0x182229a5f: add r9, rdi
    r9 = v3727;

    // 0x182229a73: mov rdi, r14
    rdi = v3057;

    // 0x182229a76: xor rdi, rsi
    rdi = v3754;

    // 0x182229a7d: mov rcx, rdi
    rcx = v3765;

    // 0x182229a84: mov r8, rdi
    r8 = v3765;

    // 0x182229a91: mov r11, r8
    r11 = v3794;

    // 0x182229a9e: mov r9, r14
    r9 = v3057;

    // 0x182229aa1: xor r9, r8
    r9 = v3803;

    // 0x182229aa8: mov rcx, r9
    rcx = v3814;

    // 0x182229aaf: mov rdi, r9
    rdi = v3814;

    // 0x182229ace: mov r8, r14
    r8 = v3057;

    // 0x182229ad1: xor r8, rsi
    r8 = v3858;

    // 0x182229ad8: mov rcx, r8
    rcx = v3869;

    // 0x182229adf: mov r9, r8
    r9 = v3869;

    // 0x182229b0a: mov r9, r14
    r9 = v3057;

    // 0x182229b0d: xor r9, rsi
    r9 = v3925;

    // 0x182229b14: mov rcx, r9
    rcx = v3936;

    // 0x182229b1b: mov r10, r9
    r10 = v3936;

    // 0x182229b64: sub rsi, r14
    rsi = v4014;

    // 0x182229b67: imul rsi, r15
    rsi = v4033;

    // 0x182229b6b: add rsi, r14
    rsi = v4041;

    // 0x182229b9b: mov r9, r14
    r9 = v3057;

    // 0x182229b9e: xor r9, r8
    r9 = v4108;

    // 0x182229ba5: mov rcx, r9
    rcx = v4119;

    // 0x182229bac: mov r10, r9
    r10 = v4119;

    // 0x182229bd7: mov rsi, rcx
    rsi = v4180;

    // 0x182229be8: mov r9, r14
    r9 = v3057;

    // 0x182229beb: xor r9, r8
    r9 = v4200;

    // 0x182229bf2: mov rcx, r9
    rcx = v4211;

    // 0x182229bf9: mov rdi, r9
    rdi = v4211;

    // 0x182229c00: shr rdi, cl
    rdi = v4226;

    // 0x182229c10: mov r11, r14
    r11 = v3057;

    // 0x182229c13: xor r11, r10
    r11 = v4247;

    // 0x182229c1a: mov rcx, r11
    rcx = v4258;

    // 0x182229c21: mov r9, r11
    r9 = v4258;

    // 0x182229c43: mov r10, r14
    r10 = v3057;

    // 0x182229c46: xor r10, r8
    r10 = v4309;

    // 0x182229c4d: mov rcx, r10
    rcx = v4320;

    // 0x182229c54: mov r11, r10
    r11 = v4320;

    // 0x182229c86: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3448;

    // 0x182229c9a: sub r8, r15
    r8 = v4409;

    // 0x182229c9d: imul r8, rsi
    r8 = v4411;

    // 0x182229cb1: mov r10, r14
    r10 = v3057;

    // 0x182229cb4: mov rsi, r14
    rsi = v3057;

    // 0x182229cbe: xor r10, r9
    r10 = v4432;

    // 0x182229cc5: mov rcx, r10
    rcx = v4456;

    // 0x182229ccc: mov r11, r10
    r11 = v4456;

    // 0x182229ce0: mov r14, qword ptr [rbp - 0x90]
    r14 = v3362;

    // 0x182229d11: mov r9, rcx
    r9 = v4541;

    // 0x182229d25: mov rdx, rsi
    rdx = v4436;

    // 0x182229d28: xor rdx, rax
    rdx = v4561;

    // 0x182229d2f: mov rcx, rdx
    rcx = v4572;

    // 0x182229d36: mov rsi, rdx
    rsi = v4572;

    // 0x182229d51: add r8, r15
    r8 = v4419;

    // 0x182229d54: mov rax, rsi
    rax = v4612;

    // 0x182229d75: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3005;

    // 0x182229d79: mov rsi, rdi
    rsi = v4664;

    // 0x182229d7c: xor rsi, rdx
    rsi = t7;

    // 0x182229d7f: imul rsi, rdx
    rsi = t8;

    // 0x182229d83: mov rcx, rsi
    rcx = v4675;

    // 0x182229d86: shr rcx, 0x3c
    rcx = t9;

    // 0x182229d8a: mov rax, rsi
    rax = v4675;

    // 0x182229d8d: shr rax, 0x20
    rax = t10;

    // 0x182229d91: shr rax, cl
    rax = t11;

    // 0x182229d94: add r11, r8
    r11 = v4630;

    // 0x182229d97: xor rax, rsi
    rax = t12;

    // 0x182229d9a: imul rax, rdx
    rax = t13;

    // 0x182229da8: mov rsi, rdi
    rsi = v4664;

    // 0x182229dab: mov r9, rdi
    r9 = v4664;

    // 0x182229dae: xor rsi, rdx
    rsi = t14;

    // 0x182229db1: imul rsi, rdx
    rsi = t15;

    // 0x182229db5: mov rcx, rsi
    rcx = v4736;

    // 0x182229db8: shr rcx, 0x3c
    rcx = t16;

    // 0x182229dbc: mov rdi, rsi
    rdi = v4736;

    // 0x182229dbf: shr rdi, 0x20
    rdi = t17;

    // 0x182229dc3: shr rdi, cl
    rdi = t18;

    // 0x182229dc6: xor rdi, rsi
    rdi = t19;

    // 0x182229dc9: imul rdi, rdx
    rdi = t20;

    // 0x182229dcd: xor rdi, rax
    rdi = t21;

    // 0x182229dda: xor rcx, rdi
    rcx = t22;

    // 0x182229ddd: mov r8, rcx
    r8 = v4785;

    // 0x182229df1: mov rsi, r9
    rsi = v4727;

    // 0x182229df4: mov r10, r9
    r10 = v4727;

    // 0x182229df7: xor rsi, rdx
    rsi = t23;

    // 0x182229dfa: imul rsi, rdx
    rsi = t24;

    // 0x182229dfe: mov rcx, rsi
    rcx = v4818;

    // 0x182229e01: shr rcx, 0x3c
    rcx = t25;

    // 0x182229e05: mov rdi, rsi
    rdi = v4818;

    // 0x182229e08: shr rdi, 0x20
    rdi = t26;

    // 0x182229e0c: shr rdi, cl
    rdi = t27;

    // 0x182229e0f: xor rdi, rsi
    rdi = t28;

    // 0x182229e12: imul rdi, rdx
    rdi = t29;

    // 0x182229e16: xor rdi, rax
    rdi = t30;

    // 0x182229e23: xor rdx, rdi
    rdx = t31;

    // 0x182229e2d: mov r9, qword ptr [rbp - 0x28]
    r9 = v3448;

    // 0x182229e34: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2909;

    // 0x182229e4f: imul rdi, rcx
    rdi = v4900;

    // 0x182229e53: mov rbx, rdi
    rbx = v4921;

    // 0x182229e56: mov rcx, r8
    rcx = v4792;

    // 0x182229e59: or rcx, rdx
    rcx = t32;

    // 0x182229e5c: sete dl
    rdx = t33;

    // 0x182229e5f: and dl, sil
    rdx = t34;

    // 0x182229e6c: mov rdi, r10
    rdi = v4809;

    // 0x182229e6f: xor rdi, rsi
    rdi = t35;

    // 0x182229e72: imul rdi, rsi
    rdi = t36;

    // 0x182229e76: mov rcx, rdi
    rcx = v4956;

    // 0x182229e79: shr rcx, 0x3c
    rcx = t37;

    // 0x182229e7d: mov r8, rdi
    r8 = v4956;

    // 0x182229e80: shr r8, 0x20
    r8 = t38;

    // 0x182229e84: shr r8, cl
    r8 = t39;

    // 0x182229e87: xor r8, rdi
    r8 = t40;

    // 0x182229e8a: imul r8, rsi
    r8 = t41;

    // 0x182229e8e: xor r8, rax
    r8 = t42;

    // 0x182229e9b: xor rcx, r8
    rcx = t43;

    // 0x182229eaa: sete sil
    rsi = t44;

    // 0x182229eae: movzx ecx, dl
    rcx = t45;

    // 0x182229eb1: and esi, ecx
    rsi = t46;

    // 0x182229eb3: mov r15, rsi
    r15 = v5032;

    // 0x182229ec4: mov rsi, r10
    rsi = v4809;

    // 0x182229ec7: xor rsi, rdx
    rsi = t47;

    // 0x182229eca: imul rsi, rdx
    rsi = t48;

    // 0x182229ece: mov rcx, rsi
    rcx = v5063;

    // 0x182229ed1: shr rcx, 0x3c
    rcx = t49;

    // 0x182229ed5: mov rdi, rsi
    rdi = v5063;

    // 0x182229ed8: shr rdi, 0x20
    rdi = t50;

    // 0x182229edc: shr rdi, cl
    rdi = t51;

    // 0x182229edf: xor rdi, rsi
    rdi = t52;

    // 0x182229ee2: imul rdi, rdx
    rdi = t53;

    // 0x182229ee6: xor rdi, rax
    rdi = t54;

    // 0x182229ef0: mov rax, rdi
    rax = v5103;

    // 0x182229ef3: sub rax, r11
    rax = t55;

    // 0x182229ef6: sub rax, rbx
    rax = t56;

    // 0x182229ef9: mov r14, rbx
    r14 = v4925;

    // 0x182229f0d: add r10, rax
    r10 = t57;

    // 0x182229f1a: mov rax, qword ptr [rbp - 0x88]
    rax = v3031;

    // 0x182229f21: mov rdi, rax
    rdi = v5164;

    // 0x182229f24: xor rdi, rsi
    rdi = t58;

    // 0x182229f27: imul rdi, rsi
    rdi = t59;

    // 0x182229f2b: mov rcx, rdi
    rcx = v5175;

    // 0x182229f2e: shr rcx, 0x3c
    rcx = t60;

    // 0x182229f32: mov rdx, rdi
    rdx = v5175;

    // 0x182229f35: shr rdx, 0x20
    rdx = t61;

    // 0x182229f39: shr rdx, cl
    rdx = t62;

    // 0x182229f4d: mov r12, rax
    r12 = v5164;

    // 0x182229f50: xor r12, rbx
    r12 = t63;

    // 0x182229f53: imul r12, rbx
    r12 = t64;

    // 0x182229f57: mov rcx, r12
    rcx = v5226;

    // 0x182229f5a: shr rcx, 0x3c
    rcx = t65;

    // 0x182229f5e: mov r8, r12
    r8 = v5226;

    // 0x182229f61: shr r8, 0x20
    r8 = t66;

    // 0x182229f65: shr r8, cl
    r8 = t67;

    // 0x182229f68: xor rdx, rdi
    rdx = t68;

    // 0x182229f6b: imul rdx, rsi
    rdx = t69;

    // 0x182229f6f: xor r8, r12
    r8 = t70;

    // 0x182229f72: imul r8, rbx
    r8 = t71;

    // 0x182229f76: xor rdx, r8
    rdx = t72;

    // 0x182229f83: xor rdi, rdx
    rdi = t73;

    // 0x182229f90: mov r12, rax
    r12 = v5164;

    // 0x182229f93: mov rsi, rax
    rsi = v5164;

    // 0x182229f96: xor rsi, rdx
    rsi = t74;

    // 0x182229f99: imul rsi, rdx
    rsi = t75;

    // 0x182229f9d: mov rcx, rsi
    rcx = v5306;

    // 0x182229fa0: shr rcx, 0x3c
    rcx = t76;

    // 0x182229fa4: mov rbx, rsi
    rbx = v5306;

    // 0x182229fa7: shr rbx, 0x20
    rbx = t77;

    // 0x182229fab: shr rbx, cl
    rbx = t78;

    // 0x182229fae: xor rbx, rsi
    rbx = t79;

    // 0x182229fb1: imul rbx, rdx
    rbx = t80;

    // 0x182229fb5: xor rbx, r8
    rbx = t81;

    // 0x182229fc2: xor rcx, rbx
    rcx = t82;

    // 0x182229fc5: imul r10, r15
    r10 = t83;

    // 0x182229fcc: mov r9, qword ptr [rbp - 0x10]
    r9 = v2877;

    // 0x182229fd3: lea rdx, [r14 + r10]
    rdx = t84;

    // 0x182229fd7: add rdx, r11
    rdx = t85;

    // 0x182229fe4: sub rsi, rdx
    rsi = t86;

    // 0x182229ff2: or rcx, rdi
    rcx = t87;

    // 0x182229ff5: sete bl
    rbx = t88;

    // 0x18222a002: mov rax, r12
    rax = v5295;

    // 0x18222a005: mov rdi, r12
    rdi = v5295;

    // 0x18222a008: xor rax, r14
    rax = t89;

    // 0x18222a00b: imul rax, r14
    rax = t90;

    // 0x18222a00f: mov rcx, rax
    rcx = v5436;

    // 0x18222a012: shr rcx, 0x3c
    rcx = t91;

    // 0x18222a016: mov r12, rax
    r12 = v5436;

    // 0x18222a019: shr r12, 0x20
    r12 = t92;

    // 0x18222a01d: shr r12, cl
    r12 = t93;

    // 0x18222a02a: mov r15, qword ptr [rbp - 0x30]
    r15 = v4045;

    // 0x18222a02e: mov r13, qword ptr [rbp - 0xa8]
    r13 = v3581;

    // 0x18222a03c: xor r12, rax
    r12 = t94;

    // 0x18222a03f: imul r12, r14
    r12 = t95;

    // 0x18222a043: xor r12, r8
    r12 = t96;

    // 0x18222a05d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3639;

    // 0x18222a068: mov rax, qword ptr [rbp - 0x38]
    rax = v3670;

    // 0x18222a06c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2953;

    // 0x18222a070: mov rax, qword ptr [rax + rcx]
    rax = v3246;

    // 0x18222a082: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3735;

    // 0x18222a092: sete cl
    rcx = t97;

    // 0x18222a09a: mov r9, rcx
    r9 = v5563;

    // 0x18222a0ab: mov rbx, rdi
    rbx = v5427;

    // 0x18222a0ae: xor rbx, rax
    rbx = t98;

    // 0x18222a0b1: imul rbx, rax
    rbx = t99;

    // 0x18222a0b5: mov rcx, rbx
    rcx = v5594;

    // 0x18222a0b8: shr rcx, 0x3c
    rcx = t100;

    // 0x18222a0bc: mov rdi, rbx
    rdi = v5594;

    // 0x18222a0bf: shr rdi, 0x20
    rdi = t101;

    // 0x18222a0c3: shr rdi, cl
    rdi = t102;

    // 0x18222a0c6: xor rdi, rbx
    rdi = t103;

    // 0x18222a0c9: imul rdi, rax
    rdi = t104;

    // 0x18222a0cd: xor rdi, r8
    rdi = t105;

    // 0x18222a0d4: mov rax, rdi
    rax = v5634;

    // 0x18222a0d7: sub rax, r11
    rax = t106;

    // 0x18222a0da: sub rax, qword ptr [rbp - 0xa0]
    rax = t107;

    // 0x18222a0e1: sub rax, r10
    rax = t108;

    // 0x18222a0e4: sub rax, rsi
    rax = v5670;

    // 0x18222a0f1: add rcx, rax
    rcx = t109;

    // 0x18222a0f4: add rdx, qword ptr [rbp - 0x98]
    rdx = t110;

    // 0x18222a0fb: add rdx, rsi
    rdx = v5696;

    // 0x18222a108: add rax, rdx
    rax = t111;

    // 0x18222a10f: add rax, rcx
    rax = v5714;

    // 0x18222a120: mov r12, qword ptr [rbp - 0x28]
    r12 = v3448;

    // 0x18222a127: mov rbx, qword ptr [rbp - 0x120]
    rbx = v3018;

    // 0x18222a12e: mov rax, qword ptr [rbp - 0x48]
    rax = v2805;

    // 0x18222a132: sub rax, rbx
    rax = t112;

    // 0x18222a135: sub rax, rdx
    rax = t113;

    // 0x18222a138: mov rcx, rax
    rcx = v5768;

    // 0x18222a145: add rax, rcx
    rax = t114;

    // 0x18222a148: mov r15, rax
    r15 = v5780;

    // 0x18222a15d: or r8, qword ptr [rbp - 0x100]
    r8 = v3407;

    // 0x18222a174: mov r9, qword ptr [rbp - 0x50]
    r9 = v2940;

    // 0x18222a178: mov r10, qword ptr [rbp - 0x130]
    r10 = v2807;

    // 0x18222a17f: sub r9, r10
    r9 = t115;

    // 0x18222a182: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4180;

    // 0x18222a186: mov rdx, rcx
    rdx = v5856;

    // 0x18222a18d: mov r11, qword ptr [rbp - 0xf8]
    r11 = v2979;

    // 0x18222a194: sub r11, r10
    r11 = t116;

    // 0x18222a197: sub r11, rdx
    r11 = v5866;

    // 0x18222a19a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4391;

    // 0x18222a19e: imul r11, rdi
    r11 = v5874;

    // 0x18222a1a2: add r11, rdx
    r11 = v5884;

    // 0x18222a1a5: add r10, r11
    r10 = t117;

    // 0x18222a1a8: sub r9, r11
    r9 = t118;

    // 0x18222a1ab: mov r13, r11
    r13 = v5888;

    // 0x18222a1ae: mov rdx, r9
    rdx = v5904;

    // 0x18222a1b1: mov r11, qword ptr [rbp - 0xb0]
    r11 = v4541;

    // 0x18222a1bc: add r10, rdx
    r10 = v5896;

    // 0x18222a1bf: add r13, rdx
    r13 = v5912;

    // 0x18222a1c2: sub r9, rdx
    r9 = v5904;

    // 0x18222a1c5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5032;

    // 0x18222a1c9: or rdx, qword ptr [rbp - 0x80]
    rdx = t119;

    // 0x18222a1cd: neg r13
    r13 = t120;

    // 0x18222a1d0: imul r13, rdx
    r13 = t121;

    // 0x18222a1d4: add r10, r13
    r10 = t122;

    // 0x18222a1d7: sub r9, r13
    r9 = t123;

    // 0x18222a1da: mov r13, qword ptr [rbp - 0x18]
    r13 = v5397;

    // 0x18222a1de: or r8, r13
    r8 = v5983;

    // 0x18222a1e1: mov rax, qword ptr [rbp - 0x10]
    rax = v5563;

    // 0x18222a1e5: or r13, rax
    r13 = v5992;

    // 0x18222a1f0: add r9, r10
    r9 = v5967;

    // 0x18222a204: mov r10, qword ptr [rbp - 0x128]
    r10 = v2833;

    // 0x18222a20b: sub r10, rbx
    r10 = t124;

    // 0x18222a20e: sub r10, r9
    r10 = t125;

    // 0x18222a21b: add r13, r10
    r13 = t126;

    // 0x18222a21e: or r8, rax
    r8 = v5992;

    // 0x18222a221: or r8, rdx
    r8 = v5948;

    // 0x18222a224: or r8, r11
    r8 = v6079;

    // 0x18222a227: mov rax, r11
    rax = v5916;

    // 0x18222a22a: mov r12, r15
    r12 = v5788;

    // 0x18222a22d: imul r12, r8
    r12 = t127;

    // 0x18222a231: imul r13, r8
    r13 = t128;

    // 0x18222a245: add r13, r8
    r13 = t129;

    // 0x18222a248: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2966;

    // 0x18222a24c: mov r10, qword ptr [rbp - 0x138]
    r10 = v2992;

    // 0x18222a253: sub rbx, r10
    rbx = t130;

    // 0x18222a256: mov r11, rcx
    r11 = v5856;

    // 0x18222a259: mov r9, rcx
    r9 = v5856;

    // 0x18222a260: sub r8, r10
    r8 = t131;

    // 0x18222a263: add r10, r9
    r10 = v6133;

    // 0x18222a266: sub r8, r9
    r8 = v6151;

    // 0x18222a269: imul r8, rdi
    r8 = v6167;

    // 0x18222a26d: add r9, r8
    r9 = v6175;

    // 0x18222a270: sub rbx, r9
    rbx = t132;

    // 0x18222a273: sub r14, r10
    r14 = t133;

    // 0x18222a276: lea r9, [r10 + r8]
    r9 = t134;

    // 0x18222a27a: sub r14, r8
    r14 = t135;

    // 0x18222a27d: mov r8, rbx
    r8 = v6187;

    // 0x18222a284: mov rcx, rax
    rcx = v6093;

    // 0x18222a287: add r9, r8
    r9 = v6203;

    // 0x18222a28a: sub r14, r8
    r14 = v6205;

    // 0x18222a28d: sub rbx, r8
    rbx = v6187;

    // 0x18222a290: imul r14, rdx
    r14 = t136;

    // 0x18222a294: add r9, r14
    r9 = t137;

    // 0x18222a297: mov rax, rbx
    rax = v6237;

    // 0x18222a29a: sub rax, r14
    rax = t138;

    // 0x18222a29d: mov r15, qword ptr [rbp - 0x18]
    r15 = v5994;

    // 0x18222a2a5: add rax, r9
    rax = v6249;

    // 0x18222a2ac: add r12, rsi
    r12 = t139;

    // 0x18222a2af: mov r9, r12
    r9 = v6292;

    // 0x18222a2b2: mov r10, qword ptr [rbp - 0x88]
    r10 = v3031;

    // 0x18222a2b9: mov rax, qword ptr [rbp - 0x30]
    rax = v5521;

    // 0x18222a2bd: sub r10, rax
    r10 = v6302;

    // 0x18222a2c0: mov r8, r11
    r8 = v6143;

    // 0x18222a2c7: sub rsi, rax
    rsi = v5836;

    // 0x18222a2ca: sub rsi, r8
    rsi = v6320;

    // 0x18222a2cd: mov r14, rdi
    r14 = v5882;

    // 0x18222a2d0: imul rsi, rdi
    rsi = v6328;

    // 0x18222a2d4: lea rdi, [r8 + rsi]
    rdi = v6338;

    // 0x18222a2d8: sub r10, rdi
    r10 = t140;

    // 0x18222a2db: add rdi, rax
    rdi = v6342;

    // 0x18222a2de: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3362;

    // 0x18222a2e5: sub rbx, rax
    rbx = v6360;

    // 0x18222a2e8: sub rbx, r8
    rbx = v6362;

    // 0x18222a2ee: mov rsi, r10
    rsi = v6344;

    // 0x18222a2f5: add rdi, rsi
    rdi = v6352;

    // 0x18222a2f8: sub rbx, rsi
    rbx = v6378;

    // 0x18222a2fb: sub r10, rsi
    r10 = v6344;

    // 0x18222a2fe: imul rbx, rdx
    rbx = t141;

    // 0x18222a302: add rdi, rbx
    rdi = t142;

    // 0x18222a305: sub r10, rbx
    r10 = t143;

    // 0x18222a30c: add r10, rdi
    r10 = v6420;

    // 0x18222a30f: mov rdi, qword ptr [rbp - 0x150]
    rdi = v2820;

    // 0x18222a316: mov rbx, qword ptr [rbp - 0x148]
    rbx = v3044;

    // 0x18222a31d: sub rbx, rdi
    rbx = t144;

    // 0x18222a320: mov rsi, r11
    rsi = v6143;

    // 0x18222a327: add rdi, rsi
    rdi = v6448;

    // 0x18222a32a: mov r8, qword ptr [rbp - 0x78]
    r8 = v3005;

    // 0x18222a32e: sub r8, rdi
    r8 = t145;

    // 0x18222a331: imul r8, r14
    r8 = v6476;

    // 0x18222a335: add rsi, r8
    rsi = v6484;

    // 0x18222a338: sub rbx, rsi
    rbx = t146;

    // 0x18222a33b: add r8, rdi
    r8 = t147;

    // 0x18222a33e: mov rsi, rbx
    rsi = v6496;

    // 0x18222a345: mov r11, rcx
    r11 = v6219;

    // 0x18222a348: mov rax, qword ptr [rbp - 0x20]
    rax = v5538;

    // 0x18222a34c: sub rax, r8
    rax = t148;

    // 0x18222a34f: sub rax, rsi
    rax = v6522;

    // 0x18222a352: imul rax, rdx
    rax = t149;

    // 0x18222a356: sub rbx, rsi
    rbx = v6496;

    // 0x18222a359: add r8, rsi
    r8 = v6504;

    // 0x18222a35c: sub rbx, rax
    rbx = t150;

    // 0x18222a35f: add r8, rax
    r8 = t151;

    // 0x18222a366: add r8, rbx
    r8 = v6566;

    // 0x18222a369: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3057;

    // 0x18222a384: mov rax, qword ptr [rbp - 0xc0]
    rax = v5005;

    // 0x18222a38b: or rax, qword ptr [rbp - 0xd0]
    rax = t152;

    // 0x18222a395: mov rsi, qword ptr [rbp - 0x48]
    rsi = v5799;

    // 0x18222a39c: or rax, qword ptr [rbp - 0xd8]
    rax = t153;

    // 0x18222a3a3: mov r12, qword ptr [rbp - 0xb8]
    r12 = v2673;

    // 0x18222a3aa: mov r14, qword ptr [rbp - 0x40]
    r14 = v5726;

    // 0x18222a3b7: mov rax, qword ptr [rbp - 0x50]
    rax = v6016;

    // 0x18222a3c5: mov rax, qword ptr [rbp - 0x58]
    rax = v6273;

    // 0x18222a3de: setne al
    rax = t154;

    // 0x18222a3e1: or al, bl
    rax = t154;

    // 0x18222a3e3: and al, sil
    rax = t155;

    // 0x18222a3e6: movzx eax, al
    rax = t156;

    // 0x18222a3e9: or rax, r15
    rax = v6736;

    // 0x18222a3ec: imul rax, rdx
    rax = t157;

    // 0x18222a3f0: add rax, qword ptr [rbp - 0x118]
    rax = t158;

    // 0x18222a3ff: mov r8, qword ptr [rbp - 0x110]
    r8 = v4064;

    // 0x18222a406: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4612;

    // 0x18222a421: lea rcx, [r8 + rax]
    rcx = v6768;

    // 0x18222a425: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v5103;

    // 0x18222a42c: sub rsi, rcx
    rsi = t159;

    // 0x18222a439: add rdx, rsi
    rdx = t160;

    // 0x18222a44d: mov r9, qword ptr [rbp - 0x60]
    r9 = v5032;

    // 0x18222a451: imul rdx, r9
    rdx = t161;

    // 0x18222a455: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2792;

    // 0x18222a45c: sub rsi, rdx
    rsi = t162;

    // 0x18222a45f: sub rsi, rdi
    rsi = t163;

    // 0x18222a46c: add rcx, rsi
    rcx = t164;

    // 0x18222a46f: mov rsi, r8
    rsi = v6768;

    // 0x18222a475: add rsi, rax
    rsi = v6869;

    // 0x18222a478: add rsi, rdx
    rsi = t165;

    // 0x18222a485: add rax, rsi
    rax = t166;

    // 0x18222a48c: add rax, rcx
    rax = v6895;

    // 0x18222a4a1: add rax, qword ptr [rbp - 0x38]
    rax = t167;

    // 0x18222a4aa: mov r10, qword ptr [rbp - 0x140]
    r10 = v3341;

    // 0x18222a4c1: add rcx, rax
    rcx = v6952;

    // 0x18222a4d6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4180;

    // 0x18222a4f6: add rcx, rsi
    rcx = v6993;

    // 0x18222a4f9: imul rcx, qword ptr [rbp - 0x70]
    rcx = v6995;

    // 0x18222a513: sub rsi, rdi
    rsi = v7007;

    // 0x18222a523: imul r8, qword ptr [rbp - 0x80]
    r8 = v7033;

    // 0x18222a52e: imul rdx, r9
    rdx = t168;

    // 0x18222a532: sub rsi, rdx
    rsi = t169;

    // 0x18222a53f: add r9, rsi
    r9 = t170;

    // 0x18222a546: add rax, r10
    rax = v6940;

    // 0x18222a54c: add rax, rdi
    rax = v7095;

    // 0x18222a552: add rax, rdx
    rax = t171;

    // 0x18222a555: add rax, r9
    rax = v7119;

    // 0x18222a562: add rcx, rax
    rcx = t172;

    // 0x18222a565: add rcx, r14
    rcx = t173;

    // 0x18222a56f: pop rbp
    rbp = v2057;

    // 0x18222180b: mov rsp, r12
    rsp = v6633;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6300;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6659;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v6123;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6683;

    // 0x18221a240: movups xmm6, xmmword ptr [rsp + 0x78]
    zmm6 = 0x0;

    // 0x18221a245: movups xmm12, xmmword ptr [rsp + 0x88]
    zmm12 = 0x0;

    // 0x18221a256: movups xmm8, xmmword ptr [rsp + 0xa0]
    zmm8 = 0x0;

    // 0x18221a25f: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x18221a268: movups xmm9, xmmword ptr [rsp + 0xc0]
    zmm9 = 0x0;

    // 0x18221a271: movups xmm11, xmmword ptr [rsp + 0xd0]
    zmm11 = 0x0;

    // 0x18221a27a: mov rdi, qword ptr [rsp + 0xe0]
    rdi = v2059;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v2058;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v2057;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v6440;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6578;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6749;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7233;

    // 0x18005c632: mov rsi, rdx
    rsi = v7187;

    // 0x18005c635: imul rsi, r11
    rsi = t174;

    // 0x18005c639: mov rax, rsi
    rax = v7299;

    // 0x18005c63c: shr rax, 0x20
    rax = t175;

    // 0x18005c640: mov rcx, rsi
    rcx = v7299;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t176;

    // 0x18005c647: shr rax, cl
    rax = t177;

    // 0x18005c64a: xor rax, rsi
    rax = t178;

    // 0x18005c64d: imul rax, r11
    rax = t179;

    // 0x18005c651: xor rax, rdx
    rax = t180;

    // 0x18005c65e: imul rdx, rax
    rdx = t181;

    // 0x18005c66c: xor rcx, rdx
    rcx = t182;

    // 0x18005c67e: imul rax, rdx
    rax = t183;

    // 0x18005c68c: xor rsi, rax
    rsi = t184;

    // 0x18005c68f: mov r11, rcx
    r11 = v7354;

    // 0x18005c697: mov rax, r11
    rax = v7384;

    // 0x18005c69a: mul r10
    rax = t185;
    rdx = t186;

    // 0x18005c69d: div r8
    rax = t187;
    rdx = t188;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t189;
    *(uint8_t*)0x7fff001fee4e = t190;
    *(uint8_t*)0x7fff001fee4d = t191;
    *(uint8_t*)0x7fff001fee4c = t192;
    *(uint8_t*)0x7fff001fee4b = t193;
    *(uint8_t*)0x7fff001fee4a = t194;
    *(uint8_t*)0x7fff001fee49 = t195;
    *(uint64_t*)0x7fff001fee48 = v2056;

    // 0x18221a005: mov qword ptr [rsp + 0x18], r12
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = 0x600000000400;

    // 0x18221a00a: movups xmmword ptr [rsp + 0x20], xmm7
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

    // 0x18221a00f: mov qword ptr [rsp + 0x30], r15
    *(uint8_t*)0x7fff001fee6f = t196;
    *(uint8_t*)0x7fff001fee6e = t197;
    *(uint8_t*)0x7fff001fee6d = t198;
    *(uint8_t*)0x7fff001fee6c = t199;
    *(uint8_t*)0x7fff001fee6b = t200;
    *(uint8_t*)0x7fff001fee6a = t201;
    *(uint8_t*)0x7fff001fee69 = t202;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t203;
    *(uint8_t*)0x7fff001fee76 = t204;
    *(uint8_t*)0x7fff001fee75 = t205;
    *(uint8_t*)0x7fff001fee74 = t206;
    *(uint8_t*)0x7fff001fee73 = t207;
    *(uint8_t*)0x7fff001fee72 = t208;
    *(uint8_t*)0x7fff001fee71 = t209;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t210;
    *(uint8_t*)0x7fff001fee7e = t211;
    *(uint8_t*)0x7fff001fee7d = t212;
    *(uint8_t*)0x7fff001fee7c = t213;
    *(uint8_t*)0x7fff001fee7b = t214;
    *(uint8_t*)0x7fff001fee7a = t215;
    *(uint8_t*)0x7fff001fee79 = t216;
    *(uint64_t*)0x7fff001fee78 = v2053;

    // 0x18221a01e: movups xmmword ptr [rsp + 0x48], xmm0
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

    // 0x18221a023: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t217;
    *(uint8_t*)0x7fff001fee96 = t218;
    *(uint8_t*)0x7fff001fee95 = t219;
    *(uint8_t*)0x7fff001fee94 = t220;
    *(uint8_t*)0x7fff001fee93 = t221;
    *(uint8_t*)0x7fff001fee92 = t222;
    *(uint8_t*)0x7fff001fee91 = t223;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x18221a028: movups xmmword ptr [rsp + 0x60], xmm14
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

    // 0x18221a02e: mov qword ptr [rsp + 0x70], r8
    *(uint8_t*)0x7fff001feeaf = t224;
    *(uint8_t*)0x7fff001feeae = t225;
    *(uint8_t*)0x7fff001feead = t226;
    *(uint8_t*)0x7fff001feeac = t227;
    *(uint8_t*)0x7fff001feeab = t228;
    *(uint8_t*)0x7fff001feeaa = t229;
    *(uint8_t*)0x7fff001feea9 = t230;
    *(uint64_t*)0x7fff001feea8 = v2050;

    // 0x18221a033: movups xmmword ptr [rsp + 0x78], xmm6
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint8_t*)0x7fff001feeb8 = 0x0;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x0;

    // 0x18221a038: movups xmmword ptr [rsp + 0x88], xmm12
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x18221a041: mov qword ptr [rsp + 0x98], r10
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = 0x0;

    // 0x18221a049: movups xmmword ptr [rsp + 0xa0], xmm8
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

    // 0x18221a052: movups xmmword ptr [rsp + 0xb0], xmm13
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

    // 0x18221a05b: movups xmmword ptr [rsp + 0xc0], xmm9
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001fef00 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x18221a064: movups xmmword ptr [rsp + 0xd0], xmm11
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

    // 0x18221a06d: mov qword ptr [rsp + 0xe0], rdi
    *(uint8_t*)0x7fff001fef1f = t231;
    *(uint8_t*)0x7fff001fef1e = t232;
    *(uint8_t*)0x7fff001fef1d = t233;
    *(uint8_t*)0x7fff001fef1c = t234;
    *(uint8_t*)0x7fff001fef1b = t235;
    *(uint8_t*)0x7fff001fef1a = t236;
    *(uint8_t*)0x7fff001fef19 = t237;
    *(uint64_t*)0x7fff001fef18 = v2059;

    // 0x18221a075: movups xmmword ptr [rsp + 0xe8], xmm15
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

    // 0x18221a07e: movups xmmword ptr [rsp + 0xf8], xmm5
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint8_t*)0x7fff001fef38 = 0x0;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint128_t*)0x7fff001fef30 = 0x0;

    // 0x18221a086: movups xmmword ptr [rsp + 0x108], xmm3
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

    // 0x18221a08e: mov qword ptr [rsp + 0x118], r11
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint64_t*)0x7fff001fef50 = 0x0;

    // 0x18221a096: mov qword ptr [rsp + 0x120], rsi
    *(uint8_t*)0x7fff001fef5f = t238;
    *(uint8_t*)0x7fff001fef5e = t239;
    *(uint8_t*)0x7fff001fef5d = t240;
    *(uint8_t*)0x7fff001fef5c = t241;
    *(uint8_t*)0x7fff001fef5b = t242;
    *(uint8_t*)0x7fff001fef5a = t243;
    *(uint8_t*)0x7fff001fef59 = t244;
    *(uint64_t*)0x7fff001fef58 = v2058;

    // 0x18221a09e: movups xmmword ptr [rsp + 0x128], xmm10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x18221a0a7: mov qword ptr [rsp + 0x138], rbp
    *(uint8_t*)0x7fff001fef77 = t245;
    *(uint8_t*)0x7fff001fef76 = t246;
    *(uint8_t*)0x7fff001fef75 = t247;
    *(uint8_t*)0x7fff001fef74 = t248;
    *(uint8_t*)0x7fff001fef73 = t249;
    *(uint8_t*)0x7fff001fef72 = t250;
    *(uint8_t*)0x7fff001fef71 = t251;
    *(uint64_t*)0x7fff001fef70 = v2057;

    // 0x18221a0af: movups xmmword ptr [rsp + 0x140], xmm4
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef80 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x18221a0c0: mov qword ptr [rsp + 0x158], rax
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v2484;

    // 0x18221a0c9: movups xmmword ptr [rsp + 0x158], xmm2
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

    // 0x18221a0d1: mov qword ptr [rsp + 0x168], rcx
    *(uint8_t*)0x7fff001fefa7 = t252;
    *(uint8_t*)0x7fff001fefa6 = t253;
    *(uint8_t*)0x7fff001fefa5 = t254;
    *(uint8_t*)0x7fff001fefa4 = t255;
    *(uint8_t*)0x7fff001fefa3 = t256;
    *(uint8_t*)0x7fff001fefa2 = t257;
    *(uint8_t*)0x7fff001fefa1 = t258;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t259;
    *(uint8_t*)0x7fff001fefae = t260;
    *(uint8_t*)0x7fff001fefad = t261;
    *(uint8_t*)0x7fff001fefac = t262;
    *(uint8_t*)0x7fff001fefab = t263;
    *(uint8_t*)0x7fff001fefaa = t264;
    *(uint8_t*)0x7fff001fefa9 = t265;
    *(uint64_t*)0x7fff001fefa8 = v2051;

    // 0x18221a0e1: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb8 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x18221a0e9: push rax
    *(uint64_t*)0x7fff001fee30 = v2497;

    // 0x18221a0ec: mov qword ptr [rsp + 0x190], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v2584;

    // 0x18221a0f5: mov qword ptr [rsp + 0x190], rax
    *(uint64_t*)0x7fff001fefc8 = v2598;

    // 0x18221a108: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t189;
    *(uint8_t*)0x7fff001fee26 = t190;
    *(uint8_t*)0x7fff001fee25 = t191;
    *(uint8_t*)0x7fff001fee24 = t192;
    *(uint8_t*)0x7fff001fee23 = t193;
    *(uint8_t*)0x7fff001fee22 = t194;
    *(uint8_t*)0x7fff001fee21 = t195;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x18221a11a: mov qword ptr [rsp + 0x1b0], rbx
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x1;
    *(uint8_t*)0x7fff001fefd3 = 0x7f;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint8_t*)0x7fff001fefd1 = 0xbd;
    *(uint64_t*)0x7fff001fefd0 = v2652;

    // 0x18221a88d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182271b7a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182271b8b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x182229724: push rbp
    *(uint8_t*)0x7fff001fee37 = t245;
    *(uint8_t*)0x7fff001fee36 = t246;
    *(uint8_t*)0x7fff001fee35 = t247;
    *(uint8_t*)0x7fff001fee34 = t248;
    *(uint8_t*)0x7fff001fee33 = t249;
    *(uint8_t*)0x7fff001fee32 = t250;
    *(uint8_t*)0x7fff001fee31 = t251;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x182229733: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xa2;
    *(uint8_t*)0x7fff001fed9e = 0x18;
    *(uint8_t*)0x7fff001fed9d = 0x5a;
    *(uint8_t*)0x7fff001fed9c = 0x2d;
    *(uint8_t*)0x7fff001fed9b = 0x6c;
    *(uint8_t*)0x7fff001fed9a = 0xe6;
    *(uint8_t*)0x7fff001fed99 = 0x82;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x182229744: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x60;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x4;
    *(uint64_t*)0x7fff001fed00 = v2807;

    // 0x182229750: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t266;
    *(uint8_t*)0x7fff001fece6 = t267;
    *(uint8_t*)0x7fff001fece5 = t268;
    *(uint8_t*)0x7fff001fece4 = t269;
    *(uint8_t*)0x7fff001fece3 = t270;
    *(uint8_t*)0x7fff001fece2 = t271;
    *(uint8_t*)0x7fff001fece1 = t272;
    *(uint64_t*)0x7fff001fece0 = v2820;

    // 0x182229771: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t273;
    *(uint8_t*)0x7fff001fed0e = t274;
    *(uint8_t*)0x7fff001fed0d = t275;
    *(uint8_t*)0x7fff001fed0c = t276;
    *(uint8_t*)0x7fff001fed0b = t277;
    *(uint8_t*)0x7fff001fed0a = t278;
    *(uint8_t*)0x7fff001fed09 = t279;
    *(uint64_t*)0x7fff001fed08 = v2833;

    // 0x182229784: cmp r10, rdx
    *(bytes<0>*)<sym> = 0xf68771c5199d9548;

    // 0x18222978b: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2877;

    // 0x18222979c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x1a686d3d79df46ba;

    // 0x1822297b0: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x1a686d3d79df46b9;

    // 0x1822297b6: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1822297c8: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t280;
    *(uint8_t*)0x7fff001fede6 = t281;
    *(uint8_t*)0x7fff001fede5 = t282;
    *(uint8_t*)0x7fff001fede4 = t283;
    *(uint8_t*)0x7fff001fede3 = t284;
    *(uint8_t*)0x7fff001fede2 = t285;
    *(uint8_t*)0x7fff001fede1 = t286;
    *(uint64_t*)0x7fff001fede0 = v2940;

    // 0x1822297d1: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t287;
    *(uint8_t*)0x7fff001fee16 = t288;
    *(uint8_t*)0x7fff001fee15 = t289;
    *(uint8_t*)0x7fff001fee14 = t290;
    *(uint8_t*)0x7fff001fee13 = t291;
    *(uint8_t*)0x7fff001fee12 = t292;
    *(uint8_t*)0x7fff001fee11 = t293;
    *(uint64_t*)0x7fff001fee10 = v2953;

    // 0x1822297da: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t294;
    *(uint8_t*)0x7fff001fedde = t295;
    *(uint8_t*)0x7fff001feddd = t296;
    *(uint8_t*)0x7fff001feddc = t297;
    *(uint8_t*)0x7fff001feddb = t298;
    *(uint8_t*)0x7fff001fedda = t299;
    *(uint8_t*)0x7fff001fedd9 = t300;
    *(uint64_t*)0x7fff001fedd8 = v2966;

    // 0x1822297e6: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t301;
    *(uint8_t*)0x7fff001fed3e = t302;
    *(uint8_t*)0x7fff001fed3d = t303;
    *(uint8_t*)0x7fff001fed3c = t304;
    *(uint8_t*)0x7fff001fed3b = t305;
    *(uint8_t*)0x7fff001fed3a = t306;
    *(uint8_t*)0x7fff001fed39 = t307;
    *(uint64_t*)0x7fff001fed38 = v2979;

    // 0x1822297f5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t308;
    *(uint8_t*)0x7fff001fecfe = t309;
    *(uint8_t*)0x7fff001fecfd = t310;
    *(uint8_t*)0x7fff001fecfc = t311;
    *(uint8_t*)0x7fff001fecfb = t312;
    *(uint8_t*)0x7fff001fecfa = t313;
    *(uint8_t*)0x7fff001fecf9 = t314;
    *(uint64_t*)0x7fff001fecf8 = v2992;

    // 0x182229804: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t315;
    *(uint8_t*)0x7fff001fedbe = t316;
    *(uint8_t*)0x7fff001fedbd = t317;
    *(uint8_t*)0x7fff001fedbc = t318;
    *(uint8_t*)0x7fff001fedbb = t319;
    *(uint8_t*)0x7fff001fedba = t320;
    *(uint8_t*)0x7fff001fedb9 = t321;
    *(uint64_t*)0x7fff001fedb8 = v3005;

    // 0x182229810: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x7f;
    *(uint8_t*)0x7fff001fed14 = 0xff;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x1f;
    *(uint8_t*)0x7fff001fed11 = 0xf0;
    *(uint64_t*)0x7fff001fed10 = v3018;

    // 0x18222981f: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t322;
    *(uint8_t*)0x7fff001fedae = t323;
    *(uint8_t*)0x7fff001fedad = t324;
    *(uint8_t*)0x7fff001fedac = t325;
    *(uint8_t*)0x7fff001fedab = t326;
    *(uint8_t*)0x7fff001fedaa = t327;
    *(uint8_t*)0x7fff001feda9 = t328;
    *(uint64_t*)0x7fff001feda8 = v3031;

    // 0x18222982e: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t329;
    *(uint8_t*)0x7fff001fecee = t330;
    *(uint8_t*)0x7fff001feced = t331;
    *(uint8_t*)0x7fff001fecec = t332;
    *(uint8_t*)0x7fff001feceb = t333;
    *(uint8_t*)0x7fff001fecea = t334;
    *(uint8_t*)0x7fff001fece9 = t335;
    *(uint64_t*)0x7fff001fece8 = v3044;

    // 0x18222985a: cmp eax, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x182229873: test edi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822298be: mov qword ptr [rax + rdx], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x35;
    *(uint64_t*)0x18 = v3202;

    // 0x1822298df: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t336;
    *(uint8_t*)0x7fff001fedee = t337;
    *(uint8_t*)0x7fff001feded = t338;
    *(uint8_t*)0x7fff001fedec = t339;
    *(uint8_t*)0x7fff001fedeb = t340;
    *(uint8_t*)0x7fff001fedea = t341;
    *(uint8_t*)0x7fff001fede9 = t342;
    *(uint64_t*)0x7fff001fede8 = v2805;

    // 0x1822298ea: mov qword ptr [rax + r11], rdx
    *(uint8_t*)0x7 = 0x96;
    *(uint8_t*)0x6 = 0x40;
    *(uint8_t*)0x5 = 0x4f;
    *(uint8_t*)0x4 = 0xf5;
    *(uint8_t*)0x3 = 0xd0;
    *(uint8_t*)0x2 = 0xff;
    *(uint8_t*)0x1 = 0x3f;
    *(uint64_t*)0x0 = v3246;

    // 0x18222993b: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0x2d;
    *(uint8_t*)0x7fff001feda1 = 0x2c;
    *(uint64_t*)0x7fff001feda0 = v3362;

    // 0x18222995c: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x6e89e7c851e07949;

    // 0x182229963: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3407;

    // 0x182229976: cmp r10, r9
    *(bytes<0>*)<sym> = 0x6e89e7c851e0794a;

    // 0x1822299c4: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v2909;

    // 0x1822299de: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x7f;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xbd;
    *(uint64_t*)0x7fff001fecf0 = v3341;

    // 0x1822299f3: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x12;
    *(uint8_t*)0x7fff001fed8e = 0xdf;
    *(uint8_t*)0x7fff001fed8d = 0x77;
    *(uint8_t*)0x7fff001fed8c = 0x60;
    *(uint8_t*)0x7fff001fed8b = 0x79;
    *(uint8_t*)0x7fff001fed8a = 0x8c;
    *(uint8_t*)0x7fff001fed89 = 0x54;
    *(uint64_t*)0x7fff001fed88 = v3581;

    // 0x182229a21: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v3639;

    // 0x182229a33: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3670;

    // 0x182229a44: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0xa2;
    *(uint8_t*)0x7fff001fee0e = 0xf6;
    *(uint8_t*)0x7fff001fee0d = 0xf4;
    *(uint8_t*)0x7fff001fee0c = 0xda;
    *(uint8_t*)0x7fff001fee0b = 0x7e;
    *(uint8_t*)0x7fff001fee0a = 0xa;
    *(uint8_t*)0x7fff001fee09 = 0x38;
    *(uint64_t*)0x7fff001fee08 = v3448;

    // 0x182229a62: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t343;
    *(uint8_t*)0x7fff001fed56 = t344;
    *(uint8_t*)0x7fff001fed55 = t345;
    *(uint8_t*)0x7fff001fed54 = t346;
    *(uint8_t*)0x7fff001fed53 = t347;
    *(uint8_t*)0x7fff001fed52 = t348;
    *(uint8_t*)0x7fff001fed51 = t349;
    *(uint64_t*)0x7fff001fed50 = v3735;

    // 0x182229b49: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x1e;
    *(uint8_t*)0x7fff001fed2e = 0x2c;
    *(uint8_t*)0x7fff001fed2d = 0x24;
    *(uint8_t*)0x7fff001fed2c = 0xde;
    *(uint8_t*)0x7fff001fed2b = 0xdd;
    *(uint8_t*)0x7fff001fed2a = 0x40;
    *(uint8_t*)0x7fff001fed29 = 0x10;
    *(uint64_t*)0x7fff001fed28 = v3994;

    // 0x182229b5d: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x89;
    *(uint8_t*)0x7fff001fed1a = 0xbd;
    *(uint8_t*)0x7fff001fed19 = 0x60;
    *(uint64_t*)0x7fff001fed18 = v4014;

    // 0x182229b6e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4045;

    // 0x182229b75: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xc4;
    *(uint8_t*)0x7fff001fed26 = 0xe4;
    *(uint8_t*)0x7fff001fed25 = 0x8;
    *(uint8_t*)0x7fff001fed24 = 0xa8;
    *(uint8_t*)0x7fff001fed23 = 0x6c;
    *(uint8_t*)0x7fff001fed22 = 0xa0;
    *(uint8_t*)0x7fff001fed21 = 0x87;
    *(uint64_t*)0x7fff001fed20 = v4064;

    // 0x182229bca: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8b0012b77be1441c;

    // 0x182229bda: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v4180;

    // 0x182229c8c: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v4391;

    // 0x182229cb7: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3057;

    // 0x182229ce7: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x1821d3597 = 0x0;
    *(uint8_t*)0x1821d3596 = 0x0;
    *(uint8_t*)0x1821d3595 = 0x0;
    *(uint8_t*)0x1821d3594 = 0x0;
    *(uint8_t*)0x1821d3593 = 0x81;
    *(uint8_t*)0x1821d3592 = 0x2d;
    *(uint8_t*)0x1821d3591 = 0x2c;
    *(uint64_t*)0x1821d3590 = v4487;

    // 0x182229d01: cmp r11, rax
    *(bytes<0>*)<sym> = 0xdeb911ec9ecd927;

    // 0x182229d14: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4541;

    // 0x182229d4a: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x20;
    *(uint8_t*)0x7fff001fed46 = 0xbb;
    *(uint8_t*)0x7fff001fed45 = 0x9a;
    *(uint8_t*)0x7fff001fed44 = 0xa6;
    *(uint8_t*)0x7fff001fed43 = 0xe3;
    *(uint8_t*)0x7fff001fed42 = 0xa6;
    *(uint8_t*)0x7fff001fed41 = 0x33;
    *(uint64_t*)0x7fff001fed40 = v4612;

    // 0x182229de0: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t350;
    *(uint8_t*)0x7fff001fed5e = t351;
    *(uint8_t*)0x7fff001fed5d = t352;
    *(uint8_t*)0x7fff001fed5c = t353;
    *(uint8_t*)0x7fff001fed5b = t354;
    *(uint8_t*)0x7fff001fed5a = t355;
    *(uint8_t*)0x7fff001fed59 = t356;
    *(uint64_t*)0x7fff001fed58 = v4785;

    // 0x182229e26: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t357;
    *(uint8_t*)0x7fff001fed66 = t358;
    *(uint8_t*)0x7fff001fed65 = t359;
    *(uint8_t*)0x7fff001fed64 = t360;
    *(uint8_t*)0x7fff001fed63 = t361;
    *(uint8_t*)0x7fff001fed62 = t362;
    *(uint8_t*)0x7fff001fed61 = t363;
    *(uint64_t*)0x7fff001fed60 = v4867;

    // 0x182229e4b: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4908;

    // 0x182229e9e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t364;
    *(uint8_t*)0x7fff001fed76 = t365;
    *(uint8_t*)0x7fff001fed75 = t366;
    *(uint8_t*)0x7fff001fed74 = t367;
    *(uint8_t*)0x7fff001fed73 = t368;
    *(uint8_t*)0x7fff001fed72 = t369;
    *(uint8_t*)0x7fff001fed71 = t370;
    *(uint64_t*)0x7fff001fed70 = v5005;

    // 0x182229eae: movzx ecx, dl
    *(bytes<0>*)<sym> = t371;
    *(bytes<0>*)<sym> = t372;

    // 0x182229eb1: and esi, ecx
    *(bytes<0>*)<sym> = t373;

    // 0x182229eb6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t374;
    *(uint8_t*)0x7fff001fedd6 = t375;
    *(uint8_t*)0x7fff001fedd5 = t376;
    *(uint8_t*)0x7fff001fedd4 = t377;
    *(uint8_t*)0x7fff001fedd3 = t378;
    *(uint8_t*)0x7fff001fedd2 = t379;
    *(uint8_t*)0x7fff001fedd1 = t380;
    *(uint64_t*)0x7fff001fedd0 = v5032;

    // 0x182229ee9: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t381;
    *(uint8_t*)0x7fff001fed6e = t382;
    *(uint8_t*)0x7fff001fed6d = t383;
    *(uint8_t*)0x7fff001fed6c = t384;
    *(uint8_t*)0x7fff001fed6b = t385;
    *(uint8_t*)0x7fff001fed6a = t386;
    *(uint8_t*)0x7fff001fed69 = t387;
    *(uint64_t*)0x7fff001fed68 = v5103;

    // 0x182229efc: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x9b;
    *(uint8_t*)0x7fff001fed96 = 0x8d;
    *(uint8_t*)0x7fff001fed95 = 0x49;
    *(uint8_t*)0x7fff001fed94 = 0xdf;
    *(uint8_t*)0x7fff001fed93 = 0xef;
    *(uint8_t*)0x7fff001fed92 = 0x1e;
    *(uint8_t*)0x7fff001fed91 = 0x8b;
    *(uint64_t*)0x7fff001fed90 = v4925;

    // 0x182229f46: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x182229fea: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5397;

    // 0x18222a035: mov qword ptr [rcx + r13], r15
    *(uint8_t*)0x1821d359f = 0x0;
    *(uint8_t*)0x1821d359e = 0x0;
    *(uint8_t*)0x1821d359d = 0x0;
    *(uint8_t*)0x1821d359c = 0x0;
    *(uint8_t*)0x1821d359b = 0x89;
    *(uint8_t*)0x1821d359a = 0xbd;
    *(uint8_t*)0x1821d3599 = 0x60;
    *(uint64_t*)0x1821d3598 = v5467;

    // 0x18222a050: cmp r12, rax
    *(bytes<0>*)<sym> = t388;

    // 0x18222a064: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5521;

    // 0x18222a074: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x96;
    *(uint8_t*)0x7fff001fee16 = 0x40;
    *(uint8_t*)0x7fff001fee15 = 0x4f;
    *(uint8_t*)0x7fff001fee14 = 0xf5;
    *(uint8_t*)0x7fff001fee13 = 0xd0;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0x3f;
    *(uint64_t*)0x7fff001fee10 = v5538;

    // 0x18222a09d: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5563;

    // 0x18222a0d0: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t389;
    *(uint8_t*)0x7fff001fedfe = t390;
    *(uint8_t*)0x7fff001fedfd = t391;
    *(uint8_t*)0x7fff001fedfc = t392;
    *(uint8_t*)0x7fff001fedfb = t393;
    *(uint8_t*)0x7fff001fedfa = t394;
    *(uint8_t*)0x7fff001fedf9 = t395;
    *(uint64_t*)0x7fff001fedf8 = v5634;

    // 0x18222a112: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t396;
    *(uint8_t*)0x7fff001fedf6 = t397;
    *(uint8_t*)0x7fff001fedf5 = t398;
    *(uint8_t*)0x7fff001fedf4 = t399;
    *(uint8_t*)0x7fff001fedf3 = t400;
    *(uint8_t*)0x7fff001fedf2 = t401;
    *(uint8_t*)0x7fff001fedf1 = t402;
    *(uint64_t*)0x7fff001fedf0 = v5726;

    // 0x18222a155: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5799;

    // 0x18222a1e8: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5994;

    // 0x18222a1f3: mov qword ptr [rbp - 0x50], r9
    *(uint8_t*)0x7fff001fede7 = t403;
    *(uint8_t*)0x7fff001fede6 = t404;
    *(uint8_t*)0x7fff001fede5 = t405;
    *(uint8_t*)0x7fff001fede4 = t406;
    *(uint8_t*)0x7fff001fede3 = t407;
    *(uint8_t*)0x7fff001fede2 = t408;
    *(uint8_t*)0x7fff001fede1 = t409;
    *(uint64_t*)0x7fff001fede0 = v6016;

    // 0x18222a2a8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t410;
    *(uint8_t*)0x7fff001fedde = t411;
    *(uint8_t*)0x7fff001feddd = t412;
    *(uint8_t*)0x7fff001feddc = t413;
    *(uint8_t*)0x7fff001feddb = t414;
    *(uint8_t*)0x7fff001fedda = t415;
    *(uint8_t*)0x7fff001fedd9 = t416;
    *(uint64_t*)0x7fff001fedd8 = v6273;

    // 0x18222a3ae: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t417;
    *(uint8_t*)0x7fff001fee46 = t418;
    *(uint8_t*)0x7fff001fee45 = t419;
    *(uint8_t*)0x7fff001fee44 = t420;
    *(uint8_t*)0x7fff001fee43 = t421;
    *(uint8_t*)0x7fff001fee42 = t422;
    *(uint8_t*)0x7fff001fee41 = t423;
    *(uint64_t*)0x7fff001fee40 = v6635;

    // 0x18222a3b2: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t424;
    *(uint8_t*)0x7fff001fee4e = t425;
    *(uint8_t*)0x7fff001fee4d = t426;
    *(uint8_t*)0x7fff001fee4c = t427;
    *(uint8_t*)0x7fff001fee4b = t428;
    *(uint8_t*)0x7fff001fee4a = t429;
    *(uint8_t*)0x7fff001fee49 = t430;
    *(uint64_t*)0x7fff001fee48 = v6300;

    // 0x18222a3bb: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t431;
    *(uint8_t*)0x7fff001fee76 = t432;
    *(uint8_t*)0x7fff001fee75 = t433;
    *(uint8_t*)0x7fff001fee74 = t434;
    *(uint8_t*)0x7fff001fee73 = t435;
    *(uint8_t*)0x7fff001fee72 = t436;
    *(uint8_t*)0x7fff001fee71 = t437;
    *(uint64_t*)0x7fff001fee70 = v6659;

    // 0x18222a3c0: mov qword ptr [r12 + 0x50], r13
    *(uint8_t*)0x7fff001fee97 = t438;
    *(uint8_t*)0x7fff001fee96 = t439;
    *(uint8_t*)0x7fff001fee95 = t440;
    *(uint8_t*)0x7fff001fee94 = t441;
    *(uint8_t*)0x7fff001fee93 = t442;
    *(uint8_t*)0x7fff001fee92 = t443;
    *(uint8_t*)0x7fff001fee91 = t444;
    *(uint64_t*)0x7fff001fee90 = v6123;

    // 0x18222a3c9: mov qword ptr [r12 + 0x68], rax
    *(uint8_t*)0x7fff001feeaf = t445;
    *(uint8_t*)0x7fff001feeae = t446;
    *(uint8_t*)0x7fff001feead = t447;
    *(uint8_t*)0x7fff001feeac = t448;
    *(uint8_t*)0x7fff001feeab = t449;
    *(uint8_t*)0x7fff001feeaa = t450;
    *(uint8_t*)0x7fff001feea9 = t451;
    *(uint64_t*)0x7fff001feea8 = v6683;

    // 0x18222a3ce: mov qword ptr [r12 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = t452;
    *(uint8_t*)0x7fff001fefa6 = t453;
    *(uint8_t*)0x7fff001fefa5 = t454;
    *(uint8_t*)0x7fff001fefa4 = t455;
    *(uint8_t*)0x7fff001fefa3 = t456;
    *(uint8_t*)0x7fff001fefa2 = t457;
    *(uint8_t*)0x7fff001fefa1 = t458;
    *(uint64_t*)0x7fff001fefa0 = v6440;

    // 0x18222a3d6: mov qword ptr [r12 + 0x168], r8
    *(uint8_t*)0x7fff001fefaf = t459;
    *(uint8_t*)0x7fff001fefae = t460;
    *(uint8_t*)0x7fff001fefad = t461;
    *(uint8_t*)0x7fff001fefac = t462;
    *(uint8_t*)0x7fff001fefab = t463;
    *(uint8_t*)0x7fff001fefaa = t464;
    *(uint8_t*)0x7fff001fefa9 = t465;
    *(uint64_t*)0x7fff001fefa8 = v6578;

    // 0x18222a3e6: movzx eax, al
    *(bytes<0>*)<sym> = t466;
    *(bytes<0>*)<sym> = t467;

    // 0x18222a3f7: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t468;
    *(uint8_t*)0x7fff001fefce = t469;
    *(uint8_t*)0x7fff001fefcd = t470;
    *(uint8_t*)0x7fff001fefcc = t471;
    *(uint8_t*)0x7fff001fefcb = t472;
    *(uint8_t*)0x7fff001fefca = t473;
    *(uint8_t*)0x7fff001fefc9 = t474;
    *(uint64_t*)0x7fff001fefc8 = v6749;

    // 0x18222a48f: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t475;
    *(uint8_t*)0x7fff001fefde = t476;
    *(uint8_t*)0x7fff001fefdd = t477;
    *(uint8_t*)0x7fff001fefdc = t478;
    *(uint8_t*)0x7fff001fefdb = t479;
    *(uint8_t*)0x7fff001fefda = t480;
    *(uint8_t*)0x7fff001fefd9 = t481;
    *(uint64_t*)0x7fff001fefd8 = v6907;

    // 0x18222a4c4: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6960;

    // 0x18222180e: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x18;
    *(uint64_t*)0x7fff001fee38 = 0x182221813;

    // 0x18222181b: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x18;
    *(uint64_t*)0x7fff001feff8 = 0x182221820;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t482;
    *(uint8_t*)0x7fff001feff6 = t483;
    *(uint8_t*)0x7fff001feff5 = t484;
    *(uint8_t*)0x7fff001feff4 = t485;
    *(uint8_t*)0x7fff001feff3 = t486;
    *(uint8_t*)0x7fff001feff2 = t487;
    *(uint8_t*)0x7fff001feff1 = t488;
    *(uint64_t*)0x7fff001feff0 = v7223;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t489;
    *(uint8_t*)0x7fff001fefee = t490;
    *(uint8_t*)0x7fff001fefed = t491;
    *(uint8_t*)0x7fff001fefec = t492;
    *(uint8_t*)0x7fff001fefeb = t493;
    *(uint8_t*)0x7fff001fefea = t494;
    *(uint8_t*)0x7fff001fefe9 = t495;
    *(uint64_t*)0x7fff001fefe8 = v7213;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t496;
    *(uint8_t*)0x7fff001fefe6 = t497;
    *(uint8_t*)0x7fff001fefe5 = t498;
    *(uint8_t*)0x7fff001fefe4 = t499;
    *(uint8_t*)0x7fff001fefe3 = t500;
    *(uint8_t*)0x7fff001fefe2 = t501;
    *(uint8_t*)0x7fff001fefe1 = t502;
    *(uint64_t*)0x7fff001fefe0 = v7179;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7235;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t503;
```
