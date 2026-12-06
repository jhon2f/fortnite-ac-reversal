# Devirtualized pseudocode — chain driver_1404549bc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404549bc` |
| seed | `0x7f69f4df4f02ba7b` |
| insns_emulated | `3802` |
| expected_insns | `1136` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x283ae8988917128a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1061 |
| raw mem_writes | 6549 |
| stmts after lifting | 2486 |
| constant-only writes before fold | 1351 |
| constant-only writes after fold  | 1351 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 770 |
| CSE duplicate RHS avoided | 81 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.44 |

## Final register state (meta.final_regs)

```
   rax = 0x283ae8988916fe32
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x283ae8988917128c
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2992)
    t2 = (v4557 * v3060)
    t3 = (v4564 + v4547)
    t4 = (v4568 - v4578)
    t5 = (v4704 ^ v4700)
    t6 = (v4706 * v4700)
    t7 = (v4717 >> 0x3c)
    t8 = (v4726 >> 0x20)
    t9 = (v4728 >> (zext<64>(extract<7:0>(v4719)) & 0x3f))
   t10 = (v4744 ^ v4742)
   t11 = (v4746 * v4742)
   t12 = (v4757 >> 0x3c)
   t13 = (v4766 >> 0x20)
   t14 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t15 = (v4735 ^ v4713)
   t16 = (v4782 * v4700)
   t17 = (v4775 ^ v4753)
   t18 = (v4793 * v4742)
   t19 = (v4800 ^ v4789)
   t20 = (v4811 + v4804)
   t21 = (v4823 ^ v4821)
   t22 = (v4825 * v4821)
   t23 = (v4836 >> 0x3c)
   t24 = (v4845 >> 0x20)
   t25 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t26 = (v4854 ^ v4832)
   t27 = (v4861 * v4821)
   t28 = (v4868 ^ v4789)
   t29 = (v4879 ^ v4872)
   t30 = (v4890 ^ v4888)
   t31 = (v4892 * v4888)
   t32 = (v4903 >> 0x3c)
   t33 = (v4912 >> 0x20)
   t34 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t35 = (v4921 ^ v4899)
   t36 = (v4928 * v4888)
   t37 = (v4935 ^ v4789)
   t38 = (v4946 ^ v4939)
   t39 = (v4948 | v4881)
   t40 = concat(0x0, ((v4998 == 1) ? 0x1 : 0x0))
   t41 = (v5004 ^ v5002)
   t42 = (v5006 * v5002)
   t43 = (v5017 >> 0x3c)
   t44 = (v5026 >> 0x20)
   t45 = (v5028 >> (zext<64>(extract<7:0>(v5019)) & 0x3f))
   t46 = (v5035 ^ v5013)
   t47 = (v5059 * v5002)
   t48 = (v5066 ^ v4789)
   t49 = concat(0x0, ((v5092 == 1) ? 0x1 : 0x0))
   t50 = (v5100 ^ v5096)
   t51 = (v5102 * v5096)
   t52 = (v5113 >> 0x3c)
   t53 = (v5122 >> 0x20)
   t54 = (v5124 >> (zext<64>(extract<7:0>(v5115)) & 0x3f))
   t55 = zext<?>(v5138)
   t56 = (v5139 * v4813)
   t57 = (v5131 ^ v5109)
   t58 = (v5150 * v5096)
   t59 = (v5163 ^ v5161)
   t60 = (v5165 * v5161)
   t61 = (v5176 >> 0x3c)
   t62 = (v5185 >> 0x20)
   t63 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t64 = (v5194 ^ v5172)
   t65 = (v5201 * v5161)
   t66 = (v5157 ^ v5208)
   t67 = (v5221 ^ v5219)
   t68 = (v5223 * v5219)
   t69 = (v5234 >> 0x3c)
   t70 = (v5243 >> 0x20)
   t71 = (v5245 >> (zext<64>(extract<7:0>(v5236)) & 0x3f))
   t72 = (v5259 ^ v5212)
   t73 = (v5252 ^ v5230)
   t74 = (v5281 * v5219)
   t75 = (v5288 ^ v5208)
   t76 = (v5299 ^ v5292)
   t77 = concat(0x0, ((v5313 == 1) ? 0x1 : 0x0))
   t78 = (v5330 ^ v5328)
   t79 = (v5332 * v5328)
   t80 = (v5343 >> 0x3c)
   t81 = (v5352 >> 0x20)
   t82 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t83 = (v5361 ^ v5339)
   t84 = (v5398 * v5328)
   t85 = (v5405 ^ v5208)
   t86 = (v5416 ^ v5409)
   t87 = (v5308 | v5268)
   t88 = (v5436 | v5418)
   t89 = concat(0x0, ((v5455 == 0) ? 0x1 : 0x0))
   t90 = zext<?>(v5650)
   t91 = (v5669 - v5146)
   t92 = (v5671 + 0x923ba)
   t93 = (v5679 * v5651)
   t94 = (v5687 + v5146)
   t95 = (v5912 - v5904)
   t96 = (v5922 + v5914)
   t97 = (v6231 - v5978)
   t98 = (v6330 - v5978)
   t99 = (v6337 - v6241)
  t100 = (v6355 ^ v6353)
  t101 = (v6357 * v6353)
  t102 = (v6368 >> 0x3c)
  t103 = (v6377 >> 0x20)
  t104 = (v6379 >> (zext<64>(extract<7:0>(v6370)) & 0x3f))
  t105 = (v6393 + v6345)
  t106 = (v6386 ^ v6364)
  t107 = (v6403 * v6353)
  t108 = (v6416 ^ v6414)
  t109 = (v6418 * v6414)
  t110 = (v6429 >> 0x3c)
  t111 = (v6438 >> 0x20)
  t112 = (v6440 >> (zext<64>(extract<7:0>(v6431)) & 0x3f))
  t113 = (v6447 ^ v6425)
  t114 = (v6454 * v6414)
  t115 = (v6410 ^ v6461)
  t116 = (v6472 ^ v6465)
  t117 = (v6483 ^ v6481)
  t118 = (v6485 * v6481)
  t119 = (v6496 >> 0x3c)
  t120 = (v6505 >> 0x20)
  t121 = (v6507 >> (zext<64>(extract<7:0>(v6498)) & 0x3f))
  t122 = (v6514 ^ v6492)
  t123 = (v6521 * v6481)
  t124 = (v6528 ^ v6461)
  t125 = (v6539 ^ v6532)
  t126 = (v6565 + v5978)
  t127 = (v6575 - v6567)
  t128 = (v6541 | v6474)
  t129 = concat(extract<63:8>(v6474), ((v6607 == 1) ? 0x1 : 0x0))
  t130 = (v6613 ^ v6611)
  t131 = (v6617 * v6611)
  t132 = (v6628 >> 0x3c)
  t133 = (v6637 >> 0x20)
  t134 = (v6639 >> (zext<64>(extract<7:0>(v6630)) & 0x3f))
  t135 = concat(extract<63:8>(v6474), 0x0)
  t136 = (v6646 ^ v6624)
  t137 = (v6660 * v6611)
  t138 = (v6667 ^ v6461)
  t139 = concat(0x0, ((v6686 == 1) ? 0x1 : 0x0))
  t140 = (v6707 ^ v6703)
  t141 = (v6709 * v6703)
  t142 = (v6720 >> 0x3c)
  t143 = (v6729 >> 0x20)
  t144 = (v6731 >> (zext<64>(extract<7:0>(v6722)) & 0x3f))
  t145 = (v6738 ^ v6716)
  t146 = (v6745 * v6703)
  t147 = (v6752 ^ v6461)
  t148 = (v6774 - v5978)
  t149 = (v6776 - v6241)
  t150 = (v6808 + v6800)
  t151 = (v6567 + v2805)
  t152 = (v6834 + v6826)
  t153 = (v6893 - v6884)
  t154 = (v6895 + v6903)
  t155 = (v6920 | v5261)
  t156 = concat(0x0, ((v6927 == 1) ? 0x1 : 0x0))
  t157 = zext<?>(v6933)
  t158 = (v6979 * v6905)
  t159 = zext<?>(v6985)
  t160 = (v6986 - v6981)
  t161 = (v6988 - v6884)
  t162 = (v6996 + v6903)
  t163 = (v6905 - v7012)
  t164 = (v7016 - v6981)
  t165 = (v6981 + v6884)
  t166 = (v7032 + v7012)
  t167 = (v7048 + v7040)
  t168 = (v7088 * v7090)
  t169 = zext<?>(v7119)
  t170 = (v7122 * v7120)
  t171 = (v7120 - v7128)
  t172 = (v7130 * v7138)
  t173 = (v7124 - v7128)
  t174 = (v7144 - v7140)
  t175 = (v7128 + v7164)
  t176 = -(v7164)
  t177 = (v7208 + v7172)
  t178 = (v7273 * v7138)
  t179 = (v7367 + v7373)
  t180 = (v7461 - v7465)
  t181 = -(v7489)
  t182 = (v7505 + v7481)
  t183 = (v7540 * v6972)
  t184 = (v7552 - v7548)
  t185 = (v7548 + v7521)
  t186 = (v7595 - v7568)
  t187 = (v7604 - v7589)
  t188 = (v7622 + v7614)
  t189 = (v7612 + v7589)
  t190 = (v7640 + v7632)
  t191 = (v7664 * v7662)
  t192 = (v7693 * v7695)
  t193 = (v7695 - v7701)
  t194 = (v7711 | v7713)
  t195 = (v7722 * v7703)
  t196 = (v7697 - v7701)
  t197 = (v7733 - v7729)
  t198 = (v7753 + v7701)
  t199 = (v7778 - v7780)
  t200 = (v7782 + v7771)
  t201 = (v7798 + v7790)
  t202 = (v7800 * v7713)
  t203 = (v7780 + v7844)
  t204 = (v7895 - v7848)
  t205 = -(v7921)
  t206 = (v7939 + v7913)
  t207 = (v7951 - v7953)
  t208 = zext<?>(v8098)
  t209 = (v8099 | v7937)
  t210 = (v8106 * v7955)
  t211 = (v8113 + v7953)
  t212 = (v8136 * v8138)
  t213 = (v8138 - v8144)
  t214 = (v8146 * v8154)
  t215 = (v8140 - v8144)
  t216 = (v8160 - v8156)
  t217 = (v8144 + v8182)
  t218 = -(v8182)
  t219 = (v8206 + v8190)
  t220 = (v8422 + v6756)
  t221 = (v8449 * v8154)
  t222 = (v8451 * v8457)
  t223 = (v8463 + v8459)
  t224 = (v8485 + v8477)
  t225 = (v8477 - v8495)
  t226 = (v8509 + v8507)
  t227 = (v8531 + v8523)
  t228 = (v8453 + v8367)
  t229 = (v8553 + v8495)
  t230 = (v8585 + v8577)
  t231 = (v8587 + v7974)
  t232 = extract<63:56>(v2048)
  t233 = extract<55:48>(v2048)
  t234 = extract<47:40>(v2048)
  t235 = extract<39:32>(v2048)
  t236 = extract<31:24>(v2048)
  t237 = extract<23:16>(v2048)
  t238 = extract<15:8>(v2048)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2054)
  t247 = extract<55:48>(v2054)
  t248 = extract<47:40>(v2054)
  t249 = extract<39:32>(v2054)
  t250 = extract<31:24>(v2054)
  t251 = extract<23:16>(v2054)
  t252 = extract<15:8>(v2054)
  t253 = extract<63:56>(v2058)
  t254 = extract<55:48>(v2058)
  t255 = extract<47:40>(v2058)
  t256 = extract<39:32>(v2058)
  t257 = extract<31:24>(v2058)
  t258 = extract<23:16>(v2058)
  t259 = extract<15:8>(v2058)
  t260 = extract<63:56>(v2056)
  t261 = extract<55:48>(v2056)
  t262 = extract<47:40>(v2056)
  t263 = extract<39:32>(v2056)
  t264 = extract<31:24>(v2056)
  t265 = extract<23:16>(v2056)
  t266 = extract<15:8>(v2056)
  t267 = extract<63:56>(v2051)
  t268 = extract<55:48>(v2051)
  t269 = extract<47:40>(v2051)
  t270 = extract<39:32>(v2051)
  t271 = extract<31:24>(v2051)
  t272 = extract<23:16>(v2051)
  t273 = extract<15:8>(v2051)
  t274 = extract<63:56>(v2053)
  t275 = extract<55:48>(v2053)
  t276 = extract<47:40>(v2053)
  t277 = extract<39:32>(v2053)
  t278 = extract<31:24>(v2053)
  t279 = extract<23:16>(v2053)
  t280 = extract<15:8>(v2053)
  t281 = extract<63:56>(v2055)
  t282 = extract<55:48>(v2055)
  t283 = extract<47:40>(v2055)
  t284 = extract<39:32>(v2055)
  t285 = extract<31:24>(v2055)
  t286 = extract<23:16>(v2055)
  t287 = extract<15:8>(v2055)
  t288 = extract<63:56>(v2057)
  t289 = extract<55:48>(v2057)
  t290 = extract<47:40>(v2057)
  t291 = extract<39:32>(v2057)
  t292 = extract<31:24>(v2057)
  t293 = extract<23:16>(v2057)
  t294 = extract<15:8>(v2057)
  t295 = extract<63:56>(v2403)
  t296 = extract<55:48>(v2403)
  t297 = extract<47:40>(v2403)
  t298 = extract<39:32>(v2403)
  t299 = extract<31:24>(v2403)
  t300 = extract<23:16>(v2403)
  t301 = extract<15:8>(v2403)
  t302 = extract<63:56>(v2059)
  t303 = extract<55:48>(v2059)
  t304 = extract<47:40>(v2059)
  t305 = extract<39:32>(v2059)
  t306 = extract<31:24>(v2059)
  t307 = extract<23:16>(v2059)
  t308 = extract<15:8>(v2059)
  t309 = extract<63:56>(v2049)
  t310 = extract<55:48>(v2049)
  t311 = extract<47:40>(v2049)
  t312 = extract<39:32>(v2049)
  t313 = extract<31:24>(v2049)
  t314 = extract<23:16>(v2049)
  t315 = extract<15:8>(v2049)
  t316 = extract<63:56>(v2818)
  t317 = extract<55:48>(v2818)
  t318 = extract<47:40>(v2818)
  t319 = extract<39:32>(v2818)
  t320 = extract<31:24>(v2818)
  t321 = extract<23:16>(v2818)
  t322 = extract<15:8>(v2818)
  t323 = extract<31:0>(v2050)
  t324 = extract<63:56>(v2993)
  t325 = extract<55:48>(v2993)
  t326 = extract<47:40>(v2993)
  t327 = extract<39:32>(v2993)
  t328 = extract<63:56>(v3008)
  t329 = extract<55:48>(v3008)
  t330 = extract<47:40>(v3008)
  t331 = extract<39:32>(v3008)
  t332 = extract<31:24>(v3008)
  t333 = extract<23:16>(v3008)
  t334 = extract<15:8>(v3008)
  t335 = extract<63:56>(v3021)
  t336 = extract<55:48>(v3021)
  t337 = extract<47:40>(v3021)
  t338 = extract<39:32>(v3021)
  t339 = extract<31:24>(v3021)
  t340 = extract<23:16>(v3021)
  t341 = extract<15:8>(v3021)
  t342 = extract<63:56>(v3060)
  t343 = extract<55:48>(v3060)
  t344 = extract<47:40>(v3060)
  t345 = extract<39:32>(v3060)
  t346 = extract<31:24>(v3060)
  t347 = extract<23:16>(v3060)
  t348 = extract<15:8>(v3060)
  t349 = extract<63:56>(v3073)
  t350 = extract<55:48>(v3073)
  t351 = extract<47:40>(v3073)
  t352 = extract<39:32>(v3073)
  t353 = extract<31:24>(v3073)
  t354 = extract<23:16>(v3073)
  t355 = extract<15:8>(v3073)
  t356 = extract<63:56>(v3086)
  t357 = extract<55:48>(v3086)
  t358 = extract<47:40>(v3086)
  t359 = extract<39:32>(v3086)
  t360 = extract<31:24>(v3086)
  t361 = extract<23:16>(v3086)
  t362 = extract<15:8>(v3086)
  t363 = extract<63:56>(v3099)
  t364 = extract<55:48>(v3099)
  t365 = extract<47:40>(v3099)
  t366 = extract<39:32>(v3099)
  t367 = extract<31:24>(v3099)
  t368 = extract<23:16>(v3099)
  t369 = extract<15:8>(v3099)
  t370 = extract<63:56>(v3112)
  t371 = extract<55:48>(v3112)
  t372 = extract<47:40>(v3112)
  t373 = extract<39:32>(v3112)
  t374 = extract<31:24>(v3112)
  t375 = extract<23:16>(v3112)
  t376 = extract<15:8>(v3112)
  t377 = extract<63:56>(v3125)
  t378 = extract<55:48>(v3125)
  t379 = extract<47:40>(v3125)
  t380 = extract<39:32>(v3125)
  t381 = extract<31:24>(v3125)
  t382 = extract<23:16>(v3125)
  t383 = extract<15:8>(v3125)
  t384 = extract<63:56>(v4178)
  t385 = extract<55:48>(v4178)
  t386 = extract<47:40>(v4178)
  t387 = extract<39:32>(v4178)
  t388 = extract<31:24>(v4178)
  t389 = extract<23:16>(v4178)
  t390 = extract<15:8>(v4178)
  t391 = extract<63:56>(v4424)
  t392 = extract<55:48>(v4424)
  t393 = extract<47:40>(v4424)
  t394 = extract<39:32>(v4424)
  t395 = extract<31:24>(v4424)
  t396 = extract<23:16>(v4424)
  t397 = extract<15:8>(v4424)
  t398 = extract<63:56>(v5044)
  t399 = extract<55:48>(v5044)
  t400 = extract<47:40>(v5044)
  t401 = extract<39:32>(v5044)
  t402 = extract<31:24>(v5044)
  t403 = extract<23:16>(v5044)
  t404 = extract<15:8>(v5044)
  t405 = (v5070 - v5077)
  t406 = (extract<31:0>(v5094) & extract<31:0>(v5000))
  t407 = extract<63:56>(v5261)
  t408 = extract<55:48>(v5261)
  t409 = extract<47:40>(v5261)
  t410 = extract<39:32>(v5261)
  t411 = extract<31:24>(v5261)
  t412 = extract<23:16>(v5261)
  t413 = extract<15:8>(v5261)
  t414 = extract<63:56>(v5418)
  t415 = extract<55:48>(v5418)
  t416 = extract<47:40>(v5418)
  t417 = extract<39:32>(v5418)
  t418 = extract<31:24>(v5418)
  t419 = extract<23:16>(v5418)
  t420 = extract<15:8>(v5418)
  t421 = (extract<31:0>(v5459) & 0x1)
  t422 = extract<63:56>(v5651)
  t423 = extract<55:48>(v5651)
  t424 = extract<47:40>(v5651)
  t425 = extract<39:32>(v5651)
  t426 = extract<31:24>(v5650)
  t427 = extract<23:16>(v5650)
  t428 = extract<15:8>(v5650)
  t429 = (v6671 - v6678)
  t430 = extract<63:56>(v6756)
  t431 = extract<55:48>(v6756)
  t432 = extract<47:40>(v6756)
  t433 = extract<39:32>(v6756)
  t434 = extract<31:24>(v6756)
  t435 = extract<23:16>(v6756)
  t436 = extract<15:8>(v6756)
  t437 = extract<63:56>(v6861)
  t438 = extract<55:48>(v6861)
  t439 = extract<47:40>(v6861)
  t440 = extract<39:32>(v6861)
  t441 = extract<31:24>(v6861)
  t442 = extract<23:16>(v6861)
  t443 = extract<15:8>(v6861)
  t444 = (extract<31:0>(v6931) & extract<31:0>(v6929))
  t445 = extract<63:56>(v6950)
  t446 = extract<55:48>(v6950)
  t447 = extract<47:40>(v6950)
  t448 = extract<39:32>(v6950)
  t449 = extract<31:24>(v6933)
  t450 = extract<23:16>(v6933)
  t451 = extract<15:8>(v6933)
  t452 = extract<31:0>(v6705)
  t453 = extract<63:56>(v7069)
  t454 = extract<55:48>(v7069)
  t455 = extract<47:40>(v7069)
  t456 = extract<39:32>(v7069)
  t457 = extract<31:24>(v7069)
  t458 = extract<23:16>(v7069)
  t459 = extract<15:8>(v7069)
  t460 = extract<63:56>(v7100)
  t461 = extract<55:48>(v7100)
  t462 = extract<47:40>(v7100)
  t463 = extract<39:32>(v7100)
  t464 = extract<31:24>(v7100)
  t465 = extract<23:16>(v7100)
  t466 = extract<15:8>(v7100)
  t467 = extract<31:0>(v6891)
  t468 = extract<63:56>(v7674)
  t469 = extract<55:48>(v7674)
  t470 = extract<47:40>(v7674)
  t471 = extract<39:32>(v7674)
  t472 = extract<31:24>(v7674)
  t473 = extract<23:16>(v7674)
  t474 = extract<15:8>(v7674)
  t475 = extract<63:56>(v7974)
  t476 = extract<55:48>(v7974)
  t477 = extract<47:40>(v7974)
  t478 = extract<39:32>(v7974)
  t479 = extract<31:24>(v7974)
  t480 = extract<23:16>(v7974)
  t481 = extract<15:8>(v7974)
  t482 = extract<63:56>(v7987)
  t483 = extract<55:48>(v7987)
  t484 = extract<47:40>(v7987)
  t485 = extract<39:32>(v7987)
  t486 = extract<31:24>(v7987)
  t487 = extract<23:16>(v7987)
  t488 = extract<15:8>(v7987)
  t489 = extract<63:56>(v8000)
  t490 = extract<55:48>(v8000)
  t491 = extract<47:40>(v8000)
  t492 = extract<39:32>(v8000)
  t493 = extract<31:24>(v8000)
  t494 = extract<23:16>(v8000)
  t495 = extract<15:8>(v8000)
  t496 = extract<63:56>(v7212)
  t497 = extract<55:48>(v7212)
  t498 = extract<47:40>(v7212)
  t499 = extract<39:32>(v7212)
  t500 = extract<31:24>(v7212)
  t501 = extract<23:16>(v7212)
  t502 = extract<15:8>(v7212)
  t503 = extract<63:56>(v7509)
  t504 = extract<55:48>(v7509)
  t505 = extract<47:40>(v7509)
  t506 = extract<39:32>(v7509)
  t507 = extract<31:24>(v7509)
  t508 = extract<23:16>(v7509)
  t509 = extract<15:8>(v7509)
  t510 = extract<63:56>(v7654)
  t511 = extract<55:48>(v7654)
  t512 = extract<47:40>(v7654)
  t513 = extract<39:32>(v7654)
  t514 = extract<31:24>(v7654)
  t515 = extract<23:16>(v7654)
  t516 = extract<15:8>(v7654)
  t517 = extract<63:56>(v8046)
  t518 = extract<55:48>(v8046)
  t519 = extract<47:40>(v8046)
  t520 = extract<39:32>(v8046)
  t521 = extract<31:24>(v8046)
  t522 = extract<23:16>(v8046)
  t523 = extract<15:8>(v8046)
  t524 = extract<63:56>(v7761)
  t525 = extract<55:48>(v7761)
  t526 = extract<47:40>(v7761)
  t527 = extract<39:32>(v7761)
  t528 = extract<31:24>(v7761)
  t529 = extract<23:16>(v7761)
  t530 = extract<15:8>(v7761)
  t531 = extract<63:56>(v7943)
  t532 = extract<55:48>(v7943)
  t533 = extract<47:40>(v7943)
  t534 = extract<39:32>(v7943)
  t535 = extract<31:24>(v7943)
  t536 = extract<23:16>(v7943)
  t537 = extract<15:8>(v7943)
  t538 = (v6933 & 0x1)
  t539 = extract<63:56>(v8117)
  t540 = extract<55:48>(v8117)
  t541 = extract<47:40>(v8117)
  t542 = extract<39:32>(v8117)
  t543 = extract<31:24>(v8117)
  t544 = extract<23:16>(v8117)
  t545 = extract<15:8>(v8117)
  t546 = extract<63:56>(v8210)
  t547 = extract<55:48>(v8210)
  t548 = extract<47:40>(v8210)
  t549 = extract<39:32>(v8210)
  t550 = extract<31:24>(v8210)
  t551 = extract<23:16>(v8210)
  t552 = extract<15:8>(v8210)
  t553 = extract<63:56>(v8430)
  t554 = extract<55:48>(v8430)
  t555 = extract<47:40>(v8430)
  t556 = extract<39:32>(v8430)
  t557 = extract<31:24>(v8430)
  t558 = extract<23:16>(v8430)
  t559 = extract<15:8>(v8430)
  t560 = extract<7:0>(v8661)
  t561 = (0x2 * extract<7:0>(v8661))
  t562 = (0x3 * extract<7:0>(v8661))
  t563 = (0x4 * extract<7:0>(v8661))
  t564 = (0x5 * extract<7:0>(v8661))
  t565 = (0x6 * extract<7:0>(v8661))
  t566 = (0x7 * extract<7:0>(v8661))
  t567 = (0x8 * extract<7:0>(v8661))
  t568 = (0x9 * extract<7:0>(v8661))
  t569 = (0xa * extract<7:0>(v8661))
  t570 = (0xb * extract<7:0>(v8661))
  t571 = (0xc * extract<7:0>(v8661))
  t572 = (0xd * extract<7:0>(v8661))
  t573 = (0xe * extract<7:0>(v8661))
  t574 = (0xf * extract<7:0>(v8661))
  t575 = (0x10 * extract<7:0>(v8661))
  t576 = (0x11 * extract<7:0>(v8661))
  t577 = (0x12 * extract<7:0>(v8661))
  t578 = (0x13 * extract<7:0>(v8661))
  t579 = (0x14 * extract<7:0>(v8661))
  t580 = (0x15 * extract<7:0>(v8661))
  t581 = (0x16 * extract<7:0>(v8661))
  t582 = (0x17 * extract<7:0>(v8661))
  t583 = (0x18 * extract<7:0>(v8661))
  t584 = (0x19 * extract<7:0>(v8661))
  t585 = (0x1a * extract<7:0>(v8661))
  t586 = (0x1b * extract<7:0>(v8661))
  t587 = (0x1c * extract<7:0>(v8661))
  t588 = (0x1d * extract<7:0>(v8661))
  t589 = (0x1e * extract<7:0>(v8661))
  t590 = (0x1f * extract<7:0>(v8661))
  t591 = (0x20 * extract<7:0>(v8661))
  t592 = (0x21 * extract<7:0>(v8661))
  t593 = (0x22 * extract<7:0>(v8661))
  t594 = (0x23 * extract<7:0>(v8661))
  t595 = (0x24 * extract<7:0>(v8661))
  t596 = (0x25 * extract<7:0>(v8661))
  t597 = (0x26 * extract<7:0>(v8661))
  t598 = (0x27 * extract<7:0>(v8661))
  t599 = (0x28 * extract<7:0>(v8661))
  t600 = (0x29 * extract<7:0>(v8661))
  t601 = (0x2a * extract<7:0>(v8661))
  t602 = (0x2b * extract<7:0>(v8661))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14139bfee: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410853d7: mov rbp, rsp
    rbp = v2783;

    // 0x1410853e1: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1410853ec: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1410853f8: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141085400: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x14108541f: mov rax, r10
    rax = v2846;

    // 0x141085445: mov r8, rdi
    r8 = v2891;

    // 0x14108545f: mov r13, rdi
    r13 = v2923;

    // 0x141085473: mov rdi, rsi
    rdi = v2833;

    // 0x141085487: or r11, r8
    r11 = v2893;

    // 0x14108548a: imul rdx, r11
    rdx = v2866;

    // 0x141085494: mov eax, dword ptr [r12 + 0x30]
    rax = t1;

    // 0x1410854a5: mov rbx, qword ptr [r12 + 0x50]
    rbx = v2054;

    // 0x1410854b1: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1410854c0: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2390;

    // 0x1410854cf: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x1410854db: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1410854ea: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1410854f9: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141085508: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x141085517: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141085526: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141085535: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x14108555f: mov rdx, r10
    rdx = v2846;

    // 0x141085572: imul rsi, r11
    rsi = v3185;

    // 0x141085597: mov rdx, r10
    rdx = v2846;

    // 0x1410855aa: imul rsi, r11
    rsi = v3247;

    // 0x1410855cf: mov rdx, r10
    rdx = v2846;

    // 0x1410855e2: imul rsi, r11
    rsi = v3309;

    // 0x141085607: mov rcx, r10
    rcx = v2846;

    // 0x14108561a: imul rdx, r11
    rdx = v3371;

    // 0x14108563f: mov rax, r10
    rax = v2846;

    // 0x141085652: imul rcx, r11
    rcx = v3433;

    // 0x141085674: mov rax, r10
    rax = v2846;

    // 0x141085687: imul rcx, r11
    rcx = v3504;

    // 0x1410856a5: mov rax, r10
    rax = v2846;

    // 0x1410856b8: imul rcx, r11
    rcx = v3564;

    // 0x1410856bc: mov rbx, r11
    rbx = v2965;

    // 0x1410856e7: mov r11, rcx
    r11 = v3627;

    // 0x14108576c: imul rcx, r13
    rcx = v3747;

    // 0x141085773: mov rsi, r9
    rsi = v2831;

    // 0x14108577f: imul r10, rbx
    r10 = v3815;

    // 0x141085787: imul rdx, qword ptr [rbp - 8]
    rdx = v3807;

    // 0x1410857ce: mov rcx, rax
    rcx = v3926;

    // 0x1410857d6: mov r13, qword ptr [rbp - 0x10]
    r13 = v3047;

    // 0x1410857da: mov r10, r13
    r10 = v3938;

    // 0x1410857f6: mov r11, rdi
    r11 = v3978;

    // 0x141085808: add r11, rax
    r11 = v3991;

    // 0x141085812: mov rax, rsi
    rax = v4014;

    // 0x141085819: add rax, r11
    rax = v4006;

    // 0x14108582d: mov r14, rax
    r14 = v4027;

    // 0x141085860: mov r9, r14
    r9 = v4057;

    // 0x14108588a: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3112;

    // 0x141085891: mov r12, qword ptr [rbp - 0x78]
    r12 = v3453;

    // 0x1410858c1: mov r10, qword ptr [rbp - 0x10]
    r10 = v3047;

    // 0x1410858ec: mov rdi, qword ptr [rbp - 0x18]
    rdi = v4037;

    // 0x141085930: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3086;

    // 0x141085937: mov r10, qword ptr [rbp - 0x88]
    r10 = v3524;

    // 0x14108597a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3627;

    // 0x141085992: imul rax, qword ptr [rbp - 0xc0]
    rax = t2;

    // 0x14108599a: add rax, rcx
    rax = t3;

    // 0x1410859a1: imul r14, qword ptr [rbp - 8]
    r14 = v4576;

    // 0x1410859a6: sub rax, r14
    rax = t4;

    // 0x1410859ae: mov r12, qword ptr [rbp - 0x50]
    r12 = v3669;

    // 0x1410859b5: add r14, rax
    r14 = v4596;

    // 0x1410859da: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3034;

    // 0x1410859e1: mov rax, r10
    rax = v4633;

    // 0x1410859f5: mov r11, rcx
    r11 = v4626;

    // 0x1410859ff: imul r15, qword ptr [rbp - 0x68]
    r15 = v4688;

    // 0x141085a0e: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3112;

    // 0x141085a15: mov rsi, r13
    rsi = v4702;

    // 0x141085a18: xor rsi, rdx
    rsi = t5;

    // 0x141085a1b: imul rsi, rdx
    rsi = t6;

    // 0x141085a1f: mov rcx, rsi
    rcx = v4713;

    // 0x141085a22: shr rcx, 0x3c
    rcx = t7;

    // 0x141085a26: mov rax, rsi
    rax = v4713;

    // 0x141085a29: shr rax, 0x20
    rax = t8;

    // 0x141085a2d: shr rax, cl
    rax = t9;

    // 0x141085a3a: mov r8, r13
    r8 = v4702;

    // 0x141085a3d: xor r8, rdi
    r8 = t10;

    // 0x141085a40: imul r8, rdi
    r8 = t11;

    // 0x141085a44: mov rcx, r8
    rcx = v4753;

    // 0x141085a47: shr rcx, 0x3c
    rcx = t12;

    // 0x141085a4b: mov r9, r8
    r9 = v4753;

    // 0x141085a4e: shr r9, 0x20
    r9 = t13;

    // 0x141085a52: shr r9, cl
    r9 = t14;

    // 0x141085a55: xor rax, rsi
    rax = t15;

    // 0x141085a58: imul rax, rdx
    rax = t16;

    // 0x141085a5c: xor r9, r8
    r9 = t17;

    // 0x141085a5f: imul r9, rdi
    r9 = t18;

    // 0x141085a63: xor r9, rax
    r9 = t19;

    // 0x141085a70: add rdi, r9
    rdi = t20;

    // 0x141085a7d: mov rsi, r13
    rsi = v4702;

    // 0x141085a80: xor rsi, rdx
    rsi = t21;

    // 0x141085a83: imul rsi, rdx
    rsi = t22;

    // 0x141085a87: mov rcx, rsi
    rcx = v4832;

    // 0x141085a8a: shr rcx, 0x3c
    rcx = t23;

    // 0x141085a8e: mov r8, rsi
    r8 = v4832;

    // 0x141085a91: shr r8, 0x20
    r8 = t24;

    // 0x141085a95: shr r8, cl
    r8 = t25;

    // 0x141085a98: xor r8, rsi
    r8 = t26;

    // 0x141085a9b: imul r8, rdx
    r8 = t27;

    // 0x141085a9f: xor r8, rax
    r8 = t28;

    // 0x141085aac: xor rsi, r8
    rsi = t29;

    // 0x141085ab9: mov r8, r13
    r8 = v4702;

    // 0x141085abc: xor r8, rdx
    r8 = t30;

    // 0x141085abf: imul r8, rdx
    r8 = t31;

    // 0x141085ac3: mov rcx, r8
    rcx = v4899;

    // 0x141085ac6: shr rcx, 0x3c
    rcx = t32;

    // 0x141085aca: mov r9, r8
    r9 = v4899;

    // 0x141085acd: shr r9, 0x20
    r9 = t33;

    // 0x141085ad1: shr r9, cl
    r9 = t34;

    // 0x141085ad4: xor r9, r8
    r9 = t35;

    // 0x141085ad7: imul r9, rdx
    r9 = t36;

    // 0x141085adb: xor r9, rax
    r9 = t37;

    // 0x141085ae8: xor rcx, r9
    rcx = t38;

    // 0x141085afb: mov rbx, rdx
    rbx = v4965;

    // 0x141085b04: or rcx, rsi
    rcx = t39;

    // 0x141085b07: sete dl
    rdx = t40;

    // 0x141085b14: mov r8, r13
    r8 = v4702;

    // 0x141085b17: xor r8, rsi
    r8 = t41;

    // 0x141085b1a: imul r8, rsi
    r8 = t42;

    // 0x141085b1e: mov rcx, r8
    rcx = v5013;

    // 0x141085b21: shr rcx, 0x3c
    rcx = t43;

    // 0x141085b25: mov r9, r8
    r9 = v5013;

    // 0x141085b28: shr r9, 0x20
    r9 = t44;

    // 0x141085b2c: shr r9, cl
    r9 = t45;

    // 0x141085b39: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3099;

    // 0x141085b40: mov r11, qword ptr [rbp - 0x38]
    r11 = v3597;

    // 0x141085b48: xor r9, r8
    r9 = t46;

    // 0x141085b4b: imul r9, rsi
    r9 = t47;

    // 0x141085b4f: xor r9, rax
    r9 = t48;

    // 0x141085b62: sete r11b
    r11 = t49;

    // 0x141085b70: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3125;

    // 0x141085b77: mov r8, r9
    r8 = v5098;

    // 0x141085b7a: xor r8, rax
    r8 = t50;

    // 0x141085b7d: imul r8, rax
    r8 = t51;

    // 0x141085b81: mov rcx, r8
    rcx = v5109;

    // 0x141085b84: shr rcx, 0x3c
    rcx = t52;

    // 0x141085b88: mov rsi, r8
    rsi = v5109;

    // 0x141085b8b: shr rsi, 0x20
    rsi = t53;

    // 0x141085b8f: shr rsi, cl
    rsi = t54;

    // 0x141085b92: and r11d, edx
    r11 = t55;

    // 0x141085b95: imul r11, rdi
    r11 = t56;

    // 0x141085b99: xor rsi, r8
    rsi = t57;

    // 0x141085b9c: imul rsi, rax
    rsi = t58;

    // 0x141085baa: mov rdi, r9
    rdi = v5098;

    // 0x141085bad: xor rdi, rdx
    rdi = t59;

    // 0x141085bb0: imul rdi, rdx
    rdi = t60;

    // 0x141085bb4: mov rcx, rdi
    rcx = v5172;

    // 0x141085bb7: shr rcx, 0x3c
    rcx = t61;

    // 0x141085bbb: mov rax, rdi
    rax = v5172;

    // 0x141085bbe: shr rax, 0x20
    rax = t62;

    // 0x141085bc2: shr rax, cl
    rax = t63;

    // 0x141085bc5: xor rax, rdi
    rax = t64;

    // 0x141085bc8: imul rax, rdx
    rax = t65;

    // 0x141085bcc: xor rsi, rax
    rsi = t66;

    // 0x141085bd9: mov rdi, r9
    rdi = v5098;

    // 0x141085bdc: xor rdi, rdx
    rdi = t67;

    // 0x141085bdf: imul rdi, rdx
    rdi = t68;

    // 0x141085be3: mov rcx, rdi
    rcx = v5230;

    // 0x141085be6: shr rcx, 0x3c
    rcx = t69;

    // 0x141085bea: mov r8, rdi
    r8 = v5230;

    // 0x141085bed: shr r8, 0x20
    r8 = t70;

    // 0x141085bf1: shr r8, cl
    r8 = t71;

    // 0x141085bfe: xor rcx, rsi
    rcx = t72;

    // 0x141085c01: mov r10, rcx
    r10 = v5261;

    // 0x141085c08: xor r8, rdi
    r8 = t73;

    // 0x141085c0b: imul r8, rdx
    r8 = t74;

    // 0x141085c0f: xor r8, rax
    r8 = t75;

    // 0x141085c1e: xor rdx, r8
    rdx = t76;

    // 0x141085c21: sete cl
    rcx = t77;

    // 0x141085c32: mov rdi, r9
    rdi = v5098;

    // 0x141085c35: xor rdi, rsi
    rdi = t78;

    // 0x141085c38: imul rdi, rsi
    rdi = t79;

    // 0x141085c3c: mov rcx, rdi
    rcx = v5339;

    // 0x141085c3f: shr rcx, 0x3c
    rcx = t80;

    // 0x141085c43: mov r8, rdi
    r8 = v5339;

    // 0x141085c46: shr r8, 0x20
    r8 = t81;

    // 0x141085c4a: shr r8, cl
    r8 = t82;

    // 0x141085c4d: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3699;

    // 0x141085c51: mov r9, qword ptr [rbp - 0x40]
    r9 = v3823;

    // 0x141085c59: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3842;

    // 0x141085c5d: mov r9, qword ptr [rbp - 0x58]
    r9 = v3963;

    // 0x141085c65: xor r8, rdi
    r8 = t83;

    // 0x141085c68: imul r8, rsi
    r8 = t84;

    // 0x141085c6c: xor r8, rax
    r8 = t85;

    // 0x141085c79: xor rax, r8
    rax = t86;

    // 0x141085c83: or rdx, r10
    rdx = t87;

    // 0x141085c89: or rdx, rax
    rdx = t88;

    // 0x141085c8c: mov rax, qword ptr [r15 + rbx]
    rax = v5368;

    // 0x141085c90: setne r9b
    r9 = t89;

    // 0x141085c9e: mov rdi, rax
    rdi = v5457;

    // 0x141085ca8: mov rcx, rdi
    rcx = v5472;

    // 0x141085caf: mov rdx, rdi
    rdx = v5472;

    // 0x141085cc3: mov r10, rax
    r10 = v5457;

    // 0x141085cc6: mov r14, rax
    r14 = v5457;

    // 0x141085cd0: mov rcx, r10
    rcx = v5514;

    // 0x141085cd7: mov rax, r10
    rax = v5514;

    // 0x141085d09: mov rdi, r14
    rdi = v5505;

    // 0x141085d13: mov rcx, rdi
    rcx = v5592;

    // 0x141085d1a: mov r8, rdi
    r8 = v5592;

    // 0x141085d3b: mov r10, qword ptr [rbp - 0x28]
    r10 = v2923;

    // 0x141085d3f: and r9d, r10d
    r9 = t90;

    // 0x141085d50: sub rdx, r11
    rdx = t91;

    // 0x141085d53: add rdx, 0x923ba
    rdx = t92;

    // 0x141085d5a: imul rdx, r9
    rdx = t93;

    // 0x141085d79: mov rdi, r14
    rdi = v5505;

    // 0x141085d83: mov rcx, rdi
    rcx = v5733;

    // 0x141085d8a: mov r8, rdi
    r8 = v5733;

    // 0x141085d9b: mov rcx, r10
    rcx = v5648;

    // 0x141085dc2: mov r10, rsi
    r10 = v5815;

    // 0x141085dd3: mov rdi, r14
    rdi = v5505;

    // 0x141085ddd: mov rcx, rdi
    rcx = v5846;

    // 0x141085de4: mov r8, rdi
    r8 = v5846;

    // 0x141085dfc: add rdx, r11
    rdx = t94;

    // 0x141085dff: mov rax, r8
    rax = v5886;

    // 0x141085e02: sub rax, rdx
    rax = t95;

    // 0x141085e0f: add r8, rax
    r8 = t96;

    // 0x141085e1c: mov r9, qword ptr [rbp - 0x10]
    r9 = v3047;

    // 0x141085e20: mov rdi, r9
    rdi = v5934;

    // 0x141085e23: xor rdi, rsi
    rdi = v5932;

    // 0x141085e2a: mov rcx, rdi
    rcx = v5945;

    // 0x141085e31: mov rax, rdi
    rax = v5945;

    // 0x141085e3f: add r8, rdx
    r8 = v5904;

    // 0x141085e53: mov rdi, r9
    rdi = v5934;

    // 0x141085e56: xor rdi, rdx
    rdi = v5997;

    // 0x141085e5d: mov rcx, rdi
    rcx = v6008;

    // 0x141085e64: mov rsi, rdi
    rsi = v6008;

    // 0x141085e82: mov rdi, r9
    rdi = v5934;

    // 0x141085e85: xor rdi, rdx
    rdi = v6055;

    // 0x141085e8c: mov rcx, rdi
    rcx = v6066;

    // 0x141085e93: mov r10, rdi
    r10 = v6066;

    // 0x141085ece: mov rdx, r9
    rdx = v5934;

    // 0x141085ed1: mov r11, r9
    r11 = v5934;

    // 0x141085ed4: xor rdx, rax
    rdx = v6138;

    // 0x141085edb: mov rcx, rdx
    rcx = v6151;

    // 0x141085ee2: mov r10, rdx
    r10 = v6151;

    // 0x141085f03: mov r14, qword ptr [rbp - 0x48]
    r14 = v2948;

    // 0x141085f0a: mov r9, qword ptr [rbp - 8]
    r9 = v2891;

    // 0x141085f22: sub rdx, r8
    rdx = t97;

    // 0x141085f25: imul rdx, rax
    rdx = v6233;

    // 0x141085f33: mov rax, r10
    rax = v6259;

    // 0x141085f40: xor r11, r10
    r11 = v6263;

    // 0x141085f47: mov rcx, r11
    rcx = v6272;

    // 0x141085f4e: mov rdi, r11
    rdi = v6272;

    // 0x141085f69: sub rdi, r8
    rdi = t98;

    // 0x141085f6c: sub rdi, rdx
    rdi = t99;

    // 0x141085f79: mov rbx, r13
    rbx = v4702;

    // 0x141085f7c: xor rbx, r10
    rbx = t100;

    // 0x141085f7f: imul rbx, r10
    rbx = t101;

    // 0x141085f83: mov rcx, rbx
    rcx = v6364;

    // 0x141085f86: shr rcx, 0x3c
    rcx = t102;

    // 0x141085f8a: mov r11, rbx
    r11 = v6364;

    // 0x141085f8d: shr r11, 0x20
    r11 = t103;

    // 0x141085f91: shr r11, cl
    r11 = t104;

    // 0x141085f9e: add rsi, rdi
    rsi = t105;

    // 0x141085fa1: xor r11, rbx
    r11 = t106;

    // 0x141085fa4: imul r11, r10
    r11 = t107;

    // 0x141085fb2: mov rbx, r13
    rbx = v4702;

    // 0x141085fb5: xor rbx, rdi
    rbx = t108;

    // 0x141085fb8: imul rbx, rdi
    rbx = t109;

    // 0x141085fbc: mov rcx, rbx
    rcx = v6425;

    // 0x141085fbf: shr rcx, 0x3c
    rcx = t110;

    // 0x141085fc3: mov r10, rbx
    r10 = v6425;

    // 0x141085fc6: shr r10, 0x20
    r10 = t111;

    // 0x141085fca: shr r10, cl
    r10 = t112;

    // 0x141085fcd: xor r10, rbx
    r10 = t113;

    // 0x141085fd0: imul r10, rdi
    r10 = t114;

    // 0x141085fd4: xor r11, r10
    r11 = t115;

    // 0x141085fe1: xor rdi, r11
    rdi = t116;

    // 0x141085fee: mov rbx, r13
    rbx = v4702;

    // 0x141085ff1: xor rbx, r11
    rbx = t117;

    // 0x141085ff4: imul rbx, r11
    rbx = t118;

    // 0x141085ff8: mov rcx, rbx
    rcx = v6492;

    // 0x141085ffb: shr rcx, 0x3c
    rcx = t119;

    // 0x141085fff: mov r15, rbx
    r15 = v6492;

    // 0x141086002: shr r15, 0x20
    r15 = t120;

    // 0x141086006: shr r15, cl
    r15 = t121;

    // 0x141086009: xor r15, rbx
    r15 = t122;

    // 0x14108600c: imul r15, r11
    r15 = t123;

    // 0x141086010: xor r15, r10
    r15 = t124;

    // 0x14108601d: xor rcx, r15
    rcx = t125;

    // 0x141086027: mov r9, r14
    r9 = v6207;

    // 0x14108602a: mov r14, qword ptr [rbp - 0x20]
    r14 = v3878;

    // 0x141086031: lea r11, [rdx + rsi]
    r11 = v6241;

    // 0x141086035: add r11, r8
    r11 = t126;

    // 0x141086042: sub rbx, r11
    rbx = t127;

    // 0x141086051: or rcx, rdi
    rcx = t128;

    // 0x141086054: sete dil
    rdi = t129;

    // 0x141086062: mov r12, r13
    r12 = v4702;

    // 0x141086065: mov rax, r13
    rax = v4702;

    // 0x141086068: xor r12, r15
    r12 = t130;

    // 0x14108606b: imul r12, r15
    r12 = t131;

    // 0x14108606f: mov rcx, r12
    rcx = v6624;

    // 0x141086072: shr rcx, 0x3c
    rcx = t132;

    // 0x141086076: mov r13, r12
    r13 = v6624;

    // 0x141086079: shr r13, 0x20
    r13 = t133;

    // 0x14108607d: shr r13, cl
    r13 = t134;

    // 0x141086080: and dil, r14b
    rdi = t135;

    // 0x141086083: xor r13, r12
    r13 = t136;

    // 0x141086086: imul r13, r15
    r13 = t137;

    // 0x14108608a: xor r13, r10
    r13 = t138;

    // 0x1410860a0: sete r14b
    r14 = t139;

    // 0x1410860ab: mov rdi, r14
    rdi = v6694;

    // 0x1410860b8: mov r14, rax
    r14 = v6615;

    // 0x1410860bb: mov r12, rax
    r12 = v6615;

    // 0x1410860be: xor r12, r15
    r12 = t140;

    // 0x1410860c1: imul r12, r15
    r12 = t141;

    // 0x1410860c5: mov rcx, r12
    rcx = v6716;

    // 0x1410860c8: shr rcx, 0x3c
    rcx = t142;

    // 0x1410860cc: mov rax, r12
    rax = v6716;

    // 0x1410860cf: shr rax, 0x20
    rax = t143;

    // 0x1410860d3: shr rax, cl
    rax = t144;

    // 0x1410860d6: xor rax, r12
    rax = t145;

    // 0x1410860d9: imul rax, r15
    rax = t146;

    // 0x1410860dd: xor rax, r10
    rax = t147;

    // 0x1410860e7: mov rcx, rax
    rcx = v6756;

    // 0x1410860ea: sub rcx, r8
    rcx = t148;

    // 0x1410860ed: sub rcx, rdx
    rcx = t149;

    // 0x1410860f0: sub rcx, rsi
    rcx = v6784;

    // 0x1410860f3: sub rcx, rbx
    rcx = v6792;

    // 0x141086100: add rdx, rcx
    rdx = t150;

    // 0x141086103: add r11, qword ptr [rbp - 0xe0]
    r11 = t151;

    // 0x14108610a: add r11, rbx
    r11 = v6818;

    // 0x141086117: add rax, r11
    rax = t152;

    // 0x14108611e: mov r15, rdi
    r15 = v6701;

    // 0x141086128: add rax, rdx
    rax = v6836;

    // 0x14108613c: mov r12, r9
    r12 = v6554;

    // 0x141086142: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2818;

    // 0x141086149: mov rcx, rdi
    rcx = v6891;

    // 0x14108614c: sub rcx, rdx
    rcx = t153;

    // 0x141086159: add rcx, rsi
    rcx = t154;

    // 0x14108615e: mov r8, qword ptr [rbp - 0x118]
    r8 = v5418;

    // 0x141086165: or r8, qword ptr [rbp - 0x18]
    r8 = t155;

    // 0x141086169: sete bl
    rbx = t156;

    // 0x14108616c: mov rax, qword ptr [rbp - 0x38]
    rax = v5315;

    // 0x141086170: and eax, ebx
    rax = t157;

    // 0x141086172: mov r9, qword ptr [rbp - 8]
    r9 = v6301;

    // 0x141086176: or r9, qword ptr [rbp - 0xf0]
    r9 = v6213;

    // 0x14108617d: or rax, qword ptr [rbp - 0xd8]
    rax = v6934;

    // 0x141086188: mov r10, qword ptr [rbp - 0x28]
    r10 = v5815;

    // 0x14108618c: mov rbx, r10
    rbx = v6968;

    // 0x14108618f: or rbx, rax
    rbx = v6950;

    // 0x141086192: mov rax, rbx
    rax = v6972;

    // 0x141086195: imul rax, rcx
    rax = t158;

    // 0x141086199: mov r8d, r14d
    r8 = t159;

    // 0x14108619c: sub r8, rax
    r8 = t160;

    // 0x14108619f: sub r8, rdx
    r8 = t161;

    // 0x1410861a2: add r8, rsi
    r8 = t162;

    // 0x1410861a5: imul r8, r9
    r8 = v7004;

    // 0x1410861a9: sub rcx, r8
    rcx = t163;

    // 0x1410861ac: sub rcx, rax
    rcx = t164;

    // 0x1410861af: add rax, rdx
    rax = t165;

    // 0x1410861b2: add rax, r8
    rax = t166;

    // 0x1410861bf: add rdx, rax
    rdx = t167;

    // 0x1410861c2: or r15, qword ptr [rbp - 0x40]
    r15 = v6585;

    // 0x1410861ca: add rdx, rcx
    rdx = v7050;

    // 0x1410861db: mov rax, qword ptr [rbp - 0x90]
    rax = v3008;

    // 0x1410861e2: imul rcx, rax
    rcx = t168;

    // 0x1410861ea: add rcx, rax
    rcx = v7090;

    // 0x1410861f4: mov ecx, edi
    rcx = t169;

    // 0x141086200: imul rsi, rcx
    rsi = t170;

    // 0x141086204: mov rax, qword ptr [rbp - 0x120]
    rax = v3021;

    // 0x14108620b: sub rcx, rax
    rcx = t171;

    // 0x14108620e: mov r8, qword ptr [rbp - 0x30]
    r8 = v5651;

    // 0x141086212: imul rcx, r8
    rcx = t172;

    // 0x141086216: sub rsi, rax
    rsi = t173;

    // 0x141086219: sub rsi, rcx
    rsi = t174;

    // 0x141086220: add rsi, rcx
    rsi = v7140;

    // 0x141086223: add rax, rsi
    rax = t175;

    // 0x141086226: mov rcx, r9
    rcx = v6943;

    // 0x141086229: or rcx, r15
    rcx = v7180;

    // 0x141086230: neg rsi
    rsi = t176;

    // 0x141086233: imul rsi, rcx
    rsi = v7200;

    // 0x141086237: add rsi, rax
    rsi = t177;

    // 0x141086251: mov r13, qword ptr [rbp - 0x110]
    r13 = v5505;

    // 0x141086258: mov rdx, r13
    rdx = v7231;

    // 0x141086262: mov rcx, rdx
    rcx = v7242;

    // 0x141086269: mov rax, rdx
    rax = v7242;

    // 0x141086298: mov rcx, r13
    rcx = v7301;

    // 0x14108629f: mov r10, r13
    r10 = v7301;

    // 0x1410862cd: imul r12, r8
    r12 = t178;

    // 0x1410862db: mov r11, qword ptr [rbp - 0xb8]
    r11 = v2831;

    // 0x1410862e2: mov rax, r11
    rax = v7373;

    // 0x1410862ef: mov rcx, r13
    rcx = v7359;

    // 0x1410862fc: mov r14, r11
    r14 = v7373;

    // 0x141086322: lea rax, [r12 + r11]
    rax = t179;

    // 0x141086326: sub rcx, rax
    rcx = t180;

    // 0x141086329: mov r8, qword ptr [rbp - 0x28]
    r8 = v5815;

    // 0x141086331: add rax, rcx
    rax = v7465;

    // 0x141086334: add rcx, r12
    rcx = v7367;

    // 0x141086337: neg rcx
    rcx = t181;

    // 0x14108633a: imul rcx, qword ptr [rbp - 0x20]
    rcx = v7497;

    // 0x14108633f: add rcx, rax
    rcx = t182;

    // 0x14108634c: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2948;

    // 0x141086360: mov r13, qword ptr [rbp - 0x10]
    r13 = v3047;

    // 0x141086364: add r13, r12
    r13 = v7530;

    // 0x141086367: imul r13, rbx
    r13 = t183;

    // 0x14108636f: sub r12, r13
    r12 = t184;

    // 0x141086372: add r13, rax
    r13 = t185;

    // 0x141086375: mov rdx, r9
    rdx = v6943;

    // 0x14108637c: imul r12, r9
    r12 = v7560;

    // 0x14108638d: mov r9, rdi
    r9 = v7519;

    // 0x141086390: sub rax, r13
    rax = t186;

    // 0x141086393: mov rdi, r13
    rdi = v7568;

    // 0x141086396: sub rax, r12
    rax = t187;

    // 0x1410863a3: add r13, rax
    r13 = t188;

    // 0x1410863a6: add rdi, r12
    rdi = t189;

    // 0x1410863b3: add rbx, rdi
    rbx = t190;

    // 0x1410863ba: add rbx, r13
    rbx = v7642;

    // 0x1410863bd: mov rax, qword ptr [rbp - 0xc0]
    rax = v3060;

    // 0x1410863ce: imul rdi, rax
    rdi = t191;

    // 0x1410863d6: add rdi, rax
    rdi = v7662;

    // 0x1410863e7: mov rax, qword ptr [rbp - 0x130]
    rax = v3073;

    // 0x1410863ee: imul r12, rax
    r12 = t192;

    // 0x1410863f2: mov rdi, qword ptr [rbp - 0x138]
    rdi = v3138;

    // 0x1410863f9: sub rax, rdi
    rax = t193;

    // 0x1410863fc: mov r13, rdx
    r13 = v7576;

    // 0x1410863ff: mov rdx, qword ptr [rbp - 0x30]
    rdx = v5651;

    // 0x141086403: or r13, rdx
    r13 = t194;

    // 0x141086406: or r13, r8
    r13 = v7715;

    // 0x141086409: imul r13, rax
    r13 = t195;

    // 0x14108640d: sub r12, rdi
    r12 = t196;

    // 0x141086410: sub r12, r13
    r12 = t197;

    // 0x141086417: add r12, r13
    r12 = v7729;

    // 0x14108641a: add r12, rdi
    r12 = t198;

    // 0x14108642a: mov r13, r11
    r13 = v7373;

    // 0x14108642d: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v3086;

    // 0x141086434: sub r13, rdi
    r13 = t199;

    // 0x141086437: add r13, rax
    r13 = t200;

    // 0x141086444: add rax, r13
    rax = t201;

    // 0x141086471: imul rax, rdx
    rax = t202;

    // 0x141086475: add rdi, rax
    rdi = t203;

    // 0x14108649b: sub rdx, rdi
    rdx = t204;

    // 0x14108649e: mov r8, qword ptr [rbp - 0x28]
    r8 = v5815;

    // 0x1410864a6: add rdi, rdx
    rdi = v7848;

    // 0x1410864a9: add rdx, rax
    rdx = v7844;

    // 0x1410864ac: neg rdx
    rdx = t205;

    // 0x1410864af: mov r11, qword ptr [rbp - 0x20]
    r11 = v7182;

    // 0x1410864b3: imul rdx, r11
    rdx = v7929;

    // 0x1410864b7: add rdx, rdi
    rdx = t206;

    // 0x1410864ba: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3099;

    // 0x1410864c1: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3125;

    // 0x1410864c8: sub r10, rdi
    r10 = t207;

    // 0x1410864cb: mov rax, qword ptr [rbp - 0x50]
    rax = v5791;

    // 0x1410864d3: mov rax, qword ptr [rbp - 0x128]
    rax = v2673;

    // 0x1410864da: mov r13, qword ptr [rbp - 0xf8]
    r13 = v6861;

    // 0x1410864e4: mov r9, qword ptr [rbp - 0x18]
    r9 = v7069;

    // 0x1410864ec: mov r9, qword ptr [rbp - 0x90]
    r9 = v7100;

    // 0x14108650c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7674;

    // 0x141086525: mov r12, rax
    r12 = v7972;

    // 0x14108652b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2952;

    // 0x141086537: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6950;

    // 0x14108653b: and ecx, eax
    rcx = t208;

    // 0x14108653d: or rcx, r11
    rcx = t209;

    // 0x141086540: imul rcx, r10
    rcx = t210;

    // 0x141086544: add rcx, rdi
    rcx = t211;

    // 0x141086559: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2993;

    // 0x141086560: imul rax, rcx
    rax = t212;

    // 0x141086564: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3112;

    // 0x14108656b: sub rcx, rdx
    rcx = t213;

    // 0x14108656e: mov r9, qword ptr [rbp - 0x30]
    r9 = v5651;

    // 0x141086572: imul rcx, r9
    rcx = t214;

    // 0x141086576: sub rax, rdx
    rax = t215;

    // 0x141086579: sub rax, rcx
    rax = t216;

    // 0x14108657c: mov rdi, r8
    rdi = v7907;

    // 0x141086583: add rax, rcx
    rax = v8156;

    // 0x141086586: add rdx, rax
    rdx = t217;

    // 0x141086589: neg rax
    rax = t218;

    // 0x14108658c: imul rax, r11
    rax = v8198;

    // 0x141086590: add rax, rdx
    rax = t219;

    // 0x14108659b: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v2805;

    // 0x1410865a2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4656;

    // 0x1410865d0: sub rcx, rax
    rcx = v8268;

    // 0x1410865e4: add rax, qword ptr [rbp - 0x68]
    rax = v4965;

    // 0x1410865e8: add rax, rdx
    rax = v8302;

    // 0x1410865f3: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4637;

    // 0x14108660a: mov r10, qword ptr [rbp - 0x40]
    r10 = v6585;

    // 0x141086615: add rax, rcx
    rax = v8341;

    // 0x14108661f: mov r8, qword ptr [rbp - 0xb0]
    r8 = v3034;

    // 0x141086626: add rcx, rsi
    rcx = v8229;

    // 0x141086639: mov r11, qword ptr [rbp - 0x108]
    r11 = v6701;

    // 0x141086644: add rdx, rax
    rdx = v8387;

    // 0x14108665c: add rax, qword ptr [rbp - 0x100]
    rax = t220;

    // 0x141086675: mov rsi, r9
    rsi = v8154;

    // 0x141086678: imul rax, r9
    rax = t221;

    // 0x141086686: imul rsi, rcx
    rsi = t222;

    // 0x141086694: add rcx, rsi
    rcx = t223;

    // 0x14108669b: sub rsi, rcx
    rsi = v8459;

    // 0x1410866a8: add rdx, rsi
    rdx = t224;

    // 0x1410866ab: imul rdx, qword ptr [rbp - 8]
    rdx = v8487;

    // 0x1410866b0: sub rsi, rdx
    rsi = t225;

    // 0x1410866b3: mov r9, rsi
    r9 = v8499;

    // 0x1410866c0: add rsi, r9
    rsi = t226;

    // 0x1410866c7: sub r9, rsi
    r9 = v8507;

    // 0x1410866d4: add rdi, r9
    rdi = t227;

    // 0x1410866db: add rax, r8
    rax = t228;

    // 0x1410866de: add rax, rcx
    rax = v8545;

    // 0x1410866e1: add rax, rdx
    rax = t229;

    // 0x1410866e4: add rax, rsi
    rax = v8561;

    // 0x1410866e7: add rax, rdi
    rax = v8569;

    // 0x1410866f4: add rcx, rax
    rcx = t230;

    // 0x1410866f7: add rcx, r13
    rcx = t231;

    // 0x141086701: pop rbp
    rbp = v2057;

    // 0x1403e9ab6: mov rsp, r12
    rsp = v8081;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7987;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8000;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7212;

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
    rax = v7654;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8046;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7761;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v7943;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8117;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8210;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403e9ac6: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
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
    *(uint8_t*)0x7fff001fee77 = t239;
    *(uint8_t*)0x7fff001fee76 = t240;
    *(uint8_t*)0x7fff001fee75 = t241;
    *(uint8_t*)0x7fff001fee74 = t242;
    *(uint8_t*)0x7fff001fee73 = t243;
    *(uint8_t*)0x7fff001fee72 = t244;
    *(uint8_t*)0x7fff001fee71 = t245;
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
    *(uint8_t*)0x7fff001fee97 = t246;
    *(uint8_t*)0x7fff001fee96 = t247;
    *(uint8_t*)0x7fff001fee95 = t248;
    *(uint8_t*)0x7fff001fee94 = t249;
    *(uint8_t*)0x7fff001fee93 = t250;
    *(uint8_t*)0x7fff001fee92 = t251;
    *(uint8_t*)0x7fff001fee91 = t252;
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
    *(uint8_t*)0x7fff001feecf = t253;
    *(uint8_t*)0x7fff001feece = t254;
    *(uint8_t*)0x7fff001feecd = t255;
    *(uint8_t*)0x7fff001feecc = t256;
    *(uint8_t*)0x7fff001feecb = t257;
    *(uint8_t*)0x7fff001feeca = t258;
    *(uint8_t*)0x7fff001feec9 = t259;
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
    *(uint8_t*)0x7fff001fee27 = t260;
    *(uint8_t*)0x7fff001fee26 = t261;
    *(uint8_t*)0x7fff001fee25 = t262;
    *(uint8_t*)0x7fff001fee24 = t263;
    *(uint8_t*)0x7fff001fee23 = t264;
    *(uint8_t*)0x7fff001fee22 = t265;
    *(uint8_t*)0x7fff001fee21 = t266;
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
    *(uint8_t*)0x7fff001fef2f = t267;
    *(uint8_t*)0x7fff001fef2e = t268;
    *(uint8_t*)0x7fff001fef2d = t269;
    *(uint8_t*)0x7fff001fef2c = t270;
    *(uint8_t*)0x7fff001fef2b = t271;
    *(uint8_t*)0x7fff001fef2a = t272;
    *(uint8_t*)0x7fff001fef29 = t273;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t274;
    *(uint8_t*)0x7fff001fef3e = t275;
    *(uint8_t*)0x7fff001fef3d = t276;
    *(uint8_t*)0x7fff001fef3c = t277;
    *(uint8_t*)0x7fff001fef3b = t278;
    *(uint8_t*)0x7fff001fef3a = t279;
    *(uint8_t*)0x7fff001fef39 = t280;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t281;
    *(uint8_t*)0x7fff001fef46 = t282;
    *(uint8_t*)0x7fff001fef45 = t283;
    *(uint8_t*)0x7fff001fef44 = t284;
    *(uint8_t*)0x7fff001fef43 = t285;
    *(uint8_t*)0x7fff001fef42 = t286;
    *(uint8_t*)0x7fff001fef41 = t287;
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
    *(uint8_t*)0x7fff001fef67 = t288;
    *(uint8_t*)0x7fff001fef66 = t289;
    *(uint8_t*)0x7fff001fef65 = t290;
    *(uint8_t*)0x7fff001fef64 = t291;
    *(uint8_t*)0x7fff001fef63 = t292;
    *(uint8_t*)0x7fff001fef62 = t293;
    *(uint8_t*)0x7fff001fef61 = t294;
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
    *(uint8_t*)0x7fff001fef97 = t295;
    *(uint8_t*)0x7fff001fef96 = t296;
    *(uint8_t*)0x7fff001fef95 = t297;
    *(uint8_t*)0x7fff001fef94 = t298;
    *(uint8_t*)0x7fff001fef93 = t299;
    *(uint8_t*)0x7fff001fef92 = t300;
    *(uint8_t*)0x7fff001fef91 = t301;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t302;
    *(uint8_t*)0x7fff001fef9e = t303;
    *(uint8_t*)0x7fff001fef9d = t304;
    *(uint8_t*)0x7fff001fef9c = t305;
    *(uint8_t*)0x7fff001fef9b = t306;
    *(uint8_t*)0x7fff001fef9a = t307;
    *(uint8_t*)0x7fff001fef99 = t308;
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
    *(uint8_t*)0x7fff001fefb7 = t309;
    *(uint8_t*)0x7fff001fefb6 = t310;
    *(uint8_t*)0x7fff001fefb5 = t311;
    *(uint8_t*)0x7fff001fefb4 = t312;
    *(uint8_t*)0x7fff001fefb3 = t313;
    *(uint8_t*)0x7fff001fefb2 = t314;
    *(uint8_t*)0x7fff001fefb1 = t315;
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

    // 0x1404549d3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14139bfff: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14139c00d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14139c022: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1410853d6: push rbp
    *(uint8_t*)0x7fff001fee37 = t288;
    *(uint8_t*)0x7fff001fee36 = t289;
    *(uint8_t*)0x7fff001fee35 = t290;
    *(uint8_t*)0x7fff001fee34 = t291;
    *(uint8_t*)0x7fff001fee33 = t292;
    *(uint8_t*)0x7fff001fee32 = t293;
    *(uint8_t*)0x7fff001fee31 = t294;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410853e5: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xfe;
    *(uint8_t*)0x7fff001fed56 = 0x65;
    *(uint8_t*)0x7fff001fed55 = 0x54;
    *(uint8_t*)0x7fff001fed54 = 0x68;
    *(uint8_t*)0x7fff001fed53 = 0x7a;
    *(uint8_t*)0x7fff001fed52 = 0x74;
    *(uint8_t*)0x7fff001fed51 = 0x2d;
    *(uint64_t*)0x7fff001fed50 = v2805;

    // 0x1410853f1: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t316;
    *(uint8_t*)0x7fff001fed9e = t317;
    *(uint8_t*)0x7fff001fed9d = t318;
    *(uint8_t*)0x7fff001fed9c = t319;
    *(uint8_t*)0x7fff001fed9b = t320;
    *(uint8_t*)0x7fff001fed9a = t321;
    *(uint8_t*)0x7fff001fed99 = t322;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x14108543e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x1190d48d1c94fe2;

    // 0x141085448: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v2891;

    // 0x141085458: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x42093737de62e7aa;

    // 0x141085462: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2923;

    // 0x141085470: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x42093737de62e7a9;

    // 0x141085480: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v2952;

    // 0x141085494: mov eax, dword ptr [r12 + 0x30]
    *(bytes<0>*)<sym> = t323;

    // 0x141085499: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t324;
    *(uint8_t*)0x7fff001fecf6 = t325;
    *(uint8_t*)0x7fff001fecf5 = t326;
    *(uint8_t*)0x7fff001fecf4 = t327;
    *(uint8_t*)0x7fff001fecf3 = t243;
    *(uint8_t*)0x7fff001fecf2 = t244;
    *(uint8_t*)0x7fff001fecf1 = t245;
    *(uint64_t*)0x7fff001fecf0 = v2993;

    // 0x1410854aa: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v3008;

    // 0x1410854b9: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = t335;
    *(uint8_t*)0x7fff001fed16 = t336;
    *(uint8_t*)0x7fff001fed15 = t337;
    *(uint8_t*)0x7fff001fed14 = t338;
    *(uint8_t*)0x7fff001fed13 = t339;
    *(uint8_t*)0x7fff001fed12 = t340;
    *(uint8_t*)0x7fff001fed11 = t341;
    *(uint64_t*)0x7fff001fed10 = v3021;

    // 0x1410854c8: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3034;

    // 0x1410854d7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3047;

    // 0x1410854e3: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t342;
    *(uint8_t*)0x7fff001fed76 = t343;
    *(uint8_t*)0x7fff001fed75 = t344;
    *(uint8_t*)0x7fff001fed74 = t345;
    *(uint8_t*)0x7fff001fed73 = t346;
    *(uint8_t*)0x7fff001fed72 = t347;
    *(uint8_t*)0x7fff001fed71 = t348;
    *(uint64_t*)0x7fff001fed70 = v3060;

    // 0x1410854f2: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t349;
    *(uint8_t*)0x7fff001fed06 = t350;
    *(uint8_t*)0x7fff001fed05 = t351;
    *(uint8_t*)0x7fff001fed04 = t352;
    *(uint8_t*)0x7fff001fed03 = t353;
    *(uint8_t*)0x7fff001fed02 = t354;
    *(uint8_t*)0x7fff001fed01 = t355;
    *(uint64_t*)0x7fff001fed00 = v3073;

    // 0x141085501: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = t356;
    *(uint8_t*)0x7fff001fed6e = t357;
    *(uint8_t*)0x7fff001fed6d = t358;
    *(uint8_t*)0x7fff001fed6c = t359;
    *(uint8_t*)0x7fff001fed6b = t360;
    *(uint8_t*)0x7fff001fed6a = t361;
    *(uint8_t*)0x7fff001fed69 = t362;
    *(uint64_t*)0x7fff001fed68 = v3086;

    // 0x141085510: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t363;
    *(uint8_t*)0x7fff001fed66 = t364;
    *(uint8_t*)0x7fff001fed65 = t365;
    *(uint8_t*)0x7fff001fed64 = t366;
    *(uint8_t*)0x7fff001fed63 = t367;
    *(uint8_t*)0x7fff001fed62 = t368;
    *(uint8_t*)0x7fff001fed61 = t369;
    *(uint64_t*)0x7fff001fed60 = v3099;

    // 0x14108551f: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t370;
    *(uint8_t*)0x7fff001fed96 = t371;
    *(uint8_t*)0x7fff001fed95 = t372;
    *(uint8_t*)0x7fff001fed94 = t373;
    *(uint8_t*)0x7fff001fed93 = t374;
    *(uint8_t*)0x7fff001fed92 = t375;
    *(uint8_t*)0x7fff001fed91 = t376;
    *(uint64_t*)0x7fff001fed90 = v3112;

    // 0x14108552e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t377;
    *(uint8_t*)0x7fff001fed8e = t378;
    *(uint8_t*)0x7fff001fed8d = t379;
    *(uint8_t*)0x7fff001fed8c = t380;
    *(uint8_t*)0x7fff001fed8b = t381;
    *(uint8_t*)0x7fff001fed8a = t382;
    *(uint8_t*)0x7fff001fed89 = t383;
    *(uint64_t*)0x7fff001fed88 = v3125;

    // 0x14108553d: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x2a;
    *(uint8_t*)0x7fff001fecfe = 0xd0;
    *(uint8_t*)0x7fff001fecfd = 0x62;
    *(uint8_t*)0x7fff001fecfc = 0x5c;
    *(uint8_t*)0x7fff001fecfb = 0x25;
    *(uint8_t*)0x7fff001fecfa = 0x60;
    *(uint8_t*)0x7fff001fecf9 = 0xa7;
    *(uint64_t*)0x7fff001fecf8 = v3138;

    // 0x14108554e: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed4f = t349;
    *(uint8_t*)0x7fff001fed4e = t350;
    *(uint8_t*)0x7fff001fed4d = t351;
    *(uint8_t*)0x7fff001fed4c = t352;
    *(uint8_t*)0x7fff001fed4b = t353;
    *(uint8_t*)0x7fff001fed4a = t354;
    *(uint8_t*)0x7fff001fed49 = t355;
    *(uint64_t*)0x7fff001fed48 = v3073;

    // 0x141085586: mov qword ptr [rdx + rcx], rbx
    *(uint8_t*)0x7fff001fed4f = t328;
    *(uint8_t*)0x7fff001fed4e = t329;
    *(uint8_t*)0x7fff001fed4d = t330;
    *(uint8_t*)0x7fff001fed4c = t331;
    *(uint8_t*)0x7fff001fed4b = t332;
    *(uint8_t*)0x7fff001fed4a = t333;
    *(uint8_t*)0x7fff001fed49 = t334;
    *(uint64_t*)0x7fff001fed48 = v3008;

    // 0x1410855be: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001fed4f = t342;
    *(uint8_t*)0x7fff001fed4e = t343;
    *(uint8_t*)0x7fff001fed4d = t344;
    *(uint8_t*)0x7fff001fed4c = t345;
    *(uint8_t*)0x7fff001fed4b = t346;
    *(uint8_t*)0x7fff001fed4a = t347;
    *(uint8_t*)0x7fff001fed49 = t348;
    *(uint64_t*)0x7fff001fed48 = v3060;

    // 0x1410855f6: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001fed48 = v3006;

    // 0x14108562e: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fed4f = t335;
    *(uint8_t*)0x7fff001fed4e = t336;
    *(uint8_t*)0x7fff001fed4d = t337;
    *(uint8_t*)0x7fff001fed4c = t338;
    *(uint8_t*)0x7fff001fed4b = t339;
    *(uint8_t*)0x7fff001fed4a = t340;
    *(uint8_t*)0x7fff001fed49 = t341;
    *(uint64_t*)0x7fff001fed48 = v3021;

    // 0x14108565c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v3453;

    // 0x141085660: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x7f;
    *(uint8_t*)0x7fff001fed0c = 0xff;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x1f;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v2673;

    // 0x141085691: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3524;

    // 0x1410856bf: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v2965;

    // 0x1410856c9: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3597;

    // 0x1410856ea: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3627;

    // 0x1410856fb: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xf0;
    *(uint64_t*)0x7fff001fed78 = v2831;

    // 0x141085705: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3669;

    // 0x141085723: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v3699;

    // 0x14108575b: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x7b;
    *(uint8_t*)0x7fff001fedee = 0x3b;
    *(uint8_t*)0x7fff001feded = 0x95;
    *(uint8_t*)0x7fff001fedec = 0x38;
    *(uint8_t*)0x7fff001fedeb = 0xdf;
    *(uint8_t*)0x7fff001fedea = 0x5d;
    *(uint8_t*)0x7fff001fede9 = 0x41;
    *(uint64_t*)0x7fff001fede8 = v2948;

    // 0x141085783: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3823;

    // 0x14108578f: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v3842;

    // 0x1410857a0: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0xb2e2e6efdb5ef230;

    // 0x1410857a7: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3878;

    // 0x1410857eb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3963;

    // 0x141085804: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3991;

    // 0x141085829: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4037;

    // 0x141085872: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108587a: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085895: mov qword ptr [rdx + r12], r15
    *(uint8_t*)0x7fff001fed4f = t384;
    *(uint8_t*)0x7fff001fed4e = t385;
    *(uint8_t*)0x7fff001fed4d = t386;
    *(uint8_t*)0x7fff001fed4c = t387;
    *(uint8_t*)0x7fff001fed4b = t388;
    *(uint8_t*)0x7fff001fed4a = t389;
    *(uint8_t*)0x7fff001fed49 = t390;
    *(uint64_t*)0x7fff001fed48 = v4178;

    // 0x1410858f0: cmp qword ptr [rbp - 0x70], rdi
    *(bytes<0>*)<sym> = v3991;

    // 0x1410858fb: cmp rdi, r14
    *(bytes<0>*)<sym> = v4325;

    // 0x141085904: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085910: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085920: cmp r8d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14108593e: mov qword ptr [r8 + r10], r9
    *(uint8_t*)0x7fff001fed4f = t391;
    *(uint8_t*)0x7fff001fed4e = t392;
    *(uint8_t*)0x7fff001fed4d = t393;
    *(uint8_t*)0x7fff001fed4c = t394;
    *(uint8_t*)0x7fff001fed4b = t395;
    *(uint8_t*)0x7fff001fed4a = t396;
    *(uint8_t*)0x7fff001fed49 = t397;
    *(uint64_t*)0x7fff001fed48 = v4424;

    // 0x141085946: test eax, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141085976: mov qword ptr [rbp - 0x70], r11
    *(uint8_t*)0x7fff001fedc7 = 0x28;
    *(uint8_t*)0x7fff001fedc6 = 0x3a;
    *(uint8_t*)0x7fff001fedc5 = 0xe8;
    *(uint8_t*)0x7fff001fedc4 = 0x98;
    *(uint8_t*)0x7fff001fedc3 = 0x89;
    *(uint8_t*)0x7fff001fedc2 = 0x16;
    *(uint8_t*)0x7fff001fedc1 = 0xfe;
    *(uint64_t*)0x7fff001fedc0 = v4527;

    // 0x1410859e7: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0xff;
    *(uint8_t*)0x7fff001fedae = 0xff;
    *(uint8_t*)0x7fff001fedad = 0xff;
    *(uint8_t*)0x7fff001fedac = 0xfe;
    *(uint8_t*)0x7fff001fedab = 0xbf;
    *(uint8_t*)0x7fff001fedaa = 0xff;
    *(uint8_t*)0x7fff001feda9 = 0xc2;
    *(uint64_t*)0x7fff001feda8 = v4637;

    // 0x1410859f1: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x74;
    *(uint8_t*)0x7fff001fedb6 = 0x4f;
    *(uint8_t*)0x7fff001fedb5 = 0x29;
    *(uint8_t*)0x7fff001fedb4 = 0xde;
    *(uint8_t*)0x7fff001fedb3 = 0x52;
    *(uint8_t*)0x7fff001fedb2 = 0xa;
    *(uint8_t*)0x7fff001fedb1 = 0x40;
    *(uint64_t*)0x7fff001fedb0 = v4656;

    // 0x1410859f8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x8b;
    *(uint8_t*)0x7fff001fedbe = 0xb0;
    *(uint8_t*)0x7fff001fedbd = 0xd6;
    *(uint8_t*)0x7fff001fedbc = 0x20;
    *(uint8_t*)0x7fff001fedbb = 0x6d;
    *(uint8_t*)0x7fff001fedba = 0xf5;
    *(uint8_t*)0x7fff001fedb9 = 0x81;
    *(uint64_t*)0x7fff001fedb8 = v4626;

    // 0x141085afe: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0xf6;
    *(uint8_t*)0x7fff001fedce = 0xc4;
    *(uint8_t*)0x7fff001fedcd = 0x1;
    *(uint8_t*)0x7fff001fedcc = 0xe9;
    *(uint8_t*)0x7fff001fedcb = 0x24;
    *(uint8_t*)0x7fff001fedca = 0xec;
    *(uint8_t*)0x7fff001fedc9 = 0x6f;
    *(uint64_t*)0x7fff001fedc8 = v4965;

    // 0x141085b44: mov qword ptr [rcx + r11], r10
    *(uint8_t*)0x7fff001fed4f = t398;
    *(uint8_t*)0x7fff001fed4e = t399;
    *(uint8_t*)0x7fff001fed4d = t400;
    *(uint8_t*)0x7fff001fed4c = t401;
    *(uint8_t*)0x7fff001fed4b = t402;
    *(uint8_t*)0x7fff001fed4a = t403;
    *(uint8_t*)0x7fff001fed49 = t404;
    *(uint64_t*)0x7fff001fed48 = v5044;

    // 0x141085b5f: cmp r9, rax
    *(bytes<0>*)<sym> = t405;

    // 0x141085b92: and r11d, edx
    *(bytes<0>*)<sym> = t406;

    // 0x141085c04: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t407;
    *(uint8_t*)0x7fff001fee1e = t408;
    *(uint8_t*)0x7fff001fee1d = t409;
    *(uint8_t*)0x7fff001fee1c = t410;
    *(uint8_t*)0x7fff001fee1b = t411;
    *(uint8_t*)0x7fff001fee1a = t412;
    *(uint8_t*)0x7fff001fee19 = t413;
    *(uint64_t*)0x7fff001fee18 = v5261;

    // 0x141085c24: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5315;

    // 0x141085c55: mov qword ptr [r9 + r12], rcx
    *(uint8_t*)0x7fff001fed4f = 0x16;
    *(uint8_t*)0x7fff001fed4e = 0xbb;
    *(uint8_t*)0x7fff001fed4d = 0xfe;
    *(uint8_t*)0x7fff001fed4c = 0x7;
    *(uint8_t*)0x7fff001fed4b = 0x73;
    *(uint8_t*)0x7fff001fed4a = 0x65;
    *(uint8_t*)0x7fff001fed49 = 0x96;
    *(uint64_t*)0x7fff001fed48 = v5368;

    // 0x141085c61: mov qword ptr [r9 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x28;
    *(uint8_t*)0x7fff001ff00e = 0x3a;
    *(uint8_t*)0x7fff001ff00d = 0xe8;
    *(uint8_t*)0x7fff001ff00c = 0x98;
    *(uint8_t*)0x7fff001ff00b = 0x89;
    *(uint8_t*)0x7fff001ff00a = 0x16;
    *(uint8_t*)0x7fff001ff009 = 0xfe;
    *(uint64_t*)0x7fff001ff008 = v4604;

    // 0x141085c7c: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t414;
    *(uint8_t*)0x7fff001fed1e = t415;
    *(uint8_t*)0x7fff001fed1d = t416;
    *(uint8_t*)0x7fff001fed1c = t417;
    *(uint8_t*)0x7fff001fed1b = t418;
    *(uint8_t*)0x7fff001fed1a = t419;
    *(uint8_t*)0x7fff001fed19 = t420;
    *(uint64_t*)0x7fff001fed18 = v5418;

    // 0x141085d3f: and r9d, r10d
    *(bytes<0>*)<sym> = t421;

    // 0x141085d42: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = t422;
    *(uint8_t*)0x7fff001fee06 = t423;
    *(uint8_t*)0x7fff001fee05 = t424;
    *(uint8_t*)0x7fff001fee04 = t425;
    *(uint8_t*)0x7fff001fee03 = t426;
    *(uint8_t*)0x7fff001fee02 = t427;
    *(uint8_t*)0x7fff001fee01 = t428;
    *(uint64_t*)0x7fff001fee00 = v5651;

    // 0x141085d61: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0xba;
    *(uint8_t*)0x7fff001fedde = 0x6f;
    *(uint8_t*)0x7fff001feddd = 0x66;
    *(uint8_t*)0x7fff001feddc = 0xfd;
    *(uint8_t*)0x7fff001feddb = 0xef;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xe7;
    *(uint64_t*)0x7fff001fedd8 = v5691;

    // 0x141085d72: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = 0x16;
    *(uint8_t*)0x7fff001fed26 = 0xbb;
    *(uint8_t*)0x7fff001fed25 = 0xfe;
    *(uint8_t*)0x7fff001fed24 = 0x7;
    *(uint8_t*)0x7fff001fed23 = 0x73;
    *(uint8_t*)0x7fff001fed22 = 0x65;
    *(uint8_t*)0x7fff001fed21 = 0x96;
    *(uint64_t*)0x7fff001fed20 = v5505;

    // 0x141085db0: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = 0x5e;
    *(uint8_t*)0x7fff001fede6 = 0x71;
    *(uint8_t*)0x7fff001fede5 = 0xad;
    *(uint8_t*)0x7fff001fede4 = 0x44;
    *(uint8_t*)0x7fff001fede3 = 0xd9;
    *(uint8_t*)0x7fff001fede2 = 0xc6;
    *(uint8_t*)0x7fff001fede1 = 0x52;
    *(uint64_t*)0x7fff001fede0 = v5791;

    // 0x141085dc5: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5815;

    // 0x141085df8: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x61;
    *(uint8_t*)0x7fff001fedd6 = 0xb1;
    *(uint8_t*)0x7fff001fedd5 = 0xb8;
    *(uint8_t*)0x7fff001fedd4 = 0x70;
    *(uint8_t*)0x7fff001fedd3 = 0xe3;
    *(uint8_t*)0x7fff001fedd2 = 0xc6;
    *(uint8_t*)0x7fff001fedd1 = 0xaf;
    *(uint64_t*)0x7fff001fedd0 = v5886;

    // 0x141085f11: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v6213;

    // 0x141085f5b: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6301;

    // 0x141086049: mov qword ptr [rbp - 0x40], r15
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6585;

    // 0x141086097: cmp r13, rcx
    *(bytes<0>*)<sym> = t429;

    // 0x1410860e0: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t430;
    *(uint8_t*)0x7fff001fed36 = t431;
    *(uint8_t*)0x7fff001fed35 = t432;
    *(uint8_t*)0x7fff001fed34 = t433;
    *(uint8_t*)0x7fff001fed33 = t434;
    *(uint8_t*)0x7fff001fed32 = t435;
    *(uint8_t*)0x7fff001fed31 = t436;
    *(uint64_t*)0x7fff001fed30 = v6756;

    // 0x141086121: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v6701;

    // 0x14108612b: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t437;
    *(uint8_t*)0x7fff001fed3e = t438;
    *(uint8_t*)0x7fff001fed3d = t439;
    *(uint8_t*)0x7fff001fed3c = t440;
    *(uint8_t*)0x7fff001fed3b = t441;
    *(uint8_t*)0x7fff001fed3a = t442;
    *(uint8_t*)0x7fff001fed39 = t443;
    *(uint64_t*)0x7fff001fed38 = v6861;

    // 0x141086170: and eax, ebx
    *(bytes<0>*)<sym> = t444;

    // 0x141086184: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t445;
    *(uint8_t*)0x7fff001fedfe = t446;
    *(uint8_t*)0x7fff001fedfd = t447;
    *(uint8_t*)0x7fff001fedfc = t448;
    *(uint8_t*)0x7fff001fedfb = t449;
    *(uint8_t*)0x7fff001fedfa = t450;
    *(uint8_t*)0x7fff001fedf9 = t451;
    *(uint64_t*)0x7fff001fedf8 = v6950;

    // 0x141086199: mov r8d, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x1410861cd: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t453;
    *(uint8_t*)0x7fff001fee1e = t454;
    *(uint8_t*)0x7fff001fee1d = t455;
    *(uint8_t*)0x7fff001fee1c = t456;
    *(uint8_t*)0x7fff001fee1b = t457;
    *(uint8_t*)0x7fff001fee1a = t458;
    *(uint8_t*)0x7fff001fee19 = t459;
    *(uint64_t*)0x7fff001fee18 = v7069;

    // 0x1410861ed: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t460;
    *(uint8_t*)0x7fff001feda6 = t461;
    *(uint8_t*)0x7fff001feda5 = t462;
    *(uint8_t*)0x7fff001feda4 = t463;
    *(uint8_t*)0x7fff001feda3 = t464;
    *(uint8_t*)0x7fff001feda2 = t465;
    *(uint8_t*)0x7fff001feda1 = t466;
    *(uint64_t*)0x7fff001feda0 = v7100;

    // 0x1410861f4: mov ecx, edi
    *(bytes<0>*)<sym> = t467;

    // 0x14108622c: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7182;

    // 0x1410862e8: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x1;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v7377;

    // 0x141086307: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x1001ff000;

    // 0x141086378: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6943;

    // 0x1410863d9: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t468;
    *(uint8_t*)0x7fff001fee26 = t469;
    *(uint8_t*)0x7fff001fee25 = t470;
    *(uint8_t*)0x7fff001fee24 = t471;
    *(uint8_t*)0x7fff001fee23 = t472;
    *(uint8_t*)0x7fff001fee22 = t473;
    *(uint8_t*)0x7fff001fee21 = t474;
    *(uint64_t*)0x7fff001fee20 = v7674;

    // 0x14108647c: cmp r11, qword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = 0xe9e4ea02;

    // 0x1410864e1: mov qword ptr [rax], r13
    *(uint8_t*)0x7fff001fee47 = t475;
    *(uint8_t*)0x7fff001fee46 = t476;
    *(uint8_t*)0x7fff001fee45 = t477;
    *(uint8_t*)0x7fff001fee44 = t478;
    *(uint8_t*)0x7fff001fee43 = t479;
    *(uint8_t*)0x7fff001fee42 = t480;
    *(uint8_t*)0x7fff001fee41 = t481;
    *(uint64_t*)0x7fff001fee40 = v7974;

    // 0x1410864e8: mov qword ptr [rax + 8], r9
    *(uint8_t*)0x7fff001fee4f = t482;
    *(uint8_t*)0x7fff001fee4e = t483;
    *(uint8_t*)0x7fff001fee4d = t484;
    *(uint8_t*)0x7fff001fee4c = t485;
    *(uint8_t*)0x7fff001fee4b = t486;
    *(uint8_t*)0x7fff001fee4a = t487;
    *(uint8_t*)0x7fff001fee49 = t488;
    *(uint64_t*)0x7fff001fee48 = v7987;

    // 0x1410864f3: mov qword ptr [rax + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t489;
    *(uint8_t*)0x7fff001fee96 = t490;
    *(uint8_t*)0x7fff001fee95 = t491;
    *(uint8_t*)0x7fff001fee94 = t492;
    *(uint8_t*)0x7fff001fee93 = t493;
    *(uint8_t*)0x7fff001fee92 = t494;
    *(uint8_t*)0x7fff001fee91 = t495;
    *(uint64_t*)0x7fff001fee90 = v8000;

    // 0x1410864f7: mov qword ptr [rax + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t496;
    *(uint8_t*)0x7fff001feece = t497;
    *(uint8_t*)0x7fff001feecd = t498;
    *(uint8_t*)0x7fff001feecc = t499;
    *(uint8_t*)0x7fff001feecb = t500;
    *(uint8_t*)0x7fff001feeca = t501;
    *(uint8_t*)0x7fff001feec9 = t502;
    *(uint64_t*)0x7fff001feec8 = v7212;

    // 0x1410864fe: mov qword ptr [rax + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t503;
    *(uint8_t*)0x7fff001feeee = t504;
    *(uint8_t*)0x7fff001feeed = t505;
    *(uint8_t*)0x7fff001feeec = t506;
    *(uint8_t*)0x7fff001feeeb = t507;
    *(uint8_t*)0x7fff001feeea = t508;
    *(uint8_t*)0x7fff001feee9 = t509;
    *(uint64_t*)0x7fff001feee8 = v7509;

    // 0x141086505: mov qword ptr [rax + 0xf0], rbx
    *(uint8_t*)0x7fff001fef37 = t510;
    *(uint8_t*)0x7fff001fef36 = t511;
    *(uint8_t*)0x7fff001fef35 = t512;
    *(uint8_t*)0x7fff001fef34 = t513;
    *(uint8_t*)0x7fff001fef33 = t514;
    *(uint8_t*)0x7fff001fef32 = t515;
    *(uint8_t*)0x7fff001fef31 = t516;
    *(uint64_t*)0x7fff001fef30 = v7654;

    // 0x141086510: mov qword ptr [rax + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t517;
    *(uint8_t*)0x7fff001fef3e = t518;
    *(uint8_t*)0x7fff001fef3d = t519;
    *(uint8_t*)0x7fff001fef3c = t520;
    *(uint8_t*)0x7fff001fef3b = t521;
    *(uint8_t*)0x7fff001fef3a = t522;
    *(uint8_t*)0x7fff001fef39 = t523;
    *(uint64_t*)0x7fff001fef38 = v8046;

    // 0x141086517: mov qword ptr [rax + 0x100], r12
    *(uint8_t*)0x7fff001fef47 = t524;
    *(uint8_t*)0x7fff001fef46 = t525;
    *(uint8_t*)0x7fff001fef45 = t526;
    *(uint8_t*)0x7fff001fef44 = t527;
    *(uint8_t*)0x7fff001fef43 = t528;
    *(uint8_t*)0x7fff001fef42 = t529;
    *(uint8_t*)0x7fff001fef41 = t530;
    *(uint64_t*)0x7fff001fef40 = v7761;

    // 0x14108651e: mov qword ptr [rax + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t531;
    *(uint8_t*)0x7fff001fef66 = t532;
    *(uint8_t*)0x7fff001fef65 = t533;
    *(uint8_t*)0x7fff001fef64 = t534;
    *(uint8_t*)0x7fff001fef63 = t535;
    *(uint8_t*)0x7fff001fef62 = t536;
    *(uint8_t*)0x7fff001fef61 = t537;
    *(uint64_t*)0x7fff001fef60 = v7943;

    // 0x14108653b: and ecx, eax
    *(bytes<0>*)<sym> = t538;

    // 0x141086547: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t539;
    *(uint8_t*)0x7fff001fef96 = t540;
    *(uint8_t*)0x7fff001fef95 = t541;
    *(uint8_t*)0x7fff001fef94 = t542;
    *(uint8_t*)0x7fff001fef93 = t543;
    *(uint8_t*)0x7fff001fef92 = t544;
    *(uint8_t*)0x7fff001fef91 = t545;
    *(uint64_t*)0x7fff001fef90 = v8117;

    // 0x141086593: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t546;
    *(uint8_t*)0x7fff001fef9e = t547;
    *(uint8_t*)0x7fff001fef9d = t548;
    *(uint8_t*)0x7fff001fef9c = t549;
    *(uint8_t*)0x7fff001fef9b = t550;
    *(uint8_t*)0x7fff001fef9a = t551;
    *(uint8_t*)0x7fff001fef99 = t552;
    *(uint64_t*)0x7fff001fef98 = v8210;

    // 0x1410865eb: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0xf6;
    *(uint8_t*)0x7fff001fefde = 0xc4;
    *(uint8_t*)0x7fff001fefdd = 0x1;
    *(uint8_t*)0x7fff001fefdc = 0xe9;
    *(uint8_t*)0x7fff001fefdb = 0x24;
    *(uint8_t*)0x7fff001fefda = 0xec;
    *(uint8_t*)0x7fff001fefd9 = 0x6f;
    *(uint64_t*)0x7fff001fefd8 = v8310;

    // 0x141086647: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x1;
    *(uint8_t*)0x7fff001fefe3 = 0x40;
    *(uint8_t*)0x7fff001fefe2 = 0x46;
    *(uint8_t*)0x7fff001fefe1 = 0xbf;
    *(uint64_t*)0x7fff001fefe0 = v8401;

    // 0x141086663: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t553;
    *(uint8_t*)0x7fff001fefee = t554;
    *(uint8_t*)0x7fff001fefed = t555;
    *(uint8_t*)0x7fff001fefec = t556;
    *(uint8_t*)0x7fff001fefeb = t557;
    *(uint8_t*)0x7fff001fefea = t558;
    *(uint8_t*)0x7fff001fefe9 = t559;
    *(uint64_t*)0x7fff001fefe8 = v8430;

    // 0x1403e9ab9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x9a;
    *(uint64_t*)0x7fff001fee38 = 0x1403e9abe;

    // 0x1403e9ac6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x9a;
    *(uint64_t*)0x7fff001feff8 = 0x1403e9aca;

    // 0x283ae8988916fe32: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t560;
    *(uint8_t*)0x283ae8988916fe32 = t560;

    // 0x283ae8988916fe34: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t561;
    *(uint8_t*)0x283ae8988916fe32 = t561;

    // 0x283ae8988916fe36: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t562;
    *(uint8_t*)0x283ae8988916fe32 = t562;

    // 0x283ae8988916fe38: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t563;
    *(uint8_t*)0x283ae8988916fe32 = t563;

    // 0x283ae8988916fe3a: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t564;
    *(uint8_t*)0x283ae8988916fe32 = t564;

    // 0x283ae8988916fe3c: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t565;
    *(uint8_t*)0x283ae8988916fe32 = t565;

    // 0x283ae8988916fe3e: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t566;
    *(uint8_t*)0x283ae8988916fe32 = t566;

    // 0x283ae8988916fe40: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t567;
    *(uint8_t*)0x283ae8988916fe32 = t567;

    // 0x283ae8988916fe42: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t568;
    *(uint8_t*)0x283ae8988916fe32 = t568;

    // 0x283ae8988916fe44: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t569;
    *(uint8_t*)0x283ae8988916fe32 = t569;

    // 0x283ae8988916fe46: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t570;
    *(uint8_t*)0x283ae8988916fe32 = t570;

    // 0x283ae8988916fe48: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t571;
    *(uint8_t*)0x283ae8988916fe32 = t571;

    // 0x283ae8988916fe4a: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t572;
    *(uint8_t*)0x283ae8988916fe32 = t572;

    // 0x283ae8988916fe4c: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t573;
    *(uint8_t*)0x283ae8988916fe32 = t573;

    // 0x283ae8988916fe4e: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t574;
    *(uint8_t*)0x283ae8988916fe32 = t574;

    // 0x283ae8988916fe50: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t575;
    *(uint8_t*)0x283ae8988916fe32 = t575;

    // 0x283ae8988916fe52: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t576;
    *(uint8_t*)0x283ae8988916fe32 = t576;

    // 0x283ae8988916fe54: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t577;
    *(uint8_t*)0x283ae8988916fe32 = t577;

    // 0x283ae8988916fe56: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t578;
    *(uint8_t*)0x283ae8988916fe32 = t578;

    // 0x283ae8988916fe58: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t579;
    *(uint8_t*)0x283ae8988916fe32 = t579;

    // 0x283ae8988916fe5a: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t580;
    *(uint8_t*)0x283ae8988916fe32 = t580;

    // 0x283ae8988916fe5c: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t581;
    *(uint8_t*)0x283ae8988916fe32 = t581;

    // 0x283ae8988916fe5e: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t582;
    *(uint8_t*)0x283ae8988916fe32 = t582;

    // 0x283ae8988916fe60: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t583;
    *(uint8_t*)0x283ae8988916fe32 = t583;

    // 0x283ae8988916fe62: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t584;
    *(uint8_t*)0x283ae8988916fe32 = t584;

    // 0x283ae8988916fe64: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t585;
    *(uint8_t*)0x283ae8988916fe32 = t585;

    // 0x283ae8988916fe66: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t586;
    *(uint8_t*)0x283ae8988916fe32 = t586;

    // 0x283ae8988916fe68: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t587;
    *(uint8_t*)0x283ae8988916fe32 = t587;

    // 0x283ae8988916fe6a: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t588;
    *(uint8_t*)0x283ae8988916fe32 = t588;

    // 0x283ae8988916fe6c: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t589;
    *(uint8_t*)0x283ae8988916fe32 = t589;

    // 0x283ae8988916fe6e: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t590;
    *(uint8_t*)0x283ae8988916fe32 = t590;

    // 0x283ae8988916fe70: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t591;
    *(uint8_t*)0x283ae8988916fe32 = t591;

    // 0x283ae8988916fe72: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t592;
    *(uint8_t*)0x283ae8988916fe32 = t592;

    // 0x283ae8988916fe74: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t593;
    *(uint8_t*)0x283ae8988916fe32 = t593;

    // 0x283ae8988916fe76: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t594;
    *(uint8_t*)0x283ae8988916fe32 = t594;

    // 0x283ae8988916fe78: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t595;
    *(uint8_t*)0x283ae8988916fe32 = t595;

    // 0x283ae8988916fe7a: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t596;
    *(uint8_t*)0x283ae8988916fe32 = t596;

    // 0x283ae8988916fe7c: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t597;
    *(uint8_t*)0x283ae8988916fe32 = t597;

    // 0x283ae8988916fe7e: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t598;
    *(uint8_t*)0x283ae8988916fe32 = t598;

    // 0x283ae8988916fe80: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t599;
    *(uint8_t*)0x283ae8988916fe32 = t599;

    // 0x283ae8988916fe82: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t600;
    *(uint8_t*)0x283ae8988916fe32 = t600;

    // 0x283ae8988916fe84: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t601;
    *(uint8_t*)0x283ae8988916fe32 = t601;

    // 0x283ae8988916fe86: add byte ptr [rax], al
    *(uint8_t*)0x283ae8988916fe32 = t602;
    *(uint8_t*)0x283ae8988916fe32 = t602;
```
