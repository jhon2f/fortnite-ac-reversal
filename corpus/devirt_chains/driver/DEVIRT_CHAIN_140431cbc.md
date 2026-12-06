# Devirtualized pseudocode — chain driver_140431cbc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140431cbc` |
| seed | `0x9065b200c72cfc4b` |
| insns_emulated | `4000` |
| expected_insns | `1979` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4e` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1837 |
| raw mem_writes | 5782 |
| stmts after lifting | 7619 |
| constant-only writes before fold | 5937 |
| constant-only writes after fold  | 5937 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 5285 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xf50
```

## CSE common sub-expressions

```
    t1 = (v3342 ^ v3350)
    t2 = (v3487 + v3545)
    t3 = (v3493 + v3664)
    t4 = (v4373 ^ v4369)
    t5 = (v4375 * v4369)
    t6 = (v4386 >> 0x3c)
    t7 = (v4395 >> 0x20)
    t8 = (v4397 >> (zext<64>(extract<7:0>(v4388)) & 0x3f))
    t9 = (v4404 ^ v4382)
   t10 = (v4435 * v4369)
   t11 = (v4448 ^ v4446)
   t12 = (v4450 * v4446)
   t13 = (v4461 >> 0x3c)
   t14 = (v4470 >> 0x20)
   t15 = (v4472 >> (zext<64>(extract<7:0>(v4463)) & 0x3f))
   t16 = (v4479 ^ v4457)
   t17 = (v4486 * v4446)
   t18 = (v4442 ^ v4493)
   t19 = (v4506 ^ v4504)
   t20 = (v4508 * v4504)
   t21 = (v4519 >> 0x3c)
   t22 = (v4528 >> 0x20)
   t23 = (v4530 >> (zext<64>(extract<7:0>(v4521)) & 0x3f))
   t24 = (v4544 ^ v4497)
   t25 = (v4537 ^ v4515)
   t26 = (v4553 * v4504)
   t27 = (v4560 ^ v4493)
   t28 = (v4571 ^ v4564)
   t29 = (v4573 | v4546)
   t30 = (v4589 ^ v4587)
   t31 = (v4591 * v4587)
   t32 = (v4602 >> 0x3c)
   t33 = (v4611 >> 0x20)
   t34 = (v4613 >> (zext<64>(extract<7:0>(v4604)) & 0x3f))
   t35 = (v4620 ^ v4598)
   t36 = (v4627 * v4587)
   t37 = (v4634 ^ v4493)
   t38 = (v4645 ^ v4638)
   t39 = (v4647 | v4580)
   t40 = concat(0x0, ((v4709 == 1) ? 0x1 : 0x0))
   t41 = (v4737 ^ v4735)
   t42 = (v4739 * v4735)
   t43 = (v4750 >> 0x3c)
   t44 = (v4759 >> 0x20)
   t45 = (v4761 >> (zext<64>(extract<7:0>(v4752)) & 0x3f))
   t46 = (v4768 ^ v4746)
   t47 = (v4775 * v4735)
   t48 = (v4782 ^ v4493)
   t49 = (v4786 - v4793)
   t50 = (v4809 + v4801)
   t51 = (v5288 ^ v5284)
   t52 = (v5290 * v5284)
   t53 = (v5301 >> 0x3c)
   t54 = (v5310 >> 0x20)
   t55 = (v5312 >> (zext<64>(extract<7:0>(v5303)) & 0x3f))
   t56 = (v5319 ^ v5297)
   t57 = (v5335 ^ v5333)
   t58 = (v5337 * v5333)
   t59 = (v5348 >> 0x3c)
   t60 = (v5357 >> 0x20)
   t61 = (v5359 >> (zext<64>(extract<7:0>(v5350)) & 0x3f))
   t62 = (v5326 * v5284)
   t63 = (v5366 ^ v5344)
   t64 = (v5377 * v5333)
   t65 = (v5384 ^ v5373)
   t66 = (v5397 ^ v5395)
   t67 = (v5399 * v5395)
   t68 = (v5410 >> 0x3c)
   t69 = (v5419 >> 0x20)
   t70 = (v5421 >> (zext<64>(extract<7:0>(v5412)) & 0x3f))
   t71 = (v5435 ^ v5388)
   t72 = (v5428 ^ v5406)
   t73 = (v5444 * v5395)
   t74 = (v5451 ^ v5373)
   t75 = (v5462 ^ v5455)
   t76 = (v5464 | v5437)
   t77 = concat(0x0, ((v5528 == 1) ? 0x1 : 0x0))
   t78 = (v5541 ^ v5539)
   t79 = (v5543 * v5539)
   t80 = (v5554 >> 0x3c)
   t81 = (v5563 >> 0x20)
   t82 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
   t83 = (v5572 ^ v5550)
   t84 = (v5579 * v5539)
   t85 = (v5586 ^ v5373)
   t86 = concat(0x0, ((v5605 == 1) ? 0x1 : 0x0))
   t87 = (v5624 ^ v5622)
   t88 = (v5626 * v5622)
   t89 = (v5637 >> 0x3c)
   t90 = (v5646 >> 0x20)
   t91 = (v5648 >> (zext<64>(extract<7:0>(v5639)) & 0x3f))
   t92 = (v5655 ^ v5633)
   t93 = (v5662 * v5622)
   t94 = (v5669 ^ v5373)
   t95 = (v5691 - v4863)
   t96 = (v5725 + v5717)
   t97 = (v5820 - v5816)
   t98 = (v5814 - v5816)
   t99 = -(v5816)
  t100 = (v6139 * v6141)
  t101 = (v6143 + v6149)
  t102 = (v6165 * v6141)
  t103 = (v6149 + v6141)
  t104 = (v6167 + v6149)
  t105 = (v6171 - v6181)
  t106 = (v6173 - v6181)
  t107 = zext<?>(v6221)
  t108 = zext<?>(v6224)
  t109 = zext<?>(v6232)
  t110 = zext<?>(v6235)
  t111 = zext<?>(v6243)
  t112 = zext<?>(v6252)
  t113 = zext<?>(v6261)
  t114 = zext<?>(v6269)
  t115 = zext<?>(v6278)
  t116 = zext<?>(v6281)
  t117 = zext<?>(v6290)
  t118 = (v6298 >> 0x18)
  t119 = zext<?>(v6307)
  t120 = zext<?>(v6310)
  t121 = (v6318 >> 0x17)
  t122 = zext<?>(v6329)
  t123 = concat(0x0, (((~(v6346) & ~(v6350)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6362)
  t125 = zext<?>(v6373)
  t126 = zext<?>(v6382)
  t127 = (v6383 << 0x18)
  t128 = (v6291 | v6393)
  t129 = zext<?>(v6407)
  t130 = (v6415 >> 0x30)
  t131 = (v6320 >> 0x2f)
  t132 = zext<?>(v6431)
  t133 = zext<?>(v6439)
  t134 = concat(0x0, (((~(v6456) & ~(v6460)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6471)
  t136 = concat(0x0, ((v6478 == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6482)
  t138 = zext<?>(v6490)
  t139 = zext<?>(v6498)
  t140 = concat(extract<63:16>(v6417), (extract<15:0>(v6417) + zext<?>(v6509)))
  t141 = zext<?>(v6540)
  t142 = zext<?>(v6549)
  t143 = (v6550 << 0x30)
  t144 = (v6400 & v6565)
  t145 = (v6567 | v6558)
  t146 = (v6181 + v6121)
  t147 = (v6597 - v6589)
  t148 = (v6607 * v6574)
  t149 = (v6599 + v6574)
  t150 = (v6609 + v6599)
  t151 = (v6669 + v6661)
  t152 = concat(extract<63:8>(v6440), 0x1)
  t153 = (v7235 - v6932)
  t154 = (v7243 - v6932)
  t155 = (v7251 + v3644)
  t156 = (v7299 + v7291)
  t157 = (v7365 - v7367)
  t158 = (v7377 + v7367)
  t159 = (v7391 - v7381)
  t160 = (v7393 - v7381)
  t161 = (v7476 * v7478)
  t162 = (v7517 * v7478)
  t163 = (v7519 * v7497)
  t164 = (v7592 * v7594)
  t165 = (v7610 * v7594)
  t166 = (v7616 - v7642)
  t167 = (v7624 - v7642)
  t168 = -(v7642)
  t169 = (v7753 + v5673)
  t170 = (v8543 ^ v8551)
  t171 = (v8688 + v8746)
  t172 = (v8690 + v8784)
  t173 = (v8692 + v8784)
  t174 = (v8694 + v8865)
  t175 = (v8711 + v9399)
  t176 = (v9407 - v9416)
  t177 = (v9434 - v9399)
  t178 = (v9424 - v9450)
  t179 = (v9462 + v9454)
  t180 = (v9399 + v8718)
  t181 = (v9472 + v9450)
  t182 = (v9488 + v9480)
  t183 = (v9574 ^ v9570)
  t184 = (v9576 * v9570)
  t185 = (v9587 >> 0x3c)
  t186 = (v9596 >> 0x20)
  t187 = (v9598 >> (zext<64>(extract<7:0>(v9589)) & 0x3f))
  t188 = (v9605 ^ v9583)
  t189 = (v9636 * v9570)
  t190 = (v9649 ^ v9647)
  t191 = (v9651 * v9647)
  t192 = (v9662 >> 0x3c)
  t193 = (v9671 >> 0x20)
  t194 = (v9673 >> (zext<64>(extract<7:0>(v9664)) & 0x3f))
  t195 = (v9680 ^ v9658)
  t196 = (v9687 * v9647)
  t197 = (v9643 ^ v9694)
  t198 = (v9707 ^ v9705)
  t199 = (v9709 * v9705)
  t200 = (v9720 >> 0x3c)
  t201 = (v9729 >> 0x20)
  t202 = (v9731 >> (zext<64>(extract<7:0>(v9722)) & 0x3f))
  t203 = (v9745 ^ v9698)
  t204 = (v9738 ^ v9716)
  t205 = (v9754 * v9705)
  t206 = (v9761 ^ v9694)
  t207 = (v9772 ^ v9765)
  t208 = (v9774 | v9747)
  t209 = (v9790 ^ v9788)
  t210 = (v9792 * v9788)
  t211 = (v9803 >> 0x3c)
  t212 = (v9812 >> 0x20)
  t213 = (v9814 >> (zext<64>(extract<7:0>(v9805)) & 0x3f))
  t214 = (v9821 ^ v9799)
  t215 = (v9828 * v9788)
  t216 = (v9835 ^ v9694)
  t217 = (v9846 ^ v9839)
  t218 = (v9848 | v9781)
  t219 = concat(0x0, ((v9910 == 1) ? 0x1 : 0x0))
  t220 = zext<?>(v9916)
  t221 = (v9939 ^ v9937)
  t222 = (v9941 * v9937)
  t223 = (v9952 >> 0x3c)
  t224 = (v9961 >> 0x20)
  t225 = (v9963 >> (zext<64>(extract<7:0>(v9954)) & 0x3f))
  t226 = (v9970 ^ v9948)
  t227 = (v9977 * v9937)
  t228 = (v9984 ^ v9694)
  t229 = (v9988 - v9995)
  t230 = (v10011 + v10003)
  t231 = (v10013 * v9924)
  t232 = (v10021 + v9995)
  t233 = (v10253 - v10065)
  t234 = (v10453 - v10065)
  t235 = (v10460 - v10276)
  t236 = (v10476 + v10468)
  t237 = (v10490 ^ v10486)
  t238 = (v10492 * v10486)
  t239 = (v10503 >> 0x3c)
  t240 = (v10512 >> 0x20)
  t241 = (v10514 >> (zext<64>(extract<7:0>(v10505)) & 0x3f))
  t242 = (v10521 ^ v10499)
  t243 = (v10537 ^ v10535)
  t244 = (v10539 * v10535)
  t245 = (v10550 >> 0x3c)
  t246 = (v10559 >> 0x20)
  t247 = (v10561 >> (zext<64>(extract<7:0>(v10552)) & 0x3f))
  t248 = (v10528 * v10486)
  t249 = (v10568 ^ v10546)
  t250 = (v10579 * v10535)
  t251 = (v10586 ^ v10575)
  t252 = (v10599 ^ v10597)
  t253 = (v10601 * v10597)
  t254 = (v10612 >> 0x3c)
  t255 = (v10621 >> 0x20)
  t256 = (v10623 >> (zext<64>(extract<7:0>(v10614)) & 0x3f))
  t257 = (v10637 ^ v10590)
  t258 = (v10630 ^ v10608)
  t259 = (v10646 * v10597)
  t260 = (v10653 ^ v10575)
  t261 = (v10664 ^ v10657)
  t262 = (v10688 + v10065)
  t263 = (v10698 - v10690)
  t264 = (v10666 | v10639)
  t265 = concat(0x0, ((v10730 == 1) ? 0x1 : 0x0))
  t266 = (v10743 ^ v10741)
  t267 = (v10745 * v10741)
  t268 = (v10756 >> 0x3c)
  t269 = (v10765 >> 0x20)
  t270 = (v10767 >> (zext<64>(extract<7:0>(v10758)) & 0x3f))
  t271 = (v10774 ^ v10752)
  t272 = (v10781 * v10741)
  t273 = (v10788 ^ v10575)
  t274 = concat(0x0, ((v10807 == 1) ? 0x1 : 0x0))
  t275 = (v10826 ^ v10824)
  t276 = (v10828 * v10824)
  t277 = (v10839 >> 0x3c)
  t278 = (v10848 >> 0x20)
  t279 = (v10850 >> (zext<64>(extract<7:0>(v10841)) & 0x3f))
  t280 = (v10857 ^ v10835)
  t281 = (v10864 * v10824)
  t282 = (v10871 ^ v10575)
  t283 = (v10893 - v10065)
  t284 = (v10895 - v10276)
  t285 = (v10927 + v10919)
  t286 = (v10690 + v8582)
  t287 = (v11022 - v11018)
  t288 = (v11016 - v11018)
  t289 = (v11038 - v11034)
  t290 = (v11058 - v11018)
  t291 = (v11060 - v11034)
  t292 = (v11117 - v11018)
  t293 = (v11125 - v11034)
  t294 = (v11141 - v11018)
  t295 = (v11149 - v11034)
  t296 = (v11018 + v10999)
  t297 = (v11165 + v11034)
  t298 = (v11181 * v11183)
  t299 = (v11103 - v11185)
  t300 = (v11133 - v11185)
  t301 = (v11157 - v11185)
  t302 = (v11173 + v11185)
  t303 = (v11197 - v11230)
  t304 = (v11205 - v11230)
  t305 = (v11213 + v11230)
  t306 = (v11301 | v11032)
  t307 = (v11341 * v11343)
  t308 = (v11345 + v11351)
  t309 = (v11367 * v11343)
  t310 = (v11351 + v11343)
  t311 = (v11369 + v11351)
  t312 = (v11373 - v11383)
  t313 = (v11387 * v11303)
  t314 = (v11375 - v11383)
  t315 = (v11399 - v11395)
  t316 = zext<?>(v11423)
  t317 = zext<?>(v11426)
  t318 = zext<?>(v11434)
  t319 = zext<?>(v11437)
  t320 = zext<?>(v11445)
  t321 = zext<?>(v11454)
  t322 = zext<?>(v11463)
  t323 = zext<?>(v11471)
  t324 = zext<?>(v11480)
  t325 = zext<?>(v11483)
  t326 = zext<?>(v11492)
  t327 = (v11500 >> 0x18)
  t328 = zext<?>(v11509)
  t329 = zext<?>(v11512)
  t330 = (v11520 >> 0x17)
  t331 = zext<?>(v11531)
  t332 = concat(0x0, (((~(v11548) & ~(v11552)) == 1) ? 0x1 : 0x0))
  t333 = zext<?>(v11564)
  t334 = zext<?>(v11575)
  t335 = zext<?>(v11584)
  t336 = (v11585 << 0x18)
  t337 = (v11493 | v11595)
  t338 = zext<?>(v11609)
  t339 = (v11617 >> 0x30)
  t340 = (v11522 >> 0x2f)
  t341 = zext<?>(v11633)
  t342 = zext<?>(v11641)
  t343 = concat(0x0, (((~(v11658) & ~(v11662)) == 1) ? 0x1 : 0x0))
  t344 = zext<?>(v11673)
  t345 = concat(0x0, ((v11680 == 1) ? 0x1 : 0x0))
  t346 = zext<?>(v11684)
  t347 = zext<?>(v11692)
  t348 = zext<?>(v11700)
  t349 = concat(extract<63:16>(v11619), (extract<15:0>(v11619) + zext<?>(v11711)))
  t350 = zext<?>(v11742)
  t351 = zext<?>(v11751)
  t352 = (v11752 << 0x30)
  t353 = (v11602 & v11767)
  t354 = (v11769 | v11760)
  t355 = (v11383 + v11323)
  t356 = (v11783 + v11395)
  t357 = (v11799 - v11791)
  t358 = (v11809 * v11776)
  t359 = (v11801 + v11776)
  t360 = (v11811 + v11801)
  t361 = (v11815 - v11415)
  t362 = (v11817 - v11415)
  t363 = (v11791 + v11415)
  t364 = (v11871 + v11863)
  t365 = (v11937 * v11945)
  t366 = (v11917 + v11947)
  t367 = (v11913 - v11947)
  t368 = (v11933 + v11959)
  t369 = (v11951 + v11975)
  t370 = (v11959 - v11975)
  t371 = concat(extract<63:8>(v11642), 0x0)
  t372 = (v12103 | v11945)
  t373 = (v12132 * v12117)
  t374 = (0x1f3d3 + (v12324 + v12326))
  t375 = concat(extract<63:8>(v12021), 0x0)
  t376 = (v12437 - v12134)
  t377 = (v12445 - v12134)
  t378 = (v12453 + v8845)
  t379 = (v12501 + v12493)
  t380 = (v12567 - v12569)
  t381 = (v12571 * v12138)
  t382 = (v12579 + v12569)
  t383 = (v12593 - v12583)
  t384 = (v12595 - v12583)
  t385 = (v12678 * v12680)
  t386 = (v12688 * v12680)
  t387 = (v12701 * v12699)
  t388 = (v12703 + v12682)
  t389 = (v12695 * v12676)
  t390 = (v12719 * v12680)
  t391 = (v12721 * v12699)
  t392 = (v12723 + v12715)
  t393 = (v12727 + v12715)
  t394 = (v12707 + v12749)
  t395 = (v12739 - v12749)
  t396 = (v12794 * v12796)
  t397 = (v12798 + v12802)
  t398 = (v12812 * v12796)
  t399 = (v12796 + v12802)
  t400 = (v12814 + v12802)
  t401 = (v12818 - v12844)
  t402 = (v12848 * v12686)
  t403 = (v12826 - v12844)
  t404 = (v12860 - v12856)
  t405 = (v12834 - v12844)
  t406 = (v12880 - v12856)
  t407 = (v12888 - v12876)
  t408 = (v12844 + v10991)
  t409 = (v12908 + v12856)
  t410 = (v12916 + v12876)
  t411 = (v12955 + v10875)
  t412 = (v13037 * v12686)
  t413 = (v13031 - v13045)
  t414 = (v13057 + v13049)
  t415 = (v13049 - v13067)
  t416 = (v13079 + v13071)
  t417 = (v13101 + v13093)
  t418 = (v13115 + v13045)
  t419 = (v13123 + v13067)
  t420 = (v13155 + v13147)
  t421 = (v13157 + v12328)
  t422 = extract<63:56>(v2048)
  t423 = extract<55:48>(v2048)
  t424 = extract<47:40>(v2048)
  t425 = extract<39:32>(v2048)
  t426 = extract<31:24>(v2048)
  t427 = extract<23:16>(v2048)
  t428 = extract<15:8>(v2048)
  t429 = extract<63:56>(v2050)
  t430 = extract<55:48>(v2050)
  t431 = extract<47:40>(v2050)
  t432 = extract<39:32>(v2050)
  t433 = extract<31:24>(v2050)
  t434 = extract<23:16>(v2050)
  t435 = extract<15:8>(v2050)
  t436 = extract<63:56>(v2054)
  t437 = extract<55:48>(v2054)
  t438 = extract<47:40>(v2054)
  t439 = extract<39:32>(v2054)
  t440 = extract<31:24>(v2054)
  t441 = extract<23:16>(v2054)
  t442 = extract<15:8>(v2054)
  t443 = extract<63:56>(v2058)
  t444 = extract<55:48>(v2058)
  t445 = extract<47:40>(v2058)
  t446 = extract<39:32>(v2058)
  t447 = extract<31:24>(v2058)
  t448 = extract<23:16>(v2058)
  t449 = extract<15:8>(v2058)
  t450 = extract<63:56>(v2056)
  t451 = extract<55:48>(v2056)
  t452 = extract<47:40>(v2056)
  t453 = extract<39:32>(v2056)
  t454 = extract<31:24>(v2056)
  t455 = extract<23:16>(v2056)
  t456 = extract<15:8>(v2056)
  t457 = extract<63:56>(v2051)
  t458 = extract<55:48>(v2051)
  t459 = extract<47:40>(v2051)
  t460 = extract<39:32>(v2051)
  t461 = extract<31:24>(v2051)
  t462 = extract<23:16>(v2051)
  t463 = extract<15:8>(v2051)
  t464 = extract<63:56>(v2053)
  t465 = extract<55:48>(v2053)
  t466 = extract<47:40>(v2053)
  t467 = extract<39:32>(v2053)
  t468 = extract<31:24>(v2053)
  t469 = extract<23:16>(v2053)
  t470 = extract<15:8>(v2053)
  t471 = extract<63:56>(v2055)
  t472 = extract<55:48>(v2055)
  t473 = extract<47:40>(v2055)
  t474 = extract<39:32>(v2055)
  t475 = extract<31:24>(v2055)
  t476 = extract<23:16>(v2055)
  t477 = extract<15:8>(v2055)
  t478 = extract<63:56>(v2057)
  t479 = extract<55:48>(v2057)
  t480 = extract<47:40>(v2057)
  t481 = extract<39:32>(v2057)
  t482 = extract<31:24>(v2057)
  t483 = extract<23:16>(v2057)
  t484 = extract<15:8>(v2057)
  t485 = extract<63:56>(v2403)
  t486 = extract<55:48>(v2403)
  t487 = extract<47:40>(v2403)
  t488 = extract<39:32>(v2403)
  t489 = extract<31:24>(v2403)
  t490 = extract<23:16>(v2403)
  t491 = extract<15:8>(v2403)
  t492 = extract<63:56>(v2059)
  t493 = extract<55:48>(v2059)
  t494 = extract<47:40>(v2059)
  t495 = extract<39:32>(v2059)
  t496 = extract<31:24>(v2059)
  t497 = extract<23:16>(v2059)
  t498 = extract<15:8>(v2059)
  t499 = extract<63:56>(v2049)
  t500 = extract<55:48>(v2049)
  t501 = extract<47:40>(v2049)
  t502 = extract<39:32>(v2049)
  t503 = extract<31:24>(v2049)
  t504 = extract<23:16>(v2049)
  t505 = extract<15:8>(v2049)
  t506 = extract<63:56>(v3350)
  t507 = extract<55:48>(v3350)
  t508 = extract<47:40>(v3350)
  t509 = extract<39:32>(v3350)
  t510 = extract<31:24>(v3350)
  t511 = extract<23:16>(v3350)
  t512 = extract<15:8>(v3350)
  t513 = extract<63:56>(v3363)
  t514 = extract<55:48>(v3363)
  t515 = extract<47:40>(v3363)
  t516 = extract<39:32>(v3363)
  t517 = extract<31:24>(v3363)
  t518 = extract<23:16>(v3363)
  t519 = extract<15:8>(v3363)
  t520 = extract<63:56>(v3394)
  t521 = extract<55:48>(v3394)
  t522 = extract<47:40>(v3394)
  t523 = extract<39:32>(v3394)
  t524 = extract<31:24>(v3394)
  t525 = extract<23:16>(v3394)
  t526 = extract<15:8>(v3394)
  t527 = extract<63:56>(v3420)
  t528 = extract<55:48>(v3420)
  t529 = extract<47:40>(v3420)
  t530 = extract<39:32>(v3420)
  t531 = extract<31:24>(v3420)
  t532 = extract<23:16>(v3420)
  t533 = extract<15:8>(v3420)
  t534 = extract<63:56>(v3433)
  t535 = extract<55:48>(v3433)
  t536 = extract<47:40>(v3433)
  t537 = extract<39:32>(v3433)
  t538 = extract<31:24>(v3433)
  t539 = extract<23:16>(v3433)
  t540 = extract<15:8>(v3433)
  t541 = extract<63:56>(v3448)
  t542 = extract<55:48>(v3448)
  t543 = extract<47:40>(v3448)
  t544 = extract<39:32>(v3448)
  t545 = extract<31:24>(v3448)
  t546 = extract<23:16>(v3448)
  t547 = extract<15:8>(v3448)
  t548 = extract<63:56>(v3461)
  t549 = extract<55:48>(v3461)
  t550 = extract<47:40>(v3461)
  t551 = extract<39:32>(v3461)
  t552 = extract<31:24>(v3461)
  t553 = extract<23:16>(v3461)
  t554 = extract<15:8>(v3461)
  t555 = extract<63:56>(v3602)
  t556 = extract<55:48>(v3602)
  t557 = extract<47:40>(v3602)
  t558 = extract<39:32>(v3602)
  t559 = extract<31:24>(v3602)
  t560 = extract<23:16>(v3602)
  t561 = extract<15:8>(v3602)
  t562 = extract<63:56>(v3621)
  t563 = extract<55:48>(v3621)
  t564 = extract<47:40>(v3621)
  t565 = extract<39:32>(v3621)
  t566 = extract<31:24>(v3621)
  t567 = extract<23:16>(v3621)
  t568 = extract<15:8>(v3621)
  t569 = extract<63:56>(v3683)
  t570 = extract<55:48>(v3683)
  t571 = extract<47:40>(v3683)
  t572 = extract<39:32>(v3683)
  t573 = extract<31:24>(v3683)
  t574 = extract<23:16>(v3683)
  t575 = extract<15:8>(v3683)
  t576 = (v5590 - v5597)
  t577 = extract<63:56>(v5673)
  t578 = extract<55:48>(v5673)
  t579 = extract<47:40>(v5673)
  t580 = extract<39:32>(v5673)
  t581 = extract<31:24>(v5673)
  t582 = extract<23:16>(v5673)
  t583 = extract<15:8>(v5673)
  t584 = extract<31:0>(v6219)
  t585 = (v6221 & 0xffffff)
  t586 = (v6232 & 0x71f317)
  t587 = (v6235 + v6235)
  t588 = (extract<31:0>(v5286) + 0xfff1f317)
  t589 = (v6252 & 0xffffff)
  t590 = -(v6243)
  t591 = extract<31:0>((v6219 + v6270))
  t592 = (v6278 + 0xfff1f317)
  t593 = (v6281 & 0xffffff)
  t594 = extract<31:0>(v6300)
  t595 = (v6307 & 0xffffff)
  t596 = (extract<31:0>(v6322) & 0x8a97)
  t597 = (v6290 - v6261)
  t598 = (v6261 - v6224)
  t599 = ((extract<31:0>(v6300) + 0xff80454b) + zext<?>(v6356))
  t600 = (v6362 - v6329)
  t601 = (v6373 - extract<31:0>(v6352))
  t602 = (v6382 & 0xffffff)
  t603 = (extract<31:0>(v6424) & 0x14f1)
  t604 = (v6362 & 0xffffff)
  t605 = (v6407 - v6439)
  t606 = (v6329 + extract<31:0>(v6352))
  t607 = (extract<31:0>(v6480) & extract<31:0>(v6352))
  t608 = (v6482 | extract<31:0>(v6462))
  t609 = (v6490 + v6431)
  t610 = (v6439 - v6310)
  t611 = (extract<31:0>(v6515) - v6498)
  t612 = (v6540 + 0xffff8a78)
  t613 = extract<63:56>(v6091)
  t614 = extract<55:48>(v6091)
  t615 = extract<47:40>(v6091)
  t616 = extract<39:32>(v6091)
  t617 = extract<31:24>(v6091)
  t618 = extract<23:16>(v6091)
  t619 = extract<15:8>(v6091)
  t620 = extract<63:56>(v6685)
  t621 = extract<55:48>(v6685)
  t622 = extract<47:40>(v6685)
  t623 = extract<39:32>(v6685)
  t624 = extract<31:24>(v6685)
  t625 = extract<23:16>(v6685)
  t626 = extract<15:8>(v6685)
  t627 = extract<63:56>(v6922)
  t628 = extract<55:48>(v6922)
  t629 = extract<47:40>(v6922)
  t630 = extract<39:32>(v6922)
  t631 = extract<31:24>(v6922)
  t632 = extract<23:16>(v6922)
  t633 = extract<15:8>(v6922)
  t634 = extract<63:56>(v7315)
  t635 = extract<55:48>(v7315)
  t636 = extract<47:40>(v7315)
  t637 = extract<39:32>(v7315)
  t638 = extract<31:24>(v7315)
  t639 = extract<23:16>(v7315)
  t640 = extract<15:8>(v7315)
  t641 = extract<63:56>(v7437)
  t642 = extract<55:48>(v7437)
  t643 = extract<47:40>(v7437)
  t644 = extract<39:32>(v7437)
  t645 = extract<31:24>(v7437)
  t646 = extract<23:16>(v7437)
  t647 = extract<15:8>(v7437)
  t648 = extract<63:56>(v7573)
  t649 = extract<55:48>(v7573)
  t650 = extract<47:40>(v7573)
  t651 = extract<39:32>(v7573)
  t652 = extract<31:24>(v7573)
  t653 = extract<23:16>(v7573)
  t654 = extract<15:8>(v7573)
  t655 = extract<63:56>(v7730)
  t656 = extract<55:48>(v7730)
  t657 = extract<47:40>(v7730)
  t658 = extract<39:32>(v7730)
  t659 = extract<31:24>(v7730)
  t660 = extract<23:16>(v7730)
  t661 = extract<15:8>(v7730)
  t662 = extract<63:56>(v7979)
  t663 = extract<55:48>(v7979)
  t664 = extract<47:40>(v7979)
  t665 = extract<39:32>(v7979)
  t666 = extract<31:24>(v7979)
  t667 = extract<23:16>(v7979)
  t668 = extract<15:8>(v7979)
  t669 = extract<63:56>(v8551)
  t670 = extract<55:48>(v8551)
  t671 = extract<47:40>(v8551)
  t672 = extract<39:32>(v8551)
  t673 = extract<31:24>(v8551)
  t674 = extract<23:16>(v8551)
  t675 = extract<15:8>(v8551)
  t676 = extract<63:56>(v8564)
  t677 = extract<55:48>(v8564)
  t678 = extract<47:40>(v8564)
  t679 = extract<39:32>(v8564)
  t680 = extract<31:24>(v8564)
  t681 = extract<23:16>(v8564)
  t682 = extract<15:8>(v8564)
  t683 = extract<63:56>(v8595)
  t684 = extract<55:48>(v8595)
  t685 = extract<47:40>(v8595)
  t686 = extract<39:32>(v8595)
  t687 = extract<31:24>(v8595)
  t688 = extract<23:16>(v8595)
  t689 = extract<15:8>(v8595)
  t690 = extract<63:56>(v8621)
  t691 = extract<55:48>(v8621)
  t692 = extract<47:40>(v8621)
  t693 = extract<39:32>(v8621)
  t694 = extract<31:24>(v8621)
  t695 = extract<23:16>(v8621)
  t696 = extract<15:8>(v8621)
  t697 = extract<63:56>(v8634)
  t698 = extract<55:48>(v8634)
  t699 = extract<47:40>(v8634)
  t700 = extract<39:32>(v8634)
  t701 = extract<31:24>(v8634)
  t702 = extract<23:16>(v8634)
  t703 = extract<15:8>(v8634)
  t704 = extract<63:56>(v8649)
  t705 = extract<55:48>(v8649)
  t706 = extract<47:40>(v8649)
  t707 = extract<39:32>(v8649)
  t708 = extract<31:24>(v8649)
  t709 = extract<23:16>(v8649)
  t710 = extract<15:8>(v8649)
  t711 = extract<63:56>(v8662)
  t712 = extract<55:48>(v8662)
  t713 = extract<47:40>(v8662)
  t714 = extract<39:32>(v8662)
  t715 = extract<31:24>(v8662)
  t716 = extract<23:16>(v8662)
  t717 = extract<15:8>(v8662)
  t718 = extract<63:56>(v8803)
  t719 = extract<55:48>(v8803)
  t720 = extract<47:40>(v8803)
  t721 = extract<39:32>(v8803)
  t722 = extract<31:24>(v8803)
  t723 = extract<23:16>(v8803)
  t724 = extract<15:8>(v8803)
  t725 = extract<63:56>(v8822)
  t726 = extract<55:48>(v8822)
  t727 = extract<47:40>(v8822)
  t728 = extract<39:32>(v8822)
  t729 = extract<31:24>(v8822)
  t730 = extract<23:16>(v8822)
  t731 = extract<15:8>(v8822)
  t732 = extract<63:56>(v8884)
  t733 = extract<55:48>(v8884)
  t734 = extract<47:40>(v8884)
  t735 = extract<39:32>(v8884)
  t736 = extract<31:24>(v8884)
  t737 = extract<23:16>(v8884)
  t738 = extract<15:8>(v8884)
  t739 = extract<63:56>(v9502)
  t740 = extract<55:48>(v9502)
  t741 = extract<47:40>(v9502)
  t742 = extract<39:32>(v9502)
  t743 = extract<31:24>(v9502)
  t744 = extract<23:16>(v9502)
  t745 = extract<15:8>(v9502)
  t746 = (extract<31:0>(v9914) & 0x1)
  t747 = extract<63:56>(v9917)
  t748 = extract<55:48>(v9917)
  t749 = extract<47:40>(v9917)
  t750 = extract<39:32>(v9917)
  t751 = extract<31:24>(v9916)
  t752 = extract<23:16>(v9916)
  t753 = extract<15:8>(v9916)
  t754 = (v10792 - v10799)
  t755 = extract<63:56>(v10875)
  t756 = extract<55:48>(v10875)
  t757 = extract<47:40>(v10875)
  t758 = extract<39:32>(v10875)
  t759 = extract<31:24>(v10875)
  t760 = extract<23:16>(v10875)
  t761 = extract<15:8>(v10875)
  t762 = extract<63:56>(v10970)
  t763 = extract<55:48>(v10970)
  t764 = extract<47:40>(v10970)
  t765 = extract<39:32>(v10970)
  t766 = extract<31:24>(v10970)
  t767 = extract<23:16>(v10970)
  t768 = extract<15:8>(v10970)
  t769 = extract<63:56>(v11303)
  t770 = extract<55:48>(v11303)
  t771 = extract<47:40>(v11303)
  t772 = extract<39:32>(v11303)
  t773 = extract<31:24>(v11303)
  t774 = extract<23:16>(v11303)
  t775 = extract<15:8>(v11303)
  t776 = extract<31:0>(v11421)
  t777 = (v11423 & 0xffffff)
  t778 = (v11434 & 0x71f317)
  t779 = (v11437 + v11437)
  t780 = (extract<31:0>(v10488) + 0xfff1f317)
  t781 = (v11454 & 0xffffff)
  t782 = -(v11445)
  t783 = extract<31:0>((v11421 + v11472))
  t784 = (v11480 + 0xfff1f317)
  t785 = (v11483 & 0xffffff)
  t786 = extract<31:0>(v11502)
  t787 = (v11509 & 0xffffff)
  t788 = (extract<31:0>(v11524) & 0x8a97)
  t789 = (v11492 - v11463)
  t790 = (v11463 - v11426)
  t791 = ((extract<31:0>(v11502) + 0xff80454b) + zext<?>(v11558))
  t792 = (v11564 - v11531)
  t793 = (v11575 - extract<31:0>(v11554))
  t794 = (v11584 & 0xffffff)
  t795 = (extract<31:0>(v11626) & 0x14f1)
  t796 = (v11564 & 0xffffff)
  t797 = (v11609 - v11641)
  t798 = (v11531 + extract<31:0>(v11554))
  t799 = (extract<31:0>(v11682) & extract<31:0>(v11554))
  t800 = (v11684 | extract<31:0>(v11664))
  t801 = (v11692 + v11633)
  t802 = (v11641 - v11512)
  t803 = extract<63:56>(v11729)
  t804 = extract<55:48>(v11729)
  t805 = extract<47:40>(v11729)
  t806 = extract<39:32>(v11729)
  t807 = extract<31:24>(v11729)
  t808 = extract<23:16>(v11729)
  t809 = extract<15:8>(v11729)
  t810 = (extract<31:0>(v11717) - v11700)
  t811 = (v11742 + 0xffff8a78)
  t812 = extract<63:56>(v12328)
  t813 = extract<55:48>(v12328)
  t814 = extract<47:40>(v12328)
  t815 = extract<39:32>(v12328)
  t816 = extract<31:24>(v12328)
  t817 = extract<23:16>(v12328)
  t818 = extract<15:8>(v12328)
  t819 = extract<63:56>(v11293)
  t820 = extract<55:48>(v11293)
  t821 = extract<47:40>(v11293)
  t822 = extract<39:32>(v11293)
  t823 = extract<31:24>(v11293)
  t824 = extract<23:16>(v11293)
  t825 = extract<15:8>(v11293)
  t826 = extract<63:56>(v11887)
  t827 = extract<55:48>(v11887)
  t828 = extract<47:40>(v11887)
  t829 = extract<39:32>(v11887)
  t830 = extract<31:24>(v11887)
  t831 = extract<23:16>(v11887)
  t832 = extract<15:8>(v11887)
  t833 = extract<63:56>(v12021)
  t834 = extract<55:48>(v12021)
  t835 = extract<47:40>(v12021)
  t836 = extract<39:32>(v12021)
  t837 = extract<31:24>(v12021)
  t838 = extract<23:16>(v12021)
  t839 = extract<15:8>(v12021)
  t840 = extract<63:56>(v12517)
  t841 = extract<55:48>(v12517)
  t842 = extract<47:40>(v12517)
  t843 = extract<39:32>(v12517)
  t844 = extract<31:24>(v12517)
  t845 = extract<23:16>(v12517)
  t846 = extract<15:8>(v12517)
  t847 = extract<63:56>(v12639)
  t848 = extract<55:48>(v12639)
  t849 = extract<47:40>(v12639)
  t850 = extract<39:32>(v12639)
  t851 = extract<31:24>(v12639)
  t852 = extract<23:16>(v12639)
  t853 = extract<15:8>(v12639)
  t854 = extract<63:56>(v12775)
  t855 = extract<55:48>(v12775)
  t856 = extract<47:40>(v12775)
  t857 = extract<39:32>(v12775)
  t858 = extract<31:24>(v12775)
  t859 = extract<23:16>(v12775)
  t860 = extract<15:8>(v12775)
  t861 = extract<63:56>(v12932)
  t862 = extract<55:48>(v12932)
  t863 = extract<47:40>(v12932)
  t864 = extract<39:32>(v12932)
  t865 = extract<31:24>(v12932)
  t866 = extract<23:16>(v12932)
  t867 = extract<15:8>(v12932)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142694165: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141bfc476: mov rbp, rsp
    rbp = v2783;

    // 0x141bfc480: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141bfc488: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141bfc497: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v2744;

    // 0x141bfc4b6: mov rbx, rax
    rbx = v2833;

    // 0x141bfc4d7: mov r8, rcx
    r8 = v2864;

    // 0x141bfc4da: mov rsi, rcx
    rsi = v2864;

    // 0x141bfc4dd: xor r8, rdx
    r8 = v2866;

    // 0x141bfc4e4: mov rcx, r8
    rcx = v2879;

    // 0x141bfc4eb: mov r13, r8
    r13 = v2879;

    // 0x141bfc502: mov r10, rsi
    r10 = v2870;

    // 0x141bfc505: xor r10, r8
    r10 = v2915;

    // 0x141bfc50c: mov rcx, r10
    rcx = v2926;

    // 0x141bfc513: mov r11, r10
    r11 = v2926;

    // 0x141bfc54e: mov r10, rsi
    r10 = v2870;

    // 0x141bfc555: xor r10, rdx
    r10 = v3006;

    // 0x141bfc55c: mov rcx, r10
    rcx = v3028;

    // 0x141bfc563: mov r11, r10
    r11 = v3028;

    // 0x141bfc592: or rcx, r8
    rcx = v2986;

    // 0x141bfc5a2: mov r10, rsi
    r10 = v2870;

    // 0x141bfc5a5: xor r10, r8
    r10 = v3120;

    // 0x141bfc5ac: mov rcx, r10
    rcx = v3131;

    // 0x141bfc5b3: mov r11, r10
    r11 = v3131;

    // 0x141bfc5f4: imul rcx, rsi
    rcx = v3230;

    // 0x141bfc62d: add r9, rax
    r9 = v3311;

    // 0x141bfc64a: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x141bfc656: xor rcx, rax
    rcx = t1;

    // 0x141bfc660: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141bfc66b: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141bfc680: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141bfc689: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x141bfc698: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141bfc6a0: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x141bfc6af: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x141bfc6be: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x141bfc6cd: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x141bfc6d5: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x141bfc6da: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141bfc6e2: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141bfc70d: mov r9, r8
    r9 = v3446;

    // 0x141bfc724: add r11, r10
    r11 = t2;

    // 0x141bfc74c: add rdi, rax
    rdi = v3489;

    // 0x141bfc753: add rsi, rax
    rsi = v3491;

    // 0x141bfc764: mov rax, r14
    rax = v2820;

    // 0x141bfc785: add rdx, r14
    rdx = t3;

    // 0x141bfc7c6: mov rsi, rax
    rsi = v3642;

    // 0x141bfc7c9: mov r14, qword ptr [rbp - 0x10]
    r14 = v2805;

    // 0x141bfc7e4: mov r8, rcx
    r8 = v3733;

    // 0x141bfc7fd: mov rdi, rax
    rdi = v3819;

    // 0x141bfc813: sub rax, rdx
    rax = v3840;

    // 0x141bfc823: lea rax, [rdx + rbx]
    rax = v3266;

    // 0x141bfc867: add rbx, rcx
    rbx = v3266;

    // 0x141bfc86a: sub rax, rcx
    rax = v3921;

    // 0x141bfc890: mov rbx, rsi
    rbx = v3755;

    // 0x141bfc896: mov rax, qword ptr [rbp - 0x68]
    rax = v2833;

    // 0x141bfc8aa: mov rax, qword ptr [rbp - 0x20]
    rax = v3212;

    // 0x141bfc8ae: imul r12, rax
    r12 = v3999;

    // 0x141bfc8d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v3253;

    // 0x141bfc8eb: sub rax, r9
    rax = v4057;

    // 0x141bfc90b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3733;

    // 0x141bfc913: sub rax, r9
    rax = v4092;

    // 0x141bfc916: sub rax, rdx
    rax = v4106;

    // 0x141bfc92d: add r14, r9
    r14 = v4140;

    // 0x141bfc930: add r14, rdx
    r14 = v4148;

    // 0x141bfc93b: add r14, rcx
    r14 = v4156;

    // 0x141bfc949: mov r14, r8
    r14 = v4042;

    // 0x141bfc959: mov r12, rbx
    r12 = v3978;

    // 0x141bfc95c: add r15, r11
    r15 = v3510;

    // 0x141bfc962: mov r15, qword ptr [rbp - 0x78]
    r15 = v3963;

    // 0x141bfc966: add r10, r15
    r10 = v3545;

    // 0x141bfc969: sub r10, r11
    r10 = v4233;

    // 0x141bfc970: sub rax, r10
    rax = v4223;

    // 0x141bfc980: add r11, qword ptr [rbp - 0x50]
    r11 = v3517;

    // 0x141bfc984: add r11, r10
    r11 = v4271;

    // 0x141bfc998: add rax, rcx
    rax = v4289;

    // 0x141bfc9a9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2870;

    // 0x141bfc9ad: xor rsi, rax
    rsi = v4320;

    // 0x141bfc9b4: mov rcx, rsi
    rcx = v4331;

    // 0x141bfc9bb: mov rdx, rsi
    rdx = v4331;

    // 0x141bfc9c8: mov r9, rdx
    r9 = v4360;

    // 0x141bfc9d5: mov r11, qword ptr [rbp - 0x38]
    r11 = v3420;

    // 0x141bfc9d9: mov r8, r11
    r8 = v4371;

    // 0x141bfc9dc: xor r8, rdi
    r8 = t4;

    // 0x141bfc9df: imul r8, rdi
    r8 = t5;

    // 0x141bfc9e3: mov rcx, r8
    rcx = v4382;

    // 0x141bfc9e6: shr rcx, 0x3c
    rcx = t6;

    // 0x141bfc9ea: mov rdx, r8
    rdx = v4382;

    // 0x141bfc9ed: shr rdx, 0x20
    rdx = t7;

    // 0x141bfc9f1: shr rdx, cl
    rdx = t8;

    // 0x141bfc9fb: mov rbx, r9
    rbx = v4415;

    // 0x141bfca02: xor rdx, r8
    rdx = t9;

    // 0x141bfca05: imul rdx, rdi
    rdx = t10;

    // 0x141bfca13: mov r8, r11
    r8 = v4371;

    // 0x141bfca16: xor r8, rdi
    r8 = t11;

    // 0x141bfca19: imul r8, rdi
    r8 = t12;

    // 0x141bfca1d: mov rcx, r8
    rcx = v4457;

    // 0x141bfca20: shr rcx, 0x3c
    rcx = t13;

    // 0x141bfca24: mov rax, r8
    rax = v4457;

    // 0x141bfca27: shr rax, 0x20
    rax = t14;

    // 0x141bfca2b: shr rax, cl
    rax = t15;

    // 0x141bfca2e: xor rax, r8
    rax = t16;

    // 0x141bfca31: imul rax, rdi
    rax = t17;

    // 0x141bfca35: xor rdx, rax
    rdx = t18;

    // 0x141bfca42: mov r8, r11
    r8 = v4371;

    // 0x141bfca45: xor r8, rdi
    r8 = t19;

    // 0x141bfca48: imul r8, rdi
    r8 = t20;

    // 0x141bfca4c: mov rcx, r8
    rcx = v4515;

    // 0x141bfca4f: shr rcx, 0x3c
    rcx = t21;

    // 0x141bfca53: mov r10, r8
    r10 = v4515;

    // 0x141bfca56: shr r10, 0x20
    r10 = t22;

    // 0x141bfca5a: shr r10, cl
    r10 = t23;

    // 0x141bfca67: xor rcx, rdx
    rcx = t24;

    // 0x141bfca6a: xor r10, r8
    r10 = t25;

    // 0x141bfca6d: imul r10, rdi
    r10 = t26;

    // 0x141bfca71: xor r10, rax
    r10 = t27;

    // 0x141bfca7e: xor r9, r10
    r9 = t28;

    // 0x141bfca81: or r9, rcx
    r9 = t29;

    // 0x141bfca8e: mov rdi, r11
    rdi = v4371;

    // 0x141bfca91: xor rdi, rdx
    rdi = t30;

    // 0x141bfca94: imul rdi, rdx
    rdi = t31;

    // 0x141bfca98: mov rcx, rdi
    rcx = v4598;

    // 0x141bfca9b: shr rcx, 0x3c
    rcx = t32;

    // 0x141bfca9f: mov r8, rdi
    r8 = v4598;

    // 0x141bfcaa2: shr r8, 0x20
    r8 = t33;

    // 0x141bfcaa6: shr r8, cl
    r8 = t34;

    // 0x141bfcaa9: xor r8, rdi
    r8 = t35;

    // 0x141bfcaac: imul r8, rdx
    r8 = t36;

    // 0x141bfcab0: xor r8, rax
    r8 = t37;

    // 0x141bfcabd: xor rcx, r8
    rcx = t38;

    // 0x141bfcacd: imul rdx, qword ptr [rbp - 0x20]
    rdx = v4656;

    // 0x141bfcaf3: or rcx, r9
    rcx = t39;

    // 0x141bfcafb: sete cl
    rcx = t40;

    // 0x141bfcb01: mov rsi, rcx
    rsi = v4715;

    // 0x141bfcb12: mov r9, r11
    r9 = v4371;

    // 0x141bfcb15: xor r9, r8
    r9 = t41;

    // 0x141bfcb18: imul r9, r8
    r9 = t42;

    // 0x141bfcb1c: mov rcx, r9
    rcx = v4746;

    // 0x141bfcb1f: shr rcx, 0x3c
    rcx = t43;

    // 0x141bfcb23: mov r10, r9
    r10 = v4746;

    // 0x141bfcb26: shr r10, 0x20
    r10 = t44;

    // 0x141bfcb2a: shr r10, cl
    r10 = t45;

    // 0x141bfcb2d: xor r10, r9
    r10 = t46;

    // 0x141bfcb30: imul r10, r8
    r10 = t47;

    // 0x141bfcb34: xor r10, rax
    r10 = t48;

    // 0x141bfcb37: add rdi, rdx
    rdi = v4664;

    // 0x141bfcb3a: sub r10, rdi
    r10 = t49;

    // 0x141bfcb47: add r9, r10
    r9 = t50;

    // 0x141bfcb58: mov r8, r15
    r8 = v4231;

    // 0x141bfcb5b: xor r8, rax
    r8 = v4823;

    // 0x141bfcb62: mov rcx, r8
    rcx = v4834;

    // 0x141bfcb69: mov rdx, r8
    rdx = v4834;

    // 0x141bfcb73: add r9, rdi
    r9 = v4793;

    // 0x141bfcb87: mov rdi, r15
    rdi = v4231;

    // 0x141bfcb8a: xor rdi, rax
    rdi = v4882;

    // 0x141bfcb91: mov rcx, rdi
    rcx = v4893;

    // 0x141bfcb98: mov r8, rdi
    r8 = v4893;

    // 0x141bfcbb9: mov rsi, rax
    rsi = v4942;

    // 0x141bfcbcd: mov rdi, r15
    rdi = v4231;

    // 0x141bfcbd0: xor rdi, rax
    rdi = v4962;

    // 0x141bfcbd7: mov rcx, rdi
    rcx = v4973;

    // 0x141bfcbde: mov r8, rdi
    r8 = v4973;

    // 0x141bfcbe5: shr r8, cl
    r8 = v4988;

    // 0x141bfcc06: mov r8, qword ptr [rbp - 0x18]
    r8 = v3733;

    // 0x141bfcc28: mov rcx, rsi
    rcx = v4949;

    // 0x141bfcc3e: mov rdi, r15
    rdi = v4231;

    // 0x141bfcc41: xor rdi, rsi
    rdi = v5096;

    // 0x141bfcc48: mov rcx, rdi
    rcx = v5107;

    // 0x141bfcc4f: mov r8, rdi
    r8 = v5107;

    // 0x141bfcc85: mov rbx, rsi
    rbx = v5180;

    // 0x141bfcc96: mov rdi, r15
    rdi = v4231;

    // 0x141bfcc99: xor rdi, rsi
    rdi = v5200;

    // 0x141bfcca0: mov rcx, rdi
    rcx = v5211;

    // 0x141bfcca7: mov r8, rdi
    r8 = v5211;

    // 0x141bfccae: shr r8, cl
    r8 = v5226;

    // 0x141bfccbe: sub r8, r14
    r8 = v5258;

    // 0x141bfccd8: mov r13, qword ptr [rbp - 0x80]
    r13 = v3350;

    // 0x141bfccdc: mov rdi, r13
    rdi = v5286;

    // 0x141bfccdf: xor rdi, rdx
    rdi = t51;

    // 0x141bfcce2: imul rdi, rdx
    rdi = t52;

    // 0x141bfcce6: mov rcx, rdi
    rcx = v5297;

    // 0x141bfcce9: shr rcx, 0x3c
    rcx = t53;

    // 0x141bfcced: mov r8, rdi
    r8 = v5297;

    // 0x141bfccf0: shr r8, 0x20
    r8 = t54;

    // 0x141bfccf4: shr r8, cl
    r8 = t55;

    // 0x141bfccf7: xor r8, rdi
    r8 = t56;

    // 0x141bfcd04: mov r11, r13
    r11 = v5286;

    // 0x141bfcd07: xor r11, r10
    r11 = t57;

    // 0x141bfcd0a: imul r11, r10
    r11 = t58;

    // 0x141bfcd0e: mov rcx, r11
    rcx = v5344;

    // 0x141bfcd11: shr rcx, 0x3c
    rcx = t59;

    // 0x141bfcd15: mov rdi, r11
    rdi = v5344;

    // 0x141bfcd18: shr rdi, 0x20
    rdi = t60;

    // 0x141bfcd1c: shr rdi, cl
    rdi = t61;

    // 0x141bfcd1f: imul r8, rdx
    r8 = t62;

    // 0x141bfcd23: xor rdi, r11
    rdi = t63;

    // 0x141bfcd26: imul rdi, r10
    rdi = t64;

    // 0x141bfcd2a: xor rdi, r8
    rdi = t65;

    // 0x141bfcd37: mov r10, r13
    r10 = v5286;

    // 0x141bfcd3a: xor r10, rdx
    r10 = t66;

    // 0x141bfcd3d: imul r10, rdx
    r10 = t67;

    // 0x141bfcd41: mov rcx, r10
    rcx = v5406;

    // 0x141bfcd44: shr rcx, 0x3c
    rcx = t68;

    // 0x141bfcd48: mov r11, r10
    r11 = v5406;

    // 0x141bfcd4b: shr r11, 0x20
    r11 = t69;

    // 0x141bfcd4f: shr r11, cl
    r11 = t70;

    // 0x141bfcd5c: xor rcx, rdi
    rcx = t71;

    // 0x141bfcd5f: xor r11, r10
    r11 = t72;

    // 0x141bfcd62: imul r11, rdx
    r11 = t73;

    // 0x141bfcd66: xor r11, r8
    r11 = t74;

    // 0x141bfcd73: xor rdi, r11
    rdi = t75;

    // 0x141bfcd7a: mov r11, qword ptr [rbp - 0x28]
    r11 = v3821;

    // 0x141bfcd88: add rsi, r9
    rsi = v4863;

    // 0x141bfcda4: or rdi, rcx
    rdi = t76;

    // 0x141bfcda7: sete bl
    rbx = t77;

    // 0x141bfcdb7: mov r10, r13
    r10 = v5286;

    // 0x141bfcdba: xor r10, rdi
    r10 = t78;

    // 0x141bfcdbd: imul r10, rdi
    r10 = t79;

    // 0x141bfcdc1: mov rcx, r10
    rcx = v5550;

    // 0x141bfcdc4: shr rcx, 0x3c
    rcx = t80;

    // 0x141bfcdc8: mov r11, r10
    r11 = v5550;

    // 0x141bfcdcb: shr r11, 0x20
    r11 = t81;

    // 0x141bfcdcf: shr r11, cl
    r11 = t82;

    // 0x141bfcdd2: xor r11, r10
    r11 = t83;

    // 0x141bfcdd5: imul r11, rdi
    r11 = t84;

    // 0x141bfcdd9: xor r11, r8
    r11 = t85;

    // 0x141bfcdee: sete dil
    rdi = t86;

    // 0x141bfcdf7: mov rbx, rdi
    rbx = v5613;

    // 0x141bfce04: mov r10, r13
    r10 = v5286;

    // 0x141bfce07: xor r10, rdi
    r10 = t87;

    // 0x141bfce0a: imul r10, rdi
    r10 = t88;

    // 0x141bfce0e: mov rcx, r10
    rcx = v5633;

    // 0x141bfce11: shr rcx, 0x3c
    rcx = t89;

    // 0x141bfce15: mov r11, r10
    r11 = v5633;

    // 0x141bfce18: shr r11, 0x20
    r11 = t90;

    // 0x141bfce1c: shr r11, cl
    r11 = t91;

    // 0x141bfce1f: xor r11, r10
    r11 = t92;

    // 0x141bfce22: imul r11, rdi
    r11 = t93;

    // 0x141bfce26: xor r11, r8
    r11 = t94;

    // 0x141bfce2d: mov rcx, r11
    rcx = v5673;

    // 0x141bfce30: sub rcx, r9
    rcx = t95;

    // 0x141bfce33: sub rcx, r14
    rcx = v5693;

    // 0x141bfce36: sub rcx, rax
    rcx = v5701;

    // 0x141bfce39: sub rcx, rdx
    rcx = v5709;

    // 0x141bfce46: add rax, rcx
    rax = t96;

    // 0x141bfce50: add rsi, rdx
    rsi = v5735;

    // 0x141bfce57: mov r8, rbx
    r8 = v5620;

    // 0x141bfce5e: add rsi, rax
    rsi = v5743;

    // 0x141bfce76: mov rbx, rax
    rbx = v5789;

    // 0x141bfce7d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3212;

    // 0x141bfce81: mov r11, rdi
    r11 = v5810;

    // 0x141bfce84: mov r9, qword ptr [rbp - 0x60]
    r9 = v3602;

    // 0x141bfce88: imul r11, r9
    r11 = v5814;

    // 0x141bfce8c: mov r10, qword ptr [rbp - 0x30]
    r10 = v3621;

    // 0x141bfce90: sub r10, r11
    r10 = t97;

    // 0x141bfce93: mov r15, qword ptr [rbp - 0xa8]
    r15 = v4687;

    // 0x141bfce9e: sub r9, r11
    r9 = t98;

    // 0x141bfcea1: sub r9, r10
    r9 = v5836;

    // 0x141bfcea4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v3583;

    // 0x141bfceab: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3872;

    // 0x141bfceb6: sub rax, r11
    rax = t99;

    // 0x141bfcecc: sub rax, r10
    rax = v5858;

    // 0x141bfcedd: add rdx, rsi
    rdx = v5852;

    // 0x141bfcee0: sub rdx, r11
    rdx = t99;

    // 0x141bfcee3: sub rdx, r10
    rdx = v5923;

    // 0x141bfcee6: add rcx, rsi
    rcx = v5852;

    // 0x141bfcee9: sub rcx, r11
    rcx = t99;

    // 0x141bfceec: sub rcx, r10
    rcx = v5947;

    // 0x141bfceef: add r11, rbx
    r11 = v5816;

    // 0x141bfcef2: add r11, r10
    r11 = v5963;

    // 0x141bfcef5: mov rsi, r9
    rsi = v5844;

    // 0x141bfcef8: mov r14, qword ptr [rbp - 0x10]
    r14 = v4715;

    // 0x141bfcf00: sub rax, rsi
    rax = v5901;

    // 0x141bfcf03: sub rdx, rsi
    rdx = v5931;

    // 0x141bfcf06: sub rcx, rsi
    rcx = v5955;

    // 0x141bfcf09: add r11, rsi
    r11 = v5971;

    // 0x141bfcf0c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5180;

    // 0x141bfcf10: or rsi, qword ptr [rbp - 0x40]
    rsi = v5061;

    // 0x141bfcf1c: sub rdx, rax
    rdx = v5995;

    // 0x141bfcf1f: sub rcx, rax
    rcx = v6003;

    // 0x141bfcf22: add r11, rax
    r11 = v6011;

    // 0x141bfcf2a: sub rcx, rdx
    rcx = v6051;

    // 0x141bfcf2d: add r11, rdx
    r11 = v6059;

    // 0x141bfcf34: add r11, rcx
    r11 = v6079;

    // 0x141bfcf37: mov r8, r14
    r8 = v5981;

    // 0x141bfcf3a: or r8, r15
    r8 = v5830;

    // 0x141bfcf5c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3394;

    // 0x141bfcf63: imul rdx, rcx
    rdx = t100;

    // 0x141bfcf74: add rdx, rax
    rdx = t101;

    // 0x141bfcf81: imul r9, rcx
    r9 = t102;

    // 0x141bfcf85: lea r10, [rax + rcx]
    r10 = t103;

    // 0x141bfcf89: add r9, rax
    r9 = t104;

    // 0x141bfcf8c: imul rdx, rdi
    rdx = v6157;

    // 0x141bfcf90: sub r10, rdx
    r10 = t105;

    // 0x141bfcf97: sub r9, rdx
    r9 = t106;

    // 0x141bfcf9a: sub r9, r10
    r9 = v6197;

    // 0x141bfcfa7: mov rsi, r13
    rsi = v5286;

    // 0x141bfcfaa: mov r14d, esi
    r14 = t107;

    // 0x141bfcfad: and r14d, r12d
    r14 = t108;

    // 0x141bfcfb0: mov eax, esi
    rax = t109;

    // 0x141bfcfb2: and eax, 0x71f317
    rax = t110;

    // 0x141bfcfb7: add eax, eax
    rax = t111;

    // 0x141bfcfb9: add r13d, 0xfff1f317
    r13 = t112;

    // 0x141bfcfc0: and r13d, r12d
    r13 = t113;

    // 0x141bfcfc3: neg eax
    rax = t114;

    // 0x141bfcfc5: lea edi, [rsi + rax]
    rdi = t115;

    // 0x141bfcfc8: add edi, 0xfff1f317
    rdi = t116;

    // 0x141bfcfce: and edi, r12d
    rdi = t117;

    // 0x141bfcfd1: mov rbx, rsi
    rbx = v6219;

    // 0x141bfcfd4: shr rbx, 0x18
    rbx = t118;

    // 0x141bfcfd8: mov r15d, ebx
    r15 = t119;

    // 0x141bfcfdb: and r15d, r12d
    r15 = t120;

    // 0x141bfcfde: mov rcx, rsi
    rcx = v6219;

    // 0x141bfcfe1: mov rax, rsi
    rax = v6219;

    // 0x141bfcfe4: shr rcx, 0x17
    rcx = t121;

    // 0x141bfcfe8: and ecx, 0x8a97
    rcx = t122;

    // 0x141bfcff4: seta r8b
    r8 = t123;

    // 0x141bfcffb: adc ebx, 0xff80454b
    rbx = t124;

    // 0x141bfd001: mov r14d, ebx
    r14 = t124;

    // 0x141bfd004: sub r14d, ecx
    r14 = t125;

    // 0x141bfd007: sub r14d, r8d
    r14 = t126;

    // 0x141bfd00a: mov r13d, r14d
    r13 = t126;

    // 0x141bfd00d: shl r14, 0x18
    r14 = t127;

    // 0x141bfd011: or rdi, r14
    rdi = t128;

    // 0x141bfd014: and r13d, r12d
    r13 = t129;

    // 0x141bfd017: mov r14, rsi
    r14 = v6219;

    // 0x141bfd01a: shr r14, 0x30
    r14 = t130;

    // 0x141bfd01e: shr rax, 0x2f
    rax = t131;

    // 0x141bfd022: and eax, 0x14f1
    rax = t132;

    // 0x141bfd027: and ebx, r12d
    rbx = t133;

    // 0x141bfd02f: seta sil
    rsi = t134;

    // 0x141bfd036: add ecx, r8d
    rcx = t135;

    // 0x141bfd039: sete r13b
    r13 = t136;

    // 0x141bfd03d: and r13d, r8d
    r13 = t137;

    // 0x141bfd040: or r13d, esi
    r13 = t138;

    // 0x141bfd043: add r13d, eax
    r13 = t139;

    // 0x141bfd049: adc r14w, 0
    r14 = t140;

    // 0x141bfd058: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4179;

    // 0x141bfd05f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4301;

    // 0x141bfd067: sub r14d, r13d
    r14 = t141;

    // 0x141bfd06a: add r14d, 0xffff8a78
    r14 = t142;

    // 0x141bfd071: shl r14, 0x30
    r14 = t143;

    // 0x141bfd07f: and rdi, rax
    rdi = t144;

    // 0x141bfd082: or rdi, r14
    rdi = t145;

    // 0x141bfd085: add rdx, qword ptr [rbp - 0x60]
    rdx = t146;

    // 0x141bfd089: add rdx, r10
    rdx = v6581;

    // 0x141bfd096: sub rsi, rdx
    rsi = t147;

    // 0x141bfd0a3: imul rax, rdi
    rax = t148;

    // 0x141bfd0a7: lea rcx, [rsi + rdi]
    rcx = t149;

    // 0x141bfd0ab: add rax, rsi
    rax = t150;

    // 0x141bfd0ae: sub rcx, r9
    rcx = v6613;

    // 0x141bfd0b1: sub rax, r9
    rax = v6615;

    // 0x141bfd0b4: add rdx, r9
    rdx = v6589;

    // 0x141bfd0b7: mov r8, qword ptr [rbp - 0x18]
    r8 = v5506;

    // 0x141bfd0bf: sub rax, rcx
    rax = v6631;

    // 0x141bfd0c2: add rdx, rcx
    rdx = v6639;

    // 0x141bfd0cf: add r9, rdx
    r9 = t151;

    // 0x141bfd0d2: mov r10, qword ptr [rbp - 0x28]
    r10 = v5620;

    // 0x141bfd0da: add r9, rax
    r9 = v6671;

    // 0x141bfd0dd: mov r15, qword ptr [rbp - 0x20]
    r15 = v3212;

    // 0x141bfd0e1: mov rdx, r15
    rdx = v6693;

    // 0x141bfd0e4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3407;

    // 0x141bfd0e8: imul rdx, rdi
    rdx = v6697;

    // 0x141bfd12a: mov r14, qword ptr [rbp - 0x10]
    r14 = v6101;

    // 0x141bfd132: add rcx, rdx
    rcx = v6715;

    // 0x141bfd135: sub rax, rdx
    rax = v6711;

    // 0x141bfd140: add rcx, rsi
    rcx = v6749;

    // 0x141bfd143: sub rax, rsi
    rax = v6757;

    // 0x141bfd146: mov rdx, r10
    rdx = v6679;

    // 0x141bfd149: or rdx, r8
    rdx = v6647;

    // 0x141bfd150: mov r10, rdx
    r10 = v6795;

    // 0x141bfd157: add rax, rcx
    rax = v6777;

    // 0x141bfd15a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5156;

    // 0x141bfd168: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3433;

    // 0x141bfd16f: mov r8, qword ptr [rbp - 0x78]
    r8 = v3963;

    // 0x141bfd173: sub rdi, r8
    rdi = v6836;

    // 0x141bfd176: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4213;

    // 0x141bfd17f: mov bl, byte ptr [rbp - 1]
    rbx = t152;

    // 0x141bfd184: mov rdx, rcx
    rdx = v6854;

    // 0x141bfd198: or rsi, r10
    rsi = v6886;

    // 0x141bfd19b: imul rsi, rdi
    rsi = v6840;

    // 0x141bfd19f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5061;

    // 0x141bfd1a3: or rcx, r15
    rcx = v6693;

    // 0x141bfd1a6: or rcx, r14
    rcx = v6901;

    // 0x141bfd1a9: or rcx, qword ptr [rbp - 0x38]
    rcx = v6908;

    // 0x141bfd1ad: add rsi, r8
    rsi = v6895;

    // 0x141bfd1b0: mov r13, qword ptr [rbp - 0xe0]
    r13 = v3683;

    // 0x141bfd1b7: imul r13, rcx
    r13 = v6930;

    // 0x141bfd1bb: mov r15, rcx
    r15 = v6915;

    // 0x141bfd1be: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3872;

    // 0x141bfd1d0: mov rdx, rcx
    rdx = v6938;

    // 0x141bfd208: or rcx, r14
    rcx = v7017;

    // 0x141bfd240: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v5768;

    // 0x141bfd24f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2673;

    // 0x141bfd28f: or rcx, r10
    rcx = v7213;

    // 0x141bfd2a0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3664;

    // 0x141bfd2a7: add rcx, rdi
    rcx = v7233;

    // 0x141bfd2aa: add rax, rdi
    rax = v7233;

    // 0x141bfd2ad: mov rdi, r13
    rdi = v6932;

    // 0x141bfd2b0: sub rcx, r13
    rcx = t153;

    // 0x141bfd2b3: sub rax, r13
    rax = t154;

    // 0x141bfd2b6: add rdi, qword ptr [rbp - 0x100]
    rdi = t155;

    // 0x141bfd2bd: mov r11, qword ptr [rbp - 0x18]
    r11 = v5506;

    // 0x141bfd2c5: sub rax, rcx
    rax = v7261;

    // 0x141bfd2c8: add rdi, rcx
    rdi = v7269;

    // 0x141bfd2d5: add rcx, rdi
    rcx = t156;

    // 0x141bfd2d8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5620;

    // 0x141bfd2e0: add rcx, rax
    rcx = v7301;

    // 0x141bfd2f5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v2807;

    // 0x141bfd304: add rax, rcx
    rax = v7336;

    // 0x141bfd30f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3448;

    // 0x141bfd316: mov rax, qword ptr [rbp - 0x108]
    rax = v3363;

    // 0x141bfd31d: sub rdi, rax
    rdi = t157;

    // 0x141bfd320: imul rdi, r15
    rdi = v7369;

    // 0x141bfd324: add rdi, rax
    rdi = t158;

    // 0x141bfd331: mov rcx, qword ptr [rbp - 0x118]
    rcx = v3474;

    // 0x141bfd33c: sub rcx, rdi
    rcx = t159;

    // 0x141bfd343: sub rax, rdi
    rax = t160;

    // 0x141bfd346: sub rax, rcx
    rax = v7409;

    // 0x141bfd349: add rcx, rdi
    rcx = v7381;

    // 0x141bfd350: add rcx, rax
    rcx = v7425;

    // 0x141bfd35b: mov rax, qword ptr [rbp - 0x138]
    rax = v3091;

    // 0x141bfd362: or rax, qword ptr [rbp - 0x148]
    rax = v2993;

    // 0x141bfd369: mov r10, qword ptr [rbp - 0x128]
    r10 = v3195;

    // 0x141bfd370: or r10, rax
    r10 = v7458;

    // 0x141bfd381: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3350;

    // 0x141bfd385: imul rdi, rsi
    rdi = t161;

    // 0x141bfd389: mov r15, qword ptr [rbp - 0x10]
    r15 = v6101;

    // 0x141bfd38d: or r10, r15
    r10 = v7484;

    // 0x141bfd39e: mov rax, r10
    rax = v7493;

    // 0x141bfd3a5: add rax, rdi
    rax = v7480;

    // 0x141bfd3b6: mov rdi, rsi
    rdi = v7478;

    // 0x141bfd3b9: imul rcx, rsi
    rcx = t162;

    // 0x141bfd3bd: imul rdi, r9
    rdi = t163;

    // 0x141bfd3c1: add rcx, r10
    rcx = v7521;

    // 0x141bfd3c4: add rdi, r10
    rdi = v7525;

    // 0x141bfd3c7: mov r14, qword ptr [rbp - 0x30]
    r14 = v6021;

    // 0x141bfd3cf: add rax, rcx
    rax = v7505;

    // 0x141bfd3d2: sub rdi, rcx
    rdi = v7537;

    // 0x141bfd3d5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6795;

    // 0x141bfd3dd: add rdi, rax
    rdi = v7551;

    // 0x141bfd3f2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v3461;

    // 0x141bfd3f9: imul rax, rdi
    rax = t164;

    // 0x141bfd3fd: mov r10, qword ptr [rbp - 0x90]
    r10 = v3583;

    // 0x141bfd404: add rax, r10
    rax = v7596;

    // 0x141bfd411: imul rcx, rdi
    rcx = t165;

    // 0x141bfd415: add rdi, r10
    rdi = v7594;

    // 0x141bfd418: add rcx, r10
    rcx = v7612;

    // 0x141bfd41b: add r10, qword ptr [rbp - 0x78]
    r10 = v3963;

    // 0x141bfd41f: mov r9, qword ptr [rbp - 0x20]
    r9 = v3212;

    // 0x141bfd423: imul rax, r9
    rax = v7602;

    // 0x141bfd427: sub rdi, rax
    rdi = t166;

    // 0x141bfd42e: sub rcx, rax
    rcx = t167;

    // 0x141bfd431: sub rcx, rdi
    rcx = v7658;

    // 0x141bfd438: sub r10, rax
    r10 = t168;

    // 0x141bfd43b: sub r10, rdi
    r10 = v7678;

    // 0x141bfd43e: sub r10, rcx
    r10 = v7686;

    // 0x141bfd445: add rax, qword ptr [rbp - 0x58]
    rax = v7642;

    // 0x141bfd449: add rax, rdi
    rax = v7706;

    // 0x141bfd44c: add rax, rcx
    rax = v7714;

    // 0x141bfd44f: add rax, r10
    rax = v7722;

    // 0x141bfd464: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3381;

    // 0x141bfd46e: add rax, qword ptr [rbp - 0x48]
    rax = t169;

    // 0x141bfd480: add rcx, rax
    rcx = v7773;

    // 0x141bfd4a4: imul r8, r9
    r8 = v7122;

    // 0x141bfd4b2: imul rcx, r9
    rcx = v7827;

    // 0x141bfd4c7: sub rcx, rax
    rcx = v7829;

    // 0x141bfd4db: sub rcx, rsi
    rcx = v7847;

    // 0x141bfd4ef: sub rcx, rdi
    rcx = v7869;

    // 0x141bfd50a: add r8, rax
    r8 = v7913;

    // 0x141bfd50d: add r8, rsi
    r8 = v7921;

    // 0x141bfd510: add r8, rdi
    r8 = v7929;

    // 0x141bfd513: add r8, r9
    r8 = v7937;

    // 0x141bfd52d: pop rbp
    rbp = v2057;

    // 0x141bfc476: mov rbp, rsp
    rbp = v7984;

    // 0x141bfc480: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141bfc488: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7346;

    // 0x141bfc497: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v7804;

    // 0x141bfc4b6: mov rbx, rax
    rbx = v8034;

    // 0x141bfc4d7: mov r8, rcx
    r8 = v8065;

    // 0x141bfc4da: mov rsi, rcx
    rsi = v8065;

    // 0x141bfc4dd: xor r8, rdx
    r8 = v8067;

    // 0x141bfc4e4: mov rcx, r8
    rcx = v8080;

    // 0x141bfc4eb: mov r13, r8
    r13 = v8080;

    // 0x141bfc502: mov r10, rsi
    r10 = v8071;

    // 0x141bfc505: xor r10, r8
    r10 = v8116;

    // 0x141bfc50c: mov rcx, r10
    rcx = v8127;

    // 0x141bfc513: mov r11, r10
    r11 = v8127;

    // 0x141bfc54e: mov r10, rsi
    r10 = v8071;

    // 0x141bfc555: xor r10, rdx
    r10 = v8207;

    // 0x141bfc55c: mov rcx, r10
    rcx = v8229;

    // 0x141bfc563: mov r11, r10
    r11 = v8229;

    // 0x141bfc592: or rcx, r8
    rcx = v8187;

    // 0x141bfc5a2: mov r10, rsi
    r10 = v8071;

    // 0x141bfc5a5: xor r10, r8
    r10 = v8321;

    // 0x141bfc5ac: mov rcx, r10
    rcx = v8332;

    // 0x141bfc5b3: mov r11, r10
    r11 = v8332;

    // 0x141bfc5f4: imul rcx, rsi
    rcx = v8431;

    // 0x141bfc629: imul rax, rsi
    rax = v8496;

    // 0x141bfc64a: mov rax, qword ptr [r12 + 0x158]
    rax = v7573;

    // 0x141bfc656: xor rcx, rax
    rcx = t170;

    // 0x141bfc660: mov rax, qword ptr [r12]
    rax = v7126;

    // 0x141bfc66b: mov rax, qword ptr [r12 + 0x30]
    rax = v6685;

    // 0x141bfc677: mov rax, qword ptr [r12 + 0x48]
    rax = v6819;

    // 0x141bfc680: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x141bfc689: mov rax, qword ptr [r12 + 0x88]
    rax = v6922;

    // 0x141bfc698: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x141bfc6a0: mov rax, qword ptr [r12 + 0x150]
    rax = v7437;

    // 0x141bfc6af: mov rax, qword ptr [r12 + 0x170]
    rax = v7730;

    // 0x141bfc6be: mov rax, qword ptr [r12 + 0x198]
    rax = v7775;

    // 0x141bfc6cd: mov r11, qword ptr [r12 + 0xf8]
    r11 = v2053;

    // 0x141bfc6d5: mov rdi, qword ptr [r12 + 8]
    rdi = v6091;

    // 0x141bfc6da: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141bfc6e2: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v7315;

    // 0x141bfc70d: mov r9, r8
    r9 = v8647;

    // 0x141bfc724: add r11, r10
    r11 = t171;

    // 0x141bfc74c: add rdi, rax
    rdi = t172;

    // 0x141bfc753: add rsi, rax
    rsi = t173;

    // 0x141bfc764: mov rax, r14
    rax = v8021;

    // 0x141bfc785: add rdx, r14
    rdx = t174;

    // 0x141bfc7c6: mov rsi, rax
    rsi = v8843;

    // 0x141bfc7c9: mov r14, qword ptr [rbp - 0x10]
    r14 = v8006;

    // 0x141bfc7e0: imul rdx, rcx
    rdx = v8978;

    // 0x141bfc7e4: mov r8, rcx
    r8 = v8934;

    // 0x141bfc7fd: mov rdi, rax
    rdi = v9020;

    // 0x141bfc863: imul rcx, r8
    rcx = v9105;

    // 0x141bfc890: mov rbx, rsi
    rbx = v8956;

    // 0x141bfc896: mov rax, qword ptr [rbp - 0x68]
    rax = v8034;

    // 0x141bfc8aa: mov rax, qword ptr [rbp - 0x20]
    rax = v8413;

    // 0x141bfc8ae: imul r12, rax
    r12 = v9200;

    // 0x141bfc8d3: mov r8, qword ptr [rbp - 0x48]
    r8 = v8454;

    // 0x141bfc8d7: imul r9, r8
    r9 = v9235;

    // 0x141bfc90b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8934;

    // 0x141bfc90f: imul rdx, rsi
    rdx = v9276;

    // 0x141bfc93b: add r14, rcx
    r14 = v9357;

    // 0x141bfc945: imul r11, r8
    r11 = v8754;

    // 0x141bfc949: mov r14, r8
    r14 = v9243;

    // 0x141bfc959: mov r12, rbx
    r12 = v9179;

    // 0x141bfc95c: add r15, r11
    r15 = t175;

    // 0x141bfc95f: sub rax, r15
    rax = t176;

    // 0x141bfc962: mov r15, qword ptr [rbp - 0x78]
    r15 = v9164;

    // 0x141bfc966: add r10, r15
    r10 = v8746;

    // 0x141bfc969: sub r10, r11
    r10 = t177;

    // 0x141bfc96c: imul r10, rsi
    r10 = v9442;

    // 0x141bfc970: sub rax, r10
    rax = t178;

    // 0x141bfc97d: add rcx, rax
    rcx = t179;

    // 0x141bfc980: add r11, qword ptr [rbp - 0x50]
    r11 = t180;

    // 0x141bfc984: add r11, r10
    r11 = t181;

    // 0x141bfc991: add rax, r11
    rax = t182;

    // 0x141bfc998: add rax, rcx
    rax = v9490;

    // 0x141bfc9a9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8071;

    // 0x141bfc9ad: xor rsi, rax
    rsi = v9521;

    // 0x141bfc9b4: mov rcx, rsi
    rcx = v9532;

    // 0x141bfc9bb: mov rdx, rsi
    rdx = v9532;

    // 0x141bfc9c8: mov r9, rdx
    r9 = v9561;

    // 0x141bfc9d5: mov r11, qword ptr [rbp - 0x38]
    r11 = v8621;

    // 0x141bfc9d9: mov r8, r11
    r8 = v9572;

    // 0x141bfc9dc: xor r8, rdi
    r8 = t183;

    // 0x141bfc9df: imul r8, rdi
    r8 = t184;

    // 0x141bfc9e3: mov rcx, r8
    rcx = v9583;

    // 0x141bfc9e6: shr rcx, 0x3c
    rcx = t185;

    // 0x141bfc9ea: mov rdx, r8
    rdx = v9583;

    // 0x141bfc9ed: shr rdx, 0x20
    rdx = t186;

    // 0x141bfc9f1: shr rdx, cl
    rdx = t187;

    // 0x141bfc9fb: mov rbx, r9
    rbx = v9616;

    // 0x141bfca02: xor rdx, r8
    rdx = t188;

    // 0x141bfca05: imul rdx, rdi
    rdx = t189;

    // 0x141bfca13: mov r8, r11
    r8 = v9572;

    // 0x141bfca16: xor r8, rdi
    r8 = t190;

    // 0x141bfca19: imul r8, rdi
    r8 = t191;

    // 0x141bfca1d: mov rcx, r8
    rcx = v9658;

    // 0x141bfca20: shr rcx, 0x3c
    rcx = t192;

    // 0x141bfca24: mov rax, r8
    rax = v9658;

    // 0x141bfca27: shr rax, 0x20
    rax = t193;

    // 0x141bfca2b: shr rax, cl
    rax = t194;

    // 0x141bfca2e: xor rax, r8
    rax = t195;

    // 0x141bfca31: imul rax, rdi
    rax = t196;

    // 0x141bfca35: xor rdx, rax
    rdx = t197;

    // 0x141bfca42: mov r8, r11
    r8 = v9572;

    // 0x141bfca45: xor r8, rdi
    r8 = t198;

    // 0x141bfca48: imul r8, rdi
    r8 = t199;

    // 0x141bfca4c: mov rcx, r8
    rcx = v9716;

    // 0x141bfca4f: shr rcx, 0x3c
    rcx = t200;

    // 0x141bfca53: mov r10, r8
    r10 = v9716;

    // 0x141bfca56: shr r10, 0x20
    r10 = t201;

    // 0x141bfca5a: shr r10, cl
    r10 = t202;

    // 0x141bfca67: xor rcx, rdx
    rcx = t203;

    // 0x141bfca6a: xor r10, r8
    r10 = t204;

    // 0x141bfca6d: imul r10, rdi
    r10 = t205;

    // 0x141bfca71: xor r10, rax
    r10 = t206;

    // 0x141bfca7e: xor r9, r10
    r9 = t207;

    // 0x141bfca81: or r9, rcx
    r9 = t208;

    // 0x141bfca8e: mov rdi, r11
    rdi = v9572;

    // 0x141bfca91: xor rdi, rdx
    rdi = t209;

    // 0x141bfca94: imul rdi, rdx
    rdi = t210;

    // 0x141bfca98: mov rcx, rdi
    rcx = v9799;

    // 0x141bfca9b: shr rcx, 0x3c
    rcx = t211;

    // 0x141bfca9f: mov r8, rdi
    r8 = v9799;

    // 0x141bfcaa2: shr r8, 0x20
    r8 = t212;

    // 0x141bfcaa6: shr r8, cl
    r8 = t213;

    // 0x141bfcaa9: xor r8, rdi
    r8 = t214;

    // 0x141bfcaac: imul r8, rdx
    r8 = t215;

    // 0x141bfcab0: xor r8, rax
    r8 = t216;

    // 0x141bfcabd: xor rcx, r8
    rcx = t217;

    // 0x141bfcacd: imul rdx, qword ptr [rbp - 0x20]
    rdx = v9857;

    // 0x141bfcaef: imul rdi, rsi
    rdi = v9880;

    // 0x141bfcaf3: or rcx, r9
    rcx = t218;

    // 0x141bfcafb: sete cl
    rcx = t219;

    // 0x141bfcafe: and ecx, r14d
    rcx = t220;

    // 0x141bfcb01: mov rsi, rcx
    rsi = v9917;

    // 0x141bfcb12: mov r9, r11
    r9 = v9572;

    // 0x141bfcb15: xor r9, r8
    r9 = t221;

    // 0x141bfcb18: imul r9, r8
    r9 = t222;

    // 0x141bfcb1c: mov rcx, r9
    rcx = v9948;

    // 0x141bfcb1f: shr rcx, 0x3c
    rcx = t223;

    // 0x141bfcb23: mov r10, r9
    r10 = v9948;

    // 0x141bfcb26: shr r10, 0x20
    r10 = t224;

    // 0x141bfcb2a: shr r10, cl
    r10 = t225;

    // 0x141bfcb2d: xor r10, r9
    r10 = t226;

    // 0x141bfcb30: imul r10, r8
    r10 = t227;

    // 0x141bfcb34: xor r10, rax
    r10 = t228;

    // 0x141bfcb3a: sub r10, rdi
    r10 = t229;

    // 0x141bfcb47: add r9, r10
    r9 = t230;

    // 0x141bfcb4a: imul r9, rsi
    r9 = t231;

    // 0x141bfcb58: mov r8, r15
    r8 = v9432;

    // 0x141bfcb5b: xor r8, rax
    r8 = v10025;

    // 0x141bfcb62: mov rcx, r8
    rcx = v10036;

    // 0x141bfcb69: mov rdx, r8
    rdx = v10036;

    // 0x141bfcb73: add r9, rdi
    r9 = t232;

    // 0x141bfcb87: mov rdi, r15
    rdi = v9432;

    // 0x141bfcb8a: xor rdi, rax
    rdi = v10084;

    // 0x141bfcb91: mov rcx, rdi
    rcx = v10095;

    // 0x141bfcb98: mov r8, rdi
    r8 = v10095;

    // 0x141bfcbb9: mov rsi, rax
    rsi = v10144;

    // 0x141bfcbcd: mov rdi, r15
    rdi = v9432;

    // 0x141bfcbd0: xor rdi, rax
    rdi = v10164;

    // 0x141bfcbd7: mov rcx, rdi
    rcx = v10175;

    // 0x141bfcbde: mov r8, rdi
    r8 = v10175;

    // 0x141bfcbe5: shr r8, cl
    r8 = v10190;

    // 0x141bfcc06: mov r8, qword ptr [rbp - 0x18]
    r8 = v8934;

    // 0x141bfcc1a: sub r14, r9
    r14 = t233;

    // 0x141bfcc24: imul r14, rax
    r14 = v10255;

    // 0x141bfcc28: mov rcx, rsi
    rcx = v10151;

    // 0x141bfcc3e: mov rdi, r15
    rdi = v9432;

    // 0x141bfcc41: xor rdi, rsi
    rdi = v10298;

    // 0x141bfcc48: mov rcx, rdi
    rcx = v10309;

    // 0x141bfcc4f: mov r8, rdi
    r8 = v10309;

    // 0x141bfcc85: mov rbx, rsi
    rbx = v10382;

    // 0x141bfcc96: mov rdi, r15
    rdi = v9432;

    // 0x141bfcc99: xor rdi, rsi
    rdi = v10402;

    // 0x141bfcca0: mov rcx, rdi
    rcx = v10413;

    // 0x141bfcca7: mov r8, rdi
    r8 = v10413;

    // 0x141bfccae: shr r8, cl
    r8 = v10428;

    // 0x141bfccbb: sub r8, r9
    r8 = t234;

    // 0x141bfccbe: sub r8, r14
    r8 = t235;

    // 0x141bfcccb: add rax, r8
    rax = t236;

    // 0x141bfccd8: mov r13, qword ptr [rbp - 0x80]
    r13 = v8551;

    // 0x141bfccdc: mov rdi, r13
    rdi = v10488;

    // 0x141bfccdf: xor rdi, rdx
    rdi = t237;

    // 0x141bfcce2: imul rdi, rdx
    rdi = t238;

    // 0x141bfcce6: mov rcx, rdi
    rcx = v10499;

    // 0x141bfcce9: shr rcx, 0x3c
    rcx = t239;

    // 0x141bfcced: mov r8, rdi
    r8 = v10499;

    // 0x141bfccf0: shr r8, 0x20
    r8 = t240;

    // 0x141bfccf4: shr r8, cl
    r8 = t241;

    // 0x141bfccf7: xor r8, rdi
    r8 = t242;

    // 0x141bfcd04: mov r11, r13
    r11 = v10488;

    // 0x141bfcd07: xor r11, r10
    r11 = t243;

    // 0x141bfcd0a: imul r11, r10
    r11 = t244;

    // 0x141bfcd0e: mov rcx, r11
    rcx = v10546;

    // 0x141bfcd11: shr rcx, 0x3c
    rcx = t245;

    // 0x141bfcd15: mov rdi, r11
    rdi = v10546;

    // 0x141bfcd18: shr rdi, 0x20
    rdi = t246;

    // 0x141bfcd1c: shr rdi, cl
    rdi = t247;

    // 0x141bfcd1f: imul r8, rdx
    r8 = t248;

    // 0x141bfcd23: xor rdi, r11
    rdi = t249;

    // 0x141bfcd26: imul rdi, r10
    rdi = t250;

    // 0x141bfcd2a: xor rdi, r8
    rdi = t251;

    // 0x141bfcd37: mov r10, r13
    r10 = v10488;

    // 0x141bfcd3a: xor r10, rdx
    r10 = t252;

    // 0x141bfcd3d: imul r10, rdx
    r10 = t253;

    // 0x141bfcd41: mov rcx, r10
    rcx = v10608;

    // 0x141bfcd44: shr rcx, 0x3c
    rcx = t254;

    // 0x141bfcd48: mov r11, r10
    r11 = v10608;

    // 0x141bfcd4b: shr r11, 0x20
    r11 = t255;

    // 0x141bfcd4f: shr r11, cl
    r11 = t256;

    // 0x141bfcd5c: xor rcx, rdi
    rcx = t257;

    // 0x141bfcd5f: xor r11, r10
    r11 = t258;

    // 0x141bfcd62: imul r11, rdx
    r11 = t259;

    // 0x141bfcd66: xor r11, r8
    r11 = t260;

    // 0x141bfcd73: xor rdi, r11
    rdi = t261;

    // 0x141bfcd7a: mov r11, qword ptr [rbp - 0x28]
    r11 = v9022;

    // 0x141bfcd84: lea rsi, [r14 + rax]
    rsi = v10276;

    // 0x141bfcd88: add rsi, r9
    rsi = t262;

    // 0x141bfcd95: sub rdx, rsi
    rdx = t263;

    // 0x141bfcda4: or rdi, rcx
    rdi = t264;

    // 0x141bfcda7: sete bl
    rbx = t265;

    // 0x141bfcdb7: mov r10, r13
    r10 = v10488;

    // 0x141bfcdba: xor r10, rdi
    r10 = t266;

    // 0x141bfcdbd: imul r10, rdi
    r10 = t267;

    // 0x141bfcdc1: mov rcx, r10
    rcx = v10752;

    // 0x141bfcdc4: shr rcx, 0x3c
    rcx = t268;

    // 0x141bfcdc8: mov r11, r10
    r11 = v10752;

    // 0x141bfcdcb: shr r11, 0x20
    r11 = t269;

    // 0x141bfcdcf: shr r11, cl
    r11 = t270;

    // 0x141bfcdd2: xor r11, r10
    r11 = t271;

    // 0x141bfcdd5: imul r11, rdi
    r11 = t272;

    // 0x141bfcdd9: xor r11, r8
    r11 = t273;

    // 0x141bfcdee: sete dil
    rdi = t274;

    // 0x141bfcdf7: mov rbx, rdi
    rbx = v10815;

    // 0x141bfce04: mov r10, r13
    r10 = v10488;

    // 0x141bfce07: xor r10, rdi
    r10 = t275;

    // 0x141bfce0a: imul r10, rdi
    r10 = t276;

    // 0x141bfce0e: mov rcx, r10
    rcx = v10835;

    // 0x141bfce11: shr rcx, 0x3c
    rcx = t277;

    // 0x141bfce15: mov r11, r10
    r11 = v10835;

    // 0x141bfce18: shr r11, 0x20
    r11 = t278;

    // 0x141bfce1c: shr r11, cl
    r11 = t279;

    // 0x141bfce1f: xor r11, r10
    r11 = t280;

    // 0x141bfce22: imul r11, rdi
    r11 = t281;

    // 0x141bfce26: xor r11, r8
    r11 = t282;

    // 0x141bfce2d: mov rcx, r11
    rcx = v10875;

    // 0x141bfce30: sub rcx, r9
    rcx = t283;

    // 0x141bfce33: sub rcx, r14
    rcx = t284;

    // 0x141bfce36: sub rcx, rax
    rcx = v10903;

    // 0x141bfce39: sub rcx, rdx
    rcx = v10911;

    // 0x141bfce46: add rax, rcx
    rax = t285;

    // 0x141bfce49: add rsi, qword ptr [rbp - 0x98]
    rsi = t286;

    // 0x141bfce50: add rsi, rdx
    rsi = v10937;

    // 0x141bfce57: mov r8, rbx
    r8 = v10822;

    // 0x141bfce5e: add rsi, rax
    rsi = v10945;

    // 0x141bfce76: mov rbx, rax
    rbx = v10991;

    // 0x141bfce7d: mov rdi, qword ptr [rbp - 0x20]
    rdi = v8413;

    // 0x141bfce81: mov r11, rdi
    r11 = v11012;

    // 0x141bfce84: mov r9, qword ptr [rbp - 0x60]
    r9 = v8803;

    // 0x141bfce88: imul r11, r9
    r11 = v11016;

    // 0x141bfce8c: mov r10, qword ptr [rbp - 0x30]
    r10 = v8822;

    // 0x141bfce90: sub r10, r11
    r10 = t287;

    // 0x141bfce93: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9888;

    // 0x141bfce9a: imul r10, r15
    r10 = v11024;

    // 0x141bfce9e: sub r9, r11
    r9 = t288;

    // 0x141bfcea1: sub r9, r10
    r9 = t289;

    // 0x141bfcea4: mov rsi, qword ptr [rbp - 0x90]
    rsi = v8784;

    // 0x141bfceab: mov rdx, qword ptr [rbp - 0x88]
    rdx = v9073;

    // 0x141bfceb2: lea rax, [rsi + rdx]
    rax = v11054;

    // 0x141bfceb6: sub rax, r11
    rax = t290;

    // 0x141bfcecc: sub rax, r10
    rax = t291;

    // 0x141bfcedd: add rdx, rsi
    rdx = v11054;

    // 0x141bfcee0: sub rdx, r11
    rdx = t292;

    // 0x141bfcee3: sub rdx, r10
    rdx = t293;

    // 0x141bfcee6: add rcx, rsi
    rcx = v11054;

    // 0x141bfcee9: sub rcx, r11
    rcx = t294;

    // 0x141bfceec: sub rcx, r10
    rcx = t295;

    // 0x141bfceef: add r11, rbx
    r11 = t296;

    // 0x141bfcef2: add r11, r10
    r11 = t297;

    // 0x141bfcef5: mov rsi, r9
    rsi = v11046;

    // 0x141bfcef8: mov r14, qword ptr [rbp - 0x10]
    r14 = v9917;

    // 0x141bfcefc: imul rsi, r14
    rsi = t298;

    // 0x141bfcf00: sub rax, rsi
    rax = t299;

    // 0x141bfcf03: sub rdx, rsi
    rdx = t300;

    // 0x141bfcf06: sub rcx, rsi
    rcx = t301;

    // 0x141bfcf09: add r11, rsi
    r11 = t302;

    // 0x141bfcf0c: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10382;

    // 0x141bfcf10: or rsi, qword ptr [rbp - 0x40]
    rsi = v10263;

    // 0x141bfcf14: imul rax, rsi
    rax = v11189;

    // 0x141bfcf1c: sub rdx, rax
    rdx = t303;

    // 0x141bfcf1f: sub rcx, rax
    rcx = t304;

    // 0x141bfcf22: add r11, rax
    r11 = t305;

    // 0x141bfcf2a: sub rcx, rdx
    rcx = v11253;

    // 0x141bfcf2d: add r11, rdx
    r11 = v11261;

    // 0x141bfcf34: add r11, rcx
    r11 = v11281;

    // 0x141bfcf37: mov r8, r14
    r8 = v11183;

    // 0x141bfcf3a: or r8, r15
    r8 = t306;

    // 0x141bfcf5c: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8595;

    // 0x141bfcf63: imul rdx, rcx
    rdx = t307;

    // 0x141bfcf74: add rdx, rax
    rdx = t308;

    // 0x141bfcf81: imul r9, rcx
    r9 = t309;

    // 0x141bfcf85: lea r10, [rax + rcx]
    r10 = t310;

    // 0x141bfcf89: add r9, rax
    r9 = t311;

    // 0x141bfcf8c: imul rdx, rdi
    rdx = v11359;

    // 0x141bfcf90: sub r10, rdx
    r10 = t312;

    // 0x141bfcf93: imul r10, r8
    r10 = t313;

    // 0x141bfcf97: sub r9, rdx
    r9 = t314;

    // 0x141bfcf9a: sub r9, r10
    r9 = t315;

    // 0x141bfcf9d: imul r9, rsi
    r9 = v11407;

    // 0x141bfcfa7: mov rsi, r13
    rsi = v10488;

    // 0x141bfcfaa: mov r14d, esi
    r14 = t316;

    // 0x141bfcfad: and r14d, r12d
    r14 = t317;

    // 0x141bfcfb0: mov eax, esi
    rax = t318;

    // 0x141bfcfb2: and eax, 0x71f317
    rax = t319;

    // 0x141bfcfb7: add eax, eax
    rax = t320;

    // 0x141bfcfb9: add r13d, 0xfff1f317
    r13 = t321;

    // 0x141bfcfc0: and r13d, r12d
    r13 = t322;

    // 0x141bfcfc3: neg eax
    rax = t323;

    // 0x141bfcfc5: lea edi, [rsi + rax]
    rdi = t324;

    // 0x141bfcfc8: add edi, 0xfff1f317
    rdi = t325;

    // 0x141bfcfce: and edi, r12d
    rdi = t326;

    // 0x141bfcfd1: mov rbx, rsi
    rbx = v11421;

    // 0x141bfcfd4: shr rbx, 0x18
    rbx = t327;

    // 0x141bfcfd8: mov r15d, ebx
    r15 = t328;

    // 0x141bfcfdb: and r15d, r12d
    r15 = t329;

    // 0x141bfcfde: mov rcx, rsi
    rcx = v11421;

    // 0x141bfcfe1: mov rax, rsi
    rax = v11421;

    // 0x141bfcfe4: shr rcx, 0x17
    rcx = t330;

    // 0x141bfcfe8: and ecx, 0x8a97
    rcx = t331;

    // 0x141bfcff4: seta r8b
    r8 = t332;

    // 0x141bfcffb: adc ebx, 0xff80454b
    rbx = t333;

    // 0x141bfd001: mov r14d, ebx
    r14 = t333;

    // 0x141bfd004: sub r14d, ecx
    r14 = t334;

    // 0x141bfd007: sub r14d, r8d
    r14 = t335;

    // 0x141bfd00a: mov r13d, r14d
    r13 = t335;

    // 0x141bfd00d: shl r14, 0x18
    r14 = t336;

    // 0x141bfd011: or rdi, r14
    rdi = t337;

    // 0x141bfd014: and r13d, r12d
    r13 = t338;

    // 0x141bfd017: mov r14, rsi
    r14 = v11421;

    // 0x141bfd01a: shr r14, 0x30
    r14 = t339;

    // 0x141bfd01e: shr rax, 0x2f
    rax = t340;

    // 0x141bfd022: and eax, 0x14f1
    rax = t341;

    // 0x141bfd027: and ebx, r12d
    rbx = t342;

    // 0x141bfd02f: seta sil
    rsi = t343;

    // 0x141bfd036: add ecx, r8d
    rcx = t344;

    // 0x141bfd039: sete r13b
    r13 = t345;

    // 0x141bfd03d: and r13d, r8d
    r13 = t346;

    // 0x141bfd040: or r13d, esi
    r13 = t347;

    // 0x141bfd043: add r13d, eax
    r13 = t348;

    // 0x141bfd049: adc r14w, 0
    r14 = t349;

    // 0x141bfd058: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v9380;

    // 0x141bfd05f: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9502;

    // 0x141bfd067: sub r14d, r13d
    r14 = t350;

    // 0x141bfd06a: add r14d, 0xffff8a78
    r14 = t351;

    // 0x141bfd071: shl r14, 0x30
    r14 = t352;

    // 0x141bfd07f: and rdi, rax
    rdi = t353;

    // 0x141bfd082: or rdi, r14
    rdi = t354;

    // 0x141bfd085: add rdx, qword ptr [rbp - 0x60]
    rdx = t355;

    // 0x141bfd089: add rdx, r10
    rdx = t356;

    // 0x141bfd096: sub rsi, rdx
    rsi = t357;

    // 0x141bfd0a3: imul rax, rdi
    rax = t358;

    // 0x141bfd0a7: lea rcx, [rsi + rdi]
    rcx = t359;

    // 0x141bfd0ab: add rax, rsi
    rax = t360;

    // 0x141bfd0ae: sub rcx, r9
    rcx = t361;

    // 0x141bfd0b1: sub rax, r9
    rax = t362;

    // 0x141bfd0b4: add rdx, r9
    rdx = t363;

    // 0x141bfd0b7: mov r8, qword ptr [rbp - 0x18]
    r8 = v10708;

    // 0x141bfd0bf: sub rax, rcx
    rax = v11833;

    // 0x141bfd0c2: add rdx, rcx
    rdx = v11841;

    // 0x141bfd0cf: add r9, rdx
    r9 = t364;

    // 0x141bfd0d2: mov r10, qword ptr [rbp - 0x28]
    r10 = v10822;

    // 0x141bfd0da: add r9, rax
    r9 = v11873;

    // 0x141bfd0dd: mov r15, qword ptr [rbp - 0x20]
    r15 = v8413;

    // 0x141bfd0e1: mov rdx, r15
    rdx = v11895;

    // 0x141bfd0e4: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8608;

    // 0x141bfd0e8: imul rdx, rdi
    rdx = v11899;

    // 0x141bfd12a: mov r14, qword ptr [rbp - 0x10]
    r14 = v11303;

    // 0x141bfd12e: imul rdx, r14
    rdx = t365;

    // 0x141bfd132: add rcx, rdx
    rcx = t366;

    // 0x141bfd135: sub rax, rdx
    rax = t367;

    // 0x141bfd138: add rsi, rax
    rsi = t368;

    // 0x141bfd13b: imul rsi, qword ptr [rbp - 0x30]
    rsi = v11967;

    // 0x141bfd140: add rcx, rsi
    rcx = t369;

    // 0x141bfd143: sub rax, rsi
    rax = t370;

    // 0x141bfd146: mov rdx, r10
    rdx = v11881;

    // 0x141bfd149: or rdx, r8
    rdx = v11849;

    // 0x141bfd150: mov r10, rdx
    r10 = v11997;

    // 0x141bfd157: add rax, rcx
    rax = v11979;

    // 0x141bfd15a: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10358;

    // 0x141bfd168: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v8634;

    // 0x141bfd16f: mov r8, qword ptr [rbp - 0x78]
    r8 = v9164;

    // 0x141bfd173: sub rdi, r8
    rdi = v12038;

    // 0x141bfd176: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v9414;

    // 0x141bfd17f: mov bl, byte ptr [rbp - 1]
    rbx = t371;

    // 0x141bfd184: mov rdx, rcx
    rdx = v12056;

    // 0x141bfd198: or rsi, r10
    rsi = v12008;

    // 0x141bfd19f: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10263;

    // 0x141bfd1a3: or rcx, r15
    rcx = v12101;

    // 0x141bfd1a6: or rcx, r14
    rcx = t372;

    // 0x141bfd1a9: or rcx, qword ptr [rbp - 0x38]
    rcx = v12110;

    // 0x141bfd1ad: add rsi, r8
    rsi = v12040;

    // 0x141bfd1b0: mov r13, qword ptr [rbp - 0xe0]
    r13 = v8884;

    // 0x141bfd1b7: imul r13, rcx
    r13 = t373;

    // 0x141bfd1bb: mov r15, rcx
    r15 = v12117;

    // 0x141bfd1be: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9073;

    // 0x141bfd1d0: mov rdx, rcx
    rdx = v12140;

    // 0x141bfd208: or rcx, r14
    rcx = v12219;

    // 0x141bfd240: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10970;

    // 0x141bfd247: lea rdx, [r8 + rdx + 0x1f3d3]
    rdx = t374;

    // 0x141bfd24f: mov r12, qword ptr [rbp - 0xf0]
    r12 = v7128;

    // 0x141bfd271: seta al
    rax = t375;

    // 0x141bfd28f: or rcx, r10
    rcx = v12415;

    // 0x141bfd2a0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v8865;

    // 0x141bfd2a7: add rcx, rdi
    rcx = v12435;

    // 0x141bfd2aa: add rax, rdi
    rax = v12435;

    // 0x141bfd2ad: mov rdi, r13
    rdi = v12134;

    // 0x141bfd2b0: sub rcx, r13
    rcx = t376;

    // 0x141bfd2b3: sub rax, r13
    rax = t377;

    // 0x141bfd2b6: add rdi, qword ptr [rbp - 0x100]
    rdi = t378;

    // 0x141bfd2bd: mov r11, qword ptr [rbp - 0x18]
    r11 = v10708;

    // 0x141bfd2c5: sub rax, rcx
    rax = v12463;

    // 0x141bfd2c8: add rdi, rcx
    rdi = v12471;

    // 0x141bfd2d5: add rcx, rdi
    rcx = t379;

    // 0x141bfd2d8: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10822;

    // 0x141bfd2e0: add rcx, rax
    rcx = v12503;

    // 0x141bfd2f5: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8008;

    // 0x141bfd304: add rax, rcx
    rax = v12538;

    // 0x141bfd30f: mov rdi, qword ptr [rbp - 0x110]
    rdi = v8649;

    // 0x141bfd316: mov rax, qword ptr [rbp - 0x108]
    rax = v8564;

    // 0x141bfd31d: sub rdi, rax
    rdi = t380;

    // 0x141bfd320: imul rdi, r15
    rdi = t381;

    // 0x141bfd324: add rdi, rax
    rdi = t382;

    // 0x141bfd331: mov rcx, qword ptr [rbp - 0x118]
    rcx = v8675;

    // 0x141bfd33c: sub rcx, rdi
    rcx = t383;

    // 0x141bfd343: sub rax, rdi
    rax = t384;

    // 0x141bfd346: sub rax, rcx
    rax = v12611;

    // 0x141bfd349: add rcx, rdi
    rcx = v12583;

    // 0x141bfd350: add rcx, rax
    rcx = v12627;

    // 0x141bfd35b: mov rax, qword ptr [rbp - 0x138]
    rax = v8292;

    // 0x141bfd362: or rax, qword ptr [rbp - 0x148]
    rax = v8194;

    // 0x141bfd369: mov r10, qword ptr [rbp - 0x128]
    r10 = v8396;

    // 0x141bfd370: or r10, rax
    r10 = v12660;

    // 0x141bfd381: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8551;

    // 0x141bfd385: imul rdi, rsi
    rdi = t385;

    // 0x141bfd389: mov r15, qword ptr [rbp - 0x10]
    r15 = v11303;

    // 0x141bfd38d: or r10, r15
    r10 = v12686;

    // 0x141bfd390: imul r10, rsi
    r10 = t386;

    // 0x141bfd39e: mov rax, r10
    rax = v12695;

    // 0x141bfd3a1: imul rax, r9
    rax = t387;

    // 0x141bfd3a5: add rax, rdi
    rax = t388;

    // 0x141bfd3a8: imul r10, rcx
    r10 = t389;

    // 0x141bfd3b6: mov rdi, rsi
    rdi = v12680;

    // 0x141bfd3b9: imul rcx, rsi
    rcx = t390;

    // 0x141bfd3bd: imul rdi, r9
    rdi = t391;

    // 0x141bfd3c1: add rcx, r10
    rcx = t392;

    // 0x141bfd3c4: add rdi, r10
    rdi = t393;

    // 0x141bfd3c7: mov r14, qword ptr [rbp - 0x30]
    r14 = v11223;

    // 0x141bfd3cb: imul rcx, r14
    rcx = v12731;

    // 0x141bfd3cf: add rax, rcx
    rax = t394;

    // 0x141bfd3d2: sub rdi, rcx
    rdi = t395;

    // 0x141bfd3d5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v11997;

    // 0x141bfd3dd: add rdi, rax
    rdi = v12753;

    // 0x141bfd3f2: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8662;

    // 0x141bfd3f9: imul rax, rdi
    rax = t396;

    // 0x141bfd3fd: mov r10, qword ptr [rbp - 0x90]
    r10 = v8784;

    // 0x141bfd404: add rax, r10
    rax = t397;

    // 0x141bfd411: imul rcx, rdi
    rcx = t398;

    // 0x141bfd415: add rdi, r10
    rdi = t399;

    // 0x141bfd418: add rcx, r10
    rcx = t400;

    // 0x141bfd41b: add r10, qword ptr [rbp - 0x78]
    r10 = v12802;

    // 0x141bfd41f: mov r9, qword ptr [rbp - 0x20]
    r9 = v8413;

    // 0x141bfd423: imul rax, r9
    rax = v12804;

    // 0x141bfd427: sub rdi, rax
    rdi = t401;

    // 0x141bfd42a: imul rdi, r15
    rdi = t402;

    // 0x141bfd42e: sub rcx, rax
    rcx = t403;

    // 0x141bfd431: sub rcx, rdi
    rcx = t404;

    // 0x141bfd434: imul rcx, r14
    rcx = v12868;

    // 0x141bfd438: sub r10, rax
    r10 = t405;

    // 0x141bfd43b: sub r10, rdi
    r10 = t406;

    // 0x141bfd43e: sub r10, rcx
    r10 = t407;

    // 0x141bfd445: add rax, qword ptr [rbp - 0x58]
    rax = t408;

    // 0x141bfd449: add rax, rdi
    rax = t409;

    // 0x141bfd44c: add rax, rcx
    rax = t410;

    // 0x141bfd44f: add rax, r10
    rax = v12924;

    // 0x141bfd464: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8582;

    // 0x141bfd46e: add rax, qword ptr [rbp - 0x48]
    rax = t411;

    // 0x141bfd480: add rcx, rax
    rcx = v12975;

    // 0x141bfd4a4: imul r8, r9
    r8 = v12324;

    // 0x141bfd4b2: imul rcx, r9
    rcx = v13029;

    // 0x141bfd4c3: imul rax, r15
    rax = t412;

    // 0x141bfd4c7: sub rcx, rax
    rcx = t413;

    // 0x141bfd4d4: add rsi, rcx
    rsi = t414;

    // 0x141bfd4d7: imul rsi, r14
    rsi = v13059;

    // 0x141bfd4db: sub rcx, rsi
    rcx = t415;

    // 0x141bfd4e8: add rdi, rcx
    rdi = t416;

    // 0x141bfd4ef: sub rcx, rdi
    rcx = v13071;

    // 0x141bfd4fc: add r9, rcx
    r9 = t417;

    // 0x141bfd50a: add r8, rax
    r8 = t418;

    // 0x141bfd50d: add r8, rsi
    r8 = t419;

    // 0x141bfd510: add r8, rdi
    r8 = v13131;

    // 0x141bfd513: add r8, r9
    r8 = v13139;

    // 0x141bfd520: add rax, r8
    rax = t420;

    // 0x141bfd523: add rax, rdx
    rax = t421;

    // 0x141bfd52d: pop rbp
    rbp = v7979;

    // 0x140477995: mov rsp, r12
    rsp = v12330;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11293;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11887;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12021;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12124;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12517;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12548;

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
    rbx = v12639;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12775;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12932;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404779a5: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t422;
    *(uint8_t*)0x7fff001fee4e = t423;
    *(uint8_t*)0x7fff001fee4d = t424;
    *(uint8_t*)0x7fff001fee4c = t425;
    *(uint8_t*)0x7fff001fee4b = t426;
    *(uint8_t*)0x7fff001fee4a = t427;
    *(uint8_t*)0x7fff001fee49 = t428;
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
    *(uint8_t*)0x7fff001fee77 = t429;
    *(uint8_t*)0x7fff001fee76 = t430;
    *(uint8_t*)0x7fff001fee75 = t431;
    *(uint8_t*)0x7fff001fee74 = t432;
    *(uint8_t*)0x7fff001fee73 = t433;
    *(uint8_t*)0x7fff001fee72 = t434;
    *(uint8_t*)0x7fff001fee71 = t435;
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

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t436;
    *(uint8_t*)0x7fff001fee96 = t437;
    *(uint8_t*)0x7fff001fee95 = t438;
    *(uint8_t*)0x7fff001fee94 = t439;
    *(uint8_t*)0x7fff001fee93 = t440;
    *(uint8_t*)0x7fff001fee92 = t441;
    *(uint8_t*)0x7fff001fee91 = t442;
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
    *(uint8_t*)0x7fff001feecf = t443;
    *(uint8_t*)0x7fff001feece = t444;
    *(uint8_t*)0x7fff001feecd = t445;
    *(uint8_t*)0x7fff001feecc = t446;
    *(uint8_t*)0x7fff001feecb = t447;
    *(uint8_t*)0x7fff001feeca = t448;
    *(uint8_t*)0x7fff001feec9 = t449;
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
    *(uint8_t*)0x7fff001fee27 = t450;
    *(uint8_t*)0x7fff001fee26 = t451;
    *(uint8_t*)0x7fff001fee25 = t452;
    *(uint8_t*)0x7fff001fee24 = t453;
    *(uint8_t*)0x7fff001fee23 = t454;
    *(uint8_t*)0x7fff001fee22 = t455;
    *(uint8_t*)0x7fff001fee21 = t456;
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
    *(uint8_t*)0x7fff001fef2f = t457;
    *(uint8_t*)0x7fff001fef2e = t458;
    *(uint8_t*)0x7fff001fef2d = t459;
    *(uint8_t*)0x7fff001fef2c = t460;
    *(uint8_t*)0x7fff001fef2b = t461;
    *(uint8_t*)0x7fff001fef2a = t462;
    *(uint8_t*)0x7fff001fef29 = t463;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t464;
    *(uint8_t*)0x7fff001fef3e = t465;
    *(uint8_t*)0x7fff001fef3d = t466;
    *(uint8_t*)0x7fff001fef3c = t467;
    *(uint8_t*)0x7fff001fef3b = t468;
    *(uint8_t*)0x7fff001fef3a = t469;
    *(uint8_t*)0x7fff001fef39 = t470;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t471;
    *(uint8_t*)0x7fff001fef46 = t472;
    *(uint8_t*)0x7fff001fef45 = t473;
    *(uint8_t*)0x7fff001fef44 = t474;
    *(uint8_t*)0x7fff001fef43 = t475;
    *(uint8_t*)0x7fff001fef42 = t476;
    *(uint8_t*)0x7fff001fef41 = t477;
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
    *(uint8_t*)0x7fff001fef67 = t478;
    *(uint8_t*)0x7fff001fef66 = t479;
    *(uint8_t*)0x7fff001fef65 = t480;
    *(uint8_t*)0x7fff001fef64 = t481;
    *(uint8_t*)0x7fff001fef63 = t482;
    *(uint8_t*)0x7fff001fef62 = t483;
    *(uint8_t*)0x7fff001fef61 = t484;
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
    *(uint8_t*)0x7fff001fef97 = t485;
    *(uint8_t*)0x7fff001fef96 = t486;
    *(uint8_t*)0x7fff001fef95 = t487;
    *(uint8_t*)0x7fff001fef94 = t488;
    *(uint8_t*)0x7fff001fef93 = t489;
    *(uint8_t*)0x7fff001fef92 = t490;
    *(uint8_t*)0x7fff001fef91 = t491;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t492;
    *(uint8_t*)0x7fff001fef9e = t493;
    *(uint8_t*)0x7fff001fef9d = t494;
    *(uint8_t*)0x7fff001fef9c = t495;
    *(uint8_t*)0x7fff001fef9b = t496;
    *(uint8_t*)0x7fff001fef9a = t497;
    *(uint8_t*)0x7fff001fef99 = t498;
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
    *(uint8_t*)0x7fff001fefb7 = t499;
    *(uint8_t*)0x7fff001fefb6 = t500;
    *(uint8_t*)0x7fff001fefb5 = t501;
    *(uint8_t*)0x7fff001fefb4 = t502;
    *(uint8_t*)0x7fff001fefb3 = t503;
    *(uint8_t*)0x7fff001fefb2 = t504;
    *(uint8_t*)0x7fff001fefb1 = t505;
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

    // 0x140431cd3: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142694176: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142694184: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x142694199: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141bfc475: push rbp
    *(uint8_t*)0x7fff001fee37 = t478;
    *(uint8_t*)0x7fff001fee36 = t479;
    *(uint8_t*)0x7fff001fee35 = t480;
    *(uint8_t*)0x7fff001fee34 = t481;
    *(uint8_t*)0x7fff001fee33 = t482;
    *(uint8_t*)0x7fff001fee32 = t483;
    *(uint8_t*)0x7fff001fee31 = t484;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141bfc490: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v2807;

    // 0x141bfc4b9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2833;

    // 0x141bfc53d: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v2993;

    // 0x141bfc551: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v2870;

    // 0x141bfc589: mov qword ptr [rbp - 0x138], rdx
    *(uint64_t*)0x7fff001fecf8 = v3091;

    // 0x141bfc5d3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfc5da: mov qword ptr [rbp - 0x128], rdi
    *(uint64_t*)0x7fff001fed08 = v3195;

    // 0x141bfc5ec: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3212;

    // 0x141bfc604: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xcdaa1d7ff6ec8726;

    // 0x141bfc60b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v3253;

    // 0x141bfc619: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x141bfc652: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t506;
    *(uint8_t*)0x7fff001fedb6 = t507;
    *(uint8_t*)0x7fff001fedb5 = t508;
    *(uint8_t*)0x7fff001fedb4 = t509;
    *(uint8_t*)0x7fff001fedb3 = t510;
    *(uint8_t*)0x7fff001fedb2 = t511;
    *(uint8_t*)0x7fff001fedb1 = t512;
    *(uint64_t*)0x7fff001fedb0 = v3350;

    // 0x141bfc659: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t513;
    *(uint8_t*)0x7fff001fed2e = t514;
    *(uint8_t*)0x7fff001fed2d = t515;
    *(uint8_t*)0x7fff001fed2c = t516;
    *(uint8_t*)0x7fff001fed2b = t517;
    *(uint8_t*)0x7fff001fed2a = t518;
    *(uint8_t*)0x7fff001fed29 = t519;
    *(uint64_t*)0x7fff001fed28 = v3363;

    // 0x141bfc664: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3381;

    // 0x141bfc670: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t520;
    *(uint8_t*)0x7fff001fed5e = t521;
    *(uint8_t*)0x7fff001fed5d = t522;
    *(uint8_t*)0x7fff001fed5c = t523;
    *(uint8_t*)0x7fff001fed5b = t524;
    *(uint8_t*)0x7fff001fed5a = t525;
    *(uint8_t*)0x7fff001fed59 = t526;
    *(uint64_t*)0x7fff001fed58 = v3394;

    // 0x141bfc67c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3407;

    // 0x141bfc685: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t527;
    *(uint8_t*)0x7fff001fedfe = t528;
    *(uint8_t*)0x7fff001fedfd = t529;
    *(uint8_t*)0x7fff001fedfc = t530;
    *(uint8_t*)0x7fff001fedfb = t531;
    *(uint8_t*)0x7fff001fedfa = t532;
    *(uint8_t*)0x7fff001fedf9 = t533;
    *(uint64_t*)0x7fff001fedf8 = v3420;

    // 0x141bfc691: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t534;
    *(uint8_t*)0x7fff001fed4e = t535;
    *(uint8_t*)0x7fff001fed4d = t536;
    *(uint8_t*)0x7fff001fed4c = t537;
    *(uint8_t*)0x7fff001fed4b = t538;
    *(uint8_t*)0x7fff001fed4a = t539;
    *(uint8_t*)0x7fff001fed49 = t540;
    *(uint64_t*)0x7fff001fed48 = v3433;

    // 0x141bfc6a8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t541;
    *(uint8_t*)0x7fff001fed26 = t542;
    *(uint8_t*)0x7fff001fed25 = t543;
    *(uint8_t*)0x7fff001fed24 = t544;
    *(uint8_t*)0x7fff001fed23 = t545;
    *(uint8_t*)0x7fff001fed22 = t546;
    *(uint8_t*)0x7fff001fed21 = t547;
    *(uint64_t*)0x7fff001fed20 = v3448;

    // 0x141bfc6b7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t548;
    *(uint8_t*)0x7fff001fed16 = t549;
    *(uint8_t*)0x7fff001fed15 = t550;
    *(uint8_t*)0x7fff001fed14 = t551;
    *(uint8_t*)0x7fff001fed13 = t552;
    *(uint8_t*)0x7fff001fed12 = t553;
    *(uint8_t*)0x7fff001fed11 = t554;
    *(uint64_t*)0x7fff001fed10 = v3461;

    // 0x141bfc6c6: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3474;

    // 0x141bfc6f4: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001fece7 = t513;
    *(uint8_t*)0x7fff001fece6 = t514;
    *(uint8_t*)0x7fff001fece5 = t515;
    *(uint8_t*)0x7fff001fece4 = t516;
    *(uint8_t*)0x7fff001fece3 = t517;
    *(uint8_t*)0x7fff001fece2 = t518;
    *(uint8_t*)0x7fff001fece1 = t519;
    *(uint64_t*)0x7fff001fece0 = v3363;

    // 0x141bfc709: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3517;

    // 0x141bfc710: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v3446;

    // 0x141bfc734: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v3563;

    // 0x141bfc745: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3583;

    // 0x141bfc74f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t555;
    *(uint8_t*)0x7fff001fedd6 = t556;
    *(uint8_t*)0x7fff001fedd5 = t557;
    *(uint8_t*)0x7fff001fedd4 = t558;
    *(uint8_t*)0x7fff001fedd3 = t559;
    *(uint8_t*)0x7fff001fedd2 = t560;
    *(uint8_t*)0x7fff001fedd1 = t561;
    *(uint64_t*)0x7fff001fedd0 = v3602;

    // 0x141bfc756: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t562;
    *(uint8_t*)0x7fff001fee06 = t563;
    *(uint8_t*)0x7fff001fee05 = t564;
    *(uint8_t*)0x7fff001fee04 = t565;
    *(uint8_t*)0x7fff001fee03 = t566;
    *(uint8_t*)0x7fff001fee02 = t567;
    *(uint8_t*)0x7fff001fee01 = t568;
    *(uint64_t*)0x7fff001fee00 = v3621;

    // 0x141bfc76a: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3644;

    // 0x141bfc77e: mov qword ptr [rbp - 0xf8], r14
    *(uint64_t*)0x7fff001fed38 = v3664;

    // 0x141bfc788: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t569;
    *(uint8_t*)0x7fff001fed56 = t570;
    *(uint8_t*)0x7fff001fed55 = t571;
    *(uint8_t*)0x7fff001fed54 = t572;
    *(uint8_t*)0x7fff001fed53 = t573;
    *(uint8_t*)0x7fff001fed52 = t574;
    *(uint8_t*)0x7fff001fed51 = t575;
    *(uint64_t*)0x7fff001fed50 = v3683;

    // 0x141bfc799: cmp rax, rsi
    *(bytes<0>*)<sym> = 0xb22428042ba4f51d;

    // 0x141bfc7ac: cmp rax, r14
    *(bytes<0>*)<sym> = 0xb22428042ba4f51e;

    // 0x141bfc7b2: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v2673;

    // 0x141bfc7e7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3733;

    // 0x141bfc7f7: cmp rsi, r12
    *(bytes<0>*)<sym> = 0x8e5df0d2fd092a06;

    // 0x141bfc82f: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3872;

    // 0x141bfc882: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3963;

    // 0x141bfc933: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v3821;

    // 0x141bfc93e: mov qword ptr [rbp - 0xd0], r14
    *(uint64_t*)0x7fff001fed60 = v4179;

    // 0x141bfc99b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4301;

    // 0x141bfc9fe: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v4415;

    // 0x141bfcae8: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v4687;

    // 0x141bfcb04: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4715;

    // 0x141bfcbbc: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4942;

    // 0x141bfcbff: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5022;

    // 0x141bfcc20: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5061;

    // 0x141bfcc70: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v5156;

    // 0x141bfcc88: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v5180;

    // 0x141bfcd9c: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5506;

    // 0x141bfcde6: cmp r11, rcx
    *(bytes<0>*)<sym> = t576;

    // 0x141bfce29: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t577;
    *(uint8_t*)0x7fff001fedee = t578;
    *(uint8_t*)0x7fff001feded = t579;
    *(uint8_t*)0x7fff001fedec = t580;
    *(uint8_t*)0x7fff001fedeb = t581;
    *(uint8_t*)0x7fff001fedea = t582;
    *(uint8_t*)0x7fff001fede9 = t583;
    *(uint64_t*)0x7fff001fede8 = v5673;

    // 0x141bfce5a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v5620;

    // 0x141bfce61: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5768;

    // 0x141bfce79: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v5789;

    // 0x141bfceb9: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed90 = v4213;

    // 0x141bfcf18: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v6021;

    // 0x141bfcf3d: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v6101;

    // 0x141bfcf4e: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v6121;

    // 0x141bfcfaa: mov r14d, esi
    *(bytes<0>*)<sym> = t584;

    // 0x141bfcfad: and r14d, r12d
    *(bytes<0>*)<sym> = t585;

    // 0x141bfcfb0: mov eax, esi
    *(bytes<0>*)<sym> = t584;

    // 0x141bfcfb2: and eax, 0x71f317
    *(bytes<0>*)<sym> = t586;

    // 0x141bfcfb7: add eax, eax
    *(bytes<0>*)<sym> = t587;

    // 0x141bfcfb9: add r13d, 0xfff1f317
    *(bytes<0>*)<sym> = t588;

    // 0x141bfcfc0: and r13d, r12d
    *(bytes<0>*)<sym> = t589;

    // 0x141bfcfc3: neg eax
    *(bytes<0>*)<sym> = t590;

    // 0x141bfcfc5: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t591;

    // 0x141bfcfc8: add edi, 0xfff1f317
    *(bytes<0>*)<sym> = t592;

    // 0x141bfcfce: and edi, r12d
    *(bytes<0>*)<sym> = t593;

    // 0x141bfcfd8: mov r15d, ebx
    *(bytes<0>*)<sym> = t594;

    // 0x141bfcfdb: and r15d, r12d
    *(bytes<0>*)<sym> = t595;

    // 0x141bfcfe8: and ecx, 0x8a97
    *(bytes<0>*)<sym> = t596;

    // 0x141bfcff1: cmp edi, r13d
    *(bytes<0>*)<sym> = t597;

    // 0x141bfcff8: cmp r13d, r14d
    *(bytes<0>*)<sym> = t598;

    // 0x141bfcffb: adc ebx, 0xff80454b
    *(bytes<0>*)<sym> = t599;

    // 0x141bfd004: sub r14d, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x141bfd007: sub r14d, r8d
    *(bytes<0>*)<sym> = t601;

    // 0x141bfd014: and r13d, r12d
    *(bytes<0>*)<sym> = t602;

    // 0x141bfd022: and eax, 0x14f1
    *(bytes<0>*)<sym> = t603;

    // 0x141bfd027: and ebx, r12d
    *(bytes<0>*)<sym> = t604;

    // 0x141bfd02c: cmp r13d, ebx
    *(bytes<0>*)<sym> = t605;

    // 0x141bfd036: add ecx, r8d
    *(bytes<0>*)<sym> = t606;

    // 0x141bfd03d: and r13d, r8d
    *(bytes<0>*)<sym> = t607;

    // 0x141bfd040: or r13d, esi
    *(bytes<0>*)<sym> = t608;

    // 0x141bfd043: add r13d, eax
    *(bytes<0>*)<sym> = t609;

    // 0x141bfd046: cmp ebx, r15d
    *(bytes<0>*)<sym> = t610;

    // 0x141bfd063: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x1;
    *(uint8_t*)0x7fff001fece3 = 0x40;
    *(uint8_t*)0x7fff001fece2 = 0x1b;
    *(uint8_t*)0x7fff001fece1 = 0xc9;
    *(uint64_t*)0x7fff001fece0 = v6527;

    // 0x141bfd067: sub r14d, r13d
    *(bytes<0>*)<sym> = t611;

    // 0x141bfd06a: add r14d, 0xffff8a78
    *(bytes<0>*)<sym> = t612;

    // 0x141bfd153: mov qword ptr [rbp - 0x70], rdx
    *(uint64_t*)0x7fff001fedc0 = v6795;

    // 0x141bfd1e1: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd1ea: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141bfd211: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd22a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd234: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141bfd256: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v7126;

    // 0x141bfd25a: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t613;
    *(uint8_t*)0x7fff001fee4e = t614;
    *(uint8_t*)0x7fff001fee4d = t615;
    *(uint8_t*)0x7fff001fee4c = t616;
    *(uint8_t*)0x7fff001fee4b = t617;
    *(uint8_t*)0x7fff001fee4a = t618;
    *(uint8_t*)0x7fff001fee49 = t619;
    *(uint64_t*)0x7fff001fee48 = v6091;

    // 0x141bfd25f: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v6685;

    // 0x141bfd264: mov qword ptr [r12 + 0x48], rax
    *(uint64_t*)0x7fff001fee88 = v6819;

    // 0x141bfd269: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t627;
    *(uint8_t*)0x7fff001feece = t628;
    *(uint8_t*)0x7fff001feecd = t629;
    *(uint8_t*)0x7fff001feecc = t630;
    *(uint8_t*)0x7fff001feecb = t631;
    *(uint8_t*)0x7fff001feeca = t632;
    *(uint8_t*)0x7fff001feec9 = t633;
    *(uint64_t*)0x7fff001feec8 = v6922;

    // 0x141bfd2e3: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v7315;

    // 0x141bfd307: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7346;

    // 0x141bfd353: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t641;
    *(uint8_t*)0x7fff001fef96 = t642;
    *(uint8_t*)0x7fff001fef95 = t643;
    *(uint8_t*)0x7fff001fef94 = t644;
    *(uint8_t*)0x7fff001fef93 = t645;
    *(uint8_t*)0x7fff001fef92 = t646;
    *(uint8_t*)0x7fff001fef91 = t647;
    *(uint64_t*)0x7fff001fef90 = v7437;

    // 0x141bfd3e0: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t648;
    *(uint8_t*)0x7fff001fef9e = t649;
    *(uint8_t*)0x7fff001fef9d = t650;
    *(uint8_t*)0x7fff001fef9c = t651;
    *(uint8_t*)0x7fff001fef9b = t652;
    *(uint8_t*)0x7fff001fef9a = t653;
    *(uint8_t*)0x7fff001fef99 = t654;
    *(uint64_t*)0x7fff001fef98 = v7573;

    // 0x141bfd452: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t655;
    *(uint8_t*)0x7fff001fefb6 = t656;
    *(uint8_t*)0x7fff001fefb5 = t657;
    *(uint8_t*)0x7fff001fefb4 = t658;
    *(uint8_t*)0x7fff001fefb3 = t659;
    *(uint8_t*)0x7fff001fefb2 = t660;
    *(uint8_t*)0x7fff001fefb1 = t661;
    *(uint64_t*)0x7fff001fefb0 = v7730;

    // 0x141bfd483: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7775;

    // 0x141bfd49c: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7804;

    // 0x141bfc475: push rbp
    *(uint8_t*)0x7fff001fee37 = t662;
    *(uint8_t*)0x7fff001fee36 = t663;
    *(uint8_t*)0x7fff001fee35 = t664;
    *(uint8_t*)0x7fff001fee34 = t665;
    *(uint8_t*)0x7fff001fee33 = t666;
    *(uint8_t*)0x7fff001fee32 = t667;
    *(uint8_t*)0x7fff001fee31 = t668;
    *(uint64_t*)0x7fff001fee30 = v7979;

    // 0x141bfc490: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v8008;

    // 0x141bfc4b9: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8034;

    // 0x141bfc53d: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8194;

    // 0x141bfc551: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v8071;

    // 0x141bfc589: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8292;

    // 0x141bfc5d3: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfc5da: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8396;

    // 0x141bfc5ec: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8413;

    // 0x141bfc604: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x376046cc682f37ea;

    // 0x141bfc60b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8454;

    // 0x141bfc619: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v8006;

    // 0x141bfc652: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t669;
    *(uint8_t*)0x7fff001fedb6 = t670;
    *(uint8_t*)0x7fff001fedb5 = t671;
    *(uint8_t*)0x7fff001fedb4 = t672;
    *(uint8_t*)0x7fff001fedb3 = t673;
    *(uint8_t*)0x7fff001fedb2 = t674;
    *(uint8_t*)0x7fff001fedb1 = t675;
    *(uint64_t*)0x7fff001fedb0 = v8551;

    // 0x141bfc659: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t676;
    *(uint8_t*)0x7fff001fed2e = t677;
    *(uint8_t*)0x7fff001fed2d = t678;
    *(uint8_t*)0x7fff001fed2c = t679;
    *(uint8_t*)0x7fff001fed2b = t680;
    *(uint8_t*)0x7fff001fed2a = t681;
    *(uint8_t*)0x7fff001fed29 = t682;
    *(uint64_t*)0x7fff001fed28 = v8564;

    // 0x141bfc664: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xc6;
    *(uint8_t*)0x7fff001fed9e = 0x45;
    *(uint8_t*)0x7fff001fed9d = 0x7;
    *(uint8_t*)0x7fff001fed9c = 0xc8;
    *(uint8_t*)0x7fff001fed9b = 0xee;
    *(uint8_t*)0x7fff001fed9a = 0x4b;
    *(uint8_t*)0x7fff001fed99 = 0xb7;
    *(uint64_t*)0x7fff001fed98 = v8582;

    // 0x141bfc670: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t683;
    *(uint8_t*)0x7fff001fed5e = t684;
    *(uint8_t*)0x7fff001fed5d = t685;
    *(uint8_t*)0x7fff001fed5c = t686;
    *(uint8_t*)0x7fff001fed5b = t687;
    *(uint8_t*)0x7fff001fed5a = t688;
    *(uint8_t*)0x7fff001fed59 = t689;
    *(uint64_t*)0x7fff001fed58 = v8595;

    // 0x141bfc67c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8608;

    // 0x141bfc685: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t690;
    *(uint8_t*)0x7fff001fedfe = t691;
    *(uint8_t*)0x7fff001fedfd = t692;
    *(uint8_t*)0x7fff001fedfc = t693;
    *(uint8_t*)0x7fff001fedfb = t694;
    *(uint8_t*)0x7fff001fedfa = t695;
    *(uint8_t*)0x7fff001fedf9 = t696;
    *(uint64_t*)0x7fff001fedf8 = v8621;

    // 0x141bfc691: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t697;
    *(uint8_t*)0x7fff001fed4e = t698;
    *(uint8_t*)0x7fff001fed4d = t699;
    *(uint8_t*)0x7fff001fed4c = t700;
    *(uint8_t*)0x7fff001fed4b = t701;
    *(uint8_t*)0x7fff001fed4a = t702;
    *(uint8_t*)0x7fff001fed49 = t703;
    *(uint64_t*)0x7fff001fed48 = v8634;

    // 0x141bfc6a8: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t704;
    *(uint8_t*)0x7fff001fed26 = t705;
    *(uint8_t*)0x7fff001fed25 = t706;
    *(uint8_t*)0x7fff001fed24 = t707;
    *(uint8_t*)0x7fff001fed23 = t708;
    *(uint8_t*)0x7fff001fed22 = t709;
    *(uint8_t*)0x7fff001fed21 = t710;
    *(uint64_t*)0x7fff001fed20 = v8649;

    // 0x141bfc6b7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t711;
    *(uint8_t*)0x7fff001fed16 = t712;
    *(uint8_t*)0x7fff001fed15 = t713;
    *(uint8_t*)0x7fff001fed14 = t714;
    *(uint8_t*)0x7fff001fed13 = t715;
    *(uint8_t*)0x7fff001fed12 = t716;
    *(uint8_t*)0x7fff001fed11 = t717;
    *(uint64_t*)0x7fff001fed10 = v8662;

    // 0x141bfc6c6: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x2f;
    *(uint8_t*)0x7fff001fed1e = 0xda;
    *(uint8_t*)0x7fff001fed1d = 0x1;
    *(uint8_t*)0x7fff001fed1c = 0xeb;
    *(uint8_t*)0x7fff001fed1b = 0x7e;
    *(uint8_t*)0x7fff001fed1a = 0xcd;
    *(uint8_t*)0x7fff001fed19 = 0x49;
    *(uint64_t*)0x7fff001fed18 = v8675;

    // 0x141bfc6f4: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001fecdf = t676;
    *(uint8_t*)0x7fff001fecde = t677;
    *(uint8_t*)0x7fff001fecdd = t678;
    *(uint8_t*)0x7fff001fecdc = t679;
    *(uint8_t*)0x7fff001fecdb = t680;
    *(uint8_t*)0x7fff001fecda = t681;
    *(uint8_t*)0x7fff001fecd9 = t682;
    *(uint64_t*)0x7fff001fecd8 = v8564;

    // 0x141bfc709: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v8718;

    // 0x141bfc710: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v8647;

    // 0x141bfc734: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v8764;

    // 0x141bfc745: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x1a;
    *(uint8_t*)0x7fff001feda6 = 0x37;
    *(uint8_t*)0x7fff001feda5 = 0xda;
    *(uint8_t*)0x7fff001feda4 = 0xcd;
    *(uint8_t*)0x7fff001feda3 = 0xb0;
    *(uint8_t*)0x7fff001feda2 = 0xbe;
    *(uint8_t*)0x7fff001feda1 = 0x40;
    *(uint64_t*)0x7fff001feda0 = v8784;

    // 0x141bfc74f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = t718;
    *(uint8_t*)0x7fff001fedd6 = t719;
    *(uint8_t*)0x7fff001fedd5 = t720;
    *(uint8_t*)0x7fff001fedd4 = t721;
    *(uint8_t*)0x7fff001fedd3 = t722;
    *(uint8_t*)0x7fff001fedd2 = t723;
    *(uint8_t*)0x7fff001fedd1 = t724;
    *(uint64_t*)0x7fff001fedd0 = v8803;

    // 0x141bfc756: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t725;
    *(uint8_t*)0x7fff001fee06 = t726;
    *(uint8_t*)0x7fff001fee05 = t727;
    *(uint8_t*)0x7fff001fee04 = t728;
    *(uint8_t*)0x7fff001fee03 = t729;
    *(uint8_t*)0x7fff001fee02 = t730;
    *(uint8_t*)0x7fff001fee01 = t731;
    *(uint64_t*)0x7fff001fee00 = v8822;

    // 0x141bfc76a: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x33;
    *(uint8_t*)0x7fff001fed36 = 0x9d;
    *(uint8_t*)0x7fff001fed35 = 0xb5;
    *(uint8_t*)0x7fff001fed34 = 0x30;
    *(uint8_t*)0x7fff001fed33 = 0x13;
    *(uint8_t*)0x7fff001fed32 = 0xcf;
    *(uint8_t*)0x7fff001fed31 = 0x56;
    *(uint64_t*)0x7fff001fed30 = v8845;

    // 0x141bfc77e: mov qword ptr [rbp - 0xf8], r14
    *(uint8_t*)0x7fff001fed3f = 0xa6;
    *(uint8_t*)0x7fff001fed3e = 0x36;
    *(uint8_t*)0x7fff001fed3d = 0xba;
    *(uint8_t*)0x7fff001fed3c = 0x9f;
    *(uint8_t*)0x7fff001fed3b = 0x8e;
    *(uint8_t*)0x7fff001fed3a = 0xbe;
    *(uint8_t*)0x7fff001fed39 = 0x42;
    *(uint64_t*)0x7fff001fed38 = v8865;

    // 0x141bfc788: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t732;
    *(uint8_t*)0x7fff001fed56 = t733;
    *(uint8_t*)0x7fff001fed55 = t734;
    *(uint8_t*)0x7fff001fed54 = t735;
    *(uint8_t*)0x7fff001fed53 = t736;
    *(uint8_t*)0x7fff001fed52 = t737;
    *(uint8_t*)0x7fff001fed51 = t738;
    *(uint64_t*)0x7fff001fed50 = v8884;

    // 0x141bfc799: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x1bda51509ce7a5e1;

    // 0x141bfc79c: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x141bfc7ac: cmp rax, r14
    *(bytes<0>*)<sym> = 0x1bda51509ce7a5e2;

    // 0x141bfc7b2: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v7128;

    // 0x141bfc7e7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8934;

    // 0x141bfc7f7: cmp rsi, r12
    *(bytes<0>*)<sym> = 0xf8141a1f6e4bdaca;

    // 0x141bfc82f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v9073;

    // 0x141bfc882: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9164;

    // 0x141bfc933: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9022;

    // 0x141bfc93e: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xa8;
    *(uint8_t*)0x7fff001fed66 = 0xe3;
    *(uint8_t*)0x7fff001fed65 = 0xb4;
    *(uint8_t*)0x7fff001fed64 = 0x8d;
    *(uint8_t*)0x7fff001fed63 = 0xeb;
    *(uint8_t*)0x7fff001fed62 = 0xe0;
    *(uint8_t*)0x7fff001fed61 = 0xf3;
    *(uint64_t*)0x7fff001fed60 = v9380;

    // 0x141bfc99b: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t739;
    *(uint8_t*)0x7fff001fede6 = t740;
    *(uint8_t*)0x7fff001fede5 = t741;
    *(uint8_t*)0x7fff001fede4 = t742;
    *(uint8_t*)0x7fff001fede3 = t743;
    *(uint8_t*)0x7fff001fede2 = t744;
    *(uint8_t*)0x7fff001fede1 = t745;
    *(uint64_t*)0x7fff001fede0 = v9502;

    // 0x141bfc9fe: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0xa9;
    *(uint8_t*)0x7fff001fedce = 0xaf;
    *(uint8_t*)0x7fff001fedcd = 0x7b;
    *(uint8_t*)0x7fff001fedcc = 0xed;
    *(uint8_t*)0x7fff001fedcb = 0x42;
    *(uint8_t*)0x7fff001fedca = 0x3d;
    *(uint8_t*)0x7fff001fedc9 = 0xd8;
    *(uint64_t*)0x7fff001fedc8 = v9616;

    // 0x141bfcae8: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v9888;

    // 0x141bfcafe: and ecx, r14d
    *(bytes<0>*)<sym> = t746;

    // 0x141bfcb04: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t747;
    *(uint8_t*)0x7fff001fee26 = t748;
    *(uint8_t*)0x7fff001fee25 = t749;
    *(uint8_t*)0x7fff001fee24 = t750;
    *(uint8_t*)0x7fff001fee23 = t751;
    *(uint8_t*)0x7fff001fee22 = t752;
    *(uint8_t*)0x7fff001fee21 = t753;
    *(uint64_t*)0x7fff001fee20 = v9917;

    // 0x141bfcbbc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0xe1;
    *(uint8_t*)0x7fff001fed6e = 0x85;
    *(uint8_t*)0x7fff001fed6d = 0x8d;
    *(uint8_t*)0x7fff001fed6c = 0xf0;
    *(uint8_t*)0x7fff001fed6b = 0x4c;
    *(uint8_t*)0x7fff001fed6a = 0x41;
    *(uint8_t*)0x7fff001fed69 = 0x1b;
    *(uint64_t*)0x7fff001fed68 = v10144;

    // 0x141bfcbff: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0xf9;
    *(uint8_t*)0x7fff001fed76 = 0xfb;
    *(uint8_t*)0x7fff001fed75 = 0xdd;
    *(uint8_t*)0x7fff001fed74 = 0x65;
    *(uint8_t*)0x7fff001fed73 = 0x77;
    *(uint8_t*)0x7fff001fed72 = 0xde;
    *(uint8_t*)0x7fff001fed71 = 0x2b;
    *(uint64_t*)0x7fff001fed70 = v10224;

    // 0x141bfcc20: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10263;

    // 0x141bfcc70: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x18;
    *(uint8_t*)0x7fff001fed7e = 0xde;
    *(uint8_t*)0x7fff001fed7d = 0x70;
    *(uint8_t*)0x7fff001fed7c = 0xc7;
    *(uint8_t*)0x7fff001fed7b = 0x8c;
    *(uint8_t*)0x7fff001fed7a = 0x7a;
    *(uint8_t*)0x7fff001fed79 = 0xf8;
    *(uint64_t*)0x7fff001fed78 = v10358;

    // 0x141bfcc88: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10382;

    // 0x141bfcd9c: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10708;

    // 0x141bfcde6: cmp r11, rcx
    *(bytes<0>*)<sym> = t754;

    // 0x141bfce29: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fedef = t755;
    *(uint8_t*)0x7fff001fedee = t756;
    *(uint8_t*)0x7fff001feded = t757;
    *(uint8_t*)0x7fff001fedec = t758;
    *(uint8_t*)0x7fff001fedeb = t759;
    *(uint8_t*)0x7fff001fedea = t760;
    *(uint8_t*)0x7fff001fede9 = t761;
    *(uint64_t*)0x7fff001fede8 = v10875;

    // 0x141bfce5a: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10822;

    // 0x141bfce61: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t762;
    *(uint8_t*)0x7fff001fed86 = t763;
    *(uint8_t*)0x7fff001fed85 = t764;
    *(uint8_t*)0x7fff001fed84 = t765;
    *(uint8_t*)0x7fff001fed83 = t766;
    *(uint8_t*)0x7fff001fed82 = t767;
    *(uint8_t*)0x7fff001fed81 = t768;
    *(uint64_t*)0x7fff001fed80 = v10970;

    // 0x141bfce79: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xe5;
    *(uint8_t*)0x7fff001fedde = 0xc8;
    *(uint8_t*)0x7fff001feddd = 0x25;
    *(uint8_t*)0x7fff001feddc = 0x32;
    *(uint8_t*)0x7fff001feddb = 0x4f;
    *(uint8_t*)0x7fff001fedda = 0x41;
    *(uint8_t*)0x7fff001fedd9 = 0xbf;
    *(uint64_t*)0x7fff001fedd8 = v10991;

    // 0x141bfceb9: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0xbf;
    *(uint8_t*)0x7fff001fed96 = 0x24;
    *(uint8_t*)0x7fff001fed95 = 0x23;
    *(uint8_t*)0x7fff001fed94 = 0x26;
    *(uint8_t*)0x7fff001fed93 = 0x1f;
    *(uint8_t*)0x7fff001fed92 = 0xda;
    *(uint8_t*)0x7fff001fed91 = 0xe0;
    *(uint64_t*)0x7fff001fed90 = v9414;

    // 0x141bfcf18: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11223;

    // 0x141bfcf3d: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t769;
    *(uint8_t*)0x7fff001fee26 = t770;
    *(uint8_t*)0x7fff001fee25 = t771;
    *(uint8_t*)0x7fff001fee24 = t772;
    *(uint8_t*)0x7fff001fee23 = t773;
    *(uint8_t*)0x7fff001fee22 = t774;
    *(uint8_t*)0x7fff001fee21 = t775;
    *(uint64_t*)0x7fff001fee20 = v11303;

    // 0x141bfcf4e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0xe9;
    *(uint8_t*)0x7fff001fedd6 = 0xa8;
    *(uint8_t*)0x7fff001fedd5 = 0xc6;
    *(uint8_t*)0x7fff001fedd4 = 0xcf;
    *(uint8_t*)0x7fff001fedd3 = 0x33;
    *(uint8_t*)0x7fff001fedd2 = 0xb6;
    *(uint8_t*)0x7fff001fedd1 = 0x61;
    *(uint64_t*)0x7fff001fedd0 = v11323;

    // 0x141bfcfaa: mov r14d, esi
    *(bytes<0>*)<sym> = t776;

    // 0x141bfcfad: and r14d, r12d
    *(bytes<0>*)<sym> = t777;

    // 0x141bfcfb0: mov eax, esi
    *(bytes<0>*)<sym> = t776;

    // 0x141bfcfb2: and eax, 0x71f317
    *(bytes<0>*)<sym> = t778;

    // 0x141bfcfb7: add eax, eax
    *(bytes<0>*)<sym> = t779;

    // 0x141bfcfb9: add r13d, 0xfff1f317
    *(bytes<0>*)<sym> = t780;

    // 0x141bfcfc0: and r13d, r12d
    *(bytes<0>*)<sym> = t781;

    // 0x141bfcfc3: neg eax
    *(bytes<0>*)<sym> = t782;

    // 0x141bfcfc5: lea edi, [rsi + rax]
    *(bytes<0>*)<sym> = t783;

    // 0x141bfcfc8: add edi, 0xfff1f317
    *(bytes<0>*)<sym> = t784;

    // 0x141bfcfce: and edi, r12d
    *(bytes<0>*)<sym> = t785;

    // 0x141bfcfd8: mov r15d, ebx
    *(bytes<0>*)<sym> = t786;

    // 0x141bfcfdb: and r15d, r12d
    *(bytes<0>*)<sym> = t787;

    // 0x141bfcfe8: and ecx, 0x8a97
    *(bytes<0>*)<sym> = t788;

    // 0x141bfcff1: cmp edi, r13d
    *(bytes<0>*)<sym> = t789;

    // 0x141bfcff8: cmp r13d, r14d
    *(bytes<0>*)<sym> = t790;

    // 0x141bfcffb: adc ebx, 0xff80454b
    *(bytes<0>*)<sym> = t791;

    // 0x141bfd004: sub r14d, ecx
    *(bytes<0>*)<sym> = t792;

    // 0x141bfd007: sub r14d, r8d
    *(bytes<0>*)<sym> = t793;

    // 0x141bfd014: and r13d, r12d
    *(bytes<0>*)<sym> = t794;

    // 0x141bfd022: and eax, 0x14f1
    *(bytes<0>*)<sym> = t795;

    // 0x141bfd027: and ebx, r12d
    *(bytes<0>*)<sym> = t796;

    // 0x141bfd02c: cmp r13d, ebx
    *(bytes<0>*)<sym> = t797;

    // 0x141bfd036: add ecx, r8d
    *(bytes<0>*)<sym> = t798;

    // 0x141bfd03d: and r13d, r8d
    *(bytes<0>*)<sym> = t799;

    // 0x141bfd040: or r13d, esi
    *(bytes<0>*)<sym> = t800;

    // 0x141bfd043: add r13d, eax
    *(bytes<0>*)<sym> = t801;

    // 0x141bfd046: cmp ebx, r15d
    *(bytes<0>*)<sym> = t802;

    // 0x141bfd063: mov qword ptr [rax + rcx], rsi
    *(uint8_t*)0x7fff001ff00f = t803;
    *(uint8_t*)0x7fff001ff00e = t804;
    *(uint8_t*)0x7fff001ff00d = t805;
    *(uint8_t*)0x7fff001ff00c = t806;
    *(uint8_t*)0x7fff001ff00b = t807;
    *(uint8_t*)0x7fff001ff00a = t808;
    *(uint8_t*)0x7fff001ff009 = t809;
    *(uint64_t*)0x7fff001ff008 = v11729;

    // 0x141bfd067: sub r14d, r13d
    *(bytes<0>*)<sym> = t810;

    // 0x141bfd06a: add r14d, 0xffff8a78
    *(bytes<0>*)<sym> = t811;

    // 0x141bfd153: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11997;

    // 0x141bfd1e1: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd1ea: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141bfd211: test r10d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd22a: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141bfd234: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xff000001;

    // 0x141bfd256: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t812;
    *(uint8_t*)0x7fff001fee46 = t813;
    *(uint8_t*)0x7fff001fee45 = t814;
    *(uint8_t*)0x7fff001fee44 = t815;
    *(uint8_t*)0x7fff001fee43 = t816;
    *(uint8_t*)0x7fff001fee42 = t817;
    *(uint8_t*)0x7fff001fee41 = t818;
    *(uint64_t*)0x7fff001fee40 = v12328;

    // 0x141bfd25a: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t819;
    *(uint8_t*)0x7fff001fee4e = t820;
    *(uint8_t*)0x7fff001fee4d = t821;
    *(uint8_t*)0x7fff001fee4c = t822;
    *(uint8_t*)0x7fff001fee4b = t823;
    *(uint8_t*)0x7fff001fee4a = t824;
    *(uint8_t*)0x7fff001fee49 = t825;
    *(uint64_t*)0x7fff001fee48 = v11293;

    // 0x141bfd25f: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t826;
    *(uint8_t*)0x7fff001fee76 = t827;
    *(uint8_t*)0x7fff001fee75 = t828;
    *(uint8_t*)0x7fff001fee74 = t829;
    *(uint8_t*)0x7fff001fee73 = t830;
    *(uint8_t*)0x7fff001fee72 = t831;
    *(uint8_t*)0x7fff001fee71 = t832;
    *(uint64_t*)0x7fff001fee70 = v11887;

    // 0x141bfd264: mov qword ptr [r12 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t833;
    *(uint8_t*)0x7fff001fee8e = t834;
    *(uint8_t*)0x7fff001fee8d = t835;
    *(uint8_t*)0x7fff001fee8c = t836;
    *(uint8_t*)0x7fff001fee8b = t837;
    *(uint8_t*)0x7fff001fee8a = t838;
    *(uint8_t*)0x7fff001fee89 = t839;
    *(uint64_t*)0x7fff001fee88 = v12021;

    // 0x141bfd269: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v12124;

    // 0x141bfd2e3: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t840;
    *(uint8_t*)0x7fff001fef2e = t841;
    *(uint8_t*)0x7fff001fef2d = t842;
    *(uint8_t*)0x7fff001fef2c = t843;
    *(uint8_t*)0x7fff001fef2b = t844;
    *(uint8_t*)0x7fff001fef2a = t845;
    *(uint8_t*)0x7fff001fef29 = t846;
    *(uint64_t*)0x7fff001fef28 = v12517;

    // 0x141bfd307: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12548;

    // 0x141bfd353: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t847;
    *(uint8_t*)0x7fff001fef96 = t848;
    *(uint8_t*)0x7fff001fef95 = t849;
    *(uint8_t*)0x7fff001fef94 = t850;
    *(uint8_t*)0x7fff001fef93 = t851;
    *(uint8_t*)0x7fff001fef92 = t852;
    *(uint8_t*)0x7fff001fef91 = t853;
    *(uint64_t*)0x7fff001fef90 = v12639;

    // 0x141bfd3e0: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t854;
    *(uint8_t*)0x7fff001fef9e = t855;
    *(uint8_t*)0x7fff001fef9d = t856;
    *(uint8_t*)0x7fff001fef9c = t857;
    *(uint8_t*)0x7fff001fef9b = t858;
    *(uint8_t*)0x7fff001fef9a = t859;
    *(uint8_t*)0x7fff001fef99 = t860;
    *(uint64_t*)0x7fff001fef98 = v12775;

    // 0x141bfd452: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t861;
    *(uint8_t*)0x7fff001fefb6 = t862;
    *(uint8_t*)0x7fff001fefb5 = t863;
    *(uint8_t*)0x7fff001fefb4 = t864;
    *(uint8_t*)0x7fff001fefb3 = t865;
    *(uint8_t*)0x7fff001fefb2 = t866;
    *(uint8_t*)0x7fff001fefb1 = t867;
    *(uint64_t*)0x7fff001fefb0 = v12932;

    // 0x141bfd483: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x2f;
    *(uint8_t*)0x7fff001fefde = 0xda;
    *(uint8_t*)0x7fff001fefdd = 0x1;
    *(uint8_t*)0x7fff001fefdc = 0xeb;
    *(uint8_t*)0x7fff001fefdb = 0x7e;
    *(uint8_t*)0x7fff001fefda = 0xcd;
    *(uint8_t*)0x7fff001fefd9 = 0x49;
    *(uint64_t*)0x7fff001fefd8 = v12977;

    // 0x141bfd49c: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0xbf;
    *(uint8_t*)0x7fff001fefe6 = 0x24;
    *(uint8_t*)0x7fff001fefe5 = 0x23;
    *(uint8_t*)0x7fff001fefe4 = 0x26;
    *(uint8_t*)0x7fff001fefe3 = 0x1f;
    *(uint8_t*)0x7fff001fefe2 = 0xda;
    *(uint8_t*)0x7fff001fefe1 = 0xe0;
    *(uint64_t*)0x7fff001fefe0 = v13006;

    // 0x140477998: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0x79;
    *(uint64_t*)0x7fff001fee38 = 0x14047799d;

    // 0x1404779a5: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0x79;
    *(uint64_t*)0x7fff001feff8 = 0x1404779a9;

    // 0xf4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
