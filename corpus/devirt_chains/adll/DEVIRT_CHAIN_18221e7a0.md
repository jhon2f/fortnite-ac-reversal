# Devirtualized pseudocode — chain adll_18221e7a0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221e7a0` |
| seed | `0x63a61c1e9ae6955e` |
| insns_emulated | `1119` |
| expected_insns | `1028` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 986 |
| raw mem_writes | 1310 |
| stmts after lifting | 2296 |
| constant-only writes before fold | 1333 |
| constant-only writes after fold  | 1333 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 633 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.06 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x78260f24a37ea1bf
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2798 - v2792)
    t2 = (v3139 + v2970)
    t3 = (v3292 - v3018)
    t4 = (v2796 - v4328)
    t5 = (v4361 - v4328)
    t6 = (v4393 + v4386)
    t7 = (v4330 + v4422)
    t8 = (v4422 - v4328)
    t9 = (v4500 + v4454)
   t10 = (v4508 + v4516)
   t11 = (v4430 + v4328)
   t12 = (v4582 ^ v4578)
   t13 = (v4584 * v4578)
   t14 = (v4595 >> 0x3c)
   t15 = (v4604 >> 0x20)
   t16 = (v4606 >> (zext<64>(extract<7:0>(v4597)) & 0x3f))
   t17 = (v4622 ^ v4620)
   t18 = (v4626 * v4620)
   t19 = (v4637 >> 0x3c)
   t20 = (v4646 >> 0x20)
   t21 = (v4648 >> (zext<64>(extract<7:0>(v4639)) & 0x3f))
   t22 = (v4613 ^ v4591)
   t23 = (v4662 * v4578)
   t24 = (v4655 ^ v4633)
   t25 = (v4673 * v4620)
   t26 = (v4686 ^ v4684)
   t27 = (v4688 * v4684)
   t28 = (v4699 >> 0x3c)
   t29 = (v4708 >> 0x20)
   t30 = (v4710 >> (zext<64>(extract<7:0>(v4701)) & 0x3f))
   t31 = (v4717 ^ v4695)
   t32 = (v4724 * v4684)
   t33 = (v4731 ^ v4669)
   t34 = (v4744 ^ v4742)
   t35 = (v4746 * v4742)
   t36 = (v4757 >> 0x3c)
   t37 = (v4766 >> 0x20)
   t38 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t39 = (v4782 ^ v4735)
   t40 = (v4775 ^ v4753)
   t41 = (v4791 * v4742)
   t42 = (v4798 ^ v4669)
   t43 = (v4809 ^ v4802)
   t44 = (v4680 ^ v4669)
   t45 = (v4836 + v4818)
   t46 = (v4811 | v4784)
   t47 = concat(0x0, ((v4858 == 1) ? 0x1 : 0x0))
   t48 = (v4864 ^ v4862)
   t49 = (v4866 * v4862)
   t50 = (v4877 >> 0x3c)
   t51 = (v4886 >> 0x20)
   t52 = (v4888 >> (zext<64>(extract<7:0>(v4879)) & 0x3f))
   t53 = (v4895 ^ v4873)
   t54 = (v4902 * v4862)
   t55 = (v4909 ^ v4669)
   t56 = concat(0x0, ((v4935 == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v4981)
   t58 = (v4838 * v4982)
   t59 = (v5162 - v5147)
   t60 = (v5185 + v5147)
   t61 = (v5376 - v5368)
   t62 = (v5386 + v5378)
   t63 = (v5398 ^ v5396)
   t64 = (v5400 * v5396)
   t65 = (v5411 >> 0x3c)
   t66 = (v5420 >> 0x20)
   t67 = (v5422 >> (zext<64>(extract<7:0>(v5413)) & 0x3f))
   t68 = (v5429 ^ v5407)
   t69 = (v5448 * v5396)
   t70 = (v5461 ^ v5459)
   t71 = (v5463 * v5459)
   t72 = (v5474 >> 0x3c)
   t73 = (v5483 >> 0x20)
   t74 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t75 = (v5492 ^ v5470)
   t76 = (v5499 * v5459)
   t77 = (v5455 ^ v5506)
   t78 = (v5519 ^ v5517)
   t79 = (v5523 * v5517)
   t80 = (v5534 >> 0x3c)
   t81 = (v5543 >> 0x20)
   t82 = (v5545 >> (zext<64>(extract<7:0>(v5536)) & 0x3f))
   t83 = (v5559 ^ v5510)
   t84 = (v5552 ^ v5530)
   t85 = (v5568 * v5517)
   t86 = (v5575 ^ v5506)
   t87 = (v5586 ^ v5579)
   t88 = -(v5606)
   t89 = (v5616 - v5440)
   t90 = (v5588 | v5561)
   t91 = concat(0x8ddfe0, ((v5648 == 1) ? 0x1 : 0x0))
   t92 = (v5654 ^ v5652)
   t93 = (v5656 * v5652)
   t94 = (v5667 >> 0x3c)
   t95 = (v5676 >> 0x20)
   t96 = (v5678 >> (zext<64>(extract<7:0>(v5669)) & 0x3f))
   t97 = (v5685 ^ v5663)
   t98 = (v5699 * v5652)
   t99 = (v5706 ^ v5506)
  t100 = concat(0x0, ((v5725 == 1) ? 0x1 : 0x0))
  t101 = (v5755 ^ v5753)
  t102 = (v5757 * v5753)
  t103 = (v5768 >> 0x3c)
  t104 = (v5777 >> 0x20)
  t105 = (v5779 >> (zext<64>(extract<7:0>(v5770)) & 0x3f))
  t106 = (v5786 ^ v5764)
  t107 = (v5793 * v5753)
  t108 = (v5800 ^ v5506)
  t109 = (v5811 + v5804)
  t110 = (v5813 + v5823)
  t111 = (v5859 + v5851)
  t112 = (v5823 + v6272)
  t113 = (v6314 + v6306)
  t114 = (v5440 + v3005)
  t115 = (v6348 + v6340)
  t116 = (v6392 * v6394)
  t117 = (v6400 + v6396)
  t118 = (v6396 - v6412)
  t119 = (v6435 + v6427)
  t120 = (v6470 + v6462)
  t121 = (v6505 + v6497)
  t122 = (v6586 + v3997)
  t123 = (v6596 | v6410)
  t124 = (v6588 * v6607)
  t125 = (v6618 - v6614)
  t126 = (v6634 - v6614)
  t127 = (v6614 + v6578)
  t128 = (v6750 * v6752)
  t129 = (v6752 - v6758)
  t130 = (v6598 * v6760)
  t131 = (v6758 + v6768)
  t132 = (v6715 - v6772)
  t133 = (v6768 + v6784)
  t134 = (v6784 + v6772)
  t135 = (v6760 - v6788)
  t136 = (v6754 - v6788)
  t137 = (v6816 - v6758)
  t138 = -(v6824)
  t139 = -(v6905)
  t140 = (v6940 + v6942)
  t141 = (v6944 * v6607)
  t142 = (v7003 - v6952)
  t143 = (v7030 - v6952)
  t144 = (v6952 + v6995)
  t145 = (v7089 * v7091)
  t146 = (v6942 - v7093)
  t147 = (v7091 - v7093)
  t148 = (v7117 - v7113)
  t149 = (v6977 - v7093)
  t150 = (v7093 + v6995)
  t151 = (v7155 - v7113)
  t152 = (v7141 + v7113)
  t153 = -(v7244)
  t154 = -(v7277)
  t155 = -(v7312)
  t156 = (v7405 + v7403)
  t157 = (v7401 * v7407)
  t158 = (v7391 - v7409)
  t159 = (v7421 + v7413)
  t160 = (v7431 * v7403)
  t161 = (v7433 + v7405)
  t162 = (v7437 - v7409)
  t163 = (v7409 + v7447)
  t164 = (v7451 - v7447)
  t165 = (v7407 - v7459)
  t166 = (v6560 - v7459)
  t167 = (v6578 + v7459)
  t168 = (v7572 * v7399)
  t169 = (v7578 - v7580)
  t170 = (v7399 * v7582)
  t171 = (v7580 + v7590)
  t172 = (v7602 - v7594)
  t173 = (v7590 + v7612)
  t174 = (v7612 + v7594)
  t175 = (v7665 - v7663)
  t176 = (v7675 + v7667)
  t177 = (v7582 - v7616)
  t178 = -(v7710)
  t179 = -(v7663)
  t180 = (v7865 - v7863)
  t181 = (v7881 + v7873)
  t182 = (v7663 + v7863)
  t183 = (v7909 + v7901)
  t184 = (v8026 + v8018)
  t185 = (v7574 + v7977)
  t186 = (v8040 + v6412)
  t187 = (v8088 + v8080)
  t188 = (v8090 + v6373)
  t189 = (v8252 * v8250)
  t190 = (v8258 >> 0x20)
  t191 = (v8267 >> 0x3c)
  t192 = (v8260 >> (zext<64>(extract<7:0>(v8269)) & 0x3f))
  t193 = (v8276 ^ v8254)
  t194 = (v8283 * v8250)
  t195 = (v8290 ^ v8142)
  t196 = (v8301 * v8294)
  t197 = (v8307 ^ v8303)
  t198 = (v8294 * v8324)
  t199 = (v8330 ^ v8326)
  t200 = (v8349 * v8248)
  t201 = extract<127:64>((zext<?>(v8349) * zext<?>(v8248)))
  t202 = extract<63:0>(bvudiv(concat(v8352, v8351), zext<?>(v8152)))
  t203 = extract<63:0>(bvurem(concat(v8352, v8351), zext<?>(v8152)))
  t204 = extract<63:56>(v2056)
  t205 = extract<55:48>(v2056)
  t206 = extract<47:40>(v2056)
  t207 = extract<39:32>(v2056)
  t208 = extract<31:24>(v2056)
  t209 = extract<23:16>(v2056)
  t210 = extract<15:8>(v2056)
  t211 = extract<63:56>(v2055)
  t212 = extract<55:48>(v2055)
  t213 = extract<47:40>(v2055)
  t214 = extract<39:32>(v2055)
  t215 = extract<31:24>(v2055)
  t216 = extract<23:16>(v2055)
  t217 = extract<15:8>(v2055)
  t218 = extract<63:56>(v2049)
  t219 = extract<55:48>(v2049)
  t220 = extract<47:40>(v2049)
  t221 = extract<39:32>(v2049)
  t222 = extract<31:24>(v2049)
  t223 = extract<23:16>(v2049)
  t224 = extract<15:8>(v2049)
  t225 = extract<63:56>(v2053)
  t226 = extract<55:48>(v2053)
  t227 = extract<47:40>(v2053)
  t228 = extract<39:32>(v2053)
  t229 = extract<31:24>(v2053)
  t230 = extract<23:16>(v2053)
  t231 = extract<15:8>(v2053)
  t232 = extract<63:56>(v2054)
  t233 = extract<55:48>(v2054)
  t234 = extract<47:40>(v2054)
  t235 = extract<39:32>(v2054)
  t236 = extract<31:24>(v2054)
  t237 = extract<23:16>(v2054)
  t238 = extract<15:8>(v2054)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2059)
  t247 = extract<55:48>(v2059)
  t248 = extract<47:40>(v2059)
  t249 = extract<39:32>(v2059)
  t250 = extract<31:24>(v2059)
  t251 = extract<23:16>(v2059)
  t252 = extract<15:8>(v2059)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2057)
  t261 = extract<55:48>(v2057)
  t262 = extract<47:40>(v2057)
  t263 = extract<39:32>(v2057)
  t264 = extract<31:24>(v2057)
  t265 = extract<23:16>(v2057)
  t266 = extract<15:8>(v2057)
  t267 = extract<63:56>(v2048)
  t268 = extract<55:48>(v2048)
  t269 = extract<47:40>(v2048)
  t270 = extract<39:32>(v2048)
  t271 = extract<31:24>(v2048)
  t272 = extract<23:16>(v2048)
  t273 = extract<15:8>(v2048)
  t274 = extract<63:56>(v2051)
  t275 = extract<55:48>(v2051)
  t276 = extract<47:40>(v2051)
  t277 = extract<39:32>(v2051)
  t278 = extract<31:24>(v2051)
  t279 = extract<23:16>(v2051)
  t280 = extract<15:8>(v2051)
  t281 = extract<63:56>(v2792)
  t282 = extract<55:48>(v2792)
  t283 = extract<47:40>(v2792)
  t284 = extract<39:32>(v2792)
  t285 = extract<31:24>(v2792)
  t286 = extract<23:16>(v2792)
  t287 = extract<15:8>(v2792)
  t288 = extract<63:56>(v3033)
  t289 = extract<55:48>(v3033)
  t290 = extract<47:40>(v3033)
  t291 = extract<39:32>(v3033)
  t292 = extract<31:24>(v3033)
  t293 = extract<23:16>(v3033)
  t294 = extract<15:8>(v3033)
  t295 = extract<63:56>(v3046)
  t296 = extract<55:48>(v3046)
  t297 = extract<47:40>(v3046)
  t298 = extract<39:32>(v3046)
  t299 = extract<31:24>(v3046)
  t300 = extract<23:16>(v3046)
  t301 = extract<15:8>(v3046)
  t302 = extract<63:56>(v3059)
  t303 = extract<55:48>(v3059)
  t304 = extract<47:40>(v3059)
  t305 = extract<39:32>(v3059)
  t306 = extract<31:24>(v3059)
  t307 = extract<23:16>(v3059)
  t308 = extract<15:8>(v3059)
  t309 = extract<63:56>(v3072)
  t310 = extract<55:48>(v3072)
  t311 = extract<47:40>(v3072)
  t312 = extract<39:32>(v3072)
  t313 = extract<31:24>(v3072)
  t314 = extract<23:16>(v3072)
  t315 = extract<15:8>(v3072)
  t316 = extract<63:56>(v3085)
  t317 = extract<55:48>(v3085)
  t318 = extract<47:40>(v3085)
  t319 = extract<39:32>(v3085)
  t320 = extract<31:24>(v3085)
  t321 = extract<23:16>(v3085)
  t322 = extract<15:8>(v3085)
  t323 = extract<63:56>(v3098)
  t324 = extract<55:48>(v3098)
  t325 = extract<47:40>(v3098)
  t326 = extract<39:32>(v3098)
  t327 = extract<31:24>(v3098)
  t328 = extract<23:16>(v3098)
  t329 = extract<15:8>(v3098)
  t330 = extract<63:56>(v3111)
  t331 = extract<55:48>(v3111)
  t332 = extract<47:40>(v3111)
  t333 = extract<39:32>(v3111)
  t334 = extract<31:24>(v3111)
  t335 = extract<23:16>(v3111)
  t336 = extract<15:8>(v3111)
  t337 = extract<63:56>(v3163)
  t338 = extract<55:48>(v3163)
  t339 = extract<47:40>(v3163)
  t340 = extract<39:32>(v3163)
  t341 = extract<31:24>(v3163)
  t342 = extract<23:16>(v3163)
  t343 = extract<15:8>(v3163)
  t344 = extract<63:56>(v3018)
  t345 = extract<55:48>(v3018)
  t346 = extract<47:40>(v3018)
  t347 = extract<39:32>(v3018)
  t348 = extract<31:24>(v3018)
  t349 = extract<23:16>(v3018)
  t350 = extract<15:8>(v3018)
  t351 = extract<63:56>(v4559)
  t352 = extract<55:48>(v4559)
  t353 = extract<47:40>(v4559)
  t354 = extract<39:32>(v4559)
  t355 = extract<31:24>(v4559)
  t356 = extract<23:16>(v4559)
  t357 = extract<15:8>(v4559)
  t358 = extract<63:56>(v4818)
  t359 = extract<55:48>(v4818)
  t360 = extract<47:40>(v4818)
  t361 = extract<39:32>(v4818)
  t362 = extract<31:24>(v4818)
  t363 = extract<23:16>(v4818)
  t364 = extract<15:8>(v4818)
  t365 = (v4913 - v4920)
  t366 = (extract<31:0>(v4937) & extract<31:0>(v4860))
  t367 = extract<63:56>(v4982)
  t368 = extract<55:48>(v4982)
  t369 = extract<47:40>(v4982)
  t370 = extract<39:32>(v4982)
  t371 = extract<31:24>(v4981)
  t372 = extract<23:16>(v4981)
  t373 = extract<15:8>(v4981)
  t374 = (v5710 - v5717)
  t375 = extract<63:56>(v6373)
  t376 = extract<55:48>(v6373)
  t377 = extract<47:40>(v6373)
  t378 = extract<39:32>(v6373)
  t379 = extract<31:24>(v6373)
  t380 = extract<23:16>(v6373)
  t381 = extract<15:8>(v6373)
  t382 = extract<63:56>(v6412)
  t383 = extract<55:48>(v6412)
  t384 = extract<47:40>(v6412)
  t385 = extract<39:32>(v6412)
  t386 = extract<31:24>(v6412)
  t387 = extract<23:16>(v6412)
  t388 = extract<15:8>(v6412)
  t389 = extract<63:56>(v6691)
  t390 = extract<55:48>(v6691)
  t391 = extract<47:40>(v6691)
  t392 = extract<39:32>(v6691)
  t393 = extract<31:24>(v6691)
  t394 = extract<23:16>(v6691)
  t395 = extract<15:8>(v6691)
  t396 = extract<63:56>(v6681)
  t397 = extract<55:48>(v6681)
  t398 = extract<47:40>(v6681)
  t399 = extract<39:32>(v6681)
  t400 = extract<31:24>(v6681)
  t401 = extract<23:16>(v6681)
  t402 = extract<15:8>(v6681)
  t403 = extract<63:56>(v6884)
  t404 = extract<55:48>(v6884)
  t405 = extract<47:40>(v6884)
  t406 = extract<39:32>(v6884)
  t407 = extract<31:24>(v6884)
  t408 = extract<23:16>(v6884)
  t409 = extract<15:8>(v6884)
  t410 = extract<63:56>(v6921)
  t411 = extract<55:48>(v6921)
  t412 = extract<47:40>(v6921)
  t413 = extract<39:32>(v6921)
  t414 = extract<31:24>(v6921)
  t415 = extract<23:16>(v6921)
  t416 = extract<15:8>(v6921)
  t417 = extract<63:56>(v7068)
  t418 = extract<55:48>(v7068)
  t419 = extract<47:40>(v7068)
  t420 = extract<39:32>(v7068)
  t421 = extract<31:24>(v7068)
  t422 = extract<23:16>(v7068)
  t423 = extract<15:8>(v7068)
  t424 = extract<63:56>(v7221)
  t425 = extract<55:48>(v7221)
  t426 = extract<47:40>(v7221)
  t427 = extract<39:32>(v7221)
  t428 = extract<31:24>(v7221)
  t429 = extract<23:16>(v7221)
  t430 = extract<15:8>(v7221)
  t431 = extract<63:56>(v7258)
  t432 = extract<55:48>(v7258)
  t433 = extract<47:40>(v7258)
  t434 = extract<39:32>(v7258)
  t435 = extract<31:24>(v7258)
  t436 = extract<23:16>(v7258)
  t437 = extract<15:8>(v7258)
  t438 = extract<63:56>(v7293)
  t439 = extract<55:48>(v7293)
  t440 = extract<47:40>(v7293)
  t441 = extract<39:32>(v7293)
  t442 = extract<31:24>(v7293)
  t443 = extract<23:16>(v7293)
  t444 = extract<15:8>(v7293)
  t445 = extract<63:56>(v7328)
  t446 = extract<55:48>(v7328)
  t447 = extract<47:40>(v7328)
  t448 = extract<39:32>(v7328)
  t449 = extract<31:24>(v7328)
  t450 = extract<23:16>(v7328)
  t451 = extract<15:8>(v7328)
  t452 = extract<63:56>(v7553)
  t453 = extract<55:48>(v7553)
  t454 = extract<47:40>(v7553)
  t455 = extract<39:32>(v7553)
  t456 = extract<31:24>(v7553)
  t457 = extract<23:16>(v7553)
  t458 = extract<15:8>(v7553)
  t459 = extract<63:56>(v7770)
  t460 = extract<55:48>(v7770)
  t461 = extract<47:40>(v7770)
  t462 = extract<39:32>(v7770)
  t463 = extract<31:24>(v7770)
  t464 = extract<23:16>(v7770)
  t465 = extract<15:8>(v7770)
  t466 = extract<63:56>(v7923)
  t467 = extract<55:48>(v7923)
  t468 = extract<47:40>(v7923)
  t469 = extract<39:32>(v7923)
  t470 = extract<31:24>(v7923)
  t471 = extract<23:16>(v7923)
  t472 = extract<15:8>(v7923)
  t473 = extract<63:56>(v8178)
  t474 = extract<55:48>(v8178)
  t475 = extract<47:40>(v8178)
  t476 = extract<39:32>(v8178)
  t477 = extract<31:24>(v8178)
  t478 = extract<23:16>(v8178)
  t479 = extract<15:8>(v8178)
  t480 = extract<63:56>(v8168)
  t481 = extract<55:48>(v8168)
  t482 = extract<47:40>(v8168)
  t483 = extract<39:32>(v8168)
  t484 = extract<31:24>(v8168)
  t485 = extract<23:16>(v8168)
  t486 = extract<15:8>(v8168)
  t487 = extract<63:56>(v8134)
  t488 = extract<55:48>(v8134)
  t489 = extract<47:40>(v8134)
  t490 = extract<39:32>(v8134)
  t491 = extract<31:24>(v8134)
  t492 = extract<23:16>(v8134)
  t493 = extract<15:8>(v8134)
  t494 = (v8190 & v8309)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182257ad2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822ce316: mov rbp, rsp
    rbp = v2770;

    // 0x1822ce320: mov r9, qword ptr [r12 + 0x50]
    r9 = v2054;

    // 0x1822ce325: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1822ce334: mov rdx, rcx
    rdx = v2796;

    // 0x1822ce337: sub rdx, r9
    rdx = t1;

    // 0x1822ce36b: mov rax, qword ptr [r12 + 0x148]
    rax = v2484;

    // 0x1822ce392: mov rsi, rax
    rsi = v2868;

    // 0x1822ce3c0: mov r14, rax
    r14 = v2962;

    // 0x1822ce3ca: or r15, rbx
    r15 = v2836;

    // 0x1822ce3d5: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1822ce3e0: mov rdi, qword ptr [r12 + 8]
    rdi = v2056;

    // 0x1822ce3f1: mov rax, qword ptr [r12 + 0x30]
    rax = v2049;

    // 0x1822ce3fd: mov rax, qword ptr [r12 + 0x38]
    rax = v2053;

    // 0x1822ce406: mov rax, qword ptr [r12 + 0xd8]
    rax = v2059;

    // 0x1822ce415: mov rax, qword ptr [r12 + 0x118]
    rax = v2058;

    // 0x1822ce424: mov rax, qword ptr [r12 + 0x130]
    rax = v2057;

    // 0x1822ce430: mov rax, qword ptr [r12 + 0x160]
    rax = v2048;

    // 0x1822ce43f: mov rsi, qword ptr [r12 + 0x168]
    rsi = v2051;

    // 0x1822ce44e: mov rax, qword ptr [r12 + 0x188]
    rax = v2598;

    // 0x1822ce45a: mov r10, qword ptr [r12 + 0x190]
    r10 = v2652;

    // 0x1822ce462: mov rax, qword ptr [r12 + 0x68]
    rax = v2050;

    // 0x1822ce475: mov r8, rdx
    r8 = v3141;

    // 0x1822ce482: add rax, r14
    rax = t2;

    // 0x1822ce49a: or rdx, r9
    rdx = v3156;

    // 0x1822ce4b4: mov rax, r10
    rax = v3137;

    // 0x1822ce4bd: mov rsi, rcx
    rsi = v2796;

    // 0x1822ce4e5: mov rdx, rcx
    rdx = v2796;

    // 0x1822ce4ef: sub rdx, rdi
    rdx = t3;

    // 0x1822ce507: mov rsi, rcx
    rsi = v2796;

    // 0x1822ce524: add rdx, r8
    rdx = v3369;

    // 0x1822ce560: mov rdi, r11
    rdi = v2794;

    // 0x1822ce583: imul rsi, r13
    rsi = v3458;

    // 0x1822ce5db: mov r10, rdx
    r10 = v3537;

    // 0x1822ce5eb: mov r8, rdx
    r8 = v3537;

    // 0x1822ce610: sub rbx, r11
    rbx = v3622;

    // 0x1822ce623: add rsi, r11
    rsi = v3648;

    // 0x1822ce62a: add rsi, r14
    rsi = v3656;

    // 0x1822ce64e: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3124;

    // 0x1822ce652: add rbx, rax
    rbx = v3687;

    // 0x1822ce674: sub r14, rbx
    r14 = v3751;

    // 0x1822ce6a0: add rbx, rax
    rbx = v3790;

    // 0x1822ce6a3: add rbx, r12
    rbx = v3813;

    // 0x1822ce6e2: mov rbx, r13
    rbx = v3541;

    // 0x1822ce711: mov r13, qword ptr [rbp - 0x70]
    r13 = v2913;

    // 0x1822ce734: add rdi, rax
    rdi = v3997;

    // 0x1822ce748: mov r13, rbx
    r13 = v3907;

    // 0x1822ce807: mov rax, qword ptr [rbp - 0x60]
    rax = v3046;

    // 0x1822ce80b: sub rcx, rax
    rcx = t4;

    // 0x1822ce80e: mov rsi, r15
    rsi = v2983;

    // 0x1822ce815: mov r11, rsi
    r11 = v4340;

    // 0x1822ce837: sub rsi, rax
    rsi = t5;

    // 0x1822ce83a: add rsi, r10
    rsi = t6;

    // 0x1822ce847: mov r14, qword ptr [rbp - 0x38]
    r14 = v3430;

    // 0x1822ce85b: mov rbx, rdi
    rbx = v4413;

    // 0x1822ce85e: add rcx, r10
    rcx = t7;

    // 0x1822ce870: sub rsi, r11
    rsi = v4401;

    // 0x1822ce882: sub r10, rax
    r10 = t8;

    // 0x1822ce885: add r10, rdx
    r10 = t9;

    // 0x1822ce88c: add r10, r8
    r10 = t10;

    // 0x1822ce88f: sub r10, rcx
    r10 = v4523;

    // 0x1822ce892: add rbx, rax
    rbx = t11;

    // 0x1822ce895: add rbx, rcx
    rbx = v4539;

    // 0x1822ce89c: add rbx, r10
    rbx = v4547;

    // 0x1822ce8ad: mov rax, qword ptr [rbp - 0x48]
    rax = v3085;

    // 0x1822ce8b1: mov r8, rax
    r8 = v4580;

    // 0x1822ce8b4: xor r8, rdx
    r8 = t12;

    // 0x1822ce8b7: imul r8, rdx
    r8 = t13;

    // 0x1822ce8bb: mov rcx, r8
    rcx = v4591;

    // 0x1822ce8be: shr rcx, 0x3c
    rcx = t14;

    // 0x1822ce8c2: mov rdi, r8
    rdi = v4591;

    // 0x1822ce8c5: shr rdi, 0x20
    rdi = t15;

    // 0x1822ce8c9: shr rdi, cl
    rdi = t16;

    // 0x1822ce8d6: mov r10, rax
    r10 = v4580;

    // 0x1822ce8d9: mov r15, rax
    r15 = v4580;

    // 0x1822ce8dc: xor r10, r9
    r10 = t17;

    // 0x1822ce8df: imul r10, r9
    r10 = t18;

    // 0x1822ce8e3: mov rcx, r10
    rcx = v4633;

    // 0x1822ce8e6: shr rcx, 0x3c
    rcx = t19;

    // 0x1822ce8ea: mov rax, r10
    rax = v4633;

    // 0x1822ce8ed: shr rax, 0x20
    rax = t20;

    // 0x1822ce8f1: shr rax, cl
    rax = t21;

    // 0x1822ce8f4: xor rdi, r8
    rdi = t22;

    // 0x1822ce8f7: imul rdi, rdx
    rdi = t23;

    // 0x1822ce8fb: xor rax, r10
    rax = t24;

    // 0x1822ce8fe: imul rax, r9
    rax = t25;

    // 0x1822ce90c: mov r9, r15
    r9 = v4624;

    // 0x1822ce90f: xor r9, r8
    r9 = t26;

    // 0x1822ce912: imul r9, r8
    r9 = t27;

    // 0x1822ce916: mov rcx, r9
    rcx = v4695;

    // 0x1822ce919: shr rcx, 0x3c
    rcx = t28;

    // 0x1822ce91d: mov rdx, r9
    rdx = v4695;

    // 0x1822ce920: shr rdx, 0x20
    rdx = t29;

    // 0x1822ce924: shr rdx, cl
    rdx = t30;

    // 0x1822ce927: xor rdx, r9
    rdx = t31;

    // 0x1822ce92a: imul rdx, r8
    rdx = t32;

    // 0x1822ce92e: xor rdx, rdi
    rdx = t33;

    // 0x1822ce93b: mov r9, r15
    r9 = v4624;

    // 0x1822ce93e: xor r9, r8
    r9 = t34;

    // 0x1822ce941: imul r9, r8
    r9 = t35;

    // 0x1822ce945: mov rcx, r9
    rcx = v4753;

    // 0x1822ce948: shr rcx, 0x3c
    rcx = t36;

    // 0x1822ce94c: mov r10, r9
    r10 = v4753;

    // 0x1822ce94f: shr r10, 0x20
    r10 = t37;

    // 0x1822ce953: shr r10, cl
    r10 = t38;

    // 0x1822ce960: xor rcx, rdx
    rcx = t39;

    // 0x1822ce963: xor r10, r9
    r10 = t40;

    // 0x1822ce966: imul r10, r8
    r10 = t41;

    // 0x1822ce96a: xor r10, rdi
    r10 = t42;

    // 0x1822ce977: xor r8, r10
    r8 = t43;

    // 0x1822ce97a: xor rax, rdi
    rax = t44;

    // 0x1822ce98e: add rdx, rax
    rdx = t45;

    // 0x1822ce993: or r8, rcx
    r8 = t46;

    // 0x1822ce996: sete bl
    rbx = t47;

    // 0x1822ce9a3: mov r9, r15
    r9 = v4624;

    // 0x1822ce9a6: xor r9, r8
    r9 = t48;

    // 0x1822ce9a9: imul r9, r8
    r9 = t49;

    // 0x1822ce9ad: mov rcx, r9
    rcx = v4873;

    // 0x1822ce9b0: shr rcx, 0x3c
    rcx = t50;

    // 0x1822ce9b4: mov r10, r9
    r10 = v4873;

    // 0x1822ce9b7: shr r10, 0x20
    r10 = t51;

    // 0x1822ce9bb: shr r10, cl
    r10 = t52;

    // 0x1822ce9be: xor r10, r9
    r10 = t53;

    // 0x1822ce9c1: imul r10, r8
    r10 = t54;

    // 0x1822ce9c5: xor r10, rdi
    r10 = t55;

    // 0x1822ce9d7: sete al
    rax = t56;

    // 0x1822ce9e4: mov r11, qword ptr [rbp - 0x58]
    r11 = v3124;

    // 0x1822ce9e8: mov r9, r11
    r9 = v4941;

    // 0x1822ce9eb: xor r9, r8
    r9 = v4939;

    // 0x1822ce9f2: mov rcx, r9
    rcx = v4952;

    // 0x1822ce9f9: mov rdi, r9
    rdi = v4952;

    // 0x1822cea03: and eax, ebx
    rax = t57;

    // 0x1822cea1a: mov r10, r11
    r10 = v4941;

    // 0x1822cea1d: xor r10, r9
    r10 = v5011;

    // 0x1822cea24: mov rcx, r10
    rcx = v5022;

    // 0x1822cea2b: mov r8, r10
    r8 = v5022;

    // 0x1822cea56: mov r10, r11
    r10 = v4941;

    // 0x1822cea59: mov r12, r11
    r12 = v4941;

    // 0x1822cea5c: xor r10, rdi
    r10 = v5078;

    // 0x1822cea63: mov rcx, r10
    rcx = v5091;

    // 0x1822cea6a: mov r11, r10
    r11 = v5091;

    // 0x1822cea8b: imul rdx, rax
    rdx = t58;

    // 0x1822cea8f: mov r10, qword ptr [rbp - 0x10]
    r10 = v2855;

    // 0x1822ceaa3: sub rdi, rdx
    rdi = t59;

    // 0x1822ceaad: imul rdi, rax
    rdi = v5164;

    // 0x1822ceac4: mov r9, r12
    r9 = v5082;

    // 0x1822ceac7: xor r9, rax
    r9 = v5205;

    // 0x1822ceace: mov rcx, r9
    rcx = v5216;

    // 0x1822cead5: mov r10, r9
    r10 = v5216;

    // 0x1822ceb03: mov rbx, rcx
    rbx = v5279;

    // 0x1822ceb14: mov r9, r12
    r9 = v5082;

    // 0x1822ceb17: xor r9, rax
    r9 = v5299;

    // 0x1822ceb1e: mov rcx, r9
    rcx = v5310;

    // 0x1822ceb25: mov r10, r9
    r10 = v5310;

    // 0x1822ceb40: add rdi, rdx
    rdi = t60;

    // 0x1822ceb43: mov rcx, r10
    rcx = v5350;

    // 0x1822ceb46: sub rcx, rdi
    rcx = t61;

    // 0x1822ceb53: add rax, rcx
    rax = t62;

    // 0x1822ceb60: mov r9, r15
    r9 = v4624;

    // 0x1822ceb63: xor r9, rdx
    r9 = t63;

    // 0x1822ceb66: imul r9, rdx
    r9 = t64;

    // 0x1822ceb6a: mov rcx, r9
    rcx = v5407;

    // 0x1822ceb6d: shr rcx, 0x3c
    rcx = t65;

    // 0x1822ceb71: mov r8, r9
    r8 = v5407;

    // 0x1822ceb74: shr r8, 0x20
    r8 = t66;

    // 0x1822ceb78: shr r8, cl
    r8 = t67;

    // 0x1822ceb7f: add rax, rdi
    rax = v5368;

    // 0x1822ceb82: xor r8, r9
    r8 = t68;

    // 0x1822ceb85: imul r8, rdx
    r8 = t69;

    // 0x1822ceb93: mov r9, r15
    r9 = v4624;

    // 0x1822ceb96: xor r9, rdi
    r9 = t70;

    // 0x1822ceb99: imul r9, rdi
    r9 = t71;

    // 0x1822ceb9d: mov rcx, r9
    rcx = v5470;

    // 0x1822ceba0: shr rcx, 0x3c
    rcx = t72;

    // 0x1822ceba4: mov rdx, r9
    rdx = v5470;

    // 0x1822ceba7: shr rdx, 0x20
    rdx = t73;

    // 0x1822cebab: shr rdx, cl
    rdx = t74;

    // 0x1822cebae: xor rdx, r9
    rdx = t75;

    // 0x1822cebb1: imul rdx, rdi
    rdx = t76;

    // 0x1822cebb5: xor r8, rdx
    r8 = t77;

    // 0x1822cebc2: mov r9, r15
    r9 = v4624;

    // 0x1822cebc5: mov r12, r15
    r12 = v4624;

    // 0x1822cebc8: xor r9, rdi
    r9 = t78;

    // 0x1822cebcb: imul r9, rdi
    r9 = t79;

    // 0x1822cebcf: mov rcx, r9
    rcx = v5530;

    // 0x1822cebd2: shr rcx, 0x3c
    rcx = t80;

    // 0x1822cebd6: mov r10, r9
    r10 = v5530;

    // 0x1822cebd9: shr r10, 0x20
    r10 = t81;

    // 0x1822cebdd: shr r10, cl
    r10 = t82;

    // 0x1822cebea: xor rcx, r8
    rcx = t83;

    // 0x1822cebed: xor r10, r9
    r10 = t84;

    // 0x1822cebf0: imul r10, rdi
    r10 = t85;

    // 0x1822cebf4: xor r10, rdx
    r10 = t86;

    // 0x1822cec01: xor r8, r10
    r8 = t87;

    // 0x1822cec07: mov r15, qword ptr [rbp - 8]
    r15 = v2836;

    // 0x1822cec0e: mov r10, rax
    r10 = v5440;

    // 0x1822cec11: neg r10
    r10 = t88;

    // 0x1822cec1e: sub rdi, rax
    rdi = t89;

    // 0x1822cec2d: or r8, rcx
    r8 = t90;

    // 0x1822cec30: sete bl
    rbx = t91;

    // 0x1822cec3d: mov r9, r12
    r9 = v5521;

    // 0x1822cec40: xor r9, r8
    r9 = t92;

    // 0x1822cec43: imul r9, r8
    r9 = t93;

    // 0x1822cec47: mov rcx, r9
    rcx = v5663;

    // 0x1822cec4a: shr rcx, 0x3c
    rcx = t94;

    // 0x1822cec4e: mov r11, r9
    r11 = v5663;

    // 0x1822cec51: shr r11, 0x20
    r11 = t95;

    // 0x1822cec55: shr r11, cl
    r11 = t96;

    // 0x1822cec5b: xor r11, r9
    r11 = t97;

    // 0x1822cec5e: imul r11, r8
    r11 = t98;

    // 0x1822cec62: xor r11, rdx
    r11 = t99;

    // 0x1822cec78: sete r8b
    r8 = t100;

    // 0x1822cec82: mov rbx, r8
    rbx = v5733;

    // 0x1822cec96: mov r9, r12
    r9 = v5521;

    // 0x1822cec99: xor r9, r8
    r9 = t101;

    // 0x1822cec9c: imul r9, r8
    r9 = t102;

    // 0x1822ceca0: mov rcx, r9
    rcx = v5764;

    // 0x1822ceca3: shr rcx, 0x3c
    rcx = t103;

    // 0x1822ceca7: mov r11, r9
    r11 = v5764;

    // 0x1822cecaa: shr r11, 0x20
    r11 = t104;

    // 0x1822cecae: shr r11, cl
    r11 = t105;

    // 0x1822cecb1: xor r11, r9
    r11 = t106;

    // 0x1822cecb4: imul r11, r8
    r11 = t107;

    // 0x1822cecb8: xor r11, rdx
    r11 = t108;

    // 0x1822cecc5: add r8, r11
    r8 = t109;

    // 0x1822cecc8: mov rdx, r10
    rdx = v5608;

    // 0x1822ceccb: sub rdx, rdi
    rdx = v5821;

    // 0x1822cecce: add r8, rdx
    r8 = t110;

    // 0x1822cecd5: add rdi, r8
    rdi = v5839;

    // 0x1822cecd8: sub r10, rdi
    r10 = v5608;

    // 0x1822cece5: add r9, r10
    r9 = t111;

    // 0x1822cecf2: mov r15, qword ptr [rbp - 0x78]
    r15 = v4298;

    // 0x1822cecf6: mov rbx, r15
    rbx = v5871;

    // 0x1822cecf9: xor rbx, r10
    rbx = v5869;

    // 0x1822ced00: mov rcx, rbx
    rcx = v5882;

    // 0x1822ced07: mov r11, rbx
    r11 = v5882;

    // 0x1822ced1b: mov r13, r15
    r13 = v5871;

    // 0x1822ced1e: xor r13, r14
    r13 = v5911;

    // 0x1822ced25: mov rcx, r13
    rcx = v5922;

    // 0x1822ced2c: mov r12, r13
    r12 = v5922;

    // 0x1822ced5e: mov r14, r15
    r14 = v5871;

    // 0x1822ced61: xor r14, r10
    r14 = v5989;

    // 0x1822ced68: mov rcx, r14
    rcx = v6000;

    // 0x1822ced6f: mov r12, r14
    r12 = v6000;

    // 0x1822ced90: mov r13, qword ptr [rbp - 0x38]
    r13 = v3430;

    // 0x1822ced97: mov r14, qword ptr [rbp - 0x28]
    r14 = v3526;

    // 0x1822cedbd: mov r14, r15
    r14 = v5871;

    // 0x1822cedc0: xor r15, r10
    r15 = v6102;

    // 0x1822cedc7: mov rcx, r15
    rcx = v6113;

    // 0x1822cedce: mov r12, r15
    r12 = v6113;

    // 0x1822cedef: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3046;

    // 0x1822cedf3: mov r10, qword ptr [rbp - 0x30]
    r10 = v4340;

    // 0x1822cedf7: lea rcx, [r10 + rcx]
    rcx = v6170;

    // 0x1822cedfb: mov rcx, qword ptr [rsi + rcx]
    rcx = v3284;

    // 0x1822cee0d: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4559;

    // 0x1822cee27: mov rbx, rsi
    rbx = v6212;

    // 0x1822cee34: mov r10, r14
    r10 = v6104;

    // 0x1822cee37: xor r10, rsi
    r10 = v6221;

    // 0x1822cee3e: mov rcx, r10
    rcx = v6232;

    // 0x1822cee45: mov r14, r10
    r14 = v6232;

    // 0x1822cee60: add rdx, r14
    rdx = t112;

    // 0x1822cee63: sub rdx, r8
    rdx = v6290;

    // 0x1822cee66: sub rdx, r9
    rdx = v6298;

    // 0x1822cee73: add rcx, rdx
    rcx = t113;

    // 0x1822cee76: add rax, qword ptr [rbp - 0x98]
    rax = t114;

    // 0x1822cee7d: add rax, rdi
    rax = v6324;

    // 0x1822cee80: add rax, r9
    rax = v6332;

    // 0x1822cee8d: add rdx, rax
    rdx = t115;

    // 0x1822cee9b: add rdx, rcx
    rdx = v6350;

    // 0x1822ceeac: mov rdx, qword ptr [rbp - 0x80]
    rdx = v4982;

    // 0x1822ceeb0: imul r14, rdx
    r14 = t116;

    // 0x1822ceebe: add rax, r14
    rax = t117;

    // 0x1822ceec1: mov rsi, qword ptr [rbp - 0x50]
    rsi = v5172;

    // 0x1822ceec5: imul rax, rsi
    rax = v6402;

    // 0x1822ceed0: sub r14, rax
    r14 = t118;

    // 0x1822ceedd: add rax, r14
    rax = t119;

    // 0x1822ceee0: mov r11, qword ptr [rbp - 0x10]
    r11 = v5279;

    // 0x1822ceeef: sub r14, rax
    r14 = v6427;

    // 0x1822ceefc: add rcx, r14
    rcx = t120;

    // 0x1822ceeff: mov rax, qword ptr [rbp - 0x18]
    rax = v5626;

    // 0x1822cef0e: sub r14, rcx
    r14 = v6462;

    // 0x1822cef1b: add rcx, r14
    rcx = t121;

    // 0x1822cef1e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v5733;

    // 0x1822cef30: or r12, rax
    r12 = v6480;

    // 0x1822cef40: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3956;

    // 0x1822cef68: mov rax, qword ptr [rbp - 0x118]
    rax = v3018;

    // 0x1822cef6f: add rax, qword ptr [rbp - 0x88]
    rax = t122;

    // 0x1822cef76: mov rcx, rdx
    rcx = v6394;

    // 0x1822cef79: mov r13, rdx
    r13 = v6394;

    // 0x1822cef7c: or rcx, rsi
    rcx = t123;

    // 0x1822cef7f: or rcx, r11
    rcx = v6600;

    // 0x1822cef82: imul rax, rcx
    rax = t124;

    // 0x1822cef86: mov rsi, r10
    rsi = v6560;

    // 0x1822cef89: sub rsi, rax
    rsi = t125;

    // 0x1822cef90: mov r9, r12
    r9 = v6532;

    // 0x1822cef93: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4018;

    // 0x1822cef9a: sub rdx, rax
    rdx = t126;

    // 0x1822cef9d: sub rdx, rsi
    rdx = v6636;

    // 0x1822cefa0: add rax, rdi
    rax = t127;

    // 0x1822cefa3: add rax, rsi
    rax = v6652;

    // 0x1822cefa6: mov r12, qword ptr [rbp - 8]
    r12 = v6069;

    // 0x1822cefaa: or r12, rbx
    r12 = v6219;

    // 0x1822cefb1: add rax, rdx
    rax = v6660;

    // 0x1822cefb4: mov rsi, qword ptr [rbp - 0x68]
    rsi = v2673;

    // 0x1822cefb8: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6373;

    // 0x1822cefc3: mov rdx, qword ptr [rbp - 0x138]
    rdx = v3020;

    // 0x1822cefca: mov rax, qword ptr [rbp - 0x78]
    rax = v4298;

    // 0x1822cefd5: add rax, rdx
    rax = v6715;

    // 0x1822cefe6: mov r8, qword ptr [rbp - 0x140]
    r8 = v3033;

    // 0x1822cefed: imul rsi, r8
    rsi = t128;

    // 0x1822ceff1: mov rbx, qword ptr [rbp - 0x90]
    rbx = v3059;

    // 0x1822ceff8: sub r8, rbx
    r8 = t129;

    // 0x1822ceffb: imul r13, r8
    r13 = t130;

    // 0x1822cefff: lea rax, [rbx + r13]
    rax = t131;

    // 0x1822cf003: sub rdx, rax
    rdx = t132;

    // 0x1822cf006: mov r15, qword ptr [rbp - 0x50]
    r15 = v5172;

    // 0x1822cf00a: imul rdx, r15
    rdx = v6774;

    // 0x1822cf00e: add r13, rdx
    r13 = t133;

    // 0x1822cf011: add rdx, rax
    rdx = t134;

    // 0x1822cf014: sub r8, r13
    r8 = t135;

    // 0x1822cf01b: sub rsi, r13
    rsi = t136;

    // 0x1822cf01e: lea rax, [r8 + r13]
    rax = v6788;

    // 0x1822cf022: sub rsi, rbx
    rsi = t137;

    // 0x1822cf025: sub rsi, r8
    rsi = v6826;

    // 0x1822cf028: add rdx, r8
    rdx = v6796;

    // 0x1822cf02b: neg rax
    rax = t138;

    // 0x1822cf02e: mov rbx, r9
    rbx = v6632;

    // 0x1822cf035: sub rsi, rax
    rsi = v6834;

    // 0x1822cf038: add rdx, rax
    rdx = v6842;

    // 0x1822cf03f: add rdx, rsi
    rdx = v6872;

    // 0x1822cf042: mov r13, qword ptr [rbp - 0x68]
    r13 = v2673;

    // 0x1822cf04a: mov rax, qword ptr [rbp - 0x60]
    rax = v3046;

    // 0x1822cf04e: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v4315;

    // 0x1822cf055: sub rdx, rax
    rdx = t139;

    // 0x1822cf05c: add rdx, rax
    rdx = v6905;

    // 0x1822cf063: mov r11, qword ptr [rbp - 0x158]
    r11 = v2792;

    // 0x1822cf06a: mov r9, qword ptr [rbp - 0x150]
    r9 = v2962;

    // 0x1822cf071: add r11, r9
    r11 = t140;

    // 0x1822cf074: imul r11, rcx
    r11 = t141;

    // 0x1822cf086: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2934;

    // 0x1822cf0ae: mov rsi, rax
    rsi = v6977;

    // 0x1822cf0b1: sub rsi, r11
    rsi = t142;

    // 0x1822cf0bc: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6176;

    // 0x1822cf0c4: sub r8, r11
    r8 = t143;

    // 0x1822cf0c7: sub r8, rsi
    r8 = v7032;

    // 0x1822cf0ca: add r11, rdx
    r11 = t144;

    // 0x1822cf0cd: add r11, rsi
    r11 = v7048;

    // 0x1822cf0d4: add r11, r8
    r11 = v7056;

    // 0x1822cf0db: mov r13, qword ptr [rbp - 0x80]
    r13 = v4982;

    // 0x1822cf0df: mov rsi, r13
    rsi = v7087;

    // 0x1822cf0e2: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3163;

    // 0x1822cf0e9: imul rsi, rcx
    rsi = t145;

    // 0x1822cf0ed: sub r9, rsi
    r9 = t146;

    // 0x1822cf0f0: add r9, qword ptr [rbp - 0x30]
    r9 = v7097;

    // 0x1822cf0f4: imul r9, r15
    r9 = v7105;

    // 0x1822cf0f8: sub rcx, rsi
    rcx = t147;

    // 0x1822cf0fb: sub rcx, r9
    rcx = t148;

    // 0x1822cf0fe: sub rax, rsi
    rax = t149;

    // 0x1822cf101: add rsi, rdx
    rsi = t150;

    // 0x1822cf104: mov r8, rcx
    r8 = v7125;

    // 0x1822cf10c: sub rax, rcx
    rax = v7133;

    // 0x1822cf10f: sub rax, r9
    rax = t151;

    // 0x1822cf112: add rsi, r9
    rsi = t152;

    // 0x1822cf115: sub r8, rcx
    r8 = v7149;

    // 0x1822cf118: add rsi, rcx
    rsi = v7171;

    // 0x1822cf11f: sub r8, rax
    r8 = v7179;

    // 0x1822cf122: add rsi, rax
    rsi = v7187;

    // 0x1822cf125: mov r11, r12
    r11 = v6670;

    // 0x1822cf12c: add rsi, r8
    rsi = v7207;

    // 0x1822cf12f: mov r15, qword ptr [rbp - 0x68]
    r15 = v2673;

    // 0x1822cf137: mov rax, qword ptr [rbp - 0x100]
    rax = v4272;

    // 0x1822cf13e: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3059;

    // 0x1822cf145: sub rax, rcx
    rax = t153;

    // 0x1822cf14c: add rax, rcx
    rax = v7244;

    // 0x1822cf156: mov rax, qword ptr [rbp - 0x178]
    rax = v3072;

    // 0x1822cf15d: mov rcx, qword ptr [rbp - 0x108]
    rcx = v4285;

    // 0x1822cf164: sub rcx, rax
    rcx = t154;

    // 0x1822cf16b: add rcx, rax
    rcx = v7277;

    // 0x1822cf175: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3085;

    // 0x1822cf179: mov rax, qword ptr [rbp - 0x110]
    rax = v4259;

    // 0x1822cf180: sub rax, rcx
    rax = t155;

    // 0x1822cf187: add rax, rcx
    rax = v7312;

    // 0x1822cf191: mov rax, qword ptr [rbp - 0x40]
    rax = v2868;

    // 0x1822cf1ab: add rcx, rax
    rcx = v7347;

    // 0x1822cf1b5: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3976;

    // 0x1822cf1c0: mov r9, r13
    r9 = v7087;

    // 0x1822cf1c3: mov rax, r13
    rax = v7087;

    // 0x1822cf1c6: mov r13, qword ptr [rbp - 0x180]
    r13 = v3098;

    // 0x1822cf1cd: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3997;

    // 0x1822cf1d4: lea rcx, [rbx + r13]
    rcx = t156;

    // 0x1822cf1d8: imul rax, rcx
    rax = t157;

    // 0x1822cf1dc: sub rdx, rax
    rdx = t158;

    // 0x1822cf1e9: add rsi, rdx
    rsi = t159;

    // 0x1822cf1f6: imul r8, r13
    r8 = t160;

    // 0x1822cf1fa: add r8, rbx
    r8 = t161;

    // 0x1822cf1fd: mov r12, qword ptr [rbp - 0x50]
    r12 = v5172;

    // 0x1822cf201: imul rsi, r12
    rsi = v7423;

    // 0x1822cf205: sub r8, rax
    r8 = t162;

    // 0x1822cf208: add rax, rsi
    rax = t163;

    // 0x1822cf20b: sub r8, rsi
    r8 = t164;

    // 0x1822cf20e: sub rcx, rax
    rcx = t165;

    // 0x1822cf211: sub r10, rax
    r10 = t166;

    // 0x1822cf214: add rdi, rax
    rdi = t167;

    // 0x1822cf217: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5279;

    // 0x1822cf21f: sub r10, rcx
    r10 = v7483;

    // 0x1822cf222: sub r8, rcx
    r8 = v7467;

    // 0x1822cf225: add rdi, rcx
    rdi = v7491;

    // 0x1822cf22d: sub r8, r10
    r8 = v7513;

    // 0x1822cf230: add rdi, r10
    rdi = v7521;

    // 0x1822cf237: add rdi, r8
    rdi = v7541;

    // 0x1822cf24b: imul rdx, r9
    rdx = t168;

    // 0x1822cf24f: mov r13, qword ptr [rbp - 0x188]
    r13 = v3111;

    // 0x1822cf256: mov rax, qword ptr [rbp - 0x48]
    rax = v3085;

    // 0x1822cf25a: sub r13, rax
    r13 = t169;

    // 0x1822cf25d: imul r9, r13
    r9 = t170;

    // 0x1822cf261: add rax, r9
    rax = t171;

    // 0x1822cf264: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6176;

    // 0x1822cf268: sub rsi, rax
    rsi = t172;

    // 0x1822cf26b: imul rsi, r12
    rsi = v7604;

    // 0x1822cf26f: add r9, rsi
    r9 = t173;

    // 0x1822cf272: add rsi, rax
    rsi = t174;

    // 0x1822cf275: mov r11, rsi
    r11 = v7624;

    // 0x1822cf282: mov rax, qword ptr [rbp - 0x38]
    rax = v3430;

    // 0x1822cf291: or rax, qword ptr [rbp - 0x190]
    rax = v2898;

    // 0x1822cf298: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4818;

    // 0x1822cf29f: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5350;

    // 0x1822cf2a6: sub rdi, r10
    rdi = t175;

    // 0x1822cf2b3: add rsi, rdi
    rsi = t176;

    // 0x1822cf2b6: sub r13, r9
    r13 = t177;

    // 0x1822cf2b9: mov rdi, rbx
    rdi = v7499;

    // 0x1822cf2bc: or rax, rbx
    rax = v7499;

    // 0x1822cf2c7: add r9, rdi
    r9 = v7616;

    // 0x1822cf2ca: sub r13, rdi
    r13 = v7685;

    // 0x1822cf2cd: add r11, rdi
    r11 = v7632;

    // 0x1822cf2d0: neg r9
    r9 = t178;

    // 0x1822cf2d3: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6858;

    // 0x1822cf2db: sub r13, r9
    r13 = v7718;

    // 0x1822cf2de: add r11, r9
    r11 = v7726;

    // 0x1822cf2e1: mov r9, qword ptr [rbp - 8]
    r9 = v6670;

    // 0x1822cf2e9: add r11, r13
    r11 = v7756;

    // 0x1822cf2f3: or rax, rdi
    rax = v7742;

    // 0x1822cf30d: add rcx, qword ptr [rbp - 0x130]
    rcx = v3687;

    // 0x1822cf314: sub rcx, rax
    rcx = v7806;

    // 0x1822cf317: add rax, qword ptr [rbp - 0x120]
    rax = v3790;

    // 0x1822cf322: add rax, rcx
    rax = v7822;

    // 0x1822cf32c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6193;

    // 0x1822cf330: sub rdi, r10
    rdi = t179;

    // 0x1822cf333: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3005;

    // 0x1822cf33a: sub rdi, rsi
    rdi = v7855;

    // 0x1822cf33d: sub rdi, rcx
    rdi = t180;

    // 0x1822cf34a: add rax, rdi
    rax = t181;

    // 0x1822cf34d: add r10, rcx
    r10 = t182;

    // 0x1822cf350: mov rdi, rcx
    rdi = v7863;

    // 0x1822cf353: add r10, rsi
    r10 = v7891;

    // 0x1822cf360: add rcx, r10
    rcx = t183;

    // 0x1822cf367: add rcx, rax
    rcx = v7911;

    // 0x1822cf39e: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3230;

    // 0x1822cf3b5: add rcx, rax
    rcx = v7989;

    // 0x1822cf3bf: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v6517;

    // 0x1822cf3c6: sub r14, rcx
    r14 = v6497;

    // 0x1822cf3d3: add rax, r14
    rax = t184;

    // 0x1822cf3da: add rdx, rsi
    rdx = t185;

    // 0x1822cf3dd: add rdx, qword ptr [rbp - 0xc0]
    rdx = t186;

    // 0x1822cf3e4: add rdx, qword ptr [rbp - 0xb8]
    rdx = v8048;

    // 0x1822cf3eb: add rdx, qword ptr [rbp - 0xb0]
    rdx = v8056;

    // 0x1822cf3f2: add rdx, rcx
    rdx = v8064;

    // 0x1822cf3f5: add rdx, rax
    rdx = v8072;

    // 0x1822cf402: add rax, rdx
    rax = t187;

    // 0x1822cf405: add rax, qword ptr [rbp - 0x20]
    rax = t188;

    // 0x1822cf409: mov r12, r15
    r12 = v7229;

    // 0x1822cf413: pop rbp
    rbp = v2057;

    // 0x18221f34d: mov rsp, r12
    rsp = v8106;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v6681;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = v6731;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6884;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v6921;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v7068;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v7221;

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
    rdi = v7258;

    // 0x18221a282: movups xmm15, xmmword ptr [rsp + 0xe8]
    zmm15 = 0x0;

    // 0x18221a28b: movups xmm5, xmmword ptr [rsp + 0xf8]
    zmm5 = 0x0;

    // 0x18221a293: movups xmm3, xmmword ptr [rsp + 0x108]
    zmm3 = 0x0;

    // 0x18221a2a3: mov rsi, qword ptr [rsp + 0x120]
    rsi = v7293;

    // 0x18221a2ab: movups xmm10, xmmword ptr [rsp + 0x128]
    zmm10 = 0x0;

    // 0x18221a2b4: mov rbp, qword ptr [rsp + 0x138]
    rbp = v7328;

    // 0x18221a2bc: movups xmm4, xmmword ptr [rsp + 0x140]
    zmm4 = 0x0;

    // 0x18221a2c4: movups xmm2, xmmword ptr [rsp + 0x158]
    zmm2 = 0x0;

    // 0x18221a2cc: mov rcx, qword ptr [rsp + 0x168]
    rcx = v7553;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v7770;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v7834;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v8188;

    // 0x18005c632: mov rsi, rdx
    rsi = v8142;

    // 0x18005c635: imul rsi, r11
    rsi = t189;

    // 0x18005c639: mov rax, rsi
    rax = v8254;

    // 0x18005c63c: shr rax, 0x20
    rax = t190;

    // 0x18005c640: mov rcx, rsi
    rcx = v8254;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t191;

    // 0x18005c647: shr rax, cl
    rax = t192;

    // 0x18005c64a: xor rax, rsi
    rax = t193;

    // 0x18005c64d: imul rax, r11
    rax = t194;

    // 0x18005c651: xor rax, rdx
    rax = t195;

    // 0x18005c65e: imul rdx, rax
    rdx = t196;

    // 0x18005c66c: xor rcx, rdx
    rcx = t197;

    // 0x18005c67e: imul rax, rdx
    rax = t198;

    // 0x18005c68c: xor rsi, rax
    rsi = t199;

    // 0x18005c68f: mov r11, rcx
    r11 = v8309;

    // 0x18005c697: mov rax, r11
    rax = v8339;

    // 0x18005c69a: mul r10
    rax = t200;
    rdx = t201;

    // 0x18005c69d: div r8
    rax = t202;
    rdx = t203;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t204;
    *(uint8_t*)0x7fff001fee4e = t205;
    *(uint8_t*)0x7fff001fee4d = t206;
    *(uint8_t*)0x7fff001fee4c = t207;
    *(uint8_t*)0x7fff001fee4b = t208;
    *(uint8_t*)0x7fff001fee4a = t209;
    *(uint8_t*)0x7fff001fee49 = t210;
    *(uint64_t*)0x7fff001fee48 = v2056;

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
    *(uint8_t*)0x7fff001fee6f = t211;
    *(uint8_t*)0x7fff001fee6e = t212;
    *(uint8_t*)0x7fff001fee6d = t213;
    *(uint8_t*)0x7fff001fee6c = t214;
    *(uint8_t*)0x7fff001fee6b = t215;
    *(uint8_t*)0x7fff001fee6a = t216;
    *(uint8_t*)0x7fff001fee69 = t217;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t218;
    *(uint8_t*)0x7fff001fee76 = t219;
    *(uint8_t*)0x7fff001fee75 = t220;
    *(uint8_t*)0x7fff001fee74 = t221;
    *(uint8_t*)0x7fff001fee73 = t222;
    *(uint8_t*)0x7fff001fee72 = t223;
    *(uint8_t*)0x7fff001fee71 = t224;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t225;
    *(uint8_t*)0x7fff001fee7e = t226;
    *(uint8_t*)0x7fff001fee7d = t227;
    *(uint8_t*)0x7fff001fee7c = t228;
    *(uint8_t*)0x7fff001fee7b = t229;
    *(uint8_t*)0x7fff001fee7a = t230;
    *(uint8_t*)0x7fff001fee79 = t231;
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
    *(uint8_t*)0x7fff001fee97 = t232;
    *(uint8_t*)0x7fff001fee96 = t233;
    *(uint8_t*)0x7fff001fee95 = t234;
    *(uint8_t*)0x7fff001fee94 = t235;
    *(uint8_t*)0x7fff001fee93 = t236;
    *(uint8_t*)0x7fff001fee92 = t237;
    *(uint8_t*)0x7fff001fee91 = t238;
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
    *(uint8_t*)0x7fff001feeaf = t239;
    *(uint8_t*)0x7fff001feeae = t240;
    *(uint8_t*)0x7fff001feead = t241;
    *(uint8_t*)0x7fff001feeac = t242;
    *(uint8_t*)0x7fff001feeab = t243;
    *(uint8_t*)0x7fff001feeaa = t244;
    *(uint8_t*)0x7fff001feea9 = t245;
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
    *(uint8_t*)0x7fff001fef1f = t246;
    *(uint8_t*)0x7fff001fef1e = t247;
    *(uint8_t*)0x7fff001fef1d = t248;
    *(uint8_t*)0x7fff001fef1c = t249;
    *(uint8_t*)0x7fff001fef1b = t250;
    *(uint8_t*)0x7fff001fef1a = t251;
    *(uint8_t*)0x7fff001fef19 = t252;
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
    *(uint8_t*)0x7fff001fef5f = t253;
    *(uint8_t*)0x7fff001fef5e = t254;
    *(uint8_t*)0x7fff001fef5d = t255;
    *(uint8_t*)0x7fff001fef5c = t256;
    *(uint8_t*)0x7fff001fef5b = t257;
    *(uint8_t*)0x7fff001fef5a = t258;
    *(uint8_t*)0x7fff001fef59 = t259;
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
    *(uint8_t*)0x7fff001fef77 = t260;
    *(uint8_t*)0x7fff001fef76 = t261;
    *(uint8_t*)0x7fff001fef75 = t262;
    *(uint8_t*)0x7fff001fef74 = t263;
    *(uint8_t*)0x7fff001fef73 = t264;
    *(uint8_t*)0x7fff001fef72 = t265;
    *(uint8_t*)0x7fff001fef71 = t266;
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
    *(uint8_t*)0x7fff001fefa7 = t267;
    *(uint8_t*)0x7fff001fefa6 = t268;
    *(uint8_t*)0x7fff001fefa5 = t269;
    *(uint8_t*)0x7fff001fefa4 = t270;
    *(uint8_t*)0x7fff001fefa3 = t271;
    *(uint8_t*)0x7fff001fefa2 = t272;
    *(uint8_t*)0x7fff001fefa1 = t273;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t274;
    *(uint8_t*)0x7fff001fefae = t275;
    *(uint8_t*)0x7fff001fefad = t276;
    *(uint8_t*)0x7fff001fefac = t277;
    *(uint8_t*)0x7fff001fefab = t278;
    *(uint8_t*)0x7fff001fefaa = t279;
    *(uint8_t*)0x7fff001fefa9 = t280;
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
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t204;
    *(uint8_t*)0x7fff001fee26 = t205;
    *(uint8_t*)0x7fff001fee25 = t206;
    *(uint8_t*)0x7fff001fee24 = t207;
    *(uint8_t*)0x7fff001fee23 = t208;
    *(uint8_t*)0x7fff001fee22 = t209;
    *(uint8_t*)0x7fff001fee21 = t210;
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

    // 0x18221e7b7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182257ae3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182257af4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822ce315: push rbp
    *(uint8_t*)0x7fff001fee37 = t260;
    *(uint8_t*)0x7fff001fee36 = t261;
    *(uint8_t*)0x7fff001fee35 = t262;
    *(uint8_t*)0x7fff001fee34 = t263;
    *(uint8_t*)0x7fff001fee33 = t264;
    *(uint8_t*)0x7fff001fee32 = t265;
    *(uint8_t*)0x7fff001fee31 = t266;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822ce33a: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t281;
    *(uint8_t*)0x7fff001fecde = t282;
    *(uint8_t*)0x7fff001fecdd = t283;
    *(uint8_t*)0x7fff001fecdc = t284;
    *(uint8_t*)0x7fff001fecdb = t285;
    *(uint8_t*)0x7fff001fecda = t286;
    *(uint8_t*)0x7fff001fecd9 = t287;
    *(uint64_t*)0x7fff001fecd8 = v2792;

    // 0x1822ce34d: cmp r11, rax
    *(bytes<0>*)<sym> = 0xf7980ee934a76d0e;

    // 0x1822ce360: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x2f8645862847cd0;

    // 0x1822ce367: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v2855;

    // 0x1822ce373: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v2868;

    // 0x1822ce384: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x2f8645862847ccf;

    // 0x1822ce38b: mov qword ptr [rbp - 0x190], r15
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v2898;

    // 0x1822ce398: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2913;

    // 0x1822ce3a9: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x9d;
    *(uint8_t*)0x7fff001fecc6 = 0x34;
    *(uint8_t*)0x7fff001fecc5 = 0x19;
    *(uint8_t*)0x7fff001fecc4 = 0xb0;
    *(uint8_t*)0x7fff001fecc3 = 0x54;
    *(uint8_t*)0x7fff001fecc2 = 0x74;
    *(uint8_t*)0x7fff001fecc1 = 0xf7;
    *(uint64_t*)0x7fff001fecc0 = v2934;

    // 0x1822ce3c3: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x8;
    *(uint8_t*)0x7fff001fece6 = 0xc1;
    *(uint8_t*)0x7fff001fece5 = 0x32;
    *(uint8_t*)0x7fff001fece4 = 0xa;
    *(uint8_t*)0x7fff001fece3 = 0x3c;
    *(uint8_t*)0x7fff001fece2 = 0x42;
    *(uint8_t*)0x7fff001fece1 = 0x46;
    *(uint64_t*)0x7fff001fece0 = v2962;

    // 0x1822ce3cd: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v2836;

    // 0x1822ce3d9: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0xee;
    *(uint8_t*)0x7fff001fed9e = 0xfb;
    *(uint8_t*)0x7fff001fed9d = 0x6;
    *(uint8_t*)0x7fff001fed9c = 0xa9;
    *(uint8_t*)0x7fff001fed9b = 0x1a;
    *(uint8_t*)0x7fff001fed9a = 0xac;
    *(uint8_t*)0x7fff001fed99 = 0xcb;
    *(uint64_t*)0x7fff001fed98 = v3005;

    // 0x1822ce3ea: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x60;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x4;
    *(uint64_t*)0x7fff001fecf8 = v3020;

    // 0x1822ce3f6: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t288;
    *(uint8_t*)0x7fff001fecf6 = t289;
    *(uint8_t*)0x7fff001fecf5 = t290;
    *(uint8_t*)0x7fff001fecf4 = t291;
    *(uint8_t*)0x7fff001fecf3 = t292;
    *(uint8_t*)0x7fff001fecf2 = t293;
    *(uint8_t*)0x7fff001fecf1 = t294;
    *(uint64_t*)0x7fff001fecf0 = v3033;

    // 0x1822ce402: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t295;
    *(uint8_t*)0x7fff001fedd6 = t296;
    *(uint8_t*)0x7fff001fedd5 = t297;
    *(uint8_t*)0x7fff001fedd4 = t298;
    *(uint8_t*)0x7fff001fedd3 = t299;
    *(uint8_t*)0x7fff001fedd2 = t300;
    *(uint8_t*)0x7fff001fedd1 = t301;
    *(uint64_t*)0x7fff001fedd0 = v3046;

    // 0x1822ce40e: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t302;
    *(uint8_t*)0x7fff001feda6 = t303;
    *(uint8_t*)0x7fff001feda5 = t304;
    *(uint8_t*)0x7fff001feda4 = t305;
    *(uint8_t*)0x7fff001feda3 = t306;
    *(uint8_t*)0x7fff001feda2 = t307;
    *(uint8_t*)0x7fff001feda1 = t308;
    *(uint64_t*)0x7fff001feda0 = v3059;

    // 0x1822ce41d: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t309;
    *(uint8_t*)0x7fff001fecbe = t310;
    *(uint8_t*)0x7fff001fecbd = t311;
    *(uint8_t*)0x7fff001fecbc = t312;
    *(uint8_t*)0x7fff001fecbb = t313;
    *(uint8_t*)0x7fff001fecba = t314;
    *(uint8_t*)0x7fff001fecb9 = t315;
    *(uint64_t*)0x7fff001fecb8 = v3072;

    // 0x1822ce42c: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t316;
    *(uint8_t*)0x7fff001fedee = t317;
    *(uint8_t*)0x7fff001feded = t318;
    *(uint8_t*)0x7fff001fedec = t319;
    *(uint8_t*)0x7fff001fedeb = t320;
    *(uint8_t*)0x7fff001fedea = t321;
    *(uint8_t*)0x7fff001fede9 = t322;
    *(uint64_t*)0x7fff001fede8 = v3085;

    // 0x1822ce438: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t323;
    *(uint8_t*)0x7fff001fecb6 = t324;
    *(uint8_t*)0x7fff001fecb5 = t325;
    *(uint8_t*)0x7fff001fecb4 = t326;
    *(uint8_t*)0x7fff001fecb3 = t327;
    *(uint8_t*)0x7fff001fecb2 = t328;
    *(uint8_t*)0x7fff001fecb1 = t329;
    *(uint64_t*)0x7fff001fecb0 = v3098;

    // 0x1822ce447: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t330;
    *(uint8_t*)0x7fff001fecae = t331;
    *(uint8_t*)0x7fff001fecad = t332;
    *(uint8_t*)0x7fff001fecac = t333;
    *(uint8_t*)0x7fff001fecab = t334;
    *(uint8_t*)0x7fff001fecaa = t335;
    *(uint8_t*)0x7fff001feca9 = t336;
    *(uint64_t*)0x7fff001feca8 = v3111;

    // 0x1822ce456: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v3124;

    // 0x1822ce485: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t337;
    *(uint8_t*)0x7fff001fecce = t338;
    *(uint8_t*)0x7fff001feccd = t339;
    *(uint8_t*)0x7fff001feccc = t340;
    *(uint8_t*)0x7fff001feccb = t341;
    *(uint8_t*)0x7fff001fecca = t342;
    *(uint8_t*)0x7fff001fecc9 = t343;
    *(uint64_t*)0x7fff001fecc8 = v3163;

    // 0x1822ce490: cmp r9, r8
    *(bytes<0>*)<sym> = v3156;

    // 0x1822ce4c7: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x37;
    *(uint64_t*)0x18 = v3240;

    // 0x1822ce4e8: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t344;
    *(uint8_t*)0x7fff001fed1e = t345;
    *(uint8_t*)0x7fff001fed1d = t346;
    *(uint8_t*)0x7fff001fed1c = t347;
    *(uint8_t*)0x7fff001fed1b = t348;
    *(uint8_t*)0x7fff001fed1a = t349;
    *(uint8_t*)0x7fff001fed19 = t350;
    *(uint64_t*)0x7fff001fed18 = v3018;

    // 0x1822ce4f6: mov qword ptr [rdx + rdi], rsi
    *(uint8_t*)0x7 = 0xc6;
    *(uint8_t*)0x6 = 0x65;
    *(uint8_t*)0x5 = 0xf8;
    *(uint8_t*)0x4 = 0xec;
    *(uint8_t*)0x3 = 0x99;
    *(uint8_t*)0x2 = 0xd7;
    *(uint8_t*)0x1 = 0x7e;
    *(uint64_t*)0x0 = v3284;

    // 0x1822ce534: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x17;
    *(uint8_t*)0x7fff001fecee = 0x28;
    *(uint8_t*)0x7fff001feced = 0xde;
    *(uint8_t*)0x7fff001fecec = 0x88;
    *(uint8_t*)0x7fff001feceb = 0x57;
    *(uint8_t*)0x7fff001fecea = 0x78;
    *(uint8_t*)0x7fff001fece9 = 0x32;
    *(uint64_t*)0x7fff001fece8 = v3387;

    // 0x1822ce552: mov qword ptr [r8 + rdx], rsi
    *(uint8_t*)0x1821d3797 = 0x0;
    *(uint8_t*)0x1821d3796 = 0x0;
    *(uint8_t*)0x1821d3795 = 0x0;
    *(uint8_t*)0x1821d3794 = 0x0;
    *(uint8_t*)0x1821d3793 = 0xe;
    *(uint8_t*)0x1821d3792 = 0x14;
    *(uint8_t*)0x1821d3791 = 0xf6;
    *(uint64_t*)0x1821d3790 = v3407;

    // 0x1822ce5b8: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xd16d182cef3ca526;

    // 0x1822ce5f2: cmp rbx, r10
    *(bytes<0>*)<sym> = 0xf8;

    // 0x1822ce603: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xbd;
    *(uint64_t*)0x7fff001fecd0 = v3230;

    // 0x1822ce647: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xff;
    *(uint8_t*)0x7fff001fed06 = 0xff;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x54;
    *(uint8_t*)0x7fff001fed02 = 0x72;
    *(uint8_t*)0x7fff001fed01 = 0xd7;
    *(uint64_t*)0x7fff001fed00 = v3687;

    // 0x1822ce655: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0xff;
    *(uint8_t*)0x7fff001fed0e = 0xff;
    *(uint8_t*)0x7fff001fed0d = 0xff;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x54;
    *(uint8_t*)0x7fff001fed0a = 0x72;
    *(uint8_t*)0x7fff001fed09 = 0xd7;
    *(uint64_t*)0x7fff001fed08 = v3708;

    // 0x1822ce66d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x65;
    *(uint8_t*)0x7fff001fedfe = 0xf9;
    *(uint8_t*)0x7fff001fedfd = 0x62;
    *(uint8_t*)0x7fff001fedfc = 0x2e;
    *(uint8_t*)0x7fff001fedfb = 0x8d;
    *(uint8_t*)0x7fff001fedfa = 0xdf;
    *(uint8_t*)0x7fff001fedf9 = 0xe0;
    *(uint64_t*)0x7fff001fedf8 = v3430;

    // 0x1822ce677: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x7f;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x1f;
    *(uint8_t*)0x7fff001fedc9 = 0xee;
    *(uint64_t*)0x7fff001fedc8 = v2673;

    // 0x1822ce695: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xab;
    *(uint8_t*)0x7fff001fed12 = 0x8d;
    *(uint8_t*)0x7fff001fed11 = 0x28;
    *(uint64_t*)0x7fff001fed10 = v3790;

    // 0x1822ce6b0: mov qword ptr [r11 + rsi], rbx
    *(uint8_t*)0x1821d379f = 0x0;
    *(uint8_t*)0x1821d379e = 0x0;
    *(uint8_t*)0x1821d379d = 0x0;
    *(uint8_t*)0x1821d379c = 0x0;
    *(uint8_t*)0x1821d379b = 0xab;
    *(uint8_t*)0x1821d379a = 0x8d;
    *(uint8_t*)0x1821d3799 = 0x28;
    *(uint64_t*)0x1821d3798 = v3821;

    // 0x1822ce6be: cmp r11, r10
    *(bytes<0>*)<sym> = 0x118;

    // 0x1822ce6e5: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x2064cb000;

    // 0x1822ce70a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x57;
    *(uint8_t*)0x7fff001fed46 = 0xe5;
    *(uint8_t*)0x7fff001fed45 = 0x4a;
    *(uint8_t*)0x7fff001fed44 = 0xf7;
    *(uint8_t*)0x7fff001fed43 = 0x21;
    *(uint8_t*)0x7fff001fed42 = 0x8d;
    *(uint8_t*)0x7fff001fed41 = 0xfa;
    *(uint64_t*)0x7fff001fed40 = v3956;

    // 0x1822ce718: mov qword ptr [rbp - 0x70], r13
    *(uint8_t*)0x7fff001fedc7 = 0xa8;
    *(uint8_t*)0x7fff001fedc6 = 0x1a;
    *(uint8_t*)0x7fff001fedc5 = 0x35;
    *(uint8_t*)0x7fff001fedc4 = 0x9;
    *(uint8_t*)0x7fff001fedc3 = 0xde;
    *(uint8_t*)0x7fff001fedc2 = 0x52;
    *(uint8_t*)0x7fff001fedc1 = 0x15;
    *(uint64_t*)0x7fff001fedc0 = v3976;

    // 0x1822ce729: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x17;
    *(uint8_t*)0x7fff001fedae = 0x3e;
    *(uint8_t*)0x7fff001fedad = 0xce;
    *(uint8_t*)0x7fff001fedac = 0x8;
    *(uint8_t*)0x7fff001fedab = 0xc3;
    *(uint8_t*)0x7fff001fedaa = 0x80;
    *(uint8_t*)0x7fff001feda9 = 0x39;
    *(uint64_t*)0x7fff001feda8 = v3997;

    // 0x1822ce737: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = 0x17;
    *(uint8_t*)0x7fff001fed3e = 0x3e;
    *(uint8_t*)0x7fff001fed3d = 0xce;
    *(uint8_t*)0x7fff001fed3c = 0x8;
    *(uint8_t*)0x7fff001fed3b = 0xc3;
    *(uint8_t*)0x7fff001fed3a = 0x80;
    *(uint8_t*)0x7fff001fed39 = 0x39;
    *(uint64_t*)0x7fff001fed38 = v4018;

    // 0x1822ce74e: cmp r10, r11
    *(bytes<0>*)<sym> = 0x2064cb000;

    // 0x1822ce772: cmp r11, rbx
    *(bytes<0>*)<sym> = 0x2064cb000;

    // 0x1822ce796: cmp rbx, r14
    *(bytes<0>*)<sym> = 0x2064cb000;

    // 0x1822ce7bb: cmp r12, r14
    *(bytes<0>*)<sym> = 0x2064cb000;

    // 0x1822ce7d3: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v4259;

    // 0x1822ce7de: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v4272;

    // 0x1822ce7e9: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v4285;

    // 0x1822ce7f4: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v4298;

    // 0x1822ce800: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v4315;

    // 0x1822ce818: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v4340;

    // 0x1822ce829: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x2064cb000;

    // 0x1822ce873: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v3526;

    // 0x1822ce87b: cmp rdx, rdi
    *(bytes<0>*)<sym> = 0x2064cb000;

    // 0x1822ce89f: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t351;
    *(uint8_t*)0x7fff001fee16 = t352;
    *(uint8_t*)0x7fff001fee15 = t353;
    *(uint8_t*)0x7fff001fee14 = t354;
    *(uint8_t*)0x7fff001fee13 = t355;
    *(uint8_t*)0x7fff001fee12 = t356;
    *(uint8_t*)0x7fff001fee11 = t357;
    *(uint64_t*)0x7fff001fee10 = v4559;

    // 0x1822ce97d: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t358;
    *(uint8_t*)0x7fff001fed56 = t359;
    *(uint8_t*)0x7fff001fed55 = t360;
    *(uint8_t*)0x7fff001fed54 = t361;
    *(uint8_t*)0x7fff001fed53 = t362;
    *(uint8_t*)0x7fff001fed52 = t363;
    *(uint8_t*)0x7fff001fed51 = t364;
    *(uint64_t*)0x7fff001fed50 = v4818;

    // 0x1822ce9d4: cmp r10, rcx
    *(bytes<0>*)<sym> = t365;

    // 0x1822cea03: and eax, ebx
    *(bytes<0>*)<sym> = t366;

    // 0x1822cea05: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t367;
    *(uint8_t*)0x7fff001fedb6 = t368;
    *(uint8_t*)0x7fff001fedb5 = t369;
    *(uint8_t*)0x7fff001fedb4 = t370;
    *(uint8_t*)0x7fff001fedb3 = t371;
    *(uint8_t*)0x7fff001fedb2 = t372;
    *(uint8_t*)0x7fff001fedb1 = t373;
    *(uint64_t*)0x7fff001fedb0 = v4982;

    // 0x1822ceaa9: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v5172;

    // 0x1822ceaf3: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7dac45a0ea55d6bc;

    // 0x1822ceb06: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5279;

    // 0x1822ceb39: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x11;
    *(uint8_t*)0x7fff001fed5e = 0x51;
    *(uint8_t*)0x7fff001fed5d = 0xc2;
    *(uint8_t*)0x7fff001fed5c = 0xb2;
    *(uint8_t*)0x7fff001fed5b = 0x74;
    *(uint8_t*)0x7fff001fed5a = 0x92;
    *(uint8_t*)0x7fff001fed59 = 0x55;
    *(uint64_t*)0x7fff001fed58 = v5350;

    // 0x1822cec25: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5626;

    // 0x1822cec6f: cmp r11, rcx
    *(bytes<0>*)<sym> = t374;

    // 0x1822cec85: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5733;

    // 0x1822ceda2: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v6069;

    // 0x1822cedec: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x742b1f2a378a720a;

    // 0x1822cedff: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0xc6;
    *(uint8_t*)0x7fff001fee0e = 0x65;
    *(uint8_t*)0x7fff001fee0d = 0xf8;
    *(uint8_t*)0x7fff001fee0c = 0xec;
    *(uint8_t*)0x7fff001fee0b = 0x99;
    *(uint8_t*)0x7fff001fee0a = 0xd7;
    *(uint8_t*)0x7fff001fee09 = 0x7e;
    *(uint64_t*)0x7fff001fee08 = v6176;

    // 0x1822cee15: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6193;

    // 0x1822cee59: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xbb;
    *(uint8_t*)0x7fff001fed66 = 0x96;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0xba;
    *(uint8_t*)0x7fff001fed63 = 0xa4;
    *(uint8_t*)0x7fff001fed62 = 0xca;
    *(uint8_t*)0x7fff001fed61 = 0x7e;
    *(uint64_t*)0x7fff001fed60 = v6272;

    // 0x1822cee94: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v6219;

    // 0x1822cee9e: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t375;
    *(uint8_t*)0x7fff001fee16 = t376;
    *(uint8_t*)0x7fff001fee15 = t377;
    *(uint8_t*)0x7fff001fee14 = t378;
    *(uint8_t*)0x7fff001fee13 = t379;
    *(uint8_t*)0x7fff001fee12 = t380;
    *(uint8_t*)0x7fff001fee11 = t381;
    *(uint64_t*)0x7fff001fee10 = v6373;

    // 0x1822ceec9: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t382;
    *(uint8_t*)0x7fff001fed76 = t383;
    *(uint8_t*)0x7fff001fed75 = t384;
    *(uint8_t*)0x7fff001fed74 = t385;
    *(uint8_t*)0x7fff001fed73 = t386;
    *(uint8_t*)0x7fff001fed72 = t387;
    *(uint8_t*)0x7fff001fed71 = t388;
    *(uint64_t*)0x7fff001fed70 = v6412;

    // 0x1822ceee8: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v6447;

    // 0x1822cef07: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v6482;

    // 0x1822cef29: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v6517;

    // 0x1822cefbc: mov qword ptr [rsi], rdx
    *(uint8_t*)0x7fff001fee47 = t389;
    *(uint8_t*)0x7fff001fee46 = t390;
    *(uint8_t*)0x7fff001fee45 = t391;
    *(uint8_t*)0x7fff001fee44 = t392;
    *(uint8_t*)0x7fff001fee43 = t393;
    *(uint8_t*)0x7fff001fee42 = t394;
    *(uint8_t*)0x7fff001fee41 = t395;
    *(uint64_t*)0x7fff001fee40 = v6691;

    // 0x1822cefbf: mov qword ptr [rsi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t396;
    *(uint8_t*)0x7fff001fee4e = t397;
    *(uint8_t*)0x7fff001fee4d = t398;
    *(uint8_t*)0x7fff001fee4c = t399;
    *(uint8_t*)0x7fff001fee4b = t400;
    *(uint8_t*)0x7fff001fee4a = t401;
    *(uint8_t*)0x7fff001fee49 = t402;
    *(uint64_t*)0x7fff001fee48 = v6681;

    // 0x1822cefd8: mov qword ptr [rsi + 0x10], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x60;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x4;
    *(uint64_t*)0x7fff001fee50 = v6731;

    // 0x1822cf046: mov qword ptr [r13 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t403;
    *(uint8_t*)0x7fff001fee76 = t404;
    *(uint8_t*)0x7fff001fee75 = t405;
    *(uint8_t*)0x7fff001fee74 = t406;
    *(uint8_t*)0x7fff001fee73 = t407;
    *(uint8_t*)0x7fff001fee72 = t408;
    *(uint8_t*)0x7fff001fee71 = t409;
    *(uint64_t*)0x7fff001fee70 = v6884;

    // 0x1822cf05f: mov qword ptr [r13 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t410;
    *(uint8_t*)0x7fff001fee7e = t411;
    *(uint8_t*)0x7fff001fee7d = t412;
    *(uint8_t*)0x7fff001fee7c = t413;
    *(uint8_t*)0x7fff001fee7b = t414;
    *(uint8_t*)0x7fff001fee7a = t415;
    *(uint8_t*)0x7fff001fee79 = t416;
    *(uint64_t*)0x7fff001fee78 = v6921;

    // 0x1822cf0b8: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6858;

    // 0x1822cf0d7: mov qword ptr [r13 + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v7068;

    // 0x1822cf133: mov qword ptr [r15 + 0x68], rsi
    *(uint8_t*)0x7fff001feeaf = t424;
    *(uint8_t*)0x7fff001feeae = t425;
    *(uint8_t*)0x7fff001feead = t426;
    *(uint8_t*)0x7fff001feeac = t427;
    *(uint8_t*)0x7fff001feeab = t428;
    *(uint8_t*)0x7fff001feeaa = t429;
    *(uint8_t*)0x7fff001feea9 = t430;
    *(uint64_t*)0x7fff001feea8 = v7221;

    // 0x1822cf14f: mov qword ptr [r15 + 0xd8], rax
    *(uint8_t*)0x7fff001fef1f = t431;
    *(uint8_t*)0x7fff001fef1e = t432;
    *(uint8_t*)0x7fff001fef1d = t433;
    *(uint8_t*)0x7fff001fef1c = t434;
    *(uint8_t*)0x7fff001fef1b = t435;
    *(uint8_t*)0x7fff001fef1a = t436;
    *(uint8_t*)0x7fff001fef19 = t437;
    *(uint64_t*)0x7fff001fef18 = v7258;

    // 0x1822cf16e: mov qword ptr [r15 + 0x118], rcx
    *(uint8_t*)0x7fff001fef5f = t438;
    *(uint8_t*)0x7fff001fef5e = t439;
    *(uint8_t*)0x7fff001fef5d = t440;
    *(uint8_t*)0x7fff001fef5c = t441;
    *(uint8_t*)0x7fff001fef5b = t442;
    *(uint8_t*)0x7fff001fef5a = t443;
    *(uint8_t*)0x7fff001fef59 = t444;
    *(uint64_t*)0x7fff001fef58 = v7293;

    // 0x1822cf18a: mov qword ptr [r15 + 0x130], rax
    *(uint8_t*)0x7fff001fef77 = t445;
    *(uint8_t*)0x7fff001fef76 = t446;
    *(uint8_t*)0x7fff001fef75 = t447;
    *(uint8_t*)0x7fff001fef74 = t448;
    *(uint8_t*)0x7fff001fef73 = t449;
    *(uint8_t*)0x7fff001fef72 = t450;
    *(uint8_t*)0x7fff001fef71 = t451;
    *(uint64_t*)0x7fff001fef70 = v7328;

    // 0x1822cf1a7: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6670;

    // 0x1822cf1ae: mov qword ptr [r15 + 0x148], rcx
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x7f;
    *(uint8_t*)0x7fff001fef8c = 0xff;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x1f;
    *(uint8_t*)0x7fff001fef89 = 0xf0;
    *(uint64_t*)0x7fff001fef88 = v7370;

    // 0x1822cf23a: mov qword ptr [r15 + 0x160], rdi
    *(uint8_t*)0x7fff001fefa7 = t452;
    *(uint8_t*)0x7fff001fefa6 = t453;
    *(uint8_t*)0x7fff001fefa5 = t454;
    *(uint8_t*)0x7fff001fefa4 = t455;
    *(uint8_t*)0x7fff001fefa3 = t456;
    *(uint8_t*)0x7fff001fefa2 = t457;
    *(uint8_t*)0x7fff001fefa1 = t458;
    *(uint64_t*)0x7fff001fefa0 = v7553;

    // 0x1822cf2ec: mov qword ptr [r15 + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t459;
    *(uint8_t*)0x7fff001fefae = t460;
    *(uint8_t*)0x7fff001fefad = t461;
    *(uint8_t*)0x7fff001fefac = t462;
    *(uint8_t*)0x7fff001fefab = t463;
    *(uint8_t*)0x7fff001fefaa = t464;
    *(uint8_t*)0x7fff001fefa9 = t465;
    *(uint64_t*)0x7fff001fefa8 = v7770;

    // 0x1822cf325: mov qword ptr [r15 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0xab;
    *(uint8_t*)0x7fff001fefca = 0x8d;
    *(uint8_t*)0x7fff001fefc9 = 0x28;
    *(uint64_t*)0x7fff001fefc8 = v7834;

    // 0x1822cf36a: mov qword ptr [r15 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t466;
    *(uint8_t*)0x7fff001fefde = t467;
    *(uint8_t*)0x7fff001fefdd = t468;
    *(uint8_t*)0x7fff001fefdc = t469;
    *(uint8_t*)0x7fff001fefdb = t470;
    *(uint8_t*)0x7fff001fefda = t471;
    *(uint8_t*)0x7fff001fefd9 = t472;
    *(uint64_t*)0x7fff001fefd8 = v7923;

    // 0x1822cf37e: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7944;

    // 0x1822cf3b8: mov qword ptr [r15 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7997;

    // 0x18221f350: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x21;
    *(uint8_t*)0x7fff001fee39 = 0xf3;
    *(uint64_t*)0x7fff001fee38 = 0x18221f355;

    // 0x18221f35d: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x21;
    *(uint8_t*)0x7fff001feff9 = 0xf3;
    *(uint64_t*)0x7fff001feff8 = 0x18221f362;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t473;
    *(uint8_t*)0x7fff001feff6 = t474;
    *(uint8_t*)0x7fff001feff5 = t475;
    *(uint8_t*)0x7fff001feff4 = t476;
    *(uint8_t*)0x7fff001feff3 = t477;
    *(uint8_t*)0x7fff001feff2 = t478;
    *(uint8_t*)0x7fff001feff1 = t479;
    *(uint64_t*)0x7fff001feff0 = v8178;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t480;
    *(uint8_t*)0x7fff001fefee = t481;
    *(uint8_t*)0x7fff001fefed = t482;
    *(uint8_t*)0x7fff001fefec = t483;
    *(uint8_t*)0x7fff001fefeb = t484;
    *(uint8_t*)0x7fff001fefea = t485;
    *(uint8_t*)0x7fff001fefe9 = t486;
    *(uint64_t*)0x7fff001fefe8 = v8168;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t487;
    *(uint8_t*)0x7fff001fefe6 = t488;
    *(uint8_t*)0x7fff001fefe5 = t489;
    *(uint8_t*)0x7fff001fefe4 = t490;
    *(uint8_t*)0x7fff001fefe3 = t491;
    *(uint8_t*)0x7fff001fefe2 = t492;
    *(uint8_t*)0x7fff001fefe1 = t493;
    *(uint64_t*)0x7fff001fefe0 = v8134;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v8190;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t494;
```
