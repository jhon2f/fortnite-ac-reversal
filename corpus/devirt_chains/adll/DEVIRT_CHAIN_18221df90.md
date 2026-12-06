# Devirtualized pseudocode — chain adll_18221df90

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18221df90` |
| seed | `0x65a9e581db95e5d6` |
| insns_emulated | `978` |
| expected_insns | `887` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x18005c69d)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x18005c69d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 873 |
| raw mem_writes | 1104 |
| stmts after lifting | 1977 |
| constant-only writes before fold | 1127 |
| constant-only writes after fold  | 1127 |
| byte-stores coalesced | 104 |
| stmts killed by DCE | 527 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x8b49c41cd1dd4635
   rdx = 0x25022e8c5d3f260
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefe0
   rip = 0x18005c69d
```

## CSE common sub-expressions

```
    t1 = (v2896 - v2894)
    t2 = (v3393 - v2805)
    t3 = (v3537 + v2923)
    t4 = (v3544 - v3528)
    t5 = (v3573 + v3552)
    t6 = (v3673 + v3681)
    t7 = (v3829 + v2923)
    t8 = (v3864 - v3857)
    t9 = (v3874 + v3866)
   t10 = (v3901 - v3895)
   t11 = (v3917 + v3909)
   t12 = (v3895 + v3857)
   t13 = (v3935 + v3927)
   t14 = (v3993 - v3995)
   t15 = (v3997 - v3959)
   t16 = (v4026 - v4022)
   t17 = (v4042 + v4034)
   t18 = (v3959 + v3995)
   t19 = (v4052 + v4022)
   t20 = (v4182 ^ v4178)
   t21 = (v4184 * v4178)
   t22 = (v4195 >> 0x3c)
   t23 = (v4204 >> 0x20)
   t24 = (v4206 >> (zext<64>(extract<7:0>(v4197)) & 0x3f))
   t25 = (v4213 ^ v4191)
   t26 = (v4230 * v4178)
   t27 = (v4243 ^ v4241)
   t28 = (v4245 * v4241)
   t29 = (v4256 >> 0x3c)
   t30 = (v4265 >> 0x20)
   t31 = (v4267 >> (zext<64>(extract<7:0>(v4258)) & 0x3f))
   t32 = (v4274 ^ v4252)
   t33 = (v4281 * v4241)
   t34 = (v4237 ^ v4288)
   t35 = (v4299 + v4292)
   t36 = (v4311 ^ v4309)
   t37 = (v4313 * v4309)
   t38 = (v4324 >> 0x3c)
   t39 = (v4333 >> 0x20)
   t40 = (v4335 >> (zext<64>(extract<7:0>(v4326)) & 0x3f))
   t41 = (v4342 ^ v4320)
   t42 = (v4349 * v4309)
   t43 = (v4356 ^ v4288)
   t44 = (v4382 ^ v4375)
   t45 = concat(0x0, ((v4396 == 0) ? 0x1 : 0x0))
   t46 = (v4409 ^ v4407)
   t47 = (v4411 * v4407)
   t48 = (v4422 >> 0x3c)
   t49 = (v4431 >> 0x20)
   t50 = (v4433 >> (zext<64>(extract<7:0>(v4424)) & 0x3f))
   t51 = (v4440 ^ v4418)
   t52 = (v4462 * v4407)
   t53 = (v4469 ^ v4288)
   t54 = (v4480 ^ v4473)
   t55 = concat(0x0, ((v4494 == 0) ? 0x1 : 0x0))
   t56 = (v4489 | v4391)
   t57 = concat(0x0, ((v4517 == 1) ? 0x1 : 0x0))
   t58 = (v4180 ^ v4521)
   t59 = (v4523 * v4521)
   t60 = (v4534 >> 0x3c)
   t61 = (v4543 >> 0x20)
   t62 = (v4545 >> (zext<64>(extract<7:0>(v4536)) & 0x3f))
   t63 = (v4552 ^ v4530)
   t64 = (v4572 * v4521)
   t65 = (v4579 ^ v4288)
   t66 = concat(0x0, ((v4605 == 0) ? 0x1 : 0x0))
   t67 = concat(0x0, ((v4605 == 1) ? 0x1 : 0x0))
   t68 = zext<?>(v4641)
   t69 = (v4301 * v4649)
   t70 = (v4899 - v4871)
   t71 = (v4909 + v4871)
   t72 = (v5133 - v5125)
   t73 = (v5143 + v5135)
   t74 = (v5400 - v5199)
   t75 = (v5618 - v5199)
   t76 = (v5636 + v5628)
   t77 = (v5650 ^ v5646)
   t78 = (v5652 * v5646)
   t79 = (v5663 >> 0x3c)
   t80 = (v5672 >> 0x20)
   t81 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
   t82 = (v5690 ^ v5688)
   t83 = (v5692 * v5688)
   t84 = (v5703 >> 0x3c)
   t85 = (v5712 >> 0x20)
   t86 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t87 = (v5681 ^ v5659)
   t88 = (v5728 * v5646)
   t89 = (v5721 ^ v5699)
   t90 = (v5739 * v5688)
   t91 = (v5746 ^ v5735)
   t92 = (v5757 ^ v5750)
   t93 = (v5768 ^ v5766)
   t94 = (v5770 * v5766)
   t95 = (v5781 >> 0x3c)
   t96 = (v5790 >> 0x20)
   t97 = (v5792 >> (zext<64>(extract<7:0>(v5783)) & 0x3f))
   t98 = (v5799 ^ v5777)
   t99 = (v5806 * v5766)
  t100 = (v5813 ^ v5735)
  t101 = (v5824 ^ v5817)
  t102 = (v5858 - v5850)
  t103 = (v5826 | v5759)
  t104 = concat(0x0, ((v5890 == 1) ? 0x1 : 0x0))
  t105 = (v5903 ^ v5901)
  t106 = (v5905 * v5901)
  t107 = (v5916 >> 0x3c)
  t108 = (v5925 >> 0x20)
  t109 = (v5927 >> (zext<64>(extract<7:0>(v5918)) & 0x3f))
  t110 = (v5934 ^ v5912)
  t111 = (v5941 * v5901)
  t112 = (v5948 ^ v5735)
  t113 = concat(0x0, ((v5967 == 1) ? 0x1 : 0x0))
  t114 = (v5648 ^ v5984)
  t115 = (v5986 * v5984)
  t116 = (v5997 >> 0x3c)
  t117 = (v6006 >> 0x20)
  t118 = (v6008 >> (zext<64>(extract<7:0>(v5999)) & 0x3f))
  t119 = (v6015 ^ v5993)
  t120 = (v6022 * v5984)
  t121 = (v6029 ^ v5735)
  t122 = (v6033 - v5199)
  t123 = (v6072 + v6064)
  t124 = (v5850 + v2792)
  t125 = (v6098 + v6090)
  t126 = (v6155 - v6153)
  t127 = zext<?>(v6181)
  t128 = zext<?>(v6184)
  t129 = zext<?>(v6192)
  t130 = zext<?>(v6195)
  t131 = zext<?>(v6203)
  t132 = zext<?>(v6247)
  t133 = zext<?>(v6266)
  t134 = (v6274 * v6157)
  t135 = (v6281 + v6153)
  t136 = zext<?>(v6353)
  t137 = (v6370 * v6341)
  t138 = (v6378 - v6372)
  t139 = (v6341 - v6372)
  t140 = (v6485 - v6487)
  t141 = (v6489 + v6497)
  t142 = (v6507 * v6499)
  t143 = (v6513 - v6509)
  t144 = (v6523 + v6509)
  t145 = (v6487 + v6527)
  t146 = -(v6535)
  t147 = (v6499 - v6527)
  t148 = (v6569 + v6497)
  t149 = (v6527 + v3681)
  t150 = (v6682 - v6684)
  t151 = (v6363 * v6686)
  t152 = (v6698 - v6684)
  t153 = (v6684 + v6694)
  t154 = (v6700 - v6694)
  t155 = (v6686 - v6694)
  t156 = (v6829 * v6351)
  t157 = (v6837 * v6351)
  t158 = (v6831 * v6821)
  t159 = (v6847 - v6321)
  t160 = (v6849 - v6843)
  t161 = (v6867 + v6865)
  t162 = (v6821 - v6843)
  t163 = (v6904 - v6879)
  t164 = (v6843 + v6321)
  t165 = (v6924 + v6879)
  t166 = (v6940 + v6932)
  t167 = (v7032 + v6839)
  t168 = (v6839 - v7042)
  t169 = (v7054 + v7046)
  t170 = (v7076 + v7068)
  t171 = (v7098 + v7090)
  t172 = (v7120 + v7112)
  t173 = (v7142 + v7134)
  t174 = (v6833 + v3504)
  t175 = (v7156 + v7042)
  t176 = (v7212 + v7204)
  t177 = (v7214 + v6125)
  t178 = (v7374 * v7372)
  t179 = (v7380 >> 0x20)
  t180 = (v7389 >> 0x3c)
  t181 = (v7382 >> (zext<64>(extract<7:0>(v7391)) & 0x3f))
  t182 = (v7398 ^ v7376)
  t183 = (v7405 * v7372)
  t184 = (v7412 ^ v7264)
  t185 = (v7423 * v7416)
  t186 = (v7429 ^ v7425)
  t187 = (v7416 * v7446)
  t188 = (v7452 ^ v7448)
  t189 = (v7471 * v7370)
  t190 = extract<127:64>((zext<?>(v7471) * zext<?>(v7370)))
  t191 = extract<63:0>(bvudiv(concat(v7474, v7473), zext<?>(v7274)))
  t192 = extract<63:0>(bvurem(concat(v7474, v7473), zext<?>(v7274)))
  t193 = extract<63:56>(v2056)
  t194 = extract<55:48>(v2056)
  t195 = extract<47:40>(v2056)
  t196 = extract<39:32>(v2056)
  t197 = extract<31:24>(v2056)
  t198 = extract<23:16>(v2056)
  t199 = extract<15:8>(v2056)
  t200 = extract<63:56>(v2055)
  t201 = extract<55:48>(v2055)
  t202 = extract<47:40>(v2055)
  t203 = extract<39:32>(v2055)
  t204 = extract<31:24>(v2055)
  t205 = extract<23:16>(v2055)
  t206 = extract<15:8>(v2055)
  t207 = extract<63:56>(v2049)
  t208 = extract<55:48>(v2049)
  t209 = extract<47:40>(v2049)
  t210 = extract<39:32>(v2049)
  t211 = extract<31:24>(v2049)
  t212 = extract<23:16>(v2049)
  t213 = extract<15:8>(v2049)
  t214 = extract<63:56>(v2053)
  t215 = extract<55:48>(v2053)
  t216 = extract<47:40>(v2053)
  t217 = extract<39:32>(v2053)
  t218 = extract<31:24>(v2053)
  t219 = extract<23:16>(v2053)
  t220 = extract<15:8>(v2053)
  t221 = extract<63:56>(v2054)
  t222 = extract<55:48>(v2054)
  t223 = extract<47:40>(v2054)
  t224 = extract<39:32>(v2054)
  t225 = extract<31:24>(v2054)
  t226 = extract<23:16>(v2054)
  t227 = extract<15:8>(v2054)
  t228 = extract<63:56>(v2050)
  t229 = extract<55:48>(v2050)
  t230 = extract<47:40>(v2050)
  t231 = extract<39:32>(v2050)
  t232 = extract<31:24>(v2050)
  t233 = extract<23:16>(v2050)
  t234 = extract<15:8>(v2050)
  t235 = extract<63:56>(v2059)
  t236 = extract<55:48>(v2059)
  t237 = extract<47:40>(v2059)
  t238 = extract<39:32>(v2059)
  t239 = extract<31:24>(v2059)
  t240 = extract<23:16>(v2059)
  t241 = extract<15:8>(v2059)
  t242 = extract<63:56>(v2058)
  t243 = extract<55:48>(v2058)
  t244 = extract<47:40>(v2058)
  t245 = extract<39:32>(v2058)
  t246 = extract<31:24>(v2058)
  t247 = extract<23:16>(v2058)
  t248 = extract<15:8>(v2058)
  t249 = extract<63:56>(v2057)
  t250 = extract<55:48>(v2057)
  t251 = extract<47:40>(v2057)
  t252 = extract<39:32>(v2057)
  t253 = extract<31:24>(v2057)
  t254 = extract<23:16>(v2057)
  t255 = extract<15:8>(v2057)
  t256 = extract<63:56>(v2048)
  t257 = extract<55:48>(v2048)
  t258 = extract<47:40>(v2048)
  t259 = extract<39:32>(v2048)
  t260 = extract<31:24>(v2048)
  t261 = extract<23:16>(v2048)
  t262 = extract<15:8>(v2048)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2820)
  t271 = extract<55:48>(v2820)
  t272 = extract<47:40>(v2820)
  t273 = extract<39:32>(v2820)
  t274 = extract<31:24>(v2820)
  t275 = extract<23:16>(v2820)
  t276 = extract<15:8>(v2820)
  t277 = extract<63:56>(v2833)
  t278 = extract<55:48>(v2833)
  t279 = extract<47:40>(v2833)
  t280 = extract<39:32>(v2833)
  t281 = extract<31:24>(v2833)
  t282 = extract<23:16>(v2833)
  t283 = extract<15:8>(v2833)
  t284 = extract<63:56>(v2846)
  t285 = extract<55:48>(v2846)
  t286 = extract<47:40>(v2846)
  t287 = extract<39:32>(v2846)
  t288 = extract<31:24>(v2846)
  t289 = extract<23:16>(v2846)
  t290 = extract<15:8>(v2846)
  t291 = extract<63:56>(v2910)
  t292 = extract<55:48>(v2910)
  t293 = extract<47:40>(v2910)
  t294 = extract<39:32>(v2910)
  t295 = extract<31:24>(v2910)
  t296 = extract<23:16>(v2910)
  t297 = extract<15:8>(v2910)
  t298 = extract<63:56>(v2925)
  t299 = extract<55:48>(v2925)
  t300 = extract<47:40>(v2925)
  t301 = extract<39:32>(v2925)
  t302 = extract<31:24>(v2925)
  t303 = extract<23:16>(v2925)
  t304 = extract<15:8>(v2925)
  t305 = extract<63:56>(v2938)
  t306 = extract<55:48>(v2938)
  t307 = extract<47:40>(v2938)
  t308 = extract<39:32>(v2938)
  t309 = extract<31:24>(v2938)
  t310 = extract<23:16>(v2938)
  t311 = extract<15:8>(v2938)
  t312 = extract<63:56>(v2951)
  t313 = extract<55:48>(v2951)
  t314 = extract<47:40>(v2951)
  t315 = extract<39:32>(v2951)
  t316 = extract<31:24>(v2951)
  t317 = extract<23:16>(v2951)
  t318 = extract<15:8>(v2951)
  t319 = extract<63:56>(v2964)
  t320 = extract<55:48>(v2964)
  t321 = extract<47:40>(v2964)
  t322 = extract<39:32>(v2964)
  t323 = extract<31:24>(v2964)
  t324 = extract<23:16>(v2964)
  t325 = extract<15:8>(v2964)
  t326 = extract<63:56>(v3575)
  t327 = extract<55:48>(v3575)
  t328 = extract<47:40>(v3575)
  t329 = extract<39:32>(v3575)
  t330 = extract<31:24>(v3575)
  t331 = extract<23:16>(v3575)
  t332 = extract<15:8>(v3575)
  t333 = extract<63:56>(v3700)
  t334 = extract<55:48>(v3700)
  t335 = extract<47:40>(v3700)
  t336 = extract<39:32>(v3700)
  t337 = extract<31:24>(v3700)
  t338 = extract<23:16>(v3700)
  t339 = extract<15:8>(v3700)
  t340 = extract<63:56>(v3836)
  t341 = extract<55:48>(v3836)
  t342 = extract<47:40>(v3836)
  t343 = extract<39:32>(v3836)
  t344 = extract<31:24>(v3836)
  t345 = extract<23:16>(v3836)
  t346 = extract<15:8>(v3836)
  t347 = ((v4396 == 0) ? 0x1 : 0x0)
  t348 = extract<31:0>(v4398)
  t349 = extract<63:56>(v4449)
  t350 = extract<55:48>(v4449)
  t351 = extract<47:40>(v4449)
  t352 = extract<39:32>(v4449)
  t353 = extract<31:24>(v4449)
  t354 = extract<23:16>(v4449)
  t355 = extract<15:8>(v4449)
  t356 = ((v4494 == 0) ? 0x1 : 0x0)
  t357 = extract<31:0>(v4496)
  t358 = extract<63:56>(v3949)
  t359 = extract<55:48>(v3949)
  t360 = extract<47:40>(v3949)
  t361 = extract<39:32>(v3949)
  t362 = extract<31:24>(v3949)
  t363 = extract<23:16>(v3949)
  t364 = extract<15:8>(v3949)
  t365 = (v4583 - v4590)
  t366 = ((v4605 == 0) ? 0x1 : 0x0)
  t367 = extract<31:0>(v4628)
  t368 = (extract<31:0>(v4639) & extract<31:0>(v4519))
  t369 = extract<63:56>(v4642)
  t370 = extract<55:48>(v4642)
  t371 = extract<47:40>(v4642)
  t372 = extract<39:32>(v4642)
  t373 = extract<31:24>(v4641)
  t374 = extract<23:16>(v4641)
  t375 = extract<15:8>(v4641)
  t376 = (v5952 - v5959)
  t377 = extract<63:56>(v6125)
  t378 = extract<55:48>(v6125)
  t379 = extract<47:40>(v6125)
  t380 = extract<39:32>(v6125)
  t381 = extract<31:24>(v6125)
  t382 = extract<23:16>(v6125)
  t383 = extract<15:8>(v6125)
  t384 = (v6181 | extract<31:0>(v4628))
  t385 = (v6192 | 0x1)
  t386 = (v6184 | v6195)
  t387 = (0x1 & v6203)
  t388 = (0x1 & v6247)
  t389 = extract<63:56>(v6133)
  t390 = extract<55:48>(v6133)
  t391 = extract<47:40>(v6133)
  t392 = extract<39:32>(v6133)
  t393 = extract<31:24>(v6133)
  t394 = extract<23:16>(v6133)
  t395 = extract<15:8>(v6133)
  t396 = extract<63:56>(v6285)
  t397 = extract<55:48>(v6285)
  t398 = extract<47:40>(v6285)
  t399 = extract<39:32>(v6285)
  t400 = extract<31:24>(v6285)
  t401 = extract<23:16>(v6285)
  t402 = extract<15:8>(v6285)
  t403 = (0xb2 & v4641)
  t404 = extract<63:56>(v6466)
  t405 = extract<55:48>(v6466)
  t406 = extract<47:40>(v6466)
  t407 = extract<39:32>(v6466)
  t408 = extract<31:24>(v6466)
  t409 = extract<23:16>(v6466)
  t410 = extract<15:8>(v6466)
  t411 = extract<63:56>(v6663)
  t412 = extract<55:48>(v6663)
  t413 = extract<47:40>(v6663)
  t414 = extract<39:32>(v6663)
  t415 = extract<31:24>(v6663)
  t416 = extract<23:16>(v6663)
  t417 = extract<15:8>(v6663)
  t418 = extract<63:56>(v6790)
  t419 = extract<55:48>(v6790)
  t420 = extract<47:40>(v6790)
  t421 = extract<39:32>(v6790)
  t422 = extract<31:24>(v6790)
  t423 = extract<23:16>(v6790)
  t424 = extract<15:8>(v6790)
  t425 = extract<63:56>(v6950)
  t426 = extract<55:48>(v6950)
  t427 = extract<47:40>(v6950)
  t428 = extract<39:32>(v6950)
  t429 = extract<31:24>(v6950)
  t430 = extract<23:16>(v6950)
  t431 = extract<15:8>(v6950)
  t432 = extract<63:56>(v7300)
  t433 = extract<55:48>(v7300)
  t434 = extract<47:40>(v7300)
  t435 = extract<39:32>(v7300)
  t436 = extract<31:24>(v7300)
  t437 = extract<23:16>(v7300)
  t438 = extract<15:8>(v7300)
  t439 = extract<63:56>(v7290)
  t440 = extract<55:48>(v7290)
  t441 = extract<47:40>(v7290)
  t442 = extract<39:32>(v7290)
  t443 = extract<31:24>(v7290)
  t444 = extract<23:16>(v7290)
  t445 = extract<15:8>(v7290)
  t446 = extract<63:56>(v7256)
  t447 = extract<55:48>(v7256)
  t448 = extract<47:40>(v7256)
  t449 = extract<39:32>(v7256)
  t450 = extract<31:24>(v7256)
  t451 = extract<23:16>(v7256)
  t452 = extract<15:8>(v7256)
  t453 = (v7312 & v7431)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18221a0f4: pop rax
    rax = v2497;

    // 0x18221a122: pop rbx
    rbx = v2056;

    // 0x18221a123: pop rax
    rax = v2598;

    // 0x182257c58: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1822d8980: mov rbp, rsp
    rbp = v2770;

    // 0x1822d898a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1822d8992: mov rax, qword ptr [r12 + 8]
    rax = v2056;

    // 0x1822d89a3: mov rcx, qword ptr [r12 + 0x28]
    rcx = v2055;

    // 0x1822d89af: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2049;

    // 0x1822d89bb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2053;

    // 0x1822d89c4: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x1822d89f1: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1822d89fd: sub rsi, rdx
    rsi = t1;

    // 0x1822d8a04: mov rcx, qword ptr [r12 + 0x68]
    rcx = v2050;

    // 0x1822d8a10: mov rcx, qword ptr [r12 + 0xd8]
    rcx = v2059;

    // 0x1822d8a18: mov rdi, qword ptr [r12 + 0x118]
    rdi = v2058;

    // 0x1822d8a27: mov rdi, qword ptr [r12 + 0x130]
    rdi = v2057;

    // 0x1822d8a33: mov rdi, qword ptr [r12 + 0x160]
    rdi = v2048;

    // 0x1822d8a42: mov rdi, qword ptr [r12 + 0x168]
    rdi = v2051;

    // 0x1822d8a51: mov rdi, qword ptr [r12 + 0x188]
    rdi = v2598;

    // 0x1822d8a5d: mov r8, qword ptr [r12 + 0x190]
    r8 = v2652;

    // 0x1822d8a7a: mov rdx, rdi
    rdx = v2992;

    // 0x1822d8a8c: or rdx, rsi
    rdx = v2998;

    // 0x1822d8acc: mov r11, rdi
    r11 = v2992;

    // 0x1822d8ae7: or r9, r11
    r9 = v3101;

    // 0x1822d8b0c: add r10, rdi
    r10 = v3197;

    // 0x1822d8b1a: mov rdi, rbx
    rdi = v3224;

    // 0x1822d8b20: add rdx, r10
    rdx = v3037;

    // 0x1822d8b23: sub rdi, r10
    rdi = v3228;

    // 0x1822d8b60: imul r11, rsi
    r11 = v3280;

    // 0x1822d8b89: mov r11, r13
    r11 = v2859;

    // 0x1822d8ba9: imul r9, rsi
    r9 = v3363;

    // 0x1822d8bb0: mov rdx, rbx
    rdx = v3224;

    // 0x1822d8bb3: sub rdx, rax
    rdx = t2;

    // 0x1822d8be8: imul rdx, rsi
    rdx = v3446;

    // 0x1822d8bec: mov r9, rsi
    r9 = v3086;

    // 0x1822d8bef: mov rax, rbx
    rax = v3224;

    // 0x1822d8c0b: mov rsi, r8
    rsi = v2990;

    // 0x1822d8c15: add r10, rdi
    r10 = v3506;

    // 0x1822d8c32: add rax, rcx
    rax = t3;

    // 0x1822d8c35: sub rax, rdx
    rax = t4;

    // 0x1822d8c38: mov rdi, rdx
    rdi = v3528;

    // 0x1822d8c4c: add rdx, rax
    rdx = t5;

    // 0x1822d8c4f: mov r8, rdx
    r8 = v3575;

    // 0x1822d8c83: imul r12, r9
    r12 = v3624;

    // 0x1822d8ca7: mov r15, r8
    r15 = v3583;

    // 0x1822d8caa: imul r15, r9
    r15 = v3671;

    // 0x1822d8cae: mov r8, r9
    r8 = v3458;

    // 0x1822d8cc5: add r15, rdx
    r15 = t6;

    // 0x1822d8cf7: sub rdx, rax
    rdx = v3762;

    // 0x1822d8d11: add r12, rax
    r12 = v3788;

    // 0x1822d8d18: add r12, r9
    r12 = v3807;

    // 0x1822d8d28: add rdx, rcx
    rdx = t7;

    // 0x1822d8d3f: mov rcx, rdx
    rcx = v3836;

    // 0x1822d8d42: sub rcx, rax
    rcx = t8;

    // 0x1822d8d4f: add rdx, rcx
    rdx = t9;

    // 0x1822d8d56: imul rdx, r8
    rdx = v3876;

    // 0x1822d8d5a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v2977;

    // 0x1822d8d61: sub rcx, rdx
    rcx = t10;

    // 0x1822d8d6e: add r9, rcx
    r9 = t11;

    // 0x1822d8d71: add rdx, rax
    rdx = t12;

    // 0x1822d8d7e: add r13, rdx
    r13 = t13;

    // 0x1822d8d85: add r13, r9
    r13 = v3937;

    // 0x1822d8db2: mov rax, rbx
    rax = v3224;

    // 0x1822d8db5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2846;

    // 0x1822d8db9: sub rax, rdx
    rax = t14;

    // 0x1822d8dbc: mov rdi, r14
    rdi = v2892;

    // 0x1822d8dc7: imul rcx, r8
    rcx = v3985;

    // 0x1822d8dcb: sub rax, r15
    rax = t15;

    // 0x1822d8dce: sub rax, rcx
    rax = t16;

    // 0x1822d8ddb: add r9, rax
    r9 = t17;

    // 0x1822d8dde: add r15, rdx
    r15 = t18;

    // 0x1822d8de1: add r15, rcx
    r15 = t19;

    // 0x1822d8dec: add r15, r9
    r15 = v4060;

    // 0x1822d8dfc: mov rcx, rsi
    rcx = v3504;

    // 0x1822d8dff: mov rsi, rbx
    rsi = v3224;

    // 0x1822d8e29: add rsi, r9
    rsi = v4102;

    // 0x1822d8e30: sub rdx, r9
    rdx = v4139;

    // 0x1822d8e3d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2938;

    // 0x1822d8e41: mov rax, rdi
    rax = v4180;

    // 0x1822d8e44: xor rax, r9
    rax = t20;

    // 0x1822d8e47: imul rax, r9
    rax = t21;

    // 0x1822d8e4b: mov rcx, rax
    rcx = v4191;

    // 0x1822d8e4e: shr rcx, 0x3c
    rcx = t22;

    // 0x1822d8e52: mov rbx, rax
    rbx = v4191;

    // 0x1822d8e55: shr rbx, 0x20
    rbx = t23;

    // 0x1822d8e59: shr rbx, cl
    rbx = t24;

    // 0x1822d8e69: xor rbx, rax
    rbx = t25;

    // 0x1822d8e6c: imul rbx, r9
    rbx = t26;

    // 0x1822d8e7a: mov r9, rdi
    r9 = v4180;

    // 0x1822d8e7d: xor r9, rax
    r9 = t27;

    // 0x1822d8e80: imul r9, rax
    r9 = t28;

    // 0x1822d8e84: mov rcx, r9
    rcx = v4252;

    // 0x1822d8e87: shr rcx, 0x3c
    rcx = t29;

    // 0x1822d8e8b: mov rdx, r9
    rdx = v4252;

    // 0x1822d8e8e: shr rdx, 0x20
    rdx = t30;

    // 0x1822d8e92: shr rdx, cl
    rdx = t31;

    // 0x1822d8e95: xor rdx, r9
    rdx = t32;

    // 0x1822d8e98: imul rdx, rax
    rdx = t33;

    // 0x1822d8e9c: xor rbx, rdx
    rbx = t34;

    // 0x1822d8ea9: add r14, rbx
    r14 = t35;

    // 0x1822d8eb6: mov rax, rdi
    rax = v4180;

    // 0x1822d8eb9: xor rax, r9
    rax = t36;

    // 0x1822d8ebc: imul rax, r9
    rax = t37;

    // 0x1822d8ec0: mov rcx, rax
    rcx = v4320;

    // 0x1822d8ec3: shr rcx, 0x3c
    rcx = t38;

    // 0x1822d8ec7: mov rbx, rax
    rbx = v4320;

    // 0x1822d8eca: shr rbx, 0x20
    rbx = t39;

    // 0x1822d8ece: shr rbx, cl
    rbx = t40;

    // 0x1822d8ed1: xor rbx, rax
    rbx = t41;

    // 0x1822d8ed4: imul rbx, r9
    rbx = t42;

    // 0x1822d8ee1: xor rbx, rdx
    rbx = t43;

    // 0x1822d8ef0: xor rsi, rbx
    rsi = t44;

    // 0x1822d8ef3: setne al
    rax = t45;

    // 0x1822d8f03: mov rax, rdi
    rax = v4180;

    // 0x1822d8f06: xor rax, r9
    rax = t46;

    // 0x1822d8f09: imul rax, r9
    rax = t47;

    // 0x1822d8f0d: mov rcx, rax
    rcx = v4418;

    // 0x1822d8f10: shr rcx, 0x3c
    rcx = t48;

    // 0x1822d8f14: mov rbx, rax
    rbx = v4418;

    // 0x1822d8f17: shr rbx, 0x20
    rbx = t49;

    // 0x1822d8f1b: shr rbx, cl
    rbx = t50;

    // 0x1822d8f28: mov r8, qword ptr [rbp - 0x50]
    r8 = v3700;

    // 0x1822d8f30: xor rbx, rax
    rbx = t51;

    // 0x1822d8f33: imul rbx, r9
    rbx = t52;

    // 0x1822d8f37: xor rbx, rdx
    rbx = t53;

    // 0x1822d8f46: xor rax, rbx
    rax = t54;

    // 0x1822d8f49: setne cl
    rcx = t55;

    // 0x1822d8f52: or rax, rsi
    rax = t56;

    // 0x1822d8f55: sete r10b
    r10 = t57;

    // 0x1822d8f63: xor rdi, rax
    rdi = t58;

    // 0x1822d8f66: imul rdi, rax
    rdi = t59;

    // 0x1822d8f6a: mov rcx, rdi
    rcx = v4530;

    // 0x1822d8f6d: shr rcx, 0x3c
    rcx = t60;

    // 0x1822d8f71: mov r9, rdi
    r9 = v4530;

    // 0x1822d8f74: shr r9, 0x20
    r9 = t61;

    // 0x1822d8f78: shr r9, cl
    r9 = t62;

    // 0x1822d8f89: xor r9, rdi
    r9 = t63;

    // 0x1822d8f8c: imul r9, rax
    r9 = t64;

    // 0x1822d8f90: xor r9, rdx
    r9 = t65;

    // 0x1822d8fa2: mov rax, qword ptr [rbp - 0x40]
    rax = v4007;

    // 0x1822d8fa6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2846;

    // 0x1822d8faa: mov rax, qword ptr [rax + rdx]
    rax = v3385;

    // 0x1822d8fc0: setne cl
    rcx = t66;

    // 0x1822d8fcb: sete al
    rax = t67;

    // 0x1822d8fce: and eax, r10d
    rax = t68;

    // 0x1822d8fd1: mov r10, rax
    r10 = v4642;

    // 0x1822d8fe2: mov rax, r9
    rax = v4626;

    // 0x1822d8fe5: xor rax, rdi
    rax = v4662;

    // 0x1822d8fec: mov rcx, rax
    rcx = v4673;

    // 0x1822d8ff3: mov rdx, rax
    rdx = v4673;

    // 0x1822d900a: mov r8, r9
    r8 = v4626;

    // 0x1822d900d: xor r8, rsi
    r8 = v4709;

    // 0x1822d9014: mov rcx, r8
    rcx = v4720;

    // 0x1822d901b: mov rax, r8
    rax = v4720;

    // 0x1822d903d: mov rdi, r9
    rdi = v4626;

    // 0x1822d9040: xor rdi, rsi
    rdi = v4771;

    // 0x1822d9047: mov rcx, rdi
    rcx = v4782;

    // 0x1822d904e: mov r8, rdi
    r8 = v4782;

    // 0x1822d9065: mov rdx, rcx
    rdx = v4813;

    // 0x1822d908d: imul r14, r10
    r14 = t69;

    // 0x1822d9091: mov r10, r11
    r10 = v3351;

    // 0x1822d9097: mov r15, qword ptr [rbp - 0x38]
    r15 = v3677;

    // 0x1822d90ac: sub rdi, r14
    rdi = t70;

    // 0x1822d90af: imul rdi, rcx
    rdi = v4901;

    // 0x1822d90b3: mov rcx, rdx
    rcx = v4820;

    // 0x1822d90c6: mov r8, r9
    r8 = v4626;

    // 0x1822d90c9: mov r11, r9
    r11 = v4626;

    // 0x1822d90d3: xor r8, rsi
    r8 = v4924;

    // 0x1822d90da: mov rcx, r8
    rcx = v4948;

    // 0x1822d90e1: mov r9, r8
    r9 = v4948;

    // 0x1822d90eb: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4151;

    // 0x1822d90ef: mov rbx, qword ptr [rbp - 0x30]
    rbx = v4360;

    // 0x1822d90fd: mov rsi, r15
    rsi = v4879;

    // 0x1822d9128: mov r9, rdx
    r9 = v5036;

    // 0x1822d9139: mov rsi, r11
    rsi = v4928;

    // 0x1822d913c: xor rsi, rdx
    rsi = v5056;

    // 0x1822d9143: mov rcx, rsi
    rcx = v5067;

    // 0x1822d914a: mov r8, rsi
    r8 = v5067;

    // 0x1822d9162: add rdi, r14
    rdi = t71;

    // 0x1822d9165: mov rax, r8
    rax = v5107;

    // 0x1822d9168: sub rax, rdi
    rax = t72;

    // 0x1822d9175: add r11, rax
    r11 = t73;

    // 0x1822d9186: mov r8, rbx
    r8 = v4981;

    // 0x1822d9189: mov rsi, rbx
    rsi = v4981;

    // 0x1822d918c: xor rsi, rdx
    rsi = v5157;

    // 0x1822d9193: mov rcx, rsi
    rcx = v5170;

    // 0x1822d919a: mov rax, rsi
    rax = v5170;

    // 0x1822d91a4: add r11, rdi
    r11 = v5125;

    // 0x1822d91b8: mov rsi, rbx
    rsi = v4981;

    // 0x1822d91bb: xor rsi, rdx
    rsi = v5218;

    // 0x1822d91c2: mov rcx, rsi
    rcx = v5229;

    // 0x1822d91c9: mov rdi, rsi
    rdi = v5229;

    // 0x1822d91ea: mov r9, rcx
    r9 = v5278;

    // 0x1822d91fb: mov rsi, rbx
    rsi = v4981;

    // 0x1822d91fe: xor rsi, rdx
    rsi = v5298;

    // 0x1822d9205: mov rcx, rsi
    rcx = v5309;

    // 0x1822d920c: mov rdi, rsi
    rdi = v5309;

    // 0x1822d9234: mov r15, r10
    r15 = v4875;

    // 0x1822d923e: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2892;

    // 0x1822d924f: sub r13, r11
    r13 = t74;

    // 0x1822d9260: mov rcx, r9
    rcx = v5285;

    // 0x1822d9276: mov rdi, rbx
    rdi = v4981;

    // 0x1822d9280: xor rdi, rsi
    rdi = v5445;

    // 0x1822d9287: mov rcx, rdi
    rcx = v5467;

    // 0x1822d928e: mov rbx, rdi
    rbx = v5467;

    // 0x1822d92bd: mov rbx, rsi
    rbx = v5529;

    // 0x1822d92d1: mov rsi, r8
    rsi = v5159;

    // 0x1822d92d4: xor rsi, rdx
    rsi = v5549;

    // 0x1822d92db: mov rcx, rsi
    rcx = v5560;

    // 0x1822d92e2: mov rdi, rsi
    rdi = v5560;

    // 0x1822d92fa: mov rax, rdi
    rax = v5600;

    // 0x1822d92fd: sub rax, r11
    rax = t75;

    // 0x1822d9300: sub rax, r13
    rax = v5620;

    // 0x1822d930d: add r12, rax
    r12 = t76;

    // 0x1822d931a: mov r10, qword ptr [rbp - 0x18]
    r10 = v2938;

    // 0x1822d931e: mov rsi, r10
    rsi = v5648;

    // 0x1822d9321: xor rsi, r9
    rsi = t77;

    // 0x1822d9324: imul rsi, r9
    rsi = t78;

    // 0x1822d9328: mov rcx, rsi
    rcx = v5659;

    // 0x1822d932b: shr rcx, 0x3c
    rcx = t79;

    // 0x1822d932f: mov rdi, rsi
    rdi = v5659;

    // 0x1822d9332: shr rdi, 0x20
    rdi = t80;

    // 0x1822d9336: shr rdi, cl
    rdi = t81;

    // 0x1822d9343: mov rdx, r10
    rdx = v5648;

    // 0x1822d9346: xor rdx, r8
    rdx = t82;

    // 0x1822d9349: imul rdx, r8
    rdx = t83;

    // 0x1822d934d: mov rcx, rdx
    rcx = v5699;

    // 0x1822d9350: shr rcx, 0x3c
    rcx = t84;

    // 0x1822d9354: mov rax, rdx
    rax = v5699;

    // 0x1822d9357: shr rax, 0x20
    rax = t85;

    // 0x1822d935b: shr rax, cl
    rax = t86;

    // 0x1822d935e: xor rdi, rsi
    rdi = t87;

    // 0x1822d9361: imul rdi, r9
    rdi = t88;

    // 0x1822d9365: xor rax, rdx
    rax = t89;

    // 0x1822d9368: imul rax, r8
    rax = t90;

    // 0x1822d936c: xor rax, rdi
    rax = t91;

    // 0x1822d9379: xor r9, rax
    r9 = t92;

    // 0x1822d9386: mov rsi, r10
    rsi = v5648;

    // 0x1822d9389: xor rsi, rax
    rsi = t93;

    // 0x1822d938c: imul rsi, rax
    rsi = t94;

    // 0x1822d9390: mov rcx, rsi
    rcx = v5777;

    // 0x1822d9393: shr rcx, 0x3c
    rcx = t95;

    // 0x1822d9397: mov r8, rsi
    r8 = v5777;

    // 0x1822d939a: shr r8, 0x20
    r8 = t96;

    // 0x1822d939e: shr r8, cl
    r8 = t97;

    // 0x1822d93a1: xor r8, rsi
    r8 = t98;

    // 0x1822d93a4: imul r8, rax
    r8 = t99;

    // 0x1822d93a8: xor r8, rdi
    r8 = t100;

    // 0x1822d93b5: xor rcx, r8
    rcx = t101;

    // 0x1822d93bf: mov rax, qword ptr [rbp - 0x28]
    rax = v3740;

    // 0x1822d93ca: add rdx, r11
    rdx = v5199;

    // 0x1822d93d7: sub rsi, rdx
    rsi = t102;

    // 0x1822d93e6: or rcx, r9
    rcx = t103;

    // 0x1822d93e9: sete bl
    rbx = t104;

    // 0x1822d93f8: mov rax, r10
    rax = v5648;

    // 0x1822d93fb: xor rax, r8
    rax = t105;

    // 0x1822d93fe: imul rax, r8
    rax = t106;

    // 0x1822d9402: mov rcx, rax
    rcx = v5912;

    // 0x1822d9405: shr rcx, 0x3c
    rcx = t107;

    // 0x1822d9409: mov r9, rax
    r9 = v5912;

    // 0x1822d940c: shr r9, 0x20
    r9 = t108;

    // 0x1822d9410: shr r9, cl
    r9 = t109;

    // 0x1822d9413: xor r9, rax
    r9 = t110;

    // 0x1822d9416: imul r9, r8
    r9 = t111;

    // 0x1822d941a: xor r9, rdi
    r9 = t112;

    // 0x1822d942f: sete cl
    rcx = t113;

    // 0x1822d9437: mov rbx, rcx
    rbx = v5975;

    // 0x1822d9444: xor r10, rax
    r10 = t114;

    // 0x1822d9447: imul r10, rax
    r10 = t115;

    // 0x1822d944b: mov rcx, r10
    rcx = v5993;

    // 0x1822d944e: shr rcx, 0x3c
    rcx = t116;

    // 0x1822d9452: mov r8, r10
    r8 = v5993;

    // 0x1822d9455: shr r8, 0x20
    r8 = t117;

    // 0x1822d9459: shr r8, cl
    r8 = t118;

    // 0x1822d945c: xor r8, r10
    r8 = t119;

    // 0x1822d945f: imul r8, rax
    r8 = t120;

    // 0x1822d9463: xor r8, rdi
    r8 = t121;

    // 0x1822d9466: sub r8, r11
    r8 = t122;

    // 0x1822d9469: sub r8, r13
    r8 = v6040;

    // 0x1822d946c: sub r8, r12
    r8 = v6048;

    // 0x1822d946f: sub r8, rsi
    r8 = v6056;

    // 0x1822d947c: add rax, r8
    rax = t123;

    // 0x1822d947f: add rdx, qword ptr [rbp - 0x70]
    rdx = t124;

    // 0x1822d9483: add rdx, rsi
    rdx = v6082;

    // 0x1822d9490: add rcx, rdx
    rcx = t125;

    // 0x1822d9493: mov r9, rbx
    r9 = v5982;

    // 0x1822d949e: add rcx, rax
    rcx = v6100;

    // 0x1822d94a1: mov r10, rcx
    r10 = v6125;

    // 0x1822d94ac: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v2833;

    // 0x1822d94b3: mov r8, qword ptr [rbp - 0xf0]
    r8 = v2807;

    // 0x1822d94ba: sub r8, rdi
    r8 = t126;

    // 0x1822d94bd: or r9, qword ptr [rbp - 0x20]
    r9 = v5868;

    // 0x1822d94c8: mov ecx, dword ptr [rbp - 0x5c]
    rcx = t127;

    // 0x1822d94cb: or ecx, dword ptr [rbp - 0x54]
    rcx = t128;

    // 0x1822d94ce: mov edx, dword ptr [rbp - 0x58]
    rdx = t129;

    // 0x1822d94d1: or edx, dword ptr [rbp - 0x10]
    rdx = t130;

    // 0x1822d94d4: or ecx, edx
    rcx = t131;

    // 0x1822d94d6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v5012;

    // 0x1822d94fb: and edx, ecx
    rdx = t132;

    // 0x1822d94fd: mov rbx, qword ptr [rbp - 0x90]
    rbx = v5410;

    // 0x1822d9504: or edx, ebx
    rdx = t132;

    // 0x1822d9509: and eax, edx
    rax = t133;

    // 0x1822d950b: or rax, r9
    rax = v6267;

    // 0x1822d950e: imul rax, r8
    rax = t134;

    // 0x1822d9512: add rax, rdi
    rax = t135;

    // 0x1822d9515: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1822d952f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4875;

    // 0x1822d953e: mov r10, qword ptr [rbp - 0x108]
    r10 = v2910;

    // 0x1822d9545: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4626;

    // 0x1822d954c: sub r10, rdi
    r10 = v6337;

    // 0x1822d9552: mov r11, qword ptr [rbp - 0x40]
    r11 = v4642;

    // 0x1822d9556: and edx, r11d
    rdx = t136;

    // 0x1822d9559: mov r13, qword ptr [rbp - 0x30]
    r13 = v5036;

    // 0x1822d955d: or edx, r13d
    rdx = t136;

    // 0x1822d9560: mov rsi, rdx
    rsi = v6363;

    // 0x1822d9563: imul rsi, r10
    rsi = t137;

    // 0x1822d9567: mov r8, qword ptr [rbp - 0x110]
    r8 = v2925;

    // 0x1822d956e: sub r8, rdi
    r8 = v6376;

    // 0x1822d9571: add rdi, rsi
    rdi = v6372;

    // 0x1822d9574: sub r8, rsi
    r8 = t138;

    // 0x1822d9577: sub r10, rsi
    r10 = t139;

    // 0x1822d957a: mov rsi, r8
    rsi = v6394;

    // 0x1822d9581: add rdi, rsi
    rdi = v6386;

    // 0x1822d9584: sub r10, rsi
    r10 = v6402;

    // 0x1822d9587: sub r8, rsi
    r8 = v6394;

    // 0x1822d958a: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5529;

    // 0x1822d9595: add rdi, r10
    rdi = v6416;

    // 0x1822d9598: sub r8, r10
    r8 = v6432;

    // 0x1822d959f: add r8, rdi
    r8 = v6446;

    // 0x1822d95a7: mov r8, qword ptr [rbp - 0x118]
    r8 = v2951;

    // 0x1822d95ae: mov r14, qword ptr [rbp - 0xc8]
    r14 = v3528;

    // 0x1822d95b5: sub r8, r14
    r8 = t140;

    // 0x1822d95c2: add r8, rsi
    r8 = t141;

    // 0x1822d95c5: mov rdi, r11
    rdi = v6351;

    // 0x1822d95c8: imul rdi, r8
    rdi = t142;

    // 0x1822d95cc: mov r10, qword ptr [rbp - 0xd0]
    r10 = v3575;

    // 0x1822d95d3: sub r10, rdi
    r10 = t143;

    // 0x1822d95d6: imul r10, qword ptr [rbp - 0x10]
    r10 = v6515;

    // 0x1822d95db: add r10, rdi
    r10 = t144;

    // 0x1822d95de: add r14, r10
    r14 = t145;

    // 0x1822d95e1: mov rax, qword ptr [rbp - 0xa8]
    rax = v4981;

    // 0x1822d95e8: sub rax, r14
    rax = t146;

    // 0x1822d95eb: sub r8, r10
    r8 = t147;

    // 0x1822d95ee: mov rdi, r13
    rdi = v6361;

    // 0x1822d95f5: mov r14, rax
    r14 = v6545;

    // 0x1822d95f8: sub r14, rdi
    r14 = v6567;

    // 0x1822d95fb: add r14, rsi
    r14 = t148;

    // 0x1822d95fe: add r10, qword ptr [rbp - 0xd8]
    r10 = t149;

    // 0x1822d9605: sub r8, rdi
    r8 = v6553;

    // 0x1822d9608: add r10, rdi
    r10 = v6585;

    // 0x1822d960b: mov rsi, r14
    rsi = v6577;

    // 0x1822d9612: sub r8, rsi
    r8 = v6593;

    // 0x1822d9615: sub r14, rsi
    r14 = v6577;

    // 0x1822d9618: add r10, rsi
    r10 = v6601;

    // 0x1822d961f: sub r14, r8
    r14 = v6623;

    // 0x1822d9622: add r10, r8
    r10 = v6631;

    // 0x1822d9629: add r10, r14
    r10 = v6651;

    // 0x1822d9634: mov r8, qword ptr [rbp - 0x120]
    r8 = v2964;

    // 0x1822d963b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4611;

    // 0x1822d963f: sub r8, rsi
    r8 = t150;

    // 0x1822d9642: imul rdx, r8
    rdx = t151;

    // 0x1822d9646: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2820;

    // 0x1822d964d: sub rdi, rsi
    rdi = t152;

    // 0x1822d9650: add rsi, rdx
    rsi = t153;

    // 0x1822d9653: sub rdi, rdx
    rdi = t154;

    // 0x1822d9656: sub r8, rdx
    r8 = t155;

    // 0x1822d9659: mov rdx, rdi
    rdx = v6716;

    // 0x1822d9660: mov r14, rbx
    r14 = v6255;

    // 0x1822d9663: add rsi, rdx
    rsi = v6708;

    // 0x1822d9666: sub r8, rdx
    r8 = v6724;

    // 0x1822d9669: sub rdi, rdx
    rdi = v6716;

    // 0x1822d9670: mov rbx, rcx
    rbx = v6440;

    // 0x1822d9673: add rsi, r8
    rsi = v6740;

    // 0x1822d9676: sub rdi, r8
    rdi = v6756;

    // 0x1822d967d: add rdi, rsi
    rdi = v6770;

    // 0x1822d9688: mov rdx, qword ptr [rbp - 0x68]
    rdx = v2977;

    // 0x1822d96a6: mov r8, r11
    r8 = v6351;

    // 0x1822d96a9: imul rdx, r11
    rdx = t156;

    // 0x1822d96b7: imul rdi, r11
    rdi = t157;

    // 0x1822d96bb: imul r8, rsi
    r8 = t158;

    // 0x1822d96bf: mov r10, qword ptr [rbp - 0x100]
    r10 = v3836;

    // 0x1822d96c6: sub r10, r15
    r10 = t159;

    // 0x1822d96c9: sub r10, r8
    r10 = t160;

    // 0x1822d96cc: mov r11, r10
    r11 = v6857;

    // 0x1822d96d9: add r10, r11
    r10 = t161;

    // 0x1822d96dc: mov r11, qword ptr [rbp - 0x10]
    r11 = v4881;

    // 0x1822d96e0: imul r10, r11
    r10 = v6869;

    // 0x1822d96e4: or r9, r14
    r9 = v6738;

    // 0x1822d96e7: or r9, rcx
    r9 = v6440;

    // 0x1822d96ea: or r9, r13
    r9 = v6361;

    // 0x1822d96ed: sub rsi, r8
    rsi = t162;

    // 0x1822d96f0: sub rsi, r10
    rsi = t163;

    // 0x1822d96f7: add r8, r15
    r8 = t164;

    // 0x1822d96fa: add r8, r10
    r8 = t165;

    // 0x1822d9707: add rax, r8
    rax = t166;

    // 0x1822d970a: add rax, rsi
    rax = v6942;

    // 0x1822d9715: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5107;

    // 0x1822d9719: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5600;

    // 0x1822d9742: add rsi, rax
    rsi = v7001;

    // 0x1822d9757: add rax, rdi
    rax = t167;

    // 0x1822d975a: imul rax, r11
    rax = v7034;

    // 0x1822d975e: sub rdi, rax
    rdi = t168;

    // 0x1822d976b: add rsi, rdi
    rsi = t169;

    // 0x1822d9772: sub rdi, rsi
    rdi = v7046;

    // 0x1822d977f: add r8, rdi
    r8 = t170;

    // 0x1822d9786: sub rdi, r8
    rdi = v7068;

    // 0x1822d9793: add r9, rdi
    r9 = t171;

    // 0x1822d979a: sub rdi, r9
    rdi = v7090;

    // 0x1822d97a7: add r10, rdi
    r10 = t172;

    // 0x1822d97af: sub rdi, r10
    rdi = v7112;

    // 0x1822d97bc: add r11, rdi
    r11 = t173;

    // 0x1822d97c4: add rdx, qword ptr [rbp - 0xf8]
    rdx = t174;

    // 0x1822d97cb: add rdx, rax
    rdx = t175;

    // 0x1822d97ce: add rdx, rsi
    rdx = v7164;

    // 0x1822d97d1: add rdx, r8
    rdx = v7172;

    // 0x1822d97d4: add rdx, r9
    rdx = v7180;

    // 0x1822d97d7: add rdx, r10
    rdx = v7188;

    // 0x1822d97da: add rdx, r11
    rdx = v7196;

    // 0x1822d97e7: add rax, rdx
    rax = t176;

    // 0x1822d97ea: add rax, qword ptr [rbp - 0x18]
    rax = t177;

    // 0x1822d97f5: pop rbp
    rbp = v2057;

    // 0x182224748: mov rsp, r12
    rsp = v6293;

    // 0x18221a20d: mov rbx, qword ptr [rsp + 0x10]
    rbx = v2056;

    // 0x18221a212: mov r12, qword ptr [rsp + 0x18]
    r12 = 0x600000000400;

    // 0x18221a217: movups xmm7, xmmword ptr [rsp + 0x20]
    zmm7 = 0x0;

    // 0x18221a21c: mov r15, qword ptr [rsp + 0x30]
    r15 = v2055;

    // 0x18221a221: mov rdx, qword ptr [rsp + 0x38]
    rdx = v6285;

    // 0x18221a226: mov r13, qword ptr [rsp + 0x40]
    r13 = v2053;

    // 0x18221a22b: movups xmm0, xmmword ptr [rsp + 0x48]
    zmm0 = 0x0;

    // 0x18221a230: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x18221a235: movups xmm14, xmmword ptr [rsp + 0x60]
    zmm14 = 0x0;

    // 0x18221a23b: mov r8, qword ptr [rsp + 0x70]
    r8 = v6466;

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
    rcx = v6663;

    // 0x18221a2d4: mov r9, qword ptr [rsp + 0x170]
    r9 = v6790;

    // 0x18221a2dc: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x18221a2e4: mov rax, qword ptr [rsp + 0x190]
    rax = v6950;

    // 0x18005c624: push rbx
    rsp = 0x7fff001fefe0;

    // 0x18005c625: mov r10, rcx
    r10 = v7310;

    // 0x18005c632: mov rsi, rdx
    rsi = v7264;

    // 0x18005c635: imul rsi, r11
    rsi = t178;

    // 0x18005c639: mov rax, rsi
    rax = v7376;

    // 0x18005c63c: shr rax, 0x20
    rax = t179;

    // 0x18005c640: mov rcx, rsi
    rcx = v7376;

    // 0x18005c643: shr rcx, 0x3c
    rcx = t180;

    // 0x18005c647: shr rax, cl
    rax = t181;

    // 0x18005c64a: xor rax, rsi
    rax = t182;

    // 0x18005c64d: imul rax, r11
    rax = t183;

    // 0x18005c651: xor rax, rdx
    rax = t184;

    // 0x18005c65e: imul rdx, rax
    rdx = t185;

    // 0x18005c66c: xor rcx, rdx
    rcx = t186;

    // 0x18005c67e: imul rax, rdx
    rax = t187;

    // 0x18005c68c: xor rsi, rax
    rsi = t188;

    // 0x18005c68f: mov r11, rcx
    r11 = v7431;

    // 0x18005c697: mov rax, r11
    rax = v7461;

    // 0x18005c69a: mul r10
    rax = t189;
    rdx = t190;

    // 0x18005c69d: div r8
    rax = t191;
    rdx = t192;

    // 0x18221a000: mov qword ptr [rsp + 0x10], rbx
    *(uint8_t*)0x7fff001fee4f = t193;
    *(uint8_t*)0x7fff001fee4e = t194;
    *(uint8_t*)0x7fff001fee4d = t195;
    *(uint8_t*)0x7fff001fee4c = t196;
    *(uint8_t*)0x7fff001fee4b = t197;
    *(uint8_t*)0x7fff001fee4a = t198;
    *(uint8_t*)0x7fff001fee49 = t199;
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
    *(uint8_t*)0x7fff001fee6f = t200;
    *(uint8_t*)0x7fff001fee6e = t201;
    *(uint8_t*)0x7fff001fee6d = t202;
    *(uint8_t*)0x7fff001fee6c = t203;
    *(uint8_t*)0x7fff001fee6b = t204;
    *(uint8_t*)0x7fff001fee6a = t205;
    *(uint8_t*)0x7fff001fee69 = t206;
    *(uint64_t*)0x7fff001fee68 = v2055;

    // 0x18221a014: mov qword ptr [rsp + 0x38], rdx
    *(uint8_t*)0x7fff001fee77 = t207;
    *(uint8_t*)0x7fff001fee76 = t208;
    *(uint8_t*)0x7fff001fee75 = t209;
    *(uint8_t*)0x7fff001fee74 = t210;
    *(uint8_t*)0x7fff001fee73 = t211;
    *(uint8_t*)0x7fff001fee72 = t212;
    *(uint8_t*)0x7fff001fee71 = t213;
    *(uint64_t*)0x7fff001fee70 = v2049;

    // 0x18221a019: mov qword ptr [rsp + 0x40], r13
    *(uint8_t*)0x7fff001fee7f = t214;
    *(uint8_t*)0x7fff001fee7e = t215;
    *(uint8_t*)0x7fff001fee7d = t216;
    *(uint8_t*)0x7fff001fee7c = t217;
    *(uint8_t*)0x7fff001fee7b = t218;
    *(uint8_t*)0x7fff001fee7a = t219;
    *(uint8_t*)0x7fff001fee79 = t220;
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
    *(uint8_t*)0x7fff001fee97 = t221;
    *(uint8_t*)0x7fff001fee96 = t222;
    *(uint8_t*)0x7fff001fee95 = t223;
    *(uint8_t*)0x7fff001fee94 = t224;
    *(uint8_t*)0x7fff001fee93 = t225;
    *(uint8_t*)0x7fff001fee92 = t226;
    *(uint8_t*)0x7fff001fee91 = t227;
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
    *(uint8_t*)0x7fff001feeaf = t228;
    *(uint8_t*)0x7fff001feeae = t229;
    *(uint8_t*)0x7fff001feead = t230;
    *(uint8_t*)0x7fff001feeac = t231;
    *(uint8_t*)0x7fff001feeab = t232;
    *(uint8_t*)0x7fff001feeaa = t233;
    *(uint8_t*)0x7fff001feea9 = t234;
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
    *(uint8_t*)0x7fff001fef1f = t235;
    *(uint8_t*)0x7fff001fef1e = t236;
    *(uint8_t*)0x7fff001fef1d = t237;
    *(uint8_t*)0x7fff001fef1c = t238;
    *(uint8_t*)0x7fff001fef1b = t239;
    *(uint8_t*)0x7fff001fef1a = t240;
    *(uint8_t*)0x7fff001fef19 = t241;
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
    *(uint8_t*)0x7fff001fef5f = t242;
    *(uint8_t*)0x7fff001fef5e = t243;
    *(uint8_t*)0x7fff001fef5d = t244;
    *(uint8_t*)0x7fff001fef5c = t245;
    *(uint8_t*)0x7fff001fef5b = t246;
    *(uint8_t*)0x7fff001fef5a = t247;
    *(uint8_t*)0x7fff001fef59 = t248;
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
    *(uint8_t*)0x7fff001fef77 = t249;
    *(uint8_t*)0x7fff001fef76 = t250;
    *(uint8_t*)0x7fff001fef75 = t251;
    *(uint8_t*)0x7fff001fef74 = t252;
    *(uint8_t*)0x7fff001fef73 = t253;
    *(uint8_t*)0x7fff001fef72 = t254;
    *(uint8_t*)0x7fff001fef71 = t255;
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
    *(uint8_t*)0x7fff001fefa7 = t256;
    *(uint8_t*)0x7fff001fefa6 = t257;
    *(uint8_t*)0x7fff001fefa5 = t258;
    *(uint8_t*)0x7fff001fefa4 = t259;
    *(uint8_t*)0x7fff001fefa3 = t260;
    *(uint8_t*)0x7fff001fefa2 = t261;
    *(uint8_t*)0x7fff001fefa1 = t262;
    *(uint64_t*)0x7fff001fefa0 = v2048;

    // 0x18221a0d9: mov qword ptr [rsp + 0x170], r9
    *(uint8_t*)0x7fff001fefaf = t263;
    *(uint8_t*)0x7fff001fefae = t264;
    *(uint8_t*)0x7fff001fefad = t265;
    *(uint8_t*)0x7fff001fefac = t266;
    *(uint8_t*)0x7fff001fefab = t267;
    *(uint8_t*)0x7fff001fefaa = t268;
    *(uint8_t*)0x7fff001fefa9 = t269;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2598;

    // 0x18221a109: push rbx
    *(uint8_t*)0x7fff001fee27 = t193;
    *(uint8_t*)0x7fff001fee26 = t194;
    *(uint8_t*)0x7fff001fee25 = t195;
    *(uint8_t*)0x7fff001fee24 = t196;
    *(uint8_t*)0x7fff001fee23 = t197;
    *(uint8_t*)0x7fff001fee22 = t198;
    *(uint8_t*)0x7fff001fee21 = t199;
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

    // 0x18221dfa7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x182257c69: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x182257c7a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1822d897f: push rbp
    *(uint8_t*)0x7fff001fee37 = t249;
    *(uint8_t*)0x7fff001fee36 = t250;
    *(uint8_t*)0x7fff001fee35 = t251;
    *(uint8_t*)0x7fff001fee34 = t252;
    *(uint8_t*)0x7fff001fee33 = t253;
    *(uint8_t*)0x7fff001fee32 = t254;
    *(uint8_t*)0x7fff001fee31 = t255;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1822d898e: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0xb4;
    *(uint8_t*)0x7fff001fedc6 = 0x14;
    *(uint8_t*)0x7fff001fedc5 = 0x45;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0xec;
    *(uint8_t*)0x7fff001fedc2 = 0xb0;
    *(uint8_t*)0x7fff001fedc1 = 0x7f;
    *(uint64_t*)0x7fff001fedc0 = v2792;

    // 0x1822d899c: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v2807;

    // 0x1822d89a8: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t270;
    *(uint8_t*)0x7fff001fed0e = t271;
    *(uint8_t*)0x7fff001fed0d = t272;
    *(uint8_t*)0x7fff001fed0c = t273;
    *(uint8_t*)0x7fff001fed0b = t274;
    *(uint8_t*)0x7fff001fed0a = t275;
    *(uint8_t*)0x7fff001fed09 = t276;
    *(uint64_t*)0x7fff001fed08 = v2820;

    // 0x1822d89b4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t277;
    *(uint8_t*)0x7fff001fed4e = t278;
    *(uint8_t*)0x7fff001fed4d = t279;
    *(uint8_t*)0x7fff001fed4c = t280;
    *(uint8_t*)0x7fff001fed4b = t281;
    *(uint8_t*)0x7fff001fed4a = t282;
    *(uint8_t*)0x7fff001fed49 = t283;
    *(uint64_t*)0x7fff001fed48 = v2833;

    // 0x1822d89c0: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t284;
    *(uint8_t*)0x7fff001fee26 = t285;
    *(uint8_t*)0x7fff001fee25 = t286;
    *(uint8_t*)0x7fff001fee24 = t287;
    *(uint8_t*)0x7fff001fee23 = t288;
    *(uint8_t*)0x7fff001fee22 = t289;
    *(uint8_t*)0x7fff001fee21 = t290;
    *(uint64_t*)0x7fff001fee20 = v2846;

    // 0x1822d89d6: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfd4c88f81c0590c7;

    // 0x1822d89d9: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1822d89ea: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xfd4c88f81c0590c8;

    // 0x1822d8a09: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t291;
    *(uint8_t*)0x7fff001fed2e = t292;
    *(uint8_t*)0x7fff001fed2d = t293;
    *(uint8_t*)0x7fff001fed2c = t294;
    *(uint8_t*)0x7fff001fed2b = t295;
    *(uint8_t*)0x7fff001fed2a = t296;
    *(uint8_t*)0x7fff001fed29 = t297;
    *(uint64_t*)0x7fff001fed28 = v2910;

    // 0x1822d8a20: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t298;
    *(uint8_t*)0x7fff001fed26 = t299;
    *(uint8_t*)0x7fff001fed25 = t300;
    *(uint8_t*)0x7fff001fed24 = t301;
    *(uint8_t*)0x7fff001fed23 = t302;
    *(uint8_t*)0x7fff001fed22 = t303;
    *(uint8_t*)0x7fff001fed21 = t304;
    *(uint64_t*)0x7fff001fed20 = v2925;

    // 0x1822d8a2f: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t305;
    *(uint8_t*)0x7fff001fee1e = t306;
    *(uint8_t*)0x7fff001fee1d = t307;
    *(uint8_t*)0x7fff001fee1c = t308;
    *(uint8_t*)0x7fff001fee1b = t309;
    *(uint8_t*)0x7fff001fee1a = t310;
    *(uint8_t*)0x7fff001fee19 = t311;
    *(uint64_t*)0x7fff001fee18 = v2938;

    // 0x1822d8a3b: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t312;
    *(uint8_t*)0x7fff001fed1e = t313;
    *(uint8_t*)0x7fff001fed1d = t314;
    *(uint8_t*)0x7fff001fed1c = t315;
    *(uint8_t*)0x7fff001fed1b = t316;
    *(uint8_t*)0x7fff001fed1a = t317;
    *(uint8_t*)0x7fff001fed19 = t318;
    *(uint64_t*)0x7fff001fed18 = v2951;

    // 0x1822d8a4a: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t319;
    *(uint8_t*)0x7fff001fed16 = t320;
    *(uint8_t*)0x7fff001fed15 = t321;
    *(uint8_t*)0x7fff001fed14 = t322;
    *(uint8_t*)0x7fff001fed13 = t323;
    *(uint8_t*)0x7fff001fed12 = t324;
    *(uint8_t*)0x7fff001fed11 = t325;
    *(uint64_t*)0x7fff001fed10 = v2964;

    // 0x1822d8a59: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v2977;

    // 0x1822d8a81: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822d8a99: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x4121f4d4a13fa9d1;

    // 0x1822d8a9c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1822d8aaa: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x7f;
    *(uint8_t*)0x7fff001fed54 = 0xff;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x1f;
    *(uint8_t*)0x7fff001fed51 = 0xee;
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1822d8ab3: cmp r13, r9
    *(bytes<0>*)<sym> = 0x4121f4d4a13fa9d2;

    // 0x1822d8ad9: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0x18;

    // 0x1822d8aee: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1822d8b6b: mov qword ptr [rdi + rdx], r10
    *(uint8_t*)0x1f = 0x0;
    *(uint8_t*)0x1e = 0x0;
    *(uint8_t*)0x1d = 0x0;
    *(uint8_t*)0x1c = 0x1;
    *(uint8_t*)0x1b = 0x82;
    *(uint8_t*)0x1a = 0x1d;
    *(uint8_t*)0x19 = 0x3b;
    *(uint64_t*)0x18 = v3310;

    // 0x1822d8bba: mov qword ptr [rdx + rax], rdi
    *(uint8_t*)0x7 = 0x2a;
    *(uint8_t*)0x6 = 0xf2;
    *(uint8_t*)0x5 = 0xe3;
    *(uint8_t*)0x4 = 0x73;
    *(uint8_t*)0x3 = 0xe9;
    *(uint8_t*)0x2 = 0x83;
    *(uint8_t*)0x1 = 0x5d;
    *(uint64_t*)0x0 = v3385;

    // 0x1822d8c3b: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x26;
    *(uint8_t*)0x7fff001fed6e = 0xd;
    *(uint8_t*)0x7fff001fed6d = 0x5c;
    *(uint8_t*)0x7fff001fed6c = 0xa6;
    *(uint8_t*)0x7fff001fed6b = 0xd4;
    *(uint8_t*)0x7fff001fed6a = 0x89;
    *(uint8_t*)0x7fff001fed69 = 0x17;
    *(uint64_t*)0x7fff001fed68 = v3528;

    // 0x1822d8c52: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t326;
    *(uint8_t*)0x7fff001fed66 = t327;
    *(uint8_t*)0x7fff001fed65 = t328;
    *(uint8_t*)0x7fff001fed64 = t329;
    *(uint8_t*)0x7fff001fed63 = t330;
    *(uint8_t*)0x7fff001fed62 = t331;
    *(uint8_t*)0x7fff001fed61 = t332;
    *(uint64_t*)0x7fff001fed60 = v3575;

    // 0x1822d8cbe: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x8d;
    *(uint8_t*)0x7fff001fed5e = 0x2d;
    *(uint8_t*)0x7fff001fed5d = 0x2b;
    *(uint8_t*)0x7fff001fed5c = 0xf7;
    *(uint8_t*)0x7fff001fed5b = 0xb2;
    *(uint8_t*)0x7fff001fed5a = 0x60;
    *(uint8_t*)0x7fff001fed59 = 0x64;
    *(uint64_t*)0x7fff001fed58 = v3681;

    // 0x1822d8cc8: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t333;
    *(uint8_t*)0x7fff001fede6 = t334;
    *(uint8_t*)0x7fff001fede5 = t335;
    *(uint8_t*)0x7fff001fede4 = t336;
    *(uint8_t*)0x7fff001fede3 = t337;
    *(uint8_t*)0x7fff001fede2 = t338;
    *(uint8_t*)0x7fff001fede1 = t339;
    *(uint64_t*)0x7fff001fede0 = v3700;

    // 0x1822d8cdc: cmp r13, rdx
    *(bytes<0>*)<sym> = 0xdd674c86fe60863a;

    // 0x1822d8ce3: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3740;

    // 0x1822d8d0a: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xbd;
    *(uint64_t*)0x7fff001fed38 = v3504;

    // 0x1822d8d2b: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t340;
    *(uint8_t*)0x7fff001fed36 = t341;
    *(uint8_t*)0x7fff001fed35 = t342;
    *(uint8_t*)0x7fff001fed34 = t343;
    *(uint8_t*)0x7fff001fed33 = t344;
    *(uint8_t*)0x7fff001fed32 = t345;
    *(uint8_t*)0x7fff001fed31 = t346;
    *(uint64_t*)0x7fff001fed30 = v3836;

    // 0x1822d8d52: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v3677;

    // 0x1822d8dc3: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v4007;

    // 0x1822d8de8: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v2892;

    // 0x1822d8e2c: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4151;

    // 0x1822d8edd: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v4360;

    // 0x1822d8ef6: mov dword ptr [rbp - 0x5c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = t347;
    *(uint32_t*)0x7fff001fedd4 = t348;

    // 0x1822d8f2c: mov qword ptr [rcx + r10], r8
    *(uint8_t*)0x1821d3bd7 = t349;
    *(uint8_t*)0x1821d3bd6 = t350;
    *(uint8_t*)0x1821d3bd5 = t351;
    *(uint8_t*)0x1821d3bd4 = t352;
    *(uint8_t*)0x1821d3bd3 = t353;
    *(uint8_t*)0x1821d3bd2 = t354;
    *(uint8_t*)0x1821d3bd1 = t355;
    *(uint64_t*)0x1821d3bd0 = v4449;

    // 0x1822d8f4c: mov dword ptr [rbp - 0x58], ecx
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd8 = t356;
    *(uint32_t*)0x7fff001fedd8 = t357;

    // 0x1822d8f85: mov qword ptr [rcx + r12], r13
    *(uint8_t*)0x1821d3bdf = t358;
    *(uint8_t*)0x1821d3bde = t359;
    *(uint8_t*)0x1821d3bdd = t360;
    *(uint8_t*)0x1821d3bdc = t361;
    *(uint8_t*)0x1821d3bdb = t362;
    *(uint8_t*)0x1821d3bda = t363;
    *(uint8_t*)0x1821d3bd9 = t364;
    *(uint64_t*)0x1821d3bd8 = v3949;

    // 0x1822d8f9f: cmp r9, rax
    *(bytes<0>*)<sym> = t365;

    // 0x1822d8fae: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x2a;
    *(uint8_t*)0x7fff001fede6 = 0xf2;
    *(uint8_t*)0x7fff001fede5 = 0xe3;
    *(uint8_t*)0x7fff001fede4 = 0x73;
    *(uint8_t*)0x7fff001fede3 = 0xe9;
    *(uint8_t*)0x7fff001fede2 = 0x83;
    *(uint8_t*)0x7fff001fede1 = 0x5d;
    *(uint64_t*)0x7fff001fede0 = v4611;

    // 0x1822d8fc3: mov dword ptr [rbp - 0x54], ecx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = t366;
    *(uint32_t*)0x7fff001feddc = t367;

    // 0x1822d8fce: and eax, r10d
    *(bytes<0>*)<sym> = t368;

    // 0x1822d8fd4: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t369;
    *(uint8_t*)0x7fff001fedf6 = t370;
    *(uint8_t*)0x7fff001fedf5 = t371;
    *(uint8_t*)0x7fff001fedf4 = t372;
    *(uint8_t*)0x7fff001fedf3 = t373;
    *(uint8_t*)0x7fff001fedf2 = t374;
    *(uint8_t*)0x7fff001fedf1 = t375;
    *(uint64_t*)0x7fff001fedf0 = v4642;

    // 0x1822d9068: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x6a;
    *(uint8_t*)0x7fff001fed7e = 0x98;
    *(uint8_t*)0x7fff001fed7d = 0xdb;
    *(uint8_t*)0x7fff001fed7c = 0xfe;
    *(uint8_t*)0x7fff001fed7b = 0xbd;
    *(uint8_t*)0x7fff001fed7a = 0x86;
    *(uint8_t*)0x7fff001fed79 = 0x5;
    *(uint64_t*)0x7fff001fed78 = v4813;

    // 0x1822d9086: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x68;
    *(uint8_t*)0x7fff001fed86 = 0x18;
    *(uint8_t*)0x7fff001fed85 = 0xaa;
    *(uint8_t*)0x7fff001fed84 = 0x2f;
    *(uint8_t*)0x7fff001fed83 = 0xb;
    *(uint8_t*)0x7fff001fed82 = 0x2c;
    *(uint8_t*)0x7fff001fed81 = 0xc;
    *(uint64_t*)0x7fff001fed80 = v4853;

    // 0x1822d909e: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v4881;

    // 0x1822d90cc: mov qword ptr [rbp - 0xc0], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4626;

    // 0x1822d9113: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x6a;
    *(uint8_t*)0x7fff001fed96 = 0x5c;
    *(uint8_t*)0x7fff001fed95 = 0x8a;
    *(uint8_t*)0x7fff001fed94 = 0x77;
    *(uint8_t*)0x7fff001fed93 = 0xe5;
    *(uint8_t*)0x7fff001fed92 = 0xb;
    *(uint8_t*)0x7fff001fed91 = 0xd1;
    *(uint64_t*)0x7fff001fed90 = v5012;

    // 0x1822d912b: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5036;

    // 0x1822d915e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x3b;
    *(uint8_t*)0x7fff001fedee = 0xe;
    *(uint8_t*)0x7fff001feded = 0x77;
    *(uint8_t*)0x7fff001fedec = 0x52;
    *(uint8_t*)0x7fff001fedeb = 0xa8;
    *(uint8_t*)0x7fff001fedea = 0x90;
    *(uint8_t*)0x7fff001fede9 = 0x31;
    *(uint64_t*)0x7fff001fede8 = v5107;

    // 0x1822d91ed: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x6e;
    *(uint8_t*)0x7fff001fedb6 = 0x62;
    *(uint8_t*)0x7fff001fedb5 = 0xb2;
    *(uint8_t*)0x7fff001fedb4 = 0x5c;
    *(uint8_t*)0x7fff001fedb3 = 0xae;
    *(uint8_t*)0x7fff001fedb2 = 0xf3;
    *(uint8_t*)0x7fff001fedb1 = 0xe5;
    *(uint64_t*)0x7fff001fedb0 = v5278;

    // 0x1822d922d: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x1e;
    *(uint8_t*)0x7fff001fedbe = 0xf5;
    *(uint8_t*)0x7fff001fedbd = 0xf7;
    *(uint8_t*)0x7fff001fedbc = 0xcd;
    *(uint8_t*)0x7fff001fedbb = 0x3a;
    *(uint8_t*)0x7fff001fedba = 0x1c;
    *(uint8_t*)0x7fff001fedb9 = 0x29;
    *(uint64_t*)0x7fff001fedb8 = v5358;

    // 0x1822d9237: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xcf;
    *(uint8_t*)0x7fff001fedae = 0x26;
    *(uint8_t*)0x7fff001fedad = 0x6c;
    *(uint8_t*)0x7fff001fedac = 0x46;
    *(uint8_t*)0x7fff001fedab = 0xbc;
    *(uint8_t*)0x7fff001fedaa = 0x6d;
    *(uint8_t*)0x7fff001feda9 = 0x66;
    *(uint64_t*)0x7fff001feda8 = v4875;

    // 0x1822d9255: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5410;

    // 0x1822d9279: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4981;

    // 0x1822d92c0: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5529;

    // 0x1822d92f6: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0xd;
    *(uint8_t*)0x7fff001fedfe = 0xe2;
    *(uint8_t*)0x7fff001fedfd = 0xf9;
    *(uint8_t*)0x7fff001fedfc = 0x15;
    *(uint8_t*)0x7fff001fedfb = 0xdc;
    *(uint8_t*)0x7fff001fedfa = 0x97;
    *(uint8_t*)0x7fff001fedf9 = 0xd;
    *(uint64_t*)0x7fff001fedf8 = v5600;

    // 0x1822d93de: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5868;

    // 0x1822d9427: cmp r9, rax
    *(bytes<0>*)<sym> = t376;

    // 0x1822d9496: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5982;

    // 0x1822d94a4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t377;
    *(uint8_t*)0x7fff001fee1e = t378;
    *(uint8_t*)0x7fff001fee1d = t379;
    *(uint8_t*)0x7fff001fee1c = t380;
    *(uint8_t*)0x7fff001fee1b = t381;
    *(uint8_t*)0x7fff001fee1a = t382;
    *(uint8_t*)0x7fff001fee19 = t383;
    *(uint64_t*)0x7fff001fee18 = v6125;

    // 0x1822d94c8: mov ecx, dword ptr [rbp - 0x5c]
    *(bytes<0>*)<sym> = t348;

    // 0x1822d94cb: or ecx, dword ptr [rbp - 0x54]
    *(bytes<0>*)<sym> = t384;

    // 0x1822d94ce: mov edx, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = t357;

    // 0x1822d94d1: or edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t385;

    // 0x1822d94d4: or ecx, edx
    *(bytes<0>*)<sym> = t386;

    // 0x1822d94fb: and edx, ecx
    *(bytes<0>*)<sym> = t387;

    // 0x1822d9509: and eax, edx
    *(bytes<0>*)<sym> = t388;

    // 0x1822d951c: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t389;
    *(uint8_t*)0x7fff001fee46 = t390;
    *(uint8_t*)0x7fff001fee45 = t391;
    *(uint8_t*)0x7fff001fee44 = t392;
    *(uint8_t*)0x7fff001fee43 = t393;
    *(uint8_t*)0x7fff001fee42 = t394;
    *(uint8_t*)0x7fff001fee41 = t395;
    *(uint64_t*)0x7fff001fee40 = v6133;

    // 0x1822d9520: mov qword ptr [r12 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t396;
    *(uint8_t*)0x7fff001fee76 = t397;
    *(uint8_t*)0x7fff001fee75 = t398;
    *(uint8_t*)0x7fff001fee74 = t399;
    *(uint8_t*)0x7fff001fee73 = t400;
    *(uint8_t*)0x7fff001fee72 = t401;
    *(uint8_t*)0x7fff001fee71 = t402;
    *(uint64_t*)0x7fff001fee70 = v6285;

    // 0x1822d9556: and edx, r11d
    *(bytes<0>*)<sym> = t403;

    // 0x1822d95a2: mov qword ptr [r12 + 0x68], r8
    *(uint8_t*)0x7fff001feeaf = t404;
    *(uint8_t*)0x7fff001feeae = t405;
    *(uint8_t*)0x7fff001feead = t406;
    *(uint8_t*)0x7fff001feeac = t407;
    *(uint8_t*)0x7fff001feeab = t408;
    *(uint8_t*)0x7fff001feeaa = t409;
    *(uint8_t*)0x7fff001feea9 = t410;
    *(uint64_t*)0x7fff001feea8 = v6466;

    // 0x1822d962c: mov qword ptr [r12 + 0x160], r10
    *(uint8_t*)0x7fff001fefa7 = t411;
    *(uint8_t*)0x7fff001fefa6 = t412;
    *(uint8_t*)0x7fff001fefa5 = t413;
    *(uint8_t*)0x7fff001fefa4 = t414;
    *(uint8_t*)0x7fff001fefa3 = t415;
    *(uint8_t*)0x7fff001fefa2 = t416;
    *(uint8_t*)0x7fff001fefa1 = t417;
    *(uint64_t*)0x7fff001fefa0 = v6663;

    // 0x1822d9680: mov qword ptr [r12 + 0x168], rdi
    *(uint8_t*)0x7fff001fefaf = t418;
    *(uint8_t*)0x7fff001fefae = t419;
    *(uint8_t*)0x7fff001fefad = t420;
    *(uint8_t*)0x7fff001fefac = t421;
    *(uint8_t*)0x7fff001fefab = t422;
    *(uint8_t*)0x7fff001fefaa = t423;
    *(uint8_t*)0x7fff001fefa9 = t424;
    *(uint64_t*)0x7fff001fefa8 = v6790;

    // 0x1822d970d: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = t425;
    *(uint8_t*)0x7fff001fefce = t426;
    *(uint8_t*)0x7fff001fefcd = t427;
    *(uint8_t*)0x7fff001fefcc = t428;
    *(uint8_t*)0x7fff001fefcb = t429;
    *(uint8_t*)0x7fff001fefca = t430;
    *(uint8_t*)0x7fff001fefc9 = t431;
    *(uint64_t*)0x7fff001fefc8 = v6950;

    // 0x1822d9745: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = 0xd0;
    *(uint8_t*)0x7fff001fefde = 0xe5;
    *(uint8_t*)0x7fff001fefdd = 0x57;
    *(uint8_t*)0x7fff001fefdc = 0x70;
    *(uint8_t*)0x7fff001fefdb = 0x97;
    *(uint8_t*)0x7fff001fefda = 0x6e;
    *(uint8_t*)0x7fff001fefd9 = 0xe5;
    *(uint64_t*)0x7fff001fefd8 = v7013;

    // 0x18222474b: call 0x18221a20d
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x82;
    *(uint8_t*)0x7fff001fee3a = 0x22;
    *(uint8_t*)0x7fff001fee39 = 0x47;
    *(uint64_t*)0x7fff001fee38 = 0x182224750;

    // 0x182224758: call 0x18005c622
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x82;
    *(uint8_t*)0x7fff001feffa = 0x22;
    *(uint8_t*)0x7fff001feff9 = 0x47;
    *(uint64_t*)0x7fff001feff8 = 0x18222475d;

    // 0x18005c622: push rsi
    *(uint8_t*)0x7fff001feff7 = t432;
    *(uint8_t*)0x7fff001feff6 = t433;
    *(uint8_t*)0x7fff001feff5 = t434;
    *(uint8_t*)0x7fff001feff4 = t435;
    *(uint8_t*)0x7fff001feff3 = t436;
    *(uint8_t*)0x7fff001feff2 = t437;
    *(uint8_t*)0x7fff001feff1 = t438;
    *(uint64_t*)0x7fff001feff0 = v7300;

    // 0x18005c623: push rdi
    *(uint8_t*)0x7fff001fefef = t439;
    *(uint8_t*)0x7fff001fefee = t440;
    *(uint8_t*)0x7fff001fefed = t441;
    *(uint8_t*)0x7fff001fefec = t442;
    *(uint8_t*)0x7fff001fefeb = t443;
    *(uint8_t*)0x7fff001fefea = t444;
    *(uint8_t*)0x7fff001fefe9 = t445;
    *(uint64_t*)0x7fff001fefe8 = v7290;

    // 0x18005c624: push rbx
    *(uint8_t*)0x7fff001fefe7 = t446;
    *(uint8_t*)0x7fff001fefe6 = t447;
    *(uint8_t*)0x7fff001fefe5 = t448;
    *(uint8_t*)0x7fff001fefe4 = t449;
    *(uint8_t*)0x7fff001fefe3 = t450;
    *(uint8_t*)0x7fff001fefe2 = t451;
    *(uint8_t*)0x7fff001fefe1 = t452;
    *(uint64_t*)0x7fff001fefe0 = v7256;

    // 0x18005c66f: test r9, r9
    *(bytes<0>*)<sym> = v7312;

    // 0x18005c692: test r9, rcx
    *(bytes<0>*)<sym> = t453;
```
