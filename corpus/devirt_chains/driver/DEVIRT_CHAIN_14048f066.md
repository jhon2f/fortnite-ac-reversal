# Devirtualized pseudocode — chain driver_14048f066

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14048f066` |
| seed | `0xc30109e4de35e087` |
| insns_emulated | `4000` |
| expected_insns | `1909` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x9e1c8044a2dd87fd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1813 |
| raw mem_writes | 5826 |
| stmts after lifting | 3743 |
| constant-only writes before fold | 1885 |
| constant-only writes after fold  | 1885 |
| byte-stores coalesced | 188 |
| stmts killed by DCE | 1323 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x75e61782cb277400
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fef88
   rip = 0x9e1c8044a2dd87ff
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2864)
    t2 = zext<?>(v2876)
    t3 = (v2926 * v2877)
    t4 = (v2969 + v2934)
    t5 = (v3599 * v3482)
    t6 = (v3534 + v3627)
    t7 = (v3779 * v2877)
    t8 = (v3791 + v3787)
    t9 = (v3819 + v3811)
   t10 = (v4536 * v4544)
   t11 = (v4562 + v4546)
   t12 = (v4592 + v4584)
   t13 = (v4776 * v4544)
   t14 = (v4784 + v4792)
   t15 = (v4816 + v4808)
   t16 = (v4838 - v4862)
   t17 = (v4878 + v4870)
   t18 = (v4939 * v4544)
   t19 = (v4947 + v4955)
   t20 = (v4998 + v4990)
   t21 = (v5277 ^ v5273)
   t22 = (v5279 * v5273)
   t23 = (v5290 >> 0x3c)
   t24 = (v5299 >> 0x20)
   t25 = (v5301 >> (zext<64>(extract<7:0>(v5292)) & 0x3f))
   t26 = (v5308 ^ v5286)
   t27 = (v5315 * v5273)
   t28 = (v5328 ^ v5326)
   t29 = (v5330 * v5326)
   t30 = (v5341 >> 0x3c)
   t31 = (v5350 >> 0x20)
   t32 = (v5352 >> (zext<64>(extract<7:0>(v5343)) & 0x3f))
   t33 = (v5359 ^ v5337)
   t34 = (v5366 * v5326)
   t35 = (v5373 ^ v5322)
   t36 = (v5384 ^ v5377)
   t37 = (v5395 ^ v5393)
   t38 = (v5397 * v5393)
   t39 = (v5408 >> 0x3c)
   t40 = (v5417 >> 0x20)
   t41 = (v5419 >> (zext<64>(extract<7:0>(v5410)) & 0x3f))
   t42 = (v5426 ^ v5404)
   t43 = (v5433 * v5393)
   t44 = (v5440 ^ v5322)
   t45 = (v5451 ^ v5444)
   t46 = (v5453 | v5386)
   t47 = concat(extract<63:8>(v5444), ((v5499 == 1) ? 0x1 : 0x0))
   t48 = (v5505 ^ v5503)
   t49 = (v5507 * v5503)
   t50 = (v5518 >> 0x3c)
   t51 = (v5527 >> 0x20)
   t52 = (v5529 >> (zext<64>(extract<7:0>(v5520)) & 0x3f))
   t53 = (v5536 ^ v5514)
   t54 = (v5543 * v5503)
   t55 = (v5550 ^ v5322)
   t56 = concat(0x0, ((v5576 == 1) ? 0x1 : 0x0))
   t57 = (v5606 ^ v5604)
   t58 = (v5608 * v5604)
   t59 = (v5619 >> 0x3c)
   t60 = (v5628 >> 0x20)
   t61 = (v5630 >> (zext<64>(extract<7:0>(v5621)) & 0x3f))
   t62 = (v5637 ^ v5615)
   t63 = (v5644 * v5604)
   t64 = (v5651 ^ v5322)
   t65 = (v5678 + v5670)
   t66 = (v5690 ^ v5688)
   t67 = (v5692 * v5688)
   t68 = (v5703 >> 0x3c)
   t69 = (v5712 >> 0x20)
   t70 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t71 = (v5721 ^ v5699)
   t72 = (v5737 ^ v5735)
   t73 = (v5739 * v5735)
   t74 = (v5750 >> 0x3c)
   t75 = (v5759 >> 0x20)
   t76 = (v5761 >> (zext<64>(extract<7:0>(v5752)) & 0x3f))
   t77 = (v5728 * v5688)
   t78 = (v5768 ^ v5746)
   t79 = (v5779 * v5735)
   t80 = (v5786 ^ v5775)
   t81 = (v5799 ^ v5797)
   t82 = (v5801 * v5797)
   t83 = (v5812 >> 0x3c)
   t84 = (v5821 >> 0x20)
   t85 = (v5823 >> (zext<64>(extract<7:0>(v5814)) & 0x3f))
   t86 = (v5837 ^ v5790)
   t87 = (v5830 ^ v5808)
   t88 = (v5846 * v5797)
   t89 = (v5853 ^ v5775)
   t90 = (v5864 ^ v5857)
   t91 = (v5866 | v5839)
   t92 = (v5275 ^ v5893)
   t93 = (v5895 * v5893)
   t94 = (v5906 >> 0x3c)
   t95 = (v5915 >> 0x20)
   t96 = (v5917 >> (zext<64>(extract<7:0>(v5908)) & 0x3f))
   t97 = (v5924 ^ v5902)
   t98 = (v5931 * v5893)
   t99 = (v5938 ^ v5775)
  t100 = (v5953 ^ v5942)
  t101 = concat(0x0, ((v5967 == 1) ? 0x1 : 0x0))
  t102 = (v5962 | v5880)
  t103 = concat(0x0, ((v5987 == 0) ? 0x1 : 0x0))
  t104 = (v6620 * v6622)
  t105 = (v6654 * v6652)
  t106 = (v6656 + v6624)
  t107 = (v6648 * v6618)
  t108 = (v6672 * v6622)
  t109 = (v6622 * v6652)
  t110 = (v6668 + v6674)
  t111 = (v6682 + v4838)
  t112 = (v6727 + v6674)
  t113 = (v6752 + v6736)
  t114 = (v6744 + v6736)
  t115 = (v6856 - v6858)
  t116 = (v6910 + v6858)
  t117 = (v6935 - v6937)
  t118 = (v6947 + v6937)
  t119 = (v7015 * v3428)
  t120 = zext<?>(v7031)
  t121 = zext<?>(v7039)
  t122 = zext<?>(v7044)
  t123 = zext<?>(v7062)
  t124 = zext<?>(v7070)
  t125 = (v7094 >> 0x1a)
  t126 = zext<?>(v7103)
  t127 = zext<?>(v7106)
  t128 = concat(0x0, (((~(v7123) & ~(v7127)) == 1) ? 0x1 : 0x0))
  t129 = concat(0x0, (((~(v7140) & ~(v7144)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v7165)
  t131 = zext<?>(v7176)
  t132 = zext<?>(v7184)
  t133 = zext<?>(v7193)
  t134 = zext<?>(v7202)
  t135 = (v7194 << 0x1a)
  t136 = (v7071 | v7210)
  t137 = (v7233 >> 0x34)
  t138 = zext<?>(v7246)
  t139 = concat(0x0, (((~(v7263) & ~(v7267)) == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v7271)
  t141 = concat(0x0, ((v7292 == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v7296)
  t143 = zext<?>(v7304)
  t144 = concat(0x0, (((~(v7321) & ~(v7325)) == 1) ? 0x1 : 0x0))
  t145 = zext<?>(v7394)
  t146 = zext<?>(v7403)
  t147 = concat(0x0, ((v7424 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v7428)
  t149 = zext<?>(v7436)
  t150 = zext<?>(v7444)
  t151 = zext<?>(v7455)
  t152 = zext<?>(v7464)
  t153 = zext<?>(v7473)
  t154 = (v7484 & v7217)
  t155 = (v7482 << 0x34)
  t156 = (v7486 | v7493)
  t157 = (v7507 - v7500)
  t158 = (v7519 + v7500)
  t159 = -(v7542)
  t160 = (v7554 + v7542)
  t161 = (v7587 * v3469)
  t162 = (v7612 * v7619)
  t163 = (v7627 * v7619)
  t164 = (v7701 + v3627)
  t165 = (v7748 + v7740)
  t166 = (v7791 * v3497)
  t167 = (v7814 - v7619)
  t168 = concat(0x0, ((v7837 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v7843)
  t170 = (v7844 | v3684)
  t171 = (v7858 * v7816)
  t172 = (v7871 - v7869)
  t173 = (v7869 + v7865)
  t174 = (v7873 - v7865)
  t175 = (v7816 - v7865)
  t176 = (v9998 ^ v9994)
  t177 = (v10000 * v9994)
  t178 = (v10011 >> 0x3c)
  t179 = (v10020 >> 0x20)
  t180 = (v10022 >> (zext<64>(extract<7:0>(v10013)) & 0x3f))
  t181 = (v10029 ^ v10007)
  t182 = (v10043 ^ v10047)
  t183 = (v10049 * v10047)
  t184 = (v10060 >> 0x3c)
  t185 = (v10069 >> 0x20)
  t186 = (v10071 >> (zext<64>(extract<7:0>(v10062)) & 0x3f))
  t187 = (v10036 * v9994)
  t188 = (v10078 ^ v10056)
  t189 = (v10089 * v10047)
  t190 = (v10096 ^ v10085)
  t191 = (v10107 ^ v10109)
  t192 = (v10111 * v10109)
  t193 = (v10122 >> 0x3c)
  t194 = (v10131 >> 0x20)
  t195 = (v10133 >> (zext<64>(extract<7:0>(v10124)) & 0x3f))
  t196 = (v10147 ^ v10100)
  t197 = (v10140 ^ v10118)
  t198 = (v10156 * v10109)
  t199 = (v10163 ^ v10085)
  t200 = (v10174 ^ v10167)
  t201 = (v10176 | v10149)
  t202 = concat(extract<63:8>(v10223), ((v10228 == 1) ? 0x1 : 0x0))
  t203 = concat(extract<63:8>(v10223), (((v10228 == 1) ? 0x1 : 0x0) & 0x1))
  t204 = (v10239 ^ v10241)
  t205 = (v10243 * v10241)
  t206 = (v10254 >> 0x3c)
  t207 = (v10263 >> 0x20)
  t208 = (v10265 >> (zext<64>(extract<7:0>(v10256)) & 0x3f))
  t209 = (v10272 ^ v10250)
  t210 = (v10279 * v10241)
  t211 = (v10286 ^ v10085)
  t212 = concat(0x0, ((v10312 == 1) ? 0x1 : 0x0))
  t213 = (v10318 ^ v10320)
  t214 = (v10322 * v10320)
  t215 = (v10333 >> 0x3c)
  t216 = (v10342 >> 0x20)
  t217 = (v10344 >> (zext<64>(extract<7:0>(v10335)) & 0x3f))
  t218 = zext<?>(v10359)
  t219 = zext<?>(v10362)
  t220 = (v10351 ^ v10329)
  t221 = (v10383 * v10320)
  t222 = (v10390 ^ v10085)
  t223 = (v10412 - v9986)
  t224 = (v10414 - v10219)
  t225 = (v10430 ^ v10432)
  t226 = (v10434 * v10432)
  t227 = (v10445 >> 0x3c)
  t228 = (v10454 >> 0x20)
  t229 = (v10456 >> (zext<64>(extract<7:0>(v10447)) & 0x3f))
  t230 = (v10470 + v10422)
  t231 = (v10463 ^ v10441)
  t232 = (v10480 * v10432)
  t233 = (v10491 ^ v10493)
  t234 = (v10495 * v10493)
  t235 = (v10506 >> 0x3c)
  t236 = (v10515 >> 0x20)
  t237 = (v10517 >> (zext<64>(extract<7:0>(v10508)) & 0x3f))
  t238 = (v10524 ^ v10502)
  t239 = (v10531 * v10493)
  t240 = (v10487 ^ v10538)
  t241 = (v10549 ^ v10542)
  t242 = (v10558 ^ v10560)
  t243 = (v10562 * v10560)
  t244 = (v10573 >> 0x3c)
  t245 = (v10582 >> 0x20)
  t246 = (v10584 >> (zext<64>(extract<7:0>(v10575)) & 0x3f))
  t247 = (v10591 ^ v10569)
  t248 = (v10598 * v10560)
  t249 = (v10605 ^ v10538)
  t250 = (v10616 ^ v10609)
  t251 = (v10472 * v10370)
  t252 = (v10219 + v10625)
  t253 = (v10640 + v9986)
  t254 = (v10650 - v10642)
  t255 = (v10618 | v10551)
  t256 = concat(extract<63:8>(v10551), ((v10682 == 1) ? 0x1 : 0x0))
  t257 = (v10686 ^ v10690)
  t258 = (v10692 * v10690)
  t259 = (v10703 >> 0x3c)
  t260 = (v10712 >> 0x20)
  t261 = (v10714 >> (zext<64>(extract<7:0>(v10705)) & 0x3f))
  t262 = concat(extract<63:8>(v10551), (((v10682 == 1) ? 0x1 : 0x0) & 0x1))
  t263 = (v10721 ^ v10699)
  t264 = (v10735 * v10690)
  t265 = (v10742 ^ v10538)
  t266 = concat(0x0, ((v10768 == 1) ? 0x1 : 0x0))
  t267 = (v10688 ^ v10772)
  t268 = (v10774 * v10772)
  t269 = (v10785 >> 0x3c)
  t270 = (v10794 >> 0x20)
  t271 = (v10796 >> (zext<64>(extract<7:0>(v10787)) & 0x3f))
  t272 = zext<?>(v10811)
  t273 = zext<?>(v10814)
  t274 = (v10803 ^ v10781)
  t275 = (v10822 * v10772)
  t276 = (v10829 ^ v10538)
  t277 = (v10833 - v9986)
  t278 = (v10840 - v10219)
  t279 = (v10848 - v10625)
  t280 = (v10856 - v10673)
  t281 = (v10872 + v10864)
  t282 = (v10642 + v8258)
  t283 = (v10882 + v10673)
  t284 = (v10898 + v10890)
  t285 = (v10874 * v10815)
  t286 = (v10900 + v10908)
  t287 = (v10964 - v10957)
  t288 = (v10999 - v10991)
  t289 = (v10966 - v11024)
  t290 = (v11093 ^ v8465)
  t291 = (v11101 - v10991)
  t292 = (v11108 - v11009)
  t293 = (v11032 - v11126)
  t294 = (v11130 * v11138)
  t295 = (v11061 - v11009)
  t296 = (v11144 - v11126)
  t297 = (v11152 - v11140)
  t298 = (v11168 + v11160)
  t299 = (v11009 + v10991)
  t300 = (v11178 + v11126)
  t301 = (v11186 + v11140)
  t302 = (v10912 | v10660)
  t303 = (v11170 * v11202)
  t304 = (v11194 + v11209)
  t305 = (v11230 - v11232)
  t306 = (v11234 + v11223)
  t307 = (v11250 - v11232)
  t308 = (v11260 | v11138)
  t309 = (v11262 | v10984)
  t310 = (v11252 * v11276)
  t311 = (v11283 + v11232)
  t312 = (v11242 - v11283)
  t313 = (v11297 + v11289)
  t314 = (v11299 * v11202)
  t315 = (v11307 + v11287)
  t316 = (v11330 * v11332)
  t317 = (v11334 * v11202)
  t318 = (v11338 + v11332)
  t319 = (v11622 - v11596)
  t320 = (v11624 * v11276)
  t321 = (v11596 + v11632)
  t322 = (v11636 - v11632)
  t323 = (v11660 + v11652)
  t324 = (v11662 * v11342)
  t325 = (v11672 + v11644)
  t326 = (v11695 - v11686)
  t327 = (v11705 + v11697)
  t328 = (v11728 - v11724)
  t329 = (v11744 + v11736)
  t330 = (v11707 - v11724)
  t331 = (v11724 + v11686)
  t332 = (v11754 - v11772)
  t333 = (v11762 + v11772)
  t334 = (v11792 + v11784)
  t335 = (v11802 | v10363)
  t336 = (v11776 * v11804)
  t337 = (v11794 + v11811)
  t338 = (v11823 * v11825)
  t339 = (v11827 * v11670)
  t340 = (v11831 + v11825)
  t341 = (v11858 - v11860)
  t342 = (v11862 * v11276)
  t343 = (v11874 * v11856)
  t344 = (v11876 - v11860)
  t345 = (v11880 - v11870)
  t346 = (v11888 * v11835)
  t347 = (v11896 + v11870)
  t348 = (v11900 + v11860)
  t349 = zext<?>(v11925)
  t350 = (v11932 - v11926)
  t351 = concat(extract<63:8>(v11856), 0x0)
  t352 = concat(extract<63:8>(v11908), 0x1)
  t353 = concat(extract<63:8>(v11908), 0x0)
  t354 = (v12072 | v11804)
  t355 = (v12079 * v11934)
  t356 = (v12086 + v11926)
  t357 = (v12109 * v12111)
  t358 = (v12113 * v12117)
  t359 = (v12119 + v12111)
  t360 = (v12153 ^ v8465)
  t361 = (v12168 - v12170)
  t362 = (v12161 - v12198)
  t363 = (v12172 - v12218)
  t364 = (v12269 - v12198)
  t365 = (v12271 - v12214)
  t366 = (v12226 - v12287)
  t367 = (v12291 * v12299)
  t368 = (v12261 - v12214)
  t369 = (v12305 - v12287)
  t370 = (v12313 - v12301)
  t371 = (v12331 + v12323)
  t372 = (v12333 * v12117)
  t373 = (v12214 + v12198)
  t374 = (v12345 + v12321)
  t375 = (v12353 + v12301)
  t376 = (v12361 + v12341)
  t377 = (v12390 - v12388)
  t378 = (v12400 + v12392)
  t379 = (v12402 * v12299)
  t380 = (v12422 + v12430)
  t381 = (v12521 * v12299)
  t382 = (v12511 - v12529)
  t383 = (v12541 + v12533)
  t384 = (v12533 - v12551)
  t385 = (v12563 + v12555)
  t386 = (v12565 * v10815)
  t387 = (v12593 + v12529)
  t388 = (v12601 + v12551)
  t389 = (v12609 + v12573)
  t390 = (v12625 + v12617)
  t391 = (v12627 + v11958)
  t392 = (v12865 * v12863)
  t393 = (v12871 >> 0x20)
  t394 = (v12880 >> 0x3c)
  t395 = (v12873 >> (zext<64>(extract<7:0>(v12882)) & 0x3f))
  t396 = (v12889 ^ v12867)
  t397 = (v12896 * v12863)
  t398 = (v12903 ^ v12861)
  t399 = (v12923 * v12907)
  t400 = (v12929 ^ v12861)
  t401 = (v12931 ^ v12925)
  t402 = zext<?>(v12945)
  t403 = zext<?>(v12950)
  t404 = (v12958 * v12907)
  t405 = (v12964 - v12960)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<31:0>(v2057)
  t491 = (v2864 >> 0x1f)
  t492 = extract<63:56>(v2877)
  t493 = extract<55:48>(v2877)
  t494 = extract<47:40>(v2877)
  t495 = extract<39:32>(v2877)
  t496 = extract<31:24>(v2876)
  t497 = extract<23:16>(v2876)
  t498 = extract<15:8>(v2876)
  t499 = extract<63:56>(v3389)
  t500 = extract<55:48>(v3389)
  t501 = extract<47:40>(v3389)
  t502 = extract<39:32>(v3389)
  t503 = extract<31:24>(v3389)
  t504 = extract<23:16>(v3389)
  t505 = extract<15:8>(v3389)
  t506 = extract<63:56>(v3402)
  t507 = extract<55:48>(v3402)
  t508 = extract<47:40>(v3402)
  t509 = extract<39:32>(v3402)
  t510 = extract<31:24>(v3402)
  t511 = extract<23:16>(v3402)
  t512 = extract<15:8>(v3402)
  t513 = extract<63:56>(v3415)
  t514 = extract<55:48>(v3415)
  t515 = extract<47:40>(v3415)
  t516 = extract<39:32>(v3415)
  t517 = extract<31:24>(v3415)
  t518 = extract<23:16>(v3415)
  t519 = extract<15:8>(v3415)
  t520 = extract<63:56>(v3428)
  t521 = extract<55:48>(v3428)
  t522 = extract<47:40>(v3428)
  t523 = extract<39:32>(v3428)
  t524 = extract<31:24>(v3428)
  t525 = extract<23:16>(v3428)
  t526 = extract<15:8>(v3428)
  t527 = extract<63:56>(v3454)
  t528 = extract<55:48>(v3454)
  t529 = extract<47:40>(v3454)
  t530 = extract<39:32>(v3454)
  t531 = extract<31:24>(v3454)
  t532 = extract<23:16>(v3454)
  t533 = extract<15:8>(v3454)
  t534 = extract<63:56>(v3469)
  t535 = extract<55:48>(v3469)
  t536 = extract<47:40>(v3469)
  t537 = extract<39:32>(v3469)
  t538 = extract<31:24>(v3469)
  t539 = extract<23:16>(v3469)
  t540 = extract<15:8>(v3469)
  t541 = extract<63:56>(v3484)
  t542 = extract<55:48>(v3484)
  t543 = extract<47:40>(v3484)
  t544 = extract<39:32>(v3484)
  t545 = extract<31:24>(v3484)
  t546 = extract<23:16>(v3484)
  t547 = extract<15:8>(v3484)
  t548 = extract<63:56>(v3497)
  t549 = extract<55:48>(v3497)
  t550 = extract<47:40>(v3497)
  t551 = extract<39:32>(v3497)
  t552 = extract<31:24>(v3497)
  t553 = extract<23:16>(v3497)
  t554 = extract<15:8>(v3497)
  t555 = extract<63:56>(v3510)
  t556 = extract<55:48>(v3510)
  t557 = extract<47:40>(v3510)
  t558 = extract<39:32>(v3510)
  t559 = extract<31:24>(v3510)
  t560 = extract<23:16>(v3510)
  t561 = extract<15:8>(v3510)
  t562 = extract<63:56>(v3482)
  t563 = extract<55:48>(v3482)
  t564 = extract<47:40>(v3482)
  t565 = extract<39:32>(v3482)
  t566 = extract<31:24>(v3482)
  t567 = extract<23:16>(v3482)
  t568 = extract<15:8>(v3482)
  t569 = extract<63:56>(v3627)
  t570 = extract<55:48>(v3627)
  t571 = extract<47:40>(v3627)
  t572 = extract<39:32>(v3627)
  t573 = extract<31:24>(v3627)
  t574 = extract<23:16>(v3627)
  t575 = extract<15:8>(v3627)
  t576 = extract<63:56>(v3646)
  t577 = extract<55:48>(v3646)
  t578 = extract<47:40>(v3646)
  t579 = extract<39:32>(v3646)
  t580 = extract<31:24>(v3646)
  t581 = extract<23:16>(v3646)
  t582 = extract<15:8>(v3646)
  t583 = extract<63:56>(v4674)
  t584 = extract<55:48>(v4674)
  t585 = extract<47:40>(v4674)
  t586 = extract<39:32>(v4674)
  t587 = extract<31:24>(v4674)
  t588 = extract<23:16>(v4674)
  t589 = extract<15:8>(v4674)
  t590 = extract<63:56>(v4838)
  t591 = extract<55:48>(v4838)
  t592 = extract<47:40>(v4838)
  t593 = extract<39:32>(v4838)
  t594 = extract<31:24>(v4838)
  t595 = extract<23:16>(v4838)
  t596 = extract<15:8>(v4838)
  t597 = (v5561 - v5568)
  t598 = extract<63:56>(v5873)
  t599 = extract<55:48>(v5873)
  t600 = extract<47:40>(v5873)
  t601 = extract<39:32>(v5873)
  t602 = extract<31:24>(v5873)
  t603 = extract<23:16>(v5873)
  t604 = extract<15:8>(v5873)
  t605 = extract<63:56>(v6826)
  t606 = extract<55:48>(v6826)
  t607 = extract<47:40>(v6826)
  t608 = extract<39:32>(v6826)
  t609 = extract<31:24>(v6826)
  t610 = extract<23:16>(v6826)
  t611 = extract<15:8>(v6826)
  t612 = extract<63:56>(v6914)
  t613 = extract<55:48>(v6914)
  t614 = extract<47:40>(v6914)
  t615 = extract<39:32>(v6914)
  t616 = extract<31:24>(v6914)
  t617 = extract<23:16>(v6914)
  t618 = extract<15:8>(v6914)
  t619 = (0x127eb998 | extract<31:0>(v6933))
  t620 = extract<31:0>((v6723 + v6933))
  t621 = (v7039 - v7031)
  t622 = (v7039 & 0x3ffffff)
  t623 = (v7044 & 0x3ffffff)
  t624 = extract<31:0>((v7078 + v7096))
  t625 = (0xb5339f84 | extract<31:0>(v7096))
  t626 = (0x27eb998 - v7062)
  t627 = (v7070 - v7062)
  t628 = (v7103 + extract<31:0>(v7129))
  t629 = (v7165 & 0x3ffffff)
  t630 = (v7165 - v7106)
  t631 = (v7184 - extract<31:0>(v7146))
  t632 = (0x3ffffff & v7193)
  t633 = (0x92d | extract<31:0>(v7235))
  t634 = (0x1339f84 - v7176)
  t635 = (extract<31:0>(v7096) + extract<31:0>(v7129))
  t636 = (v7271 & 0x3ffffff)
  t637 = (extract<31:0>(v7294) & extract<31:0>(v7129))
  t638 = (v7296 | extract<31:0>(v7269))
  t639 = (v7202 - v7176)
  t640 = extract<63:56>(v7342)
  t641 = extract<55:48>(v7342)
  t642 = extract<47:40>(v7342)
  t643 = extract<39:32>(v7342)
  t644 = extract<31:24>(v7342)
  t645 = extract<23:16>(v7342)
  t646 = extract<15:8>(v7342)
  t647 = extract<63:56>(v7355)
  t648 = extract<55:48>(v7355)
  t649 = extract<47:40>(v7355)
  t650 = extract<39:32>(v7355)
  t651 = extract<31:24>(v7355)
  t652 = extract<23:16>(v7355)
  t653 = extract<15:8>(v7355)
  t654 = extract<63:56>(v6951)
  t655 = extract<55:48>(v6951)
  t656 = extract<47:40>(v6951)
  t657 = extract<39:32>(v6951)
  t658 = extract<31:24>(v6951)
  t659 = extract<23:16>(v6951)
  t660 = extract<15:8>(v6951)
  t661 = extract<63:56>(v7023)
  t662 = extract<55:48>(v7023)
  t663 = extract<47:40>(v7023)
  t664 = extract<39:32>(v7023)
  t665 = extract<31:24>(v7023)
  t666 = extract<23:16>(v7023)
  t667 = extract<15:8>(v7023)
  t668 = (v7106 + extract<31:0>(v7146))
  t669 = -(v7394)
  t670 = (v7403 & 0x3ffffff)
  t671 = (extract<31:0>(v7426) & extract<31:0>(v7146))
  t672 = (v7428 | extract<31:0>(v7379))
  t673 = (v7436 + v7246)
  t674 = (0x92d + extract<31:0>(v7235))
  t675 = (v7455 + v7304)
  t676 = (v7464 - v7444)
  t677 = extract<63:56>(v7523)
  t678 = extract<55:48>(v7523)
  t679 = extract<47:40>(v7523)
  t680 = extract<39:32>(v7523)
  t681 = extract<31:24>(v7523)
  t682 = extract<23:16>(v7523)
  t683 = extract<15:8>(v7523)
  t684 = extract<63:56>(v7558)
  t685 = extract<55:48>(v7558)
  t686 = extract<47:40>(v7558)
  t687 = extract<39:32>(v7558)
  t688 = extract<31:24>(v7558)
  t689 = extract<23:16>(v7558)
  t690 = extract<15:8>(v7558)
  t691 = extract<63:56>(v7595)
  t692 = extract<55:48>(v7595)
  t693 = extract<47:40>(v7595)
  t694 = extract<39:32>(v7595)
  t695 = extract<31:24>(v7595)
  t696 = extract<23:16>(v7595)
  t697 = extract<15:8>(v7595)
  t698 = extract<63:56>(v7764)
  t699 = extract<55:48>(v7764)
  t700 = extract<47:40>(v7764)
  t701 = extract<39:32>(v7764)
  t702 = extract<31:24>(v7764)
  t703 = extract<23:16>(v7764)
  t704 = extract<15:8>(v7764)
  t705 = extract<63:56>(v7799)
  t706 = extract<55:48>(v7799)
  t707 = extract<47:40>(v7799)
  t708 = extract<39:32>(v7799)
  t709 = extract<31:24>(v7799)
  t710 = extract<23:16>(v7799)
  t711 = extract<15:8>(v7799)
  t712 = (extract<31:0>(v7841) & extract<31:0>(v7839))
  t713 = extract<63:56>(v7933)
  t714 = extract<55:48>(v7933)
  t715 = extract<47:40>(v7933)
  t716 = extract<39:32>(v7933)
  t717 = extract<31:24>(v7933)
  t718 = extract<23:16>(v7933)
  t719 = extract<15:8>(v7933)
  t720 = extract<63:56>(v8231)
  t721 = extract<55:48>(v8231)
  t722 = extract<47:40>(v8231)
  t723 = extract<39:32>(v8231)
  t724 = extract<31:24>(v8231)
  t725 = extract<23:16>(v8231)
  t726 = extract<15:8>(v8231)
  t727 = extract<63:56>(v8271)
  t728 = extract<55:48>(v8271)
  t729 = extract<47:40>(v8271)
  t730 = extract<39:32>(v8271)
  t731 = extract<31:24>(v8271)
  t732 = extract<23:16>(v8271)
  t733 = extract<15:8>(v8271)
  t734 = extract<63:56>(v8284)
  t735 = extract<55:48>(v8284)
  t736 = extract<47:40>(v8284)
  t737 = extract<39:32>(v8284)
  t738 = extract<31:24>(v8284)
  t739 = extract<23:16>(v8284)
  t740 = extract<15:8>(v8284)
  t741 = extract<63:56>(v8375)
  t742 = extract<55:48>(v8375)
  t743 = extract<47:40>(v8375)
  t744 = extract<39:32>(v8375)
  t745 = extract<31:24>(v8375)
  t746 = extract<23:16>(v8375)
  t747 = extract<15:8>(v8375)
  t748 = extract<63:56>(v8411)
  t749 = extract<55:48>(v8411)
  t750 = extract<47:40>(v8411)
  t751 = extract<39:32>(v8411)
  t752 = extract<31:24>(v8411)
  t753 = extract<23:16>(v8411)
  t754 = extract<15:8>(v8411)
  t755 = extract<63:56>(v8426)
  t756 = extract<55:48>(v8426)
  t757 = extract<47:40>(v8426)
  t758 = extract<39:32>(v8426)
  t759 = extract<31:24>(v8426)
  t760 = extract<23:16>(v8426)
  t761 = extract<15:8>(v8426)
  t762 = extract<63:56>(v8439)
  t763 = extract<55:48>(v8439)
  t764 = extract<47:40>(v8439)
  t765 = extract<39:32>(v8439)
  t766 = extract<31:24>(v8439)
  t767 = extract<23:16>(v8439)
  t768 = extract<15:8>(v8439)
  t769 = extract<63:56>(v8452)
  t770 = extract<55:48>(v8452)
  t771 = extract<47:40>(v8452)
  t772 = extract<39:32>(v8452)
  t773 = extract<31:24>(v8452)
  t774 = extract<23:16>(v8452)
  t775 = extract<15:8>(v8452)
  t776 = extract<63:56>(v8465)
  t777 = extract<55:48>(v8465)
  t778 = extract<47:40>(v8465)
  t779 = extract<39:32>(v8465)
  t780 = extract<31:24>(v8465)
  t781 = extract<23:16>(v8465)
  t782 = extract<15:8>(v8465)
  t783 = extract<63:56>(v8478)
  t784 = extract<55:48>(v8478)
  t785 = extract<47:40>(v8478)
  t786 = extract<39:32>(v8478)
  t787 = extract<31:24>(v8478)
  t788 = extract<23:16>(v8478)
  t789 = extract<15:8>(v8478)
  t790 = extract<63:56>(v8491)
  t791 = extract<55:48>(v8491)
  t792 = extract<47:40>(v8491)
  t793 = extract<39:32>(v8491)
  t794 = extract<31:24>(v8491)
  t795 = extract<23:16>(v8491)
  t796 = extract<15:8>(v8491)
  t797 = extract<63:56>(v8504)
  t798 = extract<55:48>(v8504)
  t799 = extract<47:40>(v8504)
  t800 = extract<39:32>(v8504)
  t801 = extract<31:24>(v8504)
  t802 = extract<23:16>(v8504)
  t803 = extract<15:8>(v8504)
  t804 = extract<63:56>(v8517)
  t805 = extract<55:48>(v8517)
  t806 = extract<47:40>(v8517)
  t807 = extract<39:32>(v8517)
  t808 = extract<31:24>(v8517)
  t809 = extract<23:16>(v8517)
  t810 = extract<15:8>(v8517)
  t811 = extract<63:56>(v9905)
  t812 = extract<55:48>(v9905)
  t813 = extract<47:40>(v9905)
  t814 = extract<39:32>(v9905)
  t815 = extract<31:24>(v9905)
  t816 = extract<23:16>(v9905)
  t817 = extract<15:8>(v9905)
  t818 = (v10290 - v10297)
  t819 = (((v10228 == 1) ? 0x1 : 0x0) & 0x1)
  t820 = zext<?>(v10358)
  t821 = (extract<31:0>(v10316) & v10359)
  t822 = extract<63:56>(v10363)
  t823 = extract<55:48>(v10363)
  t824 = extract<47:40>(v10363)
  t825 = extract<39:32>(v10363)
  t826 = extract<31:24>(v10362)
  t827 = extract<23:16>(v10362)
  t828 = extract<15:8>(v10362)
  t829 = extract<63:56>(v10394)
  t830 = extract<55:48>(v10394)
  t831 = extract<47:40>(v10394)
  t832 = extract<39:32>(v10394)
  t833 = extract<31:24>(v10394)
  t834 = extract<23:16>(v10394)
  t835 = extract<15:8>(v10394)
  t836 = (v10746 - v10753)
  t837 = (((v10682 == 1) ? 0x1 : 0x0) & 0x1)
  t838 = zext<?>(v10810)
  t839 = (extract<31:0>(v10770) & v10811)
  t840 = extract<63:56>(v10815)
  t841 = extract<55:48>(v10815)
  t842 = extract<47:40>(v10815)
  t843 = extract<39:32>(v10815)
  t844 = extract<31:24>(v10814)
  t845 = extract<23:16>(v10814)
  t846 = extract<15:8>(v10814)
  t847 = extract<63:56>(v10925)
  t848 = extract<55:48>(v10925)
  t849 = extract<47:40>(v10925)
  t850 = extract<39:32>(v10925)
  t851 = extract<31:24>(v10925)
  t852 = extract<23:16>(v10925)
  t853 = extract<15:8>(v10925)
  t854 = extract<63:56>(v11311)
  t855 = extract<55:48>(v11311)
  t856 = extract<47:40>(v11311)
  t857 = extract<39:32>(v11311)
  t858 = extract<31:24>(v11311)
  t859 = extract<23:16>(v11311)
  t860 = extract<15:8>(v11311)
  t861 = extract<63:56>(v11344)
  t862 = extract<55:48>(v11344)
  t863 = extract<47:40>(v11344)
  t864 = extract<39:32>(v11344)
  t865 = extract<31:24>(v11344)
  t866 = extract<23:16>(v11344)
  t867 = extract<15:8>(v11344)
  t868 = extract<63:56>(v11670)
  t869 = extract<55:48>(v11670)
  t870 = extract<47:40>(v11670)
  t871 = extract<39:32>(v11670)
  t872 = extract<31:24>(v11670)
  t873 = extract<23:16>(v11670)
  t874 = extract<15:8>(v11670)
  t875 = extract<31:0>(v11693)
  t876 = extract<63:56>(v11958)
  t877 = extract<55:48>(v11958)
  t878 = extract<47:40>(v11958)
  t879 = extract<39:32>(v11958)
  t880 = extract<31:24>(v11958)
  t881 = extract<23:16>(v11958)
  t882 = extract<15:8>(v11958)
  t883 = extract<63:56>(v11213)
  t884 = extract<55:48>(v11213)
  t885 = extract<47:40>(v11213)
  t886 = extract<39:32>(v11213)
  t887 = extract<31:24>(v11213)
  t888 = extract<23:16>(v11213)
  t889 = extract<15:8>(v11213)
  t890 = extract<63:56>(v11984)
  t891 = extract<55:48>(v11984)
  t892 = extract<47:40>(v11984)
  t893 = extract<39:32>(v11984)
  t894 = extract<31:24>(v11984)
  t895 = extract<23:16>(v11984)
  t896 = extract<15:8>(v11984)
  t897 = extract<63:56>(v11997)
  t898 = extract<55:48>(v11997)
  t899 = extract<47:40>(v11997)
  t900 = extract<39:32>(v11997)
  t901 = extract<31:24>(v11997)
  t902 = extract<23:16>(v11997)
  t903 = extract<15:8>(v11997)
  t904 = extract<63:56>(v11676)
  t905 = extract<55:48>(v11676)
  t906 = extract<47:40>(v11676)
  t907 = extract<39:32>(v11676)
  t908 = extract<31:24>(v11676)
  t909 = extract<23:16>(v11676)
  t910 = extract<15:8>(v11676)
  t911 = extract<63:56>(v11815)
  t912 = extract<55:48>(v11815)
  t913 = extract<47:40>(v11815)
  t914 = extract<39:32>(v11815)
  t915 = extract<31:24>(v11815)
  t916 = extract<23:16>(v11815)
  t917 = extract<15:8>(v11815)
  t918 = extract<63:56>(v11848)
  t919 = extract<55:48>(v11848)
  t920 = extract<47:40>(v11848)
  t921 = extract<39:32>(v11848)
  t922 = extract<31:24>(v11848)
  t923 = extract<23:16>(v11848)
  t924 = extract<15:8>(v11848)
  t925 = extract<63:56>(v11908)
  t926 = extract<55:48>(v11908)
  t927 = extract<47:40>(v11908)
  t928 = extract<39:32>(v11908)
  t929 = extract<31:24>(v11908)
  t930 = extract<23:16>(v11908)
  t931 = extract<15:8>(v11908)
  t932 = extract<63:56>(v12090)
  t933 = extract<55:48>(v12090)
  t934 = extract<47:40>(v12090)
  t935 = extract<39:32>(v12090)
  t936 = extract<31:24>(v12090)
  t937 = extract<23:16>(v12090)
  t938 = extract<15:8>(v12090)
  t939 = extract<63:56>(v12123)
  t940 = extract<55:48>(v12123)
  t941 = extract<47:40>(v12123)
  t942 = extract<39:32>(v12123)
  t943 = extract<31:24>(v12123)
  t944 = extract<23:16>(v12123)
  t945 = extract<15:8>(v12123)
  t946 = extract<63:56>(v12369)
  t947 = extract<55:48>(v12369)
  t948 = extract<47:40>(v12369)
  t949 = extract<39:32>(v12369)
  t950 = extract<31:24>(v12369)
  t951 = extract<23:16>(v12369)
  t952 = extract<15:8>(v12369)
  t953 = extract<63:56>(v12434)
  t954 = extract<55:48>(v12434)
  t955 = extract<47:40>(v12434)
  t956 = extract<39:32>(v12434)
  t957 = extract<31:24>(v12434)
  t958 = extract<23:16>(v12434)
  t959 = extract<15:8>(v12434)
  t960 = extract<63:56>(v12707)
  t961 = extract<55:48>(v12707)
  t962 = extract<47:40>(v12707)
  t963 = extract<39:32>(v12707)
  t964 = extract<31:24>(v12707)
  t965 = extract<23:16>(v12707)
  t966 = extract<15:8>(v12707)
  t967 = extract<63:56>(v12683)
  t968 = extract<55:48>(v12683)
  t969 = extract<47:40>(v12683)
  t970 = extract<39:32>(v12683)
  t971 = extract<31:24>(v12683)
  t972 = extract<23:16>(v12683)
  t973 = extract<15:8>(v12683)
  t974 = extract<63:56>(v12705)
  t975 = extract<55:48>(v12705)
  t976 = extract<47:40>(v12705)
  t977 = extract<39:32>(v12705)
  t978 = extract<31:24>(v12705)
  t979 = extract<23:16>(v12705)
  t980 = extract<15:8>(v12705)
  t981 = extract<63:56>(v12691)
  t982 = extract<55:48>(v12691)
  t983 = extract<47:40>(v12691)
  t984 = extract<39:32>(v12691)
  t985 = extract<31:24>(v12691)
  t986 = extract<23:16>(v12691)
  t987 = extract<15:8>(v12691)
  t988 = extract<63:56>(v12723)
  t989 = extract<55:48>(v12723)
  t990 = extract<47:40>(v12723)
  t991 = extract<39:32>(v12723)
  t992 = extract<31:24>(v12723)
  t993 = extract<23:16>(v12723)
  t994 = extract<15:8>(v12723)
  t995 = extract<63:56>(v12713)
  t996 = extract<55:48>(v12713)
  t997 = extract<47:40>(v12713)
  t998 = extract<39:32>(v12713)
  t999 = extract<31:24>(v12713)
  t1000 = extract<23:16>(v12713)
  t1001 = extract<15:8>(v12713)
  t1002 = extract<63:56>(v12721)
  t1003 = extract<55:48>(v12721)
  t1004 = extract<47:40>(v12721)
  t1005 = extract<39:32>(v12721)
  t1006 = extract<31:24>(v12721)
  t1007 = extract<23:16>(v12721)
  t1008 = extract<15:8>(v12721)
  t1009 = (extract<31:0>(v12907) * 0x8595f000)
  t1010 = (v12945 ^ 0x57fd4010)
  t1011 = extract<7:0>(v12960)
  t1012 = (0x2 * extract<7:0>(v12960))
  t1013 = (0x3 * extract<7:0>(v12960))
  t1014 = (0x4 * extract<7:0>(v12960))
  t1015 = (0x5 * extract<7:0>(v12960))
  t1016 = (0x6 * extract<7:0>(v12960))
  t1017 = (0x7 * extract<7:0>(v12960))
  t1018 = (0x8 * extract<7:0>(v12960))
  t1019 = (0x9 * extract<7:0>(v12960))
  t1020 = (0xa * extract<7:0>(v12960))
  t1021 = (0xb * extract<7:0>(v12960))
  t1022 = (0xc * extract<7:0>(v12960))
  t1023 = (0xd * extract<7:0>(v12960))
  t1024 = (0xe * extract<7:0>(v12960))
  t1025 = (0xf * extract<7:0>(v12960))
  t1026 = (0x10 * extract<7:0>(v12960))
  t1027 = (0x11 * extract<7:0>(v12960))
  t1028 = (0x12 * extract<7:0>(v12960))
  t1029 = (0x13 * extract<7:0>(v12960))
  t1030 = (0x14 * extract<7:0>(v12960))
  t1031 = (0x15 * extract<7:0>(v12960))
  t1032 = (0x16 * extract<7:0>(v12960))
  t1033 = (0x17 * extract<7:0>(v12960))
  t1034 = (0x18 * extract<7:0>(v12960))
  t1035 = (0x19 * extract<7:0>(v12960))
  t1036 = (0x1a * extract<7:0>(v12960))
  t1037 = (0x1b * extract<7:0>(v12960))
  t1038 = (0x1c * extract<7:0>(v12960))
  t1039 = (0x1d * extract<7:0>(v12960))
  t1040 = (0x1e * extract<7:0>(v12960))
  t1041 = (0x1f * extract<7:0>(v12960))
  t1042 = (0x20 * extract<7:0>(v12960))
  t1043 = (0x21 * extract<7:0>(v12960))
  t1044 = (0x22 * extract<7:0>(v12960))
  t1045 = (0x23 * extract<7:0>(v12960))
  t1046 = (0x24 * extract<7:0>(v12960))
  t1047 = (0x25 * extract<7:0>(v12960))
  t1048 = (0x26 * extract<7:0>(v12960))
  t1049 = (0x27 * extract<7:0>(v12960))
  t1050 = (0x28 * extract<7:0>(v12960))
  t1051 = (0x29 * extract<7:0>(v12960))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141290789: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141972137: mov rbp, rsp
    rbp = v2783;

    // 0x141972141: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x14197214d: mov rsi, qword ptr [r12 + 0x1a0]
    rsi = v2744;

    // 0x14197217c: mov edi, dword ptr [r12 + 0x120]
    rdi = t1;

    // 0x141972191: shr edi, 0x1f
    rdi = t2;

    // 0x1419721b6: imul rdx, rdi
    rdx = t3;

    // 0x1419721d8: add rax, rdx
    rax = t4;

    // 0x141972204: mov r11, rcx
    r11 = v3004;

    // 0x141972207: mov r8, rcx
    r8 = v3004;

    // 0x141972211: mov rcx, r11
    rcx = v3019;

    // 0x141972218: mov rdi, r11
    rdi = v3019;

    // 0x14197222c: mov r14, r8
    r14 = v3010;

    // 0x14197222f: mov r9, r8
    r9 = v3010;

    // 0x141972239: mov rcx, r14
    rcx = v3061;

    // 0x141972240: mov r8, r14
    r8 = v3061;

    // 0x141972262: mov rbx, r9
    rbx = v3052;

    // 0x141972265: mov r15, r9
    r15 = v3052;

    // 0x141972276: mov rcx, rbx
    rcx = v3136;

    // 0x14197227d: mov r10, rbx
    r10 = v3136;

    // 0x141972298: mov rcx, r15
    rcx = v3174;

    // 0x14197229f: mov r13, r12
    r13 = v2673;

    // 0x1419722a2: mov r12, r15
    r12 = v3174;

    // 0x1419722ba: mov r14, qword ptr [rbp - 0x28]
    r14 = v2851;

    // 0x141972320: mov r8, qword ptr [r13]
    r8 = v2710;

    // 0x14197232b: mov r8, qword ptr [r13 + 8]
    r8 = v2048;

    // 0x141972336: mov r8, qword ptr [r13 + 0x30]
    r8 = v2050;

    // 0x14197233e: mov r8, qword ptr [r13 + 0x50]
    r8 = v2054;

    // 0x141972349: mov r8, qword ptr [r13 + 0x88]
    r8 = v2058;

    // 0x141972357: mov rdi, qword ptr [r13 + 0xc0]
    rdi = v2390;

    // 0x141972362: mov r8, qword ptr [r13 + 0xe8]
    r8 = v2051;

    // 0x141972370: mov r11, qword ptr [r13 + 0xf0]
    r11 = v2406;

    // 0x141972377: mov r8, qword ptr [r13 + 0xf8]
    r8 = v2053;

    // 0x141972385: mov r8, qword ptr [r13 + 0x100]
    r8 = v2055;

    // 0x14197238c: mov r9, qword ptr [r13 + 0x150]
    r9 = v2403;

    // 0x14197239a: mov r9, qword ptr [r13 + 0x158]
    r9 = v2059;

    // 0x1419723a5: mov r10, qword ptr [r13 + 0x170]
    r10 = v2049;

    // 0x1419723ba: mov r9, qword ptr [r13 + 0x198]
    r9 = v2729;

    // 0x1419723d5: mov rcx, rbx
    rcx = v3551;

    // 0x1419723f7: imul rax, r8
    rax = t5;

    // 0x141972410: add rax, rcx
    rax = v3606;

    // 0x14197241a: add r9, rax
    r9 = t6;

    // 0x141972430: mov rdi, rsi
    rdi = v2818;

    // 0x141972452: mov r9, rcx
    r9 = v3714;

    // 0x141972466: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2940;

    // 0x141972487: mov rdx, qword ptr [rbp - 8]
    rdx = v2897;

    // 0x14197249b: imul r8, qword ptr [rbp - 0x30]
    r8 = t7;

    // 0x1419724a3: add rcx, r8
    rcx = t8;

    // 0x1419724aa: sub rcx, rax
    rcx = v3799;

    // 0x1419724b7: add rdx, rcx
    rdx = t9;

    // 0x1419724ba: mov rsi, r10
    rsi = v3536;

    // 0x1419724bd: add rax, r10
    rax = v3536;

    // 0x1419724c4: mov r8, qword ptr [rdx + rax]
    r8 = v2996;

    // 0x1419724d5: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2805;

    // 0x1419724fc: mov rsi, r11
    rsi = v3467;

    // 0x141972506: mov rax, r8
    rax = v3843;

    // 0x141972514: mov rcx, r11
    rcx = v3467;

    // 0x141972528: mov r11, r8
    r11 = v3843;

    // 0x141972567: mov rbx, rsi
    rbx = v3894;

    // 0x1419725c9: mov rbx, rax
    rbx = v4189;

    // 0x1419725d3: mov rcx, rbx
    rcx = v4207;

    // 0x1419725da: mov r8, rbx
    r8 = v4207;

    // 0x1419725ee: mov r15, rax
    r15 = v4189;

    // 0x1419725f8: mov rcx, r15
    rcx = v4247;

    // 0x1419725ff: mov r12, r15
    r12 = v4247;

    // 0x141972635: mov r14, rax
    r14 = v4189;

    // 0x14197263f: mov rcx, r14
    rcx = v4336;

    // 0x141972646: mov r15, r14
    r15 = v4336;

    // 0x141972679: mov r14, rax
    r14 = v4189;

    // 0x141972683: mov rcx, r14
    rcx = v4419;

    // 0x14197268a: mov r15, r14
    r15 = v4419;

    // 0x1419726b9: mov r15, rcx
    r15 = v4480;

    // 0x1419726bc: add r10, r9
    r10 = v3884;

    // 0x1419726d3: mov rax, r9
    rax = v4510;

    // 0x1419726d6: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3441;

    // 0x1419726dd: mov rcx, rax
    rcx = v4516;

    // 0x1419726f0: mov r13, qword ptr [rbp - 0x30]
    r13 = v2877;

    // 0x1419726f4: imul rbx, r13
    rbx = t10;

    // 0x1419726f8: mov rcx, rdx
    rcx = v4514;

    // 0x141972708: add r11, rbx
    r11 = t11;

    // 0x14197270b: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3714;

    // 0x141972713: sub r11, r10
    r11 = v4570;

    // 0x141972720: add rbx, r11
    rbx = t12;

    // 0x141972723: add r10, r14
    r10 = v4552;

    // 0x141972726: mov r12, qword ptr [rbp - 0x28]
    r12 = v2851;

    // 0x14197272e: mov r10, qword ptr [rbx + r10]
    r10 = v2996;

    // 0x141972740: mov r11, r14
    r11 = v4552;

    // 0x141972746: lea rbx, [r10 + r9]
    rbx = v4510;

    // 0x14197274a: sub r11, r10
    r11 = v4643;

    // 0x14197274d: mov r10, qword ptr [rbp - 0xb0]
    r10 = v3684;

    // 0x141972754: or r10, r12
    r10 = v4661;

    // 0x141972757: imul r11, r10
    r11 = v4653;

    // 0x14197275b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3482;

    // 0x141972780: mov r9, rdi
    r9 = v3674;

    // 0x141972793: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2940;

    // 0x1419727ab: add r10, rbx
    r10 = v4737;

    // 0x1419727ce: imul rbx, r13
    rbx = t13;

    // 0x1419727d2: add r11, rbx
    r11 = t14;

    // 0x1419727d9: sub r11, r10
    r11 = v4796;

    // 0x1419727e6: add rax, r11
    rax = t15;

    // 0x1419727e9: add r10, r14
    r10 = v4552;

    // 0x1419727f0: mov rcx, qword ptr [rax + r10]
    rcx = v4674;

    // 0x141972808: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2805;

    // 0x14197280f: sub rcx, rsi
    rcx = t16;

    // 0x14197281c: add r10, rcx
    r10 = t17;

    // 0x141972833: add rcx, r10
    rcx = v4898;

    // 0x141972843: mov rsi, qword ptr [rbp - 8]
    rsi = v2897;

    // 0x14197285a: imul r10, r13
    r10 = t18;

    // 0x14197285e: add rax, r10
    rax = t19;

    // 0x141972865: add r14, rcx
    r14 = v4552;

    // 0x14197286f: sub rax, rcx
    rax = v4959;

    // 0x14197287c: add rcx, rax
    rcx = t20;

    // 0x14197287f: mov rdx, rcx
    rdx = v5000;

    // 0x14197288f: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3467;

    // 0x141972896: mov r14, qword ptr [rbp - 0x60]
    r14 = v3441;

    // 0x1419728b1: mov r13, r15
    r13 = v4491;

    // 0x1419728c1: mov r10, r9
    r10 = v4705;

    // 0x1419728c7: sub rcx, rsi
    rcx = v5066;

    // 0x1419728da: add rax, rsi
    rax = v5092;

    // 0x1419728ee: add rcx, r9
    rcx = v5110;

    // 0x141972902: mov r15, qword ptr [rbp - 0xd8]
    r15 = v3052;

    // 0x141972909: mov rsi, r15
    rsi = v5143;

    // 0x141972913: mov rcx, rsi
    rcx = v5154;

    // 0x14197291a: mov r9, rsi
    r9 = v5154;

    // 0x14197295f: mov r14, r10
    r14 = v5064;

    // 0x141972974: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3497;

    // 0x141972978: mov r10, rdx
    r10 = v5275;

    // 0x14197297b: xor r10, rsi
    r10 = t21;

    // 0x14197297e: imul r10, rsi
    r10 = t22;

    // 0x141972982: mov rcx, r10
    rcx = v5286;

    // 0x141972985: shr rcx, 0x3c
    rcx = t23;

    // 0x141972989: mov r9, r10
    r9 = v5286;

    // 0x14197298c: shr r9, 0x20
    r9 = t24;

    // 0x141972990: shr r9, cl
    r9 = t25;

    // 0x141972993: xor r9, r10
    r9 = t26;

    // 0x141972996: imul r9, rsi
    r9 = t27;

    // 0x1419729a4: mov r10, rdx
    r10 = v5275;

    // 0x1419729a7: xor r10, rsi
    r10 = t28;

    // 0x1419729aa: imul r10, rsi
    r10 = t29;

    // 0x1419729ae: mov rcx, r10
    rcx = v5337;

    // 0x1419729b1: shr rcx, 0x3c
    rcx = t30;

    // 0x1419729b5: mov r11, r10
    r11 = v5337;

    // 0x1419729b8: shr r11, 0x20
    r11 = t31;

    // 0x1419729bc: shr r11, cl
    r11 = t32;

    // 0x1419729bf: xor r11, r10
    r11 = t33;

    // 0x1419729c2: imul r11, rsi
    r11 = t34;

    // 0x1419729c6: xor r11, r9
    r11 = t35;

    // 0x1419729d3: xor r10, r11
    r10 = t36;

    // 0x1419729e0: mov r11, rdx
    r11 = v5275;

    // 0x1419729e3: xor r11, rsi
    r11 = t37;

    // 0x1419729e6: imul r11, rsi
    r11 = t38;

    // 0x1419729ea: mov rcx, r11
    rcx = v5404;

    // 0x1419729ed: shr rcx, 0x3c
    rcx = t39;

    // 0x1419729f1: mov rbx, r11
    rbx = v5404;

    // 0x1419729f4: shr rbx, 0x20
    rbx = t40;

    // 0x1419729f8: shr rbx, cl
    rbx = t41;

    // 0x1419729fb: xor rbx, r11
    rbx = t42;

    // 0x1419729fe: imul rbx, rsi
    rbx = t43;

    // 0x141972a02: xor rbx, r9
    rbx = t44;

    // 0x141972a0f: xor rcx, rbx
    rcx = t45;

    // 0x141972a29: sub rsi, rax
    rsi = v5480;

    // 0x141972a30: or rcx, r10
    rcx = t46;

    // 0x141972a33: sete bl
    rbx = t47;

    // 0x141972a40: mov r11, rdx
    r11 = v5275;

    // 0x141972a43: xor r11, r10
    r11 = t48;

    // 0x141972a46: imul r11, r10
    r11 = t49;

    // 0x141972a4a: mov rcx, r11
    rcx = v5514;

    // 0x141972a4d: shr rcx, 0x3c
    rcx = t50;

    // 0x141972a51: mov r14, r11
    r14 = v5514;

    // 0x141972a54: shr r14, 0x20
    r14 = t51;

    // 0x141972a58: shr r14, cl
    r14 = t52;

    // 0x141972a5b: xor r14, r11
    r14 = t53;

    // 0x141972a5e: imul r14, r10
    r14 = t54;

    // 0x141972a65: xor r14, r9
    r14 = t55;

    // 0x141972a7b: sete r10b
    r10 = t56;

    // 0x141972a86: mov r14, r10
    r14 = v5584;

    // 0x141972a97: mov r10, rdx
    r10 = v5275;

    // 0x141972a9a: xor r10, rdi
    r10 = t57;

    // 0x141972a9d: imul r10, rdi
    r10 = t58;

    // 0x141972aa1: mov rcx, r10
    rcx = v5615;

    // 0x141972aa4: shr rcx, 0x3c
    rcx = t59;

    // 0x141972aa8: mov r11, r10
    r11 = v5615;

    // 0x141972aab: shr r11, 0x20
    r11 = t60;

    // 0x141972aaf: shr r11, cl
    r11 = t61;

    // 0x141972ab2: xor r11, r10
    r11 = t62;

    // 0x141972ab5: imul r11, rdi
    r11 = t63;

    // 0x141972ab9: xor r11, r9
    r11 = t64;

    // 0x141972abc: add rsi, rax
    rsi = v5237;

    // 0x141972abf: sub r11, rsi
    r11 = v5655;

    // 0x141972acc: add rax, r11
    rax = t65;

    // 0x141972ad9: mov r10, rdx
    r10 = v5275;

    // 0x141972adc: xor r10, r9
    r10 = t66;

    // 0x141972adf: imul r10, r9
    r10 = t67;

    // 0x141972ae3: mov rcx, r10
    rcx = v5699;

    // 0x141972ae6: shr rcx, 0x3c
    rcx = t68;

    // 0x141972aea: mov rdi, r10
    rdi = v5699;

    // 0x141972aed: shr rdi, 0x20
    rdi = t69;

    // 0x141972af1: shr rdi, cl
    rdi = t70;

    // 0x141972af4: xor rdi, r10
    rdi = t71;

    // 0x141972b01: mov rbx, rdx
    rbx = v5275;

    // 0x141972b04: xor rbx, r11
    rbx = t72;

    // 0x141972b07: imul rbx, r11
    rbx = t73;

    // 0x141972b0b: mov rcx, rbx
    rcx = v5746;

    // 0x141972b0e: shr rcx, 0x3c
    rcx = t74;

    // 0x141972b12: mov r10, rbx
    r10 = v5746;

    // 0x141972b15: shr r10, 0x20
    r10 = t75;

    // 0x141972b19: shr r10, cl
    r10 = t76;

    // 0x141972b1c: imul rdi, r9
    rdi = t77;

    // 0x141972b20: xor r10, rbx
    r10 = t78;

    // 0x141972b23: imul r10, r11
    r10 = t79;

    // 0x141972b27: xor r10, rdi
    r10 = t80;

    // 0x141972b34: mov r11, rdx
    r11 = v5275;

    // 0x141972b37: xor r11, r9
    r11 = t81;

    // 0x141972b3a: imul r11, r9
    r11 = t82;

    // 0x141972b3e: mov rcx, r11
    rcx = v5808;

    // 0x141972b41: shr rcx, 0x3c
    rcx = t83;

    // 0x141972b45: mov rbx, r11
    rbx = v5808;

    // 0x141972b48: shr rbx, 0x20
    rbx = t84;

    // 0x141972b4c: shr rbx, cl
    rbx = t85;

    // 0x141972b59: xor rcx, r10
    rcx = t86;

    // 0x141972b5c: xor rbx, r11
    rbx = t87;

    // 0x141972b5f: imul rbx, r9
    rbx = t88;

    // 0x141972b63: xor rbx, rdi
    rbx = t89;

    // 0x141972b70: xor r9, rbx
    r9 = t90;

    // 0x141972b73: or r9, rcx
    r9 = t91;

    // 0x141972b76: mov rbx, r9
    rbx = v5873;

    // 0x141972b8a: xor rdx, r9
    rdx = t92;

    // 0x141972b8d: imul rdx, r9
    rdx = t93;

    // 0x141972b91: mov rcx, rdx
    rcx = v5902;

    // 0x141972b94: shr rcx, 0x3c
    rcx = t94;

    // 0x141972b98: mov r11, rdx
    r11 = v5902;

    // 0x141972b9b: shr r11, 0x20
    r11 = t95;

    // 0x141972b9f: shr r11, cl
    r11 = t96;

    // 0x141972ba2: xor r11, rdx
    r11 = t97;

    // 0x141972ba5: imul r11, r9
    r11 = t98;

    // 0x141972ba9: xor r11, rdi
    r11 = t99;

    // 0x141972bbc: xor rcx, r11
    rcx = t100;

    // 0x141972bbf: sete dl
    rdx = t101;

    // 0x141972bc9: or rcx, rbx
    rcx = t102;

    // 0x141972bd1: setne cl
    rcx = t103;

    // 0x141972bd4: add rax, rsi
    rax = v5662;

    // 0x141972bd7: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3714;

    // 0x141972bdd: mov r9, rcx
    r9 = v6003;

    // 0x141972bee: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4189;

    // 0x141972bf9: mov rcx, rdi
    rcx = v6034;

    // 0x141972c00: mov r10, rdi
    r10 = v6034;

    // 0x141972c29: sub r12, rax
    r12 = v6110;

    // 0x141972c34: mov rcx, r10
    rcx = v6092;

    // 0x141972c37: sub rcx, rdx
    rcx = v6126;

    // 0x141972c51: mov r10, r15
    r10 = v5143;

    // 0x141972c5b: mov rcx, r10
    rcx = v6157;

    // 0x141972c62: mov r8, r10
    r8 = v6157;

    // 0x141972c69: shr r8, cl
    r8 = v6172;

    // 0x141972c76: mov rbx, r15
    rbx = v5143;

    // 0x141972c80: mov rcx, rbx
    rcx = v6197;

    // 0x141972c87: mov r14, rbx
    r14 = v6197;

    // 0x141972cb9: mov r11, r15
    r11 = v5143;

    // 0x141972cc3: mov rcx, r11
    rcx = v6275;

    // 0x141972cca: mov rbx, r11
    rbx = v6275;

    // 0x141972cf2: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2851;

    // 0x141972cf8: mov r13, qword ptr [rbp - 0x78]
    r13 = v5064;

    // 0x141972cff: sub rdx, rdi
    rdx = v6331;

    // 0x141972d0c: add r14, rdx
    r14 = v6364;

    // 0x141972d34: mov rcx, r15
    rcx = v6416;

    // 0x141972d3b: mov r10, r15
    r10 = v6416;

    // 0x141972d66: or ecx, dword ptr [rbp - 0x30]
    rcx = t2;

    // 0x141972d6b: mov r11, rcx
    r11 = v6491;

    // 0x141972d6e: add rax, qword ptr [rbp - 0xb8]
    rax = v3376;

    // 0x141972d75: add rax, r12
    rax = v6500;

    // 0x141972d78: add rax, rdi
    rax = v6508;

    // 0x141972d7b: sub rdx, r14
    rdx = v6356;

    // 0x141972d7e: add rax, r14
    rax = v6516;

    // 0x141972d98: add rax, rdx
    rax = v6550;

    // 0x141972da5: add rcx, rax
    rcx = v6542;

    // 0x141972dac: mov rax, qword ptr [rbp - 0x48]
    rax = v3289;

    // 0x141972db7: mov r8, qword ptr [rbp - 0x68]
    r8 = v3349;

    // 0x141972dbe: mov r12, qword ptr [rbp - 8]
    r12 = v5584;

    // 0x141972dc2: or r12, qword ptr [rbp - 0xd0]
    r12 = v5462;

    // 0x141972dd7: mov r9, qword ptr [rbp - 0x118]
    r9 = v3389;

    // 0x141972dde: imul rdx, r9
    rdx = t104;

    // 0x141972de2: or r8, r12
    r8 = v6602;

    // 0x141972de5: mov r15, r12
    r15 = v6611;

    // 0x141972dec: imul r8, r9
    r8 = v6622;

    // 0x141972dfa: mov rax, r8
    rax = v6648;

    // 0x141972dfd: imul rax, rsi
    rax = t105;

    // 0x141972e01: add rax, rdx
    rax = t106;

    // 0x141972e04: imul r8, rcx
    r8 = t107;

    // 0x141972e0c: imul rdx, r9
    rdx = t108;

    // 0x141972e10: imul r9, rsi
    r9 = t109;

    // 0x141972e14: lea rsi, [r8 + rdx]
    rsi = t110;

    // 0x141972e18: add rsi, qword ptr [rbp - 0x90]
    rsi = t111;

    // 0x141972e1f: mov r14, qword ptr [rbp - 0x20]
    r14 = v6003;

    // 0x141972e27: add rax, rsi
    rax = v6660;

    // 0x141972e33: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4616;

    // 0x141972e3a: mov rdi, rbx
    rdi = v6723;

    // 0x141972e40: mov rcx, r8
    rcx = v6668;

    // 0x141972e43: sub rcx, rsi
    rcx = v6734;

    // 0x141972e46: add rdi, rdx
    rdi = t112;

    // 0x141972e49: mov rdx, r9
    rdx = v6678;

    // 0x141972e4c: add rdx, rcx
    rdx = t113;

    // 0x141972e4f: mov r8, qword ptr [rbp - 0x10]
    r8 = v6063;

    // 0x141972e57: add rax, rdx
    rax = v6698;

    // 0x141972e5a: add rdi, rcx
    rdi = t114;

    // 0x141972e5d: sub rdi, rdx
    rdi = v6776;

    // 0x141972e60: sub rcx, rdx
    rcx = v6736;

    // 0x141972e63: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6374;

    // 0x141972e6b: add rax, rdi
    rax = v6768;

    // 0x141972e6e: sub rcx, rdi
    rcx = v6792;

    // 0x141972e75: add rcx, rax
    rcx = v6806;

    // 0x141972e84: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3402;

    // 0x141972e88: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3484;

    // 0x141972e8f: sub rcx, rdx
    rcx = t115;

    // 0x141972e9a: or r9, r11
    r9 = v6870;

    // 0x141972ea1: mov rdi, r11
    rdi = v6498;

    // 0x141972ea8: mov rax, rcx
    rax = v6860;

    // 0x141972eab: imul rax, r9
    rax = v6908;

    // 0x141972eaf: add rax, rdx
    rax = t116;

    // 0x141972eb6: mov r12, qword ptr [rbp - 0x98]
    r12 = v3415;

    // 0x141972ebd: mov r11, r12
    r11 = v6933;

    // 0x141972ec0: mov rax, qword ptr [rbp - 0x108]
    rax = v3843;

    // 0x141972ec7: sub r11, rax
    r11 = t117;

    // 0x141972eca: imul r11, r9
    r11 = v6939;

    // 0x141972ece: add r11, rax
    r11 = t118;

    // 0x141972ed1: mov rax, qword ptr [rbp - 0x58]
    rax = v3551;

    // 0x141972ed5: or rax, rsi
    rax = v6800;

    // 0x141972ed8: or rax, r15
    rax = v6635;

    // 0x141972edb: or rdi, r14
    rdi = v6692;

    // 0x141972ede: or rdi, rax
    rdi = v6968;

    // 0x141972ee1: or rdi, r8
    rdi = v6762;

    // 0x141972f00: add r15, rax
    r15 = v7013;

    // 0x141972f03: imul r15, qword ptr [rbp - 0x128]
    r15 = t119;

    // 0x141972f0b: mov r14, rbx
    r14 = v6723;

    // 0x141972f11: or eax, r12d
    rax = t120;

    // 0x141972f14: lea r8d, [rbx + r12]
    r8 = t121;

    // 0x141972f18: mov edx, r8d
    rdx = t121;

    // 0x141972f1b: sub r8d, eax
    r8 = t122;

    // 0x141972f27: and edx, r13d
    rdx = t123;

    // 0x141972f2a: and r8d, r13d
    r8 = t124;

    // 0x141972f37: mov rax, r12
    rax = v6933;

    // 0x141972f3a: shr rax, 0x1a
    rax = t125;

    // 0x141972f3e: lea esi, [r14 + rax]
    rsi = t126;

    // 0x141972f42: or r14d, eax
    r14 = t127;

    // 0x141972f49: seta dil
    rdi = t128;

    // 0x141972f52: seta bl
    rbx = t129;

    // 0x141972f55: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4971;

    // 0x141972f5c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5122;

    // 0x141972f63: mov r9, qword ptr [rbp - 0xf0]
    r9 = v5212;

    // 0x141972f6e: add esi, edi
    rsi = t130;

    // 0x141972f70: mov edx, esi
    rdx = t130;

    // 0x141972f72: and edx, r13d
    rdx = t131;

    // 0x141972f75: sub esi, r14d
    rsi = t132;

    // 0x141972f78: sub esi, ebx
    rsi = t133;

    // 0x141972f7a: and r13d, esi
    r13 = t134;

    // 0x141972f7d: shl rsi, 0x1a
    rsi = t135;

    // 0x141972f81: or r8, rsi
    r8 = t136;

    // 0x141972f84: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4616;

    // 0x141972f8f: mov rsi, r12
    rsi = v6933;

    // 0x141972f92: shr rsi, 0x34
    rsi = t137;

    // 0x141972f99: mov r12, rcx
    r12 = v7226;

    // 0x141972f9c: or r9d, esi
    r9 = t138;

    // 0x141972fa4: seta cl
    rcx = t139;

    // 0x141972fa7: add eax, edi
    rax = t140;

    // 0x141972fb1: sete r10b
    r10 = t141;

    // 0x141972fb5: and r10d, edi
    r10 = t142;

    // 0x141972fb8: or r10d, ecx
    r10 = t143;

    // 0x141972fc0: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3187;

    // 0x141972fc7: mov r13, qword ptr [rbp - 0x30]
    r13 = v6572;

    // 0x141972fce: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6826;

    // 0x141972fd6: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6914;

    // 0x141972fe2: seta al
    rax = t144;

    // 0x141972fec: mov r11, rcx
    r11 = v7327;

    // 0x141972fef: add r14d, ebx
    r14 = t145;

    // 0x141972ff2: neg r14d
    r14 = t146;

    // 0x141972ffe: sete cl
    rcx = t147;

    // 0x141973001: and ecx, ebx
    rcx = t148;

    // 0x141973003: or ecx, eax
    rcx = t149;

    // 0x141973005: add ecx, r9d
    rcx = t150;

    // 0x141973008: mov rax, r12
    rax = v7244;

    // 0x14197300b: add eax, esi
    rax = t151;

    // 0x14197300d: add eax, r10d
    rax = t152;

    // 0x141973010: sub eax, ecx
    rax = t153;

    // 0x141973012: mov rcx, rax
    rcx = v7474;

    // 0x14197301f: and rax, r8
    rax = t154;

    // 0x141973022: shl rcx, 0x34
    rcx = t155;

    // 0x141973026: or rax, rcx
    rax = t156;

    // 0x141973029: mov rcx, qword ptr [rbp - 0x150]
    rcx = v3454;

    // 0x141973030: sub rcx, rax
    rcx = t157;

    // 0x141973033: mov rdx, qword ptr [rbp - 0x48]
    rdx = v6877;

    // 0x141973037: imul rcx, rdx
    rcx = v7509;

    // 0x14197303b: add rcx, rax
    rcx = t158;

    // 0x141973045: mov rax, qword ptr [rbp - 0x98]
    rax = v3415;

    // 0x14197304c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3467;

    // 0x141973053: sub rcx, rax
    rcx = t159;

    // 0x141973056: imul rcx, rdx
    rcx = v7546;

    // 0x14197305a: add rcx, rax
    rcx = t160;

    // 0x14197306e: mov r15, qword ptr [rbp - 0x50]
    r15 = v6989;

    // 0x141973080: add rcx, rax
    rcx = v7585;

    // 0x141973083: imul rcx, qword ptr [rbp - 0x160]
    rcx = t161;

    // 0x14197309f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3482;

    // 0x1419730a6: imul rax, rdx
    rax = t162;

    // 0x1419730aa: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3582;

    // 0x1419730bf: add rsi, rax
    rsi = v7621;

    // 0x1419730c2: mov rax, qword ptr [rbp - 0x140]
    rax = v3646;

    // 0x1419730c9: mov r14, qword ptr [rbp - 8]
    r14 = v6611;

    // 0x1419730d1: imul rcx, rdx
    rcx = t163;

    // 0x1419730d5: mov r8, qword ptr [rbp - 0x148]
    r8 = v3612;

    // 0x1419730dc: sub r8, rax
    r8 = v7653;

    // 0x1419730df: mov rdi, rax
    rdi = v7645;

    // 0x1419730e2: add r8, rcx
    r8 = v7649;

    // 0x1419730e5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6003;

    // 0x1419730e9: mov rax, rbx
    rax = v7673;

    // 0x1419730ec: mov r10, qword ptr [rbp - 0x18]
    r10 = v6374;

    // 0x1419730f0: or rax, r10
    rax = v7677;

    // 0x1419730f3: mov r9, qword ptr [rbp - 0x10]
    r9 = v6063;

    // 0x1419730f7: or rax, r9
    rax = v7686;

    // 0x14197310c: add rcx, qword ptr [rbp - 0x158]
    rcx = t164;

    // 0x141973113: add rsi, rdi
    rsi = v7633;

    // 0x141973116: sub rcx, rdi
    rcx = v7708;

    // 0x141973119: add rsi, rax
    rsi = v7716;

    // 0x14197311c: sub rcx, rax
    rcx = v7724;

    // 0x141973129: add rax, rcx
    rax = t165;

    // 0x14197312c: mov r8, qword ptr [rbp - 0x28]
    r8 = v6498;

    // 0x141973134: add rax, rsi
    rax = v7732;

    // 0x141973156: add rcx, rax
    rcx = v7789;

    // 0x141973159: imul rcx, qword ptr [rbp - 0x80]
    rcx = t166;

    // 0x141973165: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3510;

    // 0x14197316c: sub rcx, rdx
    rcx = t167;

    // 0x141973179: sete al
    rax = t168;

    // 0x14197317c: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v5969;

    // 0x141973183: and esi, eax
    rsi = t169;

    // 0x141973185: or rsi, qword ptr [rbp - 0xb0]
    rsi = t170;

    // 0x14197318c: or rsi, r9
    rsi = v7851;

    // 0x14197318f: imul rsi, rcx
    rsi = t171;

    // 0x141973193: mov rax, rdx
    rax = v7619;

    // 0x141973196: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4838;

    // 0x14197319d: sub rdx, rax
    rdx = t172;

    // 0x1419731a0: add rax, rsi
    rax = t173;

    // 0x1419731a3: sub rdx, rsi
    rdx = t174;

    // 0x1419731a6: sub rcx, rsi
    rcx = t175;

    // 0x1419731ad: mov rdi, r10
    rdi = v7677;

    // 0x1419731b0: add rax, rdx
    rax = v7881;

    // 0x1419731b3: sub rcx, rdx
    rcx = v7897;

    // 0x1419731b6: mov r10, r8
    r10 = v7758;

    // 0x1419731bd: add rcx, rax
    rcx = v7911;

    // 0x1419731d5: mov r8, qword ptr [rbp - 0x58]
    r8 = v3551;

    // 0x1419731dd: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6092;

    // 0x1419731e1: sub rdx, rax
    rdx = v7968;

    // 0x1419731f5: add rcx, rax
    rcx = v7964;

    // 0x141973202: sub rax, rcx
    rax = v8000;

    // 0x141973205: add rcx, qword ptr [rbp - 0xb8]
    rcx = v3376;

    // 0x14197321d: add rdx, rax
    rdx = v8020;

    // 0x141973227: mov rax, r8
    rax = v7962;

    // 0x141973242: add rcx, r8
    rcx = v8059;

    // 0x141973249: sub r8, rcx
    r8 = v8055;

    // 0x141973256: add rdx, r8
    rdx = v8081;

    // 0x14197325d: sub r8, rdx
    r8 = v8073;

    // 0x141973264: sub r8, r9
    r8 = v8095;

    // 0x141973271: add rsi, r8
    rsi = v8115;

    // 0x141973286: sub r8, rsi
    r8 = v8107;

    // 0x141973289: add r8, rdi
    r8 = v8129;

    // 0x141973290: add rax, qword ptr [rbp - 0x60]
    rax = v3441;

    // 0x141973294: add rax, rcx
    rax = v8155;

    // 0x141973297: add rax, rdx
    rax = v8163;

    // 0x14197329a: add rax, r9
    rax = v8171;

    // 0x14197329d: add rax, rsi
    rax = v8179;

    // 0x1419732a0: add rax, r8
    rax = v8187;

    // 0x1419732b3: mov r12, r11
    r12 = v7392;

    // 0x1419732bd: pop rbp
    rbp = v2057;

    // 0x140a3598a: mov rbp, rsp
    rbp = v8236;

    // 0x140a35994: mov rax, qword ptr [r12]
    rax = v7329;

    // 0x140a3599f: mov rax, qword ptr [r12 + 8]
    rax = v7342;

    // 0x140a359a8: mov rax, qword ptr [r12 + 0x30]
    rax = v7355;

    // 0x140a359b6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140a359be: mov r13, qword ptr [r12 + 0x198]
    r13 = v8032;

    // 0x140a35a00: mov rcx, r11
    rcx = v8353;

    // 0x140a35a13: mov rcx, qword ptr [r12 + 0x50]
    rcx = v6951;

    // 0x140a35a1f: imul rsi, rbx
    rsi = v8367;

    // 0x140a35a2d: mov rax, qword ptr [r12 + 0x88]
    rax = v7023;

    // 0x140a35a39: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x140a35a41: mov rax, qword ptr [r12 + 0xe8]
    rax = v7523;

    // 0x140a35a50: mov rax, qword ptr [r12 + 0xf0]
    rax = v7558;

    // 0x140a35a5c: mov rax, qword ptr [r12 + 0xf8]
    rax = v7595;

    // 0x140a35a6b: mov rax, qword ptr [r12 + 0x100]
    rax = v7764;

    // 0x140a35a77: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140a35a86: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140a35a95: mov rax, qword ptr [r12 + 0x158]
    rax = v7799;

    // 0x140a35aa4: mov rax, qword ptr [r12 + 0x170]
    rax = v7933;

    // 0x140a35abd: mov rax, qword ptr [rax + rsi]
    rax = v3187;

    // 0x140a35ad2: mov rcx, r11
    rcx = v8353;

    // 0x140a35ad8: mov rax, rcx
    rax = v8556;

    // 0x140a35aeb: imul rsi, rbx
    rsi = v8576;

    // 0x140a35b12: imul rsi, rbx
    rsi = v8623;

    // 0x140a35b35: mov r14, rax
    r14 = v8679;

    // 0x140a35b45: mov rsi, r8
    rsi = v8299;

    // 0x140a35b48: mov r12, r8
    r12 = v8299;

    // 0x140a35b8c: mov rsi, r14
    rsi = v8681;

    // 0x140a35b8f: imul r11, r14
    r11 = v8725;

    // 0x140a35b93: imul rax, rbx
    rax = v8761;

    // 0x140a35bc9: imul r8, rdx
    r8 = v8825;

    // 0x140a35bf7: imul r14, rsi
    r14 = v8875;

    // 0x140a35c13: mov r12, r13
    r12 = v8301;

    // 0x140a35c36: imul rcx, rbx
    rcx = v8963;

    // 0x140a35c5a: imul r14, rdx
    r14 = v9002;

    // 0x140a35c91: imul r13, rsi
    r13 = v9041;

    // 0x140a35ca9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8532;

    // 0x140a35cad: mov r14, rsi
    r14 = v9100;

    // 0x140a35cb7: mov rcx, r14
    rcx = v9111;

    // 0x140a35cbe: mov rax, r14
    rax = v9111;

    // 0x140a35cc5: shr rax, cl
    rax = v9126;

    // 0x140a35cd2: mov r13, rsi
    r13 = v9100;

    // 0x140a35cd5: mov r15, rsi
    r15 = v9100;

    // 0x140a35cdf: mov rcx, r13
    rcx = v9153;

    // 0x140a35ce6: mov rsi, r13
    rsi = v9153;

    // 0x140a35d08: mov r14, r15
    r14 = v9144;

    // 0x140a35d12: mov rcx, r14
    rcx = v9215;

    // 0x140a35d19: mov r8, r14
    r8 = v9215;

    // 0x140a35d37: mov r14, r15
    r14 = v9144;

    // 0x140a35d41: mov rcx, r14
    rcx = v9273;

    // 0x140a35d48: mov r13, r14
    r13 = v9273;

    // 0x140a35d4f: shr r13, cl
    r13 = v9288;

    // 0x140a35da1: mov rax, r15
    rax = v9144;

    // 0x140a35dab: mov rcx, rax
    rcx = v9393;

    // 0x140a35db2: mov r13, rax
    r13 = v9393;

    // 0x140a35ddf: mov rax, qword ptr [rax + r9]
    rax = v3187;

    // 0x140a35df1: mov rax, qword ptr [rax + rdi]
    rax = v3187;

    // 0x140a35dff: mov rdi, rcx
    rdi = v9487;

    // 0x140a35e0c: mov rsi, r10
    rsi = v8297;

    // 0x140a35e16: mov rcx, rsi
    rcx = v9502;

    // 0x140a35e1d: mov rax, rsi
    rax = v9502;

    // 0x140a35e2a: mov r13, rdi
    r13 = v9531;

    // 0x140a35e42: mov rsi, r10
    rsi = v8297;

    // 0x140a35e4c: mov rcx, rsi
    rcx = v9573;

    // 0x140a35e53: mov rdi, rsi
    rdi = v9573;

    // 0x140a35e74: mov r9, rcx
    r9 = v9622;

    // 0x140a35e88: mov rsi, r10
    rsi = v8297;

    // 0x140a35e92: mov rcx, rsi
    rcx = v9653;

    // 0x140a35e99: mov r8, rsi
    r8 = v9653;

    // 0x140a35eb7: mov rsi, r10
    rsi = v8297;

    // 0x140a35ec1: mov rcx, rsi
    rcx = v9711;

    // 0x140a35ec8: mov rdi, rsi
    rdi = v9711;

    // 0x140a35edf: mov r15, rcx
    r15 = v9742;

    // 0x140a35f00: mov rsi, rcx
    rsi = v9782;

    // 0x140a35f21: sub r8, r14
    r8 = v9826;

    // 0x140a35f24: imul r8, rcx
    r8 = v9828;

    // 0x140a35f28: mov rcx, r15
    rcx = v9749;

    // 0x140a35f36: mov rdi, rdx
    rdi = v9863;

    // 0x140a35f4a: mov rcx, r10
    rcx = v9876;

    // 0x140a35f51: mov rsi, r10
    rsi = v9876;

    // 0x140a35f5b: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8375;

    // 0x140a35f7d: add r8, r14
    r8 = v9836;

    // 0x140a35f94: add r15, r8
    r15 = v9956;

    // 0x140a35fa1: mov rdi, qword ptr [rbp - 0x50]
    rdi = v8439;

    // 0x140a35fa5: mov rsi, rdi
    rsi = v9996;

    // 0x140a35fa8: xor rsi, rax
    rsi = t176;

    // 0x140a35fab: imul rsi, rax
    rsi = t177;

    // 0x140a35faf: mov rcx, rsi
    rcx = v10007;

    // 0x140a35fb2: shr rcx, 0x3c
    rcx = t178;

    // 0x140a35fb6: mov rdx, rsi
    rdx = v10007;

    // 0x140a35fb9: shr rdx, 0x20
    rdx = t179;

    // 0x140a35fbd: shr rdx, cl
    rdx = t180;

    // 0x140a35fc0: xor rdx, rsi
    rdx = t181;

    // 0x140a35fc3: mov rsi, rdi
    rsi = v9996;

    // 0x140a35fc6: mov r14, rdi
    r14 = v9996;

    // 0x140a35fd3: xor rsi, r8
    rsi = t182;

    // 0x140a35fd6: imul rsi, r8
    rsi = t183;

    // 0x140a35fda: mov rcx, rsi
    rcx = v10056;

    // 0x140a35fdd: shr rcx, 0x3c
    rcx = t184;

    // 0x140a35fe1: mov rdi, rsi
    rdi = v10056;

    // 0x140a35fe4: shr rdi, 0x20
    rdi = t185;

    // 0x140a35fe8: shr rdi, cl
    rdi = t186;

    // 0x140a35feb: imul rdx, rax
    rdx = t187;

    // 0x140a35fef: xor rdi, rsi
    rdi = t188;

    // 0x140a35ff2: imul rdi, r8
    rdi = t189;

    // 0x140a35ff6: xor rdi, rdx
    rdi = t190;

    // 0x140a35ff9: mov rax, r14
    rax = v10045;

    // 0x140a36006: xor rax, rsi
    rax = t191;

    // 0x140a36009: imul rax, rsi
    rax = t192;

    // 0x140a3600d: mov rcx, rax
    rcx = v10118;

    // 0x140a36010: shr rcx, 0x3c
    rcx = t193;

    // 0x140a36014: mov r8, rax
    r8 = v10118;

    // 0x140a36017: shr r8, 0x20
    r8 = t194;

    // 0x140a3601b: shr r8, cl
    r8 = t195;

    // 0x140a36028: xor rcx, rdi
    rcx = t196;

    // 0x140a3602b: xor r8, rax
    r8 = t197;

    // 0x140a3602e: imul r8, rsi
    r8 = t198;

    // 0x140a36032: xor r8, rdx
    r8 = t199;

    // 0x140a3603f: xor rax, r8
    rax = t200;

    // 0x140a36042: mov r13, r12
    r13 = v8935;

    // 0x140a36048: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8796;

    // 0x140a36063: imul r12, rsi
    r12 = v10198;

    // 0x140a36067: or rax, rcx
    rax = t201;

    // 0x140a3606a: sete al
    rax = t202;

    // 0x140a3606d: and al, dil
    rax = t203;

    // 0x140a36070: mov rsi, r14
    rsi = v10045;

    // 0x140a3607d: xor rsi, rdi
    rsi = t204;

    // 0x140a36080: imul rsi, rdi
    rsi = t205;

    // 0x140a36084: mov rcx, rsi
    rcx = v10250;

    // 0x140a36087: shr rcx, 0x3c
    rcx = t206;

    // 0x140a3608b: mov r8, rsi
    r8 = v10250;

    // 0x140a3608e: shr r8, 0x20
    r8 = t207;

    // 0x140a36092: shr r8, cl
    r8 = t208;

    // 0x140a36095: xor r8, rsi
    r8 = t209;

    // 0x140a36098: imul r8, rdi
    r8 = t210;

    // 0x140a3609c: xor r8, rdx
    r8 = t211;

    // 0x140a360ae: sete sil
    rsi = t212;

    // 0x140a360b2: mov r10, rsi
    r10 = v10314;

    // 0x140a360b5: mov rsi, r14
    rsi = v10045;

    // 0x140a360c2: xor rsi, rdi
    rsi = t213;

    // 0x140a360c5: imul rsi, rdi
    rsi = t214;

    // 0x140a360c9: mov rcx, rsi
    rcx = v10329;

    // 0x140a360cc: shr rcx, 0x3c
    rcx = t215;

    // 0x140a360d0: mov r8, rsi
    r8 = v10329;

    // 0x140a360d3: shr r8, 0x20
    r8 = t216;

    // 0x140a360d7: shr r8, cl
    r8 = t217;

    // 0x140a360da: movzx eax, al
    rax = t218;

    // 0x140a360dd: and r10d, eax
    r10 = t219;

    // 0x140a360e0: mov rbx, r10
    rbx = v10363;

    // 0x140a360e7: xor r8, rsi
    r8 = t220;

    // 0x140a360ea: imul r8, rdi
    r8 = t221;

    // 0x140a360ee: xor r8, rdx
    r8 = t222;

    // 0x140a360f8: mov rax, r8
    rax = v10394;

    // 0x140a360fb: sub rax, r15
    rax = t223;

    // 0x140a360fe: sub rax, r12
    rax = t224;

    // 0x140a36101: mov rdx, r14
    rdx = v10045;

    // 0x140a3610e: xor rdx, rsi
    rdx = t225;

    // 0x140a36111: imul rdx, rsi
    rdx = t226;

    // 0x140a36115: mov rcx, rdx
    rcx = v10441;

    // 0x140a36118: shr rcx, 0x3c
    rcx = t227;

    // 0x140a3611c: mov rdi, rdx
    rdi = v10441;

    // 0x140a3611f: shr rdi, 0x20
    rdi = t228;

    // 0x140a36123: shr rdi, cl
    rdi = t229;

    // 0x140a36130: add r11, rax
    r11 = t230;

    // 0x140a36133: xor rdi, rdx
    rdi = t231;

    // 0x140a36136: imul rdi, rsi
    rdi = t232;

    // 0x140a3613a: mov rax, r14
    rax = v10045;

    // 0x140a36147: xor rax, rdx
    rax = t233;

    // 0x140a3614a: imul rax, rdx
    rax = t234;

    // 0x140a3614e: mov rcx, rax
    rcx = v10502;

    // 0x140a36151: shr rcx, 0x3c
    rcx = t235;

    // 0x140a36155: mov rsi, rax
    rsi = v10502;

    // 0x140a36158: shr rsi, 0x20
    rsi = t236;

    // 0x140a3615c: shr rsi, cl
    rsi = t237;

    // 0x140a3615f: xor rsi, rax
    rsi = t238;

    // 0x140a36162: imul rsi, rdx
    rsi = t239;

    // 0x140a36166: xor rdi, rsi
    rdi = t240;

    // 0x140a36173: xor rdx, rdi
    rdx = t241;

    // 0x140a36176: mov rax, r14
    rax = v10045;

    // 0x140a36183: xor rax, rdi
    rax = t242;

    // 0x140a36186: imul rax, rdi
    rax = t243;

    // 0x140a3618a: mov rcx, rax
    rcx = v10569;

    // 0x140a3618d: shr rcx, 0x3c
    rcx = t244;

    // 0x140a36191: mov r10, rax
    r10 = v10569;

    // 0x140a36194: shr r10, 0x20
    r10 = t245;

    // 0x140a36198: shr r10, cl
    r10 = t246;

    // 0x140a3619b: xor r10, rax
    r10 = t247;

    // 0x140a3619e: imul r10, rdi
    r10 = t248;

    // 0x140a361a2: xor r10, rsi
    r10 = t249;

    // 0x140a361af: xor rcx, r10
    rcx = t250;

    // 0x140a361b2: imul r11, rbx
    r11 = t251;

    // 0x140a361b6: mov r8, qword ptr [rbp - 0x20]
    r8 = v8769;

    // 0x140a361c0: lea rdi, [r12 + r11]
    rdi = t252;

    // 0x140a361c4: add rdi, r15
    rdi = t253;

    // 0x140a361d1: sub rax, rdi
    rax = t254;

    // 0x140a361dc: imul rax, r10
    rax = v10652;

    // 0x140a361e0: or rcx, rdx
    rcx = t255;

    // 0x140a361e3: sete dl
    rdx = t256;

    // 0x140a361e6: mov r10, r14
    r10 = v10045;

    // 0x140a361e9: mov r9, r14
    r9 = v10045;

    // 0x140a361f6: xor r10, rbx
    r10 = t257;

    // 0x140a361f9: imul r10, rbx
    r10 = t258;

    // 0x140a361fd: mov rcx, r10
    rcx = v10699;

    // 0x140a36200: shr rcx, 0x3c
    rcx = t259;

    // 0x140a36204: mov r14, r10
    r14 = v10699;

    // 0x140a36207: shr r14, 0x20
    r14 = t260;

    // 0x140a3620b: shr r14, cl
    r14 = t261;

    // 0x140a3620e: and dl, r8b
    rdx = t262;

    // 0x140a36211: xor r14, r10
    r14 = t263;

    // 0x140a36214: imul r14, rbx
    r14 = t264;

    // 0x140a36218: xor r14, rsi
    r14 = t265;

    // 0x140a3622b: sete r8b
    r8 = t266;

    // 0x140a36239: xor r9, rbx
    r9 = t267;

    // 0x140a3623c: imul r9, rbx
    r9 = t268;

    // 0x140a36240: mov rcx, r9
    rcx = v10781;

    // 0x140a36243: shr rcx, 0x3c
    rcx = t269;

    // 0x140a36247: mov r14, r9
    r14 = v10781;

    // 0x140a3624a: shr r14, 0x20
    r14 = t270;

    // 0x140a3624e: shr r14, cl
    r14 = t271;

    // 0x140a36251: movzx ecx, dl
    rcx = t272;

    // 0x140a36254: and r8d, ecx
    r8 = t273;

    // 0x140a36257: xor r14, r9
    r14 = t274;

    // 0x140a3625a: imul r14, rbx
    r14 = t275;

    // 0x140a3625e: xor r14, rsi
    r14 = t276;

    // 0x140a36261: sub r14, r15
    r14 = t277;

    // 0x140a36264: sub r14, r12
    r14 = t278;

    // 0x140a36267: sub r14, r11
    r14 = t279;

    // 0x140a3626a: sub r14, rax
    r14 = t280;

    // 0x140a36277: add rcx, r14
    rcx = t281;

    // 0x140a3627a: add rdi, qword ptr [rbp - 0x98]
    rdi = t282;

    // 0x140a36281: add rdi, rax
    rdi = t283;

    // 0x140a3628e: add rax, rdi
    rax = t284;

    // 0x140a36291: imul rcx, r8
    rcx = t285;

    // 0x140a36295: mov rbx, r8
    rbx = v10815;

    // 0x140a3629c: add rax, rcx
    rax = t286;

    // 0x140a362a6: mov r8, r13
    r8 = v10183;

    // 0x140a362af: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9459;

    // 0x140a362b6: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8271;

    // 0x140a362ba: sub rdi, rsi
    rdi = t287;

    // 0x140a362bd: mov r13, qword ptr [rbp - 0x38]
    r13 = v9531;

    // 0x140a362c1: mov rax, r13
    rax = v10974;

    // 0x140a362c8: mov r10, qword ptr [rbp - 0x60]
    r10 = v9920;

    // 0x140a362cc: or r10, qword ptr [rbp - 0x80]
    r10 = v9808;

    // 0x140a362d0: add rsi, rax
    rsi = v10957;

    // 0x140a362d3: mov r11, qword ptr [rbp - 0x90]
    r11 = v8504;

    // 0x140a362da: sub r11, rsi
    r11 = t288;

    // 0x140a362dd: imul r11, r10
    r11 = v11001;

    // 0x140a362e5: add rax, r11
    rax = v11009;

    // 0x140a362e8: sub rdi, rax
    rdi = t289;

    // 0x140a362f8: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8299;

    // 0x140a362fc: mov rcx, rdx
    rcx = v11049;

    // 0x140a36312: mov r14, r8
    r14 = v10944;

    // 0x140a36329: xor rax, qword ptr [rbp - 0x40]
    rax = t290;

    // 0x140a3632d: sub rax, rsi
    rax = t291;

    // 0x140a36330: sub rax, r11
    rax = t292;

    // 0x140a36333: mov r12, qword ptr [rbp - 0x48]
    r12 = v10206;

    // 0x140a36337: imul rax, r12
    rax = v11116;

    // 0x140a3633b: sub rdi, rax
    rdi = t293;

    // 0x140a3633e: mov r9, qword ptr [rbp - 0x10]
    r9 = v10363;

    // 0x140a36342: imul rdi, r9
    rdi = t294;

    // 0x140a36346: sub rcx, r11
    rcx = t295;

    // 0x140a36349: sub rcx, rax
    rcx = t296;

    // 0x140a3634c: sub rcx, rdi
    rcx = t297;

    // 0x140a36359: add r8, rcx
    r8 = t298;

    // 0x140a3635c: add r11, rsi
    r11 = t299;

    // 0x140a3635f: add r11, rax
    r11 = t300;

    // 0x140a36362: add r11, rdi
    r11 = t301;

    // 0x140a36365: or rbx, qword ptr [rbp - 0x68]
    rbx = t302;

    // 0x140a36369: imul r8, rbx
    r8 = t303;

    // 0x140a3636d: add r11, r8
    r11 = t304;

    // 0x140a3637d: mov rcx, rdx
    rcx = v11049;

    // 0x140a36380: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8491;

    // 0x140a36387: sub rcx, rsi
    rcx = t305;

    // 0x140a3638a: add rcx, rax
    rcx = t306;

    // 0x140a3638d: mov rdx, qword ptr [rbp - 0x30]
    rdx = v8284;

    // 0x140a36391: sub rdx, rsi
    rdx = t307;

    // 0x140a36394: mov r14, r12
    r14 = v11124;

    // 0x140a36397: or r14, r9
    r14 = t308;

    // 0x140a3639a: or r14, r10
    r14 = t309;

    // 0x140a3639d: or r14, r13
    r14 = v11269;

    // 0x140a363a0: imul rdx, r14
    rdx = t310;

    // 0x140a363a4: lea rax, [rdx + rsi]
    rax = t311;

    // 0x140a363a8: sub rcx, rdx
    rcx = t312;

    // 0x140a363b5: add rdx, rcx
    rdx = t313;

    // 0x140a363b8: imul rdx, rbx
    rdx = t314;

    // 0x140a363bc: add rdx, rax
    rdx = t315;

    // 0x140a363cd: mov rax, qword ptr [rbp - 0x28]
    rax = v8411;

    // 0x140a363d1: imul rcx, rax
    rcx = t316;

    // 0x140a363d5: imul rcx, rbx
    rcx = t317;

    // 0x140a363d9: mov r12, rbx
    r12 = v11202;

    // 0x140a363dc: add rcx, rax
    rcx = t318;

    // 0x140a363e3: mov rax, qword ptr [rbp - 0x58]
    rax = v9459;

    // 0x140a363e7: mov r9, rax
    r9 = v11363;

    // 0x140a3643d: mov r10, qword ptr [rbp - 0xe8]
    r10 = v8914;

    // 0x140a36444: mov r13, qword ptr [rbp - 0xe0]
    r13 = v9079;

    // 0x140a3648a: or rax, rcx
    rax = v11572;

    // 0x140a36497: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10944;

    // 0x140a364a5: mov rsi, qword ptr [rbp - 0x100]
    rsi = v8426;

    // 0x140a364ac: sub rsi, rax
    rsi = t319;

    // 0x140a364af: imul rsi, r14
    rsi = t320;

    // 0x140a364b6: add rax, rsi
    rax = t321;

    // 0x140a364b9: sub rcx, rsi
    rcx = t322;

    // 0x140a364c6: add r10, rcx
    r10 = t323;

    // 0x140a364c9: mov rsi, r12
    rsi = v11342;

    // 0x140a364cc: imul r10, r12
    r10 = t324;

    // 0x140a364d0: add r10, rax
    r10 = t325;

    // 0x140a364e0: mov r13, qword ptr [rbp - 0x50]
    r13 = v8439;

    // 0x140a364e4: mov rdx, r13
    rdx = v11693;

    // 0x140a364e7: sub rdx, rcx
    rdx = t326;

    // 0x140a364f4: add rax, rdx
    rax = t327;

    // 0x140a364f7: mov r9, qword ptr [rbp - 0x18]
    r9 = v10984;

    // 0x140a364fb: or r9, qword ptr [rbp - 0x38]
    r9 = v11715;

    // 0x140a364ff: imul r9, rax
    r9 = v11707;

    // 0x140a36506: sub r15, r9
    r15 = t328;

    // 0x140a36513: add rdx, r15
    rdx = t329;

    // 0x140a36516: sub rax, r9
    rax = t330;

    // 0x140a36519: add r9, rcx
    r9 = t331;

    // 0x140a3651c: mov r12, qword ptr [rbp - 0x48]
    r12 = v10206;

    // 0x140a36520: imul rdx, r12
    rdx = v11746;

    // 0x140a36524: sub rax, rdx
    rax = t332;

    // 0x140a36527: add r9, rdx
    r9 = t333;

    // 0x140a36534: add r8, r9
    r8 = t334;

    // 0x140a36537: mov rdx, rsi
    rdx = v11670;

    // 0x140a3653a: or rdx, qword ptr [rbp - 0x10]
    rdx = t335;

    // 0x140a3653e: imul rax, rdx
    rax = t336;

    // 0x140a36542: add r8, rax
    r8 = t337;

    // 0x140a3654f: mov rax, qword ptr [rbp - 0x110]
    rax = v8452;

    // 0x140a36556: imul r9, rax
    r9 = t338;

    // 0x140a3655a: imul r9, rsi
    r9 = t339;

    // 0x140a3655e: mov r15, rsi
    r15 = v11670;

    // 0x140a36568: add r9, rax
    r9 = t340;

    // 0x140a3656b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8465;

    // 0x140a3656f: mov rcx, rsi
    rcx = v11856;

    // 0x140a36572: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8532;

    // 0x140a36576: sub rcx, rbx
    rcx = t341;

    // 0x140a36579: imul rcx, r14
    rcx = t342;

    // 0x140a36587: imul rax, rsi
    rax = t343;

    // 0x140a3658b: sub rax, rbx
    rax = t344;

    // 0x140a3658e: sub rax, rcx
    rax = t345;

    // 0x140a36591: imul rax, r15
    rax = t346;

    // 0x140a36595: add rax, rcx
    rax = t347;

    // 0x140a36598: add rax, rbx
    rax = t348;

    // 0x140a3659b: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9782;

    // 0x140a365a9: mov ecx, r13d
    rcx = t349;

    // 0x140a365b0: mov r14, qword ptr [rbp - 0x118]
    r14 = v8478;

    // 0x140a365b7: sub r14, rcx
    r14 = t350;

    // 0x140a365ba: mov sil, byte ptr [rbp - 1]
    rsi = t351;

    // 0x140a365c8: mov r15, qword ptr [rbp - 0xb0]
    r15 = v10925;

    // 0x140a365cf: mov r13, qword ptr [rbp - 0xd8]
    r13 = v8221;

    // 0x140a365de: mov r11, qword ptr [rbp - 0x30]
    r11 = v11311;

    // 0x140a365e6: mov r11, qword ptr [rbp - 0x28]
    r11 = v11344;

    // 0x140a3660d: setne al
    rax = t352;

    // 0x140a36610: or al, sil
    rax = t352;

    // 0x140a36613: and al, bl
    rax = t353;

    // 0x140a36618: or rax, r12
    rax = v11770;

    // 0x140a3661b: or rax, rdx
    rax = t354;

    // 0x140a3661e: imul rax, r14
    rax = t355;

    // 0x140a36622: add rax, rcx
    rax = t356;

    // 0x140a36636: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8504;

    // 0x140a3663d: imul rax, rcx
    rax = t357;

    // 0x140a36641: mov r14, qword ptr [rbp - 0xa0]
    r14 = v11670;

    // 0x140a36648: imul rax, r14
    rax = t358;

    // 0x140a3664c: add rax, rcx
    rax = t359;

    // 0x140a36670: xor rax, qword ptr [rbp - 0x40]
    rax = t360;

    // 0x140a36674: mov r9, qword ptr [rbp - 0x128]
    r9 = v8517;

    // 0x140a3667b: mov r10, qword ptr [rbp - 0xf0]
    r10 = v9474;

    // 0x140a36682: sub r9, r10
    r9 = t361;

    // 0x140a3668f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v9531;

    // 0x140a366a9: add r10, rsi
    r10 = v12170;

    // 0x140a366ac: sub rax, r10
    rax = t362;

    // 0x140a366af: imul rax, qword ptr [rbp - 0x18]
    rax = v12206;

    // 0x140a366b4: add rsi, rax
    rsi = v12214;

    // 0x140a366b7: sub r9, rsi
    r9 = t363;

    // 0x140a366c7: mov rdi, qword ptr [rbp - 0x120]
    rdi = v8424;

    // 0x140a366ce: add rcx, rdi
    rcx = v12243;

    // 0x140a366d7: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8375;

    // 0x140a366de: sub rsi, r10
    rsi = t364;

    // 0x140a366e1: sub rsi, rax
    rsi = t365;

    // 0x140a366e4: imul rsi, r12
    rsi = v12279;

    // 0x140a366e8: sub r9, rsi
    r9 = t366;

    // 0x140a366eb: mov r11, qword ptr [rbp - 0x10]
    r11 = v10363;

    // 0x140a366ef: imul r9, r11
    r9 = t367;

    // 0x140a366f3: sub rdi, rax
    rdi = t368;

    // 0x140a366f6: sub rdi, rsi
    rdi = t369;

    // 0x140a366f9: mov r8, rsi
    r8 = v12287;

    // 0x140a366fc: sub rdi, r9
    rdi = t370;

    // 0x140a36709: add rsi, rdi
    rsi = t371;

    // 0x140a3670c: imul rsi, r14
    rsi = t372;

    // 0x140a36710: add rax, r10
    rax = t373;

    // 0x140a36713: add rax, r8
    rax = t374;

    // 0x140a36716: add rax, r9
    rax = t375;

    // 0x140a36719: add rax, rsi
    rax = t376;

    // 0x140a36723: mov rsi, qword ptr [rbp - 0x108]
    rsi = v9338;

    // 0x140a3672a: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v10394;

    // 0x140a36731: sub rdi, rsi
    rdi = t377;

    // 0x140a3673e: add rax, rdi
    rax = t378;

    // 0x140a36748: mov rdi, rsi
    rdi = v12410;

    // 0x140a36758: imul rax, r11
    rax = t379;

    // 0x140a3675c: add rsi, rax
    rsi = t380;

    // 0x140a36770: add rax, rdx
    rax = v12453;

    // 0x140a36773: imul rax, qword ptr [rbp - 0x80]
    rax = v12455;

    // 0x140a3678d: sub rdx, rsi
    rdx = v12467;

    // 0x140a3679d: imul rdi, r12
    rdi = v12499;

    // 0x140a367b1: imul r8, r11
    r8 = t381;

    // 0x140a367b5: sub rdx, r8
    rdx = t382;

    // 0x140a367c2: add r9, rdx
    r9 = t383;

    // 0x140a367c5: imul r9, qword ptr [rbp - 0x68]
    r9 = v12543;

    // 0x140a367ca: sub rdx, r9
    rdx = t384;

    // 0x140a367d7: add r10, rdx
    r10 = t385;

    // 0x140a367da: imul r10, qword ptr [rbp - 0x20]
    r10 = t386;

    // 0x140a367e2: add rcx, rsi
    rcx = v12577;

    // 0x140a367e8: add rcx, r8
    rcx = t387;

    // 0x140a367eb: add rcx, r9
    rcx = t388;

    // 0x140a367ee: add rcx, r10
    rcx = t389;

    // 0x140a367fb: add rax, rcx
    rax = t390;

    // 0x140a367fe: add rax, r15
    rax = t391;

    // 0x140a36801: mov r12, r13
    r12 = v11960;

    // 0x140a3680b: pop rbp
    rbp = v8231;

    // 0x1403fe138: mov rsp, r12
    rsp = v12643;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11213;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11984;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6951;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11997;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11676;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11815;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11848;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11908;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12090;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12123;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12369;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401a4829: mov rdi, r9
    rdi = v12701;

    // 0x1401a482c: mov rbx, r8
    rbx = v12677;

    // 0x1401a482f: mov r14, rdx
    r14 = v12727;

    // 0x1401a4832: mov rsi, rcx
    rsi = v12671;

    // 0x1401a4835: mov r13, qword ptr [rsp + 0x90]
    r13 = v9905;

    // 0x1401a4847: mov rdx, r13
    rdx = v12861;

    // 0x1401a484a: imul rdx, rax
    rdx = t392;

    // 0x1401a484e: mov r12, rdx
    r12 = v12867;

    // 0x1401a4851: shr r12, 0x20
    r12 = t393;

    // 0x1401a4855: mov rcx, rdx
    rcx = v12867;

    // 0x1401a4858: shr rcx, 0x3c
    rcx = t394;

    // 0x1401a485c: shr r12, cl
    r12 = t395;

    // 0x1401a485f: xor r12, rdx
    r12 = t396;

    // 0x1401a4862: imul r12, rax
    r12 = t397;

    // 0x1401a4866: xor r12, r13
    r12 = t398;

    // 0x1401a4879: imul rax, r12
    rax = t399;

    // 0x1401a4887: xor rdx, r13
    rdx = t400;

    // 0x1401a488a: xor rdx, rax
    rdx = t401;

    // 0x1401a488d: imul r8d, r12d, 0x8595f000
    r8 = t402;

    // 0x1401a4894: xor r8d, 0x57fd4010
    r8 = t403;

    // 0x1401a48a5: imul rax, r12
    rax = t404;

    // 0x1401a48b0: sub r9, rax
    r9 = t405;

    // 0x1401a48b3: xor r15d, r15d
    r15 = 0x0;

    // 0x1401a48b6: xor ecx, ecx
    rcx = 0x0;

    // 0x1401a48b8: call r9
    rsp = 0x7fff001fef88;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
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
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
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
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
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
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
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
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14048f07d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14129079a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1412907a8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1412907bd: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141972136: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141972149: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v2805;

    // 0x14197215f: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x93284006cc6bad1b;

    // 0x141972172: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x93284006cc6bad1c;

    // 0x141972178: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2851;

    // 0x14197217c: mov edi, dword ptr [r12 + 0x120]
    *(bytes<0>*)<sym> = t490;

    // 0x141972191: shr edi, 0x1f
    *(bytes<0>*)<sym> = t491;

    // 0x141972194: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = t492;
    *(uint8_t*)0x7fff001fee06 = t493;
    *(uint8_t*)0x7fff001fee05 = t494;
    *(uint8_t*)0x7fff001fee04 = t495;
    *(uint8_t*)0x7fff001fee03 = t496;
    *(uint8_t*)0x7fff001fee02 = t497;
    *(uint8_t*)0x7fff001fee01 = t498;
    *(uint64_t*)0x7fff001fee00 = v2877;

    // 0x1419721a2: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v2897;

    // 0x1419721c4: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2940;

    // 0x141972268: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v3052;

    // 0x1419722c2: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3097;

    // 0x1419722de: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x7f83866aed09e12f;

    // 0x1419722e5: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v3289;

    // 0x1419722fe: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3320;

    // 0x141972317: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3349;

    // 0x141972324: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v3376;

    // 0x14197232f: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = t499;
    *(uint8_t*)0x7fff001fed1e = t500;
    *(uint8_t*)0x7fff001fed1d = t501;
    *(uint8_t*)0x7fff001fed1c = t502;
    *(uint8_t*)0x7fff001fed1b = t503;
    *(uint8_t*)0x7fff001fed1a = t504;
    *(uint8_t*)0x7fff001fed19 = t505;
    *(uint64_t*)0x7fff001fed18 = v3389;

    // 0x14197233a: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t506;
    *(uint8_t*)0x7fff001fedc6 = t507;
    *(uint8_t*)0x7fff001fedc5 = t508;
    *(uint8_t*)0x7fff001fedc4 = t509;
    *(uint8_t*)0x7fff001fedc3 = t510;
    *(uint8_t*)0x7fff001fedc2 = t511;
    *(uint8_t*)0x7fff001fedc1 = t512;
    *(uint64_t*)0x7fff001fedc0 = v3402;

    // 0x141972342: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t513;
    *(uint8_t*)0x7fff001fed9e = t514;
    *(uint8_t*)0x7fff001fed9d = t515;
    *(uint8_t*)0x7fff001fed9c = t516;
    *(uint8_t*)0x7fff001fed9b = t517;
    *(uint8_t*)0x7fff001fed9a = t518;
    *(uint8_t*)0x7fff001fed99 = t519;
    *(uint64_t*)0x7fff001fed98 = v3415;

    // 0x141972350: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t520;
    *(uint8_t*)0x7fff001fed0e = t521;
    *(uint8_t*)0x7fff001fed0d = t522;
    *(uint8_t*)0x7fff001fed0c = t523;
    *(uint8_t*)0x7fff001fed0b = t524;
    *(uint8_t*)0x7fff001fed0a = t525;
    *(uint8_t*)0x7fff001fed09 = t526;
    *(uint64_t*)0x7fff001fed08 = v3428;

    // 0x14197235e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3441;

    // 0x141972369: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t527;
    *(uint8_t*)0x7fff001fece6 = t528;
    *(uint8_t*)0x7fff001fece5 = t529;
    *(uint8_t*)0x7fff001fece4 = t530;
    *(uint8_t*)0x7fff001fece3 = t531;
    *(uint8_t*)0x7fff001fece2 = t532;
    *(uint8_t*)0x7fff001fece1 = t533;
    *(uint64_t*)0x7fff001fece0 = v3454;

    // 0x14197237e: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t534;
    *(uint8_t*)0x7fff001fecd6 = t535;
    *(uint8_t*)0x7fff001fecd5 = t536;
    *(uint8_t*)0x7fff001fecd4 = t537;
    *(uint8_t*)0x7fff001fecd3 = t538;
    *(uint8_t*)0x7fff001fecd2 = t539;
    *(uint8_t*)0x7fff001fecd1 = t540;
    *(uint64_t*)0x7fff001fecd0 = v3469;

    // 0x141972393: mov qword ptr [rbp - 0x120], r9
    *(uint8_t*)0x7fff001fed17 = t541;
    *(uint8_t*)0x7fff001fed16 = t542;
    *(uint8_t*)0x7fff001fed15 = t543;
    *(uint8_t*)0x7fff001fed14 = t544;
    *(uint8_t*)0x7fff001fed13 = t545;
    *(uint8_t*)0x7fff001fed12 = t546;
    *(uint8_t*)0x7fff001fed11 = t547;
    *(uint64_t*)0x7fff001fed10 = v3484;

    // 0x1419723a1: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t548;
    *(uint8_t*)0x7fff001fedb6 = t549;
    *(uint8_t*)0x7fff001fedb5 = t550;
    *(uint8_t*)0x7fff001fedb4 = t551;
    *(uint8_t*)0x7fff001fedb3 = t552;
    *(uint8_t*)0x7fff001fedb2 = t553;
    *(uint8_t*)0x7fff001fedb1 = t554;
    *(uint64_t*)0x7fff001fedb0 = v3497;

    // 0x1419723ac: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = t555;
    *(uint8_t*)0x7fff001fecce = t556;
    *(uint8_t*)0x7fff001feccd = t557;
    *(uint8_t*)0x7fff001feccc = t558;
    *(uint8_t*)0x7fff001feccb = t559;
    *(uint8_t*)0x7fff001fecca = t560;
    *(uint8_t*)0x7fff001fecc9 = t561;
    *(uint64_t*)0x7fff001fecc8 = v3510;

    // 0x1419723b3: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v3187;

    // 0x1419723c8: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001fed68 = v2996;

    // 0x1419723d1: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3551;

    // 0x1419723d8: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t562;
    *(uint8_t*)0x7fff001fed8e = t563;
    *(uint8_t*)0x7fff001fed8d = t564;
    *(uint8_t*)0x7fff001fed8c = t565;
    *(uint8_t*)0x7fff001fed8b = t566;
    *(uint8_t*)0x7fff001fed8a = t567;
    *(uint8_t*)0x7fff001fed89 = t568;
    *(uint64_t*)0x7fff001fed88 = v3482;

    // 0x1419723e3: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v3582;

    // 0x141972409: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v3612;

    // 0x141972413: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t569;
    *(uint8_t*)0x7fff001fecde = t570;
    *(uint8_t*)0x7fff001fecdd = t571;
    *(uint8_t*)0x7fff001fecdc = t572;
    *(uint8_t*)0x7fff001fecdb = t573;
    *(uint8_t*)0x7fff001fecda = t574;
    *(uint8_t*)0x7fff001fecd9 = t575;
    *(uint64_t*)0x7fff001fecd8 = v3627;

    // 0x14197241d: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t576;
    *(uint8_t*)0x7fff001fecf6 = t577;
    *(uint8_t*)0x7fff001fecf5 = t578;
    *(uint8_t*)0x7fff001fecf4 = t579;
    *(uint8_t*)0x7fff001fecf3 = t580;
    *(uint8_t*)0x7fff001fecf2 = t581;
    *(uint8_t*)0x7fff001fecf1 = t582;
    *(uint64_t*)0x7fff001fecf0 = v3646;

    // 0x141972433: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdb9c6d1e55e88ce7;

    // 0x141972439: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v3684;

    // 0x14197244c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0xdb9c6d1e55e88ce8;

    // 0x141972455: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3714;

    // 0x141972517: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v3467;

    // 0x14197252b: mov qword ptr [rbp - 0x108], r8
    *(uint64_t*)0x7fff001fed28 = v3843;

    // 0x141972539: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xd27eb998;

    // 0x141972541: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x2d814668;

    // 0x141972572: cmp r15d, r13d
    *(bytes<0>*)<sym> = 0xcb5339f9;

    // 0x141972579: test r12d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x34acc607;

    // 0x14197258a: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x34acc607;

    // 0x141972631: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4189;

    // 0x1419726a8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x51e96e467a6c42a6;

    // 0x141972732: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v4616;

    // 0x141972762: mov qword ptr [r11 + rbx], rsi
    *(uint8_t*)0x7fff001fed6f = t583;
    *(uint8_t*)0x7fff001fed6e = t584;
    *(uint8_t*)0x7fff001fed6d = t585;
    *(uint8_t*)0x7fff001fed6c = t586;
    *(uint8_t*)0x7fff001fed6b = t587;
    *(uint8_t*)0x7fff001fed6a = t588;
    *(uint8_t*)0x7fff001fed69 = t589;
    *(uint64_t*)0x7fff001fed68 = v4674;

    // 0x1419727f4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t590;
    *(uint8_t*)0x7fff001feda6 = t591;
    *(uint8_t*)0x7fff001feda5 = t592;
    *(uint8_t*)0x7fff001feda4 = t593;
    *(uint8_t*)0x7fff001feda3 = t594;
    *(uint8_t*)0x7fff001feda2 = t595;
    *(uint8_t*)0x7fff001feda1 = t596;
    *(uint64_t*)0x7fff001feda0 = v4838;

    // 0x141972868: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v4971;

    // 0x1419728f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v5122;

    // 0x14197292f: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v5194;

    // 0x141972937: mov qword ptr [rbp - 0xf0], rdx
    *(uint64_t*)0x7fff001fed40 = v5212;

    // 0x14197295c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf4fa05700f00ecd2;

    // 0x141972962: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5064;

    // 0x141972a18: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v5462;

    // 0x141972a72: cmp r14, rcx
    *(bytes<0>*)<sym> = t597;

    // 0x141972a89: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v5584;

    // 0x141972b79: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = t598;
    *(uint8_t*)0x7fff001fed56 = t599;
    *(uint8_t*)0x7fff001fed55 = t600;
    *(uint8_t*)0x7fff001fed54 = t601;
    *(uint8_t*)0x7fff001fed53 = t602;
    *(uint8_t*)0x7fff001fed52 = t603;
    *(uint8_t*)0x7fff001fed51 = t604;
    *(uint64_t*)0x7fff001fed50 = v5873;

    // 0x141972bc2: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v5969;

    // 0x141972be0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6003;

    // 0x141972c0d: mov qword ptr [rbp - 0x10], r13
    *(uint64_t*)0x7fff001fee20 = v6063;

    // 0x141972c1b: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6092;

    // 0x141972d13: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v6374;

    // 0x141972d59: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x14da237b460b6b54;

    // 0x141972da8: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6572;

    // 0x141972de8: mov qword ptr [rbp - 8], r12
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6611;

    // 0x141972e78: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t605;
    *(uint8_t*)0x7fff001fedce = t606;
    *(uint8_t*)0x7fff001fedcd = t607;
    *(uint8_t*)0x7fff001fedcc = t608;
    *(uint8_t*)0x7fff001fedcb = t609;
    *(uint8_t*)0x7fff001fedca = t610;
    *(uint8_t*)0x7fff001fedc9 = t611;
    *(uint64_t*)0x7fff001fedc8 = v6826;

    // 0x141972e9d: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6877;

    // 0x141972ea4: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v6498;

    // 0x141972eb2: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t612;
    *(uint8_t*)0x7fff001fedc6 = t613;
    *(uint8_t*)0x7fff001fedc5 = t614;
    *(uint8_t*)0x7fff001fedc4 = t615;
    *(uint8_t*)0x7fff001fedc3 = t616;
    *(uint8_t*)0x7fff001fedc2 = t617;
    *(uint8_t*)0x7fff001fedc1 = t618;
    *(uint64_t*)0x7fff001fedc0 = v6914;

    // 0x141972ee4: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v6989;

    // 0x141972f11: or eax, r12d
    *(bytes<0>*)<sym> = t619;

    // 0x141972f14: lea r8d, [rbx + r12]
    *(bytes<0>*)<sym> = t620;

    // 0x141972f1b: sub r8d, eax
    *(bytes<0>*)<sym> = t621;

    // 0x141972f27: and edx, r13d
    *(bytes<0>*)<sym> = t622;

    // 0x141972f2a: and r8d, r13d
    *(bytes<0>*)<sym> = t623;

    // 0x141972f3e: lea esi, [r14 + rax]
    *(bytes<0>*)<sym> = t624;

    // 0x141972f42: or r14d, eax
    *(bytes<0>*)<sym> = t625;

    // 0x141972f47: cmp ebx, edx
    *(bytes<0>*)<sym> = t626;

    // 0x141972f4f: cmp r8d, edx
    *(bytes<0>*)<sym> = t627;

    // 0x141972f6a: mov qword ptr [r9 + rcx], rdx
    *(uint64_t*)0x7fff001fed68 = v7150;

    // 0x141972f6e: add esi, edi
    *(bytes<0>*)<sym> = t628;

    // 0x141972f72: and edx, r13d
    *(bytes<0>*)<sym> = t629;

    // 0x141972f75: sub esi, r14d
    *(bytes<0>*)<sym> = t630;

    // 0x141972f78: sub esi, ebx
    *(bytes<0>*)<sym> = t631;

    // 0x141972f7a: and r13d, esi
    *(bytes<0>*)<sym> = t632;

    // 0x141972f9c: or r9d, esi
    *(bytes<0>*)<sym> = t633;

    // 0x141972fa1: cmp r10d, edx
    *(bytes<0>*)<sym> = t634;

    // 0x141972fa7: add eax, edi
    *(bytes<0>*)<sym> = t635;

    // 0x141972fac: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t636;

    // 0x141972fb5: and r10d, edi
    *(bytes<0>*)<sym> = t637;

    // 0x141972fb8: or r10d, ecx
    *(bytes<0>*)<sym> = t638;

    // 0x141972fbd: cmp r13d, edx
    *(bytes<0>*)<sym> = t639;

    // 0x141972fcb: mov qword ptr [rcx], r13
    *(uint64_t*)0x7fff001fee40 = v7329;

    // 0x141972fd2: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t640;
    *(uint8_t*)0x7fff001fee4e = t641;
    *(uint8_t*)0x7fff001fee4d = t642;
    *(uint8_t*)0x7fff001fee4c = t643;
    *(uint8_t*)0x7fff001fee4b = t644;
    *(uint8_t*)0x7fff001fee4a = t645;
    *(uint8_t*)0x7fff001fee49 = t646;
    *(uint64_t*)0x7fff001fee48 = v7342;

    // 0x141972fda: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t647;
    *(uint8_t*)0x7fff001fee76 = t648;
    *(uint8_t*)0x7fff001fee75 = t649;
    *(uint8_t*)0x7fff001fee74 = t650;
    *(uint8_t*)0x7fff001fee73 = t651;
    *(uint8_t*)0x7fff001fee72 = t652;
    *(uint8_t*)0x7fff001fee71 = t653;
    *(uint64_t*)0x7fff001fee70 = v7355;

    // 0x141972fde: mov qword ptr [rcx + 0x50], r11
    *(uint8_t*)0x7fff001fee97 = t654;
    *(uint8_t*)0x7fff001fee96 = t655;
    *(uint8_t*)0x7fff001fee95 = t656;
    *(uint8_t*)0x7fff001fee94 = t657;
    *(uint8_t*)0x7fff001fee93 = t658;
    *(uint8_t*)0x7fff001fee92 = t659;
    *(uint8_t*)0x7fff001fee91 = t660;
    *(uint64_t*)0x7fff001fee90 = v6951;

    // 0x141972fe5: mov qword ptr [rcx + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t661;
    *(uint8_t*)0x7fff001feece = t662;
    *(uint8_t*)0x7fff001feecd = t663;
    *(uint8_t*)0x7fff001feecc = t664;
    *(uint8_t*)0x7fff001feecb = t665;
    *(uint8_t*)0x7fff001feeca = t666;
    *(uint8_t*)0x7fff001feec9 = t667;
    *(uint64_t*)0x7fff001feec8 = v7023;

    // 0x141972fef: add r14d, ebx
    *(bytes<0>*)<sym> = t668;

    // 0x141972ff2: neg r14d
    *(bytes<0>*)<sym> = t669;

    // 0x141972ff7: test r14d, 0x3ffffff
    *(bytes<0>*)<sym> = t670;

    // 0x141973001: and ecx, ebx
    *(bytes<0>*)<sym> = t671;

    // 0x141973003: or ecx, eax
    *(bytes<0>*)<sym> = t672;

    // 0x141973005: add ecx, r9d
    *(bytes<0>*)<sym> = t673;

    // 0x14197300b: add eax, esi
    *(bytes<0>*)<sym> = t674;

    // 0x14197300d: add eax, r10d
    *(bytes<0>*)<sym> = t675;

    // 0x141973010: sub eax, ecx
    *(bytes<0>*)<sym> = t676;

    // 0x14197303e: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t677;
    *(uint8_t*)0x7fff001fef2e = t678;
    *(uint8_t*)0x7fff001fef2d = t679;
    *(uint8_t*)0x7fff001fef2c = t680;
    *(uint8_t*)0x7fff001fef2b = t681;
    *(uint8_t*)0x7fff001fef2a = t682;
    *(uint8_t*)0x7fff001fef29 = t683;
    *(uint64_t*)0x7fff001fef28 = v7523;

    // 0x14197305d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t684;
    *(uint8_t*)0x7fff001fef36 = t685;
    *(uint8_t*)0x7fff001fef35 = t686;
    *(uint8_t*)0x7fff001fef34 = t687;
    *(uint8_t*)0x7fff001fef33 = t688;
    *(uint8_t*)0x7fff001fef32 = t689;
    *(uint8_t*)0x7fff001fef31 = t690;
    *(uint64_t*)0x7fff001fef30 = v7558;

    // 0x14197308b: mov qword ptr [r11 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t691;
    *(uint8_t*)0x7fff001fef3e = t692;
    *(uint8_t*)0x7fff001fef3d = t693;
    *(uint8_t*)0x7fff001fef3c = t694;
    *(uint8_t*)0x7fff001fef3b = t695;
    *(uint8_t*)0x7fff001fef3a = t696;
    *(uint8_t*)0x7fff001fef39 = t697;
    *(uint64_t*)0x7fff001fef38 = v7595;

    // 0x141973137: mov qword ptr [r11 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t698;
    *(uint8_t*)0x7fff001fef46 = t699;
    *(uint8_t*)0x7fff001fef45 = t700;
    *(uint8_t*)0x7fff001fef44 = t701;
    *(uint8_t*)0x7fff001fef43 = t702;
    *(uint8_t*)0x7fff001fef42 = t703;
    *(uint8_t*)0x7fff001fef41 = t704;
    *(uint64_t*)0x7fff001fef40 = v7764;

    // 0x14197315e: mov qword ptr [r11 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t705;
    *(uint8_t*)0x7fff001fef9e = t706;
    *(uint8_t*)0x7fff001fef9d = t707;
    *(uint8_t*)0x7fff001fef9c = t708;
    *(uint8_t*)0x7fff001fef9b = t709;
    *(uint8_t*)0x7fff001fef9a = t710;
    *(uint8_t*)0x7fff001fef99 = t711;
    *(uint64_t*)0x7fff001fef98 = v7799;

    // 0x141973171: cmp qword ptr [rbp - 0xe0], 0
    *(bytes<0>*)<sym> = v5873;

    // 0x141973183: and esi, eax
    *(bytes<0>*)<sym> = t712;

    // 0x1419731c0: mov qword ptr [r11 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v7933;

    // 0x141973220: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8032;

    // 0x140a35989: push rbp
    *(uint8_t*)0x7fff001fee37 = t720;
    *(uint8_t*)0x7fff001fee36 = t721;
    *(uint8_t*)0x7fff001fee35 = t722;
    *(uint8_t*)0x7fff001fee34 = t723;
    *(uint8_t*)0x7fff001fee33 = t724;
    *(uint8_t*)0x7fff001fee32 = t725;
    *(uint8_t*)0x7fff001fee31 = t726;
    *(uint64_t*)0x7fff001fee30 = v8231;

    // 0x140a35998: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x27;
    *(uint8_t*)0x7fff001fed9e = 0xe6;
    *(uint8_t*)0x7fff001fed9d = 0xf5;
    *(uint8_t*)0x7fff001fed9c = 0x46;
    *(uint8_t*)0x7fff001fed9b = 0x65;
    *(uint8_t*)0x7fff001fed9a = 0xd6;
    *(uint8_t*)0x7fff001fed99 = 0xcc;
    *(uint64_t*)0x7fff001fed98 = v8258;

    // 0x140a359a4: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t727;
    *(uint8_t*)0x7fff001fee1e = t728;
    *(uint8_t*)0x7fff001fee1d = t729;
    *(uint8_t*)0x7fff001fee1c = t730;
    *(uint8_t*)0x7fff001fee1b = t731;
    *(uint8_t*)0x7fff001fee1a = t732;
    *(uint8_t*)0x7fff001fee19 = t733;
    *(uint64_t*)0x7fff001fee18 = v8271;

    // 0x140a359ad: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t734;
    *(uint8_t*)0x7fff001fee06 = t735;
    *(uint8_t*)0x7fff001fee05 = t736;
    *(uint8_t*)0x7fff001fee04 = t737;
    *(uint8_t*)0x7fff001fee03 = t738;
    *(uint8_t*)0x7fff001fee02 = t739;
    *(uint8_t*)0x7fff001fee01 = t740;
    *(uint64_t*)0x7fff001fee00 = v8284;

    // 0x140a359dd: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8fa2780c86d7be91;

    // 0x140a359e0: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x140a359f0: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x8fa2780c86d7be92;

    // 0x140a35a18: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t741;
    *(uint8_t*)0x7fff001fedae = t742;
    *(uint8_t*)0x7fff001fedad = t743;
    *(uint8_t*)0x7fff001fedac = t744;
    *(uint8_t*)0x7fff001fedab = t745;
    *(uint8_t*)0x7fff001fedaa = t746;
    *(uint8_t*)0x7fff001feda9 = t747;
    *(uint64_t*)0x7fff001feda8 = v8375;

    // 0x140a35a26: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v8221;

    // 0x140a35a35: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t748;
    *(uint8_t*)0x7fff001fee0e = t749;
    *(uint8_t*)0x7fff001fee0d = t750;
    *(uint8_t*)0x7fff001fee0c = t751;
    *(uint8_t*)0x7fff001fee0b = t752;
    *(uint8_t*)0x7fff001fee0a = t753;
    *(uint8_t*)0x7fff001fee09 = t754;
    *(uint64_t*)0x7fff001fee08 = v8411;

    // 0x140a35a49: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t755;
    *(uint8_t*)0x7fff001fed36 = t756;
    *(uint8_t*)0x7fff001fed35 = t757;
    *(uint8_t*)0x7fff001fed34 = t758;
    *(uint8_t*)0x7fff001fed33 = t759;
    *(uint8_t*)0x7fff001fed32 = t760;
    *(uint8_t*)0x7fff001fed31 = t761;
    *(uint64_t*)0x7fff001fed30 = v8426;

    // 0x140a35a58: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t762;
    *(uint8_t*)0x7fff001fede6 = t763;
    *(uint8_t*)0x7fff001fede5 = t764;
    *(uint8_t*)0x7fff001fede4 = t765;
    *(uint8_t*)0x7fff001fede3 = t766;
    *(uint8_t*)0x7fff001fede2 = t767;
    *(uint8_t*)0x7fff001fede1 = t768;
    *(uint64_t*)0x7fff001fede0 = v8439;

    // 0x140a35a64: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t769;
    *(uint8_t*)0x7fff001fed26 = t770;
    *(uint8_t*)0x7fff001fed25 = t771;
    *(uint8_t*)0x7fff001fed24 = t772;
    *(uint8_t*)0x7fff001fed23 = t773;
    *(uint8_t*)0x7fff001fed22 = t774;
    *(uint8_t*)0x7fff001fed21 = t775;
    *(uint64_t*)0x7fff001fed20 = v8452;

    // 0x140a35a73: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t776;
    *(uint8_t*)0x7fff001fedf6 = t777;
    *(uint8_t*)0x7fff001fedf5 = t778;
    *(uint8_t*)0x7fff001fedf4 = t779;
    *(uint8_t*)0x7fff001fedf3 = t780;
    *(uint8_t*)0x7fff001fedf2 = t781;
    *(uint8_t*)0x7fff001fedf1 = t782;
    *(uint64_t*)0x7fff001fedf0 = v8465;

    // 0x140a35a7f: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t783;
    *(uint8_t*)0x7fff001fed1e = t784;
    *(uint8_t*)0x7fff001fed1d = t785;
    *(uint8_t*)0x7fff001fed1c = t786;
    *(uint8_t*)0x7fff001fed1b = t787;
    *(uint8_t*)0x7fff001fed1a = t788;
    *(uint8_t*)0x7fff001fed19 = t789;
    *(uint64_t*)0x7fff001fed18 = v8478;

    // 0x140a35a8e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t790;
    *(uint8_t*)0x7fff001fed3e = t791;
    *(uint8_t*)0x7fff001fed3d = t792;
    *(uint8_t*)0x7fff001fed3c = t793;
    *(uint8_t*)0x7fff001fed3b = t794;
    *(uint8_t*)0x7fff001fed3a = t795;
    *(uint8_t*)0x7fff001fed39 = t796;
    *(uint64_t*)0x7fff001fed38 = v8491;

    // 0x140a35a9d: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t797;
    *(uint8_t*)0x7fff001feda6 = t798;
    *(uint8_t*)0x7fff001feda5 = t799;
    *(uint8_t*)0x7fff001feda4 = t800;
    *(uint8_t*)0x7fff001feda3 = t801;
    *(uint8_t*)0x7fff001feda2 = t802;
    *(uint8_t*)0x7fff001feda1 = t803;
    *(uint64_t*)0x7fff001feda0 = v8504;

    // 0x140a35aac: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t804;
    *(uint8_t*)0x7fff001fed0e = t805;
    *(uint8_t*)0x7fff001fed0d = t806;
    *(uint8_t*)0x7fff001fed0c = t807;
    *(uint8_t*)0x7fff001fed0b = t808;
    *(uint8_t*)0x7fff001fed0a = t809;
    *(uint8_t*)0x7fff001fed09 = t810;
    *(uint64_t*)0x7fff001fed08 = v8517;

    // 0x140a35ac1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x7f;
    *(uint8_t*)0x7fff001fedbc = 0xff;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x1f;
    *(uint8_t*)0x7fff001fedb9 = 0xee;
    *(uint64_t*)0x7fff001fedb8 = v8532;

    // 0x140a35b19: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x3d;
    *(uint64_t*)0x7fff001fed10 = v8424;

    // 0x140a35b2f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x5b4be5a63cc7c4c;

    // 0x140a35b4b: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xf0;
    *(uint64_t*)0x7fff001fedc0 = v8299;

    // 0x140a35ba3: cmp r13, r8
    *(bytes<0>*)<sym> = 0x3bc5f3bb1609bf74;

    // 0x140a35bcd: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8796;

    // 0x140a35bfb: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v8769;

    // 0x140a35c02: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x1f;
    *(uint8_t*)0x7fff001fed4e = 0x2d;
    *(uint8_t*)0x7fff001fed4d = 0x2;
    *(uint8_t*)0x7fff001fed4c = 0x8e;
    *(uint8_t*)0x7fff001fed4b = 0x8;
    *(uint8_t*)0x7fff001fed4a = 0x14;
    *(uint8_t*)0x7fff001fed49 = 0x3;
    *(uint64_t*)0x7fff001fed48 = v8914;

    // 0x140a35c98: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x1a;
    *(uint8_t*)0x7fff001fed51 = 0x48;
    *(uint64_t*)0x7fff001fed50 = v9079;

    // 0x140a35d79: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x36;
    *(uint8_t*)0x7fff001fed2e = 0x6f;
    *(uint8_t*)0x7fff001fed2d = 0x82;
    *(uint8_t*)0x7fff001fed2c = 0x26;
    *(uint8_t*)0x7fff001fed2b = 0x9;
    *(uint8_t*)0x7fff001fed2a = 0xda;
    *(uint8_t*)0x7fff001fed29 = 0x98;
    *(uint64_t*)0x7fff001fed28 = v9338;

    // 0x140a35dd2: cmp r13, rax
    *(bytes<0>*)<sym> = 0x1631f3bc331e616c;

    // 0x140a35de3: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x7f;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x1f;
    *(uint8_t*)0x7fff001fedd9 = 0xee;
    *(uint64_t*)0x7fff001fedd8 = v9459;

    // 0x140a35df5: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v9474;

    // 0x140a35e2d: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9531;

    // 0x140a35e77: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x86;
    *(uint8_t*)0x7fff001fed76 = 0x41;
    *(uint8_t*)0x7fff001fed75 = 0x2f;
    *(uint8_t*)0x7fff001fed74 = 0x29;
    *(uint8_t*)0x7fff001fed73 = 0xd;
    *(uint8_t*)0x7fff001fed72 = 0xe4;
    *(uint8_t*)0x7fff001fed71 = 0x6c;
    *(uint64_t*)0x7fff001fed70 = v9622;

    // 0x140a35ee2: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x43;
    *(uint8_t*)0x7fff001fed6e = 0xe9;
    *(uint8_t*)0x7fff001fed6d = 0x8c;
    *(uint8_t*)0x7fff001fed6c = 0x2a;
    *(uint8_t*)0x7fff001fed6b = 0xfb;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x45;
    *(uint64_t*)0x7fff001fed68 = v9742;

    // 0x140a35f03: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0xaf;
    *(uint8_t*)0x7fff001fed7e = 0xf2;
    *(uint8_t*)0x7fff001fed7d = 0x59;
    *(uint8_t*)0x7fff001fed7c = 0x5;
    *(uint8_t*)0x7fff001fed7b = 0x30;
    *(uint8_t*)0x7fff001fed7a = 0x5c;
    *(uint8_t*)0x7fff001fed79 = 0x92;
    *(uint64_t*)0x7fff001fed78 = v9782;

    // 0x140a35f13: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9808;

    // 0x140a35f69: mov qword ptr [r11 + r9], rcx
    *(uint8_t*)0x7fff001ff027 = t811;
    *(uint8_t*)0x7fff001ff026 = t812;
    *(uint8_t*)0x7fff001ff025 = t813;
    *(uint8_t*)0x7fff001ff024 = t814;
    *(uint8_t*)0x7fff001ff023 = t815;
    *(uint8_t*)0x7fff001ff022 = t816;
    *(uint8_t*)0x7fff001ff021 = t817;
    *(uint64_t*)0x7fff001ff020 = v9905;

    // 0x140a35f6f: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9920;

    // 0x140a3605f: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v10206;

    // 0x140a360ab: cmp r8, rcx
    *(bytes<0>*)<sym> = t818;

    // 0x140a360da: movzx eax, al
    *(bytes<0>*)<sym> = t819;
    *(bytes<0>*)<sym> = t820;

    // 0x140a360dd: and r10d, eax
    *(bytes<0>*)<sym> = t821;

    // 0x140a360e3: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t822;
    *(uint8_t*)0x7fff001fee26 = t823;
    *(uint8_t*)0x7fff001fee25 = t824;
    *(uint8_t*)0x7fff001fee24 = t825;
    *(uint8_t*)0x7fff001fee23 = t826;
    *(uint8_t*)0x7fff001fee22 = t827;
    *(uint8_t*)0x7fff001fee21 = t828;
    *(uint64_t*)0x7fff001fee20 = v10363;

    // 0x140a360f1: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t829;
    *(uint8_t*)0x7fff001fed66 = t830;
    *(uint8_t*)0x7fff001fed65 = t831;
    *(uint8_t*)0x7fff001fed64 = t832;
    *(uint8_t*)0x7fff001fed63 = t833;
    *(uint8_t*)0x7fff001fed62 = t834;
    *(uint8_t*)0x7fff001fed61 = t835;
    *(uint64_t*)0x7fff001fed60 = v10394;

    // 0x140a361d8: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10660;

    // 0x140a36228: cmp r14, rcx
    *(bytes<0>*)<sym> = t836;

    // 0x140a36251: movzx ecx, dl
    *(bytes<0>*)<sym> = t837;
    *(bytes<0>*)<sym> = t838;

    // 0x140a36254: and r8d, ecx
    *(bytes<0>*)<sym> = t839;

    // 0x140a36298: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t840;
    *(uint8_t*)0x7fff001fee16 = t841;
    *(uint8_t*)0x7fff001fee15 = t842;
    *(uint8_t*)0x7fff001fee14 = t843;
    *(uint8_t*)0x7fff001fee13 = t844;
    *(uint8_t*)0x7fff001fee12 = t845;
    *(uint8_t*)0x7fff001fee11 = t846;
    *(uint64_t*)0x7fff001fee10 = v10815;

    // 0x140a3629f: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t847;
    *(uint8_t*)0x7fff001fed86 = t848;
    *(uint8_t*)0x7fff001fed85 = t849;
    *(uint8_t*)0x7fff001fed84 = t850;
    *(uint8_t*)0x7fff001fed83 = t851;
    *(uint8_t*)0x7fff001fed82 = t852;
    *(uint8_t*)0x7fff001fed81 = t853;
    *(uint64_t*)0x7fff001fed80 = v10925;

    // 0x140a362e1: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10984;

    // 0x140a36315: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xbf;
    *(uint8_t*)0x7fff001fed8e = 0xd2;
    *(uint8_t*)0x7fff001fed8d = 0xe4;
    *(uint8_t*)0x7fff001fed8c = 0x47;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0x87;
    *(uint8_t*)0x7fff001fed89 = 0xf6;
    *(uint64_t*)0x7fff001fed88 = v10944;

    // 0x140a363bf: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t854;
    *(uint8_t*)0x7fff001fee06 = t855;
    *(uint8_t*)0x7fff001fee05 = t856;
    *(uint8_t*)0x7fff001fee04 = t857;
    *(uint8_t*)0x7fff001fee03 = t858;
    *(uint8_t*)0x7fff001fee02 = t859;
    *(uint8_t*)0x7fff001fee01 = t860;
    *(uint64_t*)0x7fff001fee00 = v11311;

    // 0x140a363df: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t861;
    *(uint8_t*)0x7fff001fee0e = t862;
    *(uint8_t*)0x7fff001fee0d = t863;
    *(uint8_t*)0x7fff001fee0c = t864;
    *(uint8_t*)0x7fff001fee0b = t865;
    *(uint8_t*)0x7fff001fee0a = t866;
    *(uint8_t*)0x7fff001fee09 = t867;
    *(uint64_t*)0x7fff001fee08 = v11344;

    // 0x140a3642d: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x1;

    // 0x140a3644b: mov qword ptr [rcx + r10], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1a;
    *(uint8_t*)0x7fff001ff009 = 0x48;
    *(uint64_t*)0x7fff001ff008 = v11483;

    // 0x140a3645d: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x20000;

    // 0x140a36468: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0xfffe0000;

    // 0x140a3646f: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x20000;

    // 0x140a36561: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t868;
    *(uint8_t*)0x7fff001fed96 = t869;
    *(uint8_t*)0x7fff001fed95 = t870;
    *(uint8_t*)0x7fff001fed94 = t871;
    *(uint8_t*)0x7fff001fed93 = t872;
    *(uint8_t*)0x7fff001fed92 = t873;
    *(uint8_t*)0x7fff001fed91 = t874;
    *(uint64_t*)0x7fff001fed90 = v11670;

    // 0x140a365a9: mov ecx, r13d
    *(bytes<0>*)<sym> = t875;

    // 0x140a365d6: mov qword ptr [r13], r15
    *(uint8_t*)0x7fff001fee47 = t876;
    *(uint8_t*)0x7fff001fee46 = t877;
    *(uint8_t*)0x7fff001fee45 = t878;
    *(uint8_t*)0x7fff001fee44 = t879;
    *(uint8_t*)0x7fff001fee43 = t880;
    *(uint8_t*)0x7fff001fee42 = t881;
    *(uint8_t*)0x7fff001fee41 = t882;
    *(uint64_t*)0x7fff001fee40 = v11958;

    // 0x140a365da: mov qword ptr [r13 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t883;
    *(uint8_t*)0x7fff001fee4e = t884;
    *(uint8_t*)0x7fff001fee4d = t885;
    *(uint8_t*)0x7fff001fee4c = t886;
    *(uint8_t*)0x7fff001fee4b = t887;
    *(uint8_t*)0x7fff001fee4a = t888;
    *(uint8_t*)0x7fff001fee49 = t889;
    *(uint64_t*)0x7fff001fee48 = v11213;

    // 0x140a365e2: mov qword ptr [r13 + 0x30], r11
    *(uint8_t*)0x7fff001fee77 = t890;
    *(uint8_t*)0x7fff001fee76 = t891;
    *(uint8_t*)0x7fff001fee75 = t892;
    *(uint8_t*)0x7fff001fee74 = t893;
    *(uint8_t*)0x7fff001fee73 = t894;
    *(uint8_t*)0x7fff001fee72 = t895;
    *(uint8_t*)0x7fff001fee71 = t896;
    *(uint64_t*)0x7fff001fee70 = v11984;

    // 0x140a365ea: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t897;
    *(uint8_t*)0x7fff001feece = t898;
    *(uint8_t*)0x7fff001feecd = t899;
    *(uint8_t*)0x7fff001feecc = t900;
    *(uint8_t*)0x7fff001feecb = t901;
    *(uint8_t*)0x7fff001feeca = t902;
    *(uint8_t*)0x7fff001feec9 = t903;
    *(uint64_t*)0x7fff001feec8 = v11997;

    // 0x140a365f1: mov qword ptr [r13 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t904;
    *(uint8_t*)0x7fff001fef2e = t905;
    *(uint8_t*)0x7fff001fef2d = t906;
    *(uint8_t*)0x7fff001fef2c = t907;
    *(uint8_t*)0x7fff001fef2b = t908;
    *(uint8_t*)0x7fff001fef2a = t909;
    *(uint8_t*)0x7fff001fef29 = t910;
    *(uint64_t*)0x7fff001fef28 = v11676;

    // 0x140a365f8: mov qword ptr [r13 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t911;
    *(uint8_t*)0x7fff001fef36 = t912;
    *(uint8_t*)0x7fff001fef35 = t913;
    *(uint8_t*)0x7fff001fef34 = t914;
    *(uint8_t*)0x7fff001fef33 = t915;
    *(uint8_t*)0x7fff001fef32 = t916;
    *(uint8_t*)0x7fff001fef31 = t917;
    *(uint64_t*)0x7fff001fef30 = v11815;

    // 0x140a365ff: mov qword ptr [r13 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t918;
    *(uint8_t*)0x7fff001fef3e = t919;
    *(uint8_t*)0x7fff001fef3d = t920;
    *(uint8_t*)0x7fff001fef3c = t921;
    *(uint8_t*)0x7fff001fef3b = t922;
    *(uint8_t*)0x7fff001fef3a = t923;
    *(uint8_t*)0x7fff001fef39 = t924;
    *(uint64_t*)0x7fff001fef38 = v11848;

    // 0x140a36606: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t925;
    *(uint8_t*)0x7fff001fef46 = t926;
    *(uint8_t*)0x7fff001fef45 = t927;
    *(uint8_t*)0x7fff001fef44 = t928;
    *(uint8_t*)0x7fff001fef43 = t929;
    *(uint8_t*)0x7fff001fef42 = t930;
    *(uint8_t*)0x7fff001fef41 = t931;
    *(uint64_t*)0x7fff001fef40 = v11908;

    // 0x140a36625: mov qword ptr [r13 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t932;
    *(uint8_t*)0x7fff001fef66 = t933;
    *(uint8_t*)0x7fff001fef65 = t934;
    *(uint8_t*)0x7fff001fef64 = t935;
    *(uint8_t*)0x7fff001fef63 = t936;
    *(uint8_t*)0x7fff001fef62 = t937;
    *(uint8_t*)0x7fff001fef61 = t938;
    *(uint64_t*)0x7fff001fef60 = v12090;

    // 0x140a3664f: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t939;
    *(uint8_t*)0x7fff001fef9e = t940;
    *(uint8_t*)0x7fff001fef9d = t941;
    *(uint8_t*)0x7fff001fef9c = t942;
    *(uint8_t*)0x7fff001fef9b = t943;
    *(uint8_t*)0x7fff001fef9a = t944;
    *(uint8_t*)0x7fff001fef99 = t945;
    *(uint64_t*)0x7fff001fef98 = v12123;

    // 0x140a3671c: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t946;
    *(uint8_t*)0x7fff001fefb6 = t947;
    *(uint8_t*)0x7fff001fefb5 = t948;
    *(uint8_t*)0x7fff001fefb4 = t949;
    *(uint8_t*)0x7fff001fefb3 = t950;
    *(uint8_t*)0x7fff001fefb2 = t951;
    *(uint8_t*)0x7fff001fefb1 = t952;
    *(uint64_t*)0x7fff001fefb0 = v12369;

    // 0x140a3675f: mov qword ptr [r13 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t953;
    *(uint8_t*)0x7fff001fefde = t954;
    *(uint8_t*)0x7fff001fefdd = t955;
    *(uint8_t*)0x7fff001fefdc = t956;
    *(uint8_t*)0x7fff001fefdb = t957;
    *(uint8_t*)0x7fff001fefda = t958;
    *(uint8_t*)0x7fff001fefd9 = t959;
    *(uint64_t*)0x7fff001fefd8 = v12434;

    // 0x1403fe13b: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xe1;
    *(uint64_t*)0x7fff001fee38 = 0x1403fe140;

    // 0x1403fe148: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xe1;
    *(uint64_t*)0x7fff001feff8 = 0x1403fe14c;

    // 0x1401a4819: push r15
    *(uint8_t*)0x7fff001feff7 = t960;
    *(uint8_t*)0x7fff001feff6 = t961;
    *(uint8_t*)0x7fff001feff5 = t962;
    *(uint8_t*)0x7fff001feff4 = t963;
    *(uint8_t*)0x7fff001feff3 = t964;
    *(uint8_t*)0x7fff001feff2 = t965;
    *(uint8_t*)0x7fff001feff1 = t966;
    *(uint64_t*)0x7fff001feff0 = v12707;

    // 0x1401a481b: push r14
    *(uint8_t*)0x7fff001fefef = t967;
    *(uint8_t*)0x7fff001fefee = t968;
    *(uint8_t*)0x7fff001fefed = t969;
    *(uint8_t*)0x7fff001fefec = t970;
    *(uint8_t*)0x7fff001fefeb = t971;
    *(uint8_t*)0x7fff001fefea = t972;
    *(uint8_t*)0x7fff001fefe9 = t973;
    *(uint64_t*)0x7fff001fefe8 = v12683;

    // 0x1401a481d: push r13
    *(uint8_t*)0x7fff001fefe7 = t974;
    *(uint8_t*)0x7fff001fefe6 = t975;
    *(uint8_t*)0x7fff001fefe5 = t976;
    *(uint8_t*)0x7fff001fefe4 = t977;
    *(uint8_t*)0x7fff001fefe3 = t978;
    *(uint8_t*)0x7fff001fefe2 = t979;
    *(uint8_t*)0x7fff001fefe1 = t980;
    *(uint64_t*)0x7fff001fefe0 = v12705;

    // 0x1401a481f: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12681;

    // 0x1401a4821: push rsi
    *(uint8_t*)0x7fff001fefd7 = t981;
    *(uint8_t*)0x7fff001fefd6 = t982;
    *(uint8_t*)0x7fff001fefd5 = t983;
    *(uint8_t*)0x7fff001fefd4 = t984;
    *(uint8_t*)0x7fff001fefd3 = t985;
    *(uint8_t*)0x7fff001fefd2 = t986;
    *(uint8_t*)0x7fff001fefd1 = t987;
    *(uint64_t*)0x7fff001fefd0 = v12691;

    // 0x1401a4822: push rdi
    *(uint8_t*)0x7fff001fefcf = t988;
    *(uint8_t*)0x7fff001fefce = t989;
    *(uint8_t*)0x7fff001fefcd = t990;
    *(uint8_t*)0x7fff001fefcc = t991;
    *(uint8_t*)0x7fff001fefcb = t992;
    *(uint8_t*)0x7fff001fefca = t993;
    *(uint8_t*)0x7fff001fefc9 = t994;
    *(uint64_t*)0x7fff001fefc8 = v12723;

    // 0x1401a4823: push rbp
    *(uint8_t*)0x7fff001fefc7 = t995;
    *(uint8_t*)0x7fff001fefc6 = t996;
    *(uint8_t*)0x7fff001fefc5 = t997;
    *(uint8_t*)0x7fff001fefc4 = t998;
    *(uint8_t*)0x7fff001fefc3 = t999;
    *(uint8_t*)0x7fff001fefc2 = t1000;
    *(uint8_t*)0x7fff001fefc1 = t1001;
    *(uint64_t*)0x7fff001fefc0 = v12713;

    // 0x1401a4824: push rbx
    *(uint8_t*)0x7fff001fefbf = t1002;
    *(uint8_t*)0x7fff001fefbe = t1003;
    *(uint8_t*)0x7fff001fefbd = t1004;
    *(uint8_t*)0x7fff001fefbc = t1005;
    *(uint8_t*)0x7fff001fefbb = t1006;
    *(uint8_t*)0x7fff001fefba = t1007;
    *(uint8_t*)0x7fff001fefb9 = t1008;
    *(uint64_t*)0x7fff001fefb8 = v12721;

    // 0x1401a4869: cmp qword ptr [rsi], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401a488d: imul r8d, r12d, 0x8595f000
    *(bytes<0>*)<sym> = t1009;

    // 0x1401a4894: xor r8d, 0x57fd4010
    *(bytes<0>*)<sym> = t1010;

    // 0x1401a48b8: call r9
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x1;
    *(uint8_t*)0x7fff001fef8b = 0x40;
    *(uint8_t*)0x7fff001fef8a = 0x1a;
    *(uint8_t*)0x7fff001fef89 = 0x48;
    *(uint64_t*)0x7fff001fef88 = 0x1401a48bb;

    // 0x9e1c8044a2dd7875: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0x9e1c8044a2dd7877: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0x9e1c8044a2dd7879: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0x9e1c8044a2dd787b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0x9e1c8044a2dd787d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0x9e1c8044a2dd787f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0x9e1c8044a2dd7881: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0x9e1c8044a2dd7883: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0x9e1c8044a2dd7885: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0x9e1c8044a2dd7887: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0x9e1c8044a2dd7889: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0x9e1c8044a2dd788b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0x9e1c8044a2dd788d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0x9e1c8044a2dd788f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0x9e1c8044a2dd7891: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0x9e1c8044a2dd7893: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0x9e1c8044a2dd7895: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0x9e1c8044a2dd7897: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;

    // 0x9e1c8044a2dd7899: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1029;
    *(uint8_t*)0x0 = t1029;

    // 0x9e1c8044a2dd789b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1030;
    *(uint8_t*)0x0 = t1030;

    // 0x9e1c8044a2dd789d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1031;
    *(uint8_t*)0x0 = t1031;

    // 0x9e1c8044a2dd789f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1032;
    *(uint8_t*)0x0 = t1032;

    // 0x9e1c8044a2dd78a1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1033;
    *(uint8_t*)0x0 = t1033;

    // 0x9e1c8044a2dd78a3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1034;
    *(uint8_t*)0x0 = t1034;

    // 0x9e1c8044a2dd78a5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1035;
    *(uint8_t*)0x0 = t1035;

    // 0x9e1c8044a2dd78a7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1036;
    *(uint8_t*)0x0 = t1036;

    // 0x9e1c8044a2dd78a9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1037;
    *(uint8_t*)0x0 = t1037;

    // 0x9e1c8044a2dd78ab: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1038;
    *(uint8_t*)0x0 = t1038;

    // 0x9e1c8044a2dd78ad: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1039;
    *(uint8_t*)0x0 = t1039;

    // 0x9e1c8044a2dd78af: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1040;
    *(uint8_t*)0x0 = t1040;

    // 0x9e1c8044a2dd78b1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1041;
    *(uint8_t*)0x0 = t1041;

    // 0x9e1c8044a2dd78b3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1042;
    *(uint8_t*)0x0 = t1042;

    // 0x9e1c8044a2dd78b5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1043;
    *(uint8_t*)0x0 = t1043;

    // 0x9e1c8044a2dd78b7: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1044;
    *(uint8_t*)0x0 = t1044;

    // 0x9e1c8044a2dd78b9: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1045;
    *(uint8_t*)0x0 = t1045;

    // 0x9e1c8044a2dd78bb: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1046;
    *(uint8_t*)0x0 = t1046;

    // 0x9e1c8044a2dd78bd: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1047;
    *(uint8_t*)0x0 = t1047;

    // 0x9e1c8044a2dd78bf: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1048;
    *(uint8_t*)0x0 = t1048;

    // 0x9e1c8044a2dd78c1: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1049;
    *(uint8_t*)0x0 = t1049;

    // 0x9e1c8044a2dd78c3: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1050;
    *(uint8_t*)0x0 = t1050;

    // 0x9e1c8044a2dd78c5: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1051;
    *(uint8_t*)0x0 = t1051;
```
