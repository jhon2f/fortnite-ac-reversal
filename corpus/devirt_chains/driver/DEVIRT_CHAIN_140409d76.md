# Devirtualized pseudocode — chain driver_140409d76

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140409d76` |
| seed | `0xbf3d5f2c19f312ca` |
| insns_emulated | `4000` |
| expected_insns | `1002` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x108bda169a4bc486` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 988 |
| raw mem_writes | 7011 |
| stmts after lifting | 7999 |
| constant-only writes before fold | 7024 |
| constant-only writes after fold  | 7024 |
| byte-stores coalesced | 120 |
| stmts killed by DCE | 6424 |
| CSE duplicate RHS avoided | 35 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x4fac64a9e4cd8f1c
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x108bda169a4bc488
```

## CSE common sub-expressions

```
    t1 = (v4477 ^ v4473)
    t2 = (v4479 * v4473)
    t3 = (v4490 >> 0x3c)
    t4 = (v4499 >> 0x20)
    t5 = (v4501 >> (zext<64>(extract<7:0>(v4492)) & 0x3f))
    t6 = (v4508 ^ v4486)
    t7 = (v4527 * v4473)
    t8 = (v4540 ^ v4538)
    t9 = (v4544 * v4538)
   t10 = (v4555 >> 0x3c)
   t11 = (v4564 >> 0x20)
   t12 = (v4566 >> (zext<64>(extract<7:0>(v4557)) & 0x3f))
   t13 = (v4475 ^ v4580)
   t14 = (v4582 * v4580)
   t15 = (v4593 >> 0x3c)
   t16 = (v4602 >> 0x20)
   t17 = (v4604 >> (zext<64>(extract<7:0>(v4595)) & 0x3f))
   t18 = (v4573 ^ v4551)
   t19 = (v4618 * v4538)
   t20 = (v4611 ^ v4589)
   t21 = (v4629 * v4580)
   t22 = (v4636 ^ v4625)
   t23 = (v4647 ^ v4640)
   t24 = (v4658 ^ v4656)
   t25 = (v4660 * v4656)
   t26 = (v4671 >> 0x3c)
   t27 = (v4680 >> 0x20)
   t28 = (v4682 >> (zext<64>(extract<7:0>(v4673)) & 0x3f))
   t29 = (v4689 ^ v4667)
   t30 = (v4696 * v4656)
   t31 = (v4703 ^ v4625)
   t32 = (v4714 ^ v4707)
   t33 = (v4534 ^ v4625)
   t34 = (v4756 + v4738)
   t35 = (v4716 | v4649)
   t36 = concat(0x0, ((v4778 == 1) ? 0x1 : 0x0))
   t37 = (v4795 ^ v4793)
   t38 = (v4797 * v4793)
   t39 = (v4808 >> 0x3c)
   t40 = (v4817 >> 0x20)
   t41 = (v4819 >> (zext<64>(extract<7:0>(v4810)) & 0x3f))
   t42 = (v4826 ^ v4804)
   t43 = (v4833 * v4793)
   t44 = (v4840 ^ v4625)
   t45 = (v4851 ^ v4844)
   t46 = concat(0x0, ((v4858 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v4875)
   t48 = (v4758 * v4876)
   t49 = (v4947 - v4954)
   t50 = (v4966 + v4958)
   t51 = (v4976 + v4954)
   t52 = (v5184 - v4980)
   t53 = (v5395 - v4980)
   t54 = (v5415 ^ v5413)
   t55 = (v5417 * v5413)
   t56 = (v5428 >> 0x3c)
   t57 = (v5437 >> 0x20)
   t58 = (v5439 >> (zext<64>(extract<7:0>(v5430)) & 0x3f))
   t59 = (v5453 + v5405)
   t60 = (v5446 ^ v5424)
   t61 = (v5463 * v5413)
   t62 = (v5476 ^ v5474)
   t63 = (v5478 * v5474)
   t64 = (v5489 >> 0x3c)
   t65 = (v5498 >> 0x20)
   t66 = (v5500 >> (zext<64>(extract<7:0>(v5491)) & 0x3f))
   t67 = (v5507 ^ v5485)
   t68 = (v5514 * v5474)
   t69 = (v5470 ^ v5521)
   t70 = (v5532 ^ v5525)
   t71 = (v5543 ^ v5541)
   t72 = (v5545 * v5541)
   t73 = (v5556 >> 0x3c)
   t74 = (v5565 >> 0x20)
   t75 = (v5567 >> (zext<64>(extract<7:0>(v5558)) & 0x3f))
   t76 = (v5574 ^ v5552)
   t77 = (v5581 * v5541)
   t78 = (v5588 ^ v5521)
   t79 = (v5601 ^ v5599)
   t80 = (v5603 * v5599)
   t81 = (v5614 >> 0x3c)
   t82 = (v5623 >> 0x20)
   t83 = (v5625 >> (zext<64>(extract<7:0>(v5616)) & 0x3f))
   t84 = (v5639 ^ v5592)
   t85 = (v5641 | v5534)
   t86 = (v5632 ^ v5610)
   t87 = (v5655 * v5599)
   t88 = (v5662 ^ v5521)
   t89 = (v5673 ^ v5666)
   t90 = (v5675 | v5648)
   t91 = concat(0x0, ((v5691 == 1) ? 0x1 : 0x0))
   t92 = (v5719 ^ v5717)
   t93 = (v5721 * v5717)
   t94 = (v5732 >> 0x3c)
   t95 = (v5741 >> 0x20)
   t96 = (v5743 >> (zext<64>(extract<7:0>(v5734)) & 0x3f))
   t97 = (v5750 ^ v5728)
   t98 = (v5757 * v5717)
   t99 = (v5764 ^ v5521)
  t100 = (v5786 - v4980)
  t101 = (v5812 + v5804)
  t102 = (v5855 - v5847)
  t103 = (v5869 ^ v5865)
  t104 = (v5871 * v5865)
  t105 = (v5882 >> 0x3c)
  t106 = (v5891 >> 0x20)
  t107 = (v5893 >> (zext<64>(extract<7:0>(v5884)) & 0x3f))
  t108 = (v5900 ^ v5878)
  t109 = (v5916 ^ v5914)
  t110 = (v5918 * v5914)
  t111 = (v5929 >> 0x3c)
  t112 = (v5938 >> 0x20)
  t113 = (v5940 >> (zext<64>(extract<7:0>(v5931)) & 0x3f))
  t114 = (v5907 * v5865)
  t115 = (v5947 ^ v5925)
  t116 = (v5958 * v5914)
  t117 = (v5954 ^ v5965)
  t118 = (v5978 ^ v5976)
  t119 = (v5980 * v5976)
  t120 = (v5991 >> 0x3c)
  t121 = (v6000 >> 0x20)
  t122 = (v6002 >> (zext<64>(extract<7:0>(v5993)) & 0x3f))
  t123 = (v6016 ^ v5969)
  t124 = (v6009 ^ v5987)
  t125 = (v6025 * v5976)
  t126 = (v6032 ^ v5965)
  t127 = (v6043 ^ v6036)
  t128 = (v6045 | v6018)
  t129 = (v6061 ^ v6059)
  t130 = (v6063 * v6059)
  t131 = (v6074 >> 0x3c)
  t132 = (v6083 >> 0x20)
  t133 = (v6085 >> (zext<64>(extract<7:0>(v6076)) & 0x3f))
  t134 = (v6092 ^ v6070)
  t135 = (v6099 * v6059)
  t136 = (v6106 ^ v5965)
  t137 = (v6117 ^ v6110)
  t138 = (v6119 | v6052)
  t139 = concat(0x0, ((v6168 == 1) ? 0x1 : 0x0))
  t140 = (v6174 ^ v6172)
  t141 = (v6176 * v6172)
  t142 = (v6187 >> 0x3c)
  t143 = (v6196 >> 0x20)
  t144 = (v6198 >> (zext<64>(extract<7:0>(v6189)) & 0x3f))
  t145 = (v6205 ^ v6183)
  t146 = (v6219 * v6172)
  t147 = (v6226 ^ v5965)
  t148 = (v6230 - v4980)
  t149 = (v6277 + v6269)
  t150 = (v4980 + v2792)
  t151 = (v6319 + v6311)
  t152 = (v6417 | v4773)
  t153 = concat(0x0, ((v6424 == 0) ? 0x1 : 0x0))
  t154 = (v6619 - v6621)
  t155 = (v6631 + v6621)
  t156 = (v6621 - v6654)
  t157 = concat(extract<63:8>(v7009), 0x0)
  t158 = (v7169 * v7171)
  t159 = (v7177 + v7173)
  t160 = (v7187 | v7171)
  t161 = (v7193 * v7161)
  t162 = -(v7200)
  t163 = -(v7253)
  t164 = (v7301 - v7253)
  t165 = (v7345 + v7337)
  t166 = (v7492 + v4738)
  t167 = (v7494 * v7171)
  t168 = (v7506 - v7502)
  t169 = (v7528 - v7520)
  t170 = (v7538 + v7530)
  t171 = (v7560 - v7552)
  t172 = (v7570 + v7562)
  t173 = (v7592 - v7584)
  t174 = (v7584 + v2792)
  t175 = (v7610 + v7602)
  t176 = (v7645 * v7171)
  t177 = (v7173 - v7189)
  t178 = (v7651 + v7659)
  t179 = (v7667 + v7675)
  t180 = (v7659 + v7683)
  t181 = (v7675 + v7703)
  t182 = (v7731 + v7723)
  t183 = (v7647 + v2959)
  t184 = (v7745 + v7189)
  t185 = (v7801 + v7793)
  t186 = (v7803 + v6333)
  t187 = extract<63:56>(v2048)
  t188 = extract<55:48>(v2048)
  t189 = extract<47:40>(v2048)
  t190 = extract<39:32>(v2048)
  t191 = extract<31:24>(v2048)
  t192 = extract<23:16>(v2048)
  t193 = extract<15:8>(v2048)
  t194 = extract<63:56>(v2050)
  t195 = extract<55:48>(v2050)
  t196 = extract<47:40>(v2050)
  t197 = extract<39:32>(v2050)
  t198 = extract<31:24>(v2050)
  t199 = extract<23:16>(v2050)
  t200 = extract<15:8>(v2050)
  t201 = extract<63:56>(v2054)
  t202 = extract<55:48>(v2054)
  t203 = extract<47:40>(v2054)
  t204 = extract<39:32>(v2054)
  t205 = extract<31:24>(v2054)
  t206 = extract<23:16>(v2054)
  t207 = extract<15:8>(v2054)
  t208 = extract<63:56>(v2058)
  t209 = extract<55:48>(v2058)
  t210 = extract<47:40>(v2058)
  t211 = extract<39:32>(v2058)
  t212 = extract<31:24>(v2058)
  t213 = extract<23:16>(v2058)
  t214 = extract<15:8>(v2058)
  t215 = extract<63:56>(v2056)
  t216 = extract<55:48>(v2056)
  t217 = extract<47:40>(v2056)
  t218 = extract<39:32>(v2056)
  t219 = extract<31:24>(v2056)
  t220 = extract<23:16>(v2056)
  t221 = extract<15:8>(v2056)
  t222 = extract<63:56>(v2051)
  t223 = extract<55:48>(v2051)
  t224 = extract<47:40>(v2051)
  t225 = extract<39:32>(v2051)
  t226 = extract<31:24>(v2051)
  t227 = extract<23:16>(v2051)
  t228 = extract<15:8>(v2051)
  t229 = extract<63:56>(v2053)
  t230 = extract<55:48>(v2053)
  t231 = extract<47:40>(v2053)
  t232 = extract<39:32>(v2053)
  t233 = extract<31:24>(v2053)
  t234 = extract<23:16>(v2053)
  t235 = extract<15:8>(v2053)
  t236 = extract<63:56>(v2055)
  t237 = extract<55:48>(v2055)
  t238 = extract<47:40>(v2055)
  t239 = extract<39:32>(v2055)
  t240 = extract<31:24>(v2055)
  t241 = extract<23:16>(v2055)
  t242 = extract<15:8>(v2055)
  t243 = extract<63:56>(v2057)
  t244 = extract<55:48>(v2057)
  t245 = extract<47:40>(v2057)
  t246 = extract<39:32>(v2057)
  t247 = extract<31:24>(v2057)
  t248 = extract<23:16>(v2057)
  t249 = extract<15:8>(v2057)
  t250 = extract<63:56>(v2403)
  t251 = extract<55:48>(v2403)
  t252 = extract<47:40>(v2403)
  t253 = extract<39:32>(v2403)
  t254 = extract<31:24>(v2403)
  t255 = extract<23:16>(v2403)
  t256 = extract<15:8>(v2403)
  t257 = extract<63:56>(v2059)
  t258 = extract<55:48>(v2059)
  t259 = extract<47:40>(v2059)
  t260 = extract<39:32>(v2059)
  t261 = extract<31:24>(v2059)
  t262 = extract<23:16>(v2059)
  t263 = extract<15:8>(v2059)
  t264 = extract<63:56>(v2049)
  t265 = extract<55:48>(v2049)
  t266 = extract<47:40>(v2049)
  t267 = extract<39:32>(v2049)
  t268 = extract<31:24>(v2049)
  t269 = extract<23:16>(v2049)
  t270 = extract<15:8>(v2049)
  t271 = extract<63:56>(v2805)
  t272 = extract<55:48>(v2805)
  t273 = extract<47:40>(v2805)
  t274 = extract<39:32>(v2805)
  t275 = extract<31:24>(v2805)
  t276 = extract<23:16>(v2805)
  t277 = extract<15:8>(v2805)
  t278 = extract<63:56>(v2818)
  t279 = extract<55:48>(v2818)
  t280 = extract<47:40>(v2818)
  t281 = extract<39:32>(v2818)
  t282 = extract<31:24>(v2818)
  t283 = extract<23:16>(v2818)
  t284 = extract<15:8>(v2818)
  t285 = extract<63:56>(v2929)
  t286 = extract<55:48>(v2929)
  t287 = extract<47:40>(v2929)
  t288 = extract<39:32>(v2929)
  t289 = extract<31:24>(v2929)
  t290 = extract<23:16>(v2929)
  t291 = extract<15:8>(v2929)
  t292 = extract<63:56>(v2946)
  t293 = extract<55:48>(v2946)
  t294 = extract<47:40>(v2946)
  t295 = extract<39:32>(v2946)
  t296 = extract<31:24>(v2946)
  t297 = extract<23:16>(v2946)
  t298 = extract<15:8>(v2946)
  t299 = extract<63:56>(v2972)
  t300 = extract<55:48>(v2972)
  t301 = extract<47:40>(v2972)
  t302 = extract<39:32>(v2972)
  t303 = extract<31:24>(v2972)
  t304 = extract<23:16>(v2972)
  t305 = extract<15:8>(v2972)
  t306 = extract<63:56>(v3002)
  t307 = extract<55:48>(v3002)
  t308 = extract<47:40>(v3002)
  t309 = extract<39:32>(v3002)
  t310 = extract<31:24>(v3002)
  t311 = extract<23:16>(v3002)
  t312 = extract<15:8>(v3002)
  t313 = extract<63:56>(v3015)
  t314 = extract<55:48>(v3015)
  t315 = extract<47:40>(v3015)
  t316 = extract<39:32>(v3015)
  t317 = extract<31:24>(v3015)
  t318 = extract<23:16>(v3015)
  t319 = extract<15:8>(v3015)
  t320 = extract<63:56>(v3028)
  t321 = extract<55:48>(v3028)
  t322 = extract<47:40>(v3028)
  t323 = extract<39:32>(v3028)
  t324 = extract<31:24>(v3028)
  t325 = extract<23:16>(v3028)
  t326 = extract<15:8>(v3028)
  t327 = extract<63:56>(v3041)
  t328 = extract<55:48>(v3041)
  t329 = extract<47:40>(v3041)
  t330 = extract<39:32>(v3041)
  t331 = extract<31:24>(v3041)
  t332 = extract<23:16>(v3041)
  t333 = extract<15:8>(v3041)
  t334 = extract<63:56>(v3000)
  t335 = extract<55:48>(v3000)
  t336 = extract<47:40>(v3000)
  t337 = extract<39:32>(v3000)
  t338 = extract<31:24>(v3000)
  t339 = extract<23:16>(v3000)
  t340 = extract<15:8>(v3000)
  t341 = extract<63:56>(v2998)
  t342 = extract<55:48>(v2998)
  t343 = extract<47:40>(v2998)
  t344 = extract<39:32>(v2998)
  t345 = extract<31:24>(v2998)
  t346 = extract<23:16>(v2998)
  t347 = extract<15:8>(v2998)
  t348 = extract<63:56>(v3306)
  t349 = extract<55:48>(v3306)
  t350 = extract<47:40>(v3306)
  t351 = extract<39:32>(v3306)
  t352 = extract<31:24>(v3306)
  t353 = extract<23:16>(v3306)
  t354 = extract<15:8>(v3306)
  t355 = extract<63:56>(v3350)
  t356 = extract<55:48>(v3350)
  t357 = extract<47:40>(v3350)
  t358 = extract<39:32>(v3350)
  t359 = extract<31:24>(v3350)
  t360 = extract<23:16>(v3350)
  t361 = extract<15:8>(v3350)
  t362 = extract<63:56>(v3815)
  t363 = extract<55:48>(v3815)
  t364 = extract<47:40>(v3815)
  t365 = extract<39:32>(v3815)
  t366 = extract<31:24>(v3815)
  t367 = extract<23:16>(v3815)
  t368 = extract<15:8>(v3815)
  t369 = extract<63:56>(v3830)
  t370 = extract<55:48>(v3830)
  t371 = extract<47:40>(v3830)
  t372 = extract<39:32>(v3830)
  t373 = extract<31:24>(v3830)
  t374 = extract<23:16>(v3830)
  t375 = extract<15:8>(v3830)
  t376 = extract<63:56>(v4738)
  t377 = extract<55:48>(v4738)
  t378 = extract<47:40>(v4738)
  t379 = extract<39:32>(v4738)
  t380 = extract<31:24>(v4738)
  t381 = extract<23:16>(v4738)
  t382 = extract<15:8>(v4738)
  t383 = extract<63:56>(v4773)
  t384 = extract<55:48>(v4773)
  t385 = extract<47:40>(v4773)
  t386 = extract<39:32>(v4773)
  t387 = extract<31:24>(v4773)
  t388 = extract<23:16>(v4773)
  t389 = extract<15:8>(v4773)
  t390 = extract<63:56>(v4853)
  t391 = extract<55:48>(v4853)
  t392 = extract<47:40>(v4853)
  t393 = extract<39:32>(v4853)
  t394 = extract<31:24>(v4853)
  t395 = extract<23:16>(v4853)
  t396 = extract<15:8>(v4853)
  t397 = (extract<31:0>(v4873) & extract<31:0>(v4791))
  t398 = extract<63:56>(v4876)
  t399 = extract<55:48>(v4876)
  t400 = extract<47:40>(v4876)
  t401 = extract<39:32>(v4876)
  t402 = extract<31:24>(v4875)
  t403 = extract<23:16>(v4875)
  t404 = extract<15:8>(v4875)
  t405 = extract<63:56>(v5768)
  t406 = extract<55:48>(v5768)
  t407 = extract<47:40>(v5768)
  t408 = extract<39:32>(v5768)
  t409 = extract<31:24>(v5768)
  t410 = extract<23:16>(v5768)
  t411 = extract<15:8>(v5768)
  t412 = extract<63:56>(v6333)
  t413 = extract<55:48>(v6333)
  t414 = extract<47:40>(v6333)
  t415 = extract<39:32>(v6333)
  t416 = extract<31:24>(v6333)
  t417 = extract<23:16>(v6333)
  t418 = extract<15:8>(v6333)
  t419 = extract<63:56>(v6635)
  t420 = extract<55:48>(v6635)
  t421 = extract<47:40>(v6635)
  t422 = extract<39:32>(v6635)
  t423 = extract<31:24>(v6635)
  t424 = extract<23:16>(v6635)
  t425 = extract<15:8>(v6635)
  t426 = extract<63:56>(v6738)
  t427 = extract<55:48>(v6738)
  t428 = extract<47:40>(v6738)
  t429 = extract<39:32>(v6738)
  t430 = extract<31:24>(v6738)
  t431 = extract<23:16>(v6738)
  t432 = extract<15:8>(v6738)
  t433 = extract<63:56>(v6959)
  t434 = extract<55:48>(v6959)
  t435 = extract<47:40>(v6959)
  t436 = extract<39:32>(v6959)
  t437 = extract<31:24>(v6959)
  t438 = extract<23:16>(v6959)
  t439 = extract<15:8>(v6959)
  t440 = extract<63:56>(v6996)
  t441 = extract<55:48>(v6996)
  t442 = extract<47:40>(v6996)
  t443 = extract<39:32>(v6996)
  t444 = extract<31:24>(v6996)
  t445 = extract<23:16>(v6996)
  t446 = extract<15:8>(v6996)
  t447 = extract<63:56>(v7009)
  t448 = extract<55:48>(v7009)
  t449 = extract<47:40>(v7009)
  t450 = extract<39:32>(v7009)
  t451 = extract<31:24>(v7009)
  t452 = extract<23:16>(v7009)
  t453 = extract<15:8>(v7009)
  t454 = extract<63:56>(v7399)
  t455 = extract<55:48>(v7399)
  t456 = extract<47:40>(v7399)
  t457 = extract<39:32>(v7399)
  t458 = extract<31:24>(v7399)
  t459 = extract<23:16>(v7399)
  t460 = extract<15:8>(v7399)
  t461 = extract<63:56>(v7436)
  t462 = extract<55:48>(v7436)
  t463 = extract<47:40>(v7436)
  t464 = extract<39:32>(v7436)
  t465 = extract<31:24>(v7436)
  t466 = extract<23:16>(v7436)
  t467 = extract<15:8>(v7436)
  t468 = extract<63:56>(v7626)
  t469 = extract<55:48>(v7626)
  t470 = extract<47:40>(v7626)
  t471 = extract<39:32>(v7626)
  t472 = extract<31:24>(v7626)
  t473 = extract<23:16>(v7626)
  t474 = extract<15:8>(v7626)
  t475 = extract<63:56>(v7857)
  t476 = extract<55:48>(v7857)
  t477 = extract<47:40>(v7857)
  t478 = extract<39:32>(v7857)
  t479 = extract<31:24>(v7857)
  t480 = extract<23:16>(v7857)
  t481 = extract<15:8>(v7857)
  t482 = extract<63:56>(v7865)
  t483 = extract<55:48>(v7865)
  t484 = extract<47:40>(v7865)
  t485 = extract<39:32>(v7865)
  t486 = extract<31:24>(v7865)
  t487 = extract<23:16>(v7865)
  t488 = extract<15:8>(v7865)
  t489 = extract<63:56>(v7897)
  t490 = extract<55:48>(v7897)
  t491 = extract<47:40>(v7897)
  t492 = extract<39:32>(v7897)
  t493 = extract<31:24>(v7897)
  t494 = extract<23:16>(v7897)
  t495 = extract<15:8>(v7897)
  t496 = extract<63:56>(v7895)
  t497 = extract<55:48>(v7895)
  t498 = extract<47:40>(v7895)
  t499 = extract<39:32>(v7895)
  t500 = extract<31:24>(v7895)
  t501 = extract<23:16>(v7895)
  t502 = extract<15:8>(v7895)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1424b6578: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142b59f33: mov rbp, rsp
    rbp = v2770;

    // 0x142b59f3d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142b59f48: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b59f51: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142b59f69: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x142b59f75: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x142b59fc4: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142b59fd1: mov r13, qword ptr [r12 + 0x88]
    r13 = v2058;

    // 0x142b59fdd: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x142b59fe9: mov rbx, qword ptr [r12 + 0xe8]
    rbx = v2051;

    // 0x142b59ff8: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x142b5a007: mov rdi, qword ptr [r12 + 0xf8]
    rdi = v2053;

    // 0x142b5a00f: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x142b5a017: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x142b5a023: mov rcx, qword ptr [r12 + 0x150]
    rcx = v2403;

    // 0x142b5a02f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142b5a03e: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x142b5a12b: mov rax, qword ptr [rbp - 0x38]
    rax = v3002;

    // 0x142b5a154: mov rax, qword ptr [rbp - 0x40]
    rax = v3015;

    // 0x142b5a1cf: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2959;

    // 0x142b5a1ff: mov r12, rax
    r12 = v3509;

    // 0x142b5a202: xor r12, r15
    r12 = v3511;

    // 0x142b5a209: mov rcx, r12
    rcx = v3533;

    // 0x142b5a210: mov rsi, r12
    rsi = v3533;

    // 0x142b5a227: mov rdi, rax
    rdi = v3509;

    // 0x142b5a22a: xor rdi, r13
    rdi = v3569;

    // 0x142b5a231: mov rcx, rdi
    rcx = v3580;

    // 0x142b5a238: mov r12, rdi
    r12 = v3580;

    // 0x142b5a25a: mov r15, rax
    r15 = v3509;

    // 0x142b5a25d: mov rdi, rax
    rdi = v3509;

    // 0x142b5a264: xor r15, r9
    r15 = v3631;

    // 0x142b5a26b: mov rcx, r15
    rcx = v3655;

    // 0x142b5a272: mov r13, r15
    r13 = v3655;

    // 0x142b5a2b3: or rax, rcx
    rax = v3686;

    // 0x142b5a2cb: xor rdi, rdx
    rdi = v3777;

    // 0x142b5a2d2: mov rcx, rdi
    rcx = v3786;

    // 0x142b5a2d9: mov r13, rdi
    r13 = v3786;

    // 0x142b5a2e3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3041;

    // 0x142b5a2f2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2805;

    // 0x142b5a323: imul r8, rcx
    r8 = v3501;

    // 0x142b5a327: mov r12, rcx
    r12 = v3885;

    // 0x142b5a33c: mov rcx, rax
    rcx = v3817;

    // 0x142b5a349: mov rdi, rcx
    rdi = v3921;

    // 0x142b5a35c: mov r13, qword ptr [rbp - 0x58]
    r13 = v2844;

    // 0x142b5a360: mov r14, r13
    r14 = v3948;

    // 0x142b5a373: add r8, rdi
    r8 = v3976;

    // 0x142b5a376: sub r15, rdi
    r15 = v3968;

    // 0x142b5a386: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2890;

    // 0x142b5a3a3: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3472;

    // 0x142b5a3b7: imul r8, r12
    r8 = v4054;

    // 0x142b5a3bb: mov rdi, rcx
    rdi = v3921;

    // 0x142b5a3db: mov r9, rdx
    r9 = v3915;

    // 0x142b5a3e2: add r8, rdi
    r8 = v4101;

    // 0x142b5a3e5: sub r15, rdi
    r15 = v4093;

    // 0x142b5a46b: mov rax, r10
    rax = v2857;

    // 0x142b5a474: imul rdi, r12
    rdi = v4251;

    // 0x142b5a493: add rsi, rcx
    rsi = v4295;

    // 0x142b5a496: mov r9, rsi
    r9 = v4323;

    // 0x142b5a499: sub rdx, rcx
    rdx = v4311;

    // 0x142b5a4b6: mov r10, qword ptr [rbp - 0x68]
    r10 = v2959;

    // 0x142b5a4e1: add rdi, rsi
    rdi = v4398;

    // 0x142b5a4f9: mov r13, rax
    r13 = v4261;

    // 0x142b5a500: mov rdx, r10
    rdx = v4360;

    // 0x142b5a513: mov r9, qword ptr [rbp - 0x48]
    r9 = v2929;

    // 0x142b5a517: mov rdi, r9
    rdi = v4475;

    // 0x142b5a51a: xor rdi, rsi
    rdi = t1;

    // 0x142b5a51d: imul rdi, rsi
    rdi = t2;

    // 0x142b5a521: mov rcx, rdi
    rcx = v4486;

    // 0x142b5a524: shr rcx, 0x3c
    rcx = t3;

    // 0x142b5a528: mov rax, rdi
    rax = v4486;

    // 0x142b5a52b: shr rax, 0x20
    rax = t4;

    // 0x142b5a52f: shr rax, cl
    rax = t5;

    // 0x142b5a53f: mov r10, rcx
    r10 = v4517;

    // 0x142b5a542: xor rax, rdi
    rax = t6;

    // 0x142b5a545: imul rax, rsi
    rax = t7;

    // 0x142b5a553: mov r8, r9
    r8 = v4475;

    // 0x142b5a556: mov r11, r9
    r11 = v4475;

    // 0x142b5a559: xor r8, rsi
    r8 = t8;

    // 0x142b5a55c: imul r8, rsi
    r8 = t9;

    // 0x142b5a560: mov rcx, r8
    rcx = v4551;

    // 0x142b5a563: shr rcx, 0x3c
    rcx = t10;

    // 0x142b5a567: mov rdx, r8
    rdx = v4551;

    // 0x142b5a56a: shr rdx, 0x20
    rdx = t11;

    // 0x142b5a56e: shr rdx, cl
    rdx = t12;

    // 0x142b5a57b: xor r9, rdi
    r9 = t13;

    // 0x142b5a57e: imul r9, rdi
    r9 = t14;

    // 0x142b5a582: mov rcx, r9
    rcx = v4589;

    // 0x142b5a585: shr rcx, 0x3c
    rcx = t15;

    // 0x142b5a589: mov r14, r9
    r14 = v4589;

    // 0x142b5a58c: shr r14, 0x20
    r14 = t16;

    // 0x142b5a590: shr r14, cl
    r14 = t17;

    // 0x142b5a593: xor rdx, r8
    rdx = t18;

    // 0x142b5a596: imul rdx, rsi
    rdx = t19;

    // 0x142b5a59a: xor r14, r9
    r14 = t20;

    // 0x142b5a59d: imul r14, rdi
    r14 = t21;

    // 0x142b5a5a1: xor r14, rdx
    r14 = t22;

    // 0x142b5a5ae: xor r9, r14
    r9 = t23;

    // 0x142b5a5bb: mov rdi, r11
    rdi = v4542;

    // 0x142b5a5be: xor rdi, rsi
    rdi = t24;

    // 0x142b5a5c1: imul rdi, rsi
    rdi = t25;

    // 0x142b5a5c5: mov rcx, rdi
    rcx = v4667;

    // 0x142b5a5c8: shr rcx, 0x3c
    rcx = t26;

    // 0x142b5a5cc: mov r8, rdi
    r8 = v4667;

    // 0x142b5a5cf: shr r8, 0x20
    r8 = t27;

    // 0x142b5a5d3: shr r8, cl
    r8 = t28;

    // 0x142b5a5d6: xor r8, rdi
    r8 = t29;

    // 0x142b5a5d9: imul r8, rsi
    r8 = t30;

    // 0x142b5a5dd: xor r8, rdx
    r8 = t31;

    // 0x142b5a5ea: xor rcx, r8
    rcx = t32;

    // 0x142b5a5f8: xor rax, rdx
    rax = t33;

    // 0x142b5a60c: add r8, rax
    r8 = t34;

    // 0x142b5a611: or rcx, r9
    rcx = t35;

    // 0x142b5a61b: sete sil
    rsi = t36;

    // 0x142b5a629: mov r9, r11
    r9 = v4542;

    // 0x142b5a62c: xor r9, rdi
    r9 = t37;

    // 0x142b5a62f: imul r9, rdi
    r9 = t38;

    // 0x142b5a633: mov rcx, r9
    rcx = v4804;

    // 0x142b5a636: shr rcx, 0x3c
    rcx = t39;

    // 0x142b5a63a: mov r14, r9
    r14 = v4804;

    // 0x142b5a63d: shr r14, 0x20
    r14 = t40;

    // 0x142b5a641: shr r14, cl
    r14 = t41;

    // 0x142b5a644: xor r14, r9
    r14 = t42;

    // 0x142b5a647: imul r14, rdi
    r14 = t43;

    // 0x142b5a64b: xor r14, rdx
    r14 = t44;

    // 0x142b5a658: xor rax, r14
    rax = t45;

    // 0x142b5a667: sete al
    rax = t46;

    // 0x142b5a66a: and eax, esi
    rax = t47;

    // 0x142b5a67d: mov r10, qword ptr [rbp - 0x28]
    r10 = v3509;

    // 0x142b5a681: mov rsi, r10
    rsi = v4896;

    // 0x142b5a684: xor rsi, rdx
    rsi = v4894;

    // 0x142b5a68b: mov rcx, rsi
    rcx = v4907;

    // 0x142b5a692: mov rdi, rsi
    rdi = v4907;

    // 0x142b5a6a7: imul r8, rax
    r8 = t48;

    // 0x142b5a6ab: sub rdi, r8
    rdi = t49;

    // 0x142b5a6b8: add rsi, rdi
    rsi = t50;

    // 0x142b5a6bb: imul rsi, r12
    rsi = v4968;

    // 0x142b5a6bf: add rsi, r8
    rsi = t51;

    // 0x142b5a6cc: mov r9, r10
    r9 = v4896;

    // 0x142b5a6cf: xor r9, r8
    r9 = v4988;

    // 0x142b5a6d6: mov rcx, r9
    rcx = v4999;

    // 0x142b5a6dd: mov rax, r9
    rax = v4999;

    // 0x142b5a6f1: mov r14, r10
    r14 = v4896;

    // 0x142b5a6f4: xor r14, rdi
    r14 = v5028;

    // 0x142b5a6fb: mov rcx, r14
    rcx = v5039;

    // 0x142b5a702: mov rdx, r14
    rdx = v5039;

    // 0x142b5a734: mov rdi, r10
    rdi = v4896;

    // 0x142b5a737: xor rdi, rax
    rdi = v5106;

    // 0x142b5a73e: mov rcx, rdi
    rcx = v5117;

    // 0x142b5a745: mov r9, rdi
    r9 = v5117;

    // 0x142b5a766: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3915;

    // 0x142b5a779: sub r13, rsi
    r13 = t52;

    // 0x142b5a787: or rax, r8
    rax = v5099;

    // 0x142b5a797: mov r8, r10
    r8 = v4896;

    // 0x142b5a79a: mov r9, r10
    r9 = v4896;

    // 0x142b5a79d: xor r8, rdi
    r8 = v5220;

    // 0x142b5a7a4: mov rcx, r8
    rcx = v5233;

    // 0x142b5a7ab: mov r14, r8
    r14 = v5233;

    // 0x142b5a7d4: mov r8, rdi
    r8 = v5304;

    // 0x142b5a7e1: xor r9, rdi
    r9 = v5308;

    // 0x142b5a7e8: mov rcx, r9
    rcx = v5317;

    // 0x142b5a7ef: mov r10, r9
    r10 = v5317;

    // 0x142b5a814: mov rax, r10
    rax = v5377;

    // 0x142b5a817: sub rax, rsi
    rax = t53;

    // 0x142b5a81a: sub rax, r13
    rax = v5397;

    // 0x142b5a827: mov r10, r11
    r10 = v4542;

    // 0x142b5a82a: xor r10, rdx
    r10 = t54;

    // 0x142b5a82d: imul r10, rdx
    r10 = t55;

    // 0x142b5a831: mov rcx, r10
    rcx = v5424;

    // 0x142b5a834: shr rcx, 0x3c
    rcx = t56;

    // 0x142b5a838: mov rdi, r10
    rdi = v5424;

    // 0x142b5a83b: shr rdi, 0x20
    rdi = t57;

    // 0x142b5a83f: shr rdi, cl
    rdi = t58;

    // 0x142b5a84c: add r12, rax
    r12 = t59;

    // 0x142b5a84f: xor rdi, r10
    rdi = t60;

    // 0x142b5a852: imul rdi, rdx
    rdi = t61;

    // 0x142b5a860: mov r10, r11
    r10 = v4542;

    // 0x142b5a863: xor r10, rdx
    r10 = t62;

    // 0x142b5a866: imul r10, rdx
    r10 = t63;

    // 0x142b5a86a: mov rcx, r10
    rcx = v5485;

    // 0x142b5a86d: shr rcx, 0x3c
    rcx = t64;

    // 0x142b5a871: mov rax, r10
    rax = v5485;

    // 0x142b5a874: shr rax, 0x20
    rax = t65;

    // 0x142b5a878: shr rax, cl
    rax = t66;

    // 0x142b5a87b: xor rax, r10
    rax = t67;

    // 0x142b5a87e: imul rax, rdx
    rax = t68;

    // 0x142b5a882: xor rdi, rax
    rdi = t69;

    // 0x142b5a88f: xor rdx, rdi
    rdx = t70;

    // 0x142b5a89c: mov r14, r11
    r14 = v4542;

    // 0x142b5a89f: xor r14, r10
    r14 = t71;

    // 0x142b5a8a2: imul r14, r10
    r14 = t72;

    // 0x142b5a8a6: mov rcx, r14
    rcx = v5552;

    // 0x142b5a8a9: shr rcx, 0x3c
    rcx = t73;

    // 0x142b5a8ad: mov rdi, r14
    rdi = v5552;

    // 0x142b5a8b0: shr rdi, 0x20
    rdi = t74;

    // 0x142b5a8b4: shr rdi, cl
    rdi = t75;

    // 0x142b5a8b7: xor rdi, r14
    rdi = t76;

    // 0x142b5a8ba: imul rdi, r10
    rdi = t77;

    // 0x142b5a8be: xor rdi, rax
    rdi = t78;

    // 0x142b5a8cb: mov r14, r11
    r14 = v4542;

    // 0x142b5a8ce: xor r14, r10
    r14 = t79;

    // 0x142b5a8d1: imul r14, r10
    r14 = t80;

    // 0x142b5a8d5: mov rcx, r14
    rcx = v5610;

    // 0x142b5a8d8: shr rcx, 0x3c
    rcx = t81;

    // 0x142b5a8dc: mov r15, r14
    r15 = v5610;

    // 0x142b5a8df: shr r15, 0x20
    r15 = t82;

    // 0x142b5a8e3: shr r15, cl
    r15 = t83;

    // 0x142b5a8f0: xor rcx, rdi
    rcx = t84;

    // 0x142b5a8f3: or rcx, rdx
    rcx = t85;

    // 0x142b5a8f6: xor r15, r14
    r15 = t86;

    // 0x142b5a8f9: imul r15, r10
    r15 = t87;

    // 0x142b5a8fd: xor r15, rax
    r15 = t88;

    // 0x142b5a90a: xor rdx, r15
    rdx = t89;

    // 0x142b5a911: or rdx, rcx
    rdx = t90;

    // 0x142b5a919: sete cl
    rcx = t91;

    // 0x142b5a91e: mov r8, rcx
    r8 = v5697;

    // 0x142b5a92f: mov rdi, r11
    rdi = v4542;

    // 0x142b5a932: xor rdi, rdx
    rdi = t92;

    // 0x142b5a935: imul rdi, rdx
    rdi = t93;

    // 0x142b5a939: mov rcx, rdi
    rcx = v5728;

    // 0x142b5a93c: shr rcx, 0x3c
    rcx = t94;

    // 0x142b5a940: mov r10, rdi
    r10 = v5728;

    // 0x142b5a943: shr r10, 0x20
    r10 = t95;

    // 0x142b5a947: shr r10, cl
    r10 = t96;

    // 0x142b5a94a: xor r10, rdi
    r10 = t97;

    // 0x142b5a94d: imul r10, rdx
    r10 = t98;

    // 0x142b5a951: xor r10, rax
    r10 = t99;

    // 0x142b5a95b: mov rax, r10
    rax = v5768;

    // 0x142b5a95e: sub rax, rsi
    rax = t100;

    // 0x142b5a961: sub rax, r13
    rax = v5788;

    // 0x142b5a964: sub rax, r12
    rax = v5796;

    // 0x142b5a971: add rdi, rax
    rdi = t101;

    // 0x142b5a983: add rax, rsi
    rax = v4980;

    // 0x142b5a986: add rax, rdi
    rax = v5839;

    // 0x142b5a993: sub r8, rax
    r8 = t102;

    // 0x142b5a9a0: mov r11, qword ptr [rbp - 0x50]
    r11 = v2805;

    // 0x142b5a9a4: mov rax, r11
    rax = v5867;

    // 0x142b5a9a7: xor rax, rbx
    rax = t103;

    // 0x142b5a9aa: imul rax, rbx
    rax = t104;

    // 0x142b5a9ae: mov rcx, rax
    rcx = v5878;

    // 0x142b5a9b1: shr rcx, 0x3c
    rcx = t105;

    // 0x142b5a9b5: mov r14, rax
    r14 = v5878;

    // 0x142b5a9b8: shr r14, 0x20
    r14 = t106;

    // 0x142b5a9bc: shr r14, cl
    r14 = t107;

    // 0x142b5a9bf: xor r14, rax
    r14 = t108;

    // 0x142b5a9cc: mov r15, r11
    r15 = v5867;

    // 0x142b5a9cf: xor r15, r10
    r15 = t109;

    // 0x142b5a9d2: imul r15, r10
    r15 = t110;

    // 0x142b5a9d6: mov rcx, r15
    rcx = v5925;

    // 0x142b5a9d9: shr rcx, 0x3c
    rcx = t111;

    // 0x142b5a9dd: mov rax, r15
    rax = v5925;

    // 0x142b5a9e0: shr rax, 0x20
    rax = t112;

    // 0x142b5a9e4: shr rax, cl
    rax = t113;

    // 0x142b5a9e7: imul r14, rbx
    r14 = t114;

    // 0x142b5a9eb: xor rax, r15
    rax = t115;

    // 0x142b5a9ee: imul rax, r10
    rax = t116;

    // 0x142b5a9f2: xor r14, rax
    r14 = t117;

    // 0x142b5a9ff: mov rbx, r11
    rbx = v5867;

    // 0x142b5aa02: xor rbx, r10
    rbx = t118;

    // 0x142b5aa05: imul rbx, r10
    rbx = t119;

    // 0x142b5aa09: mov rcx, rbx
    rcx = v5987;

    // 0x142b5aa0c: shr rcx, 0x3c
    rcx = t120;

    // 0x142b5aa10: mov r15, rbx
    r15 = v5987;

    // 0x142b5aa13: shr r15, 0x20
    r15 = t121;

    // 0x142b5aa17: shr r15, cl
    r15 = t122;

    // 0x142b5aa24: xor rcx, r14
    rcx = t123;

    // 0x142b5aa27: xor r15, rbx
    r15 = t124;

    // 0x142b5aa2a: imul r15, r10
    r15 = t125;

    // 0x142b5aa2e: xor r15, rax
    r15 = t126;

    // 0x142b5aa3b: xor rbx, r15
    rbx = t127;

    // 0x142b5aa3e: or rbx, rcx
    rbx = t128;

    // 0x142b5aa4b: mov r14, r11
    r14 = v5867;

    // 0x142b5aa4e: xor r14, r10
    r14 = t129;

    // 0x142b5aa51: imul r14, r10
    r14 = t130;

    // 0x142b5aa55: mov rcx, r14
    rcx = v6070;

    // 0x142b5aa58: shr rcx, 0x3c
    rcx = t131;

    // 0x142b5aa5c: mov r15, r14
    r15 = v6070;

    // 0x142b5aa5f: shr r15, 0x20
    r15 = t132;

    // 0x142b5aa63: shr r15, cl
    r15 = t133;

    // 0x142b5aa66: xor r15, r14
    r15 = t134;

    // 0x142b5aa69: imul r15, r10
    r15 = t135;

    // 0x142b5aa6d: xor r15, rax
    r15 = t136;

    // 0x142b5aa7a: xor rcx, r15
    rcx = t137;

    // 0x142b5aa7d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2890;

    // 0x142b5aa84: mov r15, qword ptr [rbp - 0x78]
    r15 = v4261;

    // 0x142b5aa9a: or rcx, rbx
    rcx = t138;

    // 0x142b5aa9d: sete r9b
    r9 = t139;

    // 0x142b5aaab: mov rbx, r11
    rbx = v5867;

    // 0x142b5aaae: xor rbx, r10
    rbx = t140;

    // 0x142b5aab1: imul rbx, r10
    rbx = t141;

    // 0x142b5aab5: mov rcx, rbx
    rcx = v6183;

    // 0x142b5aab8: shr rcx, 0x3c
    rcx = t142;

    // 0x142b5aabc: mov r14, rbx
    r14 = v6183;

    // 0x142b5aabf: shr r14, 0x20
    r14 = t143;

    // 0x142b5aac3: shr r14, cl
    r14 = t144;

    // 0x142b5aac9: xor r14, rbx
    r14 = t145;

    // 0x142b5aacc: imul r14, r10
    r14 = t146;

    // 0x142b5aad0: xor r14, rax
    r14 = t147;

    // 0x142b5aad3: sub r14, rsi
    r14 = t148;

    // 0x142b5aad6: sub r14, r13
    r14 = v6237;

    // 0x142b5aad9: sub r14, r12
    r14 = v6245;

    // 0x142b5aadc: sub r14, rdi
    r14 = v6253;

    // 0x142b5aadf: sub r14, r8
    r14 = v6261;

    // 0x142b5aaec: add rax, r14
    rax = t149;

    // 0x142b5aaef: add rsi, qword ptr [rbp - 0x98]
    rsi = t150;

    // 0x142b5aaf6: add rsi, qword ptr [rbp - 0xa8]
    rsi = v6287;

    // 0x142b5aafd: add rsi, rdi
    rsi = v6295;

    // 0x142b5ab00: add rsi, r8
    rsi = v6303;

    // 0x142b5ab0d: add rcx, rsi
    rcx = t151;

    // 0x142b5ab14: add rcx, rax
    rcx = v6321;

    // 0x142b5ab1e: mov r14, r15
    r14 = v6130;

    // 0x142b5ab27: mov r10, qword ptr [rbp - 0x38]
    r10 = v4020;

    // 0x142b5ab2b: mov rdx, r10
    rdx = v6371;

    // 0x142b5ab31: sub r11, rdx
    r11 = v5867;

    // 0x142b5ab34: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5697;

    // 0x142b5ab38: or rcx, qword ptr [rbp - 0x30]
    rcx = v5194;

    // 0x142b5ab3c: mov rax, rcx
    rax = v6392;

    // 0x142b5ab3f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5348;

    // 0x142b5ab43: or rax, rbx
    rax = v6401;

    // 0x142b5ab48: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4853;

    // 0x142b5ab4f: or rdi, qword ptr [rbp - 0xc0]
    rdi = t152;

    // 0x142b5ab56: setne sil
    rsi = t153;

    // 0x142b5ab5d: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3863;

    // 0x142b5ab64: or rdi, qword ptr [rbp - 0xf8]
    rdi = v3757;

    // 0x142b5ab6f: mov r8, qword ptr [rbp - 0xc8]
    r8 = v4723;

    // 0x142b5ab76: mov rdi, qword ptr [r8 + rdi]
    rdi = v4207;

    // 0x142b5ab81: or rax, r15
    rax = v6452;

    // 0x142b5ab84: mov rsi, r11
    rsi = v6382;

    // 0x142b5ab8b: sub rdi, rdx
    rdi = v6448;

    // 0x142b5ab8e: add rdx, rax
    rdx = v6468;

    // 0x142b5ab91: sub rdi, rax
    rdi = v6472;

    // 0x142b5ab94: sub rsi, rax
    rsi = v6466;

    // 0x142b5ab97: mov rax, rsi
    rax = v6496;

    // 0x142b5ab9a: mov rsi, qword ptr [rbp - 0x20]
    rsi = v6139;

    // 0x142b5aba2: add rdx, rdi
    rdx = v6508;

    // 0x142b5aba5: sub rax, rdi
    rax = v6504;

    // 0x142b5abac: add rax, rdx
    rax = v6512;

    // 0x142b5abb3: mov rax, rsi
    rax = v6506;

    // 0x142b5abb6: or rax, r9
    rax = v6212;

    // 0x142b5abc0: or rax, rcx
    rax = v6392;

    // 0x142b5abc3: or r15, rbx
    r15 = v6401;

    // 0x142b5abc6: or r15, rax
    r15 = v6571;

    // 0x142b5abd9: or r12, r9
    r12 = v6605;

    // 0x142b5abdc: mov rax, qword ptr [rbp - 0x60]
    rax = v2946;

    // 0x142b5abe0: mov rsi, qword ptr [rbp - 0x118]
    rsi = v2818;

    // 0x142b5abe7: sub rax, rsi
    rax = t154;

    // 0x142b5abea: imul rax, r12
    rax = v6623;

    // 0x142b5abee: add rax, rsi
    rax = t155;

    // 0x142b5abf5: mov rax, qword ptr [rbp - 0x108]
    rax = v2831;

    // 0x142b5abfc: sub rsi, rax
    rsi = t156;

    // 0x142b5ac03: add rsi, rax
    rsi = v6654;

    // 0x142b5ac10: mov rdx, qword ptr [rbp - 0x58]
    rdx = v2844;

    // 0x142b5ac40: imul rcx, r12
    rcx = v6686;

    // 0x142b5ac47: mov rax, qword ptr [rbp - 0x48]
    rax = v2929;

    // 0x142b5ac4b: mov rcx, qword ptr [rbp - 0x40]
    rcx = v4156;

    // 0x142b5ac4f: sub rax, rcx
    rax = v6722;

    // 0x142b5ac52: imul rax, r12
    rax = v6726;

    // 0x142b5ac56: add rax, rcx
    rax = v6734;

    // 0x142b5ac63: mov rax, r10
    rax = v6371;

    // 0x142b5ac6b: mov r13, r10
    r13 = v6371;

    // 0x142b5ac76: mov rdi, r10
    rdi = v6371;

    // 0x142b5aca7: or r9, rcx
    r9 = v6838;

    // 0x142b5acad: mov rdx, rdi
    rdx = v6781;

    // 0x142b5acde: mov rbx, qword ptr [rbp - 0x80]
    rbx = v2673;

    // 0x142b5ace2: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6333;

    // 0x142b5ace9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6532;

    // 0x142b5acf5: mov rcx, qword ptr [rbp - 0x48]
    rcx = v6738;

    // 0x142b5acfd: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6635;

    // 0x142b5ad0f: seta cl
    rcx = t157;

    // 0x142b5ad33: or rcx, rax
    rcx = v7085;

    // 0x142b5ad36: mov rax, qword ptr [rbp - 0x110]
    rax = v2972;

    // 0x142b5ad3d: sub rax, rcx
    rax = v7099;

    // 0x142b5ad44: add rax, rcx
    rax = v7092;

    // 0x142b5ad73: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2985;

    // 0x142b5ad7a: mov r8, rdx
    r8 = v7153;

    // 0x142b5ad81: add rdi, r8
    rdi = v7143;

    // 0x142b5ad8e: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4876;

    // 0x142b5ad95: imul r11, rbx
    r11 = t158;

    // 0x142b5ada3: add r10, r11
    r10 = t159;

    // 0x142b5ada6: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v3896;

    // 0x142b5adad: imul r10, rcx
    r10 = v7179;

    // 0x142b5adb1: or rcx, rbx
    rcx = t160;

    // 0x142b5adb4: imul rcx, rdi
    rcx = t161;

    // 0x142b5adcd: mov rdi, rdx
    rdi = v7153;

    // 0x142b5adde: add rax, rcx
    rax = v7200;

    // 0x142b5ade1: sub rsi, rcx
    rsi = t162;

    // 0x142b5ade4: mov rdi, rsi
    rdi = v7237;

    // 0x142b5ade7: mov r14, qword ptr [rbp - 0x30]
    r14 = v5194;

    // 0x142b5adef: add rcx, rdi
    rcx = v7200;

    // 0x142b5adf2: sub rdx, rcx
    rdx = t163;

    // 0x142b5adf5: mov r13, qword ptr [rbp - 0x18]
    r13 = v5348;

    // 0x142b5adfd: add rdi, rdx
    rdi = v7271;

    // 0x142b5ae00: add rax, rdi
    rax = v7229;

    // 0x142b5ae03: sub rsi, rdi
    rsi = v7237;

    // 0x142b5ae15: sub rdi, rcx
    rdi = t164;

    // 0x142b5ae18: add rdi, r8
    rdi = v7305;

    // 0x142b5ae1b: sub rdi, rdx
    rdi = v7313;

    // 0x142b5ae1e: mov rcx, rsi
    rcx = v7291;

    // 0x142b5ae21: mov r8, qword ptr [rbp - 0x28]
    r8 = v5697;

    // 0x142b5ae29: sub rdi, rcx
    rdi = v7321;

    // 0x142b5ae36: add rdx, rdi
    rdx = t165;

    // 0x142b5ae39: add rax, rcx
    rax = v7283;

    // 0x142b5ae3c: sub rsi, rcx
    rsi = v7291;

    // 0x142b5ae3f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6139;

    // 0x142b5ae47: add rax, rdx
    rax = v7355;

    // 0x142b5ae4a: sub rsi, rdx
    rsi = v7363;

    // 0x142b5ae4d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v6212;

    // 0x142b5ae58: add rsi, rax
    rsi = v7377;

    // 0x142b5ae5b: mov rcx, qword ptr [rbp - 0x80]
    rcx = v2673;

    // 0x142b5ae66: mov rax, qword ptr [rbp - 0x120]
    rax = v3028;

    // 0x142b5ae6d: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4020;

    // 0x142b5ae71: sub rax, rdx
    rax = v7420;

    // 0x142b5ae74: imul rax, r12
    rax = v7424;

    // 0x142b5ae78: add rax, rdx
    rax = v7432;

    // 0x142b5ae82: mov rax, qword ptr [rbp - 0x90]
    rax = v3041;

    // 0x142b5ae89: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4156;

    // 0x142b5ae8d: sub rax, rdx
    rax = v7455;

    // 0x142b5ae94: add rax, rdx
    rax = v7457;

    // 0x142b5ae9e: mov r12, rcx
    r12 = v7407;

    // 0x142b5aeab: add rax, qword ptr [rbp - 0x100]
    rax = t166;

    // 0x142b5aeb2: imul rax, rbx
    rax = t167;

    // 0x142b5aec0: sub rcx, rax
    rcx = t168;

    // 0x142b5aec7: add rcx, rax
    rcx = v7502;

    // 0x142b5aeca: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v5377;

    // 0x142b5aed1: sub rdx, rcx
    rdx = t169;

    // 0x142b5aede: add rax, rdx
    rax = t170;

    // 0x142b5aee5: add rax, rcx
    rax = v7520;

    // 0x142b5aee8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v5768;

    // 0x142b5aeef: sub rdx, rax
    rdx = t171;

    // 0x142b5aefc: add rcx, rdx
    rcx = t172;

    // 0x142b5af03: add rcx, rax
    rcx = v7552;

    // 0x142b5af10: sub rax, rcx
    rax = t173;

    // 0x142b5af13: add rcx, qword ptr [rbp - 0x98]
    rcx = t174;

    // 0x142b5af24: add rdx, rcx
    rdx = t175;

    // 0x142b5af2b: mov r15, rdi
    r15 = v7371;

    // 0x142b5af2e: add rdx, rax
    rdx = v7612;

    // 0x142b5af43: imul rax, rbx
    rax = t176;

    // 0x142b5af47: sub r11, r10
    r11 = t177;

    // 0x142b5af54: lea rsi, [r11 + rcx]
    rsi = t178;

    // 0x142b5af5c: sub r11, rsi
    r11 = v7651;

    // 0x142b5af69: lea rdi, [r11 + rdx]
    rdi = t179;

    // 0x142b5af71: sub r11, rdi
    r11 = v7667;

    // 0x142b5af74: add rcx, r11
    rcx = t180;

    // 0x142b5af7b: sub r11, rcx
    r11 = v7683;

    // 0x142b5af7e: add rdx, r11
    rdx = t181;

    // 0x142b5af85: sub r11, rdx
    r11 = v7703;

    // 0x142b5af92: add r8, r11
    r8 = t182;

    // 0x142b5af99: add rax, qword ptr [rbp - 0x68]
    rax = t183;

    // 0x142b5af9d: add rax, r10
    rax = t184;

    // 0x142b5afa0: add rax, rsi
    rax = v7753;

    // 0x142b5afa3: add rax, rdi
    rax = v7761;

    // 0x142b5afa6: add rax, rcx
    rax = v7769;

    // 0x142b5afa9: add rax, rdx
    rax = v7777;

    // 0x142b5afac: add rax, r8
    rax = v7785;

    // 0x142b5afb9: add rcx, rax
    rcx = t185;

    // 0x142b5afbc: add rcx, qword ptr [rbp - 0x10]
    rcx = t186;

    // 0x142b5afc7: pop rbp
    rbp = v2057;

    // 0x1403d4dc7: mov rsp, r12
    rsp = v7490;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6972;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6668;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6996;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7009;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7113;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7399;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7436;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7471;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7851;

    // 0x14014ff7b: mov rax, rcx
    rax = v7845;

    // 0x14014ff88: mov r10, rsi
    r10 = v7979;

    // 0x14014ff8b: imul r10, r8
    r10 = 0x5b8c3fb556333400;

    // 0x14014ff8f: mov rbx, r10
    rbx = v7987;

    // 0x14014ff96: mov rcx, r10
    rcx = v7987;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7901;

    // 0x14014ffaa: xor rbx, rsi
    rbx = 0x31d37f35acaf3399;

    // 0x14014ffb1: or rax, r9
    rax = v7875;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffeb: xor rcx, rdx
    rcx = 0x4fac64a9e4cd8f1c;

    // 0x140150003: sub r9, rdx
    r9 = 0x108bda169a4bade0;

    // 0x140150006: mov rdx, rax
    rdx = v8043;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t187;
    *(uint8_t*)0x7fff001fee4e = t188;
    *(uint8_t*)0x7fff001fee4d = t189;
    *(uint8_t*)0x7fff001fee4c = t190;
    *(uint8_t*)0x7fff001fee4b = t191;
    *(uint8_t*)0x7fff001fee4a = t192;
    *(uint8_t*)0x7fff001fee49 = t193;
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
    *(uint8_t*)0x7fff001fee77 = t194;
    *(uint8_t*)0x7fff001fee76 = t195;
    *(uint8_t*)0x7fff001fee75 = t196;
    *(uint8_t*)0x7fff001fee74 = t197;
    *(uint8_t*)0x7fff001fee73 = t198;
    *(uint8_t*)0x7fff001fee72 = t199;
    *(uint8_t*)0x7fff001fee71 = t200;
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
    *(uint8_t*)0x7fff001fee97 = t201;
    *(uint8_t*)0x7fff001fee96 = t202;
    *(uint8_t*)0x7fff001fee95 = t203;
    *(uint8_t*)0x7fff001fee94 = t204;
    *(uint8_t*)0x7fff001fee93 = t205;
    *(uint8_t*)0x7fff001fee92 = t206;
    *(uint8_t*)0x7fff001fee91 = t207;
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
    *(uint8_t*)0x7fff001feecf = t208;
    *(uint8_t*)0x7fff001feece = t209;
    *(uint8_t*)0x7fff001feecd = t210;
    *(uint8_t*)0x7fff001feecc = t211;
    *(uint8_t*)0x7fff001feecb = t212;
    *(uint8_t*)0x7fff001feeca = t213;
    *(uint8_t*)0x7fff001feec9 = t214;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t215;
    *(uint8_t*)0x7fff001fee26 = t216;
    *(uint8_t*)0x7fff001fee25 = t217;
    *(uint8_t*)0x7fff001fee24 = t218;
    *(uint8_t*)0x7fff001fee23 = t219;
    *(uint8_t*)0x7fff001fee22 = t220;
    *(uint8_t*)0x7fff001fee21 = t221;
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
    *(uint8_t*)0x7fff001fef2f = t222;
    *(uint8_t*)0x7fff001fef2e = t223;
    *(uint8_t*)0x7fff001fef2d = t224;
    *(uint8_t*)0x7fff001fef2c = t225;
    *(uint8_t*)0x7fff001fef2b = t226;
    *(uint8_t*)0x7fff001fef2a = t227;
    *(uint8_t*)0x7fff001fef29 = t228;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t229;
    *(uint8_t*)0x7fff001fef3e = t230;
    *(uint8_t*)0x7fff001fef3d = t231;
    *(uint8_t*)0x7fff001fef3c = t232;
    *(uint8_t*)0x7fff001fef3b = t233;
    *(uint8_t*)0x7fff001fef3a = t234;
    *(uint8_t*)0x7fff001fef39 = t235;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t236;
    *(uint8_t*)0x7fff001fef46 = t237;
    *(uint8_t*)0x7fff001fef45 = t238;
    *(uint8_t*)0x7fff001fef44 = t239;
    *(uint8_t*)0x7fff001fef43 = t240;
    *(uint8_t*)0x7fff001fef42 = t241;
    *(uint8_t*)0x7fff001fef41 = t242;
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
    *(uint8_t*)0x7fff001fef67 = t243;
    *(uint8_t*)0x7fff001fef66 = t244;
    *(uint8_t*)0x7fff001fef65 = t245;
    *(uint8_t*)0x7fff001fef64 = t246;
    *(uint8_t*)0x7fff001fef63 = t247;
    *(uint8_t*)0x7fff001fef62 = t248;
    *(uint8_t*)0x7fff001fef61 = t249;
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
    *(uint8_t*)0x7fff001fef97 = t250;
    *(uint8_t*)0x7fff001fef96 = t251;
    *(uint8_t*)0x7fff001fef95 = t252;
    *(uint8_t*)0x7fff001fef94 = t253;
    *(uint8_t*)0x7fff001fef93 = t254;
    *(uint8_t*)0x7fff001fef92 = t255;
    *(uint8_t*)0x7fff001fef91 = t256;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t257;
    *(uint8_t*)0x7fff001fef9e = t258;
    *(uint8_t*)0x7fff001fef9d = t259;
    *(uint8_t*)0x7fff001fef9c = t260;
    *(uint8_t*)0x7fff001fef9b = t261;
    *(uint8_t*)0x7fff001fef9a = t262;
    *(uint8_t*)0x7fff001fef99 = t263;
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
    *(uint8_t*)0x7fff001fefb7 = t264;
    *(uint8_t*)0x7fff001fefb6 = t265;
    *(uint8_t*)0x7fff001fefb5 = t266;
    *(uint8_t*)0x7fff001fefb4 = t267;
    *(uint8_t*)0x7fff001fefb3 = t268;
    *(uint8_t*)0x7fff001fefb2 = t269;
    *(uint8_t*)0x7fff001fefb1 = t270;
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

    // 0x140409d8d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1424b6589: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1424b659a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142b59f32: push rbp
    *(uint8_t*)0x7fff001fee37 = t243;
    *(uint8_t*)0x7fff001fee36 = t244;
    *(uint8_t*)0x7fff001fee35 = t245;
    *(uint8_t*)0x7fff001fee34 = t246;
    *(uint8_t*)0x7fff001fee33 = t247;
    *(uint8_t*)0x7fff001fee32 = t248;
    *(uint8_t*)0x7fff001fee31 = t249;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142b59f41: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xbe;
    *(uint8_t*)0x7fff001fed9e = 0xf3;
    *(uint8_t*)0x7fff001fed9d = 0xbe;
    *(uint8_t*)0x7fff001fed9c = 0xdf;
    *(uint8_t*)0x7fff001fed9b = 0xc6;
    *(uint8_t*)0x7fff001fed9a = 0x61;
    *(uint8_t*)0x7fff001fed99 = 0x56;
    *(uint64_t*)0x7fff001fed98 = v2792;

    // 0x142b59f4d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t271;
    *(uint8_t*)0x7fff001fede6 = t272;
    *(uint8_t*)0x7fff001fede5 = t273;
    *(uint8_t*)0x7fff001fede4 = t274;
    *(uint8_t*)0x7fff001fede3 = t275;
    *(uint8_t*)0x7fff001fede2 = t276;
    *(uint8_t*)0x7fff001fede1 = t277;
    *(uint64_t*)0x7fff001fede0 = v2805;

    // 0x142b59f56: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t278;
    *(uint8_t*)0x7fff001fed1e = t279;
    *(uint8_t*)0x7fff001fed1d = t280;
    *(uint8_t*)0x7fff001fed1c = t281;
    *(uint8_t*)0x7fff001fed1b = t282;
    *(uint8_t*)0x7fff001fed1a = t283;
    *(uint8_t*)0x7fff001fed19 = t284;
    *(uint64_t*)0x7fff001fed18 = v2818;

    // 0x142b59f62: mov qword ptr [rbp - 0x108], r14
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v2831;

    // 0x142b59f71: mov qword ptr [rbp - 0x58], r11
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xf0;
    *(uint64_t*)0x7fff001fedd8 = v2844;

    // 0x142b59f87: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8895d81a71dffd39;

    // 0x142b59f8a: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142b59f9a: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8895d81a71dffd3a;

    // 0x142b59fc9: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t285;
    *(uint8_t*)0x7fff001fedee = t286;
    *(uint8_t*)0x7fff001feded = t287;
    *(uint8_t*)0x7fff001fedec = t288;
    *(uint8_t*)0x7fff001fedeb = t289;
    *(uint8_t*)0x7fff001fedea = t290;
    *(uint8_t*)0x7fff001fede9 = t291;
    *(uint64_t*)0x7fff001fede8 = v2929;

    // 0x142b59fd9: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = t292;
    *(uint8_t*)0x7fff001fedd6 = t293;
    *(uint8_t*)0x7fff001fedd5 = t294;
    *(uint8_t*)0x7fff001fedd4 = t295;
    *(uint8_t*)0x7fff001fedd3 = t296;
    *(uint8_t*)0x7fff001fedd2 = t297;
    *(uint8_t*)0x7fff001fedd1 = t298;
    *(uint64_t*)0x7fff001fedd0 = v2946;

    // 0x142b59fe5: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v2959;

    // 0x142b59ff1: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t299;
    *(uint8_t*)0x7fff001fed26 = t300;
    *(uint8_t*)0x7fff001fed25 = t301;
    *(uint8_t*)0x7fff001fed24 = t302;
    *(uint8_t*)0x7fff001fed23 = t303;
    *(uint8_t*)0x7fff001fed22 = t304;
    *(uint8_t*)0x7fff001fed21 = t305;
    *(uint64_t*)0x7fff001fed20 = v2972;

    // 0x142b5a000: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v2985;

    // 0x142b5a01f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t306;
    *(uint8_t*)0x7fff001fedfe = t307;
    *(uint8_t*)0x7fff001fedfd = t308;
    *(uint8_t*)0x7fff001fedfc = t309;
    *(uint8_t*)0x7fff001fedfb = t310;
    *(uint8_t*)0x7fff001fedfa = t311;
    *(uint8_t*)0x7fff001fedf9 = t312;
    *(uint64_t*)0x7fff001fedf8 = v3002;

    // 0x142b5a02b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t313;
    *(uint8_t*)0x7fff001fedf6 = t314;
    *(uint8_t*)0x7fff001fedf5 = t315;
    *(uint8_t*)0x7fff001fedf4 = t316;
    *(uint8_t*)0x7fff001fedf3 = t317;
    *(uint8_t*)0x7fff001fedf2 = t318;
    *(uint8_t*)0x7fff001fedf1 = t319;
    *(uint64_t*)0x7fff001fedf0 = v3015;

    // 0x142b5a037: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t320;
    *(uint8_t*)0x7fff001fed16 = t321;
    *(uint8_t*)0x7fff001fed15 = t322;
    *(uint8_t*)0x7fff001fed14 = t323;
    *(uint8_t*)0x7fff001fed13 = t324;
    *(uint8_t*)0x7fff001fed12 = t325;
    *(uint8_t*)0x7fff001fed11 = t326;
    *(uint64_t*)0x7fff001fed10 = v3028;

    // 0x142b5a046: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = t327;
    *(uint8_t*)0x7fff001feda6 = t328;
    *(uint8_t*)0x7fff001feda5 = t329;
    *(uint8_t*)0x7fff001feda4 = t330;
    *(uint8_t*)0x7fff001feda3 = t331;
    *(uint8_t*)0x7fff001feda2 = t332;
    *(uint8_t*)0x7fff001feda1 = t333;
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x142b5a04d: mov qword ptr [rsi + r15], r8
    *(uint8_t*)0x7fff001fedc7 = t334;
    *(uint8_t*)0x7fff001fedc6 = t335;
    *(uint8_t*)0x7fff001fedc5 = t336;
    *(uint8_t*)0x7fff001fedc4 = t337;
    *(uint8_t*)0x7fff001fedc3 = t338;
    *(uint8_t*)0x7fff001fedc2 = t339;
    *(uint8_t*)0x7fff001fedc1 = t340;
    *(uint64_t*)0x7fff001fedc0 = v3000;

    // 0x142b5a072: mov qword ptr [r8 + r15], rax
    *(uint8_t*)0x7fff001fedc7 = t285;
    *(uint8_t*)0x7fff001fedc6 = t286;
    *(uint8_t*)0x7fff001fedc5 = t287;
    *(uint8_t*)0x7fff001fedc4 = t288;
    *(uint8_t*)0x7fff001fedc3 = t289;
    *(uint8_t*)0x7fff001fedc2 = t290;
    *(uint8_t*)0x7fff001fedc1 = t291;
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x142b5a097: mov qword ptr [r8 + r15], rdi
    *(uint8_t*)0x7fff001fedc7 = t341;
    *(uint8_t*)0x7fff001fedc6 = t342;
    *(uint8_t*)0x7fff001fedc5 = t343;
    *(uint8_t*)0x7fff001fedc4 = t344;
    *(uint8_t*)0x7fff001fedc3 = t345;
    *(uint8_t*)0x7fff001fedc2 = t346;
    *(uint8_t*)0x7fff001fedc1 = t347;
    *(uint64_t*)0x7fff001fedc0 = v2998;

    // 0x142b5a0bc: mov qword ptr [rdi + r15], r14
    *(uint64_t*)0x7fff001fedc0 = v2831;

    // 0x142b5a0e1: mov qword ptr [rdi + r15], r13
    *(uint8_t*)0x7fff001fedc7 = t292;
    *(uint8_t*)0x7fff001fedc6 = t293;
    *(uint8_t*)0x7fff001fedc5 = t294;
    *(uint8_t*)0x7fff001fedc4 = t295;
    *(uint8_t*)0x7fff001fedc3 = t296;
    *(uint8_t*)0x7fff001fedc2 = t297;
    *(uint8_t*)0x7fff001fedc1 = t298;
    *(uint64_t*)0x7fff001fedc0 = v2946;

    // 0x142b5a106: mov qword ptr [rdi + r15], rcx
    *(uint8_t*)0x7fff001fedc7 = t320;
    *(uint8_t*)0x7fff001fedc6 = t321;
    *(uint8_t*)0x7fff001fedc5 = t322;
    *(uint8_t*)0x7fff001fedc4 = t323;
    *(uint8_t*)0x7fff001fedc3 = t324;
    *(uint8_t*)0x7fff001fedc2 = t325;
    *(uint8_t*)0x7fff001fedc1 = t326;
    *(uint64_t*)0x7fff001fedc0 = v3028;

    // 0x142b5a12f: mov qword ptr [rdi + r15], rax
    *(uint8_t*)0x7fff001fedc7 = t348;
    *(uint8_t*)0x7fff001fedc6 = t349;
    *(uint8_t*)0x7fff001fedc5 = t350;
    *(uint8_t*)0x7fff001fedc4 = t351;
    *(uint8_t*)0x7fff001fedc3 = t352;
    *(uint8_t*)0x7fff001fedc2 = t353;
    *(uint8_t*)0x7fff001fedc1 = t354;
    *(uint64_t*)0x7fff001fedc0 = v3306;

    // 0x142b5a158: mov qword ptr [rsi + r15], rax
    *(uint8_t*)0x7fff001fedc7 = t355;
    *(uint8_t*)0x7fff001fedc6 = t356;
    *(uint8_t*)0x7fff001fedc5 = t357;
    *(uint8_t*)0x7fff001fedc4 = t358;
    *(uint8_t*)0x7fff001fedc3 = t359;
    *(uint8_t*)0x7fff001fedc2 = t360;
    *(uint8_t*)0x7fff001fedc1 = t361;
    *(uint64_t*)0x7fff001fedc0 = v3350;

    // 0x142b5a17d: mov qword ptr [rcx + r15], rbx
    *(uint8_t*)0x7fff001fedc7 = t299;
    *(uint8_t*)0x7fff001fedc6 = t300;
    *(uint8_t*)0x7fff001fedc5 = t301;
    *(uint8_t*)0x7fff001fedc4 = t302;
    *(uint8_t*)0x7fff001fedc3 = t303;
    *(uint8_t*)0x7fff001fedc2 = t304;
    *(uint8_t*)0x7fff001fedc1 = t305;
    *(uint64_t*)0x7fff001fedc0 = v2972;

    // 0x142b5a1d6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3472;

    // 0x142b5a1fb: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x142b5a260: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3509;

    // 0x142b5a293: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3609;

    // 0x142b5a2a4: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2890;

    // 0x142b5a2b6: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v3757;

    // 0x142b5a2ee: mov qword ptr [rbx + rax], rcx
    *(uint8_t*)0x7fff001fedc7 = t362;
    *(uint8_t*)0x7fff001fedc6 = t363;
    *(uint8_t*)0x7fff001fedc5 = t364;
    *(uint8_t*)0x7fff001fedc4 = t365;
    *(uint8_t*)0x7fff001fedc3 = t366;
    *(uint8_t*)0x7fff001fedc2 = t367;
    *(uint8_t*)0x7fff001fedc1 = t368;
    *(uint64_t*)0x7fff001fedc0 = v3815;

    // 0x142b5a2f6: mov qword ptr [r14 + rax], rcx
    *(uint8_t*)0x7fff001fedc7 = t369;
    *(uint8_t*)0x7fff001fedc6 = t370;
    *(uint8_t*)0x7fff001fedc5 = t371;
    *(uint8_t*)0x7fff001fedc4 = t372;
    *(uint8_t*)0x7fff001fedc3 = t373;
    *(uint8_t*)0x7fff001fedc2 = t374;
    *(uint8_t*)0x7fff001fedc1 = t375;
    *(uint64_t*)0x7fff001fedc0 = v3830;

    // 0x142b5a311: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3863;

    // 0x142b5a336: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdc79af0e46d6e5e0;

    // 0x142b5a392: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v4020;

    // 0x142b5a3de: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3915;

    // 0x142b5a3fd: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v4156;

    // 0x142b5a440: mov qword ptr [rdi + r11], r15
    *(uint8_t*)0x7fff001fedc7 = 0x95;
    *(uint8_t*)0x7fff001fedc6 = 0x1a;
    *(uint8_t*)0x7fff001fedc5 = 0x23;
    *(uint8_t*)0x7fff001fedc4 = 0xda;
    *(uint8_t*)0x7fff001fedc3 = 0xce;
    *(uint8_t*)0x7fff001fedc2 = 0xb5;
    *(uint8_t*)0x7fff001fedc1 = 0x5e;
    *(uint64_t*)0x7fff001fedc0 = v4207;

    // 0x142b5a478: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v3896;

    // 0x142b5a4e8: mov qword ptr [rcx + r9], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4410;

    // 0x142b5a4fc: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x67;
    *(uint8_t*)0x7fff001fedbe = 0x3e;
    *(uint8_t*)0x7fff001fedbd = 0x4f;
    *(uint8_t*)0x7fff001fedbc = 0x64;
    *(uint8_t*)0x7fff001fedbb = 0xc2;
    *(uint8_t*)0x7fff001fedba = 0x2;
    *(uint8_t*)0x7fff001fedb9 = 0x34;
    *(uint64_t*)0x7fff001fedb8 = v4261;

    // 0x142b5a5f1: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4723;

    // 0x142b5a5fb: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t376;
    *(uint8_t*)0x7fff001fed36 = t377;
    *(uint8_t*)0x7fff001fed35 = t378;
    *(uint8_t*)0x7fff001fed34 = t379;
    *(uint8_t*)0x7fff001fed33 = t380;
    *(uint8_t*)0x7fff001fed32 = t381;
    *(uint8_t*)0x7fff001fed31 = t382;
    *(uint64_t*)0x7fff001fed30 = v4738;

    // 0x142b5a614: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t383;
    *(uint8_t*)0x7fff001fed76 = t384;
    *(uint8_t*)0x7fff001fed75 = t385;
    *(uint8_t*)0x7fff001fed74 = t386;
    *(uint8_t*)0x7fff001fed73 = t387;
    *(uint8_t*)0x7fff001fed72 = t388;
    *(uint8_t*)0x7fff001fed71 = t389;
    *(uint64_t*)0x7fff001fed70 = v4773;

    // 0x142b5a65b: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t390;
    *(uint8_t*)0x7fff001fed7e = t391;
    *(uint8_t*)0x7fff001fed7d = t392;
    *(uint8_t*)0x7fff001fed7c = t393;
    *(uint8_t*)0x7fff001fed7b = t394;
    *(uint8_t*)0x7fff001fed7a = t395;
    *(uint8_t*)0x7fff001fed79 = t396;
    *(uint64_t*)0x7fff001fed78 = v4853;

    // 0x142b5a66a: and eax, esi
    *(bytes<0>*)<sym> = t397;

    // 0x142b5a66c: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t398;
    *(uint8_t*)0x7fff001fed46 = t399;
    *(uint8_t*)0x7fff001fed45 = t400;
    *(uint8_t*)0x7fff001fed44 = t401;
    *(uint8_t*)0x7fff001fed43 = t402;
    *(uint8_t*)0x7fff001fed42 = t403;
    *(uint8_t*)0x7fff001fed41 = t404;
    *(uint64_t*)0x7fff001fed40 = v4876;

    // 0x142b5a77f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5194;

    // 0x142b5a7cd: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b5a7ff: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5348;

    // 0x142b5a80d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0xda;
    *(uint8_t*)0x7fff001fed5e = 0xd7;
    *(uint8_t*)0x7fff001fed5d = 0xa7;
    *(uint8_t*)0x7fff001fed5c = 0xd3;
    *(uint8_t*)0x7fff001fed5b = 0x4b;
    *(uint8_t*)0x7fff001fed5a = 0xf0;
    *(uint8_t*)0x7fff001fed59 = 0xc9;
    *(uint64_t*)0x7fff001fed58 = v5377;

    // 0x142b5a921: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5697;

    // 0x142b5a954: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t405;
    *(uint8_t*)0x7fff001fed66 = t406;
    *(uint8_t*)0x7fff001fed65 = t407;
    *(uint8_t*)0x7fff001fed64 = t408;
    *(uint8_t*)0x7fff001fed63 = t409;
    *(uint8_t*)0x7fff001fed62 = t410;
    *(uint8_t*)0x7fff001fed61 = t411;
    *(uint64_t*)0x7fff001fed60 = v5768;

    // 0x142b5a97c: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5826;

    // 0x142b5aa8f: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6139;

    // 0x142b5ab17: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t412;
    *(uint8_t*)0x7fff001fee26 = t413;
    *(uint8_t*)0x7fff001fee25 = t414;
    *(uint8_t*)0x7fff001fee24 = t415;
    *(uint8_t*)0x7fff001fee23 = t416;
    *(uint8_t*)0x7fff001fee22 = t417;
    *(uint8_t*)0x7fff001fee21 = t418;
    *(uint64_t*)0x7fff001fee20 = v6333;

    // 0x142b5abaf: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6532;

    // 0x142b5abb9: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6212;

    // 0x142b5abf1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t419;
    *(uint8_t*)0x7fff001fedd6 = t420;
    *(uint8_t*)0x7fff001fedd5 = t421;
    *(uint8_t*)0x7fff001fedd4 = t422;
    *(uint8_t*)0x7fff001fedd3 = t423;
    *(uint8_t*)0x7fff001fedd2 = t424;
    *(uint8_t*)0x7fff001fedd1 = t425;
    *(uint64_t*)0x7fff001fedd0 = v6635;

    // 0x142b5ac59: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t426;
    *(uint8_t*)0x7fff001fedee = t427;
    *(uint8_t*)0x7fff001feded = t428;
    *(uint8_t*)0x7fff001fedec = t429;
    *(uint8_t*)0x7fff001fedeb = t430;
    *(uint8_t*)0x7fff001fedea = t431;
    *(uint8_t*)0x7fff001fede9 = t432;
    *(uint64_t*)0x7fff001fede8 = v6738;

    // 0x142b5ac7e: cmp edx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b5ac87: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x142b5acbb: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b5acd3: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b5acdb: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xffc00001;

    // 0x142b5ace6: mov qword ptr [rbx], rcx
    *(uint8_t*)0x7fff001fee47 = t433;
    *(uint8_t*)0x7fff001fee46 = t434;
    *(uint8_t*)0x7fff001fee45 = t435;
    *(uint8_t*)0x7fff001fee44 = t436;
    *(uint8_t*)0x7fff001fee43 = t437;
    *(uint8_t*)0x7fff001fee42 = t438;
    *(uint8_t*)0x7fff001fee41 = t439;
    *(uint64_t*)0x7fff001fee40 = v6959;

    // 0x142b5aced: mov qword ptr [rbx + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v6972;

    // 0x142b5acf1: mov qword ptr [rbx + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x60;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x4;
    *(uint64_t*)0x7fff001fee70 = v6668;

    // 0x142b5acf9: mov qword ptr [rbx + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t440;
    *(uint8_t*)0x7fff001fee96 = t441;
    *(uint8_t*)0x7fff001fee95 = t442;
    *(uint8_t*)0x7fff001fee94 = t443;
    *(uint8_t*)0x7fff001fee93 = t444;
    *(uint8_t*)0x7fff001fee92 = t445;
    *(uint8_t*)0x7fff001fee91 = t446;
    *(uint64_t*)0x7fff001fee90 = v6996;

    // 0x142b5ad01: mov qword ptr [rbx + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t447;
    *(uint8_t*)0x7fff001feece = t448;
    *(uint8_t*)0x7fff001feecd = t449;
    *(uint8_t*)0x7fff001feecc = t450;
    *(uint8_t*)0x7fff001feecb = t451;
    *(uint8_t*)0x7fff001feeca = t452;
    *(uint8_t*)0x7fff001feec9 = t453;
    *(uint64_t*)0x7fff001feec8 = v7009;

    // 0x142b5ad08: mov qword ptr [rbx + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v6714;

    // 0x142b5ad47: mov qword ptr [rbx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v7113;

    // 0x142b5ae5f: mov qword ptr [rcx + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t454;
    *(uint8_t*)0x7fff001fef36 = t455;
    *(uint8_t*)0x7fff001fef35 = t456;
    *(uint8_t*)0x7fff001fef34 = t457;
    *(uint8_t*)0x7fff001fef33 = t458;
    *(uint8_t*)0x7fff001fef32 = t459;
    *(uint8_t*)0x7fff001fef31 = t460;
    *(uint64_t*)0x7fff001fef30 = v7399;

    // 0x142b5ae7b: mov qword ptr [rcx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t461;
    *(uint8_t*)0x7fff001fef9e = t462;
    *(uint8_t*)0x7fff001fef9d = t463;
    *(uint8_t*)0x7fff001fef9c = t464;
    *(uint8_t*)0x7fff001fef9b = t465;
    *(uint8_t*)0x7fff001fef9a = t466;
    *(uint8_t*)0x7fff001fef99 = t467;
    *(uint64_t*)0x7fff001fef98 = v7436;

    // 0x142b5ae97: mov qword ptr [rcx + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7471;

    // 0x142b5af31: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t468;
    *(uint8_t*)0x7fff001fefde = t469;
    *(uint8_t*)0x7fff001fefdd = t470;
    *(uint8_t*)0x7fff001fefdc = t471;
    *(uint8_t*)0x7fff001fefdb = t472;
    *(uint8_t*)0x7fff001fefda = t473;
    *(uint8_t*)0x7fff001fefd9 = t474;
    *(uint64_t*)0x7fff001fefd8 = v7626;

    // 0x1403d4dca: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x4d;
    *(uint64_t*)0x7fff001fee38 = 0x1403d4dcf;

    // 0x1403d4dd7: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x4d;
    *(uint64_t*)0x7fff001feff8 = 0x1403d4ddb;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t475;
    *(uint8_t*)0x7fff001feff6 = t476;
    *(uint8_t*)0x7fff001feff5 = t477;
    *(uint8_t*)0x7fff001feff4 = t478;
    *(uint8_t*)0x7fff001feff3 = t479;
    *(uint8_t*)0x7fff001feff2 = t480;
    *(uint8_t*)0x7fff001feff1 = t481;
    *(uint64_t*)0x7fff001feff0 = v7857;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t482;
    *(uint8_t*)0x7fff001fefee = t483;
    *(uint8_t*)0x7fff001fefed = t484;
    *(uint8_t*)0x7fff001fefec = t485;
    *(uint8_t*)0x7fff001fefeb = t486;
    *(uint8_t*)0x7fff001fefea = t487;
    *(uint8_t*)0x7fff001fefe9 = t488;
    *(uint64_t*)0x7fff001fefe8 = v7865;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t489;
    *(uint8_t*)0x7fff001fefe6 = t490;
    *(uint8_t*)0x7fff001fefe5 = t491;
    *(uint8_t*)0x7fff001fefe4 = t492;
    *(uint8_t*)0x7fff001fefe3 = t493;
    *(uint8_t*)0x7fff001fefe2 = t494;
    *(uint8_t*)0x7fff001fefe1 = t495;
    *(uint64_t*)0x7fff001fefe0 = v7897;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t496;
    *(uint8_t*)0x7fff001fefde = t497;
    *(uint8_t*)0x7fff001fefdd = t498;
    *(uint8_t*)0x7fff001fefdc = t499;
    *(uint8_t*)0x7fff001fefdb = t500;
    *(uint8_t*)0x7fff001fefda = t501;
    *(uint8_t*)0x7fff001fefd9 = t502;
    *(uint64_t*)0x7fff001fefd8 = v7895;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x108bda169a4bc486: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
