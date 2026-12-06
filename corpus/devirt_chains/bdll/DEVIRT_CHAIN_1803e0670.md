# Devirtualized pseudocode — chain bdll_1803e0670

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803e0670` |
| seed | `0x6858470091df350c` |
| insns_emulated | `1007` |
| expected_insns | `915` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18014a1f0)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18014a1f0` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 887 |
| raw mem_writes | 1258 |
| stmts after lifting | 2145 |
| constant-only writes before fold | 1123 |
| constant-only writes after fold  | 1123 |
| byte-stores coalesced | 124 |
| stmts killed by DCE | 540 |
| CSE duplicate RHS avoided | 8 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x24a2e77ac7c363c1
   rdx = 0x89afb39e276461e3
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18014a1f0
```

## CSE common sub-expressions

```
    t1 = (v2915 - v2913)
    t2 = (v3007 + v3065)
    t3 = (v3009 + v3065)
    t4 = (v3011 + v3163)
    t5 = (v3310 - v2913)
    t6 = (v3717 - v2913)
    t7 = (v3746 + v3719)
    t8 = (v3814 + v3764)
    t9 = (v4053 + v2968)
   t10 = (v4055 + v4035)
   t11 = (v4272 ^ v4268)
   t12 = (v4274 * v4268)
   t13 = (v4285 >> 0x3c)
   t14 = (v4294 >> 0x20)
   t15 = (v4296 >> (zext<64>(extract<7:0>(v4287)) & 0x3f))
   t16 = (v4303 ^ v4281)
   t17 = (v4330 * v4268)
   t18 = (v4343 ^ v4341)
   t19 = (v4345 * v4341)
   t20 = (v4356 >> 0x3c)
   t21 = (v4365 >> 0x20)
   t22 = (v4367 >> (zext<64>(extract<7:0>(v4358)) & 0x3f))
   t23 = (v4374 ^ v4352)
   t24 = (v4381 * v4341)
   t25 = (v4337 ^ v4388)
   t26 = (v4399 ^ v4392)
   t27 = (v4410 ^ v4408)
   t28 = (v4412 * v4408)
   t29 = (v4423 >> 0x3c)
   t30 = (v4432 >> 0x20)
   t31 = (v4434 >> (zext<64>(extract<7:0>(v4425)) & 0x3f))
   t32 = (v4441 ^ v4419)
   t33 = (v4448 * v4408)
   t34 = (v4455 ^ v4388)
   t35 = (v4468 ^ v4466)
   t36 = (v4470 * v4466)
   t37 = (v4481 >> 0x3c)
   t38 = (v4490 >> 0x20)
   t39 = (v4492 >> (zext<64>(extract<7:0>(v4483)) & 0x3f))
   t40 = (v4506 ^ v4459)
   t41 = (v4508 | v4401)
   t42 = (v4499 ^ v4477)
   t43 = (v4522 * v4466)
   t44 = (v4529 ^ v4388)
   t45 = (v4540 ^ v4533)
   t46 = (v4542 | v4515)
   t47 = concat(0x0, ((v4603 == 1) ? 0x1 : 0x0))
   t48 = (v4611 ^ v4609)
   t49 = (v4613 * v4609)
   t50 = (v4624 >> 0x3c)
   t51 = (v4633 >> 0x20)
   t52 = (v4635 >> (zext<64>(extract<7:0>(v4626)) & 0x3f))
   t53 = zext<?>(v4651)
   t54 = (v4642 ^ v4620)
   t55 = (v4670 * v4609)
   t56 = (v4677 ^ v4388)
   t57 = (v4707 - v4699)
   t58 = (v4717 + v4709)
   t59 = (v4719 * v4652)
   t60 = (v4727 + v4699)
   t61 = (v4941 - v4739)
   t62 = (v5168 - v4951)
   t63 = (v5181 - v4966)
   t64 = (v5263 + v5213)
   t65 = (v5444 + v4951)
   t66 = (v5454 - v5446)
   t67 = (v5595 - v5597)
   t68 = (v5632 - v5617)
   t69 = (v5615 - v5659)
   t70 = -(v5659)
   t71 = (v5686 - v5597)
   t72 = (v5705 + v5494)
   t73 = (v5770 - v4951)
   t74 = (v5777 - v4966)
   t75 = (v5793 - v5477)
   t76 = (v5809 + v5801)
   t77 = (v5446 + v2792)
   t78 = (v5819 + v5477)
   t79 = (v5835 + v5827)
   t80 = (v5870 - v5630)
   t81 = (v5905 - v5903)
   t82 = (v5872 - v5919)
   t83 = (v5915 + v5903)
   t84 = (v5943 * v5945)
   t85 = (v5951 - v5935)
   t86 = (v5953 - v5947)
   t87 = -(v5935)
   t88 = (v5975 - v5947)
   t89 = (v5947 + v5971)
   t90 = (v5983 - v5971)
   t91 = (v5927 - v5991)
   t92 = (v5935 + v5991)
   t93 = (v6061 - v6057)
   t94 = (v6047 + v6057)
   t95 = (v6159 + v6157)
   t96 = (v6177 + v6157)
   t97 = (v6201 - v6195)
   t98 = (v6185 - v6195)
   t99 = (v6161 - v6209)
  t100 = (v6241 * v5945)
  t101 = (v6217 - v6243)
  t102 = (v6225 - v6243)
  t103 = (v6243 + v6255)
  t104 = (v6259 - v6255)
  t105 = (v6312 - v6267)
  t106 = (v6209 + v6293)
  t107 = (v6322 + v6267)
  t108 = (v6352 - v6368)
  t109 = (v6360 + v6368)
  t110 = (v6437 - v6475)
  t111 = (v6499 * v6501)
  t112 = (v6528 - v6503)
  t113 = (v6536 + v6544)
  t114 = (v6483 - v6503)
  t115 = (v6503 + v6556)
  t116 = (v6560 - v6556)
  t117 = (v6491 - v6568)
  t118 = (v6608 + v6600)
  t119 = (v6652 - v6670)
  t120 = (v6660 + v6670)
  t121 = (v6715 + v2844)
  t122 = (v6725 - v4128)
  t123 = (v6735 + v6727)
  t124 = (v6747 * v6501)
  t125 = (v6737 * v6501)
  t126 = (v6807 * v6768)
  t127 = (v6768 | v6780)
  t128 = (v6837 * v6717)
  t129 = (v6518 - v6839)
  t130 = (v6843 + v6851)
  t131 = (v6717 - v6839)
  t132 = (v6839 + v6628)
  t133 = (v6861 - v6877)
  t134 = (v6869 + v6877)
  t135 = (v6897 - v6749)
  t136 = (v6749 + v6907)
  t137 = (v6937 - v6924)
  t138 = (v6797 - v6815)
  t139 = (v6974 + v6966)
  t140 = (v6966 - v6984)
  t141 = (v6996 + v6988)
  t142 = (v6889 + v7026)
  t143 = (v5713 - v6749)
  t144 = (v7051 - v6907)
  t145 = (v7067 + v5617)
  t146 = (v7069 + v6924)
  t147 = (v7095 - v7111)
  t148 = (v7103 + v7111)
  t149 = (v7154 + v7156)
  t150 = (v7158 + v3065)
  t151 = (v6830 * v7166)
  t152 = (v7178 - v7174)
  t153 = (v7166 - v7174)
  t154 = (v7192 - v7188)
  t155 = (v7174 + v6293)
  t156 = (v7212 + v7188)
  t157 = (v7220 + v7208)
  t158 = -(v5630)
  t159 = (v7247 - v4035)
  t160 = (v7257 + v7249)
  t161 = (v7329 + v6753)
  t162 = (v7364 + v7356)
  t163 = (v7356 - v7374)
  t164 = (v7386 + v7378)
  t165 = (v7408 + v6815)
  t166 = (v7416 + v6984)
  t167 = (v7432 + v7374)
  t168 = (v7456 + v7448)
  t169 = (v7458 + v5851)
  t170 = (v7622 * v7620)
  t171 = (v7628 >> 0x20)
  t172 = (v7637 >> 0x3c)
  t173 = (v7630 >> (zext<64>(extract<7:0>(v7639)) & 0x3f))
  t174 = (v7646 ^ v7624)
  t175 = (v7653 * v7620)
  t176 = (v7660 ^ v7618)
  t177 = (v7671 * v7664)
  t178 = (v7677 ^ v7673)
  t179 = (v7664 * v7694)
  t180 = (v7700 ^ v7696)
  t181 = (v7719 * v7616)
  t182 = extract<127:64>((zext<?>(v7719) * zext<?>(v7616)))
  t183 = extract<63:0>(bvudiv(concat(v7722, v7721), zext<?>(v7508)))
  t184 = extract<63:0>(bvurem(concat(v7722, v7721), zext<?>(v7508)))
  t185 = extract<63:56>(v2059)
  t186 = extract<55:48>(v2059)
  t187 = extract<47:40>(v2059)
  t188 = extract<39:32>(v2059)
  t189 = extract<31:24>(v2059)
  t190 = extract<23:16>(v2059)
  t191 = extract<15:8>(v2059)
  t192 = extract<63:56>(v2050)
  t193 = extract<55:48>(v2050)
  t194 = extract<47:40>(v2050)
  t195 = extract<39:32>(v2050)
  t196 = extract<31:24>(v2050)
  t197 = extract<23:16>(v2050)
  t198 = extract<15:8>(v2050)
  t199 = extract<63:56>(v2056)
  t200 = extract<55:48>(v2056)
  t201 = extract<47:40>(v2056)
  t202 = extract<39:32>(v2056)
  t203 = extract<31:24>(v2056)
  t204 = extract<23:16>(v2056)
  t205 = extract<15:8>(v2056)
  t206 = extract<63:56>(v2048)
  t207 = extract<55:48>(v2048)
  t208 = extract<47:40>(v2048)
  t209 = extract<39:32>(v2048)
  t210 = extract<31:24>(v2048)
  t211 = extract<23:16>(v2048)
  t212 = extract<15:8>(v2048)
  t213 = extract<63:56>(v2049)
  t214 = extract<55:48>(v2049)
  t215 = extract<47:40>(v2049)
  t216 = extract<39:32>(v2049)
  t217 = extract<31:24>(v2049)
  t218 = extract<23:16>(v2049)
  t219 = extract<15:8>(v2049)
  t220 = extract<63:56>(v2055)
  t221 = extract<55:48>(v2055)
  t222 = extract<47:40>(v2055)
  t223 = extract<39:32>(v2055)
  t224 = extract<31:24>(v2055)
  t225 = extract<23:16>(v2055)
  t226 = extract<15:8>(v2055)
  t227 = extract<63:56>(v2054)
  t228 = extract<55:48>(v2054)
  t229 = extract<47:40>(v2054)
  t230 = extract<39:32>(v2054)
  t231 = extract<31:24>(v2054)
  t232 = extract<23:16>(v2054)
  t233 = extract<15:8>(v2054)
  t234 = extract<63:56>(v2051)
  t235 = extract<55:48>(v2051)
  t236 = extract<47:40>(v2051)
  t237 = extract<39:32>(v2051)
  t238 = extract<31:24>(v2051)
  t239 = extract<23:16>(v2051)
  t240 = extract<15:8>(v2051)
  t241 = extract<63:56>(v2247)
  t242 = extract<55:48>(v2247)
  t243 = extract<47:40>(v2247)
  t244 = extract<39:32>(v2247)
  t245 = extract<31:24>(v2247)
  t246 = extract<23:16>(v2247)
  t247 = extract<15:8>(v2247)
  t248 = extract<63:56>(v2058)
  t249 = extract<55:48>(v2058)
  t250 = extract<47:40>(v2058)
  t251 = extract<39:32>(v2058)
  t252 = extract<31:24>(v2058)
  t253 = extract<23:16>(v2058)
  t254 = extract<15:8>(v2058)
  t255 = extract<63:56>(v2053)
  t256 = extract<55:48>(v2053)
  t257 = extract<47:40>(v2053)
  t258 = extract<39:32>(v2053)
  t259 = extract<31:24>(v2053)
  t260 = extract<23:16>(v2053)
  t261 = extract<15:8>(v2053)
  t262 = extract<63:56>(v2057)
  t263 = extract<55:48>(v2057)
  t264 = extract<47:40>(v2057)
  t265 = extract<39:32>(v2057)
  t266 = extract<31:24>(v2057)
  t267 = extract<23:16>(v2057)
  t268 = extract<15:8>(v2057)
  t269 = extract<63:56>(v2805)
  t270 = extract<55:48>(v2805)
  t271 = extract<47:40>(v2805)
  t272 = extract<39:32>(v2805)
  t273 = extract<31:24>(v2805)
  t274 = extract<23:16>(v2805)
  t275 = extract<15:8>(v2805)
  t276 = extract<63:56>(v2818)
  t277 = extract<55:48>(v2818)
  t278 = extract<47:40>(v2818)
  t279 = extract<39:32>(v2818)
  t280 = extract<31:24>(v2818)
  t281 = extract<23:16>(v2818)
  t282 = extract<15:8>(v2818)
  t283 = extract<63:56>(v2844)
  t284 = extract<55:48>(v2844)
  t285 = extract<47:40>(v2844)
  t286 = extract<39:32>(v2844)
  t287 = extract<31:24>(v2844)
  t288 = extract<23:16>(v2844)
  t289 = extract<15:8>(v2844)
  t290 = extract<63:56>(v2857)
  t291 = extract<55:48>(v2857)
  t292 = extract<47:40>(v2857)
  t293 = extract<39:32>(v2857)
  t294 = extract<31:24>(v2857)
  t295 = extract<23:16>(v2857)
  t296 = extract<15:8>(v2857)
  t297 = extract<63:56>(v2870)
  t298 = extract<55:48>(v2870)
  t299 = extract<47:40>(v2870)
  t300 = extract<39:32>(v2870)
  t301 = extract<31:24>(v2870)
  t302 = extract<23:16>(v2870)
  t303 = extract<15:8>(v2870)
  t304 = extract<63:56>(v2942)
  t305 = extract<55:48>(v2942)
  t306 = extract<47:40>(v2942)
  t307 = extract<39:32>(v2942)
  t308 = extract<31:24>(v2942)
  t309 = extract<23:16>(v2942)
  t310 = extract<15:8>(v2942)
  t311 = extract<63:56>(v2968)
  t312 = extract<55:48>(v2968)
  t313 = extract<47:40>(v2968)
  t314 = extract<39:32>(v2968)
  t315 = extract<31:24>(v2968)
  t316 = extract<23:16>(v2968)
  t317 = extract<15:8>(v2968)
  t318 = extract<63:56>(v2994)
  t319 = extract<55:48>(v2994)
  t320 = extract<47:40>(v2994)
  t321 = extract<39:32>(v2994)
  t322 = extract<31:24>(v2994)
  t323 = extract<23:16>(v2994)
  t324 = extract<15:8>(v2994)
  t325 = extract<63:56>(v3084)
  t326 = extract<55:48>(v3084)
  t327 = extract<47:40>(v3084)
  t328 = extract<39:32>(v3084)
  t329 = extract<31:24>(v3084)
  t330 = extract<23:16>(v3084)
  t331 = extract<15:8>(v3084)
  t332 = extract<63:56>(v3103)
  t333 = extract<55:48>(v3103)
  t334 = extract<47:40>(v3103)
  t335 = extract<39:32>(v3103)
  t336 = extract<31:24>(v3103)
  t337 = extract<23:16>(v3103)
  t338 = extract<15:8>(v3103)
  t339 = extract<63:56>(v3182)
  t340 = extract<55:48>(v3182)
  t341 = extract<47:40>(v3182)
  t342 = extract<39:32>(v3182)
  t343 = extract<31:24>(v3182)
  t344 = extract<23:16>(v3182)
  t345 = extract<15:8>(v3182)
  t346 = extract<63:56>(v3729)
  t347 = extract<55:48>(v3729)
  t348 = extract<47:40>(v3729)
  t349 = extract<39:32>(v3729)
  t350 = extract<31:24>(v3729)
  t351 = extract<23:16>(v3729)
  t352 = extract<15:8>(v3729)
  t353 = extract<63:56>(v4063)
  t354 = extract<55:48>(v4063)
  t355 = extract<47:40>(v4063)
  t356 = extract<39:32>(v4063)
  t357 = extract<31:24>(v4063)
  t358 = extract<23:16>(v4063)
  t359 = extract<15:8>(v4063)
  t360 = extract<63:56>(v4113)
  t361 = extract<55:48>(v4113)
  t362 = extract<47:40>(v4113)
  t363 = extract<39:32>(v4113)
  t364 = extract<31:24>(v4113)
  t365 = extract<23:16>(v4113)
  t366 = extract<15:8>(v4113)
  t367 = (extract<31:0>(v4649) & 0x1)
  t368 = extract<63:56>(v4652)
  t369 = extract<55:48>(v4652)
  t370 = extract<47:40>(v4652)
  t371 = extract<39:32>(v4652)
  t372 = extract<31:24>(v4651)
  t373 = extract<23:16>(v4651)
  t374 = extract<15:8>(v4651)
  t375 = extract<63:56>(v4681)
  t376 = extract<55:48>(v4681)
  t377 = extract<47:40>(v4681)
  t378 = extract<39:32>(v4681)
  t379 = extract<31:24>(v4681)
  t380 = extract<23:16>(v4681)
  t381 = extract<15:8>(v4681)
  t382 = extract<63:56>(v4105)
  t383 = extract<55:48>(v4105)
  t384 = extract<47:40>(v4105)
  t385 = extract<39:32>(v4105)
  t386 = extract<31:24>(v4105)
  t387 = extract<23:16>(v4105)
  t388 = extract<15:8>(v4105)
  t389 = extract<63:56>(v4951)
  t390 = extract<55:48>(v4951)
  t391 = extract<47:40>(v4951)
  t392 = extract<39:32>(v4951)
  t393 = extract<31:24>(v4951)
  t394 = extract<23:16>(v4951)
  t395 = extract<15:8>(v4951)
  t396 = extract<63:56>(v4966)
  t397 = extract<55:48>(v4966)
  t398 = extract<47:40>(v4966)
  t399 = extract<39:32>(v4966)
  t400 = extract<31:24>(v4966)
  t401 = extract<23:16>(v4966)
  t402 = extract<15:8>(v4966)
  t403 = extract<63:56>(v5617)
  t404 = extract<55:48>(v5617)
  t405 = extract<47:40>(v5617)
  t406 = extract<39:32>(v5617)
  t407 = extract<31:24>(v5617)
  t408 = extract<23:16>(v5617)
  t409 = extract<15:8>(v5617)
  t410 = extract<63:56>(v5644)
  t411 = extract<55:48>(v5644)
  t412 = extract<47:40>(v5644)
  t413 = extract<39:32>(v5644)
  t414 = extract<31:24>(v5644)
  t415 = extract<23:16>(v5644)
  t416 = extract<15:8>(v5644)
  t417 = extract<63:56>(v5667)
  t418 = extract<55:48>(v5667)
  t419 = extract<47:40>(v5667)
  t420 = extract<39:32>(v5667)
  t421 = extract<31:24>(v5667)
  t422 = extract<23:16>(v5667)
  t423 = extract<15:8>(v5667)
  t424 = extract<63:56>(v5686)
  t425 = extract<55:48>(v5686)
  t426 = extract<47:40>(v5686)
  t427 = extract<39:32>(v5686)
  t428 = extract<31:24>(v5686)
  t429 = extract<23:16>(v5686)
  t430 = extract<15:8>(v5686)
  t431 = extract<63:56>(v5851)
  t432 = extract<55:48>(v5851)
  t433 = extract<47:40>(v5851)
  t434 = extract<39:32>(v5851)
  t435 = extract<31:24>(v5851)
  t436 = extract<23:16>(v5851)
  t437 = extract<15:8>(v5851)
  t438 = extract<63:56>(-(v5630))
  t439 = extract<55:48>(-(v5630))
  t440 = extract<47:40>(-(v5630))
  t441 = extract<39:32>(-(v5630))
  t442 = extract<31:24>(-(v5630))
  t443 = extract<23:16>(-(v5630))
  t444 = extract<15:8>(-(v5630))
  t445 = extract<63:56>(v6093)
  t446 = extract<55:48>(v6093)
  t447 = extract<47:40>(v6093)
  t448 = extract<39:32>(v6093)
  t449 = extract<31:24>(v6093)
  t450 = extract<23:16>(v6093)
  t451 = extract<15:8>(v6093)
  t452 = extract<63:56>(v6083)
  t453 = extract<55:48>(v6083)
  t454 = extract<47:40>(v6083)
  t455 = extract<39:32>(v6083)
  t456 = extract<31:24>(v6083)
  t457 = extract<23:16>(v6083)
  t458 = extract<15:8>(v6083)
  t459 = extract<63:56>(v6392)
  t460 = extract<55:48>(v6392)
  t461 = extract<47:40>(v6392)
  t462 = extract<39:32>(v6392)
  t463 = extract<31:24>(v6392)
  t464 = extract<23:16>(v6392)
  t465 = extract<15:8>(v6392)
  t466 = extract<63:56>(v6694)
  t467 = extract<55:48>(v6694)
  t468 = extract<47:40>(v6694)
  t469 = extract<39:32>(v6694)
  t470 = extract<31:24>(v6694)
  t471 = extract<23:16>(v6694)
  t472 = extract<15:8>(v6694)
  t473 = extract<63:56>(v6753)
  t474 = extract<55:48>(v6753)
  t475 = extract<47:40>(v6753)
  t476 = extract<39:32>(v6753)
  t477 = extract<31:24>(v6753)
  t478 = extract<23:16>(v6753)
  t479 = extract<15:8>(v6753)
  t480 = extract<63:56>(v6815)
  t481 = extract<55:48>(v6815)
  t482 = extract<47:40>(v6815)
  t483 = extract<39:32>(v6815)
  t484 = extract<31:24>(v6815)
  t485 = extract<23:16>(v6815)
  t486 = extract<15:8>(v6815)
  t487 = extract<63:56>(v6907)
  t488 = extract<55:48>(v6907)
  t489 = extract<47:40>(v6907)
  t490 = extract<39:32>(v6907)
  t491 = extract<31:24>(v6907)
  t492 = extract<23:16>(v6907)
  t493 = extract<15:8>(v6907)
  t494 = extract<63:56>(v6924)
  t495 = extract<55:48>(v6924)
  t496 = extract<47:40>(v6924)
  t497 = extract<39:32>(v6924)
  t498 = extract<31:24>(v6924)
  t499 = extract<23:16>(v6924)
  t500 = extract<15:8>(v6924)
  t501 = extract<63:56>(v6939)
  t502 = extract<55:48>(v6939)
  t503 = extract<47:40>(v6939)
  t504 = extract<39:32>(v6939)
  t505 = extract<31:24>(v6939)
  t506 = extract<23:16>(v6939)
  t507 = extract<15:8>(v6939)
  t508 = extract<63:56>(v7030)
  t509 = extract<55:48>(v7030)
  t510 = extract<47:40>(v7030)
  t511 = extract<39:32>(v7030)
  t512 = extract<31:24>(v7030)
  t513 = extract<23:16>(v7030)
  t514 = extract<15:8>(v7030)
  t515 = extract<63:56>(v7135)
  t516 = extract<55:48>(v7135)
  t517 = extract<47:40>(v7135)
  t518 = extract<39:32>(v7135)
  t519 = extract<31:24>(v7135)
  t520 = extract<23:16>(v7135)
  t521 = extract<15:8>(v7135)
  t522 = extract<63:56>(v7228)
  t523 = extract<55:48>(v7228)
  t524 = extract<47:40>(v7228)
  t525 = extract<39:32>(v7228)
  t526 = extract<31:24>(v7228)
  t527 = extract<23:16>(v7228)
  t528 = extract<15:8>(v7228)
  t529 = extract<63:56>(v7298)
  t530 = extract<55:48>(v7298)
  t531 = extract<47:40>(v7298)
  t532 = extract<39:32>(v7298)
  t533 = extract<31:24>(v7298)
  t534 = extract<23:16>(v7298)
  t535 = extract<15:8>(v7298)
  t536 = extract<63:56>(v7337)
  t537 = extract<55:48>(v7337)
  t538 = extract<47:40>(v7337)
  t539 = extract<39:32>(v7337)
  t540 = extract<31:24>(v7337)
  t541 = extract<23:16>(v7337)
  t542 = extract<15:8>(v7337)
  t543 = extract<63:56>(v7544)
  t544 = extract<55:48>(v7544)
  t545 = extract<47:40>(v7544)
  t546 = extract<39:32>(v7544)
  t547 = extract<31:24>(v7544)
  t548 = extract<23:16>(v7544)
  t549 = extract<15:8>(v7544)
  t550 = extract<63:56>(v7502)
  t551 = extract<55:48>(v7502)
  t552 = extract<47:40>(v7502)
  t553 = extract<39:32>(v7502)
  t554 = extract<31:24>(v7502)
  t555 = extract<23:16>(v7502)
  t556 = extract<15:8>(v7502)
  t557 = extract<63:56>(v7536)
  t558 = extract<55:48>(v7536)
  t559 = extract<47:40>(v7536)
  t560 = extract<39:32>(v7536)
  t561 = extract<31:24>(v7536)
  t562 = extract<23:16>(v7536)
  t563 = extract<15:8>(v7536)
  t564 = (v7530 & v7679)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x18118ae16: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b67e8f: mov rbp, rsp
    rbp = v2770;

    // 0x180b67e99: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b67ea4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b67ead: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b67eb9: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b67ec5: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180b67ed1: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b67edd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180b67eec: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x180b67f21: mov rax, rdx
    rax = v2870;

    // 0x180b67f24: sub rax, r11
    rax = t1;

    // 0x180b67f27: imul rax, rbx
    rax = v2917;

    // 0x180b67f2b: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180b67f37: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180b67f52: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180b67f5e: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180b67f6d: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x180b67f79: mov r9, qword ptr [r12 + 0x78]
    r9 = v2048;

    // 0x180b67f7e: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180b67f86: mov r15, qword ptr [r12 + 0x80]
    r15 = v2049;

    // 0x180b67f9c: mov r8, rsi
    r8 = v3013;

    // 0x180b67fc0: mov rdi, r13
    rdi = v3055;

    // 0x180b67fcd: add r9, rdi
    r9 = t2;

    // 0x180b67fd7: add rdx, rdi
    rdx = t3;

    // 0x180b68013: add r15, rdi
    r15 = t4;

    // 0x180b6802e: add rax, rsi
    rax = v3231;

    // 0x180b68048: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2831;

    // 0x180b68055: imul rax, rbx
    rax = v3239;

    // 0x180b68077: mov rax, qword ptr [rbp - 0x78]
    rax = v2844;

    // 0x180b6807b: sub rax, r11
    rax = t5;

    // 0x180b6807e: imul rax, rbx
    rax = v3312;

    // 0x180b68093: mov rsi, r8
    rsi = v3258;

    // 0x180b68096: mov r15, r8
    r15 = v3258;

    // 0x180b680ac: imul rax, rbx
    rax = v3366;

    // 0x180b680b4: mov r9, rbx
    r9 = v2911;

    // 0x180b680f6: mov r8, r10
    r8 = v2883;

    // 0x180b6812f: imul r10, rcx
    r10 = v3504;

    // 0x180b68165: imul rdi, rcx
    rdi = v3562;

    // 0x180b68193: imul r14, r9
    r14 = v3612;

    // 0x180b681aa: mov r14, r11
    r14 = v2913;

    // 0x180b681c2: imul rdx, rbx
    rdx = v3677;

    // 0x180b681cd: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2994;

    // 0x180b681d1: sub rdx, r11
    rdx = t6;

    // 0x180b681d4: mov rcx, r9
    rcx = v3389;

    // 0x180b681d7: imul rcx, rdx
    rcx = v3719;

    // 0x180b681f0: add rdi, rdx
    rdi = t7;

    // 0x180b681fd: mov rsi, qword ptr [rbp - 0x88]
    rsi = v2981;

    // 0x180b68204: mov r15, rsi
    r15 = v3774;

    // 0x180b68207: xor r15, rbx
    r15 = v3772;

    // 0x180b6820e: mov rcx, r15
    rcx = v3785;

    // 0x180b68215: mov r14, r15
    r14 = v3785;

    // 0x180b68229: add rax, rdi
    rax = t8;

    // 0x180b6822c: mov r11, rax
    r11 = v3816;

    // 0x180b68240: mov rbx, rsi
    rbx = v3774;

    // 0x180b68243: xor rbx, rdi
    rbx = v3837;

    // 0x180b6824a: mov rcx, rbx
    rcx = v3848;

    // 0x180b68251: mov rax, rbx
    rax = v3848;

    // 0x180b6826c: mov r12, rsi
    r12 = v3774;

    // 0x180b6826f: xor r12, r15
    r12 = v3877;

    // 0x180b68276: mov rcx, r12
    rcx = v3899;

    // 0x180b6827d: mov r13, r12
    r13 = v3899;

    // 0x180b682af: mov rbx, rsi
    rbx = v3774;

    // 0x180b682b2: xor rbx, rdi
    rbx = v3966;

    // 0x180b682b9: mov rcx, rbx
    rcx = v3977;

    // 0x180b682c0: mov r15, rbx
    r15 = v3977;

    // 0x180b682ff: add rdi, qword ptr [rbp - 0x68]
    rdi = t9;

    // 0x180b68303: add rdi, rdx
    rdi = t10;

    // 0x180b6830d: sub rdi, rsi
    rdi = v4063;

    // 0x180b68317: imul rdi, r9
    rdi = v4082;

    // 0x180b6831b: add rdi, rsi
    rdi = v4101;

    // 0x180b6831e: imul r11, r9
    r11 = v3824;

    // 0x180b68351: mov rax, rsi
    rax = v3774;

    // 0x180b68354: xor rax, r12
    rax = v4172;

    // 0x180b6835b: mov rcx, rax
    rcx = v4183;

    // 0x180b68362: mov r13, rax
    r13 = v4183;

    // 0x180b68373: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3374;

    // 0x180b68377: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3413;

    // 0x180b6839b: mov r9, rcx
    r9 = v4264;

    // 0x180b683a8: mov r11, qword ptr [rbp - 0x60]
    r11 = v2857;

    // 0x180b683ac: mov r8, r11
    r8 = v4270;

    // 0x180b683af: xor r8, rax
    r8 = t11;

    // 0x180b683b2: imul r8, rax
    r8 = t12;

    // 0x180b683b6: mov rcx, r8
    rcx = v4281;

    // 0x180b683b9: shr rcx, 0x3c
    rcx = t13;

    // 0x180b683bd: mov r14, r8
    r14 = v4281;

    // 0x180b683c0: shr r14, 0x20
    r14 = t14;

    // 0x180b683c4: shr r14, cl
    r14 = t15;

    // 0x180b683ca: mov r13, r9
    r13 = v4310;

    // 0x180b683d1: xor r14, r8
    r14 = t16;

    // 0x180b683d4: imul r14, rax
    r14 = t17;

    // 0x180b683e2: mov r9, r11
    r9 = v4270;

    // 0x180b683e5: xor r9, rax
    r9 = t18;

    // 0x180b683e8: imul r9, rax
    r9 = t19;

    // 0x180b683ec: mov rcx, r9
    rcx = v4352;

    // 0x180b683ef: shr rcx, 0x3c
    rcx = t20;

    // 0x180b683f3: mov r8, r9
    r8 = v4352;

    // 0x180b683f6: shr r8, 0x20
    r8 = t21;

    // 0x180b683fa: shr r8, cl
    r8 = t22;

    // 0x180b683fd: xor r8, r9
    r8 = t23;

    // 0x180b68400: imul r8, rax
    r8 = t24;

    // 0x180b68404: xor r14, r8
    r14 = t25;

    // 0x180b68411: xor r9, r14
    r9 = t26;

    // 0x180b6841e: mov r15, r11
    r15 = v4270;

    // 0x180b68421: xor r15, rax
    r15 = t27;

    // 0x180b68424: imul r15, rax
    r15 = t28;

    // 0x180b68428: mov rcx, r15
    rcx = v4419;

    // 0x180b6842b: shr rcx, 0x3c
    rcx = t29;

    // 0x180b6842f: mov r14, r15
    r14 = v4419;

    // 0x180b68432: shr r14, 0x20
    r14 = t30;

    // 0x180b68436: shr r14, cl
    r14 = t31;

    // 0x180b68439: xor r14, r15
    r14 = t32;

    // 0x180b6843c: imul r14, rax
    r14 = t33;

    // 0x180b68440: xor r14, r8
    r14 = t34;

    // 0x180b6844d: mov r15, r11
    r15 = v4270;

    // 0x180b68450: xor r15, rax
    r15 = t35;

    // 0x180b68453: imul r15, rax
    r15 = t36;

    // 0x180b68457: mov rcx, r15
    rcx = v4477;

    // 0x180b6845a: shr rcx, 0x3c
    rcx = t37;

    // 0x180b6845e: mov r12, r15
    r12 = v4477;

    // 0x180b68461: shr r12, 0x20
    r12 = t38;

    // 0x180b68465: shr r12, cl
    r12 = t39;

    // 0x180b68472: xor rcx, r14
    rcx = t40;

    // 0x180b68475: or rcx, r9
    rcx = t41;

    // 0x180b68478: xor r12, r15
    r12 = t42;

    // 0x180b6847b: imul r12, rax
    r12 = t43;

    // 0x180b6847f: xor r12, r8
    r12 = t44;

    // 0x180b6848c: xor rax, r12
    rax = t45;

    // 0x180b68493: mov r13, qword ptr [rbp - 0x80]
    r13 = v3451;

    // 0x180b6849a: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3472;

    // 0x180b684af: sub r9, rbx
    r9 = v4577;

    // 0x180b684b2: imul r9, r14
    r9 = v4579;

    // 0x180b684b9: or rax, rcx
    rax = t46;

    // 0x180b684bc: sete r14b
    r14 = t47;

    // 0x180b684c0: mov r15, r14
    r15 = v4605;

    // 0x180b684cd: mov r14, r11
    r14 = v4270;

    // 0x180b684d0: xor r14, rax
    r14 = t48;

    // 0x180b684d3: imul r14, rax
    r14 = t49;

    // 0x180b684d7: mov rcx, r14
    rcx = v4620;

    // 0x180b684da: shr rcx, 0x3c
    rcx = t50;

    // 0x180b684de: mov r12, r14
    r12 = v4620;

    // 0x180b684e1: shr r12, 0x20
    r12 = t51;

    // 0x180b684e5: shr r12, cl
    r12 = t52;

    // 0x180b684e8: mov rcx, r15
    rcx = v4607;

    // 0x180b684eb: and ecx, edx
    rcx = t53;

    // 0x180b684f1: xor r12, r14
    r12 = t54;

    // 0x180b684f4: imul r12, rax
    r12 = t55;

    // 0x180b684f8: xor r12, r8
    r12 = t56;

    // 0x180b68502: add r9, rbx
    r9 = v4587;

    // 0x180b68505: mov rax, r12
    rax = v4681;

    // 0x180b68508: sub rax, r9
    rax = t57;

    // 0x180b68515: add rdx, rax
    rdx = t58;

    // 0x180b68518: imul rdx, rcx
    rdx = t59;

    // 0x180b6851c: add rdx, r9
    rdx = t60;

    // 0x180b6851f: mov rsi, rdx
    rsi = v4731;

    // 0x180b6852c: mov rdx, qword ptr [rbp - 0x88]
    rdx = v2981;

    // 0x180b68533: mov rax, rdx
    rax = v4743;

    // 0x180b68536: xor rax, r9
    rax = v4741;

    // 0x180b6853d: mov rcx, rax
    rcx = v4754;

    // 0x180b68544: mov r8, rax
    r8 = v4754;

    // 0x180b6855b: mov r12, rdx
    r12 = v4743;

    // 0x180b6855e: xor r12, rbx
    r12 = v4790;

    // 0x180b68565: mov rcx, r12
    rcx = v4801;

    // 0x180b6856c: mov rax, r12
    rax = v4801;

    // 0x180b6858e: mov rbx, rdx
    rbx = v4743;

    // 0x180b68591: xor rbx, r9
    rbx = v4852;

    // 0x180b68598: mov rcx, rbx
    rcx = v4863;

    // 0x180b6859f: mov r12, rbx
    r12 = v4863;

    // 0x180b685d0: mov r11, r13
    r11 = v4553;

    // 0x180b685d3: mov r14, qword ptr [rbp - 0x28]
    r14 = v3533;

    // 0x180b685e4: sub r13, rsi
    r13 = t61;

    // 0x180b685e7: mov r15, rsi
    r15 = v4739;

    // 0x180b685f2: imul r13, r9
    r13 = v4943;

    // 0x180b68606: mov r9, rdx
    r9 = v4743;

    // 0x180b68609: xor r9, r8
    r9 = v4979;

    // 0x180b68610: mov rcx, r9
    rcx = v4990;

    // 0x180b68617: mov r12, r9
    r12 = v4990;

    // 0x180b68655: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3698;

    // 0x180b68667: mov r9, rdi
    r9 = v5091;

    // 0x180b68674: mov r8, rdx
    r8 = v4743;

    // 0x180b68677: xor r8, rdi
    r8 = v5095;

    // 0x180b6867e: mov rcx, r8
    rcx = v5106;

    // 0x180b68685: mov rsi, r8
    rsi = v5106;

    // 0x180b68695: mov rdx, r9
    rdx = v5137;

    // 0x180b686ad: mov rax, qword ptr [rbp - 0x20]
    rax = v3729;

    // 0x180b686b1: mov rax, qword ptr [rax + r14]
    rax = v3302;

    // 0x180b686b5: sub rsi, r15
    rsi = t62;

    // 0x180b686bf: mov rbx, r13
    rbx = v4966;

    // 0x180b686c9: sub rsi, r13
    rsi = t63;

    // 0x180b686d6: mov r8, rax
    r8 = v5179;

    // 0x180b686d9: mov r13, rax
    r13 = v5179;

    // 0x180b686e3: mov rcx, r8
    rcx = v5234;

    // 0x180b686ea: mov rax, r8
    rax = v5234;

    // 0x180b686fe: add r10, rsi
    r10 = t64;

    // 0x180b68712: mov rdi, r13
    rdi = v5225;

    // 0x180b6871c: mov rcx, rdi
    rcx = v5295;

    // 0x180b68723: mov r8, rdi
    r8 = v5295;

    // 0x180b6874e: mov r8, r13
    r8 = v5225;

    // 0x180b68758: mov rcx, r8
    rcx = v5362;

    // 0x180b6875f: mov r9, r8
    r9 = v5362;

    // 0x180b6878b: mov r12, qword ptr [rbp - 0x98]
    r12 = v3389;

    // 0x180b68798: lea rsi, [rbx + r10]
    rsi = v5200;

    // 0x180b6879c: add rsi, r15
    rsi = t65;

    // 0x180b687a9: sub rbx, rsi
    rbx = t66;

    // 0x180b687b4: imul rbx, rdx
    rbx = v5456;

    // 0x180b687c9: mov r9, r13
    r9 = v5225;

    // 0x180b687cc: mov r15, r13
    r15 = v5225;

    // 0x180b687d6: mov rcx, r9
    rcx = v5503;

    // 0x180b687dd: mov r10, r9
    r10 = v5503;

    // 0x180b68801: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4113;

    // 0x180b6881e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2942;

    // 0x180b68822: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2805;

    // 0x180b68826: sub rcx, rdi
    rcx = t67;

    // 0x180b68829: mov r10, qword ptr [rbp - 0x50]
    r10 = v4310;

    // 0x180b6882d: mov r13, r10
    r13 = v5607;

    // 0x180b68834: mov r12, rcx
    r12 = v5599;

    // 0x180b68837: lea rcx, [rdi + r13]
    rcx = v5597;

    // 0x180b68842: mov r9, qword ptr [rbp - 0x68]
    r9 = v2968;

    // 0x180b68846: mov r8, r9
    r8 = v5630;

    // 0x180b68849: sub r8, rcx
    r8 = t68;

    // 0x180b6884c: mov r11, qword ptr [rbp - 0x58]
    r11 = v4559;

    // 0x180b68850: imul r8, r11
    r8 = v5634;

    // 0x180b6885b: add r13, r8
    r13 = v5644;

    // 0x180b6885e: sub r12, r13
    r12 = t69;

    // 0x180b68865: neg r13
    r13 = t70;

    // 0x180b6886c: sub r13, rdi
    r13 = t71;

    // 0x180b6886f: add r13, r15
    r13 = t72;

    // 0x180b68883: mov rcx, r15
    rcx = v5730;

    // 0x180b6888a: mov r12, r15
    r12 = v5730;

    // 0x180b6889e: sub r12, qword ptr [rbp - 0xc0]
    r12 = t73;

    // 0x180b688a5: sub r12, qword ptr [rbp - 0xd0]
    r12 = t74;

    // 0x180b688ac: sub r12, qword ptr [rbp - 0xd8]
    r12 = v5785;

    // 0x180b688b3: sub r12, rbx
    r12 = t75;

    // 0x180b688c0: add rax, r12
    rax = t76;

    // 0x180b688c3: add rsi, qword ptr [rbp - 0xb0]
    rsi = t77;

    // 0x180b688ca: add rsi, rbx
    rsi = t78;

    // 0x180b688d7: add rcx, rsi
    rcx = t79;

    // 0x180b688da: mov r8, qword ptr [rbp - 0x10]
    r8 = v5577;

    // 0x180b688e2: add rcx, rax
    rcx = v5837;

    // 0x180b688e9: mov rsi, qword ptr [rbp - 0x108]
    rsi = v2818;

    // 0x180b688f0: sub rsi, r9
    rsi = t80;

    // 0x180b688fa: mov rax, r10
    rax = v5607;

    // 0x180b68901: lea rcx, [r9 + rax]
    rcx = v5630;

    // 0x180b68905: mov rdi, qword ptr [rbp - 0x60]
    rdi = v2857;

    // 0x180b68909: sub rdi, rcx
    rdi = t81;

    // 0x180b6890c: imul rdi, r11
    rdi = v5907;

    // 0x180b68910: add rax, rdi
    rax = v5915;

    // 0x180b68913: sub rsi, rax
    rsi = t82;

    // 0x180b68916: add rdi, rcx
    rdi = t83;

    // 0x180b68919: mov rax, rsi
    rax = v5927;

    // 0x180b6891c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v4652;

    // 0x180b68920: imul rax, rbx
    rax = t84;

    // 0x180b68924: mov rcx, qword ptr [rbp - 0x128]
    rcx = v2955;

    // 0x180b6892b: sub rcx, rdi
    rcx = t85;

    // 0x180b6892e: sub rcx, rax
    rcx = t86;

    // 0x180b68931: mov r14, qword ptr [rbp - 0x30]
    r14 = v4953;

    // 0x180b68935: imul rcx, r14
    rcx = v5961;

    // 0x180b68939: sub rdx, rdi
    rdx = t87;

    // 0x180b6893c: sub rdx, rax
    rdx = t88;

    // 0x180b6893f: add rax, rcx
    rax = t89;

    // 0x180b68942: sub rdx, rcx
    rdx = t90;

    // 0x180b68945: sub rsi, rax
    rsi = t91;

    // 0x180b68948: add rdi, rax
    rdi = t92;

    // 0x180b6894b: mov rax, rsi
    rax = v6007;

    // 0x180b6894e: mov r15, qword ptr [rbp - 0x28]
    r15 = v5137;

    // 0x180b68956: sub rdx, rax
    rdx = v5999;

    // 0x180b68959: sub rsi, rax
    rsi = v6007;

    // 0x180b6895c: add rdi, rax
    rdi = v6015;

    // 0x180b6895f: mov r12, qword ptr [rbp - 0x48]
    r12 = v5464;

    // 0x180b68963: imul rdx, r12
    rdx = v6031;

    // 0x180b68967: mov rax, rsi
    rax = v6039;

    // 0x180b6896a: sub rax, rdx
    rax = t93;

    // 0x180b6896d: add rdi, rdx
    rdi = t94;

    // 0x180b68974: add rdi, rax
    rdi = v6071;

    // 0x180b68977: mov rax, qword ptr [rbp - 0x90]
    rax = v2673;

    // 0x180b6897e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5851;

    // 0x180b68997: mov r9, qword ptr [rbp - 0x110]
    r9 = v3037;

    // 0x180b689bc: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3084;

    // 0x180b689c3: add rdi, rcx
    rdi = t95;

    // 0x180b689c6: mov rax, r10
    rax = v5607;

    // 0x180b689cd: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3103;

    // 0x180b689d4: sub rsi, rax
    rsi = v6175;

    // 0x180b689d7: add rsi, rcx
    rsi = t96;

    // 0x180b689da: mov rcx, rsi
    rcx = v6185;

    // 0x180b689dd: imul rcx, r11
    rcx = v6193;

    // 0x180b689e1: mov r10, r11
    r10 = v5642;

    // 0x180b689e4: sub rdx, rax
    rdx = v6138;

    // 0x180b689e7: add rax, rcx
    rax = v6195;

    // 0x180b689ea: sub rdx, rcx
    rdx = t97;

    // 0x180b689ed: sub rsi, rcx
    rsi = t98;

    // 0x180b689f0: sub rdi, rax
    rdi = t99;

    // 0x180b689f3: mov rcx, rdi
    rcx = v6233;

    // 0x180b689f6: imul rcx, rbx
    rcx = t100;

    // 0x180b689fa: sub rdx, rcx
    rdx = t101;

    // 0x180b689fd: imul rdx, r14
    rdx = v6247;

    // 0x180b68a01: sub rsi, rcx
    rsi = t102;

    // 0x180b68a04: add rcx, rdx
    rcx = t103;

    // 0x180b68a07: sub rsi, rdx
    rsi = t104;

    // 0x180b68a1f: mov rdx, rdi
    rdx = v6233;

    // 0x180b68a22: sub rdx, rcx
    rdx = t105;

    // 0x180b68a25: add rax, r11
    rax = t106;

    // 0x180b68a28: add rax, rcx
    rax = t107;

    // 0x180b68a2b: mov rcx, rdx
    rcx = v6314;

    // 0x180b68a32: sub rsi, rcx
    rsi = v6275;

    // 0x180b68a35: sub rdx, rcx
    rdx = v6314;

    // 0x180b68a38: add rax, rcx
    rax = v6330;

    // 0x180b68a3b: imul rsi, r12
    rsi = v6344;

    // 0x180b68a3f: sub rdx, rsi
    rdx = t108;

    // 0x180b68a42: add rax, rsi
    rax = t109;

    // 0x180b68a49: add rax, rdx
    rax = v6380;

    // 0x180b68a4c: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x180b68a57: mov rdi, qword ptr [rbp - 0x100]
    rdi = v3393;

    // 0x180b68a6f: mov rax, qword ptr [rbp - 0x50]
    rax = v4310;

    // 0x180b68a85: mov r9, qword ptr [rbp - 0x138]
    r9 = v3182;

    // 0x180b68a90: mov r15, qword ptr [rbp - 0x140]
    r15 = v3163;

    // 0x180b68a97: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v5078;

    // 0x180b68a9e: add rcx, r15
    rcx = v6443;

    // 0x180b68aa1: sub rcx, rax
    rcx = v6447;

    // 0x180b68aa4: imul rcx, r10
    rcx = v6455;

    // 0x180b68aa8: sub rdi, rax
    rdi = v6415;

    // 0x180b68aab: add rax, rcx
    rax = v6463;

    // 0x180b68ab1: sub r9, rax
    r9 = t110;

    // 0x180b68ab4: mov rcx, r9
    rcx = v6491;

    // 0x180b68ab7: mov r14, qword ptr [rbp - 0x18]
    r14 = v4652;

    // 0x180b68abb: imul rcx, r14
    rcx = t111;

    // 0x180b68acd: mov r10, qword ptr [rbp - 0x148]
    r10 = v3124;

    // 0x180b68ad7: mov rsi, rdx
    rsi = v6518;

    // 0x180b68add: sub rsi, rcx
    rsi = t112;

    // 0x180b68aea: add rsi, r8
    rsi = t113;

    // 0x180b68aed: mov r12, qword ptr [rbp - 0x30]
    r12 = v4953;

    // 0x180b68af1: imul rsi, r12
    rsi = v6546;

    // 0x180b68af5: sub rdi, rcx
    rdi = t114;

    // 0x180b68af8: add rcx, rsi
    rcx = t115;

    // 0x180b68afb: sub rdi, rsi
    rdi = t116;

    // 0x180b68afe: mov rsi, rdi
    rsi = v6576;

    // 0x180b68b01: sub r9, rcx
    r9 = t117;

    // 0x180b68b04: mov rdi, r9
    rdi = v6586;

    // 0x180b68b0c: sub rsi, rdi
    rsi = v6584;

    // 0x180b68b19: add r8, rsi
    r8 = t118;

    // 0x180b68b30: add rax, rcx
    rax = v6568;

    // 0x180b68b33: sub r9, rdi
    r9 = v6586;

    // 0x180b68b36: add rax, rdi
    rax = v6644;

    // 0x180b68b39: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5464;

    // 0x180b68b3d: imul r8, rdi
    r8 = v6610;

    // 0x180b68b41: sub r9, r8
    r9 = t119;

    // 0x180b68b44: add rax, r8
    rax = t120;

    // 0x180b68b4c: add rax, r9
    rax = v6682;

    // 0x180b68b4f: mov rcx, qword ptr [rbp - 0x90]
    rcx = v2673;

    // 0x180b68b5d: mov r8, r15
    r8 = v6443;

    // 0x180b68b60: add r8, qword ptr [rbp - 0x78]
    r8 = t121;

    // 0x180b68b64: mov rax, qword ptr [rbp - 0xe8]
    rax = v4681;

    // 0x180b68b6b: sub rax, qword ptr [rbp - 0xa0]
    rax = t122;

    // 0x180b68b7c: add r15, rax
    r15 = t123;

    // 0x180b68b7f: mov r9, qword ptr [rbp - 0x38]
    r9 = v5667;

    // 0x180b68b83: mov r10, r9
    r10 = v6745;

    // 0x180b68b86: imul r10, r14
    r10 = t124;

    // 0x180b68b8a: imul r15, r14
    r15 = t125;

    // 0x180b68b92: mov rcx, r14
    rcx = v6501;

    // 0x180b68b9f: add r14, rbx
    r14 = v6770;

    // 0x180b68ba2: mov rax, qword ptr [rbp - 0x58]
    rax = v4559;

    // 0x180b68ba6: imul r14, rax
    r14 = v6772;

    // 0x180b68bbe: imul r14, rcx
    r14 = t126;

    // 0x180b68bc6: or rcx, rax
    rcx = t127;

    // 0x180b68bc9: mov rax, rcx
    rax = v6830;

    // 0x180b68bcc: imul rax, r8
    rax = t128;

    // 0x180b68bd0: sub rdx, rax
    rdx = t129;

    // 0x180b68bdd: add rdx, r15
    rdx = t130;

    // 0x180b68be0: sub r8, rax
    r8 = t131;

    // 0x180b68be3: add rax, rsi
    rax = t132;

    // 0x180b68be6: imul rdx, r12
    rdx = v6853;

    // 0x180b68bea: sub r8, rdx
    r8 = t133;

    // 0x180b68bed: add rax, rdx
    rax = t134;

    // 0x180b68bf0: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5686;

    // 0x180b68bf4: sub rdx, r10
    rdx = t135;

    // 0x180b68bf7: imul rdx, r12
    rdx = v6899;

    // 0x180b68bff: mov r15, r12
    r15 = v6554;

    // 0x180b68c02: lea rsi, [r10 + rdx]
    rsi = t136;

    // 0x180b68c0a: mov rdx, r9
    rdx = v6745;

    // 0x180b68c0d: sub rdx, rsi
    rdx = t137;

    // 0x180b68c14: mov rsi, rdx
    rsi = v6939;

    // 0x180b68c17: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5137;

    // 0x180b68c1f: sub rbx, r14
    rbx = t138;

    // 0x180b68c2c: add r12, rbx
    r12 = t139;

    // 0x180b68c2f: imul r12, r15
    r12 = v6976;

    // 0x180b68c33: sub rbx, r12
    rbx = t140;

    // 0x180b68c40: add r15, rbx
    r15 = t141;

    // 0x180b68c47: or rdx, rdi
    rdx = v6668;

    // 0x180b68c4a: mov r14, qword ptr [rbp - 0x10]
    r14 = v5577;

    // 0x180b68c4e: or rdx, r14
    rdx = v7010;

    // 0x180b68c51: imul r8, rdx
    r8 = v6881;

    // 0x180b68c55: add rax, r8
    rax = t142;

    // 0x180b68c58: mov r9, qword ptr [rbp - 0x90]
    r9 = v2673;

    // 0x180b68c66: sub r13, r10
    r13 = t143;

    // 0x180b68c69: sub r13, qword ptr [rbp - 0x20]
    r13 = t144;

    // 0x180b68c6d: mov r8, qword ptr [rbp - 0xc8]
    r8 = v5644;

    // 0x180b68c74: add r8, qword ptr [rbp - 0x98]
    r8 = t145;

    // 0x180b68c7b: add r8, qword ptr [rbp - 0x18]
    r8 = t146;

    // 0x180b68c7f: sub r13, rsi
    r13 = v7059;

    // 0x180b68c82: mov rax, qword ptr [rbp - 0x38]
    rax = v6939;

    // 0x180b68c86: sub rax, rsi
    rax = v7093;

    // 0x180b68c89: add r8, rsi
    r8 = v7077;

    // 0x180b68c8c: imul r13, rdi
    r13 = v7085;

    // 0x180b68c90: sub rax, r13
    rax = t147;

    // 0x180b68c93: add r8, r13
    r8 = t148;

    // 0x180b68c9a: add r8, rax
    r8 = v7123;

    // 0x180b68ca4: mov rax, qword ptr [rbp - 0x158]
    rax = v2870;

    // 0x180b68cb5: add rax, r8
    rax = t149;

    // 0x180b68cb8: add rax, qword ptr [rbp - 0x150]
    rax = t150;

    // 0x180b68cbf: imul rcx, rax
    rcx = t151;

    // 0x180b68cc3: mov r8, qword ptr [rbp - 0x68]
    r8 = v6138;

    // 0x180b68cc7: sub r8, rcx
    r8 = t152;

    // 0x180b68cca: imul r8, qword ptr [rbp - 0x30]
    r8 = v7180;

    // 0x180b68ccf: sub rax, rcx
    rax = t153;

    // 0x180b68cd2: sub rax, r8
    rax = t154;

    // 0x180b68cd5: imul rax, rdx
    rax = v7200;

    // 0x180b68cd9: add rcx, qword ptr [rbp - 0x60]
    rcx = t155;

    // 0x180b68cdd: add rcx, r8
    rcx = t156;

    // 0x180b68ce0: add rcx, rax
    rcx = t157;

    // 0x180b68cea: mov rcx, qword ptr [rbp - 0x88]
    rcx = t158;

    // 0x180b68cf1: sub rcx, qword ptr [rbp - 0xf0]
    rcx = t159;

    // 0x180b68d02: add rax, rcx
    rax = t160;

    // 0x180b68d05: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3451;

    // 0x180b68d14: or rcx, r14
    rcx = v7017;

    // 0x180b68d1b: add rcx, qword ptr [rbp - 0xf8]
    rcx = v4063;

    // 0x180b68d29: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4128;

    // 0x180b68d44: add rax, qword ptr [rbp - 0x70]
    rax = t161;

    // 0x180b68d4f: sub rbx, r15
    rbx = v6988;

    // 0x180b68d5c: add rax, rbx
    rax = t162;

    // 0x180b68d5f: imul rax, rdi
    rax = v7366;

    // 0x180b68d63: sub rbx, rax
    rbx = t163;

    // 0x180b68d70: add rcx, rbx
    rcx = t164;

    // 0x180b68d77: add r11, qword ptr [rbp - 0xa8]
    r11 = v2831;

    // 0x180b68d82: add r11, qword ptr [rbp - 0x50]
    r11 = t165;

    // 0x180b68d86: add r11, r12
    r11 = t166;

    // 0x180b68d89: add r11, r15
    r11 = v7424;

    // 0x180b68d8c: add r11, rax
    r11 = t167;

    // 0x180b68d8f: add r11, rcx
    r11 = v7440;

    // 0x180b68d9c: add rax, r11
    rax = t168;

    // 0x180b68d9f: add rax, qword ptr [rbp - 0x40]
    rax = t169;

    // 0x180b68da3: mov r12, r9
    r12 = v7038;

    // 0x180b68dad: pop rbp
    rbp = v2057;

    // 0x1803bf983: mov rsp, r12
    rsp = v7474;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v6083;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v6392;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v6694;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v7030;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v7135;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v7228;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x600000000400;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v7298;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18014a174: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18014a175: mov r10, rdx
    r10 = v7518;

    // 0x18014a178: mov rax, rcx
    rax = v7516;

    // 0x18014a185: mov rsi, rcx
    rsi = v7516;

    // 0x18014a188: imul rsi, r11
    rsi = t170;

    // 0x18014a18c: mov rdx, rsi
    rdx = v7624;

    // 0x18014a18f: shr rdx, 0x20
    rdx = t171;

    // 0x18014a193: mov rcx, rsi
    rcx = v7624;

    // 0x18014a196: shr rcx, 0x3c
    rcx = t172;

    // 0x18014a19a: shr rdx, cl
    rdx = t173;

    // 0x18014a19d: xor rdx, rsi
    rdx = t174;

    // 0x18014a1a0: imul rdx, r11
    rdx = t175;

    // 0x18014a1a4: xor rdx, rax
    rdx = t176;

    // 0x18014a1b1: imul rax, rdx
    rax = t177;

    // 0x18014a1bf: xor rcx, rax
    rcx = t178;

    // 0x18014a1d1: imul rdx, rax
    rdx = t179;

    // 0x18014a1df: xor rsi, rdx
    rsi = t180;

    // 0x18014a1e2: mov r11, rcx
    r11 = v7679;

    // 0x18014a1ea: mov rax, r11
    rax = v7709;

    // 0x18014a1ed: mul r10
    rax = t181;
    rdx = t182;

    // 0x18014a1f0: div r8
    rax = t183;
    rdx = t184;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t185;
    *(uint8_t*)0x7fff001fee4e = t186;
    *(uint8_t*)0x7fff001fee4d = t187;
    *(uint8_t*)0x7fff001fee4c = t188;
    *(uint8_t*)0x7fff001fee4b = t189;
    *(uint8_t*)0x7fff001fee4a = t190;
    *(uint8_t*)0x7fff001fee49 = t191;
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
    *(uint8_t*)0x7fff001fee7f = t192;
    *(uint8_t*)0x7fff001fee7e = t193;
    *(uint8_t*)0x7fff001fee7d = t194;
    *(uint8_t*)0x7fff001fee7c = t195;
    *(uint8_t*)0x7fff001fee7b = t196;
    *(uint8_t*)0x7fff001fee7a = t197;
    *(uint8_t*)0x7fff001fee79 = t198;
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
    *(uint8_t*)0x7fff001fee27 = t199;
    *(uint8_t*)0x7fff001fee26 = t200;
    *(uint8_t*)0x7fff001fee25 = t201;
    *(uint8_t*)0x7fff001fee24 = t202;
    *(uint8_t*)0x7fff001fee23 = t203;
    *(uint8_t*)0x7fff001fee22 = t204;
    *(uint8_t*)0x7fff001fee21 = t205;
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
    *(uint8_t*)0x7fff001feebf = t206;
    *(uint8_t*)0x7fff001feebe = t207;
    *(uint8_t*)0x7fff001feebd = t208;
    *(uint8_t*)0x7fff001feebc = t209;
    *(uint8_t*)0x7fff001feebb = t210;
    *(uint8_t*)0x7fff001feeba = t211;
    *(uint8_t*)0x7fff001feeb9 = t212;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t213;
    *(uint8_t*)0x7fff001feec6 = t214;
    *(uint8_t*)0x7fff001feec5 = t215;
    *(uint8_t*)0x7fff001feec4 = t216;
    *(uint8_t*)0x7fff001feec3 = t217;
    *(uint8_t*)0x7fff001feec2 = t218;
    *(uint8_t*)0x7fff001feec1 = t219;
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
    *(uint8_t*)0x7fff001feee7 = t220;
    *(uint8_t*)0x7fff001feee6 = t221;
    *(uint8_t*)0x7fff001feee5 = t222;
    *(uint8_t*)0x7fff001feee4 = t223;
    *(uint8_t*)0x7fff001feee3 = t224;
    *(uint8_t*)0x7fff001feee2 = t225;
    *(uint8_t*)0x7fff001feee1 = t226;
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
    *(uint8_t*)0x7fff001feeff = t227;
    *(uint8_t*)0x7fff001feefe = t228;
    *(uint8_t*)0x7fff001feefd = t229;
    *(uint8_t*)0x7fff001feefc = t230;
    *(uint8_t*)0x7fff001feefb = t231;
    *(uint8_t*)0x7fff001feefa = t232;
    *(uint8_t*)0x7fff001feef9 = t233;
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
    *(uint8_t*)0x7fff001fef0f = t234;
    *(uint8_t*)0x7fff001fef0e = t235;
    *(uint8_t*)0x7fff001fef0d = t236;
    *(uint8_t*)0x7fff001fef0c = t237;
    *(uint8_t*)0x7fff001fef0b = t238;
    *(uint8_t*)0x7fff001fef0a = t239;
    *(uint8_t*)0x7fff001fef09 = t240;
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
    *(uint8_t*)0x7fff001fef37 = t241;
    *(uint8_t*)0x7fff001fef36 = t242;
    *(uint8_t*)0x7fff001fef35 = t243;
    *(uint8_t*)0x7fff001fef34 = t244;
    *(uint8_t*)0x7fff001fef33 = t245;
    *(uint8_t*)0x7fff001fef32 = t246;
    *(uint8_t*)0x7fff001fef31 = t247;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t248;
    *(uint8_t*)0x7fff001fef66 = t249;
    *(uint8_t*)0x7fff001fef65 = t250;
    *(uint8_t*)0x7fff001fef64 = t251;
    *(uint8_t*)0x7fff001fef63 = t252;
    *(uint8_t*)0x7fff001fef62 = t253;
    *(uint8_t*)0x7fff001fef61 = t254;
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
    *(uint8_t*)0x7fff001fef7f = t255;
    *(uint8_t*)0x7fff001fef7e = t256;
    *(uint8_t*)0x7fff001fef7d = t257;
    *(uint8_t*)0x7fff001fef7c = t258;
    *(uint8_t*)0x7fff001fef7b = t259;
    *(uint8_t*)0x7fff001fef7a = t260;
    *(uint8_t*)0x7fff001fef79 = t261;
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t262;
    *(uint8_t*)0x7fff001fefbe = t263;
    *(uint8_t*)0x7fff001fefbd = t264;
    *(uint8_t*)0x7fff001fefbc = t265;
    *(uint8_t*)0x7fff001fefbb = t266;
    *(uint8_t*)0x7fff001fefba = t267;
    *(uint8_t*)0x7fff001fefb9 = t268;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = 0x0;

    // 0x1803e0687: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x18118ae27: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x18118ae38: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b67e8e: push rbp
    *(uint8_t*)0x7fff001fee37 = t262;
    *(uint8_t*)0x7fff001fee36 = t263;
    *(uint8_t*)0x7fff001fee35 = t264;
    *(uint8_t*)0x7fff001fee34 = t265;
    *(uint8_t*)0x7fff001fee33 = t266;
    *(uint8_t*)0x7fff001fee32 = t267;
    *(uint8_t*)0x7fff001fee31 = t268;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b67e9d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xbc;
    *(uint8_t*)0x7fff001fed86 = 0xd5;
    *(uint8_t*)0x7fff001fed85 = 0x4d;
    *(uint8_t*)0x7fff001fed84 = 0xe7;
    *(uint8_t*)0x7fff001fed83 = 0xde;
    *(uint8_t*)0x7fff001fed82 = 0xf7;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x180b67ea9: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t269;
    *(uint8_t*)0x7fff001fedf6 = t270;
    *(uint8_t*)0x7fff001fedf5 = t271;
    *(uint8_t*)0x7fff001fedf4 = t272;
    *(uint8_t*)0x7fff001fedf3 = t273;
    *(uint8_t*)0x7fff001fedf2 = t274;
    *(uint8_t*)0x7fff001fedf1 = t275;
    *(uint64_t*)0x7fff001fedf0 = v2805;

    // 0x180b67eb2: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t276;
    *(uint8_t*)0x7fff001fed2e = t277;
    *(uint8_t*)0x7fff001fed2d = t278;
    *(uint8_t*)0x7fff001fed2c = t279;
    *(uint8_t*)0x7fff001fed2b = t280;
    *(uint8_t*)0x7fff001fed2a = t281;
    *(uint8_t*)0x7fff001fed29 = t282;
    *(uint64_t*)0x7fff001fed28 = v2818;

    // 0x180b67ebe: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x7f;
    *(uint8_t*)0x7fff001fed8a = 0xff;
    *(uint8_t*)0x7fff001fed89 = 0xb6;
    *(uint64_t*)0x7fff001fed88 = v2831;

    // 0x180b67ecd: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t283;
    *(uint8_t*)0x7fff001fedbe = t284;
    *(uint8_t*)0x7fff001fedbd = t285;
    *(uint8_t*)0x7fff001fedbc = t286;
    *(uint8_t*)0x7fff001fedbb = t287;
    *(uint8_t*)0x7fff001fedba = t288;
    *(uint8_t*)0x7fff001fedb9 = t289;
    *(uint64_t*)0x7fff001fedb8 = v2844;

    // 0x180b67ed9: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t290;
    *(uint8_t*)0x7fff001fedd6 = t291;
    *(uint8_t*)0x7fff001fedd5 = t292;
    *(uint8_t*)0x7fff001fedd4 = t293;
    *(uint8_t*)0x7fff001fedd3 = t294;
    *(uint8_t*)0x7fff001fedd2 = t295;
    *(uint8_t*)0x7fff001fedd1 = t296;
    *(uint64_t*)0x7fff001fedd0 = v2857;

    // 0x180b67ee5: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t297;
    *(uint8_t*)0x7fff001fecde = t298;
    *(uint8_t*)0x7fff001fecdd = t299;
    *(uint8_t*)0x7fff001fecdc = t300;
    *(uint8_t*)0x7fff001fecdb = t301;
    *(uint8_t*)0x7fff001fecda = t302;
    *(uint8_t*)0x7fff001fecd9 = t303;
    *(uint64_t*)0x7fff001fecd8 = v2870;

    // 0x180b67efe: cmp r10, rax
    *(bytes<0>*)<sym> = 0x346e798cbd9a9e4f;

    // 0x180b67f01: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x180b67f0f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x346e798cbd9a9e50;

    // 0x180b67f33: mov qword ptr [rbp - 0x70], r13
    *(uint64_t*)0x7fff001fedc0 = v2929;

    // 0x180b67f3f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t304;
    *(uint8_t*)0x7fff001fedfe = t305;
    *(uint8_t*)0x7fff001fedfd = t306;
    *(uint8_t*)0x7fff001fedfc = t307;
    *(uint8_t*)0x7fff001fedfb = t308;
    *(uint8_t*)0x7fff001fedfa = t309;
    *(uint8_t*)0x7fff001fedf9 = t310;
    *(uint64_t*)0x7fff001fedf8 = v2942;

    // 0x180b67f4b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x60;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x4;
    *(uint64_t*)0x7fff001fed08 = v2955;

    // 0x180b67f5a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t311;
    *(uint8_t*)0x7fff001fedce = t312;
    *(uint8_t*)0x7fff001fedcd = t313;
    *(uint8_t*)0x7fff001fedcc = t314;
    *(uint8_t*)0x7fff001fedcb = t315;
    *(uint8_t*)0x7fff001fedca = t316;
    *(uint8_t*)0x7fff001fedc9 = t317;
    *(uint64_t*)0x7fff001fedc8 = v2968;

    // 0x180b67f66: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v2981;

    // 0x180b67f75: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t318;
    *(uint8_t*)0x7fff001fee26 = t319;
    *(uint8_t*)0x7fff001fee25 = t320;
    *(uint8_t*)0x7fff001fee24 = t321;
    *(uint8_t*)0x7fff001fee23 = t322;
    *(uint8_t*)0x7fff001fee22 = t323;
    *(uint8_t*)0x7fff001fee21 = t324;
    *(uint64_t*)0x7fff001fee20 = v2994;

    // 0x180b67fb6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x49;
    *(uint8_t*)0x7fff001fed26 = 0x46;
    *(uint8_t*)0x7fff001fed25 = 0x4d;
    *(uint8_t*)0x7fff001fed24 = 0x2a;
    *(uint8_t*)0x7fff001fed23 = 0x7b;
    *(uint8_t*)0x7fff001fed22 = 0x32;
    *(uint8_t*)0x7fff001fed21 = 0x4f;
    *(uint64_t*)0x7fff001fed20 = v3037;

    // 0x180b67fc6: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xb6;
    *(uint8_t*)0x7fff001fece6 = 0xb9;
    *(uint8_t*)0x7fff001fece5 = 0x32;
    *(uint8_t*)0x7fff001fece4 = 0xd6;
    *(uint8_t*)0x7fff001fece3 = 0x84;
    *(uint8_t*)0x7fff001fece2 = 0xad;
    *(uint8_t*)0x7fff001fece1 = 0xc0;
    *(uint64_t*)0x7fff001fece0 = v3065;

    // 0x180b67fd0: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t325;
    *(uint8_t*)0x7fff001fed1e = t326;
    *(uint8_t*)0x7fff001fed1d = t327;
    *(uint8_t*)0x7fff001fed1c = t328;
    *(uint8_t*)0x7fff001fed1b = t329;
    *(uint8_t*)0x7fff001fed1a = t330;
    *(uint8_t*)0x7fff001fed19 = t331;
    *(uint64_t*)0x7fff001fed18 = v3084;

    // 0x180b67fda: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t332;
    *(uint8_t*)0x7fff001fed16 = t333;
    *(uint8_t*)0x7fff001fed15 = t334;
    *(uint8_t*)0x7fff001fed14 = t335;
    *(uint8_t*)0x7fff001fed13 = t336;
    *(uint8_t*)0x7fff001fed12 = t337;
    *(uint8_t*)0x7fff001fed11 = t338;
    *(uint64_t*)0x7fff001fed10 = v3103;

    // 0x180b67fee: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x1d;
    *(uint8_t*)0x7fff001fecee = 0x36;
    *(uint8_t*)0x7fff001feced = 0xfa;
    *(uint8_t*)0x7fff001fecec = 0xa0;
    *(uint8_t*)0x7fff001feceb = 0xa5;
    *(uint8_t*)0x7fff001fecea = 0x20;
    *(uint8_t*)0x7fff001fece9 = 0xb0;
    *(uint64_t*)0x7fff001fece8 = v3124;

    // 0x180b67ff8: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0xe2;
    *(uint8_t*)0x7fff001fed06 = 0xc8;
    *(uint8_t*)0x7fff001fed05 = 0x85;
    *(uint8_t*)0x7fff001fed04 = 0x60;
    *(uint8_t*)0x7fff001fed03 = 0x5a;
    *(uint8_t*)0x7fff001fed02 = 0xbf;
    *(uint8_t*)0x7fff001fed01 = 0x5f;
    *(uint64_t*)0x7fff001fed00 = v3142;

    // 0x180b6800c: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0xdc;
    *(uint8_t*)0x7fff001fecf6 = 0x87;
    *(uint8_t*)0x7fff001fecf5 = 0x72;
    *(uint8_t*)0x7fff001fecf4 = 0x91;
    *(uint8_t*)0x7fff001fecf3 = 0x7;
    *(uint8_t*)0x7fff001fecf2 = 0xd4;
    *(uint8_t*)0x7fff001fecf1 = 0x5b;
    *(uint64_t*)0x7fff001fecf0 = v3163;

    // 0x180b68016: mov qword ptr [rbp - 0x138], r15
    *(uint8_t*)0x7fff001fecff = t339;
    *(uint8_t*)0x7fff001fecfe = t340;
    *(uint8_t*)0x7fff001fecfd = t341;
    *(uint8_t*)0x7fff001fecfc = t342;
    *(uint8_t*)0x7fff001fecfb = t343;
    *(uint8_t*)0x7fff001fecfa = t344;
    *(uint8_t*)0x7fff001fecf9 = t345;
    *(uint64_t*)0x7fff001fecf8 = v3182;

    // 0x180b68021: cmp rax, r8
    *(bytes<0>*)<sym> = v3028;

    // 0x180b68059: mov qword ptr [rax + r11], rdi
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x80;
    *(uint8_t*)0x1a = 0x32;
    *(uint8_t*)0x19 = 0x9;
    *(uint64_t*)0x18 = v3268;

    // 0x180b68082: mov qword ptr [rax + r11], rsi
    *(uint8_t*)0x7 = 0x65;
    *(uint8_t*)0x6 = 0x1d;
    *(uint8_t*)0x5 = 0x14;
    *(uint8_t*)0x4 = 0x82;
    *(uint8_t*)0x3 = 0xa4;
    *(uint8_t*)0x2 = 0xae;
    *(uint8_t*)0x1 = 0x53;
    *(uint64_t*)0x0 = v3302;

    // 0x180b680b0: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3374;

    // 0x180b680c4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0xaf;
    *(uint8_t*)0x7fff001fed36 = 0x70;
    *(uint8_t*)0x7fff001fed35 = 0x4a;
    *(uint8_t*)0x7fff001fed34 = 0xa8;
    *(uint8_t*)0x7fff001fed33 = 0xd9;
    *(uint8_t*)0x7fff001fed32 = 0xb0;
    *(uint8_t*)0x7fff001fed31 = 0x6d;
    *(uint64_t*)0x7fff001fed30 = v3393;

    // 0x180b680d8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3413;

    // 0x180b680f3: cmp r10, rax
    *(bytes<0>*)<sym> = 0xd8e2dc17087ac089;

    // 0x180b68108: cmp r10, rdi
    *(bytes<0>*)<sym> = 0xd8e2dc17087ac08a;

    // 0x180b6810e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3472;

    // 0x180b6813f: cmp r8, rdi
    *(bytes<0>*)<sym> = 0x6546cd326c32d1c4;

    // 0x180b68169: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3533;

    // 0x180b681c9: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3698;

    // 0x180b681db: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t346;
    *(uint8_t*)0x7fff001fee16 = t347;
    *(uint8_t*)0x7fff001fee15 = t348;
    *(uint8_t*)0x7fff001fee14 = t349;
    *(uint8_t*)0x7fff001fee13 = t350;
    *(uint8_t*)0x7fff001fee12 = t351;
    *(uint8_t*)0x7fff001fee11 = t352;
    *(uint64_t*)0x7fff001fee10 = v3729;

    // 0x180b681ec: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xf5;
    *(uint8_t*)0x7fff001fedb6 = 0x59;
    *(uint8_t*)0x7fff001fedb5 = 0xca;
    *(uint8_t*)0x7fff001fedb4 = 0x61;
    *(uint8_t*)0x7fff001fedb3 = 0x47;
    *(uint8_t*)0x7fff001fedb2 = 0x49;
    *(uint8_t*)0x7fff001fedb1 = 0x1c;
    *(uint64_t*)0x7fff001fedb0 = v3451;

    // 0x180b68265: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x180b682ee: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xf1;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0x39;
    *(uint8_t*)0x7fff001fed44 = 0x3e;
    *(uint8_t*)0x7fff001fed43 = 0xf7;
    *(uint8_t*)0x7fff001fed42 = 0x17;
    *(uint8_t*)0x7fff001fed41 = 0xbe;
    *(uint64_t*)0x7fff001fed40 = v4035;

    // 0x180b68306: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t353;
    *(uint8_t*)0x7fff001fed3e = t354;
    *(uint8_t*)0x7fff001fed3d = t355;
    *(uint8_t*)0x7fff001fed3c = t356;
    *(uint8_t*)0x7fff001fed3b = t357;
    *(uint8_t*)0x7fff001fed3a = t358;
    *(uint8_t*)0x7fff001fed39 = t359;
    *(uint64_t*)0x7fff001fed38 = v4063;

    // 0x180b68310: mov qword ptr [rbp - 0x98], r9
    *(uint64_t*)0x7fff001fed98 = v3389;

    // 0x180b68322: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t360;
    *(uint8_t*)0x7fff001fee26 = t361;
    *(uint8_t*)0x7fff001fee25 = t362;
    *(uint8_t*)0x7fff001fee24 = t363;
    *(uint8_t*)0x7fff001fee23 = t364;
    *(uint8_t*)0x7fff001fee22 = t365;
    *(uint8_t*)0x7fff001fee21 = t366;
    *(uint64_t*)0x7fff001fee20 = v4113;

    // 0x180b68329: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x78;
    *(uint8_t*)0x7fff001fed96 = 0xa8;
    *(uint8_t*)0x7fff001fed95 = 0x64;
    *(uint8_t*)0x7fff001fed94 = 0xc3;
    *(uint8_t*)0x7fff001fed93 = 0xa7;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xad;
    *(uint64_t*)0x7fff001fed90 = v4128;

    // 0x180b6837b: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x18033107f = 0x0;
    *(uint8_t*)0x18033107e = 0x0;
    *(uint8_t*)0x18033107d = 0x0;
    *(uint8_t*)0x18033107c = 0x0;
    *(uint8_t*)0x18033107b = 0x32;
    *(uint8_t*)0x18033107a = 0x1b;
    *(uint8_t*)0x180331079 = 0x5e;
    *(uint64_t*)0x180331078 = v4216;

    // 0x180b68395: cmp r13, rax
    *(bytes<0>*)<sym> = 0x12597adf6ecad42d;

    // 0x180b683cd: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4310;

    // 0x180b684a1: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4559;

    // 0x180b684eb: and ecx, edx
    *(bytes<0>*)<sym> = t367;

    // 0x180b684ed: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t368;
    *(uint8_t*)0x7fff001fee1e = t369;
    *(uint8_t*)0x7fff001fee1d = t370;
    *(uint8_t*)0x7fff001fee1c = t371;
    *(uint8_t*)0x7fff001fee1b = t372;
    *(uint8_t*)0x7fff001fee1a = t373;
    *(uint8_t*)0x7fff001fee19 = t374;
    *(uint64_t*)0x7fff001fee18 = v4652;

    // 0x180b684fb: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = t375;
    *(uint8_t*)0x7fff001fed4e = t376;
    *(uint8_t*)0x7fff001fed4d = t377;
    *(uint8_t*)0x7fff001fed4c = t378;
    *(uint8_t*)0x7fff001fed4b = t379;
    *(uint8_t*)0x7fff001fed4a = t380;
    *(uint8_t*)0x7fff001fed49 = t381;
    *(uint64_t*)0x7fff001fed48 = v4681;

    // 0x180b685ee: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v4953;

    // 0x180b6862b: mov qword ptr [rcx + r10], rdi
    *(uint8_t*)0x180331087 = t382;
    *(uint8_t*)0x180331086 = t383;
    *(uint8_t*)0x180331085 = t384;
    *(uint8_t*)0x180331084 = t385;
    *(uint8_t*)0x180331083 = t386;
    *(uint8_t*)0x180331082 = t387;
    *(uint8_t*)0x180331081 = t388;
    *(uint64_t*)0x180331080 = v4105;

    // 0x180b68648: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x77d7a81333dc5b9a;

    // 0x180b6865c: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5078;

    // 0x180b68698: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5137;

    // 0x180b686b8: mov qword ptr [rbp - 0xc0], r15
    *(uint8_t*)0x7fff001fed77 = t389;
    *(uint8_t*)0x7fff001fed76 = t390;
    *(uint8_t*)0x7fff001fed75 = t391;
    *(uint8_t*)0x7fff001fed74 = t392;
    *(uint8_t*)0x7fff001fed73 = t393;
    *(uint8_t*)0x7fff001fed72 = t394;
    *(uint8_t*)0x7fff001fed71 = t395;
    *(uint64_t*)0x7fff001fed70 = v4951;

    // 0x180b686c2: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = t396;
    *(uint8_t*)0x7fff001fed66 = t397;
    *(uint8_t*)0x7fff001fed65 = t398;
    *(uint8_t*)0x7fff001fed64 = t399;
    *(uint8_t*)0x7fff001fed63 = t400;
    *(uint8_t*)0x7fff001fed62 = t401;
    *(uint8_t*)0x7fff001fed61 = t402;
    *(uint64_t*)0x7fff001fed60 = v4966;

    // 0x180b68784: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v5418;

    // 0x180b687b0: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v5464;

    // 0x180b687fe: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x46a415be1f1c0ff0;

    // 0x180b6881a: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5577;

    // 0x180b6883b: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t403;
    *(uint8_t*)0x7fff001fed9e = t404;
    *(uint8_t*)0x7fff001fed9d = t405;
    *(uint8_t*)0x7fff001fed9c = t406;
    *(uint8_t*)0x7fff001fed9b = t407;
    *(uint8_t*)0x7fff001fed9a = t408;
    *(uint8_t*)0x7fff001fed99 = t409;
    *(uint64_t*)0x7fff001fed98 = v5617;

    // 0x180b68854: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = t410;
    *(uint8_t*)0x7fff001fed6e = t411;
    *(uint8_t*)0x7fff001fed6d = t412;
    *(uint8_t*)0x7fff001fed6c = t413;
    *(uint8_t*)0x7fff001fed6b = t414;
    *(uint8_t*)0x7fff001fed6a = t415;
    *(uint8_t*)0x7fff001fed69 = t416;
    *(uint64_t*)0x7fff001fed68 = v5644;

    // 0x180b68861: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t417;
    *(uint8_t*)0x7fff001fedfe = t418;
    *(uint8_t*)0x7fff001fedfd = t419;
    *(uint8_t*)0x7fff001fedfc = t420;
    *(uint8_t*)0x7fff001fedfb = t421;
    *(uint8_t*)0x7fff001fedfa = t422;
    *(uint8_t*)0x7fff001fedf9 = t423;
    *(uint64_t*)0x7fff001fedf8 = v5667;

    // 0x180b68868: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = t424;
    *(uint8_t*)0x7fff001fee16 = t425;
    *(uint8_t*)0x7fff001fee15 = t426;
    *(uint8_t*)0x7fff001fee14 = t427;
    *(uint8_t*)0x7fff001fee13 = t428;
    *(uint8_t*)0x7fff001fee12 = t429;
    *(uint8_t*)0x7fff001fee11 = t430;
    *(uint64_t*)0x7fff001fee10 = v5686;

    // 0x180b688e5: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t431;
    *(uint8_t*)0x7fff001fedf6 = t432;
    *(uint8_t*)0x7fff001fedf5 = t433;
    *(uint8_t*)0x7fff001fedf4 = t434;
    *(uint8_t*)0x7fff001fedf3 = t435;
    *(uint8_t*)0x7fff001fedf2 = t436;
    *(uint8_t*)0x7fff001fedf1 = t437;
    *(uint64_t*)0x7fff001fedf0 = v5851;

    // 0x180b688f3: sub qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t438;
    *(uint8_t*)0x7fff001fedae = t439;
    *(uint8_t*)0x7fff001fedad = t440;
    *(uint8_t*)0x7fff001fedac = t441;
    *(uint8_t*)0x7fff001fedab = t442;
    *(uint8_t*)0x7fff001fedaa = t443;
    *(uint8_t*)0x7fff001feda9 = t444;
    *(uint64_t*)0x7fff001feda8 = t158;

    // 0x180b68982: mov qword ptr [rax], rcx
    *(uint8_t*)0x7fff001fee47 = t445;
    *(uint8_t*)0x7fff001fee46 = t446;
    *(uint8_t*)0x7fff001fee45 = t447;
    *(uint8_t*)0x7fff001fee44 = t448;
    *(uint8_t*)0x7fff001fee43 = t449;
    *(uint8_t*)0x7fff001fee42 = t450;
    *(uint8_t*)0x7fff001fee41 = t451;
    *(uint64_t*)0x7fff001fee40 = v6093;

    // 0x180b68985: mov qword ptr [rax + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t452;
    *(uint8_t*)0x7fff001fee7e = t453;
    *(uint8_t*)0x7fff001fee7d = t454;
    *(uint8_t*)0x7fff001fee7c = t455;
    *(uint8_t*)0x7fff001fee7b = t456;
    *(uint8_t*)0x7fff001fee7a = t457;
    *(uint8_t*)0x7fff001fee79 = t458;
    *(uint64_t*)0x7fff001fee78 = v6083;

    // 0x180b689ae: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xaf;
    *(uint8_t*)0x7fff001fedce = 0x6;
    *(uint8_t*)0x7fff001fedcd = 0x80;
    *(uint8_t*)0x7fff001fedcc = 0x1b;
    *(uint8_t*)0x7fff001fedcb = 0x71;
    *(uint8_t*)0x7fff001fedca = 0x96;
    *(uint8_t*)0x7fff001fedc9 = 0xed;
    *(uint64_t*)0x7fff001fedc8 = v6138;

    // 0x180b68a1b: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x9b;
    *(uint8_t*)0x7fff001fedd6 = 0x78;
    *(uint8_t*)0x7fff001fedd5 = 0x72;
    *(uint8_t*)0x7fff001fedd4 = 0x6f;
    *(uint8_t*)0x7fff001fedd3 = 0x8;
    *(uint8_t*)0x7fff001fedd2 = 0x4c;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v6293;

    // 0x180b68a53: mov qword ptr [rcx + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t459;
    *(uint8_t*)0x7fff001feebe = t460;
    *(uint8_t*)0x7fff001feebd = t461;
    *(uint8_t*)0x7fff001feebc = t462;
    *(uint8_t*)0x7fff001feebb = t463;
    *(uint8_t*)0x7fff001feeba = t464;
    *(uint8_t*)0x7fff001feeb9 = t465;
    *(uint64_t*)0x7fff001feeb8 = v6392;

    // 0x180b68b56: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t466;
    *(uint8_t*)0x7fff001feec6 = t467;
    *(uint8_t*)0x7fff001feec5 = t468;
    *(uint8_t*)0x7fff001feec4 = t469;
    *(uint8_t*)0x7fff001feec3 = t470;
    *(uint8_t*)0x7fff001feec2 = t471;
    *(uint8_t*)0x7fff001feec1 = t472;
    *(uint64_t*)0x7fff001feec0 = v6694;

    // 0x180b68b8e: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t473;
    *(uint8_t*)0x7fff001fedc6 = t474;
    *(uint8_t*)0x7fff001fedc5 = t475;
    *(uint8_t*)0x7fff001fedc4 = t476;
    *(uint8_t*)0x7fff001fedc3 = t477;
    *(uint8_t*)0x7fff001fedc2 = t478;
    *(uint8_t*)0x7fff001fedc1 = t479;
    *(uint64_t*)0x7fff001fedc0 = v6753;

    // 0x180b68baa: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x43;
    *(uint8_t*)0x7fff001fedbe = 0x6a;
    *(uint8_t*)0x7fff001fedbd = 0x9b;
    *(uint8_t*)0x7fff001fedbc = 0xc9;
    *(uint8_t*)0x7fff001fedbb = 0x64;
    *(uint8_t*)0x7fff001fedba = 0x5e;
    *(uint8_t*)0x7fff001fedb9 = 0x30;
    *(uint64_t*)0x7fff001fedb8 = v6782;

    // 0x180b68bc2: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t480;
    *(uint8_t*)0x7fff001fede6 = t481;
    *(uint8_t*)0x7fff001fede5 = t482;
    *(uint8_t*)0x7fff001fede4 = t483;
    *(uint8_t*)0x7fff001fede3 = t484;
    *(uint8_t*)0x7fff001fede2 = t485;
    *(uint8_t*)0x7fff001fede1 = t486;
    *(uint64_t*)0x7fff001fede0 = v6815;

    // 0x180b68bfb: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t487;
    *(uint8_t*)0x7fff001fee16 = t488;
    *(uint8_t*)0x7fff001fee15 = t489;
    *(uint8_t*)0x7fff001fee14 = t490;
    *(uint8_t*)0x7fff001fee13 = t491;
    *(uint8_t*)0x7fff001fee12 = t492;
    *(uint8_t*)0x7fff001fee11 = t493;
    *(uint64_t*)0x7fff001fee10 = v6907;

    // 0x180b68c06: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t494;
    *(uint8_t*)0x7fff001fee1e = t495;
    *(uint8_t*)0x7fff001fee1d = t496;
    *(uint8_t*)0x7fff001fee1c = t497;
    *(uint8_t*)0x7fff001fee1b = t498;
    *(uint8_t*)0x7fff001fee1a = t499;
    *(uint8_t*)0x7fff001fee19 = t500;
    *(uint64_t*)0x7fff001fee18 = v6924;

    // 0x180b68c10: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t501;
    *(uint8_t*)0x7fff001fedfe = t502;
    *(uint8_t*)0x7fff001fedfd = t503;
    *(uint8_t*)0x7fff001fedfc = t504;
    *(uint8_t*)0x7fff001fedfb = t505;
    *(uint8_t*)0x7fff001fedfa = t506;
    *(uint8_t*)0x7fff001fedf9 = t507;
    *(uint64_t*)0x7fff001fedf8 = v6939;

    // 0x180b68c5f: mov qword ptr [r9 + 0xa0], rax
    *(uint8_t*)0x7fff001feee7 = t508;
    *(uint8_t*)0x7fff001feee6 = t509;
    *(uint8_t*)0x7fff001feee5 = t510;
    *(uint8_t*)0x7fff001feee4 = t511;
    *(uint8_t*)0x7fff001feee3 = t512;
    *(uint8_t*)0x7fff001feee2 = t513;
    *(uint8_t*)0x7fff001feee1 = t514;
    *(uint64_t*)0x7fff001feee0 = v7030;

    // 0x180b68c9d: mov qword ptr [r9 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t515;
    *(uint8_t*)0x7fff001fef0e = t516;
    *(uint8_t*)0x7fff001fef0d = t517;
    *(uint8_t*)0x7fff001fef0c = t518;
    *(uint8_t*)0x7fff001fef0b = t519;
    *(uint8_t*)0x7fff001fef0a = t520;
    *(uint8_t*)0x7fff001fef09 = t521;
    *(uint64_t*)0x7fff001fef08 = v7135;

    // 0x180b68ce3: mov qword ptr [r9 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t522;
    *(uint8_t*)0x7fff001fef36 = t523;
    *(uint8_t*)0x7fff001fef35 = t524;
    *(uint8_t*)0x7fff001fef34 = t525;
    *(uint8_t*)0x7fff001fef33 = t526;
    *(uint8_t*)0x7fff001fef32 = t527;
    *(uint8_t*)0x7fff001fef31 = t528;
    *(uint64_t*)0x7fff001fef30 = v7228;

    // 0x180b68d22: mov qword ptr [r9 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t529;
    *(uint8_t*)0x7fff001fefb6 = t530;
    *(uint8_t*)0x7fff001fefb5 = t531;
    *(uint8_t*)0x7fff001fefb4 = t532;
    *(uint8_t*)0x7fff001fefb3 = t533;
    *(uint8_t*)0x7fff001fefb2 = t534;
    *(uint8_t*)0x7fff001fefb1 = t535;
    *(uint64_t*)0x7fff001fefb0 = v7298;

    // 0x180b68d48: mov qword ptr [r9 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t536;
    *(uint8_t*)0x7fff001fefde = t537;
    *(uint8_t*)0x7fff001fefdd = t538;
    *(uint8_t*)0x7fff001fefdc = t539;
    *(uint8_t*)0x7fff001fefdb = t540;
    *(uint8_t*)0x7fff001fefda = t541;
    *(uint8_t*)0x7fff001fefd9 = t542;
    *(uint64_t*)0x7fff001fefd8 = v7337;

    // 0x1803bf986: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1803bf98b;

    // 0x1803bf993: call 0x18014a172
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3b;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1803bf998;

    // 0x18014a172: push rsi
    *(uint8_t*)0x7fff001feff7 = t543;
    *(uint8_t*)0x7fff001feff6 = t544;
    *(uint8_t*)0x7fff001feff5 = t545;
    *(uint8_t*)0x7fff001feff4 = t546;
    *(uint8_t*)0x7fff001feff3 = t547;
    *(uint8_t*)0x7fff001feff2 = t548;
    *(uint8_t*)0x7fff001feff1 = t549;
    *(uint64_t*)0x7fff001feff0 = v7544;

    // 0x18014a173: push rdi
    *(uint8_t*)0x7fff001fefef = t550;
    *(uint8_t*)0x7fff001fefee = t551;
    *(uint8_t*)0x7fff001fefed = t552;
    *(uint8_t*)0x7fff001fefec = t553;
    *(uint8_t*)0x7fff001fefeb = t554;
    *(uint8_t*)0x7fff001fefea = t555;
    *(uint8_t*)0x7fff001fefe9 = t556;
    *(uint64_t*)0x7fff001fefe8 = v7502;

    // 0x18014a174: push rbx
    *(uint8_t*)0x7fff001fefe7 = t557;
    *(uint8_t*)0x7fff001fefe6 = t558;
    *(uint8_t*)0x7fff001fefe5 = t559;
    *(uint8_t*)0x7fff001fefe4 = t560;
    *(uint8_t*)0x7fff001fefe3 = t561;
    *(uint8_t*)0x7fff001fefe2 = t562;
    *(uint8_t*)0x7fff001fefe1 = t563;
    *(uint64_t*)0x7fff001fefe0 = v7536;

    // 0x18014a1c2: test r9, r9
    *(bytes<0>*)<sym> = v7530;

    // 0x18014a1e5: test r9, rcx
    *(bytes<0>*)<sym> = t564;
```
