# Devirtualized pseudocode — chain driver_140458e7e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140458e7e` |
| seed | `0xdca071b108fdb21d` |
| insns_emulated | `3752` |
| expected_insns | `1042` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25a78` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1031 |
| raw mem_writes | 6351 |
| stmts after lifting | 2244 |
| constant-only writes before fold | 1130 |
| constant-only writes after fold  | 1130 |
| byte-stores coalesced | 110 |
| stmts killed by DCE | 576 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.36 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25a7a
```

## CSE common sub-expressions

```
    t1 = (v3572 * v3395)
    t2 = (v3580 & v3578)
    t3 = (v3589 & v3578)
    t4 = (v3620 >> 0x2a)
    t5 = zext<?>(v3629)
    t6 = (v3655 + 0xc)
    t7 = (v3657 & v3578)
    t8 = zext<?>(v3680)
    t9 = (v3681 << 0x2a)
   t10 = (v3689 | v3665)
   t11 = (v3703 - v3696)
   t12 = zext<?>(v3873)
   t13 = (v3902 & v3578)
   t14 = concat(0x0, (((~(v3920) & ~(v3924)) == 1) ? 0x1 : 0x0))
   t15 = (v3928 + 0xc)
   t16 = (v3930 & v3578)
   t17 = zext<?>(v3953)
   t18 = (v3954 << 0x2a)
   t19 = (v3962 | v3938)
   t20 = (v4030 - v3969)
   t21 = (v4406 - v4408)
   t22 = (v4382 - v4418)
   t23 = (v4396 + v4422)
   t24 = (v4418 + v4408)
   t25 = (v4540 - v4404)
   t26 = (v4550 - v4533)
   t27 = (v4562 + v4554)
   t28 = concat(extract<63:8>(v4554), 0x0)
   t29 = concat(extract<63:8>(v4554), 0x1)
   t30 = (v4533 + v4404)
   t31 = (v4587 + v4583)
   t32 = (v4552 - v4605)
   t33 = (v4620 + v4612)
   t34 = (v4638 ^ v4634)
   t35 = (v4640 * v4634)
   t36 = (v4651 >> 0x3c)
   t37 = (v4660 >> 0x20)
   t38 = (v4662 >> (zext<64>(extract<7:0>(v4653)) & 0x3f))
   t39 = (v4605 + v4404)
   t40 = (v4676 + v4630)
   t41 = (v4669 ^ v4647)
   t42 = (v4692 * v4634)
   t43 = (v4707 ^ v4705)
   t44 = (v4709 * v4705)
   t45 = (v4720 >> 0x3c)
   t46 = (v4729 >> 0x20)
   t47 = (v4731 >> (zext<64>(extract<7:0>(v4722)) & 0x3f))
   t48 = (v4747 ^ v4745)
   t49 = (v4749 * v4745)
   t50 = (v4760 >> 0x3c)
   t51 = (v4769 >> 0x20)
   t52 = (v4771 >> (zext<64>(extract<7:0>(v4762)) & 0x3f))
   t53 = (v4738 ^ v4716)
   t54 = (v4785 * v4705)
   t55 = (v4778 ^ v4756)
   t56 = (v4796 * v4745)
   t57 = (v4803 ^ v4792)
   t58 = (v4814 ^ v4807)
   t59 = (v4825 ^ v4823)
   t60 = (v4827 * v4823)
   t61 = (v4838 >> 0x3c)
   t62 = (v4847 >> 0x20)
   t63 = (v4849 >> (zext<64>(extract<7:0>(v4840)) & 0x3f))
   t64 = (v4856 ^ v4834)
   t65 = (v4863 * v4823)
   t66 = (v4870 ^ v4792)
   t67 = (v4881 ^ v4874)
   t68 = (v4703 ^ v4792)
   t69 = (v4948 + v4930)
   t70 = (v4890 | v4816)
   t71 = concat(0x0, ((v4970 == 1) ? 0x1 : 0x0))
   t72 = (v4987 ^ v4985)
   t73 = (v4989 * v4985)
   t74 = (v5000 >> 0x3c)
   t75 = (v5009 >> 0x20)
   t76 = (v5011 >> (zext<64>(extract<7:0>(v5002)) & 0x3f))
   t77 = (v5018 ^ v4996)
   t78 = (v5025 * v4985)
   t79 = (v5032 ^ v4792)
   t80 = (v5043 ^ v5036)
   t81 = concat(0x0, ((v5050 == 1) ? 0x1 : 0x0))
   t82 = zext<?>(v5067)
   t83 = (v5092 ^ v5088)
   t84 = (v5094 * v5088)
   t85 = (v5105 >> 0x3c)
   t86 = (v5114 >> 0x20)
   t87 = (v5116 >> (zext<64>(extract<7:0>(v5107)) & 0x3f))
   t88 = (v5123 ^ v5101)
   t89 = (v5139 ^ v5137)
   t90 = (v5141 * v5137)
   t91 = (v5152 >> 0x3c)
   t92 = (v5161 >> 0x20)
   t93 = (v5163 >> (zext<64>(extract<7:0>(v5154)) & 0x3f))
   t94 = (v5130 * v5088)
   t95 = (v5170 ^ v5148)
   t96 = (v5181 * v5137)
   t97 = (v5188 ^ v5177)
   t98 = (v5201 ^ v5199)
   t99 = (v5203 * v5199)
  t100 = (v5214 >> 0x3c)
  t101 = (v5223 >> 0x20)
  t102 = (v5225 >> (zext<64>(extract<7:0>(v5216)) & 0x3f))
  t103 = (v5239 ^ v5192)
  t104 = (v5232 ^ v5210)
  t105 = (v5261 * v5199)
  t106 = (v5268 ^ v5177)
  t107 = (v5279 ^ v5272)
  t108 = (v4950 * v5075)
  t109 = (v5281 | v5248)
  t110 = concat(0x0, ((v5315 == 1) ? 0x1 : 0x0))
  t111 = (v5321 ^ v5319)
  t112 = (v5323 * v5319)
  t113 = (v5334 >> 0x3c)
  t114 = (v5343 >> 0x20)
  t115 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
  t116 = (v5352 ^ v5330)
  t117 = (v5368 * v5319)
  t118 = (v5375 ^ v5177)
  t119 = (v5386 ^ v5379)
  t120 = concat(0x0, ((v5400 == 1) ? 0x1 : 0x0))
  t121 = (v5419 ^ v5417)
  t122 = (v5421 * v5417)
  t123 = (v5432 >> 0x3c)
  t124 = (v5441 >> 0x20)
  t125 = (v5443 >> (zext<64>(extract<7:0>(v5434)) & 0x3f))
  t126 = zext<?>(v5457)
  t127 = (v5450 ^ v5428)
  t128 = (v5476 * v5417)
  t129 = (v5483 ^ v5177)
  t130 = (v5505 - v5299)
  t131 = (v5515 + v5507)
  t132 = (v5529 ^ v5525)
  t133 = (v5531 * v5525)
  t134 = (v5542 >> 0x3c)
  t135 = (v5551 >> 0x20)
  t136 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
  t137 = (v5517 * v5458)
  t138 = (v5567 + v5299)
  t139 = (v5560 ^ v5538)
  t140 = (v5579 * v5525)
  t141 = (v5592 ^ v5590)
  t142 = (v5594 * v5590)
  t143 = (v5605 >> 0x3c)
  t144 = (v5614 >> 0x20)
  t145 = (v5616 >> (zext<64>(extract<7:0>(v5607)) & 0x3f))
  t146 = (v5623 ^ v5601)
  t147 = (v5630 * v5590)
  t148 = (v5637 ^ v5586)
  t149 = (v5650 ^ v5648)
  t150 = (v5652 * v5648)
  t151 = (v5663 >> 0x3c)
  t152 = (v5672 >> 0x20)
  t153 = (v5674 >> (zext<64>(extract<7:0>(v5665)) & 0x3f))
  t154 = (v5688 ^ v5641)
  t155 = (v5681 ^ v5659)
  t156 = (v5697 * v5648)
  t157 = (v5704 ^ v5586)
  t158 = (v5715 ^ v5708)
  t159 = (v5717 | v5690)
  t160 = (v5733 ^ v5731)
  t161 = (v5735 * v5731)
  t162 = (v5746 >> 0x3c)
  t163 = (v5755 >> 0x20)
  t164 = (v5757 >> (zext<64>(extract<7:0>(v5748)) & 0x3f))
  t165 = (v5764 ^ v5742)
  t166 = (v5771 * v5731)
  t167 = (v5778 ^ v5586)
  t168 = (v5789 ^ v5782)
  t169 = (v5820 - v5571)
  t170 = (v5791 | v5724)
  t171 = concat(0x0, ((v5846 == 1) ? 0x1 : 0x0))
  t172 = (v5854 ^ v5852)
  t173 = (v5856 * v5852)
  t174 = (v5867 >> 0x3c)
  t175 = (v5876 >> 0x20)
  t176 = (v5878 >> (zext<64>(extract<7:0>(v5869)) & 0x3f))
  t177 = zext<?>(v5899)
  t178 = (v5885 ^ v5863)
  t179 = (v5920 * v5852)
  t180 = (v5927 ^ v5586)
  t181 = (v5931 - v5571)
  t182 = (v5938 - v5830)
  t183 = (v5996 + v5946)
  t184 = (v5998 * v5907)
  t185 = (v5571 + v6183)
  t186 = (v5830 + v6179)
  t187 = (v6185 + v6187)
  t188 = (v6187 + v5571)
  t189 = (v6216 - v6208)
  t190 = (v6189 + v6239)
  t191 = concat(extract<63:8>(v5907), 0x0)
  t192 = (v6423 - v5571)
  t193 = (v6425 - v5830)
  t194 = (v6433 - v6179)
  t195 = (v6441 - v6239)
  t196 = (v6457 + v6449)
  t197 = (v6239 + v6208)
  t198 = (v6504 - v6496)
  t199 = (v6539 * v6541)
  t200 = (v6543 + v6547)
  t201 = (v6557 | v5068)
  t202 = (v6549 * v6559)
  t203 = (v6547 - v6566)
  t204 = (v6606 - v6541)
  t205 = (v6616 * v6541)
  t206 = (v6566 + v6541)
  t207 = (v6652 | v5802)
  t208 = (v6640 + v6598)
  t209 = (v6598 * v6654)
  t210 = (v6624 - v6669)
  t211 = (v6632 - v6669)
  t212 = (v6661 - v6669)
  t213 = (v6644 + v6669)
  t214 = (v6681 - v6707)
  t215 = (v6689 - v6707)
  t216 = (v6697 + v6707)
  t217 = (v6755 + v6747)
  t218 = -(v6787)
  t219 = (v6777 * v6787)
  t220 = (v6787 + v6797)
  t221 = (v6801 - v6797)
  t222 = (v6809 - v6797)
  t223 = -(v6942)
  t224 = (v6934 * v6942)
  t225 = (v6942 + v6952)
  t226 = (v6956 - v6952)
  t227 = (v6964 - v6952)
  t228 = (v7311 | v5241)
  t229 = (v7313 | v5281)
  t230 = concat(0x0, ((v7332 == 0) ? 0x1 : 0x0))
  t231 = (v7343 | v4965)
  t232 = concat(0x0, ((v7350 == 0) ? 0x1 : 0x0))
  t233 = zext<?>(v7424)
  t234 = (v7436 | v6654)
  t235 = (v7443 | v7425)
  t236 = (v7464 * v7457)
  t237 = (v7470 + v7466)
  t238 = -(v7505)
  t239 = (v7495 * v7505)
  t240 = (v7505 + v7515)
  t241 = (v7519 - v7515)
  t242 = (v7527 - v7515)
  t243 = -(v7608)
  t244 = (v7598 * v7608)
  t245 = (v7608 + v7618)
  t246 = (v7622 - v7618)
  t247 = (v7630 - v7618)
  t248 = (v7701 + v4930)
  t249 = (v7703 * v7711)
  t250 = (v7717 - v7713)
  t251 = (v7727 + v7719)
  t252 = (v7729 * v7737)
  t253 = (v7739 + v7713)
  t254 = (v7751 - v7743)
  t255 = (v7763 + v7743)
  t256 = (v6416 - v7767)
  t257 = (v7783 + v7775)
  t258 = (v7805 - v7797)
  t259 = (v7797 + v3382)
  t260 = (v7823 + v7815)
  t261 = (v7856 * v7711)
  t262 = (v7862 * v7711)
  t263 = (v7868 + v7864)
  t264 = (v7870 * v7737)
  t265 = (v7864 - v7878)
  t266 = (v7890 + v7882)
  t267 = (v7882 - v7900)
  t268 = (v7912 + v7904)
  t269 = (v7914 * v5900)
  t270 = (v7904 - v7922)
  t271 = (v7934 + v7926)
  t272 = (v7926 - v7944)
  t273 = (v7963 + v7955)
  t274 = (v7858 + v3041)
  t275 = (v7977 + v7878)
  t276 = (v7985 + v7900)
  t277 = (v7993 + v7922)
  t278 = (v8001 + v7944)
  t279 = (v8025 + v8017)
  t280 = (v8027 + v7354)
  t281 = (v8209 * v8207)
  t282 = (v8215 >> 0x20)
  t283 = (v8224 >> 0x3c)
  t284 = (v8217 >> (zext<64>(extract<7:0>(v8226)) & 0x3f))
  t285 = (v8233 ^ v8211)
  t286 = (v8242 * v8207)
  t287 = (v8249 ^ v8203)
  t288 = (v8205 << 0x30)
  t289 = (v8260 | v8099)
  t290 = (v8274 * v8253)
  t291 = -(v8276)
  t292 = (v8292 * v8253)
  t293 = (v8298 ^ v8203)
  t294 = (v8300 ^ v8294)
  t295 = (v8314 * v8253)
  t296 = (v8320 - v8316)
  t297 = extract<63:56>(v2048)
  t298 = extract<55:48>(v2048)
  t299 = extract<47:40>(v2048)
  t300 = extract<39:32>(v2048)
  t301 = extract<31:24>(v2048)
  t302 = extract<23:16>(v2048)
  t303 = extract<15:8>(v2048)
  t304 = extract<63:56>(v2050)
  t305 = extract<55:48>(v2050)
  t306 = extract<47:40>(v2050)
  t307 = extract<39:32>(v2050)
  t308 = extract<31:24>(v2050)
  t309 = extract<23:16>(v2050)
  t310 = extract<15:8>(v2050)
  t311 = extract<63:56>(v2054)
  t312 = extract<55:48>(v2054)
  t313 = extract<47:40>(v2054)
  t314 = extract<39:32>(v2054)
  t315 = extract<31:24>(v2054)
  t316 = extract<23:16>(v2054)
  t317 = extract<15:8>(v2054)
  t318 = extract<63:56>(v2058)
  t319 = extract<55:48>(v2058)
  t320 = extract<47:40>(v2058)
  t321 = extract<39:32>(v2058)
  t322 = extract<31:24>(v2058)
  t323 = extract<23:16>(v2058)
  t324 = extract<15:8>(v2058)
  t325 = extract<63:56>(v2056)
  t326 = extract<55:48>(v2056)
  t327 = extract<47:40>(v2056)
  t328 = extract<39:32>(v2056)
  t329 = extract<31:24>(v2056)
  t330 = extract<23:16>(v2056)
  t331 = extract<15:8>(v2056)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2053)
  t340 = extract<55:48>(v2053)
  t341 = extract<47:40>(v2053)
  t342 = extract<39:32>(v2053)
  t343 = extract<31:24>(v2053)
  t344 = extract<23:16>(v2053)
  t345 = extract<15:8>(v2053)
  t346 = extract<63:56>(v2055)
  t347 = extract<55:48>(v2055)
  t348 = extract<47:40>(v2055)
  t349 = extract<39:32>(v2055)
  t350 = extract<31:24>(v2055)
  t351 = extract<23:16>(v2055)
  t352 = extract<15:8>(v2055)
  t353 = extract<63:56>(v2057)
  t354 = extract<55:48>(v2057)
  t355 = extract<47:40>(v2057)
  t356 = extract<39:32>(v2057)
  t357 = extract<31:24>(v2057)
  t358 = extract<23:16>(v2057)
  t359 = extract<15:8>(v2057)
  t360 = extract<63:56>(v2403)
  t361 = extract<55:48>(v2403)
  t362 = extract<47:40>(v2403)
  t363 = extract<39:32>(v2403)
  t364 = extract<31:24>(v2403)
  t365 = extract<23:16>(v2403)
  t366 = extract<15:8>(v2403)
  t367 = extract<63:56>(v2059)
  t368 = extract<55:48>(v2059)
  t369 = extract<47:40>(v2059)
  t370 = extract<39:32>(v2059)
  t371 = extract<31:24>(v2059)
  t372 = extract<23:16>(v2059)
  t373 = extract<15:8>(v2059)
  t374 = extract<63:56>(v2049)
  t375 = extract<55:48>(v2049)
  t376 = extract<47:40>(v2049)
  t377 = extract<39:32>(v2049)
  t378 = extract<31:24>(v2049)
  t379 = extract<23:16>(v2049)
  t380 = extract<15:8>(v2049)
  t381 = extract<63:56>(v3395)
  t382 = extract<55:48>(v3395)
  t383 = extract<47:40>(v3395)
  t384 = extract<39:32>(v3395)
  t385 = extract<31:24>(v3395)
  t386 = extract<23:16>(v3395)
  t387 = extract<15:8>(v3395)
  t388 = extract<63:56>(v3408)
  t389 = extract<55:48>(v3408)
  t390 = extract<47:40>(v3408)
  t391 = extract<39:32>(v3408)
  t392 = extract<31:24>(v3408)
  t393 = extract<23:16>(v3408)
  t394 = extract<15:8>(v3408)
  t395 = extract<63:56>(v3421)
  t396 = extract<55:48>(v3421)
  t397 = extract<47:40>(v3421)
  t398 = extract<39:32>(v3421)
  t399 = extract<31:24>(v3421)
  t400 = extract<23:16>(v3421)
  t401 = extract<15:8>(v3421)
  t402 = extract<63:56>(v3434)
  t403 = extract<55:48>(v3434)
  t404 = extract<47:40>(v3434)
  t405 = extract<39:32>(v3434)
  t406 = extract<31:24>(v3434)
  t407 = extract<23:16>(v3434)
  t408 = extract<15:8>(v3434)
  t409 = extract<63:56>(v3447)
  t410 = extract<55:48>(v3447)
  t411 = extract<47:40>(v3447)
  t412 = extract<39:32>(v3447)
  t413 = extract<31:24>(v3447)
  t414 = extract<23:16>(v3447)
  t415 = extract<15:8>(v3447)
  t416 = extract<63:56>(v3460)
  t417 = extract<55:48>(v3460)
  t418 = extract<47:40>(v3460)
  t419 = extract<39:32>(v3460)
  t420 = extract<31:24>(v3460)
  t421 = extract<23:16>(v3460)
  t422 = extract<15:8>(v3460)
  t423 = extract<63:56>(v3473)
  t424 = extract<55:48>(v3473)
  t425 = extract<47:40>(v3473)
  t426 = extract<39:32>(v3473)
  t427 = extract<31:24>(v3473)
  t428 = extract<23:16>(v3473)
  t429 = extract<15:8>(v3473)
  t430 = extract<63:56>(v3499)
  t431 = extract<55:48>(v3499)
  t432 = extract<47:40>(v3499)
  t433 = extract<39:32>(v3499)
  t434 = extract<31:24>(v3499)
  t435 = extract<23:16>(v3499)
  t436 = extract<15:8>(v3499)
  t437 = extract<63:56>(v3512)
  t438 = extract<55:48>(v3512)
  t439 = extract<47:40>(v3512)
  t440 = extract<39:32>(v3512)
  t441 = extract<31:24>(v3512)
  t442 = extract<23:16>(v3512)
  t443 = extract<15:8>(v3512)
  t444 = extract<31:0>(v3622)
  t445 = (v3665 - 0xc)
  t446 = (v3629 + zext<?>(v3674))
  t447 = extract<63:56>(v3574)
  t448 = extract<55:48>(v3574)
  t449 = extract<47:40>(v3574)
  t450 = extract<39:32>(v3574)
  t451 = extract<31:24>(v3574)
  t452 = extract<23:16>(v3574)
  t453 = extract<15:8>(v3574)
  t454 = -(v3904)
  t455 = (v3938 - 0xc)
  t456 = ((extract<31:0>(v3926) + v3873) + zext<?>(v3947))
  t457 = extract<63:56>(v4930)
  t458 = extract<55:48>(v4930)
  t459 = extract<47:40>(v4930)
  t460 = extract<39:32>(v4930)
  t461 = extract<31:24>(v4930)
  t462 = extract<23:16>(v4930)
  t463 = extract<15:8>(v4930)
  t464 = extract<63:56>(v4965)
  t465 = extract<55:48>(v4965)
  t466 = extract<47:40>(v4965)
  t467 = extract<39:32>(v4965)
  t468 = extract<31:24>(v4965)
  t469 = extract<23:16>(v4965)
  t470 = extract<15:8>(v4965)
  t471 = extract<63:56>(v5045)
  t472 = extract<55:48>(v5045)
  t473 = extract<47:40>(v5045)
  t474 = extract<39:32>(v5045)
  t475 = extract<31:24>(v5045)
  t476 = extract<23:16>(v5045)
  t477 = extract<15:8>(v5045)
  t478 = (extract<31:0>(v5065) & extract<31:0>(v4983))
  t479 = extract<63:56>(v5068)
  t480 = extract<55:48>(v5068)
  t481 = extract<47:40>(v5068)
  t482 = extract<39:32>(v5068)
  t483 = extract<31:24>(v5067)
  t484 = extract<23:16>(v5067)
  t485 = extract<15:8>(v5067)
  t486 = extract<63:56>(v5241)
  t487 = extract<55:48>(v5241)
  t488 = extract<47:40>(v5241)
  t489 = extract<39:32>(v5241)
  t490 = extract<31:24>(v5241)
  t491 = extract<23:16>(v5241)
  t492 = extract<15:8>(v5241)
  t493 = extract<63:56>(v5281)
  t494 = extract<55:48>(v5281)
  t495 = extract<47:40>(v5281)
  t496 = extract<39:32>(v5281)
  t497 = extract<31:24>(v5281)
  t498 = extract<23:16>(v5281)
  t499 = extract<15:8>(v5281)
  t500 = extract<63:56>(v5395)
  t501 = extract<55:48>(v5395)
  t502 = extract<47:40>(v5395)
  t503 = extract<39:32>(v5395)
  t504 = extract<31:24>(v5395)
  t505 = extract<23:16>(v5395)
  t506 = extract<15:8>(v5395)
  t507 = (extract<31:0>(v5415) & extract<31:0>(v5317))
  t508 = extract<63:56>(v5458)
  t509 = extract<55:48>(v5458)
  t510 = extract<47:40>(v5458)
  t511 = extract<39:32>(v5458)
  t512 = extract<31:24>(v5457)
  t513 = extract<23:16>(v5457)
  t514 = extract<15:8>(v5457)
  t515 = extract<63:56>(v5487)
  t516 = extract<55:48>(v5487)
  t517 = extract<47:40>(v5487)
  t518 = extract<39:32>(v5487)
  t519 = extract<31:24>(v5487)
  t520 = extract<23:16>(v5487)
  t521 = extract<15:8>(v5487)
  t522 = (extract<31:0>(v5850) & 0x1)
  t523 = extract<63:56>(v5900)
  t524 = extract<55:48>(v5900)
  t525 = extract<47:40>(v5900)
  t526 = extract<39:32>(v5900)
  t527 = extract<31:24>(v5899)
  t528 = extract<23:16>(v5899)
  t529 = extract<15:8>(v5899)
  t530 = extract<63:56>(v6520)
  t531 = extract<55:48>(v6520)
  t532 = extract<47:40>(v6520)
  t533 = extract<39:32>(v6520)
  t534 = extract<31:24>(v6520)
  t535 = extract<23:16>(v6520)
  t536 = extract<15:8>(v6520)
  t537 = extract<63:56>(v7354)
  t538 = extract<55:48>(v7354)
  t539 = extract<47:40>(v7354)
  t540 = extract<39:32>(v7354)
  t541 = extract<31:24>(v7354)
  t542 = extract<23:16>(v7354)
  t543 = extract<15:8>(v7354)
  t544 = extract<63:56>(v6769)
  t545 = extract<55:48>(v6769)
  t546 = extract<47:40>(v6769)
  t547 = extract<39:32>(v6769)
  t548 = extract<31:24>(v6769)
  t549 = extract<23:16>(v6769)
  t550 = extract<15:8>(v6769)
  t551 = extract<63:56>(v6861)
  t552 = extract<55:48>(v6861)
  t553 = extract<47:40>(v6861)
  t554 = extract<39:32>(v6861)
  t555 = extract<31:24>(v6861)
  t556 = extract<23:16>(v6861)
  t557 = extract<15:8>(v6861)
  t558 = extract<63:56>(v7016)
  t559 = extract<55:48>(v7016)
  t560 = extract<47:40>(v7016)
  t561 = extract<39:32>(v7016)
  t562 = extract<31:24>(v7016)
  t563 = extract<23:16>(v7016)
  t564 = extract<15:8>(v7016)
  t565 = (extract<31:0>(v7422) & extract<31:0>(v7334))
  t566 = extract<63:56>(v7579)
  t567 = extract<55:48>(v7579)
  t568 = extract<47:40>(v7579)
  t569 = extract<39:32>(v7579)
  t570 = extract<31:24>(v7579)
  t571 = extract<23:16>(v7579)
  t572 = extract<15:8>(v7579)
  t573 = extract<63:56>(v7682)
  t574 = extract<55:48>(v7682)
  t575 = extract<47:40>(v7682)
  t576 = extract<39:32>(v7682)
  t577 = extract<31:24>(v7682)
  t578 = extract<23:16>(v7682)
  t579 = extract<15:8>(v7682)
  t580 = extract<63:56>(v7837)
  t581 = extract<55:48>(v7837)
  t582 = extract<47:40>(v7837)
  t583 = extract<39:32>(v7837)
  t584 = extract<31:24>(v7837)
  t585 = extract<23:16>(v7837)
  t586 = extract<15:8>(v7837)
  t587 = extract<63:56>(v8081)
  t588 = extract<55:48>(v8081)
  t589 = extract<47:40>(v8081)
  t590 = extract<39:32>(v8081)
  t591 = extract<31:24>(v8081)
  t592 = extract<23:16>(v8081)
  t593 = extract<15:8>(v8081)
  t594 = extract<63:56>(v8089)
  t595 = extract<55:48>(v8089)
  t596 = extract<47:40>(v8089)
  t597 = extract<39:32>(v8089)
  t598 = extract<31:24>(v8089)
  t599 = extract<23:16>(v8089)
  t600 = extract<15:8>(v8089)
  t601 = extract<63:56>(v8121)
  t602 = extract<55:48>(v8121)
  t603 = extract<47:40>(v8121)
  t604 = extract<39:32>(v8121)
  t605 = extract<31:24>(v8121)
  t606 = extract<23:16>(v8121)
  t607 = extract<15:8>(v8121)
  t608 = extract<63:56>(v8119)
  t609 = extract<55:48>(v8119)
  t610 = extract<47:40>(v8119)
  t611 = extract<39:32>(v8119)
  t612 = extract<31:24>(v8119)
  t613 = extract<23:16>(v8119)
  t614 = extract<15:8>(v8119)
  t615 = extract<7:0>(v8267)
  t616 = (0x2 * extract<7:0>(v8267))
  t617 = (0x3 * extract<7:0>(v8267))
  t618 = (0x4 * extract<7:0>(v8267))
  t619 = (0x5 * extract<7:0>(v8267))
  t620 = (0x6 * extract<7:0>(v8267))
  t621 = (0x7 * extract<7:0>(v8267))
  t622 = (0x8 * extract<7:0>(v8267))
  t623 = (0x9 * extract<7:0>(v8267))
  t624 = (0xa * extract<7:0>(v8267))
  t625 = (0xb * extract<7:0>(v8267))
  t626 = (0xc * extract<7:0>(v8267))
  t627 = (0xd * extract<7:0>(v8267))
  t628 = (0xe * extract<7:0>(v8267))
  t629 = (0xf * extract<7:0>(v8267))
  t630 = (0x10 * extract<7:0>(v8267))
  t631 = (0x11 * extract<7:0>(v8267))
  t632 = (0x12 * extract<7:0>(v8267))
  t633 = (0x13 * extract<7:0>(v8267))
  t634 = (0x14 * extract<7:0>(v8267))
  t635 = (0x15 * extract<7:0>(v8267))
  t636 = (0x16 * extract<7:0>(v8267))
  t637 = (0x17 * extract<7:0>(v8267))
  t638 = (0x18 * extract<7:0>(v8267))
  t639 = (0x19 * extract<7:0>(v8267))
  t640 = (0x1a * extract<7:0>(v8267))
  t641 = (0x1b * extract<7:0>(v8267))
  t642 = (0x1c * extract<7:0>(v8267))
  t643 = (0x1d * extract<7:0>(v8267))
  t644 = (0x1e * extract<7:0>(v8267))
  t645 = (0x1f * extract<7:0>(v8267))
  t646 = (0x20 * extract<7:0>(v8267))
  t647 = (0x21 * extract<7:0>(v8267))
  t648 = (0x22 * extract<7:0>(v8267))
  t649 = (0x23 * extract<7:0>(v8267))
  t650 = (0x24 * extract<7:0>(v8267))
  t651 = (0x25 * extract<7:0>(v8267))
  t652 = (0x26 * extract<7:0>(v8267))
  t653 = (0x27 * extract<7:0>(v8267))
  t654 = (0x28 * extract<7:0>(v8267))
  t655 = (0x29 * extract<7:0>(v8267))
  t656 = (0x2a * extract<7:0>(v8267))
  t657 = (0x2b * extract<7:0>(v8267))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14231a4c4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14125a56a: mov rbp, rsp
    rbp = v2770;

    // 0x14125a574: mov r15, r12
    r15 = v2673;

    // 0x14125a577: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x14125a583: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x14125a58f: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x14125a5ce: mov rdx, r9
    rdx = v2864;

    // 0x14125a5d4: mov rcx, rdx
    rcx = v2868;

    // 0x14125a5d7: mov r8, rdx
    r8 = v2868;

    // 0x14125a5f2: mov rcx, r11
    rcx = v2794;

    // 0x14125a5fb: mov r11, rcx
    r11 = v2913;

    // 0x14125a616: add r12, rdx
    r12 = v2944;

    // 0x14125a626: mov rcx, r8
    rcx = v2878;

    // 0x14125a64d: mov r14, rsi
    r14 = v2952;

    // 0x14125a650: add r8, rdx
    r8 = v3010;

    // 0x14125a660: mov rdx, qword ptr [r15 + 0xc0]
    rdx = v2390;

    // 0x14125a66a: mov rcx, r9
    rcx = v3043;

    // 0x14125a67d: mov rcx, rdx
    rcx = v3041;

    // 0x14125a680: mov r11, rdx
    r11 = v3041;

    // 0x14125a6a1: add rdx, rsi
    rdx = v3104;

    // 0x14125a6a8: imul r12, rbx
    r12 = v2963;

    // 0x14125a6ac: imul r8, rbx
    r8 = v3024;

    // 0x14125a6b0: imul rdx, rbx
    rdx = v3116;

    // 0x14125a6ed: mov rax, r13
    rax = v2909;

    // 0x14125a6f0: mov r13, qword ptr [rbp - 0x60]
    r13 = v2794;

    // 0x14125a6f7: mov rsi, rax
    rsi = v3215;

    // 0x14125a727: mov r9, r11
    r9 = v3073;

    // 0x14125a73b: add r9, r10
    r9 = v3303;

    // 0x14125a73e: imul rcx, rdi
    rcx = v3235;

    // 0x14125a758: mov r11, qword ptr [rbp - 0x18]
    r11 = v2853;

    // 0x14125a75c: imul rsi, r11
    rsi = v3333;

    // 0x14125a76a: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x14125a774: mov rsi, qword ptr [r15 + 8]
    rsi = v2048;

    // 0x14125a77f: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x14125a78a: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x14125a792: mov rcx, qword ptr [r15 + 0x88]
    rcx = v2058;

    // 0x14125a79d: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x14125a7ab: mov rcx, qword ptr [r15 + 0xf8]
    rcx = v2053;

    // 0x14125a7b6: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x14125a7d2: mov rcx, qword ptr [r15 + 0x150]
    rcx = v2403;

    // 0x14125a7e0: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x14125a82c: imul rdx, rsi
    rdx = t1;

    // 0x14125a83a: mov rcx, rdx
    rcx = v3574;

    // 0x14125a83d: and rcx, rbx
    rcx = t2;

    // 0x14125a840: lea rsi, [r8 + rdx]
    rsi = v3574;

    // 0x14125a844: and rsi, rbx
    rsi = t3;

    // 0x14125a847: mov rdi, r8
    rdi = v3568;

    // 0x14125a84a: mov r9, r8
    r9 = v3568;

    // 0x14125a858: mov r8, rdx
    r8 = v3574;

    // 0x14125a85b: shr r8, 0x2a
    r8 = t4;

    // 0x14125a85f: add edi, r8d
    rdi = t5;

    // 0x14125a86c: lea rcx, [r9 + rdx]
    rcx = v3574;

    // 0x14125a870: add rcx, 0xc
    rcx = t6;

    // 0x14125a874: and rcx, rbx
    rcx = t7;

    // 0x14125a87b: adc r10d, edi
    r10 = t8;

    // 0x14125a87e: shl r10, 0x2a
    r10 = t9;

    // 0x14125a882: or r10, rcx
    r10 = t10;

    // 0x14125a885: mov rcx, r15
    rcx = v3525;

    // 0x14125a888: sub rcx, r10
    rcx = t11;

    // 0x14125a88b: mov r9, qword ptr [rbp - 0x10]
    r9 = v3198;

    // 0x14125a88f: imul rcx, r9
    rcx = v3705;

    // 0x14125a8a1: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2820;

    // 0x14125a8c5: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2868;

    // 0x14125a8e0: add rax, r10
    rax = v3783;

    // 0x14125a8e3: imul rsi, r9
    rsi = v3742;

    // 0x14125a8fd: imul rdi, r11
    rdi = v3813;

    // 0x14125a916: mov rax, rdi
    rax = v3851;

    // 0x14125a91d: add eax, r8d
    rax = t12;

    // 0x14125a920: mov rcx, rdi
    rcx = v3851;

    // 0x14125a92a: lea rsi, [rdi + rdx]
    rsi = v3574;

    // 0x14125a92e: and rsi, rbx
    rsi = t13;

    // 0x14125a937: seta r13b
    r13 = t14;

    // 0x14125a93b: lea rcx, [rdi + rdx]
    rcx = v3574;

    // 0x14125a93f: add rcx, 0xc
    rcx = t15;

    // 0x14125a943: and rcx, rbx
    rcx = t16;

    // 0x14125a94a: adc r13d, eax
    r13 = t17;

    // 0x14125a94d: shl r13, 0x2a
    r13 = t18;

    // 0x14125a951: or r13, rcx
    r13 = t19;

    // 0x14125a989: sub r10, r13
    r10 = t20;

    // 0x14125a98c: imul r10, r9
    r10 = v4032;

    // 0x14125aa3c: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2820;

    // 0x14125aa43: mov rax, qword ptr [rbp - 0x20]
    rax = v2868;

    // 0x14125aa6a: add rax, rcx
    rax = v4394;

    // 0x14125aa6d: mov r9, qword ptr [rbp - 0x50]
    r9 = v3421;

    // 0x14125aa71: mov rcx, r9
    rcx = v4404;

    // 0x14125aa78: sub rcx, r8
    rcx = t21;

    // 0x14125aa7b: imul rcx, qword ptr [rbp - 0x10]
    rcx = v4410;

    // 0x14125aa80: sub rdx, rcx
    rdx = t22;

    // 0x14125aa83: add rax, rdx
    rax = t23;

    // 0x14125aac4: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2853;

    // 0x14125aac8: imul rdi, rdx
    rdi = v4474;

    // 0x14125aacf: add rcx, r8
    rcx = t24;

    // 0x14125aad2: imul rax, rdx
    rax = v4430;

    // 0x14125aad6: mov rdi, rdx
    rdi = v4492;

    // 0x14125aaea: mov rcx, r8
    rcx = v4408;

    // 0x14125aaed: sub rcx, r9
    rcx = t25;

    // 0x14125aaf0: mov rax, rcx
    rax = v4542;

    // 0x14125aaf3: mov r8, rcx
    r8 = v4542;

    // 0x14125aaf6: sub rax, rdx
    rax = t26;

    // 0x14125ab03: add rcx, rax
    rcx = t27;

    // 0x14125ab06: mov al, byte ptr [rbp - 0x38]
    rax = t28;

    // 0x14125ab09: or al, dil
    rax = t29;

    // 0x14125ab0f: imul rcx, rsi
    rcx = v4564;

    // 0x14125ab13: add rdx, r9
    rdx = t30;

    // 0x14125ab16: add rdx, rcx
    rdx = t31;

    // 0x14125ab26: sub r8, r13
    r8 = t32;

    // 0x14125ab33: add rax, r8
    rax = t33;

    // 0x14125ab36: imul rax, rsi
    rax = v4622;

    // 0x14125ab44: mov r15, qword ptr [rbp - 0x48]
    r15 = v3574;

    // 0x14125ab48: mov rdi, r15
    rdi = v4636;

    // 0x14125ab4b: xor rdi, rsi
    rdi = t34;

    // 0x14125ab4e: imul rdi, rsi
    rdi = t35;

    // 0x14125ab52: mov rcx, rdi
    rcx = v4647;

    // 0x14125ab55: shr rcx, 0x3c
    rcx = t36;

    // 0x14125ab59: mov r8, rdi
    r8 = v4647;

    // 0x14125ab5c: shr r8, 0x20
    r8 = t37;

    // 0x14125ab60: shr r8, cl
    r8 = t38;

    // 0x14125ab63: add r13, r9
    r13 = t39;

    // 0x14125ab66: add r13, rax
    r13 = t40;

    // 0x14125ab69: xor r8, rdi
    r8 = t41;

    // 0x14125ab6c: imul r8, rsi
    r8 = t42;

    // 0x14125ab70: mov r10, r8
    r10 = v4699;

    // 0x14125ab7d: mov rsi, r15
    rsi = v4636;

    // 0x14125ab80: xor rsi, rax
    rsi = t43;

    // 0x14125ab83: imul rsi, rax
    rsi = t44;

    // 0x14125ab87: mov rcx, rsi
    rcx = v4716;

    // 0x14125ab8a: shr rcx, 0x3c
    rcx = t45;

    // 0x14125ab8e: mov r11, rsi
    r11 = v4716;

    // 0x14125ab91: shr r11, 0x20
    r11 = t46;

    // 0x14125ab95: shr r11, cl
    r11 = t47;

    // 0x14125aba2: mov r8, r15
    r8 = v4636;

    // 0x14125aba5: xor r8, rdi
    r8 = t48;

    // 0x14125aba8: imul r8, rdi
    r8 = t49;

    // 0x14125abac: mov rcx, r8
    rcx = v4756;

    // 0x14125abaf: shr rcx, 0x3c
    rcx = t50;

    // 0x14125abb3: mov r9, r8
    r9 = v4756;

    // 0x14125abb6: shr r9, 0x20
    r9 = t51;

    // 0x14125abba: shr r9, cl
    r9 = t52;

    // 0x14125abbd: xor r11, rsi
    r11 = t53;

    // 0x14125abc0: imul r11, rax
    r11 = t54;

    // 0x14125abc4: xor r9, r8
    r9 = t55;

    // 0x14125abc7: imul r9, rdi
    r9 = t56;

    // 0x14125abcb: xor r9, r11
    r9 = t57;

    // 0x14125abd8: xor rsi, r9
    rsi = t58;

    // 0x14125abe5: mov rdi, r15
    rdi = v4636;

    // 0x14125abe8: xor rdi, rax
    rdi = t59;

    // 0x14125abeb: imul rdi, rax
    rdi = t60;

    // 0x14125abef: mov rcx, rdi
    rcx = v4834;

    // 0x14125abf2: shr rcx, 0x3c
    rcx = t61;

    // 0x14125abf6: mov r8, rdi
    r8 = v4834;

    // 0x14125abf9: shr r8, 0x20
    r8 = t62;

    // 0x14125abfd: shr r8, cl
    r8 = t63;

    // 0x14125ac00: xor r8, rdi
    r8 = t64;

    // 0x14125ac03: imul r8, rax
    r8 = t65;

    // 0x14125ac07: xor r8, r11
    r8 = t66;

    // 0x14125ac14: xor rax, r8
    rax = t67;

    // 0x14125ac17: mov rcx, rax
    rcx = v4883;

    // 0x14125ac1a: mov rax, rbx
    rax = v4353;

    // 0x14125ac30: mov r12, rbx
    r12 = v4353;

    // 0x14125ac3f: xor r10, r11
    r10 = t68;

    // 0x14125ac50: add rax, r10
    rax = t69;

    // 0x14125ac56: or rcx, rsi
    rcx = t70;

    // 0x14125ac5d: sete r8b
    r8 = t71;

    // 0x14125ac6b: mov r10, r15
    r10 = v4636;

    // 0x14125ac6e: xor r10, rsi
    r10 = t72;

    // 0x14125ac71: imul r10, rsi
    r10 = t73;

    // 0x14125ac75: mov rcx, r10
    rcx = v4996;

    // 0x14125ac78: shr rcx, 0x3c
    rcx = t74;

    // 0x14125ac7c: mov r9, r10
    r9 = v4996;

    // 0x14125ac7f: shr r9, 0x20
    r9 = t75;

    // 0x14125ac83: shr r9, cl
    r9 = t76;

    // 0x14125ac86: xor r9, r10
    r9 = t77;

    // 0x14125ac89: imul r9, rsi
    r9 = t78;

    // 0x14125ac8d: xor r9, r11
    r9 = t79;

    // 0x14125ac9a: xor rcx, r9
    rcx = t80;

    // 0x14125aca6: sete cl
    rcx = t81;

    // 0x14125aca9: and ecx, r8d
    rcx = t82;

    // 0x14125acac: mov r11, rcx
    r11 = v5068;

    // 0x14125acbd: mov r15, qword ptr [rbp - 0x40]
    r15 = v3460;

    // 0x14125acc1: mov r8, r15
    r8 = v5090;

    // 0x14125acc4: xor r8, rsi
    r8 = t83;

    // 0x14125acc7: imul r8, rsi
    r8 = t84;

    // 0x14125accb: mov rcx, r8
    rcx = v5101;

    // 0x14125acce: shr rcx, 0x3c
    rcx = t85;

    // 0x14125acd2: mov rbx, r8
    rbx = v5101;

    // 0x14125acd5: shr rbx, 0x20
    rbx = t86;

    // 0x14125acd9: shr rbx, cl
    rbx = t87;

    // 0x14125acdc: xor rbx, r8
    rbx = t88;

    // 0x14125ace9: mov r10, r15
    r10 = v5090;

    // 0x14125acec: xor r10, r9
    r10 = t89;

    // 0x14125acef: imul r10, r9
    r10 = t90;

    // 0x14125acf3: mov rcx, r10
    rcx = v5148;

    // 0x14125acf6: shr rcx, 0x3c
    rcx = t91;

    // 0x14125acfa: mov r8, r10
    r8 = v5148;

    // 0x14125acfd: shr r8, 0x20
    r8 = t92;

    // 0x14125ad01: shr r8, cl
    r8 = t93;

    // 0x14125ad04: imul rbx, rsi
    rbx = t94;

    // 0x14125ad08: xor r8, r10
    r8 = t95;

    // 0x14125ad0b: imul r8, r9
    r8 = t96;

    // 0x14125ad0f: xor r8, rbx
    r8 = t97;

    // 0x14125ad1c: mov r9, r15
    r9 = v5090;

    // 0x14125ad1f: xor r9, rsi
    r9 = t98;

    // 0x14125ad22: imul r9, rsi
    r9 = t99;

    // 0x14125ad26: mov rcx, r9
    rcx = v5210;

    // 0x14125ad29: shr rcx, 0x3c
    rcx = t100;

    // 0x14125ad2d: mov r10, r9
    r10 = v5210;

    // 0x14125ad30: shr r10, 0x20
    r10 = t101;

    // 0x14125ad34: shr r10, cl
    r10 = t102;

    // 0x14125ad41: xor rcx, r8
    rcx = t103;

    // 0x14125ad44: mov r8, rcx
    r8 = v5241;

    // 0x14125ad4e: xor r10, r9
    r10 = t104;

    // 0x14125ad51: imul r10, rsi
    r10 = t105;

    // 0x14125ad55: xor r10, rbx
    r10 = t106;

    // 0x14125ad62: xor rcx, r10
    rcx = t107;

    // 0x14125ad6c: imul rax, r11
    rax = t108;

    // 0x14125ad72: or rcx, r8
    rcx = t109;

    // 0x14125ad75: sete sil
    rsi = t110;

    // 0x14125ad83: mov r9, r15
    r9 = v5090;

    // 0x14125ad86: xor r9, r8
    r9 = t111;

    // 0x14125ad89: imul r9, r8
    r9 = t112;

    // 0x14125ad8d: mov rcx, r9
    rcx = v5330;

    // 0x14125ad90: shr rcx, 0x3c
    rcx = t113;

    // 0x14125ad94: mov r10, r9
    r10 = v5330;

    // 0x14125ad97: shr r10, 0x20
    r10 = t114;

    // 0x14125ad9b: shr r10, cl
    r10 = t115;

    // 0x14125adac: xor r10, r9
    r10 = t116;

    // 0x14125adaf: imul r10, r8
    r10 = t117;

    // 0x14125adb3: xor r10, rbx
    r10 = t118;

    // 0x14125adc2: xor rdx, r10
    rdx = t119;

    // 0x14125adcc: sete cl
    rcx = t120;

    // 0x14125adcf: mov r8, rcx
    r8 = v5413;

    // 0x14125addc: mov r10, r15
    r10 = v5090;

    // 0x14125addf: xor r10, rdx
    r10 = t121;

    // 0x14125ade2: imul r10, rdx
    r10 = t122;

    // 0x14125ade6: mov rcx, r10
    rcx = v5428;

    // 0x14125ade9: shr rcx, 0x3c
    rcx = t123;

    // 0x14125aded: mov r9, r10
    r9 = v5428;

    // 0x14125adf0: shr r9, 0x20
    r9 = t124;

    // 0x14125adf4: shr r9, cl
    r9 = t125;

    // 0x14125adf7: and r8d, esi
    r8 = t126;

    // 0x14125adfe: xor r9, r10
    r9 = t127;

    // 0x14125ae01: imul r9, rdx
    r9 = t128;

    // 0x14125ae05: xor r9, rbx
    r9 = t129;

    // 0x14125ae0f: mov rcx, r9
    rcx = v5487;

    // 0x14125ae12: sub rcx, rax
    rcx = t130;

    // 0x14125ae1f: add r10, rcx
    r10 = t131;

    // 0x14125ae2c: mov r9, qword ptr [rbp - 0x30]
    r9 = v3434;

    // 0x14125ae30: mov rsi, r9
    rsi = v5527;

    // 0x14125ae33: xor rsi, rdx
    rsi = t132;

    // 0x14125ae36: imul rsi, rdx
    rsi = t133;

    // 0x14125ae3a: mov rcx, rsi
    rcx = v5538;

    // 0x14125ae3d: shr rcx, 0x3c
    rcx = t134;

    // 0x14125ae41: mov rbx, rsi
    rbx = v5538;

    // 0x14125ae44: shr rbx, 0x20
    rbx = t135;

    // 0x14125ae48: shr rbx, cl
    rbx = t136;

    // 0x14125ae4b: imul r10, r8
    r10 = t137;

    // 0x14125ae4f: add r10, rax
    r10 = t138;

    // 0x14125ae52: xor rbx, rsi
    rbx = t139;

    // 0x14125ae55: imul rbx, rdx
    rbx = t140;

    // 0x14125ae63: mov rsi, r9
    rsi = v5527;

    // 0x14125ae66: xor rsi, rdx
    rsi = t141;

    // 0x14125ae69: imul rsi, rdx
    rsi = t142;

    // 0x14125ae6d: mov rcx, rsi
    rcx = v5601;

    // 0x14125ae70: shr rcx, 0x3c
    rcx = t143;

    // 0x14125ae74: mov rax, rsi
    rax = v5601;

    // 0x14125ae77: shr rax, 0x20
    rax = t144;

    // 0x14125ae7b: shr rax, cl
    rax = t145;

    // 0x14125ae7e: xor rax, rsi
    rax = t146;

    // 0x14125ae81: imul rax, rdx
    rax = t147;

    // 0x14125ae85: xor rax, rbx
    rax = t148;

    // 0x14125ae92: mov rsi, r9
    rsi = v5527;

    // 0x14125ae95: xor rsi, rdx
    rsi = t149;

    // 0x14125ae98: imul rsi, rdx
    rsi = t150;

    // 0x14125ae9c: mov rcx, rsi
    rcx = v5659;

    // 0x14125ae9f: shr rcx, 0x3c
    rcx = t151;

    // 0x14125aea3: mov r8, rsi
    r8 = v5659;

    // 0x14125aea6: shr r8, 0x20
    r8 = t152;

    // 0x14125aeaa: shr r8, cl
    r8 = t153;

    // 0x14125aeb7: xor rcx, rax
    rcx = t154;

    // 0x14125aeba: xor r8, rsi
    r8 = t155;

    // 0x14125aebd: imul r8, rdx
    r8 = t156;

    // 0x14125aec1: xor r8, rbx
    r8 = t157;

    // 0x14125aece: xor rax, r8
    rax = t158;

    // 0x14125aed1: or rax, rcx
    rax = t159;

    // 0x14125aede: mov rsi, r9
    rsi = v5527;

    // 0x14125aee1: xor rsi, rdx
    rsi = t160;

    // 0x14125aee4: imul rsi, rdx
    rsi = t161;

    // 0x14125aee8: mov rcx, rsi
    rcx = v5742;

    // 0x14125aeeb: shr rcx, 0x3c
    rcx = t162;

    // 0x14125aeef: mov r8, rsi
    r8 = v5742;

    // 0x14125aef2: shr r8, 0x20
    r8 = t163;

    // 0x14125aef6: shr r8, cl
    r8 = t164;

    // 0x14125aef9: xor r8, rsi
    r8 = t165;

    // 0x14125aefc: imul r8, rdx
    r8 = t166;

    // 0x14125af00: xor r8, rbx
    r8 = t167;

    // 0x14125af0d: xor rcx, r8
    rcx = t168;

    // 0x14125af10: mov rdx, r12
    rdx = v4913;

    // 0x14125af13: mov r14, qword ptr [rbp - 0x10]
    r14 = v3198;

    // 0x14125af28: sub r12, r10
    r12 = t169;

    // 0x14125af2b: imul r12, rdx
    r12 = v5822;

    // 0x14125af31: or rcx, rax
    rcx = t170;

    // 0x14125af34: sete dl
    rdx = t171;

    // 0x14125af37: mov r11, rdx
    r11 = v5848;

    // 0x14125af44: mov rsi, r9
    rsi = v5527;

    // 0x14125af47: xor rsi, rdx
    rsi = t172;

    // 0x14125af4a: imul rsi, rdx
    rsi = t173;

    // 0x14125af4e: mov rcx, rsi
    rcx = v5863;

    // 0x14125af51: shr rcx, 0x3c
    rcx = t174;

    // 0x14125af55: mov rax, rsi
    rax = v5863;

    // 0x14125af58: shr rax, 0x20
    rax = t175;

    // 0x14125af5c: shr rax, cl
    rax = t176;

    // 0x14125af6e: and r11d, r14d
    r11 = t177;

    // 0x14125af71: mov r14, r11
    r14 = v5900;

    // 0x14125af78: xor rax, rsi
    rax = t178;

    // 0x14125af7b: imul rax, rdx
    rax = t179;

    // 0x14125af7f: xor rax, rbx
    rax = t180;

    // 0x14125af82: sub rax, r10
    rax = t181;

    // 0x14125af85: sub rax, r12
    rax = t182;

    // 0x14125af92: mov r11, qword ptr [rbp - 0x70]
    r11 = v3540;

    // 0x14125af96: mov r9, r11
    r9 = v5956;

    // 0x14125af99: xor r9, rdi
    r9 = v5954;

    // 0x14125afa0: mov rcx, r9
    rcx = v5967;

    // 0x14125afa7: mov rdx, r9
    rdx = v5967;

    // 0x14125afae: shr rdx, cl
    rdx = v5982;

    // 0x14125afbb: add rsi, rax
    rsi = t183;

    // 0x14125afcf: mov r9, r11
    r9 = v5956;

    // 0x14125afd2: xor r9, rax
    r9 = v6017;

    // 0x14125afd9: mov rcx, r9
    rcx = v6028;

    // 0x14125afe0: mov rdi, r9
    rdi = v6028;

    // 0x14125b001: mov rbx, rax
    rbx = v6077;

    // 0x14125b015: mov rdx, r11
    rdx = v5956;

    // 0x14125b018: mov r13, r11
    r13 = v5956;

    // 0x14125b01b: xor rdx, rax
    rdx = v6097;

    // 0x14125b022: mov rcx, rdx
    rcx = v6110;

    // 0x14125b029: mov r9, rdx
    r9 = v6110;

    // 0x14125b04a: mov r11, rax
    r11 = v6159;

    // 0x14125b054: imul rsi, r14
    rsi = t184;

    // 0x14125b058: mov rax, qword ptr [rbp - 0x88]
    rax = v3382;

    // 0x14125b05f: lea r9, [r10 + rax]
    r9 = t185;

    // 0x14125b063: lea r8, [r12 + rsi]
    r8 = t186;

    // 0x14125b067: add r9, r8
    r9 = t187;

    // 0x14125b06a: mov r15, qword ptr [rbp - 0x18]
    r15 = v2853;

    // 0x14125b074: add r8, r10
    r8 = t188;

    // 0x14125b081: sub rax, r8
    rax = t189;

    // 0x14125b08b: imul rax, rcx
    rax = v6218;

    // 0x14125b08f: add r9, rax
    r9 = t190;

    // 0x14125b092: mov rcx, rbx
    rcx = v6084;

    // 0x14125b098: sete r14b
    r14 = t191;

    // 0x14125b0a6: mov rbx, r13
    rbx = v6101;

    // 0x14125b0a9: mov rdx, r13
    rdx = v6101;

    // 0x14125b0ac: xor rbx, r11
    rbx = v6262;

    // 0x14125b0b3: mov rcx, rbx
    rcx = v6275;

    // 0x14125b0ba: mov r13, rbx
    r13 = v6275;

    // 0x14125b0cb: and r14b, r15b
    r14 = t191;

    // 0x14125b0f6: xor rdx, r13
    rdx = v6358;

    // 0x14125b0fd: mov rcx, rdx
    rcx = v6367;

    // 0x14125b104: mov rbx, rdx
    rbx = v6367;

    // 0x14125b10b: shr rbx, cl
    rbx = v6382;

    // 0x14125b11f: mov rcx, rbx
    rcx = v6416;

    // 0x14125b122: sub rcx, r10
    rcx = t192;

    // 0x14125b125: sub rcx, r12
    rcx = t193;

    // 0x14125b128: sub rcx, rsi
    rcx = t194;

    // 0x14125b12b: sub rcx, rax
    rcx = t195;

    // 0x14125b138: add rsi, rcx
    rsi = t196;

    // 0x14125b13b: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3022;

    // 0x14125b142: add rax, r8
    rax = t197;

    // 0x14125b149: add r9, rsi
    r9 = v6243;

    // 0x14125b14c: add rax, rsi
    rax = v6476;

    // 0x14125b159: sub rdx, rax
    rdx = t198;

    // 0x14125b164: add rdx, r9
    rdx = v6488;

    // 0x14125b175: mov r9, qword ptr [rbp - 0xd8]
    r9 = v3395;

    // 0x14125b17c: imul rsi, r9
    rsi = t199;

    // 0x14125b18a: add rsi, rax
    rsi = t200;

    // 0x14125b18d: mov r11, qword ptr [rbp - 0x40]
    r11 = v5458;

    // 0x14125b191: or r11, qword ptr [rbp - 0x20]
    r11 = t201;

    // 0x14125b195: imul rsi, r11
    rsi = t202;

    // 0x14125b199: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2820;

    // 0x14125b1a3: mov r10, qword ptr [rbp - 0xe0]
    r10 = v3553;

    // 0x14125b1aa: mov rdi, r10
    rdi = v6587;

    // 0x14125b1b0: sub rax, rsi
    rax = t203;

    // 0x14125b1b3: mov r8, rax
    r8 = v6598;

    // 0x14125b1b6: sub r8, r9
    r8 = t204;

    // 0x14125b1cb: add rdi, r8
    rdi = v6608;

    // 0x14125b1ce: add rdx, r8
    rdx = v6608;

    // 0x14125b1d1: imul rcx, r9
    rcx = t205;

    // 0x14125b1d5: add rsi, r9
    rsi = t206;

    // 0x14125b1d8: mov r13, qword ptr [rbp - 0x10]
    r13 = v5900;

    // 0x14125b1dc: or r13, qword ptr [rbp - 0x38]
    r13 = t207;

    // 0x14125b1e0: add rcx, rax
    rcx = t208;

    // 0x14125b1e3: imul rax, r13
    rax = t209;

    // 0x14125b1e7: sub rdi, rax
    rdi = t210;

    // 0x14125b1ea: sub rdx, rax
    rdx = t211;

    // 0x14125b1ed: sub rcx, rax
    rcx = t212;

    // 0x14125b1f0: add rsi, rax
    rsi = t213;

    // 0x14125b1f3: mov r12, qword ptr [rbp - 0x30]
    r12 = v6226;

    // 0x14125b1f7: imul rdi, r12
    rdi = v6673;

    // 0x14125b1fb: sub rdx, rdi
    rdx = t214;

    // 0x14125b1fe: sub rcx, rdi
    rcx = t215;

    // 0x14125b201: add rsi, rdi
    rsi = t216;

    // 0x14125b208: sub rcx, rdx
    rcx = v6719;

    // 0x14125b20b: add rsi, rdx
    rsi = v6727;

    // 0x14125b218: add r9, rsi
    r9 = t217;

    // 0x14125b21f: add r9, rcx
    r9 = v6757;

    // 0x14125b230: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3851;

    // 0x14125b238: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3408;

    // 0x14125b23f: sub rcx, rdx
    rcx = t218;

    // 0x14125b242: imul rcx, r12
    rcx = v6789;

    // 0x14125b246: sub rax, rdx
    rax = t218;

    // 0x14125b249: imul r8, rdx
    r8 = t219;

    // 0x14125b24d: add rdx, rcx
    rdx = t220;

    // 0x14125b250: sub rax, rcx
    rax = t221;

    // 0x14125b253: sub r8, rcx
    r8 = t222;

    // 0x14125b25a: add rdx, rax
    rdx = v6813;

    // 0x14125b25d: sub r8, rax
    r8 = v6829;

    // 0x14125b264: add r8, rdx
    r8 = v6841;

    // 0x14125b271: mov rcx, r10
    rcx = v6587;

    // 0x14125b28b: or rax, rcx
    rax = v6920;

    // 0x14125b2a0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3447;

    // 0x14125b2a7: sub rax, rdi
    rax = t223;

    // 0x14125b2aa: imul rax, r12
    rax = v6944;

    // 0x14125b2ae: sub rcx, rdi
    rcx = t223;

    // 0x14125b2b1: imul rdx, rdi
    rdx = t224;

    // 0x14125b2b5: add rdi, rax
    rdi = t225;

    // 0x14125b2b8: sub rcx, rax
    rcx = t226;

    // 0x14125b2bb: sub rdx, rax
    rdx = t227;

    // 0x14125b2c2: add rdi, rcx
    rdi = v6968;

    // 0x14125b2c5: sub rdx, rcx
    rdx = v6984;

    // 0x14125b2cc: add rdx, rdi
    rdx = v6996;

    // 0x14125b2cf: mov r10, qword ptr [rbp - 0x28]
    r10 = v2820;

    // 0x14125b2dc: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3978;

    // 0x14125b303: mov rax, rsi
    rax = v7043;

    // 0x14125b306: add rax, rdi
    rax = v7062;

    // 0x14125b30d: add rcx, rax
    rcx = v7076;

    // 0x14125b310: sub rdi, rax
    rdi = v7062;

    // 0x14125b313: mov r11, qword ptr [rbp - 0x80]
    r11 = v2807;

    // 0x14125b31f: add rcx, rax
    rcx = v7100;

    // 0x14125b322: sub rdi, rax
    rdi = v7088;

    // 0x14125b34d: add rax, rdi
    rax = v7131;

    // 0x14125b350: imul rax, r12
    rax = v7145;

    // 0x14125b354: add rsi, rdi
    rsi = v7112;

    // 0x14125b367: add rcx, rax
    rcx = v7153;

    // 0x14125b371: add rcx, r11
    rcx = v7183;

    // 0x14125b374: sub rsi, r11
    rsi = v7191;

    // 0x14125b37b: add rsi, rcx
    rsi = v7203;

    // 0x14125b37e: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6338;

    // 0x14125b391: mov r11, qword ptr [rbp - 0x100]
    r11 = v3473;

    // 0x14125b398: mov r10, qword ptr [rbp - 0x70]
    r10 = v3540;

    // 0x14125b39c: sub r11, r10
    r11 = v7244;

    // 0x14125b3c1: add rax, r10
    rax = v7246;

    // 0x14125b3c4: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v5395;

    // 0x14125b3cb: or rdi, qword ptr [rbp - 0xb8]
    rdi = t228;

    // 0x14125b3d4: or rdi, qword ptr [rbp - 0xc0]
    rdi = t229;

    // 0x14125b3db: setne cl
    rcx = t230;

    // 0x14125b3e0: mov r10, qword ptr [rbp - 0x48]
    r10 = v5045;

    // 0x14125b3e4: or r10, qword ptr [rbp - 0x50]
    r10 = t231;

    // 0x14125b3e8: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2792;

    // 0x14125b3ef: mov r10, qword ptr [rbp - 0x18]
    r10 = v6520;

    // 0x14125b419: setne dil
    rdi = t232;

    // 0x14125b41d: and edi, ecx
    rdi = t233;

    // 0x14125b41f: mov rax, r14
    rax = v6514;

    // 0x14125b422: mov r9, qword ptr [rbp - 0x30]
    r9 = v6226;

    // 0x14125b426: or rax, r9
    rax = v7434;

    // 0x14125b429: or rax, r13
    rax = t234;

    // 0x14125b42c: or rax, rdi
    rax = t235;

    // 0x14125b42f: or rax, r15
    rax = v7450;

    // 0x14125b43c: imul rcx, rax
    rcx = t236;

    // 0x14125b44a: add rax, rcx
    rax = t237;

    // 0x14125b46b: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3527;

    // 0x14125b476: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3499;

    // 0x14125b47d: sub rdx, rsi
    rdx = t238;

    // 0x14125b480: imul rdx, r9
    rdx = v7507;

    // 0x14125b484: sub rcx, rsi
    rcx = t238;

    // 0x14125b487: imul rax, rsi
    rax = t239;

    // 0x14125b48b: add rsi, rdx
    rsi = t240;

    // 0x14125b48e: sub rcx, rdx
    rcx = t241;

    // 0x14125b491: sub rax, rdx
    rax = t242;

    // 0x14125b498: add rsi, rcx
    rsi = v7531;

    // 0x14125b49b: sub rax, rcx
    rax = v7547;

    // 0x14125b4a2: add rax, rsi
    rax = v7559;

    // 0x14125b4bb: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3568;

    // 0x14125b4c6: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3512;

    // 0x14125b4cd: sub rdx, rsi
    rdx = t243;

    // 0x14125b4d0: imul rdx, r9
    rdx = v7610;

    // 0x14125b4d4: sub rcx, rsi
    rcx = t243;

    // 0x14125b4d7: imul rax, rsi
    rax = t244;

    // 0x14125b4db: add rsi, rdx
    rsi = t245;

    // 0x14125b4de: sub rcx, rdx
    rcx = t246;

    // 0x14125b4e1: sub rax, rdx
    rax = t247;

    // 0x14125b4e8: add rsi, rcx
    rsi = v7634;

    // 0x14125b4eb: sub rax, rcx
    rax = v7650;

    // 0x14125b4f2: add rax, rsi
    rax = v7662;

    // 0x14125b507: add rax, qword ptr [rbp - 0x58]
    rax = t248;

    // 0x14125b50b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v5068;

    // 0x14125b50f: imul rax, rsi
    rax = t249;

    // 0x14125b513: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v5487;

    // 0x14125b51a: sub rdx, rax
    rdx = t250;

    // 0x14125b527: add rcx, rdx
    rcx = t251;

    // 0x14125b52a: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5458;

    // 0x14125b52e: imul rcx, rdi
    rcx = t252;

    // 0x14125b532: add rcx, rax
    rcx = t253;

    // 0x14125b53f: sub rax, rcx
    rax = t254;

    // 0x14125b542: mov r8, qword ptr [rbp - 0x38]
    r8 = v5802;

    // 0x14125b546: imul rax, r8
    rax = v7753;

    // 0x14125b54a: add rax, rcx
    rax = t255;

    // 0x14125b54d: sub rbx, rax
    rbx = t256;

    // 0x14125b55a: add rcx, rbx
    rcx = t257;

    // 0x14125b561: add rcx, rax
    rcx = v7767;

    // 0x14125b56e: sub rax, rcx
    rax = t258;

    // 0x14125b571: add rcx, qword ptr [rbp - 0x88]
    rcx = t259;

    // 0x14125b582: add rdx, rcx
    rdx = t260;

    // 0x14125b589: add rdx, rax
    rdx = v7825;

    // 0x14125b59e: imul rax, rsi
    rax = t261;

    // 0x14125b5ac: imul rdx, rsi
    rdx = t262;

    // 0x14125b5ba: add rcx, rdx
    rcx = t263;

    // 0x14125b5bd: imul rcx, rdi
    rcx = t264;

    // 0x14125b5c1: sub rdx, rcx
    rdx = t265;

    // 0x14125b5ce: add rsi, rdx
    rsi = t266;

    // 0x14125b5d1: imul rsi, r8
    rsi = v7892;

    // 0x14125b5d5: sub rdx, rsi
    rdx = t267;

    // 0x14125b5e2: add rdi, rdx
    rdi = t268;

    // 0x14125b5e5: imul rdi, qword ptr [rbp - 0x10]
    rdi = t269;

    // 0x14125b5ea: sub rdx, rdi
    rdx = t270;

    // 0x14125b5f7: add r8, rdx
    r8 = t271;

    // 0x14125b5fa: imul r8, r9
    r8 = v7936;

    // 0x14125b5fe: or r15, r14
    r15 = v6514;

    // 0x14125b601: sub rdx, r8
    rdx = t272;

    // 0x14125b60e: add r9, rdx
    r9 = t273;

    // 0x14125b615: add rax, qword ptr [rbp - 0x90]
    rax = t274;

    // 0x14125b61c: add rax, rcx
    rax = t275;

    // 0x14125b61f: add rax, rsi
    rax = t276;

    // 0x14125b622: add rax, rdi
    rax = t277;

    // 0x14125b625: add rax, r8
    rax = t278;

    // 0x14125b628: add rax, r9
    rax = v8009;

    // 0x14125b635: add rcx, rax
    rcx = t279;

    // 0x14125b638: add rcx, r10
    rcx = t280;

    // 0x14125b642: pop rbp
    rbp = v2057;

    // 0x1403da345: mov rsp, r12
    rsp = v7352;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6769;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6861;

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
    r9 = v7016;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7223;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7303;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7480;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7579;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7682;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v8075;

    // 0x14014ff7b: mov rax, rcx
    rax = v8069;

    // 0x14014ff88: mov r10, rsi
    r10 = v8203;

    // 0x14014ff8b: imul r10, r8
    r10 = t281;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8211;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t282;

    // 0x14014ff96: mov rcx, r10
    rcx = v8211;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t283;

    // 0x14014ff9d: shr rbx, cl
    rbx = t284;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v8125;

    // 0x14014ffa3: xor rbx, r10
    rbx = t285;

    // 0x14014ffa6: imul rbx, r8
    rbx = t286;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t287;

    // 0x14014ffad: shl rax, 0x30
    rax = t288;

    // 0x14014ffb1: or rax, r9
    rax = t289;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t290;

    // 0x14014ffc9: neg rcx
    rcx = t291;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t292;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t293;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t294;

    // 0x14014fff8: imul rdx, rbx
    rdx = t295;

    // 0x140150003: sub r9, rdx
    r9 = t296;

    // 0x140150006: mov rdx, rax
    rdx = v8267;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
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
    *(uint8_t*)0x7fff001fee77 = t304;
    *(uint8_t*)0x7fff001fee76 = t305;
    *(uint8_t*)0x7fff001fee75 = t306;
    *(uint8_t*)0x7fff001fee74 = t307;
    *(uint8_t*)0x7fff001fee73 = t308;
    *(uint8_t*)0x7fff001fee72 = t309;
    *(uint8_t*)0x7fff001fee71 = t310;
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
    *(uint8_t*)0x7fff001fee97 = t311;
    *(uint8_t*)0x7fff001fee96 = t312;
    *(uint8_t*)0x7fff001fee95 = t313;
    *(uint8_t*)0x7fff001fee94 = t314;
    *(uint8_t*)0x7fff001fee93 = t315;
    *(uint8_t*)0x7fff001fee92 = t316;
    *(uint8_t*)0x7fff001fee91 = t317;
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
    *(uint8_t*)0x7fff001feecf = t318;
    *(uint8_t*)0x7fff001feece = t319;
    *(uint8_t*)0x7fff001feecd = t320;
    *(uint8_t*)0x7fff001feecc = t321;
    *(uint8_t*)0x7fff001feecb = t322;
    *(uint8_t*)0x7fff001feeca = t323;
    *(uint8_t*)0x7fff001feec9 = t324;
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
    *(uint8_t*)0x7fff001fee27 = t325;
    *(uint8_t*)0x7fff001fee26 = t326;
    *(uint8_t*)0x7fff001fee25 = t327;
    *(uint8_t*)0x7fff001fee24 = t328;
    *(uint8_t*)0x7fff001fee23 = t329;
    *(uint8_t*)0x7fff001fee22 = t330;
    *(uint8_t*)0x7fff001fee21 = t331;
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
    *(uint8_t*)0x7fff001fef2f = t332;
    *(uint8_t*)0x7fff001fef2e = t333;
    *(uint8_t*)0x7fff001fef2d = t334;
    *(uint8_t*)0x7fff001fef2c = t335;
    *(uint8_t*)0x7fff001fef2b = t336;
    *(uint8_t*)0x7fff001fef2a = t337;
    *(uint8_t*)0x7fff001fef29 = t338;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t339;
    *(uint8_t*)0x7fff001fef3e = t340;
    *(uint8_t*)0x7fff001fef3d = t341;
    *(uint8_t*)0x7fff001fef3c = t342;
    *(uint8_t*)0x7fff001fef3b = t343;
    *(uint8_t*)0x7fff001fef3a = t344;
    *(uint8_t*)0x7fff001fef39 = t345;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t346;
    *(uint8_t*)0x7fff001fef46 = t347;
    *(uint8_t*)0x7fff001fef45 = t348;
    *(uint8_t*)0x7fff001fef44 = t349;
    *(uint8_t*)0x7fff001fef43 = t350;
    *(uint8_t*)0x7fff001fef42 = t351;
    *(uint8_t*)0x7fff001fef41 = t352;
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
    *(uint8_t*)0x7fff001fef67 = t353;
    *(uint8_t*)0x7fff001fef66 = t354;
    *(uint8_t*)0x7fff001fef65 = t355;
    *(uint8_t*)0x7fff001fef64 = t356;
    *(uint8_t*)0x7fff001fef63 = t357;
    *(uint8_t*)0x7fff001fef62 = t358;
    *(uint8_t*)0x7fff001fef61 = t359;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t360;
    *(uint8_t*)0x7fff001fef96 = t361;
    *(uint8_t*)0x7fff001fef95 = t362;
    *(uint8_t*)0x7fff001fef94 = t363;
    *(uint8_t*)0x7fff001fef93 = t364;
    *(uint8_t*)0x7fff001fef92 = t365;
    *(uint8_t*)0x7fff001fef91 = t366;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t367;
    *(uint8_t*)0x7fff001fef9e = t368;
    *(uint8_t*)0x7fff001fef9d = t369;
    *(uint8_t*)0x7fff001fef9c = t370;
    *(uint8_t*)0x7fff001fef9b = t371;
    *(uint8_t*)0x7fff001fef9a = t372;
    *(uint8_t*)0x7fff001fef99 = t373;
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
    *(uint8_t*)0x7fff001fefb7 = t374;
    *(uint8_t*)0x7fff001fefb6 = t375;
    *(uint8_t*)0x7fff001fefb5 = t376;
    *(uint8_t*)0x7fff001fefb4 = t377;
    *(uint8_t*)0x7fff001fefb3 = t378;
    *(uint8_t*)0x7fff001fefb2 = t379;
    *(uint8_t*)0x7fff001fefb1 = t380;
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

    // 0x140458e95: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14231a4d5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14231a4e6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14125a569: push rbp
    *(uint8_t*)0x7fff001fee37 = t353;
    *(uint8_t*)0x7fff001fee36 = t354;
    *(uint8_t*)0x7fff001fee35 = t355;
    *(uint8_t*)0x7fff001fee34 = t356;
    *(uint8_t*)0x7fff001fee33 = t357;
    *(uint8_t*)0x7fff001fee32 = t358;
    *(uint8_t*)0x7fff001fee31 = t359;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14125a57f: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x14125a58b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v2807;

    // 0x14125a5a1: cmp r10, rax
    *(bytes<0>*)<sym> = 0x57bb6ad99d6113f;

    // 0x14125a5a4: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14125a5b4: cmp r10, rax
    *(bytes<0>*)<sym> = 0x57bb6ad99d61140;

    // 0x14125a5da: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2868;

    // 0x14125a5fe: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v2913;

    // 0x14125a683: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x3d;
    *(uint64_t*)0x7fff001feda0 = v3041;

    // 0x14125a6a4: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v2853;

    // 0x14125a6cb: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e9559e92a0940a7;

    // 0x14125a6de: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2e9559e92a0940a8;

    // 0x14125a6e1: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0xce;
    *(uint8_t*)0x7fff001fee0e = 0x10;
    *(uint8_t*)0x7fff001fee0d = 0x17;
    *(uint8_t*)0x7fff001fee0c = 0x6f;
    *(uint8_t*)0x7fff001fee0b = 0x2f;
    *(uint8_t*)0x7fff001fee0a = 0x11;
    *(uint8_t*)0x7fff001fee09 = 0x9d;
    *(uint64_t*)0x7fff001fee08 = v2820;

    // 0x14125a6e9: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3198;

    // 0x14125a734: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3022;

    // 0x14125a763: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x14125a76d: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x8e;
    *(uint8_t*)0x7fff001fedae = 0x8;
    *(uint8_t*)0x7fff001fedad = 0x8;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0x47;
    *(uint8_t*)0x7fff001feda9 = 0x5a;
    *(uint64_t*)0x7fff001feda8 = v3382;

    // 0x14125a778: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t381;
    *(uint8_t*)0x7fff001fed5e = t382;
    *(uint8_t*)0x7fff001fed5d = t383;
    *(uint8_t*)0x7fff001fed5c = t384;
    *(uint8_t*)0x7fff001fed5b = t385;
    *(uint8_t*)0x7fff001fed5a = t386;
    *(uint8_t*)0x7fff001fed59 = t387;
    *(uint64_t*)0x7fff001fed58 = v3395;

    // 0x14125a783: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t388;
    *(uint8_t*)0x7fff001fed4e = t389;
    *(uint8_t*)0x7fff001fed4d = t390;
    *(uint8_t*)0x7fff001fed4c = t391;
    *(uint8_t*)0x7fff001fed4b = t392;
    *(uint8_t*)0x7fff001fed4a = t393;
    *(uint8_t*)0x7fff001fed49 = t394;
    *(uint64_t*)0x7fff001fed48 = v3408;

    // 0x14125a78e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t395;
    *(uint8_t*)0x7fff001fede6 = t396;
    *(uint8_t*)0x7fff001fede5 = t397;
    *(uint8_t*)0x7fff001fede4 = t398;
    *(uint8_t*)0x7fff001fede3 = t399;
    *(uint8_t*)0x7fff001fede2 = t400;
    *(uint8_t*)0x7fff001fede1 = t401;
    *(uint64_t*)0x7fff001fede0 = v3421;

    // 0x14125a799: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t402;
    *(uint8_t*)0x7fff001fee06 = t403;
    *(uint8_t*)0x7fff001fee05 = t404;
    *(uint8_t*)0x7fff001fee04 = t405;
    *(uint8_t*)0x7fff001fee03 = t406;
    *(uint8_t*)0x7fff001fee02 = t407;
    *(uint8_t*)0x7fff001fee01 = t408;
    *(uint64_t*)0x7fff001fee00 = v3434;

    // 0x14125a7a4: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t409;
    *(uint8_t*)0x7fff001fed3e = t410;
    *(uint8_t*)0x7fff001fed3d = t411;
    *(uint8_t*)0x7fff001fed3c = t412;
    *(uint8_t*)0x7fff001fed3b = t413;
    *(uint8_t*)0x7fff001fed3a = t414;
    *(uint8_t*)0x7fff001fed39 = t415;
    *(uint64_t*)0x7fff001fed38 = v3447;

    // 0x14125a7b2: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t416;
    *(uint8_t*)0x7fff001fedf6 = t417;
    *(uint8_t*)0x7fff001fedf5 = t418;
    *(uint8_t*)0x7fff001fedf4 = t419;
    *(uint8_t*)0x7fff001fedf3 = t420;
    *(uint8_t*)0x7fff001fedf2 = t421;
    *(uint8_t*)0x7fff001fedf1 = t422;
    *(uint64_t*)0x7fff001fedf0 = v3460;

    // 0x14125a7bd: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t423;
    *(uint8_t*)0x7fff001fed36 = t424;
    *(uint8_t*)0x7fff001fed35 = t425;
    *(uint8_t*)0x7fff001fed34 = t426;
    *(uint8_t*)0x7fff001fed33 = t427;
    *(uint8_t*)0x7fff001fed32 = t428;
    *(uint8_t*)0x7fff001fed31 = t429;
    *(uint64_t*)0x7fff001fed30 = v3473;

    // 0x14125a7cb: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v3486;

    // 0x14125a7d9: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t430;
    *(uint8_t*)0x7fff001fed1e = t431;
    *(uint8_t*)0x7fff001fed1d = t432;
    *(uint8_t*)0x7fff001fed1c = t433;
    *(uint8_t*)0x7fff001fed1b = t434;
    *(uint8_t*)0x7fff001fed1a = t435;
    *(uint8_t*)0x7fff001fed19 = t436;
    *(uint64_t*)0x7fff001fed18 = v3499;

    // 0x14125a7e7: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t437;
    *(uint8_t*)0x7fff001fed0e = t438;
    *(uint8_t*)0x7fff001fed0d = t439;
    *(uint8_t*)0x7fff001fed0c = t440;
    *(uint8_t*)0x7fff001fed0b = t441;
    *(uint8_t*)0x7fff001fed0a = t442;
    *(uint8_t*)0x7fff001fed09 = t443;
    *(uint64_t*)0x7fff001fed08 = v3512;

    // 0x14125a7f6: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3527;

    // 0x14125a801: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v3540;

    // 0x14125a809: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3553;

    // 0x14125a84d: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v3568;

    // 0x14125a85f: add edi, r8d
    *(bytes<0>*)<sym> = t444;

    // 0x14125a865: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125a877: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t445;

    // 0x14125a87b: adc r10d, edi
    *(bytes<0>*)<sym> = t446;

    // 0x14125a912: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v3851;

    // 0x14125a91d: add eax, r8d
    *(bytes<0>*)<sym> = t444;

    // 0x14125a926: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t447;
    *(uint8_t*)0x7fff001fedee = t448;
    *(uint8_t*)0x7fff001feded = t449;
    *(uint8_t*)0x7fff001fedec = t450;
    *(uint8_t*)0x7fff001fedeb = t451;
    *(uint8_t*)0x7fff001fedea = t452;
    *(uint8_t*)0x7fff001fede9 = t453;
    *(uint64_t*)0x7fff001fede8 = v3574;

    // 0x14125a934: cmp rcx, rsi
    *(bytes<0>*)<sym> = t454;

    // 0x14125a946: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t455;

    // 0x14125a94a: adc r13d, eax
    *(bytes<0>*)<sym> = t456;

    // 0x14125a9a3: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3978;

    // 0x14125a9b4: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125a9bc: cmp al, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125a9ec: cmp cl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125a9f4: test sil, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125aa02: cmp bl, dl
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125aa0d: test r12b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x14125aad9: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v4498;

    // 0x14125ac42: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = t457;
    *(uint8_t*)0x7fff001fedde = t458;
    *(uint8_t*)0x7fff001feddd = t459;
    *(uint8_t*)0x7fff001feddc = t460;
    *(uint8_t*)0x7fff001feddb = t461;
    *(uint8_t*)0x7fff001fedda = t462;
    *(uint8_t*)0x7fff001fedd9 = t463;
    *(uint64_t*)0x7fff001fedd8 = v4930;

    // 0x14125ac59: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t464;
    *(uint8_t*)0x7fff001fede6 = t465;
    *(uint8_t*)0x7fff001fede5 = t466;
    *(uint8_t*)0x7fff001fede4 = t467;
    *(uint8_t*)0x7fff001fede3 = t468;
    *(uint8_t*)0x7fff001fede2 = t469;
    *(uint8_t*)0x7fff001fede1 = t470;
    *(uint64_t*)0x7fff001fede0 = v4965;

    // 0x14125ac9d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t471;
    *(uint8_t*)0x7fff001fedee = t472;
    *(uint8_t*)0x7fff001feded = t473;
    *(uint8_t*)0x7fff001fedec = t474;
    *(uint8_t*)0x7fff001fedeb = t475;
    *(uint8_t*)0x7fff001fedea = t476;
    *(uint8_t*)0x7fff001fede9 = t477;
    *(uint64_t*)0x7fff001fede8 = v5045;

    // 0x14125aca9: and ecx, r8d
    *(bytes<0>*)<sym> = t478;

    // 0x14125acaf: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t479;
    *(uint8_t*)0x7fff001fee16 = t480;
    *(uint8_t*)0x7fff001fee15 = t481;
    *(uint8_t*)0x7fff001fee14 = t482;
    *(uint8_t*)0x7fff001fee13 = t483;
    *(uint8_t*)0x7fff001fee12 = t484;
    *(uint8_t*)0x7fff001fee11 = t485;
    *(uint64_t*)0x7fff001fee10 = v5068;

    // 0x14125ad47: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t486;
    *(uint8_t*)0x7fff001fed7e = t487;
    *(uint8_t*)0x7fff001fed7d = t488;
    *(uint8_t*)0x7fff001fed7c = t489;
    *(uint8_t*)0x7fff001fed7b = t490;
    *(uint8_t*)0x7fff001fed7a = t491;
    *(uint8_t*)0x7fff001fed79 = t492;
    *(uint64_t*)0x7fff001fed78 = v5241;

    // 0x14125ad65: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t493;
    *(uint8_t*)0x7fff001fed76 = t494;
    *(uint8_t*)0x7fff001fed75 = t495;
    *(uint8_t*)0x7fff001fed74 = t496;
    *(uint8_t*)0x7fff001fed73 = t497;
    *(uint8_t*)0x7fff001fed72 = t498;
    *(uint8_t*)0x7fff001fed71 = t499;
    *(uint64_t*)0x7fff001fed70 = v5281;

    // 0x14125ada8: mov dword ptr [rcx + rdx], r14d
    *(uint8_t*)0x7fff001fedcb = 0xba;
    *(uint8_t*)0x7fff001fedca = 0x8b;
    *(uint32_t*)0x7fff001fedc8 = 0xba8b6a3c;

    // 0x14125adc5: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t500;
    *(uint8_t*)0x7fff001fed86 = t501;
    *(uint8_t*)0x7fff001fed85 = t502;
    *(uint8_t*)0x7fff001fed84 = t503;
    *(uint8_t*)0x7fff001fed83 = t504;
    *(uint8_t*)0x7fff001fed82 = t505;
    *(uint8_t*)0x7fff001fed81 = t506;
    *(uint64_t*)0x7fff001fed80 = v5395;

    // 0x14125adf7: and r8d, esi
    *(bytes<0>*)<sym> = t507;

    // 0x14125adfa: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t508;
    *(uint8_t*)0x7fff001fedf6 = t509;
    *(uint8_t*)0x7fff001fedf5 = t510;
    *(uint8_t*)0x7fff001fedf4 = t511;
    *(uint8_t*)0x7fff001fedf3 = t512;
    *(uint8_t*)0x7fff001fedf2 = t513;
    *(uint8_t*)0x7fff001fedf1 = t514;
    *(uint64_t*)0x7fff001fedf0 = v5458;

    // 0x14125ae08: mov qword ptr [rbp - 0xc8], r9
    *(uint8_t*)0x7fff001fed6f = t515;
    *(uint8_t*)0x7fff001fed6e = t516;
    *(uint8_t*)0x7fff001fed6d = t517;
    *(uint8_t*)0x7fff001fed6c = t518;
    *(uint8_t*)0x7fff001fed6b = t519;
    *(uint8_t*)0x7fff001fed6a = t520;
    *(uint8_t*)0x7fff001fed69 = t521;
    *(uint64_t*)0x7fff001fed68 = v5487;

    // 0x14125af1a: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v5802;

    // 0x14125af69: mov word ptr [rcx + r13], di
    *(uint8_t*)0x7fff001fedc9 = 0x72;
    *(uint8_t*)0x7fff001fedc8 = 0x3c;
    *(uint16_t*)0x7fff001fedc8 = 0x723c;

    // 0x14125af6e: and r11d, r14d
    *(bytes<0>*)<sym> = t522;

    // 0x14125af74: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t523;
    *(uint8_t*)0x7fff001fee26 = t524;
    *(uint8_t*)0x7fff001fee25 = t525;
    *(uint8_t*)0x7fff001fee24 = t526;
    *(uint8_t*)0x7fff001fee23 = t527;
    *(uint8_t*)0x7fff001fee22 = t528;
    *(uint8_t*)0x7fff001fee21 = t529;
    *(uint64_t*)0x7fff001fee20 = v5900;

    // 0x14125b004: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x2d;
    *(uint8_t*)0x7fff001fed96 = 0xac;
    *(uint8_t*)0x7fff001fed95 = 0xf4;
    *(uint8_t*)0x7fff001fed94 = 0xf3;
    *(uint8_t*)0x7fff001fed93 = 0xb2;
    *(uint8_t*)0x7fff001fed92 = 0xe8;
    *(uint8_t*)0x7fff001fed91 = 0xf7;
    *(uint64_t*)0x7fff001fed90 = v6077;

    // 0x14125b04d: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x31;
    *(uint8_t*)0x7fff001fed8e = 0x4d;
    *(uint8_t*)0x7fff001fed8d = 0xb8;
    *(uint8_t*)0x7fff001fed8c = 0xee;
    *(uint8_t*)0x7fff001fed8b = 0x94;
    *(uint8_t*)0x7fff001fed8a = 0xb7;
    *(uint8_t*)0x7fff001fed89 = 0xe;
    *(uint64_t*)0x7fff001fed88 = v6159;

    // 0x14125b087: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6226;

    // 0x14125b0e1: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0xaa;
    *(uint8_t*)0x7fff001fed9e = 0x33;
    *(uint8_t*)0x7fff001fed9d = 0x38;
    *(uint8_t*)0x7fff001fed9c = 0x94;
    *(uint8_t*)0x7fff001fed9b = 0xbf;
    *(uint8_t*)0x7fff001fed9a = 0x30;
    *(uint8_t*)0x7fff001fed99 = 0xca;
    *(uint64_t*)0x7fff001fed98 = v6338;

    // 0x14125b167: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t530;
    *(uint8_t*)0x7fff001fee1e = t531;
    *(uint8_t*)0x7fff001fee1d = t532;
    *(uint8_t*)0x7fff001fee1c = t533;
    *(uint8_t*)0x7fff001fee1b = t534;
    *(uint8_t*)0x7fff001fee1a = t535;
    *(uint8_t*)0x7fff001fee19 = t536;
    *(uint64_t*)0x7fff001fee18 = v6520;

    // 0x14125b3f3: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t537;
    *(uint8_t*)0x7fff001fee46 = t538;
    *(uint8_t*)0x7fff001fee45 = t539;
    *(uint8_t*)0x7fff001fee44 = t540;
    *(uint8_t*)0x7fff001fee43 = t541;
    *(uint8_t*)0x7fff001fee42 = t542;
    *(uint8_t*)0x7fff001fee41 = t543;
    *(uint64_t*)0x7fff001fee40 = v7354;

    // 0x14125b3f7: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t544;
    *(uint8_t*)0x7fff001fee4e = t545;
    *(uint8_t*)0x7fff001fee4d = t546;
    *(uint8_t*)0x7fff001fee4c = t547;
    *(uint8_t*)0x7fff001fee4b = t548;
    *(uint8_t*)0x7fff001fee4a = t549;
    *(uint8_t*)0x7fff001fee49 = t550;
    *(uint64_t*)0x7fff001fee48 = v6769;

    // 0x14125b3fc: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t551;
    *(uint8_t*)0x7fff001fee76 = t552;
    *(uint8_t*)0x7fff001fee75 = t553;
    *(uint8_t*)0x7fff001fee74 = t554;
    *(uint8_t*)0x7fff001fee73 = t555;
    *(uint8_t*)0x7fff001fee72 = t556;
    *(uint8_t*)0x7fff001fee71 = t557;
    *(uint64_t*)0x7fff001fee70 = v6861;

    // 0x14125b401: mov qword ptr [r12 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t558;
    *(uint8_t*)0x7fff001fef2e = t559;
    *(uint8_t*)0x7fff001fef2d = t560;
    *(uint8_t*)0x7fff001fef2c = t561;
    *(uint8_t*)0x7fff001fef2b = t562;
    *(uint8_t*)0x7fff001fef2a = t563;
    *(uint8_t*)0x7fff001fef29 = t564;
    *(uint64_t*)0x7fff001fef28 = v7016;

    // 0x14125b409: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v7223;

    // 0x14125b411: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint64_t*)0x7fff001fef40 = v7303;

    // 0x14125b41d: and edi, ecx
    *(bytes<0>*)<sym> = t565;

    // 0x14125b455: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7480;

    // 0x14125b4a5: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t566;
    *(uint8_t*)0x7fff001fef96 = t567;
    *(uint8_t*)0x7fff001fef95 = t568;
    *(uint8_t*)0x7fff001fef94 = t569;
    *(uint8_t*)0x7fff001fef93 = t570;
    *(uint8_t*)0x7fff001fef92 = t571;
    *(uint8_t*)0x7fff001fef91 = t572;
    *(uint64_t*)0x7fff001fef90 = v7579;

    // 0x14125b4f5: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t573;
    *(uint8_t*)0x7fff001fefb6 = t574;
    *(uint8_t*)0x7fff001fefb5 = t575;
    *(uint8_t*)0x7fff001fefb4 = t576;
    *(uint8_t*)0x7fff001fefb3 = t577;
    *(uint8_t*)0x7fff001fefb2 = t578;
    *(uint8_t*)0x7fff001fefb1 = t579;
    *(uint64_t*)0x7fff001fefb0 = v7682;

    // 0x14125b58c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t580;
    *(uint8_t*)0x7fff001fefde = t581;
    *(uint8_t*)0x7fff001fefdd = t582;
    *(uint8_t*)0x7fff001fefdc = t583;
    *(uint8_t*)0x7fff001fefdb = t584;
    *(uint8_t*)0x7fff001fefda = t585;
    *(uint8_t*)0x7fff001fefd9 = t586;
    *(uint64_t*)0x7fff001fefd8 = v7837;

    // 0x1403da348: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xa3;
    *(uint64_t*)0x7fff001fee38 = 0x1403da34d;

    // 0x1403da355: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xa3;
    *(uint64_t*)0x7fff001feff8 = 0x1403da359;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t587;
    *(uint8_t*)0x7fff001feff6 = t588;
    *(uint8_t*)0x7fff001feff5 = t589;
    *(uint8_t*)0x7fff001feff4 = t590;
    *(uint8_t*)0x7fff001feff3 = t591;
    *(uint8_t*)0x7fff001feff2 = t592;
    *(uint8_t*)0x7fff001feff1 = t593;
    *(uint64_t*)0x7fff001feff0 = v8081;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t594;
    *(uint8_t*)0x7fff001fefee = t595;
    *(uint8_t*)0x7fff001fefed = t596;
    *(uint8_t*)0x7fff001fefec = t597;
    *(uint8_t*)0x7fff001fefeb = t598;
    *(uint8_t*)0x7fff001fefea = t599;
    *(uint8_t*)0x7fff001fefe9 = t600;
    *(uint64_t*)0x7fff001fefe8 = v8089;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t601;
    *(uint8_t*)0x7fff001fefe6 = t602;
    *(uint8_t*)0x7fff001fefe5 = t603;
    *(uint8_t*)0x7fff001fefe4 = t604;
    *(uint8_t*)0x7fff001fefe3 = t605;
    *(uint8_t*)0x7fff001fefe2 = t606;
    *(uint8_t*)0x7fff001fefe1 = t607;
    *(uint64_t*)0x7fff001fefe0 = v8121;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t608;
    *(uint8_t*)0x7fff001fefde = t609;
    *(uint8_t*)0x7fff001fefdd = t610;
    *(uint8_t*)0x7fff001fefdc = t611;
    *(uint8_t*)0x7fff001fefdb = t612;
    *(uint8_t*)0x7fff001fefda = t613;
    *(uint8_t*)0x7fff001fefd9 = t614;
    *(uint64_t*)0x7fff001fefd8 = v8119;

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
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t651;
    *(uint8_t*)0x0 = t651;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t652;
    *(uint8_t*)0x0 = t652;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t653;
    *(uint8_t*)0x0 = t653;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t654;
    *(uint8_t*)0x0 = t654;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t655;
    *(uint8_t*)0x0 = t655;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t656;
    *(uint8_t*)0x0 = t656;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t657;
    *(uint8_t*)0x0 = t657;
```
