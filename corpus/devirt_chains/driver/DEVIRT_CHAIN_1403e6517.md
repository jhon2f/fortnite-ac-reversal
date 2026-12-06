# Devirtualized pseudocode — chain driver_1403e6517

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e6517` |
| seed | `0xd7d7a234fb02e6bf` |
| insns_emulated | `894` |
| expected_insns | `1743` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 804 |
| raw mem_writes | 1066 |
| stmts after lifting | 1870 |
| constant-only writes before fold | 1064 |
| constant-only writes after fold  | 1064 |
| byte-stores coalesced | 102 |
| stmts killed by DCE | 564 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.05 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v2879 - v2831)
    t2 = (v2889 - v2837)
    t3 = (v2899 + v2891)
    t4 = (v2837 + v2831)
    t5 = (v2926 + v2911)
    t6 = (v2881 - v3058)
    t7 = (v3073 + v3065)
    t8 = (v3058 + v2831)
    t9 = (v3087 + v3083)
   t10 = (v3048 + v3151)
   t11 = (v2831 - v2877)
   t12 = (v3217 + v3210)
   t13 = (v3233 + v3225)
   t14 = zext<?>(v3678)
   t15 = (v3668 * v3679)
   t16 = (v3712 + v3686)
   t17 = (v3788 * v3786)
   t18 = (v3499 - v3813)
   t19 = (v3813 + v3746)
   t20 = (v3870 + v3817)
   t21 = (v4339 ^ v4335)
   t22 = (v4341 * v4335)
   t23 = (v4352 >> 0x3c)
   t24 = (v4361 >> 0x20)
   t25 = (v4363 >> (zext<64>(extract<7:0>(v4354)) & 0x3f))
   t26 = (v4370 ^ v4348)
   t27 = (v4386 ^ v4384)
   t28 = (v4388 * v4384)
   t29 = (v4399 >> 0x3c)
   t30 = (v4408 >> 0x20)
   t31 = (v4410 >> (zext<64>(extract<7:0>(v4401)) & 0x3f))
   t32 = (v4377 * v4335)
   t33 = (v4417 ^ v4395)
   t34 = (v4428 * v4384)
   t35 = (v4435 ^ v4424)
   t36 = (v4448 ^ v4446)
   t37 = (v4450 * v4446)
   t38 = (v4461 >> 0x3c)
   t39 = (v4470 >> 0x20)
   t40 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t41 = (v4486 ^ v4439)
   t42 = (v4479 ^ v4457)
   t43 = (v4495 * v4446)
   t44 = (v4502 ^ v4424)
   t45 = (v4513 ^ v4506)
   t46 = (v4515 | v4488)
   t47 = concat(extract<63:8>(v4562), ((v4567 == 1) ? 0x1 : 0x0))
   t48 = (v4573 ^ v4571)
   t49 = (v4575 * v4571)
   t50 = (v4586 >> 0x3c)
   t51 = (v4595 >> 0x20)
   t52 = (v4597 >> (zext<64>(extract<7:0>(v4588)) & 0x3f))
   t53 = (v4604 ^ v4582)
   t54 = (v4611 * v4571)
   t55 = concat(extract<63:8>(v4562), (((v4567 == 1) ? 0x1 : 0x0) & 0x1))
   t56 = (v4618 ^ v4424)
   t57 = concat(0x0, ((v4646 == 1) ? 0x1 : 0x0))
   t58 = zext<?>(v4653)
   t59 = zext<?>(v4656)
   t60 = (v4679 ^ v4677)
   t61 = (v4681 * v4677)
   t62 = (v4692 >> 0x3c)
   t63 = (v4701 >> 0x20)
   t64 = (v4703 >> (zext<64>(extract<7:0>(v4694)) & 0x3f))
   t65 = (v4710 ^ v4688)
   t66 = (v4717 * v4677)
   t67 = (v4724 ^ v4424)
   t68 = (v4743 - v4735)
   t69 = (v4753 + v4745)
   t70 = (v4755 * v4664)
   t71 = (v4763 + v4735)
   t72 = concat(0x0, (0x1 & v2828))
   t73 = zext<?>(v4785)
   t74 = (v4799 - v4767)
   t75 = (v4801 * v4786)
   t76 = (v4767 + v4813)
   t77 = (v4870 - v4868)
   t78 = (v5178 | v4530)
   t79 = (v5397 + v4728)
   t80 = (v5399 * v5176)
   t81 = (v5411 - v5407)
   t82 = (v5413 * v5227)
   t83 = (v5421 + v5407)
   t84 = (v5441 - v5425)
   t85 = (v5451 + v5390)
   t86 = (v5390 - v4767)
   t87 = (v5478 - v5486)
   t88 = (v5488 - v5062)
   t89 = (v5504 + v5496)
   t90 = (v5574 - v4767)
   t91 = (v5587 - v5486)
   t92 = (v5595 - v5062)
   t93 = (v5619 + v5611)
   t94 = (v4767 + v2792)
   t95 = (v5629 + v5486)
   t96 = (v5637 + v5062)
   t97 = (v5661 + v5653)
   t98 = (v5663 + v5671)
   t99 = (v5755 - v5425)
  t100 = (v5781 * v5789)
  t101 = (v5771 - v5791)
  t102 = (v5814 + v5806)
  t103 = (v5816 * v5824)
  t104 = (v5806 - v5826)
  t105 = (v5849 + v5841)
  t106 = concat(extract<63:8>(v5872), (v4784 | 0xb6))
  t107 = concat(extract<63:8>(v5872), ((v4784 | 0xb6) | 0x1))
  t108 = zext<?>(v5891)
  t109 = zext<?>(v5894)
  t110 = (v5895 | v5789)
  t111 = (v5926 * v3170)
  t112 = (v5937 - v5933)
  t113 = (v5933 + v3131)
  t114 = (v5961 + v5953)
  t115 = (v5841 - v5859)
  t116 = (v5979 + v5971)
  t117 = (v6001 + v5993)
  t118 = (v5963 + v6024)
  t119 = concat(extract<63:8>(v6060), ~(extract<7:0>(v6060)))
  t120 = concat(extract<63:8>(v6060), (~(extract<7:0>(v6060)) | 0x1))
  t121 = (v6073 * v6075)
  t122 = zext<?>(v6082)
  t123 = zext<?>(v6085)
  t124 = (v6093 * v6075)
  t125 = (v6101 * v6095)
  t126 = (v6103 + v6077)
  t127 = (v6075 * v6099)
  t128 = (v6115 + v5733)
  t129 = (v6095 * v6127)
  t130 = (v6133 + v6119)
  t131 = (v6135 + v6129)
  t132 = (v6151 + v6107)
  t133 = -(v6226)
  t134 = (v6244 + v6226)
  t135 = (v6312 * v6314)
  t136 = (v6086 * v6314)
  t137 = (v6326 * v6320)
  t138 = (v6333 + v6316)
  t139 = (v6320 * v6310)
  t140 = (v6345 + v3794)
  t141 = (v6357 + v6337)
  t142 = (v6380 - v5767)
  t143 = (v6390 + v6382)
  t144 = (v5425 + v2792)
  t145 = (v6404 + v5767)
  t146 = (v6420 + v6412)
  t147 = (v6449 + v5791)
  t148 = (v6457 + v5826)
  t149 = (v6465 + v5859)
  t150 = (v6481 + v6013)
  t151 = (v6497 + v6489)
  t152 = (v6499 + v5677)
  t153 = (v6681 * v6679)
  t154 = (v6687 >> 0x20)
  t155 = (v6696 >> 0x3c)
  t156 = (v6689 >> (zext<64>(extract<7:0>(v6698)) & 0x3f))
  t157 = (v6705 ^ v6683)
  t158 = (v6714 * v6679)
  t159 = (v6721 ^ v6675)
  t160 = (v6677 << 0x30)
  t161 = (v6732 | v6571)
  t162 = (v6746 * v6725)
  t163 = -(v6748)
  t164 = (v6764 * v6725)
  t165 = (v6770 ^ v6675)
  t166 = (v6772 ^ v6766)
  t167 = (v6786 * v6725)
  t168 = (v6792 - v6788)
  t169 = (v6858 * v6856)
  t170 = (v6864 >> 0x20)
  t171 = (v6873 >> 0x3c)
  t172 = (v6866 >> (zext<64>(extract<7:0>(v6875)) & 0x3f))
  t173 = (v6882 ^ v6860)
  t174 = (v6889 * v6856)
  t175 = (v6896 ^ v6854)
  t176 = (v6907 * v6900)
  t177 = (v6913 ^ v6909)
  t178 = (v6922 * v6900)
  t179 = (v6928 ^ v6924)
  t180 = (v6937 * v6900)
  t181 = (v6943 ^ v6939)
  t182 = (v6962 * v6852)
  t183 = extract<127:64>((zext<?>(v6962) * zext<?>(v6852)))
  t184 = extract<63:0>(bvudiv(concat(v6965, v6964), 0x0))
  t185 = extract<63:0>(bvurem(concat(v6965, v6964), 0x0))
  t186 = extract<63:56>(v2048)
  t187 = extract<55:48>(v2048)
  t188 = extract<47:40>(v2048)
  t189 = extract<39:32>(v2048)
  t190 = extract<31:24>(v2048)
  t191 = extract<23:16>(v2048)
  t192 = extract<15:8>(v2048)
  t193 = extract<63:56>(v2050)
  t194 = extract<55:48>(v2050)
  t195 = extract<47:40>(v2050)
  t196 = extract<39:32>(v2050)
  t197 = extract<31:24>(v2050)
  t198 = extract<23:16>(v2050)
  t199 = extract<15:8>(v2050)
  t200 = extract<63:56>(v2054)
  t201 = extract<55:48>(v2054)
  t202 = extract<47:40>(v2054)
  t203 = extract<39:32>(v2054)
  t204 = extract<31:24>(v2054)
  t205 = extract<23:16>(v2054)
  t206 = extract<15:8>(v2054)
  t207 = extract<63:56>(v2058)
  t208 = extract<55:48>(v2058)
  t209 = extract<47:40>(v2058)
  t210 = extract<39:32>(v2058)
  t211 = extract<31:24>(v2058)
  t212 = extract<23:16>(v2058)
  t213 = extract<15:8>(v2058)
  t214 = extract<63:56>(v2056)
  t215 = extract<55:48>(v2056)
  t216 = extract<47:40>(v2056)
  t217 = extract<39:32>(v2056)
  t218 = extract<31:24>(v2056)
  t219 = extract<23:16>(v2056)
  t220 = extract<15:8>(v2056)
  t221 = extract<63:56>(v2051)
  t222 = extract<55:48>(v2051)
  t223 = extract<47:40>(v2051)
  t224 = extract<39:32>(v2051)
  t225 = extract<31:24>(v2051)
  t226 = extract<23:16>(v2051)
  t227 = extract<15:8>(v2051)
  t228 = extract<63:56>(v2053)
  t229 = extract<55:48>(v2053)
  t230 = extract<47:40>(v2053)
  t231 = extract<39:32>(v2053)
  t232 = extract<31:24>(v2053)
  t233 = extract<23:16>(v2053)
  t234 = extract<15:8>(v2053)
  t235 = extract<63:56>(v2055)
  t236 = extract<55:48>(v2055)
  t237 = extract<47:40>(v2055)
  t238 = extract<39:32>(v2055)
  t239 = extract<31:24>(v2055)
  t240 = extract<23:16>(v2055)
  t241 = extract<15:8>(v2055)
  t242 = extract<63:56>(v2057)
  t243 = extract<55:48>(v2057)
  t244 = extract<47:40>(v2057)
  t245 = extract<39:32>(v2057)
  t246 = extract<31:24>(v2057)
  t247 = extract<23:16>(v2057)
  t248 = extract<15:8>(v2057)
  t249 = extract<63:56>(v2403)
  t250 = extract<55:48>(v2403)
  t251 = extract<47:40>(v2403)
  t252 = extract<39:32>(v2403)
  t253 = extract<31:24>(v2403)
  t254 = extract<23:16>(v2403)
  t255 = extract<15:8>(v2403)
  t256 = extract<63:56>(v2059)
  t257 = extract<55:48>(v2059)
  t258 = extract<47:40>(v2059)
  t259 = extract<39:32>(v2059)
  t260 = extract<31:24>(v2059)
  t261 = extract<23:16>(v2059)
  t262 = extract<15:8>(v2059)
  t263 = extract<63:56>(v2049)
  t264 = extract<55:48>(v2049)
  t265 = extract<47:40>(v2049)
  t266 = extract<39:32>(v2049)
  t267 = extract<31:24>(v2049)
  t268 = extract<23:16>(v2049)
  t269 = extract<15:8>(v2049)
  t270 = extract<63:56>(v2805)
  t271 = extract<55:48>(v2805)
  t272 = extract<47:40>(v2805)
  t273 = extract<39:32>(v2805)
  t274 = extract<31:24>(v2805)
  t275 = extract<23:16>(v2805)
  t276 = extract<15:8>(v2805)
  t277 = extract<63:56>(v2818)
  t278 = extract<55:48>(v2818)
  t279 = extract<47:40>(v2818)
  t280 = extract<39:32>(v2818)
  t281 = extract<31:24>(v2818)
  t282 = extract<23:16>(v2818)
  t283 = extract<15:8>(v2818)
  t284 = extract<63:56>(v2985)
  t285 = extract<55:48>(v2985)
  t286 = extract<47:40>(v2985)
  t287 = extract<39:32>(v2985)
  t288 = extract<31:24>(v2985)
  t289 = extract<23:16>(v2985)
  t290 = extract<15:8>(v2985)
  t291 = extract<63:56>(v3022)
  t292 = extract<55:48>(v3022)
  t293 = extract<47:40>(v3022)
  t294 = extract<39:32>(v3022)
  t295 = extract<31:24>(v3022)
  t296 = extract<23:16>(v3022)
  t297 = extract<15:8>(v3022)
  t298 = extract<63:56>(v3035)
  t299 = extract<55:48>(v3035)
  t300 = extract<47:40>(v3035)
  t301 = extract<39:32>(v3035)
  t302 = extract<31:24>(v3035)
  t303 = extract<23:16>(v3035)
  t304 = extract<15:8>(v3035)
  t305 = extract<63:56>(v3170)
  t306 = extract<55:48>(v3170)
  t307 = extract<47:40>(v3170)
  t308 = extract<39:32>(v3170)
  t309 = extract<31:24>(v3170)
  t310 = extract<23:16>(v3170)
  t311 = extract<15:8>(v3170)
  t312 = (extract<31:0>(v3676) & 0x1)
  t313 = extract<63:56>(v3794)
  t314 = extract<55:48>(v3794)
  t315 = extract<47:40>(v3794)
  t316 = extract<39:32>(v3794)
  t317 = extract<31:24>(v3794)
  t318 = extract<23:16>(v3794)
  t319 = extract<15:8>(v3794)
  t320 = (v4631 - v4638)
  t321 = (((v4567 == 1) ? 0x1 : 0x0) & 0x1)
  t322 = zext<?>(v4652)
  t323 = (extract<31:0>(v4650) & v4653)
  t324 = extract<63:56>(v4657)
  t325 = extract<55:48>(v4657)
  t326 = extract<47:40>(v4657)
  t327 = extract<39:32>(v4657)
  t328 = extract<31:24>(v4656)
  t329 = extract<23:16>(v4656)
  t330 = extract<15:8>(v4656)
  t331 = (0x1 & v2828)
  t332 = zext<?>(v4784)
  t333 = extract<63:56>(v4786)
  t334 = extract<55:48>(v4786)
  t335 = extract<47:40>(v4786)
  t336 = extract<39:32>(v4786)
  t337 = extract<31:24>(v4785)
  t338 = extract<23:16>(v4785)
  t339 = extract<15:8>(v4785)
  t340 = extract<63:56>(v4809)
  t341 = extract<55:48>(v4809)
  t342 = extract<47:40>(v4809)
  t343 = extract<39:32>(v4809)
  t344 = extract<31:24>(v4809)
  t345 = extract<23:16>(v4809)
  t346 = extract<15:8>(v4809)
  t347 = extract<63:56>(v5459)
  t348 = extract<55:48>(v5459)
  t349 = extract<47:40>(v5459)
  t350 = extract<39:32>(v5459)
  t351 = extract<31:24>(v5459)
  t352 = extract<23:16>(v5459)
  t353 = extract<15:8>(v5459)
  t354 = extract<63:56>(v5677)
  t355 = extract<55:48>(v5677)
  t356 = extract<47:40>(v5677)
  t357 = extract<39:32>(v5677)
  t358 = extract<31:24>(v5677)
  t359 = extract<23:16>(v5677)
  t360 = extract<15:8>(v5677)
  t361 = extract<63:56>(v5791)
  t362 = extract<55:48>(v5791)
  t363 = extract<47:40>(v5791)
  t364 = extract<39:32>(v5791)
  t365 = extract<31:24>(v5791)
  t366 = extract<23:16>(v5791)
  t367 = extract<15:8>(v5791)
  t368 = extract<63:56>(v5826)
  t369 = extract<55:48>(v5826)
  t370 = extract<47:40>(v5826)
  t371 = extract<39:32>(v5826)
  t372 = extract<31:24>(v5826)
  t373 = extract<23:16>(v5826)
  t374 = extract<15:8>(v5826)
  t375 = ((v4784 | 0xb6) | 0x1)
  t376 = zext<?>(v5890)
  t377 = (v5891 & 0x1)
  t378 = extract<63:56>(v6028)
  t379 = extract<55:48>(v6028)
  t380 = extract<47:40>(v6028)
  t381 = extract<39:32>(v6028)
  t382 = extract<31:24>(v6028)
  t383 = extract<23:16>(v6028)
  t384 = extract<15:8>(v6028)
  t385 = (~(extract<7:0>(v6060)) | 0x1)
  t386 = zext<?>(v6081)
  t387 = (v6082 & 0x1)
  t388 = extract<63:56>(v6155)
  t389 = extract<55:48>(v6155)
  t390 = extract<47:40>(v6155)
  t391 = extract<39:32>(v6155)
  t392 = extract<31:24>(v6155)
  t393 = extract<23:16>(v6155)
  t394 = extract<15:8>(v6155)
  t395 = extract<63:56>(v6248)
  t396 = extract<55:48>(v6248)
  t397 = extract<47:40>(v6248)
  t398 = extract<39:32>(v6248)
  t399 = extract<31:24>(v6248)
  t400 = extract<23:16>(v6248)
  t401 = extract<15:8>(v6248)
  t402 = extract<63:56>(v6361)
  t403 = extract<55:48>(v6361)
  t404 = extract<47:40>(v6361)
  t405 = extract<39:32>(v6361)
  t406 = extract<31:24>(v6361)
  t407 = extract<23:16>(v6361)
  t408 = extract<15:8>(v6361)
  t409 = extract<63:56>(v6430)
  t410 = extract<55:48>(v6430)
  t411 = extract<47:40>(v6430)
  t412 = extract<39:32>(v6430)
  t413 = extract<31:24>(v6430)
  t414 = extract<23:16>(v6430)
  t415 = extract<15:8>(v6430)
  t416 = extract<63:56>(v6553)
  t417 = extract<55:48>(v6553)
  t418 = extract<47:40>(v6553)
  t419 = extract<39:32>(v6553)
  t420 = extract<31:24>(v6553)
  t421 = extract<23:16>(v6553)
  t422 = extract<15:8>(v6553)
  t423 = extract<63:56>(v6561)
  t424 = extract<55:48>(v6561)
  t425 = extract<47:40>(v6561)
  t426 = extract<39:32>(v6561)
  t427 = extract<31:24>(v6561)
  t428 = extract<23:16>(v6561)
  t429 = extract<15:8>(v6561)
  t430 = extract<63:56>(v6593)
  t431 = extract<55:48>(v6593)
  t432 = extract<47:40>(v6593)
  t433 = extract<39:32>(v6593)
  t434 = extract<31:24>(v6593)
  t435 = extract<23:16>(v6593)
  t436 = extract<15:8>(v6593)
  t437 = extract<63:56>(v6591)
  t438 = extract<55:48>(v6591)
  t439 = extract<47:40>(v6591)
  t440 = extract<39:32>(v6591)
  t441 = extract<31:24>(v6591)
  t442 = extract<23:16>(v6591)
  t443 = extract<15:8>(v6591)
  t444 = extract<63:56>(v6675)
  t445 = extract<55:48>(v6675)
  t446 = extract<47:40>(v6675)
  t447 = extract<39:32>(v6675)
  t448 = extract<31:24>(v6675)
  t449 = extract<23:16>(v6675)
  t450 = extract<15:8>(v6675)
  t451 = extract<63:56>(v6712)
  t452 = extract<55:48>(v6712)
  t453 = extract<47:40>(v6712)
  t454 = extract<39:32>(v6712)
  t455 = extract<31:24>(v6712)
  t456 = extract<23:16>(v6712)
  t457 = extract<15:8>(v6712)
  t458 = extract<63:56>(v6725)
  t459 = extract<55:48>(v6725)
  t460 = extract<47:40>(v6725)
  t461 = extract<39:32>(v6725)
  t462 = extract<31:24>(v6725)
  t463 = extract<23:16>(v6725)
  t464 = extract<15:8>(v6725)
  t465 = (v6930 & v6915)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14296b7a8: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d63adf: mov rbp, rsp
    rbp = v2770;

    // 0x140d63ae9: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140d63af1: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x140d63afd: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140d63b09: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x140d63b11: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x140d63b51: mov r8, r14
    r8 = v2877;

    // 0x140d63b54: sub r8, rcx
    r8 = t1;

    // 0x140d63b57: mov rax, r8
    rax = v2881;

    // 0x140d63b5a: sub rax, rdi
    rax = t2;

    // 0x140d63b67: add r9, rax
    r9 = t3;

    // 0x140d63b6a: mov r15, qword ptr [r12 + 0x90]
    r15 = v2267;

    // 0x140d63b72: imul r9, rsi
    r9 = v2901;

    // 0x140d63b7a: add rdi, rcx
    rdi = t4;

    // 0x140d63b7d: add rdi, r9
    rdi = t5;

    // 0x140d63b80: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x140d63b95: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x140d63ba1: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x140d63bb0: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140d63bc3: mov rdx, qword ptr [r12 + 0x150]
    rdx = v2403;

    // 0x140d63bcf: mov r9, qword ptr [r12 + 0x170]
    r9 = v2049;

    // 0x140d63bdb: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140d63bfb: sub r8, rdi
    r8 = t6;

    // 0x140d63c08: add r9, r8
    r9 = t7;

    // 0x140d63c0b: imul r9, rsi
    r9 = v3075;

    // 0x140d63c0f: add rdi, rcx
    rdi = t8;

    // 0x140d63c12: add rdi, r9
    rdi = t9;

    // 0x140d63c5a: add rax, r8
    rax = t10;

    // 0x140d63c85: sub rcx, r14
    rcx = t11;

    // 0x140d63c88: add rcx, rdi
    rcx = t12;

    // 0x140d63c95: add rdi, rcx
    rdi = t13;

    // 0x140d63c98: imul rdi, r12
    rdi = v3235;

    // 0x140d63ca7: mov r8, r11
    r8 = v2972;

    // 0x140d63cc7: mov rbx, rsi
    rbx = v3247;

    // 0x140d63cca: xor rbx, r11
    rbx = v3278;

    // 0x140d63cd1: mov rcx, rbx
    rcx = v3289;

    // 0x140d63cd8: mov rdx, rbx
    rdx = v3289;

    // 0x140d63d00: mov rbx, rsi
    rbx = v3247;

    // 0x140d63d03: xor rbx, r11
    rbx = v3339;

    // 0x140d63d0a: mov rcx, rbx
    rcx = v3350;

    // 0x140d63d11: mov r9, rbx
    r9 = v3350;

    // 0x140d63d2f: mov rbx, rsi
    rbx = v3247;

    // 0x140d63d36: xor rbx, r11
    rbx = v3397;

    // 0x140d63d3d: mov rcx, rbx
    rcx = v3419;

    // 0x140d63d44: mov r13, rbx
    r13 = v3419;

    // 0x140d63d76: mov rbx, rdi
    rbx = v3249;

    // 0x140d63d86: or r11, rcx
    r11 = v3450;

    // 0x140d63d97: xor rsi, r11
    rsi = v3523;

    // 0x140d63d9e: mov rcx, rsi
    rcx = v3532;

    // 0x140d63da5: mov r13, rsi
    r13 = v3532;

    // 0x140d63dd1: mov r13, rax
    r13 = v3593;

    // 0x140d63dfe: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2942;

    // 0x140d63e20: mov r8, qword ptr [rbp - 0x60]
    r8 = v2818;

    // 0x140d63e24: and r8d, 1
    r8 = t14;

    // 0x140d63e28: imul r9, r8
    r9 = t15;

    // 0x140d63e2c: mov r11, rdi
    r11 = v3638;

    // 0x140d63e49: add r8, r9
    r8 = t16;

    // 0x140d63e4c: imul r14, r13
    r14 = v3320;

    // 0x140d63e53: imul r14, r12
    r14 = v3732;

    // 0x140d63e5b: mov r11, rdx
    r11 = v3692;

    // 0x140d63e62: imul rcx, r13
    rcx = v3621;

    // 0x140d63e6d: imul rcx, r12
    rcx = v3774;

    // 0x140d63e7b: mov rax, qword ptr [rbp - 0x78]
    rax = v3035;

    // 0x140d63e7f: imul rax, rdx
    rax = t17;

    // 0x140d63e83: add rax, qword ptr [rcx + r11]
    rax = v3790;

    // 0x140d63e8e: imul r8, qword ptr [rbp - 0x18]
    r8 = v3720;

    // 0x140d63e93: sub rbx, r8
    rbx = t18;

    // 0x140d63e96: add r8, r11
    r8 = t19;

    // 0x140d63ec0: imul r11, r13
    r11 = v3862;

    // 0x140d63ec4: add r11, rbx
    r11 = t20;

    // 0x140d63ee1: mov r14, r10
    r14 = v2833;

    // 0x140d63f09: imul rsi, r12
    rsi = v3912;

    // 0x140d63f1e: mov rax, r15
    rax = v2909;

    // 0x140d63f28: mov rcx, rax
    rcx = v3983;

    // 0x140d63f2f: mov rdi, rax
    rdi = v3983;

    // 0x140d63f36: shr rdi, cl
    rdi = v3998;

    // 0x140d63f46: mov r10, r15
    r10 = v2909;

    // 0x140d63f50: mov rcx, r10
    rcx = v4030;

    // 0x140d63f57: mov rsi, r10
    rsi = v4030;

    // 0x140d63f79: mov r9, r15
    r9 = v2909;

    // 0x140d63f83: mov rcx, r9
    rcx = v4092;

    // 0x140d63f8a: mov rbx, r9
    rbx = v4092;

    // 0x140d63fc2: mov r9, r15
    r9 = v2909;

    // 0x140d63fcc: mov rcx, r9
    rcx = v4169;

    // 0x140d63fd3: mov rbx, r9
    rbx = v4169;

    // 0x140d63ff4: imul r11, r12
    r11 = v3874;

    // 0x140d64012: mov rcx, r15
    rcx = v4254;

    // 0x140d64019: mov r9, r15
    r9 = v4254;

    // 0x140d64044: mov rbx, rax
    rbx = v4315;

    // 0x140d64058: mov r12, qword ptr [rbp - 0x40]
    r12 = v3022;

    // 0x140d6405c: mov rax, r12
    rax = v4337;

    // 0x140d6405f: xor rax, rsi
    rax = t21;

    // 0x140d64062: imul rax, rsi
    rax = t22;

    // 0x140d64066: mov rcx, rax
    rcx = v4348;

    // 0x140d64069: shr rcx, 0x3c
    rcx = t23;

    // 0x140d6406d: mov rdx, rax
    rdx = v4348;

    // 0x140d64070: shr rdx, 0x20
    rdx = t24;

    // 0x140d64074: shr rdx, cl
    rdx = t25;

    // 0x140d64077: xor rdx, rax
    rdx = t26;

    // 0x140d64084: mov r9, r12
    r9 = v4337;

    // 0x140d64087: xor r9, rax
    r9 = t27;

    // 0x140d6408a: imul r9, rax
    r9 = t28;

    // 0x140d6408e: mov rcx, r9
    rcx = v4395;

    // 0x140d64091: shr rcx, 0x3c
    rcx = t29;

    // 0x140d64095: mov rdi, r9
    rdi = v4395;

    // 0x140d64098: shr rdi, 0x20
    rdi = t30;

    // 0x140d6409c: shr rdi, cl
    rdi = t31;

    // 0x140d6409f: imul rdx, rsi
    rdx = t32;

    // 0x140d640a3: xor rdi, r9
    rdi = t33;

    // 0x140d640a6: imul rdi, rax
    rdi = t34;

    // 0x140d640aa: xor rdi, rdx
    rdi = t35;

    // 0x140d640b7: mov rsi, r12
    rsi = v4337;

    // 0x140d640ba: xor rsi, rax
    rsi = t36;

    // 0x140d640bd: imul rsi, rax
    rsi = t37;

    // 0x140d640c1: mov rcx, rsi
    rcx = v4457;

    // 0x140d640c4: shr rcx, 0x3c
    rcx = t38;

    // 0x140d640c8: mov r9, rsi
    r9 = v4457;

    // 0x140d640cb: shr r9, 0x20
    r9 = t39;

    // 0x140d640cf: shr r9, cl
    r9 = t40;

    // 0x140d640dc: xor rcx, rdi
    rcx = t41;

    // 0x140d640df: xor r9, rsi
    r9 = t42;

    // 0x140d640e2: imul r9, rax
    r9 = t43;

    // 0x140d640e6: xor r9, rdx
    r9 = t44;

    // 0x140d640f3: xor rax, r9
    rax = t45;

    // 0x140d640fd: mov r15, qword ptr [rbp - 0x18]
    r15 = v2875;

    // 0x140d64112: sub r9, r10
    r9 = v4548;

    // 0x140d64115: imul r9, rsi
    r9 = v4550;

    // 0x140d64119: or rax, rcx
    rax = t46;

    // 0x140d6411c: sete al
    rax = t47;

    // 0x140d64129: mov rdi, r12
    rdi = v4337;

    // 0x140d6412c: xor rdi, rsi
    rdi = t48;

    // 0x140d6412f: imul rdi, rsi
    rdi = t49;

    // 0x140d64133: mov rcx, rdi
    rcx = v4582;

    // 0x140d64136: shr rcx, 0x3c
    rcx = t50;

    // 0x140d6413a: mov rbx, rdi
    rbx = v4582;

    // 0x140d6413d: shr rbx, 0x20
    rbx = t51;

    // 0x140d64141: shr rbx, cl
    rbx = t52;

    // 0x140d64144: xor rbx, rdi
    rbx = t53;

    // 0x140d64147: imul rbx, rsi
    rbx = t54;

    // 0x140d6414b: and al, r15b
    rax = t55;

    // 0x140d6414e: mov r13, r15
    r13 = v4528;

    // 0x140d64151: xor rbx, rdx
    rbx = t56;

    // 0x140d64166: sete cl
    rcx = t57;

    // 0x140d64169: movzx eax, al
    rax = t58;

    // 0x140d6416c: and ecx, eax
    rcx = t59;

    // 0x140d6416e: mov rbx, rcx
    rbx = v4657;

    // 0x140d6417f: mov rsi, r12
    rsi = v4337;

    // 0x140d64182: xor rsi, rax
    rsi = t60;

    // 0x140d64185: imul rsi, rax
    rsi = t61;

    // 0x140d64189: mov rcx, rsi
    rcx = v4688;

    // 0x140d6418c: shr rcx, 0x3c
    rcx = t62;

    // 0x140d64190: mov r12, rsi
    r12 = v4688;

    // 0x140d64193: shr r12, 0x20
    r12 = t63;

    // 0x140d64197: shr r12, cl
    r12 = t64;

    // 0x140d6419a: xor r12, rsi
    r12 = t65;

    // 0x140d6419d: imul r12, rax
    r12 = t66;

    // 0x140d641a1: xor r12, rdx
    r12 = t67;

    // 0x140d641a4: add r9, r10
    r9 = v4558;

    // 0x140d641a7: mov rax, r12
    rax = v4728;

    // 0x140d641aa: sub rax, r9
    rax = t68;

    // 0x140d641b7: add r15, rax
    r15 = t69;

    // 0x140d641ba: imul r15, rbx
    r15 = t70;

    // 0x140d641be: add r15, r9
    r15 = t71;

    // 0x140d641c1: mov rax, r13
    rax = v4629;

    // 0x140d641c4: and al, byte ptr [rbp - 0x60]
    rax = t72;

    // 0x140d641c7: movzx eax, al
    rax = t73;

    // 0x140d641d8: sub rcx, r15
    rcx = t74;

    // 0x140d641db: imul rcx, rax
    rcx = t75;

    // 0x140d641df: mov rsi, rcx
    rsi = v4809;

    // 0x140d641f0: mov r10, qword ptr [rbp - 0x20]
    r10 = v2998;

    // 0x140d641f4: mov r9, r10
    r9 = v4828;

    // 0x140d641f7: xor r9, rdx
    r9 = v4826;

    // 0x140d641fe: mov rcx, r9
    rcx = v4839;

    // 0x140d64205: mov rax, r9
    rax = v4839;

    // 0x140d6420f: lea rcx, [r15 + rsi]
    rcx = t76;

    // 0x140d6421d: sub rsi, rcx
    rsi = t77;

    // 0x140d64231: mov rbx, r10
    rbx = v4828;

    // 0x140d64234: xor rbx, r9
    rbx = v4891;

    // 0x140d6423b: mov rcx, rbx
    rcx = v4902;

    // 0x140d64242: mov rdi, rbx
    rdi = v4902;

    // 0x140d64260: mov rbx, r10
    rbx = v4828;

    // 0x140d64263: xor rbx, r9
    rbx = v4949;

    // 0x140d6426a: mov rcx, rbx
    rcx = v4960;

    // 0x140d64271: mov r13, rbx
    r13 = v4960;

    // 0x140d642a2: mov r13, r14
    r13 = v3900;

    // 0x140d642ac: mov r14, qword ptr [rbp - 0x28]
    r14 = v3206;

    // 0x140d642bd: imul rsi, rdx
    rsi = v4872;

    // 0x140d642d1: mov r9, r10
    r9 = v4828;

    // 0x140d642d4: xor r9, rdx
    r9 = v5075;

    // 0x140d642db: mov rcx, r9
    rcx = v5086;

    // 0x140d642e2: mov rbx, r9
    rbx = v5086;

    // 0x140d642ec: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3953;

    // 0x140d64315: mov rbx, rcx
    rbx = v5172;

    // 0x140d64318: mov r11, qword ptr [rbp - 0x68]
    r11 = v4657;

    // 0x140d6431c: mov rax, r11
    rax = v5176;

    // 0x140d6431f: or rax, qword ptr [rbp - 0x10]
    rax = t78;

    // 0x140d64323: mov r8, r10
    r8 = v4828;

    // 0x140d64346: add r9, r10
    r9 = v4828;

    // 0x140d64357: add rax, rcx
    rax = v5201;

    // 0x140d6435a: mov r10, qword ptr [rbp - 0x18]
    r10 = v4786;

    // 0x140d64362: add r9, rax
    r9 = v5229;

    // 0x140d64365: sub rcx, rax
    rcx = v5201;

    // 0x140d64375: add rax, rcx
    rax = v5251;

    // 0x140d6437f: mov r13, qword ptr [rbp - 0xa0]
    r13 = v5049;

    // 0x140d6438a: add r9, rcx
    r9 = v5279;

    // 0x140d64391: add rcx, r8
    rcx = v5187;

    // 0x140d643a5: xor r8, r9
    r8 = v5321;

    // 0x140d643ac: mov rcx, r8
    rcx = v5330;

    // 0x140d643b3: mov rax, r8
    rax = v5330;

    // 0x140d643da: add rcx, r12
    rcx = t79;

    // 0x140d643dd: imul rcx, r11
    rcx = t80;

    // 0x140d643eb: sub r11, rcx
    r11 = t81;

    // 0x140d643ee: imul r11, r10
    r11 = t82;

    // 0x140d643f2: add r11, rcx
    r11 = t83;

    // 0x140d643ff: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v4315;

    // 0x140d6440a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2972;

    // 0x140d6440e: add r9, rcx
    r9 = v5441;

    // 0x140d64411: sub rcx, r11
    rcx = t84;

    // 0x140d64414: add rcx, rax
    rcx = t85;

    // 0x140d6441b: sub rax, r15
    rax = t86;

    // 0x140d6441e: mov r12, qword ptr [rbp - 0x40]
    r12 = v4809;

    // 0x140d64422: sub rax, r12
    rax = t87;

    // 0x140d64425: sub rax, rsi
    rax = t88;

    // 0x140d64432: add rdx, rax
    rdx = t89;

    // 0x140d64435: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3600;

    // 0x140d64446: mov r10, qword ptr [rbp - 0x58]
    r10 = v3247;

    // 0x140d6444a: xor r10, rax
    r10 = v5523;

    // 0x140d64451: mov rcx, r10
    rcx = v5534;

    // 0x140d64458: mov r8, r10
    r8 = v5534;

    // 0x140d6446d: mov r14, qword ptr [rbp - 0x20]
    r14 = v5361;

    // 0x140d64475: sub r8, r15
    r8 = t90;

    // 0x140d64478: sub r8, r12
    r8 = t91;

    // 0x140d6447b: sub r8, rsi
    r8 = t92;

    // 0x140d6447e: sub r8, rdx
    r8 = v5603;

    // 0x140d6448b: add rax, r8
    rax = t93;

    // 0x140d6448e: add r15, qword ptr [rbp - 0x80]
    r15 = t94;

    // 0x140d64492: add r15, r12
    r15 = t95;

    // 0x140d64495: add r15, rsi
    r15 = t96;

    // 0x140d64498: add r15, rdx
    r15 = v5645;

    // 0x140d644a5: add rsi, r15
    rsi = t97;

    // 0x140d644a8: imul rax, rbx
    rax = v5621;

    // 0x140d644ac: mov r12, rbx
    r12 = v5516;

    // 0x140d644af: add rsi, rax
    rsi = t98;

    // 0x140d644ce: add rcx, rax
    rcx = v5702;

    // 0x140d644d1: imul rcx, qword ptr [rbp - 0x10]
    rcx = v5704;

    // 0x140d644d6: mov r10, rcx
    r10 = v5712;

    // 0x140d644e7: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3900;

    // 0x140d64503: sub r15, r11
    r15 = t99;

    // 0x140d64506: mov r8, r13
    r8 = v5277;

    // 0x140d64509: imul r15, r13
    r15 = v5757;

    // 0x140d6451d: mov r10, qword ptr [rbp - 0x68]
    r10 = v4657;

    // 0x140d64521: imul rdx, r10
    rdx = t100;

    // 0x140d64529: sub rax, rdx
    rax = t101;

    // 0x140d64536: add rbx, rax
    rbx = t102;

    // 0x140d64539: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4786;

    // 0x140d6453d: imul rbx, rdx
    rbx = t103;

    // 0x140d64545: sub rax, rbx
    rax = t104;

    // 0x140d64552: add r13, rax
    r13 = t105;

    // 0x140d64555: imul r13, r8
    r13 = v5851;

    // 0x140d6455f: mov r8d, edx
    r8 = t73;

    // 0x140d64565: or r8b, dil
    r8 = t106;

    // 0x140d64568: or r8b, bl
    r8 = t107;

    // 0x140d6456b: movzx edi, r8b
    rdi = t108;

    // 0x140d6456f: and edi, 1
    rdi = t109;

    // 0x140d64578: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3744;

    // 0x140d6457f: or rdi, r10
    rdi = t110;

    // 0x140d64582: imul rdi, qword ptr [rbp - 0xc8]
    rdi = t111;

    // 0x140d6458a: add rdx, qword ptr [rbp - 0xd0]
    rdx = v3151;

    // 0x140d64591: sub rdx, rdi
    rdx = t112;

    // 0x140d64594: add rdi, qword ptr [rbp - 0xd8]
    rdi = t113;

    // 0x140d645a5: add rcx, rdi
    rcx = t114;

    // 0x140d645a8: sub rax, r13
    rax = t115;

    // 0x140d645b5: add r8, rax
    r8 = t116;

    // 0x140d645bc: sub rax, r8
    rax = v5971;

    // 0x140d645c9: add r10, rax
    r10 = t117;

    // 0x140d645cc: mov rdi, r12
    rdi = v5675;

    // 0x140d645cf: imul r10, r12
    r10 = v6003;

    // 0x140d645d3: or rdi, r14
    rdi = v6011;

    // 0x140d645d6: imul rdx, rdi
    rdx = v5945;

    // 0x140d645da: add rcx, rdx
    rcx = t118;

    // 0x140d645dd: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x140d645ed: mov rax, qword ptr [rbp - 0x60]
    rax = v2818;

    // 0x140d645f1: not al
    rax = t119;

    // 0x140d645f3: or al, bl
    rax = t120;

    // 0x140d64603: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v2805;

    // 0x140d6460a: imul rdx, rcx
    rdx = t121;

    // 0x140d6460e: movzx eax, al
    rax = t122;

    // 0x140d64611: and eax, 1
    rax = t123;

    // 0x140d64614: mov rbx, rax
    rbx = v6086;

    // 0x140d64617: imul rbx, rcx
    rbx = t124;

    // 0x140d64629: imul rsi, rbx
    rsi = t125;

    // 0x140d6462d: add rsi, rdx
    rsi = t126;

    // 0x140d64630: imul rcx, r14
    rcx = t127;

    // 0x140d64634: add rcx, qword ptr [rbp - 0x48]
    rcx = t128;

    // 0x140d64642: imul rbx, rdx
    rbx = t129;

    // 0x140d64650: add rdx, rcx
    rdx = t130;

    // 0x140d64653: add rdx, rbx
    rdx = t131;

    // 0x140d64656: imul rdx, rdi
    rdx = v6143;

    // 0x140d6465a: add rdx, rsi
    rdx = t132;

    // 0x140d6466c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3744;

    // 0x140d6468b: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v2985;

    // 0x140d64692: sub rcx, rsi
    rcx = t133;

    // 0x140d64695: add rcx, rdx
    rcx = v6228;

    // 0x140d64698: imul rcx, rdi
    rcx = v6236;

    // 0x140d6469c: add rcx, rsi
    rcx = t134;

    // 0x140d646a7: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5258;

    // 0x140d646ae: sub rdx, qword ptr [rbp - 0xa8]
    rdx = v6267;

    // 0x140d646c2: imul rcx, rdi
    rcx = v6279;

    // 0x140d646c6: add rcx, qword ptr [rbp - 0x38]
    rcx = v6287;

    // 0x140d646e0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3035;

    // 0x140d646e4: imul rdx, rsi
    rdx = t135;

    // 0x140d646e8: imul rax, rsi
    rax = t136;

    // 0x140d646f9: imul rsi, rax
    rsi = t137;

    // 0x140d646fd: add rsi, rdx
    rsi = t138;

    // 0x140d64700: imul rax, rcx
    rax = t139;

    // 0x140d64704: add rax, qword ptr [rbp - 0xc0]
    rax = t140;

    // 0x140d6470b: imul rax, rdi
    rax = v6349;

    // 0x140d6470f: add rax, rsi
    rax = t141;

    // 0x140d6471a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5459;

    // 0x140d6471e: sub rcx, r15
    rcx = t142;

    // 0x140d6472b: add rax, rcx
    rax = t143;

    // 0x140d64733: add r11, qword ptr [rbp - 0x80]
    r11 = t144;

    // 0x140d64737: add r11, r15
    r11 = t145;

    // 0x140d64744: add rcx, r11
    rcx = t146;

    // 0x140d64747: add rcx, rax
    rcx = v6422;

    // 0x140d64756: add r9, qword ptr [rbp - 0x28]
    r9 = t147;

    // 0x140d6475a: add r9, qword ptr [rbp - 0x58]
    r9 = t148;

    // 0x140d6475e: add r9, r13
    r9 = t149;

    // 0x140d64761: add r9, r8
    r9 = v6473;

    // 0x140d64764: add r9, r10
    r9 = t150;

    // 0x140d64771: add rax, r9
    rax = t151;

    // 0x140d64774: add rax, qword ptr [rbp - 0x50]
    rax = t152;

    // 0x140d6477f: pop rbp
    rbp = v2057;

    // 0x1403c2a7a: mov rsp, r12
    rsp = v6036;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6028;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6155;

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
    r9 = v6248;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v6291;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v6361;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v6547;

    // 0x14014ff7b: mov rax, rcx
    rax = v6541;

    // 0x14014ff88: mov r10, rsi
    r10 = v6675;

    // 0x14014ff8b: imul r10, r8
    r10 = t153;

    // 0x14014ff8f: mov rbx, r10
    rbx = v6683;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t154;

    // 0x14014ff96: mov rcx, r10
    rcx = v6683;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t155;

    // 0x14014ff9d: shr rbx, cl
    rbx = t156;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v6597;

    // 0x14014ffa3: xor rbx, r10
    rbx = t157;

    // 0x14014ffa6: imul rbx, r8
    rbx = t158;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t159;

    // 0x14014ffad: shl rax, 0x30
    rax = t160;

    // 0x14014ffb1: or rax, r9
    rax = t161;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t162;

    // 0x14014ffc9: neg rcx
    rcx = t163;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t164;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t165;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t166;

    // 0x14014fff8: imul rdx, rbx
    rdx = t167;

    // 0x140150003: sub r9, rdx
    r9 = t168;

    // 0x140150006: mov rdx, rax
    rdx = v6739;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v6802;

    // 0x140097d94: mov rax, rcx
    rax = v6779;

    // 0x140097da1: mov r10, rcx
    r10 = v6779;

    // 0x140097da4: imul r10, rdx
    r10 = t169;

    // 0x140097da8: mov rsi, r10
    rsi = v6860;

    // 0x140097dab: shr rsi, 0x20
    rsi = t170;

    // 0x140097daf: mov rcx, r10
    rcx = v6860;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t171;

    // 0x140097db6: shr rsi, cl
    rsi = t172;

    // 0x140097db9: xor rsi, r10
    rsi = t173;

    // 0x140097dbc: imul rsi, rdx
    rsi = t174;

    // 0x140097dc0: xor rsi, rax
    rsi = t175;

    // 0x140097dcd: imul rax, rsi
    rax = t176;

    // 0x140097ddb: xor rcx, rax
    rcx = t177;

    // 0x140097de8: imul rax, rsi
    rax = t178;

    // 0x140097df6: xor r11, rax
    r11 = t179;

    // 0x140097e03: imul rax, rsi
    rax = t180;

    // 0x140097e11: xor rsi, rax
    rsi = t181;

    // 0x140097e14: mov r10, rcx
    r10 = v6915;

    // 0x140097e1c: mov rax, r10
    rax = v6952;

    // 0x140097e1f: mul r9
    rax = t182;
    rdx = t183;

    // 0x140097e22: div r8
    rax = t184;
    rdx = t185;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t186;
    *(uint8_t*)0x7fff001fee4e = t187;
    *(uint8_t*)0x7fff001fee4d = t188;
    *(uint8_t*)0x7fff001fee4c = t189;
    *(uint8_t*)0x7fff001fee4b = t190;
    *(uint8_t*)0x7fff001fee4a = t191;
    *(uint8_t*)0x7fff001fee49 = t192;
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
    *(uint8_t*)0x7fff001fee77 = t193;
    *(uint8_t*)0x7fff001fee76 = t194;
    *(uint8_t*)0x7fff001fee75 = t195;
    *(uint8_t*)0x7fff001fee74 = t196;
    *(uint8_t*)0x7fff001fee73 = t197;
    *(uint8_t*)0x7fff001fee72 = t198;
    *(uint8_t*)0x7fff001fee71 = t199;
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
    *(uint8_t*)0x7fff001fee97 = t200;
    *(uint8_t*)0x7fff001fee96 = t201;
    *(uint8_t*)0x7fff001fee95 = t202;
    *(uint8_t*)0x7fff001fee94 = t203;
    *(uint8_t*)0x7fff001fee93 = t204;
    *(uint8_t*)0x7fff001fee92 = t205;
    *(uint8_t*)0x7fff001fee91 = t206;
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
    *(uint8_t*)0x7fff001feecf = t207;
    *(uint8_t*)0x7fff001feece = t208;
    *(uint8_t*)0x7fff001feecd = t209;
    *(uint8_t*)0x7fff001feecc = t210;
    *(uint8_t*)0x7fff001feecb = t211;
    *(uint8_t*)0x7fff001feeca = t212;
    *(uint8_t*)0x7fff001feec9 = t213;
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
    *(uint8_t*)0x7fff001fee27 = t214;
    *(uint8_t*)0x7fff001fee26 = t215;
    *(uint8_t*)0x7fff001fee25 = t216;
    *(uint8_t*)0x7fff001fee24 = t217;
    *(uint8_t*)0x7fff001fee23 = t218;
    *(uint8_t*)0x7fff001fee22 = t219;
    *(uint8_t*)0x7fff001fee21 = t220;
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
    *(uint8_t*)0x7fff001fef2f = t221;
    *(uint8_t*)0x7fff001fef2e = t222;
    *(uint8_t*)0x7fff001fef2d = t223;
    *(uint8_t*)0x7fff001fef2c = t224;
    *(uint8_t*)0x7fff001fef2b = t225;
    *(uint8_t*)0x7fff001fef2a = t226;
    *(uint8_t*)0x7fff001fef29 = t227;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t228;
    *(uint8_t*)0x7fff001fef3e = t229;
    *(uint8_t*)0x7fff001fef3d = t230;
    *(uint8_t*)0x7fff001fef3c = t231;
    *(uint8_t*)0x7fff001fef3b = t232;
    *(uint8_t*)0x7fff001fef3a = t233;
    *(uint8_t*)0x7fff001fef39 = t234;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t235;
    *(uint8_t*)0x7fff001fef46 = t236;
    *(uint8_t*)0x7fff001fef45 = t237;
    *(uint8_t*)0x7fff001fef44 = t238;
    *(uint8_t*)0x7fff001fef43 = t239;
    *(uint8_t*)0x7fff001fef42 = t240;
    *(uint8_t*)0x7fff001fef41 = t241;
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
    *(uint8_t*)0x7fff001fef67 = t242;
    *(uint8_t*)0x7fff001fef66 = t243;
    *(uint8_t*)0x7fff001fef65 = t244;
    *(uint8_t*)0x7fff001fef64 = t245;
    *(uint8_t*)0x7fff001fef63 = t246;
    *(uint8_t*)0x7fff001fef62 = t247;
    *(uint8_t*)0x7fff001fef61 = t248;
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
    *(uint8_t*)0x7fff001fef97 = t249;
    *(uint8_t*)0x7fff001fef96 = t250;
    *(uint8_t*)0x7fff001fef95 = t251;
    *(uint8_t*)0x7fff001fef94 = t252;
    *(uint8_t*)0x7fff001fef93 = t253;
    *(uint8_t*)0x7fff001fef92 = t254;
    *(uint8_t*)0x7fff001fef91 = t255;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t256;
    *(uint8_t*)0x7fff001fef9e = t257;
    *(uint8_t*)0x7fff001fef9d = t258;
    *(uint8_t*)0x7fff001fef9c = t259;
    *(uint8_t*)0x7fff001fef9b = t260;
    *(uint8_t*)0x7fff001fef9a = t261;
    *(uint8_t*)0x7fff001fef99 = t262;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t263;
    *(uint8_t*)0x7fff001fefb6 = t264;
    *(uint8_t*)0x7fff001fefb5 = t265;
    *(uint8_t*)0x7fff001fefb4 = t266;
    *(uint8_t*)0x7fff001fefb3 = t267;
    *(uint8_t*)0x7fff001fefb2 = t268;
    *(uint8_t*)0x7fff001fefb1 = t269;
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

    // 0x1403e652e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14296b7b9: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14296b7ca: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140d63ade: push rbp
    *(uint8_t*)0x7fff001fee37 = t242;
    *(uint8_t*)0x7fff001fee36 = t243;
    *(uint8_t*)0x7fff001fee35 = t244;
    *(uint8_t*)0x7fff001fee34 = t245;
    *(uint8_t*)0x7fff001fee33 = t246;
    *(uint8_t*)0x7fff001fee32 = t247;
    *(uint8_t*)0x7fff001fee31 = t248;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d63aed: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x63;
    *(uint8_t*)0x7fff001fedb6 = 0xfc;
    *(uint8_t*)0x7fff001fedb5 = 0xdd;
    *(uint8_t*)0x7fff001fedb4 = 0xc3;
    *(uint8_t*)0x7fff001fedb3 = 0xc3;
    *(uint8_t*)0x7fff001fedb2 = 0xec;
    *(uint8_t*)0x7fff001fedb1 = 0x54;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x140d63af6: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t270;
    *(uint8_t*)0x7fff001fed46 = t271;
    *(uint8_t*)0x7fff001fed45 = t272;
    *(uint8_t*)0x7fff001fed44 = t273;
    *(uint8_t*)0x7fff001fed43 = t274;
    *(uint8_t*)0x7fff001fed42 = t275;
    *(uint8_t*)0x7fff001fed41 = t276;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x140d63b05: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t277;
    *(uint8_t*)0x7fff001fedd6 = t278;
    *(uint8_t*)0x7fff001fedd5 = t279;
    *(uint8_t*)0x7fff001fedd4 = t280;
    *(uint8_t*)0x7fff001fedd3 = t281;
    *(uint8_t*)0x7fff001fedd2 = t282;
    *(uint8_t*)0x7fff001fedd1 = t283;
    *(uint64_t*)0x7fff001fedd0 = v2818;

    // 0x140d63b30: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8415dbff986924b7;

    // 0x140d63b33: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140d63b43: cmp r10, rax
    *(bytes<0>*)<sym> = 0x8415dbff986924b8;

    // 0x140d63b76: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2875;

    // 0x140d63b88: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2942;

    // 0x140d63b9d: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v2972;

    // 0x140d63ba9: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t284;
    *(uint8_t*)0x7fff001fed4e = t285;
    *(uint8_t*)0x7fff001fed4d = t286;
    *(uint8_t*)0x7fff001fed4c = t287;
    *(uint8_t*)0x7fff001fed4b = t288;
    *(uint8_t*)0x7fff001fed4a = t289;
    *(uint8_t*)0x7fff001fed49 = t290;
    *(uint64_t*)0x7fff001fed48 = v2985;

    // 0x140d63bb8: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2998;

    // 0x140d63bbc: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x140d63bcb: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t291;
    *(uint8_t*)0x7fff001fedf6 = t292;
    *(uint8_t*)0x7fff001fedf5 = t293;
    *(uint8_t*)0x7fff001fedf4 = t294;
    *(uint8_t*)0x7fff001fedf3 = t295;
    *(uint8_t*)0x7fff001fedf2 = t296;
    *(uint8_t*)0x7fff001fedf1 = t297;
    *(uint64_t*)0x7fff001fedf0 = v3022;

    // 0x140d63bd7: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t298;
    *(uint8_t*)0x7fff001fedbe = t299;
    *(uint8_t*)0x7fff001fedbd = t300;
    *(uint8_t*)0x7fff001fedbc = t301;
    *(uint8_t*)0x7fff001fedbb = t302;
    *(uint8_t*)0x7fff001fedba = t303;
    *(uint8_t*)0x7fff001fedb9 = t304;
    *(uint64_t*)0x7fff001fedb8 = v3035;

    // 0x140d63c2e: mov dword ptr [r8 + rdi], ebx
    *(uint8_t*)0x7fff001feda3 = 0xcb;
    *(uint8_t*)0x7fff001feda2 = 0xe2;
    *(uint8_t*)0x7fff001feda1 = 0x2f;
    *(uint8_t*)0x7fff001feda0 = 0x73;
    *(uint32_t*)0x7fff001feda0 = 0xcbe22f73;

    // 0x140d63c3f: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x43;
    *(uint8_t*)0x7fff001fed5e = 0x2b;
    *(uint8_t*)0x7fff001fed5d = 0x53;
    *(uint8_t*)0x7fff001fed5c = 0x28;
    *(uint8_t*)0x7fff001fed5b = 0x85;
    *(uint8_t*)0x7fff001fed5a = 0x97;
    *(uint8_t*)0x7fff001fed59 = 0xe4;
    *(uint64_t*)0x7fff001fed58 = v3131;

    // 0x140d63c53: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xb4;
    *(uint8_t*)0x7fff001fed66 = 0xa8;
    *(uint8_t*)0x7fff001fed65 = 0x63;
    *(uint8_t*)0x7fff001fed64 = 0x53;
    *(uint8_t*)0x7fff001fed63 = 0x63;
    *(uint8_t*)0x7fff001fed62 = 0x70;
    *(uint8_t*)0x7fff001fed61 = 0xb0;
    *(uint64_t*)0x7fff001fed60 = v3151;

    // 0x140d63c5d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t305;
    *(uint8_t*)0x7fff001fed6e = t306;
    *(uint8_t*)0x7fff001fed6d = t307;
    *(uint8_t*)0x7fff001fed6c = t308;
    *(uint8_t*)0x7fff001fed6b = t309;
    *(uint8_t*)0x7fff001fed6a = t310;
    *(uint8_t*)0x7fff001fed69 = t311;
    *(uint64_t*)0x7fff001fed68 = v3170;

    // 0x140d63c71: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x3b18d4720a9bbede;

    // 0x140d63d32: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3247;

    // 0x140d63d65: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3335;

    // 0x140d63dc3: cmp r13, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d63e24: and r8d, 1
    *(bytes<0>*)<sym> = t312;

    // 0x140d63e5e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3744;

    // 0x140d63e66: mov qword ptr [rbp - 0x48], r13
    *(uint64_t*)0x7fff001fede8 = v3600;

    // 0x140d63e87: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t313;
    *(uint8_t*)0x7fff001fed76 = t314;
    *(uint8_t*)0x7fff001fed75 = t315;
    *(uint8_t*)0x7fff001fed74 = t316;
    *(uint8_t*)0x7fff001fed73 = t317;
    *(uint8_t*)0x7fff001fed72 = t318;
    *(uint8_t*)0x7fff001fed71 = t319;
    *(uint64_t*)0x7fff001fed70 = v3794;

    // 0x140d63f05: mov qword ptr [rbp - 0x28], r12
    *(uint64_t*)0x7fff001fee08 = v3206;

    // 0x140d63f10: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3953;

    // 0x140d64037: cmp r9, rax
    *(bytes<0>*)<sym> = 0x2f5a06e2eb56e4d8;

    // 0x140d64047: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v4315;

    // 0x140d64104: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4530;

    // 0x140d6415e: cmp rbx, rcx
    *(bytes<0>*)<sym> = t320;

    // 0x140d64169: movzx eax, al
    *(bytes<0>*)<sym> = t321;
    *(bytes<0>*)<sym> = t322;

    // 0x140d6416c: and ecx, eax
    *(bytes<0>*)<sym> = t323;

    // 0x140d64171: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t324;
    *(uint8_t*)0x7fff001fedce = t325;
    *(uint8_t*)0x7fff001fedcd = t326;
    *(uint8_t*)0x7fff001fedcc = t327;
    *(uint8_t*)0x7fff001fedcb = t328;
    *(uint8_t*)0x7fff001fedca = t329;
    *(uint8_t*)0x7fff001fedc9 = t330;
    *(uint64_t*)0x7fff001fedc8 = v4657;

    // 0x140d641c7: movzx eax, al
    *(bytes<0>*)<sym> = t331;
    *(bytes<0>*)<sym> = t332;

    // 0x140d641ca: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t333;
    *(uint8_t*)0x7fff001fee1e = t334;
    *(uint8_t*)0x7fff001fee1d = t335;
    *(uint8_t*)0x7fff001fee1c = t336;
    *(uint8_t*)0x7fff001fee1b = t337;
    *(uint8_t*)0x7fff001fee1a = t338;
    *(uint8_t*)0x7fff001fee19 = t339;
    *(uint64_t*)0x7fff001fee18 = v4786;

    // 0x140d641e2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t340;
    *(uint8_t*)0x7fff001fedf6 = t341;
    *(uint8_t*)0x7fff001fedf5 = t342;
    *(uint8_t*)0x7fff001fedf4 = t343;
    *(uint8_t*)0x7fff001fedf3 = t344;
    *(uint8_t*)0x7fff001fedf2 = t345;
    *(uint8_t*)0x7fff001fedf1 = t346;
    *(uint64_t*)0x7fff001fedf0 = v4809;

    // 0x140d642a5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0xf0;
    *(uint8_t*)0x7fff001fed9e = 0x54;
    *(uint8_t*)0x7fff001fed9d = 0x25;
    *(uint8_t*)0x7fff001fed9c = 0x9c;
    *(uint8_t*)0x7fff001fed9b = 0x65;
    *(uint8_t*)0x7fff001fed9a = 0x4e;
    *(uint8_t*)0x7fff001fed99 = 0xb2;
    *(uint64_t*)0x7fff001fed98 = v3900;

    // 0x140d642b6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v5049;

    // 0x140d642f0: mov qword ptr [r11 + r8], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v5115;

    // 0x140d6430f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbe2a359c40c52957;

    // 0x140d64378: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0xa7;
    *(uint8_t*)0x7fff001fed86 = 0x5e;
    *(uint8_t*)0x7fff001fed85 = 0x60;
    *(uint8_t*)0x7fff001fed84 = 0x70;
    *(uint8_t*)0x7fff001fed83 = 0x43;
    *(uint8_t*)0x7fff001fed82 = 0x54;
    *(uint8_t*)0x7fff001fed81 = 0xa5;
    *(uint64_t*)0x7fff001fed80 = v5258;

    // 0x140d6438d: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5283;

    // 0x140d64394: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v5302;

    // 0x140d643c2: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5361;

    // 0x140d64417: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t347;
    *(uint8_t*)0x7fff001fee06 = t348;
    *(uint8_t*)0x7fff001fee05 = t349;
    *(uint8_t*)0x7fff001fee04 = t350;
    *(uint8_t*)0x7fff001fee03 = t351;
    *(uint8_t*)0x7fff001fee02 = t352;
    *(uint8_t*)0x7fff001fee01 = t353;
    *(uint64_t*)0x7fff001fee00 = v5459;

    // 0x140d644b2: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t354;
    *(uint8_t*)0x7fff001fede6 = t355;
    *(uint8_t*)0x7fff001fede5 = t356;
    *(uint8_t*)0x7fff001fede4 = t357;
    *(uint8_t*)0x7fff001fede3 = t358;
    *(uint8_t*)0x7fff001fede2 = t359;
    *(uint8_t*)0x7fff001fede1 = t360;
    *(uint64_t*)0x7fff001fede0 = v5677;

    // 0x140d644d9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0xa0;
    *(uint8_t*)0x7fff001fee26 = 0x35;
    *(uint8_t*)0x7fff001fee25 = 0x9;
    *(uint8_t*)0x7fff001fee24 = 0x5b;
    *(uint8_t*)0x7fff001fee23 = 0xa6;
    *(uint8_t*)0x7fff001fee22 = 0xd7;
    *(uint8_t*)0x7fff001fee21 = 0x29;
    *(uint64_t*)0x7fff001fee20 = v5712;

    // 0x140d644f1: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xc7;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x54;
    *(uint8_t*)0x7fff001fedec = 0x16;
    *(uint8_t*)0x7fff001fedeb = 0x3e;
    *(uint8_t*)0x7fff001fedea = 0x66;
    *(uint8_t*)0x7fff001fede9 = 0x15;
    *(uint64_t*)0x7fff001fede8 = v5733;

    // 0x140d64525: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t361;
    *(uint8_t*)0x7fff001fee0e = t362;
    *(uint8_t*)0x7fff001fee0d = t363;
    *(uint8_t*)0x7fff001fee0c = t364;
    *(uint8_t*)0x7fff001fee0b = t365;
    *(uint8_t*)0x7fff001fee0a = t366;
    *(uint8_t*)0x7fff001fee09 = t367;
    *(uint64_t*)0x7fff001fee08 = v5791;

    // 0x140d64541: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = t368;
    *(uint8_t*)0x7fff001fedde = t369;
    *(uint8_t*)0x7fff001feddd = t370;
    *(uint8_t*)0x7fff001feddc = t371;
    *(uint8_t*)0x7fff001feddb = t372;
    *(uint8_t*)0x7fff001fedda = t373;
    *(uint8_t*)0x7fff001fedd9 = t374;
    *(uint64_t*)0x7fff001fedd8 = v5826;

    // 0x140d6456b: movzx edi, r8b
    *(bytes<0>*)<sym> = t375;
    *(bytes<0>*)<sym> = t376;

    // 0x140d6456f: and edi, 1
    *(bytes<0>*)<sym> = t377;

    // 0x140d645e4: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t354;
    *(uint8_t*)0x7fff001fee46 = t355;
    *(uint8_t*)0x7fff001fee45 = t356;
    *(uint8_t*)0x7fff001fee44 = t357;
    *(uint8_t*)0x7fff001fee43 = t358;
    *(uint8_t*)0x7fff001fee42 = t359;
    *(uint8_t*)0x7fff001fee41 = t360;
    *(uint64_t*)0x7fff001fee40 = v5677;

    // 0x140d645e8: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t378;
    *(uint8_t*)0x7fff001fee4e = t379;
    *(uint8_t*)0x7fff001fee4d = t380;
    *(uint8_t*)0x7fff001fee4c = t381;
    *(uint8_t*)0x7fff001fee4b = t382;
    *(uint8_t*)0x7fff001fee4a = t383;
    *(uint8_t*)0x7fff001fee49 = t384;
    *(uint64_t*)0x7fff001fee48 = v6028;

    // 0x140d6460e: movzx eax, al
    *(bytes<0>*)<sym> = t385;
    *(bytes<0>*)<sym> = t386;

    // 0x140d64611: and eax, 1
    *(bytes<0>*)<sym> = t387;

    // 0x140d6465d: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t388;
    *(uint8_t*)0x7fff001fee76 = t389;
    *(uint8_t*)0x7fff001fee75 = t390;
    *(uint8_t*)0x7fff001fee74 = t391;
    *(uint8_t*)0x7fff001fee73 = t392;
    *(uint8_t*)0x7fff001fee72 = t393;
    *(uint8_t*)0x7fff001fee71 = t394;
    *(uint64_t*)0x7fff001fee70 = v6155;

    // 0x140d6469f: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t395;
    *(uint8_t*)0x7fff001fef2e = t396;
    *(uint8_t*)0x7fff001fef2d = t397;
    *(uint8_t*)0x7fff001fef2c = t398;
    *(uint8_t*)0x7fff001fef2b = t399;
    *(uint8_t*)0x7fff001fef2a = t400;
    *(uint8_t*)0x7fff001fef29 = t401;
    *(uint64_t*)0x7fff001fef28 = v6248;

    // 0x140d646ca: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v6291;

    // 0x140d64712: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t402;
    *(uint8_t*)0x7fff001fefb6 = t403;
    *(uint8_t*)0x7fff001fefb5 = t404;
    *(uint8_t*)0x7fff001fefb4 = t405;
    *(uint8_t*)0x7fff001fefb3 = t406;
    *(uint8_t*)0x7fff001fefb2 = t407;
    *(uint8_t*)0x7fff001fefb1 = t408;
    *(uint64_t*)0x7fff001fefb0 = v6361;

    // 0x140d6474a: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t409;
    *(uint8_t*)0x7fff001fefde = t410;
    *(uint8_t*)0x7fff001fefdd = t411;
    *(uint8_t*)0x7fff001fefdc = t412;
    *(uint8_t*)0x7fff001fefdb = t413;
    *(uint8_t*)0x7fff001fefda = t414;
    *(uint8_t*)0x7fff001fefd9 = t415;
    *(uint64_t*)0x7fff001fefd8 = v6430;

    // 0x1403c2a7d: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3c;
    *(uint8_t*)0x7fff001fee39 = 0x2a;
    *(uint64_t*)0x7fff001fee38 = 0x1403c2a82;

    // 0x1403c2a8a: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3c;
    *(uint8_t*)0x7fff001feff9 = 0x2a;
    *(uint64_t*)0x7fff001feff8 = 0x1403c2a8e;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t416;
    *(uint8_t*)0x7fff001feff6 = t417;
    *(uint8_t*)0x7fff001feff5 = t418;
    *(uint8_t*)0x7fff001feff4 = t419;
    *(uint8_t*)0x7fff001feff3 = t420;
    *(uint8_t*)0x7fff001feff2 = t421;
    *(uint8_t*)0x7fff001feff1 = t422;
    *(uint64_t*)0x7fff001feff0 = v6553;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t423;
    *(uint8_t*)0x7fff001fefee = t424;
    *(uint8_t*)0x7fff001fefed = t425;
    *(uint8_t*)0x7fff001fefec = t426;
    *(uint8_t*)0x7fff001fefeb = t427;
    *(uint8_t*)0x7fff001fefea = t428;
    *(uint8_t*)0x7fff001fefe9 = t429;
    *(uint64_t*)0x7fff001fefe8 = v6561;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t430;
    *(uint8_t*)0x7fff001fefe6 = t431;
    *(uint8_t*)0x7fff001fefe5 = t432;
    *(uint8_t*)0x7fff001fefe4 = t433;
    *(uint8_t*)0x7fff001fefe3 = t434;
    *(uint8_t*)0x7fff001fefe2 = t435;
    *(uint8_t*)0x7fff001fefe1 = t436;
    *(uint64_t*)0x7fff001fefe0 = v6593;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t437;
    *(uint8_t*)0x7fff001fefde = t438;
    *(uint8_t*)0x7fff001fefdd = t439;
    *(uint8_t*)0x7fff001fefdc = t440;
    *(uint8_t*)0x7fff001fefdb = t441;
    *(uint8_t*)0x7fff001fefda = t442;
    *(uint8_t*)0x7fff001fefd9 = t443;
    *(uint64_t*)0x7fff001fefd8 = v6591;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t444;
    *(uint8_t*)0x7fff001fefa6 = t445;
    *(uint8_t*)0x7fff001fefa5 = t446;
    *(uint8_t*)0x7fff001fefa4 = t447;
    *(uint8_t*)0x7fff001fefa3 = t448;
    *(uint8_t*)0x7fff001fefa2 = t449;
    *(uint8_t*)0x7fff001fefa1 = t450;
    *(uint64_t*)0x7fff001fefa0 = v6675;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t451;
    *(uint8_t*)0x7fff001fef9e = t452;
    *(uint8_t*)0x7fff001fef9d = t453;
    *(uint8_t*)0x7fff001fef9c = t454;
    *(uint8_t*)0x7fff001fef9b = t455;
    *(uint8_t*)0x7fff001fef9a = t456;
    *(uint8_t*)0x7fff001fef99 = t457;
    *(uint64_t*)0x7fff001fef98 = v6712;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t458;
    *(uint8_t*)0x7fff001fef96 = t459;
    *(uint8_t*)0x7fff001fef95 = t460;
    *(uint8_t*)0x7fff001fef94 = t461;
    *(uint8_t*)0x7fff001fef93 = t462;
    *(uint8_t*)0x7fff001fef92 = t463;
    *(uint8_t*)0x7fff001fef91 = t464;
    *(uint64_t*)0x7fff001fef90 = v6725;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t465;
```
