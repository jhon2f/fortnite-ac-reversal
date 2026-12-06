# Devirtualized pseudocode — chain driver_14040988c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040988c` |
| seed | `0x38a7a01b8c43b727` |
| insns_emulated | `3773` |
| expected_insns | `1107` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a20` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1071 |
| raw mem_writes | 6502 |
| stmts after lifting | 2523 |
| constant-only writes before fold | 1176 |
| constant-only writes after fold  | 1176 |
| byte-stores coalesced | 137 |
| stmts killed by DCE | 637 |
| CSE duplicate RHS avoided | 97 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.58 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a22
```

## CSE common sub-expressions

```
    t1 = (v4198 ^ v4194)
    t2 = (v4200 * v4194)
    t3 = (v4211 >> 0x3c)
    t4 = (v4220 >> 0x20)
    t5 = (v4222 >> (zext<64>(extract<7:0>(v4213)) & 0x3f))
    t6 = (v4229 ^ v4207)
    t7 = (v4265 * v4194)
    t8 = (v4278 ^ v4276)
    t9 = (v4282 * v4276)
   t10 = (v4293 >> 0x3c)
   t11 = (v4302 >> 0x20)
   t12 = (v4304 >> (zext<64>(extract<7:0>(v4295)) & 0x3f))
   t13 = (v4196 ^ v4318)
   t14 = (v4320 * v4318)
   t15 = (v4331 >> 0x3c)
   t16 = (v4340 >> 0x20)
   t17 = (v4342 >> (zext<64>(extract<7:0>(v4333)) & 0x3f))
   t18 = (v4311 ^ v4289)
   t19 = (v4356 * v4276)
   t20 = (v4349 ^ v4327)
   t21 = (v4367 * v4318)
   t22 = (v4374 ^ v4272)
   t23 = (v4385 ^ v4378)
   t24 = (v4396 ^ v4394)
   t25 = (v4398 * v4394)
   t26 = (v4409 >> 0x3c)
   t27 = (v4418 >> 0x20)
   t28 = (v4420 >> (zext<64>(extract<7:0>(v4411)) & 0x3f))
   t29 = (v4427 ^ v4405)
   t30 = (v4434 * v4394)
   t31 = (v4441 ^ v4272)
   t32 = (v4452 ^ v4445)
   t33 = (v4363 ^ v4272)
   t34 = (v4569 + v4551)
   t35 = (v4454 | v4387)
   t36 = concat(0x0, ((v4591 == 1) ? 0x1 : 0x0))
   t37 = (v4280 ^ v4595)
   t38 = (v4597 * v4595)
   t39 = (v4608 >> 0x3c)
   t40 = (v4617 >> 0x20)
   t41 = (v4619 >> (zext<64>(extract<7:0>(v4610)) & 0x3f))
   t42 = (v4626 ^ v4604)
   t43 = (v4646 * v4595)
   t44 = (v4653 ^ v4272)
   t45 = concat(0x0, ((v4679 == 1) ? 0x1 : 0x0))
   t46 = (v4689 ^ v4685)
   t47 = (v4691 * v4685)
   t48 = (v4702 >> 0x3c)
   t49 = (v4711 >> 0x20)
   t50 = (v4713 >> (zext<64>(extract<7:0>(v4704)) & 0x3f))
   t51 = zext<?>(v4727)
   t52 = (v4720 ^ v4698)
   t53 = (v4746 * v4685)
   t54 = (v4759 ^ v4757)
   t55 = (v4761 * v4757)
   t56 = (v4772 >> 0x3c)
   t57 = (v4781 >> 0x20)
   t58 = (v4783 >> (zext<64>(extract<7:0>(v4774)) & 0x3f))
   t59 = (v4790 ^ v4768)
   t60 = (v4797 * v4757)
   t61 = (v4804 ^ v4753)
   t62 = (v4815 ^ v4808)
   t63 = (v4826 ^ v4824)
   t64 = (v4828 * v4824)
   t65 = (v4839 >> 0x3c)
   t66 = (v4848 >> 0x20)
   t67 = (v4850 >> (zext<64>(extract<7:0>(v4841)) & 0x3f))
   t68 = (v4857 ^ v4835)
   t69 = (v4864 * v4824)
   t70 = (v4871 ^ v4753)
   t71 = (v4882 ^ v4875)
   t72 = (v4571 * v4728)
   t73 = (v4906 - v4891)
   t74 = (v4884 | v4817)
   t75 = concat(extract<63:8>(v4933), ((v4938 == 1) ? 0x1 : 0x0))
   t76 = concat(extract<63:8>(v4933), (((v4938 == 1) ? 0x1 : 0x0) & 0x1))
   t77 = (v4951 ^ v4949)
   t78 = (v4953 * v4949)
   t79 = (v4964 >> 0x3c)
   t80 = (v4973 >> 0x20)
   t81 = (v4975 >> (zext<64>(extract<7:0>(v4966)) & 0x3f))
   t82 = (v4982 ^ v4960)
   t83 = (v4989 * v4949)
   t84 = (v4996 ^ v4753)
   t85 = concat(0x0, ((v5015 == 1) ? 0x1 : 0x0))
   t86 = zext<?>(v5022)
   t87 = zext<?>(v5025)
   t88 = (v5048 ^ v5046)
   t89 = (v5050 * v5046)
   t90 = (v5061 >> 0x3c)
   t91 = (v5070 >> 0x20)
   t92 = (v5072 >> (zext<64>(extract<7:0>(v5063)) & 0x3f))
   t93 = (v5079 ^ v5057)
   t94 = (v5086 * v5046)
   t95 = (v5093 ^ v4753)
   t96 = (v4929 + v4891)
   t97 = (v5123 - v5115)
   t98 = (v5133 + v5125)
   t99 = (v5135 * v5033)
  t100 = (v5185 + v5115)
  t101 = (v5355 - v5189)
  t102 = (v5565 - v5189)
  t103 = (v5567 - v5382)
  t104 = (v5596 + v5575)
  t105 = (v5610 ^ v5606)
  t106 = (v5612 * v5606)
  t107 = (v5623 >> 0x3c)
  t108 = (v5632 >> 0x20)
  t109 = (v5634 >> (zext<64>(extract<7:0>(v5625)) & 0x3f))
  t110 = (v5650 ^ v5648)
  t111 = (v5652 * v5648)
  t112 = (v5663 >> 0x3c)
  t113 = (v5672 >> 0x20)
  t114 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t115 = (v5641 ^ v5619)
  t116 = (v5688 * v5606)
  t117 = (v5681 ^ v5659)
  t118 = (v5699 * v5648)
  t119 = (v5706 ^ v5695)
  t120 = (v5717 ^ v5710)
  t121 = (v5728 ^ v5726)
  t122 = (v5732 * v5726)
  t123 = (v5743 >> 0x3c)
  t124 = (v5752 >> 0x20)
  t125 = (v5754 >> (zext<64>(extract<7:0>(v5745)) & 0x3f))
  t126 = (v5761 ^ v5739)
  t127 = (v5768 * v5726)
  t128 = (v5775 ^ v5695)
  t129 = (v5786 ^ v5779)
  t130 = (v5830 + v5189)
  t131 = (v5842 - v5832)
  t132 = (v5788 | v5719)
  t133 = concat(extract<63:8>(v5719), ((v5874 == 1) ? 0x1 : 0x0))
  t134 = (v5916 ^ v5912)
  t135 = (v5918 * v5912)
  t136 = (v5929 >> 0x3c)
  t137 = (v5938 >> 0x20)
  t138 = (v5940 >> (zext<64>(extract<7:0>(v5931)) & 0x3f))
  t139 = concat(extract<63:8>(v5719), 0x0)
  t140 = (v5947 ^ v5925)
  t141 = (v5978 * v5912)
  t142 = (v5985 ^ v5695)
  t143 = concat(0x0, ((v6004 == 1) ? 0x1 : 0x0))
  t144 = (v6023 ^ v6021)
  t145 = (v6027 * v6021)
  t146 = (v6038 >> 0x3c)
  t147 = (v6047 >> 0x20)
  t148 = (v6049 >> (zext<64>(extract<7:0>(v6040)) & 0x3f))
  t149 = (v6056 ^ v6034)
  t150 = (v6063 * v6021)
  t151 = (v6070 ^ v5695)
  t152 = (v6092 - v5840)
  t153 = (v6094 - v5382)
  t154 = (v6126 + v6118)
  t155 = (v5832 + v2792)
  t156 = (v6152 + v6144)
  t157 = (v6252 * v6245)
  t158 = -(v6271)
  t159 = (v6254 + v6315)
  t160 = (v6217 - v6319)
  t161 = (v6335 - v6271)
  t162 = (v6271 + v6315)
  t163 = (v6337 - v6315)
  t164 = (v6458 - v6025)
  t165 = zext<?>(v6497)
  t166 = zext<?>(v6505)
  t167 = (v6524 * v6462)
  t168 = (v6546 + v6460)
  t169 = (v6601 - v6594)
  t170 = (v6605 + v6613)
  t171 = (v6623 | v6625)
  t172 = (v6627 | v6243)
  t173 = (v6634 * v6615)
  t174 = (v6563 & v6645)
  t175 = (v6603 >> 0x26)
  t176 = zext<?>(v6681)
  t177 = zext<?>(v6697)
  t178 = zext<?>(v6721)
  t179 = (v6722 << 0x26)
  t180 = (v6594 + v6641)
  t181 = (v6752 - v6744)
  t182 = (v6754 + v6762)
  t183 = (v6615 - v6641)
  t184 = (v6772 - v6782)
  t185 = (v6782 + v6744)
  t186 = (v6802 + v6794)
  t187 = (v6835 * v6837)
  t188 = (v6896 | v4728)
  t189 = (v6910 | v5026)
  t190 = (v6868 * v6937)
  t191 = (v6886 + v6955)
  t192 = zext<?>(v6982)
  t193 = zext<?>(v6990)
  t194 = zext<?>(v7005)
  t195 = zext<?>(v7008)
  t196 = zext<?>(v7016)
  t197 = (v7031 >> 0x17)
  t198 = zext<?>(v7040)
  t199 = zext<?>(v7043)
  t200 = zext<?>(v7060)
  t201 = zext<?>(v7063)
  t202 = concat(0x0, (((~(v7097) & ~(v7101)) == 1) ? 0x1 : 0x0))
  t203 = zext<?>(v7115)
  t204 = zext<?>(v7131)
  t205 = zext<?>(v7140)
  t206 = (v7132 << 0x17)
  t207 = (v6980 >> 0x2e)
  t208 = zext<?>(v7189)
  t209 = concat(0x0, (((~(v7261) & ~(v7265)) == 1) ? 0x1 : 0x0))
  t210 = zext<?>(v7347)
  t211 = zext<?>(v7356)
  t212 = concat(0x0, ((v7377 == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v7381)
  t214 = zext<?>(v7389)
  t215 = zext<?>(v7397)
  t216 = zext<?>(v7406)
  t217 = zext<?>(v7423)
  t218 = (v7432 & v7155)
  t219 = (v7424 << 0x2e)
  t220 = (v7434 | v7441)
  t221 = (v7455 - v7448)
  t222 = (v7465 * v7457)
  t223 = (v6737 - v7448)
  t224 = (v7448 + v7467)
  t225 = (v7471 - v7467)
  t226 = (v7457 - v7467)
  t227 = (v7479 + v7503)
  t228 = (v7495 - v7503)
  t229 = (v7560 * v6919)
  t230 = (v7574 - v7564)
  t231 = (v7564 + v3654)
  t232 = (v7625 - v7623)
  t233 = (v7627 * v6937)
  t234 = (v7635 + v7623)
  t235 = (v7660 + v3035)
  t236 = (v7691 | v7698)
  t237 = (v7683 + v7707)
  t238 = (v7709 * v7700)
  t239 = (v7674 + v7711)
  t240 = (v7662 + v7743)
  t241 = (v7717 - v7724)
  t242 = (v7777 + v7769)
  t243 = (v7787 * v7707)
  t244 = (v7789 + v7683)
  t245 = (v7807 - v7711)
  t246 = (v7831 + v7823)
  t247 = (v7700 * v7751)
  t248 = (v7767 - v7864)
  t249 = (v7876 + v7868)
  t250 = (v7751 - v7864)
  t251 = (v7886 + v7864)
  t252 = (v7932 + v7924)
  t253 = (v7974 * v7976)
  t254 = (v7967 * v7984)
  t255 = (v7996 - v7992)
  t256 = (v8045 - v8043)
  t257 = (v8055 + v8047)
  t258 = (v8065 + v5097)
  t259 = (v8057 * v8075)
  t260 = (v8081 - v8077)
  t261 = (v8067 + v8083)
  t262 = (v8091 * v7698)
  t263 = (v8103 + v8083)
  t264 = (v8105 - v8099)
  t265 = (v8123 + v8121)
  t266 = (v8077 + v8099)
  t267 = (v8150 + v8142)
  t268 = (v8135 - v8154)
  t269 = (v8184 + v8176)
  t270 = (v8194 + v6074)
  t271 = (v8196 - v8099)
  t272 = (v8232 + v8224)
  t273 = (v8142 + v8152)
  t274 = (v8244 + v8242)
  t275 = (v8320 * v8075)
  t276 = (v8326 * v8075)
  t277 = (v8332 + v8328)
  t278 = (v8328 - v8342)
  t279 = (v8346 + v8354)
  t280 = (v8356 * v7698)
  t281 = (v8346 - v8358)
  t282 = (v8370 + v8362)
  t283 = (v8362 - v8380)
  t284 = (v8354 + v8384)
  t285 = (v8412 + v8404)
  t286 = (v8434 + v8426)
  t287 = (v8322 + v8043)
  t288 = (v8448 + v8342)
  t289 = (v8456 + v8358)
  t290 = (v8464 + v8380)
  t291 = (v8504 + v8496)
  t292 = (v8506 + v6166)
  t293 = (v8688 * v8686)
  t294 = (v8694 >> 0x20)
  t295 = (v8703 >> 0x3c)
  t296 = (v8696 >> (zext<64>(extract<7:0>(v8705)) & 0x3f))
  t297 = (v8712 ^ v8690)
  t298 = (v8721 * v8686)
  t299 = (v8728 ^ v8682)
  t300 = (v8684 << 0x30)
  t301 = (v8739 | v8578)
  t302 = (v8753 * v8732)
  t303 = -(v8755)
  t304 = (v8771 * v8732)
  t305 = (v8777 ^ v8682)
  t306 = (v8779 ^ v8773)
  t307 = (v8793 * v8732)
  t308 = (v8799 - v8795)
  t309 = extract<63:56>(v2048)
  t310 = extract<55:48>(v2048)
  t311 = extract<47:40>(v2048)
  t312 = extract<39:32>(v2048)
  t313 = extract<31:24>(v2048)
  t314 = extract<23:16>(v2048)
  t315 = extract<15:8>(v2048)
  t316 = extract<63:56>(v2050)
  t317 = extract<55:48>(v2050)
  t318 = extract<47:40>(v2050)
  t319 = extract<39:32>(v2050)
  t320 = extract<31:24>(v2050)
  t321 = extract<23:16>(v2050)
  t322 = extract<15:8>(v2050)
  t323 = extract<63:56>(v2054)
  t324 = extract<55:48>(v2054)
  t325 = extract<47:40>(v2054)
  t326 = extract<39:32>(v2054)
  t327 = extract<31:24>(v2054)
  t328 = extract<23:16>(v2054)
  t329 = extract<15:8>(v2054)
  t330 = extract<63:56>(v2058)
  t331 = extract<55:48>(v2058)
  t332 = extract<47:40>(v2058)
  t333 = extract<39:32>(v2058)
  t334 = extract<31:24>(v2058)
  t335 = extract<23:16>(v2058)
  t336 = extract<15:8>(v2058)
  t337 = extract<63:56>(v2056)
  t338 = extract<55:48>(v2056)
  t339 = extract<47:40>(v2056)
  t340 = extract<39:32>(v2056)
  t341 = extract<31:24>(v2056)
  t342 = extract<23:16>(v2056)
  t343 = extract<15:8>(v2056)
  t344 = extract<63:56>(v2051)
  t345 = extract<55:48>(v2051)
  t346 = extract<47:40>(v2051)
  t347 = extract<39:32>(v2051)
  t348 = extract<31:24>(v2051)
  t349 = extract<23:16>(v2051)
  t350 = extract<15:8>(v2051)
  t351 = extract<63:56>(v2053)
  t352 = extract<55:48>(v2053)
  t353 = extract<47:40>(v2053)
  t354 = extract<39:32>(v2053)
  t355 = extract<31:24>(v2053)
  t356 = extract<23:16>(v2053)
  t357 = extract<15:8>(v2053)
  t358 = extract<63:56>(v2055)
  t359 = extract<55:48>(v2055)
  t360 = extract<47:40>(v2055)
  t361 = extract<39:32>(v2055)
  t362 = extract<31:24>(v2055)
  t363 = extract<23:16>(v2055)
  t364 = extract<15:8>(v2055)
  t365 = extract<63:56>(v2057)
  t366 = extract<55:48>(v2057)
  t367 = extract<47:40>(v2057)
  t368 = extract<39:32>(v2057)
  t369 = extract<31:24>(v2057)
  t370 = extract<23:16>(v2057)
  t371 = extract<15:8>(v2057)
  t372 = extract<63:56>(v2403)
  t373 = extract<55:48>(v2403)
  t374 = extract<47:40>(v2403)
  t375 = extract<39:32>(v2403)
  t376 = extract<31:24>(v2403)
  t377 = extract<23:16>(v2403)
  t378 = extract<15:8>(v2403)
  t379 = extract<63:56>(v2059)
  t380 = extract<55:48>(v2059)
  t381 = extract<47:40>(v2059)
  t382 = extract<39:32>(v2059)
  t383 = extract<31:24>(v2059)
  t384 = extract<23:16>(v2059)
  t385 = extract<15:8>(v2059)
  t386 = extract<63:56>(v2049)
  t387 = extract<55:48>(v2049)
  t388 = extract<47:40>(v2049)
  t389 = extract<39:32>(v2049)
  t390 = extract<31:24>(v2049)
  t391 = extract<23:16>(v2049)
  t392 = extract<15:8>(v2049)
  t393 = extract<63:56>(v2805)
  t394 = extract<55:48>(v2805)
  t395 = extract<47:40>(v2805)
  t396 = extract<39:32>(v2805)
  t397 = extract<31:24>(v2805)
  t398 = extract<23:16>(v2805)
  t399 = extract<15:8>(v2805)
  t400 = extract<63:56>(v2818)
  t401 = extract<55:48>(v2818)
  t402 = extract<47:40>(v2818)
  t403 = extract<39:32>(v2818)
  t404 = extract<31:24>(v2818)
  t405 = extract<23:16>(v2818)
  t406 = extract<15:8>(v2818)
  t407 = extract<63:56>(v2929)
  t408 = extract<55:48>(v2929)
  t409 = extract<47:40>(v2929)
  t410 = extract<39:32>(v2929)
  t411 = extract<31:24>(v2929)
  t412 = extract<23:16>(v2929)
  t413 = extract<15:8>(v2929)
  t414 = extract<63:56>(v2942)
  t415 = extract<55:48>(v2942)
  t416 = extract<47:40>(v2942)
  t417 = extract<39:32>(v2942)
  t418 = extract<31:24>(v2942)
  t419 = extract<23:16>(v2942)
  t420 = extract<15:8>(v2942)
  t421 = extract<63:56>(v2968)
  t422 = extract<55:48>(v2968)
  t423 = extract<47:40>(v2968)
  t424 = extract<39:32>(v2968)
  t425 = extract<31:24>(v2968)
  t426 = extract<23:16>(v2968)
  t427 = extract<15:8>(v2968)
  t428 = extract<63:56>(v2994)
  t429 = extract<55:48>(v2994)
  t430 = extract<47:40>(v2994)
  t431 = extract<39:32>(v2994)
  t432 = extract<31:24>(v2994)
  t433 = extract<23:16>(v2994)
  t434 = extract<15:8>(v2994)
  t435 = extract<63:56>(v3009)
  t436 = extract<55:48>(v3009)
  t437 = extract<47:40>(v3009)
  t438 = extract<39:32>(v3009)
  t439 = extract<31:24>(v3009)
  t440 = extract<23:16>(v3009)
  t441 = extract<15:8>(v3009)
  t442 = extract<63:56>(v3022)
  t443 = extract<55:48>(v3022)
  t444 = extract<47:40>(v3022)
  t445 = extract<39:32>(v3022)
  t446 = extract<31:24>(v3022)
  t447 = extract<23:16>(v3022)
  t448 = extract<15:8>(v3022)
  t449 = extract<63:56>(v3035)
  t450 = extract<55:48>(v3035)
  t451 = extract<47:40>(v3035)
  t452 = extract<39:32>(v3035)
  t453 = extract<31:24>(v3035)
  t454 = extract<23:16>(v3035)
  t455 = extract<15:8>(v3035)
  t456 = extract<63:56>(v3048)
  t457 = extract<55:48>(v3048)
  t458 = extract<47:40>(v3048)
  t459 = extract<39:32>(v3048)
  t460 = extract<31:24>(v3048)
  t461 = extract<23:16>(v3048)
  t462 = extract<15:8>(v3048)
  t463 = extract<63:56>(v3007)
  t464 = extract<55:48>(v3007)
  t465 = extract<47:40>(v3007)
  t466 = extract<39:32>(v3007)
  t467 = extract<31:24>(v3007)
  t468 = extract<23:16>(v3007)
  t469 = extract<15:8>(v3007)
  t470 = extract<63:56>(v3435)
  t471 = extract<55:48>(v3435)
  t472 = extract<47:40>(v3435)
  t473 = extract<39:32>(v3435)
  t474 = extract<31:24>(v3435)
  t475 = extract<23:16>(v3435)
  t476 = extract<15:8>(v3435)
  t477 = extract<63:56>(v4551)
  t478 = extract<55:48>(v4551)
  t479 = extract<47:40>(v4551)
  t480 = extract<39:32>(v4551)
  t481 = extract<31:24>(v4551)
  t482 = extract<23:16>(v4551)
  t483 = extract<15:8>(v4551)
  t484 = (v4657 - v4664)
  t485 = (extract<31:0>(v4683) & extract<31:0>(v4593))
  t486 = extract<63:56>(v4728)
  t487 = extract<55:48>(v4728)
  t488 = extract<47:40>(v4728)
  t489 = extract<39:32>(v4728)
  t490 = extract<31:24>(v4727)
  t491 = extract<23:16>(v4727)
  t492 = extract<15:8>(v4727)
  t493 = (v5000 - v5007)
  t494 = (((v4938 == 1) ? 0x1 : 0x0) & 0x1)
  t495 = zext<?>(v5021)
  t496 = (extract<31:0>(v5019) & v5022)
  t497 = extract<63:56>(v5026)
  t498 = extract<55:48>(v5026)
  t499 = extract<47:40>(v5026)
  t500 = extract<39:32>(v5026)
  t501 = extract<31:24>(v5025)
  t502 = extract<23:16>(v5025)
  t503 = extract<15:8>(v5025)
  t504 = extract<63:56>(v5097)
  t505 = extract<55:48>(v5097)
  t506 = extract<47:40>(v5097)
  t507 = extract<39:32>(v5097)
  t508 = extract<31:24>(v5097)
  t509 = extract<23:16>(v5097)
  t510 = extract<15:8>(v5097)
  t511 = extract<63:56>(v5382)
  t512 = extract<55:48>(v5382)
  t513 = extract<47:40>(v5382)
  t514 = extract<39:32>(v5382)
  t515 = extract<31:24>(v5382)
  t516 = extract<23:16>(v5382)
  t517 = extract<15:8>(v5382)
  t518 = (v5989 - v5996)
  t519 = extract<63:56>(v6074)
  t520 = extract<55:48>(v6074)
  t521 = extract<47:40>(v6074)
  t522 = extract<39:32>(v6074)
  t523 = extract<31:24>(v6074)
  t524 = extract<23:16>(v6074)
  t525 = extract<15:8>(v6074)
  t526 = extract<63:56>(v6166)
  t527 = extract<55:48>(v6166)
  t528 = extract<47:40>(v6166)
  t529 = extract<39:32>(v6166)
  t530 = extract<31:24>(v6166)
  t531 = extract<23:16>(v6166)
  t532 = extract<15:8>(v6166)
  t533 = extract<63:56>(v6245)
  t534 = extract<55:48>(v6245)
  t535 = extract<47:40>(v6245)
  t536 = extract<39:32>(v6245)
  t537 = extract<63:56>(v6432)
  t538 = extract<55:48>(v6432)
  t539 = extract<47:40>(v6432)
  t540 = extract<39:32>(v6432)
  t541 = extract<31:24>(v6432)
  t542 = extract<23:16>(v6432)
  t543 = extract<15:8>(v6432)
  t544 = (0x86 & v5025)
  t545 = (v6497 & 0x1)
  t546 = extract<63:56>(v6506)
  t547 = extract<55:48>(v6506)
  t548 = extract<47:40>(v6506)
  t549 = extract<39:32>(v6506)
  t550 = extract<31:24>(v6505)
  t551 = extract<23:16>(v6505)
  t552 = extract<15:8>(v6505)
  t553 = extract<63:56>(v6573)
  t554 = extract<55:48>(v6573)
  t555 = extract<47:40>(v6573)
  t556 = extract<39:32>(v6573)
  t557 = extract<31:24>(v6573)
  t558 = extract<23:16>(v6573)
  t559 = extract<15:8>(v6573)
  t560 = extract<31:0>(v6672)
  t561 = (extract<31:0>(v6672) + zext<?>(v6691))
  t562 = (v6697 - (v6681 + zext<?>(v6715)))
  t563 = extract<63:56>(v6816)
  t564 = extract<55:48>(v6816)
  t565 = extract<47:40>(v6816)
  t566 = extract<39:32>(v6816)
  t567 = extract<31:24>(v6816)
  t568 = extract<23:16>(v6816)
  t569 = extract<15:8>(v6816)
  t570 = extract<63:56>(v6919)
  t571 = extract<55:48>(v6919)
  t572 = extract<47:40>(v6919)
  t573 = extract<39:32>(v6919)
  t574 = extract<31:24>(v6919)
  t575 = extract<23:16>(v6919)
  t576 = extract<15:8>(v6919)
  t577 = extract<63:56>(v6937)
  t578 = extract<55:48>(v6937)
  t579 = extract<47:40>(v6937)
  t580 = extract<39:32>(v6937)
  t581 = extract<31:24>(v6937)
  t582 = extract<23:16>(v6937)
  t583 = extract<15:8>(v6937)
  t584 = extract<63:56>(v6959)
  t585 = extract<55:48>(v6959)
  t586 = extract<47:40>(v6959)
  t587 = extract<39:32>(v6959)
  t588 = extract<31:24>(v6959)
  t589 = extract<23:16>(v6959)
  t590 = extract<15:8>(v6959)
  t591 = extract<31:0>(v6980)
  t592 = (v7005 & 0x7fffff)
  t593 = (v6990 & 0x7fffff)
  t594 = extract<31:0>(v7033)
  t595 = (v7040 & 0x7fffff)
  t596 = -(v7016)
  t597 = (v7060 & 0x7fffff)
  t598 = -(extract<31:0>(v7103))
  t599 = (0x7fffff & v7131)
  t600 = extract<63:56>(v7162)
  t601 = extract<55:48>(v7162)
  t602 = extract<47:40>(v7162)
  t603 = extract<39:32>(v7162)
  t604 = extract<31:24>(v7162)
  t605 = extract<23:16>(v7162)
  t606 = extract<15:8>(v7162)
  t607 = extract<31:0>(v7162)
  t608 = (v7140 - v7115)
  t609 = extract<63:56>(v7269)
  t610 = extract<55:48>(v7269)
  t611 = extract<47:40>(v7269)
  t612 = extract<39:32>(v7269)
  t613 = extract<31:24>(v7269)
  t614 = extract<23:16>(v7269)
  t615 = extract<15:8>(v7269)
  t616 = extract<63:56>(v7282)
  t617 = extract<55:48>(v7282)
  t618 = extract<47:40>(v7282)
  t619 = extract<39:32>(v7282)
  t620 = extract<31:24>(v7282)
  t621 = extract<23:16>(v7282)
  t622 = extract<15:8>(v7282)
  t623 = extract<63:56>(v7295)
  t624 = extract<55:48>(v7295)
  t625 = extract<47:40>(v7295)
  t626 = extract<39:32>(v7295)
  t627 = extract<31:24>(v7295)
  t628 = extract<23:16>(v7295)
  t629 = extract<15:8>(v7295)
  t630 = extract<63:56>(v7308)
  t631 = extract<55:48>(v7308)
  t632 = extract<47:40>(v7308)
  t633 = extract<39:32>(v7308)
  t634 = extract<31:24>(v7308)
  t635 = extract<23:16>(v7308)
  t636 = extract<15:8>(v7308)
  t637 = extract<63:56>(v6849)
  t638 = extract<55:48>(v6849)
  t639 = extract<47:40>(v6849)
  t640 = extract<39:32>(v6849)
  t641 = extract<31:24>(v6849)
  t642 = extract<23:16>(v6849)
  t643 = extract<15:8>(v6849)
  t644 = extract<63:56>(v7332)
  t645 = extract<55:48>(v7332)
  t646 = extract<47:40>(v7332)
  t647 = extract<39:32>(v7332)
  t648 = extract<31:24>(v7332)
  t649 = extract<23:16>(v7332)
  t650 = extract<15:8>(v7332)
  t651 = (v7063 + extract<31:0>(v7103))
  t652 = -(v7347)
  t653 = (v7356 & 0x7fffff)
  t654 = (extract<31:0>(v7379) & extract<31:0>(v7103))
  t655 = (v7381 | extract<31:0>(v7345))
  t656 = (v7389 + v7189)
  t657 = (v7406 - v7397)
  t658 = extract<63:56>(v7527)
  t659 = extract<55:48>(v7527)
  t660 = extract<47:40>(v7527)
  t661 = extract<39:32>(v7527)
  t662 = extract<31:24>(v7527)
  t663 = extract<23:16>(v7527)
  t664 = extract<15:8>(v7527)
  t665 = extract<63:56>(v7604)
  t666 = extract<55:48>(v7604)
  t667 = extract<47:40>(v7604)
  t668 = extract<39:32>(v7604)
  t669 = extract<31:24>(v7604)
  t670 = extract<23:16>(v7604)
  t671 = extract<15:8>(v7604)
  t672 = extract<63:56>(v7639)
  t673 = extract<55:48>(v7639)
  t674 = extract<47:40>(v7639)
  t675 = extract<39:32>(v7639)
  t676 = extract<31:24>(v7639)
  t677 = extract<23:16>(v7639)
  t678 = extract<15:8>(v7639)
  t679 = extract<63:56>(v7845)
  t680 = extract<55:48>(v7845)
  t681 = extract<47:40>(v7845)
  t682 = extract<39:32>(v7845)
  t683 = extract<31:24>(v7845)
  t684 = extract<23:16>(v7845)
  t685 = extract<15:8>(v7845)
  t686 = extract<63:56>(v7946)
  t687 = extract<55:48>(v7946)
  t688 = extract<47:40>(v7946)
  t689 = extract<39:32>(v7946)
  t690 = extract<31:24>(v7946)
  t691 = extract<23:16>(v7946)
  t692 = extract<15:8>(v7946)
  t693 = extract<63:56>(v8024)
  t694 = extract<55:48>(v8024)
  t695 = extract<47:40>(v8024)
  t696 = extract<39:32>(v8024)
  t697 = extract<31:24>(v8024)
  t698 = extract<23:16>(v8024)
  t699 = extract<15:8>(v8024)
  t700 = extract<63:56>(v8280)
  t701 = extract<55:48>(v8280)
  t702 = extract<47:40>(v8280)
  t703 = extract<39:32>(v8280)
  t704 = extract<31:24>(v8280)
  t705 = extract<23:16>(v8280)
  t706 = extract<15:8>(v8280)
  t707 = extract<63:56>(v8560)
  t708 = extract<55:48>(v8560)
  t709 = extract<47:40>(v8560)
  t710 = extract<39:32>(v8560)
  t711 = extract<31:24>(v8560)
  t712 = extract<23:16>(v8560)
  t713 = extract<15:8>(v8560)
  t714 = extract<63:56>(v8568)
  t715 = extract<55:48>(v8568)
  t716 = extract<47:40>(v8568)
  t717 = extract<39:32>(v8568)
  t718 = extract<31:24>(v8568)
  t719 = extract<23:16>(v8568)
  t720 = extract<15:8>(v8568)
  t721 = extract<63:56>(v8600)
  t722 = extract<55:48>(v8600)
  t723 = extract<47:40>(v8600)
  t724 = extract<39:32>(v8600)
  t725 = extract<31:24>(v8600)
  t726 = extract<23:16>(v8600)
  t727 = extract<15:8>(v8600)
  t728 = extract<63:56>(v8598)
  t729 = extract<55:48>(v8598)
  t730 = extract<47:40>(v8598)
  t731 = extract<39:32>(v8598)
  t732 = extract<31:24>(v8598)
  t733 = extract<23:16>(v8598)
  t734 = extract<15:8>(v8598)
  t735 = extract<7:0>(v8746)
  t736 = (0x2 * extract<7:0>(v8746))
  t737 = (0x3 * extract<7:0>(v8746))
  t738 = (0x4 * extract<7:0>(v8746))
  t739 = (0x5 * extract<7:0>(v8746))
  t740 = (0x6 * extract<7:0>(v8746))
  t741 = (0x7 * extract<7:0>(v8746))
  t742 = (0x8 * extract<7:0>(v8746))
  t743 = (0x9 * extract<7:0>(v8746))
  t744 = (0xa * extract<7:0>(v8746))
  t745 = (0xb * extract<7:0>(v8746))
  t746 = (0xc * extract<7:0>(v8746))
  t747 = (0xd * extract<7:0>(v8746))
  t748 = (0xe * extract<7:0>(v8746))
  t749 = (0xf * extract<7:0>(v8746))
  t750 = (0x10 * extract<7:0>(v8746))
  t751 = (0x11 * extract<7:0>(v8746))
  t752 = (0x12 * extract<7:0>(v8746))
  t753 = (0x13 * extract<7:0>(v8746))
  t754 = (0x14 * extract<7:0>(v8746))
  t755 = (0x15 * extract<7:0>(v8746))
  t756 = (0x16 * extract<7:0>(v8746))
  t757 = (0x17 * extract<7:0>(v8746))
  t758 = (0x18 * extract<7:0>(v8746))
  t759 = (0x19 * extract<7:0>(v8746))
  t760 = (0x1a * extract<7:0>(v8746))
  t761 = (0x1b * extract<7:0>(v8746))
  t762 = (0x1c * extract<7:0>(v8746))
  t763 = (0x1d * extract<7:0>(v8746))
  t764 = (0x1e * extract<7:0>(v8746))
  t765 = (0x1f * extract<7:0>(v8746))
  t766 = (0x20 * extract<7:0>(v8746))
  t767 = (0x21 * extract<7:0>(v8746))
  t768 = (0x22 * extract<7:0>(v8746))
  t769 = (0x23 * extract<7:0>(v8746))
  t770 = (0x24 * extract<7:0>(v8746))
  t771 = (0x25 * extract<7:0>(v8746))
  t772 = (0x26 * extract<7:0>(v8746))
  t773 = (0x27 * extract<7:0>(v8746))
  t774 = (0x28 * extract<7:0>(v8746))
  t775 = (0x29 * extract<7:0>(v8746))
  t776 = (0x2a * extract<7:0>(v8746))
  t777 = (0x2b * extract<7:0>(v8746))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14017ad22: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1417d232f: mov rbp, rsp
    rbp = v2770;

    // 0x1417d2339: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1417d2344: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1417d2350: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1417d2359: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1417d2361: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1417d23a5: mov rcx, r10
    rcx = v2879;

    // 0x1417d23bd: imul r8, r15
    r8 = v2899;

    // 0x1417d23c7: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1417d23d0: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1417d23dc: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1417d23eb: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1417d23fa: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1417d2409: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v2053;

    // 0x1417d2418: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1417d2420: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1417d242c: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1417d243b: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1417d244a: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x1417d2474: mov r8, r10
    r8 = v2879;

    // 0x1417d2487: imul r9, r15
    r9 = v3095;

    // 0x1417d24ac: mov r8, r10
    r8 = v2879;

    // 0x1417d24bf: imul r9, r15
    r9 = v3157;

    // 0x1417d24e4: mov r8, r10
    r8 = v2879;

    // 0x1417d24f7: imul r9, r15
    r9 = v3219;

    // 0x1417d251c: mov rdi, r10
    rdi = v2879;

    // 0x1417d252f: imul r8, r15
    r8 = v3281;

    // 0x1417d2554: mov rdi, r10
    rdi = v2879;

    // 0x1417d2567: imul r8, r15
    r8 = v3343;

    // 0x1417d258c: mov rdi, r10
    rdi = v2879;

    // 0x1417d259f: imul r8, r15
    r8 = v3405;

    // 0x1417d25b3: mov rax, qword ptr [rbp - 8]
    rax = v3009;

    // 0x1417d25c8: mov rsi, r10
    rsi = v2879;

    // 0x1417d25db: imul rdi, r15
    rdi = v3469;

    // 0x1417d2611: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2955;

    // 0x1417d2618: mov rdi, rdx
    rdi = v3540;

    // 0x1417d2642: mov rax, r11
    rax = v2831;

    // 0x1417d266c: imul r10, r15
    r10 = v3621;

    // 0x1417d268e: imul r8, r15
    r8 = v3573;

    // 0x1417d26d5: imul rbx, rax
    rbx = v3737;

    // 0x1417d2720: imul r9, r15
    r9 = v3806;

    // 0x1417d2734: imul rsi, rax
    rsi = v3845;

    // 0x1417d2762: mov r9, rdx
    r9 = v3540;

    // 0x1417d278f: imul rdi, r15
    rdi = v3930;

    // 0x1417d27a6: mov r12, rax
    r12 = v3708;

    // 0x1417d27ad: imul r11, rax
    r11 = v3980;

    // 0x1417d27c4: mov r13, rdx
    r13 = v3540;

    // 0x1417d27d5: add r8, rax
    r8 = v4057;

    // 0x1417d27dc: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3583;

    // 0x1417d2825: imul rax, r15
    rax = v4141;

    // 0x1417d282c: mov rdx, rax
    rdx = v4166;

    // 0x1417d283c: imul r11, r12
    r11 = v4182;

    // 0x1417d284a: mov rax, qword ptr [rbp - 0xa0]
    rax = v3048;

    // 0x1417d2851: mov r12, rax
    r12 = v4196;

    // 0x1417d2854: xor r12, rdi
    r12 = t1;

    // 0x1417d2857: imul r12, rdi
    r12 = t2;

    // 0x1417d285b: mov rcx, r12
    rcx = v4207;

    // 0x1417d285e: shr rcx, 0x3c
    rcx = t3;

    // 0x1417d2862: mov r9, r12
    r9 = v4207;

    // 0x1417d2865: shr r9, 0x20
    r9 = t4;

    // 0x1417d2869: shr r9, cl
    r9 = t5;

    // 0x1417d286c: mov r14, qword ptr [rbp - 0xd8]
    r14 = v3654;

    // 0x1417d287d: xor r9, r12
    r9 = t6;

    // 0x1417d2880: imul r9, rdi
    r9 = t7;

    // 0x1417d288e: mov r11, rax
    r11 = v4196;

    // 0x1417d2891: mov rdx, rax
    rdx = v4196;

    // 0x1417d2894: xor r11, rdi
    r11 = t8;

    // 0x1417d2897: imul r11, rdi
    r11 = t9;

    // 0x1417d289b: mov rcx, r11
    rcx = v4289;

    // 0x1417d289e: shr rcx, 0x3c
    rcx = t10;

    // 0x1417d28a2: mov r8, r11
    r8 = v4289;

    // 0x1417d28a5: shr r8, 0x20
    r8 = t11;

    // 0x1417d28a9: shr r8, cl
    r8 = t12;

    // 0x1417d28b6: xor rax, r12
    rax = t13;

    // 0x1417d28b9: imul rax, r12
    rax = t14;

    // 0x1417d28bd: mov rcx, rax
    rcx = v4327;

    // 0x1417d28c0: shr rcx, 0x3c
    rcx = t15;

    // 0x1417d28c4: mov r13, rax
    r13 = v4327;

    // 0x1417d28c7: shr r13, 0x20
    r13 = t16;

    // 0x1417d28cb: shr r13, cl
    r13 = t17;

    // 0x1417d28ce: xor r8, r11
    r8 = t18;

    // 0x1417d28d1: imul r8, rdi
    r8 = t19;

    // 0x1417d28d5: xor r13, rax
    r13 = t20;

    // 0x1417d28d8: imul r13, r12
    r13 = t21;

    // 0x1417d28dc: xor r13, r9
    r13 = t22;

    // 0x1417d28e9: xor r12, r13
    r12 = t23;

    // 0x1417d28f6: mov rdi, rdx
    rdi = v4280;

    // 0x1417d28f9: xor rdi, rax
    rdi = t24;

    // 0x1417d28fc: imul rdi, rax
    rdi = t25;

    // 0x1417d2900: mov rcx, rdi
    rcx = v4405;

    // 0x1417d2903: shr rcx, 0x3c
    rcx = t26;

    // 0x1417d2907: mov r11, rdi
    r11 = v4405;

    // 0x1417d290a: shr r11, 0x20
    r11 = t27;

    // 0x1417d290e: shr r11, cl
    r11 = t28;

    // 0x1417d2911: xor r11, rdi
    r11 = t29;

    // 0x1417d2914: imul r11, rax
    r11 = t30;

    // 0x1417d2918: xor r11, r9
    r11 = t31;

    // 0x1417d2925: xor rax, r11
    rax = t32;

    // 0x1417d293a: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3774;

    // 0x1417d2960: xor r8, r9
    r8 = t33;

    // 0x1417d2974: add rdi, r8
    rdi = t34;

    // 0x1417d297a: or rax, r12
    rax = t35;

    // 0x1417d297d: sete r11b
    r11 = t36;

    // 0x1417d298b: xor rdx, rax
    rdx = t37;

    // 0x1417d298e: imul rdx, rax
    rdx = t38;

    // 0x1417d2992: mov rcx, rdx
    rcx = v4604;

    // 0x1417d2995: shr rcx, 0x3c
    rcx = t39;

    // 0x1417d2999: mov r13, rdx
    r13 = v4604;

    // 0x1417d299c: shr r13, 0x20
    r13 = t40;

    // 0x1417d29a0: shr r13, cl
    r13 = t41;

    // 0x1417d29a3: mov rcx, qword ptr [rbp - 8]
    rcx = v3521;

    // 0x1417d29ab: xor r13, rdx
    r13 = t42;

    // 0x1417d29ae: imul r13, rax
    r13 = t43;

    // 0x1417d29b2: xor r13, r9
    r13 = t44;

    // 0x1417d29c4: sete cl
    rcx = t45;

    // 0x1417d29c7: mov rdx, rcx
    rdx = v4681;

    // 0x1417d29d4: mov r8, qword ptr [rbp - 0xd0]
    r8 = v3035;

    // 0x1417d29db: mov r9, r8
    r9 = v4687;

    // 0x1417d29de: xor r9, rax
    r9 = t46;

    // 0x1417d29e1: imul r9, rax
    r9 = t47;

    // 0x1417d29e5: mov rcx, r9
    rcx = v4698;

    // 0x1417d29e8: shr rcx, 0x3c
    rcx = t48;

    // 0x1417d29ec: mov rsi, r9
    rsi = v4698;

    // 0x1417d29ef: shr rsi, 0x20
    rsi = t49;

    // 0x1417d29f3: shr rsi, cl
    rsi = t50;

    // 0x1417d29f6: and edx, r11d
    rdx = t51;

    // 0x1417d2a00: xor rsi, r9
    rsi = t52;

    // 0x1417d2a03: imul rsi, rax
    rsi = t53;

    // 0x1417d2a11: mov r9, r8
    r9 = v4687;

    // 0x1417d2a14: xor r9, rax
    r9 = t54;

    // 0x1417d2a17: imul r9, rax
    r9 = t55;

    // 0x1417d2a1b: mov rcx, r9
    rcx = v4768;

    // 0x1417d2a1e: shr rcx, 0x3c
    rcx = t56;

    // 0x1417d2a22: mov r11, r9
    r11 = v4768;

    // 0x1417d2a25: shr r11, 0x20
    r11 = t57;

    // 0x1417d2a29: shr r11, cl
    r11 = t58;

    // 0x1417d2a2c: xor r11, r9
    r11 = t59;

    // 0x1417d2a2f: imul r11, rax
    r11 = t60;

    // 0x1417d2a33: xor r11, rsi
    r11 = t61;

    // 0x1417d2a40: xor r10, r11
    r10 = t62;

    // 0x1417d2a4d: mov r9, r8
    r9 = v4687;

    // 0x1417d2a50: xor r9, rax
    r9 = t63;

    // 0x1417d2a53: imul r9, rax
    r9 = t64;

    // 0x1417d2a57: mov rcx, r9
    rcx = v4835;

    // 0x1417d2a5a: shr rcx, 0x3c
    rcx = t65;

    // 0x1417d2a5e: mov r11, r9
    r11 = v4835;

    // 0x1417d2a61: shr r11, 0x20
    r11 = t66;

    // 0x1417d2a65: shr r11, cl
    r11 = t67;

    // 0x1417d2a68: xor r11, r9
    r11 = t68;

    // 0x1417d2a6b: imul r11, rax
    r11 = t69;

    // 0x1417d2a6f: xor r11, rsi
    r11 = t70;

    // 0x1417d2a7c: xor rax, r11
    rax = t71;

    // 0x1417d2a7f: imul rdi, rdx
    rdi = t72;

    // 0x1417d2a86: mov r14, qword ptr [rbp - 0x88]
    r14 = v2833;

    // 0x1417d2a9a: sub r9, rdi
    r9 = t73;

    // 0x1417d2aa7: imul r9, rcx
    r9 = v4908;

    // 0x1417d2aab: or rax, r10
    rax = t74;

    // 0x1417d2aae: sete al
    rax = t75;

    // 0x1417d2ab1: and al, r15b
    rax = t76;

    // 0x1417d2abe: mov r10, r8
    r10 = v4687;

    // 0x1417d2ac1: xor r10, rdx
    r10 = t77;

    // 0x1417d2ac4: imul r10, rdx
    r10 = t78;

    // 0x1417d2ac8: mov rcx, r10
    rcx = v4960;

    // 0x1417d2acb: shr rcx, 0x3c
    rcx = t79;

    // 0x1417d2acf: mov r11, r10
    r11 = v4960;

    // 0x1417d2ad2: shr r11, 0x20
    r11 = t80;

    // 0x1417d2ad6: shr r11, cl
    r11 = t81;

    // 0x1417d2ad9: xor r11, r10
    r11 = t82;

    // 0x1417d2adc: imul r11, rdx
    r11 = t83;

    // 0x1417d2ae0: xor r11, rsi
    r11 = t84;

    // 0x1417d2af5: sete cl
    rcx = t85;

    // 0x1417d2af8: movzx eax, al
    rax = t86;

    // 0x1417d2afb: and ecx, eax
    rcx = t87;

    // 0x1417d2afd: mov r10, rcx
    r10 = v5026;

    // 0x1417d2b11: mov rdx, r8
    rdx = v4687;

    // 0x1417d2b14: xor rdx, rax
    rdx = t88;

    // 0x1417d2b17: imul rdx, rax
    rdx = t89;

    // 0x1417d2b1b: mov rcx, rdx
    rcx = v5057;

    // 0x1417d2b1e: shr rcx, 0x3c
    rcx = t90;

    // 0x1417d2b22: mov r8, rdx
    r8 = v5057;

    // 0x1417d2b25: shr r8, 0x20
    r8 = t91;

    // 0x1417d2b29: shr r8, cl
    r8 = t92;

    // 0x1417d2b2c: xor r8, rdx
    r8 = t93;

    // 0x1417d2b2f: imul r8, rax
    r8 = t94;

    // 0x1417d2b33: xor r8, rsi
    r8 = t95;

    // 0x1417d2b3d: add r9, rdi
    r9 = t96;

    // 0x1417d2b40: mov rax, r8
    rax = v5097;

    // 0x1417d2b43: sub rax, r9
    rax = t97;

    // 0x1417d2b50: add r8, rax
    r8 = t98;

    // 0x1417d2b5d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2981;

    // 0x1417d2b64: mov rsi, rdx
    rsi = v5145;

    // 0x1417d2b67: xor rsi, rax
    rsi = v5143;

    // 0x1417d2b6e: mov rcx, rsi
    rcx = v5156;

    // 0x1417d2b75: mov rdi, rsi
    rdi = v5156;

    // 0x1417d2b7f: imul r8, r10
    r8 = t99;

    // 0x1417d2b83: add r8, r9
    r8 = t100;

    // 0x1417d2b97: mov r9, rdx
    r9 = v5145;

    // 0x1417d2b9a: mov r11, rdx
    r11 = v5145;

    // 0x1417d2b9d: xor r9, rax
    r9 = v5208;

    // 0x1417d2ba4: mov rcx, r9
    rcx = v5221;

    // 0x1417d2bab: mov rsi, r9
    rsi = v5221;

    // 0x1417d2bc9: mov r9, rdx
    r9 = v5145;

    // 0x1417d2bcc: xor r9, rax
    r9 = v5268;

    // 0x1417d2bd3: mov rcx, r9
    rcx = v5279;

    // 0x1417d2bda: mov r10, r9
    r10 = v5279;

    // 0x1417d2c0b: mov r9, qword ptr [rbp - 0x18]
    r9 = v3708;

    // 0x1417d2c1c: sub r10, r8
    r10 = t101;

    // 0x1417d2c27: imul r10, rdx
    r10 = v5357;

    // 0x1417d2c2b: mov rbx, r10
    rbx = v5378;

    // 0x1417d2c41: mov rdx, r11
    rdx = v5212;

    // 0x1417d2c44: mov r9, r11
    r9 = v5212;

    // 0x1417d2c47: xor r9, rdi
    r9 = v5400;

    // 0x1417d2c4e: mov rcx, r9
    rcx = v5413;

    // 0x1417d2c55: mov r11, r9
    r11 = v5413;

    // 0x1417d2c83: mov r10, rcx
    r10 = v5476;

    // 0x1417d2c94: mov rdi, rdx
    rdi = v5402;

    // 0x1417d2c97: xor rdi, rax
    rdi = v5496;

    // 0x1417d2c9e: mov rcx, rdi
    rcx = v5507;

    // 0x1417d2ca5: mov rdx, rdi
    rdx = v5507;

    // 0x1417d2cc0: mov rax, rdx
    rax = v5547;

    // 0x1417d2cc3: sub rax, r8
    rax = t102;

    // 0x1417d2cc6: sub rax, rbx
    rax = t103;

    // 0x1417d2cc9: mov r12, rbx
    r12 = v5382;

    // 0x1417d2cda: add rdi, rax
    rdi = t104;

    // 0x1417d2ce7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3022;

    // 0x1417d2cee: mov r9, rdx
    r9 = v5608;

    // 0x1417d2cf1: xor r9, rsi
    r9 = t105;

    // 0x1417d2cf4: imul r9, rsi
    r9 = t106;

    // 0x1417d2cf8: mov rcx, r9
    rcx = v5619;

    // 0x1417d2cfb: shr rcx, 0x3c
    rcx = t107;

    // 0x1417d2cff: mov r13, r9
    r13 = v5619;

    // 0x1417d2d02: shr r13, 0x20
    r13 = t108;

    // 0x1417d2d06: shr r13, cl
    r13 = t109;

    // 0x1417d2d13: mov r11, rdx
    r11 = v5608;

    // 0x1417d2d16: xor r11, rax
    r11 = t110;

    // 0x1417d2d19: imul r11, rax
    r11 = t111;

    // 0x1417d2d1d: mov rcx, r11
    rcx = v5659;

    // 0x1417d2d20: shr rcx, 0x3c
    rcx = t112;

    // 0x1417d2d24: mov rbx, r11
    rbx = v5659;

    // 0x1417d2d27: shr rbx, 0x20
    rbx = t113;

    // 0x1417d2d2b: shr rbx, cl
    rbx = t114;

    // 0x1417d2d2e: xor r13, r9
    r13 = t115;

    // 0x1417d2d31: imul r13, rsi
    r13 = t116;

    // 0x1417d2d35: xor rbx, r11
    rbx = t117;

    // 0x1417d2d38: imul rbx, rax
    rbx = t118;

    // 0x1417d2d3c: xor rbx, r13
    rbx = t119;

    // 0x1417d2d49: xor r11, rbx
    r11 = t120;

    // 0x1417d2d56: mov rsi, rdx
    rsi = v5608;

    // 0x1417d2d59: mov r15, rdx
    r15 = v5608;

    // 0x1417d2d5c: xor rsi, rax
    rsi = t121;

    // 0x1417d2d5f: imul rsi, rax
    rsi = t122;

    // 0x1417d2d63: mov rcx, rsi
    rcx = v5739;

    // 0x1417d2d66: shr rcx, 0x3c
    rcx = t123;

    // 0x1417d2d6a: mov r9, rsi
    r9 = v5739;

    // 0x1417d2d6d: shr r9, 0x20
    r9 = t124;

    // 0x1417d2d71: shr r9, cl
    r9 = t125;

    // 0x1417d2d74: xor r9, rsi
    r9 = t126;

    // 0x1417d2d77: imul r9, rax
    r9 = t127;

    // 0x1417d2d7b: xor r9, r13
    r9 = t128;

    // 0x1417d2d88: xor rax, r9
    rax = t129;

    // 0x1417d2d93: mov rcx, r14
    rcx = v4897;

    // 0x1417d2d9d: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3774;

    // 0x1417d2da3: lea rbx, [r12 + rdi]
    rbx = v5583;

    // 0x1417d2da7: add rbx, r8
    rbx = t130;

    // 0x1417d2daa: mov r14, r8
    r14 = v5189;

    // 0x1417d2db7: sub rdi, rbx
    rdi = t131;

    // 0x1417d2dc8: or rax, r11
    rax = t132;

    // 0x1417d2dcb: mov rax, qword ptr [rbp - 0x60]
    rax = v4463;

    // 0x1417d2dcf: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4492;

    // 0x1417d2dde: mov rax, qword ptr [rbp - 0x58]
    rax = v4509;

    // 0x1417d2de2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4536;

    // 0x1417d2dee: sete r11b
    r11 = t133;

    // 0x1417d2dfc: mov rsi, r15
    rsi = v5730;

    // 0x1417d2dff: mov rax, r15
    rax = v5730;

    // 0x1417d2e02: xor rax, r8
    rax = t134;

    // 0x1417d2e05: imul rax, r8
    rax = t135;

    // 0x1417d2e09: mov rcx, rax
    rcx = v5925;

    // 0x1417d2e0c: shr rcx, 0x3c
    rcx = t136;

    // 0x1417d2e10: mov r15, rax
    r15 = v5925;

    // 0x1417d2e13: shr r15, 0x20
    r15 = t137;

    // 0x1417d2e17: shr r15, cl
    r15 = t138;

    // 0x1417d2e24: mov r12, qword ptr [rbp - 0x20]
    r12 = v4069;

    // 0x1417d2e28: mov r10, qword ptr [rbp - 0x68]
    r10 = v4246;

    // 0x1417d2e30: and r11b, dl
    r11 = t139;

    // 0x1417d2e33: xor r15, rax
    r15 = t140;

    // 0x1417d2e36: imul r15, r8
    r15 = t141;

    // 0x1417d2e3a: xor r15, r13
    r15 = t142;

    // 0x1417d2e4f: sete cl
    rcx = t143;

    // 0x1417d2e58: mov r11, rcx
    r11 = v6012;

    // 0x1417d2e65: mov rdx, rsi
    rdx = v5914;

    // 0x1417d2e68: mov r12, rsi
    r12 = v5914;

    // 0x1417d2e6b: xor rdx, rax
    rdx = t144;

    // 0x1417d2e6e: imul rdx, rax
    rdx = t145;

    // 0x1417d2e72: mov rcx, rdx
    rcx = v6034;

    // 0x1417d2e75: shr rcx, 0x3c
    rcx = t146;

    // 0x1417d2e79: mov r15, rdx
    r15 = v6034;

    // 0x1417d2e7c: shr r15, 0x20
    r15 = t147;

    // 0x1417d2e80: shr r15, cl
    r15 = t148;

    // 0x1417d2e83: xor r15, rdx
    r15 = t149;

    // 0x1417d2e86: imul r15, rax
    r15 = t150;

    // 0x1417d2e8a: xor r15, r13
    r15 = t151;

    // 0x1417d2e91: mov rax, r15
    rax = v6074;

    // 0x1417d2e94: sub rax, r14
    rax = t152;

    // 0x1417d2e97: sub rax, qword ptr [rbp - 0x38]
    rax = t153;

    // 0x1417d2e9b: sub rax, qword ptr [rbp - 0x40]
    rax = v6102;

    // 0x1417d2e9f: sub rax, rdi
    rax = v6110;

    // 0x1417d2eac: add rcx, rax
    rcx = t154;

    // 0x1417d2eaf: add rbx, qword ptr [rbp - 0x100]
    rbx = t155;

    // 0x1417d2eb6: add rbx, rdi
    rbx = v6136;

    // 0x1417d2ec3: add rax, rbx
    rax = t156;

    // 0x1417d2eca: add rax, rcx
    rax = v6154;

    // 0x1417d2ed1: mov r13, qword ptr [rbp - 0x88]
    r13 = v2833;

    // 0x1417d2ee1: mov r15, qword ptr [rbp - 0x108]
    r15 = v5880;

    // 0x1417d2ee8: mov rax, r15
    rax = v6204;

    // 0x1417d2eee: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v2805;

    // 0x1417d2ef5: sub rbx, rax
    rbx = v6215;

    // 0x1417d2f04: mov r10, qword ptr [rbp - 0x90]
    r10 = v5026;

    // 0x1417d2f0b: or rcx, r10
    rcx = v6243;

    // 0x1417d2f0e: mov rdx, rbx
    rdx = v6217;

    // 0x1417d2f11: imul rdx, rcx
    rdx = t157;

    // 0x1417d2f15: mov r8, rcx
    r8 = v6245;

    // 0x1417d2f1c: add rax, rdx
    rax = v6254;

    // 0x1417d2f28: mov rsi, r15
    rsi = v6204;

    // 0x1417d2f2b: mov r14, r15
    r14 = v6204;

    // 0x1417d2f31: sub rsi, rax
    rsi = t158;

    // 0x1417d2f34: imul rsi, qword ptr [rbp - 8]
    rsi = v6307;

    // 0x1417d2f39: add rdx, rsi
    rdx = t159;

    // 0x1417d2f3c: sub rbx, rdx
    rbx = t160;

    // 0x1417d2f3f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3048;

    // 0x1417d2f46: sub rcx, rax
    rcx = t161;

    // 0x1417d2f49: add rax, rsi
    rax = t162;

    // 0x1417d2f4c: sub rcx, rsi
    rcx = t163;

    // 0x1417d2f4f: mov rdx, rbx
    rdx = v6327;

    // 0x1417d2f52: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5476;

    // 0x1417d2f5a: add rax, rdx
    rax = v6345;

    // 0x1417d2f5d: sub rcx, rdx
    rcx = v6353;

    // 0x1417d2f60: sub rbx, rdx
    rbx = v6327;

    // 0x1417d2f63: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5852;

    // 0x1417d2f6e: add rax, rcx
    rax = v6369;

    // 0x1417d2f71: sub rbx, rcx
    rbx = v6385;

    // 0x1417d2f74: mov r15, r11
    r15 = v6019;

    // 0x1417d2f7f: add rbx, rax
    rbx = v6399;

    // 0x1417d2f8a: mov rax, qword ptr [rbp - 0x28]
    rax = v2818;

    // 0x1417d2f8e: mov rcx, r12
    rcx = v6025;

    // 0x1417d2f91: sub rax, r12
    rax = t164;

    // 0x1417d2f94: or rsi, rdx
    rsi = v6393;

    // 0x1417d2f9b: or r15, rsi
    r15 = v6470;

    // 0x1417d2fa2: and edx, r8d
    rdx = t165;

    // 0x1417d2fa5: and edx, 1
    rdx = t166;

    // 0x1417d2fac: or rdx, r15
    rdx = v6506;

    // 0x1417d2fb3: imul rdx, rax
    rdx = t167;

    // 0x1417d2fb7: mov r9, rdx
    r9 = v6542;

    // 0x1417d2fba: mov r12, r14
    r12 = v6298;

    // 0x1417d2fbd: mov rax, r14
    rax = v6298;

    // 0x1417d2fc0: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2929;

    // 0x1417d2fc4: or rax, rsi
    rax = v6552;

    // 0x1417d2fc7: lea rdx, [r14 + rsi]
    rdx = v6552;

    // 0x1417d2fcb: mov r8, rdx
    r8 = v6561;

    // 0x1417d2fd1: add r9, rcx
    r9 = t168;

    // 0x1417d2fe5: mov rax, rsi
    rax = v6552;

    // 0x1417d2fe8: mov rbx, rsi
    rbx = v6552;

    // 0x1417d2feb: sub rax, rcx
    rax = t169;

    // 0x1417d2ff8: add rax, rsi
    rax = t170;

    // 0x1417d2ffb: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4728;

    // 0x1417d3002: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4916;

    // 0x1417d3009: or rsi, rdi
    rsi = t171;

    // 0x1417d300c: or rsi, r10
    rsi = t172;

    // 0x1417d300f: imul rsi, rax
    rsi = t173;

    // 0x1417d301d: mov r11, r14
    r11 = v6298;

    // 0x1417d3023: and r8, r10
    r8 = t174;

    // 0x1417d3026: mov r9, r14
    r9 = v6298;

    // 0x1417d302d: shr rbx, 0x26
    rbx = t175;

    // 0x1417d3034: or r14d, ebx
    r14 = t176;

    // 0x1417d303a: adc r9d, ebx
    r9 = t177;

    // 0x1417d3043: sbb r9d, r14d
    r9 = t178;

    // 0x1417d3046: shl r9, 0x26
    r9 = t179;

    // 0x1417d304a: or r9, rdx
    r9 = v6730;

    // 0x1417d304d: add rcx, rsi
    rcx = t180;

    // 0x1417d3050: mov rdx, r9
    rdx = v6737;

    // 0x1417d3053: sub rdx, rcx
    rdx = t181;

    // 0x1417d3060: add rdx, r8
    rdx = t182;

    // 0x1417d3063: sub rax, rsi
    rax = t183;

    // 0x1417d3066: mov rsi, qword ptr [rbp - 8]
    rsi = v5365;

    // 0x1417d306a: imul rdx, rsi
    rdx = v6764;

    // 0x1417d306e: sub rax, rdx
    rax = t184;

    // 0x1417d3071: add rdx, rcx
    rdx = t185;

    // 0x1417d307e: add rcx, rdx
    rcx = t186;

    // 0x1417d3085: add rcx, rax
    rcx = v6804;

    // 0x1417d3096: mov rax, qword ptr [rbp - 0x80]
    rax = v2942;

    // 0x1417d309a: imul r15, rax
    r15 = t187;

    // 0x1417d309e: mov rdx, qword ptr [rbp - 0x20]
    rdx = v6019;

    // 0x1417d30a6: add r15, rax
    r15 = v6837;

    // 0x1417d30d7: mov r13, rdi
    r13 = v6625;

    // 0x1417d30dd: or r13, qword ptr [rbp - 0x98]
    r13 = t188;

    // 0x1417d30e4: mov rcx, r13
    rcx = v6903;

    // 0x1417d30e7: or rcx, qword ptr [rbp - 0x90]
    rcx = t189;

    // 0x1417d30ee: or rcx, qword ptr [rbp - 0x28]
    rcx = v6912;

    // 0x1417d30f6: or rcx, rdx
    rcx = v6919;

    // 0x1417d30fd: imul rax, rcx
    rax = t190;

    // 0x1417d3101: add r8, rax
    r8 = t191;

    // 0x1417d310e: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2929;

    // 0x1417d3112: or eax, ecx
    rax = t192;

    // 0x1417d3114: lea r14d, [r12 + rcx]
    r14 = t193;

    // 0x1417d3118: mov esi, r14d
    rsi = t193;

    // 0x1417d3123: mov ebx, ecx
    rbx = t194;

    // 0x1417d3125: and ebx, edx
    rbx = t195;

    // 0x1417d3127: and esi, edx
    rsi = t196;

    // 0x1417d312c: mov rax, rcx
    rax = v6980;

    // 0x1417d312f: shr rax, 0x17
    rax = t197;

    // 0x1417d3133: mov r10d, eax
    r10 = t198;

    // 0x1417d3136: and r10d, edx
    r10 = t199;

    // 0x1417d3139: mov r11, r12
    r11 = v6548;

    // 0x1417d3140: lea r8d, [r11 + rax]
    r8 = t200;

    // 0x1417d3144: or eax, r11d
    rax = t201;

    // 0x1417d3154: seta bl
    rbx = t202;

    // 0x1417d3157: add r8d, edi
    r8 = t200;

    // 0x1417d315a: mov esi, r8d
    rsi = t200;

    // 0x1417d315d: and esi, edx
    rsi = t203;

    // 0x1417d3162: sub r8d, ebx
    r8 = t204;

    // 0x1417d3165: and edx, r8d
    rdx = t205;

    // 0x1417d3168: shl r8, 0x17
    r8 = t206;

    // 0x1417d316c: or r14, r8
    r14 = v7148;

    // 0x1417d316f: shr rcx, 0x2e
    rcx = t207;

    // 0x1417d317e: or r8d, ecx
    r8 = t208;

    // 0x1417d31a4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2673;

    // 0x1417d31ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6166;

    // 0x1417d31b2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6432;

    // 0x1417d31ba: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6573;

    // 0x1417d31c2: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6816;

    // 0x1417d31d1: mov rsi, qword ptr [rbp - 0x110]
    rsi = v6959;

    // 0x1417d31df: seta cl
    rcx = t209;

    // 0x1417d31e2: add eax, ebx
    rax = t210;

    // 0x1417d31e4: neg eax
    rax = t211;

    // 0x1417d31ed: sete dl
    rdx = t212;

    // 0x1417d31f0: and edx, ebx
    rdx = t213;

    // 0x1417d31f2: or edx, ecx
    rdx = t214;

    // 0x1417d31f4: add edx, r8d
    rdx = t215;

    // 0x1417d31f7: add r12d, dword ptr [rbp - 0x30]
    r12 = t216;

    // 0x1417d31fb: add r12d, r10d
    r12 = t216;

    // 0x1417d31fe: sub r12d, edx
    r12 = t217;

    // 0x1417d320b: and rax, r14
    rax = t218;

    // 0x1417d320e: shl r12, 0x2e
    r12 = t219;

    // 0x1417d3212: or rax, r12
    rax = t220;

    // 0x1417d3215: mov rcx, qword ptr [rbp - 0x148]
    rcx = v2968;

    // 0x1417d321c: sub rcx, rax
    rcx = t221;

    // 0x1417d321f: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6245;

    // 0x1417d3223: imul rdx, rcx
    rdx = t222;

    // 0x1417d3227: sub r9, rax
    r9 = t223;

    // 0x1417d322a: add rax, rdx
    rax = t224;

    // 0x1417d322d: sub r9, rdx
    r9 = t225;

    // 0x1417d3230: sub rcx, rdx
    rcx = t226;

    // 0x1417d3233: imul r9, qword ptr [rbp - 8]
    r9 = v7487;

    // 0x1417d3238: add rax, r9
    rax = t227;

    // 0x1417d323b: sub rcx, r9
    rcx = t228;

    // 0x1417d3243: add rcx, rax
    rcx = v7507;

    // 0x1417d3257: mov rcx, qword ptr [rbp - 0x130]
    rcx = v4090;

    // 0x1417d3261: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2981;

    // 0x1417d3268: lea rax, [rcx + rdx]
    rax = v7550;

    // 0x1417d326c: mov rsi, rcx
    rsi = v7550;

    // 0x1417d326f: imul rax, qword ptr [rbp - 0x40]
    rax = t229;

    // 0x1417d3282: add rcx, rsi
    rcx = v7562;

    // 0x1417d3285: sub rcx, rax
    rcx = t230;

    // 0x1417d3288: add rax, qword ptr [rbp - 0xd8]
    rax = t231;

    // 0x1417d328f: mov r15, qword ptr [rbp - 0x20]
    r15 = v6019;

    // 0x1417d3297: add rax, rcx
    rax = v7590;

    // 0x1417d32a1: mov rax, qword ptr [rbp - 0xf8]
    rax = v2805;

    // 0x1417d32a8: mov rcx, qword ptr [rbp - 0x150]
    rcx = v2994;

    // 0x1417d32af: sub rcx, rax
    rcx = t232;

    // 0x1417d32b2: imul rcx, qword ptr [rbp - 0x80]
    rcx = t233;

    // 0x1417d32b7: add rcx, rax
    rcx = t234;

    // 0x1417d32c1: mov r12, rdi
    r12 = v7267;

    // 0x1417d32ce: add rax, qword ptr [rbp - 0xd0]
    rax = t235;

    // 0x1417d32df: mov r14, qword ptr [rbp - 0x88]
    r14 = v2833;

    // 0x1417d32f6: or r13, qword ptr [rbp - 0x18]
    r13 = v6903;

    // 0x1417d32fa: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5026;

    // 0x1417d3301: or r13, rbx
    r13 = t236;

    // 0x1417d3304: mov r11, qword ptr [rbp - 0xc8]
    r11 = v3022;

    // 0x1417d330b: lea rdi, [rsi + r11]
    rdi = t237;

    // 0x1417d330f: imul rdi, r13
    rdi = t238;

    // 0x1417d3320: add rdx, rdi
    rdx = t239;

    // 0x1417d3330: mov r9, qword ptr [rbp - 0xe0]
    r9 = v3583;

    // 0x1417d333a: add rax, r9
    rax = t240;

    // 0x1417d3340: mov r10, r9
    r10 = v7759;

    // 0x1417d3343: sub r8, rdx
    r8 = t241;

    // 0x1417d3350: add r9, r8
    r9 = t242;

    // 0x1417d335d: imul r8, r11
    r8 = t243;

    // 0x1417d3361: add r8, rsi
    r8 = t244;

    // 0x1417d3364: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5852;

    // 0x1417d336f: sub r8, r9
    r8 = v7793;

    // 0x1417d3372: sub r8, rdi
    r8 = t245;

    // 0x1417d3375: add r9, rdx
    r9 = v7724;

    // 0x1417d3382: add rdx, r9
    rdx = t246;

    // 0x1417d3389: add rdx, r8
    rdx = v7833;

    // 0x1417d3394: imul r13, rax
    r13 = t247;

    // 0x1417d3398: sub r10, r13
    r10 = t248;

    // 0x1417d33a5: add rdx, r10
    rdx = t249;

    // 0x1417d33af: sub rax, r13
    rax = t250;

    // 0x1417d33b2: add rcx, r13
    rcx = t251;

    // 0x1417d33b9: mov r13, rsi
    r13 = v7801;

    // 0x1417d33bc: sub rax, rdx
    rax = v7894;

    // 0x1417d33bf: add rcx, rdx
    rcx = v7902;

    // 0x1417d33cc: add rdx, rcx
    rdx = t252;

    // 0x1417d33d3: add rdx, rax
    rdx = v7934;

    // 0x1417d33de: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6470;

    // 0x1417d33e2: or rsi, qword ptr [rbp - 0x78]
    rsi = v6506;

    // 0x1417d33f0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3048;

    // 0x1417d33f7: imul rax, rcx
    rax = t253;

    // 0x1417d33fb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5897;

    // 0x1417d33ff: sub rcx, rdx
    rcx = v7976;

    // 0x1417d3402: imul rsi, rcx
    rsi = t254;

    // 0x1417d3406: sub rax, rdx
    rax = v7978;

    // 0x1417d3409: sub rax, rsi
    rax = t255;

    // 0x1417d3410: add rax, rsi
    rax = v7992;

    // 0x1417d3413: add rax, rdx
    rax = v8016;

    // 0x1417d341e: mov r11, qword ptr [rbp - 0xe8]
    r11 = v2955;

    // 0x1417d3425: mov rcx, qword ptr [rbp - 0x138]
    rcx = v4551;

    // 0x1417d342c: sub rcx, r11
    rcx = t256;

    // 0x1417d3439: add rax, rcx
    rax = t257;

    // 0x1417d3446: add rsi, qword ptr [rbp - 0x120]
    rsi = t258;

    // 0x1417d344d: mov r10, qword ptr [rbp - 0x98]
    r10 = v4728;

    // 0x1417d3454: imul rax, r10
    rax = t259;

    // 0x1417d3458: mov r9, qword ptr [rbp - 0x140]
    r9 = v3895;

    // 0x1417d345f: sub r9, rax
    r9 = t260;

    // 0x1417d3462: add rsi, r9
    rsi = t261;

    // 0x1417d3465: imul rsi, rbx
    rsi = t262;

    // 0x1417d3469: mov rcx, qword ptr [rbp - 0x118]
    rcx = v5547;

    // 0x1417d3470: add rcx, r9
    rcx = t263;

    // 0x1417d3473: sub rcx, rsi
    rcx = t264;

    // 0x1417d3476: mov rdx, rcx
    rdx = v8113;

    // 0x1417d3483: add rcx, rdx
    rcx = t265;

    // 0x1417d3493: add rax, rsi
    rax = t266;

    // 0x1417d3496: mov r8, qword ptr [rbp - 0x100]
    r8 = v2792;

    // 0x1417d34a1: add r8, rax
    r8 = t267;

    // 0x1417d34a4: sub rdi, r8
    rdi = t268;

    // 0x1417d34a7: mov r14, qword ptr [rbp - 0x18]
    r14 = v5476;

    // 0x1417d34af: sub rdi, rcx
    rdi = v8162;

    // 0x1417d34bc: add r8, rdi
    r8 = t269;

    // 0x1417d34bf: mov rdi, r9
    rdi = v8083;

    // 0x1417d34c2: add rdi, qword ptr [rbp - 0x68]
    rdi = t270;

    // 0x1417d34c6: sub rdi, rsi
    rdi = t271;

    // 0x1417d34cd: sub rdi, rcx
    rdi = v8204;

    // 0x1417d34d0: sub rdi, r8
    rdi = v8216;

    // 0x1417d34dd: add rsi, rdi
    rsi = t272;

    // 0x1417d34ea: add rax, rdx
    rax = t273;

    // 0x1417d34ed: add rax, rdi
    rax = t274;

    // 0x1417d34f0: add rax, rcx
    rax = v8252;

    // 0x1417d34f3: add rax, r8
    rax = v8260;

    // 0x1417d34fa: add rax, rsi
    rax = v8268;

    // 0x1417d3521: imul rax, r10
    rax = t275;

    // 0x1417d352f: imul rsi, r10
    rsi = t276;

    // 0x1417d353d: add rcx, rsi
    rcx = t277;

    // 0x1417d3540: imul rcx, qword ptr [rbp - 0xb8]
    rcx = v8334;

    // 0x1417d3548: sub rsi, rcx
    rsi = t278;

    // 0x1417d3555: lea rdi, [rsi + rdx]
    rdi = t279;

    // 0x1417d3559: imul rdi, rbx
    rdi = t280;

    // 0x1417d355d: sub rsi, rdi
    rsi = t281;

    // 0x1417d356a: add r8, rsi
    r8 = t282;

    // 0x1417d356d: imul r8, qword ptr [rbp - 8]
    r8 = v8372;

    // 0x1417d3572: sub rsi, r8
    rsi = t283;

    // 0x1417d3575: add rdx, rsi
    rdx = t284;

    // 0x1417d357c: sub rsi, rdx
    rsi = v8384;

    // 0x1417d3589: add r9, rsi
    r9 = t285;

    // 0x1417d3590: sub rsi, r9
    rsi = v8404;

    // 0x1417d359d: add r10, rsi
    r10 = t286;

    // 0x1417d35a4: add rax, r11
    rax = t287;

    // 0x1417d35a7: add rax, rcx
    rax = t288;

    // 0x1417d35aa: add rax, rdi
    rax = t289;

    // 0x1417d35ad: add rax, r8
    rax = t290;

    // 0x1417d35b0: add rax, rdx
    rax = v8472;

    // 0x1417d35b3: add rax, r9
    rax = v8480;

    // 0x1417d35b6: add rax, r10
    rax = v8488;

    // 0x1417d35c3: add rcx, rax
    rcx = t291;

    // 0x1417d35c6: add rcx, qword ptr [rbp - 0x10]
    rcx = t292;

    // 0x1417d35d1: pop rbp
    rbp = v2057;

    // 0x14041ac00: mov rsp, r12
    rsp = v7658;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7282;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7295;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7308;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6849;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7527;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7604;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v7639;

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
    rbx = v7845;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7946;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8024;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8554;

    // 0x14014ff7b: mov rax, rcx
    rax = v8548;

    // 0x14014ff88: mov r10, rsi
    r10 = v8682;

    // 0x14014ff8b: imul r10, r8
    r10 = t293;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8690;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t294;

    // 0x14014ff96: mov rcx, r10
    rcx = v8690;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t295;

    // 0x14014ff9d: shr rbx, cl
    rbx = t296;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8604;

    // 0x14014ffa3: xor rbx, r10
    rbx = t297;

    // 0x14014ffa6: imul rbx, r8
    rbx = t298;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t299;

    // 0x14014ffad: shl rax, 0x30
    rax = t300;

    // 0x14014ffb1: or rax, r9
    rax = t301;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t302;

    // 0x14014ffc9: neg rcx
    rcx = t303;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t304;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t305;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t306;

    // 0x14014fff8: imul rdx, rbx
    rdx = t307;

    // 0x140150003: sub r9, rdx
    r9 = t308;

    // 0x140150006: mov rdx, rax
    rdx = v8746;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t309;
    *(uint8_t*)0x7fff001fee4e = t310;
    *(uint8_t*)0x7fff001fee4d = t311;
    *(uint8_t*)0x7fff001fee4c = t312;
    *(uint8_t*)0x7fff001fee4b = t313;
    *(uint8_t*)0x7fff001fee4a = t314;
    *(uint8_t*)0x7fff001fee49 = t315;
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
    *(uint8_t*)0x7fff001fee77 = t316;
    *(uint8_t*)0x7fff001fee76 = t317;
    *(uint8_t*)0x7fff001fee75 = t318;
    *(uint8_t*)0x7fff001fee74 = t319;
    *(uint8_t*)0x7fff001fee73 = t320;
    *(uint8_t*)0x7fff001fee72 = t321;
    *(uint8_t*)0x7fff001fee71 = t322;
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
    *(uint8_t*)0x7fff001fee97 = t323;
    *(uint8_t*)0x7fff001fee96 = t324;
    *(uint8_t*)0x7fff001fee95 = t325;
    *(uint8_t*)0x7fff001fee94 = t326;
    *(uint8_t*)0x7fff001fee93 = t327;
    *(uint8_t*)0x7fff001fee92 = t328;
    *(uint8_t*)0x7fff001fee91 = t329;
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
    *(uint8_t*)0x7fff001feecf = t330;
    *(uint8_t*)0x7fff001feece = t331;
    *(uint8_t*)0x7fff001feecd = t332;
    *(uint8_t*)0x7fff001feecc = t333;
    *(uint8_t*)0x7fff001feecb = t334;
    *(uint8_t*)0x7fff001feeca = t335;
    *(uint8_t*)0x7fff001feec9 = t336;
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
    *(uint8_t*)0x7fff001fee27 = t337;
    *(uint8_t*)0x7fff001fee26 = t338;
    *(uint8_t*)0x7fff001fee25 = t339;
    *(uint8_t*)0x7fff001fee24 = t340;
    *(uint8_t*)0x7fff001fee23 = t341;
    *(uint8_t*)0x7fff001fee22 = t342;
    *(uint8_t*)0x7fff001fee21 = t343;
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
    *(uint8_t*)0x7fff001fef2f = t344;
    *(uint8_t*)0x7fff001fef2e = t345;
    *(uint8_t*)0x7fff001fef2d = t346;
    *(uint8_t*)0x7fff001fef2c = t347;
    *(uint8_t*)0x7fff001fef2b = t348;
    *(uint8_t*)0x7fff001fef2a = t349;
    *(uint8_t*)0x7fff001fef29 = t350;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t351;
    *(uint8_t*)0x7fff001fef3e = t352;
    *(uint8_t*)0x7fff001fef3d = t353;
    *(uint8_t*)0x7fff001fef3c = t354;
    *(uint8_t*)0x7fff001fef3b = t355;
    *(uint8_t*)0x7fff001fef3a = t356;
    *(uint8_t*)0x7fff001fef39 = t357;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t358;
    *(uint8_t*)0x7fff001fef46 = t359;
    *(uint8_t*)0x7fff001fef45 = t360;
    *(uint8_t*)0x7fff001fef44 = t361;
    *(uint8_t*)0x7fff001fef43 = t362;
    *(uint8_t*)0x7fff001fef42 = t363;
    *(uint8_t*)0x7fff001fef41 = t364;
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
    *(uint8_t*)0x7fff001fef67 = t365;
    *(uint8_t*)0x7fff001fef66 = t366;
    *(uint8_t*)0x7fff001fef65 = t367;
    *(uint8_t*)0x7fff001fef64 = t368;
    *(uint8_t*)0x7fff001fef63 = t369;
    *(uint8_t*)0x7fff001fef62 = t370;
    *(uint8_t*)0x7fff001fef61 = t371;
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
    *(uint8_t*)0x7fff001fef97 = t372;
    *(uint8_t*)0x7fff001fef96 = t373;
    *(uint8_t*)0x7fff001fef95 = t374;
    *(uint8_t*)0x7fff001fef94 = t375;
    *(uint8_t*)0x7fff001fef93 = t376;
    *(uint8_t*)0x7fff001fef92 = t377;
    *(uint8_t*)0x7fff001fef91 = t378;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t379;
    *(uint8_t*)0x7fff001fef9e = t380;
    *(uint8_t*)0x7fff001fef9d = t381;
    *(uint8_t*)0x7fff001fef9c = t382;
    *(uint8_t*)0x7fff001fef9b = t383;
    *(uint8_t*)0x7fff001fef9a = t384;
    *(uint8_t*)0x7fff001fef99 = t385;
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
    *(uint8_t*)0x7fff001fefb7 = t386;
    *(uint8_t*)0x7fff001fefb6 = t387;
    *(uint8_t*)0x7fff001fefb5 = t388;
    *(uint8_t*)0x7fff001fefb4 = t389;
    *(uint8_t*)0x7fff001fefb3 = t390;
    *(uint8_t*)0x7fff001fefb2 = t391;
    *(uint8_t*)0x7fff001fefb1 = t392;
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

    // 0x1404098a3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14017ad33: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14017ad44: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1417d232e: push rbp
    *(uint8_t*)0x7fff001fee37 = t365;
    *(uint8_t*)0x7fff001fee36 = t366;
    *(uint8_t*)0x7fff001fee35 = t367;
    *(uint8_t*)0x7fff001fee34 = t368;
    *(uint8_t*)0x7fff001fee33 = t369;
    *(uint8_t*)0x7fff001fee32 = t370;
    *(uint8_t*)0x7fff001fee31 = t371;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1417d233d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x8f;
    *(uint8_t*)0x7fff001fed36 = 0x58;
    *(uint8_t*)0x7fff001fed35 = 0xcc;
    *(uint8_t*)0x7fff001fed34 = 0xd2;
    *(uint8_t*)0x7fff001fed33 = 0x5d;
    *(uint8_t*)0x7fff001fed32 = 0x41;
    *(uint8_t*)0x7fff001fed31 = 0xbc;
    *(uint64_t*)0x7fff001fed30 = v2792;

    // 0x1417d2349: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t393;
    *(uint8_t*)0x7fff001fed3e = t394;
    *(uint8_t*)0x7fff001fed3d = t395;
    *(uint8_t*)0x7fff001fed3c = t396;
    *(uint8_t*)0x7fff001fed3b = t397;
    *(uint8_t*)0x7fff001fed3a = t398;
    *(uint8_t*)0x7fff001fed39 = t399;
    *(uint64_t*)0x7fff001fed38 = v2805;

    // 0x1417d2355: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t400;
    *(uint8_t*)0x7fff001fee0e = t401;
    *(uint8_t*)0x7fff001fee0d = t402;
    *(uint8_t*)0x7fff001fee0c = t403;
    *(uint8_t*)0x7fff001fee0b = t404;
    *(uint8_t*)0x7fff001fee0a = t405;
    *(uint8_t*)0x7fff001fee09 = t406;
    *(uint64_t*)0x7fff001fee08 = v2818;

    // 0x1417d2380: cmp r14, rax
    *(bytes<0>*)<sym> = 0x406d9448ec7b1c1b;

    // 0x1417d2394: cmp r14, rax
    *(bytes<0>*)<sym> = 0x406d9448ec7b1c1c;

    // 0x1417d23cc: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t407;
    *(uint8_t*)0x7fff001fee06 = t408;
    *(uint8_t*)0x7fff001fee05 = t409;
    *(uint8_t*)0x7fff001fee04 = t410;
    *(uint8_t*)0x7fff001fee03 = t411;
    *(uint8_t*)0x7fff001fee02 = t412;
    *(uint8_t*)0x7fff001fee01 = t413;
    *(uint64_t*)0x7fff001fee00 = v2929;

    // 0x1417d23d8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t414;
    *(uint8_t*)0x7fff001fedb6 = t415;
    *(uint8_t*)0x7fff001fedb5 = t416;
    *(uint8_t*)0x7fff001fedb4 = t417;
    *(uint8_t*)0x7fff001fedb3 = t418;
    *(uint8_t*)0x7fff001fedb2 = t419;
    *(uint8_t*)0x7fff001fedb1 = t420;
    *(uint64_t*)0x7fff001fedb0 = v2942;

    // 0x1417d23e4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x3d;
    *(uint64_t*)0x7fff001fed48 = v2955;

    // 0x1417d23f3: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t421;
    *(uint8_t*)0x7fff001fecee = t422;
    *(uint8_t*)0x7fff001feced = t423;
    *(uint8_t*)0x7fff001fecec = t424;
    *(uint8_t*)0x7fff001feceb = t425;
    *(uint8_t*)0x7fff001fecea = t426;
    *(uint8_t*)0x7fff001fece9 = t427;
    *(uint64_t*)0x7fff001fece8 = v2968;

    // 0x1417d2402: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v2981;

    // 0x1417d2411: mov qword ptr [rbp - 0x150], rbx
    *(uint8_t*)0x7fff001fece7 = t428;
    *(uint8_t*)0x7fff001fece6 = t429;
    *(uint8_t*)0x7fff001fece5 = t430;
    *(uint8_t*)0x7fff001fece4 = t431;
    *(uint8_t*)0x7fff001fece3 = t432;
    *(uint8_t*)0x7fff001fece2 = t433;
    *(uint8_t*)0x7fff001fece1 = t434;
    *(uint64_t*)0x7fff001fece0 = v2994;

    // 0x1417d2428: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t435;
    *(uint8_t*)0x7fff001fee2e = t436;
    *(uint8_t*)0x7fff001fee2d = t437;
    *(uint8_t*)0x7fff001fee2c = t438;
    *(uint8_t*)0x7fff001fee2b = t439;
    *(uint8_t*)0x7fff001fee2a = t440;
    *(uint8_t*)0x7fff001fee29 = t441;
    *(uint64_t*)0x7fff001fee28 = v3009;

    // 0x1417d2434: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t442;
    *(uint8_t*)0x7fff001fed6e = t443;
    *(uint8_t*)0x7fff001fed6d = t444;
    *(uint8_t*)0x7fff001fed6c = t445;
    *(uint8_t*)0x7fff001fed6b = t446;
    *(uint8_t*)0x7fff001fed6a = t447;
    *(uint8_t*)0x7fff001fed69 = t448;
    *(uint64_t*)0x7fff001fed68 = v3022;

    // 0x1417d2443: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t449;
    *(uint8_t*)0x7fff001fed66 = t450;
    *(uint8_t*)0x7fff001fed65 = t451;
    *(uint8_t*)0x7fff001fed64 = t452;
    *(uint8_t*)0x7fff001fed63 = t453;
    *(uint8_t*)0x7fff001fed62 = t454;
    *(uint8_t*)0x7fff001fed61 = t455;
    *(uint64_t*)0x7fff001fed60 = v3035;

    // 0x1417d2452: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = t456;
    *(uint8_t*)0x7fff001fed96 = t457;
    *(uint8_t*)0x7fff001fed95 = t458;
    *(uint8_t*)0x7fff001fed94 = t459;
    *(uint8_t*)0x7fff001fed93 = t460;
    *(uint8_t*)0x7fff001fed92 = t461;
    *(uint8_t*)0x7fff001fed91 = t462;
    *(uint64_t*)0x7fff001fed90 = v3048;

    // 0x1417d2463: mov qword ptr [r9 + rdi], r8
    *(uint8_t*)0x7fff001fed8f = t463;
    *(uint8_t*)0x7fff001fed8e = t464;
    *(uint8_t*)0x7fff001fed8d = t465;
    *(uint8_t*)0x7fff001fed8c = t466;
    *(uint8_t*)0x7fff001fed8b = t467;
    *(uint8_t*)0x7fff001fed8a = t468;
    *(uint8_t*)0x7fff001fed89 = t469;
    *(uint64_t*)0x7fff001fed88 = v3007;

    // 0x1417d249b: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fed8f = t407;
    *(uint8_t*)0x7fff001fed8e = t408;
    *(uint8_t*)0x7fff001fed8d = t409;
    *(uint8_t*)0x7fff001fed8c = t410;
    *(uint8_t*)0x7fff001fed8b = t411;
    *(uint8_t*)0x7fff001fed8a = t412;
    *(uint8_t*)0x7fff001fed89 = t413;
    *(uint64_t*)0x7fff001fed88 = v2929;

    // 0x1417d24d3: mov qword ptr [r8 + rdi], rbx
    *(uint8_t*)0x7fff001fed8f = t428;
    *(uint8_t*)0x7fff001fed8e = t429;
    *(uint8_t*)0x7fff001fed8d = t430;
    *(uint8_t*)0x7fff001fed8c = t431;
    *(uint8_t*)0x7fff001fed8b = t432;
    *(uint8_t*)0x7fff001fed8a = t433;
    *(uint8_t*)0x7fff001fed89 = t434;
    *(uint64_t*)0x7fff001fed88 = v2994;

    // 0x1417d250b: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fed88 = v2907;

    // 0x1417d2543: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fed8f = t414;
    *(uint8_t*)0x7fff001fed8e = t415;
    *(uint8_t*)0x7fff001fed8d = t416;
    *(uint8_t*)0x7fff001fed8c = t417;
    *(uint8_t*)0x7fff001fed8b = t418;
    *(uint8_t*)0x7fff001fed8a = t419;
    *(uint8_t*)0x7fff001fed89 = t420;
    *(uint64_t*)0x7fff001fed88 = v2942;

    // 0x1417d257b: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fed8f = t449;
    *(uint8_t*)0x7fff001fed8e = t450;
    *(uint8_t*)0x7fff001fed8d = t451;
    *(uint8_t*)0x7fff001fed8c = t452;
    *(uint8_t*)0x7fff001fed8b = t453;
    *(uint8_t*)0x7fff001fed8a = t454;
    *(uint8_t*)0x7fff001fed89 = t455;
    *(uint64_t*)0x7fff001fed88 = v3035;

    // 0x1417d25b7: mov qword ptr [rdi + rsi], rax
    *(uint8_t*)0x7fff001fed8f = t470;
    *(uint8_t*)0x7fff001fed8e = t471;
    *(uint8_t*)0x7fff001fed8d = t472;
    *(uint8_t*)0x7fff001fed8c = t473;
    *(uint8_t*)0x7fff001fed8b = t474;
    *(uint8_t*)0x7fff001fed8a = t475;
    *(uint8_t*)0x7fff001fed89 = t476;
    *(uint64_t*)0x7fff001fed88 = v3435;

    // 0x1417d25ef: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fed8f = t442;
    *(uint8_t*)0x7fff001fed8e = t443;
    *(uint8_t*)0x7fff001fed8d = t444;
    *(uint8_t*)0x7fff001fed8c = t445;
    *(uint8_t*)0x7fff001fed8b = t446;
    *(uint8_t*)0x7fff001fed8a = t447;
    *(uint8_t*)0x7fff001fed89 = t448;
    *(uint64_t*)0x7fff001fed88 = v3022;

    // 0x1417d260d: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3521;

    // 0x1417d2648: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0xff;
    *(uint8_t*)0x7fff001fed55 = 0x80;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0xff;
    *(uint8_t*)0x7fff001fed52 = 0xe0;
    *(uint8_t*)0x7fff001fed51 = 0x10;
    *(uint64_t*)0x7fff001fed50 = v3583;

    // 0x1417d267d: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xf0;
    *(uint64_t*)0x7fff001fed40 = v2831;

    // 0x1417d2687: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xdb;
    *(uint8_t*)0x7fff001fed5e = 0x87;
    *(uint8_t*)0x7fff001fed5d = 0x59;
    *(uint8_t*)0x7fff001fed5c = 0x17;
    *(uint8_t*)0x7fff001fed5b = 0x8b;
    *(uint8_t*)0x7fff001fed5a = 0x5b;
    *(uint8_t*)0x7fff001fed59 = 0x49;
    *(uint64_t*)0x7fff001fed58 = v3654;

    // 0x1417d269c: cmp r14, r9
    *(bytes<0>*)<sym> = 0x2aa822430529f1d;

    // 0x1417d26af: cmp r14, r9
    *(bytes<0>*)<sym> = 0x2aa822430529f1e;

    // 0x1417d26e8: cmp r14, r8
    *(bytes<0>*)<sym> = 0xdb0ef8e14bef0a68;

    // 0x1417d26ef: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3774;

    // 0x1417d2768: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0xff;
    *(uint8_t*)0x7fff001fecf6 = 0xff;
    *(uint8_t*)0x7fff001fecf5 = 0xff;
    *(uint8_t*)0x7fff001fecf4 = 0xfe;
    *(uint8_t*)0x7fff001fecf3 = 0xbf;
    *(uint8_t*)0x7fff001fecf2 = 0xff;
    *(uint8_t*)0x7fff001fecf1 = 0xc2;
    *(uint64_t*)0x7fff001fecf0 = v3895;

    // 0x1417d2778: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x1417d27a9: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3708;

    // 0x1417d27d8: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v4069;

    // 0x1417d27e6: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x97;
    *(uint8_t*)0x7fff001fed06 = 0xf0;
    *(uint8_t*)0x7fff001fed05 = 0x2f;
    *(uint8_t*)0x7fff001fed04 = 0x85;
    *(uint8_t*)0x7fff001fed03 = 0xbe;
    *(uint8_t*)0x7fff001fed02 = 0xd;
    *(uint8_t*)0x7fff001fed01 = 0xa0;
    *(uint64_t*)0x7fff001fed00 = v4090;

    // 0x1417d27f7: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001fedaf = 0xa4;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0x1d;
    *(uint8_t*)0x7fff001fedac = 0x86;
    *(uint8_t*)0x7fff001fedab = 0x7d;
    *(uint8_t*)0x7fff001fedaa = 0x82;
    *(uint8_t*)0x7fff001feda9 = 0x26;
    *(uint64_t*)0x7fff001feda8 = v2833;

    // 0x1417d2879: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v4246;

    // 0x1417d2933: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4463;

    // 0x1417d2942: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v4492;

    // 0x1417d2951: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v4509;

    // 0x1417d295c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4536;

    // 0x1417d2963: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = t477;
    *(uint8_t*)0x7fff001fecfe = t478;
    *(uint8_t*)0x7fff001fecfd = t479;
    *(uint8_t*)0x7fff001fecfc = t480;
    *(uint8_t*)0x7fff001fecfb = t481;
    *(uint8_t*)0x7fff001fecfa = t482;
    *(uint8_t*)0x7fff001fecf9 = t483;
    *(uint64_t*)0x7fff001fecf8 = v4551;

    // 0x1417d29a7: mov qword ptr [r10 + r14], rcx
    *(uint8_t*)0x7fff001fed8f = 0xdb;
    *(uint8_t*)0x7fff001fed8e = 0x81;
    *(uint8_t*)0x7fff001fed8d = 0x1e;
    *(uint8_t*)0x7fff001fed8c = 0xf9;
    *(uint8_t*)0x7fff001fed8b = 0xfd;
    *(uint8_t*)0x7fff001fed8a = 0xe9;
    *(uint8_t*)0x7fff001fed89 = 0x14;
    *(uint64_t*)0x7fff001fed88 = v4633;

    // 0x1417d29c1: cmp r13, rax
    *(bytes<0>*)<sym> = t484;

    // 0x1417d29f6: and edx, r11d
    *(bytes<0>*)<sym> = t485;

    // 0x1417d29f9: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t486;
    *(uint8_t*)0x7fff001fed9e = t487;
    *(uint8_t*)0x7fff001fed9d = t488;
    *(uint8_t*)0x7fff001fed9c = t489;
    *(uint8_t*)0x7fff001fed9b = t490;
    *(uint8_t*)0x7fff001fed9a = t491;
    *(uint8_t*)0x7fff001fed99 = t492;
    *(uint64_t*)0x7fff001fed98 = v4728;

    // 0x1417d2aa0: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4916;

    // 0x1417d2aed: cmp r11, rcx
    *(bytes<0>*)<sym> = t493;

    // 0x1417d2af8: movzx eax, al
    *(bytes<0>*)<sym> = t494;
    *(bytes<0>*)<sym> = t495;

    // 0x1417d2afb: and ecx, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1417d2b00: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t497;
    *(uint8_t*)0x7fff001feda6 = t498;
    *(uint8_t*)0x7fff001feda5 = t499;
    *(uint8_t*)0x7fff001feda4 = t500;
    *(uint8_t*)0x7fff001feda3 = t501;
    *(uint8_t*)0x7fff001feda2 = t502;
    *(uint8_t*)0x7fff001feda1 = t503;
    *(uint64_t*)0x7fff001feda0 = v5026;

    // 0x1417d2b36: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t504;
    *(uint8_t*)0x7fff001fed16 = t505;
    *(uint8_t*)0x7fff001fed15 = t506;
    *(uint8_t*)0x7fff001fed14 = t507;
    *(uint8_t*)0x7fff001fed13 = t508;
    *(uint8_t*)0x7fff001fed12 = t509;
    *(uint8_t*)0x7fff001fed11 = t510;
    *(uint64_t*)0x7fff001fed10 = v5097;

    // 0x1417d2c23: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v5365;

    // 0x1417d2c73: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x86727efd82df56e1;

    // 0x1417d2c86: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v5476;

    // 0x1417d2cb9: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x4b;
    *(uint8_t*)0x7fff001fed1e = 0x57;
    *(uint8_t*)0x7fff001fed1d = 0xa2;
    *(uint8_t*)0x7fff001fed1c = 0x30;
    *(uint8_t*)0x7fff001fed1b = 0x29;
    *(uint8_t*)0x7fff001fed1a = 0xfa;
    *(uint8_t*)0x7fff001fed19 = 0xda;
    *(uint64_t*)0x7fff001fed18 = v5547;

    // 0x1417d2ccc: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t511;
    *(uint8_t*)0x7fff001fedfe = t512;
    *(uint8_t*)0x7fff001fedfd = t513;
    *(uint8_t*)0x7fff001fedfc = t514;
    *(uint8_t*)0x7fff001fedfb = t515;
    *(uint8_t*)0x7fff001fedfa = t516;
    *(uint8_t*)0x7fff001fedf9 = t517;
    *(uint64_t*)0x7fff001fedf8 = v5382;

    // 0x1417d2d8f: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v5795;

    // 0x1417d2dbd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v5852;

    // 0x1417d2dd7: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5880;

    // 0x1417d2dea: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5897;

    // 0x1417d2e2c: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5958;

    // 0x1417d2e47: cmp r15, rax
    *(bytes<0>*)<sym> = t518;

    // 0x1417d2e8d: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t519;
    *(uint8_t*)0x7fff001fedce = t520;
    *(uint8_t*)0x7fff001fedcd = t521;
    *(uint8_t*)0x7fff001fedcc = t522;
    *(uint8_t*)0x7fff001fedcb = t523;
    *(uint8_t*)0x7fff001fedca = t524;
    *(uint8_t*)0x7fff001fedc9 = t525;
    *(uint64_t*)0x7fff001fedc8 = v6074;

    // 0x1417d2ecd: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t526;
    *(uint8_t*)0x7fff001fee26 = t527;
    *(uint8_t*)0x7fff001fee25 = t528;
    *(uint8_t*)0x7fff001fee24 = t529;
    *(uint8_t*)0x7fff001fee23 = t530;
    *(uint8_t*)0x7fff001fee22 = t531;
    *(uint8_t*)0x7fff001fee21 = t532;
    *(uint64_t*)0x7fff001fee20 = v6166;

    // 0x1417d2f18: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t533;
    *(uint8_t*)0x7fff001fedde = t534;
    *(uint8_t*)0x7fff001feddd = t535;
    *(uint8_t*)0x7fff001feddc = t536;
    *(uint8_t*)0x7fff001feddb = t501;
    *(uint8_t*)0x7fff001fedda = t502;
    *(uint8_t*)0x7fff001fedd9 = t503;
    *(uint64_t*)0x7fff001fedd8 = v6245;

    // 0x1417d2f77: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6019;

    // 0x1417d2f82: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t537;
    *(uint8_t*)0x7fff001fede6 = t538;
    *(uint8_t*)0x7fff001fede5 = t539;
    *(uint8_t*)0x7fff001fede4 = t540;
    *(uint8_t*)0x7fff001fede3 = t541;
    *(uint8_t*)0x7fff001fede2 = t542;
    *(uint8_t*)0x7fff001fede1 = t543;
    *(uint64_t*)0x7fff001fede0 = v6432;

    // 0x1417d2f97: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6470;

    // 0x1417d2fa2: and edx, r8d
    *(bytes<0>*)<sym> = t544;

    // 0x1417d2fa5: and edx, 1
    *(bytes<0>*)<sym> = t545;

    // 0x1417d2fa8: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t546;
    *(uint8_t*)0x7fff001fedbe = t547;
    *(uint8_t*)0x7fff001fedbd = t548;
    *(uint8_t*)0x7fff001fedbc = t549;
    *(uint8_t*)0x7fff001fedbb = t550;
    *(uint8_t*)0x7fff001fedba = t551;
    *(uint8_t*)0x7fff001fedb9 = t552;
    *(uint64_t*)0x7fff001fedb8 = v6506;

    // 0x1417d2faf: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v6488;

    // 0x1417d2fd4: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t553;
    *(uint8_t*)0x7fff001fedee = t554;
    *(uint8_t*)0x7fff001feded = t555;
    *(uint8_t*)0x7fff001fedec = t556;
    *(uint8_t*)0x7fff001fedeb = t557;
    *(uint8_t*)0x7fff001fedea = t558;
    *(uint8_t*)0x7fff001fede9 = t559;
    *(uint64_t*)0x7fff001fede8 = v6573;

    // 0x1417d3034: or r14d, ebx
    *(bytes<0>*)<sym> = t560;

    // 0x1417d3037: cmp r8, r11
    *(bytes<0>*)<sym> = v6656;

    // 0x1417d303a: adc r9d, ebx
    *(bytes<0>*)<sym> = t561;

    // 0x1417d3040: cmp r8, rdx
    *(bytes<0>*)<sym> = v6656;

    // 0x1417d3043: sbb r9d, r14d
    *(bytes<0>*)<sym> = t562;

    // 0x1417d3088: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t563;
    *(uint8_t*)0x7fff001fedfe = t564;
    *(uint8_t*)0x7fff001fedfd = t565;
    *(uint8_t*)0x7fff001fedfc = t566;
    *(uint8_t*)0x7fff001fedfb = t567;
    *(uint8_t*)0x7fff001fedfa = t568;
    *(uint8_t*)0x7fff001fedf9 = t569;
    *(uint64_t*)0x7fff001fedf8 = v6816;

    // 0x1417d30f2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t570;
    *(uint8_t*)0x7fff001fedf6 = t571;
    *(uint8_t*)0x7fff001fedf5 = t572;
    *(uint8_t*)0x7fff001fedf4 = t573;
    *(uint8_t*)0x7fff001fedf3 = t574;
    *(uint8_t*)0x7fff001fedf2 = t575;
    *(uint8_t*)0x7fff001fedf1 = t576;
    *(uint64_t*)0x7fff001fedf0 = v6919;

    // 0x1417d30f9: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t577;
    *(uint8_t*)0x7fff001fedb6 = t578;
    *(uint8_t*)0x7fff001fedb5 = t579;
    *(uint8_t*)0x7fff001fedb4 = t580;
    *(uint8_t*)0x7fff001fedb3 = t581;
    *(uint8_t*)0x7fff001fedb2 = t582;
    *(uint8_t*)0x7fff001fedb1 = t583;
    *(uint64_t*)0x7fff001fedb0 = v6937;

    // 0x1417d3104: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t584;
    *(uint8_t*)0x7fff001fed26 = t585;
    *(uint8_t*)0x7fff001fed25 = t586;
    *(uint8_t*)0x7fff001fed24 = t587;
    *(uint8_t*)0x7fff001fed23 = t588;
    *(uint8_t*)0x7fff001fed22 = t589;
    *(uint8_t*)0x7fff001fed21 = t590;
    *(uint64_t*)0x7fff001fed20 = v6959;

    // 0x1417d3112: or eax, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1417d3114: lea r14d, [r12 + rcx]
    *(bytes<0>*)<sym> = t591;

    // 0x1417d3123: mov ebx, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1417d3125: and ebx, edx
    *(bytes<0>*)<sym> = t592;

    // 0x1417d3127: and esi, edx
    *(bytes<0>*)<sym> = t593;

    // 0x1417d3133: mov r10d, eax
    *(bytes<0>*)<sym> = t594;

    // 0x1417d3136: and r10d, edx
    *(bytes<0>*)<sym> = t595;

    // 0x1417d3140: lea r8d, [r11 + rax]
    *(bytes<0>*)<sym> = t594;

    // 0x1417d3144: or eax, r11d
    *(bytes<0>*)<sym> = t594;

    // 0x1417d3149: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d3151: cmp r14d, esi
    *(bytes<0>*)<sym> = t596;

    // 0x1417d315d: and esi, edx
    *(bytes<0>*)<sym> = t597;

    // 0x1417d3162: sub r8d, ebx
    *(bytes<0>*)<sym> = t598;

    // 0x1417d3165: and edx, r8d
    *(bytes<0>*)<sym> = t599;

    // 0x1417d3173: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t600;
    *(uint8_t*)0x7fff001fee06 = t601;
    *(uint8_t*)0x7fff001fee05 = t602;
    *(uint8_t*)0x7fff001fee04 = t603;
    *(uint8_t*)0x7fff001fee03 = t604;
    *(uint8_t*)0x7fff001fee02 = t605;
    *(uint8_t*)0x7fff001fee01 = t606;
    *(uint64_t*)0x7fff001fee00 = v7162;

    // 0x1417d317e: or r8d, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x1417d3183: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d318f: test r11d, 0x7fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1417d31a2: cmp edx, esi
    *(bytes<0>*)<sym> = t608;

    // 0x1417d31af: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = t609;
    *(uint8_t*)0x7fff001fee46 = t610;
    *(uint8_t*)0x7fff001fee45 = t611;
    *(uint8_t*)0x7fff001fee44 = t612;
    *(uint8_t*)0x7fff001fee43 = t613;
    *(uint8_t*)0x7fff001fee42 = t614;
    *(uint8_t*)0x7fff001fee41 = t615;
    *(uint64_t*)0x7fff001fee40 = v7269;

    // 0x1417d31b6: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t616;
    *(uint8_t*)0x7fff001fee4e = t617;
    *(uint8_t*)0x7fff001fee4d = t618;
    *(uint8_t*)0x7fff001fee4c = t619;
    *(uint8_t*)0x7fff001fee4b = t620;
    *(uint8_t*)0x7fff001fee4a = t621;
    *(uint8_t*)0x7fff001fee49 = t622;
    *(uint64_t*)0x7fff001fee48 = v7282;

    // 0x1417d31be: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t623;
    *(uint8_t*)0x7fff001fee76 = t624;
    *(uint8_t*)0x7fff001fee75 = t625;
    *(uint8_t*)0x7fff001fee74 = t626;
    *(uint8_t*)0x7fff001fee73 = t627;
    *(uint8_t*)0x7fff001fee72 = t628;
    *(uint8_t*)0x7fff001fee71 = t629;
    *(uint64_t*)0x7fff001fee70 = v7295;

    // 0x1417d31c6: mov qword ptr [rdi + 0x50], rsi
    *(uint8_t*)0x7fff001fee97 = t630;
    *(uint8_t*)0x7fff001fee96 = t631;
    *(uint8_t*)0x7fff001fee95 = t632;
    *(uint8_t*)0x7fff001fee94 = t633;
    *(uint8_t*)0x7fff001fee93 = t634;
    *(uint8_t*)0x7fff001fee92 = t635;
    *(uint8_t*)0x7fff001fee91 = t636;
    *(uint64_t*)0x7fff001fee90 = v7308;

    // 0x1417d31ca: mov qword ptr [rdi + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t637;
    *(uint8_t*)0x7fff001feece = t638;
    *(uint8_t*)0x7fff001feecd = t639;
    *(uint8_t*)0x7fff001feecc = t640;
    *(uint8_t*)0x7fff001feecb = t641;
    *(uint8_t*)0x7fff001feeca = t642;
    *(uint8_t*)0x7fff001feec9 = t643;
    *(uint64_t*)0x7fff001feec8 = v6849;

    // 0x1417d31d8: mov qword ptr [rdi + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t644;
    *(uint8_t*)0x7fff001feeee = t645;
    *(uint8_t*)0x7fff001feeed = t646;
    *(uint8_t*)0x7fff001feeec = t647;
    *(uint8_t*)0x7fff001feeeb = t648;
    *(uint8_t*)0x7fff001feeea = t649;
    *(uint8_t*)0x7fff001feee9 = t650;
    *(uint64_t*)0x7fff001feee8 = v7332;

    // 0x1417d31e2: add eax, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x1417d31e4: neg eax
    *(bytes<0>*)<sym> = t652;

    // 0x1417d31e8: test eax, 0x7fffff
    *(bytes<0>*)<sym> = t653;

    // 0x1417d31f0: and edx, ebx
    *(bytes<0>*)<sym> = t654;

    // 0x1417d31f2: or edx, ecx
    *(bytes<0>*)<sym> = t655;

    // 0x1417d31f4: add edx, r8d
    *(bytes<0>*)<sym> = t656;

    // 0x1417d31f7: add r12d, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t607;

    // 0x1417d31fe: sub r12d, edx
    *(bytes<0>*)<sym> = t657;

    // 0x1417d3246: mov qword ptr [rdi + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t658;
    *(uint8_t*)0x7fff001fef2e = t659;
    *(uint8_t*)0x7fff001fef2d = t660;
    *(uint8_t*)0x7fff001fef2c = t661;
    *(uint8_t*)0x7fff001fef2b = t662;
    *(uint8_t*)0x7fff001fef2a = t663;
    *(uint8_t*)0x7fff001fef29 = t664;
    *(uint64_t*)0x7fff001fef28 = v7527;

    // 0x1417d329a: mov qword ptr [rdi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t665;
    *(uint8_t*)0x7fff001fef36 = t666;
    *(uint8_t*)0x7fff001fef35 = t667;
    *(uint8_t*)0x7fff001fef34 = t668;
    *(uint8_t*)0x7fff001fef33 = t669;
    *(uint8_t*)0x7fff001fef32 = t670;
    *(uint8_t*)0x7fff001fef31 = t671;
    *(uint64_t*)0x7fff001fef30 = v7604;

    // 0x1417d32ba: mov qword ptr [rdi + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t672;
    *(uint8_t*)0x7fff001fef3e = t673;
    *(uint8_t*)0x7fff001fef3d = t674;
    *(uint8_t*)0x7fff001fef3c = t675;
    *(uint8_t*)0x7fff001fef3b = t676;
    *(uint8_t*)0x7fff001fef3a = t677;
    *(uint8_t*)0x7fff001fef39 = t678;
    *(uint64_t*)0x7fff001fef38 = v7639;

    // 0x1417d338c: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t679;
    *(uint8_t*)0x7fff001fef96 = t680;
    *(uint8_t*)0x7fff001fef95 = t681;
    *(uint8_t*)0x7fff001fef94 = t682;
    *(uint8_t*)0x7fff001fef93 = t683;
    *(uint8_t*)0x7fff001fef92 = t684;
    *(uint8_t*)0x7fff001fef91 = t685;
    *(uint64_t*)0x7fff001fef90 = v7845;

    // 0x1417d33d6: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t686;
    *(uint8_t*)0x7fff001fef9e = t687;
    *(uint8_t*)0x7fff001fef9d = t688;
    *(uint8_t*)0x7fff001fef9c = t689;
    *(uint8_t*)0x7fff001fef9b = t690;
    *(uint8_t*)0x7fff001fef9a = t691;
    *(uint8_t*)0x7fff001fef99 = t692;
    *(uint64_t*)0x7fff001fef98 = v7946;

    // 0x1417d3416: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t693;
    *(uint8_t*)0x7fff001fefb6 = t694;
    *(uint8_t*)0x7fff001fefb5 = t695;
    *(uint8_t*)0x7fff001fefb4 = t696;
    *(uint8_t*)0x7fff001fefb3 = t697;
    *(uint8_t*)0x7fff001fefb2 = t698;
    *(uint8_t*)0x7fff001fefb1 = t699;
    *(uint64_t*)0x7fff001fefb0 = v8024;

    // 0x1417d34fd: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t700;
    *(uint8_t*)0x7fff001fefde = t701;
    *(uint8_t*)0x7fff001fefdd = t702;
    *(uint8_t*)0x7fff001fefdc = t703;
    *(uint8_t*)0x7fff001fefdb = t704;
    *(uint8_t*)0x7fff001fefda = t705;
    *(uint8_t*)0x7fff001fefd9 = t706;
    *(uint64_t*)0x7fff001fefd8 = v8280;

    // 0x1417d350f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8301;

    // 0x14041ac03: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xac;
    *(uint64_t*)0x7fff001fee38 = 0x14041ac08;

    // 0x14041ac10: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xac;
    *(uint64_t*)0x7fff001feff8 = 0x14041ac14;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t707;
    *(uint8_t*)0x7fff001feff6 = t708;
    *(uint8_t*)0x7fff001feff5 = t709;
    *(uint8_t*)0x7fff001feff4 = t710;
    *(uint8_t*)0x7fff001feff3 = t711;
    *(uint8_t*)0x7fff001feff2 = t712;
    *(uint8_t*)0x7fff001feff1 = t713;
    *(uint64_t*)0x7fff001feff0 = v8560;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t714;
    *(uint8_t*)0x7fff001fefee = t715;
    *(uint8_t*)0x7fff001fefed = t716;
    *(uint8_t*)0x7fff001fefec = t717;
    *(uint8_t*)0x7fff001fefeb = t718;
    *(uint8_t*)0x7fff001fefea = t719;
    *(uint8_t*)0x7fff001fefe9 = t720;
    *(uint64_t*)0x7fff001fefe8 = v8568;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t721;
    *(uint8_t*)0x7fff001fefe6 = t722;
    *(uint8_t*)0x7fff001fefe5 = t723;
    *(uint8_t*)0x7fff001fefe4 = t724;
    *(uint8_t*)0x7fff001fefe3 = t725;
    *(uint8_t*)0x7fff001fefe2 = t726;
    *(uint8_t*)0x7fff001fefe1 = t727;
    *(uint64_t*)0x7fff001fefe0 = v8600;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t728;
    *(uint8_t*)0x7fff001fefde = t729;
    *(uint8_t*)0x7fff001fefdd = t730;
    *(uint8_t*)0x7fff001fefdc = t731;
    *(uint8_t*)0x7fff001fefdb = t732;
    *(uint8_t*)0x7fff001fefda = t733;
    *(uint8_t*)0x7fff001fefd9 = t734;
    *(uint64_t*)0x7fff001fefd8 = v8598;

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
    *(uint8_t*)0x0 = t735;
    *(uint8_t*)0x0 = t735;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t736;
    *(uint8_t*)0x0 = t736;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t737;
    *(uint8_t*)0x0 = t737;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t738;
    *(uint8_t*)0x0 = t738;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t739;
    *(uint8_t*)0x0 = t739;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t740;
    *(uint8_t*)0x0 = t740;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t741;
    *(uint8_t*)0x0 = t741;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t742;
    *(uint8_t*)0x0 = t742;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t743;
    *(uint8_t*)0x0 = t743;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t744;
    *(uint8_t*)0x0 = t744;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t745;
    *(uint8_t*)0x0 = t745;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t746;
    *(uint8_t*)0x0 = t746;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t747;
    *(uint8_t*)0x0 = t747;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t748;
    *(uint8_t*)0x0 = t748;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t749;
    *(uint8_t*)0x0 = t749;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t750;
    *(uint8_t*)0x0 = t750;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t751;
    *(uint8_t*)0x0 = t751;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t752;
    *(uint8_t*)0x0 = t752;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t753;
    *(uint8_t*)0x0 = t753;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t754;
    *(uint8_t*)0x0 = t754;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t755;
    *(uint8_t*)0x0 = t755;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t756;
    *(uint8_t*)0x0 = t756;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t757;
    *(uint8_t*)0x0 = t757;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t758;
    *(uint8_t*)0x0 = t758;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t759;
    *(uint8_t*)0x0 = t759;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t760;
    *(uint8_t*)0x0 = t760;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t761;
    *(uint8_t*)0x0 = t761;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t762;
    *(uint8_t*)0x0 = t762;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t763;
    *(uint8_t*)0x0 = t763;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t764;
    *(uint8_t*)0x0 = t764;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t765;
    *(uint8_t*)0x0 = t765;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t766;
    *(uint8_t*)0x0 = t766;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t767;
    *(uint8_t*)0x0 = t767;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t768;
    *(uint8_t*)0x0 = t768;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t769;
    *(uint8_t*)0x0 = t769;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t770;
    *(uint8_t*)0x0 = t770;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t771;
    *(uint8_t*)0x0 = t771;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t772;
    *(uint8_t*)0x0 = t772;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t773;
    *(uint8_t*)0x0 = t773;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t774;
    *(uint8_t*)0x0 = t774;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t775;
    *(uint8_t*)0x0 = t775;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t776;
    *(uint8_t*)0x0 = t776;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t777;
    *(uint8_t*)0x0 = t777;
```
